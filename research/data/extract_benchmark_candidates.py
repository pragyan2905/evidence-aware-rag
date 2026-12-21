"""
Extracts verifiable candidate clauses and real Rel-17 vs. Rel-18 diffs from the
chunked 3GPP corpus to support human-verified benchmark construction.

Outputs:
  research/data/processed/candidate_clauses.jsonl

Usage:
    python3 -m research.data.extract_benchmark_candidates
"""

import difflib
import glob
import json
import os
import re
import sys
from typing import Any, Dict, List, Tuple

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BACKEND_DIR = os.path.join(REPO_ROOT, "existing_application")
sys.path.insert(0, REPO_ROOT)
sys.path.insert(0, BACKEND_DIR)

from research.verification.entity_check import extract_entities
from research.verification.numeric_check import extract_quantities
from utils.chunking import ClauseAwareChunker

_SPEC_FILE_RE = re.compile(r"ts_(\d+)_(\d+)_rel(\d+)\.txt$")


def load_all_chunks(data_dir: str) -> List[Dict[str, Any]]:
    chunker = ClauseAwareChunker(max_tokens=400, min_tokens=30)
    all_chunks: List[Dict[str, Any]] = []

    for path in sorted(glob.glob(os.path.join(data_dir, "ts_*_rel*.txt"))):
        match = _SPEC_FILE_RE.search(os.path.basename(path))
        if not match:
            continue
        ts_number = f"{match.group(1)}.{match.group(2)}"
        series = f"{match.group(1)}-series"
        release = f"Rel-{match.group(3)}"
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
        all_chunks.extend(chunker.chunk_document(text, ts_number, series, release))

    return all_chunks


def _strip_breadcrumb(text: str) -> str:
    if "\n---\n" in text:
        return text.split("\n---\n", 1)[1].strip()
    return text.strip()


def _is_clean_prose_clause(body: str) -> bool:
    """Filters out Table of Contents stubs and pure ASN.1 punctuation blocks."""
    if len(body) < 120:
        return False
    # TOC entries contain many tab-number endings or dot leaders
    if body.count("\t") > 5 and "." not in body:
        return False
    alpha_ratio = sum(ch.isalpha() or ch.isspace() for ch in body) / max(1, len(body))
    if alpha_ratio < 0.65:
        return False
    return True


def build_candidate_pool(all_chunks: List[Dict[str, Any]]) -> Dict[str, Any]:
    # Group chunks by (ts_number, release, clause_id)
    by_clause_rel: Dict[Tuple[str, str, str], List[Dict[str, Any]]] = {}
    for ch in all_chunks:
        m = ch["metadata"]
        by_clause_rel.setdefault((m.ts_number, m.release_version, m.clause_id), []).append(ch)

    # 1. Real Rel-17 vs. Rel-18 diffs on matching (ts_number, clause_id)
    clause_keys = sorted({(ts, cid) for (ts, _rel, cid) in by_clause_rel})
    version_diffs: List[Dict[str, Any]] = []
    for ts_num, cid in clause_keys:
        c17 = by_clause_rel.get((ts_num, "Rel-17", cid))
        c18 = by_clause_rel.get((ts_num, "Rel-18", cid))
        if not c17 or not c18:
            continue
        txt17 = "\n".join(_strip_breadcrumb(c["text"]) for c in c17)
        txt18 = "\n".join(_strip_breadcrumb(c["text"]) for c in c18)
        if not (_is_clean_prose_clause(txt17) and _is_clean_prose_clause(txt18)):
            continue
        norm17 = re.sub(r"\s+", " ", txt17).strip()
        norm18 = re.sub(r"\s+", " ", txt18).strip()
        if norm17 == norm18:
            continue
        sim = difflib.SequenceMatcher(None, norm17[:2000], norm18[:2000]).ratio()
        # Keep genuine moderate edits (avoid completely renumbered clauses where sim < 0.45)
        if 0.45 <= sim <= 0.98:
            version_diffs.append({
                "pool": "release_diff",
                "ts_number": ts_num,
                "clause_id": cid,
                "clause_title": c17[0]["metadata"].clause_title,
                "breadcrumb_rel17": c17[0]["metadata"].breadcrumb,
                "breadcrumb_rel18": c18[0]["metadata"].breadcrumb,
                "chunk_ids_rel17": [c["metadata"].chunk_id for c in c17],
                "chunk_ids_rel18": [c["metadata"].chunk_id for c in c18],
                "similarity": round(sim, 4),
                "text_rel17": txt17[:1800],
                "text_rel18": txt18[:1800],
            })

    # Prioritize richest diffs across specs
    version_diffs.sort(key=lambda d: (abs(d["similarity"] - 0.80), d["ts_number"], d["clause_id"]))

    # 2. Numeric/parameter-rich single-chunk clauses (Rel-17 & Rel-18)
    numeric_candidates: List[Dict[str, Any]] = []
    factual_candidates: List[Dict[str, Any]] = []

    for ch in all_chunks:
        m = ch["metadata"]
        body = _strip_breadcrumb(ch["text"])
        if not _is_clean_prose_clause(body):
            continue
        ents = extract_entities(body)
        quants = [q for q in extract_quantities(body) if q["canonical_dim"] != "unitless"]

        entry = {
            "pool": "numeric_parameter" if (quants and ents) else "factual_or_procedural",
            "ts_number": m.ts_number,
            "release": m.release_version,
            "clause_id": m.clause_id,
            "clause_title": m.clause_title,
            "breadcrumb": m.breadcrumb,
            "chunk_id": m.chunk_id,
            "entities": ents[:12],
            "quantities": [q["raw"] for q in quants[:12]],
            "text": body,
        }
        if len(quants) >= 2 and len(ents) >= 1:
            numeric_candidates.append(entry)
        elif len(ents) >= 2 and 180 <= len(body) <= 1600:
            factual_candidates.append(entry)

    # Cap evenly across specs (~10 per spec per pool) for a clean, manageable human annotation pool
    def _sample_by_spec(rows: List[Dict[str, Any]], per_spec: int = 8) -> List[Dict[str, Any]]:
        counts: Dict[str, int] = {}
        out: List[Dict[str, Any]] = []
        for r in rows:
            ts = r["ts_number"]
            if counts.get(ts, 0) < per_spec:
                out.append(r)
                counts[ts] = counts.get(ts, 0) + 1
        return out

    selected_diffs = _sample_by_spec(version_diffs, per_spec=6)
    selected_numeric = _sample_by_spec(numeric_candidates, per_spec=8)
    selected_factual = _sample_by_spec(factual_candidates, per_spec=8)

    combined = selected_diffs + selected_numeric + selected_factual
    return {
        "stats": {
            "total_chunks_scanned": len(all_chunks),
            "total_release_diffs_found": len(version_diffs),
            "total_numeric_candidates_found": len(numeric_candidates),
            "total_factual_candidates_found": len(factual_candidates),
            "exported_release_diffs": len(selected_diffs),
            "exported_numeric": len(selected_numeric),
            "exported_factual": len(selected_factual),
            "exported_total": len(combined),
        },
        "candidates": combined,
    }


def main() -> None:
    data_dir = os.path.join(BACKEND_DIR, "data")
    all_chunks = load_all_chunks(data_dir)
    pool = build_candidate_pool(all_chunks)

    out_path = os.path.join(REPO_ROOT, "research", "data", "processed", "candidate_clauses.jsonl")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        for row in pool["candidates"]:
            f.write(json.dumps(row) + "\n")

    print(json.dumps(pool["stats"], indent=2))
    print(f"Saved candidate pool to {os.path.relpath(out_path, REPO_ROOT)}")


if __name__ == "__main__":
    main()
