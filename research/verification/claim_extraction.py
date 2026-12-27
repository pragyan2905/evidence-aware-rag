"""
Component A: Atomic Claim Extraction (deterministic, zero-cost, reproducible).

Decomposes a generated 3GPP answer into independently verifiable factual claims
while preserving:
  - exact inline citation tags attached to each clause or sentence,
  - numbers, units, timers, parameter identifiers, negations, and release labels,
  - technical abbreviations, decimal numbers, and dotted clause IDs (no broken splits).

Design note:
This module intentionally avoids calling a paid LLM so verification experiments
can be reproduced locally at zero cost. Its conservative clause-splitting rules
favor preserving factual meaning over over-fragmenting sentences.
"""

import re
from typing import List, Tuple

from research.verification.schemas import ClaimExtractionResult, ExtractedClaim

# Disclaimers appended by the baseline guardrails are metadata, not factual claims.
_DISCLAIMER_RE = re.compile(
    r"\n*\[(?:DISCLAIMER|NOTICE):[^\]]*\]\s*$",
    flags=re.IGNORECASE | re.DOTALL,
)

# Inline citations emitted by the 3GPP RAG generator are UUIDs (or short chunk/evidence IDs
# containing hex/digits/hyphens/colons/underscores, or explicit TS references).
# Ordinary bracketed notes like [Note 1] or [Optional] are intentionally excluded.
_UUID_RE = re.compile(
    r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$"
)
_EXPLICIT_ID_RE = re.compile(r"^(?:c\d+|chunk[-_]\w+|ev[-_]\w+|w\d+)$", flags=re.IGNORECASE)
_BRACKET_RE = re.compile(r"\[([^\[\]]+)\]")

# Abbreviations that end with a period and must not trigger a sentence boundary.
_ABBREV_PATTERNS = [
    r"\be\.g\.",
    r"\bi\.e\.",
    r"\bvs\.",
    r"\bapprox\.",
    r"\betc\.",
    r"\bFig\.",
    r"\bSec\.",
    r"\bRef\.",
    r"\bno\.",
]
_DOT_PLACEHOLDER = "\x00"

# Finite/auxiliary/action verbs common in 3GPP specification answers.
_CLAUSE_VERBS = {
    "is", "are", "was", "were", "be", "been",
    "has", "have", "had", "does", "do", "did",
    "shall", "must", "should", "may", "can", "will", "could", "would",
    "supports", "support", "supported",
    "uses", "use", "used",
    "sets", "set", "starts", "start", "stops", "stop", "resets", "reset",
    "expires", "expire", "triggers", "trigger", "initiates", "initiate",
    "applies", "apply", "configures", "configure", "reconfigures", "reconfigure",
    "requires", "require", "allows", "allow", "enables", "enable",
    "provides", "provide", "contains", "contain", "includes", "include",
    "defines", "define", "specifies", "specify", "indicates", "indicate",
    "moves", "move", "transitions", "transition", "operates", "operate",
    "enters", "enter", "exits", "exit", "switches", "switch",
    "establishes", "establish", "releases", "release", "terminates", "terminate",
    "suspends", "suspend", "resumes", "resume", "clears", "clear", "stores", "store",
    "updates", "update", "selects", "select", "reselects", "reselect",
    "determines", "determine", "evaluates", "evaluate", "checks", "check",
    "measures", "measure", "computes", "compute", "calculates", "calculate",
    "allocates", "allocate", "schedules", "schedule", "maps", "map",
    "encodes", "encode", "decodes", "decode", "handles", "handle",
    "carries", "carry", "forwards", "forward", "retransmits", "retransmit",
    "discards", "discard", "drops", "drop", "acknowledges", "acknowledge",
    "remains", "remain", "maintains", "maintain", "monitors", "monitor",
    "reports", "report", "transmits", "transmit", "receives", "receive",
    "sends", "send", "performs", "perform", "replaces", "replace",
    "changed", "changes", "change", "introduces", "introduced", "adds", "added",
    "removes", "removed", "consists", "consist", "corresponds", "correspond",
    "differs", "differ", "exceeds", "exceed", "equals", "equal",
}

# Patterns indicating a high-stakes claim (for selective abstention / prioritization).
_CRITICAL_RE = re.compile(
    r"\b(?:"
    r"shall|must|never|cannot|only|not"
    r"|T\d{3,4}"
    r"|Rel(?:ease)?[-\s]*\d{2}"
    r"|\d+(?:\.\d+)?\s*(?:ms|s|us|ns|Hz|kHz|MHz|GHz|dB|dBm|bps|kbps|Mbps|Gbps|bits?|bytes?|slots?|symbols?|frames?|subframes?|PRBs?|RBs?|%)"
    r"|\d+(?:\.\d+)?"
    r")\b",
    flags=re.IGNORECASE,
)

_LEAD_IN_RE = re.compile(
    r"^(?:in summary|summary|note|overview|key points?|the following|here (?:is|are))[^:]*:\s*$",
    flags=re.IGNORECASE,
)


def _is_heading_or_leadin(text: str) -> bool:
    stripped = text.strip()
    return bool(stripped.endswith(":") or _LEAD_IN_RE.match(stripped))

_LIST_PREFIX_RE = re.compile(r"^\s*(?:[-*•]|\d+[.)])\s+")
_BOLD_MD_RE = re.compile(r"\*\*([^*]+)\*\*")


def _is_citation_token(raw_inner: str) -> bool:
    token = raw_inner.strip()
    if not token:
        return False
    return bool(_UUID_RE.match(token) or _EXPLICIT_ID_RE.match(token))


def _extract_inline_citations(text: str) -> Tuple[str, List[str]]:
    """
    Pulls recognized citation tokens from [brackets] and returns (cleaned_text, unique_citations).
    Preserves non-citation brackets such as [Note 1] or ASN.1 array notation.
    """
    citations: List[str] = []

    def _replace(match: re.Match) -> str:
        inner = match.group(1).strip()
        # Handle comma-separated IDs inside one bracket defensively
        parts = [p.strip() for p in inner.split(",") if p.strip()]
        if parts and all(_is_citation_token(p) for p in parts):
            for p in parts:
                if p not in citations:
                    citations.append(p)
            return ""
        return match.group(0)

    cleaned = _BRACKET_RE.sub(_replace, text)
    # Collapse leftover double spaces or spaces before punctuation
    cleaned = re.sub(r"[ \t]{2,}", " ", cleaned)
    cleaned = re.sub(r"\s+([.,;:])", r"\1", cleaned)
    return cleaned.strip(), citations


def _mask_non_boundary_dots(text: str) -> str:
    """Temporarily masks periods in abbreviations, decimals, TS numbers, and clause IDs."""
    masked = text
    for pat in _ABBREV_PATTERNS:
        masked = re.sub(pat, lambda m: m.group(0).replace(".", _DOT_PLACEHOLDER), masked, flags=re.IGNORECASE)
    # Decimal / clause / TS numbers: digits followed by dot and digits (e.g. 38.331, 5.3.3.7, 3.5)
    while True:
        updated = re.sub(r"(\d)\.(\d)", rf"\1{_DOT_PLACEHOLDER}\2", masked)
        if updated == masked:
            break
        masked = updated
    return masked


def _unmask_dots(text: str) -> str:
    return text.replace(_DOT_PLACEHOLDER, ".")


def _strip_markdown_noise(line: str) -> str:
    line = _LIST_PREFIX_RE.sub("", line).strip()
    line = _BOLD_MD_RE.sub(r"\1", line)
    return line.strip()


def _has_finite_verb(text: str) -> bool:
    # Mask noun uses of 'release' (e.g. 'Release 17', 'this release', 'the release')
    # and strip parentheticals like '(such as ... unless ... are ...)' so NP modifiers
    # do not masquerade as independent main-clause verbs.
    cleaned = re.sub(r"\([^)]*\)", " ", text)
    cleaned = re.sub(r"\b(?:this|that|the|a|same|previous|next|3GPP)\s+release\b", " ", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\bRelease\s+\d+\b", " ", cleaned, flags=re.IGNORECASE)
    words = re.findall(r"[A-Za-z][A-Za-z0-9_-]*", cleaned)
    return any(w.lower() in _CLAUSE_VERBS for w in words)


def _strip_parentheticals(text: str) -> str:
    return re.sub(r"\([^)]*\)", " ", text)


_LEADING_ADVERBS = {
    "unconditionally",
    "also",
    "instead",
    "explicitly",
    "automatically",
    "then",
    "subsequently",
    "only",
    "directly",
    "separately",
    "still",
}


def _starts_with_verb_or_adv_verb(text: str) -> bool:
    tokens = text.split()
    if not tokens:
        return False
    w0 = re.sub(r"^[^A-Za-z0-9]+|[^A-Za-z0-9_-]+$", "", tokens[0]).lower()
    if w0 in _CLAUSE_VERBS:
        return True
    if w0 in _LEADING_ADVERBS and len(tokens) >= 2:
        w1 = re.sub(r"^[^A-Za-z0-9]+|[^A-Za-z0-9_-]+$", "", tokens[1]).lower()
        return w1 in _CLAUSE_VERBS
    return False


def _ensure_period(text: str) -> str:
    text = text.strip()
    if not text:
        return ""
    if text[-1] in ".!?":
        return text
    return text + "."


_COND_SUBORD_RE = re.compile(
    r"\b(?:if|when|whenever|while|unless|except|provided\s+that|only\s+if|in\s+case(?:\s+that)?|upon)\b",
    re.IGNORECASE,
)
_LEADING_SCOPE_PREFIX_RE = re.compile(
    r"^((?:(?:In|Under|Per|According\s+to|For|During|Within)\s+(?:3GPP\s+|Rel(?:ease)?[-\s]*\d+\s+|TS\s*\d+\.\d+[^,]*|[^,]{2,90}?),\s+)+)",
    re.IGNORECASE,
)
_LEADING_COND_INTRO_RE = re.compile(
    r"^((?:(?:if|when|whenever|while|unless|except(?:\s+for|\s+when|\s+if)?|provided\s+that|only\s+if|in\s+case(?:\s+that)?|upon)\b[^,]{3,160},\s+)+)",
    re.IGNORECASE,
)
_NORMATIVE_MODAL_RE = re.compile(r"\b(?:shall|must|may|should|can|cannot)\b", re.IGNORECASE)
_CONTRAST_OR_EXCEPTION_JOIN_RE = re.compile(r"^\s*(?:rather\s+than|instead\s+of|unless|except|otherwise)\b", re.IGNORECASE)
_REL_TAG_RE = re.compile(r"\b(?:Rel(?:ease)?[-\s]*\d{2}|TS\s*\d{2}\.\d{3})\b", re.IGNORECASE)
_CLAUSE_LIST_PREFIX_RE = re.compile(r"\bclauses?\s+\d+(?:\.\d+)*(?:\s*,\s*\d+(?:\.\d+)*)*\s*$", re.IGNORECASE)


def _extract_leading_subject(clause: str) -> str:
    """
    Extracts the full leading scope (optional doc/release intro, optional leading
    conditional antecedent, subject NP, and shared normative modal) before the
    first main finite verb so shared-subject splits preserve scope and modality:
      'In Rel-17, when T316 is running, the UE shall stop T316 and clear VarRLF-Report'
      -> prefix 'In Rel-17, when T316 is running, the UE shall'
    """
    prefix_parts: List[str] = []
    work = clause.strip()

    sm = _LEADING_SCOPE_PREFIX_RE.match(work)
    if sm:
        prefix_parts.append(sm.group(1).strip())
        work = work[sm.end():].strip()

    cm = _LEADING_COND_INTRO_RE.match(work)
    if cm:
        prefix_parts.append(cm.group(1).strip())
        work = work[cm.end():].strip()

    tokens = work.split()
    for idx, tok in enumerate(tokens):
        clean = re.sub(r"^[^A-Za-z0-9]+|[^A-Za-z0-9_-]+$", "", tok).lower()
        if clean in _CLAUSE_VERBS:
            if 1 <= idx <= 8:
                subj = " ".join(tokens[:idx]).strip()
                # If the finite verb is a shared normative auxiliary ('shall', 'must', etc.)
                # followed by a bare infinitive verb, include the modal so 'shall X and Y'
                # preserves 'shall' on both claims.
                if clean in {"shall", "must", "should", "may", "can"} and idx + 1 < len(tokens):
                    next_w = re.sub(r"^[^A-Za-z0-9]+|[^A-Za-z0-9_-]+$", "", tokens[idx + 1]).lower()
                    if next_w in _CLAUSE_VERBS:
                        subj = f"{subj} {tokens[idx]}".strip()
                return " ".join(prefix_parts + [subj]).strip()
            return ""
    return ""


def _should_block_conditional_split(left: str, right: str, connector: str) -> bool:
    """
    Prevents splitting inside compound conditional antecedents, trailing multi-part
    conditions, exceptions, or 'rather than' alternatives, which would detach
    conditions/scopes from their main action.
    """
    if _CONTRAST_OR_EXCEPTION_JOIN_RE.search(right):
        return True

    # Strip doc/release intro to inspect the grammatical start of left
    body_left = _LEADING_SCOPE_PREFIX_RE.sub("", left.strip()).strip()
    conn_low = connector.lower().strip()

    # 0. Never split inside a numbered/dotted clause list ("clauses 6.3.1.1, 6.3.1.4, and 6.3.1.6 apply...")
    if _CLAUSE_LIST_PREFIX_RE.search(left.strip()) or re.match(r"^\d+(?:\.\d+)+\b", right.strip()):
        return True

    # 1. Left starts with a conditional/exception marker: only split if left already
    #    contains a complete main action (comma + main clause subject/verb) AND isn't
    #    just part of a nested antecedent ("when X, if Y, and Z, main_action").
    if re.match(r"^(?:if|when|whenever|while|unless|except|provided\s+that|only\s+if|in\s+case|upon)\b", body_left, re.IGNORECASE):
        if "," not in body_left:
            # No comma yet separating antecedent from main action -> still inside antecedent!
            return True
        if not _NORMATIVE_MODAL_RE.search(body_left) and "," in right:
            return True

    # 2. Trailing compound condition ("... shall start T321 ... when A, B, and C", e.g. Q-002 C1)
    #    or "by assuming that A is not configured, or B is configured and C are..., unless stated otherwise" (Q-006):
    #    If left already contains a conditional/exception/assuming keyword AFTER a main verb, and right
    #    has no standalone normative modal/new top-level condition, right is part of the
    #    trailing condition list — do NOT tear it off as an independent assertion!
    cond_or_assume_m = re.search(
        r"\b(?:if|when|whenever|while|unless|except|provided\s+that|only\s+if|in\s+case(?:\s+that)?|upon|(?:by\s+)?assuming(?:\s+that)?)\b",
        body_left,
        re.IGNORECASE,
    )
    if conn_low in {"and", "while"} and cond_or_assume_m:
        if _has_finite_verb(body_left[:cond_or_assume_m.start()]):
            if not _NORMATIVE_MODAL_RE.search(right) and not re.match(
                r"^(?:in|under|for|whereas)\b", right.strip(), re.IGNORECASE
            ):
                return True

    # 3. Subordinate ", while ..." guard modifying a conditional/normative clause
    if conn_low == "while" and (_COND_SUBORD_RE.search(body_left) or _NORMATIVE_MODAL_RE.search(body_left)):
        if not _REL_TAG_RE.search(right):
            return True

    return False


def _split_compound_clause(sentence: str) -> List[str]:
    """
    Conservatively splits a sentence into atomic clauses only when each side
    is substantive, expresses an independent statement, and splitting preserves
    conditional antecedents, release qualifiers, and exception scopes.
    """
    base = sentence.strip().rstrip(".")
    if not base:
        return []

    # 1. Semicolons between substantive clauses (preserve leading scope prefix if right omits it)
    semi_parts = [p.strip() for p in base.split(";") if p.strip()]
    if len(semi_parts) > 1 and all(len(p.split()) >= 4 and _has_finite_verb(p) for p in semi_parts):
        sm = _LEADING_SCOPE_PREFIX_RE.match(semi_parts[0])
        lead_scope = sm.group(1).strip() if sm else ""
        out: List[str] = []
        for idx_p, p in enumerate(semi_parts):
            p_clean = re.sub(r"^(?:whereas|while|however)\s+", "", p, flags=re.IGNORECASE).strip() if idx_p > 0 else p
            if idx_p > 0 and lead_scope and not _LEADING_SCOPE_PREFIX_RE.match(p_clean) and not _REL_TAG_RE.search(p_clean):
                p_with_scope = f"{lead_scope} {p_clean}"
            else:
                p_with_scope = p_clean
            out.extend(_split_compound_clause(p_with_scope))
        return out

    # 2. Contrast/conjunction boundaries with comma: ", whereas ", ", while ", ", but ", ", and "
    comma_conj = re.split(r",\s+(?=(?:whereas|while|but|and)\b)", base, maxsplit=1, flags=re.IGNORECASE)
    if len(comma_conj) == 2:
        left = comma_conj[0].strip()
        right_raw = comma_conj[1].strip()
        conn_m = re.match(r"^(whereas|while|but|and)\b\s*", right_raw, flags=re.IGNORECASE)
        conn = conn_m.group(1) if conn_m else ""
        right = right_raw[conn_m.end():].strip() if conn_m else right_raw
        if (
            len(left.split()) >= 4
            and len(right.split()) >= 4
            and _has_finite_verb(left)
            and _has_finite_verb(right)
            and not _should_block_conditional_split(left, right, conn)
        ):
            if _starts_with_verb_or_adv_verb(right):
                subj = _extract_leading_subject(left)
                if subj:
                    right = f"{subj} {right}"
            else:
                # Re-attach leading release/spec scope if right lacks its own release/scope intro
                sm = _LEADING_SCOPE_PREFIX_RE.match(left)
                if sm and not _LEADING_SCOPE_PREFIX_RE.match(right) and not _REL_TAG_RE.search(right):
                    right = f"{sm.group(1).strip()} {right}"
            return _split_compound_clause(left) + _split_compound_clause(right)

    # 3. Shared-subject verb-phrase split without comma: "... <subj> <verb1> ... and <verb2> ..."
    and_match = re.search(r"\s+and\s+", base, flags=re.IGNORECASE)
    if and_match:
        left = base[:and_match.start()].strip()
        right = base[and_match.end():].strip()
        if (
            len(left.split()) >= 4
            and len(right.split()) >= 4
            and _has_finite_verb(left)
            and _has_finite_verb(right)
            and not _should_block_conditional_split(left, right, "and")
        ):
            # Only split when right begins directly with a verb (or adverb+verb)
            if _starts_with_verb_or_adv_verb(right):
                subj = _extract_leading_subject(left)
                if subj:
                    rebuilt_right = f"{subj} {right}"
                    return [left, rebuilt_right]
            # Or when left has a full clause and right introduces a new subject+verb (e.g. "T300 is 100 ms and T319 is 200 ms")
            elif _has_finite_verb(" ".join(_strip_parentheticals(right).split()[1:])):
                # Avoid false splits when "and" only joins items inside a prepositional/object list
                if not re.search(r"\b(?:between|both|including|such\s+as|applicable(?:\s+only)?\s+to|based\s+on|to|for|of|with|on|in|from)\s*$", left, re.IGNORECASE):
                    sm = _LEADING_SCOPE_PREFIX_RE.match(left)
                    if sm and not _LEADING_SCOPE_PREFIX_RE.match(right) and not _REL_TAG_RE.search(right):
                        right = f"{sm.group(1).strip()} {right}"
                    return [left, right]

    return [base]


_GENERIC_TRANSITION_RE = re.compile(
    r"^(?:specifically|in\s+detail|for\s+example|namely|in\s+summary|summary|note|overview|key\s+points?)\s*:\s*$",
    re.IGNORECASE,
)


def _split_sentences(text: str) -> List[str]:
    """
    Splits cleaned answer text into sentence/line units without breaking 3GPP notation.
    Preserves shared introductory context for bullet/numbered lists and carries
    preceding document/conditional context across generic transitions like 'Specifically:'.
    """
    sentences: List[str] = []
    active_leadin: str = ""
    active_doc_scope: str = ""

    for raw_line in text.splitlines():
        is_list_item = bool(_LIST_PREFIX_RE.match(raw_line))
        line = _strip_markdown_noise(raw_line)
        if not line:
            continue
        # Skip pure markdown headings (e.g. "## Overview")
        if line.startswith("#"):
            active_leadin = ""
            continue
        # Strip trailing generic transition ("...capabilities [uuid]. Specifically:")
        trail_trans = re.search(
            r"(?<=[.!?\]])\s+(?:specifically|in\s+detail|for\s+example|namely)\s*:\s*$",
            line,
            re.IGNORECASE,
        )
        if trail_trans:
            line = line[:trail_trans.start()].strip()
            active_leadin = ""
        if _is_heading_or_leadin(line):
            if _GENERIC_TRANSITION_RE.match(line):
                active_leadin = ""
            else:
                active_leadin = line
                sm = _LEADING_SCOPE_PREFIX_RE.match(line)
                if sm:
                    active_doc_scope = sm.group(1).strip()
            continue

        if is_list_item:
            if active_leadin:
                # Attach shared list stem without dropping citations/context
                line = f"{active_leadin} {line}"
            elif active_doc_scope and not _LEADING_SCOPE_PREFIX_RE.match(line) and not _REL_TAG_RE.search(line):
                line = f"{active_doc_scope} {line}"
        else:
            active_leadin = ""
            sm = _LEADING_SCOPE_PREFIX_RE.match(line)
            if sm:
                active_doc_scope = sm.group(1).strip()

        masked = _mask_non_boundary_dots(line)
        # Keep trailing citations with the sentence they follow:
        #   "Sentence one [uuid1]. Sentence two." -> split after "."
        #   "Sentence one. [uuid1] Sentence two." -> split after "[uuid1]"
        parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\[])", masked)

        merged: List[str] = []
        for p in parts:
            restored = _unmask_dots(p).strip()
            if not restored:
                continue
            # If a split starts with a citation bracket (e.g. "[uuid1] Sentence two."),
            # attach that leading citation to the previous sentence.
            if merged:
                lead_match = re.match(r"^((?:\[[^\[\]]+\]\s*)+)(.*)$", restored)
                if lead_match:
                    lead_brackets = lead_match.group(1).strip()
                    remainder = lead_match.group(2).strip()
                    _, found_cits = _extract_inline_citations(lead_brackets)
                    if found_cits:
                        merged[-1] = f"{merged[-1]} {lead_brackets}".strip()
                        if remainder:
                            merged.append(remainder)
                        continue
            merged.append(restored)

        sentences.extend(merged)
    return sentences


def _is_critical_claim(claim_text: str) -> bool:
    return bool(_CRITICAL_RE.search(claim_text))


class RuleBasedClaimExtractor:
    """
    Deterministic atomic claim extractor for 3GPP technical answers.
    Same input always produces the exact same ordered claims and IDs.
    """

    method_name = "deterministic"

    def extract(self, answer: str) -> ClaimExtractionResult:
        if not answer or not answer.strip():
            return ClaimExtractionResult(
                original_answer=answer or "",
                cleaned_answer="",
                claims=[],
                method=self.method_name,
                warnings=["Empty answer provided; no claims extracted."],
            )

        cleaned = _DISCLAIMER_RE.sub("", answer).strip()
        warnings: List[str] = []
        sentences = _split_sentences(cleaned)

        claims: List[ExtractedClaim] = []
        seen_normalized: set[str] = set()

        for sentence in sentences:
            # Check whether citations appear inline per clause vs. at the end of the sentence
            _, sentence_citations = _extract_inline_citations(sentence)

            # Split while keeping raw citation brackets attached to the clause they follow
            raw_clauses = _split_compound_clause_preserving_citations(sentence)

            for raw_clause in raw_clauses:
                clause_clean, clause_citations = _extract_inline_citations(raw_clause)
                clause_clean = clause_clean.strip(" ;,-")

                # Skip empty, lead-in, or degenerate non-factual fragments.
                # Only require a known verb for split sub-clauses; keep standalone sentences
                # (>= 4 words) so rare domain verbs are never silently dropped.
                if len(clause_clean.split()) < 3 or _is_heading_or_leadin(clause_clean):
                    continue
                is_split_subclause = len(raw_clauses) > 1
                if (is_split_subclause or len(clause_clean.split()) < 4) and not _has_finite_verb(clause_clean):
                    warnings.append(f"Skipped non-clausal fragment: '{clause_clean}'")
                    continue

                # If a clause has no direct inline citation, inherit sentence-level citations
                attached_citations = clause_citations if clause_citations else list(sentence_citations)
                final_text = _ensure_period(clause_clean)
                norm_key = re.sub(r"\s+", " ", final_text.lower())

                if norm_key in seen_normalized:
                    continue
                seen_normalized.add(norm_key)

                claim_id = f"C{len(claims) + 1}"
                claims.append(
                    ExtractedClaim(
                        claim_id=claim_id,
                        text=final_text,
                        source_sentence=sentence,
                        inline_citations=attached_citations,
                        is_critical=_is_critical_claim(final_text),
                        extraction_method=self.method_name,
                    )
                )

        if not claims:
            warnings.append("No verifiable factual claims could be extracted.")

        return ClaimExtractionResult(
            original_answer=answer,
            cleaned_answer=cleaned,
            claims=claims,
            method=self.method_name,
            warnings=warnings,
        )


def _split_compound_clause_preserving_citations(sentence: str) -> List[str]:
    """
    Runs compound-clause splitting while preserving clause-specific inline citations.
    Example:
      'T300 is 100 ms [c1] and T319 is 200 ms [c2].'
      -> ['T300 is 100 ms [c1]', 'T319 is 200 ms [c2]']
    Whereas sentence-final citation stays detectable at sentence level:
      'T300 is 100 ms and T319 is 200 ms [c1].'
      -> both claims inherit ['c1'].
    """
    # Only keep clause-level splitting aware of citations when there are 2+ citation tokens in the sentence
    _, all_cits = _extract_inline_citations(sentence)
    if len(all_cits) <= 1:
        clean_only, _ = _extract_inline_citations(sentence)
        return _split_compound_clause(clean_only)

    # Multiple citations exist: split directly on raw text while keeping inline [id] tokens intact
    raw_clauses = _split_compound_clause(sentence)
    if len(raw_clauses) == 1:
        return raw_clauses

    # Re-attach any dangling trailing citation that stayed attached to the previous clause check
    return raw_clauses


def extract_claims(answer: str) -> ClaimExtractionResult:
    """Convenience entry point for deterministic atomic claim extraction."""
    return RuleBasedClaimExtractor().extract(answer)
