"""Token-level NLI input diagnostics & support-anchor preservation checks (Part D)."""

import re
from typing import Any, Dict, List, Optional, Sequence


_NUM_RE = re.compile(r"\b\d+(?:\.\d+)?\b")
_UNIT_RE = re.compile(r"\b(bytes?|bits?|ms|msec|milliseconds?|seconds?|s|us|khz|mhz|ghz|dbm?|prbs?|rbs?|slots?|symbols?|subcarriers?)\b", re.IGNORECASE)
_EXC_RE = re.compile(r"\b(unless|except|otherwise|not\s+configured|not\s+provided|absent)\b", re.IGNORECASE)
_COND_RE = re.compile(r"(?:^|\n)\s*[1-7]>\s+|\b(if|when|while|provided\s+that|only\s+if|in\s+case)\b", re.IGNORECASE)


def diagnose_nli_input(
    question_id: str,
    claim_id: str,
    extractor_version: str,
    claim_text: str,
    original_evidence_text: str,
    selected_premise_text: str,
    selected_evidence_ids: Sequence[str],
    tokenizer: Any,
    configured_max_length: int = 768,
    max_windows_per_pair: int = 8,
    model_max_position_embeddings: Optional[int] = None,
    support_anchors: Optional[Sequence[str]] = None,
    release_metadata_available: bool = True,
    scope_information_available: bool = True,
) -> Dict[str, Any]:
    """
    Reconstructs exact tokenized lengths and sliding-window truncation diagnostics
    without executing any new NLI model forward passes.
    """
    orig_toks = len(tokenizer.encode(original_evidence_text or "", add_special_tokens=False))
    prem_toks = len(tokenizer.encode(selected_premise_text or "", add_special_tokens=False))
    hyp_toks = len(tokenizer.encode(claim_text or "", add_special_tokens=False))
    special_toks = 4  # [CLS], [SEP], [SEP], safety margin matching LocalNLIVerifier._expand_pair_windows
    avail = max(32, configured_max_length - hyp_toks - special_toks)
    actual_encoded_single = prem_toks + hyp_toks + 3

    hit_cap = False
    window_count = 1
    first_window_text = selected_premise_text or ""
    if prem_toks > avail:
        stride = max(16, avail // 4)
        step = max(16, avail - stride)
        prem_ids = tokenizer.encode(selected_premise_text or "", add_special_tokens=False)
        windows: List[str] = []
        pos = 0
        while pos < len(prem_ids):
            if len(windows) >= max_windows_per_pair:
                hit_cap = True
                break
            windows.append(tokenizer.decode(prem_ids[pos : pos + avail], skip_special_tokens=True))
            if pos + avail >= len(prem_ids):
                break
            pos += step
        window_count = len(windows)
        first_window_text = windows[0] if windows else ""

    anchor_in_orig = None
    anchor_in_sel = None
    anchor_in_win1 = None
    if support_anchors:
        low_orig = (original_evidence_text or "").lower()
        low_sel = (selected_premise_text or "").lower()
        low_w1 = first_window_text.lower()
        valid_anchors = [a.lower().strip() for a in support_anchors if a and a.strip()]
        if valid_anchors:
            anchor_in_orig = any(a in low_orig for a in valid_anchors)
            anchor_in_sel = any(a in low_sel for a in valid_anchors)
            anchor_in_win1 = any(a in low_w1 for a in valid_anchors)

    claim_nums = set(_NUM_RE.findall(claim_text))
    claim_units = {u.lower() for u in _UNIT_RE.findall(claim_text)}
    sel_nums = set(_NUM_RE.findall(selected_premise_text or ""))
    sel_units = {u.lower() for u in _UNIT_RE.findall(selected_premise_text or "")}

    return {
        "question_id": question_id,
        "claim_id": claim_id,
        "extractor_version": extractor_version,
        "original_evidence_token_count": orig_toks,
        "selected_premise_token_count": prem_toks,
        "hypothesis_token_count": hyp_toks,
        "special_token_count": special_toks,
        "configured_token_limit": configured_max_length,
        "model_max_position_embeddings": model_max_position_embeddings,
        "actual_encoded_length": actual_encoded_single,
        "exceeds_configured_limit": actual_encoded_single > configured_max_length,
        "exceeds_512_mnli_train_len": actual_encoded_single > 512,
        "window_count": window_count,
        "truncation_detected": hit_cap,
        "premise_truncated": hit_cap,
        "hypothesis_truncated": hyp_toks > max(32, configured_max_length - 36),
        "selected_evidence_ids": list(selected_evidence_ids),
        "scope_information_available": scope_information_available,
        "release_metadata_available": release_metadata_available,
        "support_anchor_in_original_evidence": anchor_in_orig,
        "support_anchor_in_selected_evidence": anchor_in_sel,
        "support_anchor_in_first_window": anchor_in_win1,
        "parent_condition_preserved": bool(_COND_RE.search(selected_premise_text or "")) if _COND_RE.search(claim_text) else None,
        "numeric_value_preserved": (claim_nums <= sel_nums) if claim_nums else None,
        "unit_preserved": (claim_units <= sel_units) if claim_units else None,
        "exception_preserved": bool(_EXC_RE.search(selected_premise_text or "")) if _EXC_RE.search(claim_text) else None,
        "is_reconstructed": True,
    }
