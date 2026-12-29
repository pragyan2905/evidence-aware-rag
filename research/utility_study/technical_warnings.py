"""
Selective Technical Verification (STV) — Lightweight Exploratory Method (Part G).

Central principle:
  - Uses E1 as the answer-retention baseline.
  - Primary mode (`STV_WARNING_ONLY`) NEVER alters E1 text, retained claim IDs,
    or answer decision; it attaches structured, traceable TechnicalWarning records.
  - Exploratory mode (`STV_CONFIRMED_CONFLICT_FILTER`) permits removal ONLY on
    aligned, high-severity confirmed conflicts.
  - Protects against known V3 false vetoes:
      * ASN.1 suffixes (`-r16`, `-r17`, `-r18`) are NOT release attributions.
      * Header numbers (`Layer 2`, `3GPP`, clause IDs) are NOT measurements.
      * `"may assume"` vs `"not expected"` are scoped independently.
"""

from decimal import Decimal
import re
from typing import Any, Dict, List, Optional, Sequence, Tuple

from research.utility_study.schemas import TechnicalWarning, WarningType

# Exact rational/Decimal unit conversion table -> canonical base unit per dimension
_UNIT_BASE: Dict[str, Tuple[str, Decimal]] = {
    "bit": ("data_size", Decimal("1")),
    "bits": ("data_size", Decimal("1")),
    "byte": ("data_size", Decimal("8")),
    "bytes": ("data_size", Decimal("8")),
    "kb": ("data_size", Decimal("8000")),
    "kbyte": ("data_size", Decimal("8000")),
    "kbytes": ("data_size", Decimal("8000")),
    "us": ("time", Decimal("0.001")),
    "µs": ("time", Decimal("0.001")),
    "microsecond": ("time", Decimal("0.001")),
    "microseconds": ("time", Decimal("0.001")),
    "ms": ("time", Decimal("1")),
    "msec": ("time", Decimal("1")),
    "millisecond": ("time", Decimal("1")),
    "milliseconds": ("time", Decimal("1")),
    "s": ("time", Decimal("1000")),
    "sec": ("time", Decimal("1000")),
    "second": ("time", Decimal("1000")),
    "seconds": ("time", Decimal("1000")),
    "hz": ("frequency", Decimal("1")),
    "khz": ("frequency", Decimal("1000")),
    "mhz": ("frequency", Decimal("1000000")),
    "ghz": ("frequency", Decimal("1000000000")),
}

_QTY_RE = re.compile(
    r"(?<![A-Za-z0-9_.-])"
    r"(>=|<=|>|<|≥|≤|at\s+least|at\s+most|no\s+less\s+than|no\s+more\s+than|less\s+than|greater\s+than|exceeds?)?\s*"
    r"(\d+(?:\.\d+)?)\s*"
    r"(bytes?|bits?|kbytes?|kb|ms|msec|milliseconds?|us|µs|microseconds?|seconds?|sec|s|ghz|mhz|khz|hz)\b",
    re.IGNORECASE,
)
_ASN1_SUFFIX_RE = re.compile(r"\b[A-Za-z][A-Za-z0-9_]*-r(?:15|16|17|18|19)\b")
_EXPLICIT_REL_RE = re.compile(r"\b(?:release|rel)[\s-]*(15|16|17|18|19)\b", re.IGNORECASE)
_CLAUSE_REF_RE = re.compile(r"\b(?:clause|cl\.?|ts|tr)\s*\d+(?:\.\d+)*\b", re.IGNORECASE)
_LAYER_ID_RE = re.compile(r"\blayer[\s-]*[123]\b|\bsource\s+layer[\s-]*2\b|\bdestination\s+layer[\s-]*2\b", re.IGNORECASE)

_STRONG_MODAL_RE = re.compile(r"\b(shall|must)\b", re.IGNORECASE)
_STRONG_NEG_MODAL_RE = re.compile(r"\b(shall\s+not|must\s+not|cannot)\b", re.IGNORECASE)
_WEAK_MODAL_RE = re.compile(r"\b(may|can|could|might)\b", re.IGNORECASE)
_SHOULD_MODAL_RE = re.compile(r"\b(should|recommended)\b", re.IGNORECASE)
_NOT_EXPECTED_RE = re.compile(r"\bis\s+not\s+expected\b", re.IGNORECASE)

_EXC_WORDS = ("unless", "except", "provided that", "only if")
_STOP_ALIGN = {"the", "and", "for", "with", "that", "this", "from", "are", "was", "shall", "may", "can", "not", "when", "where", "which", "3gpp", "release", "rel"}


def _mask_non_measurements(text: str) -> str:
    """Masks ASN.1 identifiers, clause/TS numbers, and Layer-2 labels so they are not parsed as quantities."""
    masked = _ASN1_SUFFIX_RE.sub(" ASN_ID ", text)
    masked = _CLAUSE_REF_RE.sub(" REF_ID ", masked)
    masked = _LAYER_ID_RE.sub(" LAYER_ID ", masked)
    return masked


def _norm_comp(raw: Optional[str]) -> str:
    if not raw:
        return "=="
    s = " ".join(raw.lower().split())
    if s in {">=", "≥", "at least", "no less than"}:
        return ">="
    if s in {"<=", "≤", "at most", "no more than"}:
        return "<="
    if s in {">", "greater than", "exceed", "exceeds"}:
        return ">"
    if s in {"<", "less than"}:
        return "<"
    return "=="


def extract_quantities(text: str) -> List[Dict[str, Any]]:
    masked = _mask_non_measurements(text or "")
    out: List[Dict[str, Any]] = []
    for m in _QTY_RE.finditer(masked):
        comp = _norm_comp(m.group(1))
        val = Decimal(m.group(2))
        unit = m.group(3).lower()
        dim, factor = _UNIT_BASE[unit]
        # capture short local context anchor words around the quantity
        ctx = masked[max(0, m.start() - 40):min(len(masked), m.end() + 40)].lower()
        anchors = {t for t in re.findall(r"[a-z]{3,}", ctx) if t not in _STOP_ALIGN and t not in _UNIT_BASE}
        out.append({
            "raw": m.group(0).strip(),
            "comparator": comp,
            "value": val,
            "unit": unit,
            "dimension": dim,
            "normalized_value": val * factor,
            "base_unit": "bits" if dim == "data_size" else ("ms" if dim == "time" else "Hz"),
            "anchors": anchors,
        })
    return out


def extract_explicit_releases(text: str) -> List[str]:
    """Strips ASN.1 `-r16/-r17/-r18` suffixes BEFORE extracting explicit release attributions."""
    cleaned = _ASN1_SUFFIX_RE.sub(" ", text or "")
    return sorted({f"Rel-{m.group(1)}" for m in _EXPLICIT_REL_RE.finditer(cleaned)})


def _modality_profile(text: str) -> str:
    t = text or ""
    if _STRONG_NEG_MODAL_RE.search(t):
        return "prohibition"
    if _STRONG_MODAL_RE.search(t):
        return "mandatory"
    if _SHOULD_MODAL_RE.search(t):
        return "recommended"
    if _WEAK_MODAL_RE.search(t):
        return "permissive"
    return "none"


def _is_header_like(text: str) -> bool:
    s = (text or "").strip()
    return bool(s.endswith(":") and len(s) < 260)


def check_claim_stv(
    claim_id: str,
    claim_text: str,
    evidence_text: str,
    evidence_ids: Optional[Sequence[str]] = None,
    evidence_release: Optional[str] = None,
    requested_release: Optional[str] = None,
    source_clause: Optional[str] = None,
) -> List[TechnicalWarning]:
    """
    Checks a single (claim, evidence) pair and emits traceable TechnicalWarning records.
    Does NOT modify text or force rejection when alignment is uncertain.
    """
    ev_ids = list(evidence_ids or [])
    warnings: List[TechnicalWarning] = []

    if _is_header_like(claim_text):
        return [TechnicalWarning(
            claim_id=claim_id,
            warning_type=WarningType.NO_CONFIRMED_CONFLICT,
            severity="none",
            alignment_status="not_applicable",
            evidence_ids=ev_ids,
            source_clause=source_clause,
            reason="Header/scope introducer skipped for numeric/modality conflict checks.",
            answer_modified=False,
        )]

    # 1. Release attribution check (ASN.1 suffixes masked!)
    claim_rels = extract_explicit_releases(claim_text)
    if claim_rels and evidence_release and evidence_release.startswith("Rel-"):
        # Explicit claim release disagrees with cited evidence release
        if len(claim_rels) == 1 and claim_rels[0] != evidence_release:
            # Skip qualified comparisons mentioning both releases
            if not (requested_release and requested_release in claim_rels and "release 18" in claim_text.lower() and "release 17" in claim_text.lower()):
                warnings.append(TechnicalWarning(
                    claim_id=claim_id,
                    warning_type=WarningType.RELEASE_ATTRIBUTION_CONFLICT,
                    severity="high",
                    alignment_status="confirmed",
                    claim_attribute={"explicit_release": claim_rels[0]},
                    evidence_attribute={"evidence_release": evidence_release},
                    evidence_ids=ev_ids,
                    source_clause=source_clause,
                    reason=f"Claim explicitly cites {claim_rels[0]} but aligned evidence is {evidence_release}.",
                    answer_modified=False,
                ))

    # 2. Exact Decimal numeric, unit, inequality, and range-boundary verification
    c_qtys = extract_quantities(claim_text)
    e_qtys = extract_quantities(evidence_text)
    for cq in c_qtys:
        same_dim = [eq for eq in e_qtys if eq["dimension"] == cq["dimension"]]
        if not same_dim:
            continue
        # Match best evidence quantity by shared local anchor words
        best_eq = max(same_dim, key=lambda eq: len(cq["anchors"] & eq["anchors"]))
        shared = cq["anchors"] & best_eq["anchors"]
        if len(shared) < 1:
            warnings.append(TechnicalWarning(
                claim_id=claim_id,
                warning_type=WarningType.INSUFFICIENT_ALIGNMENT,
                severity="low",
                alignment_status="uncertain",
                claim_attribute={"raw": cq["raw"], "value": str(cq["value"]), "unit": cq["unit"]},
                evidence_attribute={"raw": best_eq["raw"], "value": str(best_eq["value"]), "unit": best_eq["unit"]},
                evidence_ids=ev_ids,
                source_clause=source_clause,
                reason="Quantity dimension matches evidence but local parameter anchors do not align.",
                answer_modified=False,
            ))
            continue

        if cq["normalized_value"] == best_eq["normalized_value"]:
            # Equivalent unit conversion preserved (e.g. 9000 bytes == 72000 bits, 6 s == 6000 ms)!
            c_op, e_op = cq["comparator"], best_eq["comparator"]
            if c_op != e_op:
                if {c_op, e_op} in ({">", "<"}, {">=", "<="}, {">", "<="}, {"<", ">="}):
                    wt = WarningType.INEQUALITY_DIRECTION_CONFLICT
                    reason = f"Comparator direction conflict: claim '{c_op}' vs evidence '{e_op}'."
                else:
                    wt = WarningType.RANGE_BOUNDARY_CONFLICT
                    reason = f"Range boundary mismatch: claim '{c_op}' vs evidence '{e_op}'."
                warnings.append(TechnicalWarning(
                    claim_id=claim_id,
                    warning_type=wt,
                    severity="high",
                    alignment_status="confirmed",
                    claim_attribute={"raw": cq["raw"], "comparator": c_op},
                    evidence_attribute={"raw": best_eq["raw"], "comparator": e_op},
                    evidence_ids=ev_ids,
                    source_clause=source_clause,
                    reason=reason,
                    answer_modified=False,
                ))
        else:
            # Same raw number, different unit -> UNIT_CONFLICT; else NUMERIC_VALUE_CONFLICT
            if cq["value"] == best_eq["value"] and cq["unit"] != best_eq["unit"]:
                wt = WarningType.UNIT_CONFLICT
                reason = f"Incompatible unit for aligned quantity: {cq['value']} {cq['unit']} vs {best_eq['value']} {best_eq['unit']}."
            else:
                wt = WarningType.NUMERIC_VALUE_CONFLICT
                reason = f"Normalized numeric mismatch: {cq['raw']} ({cq['normalized_value']} {cq['base_unit']}) vs {best_eq['raw']} ({best_eq['normalized_value']} {best_eq['base_unit']})."
            warnings.append(TechnicalWarning(
                claim_id=claim_id,
                warning_type=wt,
                severity="high",
                alignment_status="confirmed",
                claim_attribute={"raw": cq["raw"], "value": str(cq["value"]), "unit": cq["unit"]},
                evidence_attribute={"raw": best_eq["raw"], "value": str(best_eq["value"]), "unit": best_eq["unit"]},
                evidence_ids=ev_ids,
                source_clause=source_clause,
                reason=reason,
                answer_modified=False,
            ))

    # 3. Modality strengthening / weakening / negation (with 'not expected' scoped independently)
    c_mod = _modality_profile(claim_text)
    e_mod = _modality_profile(evidence_text)
    c_has_ne = bool(_NOT_EXPECTED_RE.search(claim_text))
    e_has_ne = bool(_NOT_EXPECTED_RE.search(evidence_text))
    if c_has_ne and e_has_ne:
        # Both state 'is not expected' — do NOT let adjacent 'may assume' trigger false polarity reversal!
        pass
    elif c_mod != "none" and e_mod != "none" and c_mod != e_mod:
        # Only check single-sentence / high-overlap claims to avoid multi-rule mixing
        if len(evidence_text) <= 450:
            if (e_mod == "permissive" and c_mod == "mandatory"):
                warnings.append(TechnicalWarning(
                    claim_id=claim_id, warning_type=WarningType.MODALITY_STRENGTHENING,
                    severity="medium", alignment_status="confirmed",
                    claim_attribute={"modality": c_mod}, evidence_attribute={"modality": e_mod},
                    evidence_ids=ev_ids, source_clause=source_clause,
                    reason="Claim strengthens permissive evidence ('may/can') to mandatory ('shall/must').",
                    answer_modified=False,
                ))
            elif (e_mod == "mandatory" and c_mod == "permissive"):
                warnings.append(TechnicalWarning(
                    claim_id=claim_id, warning_type=WarningType.MODALITY_WEAKENING,
                    severity="medium", alignment_status="confirmed",
                    claim_attribute={"modality": c_mod}, evidence_attribute={"modality": e_mod},
                    evidence_ids=ev_ids, source_clause=source_clause,
                    reason="Claim weakens mandatory evidence ('shall/must') to permissive ('may/can').",
                    answer_modified=False,
                ))
            elif {e_mod, c_mod} == {"mandatory", "prohibition"}:
                warnings.append(TechnicalWarning(
                    claim_id=claim_id, warning_type=WarningType.NEGATION_CONFLICT,
                    severity="high", alignment_status="confirmed",
                    claim_attribute={"modality": c_mod}, evidence_attribute={"modality": e_mod},
                    evidence_ids=ev_ids, source_clause=source_clause,
                    reason="Direct normative polarity conflict between mandatory and prohibition.",
                    answer_modified=False,
                ))

    # 4. Exception omission warning (conservative, medium severity)
    if len(evidence_text) <= 450:
        ev_low = evidence_text.lower()
        cl_low = claim_text.lower()
        if any(w in ev_low for w in ("unless ", "except ")) and not any(w in cl_low for w in ("unless ", "except ", "other than")):
            warnings.append(TechnicalWarning(
                claim_id=claim_id, warning_type=WarningType.CONDITION_OMISSION,
                severity="medium", alignment_status="partial",
                claim_attribute={"has_exception": False}, evidence_attribute={"has_exception": True},
                evidence_ids=ev_ids, source_clause=source_clause,
                reason="Evidence contains an explicit 'unless'/'except' clause not reflected in the claim.",
                answer_modified=False,
            ))

    if not warnings:
        warnings.append(TechnicalWarning(
            claim_id=claim_id,
            warning_type=WarningType.NO_CONFIRMED_CONFLICT,
            severity="none",
            alignment_status="confirmed",
            evidence_ids=ev_ids,
            source_clause=source_clause,
            reason="No confirmed technical attribute conflict detected.",
            answer_modified=False,
        ))
    return warnings


def apply_stv_on_e1_decision(
    e1_answer_text: str,
    e1_retained_claim_ids: Sequence[str],
    e1_decision: str,
    claim_texts_by_id: Dict[str, str],
    evidence_texts_by_id: Dict[str, str],
    evidence_meta_by_id: Optional[Dict[str, Dict[str, Any]]] = None,
    mode: str = "STV_WARNING_ONLY",
) -> Dict[str, Any]:
    """
    Applies STV ONLY on claims retained by E1.
    In `STV_WARNING_ONLY`, answer_text, retained_claim_ids, and decision are STRICTLY preserved.
    """
    all_warnings: List[TechnicalWarning] = []
    removed_ids: List[str] = []
    meta_map = evidence_meta_by_id or {}

    for cid in e1_retained_claim_ids:
        ctext = claim_texts_by_id.get(cid, "")
        etext = evidence_texts_by_id.get(cid, "")
        em = meta_map.get(cid, {})
        ws = check_claim_stv(
            claim_id=cid,
            claim_text=ctext,
            evidence_text=etext,
            evidence_ids=em.get("evidence_ids", []),
            evidence_release=em.get("evidence_release"),
            requested_release=em.get("requested_release"),
            source_clause=em.get("source_clause"),
        )
        all_warnings.extend(ws)
        if mode == "STV_CONFIRMED_CONFLICT_FILTER":
            if any(w.severity == "high" and w.alignment_status == "confirmed" for w in ws):
                removed_ids.append(cid)

    if mode == "STV_WARNING_ONLY":
        return {
            "mode": mode,
            "decision": e1_decision,
            "answer_text": e1_answer_text,
            "retained_claim_ids": list(e1_retained_claim_ids),
            "removed_claim_ids": [],
            "warnings": [w.model_dump(mode="json") for w in all_warnings],
            "answer_modified": False,
        }

    kept_ids = [cid for cid in e1_retained_claim_ids if cid not in removed_ids]
    new_dec = "abstain" if (not kept_ids and e1_retained_claim_ids) else e1_decision
    return {
        "mode": mode,
        "decision": new_dec,
        "answer_text": e1_answer_text if not removed_ids else "\n".join(claim_texts_by_id[c] for c in kept_ids),
        "retained_claim_ids": kept_ids,
        "removed_claim_ids": removed_ids,
        "warnings": [w.model_dump(mode="json") for w in all_warnings],
        "answer_modified": bool(removed_ids),
    }
