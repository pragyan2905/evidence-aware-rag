"""
Attribute Extraction and Entity-Parameter-Value Binding (Verifier Step 1).

Extracts structured (entity, parameter, value, unit) relationship tuples from both
atomic generated claims and mapped 3GPP evidence passages (including bullet lists
and numbered RRC/MAC procedural steps), and verifies relational consistency rather
than mere token co-occurrence.

Four-way verification separation:
  - MATCHED:               Claim relationship aligns with at least one evidence binding.
  - MISMATCH:              Clear relational conflict (entity swap, parameter swap,
                           or conflicting value/unit for the same entity+parameter).
  - MISSING_EVIDENCE:      Evidence is empty or lacks the claimed entity/parameter.
  - EXTRACTION_UNCERTAIN:  Ambiguous/unparseable structure (e.g., stripped equations,
                           unresolved pronoun subjects, or multi-entity ties without
                           syntactic anchoring); never silently treated as mismatch.

Reuses unit canonicalization from `numeric_check` and keeps the original
`entity_check` / `deterministic_checks` modules completely intact as the E1 baseline.
"""

import math
import re
from typing import Dict, List, Optional, Sequence, Set, Tuple

from research.verification.numeric_check import (
    extract_quantities,
    mask_non_measurement_ids,
    quantities_match,
)
from research.verification.schemas import (
    AttributeExtractionResult,
    BindingComparisonDetail,
    BindingStatus,
    BindingVerificationResult,
    EntityParameterBinding,
)

# ---------------------------------------------------------------------------
# 1. Domain entity & parameter identifier patterns
# ---------------------------------------------------------------------------

_TIMER_CONST_RE = re.compile(r"\b(?:T|N)\d{3,4}\b")
_BEARER_BAND_ID_RE = re.compile(
    r"\b(?:SRB\d+|DRB\d*|MRB\d*|FR[12](?:-[12])?|BWP\d*|5QI|QCI|LCID\d*|eLCID)\b",
    re.IGNORECASE,
)
_NR_BAND_RE = re.compile(r"\bn\d{1,3}\b")
_RRC_STATE_RE = re.compile(r"\b(?:RRC_CONNECTED|RRC_IDLE|RRC_INACTIVE)\b")
_STATE_VAR_RE = re.compile(
    r"\b(?:VarRLF-Report|VarMeasConfig|VarMeasReportList|TX_NEXT(?:_Ack)?|"
    r"RX_NEXT|RX_DELIV|RX_REORD|AM_Window_Size|UM_Window_Size|Window_Size|EPRE|SN)\b"
)
_MSG_SIB_RE = re.compile(
    r"\b(?:RRCSetup(?:Request|Complete)?|RRCReconfiguration(?:Complete)?|"
    r"RRCReestablishment(?:Request|Complete)?|RRCResume(?:Request1?|Complete)?|"
    r"RRCRelease|MobilityFromNRCommand|DLDedicatedMessageSegment|"
    r"MeasurementReport|SystemInformationBlockType\d+|SIB\d+|MIB|"
    r"DCI\s+format\s+\d+_\d+|SCI\s+format\s+\d+-[A-Z0-9]+|"
    r"STATUS\s+PDU|TMD\s+PDU|UMD\s+PDU|AMD\s+PDU|PDCP\s+(?:Data|Control)\s+PDU|"
    r"PDCP\s+SDU|RLC\s+SDU|SS/PBCH\s+block)\b",
    re.IGNORECASE,
)
_ACTOR_CHANNEL_RE = re.compile(
    r"\b(?:"
    r"RedCap\s+UE(?:\s+with\s+\d+\s+Rx\s+branch(?:es)?)?|"
    r"(?:transmitting|receiving)\s+(?:side\s+of\s+(?:an?\s+)?)?(?:(?:AM|UM|TM)\s+)?(?:RLC|PDCP)\s+entity|"
    r"(?:source|target)\s+MAC\s+entity|"
    r"(?:AM|UM|TM)\s+data\s+transfer|"
    r"(?:AM|UM|TM)\s+RLC\s+entity|PDCP\s+layer|PDCP\s+entity|RLC\s+entity|MAC\s+entity|SDAP\s+entity|"
    r"NCR-MT|NCR-Fwd|NCR-node|upper\s+layers?|lower\s+layers?|network|gNB|UE|"
    r"PRACH|PUSCH|PUCCH|PDCCH|PDSCH|PBCH|PSS|SSS|DM-?RS|PT-?RS|SRS|CSI-RS|SL\s+PRS|"
    r"MCCH|MTCH|CCCH|DCCH|BCCH|PCCH|RSRP|RSRQ|SINR|SS-RSRP|SS-RSRQ|SS-SINR|"
    r"HARQ|RNTI|C-RNTI|RA-RNTI|SI-RNTI|P-RNTI|MCCH-RNTI|PCell|SCell|PSCell|SpCell|MCG|SCG|"
    r"PDCP|RLC|MAC|PHY|RRC|SDAP|AMF|SMF|UPF|NRF"
    r")\b",
    re.IGNORECASE,
)
# CamelCase / hyphenated 3GPP Information Elements (e.g. uci-MuxWithDiffPrio, useAutonomousGaps)
_IE_PARAM_RE = re.compile(
    r"\b(?:[a-z][a-zA-Z0-9]*(?:-[A-Za-z0-9]+)+|"
    r"ScheduledCell-ListDCI-\d+-\d+|"
    r"CandidateTCI-(?:UL-)?State|"
    r"RACH-LessHO|"
    r"measId(?:ToAddModList|List)?|reportConfig(?:NR)?|reportType|reportCGI|reportSFTD|"
    r"measObject|useAutonomousGaps|drx-SFTD-NeighMeas|elapsedTimeT316|pSCellId|"
    r"subcarrier\s+spacing|timing\s+advance(?:\s+offset)?)\b"
)

_ENTITY_PATTERNS = [
    _ACTOR_CHANNEL_RE,
    _MSG_SIB_RE,
    _BEARER_BAND_ID_RE,
    _RRC_STATE_RE,
    _NR_BAND_RE,
]

_PARAM_PATTERNS = [
    _TIMER_CONST_RE,
    _STATE_VAR_RE,
    _IE_PARAM_RE,
]

# Range expression: e.g. "0 to 4095", "from 0 to 63", "-8 dB and 8 dB"
_RANGE_RE = re.compile(
    r"(?:from\s+)?(-?\d+(?:\.\d+)?)\s*(?:to|and|-|–|\.\.)\s*(-?\d+(?:\.\d+)?)\b",
    re.IGNORECASE,
)

# Explicit action / property predicates linking entity -> parameter / value
_PREDICATE_RE = re.compile(
    r"\b(?:"
    r"shall\s+not|shall\s+be|shall|does\s+not\s+expect|is\s+not\s+expected\s+to|"
    r"may\s+assume|is\s+assumed|shall\s+assume|assumed|"
    r"is\s+set\s+to|set\s+to|equals?|is|are|"
    r"determines?|provides?|clears?|starts?|stops?|resets?|uses?|applies?|"
    r"replaces?|supports?|configures?|indicates?|triggers?|takes?\s+values?"
    r")\b",
    re.IGNORECASE,
)

_NEGATION_RE = re.compile(
    r"\b(?:not|never|no\s+longer|shall\s+not|does\s+not|do\s+not|cannot|can\s+not)\b",
    re.IGNORECASE,
)

# Ambiguous cues (stripped DOCX equations like "is defined as  consecutive" or bare pronoun subjects)
_STRIPPED_EQUATION_RE = re.compile(r"\b(?:is|are|as|of|where|with|from|to)\s{2,}(?:consecutive|is|are|of|in|by|and|when|for)\b")
_LEADING_PRONOUN_RE = re.compile(r"^\s*(?:it|they|this|these|those|such)\b", re.IGNORECASE)

# Split hierarchical bullet / numbered condition lines while retaining indentation structure
_STEP_PREFIX_RE = re.compile(r"^\s*(?:(?:\d+>)|(?:[-*•]))\s*")
_CONDITION_LEAD_RE = re.compile(
    r"^\s*(?:\d+>\s*)?(?:if|when|else\s+if|unless|while|for\s+each|for\s+the\s+purpose\s+of|for)\b",
    re.IGNORECASE,
)
_CLAUSE_SPLIT_RE = re.compile(r"(?:[;\n]|(?<!\d)\.(?!\d))")

# Manually selected initial heuristic (uncalibrated): extraction certainty gate
# separating clean parses (0.85-0.90) from ambiguous/incomplete parses (<=0.50).
# Not a calibrated correctness probability; requires sensitivity analysis in Step 7.
# Cross-reference: paper/research_log.md [LOG-06, LOG-12].
DEFAULT_CONFIDENCE_THRESHOLD = 0.6

_STOPWORDS = {
    "the", "a", "an", "of", "for", "in", "on", "to", "with", "by", "from", "at",
    "and", "or", "is", "are", "be", "shall", "may", "should", "must", "can",
    "that", "this", "which", "its", "their", "as", "into", "when", "if",
    "value", "values", "timer", "parameter", "field", "following", "set",
}


# ---------------------------------------------------------------------------
# 2. Normalization helpers
# ---------------------------------------------------------------------------

def _dedup_preserve(items: Sequence[str]) -> List[str]:
    out: List[str] = []
    seen: Set[str] = set()
    for item in items:
        norm = re.sub(r"\s+", " ", item.strip())
        key = norm.lower()
        if norm and key not in seen:
            seen.add(key)
            out.append(norm)
    return out


def extract_entities(text: str) -> List[str]:
    """Extracts unique 3GPP entities/actors/messages/frequency ranges in document order."""
    matches: List[Tuple[int, str]] = []
    for pat in _ENTITY_PATTERNS:
        for m in pat.finditer(text):
            matches.append((m.start(), m.group(0)))
    matches.sort(key=lambda x: x[0])
    # Filter shorter subsumed tokens contained inside longer entity spans (e.g. "UE" inside "RedCap UE with 1 Rx branch")
    spans: List[Tuple[int, int, str]] = []
    raw_spans: List[Tuple[int, int, str]] = []
    for pat in _ENTITY_PATTERNS:
        for m in pat.finditer(text):
            raw_spans.append((m.start(), m.end(), m.group(0)))
    raw_spans.sort(key=lambda x: (x[0], -(x[1] - x[0])))
    for s, e, val in raw_spans:
        if any(ks <= s and e <= ke for ks, ke, _ in spans):
            continue
        spans.append((s, e, val))
    spans.sort(key=lambda x: x[0])
    return _dedup_preserve([v for _, _, v in spans])


def extract_parameters(text: str) -> List[str]:
    """Extracts explicit 3GPP parameter/timer/IE/state-variable identifiers."""
    matches: List[Tuple[int, str]] = []
    for pat in _PARAM_PATTERNS:
        for m in pat.finditer(text):
            # Ignore matches inside another token via word boundaries; re-check IE length
            tok = m.group(0).strip()
            if tok:
                matches.append((m.start(), tok))
    matches.sort(key=lambda x: x[0])
    return _dedup_preserve([v for _, v in matches])


def _content_tokens(text: str) -> Set[str]:
    raw = re.findall(r"[A-Za-z0-9_-]+", text.lower())
    return {t for t in raw if t not in _STOPWORDS and len(t) > 1}


def _canonical_entity(entity: Optional[str]) -> str:
    if not entity:
        return ""
    e = re.sub(r"\s+", " ", entity.strip().lower())
    # Keep distinct qualifiers intact while normalizing articles
    e = re.sub(r"^(?:the|an?)\s+", "", e)
    return e


def _entities_compatible(ent_a: Optional[str], ent_b: Optional[str]) -> bool:
    """Checks whether two entity strings denote the same 3GPP actor or mutually compatible specialization."""
    a = _canonical_entity(ent_a)
    b = _canonical_entity(ent_b)
    if not a or not b:
        return False
    if a == b:
        return True
    # Asymmetric containment (e.g., 'redcap ue with 1 rx branch' matches 'redcap ue', NOT 'ue' vs 'gnb')
    toks_a = _content_tokens(a)
    toks_b = _content_tokens(b)
    if not toks_a or not toks_b:
        return False
    # Contrasting qualifiers must never falsely equate opposite entities
    for pair in [
        ({"source"}, {"target"}),
        ({"transmitting", "transmitter"}, {"receiving", "receiver"}),
        ({"fr1"}, {"fr2"}),
        ({"am"}, {"um", "tm"}),
        ({"um"}, {"am", "tm"}),
        ({"ue"}, {"gnb", "network", "base station"}),
        ({"ncr-mt"}, {"ncr-fwd"}),
        ({"pdcp sdu"}, {"pdcp control pdu"}),
        ({"srb1"}, {"srb2", "srb3", "srb4", "srb5"}),
    ]:
        left, right = pair
        if (toks_a & left and toks_b & right) or (toks_a & right and toks_b & left):
            return False
    # Direct subtype match (e.g., "pdcp" vs "pdcp layer", "redcap ue with 1 rx branch" vs "ue")
    if a in b or b in a:
        return True
    # Initial heuristic lexical overlap cutoff (uncalibrated; paper/research_log.md [LOG-12])
    overlap = len(toks_a & toks_b) / min(len(toks_a), len(toks_b))
    return overlap >= 0.75


def _parameters_compatible(param_a: Optional[str], param_b: Optional[str]) -> bool:
    """Checks whether two extracted parameter strings refer to the same technical attribute."""
    if not param_a or not param_b:
        return False
    pa = param_a.strip().lower()
    pb = param_b.strip().lower()
    if pa == pb:
        return True
    # Explicit identifier match (T321, uci-MuxWithDiffPrio, VarRLF-Report)
    ids_a = {p.lower() for p in extract_parameters(param_a)}
    ids_b = {p.lower() for p in extract_parameters(param_b)}
    if ids_a and ids_b:
        return not ids_a.isdisjoint(ids_b)

    toks_a = _content_tokens(pa)
    toks_b = _content_tokens(pb)
    if not toks_a or not toks_b:
        return False
    # Distinct compound names (e.g., "PDCP SDU" vs "PDCP Control PDU") must stay distinct
    if ("sdu" in toks_a and "pdu" in toks_b) or ("pdu" in toks_a and "sdu" in toks_b):
        return False
    if ("control" in toks_a) != ("control" in toks_b):
        return False
    overlap = len(toks_a & toks_b) / min(len(toks_a), len(toks_b))
    return overlap >= 0.65


# ---------------------------------------------------------------------------
# 3. Syntactic / contextual clause extractor (Claim & Evidence)
# ---------------------------------------------------------------------------

def _extract_descriptive_parameter(segment: str, matched_entities: Sequence[str], quantities: Sequence[Dict[str, object]]) -> Optional[str]:
    """
    Extracts a concise parameter phrase when no explicit timer/IE symbol is present
    (e.g., 'subcarrier spacing', 'maximum supported size of a PDCP SDU',
    'ratio of SSS EPRE to PBCH DM-RS EPRE', 'downlink transmit EPRE').
    """
    explicit_params = extract_parameters(segment)
    # Remove trivial standalone "EPRE" if a fuller phrase like "ratio of ... EPRE" or "downlink transmit EPRE" exists
    ratio_m = re.search(r"\b(ratio\s+of\s+[^,;:.]+?\s+to\s+[^,;:.]+?\b(?:EPRE)?)\b", segment, re.IGNORECASE)
    if ratio_m:
        return re.sub(r"\s+", " ", ratio_m.group(1).strip())

    # "maximum supported size of a PDCP SDU", "subcarrier spacing", "state variable range"
    np_m = re.search(
        r"\b((?:maximum\s+supported\s+|default\s+|configured\s+|minimum\s+)?"
        r"(?:size|length|width|duration|offset|spacing|subcarrier\s+spacing|state\s+variables?|"
        r"downlink\s+transmit\s+EPRE|services|timer\s+value|bit\s+width))\b",
        segment,
        re.IGNORECASE,
    )
    if explicit_params:
        # Prefer explicit timer/IE/state var over generic words like "timer value"
        non_generic = [p for p in explicit_params if p.lower() not in {"epre", "sn"}]
        if non_generic:
            return non_generic[0]
        if np_m:
            return re.sub(r"\s+", " ", np_m.group(1).strip())
        return explicit_params[0]

    if np_m:
        return re.sub(r"\s+", " ", np_m.group(1).strip())

    # Noun phrase immediately before coping verb ("The <param> is/are ...")
    copula_m = re.search(r"\bthe\s+([A-Za-z0-9_ -]{3,45}?)\s+(?:is|are|shall\s+be|equals?)\b", segment, re.IGNORECASE)
    if copula_m:
        cand = copula_m.group(1).strip()
        if cand and cand.lower() not in {e.lower() for e in matched_entities}:
            return cand

    return None


def _extract_primary_subject_entity(segment: str, entities: Sequence[str], is_header_context: bool = False) -> Optional[str]:
    if not entities:
        return None
    # Special case: bullet tail "for FR1" / "for FR2" / "for 12 bit SN" where the target entity sits after "for"
    tail_for = re.search(r"\bfor\s+([^,;:.]+)$", segment.strip(), re.IGNORECASE)
    if tail_for:
        tail_ents = extract_entities(tail_for.group(1))
        if tail_ents:
            return tail_ents[0]
    # Otherwise prefer the earliest entity mentioned in the clause
    return entities[0]


def _extract_symbolic_value(segment: str, subject_entity: Optional[str], parameter: Optional[str]) -> Optional[str]:
    """Extracts a symbolic/entity object value when no numeric quantity is present (e.g., 'RRC or SDAP', 'determines ...')."""
    # Pattern: "provides its services to <X>" / "for <X>"
    to_m = re.search(r"\b(?:provides?(?:\s+its)?\s+services\s+to|consists?\s+of|set\s+to|equals?)\s+(?:the\s+)?([^.;\n]+)", segment, re.IGNORECASE)
    if to_m:
        rhs = re.sub(r"\s+layers?\b", "", to_m.group(1).strip(), flags=re.IGNORECASE)
        return re.sub(r"\s+", " ", rhs).strip(" .;,")

    # Directional action claim: "gNB determines downlink transmit EPRE"
    pred_m = _PREDICATE_RE.search(segment)
    if pred_m and subject_entity and parameter and parameter.lower() != subject_entity.lower():
        verb = pred_m.group(0).strip().lower()
        return f"actor:{subject_entity.lower()}:{verb}"
    return None


def _extract_bindings_from_segment(
    segment: str,
    inherited_header: str = "",
    scope_entities: Optional[Sequence[str]] = None,
) -> Tuple[List[EntityParameterBinding], List[str]]:
    """
    Extracts EntityParameterBinding tuples from a single clause/bullet segment,
    optionally inheriting an introductory list header or nested condition scopes.
    """
    uncertainties: List[str] = []
    seg = re.sub(r"\s+", " ", segment).strip()
    if not seg:
        return [], uncertainties

    if _STRIPPED_EQUATION_RE.search(seg):
        uncertainties.append("possible_stripped_equation_gap")
    if _LEADING_PRONOUN_RE.match(seg):
        uncertainties.append("unresolved_leading_pronoun")

    local_entities = extract_entities(seg)
    header_entities = extract_entities(inherited_header) if inherited_header else []
    combined_entities = _dedup_preserve(list(local_entities) + list(header_entities))

    # Context scope entities carried from parent branches (e.g., FR1 vs FR2, 12 bit SN vs 6 bit SN)
    scopes = _dedup_preserve(list(scope_entities or []) + [
        e for e in local_entities
        if re.match(r"^(?:FR[12](?:-[12])?|E-UTRA|NR|AM|UM|TM|RedCap\s+UE.*)$", e, re.IGNORECASE)
    ] + [
        p for p in extract_parameters(seg)
        if re.match(r"^(?:reportCGI|reportSFTD|useAutonomousGaps|drx-SFTD-NeighMeas)$", p, re.IGNORECASE)
    ])

    subject_entity = _extract_primary_subject_entity(seg, local_entities or combined_entities)

    # Check numeric/range values
    quantities = extract_quantities(seg)
    range_matches = list(_RANGE_RE.finditer(mask_non_measurement_ids(seg)))

    # Parameter comes from local segment first, falling back to inherited list header
    param = _extract_descriptive_parameter(seg, local_entities or combined_entities, quantities)
    if not param and inherited_header:
        param = _extract_descriptive_parameter(inherited_header, header_entities, [])

    pred_m = _PREDICATE_RE.search(seg)
    relation = pred_m.group(0).strip().lower() if pred_m else None
    is_negated = bool(_NEGATION_RE.search(seg))

    bindings: List[EntityParameterBinding] = []

    if not quantities:
        # Fallback to numeric check excluding entity-embedded counts like "1 Rx" or "12 bit"
        pass
    # Filter out secondary counts embedded inside entity/SN phrases (e.g. "1 Rx branch", "12 bit SN")
    filtered_quantities = [
        q for q in quantities
        if not re.search(rf"\b{re.escape(str(q['raw']))}\s+(?:Rx|bit(?:s)?\s+SN)\b", seg, re.IGNORECASE)
    ]
    if filtered_quantities:
        quantities = filtered_quantities

    multi_entity_ambiguity = (
        len([e for e in local_entities if not re.match(r"^(?:FR[12]|AM|UM|TM)$", e, re.IGNORECASE)]) >= 2
        and len(quantities) >= 2
        and not range_matches
    )
    # Heuristic confidence formula (uncalibrated initial weights; requires ablation).
    # Penalizes stripped equations (-0.45), pronouns (-0.45), multi-entity/quantity
    # ties (-0.40), and missing subject+param (-0.35). See paper/research_log.md [LOG-12].
    base_conf = 0.90
    if uncertainties:
        base_conf -= 0.45
    if multi_entity_ambiguity:
        uncertainties.append("multiple_competing_entities_and_quantities_in_clause")
        base_conf -= 0.40
    if not subject_entity and not param and not (scope_entities and param):
        base_conf -= 0.35

    base_conf = max(0.0, min(1.0, round(base_conf, 3)))

    if range_matches:
        # Pair each range match with its local entity/bit-length qualifier (e.g. "0 to 4095 for 12 bit SN")
        for idx_r, rm in enumerate(range_matches):
            lo, hi = float(rm.group(1)), float(rm.group(2))
            seg_after = seg[rm.end():range_matches[idx_r + 1].start() if idx_r + 1 < len(range_matches) else len(seg)]
            range_scopes = list(scopes)
            bit_m = re.search(r"\bfor\s+(?:an?\s+)?(\d+)[- ]bit\b", seg_after, re.IGNORECASE)
            if bit_m:
                range_scopes.append(f"{bit_m.group(1)}-bit")
            else:
                bit_all = re.search(r"\bfor\s+(?:an?\s+)?(\d+)[- ]bit\b", seg, re.IGNORECASE)
                if bit_all and len(range_matches) == 1:
                    range_scopes.append(f"{bit_all.group(1)}-bit")
            range_scopes = _dedup_preserve(range_scopes)
            bindings.append(
                EntityParameterBinding(
                    entity=subject_entity,
                    scope_entities=range_scopes,
                    parameter=param,
                    relation=relation,
                    value=f"{lo:g} to {hi:g}",
                    unit=None,
                    canonical_dim="range",
                    canonical_value=None,
                    range_bounds=[min(lo, hi), max(lo, hi)],
                    is_negated=is_negated,
                    source_span=seg,
                    confidence=base_conf,
                    uncertain_reason="; ".join(uncertainties) if uncertainties and base_conf < DEFAULT_CONFIDENCE_THRESHOLD else None,
                )
            )
    elif quantities:
        explicit_local_params = [p for p in extract_parameters(seg) if p.lower() not in {"epre", "sn"}]
        # Bind each quantity to its closest local entity & parameter when multiples exist in one clause
        for q in quantities:
            q_start, q_end = q["span"]
            q_mid = (q_start + q_end) / 2.0

            chosen_param = param
            if len(explicit_local_params) > 1:
                best_p = None
                best_p_score = float("inf")
                for p_tok in explicit_local_params:
                    for pm in re.finditer(re.escape(p_tok), seg, re.IGNORECASE):
                        # Deprioritize trailing scoping identifiers like "for this measId" that
                        # appear after a quantity purely as a per-instance key, not the quantity's owner.
                        is_trailing_for_scope = pm.start() > q_end and (
                            bool(re.search(r"\bfor\s+(?:this|that|the|each|an?)\s+$", seg[:pm.start()], re.IGNORECASE))
                            or bool(re.search(r"\b(?:if|when|whenever|while|unless|provided\s+that|where)\b", seg[q_end:pm.start()], re.IGNORECASE))
                        )
                        dist = abs(q_mid - (pm.start() + pm.end()) / 2.0)
                        score = dist + (200.0 if is_trailing_for_scope else 0.0)
                        if score < best_p_score:
                            best_p_score = score
                            best_p = p_tok
                if best_p is not None:
                    chosen_param = best_p

            chosen_ent = subject_entity
            if len(local_entities) > 1:
                best_ent = None
                best_dist = float("inf")
                for ent in local_entities:
                    for em in re.finditer(re.escape(ent), seg, re.IGNORECASE):
                        dist = abs(q_mid - (em.start() + em.end()) / 2.0)
                        if dist < best_dist:
                            best_dist = dist
                            best_ent = ent
                if best_ent is not None and not re.match(r"^(?:UE|gNB|network|PBCH|SSS|DM-?RS)$", best_ent, re.IGNORECASE):
                    chosen_ent = best_ent

            bindings.append(
                EntityParameterBinding(
                    entity=chosen_ent,
                    scope_entities=scopes,
                    parameter=chosen_param,
                    relation=relation,
                    value=str(q["value"]) if q["value"] != int(q["value"]) else str(int(q["value"])),
                    unit=str(q["unit"]) or None,
                    canonical_dim=str(q["canonical_dim"]),
                    canonical_value=float(q["canonical_value"]),
                    range_bounds=None,
                    is_negated=is_negated,
                    source_span=seg,
                    confidence=base_conf,
                    uncertain_reason="; ".join(uncertainties) if uncertainties and base_conf < DEFAULT_CONFIDENCE_THRESHOLD else None,
                )
            )
    else:
        # Symbolic / relational binding (e.g., "gNB determines downlink transmit EPRE", "PDCP provides services to RRC or SDAP")
        sym_val = _extract_symbolic_value(seg, subject_entity, param)
        if subject_entity or param or sym_val:
            conf = base_conf
            if sym_val is None:
                conf = min(conf, 0.5)
                uncertainties.append("no_value_or_action_relation_extracted")
            bindings.append(
                EntityParameterBinding(
                    entity=subject_entity,
                    scope_entities=scopes,
                    parameter=param,
                    relation=relation,
                    value=sym_val,
                    unit=None,
                    canonical_dim="symbolic" if sym_val else None,
                    canonical_value=None,
                    is_negated=is_negated,
                    source_span=seg,
                    confidence=conf,
                    uncertain_reason="; ".join(uncertainties) if uncertainties and conf < DEFAULT_CONFIDENCE_THRESHOLD else None,
                )
            )

    return bindings, uncertainties


def extract_claim_attributes(text: str) -> AttributeExtractionResult:
    """
    Extracts structured entities, parameters, and EntityParameterBindings from a
    single atomic claim (single or compound sentence).
    """
    entities = extract_entities(text)
    parameters = extract_parameters(text)
    all_bindings: List[EntityParameterBinding] = []
    all_uncertainties: List[str] = []

    for seg in _CLAUSE_SPLIT_RE.split(text):
        seg = seg.strip()
        if not seg:
            continue
        b_list, unc = _extract_bindings_from_segment(seg)
        all_bindings.extend(b_list)
        all_uncertainties.extend(unc)

    all_uncertainties = list(dict.fromkeys(all_uncertainties))
    if not all_bindings:
        if len(text.split()) >= 4:
            all_uncertainties.append("no_structured_binding_extracted")
        return AttributeExtractionResult(
            text=text,
            entities=entities,
            parameters=parameters,
            bindings=[],
            extraction_uncertain=bool(all_uncertainties),
            uncertainty_reasons=all_uncertainties,
        )

    uncertain = all(b.confidence < DEFAULT_CONFIDENCE_THRESHOLD for b in all_bindings)
    return AttributeExtractionResult(
        text=text,
        entities=entities,
        parameters=parameters,
        bindings=all_bindings,
        extraction_uncertain=uncertain,
        uncertainty_reasons=all_uncertainties,
    )


def extract_evidence_attributes(evidence_texts: Sequence[str]) -> AttributeExtractionResult:
    """
    Extracts structured bindings from one or more 3GPP evidence passages while
    tracking list-header context (e.g. '- 15 kHz for FR1') and nested numeric/RRC
    condition stacks ('1>', '2>', ..., '7>').
    """
    combined = "\n".join(evidence_texts)
    entities = extract_entities(combined)
    parameters = extract_parameters(combined)
    all_bindings: List[EntityParameterBinding] = []
    all_uncertainties: List[str] = []

    cond_stack: List[Tuple[int, List[str]]] = []
    governing_actor: Optional[str] = None

    for ev_idx, ev_text in enumerate(evidence_texts):
        lines = [ln.strip() for ln in ev_text.splitlines() if ln.strip()]
        active_header = ""
        # Reset condition stack unless this sequential chunk clearly continues a nested branch (>1)
        if ev_idx == 0 or not (lines and re.match(r"^[2-9]\d*>", lines[0])):
            cond_stack = []
            governing_actor = None

        for ln in lines:
            level_m = re.match(r"^(\d+)>\s*(.*)$", ln)
            if level_m:
                lvl = int(level_m.group(1))
                content = level_m.group(2).strip()
                while cond_stack and cond_stack[-1][0] >= lvl:
                    cond_stack.pop()
                if re.match(r"^(?:if|else\s+if|for\s+each|for)\b", content, re.IGNORECASE):
                    branch_ents = _dedup_preserve(
                        [
                            e for e in extract_entities(content)
                            if not re.match(r"^measId$", e, re.IGNORECASE)
                        ]
                        + [
                            p for p in extract_parameters(content)
                            if re.match(r"^(?:reportCGI|reportSFTD|useAutonomousGaps|drx-SFTD-NeighMeas)$", p, re.IGNORECASE)
                        ]
                        + re.findall(r"\b(?:E-UTRA|NR)\b", content)
                    )
                    cond_stack.append((lvl, branch_ents))
                    for be in branch_ents:
                        if re.search(r"\b(?:UE|RedCap|entity|gNB|network)\b", be, re.IGNORECASE):
                            governing_actor = be
                            break
            elif not ln.startswith(("-", "*", "•")):
                # Track paragraph-level governing actor like "The UE shall:"
                para_ents = extract_entities(ln)
                if para_ents and re.match(r"^(?:The\s+)?(?:UE|gNB|network|MAC\s+entity|PDCP|RLC)", ln, re.IGNORECASE):
                    governing_actor = para_ents[0]

            inherited_scopes: List[str] = []
            for _, s_ents in cond_stack:
                inherited_scopes.extend(s_ents)

            clean_ln = _STEP_PREFIX_RE.sub("", ln).strip()
            if not clean_ln:
                continue

            sub_segs = [s.strip() for s in _CLAUSE_SPLIT_RE.split(clean_ln) if s.strip()]
            use_header = active_header if ln.startswith(("-", "*", "•")) else ""
            for seg in sub_segs:
                if seg.endswith(":"):
                    active_header = seg[:-1].strip()
                    continue
                b_list, unc = _extract_bindings_from_segment(
                    seg,
                    inherited_header=use_header,
                    scope_entities=inherited_scopes,
                )
                for b in b_list:
                    if b.entity is None and governing_actor:
                        b.entity = governing_actor
                        if b.confidence < DEFAULT_CONFIDENCE_THRESHOLD and b.canonical_value is not None:
                            # Inherited governing actor resolves actorless numeric branch (paper/research_log.md [LOG-12])
                            b.confidence = 0.85
                            b.uncertain_reason = None
                all_bindings.extend(b_list)
                all_uncertainties.extend(unc)

            if not ln.startswith(("-", "*", "•")) and "." in ln and not ln.endswith(":"):
                active_header = ""

    return AttributeExtractionResult(
        text=combined,
        entities=entities,
        parameters=parameters,
        bindings=all_bindings,
        extraction_uncertain=bool(all_bindings) and all(b.confidence < DEFAULT_CONFIDENCE_THRESHOLD for b in all_bindings),
        uncertainty_reasons=list(dict.fromkeys(all_uncertainties)),
    )


# ---------------------------------------------------------------------------
# 4. Relationship Comparison (Mismatch vs. Uncertainty vs. Missing Evidence)
# ---------------------------------------------------------------------------

def _values_compatible(cb: EntityParameterBinding, eb: EntityParameterBinding) -> bool:
    """Checks value/unit/range/symbolic compatibility between claim and evidence bindings."""
    if cb.canonical_dim == "range" or eb.canonical_dim == "range":
        if cb.range_bounds and eb.range_bounds:
            return (
                math.isclose(cb.range_bounds[0], eb.range_bounds[0], rel_tol=1e-4, abs_tol=1e-9)
                and math.isclose(cb.range_bounds[1], eb.range_bounds[1], rel_tol=1e-4, abs_tol=1e-9)
            )
        return False

    if cb.canonical_value is not None and eb.canonical_value is not None:
        cq = {
            "value": float(cb.value) if cb.value is not None else cb.canonical_value,
            "unit": cb.unit or "",
            "canonical_dim": cb.canonical_dim or "unitless",
            "canonical_value": cb.canonical_value,
        }
        eq = {
            "value": float(eb.value) if eb.value is not None else eb.canonical_value,
            "unit": eb.unit or "",
            "canonical_dim": eb.canonical_dim or "unitless",
            "canonical_value": eb.canonical_value,
        }
        return quantities_match(cq, eq)

    if cb.canonical_dim == "symbolic" and eb.canonical_dim == "symbolic" and cb.value and eb.value:
        cv = cb.value.lower()
        ev = eb.value.lower()
        if cv.startswith("actor:") and ev.startswith("actor:"):
            # Both describe actor->verb on parameter; compatible only if actors & verbs align
            _, c_act, c_verb = cv.split(":", 2)
            _, e_act, e_verb = ev.split(":", 2)
            return _entities_compatible(c_act, e_act) and (_content_tokens(c_verb) & _content_tokens(e_verb) != set() or c_verb == e_verb)
        ct = _content_tokens(cv)
        et = _content_tokens(ev)
        if not ct or not et:
            return False
        # Require high overlap of non-stopword tokens (prevents "RRC or SDAP" matching "RLC or MAC")
        return ct.issubset(et) or (len(ct & et) / max(len(ct), len(et)) >= 0.75)

    return False


def _scopes_compatible(cb: EntityParameterBinding, eb: EntityParameterBinding) -> bool:
    """
    If both claim and evidence carry scope qualifiers (e.g. FR1 vs FR2, E-UTRA vs NR,
    12-bit vs 6-bit, RedCap vs non-RedCap, useAutonomousGaps), ensure they belong to
    compatible conditional branches.
    """
    c_set = {s.lower() for s in cb.scope_entities}
    e_set = {s.lower() for s in eb.scope_entities}
    if not c_set and not e_set:
        return True

    # Mutually exclusive frequency range or RAT branches
    for group in ({"fr1", "fr2"}, {"e-utra", "nr"}, {"reportcgi", "reportsftd"}):
        c_grp = c_set & group
        e_grp = e_set & group
        if c_grp and e_grp and c_grp != e_grp:
            return False
        # Qualified claim branch (e.g., FR2) should not collide with an unqualified E-UTRA/other branch
        if c_grp and not e_grp and group == {"fr1", "fr2"}:
            return False

    c_bits = {s for s in c_set if s.endswith("-bit")}
    e_bits = {s for s in e_set if s.endswith("-bit")}
    if c_bits and e_bits and c_bits.isdisjoint(e_bits):
        return False

    c_redcap = any("redcap" in s for s in c_set)
    e_redcap = any("redcap" in s for s in e_set)
    if c_redcap != e_redcap and c_redcap:
        return False
    if "useautonomousgaps" in c_set and "useautonomousgaps" not in e_set:
        return False
    return True


def verify_entity_parameter_binding(
    claim_id: str,
    claim_text: str,
    evidence_texts: Sequence[str],
    confidence_threshold: float = DEFAULT_CONFIDENCE_THRESHOLD,
) -> BindingVerificationResult:
    """
    Compares structured (entity, parameter, value, unit) bindings extracted from
    `claim_text` against `evidence_texts`, cleanly distinguishing:
      - MATCHED
      - MISMATCH (value/unit mismatch, entity misattribution, parameter misattribution)
      - MISSING_EVIDENCE (unmapped/empty evidence or absent entity/parameter)
      - EXTRACTION_UNCERTAIN (ambiguous/low-confidence extraction)
    """
    claim_attr = extract_claim_attributes(claim_text)

    # 1. Missing evidence if nothing was supplied
    non_empty_ev = [e for e in evidence_texts if e and e.strip()]
    if not non_empty_ev:
        return BindingVerificationResult(
            claim_id=claim_id,
            status=BindingStatus.MISSING_EVIDENCE,
            claim_extraction=claim_attr,
            evidence_binding_count=0,
            comparisons=[],
            flags=["missing_evidence"],
            summary="No mapped evidence passages were supplied for binding verification.",
        )

    # 2. Check if claim-level extraction itself failed/uncertain
    if claim_attr.extraction_uncertain or not claim_attr.bindings:
        return BindingVerificationResult(
            claim_id=claim_id,
            status=BindingStatus.EXTRACTION_UNCERTAIN,
            claim_extraction=claim_attr,
            evidence_binding_count=0,
            comparisons=[],
            flags=["extraction_uncertain"],
            summary=f"Claim attribute extraction uncertain: {', '.join(claim_attr.uncertainty_reasons) or 'no structured binding'}.",
        )

    ev_attr = extract_evidence_attributes(non_empty_ev)
    combined_ev_lower = ev_attr.text.lower()

    comparisons: List[BindingComparisonDetail] = []

    for cb in claim_attr.bindings:
        if cb.confidence < confidence_threshold:
            comparisons.append(
                BindingComparisonDetail(
                    claim_binding=cb,
                    status=BindingStatus.EXTRACTION_UNCERTAIN,
                    reason=cb.uncertain_reason or f"Extraction confidence {cb.confidence:.2f} below threshold {confidence_threshold:.2f}.",
                )
            )
            continue

        # Check explicit 3GPP parameter/timer/IE identifier presence in mapped evidence
        explicit_claim_ids = [
            p for p in extract_parameters(cb.source_span or claim_text)
            if p.lower() not in {"epre", "sn"}
        ]
        missing_ids = [pid for pid in explicit_claim_ids if pid.lower() not in combined_ev_lower]
        if missing_ids:
            comparisons.append(
                BindingComparisonDetail(
                    claim_binding=cb,
                    status=BindingStatus.MISSING_EVIDENCE,
                    reason=f"Claim parameter identifier(s) not present in mapped evidence: {', '.join(missing_ids)}.",
                )
            )
            continue

        # Candidate evidence bindings matching parameter and/or entity
        confident_ev_bindings = [eb for eb in ev_attr.bindings if eb.confidence >= confidence_threshold]

        # Exact triple match: compatible entity + compatible parameter + compatible scope + compatible value
        exact_matches = [
            eb for eb in confident_ev_bindings
            if _entities_compatible(cb.entity, eb.entity)
            and _parameters_compatible(cb.parameter, eb.parameter)
            and _scopes_compatible(cb, eb)
            and _values_compatible(cb, eb)
        ]
        if exact_matches:
            comparisons.append(
                BindingComparisonDetail(
                    claim_binding=cb,
                    status=BindingStatus.MATCHED,
                    matched_evidence_binding=exact_matches[0],
                    reason="Entity, parameter, scope, and value/relation align with evidence.",
                )
            )
            continue

        # Look for clear relational conflicts among confident evidence bindings
        # Case A: Same entity + same parameter (+ compatible scope), DIFFERENT value or unit
        same_ep_conflicts = [
            eb for eb in confident_ev_bindings
            if _entities_compatible(cb.entity, eb.entity)
            and _parameters_compatible(cb.parameter, eb.parameter)
            and _scopes_compatible(cb, eb)
            and not _values_compatible(cb, eb)
        ]
        # Ignore harmless mismatch if evidence also has a symbolic actor entry lacking a numeric value when claim has a number
        same_ep_value_conflicts = [
            eb for eb in same_ep_conflicts
            if (cb.canonical_value is not None and eb.canonical_value is not None)
            or (cb.range_bounds is not None and eb.range_bounds is not None)
            or (cb.canonical_dim == "symbolic" and eb.canonical_dim == "symbolic")
        ]
        if same_ep_value_conflicts:
            ev_b = same_ep_value_conflicts[0]
            comparisons.append(
                BindingComparisonDetail(
                    claim_binding=cb,
                    status=BindingStatus.MISMATCH,
                    mismatch_type="value_or_unit_mismatch",
                    conflicting_evidence_binding=ev_b,
                    reason=(
                        f"For entity={cb.entity!r}, parameter={cb.parameter!r}: "
                        f"claim states {cb.value!r} {cb.unit or ''}, "
                        f"evidence binds {ev_b.value!r} {ev_b.unit or ''}."
                    ).strip(),
                )
            )
            continue

        # Case B: Same parameter (+ same value/relation), DIFFERENT entity (entity swap / misattribution!)
        same_pv_diff_entity = [
            eb for eb in confident_ev_bindings
            if _parameters_compatible(cb.parameter, eb.parameter)
            and _values_compatible(cb, eb)
            and not _entities_compatible(cb.entity, eb.entity)
        ]
        # Also catch directional symbolic swaps ("UE determines downlink transmit EPRE" vs "gNB determines...")
        if not same_pv_diff_entity and cb.canonical_dim == "symbolic" and cb.value and cb.value.startswith("actor:"):
            same_pv_diff_entity = [
                eb for eb in confident_ev_bindings
                if _parameters_compatible(cb.parameter, eb.parameter)
                and eb.canonical_dim == "symbolic"
                and eb.value and eb.value.startswith("actor:")
                and not _entities_compatible(cb.entity, eb.entity)
            ]
        if same_pv_diff_entity:
            ev_b = same_pv_diff_entity[0]
            comparisons.append(
                BindingComparisonDetail(
                    claim_binding=cb,
                    status=BindingStatus.MISMATCH,
                    mismatch_type="entity_mismatch",
                    conflicting_evidence_binding=ev_b,
                    reason=(
                        f"Entity misattribution for parameter={cb.parameter!r}: "
                        f"claim attributes to {cb.entity!r}, evidence attributes to {ev_b.entity!r}."
                    ),
                )
            )
            continue

        # Case C: Same entity + same numeric value, DIFFERENT parameter (parameter swap!)
        same_ev_diff_param = [
            eb for eb in confident_ev_bindings
            if _entities_compatible(cb.entity, eb.entity)
            and _values_compatible(cb, eb)
            and cb.parameter and eb.parameter
            and not _parameters_compatible(cb.parameter, eb.parameter)
            and cb.canonical_value is not None
        ]
        if same_ev_diff_param:
            ev_b = same_ev_diff_param[0]
            comparisons.append(
                BindingComparisonDetail(
                    claim_binding=cb,
                    status=BindingStatus.MISMATCH,
                    mismatch_type="parameter_mismatch",
                    conflicting_evidence_binding=ev_b,
                    reason=(
                        f"Parameter swap for entity={cb.entity!r}, value={cb.value!r} {cb.unit or ''}: "
                        f"claim names parameter={cb.parameter!r}, evidence binds it to {ev_b.parameter!r}."
                    ),
                )
            )
            continue

        # Case D: Did evidence extraction encounter uncertainty on relevant sentences, or is the claim concept missing?
        relevant_ev_uncertain = any(
            (_entities_compatible(cb.entity, eb.entity) or _parameters_compatible(cb.parameter, eb.parameter))
            for eb in ev_attr.bindings
            if eb.confidence < confidence_threshold
        )
        if relevant_ev_uncertain or ev_attr.extraction_uncertain:
            comparisons.append(
                BindingComparisonDetail(
                    claim_binding=cb,
                    status=BindingStatus.EXTRACTION_UNCERTAIN,
                    reason="Evidence binding on matching entity/parameter was ambiguous or incomplete.",
                )
            )
        else:
            comparisons.append(
                BindingComparisonDetail(
                    claim_binding=cb,
                    status=BindingStatus.MISSING_EVIDENCE,
                    reason=f"No evidence binding found establishing entity={cb.entity!r}, parameter={cb.parameter!r}.",
                )
            )

    # Aggregate verdict: MISMATCH > MISSING_EVIDENCE > EXTRACTION_UNCERTAIN > MATCHED
    statuses = [c.status for c in comparisons]
    flags: List[str] = []
    if BindingStatus.MISMATCH in statuses:
        overall = BindingStatus.MISMATCH
        for c in comparisons:
            if c.status == BindingStatus.MISMATCH and c.mismatch_type:
                flags.append(c.mismatch_type)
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
        summary = "All extracted entity-parameter-value bindings match mapped evidence."

    return BindingVerificationResult(
        claim_id=claim_id,
        status=overall,
        claim_extraction=claim_attr,
        evidence_binding_count=len(ev_attr.bindings),
        comparisons=comparisons,
        flags=list(dict.fromkeys(flags)),
        summary=summary,
    )
