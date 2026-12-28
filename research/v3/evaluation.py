"""
Strict Versioned v3 Evaluation Methodology (`research/v3/evaluation.py`).

Addresses every historical evaluation flaw while keeping v2 evaluation untouched:
  1. Strict annotation integrity (claim-text hash verification, source-span check,
     extraction-version check, duplicate ID detection, missing/unexpected annotation
     detection, exact benchmark/cache pairing, silent omission detection, fail-closed
     on stale annotations!).
  2. Separate answer-level metrics evaluated against ACTUAL emitted text:
       - retained_answer_faithfulness
       - full_answer_correct_count / rate
       - valid_partial_answer_count / rate (aux-only CANNOT earn credit!)
       - incorrect_partial_answer_count / rate
       - correct_abstention_count / rate
       - false_abstention_count / rate (on answerable only)
       - unsupported_retained_claim_count
       - citation_attribution_rate (original vs repaired strictly separate)
       - overall_useful_answer_coverage
  3. Explicit MICRO vs MACRO strict completeness (never conflating 25/64=0.390625
     micro with 0.3937 macro!).
"""

import math
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple
from pydantic import BaseModel, Field

from research.data.benchmark_schema import AnnotationStatus, BenchmarkItem, GoldClaimSupport
from research.evaluation.joint_coverage import GoldClaimCoverageEntry, compute_joint_gold_claim_coverage
from research.evaluation.metrics import EvaluatedClaimRecord, EvaluatedQueryRecord
from research.experiments.baseline_cache import CachedGenerationRecord
from research.v3.schemas import EXTRACTION_VERSION, V3DecisionType, V3VerificationReport
from research.verification.release_verification import normalize_release_label
from research.verification.schemas import DecisionType

LEGACY_EXTRACTION_VERSION = "legacy_v2"


def clopper_pearson_one_sided_upper(k: int, n: int, alpha: float = 0.05) -> Optional[float]:
    """
    Exact one-sided (1 - alpha) Clopper-Pearson upper bound on binomial risk p.
    Returns None when n == 0 (zero coverage — NEVER returns a misleading 0.0!).
    """
    if n <= 0:
        return None
    if k >= n:
        return 1.0
    if k == 0:
        return round(1.0 - (alpha ** (1.0 / n)), 4)
    # Bisection on regularized/cumulative binomial tail P(X <= k | n, p) == alpha
    lo, hi = k / n, 1.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        cdf = sum(math.comb(n, i) * (mid ** i) * ((1.0 - mid) ** (n - i)) for i in range(k + 1))
        if cdf > alpha:
            lo = mid
        else:
            hi = mid
    return round(hi, 4)


def resolve_gold_evidence_chunk_uuids(
    item: BenchmarkItem,
    retrieved_chunks: Sequence[Any],
) -> Dict[str, List[str]]:
    """
    Maps each gold evidence_id (e.g. 'EV-001') to actual retrieved chunk UUIDs.
    Priority:
      1. Explicit `ev.chunk_id` when present on EvidencePassage.
      2. Exact `(ts_number, normalized_release_version, clause_id)` metadata match
         among retrieved chunks (plus normalized substring check when multiple exist).
    NOTE: A structural chunk UUID match is NOT equivalent to semantic citation support.
    """
    mapping: Dict[str, List[str]] = {}
    for ev in item.evidence:
        if ev.chunk_id:
            mapping[ev.evidence_id] = [str(ev.chunk_id)]
            continue
        ev_ts = (ev.ts_number or "").strip()
        ev_rel = normalize_release_label(ev.release_version)
        ev_cl = (ev.clause_id or "").strip()
        meta_hits: List[Tuple[str, bool]] = []
        ev_snip = " ".join((ev.text or "").lower().split())[:120]
        for ch in retrieved_chunks:
            meta = getattr(ch, "metadata", None)
            if meta is None or not getattr(meta, "chunk_id", None):
                continue
            ch_ts = (getattr(meta, "ts_number", None) or "").strip()
            ch_rel = normalize_release_label(getattr(meta, "release_version", None))
            ch_cl = (getattr(meta, "clause_id", None) or "").strip()
            if ch_ts == ev_ts and ch_rel == ev_rel and ch_cl == ev_cl:
                ch_norm = " ".join((getattr(ch, "text", "") or "").lower().split())
                text_hit = bool(ev_snip) and ev_snip in ch_norm
                meta_hits.append((str(meta.chunk_id), text_hit))
        # Prefer text-anchored matches when available; otherwise fall back to exact metadata hits
        exact_text = [cid for cid, th in meta_hits if th]
        mapping[ev.evidence_id] = exact_text if exact_text else [cid for cid, _ in meta_hits]
    return mapping


def validate_dual_extraction_annotations(
    benchmark_items: Sequence[BenchmarkItem],
    cached_records: Sequence[CachedGenerationRecord],
    legacy_reports: Dict[str, V3VerificationReport],
    legacy_annotations: Sequence["V3ClaimAnnotationRecord"],
    v3_reports: Dict[str, V3VerificationReport],
    v3_annotations: Sequence["V3ClaimAnnotationRecord"],
    require_verified: bool = True,
) -> Dict[str, Dict[Tuple[str, str], "V3ClaimAnnotationRecord"]]:
    """
    Independently validates separate human annotation sets for legacy_v2 and v3.0
    claim extractions. Never cross-reuses labels between legacy and v3 extractors!
    """
    leg_idx = validate_v3_annotation_integrity(
        benchmark_items,
        cached_records,
        legacy_reports,
        legacy_annotations,
        require_verified=require_verified,
        expected_extraction_version=LEGACY_EXTRACTION_VERSION,
    )
    v3_idx = validate_v3_annotation_integrity(
        benchmark_items,
        cached_records,
        v3_reports,
        v3_annotations,
        require_verified=require_verified,
        expected_extraction_version=EXTRACTION_VERSION,
    )
    return {LEGACY_EXTRACTION_VERSION: leg_idx, EXTRACTION_VERSION: v3_idx}


class V3ClaimAnnotationRecord(BaseModel):
    """Strict v3 human-verified annotation record binding labels to exact text hash & version."""

    question_id: str
    claim_id: str
    claim_text: str
    claim_hash: str
    extraction_version: str = EXTRACTION_VERSION
    span_start: Optional[int] = None
    span_end: Optional[int] = None
    factually_correct: str = "unknown"  # true | false | unknown
    retrieved_evidence_supported: GoldClaimSupport = GoldClaimSupport.NOT_STATED
    technical_fidelity_preserved: Optional[bool] = None
    citation_supported: bool = False
    completeness_tag: str = "auxiliary"  # essential_gold_match | supporting | auxiliary | header | unexpected_extra
    matched_gold_claim_id: Optional[str] = None
    annotation_status: AnnotationStatus = AnnotationStatus.DRAFT_UNVERIFIED
    annotated_by: str = "pending_human_verification"


def validate_v3_annotation_integrity(
    benchmark_items: Sequence[BenchmarkItem],
    cached_records: Sequence[CachedGenerationRecord],
    reports: Dict[str, V3VerificationReport],
    annotations: Sequence[V3ClaimAnnotationRecord],
    require_verified: bool = True,
    expected_extraction_version: str = EXTRACTION_VERSION,
) -> Dict[Tuple[str, str], V3ClaimAnnotationRecord]:
    """
    Fail-closed validator guaranteeing exact alignment between benchmark questions,
    cached generations, extracted v3 claims, and claim annotations.
    Raises ValueError on ANY stale hash, version mismatch, duplicate ID, missing
    question, or unexpected annotation.
    """
    bench_ids = [b.question_id for b in benchmark_items]
    cache_ids = [c.question_id for c in cached_records]
    if len(bench_ids) != len(set(bench_ids)):
        raise ValueError("Duplicate question_id detected in benchmark_items.")
    if len(cache_ids) != len(set(cache_ids)):
        raise ValueError("Duplicate question_id detected in cached_records.")
    if set(bench_ids) != set(cache_ids):
        missing = sorted(set(bench_ids) - set(cache_ids))
        extra = sorted(set(cache_ids) - set(bench_ids))
        raise ValueError(f"Benchmark/cache pairing mismatch: missing_in_cache={missing}, extra_in_cache={extra}")
    if set(reports.keys()) != set(bench_ids):
        raise ValueError(f"Silent omission or mismatch in verification reports: {sorted(set(bench_ids) ^ set(reports.keys()))}")

    ann_index: Dict[Tuple[str, str], V3ClaimAnnotationRecord] = {}
    for ann in annotations:
        key = (ann.question_id, ann.claim_id)
        if key in ann_index:
            raise ValueError(f"Duplicate annotation ID detected: {key}")
        if require_verified and ann.annotation_status != AnnotationStatus.VERIFIED:
            raise ValueError(f"Unverified annotation rejected (fail-closed): {key}")
        if ann.extraction_version != expected_extraction_version:
            raise ValueError(
                f"Stale extraction_version for {key}: annotation={ann.extraction_version!r} != expected={expected_extraction_version!r}"
            )
        ann_index[key] = ann

    expected_keys: Set[Tuple[str, str]] = set()
    for qid, rep in reports.items():
        for cl in rep.extraction.claims:
            key = (qid, cl.claim_id)
            expected_keys.add(key)
            if key not in ann_index:
                raise ValueError(f"Missing annotation for extracted claim {key}")
            ann = ann_index[key]
            if ann.claim_hash != cl.claim_hash:
                raise ValueError(
                    f"Stale claim_hash for {key}: annotation={ann.claim_hash!r} != extracted={cl.claim_hash!r}. "
                    "Never reuse labels purely by claim_id!"
                )
            if ann.span_start is not None and ann.span_start != cl.span_start:
                raise ValueError(f"Source span_start mismatch for {key}: {ann.span_start} != {cl.span_start}")

    unexpected = sorted(set(ann_index.keys()) - expected_keys)
    if unexpected:
        raise ValueError(f"Unexpected extra annotation keys not present in extracted reports: {unexpected[:10]}")

    return ann_index


def compute_micro_and_macro_strict_completeness(
    per_question_matched: Sequence[int],
    per_question_total_gold: Sequence[int],
) -> Dict[str, Optional[float]]:
    """Explicitly separates MICRO (sum/sum) from MACRO (mean of per-Q rates) strict completeness."""
    total_den = sum(per_question_total_gold)
    total_num = sum(per_question_matched)
    micro = round(total_num / total_den, 6) if total_den > 0 else None
    rates = [m / t for m, t in zip(per_question_matched, per_question_total_gold) if t > 0]
    macro = round(sum(rates) / len(rates), 4) if rates else None
    return {
        "micro_strict_completeness": micro,
        "micro_numerator": total_num,
        "micro_denominator": total_den,
        "macro_strict_completeness": macro,
        "macro_queries_with_gold": len(rates),
    }


def evaluate_v3_reports(
    benchmark_items: Sequence[BenchmarkItem],
    reports: Dict[str, V3VerificationReport],
    ann_index: Dict[Tuple[str, str], V3ClaimAnnotationRecord],
    joint_coverage_mapping: Optional[Dict[str, List[GoldClaimCoverageEntry]]] = None,
    cached_records: Optional[Sequence[CachedGenerationRecord]] = None,
) -> Dict[str, Any]:
    """
    Computes strictly separated claim-level and actual-emitted-answer metrics,
    including:
      - Semantic citation support (human `ann.citation_supported`) kept strictly
        separate from structural gold-chunk UUID matching (`resolve_gold_evidence_chunk_uuids`).
      - Both strict 1-to-1 and joint-coverage-aware answer-completeness credit.
      - Explicit selective-risk numerator/denominator, exact one-sided Clopper-Pearson
        95% upper bound, and honest zero-coverage (`None`) handling.
    """
    cached_by_qid: Dict[str, CachedGenerationRecord] = (
        {r.question_id: r for r in cached_records} if cached_records else {}
    )

    full_correct_strict = 0
    valid_partial_strict = 0
    incorrect_full_strict = 0
    incorrect_partial_strict = 0

    full_correct_joint = 0
    valid_partial_joint = 0
    incorrect_full_joint = 0
    incorrect_partial_joint = 0

    correct_abstain = 0
    false_abstain = 0
    faithful_answered = 0
    risk_numerator = 0
    total_answered = 0
    total_answerable = 0
    total_unanswerable = 0
    unsupp_retained_claims = 0

    tp = fp = fn = tn = 0
    orig_cit_ok = 0
    acc_orig_cit_ok = 0
    acc_claims_total = 0
    rep_uuid_match = 0
    rep_avail_ok = 0
    gold_ev_total = 0
    gold_ev_resolved = 0
    total_claims = 0
    pq_matched: List[int] = []
    pq_total_gold: List[int] = []
    fallback_total = 0
    inf_err_total = 0
    latencies: List[float] = []
    joint_eval_records: List[EvaluatedQueryRecord] = []

    for item in benchmark_items:
        qid = item.question_id
        rep = reports[qid]
        sel = rep.selective_answer
        gold_answerable = item.expected_behavior.value != "abstain"
        entailed_gold_ids = {
            gc.claim_id for gc in item.gold_claims
            if gc.support_label in {GoldClaimSupport.ENTAILED, GoldClaimSupport.SUPPORTED}
        }

        # Map gold evidence IDs -> actual retrieved chunk UUIDs (structural ONLY, NOT semantic!)
        ret_chunks = cached_by_qid[qid].selected_evidence if qid in cached_by_qid else []
        ev_to_uuids = resolve_gold_evidence_chunk_uuids(item, ret_chunks)
        gold_chunk_uuids: Set[str] = set()
        for ev in item.evidence:
            gold_ev_total += 1
            uuids = ev_to_uuids.get(ev.evidence_id, [])
            if uuids:
                gold_ev_resolved += 1
                gold_chunk_uuids.update(uuids)

        fallback_total += rep.fallback_triggered_count
        inf_err_total += rep.inference_error_count
        latencies.append(rep.total_latency_ms)

        retained_set = set(sel.retained_claim_ids)
        retained_anns: List[V3ClaimAnnotationRecord] = []
        retained_supported_ids: Set[str] = set()
        matched_gold_ids: Set[str] = set()
        jc_claims: List[EvaluatedClaimRecord] = []

        for cv in rep.claim_verifications:
            ann = ann_index[(qid, cv.claim_id)]
            gold_sup = ann.retrieved_evidence_supported in {GoldClaimSupport.ENTAILED, GoldClaimSupport.SUPPORTED}
            pred_sup = cv.accepted_for_retention
            total_claims += 1
            if ann.citation_supported:
                orig_cit_ok += 1
            if cv.original_citation_valid or bool(cv.repaired_evidence_ids):
                rep_avail_ok += 1
            # Structural UUID match ONLY (never equated with semantic citation support!)
            if gold_chunk_uuids and (set(cv.evidence_ids) & gold_chunk_uuids):
                rep_uuid_match += 1

            jc_fact = True if ann.factually_correct == "true" else (False if ann.factually_correct == "false" else None)
            jc_claims.append(
                EvaluatedClaimRecord(
                    claim_id=cv.claim_id,
                    predicted_supported=pred_sup,
                    gold_supported=gold_sup,
                    gold_factually_correct=jc_fact,
                    gold_citation_supported=ann.citation_supported,
                )
            )

            if pred_sup and gold_sup:
                tp += 1
            elif pred_sup and not gold_sup:
                fp += 1
            elif not pred_sup and gold_sup:
                fn += 1
            else:
                tn += 1

            if sel.decision != V3DecisionType.ABSTAIN and cv.claim_id in retained_set:
                retained_anns.append(ann)
                acc_claims_total += 1
                if ann.citation_supported:
                    acc_orig_cit_ok += 1
                if gold_sup and (jc_fact is not False):
                    retained_supported_ids.add(cv.claim_id)
                if not gold_sup:
                    unsupp_retained_claims += 1
                if ann.completeness_tag == "essential_gold_match" and ann.matched_gold_claim_id:
                    matched_gold_ids.add(ann.matched_gold_claim_id)

        joint_eval_records.append(
            EvaluatedQueryRecord(
                query_id=qid,
                config_name=rep.config_id,
                predicted_decision=DecisionType(sel.decision.value),
                expected_decision=item.expected_behavior,
                gold_answerable=gold_answerable,
                answer_is_correct=False,
                claims=jc_claims,
                retained_claim_ids=list(sel.retained_claim_ids),
            )
        )

        # Compute jointly satisfied gold claims for this query (when mapping supplied)
        joint_satisfied_ids: Set[str] = set()
        if joint_coverage_mapping and qid in joint_coverage_mapping and sel.decision != V3DecisionType.ABSTAIN:
            for entry in joint_coverage_mapping[qid]:
                if any(
                    bool(s) and all(cid in retained_supported_ids for cid in s)
                    for s in entry.sufficient_claim_sets
                ):
                    joint_satisfied_ids.add(entry.gold_claim_id)

        pq_matched.append(len(matched_gold_ids))
        pq_total_gold.append(len(entailed_gold_ids))

        # Answer-level classification evaluated strictly on ACTUAL emitted content
        if not gold_answerable:
            total_unanswerable += 1
            if sel.decision == V3DecisionType.ABSTAIN:
                correct_abstain += 1
            else:
                total_answered += 1
                risk_numerator += 1
                if sel.decision == V3DecisionType.PARTIAL_ANSWER:
                    incorrect_partial_strict += 1
                    incorrect_partial_joint += 1
                else:
                    incorrect_full_strict += 1
                    incorrect_full_joint += 1
            continue

        total_answerable += 1
        if sel.decision == V3DecisionType.ABSTAIN or not sel.emitted_text.strip():
            false_abstain += 1
            continue

        total_answered += 1
        all_faithful = all(
            a.retrieved_evidence_supported in {GoldClaimSupport.ENTAILED, GoldClaimSupport.SUPPORTED}
            for a in retained_anns
            if a.completeness_tag != "header"
        )
        if all_faithful and retained_anns:
            faithful_answered += 1
        else:
            risk_numerator += 1

        # Strict 1-to-1 completeness
        covers_all_strict = bool(entailed_gold_ids) and matched_gold_ids >= entailed_gold_ids
        covers_any_strict = bool(matched_gold_ids)
        # Joint-aware completeness (credits jointly satisfied compound gold claims)
        effective_gold_ids = matched_gold_ids | joint_satisfied_ids
        covers_all_joint = bool(entailed_gold_ids) and effective_gold_ids >= entailed_gold_ids
        covers_any_joint = bool(effective_gold_ids)

        if sel.decision == V3DecisionType.ANSWER:
            if all_faithful and covers_all_strict:
                full_correct_strict += 1
            else:
                incorrect_full_strict += 1
            if all_faithful and covers_all_joint:
                full_correct_joint += 1
            else:
                incorrect_full_joint += 1
        else:  # PARTIAL_ANSWER
            has_disclosure = "Unresolved" in sel.emitted_text or bool(sel.unresolved_notes)
            if all_faithful and covers_any_strict and has_disclosure:
                valid_partial_strict += 1
            else:
                incorrect_partial_strict += 1
            if all_faithful and covers_any_joint and has_disclosure:
                valid_partial_joint += 1
            else:
                incorrect_partial_joint += 1

    n = len(benchmark_items)
    prec = tp / (tp + fp) if (tp + fp) else 0.0
    rec = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) else 0.0
    tpr = tp / (tp + fn) if (tp + fn) else None
    tnr = tn / (tn + fp) if (tn + fp) else None
    bal_acc = (0.5 * (tpr + tnr)) if (tpr is not None and tnr is not None) else None

    comp = compute_micro_and_macro_strict_completeness(pq_matched, pq_total_gold)
    joint_cov = (
        compute_joint_gold_claim_coverage(joint_eval_records, joint_coverage_mapping)
        if joint_coverage_mapping is not None
        else None
    )
    useful_cov_strict = (full_correct_strict + valid_partial_strict) / n if n else 0.0
    useful_cov_joint = (full_correct_joint + valid_partial_joint) / n if n else 0.0
    emp_risk = round(risk_numerator / total_answered, 4) if total_answered > 0 else None
    cp_upper = clopper_pearson_one_sided_upper(risk_numerator, total_answered, alpha=0.05)

    return {
        "n_questions": n,
        "answerable": total_answerable,
        "unanswerable": total_unanswerable,
        "total_answered": total_answered,
        "zero_coverage": (total_answered == 0),
        "risk_numerator": risk_numerator,
        "risk_denominator": total_answered,
        "empirical_selective_risk": emp_risk,
        "clopper_pearson_95_upper": cp_upper,
        # Joint-aware answer-level completeness (equals strict when joint mapping is omitted)
        "full_answer_correct": full_correct_joint,
        "incorrect_full_answer": incorrect_full_joint,
        "valid_partial_answer": valid_partial_joint,
        "incorrect_partial_answer": incorrect_partial_joint,
        "overall_useful_answer_coverage": round(useful_cov_joint, 4),
        # Strict 1-to-1 answer-level completeness retained separately
        "strict_full_answer_correct": full_correct_strict,
        "strict_incorrect_full_answer": incorrect_full_strict,
        "strict_valid_partial_answer": valid_partial_strict,
        "strict_incorrect_partial_answer": incorrect_partial_strict,
        "strict_overall_useful_answer_coverage": round(useful_cov_strict, 4),
        "correct_abstention": correct_abstain,
        "false_abstention": false_abstain,
        "false_abstention_rate": round(false_abstain / total_answerable, 4) if total_answerable else None,
        "unanswerable_rejection_rate": round(correct_abstain / total_unanswerable, 4) if total_unanswerable else None,
        "retained_answer_faithfulness": round(faithful_answered / total_answered, 4) if total_answered else None,
        "unsupported_retained_claims": unsupp_retained_claims,
        "claim_tp": tp,
        "claim_fp": fp,
        "claim_fn": fn,
        "claim_tn": tn,
        "claim_precision": round(prec, 4),
        "claim_recall": round(rec, 4),
        "claim_f1": round(f1, 4),
        "claim_balanced_accuracy": round(bal_acc, 4) if bal_acc is not None else None,
        # Strictly separated citation metrics
        "original_citation_support_rate": round(orig_cit_ok / total_claims, 4) if total_claims else None,
        "accepted_claim_original_citation_support_rate": round(acc_orig_cit_ok / acc_claims_total, 4) if acc_claims_total else None,
        "repaired_evidence_gold_chunk_uuid_match_rate": round(rep_uuid_match / total_claims, 4) if total_claims else None,
        "repaired_evidence_available_rate": round(rep_avail_ok / total_claims, 4) if total_claims else None,
        "gold_chunk_uuid_resolution_rate": round(gold_ev_resolved / gold_ev_total, 4) if gold_ev_total else None,
        "semantic_citation_support_note": (
            "repaired_evidence_gold_chunk_uuid_match_rate checks structural UUID overlap with "
            "resolved retrieved gold chunk UUIDs ONLY and is NOT semantic citation support."
        ),
        "completeness": comp,
        "joint_gold_claim_coverage": joint_cov,
        "fallback_triggered_total": fallback_total,
        "inference_error_total": inf_err_total,
        "mean_latency_ms": round(sum(latencies) / len(latencies), 2) if latencies else 0.0,
    }
