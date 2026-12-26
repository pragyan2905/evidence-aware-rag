"""
Human-verified benchmark dataset schema, stress-test schema, and leakage/quality validator.

Supports:
  - Structured claim-level technical attributes (entity, parameter, value, unit,
    condition, normative modality) with partial/nullable fields.
  - 5-way claim support labels (entailed, contradicted, not_stated,
    partially_supported, ambiguous) plus legacy aliases for compatibility.
  - Explicit draft_unverified vs. verified annotation gating.
  - Verbatim specification evidence passages and explicit Rel-17 vs. Rel-18
    version-difference tracking (distinguishing release evolution from contradiction).
  - Separate StressTestItem schema for controlled mutation stress tests.
  - Cross-split leakage checks by (spec, clause_id) and shared source_group.
"""

import json
import re
from enum import Enum
from typing import Dict, List, Optional, Sequence, Set, Tuple, Union
from pydantic import BaseModel, Field, model_validator

from research.verification.schemas import DecisionType


class BenchmarkCategory(str, Enum):
    DIRECT_FACTUAL = "direct_factual"
    NUMERIC_PARAMETER = "numeric_parameter"
    ENTITY_RELATIONSHIP = "entity_relationship"
    CONDITIONAL_REQUIREMENT = "conditional_requirement"
    NORMATIVE_MODALITY = "normative_modality"
    MULTI_CLAUSE_REASONING = "multi_clause_reasoning"
    INSUFFICIENT_EVIDENCE = "insufficient_evidence"
    CONTRADICTORY_EVIDENCE = "contradictory_evidence"
    # Legacy aliases retained for backwards compatibility with dev_pilot & unit tests
    MULTI_CLAIM_MULTI_CLAUSE = "multi_claim_multi_clause"
    RELEASE_VERSION_SENSITIVE = "release_version_sensitive"
    ADVERSARIAL_MISLEADING = "adversarial_misleading"


class EvidenceSufficiency(str, Enum):
    SUFFICIENT = "sufficient"
    PARTIAL = "partial"
    INSUFFICIENT = "insufficient"
    CONTRADICTORY = "contradictory"
    AMBIGUOUS = "ambiguous"


class DatasetSplit(str, Enum):
    DEV = "dev"
    CALIBRATION = "calibration"
    TEST = "test"


class GoldClaimSupport(str, Enum):
    ENTAILED = "entailed"
    CONTRADICTED = "contradicted"
    NOT_STATED = "not_stated"
    PARTIALLY_SUPPORTED = "partially_supported"
    AMBIGUOUS = "ambiguous"
    # Legacy aliases retained for backwards compatibility
    SUPPORTED = "supported"
    UNSUPPORTED = "unsupported"


class AnnotationStatus(str, Enum):
    DRAFT_UNVERIFIED = "draft_unverified"
    VERIFIED = "verified"


class MutationType(str, Enum):
    NONE = "none"
    PARAPHRASE = "paraphrase"
    EQUIVALENT_CONVERSION = "equivalent_conversion"
    NUMERIC_MISMATCH = "numeric_mismatch"
    UNIT_MISMATCH = "unit_mismatch"
    RANGE_BOUNDARY_MISMATCH = "range_boundary_mismatch"
    INEQUALITY_DIRECTION_MISMATCH = "inequality_direction_mismatch"
    ENTITY_MISMATCH = "entity_mismatch"
    PARAMETER_MISMATCH = "parameter_mismatch"
    CONDITION_OMISSION = "condition_omission"
    ELSE_BRANCH_SWAP = "else_branch_swap"
    MODALITY_MISMATCH = "modality_mismatch"
    MODALITY_WEAKENING = "modality_weakening"
    NEGATION_MISMATCH = "negation_mismatch"
    RELEASE_MISMATCH = "release_mismatch"


class ClaimAttributes(BaseModel):
    """Nullable structured attributes associated with one atomic technical claim."""

    entity: Optional[str] = None
    parameter: Optional[str] = None
    value: Optional[Union[float, int, str]] = None
    unit: Optional[str] = None
    condition: Optional[str] = None
    modality: Optional[str] = None


class EvidencePassage(BaseModel):
    """Verbatim specification passage anchored to its exact 3GPP metadata."""

    evidence_id: str
    ts_number: str
    release_version: str
    clause_id: str
    chunk_id: Optional[str] = None
    page: Optional[int] = None
    text: str


class GoldClaim(BaseModel):
    claim_id: str
    text: str
    support_label: GoldClaimSupport
    source_clause_id: Optional[str] = None
    release_version: Optional[str] = None
    evidence_ids: List[str] = Field(default_factory=list)
    attributes: Optional[ClaimAttributes] = None


_DISALLOWED_ANNOTATORS = {"llm", "gemini", "gpt", "gpt-4", "claude", "auto", "synthetic"}


class BenchmarkItem(BaseModel):
    question_id: str
    question: str
    expected_answer: str
    source_specs: List[str] = Field(default_factory=list)
    relevant_releases: List[str] = Field(default_factory=list)
    gold_clause_ids: List[str] = Field(default_factory=list)
    evidence: List[EvidencePassage] = Field(default_factory=list)
    gold_claims: List[GoldClaim] = Field(default_factory=list)
    evidence_sufficiency: EvidenceSufficiency
    expected_behavior: DecisionType
    category: BenchmarkCategory
    secondary_tags: List[str] = Field(default_factory=list)
    split: DatasetSplit
    source_group: Optional[str] = Field(
        default=None,
        description="Shared requirement/clause group ID used to prevent split leakage.",
    )
    version_difference: bool = Field(
        default=False,
        description="True when Rel-17 and Rel-18 legitimately differ on the target clause.",
    )
    version_difference_notes: str = ""
    annotation_status: AnnotationStatus = AnnotationStatus.DRAFT_UNVERIFIED
    verified_by: str = Field(..., description="Human annotator identifier (never an LLM).")
    verified_quote: str = Field(
        default="",
        description="Short verbatim anchor quote from the source spec for auditability.",
    )
    notes: str = ""

    @model_validator(mode="after")
    def validate_provenance(self) -> "BenchmarkItem":
        clean = self.verified_by.strip()
        if not clean or clean.lower() in _DISALLOWED_ANNOTATORS:
            raise ValueError(
                f"verified_by={self.verified_by!r} is invalid; gold labels must be human-verified, not LLM-generated."
            )
        if self.annotation_status == AnnotationStatus.VERIFIED and clean.lower() in {
            "unverified",
            "pending",
            "draft",
            "pending_human_verification",
        }:
            raise ValueError(
                f"Cannot mark annotation_status='verified' with placeholder verified_by={self.verified_by!r}."
            )
        return self


class StressTestItem(BaseModel):
    """Controlled mutated claim benchmark entry kept strictly separate from natural questions."""

    stress_id: str
    original_question_id: str
    original_claim_id: str
    mutation_type: MutationType
    claim_text: str
    evidence: List[EvidencePassage] = Field(default_factory=list)
    expected_verification: GoldClaimSupport
    split: DatasetSplit = DatasetSplit.DEV
    source_group: Optional[str] = None
    ts_number: Optional[str] = None
    release_version: Optional[str] = None
    source_clause_id: Optional[str] = None
    attributes: Optional[ClaimAttributes] = None
    question_context: Optional[str] = None
    stress_test: bool = True
    annotation_status: AnnotationStatus = AnnotationStatus.DRAFT_UNVERIFIED
    verified_by: str = "pending_human_verification"
    notes: str = ""

    @model_validator(mode="after")
    def validate_stress_provenance(self) -> "StressTestItem":
        clean = self.verified_by.strip()
        if not clean or clean.lower() in _DISALLOWED_ANNOTATORS:
            raise ValueError(
                f"verified_by={self.verified_by!r} is invalid; stress-test items must be human-verified."
            )
        if self.annotation_status == AnnotationStatus.VERIFIED and clean.lower() in {
            "unverified",
            "pending",
            "draft",
            "pending_human_verification",
        }:
            raise ValueError(
                f"Cannot mark stress_test annotation_status='verified' with placeholder verified_by={self.verified_by!r}."
            )
        return self


def _normalize_tokens(text: str) -> Set[str]:
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def _jaccard_similarity(a: Set[str], b: Set[str]) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def validate_benchmark_dataset(
    items: Sequence[BenchmarkItem],
    # Initial manual heuristic for token-Jaccard near-duplicate warnings (paper/research_log.md [LOG-13]).
    near_dup_threshold: float = 0.85,
) -> Dict[str, object]:
    """
    Validates a collection of BenchmarkItem objects for:
      - unique question_ids,
      - duplicate or near-duplicate question strings,
      - clause-level and source_group leakage across dev/calibration/test splits,
      - consistency between evidence_sufficiency, expected_behavior, and version flags.
    """
    errors: List[str] = []
    warnings: List[str] = []

    seen_ids: Set[str] = set()
    token_sets: List[Tuple[str, Set[str]]] = []
    clause_to_splits: Dict[Tuple[str, str], Set[str]] = {}
    group_to_splits: Dict[str, Set[str]] = {}

    category_counts: Dict[str, int] = {c.value: 0 for c in BenchmarkCategory}
    split_counts: Dict[str, int] = {s.value: 0 for s in DatasetSplit}
    status_counts: Dict[str, int] = {st.value: 0 for st in AnnotationStatus}

    for item in items:
        if item.question_id in seen_ids:
            errors.append(f"Duplicate question_id: {item.question_id}")
        seen_ids.add(item.question_id)

        category_counts[item.category.value] += 1
        split_counts[item.split.value] += 1
        status_counts[item.annotation_status.value] += 1

        if item.evidence_sufficiency == EvidenceSufficiency.INSUFFICIENT and item.expected_behavior == DecisionType.ANSWER:
            warnings.append(f"{item.question_id}: insufficient evidence should usually expect abstain or partial_answer.")
        if item.evidence_sufficiency == EvidenceSufficiency.SUFFICIENT and not item.gold_clause_ids:
            errors.append(f"{item.question_id}: sufficient evidence item must specify gold_clause_ids.")
        if not item.gold_claims:
            errors.append(f"{item.question_id}: must include at least one gold_claim.")
        if item.version_difference and not item.version_difference_notes.strip():
            warnings.append(f"{item.question_id}: version_difference=True should document version_difference_notes.")

        toks = _normalize_tokens(item.question)
        for prev_id, prev_toks in token_sets:
            sim = _jaccard_similarity(toks, prev_toks)
            if sim >= near_dup_threshold:
                errors.append(
                    f"Near-duplicate question between {prev_id} and {item.question_id} (Jaccard={sim:.2f})."
                )
        token_sets.append((item.question_id, toks))

        specs = item.source_specs or ["unindexed"]
        for spec in specs:
            for clause in item.gold_clause_ids:
                clause_to_splits.setdefault((spec, clause), set()).add(item.split.value)

        if item.source_group:
            group_to_splits.setdefault(item.source_group, set()).add(item.split.value)

    for (spec, clause), splits in sorted(clause_to_splits.items()):
        if len(splits) > 1:
            errors.append(
                f"Cross-split clause leakage on TS {spec} clause {clause}: appears in {sorted(splits)}."
            )

    for grp, splits in sorted(group_to_splits.items()):
        if len(splits) > 1:
            errors.append(
                f"Cross-split source_group leakage on '{grp}': appears in {sorted(splits)}."
            )

    return {
        "valid": len(errors) == 0,
        "total_items": len(items),
        "split_counts": split_counts,
        "category_counts": category_counts,
        "annotation_status_counts": status_counts,
        "errors": errors,
        "warnings": warnings,
    }


def load_benchmark_jsonl(path: str) -> List[BenchmarkItem]:
    items: List[BenchmarkItem] = []
    with open(path, "r", encoding="utf-8") as f:
        for line_no, line in enumerate(f, start=1):
            stripped = line.strip()
            if not stripped:
                continue
            try:
                items.append(BenchmarkItem.model_validate_json(stripped))
            except Exception as exc:
                raise ValueError(f"Invalid benchmark JSONL at {path}:{line_no}: {exc}") from exc
    return items


def save_benchmark_jsonl(items: Sequence[BenchmarkItem], path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        for item in items:
            f.write(json.dumps(item.model_dump(mode="json")) + "\n")


def load_stress_tests_jsonl(path: str) -> List[StressTestItem]:
    items: List[StressTestItem] = []
    with open(path, "r", encoding="utf-8") as f:
        for line_no, line in enumerate(f, start=1):
            stripped = line.strip()
            if not stripped:
                continue
            try:
                items.append(StressTestItem.model_validate_json(stripped))
            except Exception as exc:
                raise ValueError(f"Invalid stress-test JSONL at {path}:{line_no}: {exc}") from exc
    return items


def save_stress_tests_jsonl(items: Sequence[StressTestItem], path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        for item in items:
            f.write(json.dumps(item.model_dump(mode="json")) + "\n")


def validate_stress_test_dataset(
    stress_items: Sequence[StressTestItem],
    natural_items: Optional[Sequence[BenchmarkItem]] = None,
) -> Dict[str, object]:
    """
    Validates controlled stress-test items:
      - unique stress_ids and valid mutation labels,
      - source_group and parent-split isolation (never splits parent clause across splits),
      - counts by split, mutation_type, expected_verification, and annotation_status.
    """
    errors: List[str] = []
    seen_ids: Set[str] = set()
    parent_by_qid = {n.question_id: n for n in (natural_items or [])}
    group_to_splits: Dict[str, Set[str]] = {}
    split_counts: Dict[str, int] = {s.value: 0 for s in DatasetSplit}
    mut_counts: Dict[str, int] = {}
    status_counts: Dict[str, int] = {st.value: 0 for st in AnnotationStatus}

    for item in stress_items:
        if item.stress_id in seen_ids:
            errors.append(f"Duplicate stress_id: {item.stress_id}")
        seen_ids.add(item.stress_id)

        split_counts[item.split.value] += 1
        mut_counts[item.mutation_type.value] = mut_counts.get(item.mutation_type.value, 0) + 1
        status_counts[item.annotation_status.value] += 1

        if not item.evidence:
            errors.append(f"{item.stress_id}: stress-test item must attach source evidence passages.")

        parent = parent_by_qid.get(item.original_question_id)
        if parent is not None:
            if item.split != parent.split:
                errors.append(
                    f"{item.stress_id}: split '{item.split.value}' mismatches parent "
                    f"{parent.question_id} split '{parent.split.value}'."
                )
            if parent.source_group and item.source_group and item.source_group != parent.source_group:
                errors.append(
                    f"{item.stress_id}: source_group '{item.source_group}' mismatches parent '{parent.source_group}'."
                )

        if item.source_group:
            group_to_splits.setdefault(item.source_group, set()).add(item.split.value)

    for grp, splits in sorted(group_to_splits.items()):
        if len(splits) > 1:
            errors.append(f"Stress-test source_group leakage on '{grp}': {sorted(splits)}.")

    return {
        "valid": len(errors) == 0,
        "total_items": len(stress_items),
        "split_counts": split_counts,
        "mutation_counts": mut_counts,
        "annotation_status_counts": status_counts,
        "errors": errors,
    }
