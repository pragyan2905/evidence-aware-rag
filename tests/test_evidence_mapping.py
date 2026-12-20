import os
import sys

ROOT = os.path.dirname(os.path.dirname(__file__))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "existing_application"))

from core.schemas import ChunkMetadata, RetrievedChunk, SourceType
from research.verification.claim_extraction import extract_claims
from research.verification.evidence_mapping import (
    get_mapped_chunks,
    map_claims_to_evidence,
    summarize_mappings,
)
from research.verification.schemas import MappingStatus

UUID_1 = "123e4567-e89b-12d3-a456-426614174001"
UUID_2 = "123e4567-e89b-12d3-a456-426614174002"
FAKE_UUID = "999e4567-e89b-12d3-a456-426614174999"


def _chunk(chunk_id: str, ts_number: str, release: str, text: str) -> RetrievedChunk:
    meta = ChunkMetadata(
        chunk_id=chunk_id,
        ts_number=ts_number,
        series="38-series",
        release_version=release,
        clause_id="5.3.3.7",
        clause_title="T300 expiry",
        breadcrumb="5.3 > 5.3.3.7",
        token_count=20,
        source_type=SourceType.CORPUS,
    )
    return RetrievedChunk(text=text, metadata=meta, score=1.0)


def test_maps_only_to_cited_chunk_not_entire_context():
    answer = f"Timer T300 is 100 ms [{UUID_1}] and timer T319 is 200 ms [{UUID_2}]."
    chunks = [
        _chunk(UUID_1, "38.331", "Rel-17", "T300 is 100 ms."),
        _chunk(UUID_2, "38.331", "Rel-18", "T319 is 200 ms."),
    ]
    extracted = extract_claims(answer)
    mappings = map_claims_to_evidence(extracted.claims, chunks)

    assert len(mappings) == 2
    assert mappings[0].mapping_status == MappingStatus.MAPPED
    assert mappings[0].evidence_chunk_ids == [UUID_1]
    assert mappings[0].releases == ["Rel-17"]

    assert mappings[1].mapping_status == MappingStatus.MAPPED
    assert mappings[1].evidence_chunk_ids == [UUID_2]
    assert mappings[1].releases == ["Rel-18"]

    resolved = get_mapped_chunks(mappings[1], chunks)
    assert [c.metadata.chunk_id for c in resolved] == [UUID_2]


def test_uncited_claim_is_marked_unassigned_even_when_context_exists():
    answer = "The UE stops timer T300 upon receiving RRCSetup."
    chunks = [_chunk(UUID_1, "38.331", "Rel-17", "Upon receiving RRCSetup, stop T300.")]

    extracted = extract_claims(answer)
    mappings = map_claims_to_evidence(extracted.claims, chunks)

    assert len(mappings) == 1
    assert mappings[0].mapping_status == MappingStatus.UNASSIGNED
    assert mappings[0].evidence_chunk_ids == []
    assert mappings[0].source_specs == []


def test_invalid_and_partial_citations_are_distinguished():
    answer = (
        f"The UE starts T300 [{FAKE_UUID}]. "
        f"The UE stops T319 [{UUID_1}] [{FAKE_UUID}]."
    )
    chunks = [_chunk(UUID_1, "38.331", "Rel-17", "Stop T319.")]

    extracted = extract_claims(answer)
    mappings = map_claims_to_evidence(extracted.claims, chunks)

    assert mappings[0].mapping_status == MappingStatus.INVALID_CITATION
    assert mappings[0].invalid_citation_ids == [FAKE_UUID]
    assert mappings[0].evidence_chunk_ids == []

    assert mappings[1].mapping_status == MappingStatus.PARTIAL
    assert mappings[1].evidence_chunk_ids == [UUID_1]
    assert mappings[1].invalid_citation_ids == [FAKE_UUID]


def test_summary_tracks_all_statuses_and_rates():
    answer = (
        f"T300 is 100 ms [{UUID_1}]. "
        "T301 is 200 ms. "
        f"T319 is 300 ms [{FAKE_UUID}]. "
        f"T310 is 400 ms [{UUID_1}] [{FAKE_UUID}]."
    )
    chunks = [_chunk(UUID_1, "38.331", "Rel-17", "T300 is 100 ms.")]

    extracted = extract_claims(answer)
    mappings = map_claims_to_evidence(extracted.claims, chunks)
    summary = summarize_mappings(mappings)

    assert summary["total_claims"] == 4
    assert summary["counts"] == {
        "mapped": 1,
        "partial": 1,
        "unassigned": 1,
        "invalid_citation": 1,
    }
    assert summary["mapped_rate"] == 0.25
    assert summary["unassigned_rate"] == 0.25
    assert summary["invalid_citation_claim_rate"] == 0.5
