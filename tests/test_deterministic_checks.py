import os
import sys

ROOT = os.path.dirname(os.path.dirname(__file__))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "existing_application"))

from core.schemas import ChunkMetadata, RetrievedChunk, SourceType
from research.verification.citation_check import check_citation
from research.verification.deterministic_checks import run_deterministic_checks_for_claim
from research.verification.entity_check import check_entity_consistency
from research.verification.numeric_check import check_numeric_grounding
from research.verification.schemas import EvidenceMapping, MappingStatus
from research.verification.version_check import check_version_consistency


def _chunk(
    chunk_id: str,
    text: str,
    release: str = "Rel-17",
    source_type: SourceType = SourceType.CORPUS,
) -> RetrievedChunk:
    meta = ChunkMetadata(
        chunk_id=chunk_id,
        ts_number="38.331" if source_type == SourceType.CORPUS else "Web",
        series="38-series" if source_type == SourceType.CORPUS else "Web",
        release_version=release,
        clause_id="5.3.3.7",
        clause_title="T300 expiry",
        breadcrumb="5.3 > 5.3.3.7",
        token_count=20,
        source_type=source_type,
    )
    return RetrievedChunk(text=text, metadata=meta, score=1.0)


def test_citation_check_flags_all_non_mapped_statuses():
    for status, expected_flag in [
        (MappingStatus.UNASSIGNED, "citation_missing"),
        (MappingStatus.INVALID_CITATION, "citation_invalid"),
        (MappingStatus.PARTIAL, "citation_partial_invalid"),
    ]:
        mapping = EvidenceMapping(claim_id="C1", claim_text="x", mapping_status=status)
        res = check_citation(mapping)
        assert res["citation_valid"] is False
        assert expected_flag in res["flags"]

    ok_mapping = EvidenceMapping(
        claim_id="C1",
        claim_text="x",
        citation_ids=["c1"],
        evidence_chunk_ids=["c1"],
        mapping_status=MappingStatus.MAPPED,
    )
    assert check_citation(ok_mapping)["citation_valid"] is True


def test_numeric_check_unit_conversion_and_id_masking():
    # Equivalent units match: 0.1 s == 100 ms, 3.5 GHz == 3500 MHz; 5G/TS/clause/Rel/T300 ignored.
    res = check_numeric_grounding(
        "In 5G TS 38.331 clause 5.3.3.7 (Rel-17), timer T300 is 0.1 s at 3.5 GHz.",
        ["The timer is configured to 100 ms for operation at 3500 MHz."],
    )
    assert res["numeric_grounded"] is True
    assert res["flags"] == []


def test_numeric_check_blocks_substring_and_unit_traps():
    # '10' must NOT match inside '100', and '100 ms' must NOT match '100 s'.
    r_sub = check_numeric_grounding("The UE uses 10 layers.", ["The UE uses 100 layers."])
    assert r_sub["numeric_grounded"] is False
    assert "10" in r_sub["details"]["ungrounded_quantities"]

    r_unit = check_numeric_grounding("T300 is 100 s.", ["T300 is 100 ms."])
    assert r_unit["numeric_grounded"] is False
    assert "100 s" in r_unit["details"]["ungrounded_quantities"]


def test_entity_check_catches_swapped_parameter_values():
    evidence = ["Parameter T300 has a value of 100 ms and parameter T319 has a value of 200 ms."]
    # Both 'T300' and '200 ms' appear in evidence, but 200 ms belongs to T319, NOT T300!
    bad = check_entity_consistency("Parameter T300 has a value of 200 ms.", evidence)
    assert bad["entity_consistent"] is False
    assert "entity_value_mismatch" in bad["flags"]
    assert bad["details"]["misattributed_bindings"][0]["entity"] == "T300"

    good = check_entity_consistency("Parameter T300 has a value of 100 ms.", evidence)
    assert good["entity_consistent"] is True
    assert good["flags"] == []


def test_entity_check_catches_missing_timer_in_unrelated_evidence():
    # Exact neutral-vs-contradiction failure case discovered during Component C MPS smoke test:
    evidence = ["Timer T300 is started upon transmission of RRCSetupRequest."]
    res = check_entity_consistency("Timer T319 is configured to 400 ms in Release 17.", evidence)
    assert res["entity_consistent"] is False
    assert "entity_missing_in_evidence" in res["flags"]
    assert "T319" in res["details"]["missing_entities"]


def test_version_check_detects_claim_mismatch_and_corpus_conflict():
    c17 = _chunk("c1", "Feature X in Rel-17.", release="Rel-17")
    c18 = _chunk("c2", "Feature X in Rel-18.", release="Rel-18")
    web = _chunk("w1", "Web text.", release="Unknown", source_type=SourceType.WEB)

    # Claim says Release 17, mapped corpus evidence is strictly Rel-18
    mismatch = check_version_consistency("Feature X was introduced in Release 17.", [c18])
    assert mismatch["version_consistent"] is False
    assert "version_claim_mismatch" in mismatch["flags"]

    # Mapped corpus evidence mixes Rel-17 and Rel-18 without conflicting release claim:
    # informational multi_release_evidence=True (disagreement is left to NLI).
    multi = check_version_consistency("Feature X is supported.", [c17, c18])
    assert multi["version_consistent"] is True
    assert multi["details"]["multi_release_evidence"] is True

    # Mixing Rel-17 corpus with Unknown web chunk does NOT raise conflict
    ok_web = check_version_consistency("Feature X is supported in Rel-17.", [c17, web])
    assert ok_web["version_consistent"] is True
    assert ok_web["details"]["multi_release_evidence"] is False


def test_combined_runner_captures_multiple_failures_together():
    c18 = _chunk("c1", "T300 is 100 ms and T319 is 200 ms.", release="Rel-18")
    mapping = EvidenceMapping(
        claim_id="C1",
        claim_text="In Release 17, T300 is 200 ms.",
        citation_ids=["c1"],
        evidence_chunk_ids=["c1"],
        source_specs=["38.331"],
        releases=["Rel-18"],
        mapping_status=MappingStatus.MAPPED,
    )
    res = run_deterministic_checks_for_claim(mapping, [c18])

    assert res.citation_valid is True
    assert res.numeric_grounded is True  # '200 ms' exists in the chunk...
    assert res.entity_consistent is False  # ...but belongs to T319, NOT T300!
    assert res.version_consistent is False  # ...and Release 17 != Rel-18!
    assert "entity_value_mismatch" in res.flags
    assert "version_claim_mismatch" in res.flags
