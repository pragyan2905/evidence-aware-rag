"""
Normative Modality and Negation Verification (Verifier Step 3).

Extracts action-bound `(entity, modal_category, polarity, action_verb, action_object,
condition_hint)` tuples from generated claims and 3GPP evidence passages, rather than
scanning modal keywords in isolation.

Supported categories and equivalences:
  - MANDATORY:           shall, must, is/are required to, has/have to
  - PROHIBITION:         shall not, must not, is/are prohibited/forbidden from, is/are not permitted/allowed to
  - RECOMMENDATION_POS:  should, is/are recommended to, ought to
  - RECOMMENDATION_NEG:  should not, is/are not recommended to
  - PERMISSION:          may, is/are permitted/allowed to, optionally (excluding deontic "may assume" where applicable)
  - CAPABILITY_POS:      can, is/are capable of, is/are able to, supports
  - CAPABILITY_NEG:      cannot, can not, is/are unable to, is/are not capable of, does/do not support
  - EXPECTATION_POS:     is/are expected to, expects/expect to
  - EXPECTATION_NEG:     is/are not expected to, does/do not expect (to)
  - DESCRIPTIVE_POS/NEG: indicative factual verbs and their negations ("clears", "does not clear", "without ...")

Distinguishes:
  - MATCHED                   (equivalent modality & polarity attached to matching entity+action)
  - POLARITY_REVERSAL         (genuine contradiction on polarity for same entity+action)
  - UNSUPPORTED_STRENGTHENING (e.g., may -> shall, should -> shall, is not expected to -> shall not)
  - UNSUPPORTED_WEAKENING     (e.g., shall -> may, shall -> should, shall not -> should not)
  - NEGATION_SCOPE_MISMATCH   (negation present in evidence, but claim attaches negation to a different action/object)
  - EXTRACTION_UNCERTAIN      (ambiguous modal stacking, double negation, unresolved pronouns, stripped equations)
  - MISSING_EVIDENCE          (entity+action not established in mapped evidence)

See paper/research_log.md [LOG-15] for design notes and heuristic thresholds.
"""

import re
from typing import Dict, List, Optional, Sequence, Set, Tuple

from research.verification.attribute_extractor import (
    _entities_compatible,
    extract_entities,
    extract_parameters,
)
from research.verification.schemas import (
    BindingStatus,
    ModalityComparisonDetail,
    ModalityRelationType,
    ModalityStatement,
    ModalityVerificationResult,
    NormativeCategory,
)

# Ambiguous cues triggering EXTRACTION_UNCERTAIN rather than brittle guesses
_AMBIGUOUS_NEG_RE = re.compile(
    r"(?:\bnot\s+both\b|"
    r"\b(?:cannot|shall\s+not|must\s+not|does\s+not)\s+(?:fail\s+to|avoid\s+not)\b|"
    r"\b(?:may|can)\s+(?:shall|must|should)\b|"
    r"\bshall\s+(?:may|should)\b|"
    r"\bnot\s+[a-z]+\s+not\s+to\b)",
    re.IGNORECASE,
)
_LEADING_PRONOUN_RE = re.compile(r"^\s*(?:it|they|this|these|those|such)\b", re.IGNORECASE)
_STRIPPED_EQUATION_RE = re.compile(
    r"\b(?:is|are|as|of|where|with|from|to|shall|may)\s{2,}(?:consecutive|is|are|of|in|by|and|when|for|symbols?|bits?)\b"
)

# Ordered longest/most-specific first so negated & multi-word paraphrases match before bare modals.
_MODALITY_PATTERNS: List[Tuple[re.Pattern, NormativeCategory, str]] = [
    # Prohibitions
    (
        re.compile(
            r"\b(?:shall\s+not|must\s+not|may\s+not|shall\s+never|"
            r"(?:is|are)\s+(?:strictly\s+)?(?:prohibited|forbidden)\s+from|"
            r"(?:is|are)\s+not\s+(?:permitted|allowed)\s+to)\b",
            re.IGNORECASE,
        ),
        NormativeCategory.PROHIBITION,
        "negative",
    ),
    # Expectations (explicit 3GPP conformance phrases)
    (
        re.compile(
            r"\b(?:(?:is|are)\s+not\s+expected\s+to|does\s+not\s+expect(?:\s+to)?|do\s+not\s+expect(?:\s+to)?)\b",
            re.IGNORECASE,
        ),
        NormativeCategory.EXPECTATION_NEG,
        "negative",
    ),
    (
        re.compile(
            r"\b(?:(?:is|are)\s+expected\s+to|expects?\s+(?:to|that)|expect\s+(?:to|that))\b",
            re.IGNORECASE,
        ),
        NormativeCategory.EXPECTATION_POS,
        "positive",
    ),
    # Recommendations
    (
        re.compile(
            r"\b(?:should\s+not|(?:is|are)\s+not\s+recommended\s+to|(?:is|are)\s+recommended\s+not\s+to)\b",
            re.IGNORECASE,
        ),
        NormativeCategory.RECOMMENDATION_NEG,
        "negative",
    ),
    (
        re.compile(
            r"\b(?:should|(?:is|are)\s+recommended\s+to|ought\s+to)\b",
            re.IGNORECASE,
        ),
        NormativeCategory.RECOMMENDATION_POS,
        "positive",
    ),
    # Capabilities
    (
        re.compile(
            r"\b(?:cannot|can\s+not|(?:is|are)\s+unable\s+to|(?:is|are)\s+not\s+(?:capable\s+of|able\s+to)|"
            r"does\s+not\s+support|do\s+not\s+support)\b",
            re.IGNORECASE,
        ),
        NormativeCategory.CAPABILITY_NEG,
        "negative",
    ),
    (
        re.compile(
            r"\b(?:can|(?:is|are)\s+(?:capable\s+of|able\s+to))\b",
            re.IGNORECASE,
        ),
        NormativeCategory.CAPABILITY_POS,
        "positive",
    ),
    # Mandatory
    (
        re.compile(
            r"\b(?:shall|must|(?:is|are)\s+required\s+to|(?:has|have)\s+to|needs?\s+to|(?:is|are)\s+mandatory)\b",
            re.IGNORECASE,
        ),
        NormativeCategory.MANDATORY,
        "positive",
    ),
    # Permission (note: "may assume" in 3GPP behaves like permission/expectation rather than obligation)
    (
        re.compile(
            r"\b(?:may|(?:is|are)\s+(?:permitted|allowed)\s+to)\b",
            re.IGNORECASE,
        ),
        NormativeCategory.PERMISSION,
        "positive",
    ),
]

_DESC_NEG_RE = re.compile(
    r"\b(?:does\s+not|do\s+not|(?:is|are)\s+not|never|without|not)\b",
    re.IGNORECASE,
)

# Common passive/light auxiliaries between modal and lexical verb ("be discarded", "not be started")
_AUX_SKIP_RE = re.compile(r"^(?:be|been|being|only|always|also|optionally|additionally|independently)\b", re.IGNORECASE)

# Split inline coordinated modal actions so "shall X and shall not Y" stays action-scoped,
# without splitting compound subjects like "entity A or entity B shall discard X".
_COORD_MODAL_SPLIT_RE = re.compile(
    r",?\s+(?:and|or|whereas|while|but)\s+"
    r"(?=(?:(?:it|they)\s+)?"
    r"(?:shall(?:\s+not)?|must(?:\s+not)?|should(?:\s+not)?|may(?:\s+not)?|"
    r"can|cannot|can\s+not|(?:is|are)\s+(?:not\s+)?(?:expected|permitted|allowed|required|prohibited|forbidden|recommended|capable)|"
    r"does\s+not\s+expect|do\s+not\s+expect|does\s+not\s+[a-z]+|do\s+not\s+[a-z]+|not\s+[a-z]+))",
    re.IGNORECASE,
)

_ABBREV_DOT_RE = re.compile(r"\b(?:e\.g\.|i\.e\.|vs\.|approx\.|etc\.|Fig\.|Sec\.|Ref\.|no\.)", re.IGNORECASE)
_DOT_PH = "\x00"

_CLAUSE_SPLIT_RE = re.compile(r"(?:[;\n]|(?<!\d)\.(?!\d))")
_STEP_PREFIX_RE = re.compile(r"^\s*(?:(?:\d+>)|(?:[-*•]))\s*")
_DOC_INTRO_PREFIX_RE = re.compile(
    r"^\s*(?:In|According\s+to|Under|Per|From)\s+(?:3GPP\s+|Rel(?:ease)?[-\s]*\d+\s+|TS\s*\d+\.\d+[^,]*)+,\s*",
    re.IGNORECASE,
)
_COND_PREFIX_RE = re.compile(
    r"^\s*((?:if|when|upon|unless|while|before|after|during|for\s+each|for\s+the\s+purpose\s+of|for\s+(?:[A-Z0-9_-]+)|except(?:\s+for)?)\b.+?)"
    r"(?:,\s*(?=(?:the|a|an|both|neither|all|each|UE|gNB|network|it|they|this|Var\w+|SIB\d+|DCI|SCI|PDCP|RLC|MAC|NCR)\b)|:\s*)",
    re.IGNORECASE,
)

def _split_clauses_safe(text: str) -> List[str]:
    protected = _ABBREV_DOT_RE.sub(lambda m: m.group(0).replace(".", _DOT_PH), text)
    return [p.replace(_DOT_PH, ".").strip() for p in _CLAUSE_SPLIT_RE.split(protected) if p.strip()]

# Lightweight morphology normalizer for English 3GPP action verbs (reduces inflection mismatches)
_ACTION_LEMMAS = {
    "discards": "discard", "discarded": "discard", "discarding": "discard",
    "segments": "segment", "segmented": "segment", "segmenting": "segment",
    "introduces": "introduce", "introduced": "introduce", "introducing": "introduce",
    "includes": "include", "included": "include", "including": "include",
    "clears": "clear", "cleared": "clear", "clearing": "clear",
    "starts": "start", "started": "start", "starting": "start",
    "stops": "stop", "stopped": "stop", "stopping": "stop",
    "determines": "determine", "determined": "determine", "determining": "determine",
    "provides": "provide", "provided": "provide", "providing": "provide",
    "submits": "submit", "submitted": "submit", "submitting": "submit",
    "transmits": "transmit", "transmitted": "transmit", "transmitting": "transmit",
    "receives": "receive", "received": "receive", "receiving": "receive",
    "decodes": "decode", "decoded": "decode", "decoding": "decode",
    "assumes": "assume", "assumed": "assume", "assuming": "assume",
    "ignores": "ignore", "ignored": "ignore", "ignoring": "ignore",
    "applies": "apply", "applied": "apply", "applying": "apply",
    "configures": "configure", "configured": "configure", "configuring": "configure",
    "initiates": "initiate", "initiated": "initiate", "initiating": "initiate",
    "selects": "select", "selected": "select", "selecting": "select",
    "triggers": "trigger", "triggered": "trigger", "triggering": "trigger",
    "maintains": "maintain", "maintained": "maintain", "maintaining": "maintain",
    "supports": "support", "supported": "support", "supporting": "support",
    "sets": "set", "setting": "set",
}

_STOPWORDS = {
    "the", "a", "an", "of", "for", "in", "on", "to", "with", "by", "from", "at",
    "and", "or", "is", "are", "be", "been", "being", "that", "this", "which",
    "its", "their", "as", "into", "any", "particular", "indicated", "thereof",
}

# Initial manually defined lexical-overlap cutoff for pairing claim action predicates to evidence
# (uncalibrated heuristic; see paper/research_log.md [LOG-15]).
_ACTION_MATCH_THRESHOLD = 0.50


def _lemma(word: str) -> str:
    w = word.lower().strip(".,;:()[]{}")
    if w in _ACTION_LEMMAS:
        return _ACTION_LEMMAS[w]
    if w.endswith("ing") and len(w) > 5:
        return w[:-3]
    if w.endswith("s") and len(w) > 3 and not w.endswith("ss"):
        return w[:-1]
    return w


def _content_tokens(text: Optional[str]) -> Set[str]:
    if not text:
        return set()
    return {_lemma(t) for t in re.findall(r"[A-Za-z0-9_-]+", text) if t.lower() not in _STOPWORDS and len(t) > 1}


def _extract_action_tail(tail: str) -> Tuple[Optional[str], Optional[str]]:
    """Extracts (action_verb, action_object) from text immediately following a modal/negation phrase."""
    words = tail.strip().split()
    while words and _AUX_SKIP_RE.match(words[0]):
        words.pop(0)
    # Also skip leading "from" in "prohibited from segmenting" or "of" in "capable of transmitting"
    if words and words[0].lower() in {"from", "of", "to"}:
        words.pop(0)
    if not words:
        return None, None
    verb = _lemma(words[0])
    # Trim trailing condition clauses appended after comma/if/when/until inside action object
    obj_raw = " ".join(words[1:])
    obj_trimmed = re.split(r"\b(?:if|when|unless|while|until|whereas)\b", obj_raw, maxsplit=1, flags=re.IGNORECASE)[0]
    obj = obj_trimmed.strip(" .;,:") or None
    return verb or None, obj


def _extract_descriptive_verb_tail(seg: str) -> Tuple[Optional[str], Optional[str], Optional[str]]:
    """Finds factual verb + object in modal-free indicative segments."""
    # Check "does not / do not / is not / are not <verb>" or bare factual verb
    neg_m = re.search(r"\b(?:does\s+not|do\s+not)\s+([a-zA-Z]+)\s*(.*)$", seg, re.IGNORECASE)
    if neg_m:
        return "does not", _lemma(neg_m.group(1)), (neg_m.group(2).strip(" .;,:") or None)

    cop_neg = re.search(r"\b(?:is|are)\s+not\s+(.*)$", seg, re.IGNORECASE)
    if cop_neg:
        v, o = _extract_action_tail(cop_neg.group(1))
        return "is not", v, o

    # Common indicative verb scan
    verb_m = re.search(
        r"\b(determines?|provides?|clears?|sets?|starts?|stops?|resets?|uses?|appl(?:y|ies)|"
        r"replaces?|supports?|configures?|indicates?|triggers?|discards?|segments?|"
        r"includes?|introduces?|ignores?|maintains?|selects?|transmits?|receives?|"
        r"decodes?|assumes?|establishes?|releases?|suspends?|consists?\s+of|exceeds?|is|are)\b\s*(.*)$",
        seg,
        re.IGNORECASE,
    )
    if verb_m:
        return None, _lemma(verb_m.group(1).split()[0]), (verb_m.group(2).strip(" .;,:") or None)
    return None, None, None


def _parse_single_clause(
    clause_text: str,
    raw_clause: str,
    inherited_entity: Optional[str] = None,
    inherited_modal: Optional[Tuple[NormativeCategory, str, str]] = None,
    inherited_condition: Optional[str] = None,
    inherited_header_action: Optional[Tuple[Optional[str], str]] = None,
) -> ModalityStatement:
    """Extracts a single action-bound ModalityStatement from one clause."""
    seg = re.sub(r"\s+", " ", clause_text).strip()
    local_entities = extract_entities(seg)
    entity = local_entities[-1] if (local_entities and re.search(r"^\s*for\s+", seg, re.IGNORECASE)) else (local_entities[0] if local_entities else inherited_entity)

    # Strip leading doc provenance prefixes ("In Rel-17 TS 38.331 clause ...,") and condition prefixes ("When X, ...")
    cond_parts: List[str] = [inherited_condition] if inherited_condition else []
    work_seg = _DOC_INTRO_PREFIX_RE.sub("", seg).strip()
    for _ in range(4):
        cm = _COND_PREFIX_RE.match(work_seg)
        if not cm:
            break
        cond_parts.append(cm.group(1).strip())
        work_seg = work_seg[cm.end():].strip()
    cond_hint = "; ".join(c for c in cond_parts if c) or None

    body_ents = extract_entities(work_seg)
    if body_ents:
        # Handle passive "a subcarrier spacing of 15 kHz shall be assumed for FR1": prefer trailing "for <entity>"
        tail_for = re.search(r"\bfor\s+([^,;:.]+)$", work_seg, re.IGNORECASE)
        tail_ents = extract_entities(tail_for.group(1)) if tail_for else []
        entity = tail_ents[0] if tail_ents else body_ents[0]

    # Trailing condition ("... when/if ...") if not already captured
    if not cond_hint:
        tr_m = re.search(r"\b((?:if|when|unless|upon|during|while)\s+[^.;]+)$", work_seg, re.IGNORECASE)
        if tr_m:
            cond_hint = tr_m.group(1).strip(" .;,")

    # 1. Check structural/lexical extraction uncertainties
    unc_reasons: List[str] = []
    if _STRIPPED_EQUATION_RE.search(raw_clause):
        unc_reasons.append("stripped_equation_gap")
    if _AMBIGUOUS_NEG_RE.search(work_seg):
        unc_reasons.append("ambiguous_modal_or_negation_scope")
    if _LEADING_PRONOUN_RE.match(work_seg) and not inherited_entity:
        unc_reasons.append("unresolved_pronoun_subject")

    if unc_reasons:
        return ModalityStatement(
            entity=entity,
            category=NormativeCategory.UNCERTAIN,
            polarity="ambiguous",
            modal_phrase=None,
            action_verb=None,
            action_object=None,
            condition_hint=cond_hint,
            source_span=seg,
            confidence=0.25,
            uncertain_reason="; ".join(unc_reasons),
        )

    # 2. If child clause starts with bare "not <verb>" or bare "<verb>" inheriting parent list modal (e.g. "shall: \n - not segment...")
    if inherited_modal is not None:
        inh_cat, inh_pol, inh_phrase = inherited_modal
        if re.match(r"^not\s+", work_seg, re.IGNORECASE):
            verb, obj = _extract_action_tail(work_seg[4:])
            neg_cat = (
                NormativeCategory.PROHIBITION
                if inh_cat == NormativeCategory.MANDATORY
                else NormativeCategory.RECOMMENDATION_NEG
                if inh_cat == NormativeCategory.RECOMMENDATION_POS
                else NormativeCategory.PROHIBITION
            )
            return ModalityStatement(
                entity=entity,
                category=neg_cat,
                polarity="negative",
                modal_phrase=f"{inh_phrase} not",
                action_verb=verb,
                action_object=obj,
                condition_hint=cond_hint,
                source_span=seg,
                confidence=0.90,
            )
        # Positive child bullet under "it shall:" (e.g. "- stop timer T316") or passive header ("shall be assumed:\n- 15 kHz for FR1")
        has_own_modal = any(pat.search(work_seg) for pat, _, _ in _MODALITY_PATTERNS)
        if not has_own_modal:
            if inherited_header_action and inherited_header_action[0]:
                h_verb, h_subj = inherited_header_action
                return ModalityStatement(
                    entity=entity,
                    category=inh_cat,
                    polarity=inh_pol,
                    modal_phrase=inh_phrase,
                    action_verb=h_verb,
                    action_object=f"{work_seg} {h_subj}".strip(),
                    condition_hint=cond_hint,
                    source_span=seg,
                    confidence=0.88,
                )
            verb, obj = _extract_action_tail(work_seg)
            return ModalityStatement(
                entity=entity,
                category=inh_cat,
                polarity=inh_pol,
                modal_phrase=inh_phrase,
                action_verb=verb,
                action_object=obj,
                condition_hint=cond_hint,
                source_span=seg,
                confidence=0.88,
            )

    # 3. Direct modal pattern match in clause
    for pat, cat, pol in _MODALITY_PATTERNS:
        m = pat.search(work_seg)
        if m:
            # Handle split "shall ... not ..." inside same minimal clause without intervening verb
            tail = work_seg[m.end():].strip()
            modal_phrase = m.group(0).strip().lower()
            # Guard: e.g. "shall, if X, not segment" -> check leading "not" right after optional short insert
            if cat == NormativeCategory.MANDATORY and re.match(r"^not\s+", tail, re.IGNORECASE):
                cat = NormativeCategory.PROHIBITION
                pol = "negative"
                modal_phrase = f"{modal_phrase} not"
                tail = tail[4:].strip()
            # When compound subject precedes modal ("entity A or entity B shall discard"), prefer entity aligned or nearest pre-modal
            pre_modal_ents = [e for e in extract_entities(work_seg[:m.start()]) if not re.match(r"^(?:RLC\s+SDU|PDCP\s+SDU|PDU)$", e, re.IGNORECASE)]
            if pre_modal_ents:
                entity = pre_modal_ents[0] if len(pre_modal_ents) == 1 else " | ".join(pre_modal_ents)
            verb, obj = _extract_action_tail(tail)
            # Detect post-verbal "only ... not" ambiguity if needed; clean otherwise
            return ModalityStatement(
                entity=entity,
                category=cat,
                polarity=pol,
                modal_phrase=modal_phrase,
                action_verb=verb,
                action_object=obj,
                condition_hint=cond_hint,
                source_span=seg,
                confidence=0.90,
            )

    # 4. Pure descriptive clause (positive or negative)
    neg_phrase, verb, obj = _extract_descriptive_verb_tail(work_seg)
    is_neg = neg_phrase is not None or bool(_DESC_NEG_RE.search(work_seg))
    return ModalityStatement(
        entity=entity,
        category=NormativeCategory.DESCRIPTIVE_NEG if is_neg else NormativeCategory.DESCRIPTIVE_POS,
        polarity="negative" if is_neg else "positive",
        modal_phrase=neg_phrase or ("negated_descriptive" if is_neg else "descriptive"),
        action_verb=verb,
        action_object=obj,
        condition_hint=cond_hint,
        source_span=seg,
        confidence=0.80 if verb else 0.45,
        uncertain_reason=None if verb else "no_action_verb_extracted",
    )


def extract_modality_statements(text: str, is_evidence: bool = False) -> List[ModalityStatement]:
    """
    Extracts action-bound ModalityStatements from a claim or multi-line 3GPP passage.
    Handles colon list lead-ins (e.g., 'When X, it shall:\\n- not Y;\\n- not Z.')
    and condition-header propagation across `1>..7>` nested procedural steps.
    """
    statements: List[ModalityStatement] = []

    if not is_evidence:
        for block_s in _split_clauses_safe(text):
            parts = [p.strip() for p in _COORD_MODAL_SPLIT_RE.split(block_s) if p.strip()]
            shared_ent = None
            last_modal = None
            for idx, part in enumerate(parts):
                p_ents = extract_entities(part)
                if p_ents and idx == 0:
                    shared_ent = p_ents[0]
                stmt = _parse_single_clause(
                    part,
                    raw_clause=part,
                    inherited_entity=shared_ent if idx > 0 else None,
                    inherited_modal=last_modal if idx > 0 else None,
                )
                if stmt.category not in (NormativeCategory.UNCERTAIN, NormativeCategory.DESCRIPTIVE_POS, NormativeCategory.DESCRIPTIVE_NEG):
                    last_modal = (stmt.category, stmt.polarity, stmt.modal_phrase or stmt.category.value)
                statements.append(stmt)
        return statements

    # Multi-line structured 3GPP passage extraction
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    governing_entity: Optional[str] = None
    active_list_modal: Optional[Tuple[NormativeCategory, str, str]] = None
    active_header_action: Optional[Tuple[Optional[str], str]] = None
    cond_stack: List[Tuple[int, str]] = []

    for ln in lines:
        level_m = re.match(r"^(\d+)>\s*(.*)$", ln)
        is_bullet = ln.startswith(("-", "*", "•"))
        if level_m:
            lvl = int(level_m.group(1))
            content = level_m.group(2).strip()
            while cond_stack and cond_stack[-1][0] >= lvl:
                cond_stack.pop()
            if re.match(r"^(?:if|else\s+if|for\s+each|for)\b", content, re.IGNORECASE):
                cond_stack.append((lvl, content.rstrip(":")))
                c_ents = extract_entities(content)
                for ce in c_ents:
                    if re.search(r"\b(?:UE|RedCap|entity|gNB|network|NCR)\b", ce, re.IGNORECASE):
                        governing_entity = ce
                        break
                if content.endswith(":"):
                    continue

        clean_ln = _STEP_PREFIX_RE.sub("", ln).strip()
        if not clean_ln:
            continue

        # Ignore structural NOTE paragraphs when preserving an active `The UE shall:` block
        is_note = bool(re.match(r"^NOTE(?:\s+\d+)?\s*:", clean_ln, re.IGNORECASE))
        inherited_cond = "; ".join(c for _, c in cond_stack) or None

        for block_s in _split_clauses_safe(clean_ln):
            # Sentence ending in ":" sets list modal / header action AFTER extracting any preceding sentences on the same line
            if block_s.endswith(":"):
                hdr = block_s[:-1].strip()
                hdr_ents = extract_entities(hdr)
                if hdr_ents:
                    governing_entity = hdr_ents[0]
                found_modal = None
                for pat, cat, pol in _MODALITY_PATTERNS:
                    mm = pat.search(hdr)
                    if mm:
                        found_modal = (cat, pol, mm.group(0).strip().lower())
                        # Check passive header like "... subcarrier spacing shall be assumed:"
                        tail_after = hdr[mm.end():].strip()
                        pass_m = re.match(r"^be\s+([a-zA-Z]+)$", tail_after, re.IGNORECASE)
                        if pass_m:
                            subj_clean = re.sub(r"^.*?\bfollowing\s+", "", hdr[:mm.start()], flags=re.IGNORECASE).strip()
                            active_header_action = (_lemma(pass_m.group(1)), subj_clean)
                        else:
                            active_header_action = None
                        break
                if found_modal:
                    active_list_modal = found_modal
                cm = _COND_PREFIX_RE.match(block_s)
                if cm and not level_m:
                    cond_stack = [(0, cm.group(1).strip())]
                continue

            parts = [p.strip() for p in _COORD_MODAL_SPLIT_RE.split(block_s) if p.strip()]
            local_shared_modal = active_list_modal if (is_bullet or level_m) else None
            local_ent = governing_entity
            for idx, part in enumerate(parts):
                p_ents = extract_entities(part)
                if p_ents and idx == 0 and not (is_bullet or level_m):
                    local_ent = p_ents[0]
                stmt = _parse_single_clause(
                    part,
                    raw_clause=part,
                    inherited_entity=local_ent,
                    inherited_modal=local_shared_modal,
                    inherited_condition=inherited_cond,
                    inherited_header_action=active_header_action if is_bullet else None,
                )
                if stmt.category not in (NormativeCategory.UNCERTAIN, NormativeCategory.DESCRIPTIVE_POS, NormativeCategory.DESCRIPTIVE_NEG):
                    local_shared_modal = (stmt.category, stmt.polarity, stmt.modal_phrase or stmt.category.value)
                statements.append(stmt)

        if not is_bullet and not level_m and not is_note and "." in clean_ln and not clean_ln.endswith(":"):
            active_list_modal = None
            active_header_action = None

    return statements


# ---------------------------------------------------------------------------
# Action-Bound Modality Comparison & Classification
# ---------------------------------------------------------------------------

def _action_similarity(cs: ModalityStatement, es: ModalityStatement) -> Tuple[float, bool]:
    """
    Computes how closely a claim's action_verb + action_object matches an evidence
    statement's action. Returns (score, same_primary_verb).
    """
    c_verb = _lemma(cs.action_verb) if cs.action_verb else ""
    e_verb = _lemma(es.action_verb) if es.action_verb else ""
    verb_match = bool(c_verb and e_verb and c_verb == e_verb)

    c_toks = _content_tokens(cs.action_object)
    e_toks = _content_tokens(es.action_object)
    if c_verb:
        c_toks = c_toks | {c_verb}
    if e_verb:
        e_toks = e_toks | {e_verb}

    if not c_toks or not e_toks:
        return (1.0 if verb_match else 0.0), verb_match

    # Identifier guard: if both mention explicit distinct timers/IEs/channels (T300 vs T321, SRB1 vs SRB2, SDU vs PDU), do not cross-align!
    c_ids = {p.lower() for p in extract_parameters(cs.source_span or "")}
    e_ids = {p.lower() for p in extract_parameters(es.source_span or "")}
    if c_ids and e_ids and c_ids.isdisjoint(e_ids):
        # Allow if claim is simply subset without conflicting named timer, block opposite timers
        return 0.0, False

    overlap = len(c_toks & e_toks)
    # Coverage over claim tokens weighted with evidence overlap
    cov = overlap / min(len(c_toks), len(e_toks))
    if verb_match:
        return min(1.0, 0.35 + 0.65 * cov), True
    return cov * 0.8, False


def _classify_modality_transition(
    claim_cat: NormativeCategory,
    ev_cat: NormativeCategory,
) -> Tuple[BindingStatus, ModalityRelationType, str]:
    """
    Compares normative category of claim vs evidence on the SAME `(entity, action)`.
    Explicitly distinguishes polarity reversal, unsupported strengthening, and
    unsupported weakening rather than collapsing everything into "contradiction".
    """
    if claim_cat == ev_cat:
        return BindingStatus.MATCHED, ModalityRelationType.MATCHED, "Modality category and polarity match."

    pos_deontic = {
        NormativeCategory.MANDATORY,
        NormativeCategory.RECOMMENDATION_POS,
        NormativeCategory.PERMISSION,
        NormativeCategory.CAPABILITY_POS,
        NormativeCategory.EXPECTATION_POS,
        NormativeCategory.DESCRIPTIVE_POS,
    }
    neg_deontic = {
        NormativeCategory.PROHIBITION,
        NormativeCategory.RECOMMENDATION_NEG,
        NormativeCategory.CAPABILITY_NEG,
        NormativeCategory.EXPECTATION_NEG,
        NormativeCategory.DESCRIPTIVE_NEG,
    }

    # 1. Genuine polarity reversal (contradiction)
    if (claim_cat in pos_deontic and ev_cat in neg_deontic) or (claim_cat in neg_deontic and ev_cat in pos_deontic):
        return (
            BindingStatus.MISMATCH,
            ModalityRelationType.POLARITY_REVERSAL,
            f"Polarity reversal: claim asserts {claim_cat.value}, while evidence states {ev_cat.value} for the same action.",
        )

    # 2. Acceptable indicative summary of a mandatory rule in QA text (e.g., "UE clears VarRLF-Report" for "UE shall clear VarRLF-Report")
    if ev_cat == NormativeCategory.MANDATORY and claim_cat == NormativeCategory.DESCRIPTIVE_POS:
        return (
            BindingStatus.MATCHED,
            ModalityRelationType.MATCHED,
            "Indicative summary aligns with mandatory specification requirement.",
        )
    if ev_cat == NormativeCategory.PROHIBITION and claim_cat == NormativeCategory.DESCRIPTIVE_NEG:
        return (
            BindingStatus.MATCHED,
            ModalityRelationType.MATCHED,
            "Negative indicative summary aligns with prohibition.",
        )

    # 3. Same polarity strength hierarchy comparisons
    # Positive force order: PERMISSION (1) < RECOMMENDATION_POS (2) < MANDATORY (3)
    # Also EXPECTATION_POS / CAPABILITY_POS -> MANDATORY is strengthening; MANDATORY -> PERMISSION/RECOMMENDATION_POS/CAPABILITY_POS is weakening.
    pos_rank = {
        NormativeCategory.PERMISSION: 1,
        NormativeCategory.CAPABILITY_POS: 1,
        NormativeCategory.EXPECTATION_POS: 2,
        NormativeCategory.RECOMMENDATION_POS: 2,
        NormativeCategory.MANDATORY: 3,
    }
    neg_rank = {
        NormativeCategory.RECOMMENDATION_NEG: 1,
        NormativeCategory.EXPECTATION_NEG: 2,
        NormativeCategory.CAPABILITY_NEG: 2,
        NormativeCategory.PROHIBITION: 3,
    }

    if claim_cat in pos_rank and ev_cat in pos_rank:
        cr, er = pos_rank[claim_cat], pos_rank[ev_cat]
        if cr > er:
            return (
                BindingStatus.MISMATCH,
                ModalityRelationType.UNSUPPORTED_STRENGTHENING,
                f"Unsupported strengthening: claim upgrades {ev_cat.value} to {claim_cat.value}.",
            )
        if cr < er:
            return (
                BindingStatus.MISMATCH,
                ModalityRelationType.UNSUPPORTED_WEAKENING,
                f"Unsupported weakening: claim downgrades {ev_cat.value} to {claim_cat.value}.",
            )
        return (
            BindingStatus.MISMATCH,
            ModalityRelationType.MODALITY_MISMATCH,
            f"Different positive modality category: claim={claim_cat.value} vs evidence={ev_cat.value}.",
        )

    if claim_cat in neg_rank and ev_cat in neg_rank:
        cr, er = neg_rank[claim_cat], neg_rank[ev_cat]
        if cr > er:
            return (
                BindingStatus.MISMATCH,
                ModalityRelationType.UNSUPPORTED_STRENGTHENING,
                f"Unsupported strengthening: claim upgrades negative {ev_cat.value} to {claim_cat.value}.",
            )
        if cr < er:
            return (
                BindingStatus.MISMATCH,
                ModalityRelationType.UNSUPPORTED_WEAKENING,
                f"Unsupported weakening: claim downgrades negative {ev_cat.value} to {claim_cat.value}.",
            )
        return (
            BindingStatus.MISMATCH,
            ModalityRelationType.MODALITY_MISMATCH,
            f"Different negative modality category: claim={claim_cat.value} vs evidence={ev_cat.value}.",
        )

    # 4. Descriptive evidence turned into mandatory/optional claim (or vice versa except MANDATORY -> DESCRIPTIVE_POS above)
    if ev_cat == NormativeCategory.DESCRIPTIVE_POS and claim_cat in {NormativeCategory.MANDATORY, NormativeCategory.RECOMMENDATION_POS}:
        return (
            BindingStatus.MISMATCH,
            ModalityRelationType.UNSUPPORTED_STRENGTHENING,
            f"Unsupported strengthening: descriptive evidence ({ev_cat.value}) escalated to {claim_cat.value}.",
        )
    if ev_cat == NormativeCategory.DESCRIPTIVE_POS and claim_cat == NormativeCategory.PERMISSION:
        return (
            BindingStatus.MISMATCH,
            ModalityRelationType.UNSUPPORTED_WEAKENING,
            "Descriptive requirement restated as optional permission ('may').",
        )

    return (
        BindingStatus.MISMATCH,
        ModalityRelationType.MODALITY_MISMATCH,
        f"Modality mismatch: claim={claim_cat.value} vs evidence={ev_cat.value}.",
    )


def verify_normative_modality(
    claim_id: str,
    claim_text: str,
    evidence_texts: Sequence[str],
) -> ModalityVerificationResult:
    """
    Verifies normative modality and negation scope in `claim_text` bound to each
    statement's entity and action against `evidence_texts`.
    """
    claim_stmts = extract_modality_statements(claim_text, is_evidence=False)
    if not claim_stmts:
        return ModalityVerificationResult(
            claim_id=claim_id,
            status=BindingStatus.MATCHED,
            claim_statements=[],
            evidence_statement_count=0,
            comparisons=[],
            flags=[],
            summary="No normative or action statements present in claim.",
        )

    non_empty_ev = [e for e in evidence_texts if e and e.strip()]
    if not non_empty_ev:
        return ModalityVerificationResult(
            claim_id=claim_id,
            status=BindingStatus.MISSING_EVIDENCE,
            claim_statements=claim_stmts,
            evidence_statement_count=0,
            comparisons=[],
            flags=["missing_evidence"],
            summary="No mapped evidence passages supplied for modality verification.",
        )

    ev_stmts: List[ModalityStatement] = []
    for ev_t in non_empty_ev:
        ev_stmts.extend(extract_modality_statements(ev_t, is_evidence=True))

    confident_ev = [es for es in ev_stmts if es.category != NormativeCategory.UNCERTAIN and es.confidence >= 0.6]
    comparisons: List[ModalityComparisonDetail] = []

    for cs in claim_stmts:
        if cs.category == NormativeCategory.UNCERTAIN or cs.confidence < 0.6:
            comparisons.append(
                ModalityComparisonDetail(
                    claim_statement=cs,
                    status=BindingStatus.EXTRACTION_UNCERTAIN,
                    relation_type=ModalityRelationType.EXTRACTION_UNCERTAIN,
                    reason=cs.uncertain_reason or "Claim modality or negation scope is ambiguous.",
                )
            )
            continue

        # Align evidence statements matching BOTH entity (supporting compound subjects 'A | B') and action verb+object
        candidates: List[Tuple[float, bool, ModalityStatement]] = []
        for es in confident_ev:
            if cs.entity and es.entity:
                c_parts = [p.strip() for p in cs.entity.split("|")]
                e_parts = [p.strip() for p in es.entity.split("|")]
                if not any(_entities_compatible(cp, ep) for cp in c_parts for ep in e_parts):
                    continue
            sim, vmatch = _action_similarity(cs, es)
            if sim >= _ACTION_MATCH_THRESHOLD:
                candidates.append((sim, vmatch, es))

        if not candidates:
            # Check if evidence had a related uncertain parse or genuine absence
            ev_unc = any(es.category == NormativeCategory.UNCERTAIN for es in ev_stmts)
            if ev_unc and any(
                (not cs.entity or not es.entity or _entities_compatible(cs.entity, es.entity))
                for es in ev_stmts if es.category == NormativeCategory.UNCERTAIN
            ):
                comparisons.append(
                    ModalityComparisonDetail(
                        claim_statement=cs,
                        status=BindingStatus.EXTRACTION_UNCERTAIN,
                        relation_type=ModalityRelationType.EXTRACTION_UNCERTAIN,
                        reason="Relevant evidence clause could not be reliably parsed for modality/negation scope.",
                    )
                )
            else:
                comparisons.append(
                    ModalityComparisonDetail(
                        claim_statement=cs,
                        status=BindingStatus.MISSING_EVIDENCE,
                        relation_type=ModalityRelationType.MISSING_EVIDENCE,
                        reason=f"No evidence statement aligned to entity={cs.entity!r}, action={cs.action_verb!r}.",
                    )
                )
            continue

        # Evaluate transition across aligned evidence statements (preferring best action match, or exact match on same score)
        evaluated: List[Tuple[Tuple[int, float, int], BindingStatus, ModalityRelationType, str, ModalityStatement]] = []
        for sim, vmatch, es in candidates:
            st, rtype, rsn = _classify_modality_transition(cs.category, es.category)
            # Detect negation-scope swap when polarity reversed while another action in same evidence DID carry claim's negation polarity
            if rtype == ModalityRelationType.POLARITY_REVERSAL:
                other_neg_actions = [
                    oes for oes in confident_ev
                    if oes is not es and oes.polarity == cs.polarity and (not cs.entity or not oes.entity or _entities_compatible(cs.entity, oes.entity))
                ]
                if other_neg_actions and cs.polarity == "negative":
                    rtype = ModalityRelationType.NEGATION_SCOPE_MISMATCH
                    rsn = (
                        f"Negation scope mismatch: evidence attaches negative polarity to action={other_neg_actions[0].action_verb!r} "
                        f"({other_neg_actions[0].action_object!r}), whereas {es.action_verb!r} is {es.category.value}."
                    )
            # Rank strictly by action alignment (-sim, verb match) BEFORE agreement status so an inferior
            # unrelated action sharing object nouns ("segment RLC SDUs") can never override an exact verb match ("submit RLC SDUs").
            key = (-round(sim, 2), 0 if vmatch else 1, 0 if st == BindingStatus.MATCHED else 1)
            evaluated.append((key, st, rtype, rsn, es))

        evaluated.sort(key=lambda x: x[0])
        _, best_st, best_rtype, best_rsn, best_es = evaluated[0]

        comparisons.append(
            ModalityComparisonDetail(
                claim_statement=cs,
                status=best_st,
                relation_type=best_rtype,
                matched_evidence_statement=best_es if best_st == BindingStatus.MATCHED else None,
                conflicting_evidence_statement=best_es if best_st == BindingStatus.MISMATCH else None,
                reason=best_rsn,
            )
        )

    statuses = [c.status for c in comparisons]
    flags: List[str] = []
    if BindingStatus.MISMATCH in statuses:
        overall = BindingStatus.MISMATCH
        for c in comparisons:
            if c.status == BindingStatus.MISMATCH:
                flags.append(c.relation_type.value)
        summary = "; ".join(c.reason for c in comparisons if c.status == BindingStatus.MISMATCH)
    elif BindingStatus.MISSING_EVIDENCE in statuses:
        overall = BindingStatus.MISSING_EVIDENCE
        flags.append("missing_evidence")
        summary = "; ".join(c.reason for c in comparisons if c.status == BindingStatus.MISSING_EVIDENCE)
    elif BindingStatus.EXTRACTION_UNCERTAIN in statuses:
        overall = BindingStatus.EXTRACTION_UNCERTAIN
        flags.append("extraction_uncertain")
        summary = "; ".join(c.reason for c in comparisons if c.status == BindingStatus.EXTRACTION_UNCERTAIN)
    else:
        overall = BindingStatus.MATCHED
        summary = "All normative modalities and negation scopes align with mapped evidence."

    return ModalityVerificationResult(
        claim_id=claim_id,
        status=overall,
        claim_statements=claim_stmts,
        evidence_statement_count=len(ev_stmts),
        comparisons=comparisons,
        flags=list(dict.fromkeys(flags)),
        summary=summary,
    )
