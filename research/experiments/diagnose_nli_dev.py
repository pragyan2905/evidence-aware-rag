"""
Reproducible Step 6 Diagnostic Script: Real Local DeBERTa NLI vs. Deterministic Verifier
on `dev` (`Q-001`–`Q-010`) and synthetic development mutations.

Never reads `calibration` or `test` splits. Saves raw logits, softmax scores,
timings, memory usage, and side-by-side comparison to
`research/results/raw/step6_nli_dev_diagnostics.json`.
"""

import json
import os
import resource
import sys
import time
from pathlib import Path
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from research.verification.attribute_extractor import verify_entity_parameter_binding
from research.verification.condition_verification import verify_conditional_scope
from research.verification.modality_verification import verify_normative_modality
from research.verification.nli_verifier import LocalNLIVerifier, aggregate_claim_nli
from research.verification.numeric_consistency import verify_numeric_consistency
from research.verification.release_verification import verify_release_consistency
from research.verification.schemas import BindingStatus

DEV_PATH = ROOT / "research" / "data" / "questions" / "natural_questions_pilot10.jsonl"
OUT_PATH = ROOT / "research" / "results" / "raw" / "step6_nli_dev_diagnostics.json"


def _det_summary(
    cid: str,
    claim_text: str,
    passages: List[Dict[str, Any]],
    question_context: str,
) -> Dict[str, Any]:
    ev_texts = [p["text"] for p in passages]
    r_attr = verify_entity_parameter_binding(cid, claim_text, ev_texts)
    r_num = verify_numeric_consistency(cid, claim_text, ev_texts)
    r_mod = verify_normative_modality(cid, claim_text, ev_texts)
    r_cond = verify_conditional_scope(cid, claim_text, ev_texts, question_context=question_context)
    r_rel = verify_release_consistency(cid, claim_text, passages, question_context=question_context)

    statuses = {
        "attr": r_attr.status.value,
        "num": r_num.status.value,
        "mod": r_mod.status.value,
        "cond": r_cond.status.value,
        "rel": r_rel.status.value,
    }
    any_mismatch = any(v == BindingStatus.MISMATCH.value for v in statuses.values())
    return {
        "deterministic_reject": any_mismatch,
        "component_statuses": statuses,
        "release_relation": r_rel.relation_type.value,
        "condition_relation": r_cond.relation_type.value,
    }


def main() -> None:
    with open(DEV_PATH, "r", encoding="utf-8") as f:
        dev = {row["question_id"]: row for row in map(json.loads, f)}

    verifier = LocalNLIVerifier(local_files_only=True)
    t_load0 = time.perf_counter()
    verifier.load()
    load_ms = round((time.perf_counter() - t_load0) * 1000.0, 2)

    cases: List[Dict[str, Any]] = []

    # 1. All verified-structure gold claims from dev (Q-001 to Q-010)
    for qid in sorted(dev.keys()):
        q = dev[qid]
        ev_by_id = {e["evidence_id"]: e for e in q["evidence"]}
        for c in q["gold_claims"]:
            mapped_passages = [ev_by_id[eid] for eid in c["evidence_ids"] if eid in ev_by_id]
            cases.append({
                "case_id": c["claim_id"],
                "category": f"dev_gold_{q['category']}",
                "expected": c["support_label"],
                "claim": c["text"],
                "passages": mapped_passages,
                "question_context": q["question"],
            })

    # 2. Controlled diagnostic suite covering all 8 Step 6.D probe categories
    q1 = dev["Q-001"]
    q2 = dev["Q-002"]
    q5 = dev["Q-005"]
    q8 = dev["Q-008"]
    q9 = dev["Q-009"]
    q10 = dev["Q-010"]

    probes = [
        {
            "case_id": "P_paraphrase_semantic_equivalence",
            "category": "paraphrase",
            "expected": "entailed",
            "claim": "The UE must remain silent and avoid using the RACH resource assigned to SL-PRS when that resource is temporarily deactivated or no longer valid.",
            "passages": [q1["evidence"][0]],
            "question_context": q1["question"],
        },
        {
            "case_id": "P_numeric_wrong_value",
            "category": "numeric_unit_mutation",
            "expected": "contradicted",
            "claim": "In TS 38.331 clause 5.2.2.2.1, segmentation of RRCSystemInfo applies when the encoded SI message size exceeds 8000 bytes.",
            "passages": [q8["evidence"][0]],
            "question_context": q8["question"],
        },
        {
            "case_id": "P_numeric_unit_conversion",
            "category": "numeric_unit_paraphrase",
            "expected": "entailed",
            "claim": "The maximum RRCSystemInfo message size before segmentation triggers is 72000 bits.",
            "passages": [q8["evidence"][0]],
            "question_context": q8["question"],
        },
        {
            "case_id": "P_entity_parameter_swap",
            "category": "entity_parameter_swap",
            "expected": "contradicted",
            "claim": "When the UE enters RRC_CONNECTED, it starts timer T321 instead of T316.",
            "passages": [q10["evidence"][0]],
            "question_context": q10["question"],
        },
        {
            "case_id": "P_modality_strengthening",
            "category": "modality_change",
            "expected": "unsupported_strengthening",
            "claim": "The UE shall unconditionally ignore SIB1 and skip system information acquisition.",
            "passages": [q8["evidence"][0]],
            "question_context": q8["question"],
        },
        {
            "case_id": "P_negation_condition_omission",
            "category": "condition_omission",
            "expected": "unsupported_generalization",
            "claim": "The UE starts timer T321 with 16 seconds when useAutonomousGaps is included.",
            "passages": [q2["evidence"][0]],
            "question_context": "When does the UE start timer T321?",
        },
        {
            "case_id": "P_release_wrong_attribution",
            "category": "release_attribution",
            "expected": "contradicted",
            "claim": "In Rel-17 TS 38.331 clause 5.4.3.3, when T316 is running and fast MCG recovery RLF-Report is supported, the UE sets elapsedTimeT316 in VarRLF-Report.",
            "passages": q10["evidence"],
            "question_context": q10["question"],
        },
        {
            "case_id": "P_missing_unrelated_evidence",
            "category": "missing_evidence",
            "expected": "not_stated",
            "claim": "Timer T350 is configured to 450 ms for satellite discontinuous coverage.",
            "passages": [q9["evidence"][0]],
            "question_context": q9["question"],
        },
        {
            "case_id": "P_multi_clause_split_evidence",
            "category": "multi_clause",
            "expected": "entailed_combined",
            "claim": "The UE configures both the SL-PRS transmission resource and the associated PSFCH feedback slot in Rel-18 SL-PRS positioning.",
            "passages": q5["evidence"],
            "question_context": q5["question"],
        },
        {
            "case_id": "P_long_premise_sliding_window",
            "category": "long_context_truncation",
            "expected": "entailed_at_tail",
            "claim": "Upon expiry of T316, the UE clears VarRLF-Report unconditionally in Rel-17.",
            "passages": [{
                "evidence_id": "EV-LONG-TAIL",
                "ts_number": "38.331",
                "release_version": "Rel-17",
                "clause_id": "5.4.3.3",
                "text": ("The UE checks measurement configurations and cell identities across intermediate bands. " * 90)
                        + "In Rel-17 TS 38.331 clause 5.4.3.3, upon expiry of T316, the UE clears VarRLF-Report unconditionally.",
            }],
            "question_context": "What happens upon expiry of T316 in Rel-17?",
        },
    ]
    cases.extend(probes)

    records: List[Dict[str, Any]] = []
    t_all0 = time.perf_counter()
    for c in cases:
        t0 = time.perf_counter()
        pair_res = []
        for p in c["passages"]:
            pair_res.append(
                verifier.verify_pair(
                    claim_id=c["case_id"],
                    premise=p["text"],
                    hypothesis=c["claim"],
                    evidence_chunk_id=p.get("evidence_id"),
                    source_specs=[p["ts_number"]] if p.get("ts_number") else [],
                    releases=[p["release_version"]] if p.get("release_version") else [],
                )
            )
        agg = aggregate_claim_nli(pair_res)
        nli_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        det = _det_summary(c["case_id"], c["claim"], c["passages"], c["question_context"])
        records.append({
            "case_id": c["case_id"],
            "category": c["category"],
            "expected": c["expected"],
            "nli_label": agg.label.value,
            "nli_scores": agg.scores,
            "nli_raw_logits": agg.raw_logits,
            "nli_inference_status": agg.inference_status,
            "nli_truncated": agg.truncated,
            "nli_windows": agg.context_window_count,
            "nli_agg_strategy": agg.aggregation_strategy,
            "nli_ms": nli_ms,
            "det": det,
        })

    total_ms = round((time.perf_counter() - t_all0) * 1000.0, 2)
    peak_rss_mb = round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / (1024 * 1024), 2)

    artifact = {
        "model_name": verifier.model_name,
        "model_revision": verifier.model_revision,
        "device": verifier.device,
        "max_length": verifier.max_length,
        "load_ms": load_ms,
        "total_eval_ms": total_ms,
        "case_count": len(records),
        "mean_ms_per_case": round(total_ms / max(1, len(records)), 2),
        "peak_rss_mb": peak_rss_mb,
        "records": records,
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(artifact, f, indent=2)

    print(
        f"model={verifier.model_name} rev={verifier.model_revision} device={verifier.device} "
        f"load_ms={load_ms} cases={len(records)} total_ms={total_ms} "
        f"mean_ms={artifact['mean_ms_per_case']} peak_rss_mb={peak_rss_mb}"
    )
    for r in records:
        print(
            f"{r['case_id']:32s} | exp={r['expected']:24s} | "
            f"nli={r['nli_label']:13s} ({r['nli_scores'].get(r['nli_label'], 0):.3f}) win={r['nli_windows']} | "
            f"det_rej={str(r['det']['deterministic_reject']):5s} {r['det']['component_statuses']}"
        )


if __name__ == "__main__":
    main()
