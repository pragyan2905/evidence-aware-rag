"""
Adapter for specialized RAG grounding verifier `lytang/MiniCheck-Flan-T5-Large` (Part F).

Official inference protocol:
  - Seq2Seq binary factual consistency model (Flan-T5-Large, ~770M params, Apache-2.0 / MIT).
  - Prompt: `"predict: {claim} context: {document}"` (verified against Hugging Face model card).
  - Low support probability is NEVER conflated with explicit logical contradiction.
  - Supports local offline execution after caching; fails gracefully with explicit error if unavailable.
"""

import gc
import time
from typing import Any, Dict, Optional
from research.utility_study.configs import DEFAULT_MINICHECK_MODEL
from research.utility_study.schemas import ClaimVerificationOutput
from research.utility_study.verifiers.base import ClaimVerifier


class MiniCheckVerifierAdapter(ClaimVerifier):
    name = "MiniCheck-Flan-T5-Large"

    def __init__(
        self,
        model_name: str = DEFAULT_MINICHECK_MODEL,
        device: str = "cpu",
        max_length: int = 2048,
        default_threshold: float = 0.5,
        local_files_only: bool = False,
    ):
        self.model_name = model_name
        self.device = device
        self.max_length = max_length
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

            self._tokenizer = AutoTokenizer.from_pretrained(
                self.model_name, local_files_only=self.local_files_only,
            )
            self._model = AutoModelForSeq2SeqLM.from_pretrained(
                self.model_name, local_files_only=self.local_files_only,
            )
            self._model.to(self.device)
            self._model.eval()
            self._torch = torch
            self.model_revision = getattr(self._model.config, "_commit_hash", None)
            self.load_error = None
        except Exception as exc:
            self.load_error = f"{type(exc).__name__}: {exc}"
            self._model = None
            raise
        finally:
            self.load_latency_ms = round((time.perf_counter() - t0) * 1000.0, 2)

    def verify(
        self,
        claim_id: str,
        claim_text: str,
        evidence_text: str,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> ClaimVerificationOutput:
        meta = metadata or {}
        cid = meta.get("chunk_id", f"chunk_{claim_id}")
        if self._model is None:
            try:
                self.load()
            except Exception as exc:
                return ClaimVerificationOutput(
                    verifier_name=self.name,
                    claim_id=claim_id,
                    evidence_ids=[cid],
                    verdict="unavailable",
                    error=f"Model unavailable: {exc}",
                )

        # Official MiniCheck-Flan-T5-Large input format: "predict: {claim} context: {doc}"
        inp = f"predict: {claim_text.strip()} context: {evidence_text.strip()}"
        t0 = time.perf_counter()
        try:
            full_len = len(self._tokenizer.encode(inp, add_special_tokens=True))
            truncated = full_len > self.max_length
            enc = self._tokenizer(
                inp, return_tensors="pt", truncation=True, max_length=self.max_length,
            ).to(self.device)
            dec_input = self._torch.tensor([[self._model.config.decoder_start_token_id]], device=self.device)
            with self._torch.no_grad():
                logits = self._model(**enc, decoder_input_ids=dec_input).logits[0, 0]
            pos_id = self._tokenizer.encode("1", add_special_tokens=False)[0]
            neg_id = self._tokenizer.encode("0", add_special_tokens=False)[0]
            probs = self._torch.softmax(self._torch.tensor([logits[neg_id].item(), logits[pos_id].item()]), dim=0)
            p_support = round(float(probs[1].item()), 6)
            pred = p_support >= self.default_threshold
            lat = round((time.perf_counter() - t0) * 1000.0, 3)
            return ClaimVerificationOutput(
                verifier_name=self.name,
                model_revision=self.model_revision,
                claim_id=claim_id,
                support_score=p_support,
                contradiction_score=None,  # binary grounding model: low support != contradiction
                predicted_support=pred,
                verdict="supported" if pred else "unsupported",
                evidence_ids=[cid],
                input_token_count=full_len,
                truncated=truncated,
                latency_ms=lat,
                native_metadata={"threshold": self.default_threshold, "device": self.device},
            )
        except Exception as exc:
            return ClaimVerificationOutput(
                verifier_name=self.name,
                claim_id=claim_id,
                evidence_ids=[cid],
                verdict="error",
                error=f"{type(exc).__name__}: {exc}",
            )

    def unload(self) -> None:
        self._model = None
        self._tokenizer = None
        gc.collect()
