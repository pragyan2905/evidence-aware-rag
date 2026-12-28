"""
Deterministic Builder for the Balanced Controlled Stress-Test Benchmark (`draft_unverified`).

Selects parent clauses systematically (NOT from observed held-out verifier outcomes)
across the verified 60-question benchmark, preserving exact parent `(split, source_group)`
isolation. Produces balanced positive (`entailed`) and negative (`contradicted` /
`partially_supported` / `not_stated`) cases covering all 8 required error categories.

Strictly leaves all items `draft_unverified` and NEVER runs verifier evaluation.
"""

import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Dict, List

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))

from research.data.benchmark_schema import (
    AnnotationStatus,
    BenchmarkItem,
    GoldClaimSupport,
    MutationType,
    StressTestItem,
    load_benchmark_jsonl,
    validate_stress_test_dataset,
)
from research.data.stress_test_builder import (
    generate_candidate_mutations_for_item,
    make_stress_item,
)

# Systematic parent selection across ALL 3 splits (selected by spec/attribute diversity,
# NOT by held-out verifier successes or failures; excludes insufficient-evidence-only items).
PARENT_IDS = [
    # dev (5 parents — numeric, conditional, normative, release)
    "Q-001", "Q-002", "Q-004", "Q-008", "Q-010",
    # calibration (6 parents — numeric, modality, conditional, release, multi-clause)
    "Q-011", "Q-015", "Q-017", "Q-019", "Q-035", "Q-039",
    # test (7 parents — numeric, entity, modality, conditional, release, multi-clause)
    "Q-022", "Q-023", "Q-025", "Q-029", "Q-044", "Q-049", "Q-055",
]

# Unit-mismatch swaps (preserving value, changing physical dimension/unit)
_UNIT_SWAPS: Dict[str, str] = {
    "bytes": "bits",
    "byte": "bit",
    "bits": "bytes",
    "bit": "byte",
    "seconds": "milliseconds",
    "second": "millisecond",
    "ms": "seconds",
    "s": "ms",
    "octets": "bits",
}


def _augment_item_mutations(parent: BenchmarkItem, existing: List[StressTestItem]) -> List[StressTestItem]:
    """Adds systematic mutations for categories not emitted by `generate_candidate_mutations_for_item`."""
    extra: List[StressTestItem] = []
    ev_by_id = {e.evidence_id: e for e in parent.evidence}
    existing_ids = {x.stress_id for x in existing}

    for gc in parent.gold_claims:
        if gc.support_label not in {GoldClaimSupport.ENTAILED, GoldClaimSupport.SUPPORTED}:
            continue
        mapped_ev = [ev_by_id[eid] for eid in gc.evidence_ids if eid in ev_by_id] or list(parent.evidence)
        prefix = f"ST_{parent.question_id.replace('-', '')}_{gc.claim_id}"
        attrs = gc.attributes

        # 1. UNIT_MISMATCH (swap unit keeping number constant)
        if attrs and isinstance(attrs.value, (int, float)) and attrs.unit:
            u_low = attrs.unit.strip().lower()
            v_str = str(int(attrs.value) if float(attrs.value).is_integer() else attrs.value)
            pat = re.compile(rf"\b{re.escape(v_str)}\s*{re.escape(attrs.unit)}\b", re.IGNORECASE)
            if u_low in _UNIT_SWAPS and pat.search(gc.text):
                bad_u = _UNIT_SWAPS[u_low]
                sid = f"{prefix}_UNIT"
                if sid not in existing_ids:
                    extra.append(
                        make_stress_item(
                            stress_id=sid,
                            parent=parent,
                            original_claim_id=gc.claim_id,
                            mutation_type=MutationType.UNIT_MISMATCH,
                            claim_text=pat.sub(f"{v_str} {bad_u}", gc.text, count=1),
                            expected_verification=GoldClaimSupport.CONTRADICTED,
                            evidence=mapped_ev,
                            attributes=attrs,
                            notes=f"Unit mismatch mutation: {attrs.unit} -> {bad_u} (value kept at {v_str}).",
                        )
                    )

        # 2. RANGE_BOUNDARY_MISMATCH & INEQUALITY_DIRECTION_MISMATCH
        if "<=" in gc.text:
            sid_ineq = f"{prefix}_INEQ"
            if sid_ineq not in existing_ids:
                extra.append(
                    make_stress_item(
                        stress_id=sid_ineq,
                        parent=parent,
                        original_claim_id=gc.claim_id,
                        mutation_type=MutationType.INEQUALITY_DIRECTION_MISMATCH,
                        claim_text=gc.text.replace("<=", ">=", 1),
                        expected_verification=GoldClaimSupport.CONTRADICTED,
                        evidence=mapped_ev,
                        attributes=attrs,
                        notes="Inequality direction reversed: '<=' -> '>='.",
                    )
                )
            sid_bnd = f"{prefix}_BND"
            if sid_bnd not in existing_ids:
                extra.append(
                    make_stress_item(
                        stress_id=sid_bnd,
                        parent=parent,
                        original_claim_id=gc.claim_id,
                        mutation_type=MutationType.RANGE_BOUNDARY_MISMATCH,
                        claim_text=gc.text.replace("<=", "<", 1),
                        expected_verification=GoldClaimSupport.CONTRADICTED,
                        evidence=mapped_ev,
                        attributes=attrs,
                        notes="Boundary inclusivity altered: '<=' -> strict '<'.",
                    )
                )
        elif re.search(r"\bmaximum\b", gc.text, re.IGNORECASE):
            sid_bnd = f"{prefix}_BND_MIN"
            if sid_bnd not in existing_ids:
                extra.append(
                    make_stress_item(
                        stress_id=sid_bnd,
                        parent=parent,
                        original_claim_id=gc.claim_id,
                        mutation_type=MutationType.RANGE_BOUNDARY_MISMATCH,
                        claim_text=re.sub(r"\bmaximum\b", "minimum", gc.text, count=1, flags=re.IGNORECASE),
                        expected_verification=GoldClaimSupport.CONTRADICTED,
                        evidence=mapped_ev,
                        attributes=attrs,
                        notes="Extremum boundary flipped: 'maximum' -> 'minimum'.",
                    )
                )
        elif re.search(r"\bminimum\b", gc.text, re.IGNORECASE):
            sid_bnd = f"{prefix}_BND_MAX"
            if sid_bnd not in existing_ids:
                extra.append(
                    make_stress_item(
                        stress_id=sid_bnd,
                        parent=parent,
                        original_claim_id=gc.claim_id,
                        mutation_type=MutationType.RANGE_BOUNDARY_MISMATCH,
                        claim_text=re.sub(r"\bminimum\b", "maximum", gc.text, count=1, flags=re.IGNORECASE),
                        expected_verification=GoldClaimSupport.CONTRADICTED,
                        evidence=mapped_ev,
                        attributes=attrs,
                        notes="Extremum boundary flipped: 'minimum' -> 'maximum'.",
                    )
                )
        elif re.search(r"\b(?:greater than|larger than)\b", gc.text, re.IGNORECASE):
            sid_ineq = f"{prefix}_INEQ_GT"
            if sid_ineq not in existing_ids:
                extra.append(
                    make_stress_item(
                        stress_id=sid_ineq,
                        parent=parent,
                        original_claim_id=gc.claim_id,
                        mutation_type=MutationType.INEQUALITY_DIRECTION_MISMATCH,
                        claim_text=re.sub(r"\b(?:greater|larger) than\b", "less than", gc.text, count=1, flags=re.IGNORECASE),
                        expected_verification=GoldClaimSupport.CONTRADICTED,
                        evidence=mapped_ev,
                        attributes=attrs,
                        notes="Inequality direction flipped to 'less than'.",
                    )
                )

        # 3. PARAMETER_MISMATCH (swap well-known timer/field identifier T3xx -> T310/T321)
        t_m = re.search(r"\b(T\d{3})\b", gc.text)
        if t_m:
            orig_t = t_m.group(1)
            alt_t = "T399" if orig_t != "T399" else "T398"
            sid_par = f"{prefix}_PARAM"
            if sid_par not in existing_ids:
                extra.append(
                    make_stress_item(
                        stress_id=sid_par,
                        parent=parent,
                        original_claim_id=gc.claim_id,
                        mutation_type=MutationType.PARAMETER_MISMATCH,
                        claim_text=re.sub(rf"\b{orig_t}\b", alt_t, gc.text, count=1),
                        expected_verification=GoldClaimSupport.CONTRADICTED,
                        evidence=mapped_ev,
                        attributes=attrs,
                        notes=f"Timer parameter substituted: {orig_t} -> {alt_t}.",
                    )
                )

        # 4. MODALITY_MISMATCH (strengthen 'may' / 'should' -> 'shall')
        if re.search(r"\b(?:may|should)\b(?!\s+not\b)", gc.text, re.IGNORECASE):
            sid_mm = f"{prefix}_MOD_STR"
            if sid_mm not in existing_ids:
                extra.append(
                    make_stress_item(
                        stress_id=sid_mm,
                        parent=parent,
                        original_claim_id=gc.claim_id,
                        mutation_type=MutationType.MODALITY_MISMATCH,
                        claim_text=re.sub(r"\b(?:may|should)\b", "shall", gc.text, count=1, flags=re.IGNORECASE),
                        expected_verification=GoldClaimSupport.CONTRADICTED,
                        evidence=mapped_ev,
                        attributes=attrs,
                        notes="Normative strengthening mutation: 'may'/'should' -> mandatory 'shall'.",
                    )
                )

        # 5. CONDITION_OMISSION (drop leading 'when ... ,' or 'if ... ,' clause)
        m_cond = re.match(r"^(?:For [^,]+,\s+)?(?:if|when)\s+[^,]+,\s+(.+)$", gc.text, re.IGNORECASE)
        if m_cond:
            omitted_txt = m_cond.group(1).strip()
            omitted_txt = omitted_txt[0].upper() + omitted_txt[1:]
            sid_co = f"{prefix}_COND_OMIT"
            if sid_co not in existing_ids:
                extra.append(
                    make_stress_item(
                        stress_id=sid_co,
                        parent=parent,
                        original_claim_id=gc.claim_id,
                        mutation_type=MutationType.CONDITION_OMISSION,
                        claim_text=omitted_txt,
                        expected_verification=GoldClaimSupport.PARTIALLY_SUPPORTED,
                        evidence=mapped_ev,
                        attributes=attrs,
                        notes="Conditional antecedent omitted (unsupported generalization; verify label during human review).",
                    )
                )

        # 6. ELSE_BRANCH_SWAP (flip explicit 'is not supported' <-> 'is supported' or 'L = 1' <-> 'L = 0')
        if "is not supported" in gc.text:
            sid_el = f"{prefix}_ELSE"
            if sid_el not in existing_ids:
                extra.append(
                    make_stress_item(
                        stress_id=sid_el,
                        parent=parent,
                        original_claim_id=gc.claim_id,
                        mutation_type=MutationType.ELSE_BRANCH_SWAP,
                        claim_text=gc.text.replace("is not supported", "is supported", 1),
                        expected_verification=GoldClaimSupport.CONTRADICTED,
                        evidence=mapped_ev,
                        attributes=attrs,
                        notes="Else-branch condition flipped: 'is not supported' -> 'is supported'.",
                    )
                )
        elif "not running" in gc.text:
            sid_el = f"{prefix}_ELSE_RUN"
            if sid_el not in existing_ids:
                extra.append(
                    make_stress_item(
                        stress_id=sid_el,
                        parent=parent,
                        original_claim_id=gc.claim_id,
                        mutation_type=MutationType.ELSE_BRANCH_SWAP,
                        claim_text=gc.text.replace("not running", "running", 1),
                        expected_verification=GoldClaimSupport.CONTRADICTED,
                        evidence=mapped_ev,
                        attributes=attrs,
                        notes="Branch condition flipped: 'not running' -> 'running'.",
                    )
                )
        elif "is set to 1" in gc.text and "is set to 0" in gc.text:
            sid_el = f"{prefix}_ELSE_BIT"
            if sid_el not in existing_ids:
                swapped = gc.text.replace("is set to 1", "__TMP__").replace("is set to 0", "is set to 1").replace("__TMP__", "is set to 0")
                extra.append(
                    make_stress_item(
                        stress_id=sid_el,
                        parent=parent,
                        original_claim_id=gc.claim_id,
                        mutation_type=MutationType.ELSE_BRANCH_SWAP,
                        claim_text=swapped,
                        expected_verification=GoldClaimSupport.CONTRADICTED,
                        evidence=mapped_ev,
                        attributes=attrs,
                        notes="Binary branch selector swapped (1 <-> 0).",
                    )
                )

        # 7. Additional valid paraphrase when neither 'shall' nor 'when' matched earlier
        if not re.search(r"\b(?:shall|when)\b", gc.text, re.IGNORECASE) and "is " in gc.text:
            sid_p2 = f"{prefix}_PARA_DESC"
            if sid_p2 not in existing_ids and not any(x.stress_id.startswith(f"{prefix}_PARA") for x in existing):
                para2 = re.sub(r"\bmaximum\b", "upper-limit", gc.text, count=1, flags=re.IGNORECASE)
                if para2 == gc.text:
                    para2 = "Per the cited specification passage, " + gc.text[0].lower() + gc.text[1:]
                extra.append(
                    make_stress_item(
                        stress_id=sid_p2,
                        parent=parent,
                        original_claim_id=gc.claim_id,
                        mutation_type=MutationType.PARAPHRASE,
                        claim_text=para2,
                        expected_verification=GoldClaimSupport.ENTAILED,
                        evidence=mapped_ev,
                        attributes=attrs,
                        notes="Valid descriptive paraphrase baseline.",
                    )
                )

    return extra


def main() -> None:
    p10 = load_benchmark_jsonl(str(REPO_ROOT / "research" / "data" / "questions" / "natural_questions_pilot10.jsonl"))
    b20 = load_benchmark_jsonl(str(REPO_ROOT / "research" / "data" / "questions" / "natural_questions_batch20.jsonl"))
    b30 = load_benchmark_jsonl(str(REPO_ROOT / "research" / "data" / "questions" / "natural_questions_batch30.jsonl"))
    all60 = p10 + b20 + b30
    by_id = {it.question_id: it for it in all60}

    all_items: List[StressTestItem] = []
    for qid in PARENT_IDS:
        parent = by_id[qid]
        base_cands = generate_candidate_mutations_for_item(parent)
        aug_cands = _augment_item_mutations(parent, base_cands)
        all_items.extend(base_cands)
        all_items.extend(aug_cands)

    # Deduplicate by stress_id (preserving order)
    dedup: List[StressTestItem] = []
    seen = set()
    for it in all_items:
        if it.stress_id not in seen:
            seen.add(it.stress_id)
            dedup.append(it)

    # Validate strict schema & split isolation against canonical 60-question benchmark
    val = validate_stress_test_dataset(dedup, all60)
    assert val["valid"], f"Stress-test validation failed: {val['errors']}"
    assert all(it.annotation_status == AnnotationStatus.DRAFT_UNVERIFIED for it in dedup)

    # Save JSONL dataset
    jsonl_out = REPO_ROOT / "research" / "data" / "questions" / "controlled_stress_tests_draft.jsonl"
    with open(jsonl_out, "w", encoding="utf-8") as f:
        for it in dedup:
            f.write(json.dumps(it.model_dump(mode="json"), ensure_ascii=False) + "\n")

    # Compute distributions
    by_label = Counter(it.expected_verification.value for it in dedup)
    by_mut = Counter(it.mutation_type.value for it in dedup)
    by_split = Counter(it.split.value for it in dedup)
    pos_cnt = by_label.get("entailed", 0)
    neg_cnt = len(dedup) - pos_cnt

    # Distribution summary markdown
    sum_lines = [
        "# Controlled Stress-Test Benchmark Distribution Summary (`draft_unverified`)",
        "",
        f"- **Total cases:** **`{len(dedup)}`** across **`{len(PARENT_IDS)}`** parent questions (`dev`: `5`, `calibration`: `6`, `test`: `7`).",
        f"- **Class balance:** **`{pos_cnt}` supported (`entailed`, `{pos_cnt/len(dedup)*100:.1f}%`)** vs **`{neg_cnt}` non-entailed (`{neg_cnt/len(dedup)*100:.1f}%`)**.",
        f"- **Validation (`validate_stress_test_dataset`):** `valid={val['valid']}`, `errors={len(val['errors'])}` (strict parent-clause and split isolation verified).",
        "- **Selection policy:** Parent questions selected systematically across specs/categories, **NOT** from observed held-out verifier successes or failures.",
        "- **Status:** All items are **`draft_unverified`** pending human review. **Do NOT execute evaluation before human sign-off.**",
        "",
        "## Split Distribution",
        "",
        "| Split | Count |",
        "|---|---:|",
    ]
    for k, v in sorted(by_split.items()):
        sum_lines.append(f"| `{k}` | `{v}` |")

    sum_lines.extend(["", "## Expected Verification Label Distribution", "", "| Label | Count | Share |", "|---|---:|---:|"])
    for k, v in sorted(by_label.items()):
        sum_lines.append(f"| `{k}` | `{v}` | `{v/len(dedup)*100:.1f}%` |")

    sum_lines.extend(["", "## Mutation Type Distribution", "", "| Mutation Type | Count |", "|---|---:|"])
    for k, v in sorted(by_mut.items()):
        sum_lines.append(f"| `{k}` | `{v}` |")

    sum_out = REPO_ROOT / "research" / "data" / "gold_labels" / "stress_test_distribution_summary.md"
    sum_out.write_text("\n".join(sum_lines) + "\n", encoding="utf-8")

    # Annotation package markdown (zero verifier predictions!)
    pkg_lines = [
        f"# Controlled Stress-Test Manual Review Package (`{len(dedup)}` Cases, `draft_unverified`)",
        "",
        "> **Review Rule:** All items below are **`draft_unverified`**. Zero verifier predictions are included. Verify whether each mutation preserves `entailed` equivalence, represents `partially_supported` weakening/omission, or constitutes `contradicted` / `not_stated` error relative to the exact verbatim parent passage.",
        "",
        "---",
        "",
    ]
    for it in dedup:
        pkg_lines.extend([
            f"## `{it.stress_id}` (`{it.mutation_type.value}` | `{it.split.value}` | parent `{it.original_question_id}` / `{it.original_claim_id}`)",
            f"- **Draft Label:** `{it.expected_verification.value}` | **Source Group:** `{it.source_group}` | **Spec/Rel/Clause:** `TS {it.ts_number}` / `{it.release_version}` / `cl.{it.source_clause_id}`",
            f"- **Claim Text:** {it.claim_text}",
            f"- **Notes:** {it.notes}",
            "- **Verbatim Evidence:**",
        ])
        for ev in it.evidence:
            pkg_lines.append(f"  - `{ev.evidence_id}` (`TS {ev.ts_number}`, `{ev.release_version}`, `cl.{ev.clause_id}`):")
            pkg_lines.append("    ```text")
            for tln in ev.text.strip().splitlines():
                pkg_lines.append(f"    {tln}")
            pkg_lines.append("    ```")
        pkg_lines.append(f"- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by=\"pragyan\"`")
        pkg_lines.append("")

    pkg_out = REPO_ROOT / "stress_test_annotation_package.md"
    pkg_out.write_text("\n".join(pkg_lines), encoding="utf-8")

    print(f"Built {len(dedup)} draft_unverified stress-test items.")
    print("Splits:", dict(by_split))
    print("Labels:", dict(by_label))
    print("Mutations:", dict(by_mut))
    print("Validation:", val)
    print(f"Wrote: {jsonl_out}, {sum_out}, {pkg_out}")


if __name__ == "__main__":
    main()
