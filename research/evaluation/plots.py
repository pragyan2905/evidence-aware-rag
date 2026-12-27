"""
Generates reproducible publication-grade figures (PNG, 300 DPI) from saved
evaluation JSON tables (`experiment_results.json` or `adversarial_eval.json`).

Usage:
    python3 -m research.evaluation.plots \
        --input research/results/tables/adversarial_eval.json \
        --out-dir research/results/figures \
        --prefix adversarial
"""

import argparse
import json
import os
from typing import Any, Dict, List

# Ensure Matplotlib uses a writable config/cache directory inside headless/sandboxed runs.
os.environ.setdefault("MPLCONFIGDIR", "/tmp/matplotlib_cache")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def plot_metric_comparison(configs: Dict[str, Any], out_path: str, title: str = "E0-E3 Metric Comparison") -> str:
    """Plots Answer Coverage, Selective Risk, Abstention Accuracy, and Claim F1 across E0-E3."""
    names = list(configs.keys())
    labels = [n.replace("_", "\n") for n in names]
    metric_keys = [
        ("answer_coverage", "Coverage"),
        ("selective_risk", "Selective Risk"),
        ("abstention_accuracy", "Abstention Acc"),
        ("claim_support_f1", "Claim F1"),
    ]

    x = list(range(len(names)))
    width = 0.19

    fig, ax = plt.subplots(figsize=(9, 4.8))
    for i, (mkey, mlabel) in enumerate(metric_keys):
        vals = [float(configs[n]["metrics"].get(mkey, 0.0)) for n in names]
        offsets = [xi + (i - 1.5) * width for xi in x]
        bars = ax.bar(offsets, vals, width=width, label=mlabel)
        for bar, v in zip(bars, vals):
            ax.text(
                bar.get_x() + bar.get_width() / 2.0,
                v + 0.02,
                f"{v:.2f}",
                ha="center",
                va="bottom",
                fontsize=7.5,
            )

    ax.set_ylim(0.0, 1.15)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9)
    ax.set_ylabel("Score")
    ax.set_title(title)
    ax.legend(loc="upper right", frameon=True, fontsize=8.5)
    ax.grid(axis="y", linestyle="--", alpha=0.4)

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    fig.tight_layout()
    fig.savefig(out_path, dpi=300)
    plt.close(fig)
    return out_path


def plot_latency_comparison(configs: Dict[str, Any], out_path: str, title: str = "Verification Latency (ms)") -> str:
    """Plots mean verification latency across experimental configurations."""
    names = list(configs.keys())
    labels = [n.replace("_", "\n") for n in names]
    latencies = [float(configs[n]["metrics"].get("mean_verification_latency_ms", 0.0)) for n in names]

    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    bars = ax.bar(labels, latencies)
    for bar, v in zip(bars, latencies):
        ax.text(
            bar.get_x() + bar.get_width() / 2.0,
            v + max(1.0, max(latencies) * 0.02 if latencies else 1.0),
            f"{v:.1f} ms",
            ha="center",
            va="bottom",
            fontsize=8.5,
        )

    ax.set_ylabel("Mean Verification Latency (ms)")
    ax.set_title(title)
    ax.set_ylim(0, max(latencies) * 1.2 + 5.0 if latencies else 10.0)
    ax.grid(axis="y", linestyle="--", alpha=0.4)

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    fig.tight_layout()
    fig.savefig(out_path, dpi=300)
    plt.close(fig)
    return out_path


def plot_risk_coverage(configs: Dict[str, Any], out_path: str, title: str = "Risk-Coverage Curve") -> str | None:
    """Plots Risk-Coverage curves for any configurations containing `risk_coverage.points`."""
    plotted = False
    fig, ax = plt.subplots(figsize=(7.5, 4.8))

    for cname, payload in configs.items():
        rc = payload.get("risk_coverage")
        if not rc or not rc.get("points"):
            continue
        pts = sorted(
            [p for p in rc["points"] if p.get("selective_risk_defined", True) and p.get("selective_risk") is not None],
            key=lambda p: p["coverage"],
        )
        if not pts:
            continue
        covs = [p["coverage"] for p in pts]
        risks = [p["selective_risk"] for p in pts]
        aurc = rc.get("aurc")
        aurc_str = f"{aurc:.3f}" if aurc is not None else "N/A"
        ax.plot(covs, risks, marker="o", label=f"{cname} (AURC={aurc_str})")
        plotted = True

    if not plotted:
        plt.close(fig)
        return None

    ax.set_xlim(-0.02, 1.05)
    ax.set_ylim(-0.02, 1.05)
    ax.set_xlabel("Answer Coverage")
    ax.set_ylabel("Selective Risk (Error | Answered)")
    ax.set_title(title)
    ax.legend(loc="best", frameon=True, fontsize=8.5)
    ax.grid(True, linestyle="--", alpha=0.4)

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    fig.tight_layout()
    fig.savefig(out_path, dpi=300)
    plt.close(fig)
    return out_path


def generate_all_plots(eval_json_path: str, out_dir: str, prefix: str = "eval") -> List[str]:
    with open(eval_json_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    configs = data["configs"]
    generated = [
        plot_metric_comparison(
            configs,
            os.path.join(out_dir, f"{prefix}_metrics.png"),
            title=f"Verification Metrics ({prefix})",
        ),
        plot_latency_comparison(
            configs,
            os.path.join(out_dir, f"{prefix}_latency.png"),
            title=f"Verification Latency ({prefix})",
        ),
    ]
    rc_path = plot_risk_coverage(
        configs,
        os.path.join(out_dir, f"{prefix}_risk_coverage.png"),
        title=f"Risk-Coverage Trade-off ({prefix})",
    )
    if rc_path:
        generated.append(rc_path)
    return generated


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate evaluation plots from results JSON.")
    parser.add_argument("--input", required=True)
    parser.add_argument("--out-dir", required=True)
    parser.add_argument("--prefix", default="eval")
    args = parser.parse_args()

    paths = generate_all_plots(args.input, args.out_dir, prefix=args.prefix)
    for p in paths:
        print(f"Generated figure: {p}")


if __name__ == "__main__":
    main()
