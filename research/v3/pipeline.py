"""
Unified Verifier v3 Pipeline Runner (`research/v3/pipeline.py`).

Executes `NLI_policy`, `NLI_recheck`, `V3_base`, or `V3_full` over identical
cached generated answers and retrieved evidence chunks, tracking per-stage
latency, fallback counts, inference errors, and complete decision traces.

Strictly zero access to gold answers, gold claims, human annotations, or mutation labels.
"""

import re
import time
from typing import Any, Dict, List, Optional, Sequence

from research.v3.configs import V3_CONFIGS
from research.v3.context_extractor import extract_claims_v3
from research.v3.disagreement_recheck import run_disagreement_recheck
from research.v3.evidence_mapper import map_claim_evidence_v3
from research.v3.nli_first_fusion import (
    build_unit_normalized_hypothesis,
    evaluate_safeguards,
    fuse_v3_claim,
)
from research.v3.question_requirements import map_claims_to_requirements, parse_question_requirements
from research.v3.schemas import (
    ClaimRole,
    V3Claim,
    V3ClaimVerification,
    V3ConfigPolicy,
    V3DecisionType,
    V3EvidenceMapping,
    V3ExtractionResult,
    V3SelectiveAnswer,
    V3VerdictType,
    V3VerificationReport,
)
from research.v3.selective_answering import decide_selective_answer_v3
from research.verification.nli_verifier import LocalNLIVerifier
from research.verification.schemas import DecisionType, NLILabel, NLIVerificationResult
from research.verification.version_check import extract_releases_from_text

_PROCEDURAL_MARK_RE = re.compile(r"(?:^|\n)\s*(?:[1-7]>\s*|[-*]\s+if\b)", re.IGNORECASE)
_LEGACY_DEC_MAP = {
    DecisionType.ANSWER: V3DecisionType.ANSWER,
    DecisionType.PARTIAL_ANSWER: V3DecisionType.PARTIAL_ANSWER,
    DecisionType.ABSTAIN: V3DecisionType.ABSTAIN,
}


def _run_legacy_baseline(
    question: str,
    answer: str,
    evidence_chunks: Sequence[Any],
    pol: V3ConfigPolicy,
    nli_verifier: Optional[LocalNLIVerifier],
) -> V3VerificationReport:
    """
    Executes the TRUE independent frozen v2 legacy baselines (`E0`, `E1`, `E2`, `E5_v2`)
    without substituting v3 fusion or v3 selective answering policies.
    """
    from research.v3.context_extractor import v3_claim_hash
    from research.verification.abstention import decide_abstention, evaluate_claim_support
    from research.verification.claim_extraction import extract_claims
    from research.verification.combined_verifier import decide_combined_abstention, verify_claims_combined
    from research.verification.deterministic_checks import run_deterministic_checks
    from research.verification.evidence_mapping import map_claims_to_evidence

    t_total0 = time.perf_counter()
    req_res = parse_question_requirements(question)
    leg_ext = extract_claims(answer)
    leg_maps = map_claims_to_evidence(leg_ext.claims, evidence_chunks)

    v3_claims = [
        V3Claim(
            claim_id=c.claim_id,
            raw_text=c.text,
            claim_hash=v3_claim_hash(c.text),
            source_sentence=c.source_sentence or c.text,
            inline_citations=list(c.inline_citations),
            role=ClaimRole.ESSENTIAL,
            extraction_version="legacy_v2",
        )
        for c in leg_ext.claims
    ]
    v3_ext = V3ExtractionResult(
        original_answer=answer,
        cleaned_answer=leg_ext.cleaned_answer,
        claims=v3_claims,
        extraction_version="legacy_v2",
        empty_extraction=(len(v3_claims) == 0),
    )
    v3_maps = [
        V3EvidenceMapping(
            claim_id=m.claim_id,
            original_citation_ids=list(m.citation_ids),
            original_citation_valid=(m.mapping_status.value == "mapped"),
            mapped_evidence_ids=list(m.evidence_chunk_ids),
            citation_failure=(m.mapping_status.value != "mapped"),
            citation_note=m.mapping_status.value,
        )
        for m in leg_maps
    ]
    map_by_id = {m.claim_id: m for m in leg_maps}
    verifications: List[V3ClaimVerification] = []
    inf_errs = 0

    if pol.config_id == "E0":
        for vc in v3_claims:
            mp = map_by_id[vc.claim_id]
            verifications.append(
                V3ClaimVerification(
                    claim_id=vc.claim_id, raw_text=vc.raw_text, role=ClaimRole.ESSENTIAL,
                    verdict=V3VerdictType.VERIFIED_SUPPORT, accepted_for_retention=True,
                    citation_failure=(mp.mapping_status.value != "mapped"),
                    original_citation_valid=(mp.mapping_status.value == "mapped"),
                    evidence_ids=list(mp.evidence_chunk_ids), fusion_rule="legacy_E0_passthrough",
                )
            )
        sel = V3SelectiveAnswer(
            decision=V3DecisionType.ANSWER, emitted_text=answer,
            retained_claim_ids=[c.claim_id for c in v3_claims], reason="legacy_E0_unchanged",
        )
    elif pol.config_id == "E1":
        det_res = run_deterministic_checks(leg_maps, evidence_chunks)
        det_by_id = {d.claim_id: d for d in det_res}
        for c, vc in zip(leg_ext.claims, v3_claims):
            mp = map_by_id[c.claim_id]
            det = det_by_id[c.claim_id]
            ok, reasons = evaluate_claim_support(c, mp, nli_result=None, det_result=det)
            verifications.append(
                V3ClaimVerification(
                    claim_id=vc.claim_id, raw_text=vc.raw_text, role=ClaimRole.ESSENTIAL,
                    verdict=(V3VerdictType.VERIFIED_SUPPORT if ok else V3VerdictType.EVIDENCE_CONFIRMED_CONTRADICTION),
                    accepted_for_retention=ok, technical_fidelity_preserved=ok,
                    citation_failure=(not det.citation_valid), original_citation_valid=det.citation_valid,
                    evidence_ids=list(mp.evidence_chunk_ids), fusion_rule="legacy_E1_guardrails", reasons=reasons,
                )
            )
        dec = decide_abstention(
            leg_ext.claims, leg_maps, nli_results=None, det_results=det_res,
            cleaned_answer=leg_ext.cleaned_answer,
            min_supported_ratio=pol.min_supported_ratio_legacy if pol.min_supported_ratio_legacy is not None else 0.50,
        )
        sel = V3SelectiveAnswer(
            decision=_LEGACY_DEC_MAP[dec.decision], emitted_text=dec.final_answer,
            retained_claim_ids=list(dec.supported_claim_ids), dropped_claim_ids=list(dec.removed_claim_ids),
            reason=dec.reason,
        )
    elif pol.config_id == "E2":
        if nli_verifier is None:
            raise ValueError("Legacy E2 requires an nli_verifier instance.")
        _pair_res, nli_res = nli_verifier.verify_claim_mappings(leg_maps, evidence_chunks)
        nli_by_id = {r.claim_id: r for r in nli_res}
        for c, vc in zip(leg_ext.claims, v3_claims):
            mp = map_by_id[c.claim_id]
            nr = nli_by_id[c.claim_id]
            if nr.inference_status == "inference_error":
                inf_errs += 1
            ok, reasons = evaluate_claim_support(c, mp, nli_result=nr, det_result=None)
            ver = (
                V3VerdictType.MODEL_INFERENCE_FAILURE if nr.inference_status == "inference_error"
                else V3VerdictType.VERIFIED_SUPPORT if ok
                else V3VerdictType.NLI_PREDICTED_CONTRADICTION if nr.label == NLILabel.CONTRADICTION
                else V3VerdictType.INSUFFICIENT_EVIDENCE
            )
            verifications.append(
                V3ClaimVerification(
                    claim_id=vc.claim_id, raw_text=vc.raw_text, role=ClaimRole.ESSENTIAL,
                    verdict=ver, accepted_for_retention=ok, technical_fidelity_preserved=(ok if nr.inference_status == "ok" else None),
                    citation_failure=(mp.mapping_status.value != "mapped"),
                    original_citation_valid=(mp.mapping_status.value == "mapped"),
                    evidence_ids=list(mp.evidence_chunk_ids), nli_label=nr.label.value, nli_scores=dict(nr.scores),
                    nli_inference_status=nr.inference_status, fusion_rule="legacy_E2_nli_only", reasons=reasons,
                )
            )
        dec = decide_abstention(
            leg_ext.claims, leg_maps, nli_results=nli_res, det_results=None,
            cleaned_answer=leg_ext.cleaned_answer,
            min_supported_ratio=pol.min_supported_ratio_legacy if pol.min_supported_ratio_legacy is not None else 0.50,
        )
        sel = V3SelectiveAnswer(
            decision=_LEGACY_DEC_MAP[dec.decision], emitted_text=dec.final_answer,
            retained_claim_ids=list(dec.supported_claim_ids), dropped_claim_ids=list(dec.removed_claim_ids),
            reason=dec.reason,
        )
    else:  # E5_v2
        comb = verify_claims_combined(
            leg_ext.claims, leg_maps, evidence_chunks,
            nli_verifier=nli_verifier, use_nli=(nli_verifier is not None),
            question_context=question, enable_nli_scoping=True,
        )
        for cv in comb:
            if cv.nli_result and cv.nli_result.inference_status == "inference_error":
                inf_errs += 1
            cit_out = cv.verifier_outputs.get("citation")
            cit_st = (cit_out.status.value if hasattr(cit_out.status, "value") else str(cit_out.status)) if cit_out else ""
            cit_ok = (cit_st.lower() in {"matched", "valid", "passed", "ok"}) if cit_out else bool(cv.evidence_chunk_ids)
            verifications.append(
                V3ClaimVerification(
                    claim_id=cv.claim_id, raw_text=cv.claim_text, role=ClaimRole.ESSENTIAL,
                    verdict=(V3VerdictType.VERIFIED_SUPPORT if cv.claim_accepted else V3VerdictType.EVIDENCE_CONFIRMED_CONTRADICTION),
                    accepted_for_retention=cv.claim_accepted, technical_fidelity_preserved=cv.technical_fidelity_preserved,
                    citation_failure=(not cit_ok), original_citation_valid=cit_ok,
                    evidence_ids=list(cv.evidence_chunk_ids),
                    nli_label=(cv.nli_result.label.value if cv.nli_result else None),
                    nli_scores=(dict(cv.nli_result.scores) if cv.nli_result else {}),
                    nli_inference_status=(cv.nli_result.inference_status if cv.nli_result else "not_run"),
                    fusion_rule=f"legacy_E5_v2:{cv.fusion_rule_triggered}", reasons=list(cv.rejected_reasons),
                )
            )
        dec = decide_combined_abstention(
            comb, cleaned_answer=leg_ext.cleaned_answer,
            min_supported_ratio=pol.min_supported_ratio_legacy if pol.min_supported_ratio_legacy is not None else 1.0,
            abstain_on_critical_failure=True,
        )
        sel = V3SelectiveAnswer(
            decision=_LEGACY_DEC_MAP[dec.decision], emitted_text=dec.final_answer,
            retained_claim_ids=list(dec.supported_claim_ids), dropped_claim_ids=list(dec.removed_claim_ids),
            reason=dec.reason,
        )

    tot_ms = round((time.perf_counter() - t_total0) * 1000.0, 3)
    return V3VerificationReport(
        config_id=pol.config_id, policy=pol, requirements=req_res, extraction=v3_ext,
        evidence_mappings=v3_maps, claim_verifications=verifications, selective_answer=sel,
        stage_latency_ms={"legacy_total_ms": tot_ms}, total_latency_ms=tot_ms,
        fallback_triggered_count=0, inference_error_count=inf_errs,
    )


def _aggregate_v3_nli(
    pair_results: List[NLIVerificationResult],
    policy: V3ConfigPolicy,
) -> NLIVerificationResult:
    """
    Scope-safe v3 NLI aggregation (replaces blind v2 contradiction_precedence):
      - Single pair -> returned unchanged.
      - All inference errors -> return first error record.
      - Contradiction AND entailment across compatible chunks -> median/neutral
        flagged for B4 recheck rather than letting one chunk blindly override.
      - Pure contradiction -> highest-confidence contradiction.
      - Entailment without contradiction -> median-entailment chunk (not max!).
    """
    if len(pair_results) == 1:
        return pair_results[0]
    ok = [r for r in pair_results if r.inference_status == "ok"]
    if not ok:
        return pair_results[0]
    cons = [r for r in ok if r.label == NLILabel.CONTRADICTION and r.scores.get("contradiction", 0.0) >= policy.nli_contradiction_threshold]
    ents = [r for r in ok if r.label == NLILabel.ENTAILMENT and r.scores.get("entailment", 0.0) >= policy.nli_entailment_threshold]
    if cons and ents:
        # Preserve ambiguity across compatible chunks instead of blind contradiction override
        return ok[0].model_copy(
            update={
                "label": NLILabel.NEUTRAL,
                "evidence_chunk_ids": [c for r in ok for c in r.evidence_chunk_ids],
                "aggregation_strategy": "v3_conflicting_chunks_deferred",
            }
        )
    if cons:
        best = max(cons, key=lambda r: r.scores.get("contradiction", 0.0))
        return best.model_copy(update={"evidence_chunk_ids": [c for r in ok for c in r.evidence_chunk_ids], "aggregation_strategy": "v3_consistent_contradiction"})
    if ents:
        med = sorted(ents, key=lambda r: r.scores.get("entailment", 0.0))[len(ents) // 2]
        return med.model_copy(update={"evidence_chunk_ids": [c for r in ok for c in r.evidence_chunk_ids], "aggregation_strategy": "v3_median_entailment"})
    return ok[0].model_copy(update={"evidence_chunk_ids": [c for r in ok for c in r.evidence_chunk_ids], "aggregation_strategy": "v3_neutral"})


def run_v3_pipeline(
    question: str,
    answer: str,
    evidence_chunks: Sequence[Any],
    config_id: str = "V3_full",
    policy: Optional[V3ConfigPolicy] = None,
    nli_verifier: Optional[LocalNLIVerifier] = None,
) -> V3VerificationReport:
    """Runs one v3 verification configuration (or true independent legacy baseline) with per-stage timing."""
    pol = policy or V3_CONFIGS[config_id]
    if pol.config_id in {"E0", "E1", "E2", "E5_v2"}:
        return _run_legacy_baseline(question, answer, evidence_chunks, pol, nli_verifier)
    timings: Dict[str, float] = {}
    t_total0 = time.perf_counter()

    # Stage 1: Question requirement parsing + context-preserving claim extraction
    t0 = time.perf_counter()
    req_res = parse_question_requirements(question)
    ext = extract_claims_v3(answer)
    claims = map_claims_to_requirements(
        ext.claims,
        req_res,
        overlap_threshold=pol.req_overlap_threshold,
        uncertain_overlap_threshold=pol.req_uncertain_overlap_threshold,
    )
    ext = ext.model_copy(update={"claims": claims})
    timings["extract_and_req_ms"] = round((time.perf_counter() - t0) * 1000.0, 3)

    # Stage 2: Evidence mapping (citation recovery enabled strictly by policy.use_citation_recovery)
    t0 = time.perf_counter()
    mappings = map_claim_evidence_v3(
        claims,
        evidence_chunks,
        use_citation_recovery=pol.use_citation_recovery,
        question_context=question,
        recovery_min_score=pol.evidence_recovery_min_score,
    )
    map_by_id = {m.claim_id: m for m in mappings}
    chunk_by_id = {
        str(ch.metadata.chunk_id): ch
        for ch in evidence_chunks
        if getattr(ch, "metadata", None) and getattr(ch.metadata, "chunk_id", None)
    }
    timings["evidence_map_ms"] = round((time.perf_counter() - t0) * 1000.0, 3)

    # Stage 3: Safeguards + primary NLI + optional bounded B4 recheck + NLI-first fusion
    safeguard_ms = 0.0
    nli_ms = 0.0
    recheck_ms = 0.0
    fallback_count = 0
    inf_err_count = 0
    verifications: List[V3ClaimVerification] = []

    verifier = nli_verifier if (pol.use_nli and nli_verifier is not None) else None

    for cl in claims:
        mp = map_by_id[cl.claim_id]
        mapped_chunks = [chunk_by_id[eid] for eid in mp.mapped_evidence_ids if eid in chunk_by_id]
        is_proc = any(bool(_PROCEDURAL_MARK_RE.search(ch.text or "")) for ch in mapped_chunks)

        # Deterministic aligned safeguards
        sgs = {}
        if pol.use_safeguards and mapped_chunks:
            ts0 = time.perf_counter()
            sgs = evaluate_safeguards(cl, mp, mapped_chunks, question_context=question, all_retrieved_chunks=evidence_chunks)
            safeguard_ms += (time.perf_counter() - ts0) * 1000.0

        # Primary NLI scoring over mapped aligned spans (preserving release metadata!)
        nli_agg: Optional[NLIVerificationResult] = None
        if pol.use_nli and verifier is not None and mapped_chunks:
            tn0 = time.perf_counter()
            hyp = cl.raw_text
            if cl.inherited_release and not extract_releases_from_text(hyp):
                hyp = f"In {cl.inherited_release}, {hyp}"
            pair_res: List[NLIVerificationResult] = []
            for ch in mapped_chunks:
                prem = mp.aligned_spans.get(ch.metadata.chunk_id, ch.text)
                meta = ch.metadata
                r = verifier.verify_pair(
                    cl.claim_id,
                    prem,
                    hyp,
                    meta.chunk_id,
                    source_specs=[meta.ts_number] if getattr(meta, "ts_number", None) else [],
                    releases=[meta.release_version] if getattr(meta, "release_version", None) else [],
                )
                pair_res.append(r)
            nli_agg = _aggregate_v3_nli(pair_res, pol)
            if nli_agg.inference_status == "inference_error":
                inf_err_count += 1
            nli_ms += (time.perf_counter() - tn0) * 1000.0

        # Optional principled equivalent-unit normalization check when raw NLI says contradiction
        # while deterministic numeric safeguard confirmed exact canonical unit equivalence
        unit_norm_nli: Optional[NLIVerificationResult] = None
        if (
            pol.use_unit_normalized_nli
            and pol.use_safeguards
            and verifier is not None
            and nli_agg is not None
            and nli_agg.inference_status == "ok"
            and nli_agg.label == NLILabel.CONTRADICTION
            and sgs.get("numeric")
            and sgs["numeric"].status == "matched"
            and mapped_chunks
        ):
            ev_spans = [mp.aligned_spans.get(ch.metadata.chunk_id, ch.text) for ch in mapped_chunks]
            norm_hyp = build_unit_normalized_hypothesis(cl.raw_text, ev_spans)
            if norm_hyp:
                tn1 = time.perf_counter()
                if cl.inherited_release and not extract_releases_from_text(norm_hyp):
                    norm_hyp = f"In {cl.inherited_release}, {norm_hyp}"
                u_pairs = [
                    verifier.verify_pair(cl.claim_id, mp.aligned_spans.get(ch.metadata.chunk_id, ch.text), norm_hyp, ch.metadata.chunk_id)
                    for ch in mapped_chunks
                ]
                unit_norm_nli = _aggregate_v3_nli(u_pairs, pol)
                nli_ms += (time.perf_counter() - tn1) * 1000.0

        # Optional bounded single-pass disagreement recheck (B4)
        recheck_trace = None
        if pol.use_recheck and verifier is not None and mapped_chunks and unit_norm_nli is None:
            tr0 = time.perf_counter()
            recheck_trace = run_disagreement_recheck(
                cl, mp, nli_agg, sgs, evidence_chunks, verifier, pol, question_context=question
            )
            recheck_ms += (time.perf_counter() - tr0) * 1000.0
            if recheck_trace.triggered:
                fallback_count += 1

        cv = fuse_v3_claim(
            claim=cl,
            mapping=mp,
            nli_result=nli_agg,
            safeguards=sgs,
            policy=pol,
            recheck=recheck_trace,
            is_procedural_evidence=is_proc,
            unit_norm_nli_result=unit_norm_nli,
        )
        verifications.append(cv)

    timings["safeguards_ms"] = round(safeguard_ms, 3)
    timings["nli_primary_ms"] = round(nli_ms, 3)
    timings["recheck_ms"] = round(recheck_ms, 3)

    # Stage 4: Dependency-aware requirement-driven selective answering
    t0 = time.perf_counter()
    sel = decide_selective_answer_v3(req_res, claims, verifications, pol)
    timings["selective_answer_ms"] = round((time.perf_counter() - t0) * 1000.0, 3)

    return V3VerificationReport(
        config_id=pol.config_id,
        policy=pol,
        requirements=req_res,
        extraction=ext,
        evidence_mappings=mappings,
        claim_verifications=verifications,
        selective_answer=sel,
        stage_latency_ms=timings,
        total_latency_ms=round((time.perf_counter() - t_total0) * 1000.0, 3),
        fallback_triggered_count=fallback_count,
        inference_error_count=inf_err_count,
    )
