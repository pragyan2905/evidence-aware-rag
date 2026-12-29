"""
Regenerate ALL annotation exports strictly from the corrected canonical JSONL
(`controlled_stress_canonical_draft.jsonl`) and verify zero discrepancies across
all 187 cases and 89 contrastive pairs.

Does NOT overwrite the canonical JSONL or contrastive pair mapping.
"""

import csv
import json
import re
from collections import Counter, defaultdict
from typing import Any, Dict, List

from research.utility_study.configs import DATA_DIR, REPORTS_DIR

_STOP = {"the", "and", "for", "with", "that", "this", "from", "are", "was", "shall", "may", "can", "not", "when", "where", "which"}


def _tok(text: str) -> set[str]:
    return {t for t in re.findall(r"[a-z0-9_.-]+", (text or "").lower()) if len(t) > 1 and t not in _STOP}


def _jaccard(a: set[str], b: set[str]) -> float:
    if not a and not b:
        return 0.0
    return len(a & b) / len(a | b)


def main() -> None:
    canon_path = DATA_DIR / "controlled_stress_canonical_draft.jsonl"
    pairs_path = DATA_DIR / "contrastive_pair_mapping_draft.json"
    rows = [json.loads(l) for l in canon_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    pairs = json.loads(pairs_path.read_text(encoding="utf-8"))
    by_id = {r["stress_id"]: r for r in rows}

    assert len(rows) == 187, f"Expected 187 canonical cases, got {len(rows)}"
    assert len(pairs) == 89, f"Expected 89 contrastive pairs, got {len(pairs)}"

    # Verify zero discrepancies between canonical JSONL and contrastive pair mapping
    discrepancies: List[str] = []
    for p in pairs:
        sid = p["supported_case_id"]
        mid = p["mutated_case_id"]
        sr = by_id.get(sid)
        mr = by_id.get(mid)
        if sr is None or mr is None:
            discrepancies.append(f"{p['pair_id']}: missing case id ({sid}, {mid})")
            continue
        if p["supported_claim"] != sr["claim_text"]:
            discrepancies.append(f"{p['pair_id']}: supported_claim mismatch")
        if p["mutated_claim"] != mr["claim_text"]:
            discrepancies.append(f"{p['pair_id']}: mutated_claim mismatch")
        if p["supported_label"] != sr.get("strict_technical_fidelity_label", sr.get("expected_verification")):
            discrepancies.append(f"{p['pair_id']}: supported_label mismatch ({p['supported_label']} vs {sr.get('strict_technical_fidelity_label')})")
        if p["mutated_label"] != mr.get("strict_technical_fidelity_label", mr.get("expected_verification")):
            discrepancies.append(f"{p['pair_id']}: mutated_label mismatch ({p['mutated_label']} vs {mr.get('strict_technical_fidelity_label')})")
        for field in ("requested_release", "claim_release", "evidence_release", "split", "dependency_cluster"):
            if p.get(field) != mr.get(field):
                discrepancies.append(f"{p['pair_id']}: {field} mismatch")
        if p.get("mutated_logical_label") != mr.get("ordinary_logical_entailment_label"):
            discrepancies.append(f"{p['pair_id']}: mutated logical label mismatch")
        if sr["evidence"] != mr["evidence"] or sr["split"] != mr["split"]:
            discrepancies.append(f"{p['pair_id']}: reference and mutation evidence or split differs")
    if discrepancies:
        raise ValueError(f"Canonical vs pair discrepancies found ({len(discrepancies)}): {discrepancies[:10]}")

    # Recompute distribution & shortcut diagnostics from canonical JSONL
    pos_jacc, neg_jacc, pos_len, neg_len = [], [], [], []
    flagged: List[Dict[str, Any]] = []
    seen_text_ev = set()
    for r in rows:
        ev_text = "\n".join(e.get("text", "") for e in r.get("evidence", []))
        ct = r["claim_text"]
        lbl = r.get("strict_technical_fidelity_label") or r.get("expected_verification")
        key = (ct.strip().lower(), ev_text[:120].strip().lower())
        flags = []
        if key in seen_text_ev:
            flags.append("duplicate_claim_evidence_pair")
        seen_text_ev.add(key)
        if r.get("mutation_type") == "modality_weakening" and lbl == "contradicted":
            flags.append("modality_weakening_labeled_contradicted")
        if r.get("mutation_type") == "condition_omission" and lbl == "contradicted":
            flags.append("condition_omission_labeled_contradicted")
        if r.get("mutation_type") == "equivalent_conversion" and lbl != "entailed":
            flags.append("equivalent_conversion_not_entailed")
        if len(ct.strip()) < 15:
            flags.append("very_short_claim")

        ov = _jaccard(_tok(ct), _tok(ev_text))
        if lbl == "entailed":
            pos_jacc.append(ov)
            pos_len.append(len(ct))
        else:
            neg_jacc.append(ov)
            neg_len.append(len(ct))
        if flags:
            flagged.append({"case_id": r["stress_id"], "mutation_type": r["mutation_type"], "expected": lbl, "flags": flags})

    clusters = {r.get("dependency_cluster") or r.get("source_group", "") for r in rows}
    dist = {
        "total_cases": len(rows),
        "unique_parent_questions": len({r["original_question_id"] for r in rows}),
        "unique_source_groups": len(clusters),
        "contrastive_pairs": len(pairs),
        "superficial_paraphrases_excluded_from_meaningful": sum(1 for r in rows if r.get("is_superficial_paraphrase", False)),
        "by_split": dict(Counter(r["split"] for r in rows)),
        "by_strict_technical_fidelity_label": dict(Counter(r.get("strict_technical_fidelity_label") or r.get("expected_verification") for r in rows)),
        "by_ordinary_logical_entailment_label": dict(Counter(r.get("ordinary_logical_entailment_label") or r.get("expected_verification") for r in rows)),
        "by_mutation_type": dict(Counter(r["mutation_type"] for r in rows)),
        "annotation_status": dict(Counter(r["annotation_status"] for r in rows)),
        "shortcut_diagnostics": {
            "positive_mean_jaccard": round(sum(pos_jacc) / max(1, len(pos_jacc)), 4),
            "negative_mean_jaccard": round(sum(neg_jacc) / max(1, len(neg_jacc)), 4),
            "positive_mean_char_len": round(sum(pos_len) / max(1, len(pos_len)), 1),
            "negative_mean_char_len": round(sum(neg_len) / max(1, len(neg_len)), 1),
        },
        "flagged_count": len(flagged),
        "zero_export_discrepancies": True,
    }
    (DATA_DIR / "stress_benchmark_distribution.json").write_text(json.dumps(dist, indent=2) + "\n", encoding="utf-8")

    # Regenerate stress_benchmark_review.csv directly from canonical JSONL
    cols = [
        "stress_id", "split", "dependency_cluster", "original_question_id", "original_claim_id",
        "ts_number", "requested_release", "claim_release", "evidence_release",
        "source_clause_id", "mutation_type", "is_superficial_paraphrase",
        "strict_technical_fidelity_label", "ordinary_logical_entailment_label",
        "claim_text", "human_decision", "corrected_label", "reviewer_notes",
    ]
    with (DATA_DIR / "stress_benchmark_review.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow({
                "stress_id": r["stress_id"],
                "split": r["split"],
                "dependency_cluster": r.get("dependency_cluster") or r.get("source_group", ""),
                "original_question_id": r["original_question_id"],
                "original_claim_id": r["original_claim_id"],
                "ts_number": r["ts_number"],
                "requested_release": r.get("requested_release") or "",
                "claim_release": r.get("claim_release") or "",
                "evidence_release": r.get("evidence_release") or "",
                "source_clause_id": r["source_clause_id"],
                "mutation_type": r["mutation_type"],
                "is_superficial_paraphrase": bool(r.get("is_superficial_paraphrase", False)),
                "strict_technical_fidelity_label": r.get("strict_technical_fidelity_label") or r.get("expected_verification"),
                "ordinary_logical_entailment_label": r.get("ordinary_logical_entailment_label") or r.get("expected_verification"),
                "claim_text": r["claim_text"],
                "human_decision": "PENDING",
                "corrected_label": "",
                "reviewer_notes": "",
            })

    # Regenerate blind annotation package directly from canonical JSONL (zero verifier predictions!)
    by_parent_claim: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    for r in rows:
        by_parent_claim[r["original_claim_id"]].append(r)

    pkg = [
        "# Controlled Technical Verification Benchmark — Blind Annotation Package (`n=187`, `draft_unverified`)",
        "",
        "> **Blind Rule:** Zero verifier predictions included. Regenerated directly from `controlled_stress_canonical_draft.jsonl` (`187` cases, `89` pairs, zero discrepancies).",
        "",
        "---",
        "",
    ]
    for pclid, group in sorted(by_parent_claim.items()):
        first = group[0]
        pkg.append(
            f"## Parent `{pclid}` (`{first.get('dependency_cluster') or first.get('source_group','')}` | "
            f"`split={first['split']}` | `TS {first['ts_number']}` | `ev_rel={first.get('evidence_release')}` | `cl.{first['source_clause_id']}`)"
        )
        pkg.append("- **Source Evidence:**")
        for ev in first.get("evidence", []):
            pkg.append(f"  - `{ev.get('evidence_id','')}` (`TS {ev.get('ts_number','')}`, `{ev.get('release_version','')}`, `cl.{ev.get('clause_id','')}`):")
            pkg.append("    ```text")
            pkg.append(ev.get("text", ""))
            pkg.append("    ```")
        pkg.append("- **Candidate Claims:**")
        for g in group:
            s_lbl = g.get("strict_technical_fidelity_label") or g.get("expected_verification")
            l_lbl = g.get("ordinary_logical_entailment_label") or s_lbl
            sup_flag = " | `superficial_paraphrase=True`" if g.get("is_superficial_paraphrase") else ""
            pkg.append(
                f"  - **`{g['stress_id']}`** (`mutation={g['mutation_type']}` | `strict={s_lbl}` | `logical={l_lbl}` | "
                f"`req_rel={g.get('requested_release')}` | `claim_rel={g.get('claim_release')}` | `ev_rel={g.get('evidence_release')}`{sup_flag}): {g['claim_text']}"
            )
        pkg.append("")
    (REPORTS_DIR / "stress_benchmark_annotation_package.md").write_text("\n".join(pkg), encoding="utf-8")

    # Quality & flagged reports
    q_md = [
        "# Controlled Stress-Test Quality & Shortcut Report (`draft_unverified`)",
        "",
        f"- **Total canonical items:** `{dist['total_cases']}` across `{dist['unique_source_groups']}` independent dependency clusters.",
        f"- **Contrastive supported–mutated pairs:** `{len(pairs)}`.",
        f"- **Superficial paraphrases (excluded from meaningful robustness subset):** `{dist['superficial_paraphrases_excluded_from_meaningful']}`.",
        f"- **Canonical-to-export discrepancies:** `0` (verified programmatically).",
        f"- **Automated quality flags raised:** `{len(flagged)}`.",
        "",
        "## Strict Fidelity vs. Logical Entailment Label Counts",
        f"- `strict_technical_fidelity_label`: `{dist['by_strict_technical_fidelity_label']}`",
        f"- `ordinary_logical_entailment_label`: `{dist['by_ordinary_logical_entailment_label']}`",
        "",
        "## Lexical & Length Shortcut Diagnostics",
        f"- Positive (`entailed`) mean Jaccard vs evidence: **`{dist['shortcut_diagnostics']['positive_mean_jaccard']}`** | mean char length: **`{dist['shortcut_diagnostics']['positive_mean_char_len']}`**",
        f"- Negative (non-entailed) mean Jaccard vs evidence: **`{dist['shortcut_diagnostics']['negative_mean_jaccard']}`** | mean char length: **`{dist['shortcut_diagnostics']['negative_mean_char_len']}`**",
    ]
    (REPORTS_DIR / "stress_benchmark_quality_report.md").write_text("\n".join(q_md) + "\n", encoding="utf-8")

    fl_md = ["# Stress Benchmark Automated Quality Flags (`draft_unverified`)", ""]
    if not flagged:
        fl_md.append("Zero automated rule flags raised across all `187` canonical items.")
    else:
        fl_md.append("| Case ID | Mutation | Expected | Flags |")
        fl_md.append("|---|---|---|---|")
        for f in flagged:
            fl_md.append(f"| `{f['case_id']}` | `{f['mutation_type']}` | `{f['expected']}` | `{', '.join(f['flags'])}` |")
    (REPORTS_DIR / "stress_benchmark_flagged_cases.md").write_text("\n".join(fl_md) + "\n", encoding="utf-8")

    # Programmatic CSV round-trip verification
    with (DATA_DIR / "stress_benchmark_review.csv").open(encoding="utf-8") as f:
        csv_rows = list(csv.DictReader(f))
    assert len(csv_rows) == 187
    for cr in csv_rows:
        src = by_id[cr["stress_id"]]
        assert cr["claim_text"] == src["claim_text"], f"CSV claim_text mismatch on {cr['stress_id']}"
        assert cr["strict_technical_fidelity_label"] == (src.get("strict_technical_fidelity_label") or src.get("expected_verification"))
        assert cr["ordinary_logical_entailment_label"] == (src.get("ordinary_logical_entailment_label") or src.get("expected_verification"))
        assert cr["requested_release"] == (src.get("requested_release") or "")
        assert cr["claim_release"] == (src.get("claim_release") or "")
        assert cr["evidence_release"] == (src.get("evidence_release") or "")

    print(f"Regenerated all exports from canonical JSONL: cases={len(rows)} pairs={len(pairs)} discrepancies=0 flagged={len(flagged)}")


if __name__ == "__main__":
    main()
