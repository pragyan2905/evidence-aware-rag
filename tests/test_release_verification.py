"""
Unit tests for Step 5 release-aware consistency verification (`research/verification/release_verification.py`).

Uses only `dev` split items (`Q-010`, etc.) from `natural_questions_pilot10.jsonl`
and synthetic development mutations. Preserves `version_check.py` as baseline
and never accesses `calibration` or `test` splits.
"""

import json
from pathlib import Path

import pytest

from research.verification.release_verification import verify_release_consistency
from research.verification.schemas import BindingStatus, ReleaseRelationType
from research.verification.version_check import check_version_consistency

DEV_PATH = Path(__file__).resolve().parents[1] / "research" / "data" / "questions" / "natural_questions_pilot10.jsonl"


def _load_q10():
    with open(DEV_PATH, "r", encoding="utf-8") as f:
        for line in f:
            row = json.loads(line)
            if row["question_id"] == "Q-010":
                return row
    raise AssertionError("Q-010 not found in dev split")


def test_q010_correct_release_attribution_and_mixed_retrieval_not_conflict():
    q10 = _load_q10()
    evs = q10["evidence"]

    # C1 (Rel-17) and C2 (Rel-18) match their respective release even though both
    # Rel-17 and Rel-18 passages are present in evidence.
    for claim in q10["gold_claims"][:2]:
        res = verify_release_consistency(
            claim["claim_id"], claim["text"], evs, question_context=q10["question"]
        )
        assert res.status == BindingStatus.MATCHED
        assert res.relation_type == ReleaseRelationType.SUPPORTED_IN_REQUESTED_RELEASE
        assert res.multi_release_evidence is True
        assert claim["release_version"] in res.supporting_releases

    # Known frozen-verifier limitation on C3's updated wording ("not supported by the UE"
    # + "shall clear"): polarity heuristic flags a false SAME_RELEASE_CONFLICT in Rel-18
    # (recorded in research_log.md [LOG-24]; frozen verifier untouched).
    res_c3_canonical = verify_release_consistency(
        "Q-010_C3_baseline_phrasing",
        "In Rel-18 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception and RLF-Report for fast MCG recovery is not supported, the UE clears VarRLF-Report, if any.",
        evs,
        question_context=q10["question"],
    )
    assert res_c3_canonical.status == BindingStatus.MATCHED
    assert res_c3_canonical.relation_type == ReleaseRelationType.SUPPORTED_IN_REQUESTED_RELEASE
    assert "Rel-18" in res_c3_canonical.supporting_releases


def test_q010_c3_verified_wording_fixed_in_v2():
    """
    Verified Q-010_C3 wording previously triggered a false SAME_RELEASE_CONFLICT in v1
    (LOG-24) due to global bag-of-words verb pooling ('clear' vs 'set' across different
    targets). Fixed in v2 via local clause-fragment verb-to-identifier binding (LOG-32).
    """
    q10 = _load_q10()
    evs = q10["evidence"]
    c3 = q10["gold_claims"][2]
    assert c3["claim_id"] == "Q-010_C3"
    res = verify_release_consistency(
        c3["claim_id"], c3["text"], evs, question_context=q10["question"]
    )
    assert res.status == BindingStatus.MATCHED
    assert res.relation_type == ReleaseRelationType.SUPPORTED_IN_REQUESTED_RELEASE
    assert "Rel-18" in res.supporting_releases


def test_local_verb_binding_positive_negative_and_echo_separation():
    from research.verification.combined_verifier import verify_claims_combined
    from research.verification.evidence_mapping import map_claims_to_evidence
    from research.verification.release_verification import _local_verbs_for_identifier
    from research.verification.schemas import ExtractedClaim, FusionVerdictType

    # Positive: 'set' governs elapsedTimeT316, NOT T316 (intervening identifier + distance > 6)
    line_r18 = "3> set the elapsedTimeT316 in the VarRLF-Report to the value of the elapsed time of the timer T316;"
    assert "set" not in _local_verbs_for_identifier(line_r18, "t316")
    assert "set" in _local_verbs_for_identifier(line_r18, "elapsedtimet316")

    # Positive: 'clear' in another clause does NOT bind to 'T316'
    claim_c3 = "when T316 is running, the UE shall clear the information included in VarRLF-Report."
    assert _local_verbs_for_identifier(claim_c3, "t316") == set()
    assert "clear" in _local_verbs_for_identifier(claim_c3, "varrlf-report")

    # Negative: direct verb opposition on same identifier triggers action_verb_antonym_conflict
    ev_r17 = [{"evidence_id": "EV-17", "ts_number": "38.331", "clause_id": "5.4.3.3", "release_version": "Rel-17", "text": "2> stop timer T316;"}]
    res_ant = verify_release_consistency("neg_ant", "In Rel-17 TS 38.331 clause 5.4.3.3, the UE shall start timer T316.", ev_r17)
    assert res_ant.status == BindingStatus.MISMATCH
    assert res_ant.relation_type == ReleaseRelationType.SAME_RELEASE_CONFLICT
    assert "action_verb_antonym_conflict" in res_ant.flags

    # Separation: pure entity_mismatch sets subverifier_mismatch_echo and does NOT escalate
    # to direct_contradiction inside combined_verifier.py.
    class _Meta:
        chunk_id = "EV-17"
        ts_number = "38.331"
        release_version = "Rel-17"
        clause_id = "5.3.3.7"
        source_type = "corpus"

    class _Chunk:
        text = "The gNB shall configure timer T300 to 100 ms."
        metadata = _Meta()

    claim = ExtractedClaim(
        claim_id="C1",
        text="The UE shall configure timer T300 to 100 ms.",
        source_sentence="The UE shall configure timer T300 to 100 ms [EV-17].",
        inline_citations=["EV-17"],
    )
    chunks = [_Chunk()]
    mappings = map_claims_to_evidence([claim], chunks)
    res_echo = verify_release_consistency(
        "C1",
        claim.text,
        [{"evidence_id": "EV-17", "ts_number": "38.331", "clause_id": "5.3.3.7", "release_version": "Rel-17", "text": chunks[0].text}],
    )
    assert "subverifier_mismatch_echo" in res_echo.flags
    assert "action_verb_antonym_conflict" not in res_echo.flags

    comb = verify_claims_combined([claim], mappings, chunks, use_nli=False)
    assert len(comb) == 1
    assert comb[0].claim_accepted is False
    assert comb[0].verdict == FusionVerdictType.TECHNICAL_ATTRIBUTE_MISMATCH
    assert comb[0].fusion_rule_triggered == "R3_deterministic_attribute_mismatch"


def test_q010_incorrect_release_attribution_and_missing_qualifier():
    q10 = _load_q10()
    evs = q10["evidence"]

    # Wrong release: Rel-18 fast MCG recovery behavior attributed to Rel-17
    res_wrong = verify_release_consistency(
        "Q10_wrong_rel",
        "In Rel-17 TS 38.331 clause 5.4.3.3, when T316 is running and RLF-Report for fast MCG recovery is supported, the UE sets elapsedTimeT316 and pSCellId in VarRLF-Report.",
        evs,
    )
    assert res_wrong.status == BindingStatus.MISMATCH
    assert res_wrong.relation_type == ReleaseRelationType.SUPPORTED_IN_OTHER_RELEASE_ONLY
    assert res_wrong.supporting_releases == ["Rel-18"]
    assert "Rel-17" in res_wrong.conflicting_releases

    # Missing release qualifier on evolution-sensitive clause -> missing_release_qualifier
    res_unqual = verify_release_consistency(
        "Q10_unqual",
        "When T316 is running upon MobilityFromNRCommand reception, the UE shall clear VarRLF-Report unconditionally.",
        evs,
        question_context="Does the UE unconditionally clear VarRLF-Report when T316 is running?",
    )
    assert res_unqual.status == BindingStatus.MISMATCH
    assert res_unqual.relation_type == ReleaseRelationType.MISSING_RELEASE_QUALIFIER
    assert "legitimate_spec_evolution" in res_unqual.flags


def test_identical_requirements_and_grounded_cross_release_comparison():
    q10 = _load_q10()
    evs = q10["evidence"]

    # Identical requirement across Rel-17 and Rel-18: mixed-release retrieval is consistent
    res_ident = verify_release_consistency(
        "Q10_ident",
        "The UE shall stop timer T310 if running.",
        evs,
    )
    assert res_ident.status == BindingStatus.MATCHED
    assert res_ident.relation_type == ReleaseRelationType.CONSISTENT_ACROSS_RELEASES
    assert res_ident.supporting_releases == ["Rel-17", "Rel-18"]
    assert res_ident.multi_release_evidence is True

    # Explicit cross-release comparison grounded in both Rel-17 and Rel-18
    res_cross = verify_release_consistency(
        "Q10_cross",
        "In Rel-17, when T316 is running the UE shall clear VarRLF-Report; whereas in Rel-18, if the UE supports RLF-Report for fast MCG recovery, the UE shall set elapsedTimeT316 in VarRLF-Report.",
        evs,
    )
    assert res_cross.status == BindingStatus.MATCHED
    assert res_cross.relation_type == ReleaseRelationType.CROSS_RELEASE_COMPARISON_GROUNDED
    assert res_cross.supporting_releases == ["Rel-17", "Rel-18"]


def test_same_release_conflict_vs_spec_and_clause_mismatch():
    q10 = _load_q10()
    evs = q10["evidence"]

    # Actual conflict within Rel-17 (start T316 vs stop T316)
    res_conflict = verify_release_consistency(
        "Q10_same_conflict",
        "In Rel-17 TS 38.331 clause 5.4.3.3, when T316 is running, the UE shall start timer T316.",
        evs,
    )
    assert res_conflict.status == BindingStatus.MISMATCH
    assert res_conflict.relation_type == ReleaseRelationType.SAME_RELEASE_CONFLICT
    assert "action_verb_antonym_conflict" in res_conflict.flags
    assert "Rel-17" in res_conflict.conflicting_releases

    # Spec metadata mismatch (claim cites TS 38.213 while evidence is TS 38.331)
    res_spec = verify_release_consistency(
        "syn_spec_mismatch",
        "In Rel-17 TS 38.213 clause 9.2, the UE shall stop timer T310.",
        evs,
    )
    assert res_spec.status == BindingStatus.MISSING_EVIDENCE
    assert res_spec.relation_type == ReleaseRelationType.INSUFFICIENT_EVIDENCE_OR_METADATA


def test_missing_metadata_unsupported_absence_and_baseline_preserved():
    # Missing/Unknown release metadata cannot establish release attribution
    res_nometa = verify_release_consistency(
        "syn_nometa",
        "In Rel-17, the UE shall stop timer T310.",
        [{"evidence_id": "EV-X", "text": "1> stop timer T310, if running;", "release_version": "Unknown"}],
    )
    assert res_nometa.status == BindingStatus.MISSING_EVIDENCE
    assert res_nometa.relation_type == ReleaseRelationType.INSUFFICIENT_EVIDENCE_OR_METADATA

    # Silence in one retrieved passage does NOT prove global absence in a release
    res_abs = verify_release_consistency(
        "syn_absence",
        "Rel-17 does not include elapsedTimeT316.",
        [{"evidence_id": "EV-17", "ts_number": "38.331", "clause_id": "5.4.3.3", "release_version": "Rel-17", "text": "1> stop timer T310, if running;"}],
    )
    assert res_abs.status == BindingStatus.MISMATCH
    assert res_abs.relation_type == ReleaseRelationType.UNSUPPORTED_ABSENCE_CLAIM

    # Preserve baseline version_check.py behavior
    class _Meta:
        release_version = "Rel-17"
        source_type = "corpus"

    class _Chunk:
        metadata = _Meta()

    base = check_version_consistency("In Rel-18, the UE stops T310.", [_Chunk()])
    assert base["version_consistent"] is False
    assert "version_claim_mismatch" in base["flags"]
