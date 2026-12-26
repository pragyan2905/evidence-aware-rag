"""
Component E: Rule-Based Evidence-Aware Abstention Policy.

Combines claim extraction (A), evidence mapping (B), optional local NLI verdicts (C),
and optional deterministic technical checks (D) into one transparent decision:
  - answer:         All extracted claims pass verification.
  - partial_answer: Only supported claims are retained (when safe to omit failed ones).
  - abstain:        Insufficient evidence, critical contradiction/conflict, or coverage below threshold.

Designed with explicit, inspectable rules and configurable thresholds so risk-coverage
curves can be swept in Stage 4 without retraining or learned classifiers.
"""

from typing import Dict, List, Optional, Sequence, Tuple

from research.verification.schemas import (
    AbstentionDecision,
    DecisionType,
    DeterministicCheckResult,
    EvidenceMapping,
    ExtractedClaim,
    MappingStatus,
    NLILabel,
    NLIVerificationResult,
)

# Flags considered hard factual/technical failures on critical claims.
# See paper/research_log.md [LOG-11].
_CRITICAL_FAILURE_TAGS = {
    "nli_contradiction",
    "entity_value_mismatch",
    "version_claim_mismatch",
    "version_conflict_evidence",
}


def evaluate_claim_support(
    claim: ExtractedClaim,
    mapping: EvidenceMapping,
    nli_result: Optional[NLIVerificationResult] = None,
    det_result: Optional[DeterministicCheckResult] = None,
) -> Tuple[bool, List[str]]:
    """
    Determines whether a single claim passes verification and returns (is_supported, failure_reasons).
    """
    reasons: List[str] = []

    # 1. Citation/mapping validity
    if det_result is not None:
        if not det_result.citation_valid:
            reasons.extend(f for f in det_result.flags if f.startswith("citation_"))
        if not det_result.numeric_grounded:
            reasons.extend(f for f in det_result.flags if f.startswith("numeric_"))
        if not det_result.entity_consistent:
            reasons.extend(f for f in det_result.flags if f.startswith("entity_"))
        if not det_result.version_consistent:
            reasons.extend(f for f in det_result.flags if f.startswith("version_"))
    elif mapping.mapping_status != MappingStatus.MAPPED:
        reasons.append(f"mapping_{mapping.mapping_status.value}")

    # 2. Semantic NLI check (only evaluated when Component C ran)
    if nli_result is not None:
        if nli_result.label == NLILabel.CONTRADICTION:
            reasons.append("nli_contradiction")
        elif nli_result.label == NLILabel.NEUTRAL:
            reasons.append("nli_neutral_insufficient")

    # Deduplicate while preserving order
    unique_reasons = list(dict.fromkeys(reasons))
    return len(unique_reasons) == 0, unique_reasons


def decide_abstention(
    claims: Sequence[ExtractedClaim],
    mappings: Sequence[EvidenceMapping],
    nli_results: Optional[Sequence[NLIVerificationResult]] = None,
    det_results: Optional[Sequence[DeterministicCheckResult]] = None,
    cleaned_answer: str = "",
    # Manually chosen default selective cutoff (uncalibrated; swept via
    # research/evaluation/risk_coverage.py on calibration split). See paper/research_log.md [LOG-11].
    min_supported_ratio: float = 0.5,
    abstain_on_critical_failure: bool = True,
) -> AbstentionDecision:
    """
    Applies the rule-based selective answering policy over all claims in an answer.
    """
    if not claims:
        return AbstentionDecision(
            decision=DecisionType.ABSTAIN,
            reason="No verifiable claims were extracted from the generated answer.",
            supported_claim_ids=[],
            removed_claim_ids=[],
            final_answer="",
        )

    mapping_by_id: Dict[str, EvidenceMapping] = {m.claim_id: m for m in mappings}
    nli_by_id: Dict[str, NLIVerificationResult] = {r.claim_id: r for r in (nli_results or [])}
    det_by_id: Dict[str, DeterministicCheckResult] = {d.claim_id: d for d in (det_results or [])}

    supported_claims: List[ExtractedClaim] = []
    removed_claim_ids: List[str] = []
    reasons_by_claim: Dict[str, List[str]] = {}
    critical_failure_claims: List[str] = []

    for claim in claims:
        mapping = mapping_by_id.get(claim.claim_id)
        if mapping is None:
            removed_claim_ids.append(claim.claim_id)
            reasons_by_claim[claim.claim_id] = ["missing_evidence_mapping"]
            continue

        is_ok, fail_reasons = evaluate_claim_support(
            claim=claim,
            mapping=mapping,
            nli_result=nli_by_id.get(claim.claim_id),
            det_result=det_by_id.get(claim.claim_id),
        )

        if is_ok:
            supported_claims.append(claim)
        else:
            removed_claim_ids.append(claim.claim_id)
            reasons_by_claim[claim.claim_id] = fail_reasons
            if claim.is_critical and any(tag in _CRITICAL_FAILURE_TAGS for tag in fail_reasons):
                critical_failure_claims.append(claim.claim_id)

    supported_ids = [c.claim_id for c in supported_claims]
    total = len(claims)
    support_ratio = len(supported_claims) / total

    # 1. All claims supported -> full answer
    if not removed_claim_ids:
        final_text = cleaned_answer.strip() if cleaned_answer.strip() else " ".join(c.text for c in supported_claims)
        return AbstentionDecision(
            decision=DecisionType.ANSWER,
            reason=f"All {total} extracted claim(s) passed verification.",
            supported_claim_ids=supported_ids,
            removed_claim_ids=[],
            final_answer=final_text,
        )

    # 2. Zero claims supported -> abstain
    if not supported_claims:
        summary = "; ".join(f"{cid}: {','.join(rs)}" for cid, rs in reasons_by_claim.items())
        return AbstentionDecision(
            decision=DecisionType.ABSTAIN,
            reason=f"No claims passed verification ({summary}).",
            supported_claim_ids=[],
            removed_claim_ids=removed_claim_ids,
            final_answer="",
        )

    # 3. Critical claim directly contradicted or hit a parameter/release conflict -> abstain
    if abstain_on_critical_failure and critical_failure_claims:
        summary = "; ".join(
            f"{cid}: {','.join(reasons_by_claim[cid])}" for cid in critical_failure_claims
        )
        return AbstentionDecision(
            decision=DecisionType.ABSTAIN,
            reason=f"Critical claim verification failure ({summary}).",
            supported_claim_ids=supported_ids,
            removed_claim_ids=removed_claim_ids,
            final_answer="",
        )

    # 4. Too small a fraction of claims survived -> abstain
    if support_ratio < min_supported_ratio:
        return AbstentionDecision(
            decision=DecisionType.ABSTAIN,
            reason=(
                f"Supported claim ratio {support_ratio:.2f} "
                f"({len(supported_claims)}/{total}) is below threshold {min_supported_ratio:.2f}."
            ),
            supported_claim_ids=supported_ids,
            removed_claim_ids=removed_claim_ids,
            final_answer="",
        )

    # 5. Otherwise return supported portion only
    removed_summary = "; ".join(f"{cid}: {','.join(reasons_by_claim[cid])}" for cid in removed_claim_ids)
    return AbstentionDecision(
        decision=DecisionType.PARTIAL_ANSWER,
        reason=(
            f"Retained {len(supported_claims)}/{total} supported claim(s); "
            f"removed {len(removed_claim_ids)} ({removed_summary})."
        ),
        supported_claim_ids=supported_ids,
        removed_claim_ids=removed_claim_ids,
        final_answer=" ".join(c.text for c in supported_claims),
    )
