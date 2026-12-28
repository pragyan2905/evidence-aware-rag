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
from research.v3.nli_first_fusion import evaluate_safeguards, fuse_v3_claim
from research.v3.question_requirements import map_claims_to_requirements, parse_question_requirements
from research.v3.schemas import (
    V3ClaimVerification,
    V3ConfigPolicy,
    V3VerificationReport,
)
from research.v3.selective_answering import decide_selective_answer_v3
from research.verification.nli_verifier import LocalNLIVerifier
from research.verification.schemas import NLILabel, NLIVerificationResult
from research.verification.version_check import extract_releases_from_text

_PROCEDURAL_MARK_RE = re.compile(r"(?:^|\n)\s*(?:[1-7]>\s*|[-*]\s+if\b)", re.IGNORECASE)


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
    """Runs one v3 verification configuration with complete per-stage timing."""
    pol = policy or V3_CONFIGS[config_id]
    timings: Dict[str, float] = {}
    t_total0 = time.perf_counter()

    # Stage 1: Question requirement parsing + context-preserving claim extraction
    t0 = time.perf_counter()
    req_res = parse_question_requirements(question)
    ext = extract_claims_v3(answer)
    claims = map_claims_to_requirements(ext.claims, req_res)
    ext = ext.model_copy(update={"claims": claims})
    timings["extract_and_req_ms"] = round((time.perf_counter() - t0) * 1000.0, 3)

    # Stage 2: Evidence mapping (citation recovery enabled strictly by policy.use_citation_recovery)
    t0 = time.perf_counter()
    mappings = map_claim_evidence_v3(
        claims,
        evidence_chunks,
        use_citation_recovery=pol.use_citation_recovery,
        question_context=question,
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

        # Optional bounded single-pass disagreement recheck (B4)
        recheck_trace = None
        if pol.use_recheck and verifier is not None and mapped_chunks:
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
