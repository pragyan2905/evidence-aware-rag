"""
Evaluation metrics for comparing RAG configurations E0-E3.

Computes:
  - Claim-level support precision, recall, F1, and unsupported claim rate
  - Citation precision and numeric grounding error rate
  - Answer coverage, selective risk, false abstention rate, and abstention accuracy
  - Verification latency summary (mean, median, p95 in ms)
"""

import statistics
from typing import Dict, List, Optional, Sequence
from pydantic import BaseModel, Field

from research.verification.schemas import DecisionType


class EvaluatedClaimRecord(BaseModel):
    """Per-claim alignment between gold annotations and system verification/acceptance."""

    claim_id: str
    gold_supported: bool
    predicted_supported: bool
    valid_citations_count: int = 0
    total_citations_count: int = 0
    has_numeric_error: bool = False
    # Independent evaluation labels (addressing positional & label conflation bugs)
    gold_label: Optional[str] = None
    gold_factually_correct: Optional[bool] = None
    gold_evidence_supported: Optional[bool] = None
    gold_citation_supported: Optional[bool] = None
    completeness_relevant: Optional[bool] = None


class EvaluatedQueryRecord(BaseModel):
    """Per-query record used to compute answer-level and claim-level metrics."""

    query_id: str
    source_group: Optional[str] = None
    config_name: str
    category: str = ""
    gold_answerable: bool
    predicted_decision: DecisionType
    answer_is_correct: bool
    gold_claim_recall: Optional[float] = None
    verification_latency_ms: float = 0.0
    retained_claim_ids: Optional[List[str]] = None
    claims: List[EvaluatedClaimRecord] = Field(default_factory=list)


def _safe_div(num: float, den: float, default: Optional[float] = 0.0) -> Optional[float]:
    return round(num / den, 4) if den > 0 else default


def _percentile(values: Sequence[float], q: float) -> float:
    if not values:
        return 0.0
    sorted_vals = sorted(values)
    idx = (len(sorted_vals) - 1) * q
    lo = int(idx)
    hi = min(lo + 1, len(sorted_vals) - 1)
    frac = idx - lo
    return sorted_vals[lo] * (1.0 - frac) + sorted_vals[hi] * frac


def compute_evaluation_metrics(records: Sequence[EvaluatedQueryRecord]) -> Dict[str, object]:
    """Computes the full metric summary for one experimental configuration."""
    total_queries = len(records)
    if total_queries == 0:
        return {"total_queries": 0}

    answered = [r for r in records if r.predicted_decision != DecisionType.ABSTAIN]
    abstained = [r for r in records if r.predicted_decision == DecisionType.ABSTAIN]
    answerable = [r for r in records if r.gold_answerable]
    unanswerable = [r for r in records if not r.gold_answerable]

    # Answer-level selective prediction metrics
    answer_coverage = _safe_div(len(answered), total_queries)
    answered_errors = sum(1 for r in answered if not r.answer_is_correct)
    selective_risk = _safe_div(answered_errors, len(answered))

    false_abstentions = sum(
        1 for r in answerable if r.predicted_decision == DecisionType.ABSTAIN
    )
    false_abstention_rate = _safe_div(false_abstentions, len(answerable))

    correct_abstention_decisions = sum(
        1
        for r in records
        if (r.gold_answerable and r.predicted_decision != DecisionType.ABSTAIN)
        or (not r.gold_answerable and r.predicted_decision == DecisionType.ABSTAIN)
    )
    abstention_accuracy = _safe_div(correct_abstention_decisions, total_queries)

    unanswerable_rejected = sum(
        1 for r in unanswerable if r.predicted_decision == DecisionType.ABSTAIN
    )
    unanswerable_rejection_rate = _safe_div(unanswerable_rejected, len(unanswerable))

    # Claim-level metrics across all claims
    all_claims = [c for r in records for c in r.claims]
    tp = sum(1 for c in all_claims if c.predicted_supported and c.gold_supported)
    fp = sum(1 for c in all_claims if c.predicted_supported and not c.gold_supported)
    fn = sum(1 for c in all_claims if not c.predicted_supported and c.gold_supported)
    tn = sum(1 for c in all_claims if not c.predicted_supported and not c.gold_supported)

    claim_precision = _safe_div(tp, tp + fp)
    claim_recall = _safe_div(tp, tp + fn)
    claim_f1 = _safe_div(2 * claim_precision * claim_recall, claim_precision + claim_recall)

    supp_acc_rate = _safe_div(tp, tp + fn, default=None)  # TPR
    unsupp_rej_rate = _safe_div(tn, tn + fp, default=None)  # TNR / specificity
    bal_acc = (
        round(0.5 * (supp_acc_rate + unsupp_rej_rate), 4)
        if (supp_acc_rate is not None and unsupp_rej_rate is not None)
        else None
    )
    neg_precision = _safe_div(tn, tn + fn, default=None)
    neg_f1 = (
        _safe_div(2 * neg_precision * unsupp_rej_rate, neg_precision + unsupp_rej_rate, default=None)
        if (neg_precision is not None and unsupp_rej_rate is not None)
        else None
    )
    macro_f1 = (
        round(0.5 * (claim_f1 + neg_f1), 4)
        if neg_f1 is not None
        else None
    )
    trivial_always_reject_acc = _safe_div(tn + fp, len(all_claims), default=None)

    accepted_claims = [c for c in all_claims if c.predicted_supported]
    unsupported_accepted = sum(1 for c in accepted_claims if not c.gold_supported)
    unsupported_claim_rate = _safe_div(unsupported_accepted, len(accepted_claims))

    total_cits = sum(c.total_citations_count for c in all_claims)
    valid_cits = sum(c.valid_citations_count for c in all_claims)
    citation_precision = _safe_div(valid_cits, total_cits)

    numeric_errors = sum(1 for c in all_claims if c.has_numeric_error)
    numeric_grounding_error_rate = _safe_div(numeric_errors, len(all_claims))

    latencies = [r.verification_latency_ms for r in records]
    comp_recalls = [r.gold_claim_recall for r in records if r.gold_claim_recall is not None]
    mean_completeness = round(statistics.mean(comp_recalls), 4) if comp_recalls else None

    factual_claims = [c for c in all_claims if c.gold_factually_correct is not None]
    factual_unknown_count = sum(1 for c in all_claims if c.gold_factually_correct is None)
    factual_acc = (
        _safe_div(sum(1 for c in factual_claims if c.predicted_supported == c.gold_factually_correct), len(factual_claims), default=None)
        if factual_claims
        else None
    )
    cit_sup_claims = [c for c in all_claims if c.gold_citation_supported is not None]
    cit_sup_rate = (
        _safe_div(sum(1 for c in cit_sup_claims if c.gold_citation_supported), len(cit_sup_claims), default=None)
        if cit_sup_claims
        else None
    )
    acc_cit_claims = [c for c in accepted_claims if c.gold_citation_supported is not None]
    acc_cit_rate = (
        _safe_div(sum(1 for c in acc_cit_claims if c.gold_citation_supported), len(acc_cit_claims), default=None)
        if acc_cit_claims
        else None
    )

    return {
        "total_queries": total_queries,
        "answered_queries": len(answered),
        "abstained_queries": len(abstained),
        "zero_coverage": len(answered) == 0,
        "zero_accepted_claims": len(accepted_claims) == 0,
        "answer_coverage": answer_coverage,
        "selective_risk": selective_risk,
        "selective_risk_defined": len(answered) > 0,
        "false_abstention_rate": false_abstention_rate,
        "abstention_accuracy": abstention_accuracy,
        "unanswerable_rejection_rate": unanswerable_rejection_rate,
        "answer_completeness_recall": mean_completeness,
        "total_claims": len(all_claims),
        "accepted_claims": len(accepted_claims),
        "claim_support_precision": claim_precision,
        "claim_support_precision_defined": (tp + fp) > 0,
        "claim_support_recall": claim_recall,
        "claim_support_f1": claim_f1,
        "balanced_accuracy": bal_acc,
        "macro_f1": macro_f1,
        "supported_claim_acceptance_rate": supp_acc_rate,
        "unsupported_claim_rejection_rate": unsupp_rej_rate,
        "trivial_always_reject_accuracy": trivial_always_reject_acc,
        "unsupported_claim_rate": unsupported_claim_rate,
        "unsupported_claim_rate_defined": len(accepted_claims) > 0,
        "claim_factual_agreement": factual_acc,
        "factual_unknown_count": factual_unknown_count,
        "citation_precision": citation_precision,
        "citation_precision_defined": total_cits > 0,
        "gold_citation_support_rate": cit_sup_rate,
        "input_claim_citation_support_rate": cit_sup_rate,
        "accepted_claim_citation_support_rate": acc_cit_rate,
        "accepted_claim_citation_support_defined": len(acc_cit_claims) > 0,
        "numeric_grounding_error_rate": numeric_grounding_error_rate,
        "mean_verification_latency_ms": round(statistics.mean(latencies), 3),
        "median_verification_latency_ms": round(statistics.median(latencies), 3),
        "p95_verification_latency_ms": round(_percentile(latencies, 0.95), 3),
    }
