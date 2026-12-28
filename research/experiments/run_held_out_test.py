"""
Single Final Frozen Held-Out Test Evaluation (`n=30` verified test questions, `126` verified claims).

Strictly consumes:
  - Frozen v2 verifier (asserts exact SHA-256 match with `frozen_calibration_v2_config.json`)
  - Frozen calibration thresholds (`min_supported_ratio=1.0`, `abstain_on_critical_failure=True`)
  - Locked `test` questions (`natural_questions_batch20.jsonl` + `natural_questions_batch30.jsonl`, `split == 'test'`)
  - Cached E0 generations (`research/results/raw/test_e0_generations.jsonl`)
  - Verified blind generated-claim annotations (`research/data/gold_labels/test_claim_audit_draft.jsonl`)
  - Verified 64-entry joint gold-claim coverage mapping (`research/data/gold_labels/test_joint_gold_coverage.json`)

Controlled stress-test evaluation is kept strictly separate. Never modifies the verifier,
never tunes thresholds, never regenerates answers, and never alters the gold benchmark.
"""

import hashlib
import json
import os
import platform
import resource
import subprocess
import sys
import time
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

os.environ.setdefault("HF_HUB_OFFLINE", "1")
os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")
os.environ.setdefault("MPLCONFIGDIR", "/tmp/matplotlib_cache")

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from research.data.benchmark_schema import DatasetSplit, load_benchmark_jsonl
from research.evaluation.claim_audit import load_claim_annotations_jsonl
from research.evaluation.joint_coverage import load_joint_coverage_mapping
from research.evaluation.plots import plot_latency_comparison, plot_metric_comparison, plot_risk_coverage
from research.evaluation.run_experiments import run_e0_to_e5
from research.experiments.baseline_cache import load_cached_generations_jsonl
from research.verification.nli_verifier import LocalNLIVerifier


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


def _category_breakdown(configs: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
    target_cfgs = ["E0_baseline", "E1_guardrails_baseline", "E2_nli_only_baseline", "E4_combined_verification", "E5_combined_abstention"]
    out: Dict[str, Dict[str, Any]] = {}
    for cname in target_cfgs:
        by_cat: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        for row in configs[cname]["per_query"]:
            by_cat[row["category"]].append(row)
        out[cname] = {}
        for cat in sorted(by_cat.keys()):
            rows = by_cat[cat]
            n = len(rows)
            answered = [r for r in rows if r["decision"] != "abstain"]
            ans_err = sum(1 for r in answered if not r["answer_is_correct"])
            correct_dec = sum(1 for r in rows if r["answer_is_correct"])
            out[cname][cat] = {
                "n": n,
                "answered": len(answered),
                "abstained": n - len(answered),
                "coverage": round(len(answered) / n, 4) if n else 0.0,
                "selective_risk": round(ans_err / len(answered), 4) if answered else None,
                "answer_accuracy": round(correct_dec / n, 4) if n else 0.0,
            }
    return out


def _plot_category_breakdown(cat_data: Dict[str, Dict[str, Any]], out_path: Path) -> None:
    cfgs = ["E0_baseline", "E1_guardrails_baseline", "E2_nli_only_baseline", "E5_combined_abstention"]
    labels_short = {"E0_baseline": "E0", "E1_guardrails_baseline": "E1", "E2_nli_only_baseline": "E2 (NLI)", "E5_combined_abstention": "E5 (Frozen v2)"}
    cats = sorted(cat_data["E0_baseline"].keys())
    x = list(range(len(cats)))
    width = 0.2

    fig, ax = plt.subplots(figsize=(10.5, 4.9))
    for i, cname in enumerate(cfgs):
        vals = [cat_data[cname][c]["answer_accuracy"] for c in cats]
        offsets = [xi + (i - 1.5) * width for xi in x]
        ax.bar(offsets, vals, width=width, label=labels_short[cname])

    ax.set_ylim(0.0, 1.12)
    ax.set_xticks(x)
    ax.set_xticklabels([c.replace("_", "\n") for c in cats], fontsize=8)
    ax.set_ylabel("Answer Accuracy (incl. correct abstentions)")
    ax.set_title("Held-Out Test Split (n=30): Category-Level Answer Accuracy")
    ax.legend(fontsize=8.5, loc="upper right", frameon=True)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    fig.tight_layout()
    fig.savefig(out_path, dpi=300)
    plt.close(fig)


def main() -> None:
    tables_dir = REPO_ROOT / "research" / "results" / "tables"
    figs_dir = REPO_ROOT / "research" / "results" / "figures"
    tables_dir.mkdir(parents=True, exist_ok=True)
    figs_dir.mkdir(parents=True, exist_ok=True)

    frozen_cfg_path = REPO_ROOT / "research" / "results" / "frozen_calibration_v2_config.json"
    frozen_cfg = json.loads(frozen_cfg_path.read_text(encoding="utf-8"))
    actual_ver_hash = _verifier_code_hash()
    expected_ver_hash = frozen_cfg["verifier_code_sha256"]
    assert actual_ver_hash == expected_ver_hash, (
        f"VERIFIER CODE DRIFT DETECTED! expected={expected_ver_hash}, actual={actual_ver_hash}"
    )

    frozen_ratio = float(frozen_cfg["selected_min_supported_ratio"])
    frozen_crit = bool(frozen_cfg["selected_abstain_on_critical_failure"])
    assert frozen_ratio == 1.0 and frozen_crit is True, f"Unexpected frozen config: {frozen_ratio}, {frozen_crit}"

    b20_path = REPO_ROOT / "research" / "data" / "questions" / "natural_questions_batch20.jsonl"
    b30_path = REPO_ROOT / "research" / "data" / "questions" / "natural_questions_batch30.jsonl"
    cache_path = REPO_ROOT / "research" / "results" / "raw" / "test_e0_generations.jsonl"
    audit_path = REPO_ROOT / "research" / "data" / "gold_labels" / "test_claim_audit_draft.jsonl"
    jc_path = REPO_ROOT / "research" / "data" / "gold_labels" / "test_joint_gold_coverage.json"

    test_gold = [
        it
        for p in (b20_path, b30_path)
        for it in load_benchmark_jsonl(str(p))
        if it.split == DatasetSplit.TEST
    ]
    assert len(test_gold) == 30
    cached = load_cached_generations_jsonl(str(cache_path))
    assert len(cached) == 30
    claim_anns = load_claim_annotations_jsonl(str(audit_path))
    assert len(claim_anns) == 126
    joint_file = load_joint_coverage_mapping(str(jc_path), require_verified=True)
    assert sum(len(v) for v in joint_file.questions.values()) == 64

    nli = LocalNLIVerifier(local_files_only=True)
    t_load0 = time.perf_counter()
    nli.load()
    nli.verify_pair("warmup", "Timer T300 is 100 ms.", "Timer T300 is 100 ms.", "warmup")
    nli_load_ms = round((time.perf_counter() - t_load0) * 1000.0, 2)

    t_run0 = time.perf_counter()
    summary = run_e0_to_e5(
        cached_records=cached,
        gold_items=test_gold,
        claim_annotations=claim_anns,
        joint_coverage_map=joint_file.questions,
        split_filter="test",
        evidence_mode="retrieved",
        require_verified=True,
        allow_positional_fallback=False,
        nli_verifier=nli,
        min_supported_ratio=frozen_ratio,
    )
    total_run_s = round(time.perf_counter() - t_run0, 2)

    rss_raw = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak_rss_mb = round(rss_raw / (1024 * 1024), 2) if sys.platform == "darwin" else round(rss_raw / 1024, 2)

    for label, cfg_obj in summary["configs"].items():
        cfg_obj["decision_rates"] = _rate_breakdown(cfg_obj["per_query"])

    # Verdict & rejection-reason counts for E4_combined
    verdict_counts = Counter()
    reason_counts = Counter()
    for tr in summary["configs"]["E4_combined_verification"]["raw_traces"]:
        for cv in tr["combined_claim_results"]:
            verdict_counts[cv["verdict"]] += 1
            for rr in cv.get("rejected_reasons", []):
                reason_counts[rr] += 1

    cat_breakdown = _category_breakdown(summary["configs"])

    summary["category_breakdown"] = cat_breakdown
    summary["e4_verdict_counts"] = dict(verdict_counts)
    summary["e4_rejection_reason_counts"] = dict(reason_counts.most_common())
    summary["aurc_comparability_note"] = (
        "AURC values integrated over different coverage intervals (aurc_coverage_span) "
        "are NOT directly comparable; always report the span alongside AURC."
    )
    summary["provenance"] = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "git_head": _git_head(),
        "verifier_code_sha256": actual_ver_hash,
        "matched_frozen_v2_config": True,
        "frozen_min_supported_ratio": frozen_ratio,
        "frozen_abstain_on_critical_failure": frozen_crit,
        "inputs_sha256": {
            "natural_questions_batch20.jsonl": _sha256_file(b20_path),
            "natural_questions_batch30.jsonl": _sha256_file(b30_path),
            "test_e0_generations.jsonl": _sha256_file(cache_path),
            "test_claim_audit_draft.jsonl": _sha256_file(audit_path),
            "test_joint_gold_coverage.json": _sha256_file(jc_path),
            "frozen_calibration_v2_config.json": _sha256_file(frozen_cfg_path),
        },
        "environment": {
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "machine": platform.machine(),
            "nli_model": nli.model_name,
            "nli_model_revision": getattr(nli, "model_revision", None),
            "nli_device": getattr(nli, "device", "unknown"),
            "nli_load_plus_warmup_ms": nli_load_ms,
            "total_held_out_runtime_s": total_run_s,
            "peak_rss_mb": peak_rss_mb,
        },
    }

    res_path = tables_dir / "held_out_test_e0_e5_results.json"
    res_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")

    # Compact metrics/stats JSON (without raw_traces) for fast reading & paper drafting
    compact = {
        k: v for k, v in summary.items() if k != "configs"
    }
    compact["configs"] = {
        cname: {ck: cv for ck, cv in cobj.items() if ck != "raw_traces"}
        for cname, cobj in summary["configs"].items()
    }
    compact_path = tables_dir / "held_out_test_summary_metrics.json"
    compact_path.write_text(json.dumps(compact, indent=2) + "\n", encoding="utf-8")

    # Generate 300 DPI plots
    plot_metric_comparison(
        summary["configs"],
        str(figs_dir / "held_out_test_metric_comparison.png"),
        title="Held-Out Test Split (n=30, 126 claims): Frozen v2 Evaluation",
    )
    plot_risk_coverage(
        summary["configs"],
        str(figs_dir / "held_out_test_risk_coverage.png"),
        title="Held-Out Test Split Risk-Coverage Curves (note differing spans)",
    )
    plot_latency_comparison(
        summary["configs"],
        str(figs_dir / "held_out_test_latency_comparison.png"),
        title="Held-Out Test Split Mean Verification Latency (ms)",
    )
    _plot_category_breakdown(cat_breakdown, figs_dir / "held_out_test_category_breakdown.png")

    print(f"Saved {res_path}")
    print(f"Saved {compact_path}")
    print(f"Runtime: {total_run_s}s | NLI load+warmup: {nli_load_ms}ms | Peak RSS: {peak_rss_mb} MB")
    print(f"Verifier SHA-256 verified match: {actual_ver_hash}")


if __name__ == "__main__":
    main()
