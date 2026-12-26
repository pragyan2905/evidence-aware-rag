"""
Controlled Stress-Test Benchmark Generator & Split-Isolation Tooling (Part C).

Constructs controlled paraphrase and near-miss technical mutation candidates
grouped strictly by their parent `(question_id, source_group, split)`:
  - Valid paraphrases / equivalent conversions      -> entailed
  - Conservative specificity weakening (`shall`->`may`) -> partially_supported
  - Numeric/unit/range/inequality/entity/modality/negation/condition/release swaps -> contradicted

All generated items ALWAYS start as `annotation_status="draft_unverified"` and
`verified_by="pending_human_verification"` until an annotator reviews them.
Target full benchmark size after natural verification: ~105-140 items (~15-20
parent clauses across `calibration` and `test`, 6-7 controlled variants each).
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

# Mutation plan specification (target ~105-140 controlled stress cases)
STRESS_TEST_PLAN: Dict[str, object] = {
    "target_total_cases": "105-140",
    "target_parent_clauses": "15-20 (calibration + test; grouped strictly by parent split & source_group)",
    "variants_per_clause": "6-7 (at least 1 correct paraphrase/conversion + 5-6 near-miss errors/weakening)",
    "categories": [
        "paraphrase_and_unit_conversion",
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
    Proposes deterministic, auditable candidate stress-test templates from one
    parent BenchmarkItem (covering modality, negation, numeric, unit, entity,
    and release swaps where matching structures appear). Every item stays
    `draft_unverified` for human review before verification.
    """
    candidates: List[StressTestItem] = []
    ev_by_id = {e.evidence_id: e for e in parent.evidence}

    for gc in parent.gold_claims:
        if gc.support_label not in {GoldClaimSupport.ENTAILED, GoldClaimSupport.SUPPORTED}:
            continue
        mapped_ev = [ev_by_id[eid] for eid in gc.evidence_ids if eid in ev_by_id] or list(parent.evidence)
        prefix = f"ST_{parent.question_id.replace('-', '')}_{gc.claim_id}"
        attrs = gc.attributes

        # 1. Normative modality weakening ('shall' -> 'may') preserves logical possibility
        #    while losing mandatory strength -> `partially_supported`, NOT necessarily contradicted!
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
            # 2. Normative negation reversal ('shall' -> 'shall not')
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

        # 3. Numeric value perturbation (when numeric attribute is known)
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

        # 4. Entity substitution ('UE' -> 'gNB')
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

        # 5. Release attribution swap ('Rel-17' -> 'Rel-18' or vice versa when single release claimed)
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
