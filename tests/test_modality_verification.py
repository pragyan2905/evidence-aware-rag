"""
Unit tests for Verifier Step 3: Normative Modality and Negation Verification.

Strictly uses development-split examples (`natural_questions_pilot10.jsonl`) and
controlled synthetic test cases (paraphrases, strengthening/weakening, polarity
reversals, negation-scope swaps across actions, and uncertainty cases).
Calibration and test splits are never inspected or used.
"""

import json
import os

from research.verification.modality_verification import (
    extract_modality_statements,
    verify_normative_modality,
)
from research.verification.schemas import BindingStatus, NormativeCategory

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _load_dev_pilot_by_id():
    path = os.path.join(ROOT, "research", "data", "questions", "natural_questions_pilot10.jsonl")
    with open(path, encoding="utf-8") as f:
        return {row["question_id"]: row for row in (json.loads(line) for line in f if line.strip())}


def test_dev_claims_and_normative_paraphrases_match_cleanly():
    dev = _load_dev_pilot_by_id()

    for qid in ("Q-001", "Q-002", "Q-003", "Q-004", "Q-005", "Q-007", "Q-008", "Q-010"):
        evs = [e["text"] for e in dev[qid]["evidence"]]
        for gc in dev[qid]["gold_claims"]:
            res = verify_normative_modality(gc["claim_id"], gc["text"], evs)
            assert res.status == BindingStatus.MATCHED, f"{gc['claim_id']}: {res.summary}"

    # Equivalent paraphrases for shall, shall not, should/should not, may, can/cannot, and expectation
    assert verify_normative_modality(
        "P_must",
        "The transmitting AM RLC entity must discard the indicated RLC SDU.",
        [e["text"] for e in dev["Q-007"]["evidence"]],
    ).status == BindingStatus.MATCHED

    assert verify_normative_modality(
        "P_req",
        "The transmitting AM RLC entity is required to discard the indicated RLC SDU.",
        [e["text"] for e in dev["Q-007"]["evidence"]],
    ).status == BindingStatus.MATCHED

    assert verify_normative_modality(
        "P_prohib",
        "The transmitting AM RLC entity is prohibited from introducing an RLC SN gap when discarding an RLC SDU.",
        [e["text"] for e in dev["Q-007"]["evidence"]],
    ).status == BindingStatus.MATCHED

    assert verify_normative_modality(
        "P_perm",
        "For SS-RSRP measurements, the UE is permitted to assume that the ratio of SSS EPRE to PBCH DM-RS EPRE is 0 dB.",
        [e["text"] for e in dev["Q-005"]["evidence"]],
    ).status == BindingStatus.MATCHED

    assert verify_normative_modality(
        "P_should",
        "The UE is recommended to configure parameter P.",
        ["The UE should configure parameter P."],
    ).status == BindingStatus.MATCHED

    assert verify_normative_modality(
        "P_should_not",
        "The UE is not recommended to configure parameter P.",
        ["The UE should not configure parameter P."],
    ).status == BindingStatus.MATCHED

    assert verify_normative_modality(
        "P_can",
        "The UE is capable of transmitting SRS inside an active BWP.",
        ["The UE can transmit SRS inside an active BWP."],
    ).status == BindingStatus.MATCHED

    assert verify_normative_modality(
        "P_cannot",
        "The UE is unable to transmit SRS outside an active BWP.",
        ["The UE cannot transmit SRS outside an active BWP."],
    ).status == BindingStatus.MATCHED

    assert verify_normative_modality(
        "P_exp_neg",
        "The UE does not expect to decode a PDSCH scheduled by SI-RNTI.",
        ["The UE is not expected to decode a PDSCH scheduled by SI-RNTI."],
    ).status == BindingStatus.MATCHED


def test_distinguishes_strengthening_weakening_and_polarity_reversal():
    dev = _load_dev_pilot_by_id()

    # Unsupported strengthening: permission (may) -> mandatory (shall)
    res_str1 = verify_normative_modality(
        "S1",
        "For SS-RSRP measurements, the UE shall assume that the ratio of SSS EPRE to PBCH DM-RS EPRE is 0 dB.",
        [e["text"] for e in dev["Q-005"]["evidence"]],
    )
    assert res_str1.status == BindingStatus.MISMATCH
    assert "unsupported_strengthening" in res_str1.flags
    assert "polarity_reversal" not in res_str1.flags

    # Unsupported strengthening: recommendation (should) -> mandatory (must)
    res_str2 = verify_normative_modality(
        "S2",
        "The UE must configure parameter P.",
        ["The UE should configure parameter P."],
    )
    assert res_str2.status == BindingStatus.MISMATCH
    assert "unsupported_strengthening" in res_str2.flags

    # Unsupported strengthening: conformance expectation (is not expected to) -> hard prohibition (shall not)
    res_str3 = verify_normative_modality(
        "S3",
        "The UE shall not decode a PDSCH scheduled by SI-RNTI.",
        ["The UE is not expected to decode a PDSCH scheduled by SI-RNTI."],
    )
    assert res_str3.status == BindingStatus.MISMATCH
    assert "unsupported_strengthening" in res_str3.flags

    # Unsupported weakening: mandatory (shall) -> permission (may) and recommendation (should)
    res_wk1 = verify_normative_modality(
        "W1",
        "When indicated by upper layers, the transmitting AM RLC entity may discard the indicated RLC SDU.",
        [e["text"] for e in dev["Q-007"]["evidence"]],
    )
    assert res_wk1.status == BindingStatus.MISMATCH
    assert "unsupported_weakening" in res_wk1.flags
    assert "polarity_reversal" not in res_wk1.flags

    res_wk2 = verify_normative_modality(
        "W2",
        "When indicated by upper layers, the transmitting AM RLC entity should discard the indicated RLC SDU.",
        [e["text"] for e in dev["Q-007"]["evidence"]],
    )
    assert res_wk2.status == BindingStatus.MISMATCH
    assert "unsupported_weakening" in res_wk2.flags

    # Genuine polarity reversal: prohibition (shall not) -> mandatory (shall)
    res_rev1 = verify_normative_modality(
        "R1",
        "The transmitting AM RLC entity shall introduce an RLC SN gap when discarding an RLC SDU.",
        [e["text"] for e in dev["Q-007"]["evidence"]],
    )
    assert res_rev1.status == BindingStatus.MISMATCH
    assert "polarity_reversal" in res_rev1.flags

    # Descriptive statement reversal on Q-005 (determines -> does not determine)
    res_rev_desc = verify_normative_modality(
        "R2",
        "The gNB does not determine the downlink transmit EPRE.",
        [e["text"] for e in dev["Q-005"]["evidence"]],
    )
    assert res_rev_desc.status == BindingStatus.MISMATCH
    assert "polarity_reversal" in res_rev_desc.flags


def test_binds_negation_and_modality_to_correct_action_and_entity():
    dev = _load_dev_pilot_by_id()

    # Bullet-inherited negative actions in structured 3GPP list ("it shall:\n- not segment...\n- not include...")
    ev_list = [
        "When a transmitting TM RLC entity forms TMD PDUs from RLC SDUs, it shall:\n"
        "- not segment the RLC SDUs;\n"
        "- not include any RLC headers in the TMD PDUs."
    ]
    stmts = extract_modality_statements(ev_list[0], is_evidence=True)
    assert all(s.category == NormativeCategory.PROHIBITION for s in stmts)
    assert any(s.action_verb == "segment" for s in stmts)
    assert any(s.action_verb == "include" for s in stmts)

    # Multi-modality passage where negation applies to a DIFFERENT action (submit=shall, segment=shall not)
    ev_mixed = [
        "When forming TMD PDUs, the transmitting TM RLC entity shall submit RLC SDUs, "
        "and shall not segment the RLC SDUs."
    ]
    res_wrong_neg = verify_normative_modality(
        "N1",
        "When forming TMD PDUs, the transmitting TM RLC entity shall not submit RLC SDUs.",
        ev_mixed,
    )
    assert res_wrong_neg.status == BindingStatus.MISMATCH
    assert "negation_scope_mismatch" in res_wrong_neg.flags

    # Swapping negation across both actions on Q-007
    res_swap_q7 = verify_normative_modality(
        "N2",
        "The transmitting side of an AM RLC entity shall not discard the indicated RLC SDU and shall introduce an RLC SN gap.",
        [e["text"] for e in dev["Q-007"]["evidence"]],
    )
    assert res_swap_q7.status == BindingStatus.MISMATCH
    assert "negation_scope_mismatch" in res_swap_q7.flags
    assert "polarity_reversal" in res_swap_q7.flags

    # Action on a different entity in evidence is NOT falsely conflated -> MISSING_EVIDENCE
    res_diff_entity = verify_normative_modality(
        "E_diff",
        "The UE determines the downlink transmit EPRE.",
        [e["text"] for e in dev["Q-005"]["evidence"]],
    )
    assert res_diff_entity.status == BindingStatus.MISSING_EVIDENCE


def test_modality_uncertainty_and_missing_evidence():
    dev = _load_dev_pilot_by_id()
    q7_ev = [e["text"] for e in dev["Q-007"]["evidence"]]

    for idx, text in enumerate([
        "The UE shall not both start T321 and clear VarRLF-Report.",
        "The UE cannot fail to clear VarRLF-Report.",
        "It shall not segment the RLC SDUs.",
        "The UE shall  consecutive actions.",
    ]):
        res = verify_normative_modality(f"U_{idx}", text, q7_ev)
        assert res.status == BindingStatus.EXTRACTION_UNCERTAIN, f"{text} -> {res}"
        assert "extraction_uncertain" in res.flags

    # Empty mapped evidence -> MISSING_EVIDENCE
    res_empty = verify_normative_modality(
        "M_empty",
        "The UE shall stop timer T316.",
        [],
    )
    assert res_empty.status == BindingStatus.MISSING_EVIDENCE
