"""
Adapter for specialized RAG grounding verifier `lytang/MiniCheck-Flan-T5-Large` (Part F).

Matches the official Liyan06/MiniCheck `minicheck/inference.py` implementation for
`model_name='flan-t5-large'`:
  - Input format: `"predict: " + doc_chunk + tokenizer.eos_token + claim`
  - Decoder input: `torch.zeros((batch_size, 1), dtype=torch.long)` (token id 0)
  - Label-token scoring: logits at token IDs `[3, 209]` (`3` = no support, `209` = support),
    followed by softmax over those two logits.
  - Document chunking: split document on newlines, sentence-tokenize each block while
    preserving newlines, group sentences into chunks of up to `chunk_size` whitespace words
    (default 500), evaluate each `(chunk, claim)` pair, and aggregate with `max` support prob.
  - Offline safety: uses NLTK `sent_tokenize` when local `punkt` data is available and requires
    those resources in standard evaluation. Dev diagnostics can explicitly allow a regex fallback.
  - Low support probability is NEVER conflated with explicit logical contradiction.
  - Revision is pinned by default to `DEFAULT_MINICHECK_REVISION` for reproducibility.
"""

import gc
import re
import time
from typing import Any, Dict, List, Optional, Sequence, Tuple

from research.utility_study.configs import DEFAULT_MINICHECK_MODEL, DEFAULT_MINICHECK_REVISION
from research.utility_study.schemas import ClaimVerificationOutput
from research.utility_study.verifiers.base import ClaimVerifier

# Official token IDs from Liyan06/MiniCheck minicheck/inference.py for flan-t5-large:
# 3 = no support (label 0), 209 = support (label 1)
NO_SUPPORT_TOKEN_ID = 3
SUPPORT_TOKEN_ID = 209
DEFAULT_CHUNK_SIZE_WORDS = 500
DEFAULT_MAX_MODEL_LEN = 2048
DEFAULT_BATCH_SIZE = 8


def _fallback_sent_tokenize(block: str) -> List[str]:
    text = block.strip()
    if not text:
        return []
    parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9(\"'])", text) if p.strip()]
    return parts or [text]


def sent_tokenize_with_newlines(text: str, allow_fallback: bool = False) -> Tuple[List[str], str]:
    """
    Mirrors `sent_tokenize_with_newlines` in official `minicheck/inference.py`.
    Returns `(tokenized_text, tokenizer_backend)`.
    """
    blocks = (text or "").split("\n")
    try:
        from nltk.tokenize import sent_tokenize as nltk_sent_tokenize

        tokenized_blocks = [nltk_sent_tokenize(block) for block in blocks]
        backend = "nltk_sent_tokenize"
    except (ImportError, LookupError) as exc:
        if not allow_fallback:
            raise RuntimeError("Official MiniCheck chunking requires the local NLTK English Punkt resources.") from exc
        tokenized_blocks = [_fallback_sent_tokenize(block) for block in blocks]
        backend = "regex_fallback_offline"

    tokenized_text: List[str] = []
    for block in tokenized_blocks:
        tokenized_text.extend(block)
        tokenized_text.append("\n")
    return tokenized_text[:-1], backend


def chunk_document_words(doc: str, chunk_size: int = DEFAULT_CHUNK_SIZE_WORDS, *, allow_fallback: bool = False) -> Tuple[List[str], str]:
    """
    Mirrors the `flan-t5-large` whitespace word-count chunking in official `minicheck/inference.py`.
    """
    doc_sents, backend = sent_tokenize_with_newlines(doc, allow_fallback=allow_fallback)
    doc_sents = doc_sents or [""]

    chunks_out: List[str] = []
    current_chunk: List[str] = []
    current_word_count = 0
    for sentence in doc_sents:
        sentence_word_count = len(sentence.split())
        if current_chunk and (current_word_count + sentence_word_count > chunk_size):
            chunks_out.append(" ".join(current_chunk))
            current_chunk = [sentence]
            current_word_count = sentence_word_count
        else:
            current_chunk.append(sentence)
            current_word_count += sentence_word_count
    if current_chunk:
        chunks_out.append(" ".join(current_chunk))

    doc_chunks = [c.replace(" \n ", "\n").strip() for c in chunks_out]
    doc_chunks = [c for c in doc_chunks if c != ""]
    if not doc_chunks:
        raise ValueError("MiniCheck requires nonempty document evidence")
    return doc_chunks, backend


def format_minicheck_flan_t5_input(doc_chunk: str, claim_text: str, eos_token: str = "</s>") -> str:
    """Official MiniCheck-Flan-T5-Large prompt format: `'predict: ' + doc + eos_token + claim`."""
    return "predict: " + eos_token.join([doc_chunk, claim_text])


class MiniCheckVerifierAdapter(ClaimVerifier):
    name = "MiniCheck-Flan-T5-Large"

    def __init__(
        self,
        model_name: str = DEFAULT_MINICHECK_MODEL,
        revision: Optional[str] = DEFAULT_MINICHECK_REVISION,
        device: str = "cpu",
        max_length: int = DEFAULT_MAX_MODEL_LEN,
        chunk_size: int = DEFAULT_CHUNK_SIZE_WORDS,
        batch_size: int = DEFAULT_BATCH_SIZE,
        default_threshold: float = 0.5,
        local_files_only: bool = True,
        allow_diagnostic_tokenizer: bool = False,
    ):
        self.allow_diagnostic_tokenizer = allow_diagnostic_tokenizer
        self.model_name = model_name
        self.revision = revision
        self.device = device
        self.max_length = max_length
        self.chunk_size = chunk_size
        self.batch_size = batch_size
        self.default_threshold = default_threshold
        self.local_files_only = local_files_only
        self._tokenizer = None
        self._model = None
        self._torch = None
        self.model_revision: Optional[str] = None
        self.load_error: Optional[str] = None
        self.load_latency_ms: float = 0.0

    def load(self) -> None:
        if self._model is not None:
            return
        t0 = time.perf_counter()
        try:
            import torch
            from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

            kwargs: Dict[str, Any] = {"local_files_only": self.local_files_only}
            if self.revision:
                kwargs["revision"] = self.revision

            sent_tokenize_with_newlines("Resource check.", self.allow_diagnostic_tokenizer)
            self._tokenizer = AutoTokenizer.from_pretrained(self.model_name, **kwargs)
            self._model = AutoModelForSeq2SeqLM.from_pretrained(self.model_name, **kwargs)
            self._model.to(self.device)
            self._model.eval()
            self._torch = torch
            self.model_revision = self.revision or getattr(self._model.config, "_commit_hash", None)
            self.load_error = None
        except Exception as exc:
            self.load_error = f"{type(exc).__name__}: {exc}"
            self._model = None
            raise
        finally:
            self.load_latency_ms = round((time.perf_counter() - t0) * 1000.0, 2)

    def _score_chunks(
        self, doc_chunks: Sequence[str], claim_text: str
    ) -> Tuple[float, List[float], int, bool]:
        eos = self._tokenizer.eos_token or "</s>"
        inputs = [format_minicheck_flan_t5_input(ch, claim_text, eos_token=eos) for ch in doc_chunks]

        max_full_len = 0
        any_truncated = False
        probs_per_chunk: List[float] = []
        label_ids = self._torch.tensor([NO_SUPPORT_TOKEN_ID, SUPPORT_TOKEN_ID], dtype=self._torch.long)

        for i in range(0, len(inputs), self.batch_size):
            batch_texts = inputs[i : i + self.batch_size]
            for bt in batch_texts:
                full_len = len(self._tokenizer.encode(bt, add_special_tokens=True))
                if full_len > max_full_len:
                    max_full_len = full_len
                if full_len > self.max_length:
                    any_truncated = True

            enc = self._tokenizer(
                batch_texts,
                max_length=self.max_length,
                truncation=True,
                padding=True,
                return_tensors="pt",
            ).to(self.device)
            dec_input = self._torch.zeros(
                (enc["input_ids"].size(0), 1), dtype=self._torch.long, device=self.device
            )
            with self._torch.no_grad():
                outputs = self._model(
                    input_ids=enc["input_ids"],
                    attention_mask=enc["attention_mask"],
                    decoder_input_ids=dec_input,
                )
                logits = outputs.logits[:, 0, :]
                label_logits = logits[:, label_ids.to(self.device)].cpu()
                label_probs = self._torch.nn.functional.softmax(label_logits, dim=-1)
                for p in label_probs[:, 1].tolist():
                    probs_per_chunk.append(float(p))

        max_prob = max(probs_per_chunk) if probs_per_chunk else 0.0
        return max_prob, probs_per_chunk, max_full_len, any_truncated

    def verify(
        self,
        claim_id: str,
        claim_text: str,
        evidence_text: str,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> ClaimVerificationOutput:
        meta = metadata or {}
        raw_eids = meta.get("evidence_ids")
        if raw_eids and isinstance(raw_eids, list):
            ev_ids = [str(x) for x in raw_eids if x]
        else:
            ev_ids = [str(meta.get("chunk_id", f"chunk_{claim_id}"))]

        if self._model is None:
            try:
                self.load()
            except Exception as exc:
                return ClaimVerificationOutput(
                    verifier_name=self.name,
                    model_revision=self.model_revision,
                    claim_id=claim_id,
                    evidence_ids=ev_ids,
                    verdict="unavailable",
                    error=f"Model unavailable: {exc}",
                )

        t0 = time.perf_counter()
        try:
            doc_chunks, sent_backend = chunk_document_words(evidence_text, chunk_size=self.chunk_size, allow_fallback=self.allow_diagnostic_tokenizer)
            max_prob, probs_per_chunk, max_full_len, any_truncated = self._score_chunks(doc_chunks, claim_text)
            pred = max_prob > self.default_threshold
            lat = round((time.perf_counter() - t0) * 1000.0, 3)
            return ClaimVerificationOutput(
                verifier_name=self.name,
                model_revision=self.model_revision,
                claim_id=claim_id,
                support_score=max_prob,
                contradiction_score=None,  # binary grounding model: low support != contradiction
                predicted_support=pred,
                verdict="supported" if pred else "unsupported",
                evidence_ids=ev_ids,
                input_token_count=max_full_len,
                truncated=any_truncated,
                latency_ms=lat,
                native_metadata={
                    "threshold": self.default_threshold,
                    "device": self.device,
                    "input_format": "predict: {doc}</s>{claim}",
                    "label_token_ids": [NO_SUPPORT_TOKEN_ID, SUPPORT_TOKEN_ID],
                    "chunk_size_words": self.chunk_size,
                    "num_chunks": len(doc_chunks),
                    "support_prob_per_chunk": probs_per_chunk,
                    "sentence_tokenizer": sent_backend,
                },
            )
        except Exception as exc:
            return ClaimVerificationOutput(
                verifier_name=self.name,
                model_revision=self.model_revision,
                claim_id=claim_id,
                evidence_ids=ev_ids,
                verdict="error",
                error=f"{type(exc).__name__}: {exc}",
            )

    def unload(self) -> None:
        self._model = None
        self._tokenizer = None
        gc.collect()
