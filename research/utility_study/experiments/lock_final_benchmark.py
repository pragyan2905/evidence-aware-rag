"""
Lock approved controlled benchmark annotations (187 cases, 89 pairs, 6 semantic abstention labels).

Strictly:
  - Verifies exact pre-lock SHA-256 hashes against utility_final_annotation_review.zip.
  - Archives pre-lock draft files without overwriting them.
  - Applies ONLY the approved 49 case and 29 pair `requested_release=null` corrections.
  - Preserves claim text, evidence, actual claim/evidence release, strict/ordinary labels, and splits.
  - Records truthful single-human-reviewer + AI-assisted evidence audit provenance.
  - Extracts authentic verbatim clause headings from local 3GPP corpus files (never invents headings).
"""

import hashlib
import json
import re
import shutil
from collections import Counter
from pathlib import Path
from typing import Dict, Optional, Tuple

from research.utility_study.configs import DATA_DIR, MANIFESTS_DIR, REPO_ROOT

REVIEW_DIR = Path("/tmp/final_review")
ARCHIVE_DIR = DATA_DIR / "archives"
EXPECTED_CASE_SHA = "2f45669f90032fa206a2bdbfc6b9abaddfbb7ecd138de8602c8cd62465baa8db"
EXPECTED_PAIR_SHA = "0a7c79fc647ea5a42eb4cc2dff34bd1f0e2e6287c75ad331109783ed921474db"
PROVENANCE = "single_human_reviewer_approval_with_ai_assisted_evidence_audit"
VERIFIED_BY = "pragyan"


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def extract_verified_headings(rows) -> Dict[str, Dict[str, str]]:
    """Extracts authentic verbatim clause headings from existing_application/data/ts_38_*.txt."""
    corpus: Dict[Tuple[str, str], Path] = {}
    for p in (REPO_ROOT / "existing_application" / "data").glob("ts_38_*.txt"):
        m = re.match(r"ts_(38_\d+)_(rel\d+)\.txt", p.name)
        if m:
            corpus[(m.group(1).replace("_", "."), "Rel-" + m.group(2)[3:])] = p

    combos = sorted({
        (str(e["ts_number"]), str(e["release_version"]), str(e["clause_id"]))
        for r in rows
        for e in r.get("evidence", [])
        if e.get("ts_number") and e.get("release_version") and e.get("clause_id")
    })
    out: Dict[str, Dict[str, str]] = {}
    for ts, rel, cl in combos:
        key = f"{ts}|{rel}|{cl}"
        p = corpus.get((ts, rel))
        if not p:
            continue
        lines = p.read_text(encoding="utf-8", errors="ignore").splitlines()
        # Match actual body heading line (clause_id + tab + title, NOT TOC line with trailing tab+page)
        pat_body = re.compile(r"^" + re.escape(cl) + r"\t([^\t]+)$")
        heading: Optional[str] = None
        line_no: Optional[int] = None
        for idx, ln in enumerate(lines, start=1):
            m = pat_body.match(ln.strip())
            if m:
                heading = m.group(1).strip()
                line_no = idx
                break
        if heading:
            out[key] = {
                "ts_number": ts,
                "release_version": rel,
                "clause_id": cl,
                "heading": heading,
                "source_file": str(p.relative_to(REPO_ROOT)),
                "line_number": line_no,
            }
    return out


def main() -> None:
    src_cases = DATA_DIR / "controlled_stress_canonical_draft.jsonl"
    src_pairs = DATA_DIR / "contrastive_pair_mapping_draft.json"

    actual_case_sha = sha256(src_cases)
    actual_pair_sha = sha256(src_pairs)
    assert actual_case_sha == EXPECTED_CASE_SHA, f"Case SHA mismatch: {actual_case_sha}"
    assert actual_pair_sha == EXPECTED_PAIR_SHA, f"Pair SHA mismatch: {actual_pair_sha}"

    # Archive pre-lock drafts
    ARCHIVE_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src_cases, ARCHIVE_DIR / "controlled_stress_canonical_pre_lock_archive.jsonl")
    shutil.copy2(src_pairs, ARCHIVE_DIR / "contrastive_pair_mapping_pre_lock_archive.json")

    props = json.loads((REVIEW_DIR / "requested_release_metadata_proposals.json").read_text(encoding="utf-8"))
    assert props["original_case_file_sha256"] == EXPECTED_CASE_SHA
    assert props["original_pair_file_sha256"] == EXPECTED_PAIR_SHA
    case_changes = {c["stress_id"]: c for c in props["case_changes"]}
    pair_changes = {p["pair_id"]: p for p in props["pair_changes"]}
    assert len(case_changes) == 49
    assert len(pair_changes) == 29

    orig_rows = [json.loads(l) for l in src_cases.read_text(encoding="utf-8").splitlines() if l.strip()]
    orig_pairs = json.loads(src_pairs.read_text(encoding="utf-8"))
    assert len(orig_rows) == 187
    assert len(orig_pairs) == 89

    # Apply approved metadata corrections + lock cases
    locked_rows = []
    n_case_meta = 0
    for r in orig_rows:
        nr = dict(r)
        sid = nr["stress_id"]
        if sid in case_changes:
            ch = case_changes[sid]
            assert nr.get(ch["field"]) == ch["old"], f"Unexpected old value on {sid}: {nr.get(ch['field'])}"
            nr[ch["field"]] = ch["proposed"]  # None -> JSON null
            n_case_meta += 1
        nr["annotation_status"] = "verified"
        nr["verified_by"] = VERIFIED_BY
        nr["annotation_provenance"] = PROVENANCE
        # Confirm ZERO drift in protected fields
        assert nr["claim_text"] == r["claim_text"]
        assert nr["evidence"] == r["evidence"]
        assert nr["split"] == r["split"]
        assert nr["strict_technical_fidelity_label"] == r["strict_technical_fidelity_label"]
        assert nr["ordinary_logical_entailment_label"] == r["ordinary_logical_entailment_label"]
        assert nr["claim_release"] == r["claim_release"]
        assert nr["evidence_release"] == r["evidence_release"]
        locked_rows.append(nr)
    assert n_case_meta == 49

    # Apply approved metadata corrections + lock pairs
    locked_pairs = []
    n_pair_meta = 0
    for p in orig_pairs:
        np_ = dict(p)
        pid = np_["pair_id"]
        if pid in pair_changes:
            ch = pair_changes[pid]
            assert np_.get(ch["field"]) == ch["old"], f"Unexpected old value on {pid}: {np_.get(ch['field'])}"
            np_[ch["field"]] = ch["proposed"]
            n_pair_meta += 1
        np_["annotation_status"] = "verified"
        np_["verified_by"] = VERIFIED_BY
        np_["annotation_provenance"] = PROVENANCE
        assert np_["supported_claim"] == p["supported_claim"]
        assert np_["mutated_claim"] == p["mutated_claim"]
        assert np_["supported_label"] == p["supported_label"]
        assert np_["mutated_label"] == p["mutated_label"]
        assert np_["split"] == p["split"]
        locked_pairs.append(np_)
    assert n_pair_meta == 29

    # Lock 6 semantic abstention classifications
    sem_props = json.loads((REVIEW_DIR / "semantic_abstention_proposals.json").read_text(encoding="utf-8"))
    assert len(sem_props) == 6
    locked_sem = []
    for sp in sem_props:
        locked_sem.append({
            "question_id": sp["question_id"],
            "semantic_abstention_class": sp["proposed_class"],
            "annotation_status": "verified",
            "verified_by": VERIFIED_BY,
            "annotation_provenance": PROVENANCE,
            "notes": sp["notes"],
        })

    out_cases = DATA_DIR / "controlled_stress_canonical_verified.jsonl"
    out_pairs = DATA_DIR / "contrastive_pair_mapping_verified.json"
    out_sem = DATA_DIR / "semantic_abstention_verified.json"
    out_headings = MANIFESTS_DIR / "verified_clause_headings.json"

    out_cases.write_text("\n".join(json.dumps(r) for r in locked_rows) + "\n", encoding="utf-8")
    out_pairs.write_text(json.dumps(locked_pairs, indent=2) + "\n", encoding="utf-8")
    out_sem.write_text(json.dumps(locked_sem, indent=2) + "\n", encoding="utf-8")

    # Extract authentic verbatim clause headings for metadata-aware baseline
    headings = extract_verified_headings(locked_rows)
    out_headings.write_text(json.dumps(headings, indent=2) + "\n", encoding="utf-8")

    # Verify all test-split (ts, rel, clause) headings resolved
    test_combos = {
        f"{e['ts_number']}|{e['release_version']}|{e['clause_id']}"
        for r in locked_rows if r["split"] == "test"
        for e in r["evidence"]
    }
    missing_test_headings = sorted(c for c in test_combos if c not in headings)

    # Freeze metadata-aware neural baseline configuration BEFORE test inference
    meta_cfg = {
        "config_id": "metadata_aware_v1_frozen",
        "purpose": "Supplementary fair baseline giving DeBERTa-MNLI and MiniCheck-Flan-T5-Large authentic per-chunk TS, release, and verified clause-heading headers (no gold labels, mutation types, notes, or requested_release).",
        "header_template_with_heading": "[Source: 3GPP TS {ts_number} {release_version} | Clause {clause_id}: {heading}]",
        "header_template_without_heading": "[Source: 3GPP TS {ts_number} {release_version} | Clause {clause_id}]",
        "headings_manifest": str(out_headings.relative_to(REPO_ROOT)),
        "headings_manifest_sha256": sha256(out_headings),
        "n_verified_headings": len(headings),
        "test_split_missing_headings": missing_test_headings,
        "q010_heading_check": {
            "Rel-17": headings.get("38.331|Rel-17|5.4.3.3"),
            "Rel-18": headings.get("38.331|Rel-18|5.4.3.3"),
        },
        "models_applied": ["DeBERTa-MNLI", "MiniCheck-Flan-T5-Large"],
        "original_raw_evidence_comparison_preserved": True,
    }
    meta_cfg_path = MANIFESTS_DIR / "metadata_aware_config.json"
    meta_cfg_path.write_text(json.dumps(meta_cfg, indent=2) + "\n", encoding="utf-8")

    # Lock manifest with final SHA-256 hashes
    lock_manifest = {
        "status": "LOCKED_VERIFIED",
        "verified_by": VERIFIED_BY,
        "annotation_provenance": PROVENANCE,
        "pre_lock_archives": {
            "cases": str((ARCHIVE_DIR / "controlled_stress_canonical_pre_lock_archive.jsonl").relative_to(REPO_ROOT)),
            "cases_sha256": EXPECTED_CASE_SHA,
            "pairs": str((ARCHIVE_DIR / "contrastive_pair_mapping_pre_lock_archive.json").relative_to(REPO_ROOT)),
            "pairs_sha256": EXPECTED_PAIR_SHA,
        },
        "locked_files": {
            "cases": str(out_cases.relative_to(REPO_ROOT)),
            "cases_sha256": sha256(out_cases),
            "pairs": str(out_pairs.relative_to(REPO_ROOT)),
            "pairs_sha256": sha256(out_pairs),
            "semantic_abstention": str(out_sem.relative_to(REPO_ROOT)),
            "semantic_abstention_sha256": sha256(out_sem),
            "metadata_aware_config": str(meta_cfg_path.relative_to(REPO_ROOT)),
            "metadata_aware_config_sha256": sha256(meta_cfg_path),
        },
        "metadata_corrections_applied": {
            "case_requested_release_set_null": n_case_meta,
            "pair_requested_release_set_null": n_pair_meta,
        },
        "counts": {
            "total_cases": len(locked_rows),
            "total_pairs": len(locked_pairs),
            "semantic_abstention_cases": len(locked_sem),
            "by_split_cases": dict(Counter(r["split"] for r in locked_rows)),
            "by_split_pairs": dict(Counter(p["split"] for p in locked_pairs)),
            "test_clusters": len({r["dependency_cluster"] for r in locked_rows if r["split"] == "test"}),
            "strict_labels": dict(Counter(r["strict_technical_fidelity_label"] for r in locked_rows)),
            "logical_labels": dict(Counter(r["ordinary_logical_entailment_label"] for r in locked_rows)),
        },
        "evidence_variant_ablation_status": "DEFERRED_PENDING_HUMAN_REVIEW",
    }
    (MANIFESTS_DIR / "final_benchmark_lock_manifest.json").write_text(
        json.dumps(lock_manifest, indent=2) + "\n", encoding="utf-8"
    )
    print(f"LOCKED: cases={len(locked_rows)} pairs={len(locked_pairs)} sem={len(locked_sem)} headings={len(headings)} missing_test_headings={missing_test_headings}")
    print(f"  cases_sha256={lock_manifest['locked_files']['cases_sha256']}")
    print(f"  pairs_sha256={lock_manifest['locked_files']['pairs_sha256']}")


if __name__ == "__main__":
    main()
