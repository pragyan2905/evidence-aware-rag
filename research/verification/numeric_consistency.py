"""
Numeric Value, Unit, Range, and Inequality Boundary Consistency Verifier (Verifier Step 2).

Extends numerical verification beyond simple occurrence/equality matching while leaving
`research/verification/numeric_check.py` intact as the E1 baseline.

Capabilities:
  1. Equivalent unit conversions via canonical physical dimensions (reusing `numeric_check.normalize_unit`).
  2. Incompatible physical dimension & dropped-unit detection (e.g., ms vs MHz, dB vs dBm, bits vs bytes).
  3. Numeric ranges and inclusive/exclusive boundary checks (`[a, b]`, `(a, b]`, `from a to b`, `between a and b`).
  4. Inequality operators (`>`, `>=`, `<`, `<=`) and English lexical equivalents (`exceeds`, `does not exceed`,
     `at least`, `at most`, `up to`, `no larger than`, `strictly less than`).
  5. Maximum / minimum / exact-value role distinctions (`maximum of 16` != `exactly 16` != `minimum of 16`).
  6. Entity-, parameter-, and condition-bound numeric comparisons (reusing `attribute_extractor` scope helpers).
  7. Extraction uncertainty on unparseable/symbolic math expressions (e.g., `6+Y`, `CEIL(...)`, stripped equations,
     algebraic variable bounds like `TX_Next_Ack <= SN < TX_Next_Ack + AM_Window_Size`).
"""

import math
import re
from typing import Dict, List, Optional, Sequence, Tuple

from research.verification.attribute_extractor import (
    _entities_compatible,
    _extract_descriptive_parameter,
    _extract_primary_subject_entity,
    _parameters_compatible,
    _scopes_compatible,
    extract_entities,
    extract_parameters,
)
from research.verification.numeric_check import (
    _UNIT_PATTERN,
    mask_non_measurement_ids,
    normalize_unit,
)
from research.verification.schemas import (
    BindingStatus,
    NumericComparisonDetail,
    NumericConstraint,
    NumericConstraintKind,
    NumericRole,
    NumericVerificationResult,
)

# Signed number pattern: negative sign only if preceded by boundary/space/comparator/open bracket
_NUM_UNIT_RE = re.compile(
    rf"(?<![A-Za-z0-9_.])(-?\d+(?:\.\d+)?)\s*({_UNIT_PATTERN})(?![A-Za-z0-9_])",
    re.IGNORECASE,
)
_UNITLESS_SIGNED_RE = re.compile(
    r"(?<![A-Za-z0-9_.])(-?\d+(?:\.\d+)?)(?![A-Za-z0-9_]|\.\d)"
)

# Interval notations:
# 1) Bracketed mathematical intervals: [0, 4095], (0, 100], [-8 dB, 8 dB], [0, 100) ms
_BRACKET_INTERVAL_RE = re.compile(
    rf"([\[\(])\s*(-?\d+(?:\.\d+)?)(?:\s*({_UNIT_PATTERN}))?\s*[,;]\s*"
    rf"(-?\d+(?:\.\d+)?)(?:\s*({_UNIT_PATTERN}))?\s*([\]\)])(?:\s*({_UNIT_PATTERN}))?",
    re.IGNORECASE,
)
# 2) Double inequality chains: 0 <= X <= 4095, 10 < value <= 20 ms
_CHAIN_INEQ_RE = re.compile(
    rf"(?<![A-Za-z0-9_.])(-?\d+(?:\.\d+)?)(?:\s*({_UNIT_PATTERN}))?\s*(<=|>=|<|>|≤|≥)\s*"
    rf"[A-Za-z][A-Za-z0-9_ -]{{0,30}}?\s*(<=|>=|<|>|≤|≥)\s*"
    rf"(-?\d+(?:\.\d+)?)(?:\s*({_UNIT_PATTERN}))?",
    re.IGNORECASE,
)
# 3) Lexical ranges: "from 0 to 4095", "between -8 dB and 8 dB", "within -8 dB and 8 dB", "0..4095"
# Allows optional strict/exclusive modifiers around bounds
_LEXICAL_RANGE_RE = re.compile(
    rf"\b(?:(strictly)\s+)?(?:from|between|within)\s+"
    rf"(-?\d+(?:\.\d+)?)(?:\s*({_UNIT_PATTERN}))?\s*(?:\((exclusive|inclusive)\)\s*)?"
    rf"(?:to|and|\.\.)\s*(?:up\s+to\s+(?:but\s+)?)?(?:(below|excluding|less\s+than)\s+)?"
    rf"(-?\d+(?:\.\d+)?)(?:\s*({_UNIT_PATTERN}))?(?:\s*\((exclusive|inclusive)\))?",
    re.IGNORECASE,
)
_PLAIN_RANGE_RE = re.compile(
    rf"(?<![A-Za-z0-9_.])(-?\d+(?:\.\d+)?)(?:\s*({_UNIT_PATTERN}))?\s*(?:\.\.|to)\s*"
    rf"(-?\d+(?:\.\d+)?)(?:\s*({_UNIT_PATTERN}))?(?![A-Za-z0-9_.])",
    re.IGNORECASE,
)

# Inequality / extremum patterns ordered longest & negated-first so "does not exceed"
# is never misparsed as "exceed". Initial heuristic cue inventory; see paper/research_log.md [LOG-14].
_INEQ_CUES: List[Tuple[re.Pattern, NumericConstraintKind, NumericRole, bool]] = [
    # <= cues (upper bound, inclusive)
    (
        re.compile(
            r"\b(?:does\s+not\s+exceed|do\s+not\s+exceed|shall\s+not\s+exceed|not\s+exceed(?:ing)?|"
            r"no\s+more\s+than|not\s+more\s+than|no\s+larger\s+than|not\s+larger\s+than|"
            r"no\s+greater\s+than|not\s+greater\s+than|at\s+most|up\s+to|"
            r"less\s+than\s+or\s+equal\s+to|smaller\s+than\s+or\s+equal\s+to)\b|<=|≤",
            re.IGNORECASE,
        ),
        NumericConstraintKind.UPPER_BOUND,
        NumericRole.MAXIMUM,
        True,
    ),
    (
        re.compile(
            r"\bmaximum(?:\s+(?:supported|number|size|length|value|of))?(?:\s+(?:of|is|=))?\b",
            re.IGNORECASE,
        ),
        NumericConstraintKind.UPPER_BOUND,
        NumericRole.MAXIMUM,
        True,
    ),
    # >= cues (lower bound, inclusive)
    (
        re.compile(
            r"\b(?:at\s+least|no\s+less\s+than|not\s+less\s+than|no\s+fewer\s+than|"
            r"not\s+fewer\s+than|no\s+smaller\s+than|greater\s+than\s+or\s+equal\s+to|"
            r"larger\s+than\s+or\s+equal\s+to)\b|>=|≥",
            re.IGNORECASE,
        ),
        NumericConstraintKind.LOWER_BOUND,
        NumericRole.MINIMUM,
        True,
    ),
    (
        re.compile(
            r"\bminimum(?:\s+(?:supported|number|size|length|value|of))?(?:\s+(?:of|is|=))?\b",
            re.IGNORECASE,
        ),
        NumericConstraintKind.LOWER_BOUND,
        NumericRole.MINIMUM,
        True,
    ),
    # > cues (lower bound, exclusive)
    (
        re.compile(
            r"\b(?:strictly\s+(?:greater|more|larger)\s+than|strictly\s+exceeds?|"
            r"greater\s+than|more\s+than|larger\s+than|exceeds?|exceeding|above|beyond)\b|"
            r"(?<![<>!=])>(?!=)",
            re.IGNORECASE,
        ),
        NumericConstraintKind.LOWER_BOUND,
        NumericRole.STRICT_LOWER,
        False,
    ),
    # < cues (upper bound, exclusive)
    (
        re.compile(
            r"\b(?:strictly\s+(?:less|fewer|smaller)\s+than|"
            r"less\s+than|fewer\s+than|smaller\s+than|strictly\s+below|below|under)\b|"
            r"(?<![<>!=])<(?!=)",
            re.IGNORECASE,
        ),
        NumericConstraintKind.UPPER_BOUND,
        NumericRole.STRICT_UPPER,
        False,
    ),
]

_EXACT_CUE_RE = re.compile(
    r"\b(?:exactly|exact|precisely|fixed\s+(?:at|to|(?:exact\s+)?size\s*(?:of)?)|equal\s+to|equals)\b",
    re.IGNORECASE,
)

# General 3GPP non-measurement identifiers not masked in baseline numeric_check.py
_EXTRA_NON_MEAS_MASK_RE = re.compile(
    r"(?:\bNOTE\s+\d+(?:[a-z])?\s*:|"
    r"\[\d+(?:\.\d+)+\s+[^\]]+\]|"
    r"\b\d+(?:\.\d+)+-\d+[a-z]?\b|"
    r"\b\d+\s+Rx\s+branch(?:es)?\b|"
    r"\b\d+[-\s]+bits?\s+SN\b)",
    re.IGNORECASE,
)

# Mathematical / DOCX extraction uncertainty cues
_ALGEBRAIC_INEQ_RE = re.compile(
    r"(?:[A-Za-z_][A-Za-z0-9_]*\s*(?:<=|>=|<|>)\s*[A-Za-z_][A-Za-z0-9_]*|"
    r"(?:<=|>=|<|>)\s*[A-Za-z_][A-Za-z0-9_]+(?:\s*[+\-*/]\s*[A-Za-z0-9_]+)*)"
)
_FORMULA_EXPR_RE = re.compile(
    r"(?:\bCEIL\s*\(|\bFLOOR\s*\(|\d+\s*\+\s*[A-Za-z]\b|\b[A-Za-z]\s*\+\s*\d+\b|"
    r"\d+\s*[*×/]\s*[A-Za-z]\b|2\s*\[\s*[A-Za-z0-9_-]+\s*\])",
    re.IGNORECASE,
)
_STRIPPED_MATH_RE = re.compile(
    r"\b(?:is|are|as|of|where|with|from|to|than|equal\s+to)\s{2,}"
    r"(?:consecutive|is|are|of|in|by|and|when|for|symbols?|bits?|subcarriers?)\b"
)
_DANGLING_OP_RE = re.compile(r"(?:<=|>=|<|>|≤|≥|=)\s*(?:$|[.,;:\)])")

_CLAUSE_SPLIT_RE = re.compile(r"(?:[;\n]|(?<!\d)\.(?!\d))")
_STEP_PREFIX_RE = re.compile(r"^\s*(?:(?:\d+>)|(?:[-*•]))\s*")


def _mask_all_non_measurement(text: str) -> str:
    """Masks extra 3GPP structural markers (NOTE k:, [4.3 Title], Figure X.Y-Z, N-bit SN, N Rx branch) BEFORE baseline IDs."""
    pre_masked = _EXTRA_NON_MEAS_MASK_RE.sub(lambda m: " " * len(m.group(0)), text)
    return mask_non_measurement_ids(pre_masked)
def _canonicalize_val(raw_val: float, raw_unit: Optional[str]) -> Tuple[str, float, Optional[str]]:
    if not raw_unit:
        return "unitless", float(raw_val), None
    norm = normalize_unit(raw_unit)
    if norm is None:
        return "unitless", float(raw_val), raw_unit.lower()
    dim, mult = norm
    return dim, float(raw_val) * mult, raw_unit.lower()


def _detect_math_uncertainty(masked_norm: str, raw_seg: str = "") -> Optional[str]:
    """Detects malformed, symbolic/algebraic, or equation-stripped math segments."""
    if raw_seg and _STRIPPED_MATH_RE.search(raw_seg):
        return "stripped_equation_gap"
    if _STRIPPED_MATH_RE.search(masked_norm):
        return "stripped_equation_gap"
    # Mask numeric chained inequalities like "0 <= SN <= 4095" so they aren't misread as symbolic bounds
    without_num_chains = _CHAIN_INEQ_RE.sub(" ", masked_norm)
    if _ALGEBRAIC_INEQ_RE.search(without_num_chains):
        return "symbolic_algebraic_inequality"
    if _FORMULA_EXPR_RE.search(without_num_chains):
        return "symbolic_arithmetic_formula"
    if _DANGLING_OP_RE.search(without_num_chains):
        return "dangling_comparison_operator"
    return None


def _extract_quantities_with_units(masked_seg: str) -> List[Dict[str, object]]:
    """Extracts unitized and unitless numeric quantities, filtering embedded actor/SN counts."""
    quantities: List[Dict[str, object]] = []
    occupied: List[Tuple[int, int]] = []

    for m in _NUM_UNIT_RE.finditer(masked_seg):
        val = float(m.group(1))
        unit = m.group(2)
        dim, cval, u_low = _canonicalize_val(val, unit)
        occupied.append(m.span())
        quantities.append({
            "raw": m.group(0).strip(),
            "value": val,
            "unit": u_low,
            "canonical_dim": dim,
            "canonical_value": cval,
            "span": m.span(),
        })

    for m in _UNITLESS_SIGNED_RE.finditer(masked_seg):
        s, e = m.span()
        if any(os_ <= s and e <= oe for os_, oe in occupied):
            continue
        # Avoid treating hyphen in "0-4095" or "2-9" or "2-1" as a negative second bound
        val_str = m.group(1)
        if val_str.startswith("-") and s > 0 and masked_seg[s - 1].isalnum():
            val_str = val_str[1:]
            s += 1
        val = float(val_str)
        quantities.append({
            "raw": val_str,
            "value": val,
            "unit": None,
            "canonical_dim": "unitless",
            "canonical_value": val,
            "span": (s, e),
        })

    quantities.sort(key=lambda q: int(q["span"][0]))
    # Skip non-measurement embedded counts like "1 Rx branch" when paired with measurement values
    if len(quantities) > 1:
        filtered = [
            q for q in quantities
            if not re.search(rf"\b{re.escape(str(q['raw']))}\s+(?:Rx|bit(?:s)?\s+SN)\b", masked_seg, re.IGNORECASE)
        ]
        if filtered:
            quantities = filtered
    return quantities


def _parse_segment_constraints(
    seg: str,
    inherited_header: str = "",
    scope_entities: Optional[Sequence[str]] = None,
    governing_actor: Optional[str] = None,
) -> List[NumericConstraint]:
    """
    Extracts NumericConstraint objects from a single clause/sentence segment,
    identifying intervals, inequalities, exact values, entities, parameters, and uncertainty.
    """
    clean_seg = re.sub(r"\s+", " ", seg).strip()
    if not clean_seg:
        return []

    local_entities = extract_entities(clean_seg)
    header_entities = extract_entities(inherited_header) if inherited_header else []
    subject_entity = _extract_primary_subject_entity(clean_seg, local_entities or header_entities) or governing_actor
    scopes = list(dict.fromkeys(list(scope_entities or []) + [
        e for e in local_entities
        if re.match(r"^(?:FR[12](?:-[12])?|E-UTRA|NR|AM|UM|TM|RedCap\s+UE.*)$", e, re.IGNORECASE)
    ] + [
        p for p in extract_parameters(clean_seg)
        if re.match(r"^(?:reportCGI|reportSFTD|useAutonomousGaps|drx-SFTD-NeighMeas)$", p, re.IGNORECASE)
    ]))

    param = _extract_descriptive_parameter(clean_seg, local_entities or header_entities, [])
    if not param and inherited_header:
        param = _extract_descriptive_parameter(inherited_header, header_entities, [])

    masked = _mask_all_non_measurement(clean_seg)

    # Check mathematical uncertainty first (checking raw_seg before collapsing double spaces from stripped DOCX equations)
    unc_reason = _detect_math_uncertainty(masked, raw_seg=seg.strip())
    if unc_reason:
        return [
            NumericConstraint(
                entity=subject_entity,
                scope_entities=scopes,
                parameter=param,
                kind=NumericConstraintKind.UNCERTAIN,
                role=NumericRole.UNSPECIFIED,
                raw_expression=clean_seg,
                source_span=clean_seg,
                confidence=0.25,
                uncertain_reason=unc_reason,
            )
        ]

    constraints: List[NumericConstraint] = []
    occupied_spans: List[Tuple[int, int]] = []

    def _add_interval_constraint(
        lo: float,
        u1: Optional[str],
        lo_inc: bool,
        hi: float,
        u2: Optional[str],
        hi_inc: bool,
        span: Tuple[int, int],
        extra_scopes: Sequence[str] = (),
    ) -> None:
        # Inherit common trailing unit across both bounds when omitted on the first bound (e.g. "0 to 10 ms")
        eff_u1 = u1 or u2
        eff_u2 = u2 or u1
        dim1, clo, unit1 = _canonicalize_val(lo, eff_u1)
        dim2, chi, unit2 = _canonicalize_val(hi, eff_u2)
        if dim1 != dim2:
            constraints.append(
                NumericConstraint(
                    entity=subject_entity,
                    scope_entities=list(dict.fromkeys(scopes + list(extra_scopes))),
                    parameter=param,
                    kind=NumericConstraintKind.UNCERTAIN,
                    role=NumericRole.RANGE,
                    raw_expression=masked[span[0]:span[1]].strip(),
                    source_span=clean_seg,
                    confidence=0.2,
                    uncertain_reason=f"inconsistent_interval_units:{dim1}_vs_{dim2}",
                )
            )
            return
        low_v, high_v = (clo, chi) if clo <= chi else (chi, clo)
        l_inc, h_inc = (lo_inc, hi_inc) if clo <= chi else (hi_inc, lo_inc)
        constraints.append(
            NumericConstraint(
                entity=subject_entity,
                scope_entities=list(dict.fromkeys(scopes + list(extra_scopes))),
                parameter=param,
                kind=NumericConstraintKind.RANGE,
                role=NumericRole.RANGE,
                lower=low_v,
                lower_inclusive=l_inc,
                upper=high_v,
                upper_inclusive=h_inc,
                unit=unit2 or unit1,
                canonical_dim=dim1,
                raw_expression=clean_seg[span[0]:span[1]] if span[1] <= len(clean_seg) else clean_seg,
                source_span=clean_seg,
                confidence=0.9,
            )
        )

    # 1. Bracketed intervals: [0, 4095], (0, 100], [-8 dB, 8 dB]
    for m in _BRACKET_INTERVAL_RE.finditer(masked):
        occupied_spans.append(m.span())
        lo_inc = m.group(1) == "["
        hi_inc = m.group(6) == "]"
        u1 = m.group(3) or m.group(7)
        u2 = m.group(5) or m.group(7) or m.group(3)
        _add_interval_constraint(float(m.group(2)), u1, lo_inc, float(m.group(4)), u2, hi_inc, m.span())

    # 2. Chained inequalities: 0 <= SN <= 4095
    for m in _CHAIN_INEQ_RE.finditer(masked):
        if any(os_ <= m.start() and m.end() <= oe for os_, oe in occupied_spans):
            continue
        occupied_spans.append(m.span())
        op1, op2 = m.group(3), m.group(4)
        lo_val, hi_val = float(m.group(1)), float(m.group(5))
        if op1 in ("<=", "≤", "<") and op2 in ("<=", "≤", "<"):
            _add_interval_constraint(
                lo_val, m.group(2), op1 in ("<=", "≤"),
                hi_val, m.group(6), op2 in ("<=", "≤"),
                m.span(),
            )
        elif op1 in (">=", "≥", ">") and op2 in (">=", "≥", ">"):
            # Descending form: 4095 >= SN > 0
            _add_interval_constraint(
                hi_val, m.group(6), op2 in (">=", "≥"),
                lo_val, m.group(2), op1 in (">=", "≥"),
                m.span(),
            )

    # 3. Lexical ranges: "from 0 to 4095", "strictly between 0 and 100", "between -8 dB and 8 dB"
    lex_matches = list(_LEXICAL_RANGE_RE.finditer(masked))
    for idx_r, m in enumerate(lex_matches):
        if any(os_ <= m.start() and m.end() <= oe for os_, oe in occupied_spans):
            continue
        occupied_spans.append(m.span())
        strict_between = bool(m.group(1))
        lo_mod = (m.group(4) or "").lower()
        hi_mod_pre = (m.group(5) or "").lower()
        hi_mod_post = (m.group(8) or "").lower()
        lo_inc = not strict_between and lo_mod != "exclusive"
        hi_inc = not strict_between and not hi_mod_pre and hi_mod_post != "exclusive"
        # Capture trailing bit-length qualifier if present (e.g., "for 12 bit SN")
        seg_after = masked[m.end():lex_matches[idx_r + 1].start() if idx_r + 1 < len(lex_matches) else len(masked)]
        extra: List[str] = []
        bit_m = re.search(r"\bfor\s+(?:an?\s+)?(\d+)[- ]bit\b", seg_after, re.IGNORECASE)
        if bit_m:
            extra.append(f"{bit_m.group(1)}-bit")
        else:
            bit_all = re.search(r"\bfor\s+(?:an?\s+)?(\d+)[- ]bit\b", masked, re.IGNORECASE)
            if bit_all and len(lex_matches) == 1:
                extra.append(f"{bit_all.group(1)}-bit")
        _add_interval_constraint(float(m.group(2)), m.group(3), lo_inc, float(m.group(6)), m.group(7), hi_inc, m.span(), extra)

    # 4. Plain "a to b" or "a..b" if not already captured
    for m in _PLAIN_RANGE_RE.finditer(masked):
        if any(not (m.end() <= os_ or m.start() >= oe) for os_, oe in occupied_spans):
            continue
        occupied_spans.append(m.span())
        _add_interval_constraint(float(m.group(1)), m.group(2), True, float(m.group(3)), m.group(4), True, m.span())

    # 5. Standalone quantities paired with inequality / extremum / exact operators
    quantities = _extract_quantities_with_units(masked)
    explicit_local_params = [p for p in extract_parameters(clean_seg) if p.lower() not in {"epre", "sn"}]
    # Separate conditional filter fields (e.g. measId, reportType) from actual measured target timers/parameters
    _COND_FIELD_RE = re.compile(r"^(?:measId(?:ToAddModList|List)?|reportType|reportCGI|reportSFTD|measObject|useAutonomousGaps)$", re.IGNORECASE)
    target_params = [p for p in explicit_local_params if not _COND_FIELD_RE.match(p)]

    for q in quantities:
        qs, qe = q["span"]
        if any(os_ <= qs and qe <= oe for os_, oe in occupied_spans):
            continue

        # Nearest explicit target parameter (timers/constants prioritized over loop/condition fields)
        q_mid = (qs + qe) / 2.0
        chosen_param = param
        if chosen_param and _COND_FIELD_RE.match(chosen_param) and target_params:
            chosen_param = target_params[0]
        if len(target_params) >= 1:
            if len(target_params) == 1 and (not chosen_param or _COND_FIELD_RE.match(chosen_param)):
                chosen_param = target_params[0]
            elif len(target_params) > 1:
                best_p, best_d = None, float("inf")
                for p_tok in target_params:
                    for pm in re.finditer(re.escape(p_tok), clean_seg, re.IGNORECASE):
                        d = abs(q_mid - (pm.start() + pm.end()) / 2.0)
                        if d < best_d:
                            best_d, best_p = d, p_tok
                if best_p:
                    chosen_param = best_p

        chosen_ent = subject_entity
        if len(local_entities) > 1:
            best_e, best_ed = None, float("inf")
            for ent in local_entities:
                for em in re.finditer(re.escape(ent), clean_seg, re.IGNORECASE):
                    d = abs(q_mid - (em.start() + em.end()) / 2.0)
                    if d < best_ed:
                        best_ed, best_e = d, ent
            if best_e and not re.match(r"^(?:UE|gNB|network|PBCH|SSS|DM-?RS)$", best_e, re.IGNORECASE):
                chosen_ent = best_e

        # Check left context (stopping at ':' or previous consumed quantity) for inequality vs exact cues
        last_prev = max((oe for _, oe in occupied_spans if oe <= qs), default=max(0, qs - 90))
        colon_pos = masked.rfind(":", last_prev, qs)
        if colon_pos != -1:
            last_prev = colon_pos + 1
        local_prefix = masked[last_prev:qs]
        prefix_window = masked[max(0, qs - 90):qs]

        matched_kind = NumericConstraintKind.EXACT
        matched_role = NumericRole.UNSPECIFIED
        inclusive = True

        # Find the closest inequality cue and closest exact cue; closest explicit operator to the number wins
        best_cue = None
        best_cue_end = -1
        for cue_re, c_kind, c_role, c_inc in _INEQ_CUES:
            for cm in cue_re.finditer(local_prefix):
                if cm.end() > best_cue_end:
                    best_cue_end = cm.end()
                    best_cue = (c_kind, c_role, c_inc)

        exact_end = -1
        for em in _EXACT_CUE_RE.finditer(local_prefix):
            if em.end() > exact_end:
                exact_end = em.end()

        # Check immediate suffix for "or more" / "or less" / "or greater"
        local_suffix = masked[qe:min(len(masked), qe + 20)]
        if re.match(r"^\s*(?:or\s+more|or\s+greater|or\s+higher|and\s+above)\b", local_suffix, re.IGNORECASE):
            best_cue = (NumericConstraintKind.LOWER_BOUND, NumericRole.MINIMUM, True)
            best_cue_end = qs + 10
        elif re.match(r"^\s*(?:or\s+less|or\s+fewer|or\s+lower|and\s+below)\b", local_suffix, re.IGNORECASE):
            best_cue = (NumericConstraintKind.UPPER_BOUND, NumericRole.MAXIMUM, True)
            best_cue_end = qs + 10

        if exact_end > best_cue_end and exact_end != -1:
            matched_kind = NumericConstraintKind.EXACT
            matched_role = NumericRole.EXACT
        elif best_cue is not None:
            matched_kind, matched_role, inclusive = best_cue
        elif re.search(r"\b(?:is|are|set\s+to|assumed|equals?)\b", prefix_window, re.IGNORECASE):
            matched_role = NumericRole.EXACT

        cval = float(q["canonical_value"])
        cdim = str(q["canonical_dim"])
        cunit = q["unit"]

        if matched_kind == NumericConstraintKind.EXACT:
            constraints.append(
                NumericConstraint(
                    entity=chosen_ent,
                    scope_entities=scopes,
                    parameter=chosen_param,
                    kind=NumericConstraintKind.EXACT,
                    role=matched_role,
                    lower=cval,
                    lower_inclusive=True,
                    upper=cval,
                    upper_inclusive=True,
                    unit=str(cunit) if cunit else None,
                    canonical_dim=cdim,
                    raw_expression=str(q["raw"]),
                    source_span=clean_seg,
                    confidence=0.9,
                )
            )
        elif matched_kind == NumericConstraintKind.LOWER_BOUND:
            constraints.append(
                NumericConstraint(
                    entity=chosen_ent,
                    scope_entities=scopes,
                    parameter=chosen_param,
                    kind=NumericConstraintKind.LOWER_BOUND,
                    role=matched_role,
                    lower=cval,
                    lower_inclusive=inclusive,
                    upper=None,
                    upper_inclusive=False,
                    unit=str(cunit) if cunit else None,
                    canonical_dim=cdim,
                    raw_expression=f"{'>=' if inclusive else '>'} {q['raw']}",
                    source_span=clean_seg,
                    confidence=0.9,
                )
            )
        elif matched_kind == NumericConstraintKind.UPPER_BOUND:
            constraints.append(
                NumericConstraint(
                    entity=chosen_ent,
                    scope_entities=scopes,
                    parameter=chosen_param,
                    kind=NumericConstraintKind.UPPER_BOUND,
                    role=matched_role,
                    lower=None,
                    lower_inclusive=False,
                    upper=cval,
                    upper_inclusive=inclusive,
                    unit=str(cunit) if cunit else None,
                    canonical_dim=cdim,
                    raw_expression=f"{'<=' if inclusive else '<'} {q['raw']}",
                    source_span=clean_seg,
                    confidence=0.9,
                )
            )

    return constraints


def extract_numeric_constraints(text: str, is_evidence: bool = False) -> List[NumericConstraint]:
    """
    Extracts structured NumericConstraint objects from a claim or multi-line evidence passage.
    Tracks list headers and `1>..7>` nested conditional scopes for evidence passages.
    """
    if not is_evidence:
        out: List[NumericConstraint] = []
        for seg in _CLAUSE_SPLIT_RE.split(text):
            out.extend(_parse_segment_constraints(seg))
        return out

    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    active_header = ""
    cond_stack: List[Tuple[int, List[str]]] = []
    governing_actor: Optional[str] = None
    out: List[NumericConstraint] = []

    for ln in lines:
        level_m = re.match(r"^(\d+)>\s*(.*)$", ln)
        if level_m:
            lvl = int(level_m.group(1))
            content = level_m.group(2).strip()
            while cond_stack and cond_stack[-1][0] >= lvl:
                cond_stack.pop()
            if re.match(r"^(?:if|else\s+if|for\s+each|for)\b", content, re.IGNORECASE):
                branch_ents = list(dict.fromkeys(
                    [e for e in extract_entities(content) if not re.match(r"^measId$", e, re.IGNORECASE)]
                    + [p for p in extract_parameters(content) if re.match(r"^(?:reportCGI|reportSFTD|useAutonomousGaps|drx-SFTD-NeighMeas)$", p, re.IGNORECASE)]
                    + re.findall(r"\b(?:E-UTRA|NR)\b", content)
                ))
                cond_stack.append((lvl, branch_ents))
                for be in branch_ents:
                    if re.search(r"\b(?:UE|RedCap|entity|gNB|network)\b", be, re.IGNORECASE):
                        governing_actor = be
                        break
        elif not ln.startswith(("-", "*", "•")):
            para_ents = extract_entities(ln)
            if para_ents and re.match(r"^(?:The\s+)?(?:UE|gNB|network|MAC\s+entity|PDCP|RLC)", ln, re.IGNORECASE):
                governing_actor = para_ents[0]

        inherited_scopes = [e for _, s_ents in cond_stack for e in s_ents]
        clean_ln = _STEP_PREFIX_RE.sub("", ln).strip()
        if not clean_ln:
            continue

        use_header = active_header if ln.startswith(("-", "*", "•")) else ""
        for seg in _CLAUSE_SPLIT_RE.split(clean_ln):
            seg = seg.strip()
            if not seg:
                continue
            if seg.endswith(":"):
                active_header = seg[:-1].strip()
                continue
            out.extend(
                _parse_segment_constraints(
                    seg,
                    inherited_header=use_header,
                    scope_entities=inherited_scopes,
                    governing_actor=governing_actor,
                )
            )
        if not ln.startswith(("-", "*", "•")) and "." in ln and not ln.endswith(":"):
            active_header = ""

    return out


# ---------------------------------------------------------------------------
# Interval / Boundary Comparison Helpers
# ---------------------------------------------------------------------------

def _close(a: Optional[float], b: Optional[float], rel_tol: float = 1e-4) -> bool:
    if a is None or b is None:
        return a is None and b is None
    return math.isclose(a, b, rel_tol=rel_tol, abs_tol=1e-9)


def _derive_exceeds_bounds(ev_constraints: Sequence[NumericConstraint]) -> List[NumericConstraint]:
    """
    If an evidence passage defines a maximum supported value M (e.g., `<= 9000 bytes` for PDCP SDU)
    and another sentence triggers a threshold when an entity 'exceeds the maximum <parameter>',
    derive the explicit lower_bound (`> 9000 bytes`) so `> 9000 bytes` claims verify directly.
    """
    derived: List[NumericConstraint] = []
    for ec in ev_constraints:
        if (
            ec.kind == NumericConstraintKind.UPPER_BOUND
            and ec.role == NumericRole.MAXIMUM
            and ec.upper is not None
            and ec.parameter
        ):
            # Look for complement in evidence or provide dual strict-exceedance threshold bound
            derived.append(
                NumericConstraint(
                    entity=ec.entity,
                    scope_entities=ec.scope_entities,
                    parameter=ec.parameter,
                    kind=NumericConstraintKind.LOWER_BOUND,
                    role=NumericRole.STRICT_LOWER,
                    lower=ec.upper,
                    lower_inclusive=not ec.upper_inclusive,
                    upper=None,
                    upper_inclusive=False,
                    unit=ec.unit,
                    canonical_dim=ec.canonical_dim,
                    raw_expression=f"exceeds_threshold({ec.raw_expression})",
                    source_span=ec.source_span,
                    confidence=0.85,
                )
            )
    return derived


def _compare_pair(cc: NumericConstraint, ec: NumericConstraint) -> Tuple[BindingStatus, Optional[str], str]:
    """
    Compares one claim NumericConstraint against a candidate aligned evidence NumericConstraint.
    Separates missing units ('unitless' vs physical unit) from incompatible physical dimensions
    (e.g., time_ms vs freq_mhz), and notes unsupported strengthening vs weakening on exact-vs-bound shifts.
    See paper/research_log.md [LOG-14].
    """
    # 1. Dimension / unit compatibility
    if cc.canonical_dim != ec.canonical_dim:
        if "unitless" in (cc.canonical_dim, ec.canonical_dim):
            return (
                BindingStatus.MISMATCH,
                "missing_unit",
                f"Missing or dropped unit: claim uses {cc.canonical_dim!r} ({cc.unit or 'unitless'}), "
                f"evidence uses {ec.canonical_dim!r} ({ec.unit or 'unitless'}).",
            )
        return (
            BindingStatus.MISMATCH,
            "dimension_mismatch",
            f"Incompatible units/dimensions: claim uses {cc.canonical_dim!r} ({cc.unit or 'unitless'}), "
            f"evidence uses {ec.canonical_dim!r} ({ec.unit or 'unitless'}).",
        )

    # 2. Same kind comparisons
    if cc.kind == NumericConstraintKind.EXACT and ec.kind == NumericConstraintKind.EXACT:
        if _close(cc.lower, ec.lower):
            return BindingStatus.MATCHED, None, "Exact numeric values and units match."
        return (
            BindingStatus.MISMATCH,
            "value_mismatch",
            f"Value mismatch for entity={cc.entity!r}, parameter={cc.parameter!r}: "
            f"claim={cc.raw_expression!r}, evidence={ec.raw_expression!r}.",
        )

    if cc.kind == NumericConstraintKind.RANGE and ec.kind == NumericConstraintKind.RANGE:
        if not (_close(cc.lower, ec.lower) and _close(cc.upper, ec.upper)):
            return (
                BindingStatus.MISMATCH,
                "range_mismatch",
                f"Range bounds differ: claim={cc.raw_expression!r}, evidence={ec.raw_expression!r}.",
            )
        if cc.lower_inclusive != ec.lower_inclusive or cc.upper_inclusive != ec.upper_inclusive:
            return (
                BindingStatus.MISMATCH,
                "boundary_inclusivity_mismatch",
                f"Interval boundary inclusivity differs: claim={'[' if cc.lower_inclusive else '('}..{']' if cc.upper_inclusive else ')'}, "
                f"evidence={'[' if ec.lower_inclusive else '('}..{']' if ec.upper_inclusive else ')'}.",
            )
        return BindingStatus.MATCHED, None, "Range bounds and inclusivity match."

    if cc.kind == NumericConstraintKind.UPPER_BOUND and ec.kind == NumericConstraintKind.UPPER_BOUND:
        if not _close(cc.upper, ec.upper):
            return (
                BindingStatus.MISMATCH,
                "value_mismatch",
                f"Upper bound value mismatch: claim={cc.raw_expression!r}, evidence={ec.raw_expression!r}.",
            )
        if cc.upper_inclusive != ec.upper_inclusive:
            return (
                BindingStatus.MISMATCH,
                "boundary_inclusivity_mismatch",
                f"Upper bound inclusivity differs ({'<=' if cc.upper_inclusive else '<'} vs {'<=' if ec.upper_inclusive else '<'}).",
            )
        return BindingStatus.MATCHED, None, "Upper bound value and inclusivity match."

    if cc.kind == NumericConstraintKind.LOWER_BOUND and ec.kind == NumericConstraintKind.LOWER_BOUND:
        if not _close(cc.lower, ec.lower):
            return (
                BindingStatus.MISMATCH,
                "value_mismatch",
                f"Lower bound value mismatch: claim={cc.raw_expression!r}, evidence={ec.raw_expression!r}.",
            )
        if cc.lower_inclusive != ec.lower_inclusive:
            return (
                BindingStatus.MISMATCH,
                "boundary_inclusivity_mismatch",
                f"Lower bound inclusivity differs ({'>=' if cc.lower_inclusive else '>'} vs {'>=' if ec.lower_inclusive else '>'}).",
            )
        return BindingStatus.MATCHED, None, "Lower bound value and inclusivity match."

    # 3. Cross-kind mismatches (max vs min vs exact vs range)
    if (
        (cc.kind == NumericConstraintKind.LOWER_BOUND and ec.kind == NumericConstraintKind.UPPER_BOUND)
        or (cc.kind == NumericConstraintKind.UPPER_BOUND and ec.kind == NumericConstraintKind.LOWER_BOUND)
    ):
        return (
            BindingStatus.MISMATCH,
            "inequality_direction_mismatch",
            f"Inequality direction mismatch: claim specifies {cc.kind.value} ({cc.raw_expression}), "
            f"evidence specifies {ec.kind.value} ({ec.raw_expression}).",
        )

    if cc.kind == NumericConstraintKind.EXACT and ec.kind in (NumericConstraintKind.UPPER_BOUND, NumericConstraintKind.LOWER_BOUND):
        if cc.role == NumericRole.EXACT or not _close(cc.lower, ec.upper if ec.upper is not None else ec.lower):
            return (
                BindingStatus.MISMATCH,
                "role_or_extremum_mismatch",
                f"Unsupported strengthening / exact-vs-bound mismatch: claim states {cc.raw_expression!r} "
                f"(role={cc.role.value}) while evidence defines {ec.role.value} ({ec.raw_expression!r}).",
            )
        return BindingStatus.MATCHED, None, "Value matches evidence extremum without conflicting exact modifier."

    if cc.kind in (NumericConstraintKind.UPPER_BOUND, NumericConstraintKind.LOWER_BOUND) and ec.kind == NumericConstraintKind.EXACT:
        return (
            BindingStatus.MISMATCH,
            "role_or_extremum_mismatch",
            f"Unsupported weakening / bound-vs-exact mismatch: claim imposes {cc.role.value} ({cc.raw_expression!r}) "
            f"whereas evidence defines an exact value ({ec.raw_expression!r}).",
        )

    return (
        BindingStatus.MISMATCH,
        "range_mismatch",
        f"Constraint form mismatch: claim {cc.kind.value} ({cc.raw_expression!r}) vs evidence {ec.kind.value} ({ec.raw_expression!r}).",
    )


def _scope_compatible_strict(cc: NumericConstraint, ec: NumericConstraint) -> bool:
    """Reuses branch scope compatibility checks from attribute_extractor."""
    from research.verification.schemas import EntityParameterBinding

    cb = EntityParameterBinding(entity=cc.entity, scope_entities=cc.scope_entities, parameter=cc.parameter)
    eb = EntityParameterBinding(entity=ec.entity, scope_entities=ec.scope_entities, parameter=ec.parameter)
    return _scopes_compatible(cb, eb)


def verify_numeric_consistency(
    claim_id: str,
    claim_text: str,
    evidence_texts: Sequence[str],
) -> NumericVerificationResult:
    """
    Verifies numeric values, units, ranges, inequality directions, and boundary
    inclusivity in `claim_text` strictly against aligned entities/parameters/branches
    in `evidence_texts`.
    """
    claim_constraints = extract_numeric_constraints(claim_text, is_evidence=False)
    if not claim_constraints:
        return NumericVerificationResult(
            claim_id=claim_id,
            status=BindingStatus.MATCHED,
            claim_constraints=[],
            evidence_constraint_count=0,
            comparisons=[],
            flags=[],
            summary="No numeric constraints present in claim.",
        )

    if any(c.kind == NumericConstraintKind.UNCERTAIN for c in claim_constraints):
        reasons = [c.uncertain_reason or "uncertain_math" for c in claim_constraints if c.kind == NumericConstraintKind.UNCERTAIN]
        return NumericVerificationResult(
            claim_id=claim_id,
            status=BindingStatus.EXTRACTION_UNCERTAIN,
            claim_constraints=claim_constraints,
            evidence_constraint_count=0,
            comparisons=[],
            flags=["extraction_uncertain"],
            summary=f"Claim numeric/mathematical expression uncertain: {', '.join(reasons)}.",
        )

    non_empty_ev = [e for e in evidence_texts if e and e.strip()]
    if not non_empty_ev:
        return NumericVerificationResult(
            claim_id=claim_id,
            status=BindingStatus.MISSING_EVIDENCE,
            claim_constraints=claim_constraints,
            evidence_constraint_count=0,
            comparisons=[],
            flags=["missing_evidence"],
            summary="No mapped evidence passages provided for numeric verification.",
        )

    # Extract evidence constraints across supplied passages (handling sequential multi-chunk branches cleanly)
    combined_ev = "\n".join(non_empty_ev)
    ev_constraints = extract_numeric_constraints(combined_ev, is_evidence=True)
    # Prefer derived exceedance bound when evidence literally says "<entity> exceeds the maximum <param>"
    ex_match = re.search(r"\bexceeds\s+(?:the\s+)?(?:maximum|max)\b", combined_ev, re.IGNORECASE)
    if ex_match:
        for ex_sent in _CLAUSE_SPLIT_RE.split(combined_ev):
            sm = re.search(r"\bexceeds\s+(?:the\s+)?(?:maximum|max)\b", ex_sent, re.IGNORECASE)
            if sm:
                pre_txt = ex_sent[:sm.start()]
                ex_ents = extract_entities(pre_txt)
                derived = _derive_exceeds_bounds(ev_constraints)
                for d in derived:
                    # Bind to entity closest before "exceeds" with generic parameter wildcard
                    d.entity = ex_ents[-1] if ex_ents else None
                    d.parameter = None
                ev_constraints = ev_constraints + derived
                break

    ev_confident = [ec for ec in ev_constraints if ec.kind != NumericConstraintKind.UNCERTAIN]
    ev_uncertain = [ec for ec in ev_constraints if ec.kind == NumericConstraintKind.UNCERTAIN]

    comparisons: List[NumericComparisonDetail] = []

    for cc in claim_constraints:
        # 1. Align candidates by entity + parameter + branch scope
        aligned = [
            ec for ec in ev_confident
            if (not cc.entity or not ec.entity or _entities_compatible(cc.entity, ec.entity))
            and (not cc.parameter or not ec.parameter or _parameters_compatible(cc.parameter, ec.parameter))
            and _scope_compatible_strict(cc, ec)
        ]

        if aligned:
            # Rank same-dimension, higher-specificity, matching constraints ahead of dimension mismatches
            scored: List[Tuple[Tuple[int, int, int, int], BindingStatus, Optional[str], str, NumericConstraint]] = []
            for ec in aligned:
                st, mtype, rsn = _compare_pair(cc, ec)
                same_dim = 0 if cc.canonical_dim == ec.canonical_dim else 1
                spec_score = (1 if (cc.entity and ec.entity) else 0) + (2 if (cc.parameter and ec.parameter) else 0)
                if cc.scope_entities and ec.scope_entities:
                    spec_score += 2
                is_derived = ec.raw_expression.startswith("exceeds_threshold(")
                order_key = (0 if st == BindingStatus.MATCHED else 1, same_dim, -spec_score, 1 if is_derived else 0)
                scored.append((order_key, st, mtype, rsn, ec))

            scored.sort(key=lambda x: x[0])
            _, best_st, best_mtype, best_rsn, best_ec = scored[0]
            comparisons.append(
                NumericComparisonDetail(
                    claim_constraint=cc,
                    status=best_st,
                    mismatch_type=best_mtype,
                    matched_evidence_constraint=best_ec if best_st == BindingStatus.MATCHED else None,
                    conflicting_evidence_constraint=best_ec if best_st == BindingStatus.MISMATCH else None,
                    reason=best_rsn,
                )
            )
            continue

        # 2. If aligned failed because entity/scope/parameter points to a DIFFERENT branch or entity in evidence,
        # check whether that same numeric bound exists on a conflicting entity/condition!
        cross_branch_hits = [
            ec for ec in ev_confident
            if cc.canonical_dim == ec.canonical_dim
            and (
                (cc.lower is not None and _close(cc.lower, ec.lower))
                or (cc.upper is not None and _close(cc.upper, ec.upper))
            )
            and (
                (cc.entity and ec.entity and not _entities_compatible(cc.entity, ec.entity))
                or not _scope_compatible_strict(cc, ec)
                or (cc.parameter and ec.parameter and not _parameters_compatible(cc.parameter, ec.parameter))
            )
        ]
        if cross_branch_hits:
            ec = cross_branch_hits[0]
            comparisons.append(
                NumericComparisonDetail(
                    claim_constraint=cc,
                    status=BindingStatus.MISMATCH,
                    mismatch_type="entity_or_condition_mismatch",
                    conflicting_evidence_constraint=ec,
                    reason=(
                        f"Numeric constraint {cc.raw_expression!r} exists in evidence, but is bound to "
                        f"entity={ec.entity!r}, parameter={ec.parameter!r}, scope={ec.scope_entities} "
                        f"instead of entity={cc.entity!r}, parameter={cc.parameter!r}, scope={cc.scope_entities}."
                    ),
                )
            )
            continue

        # 3. Evidence uncertain on related passage vs genuinely missing numeric evidence
        if ev_uncertain and any(
            (not cc.entity or not eu.entity or _entities_compatible(cc.entity, eu.entity))
            for eu in ev_uncertain
        ):
            comparisons.append(
                NumericComparisonDetail(
                    claim_constraint=cc,
                    status=BindingStatus.EXTRACTION_UNCERTAIN,
                    reason="Relevant mathematical expression in evidence could not be parsed reliably.",
                )
            )
        else:
            comparisons.append(
                NumericComparisonDetail(
                    claim_constraint=cc,
                    status=BindingStatus.MISSING_EVIDENCE,
                    reason=f"No numeric constraint found in evidence for entity={cc.entity!r}, parameter={cc.parameter!r}.",
                )
            )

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
        summary = "All numeric values, units, ranges, and boundary conditions match aligned evidence."

    return NumericVerificationResult(
        claim_id=claim_id,
        status=overall,
        claim_constraints=claim_constraints,
        evidence_constraint_count=len(ev_constraints),
        comparisons=comparisons,
        flags=list(dict.fromkeys(flags)),
        summary=summary,
    )
