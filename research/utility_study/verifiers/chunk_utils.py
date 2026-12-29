"""
Shared helper to build leak-free per-chunk SimpleNamespace objects for V2/V3/E1 pipelines
while preserving individual chunk IDs, TS numbers, release versions, and clause IDs.
"""

from types import SimpleNamespace
from typing import Any, Dict, List, Tuple


def build_pipeline_chunks(
    claim_id: str,
    evidence_text: str,
    meta: Dict[str, Any],
) -> Tuple[List[SimpleNamespace], List[str]]:
    raw_chunks = meta.get("evidence_chunks")
    if raw_chunks and isinstance(raw_chunks, list):
        chunks: List[SimpleNamespace] = []
        ev_ids: List[str] = []
        for idx, e in enumerate(raw_chunks):
            cid = str(e.get("chunk_id") or e.get("evidence_id") or f"chunk_{claim_id}_{idx}")
            ev_ids.append(cid)
            chunks.append(
                SimpleNamespace(
                    text=str(e.get("text", "")),
                    metadata=SimpleNamespace(
                        chunk_id=cid,
                        ts_number=str(e.get("ts_number") or meta.get("ts_number") or ""),
                        release_version=str(e.get("release_version") or meta.get("release_version") or ""),
                        clause_id=str(e.get("clause_id") or meta.get("source_clause_id") or ""),
                        source_type=str(e.get("source_type") or "3gpp_spec"),
                    ),
                )
            )
        return chunks, ev_ids

    cid = str(meta.get("chunk_id", f"chunk_{claim_id}"))
    ch = SimpleNamespace(
        text=evidence_text,
        metadata=SimpleNamespace(
            chunk_id=cid,
            ts_number=str(meta.get("ts_number", "")),
            release_version=str(meta.get("release_version", "")),
            clause_id=str(meta.get("source_clause_id", "")),
            source_type=str(meta.get("source_type") or "3gpp_spec"),
        ),
    )
    return [ch], [cid]
