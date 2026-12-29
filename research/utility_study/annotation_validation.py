"""Fail-closed validation gates & leak-free evaluation helpers (Part K3 / Audit updates)."""

import hashlib
from pathlib import Path
from typing import Any, Dict, List, Sequence, Tuple


def file_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build_leak_free_verifier_input(row: Dict[str, Any]) -> Dict[str, Any]:
    """
    Constructs a strictly leak-free verifier input dict containing ONLY claim text,
    verbatim evidence passages, and actual evidence metadata (NEVER gold attributes,
    expected labels, mutation_type, notes, or parent requested release).
    """
    return {
        "stress_id": row.get("stress_id") or row.get("case_id") or row.get("claim_id"),
        "claim_text": row["claim_text"],
        "evidence": [
            {
                "evidence_id": e.get("evidence_id"),
                "chunk_id": e.get("chunk_id"),
                "ts_number": e.get("ts_number"),
                "release_version": e.get("release_version"),
                "clause_id": e.get("clause_id"),
                "text": e.get("text", ""),
            }
            for e in row.get("evidence", [])
        ],
        "evidence_release": row.get("evidence_release"),
        "ts_number": row.get("ts_number"),
        "source_clause_id": row.get("source_clause_id"),
    }


def filter_meaningful_subset(rows: Sequence[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Excludes superficial template paraphrases (`is_superficial_paraphrase=True`) for robustness analysis."""
    return [r for r in rows if not r.get("is_superficial_paraphrase", False)]


def get_dual_evaluation_targets(row: Dict[str, Any]) -> Tuple[bool, bool]:
    """
    Returns `(strict_fidelity_is_supported, ordinary_logical_is_entailed)` so evaluators
    explicitly separate strict technical fidelity from ordinary logical entailment.
    """
    strict_lbl = row.get("strict_technical_fidelity_label") or row.get("expected_verification")
    log_lbl = row.get("ordinary_logical_entailment_label") or strict_lbl
    strict_sup = (strict_lbl == "entailed")
    log_sup = log_lbl in {"entailed", "entailed_normative_weakening", "entailed_narrower_case"}
    return strict_sup, log_sup


def validate_controlled_benchmark_gate(
    rows: Sequence[Dict[str, Any]],
    require_verified: bool = True,
    expected_split: str | None = None,
) -> Dict[str, Any]:
    """Fails closed on unverified annotations, duplicate IDs, missing labels, or split mismatches."""
    if not rows:
        raise ValueError("Controlled benchmark gate failed: empty dataset.")
    seen_ids = set()
    unverified = []
    bad_split = []
    missing_labels = []
    clusters = set()

    for r in rows:
        cid = r.get("stress_id") or r.get("case_id") or r.get("claim_id") or r.get("pair_id")
        if not cid:
            raise ValueError("Controlled benchmark gate failed: row missing ID.")
        if cid in seen_ids:
            raise ValueError(f"Controlled benchmark gate failed: duplicate ID {cid}.")
        seen_ids.add(cid)

        st = r.get("annotation_status")
        if require_verified and st != "verified":
            unverified.append(cid)
        if expected_split and r.get("split") != expected_split:
            bad_split.append((cid, r.get("split")))
        lbl = r.get("strict_technical_fidelity_label") or r.get("expected_verification") or r.get("supported_label")
        if not lbl:
            missing_labels.append(cid)
        sg = r.get("dependency_cluster") or r.get("source_group")
        if sg:
            clusters.add(sg)

    if unverified:
        raise ValueError(f"Controlled benchmark gate failed: {len(unverified)} unverified items (e.g. {unverified[:5]}).")
    if bad_split:
        raise ValueError(f"Controlled benchmark gate failed: split mismatch (expected {expected_split}): {bad_split[:5]}.")
    if missing_labels:
        raise ValueError(f"Controlled benchmark gate failed: missing labels on {missing_labels[:5]}.")

    return {
        "gate_passed": True,
        "n_rows": len(rows),
        "n_dependency_clusters": len(clusters),
        "require_verified": require_verified,
        "expected_split": expected_split,
    }
