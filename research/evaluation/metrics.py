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
    """Per-claim alignment between gold support label and system acceptance."""

    claim_id: str
    gold_supported: bool
    predicted_supported: bool
    valid_citations_count: int = 0
    total_citations_count: int = 0
    has_numeric_error: bool = False


class EvaluatedQueryRecord(BaseModel):
    """Per-query record used to compute answer-level and claim-level metrics."""

    query_id: str
    config_name: str
    category: str = ""
    gold_answerable: bool
    predicted_decision: DecisionType
    answer_is_correct: bool
    verification_latency_ms: float = 0.0
    claims: List[EvaluatedClaimRecord] = Field(default_factory=list)


def _safe_div(num: float, den: float) -> float:
    return round(num / den, 4) if den > 0 else 0.0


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

    claim_precision = _safe_div(tp, tp + fp)
    claim_recall = _safe_div(tp, tp + fn)
    claim_f1 = _safe_div(2 * claim_precision * claim_recall, claim_precision + claim_recall)

    accepted_claims = [c for c in all_claims if c.predicted_supported]
    unsupported_accepted = sum(1 for c in accepted_claims if not c.gold_supported)
    unsupported_claim_rate = _safe_div(unsupported_accepted, len(accepted_claims))

    total_cits = sum(c.total_citations_count for c in all_claims)
    valid_cits = sum(c.valid_citations_count for c in all_claims)
    citation_precision = _safe_div(valid_cits, total_cits)

    numeric_errors = sum(1 for c in all_claims if c.has_numeric_error)
    numeric_grounding_error_rate = _safe_div(numeric_errors, len(all_claims))

    latencies = [r.verification_latency_ms for r in records]

    return {
        "total_queries": total_queries,
        "answered_queries": len(answered),
        "abstained_queries": len(abstained),
        "answer_coverage": answer_coverage,
        "selective_risk": selective_risk,
        "false_abstention_rate": false_abstention_rate,
        "abstention_accuracy": abstention_accuracy,
        "unanswerable_rejection_rate": unanswerable_rejection_rate,
        "total_claims": len(all_claims),
        "claim_support_precision": claim_precision,
        "claim_support_recall": claim_recall,
        "claim_support_f1": claim_f1,
        "unsupported_claim_rate": unsupported_claim_rate,
        "citation_precision": citation_precision,
        "numeric_grounding_error_rate": numeric_grounding_error_rate,
        "mean_verification_latency_ms": round(statistics.mean(latencies), 3),
        "median_verification_latency_ms": round(statistics.median(latencies), 3),
        "p95_verification_latency_ms": round(_percentile(latencies, 0.95), 3),
    }
