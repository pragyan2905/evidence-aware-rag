"""
Reproducible Calibration-Split Experiment & Pre-Registered Threshold Sweep.

Strictly uses ONLY:
  - 20 verified calibration questions (`batch20` + `batch30`, filtered to `split == 'calibration'`)
  - 20 cached E0 RAG generations (`calibration_e0_generations.jsonl`)
  - 79 verified generated-claim annotations (`calibration_claim_audit_draft.jsonl`)
  - 43 verified joint gold-claim coverage entries (`calibration_joint_gold_coverage.json`)

Never accesses the `test` split, never calls external APIs, and never modifies
`research/verification/*`.
"""

import argparse
import hashlib
import json
import os
import platform
import resource
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Tuple

os.environ.setdefault("HF_HUB_OFFLINE", "1")
os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")
os.environ.setdefault("MPLCONFIGDIR", "/tmp/matplotlib_cache")

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from research.data.benchmark_schema import DatasetSplit, load_benchmark_jsonl
from research.evaluation.claim_audit import (
    factual_correctness_to_optional_bool,
    index_claim_annotations,
    is_claim_supported_label,
    load_claim_annotations_jsonl,
)
from research.evaluation.joint_coverage import (
    compute_joint_gold_claim_coverage,
    load_joint_coverage_mapping,
)
from research.evaluation.metrics import EvaluatedClaimRecord, EvaluatedQueryRecord, compute_evaluation_metrics
from research.evaluation.plots import plot_metric_comparison, plot_risk_coverage
from research.evaluation.run_experiments import run_e0_to_e5
from research.experiments.baseline_cache import load_cached_generations_jsonl
from research.verification.combined_verifier import decide_combined_abstention
from research.verification.nli_verifier import LocalNLIVerifier
from research.verification.schemas import CombinedClaimVerification, DecisionType

THRESHOLDS = [0.0, 0.25, 0.50, 0.75, 1.0]
CRIT_BLOCKS = [True, False]
RISK_TARGET = 0.10


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _verifier_code_hash() -> str:
    h = hashlib.sha256()
    ver_dir = REPO_ROOT / "research" / "verification"
    for p in sorted(ver_dir.glob("*.py")):
        h.update(p.name.encode("utf-8"))
        h.update(p.read_bytes())
    return h.hexdigest()


def _git_head() -> str:
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO_ROOT, text=True).strip()
    except Exception:
        return "unknown"


def _rate_breakdown(per_query: List[Dict[str, Any]]) -> Dict[str, Any]:
    n = len(per_query)
    full = sum(1 for r in per_query if r["decision"] == "answer")
    part = sum(1 for r in per_query if r["decision"] == "partial_answer")
    abst = sum(1 for r in per_query if r["decision"] == "abstain")
    return {
        "full_answer_count": full,
        "partial_answer_count": part,
        "abstain_count": abst,
        "full_answer_rate": round(full / n, 4) if n else 0.0,
        "partial_answer_rate": round(part / n, 4) if n else 0.0,
        "abstention_rate": round(abst / n, 4) if n else 0.0,
    }


def _evaluate_e5_point(
    e5_traces: List[Dict[str, Any]],
    cal_by_id: Dict[str, Any],
    claim_ann_index: Dict[Tuple[str, str], Any],
    joint_map: Dict[str, Any],
    min_supported_ratio: float,
    abstain_on_critical_failure: bool,
) -> Dict[str, Any]:
    records: List[EvaluatedQueryRecord] = []
    per_query: List[Dict[str, Any]] = []
    answered = 0
    unsupported_claim_ans = 0
    unans_answered = 0

    for trace in e5_traces:
        orig_q = trace["claim_extraction"]["original_answer"]
        cleaned_ans = trace["claim_extraction"]["cleaned_answer"]
        q_claims_raw = trace["claim_extraction"]["claims"]
        # Re-hydrate CombinedClaimVerification objects directly from saved E5 trace (zero NLI calls)
        comb = [CombinedClaimVerification.model_validate(c) for c in trace["combined_claim_results"]]
        dec = decide_combined_abstention(
            claim_verifications=comb,
            cleaned_answer=cleaned_ans,
            min_supported_ratio=min_supported_ratio,
            abstain_on_critical_failure=abstain_on_critical_failure,
        )
        # Recover question_id via matching claim text hash against cached/trace mapping
        qid = trace["_question_id"]
        gold = cal_by_id[qid]
        gold_ans = gold.expected_behavior != DecisionType.ABSTAIN
        sup_set = set(dec.supported_claim_ids)

        entailed_gold_count = sum(1 for gc in gold.gold_claims if is_claim_supported_label(gc.support_label))
        matched_gold_ids: set[str] = set()
        eval_claims: List[EvaluatedClaimRecord] = []
        has_unsupp_retained = False

        for cl in q_claims_raw:
            cid = cl["claim_id"]
            ann = claim_ann_index[(qid, cid)]
            sup = is_claim_supported_label(ann.retrieved_evidence_supported)
            fact_ok = factual_correctness_to_optional_bool(ann.factually_correct)
            cit_sup = ann.citation_supported
            comp_rel = ann.completeness_tag == "essential_gold_match"
            mg_id = ann.matched_gold_claim_id
            pred_sup = cid in sup_set

            if dec.decision != DecisionType.ABSTAIN and pred_sup:
                if (not sup) or (fact_ok is False):
                    has_unsupp_retained = True
                if comp_rel and mg_id:
                    matched_gold_ids.add(mg_id)

            eval_claims.append(
                EvaluatedClaimRecord(
                    claim_id=cid,
                    gold_supported=sup,
                    predicted_supported=pred_sup,
                    gold_label=ann.retrieved_evidence_supported.value,
                    gold_factually_correct=fact_ok,
                    gold_evidence_supported=sup,
                    gold_citation_supported=cit_sup,
                    completeness_relevant=comp_rel,
                )
            )

        if dec.decision != DecisionType.ABSTAIN:
            answered += 1
            if not gold_ans:
                unans_answered += 1
            if has_unsupp_retained or not gold_ans:
                unsupported_claim_ans += 1

        comp_recall = (
            round(len(matched_gold_ids) / entailed_gold_count, 4)
            if entailed_gold_count > 0
            else None
        )
        ans_ok = (dec.decision == DecisionType.ABSTAIN) if not gold_ans else (
            dec.decision != DecisionType.ABSTAIN and not has_unsupp_retained and len(sup_set) > 0
        )

        records.append(
            EvaluatedQueryRecord(
                query_id=qid,
                source_group=gold.source_group or qid,
                config_name="E5",
                category=gold.category.value,
                gold_answerable=gold_ans,
                predicted_decision=dec.decision,
                answer_is_correct=ans_ok,
                gold_claim_recall=comp_recall,
                verification_latency_ms=trace["total_verification_latency_ms"],
                retained_claim_ids=[] if dec.decision == DecisionType.ABSTAIN else sorted(sup_set),
                claims=eval_claims,
            )
        )
        per_query.append({
            "question_id": qid,
            "decision": dec.decision.value,
            "answer_is_correct": ans_ok,
            "gold_answerable": gold_ans,
            "has_unsupported_retained_claim": has_unsupp_retained,
            "gold_claim_recall": comp_recall,
            "supported_claims": len(sup_set),
            "num_claims": len(q_claims_raw),
            "reason": dec.reason,
        })

    m = compute_evaluation_metrics(records)
    jc = compute_joint_gold_claim_coverage(records, joint_map)
    rates = _rate_breakdown(per_query)
    emp_risk = round(unsupported_claim_ans / answered, 4) if answered > 0 else None

    return {
        "min_supported_ratio": min_supported_ratio,
        "abstain_on_critical_failure": abstain_on_critical_failure,
        "answered_queries": answered,
        "unsupported_claim_answered_queries": unsupported_claim_ans,
        "unanswerable_answered_queries": unans_answered,
        "answer_coverage": m["answer_coverage"],
        "empirical_unsupported_claim_risk": emp_risk,
        "meets_10pct_target": (emp_risk is not None and emp_risk <= RISK_TARGET),
        "strict_completeness_recall": m["answer_completeness_recall"],
        "joint_micro_coverage": jc["micro_joint_coverage"],
        "joint_macro_coverage": jc["macro_joint_coverage"],
        "covered_gold_claims": jc["covered_gold_claims"],
        "total_gold_claims": jc["total_gold_claims"],
        "rates": rates,
        "metrics": m,
        "joint_gold_claim_coverage": jc,
        "per_query": per_query,
    }


def _plot_threshold_sweep(points: List[Dict[str, Any]], selected: Dict[str, Any], out_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(7.5, 4.8))
    for crit in [True, False]:
        sub = sorted([p for p in points if p["abstain_on_critical_failure"] == crit], key=lambda x: x["min_supported_ratio"])
        xs = [p["min_supported_ratio"] for p in sub]
        covs = [p["answer_coverage"] for p in sub]
        risks = [p["empirical_unsupported_claim_risk"] if p["empirical_unsupported_claim_risk"] is not None else float("nan") for p in sub]
        lbl = f"crit_block={crit}"
        ax.plot(xs, covs, marker="o", linewidth=2, label=f"Coverage ({lbl})")
        ax.plot(xs, risks, marker="s", linestyle="--", linewidth=1.8, label=f"Unsupported Risk ({lbl})")

    ax.axhline(RISK_TARGET, color="crimson", linestyle=":", linewidth=1.5, label="10% Risk Target")
    ax.axvline(selected["min_supported_ratio"], color="gray", linestyle="-.", linewidth=1.2, label=f"Selected ratio={selected['min_supported_ratio']}")
    ax.set_xlabel("min_supported_ratio threshold")
    ax.set_ylabel("Rate")
    ax.set_ylim(-0.03, 1.05)
    ax.set_title("E5 Calibration Threshold Sweep (n=20 calibration queries)")
    ax.grid(True, linestyle=":", alpha=0.6)
    ax.legend(fontsize=7.5, loc="best")
    fig.tight_layout()
    fig.savefig(out_path, dpi=300)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run calibration split evaluation and threshold sweep.")
    parser.add_argument("--tag", default="", help="Optional suffix tag for outputs (e.g., 'v2').")
    args = parser.parse_args()
    sfx = f"_{args.tag.strip()}" if args.tag.strip() else ""

    tables_dir = REPO_ROOT / "research" / "results" / "tables"
    figs_dir = REPO_ROOT / "research" / "results" / "figures"
    tables_dir.mkdir(parents=True, exist_ok=True)
    figs_dir.mkdir(parents=True, exist_ok=True)

    b20_path = REPO_ROOT / "research" / "data" / "questions" / "natural_questions_batch20.jsonl"
    b30_path = REPO_ROOT / "research" / "data" / "questions" / "natural_questions_batch30.jsonl"
    cache_path = REPO_ROOT / "research" / "results" / "raw" / "calibration_e0_generations.jsonl"
    audit_path = REPO_ROOT / "research" / "data" / "gold_labels" / "calibration_claim_audit_draft.jsonl"
    jc_path = REPO_ROOT / "research" / "data" / "gold_labels" / "calibration_joint_gold_coverage.json"

    # Strictly load ONLY calibration items; never expose or pass test items
    cal_gold = [
        it
        for p in (b20_path, b30_path)
        for it in load_benchmark_jsonl(str(p))
        if it.split == DatasetSplit.CALIBRATION
    ]
    assert len(cal_gold) == 20
    cal_by_id = {it.question_id: it for it in cal_gold}
    cached = load_cached_generations_jsonl(str(cache_path))
    claim_anns = load_claim_annotations_jsonl(str(audit_path))
    joint_file = load_joint_coverage_mapping(str(jc_path), require_verified=True)

    nli = LocalNLIVerifier(local_files_only=True)
    t_load0 = time.perf_counter()
    nli.load()
    nli.verify_pair("warmup", "Timer T300 is 100 ms.", "Timer T300 is 100 ms.", "warmup")
    nli_load_ms = round((time.perf_counter() - t_load0) * 1000.0, 2)

    t_run0 = time.perf_counter()
    summary = run_e0_to_e5(
        cached_records=cached,
        gold_items=cal_gold,
        claim_annotations=claim_anns,
        joint_coverage_map=joint_file.questions,
        split_filter="calibration",
        evidence_mode="retrieved",
        require_verified=True,
        allow_positional_fallback=False,
        nli_verifier=nli,
        min_supported_ratio=0.50,
    )
    total_run_s = round(time.perf_counter() - t_run0, 2)

    # Peak RSS memory (macOS ru_maxrss is in bytes)
    rss_raw = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak_rss_mb = round(rss_raw / (1024 * 1024), 2) if sys.platform == "darwin" else round(rss_raw / 1024, 2)

    # Attach full/partial/abstain breakdown to every config
    for label, cfg_obj in summary["configs"].items():
        cfg_obj["decision_rates"] = _rate_breakdown(cfg_obj["per_query"])

    # Tag E5 raw traces with question_id in exact paired order for zero-API sweep
    e5_cfg = summary["configs"]["E5_combined_abstention"]
    e5_traces = e5_cfg["raw_traces"]
    e5_pq = e5_cfg["per_query"]
    assert len(e5_traces) == len(e5_pq) == 20
    for tr, pq in zip(e5_traces, e5_pq):
        tr["_question_id"] = pq["question_id"]

    claim_ann_index = index_claim_annotations(claim_anns, require_verified=True)

    # Execute pre-registered 10-point sweep (5 ratios x 2 critical-block flags)
    sweep_points: List[Dict[str, Any]] = []
    for crit in CRIT_BLOCKS:
        for thr in THRESHOLDS:
            pt = _evaluate_e5_point(
                e5_traces=e5_traces,
                cal_by_id=cal_by_id,
                claim_ann_index=claim_ann_index,
                joint_map=joint_file.questions,
                min_supported_ratio=thr,
                abstain_on_critical_failure=crit,
            )
            sweep_points.append(pt)

    # Selection strictly following pre-registered rules in experimental_protocol.md Section 11
    feasible = [p for p in sweep_points if p["answered_queries"] >= 1 and p["meets_10pct_target"]]
    target_met = len(feasible) > 0
    if feasible:
        selected = max(
            feasible,
            key=lambda p: (
                p["answer_coverage"],
                p["joint_micro_coverage"] or 0.0,
                -(p["empirical_unsupported_claim_risk"] if p["empirical_unsupported_claim_risk"] is not None else 1.0),
                p["strict_completeness_recall"] or 0.0,
                1 if p["abstain_on_critical_failure"] else 0,
                p["min_supported_ratio"],
            ),
        )
        selection_note = "Selected highest-coverage feasible operating point meeting empirical <=10% risk target."
    else:
        nonempty = [p for p in sweep_points if p["answered_queries"] >= 1]
        selected = max(
            nonempty,
            key=lambda p: (
                -(p["empirical_unsupported_claim_risk"] if p["empirical_unsupported_claim_risk"] is not None else 1.0),
                p["answer_coverage"],
                p["joint_micro_coverage"] or 0.0,
                1 if p["abstain_on_critical_failure"] else 0,
                p["min_supported_ratio"],
            ),
        )
        selection_note = "NO candidate satisfied empirical <=10% unsupported-claim risk target; reporting lowest-risk non-empty point as diagnostic reference only."

    provenance = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "git_head": _git_head(),
        "verifier_code_sha256": _verifier_code_hash(),
        "inputs_sha256": {
            "calibration_e0_generations.jsonl": _sha256_file(cache_path),
            "calibration_claim_audit_draft.jsonl": _sha256_file(audit_path),
            "calibration_joint_gold_coverage.json": _sha256_file(jc_path),
        },
        "environment": {
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "machine": platform.machine(),
            "nli_model": nli.model_name,
            "nli_model_revision": getattr(nli, "model_revision", None),
            "nli_device": getattr(nli, "device", "unknown"),
            "nli_load_plus_warmup_ms": nli_load_ms,
            "total_calibration_runtime_s": total_run_s,
            "peak_rss_mb": peak_rss_mb,
        },
    }
    summary["provenance"] = provenance

    # Save complete raw results
    res_path = tables_dir / f"calibration{sfx}_e0_e5_results.json"
    with open(res_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    sweep_out = {
        "provenance": provenance,
        "risk_target": RISK_TARGET,
        "candidate_grid": {
            "min_supported_ratio": THRESHOLDS,
            "abstain_on_critical_failure": CRIT_BLOCKS,
        },
        "target_met": target_met,
        "selection_note": selection_note,
        "selected_operating_point": {
            k: v for k, v in selected.items() if k not in {"per_query", "joint_gold_claim_coverage"}
        },
        "all_points": [
            {k: v for k, v in p.items() if k not in {"per_query", "joint_gold_claim_coverage"}}
            for p in sweep_points
        ],
    }
    sweep_path = tables_dir / f"calibration{sfx}_threshold_sweep.json"
    with open(sweep_path, "w", encoding="utf-8") as f:
        json.dump(sweep_out, f, indent=2)

    frozen_cfg = {
        "frozen_at_utc": provenance["timestamp_utc"],
        "version_tag": args.tag.strip() or "v1",
        "calibration_split_size": 20,
        "calibration_claims_size": 79,
        "git_head": provenance["git_head"],
        "verifier_code_sha256": provenance["verifier_code_sha256"],
        "inputs_sha256": provenance["inputs_sha256"],
        "risk_target_empirical": RISK_TARGET,
        "target_met_on_calibration": target_met,
        "selected_min_supported_ratio": selected["min_supported_ratio"],
        "selected_abstain_on_critical_failure": selected["abstain_on_critical_failure"],
        "selection_note": selection_note,
        "warning": (
            "Empirical target on n=20 calibration split; NOT a statistically guaranteed finite-sample risk bound. "
            + ("Calibration split informed v2 development; it is no longer an independent assessment of v2 performance." if args.tag.strip() == "v2" else "")
        ).strip(),
    }
    frozen_path = REPO_ROOT / "research" / "results" / f"frozen_calibration{sfx}_config.json"
    with open(frozen_path, "w", encoding="utf-8") as f:
        json.dump(frozen_cfg, f, indent=2)

    # Generate plots
    plot_title_sfx = f" ({args.tag.strip()})" if args.tag.strip() else ""
    plot_metric_comparison(
        summary["configs"],
        str(figs_dir / f"calibration{sfx}_metric_comparison.png"),
        title=f"Calibration Split (n=20){plot_title_sfx}: E0-E5 & E4_unscoped",
    )
    plot_risk_coverage(
        summary["configs"],
        str(figs_dir / f"calibration{sfx}_risk_coverage.png"),
        title=f"Calibration Split Risk-Coverage Curves{plot_title_sfx}",
    )
    _plot_threshold_sweep(sweep_points, selected, figs_dir / f"calibration{sfx}_threshold_sweep.png")

    print(f"Saved {res_path}")
    print(f"Saved {sweep_path}")
    print(f"Saved {frozen_path}")
    print(f"Target met (<=10% risk): {target_met} | Selected: min_supported_ratio={selected['min_supported_ratio']}, abstain_on_critical_failure={selected['abstain_on_critical_failure']}")
    print(f"Runtime: {total_run_s}s | NLI load+warmup: {nli_load_ms}ms | Peak RSS: {peak_rss_mb} MB")


if __name__ == "__main__":
    main()
