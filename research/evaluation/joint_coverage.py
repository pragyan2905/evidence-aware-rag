"""
Supplementary Joint Gold-Claim Coverage Metric (Evaluation-Only).

Awards coverage for a compound gold claim `g` if and only if at least one
human-annotated minimal sufficient constituent set `S` of generated claim IDs
is *jointly*:
  - retained in the final response (`predicted_decision != ABSTAIN`),
  - predicted/retained as supported (`predicted_supported == True`), and
  - factually/evidentially supported (`gold_supported == True` and
    `gold_factually_correct is not False`).

Design guarantees:
  - Kept strictly separate from the existing strict 1-to-1 `essential_gold_match`
    / `answer_completeness_recall` metric (never replaces or alters it).
  - Never passed into `research/verification/*` (evaluation-only artifact).
  - Citation correctness (`gold_citation_supported`) is tracked separately and
    does NOT penalize joint factual completeness (e.g., Q-016 {C4, C5}).
  - Duplicate claim IDs or duplicate claim records are deduplicated so repeats
    cannot substitute for a missing constituent or inflate scores above 1.0.
"""

import json
from typing import Any, Dict, List, Optional, Sequence
from pydantic import BaseModel, Field, model_validator

from research.data.benchmark_schema import _DISALLOWED_ANNOTATORS, AnnotationStatus
from research.evaluation.metrics import EvaluatedQueryRecord
from research.verification.schemas import DecisionType


class GoldClaimCoverageEntry(BaseModel):
    """Human-annotated sufficient constituent sets for one gold claim."""

    gold_claim_id: str
    sufficient_claim_sets: List[List[str]] = Field(
        default_factory=list,
        description="List of minimal sufficient sets of generated claim_ids; empty means uncovered.",
    )
    notes: str = ""


class JointCoverageMappingFile(BaseModel):
    """Evaluation-only artifact mapping gold claims to sufficient generated-claim sets."""

    split: str
    annotation_status: AnnotationStatus = AnnotationStatus.DRAFT_UNVERIFIED
    annotated_by: str = "pending_human_verification"
    provenance_notes: str = ""
    questions: Dict[str, List[GoldClaimCoverageEntry]] = Field(default_factory=dict)

    @model_validator(mode="after")
    def validate_annotator(self) -> "JointCoverageMappingFile":
        clean = self.annotated_by.strip()
        if not clean or clean.lower() in _DISALLOWED_ANNOTATORS:
            raise ValueError(
                f"annotated_by={self.annotated_by!r} is invalid; joint-coverage mappings must be human-reviewed."
            )
        if self.annotation_status == AnnotationStatus.VERIFIED and clean.lower() in {
            "unverified",
            "pending",
            "draft",
            "pending_human_verification",
        }:
            raise ValueError(
                f"Cannot mark JointCoverageMappingFile 'verified' with placeholder annotated_by={self.annotated_by!r}."
            )
        return self


def load_joint_coverage_mapping(
    path: str,
    require_verified: bool = True,
) -> JointCoverageMappingFile:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    parsed = JointCoverageMappingFile.model_validate(data)
    if require_verified and parsed.annotation_status != AnnotationStatus.VERIFIED:
        raise ValueError(
            f"Joint coverage mapping {path!r} has status {parsed.annotation_status.value!r}; "
            "verified mappings are required when require_verified=True."
        )
    return parsed


def compute_joint_gold_claim_coverage(
    records: Sequence[EvaluatedQueryRecord],
    coverage_mapping: Dict[str, List[GoldClaimCoverageEntry]],
) -> Dict[str, Any]:
    """
    Computes supplementary micro- and macro-averaged joint gold-claim coverage
    over any system configuration's `EvaluatedQueryRecord` list (E0-E5, E4_unscoped).
    """
    total_gold = 0
    covered_gold = 0
    per_question_rates: List[float] = []
    per_question: Dict[str, Any] = {}

    for rec in records:
        entries = coverage_mapping.get(rec.query_id)
        if not entries:
            continue

        # Deduplicate generated claim records conservatively: if a duplicate claim_id
        # ever appears with conflicting support states, require ALL occurrences of that
        # claim_id to be supported before treating the claim_id as retained & supported.
        retained_supported: set[str] = set()
        if rec.predicted_decision != DecisionType.ABSTAIN:
            retained_filter = set(rec.retained_claim_ids) if rec.retained_claim_ids is not None else None
            by_cid: Dict[str, List[bool]] = {}
            for cl in rec.claims:
                is_retained = (
                    (cl.claim_id in retained_filter)
                    if retained_filter is not None
                    else bool(cl.predicted_supported)
                )
                is_ok = (
                    is_retained
                    and bool(cl.gold_supported)
                    and (cl.gold_factually_correct is not False)
                )
                by_cid.setdefault(cl.claim_id, []).append(is_ok)
            retained_supported = {cid for cid, flags in by_cid.items() if flags and all(flags)}

        q_covered = 0
        q_details: Dict[str, Dict[str, Any]] = {}
        seen_gold_ids: set[str] = set()
        for entry in entries:
            # Guard against duplicate gold_claim_id entries inflating numerator/denominator
            if entry.gold_claim_id in seen_gold_ids:
                continue
            seen_gold_ids.add(entry.gold_claim_id)

            matched_set: Optional[List[str]] = None
            for cand in entry.sufficient_claim_sets:
                uniq_cand = sorted(set(cand))
                if uniq_cand and all(cid in retained_supported for cid in uniq_cand):
                    matched_set = uniq_cand
                    break

            is_cov = matched_set is not None
            if is_cov:
                q_covered += 1
            q_details[entry.gold_claim_id] = {
                "covered": is_cov,
                "matched_constituent_set": matched_set,
                "sufficient_claim_sets": entry.sufficient_claim_sets,
            }

        q_total = len(seen_gold_ids)
        q_rate = round(q_covered / q_total, 4) if q_total > 0 else 0.0
        total_gold += q_total
        covered_gold += q_covered
        per_question_rates.append(q_rate)
        per_question[rec.query_id] = {
            "decision": rec.predicted_decision.value,
            "covered_gold_claims": q_covered,
            "total_gold_claims": q_total,
            "joint_coverage_rate": q_rate,
            "gold_claims": q_details,
        }

    micro = round(covered_gold / total_gold, 4) if total_gold > 0 else None
    macro = (
        round(sum(per_question_rates) / len(per_question_rates), 4)
        if per_question_rates
        else None
    )
    return {
        "queries_evaluated": len(per_question),
        "total_gold_claims": total_gold,
        "covered_gold_claims": covered_gold,
        "micro_joint_coverage": micro,
        "macro_joint_coverage": macro,
        "per_question": per_question,
    }
