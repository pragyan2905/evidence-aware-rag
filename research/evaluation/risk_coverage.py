"""
Risk-coverage curve generation and Area Under the Risk-Coverage Curve (AURC).

Sweeps `min_supported_ratio` across verification reports to quantify the trade-off
between answer coverage (fraction answered) and selective risk (error rate among answered).
"""

from typing import Dict, List, Sequence, Tuple
import numpy as np

from research.verification.abstention import decide_abstention
from research.verification.combined_verifier import decide_combined_abstention
from research.verification.pipeline import VerificationReport
from research.verification.schemas import DecisionType


def compute_aurc(points: Sequence[Dict[str, float]]) -> float:
    """
    Computes Area Under the Risk-Coverage Curve using trapezoidal integration
    over coverage points sorted ascending.
    """
    if len(points) < 2:
        return 0.0
    sorted_pts = sorted(points, key=lambda p: p["coverage"])
    coverages = [p["coverage"] for p in sorted_pts]
    risks = [p["selective_risk"] for p in sorted_pts]
    if hasattr(np, "trapezoid"):
        area = float(np.trapezoid(risks, coverages))
    else:
        area = float(np.trapz(risks, coverages))
    return round(abs(area), 4)


def sweep_risk_coverage(
    reports: Sequence[VerificationReport],
    gold_answerable: Sequence[bool],
    gold_correct_if_answered: Sequence[bool],
    thresholds: Sequence[float] = (0.0, 0.25, 0.5, 0.75, 1.0),
    abstain_on_critical_failure: bool = True,
) -> Dict[str, object]:
    """
    Re-evaluates abstention decisions across `thresholds` without re-running NLI or LLM calls.
    Uses `decide_combined_abstention` when `combined_claim_results` are populated (E3-E5),
    and legacy `decide_abstention` for E1/E2. Records the reliability score / threshold policy
    explicitly (`heuristic_min_supported_ratio` vs `heuristic_reliability_cutoff`).
    """
    if not (len(reports) == len(gold_answerable) == len(gold_correct_if_answered)):
        raise ValueError("reports, gold_answerable, and gold_correct_if_answered must have same length.")

    n = len(reports)
    curve: List[Dict[str, object]] = []

    for thr in thresholds:
        answered_count = 0
        answered_errors = 0

        for rep, ans_ok in zip(reports, gold_correct_if_answered):
            if rep.combined_claim_results:
                dec = decide_combined_abstention(
                    claim_verifications=rep.combined_claim_results,
                    cleaned_answer=rep.claim_extraction.cleaned_answer,
                    min_supported_ratio=thr,
                    abstain_on_critical_failure=abstain_on_critical_failure,
                )
            else:
                dec = decide_abstention(
                    claims=rep.claim_extraction.claims,
                    mappings=rep.evidence_mappings,
                    nli_results=rep.nli_claim_results or None,
                    det_results=rep.deterministic_results or None,
                    cleaned_answer=rep.claim_extraction.cleaned_answer,
                    min_supported_ratio=thr,
                    abstain_on_critical_failure=abstain_on_critical_failure,
                )
            if dec.decision != DecisionType.ABSTAIN:
                answered_count += 1
                if not ans_ok:
                    answered_errors += 1

        coverage = round(answered_count / n, 4) if n else 0.0
        risk = round(answered_errors / answered_count, 4) if answered_count else None
        curve.append({
            "threshold": float(thr),
            "coverage": coverage,
            "selective_risk": 0.0 if risk is None else risk,
            "selective_risk_defined": risk is not None,
            "answered": answered_count,
            "errors": answered_errors,
        })

    return {
        "policy": "min_supported_ratio_with_critical_failure_block",
        "reliability_score_note": "heuristic_uncalibrated",
        "aurc": compute_aurc(curve),
        "points": curve,
    }
