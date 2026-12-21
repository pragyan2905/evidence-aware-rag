"""
Component D.1: Claim-level citation validity check.
"""

from typing import Dict, List

from research.verification.schemas import EvidenceMapping, MappingStatus


def check_citation(mapping: EvidenceMapping) -> Dict[str, object]:
    """
    Validates that a claim has at least one valid citation bound strictly to
    the supplied evidence chunks, with zero fabricated/unresolved IDs.
    """
    flags: List[str] = []
    valid = True

    if mapping.mapping_status == MappingStatus.UNASSIGNED:
        valid = False
        flags.append("citation_missing")
    elif mapping.mapping_status == MappingStatus.INVALID_CITATION:
        valid = False
        flags.append("citation_invalid")
    elif mapping.mapping_status == MappingStatus.PARTIAL:
        valid = False
        flags.append("citation_partial_invalid")

    return {
        "citation_valid": valid,
        "flags": flags,
        "details": {
            "mapping_status": mapping.mapping_status.value,
            "valid_chunk_ids": list(mapping.evidence_chunk_ids),
            "invalid_citation_ids": list(mapping.invalid_citation_ids),
        },
    }
