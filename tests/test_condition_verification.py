"""
Unit tests for Step 4 conditional scope verification (`research/verification/condition_verification.py`).

Uses only `dev` split items (`Q-001`–`Q-010`) from `natural_questions_pilot10.jsonl`
and synthetic development mutations. Calibration and test splits are never accessed.
"""

import json
from pathlib import Path

from research.verification.condition_verification import (
    extract_condition_clauses,
    verify_conditional_scope,
)
from research.verification.schemas import BindingStatus, ConditionRelationType

DEV_PATH = Path(__file__).resolve().parents[1] / "research" / "data" / "questions" / "natural_questions_pilot10.jsonl"


def _load_dev_questions():
    with open(DEV_PATH, "r", encoding="utf-8") as f:
        return {row["question_id"]: row for row in map(json.loads, f)}


def test_conditional_paraphrases_and_applicability():
    # Equivalent paraphrase: "provided that" == "if"
    res1 = verify_conditional_scope(
        "syn_para_1",
        "The UE shall configure parameter P to 10 ms provided that condition X holds.",
        ["If condition X holds, the UE shall configure parameter P to 10 ms."],
    )
    assert res1.status == BindingStatus.MATCHED
    assert res1.relation_type == ConditionRelationType.EQUIVALENT

    # Equivalent applicability restriction (RedCap UE + FR2)
    res2 = verify_conditional_scope(
        "syn_app_1",
        "When operating in FR2, a RedCap UE shall support the configured BWP.",
        ["For a RedCap UE in FR2, the UE shall support the configured BWP."],
    )
    assert res2.status == BindingStatus.MATCHED
    assert res2.relation_type == ConditionRelationType.EQUIVALENT


def test_nested_3gpp_conditions_and_dev_q002():
    dev = _load_dev_questions()
    q2 = dev["Q-002"]
    evs = [e["text"] for e in q2["evidence"]]
    c1 = q2["gold_claims"][0]

    # Gold claim preserves the full nested 1> / 2> / 3> chain
    res_gold = verify_conditional_scope(
        c1["claim_id"], c1["text"], evs, question_context=q2["question"]
    )
    assert res_gold.status == BindingStatus.MATCHED
    assert res_gold.relation_type == ConditionRelationType.EQUIVALENT

    # Synthetic nested procedure preserved via "if X while Y"
    nested_ev = [
        "1> if T310 expires:\n"
        "2> if T300 is not running:\n"
        "3> the UE shall initiate RRC re-establishment."
    ]
    res_nested = verify_conditional_scope(
        "syn_nested_ok",
        "If T310 expires while T300 is not running, the UE shall initiate RRC re-establishment.",
        nested_ev,
    )
    assert res_nested.status == BindingStatus.MATCHED
    assert res_nested.relation_type == ConditionRelationType.EQUIVALENT


def test_missing_parent_condition_vs_question_context():
    nested_ev = [
        "1> if T310 expires:\n"
        "2> if T300 is not running:\n"
        "3> the UE shall initiate RRC re-establishment."
    ]
    # Without question context, dropping parent guard "if T310 expires" -> unsupported_generalization
    res_drop = verify_conditional_scope(
        "syn_drop_parent",
        "The UE shall initiate RRC re-establishment if T300 is not running.",
        nested_ev,
    )
    assert res_drop.status == BindingStatus.MISMATCH
    assert res_drop.relation_type == ConditionRelationType.UNSUPPORTED_GENERALIZATION

    # When established by the question context, omitting the shared parent guard is permitted
    res_ctx = verify_conditional_scope(
        "syn_ctx_parent",
        "The UE shall initiate RRC re-establishment if T300 is not running.",
        nested_ev,
        question_context="What does the UE do if T310 expires?",
    )
    assert res_ctx.status == BindingStatus.MATCHED
    assert res_ctx.relation_type == ConditionRelationType.EQUIVALENT


def test_else_branch_misattribution_and_dev_q010():
    dev = _load_dev_questions()
    q10 = dev["Q-010"]
    evs = [e["text"] for e in q10["evidence"]]

    for claim in q10["gold_claims"]:
        res = verify_conditional_scope(
            claim["claim_id"], claim["text"], evs, question_context=q10["question"]
        )
        assert res.status == BindingStatus.MATCHED

    # Synthetic else-branch inversion: clearing belongs to else-branch, not if-branch
    else_ev = [
        "1> if the UE supports feature A:\n"
        "2> the UE shall store VarRLF-Report;\n"
        "1> else:\n"
        "2> the UE shall clear VarRLF-Report."
    ]
    res_swap = verify_conditional_scope(
        "syn_else_swap",
        "If the UE supports feature A, the UE shall clear VarRLF-Report.",
        else_ev,
    )
    assert res_swap.status == BindingStatus.MISMATCH
    assert res_swap.relation_type == ConditionRelationType.BRANCH_MISATTRIBUTION


def test_and_or_substitution_and_negation():
    # AND -> OR substitution
    res_or = verify_conditional_scope(
        "syn_and_or",
        "The UE shall report CQI if condition A or condition B holds.",
        ["If condition A and condition B hold, the UE shall report CQI."],
    )
    assert res_or.status == BindingStatus.MISMATCH
    assert res_or.relation_type == ConditionRelationType.CONDITION_CONTRADICTION

    # Negated condition flip
    res_neg = verify_conditional_scope(
        "syn_neg",
        "If T310 is running, the UE shall initiate RRC re-establishment.",
        ["If T310 is not running, the UE shall initiate RRC re-establishment."],
    )
    assert res_neg.status == BindingStatus.MISMATCH
    assert res_neg.relation_type == ConditionRelationType.CONDITION_CONTRADICTION

    # Dev Q-007 neither...nor negative guards preserved
    dev = _load_dev_questions()
    q7 = dev["Q-007"]
    evs7 = [e["text"] for e in q7["evidence"]]
    for claim in q7["gold_claims"]:
        res7 = verify_conditional_scope(
            claim["claim_id"], claim["text"], evs7, question_context=q7["question"]
        )
        assert res7.status == BindingStatus.MATCHED


def test_exception_omission_wrong_action_and_overspecification():
    # Omitting "unless T311 is running"
    res_exc = verify_conditional_scope(
        "syn_exc_omit",
        "The UE shall release the RRC connection.",
        ["The UE shall release the RRC connection, unless T311 is running."],
    )
    assert res_exc.status == BindingStatus.MISMATCH
    assert res_exc.relation_type == ConditionRelationType.EXCEPTION_OMISSION

    # Condition attached to the wrong action
    res_wrong_act = verify_conditional_scope(
        "syn_wrong_act",
        "If condition X holds, the UE shall start T300.",
        ["If condition X holds, the UE shall stop T300; otherwise the UE shall start T300."],
    )
    assert res_wrong_act.status == BindingStatus.MISMATCH
    assert res_wrong_act.relation_type == ConditionRelationType.BRANCH_MISATTRIBUTION

    # Overspecification: adding an ungrounded restriction
    res_over = verify_conditional_scope(
        "syn_overspec",
        "If condition X holds and parameter Y is enabled, the UE shall transmit SRS.",
        ["If condition X holds, the UE shall transmit SRS."],
    )
    assert res_over.status == BindingStatus.MISMATCH
    assert res_over.relation_type == ConditionRelationType.OVERSPECIFICATION


def test_extraction_uncertain_and_missing_evidence():
    # Unparenthesized mixed AND + OR precedence
    res_mix = verify_conditional_scope(
        "syn_mixed",
        "If A and B or C holds, the UE shall transmit.",
        ["If A and B holds, the UE shall transmit."],
    )
    assert res_mix.status == BindingStatus.EXTRACTION_UNCERTAIN
    assert res_mix.relation_type == ConditionRelationType.EXTRACTION_UNCERTAIN

    # Nested double exception
    res_dbl_exc = verify_conditional_scope(
        "syn_dbl_exc",
        "The UE shall transmit unless T310 is running except when T311 is active.",
        ["The UE shall transmit unless T310 is running."],
    )
    assert res_dbl_exc.status == BindingStatus.EXTRACTION_UNCERTAIN
    assert res_dbl_exc.relation_type == ConditionRelationType.EXTRACTION_UNCERTAIN

    # Unresolved bare pronoun in condition
    res_pron = verify_conditional_scope(
        "syn_pronoun",
        "If it is configured, the UE shall transmit.",
        ["If SRS is configured, the UE shall transmit."],
    )
    assert res_pron.status == BindingStatus.EXTRACTION_UNCERTAIN
    assert res_pron.relation_type == ConditionRelationType.EXTRACTION_UNCERTAIN

    # Missing evidence
    res_miss = verify_conditional_scope(
        "syn_missing",
        "If condition X holds, the UE shall transmit.",
        [],
    )
    assert res_miss.status == BindingStatus.MISSING_EVIDENCE
    assert res_miss.relation_type == ConditionRelationType.MISSING_EVIDENCE

    # Sanity check clause parser extracts else_branch atoms
    parsed = extract_condition_clauses(
        "1> if A holds:\n2> UE shall X;\n1> else:\n2> UE shall Y.",
        is_evidence=True,
    )
    assert len(parsed) == 2
    assert any(g.kind == "else_branch" and g.negated for g in parsed[1].guards)
