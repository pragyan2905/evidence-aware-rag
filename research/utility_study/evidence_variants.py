"""
Controlled evidence-variant generator (G0-G3 deployable; G5 optional oracle).

Strict fairness guarantees:
  - Never inspects gold support labels when building G0-G3.
  - Keeps claim text and underlying source evidence fixed.
  - Never inserts missing facts or fabricates unavailable hierarchy.
"""

import re
from typing import Any, List, Optional, Sequence
from research.utility_study.schemas import EvidenceVariantRecord

_STOP = {
    "the", "and", "for", "with", "that", "this", "from", "are", "was", "were",
    "shall", "may", "can", "not", "into", "when", "where", "which", "upon",
    "been", "have", "has", "its", "their", "such", "than", "then", "also",
    "based", "according", "release", "3gpp", "clause", "provided", "evidence",
}
_LEVEL_RE = re.compile(r"^\s*([1-7])>\s*")


def _content_tokens(text: str) -> set[str]:
    return {t for t in re.findall(r"[a-z0-9][a-z0-9_.-]{1,}", (text or "").lower()) if t not in _STOP}


def _split_evidence_units(text: str) -> List[str]:
    """Splits a 3GPP evidence chunk into ordered lines/sentences while preserving order."""
    raw_lines = [ln.strip() for ln in (text or "").splitlines() if ln.strip()]
    units: List[str] = []
    for ln in raw_lines:
        if len(ln) <= 260 or _LEVEL_RE.match(ln) or ln.startswith(("-", "*", "•")):
            units.append(ln)
        else:
            parts = [p.strip() for p in re.split(r"(?<=[.;:])\s+(?=[A-Z0-9-])", ln) if p.strip()]
            units.extend(parts or [ln])
    return units


def _score_unit(unit: str, claim_toks: set[str]) -> float:
    ut = _content_tokens(unit)
    if not ut or not claim_toks:
        return 0.0
    overlap = len(ut & claim_toks)
    return overlap / max(1.0, (len(claim_toks) ** 0.7))


def build_evidence_variants(
    question_id: str,
    claim_id: str,
    claim_text: str,
    evidence_text: str,
    source_chunk_ids: Sequence[str],
    tokenizer: Optional[Any] = None,
    source_chunks: Optional[Sequence[dict]] = None,
) -> List[EvidenceVariantRecord]:
    """Constructs G0 (original), G1 (best local unit), G2 (local +/-1), G3 (local + governing parent lines)."""
    ev = (evidence_text or "").strip()
    cids = list(source_chunk_ids)
    units = _split_evidence_units(ev)
    ctoks = _content_tokens(claim_text)

    def _tok_len(txt: str) -> Optional[int]:
        if tokenizer is None:
            return None
        return len(tokenizer.encode(txt, add_special_tokens=False))

    if not units:
        return [
            EvidenceVariantRecord(
                variant_id=vid, question_id=question_id, claim_id=claim_id,
                evidence_text=ev, source_chunk_ids=cids, char_length=len(ev), token_count=_tok_len(ev),
                sufficiency_status="empty_evidence",
            )
            for vid in ("G0", "G1", "G2", "G3")
        ]

    scores = [_score_unit(u, ctoks) for u in units]
    best_idx = max(range(len(units)), key=lambda i: scores[i])

    # G0: Original retrieved chunk
    g0_text = ev

    # G1: Most relevant local sentence / bullet
    g1_text = units[best_idx]

    # G2: Relevant unit plus adjacent context (+/-1)
    lo = max(0, best_idx - 1)
    hi = min(len(units), best_idx + 2)
    g2_text = "\n".join(units[lo:hi])

    # G3: Relevant unit + governing parent conditions (lower 1>..7> nesting levels + CONTEXT PATH/intro)
    keep_idxs: set[int] = {best_idx}
    if units[0].startswith("CONTEXT PATH:"):
        keep_idxs.add(0)
    m_cur = _LEVEL_RE.match(units[best_idx])
    if m_cur:
        cur_lvl = int(m_cur.group(1))
        for i in range(best_idx - 1, -1, -1):
            m_prev = _LEVEL_RE.match(units[i])
            if m_prev:
                lvl = int(m_prev.group(1))
                if lvl < cur_lvl:
                    keep_idxs.add(i)
                    cur_lvl = lvl
                    if lvl == 1:
                        break
            elif units[i].endswith(":") or "shall:" in units[i].lower():
                keep_idxs.add(i)
                break
    else:
        # Include nearest preceding introductory header line ending with ':' or containing 'shall:'
        for i in range(best_idx - 1, -1, -1):
            if units[i].endswith(":") or "shall:" in units[i].lower() or "if " in units[i].lower()[:12]:
                keep_idxs.add(i)
                break
    g3_text = "\n".join(units[i] for i in sorted(keep_idxs))

    out: List[EvidenceVariantRecord] = []
    for vid, txt, note in [
        ("G0", g0_text, "Original retrieved evidence chunk."),
        ("G1", g1_text, "Single highest lexical-overlap sentence/bullet (gold-free)."),
        ("G2", g2_text, "Best local unit plus +/-1 adjacent unit (gold-free)."),
        ("G3", g3_text, "Best local unit plus governing parent heading/level lines (gold-free)."),
    ]:
        pieces = []
        ids = cids
        if source_chunks:
            positions = [(index, unit) for index, chunk in enumerate(source_chunks)
                         for unit in _split_evidence_units(chunk["text"])]
            if [unit for _, unit in positions] != units:
                raise ValueError("Evidence and source passages do not align")
            if vid == "G0":
                pieces = [dict(chunk) for chunk in source_chunks]
            else:
                indices = {"G1": [best_idx], "G2": range(lo, hi), "G3": sorted(keep_idxs)}[vid]
                selected = {}
                for idx in indices:
                    owner, unit = positions[idx]
                    selected.setdefault(owner, []).append(unit)
                pieces = [dict(source_chunks[owner], text="\n".join(lines)) for owner, lines in selected.items()]
            ids = [chunk.get("chunk_id") or chunk["evidence_id"] for chunk in pieces]
        out.append(EvidenceVariantRecord(
            evidence_chunks=pieces,
            variant_id=vid,
            question_id=question_id,
            claim_id=claim_id,
            evidence_text=txt,
            source_chunk_ids=ids,
            char_length=len(txt),
            token_count=_tok_len(txt),
            sufficiency_status="draft_unverified_needs_check",
            notes=note,
        ))
    return out
