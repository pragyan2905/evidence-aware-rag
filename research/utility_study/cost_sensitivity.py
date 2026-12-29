"""
Cost-sensitive verification utility & break-even analysis (Part H).

Strictly separates:
  - Claim-level utility: Delta U = p * r * C_e - (1 - p) * f * C_r
  - Answer-level (query-level) utility across mutually exclusive outcomes.
Handles undefined denominators and zero-count edges explicitly.
"""

from typing import Any, Dict, List, Optional, Sequence
from research.v3.evaluation import clopper_pearson_one_sided_upper


def incremental_claim_utility(
    prevalence_p: float,
    detection_rate_r: float,
    false_rejection_rate_f: float,
    cost_error_ce: float,
    cost_reject_cr: float = 1.0,
) -> float:
    """Delta U relative to always accepting every claim."""
    return (prevalence_p * detection_rate_r * cost_error_ce) - (
        (1.0 - prevalence_p) * false_rejection_rate_f * cost_reject_cr
    )


def break_even_prevalence(
    detection_rate_r: float,
    false_rejection_rate_f: float,
    cost_error_ce: float = 1.0,
    cost_reject_cr: float = 1.0,
) -> Optional[float]:
    """p* = (f * C_r) / (r * C_e + f * C_r). Returns None if denominator is 0."""
    num = false_rejection_rate_f * cost_reject_cr
    den = detection_rate_r * cost_error_ce + num
    if den <= 0.0:
        return None
    return num / den


def break_even_cost_ratio(
    prevalence_p: float,
    detection_rate_r: float,
    false_rejection_rate_f: float,
) -> Optional[float]:
    """C_e / C_r = ((1 - p) * f) / (p * r). Returns None if p * r == 0."""
    den = prevalence_p * detection_rate_r
    if den <= 0.0:
        return None
    return ((1.0 - prevalence_p) * false_rejection_rate_f) / den


def build_claim_cost_sensitivity_rows(
    config_id: str,
    tp_unsupported_caught: int,
    fn_unsupported_missed: int,
    fp_supported_rejected: int,
    tn_supported_accepted: int,
    prevalences: Sequence[float],
    cost_ratios: Sequence[float],
    extraction_version: str,
) -> Dict[str, Any]:
    """
    Note on class convention (Part I2): unsupported claims are the positive class
    for technical error detection:
      r = detected_unsupported / total_unsupported
      f = rejected_supported / total_supported
    """
    total_unsupp = tp_unsupported_caught + fn_unsupported_missed
    total_supp = fp_supported_rejected + tn_supported_accepted
    r = (tp_unsupported_caught / total_unsupp) if total_unsupp > 0 else None
    f = (fp_supported_rejected / total_supp) if total_supp > 0 else None

    r_cp_hi = clopper_pearson_one_sided_upper(tp_unsupported_caught, total_unsupp, alpha=0.05) if total_unsupp else None
    f_cp_hi = clopper_pearson_one_sided_upper(fp_supported_rejected, total_supp, alpha=0.05) if total_supp else None

    grid_rows: List[Dict[str, Any]] = []
    breakeven_rows: List[Dict[str, Any]] = []

    if r is not None and f is not None:
        for cr in cost_ratios:
            p_star = break_even_prevalence(r, f, cost_error_ce=cr, cost_reject_cr=1.0)
            breakeven_rows.append({
                "config_id": config_id,
                "extraction_version": extraction_version,
                "cost_ratio_ce_over_cr": cr,
                "detection_rate_r": round(r, 6),
                "false_rejection_rate_f": round(f, 6),
                "break_even_prevalence": round(p_star, 6) if p_star is not None else None,
                "undefined_reason": None if p_star is not None else "zero_denominator",
            })
        for p in prevalences:
            be_cr = break_even_cost_ratio(p, r, f)
            for cr in cost_ratios:
                du = incremental_claim_utility(p, r, f, cost_error_ce=cr, cost_reject_cr=1.0)
                grid_rows.append({
                    "config_id": config_id,
                    "extraction_version": extraction_version,
                    "prevalence_p": p,
                    "cost_ratio_ce_over_cr": cr,
                    "delta_u_per_claim": round(du, 6),
                    "beneficial_vs_always_accept": du > 0.0,
                    "break_even_cost_ratio_at_p": round(be_cr, 6) if be_cr is not None else None,
                    "small_sample_warning": (total_unsupp < 20),
                })

    return {
        "config_id": config_id,
        "extraction_version": extraction_version,
        "raw_counts": {
            "unsupported_caught": tp_unsupported_caught,
            "unsupported_missed": fn_unsupported_missed,
            "total_unsupported": total_unsupp,
            "supported_rejected": fp_supported_rejected,
            "supported_accepted": tn_supported_accepted,
            "total_supported": total_supp,
        },
        "detection_rate_r": round(r, 6) if r is not None else None,
        "false_rejection_rate_f": round(f, 6) if f is not None else None,
        "detection_rate_cp95_upper": r_cp_hi,
        "false_rejection_cp95_upper": f_cp_hi,
        "small_sample_warning": (total_unsupp < 20),
        "breakeven_rows": breakeven_rows,
        "grid_rows": grid_rows,
    }


def query_level_utility_score(
    counts: Dict[str, int],
    payoffs: Dict[str, float],
) -> Dict[str, Any]:
    """
    Computes expected query-level utility over mutually exclusive outcomes:
      - full_correct
      - valid_partial
      - incomplete_faithful_answer (incorrect_full or incorrect_partial where all retained claims are faithful)
      - incorrect_answer_unfaithful
      - correct_abstention
      - false_abstention
    """
    total = sum(counts.values())
    if total == 0:
        return {"total_queries": 0, "total_utility": 0.0, "mean_utility": None}
    total_u = sum(counts.get(k, 0) * payoffs.get(k, 0.0) for k in counts)
    return {
        "total_queries": total,
        "total_utility": round(total_u, 4),
        "mean_utility": round(total_u / total, 6),
        "counts": dict(counts),
        "payoffs": dict(payoffs),
    }
