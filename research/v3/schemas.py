"""
Pydantic Schemas for Verifier v3 (`research/v3/schemas.py`).

Distinctly separates:
  - Claim roles (`essential`, `supporting`, `auxiliary`, `header`, `role_uncertain`)
  - Exhaustive 9-state verification verdict taxonomy
  - Orthogonal `citation_failure` attribution flag
  - Dependency-aware selective answering (`answer`, `partial_answer`, `abstain`)
  - Independent per-configuration policy parameters (never shared implicitly)
"""

from enum import Enum
from typing import Any, Dict, List, Optional, Tuple
from pydantic import BaseModel, Field

EXTRACTION_VERSION = "v3.0"


class ClaimRole(str, Enum):
    ESSENTIAL = "essential"
    SUPPORTING = "supporting"
    AUXILIARY = "auxiliary"
    HEADER = "header"
    ROLE_UNCERTAIN = "role_uncertain"


class V3VerdictType(str, Enum):
    VERIFIED_SUPPORT = "verified_support"
    EVIDENCE_CONFIRMED_CONTRADICTION = "evidence_confirmed_contradiction"
    NLI_PREDICTED_CONTRADICTION = "nli_predicted_contradiction"
    UNSUPPORTED_STRENGTHENING = "unsupported_strengthening"
    INFORMATION_LOSS = "information_loss"
    INSUFFICIENT_EVIDENCE = "insufficient_evidence"
    EXTRACTION_UNCERTAINTY = "extraction_uncertainty"
    UNRESOLVED_SEMANTIC_CONFLICT = "unresolved_semantic_conflict"
    MODEL_INFERENCE_FAILURE = "model_inference_failure"


class V3DecisionType(str, Enum):
    ANSWER = "answer"
    PARTIAL_ANSWER = "partial_answer"
    ABSTAIN = "abstain"


class QuestionRequirement(BaseModel):
    """One deterministic requirement unit parsed strictly from the user question."""

    requirement_id: str
    text: str
    answer_type: str = "fact"  # fact | numeric | comparison | procedure | normative | conditional
    entities: List[str] = Field(default_factory=list)
    parameters: List[str] = Field(default_factory=list)
    numeric_terms: List[str] = Field(default_factory=list)
    releases: List[str] = Field(default_factory=list)
    clauses: List[str] = Field(default_factory=list)
    conditions: List[str] = Field(default_factory=list)
    is_comparison: bool = False


class RequirementParseResult(BaseModel):
    """Output of B1 deterministic question requirement parser (zero gold inputs)."""

    original_question: str
    requirements: List[QuestionRequirement] = Field(default_factory=list)
    requested_releases: List[str] = Field(default_factory=list)
    requested_specs: List[str] = Field(default_factory=list)
    requested_clauses: List[str] = Field(default_factory=list)
    expected_answer_type: str = "fact"
    parser_uncertain: bool = False


class V3Claim(BaseModel):
    """Context-preserving extracted claim with verbatim span kept separate from inherited metadata."""

    claim_id: str
    raw_text: str
    claim_hash: str
    source_sentence: str
    span_start: int = 0
    span_end: int = 0
    inline_citations: List[str] = Field(default_factory=list)
    inherited_citations: List[str] = Field(default_factory=list)
    # Inherited metadata stored strictly separately from verbatim generated text
    inherited_release: Optional[str] = None
    inherited_subject: Optional[str] = None
    inherited_condition: Optional[str] = None
    inherited_exceptions: List[str] = Field(default_factory=list)
    has_negation: bool = False
    has_modality: Optional[str] = None
    numeric_tokens: List[str] = Field(default_factory=list)
    # Explicit dependency links for atomic reconstruction
    parent_context_claim_id: Optional[str] = None
    branch_group_id: Optional[str] = None
    depends_on_claim_ids: List[str] = Field(default_factory=list)
    # Assigned by B1 requirement mapper
    role: ClaimRole = ClaimRole.ROLE_UNCERTAIN
    mapped_requirement_ids: List[str] = Field(default_factory=list)
    is_header_like: bool = False
    extraction_version: str = EXTRACTION_VERSION


class V3ExtractionResult(BaseModel):
    original_answer: str
    cleaned_answer: str
    claims: List[V3Claim] = Field(default_factory=list)
    extraction_version: str = EXTRACTION_VERSION
    empty_extraction: bool = False
    warnings: List[str] = Field(default_factory=list)


class V3EvidenceMapping(BaseModel):
    claim_id: str
    original_citation_ids: List[str] = Field(default_factory=list)
    original_citation_valid: bool = False
    mapped_evidence_ids: List[str] = Field(default_factory=list)
    repaired_evidence_ids: List[str] = Field(default_factory=list)
    aligned_spans: Dict[str, str] = Field(default_factory=dict)  # chunk_id -> best aligned sentence/span
    citation_failure: bool = False
    citation_note: str = ""
    multi_chunk_conjunctive: bool = False


class V3SafeguardOutcome(BaseModel):
    safeguard: str  # release | numeric | entity_parameter | modality | condition
    status: str  # matched | veto | soft_warning | missing_evidence | extraction_uncertain | not_applicable
    aligned: bool = False
    severity: str = "none"  # none | contradiction | strengthening | information_loss
    reason: str = ""
    evidence_ids: List[str] = Field(default_factory=list)


class V3RecheckTrace(BaseModel):
    triggered: bool = False
    trigger_reason: str = ""
    windows_evaluated: int = 0
    window_sources: List[str] = Field(default_factory=list)  # e.g. ['cited', 'aligned_span', 'neighbour', 'compatible_chunk']
    cache_hits: int = 0
    contradictory_window_found: bool = False
    final_label: Optional[str] = None
    final_scores: Dict[str, float] = Field(default_factory=dict)
    latency_ms: float = 0.0
    note: str = ""


class V3ClaimVerification(BaseModel):
    claim_id: str
    raw_text: str
    role: ClaimRole
    mapped_requirement_ids: List[str] = Field(default_factory=list)
    verdict: V3VerdictType
    accepted_for_retention: bool
    technical_fidelity_preserved: Optional[bool] = None
    citation_failure: bool = False
    original_citation_valid: bool = False
    repaired_evidence_ids: List[str] = Field(default_factory=list)
    evidence_ids: List[str] = Field(default_factory=list)
    nli_label: Optional[str] = None
    nli_scores: Dict[str, float] = Field(default_factory=dict)
    nli_inference_status: str = "not_run"
    safeguards: Dict[str, V3SafeguardOutcome] = Field(default_factory=dict)
    recheck: Optional[V3RecheckTrace] = None
    fusion_rule: str = ""
    reasons: List[str] = Field(default_factory=list)


class V3SelectiveAnswer(BaseModel):
    decision: V3DecisionType
    emitted_text: str
    retained_claim_ids: List[str] = Field(default_factory=list)
    dropped_claim_ids: List[str] = Field(default_factory=list)
    covered_requirement_ids: List[str] = Field(default_factory=list)
    unresolved_requirement_ids: List[str] = Field(default_factory=list)
    unresolved_notes: List[str] = Field(default_factory=list)
    traceability_map: Dict[str, List[str]] = Field(default_factory=dict)  # claim_id -> evidence_ids
    reason: str = ""


class V3ConfigPolicy(BaseModel):
    """Explicit, independent per-configuration policy (never leaked to sibling baselines)."""

    config_id: str
    use_nli: bool = True
    use_safeguards: bool = True
    use_recheck: bool = False
    use_citation_recovery: bool = False
    use_requirement_policy: bool = True
    use_unit_normalized_nli: bool = True
    nli_entailment_threshold: float = 0.50
    nli_contradiction_threshold: float = 0.60
    recheck_entailment_override_trigger: float = 0.85
    max_recheck_windows: int = 4
    recheck_compat_min_score: float = 1.5
    recheck_on_contradiction: bool = True
    recheck_on_neutral_essential: bool = True
    recheck_on_soft_warning: bool = True
    recheck_on_uncertainty: bool = True
    recheck_margin_band: Optional[float] = None  # e.g. 0.25 => only recheck borderline scores near thresholds
    req_overlap_threshold: float = 0.25
    req_uncertain_overlap_threshold: float = 0.12
    evidence_recovery_min_score: float = 1.8
    allow_partial_answer: bool = True
    block_on_citation_failure: bool = False  # attribution orthogonal to support by default
    require_all_roles_if_uncertain: bool = True
    min_supported_ratio_legacy: Optional[float] = None  # used only for legacy E1/E2/E5_v2 wrappers


class V3VerificationReport(BaseModel):
    config_id: str
    policy: V3ConfigPolicy
    requirements: RequirementParseResult
    extraction: V3ExtractionResult
    evidence_mappings: List[V3EvidenceMapping] = Field(default_factory=list)
    claim_verifications: List[V3ClaimVerification] = Field(default_factory=list)
    selective_answer: V3SelectiveAnswer
    stage_latency_ms: Dict[str, float] = Field(default_factory=dict)
    total_latency_ms: float = 0.0
    fallback_triggered_count: int = 0
    inference_error_count: int = 0
