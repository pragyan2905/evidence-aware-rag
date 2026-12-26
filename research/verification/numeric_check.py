"""
Component D.2: Unit-aware numeric grounding check.

Improves on the baseline raw substring regex (`num not in evidence`) by:
  1. Ignoring non-measurement identifiers (e.g., 5G, 3GPP, TS 38.331, clause 5.3.3.7,
     Rel-17, T300, N310, SRB1, FR1).
  2. Normalizing common telecom units to canonical bases (time -> ms, frequency -> MHz,
     data rate -> kbps, size -> bits) so equivalent values match (e.g., 0.1 s == 100 ms,
     3.5 GHz == 3500 MHz).
  3. Using exact numeric token matching so '10' never falsely matches inside '100',
     and '100 ms' never falsely matches '100 s'.
"""

import math
import re
from typing import Dict, List, Optional, Tuple

# Unit normalization map: unit_lower -> (canonical_dimension, multiplier_to_base)
_UNIT_CONVERSIONS: Dict[str, Tuple[str, float]] = {
    # Time -> ms
    "ns": ("time_ms", 1e-6),
    "us": ("time_ms", 1e-3),
    "µs": ("time_ms", 1e-3),
    "μs": ("time_ms", 1e-3),
    "ms": ("time_ms", 1.0),
    "msec": ("time_ms", 1.0),
    "s": ("time_ms", 1000.0),
    "sec": ("time_ms", 1000.0),
    "secs": ("time_ms", 1000.0),
    "second": ("time_ms", 1000.0),
    "seconds": ("time_ms", 1000.0),
    # Frequency -> MHz
    "hz": ("freq_mhz", 1e-6),
    "khz": ("freq_mhz", 1e-3),
    "mhz": ("freq_mhz", 1.0),
    "ghz": ("freq_mhz", 1000.0),
    # Power / gain (keep distinct)
    "db": ("db", 1.0),
    "dbm": ("dbm", 1.0),
    "dbi": ("dbi", 1.0),
    # Data rate -> kbps
    "bps": ("rate_kbps", 1e-3),
    "kbps": ("rate_kbps", 1.0),
    "mbps": ("rate_kbps", 1000.0),
    "gbps": ("rate_kbps", 1e6),
    # Size -> bits
    "bit": ("size_bits", 1.0),
    "bits": ("size_bits", 1.0),
    "byte": ("size_bits", 8.0),
    "bytes": ("size_bits", 8.0),
    "octet": ("size_bits", 8.0),
    "octets": ("size_bits", 8.0),
    # Telecom frame / resource units
    "sf": ("subframe", 1.0),
    "subframe": ("subframe", 1.0),
    "subframes": ("subframe", 1.0),
    "frame": ("frame", 1.0),
    "frames": ("frame", 1.0),
    "slot": ("slot", 1.0),
    "slots": ("slot", 1.0),
    "symbol": ("symbol", 1.0),
    "symbols": ("symbol", 1.0),
    "prb": ("prb", 1.0),
    "prbs": ("prb", 1.0),
    "rb": ("rb", 1.0),
    "rbs": ("rb", 1.0),
    "ttis": ("tti", 1.0),
    "tti": ("tti", 1.0),
    "%": ("percent", 1.0),
}

_UNIT_PATTERN = "|".join(
    sorted((re.escape(u) for u in _UNIT_CONVERSIONS), key=len, reverse=True)
)

# Patterns to mask out non-measurement identifiers before scanning numeric quantities.
_MASK_PATTERNS = [
    re.compile(r"\bTS\s*\d{2}\.\d{3}\b", re.IGNORECASE),
    re.compile(r"\bTR\s*\d{2}\.\d{3}\b", re.IGNORECASE),
    re.compile(r"\b(?:clause|section|subclause|table|figure|fig\.?|annex)\s+\d+(?:\.\d+)*\b", re.IGNORECASE),
    re.compile(r"\b(?:Rel|Release)[-\s]*\d{2}\b", re.IGNORECASE),
    re.compile(r"\bR\d{2}\b"),
    re.compile(r"\b[345]G\b", re.IGNORECASE),
    re.compile(r"\b3GPP\b", re.IGNORECASE),
    re.compile(r"\b(?:T|N)\d{3,4}\b"),
    re.compile(r"\b(?:SRB|DRB|FR|BWP|QCI|5QI|LCID)\s*\d+\b", re.IGNORECASE),
    re.compile(r"\bn\d{1,3}\b"),  # NR band designators like n78, n257
]

_QUANTITY_RE = re.compile(
    rf"(?<![A-Za-z0-9_.])(\d+(?:\.\d+)?)\s*({_UNIT_PATTERN})(?![A-Za-z0-9_])",
    re.IGNORECASE,
)
_UNITLESS_RE = re.compile(r"(?<![A-Za-z0-9_.])(\d+(?:\.\d+)?)(?![A-Za-z0-9_.])")


def mask_non_measurement_ids(text: str) -> str:
    """Replaces telecom identifiers/references with spaces to prevent false numeric checks."""
    masked = text
    for pat in _MASK_PATTERNS:
        masked = pat.sub(lambda m: " " * len(m.group(0)), masked)
    return masked


def normalize_unit(unit: str) -> Optional[Tuple[str, float]]:
    return _UNIT_CONVERSIONS.get(unit.strip().lower())


def extract_quantities(text: str) -> List[Dict[str, object]]:
    """
    Extracts normalized numeric quantities from text.
    Each item contains: raw, value, unit, canonical_dim, canonical_value, span.
    """
    masked = mask_non_measurement_ids(text)
    quantities: List[Dict[str, object]] = []
    occupied_spans: List[Tuple[int, int]] = []

    for match in _QUANTITY_RE.finditer(masked):
        raw_val = float(match.group(1))
        raw_unit = match.group(2)
        norm = normalize_unit(raw_unit)
        if norm is None:
            continue
        dim, mult = norm
        occupied_spans.append(match.span())
        quantities.append({
            "raw": match.group(0).strip(),
            "value": raw_val,
            "unit": raw_unit.lower(),
            "canonical_dim": dim,
            "canonical_value": raw_val * mult,
            "span": match.span(),
        })

    for match in _UNITLESS_RE.finditer(masked):
        start, end = match.span()
        if any(s <= start and end <= e for s, e in occupied_spans):
            continue
        raw_val = float(match.group(1))
        quantities.append({
            "raw": match.group(1),
            "value": raw_val,
            "unit": "",
            "canonical_dim": "unitless",
            "canonical_value": raw_val,
            "span": match.span(),
        })

    quantities.sort(key=lambda q: q["span"][0])
    return quantities


# Initial floating-point tolerances for normalized unit comparisons (e.g., 0.1 s == 100 ms);
# see paper/research_log.md [LOG-08].
def quantities_match(claim_q: Dict[str, object], ev_q: Dict[str, object], rel_tol: float = 1e-4) -> bool:
    """
    Compares two extracted quantities.
    - Same canonical dimension (e.g., time_ms) compares normalized values (0.1 s == 100 ms).
    - Different non-empty units never match (100 ms != 100 s).
    - Unitless claim value matches a unitless evidence value (or exact numeric value in evidence).
    """
    c_dim = str(claim_q["canonical_dim"])
    e_dim = str(ev_q["canonical_dim"])
    c_val = float(claim_q["canonical_value"])
    e_val = float(ev_q["canonical_value"])

    if c_dim != "unitless":
        if c_dim != e_dim:
            return False
        return math.isclose(c_val, e_val, rel_tol=rel_tol, abs_tol=1e-9)

    # Claim value is unitless: match exact numeric value with tolerance
    return math.isclose(float(claim_q["value"]), float(ev_q["value"]), rel_tol=rel_tol, abs_tol=1e-9)


def check_numeric_grounding(claim_text: str, evidence_texts: List[str]) -> Dict[str, object]:
    """
    Verifies every measurement quantity in `claim_text` against the claim's mapped evidence texts.
    """
    claim_quantities = extract_quantities(claim_text)
    if not claim_quantities:
        return {
            "numeric_grounded": True,
            "flags": [],
            "details": {
                "claim_quantities": [],
                "ungrounded_quantities": [],
                "matched_quantities": [],
            },
        }

    combined_evidence = "\n".join(evidence_texts)
    evidence_quantities = extract_quantities(combined_evidence)

    matched: List[str] = []
    ungrounded: List[str] = []

    for cq in claim_quantities:
        if any(quantities_match(cq, eq) for eq in evidence_quantities):
            matched.append(str(cq["raw"]))
        else:
            ungrounded.append(str(cq["raw"]))

    flags: List[str] = []
    grounded = len(ungrounded) == 0
    if not grounded:
        flags.append("numeric_ungrounded")

    return {
        "numeric_grounded": grounded,
        "flags": flags,
        "details": {
            "claim_quantities": [str(q["raw"]) for q in claim_quantities],
            "matched_quantities": matched,
            "ungrounded_quantities": ungrounded,
        },
    }
