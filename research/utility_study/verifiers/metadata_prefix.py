"""
Supplementary metadata-aware evidence formatter (frozen pre-test config).

Prepends ONLY authentic per-chunk metadata (`ts_number`, `release_version`,
`clause_id`, and verbatim corpus-verified clause heading when present) to each
evidence chunk. NEVER introduces gold labels, mutation types, annotation notes,
or parent `requested_release`, and NEVER invents missing clause headings.
"""

import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence

from research.utility_study.configs import MANIFESTS_DIR
from research.utility_study.schemas import ClaimVerificationOutput
from research.utility_study.verifiers.base import ClaimVerifier


class MetadataAwareVerifierWrapper(ClaimVerifier):
    """Wraps a neural verifier adapter to prepend verified per-chunk source headers."""

    def __init__(self, inner: ClaimVerifier, suffix: str = "+meta", headings: Optional[Dict[str, Dict[str, Any]]] = None):
        self.inner = inner
        self.name = f"{inner.name}{suffix}"
        self.headings = headings if headings is not None else load_verified_headings()

    def load(self) -> None:
        self.inner.load()

    def verify(
        self,
        claim_id: str,
        claim_text: str,
        evidence_text: str,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> ClaimVerificationOutput:
        meta = metadata or {}
        ev_chunks = meta.get("evidence_chunks") or []
        formatted = format_metadata_aware_evidence(ev_chunks, headings=self.headings) if ev_chunks else evidence_text
        out = self.inner.verify(claim_id, claim_text, formatted, meta)
        out.verifier_name = self.name
        out.native_metadata = dict(out.native_metadata or {}, metadata_aware_config="metadata_aware_v1_frozen")
        return out

    def unload(self) -> None:
        # Do not unload shared inner models prematurely
        return None


def load_verified_headings(path: Optional[Path] = None) -> Dict[str, Dict[str, Any]]:
    p = path or (MANIFESTS_DIR / "verified_clause_headings.json")
    if not p.exists():
        return {}
    return json.loads(p.read_text(encoding="utf-8"))


def format_metadata_aware_evidence(
    evidence_chunks: Sequence[Dict[str, Any]],
    headings: Optional[Dict[str, Dict[str, Any]]] = None,
) -> str:
    hmap = headings if headings is not None else load_verified_headings()
    formatted_parts: List[str] = []
    for e in evidence_chunks:
        text = str(e.get("text", "")).strip()
        ts = str(e.get("ts_number") or "").strip()
        rel = str(e.get("release_version") or "").strip()
        cl = str(e.get("clause_id") or "").strip()
        if not (ts or rel or cl):
            formatted_parts.append(text)
            continue
        key = f"{ts}|{rel}|{cl}"
        entry = hmap.get(key)
        if entry and entry.get("heading"):
            header = f"[Source: 3GPP TS {ts} {rel} | Clause {cl}: {entry['heading']}]"
        else:
            header = f"[Source: 3GPP TS {ts} {rel} | Clause {cl}]"
        formatted_parts.append(f"{header}\n{text}")
    return "\n\n".join(formatted_parts)
