"""
Corrected Deterministic Builder for the Balanced Controlled Stress-Test Benchmark (`draft_unverified`).

Fixes all Part C audit defects while keeping every item strictly `draft_unverified`:
  1. Eliminates malformed dual-release replacements (e.g., 'Across Rel-18 and Rel-18').
  2. Reassesses release mutations against actual evidence (`contradicted` vs `not_stated`).
  3. Updates mutated `attributes` explicitly rather than blindly copying parent attributes,
     documenting original -> mutated deltas in `notes` (evaluation-only, never leaked to verifier).
  4. Deduplicates identical claim texts across Q-001_C2 and Q-008_C2 (shared ts38.323_cl4.3.1).
  5. Adds authentic `may -> shall` modality-strengthening cases (Q-042, Q-048, Q-051, Q-052).
  6. Preserves uppercase acronyms in descriptive paraphrases (fixes 'dL DCCH' -> 'DL DCCH').
  7. Reports distribution by split, mutation family, source clause, and independent parent group.

NEVER executes stress-test evaluation.
"""

import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Dict, List, Optional

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))

from research.data.benchmark_schema import (
    AnnotationStatus,
    BenchmarkItem,
    ClaimAttributes,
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

# Systematic parent selection across all 3 splits (NOT from held-out verifier outcomes).
# Added Q-042, Q-048, Q-051, Q-052 specifically for authentic may->shall modality strengthening.
PARENT_IDS = [
    # dev (5 parents)
    "Q-001", "Q-002", "Q-004", "Q-008", "Q-010",
    # calibration (6 parents)
    "Q-011", "Q-015", "Q-017", "Q-019", "Q-035", "Q-039",
    # test (11 parents)
    "Q-022", "Q-023", "Q-025", "Q-029", "Q-042", "Q-044", "Q-048", "Q-049", "Q-051", "Q-052", "Q-055",
]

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

_PRESERVE_UPPER_RE = re.compile(
    r"^(?:DL|UL|UE|PDCP|RLC|MAC|RRC|SIB|SCI|SL|SS|PBCH|PUCCH|PUSCH|PDCCH|PDSCH|SRS|CSI|DCI|HARQ|NR|SCG|MCG|DRB|SRB|MRB|LTM|NCR|T\d{3,4}|FR\d|RNTI|SDU|PDU|TAG|RSTD|RSCP|RSCPD|SDAP|AM|UM|TM)\b"
)


def _safe_lower_first(text: str) -> str:
    """Lowercases sentence start ONLY if it does not begin with a technical acronym."""
    if not text or _PRESERVE_UPPER_RE.match(text):
        return text
    if len(text) >= 2 and text[0].isupper() and text[1].isupper():
        return text
    return text[0].lower() + text[1:]


def _clone_attrs(attrs: Optional[ClaimAttributes], **overrides) -> Optional[ClaimAttributes]:
    if attrs is None:
        return None
    return attrs.model_copy(update=overrides)


def _fix_mutated_attrs_and_release(item: StressTestItem, orig_attrs: Optional[ClaimAttributes]) -> StressTestItem:
    """Ensures mutated items carry accurately updated attributes (never stale parent values)."""
    mt = item.mutation_type
    txt = item.claim_text
    updates: Dict[str, object] = {}

    if mt == MutationType.EQUIVALENT_CONVERSION and orig_attrs:
        m = re.search(r"\b(\d+(?:\.\d+)?)\s*(ms|bits)\b", txt)
        if m:
            num = float(m.group(1))
            val = int(num) if num.is_integer() else num
            updates["attributes"] = _clone_attrs(orig_attrs, value=val, unit=m.group(2))
            updates["notes"] = f"{item.notes} [attr delta: {orig_attrs.value} {orig_attrs.unit} -> {val} {m.group(2)}]"
    elif mt == MutationType.NUMERIC_MISMATCH and orig_attrs and isinstance(orig_attrs.value, (int, float)):
        new_v = int(orig_attrs.value) + 2 if float(orig_attrs.value).is_integer() else round(float(orig_attrs.value) * 2, 2)
        updates["attributes"] = _clone_attrs(orig_attrs, value=new_v)
        updates["notes"] = f"{item.notes} [attr delta: value {orig_attrs.value} -> {new_v}]"
    elif mt == MutationType.UNIT_MISMATCH and orig_attrs and orig_attrs.unit:
        bad_u = _UNIT_SWAPS.get(orig_attrs.unit.strip().lower(), orig_attrs.unit)
        updates["attributes"] = _clone_attrs(orig_attrs, unit=bad_u)
        updates["notes"] = f"{item.notes} [attr delta: unit {orig_attrs.unit} -> {bad_u}]"
    elif mt == MutationType.MODALITY_WEAKENING and orig_attrs:
        updates["attributes"] = _clone_attrs(orig_attrs, modality="may")
        updates["notes"] = f"{item.notes} [attr delta: modality {orig_attrs.modality} -> may]"
    elif mt == MutationType.MODALITY_MISMATCH and orig_attrs:
        updates["attributes"] = _clone_attrs(orig_attrs, modality="shall")
        updates["notes"] = f"{item.notes} [attr delta: modality {orig_attrs.modality} -> shall]"
    elif mt == MutationType.NEGATION_MISMATCH and orig_attrs:
        updates["attributes"] = _clone_attrs(orig_attrs, modality="shall not")
        updates["notes"] = f"{item.notes} [attr delta: modality {orig_attrs.modality} -> shall not]"
    elif mt == MutationType.ENTITY_MISMATCH and orig_attrs:
        updates["attributes"] = _clone_attrs(orig_attrs, entity="gNB")
        updates["notes"] = f"{item.notes} [attr delta: entity {orig_attrs.entity} -> gNB]"
    elif mt == MutationType.PARAMETER_MISMATCH and orig_attrs:
        tm = re.search(r"\b(T39[89])\b", txt)
        new_p = tm.group(1) if tm else "mutated_parameter"
        updates["attributes"] = _clone_attrs(orig_attrs, parameter=new_p)
        updates["notes"] = f"{item.notes} [attr delta: parameter {orig_attrs.parameter} -> {new_p}]"
    elif mt == MutationType.CONDITION_OMISSION and orig_attrs:
        updates["attributes"] = _clone_attrs(orig_attrs, condition=None)
        updates["notes"] = f"{item.notes} [attr delta: condition omitted -> null]"
    elif mt == MutationType.RANGE_BOUNDARY_MISMATCH and orig_attrs:
        updates["attributes"] = None
        updates["notes"] = f"{item.notes} [attr delta: boundary mutated relative to parent parameter={orig_attrs.parameter}]"
    elif mt == MutationType.INEQUALITY_DIRECTION_MISMATCH and orig_attrs:
        updates["attributes"] = None
        updates["notes"] = f"{item.notes} [attr delta: inequality direction mutated relative to parent]"
    elif mt == MutationType.ELSE_BRANCH_SWAP and orig_attrs:
        updates["attributes"] = None
        updates["notes"] = f"{item.notes} [attr delta: conditional branch inverted relative to parent]"
    elif mt == MutationType.RELEASE_MISMATCH:
        # Reassess against actual evidence: Q-010_C3 in Rel-17 clears VarRLF-Report unconditionally,
        # without mentioning fast MCG recovery -> not_stated rather than contradicted.
        if item.stress_id == "ST_Q010_Q-010_C3_REL":
            updates["expected_verification"] = GoldClaimSupport.NOT_STATED
            updates["notes"] = (
                f"{item.notes} [reassessed: Rel-17 passage clears VarRLF-Report without mentioning "
                "fast MCG recovery condition -> not_stated rather than contradicted]"
            )
        if orig_attrs and orig_attrs.condition and "Rel-1" in orig_attrs.condition:
            swapped_c = orig_attrs.condition.replace("Rel-17", "__R18__").replace("Rel-18", "Rel-17").replace("__R18__", "Rel-18")
            updates["attributes"] = _clone_attrs(orig_attrs, condition=swapped_c)
        else:
            updates["attributes"] = None

    return item.model_copy(update=updates) if updates else item


def _augment_item_mutations(parent: BenchmarkItem, existing: List[StressTestItem]) -> List[StressTestItem]:
    extra: List[StressTestItem] = []
    ev_by_id = {e.evidence_id: e for e in parent.evidence}
    existing_ids = {x.stress_id for x in existing}

    for gc in parent.gold_claims:
        if gc.support_label not in {GoldClaimSupport.ENTAILED, GoldClaimSupport.SUPPORTED}:
            continue
        mapped_ev = [ev_by_id[eid] for eid in gc.evidence_ids if eid in ev_by_id] or list(parent.evidence)
        prefix = f"ST_{parent.question_id.replace('-', '')}_{gc.claim_id}"
        attrs = gc.attributes

        # UNIT_MISMATCH
        if attrs and isinstance(attrs.value, (int, float)) and attrs.unit:
            u_low = attrs.unit.strip().lower()
            v_str = str(int(attrs.value) if float(attrs.value).is_integer() else attrs.value)
            pat = re.compile(rf"\b{re.escape(v_str)}\s*{re.escape(attrs.unit)}\b", re.IGNORECASE)
            if u_low in _UNIT_SWAPS and pat.search(gc.text):
                bad_u = _UNIT_SWAPS[u_low]
                sid = f"{prefix}_UNIT"
                if sid not in existing_ids:
                    extra.append(make_stress_item(sid, parent, gc.claim_id, MutationType.UNIT_MISMATCH,
                                                  pat.sub(f"{v_str} {bad_u}", gc.text, count=1),
                                                  GoldClaimSupport.CONTRADICTED, mapped_ev, attrs,
                                                  f"Unit mismatch mutation: {attrs.unit} -> {bad_u} (value kept at {v_str})."))

        # RANGE_BOUNDARY_MISMATCH / INEQUALITY_DIRECTION_MISMATCH
        if "<=" in gc.text:
            if f"{prefix}_INEQ" not in existing_ids:
                extra.append(make_stress_item(f"{prefix}_INEQ", parent, gc.claim_id, MutationType.INEQUALITY_DIRECTION_MISMATCH,
                                              gc.text.replace("<=", ">=", 1), GoldClaimSupport.CONTRADICTED, mapped_ev, attrs,
                                              "Inequality direction reversed: '<=' -> '>='."))
            if f"{prefix}_BND" not in existing_ids:
                extra.append(make_stress_item(f"{prefix}_BND", parent, gc.claim_id, MutationType.RANGE_BOUNDARY_MISMATCH,
                                              gc.text.replace("<=", "<", 1), GoldClaimSupport.CONTRADICTED, mapped_ev, attrs,
                                              "Boundary inclusivity altered: '<=' -> strict '<'."))
        elif re.search(r"\bmaximum\b", gc.text, re.IGNORECASE):
            if f"{prefix}_BND_MIN" not in existing_ids:
                extra.append(make_stress_item(f"{prefix}_BND_MIN", parent, gc.claim_id, MutationType.RANGE_BOUNDARY_MISMATCH,
                                              re.sub(r"\bmaximum\b", "minimum", gc.text, count=1, flags=re.IGNORECASE),
                                              GoldClaimSupport.CONTRADICTED, mapped_ev, attrs,
                                              "Extremum boundary flipped: 'maximum' -> 'minimum'."))
        elif re.search(r"\bminimum\b", gc.text, re.IGNORECASE):
            if f"{prefix}_BND_MAX" not in existing_ids:
                extra.append(make_stress_item(f"{prefix}_BND_MAX", parent, gc.claim_id, MutationType.RANGE_BOUNDARY_MISMATCH,
                                              re.sub(r"\bminimum\b", "maximum", gc.text, count=1, flags=re.IGNORECASE),
                                              GoldClaimSupport.CONTRADICTED, mapped_ev, attrs,
                                              "Extremum boundary flipped: 'minimum' -> 'maximum'."))

        # PARAMETER_MISMATCH
        t_m = re.search(r"\b(T\d{3})\b", gc.text)
        if t_m and f"{prefix}_PARAM" not in existing_ids:
            orig_t = t_m.group(1)
            alt_t = "T399" if orig_t != "T399" else "T398"
            extra.append(make_stress_item(f"{prefix}_PARAM", parent, gc.claim_id, MutationType.PARAMETER_MISMATCH,
                                          re.sub(rf"\b{orig_t}\b", alt_t, gc.text, count=1),
                                          GoldClaimSupport.CONTRADICTED, mapped_ev, attrs,
                                          f"Timer parameter substituted: {orig_t} -> {alt_t}."))

        # MODALITY_MISMATCH (authentic strengthening: may/should -> shall)
        if re.search(r"\b(?:may|should)\b(?!\s+not\b)", gc.text, re.IGNORECASE) and f"{prefix}_MOD_STR" not in existing_ids:
            extra.append(make_stress_item(f"{prefix}_MOD_STR", parent, gc.claim_id, MutationType.MODALITY_MISMATCH,
                                          re.sub(r"\b(?:may|should)\b", "shall", gc.text, count=1, flags=re.IGNORECASE),
                                          GoldClaimSupport.CONTRADICTED, mapped_ev, attrs,
                                          "Normative strengthening mutation: 'may'/'should' -> mandatory 'shall' (unsupported obligation)."))

        # CONDITION_OMISSION
        m_cond = re.match(r"^(?:For [^,]+,\s+)?(?:if|when)\s+[^,]+,\s+(.+)$", gc.text, re.IGNORECASE)
        if m_cond and f"{prefix}_COND_OMIT" not in existing_ids:
            omitted_txt = m_cond.group(1).strip()
            omitted_txt = omitted_txt[0].upper() + omitted_txt[1:]
            extra.append(make_stress_item(f"{prefix}_COND_OMIT", parent, gc.claim_id, MutationType.CONDITION_OMISSION,
                                          omitted_txt, GoldClaimSupport.PARTIALLY_SUPPORTED, mapped_ev, attrs,
                                          "Conditional antecedent omitted (unsupported generalization; logical entailment lost)."))

        # ELSE_BRANCH_SWAP
        if "is not supported" in gc.text and f"{prefix}_ELSE" not in existing_ids:
            extra.append(make_stress_item(f"{prefix}_ELSE", parent, gc.claim_id, MutationType.ELSE_BRANCH_SWAP,
                                          gc.text.replace("is not supported", "is supported", 1),
                                          GoldClaimSupport.CONTRADICTED, mapped_ev, attrs,
                                          "Else-branch condition flipped: 'is not supported' -> 'is supported'."))
        elif "not running" in gc.text and f"{prefix}_ELSE_RUN" not in existing_ids:
            extra.append(make_stress_item(f"{prefix}_ELSE_RUN", parent, gc.claim_id, MutationType.ELSE_BRANCH_SWAP,
                                          gc.text.replace("not running", "running", 1),
                                          GoldClaimSupport.CONTRADICTED, mapped_ev, attrs,
                                          "Branch condition flipped: 'not running' -> 'running'."))
        elif "is set to 1" in gc.text and "is set to 0" in gc.text and f"{prefix}_ELSE_BIT" not in existing_ids:
            swapped = gc.text.replace("is set to 1", "__TMP__").replace("is set to 0", "is set to 1").replace("__TMP__", "is set to 0")
            extra.append(make_stress_item(f"{prefix}_ELSE_BIT", parent, gc.claim_id, MutationType.ELSE_BRANCH_SWAP,
                                          swapped, GoldClaimSupport.CONTRADICTED, mapped_ev, attrs,
                                          "Binary branch selector swapped (1 <-> 0)."))

        # Safe descriptive paraphrase (acronym-preserving!)
        if not re.search(r"\b(?:shall|when)\b", gc.text, re.IGNORECASE) and "is " in gc.text:
            sid_p2 = f"{prefix}_PARA_DESC"
            if sid_p2 not in existing_ids and not any(x.stress_id.startswith(f"{prefix}_PARA") for x in existing):
                para2 = re.sub(r"\bmaximum\b", "upper-limit", gc.text, count=1, flags=re.IGNORECASE)
                if para2 == gc.text:
                    para2 = "Per the cited specification passage, " + _safe_lower_first(gc.text)
                extra.append(make_stress_item(sid_p2, parent, gc.claim_id, MutationType.PARAPHRASE,
                                              para2, GoldClaimSupport.ENTAILED, mapped_ev, attrs,
                                              "Valid descriptive paraphrase baseline (acronym casing preserved)."))

    return extra


def main() -> None:
    p10 = load_benchmark_jsonl(str(REPO_ROOT / "research" / "data" / "questions" / "natural_questions_pilot10.jsonl"))
    b20 = load_benchmark_jsonl(str(REPO_ROOT / "research" / "data" / "questions" / "natural_questions_batch20.jsonl"))
    b30 = load_benchmark_jsonl(str(REPO_ROOT / "research" / "data" / "questions" / "natural_questions_batch30.jsonl"))
    all60 = p10 + b20 + b30
    by_id = {it.question_id: it for it in all60}

    orig_attr_map = {gc.claim_id: gc.attributes for it in all60 for gc in it.gold_claims}
    corrections_log: List[str] = []

    raw_items: List[StressTestItem] = []
    for qid in PARENT_IDS:
        parent = by_id[qid]
        base = generate_candidate_mutations_for_item(parent)
        aug = _augment_item_mutations(parent, base)
        raw_items.extend(base)
        raw_items.extend(aug)

    dedup: List[StressTestItem] = []
    seen_ids = set()
    seen_texts_by_key = set()
    removed_malformed = 0
    removed_dups = 0

    for it in raw_items:
        if it.stress_id in seen_ids:
            continue
        # Fix 1: drop malformed dual-release release_mismatch (e.g., ST_Q029_Q-029_C1_REL)
        if it.mutation_type == MutationType.RELEASE_MISMATCH:
            t = it.claim_text
            if ("Rel-18" in t and t.count("Rel-18") >= 2 and "Rel-17" not in t) or (
                "Rel-17" in t and t.count("Rel-17") >= 2 and "Rel-18" not in t
            ):
                removed_malformed += 1
                corrections_log.append(f"Removed malformed dual-release mutation `{it.stress_id}`: `{t[:90]}...`")
                continue

        # Fix 4: deduplicate exact repeated claim_text across Q-001_C2 and Q-008_C2 (keep Q-001_C2)
        dedup_key = (it.split.value, it.mutation_type.value, it.claim_text.strip())
        if dedup_key in seen_texts_by_key:
            removed_dups += 1
            corrections_log.append(
                f"Removed duplicate claim_text `{it.stress_id}` (shared ts38.323_cl4.3.1 content already covered by earlier parent)."
            )
            continue

        # Fix 2 & 3: update mutated attributes & reassess release_mismatch label
        fixed = _fix_mutated_attrs_and_release(it, orig_attr_map.get(it.original_claim_id))
        seen_ids.add(fixed.stress_id)
        seen_texts_by_key.add(dedup_key)
        dedup.append(fixed)

    # Assert zero malformed dual-release & zero exact duplicate claim texts remain
    assert all(
        not (
            x.mutation_type == MutationType.RELEASE_MISMATCH
            and ((x.claim_text.count("Rel-18") >= 2 and "Rel-17" not in x.claim_text) or (x.claim_text.count("Rel-17") >= 2 and "Rel-18" not in x.claim_text))
        )
        for x in dedup
    )
    assert all("dL DCCH" not in x.claim_text for x in dedup)
    assert len({(x.split.value, x.mutation_type.value, x.claim_text.strip()) for x in dedup}) == len(dedup)
    assert all(x.annotation_status == AnnotationStatus.DRAFT_UNVERIFIED for x in dedup)

    val = validate_stress_test_dataset(dedup, all60)
    assert val["valid"], val["errors"]

    jsonl_out = REPO_ROOT / "research" / "data" / "questions" / "controlled_stress_tests_draft.jsonl"
    with open(jsonl_out, "w", encoding="utf-8") as f:
        for it in dedup:
            f.write(json.dumps(it.model_dump(mode="json"), ensure_ascii=False) + "\n")

    by_label = Counter(it.expected_verification.value for it in dedup)
    by_mut = Counter(it.mutation_type.value for it in dedup)
    by_split = Counter(it.split.value for it in dedup)
    by_grp = Counter(it.source_group for it in dedup)
    by_clause = Counter((it.ts_number, it.source_clause_id) for it in dedup)
    pos_cnt = by_label.get("entailed", 0)
    neg_cnt = len(dedup) - pos_cnt

    # Distribution summary
    sum_lines = [
        "# Controlled Stress-Test Benchmark Distribution Summary (Corrected, `draft_unverified`)",
        "",
        f"- **Total cases:** **`{len(dedup)}`** across **`{len(PARENT_IDS)}`** parent questions (`{len(by_grp)}` independent source groups).",
        f"- **Class balance:** **`{pos_cnt}` supported (`entailed`, `{pos_cnt/len(dedup)*100:.1f}%`)** vs **`{neg_cnt}` non-entailed (`{neg_cnt/len(dedup)*100:.1f}%`: `contradicted={by_label['contradicted']}`, `partially_supported={by_label['partially_supported']}`, `not_stated={by_label['not_stated']}`)**.",
        f"- **Validation (`validate_stress_test_dataset`):** `valid={val['valid']}`, `errors={len(val['errors'])}`.",
        f"- **Corrections applied:** Removed `{removed_malformed}` malformed dual-release item (`ST_Q029_Q-029_C1_REL`), `{removed_dups}` duplicate claim texts (`Q-008_C2` vs `Q-001_C2`), reassessed `ST_Q010_Q-010_C3_REL` → `not_stated`, fixed `'dL DCCH'` acronym casing, updated mutated `attributes` (never stale parent values), and added `may→shall` strengthening items (`modality_mismatch={by_mut['modality_mismatch']}`).",
        "- **Inference-leakage check:** Verification only receives `(claim_text, evidence, question_context)`; `attributes`, `expected_verification`, `mutation_type`, `notes`, and parent gold answers are strictly evaluation-only.",
        "- **Status:** All items remain **`draft_unverified`**. **Do NOT execute evaluation until human review completes.**",
        "",
        "## By Split",
        "| Split | Count |",
        "|---|---:|",
    ] + [f"| `{k}` | `{v}` |" for k, v in sorted(by_split.items())] + [
        "",
        "## By Mutation Type",
        "| Mutation Type | Count | Typical Label |",
        "|---|---:|---|",
    ] + [f"| `{k}` | `{v}` | `{sorted({x.expected_verification.value for x in dedup if x.mutation_type.value == k})}` |" for k, v in sorted(by_mut.items())] + [
        "",
        "## By Independent Source Group",
        "| Source Group | Count |",
        "|---|---:|",
    ] + [f"| `{k}` | `{v}` |" for k, v in sorted(by_grp.items())] + [
        "",
        "## By Source Clause (`TS`, `clause_id`)",
        "| Spec & Clause | Count |",
        "|---|---:|",
    ] + [f"| `TS {k[0]}` cl.`{k[1]}` | `{v}` |" for k, v in sorted(by_clause.items(), key=lambda kv: (str(kv[0][0]), str(kv[0][1])))]

    sum_out = REPO_ROOT / "research" / "data" / "gold_labels" / "stress_test_distribution_summary.md"
    sum_out.write_text("\n".join(sum_lines) + "\n", encoding="utf-8")

    # Correction report
    rep_lines = [
        "# Controlled Stress-Test Correction Report (`Part C`)",
        "",
        f"- **Previous draft:** `170` items (`0` `modality_mismatch` strengthening, `1` malformed dual-release item, `6` duplicate `Q-008_C2`/`Q-001_C2` texts, `'dL DCCH'` typo, stale parent attributes on mutations).",
        f"- **Corrected draft:** **`{len(dedup)}` `draft_unverified` items** (`{pos_cnt}` `entailed` / `{neg_cnt}` non-entailed; `{by_mut['modality_mismatch']}` `modality_mismatch` strengthening items).",
        "- **Zero malformed dual-release items, zero `'dL DCCH'` casing bugs, zero duplicate `(split, mutation_type, claim_text)` tuples.**",
        "",
        "## Specific Changes",
        "",
    ] + [f"- {ln}" for ln in corrections_log] + [
        "- Reassessed `ST_Q010_Q-010_C3_REL`: `contradicted` -> `not_stated` (Rel-17 clears `VarRLF-Report` without mentioning fast MCG recovery).",
        "- Updated mutated `attributes` across numeric/unit/modality/negation/entity/parameter/condition/release mutations (`original -> mutated` delta logged in `notes`; `None` for structural boundary/inequality/else-swap mutations).",
        "- Added parents `Q-042`, `Q-048`, `Q-051`, `Q-052` providing authentic `may -> shall` `modality_mismatch` strengthening items.",
        "- Preserved strict distinction between logical entailment (`entailed`), technical fidelity loss (`partially_supported`: `modality_weakening`, `condition_omission`), missing/unmentioned release scope (`not_stated`), and genuine contradiction (`contradicted`).",
    ]
    rep_out = REPO_ROOT / "research" / "data" / "gold_labels" / "stress_test_correction_report.md"
    rep_out.write_text("\n".join(rep_lines) + "\n", encoding="utf-8")

    # Annotation package (zero verifier predictions)
    pkg_lines = [
        f"# Controlled Stress-Test Manual Review Package (Corrected, `{len(dedup)}` Cases, `draft_unverified`)",
        "",
        "> **Review Rule:** All items below are **`draft_unverified`**. Zero verifier predictions are included. Verify whether each mutation preserves `entailed` equivalence, represents `partially_supported` fidelity loss, `not_stated` unmentioned scope, or `contradicted` factual error.",
        "",
        "---",
        "",
    ]
    for it in dedup:
        pkg_lines.extend([
            f"## `{it.stress_id}` (`{it.mutation_type.value}` | `{it.split.value}` | parent `{it.original_question_id}` / `{it.original_claim_id}`)",
            f"- **Draft Label:** `{it.expected_verification.value}` | **Source Group:** `{it.source_group}` | **Spec/Rel/Clause:** `TS {it.ts_number}` / `{it.release_version}` / `cl.{it.source_clause_id}`",
            f"- **Claim Text:** {it.claim_text}",
            f"- **Eval-Only Mutated Attributes:** `{it.attributes.model_dump() if it.attributes else None}`",
            f"- **Notes:** {it.notes}",
            "- **Verbatim Evidence:**",
        ])
        for ev in it.evidence:
            pkg_lines.append(f"  - `{ev.evidence_id}` (`TS {ev.ts_number}`, `{ev.release_version}`, `cl.{ev.clause_id}`):")
            pkg_lines.append("    ```text")
            for tln in ev.text.strip().splitlines():
                pkg_lines.append(f"    {tln}")
            pkg_lines.append("    ```")
        pkg_lines.append("- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by=\"pragyan\"`")
        pkg_lines.append("")
    pkg_out = REPO_ROOT / "stress_test_annotation_package.md"
    pkg_out.write_text("\n".join(pkg_lines), encoding="utf-8")

    print(f"Corrected stress-test count: {len(dedup)} (removed {removed_malformed} malformed, {removed_dups} duplicate)")
    print("Splits:", dict(by_split))
    print("Labels:", dict(by_label))
    print("Mutations:", dict(by_mut))
    print("Validation:", val)


if __name__ == "__main__":
    main()
