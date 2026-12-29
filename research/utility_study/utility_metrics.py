"""Paired verification-induced utility loss and 2x2 transition matrix analysis."""

from typing import Dict, List, Mapping, Any, Tuple
from research.utility_study.schemas import UtilityTransitionMatrix


def is_useful_answer(query_row: Mapping[str, Any]) -> bool:
    return bool(query_row.get("useful_correct", False))


def is_incorrect_answered(query_row: Mapping[str, Any]) -> bool:
    return str(query_row.get("outcome", "")).startswith("incorrect_")


def compute_utility_transition(
    baseline_id: str,
    verifier_id: str,
    baseline_per_q: Mapping[str, Mapping[str, Any]],
    verifier_per_q: Mapping[str, Mapping[str, Any]],
) -> UtilityTransitionMatrix:
    """
    Computes exact paired 2x2 transition matrix and verification-induced utility loss:
        L(B, V) = sum_i I(U_B(i)=1, U_V(i)=0) / sum_i I(U_B(i)=1)
    Returns None for ratio metrics when the baseline has zero useful answers.
    """
    qids = sorted(set(baseline_per_q.keys()) & set(verifier_per_q.keys()))
    if len(qids) != len(baseline_per_q) or len(qids) != len(verifier_per_q):
        raise ValueError(
            f"Question ID mismatch between {baseline_id} ({len(baseline_per_q)}) "
            f"and {verifier_id} ({len(verifier_per_q)})"
        )

    both_u = 0
    lost_ids: List[str] = []
    rec_ids: List[str] = []
    both_non = 0
    c_abs_gained = 0
    inc_prevented = 0
    new_f_abs = 0

    for qid in qids:
        b = baseline_per_q[qid]
        v = verifier_per_q[qid]
        ub = is_useful_answer(b)
        uv = is_useful_answer(v)
        if ub and uv:
            both_u += 1
        elif ub and not uv:
            lost_ids.append(qid)
        elif not ub and uv:
            rec_ids.append(qid)
        else:
            both_non += 1

        if b.get("outcome") != "correct_abstention" and v.get("outcome") == "correct_abstention":
            c_abs_gained += 1
        if is_incorrect_answered(b) and not is_incorrect_answered(v):
            inc_prevented += 1
        if b.get("outcome") != "false_abstention" and v.get("outcome") == "false_abstention":
            new_f_abs += 1

    b_useful_total = both_u + len(lost_ids)
    loss = round(len(lost_ids) / b_useful_total, 6) if b_useful_total > 0 else None
    retention = round(both_u / b_useful_total, 6) if b_useful_total > 0 else None

    return UtilityTransitionMatrix(
        baseline_id=baseline_id,
        verifier_id=verifier_id,
        n_queries=len(qids),
        both_useful=both_u,
        baseline_only_useful_lost=len(lost_ids),
        verifier_only_useful_recovered=len(rec_ids),
        both_non_useful=both_non,
        verification_induced_utility_loss=loss,
        useful_answer_retention=retention,
        net_useful_change=len(rec_ids) - len(lost_ids),
        correct_abstentions_gained=c_abs_gained,
        incorrect_answers_prevented=inc_prevented,
        new_false_abstentions=new_f_abs,
        lost_question_ids=lost_ids,
        recovered_question_ids=rec_ids,
    )
