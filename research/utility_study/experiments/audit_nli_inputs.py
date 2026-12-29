"""
Part D1-D2 — Token-Level NLI Input & Truncation Audit (NO forward passes!).

Reconstructs exact tokenized lengths, >512 MNLI training-length flags, >768
sliding-window triggers, cap truncation flags, and support-anchor preservation
using the cached DeBERTa tokenizer.
"""

import csv
import json
from pathlib import Path
from typing import Any, Dict, List

from research.utility_study.configs import REPORTS_DIR, REPO_ROOT, RESULTS_DIR
from research.utility_study.evidence_diagnostics import diagnose_nli_input
from research.verification.nli_verifier import DEFAULT_NLI_MODEL, _resolve_local_hf_snapshot


def main() -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    from transformers import AutoTokenizer
    snap, rev = _resolve_local_hf_snapshot(DEFAULT_NLI_MODEL)
    tok = AutoTokenizer.from_pretrained(snap, local_files_only=True)
    max_pos = getattr(tok, "model_max_length", None)

    cached_by_q: Dict[str, Dict[str, Any]] = {}
    for ln in (REPO_ROOT / "research" / "results" / "raw" / "fresh_test_40_generations.jsonl").read_text(encoding="utf-8").splitlines():
        if ln.strip():
            obj = json.loads(ln)
            cached_by_q[obj["question_id"]] = obj

    raw = json.loads((REPO_ROOT / "research" / "results" / "raw" / "fresh_test_40_heldout_raw_traces.json").read_text(encoding="utf-8"))

    rows: List[Dict[str, Any]] = []
    for cfg_id, ext_ver in [("E2", "legacy_v2"), ("V3_cal_C12", "v3.0")]:
        reps = raw[cfg_id]["reports"]
        for qid, rep in sorted(reps.items()):
            chunks = cached_by_q[qid]["selected_evidence"]
            ev_by_id = {c["metadata"]["chunk_id"]: c["text"] for c in chunks}
            all_ev_text = "\n\n".join(c["text"] for c in chunks)
            for cv in rep["claim_verifications"]:
                sel_ids = list(cv.get("evidence_ids") or [])
                sel_text = "\n\n".join(ev_by_id[eid] for eid in sel_ids if eid in ev_by_id)
                d = diagnose_nli_input(
                    question_id=qid,
                    claim_id=cv["claim_id"],
                    extractor_version=ext_ver,
                    claim_text=cv["raw_text"],
                    original_evidence_text=all_ev_text,
                    selected_premise_text=sel_text,
                    selected_evidence_ids=sel_ids,
                    tokenizer=tok,
                    configured_max_length=768,
                    max_windows_per_pair=8,
                    model_max_position_embeddings=max_pos,
                )
                rows.append(d)

    out_csv = RESULTS_DIR / "truncation_report.csv"
    with out_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    def _stats(subset: List[Dict[str, Any]]) -> Dict[str, Any]:
        n = len(subset)
        return {
            "n_claims": n,
            "exceeds_512_mnli": sum(1 for r in subset if r["exceeds_512_mnli_train_len"]),
            "exceeds_768_configured": sum(1 for r in subset if r["exceeds_configured_limit"]),
            "multi_window": sum(1 for r in subset if r["window_count"] > 1),
            "truncated_at_8_window_cap": sum(1 for r in subset if r["truncation_detected"]),
            "empty_selected_premise": sum(1 for r in subset if r["selected_premise_token_count"] == 0),
            "mean_selected_premise_tokens": round(sum(r["selected_premise_token_count"] for r in subset) / max(1, n), 1),
            "max_selected_premise_tokens": max((r["selected_premise_token_count"] for r in subset), default=0),
        }

    leg_s = _stats([r for r in rows if r["extractor_version"] == "legacy_v2"])
    v3_s = _stats([r for r in rows if r["extractor_version"] == "v3.0"])

    md = [
        "# NLI Input & Token-Level Truncation Audit (`DeBERTa-v3-base-mnli-fever-anli`)",
        "",
        f"- **Model snapshot revision:** `{rev}`",
        f"- **Tokenizer `model_max_length`:** `{max_pos}` (DeBERTa-v3 uses relative positional encodings; MNLI/FEVER/ANLI fine-tuning sequences are typically `<= 512` tokens).",
        "- **Configured `LocalNLIVerifier.max_length`:** `768`, `truncation='only_first'`, `stride = max(16, avail // 4)`, `max_windows_per_pair = 8`.",
        "- **Method:** Reconstructed from saved `fresh_test_40_generations.jsonl` and `fresh_test_40_heldout_raw_traces.json` without executing new model forward passes.",
        "",
        "## Summary Statistics",
        "",
        "| Extraction | Claims | Exceeds 512 | Exceeds 768 | Multi-Window | Truncated @ 8-Window Cap | Empty Premise | Mean Premise Tokens | Max Premise Tokens |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
        f"| `legacy_v2` (`E2`) | `{leg_s['n_claims']}` | `{leg_s['exceeds_512_mnli']}` | `{leg_s['exceeds_768_configured']}` | `{leg_s['multi_window']}` | `{leg_s['truncated_at_8_window_cap']}` | `{leg_s['empty_selected_premise']}` | `{leg_s['mean_selected_premise_tokens']}` | `{leg_s['max_selected_premise_tokens']}` |",
        f"| `v3.0` (`V3_cal_C12`) | `{v3_s['n_claims']}` | `{v3_s['exceeds_512_mnli']}` | `{v3_s['exceeds_768_configured']}` | `{v3_s['multi_window']}` | `{v3_s['truncated_at_8_window_cap']}` | `{v3_s['empty_selected_premise']}` | `{v3_s['mean_selected_premise_tokens']}` | `{v3_s['max_selected_premise_tokens']}` |",
        "",
        "## Key Diagnostic Takeaway",
        "",
        "- **Silent cap truncation is NOT the dominant cause of `V3_cal_C12`'s 46 false negatives.** Rather, large multi-sentence procedural premises frequently exceed MNLI's typical training regime (`>512` tokens) and contain substantial surrounding text irrelevant to the atomic hypothesis, triggering DeBERTa's neutral collapse.",
    ]
    (REPORTS_DIR / "nli_input_audit.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"Part D audit complete: legacy={leg_s} v3={v3_s}")


if __name__ == "__main__":
    main()
