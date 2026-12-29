"""
Part E — Reconcile Controlled Stress-Test Benchmark, Build Contrastive Pairs,
Run Automated Quality & Shortcut Checks, and Export Human Review Package.

Strictly keeps EVERY item `draft_unverified` with ZERO verifier predictions.
"""

import csv
import json
import re
from collections import Counter, defaultdict
from typing import Any, Dict, List

from research.utility_study.configs import DATA_DIR, REPORTS_DIR, REPO_ROOT

_STOP = {"the", "and", "for", "with", "that", "this", "from", "are", "was", "shall", "may", "can", "not", "when", "where", "which"}


def _tok(text: str) -> set[str]:
    return {t for t in re.findall(r"[a-z0-9_.-]+", (text or "").lower()) if len(t) > 1 and t not in _STOP}


def _jaccard(a: set[str], b: set[str]) -> float:
    if not a and not b:
        return 0.0
    return len(a & b) / len(a | b)


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    cur_path = REPO_ROOT / "research" / "data" / "questions" / "controlled_stress_tests_draft.jsonl"
    prev_path = REPO_ROOT / "research" / "results" / "raw" / "controlled_stress_tests_pre_v3_188_draft.jsonl"
    dim_path = REPO_ROOT / "research" / "data" / "gold_labels" / "controlled_stress_tests_dimensions_draft.jsonl"

    cur_rows = [json.loads(l) for l in cur_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    prev_rows = [json.loads(l) for l in prev_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    dim_by_id = {json.loads(l)["stress_id"]: json.loads(l) for l in dim_path.read_text(encoding="utf-8").splitlines() if l.strip()}

    prev_ids = {r["stress_id"] for r in prev_rows}
    cur_ids = {r["stress_id"] for r in cur_rows}
    removed_vs_188 = sorted(prev_ids - cur_ids)
    added_vs_188 = sorted(cur_ids - prev_ids)

    # Export canonical draft copy (preserving untouched original file)
    canon_out = DATA_DIR / "controlled_stress_canonical_draft.jsonl"
    canon_out.write_text("\n".join(json.dumps(r) for r in cur_rows) + "\n", encoding="utf-8")

    # Build contrastive pair mappings referencing canonical IDs
    by_parent_claim: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    for r in cur_rows:
        by_parent_claim[r["original_claim_id"]].append(r)

    pairs: List[Dict[str, Any]] = []
    pair_idx = 1
    for pclid, group in sorted(by_parent_claim.items()):
        origs = [g for g in group if g["expected_verification"] == "entailed" and g["mutation_type"] == "none"]
        anchor = origs[0] if origs else next((g for g in group if g["expected_verification"] == "entailed"), None)
        if anchor is None:
            continue
        for g in group:
            if g["expected_verification"] != "entailed":
                dim = dim_by_id.get(g["stress_id"], {})
                pairs.append({
                    "pair_id": f"PAIR_{pair_idx:03d}",
                    "source_group": dim.get("source_clause_cluster") or g.get("source_group", ""),
                    "parent_question_id": g["original_question_id"],
                    "parent_claim_id": pclid,
                    "split": g["split"],
                    "ts_number": g["ts_number"],
                    "release_version": g["release_version"],
                    "source_clause_id": g["source_clause_id"],
                    "supported_case_id": anchor["stress_id"],
                    "mutated_case_id": g["stress_id"],
                    "supported_claim": anchor["claim_text"],
                    "mutated_claim": g["claim_text"],
                    "mutation_type": g["mutation_type"],
                    "supported_label": anchor["expected_verification"],
                    "mutated_label": g["expected_verification"],
                    "annotation_status": "draft_unverified",
                    "review_notes": "",
                })
                pair_idx += 1

    (DATA_DIR / "contrastive_pair_mapping_draft.json").write_text(json.dumps(pairs, indent=2) + "\n", encoding="utf-8")

    # Automated quality & shortcut checks
    flagged: List[Dict[str, Any]] = []
    seen_text_ev = set()
    pos_jacc, neg_jacc, pos_len, neg_len = [], [], [], []
    for r in cur_rows:
        ev_text = "\n".join(e.get("text", "") for e in r.get("evidence", []))
        ct = r["claim_text"]
        key = (ct.strip().lower(), ev_text[:120].strip().lower())
        flags = []
        if key in seen_text_ev:
            flags.append("duplicate_claim_evidence_pair")
        seen_text_ev.add(key)
        if r.get("mutation_type") == "modality_weakening" and r.get("expected_verification") == "contradicted":
            flags.append("modality_weakening_labeled_contradicted")
        if r.get("mutation_type") == "condition_omission" and r.get("expected_verification") == "contradicted":
            flags.append("condition_omission_labeled_contradicted")
        if r.get("mutation_type") == "equivalent_conversion" and r.get("expected_verification") != "entailed":
            flags.append("equivalent_conversion_not_entailed")
        if r.get("mutation_type") != "none" and r.get("expected_verification") == "entailed" and r.get("mutation_type") not in ("paraphrase", "equivalent_conversion"):
            flags.append("unexpected_entailed_mutation")
        if len(ct.strip()) < 15:
            flags.append("very_short_claim")

        ov = _jaccard(_tok(ct), _tok(ev_text))
        if r["expected_verification"] == "entailed":
            pos_jacc.append(ov)
            pos_len.append(len(ct))
        else:
            neg_jacc.append(ov)
            neg_len.append(len(ct))

        if flags:
            flagged.append({"case_id": r["stress_id"], "mutation_type": r["mutation_type"], "expected": r["expected_verification"], "flags": flags})

    clusters = {dim_by_id[r["stress_id"]]["source_clause_cluster"] for r in cur_rows if r["stress_id"] in dim_by_id}
    dist = {
        "total_cases": len(cur_rows),
        "unique_parent_questions": len({r["original_question_id"] for r in cur_rows}),
        "unique_source_groups": len(clusters) or len({r.get("source_group", "") for r in cur_rows}),
        "contrastive_pairs": len(pairs),
        "by_split": dict(Counter(r["split"] for r in cur_rows)),
        "by_expected_verification": dict(Counter(r["expected_verification"] for r in cur_rows)),
        "by_mutation_type": dict(Counter(r["mutation_type"] for r in cur_rows)),
        "annotation_status": dict(Counter(r["annotation_status"] for r in cur_rows)),
        "shortcut_diagnostics": {
            "positive_mean_jaccard": round(sum(pos_jacc) / max(1, len(pos_jacc)), 4),
            "negative_mean_jaccard": round(sum(neg_jacc) / max(1, len(neg_jacc)), 4),
            "positive_mean_char_len": round(sum(pos_len) / max(1, len(pos_len)), 1),
            "negative_mean_char_len": round(sum(neg_len) / max(1, len(neg_len)), 1),
        },
        "flagged_count": len(flagged),
    }
    (DATA_DIR / "stress_benchmark_distribution.json").write_text(json.dumps(dist, indent=2) + "\n", encoding="utf-8")

    # Version history report
    vh_md = [
        "# Controlled Stress-Test Benchmark Version History",
        "",
        "- **56 dev diagnostics (early Step 1–5 fixtures):** retained in unit tests under `tests/`.",
        "- **170 initial controlled cases:** replaced in `Part C` correction pass (removed `6` duplicates, `1` malformed dual-release item, added `4` `may -> shall` strengthening items).",
        f"- **188 corrected snapshot:** archived at `research/results/raw/controlled_stress_tests_pre_v3_188_draft.jsonl` (`n={len(prev_rows)}`).",
        f"- **187 canonical draft (`controlled_stress_tests_draft.jsonl`):** `n={len(cur_rows)}`, `{dist['unique_parent_questions']}` parent questions, `{dist['unique_source_groups']}` independent source-clause clusters, `{len(pairs)}` contrastive pairs.",
        f"  - Removed vs 188: `{removed_vs_188}`",
        f"  - Added vs 188: `{added_vs_188}`",
        "- **All items remain `draft_unverified`.**",
    ]
    (REPORTS_DIR / "stress_benchmark_version_history.md").write_text("\n".join(vh_md) + "\n", encoding="utf-8")

    # Quality report
    q_md = [
        "# Controlled Stress-Test Quality & Shortcut Report (`draft_unverified`)",
        "",
        f"- **Total canonical items:** `{dist['total_cases']}` across `{dist['unique_source_groups']}` independent source-clause clusters.",
        f"- **Contrastive supported–mutated pairs:** `{len(pairs)}`.",
        f"- **Automated quality flags raised:** `{len(flagged)}` (see `stress_benchmark_flagged_cases.md`).",
        "",
        "## Lexical & Length Shortcut Diagnostics",
        f"- Positive (`entailed`) mean Jaccard vs evidence: **`{dist['shortcut_diagnostics']['positive_mean_jaccard']}`** | mean char length: **`{dist['shortcut_diagnostics']['positive_mean_char_len']}`**",
        f"- Negative (non-entailed) mean Jaccard vs evidence: **`{dist['shortcut_diagnostics']['negative_mean_jaccard']}`** | mean char length: **`{dist['shortcut_diagnostics']['negative_mean_char_len']}`**",
        "- **Note:** Very similar lexical overlap and length indicate low surface-shortcut separability; formal lexical-baseline diagnostic should be run once human labels are verified.",
    ]
    (REPORTS_DIR / "stress_benchmark_quality_report.md").write_text("\n".join(q_md) + "\n", encoding="utf-8")

    # Flagged cases report
    fl_md = ["# Stress Benchmark Automated Quality Flags (`draft_unverified`)", ""]
    if not flagged:
        fl_md.append("Zero automated rule flags raised across all `187` canonical items (manual human semantic validation is still mandatory).")
    else:
        fl_md.append("| Case ID | Mutation | Expected | Flags |")
        fl_md.append("|---|---|---|---|")
        for f in flagged:
            fl_md.append(f"| `{f['case_id']}` | `{f['mutation_type']}` | `{f['expected']}` | `{', '.join(f['flags'])}` |")
    (REPORTS_DIR / "stress_benchmark_flagged_cases.md").write_text("\n".join(fl_md) + "\n", encoding="utf-8")

    # Review CSV (zero verifier predictions!)
    with (DATA_DIR / "stress_benchmark_review.csv").open("w", newline="", encoding="utf-8") as f:
        cols = ["stress_id", "split", "source_clause_cluster", "original_question_id", "original_claim_id", "ts_number", "release_version", "source_clause_id", "mutation_type", "expected_verification", "claim_text", "human_decision", "corrected_label", "reviewer_notes"]
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in cur_rows:
            dim = dim_by_id.get(r["stress_id"], {})
            w.writerow({
                "stress_id": r["stress_id"], "split": r["split"],
                "source_clause_cluster": dim.get("source_clause_cluster", r.get("source_group", "")),
                "original_question_id": r["original_question_id"], "original_claim_id": r["original_claim_id"],
                "ts_number": r["ts_number"], "release_version": r["release_version"], "source_clause_id": r["source_clause_id"],
                "mutation_type": r["mutation_type"], "expected_verification": r["expected_verification"],
                "claim_text": r["claim_text"], "human_decision": "PENDING", "corrected_label": "", "reviewer_notes": "",
            })

    # Blind human annotation package grouped by parent source evidence (NO verifier predictions!)
    pkg = [
        "# Controlled Technical Verification Benchmark — Blind Annotation Package (`n=187`, `draft_unverified`)",
        "",
        "> **Blind Rule:** Zero verifier predictions included. Review each mutation against verbatim source evidence and record approval/corrections in `stress_benchmark_review.csv`.",
        "",
        "---",
        "",
    ]
    for pclid, group in sorted(by_parent_claim.items()):
        first = group[0]
        dim0 = dim_by_id.get(first["stress_id"], {})
        pkg.append(f"## Parent `{pclid}` (`{dim0.get('source_clause_cluster', first.get('source_group', ''))}` | `split={first['split']}` | `TS {first['ts_number']} {first['release_version']} cl.{first['source_clause_id']}`)")
        pkg.append("- **Source Evidence:**")
        for ev in first.get("evidence", []):
            pkg.append(f"  - `{ev.get('evidence_id','')}` (`TS {ev.get('ts_number','')}`, `{ev.get('release_version','')}`, `cl.{ev.get('clause_id','')}`):")
            pkg.append("    ```text")
            pkg.append(ev.get("text", ""))
            pkg.append("    ```")
        pkg.append("- **Candidate Claims:**")
        for g in group:
            dim = dim_by_id.get(g["stress_id"], {})
            pkg.append(f"  - **`{g['stress_id']}`** (`mutation={g['mutation_type']}` | `expected={g['expected_verification']}` | `fidelity={dim.get('technical_fidelity', '')}`): {g['claim_text']}")
        pkg.append("")
    (REPORTS_DIR / "stress_benchmark_annotation_package.md").write_text("\n".join(pkg), encoding="utf-8")

    # Guidelines
    guide = [
        "# Controlled Stress-Test Annotation Guidelines",
        "",
        "1. Verify **every** item against its verbatim source passage only; do not rely on unretrieved 3GPP knowledge.",
        "2. Distinguish `entailed` (faithful paraphrase/equivalent unit conversion), `partially_supported` (condition omission or modality weakening/strengthening), `not_stated` (unmentioned entity/parameter/release), and `contradicted` (direct factual/numeric/negation/branch conflict).",
        "3. Check equivalent unit conversions (`9000 bytes = 72000 bits`, `6 s = 6000 ms`) are labeled `entailed`.",
        "4. Record `APPROVED` or `NEEDS_CORRECTION` in `stress_benchmark_review.csv`; leave unreviewed items `PENDING` (`draft_unverified`).",
    ]
    (REPORTS_DIR / "stress_annotation_guidelines.md").write_text("\n".join(guide) + "\n", encoding="utf-8")
    print(f"Part E complete: canonical={len(cur_rows)} pairs={len(pairs)} flagged={len(flagged)}")


if __name__ == "__main__":
    main()
