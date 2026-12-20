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
    label: NLILabel
    scores: Dict[str, float] = Field(
        default_factory=dict,
        description="Raw softmax model scores (not assumed to be calibrated probabilities).",
    )
    model_name: str = ""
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
