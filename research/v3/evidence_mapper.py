"""
B6 / Section 2C: Conservative Evidence Mapping & Citation Separation.

Prioritises valid cited evidence chunks. When citations are missing, incomplete,
or misaligned, searches compatible evidence ALREADY PRESENT in `selected_evidence`
using release, spec, clause, entity, action, and parameter alignment.

Guarantees:
  - Never invents citations (original vs repaired IDs kept strictly separate).
  - Never reads gold evidence during normal inference.
  - Preserves multi-chunk conjunctive evidence when requirements span chunks.
  - Decouples `citation_failure` (attribution) from factual/evidential support.
"""

import re
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

from research.v3.schemas import V3Claim, V3EvidenceMapping
from research.verification.release_verification import (
    extract_clause_ids,
    extract_spec_numbers,
    normalize_release_label,
)
from research.verification.version_check import extract_releases_from_text

_STOP = {
    "the", "a", "an", "of", "for", "in", "on", "to", "with", "by", "from", "at",
    "and", "or", "is", "are", "be", "been", "being", "that", "this", "which",
    "as", "into", "if", "when", "while", "upon", "unless", "except", "shall",
    "should", "may", "can", "must", "not", "for", "ts", "rel", "release", "clause",
}
_TECH_ID_RE = re.compile(r"\b(?:[a-z]+[A-Z][A-Za-z0-9-]*|[A-Za-z]+-[A-Za-z0-9-]+|T\d{3,4}|SIB\d+|SRB\d+|FR[12](?:-\d+)?)\b")


def _toks(text: str) -> Set[str]:
    return {t.lower() for t in re.findall(r"[A-Za-z0-9_-]+", text or "") if len(t) > 1 and t.lower() not in _STOP}


def _best_aligned_span(claim_text: str, chunk_text: str, max_chars: int = 900) -> str:
    """Selects the highest-overlap sentence/bullet window (with ±1 neighbour) inside a chunk."""
    lines = [ln.strip() for ln in (chunk_text or "").splitlines() if ln.strip()]
    if not lines:
        return (chunk_text or "").strip()
    if len(chunk_text) <= max_chars:
        return chunk_text.strip()

    # Split long single-line paragraphs into sentences
    units: List[str] = []
    for ln in lines:
        if len(ln) > 450:
            units.extend(s.strip() for s in re.split(r"(?<=[.;:])\s+", ln) if s.strip())
        else:
            units.append(ln)
    if not units:
        return chunk_text[:max_chars].strip()

    c_toks = _toks(claim_text)
    c_ids = {m.group(0).lower() for m in _TECH_ID_RE.finditer(claim_text)}
    scored: List[Tuple[float, int]] = []
    for i, u in enumerate(units):
        ut = _toks(u)
        ov = len(c_toks & ut) / max(1, len(c_toks))
        id_hit = sum(1 for tid in c_ids if tid in u.lower())
        scored.append((ov + 0.25 * id_hit, i))
    scored.sort(key=lambda x: x[0], reverse=True)
    best_i = scored[0][1]
    lo = max(0, best_i - 1)
    hi = min(len(units), best_i + 2)
    span = "\n".join(units[lo:hi])
    return span[:max_chars] if len(span) > max_chars else span


def _chunk_compatibility_score(claim_text: str, claim_rels: List[str], claim_specs: List[str], claim_clauses: List[str], chunk: Any) -> float:
    meta = getattr(chunk, "metadata", None)
    if meta is None:
        return 0.0
    st = getattr(meta, "source_type", "corpus")
    if (st.value if hasattr(st, "value") else str(st)).lower() != "corpus":
        return -1.0

    score = 0.0
    c_rel = normalize_release_label(getattr(meta, "release_version", None))
    c_spec = (getattr(meta, "ts_number", None) or "").strip()
    c_cl = (getattr(meta, "clause_id", None) or "").strip()

    if claim_rels:
        if c_rel in claim_rels:
            score += 2.0
        elif c_rel is not None:
            score -= 2.5  # strictly wrong release
    if claim_specs:
        if c_spec in claim_specs:
            score += 1.5
        elif c_spec:
            score -= 1.0
    if claim_clauses:
        if c_cl in claim_clauses:
            score += 1.5

    ct = _toks(claim_text)
    et = _toks(getattr(chunk, "text", ""))
    if ct:
        score += 3.0 * (len(ct & et) / len(ct))
    c_ids = {m.group(0).lower() for m in _TECH_ID_RE.finditer(claim_text)}
    e_low = (getattr(chunk, "text", "") or "").lower()
    score += 0.5 * sum(1 for tid in c_ids if tid in e_low)
    return score


def _release_compatible(chunk: Any, claim_rels: Sequence[str]) -> bool:
    """Returns False strictly when a single- or multi-release claim explicitly excludes chunk's release."""
    if not claim_rels:
        return True
    meta = getattr(chunk, "metadata", None)
    c_rel = normalize_release_label(getattr(meta, "release_version", None)) if meta else None
    return (c_rel is None) or (c_rel in claim_rels)


def map_claim_evidence_v3(
    claims: Sequence[V3Claim],
    evidence_chunks: Sequence[Any],
    use_citation_recovery: bool = True,
    question_context: Optional[str] = None,
    recovery_min_score: float = 1.8,
) -> List[V3EvidenceMapping]:
    """
    Maps each V3Claim to retrieved chunks in `selected_evidence`.
    Keeps `original_citation_valid` / `citation_failure` strictly separate from
    repaired evidence access (`repaired_evidence_ids`).
    """
    chunk_by_id: Dict[str, Any] = {}
    for ch in evidence_chunks:
        meta = getattr(ch, "metadata", None)
        if meta and getattr(meta, "chunk_id", None):
            chunk_by_id[str(meta.chunk_id).lower()] = ch

    q_rels = extract_releases_from_text(question_context or "")
    q_specs = extract_spec_numbers(question_context or "")
    q_clauses = extract_clause_ids(question_context or "")

    mappings: List[V3EvidenceMapping] = []
    for cl in claims:
        orig_ids = list(dict.fromkeys(cl.inline_citations))
        valid_orig = [chunk_by_id[cid].metadata.chunk_id for cid in orig_ids if cid.lower() in chunk_by_id]
        orig_valid = bool(orig_ids) and len(valid_orig) == len(orig_ids)

        claim_rels = extract_releases_from_text(cl.raw_text) or ([cl.inherited_release] if cl.inherited_release else []) or q_rels
        claim_specs = extract_spec_numbers(cl.raw_text) or q_specs
        claim_clauses = extract_clause_ids(cl.raw_text) or q_clauses

        # Inherited citations are accepted only if release-compatible (prevents cross-release bleed)
        inh_valid = [
            chunk_by_id[cid].metadata.chunk_id
            for cid in cl.inherited_citations
            if cid.lower() in chunk_by_id and _release_compatible(chunk_by_id[cid.lower()], claim_rels)
        ]
        mapped_ids = list(dict.fromkeys(valid_orig + inh_valid))
        repaired_ids: List[str] = [x for x in inh_valid if x not in valid_orig]

        # Conservative recovery when citations are missing, invalid, or clearly insufficient
        cit_note = "valid_inline_citation" if orig_valid else ("missing_inline_citation" if not orig_ids else "invalid_citation_id")
        if use_citation_recovery and (not mapped_ids or (len(mapped_ids) == 1 and len(claim_rels) > 1)):
            ranked = sorted(
                [
                    (
                        _chunk_compatibility_score(cl.raw_text, claim_rels, claim_specs, claim_clauses, ch),
                        ch.metadata.chunk_id,
                    )
                    for ch in evidence_chunks
                    if getattr(ch, "metadata", None) and _release_compatible(ch, claim_rels)
                ],
                key=lambda x: x[0],
                reverse=True,
            )
            for sc, cid in ranked:
                if sc >= recovery_min_score and cid not in mapped_ids:
                    mapped_ids.append(cid)
                    repaired_ids.append(cid)
                    cit_note = f"{cit_note};recovered_from_selected_evidence"
                    if len(mapped_ids) >= 2:
                        break
        elif use_citation_recovery and mapped_ids:
            # Check if a cited chunk lacks key technical identifiers that exist in another release-compatible chunk
            joined_low = " ".join((chunk_by_id[mid.lower()].text or "") for mid in mapped_ids if mid.lower() in chunk_by_id).lower()
            c_ids = [m.group(0).lower() for m in _TECH_ID_RE.finditer(cl.raw_text) if m.group(0).lower() not in {"rel-17", "rel-18"}]
            missing_ids = [tid for tid in c_ids if tid not in joined_low]
            if missing_ids:
                for ch in evidence_chunks:
                    cid = ch.metadata.chunk_id
                    if cid in mapped_ids or not _release_compatible(ch, claim_rels):
                        continue
                    sc = _chunk_compatibility_score(cl.raw_text, claim_rels, claim_specs, claim_clauses, ch)
                    ch_low = (ch.text or "").lower()
                    if sc >= max(1.5, recovery_min_score - 0.3) and any(tid in ch_low for tid in missing_ids):
                        mapped_ids.append(cid)
                        repaired_ids.append(cid)
                        cit_note = f"{cit_note};added_conjunctive_chunk_for_missing_ids"
                        break

        aligned_spans: Dict[str, str] = {}
        for mid in mapped_ids:
            ch = chunk_by_id.get(mid.lower())
            if ch is not None:
                aligned_spans[mid] = _best_aligned_span(cl.raw_text, ch.text)

        mappings.append(
            V3EvidenceMapping(
                claim_id=cl.claim_id,
                original_citation_ids=orig_ids,
                original_citation_valid=orig_valid,
                mapped_evidence_ids=mapped_ids,
                repaired_evidence_ids=repaired_ids,
                aligned_spans=aligned_spans,
                citation_failure=(not orig_valid),
                citation_note=cit_note,
                multi_chunk_conjunctive=(len(mapped_ids) > 1),
            )
        )
    return mappings
