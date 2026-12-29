"""Standardized Pydantic schemas for the verification reliability & utility study."""

from enum import Enum
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field


class WarningType(str, Enum):
    NUMERIC_VALUE_CONFLICT = "NUMERIC_VALUE_CONFLICT"
    UNIT_CONFLICT = "UNIT_CONFLICT"
    RANGE_BOUNDARY_CONFLICT = "RANGE_BOUNDARY_CONFLICT"
    INEQUALITY_DIRECTION_CONFLICT = "INEQUALITY_DIRECTION_CONFLICT"
    ENTITY_PARAMETER_CONFLICT = "ENTITY_PARAMETER_CONFLICT"
    MODALITY_STRENGTHENING = "MODALITY_STRENGTHENING"
    MODALITY_WEAKENING = "MODALITY_WEAKENING"
    NEGATION_CONFLICT = "NEGATION_CONFLICT"
    CONDITION_OMISSION = "CONDITION_OMISSION"
    BRANCH_MISATTRIBUTION = "BRANCH_MISATTRIBUTION"
    RELEASE_ATTRIBUTION_CONFLICT = "RELEASE_ATTRIBUTION_CONFLICT"
    INSUFFICIENT_ALIGNMENT = "INSUFFICIENT_ALIGNMENT"
    NO_CONFIRMED_CONFLICT = "NO_CONFIRMED_CONFLICT"


class SemanticAbstentionClass(str, Enum):
    STRUCTURAL_ABSTENTION = "STRUCTURAL_ABSTENTION"
    EXPLICIT_INSUFFICIENCY_DISCLOSURE = "EXPLICIT_INSUFFICIENCY_DISCLOSURE"
    QUALIFIED_OTHER_RELEASE_INFORMATION = "QUALIFIED_OTHER_RELEASE_INFORMATION"
    UNQUALIFIED_WRONG_RELEASE_ANSWER = "UNQUALIFIED_WRONG_RELEASE_ANSWER"
    UNSUPPORTED_ANSWER = "UNSUPPORTED_ANSWER"
    UNCERTAIN = "UNCERTAIN"


class ClaimVerificationOutput(BaseModel):
    verifier_name: str
    model_revision: Optional[str] = None
    claim_id: str
    support_score: Optional[float] = None
    contradiction_score: Optional[float] = None
    predicted_support: Optional[bool] = None
    verdict: str = "unknown"
    evidence_ids: List[str] = Field(default_factory=list)
    input_token_count: int = 0
    truncated: bool = False
    latency_ms: float = 0.0
    error: Optional[str] = None
    native_metadata: Dict[str, Any] = Field(default_factory=dict)


class TechnicalWarning(BaseModel):
    claim_id: str
    warning_type: WarningType
    severity: str  # high | medium | low | info | none
    alignment_status: str  # confirmed | partial | uncertain | not_applicable
    claim_attribute: Optional[Dict[str, Any]] = None
    evidence_attribute: Optional[Dict[str, Any]] = None
    evidence_ids: List[str] = Field(default_factory=list)
    source_clause: Optional[str] = None
    reason: str = ""
    answer_modified: bool = False


class EvidenceVariantRecord(BaseModel):
    variant_id: str  # G0 | G1 | G2 | G3 | G4 | G5
    question_id: str
    claim_id: str
    evidence_text: str
    source_chunk_ids: List[str] = Field(default_factory=list)
    evidence_chunks: List[Dict[str, Any]] = Field(default_factory=list)
    char_length: int = 0
    token_count: Optional[int] = None
    sufficiency_status: str = "draft_unverified_needs_check"
    preserves_parent_condition: Optional[bool] = None
    preserves_numeric_unit: Optional[bool] = None
    preserves_exception: Optional[bool] = None
    notes: str = ""


class ContrastivePairRecord(BaseModel):
    pair_id: str
    source_group: str
    parent_question_id: str
    parent_claim_id: str
    split: str
    ts_number: str
    release_version: str
    source_clause_id: str
    supported_case_id: str
    mutated_case_id: str
    supported_claim: str
    mutated_claim: str
    mutation_type: str
    changed_attribute: Optional[str] = None
    original_value: Optional[str] = None
    mutated_value: Optional[str] = None
    supported_label: str
    mutated_label: str
    annotation_status: str = "draft_unverified"
    review_notes: str = ""


class UtilityTransitionMatrix(BaseModel):
    baseline_id: str
    verifier_id: str
    n_queries: int
    both_useful: int
    baseline_only_useful_lost: int
    verifier_only_useful_recovered: int
    both_non_useful: int
    verification_induced_utility_loss: Optional[float]
    useful_answer_retention: Optional[float]
    net_useful_change: int
    correct_abstentions_gained: int
    incorrect_answers_prevented: int
    new_false_abstentions: int
    lost_question_ids: List[str] = Field(default_factory=list)
    recovered_question_ids: List[str] = Field(default_factory=list)
