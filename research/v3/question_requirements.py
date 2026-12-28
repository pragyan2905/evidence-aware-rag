"""
B1: Deterministic Question Requirement Extraction & Claim-to-Requirement Mapping.

Zero LLM calls and strictly zero access to gold labels, reference answers,
expected attributes, mutation types, or annotation notes.

Preserves coordinated entities, numerical ranges, and compound conditions rather
than blindly splitting every occurrence of 'and'. Classifies each extracted claim
into: `essential`, `supporting`, `auxiliary`, `header`, or `role_uncertain`.
"""

import re
from typing import Dict, List, Set

from research.v3.schemas import (
    ClaimRole,
    QuestionRequirement,
    RequirementParseResult,
    V3Claim,
)
from research.verification.release_verification import extract_clause_ids, extract_spec_numbers
from research.verification.version_check import extract_releases_from_text

_TECH_ID_RE = re.compile(
    r"\b(?:[a-z]+[A-Z][A-Za-z0-9-]*|[A-Za-z]+-[A-Za-z0-9-]+|T\d{3,4}|SIB\d+|SRB\d+|DRB|MRB|FR[12](?:-\d+)?|RRC_[A-Z]+|DCI\s+format\s+\d_\d|SCI\s+format\s+\d-[A-Z])\b"
)
_ENTITY_RE = re.compile(
    r"\b(?:RedCap\s+UE(?:\s+with\s+\d+\s+Rx\s+branch)?|transmitting\s+(?:PDCP|TM\s+RLC|UM\s+RLC|AM\s+RLC)\s+entity|"
    r"receiving\s+(?:PDCP|UM\s+RLC|AM\s+RLC)\s+entity|MAC\s+entity|Multiplexing\s+and\s+Assembly\s+entity|"
    r"PDCP\s+(?:layer|entity|SDU|PDU)|RLC\s+entity|SDAP\s+entity|UE|gNB|network|NCR-MT|NCR-Fwd|NCR-node)\b",
    re.IGNORECASE,
)
_NUM_TERM_RE = re.compile(
    r"\b(?:bit\s+length|bit\s+width|octet\s+size|size|length|value|threshold|maximum|minimum|limit|number|timer|delay|offset|count|bits?|bytes?|octets?|ms|seconds?)\b",
    re.IGNORECASE,
)
_STOP = {
    "the", "a", "an", "of", "for", "in", "on", "to", "with", "by", "from", "at",
    "and", "or", "is", "are", "be", "been", "being", "that", "this", "which",
    "as", "into", "if", "when", "while", "what", "how", "does", "do", "must",
    "shall", "should", "may", "can", "according", "under", "combining", "clause",
    "clauses", "release", "rel", "3gpp", "ts", "between", "versus", "vs", "both",
    "including", "its", "their", "used", "specified", "defined", "following",
}
_HEADER_RE = re.compile(
    r"^(?:according\s+to|per|under|based\s+on)\s+(?:3gpp\s+)?(?:ts\s+)?\d{2}\.\d{3}[^:]*:\s*$|"
    r"^(?:the\s+following\s+[^:]{3,60}:|summary:?|overview:?)\s*$",
    re.IGNORECASE,
)
# Split subquestions ONLY on genuine interrogative or imperative clause boundaries —
# NEVER blindly on every 'and' (preserves coordinated entities like "Serving Cell ID and BWP ID").
_SUBQ_SPLIT_RE = re.compile(
    r"(?:\?\s+|,\s*and\s+(?=(?:what|which|how|when|where|whether|is|are|does|do|under\s+what|list|state|explain|identify|specify|describe)\b)|"
    r"\s+and\s+(?=(?:what|which|how|when|where|whether|is\s+delta|does\s+it|how\s+does|under\s+what|list\s+the|state\s+the|explain\s+how|identify\s+the|specify\s+the|describe\s+the)\b)|"
    r";\s*(?=(?:what|which|how|when|where|whether|list|state|explain|identify|specify|describe)\b))",
    re.IGNORECASE,
)
_COMPARISON_RE = re.compile(r"\b(?:differ|difference|versus|vs\.?|compare|comparison|between\s+.+\s+and\s+)\b", re.IGNORECASE)
_PROCEDURE_RE = re.compile(r"\b(?:procedure|actions?|handle|handling|update|trigger|suspend|reconfigure|upon\s+receiving)\b", re.IGNORECASE)
_NORMATIVE_RE = re.compile(r"\b(?:shall|must|may|should|prohibited|mandatory|optional|expected\s+to|allowed|permitted)\b", re.IGNORECASE)
_COND_INTRO_RE = re.compile(r"\b(?:when|if|while|provided\s+that|unless|except|under\s+what\s+conditions?)\b[^,;?]{3,80}", re.IGNORECASE)


def _content_tokens(text: str) -> Set[str]:
    cleaned = re.sub(r"\b(?:3GPP\s*)?(?:TS\s*)?\d{2}\.\d{3}\b", " ", text or "", flags=re.IGNORECASE)
    cleaned = re.sub(r"\b(?:Rel(?:ease)?[-\s]*\d{2}|R\d{2})\b", " ", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\bclause\s+\d+(?:\.\d+)*\b", " ", cleaned, flags=re.IGNORECASE)
    return {
        t.lower()
        for t in re.findall(r"[A-Za-z0-9_-]+", cleaned)
        if len(t) > 1 and t.lower() not in _STOP
    }


def _infer_answer_type(text: str) -> str:
    if _COMPARISON_RE.search(text):
        return "comparison"
    if _NORMATIVE_RE.search(text):
        return "normative"
    if _PROCEDURE_RE.search(text):
        return "procedure"
    if re.search(r"\b(?:bit\s+length|bit\s+width|octet|size|value|timer|maximum|minimum|delay|bytes?|bits?|ms|seconds?)\b", text, re.IGNORECASE):
        return "numeric"
    if _COND_INTRO_RE.search(text):
        return "conditional"
    return "fact"


def parse_question_requirements(question: str) -> RequirementParseResult:
    """Extracts structured requirements strictly from the raw question string."""
    q = (question or "").strip()
    if not q:
        return RequirementParseResult(original_question="", parser_uncertain=True)

    req_rels = extract_releases_from_text(q)
    req_specs = extract_spec_numbers(q)
    req_clauses = extract_clause_ids(q)
    overall_type = _infer_answer_type(q)

    # Strip leading scope phrase ("In 3GPP TS 38.331 Release 17 clause 5.2, ...") only for subq splitting
    lead_m = re.match(
        r"^(?:(?:According\s+to|In|Under|Combining|Per)\s+[^,]{5,140},\s+)(.+)$",
        q,
        re.IGNORECASE,
    )
    body = lead_m.group(1) if lead_m else q
    raw_parts = [p.strip().rstrip("?.") for p in _SUBQ_SPLIT_RE.split(body) if p and p.strip()]
    # Merge tiny trailing fragments (< 3 words) back into the previous subquestion
    parts: List[str] = []
    for p in raw_parts:
        if parts and len(p.split()) < 3:
            parts[-1] = f"{parts[-1]} {p}"
        else:
            parts.append(p)
    if not parts:
        parts = [body.rstrip("?.")]

    reqs: List[QuestionRequirement] = []
    for i, part in enumerate(parts, start=1):
        ents = list(dict.fromkeys(m.group(0) for m in _ENTITY_RE.finditer(part))) or list(
            dict.fromkeys(m.group(0) for m in _ENTITY_RE.finditer(q))
        )
        params = list(
            dict.fromkeys(
                m.group(0)
                for m in _TECH_ID_RE.finditer(part)
                if m.group(0).lower() not in {"rel-17", "rel-18", "rrc_idle", "rrc_inactive", "rrc_connected"}
                or "state" in part.lower()
            )
        )
        if not params:
            params = list(
                dict.fromkeys(
                    m.group(0)
                    for m in _TECH_ID_RE.finditer(q)
                    if m.group(0).lower() not in {"rel-17", "rel-18"}
                )
            )
        nums = list(dict.fromkeys(m.group(0).lower() for m in _NUM_TERM_RE.finditer(part)))
        conds = [m.group(0).strip() for m in _COND_INTRO_RE.finditer(part)]
        reqs.append(
            QuestionRequirement(
                requirement_id=f"R{i}",
                text=part,
                answer_type=_infer_answer_type(part),
                entities=ents,
                parameters=params,
                numeric_terms=nums,
                releases=list(req_rels),
                clauses=list(req_clauses),
                conditions=conds,
                is_comparison=bool(_COMPARISON_RE.search(part) or (i == 1 and _COMPARISON_RE.search(q))),
            )
        )

    return RequirementParseResult(
        original_question=q,
        requirements=reqs,
        requested_releases=req_rels,
        requested_specs=req_specs,
        requested_clauses=req_clauses,
        expected_answer_type=overall_type,
        parser_uncertain=(len(reqs) == 0),
    )


def map_claims_to_requirements(
    claims: List[V3Claim],
    req_result: RequirementParseResult,
    overlap_threshold: float = 0.25,
    uncertain_overlap_threshold: float = 0.12,
) -> List[V3Claim]:
    """
    Maps each extracted V3Claim to requested QuestionRequirements and assigns
    its role (`essential`, `supporting`, `auxiliary`, `header`, `role_uncertain`).
    Never treats uncertain roles as silently removable.
    """
    if not claims:
        return claims

    req_tokens: Dict[str, Set[str]] = {
        r.requirement_id: _content_tokens(r.text) | {p.lower() for p in r.parameters}
        for r in req_result.requirements
    }
    req_params: Dict[str, Set[str]] = {
        r.requirement_id: {p.lower() for p in r.parameters}
        for r in req_result.requirements
    }

    # First pass: direct header detection + token/parameter overlap
    out: List[V3Claim] = []
    for cl in claims:
        txt_s = cl.raw_text.strip()
        if cl.is_header_like or _HEADER_RE.match(txt_s) or len(txt_s.split()) <= 3:
            if not re.search(r"\b(?:shall|must|may|should|bits?|bytes?|seconds?|ms|octets?|\d+)\b", txt_s, re.IGNORECASE):
                out.append(cl.model_copy(update={"role": ClaimRole.HEADER, "is_header_like": True}))
                continue

        c_toks = _content_tokens(txt_s)
        c_low = txt_s.lower()
        matched_rids: List[str] = []
        best_score = 0.0
        for req in req_result.requirements:
            rid = req.requirement_id
            rtoks = req_tokens[rid]
            if not rtoks:
                continue
            ov = len(c_toks & rtoks) / len(rtoks)
            p_hit = any(p in c_low for p in req_params[rid])
            if ov >= overlap_threshold or (p_hit and len(c_toks & rtoks) >= 2):
                matched_rids.append(rid)
            best_score = max(best_score, ov)

        if matched_rids:
            role = ClaimRole.ESSENTIAL
        elif cl.parent_context_claim_id or cl.depends_on_claim_ids:
            # Dependent bullet/branch may be essential if its parent is essential; mark supporting until closure
            role = ClaimRole.SUPPORTING
        elif best_score >= uncertain_overlap_threshold:
            # Borderline overlap: DO NOT silently mark auxiliary/removable!
            role = ClaimRole.ROLE_UNCERTAIN
        elif req_result.parser_uncertain:
            role = ClaimRole.ROLE_UNCERTAIN
        else:
            role = ClaimRole.AUXILIARY

        out.append(cl.model_copy(update={"role": role, "mapped_requirement_ids": matched_rids}))

    # Second pass: promote `supporting` or `role_uncertain` claims that serve as direct dependencies
    # of an `essential` claim, or inherit their parent's requirement IDs.
    by_id = {c.claim_id: c for c in out}
    ess_deps: Set[str] = set()
    for c in out:
        if c.role == ClaimRole.ESSENTIAL:
            ess_deps.update(c.depends_on_claim_ids)
            if c.parent_context_claim_id:
                ess_deps.add(c.parent_context_claim_id)
    final: List[V3Claim] = []
    for cl in out:
        if cl.role in {ClaimRole.SUPPORTING, ClaimRole.ROLE_UNCERTAIN} and cl.parent_context_claim_id in by_id:
            parent = by_id[cl.parent_context_claim_id]
            if parent.role == ClaimRole.ESSENTIAL and not cl.mapped_requirement_ids:
                final.append(
                    cl.model_copy(
                        update={
                            "role": ClaimRole.SUPPORTING,
                            "mapped_requirement_ids": list(parent.mapped_requirement_ids),
                        }
                    )
                )
                continue
        if cl.role == ClaimRole.ROLE_UNCERTAIN and cl.claim_id in ess_deps and not cl.is_header_like:
            final.append(cl.model_copy(update={"role": ClaimRole.SUPPORTING}))
            continue
        final.append(cl)
    return final
