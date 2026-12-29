"""Fail-closed validation gates for controlled benchmark & utility-study runners (Part K3)."""

import hashlib
from pathlib import Path
from typing import Any, Dict, List, Sequence


def file_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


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
    groups = set()

    for r in rows:
        cid = r.get("case_id") or r.get("claim_id") or r.get("pair_id")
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
        lbl = r.get("expected_verification") or r.get("supported_label")
        if not lbl:
            missing_labels.append(cid)
        sg = r.get("source_group")
        if sg:
            groups.add(sg)

    if unverified:
        raise ValueError(f"Controlled benchmark gate failed: {len(unverified)} unverified items (e.g. {unverified[:5]}).")
    if bad_split:
        raise ValueError(f"Controlled benchmark gate failed: split mismatch (expected {expected_split}): {bad_split[:5]}.")
    if missing_labels:
        raise ValueError(f"Controlled benchmark gate failed: missing labels on {missing_labels[:5]}.")

    return {
        "gate_passed": True,
        "n_rows": len(rows),
        "n_source_groups": len(groups),
        "require_verified": require_verified,
        "expected_split": expected_split,
    }
