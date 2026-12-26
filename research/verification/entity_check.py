"""
Component D.3: Technical entity and parameter-to-value consistency check.

Addresses two failure modes that raw substring matching and general-purpose NLI miss:
  1. Missing technical entity: claim names a timer/constant/message/channel (e.g. T319)
     that never appears in its mapped evidence chunk.
  2. Entity-to-value misattribution: evidence states "T300 is 100 ms and T319 is 200 ms",
     while the claim falsely attributes "200 ms" to "T300".
"""

import re
from typing import Dict, List, Set, Tuple

from research.verification.numeric_check import extract_quantities, quantities_match

# Core 3GPP technical identifier patterns (kept deterministic and high-precision).
_ENTITY_PATTERNS = [
    re.compile(r"\b(?:T|N)\d{3,4}\b"),
    re.compile(r"\b(?:SRB|DRB|FR|BWP|5QI|QCI|LCID)\d+\b", re.IGNORECASE),
    re.compile(r"\b(?:RRC_CONNECTED|RRC_IDLE|RRC_INACTIVE)\b"),
    re.compile(
        r"\b(?:RRCSetup(?:Request|Complete)?|RRCReconfiguration(?:Complete)?|"
        r"RRCReestablishment(?:Request|Complete)?|RRCResume(?:Request|Complete)?|"
        r"RRCRelease|MeasurementReport|SystemInformationBlockType\d+|SIB\d+|MIB)\b"
    ),
    re.compile(
        r"\b(?:PRACH|PUSCH|PUCCH|PDCCH|PDSCH|PBCH|PSS|SSS|DMRS|PTRS|SRS|"
        r"CSI-RS|RSRP|RSRQ|SINR|HARQ|RNTI|C-RNTI|RA-RNTI|PCell|SCell|PSCell|MCG|SCG|"
        r"PDCP|RLC|MAC|PHY|AMF|SMF|UPF|NRF)\b"
    ),
    # NR frequency band tokens like n78, n257
    re.compile(r"\bn\d{1,3}\b"),
]

# Split evidence text into local clause/sentence windows for attribution checks.
_CLAUSE_SPLIT_RE = re.compile(r"(?:[;\n]|(?<!\d)\.(?!\d)|,\s+(?:and|whereas|while|but)\s+|\s+(?:whereas|while|but|and)\s+)", re.IGNORECASE)

# Arbitrary initial local character window for original E1 baseline binding;
# preserved untouched for E1 ablations (superseded by syntactic Step 1 binding in
# attribute_extractor.py). See paper/research_log.md [LOG-05, LOG-08].
_BINDING_WINDOW_CHARS = 55


def extract_entities(text: str) -> List[str]:
    """Extracts unique 3GPP technical identifiers in canonical uppercase/original form."""
    found: List[str] = []
    seen_lower: Set[str] = set()
    for pat in _ENTITY_PATTERNS:
        for match in pat.finditer(text):
            token = match.group(0)
            key = token.lower()
            if key not in seen_lower:
                seen_lower.add(key)
                found.append(token)
    return found


def _extract_entity_value_bindings(text: str) -> List[Tuple[str, Dict[str, object]]]:
    """
    Extracts local (entity, quantity) bindings within short clauses of `text`.
    When multiple entities appear in the same clause, each quantity is bound to its
    nearest entity within `_BINDING_WINDOW_CHARS`.
    """
    bindings: List[Tuple[str, Dict[str, object]]] = []
    for window in _CLAUSE_SPLIT_RE.split(text):
        window = window.strip()
        if not window:
            continue

        entity_spans: List[Tuple[str, int, int]] = []
        for pat in _ENTITY_PATTERNS:
            for m in pat.finditer(window):
                entity_spans.append((m.group(0), m.start(), m.end()))

        if not entity_spans:
            continue

        quantities = extract_quantities(window)
        if not quantities:
            continue

        for q in quantities:
            q_start, q_end = q["span"]
            q_mid = (q_start + q_end) / 2.0
            nearest_ent = None
            nearest_dist = float("inf")
            for ent, e_start, e_end in entity_spans:
                e_mid = (e_start + e_end) / 2.0
                dist = abs(q_mid - e_mid)
                if dist < nearest_dist:
                    nearest_dist = dist
                    nearest_ent = ent
            if nearest_ent is not None and nearest_dist <= _BINDING_WINDOW_CHARS:
                bindings.append((nearest_ent, q))

    return bindings


def check_entity_consistency(claim_text: str, evidence_texts: List[str]) -> Dict[str, object]:
    """
    Checks:
      1. Every technical 3GPP entity mentioned in the claim appears in mapped evidence.
      2. Every (entity, value+unit) binding in the claim is actually associated with that
         same entity in the mapped evidence (catching swapped parameter values).
    """
    claim_entities = extract_entities(claim_text)
    if not claim_entities:
        return {
            "entity_consistent": True,
            "flags": [],
            "details": {
                "claim_entities": [],
                "missing_entities": [],
                "misattributed_bindings": [],
            },
        }

    combined_evidence = "\n".join(evidence_texts)
    evidence_entities_lower = {e.lower() for e in extract_entities(combined_evidence)}

    missing_entities = [e for e in claim_entities if e.lower() not in evidence_entities_lower]

    claim_bindings = _extract_entity_value_bindings(claim_text)
    evidence_bindings: List[Tuple[str, Dict[str, object]]] = []
    for ev_text in evidence_texts:
        evidence_bindings.extend(_extract_entity_value_bindings(ev_text))

    misattributed: List[Dict[str, str]] = []
    for c_ent, c_q in claim_bindings:
        # Skip binding check for entities already flagged as completely missing from evidence.
        if c_ent.lower() not in evidence_entities_lower:
            continue

        same_entity_ev_qs = [eq for e_ent, eq in evidence_bindings if e_ent.lower() == c_ent.lower()]
        # If evidence binds any numeric value to this entity, require one to match the claim's quantity.
        if same_entity_ev_qs:
            if not any(quantities_match(c_q, eq) for eq in same_entity_ev_qs):
                misattributed.append({
                    "entity": c_ent,
                    "claimed_value": str(c_q["raw"]),
                    "evidence_values": ", ".join(str(eq["raw"]) for eq in same_entity_ev_qs),
                })

    flags: List[str] = []
    if missing_entities:
        flags.append("entity_missing_in_evidence")
    if misattributed:
        flags.append("entity_value_mismatch")

    return {
        "entity_consistent": len(flags) == 0,
        "flags": flags,
        "details": {
            "claim_entities": claim_entities,
            "missing_entities": missing_entities,
            "misattributed_bindings": misattributed,
        },
    }
