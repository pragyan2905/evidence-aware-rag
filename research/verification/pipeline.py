"""
Unified Verification Pipeline Runner (Components A -> B -> C -> D -> E).

Provides one shared execution path for experimental configurations E0-E3:
  - E0: Baseline (no verification flags enabled)
  - E1: use_deterministic=True,  use_nli=False, use_abstention=False
  - E2: use_deterministic=False, use_nli=True,  use_abstention=False
  - E3: use_deterministic=True,  use_nli=True,  use_abstention=True
"""

import time
from typing import Any, List, Optional, Sequence
from pydantic import BaseModel, Field

from research.verification.abstention import decide_abstention
from research.verification.claim_extraction import extract_claims
from research.verification.deterministic_checks import run_deterministic_checks
from research.verification.evidence_mapping import map_claims_to_evidence
from research.verification.nli_verifier import LocalNLIVerifier
from research.verification.schemas import (
    AbstentionDecision,
    ClaimExtractionResult,
    DecisionType,
    DeterministicCheckResult,
    EvidenceMapping,
    NLIVerificationResult,
)


class VerificationReport(BaseModel):
    """Complete, JSON-serializable verification artifact for one generated answer."""

    config_name: str
    claim_extraction: ClaimExtractionResult
    evidence_mappings: List[EvidenceMapping] = Field(default_factory=list)
    nli_pair_results: List[NLIVerificationResult] = Field(default_factory=list)
    nli_claim_results: List[NLIVerificationResult] = Field(default_factory=list)
    deterministic_results: List[DeterministicCheckResult] = Field(default_factory=list)
    abstention_decision: AbstentionDecision
    total_verification_latency_ms: float = 0.0


def verify_answer(
    answer: str,
    evidence_chunks: Sequence[Any],
    config_name: str = "E3",
    use_nli: bool = True,
    use_deterministic: bool = True,
    use_abstention: bool = True,
    nli_verifier: Optional[LocalNLIVerifier] = None,
    min_supported_ratio: float = 0.5,
    abstain_on_critical_failure: bool = True,
) -> VerificationReport:
    """
    Runs the selected subset of Components A-E on one generated answer and its
    exact supplied evidence chunks.
    """
    t0 = time.perf_counter()

    # Component A: Atomic Claim Extraction
    extraction = extract_claims(answer)

    # Component B: Claim-to-Evidence Mapping
    mappings = map_claims_to_evidence(extraction.claims, evidence_chunks)

    # Component C: Local NLI Semantic Verification (optional)
    nli_pair_results: List[NLIVerificationResult] = []
    nli_claim_results: List[NLIVerificationResult] = []
    if use_nli and extraction.claims:
        verifier = nli_verifier or LocalNLIVerifier()
        nli_pair_results, nli_claim_results = verifier.verify_claim_mappings(mappings, evidence_chunks)

    # Component D: Deterministic Technical Checks (optional)
    det_results: List[DeterministicCheckResult] = []
    if use_deterministic and extraction.claims:
        det_results = run_deterministic_checks(mappings, evidence_chunks)

    # Component E: Evidence-Based Abstention (optional)
    if use_abstention:
        decision = decide_abstention(
            claims=extraction.claims,
            mappings=mappings,
            nli_results=nli_claim_results if use_nli else None,
            det_results=det_results if use_deterministic else None,
            cleaned_answer=extraction.cleaned_answer,
            min_supported_ratio=min_supported_ratio,
            abstain_on_critical_failure=abstain_on_critical_failure,
        )
    else:
        decision = AbstentionDecision(
            decision=DecisionType.ANSWER,
            reason="Abstention policy disabled for this configuration.",
            supported_claim_ids=[c.claim_id for c in extraction.claims],
            removed_claim_ids=[],
            final_answer=extraction.cleaned_answer,
        )

    total_ms = round((time.perf_counter() - t0) * 1000.0, 3)

    return VerificationReport(
        config_name=config_name,
        claim_extraction=extraction,
        evidence_mappings=mappings,
        nli_pair_results=nli_pair_results,
        nli_claim_results=nli_claim_results,
        deterministic_results=det_results,
        abstention_decision=decision,
        total_verification_latency_ms=total_ms,
    )
