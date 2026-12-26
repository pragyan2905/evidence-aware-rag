"""
Controlled Stress-Test Benchmark Generator & Split-Isolation Tooling.

Constructs balanced controlled paraphrase/conversion items alongside near-miss
technical mutations, grouped strictly by their parent `(question_id, source_group, split)`:
  Positive (`entailed`):
    - Original verified claims (`none`)
    - Valid normative/conditional paraphrases (`paraphrase`)
    - Equivalent unit conversions (`equivalent_conversion`)
  Negative (`partially_supported` / `contradicted` / `not_stated`):
    - Modality weakening (`shall` -> `may`, labeled `partially_supported`)
    - Negation polarity reversal (`negation_mismatch`)
    - Numeric/unit/range/inequality/entity/condition/release mutations (`contradicted` / `not_stated`)

All generated items ALWAYS start as `annotation_status="draft_unverified"` and
`verified_by="pending_human_verification"` until an annotator reviews them.
"""

import re
from typing import Dict, List, Optional, Sequence

from research.data.benchmark_schema import (
    AnnotationStatus,
    BenchmarkItem,
    ClaimAttributes,
    EvidencePassage,
    GoldClaimSupport,
    MutationType,
    StressTestItem,
)

# Mutation plan specification (target ~105-140 balanced controlled stress cases)
STRESS_TEST_PLAN: Dict[str, object] = {
    "target_total_cases": "105-140 (aiming for ~40-50% entailed positive vs ~50-60% negative/weakened)",
    "target_parent_clauses": "15-20 (calibration + test; grouped strictly by parent split & source_group)",
    "variants_per_clause": "6-8 (2-3 supported baseline/paraphrase/conversion + 4-5 near-miss errors/weakening)",
    "categories": [
        "original_supported_baseline",
        "paraphrase_and_conditional_reformulation",
        "equivalent_unit_conversion",
        "entity_and_parameter_substitution",
        "numeric_value_and_unit_mismatch",
        "range_and_inequality_boundary",
        "normative_modality_swap_and_weakening",
        "negation_polarity_reversal",
        "conditional_scope_omission_and_else_swap",
        "release_attribution_swap",
    ],
}


def make_stress_item(
    stress_id: str,
    parent: BenchmarkItem,
    original_claim_id: str,
    mutation_type: MutationType,
    claim_text: str,
    expected_verification: GoldClaimSupport,
    evidence: Optional[Sequence[EvidencePassage]] = None,
    attributes: Optional[ClaimAttributes] = None,
    notes: str = "",
) -> StressTestItem:
    """
    Constructs one StressTestItem strictly inheriting its parent's split and
    source_group to guarantee zero cross-split leakage.
    """
    ev_list = list(evidence) if evidence is not None else list(parent.evidence)
    return StressTestItem(
        stress_id=stress_id,
        original_question_id=parent.question_id,
        original_claim_id=original_claim_id,
        mutation_type=mutation_type,
        claim_text=claim_text,
        evidence=ev_list,
        expected_verification=expected_verification,
        split=parent.split,
        source_group=parent.source_group or parent.question_id,
        ts_number=parent.source_specs[0] if parent.source_specs else None,
        release_version=parent.relevant_releases[0] if parent.relevant_releases else None,
        source_clause_id=parent.gold_clause_ids[0] if parent.gold_clause_ids else None,
        attributes=attributes,
        question_context=parent.question,
        stress_test=True,
        annotation_status=AnnotationStatus.DRAFT_UNVERIFIED,
        verified_by="pending_human_verification",
        notes=notes,
    )


def generate_candidate_mutations_for_item(parent: BenchmarkItem) -> List[StressTestItem]:
    """
    Proposes deterministic, balanced controlled stress-test candidates from one
    parent BenchmarkItem (including positive originals, valid paraphrases,
    equivalent conversions, specificity weakening, and near-miss contradictions).
    Every item stays `draft_unverified` for human review.
    """
    candidates: List[StressTestItem] = []
    ev_by_id = {e.evidence_id: e for e in parent.evidence}

    for gc in parent.gold_claims:
        if gc.support_label not in {GoldClaimSupport.ENTAILED, GoldClaimSupport.SUPPORTED}:
            continue
        mapped_ev = [ev_by_id[eid] for eid in gc.evidence_ids if eid in ev_by_id] or list(parent.evidence)
        prefix = f"ST_{parent.question_id.replace('-', '')}_{gc.claim_id}"
        attrs = gc.attributes

        # Positive 1: Original unmodified verified claim (false-rejection baseline)
        candidates.append(
            make_stress_item(
                stress_id=f"{prefix}_ORIG",
                parent=parent,
                original_claim_id=gc.claim_id,
                mutation_type=MutationType.NONE,
                claim_text=gc.text,
                expected_verification=GoldClaimSupport.ENTAILED,
                evidence=mapped_ev,
                attributes=attrs,
                notes="Original unmodified supported claim baseline.",
            )
        )

        # Positive 2: Valid paraphrase ('shall' -> 'must' OR 'when ' -> 'provided that ')
        if re.search(r"\bshall\b(?!\s+not\b)", gc.text, re.IGNORECASE):
            para_txt = re.sub(r"\bshall\b", "must", gc.text, count=1, flags=re.IGNORECASE)
            candidates.append(
                make_stress_item(
                    stress_id=f"{prefix}_PARA_MOD",
                    parent=parent,
                    original_claim_id=gc.claim_id,
                    mutation_type=MutationType.PARAPHRASE,
                    claim_text=para_txt,
                    expected_verification=GoldClaimSupport.ENTAILED,
                    evidence=mapped_ev,
                    attributes=attrs,
                    notes="Valid normative paraphrase: 'shall' -> 'must'.",
                )
            )
        elif re.search(r"\bwhen\s+", gc.text, re.IGNORECASE):
            para_txt = re.sub(r"\bwhen\s+", "provided that ", gc.text, count=1, flags=re.IGNORECASE)
            candidates.append(
                make_stress_item(
                    stress_id=f"{prefix}_PARA_COND",
                    parent=parent,
                    original_claim_id=gc.claim_id,
                    mutation_type=MutationType.PARAPHRASE,
                    claim_text=para_txt,
                    expected_verification=GoldClaimSupport.ENTAILED,
                    evidence=mapped_ev,
                    attributes=attrs,
                    notes="Valid conditional reformulation: 'when' -> 'provided that'.",
                )
            )

        # Positive 3: Equivalent unit conversion when simple seconds <-> ms or bytes <-> bits applies
        if attrs and isinstance(attrs.value, (int, float)) and attrs.unit:
            u_low = attrs.unit.strip().lower()
            v_str = str(int(attrs.value) if float(attrs.value).is_integer() else attrs.value)
            pat = re.compile(rf"\b{re.escape(v_str)}\s*{re.escape(attrs.unit)}\b", re.IGNORECASE)
            if pat.search(gc.text):
                if u_low in {"s", "sec", "second", "seconds"}:
                    ms_val = int(round(float(attrs.value) * 1000))
                    conv_txt = pat.sub(f"{ms_val} ms", gc.text, count=1)
                    candidates.append(
                        make_stress_item(
                            stress_id=f"{prefix}_CONV_MS",
                            parent=parent,
                            original_claim_id=gc.claim_id,
                            mutation_type=MutationType.EQUIVALENT_CONVERSION,
                            claim_text=conv_txt,
                            expected_verification=GoldClaimSupport.ENTAILED,
                            evidence=mapped_ev,
                            attributes=attrs,
                            notes=f"Equivalent unit conversion: {v_str} {attrs.unit} -> {ms_val} ms.",
                        )
                    )
                elif u_low in {"byte", "bytes"}:
                    bit_val = int(round(float(attrs.value) * 8))
                    conv_txt = pat.sub(f"{bit_val} bits", gc.text, count=1)
                    candidates.append(
                        make_stress_item(
                            stress_id=f"{prefix}_CONV_BITS",
                            parent=parent,
                            original_claim_id=gc.claim_id,
                            mutation_type=MutationType.EQUIVALENT_CONVERSION,
                            claim_text=conv_txt,
                            expected_verification=GoldClaimSupport.ENTAILED,
                            evidence=mapped_ev,
                            attributes=attrs,
                            notes=f"Equivalent unit conversion: {v_str} {attrs.unit} -> {bit_val} bits.",
                        )
                    )

        # Negative 1 & 2: Normative weakening ('shall' -> 'may') and negation reversal ('shall not')
        if re.search(r"\bshall\b(?!\s+not\b)", gc.text, re.IGNORECASE):
            weak_txt = re.sub(r"\bshall\b", "may", gc.text, count=1, flags=re.IGNORECASE)
            candidates.append(
                make_stress_item(
                    stress_id=f"{prefix}_MOD_WEAK",
                    parent=parent,
                    original_claim_id=gc.claim_id,
                    mutation_type=MutationType.MODALITY_WEAKENING,
                    claim_text=weak_txt,
                    expected_verification=GoldClaimSupport.PARTIALLY_SUPPORTED,
                    evidence=mapped_ev,
                    attributes=attrs,
                    notes="Modality weakened from mandatory 'shall' to optional 'may' (specificity loss).",
                )
            )
            neg_txt = re.sub(r"\bshall\b", "shall not", gc.text, count=1, flags=re.IGNORECASE)
            candidates.append(
                make_stress_item(
                    stress_id=f"{prefix}_NEG",
                    parent=parent,
                    original_claim_id=gc.claim_id,
                    mutation_type=MutationType.NEGATION_MISMATCH,
                    claim_text=neg_txt,
                    expected_verification=GoldClaimSupport.CONTRADICTED,
                    evidence=mapped_ev,
                    attributes=attrs,
                    notes="Polarity reversal via 'shall' -> 'shall not'.",
                )
            )

        # Negative 3: Numeric value perturbation
        if attrs and isinstance(attrs.value, (int, float)) and attrs.value > 0:
            old_v = str(int(attrs.value) if float(attrs.value).is_integer() else attrs.value)
            new_v = str(int(attrs.value) + 2 if float(attrs.value).is_integer() else round(float(attrs.value) * 2, 2))
            if re.search(rf"\b{re.escape(old_v)}\b", gc.text):
                num_txt = re.sub(rf"\b{re.escape(old_v)}\b", new_v, gc.text, count=1)
                candidates.append(
                    make_stress_item(
                        stress_id=f"{prefix}_NUM",
                        parent=parent,
                        original_claim_id=gc.claim_id,
                        mutation_type=MutationType.NUMERIC_MISMATCH,
                        claim_text=num_txt,
                        expected_verification=GoldClaimSupport.CONTRADICTED,
                        evidence=mapped_ev,
                        attributes=attrs,
                        notes=f"Near-miss numeric mutation: {old_v} -> {new_v}.",
                    )
                )

        # Negative 4: Entity substitution ('UE' -> 'gNB')
        if re.search(r"\b(?:RedCap\s+UE(?:\s+with\s+\d+\s+Rx\s+branch)?|the\s+UE)\b", gc.text):
            ent_txt = re.sub(
                r"\b(?:RedCap\s+UE(?:\s+with\s+\d+\s+Rx\s+branch)?|UE)\b",
                "gNB",
                gc.text,
                count=1,
            )
            candidates.append(
                make_stress_item(
                    stress_id=f"{prefix}_ENT",
                    parent=parent,
                    original_claim_id=gc.claim_id,
                    mutation_type=MutationType.ENTITY_MISMATCH,
                    claim_text=ent_txt,
                    expected_verification=GoldClaimSupport.CONTRADICTED,
                    evidence=mapped_ev,
                    attributes=attrs,
                    notes="Protocol entity substitution: UE -> gNB.",
                )
            )

        # Negative 5: Release attribution swap
        rel_m = re.search(r"\bRel-(17|18)\b", gc.text)
        if rel_m:
            other_rel = "Rel-18" if rel_m.group(1) == "17" else "Rel-17"
            rel_txt = re.sub(r"\bRel-(?:17|18)\b", other_rel, gc.text, count=1)
            candidates.append(
                make_stress_item(
                    stress_id=f"{prefix}_REL",
                    parent=parent,
                    original_claim_id=gc.claim_id,
                    mutation_type=MutationType.RELEASE_MISMATCH,
                    claim_text=rel_txt,
                    expected_verification=(
                        GoldClaimSupport.CONTRADICTED if parent.version_difference else GoldClaimSupport.NOT_STATED
                    ),
                    evidence=mapped_ev,
                    attributes=attrs,
                    notes=f"Release qualifier swapped to {other_rel} while mapped passage is {rel_m.group(0)}.",
                )
            )

    return candidates
