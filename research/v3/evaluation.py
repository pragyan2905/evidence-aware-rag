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

from typing import Any, Dict, List, Optional, Sequence, Set, Tuple
from pydantic import BaseModel, Field

from research.data.benchmark_schema import AnnotationStatus, BenchmarkItem, GoldClaimSupport
from research.evaluation.joint_coverage import GoldClaimCoverageEntry, compute_joint_gold_claim_coverage
from research.evaluation.metrics import EvaluatedClaimRecord, EvaluatedQueryRecord
from research.experiments.baseline_cache import CachedGenerationRecord
from research.v3.schemas import EXTRACTION_VERSION, V3DecisionType, V3VerificationReport
from research.verification.schemas import DecisionType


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
) -> Dict[str, Any]:
    """
    Computes strictly separated claim-level and actual-emitted-answer metrics,
    including honest citation-support metrics and optional supplementary joint
    gold-claim coverage. Uses human gold annotations ONLY for evaluation
    (never passed to verifier).
    """
    full_correct = 0
    valid_partial = 0
    incorrect_partial = 0
    incorrect_full = 0
    correct_abstain = 0
    false_abstain = 0
    faithful_answered = 0
    total_answered = 0
    total_answerable = 0
    total_unanswerable = 0
    unsupp_retained_claims = 0

    tp = fp = fn = tn = 0
    orig_cit_ok = 0
    acc_orig_cit_ok = 0
    acc_claims_total = 0
    rep_gold_hit = 0
    rep_avail_ok = 0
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
        gold_ev_ids: Set[str] = {ev.evidence_id for ev in item.evidence}
        for gc in item.gold_claims:
            gold_ev_ids.update(gc.evidence_ids)
        fallback_total += rep.fallback_triggered_count
        inf_err_total += rep.inference_error_count
        latencies.append(rep.total_latency_ms)

        retained_set = set(sel.retained_claim_ids)
        retained_anns: List[V3ClaimAnnotationRecord] = []
        matched_gold_ids: Set[str] = set()
        jc_claims: List[ClaimEvalRecord] = []

        for cv in rep.claim_verifications:
            ann = ann_index[(qid, cv.claim_id)]
            gold_sup = ann.retrieved_evidence_supported in {GoldClaimSupport.ENTAILED, GoldClaimSupport.SUPPORTED}
            pred_sup = cv.accepted_for_retention
            total_claims += 1
            if ann.citation_supported:
                orig_cit_ok += 1
            if cv.original_citation_valid or bool(cv.repaired_evidence_ids):
                rep_avail_ok += 1
            # Honest gold-overlap check: repaired/mapped evidence must overlap gold evidence IDs
            # (never counting arbitrary non-empty repair IDs as "supported"!)
            if gold_ev_ids and (set(cv.evidence_ids) & gold_ev_ids):
                rep_gold_hit += 1
            elif not gold_ev_ids and ann.citation_supported:
                rep_gold_hit += 1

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

        pq_matched.append(len(matched_gold_ids))
        pq_total_gold.append(len(entailed_gold_ids))

        # Answer-level classification evaluated strictly on ACTUAL emitted content
        if not gold_answerable:
            total_unanswerable += 1
            if sel.decision == V3DecisionType.ABSTAIN:
                correct_abstain += 1
            else:
                total_answered += 1
                if sel.decision == V3DecisionType.PARTIAL_ANSWER:
                    incorrect_partial += 1
                else:
                    incorrect_full += 1
            continue

        total_answerable += 1
        if sel.decision == V3DecisionType.ABSTAIN or not sel.emitted_text.strip():
            false_abstain += 1
            continue

        total_answered += 1
        # Check faithfulness: zero unsupported substantive retained claims
        all_faithful = all(
            a.retrieved_evidence_supported in {GoldClaimSupport.ENTAILED, GoldClaimSupport.SUPPORTED}
            for a in retained_anns
            if a.completeness_tag != "header"
        )
        if all_faithful and retained_anns:
            faithful_answered += 1

        covers_all_gold = bool(entailed_gold_ids) and matched_gold_ids >= entailed_gold_ids
        covers_any_essential = bool(matched_gold_ids)  # auxiliary-only gets ZERO credit!

        if sel.decision == V3DecisionType.ANSWER:
            if all_faithful and covers_all_gold:
                full_correct += 1
            else:
                incorrect_full += 1
        else:  # PARTIAL_ANSWER
            has_disclosure = "Unresolved" in sel.emitted_text or bool(sel.unresolved_notes)
            if all_faithful and covers_any_essential and has_disclosure:
                valid_partial += 1
            else:
                incorrect_partial += 1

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
    useful_cov = (full_correct + valid_partial) / n if n else 0.0

    return {
        "n_questions": n,
        "answerable": total_answerable,
        "unanswerable": total_unanswerable,
        "full_answer_correct": full_correct,
        "incorrect_full_answer": incorrect_full,
        "valid_partial_answer": valid_partial,
        "incorrect_partial_answer": incorrect_partial,
        "correct_abstention": correct_abstain,
        "false_abstention": false_abstain,
        "false_abstention_rate": round(false_abstain / total_answerable, 4) if total_answerable else None,
        "unanswerable_rejection_rate": round(correct_abstain / total_unanswerable, 4) if total_unanswerable else None,
        "retained_answer_faithfulness": round(faithful_answered / total_answered, 4) if total_answered else None,
        "overall_useful_answer_coverage": round(useful_cov, 4),
        "unsupported_retained_claims": unsupp_retained_claims,
        "claim_tp": tp,
        "claim_fp": fp,
        "claim_fn": fn,
        "claim_tn": tn,
        "claim_precision": round(prec, 4),
        "claim_recall": round(rec, 4),
        "claim_f1": round(f1, 4),
        "claim_balanced_accuracy": round(bal_acc, 4) if bal_acc is not None else None,
        "original_citation_support_rate": round(orig_cit_ok / total_claims, 4) if total_claims else None,
        "accepted_claim_original_citation_support_rate": round(acc_orig_cit_ok / acc_claims_total, 4) if acc_claims_total else None,
        "repaired_evidence_gold_hit_rate": round(rep_gold_hit / total_claims, 4) if total_claims else None,
        "repaired_evidence_available_rate": round(rep_avail_ok / total_claims, 4) if total_claims else None,
        "completeness": comp,
        "joint_gold_claim_coverage": joint_cov,
        "fallback_triggered_total": fallback_total,
        "inference_error_total": inf_err_total,
        "mean_latency_ms": round(sum(latencies) / len(latencies), 2) if latencies else 0.0,
    }
