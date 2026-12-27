"""
Step 7: Combined Attribute-Aware + Semantic Verification and Selective Abstention.

Integrates Components A-C + Steps 1-5 deterministic attribute-aware verifiers +
Step 6 local NLI verification into an explainable, auditable fusion policy:
  - Preserves every individual verifier output without collapsing into one opaque score.
  - Distinguishes verified support, direct contradiction, technical attribute mismatch,
    unsupported strengthening, information loss/weakening, missing evidence, extraction
    uncertainty, non-applicable checks, and model inference failures.
  - Applies scope-aware NLI filtering (release, spec/clause, entity, and Step-4-aligned
    conditional branches) inside E4/E5 without modifying the independent E2 NLI baseline.
  - Implements selective answering (`answer`, `partial_answer`, `abstain`) while keeping
    raw verification metrics separate from abstention policy decisions.
"""

import re
import time
from typing import Any, Dict, List, Optional, Sequence, Tuple

from research.verification.attribute_extractor import (
    _entities_compatible,
    extract_claim_attributes,
    verify_entity_parameter_binding,
)
from research.verification.citation_check import check_citation
from research.verification.condition_verification import (
    extract_condition_clauses,
    verify_conditional_scope,
)
from research.verification.evidence_mapping import get_mapped_chunks
from research.verification.modality_verification import (
    extract_modality_statements,
    verify_normative_modality,
)
from research.verification.nli_verifier import LocalNLIVerifier, aggregate_claim_nli
from research.verification.numeric_consistency import (
    extract_numeric_constraints,
    verify_numeric_consistency,
)
from research.verification.release_verification import (
    extract_clause_ids,
    extract_spec_numbers,
    normalize_release_label,
    passages_from_mapped_chunks,
    verify_release_consistency,
)
from research.verification.schemas import (
    AbstentionDecision,
    BindingStatus,
    CombinedClaimVerification,
    ConditionRelationType,
    DecisionType,
    EvidenceMapping,
    ExtractedClaim,
    FusionVerdictType,
    MappingStatus,
    ModalityRelationType,
    NLILabel,
    NLIVerificationResult,
    ReleaseEvidencePassage,
    ReleaseRelationType,
    VerifierCheckRecord,
)
from research.verification.version_check import extract_releases_from_text

# ---------------------------------------------------------------------------
# Uncalibrated Heuristic Thresholds (pending calibration-split sensitivity sweep)
# See paper/research_log.md [LOG-19].
# ---------------------------------------------------------------------------
DEFAULT_NLI_ENTAILMENT_THRESHOLD = 0.50
DEFAULT_MIN_SUPPORTED_RATIO = 0.50

# Discourse openers indicating a surviving claim would be dangling/incomplete if its
# preceding context claim was removed during partial answering.
_DANGLING_OPENER_RE = re.compile(
    r"^\s*(?:otherwise|however|furthermore|moreover|additionally|similarly|"
    r"conversely|therefore|thus|hence|consequently|in\s+that\s+case|"
    r"it\s+also|they\s+also|this\s+(?:value|parameter|timer|limit))\b",
    re.IGNORECASE,
)

# Verdict categories considered severe enough to block partial answering when present
# on a critical claim.
_CRITICAL_BLOCK_VERDICTS = {
    FusionVerdictType.DIRECT_CONTRADICTION,
    FusionVerdictType.TECHNICAL_ATTRIBUTE_MISMATCH,
    FusionVerdictType.UNSUPPORTED_STRENGTHENING,
    FusionVerdictType.MODEL_INFERENCE_FAILURE,
}


def _heuristic_reliability_score(
    verdict: FusionVerdictType,
    nli_result: Optional[NLIVerificationResult],
    det_matched_count: int,
    det_applicable_count: int,
) -> float:
    """
    Computes an explicitly UNCALIBRATED heuristic summary score in [0.0, 1.0]
    strictly for downstream ranking/sweep inspection. Never report as a calibrated probability.
    """
    if verdict in {
        FusionVerdictType.DIRECT_CONTRADICTION,
        FusionVerdictType.TECHNICAL_ATTRIBUTE_MISMATCH,
        FusionVerdictType.UNSUPPORTED_STRENGTHENING,
        FusionVerdictType.MODEL_INFERENCE_FAILURE,
    }:
        return 0.05
    if verdict == FusionVerdictType.MISSING_EVIDENCE:
        return 0.20
    if verdict == FusionVerdictType.EXTRACTION_UNCERTAINTY:
        return 0.35
    if verdict == FusionVerdictType.INFORMATION_LOSS_WEAKENING:
        return 0.45

    nli_ent = 0.0
    if nli_result is not None and nli_result.inference_status == "ok":
        nli_ent = float(nli_result.scores.get(NLILabel.ENTAILMENT.value, 0.0))
    det_ratio = (det_matched_count / det_applicable_count) if det_applicable_count > 0 else 0.75
    if nli_result is None or nli_result.inference_status != "ok":
        return round(min(0.95, 0.55 + 0.40 * det_ratio), 4)
    return round(min(0.99, 0.5 * nli_ent + 0.5 * det_ratio), 4)


def _scope_passages_for_nli(
    claim_text: str,
    mapped_passages: Sequence[ReleaseEvidencePassage],
    cond_res_matched_span: Optional[str] = None,
    question_context: Optional[str] = None,
) -> Tuple[List[Tuple[str, str, List[str], List[str]]], str]:
    """
    Applies Step 7 Part C scope-aware evidence filtering before NLI aggregation
    (used ONLY in E4/E5; E2 NLI-only baseline remains untouched):
      1. If claim/question specifies release(s) and matching-release passages exist,
         exclude passages from strictly different releases so legitimate evolution in
         other releases does not cause spurious NLI contradiction.
      2. If claim/question specifies TS spec or clause and matching passages exist,
         scope to those passages.
      3. If Step 4 (`condition_verification`) aligned all claim clauses to specific
         evidence branch span(s), evaluate NLI on those aligned branch span(s) rather
         than unrelated `else`/sibling branches inside the same chunk.

    Returns ([(premise_text, eid, specs, rels), ...], scoping_note).
    """
    if not mapped_passages:
        return [], "no_mapped_passages"

    notes: List[str] = []
    filtered = [p for p in mapped_passages if p.text and p.text.strip()]

    target_rels = extract_releases_from_text(claim_text) or extract_releases_from_text(question_context or "")
    if target_rels:
        rel_matched = [
            p for p in filtered
            if (normalize_release_label(p.release_version) in target_rels)
        ]
        if rel_matched and len(rel_matched) < len(filtered):
            filtered = rel_matched
            notes.append(f"release_scoped:{','.join(target_rels)}")

    target_specs = extract_spec_numbers(claim_text) or extract_spec_numbers(question_context or "")
    if target_specs:
        spec_matched = [p for p in filtered if p.ts_number and p.ts_number.strip() in target_specs]
        if spec_matched and len(spec_matched) < len(filtered):
            filtered = spec_matched
            notes.append(f"spec_scoped:{','.join(target_specs)}")

    target_clauses = extract_clause_ids(claim_text) or extract_clause_ids(question_context or "")
    if target_clauses:
        cl_matched = [p for p in filtered if p.clause_id and p.clause_id.strip() in target_clauses]
        if cl_matched and len(cl_matched) < len(filtered):
            filtered = cl_matched
            notes.append(f"clause_scoped:{','.join(target_clauses)}")

    # Entity-level passage filtering: if claim names one clear subject entity (e.g., UE)
    # and passages split cleanly between compatible vs incompatible entities, keep compatible.
    c_ents = extract_claim_attributes(claim_text).entities
    if len(c_ents) == 1:
        from research.verification.attribute_extractor import extract_entities as _ex_ents

        ent_matched = []
        for p in filtered:
            p_ents = _ex_ents(p.text)
            if not p_ents or any(_entities_compatible(c_ents[0], pe) for pe in p_ents):
                ent_matched.append(p)
        if ent_matched and len(ent_matched) < len(filtered):
            filtered = ent_matched
            notes.append(f"entity_scoped:{c_ents[0]}")

    # Branch-level scoping when Step 4 aligned to an exact conditional branch span
    if cond_res_matched_span and cond_res_matched_span.strip():
        first_p = filtered[0]
        # Preserve original passage text alongside or scoped? Replace long multi-branch
        # passage with the aligned branch span only when the passage actually contains it
        # and is noticeably longer (indicating alternative sibling branches).
        for p in filtered:
            if len(p.text) > len(cond_res_matched_span) + 40:
                notes.append("branch_scoped")
                return [(
                    cond_res_matched_span.strip(),
                    p.evidence_id,
                    [p.ts_number] if p.ts_number else [],
                    [p.release_version] if p.release_version else [],
                )], ";".join(notes) or "scoped"
        first_p = first_p

    out = [
        (
            p.text.strip(),
            p.evidence_id,
            [p.ts_number] if p.ts_number else [],
            [p.release_version] if p.release_version else [],
        )
        for p in filtered
    ]
    return out, (";".join(notes) if notes else "all_mapped_passages")


def _extract_aligned_branch_span(cond_res) -> Optional[str]:
    """Extracts concatenated aligned evidence branch text if every comparison matched cleanly."""
    if cond_res.status != BindingStatus.MATCHED or not cond_res.comparisons:
        return None
    spans: List[str] = []
    for d in cond_res.comparisons:
        if d.matched_evidence_clause and d.matched_evidence_clause.source_span:
            spans.append(d.matched_evidence_clause.source_span.strip())
    if not spans:
        return None
    return "\n".join(dict.fromkeys(spans))


def fuse_claim_verdicts(
    claim: ExtractedClaim,
    mapping: EvidenceMapping,
    cit_res: Dict[str, Any],
    attr_res,
    num_res,
    mod_res,
    cond_res,
    rel_res,
    nli_res: Optional[NLIVerificationResult],
    use_nli: bool,
    scoped_eids: Sequence[str],
    nli_entailment_threshold: float = DEFAULT_NLI_ENTAILMENT_THRESHOLD,
) -> CombinedClaimVerification:
    """
    Explainable, rule-based fusion policy combining citation mapping, Steps 1-5
    deterministic verifiers, and scoped Step 6 NLI results into a structured
    CombinedClaimVerification record.
    """
    eids = list(mapping.evidence_chunk_ids)

    # Check applicability so non-applicable checks never penalize a claim (Part B)
    claim_attr_parsed = extract_claim_attributes(claim.text)
    attr_applicable = bool(claim_attr_parsed.bindings)

    claim_num_parsed = extract_numeric_constraints(claim.text)
    num_applicable = bool(claim_num_parsed)

    claim_mod_parsed = extract_modality_statements(claim.text)
    mod_applicable = bool(claim_mod_parsed)

    claim_cond_parsed = extract_condition_clauses(claim.text, is_evidence=False)
    cond_applicable = bool(
        claim_cond_parsed
        and any(c.guards or c.exceptions or c.uncertain_reason for c in claim_cond_parsed)
    )

    rel_applicable = bool(
        rel_res.claim_releases
        or rel_res.question_releases
        or rel_res.evidence_releases_present
    )

    def _rec_from_status(
        name: str,
        applicable: bool,
        status: BindingStatus,
        rel_type: Optional[str],
        errs: List[str],
        uncs: List[str],
        summary: str,
    ) -> VerifierCheckRecord:
        if not applicable and status in {BindingStatus.MATCHED, BindingStatus.MISSING_EVIDENCE}:
            return VerifierCheckRecord(
                verifier_name=name,
                applicable=False,
                status="not_applicable",
                relation_type=rel_type,
                evidence_ids=eids,
                summary=f"{name} check not applicable to this claim.",
            )
        return VerifierCheckRecord(
            verifier_name=name,
            applicable=applicable,
            status=status.value,
            relation_type=rel_type,
            evidence_ids=eids,
            error_categories=errs,
            uncertainty_reasons=uncs,
            summary=summary,
        )

    cit_record = VerifierCheckRecord(
        verifier_name="citation",
        applicable=True,
        status="matched" if cit_res["citation_valid"] else "mismatch",
        evidence_ids=eids,
        error_categories=list(cit_res["flags"]) if not cit_res["citation_valid"] else [],
        summary="Valid citation mapping." if cit_res["citation_valid"] else "; ".join(cit_res["flags"]),
    )

    attr_errs = [d.mismatch_type or "attribute_mismatch" for d in attr_res.comparisons if d.status == BindingStatus.MISMATCH]
    attr_uncs = [d.reason for d in attr_res.comparisons if d.status == BindingStatus.EXTRACTION_UNCERTAIN]
    attr_rec = _rec_from_status(
        "entity_attribute",
        attr_applicable,
        attr_res.status,
        None,
        attr_errs,
        attr_uncs,
        attr_res.summary,
    )

    num_errs = [
        (d.mismatch_type or "numeric_mismatch")
        for d in num_res.comparisons
        if d.status == BindingStatus.MISMATCH
    ]
    num_uncs = [d.reason for d in num_res.comparisons if d.status == BindingStatus.EXTRACTION_UNCERTAIN]
    num_rec = _rec_from_status(
        "numeric",
        num_applicable,
        num_res.status,
        None,
        num_errs,
        num_uncs,
        num_res.summary,
    )

    mod_errs = [
        d.relation_type.value
        for d in mod_res.comparisons
        if d.status == BindingStatus.MISMATCH
    ]
    mod_uncs = [d.reason for d in mod_res.comparisons if d.status == BindingStatus.EXTRACTION_UNCERTAIN]
    mod_rec = _rec_from_status(
        "modality",
        mod_applicable,
        mod_res.status,
        mod_errs[0] if mod_errs else None,
        mod_errs,
        mod_uncs,
        mod_res.summary,
    )

    cond_errs = [
        d.relation_type.value
        for d in cond_res.comparisons
        if d.status == BindingStatus.MISMATCH
    ]
    cond_uncs = [cc.uncertain_reason for cc in cond_res.claim_clauses if cc.uncertain_reason]
    cond_rec = _rec_from_status(
        "condition",
        cond_applicable,
        cond_res.status,
        cond_res.relation_type.value,
        cond_errs,
        cond_uncs,
        cond_res.summary,
    )

    rel_errs = [rel_res.relation_type.value] if rel_res.status == BindingStatus.MISMATCH else []
    rel_uncs = list(rel_res.flags) if rel_res.status == BindingStatus.EXTRACTION_UNCERTAIN else []
    rel_rec = _rec_from_status(
        "release",
        rel_applicable,
        rel_res.status,
        rel_res.relation_type.value,
        rel_errs,
        rel_uncs,
        rel_res.summary,
    )

    verifier_outputs: Dict[str, VerifierCheckRecord] = {
        "citation": cit_record,
        "entity_attribute": attr_rec,
        "numeric": num_rec,
        "modality": mod_rec,
        "condition": cond_rec,
        "release": rel_rec,
    }

    if use_nli and nli_res is not None:
        verifier_outputs["nli"] = VerifierCheckRecord(
            verifier_name="nli",
            applicable=True,
            status=nli_res.inference_status if nli_res.inference_status != "ok" else nli_res.label.value,
            relation_type=nli_res.aggregation_strategy,
            evidence_ids=list(scoped_eids) or list(nli_res.evidence_chunk_ids),
            error_categories=(
                [nli_res.error_message or "inference_error"]
                if nli_res.inference_status == "inference_error"
                else ([nli_res.label.value] if nli_res.label == NLILabel.CONTRADICTION else [])
            ),
            scores=dict(nli_res.scores),
            raw_logits=dict(nli_res.raw_logits),
            summary=f"model={nli_res.model_name}, status={nli_res.inference_status}, label={nli_res.label.value}",
        )
    else:
        verifier_outputs["nli"] = VerifierCheckRecord(
            verifier_name="nli",
            applicable=False,
            status="not_applicable",
            summary="NLI disabled in this configuration.",
        )

    det_records = [attr_rec, num_rec, mod_rec, cond_rec, rel_rec]
    det_applicable = [r for r in det_records if r.applicable]
    det_matched_cnt = sum(1 for r in det_applicable if r.status == BindingStatus.MATCHED.value)
    det_uncertain_cnt = sum(1 for r in det_applicable if r.status == BindingStatus.EXTRACTION_UNCERTAIN.value)
    det_missing_cnt = sum(1 for r in det_applicable if r.status == BindingStatus.MISSING_EVIDENCE.value)

    def _finish(
        verdict: FusionVerdictType,
        accepted: bool,
        fidelity_ok: bool,
        reasons: List[str],
        rule: str,
        compensated: bool = False,
    ) -> CombinedClaimVerification:
        return CombinedClaimVerification(
            claim_id=claim.claim_id,
            claim_text=claim.text,
            is_critical=claim.is_critical,
            citation_ids=list(claim.inline_citations),
            evidence_chunk_ids=eids,
            verdict=verdict,
            claim_accepted=accepted,
            technical_fidelity_preserved=fidelity_ok,
            heuristic_reliability_score=_heuristic_reliability_score(
                verdict, nli_res if use_nli else None, det_matched_cnt, len(det_applicable)
            ),
            nli_compensated_uncertainty=compensated,
            verifier_outputs=verifier_outputs,
            nli_result=nli_res if use_nli else None,
            scoped_evidence_ids=list(scoped_eids),
            rejected_reasons=list(dict.fromkeys(reasons)),
            fusion_rule_triggered=rule,
        )

    # Rule 1: Invalid / unmapped citation cannot verify factual claims
    if not cit_res["citation_valid"]:
        return _finish(
            FusionVerdictType.MISSING_EVIDENCE,
            False,
            False,
            list(cit_res["flags"]),
            "R1_invalid_or_missing_citation",
        )

    # Rule 2: Classify deterministic mismatches without letting high NLI override them (Part B)
    direct_contra_reasons: List[str] = []
    attr_mismatch_reasons: List[str] = []
    strengthening_reasons: List[str] = []
    weakening_reasons: List[str] = []

    if mod_res.status == BindingStatus.MISMATCH:
        for d in mod_res.comparisons:
            if d.status != BindingStatus.MISMATCH:
                continue
            rt = d.relation_type
            if rt in {ModalityRelationType.POLARITY_REVERSAL, ModalityRelationType.NEGATION_SCOPE_MISMATCH}:
                direct_contra_reasons.append(f"modality:{rt.value}")
            elif rt == ModalityRelationType.UNSUPPORTED_STRENGTHENING:
                strengthening_reasons.append("modality:unsupported_strengthening")
            elif rt == ModalityRelationType.UNSUPPORTED_WEAKENING:
                weakening_reasons.append(f"modality:{rt.value}")
            else:
                attr_mismatch_reasons.append(f"modality:{rt.value}")

    if cond_res.status == BindingStatus.MISMATCH:
        rt = cond_res.relation_type
        if rt in {
            ConditionRelationType.CONDITION_CONTRADICTION,
            ConditionRelationType.BRANCH_MISATTRIBUTION,
            ConditionRelationType.EXCEPTION_OMISSION,
        }:
            direct_contra_reasons.append(f"condition:{rt.value}")
        elif rt == ConditionRelationType.OVERSPECIFICATION:
            strengthening_reasons.append("condition:overspecification")
        elif rt == ConditionRelationType.UNSUPPORTED_GENERALIZATION:
            weakening_reasons.append("condition:unsupported_generalization")

    if rel_res.status == BindingStatus.MISMATCH:
        rt = rel_res.relation_type
        if rt in {
            ReleaseRelationType.SUPPORTED_IN_OTHER_RELEASE_ONLY,
            ReleaseRelationType.UNSUPPORTED_ABSENCE_CLAIM,
        }:
            direct_contra_reasons.append(f"release:{rt.value}")
        elif rt == ReleaseRelationType.SAME_RELEASE_CONFLICT:
            # v2 fix ([LOG-32]): Do not double-escalate echoed sub-verifier mismatches
            # (attr/num/mod/cond) into release:same_release_conflict direct contradictions;
            # let the triggering sub-verifier determine R2/R3/R4/R5 directly.
            is_pure_subverifier_echo = (
                "subverifier_mismatch_echo" in (rel_res.flags or [])
                and "action_verb_antonym_conflict" not in (rel_res.flags or [])
            )
            only_strength_or_weakening_shift = (
                bool(strengthening_reasons or weakening_reasons)
                and not direct_contra_reasons
                and attr_res.status != BindingStatus.MISMATCH
                and (num_res.status != BindingStatus.MISMATCH or all((d.mismatch_type == "role_or_extremum_mismatch") for d in num_res.comparisons if d.status == BindingStatus.MISMATCH))
                and not rel_res.multi_release_evidence
            )
            if not is_pure_subverifier_echo and not only_strength_or_weakening_shift:
                direct_contra_reasons.append(f"release:{rt.value}")
        elif rt == ReleaseRelationType.MISSING_RELEASE_QUALIFIER:
            attr_mismatch_reasons.append("release:missing_release_qualifier")

    if num_res.status == BindingStatus.MISMATCH:
        for d in num_res.comparisons:
            if d.status != BindingStatus.MISMATCH:
                continue
            mt = d.mismatch_type or "numeric_mismatch"
            if mt in {
                "value_mismatch",
                "inequality_direction_mismatch",
                "boundary_inclusivity_mismatch",
            }:
                direct_contra_reasons.append(f"numeric:{mt}")
            elif mt == "role_or_extremum_mismatch":
                if "strengthen" in (d.reason or "").lower():
                    strengthening_reasons.append("numeric:unsupported_strengthening")
                elif "weaken" in (d.reason or "").lower():
                    weakening_reasons.append("numeric:information_loss_weakening")
                else:
                    attr_mismatch_reasons.append("numeric:role_or_extremum_mismatch")
            else:
                attr_mismatch_reasons.append(f"numeric:{mt}")

    if attr_res.status == BindingStatus.MISMATCH:
        for d in attr_res.comparisons:
            if d.status == BindingStatus.MISMATCH:
                attr_mismatch_reasons.append(f"attr:{d.mismatch_type or 'mismatch'}")

    if direct_contra_reasons:
        return _finish(
            FusionVerdictType.DIRECT_CONTRADICTION,
            False,
            False,
            direct_contra_reasons + attr_mismatch_reasons,
            "R2_deterministic_direct_contradiction",
        )
    if attr_mismatch_reasons:
        return _finish(
            FusionVerdictType.TECHNICAL_ATTRIBUTE_MISMATCH,
            False,
            False,
            attr_mismatch_reasons,
            "R3_deterministic_attribute_mismatch",
        )
    if strengthening_reasons:
        return _finish(
            FusionVerdictType.UNSUPPORTED_STRENGTHENING,
            False,
            False,
            strengthening_reasons,
            "R4_deterministic_unsupported_strengthening",
        )
    if weakening_reasons:
        # Preserve distinction: information loss / weakening is not a factual contradiction,
        # yet sacrifices technical specification fidelity -> rejected cleanly as weakening.
        return _finish(
            FusionVerdictType.INFORMATION_LOSS_WEAKENING,
            False,
            False,
            weakening_reasons,
            "R5_deterministic_information_loss_weakening",
        )

    # Rule 6: NLI failure vs NLI semantic contradiction vs NLI entailment / neutral
    if use_nli and nli_res is not None:
        if nli_res.inference_status == "inference_error":
            return _finish(
                FusionVerdictType.MODEL_INFERENCE_FAILURE,
                False,
                True,
                [f"nli_inference_error:{nli_res.error_message or 'unknown'}"],
                "R6_nli_model_inference_failure",
            )

        nli_ent = float(nli_res.scores.get(NLILabel.ENTAILMENT.value, 0.0))

        if nli_res.inference_status == "ok" and nli_res.label == NLILabel.CONTRADICTION:
            return _finish(
                FusionVerdictType.DIRECT_CONTRADICTION,
                False,
                False,
                ["nli:scoped_contradiction"],
                "R7_nli_semantic_contradiction",
            )

        if nli_res.inference_status == "ok" and nli_res.label == NLILabel.ENTAILMENT and nli_ent >= nli_entailment_threshold:
            # Allow sufficiently supported NLI entailment to compensate for deterministic
            # extraction uncertainty (and condition-parser non-alignment when core entity/
            # modality/release grounded cleanly), without overriding missing critical specs/numbers.
            hard_missing = [
                r.verifier_name
                for r in det_applicable
                if r.status == BindingStatus.MISSING_EVIDENCE.value
                and r.verifier_name in {"numeric", "release", "entity_attribute"}
            ]
            # Always block if explicit release evidence is missing, or if critical attributes
            # are missing with zero deterministic alignment.
            if (rel_res.claim_releases and rel_rec.status == BindingStatus.MISSING_EVIDENCE.value) or (
                hard_missing and det_matched_cnt == 0
            ):
                return _finish(
                    FusionVerdictType.MISSING_EVIDENCE,
                    False,
                    True,
                    [f"missing_evidence:{','.join(hard_missing or ['release'])}"],
                    "R8_nli_entailment_blocked_by_ungrounded_attributes",
                )
            comp = det_uncertain_cnt > 0
            return _finish(
                FusionVerdictType.VERIFIED_SUPPORT,
                True,
                True,
                [],
                "R9_nli_compensated_uncertainty" if comp else "R9_combined_support",
                compensated=comp,
            )

        # Scoped NLI returned NEUTRAL (or below entailment cutoff):
        # Accept ONLY when >=2 applicable core deterministic checks matched with zero missing/uncertain
        # critical attributes (e.g., indented 3GPP 1>/2>/3> procedures in Q-008/Q-010).
        if (
            det_missing_cnt == 0
            and det_matched_cnt >= 2
            and rel_rec.status in {BindingStatus.MATCHED.value, "not_applicable"}
        ):
            return _finish(
                FusionVerdictType.VERIFIED_SUPPORT,
                True,
                True,
                [],
                "R10_structured_match_over_nli_neutral",
            )

        if det_uncertain_cnt > 0 and det_missing_cnt == 0:
            return _finish(
                FusionVerdictType.EXTRACTION_UNCERTAINTY,
                False,
                True,
                ["extraction_uncertainty_with_nli_neutral"],
                "R11_extraction_uncertainty",
            )

        miss_tags = [
            f"{r.verifier_name}:missing_evidence"
            for r in det_applicable
            if r.status == BindingStatus.MISSING_EVIDENCE.value
        ] or ["nli:neutral_insufficient"]
        return _finish(
            FusionVerdictType.MISSING_EVIDENCE,
            False,
            True,
            miss_tags,
            "R12_insufficient_evidence",
        )

    # Rule 7: Attribute-only configuration (E3: use_nli=False)
    if not det_applicable:
        return _finish(
            FusionVerdictType.NOT_APPLICABLE,
            True,
            True,
            [],
            "R13_no_applicable_deterministic_checks",
        )
    core_uncertain = any(
        r.status == BindingStatus.EXTRACTION_UNCERTAIN.value
        for r in [num_rec, mod_rec, cond_rec, rel_rec]
        if r.applicable
    )
    if det_missing_cnt == 0 and (
        (det_matched_cnt >= 1 and det_uncertain_cnt == 0)
        or (det_matched_cnt >= 3 and not core_uncertain and rel_rec.status in {BindingStatus.MATCHED.value, "not_applicable"})
    ):
        return _finish(
            FusionVerdictType.VERIFIED_SUPPORT,
            True,
            True,
            [],
            "R14_attribute_only_verified_support",
        )
    if det_uncertain_cnt > 0 and det_missing_cnt == 0:
        return _finish(
            FusionVerdictType.EXTRACTION_UNCERTAINTY,
            False,
            True,
            [f"{r.verifier_name}:extraction_uncertain" for r in det_applicable if r.status == BindingStatus.EXTRACTION_UNCERTAIN.value],
            "R15_attribute_only_extraction_uncertainty",
        )
    miss_tags = [
        f"{r.verifier_name}:missing_evidence"
        for r in det_applicable
        if r.status == BindingStatus.MISSING_EVIDENCE.value
    ] or ["attribute_only:insufficient_evidence"]
    return _finish(
        FusionVerdictType.MISSING_EVIDENCE,
        False,
        True,
        miss_tags,
        "R16_attribute_only_missing_evidence",
    )


def verify_claims_combined(
    claims: Sequence[ExtractedClaim],
    mappings: Sequence[EvidenceMapping],
    evidence_chunks: Sequence[Any],
    nli_verifier: Optional[LocalNLIVerifier] = None,
    use_nli: bool = True,
    question_context: Optional[str] = None,
    nli_entailment_threshold: float = DEFAULT_NLI_ENTAILMENT_THRESHOLD,
    enable_nli_scoping: bool = True,
) -> List[CombinedClaimVerification]:
    """
    Runs Steps 1-5 deterministic verifiers + scope-filtered Step 6 NLI and fuses
    all per-claim evidence transparently (no gold answers/evidence IDs used).
    """
    map_by_id = {m.claim_id: m for m in mappings}
    all_passages = passages_from_mapped_chunks(evidence_chunks)
    passage_by_id = {p.evidence_id: p for p in all_passages}

    results: List[CombinedClaimVerification] = []
    verifier = nli_verifier or (LocalNLIVerifier() if use_nli else None)

    for claim in claims:
        t0 = time.perf_counter()
        mapping = map_by_id.get(claim.claim_id) or EvidenceMapping(
            claim_id=claim.claim_id,
            claim_text=claim.text,
            mapping_status=MappingStatus.UNASSIGNED,
        )

        mapped_chunks = get_mapped_chunks(mapping, evidence_chunks)
        mapped_passages = [
            passage_by_id.get(c.metadata.chunk_id)
            or ReleaseEvidencePassage(
                evidence_id=c.metadata.chunk_id,
                text=c.text,
                release_version=getattr(c.metadata, "release_version", None),
                ts_number=getattr(c.metadata, "ts_number", None),
                clause_id=getattr(c.metadata, "clause_id", None),
                source_type=(
                    c.metadata.source_type.value
                    if hasattr(c.metadata.source_type, "value")
                    else str(getattr(c.metadata, "source_type", "corpus"))
                ),
            )
            for c in mapped_chunks
        ]
        ev_texts = [p.text for p in mapped_passages if p.text.strip()]

        cit_res = check_citation(mapping)
        attr_res = verify_entity_parameter_binding(claim.claim_id, claim.text, ev_texts)
        num_res = verify_numeric_consistency(claim.claim_id, claim.text, ev_texts)
        mod_res = verify_normative_modality(claim.claim_id, claim.text, ev_texts)
        cond_res = verify_conditional_scope(
            claim.claim_id, claim.text, ev_texts, question_context=question_context
        )
        rel_res = verify_release_consistency(
            claim.claim_id,
            claim.text,
            mapped_passages,
            question_context=question_context,
        )

        nli_agg: Optional[NLIVerificationResult] = None
        scoped_eids: List[str] = []
        if use_nli and verifier is not None and cit_res["citation_valid"]:
            if enable_nli_scoping:
                aligned_span = _extract_aligned_branch_span(cond_res)
                scoped_inputs, scope_note = _scope_passages_for_nli(
                    claim.text,
                    mapped_passages,
                    cond_res_matched_span=aligned_span,
                    question_context=question_context,
                )
            else:
                scoped_inputs = [
                    (
                        p.text.strip(),
                        p.evidence_id,
                        [p.ts_number] if p.ts_number else [],
                        [p.release_version] if p.release_version else [],
                    )
                    for p in mapped_passages
                    if p.text and p.text.strip()
                ]
                scope_note = "unscoped"
            scoped_eids = [x[1] for x in scoped_inputs if x[1]]
            pair_nli = [
                verifier.verify_pair(
                    claim_id=claim.claim_id,
                    premise=prem,
                    hypothesis=claim.text,
                    evidence_chunk_id=eid or None,
                    source_specs=specs,
                    releases=rels,
                )
                for prem, eid, specs, rels in scoped_inputs
            ]
            nli_agg = aggregate_claim_nli(
                pair_nli,
                strategy=f"{'scoped' if enable_nli_scoping else 'unscoped'}:{scope_note}",
            )
        elif use_nli and not cit_res["citation_valid"]:
            nli_agg = NLIVerificationResult(
                claim_id=claim.claim_id,
                evidence_chunk_id=None,
                label=NLILabel.NEUTRAL,
                scores={},
                raw_logits={},
                model_name="skipped_no_mapped_evidence",
                inference_status="skipped_no_mapped_evidence",
            )

        fused = fuse_claim_verdicts(
            claim=claim,
            mapping=mapping,
            cit_res=cit_res,
            attr_res=attr_res,
            num_res=num_res,
            mod_res=mod_res,
            cond_res=cond_res,
            rel_res=rel_res,
            nli_res=nli_agg,
            use_nli=use_nli,
            scoped_eids=scoped_eids,
            nli_entailment_threshold=nli_entailment_threshold,
        )
        fused = fused.model_copy(
            update={"latency_ms": round((time.perf_counter() - t0) * 1000.0, 3)}
        )
        results.append(fused)

    return results


def decide_combined_abstention(
    claim_verifications: Sequence[CombinedClaimVerification],
    cleaned_answer: str = "",
    # Uncalibrated default ratio threshold pending calibration-set sweep [LOG-19]
    min_supported_ratio: float = DEFAULT_MIN_SUPPORTED_RATIO,
    abstain_on_critical_failure: bool = True,
) -> AbstentionDecision:
    """
    Selective answering & abstention policy over fused CombinedClaimVerification verdicts:
      - `answer`:         All non-N/A claims accepted (no rejections).
      - `partial_answer`: Essential claims pass, only safe/independent claims removed without
                          leaving a misleading or dangling fragment.
      - `abstain`:        No claims accepted, critical claim hit a severe mismatch/failure,
                          coverage < min_supported_ratio, or surviving text would be dangling.
    """
    if not claim_verifications:
        return AbstentionDecision(
            decision=DecisionType.ABSTAIN,
            reason="No verifiable claims were extracted from the generated answer.",
            supported_claim_ids=[],
            removed_claim_ids=[],
            final_answer="",
        )

    accepted = [cv for cv in claim_verifications if cv.claim_accepted]
    rejected = [cv for cv in claim_verifications if not cv.claim_accepted]

    accepted_ids = [cv.claim_id for cv in accepted]
    rejected_ids = [cv.claim_id for cv in rejected]
    total = len(claim_verifications)
    ratio = len(accepted) / total

    # 1. All claims accepted -> ANSWER
    if not rejected:
        final_txt = cleaned_answer.strip() if cleaned_answer.strip() else " ".join(cv.claim_text for cv in accepted)
        return AbstentionDecision(
            decision=DecisionType.ANSWER,
            reason=f"All {total} claim(s) passed combined verification.",
            supported_claim_ids=accepted_ids,
            removed_claim_ids=[],
            final_answer=final_txt,
        )

    # 2. Zero claims accepted -> ABSTAIN
    if not accepted:
        summary = "; ".join(f"{cv.claim_id}: {cv.verdict.value}" for cv in rejected)
        return AbstentionDecision(
            decision=DecisionType.ABSTAIN,
            reason=f"No claims passed combined verification ({summary}).",
            supported_claim_ids=[],
            removed_claim_ids=rejected_ids,
            final_answer="",
        )

    # 3. Critical claim hit severe contradiction, attribute mismatch, strengthening, or crash -> ABSTAIN
    critical_blocks = [
        cv for cv in rejected
        if cv.is_critical and cv.verdict in _CRITICAL_BLOCK_VERDICTS
    ]
    if abstain_on_critical_failure and critical_blocks:
        summary = "; ".join(
            f"{cv.claim_id}: {cv.verdict.value} ({','.join(cv.rejected_reasons)})"
            for cv in critical_blocks
        )
        return AbstentionDecision(
            decision=DecisionType.ABSTAIN,
            reason=f"Critical claim verification failure ({summary}).",
            supported_claim_ids=accepted_ids,
            removed_claim_ids=rejected_ids,
            final_answer="",
        )

    # 4. Support coverage below threshold -> ABSTAIN
    if ratio < min_supported_ratio:
        return AbstentionDecision(
            decision=DecisionType.ABSTAIN,
            reason=(
                f"Supported claim ratio {ratio:.2f} ({len(accepted)}/{total}) "
                f"is below threshold {min_supported_ratio:.2f}."
            ),
            supported_claim_ids=accepted_ids,
            removed_claim_ids=rejected_ids,
            final_answer="",
        )

    # 5. Guard against misleading/incomplete dangling fragments when removing earlier claims
    # Check if the first surviving claim starts with an anaphoric/contrastive discourse opener
    # referencing a claim that was dropped before it.
    first_accepted_idx = next(i for i, cv in enumerate(claim_verifications) if cv.claim_accepted)
    has_dropped_predecessor = any(not cv.claim_accepted for cv in claim_verifications[:first_accepted_idx])
    if has_dropped_predecessor and _DANGLING_OPENER_RE.match(accepted[0].claim_text):
        return AbstentionDecision(
            decision=DecisionType.ABSTAIN,
            reason=(
                f"Removing unsupported predecessor would leave surviving claim '{accepted[0].claim_id}' "
                "as a misleading dangling fragment."
            ),
            supported_claim_ids=accepted_ids,
            removed_claim_ids=rejected_ids,
            final_answer="",
        )

    # 6. Return genuinely useful supported claims -> PARTIAL_ANSWER
    rem_summary = "; ".join(
        f"{cv.claim_id}: {cv.verdict.value} [{','.join(cv.rejected_reasons)}]"
        for cv in rejected
    )
    return AbstentionDecision(
        decision=DecisionType.PARTIAL_ANSWER,
        reason=(
            f"Retained {len(accepted)}/{total} verified claim(s); "
            f"omitted {len(rejected)} unverified part(s) ({rem_summary})."
        ),
        supported_claim_ids=accepted_ids,
        removed_claim_ids=rejected_ids,
        final_answer=" ".join(cv.claim_text for cv in accepted),
    )
