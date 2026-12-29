"""
Part L — Generate Publication-Quality Figures (PDF, SVG, and 300-DPI PNG).

Generates all 7 required figures using colourblind-friendly Okabe-Ito palette
from verified historical audit tables and draft stress-benchmark metadata.
"""

import os
os.environ.setdefault("MPLCONFIGDIR", "/tmp/matplotlib_cache")

import csv
import json
from collections import Counter
from research.utility_study.configs import DATA_DIR, FIGURES_DIR, REPO_ROOT, RESULTS_DIR

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Okabe-Ito colourblind-friendly palette
OKABE = ["#000000", "#E69F00", "#56B4E9", "#009E73", "#F0E442", "#0072B2", "#D55E00", "#CC79A7"]


def _save(fig, stem: str) -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    for ext in ("png", "pdf", "svg"):
        fig.savefig(FIGURES_DIR / f"{stem}.{ext}", dpi=300, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    recomp = json.loads((RESULTS_DIR / "historical_metrics_recomputed.json").read_text(encoding="utf-8"))
    trans = json.loads((RESULTS_DIR / "verification_utility_transitions.json").read_text(encoding="utf-8"))
    raw_res = json.loads((REPO_ROOT / "research" / "results" / "tables" / "fresh_test_40_heldout_results.json").read_text(encoding="utf-8"))
    claim_cs = json.loads((RESULTS_DIR / "claim_cost_sensitivity.json").read_text(encoding="utf-8"))
    dist = json.loads((DATA_DIR / "stress_benchmark_distribution.json").read_text(encoding="utf-8"))

    # Fig 1: Verification utility comparison (Useful Coverage vs False Abstention Rate)
    order = ["E0", "E1", "E2", "E5_v2", "V3_cal_C12"]
    lbls = ["E0\n(Raw)", "E1\n(Det.)", "E2\n(NLI)", "E5_v2\n(v2)", "V3_cal\n(C12)"]
    u_cov = [recomp[c]["useful_answer_coverage"] * 100.0 for c in order]
    f_abs = [recomp[c]["false_abstention"] / 34.0 * 100.0 for c in order]
    fig, ax = plt.subplots(figsize=(7.2, 4.2), dpi=300)
    x = list(range(len(order)))
    ax.bar([i - 0.18 for i in x], u_cov, width=0.36, label="Useful Answer Coverage (n=40)", color=OKABE[3])
    ax.bar([i + 0.18 for i in x], f_abs, width=0.36, label="False Abstention Rate (n=34)", color=OKABE[6])
    ax.set_xticks(x); ax.set_xticklabels(lbls, fontsize=9)
    ax.set_ylabel("Percentage (%)"); ax.set_ylim(0, 102)
    ax.set_title("Fig 1. Verification Utility vs. False Abstention (Held-Out n=40)", fontweight="bold", fontsize=10.5)
    ax.grid(axis="y", linestyle=":", alpha=0.5); ax.legend(fontsize=8.5, loc="upper left")
    _save(fig, "fig1_verification_utility_comparison")

    # Fig 2: Answer transition analysis relative to E0
    e0_t = [t for t in trans if t["baseline_id"] == "E0"]
    tlbls = [f"E0->{t['verifier_id']}" for t in e0_t]
    fig, ax = plt.subplots(figsize=(8.0, 4.2), dpi=300)
    tx = list(range(len(e0_t)))
    both_u = [t["both_useful"] for t in e0_t]
    lost_u = [t["baseline_only_useful_lost"] for t in e0_t]
    rec_u = [t["verifier_only_useful_recovered"] for t in e0_t]
    non_u = [t["both_non_useful"] for t in e0_t]
    ax.bar(tx, both_u, color=OKABE[3], label="Preserved Useful")
    ax.bar(tx, lost_u, bottom=both_u, color=OKABE[6], label="Lost Useful")
    ax.bar(tx, rec_u, bottom=[a + b for a, b in zip(both_u, lost_u)], color=OKABE[2], label="Newly Recovered")
    ax.bar(tx, non_u, bottom=[a + b + c for a, b, c in zip(both_u, lost_u, rec_u)], color="#CBD5E1", label="Remaining Non-Useful")
    ax.set_xticks(tx); ax.set_xticklabels(tlbls, rotation=15, fontsize=8.5)
    ax.set_ylabel("Number of Questions (out of 40)"); ax.set_ylim(0, 46)
    ax.set_title("Fig 2. Paired Question-Level Transitions Relative to E0 (n=40)", fontweight="bold", fontsize=10.5)
    ax.legend(fontsize=8, ncol=2, loc="upper center"); ax.grid(axis="y", linestyle=":", alpha=0.5)
    _save(fig, "fig2_answer_transition_analysis")

    # Fig 3: False-rejection taxonomy (V3_cal_C12, n=46 rejected entailed claims)
    with (RESULTS_DIR / "false_rejection_taxonomy.csv").open(encoding="utf-8") as f:
        tax = list(csv.DictReader(f))
    tc = Counter(r["fusion_rule"] for r in tax).most_common()
    fig, ax = plt.subplots(figsize=(8.0, 4.4), dpi=300)
    names = [k for k, _ in tc][::-1]
    vals = [v for _, v in tc][::-1]
    ax.barh(names, vals, color=OKABE[5])
    for i, v in enumerate(vals):
        ax.text(v + 0.4, i, f"{v} ({100*v/len(tax):.1f}%)", va="center", fontsize=8.5)
    ax.set_xlabel("Rejected Gold-Supported Claims (n=46)")
    ax.set_xlim(0, max(vals) + 8)
    ax.set_title("Fig 3. V3_cal_C12 False-Rejection Taxonomy by Final Rule (n=46)", fontweight="bold", fontsize=10.5)
    ax.grid(axis="x", linestyle=":", alpha=0.5)
    _save(fig, "fig3_false_rejection_taxonomy")

    # Fig 4: Cost-sensitive break-even analysis (Delta U vs prevalence, fixed conditional rates)
    prevs = [0.005, 0.01, 0.02, 0.05, 0.10, 0.15, 0.20, 0.30, 0.40, 0.50]
    fig, ax = plt.subplots(figsize=(7.6, 4.4), dpi=300)
    for cid, col, ls in [("E1", OKABE[3], "-"), ("E2", OKABE[2], "--"), ("E5_v2", OKABE[1], ":"), ("V3_cal_C12", OKABE[6], "-.")]:
        d = claim_cs[cid]
        r, fr = d["detection_rate_r"], d["false_rejection_rate_f"]
        ys = [(p * r * 1.0 - (1.0 - p) * fr * 1.0) for p in prevs]
        ax.plot([p * 100 for p in prevs], ys, marker="o", markersize=4, color=col, linestyle=ls, linewidth=1.8, label=f"{cid} (r={r:.2f}, f={fr:.2f})")
    ax.axhline(0.0, color="#334155", linewidth=1.0, linestyle="--")
    ax.set_xlabel("Unsupported Claim Prevalence p (%) [Fixed-Rate Sensitivity]")
    ax.set_ylabel("Incremental Utility Delta U (Ce/Cr = 1)")
    ax.set_title("Fig 4. Cost-Sensitive Claim Utility vs. Prevalence (Equal Error Cost)", fontweight="bold", fontsize=10.2)
    ax.grid(True, linestyle=":", alpha=0.5); ax.legend(fontsize=8)
    _save(fig, "fig4_cost_breakeven_analysis")

    # Fig 5: Reliability vs Usefulness scatter
    fig, ax = plt.subplots(figsize=(7.6, 4.4), dpi=300)
    pts = ["E0", "E1", "E2", "E5_v2", "NLI_policy", "NLI_recheck", "V3_base", "V3_cal_C12"]
    offs = {
        "E0": (-8.0, 1.8), "E1": (-8.0, -3.2), "E2": (1.5, 1.5), "E5_v2": (1.5, 0.8),
        "NLI_policy": (-8.0, 4.8), "NLI_recheck": (2.0, 1.8), "V3_base": (-9.0, -3.2), "V3_cal_C12": (1.5, 5.2),
    }
    for idx, cid in enumerate(pts):
        m = recomp[cid]
        cx = m["useful_answer_coverage"] * 100.0
        ry = (m["empirical_selective_risk"] or 0.0) * 100.0
        ax.scatter(cx, ry, s=(180 if cid == "V3_cal_C12" else 90), color=OKABE[idx % len(OKABE)], edgecolors="black", zorder=4, marker=("*" if cid == "V3_cal_C12" else "o"))
        dx, dy = offs[cid]
        ax.annotate(f"{cid} ({m['risk_numerator']}/{m['risk_denominator']})", xy=(cx, ry), xytext=(cx + dx, ry + dy), fontsize=8,
                    arrowprops=(dict(arrowstyle="-", color="#64748b", lw=0.6) if ry < 1.0 else None))
    ax.set_xlabel("Useful Answer Coverage (%, n=40)")
    ax.set_ylabel("Empirical Selective Risk (%)")
    ax.set_xlim(0, 88); ax.set_ylim(-5, 32)
    ax.set_title("Fig 5. Empirical Selective Risk vs. Useful Coverage (Denominators Annotated)", fontweight="bold", fontsize=10.2)
    ax.grid(True, linestyle=":", alpha=0.5)
    _save(fig, "fig5_reliability_vs_usefulness")

    # Fig 6: Verification latency separated from retrieval & generation
    ret_ms = raw_res["rag_baseline_latency_ms"]["retrieval"]["mean_ms"]
    gen_ms = raw_res["rag_baseline_latency_ms"]["generation_constrained_v3"]["mean_ms"]
    fig, ax = plt.subplots(figsize=(7.6, 4.2), dpi=300)
    lcfgs = ["E0", "E1", "E5_v2", "V3_base", "V3_cal_C12", "NLI_recheck"]
    ver_vals = [recomp[c]["mean_verification_latency_ms"] for c in lcfgs]
    ax.bar(lcfgs, [ret_ms] * len(lcfgs), color="#94A3B8", label="Retrieval (mean 8.44s)")
    ax.bar(lcfgs, [gen_ms] * len(lcfgs), bottom=[ret_ms] * len(lcfgs), color="#CBD5E1", label="Generation (mean 4.87s)")
    ax.bar(lcfgs, ver_vals, bottom=[ret_ms + gen_ms] * len(lcfgs), color=OKABE[6], label="Verification Overhead")
    ax.set_ylabel("Mean Latency (ms / query)"); ax.set_ylim(0, 18500)
    ax.set_title("Fig 6. End-to-End Pipeline Latency Breakdown (n=40)", fontweight="bold", fontsize=10.5)
    ax.legend(fontsize=8.2, ncol=3, loc="upper left"); ax.grid(axis="y", linestyle=":", alpha=0.5)
    _save(fig, "fig6_verification_latency")

    # Fig 7: Controlled benchmark distribution (draft_unverified)
    mut_items = sorted(dist["by_mutation_type"].items(), key=lambda kv: kv[1])
    fig, ax = plt.subplots(figsize=(8.0, 4.8), dpi=300)
    ax.barh([k for k, _ in mut_items], [v for _, v in mut_items], color=OKABE[2])
    for i, (_, v) in enumerate(mut_items):
        ax.text(v + 0.5, i, str(v), va="center", fontsize=8)
    ax.set_xlabel("Number of Draft Cases (Total n=187 across 22 Parents / 21 Clusters)")
    ax.set_title("Fig 7. Controlled Technical Verification Benchmark Distribution (draft_unverified)", fontweight="bold", fontsize=10.0)
    ax.grid(axis="x", linestyle=":", alpha=0.5)
    _save(fig, "fig7_controlled_benchmark_distribution")
    print("Generated all 7 figures (PNG + PDF + SVG) in", FIGURES_DIR)


if __name__ == "__main__":
    main()
