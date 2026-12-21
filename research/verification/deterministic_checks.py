"""
Combined runner for Component D (Deterministic Technical Checks).

Executes all four explainable checks strictly against each claim's mapped evidence:
  1. citation_check.py   -> citation validity
  2. numeric_check.py    -> unit-aware numeric grounding
  3. entity_check.py     -> 3GPP entity presence & parameter-to-value attribution
  4. version_check.py    -> corpus-only release/version consistency
"""

from typing import List, Protocol, Sequence

from research.verification.citation_check import check_citation
from research.verification.entity_check import check_entity_consistency
from research.verification.evidence_mapping import get_mapped_chunks
from research.verification.numeric_check import check_numeric_grounding
from research.verification.schemas import DeterministicCheckResult, EvidenceMapping
from research.verification.version_check import check_version_consistency


class _ChunkMetadataLike(Protocol):
    chunk_id: str
    release_version: str
    source_type: object


class _ChunkLike(Protocol):
    metadata: _ChunkMetadataLike
    text: str


def run_deterministic_checks_for_claim(
    mapping: EvidenceMapping,
    evidence_chunks: Sequence[_ChunkLike],
) -> DeterministicCheckResult:
    """Runs all four deterministic checks for a single mapped claim."""
    mapped_chunks = get_mapped_chunks(mapping, evidence_chunks)
    evidence_texts = [c.text for c in mapped_chunks]

    cit_res = check_citation(mapping)
    num_res = check_numeric_grounding(mapping.claim_text, evidence_texts)
    ent_res = check_entity_consistency(mapping.claim_text, evidence_texts)
    ver_res = check_version_consistency(mapping.claim_text, mapped_chunks)

    flags: List[str] = (
        list(cit_res["flags"])
        + list(num_res["flags"])
        + list(ent_res["flags"])
        + list(ver_res["flags"])
    )

    return DeterministicCheckResult(
        claim_id=mapping.claim_id,
        citation_valid=bool(cit_res["citation_valid"]),
        numeric_grounded=bool(num_res["numeric_grounded"]),
        entity_consistent=bool(ent_res["entity_consistent"]),
        version_consistent=bool(ver_res["version_consistent"]),
        flags=flags,
        details={
            "citation": cit_res["details"],
            "numeric": num_res["details"],
            "entity": ent_res["details"],
            "version": ver_res["details"],
        },
    )


def run_deterministic_checks(
    mappings: Sequence[EvidenceMapping],
    evidence_chunks: Sequence[_ChunkLike],
) -> List[DeterministicCheckResult]:
    """Runs all four deterministic checks across a sequence of mapped claims."""
    return [run_deterministic_checks_for_claim(m, evidence_chunks) for m in mappings]
