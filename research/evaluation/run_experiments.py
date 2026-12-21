"""
Main Reproducible Experiment Runner (E0 -> E1 -> E2 -> E3).

Consumes cached retrieval + generation JSONL (`CachedGenerationRecord`) paired with
human-verified gold labels (`BenchmarkItem` JSONL) so all four configurations evaluate
on identical retrieved evidence and identical generated prose with zero API calls.

Outputs:
  - Summary metrics, paired bootstrap CIs, exact McNemar p-values, and risk-coverage sweeps
    written to `research/results/tables/<name>.json`.

Usage:
    python3 -m research.evaluation.run_experiments \
        --cache research/results/raw/e0_generations.jsonl \
        --gold research/data/gold_labels/benchmark.jsonl \
        --split test
"""

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BACKEND_DIR = os.path.join(REPO_ROOT, "existing_application")
sys.path.insert(0, REPO_ROOT)
sys.path.insert(0, BACKEND_DIR)

from core.schemas import QueryContext
from pipeline import step12_guardrails
from research.data.benchmark_schema import BenchmarkItem, GoldClaimSupport, load_benchmark_jsonl
from research.evaluation.metrics import (
    EvaluatedClaimRecord,
    EvaluatedQueryRecord,
    compute_evaluation_metrics,
)
from research.evaluation.risk_coverage import sweep_risk_coverage
from research.evaluation.statistical_tests import mcnemar_test, paired_bootstrap_ci
from research.experiments.baseline_cache import (
    CachedGenerationRecord,
    load_cached_generations_jsonl,
)
from research.verification.nli_verifier import LocalNLIVerifier
from research.verification.pipeline import VerificationReport, verify_answer
from research.verification.schemas import DecisionType


def _gold_answerable(item: BenchmarkItem) -> bool:
    return item.expected_behavior != DecisionType.ABSTAIN


def _eval_e0_record(cached: CachedGenerationRecord, gold: BenchmarkItem) -> EvaluatedQueryRecord:
    ctx = QueryContext(
        original_query=cached.question,
        selected_evidence=cached.selected_evidence,
        final_answer=cached.generated_answer,
        citations=list(cached.citations),
        is_abstained=cached.is_abstained_in_e0,
    )
    ctx = step12_guardrails.execute(ctx)
    trace = ctx.pipeline_trace.steps[-1] if ctx.pipeline_trace.steps else None
    lat_ms = trace.duration_ms if trace else 0.0

    pred_decision = DecisionType.ABSTAIN if ctx.is_abstained else DecisionType.ANSWER
    gold_ans = _gold_answerable(gold)
    answer_ok = (pred_decision == DecisionType.ABSTAIN) if not gold_ans else (pred_decision != DecisionType.ABSTAIN)

    # Align gold claims conservatively for baseline accounting
    claims = [
        EvaluatedClaimRecord(
            claim_id=gc.claim_id,
            gold_supported=(gc.support_label == GoldClaimSupport.SUPPORTED),
            predicted_supported=(pred_decision != DecisionType.ABSTAIN),
            valid_citations_count=len(ctx.citations),
            total_citations_count=len(ctx.citations) + len(ctx.guardrails.unresolved_citations),
            has_numeric_error=len(ctx.guardrails.ungrounded_numbers) > 0,
        )
        for gc in gold.gold_claims
    ]

    return EvaluatedQueryRecord(
        query_id=gold.question_id,
        config_name="E0",
        category=gold.category.value,
        gold_answerable=gold_ans,
        predicted_decision=pred_decision,
        answer_is_correct=answer_ok,
        verification_latency_ms=lat_ms,
        claims=claims,
    )


def _eval_verification_config(
    paired: Sequence[tuple[CachedGenerationRecord, BenchmarkItem]],
    config_name: str,
    use_nli: bool,
    use_deterministic: bool,
    use_abstention: bool,
    nli_verifier: Optional[LocalNLIVerifier],
) -> Dict[str, Any]:
    records: List[EvaluatedQueryRecord] = []
    reports: List[VerificationReport] = []
    gold_answerable_flags: List[bool] = []
    gold_correct_if_answered: List[bool] = []
    per_query: List[Dict[str, Any]] = []

    for cached, gold in paired:
        rep = verify_answer(
            answer=cached.generated_answer,
            evidence_chunks=cached.selected_evidence,
            config_name=config_name,
            use_nli=use_nli,
            use_deterministic=use_deterministic,
            use_abstention=use_abstention,
            nli_verifier=nli_verifier,
        )
        reports.append(rep)

        dec = rep.abstention_decision
        supported_set = set(dec.supported_claim_ids)
        det_by_id = {d.claim_id: d for d in rep.deterministic_results}
        map_by_id = {m.claim_id: m for m in rep.evidence_mappings}

        eval_claims: List[EvaluatedClaimRecord] = []
        for idx, claim in enumerate(rep.claim_extraction.claims):
            # Pair with gold claim label by position when aligned; mark extra claims unsupported conservatively.
            gold_sup = (
                gold.gold_claims[idx].support_label == GoldClaimSupport.SUPPORTED
                if idx < len(gold.gold_claims)
                else False
            )
            pred_sup = claim.claim_id in supported_set
            mp = map_by_id[claim.claim_id]
            dt = det_by_id.get(claim.claim_id)
            eval_claims.append(
                EvaluatedClaimRecord(
                    claim_id=claim.claim_id,
                    gold_supported=gold_sup,
                    predicted_supported=pred_sup,
                    valid_citations_count=len(mp.evidence_chunk_ids),
                    total_citations_count=len(mp.citation_ids),
                    has_numeric_error=(not dt.numeric_grounded) if dt else False,
                )
            )

        gold_ans = _gold_answerable(gold)
        if not gold_ans:
            answer_ok = dec.decision == DecisionType.ABSTAIN
            correct_if_ans = False
        else:
            retained_ok = (
                all(c.gold_supported for c in eval_claims if c.claim_id in supported_set)
                and len(supported_set) > 0
            )
            correct_if_ans = retained_ok
            answer_ok = (dec.decision != DecisionType.ABSTAIN) and retained_ok

        gold_answerable_flags.append(gold_ans)
        gold_correct_if_answered.append(correct_if_ans)

        records.append(
            EvaluatedQueryRecord(
                query_id=gold.question_id,
                config_name=config_name,
                category=gold.category.value,
                gold_answerable=gold_ans,
                predicted_decision=dec.decision,
                answer_is_correct=answer_ok,
                verification_latency_ms=rep.total_verification_latency_ms,
                claims=eval_claims,
            )
        )
        per_query.append({
            "question_id": gold.question_id,
            "category": gold.category.value,
            "gold_answerable": gold_ans,
            "decision": dec.decision.value,
            "answer_is_correct": answer_ok,
            "reason": dec.reason,
            "latency_ms": rep.total_verification_latency_ms,
            "num_claims": len(eval_claims),
            "supported_claims": len(supported_set),
        })

    rc_sweep = sweep_risk_coverage(
        reports=reports,
        gold_answerable=gold_answerable_flags,
        gold_correct_if_answered=gold_correct_if_answered,
    )

    return {
        "metrics": compute_evaluation_metrics(records),
        "risk_coverage": rc_sweep,
        "records": records,
        "per_query": per_query,
    }


def run_e0_to_e3(
    cached_records: Sequence[CachedGenerationRecord],
    gold_items: Sequence[BenchmarkItem],
    split_filter: Optional[str] = None,
    nli_verifier: Optional[LocalNLIVerifier] = None,
) -> Dict[str, Any]:
    """Runs E0-E3 comparison over aligned cached generations and gold benchmark items."""
    cache_by_id = {c.question_id: c for c in cached_records}
    paired: List[tuple[CachedGenerationRecord, BenchmarkItem]] = []
    for gold in gold_items:
        if split_filter and gold.split.value != split_filter:
            continue
        if gold.question_id in cache_by_id:
            paired.append((cache_by_id[gold.question_id], gold))

    if not paired:
        raise ValueError("No overlapping question_ids found between cached generations and gold items.")

    e0_records = [_eval_e0_record(c, g) for c, g in paired]
    e0_metrics = compute_evaluation_metrics(e0_records)

    e1 = _eval_verification_config(paired, "E1", use_nli=False, use_deterministic=True, use_abstention=True, nli_verifier=None)
    e2 = _eval_verification_config(paired, "E2", use_nli=True, use_deterministic=False, use_abstention=True, nli_verifier=nli_verifier)
    e3 = _eval_verification_config(paired, "E3", use_nli=True, use_deterministic=True, use_abstention=True, nli_verifier=nli_verifier)

    # Paired statistical tests (E3 vs E0, E1, E2)
    e0_correct = [r.answer_is_correct for r in e0_records]
    e1_correct = [r.answer_is_correct for r in e1["records"]]
    e2_correct = [r.answer_is_correct for r in e2["records"]]
    e3_correct = [r.answer_is_correct for r in e3["records"]]

    stat_tests = {
        "E3_vs_E0_accuracy": {
            "bootstrap_ci": paired_bootstrap_ci([float(x) for x in e0_correct], [float(x) for x in e3_correct]),
            "mcnemar": mcnemar_test(e0_correct, e3_correct),
        },
        "E3_vs_E1_accuracy": {
            "bootstrap_ci": paired_bootstrap_ci([float(x) for x in e1_correct], [float(x) for x in e3_correct]),
            "mcnemar": mcnemar_test(e1_correct, e3_correct),
        },
        "E3_vs_E2_accuracy": {
            "bootstrap_ci": paired_bootstrap_ci([float(x) for x in e2_correct], [float(x) for x in e3_correct]),
            "mcnemar": mcnemar_test(e2_correct, e3_correct),
        },
    }

    return {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "split": split_filter or "all",
        "num_queries": len(paired),
        "configs": {
            "E0_baseline": {
                "metrics": e0_metrics,
                "per_query": [
                    {
                        "question_id": r.query_id,
                        "category": r.category,
                        "gold_answerable": r.gold_answerable,
                        "decision": r.predicted_decision.value,
                        "answer_is_correct": r.answer_is_correct,
                        "latency_ms": r.verification_latency_ms,
                    }
                    for r in e0_records
                ],
            },
            "E1_deterministic": {
                "metrics": e1["metrics"],
                "risk_coverage": e1["risk_coverage"],
                "per_query": e1["per_query"],
            },
            "E2_nli": {
                "metrics": e2["metrics"],
                "risk_coverage": e2["risk_coverage"],
                "per_query": e2["per_query"],
            },
            "E3_combined": {
                "metrics": e3["metrics"],
                "risk_coverage": e3["risk_coverage"],
                "per_query": e3["per_query"],
            },
        },
        "statistical_tests": stat_tests,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run E0-E3 verification experiments on cached outputs.")
    parser.add_argument("--cache", required=True, help="CachedGenerationRecord JSONL.")
    parser.add_argument("--gold", required=True, help="BenchmarkItem JSONL.")
    parser.add_argument("--split", default=None, help="Optional split filter: dev, calibration, or test.")
    parser.add_argument("--out", default=os.path.join(REPO_ROOT, "research", "results", "tables", "experiment_results.json"))
    args = parser.parse_args()

    cached = load_cached_generations_jsonl(args.cache)
    gold = load_benchmark_jsonl(args.gold)
    nli = LocalNLIVerifier(local_files_only=True)
    nli.load()
    nli.verify_pair("warmup", "Timer T300 is 100 ms.", "Timer T300 is 100 ms.", "warmup")

    summary = run_e0_to_e3(cached, gold, split_filter=args.split, nli_verifier=nli)
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print(f"Saved E0-E3 results to {args.out}")


if __name__ == "__main__":
    main()
