"""
Generate statistical analyses, publication-ready figures, and an honest summary
report for the final locked 92-case controlled test-split evaluation.
"""

import os
os.environ.setdefault("MPLCONFIGDIR", "/tmp/matplotlib_cache")

import json
from collections import defaultdict
from pathlib import Path
from typing import Dict, List

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from research.utility_study.configs import FIGURES_DIR, MANIFESTS_DIR, REPORTS_DIR, RESULTS_DIR
from research.utility_study.statistical_analysis import holm_bonferroni, mcnemar_test

OKABE = ["#000000", "#E69F00", "#56B4E9", "#009E73", "#F0E442", "#0072B2", "#D55E00", "#CC79A7"]

SHORT_NAMES = {
    "E1": "E1\n(Det.)",
    "DeBERTa-MNLI": "DeBERTa\n(Raw)",
    "DeBERTa-MNLI+meta": "DeBERTa\n(+Meta)",
    "MiniCheck-Flan-T5-Large": "MiniCheck\n(Raw)",
    "MiniCheck-Flan-T5-Large+meta": "MiniCheck\n(+Meta)",
    "E5_v2": "E5_v2\n(Frozen)",
    "V3_cal_C12": "V3_cal_C12\n(Frozen)",
}


def _save(fig, stem: str) -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    for ext in ("png", "pdf", "svg"):
        fig.savefig(FIGURES_DIR / f"{stem}.{ext}", dpi=300, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    eval_path = RESULTS_DIR / "final_test_92_controlled_eval.json"
    traces_path = RESULTS_DIR / "final_test_92_controlled_eval_traces.jsonl"
    lock = json.loads((MANIFESTS_DIR / "final_benchmark_lock_manifest.json").read_text(encoding="utf-8"))
    data = json.loads(eval_path.read_text(encoding="utf-8"))
    traces = [json.loads(l) for l in traces_path.read_text(encoding="utf-8").splitlines() if l.strip()]

    by_v: Dict[str, Dict[str, dict]] = defaultdict(dict)
    for t in traces:
        by_v[t["verifier_name"]][t["stress_id"]] = t

    order = [
        "E1",
        "DeBERTa-MNLI",
        "DeBERTa-MNLI+meta",
        "MiniCheck-Flan-T5-Large",
        "MiniCheck-Flan-T5-Large+meta",
        "E5_v2",
        "V3_cal_C12",
    ]
    order = [k for k in order if k in data["results"]]

    # Paired McNemar tests (strict technical fidelity correctness per case)
    compare_pairs = [
        ("DeBERTa-MNLI", "DeBERTa-MNLI+meta"),
        ("MiniCheck-Flan-T5-Large", "MiniCheck-Flan-T5-Large+meta"),
        ("DeBERTa-MNLI", "MiniCheck-Flan-T5-Large"),
        ("E1", "V3_cal_C12"),
        ("E5_v2", "V3_cal_C12"),
        ("E1", "DeBERTa-MNLI"),
        ("E1", "MiniCheck-Flan-T5-Large"),
    ]
    mcnemar_rows = []
    raw_ps = []
    for a, b in compare_pairs:
        if a not in by_v or b not in by_v:
            continue
        ids = sorted(set(by_v[a]) & set(by_v[b]))
        a_ok = [bool(by_v[a][i]["predicted_support"] == by_v[a][i]["strict_technical_fidelity_supported"]) for i in ids]
        b_ok = [bool(by_v[b][i]["predicted_support"] == by_v[b][i]["strict_technical_fidelity_supported"]) for i in ids]
        mt = mcnemar_test(a_ok, b_ok)
        raw_ps.append(mt["p_value"])
        mcnemar_rows.append({"system_a": a, "system_b": b, "n": len(ids), **mt})
    adj_ps = holm_bonferroni(raw_ps)
    for row, ap in zip(mcnemar_rows, adj_ps):
        row["holm_bonferroni_p"] = ap

    stats_out = {
        "n_test_cases": data["n_evaluated_cases"],
        "n_meaningful_cases": data["n_meaningful_cases"],
        "n_clusters": data["gate"]["n_dependency_clusters"],
        "mcnemar_strict_accuracy_pairs": mcnemar_rows,
    }
    (RESULTS_DIR / "final_test_92_statistical_tests.json").write_text(
        json.dumps(stats_out, indent=2) + "\n", encoding="utf-8"
    )

    # Fig 8: Strict vs. Logical Balanced Accuracy + Unsupported Recall & Supported Acceptance
    fig, axes = plt.subplots(1, 2, figsize=(12.2, 4.6), dpi=300)
    x = list(range(len(order)))
    s_bal = [data["results"][k]["strict_technical_fidelity"]["metrics"]["balanced_accuracy"] * 100 for k in order]
    l_bal = [data["results"][k]["ordinary_logical_entailment"]["metrics"]["balanced_accuracy"] * 100 for k in order]
    axes[0].bar([i - 0.18 for i in x], s_bal, width=0.36, label="Strict Technical Fidelity", color=OKABE[5])
    axes[0].bar([i + 0.18 for i in x], l_bal, width=0.36, label="Ordinary Logical Entailment", color=OKABE[2])
    axes[0].set_xticks(x); axes[0].set_xticklabels([SHORT_NAMES[k] for k in order], fontsize=7.8)
    axes[0].set_ylim(0, 100); axes[0].set_ylabel("Balanced Accuracy (%)")
    axes[0].set_title("A. Dual-Target Balanced Accuracy (n=92)", fontweight="bold", fontsize=10)
    axes[0].axhline(50, color="#64748b", linestyle="--", lw=0.8)
    axes[0].grid(axis="y", linestyle=":", alpha=0.5); axes[0].legend(fontsize=8)

    u_rec = [data["results"][k]["strict_technical_fidelity"]["metrics"]["unsupported_recall"] * 100 for k in order]
    s_acc = [data["results"][k]["strict_technical_fidelity"]["metrics"]["supported_acceptance_rate"] * 100 for k in order]
    axes[1].bar([i - 0.18 for i in x], u_rec, width=0.36, label="Unsupported Recall (Catch Rate)", color=OKABE[6])
    axes[1].bar([i + 0.18 for i in x], s_acc, width=0.36, label="Supported Acceptance Rate", color=OKABE[3])
    axes[1].set_xticks(x); axes[1].set_xticklabels([SHORT_NAMES[k] for k in order], fontsize=7.8)
    axes[1].set_ylim(0, 105); axes[1].set_ylabel("Rate (%)")
    axes[1].set_title("B. Error Detection vs. Supported Acceptance (Strict)", fontweight="bold", fontsize=10)
    axes[1].grid(axis="y", linestyle=":", alpha=0.5); axes[1].legend(fontsize=8)
    _save(fig, "fig8_final_test_controlled_performance")

    # Fig 9: Mutation-level rejection rate heatmap
    all_muts = sorted({m for k in order for m in data["results"][k]["mutation_breakdown"].keys()})
    mat = []
    for mt in all_muts:
        row_vals = []
        for k in order:
            mb = data["results"][k]["mutation_breakdown"].get(mt, {})
            rr = mb.get("rejection_rate")
            row_vals.append(rr * 100.0 if rr is not None else 0.0)
        mat.append(row_vals)
    fig, ax = plt.subplots(figsize=(9.5, max(5.2, 0.36 * len(all_muts))), dpi=300)
    im = ax.imshow(mat, aspect="auto", cmap="YlOrRd", vmin=0, vmax=100)
    ax.set_xticks(range(len(order)))
    ax.set_xticklabels([SHORT_NAMES[k].replace("\n", " ") for k in order], rotation=22, ha="right", fontsize=8)
    ax.set_yticks(range(len(all_muts)))
    ylabels = [f"{mt} (n={data['results'][order[0]]['mutation_breakdown'][mt]['n_total']})" for mt in all_muts]
    ax.set_yticklabels(ylabels, fontsize=8)
    for i in range(len(all_muts)):
        for j in range(len(order)):
            v = mat[i][j]
            ax.text(j, i, f"{v:.0f}%", ha="center", va="center", fontsize=6.5, color=("white" if v > 55 else "black"))
    cbar = fig.colorbar(im, ax=ax, shrink=0.8)
    cbar.set_label("Rejection Rate (%)")
    ax.set_title("Fig 9. Mutation-Level Rejection Rates (Locked Test Split, n=92)", fontweight="bold", fontsize=10.5)
    _save(fig, "fig9_final_test_mutation_heatmap")

    # Fig 10: Contrastive pair outcomes (n=44 strict pairs)
    fig, ax = plt.subplots(figsize=(9.2, 4.5), dpi=300)
    px = list(range(len(order)))
    dist = [data["results"][k]["contrastive_pairs"]["correctly_distinguished"] for k in order]
    bacc = [data["results"][k]["contrastive_pairs"]["both_accepted"] for k in order]
    brej = [data["results"][k]["contrastive_pairs"]["both_rejected"] for k in order]
    rev = [data["results"][k]["contrastive_pairs"]["reversed"] for k in order]
    ax.bar(px, dist, color=OKABE[3], label="Correctly Distinguished (Sup ✓, Mut ✗)")
    ax.bar(px, bacc, bottom=dist, color=OKABE[1], label="Both Accepted")
    ax.bar(px, brej, bottom=[a + b for a, b in zip(dist, bacc)], color="#94A3B8", label="Both Rejected")
    ax.bar(px, rev, bottom=[a + b + c for a, b, c in zip(dist, bacc, brej)], color=OKABE[6], label="Reversed (Sup ✗, Mut ✓)")
    ax.set_xticks(px); ax.set_xticklabels([SHORT_NAMES[k] for k in order], fontsize=8)
    ax.set_ylabel("Number of Contrastive Pairs (out of 44)"); ax.set_ylim(0, 50)
    ax.set_title("Fig 10. Strict Contrastive Pair Outcomes (Locked Test Split, n=44 Pairs)", fontweight="bold", fontsize=10.5)
    ax.legend(fontsize=8, ncol=2, loc="upper center"); ax.grid(axis="y", linestyle=":", alpha=0.5)
    _save(fig, "fig10_final_test_contrastive_pairs")

    # Markdown report
    md = [
        "# Final Controlled Technical Verification Evaluation Report (`n=92` Cases, `44` Pairs, `11` Clusters)",
        "",
        f"> **Lock Status:** `{lock['status']}` | Verified by `{lock['verified_by']}` (`{lock['annotation_provenance']}`).",
        f"> **Locked Cases SHA-256:** `{lock['locked_files']['cases_sha256']}`",
        f"> **Locked Pairs SHA-256:** `{lock['locked_files']['pairs_sha256']}`",
        f"> **Metadata-Aware Config:** `metadata_aware_v1_frozen` (authentic TS, release, and verbatim corpus-verified clause headings only; original raw-evidence comparison preserved).",
        "> **Scope Caveat:** Diagnostic controlled benchmark derived from earlier 3GPP source clauses (`11` independent test clusters), NOT a new blind natural RAG generation evaluation. Evidence-variant ablation (`G0`–`G3`) remains **deferred pending human review**.",
        "",
        "## 1. Strict Technical Fidelity Results (`n=92`, `95%` Cluster Bootstrap CI)",
        "",
        "| System | TP/FP/FN/TN | Bal Acc [95% CI] | Macro-F1 | Unsupp Rec | Supp Acc | MCC | AUROC | AUPRC | Mean Lat (ms) |",
        "|---|---|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for k in order:
        r = data["results"][k]
        m = r["strict_technical_fidelity"]["metrics"]
        ci = r["strict_technical_fidelity"]["bootstrap_95_ci"]["balanced_accuracy"]
        ci_str = f"[{ci['ci_95_low']:.4f}, {ci['ci_95_high']:.4f}]" if ci and ci["ci_95_low"] is not None else "n/a"
        md.append(
            f"| `{k}` | `{m['tp_unsupp_caught']}/{m['fp_supp_rejected']}/{m['fn_unsupp_missed']}/{m['tn_supp_accepted']}` | "
            f"`{m['balanced_accuracy']:.4f}` `{ci_str}` | `{m['macro_f1']}` | `{m['unsupported_recall']:.4f}` | "
            f"`{m['supported_acceptance_rate']:.4f}` | `{m['mcc']}` | `{m['auroc']}` | `{m['auprc']}` | `{r['latency']['mean_ms']:.2f}` |"
        )

    e1_stv = data["results"]["E1"].get("stv_warning_only", {})
    if e1_stv:
        wd = e1_stv["warning_detection_on_retained"]
        md.extend([
            "",
            "### Supplementary: `E1 + STV_WARNING_ONLY` (Detection Flags Only — NOT Claim Rejection)",
            f"- Retained by `E1`: **`{e1_stv['n_e1_retained']}`** cases.",
            f"- Warning-flag confusion on retained claims (strict unsupported = positive): `TP={wd['tp_unsupp_caught']}`, `FP={wd['fp_supp_rejected']}`, `FN={wd['fn_unsupp_missed']}`, `TN={wd['tn_supp_accepted']}` | `unsupported_recall={wd['unsupported_recall']}` | `supported_without_warning={wd['supported_acceptance_rate']}` | `total_warning_latency={e1_stv['total_warning_latency_ms']:.2f} ms`.",
            "- *Methodological note:* STV warnings are **detection flags** surfaced to reviewers/users, not automatic output rejection and not demonstrated improvements in end-user answer quality.",
        ])

    md.extend([
        "",
        "## 2. Ordinary Logical Entailment Results (`n=92`)",
        "",
        "| System | TP/FP/FN/TN | Bal Acc [95% CI] | Macro-F1 | Unsupp Rec | Supp Acc |",
        "|---|---|---|---:|---:|---:|",
    ])
    for k in order:
        m = data["results"][k]["ordinary_logical_entailment"]["metrics"]
        ci = data["results"][k]["ordinary_logical_entailment"]["bootstrap_95_ci"]["balanced_accuracy"]
        ci_str = f"[{ci['ci_95_low']:.4f}, {ci['ci_95_high']:.4f}]" if ci and ci["ci_95_low"] is not None else "n/a"
        md.append(
            f"| `{k}` | `{m['tp_unsupp_caught']}/{m['fp_supp_rejected']}/{m['fn_unsupp_missed']}/{m['tn_supp_accepted']}` | "
            f"`{m['balanced_accuracy']:.4f}` `{ci_str}` | `{m['macro_f1']}` | `{m['unsupported_recall']:.4f}` | `{m['supported_acceptance_rate']:.4f}` |"
        )

    md.extend([
        "",
        "## 3. Meaningful-Paraphrase Subset (`strict`, excluding superficial paraphrases)",
        "",
        f"Evaluated on **`{data['n_meaningful_cases']}` / `{data['n_evaluated_cases']}`** cases.",
        "",
        "| System | TP/FP/FN/TN | Bal Acc | Unsupp Rec | Supp Acc |",
        "|---|---|---:|---:|---:|",
    ])
    for k in order:
        m = data["results"][k]["meaningful_subset_strict_fidelity"]["metrics"]
        md.append(
            f"| `{k}` | `{m['tp_unsupp_caught']}/{m['fp_supp_rejected']}/{m['fn_unsupp_missed']}/{m['tn_supp_accepted']}` | "
            f"`{m['balanced_accuracy']:.4f}` | `{m['unsupported_recall']:.4f}` | `{m['supported_acceptance_rate']:.4f}` |"
        )

    md.extend([
        "",
        "## 4. Strict Contrastive Pair Results (`n=44` Pairs)",
        "",
        "| System | Dist. / Total | Both Acc | Both Rej | Reversed | Micro [95% CI] | Macro (by source) | Pairwise Rank |",
        "|---|---:|---:|---:|---:|---|---:|---:|",
    ])
    for k in order:
        cp = data["results"][k]["contrastive_pairs"]
        ci = cp.get("bootstrap_95_ci_strict_micro")
        ci_str = f"[{ci['ci_95_low']:.4f}, {ci['ci_95_high']:.4f}]" if ci and ci["ci_95_low"] is not None else "n/a"
        md.append(
            f"| `{k}` | `{cp['correctly_distinguished']}/{cp['n_pairs']}` | `{cp['both_accepted']}` | `{cp['both_rejected']}` | `{cp['reversed']}` | "
            f"`{cp['strict_paired_correctness_micro']:.4f}` `{ci_str}` | `{cp['strict_paired_correctness_macro_by_source']:.4f}` | `{cp['pairwise_ranking_accuracy']}` |"
        )

    md.extend([
        "",
        "## 5. Paired McNemar Tests (Case-Level Strict Accuracy, Holm-Bonferroni Adjusted)",
        "",
        "| System A | System B | `A_only` | `B_only` | Raw `p` | Holm `p` |",
        "|---|---|---:|---:|---:|---:|",
    ])
    for mr in mcnemar_rows:
        md.append(
            f"| `{mr['system_a']}` | `{mr['system_b']}` | `{mr.get('a_only_correct_n10', 0)}` | "
            f"`{mr.get('b_only_correct_n01', 0)}` | `{mr['p_value']}` | `{mr['holm_bonferroni_p']}` |"
        )

    md.extend([
        "",
        "## 6. Mutation-Level Rejection Rates (%)",
        "",
        "| Mutation (`n`) | " + " | ".join(f"`{SHORT_NAMES[k].replace(chr(10), ' ')}`" for k in order) + " |",
        "|---|" + "|".join("---:" for _ in order) + "|",
    ])
    for mt in all_muts:
        n_t = data["results"][order[0]]["mutation_breakdown"][mt]["n_total"]
        vals = [
            f"`{data['results'][k]['mutation_breakdown'][mt]['rejection_rate']*100:.1f}%`"
            if data["results"][k]["mutation_breakdown"].get(mt, {}).get("rejection_rate") is not None
            else "n/a"
            for k in order
        ]
        md.append(f"| `{mt}` (`{n_t}`) | " + " | ".join(vals) + " |")

    (REPORTS_DIR / "final_controlled_evaluation_report.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"Generated final report, statistical tests, and fig8-fig10 ({len(mcnemar_rows)} McNemar comparisons).")


if __name__ == "__main__":
    main()
