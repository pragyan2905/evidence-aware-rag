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

from research.v3.evidence_mapper import _best_aligned_span, _chunk_compatibility_score, _release_compatible, _toks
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

_TECH_ANCHOR_RE = re.compile(
    r"\b(?:[a-z]+[A-Z][A-Za-z0-9-]*|[A-Za-z]+-[A-Za-z0-9-]+|T\d{3,4}|SIB\d+|SRB\d+|FR[12](?:-\d+)?)\b"
)

# Shared in-memory NLI pair cache keyed by (model_revision, premise, hypothesis, max_length)
_PAIR_CACHE: Dict[Tuple[str, str, str, int], Dict[str, float]] = {}


def clear_recheck_cache() -> None:
    _PAIR_CACHE.clear()


def _in_margin_band(score: float, threshold: float, band: Optional[float]) -> bool:
    if band is None:
        return True
    return abs(score - threshold) <= band


def _window_shares_claim_anchor(claim: V3Claim, window_text: str) -> bool:
    """Prevents unrelated supporting windows from rescuing or diluting real contradictions."""
    w_low = (window_text or "").lower()
    if not w_low:
        return False
    c_ids = {
        m.group(0).lower()
        for m in _TECH_ANCHOR_RE.finditer(claim.raw_text)
        if m.group(0).lower() not in {"rel-17", "rel-18"}
    }
    if c_ids and any(tid in w_low for tid in c_ids):
        return True
    c_toks = _toks(claim.raw_text)
    if not c_toks:
        return False
    w_toks = _toks(window_text)
    overlap_ratio = len(c_toks & w_toks) / len(c_toks)
    return overlap_ratio >= 0.40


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
    neu = float(nli_result.scores.get(NLILabel.NEUTRAL.value, 0.0))
    band = policy.recheck_margin_band

    has_soft = any(s.status == "soft_warning" for s in safeguards.values())
    has_unc = any(s.status == "extraction_uncertain" for s in safeguards.values())
    has_hard_contra = any(s.status == "veto" and s.severity == "contradiction" for s in safeguards.values())

    if lbl == NLILabel.ENTAILMENT.value and ent >= policy.recheck_entailment_override_trigger and has_hard_contra:
        return True, "high_nli_entailment_vs_hard_veto"
    if policy.recheck_on_contradiction and lbl == NLILabel.CONTRADICTION.value and con >= policy.nli_contradiction_threshold:
        if _in_margin_band(con, policy.nli_contradiction_threshold, band):
            return True, "verify_nli_contradiction_scope"
    if policy.recheck_on_neutral_essential and lbl == NLILabel.NEUTRAL.value and claim.role.value in {"essential", "supporting"}:
        if band is None or ent >= max(0.10, policy.nli_entailment_threshold - band) or neu <= 0.85:
            return True, "neutral_on_essential_claim"
    if lbl == NLILabel.ENTAILMENT.value and ((policy.recheck_on_soft_warning and has_soft) or (policy.recheck_on_uncertainty and has_unc)):
        if _in_margin_band(ent, policy.nli_entailment_threshold, band):
            return True, "entailment_with_soft_warning_or_uncertainty"
    return False, ""


def _build_dedup_windows(
    claim: V3Claim,
    mapping: V3EvidenceMapping,
    all_chunks: Sequence[Any],
    question_context: Optional[str],
    max_windows: int,
    compat_min_score: float = 1.5,
) -> List[Tuple[str, str]]:
    """Builds up to `max_windows` deduplicated, release-compatible (source_tag, window_text) candidates."""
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

    # 3. Other release-compatible, anchor-matched retrieved passages
    if len(candidates) < max_windows:
        c_rels = extract_releases_from_text(claim.raw_text) or ([claim.inherited_release] if claim.inherited_release else []) or extract_releases_from_text(question_context or "")
        c_specs = extract_spec_numbers(claim.raw_text) or extract_spec_numbers(question_context or "")
        c_clauses = extract_clause_ids(claim.raw_text) or extract_clause_ids(question_context or "")
        extras = sorted(
            [
                (_chunk_compatibility_score(claim.raw_text, c_rels, c_specs, c_clauses, ch), ch)
                for ch in all_chunks
                if getattr(ch, "metadata", None)
                and ch.metadata.chunk_id not in mapping.mapped_evidence_ids
                and _release_compatible(ch, c_rels)
            ],
            key=lambda x: x[0],
            reverse=True,
        )
        for sc, ch in extras:
            if sc < compat_min_score or len(candidates) >= max_windows:
                break
            span = _best_aligned_span(claim.raw_text, ch.text, max_chars=900)
            if _window_shares_claim_anchor(claim, span):
                _add(f"compat:{ch.metadata.chunk_id[:8]}", span)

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
    windows = _build_dedup_windows(
        claim, mapping, all_chunks, question_context, policy.max_recheck_windows, policy.recheck_compat_min_score
    )
    if not windows:
        return V3RecheckTrace(triggered=True, trigger_reason=reason, note="no_candidate_windows")

    model_rev = str(getattr(nli_verifier, "model_revision", None) or nli_verifier.model_name)
    max_len = int(getattr(nli_verifier, "max_length", 512))
    hyp = claim.raw_text
    if claim.inherited_release and not extract_releases_from_text(hyp):
        hyp = f"In {claim.inherited_release}, {hyp}"

    cache_hits = 0
    evaluated: List[Tuple[str, str, str, Dict[str, float], bool]] = []  # (src, prem, lbl, scores, anchored)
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
        anchored = src.startswith(("cited:", "aligned:")) or _window_shares_claim_anchor(claim, prem)
        evaluated.append((src, prem, lbl, scores, anchored))

    lat_ms = round((time.perf_counter() - t0) * 1000.0, 3)
    if not evaluated:
        return V3RecheckTrace(triggered=True, trigger_reason=reason, windows_evaluated=len(windows), window_sources=sources, cache_hits=cache_hits, latency_ms=lat_ms, note="all_windows_failed")

    # Anti-cherry-picking provenance-aware aggregation:
    # Only anchor-matched (or originally cited/aligned) windows can vote.
    eligible = [e for e in evaluated if e[4]]
    cited_cons = [e for e in eligible if e[0].startswith(("cited:", "aligned:")) and e[2] == NLILabel.CONTRADICTION.value and e[3].get("contradiction", 0.0) >= policy.nli_contradiction_threshold]
    compat_cons = [e for e in eligible if e[0].startswith("compat:") and e[2] == NLILabel.CONTRADICTION.value and e[3].get("contradiction", 0.0) >= policy.nli_contradiction_threshold]
    cited_ents = [e for e in eligible if e[0].startswith(("cited:", "aligned:")) and e[2] == NLILabel.ENTAILMENT.value and e[3].get("entailment", 0.0) >= policy.nli_entailment_threshold]
    compat_ents = [e for e in eligible if e[0].startswith("compat:") and e[2] == NLILabel.ENTAILMENT.value and e[3].get("entailment", 0.0) >= policy.nli_entailment_threshold]

    all_cons = cited_cons + compat_cons
    all_ents = cited_ents + compat_ents

    if cited_cons and not cited_ents and not compat_ents:
        # Cited contradiction with zero supporting windows -> preserve CONTRADICTION directly!
        final_lbl = NLILabel.CONTRADICTION.value
        best_sc = max(cited_cons, key=lambda e: e[3].get("contradiction", 0.0))[3]
        conflict_flag = False
        note = "cited_contradiction_preserved"
    elif all_cons and all_ents:
        # Genuine conflict across anchor-matched, release-compatible windows:
        # emit NEUTRAL (NEVER ENTAILMENT!) + contradictory_window_found=True.
        final_lbl = NLILabel.NEUTRAL.value
        best_sc = max(all_cons, key=lambda e: e[3].get("contradiction", 0.0))[3]
        conflict_flag = True
        note = "conflicting_anchor_matched_windows_preserved"
    elif all_cons:
        final_lbl = NLILabel.CONTRADICTION.value
        best_sc = max(all_cons, key=lambda e: e[3].get("contradiction", 0.0))[3]
        conflict_flag = False
        note = "contradiction_confirmed_across_windows"
    elif all_ents:
        final_lbl = NLILabel.ENTAILMENT.value
        ent_sorted = sorted(all_ents, key=lambda e: e[3].get("entailment", 0.0))
        best_sc = ent_sorted[len(ent_sorted) // 2][3]  # median among ENTAILING windows, NOT max!
        conflict_flag = False
        note = "median_entailment_without_contradiction"
    else:
        final_lbl = NLILabel.NEUTRAL.value
        best_sc = (eligible[0] if eligible else evaluated[0])[3]
        conflict_flag = False
        note = "neutral_after_recheck"

    return V3RecheckTrace(
        triggered=True,
        trigger_reason=reason,
        windows_evaluated=len(evaluated),
        window_sources=sources,
        cache_hits=cache_hits,
        contradictory_window_found=conflict_flag,
        final_label=final_lbl,
        final_scores=dict(best_sc),
        latency_ms=lat_ms,
        note=note,
    )
