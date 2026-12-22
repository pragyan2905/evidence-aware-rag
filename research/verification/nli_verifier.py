"""
Component C: Local NLI Semantic Verification.

Scores each (mapped evidence chunk, atomic claim) pair using a pretrained local
Natural Language Inference (NLI) cross-encoder without training or paid APIs.

Default model:
  MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli (~184M params, MIT license)
  Trained on MNLI + FEVER + ANLI for factual entailment/contradiction detection.

Important methodological note:
  Softmax outputs stored in `scores` are raw model confidence values — they are
  NOT calibrated probabilities of factual correctness.
"""

import math
import time
from typing import Callable, Dict, List, Optional, Protocol, Sequence, Tuple

from research.verification.schemas import (
    EvidenceMapping,
    NLILabel,
    NLIVerificationResult,
)

DEFAULT_NLI_MODEL = "MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli"
EXPECTED_LABELS = {label.value for label in NLILabel}


class _ChunkMetadataLike(Protocol):
    chunk_id: str


class _ChunkLike(Protocol):
    metadata: _ChunkMetadataLike
    text: str


def _softmax(logits: Sequence[float]) -> List[float]:
    if not logits:
        return []
    m = max(logits)
    exps = [math.exp(x - m) for x in logits]
    total = sum(exps)
    return [x / total for x in exps]


def resolve_label_map(id2label: Dict[int | str, str]) -> Dict[int, NLILabel]:
    """
    Maps Hugging Face model config `id2label` indices to our canonical NLILabel enum.
    Avoids silently assuming class order across different NLI checkpoints.
    """
    resolved: Dict[int, NLILabel] = {}
    for raw_idx, raw_name in id2label.items():
        idx = int(raw_idx)
        name = raw_name.strip().lower()
        if "entail" in name:
            resolved[idx] = NLILabel.ENTAILMENT
        elif "contradict" in name:
            resolved[idx] = NLILabel.CONTRADICTION
        elif "neutral" in name:
            resolved[idx] = NLILabel.NEUTRAL
        else:
            raise ValueError(f"Unrecognized NLI label in model config: {raw_name!r}")

    found_values = {lbl.value for lbl in resolved.values()}
    if found_values != EXPECTED_LABELS:
        raise ValueError(
            f"Expected NLI labels {sorted(EXPECTED_LABELS)}, got {sorted(found_values)} "
            f"from id2label={id2label!r}"
        )
    return resolved


def aggregate_claim_nli(results: Sequence[NLIVerificationResult]) -> NLIVerificationResult:
    """
    Aggregates per-chunk NLI predictions into one claim-level result while preserving
    the triggering evidence_chunk_id and raw scores.

    Precedence (conservative for technical reliability):
      1. Contradiction (highest contradiction score wins)
      2. Entailment    (highest entailment score wins)
      3. Neutral       (highest neutral score wins)
    """
    if not results:
        return NLIVerificationResult(
            claim_id="",
            evidence_chunk_id=None,
            label=NLILabel.NEUTRAL,
            scores={},
            model_name="no_results",
            latency_ms=0.0,
        )

    total_latency = round(sum(r.latency_ms for r in results), 3)

    contradictions = [r for r in results if r.label == NLILabel.CONTRADICTION]
    if contradictions:
        best = max(contradictions, key=lambda r: r.scores.get(NLILabel.CONTRADICTION.value, 0.0))
        return best.model_copy(update={"latency_ms": total_latency})

    entailments = [r for r in results if r.label == NLILabel.ENTAILMENT]
    if entailments:
        best = max(entailments, key=lambda r: r.scores.get(NLILabel.ENTAILMENT.value, 0.0))
        return best.model_copy(update={"latency_ms": total_latency})

    best = max(results, key=lambda r: r.scores.get(NLILabel.NEUTRAL.value, 0.0))
    return best.model_copy(update={"latency_ms": total_latency})


def _select_device(requested_device: Optional[str]) -> str:
    if requested_device:
        return requested_device
    try:
        import torch

        if hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
            return "mps"
    except ImportError:
        pass
    return "cpu"


class LocalNLIVerifier:
    """
    Pretrained local NLI verifier using Hugging Face Transformers.
    Lazy-loads model weights on first call to `verify_pair` (or via `load()`).
    An optional `score_pairs_fn` can be injected for deterministic unit tests.
    """

    def __init__(
        self,
        model_name: str = DEFAULT_NLI_MODEL,
        device: Optional[str] = None,
        max_length: int = 768,
        local_files_only: bool = False,
        score_pairs_fn: Optional[Callable[[List[Tuple[str, str]]], List[Dict[str, float]]]] = None,
    ):
        self.model_name = model_name
        self.device = _select_device(device)
        self.max_length = max_length
        self.local_files_only = local_files_only
        self._score_pairs_fn = score_pairs_fn

        self._tokenizer = None
        self._model = None
        self._label_map: Optional[Dict[int, NLILabel]] = None

    def load(self) -> None:
        """Loads tokenizer and NLI sequence classification model onto the selected device."""
        if self._score_pairs_fn is not None or self._model is not None:
            return

        try:
            import torch
            from transformers import AutoModelForSequenceClassification, AutoTokenizer
        except ImportError as e:
            raise RuntimeError(
                "LocalNLIVerifier requires 'torch', 'transformers', 'sentencepiece', and 'protobuf'. "
                f"Import failed: {e}"
            ) from e

        self._tokenizer = AutoTokenizer.from_pretrained(
            self.model_name,
            local_files_only=self.local_files_only,
        )
        self._model = AutoModelForSequenceClassification.from_pretrained(
            self.model_name,
            local_files_only=self.local_files_only,
        )
        self._label_map = resolve_label_map(self._model.config.id2label)
        self._model.to(self.device)
        self._model.eval()
        self._torch = torch

    def _score_pairs(self, pairs: List[Tuple[str, str]]) -> List[Dict[str, float]]:
        if not pairs:
            return []

        if self._score_pairs_fn is not None:
            return self._score_pairs_fn(pairs)

        self.load()
        premises = [p[0] for p in pairs]
        hypotheses = [p[1] for p in pairs]

        encoded = self._tokenizer(
            premises,
            hypotheses,
            padding=True,
            truncation="only_first",
            max_length=self.max_length,
            return_tensors="pt",
        )
        encoded = {k: v.to(self.device) for k, v in encoded.items()}

        with self._torch.no_grad():
            outputs = self._model(**encoded)
            logits_batch = outputs.logits.detach().cpu().tolist()

        results: List[Dict[str, float]] = []
        for logits in logits_batch:
            probs = _softmax(logits)
            score_dict = {
                self._label_map[i].value: round(probs[i], 6)
                for i in range(len(probs))
            }
            results.append(score_dict)
        return results

    def verify_pair(
        self,
        claim_id: str,
        premise: str,
        hypothesis: str,
        evidence_chunk_id: Optional[str] = None,
    ) -> NLIVerificationResult:
        """
        Verifies a single (premise=evidence, hypothesis=claim) pair.
        Preserves exact premise -> hypothesis order required by MNLI/FEVER models.
        """
        if not premise or not premise.strip():
            return NLIVerificationResult(
                claim_id=claim_id,
                evidence_chunk_id=evidence_chunk_id,
                label=NLILabel.NEUTRAL,
                scores={},
                model_name="skipped_empty_premise",
                latency_ms=0.0,
            )

        t0 = time.perf_counter()
        scores = self._score_pairs([(premise.strip(), hypothesis.strip())])[0]
        latency_ms = round((time.perf_counter() - t0) * 1000.0, 3)

        best_label_str = max(scores, key=scores.get)
        return NLIVerificationResult(
            claim_id=claim_id,
            evidence_chunk_id=evidence_chunk_id,
            label=NLILabel(best_label_str),
            scores=scores,
            model_name=self.model_name,
            latency_ms=latency_ms,
        )

    def verify_claim_mappings(
        self,
        mappings: Sequence[EvidenceMapping],
        evidence_chunks: Sequence[_ChunkLike],
    ) -> Tuple[List[NLIVerificationResult], List[NLIVerificationResult]]:
        """
        Verifies every mapped (claim, evidence chunk) pair in one batched pass.

        Returns:
          (pair_results, aggregated_claim_results)
        Claims without valid mapped chunks are explicitly marked NEUTRAL without
        calling the NLI model on unrelated context.
        """
        evidence_by_id = {c.metadata.chunk_id: c for c in evidence_chunks}

        pending_meta: List[Tuple[int, str, str]] = []
        pending_pairs: List[Tuple[str, str]] = []
        results_by_claim: Dict[str, List[NLIVerificationResult]] = {}

        for mapping in mappings:
            results_by_claim[mapping.claim_id] = []
            valid_chunks = [
                evidence_by_id[cid]
                for cid in mapping.evidence_chunk_ids
                if cid in evidence_by_id and evidence_by_id[cid].text.strip()
            ]
            if not valid_chunks:
                results_by_claim[mapping.claim_id].append(
                    NLIVerificationResult(
                        claim_id=mapping.claim_id,
                        evidence_chunk_id=None,
                        label=NLILabel.NEUTRAL,
                        scores={},
                        model_name="skipped_no_mapped_evidence",
                        latency_ms=0.0,
                    )
                )
                continue

            for chunk in valid_chunks:
                pending_meta.append((len(pending_pairs), mapping.claim_id, chunk.metadata.chunk_id))
                pending_pairs.append((chunk.text.strip(), mapping.claim_text.strip()))

        if pending_pairs:
            t0 = time.perf_counter()
            all_scores = self._score_pairs(pending_pairs)
            per_pair_ms = round(((time.perf_counter() - t0) * 1000.0) / len(pending_pairs), 3)

            for idx, claim_id, chunk_id in pending_meta:
                scores = all_scores[idx]
                best_label_str = max(scores, key=scores.get)
                results_by_claim[claim_id].append(
                    NLIVerificationResult(
                        claim_id=claim_id,
                        evidence_chunk_id=chunk_id,
                        label=NLILabel(best_label_str),
                        scores=scores,
                        model_name=self.model_name,
                        latency_ms=per_pair_ms,
                    )
                )

        pair_results: List[NLIVerificationResult] = []
        aggregated_results: List[NLIVerificationResult] = []
        for mapping in mappings:
            claim_res = results_by_claim[mapping.claim_id]
            pair_results.extend(claim_res)
            aggregated_results.append(aggregate_claim_nli(claim_res))

        return pair_results, aggregated_results
