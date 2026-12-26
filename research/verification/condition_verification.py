"""
Conditional Scope Verification (Verifier Step 4).

Verifies whether a generated claim preserves the conditional guards, exceptions,
`else`-branch negations, AND/OR structure, and applicability restrictions of its
mapped 3GPP evidence, bound specifically to the relevant `(entity, action, parameter)`.

Supported constructions (bounded, transparent subset):
  1. Explicit conditions: `if`, `when`, `whenever`, `while`, `provided that`, `only if`, `in case`, `upon`.
  2. Exceptions: `unless`, `unless otherwise specified`, `unless stated otherwise`, `except`, `except for`.
  3. Nested 3GPP procedural hierarchy (`1>` .. `7>`) including `else` and `else if` branches.
  4. Compound boolean conditions (`AND`, `OR`, `neither ... nor ...`, negated guards).
     Flat unparenthesized mixed `AND` + `OR` expressions conservatively return `EXTRACTION_UNCERTAIN`.
  5. Applicability restrictions (UE types such as RedCap UE, frequency ranges FR1/FR2, RRC states, capabilities).
  6. Context-established condition allowance (`question_context` / `surrounding_context`).

Distinguishes:
  - EQUIVALENT                  (conditions & exceptions match or are established by context)
  - UNSUPPORTED_GENERALIZATION  (required guard omitted without context justification)
  - OVERSPECIFICATION           (claim adds unstated restriction/condition)
  - BRANCH_MISATTRIBUTION       (wrong branch, `else` vs `if` swap, or condition attached to wrong action)
  - EXCEPTION_OMISSION          (`unless`/`except` clause dropped)
  - CONDITION_CONTRADICTION     (negated condition polarity or AND/OR operator reversal)
  - MISSING_EVIDENCE
  - EXTRACTION_UNCERTAIN

See paper/research_log.md [LOG-16] for design choices and heuristic thresholds.
"""

import re
from typing import Dict, List, Optional, Sequence, Set, Tuple

from research.verification.attribute_extractor import (
    _entities_compatible,
    extract_entities,
    extract_parameters,
)
from research.verification.modality_verification import (
    _extract_descriptive_verb_tail,
    _lemma,
    _split_clauses_safe,
)
from research.verification.schemas import (
    BindingStatus,
    ConditionAtom,
    ConditionComparisonDetail,
    ConditionRelationType,
    ConditionScopeClause,
    ConditionVerificationResult,
)

# Condition / exception / ambiguity regexes
_EXCEPTION_SPLIT_RE = re.compile(
    r",?\s*\b(unless(?:\s+otherwise\s+(?:specified|stated)|(?:\s+stated\s+otherwise))?|except(?:\s+for|\s+when|\s+if)?)\b",
    re.IGNORECASE,
)
_LEADING_COND_RE = re.compile(
    r"^\s*((?:only\s+if|provided\s+that|in\s+case(?:\s+that)?|whenever|when|if|while|upon)\b.+?)"
    r"(?:,\s*(?=(?:the|a|an|both|neither|all|each|UE|gNB|network|it|they|clauses?|uci-|Var\w+|SIB\d+|DCI|SCI|PDCP|RLC|MAC|NCR)\b)|:\s*)",
    re.IGNORECASE,
)
_TRAILING_COND_RE = re.compile(
    r",?\s*\b(only\s+if|provided\s+that|in\s+case(?:\s+that)?|whenever|when|if|while|upon|by\s+assuming|assuming)\b\s+(.+)$",
    re.IGNORECASE,
)
_DOC_INTRO_RE = re.compile(
    r"^\s*(?:In|According\s+to|Under|Per|From)\s+(?:3GPP\s+|Rel(?:ease)?[-\s]*\d+\s+|TS\s*\d+\.\d+[^,]*)+,\s*",
    re.IGNORECASE,
)
_NEITHER_NOR_RE = re.compile(r"\bneither\s+(.+?)\s+nor\s+(.+)$", re.IGNORECASE)
_NEG_STATE_RE = re.compile(
    r"\b(?:not\s+(?:included|configured|provided|supported|running|fulfilled|activated|available|submitted)|"
    r"does\s+not|do\s+not|is\s+not|are\s+not|not\s+a\b|absent|omitted|missing|never)\b",
    re.IGNORECASE,
)
_POS_STATE_RE = re.compile(
    r"\b(?:included|configured|provided|supported|running|fulfilled|activated|available|submitted|set\s+to|equals?|concerns?)\b",
    re.IGNORECASE,
)
# Trivial English idioms like ", if any;" or ", when applicable" that are not real conditional guards
_TRIVIAL_IDIOM_COND_RE = re.compile(
    r"^\s*(?:if|when)\s+(?:any|applicable|available|needed|necessary|required|configured|present)\s*$",
    re.IGNORECASE,
)
_CLAUSE_HAS_VERB_RE = re.compile(
    r"\b(?:is|are|was|were|be|has|have|had|does|do|did|shall|may|can|supports?|concerns?|includes?|runs?|running|configured|provided|included|holds?|appl(?:y|ies)|occurs?|exists?|expires?|matches?|enabled?|disabled?|activated?)\b",
    re.IGNORECASE,
)

# Uncertainty cues (unparenthesized mixed AND+OR, double exceptions, stripped equations, bare pronoun)
_STRIPPED_EQ_RE = re.compile(r"\b(?:is|are|as|of|where|with|from|to)\s{2,}(?:consecutive|is|are|of|in|by|and|when|for)\b")
_BARE_PRONOUN_RE = re.compile(r"^\s*(?:if|when)?\s*(?:it|they|this|these|those)\b", re.IGNORECASE)

_STOPWORDS = {
    "the", "a", "an", "of", "for", "in", "on", "to", "with", "by", "from", "at",
    "and", "or", "is", "are", "be", "been", "being", "that", "this", "which",
    "its", "their", "as", "into", "if", "when", "whenever", "while", "upon",
    "unless", "except", "provided", "only", "case", "that", "thereof", "any",
    "associated", "corresponding", "received", "indicated", "particular",
}

# Initial manually selected token-overlap threshold for aligning conditions and actions
# (uncalibrated heuristic; see paper/research_log.md [LOG-16]).
_COND_MATCH_THRESHOLD = 0.50
_ACTION_MATCH_THRESHOLD = 0.45


def _cond_tokens(text: str) -> Set[str]:
    return {_lemma(t) for t in re.findall(r"[A-Za-z0-9_-]+", text) if t.lower() not in _STOPWORDS and len(t) > 1}


def _normalize_atom(raw: str, kind: str = "guard", scope_level: Optional[int] = None) -> ConditionAtom:
    """Normalizes a single atomic guard/exception text into (negated, subject_or_param, state_or_value)."""
    txt = re.sub(r"\s+", " ", raw).strip(" .;,:")
    # Strip leading condition keyword
    txt_clean = re.sub(
        r"^(?:only\s+if|provided\s+that|in\s+case(?:\s+that)?|whenever|when|if|while|upon|unless|except(?:\s+for|\s+when|\s+if)?)\s+",
        "",
        txt,
        flags=re.IGNORECASE,
    ).strip()

    negated = bool(_NEG_STATE_RE.search(txt_clean))
    # Explicit "is not a RedCap UE" or "not ..."
    if re.match(r"^not\s*\(", txt_clean, re.IGNORECASE):
        negated = True

    params = extract_parameters(txt_clean)
    ents = extract_entities(txt_clean)
    subj = params[0] if params else (ents[0] if ents else None)

    state_m = _NEG_STATE_RE.search(txt_clean) or _POS_STATE_RE.search(txt_clean)
    state_val = state_m.group(0).lower() if state_m else None

    return ConditionAtom(
        raw_text=txt,
        kind=kind,
        negated=negated,
        subject_or_param=subj,
        state_or_value=state_val,
        scope_level=scope_level,
        confidence=0.90 if txt_clean else 0.30,
    )


_STEP_PREFIX_RE = re.compile(r"^\s*(?:(?:\d+>)|(?:[-*•]))\s*")

def _split_boolean_conditions(cond_text: str, scope_level: Optional[int] = None) -> Tuple[List[ConditionAtom], Optional[str], Optional[str]]:
    """
    Splits a condition phrase into ConditionAtoms and detects AND/OR/MIXED boolean structure.
    Returns (atoms, compound_operator, uncertain_reason).
    """
    txt = re.sub(r"\s+", " ", cond_text).strip(" .;,:")
    if not txt or _TRIVIAL_IDIOM_COND_RE.match(txt):
        return [], None, None

    # Handle "neither A nor B" -> [not A, not B] with AND
    nn_m = _NEITHER_NOR_RE.search(txt)
    if nn_m:
        a_txt = f"not {nn_m.group(1).strip()}"
        b_txt = f"not {nn_m.group(2).strip()}"
        return [
            _normalize_atom(a_txt, kind="guard", scope_level=scope_level),
            _normalize_atom(b_txt, kind="guard", scope_level=scope_level),
        ], "AND", None

    # Split top-level AND / OR / WHILE / comma-separated predicate clauses (e.g., "reportType is X, measObject concerns Y, and Z is included")
    no_parens = re.sub(r"\([^)]*\)", " ", txt)
    while_parts = [p.strip() for p in re.split(r"(?:,\s*|\s+)\bwhile\b\s+", no_parens, flags=re.IGNORECASE) if p.strip()]
    if len(while_parts) >= 2 and all(_CLAUSE_HAS_VERB_RE.search(p) or re.search(r"\b(?:expires?|starts?|runs?|running|configured|supported)\b", p, re.IGNORECASE) for p in while_parts):
        atoms = [_normalize_atom(p, kind="guard", scope_level=scope_level) for p in while_parts if not _TRIVIAL_IDIOM_COND_RE.match(p)]
        return atoms, "AND", None

    and_parts = [p.strip() for p in re.split(r"(?:,\s*|\s+)\band\b\s+", no_parens, flags=re.IGNORECASE) if p.strip()]
    or_parts = [p.strip() for p in re.split(r"(?:,\s*|\s+)\bor\b\s+", no_parens, flags=re.IGNORECASE) if p.strip()]
    _trailing_pred = re.compile(r"\b(?:holds?|appl(?:y|ies)|occurs?|exists?|expires?|matches?)\s*$", re.IGNORECASE)
    has_top_and = len(and_parts) >= 2 and (
        all(_CLAUSE_HAS_VERB_RE.search(p) for p in and_parts)
        or bool(_trailing_pred.search(and_parts[-1]))
    )
    has_top_or = len(or_parts) >= 2 and (
        all(_CLAUSE_HAS_VERB_RE.search(p) for p in or_parts)
        or bool(_trailing_pred.search(or_parts[-1]))
    )

    if has_top_and and has_top_or and "(" not in txt:
        # Unparenthesized mixed "A and B or C" is logically ambiguous without explicit grouping
        # (conservatively marked EXTRACTION_UNCERTAIN; see paper/research_log.md [LOG-16]).
        return [
            ConditionAtom(
                raw_text=txt,
                kind="guard",
                confidence=0.25,
                uncertain_reason="ambiguous_compound_boolean_precedence",
            )
        ], "MIXED", "ambiguous_compound_boolean_precedence"

    op: Optional[str] = None
    parts = [txt]
    if has_top_and:
        op = "AND"
        # Also split comma-separated predicate clauses inside an AND list ("A is X, B concerns Y, and C is Z")
        raw_parts = [p.strip() for p in re.split(r"(?:,\s*|\s+)\band\b\s+", txt, flags=re.IGNORECASE) if p.strip()]
        parts = []
        for rp in raw_parts:
            sub = [s.strip() for s in re.split(r",\s+(?=(?:the|a|an)\s+[A-Za-z0-9_-]+\s+(?:is|are|concerns?|supports?)\b)", rp, flags=re.IGNORECASE) if s.strip()]
            parts.extend(sub)
    elif has_top_or:
        op = "OR"
        parts = [p.strip() for p in re.split(r"(?:,\s*|\s+)\bor\b\s+", txt, flags=re.IGNORECASE) if p.strip()]

    atoms = [_normalize_atom(p, kind="guard", scope_level=scope_level) for p in parts if not _TRIVIAL_IDIOM_COND_RE.match(p)]
    return atoms, op, None


def _extract_applicability_atoms(text: str, existing_atoms: Sequence[ConditionAtom]) -> List[ConditionAtom]:
    """Extracts applicability restrictions (RedCap UE, FR1/FR2, RRC states) not already in guards."""
    existing_low = " ".join(a.raw_text.lower() for a in existing_atoms)
    app: List[ConditionAtom] = []
    for ent in extract_entities(text):
        if re.match(r"^(?:RedCap\s+UE.*|FR[12](?:-[12])?|RRC_(?:IDLE|INACTIVE|CONNECTED))$", ent, re.IGNORECASE):
            if ent.lower() not in existing_low:
                app.append(
                    ConditionAtom(
                        raw_text=ent,
                        kind="applicability",
                        negated=False,
                        subject_or_param=ent,
                        state_or_value="applicable",
                        confidence=0.88,
                    )
                )
    return app


def _extract_action_core(main_body: str) -> Tuple[Optional[str], Optional[str], Optional[str]]:
    """Extracts (entity, action_verb, action_object) from the non-conditional main clause body."""
    ents = extract_entities(main_body)
    entity = ents[0] if ents else None
    # Handle passive "... for FR1" / "... for 12 bit SN"
    tail_for = re.search(r"\bfor\s+([^,;:.]+)$", main_body, re.IGNORECASE)
    if tail_for:
        te = extract_entities(tail_for.group(1))
        if te:
            entity = te[0]

    # Look for modal + verb first, else descriptive verb
    mod_m = re.search(
        r"\b(?:shall(?:\s+not)?|must(?:\s+not)?|should(?:\s+not)?|may(?:\s+not)?|cannot|can)\s+(?:be\s+)?([a-zA-Z]+)\s*(.*)$",
        main_body,
        re.IGNORECASE,
    )
    if mod_m:
        return entity, _lemma(mod_m.group(1)), (mod_m.group(2).strip(" .;,:") or None)

    _, v, o = _extract_descriptive_verb_tail(main_body)
    return entity, v, o


def _parse_clause_with_conditions(
    clause_text: str,
    raw_clause: str,
    inherited_guards: Sequence[ConditionAtom] = (),
    inherited_entity: Optional[str] = None,
) -> ConditionScopeClause:
    """Extracts a ConditionScopeClause from one sentence/clause."""
    seg = re.sub(r"\s+", " ", clause_text).strip()
    work = _DOC_INTRO_RE.sub("", seg).strip()

    # Check uncertainty cues
    if _STRIPPED_EQ_RE.search(raw_clause):
        return ConditionScopeClause(
            source_span=seg,
            confidence=0.2,
            uncertain_reason="stripped_equation_gap",
        )

    exceptions: List[ConditionAtom] = []
    # 1. Extract exceptions ("unless ...", "except ...")
    exc_splits = _EXCEPTION_SPLIT_RE.split(work)
    if len(exc_splits) > 1:
        # Rebuild main part + capture each (keyword + body)
        main_parts = [exc_splits[0]]
        i = 1
        while i + 1 < len(exc_splits):
            kw = exc_splits[i].strip()
            body = exc_splits[i + 1].strip()
            # If another exception nested inside body -> mark uncertain if conflicting
            if re.search(r"\b(?:unless|except)\b", body, re.IGNORECASE):
                return ConditionScopeClause(
                    source_span=seg,
                    confidence=0.25,
                    uncertain_reason="nested_double_exception",
                )
            exceptions.append(_normalize_atom(f"{kw} {body}", kind="exception"))
            i += 2
        if len(exceptions) >= 2:
            return ConditionScopeClause(
                source_span=seg,
                confidence=0.25,
                uncertain_reason="nested_double_exception",
            )
        work = " ".join(main_parts).strip(" ,;:")

    guards: List[ConditionAtom] = list(inherited_guards)
    ops: List[str] = []
    unc_reason: Optional[str] = None

    # 2. Extract leading conditions ("If X, ...", "When Y, ...")
    for _ in range(4):
        lm = _LEADING_COND_RE.match(work)
        if not lm:
            break
        cond_str = lm.group(1).strip()
        if _BARE_PRONOUN_RE.match(cond_str) and not inherited_guards:
            unc_reason = "unresolved_pronoun_in_condition"
        g_atoms, g_op, g_unc = _split_boolean_conditions(cond_str)
        if g_unc:
            unc_reason = g_unc
        guards.extend(g_atoms)
        if g_op:
            ops.append(g_op)
        work = work[lm.end():].strip()

    # 3. Extract trailing conditions ("... if Z", "... only if W", "... when ...")
    tm = _TRAILING_COND_RE.search(work)
    if tm:
        cond_str = f"{tm.group(1)} {tm.group(2)}".strip()
        g_atoms, g_op, g_unc = _split_boolean_conditions(cond_str)
        if g_unc:
            unc_reason = g_unc
        guards.extend(g_atoms)
        if g_op:
            ops.append(g_op)
        work = work[:tm.start()].strip(" ,;:")

    # 4. Add implicit applicability restrictions from full clause if not already in guards
    guards.extend(_extract_applicability_atoms(seg, guards))

    entity, verb, obj = _extract_action_core(work)
    if not entity:
        entity = inherited_entity

    # Determine overall compound operator across extracted guards
    if "MIXED" in ops:
        comp_op = "MIXED"
    elif "OR" in ops and "AND" in ops:
        comp_op = "MIXED"
    elif "OR" in ops:
        comp_op = "OR"
    elif "AND" in ops or len([g for g in guards if g.kind in ("guard", "else_branch")]) > 1:
        comp_op = "AND"
    else:
        comp_op = None

    if unc_reason:
        return ConditionScopeClause(
            entity=entity,
            action_verb=verb,
            action_object=obj,
            guards=guards,
            exceptions=exceptions,
            compound_operator=comp_op,
            source_span=seg,
            confidence=0.25,
            uncertain_reason=unc_reason,
        )

    return ConditionScopeClause(
        entity=entity,
        action_verb=verb,
        action_object=obj,
        guards=guards,
        exceptions=exceptions,
        compound_operator=comp_op,
        source_span=seg,
        confidence=0.90 if (verb or guards or exceptions) else 0.45,
        uncertain_reason=None if (verb or guards or exceptions) else "no_condition_or_action_extracted",
    )


def extract_condition_clauses(text: str, is_evidence: bool = False) -> List[ConditionScopeClause]:
    """
    Extracts ConditionScopeClauses from a claim or multi-line 3GPP passage,
    preserving nested `1>`..`7>` guard stacks and inverting `if` conditions on `else` branches.
    """
    if not is_evidence:
        return [
            _parse_clause_with_conditions(blk, raw_clause=blk)
            for blk in _split_clauses_safe(text)
        ]

    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    clauses: List[ConditionScopeClause] = []
    # Stack entries: (level, List[ConditionAtom], is_if_branch)
    cond_stack: List[Tuple[int, List[ConditionAtom], str]] = []
    last_if_at_level: Dict[int, List[ConditionAtom]] = {}
    governing_entity: Optional[str] = None

    for ln in lines:
        level_m = re.match(r"^(\d+)>\s*(.*)$", ln)
        if level_m:
            lvl = int(level_m.group(1))
            content = level_m.group(2).strip()
            while cond_stack and cond_stack[-1][0] >= lvl:
                cond_stack.pop()
            # Clear deeper last_if records when outer level changes
            for k in [k for k in last_if_at_level if k > lvl]:
                del last_if_at_level[k]

            if re.match(r"^else\s+if\b", content, re.IGNORECASE):
                prev_if = last_if_at_level.get(lvl, [])
                neg_prev = [
                    a.model_copy(update={
                        "kind": "else_branch",
                        "negated": not a.negated,
                        "raw_text": f"not ({a.raw_text})",
                    })
                    for a in prev_if
                ]
                atoms, _, _ = _split_boolean_conditions(re.sub(r"^else\s+", "", content, flags=re.IGNORECASE), scope_level=lvl)
                last_if_at_level[lvl] = atoms
                cond_stack.append((lvl, neg_prev + atoms, "else_if"))
                if content.endswith(":"):
                    continue
            elif re.match(r"^else\b", content, re.IGNORECASE):
                prev_if = last_if_at_level.get(lvl, [])
                neg_prev = [
                    a.model_copy(update={
                        "kind": "else_branch",
                        "negated": not a.negated,
                        "raw_text": f"not ({a.raw_text})",
                    })
                    for a in prev_if
                ]
                cond_stack.append((lvl, neg_prev, "else"))
                if content.endswith(":"):
                    continue
            elif re.match(r"^(?:if|when)\b", content, re.IGNORECASE):
                atoms, _, _ = _split_boolean_conditions(content.rstrip(":"), scope_level=lvl)
                last_if_at_level[lvl] = atoms
                cond_stack.append((lvl, atoms, "if"))
                ents = extract_entities(content)
                for e in ents:
                    if re.search(r"\b(?:UE|RedCap|entity|gNB|network|NCR)\b", e, re.IGNORECASE):
                        governing_entity = e
                        break
                if content.endswith(":"):
                    continue
            elif re.match(r"^(?:for\s+each|for)\b", content, re.IGNORECASE):
                # Loop headers ("for each measId...") provide context without overriding `if` branch guards
                if content.endswith(":"):
                    continue
        elif not ln.startswith(("-", "*", "•")):
            ents = extract_entities(ln)
            if ents and re.match(r"^(?:The\s+)?(?:UE|gNB|network|MAC\s+entity|PDCP|RLC)", ln, re.IGNORECASE):
                governing_entity = ents[0]

        clean_ln = _STEP_PREFIX_RE.sub("", ln).strip()
        if not clean_ln or clean_ln.endswith(":"):
            continue

        inherited_guards = [a for _, atom_list, _ in cond_stack for a in atom_list]
        for blk in _split_clauses_safe(clean_ln):
            if blk.endswith(":"):
                continue
            clauses.append(
                _parse_clause_with_conditions(
                    blk,
                    raw_clause=blk,
                    inherited_guards=inherited_guards,
                    inherited_entity=governing_entity,
                )
            )

    return clauses


# ---------------------------------------------------------------------------
# Condition Comparison & Scope Attribution
# ---------------------------------------------------------------------------

def _atom_similarity(a1: ConditionAtom, a2: ConditionAtom) -> float:
    """Computes semantic-token overlap between two ConditionAtoms (ignoring polarity)."""
    # Strip negation markers for topic alignment so we can detect polarity flip cleanly!
    def _topic_toks(a: ConditionAtom) -> Set[str]:
        t = re.sub(r"\b(?:not|never|absent|omitted|missing|does\s+not|is\s+not|are\s+not)\b", " ", a.raw_text, flags=re.IGNORECASE)
        toks = _cond_tokens(t)
        # Keep explicit parameter/entity identifiers strong
        return toks

    t1 = _topic_toks(a1)
    t2 = _topic_toks(a2)
    if not t1 or not t2:
        return 0.0
    # Explicit parameter mismatch guard (e.g. T316 vs T321, FR1 vs FR2)
    p1 = {p.lower() for p in extract_parameters(a1.raw_text)}
    p2 = {p.lower() for p in extract_parameters(a2.raw_text)}
    if p1 and p2 and p1.isdisjoint(p2):
        return 0.0
    e1 = {e.lower() for e in extract_entities(a1.raw_text) if e.lower() in {"fr1", "fr2", "e-utra", "nr"}}
    e2 = {e.lower() for e in extract_entities(a2.raw_text) if e.lower() in {"fr1", "fr2", "e-utra", "nr"}}
    if e1 and e2 and e1.isdisjoint(e2):
        return 0.0

    return len(t1 & t2) / min(len(t1), len(t2))


def _is_established_by_context(atom: ConditionAtom, context_text: Optional[str]) -> bool:
    """Checks whether an omitted condition was already established by the question or surrounding context."""
    if not context_text or not context_text.strip():
        return False
    ctx_atoms, _, _ = _split_boolean_conditions(context_text)
    ctx_app = _extract_applicability_atoms(context_text, [])
    all_ctx = ctx_atoms + ctx_app
    # Also check direct topic token coverage inside question text
    a_toks = _cond_tokens(re.sub(r"\bnot\b", " ", atom.raw_text, flags=re.IGNORECASE))
    ctx_toks = _cond_tokens(context_text)
    # Uncalibrated token-coverage gate for question-established conditions (see paper/research_log.md [LOG-16]).
    if a_toks and (len(a_toks & ctx_toks) / len(a_toks)) >= 0.70:
        # Ensure context doesn't negate the atom!
        for ca in all_ctx:
            if _atom_similarity(atom, ca) >= _COND_MATCH_THRESHOLD and ca.negated != atom.negated:
                return False
        return True
    return False


def _action_score(cc: ConditionScopeClause, ec: ConditionScopeClause) -> float:
    """Scores how closely a claim's main action matches an evidence clause's action."""
    if cc.entity and ec.entity and not _entities_compatible(cc.entity, ec.entity):
        return 0.0
    c_toks = _cond_tokens(cc.action_object or "") | ({_lemma(cc.action_verb)} if cc.action_verb else set())
    e_toks = _cond_tokens(ec.action_object or "") | ({_lemma(ec.action_verb)} if ec.action_verb else set())
    if not c_toks or not e_toks:
        return 0.0
    # If both action objects specify concrete numbers (e.g., "6 seconds" vs "16 seconds"), prevent cross-branch alignment on different values
    c_nums = set(re.findall(r"\b\d+(?:\.\d+)?\b", cc.action_object or ""))
    e_nums = set(re.findall(r"\b\d+(?:\.\d+)?\b", ec.action_object or ""))
    if c_nums and e_nums and c_nums.isdisjoint(e_nums):
        return 0.0
    vmatch = bool(cc.action_verb and ec.action_verb and _lemma(cc.action_verb) == _lemma(ec.action_verb))
    cov = len(c_toks & e_toks) / min(len(c_toks), len(e_toks))
    return min(1.0, (0.35 + 0.65 * cov) if vmatch else cov * 0.8)


def verify_conditional_scope(
    claim_id: str,
    claim_text: str,
    evidence_texts: Sequence[str],
    question_context: Optional[str] = None,
) -> ConditionVerificationResult:
    """
    Verifies that every condition, exception, `else`-branch negation, and
    applicability restriction in `claim_text` aligns with `evidence_texts` for
    the same `(entity, action)`.
    """
    claim_clauses = extract_condition_clauses(claim_text, is_evidence=False)
    if not claim_clauses:
        return ConditionVerificationResult(
            claim_id=claim_id,
            status=BindingStatus.MATCHED,
            relation_type=ConditionRelationType.EQUIVALENT,
            claim_clauses=[],
            evidence_clause_count=0,
            comparisons=[],
            flags=[],
            summary="No conditional or action clauses present in claim.",
        )

    if any(cc.confidence < 0.5 or cc.uncertain_reason for cc in claim_clauses):
        reasons = [cc.uncertain_reason or "uncertain_condition_syntax" for cc in claim_clauses if cc.uncertain_reason]
        return ConditionVerificationResult(
            claim_id=claim_id,
            status=BindingStatus.EXTRACTION_UNCERTAIN,
            relation_type=ConditionRelationType.EXTRACTION_UNCERTAIN,
            claim_clauses=claim_clauses,
            evidence_clause_count=0,
            comparisons=[],
            flags=["extraction_uncertain"],
            summary=f"Claim conditional structure uncertain: {', '.join(reasons) or 'unparsed condition'}.",
        )

    non_empty_ev = [e for e in evidence_texts if e and e.strip()]
    if not non_empty_ev:
        return ConditionVerificationResult(
            claim_id=claim_id,
            status=BindingStatus.MISSING_EVIDENCE,
            relation_type=ConditionRelationType.MISSING_EVIDENCE,
            claim_clauses=claim_clauses,
            evidence_clause_count=0,
            comparisons=[],
            flags=["missing_evidence"],
            summary="No mapped evidence passages provided for conditional verification.",
        )

    # Parse sequential evidence passages while preserving nested 1>..7> stack across chunks
    combined_ev = "\n".join(non_empty_ev)
    ev_clauses = extract_condition_clauses(combined_ev, is_evidence=True)
    confident_ev = [ec for ec in ev_clauses if ec.confidence >= 0.5 and not ec.uncertain_reason]

    comparisons: List[ConditionComparisonDetail] = []

    for cc in claim_clauses:
        # Align evidence clauses by main action (and entity)
        scored_ev = [
            (_action_score(cc, ec), ec)
            for ec in confident_ev
        ]
        aligned = [(sc, ec) for sc, ec in scored_ev if sc >= _ACTION_MATCH_THRESHOLD]
        aligned.sort(key=lambda x: -x[0])

        if not aligned:
            comparisons.append(
                ConditionComparisonDetail(
                    claim_clause=cc,
                    status=BindingStatus.MISSING_EVIDENCE,
                    relation_type=ConditionRelationType.MISSING_EVIDENCE,
                    reason=f"No evidence clause aligned to entity={cc.entity!r}, action={cc.action_verb!r}.",
                )
            )
            continue

        # Evaluate each aligned evidence branch (a passage like Q-002 has multiple branches for 'start timer T321';
        # pick the branch that best matches the claim's guards, or diagnose the exact branch conflict!)
        branch_evals: List[Tuple[Tuple[int, int, float], ConditionComparisonDetail]] = []

        for act_sc, ec in aligned:
            # 1. Check AND vs OR substitution when both share >=2 guards on the same topic
            if (
                cc.compound_operator in {"AND", "OR"}
                and ec.compound_operator in {"AND", "OR"}
                and cc.compound_operator != ec.compound_operator
                and len(cc.guards) >= 2
                and len(ec.guards) >= 2
            ):
                # Confirm the guards actually overlap on topic (not merely implicit applicability tags)
                shared = sum(
                    1 for cg in cc.guards
                    if any(_atom_similarity(cg, eg) >= _COND_MATCH_THRESHOLD for eg in ec.guards)
                )
                if shared >= 2:
                    det = ConditionComparisonDetail(
                        claim_clause=cc,
                        status=BindingStatus.MISMATCH,
                        relation_type=ConditionRelationType.CONDITION_CONTRADICTION,
                        matched_evidence_clause=ec,
                        reason=f"Boolean operator mismatch: claim combines conditions with {cc.compound_operator}, evidence uses {ec.compound_operator}.",
                    )
                    branch_evals.append(((2, 0, -act_sc), det))
                    continue

            # 2. Match claim guards against evidence guards & check polarity reversals / branch misattributions
            polarity_flips: List[str] = []
            else_misattributions: List[str] = []
            added_guards: List[str] = []
            matched_ev_indices: Set[int] = set()

            for cg in cc.guards:
                best_idx = -1
                best_key = (-1.0, -1, -1.0)
                c_toks_cg = _cond_tokens(cg.raw_text)
                for i, eg in enumerate(ec.guards):
                    s = _atom_similarity(cg, eg)
                    e_toks_eg = _cond_tokens(eg.raw_text)
                    jacc = len(c_toks_cg & e_toks_eg) / max(1, len(c_toks_cg | e_toks_eg))
                    # Prefer higher similarity, unmatched evidence guards, and higher Jaccard (prevents subset collisions)
                    cand_key = (round(s, 3), 1 if i not in matched_ev_indices else 0, round(jacc, 3))
                    if s >= _COND_MATCH_THRESHOLD and cand_key > best_key:
                        best_key = cand_key
                        best_idx = i
                if best_idx != -1:
                    eg = ec.guards[best_idx]
                    matched_ev_indices.add(best_idx)
                    if cg.negated != eg.negated:
                        if eg.kind == "else_branch" or cg.kind == "else_branch":
                            else_misattributions.append(f"claim={cg.raw_text!r} vs evidence={eg.raw_text!r}")
                        else:
                            polarity_flips.append(f"claim={cg.raw_text!r} vs evidence={eg.raw_text!r}")
                else:
                    # Extra guard added by claim not found on this evidence branch
                    if not _is_established_by_context(cg, question_context):
                        added_guards.append(cg.raw_text)

            # 3. Check omitted evidence guards (excluding those established by question_context)
            omitted_guards: List[str] = []
            ctx_established: List[str] = []
            for i, eg in enumerate(ec.guards):
                if i in matched_ev_indices:
                    continue
                if _is_established_by_context(eg, question_context):
                    ctx_established.append(eg.raw_text)
                else:
                    omitted_guards.append(eg.raw_text)

            # 4. Check exceptions (unless / except)
            omitted_exceptions: List[str] = []
            added_exceptions: List[str] = []
            matched_exc_indices: Set[int] = set()
            for ce in cc.exceptions:
                best_ei, best_esim = -1, 0.0
                for i, ee in enumerate(ec.exceptions):
                    s = _atom_similarity(ce, ee)
                    if s > best_esim:
                        best_esim = s
                        best_ei = i
                if best_ei != -1 and best_esim >= _COND_MATCH_THRESHOLD:
                    matched_exc_indices.add(best_ei)
                else:
                    added_exceptions.append(ce.raw_text)
            for i, ee in enumerate(ec.exceptions):
                if i not in matched_exc_indices and not _is_established_by_context(ee, question_context):
                    omitted_exceptions.append(ee.raw_text)

            # Priority verdict for this branch alignment
            if else_misattributions:
                det = ConditionComparisonDetail(
                    claim_clause=cc,
                    status=BindingStatus.MISMATCH,
                    relation_type=ConditionRelationType.BRANCH_MISATTRIBUTION,
                    matched_evidence_clause=ec,
                    reason=f"Else-branch misattribution: {'; '.join(else_misattributions)}.",
                )
                branch_evals.append(((1, len(omitted_guards), -act_sc), det))
            elif polarity_flips:
                det = ConditionComparisonDetail(
                    claim_clause=cc,
                    status=BindingStatus.MISMATCH,
                    relation_type=ConditionRelationType.CONDITION_CONTRADICTION,
                    matched_evidence_clause=ec,
                    reason=f"Condition polarity reversed: {'; '.join(polarity_flips)}.",
                )
                branch_evals.append(((2, len(omitted_guards), -act_sc), det))
            elif omitted_exceptions:
                det = ConditionComparisonDetail(
                    claim_clause=cc,
                    status=BindingStatus.MISMATCH,
                    relation_type=ConditionRelationType.EXCEPTION_OMISSION,
                    matched_evidence_clause=ec,
                    omitted_exceptions=omitted_exceptions,
                    context_established_conditions=ctx_established,
                    reason=f"Exception omitted from claim: {'; '.join(omitted_exceptions)}.",
                )
                branch_evals.append(((1, len(omitted_exceptions), -act_sc), det))
            elif omitted_guards and not added_guards:
                det = ConditionComparisonDetail(
                    claim_clause=cc,
                    status=BindingStatus.MISMATCH,
                    relation_type=ConditionRelationType.UNSUPPORTED_GENERALIZATION,
                    matched_evidence_clause=ec,
                    omitted_conditions=omitted_guards,
                    context_established_conditions=ctx_established,
                    reason=f"Unsupported generalization: claim omits required condition(s): {'; '.join(omitted_guards)}.",
                )
                branch_evals.append(((1, len(omitted_guards), -act_sc), det))
            elif (added_guards or added_exceptions) and not omitted_guards:
                # Check if the added guard actually belongs to a DIFFERENT action in evidence!
                wrong_action_hit = any(
                    _action_score(cc, oec) < _ACTION_MATCH_THRESHOLD
                    and any(_atom_similarity(cg, oeg) >= _COND_MATCH_THRESHOLD for cg in cc.guards for oeg in oec.guards)
                    for oec in confident_ev
                    if oec is not ec
                )
                if wrong_action_hit:
                    det = ConditionComparisonDetail(
                        claim_clause=cc,
                        status=BindingStatus.MISMATCH,
                        relation_type=ConditionRelationType.BRANCH_MISATTRIBUTION,
                        matched_evidence_clause=ec,
                        added_conditions=added_guards + added_exceptions,
                        reason=f"Condition attached to wrong action: {', '.join(added_guards + added_exceptions)} governs a different action in evidence.",
                    )
                else:
                    det = ConditionComparisonDetail(
                        claim_clause=cc,
                        status=BindingStatus.MISMATCH,
                        relation_type=ConditionRelationType.OVERSPECIFICATION,
                        matched_evidence_clause=ec,
                        added_conditions=added_guards + added_exceptions,
                        reason=f"Overspecification: claim adds unsupported restriction(s): {'; '.join(added_guards + added_exceptions)}.",
                    )
                branch_evals.append(((1, len(added_guards) + len(added_exceptions), -act_sc), det))
            elif added_guards and omitted_guards:
                det = ConditionComparisonDetail(
                    claim_clause=cc,
                    status=BindingStatus.MISMATCH,
                    relation_type=ConditionRelationType.BRANCH_MISATTRIBUTION,
                    matched_evidence_clause=ec,
                    omitted_conditions=omitted_guards,
                    added_conditions=added_guards,
                    reason=(
                        f"Incorrect branch/condition attribution: claim uses {added_guards} "
                        f"instead of evidence condition(s) {omitted_guards}."
                    ),
                )
                branch_evals.append(((1, len(omitted_guards) + len(added_guards), -act_sc), det))
            else:
                det = ConditionComparisonDetail(
                    claim_clause=cc,
                    status=BindingStatus.MATCHED,
                    relation_type=ConditionRelationType.EQUIVALENT,
                    matched_evidence_clause=ec,
                    context_established_conditions=ctx_established,
                    reason=(
                        "Conditional scope and exceptions match evidence"
                        + (f" (context-established: {len(ctx_established)})" if ctx_established else "")
                        + "."
                    ),
                )
                branch_evals.append(((0, 0, -act_sc), det))

        branch_evals.sort(key=lambda x: x[0])
        comparisons.append(branch_evals[0][1])

    statuses = [c.status for c in comparisons]
    flags: List[str] = []
    if BindingStatus.MISMATCH in statuses:
        overall = BindingStatus.MISMATCH
        mismatches = [c for c in comparisons if c.status == BindingStatus.MISMATCH]
        overall_rel = mismatches[0].relation_type
        flags = list(dict.fromkeys(c.relation_type.value for c in mismatches))
        summary = "; ".join(c.reason for c in mismatches)
    elif BindingStatus.MISSING_EVIDENCE in statuses:
        overall = BindingStatus.MISSING_EVIDENCE
        overall_rel = ConditionRelationType.MISSING_EVIDENCE
        flags = ["missing_evidence"]
        summary = "; ".join(c.reason for c in comparisons if c.status == BindingStatus.MISSING_EVIDENCE)
    elif BindingStatus.EXTRACTION_UNCERTAIN in statuses:
        overall = BindingStatus.EXTRACTION_UNCERTAIN
        overall_rel = ConditionRelationType.EXTRACTION_UNCERTAIN
        flags = ["extraction_uncertain"]
        summary = "; ".join(c.reason for c in comparisons if c.status == BindingStatus.EXTRACTION_UNCERTAIN)
    else:
        overall = BindingStatus.MATCHED
        overall_rel = ConditionRelationType.EQUIVALENT
        summary = "All conditional scopes, exceptions, and applicability constraints align with evidence."

    return ConditionVerificationResult(
        claim_id=claim_id,
        status=overall,
        relation_type=overall_rel,
        claim_clauses=claim_clauses,
        evidence_clause_count=len(ev_clauses),
        comparisons=comparisons,
        flags=flags,
        summary=summary,
    )
