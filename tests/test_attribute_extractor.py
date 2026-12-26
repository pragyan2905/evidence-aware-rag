"""
Unit tests for Verifier Step 1: Attribute Extraction and Entity-Parameter-Value Binding.

Strictly uses synthetic fixtures and development-split examples (`Q-001`..`Q-009` in
`natural_questions_pilot10.jsonl`). Calibration and test splits are never inspected or used here.
"""

import json
import os

from research.verification.attribute_extractor import (
    extract_claim_attributes,
    extract_evidence_attributes,
    verify_entity_parameter_binding,
)
from research.verification.schemas import BindingStatus

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _load_dev_pilot_by_id():
    path = os.path.join(ROOT, "research", "data", "questions", "natural_questions_pilot10.jsonl")
    with open(path, encoding="utf-8") as f:
        return {row["question_id"]: row for row in (json.loads(line) for line in f if line.strip())}


def test_list_header_and_nested_branch_attribute_extraction():
    dev = _load_dev_pilot_by_id()

    # Bullet list header ("subcarrier spacing") must bind to FR1=15 kHz and FR2=60 kHz
    q3_ev = [e["text"] for e in dev["Q-003"]["evidence"]]
    ev3 = extract_evidence_attributes(q3_ev)
    fr1_vals = [b for b in ev3.bindings if b.entity == "FR1" and b.parameter == "subcarrier spacing"]
    fr2_vals = [b for b in ev3.bindings if b.entity == "FR2" and b.parameter == "subcarrier spacing"]
    assert len(fr1_vals) == 1 and fr1_vals[0].canonical_value == 0.015
    assert len(fr2_vals) == 1 and fr2_vals[0].canonical_value == 0.060

    # Nested 1>..7> branch context in Q-002 (FR2 + RedCap + useAutonomousGaps -> T321 = 6 s)
    for idx, gc in enumerate(dev["Q-002"]["gold_claims"]):
        res = verify_entity_parameter_binding(
            claim_id=f"Q-002_C{idx+1}",
            claim_text=gc["text"],
            evidence_texts=[e["text"] for e in dev["Q-002"]["evidence"]],
        )
        assert res.status == BindingStatus.MATCHED, res.summary


def test_dev_positive_claims_match_and_unit_equivalence_holds():
    dev = _load_dev_pilot_by_id()
    for qid in ("Q-001", "Q-003", "Q-004", "Q-005"):
        ev_texts = [e["text"] for e in dev[qid]["evidence"]]
        for gc in dev[qid]["gold_claims"]:
            res = verify_entity_parameter_binding(gc["claim_id"], gc["text"], ev_texts)
            assert res.status == BindingStatus.MATCHED, f"{gc['claim_id']}: {res.summary}"

    # 9000 bytes == 72000 bits via numeric_check unit normalization
    q1_ev = [e["text"] for e in dev["Q-001"]["evidence"]]
    res_bits = verify_entity_parameter_binding(
        "C_equiv",
        "The maximum supported size of a PDCP SDU is 72000 bits.",
        q1_ev,
    )
    assert res_bits.status == BindingStatus.MATCHED


def test_detects_entity_value_parameter_and_branch_swaps_despite_token_overlap():
    dev = _load_dev_pilot_by_id()

    # 1. Cross-branch swap: both 'FR1' and '60 kHz' exist in Q-003 evidence, but wrong binding
    res_fr_swap = verify_entity_parameter_binding(
        "S_fr_swap",
        "For slot numbering in the tables, a subcarrier spacing of 60 kHz shall be assumed for FR1.",
        [e["text"] for e in dev["Q-003"]["evidence"]],
    )
    assert res_fr_swap.status == BindingStatus.MISMATCH
    assert "value_or_unit_mismatch" in res_fr_swap.flags

    # 2. Nested 1 Rx RedCap swap: FR1 uses 3 s, FR2 uses 6 s
    res_t321_swap = verify_entity_parameter_binding(
        "S_t321_swap",
        (
            "A RedCap UE with 1 Rx branch shall start timer T321 with the timer value set to 3 seconds "
            "for that measId when reportType is reportCGI, the measObject concerns NR FR2, and useAutonomousGaps is included."
        ),
        [e["text"] for e in dev["Q-002"]["evidence"]],
    )
    assert res_t321_swap.status == BindingStatus.MISMATCH
    assert "value_or_unit_mismatch" in res_t321_swap.flags

    # 3. Entity misattribution: UE vs gNB on downlink transmit EPRE
    res_actor_swap = verify_entity_parameter_binding(
        "S_actor_swap",
        "The UE determines the downlink transmit EPRE.",
        [e["text"] for e in dev["Q-005"]["evidence"]],
    )
    assert res_actor_swap.status == BindingStatus.MISMATCH
    assert "entity_mismatch" in res_actor_swap.flags

    # 4. Range-qualifier swap: UM 6-bit takes 0..63, not 0..4095
    res_range_swap = verify_entity_parameter_binding(
        "S_range_swap",
        "All state variables related to UM data transfer can take values from 0 to 4095 for 6 bit SN.",
        [e["text"] for e in dev["Q-004"]["evidence"]],
    )
    assert res_range_swap.status == BindingStatus.MISMATCH
    assert "value_or_unit_mismatch" in res_range_swap.flags

    # 5. Parameter swap when both timers appear in evidence
    ev_two_timers = [
        "Upon initiation, the UE checks T300 and starts timer T321 with the timer value set to 200 ms."
    ]
    res_param_swap = verify_entity_parameter_binding(
        "S_param_swap",
        "The UE starts timer T300 with the timer value set to 200 ms.",
        ev_two_timers,
    )
    assert res_param_swap.status == BindingStatus.MISMATCH
    assert "parameter_mismatch" in res_param_swap.flags


def test_distinguishes_missing_evidence_and_extraction_uncertainty_from_mismatch():
    dev = _load_dev_pilot_by_id()
    q2_ev = [e["text"] for e in dev["Q-002"]["evidence"]]

    # Empty evidence -> MISSING_EVIDENCE
    res_empty = verify_entity_parameter_binding(
        "M_empty",
        "The maximum supported size of a PDCP SDU is 9000 bytes.",
        [],
    )
    assert res_empty.status == BindingStatus.MISSING_EVIDENCE

    # Absent timer identifier (T319) -> MISSING_EVIDENCE, NOT MISMATCH
    res_missing_id = verify_entity_parameter_binding(
        "M_t319",
        "The UE shall start timer T319 with the timer value set to 100 ms.",
        q2_ev,
    )
    assert res_missing_id.status == BindingStatus.MISSING_EVIDENCE

    # Unresolved pronoun subject -> EXTRACTION_UNCERTAIN, NOT MISMATCH
    res_pronoun = verify_entity_parameter_binding(
        "U_pronoun",
        "It is set to 6 seconds.",
        q2_ev,
    )
    assert res_pronoun.status == BindingStatus.EXTRACTION_UNCERTAIN

    # Stripped equation gap in claim -> EXTRACTION_UNCERTAIN
    res_stripped = verify_entity_parameter_binding(
        "U_stripped",
        "A resource block is defined as  consecutive subcarriers.",
        [e["text"] for e in dev["Q-003"]["evidence"]],
    )
    assert res_stripped.status == BindingStatus.EXTRACTION_UNCERTAIN

    # Competing multi-entity + multi-quantity single clause -> low extraction confidence
    attr_ambig = extract_claim_attributes(
        "The UE sets timer T300 to 100 ms and T321 to 200 ms for the PCell."
    )
    assert attr_ambig.extraction_uncertain is True
