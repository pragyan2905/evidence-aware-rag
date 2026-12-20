"""
Component B: Claim-to-Evidence Mapping.

Associates each extracted claim strictly with the specific evidence chunks
cited by that claim (never with the entire retrieved context by default).

Status taxonomy:
  - mapped:           >= 1 citation, all resolve to supplied evidence chunks.
  - partial:          >= 1 valid citation AND >= 1 invalid citation.
  - invalid_citation: >= 1 citation, none resolve to supplied evidence chunks.
  - unassigned:       no citations attached to the claim.
"""

from typing import Dict, List, Protocol, Sequence

from research.verification.schemas import (
    EvidenceMapping,
    ExtractedClaim,
    MappingStatus,
)


class _ChunkMetadataLike(Protocol):
    chunk_id: str
    ts_number: str
    release_version: str


class _ChunkLike(Protocol):
    metadata: _ChunkMetadataLike
    text: str


def _dedupe_preserve_order(items: Sequence[str]) -> List[str]:
    seen = set()
    out: List[str] = []
    for item in items:
        if item not in seen:
            seen.add(item)
            out.append(item)
    return out


def map_claim_to_evidence(
    claim: ExtractedClaim,
    evidence_by_id: Dict[str, _ChunkLike],
) -> EvidenceMapping:
    """Maps one extracted claim against an index of supplied evidence chunks."""
    citation_ids = _dedupe_preserve_order(claim.inline_citations)

    if not citation_ids:
        return EvidenceMapping(
            claim_id=claim.claim_id,
            claim_text=claim.text,
            citation_ids=[],
            evidence_chunk_ids=[],
            source_specs=[],
            releases=[],
            mapping_status=MappingStatus.UNASSIGNED,
            invalid_citation_ids=[],
        )

    valid_ids: List[str] = []
    invalid_ids: List[str] = []
    source_specs: List[str] = []
    releases: List[str] = []

    for cid in citation_ids:
        chunk = evidence_by_id.get(cid)
        if chunk is None:
            invalid_ids.append(cid)
            continue
        valid_ids.append(cid)
        ts_num = chunk.metadata.ts_number
        rel = chunk.metadata.release_version
        if ts_num and ts_num not in source_specs:
            source_specs.append(ts_num)
        if rel and rel not in releases:
            releases.append(rel)

    if valid_ids and not invalid_ids:
        status = MappingStatus.MAPPED
    elif valid_ids and invalid_ids:
        status = MappingStatus.PARTIAL
    else:
        status = MappingStatus.INVALID_CITATION

    return EvidenceMapping(
        claim_id=claim.claim_id,
        claim_text=claim.text,
        citation_ids=citation_ids,
        evidence_chunk_ids=valid_ids,
        source_specs=sorted(source_specs),
        releases=sorted(releases),
        mapping_status=status,
        invalid_citation_ids=invalid_ids,
    )


def map_claims_to_evidence(
    claims: Sequence[ExtractedClaim],
    evidence_chunks: Sequence[_ChunkLike],
) -> List[EvidenceMapping]:
    """Maps all extracted claims strictly to their cited chunks in evidence_chunks."""
    evidence_by_id = {chunk.metadata.chunk_id: chunk for chunk in evidence_chunks}
    return [map_claim_to_evidence(claim, evidence_by_id) for claim in claims]


def get_mapped_chunks(
    mapping: EvidenceMapping,
    evidence_chunks: Sequence[_ChunkLike],
) -> List[_ChunkLike]:
    """Returns the resolved chunk objects for a claim in citation order."""
    evidence_by_id = {chunk.metadata.chunk_id: chunk for chunk in evidence_chunks}
    return [evidence_by_id[cid] for cid in mapping.evidence_chunk_ids if cid in evidence_by_id]


def summarize_mappings(mappings: Sequence[EvidenceMapping]) -> Dict[str, object]:
    """Computes compact claim-mapping counts and rates for experiment tables."""
    total = len(mappings)
    counts = {status.value: 0 for status in MappingStatus}
    for m in mappings:
        counts[m.mapping_status.value] += 1

    return {
        "total_claims": total,
        "counts": counts,
        "mapped_rate": round(counts[MappingStatus.MAPPED.value] / total, 4) if total else 0.0,
        "unassigned_rate": round(counts[MappingStatus.UNASSIGNED.value] / total, 4) if total else 0.0,
        "invalid_citation_claim_rate": (
            round(
                (counts[MappingStatus.INVALID_CITATION.value] + counts[MappingStatus.PARTIAL.value]) / total,
                4,
            )
            if total
            else 0.0
        ),
    }
