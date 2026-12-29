"""Part D3 — Generate controlled evidence variants (G0-G3) on development examples with unique IDs."""

import json
from research.utility_study.configs import DATA_DIR, REPORTS_DIR
from research.utility_study.annotation_validation import build_leak_free_verifier_input
from research.utility_study.evidence_variants import build_evidence_variants


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    # Use ONLY development split items from the corrected canonical JSONL (never test split!)
    dev_cases = []
    for ln in (DATA_DIR / "controlled_stress_canonical_draft.jsonl").read_text(encoding="utf-8").splitlines():
        if ln.strip():
            obj = json.loads(ln)
            if obj.get("split") == "dev":
                dev_cases.append(obj)

    all_variants = []
    seen_ids = set()
    for c in dev_cases[:15]:
        ev_text = "\n\n".join(e.get("text", "") for e in c.get("evidence", []))
        cids = [e.get("chunk_id") or e.get("evidence_id", "") for e in c.get("evidence", [])]
        vs = build_evidence_variants(
            question_id=c["original_question_id"],
            claim_id=c["stress_id"],
            claim_text=c["claim_text"],
            evidence_text=ev_text,
            source_chunk_ids=cids,
            source_chunks=build_leak_free_verifier_input(c)["evidence"],
        )
        for v in vs:
            d = v.model_dump(mode="json")
            rec_id = f"{d['claim_id']}__{d['variant_id']}"
            assert rec_id not in seen_ids, f"Duplicate variant_record_id {rec_id}"
            seen_ids.add(rec_id)
            d["variant_record_id"] = rec_id
            d["split"] = "dev"
            d["variant_support_label"] = None
            d["parent_label_preserved_verified"] = None
            d["dependency_cluster"] = c["dependency_cluster"]
            d["claim_text"] = c["claim_text"]
            d["ts_number"] = c.get("ts_number", "")
            d["evidence_release"] = c.get("evidence_release", "")
            d["source_clause_id"] = c.get("source_clause_id", "")
            d["preserves_parent_gold_label_assumed"] = False
            all_variants.append(d)

    out_jsonl = DATA_DIR / "dev_evidence_variants_g0_g3_draft.jsonl"
    out_jsonl.write_text("\n".join(json.dumps(r) for r in all_variants) + "\n", encoding="utf-8")

    md = [
        "# Controlled Evidence Variant Examples (`G0`–`G3`, Development Split Only, `draft_unverified`)",
        "",
        f"> Generated `{len(all_variants)}` variants (`{len(all_variants)//4}` dev claims × `4` representations `G0`–`G3`), all with unique `variant_record_id`.",
        "> **Fairness:** Zero gold support labels used to select `G0`–`G3`. Shortened/reconstructed variants (`G1`–`G3`) are **NOT assumed** to preserve parent gold support labels (`preserves_parent_gold_label_assumed=false`). Every variant requires human sufficiency verification before confirmatory scoring.",
        "",
    ]
    for r in all_variants[:12]:
        md.extend([
            f"### `{r['variant_record_id']}` (`{r['char_length']}` chars | `status={r['sufficiency_status']}`)",
            f"- **Claim:** {r['claim_text']}",
            "```text",
            r["evidence_text"],
            "```",
            "",
        ])
    (REPORTS_DIR / "evidence_variant_examples.md").write_text("\n".join(md), encoding="utf-8")
    print(f"Part D3 complete: saved {len(all_variants)} unique dev variants -> {out_jsonl}")


if __name__ == "__main__":
    main()
