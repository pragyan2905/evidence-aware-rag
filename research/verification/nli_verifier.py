"""
Step 6 / Component C: Local NLI Semantic Verification.

Scores each (mapped evidence chunk, atomic claim) pair using a pretrained local
Natural Language Inference (NLI) cross-encoder without training, paid APIs, or
coupling to deterministic attribute verifiers (preserving strict E1 vs E2 vs E3
experimental independence).

Default model:
  MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli (~184M params, MIT license)
  Trained on MNLI + FEVER + ANLI for factual entailment/contradiction detection.

Important methodological notes:
  1. Softmax outputs stored in `scores` are raw model confidence values — they
     are NOT calibrated probabilities of factual correctness.
  2. Multi-passage aggregation (`contradiction > entailment > neutral`) checks
     per-passage support/conflict. A high max-entailment score across one
     passage does NOT establish conjunctive multi-clause support when a claim
     synthesizes requirements spread across multiple passages.
"""

import glob
import math
import os
import time
from typing import Any, Callable, Dict, List, Optional, Protocol, Sequence, Tuple

from research.verification.schemas import (
    EvidenceMapping,
    NLILabel,
    NLIVerificationResult,
)

DEFAULT_NLI_MODEL = "MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli"
EXPECTED_LABELS = {label.value for label in NLILabel}

# Reuse loaded (tokenizer, model, label_map, revision) across LocalNLIVerifier
# instances on the same (model_name, device, local_files_only) key to save memory
# and avoid repeated ~1.1s weight loads on 16 GB Apple Silicon.
_MODEL_CACHE: Dict[Tuple[str, str, bool], Tuple[Any, Any, Dict[int, NLILabel], Optional[str]]] = {}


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


def _resolve_local_hf_snapshot(model_name: str) -> Tuple[str, Optional[str]]:
    """
    Resolves a cached Hugging Face repo to its local snapshot directory and git
    revision hash so offline loading skips remote `adapter_config.json` HEAD
    retries (~23s saved in offline environments).
    """
    if os.path.isdir(model_name):
        return model_name, None
    hf_home = os.environ.get("HF_HOME", os.path.expanduser("~/.cache/huggingface"))
    hub_dir = os.environ.get("HF_HUB_CACHE", os.path.join(hf_home, "hub"))
    repo_dir = os.path.join(hub_dir, "models--" + model_name.replace("/", "--"))
    if not os.path.isdir(repo_dir):
        return model_name, None
    rev: Optional[str] = None
    refs_main = os.path.join(repo_dir, "refs", "main")
    if os.path.isfile(refs_main):
        with open(refs_main, "r", encoding="utf-8") as f:
            rev = f.read().strip() or None
    elif os.path.isdir(os.path.join(repo_dir, "refs")):
        refs = sorted(glob.glob(os.path.join(repo_dir, "refs", "*")))
        if refs:
            with open(refs[0], "r", encoding="utf-8") as f:
                rev = f.read().strip() or None
    if rev:
        snap = os.path.join(repo_dir, "snapshots", rev)
        if os.path.isdir(snap):
            return snap, rev
    snaps = sorted(glob.glob(os.path.join(repo_dir, "snapshots", "*")))
    if snaps:
        return snaps[-1], rev or os.path.basename(snaps[-1])
    return model_name, rev


def aggregate_claim_nli(
    results: Sequence[NLIVerificationResult],
    strategy: str = "contradiction_precedence",
) -> NLIVerificationResult:
    """
    Aggregates per-passage (or per-window) NLI predictions into one claim-level
    result while preserving all evaluated evidence_chunk_ids, metadata, and raw scores.

    Precedence (conservative for technical reliability; see paper/research_log.md [LOG-09, LOG-18]):
      1. Inference error (`inference_error` — separated from factual contradictions)
      2. Contradiction   (highest contradiction score wins)
      3. Entailment      (highest entailment score wins; limitation: does NOT prove
                          multi-passage conjunctive support across split clauses)
      4. Neutral         (highest neutral score wins)
    """
    if not results:
        return NLIVerificationResult(
            claim_id="",
            evidence_chunk_id=None,
            evidence_chunk_ids=[],
            label=NLILabel.NEUTRAL,
            scores={},
            raw_logits={},
            model_name="no_results",
            inference_status="skipped_no_mapped_evidence",
            aggregation_strategy=strategy,
            latency_ms=0.0,
        )

    total_latency = round(sum(r.latency_ms for r in results), 3)
    all_cids: List[str] = []
    seen_cids = set()
    for r in results:
        for cid in (r.evidence_chunk_ids or ([r.evidence_chunk_id] if r.evidence_chunk_id else [])):
            if cid and cid not in seen_cids:
                seen_cids.add(cid)
                all_cids.append(cid)
    all_specs = sorted({s for r in results for s in r.source_specs})
    all_rels = sorted({rel for r in results for rel in r.releases})
    any_truncated = any(r.truncated for r in results)
    total_windows = sum(r.context_window_count for r in results)

    errors = [r for r in results if r.inference_status == "inference_error"]
    contradictions = [r for r in results if r.inference_status == "ok" and r.label == NLILabel.CONTRADICTION]
    entailments = [r for r in results if r.inference_status == "ok" and r.label == NLILabel.ENTAILMENT]

    if contradictions:
        best = max(contradictions, key=lambda r: r.scores.get(NLILabel.CONTRADICTION.value, 0.0))
    elif errors and not entailments:
        best = errors[0]
    elif entailments:
        best = max(entailments, key=lambda r: r.scores.get(NLILabel.ENTAILMENT.value, 0.0))
    else:
        best = max(results, key=lambda r: r.scores.get(NLILabel.NEUTRAL.value, 0.0))

    return best.model_copy(
        update={
            "evidence_chunk_ids": all_cids,
            "source_specs": all_specs or best.source_specs,
            "releases": all_rels or best.releases,
            "truncated": any_truncated,
            "context_window_count": total_windows,
            "aggregation_strategy": strategy if len(results) > 1 else best.aggregation_strategy,
            "latency_ms": total_latency,
        }
    )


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
    Lazy-loads and caches model weights on first inference call (or via `load()`).
    An optional `score_pairs_fn` can be injected for deterministic mocked unit tests.
    """

    def __init__(
        self,
        model_name: str = DEFAULT_NLI_MODEL,
        device: Optional[str] = None,
        # Raised from 512 after dev_pilot truncation inspection; pairs with
        # sliding-window splitting when premises exceed max_length (paper/research_log.md [LOG-04, LOG-18]).
        max_length: int = 768,
        batch_size: int = 16,
        max_windows_per_pair: int = 8,
        local_files_only: bool = False,
        score_pairs_fn: Optional[Callable[[List[Tuple[str, str]]], List[Dict[str, float]]]] = None,
    ):
        self.model_name = model_name
        self.device = _select_device(device)
        self.max_length = max_length
        self.batch_size = max(1, batch_size)
        self.max_windows_per_pair = max(1, max_windows_per_pair)
        self.local_files_only = local_files_only
        self._score_pairs_fn = score_pairs_fn

        self._tokenizer = None
        self._model = None
        self._label_map: Optional[Dict[int, NLILabel]] = None
        self.model_revision: Optional[str] = None
        self._torch = None

    def load(self) -> None:
        """Loads (or reuses cached) tokenizer and NLI model onto the selected device."""
        if self._score_pairs_fn is not None or self._model is not None:
            return

        cache_key = (self.model_name, self.device, self.local_files_only)
        if cache_key in _MODEL_CACHE:
            import torch

            tok, model, lmap, rev = _MODEL_CACHE[cache_key]
            self._tokenizer = tok
            self._model = model
            self._label_map = lmap
            self.model_revision = rev
            self._torch = torch
            return

        try:
            import torch
            from transformers import AutoModelForSequenceClassification, AutoTokenizer
        except ImportError as e:
            raise RuntimeError(
                "LocalNLIVerifier requires 'torch', 'transformers', 'sentencepiece', and 'protobuf'. "
                f"Import failed: {e}"
            ) from e

        load_target = self.model_name
        resolved_rev: Optional[str] = None
        if self.local_files_only:
            load_target, resolved_rev = _resolve_local_hf_snapshot(self.model_name)

        self._tokenizer = AutoTokenizer.from_pretrained(
            load_target,
            local_files_only=self.local_files_only,
        )
        self._model = AutoModelForSequenceClassification.from_pretrained(
            load_target,
            local_files_only=self.local_files_only,
        )
        self._label_map = resolve_label_map(self._model.config.id2label)
        self._model.to(self.device)
        self._model.eval()
        self._torch = torch
        self.model_revision = resolved_rev or getattr(self._model.config, "_commit_hash", None)

        _MODEL_CACHE[cache_key] = (
            self._tokenizer,
            self._model,
            self._label_map,
            self.model_revision,
        )

    def _expand_pair_windows(self, premise: str, hypothesis: str) -> Tuple[List[str], bool]:
        """
        Checks token length of (premise, hypothesis). If it fits within `max_length`,
        returns ([premise], False). Otherwise splits the premise into overlapping token
        windows (decoded back cleanly) so later clauses are not silently truncated.
        """
        if self._tokenizer is None:
            return [premise], False

        hyp_ids = self._tokenizer.encode(hypothesis, add_special_tokens=False)
        prem_ids = self._tokenizer.encode(premise, add_special_tokens=False)
        # Reserve 4 special tokens ([CLS], [SEP], [SEP], safety margin)
        avail = max(32, self.max_length - len(hyp_ids) - 4)

        if len(prem_ids) <= avail:
            return [premise], False

        stride = max(16, avail // 4)
        step = max(16, avail - stride)
        windows: List[str] = []
        hit_cap = False
        pos = 0
        while pos < len(prem_ids):
            if len(windows) >= self.max_windows_per_pair:
                hit_cap = True
                break
            chunk_ids = prem_ids[pos : pos + avail]
            windows.append(self._tokenizer.decode(chunk_ids, skip_special_tokens=True).strip())
            if pos + avail >= len(prem_ids):
                break
            pos += step
        return windows or [premise], hit_cap

    def _score_pairs_with_logits(
        self, pairs: List[Tuple[str, str]]
    ) -> List[Tuple[Dict[str, float], Dict[str, float]]]:
        """
        Scores `(premise, hypothesis)` pairs in micro-batches, returning a list of
        `(softmax_scores, raw_logits)` dicts keyed by canonical NLILabel string.
        """
        if not pairs:
            return []

        if self._score_pairs_fn is not None:
            score_dicts = self._score_pairs_fn(pairs)
            return [(sd, {}) for sd in score_dicts]

        self.load()
        outputs_all: List[Tuple[Dict[str, float], Dict[str, float]]] = []

        for start in range(0, len(pairs), self.batch_size):
            batch = pairs[start : start + self.batch_size]
            premises = [p[0] for p in batch]
            hypotheses = [p[1] for p in batch]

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

            for logits in logits_batch:
                probs = _softmax(logits)
                raw_dict = {
                    self._label_map[i].value: round(float(logits[i]), 6)
                    for i in range(len(logits))
                }
                score_dict = {
                    self._label_map[i].value: round(float(probs[i]), 6)
                    for i in range(len(probs))
                }
                outputs_all.append((score_dict, raw_dict))

        return outputs_all

    def _score_pairs(self, pairs: List[Tuple[str, str]]) -> List[Dict[str, float]]:
        """Backward-compatible wrapper returning only softmax score dicts."""
        return [sd for sd, _ in self._score_pairs_with_logits(pairs)]

    def verify_pair(
        self,
        claim_id: str,
        premise: str,
        hypothesis: str,
        evidence_chunk_id: Optional[str] = None,
        source_specs: Optional[Sequence[str]] = None,
        releases: Optional[Sequence[str]] = None,
    ) -> NLIVerificationResult:
        """
        Verifies a single (premise=evidence, hypothesis=claim) pair.
        Preserves exact premise -> hypothesis order, records raw logits + softmax
        scores, slides windows across oversized premises instead of silently truncating,
        and separates runtime inference failures from factual contradictions.
        """
        cids = [evidence_chunk_id] if evidence_chunk_id else []
        specs = list(source_specs or [])
        rels = list(releases or [])

        if not premise or not premise.strip():
            return NLIVerificationResult(
                claim_id=claim_id,
                evidence_chunk_id=evidence_chunk_id,
                evidence_chunk_ids=cids,
                source_specs=specs,
                releases=rels,
                label=NLILabel.NEUTRAL,
                scores={},
                raw_logits={},
                model_name="skipped_empty_premise",
                inference_status="skipped_empty_premise",
                latency_ms=0.0,
            )

        t0 = time.perf_counter()
        try:
            if self._score_pairs_fn is None:
                self.load()
                prem_windows, truncated = self._expand_pair_windows(premise.strip(), hypothesis.strip())
            else:
                prem_windows, truncated = [premise.strip()], False

            pair_inputs = [(w, hypothesis.strip()) for w in prem_windows]
            scored = self._score_pairs_with_logits(pair_inputs)
            latency_ms = round((time.perf_counter() - t0) * 1000.0, 3)

            win_results: List[NLIVerificationResult] = []
            for idx, (scores, raw_logits) in enumerate(scored):
                best_label_str = max(scores, key=scores.get)
                win_results.append(
                    NLIVerificationResult(
                        claim_id=claim_id,
                        evidence_chunk_id=evidence_chunk_id,
                        evidence_chunk_ids=cids,
                        source_specs=specs,
                        releases=rels,
                        label=NLILabel(best_label_str),
                        scores=scores,
                        raw_logits=raw_logits,
                        model_name=self.model_name,
                        model_revision=self.model_revision,
                        inference_status="ok",
                        truncated=truncated,
                        context_window_count=1,
                        aggregation_strategy="sliding_window_max" if len(scored) > 1 else "single_pair",
                        latency_ms=latency_ms if idx == 0 else 0.0,
                    )
                )

            if len(win_results) == 1:
                return win_results[0]
            return aggregate_claim_nli(win_results, strategy="sliding_window_max")

        except Exception as exc:
            latency_ms = round((time.perf_counter() - t0) * 1000.0, 3)
            return NLIVerificationResult(
                claim_id=claim_id,
                evidence_chunk_id=evidence_chunk_id,
                evidence_chunk_ids=cids,
                source_specs=specs,
                releases=rels,
                label=NLILabel.NEUTRAL,
                scores={},
                raw_logits={},
                model_name=self.model_name,
                model_revision=self.model_revision,
                inference_status="inference_error",
                error_message=f"{type(exc).__name__}: {exc}",
                latency_ms=latency_ms,
            )

    def verify_claim_mappings(
        self,
        mappings: Sequence[EvidenceMapping],
        evidence_chunks: Sequence[_ChunkLike],
    ) -> Tuple[List[NLIVerificationResult], List[NLIVerificationResult]]:
        """
        Verifies every mapped (claim, evidence chunk) pair in batched inference passes.

        Returns:
          (pair_results, aggregated_claim_results)
        Claims without valid mapped chunks are explicitly marked NEUTRAL with
        `inference_status='skipped_no_mapped_evidence'` without calling the model.
        """
        evidence_by_id = {c.metadata.chunk_id: c for c in evidence_chunks}

        # Pre-load once before window expansion if using real model
        if self._score_pairs_fn is None:
            try:
                self.load()
            except Exception as exc:
                err_msg = f"{type(exc).__name__}: {exc}"
                pair_errs: List[NLIVerificationResult] = []
                agg_errs: List[NLIVerificationResult] = []
                for m in mappings:
                    r = NLIVerificationResult(
                        claim_id=m.claim_id,
                        evidence_chunk_ids=list(m.evidence_chunk_ids),
                        source_specs=list(m.source_specs),
                        releases=list(m.releases),
                        label=NLILabel.NEUTRAL,
                        scores={},
                        raw_logits={},
                        model_name=self.model_name,
                        inference_status="inference_error",
                        error_message=err_msg,
                        latency_ms=0.0,
                    )
                    pair_errs.append(r)
                    agg_errs.append(r)
                return pair_errs, agg_errs

        # Each pending window tracks: (claim_id, chunk_id, chunk_truncated, total_win_for_chunk, specs, rels)
        pending_meta: List[Tuple[str, str, bool, int, List[str], List[str]]] = []
        pending_pairs: List[Tuple[str, str]] = []
        results_by_claim: Dict[str, List[NLIVerificationResult]] = {}
        mapping_by_id: Dict[str, EvidenceMapping] = {m.claim_id: m for m in mappings}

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
                        evidence_chunk_ids=[],
                        source_specs=list(mapping.source_specs),
                        releases=list(mapping.releases),
                        label=NLILabel.NEUTRAL,
                        scores={},
                        raw_logits={},
                        model_name="skipped_no_mapped_evidence",
                        inference_status="skipped_no_mapped_evidence",
                        latency_ms=0.0,
                    )
                )
                continue

            for chunk in valid_chunks:
                c_meta = getattr(chunk, "metadata", None)
                c_specs = [getattr(c_meta, "ts_number", "")] if getattr(c_meta, "ts_number", None) else list(mapping.source_specs)
                c_rels = [getattr(c_meta, "release_version", "")] if getattr(c_meta, "release_version", None) else list(mapping.releases)
                if self._score_pairs_fn is None:
                    windows, hit_cap = self._expand_pair_windows(chunk.text.strip(), mapping.claim_text.strip())
                else:
                    windows, hit_cap = [chunk.text.strip()], False

                for w in windows:
                    pending_meta.append((
                        mapping.claim_id,
                        chunk.metadata.chunk_id,
                        hit_cap,
                        len(windows),
                        c_specs,
                        c_rels,
                    ))
                    pending_pairs.append((w, mapping.claim_text.strip()))

        if pending_pairs:
            t0 = time.perf_counter()
            try:
                all_scored = self._score_pairs_with_logits(pending_pairs)
                per_win_ms = round(((time.perf_counter() - t0) * 1000.0) / len(pending_pairs), 3)

                # Group windows belonging to the same (claim_id, chunk_id)
                chunk_win_groups: Dict[Tuple[str, str], List[NLIVerificationResult]] = {}
                chunk_order: Dict[str, List[str]] = {m.claim_id: [] for m in mappings}

                for idx, (claim_id, chunk_id, hit_cap, total_w, c_specs, c_rels) in enumerate(pending_meta):
                    scores, raw_logits = all_scored[idx]
                    best_label_str = max(scores, key=scores.get)
                    key = (claim_id, chunk_id)
                    if key not in chunk_win_groups:
                        chunk_win_groups[key] = []
                        chunk_order[claim_id].append(chunk_id)
                    chunk_win_groups[key].append(
                        NLIVerificationResult(
                            claim_id=claim_id,
                            evidence_chunk_id=chunk_id,
                            evidence_chunk_ids=[chunk_id],
                            source_specs=c_specs,
                            releases=c_rels,
                            label=NLILabel(best_label_str),
                            scores=scores,
                            raw_logits=raw_logits,
                            model_name=self.model_name,
                            model_revision=self.model_revision,
                            inference_status="ok",
                            truncated=hit_cap,
                            context_window_count=1,
                            aggregation_strategy="sliding_window_max" if total_w > 1 else "single_pair",
                            latency_ms=per_win_ms,
                        )
                    )

                for claim_id, cids in chunk_order.items():
                    for cid in cids:
                        wins = chunk_win_groups[(claim_id, cid)]
                        if len(wins) == 1:
                            results_by_claim[claim_id].append(wins[0])
                        else:
                            results_by_claim[claim_id].append(
                                aggregate_claim_nli(wins, strategy="sliding_window_max")
                            )
            except Exception as exc:
                total_ms = round((time.perf_counter() - t0) * 1000.0, 3)
                err_msg = f"{type(exc).__name__}: {exc}"
                for claim_id in results_by_claim:
                    if not results_by_claim[claim_id]:
                        m = mapping_by_id[claim_id]
                        results_by_claim[claim_id].append(
                            NLIVerificationResult(
                                claim_id=claim_id,
                                evidence_chunk_id=m.evidence_chunk_ids[0] if m.evidence_chunk_ids else None,
                                evidence_chunk_ids=list(m.evidence_chunk_ids),
                                source_specs=list(m.source_specs),
                                releases=list(m.releases),
                                label=NLILabel.NEUTRAL,
                                scores={},
                                raw_logits={},
                                model_name=self.model_name,
                                model_revision=self.model_revision,
                                inference_status="inference_error",
                                error_message=err_msg,
                                latency_ms=total_ms,
                            )
                        )

        pair_results: List[NLIVerificationResult] = []
        aggregated_results: List[NLIVerificationResult] = []
        for mapping in mappings:
            claim_res = results_by_claim[mapping.claim_id]
            pair_results.extend(claim_res)
            aggregated_results.append(
                aggregate_claim_nli(claim_res, strategy="contradiction_precedence")
            )

        return pair_results, aggregated_results
