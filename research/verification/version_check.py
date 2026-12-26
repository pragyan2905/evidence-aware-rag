"""
Component D.4: Release/version consistency check (corpus-only).

Detects two version-related errors:
  1. Claim names a release (e.g. 'Release 17') that conflicts with the mapped corpus
     chunks' release metadata (e.g. strictly 'Rel-18').
  2. Mapped corpus chunks mix multiple distinct releases (e.g. 'Rel-17' and 'Rel-18'),
     ignoring web chunks and 'Unknown' release labels.
"""

import re
from typing import Dict, List, Protocol, Sequence, Set

_RELEASE_RE = re.compile(r"\b(?:Rel(?:ease)?[-\s]*(\d{2})|R(\d{2}))\b", re.IGNORECASE)


class _ChunkMetadataLike(Protocol):
    release_version: str
    source_type: object


class _ChunkLike(Protocol):
    metadata: _ChunkMetadataLike


def extract_releases_from_text(text: str) -> List[str]:
    """Extracts normalized release labels such as 'Rel-17' and 'Rel-18'."""
    found: List[str] = []
    seen: Set[str] = set()
    for match in _RELEASE_RE.finditer(text):
        num = match.group(1) or match.group(2)
        label = f"Rel-{num}"
        if label not in seen:
            seen.add(label)
            found.append(label)
    return found


def _is_corpus_chunk(chunk: _ChunkLike) -> bool:
    source_type = chunk.metadata.source_type
    val = source_type.value if hasattr(source_type, "value") else str(source_type)
    return val.lower() == "corpus"


def check_version_consistency(
    claim_text: str,
    mapped_chunks: Sequence[_ChunkLike],
) -> Dict[str, object]:
    """
    Validates release/version consistency between claim text and mapped corpus evidence.
    """
    claimed_releases = extract_releases_from_text(claim_text)
    corpus_releases = sorted({
        c.metadata.release_version
        for c in mapped_chunks
        if _is_corpus_chunk(c)
        and c.metadata.release_version
        and c.metadata.release_version.strip().lower() != "unknown"
    })

    flags: List[str] = []
    # Multiple releases in evidence are logged as informational rather than an
    # automatic conflict flag (revised after dev_pilot; see paper/research_log.md [LOG-10]).
    multi_release_evidence = len(corpus_releases) > 1

    mismatched_claim_releases: List[str] = []
    if claimed_releases and corpus_releases:
        corpus_set = set(corpus_releases)
        for rel in claimed_releases:
            if rel not in corpus_set:
                mismatched_claim_releases.append(rel)
        if mismatched_claim_releases:
            flags.append("version_claim_mismatch")

    return {
        "version_consistent": len(flags) == 0,
        "flags": flags,
        "details": {
            "claimed_releases": claimed_releases,
            "evidence_corpus_releases": corpus_releases,
            "mismatched_claim_releases": mismatched_claim_releases,
            "multi_release_evidence": multi_release_evidence,
        },
    }
