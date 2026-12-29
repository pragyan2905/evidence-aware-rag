"""
Statistical evaluation helpers for natural and controlled benchmarks (Part I).

Reuses existing paired McNemar and grouped bootstrap logic without duplicating,
and adds Holm-Bonferroni correction, MCC, AUROC/AUPRC (continuous scores only),
strict paired correctness, and pairwise ranking accuracy.
"""

import math
from itertools import groupby
from typing import Any, Dict, List, Optional, Sequence, Tuple

def __getattr__(name: str):
    # Keep historical re-exports available without loading unrelated runners.
    if name in ("grouped_paired_bootstrap_ci", "mcnemar_test"):
        from research.evaluation import statistical_tests
        return getattr(statistical_tests, name)
    if name == "clopper_pearson_one_sided_upper":
        from research.v3.evaluation import clopper_pearson_one_sided_upper
        return clopper_pearson_one_sided_upper
    raise AttributeError(name)


def holm_bonferroni(p_values: Sequence[float]) -> List[float]:
    """Step-down Holm-Bonferroni adjusted p-values (preserving input order)."""
    m = len(p_values)
    if m == 0:
        return []
    indexed = sorted(enumerate(p_values), key=lambda kv: kv[1])
    adj = [0.0] * m
    running_max = 0.0
    for rank, (orig_idx, p) in enumerate(indexed):
        val = min(1.0, p * (m - rank))
        running_max = max(running_max, val)
        adj[orig_idx] = round(running_max, 6)
    return adj


def matthews_corrcoef(tp: int, fp: int, tn: int, fn: int) -> Optional[float]:
    den = (tp + fp) * (tp + fn) * (tn + fp) * (tn + fn)
    if den <= 0:
        return None
    return round((tp * tn - fp * fn) / math.sqrt(den), 6)


def binary_auroc(labels: Sequence[int], scores: Sequence[float]) -> Optional[float]:
    """Exact rank-based AUROC (Mann-Whitney U) with tie averaging. Positive class = 1."""
    if len(labels) != len(scores) or not labels:
        return None
    pos = [s for y, s in zip(labels, scores) if y == 1]
    neg = [s for y, s in zip(labels, scores) if y == 0]
    if not pos or not neg:
        return None
    wins = 0.0
    for ps in pos:
        for ns in neg:
            if ps > ns:
                wins += 1.0
            elif ps == ns:
                wins += 0.5
    return round(wins / (len(pos) * len(neg)), 6)


def binary_auprc(labels: Sequence[int], scores: Sequence[float]) -> Optional[float]:
    """Average precision (step-wise AUPRC) for binary positive class = 1."""
    if len(labels) != len(scores) or not labels:
        return None
    total_pos = sum(1 for y in labels if y == 1)
    if total_pos == 0 or total_pos == len(labels):
        return None
    paired = sorted(zip(scores, labels), key=lambda x: x[0], reverse=True)
    tp = 0
    ap = 0.0
    retrieved = 0
    for _, group in groupby(paired, key=lambda item: item[0]):
        block = list(group)
        new_tp = sum(y for _, y in block)
        tp += new_tp
        retrieved += len(block)
        ap += new_tp * tp / retrieved
    return round(ap / total_pos, 6)


def error_detection_metrics(
    y_true_unsupported: Sequence[bool],
    y_pred_reject: Sequence[bool],
    continuous_reject_scores: Optional[Sequence[float]] = None,
) -> Dict[str, Any]:
    """
    Unsupported claims are the POSITIVE class for technical error detection.
    Also reports supported-claim acceptance and false rejection explicitly.
    """
    if len(y_true_unsupported) != len(y_pred_reject):
        raise ValueError("Mismatched label and prediction lengths.")
    tp = sum(1 for t, p in zip(y_true_unsupported, y_pred_reject) if t and p)
    fp = sum(1 for t, p in zip(y_true_unsupported, y_pred_reject) if not t and p)
    fn = sum(1 for t, p in zip(y_true_unsupported, y_pred_reject) if t and not p)
    tn = sum(1 for t, p in zip(y_true_unsupported, y_pred_reject) if not t and not p)

    prec = (tp / (tp + fp)) if (tp + fp) else None
    rec = (tp / (tp + fn)) if (tp + fn) else None
    spec = (tn / (tn + fp)) if (tn + fp) else None  # supported-claim acceptance
    frr = (fp / (tn + fp)) if (tn + fp) else None
    f1_pos = (2 * tp / (2 * tp + fp + fn)) if (2 * tp + fp + fn) else None
    f1_neg = (2 * tn / (2 * tn + fp + fn)) if (2 * tn + fp + fn) else None
    macro_f1 = (0.5 * (f1_pos + f1_neg)) if (f1_pos is not None and f1_neg is not None) else None
    bal_acc = (0.5 * (rec + spec)) if (rec is not None and spec is not None) else None
    mcc = matthews_corrcoef(tp, fp, tn, fn)

    auroc = None
    auprc = None
    if continuous_reject_scores is not None and len(continuous_reject_scores) == len(y_true_unsupported):
        int_y = [1 if t else 0 for t in y_true_unsupported]
        auroc = binary_auroc(int_y, continuous_reject_scores)
        auprc = binary_auprc(int_y, continuous_reject_scores)

    return {
        "n": len(y_true_unsupported),
        "tp_unsupp_caught": tp,
        "fp_supp_rejected": fp,
        "fn_unsupp_missed": fn,
        "tn_supp_accepted": tn,
        "unsupported_precision": round(prec, 4) if prec is not None else None,
        "unsupported_recall": round(rec, 4) if rec is not None else None,
        "supported_acceptance_rate": round(spec, 4) if spec is not None else None,
        "false_rejection_rate": round(frr, 4) if frr is not None else None,
        "balanced_accuracy": round(bal_acc, 4) if bal_acc is not None else None,
        "macro_f1": round(macro_f1, 4) if macro_f1 is not None else None,
        "mcc": mcc,
        "auroc": auroc,
        "auprc": auprc,
    }


def matched_pair_metrics(
    pair_rows: Sequence[Dict[str, Any]],
) -> Dict[str, Any]:
    """
    Each item in `pair_rows` has:
      - source_group: str
      - supported_accepted: bool
      - mutated_accepted: bool
      - supported_score: Optional[float] (higher = more supported)
      - mutated_score: Optional[float]
    Computes micro and source-balanced macro strict paired correctness + pairwise ranking.
    """
    if not pair_rows:
        return {"n_pairs": 0, "strict_paired_correctness": None}
    n = len(pair_rows)
    both_acc = sum(1 for r in pair_rows if r["supported_accepted"] and r["mutated_accepted"])
    both_rej = sum(1 for r in pair_rows if (not r["supported_accepted"]) and (not r["mutated_accepted"]))
    dist = sum(1 for r in pair_rows if r["supported_accepted"] and (not r["mutated_accepted"]))
    rev = sum(1 for r in pair_rows if (not r["supported_accepted"]) and r["mutated_accepted"])

    by_grp: Dict[str, List[float]] = {}
    rank_vals: List[float] = []
    for r in pair_rows:
        ok = 1.0 if (r["supported_accepted"] and not r["mutated_accepted"]) else 0.0
        by_grp.setdefault(r["source_group"], []).append(ok)
        ss, ms = r.get("supported_score"), r.get("mutated_score")
        if ss is not None and ms is not None:
            rank_vals.append(1.0 if ss > ms else (0.5 if ss == ms else 0.0))

    macro_strict = sum(sum(v) / len(v) for v in by_grp.values()) / len(by_grp)
    return {
        "n_pairs": n,
        "n_source_groups": len(by_grp),
        "correctly_distinguished": dist,
        "both_accepted": both_acc,
        "both_rejected": both_rej,
        "reversed": rev,
        "strict_paired_correctness_micro": round(dist / n, 4),
        "strict_paired_correctness_macro_by_source": round(macro_strict, 4),
        "pairwise_ranking_accuracy": round(sum(rank_vals) / len(rank_vals), 4) if rank_vals else None,
        "n_ranked_pairs": len(rank_vals),
    }


__all__ = [
    "grouped_paired_bootstrap_ci",
    "mcnemar_test",
    "clopper_pearson_one_sided_upper",
    "holm_bonferroni",
    "matthews_corrcoef",
    "binary_auroc",
    "binary_auprc",
    "error_detection_metrics",
    "matched_pair_metrics",
]
