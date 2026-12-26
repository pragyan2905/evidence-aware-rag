"""
Typed data contracts shared across Components A-E of the verification pipeline.
Keeping schemas in one module ensures every stage produces inspectable,
JSON-serializable research artifacts.
"""

from enum import Enum
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field


class ExtractedClaim(BaseModel):
    """A single independently verifiable factual claim extracted from an answer."""

    claim_id: str = Field(..., description="Deterministic claim ID, e.g. 'C1', 'C2'.")
    text: str = Field(..., description="Standalone factual claim text without citation brackets.")
    source_sentence: str = Field(..., description="Original sentence/line from which the claim came.")
    inline_citations: List[str] = Field(
        default_factory=list,
        description="Citation IDs attached to this claim's clause or sentence.",
    )
    is_critical: bool = Field(
        default=False,
        description="True when the claim states numbers, timers, normative rules, negation, or release tags.",
    )
    extraction_method: str = Field(
        default="deterministic",
        description="Extractor used ('deterministic' or 'llm').",
    )


class ClaimExtractionResult(BaseModel):
    """Structured output of Component A (Atomic Claim Extraction)."""

    original_answer: str
    cleaned_answer: str
    claims: List[ExtractedClaim] = Field(default_factory=list)
    method: str = "deterministic"
    warnings: List[str] = Field(default_factory=list)


class MappingStatus(str, Enum):
    MAPPED = "mapped"
    PARTIAL = "partial"
    UNASSIGNED = "unassigned"
    INVALID_CITATION = "invalid_citation"


class EvidenceMapping(BaseModel):
    """Structured output of Component B (Claim-to-Evidence Mapping)."""

    claim_id: str
    claim_text: str
    citation_ids: List[str] = Field(default_factory=list)
    evidence_chunk_ids: List[str] = Field(default_factory=list)
    source_specs: List[str] = Field(default_factory=list)
    releases: List[str] = Field(default_factory=list)
    mapping_status: MappingStatus = MappingStatus.UNASSIGNED
    invalid_citation_ids: List[str] = Field(default_factory=list)


class NLILabel(str, Enum):
    ENTAILMENT = "entailment"
    CONTRADICTION = "contradiction"
    NEUTRAL = "neutral"


class NLIVerificationResult(BaseModel):
    """Structured output of Component C (Local NLI Semantic Verification)."""

    claim_id: str
    evidence_chunk_id: Optional[str] = None
    evidence_chunk_ids: List[str] = Field(
        default_factory=list,
        description="All evidence chunk/passage IDs evaluated for this claim.",
    )
    source_specs: List[str] = Field(default_factory=list)
    releases: List[str] = Field(default_factory=list)
    label: NLILabel
    scores: Dict[str, float] = Field(
        default_factory=dict,
        description="Raw softmax model scores (not assumed to be calibrated probabilities).",
    )
    raw_logits: Dict[str, float] = Field(
        default_factory=dict,
        description="Unnormalized model logits per NLI label prior to softmax.",
    )
    model_name: str = ""
    model_revision: Optional[str] = None
    inference_status: str = Field(
        default="ok",
        description="'ok' | 'skipped_no_mapped_evidence' | 'skipped_empty_premise' | 'inference_error'",
    )
    error_message: Optional[str] = None
    truncated: bool = False
    context_window_count: int = 1
    aggregation_strategy: str = "single_pair"
    latency_ms: float = 0.0


class DeterministicCheckResult(BaseModel):
    """Structured output of Component D (Deterministic Technical Checks)."""

    claim_id: str
    citation_valid: bool = True
    numeric_grounded: bool = True
    entity_consistent: bool = True
    version_consistent: bool = True
    flags: List[str] = Field(default_factory=list)
    details: Dict[str, Any] = Field(default_factory=dict)


class DecisionType(str, Enum):
    ANSWER = "answer"
    PARTIAL_ANSWER = "partial_answer"
    ABSTAIN = "abstain"


class AbstentionDecision(BaseModel):
    """Structured output of Component E (Evidence-Based Abstention Policy)."""

    decision: DecisionType
    reason: str
    supported_claim_ids: List[str] = Field(default_factory=list)
    removed_claim_ids: List[str] = Field(default_factory=list)
    final_answer: str = ""


class BindingStatus(str, Enum):
    """Four-way verification outcome distinguishing genuine conflicts from uncertainty/gaps."""

    MATCHED = "matched"
    MISMATCH = "mismatch"
    MISSING_EVIDENCE = "missing_evidence"
    EXTRACTION_UNCERTAIN = "extraction_uncertain"


class EntityParameterBinding(BaseModel):
    """
    A single extracted (entity, parameter, value, unit) relationship tuple
    with normalized quantities and explicit extraction confidence.
    """

    entity: Optional[str] = None
    scope_entities: List[str] = Field(default_factory=list)
    parameter: Optional[str] = None
    relation: Optional[str] = None
    value: Optional[str] = None
    unit: Optional[str] = None
    canonical_dim: Optional[str] = None
    canonical_value: Optional[float] = None
    range_bounds: Optional[List[float]] = None
    is_negated: bool = False
    source_span: str = ""
    confidence: float = 1.0
    uncertain_reason: Optional[str] = None


class AttributeExtractionResult(BaseModel):
    """Structured output of attribute and binding extraction on a claim or passage."""

    text: str
    entities: List[str] = Field(default_factory=list)
    parameters: List[str] = Field(default_factory=list)
    bindings: List[EntityParameterBinding] = Field(default_factory=list)
    extraction_uncertain: bool = False
    uncertainty_reasons: List[str] = Field(default_factory=list)


class BindingComparisonDetail(BaseModel):
    """Explains how a claim binding compared against evidence bindings."""

    claim_binding: EntityParameterBinding
    status: BindingStatus
    mismatch_type: Optional[str] = None  # entity_mismatch | parameter_mismatch | value_or_unit_mismatch
    matched_evidence_binding: Optional[EntityParameterBinding] = None
    conflicting_evidence_binding: Optional[EntityParameterBinding] = None
    reason: str = ""


class BindingVerificationResult(BaseModel):
    """Claim-level verdict for Step 1 entity-parameter-value binding verification."""

    claim_id: str
    status: BindingStatus
    claim_extraction: AttributeExtractionResult
    evidence_binding_count: int = 0
    comparisons: List[BindingComparisonDetail] = Field(default_factory=list)
    flags: List[str] = Field(default_factory=list)
    summary: str = ""


class NumericConstraintKind(str, Enum):
    EXACT = "exact"
    LOWER_BOUND = "lower_bound"
    UPPER_BOUND = "upper_bound"
    RANGE = "range"
    UNCERTAIN = "uncertain"


class NumericRole(str, Enum):
    EXACT = "exact"
    MAXIMUM = "maximum"
    MINIMUM = "minimum"
    STRICT_LOWER = "strict_lower"
    STRICT_UPPER = "strict_upper"
    RANGE = "range"
    UNSPECIFIED = "unspecified"


class NumericConstraint(BaseModel):
    """
    Normalized mathematical constraint (exact value, inequality, or interval)
    bound to its technical entity, parameter, and conditional branch scope.
    """

    entity: Optional[str] = None
    scope_entities: List[str] = Field(default_factory=list)
    parameter: Optional[str] = None
    kind: NumericConstraintKind
    role: NumericRole = NumericRole.UNSPECIFIED
    lower: Optional[float] = None
    lower_inclusive: bool = True
    upper: Optional[float] = None
    upper_inclusive: bool = True
    unit: Optional[str] = None
    canonical_dim: str = "unitless"
    raw_expression: str = ""
    source_span: str = ""
    confidence: float = 1.0
    uncertain_reason: Optional[str] = None


class NumericComparisonDetail(BaseModel):
    """Explains how a claim numeric constraint compared against evidence constraints."""

    claim_constraint: NumericConstraint
    status: BindingStatus
    mismatch_type: Optional[str] = None
    matched_evidence_constraint: Optional[NumericConstraint] = None
    conflicting_evidence_constraint: Optional[NumericConstraint] = None
    reason: str = ""


class NumericVerificationResult(BaseModel):
    """Claim-level verdict for Step 2 numeric value, unit, range, and boundary consistency."""

    claim_id: str
    status: BindingStatus
    claim_constraints: List[NumericConstraint] = Field(default_factory=list)
    evidence_constraint_count: int = 0
    comparisons: List[NumericComparisonDetail] = Field(default_factory=list)
    flags: List[str] = Field(default_factory=list)
    summary: str = ""


class NormativeCategory(str, Enum):
    """Normalized normative force & polarity categories (Step 3)."""

    MANDATORY = "mandatory"                     # shall, must, is required to
    PROHIBITION = "prohibition"                 # shall not, must not, is prohibited from
    RECOMMENDATION_POS = "recommendation_pos"   # should, is recommended to
    RECOMMENDATION_NEG = "recommendation_neg"   # should not, is not recommended to
    PERMISSION = "permission"                   # may, is permitted to, is allowed to
    CAPABILITY_POS = "capability_pos"           # can, is capable of, supports
    CAPABILITY_NEG = "capability_neg"           # cannot, is unable to, does not support
    EXPECTATION_POS = "expectation_pos"         # is expected to, expects to
    EXPECTATION_NEG = "expectation_neg"         # is not expected to, does not expect
    DESCRIPTIVE_POS = "descriptive_pos"         # factual indicative assertion
    DESCRIPTIVE_NEG = "descriptive_neg"         # negated indicative assertion
    UNCERTAIN = "uncertain"


class ModalityRelationType(str, Enum):
    """Distinguishes exact alignment, weakening, strengthening, scope swaps, and polarity reversal."""

    MATCHED = "matched"
    POLARITY_REVERSAL = "polarity_reversal"
    UNSUPPORTED_STRENGTHENING = "unsupported_strengthening"
    UNSUPPORTED_WEAKENING = "unsupported_weakening"
    NEGATION_SCOPE_MISMATCH = "negation_scope_mismatch"
    MODALITY_MISMATCH = "modality_mismatch"
    MISSING_EVIDENCE = "missing_evidence"
    EXTRACTION_UNCERTAIN = "extraction_uncertain"


class ModalityStatement(BaseModel):
    """
    A single action-bound modality assertion extracted from a claim or evidence clause,
    tying normative force and negation specifically to (entity, action, object, condition).
    """

    entity: Optional[str] = None
    category: NormativeCategory
    polarity: str = "positive"  # "positive" | "negative" | "ambiguous"
    modal_phrase: Optional[str] = None
    action_verb: Optional[str] = None
    action_object: Optional[str] = None
    condition_hint: Optional[str] = None
    source_span: str = ""
    confidence: float = 1.0
    uncertain_reason: Optional[str] = None


class ModalityComparisonDetail(BaseModel):
    """Explains how one claim ModalityStatement compared against mapped evidence."""

    claim_statement: ModalityStatement
    status: BindingStatus
    relation_type: ModalityRelationType
    matched_evidence_statement: Optional[ModalityStatement] = None
    conflicting_evidence_statement: Optional[ModalityStatement] = None
    reason: str = ""


class ModalityVerificationResult(BaseModel):
    """Claim-level verdict for Step 3 normative modality and negation verification."""

    claim_id: str
    status: BindingStatus
    claim_statements: List[ModalityStatement] = Field(default_factory=list)
    evidence_statement_count: int = 0
    comparisons: List[ModalityComparisonDetail] = Field(default_factory=list)
    flags: List[str] = Field(default_factory=list)
    summary: str = ""


class ConditionRelationType(str, Enum):
    """Distinguishes condition equivalence, omission, overspecification, branch swap, and contradiction."""

    EQUIVALENT = "equivalent"
    UNSUPPORTED_GENERALIZATION = "unsupported_generalization"
    OVERSPECIFICATION = "overspecification"
    BRANCH_MISATTRIBUTION = "branch_misattribution"
    EXCEPTION_OMISSION = "exception_omission"
    CONDITION_CONTRADICTION = "condition_contradiction"
    MISSING_EVIDENCE = "missing_evidence"
    EXTRACTION_UNCERTAIN = "extraction_uncertain"


class ConditionAtom(BaseModel):
    """A single atomic guard, exception, else-negation, or applicability restriction."""

    raw_text: str
    kind: str = "guard"  # "guard" | "exception" | "else_branch" | "applicability"
    negated: bool = False
    subject_or_param: Optional[str] = None
    state_or_value: Optional[str] = None
    scope_level: Optional[int] = None
    confidence: float = 1.0
    uncertain_reason: Optional[str] = None


class ConditionScopeClause(BaseModel):
    """An action/parameter assertion paired with its full conditional and exception scope."""

    entity: Optional[str] = None
    action_verb: Optional[str] = None
    action_object: Optional[str] = None
    guards: List[ConditionAtom] = Field(default_factory=list)
    exceptions: List[ConditionAtom] = Field(default_factory=list)
    compound_operator: Optional[str] = None  # "AND" | "OR" | "MIXED" | None
    source_span: str = ""
    confidence: float = 1.0
    uncertain_reason: Optional[str] = None


class ConditionComparisonDetail(BaseModel):
    """Explains how one claim ConditionScopeClause compared against aligned evidence."""

    claim_clause: ConditionScopeClause
    status: BindingStatus
    relation_type: ConditionRelationType
    matched_evidence_clause: Optional[ConditionScopeClause] = None
    omitted_conditions: List[str] = Field(default_factory=list)
    omitted_exceptions: List[str] = Field(default_factory=list)
    added_conditions: List[str] = Field(default_factory=list)
    context_established_conditions: List[str] = Field(default_factory=list)
    reason: str = ""


class ConditionVerificationResult(BaseModel):
    """Claim-level verdict for Step 4 conditional scope verification."""

    claim_id: str
    status: BindingStatus
    relation_type: ConditionRelationType
    claim_clauses: List[ConditionScopeClause] = Field(default_factory=list)
    evidence_clause_count: int = 0
    comparisons: List[ConditionComparisonDetail] = Field(default_factory=list)
    flags: List[str] = Field(default_factory=list)
    summary: str = ""


class ReleaseRelationType(str, Enum):
    """Distinguishes release-consistent support, cross-release evolution, wrong-release attribution, and conflicts."""

    SUPPORTED_IN_REQUESTED_RELEASE = "supported_in_requested_release"
    SUPPORTED_IN_OTHER_RELEASE_ONLY = "supported_in_other_release_only"
    CONSISTENT_ACROSS_RELEASES = "consistent_across_releases"
    LEGITIMATE_SPEC_EVOLUTION = "legitimate_spec_evolution"
    SAME_RELEASE_CONFLICT = "same_release_conflict"
    CROSS_RELEASE_COMPARISON_GROUNDED = "cross_release_comparison_grounded"
    MISSING_RELEASE_QUALIFIER = "missing_release_qualifier"
    UNSUPPORTED_ABSENCE_CLAIM = "unsupported_absence_claim"
    INSUFFICIENT_EVIDENCE_OR_METADATA = "insufficient_evidence_or_metadata"
    EXTRACTION_UNCERTAIN = "extraction_uncertain"


class ReleaseEvidencePassage(BaseModel):
    """An evidence passage bound to its 3GPP specification, clause, and release metadata."""

    evidence_id: str = ""
    text: str
    release_version: Optional[str] = None
    ts_number: Optional[str] = None
    clause_id: Optional[str] = None
    source_type: str = "corpus"


class ReleaseVerificationResult(BaseModel):
    """Claim-level verdict for Step 5 release-aware consistency verification."""

    claim_id: str
    status: BindingStatus
    relation_type: ReleaseRelationType
    claim_releases: List[str] = Field(default_factory=list)
    question_releases: List[str] = Field(default_factory=list)
    requested_specs: List[str] = Field(default_factory=list)
    requested_clauses: List[str] = Field(default_factory=list)
    supporting_releases: List[str] = Field(default_factory=list)
    conflicting_releases: List[str] = Field(default_factory=list)
    evidence_releases_present: List[str] = Field(default_factory=list)
    multi_release_evidence: bool = False
    flags: List[str] = Field(default_factory=list)
    summary: str = ""


class FusionVerdictType(str, Enum):
    """Unified claim-level verification category preserving Step 7 Part B distinctions."""

    VERIFIED_SUPPORT = "verified_support"
    DIRECT_CONTRADICTION = "direct_contradiction"
    TECHNICAL_ATTRIBUTE_MISMATCH = "technical_attribute_mismatch"
    UNSUPPORTED_STRENGTHENING = "unsupported_strengthening"
    INFORMATION_LOSS_WEAKENING = "information_loss_weakening"
    MISSING_EVIDENCE = "missing_evidence"
    EXTRACTION_UNCERTAINTY = "extraction_uncertainty"
    NOT_APPLICABLE = "not_applicable"
    MODEL_INFERENCE_FAILURE = "model_inference_failure"


class VerifierCheckRecord(BaseModel):
    """Individual verifier output preserved without collapsing into a single opaque score."""

    verifier_name: str
    applicable: bool = True
    status: str
    relation_type: Optional[str] = None
    evidence_ids: List[str] = Field(default_factory=list)
    error_categories: List[str] = Field(default_factory=list)
    uncertainty_reasons: List[str] = Field(default_factory=list)
    scores: Dict[str, float] = Field(default_factory=dict)
    raw_logits: Dict[str, float] = Field(default_factory=dict)
    summary: str = ""


class CombinedClaimVerification(BaseModel):
    """Full Step 7 fusion trace for a single extracted claim."""

    claim_id: str
    claim_text: str
    is_critical: bool = False
    citation_ids: List[str] = Field(default_factory=list)
    evidence_chunk_ids: List[str] = Field(default_factory=list)
    verdict: FusionVerdictType
    claim_accepted: bool = False
    technical_fidelity_preserved: bool = True
    heuristic_reliability_score: float = Field(
        default=0.0,
        description="Uncalibrated heuristic summary score; NOT a calibrated probability.",
    )
    nli_compensated_uncertainty: bool = False
    verifier_outputs: Dict[str, VerifierCheckRecord] = Field(default_factory=dict)
    nli_result: Optional[NLIVerificationResult] = None
    scoped_evidence_ids: List[str] = Field(default_factory=list)
    rejected_reasons: List[str] = Field(default_factory=list)
    fusion_rule_triggered: str = ""
    latency_ms: float = 0.0
