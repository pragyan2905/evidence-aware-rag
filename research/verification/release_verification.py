"""
Step 5: Release-Aware Consistency Verification.

Verifies claims against release-, specification-, and clause-bound evidence
passages, distinguishing:
  1. Claims supported by the requested release.
  2. Claims supported exclusively by a different release.
  3. Claims consistent across multiple releases.
  4. Legitimate specification evolution (e.g., Rel-17 -> Rel-18) vs.
     actual conflicts within the same applicable release and clause.
  5. Missing release qualifiers in evolution-sensitive questions/claims.
  6. Grounded explicit cross-release comparisons.
  7. Unsupported global absence assertions ("absent from Rel-18").
  8. Missing release metadata or insufficient spec/clause evidence.

Preserves `research/verification/version_check.py` untouched as the experimental
baseline.
"""

import re
from collections import defaultdict
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple, Union

from research.verification.attribute_extractor import verify_entity_parameter_binding
from research.verification.condition_verification import verify_conditional_scope
from research.verification.modality_verification import verify_normative_modality
from research.verification.numeric_consistency import verify_numeric_consistency
from research.verification.schemas import (
    BindingStatus,
    ReleaseEvidencePassage,
    ReleaseRelationType,
    ReleaseVerificationResult,
)
from research.verification.version_check import extract_releases_from_text

_TS_SPEC_RE = re.compile(r"\b(?:3GPP\s*)?(?:TS\s*)?(\d{2}\.\d{3})\b", re.IGNORECASE)
_CLAUSE_ID_RE = re.compile(r"\bclause\s+(\d+(?:\.\d+)+)\b", re.IGNORECASE)

# Patterns detecting claims asserting global absence of a feature/parameter from a release
_ABSENCE_CLAIM_RE = re.compile(
    r"\b(?:does\s+not\s+(?:include|have|support|contain|define|specify)|"
    r"is\s+(?:absent|missing|not\s+present|not\s+supported|not\s+included|not\s+defined|not\s+specified)\s+(?:in|from)|"
    r"has\s+no\s+(?:support\s+for|feature|parameter|mechanism)|"
    r"lacks\s+support\s+for)\b",
    re.IGNORECASE,
)

# Contrastive connectors used to split explicit cross-release comparison claims
_CROSS_REL_SPLIT_RE = re.compile(
    r"(?:;\s*|\s*,\s*(?:whereas|while|but)\s+|\s+(?:whereas|while)\s+)",
    re.IGNORECASE,
)

# Minimum aligned-token coverage for lightweight passage-to-claim support checks
# when sub-verifiers report missing_evidence (uncalibrated heuristic; see [LOG-17]).
_PASSAGE_SUPPORT_TOKEN_THRESHOLD = 0.45

_STOPWORDS = {
    "the", "a", "an", "of", "for", "in", "on", "to", "with", "by", "from", "at",
    "and", "or", "is", "are", "be", "been", "being", "that", "this", "which",
    "as", "into", "if", "when", "while", "upon", "unless", "except", "only",
    "rel", "release", "3gpp", "ts", "clause", "section", "whereas", "however",
    "rather", "than", "unconditionally", "both", "neither", "nor",
}

# Direct action-verb antonyms on the same parameter/timer target within a release
_ANTONYM_VERB_PAIRS = [
    ({"start", "initiate", "trigger", "activate", "enable", "set", "store", "include", "add", "increment"},
     {"stop", "terminate", "abort", "deactivate", "disable", "clear", "discard", "exclude", "remove", "reset"}),
]
_ALL_ACTION_VERBS = set().union(*[p | n for p, n in _ANTONYM_VERB_PAIRS])
_CLAUSE_SPLIT_RE = re.compile(r"[,;:]|\b(?:if|when|while|and|or|then|whereas|unless|except|but)\b", re.IGNORECASE)
_LOCAL_VERB_MAX_TOKENS = 6  # uncalibrated heuristic for verb->identifier adjacency; see [LOG-32]
_TECH_ID_RE = re.compile(r"\b(?:[a-z]+[A-Z][A-Za-z0-9-]*|[A-Za-z]+-[A-Za-z0-9-]+|T\d{3,4}|SIB\d+|FR[12]|RRC_[A-Z]+)\b")


def _local_verbs_for_identifier(text: str, target_sid_lower: str) -> Set[str]:
    """
    Extracts action verbs from `_ALL_ACTION_VERBS` that locally govern `target_sid_lower`
    within the same clause fragment. Requires the verb to appear BEFORE the identifier
    within `_LOCAL_VERB_MAX_TOKENS` word tokens, with no intervening distinct technical
    identifier acting as a closer direct object (prevents e.g. 'set elapsedTimeT316 ...
    of timer T316' from binding 'set' to 'T316', or 'when T316 is running ... clear
    VarRLF-Report' from binding 'clear' to 'T316').
    """
    sid_re = re.compile(rf"\b{re.escape(target_sid_lower)}\b", re.IGNORECASE)
    found: Set[str] = set()
    for frag in _CLAUSE_SPLIT_RE.split(text or ""):
        for m in sid_re.finditer(frag):
            prefix = frag[:m.start()]
            # If another technical identifier appears immediately between a verb and target_sid,
            # only inspect tokens after that last intervening identifier.
            other_ids = [
                om for om in _TECH_ID_RE.finditer(prefix)
                if om.group(0).lower() != target_sid_lower
            ]
            if other_ids:
                prefix = prefix[other_ids[-1].end():]
            tokens = re.findall(r"[a-z]+", prefix.lower())
            window = tokens[-_LOCAL_VERB_MAX_TOKENS:]
            found.update(tok for tok in window if tok in _ALL_ACTION_VERBS)
    return found


def normalize_release_label(raw: Optional[str]) -> Optional[str]:
    """Normalizes release strings such as 'Release 17', 'Rel-17', 'R17' to 'Rel-17'."""
    if not raw:
        return None
    s = raw.strip()
    if not s or s.lower() == "unknown":
        return None
    found = extract_releases_from_text(s)
    return found[0] if found else None


def extract_spec_numbers(text: str) -> List[str]:
    """Extracts unique normalized 3GPP TS numbers such as '38.331'."""
    out: List[str] = []
    seen: Set[str] = set()
    for m in _TS_SPEC_RE.finditer(text or ""):
        spec = m.group(1)
        if spec not in seen:
            seen.add(spec)
            out.append(spec)
    return out


def extract_clause_ids(text: str) -> List[str]:
    """Extracts explicit clause identifiers such as '5.4.3.3' from 'clause 5.4.3.3'."""
    out: List[str] = []
    seen: Set[str] = set()
    for m in _CLAUSE_ID_RE.finditer(text or ""):
        cid = m.group(1)
        if cid not in seen:
            seen.add(cid)
            out.append(cid)
    return out


def _coerce_passages(
    passages: Sequence[Union[ReleaseEvidencePassage, Dict[str, Any]]],
) -> List[ReleaseEvidencePassage]:
    out: List[ReleaseEvidencePassage] = []
    for i, p in enumerate(passages):
        if isinstance(p, ReleaseEvidencePassage):
            out.append(p)
        else:
            out.append(
                ReleaseEvidencePassage(
                    evidence_id=str(p.get("evidence_id") or p.get("chunk_id") or f"EV-{i+1}"),
                    text=str(p.get("text") or ""),
                    release_version=p.get("release_version"),
                    ts_number=p.get("ts_number"),
                    clause_id=p.get("clause_id"),
                    source_type=str(p.get("source_type") or "corpus"),
                )
            )
    return out


def passages_from_mapped_chunks(chunks: Sequence[Any]) -> List[ReleaseEvidencePassage]:
    """Converts mapped ChunkLike objects into ReleaseEvidencePassage records."""
    out: List[ReleaseEvidencePassage] = []
    for c in chunks:
        meta = getattr(c, "metadata", None)
        if meta is None:
            continue
        st = getattr(meta, "source_type", "corpus")
        st_val = st.value if hasattr(st, "value") else str(st)
        out.append(
            ReleaseEvidencePassage(
                evidence_id=str(getattr(c, "chunk_id", "") or getattr(meta, "chunk_id", "")),
                text=str(getattr(c, "text", "") or ""),
                release_version=getattr(meta, "release_version", None),
                ts_number=getattr(meta, "ts_number", None),
                clause_id=getattr(meta, "clause_id", None),
                source_type=st_val,
            )
        )
    return out


def _content_tokens(text: str) -> Set[str]:
    # Exclude release/spec/clause boilerplate so topic matching focuses on technical content
    cleaned = _TS_SPEC_RE.sub(" ", text or "")
    cleaned = _CLAUSE_ID_RE.sub(" ", cleaned)
    cleaned = re.sub(r"\b(?:Rel(?:ease)?[-\s]*\d{2}|R\d{2})\b", " ", cleaned, flags=re.IGNORECASE)
    return {
        t.lower()
        for t in re.findall(r"[A-Za-z0-9_-]+", cleaned)
        if len(t) > 1 and t.lower() not in _STOPWORDS
    }


def _evaluate_claim_against_release_group(
    claim_id: str,
    claim_text: str,
    passages: Sequence[ReleaseEvidencePassage],
    question_context: Optional[str],
) -> Tuple[str, List[str]]:
    """
    Evaluates a single claim against passages from ONE release group.
    Returns (verdict, reasons) where verdict is one of:
      'supported' | 'conflict' | 'uncertain' | 'missing'
    """
    ev_texts = [p.text for p in passages if p.text.strip()]
    if not ev_texts:
        return "missing", ["no_nonempty_passages"]

    # Strip release prefix ("In Rel-17 TS 38.331 clause 5.4.3.3, ...") before running
    # attribute/condition/modality checks so release tags don't pollute entity/condition spans.
    clean_claim = re.sub(
        r"^\s*(?:In|Under|For|Per)\s+(?:3GPP\s+)?(?:Rel(?:ease)?[-\s]*\d{2}|R\d{2})\s*(?:(?:TS\s*)?\d{2}\.\d{3})?\s*(?:clause\s+\d+(?:\.\d+)+)?\s*,?\s*",
        "",
        claim_text,
        flags=re.IGNORECASE,
    ).strip() or claim_text

    ev_joined = " ".join(ev_texts)
    ev_low = ev_joined.lower()

    # If the claim names specific 3GPP technical identifiers (e.g., elapsedTimeT316, pSCellId, T316)
    # that do not appear anywhere in this release's passages, this release cannot support it.
    claim_tech_ids = {
        m.group(0)
        for m in _TECH_ID_RE.finditer(clean_claim)
        if m.group(0).lower() not in {"rel-17", "rel-18", "rel-16", "rel-15", "rel-19"}
    }
    missing_ids = [tid for tid in claim_tech_ids if tid.lower() not in ev_low]
    if missing_ids:
        return "missing", [f"ungrounded_identifiers:{','.join(sorted(missing_ids))}"]

    # Check direct action-verb opposition on a shared parameter/timer target using LOCAL
    # verb-to-identifier binding within each clause fragment (v2 fix; see [LOG-32]).
    shared_ids = [tid.lower() for tid in claim_tech_ids if tid.lower() in ev_low]
    if shared_ids:
        ev_lines = [ln for txt in ev_texts for ln in txt.splitlines() if ln.strip()]
        for sid in shared_ids:
            claim_local_verbs = _local_verbs_for_identifier(clean_claim, sid)
            if not claim_local_verbs:
                continue
            sid_re = re.compile(rf"\b{re.escape(sid)}\b", re.IGNORECASE)
            matching_lines = [ln for ln in ev_lines if sid_re.search(ln)]
            if not matching_lines:
                continue
            line_verb_sets = [_local_verbs_for_identifier(ln, sid) for ln in matching_lines]
            line_verb_sets = [vs for vs in line_verb_sets if vs]
            if not line_verb_sets:
                continue
            for pos_set, neg_set in _ANTONYM_VERB_PAIRS:
                c_pos = claim_local_verbs & pos_set
                c_neg = claim_local_verbs & neg_set
                if c_pos and not c_neg:
                    has_same = any(vs & c_pos for vs in line_verb_sets)
                    has_opp = any((vs & neg_set) and not (vs & pos_set) for vs in line_verb_sets)
                    if has_opp and not has_same:
                        return "conflict", ["action_verb_antonym_conflict"]
                elif c_neg and not c_pos:
                    has_same = any(vs & c_neg for vs in line_verb_sets)
                    has_opp = any((vs & pos_set) and not (vs & neg_set) for vs in line_verb_sets)
                    if has_opp and not has_same:
                        return "conflict", ["action_verb_antonym_conflict"]

    attr_res = verify_entity_parameter_binding(claim_id, clean_claim, ev_texts)
    num_res = verify_numeric_consistency(claim_id, clean_claim, ev_texts)
    mod_res = verify_normative_modality(claim_id, clean_claim, ev_texts)
    cond_res = verify_conditional_scope(
        claim_id, clean_claim, ev_texts, question_context=question_context
    )

    statuses = {
        "attr": attr_res.status,
        "num": num_res.status,
        "mod": mod_res.status,
        "cond": cond_res.status,
    }

    # Any deterministic attribute/numeric/modality/condition mismatch on aligned evidence = conflict
    mismatches = [name for name, st in statuses.items() if st == BindingStatus.MISMATCH]
    if mismatches:
        return "conflict", mismatches

    # If at least one core verifier explicitly matched (and none mismatched), return supported
    matched = [name for name, st in statuses.items() if st == BindingStatus.MATCHED]
    if matched:
        return "supported", matched

    # If all applicable checks returned uncertain without any match
    if any(st == BindingStatus.EXTRACTION_UNCERTAIN for st in statuses.values()):
        return "uncertain", ["extraction_uncertain"]

    # Fallback lexical topic-coverage check ONLY for simple descriptive claims
    # without normative/conditional action clauses that failed to align.
    has_action_structure = bool(mod_res.claim_statements) or bool(
        cond_res.claim_clauses and any(c.action_verb for c in cond_res.claim_clauses)
    )
    if not has_action_structure:
        c_toks = _content_tokens(clean_claim)
        ev_toks = _content_tokens(ev_joined)
        if c_toks and (len(c_toks & ev_toks) / len(c_toks)) >= _PASSAGE_SUPPORT_TOKEN_THRESHOLD:
            return "supported", ["lexical_topic_match"]

    return "missing", ["no_aligned_evidence"]


def verify_release_consistency(
    claim_id: str,
    claim_text: str,
    evidence_passages: Sequence[Union[ReleaseEvidencePassage, Dict[str, Any]]],
    question_context: Optional[str] = None,
    requested_releases: Optional[Sequence[str]] = None,
) -> ReleaseVerificationResult:
    """
    Verifies release-level consistency and attribution for `claim_text` against
    metadata-bound `evidence_passages`.
    """
    claim_releases = extract_releases_from_text(claim_text)
    question_releases = extract_releases_from_text(question_context or "")
    req_rels_norm: List[str] = []
    for r in (requested_releases or []):
        nr = normalize_release_label(r)
        if nr and nr not in req_rels_norm:
            req_rels_norm.append(nr)

    requested_specs = extract_spec_numbers(claim_text) or extract_spec_numbers(question_context or "")
    requested_clauses = extract_clause_ids(claim_text) or extract_clause_ids(question_context or "")

    all_passages = _coerce_passages(evidence_passages)
    corpus_passages = [
        p for p in all_passages
        if p.source_type.lower() == "corpus" and p.text.strip()
    ]

    if not corpus_passages:
        return ReleaseVerificationResult(
            claim_id=claim_id,
            status=BindingStatus.MISSING_EVIDENCE,
            relation_type=ReleaseRelationType.INSUFFICIENT_EVIDENCE_OR_METADATA,
            claim_releases=claim_releases,
            question_releases=question_releases,
            requested_specs=requested_specs,
            requested_clauses=requested_clauses,
            flags=["missing_corpus_evidence"],
            summary="No corpus evidence passages available for release verification.",
        )

    # Filter to passages with valid release metadata; missing/unknown metadata cannot
    # reliably establish release attribution.
    valid_rel_passages: List[Tuple[str, ReleaseEvidencePassage]] = []
    unknown_rel_count = 0
    for p in corpus_passages:
        nr = normalize_release_label(p.release_version)
        if nr is None:
            unknown_rel_count += 1
        else:
            valid_rel_passages.append((nr, p))

    if not valid_rel_passages:
        return ReleaseVerificationResult(
            claim_id=claim_id,
            status=BindingStatus.MISSING_EVIDENCE,
            relation_type=ReleaseRelationType.INSUFFICIENT_EVIDENCE_OR_METADATA,
            claim_releases=claim_releases,
            question_releases=question_releases,
            requested_specs=requested_specs,
            requested_clauses=requested_clauses,
            flags=["missing_release_metadata"],
            summary="Corpus evidence lacks valid release_version metadata.",
        )

    # Scope passages by requested TS spec / clause ID when metadata is present
    scoped_passages = valid_rel_passages
    if requested_specs:
        spec_matched = [
            (r, p) for r, p in scoped_passages
            if p.ts_number and p.ts_number.strip() in requested_specs
        ]
        if any(p.ts_number for _, p in scoped_passages) and not spec_matched:
            return ReleaseVerificationResult(
                claim_id=claim_id,
                status=BindingStatus.MISSING_EVIDENCE,
                relation_type=ReleaseRelationType.INSUFFICIENT_EVIDENCE_OR_METADATA,
                claim_releases=claim_releases,
                question_releases=question_releases,
                requested_specs=requested_specs,
                requested_clauses=requested_clauses,
                evidence_releases_present=sorted({r for r, _ in valid_rel_passages}),
                flags=["spec_metadata_mismatch"],
                summary=f"Evidence does not cover requested specification(s) {requested_specs}.",
            )
        if spec_matched:
            scoped_passages = spec_matched

    if requested_clauses:
        clause_matched = [
            (r, p) for r, p in scoped_passages
            if p.clause_id and p.clause_id.strip() in requested_clauses
        ]
        if any(p.clause_id for _, p in scoped_passages) and not clause_matched:
            return ReleaseVerificationResult(
                claim_id=claim_id,
                status=BindingStatus.MISSING_EVIDENCE,
                relation_type=ReleaseRelationType.INSUFFICIENT_EVIDENCE_OR_METADATA,
                claim_releases=claim_releases,
                question_releases=question_releases,
                requested_specs=requested_specs,
                requested_clauses=requested_clauses,
                evidence_releases_present=sorted({r for r, _ in valid_rel_passages}),
                flags=["clause_metadata_mismatch"],
                summary=f"Evidence does not cover requested clause(s) {requested_clauses}.",
            )
        if clause_matched:
            scoped_passages = clause_matched

    by_release: Dict[str, List[ReleaseEvidencePassage]] = defaultdict(list)
    for r, p in scoped_passages:
        by_release[r].append(p)

    present_releases = sorted(by_release.keys())
    multi_release = len(present_releases) > 1

    # 1. Explicit cross-release comparison ("In Rel-17 ..., whereas in Rel-18 ...")
    if len(claim_releases) >= 2:
        sub_claims = [s.strip() for s in _CROSS_REL_SPLIT_RE.split(claim_text) if s.strip()]
        rel_sub_pairs: List[Tuple[str, str]] = []
        unparseable_sub = False
        for sc in sub_claims:
            sc_rels = extract_releases_from_text(sc)
            if len(sc_rels) == 1:
                rel_sub_pairs.append((sc_rels[0], sc))
            elif len(sc_rels) > 1:
                unparseable_sub = True
        if unparseable_sub or len(rel_sub_pairs) < 2:
            return ReleaseVerificationResult(
                claim_id=claim_id,
                status=BindingStatus.EXTRACTION_UNCERTAIN,
                relation_type=ReleaseRelationType.EXTRACTION_UNCERTAIN,
                claim_releases=claim_releases,
                question_releases=question_releases,
                requested_specs=requested_specs,
                requested_clauses=requested_clauses,
                evidence_releases_present=present_releases,
                multi_release_evidence=multi_release,
                flags=["ambiguous_cross_release_comparison"],
                summary="Cross-release comparison could not be cleanly decomposed into per-release sub-claims.",
            )

        sub_supported: List[str] = []
        sub_conflicted: List[str] = []
        sub_missing: List[str] = []
        for srel, sc_text in rel_sub_pairs:
            if srel not in by_release:
                sub_missing.append(srel)
                continue
            verdict, _ = _evaluate_claim_against_release_group(
                f"{claim_id}_{srel}", sc_text, by_release[srel], question_context
            )
            if verdict == "supported":
                sub_supported.append(srel)
            elif verdict == "conflict":
                sub_conflicted.append(srel)
            else:
                sub_missing.append(srel)

        if sub_conflicted:
            return ReleaseVerificationResult(
                claim_id=claim_id,
                status=BindingStatus.MISMATCH,
                relation_type=ReleaseRelationType.SAME_RELEASE_CONFLICT,
                claim_releases=claim_releases,
                question_releases=question_releases,
                requested_specs=requested_specs,
                requested_clauses=requested_clauses,
                supporting_releases=sorted(set(sub_supported)),
                conflicting_releases=sorted(set(sub_conflicted)),
                evidence_releases_present=present_releases,
                multi_release_evidence=multi_release,
                flags=["cross_release_subclaim_conflict"],
                summary=f"Cross-release comparison conflicts with evidence in {sorted(set(sub_conflicted))}.",
            )
        if sub_missing:
            return ReleaseVerificationResult(
                claim_id=claim_id,
                status=BindingStatus.MISSING_EVIDENCE,
                relation_type=ReleaseRelationType.INSUFFICIENT_EVIDENCE_OR_METADATA,
                claim_releases=claim_releases,
                question_releases=question_releases,
                requested_specs=requested_specs,
                requested_clauses=requested_clauses,
                supporting_releases=sorted(set(sub_supported)),
                evidence_releases_present=present_releases,
                multi_release_evidence=multi_release,
                flags=["missing_release_for_comparison"],
                summary=f"Missing evidence for release(s) {sorted(set(sub_missing))} in cross-release comparison.",
            )
        return ReleaseVerificationResult(
            claim_id=claim_id,
            status=BindingStatus.MATCHED,
            relation_type=ReleaseRelationType.CROSS_RELEASE_COMPARISON_GROUNDED,
            claim_releases=claim_releases,
            question_releases=question_releases,
            requested_specs=requested_specs,
            requested_clauses=requested_clauses,
            supporting_releases=sorted(set(sub_supported)),
            evidence_releases_present=present_releases,
            multi_release_evidence=multi_release,
            flags=["legitimate_spec_evolution"] if multi_release else [],
            summary=f"Explicit cross-release comparison grounded in {sorted(set(sub_supported))}.",
        )

    # 2. Unsupported assertion about global feature/parameter absence in a release
    if _ABSENCE_CLAIM_RE.search(claim_text):
        target_rels = claim_releases or req_rels_norm or question_releases or present_releases
        # Mere silence in a retrieved passage does NOT establish release-wide absence.
        explicit_neg_found = False
        for r in target_rels:
            for p in by_release.get(r, []):
                if re.search(r"\b(?:not\s+supported|shall\s+not|does\s+not\s+support|not\s+applicable)\b", p.text, re.IGNORECASE):
                    mod_r = verify_normative_modality(claim_id, claim_text, [p.text])
                    if mod_r.status == BindingStatus.MATCHED:
                        explicit_neg_found = True
                        break
        if not explicit_neg_found:
            return ReleaseVerificationResult(
                claim_id=claim_id,
                status=BindingStatus.MISMATCH,
                relation_type=ReleaseRelationType.UNSUPPORTED_ABSENCE_CLAIM,
                claim_releases=claim_releases,
                question_releases=question_releases,
                requested_specs=requested_specs,
                requested_clauses=requested_clauses,
                evidence_releases_present=present_releases,
                multi_release_evidence=multi_release,
                flags=["unsupported_absence_assertion"],
                summary="Absence of a feature in retrieved passage(s) does not establish its absence from the entire release.",
            )

    # 3. Evaluate the claim independently against each release group in evidence
    verdicts: Dict[str, str] = {}
    verdict_reasons: Dict[str, List[str]] = {}
    for r in present_releases:
        verdict, v_reasons = _evaluate_claim_against_release_group(
            claim_id, claim_text, by_release[r], question_context
        )
        verdicts[r] = verdict
        verdict_reasons[r] = list(v_reasons)

    def _conflict_flags(rels: Sequence[str]) -> List[str]:
        all_reasons = [rr for r in rels for rr in verdict_reasons.get(r, [])]
        if "action_verb_antonym_conflict" in all_reasons:
            return ["same_release_conflict", "action_verb_antonym_conflict"]
        return ["same_release_conflict", "subverifier_mismatch_echo"]

    supporting_rels = sorted([r for r, v in verdicts.items() if v == "supported"])
    conflicting_rels = sorted([r for r, v in verdicts.items() if v == "conflict"])
    uncertain_rels = sorted([r for r, v in verdicts.items() if v == "uncertain"])

    target_releases = claim_releases or req_rels_norm or question_releases

    # Case A: Target release(s) explicitly specified in claim or question
    if target_releases:
        missing_targets = [r for r in target_releases if r not in by_release]
        if missing_targets:
            if supporting_rels:
                return ReleaseVerificationResult(
                    claim_id=claim_id,
                    status=BindingStatus.MISMATCH,
                    relation_type=ReleaseRelationType.SUPPORTED_IN_OTHER_RELEASE_ONLY,
                    claim_releases=claim_releases,
                    question_releases=question_releases,
                    requested_specs=requested_specs,
                    requested_clauses=requested_clauses,
                    supporting_releases=supporting_rels,
                    conflicting_releases=missing_targets,
                    evidence_releases_present=present_releases,
                    multi_release_evidence=multi_release,
                    flags=["supported_in_other_release_only"],
                    summary=f"Claim targets {target_releases}, which is absent from evidence, while {supporting_rels} supports it.",
                )
            return ReleaseVerificationResult(
                claim_id=claim_id,
                status=BindingStatus.MISSING_EVIDENCE,
                relation_type=ReleaseRelationType.INSUFFICIENT_EVIDENCE_OR_METADATA,
                claim_releases=claim_releases,
                question_releases=question_releases,
                requested_specs=requested_specs,
                requested_clauses=requested_clauses,
                evidence_releases_present=present_releases,
                multi_release_evidence=multi_release,
                flags=["requested_release_not_in_evidence"],
                summary=f"No evidence passages found for requested release(s) {missing_targets}.",
            )

        target_conflicts = [r for r in target_releases if verdicts.get(r) == "conflict"]
        if target_conflicts:
            other_supporters = [r for r in supporting_rels if r not in target_releases]
            if other_supporters and all(verdicts.get(r) in {"conflict", "missing"} for r in target_releases):
                return ReleaseVerificationResult(
                    claim_id=claim_id,
                    status=BindingStatus.MISMATCH,
                    relation_type=ReleaseRelationType.SUPPORTED_IN_OTHER_RELEASE_ONLY,
                    claim_releases=claim_releases,
                    question_releases=question_releases,
                    requested_specs=requested_specs,
                    requested_clauses=requested_clauses,
                    supporting_releases=other_supporters,
                    conflicting_releases=target_conflicts,
                    evidence_releases_present=present_releases,
                    multi_release_evidence=multi_release,
                    flags=["wrong_release_attribution"],
                    summary=f"Claim attributed to {target_releases}, but evidence supports it only in {other_supporters}.",
                )
            return ReleaseVerificationResult(
                claim_id=claim_id,
                status=BindingStatus.MISMATCH,
                relation_type=ReleaseRelationType.SAME_RELEASE_CONFLICT,
                claim_releases=claim_releases,
                question_releases=question_releases,
                requested_specs=requested_specs,
                requested_clauses=requested_clauses,
                supporting_releases=supporting_rels,
                conflicting_releases=target_conflicts,
                evidence_releases_present=present_releases,
                multi_release_evidence=multi_release,
                flags=_conflict_flags(target_conflicts),
                summary=f"Claim conflicts with evidence within release(s) {target_conflicts}.",
            )

        if all(verdicts.get(r) == "supported" for r in target_releases):
            other_conflicts = [r for r in conflicting_rels if r not in target_releases]
            flags: List[str] = []
            if other_conflicts:
                flags.append("legitimate_spec_evolution")
            if multi_release:
                flags.append("multi_release_evidence_present")
            rel_type = (
                ReleaseRelationType.CONSISTENT_ACROSS_RELEASES
                if len(target_releases) > 1
                else ReleaseRelationType.SUPPORTED_IN_REQUESTED_RELEASE
            )
            return ReleaseVerificationResult(
                claim_id=claim_id,
                status=BindingStatus.MATCHED,
                relation_type=rel_type,
                claim_releases=claim_releases,
                question_releases=question_releases,
                requested_specs=requested_specs,
                requested_clauses=requested_clauses,
                supporting_releases=supporting_rels,
                conflicting_releases=other_conflicts,
                evidence_releases_present=present_releases,
                multi_release_evidence=multi_release,
                flags=flags,
                summary=f"Claim supported in requested release(s) {target_releases}.",
            )

        if any(verdicts.get(r) == "uncertain" for r in target_releases):
            return ReleaseVerificationResult(
                claim_id=claim_id,
                status=BindingStatus.EXTRACTION_UNCERTAIN,
                relation_type=ReleaseRelationType.EXTRACTION_UNCERTAIN,
                claim_releases=claim_releases,
                question_releases=question_releases,
                requested_specs=requested_specs,
                requested_clauses=requested_clauses,
                supporting_releases=supporting_rels,
                evidence_releases_present=present_releases,
                multi_release_evidence=multi_release,
                flags=["extraction_uncertain"],
                summary="Could not reliably determine release-specific alignment due to extraction uncertainty.",
            )

        # Target release has passages for this spec/clause, but they don't cover the claim
        # whereas another release DOES support it -> wrong release attribution.
        other_supporters = [r for r in supporting_rels if r not in target_releases]
        if other_supporters and all(verdicts.get(r) in {"conflict", "missing"} for r in target_releases):
            return ReleaseVerificationResult(
                claim_id=claim_id,
                status=BindingStatus.MISMATCH,
                relation_type=ReleaseRelationType.SUPPORTED_IN_OTHER_RELEASE_ONLY,
                claim_releases=claim_releases,
                question_releases=question_releases,
                requested_specs=requested_specs,
                requested_clauses=requested_clauses,
                supporting_releases=other_supporters,
                conflicting_releases=target_releases,
                evidence_releases_present=present_releases,
                multi_release_evidence=multi_release,
                flags=["wrong_release_attribution"],
                summary=f"Claim attributed to {target_releases}, but evidence supports it only in {other_supporters}.",
            )

        return ReleaseVerificationResult(
            claim_id=claim_id,
            status=BindingStatus.MISSING_EVIDENCE,
            relation_type=ReleaseRelationType.INSUFFICIENT_EVIDENCE_OR_METADATA,
            claim_releases=claim_releases,
            question_releases=question_releases,
            requested_specs=requested_specs,
            requested_clauses=requested_clauses,
            supporting_releases=supporting_rels,
            evidence_releases_present=present_releases,
            multi_release_evidence=multi_release,
            flags=["insufficient_evidence_in_requested_release"],
            summary=f"Passages in {target_releases} do not cover the claim.",
        )

    # Case B: No release qualifier in claim or question
    if multi_release:
        if supporting_rels and not conflicting_rels and len(supporting_rels) == len(present_releases):
            return ReleaseVerificationResult(
                claim_id=claim_id,
                status=BindingStatus.MATCHED,
                relation_type=ReleaseRelationType.CONSISTENT_ACROSS_RELEASES,
                claim_releases=claim_releases,
                question_releases=question_releases,
                requested_specs=requested_specs,
                requested_clauses=requested_clauses,
                supporting_releases=supporting_rels,
                evidence_releases_present=present_releases,
                multi_release_evidence=True,
                flags=["consistent_across_releases"],
                summary=f"Unqualified claim is consistently supported across {supporting_rels}.",
            )
        if supporting_rels and conflicting_rels:
            return ReleaseVerificationResult(
                claim_id=claim_id,
                status=BindingStatus.MISMATCH,
                relation_type=ReleaseRelationType.MISSING_RELEASE_QUALIFIER,
                claim_releases=claim_releases,
                question_releases=question_releases,
                requested_specs=requested_specs,
                requested_clauses=requested_clauses,
                supporting_releases=supporting_rels,
                conflicting_releases=conflicting_rels,
                evidence_releases_present=present_releases,
                multi_release_evidence=True,
                flags=["missing_release_qualifier", "legitimate_spec_evolution"],
                summary=(
                    f"Unqualified claim holds in {supporting_rels} but differs in {conflicting_rels} "
                    "due to specification evolution; a release qualifier is required."
                ),
            )
        if conflicting_rels and not supporting_rels:
            return ReleaseVerificationResult(
                claim_id=claim_id,
                status=BindingStatus.MISMATCH,
                relation_type=ReleaseRelationType.SAME_RELEASE_CONFLICT,
                claim_releases=claim_releases,
                question_releases=question_releases,
                requested_specs=requested_specs,
                requested_clauses=requested_clauses,
                conflicting_releases=conflicting_rels,
                evidence_releases_present=present_releases,
                multi_release_evidence=True,
                flags=_conflict_flags(conflicting_rels),
                summary=f"Claim conflicts with evidence across {conflicting_rels}.",
            )

    # Single release in evidence, unqualified claim/question
    if supporting_rels and not conflicting_rels:
        return ReleaseVerificationResult(
            claim_id=claim_id,
            status=BindingStatus.MATCHED,
            relation_type=ReleaseRelationType.SUPPORTED_IN_REQUESTED_RELEASE,
            claim_releases=claim_releases,
            question_releases=question_releases,
            requested_specs=requested_specs,
            requested_clauses=requested_clauses,
            supporting_releases=supporting_rels,
            evidence_releases_present=present_releases,
            multi_release_evidence=multi_release,
            flags=["unqualified_release_assumed"] if unknown_rel_count == 0 else ["unqualified_release_assumed", "some_passages_missing_release_metadata"],
            summary=f"Claim supported in {supporting_rels}.",
        )

    if conflicting_rels:
        return ReleaseVerificationResult(
            claim_id=claim_id,
            status=BindingStatus.MISMATCH,
            relation_type=ReleaseRelationType.SAME_RELEASE_CONFLICT,
            claim_releases=claim_releases,
            question_releases=question_releases,
            requested_specs=requested_specs,
            requested_clauses=requested_clauses,
            conflicting_releases=conflicting_rels,
            evidence_releases_present=present_releases,
            multi_release_evidence=multi_release,
            flags=_conflict_flags(conflicting_rels),
            summary=f"Claim conflicts with evidence in {conflicting_rels}.",
        )

    if uncertain_rels:
        return ReleaseVerificationResult(
            claim_id=claim_id,
            status=BindingStatus.EXTRACTION_UNCERTAIN,
            relation_type=ReleaseRelationType.EXTRACTION_UNCERTAIN,
            claim_releases=claim_releases,
            question_releases=question_releases,
            requested_specs=requested_specs,
            requested_clauses=requested_clauses,
            evidence_releases_present=present_releases,
            multi_release_evidence=multi_release,
            flags=["extraction_uncertain"],
            summary="Extraction uncertainty prevented reliable release verification.",
        )

    return ReleaseVerificationResult(
        claim_id=claim_id,
        status=BindingStatus.MISSING_EVIDENCE,
        relation_type=ReleaseRelationType.INSUFFICIENT_EVIDENCE_OR_METADATA,
        claim_releases=claim_releases,
        question_releases=question_releases,
        requested_specs=requested_specs,
        requested_clauses=requested_clauses,
        evidence_releases_present=present_releases,
        multi_release_evidence=multi_release,
        flags=["insufficient_evidence"],
        summary="Retrieved passages do not cover the claim.",
    )
