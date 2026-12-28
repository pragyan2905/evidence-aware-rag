"""
B2: Context-Preserving Claim Extraction (`extraction_version="v3.0"`).

Preserves raw verbatim text, sentence offsets, inline citations, inherited
context metadata (stored SEPARATELY from verbatim text — never silently rewritten),
parent/branch dependency links, and quote/semicolon-scoped citation propagation.

Does NOT modify frozen `research/verification/claim_extraction.py`.
"""

import hashlib
import re
from typing import List, Optional, Tuple

from research.v3.schemas import EXTRACTION_VERSION, V3Claim, V3ExtractionResult
from research.verification.version_check import extract_releases_from_text

_CIT_BRACKET_RE = re.compile(
    r"\[([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}(?:\s*,\s*[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})*)\]",
    re.IGNORECASE,
)
_UUID_RE = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", re.IGNORECASE)
_MODALITY_RE = re.compile(r"\b(shall\s+not|should\s+not|cannot|may\s+not|must\s+not|shall|should|must|may|can|is\s+not\s+expected\s+to|is\s+expected\s+to)\b", re.IGNORECASE)
_NEG_RE = re.compile(r"\b(?:not|never|no|none|without|prohibited|neither|nor|cannot|shall\s+not|should\s+not)\b", re.IGNORECASE)
_NUM_RE = re.compile(r"\b\d+(?:\.\d+)?\s*(?:bits?|bytes?|octets?|ms|milliseconds?|seconds?|s|dBm|kHz|MHz|slots?|frames?|symbols?)?\b", re.IGNORECASE)
_EXCEPT_RE = re.compile(r"\b(?:unless|except|otherwise|if\s+not\s+configured)\b[^.;]{0,120}", re.IGNORECASE)
_COND_RE = re.compile(r"\b(?:if|when|while|upon|provided\s+that|for\s+each|in\s+case)\b[^,.;:]{2,110}", re.IGNORECASE)
_SUBJ_RE = re.compile(
    r"^(?:(?:according\s+to|in|under|per)\s+[^,]{3,110},\s+)?(?:the\s+)?((?:RedCap\s+UE|transmitting\s+(?:PDCP|TM\s+RLC|UM\s+RLC|AM\s+RLC)\s+entity|receiving\s+(?:PDCP|UM\s+RLC|AM\s+RLC)\s+entity|MAC\s+entity|UE|gNB|network|NCR-MT|NCR-Fwd|NCR-node))\b",
    re.IGNORECASE,
)
_BULLET_LINE_RE = re.compile(r"^(\s*)(?:[-*•]|\d+[.)]|\d+>)\s+(.*)$")
_SENT_SPLIT_RE = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9\"'`])")
_BRANCH_CONT_RE = re.compile(r"^\s*(?:otherwise|else\b|however|conversely|in\s+contrast|alternatively)\b", re.IGNORECASE)
_DANGLING_REF_RE = re.compile(r"^\s*(?:it|they|this\s+(?:field|timer|value|parameter|rule|procedure)|these\s+|additionally|furthermore|moreover)\b", re.IGNORECASE)
_HEADER_LINE_RE = re.compile(r":\s*$")


def v3_claim_hash(raw_text: str) -> str:
    return hashlib.sha256(raw_text.strip().encode("utf-8")).hexdigest()[:16]


def _extract_cits(text: str) -> Tuple[List[str], str]:
    cits: List[str] = []
    for m in _CIT_BRACKET_RE.finditer(text):
        for uid in _UUID_RE.findall(m.group(1)):
            u_low = uid.lower()
            if u_low not in cits:
                cits.append(u_low)
    cleaned = _CIT_BRACKET_RE.sub("", text)
    cleaned = re.sub(r"\s+([.,;:])", r"\1", cleaned)
    cleaned = re.sub(r"\s{2,}", " ", cleaned).strip()
    return cits, cleaned


def _split_block_sentences_with_offsets(block: str, base_offset: int) -> List[Tuple[str, int, int]]:
    """Splits a paragraph into sentences while avoiding breaks inside decimal clauses or quotes."""
    parts: List[Tuple[str, int, int]] = []
    start = 0
    in_quote = False
    for i, ch in enumerate(block):
        if ch == '"':
            in_quote = not in_quote
        if ch in ".!?" and not in_quote:
            # Do not split on decimal numbers (e.g. 5.1.4), abbreviations (e.g. e.g.), or mid-quote
            nxt = block[i + 1 : i + 3]
            prv = block[max(0, i - 3) : i]
            if re.match(r"^\s+[A-Z0-9\"'`]", nxt) and not re.search(r"\b(?:e\.g|i\.e|vs|cl|no|fig)$", prv, re.IGNORECASE):
                seg = block[start : i + 1].strip()
                if seg:
                    pos = block.find(seg, start)
                    parts.append((seg, base_offset + pos, base_offset + pos + len(seg)))
                start = i + 1
    tail = block[start:].strip()
    if tail:
        pos = block.find(tail, start)
        parts.append((tail, base_offset + pos, base_offset + pos + len(tail)))
    return parts


def extract_claims_v3(answer: str) -> V3ExtractionResult:
    """
    Extracts atomic claims preserving raw text, char offsets, quote/list citation
    propagation, inherited release/subject/condition context (stored separately),
    and parent/branch dependency links.
    """
    raw = answer or ""
    stripped = raw.strip()
    if not stripped:
        return V3ExtractionResult(
            original_answer=raw,
            cleaned_answer="",
            claims=[],
            empty_extraction=True,
            warnings=["empty_answer"],
        )

    lines = raw.splitlines(keepends=True)
    claims: List[V3Claim] = []
    warnings: List[str] = []

    current_release: Optional[str] = None
    current_subject: Optional[str] = None
    current_parent_cond: Optional[str] = None
    current_parent_id: Optional[str] = None
    current_branch_group: Optional[str] = None
    prev_claim_id: Optional[str] = None
    prev_indent: int = -1

    # Track paragraph-level shared citations when splitting inside quotes
    offset = 0
    claim_idx = 0
    branch_seq = 0

    for line in lines:
        line_str = line.rstrip("\r\n")
        line_strip = line_str.strip()
        if not line_strip:
            # Blank line resets bullet parent context but keeps document-level release
            current_parent_cond = None
            current_parent_id = None
            prev_indent = -1
            offset += len(line)
            continue

        # Detect bullet vs prose line
        bm = _BULLET_LINE_RE.match(line_str)
        indent = len(bm.group(1)) if bm else 0
        content = bm.group(2).strip() if bm else line_strip
        content_off = offset + (line_str.find(content) if content in line_str else 0)

        # Strip simple bold markdown wrappers only for header/subject inspection (NOT mutating raw_text)
        plain_preview = re.sub(r"\*\*", "", content).strip()
        rels_here = extract_releases_from_text(plain_preview)
        if len(rels_here) == 1:
            current_release = rels_here[0]
        elif len(rels_here) > 1:
            current_release = None  # multi-release prose: never silently assign one release

        subj_m = _SUBJ_RE.match(plain_preview)
        if subj_m:
            current_subject = subj_m.group(1)

        # Header line introducing a bullet list (e.g., "1. The receiving PDCP entity shall:")
        if _HEADER_LINE_RE.search(plain_preview):
            hdr_cits, hdr_clean = _extract_cits(content)
            claim_idx += 1
            cid = f"C{claim_idx}"
            branch_seq += 1
            current_branch_group = f"BG{branch_seq}"
            current_parent_id = cid
            cm = _COND_RE.search(plain_preview)
            current_parent_cond = cm.group(0).strip() if cm else None
            claims.append(
                V3Claim(
                    claim_id=cid,
                    raw_text=hdr_clean,
                    claim_hash=v3_claim_hash(hdr_clean),
                    source_sentence=content,
                    span_start=content_off,
                    span_end=content_off + len(content),
                    inline_citations=hdr_cits,
                    inherited_release=current_release if not rels_here else None,
                    inherited_subject=current_subject,
                    inherited_condition=current_parent_cond,
                    has_negation=bool(_NEG_RE.search(hdr_clean)),
                    has_modality=(_MODALITY_RE.search(hdr_clean).group(1).lower() if _MODALITY_RE.search(hdr_clean) else None),
                    branch_group_id=current_branch_group,
                    is_header_like=True,
                )
            )
            prev_claim_id = cid
            prev_indent = indent
            offset += len(line)
            continue

        # Split non-bullet prose into sentences while keeping trailing quote citations attached
        line_cits_all, _ = _extract_cits(content)
        if bm:
            sents = [(content, content_off, content_off + len(content))]
        else:
            sents = _split_block_sentences_with_offsets(content, content_off)

        # Check if sentence group shares a single closing citation inside quotes
        shared_quote_cits: List[str] = []
        if len(sents) > 1 and ('"' in content) and line_cits_all:
            # Propagate citations ONLY to claims residing inside the same quoted span
            first_cits, _ = _extract_cits(sents[0][0])
            last_cits, _ = _extract_cits(sents[-1][0])
            if not first_cits and last_cits:
                shared_quote_cits = list(last_cits)

        for si, (seg, s_start, s_end) in enumerate(sents):
            own_cits, clean_seg = _extract_cits(seg)
            if not clean_seg:
                continue
            inh_cits: List[str] = []
            if not own_cits and shared_quote_cits and ('"' in seg or (si > 0 and '"' in sents[si - 1][0])):
                inh_cits = list(shared_quote_cits)

            claim_idx += 1
            cid = f"C{claim_idx}"
            seg_plain = re.sub(r"\*\*", "", clean_seg)
            seg_rels = extract_releases_from_text(seg_plain)
            is_branch_cont = bool(_BRANCH_CONT_RE.match(seg_plain))
            is_dangling = bool(_DANGLING_REF_RE.match(seg_plain))

            deps: List[str] = []
            parent_cid: Optional[str] = None
            bg = current_branch_group

            if bm and current_parent_id and indent >= prev_indent:
                parent_cid = current_parent_id
                deps.append(current_parent_id)
            elif is_branch_cont or is_dangling:
                if prev_claim_id:
                    deps.append(prev_claim_id)
                    parent_cid = current_parent_id or prev_claim_id
                if bg is None and prev_claim_id:
                    branch_seq += 1
                    bg = f"BG{branch_seq}"
                    current_branch_group = bg

            excs = [m.group(0).strip() for m in _EXCEPT_RE.finditer(seg_plain)]
            mod_m = _MODALITY_RE.search(seg_plain)
            nums = [m.group(0).strip() for m in _NUM_RE.finditer(seg_plain)]

            # Keep inherited metadata strictly SEPARATE from raw_text
            inh_rel = current_release if (not seg_rels and current_release) else None
            inh_subj = current_subject if (is_dangling or (bm and not _SUBJ_RE.match(seg_plain))) else None
            inh_cond = current_parent_cond if (bm and current_parent_cond) else None

            claims.append(
                V3Claim(
                    claim_id=cid,
                    raw_text=clean_seg,
                    claim_hash=v3_claim_hash(clean_seg),
                    source_sentence=seg,
                    span_start=s_start,
                    span_end=s_end,
                    inline_citations=own_cits,
                    inherited_citations=inh_cits,
                    inherited_release=inh_rel,
                    inherited_subject=inh_subj,
                    inherited_condition=inh_cond,
                    inherited_exceptions=excs,
                    has_negation=bool(_NEG_RE.search(clean_seg)),
                    has_modality=(mod_m.group(1).lower() if mod_m else None),
                    numeric_tokens=nums,
                    parent_context_claim_id=parent_cid,
                    branch_group_id=bg,
                    depends_on_claim_ids=list(dict.fromkeys(deps)),
                )
            )
            prev_claim_id = cid
            if bm:
                prev_indent = indent

        offset += len(line)

    _, cleaned_all = _extract_cits(raw)
    if not claims:
        warnings.append("no_claims_extracted")
    return V3ExtractionResult(
        original_answer=raw,
        cleaned_answer=cleaned_all,
        claims=claims,
        extraction_version=EXTRACTION_VERSION,
        empty_extraction=(len(claims) == 0),
        warnings=warnings,
    )
