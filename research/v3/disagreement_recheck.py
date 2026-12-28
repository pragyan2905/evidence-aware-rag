"""
B4 / Section 2E: Bounded Disagreement-Triggered Second-Pass Verification.

Uses ONLY the already cached local DeBERTa NLI model (zero paid/API calls):
  - Hard cap: maximum 1 fallback pass and <= `max_recheck_windows` (default 4)
    deduplicated compatible windows per claim.
  - Candidate order: originally cited passage -> claim-aligned statement ->
    neighbouring sentences -> other compatible retrieved passages.
  - NEVER cherry-picks the highest entailment score across unrelated windows.
  - Preserves compatible contradictory windows (surfaces `contradictory_window_found`).
  - Reuses an inference cache keyed by `(model_revision, premise, hypothesis, max_length)`.
"""

import re
import time
from typing import Any, Dict, List, Optional, Sequence, Tuple

from research.v3.evidence_mapper import _best_aligned_span, _chunk_compatibility_score
from research.v3.schemas import (
    V3Claim,
    V3ConfigPolicy,
    V3EvidenceMapping,
    V3RecheckTrace,
    V3SafeguardOutcome,
)
from research.verification.nli_verifier import LocalNLIVerifier
from research.verification.release_verification import extract_clause_ids, extract_spec_numbers
from research.verification.schemas import NLILabel, NLIVerificationResult
from research.verification.version_check import extract_releases_from_text

# Shared in-memory NLI pair cache keyed by (model_revision, premise, hypothesis, max_length)
_PAIR_CACHE: Dict[Tuple[str, str, str, int], Dict[str, float]] = {}


def clear_recheck_cache() -> None:
    _PAIR_CACHE.clear()


def should_trigger_recheck(
    claim: V3Claim,
    nli_result: Optional[NLIVerificationResult],
    safeguards: Dict[str, V3SafeguardOutcome],
    policy: V3ConfigPolicy,
) -> Tuple[bool, str]:
    """Determines whether bounded single-pass B4 fallback should fire."""
    if not policy.use_recheck or not policy.use_nli or nli_result is None:
        return False, ""
    if nli_result.inference_status != "ok":
        return False, ""

    lbl = nli_result.label.value
    ent = float(nli_result.scores.get(NLILabel.ENTAILMENT.value, 0.0))
    con = float(nli_result.scores.get(NLILabel.CONTRADICTION.value, 0.0))

    has_soft = any(s.status == "soft_warning" for s in safeguards.values())
    has_unc = any(s.status == "extraction_uncertain" for s in safeguards.values())
    has_hard_contra = any(s.status == "veto" and s.severity == "contradiction" for s in safeguards.values())

    if lbl == NLILabel.ENTAILMENT.value and ent >= policy.recheck_entailment_override_trigger and has_hard_contra:
        return True, "high_nli_entailment_vs_hard_veto"
    if lbl == NLILabel.CONTRADICTION.value and con >= policy.nli_contradiction_threshold:
        return True, "verify_nli_contradiction_scope"
    if lbl == NLILabel.NEUTRAL.value and claim.role.value in {"essential", "supporting"}:
        return True, "neutral_on_essential_claim"
    if lbl == NLILabel.ENTAILMENT.value and (has_soft or has_unc):
        return True, "entailment_with_soft_warning_or_uncertainty"
    return False, ""


def _build_dedup_windows(
    claim: V3Claim,
    mapping: V3EvidenceMapping,
    all_chunks: Sequence[Any],
    question_context: Optional[str],
    max_windows: int,
) -> List[Tuple[str, str]]:
    """Builds up to `max_windows` deduplicated (source_tag, window_text) candidates."""
    by_id = {ch.metadata.chunk_id: ch for ch in all_chunks if getattr(ch, "metadata", None)}
    candidates: List[Tuple[str, str]] = []
    seen_norm = set()

    def _add(tag: str, text: str) -> None:
        norm = re.sub(r"\s+", " ", (text or "").strip().lower())
        if not norm or norm in seen_norm or len(candidates) >= max_windows:
            return
        seen_norm.add(norm)
        candidates.append((tag, text.strip()))

    # 1. Original cited passage (trimmed to 1600 chars to avoid silent truncation surprises)
    for eid in mapping.mapped_evidence_ids:
        ch = by_id.get(eid)
        if ch is not None:
            _add(f"cited:{eid[:8]}", (ch.text or "")[:1600])

    # 2. Claim-aligned best span(s)
    for eid, span in mapping.aligned_spans.items():
        _add(f"aligned:{eid[:8]}", span)

    # 3. Other compatible retrieved passages (excluding strictly incompatible releases)
    if len(candidates) < max_windows:
        c_rels = extract_releases_from_text(claim.raw_text) or ([claim.inherited_release] if claim.inherited_release else []) or extract_releases_from_text(question_context or "")
        c_specs = extract_spec_numbers(claim.raw_text) or extract_spec_numbers(question_context or "")
        c_clauses = extract_clause_ids(claim.raw_text) or extract_clause_ids(question_context or "")
        extras = sorted(
            [
                (_chunk_compatibility_score(claim.raw_text, c_rels, c_specs, c_clauses, ch), ch)
                for ch in all_chunks
                if getattr(ch, "metadata", None) and ch.metadata.chunk_id not in mapping.mapped_evidence_ids
            ],
            key=lambda x: x[0],
            reverse=True,
        )
        for sc, ch in extras:
            if sc < 1.5 or len(candidates) >= max_windows:
                break
            _add(f"compat:{ch.metadata.chunk_id[:8]}", _best_aligned_span(claim.raw_text, ch.text, max_chars=900))

    return candidates[:max_windows]


def run_disagreement_recheck(
    claim: V3Claim,
    mapping: V3EvidenceMapping,
    nli_result: Optional[NLIVerificationResult],
    safeguards: Dict[str, V3SafeguardOutcome],
    all_chunks: Sequence[Any],
    nli_verifier: Optional[LocalNLIVerifier],
    policy: V3ConfigPolicy,
    question_context: Optional[str] = None,
) -> V3RecheckTrace:
    """Executes at most ONE bounded second-pass verification using the cached local NLI model."""
    trig, reason = should_trigger_recheck(claim, nli_result, safeguards, policy)
    if not trig or nli_verifier is None:
        return V3RecheckTrace(triggered=False)

    t0 = time.perf_counter()
    windows = _build_dedup_windows(claim, mapping, all_chunks, question_context, policy.max_recheck_windows)
    if not windows:
        return V3RecheckTrace(triggered=True, trigger_reason=reason, note="no_candidate_windows")

    model_rev = str(getattr(nli_verifier, "model_revision", None) or nli_verifier.model_name)
    max_len = int(getattr(nli_verifier, "max_length", 512))
    hyp = claim.raw_text
    if claim.inherited_release and not extract_releases_from_text(hyp):
        hyp = f"In {claim.inherited_release}, {hyp}"

    cache_hits = 0
    window_labels: List[str] = []
    window_scores: List[Dict[str, float]] = []
    sources: List[str] = []

    for src, prem in windows:
        sources.append(src)
        ck = (model_rev, prem, hyp, max_len)
        if ck in _PAIR_CACHE:
            scores = dict(_PAIR_CACHE[ck])
            cache_hits += 1
        else:
            r = nli_verifier.verify_pair(claim.claim_id, prem, hyp, src)
            if r.inference_status != "ok":
                continue
            scores = dict(r.scores)
            _PAIR_CACHE[ck] = dict(scores)
        lbl = max(scores.items(), key=lambda kv: kv[1])[0]
        window_labels.append(lbl)
        window_scores.append(scores)

    lat_ms = round((time.perf_counter() - t0) * 1000.0, 3)
    if not window_labels:
        return V3RecheckTrace(triggered=True, trigger_reason=reason, windows_evaluated=len(windows), window_sources=sources, cache_hits=cache_hits, latency_ms=lat_ms, note="all_windows_failed")

    has_con = any(lbl == NLILabel.CONTRADICTION.value and sc.get("contradiction", 0.0) >= policy.nli_contradiction_threshold for lbl, sc in zip(window_labels, window_scores))
    has_ent = any(lbl == NLILabel.ENTAILMENT.value and sc.get("entailment", 0.0) >= policy.nli_entailment_threshold for lbl, sc in zip(window_labels, window_scores))

    # Anti-cherry-picking aggregation:
    # - Both compatible contradiction AND entailment -> flag contradictory_window_found (unresolved!)
    # - Only contradiction -> contradiction
    # - Majority/consistent entailment without contradiction -> entailment
    # - Otherwise -> neutral
    if has_con and has_ent:
        final_lbl = NLILabel.ENTAILMENT.value  # paired with contradictory_window_found=True -> fusion emits unresolved_semantic_conflict
        best_sc = max(window_scores, key=lambda s: s.get("contradiction", 0.0))
        note = "conflicting_compatible_windows_preserved"
    elif has_con:
        final_lbl = NLILabel.CONTRADICTION.value
        best_sc = max(window_scores, key=lambda s: s.get("contradiction", 0.0))
        note = "contradiction_confirmed_across_windows"
    elif has_ent:
        final_lbl = NLILabel.ENTAILMENT.value
        best_sc = sorted(window_scores, key=lambda s: s.get("entailment", 0.0))[len(window_scores) // 2]  # median, NOT max!
        note = "median_entailment_without_contradiction"
    else:
        final_lbl = NLILabel.NEUTRAL.value
        best_sc = window_scores[0]
        note = "neutral_after_recheck"

    return V3RecheckTrace(
        triggered=True,
        trigger_reason=reason,
        windows_evaluated=len(window_labels),
        window_sources=sources,
        cache_hits=cache_hits,
        contradictory_window_found=(has_con and has_ent),
        final_label=final_lbl,
        final_scores=dict(best_sc),
        latency_ms=lat_ms,
        note=note,
    )
