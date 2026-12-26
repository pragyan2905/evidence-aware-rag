"""
Unified Verification Pipeline Runner (Components A -> B -> C/D -> E).

Supports both the legacy ablation flags (`use_nli`, `use_deterministic`,
`use_abstention`) and the full Step 7 six-way experimental configurations E0-E5:
  - E0: Existing RAG without additional verification.
  - E1: Existing deterministic guardrails baseline (`deterministic_checks.py`).
  - E2: NLI-only verification (`LocalNLIVerifier`, independent baseline).
  - E3: Proposed structured attribute-aware verification (`combined_verifier`, no NLI).
  - E4: Combined NLI and attribute-aware verification (verification only, no abstention).
  - E5: Combined verification with selective answering and abstention.
"""

import time
from typing import Any, Dict, List, Optional, Sequence
from pydantic import BaseModel, Field

from research.verification.abstention import decide_abstention
from research.verification.claim_extraction import extract_claims
from research.verification.combined_verifier import (
    DEFAULT_MIN_SUPPORTED_RATIO,
    decide_combined_abstention,
    verify_claims_combined,
)
from research.verification.deterministic_checks import run_deterministic_checks
from research.verification.evidence_mapping import map_claims_to_evidence
from research.verification.nli_verifier import LocalNLIVerifier
from research.verification.schemas import (
    AbstentionDecision,
    ClaimExtractionResult,
    CombinedClaimVerification,
    DecisionType,
    DeterministicCheckResult,
    EvidenceMapping,
    NLIVerificationResult,
)

EXPERIMENT_CONFIGS: Dict[str, Dict[str, Any]] = {
    "E0": {"use_nli": False, "use_deterministic": False, "use_attribute_verifier": False, "use_abstention": False},
    "E1": {"use_nli": False, "use_deterministic": True, "use_attribute_verifier": False, "use_abstention": True},
    "E2": {"use_nli": True, "use_deterministic": False, "use_attribute_verifier": False, "use_abstention": True},
    "E3": {"use_nli": False, "use_deterministic": False, "use_attribute_verifier": True, "use_abstention": False},
    "E4": {"use_nli": True, "use_deterministic": False, "use_attribute_verifier": True, "use_abstention": False},
    "E5": {"use_nli": True, "use_deterministic": False, "use_attribute_verifier": True, "use_abstention": True},
}


class VerificationReport(BaseModel):
    """Complete, JSON-serializable verification artifact for one generated answer."""

    config_name: str
    claim_extraction: ClaimExtractionResult
    evidence_mappings: List[EvidenceMapping] = Field(default_factory=list)
    nli_pair_results: List[NLIVerificationResult] = Field(default_factory=list)
    nli_claim_results: List[NLIVerificationResult] = Field(default_factory=list)
    deterministic_results: List[DeterministicCheckResult] = Field(default_factory=list)
    combined_claim_results: List[CombinedClaimVerification] = Field(default_factory=list)
    abstention_decision: AbstentionDecision
    total_verification_latency_ms: float = 0.0


def verify_answer(
    answer: str,
    evidence_chunks: Sequence[Any],
    config_name: str = "E3",
    use_nli: bool = True,
    use_deterministic: bool = True,
    use_attribute_verifier: bool = False,
    use_abstention: bool = True,
    nli_verifier: Optional[LocalNLIVerifier] = None,
    question_context: Optional[str] = None,
    min_supported_ratio: float = DEFAULT_MIN_SUPPORTED_RATIO,
    abstain_on_critical_failure: bool = True,
    enable_nli_scoping: bool = True,
) -> VerificationReport:
    """
    Runs the selected verification and selective-answering configuration on one
    generated answer and its retrieved evidence chunks.
    """
    t0 = time.perf_counter()

    # Component A: Atomic Claim Extraction
    extraction = extract_claims(answer)

    # Component B: Claim-to-Evidence Mapping
    mappings = map_claims_to_evidence(extraction.claims, evidence_chunks)

    nli_pair_results: List[NLIVerificationResult] = []
    nli_claim_results: List[NLIVerificationResult] = []
    det_results: List[DeterministicCheckResult] = []
    combined_results: List[CombinedClaimVerification] = []

    if use_attribute_verifier and extraction.claims:
        # Step 7 combined path (E3 / E4 / E5): preserves per-verifier outputs & scoped NLI
        combined_results = verify_claims_combined(
            claims=extraction.claims,
            mappings=mappings,
            evidence_chunks=evidence_chunks,
            nli_verifier=nli_verifier,
            use_nli=use_nli,
            question_context=question_context,
            enable_nli_scoping=enable_nli_scoping,
        )
        nli_claim_results = [cv.nli_result for cv in combined_results if cv.nli_result is not None]
        if use_abstention:
            decision = decide_combined_abstention(
                claim_verifications=combined_results,
                cleaned_answer=extraction.cleaned_answer,
                min_supported_ratio=min_supported_ratio,
                abstain_on_critical_failure=abstain_on_critical_failure,
            )
        else:
            # Verification-only configurations (E3 / E4) record accepted vs rejected claims
            # separately without rewriting or abstaining on the generated answer.
            decision = AbstentionDecision(
                decision=DecisionType.ANSWER,
                reason="Abstention disabled; per-claim verification results recorded separately.",
                supported_claim_ids=[cv.claim_id for cv in combined_results if cv.claim_accepted],
                removed_claim_ids=[cv.claim_id for cv in combined_results if not cv.claim_accepted],
                final_answer=extraction.cleaned_answer,
            )
    else:
        # Legacy E0 / E1 / E2 independent baseline paths
        if use_nli and extraction.claims:
            verifier = nli_verifier or LocalNLIVerifier()
            nli_pair_results, nli_claim_results = verifier.verify_claim_mappings(mappings, evidence_chunks)

        if use_deterministic and extraction.claims:
            det_results = run_deterministic_checks(mappings, evidence_chunks)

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
        combined_claim_results=combined_results,
        abstention_decision=decision,
        total_verification_latency_ms=total_ms,
    )


def run_pipeline_config(
    answer: str,
    evidence_chunks: Sequence[Any],
    config_id: str,
    nli_verifier: Optional[LocalNLIVerifier] = None,
    question_context: Optional[str] = None,
    min_supported_ratio: float = DEFAULT_MIN_SUPPORTED_RATIO,
    abstain_on_critical_failure: bool = True,
    enable_nli_scoping: bool = True,
) -> VerificationReport:
    """Executes one of the named E0-E5 Step 7 experimental configurations (with optional scoping ablation)."""
    if config_id not in EXPERIMENT_CONFIGS:
        raise ValueError(f"Unknown config_id {config_id!r}; expected one of {sorted(EXPERIMENT_CONFIGS)}")
    cfg = EXPERIMENT_CONFIGS[config_id]
    cfg_label = (
        f"{config_id}_unscoped"
        if (not enable_nli_scoping and cfg["use_attribute_verifier"] and cfg["use_nli"])
        else config_id
    )
    return verify_answer(
        answer=answer,
        evidence_chunks=evidence_chunks,
        config_name=cfg_label,
        use_nli=cfg["use_nli"],
        use_deterministic=cfg["use_deterministic"],
        use_attribute_verifier=cfg["use_attribute_verifier"],
        use_abstention=cfg["use_abstention"],
        nli_verifier=nli_verifier,
        question_context=question_context,
        min_supported_ratio=min_supported_ratio,
        abstain_on_critical_failure=abstain_on_critical_failure,
        enable_nli_scoping=enable_nli_scoping,
    )
