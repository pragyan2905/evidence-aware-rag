"""
Single Final Frozen Held-Out Evaluation (`FTST-001`–`FTST-040`, `n=40`)

Strictly enforces:
  1. Fail-closed pre-execution gate (`verify_heldout_pre_execution_integrity`) verifying
     frozen v2 (`research/verification/`), frozen v3 core, frozen `evaluation.py`,
     frozen `C12` policy (`policy_sha256: c2ec2ca7...`), benchmark split purity & clause
     isolation, cached generations alignment, verified dual-extraction annotations
     (`legacy_v2`: 70, `v3.0`: 62), and verified joint-coverage mappings (67 each).
  2. Executes all 9 pre-registered configurations uncached:
     - Legacy baselines (`legacy_v2`): `E0`, `E1`, `E2`, `E5_v2`
     - V3 ablations + frozen winner (`v3.0`): `NLI_policy`, `NLI_recheck`, `V3_base`,
       `V3_full`, `V3_cal_C12`
  3. Computes grouped paired bootstrap CIs, exact McNemar tests, category breakdowns,
     latency distributions, detailed failure/decision traces, and 4 publication-ready figures.
  4. Never modifies verifier code, thresholds, benchmark labels, or cached generations.
"""

import os
os.environ.setdefault("MPLCONFIGDIR", "/tmp/matplotlib_cache")

import hashlib
import json
import statistics
import sys
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))
sys.path.insert(0, str(REPO_ROOT / "existing_application"))

from research.data.benchmark_schema import AnnotationStatus, BenchmarkItem, DatasetSplit, GoldClaimSupport
from research.evaluation.joint_coverage import load_joint_coverage_mapping
from research.evaluation.statistical_tests import grouped_paired_bootstrap_ci, mcnemar_test
from research.experiments.baseline_cache import CachedGenerationRecord, load_cached_generations_jsonl
from research.experiments.run_v3_calibration_and_eval import (
    FROZEN_C12_POLICY_SHA256,
    FROZEN_V2_SHA256,
    FROZEN_V3_CORE_10_SHA256,
    FROZEN_V3_EVAL_SHA256,
    LEGACY_CONFIG_IDS,
    V3_ABLATION_CONFIG_IDS,
    _dir_py_sha256,
    _load_annotations_jsonl,
    _load_benchmark_jsonl,
    _v3_core_sha256,
    verify_heldout_pre_execution_integrity,
)
from research.v3.configs import V3_CONFIGS, policy_sha256
from research.v3.disagreement_recheck import clear_recheck_cache
from research.v3.evaluation import (
    LEGACY_EXTRACTION_VERSION,
    V3ClaimAnnotationRecord,
    evaluate_v3_reports,
    validate_v3_annotation_integrity,
)
from research.v3.pipeline import run_v3_pipeline
from research.v3.schemas import EXTRACTION_VERSION, V3ConfigPolicy, V3DecisionType, V3VerificationReport
from research.verification.nli_verifier import LocalNLIVerifier


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _percentile(sorted_vals: Sequence[float], q: float) -> float:
    if not sorted_vals:
        return 0.0
    if len(sorted_vals) == 1:
        return float(sorted_vals[0])
    pos = q * (len(sorted_vals) - 1)
    lo = int(pos)
    hi = min(len(sorted_vals) - 1, lo + 1)
    frac = pos - lo
    return float(sorted_vals[lo] * (1.0 - frac) + sorted_vals[hi] * frac)


def _latency_stats(vals: Sequence[float]) -> Dict[str, float]:
    s = sorted(float(v) for v in vals)
    return {
        "n": len(s),
        "mean_ms": round(statistics.mean(s), 2) if s else 0.0,
        "median_ms": round(statistics.median(s), 2) if s else 0.0,
        "p95_ms": round(_percentile(s, 0.95), 2) if s else 0.0,
        "min_ms": round(s[0], 2) if s else 0.0,
        "max_ms": round(s[-1], 2) if s else 0.0,
    }


def _per_query_vectors(
    items: Sequence[BenchmarkItem],
    reports: Dict[str, V3VerificationReport],
    ann_idx: Dict[Tuple[str, str], V3ClaimAnnotationRecord],
    jc_map: Dict[str, Any],
) -> Dict[str, Dict[str, Any]]:
    """Computes exact per-query binary/count outcomes mirroring evaluate_v3_reports()."""
    per_q: Dict[str, Dict[str, Any]] = {}
    for it in items:
        qid = it.question_id
        rep = reports[qid]
        sel = rep.selective_answer
        entailed_gold = {
            gc.claim_id for gc in it.gold_claims
            if gc.support_label in {GoldClaimSupport.ENTAILED, GoldClaimSupport.SUPPORTED}
        }
        gold_answerable = (it.expected_behavior.value != "abstain")
        retained_set = set(sel.retained_claim_ids)

        retained_anns: List[V3ClaimAnnotationRecord] = []
        retained_supported_ids: set[str] = set()
        matched_gold_ids: set[str] = set()
        claim_traces: List[Dict[str, Any]] = []
        for cv in rep.claim_verifications:
            ann = ann_idx[(qid, cv.claim_id)]
            gold_sup = ann.retrieved_evidence_supported in {GoldClaimSupport.ENTAILED, GoldClaimSupport.SUPPORTED}
            jc_fact = True if ann.factually_correct == "true" else (False if ann.factually_correct == "false" else None)
            in_retained = (sel.decision != V3DecisionType.ABSTAIN and cv.claim_id in retained_set)
            if in_retained:
                retained_anns.append(ann)
                if gold_sup and (jc_fact is not False):
                    retained_supported_ids.add(cv.claim_id)
                if ann.completeness_tag == "essential_gold_match" and ann.matched_gold_claim_id:
                    matched_gold_ids.add(ann.matched_gold_claim_id)
            claim_traces.append({
                "claim_id": cv.claim_id,
                "accepted_for_retention": bool(cv.accepted_for_retention),
                "verdict": cv.verdict.value,
                "fusion_rule": cv.fusion_rule,
                "reasons": list(cv.reasons),
                "recheck_triggered": bool(cv.recheck and cv.recheck.triggered),
                "recheck_note": cv.recheck.note if cv.recheck else None,
                "nli_label": cv.nli_label,
                "nli_entailment": round(float(cv.nli_scores.get("entailment", 0.0)), 4) if cv.nli_scores else None,
                "nli_contradiction": round(float(cv.nli_scores.get("contradiction", 0.0)), 4) if cv.nli_scores else None,
                "safeguards": {k: {"status": v.status, "severity": v.severity, "reason": v.reason} for k, v in cv.safeguards.items()},
                "original_citation_valid": bool(cv.original_citation_valid),
                "repaired_evidence_ids": list(cv.repaired_evidence_ids),
                "evidence_ids": list(cv.evidence_ids),
                "gold_retrieved_supported": bool(gold_sup),
                "gold_evidence_label": ann.retrieved_evidence_supported.value,
                "gold_factually_correct": ann.factually_correct,
                "gold_citation_supported": bool(ann.citation_supported),
                "gold_completeness_tag": ann.completeness_tag,
                "matched_gold_claim_id": ann.matched_gold_claim_id,
            })

        joint_satisfied: set[str] = set()
        if qid in jc_map and sel.decision != V3DecisionType.ABSTAIN:
            for entry in jc_map[qid]:
                if any(bool(s) and all(cid in retained_supported_ids for cid in s) for s in entry.sufficient_claim_sets):
                    joint_satisfied.add(entry.gold_claim_id)

        effective_gold = matched_gold_ids | joint_satisfied
        abstained = (sel.decision == V3DecisionType.ABSTAIN or not sel.emitted_text.strip())
        all_faithful = (
            bool(retained_anns)
            and all(
                a.retrieved_evidence_supported in {GoldClaimSupport.ENTAILED, GoldClaimSupport.SUPPORTED}
                for a in retained_anns
                if a.completeness_tag != "header"
            )
        )
        has_disclosure = ("Unresolved" in sel.emitted_text or bool(sel.unresolved_notes))

        outcome = ""
        useful_correct = False
        strict_full_correct = False
        faithful_or_correct_abstain = False

        if not gold_answerable:
            if sel.decision == V3DecisionType.ABSTAIN:
                outcome = "correct_abstention"
                faithful_or_correct_abstain = True
            else:
                outcome = f"incorrect_{sel.decision.value}_unanswerable"
        elif abstained:
            outcome = "false_abstention"
        else:
            faithful_or_correct_abstain = bool(all_faithful)
            if sel.decision == V3DecisionType.ANSWER:
                strict_full_correct = bool(all_faithful and entailed_gold and (matched_gold_ids >= entailed_gold))
                if all_faithful and entailed_gold and (effective_gold >= entailed_gold):
                    outcome = "full_answer_correct"
                    useful_correct = True
                else:
                    outcome = "incorrect_full_answer"
            else:
                if all_faithful and bool(effective_gold) and has_disclosure:
                    outcome = "valid_partial_answer"
                    useful_correct = True
                else:
                    outcome = "incorrect_partial_answer"

        per_q[qid] = {
            "question_id": qid,
            "source_group": it.source_group or qid,
            "category": it.category.value,
            "gold_answerable": gold_answerable,
            "expected_behavior": it.expected_behavior.value,
            "predicted_decision": sel.decision.value,
            "retained_claim_ids": list(sel.retained_claim_ids),
            "outcome": outcome,
            "useful_correct": useful_correct,
            "strict_full_correct": strict_full_correct,
            "faithful_or_correct_abstain": faithful_or_correct_abstain,
            "all_faithful": (all_faithful if (gold_answerable and not abstained) else False),
            "abstention_reason": sel.reason,
            "total_latency_ms": round(float(rep.total_latency_ms), 2),
            "stage_latency_ms": {k: round(float(v), 2) for k, v in (rep.stage_latency_ms or {}).items()},
            "claims": claim_traces,
        }
    return per_q


def _make_figures(results: Dict[str, Any], per_q_by_cfg: Dict[str, Dict[str, Dict[str, Any]]], cached_recs: Sequence[CachedGenerationRecord]) -> List[str]:
    fig_dir = REPO_ROOT / "research" / "results" / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    cfgs = results["configurations"]
    order = ["E0", "E1", "E2", "E5_v2", "NLI_policy", "NLI_recheck", "V3_base", "V3_full", "V3_cal_C12"]
    labels = ["E0\n(Raw)", "E1\n(Det.)", "E2\n(NLI)", "E5_v2\n(v2)", "NLI\nPolicy", "NLI\nRecheck", "V3\nBase", "V3\nFull", "V3_cal\n(C12)"]
    colors = ["#6b7280", "#9ca3af", "#60a5fa", "#3b82f6", "#f59e0b", "#fb923c", "#14b8a6", "#10b981", "#047857"]
    out_paths: List[str] = []

    # 1. Risk vs Coverage Trade-off (Joint & Strict Useful Answer Coverage vs Empirical Selective Risk)
    fig, ax = plt.subplots(figsize=(9.5, 5.8), dpi=300)
    for cid, lbl, col in zip(order, labels, colors):
        m = cfgs[cid]["metrics"]
        cov = m["overall_useful_answer_coverage"] * 100.0
        risk = (m["empirical_selective_risk"] or 0.0) * 100.0
        r_den = m["risk_denominator"]
        r_num = m["risk_numerator"]
        marker = "*" if cid == "V3_cal_C12" else ("s" if cid in LEGACY_CONFIG_IDS else "o")
        msize = 260 if cid == "V3_cal_C12" else 110
        ax.scatter(cov, risk, s=msize, color=col, edgecolors="black", linewidths=1.0, zorder=4, marker=marker)
        dx, dy = (1.2, 0.8)
        if cid in {"V3_base", "V3_cal_C12"}:
            dx, dy = (-7.5, 1.5 if cid == "V3_cal_C12" else -2.8)
        elif cid == "E1":
            dx, dy = (-5.5, -2.5)
        ax.annotate(
            f"{cid} ({r_num}/{r_den})",
            (cov, risk),
            xytext=(cov + dx, risk + dy),
            fontsize=8.5,
            fontweight=("bold" if cid == "V3_cal_C12" else "normal"),
        )
    ax.axhline(10.0, color="#dc2626", linestyle="--", linewidth=1.2, label="Calibration 10% Risk Target")
    ax.set_xlabel("Overall Useful Answer Coverage (Joint Gold Completeness, %)", fontsize=10.5)
    ax.set_ylabel("Empirical Selective Risk on Answered Queries (%)", fontsize=10.5)
    ax.set_title("Held-Out Test (n=40): Risk–Coverage Trade-Off Across Frozen Baselines & V3 Ablations", fontsize=11.5, fontweight="bold")
    ax.set_xlim(0, 88)
    ax.set_ylim(-2, 42)
    ax.grid(True, linestyle=":", alpha=0.5)
    ax.legend(loc="upper left", fontsize=9)
    fig.tight_layout()
    p1 = fig_dir / "fresh_test_40_risk_coverage.png"
    fig.savefig(p1, dpi=300)
    plt.close(fig)
    out_paths.append(str(p1))

    # 2. Multi-Panel Bar Comparison
    fig, axes = plt.subplots(1, 2, figsize=(13.5, 5.2), dpi=300)
    x = list(range(len(order)))
    w = 0.27
    useful_j = [cfgs[c]["metrics"]["overall_useful_answer_coverage"] * 100.0 for c in order]
    useful_s = [cfgs[c]["metrics"]["strict_overall_useful_answer_coverage"] * 100.0 for c in order]
    rej_u = [(cfgs[c]["metrics"]["unanswerable_rejection_rate"] or 0.0) * 100.0 for c in order]
    axes[0].bar([i - w for i in x], useful_j, width=w, label="Useful Cov (Joint)", color="#0f766e")
    axes[0].bar(x, useful_s, width=w, label="Useful Cov (Strict)", color="#5eead4")
    axes[0].bar([i + w for i in x], rej_u, width=w, label="Unans. Rejection (n=6)", color="#f97316")
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(labels, fontsize=8)
    axes[0].set_ylabel("Percentage (%)", fontsize=10)
    axes[0].set_ylim(0, 108)
    axes[0].set_title("Answer Coverage & Unanswerable Rejection (n=40)", fontsize=10.5, fontweight="bold")
    axes[0].grid(axis="y", linestyle=":", alpha=0.5)
    axes[0].legend(fontsize=8)

    bal_acc = [(cfgs[c]["metrics"]["claim_balanced_accuracy"] or 0.0) * 100.0 for c in order]
    cl_f1 = [(cfgs[c]["metrics"]["claim_f1"] or 0.0) * 100.0 for c in order]
    faith = [(cfgs[c]["metrics"]["retained_answer_faithfulness"] or 0.0) * 100.0 for c in order]
    axes[1].bar([i - w for i in x], faith, width=w, label="Retained Faithfulness", color="#2563eb")
    axes[1].bar(x, bal_acc, width=w, label="Claim Balanced Acc.", color="#7c3aed")
    axes[1].bar([i + w for i in x], cl_f1, width=w, label="Claim F1", color="#ec4899")
    axes[1].set_xticks(x)
    axes[1].set_xticklabels(labels, fontsize=8)
    axes[1].set_ylabel("Percentage (%)", fontsize=10)
    axes[1].set_ylim(0, 108)
    axes[1].set_title("Faithfulness & Claim Verification Performance", fontsize=10.5, fontweight="bold")
    axes[1].grid(axis="y", linestyle=":", alpha=0.5)
    axes[1].legend(fontsize=8, loc="lower right")
    fig.tight_layout()
    p2 = fig_dir / "fresh_test_40_metric_comparison.png"
    fig.savefig(p2, dpi=300)
    plt.close(fig)
    out_paths.append(str(p2))

    # 3. Category Breakdown (Useful Correct vs Faithful+Unsupp vs Correct Abstain vs False Abstain/Error)
    cats = ["conditional_requirement", "numeric_parameter", "insufficient_evidence", "direct_factual", "normative_modality", "entity_relationship"]
    cat_short = ["Conditional\n(n=19)", "Numeric\n(n=7)", "Insuff. Ev.\n(n=6)", "Direct\n(n=4)", "Modality\n(n=3)", "Entity Rel.\n(n=1)"]
    cmp_cfgs = ["E0", "E2", "E5_v2", "V3_base", "V3_cal_C12"]
    fig, ax = plt.subplots(figsize=(11.0, 5.2), dpi=300)
    cw = 0.16
    cx = list(range(len(cats)))
    ccols = ["#6b7280", "#60a5fa", "#3b82f6", "#14b8a6", "#047857"]
    for idx_c, cid in enumerate(cmp_cfgs):
        rates = []
        for cat in cats:
            qrows = [r for r in per_q_by_cfg[cid].values() if r["category"] == cat]
            if cat == "insufficient_evidence":
                ok = sum(1 for r in qrows if r["outcome"] == "correct_abstention")
            else:
                ok = sum(1 for r in qrows if r["useful_correct"])
            rates.append(100.0 * ok / len(qrows) if qrows else 0.0)
        offs = [i + (idx_c - 2) * cw for i in cx]
        ax.bar(offs, rates, width=cw, label=cid, color=ccols[idx_c])
    ax.set_xticks(cx)
    ax.set_xticklabels(cat_short, fontsize=9)
    ax.set_ylabel("Category Success Rate (%)*", fontsize=10)
    ax.set_ylim(0, 112)
    ax.set_title("Held-Out Category Breakdown (*Useful Coverage for Answerable; Abstention for Insufficient Evidence)", fontsize=10.5, fontweight="bold")
    ax.grid(axis="y", linestyle=":", alpha=0.5)
    ax.legend(fontsize=8.5, ncol=5, loc="upper right")
    fig.tight_layout()
    p3 = fig_dir / "fresh_test_40_category_breakdown.png"
    fig.savefig(p3, dpi=300)
    plt.close(fig)
    out_paths.append(str(p3))

    # 4. Verification Latency vs End-to-End Retrieval+Generation Baseline
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.8), dpi=300)
    ver_cfgs = ["E1", "E2", "E5_v2", "NLI_policy", "NLI_recheck", "V3_base", "V3_full", "V3_cal_C12"]
    ver_means = [statistics.mean(r["total_latency_ms"] for r in per_q_by_cfg[c].values()) for c in ver_cfgs]
    ver_meds = [statistics.median(r["total_latency_ms"] for r in per_q_by_cfg[c].values()) for c in ver_cfgs]
    vx = list(range(len(ver_cfgs)))
    axes[0].bar([i - 0.18 for i in vx], ver_means, width=0.36, label="Mean (ms)", color="#2563eb")
    axes[0].bar([i + 0.18 for i in vx], ver_meds, width=0.36, label="Median (ms)", color="#93c5fd")
    axes[0].set_xticks(vx)
    axes[0].set_xticklabels(ver_cfgs, rotation=25, ha="right", fontsize=8.5)
    axes[0].set_ylabel("Verification Latency (ms / query)", fontsize=10)
    axes[0].set_title("Uncached Verification Latency (M4 CPU/MPS DeBERTa)", fontsize=10.5, fontweight="bold")
    axes[0].grid(axis="y", linestyle=":", alpha=0.5)
    axes[0].legend(fontsize=8.5)

    ret_mean = statistics.mean(float(r.retrieval_latency_ms) for r in cached_recs)
    gen_mean = statistics.mean(float(r.generation_latency_ms) for r in cached_recs)
    c12_mean = statistics.mean(r["total_latency_ms"] for r in per_q_by_cfg["V3_cal_C12"].values())
    axes[1].bar(["E0 (Ret+Gen)", "E5_v2 (Ret+Gen+Ver)", "V3_cal_C12 (Ret+Gen+Ver)"], [ret_mean + gen_mean, ret_mean + gen_mean + cfgs["E5_v2"]["metrics"]["mean_latency_ms"], ret_mean + gen_mean + c12_mean], color="#94a3b8", label="Cached Ret (8.44s) + Gen (4.87s)")
    axes[1].bar(["E0 (Ret+Gen)", "E5_v2 (Ret+Gen+Ver)", "V3_cal_C12 (Ret+Gen+Ver)"], [0.0, cfgs["E5_v2"]["metrics"]["mean_latency_ms"], c12_mean], bottom=[ret_mean + gen_mean] * 3, color="#047857", label="Verification Overhead")
    axes[1].set_ylabel("End-to-End Mean Latency (ms / query)", fontsize=10)
    axes[1].set_title("Verification Overhead Relative to RAG Pipeline", fontsize=10.5, fontweight="bold")
    axes[1].grid(axis="y", linestyle=":", alpha=0.5)
    axes[1].legend(fontsize=8.5)
    fig.tight_layout()
    p4 = fig_dir / "fresh_test_40_latency_comparison.png"
    fig.savefig(p4, dpi=300)
    plt.close(fig)
    out_paths.append(str(p4))

    return out_paths


def main() -> None:
    bench_path = REPO_ROOT / "research" / "data" / "questions" / "fresh_test_40_verified.jsonl"
    cache_path = REPO_ROOT / "research" / "results" / "raw" / "fresh_test_40_generations.jsonl"
    leg_ann_path = REPO_ROOT / "research" / "data" / "gold_labels" / "fresh_test_40_legacy_claim_audit_verified.jsonl"
    v3_ann_path = REPO_ROOT / "research" / "data" / "gold_labels" / "fresh_test_40_v3_claim_audit_verified.jsonl"
    leg_jc_path = REPO_ROOT / "research" / "data" / "gold_labels" / "fresh_test_40_legacy_joint_coverage_verified.json"
    v3_jc_path = REPO_ROOT / "research" / "data" / "gold_labels" / "fresh_test_40_v3_joint_coverage_verified.json"
    pol_path = REPO_ROOT / "research" / "results" / "tables" / "fresh_calibration_frozen_v3_policy.json"

    items = _load_benchmark_jsonl(bench_path, require_verified=True)
    cached = load_cached_generations_jsonl(str(cache_path))
    leg_anns = _load_annotations_jsonl(leg_ann_path)
    v3_anns = _load_annotations_jsonl(v3_ann_path)
    leg_jc_file = load_joint_coverage_mapping(str(leg_jc_path), require_verified=True)
    v3_jc_file = load_joint_coverage_mapping(str(v3_jc_path), require_verified=True)
    cal_pol = V3ConfigPolicy.model_validate_json(pol_path.read_text(encoding="utf-8"))

    # Stage 1: Fail-closed pre-execution gate BEFORE any verifier call
    pre_gate = verify_heldout_pre_execution_integrity(
        benchmark_items=items,
        cached_records=cached,
        legacy_annotations=leg_anns,
        v3_annotations=v3_anns,
        calibrated_policy=cal_pol,
        legacy_jc_file=leg_jc_file,
        v3_jc_file=v3_jc_file,
        expected_split=DatasetSplit.TEST,
        expected_policy_sha256=FROZEN_C12_POLICY_SHA256,
        expected_v2_sha256=FROZEN_V2_SHA256,
        expected_v3_core_sha256=FROZEN_V3_CORE_10_SHA256,
        expected_v3_eval_sha256=FROZEN_V3_EVAL_SHA256,
        prior_benchmark_paths=[REPO_ROOT / "research" / "data" / "questions" / "fresh_calibration_20_verified.jsonl"],
        exclusion_manifest_path=REPO_ROOT / "research" / "data" / "questions" / "fresh_benchmark_exclusion_manifest.json",
    )
    print(f"Pre-execution integrity gate PASSED: {json.dumps(pre_gate)}", flush=True)

    # Stage 2: Load local NLI model (uncached runtime measurement)
    t_load0 = time.perf_counter()
    nli = LocalNLIVerifier(local_files_only=True)
    nli.load()
    nli_load_ms = round((time.perf_counter() - t_load0) * 1000.0, 2)
    print(f"Loaded LocalNLIVerifier model={nli.model_name} rev={nli.model_revision} device={getattr(nli, 'device', None)} in {nli_load_ms} ms", flush=True)

    configs_out: Dict[str, Any] = {}
    legacy_reports: Dict[str, V3VerificationReport] = {}
    v3_reports: Dict[str, V3VerificationReport] = {}
    per_q_by_cfg: Dict[str, Dict[str, Dict[str, Any]]] = {}
    raw_traces: Dict[str, Any] = {}

    for cid in LEGACY_CONFIG_IDS:
        pol = V3_CONFIGS[cid]
        reports = {
            rec.question_id: run_v3_pipeline(
                rec.question, rec.generated_answer, rec.selected_evidence,
                policy=pol, nli_verifier=(nli if pol.use_nli else None),
            )
            for rec in cached
        }
        if cid == "E5_v2":
            legacy_reports = reports
        ann_idx = validate_v3_annotation_integrity(
            items, cached, reports, leg_anns,
            require_verified=True, expected_extraction_version=LEGACY_EXTRACTION_VERSION,
        )
        metrics = evaluate_v3_reports(
            items, reports, ann_idx,
            joint_coverage_mapping=leg_jc_file.questions, cached_records=cached,
        )
        per_q = _per_query_vectors(items, reports, ann_idx, leg_jc_file.questions)
        per_q_by_cfg[cid] = per_q
        lat_stats = _latency_stats([r.total_latency_ms for r in reports.values()])
        configs_out[cid] = {
            "extraction_version": LEGACY_EXTRACTION_VERSION,
            "policy_sha256": policy_sha256(pol),
            "metrics": metrics,
            "latency_stats_ms": lat_stats,
        }
        raw_traces[cid] = {
            "per_query": per_q,
            "reports": {qid: rep.model_dump(mode="json") for qid, rep in reports.items()},
        }
        print(
            f"[{cid}] risk={metrics['risk_numerator']}/{metrics['risk_denominator']} ({metrics['empirical_selective_risk']}) "
            f"CP95_ub={metrics['clopper_pearson_95_upper']} useful={metrics['overall_useful_answer_coverage']} "
            f"strict={metrics['strict_overall_useful_answer_coverage']} rej={metrics['unanswerable_rejection_rate']} "
            f"balAcc={metrics['claim_balanced_accuracy']} lat_mean={lat_stats['mean_ms']}ms",
            flush=True,
        )

    v3_list: List[Tuple[str, V3ConfigPolicy]] = [(cid, V3_CONFIGS[cid]) for cid in V3_ABLATION_CONFIG_IDS]
    v3_list.append((cal_pol.config_id, cal_pol))
    for cid, pol in v3_list:
        clear_recheck_cache()
        reports = {
            rec.question_id: run_v3_pipeline(
                rec.question, rec.generated_answer, rec.selected_evidence,
                policy=pol, nli_verifier=nli,
            )
            for rec in cached
        }
        if cid == cal_pol.config_id:
            v3_reports = reports
        ann_idx = validate_v3_annotation_integrity(
            items, cached, reports, v3_anns,
            require_verified=True, expected_extraction_version=EXTRACTION_VERSION,
        )
        metrics = evaluate_v3_reports(
            items, reports, ann_idx,
            joint_coverage_mapping=v3_jc_file.questions, cached_records=cached,
        )
        per_q = _per_query_vectors(items, reports, ann_idx, v3_jc_file.questions)
        per_q_by_cfg[cid] = per_q
        lat_stats = _latency_stats([r.total_latency_ms for r in reports.values()])
        configs_out[cid] = {
            "extraction_version": EXTRACTION_VERSION,
            "policy_sha256": policy_sha256(pol),
            "metrics": metrics,
            "latency_stats_ms": lat_stats,
        }
        raw_traces[cid] = {
            "per_query": per_q,
            "reports": {qid: rep.model_dump(mode="json") for qid, rep in reports.items()},
        }
        print(
            f"[{cid}] risk={metrics['risk_numerator']}/{metrics['risk_denominator']} ({metrics['empirical_selective_risk']}) "
            f"CP95_ub={metrics['clopper_pearson_95_upper']} useful={metrics['overall_useful_answer_coverage']} "
            f"strict={metrics['strict_overall_useful_answer_coverage']} rej={metrics['unanswerable_rejection_rate']} "
            f"balAcc={metrics['claim_balanced_accuracy']} fb={metrics['fallback_triggered_total']} lat_mean={lat_stats['mean_ms']}ms",
            flush=True,
        )

    # Post-run gate with full dual-extraction report validation
    post_gate = verify_heldout_pre_execution_integrity(
        benchmark_items=items,
        cached_records=cached,
        legacy_annotations=leg_anns,
        v3_annotations=v3_anns,
        calibrated_policy=cal_pol,
        legacy_jc_file=leg_jc_file,
        v3_jc_file=v3_jc_file,
        legacy_reports=legacy_reports,
        v3_reports=v3_reports,
        expected_split=DatasetSplit.TEST,
        expected_policy_sha256=FROZEN_C12_POLICY_SHA256,
        expected_v2_sha256=FROZEN_V2_SHA256,
        expected_v3_core_sha256=FROZEN_V3_CORE_10_SHA256,
        expected_v3_eval_sha256=FROZEN_V3_EVAL_SHA256,
        prior_benchmark_paths=[REPO_ROOT / "research" / "data" / "questions" / "fresh_calibration_20_verified.jsonl"],
        exclusion_manifest_path=REPO_ROOT / "research" / "data" / "questions" / "fresh_benchmark_exclusion_manifest.json",
    )

    # Stage 3: Paired statistical tests comparing frozen winner V3_cal_C12 vs every baseline/ablation
    qids = [it.question_id for it in items]
    q_groups = [it.source_group or it.question_id for it in items]
    ans_qids = [it.question_id for it in items if per_q_by_cfg["V3_cal_C12"][it.question_id]["gold_answerable"]]
    ans_groups = [per_q_by_cfg["V3_cal_C12"][q]["source_group"] for q in ans_qids]

    target = cal_pol.config_id
    stat_tests: Dict[str, Any] = {"query_level_vs_C12": {}, "v3_claim_level_vs_C12": {}}
    for base_cid in ["E0", "E1", "E2", "E5_v2", "NLI_policy", "NLI_recheck", "V3_base", "V3_full"]:
        a_useful = [1.0 if per_q_by_cfg[base_cid][q]["useful_correct"] else 0.0 for q in qids]
        b_useful = [1.0 if per_q_by_cfg[target][q]["useful_correct"] else 0.0 for q in qids]
        a_rel = [1.0 if per_q_by_cfg[base_cid][q]["faithful_or_correct_abstain"] else 0.0 for q in qids]
        b_rel = [1.0 if per_q_by_cfg[target][q]["faithful_or_correct_abstain"] else 0.0 for q in qids]
        a_strict = [1.0 if per_q_by_cfg[base_cid][q]["strict_full_correct"] else 0.0 for q in qids]
        b_strict = [1.0 if per_q_by_cfg[target][q]["strict_full_correct"] else 0.0 for q in qids]
        a_ret = [0.0 if per_q_by_cfg[base_cid][q]["outcome"] == "false_abstention" else 1.0 for q in ans_qids]
        b_ret = [0.0 if per_q_by_cfg[target][q]["outcome"] == "false_abstention" else 1.0 for q in ans_qids]

        stat_tests["query_level_vs_C12"][base_cid] = {
            "useful_coverage": {
                "grouped_bootstrap_ci": grouped_paired_bootstrap_ci(q_groups, a_useful, b_useful),
                "mcnemar": mcnemar_test([bool(x) for x in a_useful], [bool(x) for x in b_useful]),
            },
            "system_reliability_faithful_or_correct_abstain": {
                "grouped_bootstrap_ci": grouped_paired_bootstrap_ci(q_groups, a_rel, b_rel),
                "mcnemar": mcnemar_test([bool(x) for x in a_rel], [bool(x) for x in b_rel]),
            },
            "strict_full_correctness": {
                "grouped_bootstrap_ci": grouped_paired_bootstrap_ci(q_groups, a_strict, b_strict),
                "mcnemar": mcnemar_test([bool(x) for x in a_strict], [bool(x) for x in b_strict]),
            },
            "answerable_retention_rate_n34": {
                "grouped_bootstrap_ci": grouped_paired_bootstrap_ci(ans_groups, a_ret, b_ret),
                "mcnemar": mcnemar_test([bool(x) for x in a_ret], [bool(x) for x in b_ret]),
            },
        }

    # Claim-level statistical tests within v3.0 extraction (n=62 claims, clustered by question_id)
    v3_claim_keys = [(a.question_id, a.claim_id) for a in v3_anns]
    v3_claim_groups = [q for q, _ in v3_claim_keys]
    target_claims = {(q, c["claim_id"]): c for q, qr in per_q_by_cfg[target].items() for c in qr["claims"]}
    b_cl_ok = [1.0 if (target_claims[k]["accepted_for_retention"] == target_claims[k]["gold_retrieved_supported"]) else 0.0 for k in v3_claim_keys]
    for base_cid in ["NLI_policy", "NLI_recheck", "V3_base", "V3_full"]:
        base_claims = {(q, c["claim_id"]): c for q, qr in per_q_by_cfg[base_cid].items() for c in qr["claims"]}
        a_cl_ok = [1.0 if (base_claims[k]["accepted_for_retention"] == base_claims[k]["gold_retrieved_supported"]) else 0.0 for k in v3_claim_keys]
        stat_tests["v3_claim_level_vs_C12"][base_cid] = {
            "claim_classification_accuracy": {
                "grouped_bootstrap_ci": grouped_paired_bootstrap_ci(v3_claim_groups, a_cl_ok, b_cl_ok),
                "mcnemar": mcnemar_test([bool(x) for x in a_cl_ok], [bool(x) for x in b_cl_ok]),
                "assumption_note": "mcnemar_exploratory_unadjusted_for_clustering; prefer grouped_bootstrap_ci",
            }
        }

    # Stage 4: Category breakdown & trivial baselines
    trivial_baselines = {
        "always_answer": {
            "description": "Identical to E0 under constrained_v3 (structural abstention = 0/40).",
            "total_answered": 40,
            "useful_coverage": configs_out["E0"]["metrics"]["overall_useful_answer_coverage"],
            "empirical_selective_risk": configs_out["E0"]["metrics"]["empirical_selective_risk"],
            "unanswerable_rejection_rate": 0.0,
            "false_abstention_rate": 0.0,
        },
        "always_abstain": {
            "description": "Trivial policy that abstains on every question.",
            "total_answered": 0,
            "useful_coverage": 0.0,
            "empirical_selective_risk": None,
            "clopper_pearson_95_upper": None,
            "unanswerable_rejection_rate": 1.0,
            "false_abstention_rate": 1.0,
            "correct_abstention": 6,
            "false_abstention": 34,
        },
    }

    cats = sorted({it.category.value for it in items})
    category_breakdown: Dict[str, Any] = {}
    for cat in cats:
        cat_qids = [it.question_id for it in items if it.category.value == cat]
        category_breakdown[cat] = {"n": len(cat_qids)}
        for cid in ["E0", "E1", "E2", "E5_v2", "NLI_policy", "NLI_recheck", "V3_base", "V3_full", target]:
            qrows = [per_q_by_cfg[cid][q] for q in cat_qids]
            category_breakdown[cat][cid] = {
                "full_correct": sum(1 for r in qrows if r["outcome"] == "full_answer_correct"),
                "valid_partial": sum(1 for r in qrows if r["outcome"] == "valid_partial_answer"),
                "incorrect_answered": sum(1 for r in qrows if r["outcome"].startswith("incorrect_")),
                "correct_abstain": sum(1 for r in qrows if r["outcome"] == "correct_abstention"),
                "false_abstain": sum(1 for r in qrows if r["outcome"] == "false_abstention"),
            }

    ret_lats = [float(r.retrieval_latency_ms) for r in cached]
    gen_lats = [float(r.generation_latency_ms) for r in cached]

    results_payload = {
        "split": "fresh_test",
        "n_questions": len(items),
        "dataset_sha256": _sha256(bench_path),
        "cached_generations_sha256": _sha256(cache_path),
        "legacy_annotations_sha256": _sha256(leg_ann_path),
        "v3_annotations_sha256": _sha256(v3_ann_path),
        "legacy_joint_coverage_sha256": _sha256(leg_jc_path),
        "v3_joint_coverage_sha256": _sha256(v3_jc_path),
        "frozen_v2_verifier_code_sha256": FROZEN_V2_SHA256,
        "frozen_v3_core_10_sha256": FROZEN_V3_CORE_10_SHA256,
        "frozen_v3_eval_sha256": FROZEN_V3_EVAL_SHA256,
        "calibrated_policy_sha256": FROZEN_C12_POLICY_SHA256,
        "heldout_pre_execution_gate": post_gate,
        "nli_model": {
            "model_name": nli.model_name,
            "model_revision": nli.model_revision,
            "device": str(getattr(nli, "device", "")),
            "load_latency_ms": nli_load_ms,
        },
        "rag_baseline_latency_ms": {
            "retrieval": _latency_stats(ret_lats),
            "generation_constrained_v3": _latency_stats(gen_lats),
        },
        "trivial_baselines": trivial_baselines,
        "configurations": configs_out,
        "statistical_tests": stat_tests,
        "category_breakdown": category_breakdown,
    }

    fig_paths = _make_figures(results_payload, per_q_by_cfg, cached)
    results_payload["figures"] = fig_paths

    res_path = REPO_ROOT / "research" / "results" / "tables" / "fresh_test_40_heldout_results.json"
    raw_path = REPO_ROOT / "research" / "results" / "raw" / "fresh_test_40_heldout_raw_traces.json"
    res_path.write_text(json.dumps(results_payload, indent=2) + "\n", encoding="utf-8")
    raw_path.write_text(json.dumps(raw_traces, indent=2) + "\n", encoding="utf-8")
    print(f"Saved held-out results -> {res_path}", flush=True)
    print(f"Saved raw traces -> {raw_path}", flush=True)
    print(f"Saved {len(fig_paths)} figures -> {fig_paths}", flush=True)


if __name__ == "__main__":
    main()
