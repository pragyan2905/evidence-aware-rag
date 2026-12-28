"""
B3 / Section 2D: NLI-First Fusion with Aligned High-Precision Safeguards.

Exhaustive, deterministic 9-state decision table where:
  - Local DeBERTa NLI is the PRIMARY semantic support component.
  - Deterministic checks serve ONLY as scope-aligned technical safeguards.
  - Entity mismatch uses non-circular alignment (aligns remaining numeric/parameter/
    action tokens first so a mismatched entity cannot conceal itself).
  - Neutral NLI is NEVER converted to `verified_support` merely because two
    arbitrary deterministic checks matched.
  - Missing inline citations are tracked via the orthogonal `citation_failure`
    flag (never conflated with factual contradiction).
  - Simple lexical mismatch, low-confidence regex, extraction uncertainty, or
    mixed-release retrieval NEVER trigger a veto.

Reuses frozen v2 sub-verifiers read-only (`research/verification/*` untouched).
"""

import re
from typing import Any, Dict, List, Optional, Sequence, Tuple

from research.v3.schemas import (
    V3Claim,
    V3ClaimVerification,
    V3ConfigPolicy,
    V3EvidenceMapping,
    V3RecheckTrace,
    V3SafeguardOutcome,
    V3VerdictType,
)
from research.verification.attribute_extractor import _entities_compatible, extract_entities
from research.verification.condition_verification import verify_conditional_scope
from research.verification.modality_verification import verify_normative_modality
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
    BindingStatus,
    ConditionRelationType,
    ModalityRelationType,
    NLILabel,
    NLIVerificationResult,
    ReleaseRelationType,
)
from research.verification.version_check import extract_releases_from_text

_TECH_ID_RE = re.compile(r"\b(?:[a-z]+[A-Z][A-Za-z0-9-]*|[A-Za-z]+-[A-Za-z0-9-]+|T\d{3,4}|SIB\d+|SRB\d+)\b")
_PROC_ACTION_VERBS = {
    "clear", "set", "start", "stop", "restart", "reset", "suspend", "resume",
    "release", "establish", "add", "modify", "remove", "discard", "transmit",
    "receive", "drop", "ignore", "store", "initialize", "initialise", "report",
    "indicate", "configure", "enable", "disable", "activate", "deactivate",
}
_PROC_VERB_RE = re.compile(
    r"(?<![A-Za-z0-9-])(" + "|".join(sorted(_PROC_ACTION_VERBS)) + r")s?(?![A-Za-z0-9-])",
    re.IGNORECASE,
)


def _detect_unqualified_verb_release_evolution(
    claim_text: str,
    question_context: Optional[str],
    all_retrieved_chunks: Sequence[Any],
) -> bool:
    """
    Generalizable v3 verb-level cross-release evolution detector (frozen v2 untouched).

    Fires ONLY when:
      1. Both claim and question omit an explicit release qualifier.
      2. `all_retrieved_chunks` contains >=2 distinct releases of the SAME `(ts_number, clause_id)`.
      3. Both releases mention at least one shared technical identifier present in the claim.
      4. At least one release shares the claim's action verb(s) while another release
         expresses a DIFFERENT action verb on that same identifier without sharing the claim's verb(s).
    """
    if extract_releases_from_text(claim_text) or extract_releases_from_text(question_context or ""):
        return False

    c_ids = {
        m.group(0).lower()
        for m in _TECH_ID_RE.finditer(claim_text)
        if m.group(0).lower() not in {"rel-17", "rel-18", "ue", "gnb"}
    }
    c_verbs = {m.group(1).lower() for m in _PROC_VERB_RE.finditer(claim_text)}
    if not c_ids or not c_verbs:
        return False

    # Group passages by (ts_number, clause_id) -> {release: [texts]}
    by_clause_rel: Dict[Tuple[str, str], Dict[str, List[str]]] = {}
    for ch in all_retrieved_chunks:
        meta = getattr(ch, "metadata", None)
        if meta is None:
            continue
        rel = normalize_release_label(getattr(meta, "release_version", None))
        ts = (getattr(meta, "ts_number", None) or "").strip()
        cl = (getattr(meta, "clause_id", None) or "").strip()
        if not rel or not ts or not cl:
            continue
        by_clause_rel.setdefault((ts, cl), {}).setdefault(rel, []).append(ch.text or "")

    for (_ts, _cl), rel_map in by_clause_rel.items():
        if len(rel_map) < 2:
            continue
        supporting_rels: List[str] = []
        divergent_rels: List[str] = []
        for rel, texts in rel_map.items():
            matched_id = False
            matched_claim_verb = False
            has_other_verb = False
            for txt in texts:
                for sent in re.split(r"[\n.;]+", txt):
                    s_low = sent.lower()
                    if not (c_ids & {m.group(0).lower() for m in _TECH_ID_RE.finditer(sent)}):
                        continue
                    matched_id = True
                    s_verbs = {m.group(1).lower() for m in _PROC_VERB_RE.finditer(sent)}
                    if s_verbs & c_verbs:
                        matched_claim_verb = True
                    elif s_verbs - c_verbs:
                        has_other_verb = True
            if matched_id:
                if matched_claim_verb:
                    supporting_rels.append(rel)
                elif has_other_verb:
                    divergent_rels.append(rel)
        if supporting_rels and divergent_rels:
            return True
    return False


def build_unit_normalized_hypothesis(
    claim_text: str,
    evidence_texts: Sequence[str],
) -> Optional[str]:
    """
    When claim and evidence express the exact same canonical numeric constraint
    (same dimension, lower, upper, inclusivity) using DIFFERENT surface units
    (e.g. '1 second' vs '1000 ms', '9000 bytes' vs '72000 bits'), returns a
    hypothesis rewriting only that equivalent numeric span to the evidence's
    surface unit so neural NLI is not misled by tokenizer unit-arithmetic blind spots.
    """
    c_nums = [
        nc for nc in extract_numeric_constraints(claim_text)
        if nc.raw_expression and (nc.lower is not None or nc.upper is not None)
    ]
    if not c_nums:
        return None
    ev_nums = [
        nc for txt in evidence_texts
        for nc in extract_numeric_constraints(txt)
        if nc.raw_expression and (nc.lower is not None or nc.upper is not None)
    ]
    if not ev_nums:
        return None

    rewritten = claim_text
    changed = False
    for cn in c_nums:
        if not cn.unit:
            continue
        for en in ev_nums:
            if not en.unit or cn.canonical_dim != en.canonical_dim:
                continue
            if cn.unit.lower() == en.unit.lower():
                continue
            if (
                cn.lower == en.lower
                and cn.upper == en.upper
                and cn.lower_inclusive == en.lower_inclusive
                and cn.upper_inclusive == en.upper_inclusive
            ):
                if cn.raw_expression in rewritten:
                    rewritten = rewritten.replace(cn.raw_expression, en.raw_expression, 1)
                    changed = True
                    break
    return rewritten if changed and rewritten != claim_text else None


def _effective_claim_text(claim: V3Claim) -> str:
    """
    Constructs a verification query view ONLY for sub-verifier scope checks without
    mutating `claim.raw_text` (prefixes inherited release/condition when absent).
    """
    prefix_parts: List[str] = []
    if claim.inherited_release and not extract_releases_from_text(claim.raw_text):
        prefix_parts.append(f"In {claim.inherited_release},")
    if claim.inherited_condition and claim.inherited_condition.lower() not in claim.raw_text.lower():
        prefix_parts.append(f"{claim.inherited_condition},")
    return (" ".join(prefix_parts) + " " + claim.raw_text).strip() if prefix_parts else claim.raw_text


def _non_circular_entity_safeguard(
    claim_id: str,
    claim_text: str,
    ev_spans: Sequence[str],
    ev_ids: Sequence[str],
) -> V3SafeguardOutcome:
    """
    Non-circular entity-mismatch safeguard:
    First aligns an evidence sentence using SHARED parameter/timer identifiers and
    numeric values (ignoring entity!). ONLY after the same parameter/value statement
    is independently aligned does it compare entities — preventing the mismatched
    entity from concealing the conflict or causing false mismatches on prose.
    """
    c_ents = extract_entities(claim_text)
    if len(c_ents) != 1:
        return V3SafeguardOutcome(safeguard="entity_parameter", status="not_applicable", evidence_ids=list(ev_ids))

    c_ids = {
        m.group(0).lower()
        for m in _TECH_ID_RE.finditer(claim_text)
        if m.group(0).lower() not in {"rel-17", "rel-18", "ue", "gnb"}
    }
    c_nums = {(nc.lower, nc.upper, nc.canonical_dim) for nc in extract_numeric_constraints(claim_text) if nc.lower is not None or nc.upper is not None}
    if not c_ids and not c_nums:
        return V3SafeguardOutcome(safeguard="entity_parameter", status="extraction_uncertain", reason="no_shared_anchor_for_alignment", evidence_ids=list(ev_ids))

    # Search candidate lines/sentences in mapped spans sharing the SAME parameter/identifier anchor
    aligned_ents: List[str] = []
    for sp in ev_spans:
        for ln in re.split(r"[\n.;]+", sp):
            ln_s = ln.strip()
            if not ln_s:
                continue
            ln_low = ln_s.lower()
            id_match = bool(c_ids and any(tid in ln_low for tid in c_ids))
            ln_nums = {(nc.lower, nc.upper, nc.canonical_dim) for nc in extract_numeric_constraints(ln_s) if nc.lower is not None or nc.upper is not None}
            num_match = bool(c_nums and (c_nums & ln_nums))
            if id_match and (not c_nums or num_match):
                ln_ents = extract_entities(ln_s)
                if ln_ents:
                    aligned_ents.extend(ln_ents)

    if not aligned_ents:
        return V3SafeguardOutcome(safeguard="entity_parameter", status="missing_evidence", reason="no_anchor_aligned_sentence", evidence_ids=list(ev_ids))

    uniq_ev_ents = list(dict.fromkeys(aligned_ents))
    if any(_entities_compatible(c_ents[0], ee) for ee in uniq_ev_ents):
        return V3SafeguardOutcome(safeguard="entity_parameter", status="matched", aligned=True, evidence_ids=list(ev_ids))

    # Confirm genuine opposition ONLY when entity class clearly differs (e.g. UE vs gNB)
    if len(uniq_ev_ents) == 1:
        return V3SafeguardOutcome(
            safeguard="entity_parameter",
            status="veto",
            aligned=True,
            severity="contradiction",
            reason=f"entity_mismatch_on_aligned_anchor: claim={c_ents[0]} vs evidence={uniq_ev_ents[0]}",
            evidence_ids=list(ev_ids),
        )
    return V3SafeguardOutcome(
        safeguard="entity_parameter",
        status="soft_warning",
        aligned=False,
        reason=f"ambiguous_evidence_entities:{uniq_ev_ents}",
        evidence_ids=list(ev_ids),
    )


def evaluate_safeguards(
    claim: V3Claim,
    mapping: V3EvidenceMapping,
    mapped_chunks: Sequence[Any],
    question_context: Optional[str] = None,
    all_retrieved_chunks: Optional[Sequence[Any]] = None,
) -> Dict[str, V3SafeguardOutcome]:
    """Runs the 5 aligned high-precision deterministic safeguards read-only."""
    eids = list(mapping.mapped_evidence_ids)
    ev_texts = [mapping.aligned_spans.get(ch.metadata.chunk_id, ch.text) for ch in mapped_chunks if (ch.text or "").strip()]
    # For cross-release evolution checks, inspect all retrieved corpus passages (not only
    # the single cited chunk), so a missing release qualifier can be detected when both
    # Rel-17 and Rel-18 chunks of the same spec/clause are retrieved.
    rel_passages = passages_from_mapped_chunks(all_retrieved_chunks if all_retrieved_chunks else mapped_chunks)
    eff_text = _effective_claim_text(claim)

    outcomes: Dict[str, V3SafeguardOutcome] = {}

    # 1. Release safeguard (strictly release-attribution errors — ignores subverifier_mismatch_echo!)
    rel_res = verify_release_consistency(claim.claim_id, eff_text, rel_passages, question_context=question_context)
    if rel_res.status == BindingStatus.MATCHED:
        if (
            rel_res.relation_type == ReleaseRelationType.CONSISTENT_ACROSS_RELEASES
            and all_retrieved_chunks
            and _detect_unqualified_verb_release_evolution(eff_text, question_context, all_retrieved_chunks)
        ):
            outcomes["release"] = V3SafeguardOutcome(
                safeguard="release",
                status="veto",
                aligned=True,
                severity="information_loss",
                reason="release:missing_release_qualifier_verb_evolution",
                evidence_ids=eids,
            )
        else:
            outcomes["release"] = V3SafeguardOutcome(
                safeguard="release", status="matched", aligned=True, reason=rel_res.relation_type.value, evidence_ids=eids
            )
    elif rel_res.status == BindingStatus.MISMATCH:
        rt = rel_res.relation_type
        if rt in {ReleaseRelationType.SUPPORTED_IN_OTHER_RELEASE_ONLY, ReleaseRelationType.UNSUPPORTED_ABSENCE_CLAIM}:
            outcomes["release"] = V3SafeguardOutcome(
                safeguard="release", status="veto", aligned=True, severity="contradiction", reason=f"release:{rt.value}", evidence_ids=eids
            )
        elif rt == ReleaseRelationType.MISSING_RELEASE_QUALIFIER:
            outcomes["release"] = V3SafeguardOutcome(
                safeguard="release", status="veto", aligned=True, severity="information_loss", reason="release:missing_release_qualifier", evidence_ids=eids
            )
        elif rt == ReleaseRelationType.SAME_RELEASE_CONFLICT and "action_verb_antonym_conflict" in (rel_res.flags or []):
            outcomes["release"] = V3SafeguardOutcome(
                safeguard="release", status="veto", aligned=True, severity="contradiction", reason="release:action_verb_antonym_conflict", evidence_ids=eids
            )
        else:
            # Echoed sub-verifier mismatch is NOT a release veto in v3
            outcomes["release"] = V3SafeguardOutcome(
                safeguard="release", status="not_applicable", aligned=False, reason="subverifier_echo_ignored", evidence_ids=eids
            )
    elif rel_res.status == BindingStatus.EXTRACTION_UNCERTAIN:
        outcomes["release"] = V3SafeguardOutcome(
            safeguard="release", status="extraction_uncertain", reason=",".join(rel_res.flags), evidence_ids=eids
        )
    else:
        outcomes["release"] = V3SafeguardOutcome(
            safeguard="release", status="missing_evidence", reason=",".join(rel_res.flags), evidence_ids=eids
        )

    # 2. Numeric safeguard (veto ONLY on verbatim-aligned value/unit/boundary/inequality conflicts)
    c_nums = extract_numeric_constraints(claim.raw_text)
    if not c_nums:
        outcomes["numeric"] = V3SafeguardOutcome(safeguard="numeric", status="not_applicable", evidence_ids=eids)
    else:
        num_res = verify_numeric_consistency(claim.claim_id, eff_text, ev_texts)
        if num_res.status == BindingStatus.MATCHED:
            outcomes["numeric"] = V3SafeguardOutcome(safeguard="numeric", status="matched", aligned=True, evidence_ids=eids)
        elif num_res.status == BindingStatus.MISMATCH:
            hard_mtypes = {"value_mismatch", "incompatible_units", "inequality_direction_mismatch", "boundary_inclusivity_mismatch"}
            m_types = [d.mismatch_type for d in num_res.comparisons if d.status == BindingStatus.MISMATCH]
            if any(mt in hard_mtypes for mt in m_types):
                # Require at least one non-empty aligned span containing a numeric token
                ev_has_num = any(extract_numeric_constraints(sp) for sp in ev_texts)
                if ev_has_num:
                    outcomes["numeric"] = V3SafeguardOutcome(
                        safeguard="numeric", status="veto", aligned=True, severity="contradiction", reason=f"numeric:{m_types[0]}", evidence_ids=eids
                    )
                else:
                    outcomes["numeric"] = V3SafeguardOutcome(
                        safeguard="numeric", status="soft_warning", aligned=False, reason=f"numeric_unaligned:{m_types[0]}", evidence_ids=eids
                    )
            elif any(mt == "role_or_extremum_mismatch" for mt in m_types):
                sev = "strengthening" if any("strengthen" in (d.reason or "").lower() for d in num_res.comparisons) else "information_loss"
                outcomes["numeric"] = V3SafeguardOutcome(
                    safeguard="numeric", status="soft_warning", aligned=False, severity=sev, reason="numeric:role_or_extremum_mismatch", evidence_ids=eids
                )
            else:
                # Missing unit or low-confidence entity/condition mismatch -> soft warning (never blind veto!)
                outcomes["numeric"] = V3SafeguardOutcome(
                    safeguard="numeric", status="soft_warning", aligned=False, reason=f"numeric_soft:{m_types[0] if m_types else 'mismatch'}", evidence_ids=eids
                )
        elif num_res.status == BindingStatus.EXTRACTION_UNCERTAIN:
            outcomes["numeric"] = V3SafeguardOutcome(safeguard="numeric", status="extraction_uncertain", reason=num_res.summary, evidence_ids=eids)
        else:
            outcomes["numeric"] = V3SafeguardOutcome(safeguard="numeric", status="missing_evidence", reason=num_res.summary, evidence_ids=eids)

    # 3. Non-circular entity/parameter safeguard
    outcomes["entity_parameter"] = _non_circular_entity_safeguard(claim.claim_id, eff_text, ev_texts, eids)

    # 4. Modality safeguard (veto ONLY on confirmed polarity reversal or unsupported strengthening)
    if not claim.has_modality:
        outcomes["modality"] = V3SafeguardOutcome(safeguard="modality", status="not_applicable", evidence_ids=eids)
    else:
        mod_res = verify_normative_modality(claim.claim_id, eff_text, ev_texts)
        if mod_res.status == BindingStatus.MATCHED:
            outcomes["modality"] = V3SafeguardOutcome(safeguard="modality", status="matched", aligned=True, evidence_ids=eids)
        elif mod_res.status == BindingStatus.MISMATCH:
            rts = [d.relation_type for d in mod_res.comparisons if d.status == BindingStatus.MISMATCH]
            if any(rt in {ModalityRelationType.POLARITY_REVERSAL, ModalityRelationType.NEGATION_SCOPE_MISMATCH} for rt in rts):
                # Require a conflicting aligned evidence statement (same action) before hard veto
                aligned_conflicts = [d for d in mod_res.comparisons if d.status == BindingStatus.MISMATCH and d.conflicting_evidence_statement is not None]
                if aligned_conflicts:
                    outcomes["modality"] = V3SafeguardOutcome(
                        safeguard="modality", status="veto", aligned=True, severity="contradiction", reason=f"modality:{rts[0].value}", evidence_ids=eids
                    )
                else:
                    outcomes["modality"] = V3SafeguardOutcome(
                        safeguard="modality", status="soft_warning", aligned=False, reason=f"modality_unaligned:{rts[0].value}", evidence_ids=eids
                    )
            elif any(rt == ModalityRelationType.UNSUPPORTED_STRENGTHENING for rt in rts):
                outcomes["modality"] = V3SafeguardOutcome(
                    safeguard="modality", status="veto", aligned=True, severity="strengthening", reason="modality:unsupported_strengthening", evidence_ids=eids
                )
            elif any(rt == ModalityRelationType.UNSUPPORTED_WEAKENING for rt in rts):
                outcomes["modality"] = V3SafeguardOutcome(
                    safeguard="modality", status="veto", aligned=True, severity="information_loss", reason="modality:unsupported_weakening", evidence_ids=eids
                )
            else:
                outcomes["modality"] = V3SafeguardOutcome(
                    safeguard="modality", status="soft_warning", aligned=False, reason=f"modality_soft:{rts[0].value}", evidence_ids=eids
                )
        elif mod_res.status == BindingStatus.EXTRACTION_UNCERTAIN:
            outcomes["modality"] = V3SafeguardOutcome(safeguard="modality", status="extraction_uncertain", reason=mod_res.summary, evidence_ids=eids)
        else:
            outcomes["modality"] = V3SafeguardOutcome(safeguard="modality", status="missing_evidence", reason=mod_res.summary, evidence_ids=eids)

    # 5. Conditional scope safeguard
    cond_res = verify_conditional_scope(claim.claim_id, eff_text, ev_texts, question_context=question_context)
    if not cond_res.claim_clauses and not claim.inherited_condition:
        outcomes["condition"] = V3SafeguardOutcome(safeguard="condition", status="not_applicable", evidence_ids=eids)
    elif cond_res.status == BindingStatus.MATCHED:
        outcomes["condition"] = V3SafeguardOutcome(safeguard="condition", status="matched", aligned=True, evidence_ids=eids)
    elif cond_res.status == BindingStatus.MISMATCH:
        rt = cond_res.relation_type
        if rt in {ConditionRelationType.CONDITION_CONTRADICTION, ConditionRelationType.BRANCH_MISATTRIBUTION}:
            outcomes["condition"] = V3SafeguardOutcome(
                safeguard="condition", status="veto", aligned=True, severity="contradiction", reason=f"condition:{rt.value}", evidence_ids=eids
            )
        elif rt == ConditionRelationType.EXCEPTION_OMISSION:
            outcomes["condition"] = V3SafeguardOutcome(
                safeguard="condition", status="veto", aligned=True, severity="information_loss", reason="condition:exception_omission", evidence_ids=eids
            )
        elif rt == ConditionRelationType.UNSUPPORTED_GENERALIZATION:
            outcomes["condition"] = V3SafeguardOutcome(
                safeguard="condition", status="soft_warning", aligned=False, severity="information_loss", reason="condition:unsupported_generalization", evidence_ids=eids
            )
        elif rt == ConditionRelationType.OVERSPECIFICATION:
            # Overspecification was a major false-positive source on valid multi-clause claims (Q-025, Q-054 C7)
            outcomes["condition"] = V3SafeguardOutcome(
                safeguard="condition", status="soft_warning", aligned=False, severity="strengthening", reason="condition:overspecification", evidence_ids=eids
            )
        else:
            outcomes["condition"] = V3SafeguardOutcome(
                safeguard="condition", status="soft_warning", aligned=False, reason=f"condition_soft:{rt.value}", evidence_ids=eids
            )
    elif cond_res.status == BindingStatus.EXTRACTION_UNCERTAIN:
        outcomes["condition"] = V3SafeguardOutcome(safeguard="condition", status="extraction_uncertain", reason=cond_res.summary, evidence_ids=eids)
    else:
        outcomes["condition"] = V3SafeguardOutcome(safeguard="condition", status="missing_evidence", reason=cond_res.summary, evidence_ids=eids)

    return outcomes


def fuse_v3_claim(
    claim: V3Claim,
    mapping: V3EvidenceMapping,
    nli_result: Optional[NLIVerificationResult],
    safeguards: Dict[str, V3SafeguardOutcome],
    policy: V3ConfigPolicy,
    recheck: Optional[V3RecheckTrace] = None,
    is_procedural_evidence: bool = False,
    unit_norm_nli_result: Optional[NLIVerificationResult] = None,
) -> V3ClaimVerification:
    """
    Exhaustive, non-overlapping NLI-first decision table (11 ordered rules):

      T1: No mapped evidence at all                      -> insufficient_evidence
      T2: NLI inference error (and no hard veto)         -> model_inference_failure
      T3: Release veto (wrong release / unqual / abs)    -> confirmed_contradiction / information_loss
      T4: Aligned hard veto (contradiction)              -> evidence_confirmed_contradiction
      T5: Aligned hard veto (strengthening / info loss)  -> unsupported_strengthening / information_loss
      T6: Recheck found unresolved semantic conflict     -> unresolved_semantic_conflict
      T7: NLI contradiction (>= τ_con)                   -> nli_predicted_contradiction
      T8: NLI entailment (>= τ_ent) + procedural unc     -> extraction_uncertainty (NO silent override!)
      T9: NLI entailment (>= τ_ent)                      -> verified_support
      T10: NLI neutral + ALL applicable safeguards match -> verified_support (strict conjunctive!)
      T11: Default fallback                              -> extraction_uncertainty / insufficient_evidence
    """
    def _build(
        verdict: V3VerdictType,
        accepted: bool,
        fidelity: Optional[bool],
        rule: str,
        reasons: List[str],
    ) -> V3ClaimVerification:
        # Optional strict-citation mode (off by default — citation attribution is orthogonal!)
        eff_acc = accepted and (not policy.block_on_citation_failure or not mapping.citation_failure)
        return V3ClaimVerification(
            claim_id=claim.claim_id,
            raw_text=claim.raw_text,
            role=claim.role,
            mapped_requirement_ids=list(claim.mapped_requirement_ids),
            verdict=verdict,
            accepted_for_retention=eff_acc,
            technical_fidelity_preserved=fidelity,
            citation_failure=mapping.citation_failure,
            original_citation_valid=mapping.original_citation_valid,
            repaired_evidence_ids=list(mapping.repaired_evidence_ids),
            evidence_ids=list(mapping.mapped_evidence_ids),
            nli_label=(nli_result.label.value if nli_result and nli_result.inference_status == "ok" else None),
            nli_scores=(dict(nli_result.scores) if nli_result else {}),
            nli_inference_status=(nli_result.inference_status if nli_result else "not_run"),
            safeguards=safeguards,
            recheck=recheck,
            fusion_rule=rule,
            reasons=list(dict.fromkeys(reasons)),
        )

    # T1: No evidence retrieved/mapped
    if not mapping.mapped_evidence_ids:
        return _build(V3VerdictType.INSUFFICIENT_EVIDENCE, False, False, "T1_no_mapped_evidence", [mapping.citation_note or "no_mapped_evidence"])

    # Gather hard vetoes (ONLY when safeguards are enabled)
    active_sg = safeguards if policy.use_safeguards else {}
    rel_sg = active_sg.get("release")
    contra_vetoes = [s for k, s in active_sg.items() if k != "release" and s.status == "veto" and s.aligned and s.severity == "contradiction"]
    str_vetoes = [s for k, s in active_sg.items() if k != "release" and s.status == "veto" and s.aligned and s.severity == "strengthening"]
    loss_vetoes = [s for k, s in active_sg.items() if k != "release" and s.status == "veto" and s.aligned and s.severity == "information_loss"]

    # T2: Release veto takes highest deterministic precedence (preserves cross-release safety)
    if rel_sg and rel_sg.status == "veto" and rel_sg.aligned:
        if rel_sg.severity == "information_loss":
            return _build(V3VerdictType.INFORMATION_LOSS, False, False, "T3_release_missing_qualifier", [rel_sg.reason])
        return _build(V3VerdictType.EVIDENCE_CONFIRMED_CONTRADICTION, False, False, "T3_release_veto", [rel_sg.reason])

    # T3: Aligned hard contradiction veto
    if contra_vetoes:
        return _build(V3VerdictType.EVIDENCE_CONFIRMED_CONTRADICTION, False, False, "T4_aligned_hard_contradiction_veto", [v.reason for v in contra_vetoes])

    # T4: Aligned strengthening / information-loss vetoes
    if str_vetoes:
        return _build(V3VerdictType.UNSUPPORTED_STRENGTHENING, False, False, "T5_aligned_strengthening_veto", [v.reason for v in str_vetoes])
    if loss_vetoes:
        return _build(V3VerdictType.INFORMATION_LOSS, False, False, "T5_aligned_information_loss_veto", [v.reason for v in loss_vetoes])

    # T5: Model inference failure (kept strictly distinct from factual errors!)
    if policy.use_nli and nli_result is not None and nli_result.inference_status == "inference_error":
        return _build(V3VerdictType.MODEL_INFERENCE_FAILURE, False, None, "T2_nli_inference_error", [nli_result.error_message or "nli_error"])

    # T6: Unresolved semantic conflict surfaced by bounded B4 recheck
    if recheck and recheck.triggered and recheck.contradictory_window_found:
        return _build(V3VerdictType.UNRESOLVED_SEMANTIC_CONFLICT, False, None, "T6_unresolved_semantic_conflict", ["conflicting_anchor_matched_windows_after_recheck"])

    nli_lbl = (recheck.final_label if (recheck and recheck.triggered and recheck.final_label) else (nli_result.label.value if nli_result and nli_result.inference_status == "ok" else None))
    nli_scores = (recheck.final_scores if (recheck and recheck.triggered and recheck.final_scores) else (nli_result.scores if nli_result else {}))
    nli_ent = float(nli_scores.get(NLILabel.ENTAILMENT.value, 0.0))
    nli_con = float(nli_scores.get(NLILabel.CONTRADICTION.value, 0.0))

    # T7: NLI contradiction (>= τ_con) — with principled equivalent-unit normalization check
    if policy.use_nli and nli_lbl == NLILabel.CONTRADICTION.value and nli_con >= policy.nli_contradiction_threshold:
        if (
            policy.use_unit_normalized_nli
            and policy.use_safeguards
            and active_sg.get("numeric")
            and active_sg["numeric"].status == "matched"
            and unit_norm_nli_result is not None
            and unit_norm_nli_result.inference_status == "ok"
            and unit_norm_nli_result.label == NLILabel.ENTAILMENT
            and float(unit_norm_nli_result.scores.get(NLILabel.ENTAILMENT.value, 0.0)) >= policy.nli_entailment_threshold
        ):
            soft_reasons = [s.reason for s in active_sg.values() if s.status == "soft_warning" and s.reason]
            return _build(
                V3VerdictType.VERIFIED_SUPPORT,
                True,
                True,
                "T9_nli_unit_normalized_support",
                ["equivalent_unit_normalized_nli_entailment", *soft_reasons],
            )
        return _build(V3VerdictType.NLI_PREDICTED_CONTRADICTION, False, False, "T7_nli_contradiction", [f"nli_contradiction:{nli_con:.3f}"])

    # T8: NLI entailment blocked from silent override on unconfirmed procedural condition/modality
    proc_unc = (
        is_procedural_evidence
        and policy.use_safeguards
        and any(
            (s.status == "extraction_uncertain")
            for k, s in active_sg.items()
            if k in {"condition", "modality"}
        )
    )
    if policy.use_nli and nli_lbl == NLILabel.ENTAILMENT.value and nli_ent >= policy.nli_entailment_threshold:
        if proc_unc and not (recheck and recheck.triggered and recheck.final_label == "entailment" and recheck.final_scores.get("entailment", 0.0) >= policy.recheck_entailment_override_trigger and not is_procedural_evidence):
            return _build(V3VerdictType.EXTRACTION_UNCERTAINTY, False, None, "T8_procedural_condition_unconfirmed", ["nli_entailment_does_not_override_unparsed_procedural_structure"])
        soft_reasons = [s.reason for s in active_sg.values() if s.status == "soft_warning" and s.reason]
        return _build(V3VerdictType.VERIFIED_SUPPORT, True, True, "T9_nli_verified_support", soft_reasons)

    # T10: Strict conjunctive structured support when NLI is neutral (NEVER 2 arbitrary checks!)
    applicable_sg = [s for s in active_sg.values() if s.status != "not_applicable"]
    if policy.use_safeguards and applicable_sg and all(s.status == "matched" for s in applicable_sg):
        return _build(V3VerdictType.VERIFIED_SUPPORT, True, True, "T10_all_applicable_safeguards_matched", ["complete_structured_alignment_over_nli_neutral"])

    # T11: Default conservative uncertainty vs insufficient evidence
    if any(s.status == "extraction_uncertain" for s in active_sg.values()):
        return _build(V3VerdictType.EXTRACTION_UNCERTAINTY, False, None, "T11_extraction_uncertainty", ["unresolved_extraction_uncertainty"])
    return _build(V3VerdictType.INSUFFICIENT_EVIDENCE, False, None, "T11_insufficient_evidence", ["nli_neutral_without_complete_structured_match"])
