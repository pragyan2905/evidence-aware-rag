"""
Reproducible Step 7 End-to-End Diagnostic Script (E0-E5) using REAL local DeBERTa
inference on `dev` (`Q-001`–`Q-010`) + controlled synthetic development scenarios.

Saves complete per-verifier traces and selective-answering decisions to
`research/results/raw/step7_combined_dev_diagnostics.json`.
Never accesses `calibration` or `test` splits.
"""

import json
import resource
import sys
import time
from pathlib import Path
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / "existing_application") not in sys.path:
    sys.path.insert(0, str(ROOT / "existing_application"))

from core.schemas import ChunkMetadata, RetrievedChunk, SourceType
from research.verification.nli_verifier import LocalNLIVerifier
from research.verification.pipeline import run_pipeline_config

DEV_PATH = ROOT / "research" / "data" / "questions" / "natural_questions_pilot10.jsonl"
OUT_PATH = ROOT / "research" / "results" / "raw" / "step7_combined_dev_diagnostics.json"


def _to_chunk(ev: Dict[str, Any]) -> RetrievedChunk:
    meta = ChunkMetadata(
        chunk_id=ev["evidence_id"],
        ts_number=ev.get("ts_number") or "38.331",
        series="38-series",
        release_version=ev.get("release_version") or "Rel-17",
        clause_id=ev.get("clause_id") or "",
        clause_title="",
        breadcrumb=ev.get("clause_id") or "",
        token_count=max(10, len(ev["text"].split())),
        source_type=SourceType.CORPUS,
    )
    return RetrievedChunk(text=ev["text"], metadata=meta, score=1.0)


def _format_claim_with_cites(text: str, eids: List[str]) -> str:
    body = text.strip().rstrip(".")
    cites = "".join(f"[{eid}]" for eid in eids)
    return f"{body} {cites}."


def main() -> None:
    with open(DEV_PATH, "r", encoding="utf-8") as f:
        dev = {row["question_id"]: row for row in map(json.loads, f)}

    nli = LocalNLIVerifier(local_files_only=True)
    t_load0 = time.perf_counter()
    nli.load()
    load_ms = round((time.perf_counter() - t_load0) * 1000.0, 2)

    # Build representative dev scenarios (gold answers + realistic error/partial/abstention mixes)
    scenarios: List[Dict[str, Any]] = []
    for qid in sorted(dev.keys()):
        q = dev[qid]
        chunks = [_to_chunk(e) for e in q["evidence"]]
        answer_text = " ".join(
            _format_claim_with_cites(c["text"], c["evidence_ids"])
            for c in q["gold_claims"]
        )
        scenarios.append({
            "scenario_id": f"{qid}_gold",
            "expected_behavior": q["expected_behavior"],
            "question_context": q["question"],
            "answer": answer_text,
            "chunks": chunks,
        })

    # Add controlled multi-claim & error dev scenarios
    q2 = dev["Q-002"]
    q8 = dev["Q-008"]
    q10 = dev["Q-010"]
    scenarios.extend([
        {
            "scenario_id": "DEV_MUT_wrong_release",
            "expected_behavior": "abstain",
            "question_context": q10["question"],
            "answer": "In Rel-17 TS 38.331 clause 5.4.3.3, if fast MCG recovery RLF-Report is supported while T316 is running, the UE sets elapsedTimeT316 in VarRLF-Report [EV-010_R17][EV-010_R18].",
            "chunks": [_to_chunk(e) for e in q10["evidence"]],
        },
        {
            "scenario_id": "DEV_MUT_partial_answer",
            "expected_behavior": "partial_answer",
            "question_context": q10["question"],
            "answer": (
                "In Rel-17 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception, the UE clears VarRLF-Report unconditionally [EV-010_R17]. "
                "Additionally, satellite ephemersis reporting uses timer T399 [EV-010_R17]."
            ),
            "chunks": [_to_chunk(e) for e in q10["evidence"]],
        },
        {
            "scenario_id": "DEV_MUT_numeric_error",
            "expected_behavior": "abstain",
            "question_context": q8["question"],
            "answer": "In TS 38.331 clause 5.2.2.2.1, the maximum RRCSystemInfo message size before segmentation triggers is 8000 bytes [EV-008_R17].",
            "chunks": [_to_chunk(e) for e in q8["evidence"]],
        },
    ])

    summary_rows: List[Dict[str, Any]] = []
    t_eval0 = time.perf_counter()

    for sc in scenarios:
        per_cfg: Dict[str, Any] = {}
        run_specs = [
            ("E1", "E1", True),
            ("E2", "E2", True),
            ("E3", "E3", True),
            ("E4_unscoped", "E4", False),
            ("E4", "E4", True),
            ("E5", "E5", True),
        ]
        for key_id, cfg_id, scoping in run_specs:
            rep = run_pipeline_config(
                answer=sc["answer"],
                evidence_chunks=sc["chunks"],
                config_id=cfg_id,
                nli_verifier=nli if cfg_id in {"E2", "E4", "E5"} else None,
                question_context=sc["question_context"],
                enable_nli_scoping=scoping,
            )
            per_cfg[key_id] = {
                "decision": rep.abstention_decision.decision.value,
                "supported_ids": rep.abstention_decision.supported_claim_ids,
                "removed_ids": rep.abstention_decision.removed_claim_ids,
                "latency_ms": rep.total_verification_latency_ms,
                "claims": [
                    {
                        "claim_id": cv.claim_id,
                        "verdict": cv.verdict.value,
                        "accepted": cv.claim_accepted,
                        "compensated": cv.nli_compensated_uncertainty,
                        "rule": cv.fusion_rule_triggered,
                        "reasons": cv.rejected_reasons,
                        "nli_label": cv.nli_result.label.value if cv.nli_result else None,
                    }
                    for cv in rep.combined_claim_results
                ],
            }
        summary_rows.append({
            "scenario_id": sc["scenario_id"],
            "expected": sc["expected_behavior"],
            "configs": per_cfg,
        })

    total_ms = round((time.perf_counter() - t_eval0) * 1000.0, 2)
    peak_rss_mb = round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / (1024 * 1024), 2)

    artifact = {
        "model_name": nli.model_name,
        "model_revision": nli.model_revision,
        "load_ms": load_ms,
        "total_eval_ms": total_ms,
        "peak_rss_mb": peak_rss_mb,
        "scenarios": summary_rows,
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(artifact, f, indent=2)

    print(f"Step 7 E2E Dev Diagnostics: {len(scenarios)} scenarios | load_ms={load_ms} | total_ms={total_ms} | peak_rss={peak_rss_mb} MB")
    for row in summary_rows:
        e1 = row["configs"]["E1"]["decision"]
        e2 = row["configs"]["E2"]["decision"]
        e3_acc = f"{len(row['configs']['E3']['supported_ids'])}/{len(row['configs']['E3']['supported_ids'])+len(row['configs']['E3']['removed_ids'])}"
        e4u_acc = f"{len(row['configs']['E4_unscoped']['supported_ids'])}/{len(row['configs']['E4_unscoped']['supported_ids'])+len(row['configs']['E4_unscoped']['removed_ids'])}"
        e4_acc = f"{len(row['configs']['E4']['supported_ids'])}/{len(row['configs']['E4']['supported_ids'])+len(row['configs']['E4']['removed_ids'])}"
        e5 = row["configs"]["E5"]["decision"]
        print(f"{row['scenario_id']:24s} | exp={row['expected']:14s} | E1={e1:7s} E2={e2:7s} | E3={e3_acc} E4u={e4u_acc} E4={e4_acc} | E5={e5}")


if __name__ == "__main__":
    main()
