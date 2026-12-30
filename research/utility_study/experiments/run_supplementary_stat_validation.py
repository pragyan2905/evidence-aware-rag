"""
Supplementary (EXPLORATORY) statistical validation over the frozen locked
92-case test-split controlled benchmark and existing 644 prediction traces.

Strictly READ-ONLY over frozen code, labels, thresholds, and prediction traces.
Zero model inference, zero tuning, zero relabeling.
"""

import os
os.environ.setdefault("MPLCONFIGDIR", "/tmp/matplotlib_cache")

import csv
import itertools
import json
import random
import statistics
from collections import defaultdict
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import wilcoxon

from research.utility_study.configs import DATA_DIR, FIGURES_DIR, REPORTS_DIR, RESULTS_DIR
from research.utility_study.statistical_analysis import error_detection_metrics, holm_bonferroni

OKABE = ["#000000", "#E69F00", "#56B4E9", "#009E73", "#F0E442", "#0072B2", "#D55E00", "#CC79A7"]

SYSTEM_ORDER = [
    "always_accept",
    "always_reject",
    "E1",
    "DeBERTa-MNLI",
    "DeBERTa-MNLI+meta",
    "MiniCheck-Flan-T5-Large",
    "MiniCheck-Flan-T5-Large+meta",
    "E5_v2",
    "V3_cal_C12",
]

PRIMARY_CONTRASTS = [
    ("MiniCheck+meta vs MiniCheck", "MiniCheck-Flan-T5-Large+meta", "MiniCheck-Flan-T5-Large", "strict_bal_acc"),
    ("DeBERTa+meta vs DeBERTa", "DeBERTa-MNLI+meta", "DeBERTa-MNLI", "strict_bal_acc"),
    ("V3_cal_C12 vs E1 (pairs)", "V3_cal_C12", "E1", "pair_acc_micro"),
    ("V3_cal_C12 vs MiniCheck+meta (pairs)", "V3_cal_C12", "MiniCheck-Flan-T5-Large+meta", "pair_acc_micro"),
]

SUPPLEMENTARY_CONTRASTS = [
    ("MiniCheck+meta vs MiniCheck (pairs)", "MiniCheck-Flan-T5-Large+meta", "MiniCheck-Flan-T5-Large", "pair_acc_micro"),
    ("DeBERTa+meta vs DeBERTa (pairs)", "DeBERTa-MNLI+meta", "DeBERTa-MNLI", "pair_acc_micro"),
    ("MiniCheck+meta vs MiniCheck (ordinary)", "MiniCheck-Flan-T5-Large+meta", "MiniCheck-Flan-T5-Large", "ordinary_bal_acc"),
    ("DeBERTa+meta vs DeBERTa (ordinary)", "DeBERTa-MNLI+meta", "DeBERTa-MNLI", "ordinary_bal_acc"),
    ("MiniCheck+meta vs MiniCheck (meaningful)", "MiniCheck-Flan-T5-Large+meta", "MiniCheck-Flan-T5-Large", "meaningful_strict_bal_acc"),
    ("DeBERTa+meta vs DeBERTa (meaningful)", "DeBERTa-MNLI+meta", "DeBERTa-MNLI", "meaningful_strict_bal_acc"),
    ("V3_cal_C12 vs E1 (strict bal acc)", "V3_cal_C12", "E1", "strict_bal_acc"),
    ("V3_cal_C12 vs MiniCheck+meta (strict bal acc)", "V3_cal_C12", "MiniCheck-Flan-T5-Large+meta", "strict_bal_acc"),
]


def _percentile(sorted_vals: Sequence[float], p: float) -> float:
    if not sorted_vals:
        return 0.0
    if len(sorted_vals) == 1:
        return float(sorted_vals[0])
    idx = (len(sorted_vals) - 1) * p
    lo = int(idx)
    hi = min(lo + 1, len(sorted_vals) - 1)
    frac = idx - lo
    return float(sorted_vals[lo] * (1.0 - frac) + sorted_vals[hi] * frac)


def _save(fig, stem: str) -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    for ext in ("png", "pdf", "svg"):
        fig.savefig(FIGURES_DIR / f"{stem}.{ext}", dpi=300, bbox_inches="tight")
    plt.close(fig)


def _case_metrics(rows: Sequence[Dict[str, Any]], pred_map: Dict[str, bool], target_key: str) -> Dict[str, Any]:
    return error_detection_metrics(
        [not bool(r[target_key]) for r in rows],
        [not bool(pred_map[r["stress_id"]]) for r in rows],
    )


def _pair_acc(pairs: Sequence[Dict[str, Any]], pred_map: Dict[str, bool]) -> Optional[float]:
    if not pairs:
        return None
    hits = sum(
        1 for p in pairs
        if pred_map[p["supported_case_id"]] and (not pred_map[p["mutated_case_id"]])
    )
    return hits / len(pairs)


def _eval_metric(
    metric: str,
    rows: Sequence[Dict[str, Any]],
    pairs: Sequence[Dict[str, Any]],
    pred_map: Dict[str, bool],
) -> Optional[float]:
    if metric == "strict_bal_acc":
        return _case_metrics(rows, pred_map, "strict_technical_fidelity_supported")["balanced_accuracy"]
    if metric == "ordinary_bal_acc":
        return _case_metrics(rows, pred_map, "ordinary_logical_entailment_supported")["balanced_accuracy"]
    if metric == "meaningful_strict_bal_acc":
        sub = [r for r in rows if not r["is_superficial_paraphrase"]]
        return _case_metrics(sub, pred_map, "strict_technical_fidelity_supported")["balanced_accuracy"]
    if metric == "strict_macro_f1":
        return _case_metrics(rows, pred_map, "strict_technical_fidelity_supported")["macro_f1"]
    if metric == "strict_supp_acc":
        return _case_metrics(rows, pred_map, "strict_technical_fidelity_supported")["supported_acceptance_rate"]
    if metric == "strict_unsupp_rec":
        return _case_metrics(rows, pred_map, "strict_technical_fidelity_supported")["unsupported_recall"]
    if metric == "pair_acc_micro":
        return _pair_acc(pairs, pred_map)
    raise ValueError(f"Unknown metric: {metric}")


def _paired_cluster_bootstrap(
    clusters: Sequence[str],
    cases_by_cl: Dict[str, List[Dict[str, Any]]],
    pairs_by_cl: Dict[str, List[Dict[str, Any]]],
    pred_a: Dict[str, bool],
    pred_b: Dict[str, bool],
    metric: str,
    n_replicates: int = 10000,
    seed: int = 42,
) -> Dict[str, Any]:
    all_cases = [r for c in clusters for r in cases_by_cl[c]]
    all_pairs = [p for c in clusters for p in pairs_by_cl[c]]
    va = _eval_metric(metric, all_cases, all_pairs, pred_a)
    vb = _eval_metric(metric, all_cases, all_pairs, pred_b)
    point = (va - vb) if (va is not None and vb is not None) else None

    rng = random.Random(seed)
    deltas: List[float] = []
    k = len(clusters)
    for _ in range(n_replicates):
        s_cases: List[Dict[str, Any]] = []
        s_pairs: List[Dict[str, Any]] = []
        for _ in range(k):
            ck = clusters[rng.randrange(k)]
            s_cases.extend(cases_by_cl[ck])
            s_pairs.extend(pairs_by_cl[ck])
        da = _eval_metric(metric, s_cases, s_pairs, pred_a)
        db = _eval_metric(metric, s_cases, s_pairs, pred_b)
        if da is not None and db is not None:
            deltas.append(da - db)

    deltas.sort()
    ci_lo = _percentile(deltas, 0.025) if deltas else None
    ci_hi = _percentile(deltas, 0.975) if deltas else None
    return {
        "metric": metric,
        "system_a_point": round(va, 4) if va is not None else None,
        "system_b_point": round(vb, 4) if vb is not None else None,
        "delta_a_minus_b": round(point, 4) if point is not None else None,
        "ci_95_low": round(ci_lo, 4) if ci_lo is not None else None,
        "ci_95_high": round(ci_hi, 4) if ci_hi is not None else None,
        "ci_includes_zero": (ci_lo <= 0.0 <= ci_hi) if (ci_lo is not None and ci_hi is not None) else None,
        "n_replicates_requested": n_replicates,
        "n_valid_replicates": len(deltas),
        "n_clusters": k,
    }


def _exact_cluster_sign_flip_p(cluster_deltas: Sequence[float]) -> Dict[str, Any]:
    """Exact two-sided paired sign-flip permutation test over all 2^K cluster sign assignments."""
    vals = [d for d in cluster_deltas if d is not None]
    k = len(vals)
    if k == 0:
        return {"n_clusters_defined": 0, "sign_flip_p_two_sided": None, "wilcoxon_p_two_sided": None}
    obs = abs(sum(vals) / k)
    if obs == 0.0 and all(v == 0.0 for v in vals):
        return {"n_clusters_defined": k, "sign_flip_p_two_sided": 1.0, "wilcoxon_p_two_sided": 1.0}

    extreme = 0
    total = 1 << k
    for signs in itertools.product((-1.0, 1.0), repeat=k):
        m = abs(sum(s * v for s, v in zip(signs, vals)) / k)
        if m >= obs - 1e-12:
            extreme += 1
    sf_p = extreme / total

    nonzero = [v for v in vals if abs(v) > 1e-12]
    if not nonzero:
        w_p = 1.0
    else:
        try:
            w_p = float(wilcoxon(vals, zero_method="wilcox", alternative="two-sided").pvalue)
        except Exception:
            w_p = None
    return {
        "n_clusters_defined": k,
        "n_clusters_nonzero": len(nonzero),
        "mean_cluster_delta": round(sum(vals) / k, 4),
        "sign_flip_p_two_sided": round(sf_p, 6),
        "wilcoxon_p_two_sided": round(w_p, 6) if w_p is not None else None,
    }


def _build_blind_review_sheet(test_rows: Sequence[Dict[str, Any]]) -> None:
    rng = random.Random(2026)
    shuffled = list(test_rows)
    rng.shuffle(shuffled)

    key_rows = []
    sheet_rows = []
    for idx, r in enumerate(shuffled, start=1):
        bid = f"BLIND-{idx:03d}"
        key_rows.append({
            "blind_id": bid,
            "stress_id": r["stress_id"],
            "dependency_cluster": r["dependency_cluster"],
            "mutation_type": r["mutation_type"],
            "existing_strict_label": r["strict_technical_fidelity_label"],
            "existing_logical_label": r["ordinary_logical_entailment_label"],
        })
        ev_text = "\n\n---\n\n".join(
            f"[Chunk {i+1} | 3GPP TS {e['ts_number']} {e['release_version']} | Clause {e['clause_id']}]\n{e['text']}"
            for i, e in enumerate(r["evidence"])
        )
        sheet_rows.append({
            "blind_id": bid,
            "dependency_cluster": r["dependency_cluster"],
            "ts_number": r["ts_number"],
            "evidence_release": r.get("evidence_release") or "",
            "source_clause_id": r["source_clause_id"],
            "claim_text": r["claim_text"],
            "evidence_passages": ev_text,
            "reviewer_strict_fidelity_label": "",
            "reviewer_ordinary_entailment_label": "",
            "reviewer_confidence_1_to_5": "",
            "reviewer_notes": "",
        })

    # Save mapping key separately (NEVER shown to blind second annotator!)
    (DATA_DIR / "second_annotator_blind_key.json").write_text(
        json.dumps(key_rows, indent=2) + "\n", encoding="utf-8"
    )

    csv_cols = list(sheet_rows[0].keys())
    with (DATA_DIR / "second_annotator_blind_review_sheet.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=csv_cols)
        w.writeheader()
        w.writerows(sheet_rows)

    md = [
        "# Independent Blind Human-Annotation Review Sheet (`n=92` Test Cases)",
        "",
        "> **Blind Protocol:** All existing gold labels, mutation types, original case IDs, and verifier predictions are hidden. Case order is randomized (`BLIND-001`–`BLIND-092`).",
        "> **Labeling Instructions:** For each claim, judge strictly against the provided verbatim 3GPP evidence chunk(s) only.",
        "> - **`strict_fidelity`:** `entailed` | `partially_supported` | `contradicted` | `not_stated`",
        "> - **`ordinary_entailment`:** `entailed` | `entailed_normative_weakening` | `entailed_narrower_case` | `partially_supported` | `contradicted` | `not_stated`",
        "> Record your labels in `second_annotator_blind_review_sheet.csv` (or inline below).",
        "",
        "---",
        "",
    ]
    for sr in sheet_rows:
        md.extend([
            f"### `{sr['blind_id']}` (`TS {sr['ts_number']}` | `{sr['evidence_release']}` | `cl.{sr['source_clause_id']}`)",
            f"- **Claim:** {sr['claim_text']}",
            "- **Verbatim Evidence:**",
            "```text",
            sr["evidence_passages"],
            "```",
            "- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: ",
            "",
        ])
    (REPORTS_DIR / "second_annotator_blind_review_sheet.md").write_text("\n".join(md), encoding="utf-8")


def main() -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    all_cases = [
        json.loads(l)
        for l in (DATA_DIR / "controlled_stress_canonical_verified.jsonl").read_text(encoding="utf-8").splitlines()
        if l.strip()
    ]
    test_cases = [r for r in all_cases if r["split"] == "test"]
    all_pairs = json.loads((DATA_DIR / "contrastive_pair_mapping_verified.json").read_text(encoding="utf-8"))
    test_pairs = [p for p in all_pairs if p["split"] == "test"]
    traces = [
        json.loads(l)
        for l in (RESULTS_DIR / "final_test_92_controlled_eval_traces.jsonl").read_text(encoding="utf-8").splitlines()
        if l.strip()
    ]

    assert len(test_cases) == 92
    assert len(test_pairs) == 44
    assert len(traces) == 644

    # Map case targets from frozen traces
    case_meta: Dict[str, Dict[str, Any]] = {}
    preds_by_sys: Dict[str, Dict[str, bool]] = defaultdict(dict)
    for t in traces:
        sid = t["stress_id"]
        preds_by_sys[t["verifier_name"]][sid] = bool(t["predicted_support"])
        if sid not in case_meta:
            case_meta[sid] = {
                "stress_id": sid,
                "dependency_cluster": t["dependency_cluster"],
                "is_superficial_paraphrase": bool(t["is_superficial_paraphrase"]),
                "strict_technical_fidelity_supported": bool(t["strict_technical_fidelity_supported"]),
                "ordinary_logical_entailment_supported": bool(t["ordinary_logical_entailment_supported"]),
            }

    # Add trivial baselines
    preds_by_sys["always_accept"] = {sid: True for sid in case_meta}
    preds_by_sys["always_reject"] = {sid: False for sid in case_meta}

    cases_by_cl: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    pairs_by_cl: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    for sid, m in case_meta.items():
        cases_by_cl[m["dependency_cluster"]].append(m)
    for p in test_pairs:
        pairs_by_cl[p["dependency_cluster"]].append(p)
    clusters = sorted(cases_by_cl.keys())
    assert len(clusters) == 11

    # 1. Baselines + all 7 systems across strict, ordinary, meaningful, and pairs
    baseline_rows: List[Dict[str, Any]] = []
    meaningful_cases = [m for m in case_meta.values() if not m["is_superficial_paraphrase"]]
    all_case_list = list(case_meta.values())
    for sys_name in SYSTEM_ORDER:
        pm = preds_by_sys[sys_name]
        ms = _case_metrics(all_case_list, pm, "strict_technical_fidelity_supported")
        mo = _case_metrics(all_case_list, pm, "ordinary_logical_entailment_supported")
        mm = _case_metrics(meaningful_cases, pm, "strict_technical_fidelity_supported")
        pa = _pair_acc(test_pairs, pm)
        baseline_rows.append({
            "system": sys_name,
            "strict_tp": ms["tp_unsupp_caught"], "strict_fp": ms["fp_supp_rejected"],
            "strict_fn": ms["fn_unsupp_missed"], "strict_tn": ms["tn_supp_accepted"],
            "strict_bal_acc": ms["balanced_accuracy"], "strict_macro_f1": ms["macro_f1"],
            "strict_unsupp_rec": ms["unsupported_recall"], "strict_supp_acc": ms["supported_acceptance_rate"],
            "ordinary_bal_acc": mo["balanced_accuracy"], "ordinary_macro_f1": mo["macro_f1"],
            "ordinary_unsupp_rec": mo["unsupported_recall"], "ordinary_supp_acc": mo["supported_acceptance_rate"],
            "meaningful_n": len(meaningful_cases),
            "meaningful_strict_bal_acc": mm["balanced_accuracy"], "meaningful_strict_macro_f1": mm["macro_f1"],
            "pair_n": len(test_pairs),
            "pair_acc_micro": round(pa, 4) if pa is not None else None,
        })

    with (RESULTS_DIR / "supplementary_baselines_and_subsets.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(baseline_rows[0].keys()))
        w.writeheader()
        w.writerows(baseline_rows)

    # 2. Paired cluster bootstrap (10,000 resamples) + exact cluster sign-flip & Wilcoxon tests
    def _run_contrasts(spec_list, seed_base: int) -> List[Dict[str, Any]]:
        out = []
        raw_sf_ps = []
        for idx, (label, a, b, metric) in enumerate(spec_list):
            boot = _paired_cluster_bootstrap(
                clusters, cases_by_cl, pairs_by_cl,
                preds_by_sys[a], preds_by_sys[b],
                metric, n_replicates=10000, seed=seed_base + idx * 17,
            )
            cl_deltas = []
            for ck in clusters:
                da = _eval_metric(metric, cases_by_cl[ck], pairs_by_cl[ck], preds_by_sys[a])
                db = _eval_metric(metric, cases_by_cl[ck], pairs_by_cl[ck], preds_by_sys[b])
                cl_deltas.append((da - db) if (da is not None and db is not None) else None)
            perm = _exact_cluster_sign_flip_p(cl_deltas)
            raw_sf_ps.append(perm["sign_flip_p_two_sided"] if perm["sign_flip_p_two_sided"] is not None else 1.0)
            out.append({
                "contrast": label,
                "system_a": a,
                "system_b": b,
                **boot,
                **perm,
            })
        adj = holm_bonferroni(raw_sf_ps)
        for row, ap in zip(out, adj):
            row["holm_bonferroni_sign_flip_p"] = ap
        return out

    primary_res = _run_contrasts(PRIMARY_CONTRASTS, seed_base=42)
    supp_res = _run_contrasts(SUPPLEMENTARY_CONTRASTS, seed_base=1042)

    all_contrasts = [dict(family="primary_4", **r) for r in primary_res] + [dict(family="exploratory_8", **r) for r in supp_res]
    with (RESULTS_DIR / "supplementary_paired_contrasts.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(all_contrasts[0].keys()))
        w.writeheader()
        w.writerows(all_contrasts)

    # 3. Leave-One-Dependency-Cluster-Out (LOCO) sensitivity analysis
    loco_rows: List[Dict[str, Any]] = []
    loco_by_contrast: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    for drop_cl in clusters:
        rem_cases = [m for c in clusters if c != drop_cl for m in cases_by_cl[c]]
        rem_pairs = [p for c in clusters if c != drop_cl for p in pairs_by_cl[c]]
        for label, a, b, metric in PRIMARY_CONTRASTS:
            va = _eval_metric(metric, rem_cases, rem_pairs, preds_by_sys[a])
            vb = _eval_metric(metric, rem_cases, rem_pairs, preds_by_sys[b])
            d = (va - vb) if (va is not None and vb is not None) else None
            rec = {
                "dropped_cluster": drop_cl,
                "n_cases_remaining": len(rem_cases),
                "n_pairs_remaining": len(rem_pairs),
                "contrast": label,
                "metric": metric,
                "val_a": round(va, 4) if va is not None else None,
                "val_b": round(vb, 4) if vb is not None else None,
                "delta": round(d, 4) if d is not None else None,
            }
            loco_rows.append(rec)
            loco_by_contrast[label].append(rec)

    with (RESULTS_DIR / "supplementary_loco_sensitivity.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(loco_rows[0].keys()))
        w.writeheader()
        w.writerows(loco_rows)

    loco_summary = {}
    for label, recs in loco_by_contrast.items():
        vals = [r["delta"] for r in recs if r["delta"] is not None]
        lo_rec = min(recs, key=lambda r: r["delta"])
        hi_rec = max(recs, key=lambda r: r["delta"])
        loco_summary[label] = {
            "min_delta": lo_rec["delta"],
            "min_when_dropping": lo_rec["dropped_cluster"],
            "median_delta": round(statistics.median(vals), 4),
            "max_delta": hi_rec["delta"],
            "max_when_dropping": hi_rec["dropped_cluster"],
            "range": round(hi_rec["delta"] - lo_rec["delta"], 4),
            "same_sign_across_all_11": all(v > 0 for v in vals) or all(v < 0 for v in vals),
        }

    # 4. Generate figures (fig11 & fig12)
    fig, ax = plt.subplots(figsize=(8.8, 4.4), dpi=300)
    y_pos = list(range(len(primary_res)))[::-1]
    for yp, r in zip(y_pos, primary_res):
        d, lo, hi = r["delta_a_minus_b"], r["ci_95_low"], r["ci_95_high"]
        col = OKABE[5] if r["ci_includes_zero"] else OKABE[3]
        ax.errorbar(d, yp, xerr=[[d - lo], [hi - d]], fmt="o", color=col, ecolor=col, elinewidth=2.0, capsize=5, markersize=7)
        ax.text(hi + 0.015, yp, f"{d:+.3f} [{lo:+.3f}, {hi:+.3f}] (p_H={r['holm_bonferroni_sign_flip_p']:.3f})", va="center", fontsize=8)
    ax.axvline(0.0, color="#334155", linestyle="--", linewidth=1.0)
    ax.set_yticks(y_pos)
    ax.set_yticklabels([r["contrast"] for r in primary_res], fontsize=8.8)
    ax.set_xlabel("Paired Difference (System A − System B)")
    ax.set_xlim(-0.35, 0.90)
    ax.set_title("Fig 11. Exploratory Paired Cluster-Bootstrap 95% CIs (10,000 Resamples, 11 Clusters)", fontweight="bold", fontsize=10)
    ax.grid(axis="x", linestyle=":", alpha=0.5)
    _save(fig, "fig11_supplementary_paired_bootstrap_deltas")

    fig, axes = plt.subplots(2, 2, figsize=(11.5, 6.8), dpi=300, sharey=False)
    for ax_i, (label, _a, _b, metric) in zip(axes.flat, PRIMARY_CONTRASTS):
        recs = loco_by_contrast[label]
        xs = list(range(len(recs)))
        ds = [r["delta"] for r in recs]
        full_pt = next(r["delta_a_minus_b"] for r in primary_res if r["contrast"] == label)
        ax_i.bar(xs, ds, color=[OKABE[3] if v >= 0 else OKABE[6] for v in ds], alpha=0.85)
        ax_i.axhline(full_pt, color=OKABE[5], linestyle="-", lw=1.4, label=f"Full (Δ={full_pt:+.3f})")
        ax_i.axhline(0.0, color="#334155", linestyle="--", lw=0.9)
        ax_i.set_xticks(xs)
        ax_i.set_xticklabels([r["dropped_cluster"].replace("ts38.", "").replace("_cl", ":") for r in recs], rotation=40, ha="right", fontsize=6.5)
        ax_i.set_title(label, fontweight="bold", fontsize=8.8)
        ax_i.set_ylabel("Δ (A − B)", fontsize=8)
        ax_i.legend(fontsize=7.2, loc="best")
        ax_i.grid(axis="y", linestyle=":", alpha=0.45)
    fig.suptitle("Fig 12. Exploratory Leave-One-Dependency-Cluster-Out Sensitivity (11 Clusters)", fontweight="bold", fontsize=11)
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    _save(fig, "fig12_supplementary_loco_sensitivity")

    # 5. Build independent blind human-annotation review sheet (all labels/predictions hidden)
    _build_blind_review_sheet(test_cases)

    # 6. Save full JSON payload
    payload = {
        "analysis_status": "EXPLORATORY_SUPPLEMENTARY_VALIDATION",
        "source_benchmark": "research/utility_study/data/controlled_stress_canonical_verified.jsonl",
        "source_traces": "research/utility_study/results/final_test_92_controlled_eval_traces.jsonl",
        "n_test_cases": len(test_cases),
        "n_meaningful_cases": len(meaningful_cases),
        "n_test_pairs": len(test_pairs),
        "n_dependency_clusters": len(clusters),
        "bootstrap_replicates": 10000,
        "seed": 42,
        "assumptions_and_limitations": [
            "Only K=11 independent dependency clusters exist in the test split; cluster bootstrap percentile intervals can undercover with small K.",
            "Exact paired sign-flip permutation test evaluates all 2^11 = 2,048 sign assignments assuming cluster-level symmetry under H0; minimum attainable two-sided p is 2/2048 = 0.000977.",
            "Some individual clusters contain zero pairs or single-class cases, reducing the number of defined cluster deltas in exact sign-flip tests (reported via n_clusters_defined).",
            "All analyses are post-hoc exploratory supplementary validations over the frozen test traces; no tuning or relabeling was performed.",
        ],
        "trivial_baselines_and_systems": baseline_rows,
        "primary_paired_contrasts": primary_res,
        "supplementary_paired_contrasts": supp_res,
        "loco_summary": loco_summary,
    }
    (RESULTS_DIR / "supplementary_stat_validation.json").write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    # 7. Concise Markdown report
    md = [
        "# Supplementary Statistical Validation Report (`EXPLORATORY`)",
        "",
        "> **Status:** Exploratory post-hoc statistical validation performed strictly read-only over frozen benchmark annotations and existing `644` test-split prediction traces (`n=92` cases, `80` meaningful, `44` pairs, `11` clusters). Zero model inference, tuning, or relabeling performed.",
        "",
        "## 1. Primary Paired Comparisons (`10,000` Cluster Bootstrap Reps, Exact Sign-Flip Test)",
        "",
        "| Contrast | Metric | `A` | `B` | `Δ (A−B)` | 95% Cluster Bootstrap CI | CI ∋ 0? | Defined Cl. | Sign-Flip `p` | Holm `p` | Wilcoxon `p` |",
        "|---|---|---:|---:|---:|---|---|---:|---:|---:|---:|",
    ]
    for r in primary_res:
        md.append(
            f"| {r['contrast']} | `{r['metric']}` | `{r['system_a_point']}` | `{r['system_b_point']}` | `{r['delta_a_minus_b']:+.4f}` | "
            f"`[{r['ci_95_low']:+.4f}, {r['ci_95_high']:+.4f}]` | `{r['ci_includes_zero']}` | `{r['n_clusters_defined']}` | "
            f"`{r['sign_flip_p_two_sided']}` | `{r['holm_bonferroni_sign_flip_p']}` | `{r['wilcoxon_p_two_sided']}` |"
        )

    md.extend([
        "",
        "## 2. Leave-One-Dependency-Cluster-Out (LOCO) Sensitivity",
        "",
        "| Contrast | Min `Δ` (drop cluster) | Median `Δ` | Max `Δ` (drop cluster) | Range | Same Sign (11/11)? |",
        "|---|---|---:|---|---:|---|",
    ])
    for label, s in loco_summary.items():
        md.append(
            f"| {label} | `{s['min_delta']:+.4f}` (`{s['min_when_dropping']}`) | `{s['median_delta']:+.4f}` | "
            f"`{s['max_delta']:+.4f}` (`{s['max_when_dropping']}`) | `{s['range']:.4f}` | `{s['same_sign_across_all_11']}` |"
        )

    md.extend([
        "",
        "## 3. Systems & Trivial Baselines (`n=92` Strict, `n=92` Ordinary, `n=80` Meaningful, `n=44` Pairs)",
        "",
        "| System | Strict Bal Acc | Strict Macro-F1 | Ordinary Bal Acc | Meaningful Strict Bal Acc (`n=80`) | Pair Acc (`n=44`) |",
        "|---|---:|---:|---:|---:|---:|",
    ])
    for br in baseline_rows:
        md.append(
            f"| `{br['system']}` | `{br['strict_bal_acc']:.4f}` | `{br['strict_macro_f1']:.4f}` | "
            f"`{br['ordinary_bal_acc']:.4f}` | `{br['meaningful_strict_bal_acc']:.4f}` | `{br['pair_acc_micro']:.4f}` |"
        )

    md.extend([
        "",
        "## 4. Secondary Exploratory Contrasts (Holm-Bonferroni Adjusted Within Family)",
        "",
        "| Contrast | Metric | `Δ (A−B)` | 95% Cluster Bootstrap CI | Sign-Flip `p` | Holm `p` |",
        "|---|---|---:|---|---:|---:|",
    ])
    for r in supp_res:
        md.append(
            f"| {r['contrast']} | `{r['metric']}` | `{r['delta_a_minus_b']:+.4f}` | "
            f"`[{r['ci_95_low']:+.4f}, {r['ci_95_high']:+.4f}]` | `{r['sign_flip_p_two_sided']}` | `{r['holm_bonferroni_sign_flip_p']}` |"
        )

    md.extend([
        "",
        "## 5. Assumptions, Small-Cluster Limitations & Blind Review Sheet",
        "",
        "- **Cluster dependence:** Only `K=11` independent source-clause clusters exist in the test split; bootstrap percentile CIs can be narrow/unstable with small `K`.",
        "- **Exact sign-flip test:** Evaluates all $2^{11}=2{,}048$ sign assignments of cluster-level differences (minimum two-sided $p=2/2048\\approx 0.000977$); clusters missing a class or pairs are excluded from `n_clusters_defined`.",
        "- **Multiple comparisons:** Holm-Bonferroni correction applied separately within the 4 primary contrasts and 8 secondary exploratory contrasts.",
        "- **Independent blind review sheet:** Generated at `research/utility_study/reports/second_annotator_blind_review_sheet.md` and `research/utility_study/data/second_annotator_blind_review_sheet.csv` (`BLIND-001`–`BLIND-092`, all gold labels, mutation types, case IDs, and verifier predictions hidden; separate key stored at `research/utility_study/data/second_annotator_blind_key.json`).",
    ])
    (REPORTS_DIR / "supplementary_statistical_validation_report.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("Supplementary statistical validation complete.")


if __name__ == "__main__":
    main()
