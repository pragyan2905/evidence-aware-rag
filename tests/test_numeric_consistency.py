"""
Unit tests for Verifier Step 2: Numeric Value, Unit, Range, and Inequality Consistency.

Strictly uses development-split examples (`natural_questions_pilot10.jsonl`) and
controlled synthetic test cases (paraphrases vs near-miss mutations). Calibration and
test benchmark splits are never accessed or used.
"""

import json
import os

from research.verification.numeric_consistency import (
    extract_numeric_constraints,
    verify_numeric_consistency,
)
from research.verification.schemas import BindingStatus, NumericConstraintKind, NumericRole

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _load_dev_pilot_by_id():
    path = os.path.join(ROOT, "research", "data", "questions", "natural_questions_pilot10.jsonl")
    with open(path, encoding="utf-8") as f:
        return {row["question_id"]: row for row in (json.loads(line) for line in f if line.strip())}


def test_equivalent_unit_conversions_and_paraphrases_pass_without_false_positives():
    dev = _load_dev_pilot_by_id()

    # All positive dev numeric claims (Q-001..Q-005, Q-008) must match
    for qid in ("Q-001", "Q-002", "Q-003", "Q-004", "Q-005", "Q-008"):
        evs = [e["text"] for e in dev[qid]["evidence"]]
        for gc in dev[qid]["gold_claims"]:
            res = verify_numeric_consistency(gc["claim_id"], gc["text"], evs)
            assert res.status == BindingStatus.MATCHED, f"{gc['claim_id']}: {res.summary}"

    # 1000 ms == 1 second, 6000 ms == 6 seconds, 0.015 MHz == 15 kHz, 72000 bits == 9000 bytes
    assert verify_numeric_consistency(
        "U1", "Timer T300 expires after 1000 ms.", ["Timer T300 shall expire after 1 second."]
    ).status == BindingStatus.MATCHED

    assert verify_numeric_consistency(
        "U2",
        (
            "The UE shall start timer T321 with the timer value set to 6000 ms when reportType is reportCGI, "
            "the measObject concerns FR2, useAutonomousGaps is included, and the UE is a RedCap UE with 1 Rx branch."
        ),
        [e["text"] for e in dev["Q-002"]["evidence"]],
    ).status == BindingStatus.MATCHED

    assert verify_numeric_consistency(
        "U3",
        "A subcarrier spacing of 0.015 MHz shall be assumed for FR1.",
        [e["text"] for e in dev["Q-003"]["evidence"]],
    ).status == BindingStatus.MATCHED

    assert verify_numeric_consistency(
        "U4",
        "A PDCP SDU supports at most 72000 bits.",
        [e["text"] for e in dev["Q-001"]["evidence"]],
    ).status == BindingStatus.MATCHED

    # Lexical inequality paraphrases: "does not exceed 128 bits" == "at most 16 bytes"
    assert verify_numeric_consistency(
        "U5",
        "The control field size does not exceed 128 bits.",
        ["The control field size is at most 16 bytes."],
    ).status == BindingStatus.MATCHED

    # Bracketed equivalent range paraphrase
    assert verify_numeric_consistency(
        "U6",
        "State variables for AM data transfer with 12-bit SN lie in [0, 4095].",
        [e["text"] for e in dev["Q-004"]["evidence"]],
    ).status == BindingStatus.MATCHED


def test_incompatible_units_and_physical_dimensions_fail():
    dev = _load_dev_pilot_by_id()

    # time_ms vs freq_mhz
    res_dim = verify_numeric_consistency(
        "D1",
        "The subcarrier spacing for FR1 is 15 ms.",
        [e["text"] for e in dev["Q-003"]["evidence"]],
    )
    assert res_dim.status == BindingStatus.MISMATCH
    assert "dimension_mismatch" in res_dim.flags

    # bits vs bytes (same numeric value 9000, scaled differently -> value_mismatch)
    res_bits = verify_numeric_consistency(
        "D2",
        "The maximum supported size of a PDCP SDU is 9000 bits.",
        [e["text"] for e in dev["Q-001"]["evidence"]],
    )
    assert res_bits.status == BindingStatus.MISMATCH
    assert "value_mismatch" in res_bits.flags

    # dB vs dBm
    res_db = verify_numeric_consistency(
        "D3",
        "The EPRE ratio is 0 dBm.",
        [e["text"] for e in dev["Q-005"]["evidence"]],
    )
    assert res_db.status == BindingStatus.MISMATCH
    assert "dimension_mismatch" in res_db.flags

    # Dropped unit ("9000" unitless vs "9000 bytes") must be distinguished from physical dimension mismatch
    res_dropped_unit = verify_numeric_consistency(
        "D4",
        "The maximum supported size of a PDCP SDU is 9000.",
        [e["text"] for e in dev["Q-001"]["evidence"]],
    )
    assert res_dropped_unit.status == BindingStatus.MISMATCH
    assert "missing_unit" in res_dropped_unit.flags
    assert "dimension_mismatch" not in res_dropped_unit.flags


def test_ranges_and_inclusive_exclusive_boundaries():
    dev = _load_dev_pilot_by_id()

    # Closed [0, 4095] vs half-open [0, 4095)
    res_half_open = verify_numeric_consistency(
        "R1",
        "All state variables related to AM data transfer take values in [0, 4095) for 12-bit SN.",
        [e["text"] for e in dev["Q-004"]["evidence"]],
    )
    assert res_half_open.status == BindingStatus.MISMATCH
    assert "boundary_inclusivity_mismatch" in res_half_open.flags

    # Negative symmetric range (-8 dB to 8 dB) vs strict open
    ev_range = ["The power ratio shall remain between -8 dB and 8 dB."]
    assert verify_numeric_consistency(
        "R2_ok", "The power ratio is within [-8 dB, 8 dB].", ev_range
    ).status == BindingStatus.MATCHED

    res_strict_open = verify_numeric_consistency(
        "R2_open", "The power ratio is strictly between -8 dB and 8 dB.", ev_range
    )
    assert res_strict_open.status == BindingStatus.MISMATCH
    assert "boundary_inclusivity_mismatch" in res_strict_open.flags

    # Chained inequality syntax: 0 <= SN < 4096 vs 0 <= SN <= 4095
    ev_chain = ["The SN satisfies 0 <= SN <= 4095."]
    assert verify_numeric_consistency(
        "R3_inc", "The SN satisfies [0, 4095].", ev_chain
    ).status == BindingStatus.MATCHED
    res_chain_exc = verify_numeric_consistency(
        "R3_exc", "The SN satisfies 0 < SN <= 4095.", ev_chain
    )
    assert res_chain_exc.status == BindingStatus.MISMATCH
    assert "boundary_inclusivity_mismatch" in res_chain_exc.flags


def test_inequality_operators_and_max_min_exact_distinctions():
    dev = _load_dev_pilot_by_id()

    # > vs >= near-miss boundary on Q-008
    res_gt_vs_ge = verify_numeric_consistency(
        "I1",
        "Segmentation is triggered when the encoded RRC message PDU is at least 9000 bytes.",
        [e["text"] for e in dev["Q-008"]["evidence"]],
    )
    assert res_gt_vs_ge.status == BindingStatus.MISMATCH
    assert "boundary_inclusivity_mismatch" in res_gt_vs_ge.flags

    # < vs <= near-miss boundary
    ev_le = ["The payload size must be <= 128 bits."]
    res_lt = verify_numeric_consistency("I2", "The payload size must be less than 128 bits.", ev_le)
    assert res_lt.status == BindingStatus.MISMATCH
    assert "boundary_inclusivity_mismatch" in res_lt.flags

    # Maximum vs Exact (false equivalence caught even when number matches)
    res_max_exact = verify_numeric_consistency(
        "E1",
        "The maximum supported size of a PDCP SDU is overridden: a PDCP SDU has a fixed exact size of 9000 bytes.",
        [e["text"] for e in dev["Q-001"]["evidence"]],
    )
    assert res_max_exact.status == BindingStatus.MISMATCH
    assert "role_or_extremum_mismatch" in res_max_exact.flags

    # Maximum vs Minimum (opposite inequality directions)
    res_max_min = verify_numeric_consistency(
        "E2",
        "The minimum supported size of a PDCP SDU is 9000 bytes.",
        [e["text"] for e in dev["Q-001"]["evidence"]],
    )
    assert res_max_min.status == BindingStatus.MISMATCH
    assert "inequality_direction_mismatch" in res_max_min.flags

    # Exact evidence mutated into upper bound ("at most")
    res_exact_to_max = verify_numeric_consistency(
        "E3",
        "For FR1, the subcarrier spacing shall be at most 15 kHz.",
        [e["text"] for e in dev["Q-003"]["evidence"]],
    )
    assert res_exact_to_max.status == BindingStatus.MISMATCH
    assert "role_or_extremum_mismatch" in res_exact_to_max.flags

    # Near-miss off-by-one value (9001 bytes vs 9000 bytes)
    res_9001 = verify_numeric_consistency(
        "V1",
        "The maximum supported size of a PDCP SDU is 9001 bytes.",
        [e["text"] for e in dev["Q-001"]["evidence"]],
    )
    assert res_9001.status == BindingStatus.MISMATCH
    assert "value_mismatch" in res_9001.flags


def test_numeric_entity_parameter_condition_binding_and_uncertainty():
    dev = _load_dev_pilot_by_id()

    # Correct number (3 s), wrong nested branch (FR2 instead of FR1 on Q-002)
    res_branch_swap = verify_numeric_consistency(
        "B1",
        (
            "A RedCap UE with 1 Rx branch shall start timer T321 with the timer value set to 3 seconds "
            "for that measId when reportType is reportCGI, the measObject concerns NR FR2, and useAutonomousGaps is included."
        ),
        [e["text"] for e in dev["Q-002"]["evidence"]],
    )
    assert res_branch_swap.status == BindingStatus.MISMATCH
    assert "value_mismatch" in res_branch_swap.flags

    # Correct number (60 kHz), wrong frequency range (FR1 instead of FR2 on Q-003)
    res_fr_swap = verify_numeric_consistency(
        "B2",
        "For slot numbering in the tables, a subcarrier spacing of 60 kHz shall be assumed for FR1.",
        [e["text"] for e in dev["Q-003"]["evidence"]],
    )
    assert res_fr_swap.status == BindingStatus.MISMATCH
    assert "value_mismatch" in res_fr_swap.flags

    # Symbolic / unparseable mathematical expressions must report EXTRACTION_UNCERTAIN
    for idx, expr in enumerate([
        "A SN falls within TX_Next_Ack <= SN < TX_Next_Ack + AM_Window_Size.",
        "The bandwidth part count is CEIL(N / 2).",
        "The offset equals 6+Y bits.",
        "A resource block is defined as  consecutive subcarriers.",
        "The threshold is >= ",
    ]):
        c_list = extract_numeric_constraints(expr)
        assert len(c_list) == 1 and c_list[0].kind == NumericConstraintKind.UNCERTAIN
        res_u = verify_numeric_consistency(f"U_{idx}", expr, ["Reference passage text."])
        assert res_u.status == BindingStatus.EXTRACTION_UNCERTAIN
        assert "extraction_uncertain" in res_u.flags

    # Verify parsed role on lexical phrase "does not exceed"
    parsed_le = extract_numeric_constraints("The header size shall not exceed 16 bytes.")
    assert len(parsed_le) == 1
    assert parsed_le[0].kind == NumericConstraintKind.UPPER_BOUND
    assert parsed_le[0].role == NumericRole.MAXIMUM
    assert parsed_le[0].upper_inclusive is True
    assert parsed_le[0].upper == 128.0
