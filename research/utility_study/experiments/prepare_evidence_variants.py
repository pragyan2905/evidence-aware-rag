"""Part D3 — Generate controlled evidence variants (G0-G3) on development examples."""

import json
from pathlib import Path
from typing import List

from research.utility_study.configs import DATA_DIR, REPORTS_DIR, REPO_ROOT
from research.utility_study.evidence_variants import build_evidence_variants


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    # Use ONLY development split stress items (never test split!)
    dev_cases = []
    for ln in (REPO_ROOT / "research" / "data" / "questions" / "controlled_stress_tests_draft.jsonl").read_text(encoding="utf-8").splitlines():
        if ln.strip():
            obj = json.loads(ln)
            if obj.get("split") == "dev":
                dev_cases.append(obj)

    all_variants = []
    for c in dev_cases[:15]:
        ev_text = "\n\n".join(e.get("text", "") for e in c.get("evidence", []))
        cids = [e.get("chunk_id") or e.get("evidence_id", "") for e in c.get("evidence", [])]
        vs = build_evidence_variants(
            question_id=c["original_question_id"],
            claim_id=c["stress_id"],
            claim_text=c["claim_text"],
            evidence_text=ev_text,
            source_chunk_ids=cids,
        )
        all_variants.extend(v.model_dump(mode="json") for v in vs)

    out_jsonl = DATA_DIR / "dev_evidence_variants_g0_g3_draft.jsonl"
    out_jsonl.write_text("\n".join(json.dumps(r) for r in all_variants) + "\n", encoding="utf-8")

    md = [
        "# Controlled Evidence Variant Examples (`G0`–`G3`, Development Split Only, `draft_unverified`)",
        "",
        f"> Generated `{len(all_variants)}` variants (`{len(all_variants)//4}` dev claims × `4` representations `G0`–`G3`).",
        "> **Fairness:** Zero gold support labels used to select `G0`–`G3`. Every variant requires human sufficiency verification before confirmatory scoring.",
        "",
    ]
    for r in all_variants[:12]:
        md.extend([
            f"### `{r['claim_id']}` — **`{r['variant_id']}`** (`{r['char_length']}` chars)",
            "```text",
            r["evidence_text"][:700],
            "```",
            "",
        ])
    (REPORTS_DIR / "evidence_variant_examples.md").write_text("\n".join(md), encoding="utf-8")
    print(f"Part D3 complete: saved {len(all_variants)} dev variants -> {out_jsonl}")


if __name__ == "__main__":
    main()
