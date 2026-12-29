"""Part H — Cost-Sensitive Claim-Level & Answer-Level Verification Utility Analysis."""

import csv
import json
from research.utility_study.configs import (
    COST_RATIO_GRID,
    HISTORICAL_CONFIG_ORDER,
    PREVALENCE_GRID,
    REPORTS_DIR,
    REPO_ROOT,
    RESULTS_DIR,
)
from research.utility_study.cost_sensitivity import (
    build_claim_cost_sensitivity_rows,
    query_level_utility_score,
)


def main() -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    recomp = json.loads((RESULTS_DIR / "historical_metrics_recomputed.json").read_text(encoding="utf-8"))
    raw = json.loads((REPO_ROOT / "research" / "results" / "raw" / "fresh_test_40_heldout_raw_traces.json").read_text(encoding="utf-8"))

    all_claim_cs = {}
    grid_rows = []
    be_rows = []

    for cid in HISTORICAL_CONFIG_ORDER:
        r = recomp[cid]
        cc = r["claim_confusion"]
        # Map support-class confusion matrix -> error-detection positive=unsupported
        out = build_claim_cost_sensitivity_rows(
            config_id=cid,
            tp_unsupported_caught=cc["TN_unsupp_rej"],
            fn_unsupported_missed=cc["FP_unsupp_acc"],
            fp_supported_rejected=cc["FN_supp_rej"],
            tn_supported_accepted=cc["TP_supp_acc"],
            prevalences=PREVALENCE_GRID,
            cost_ratios=COST_RATIO_GRID,
            extraction_version=r["extraction_version"],
        )
        all_claim_cs[cid] = out
        grid_rows.extend(out["grid_rows"])
        be_rows.extend(out["breakeven_rows"])

    (RESULTS_DIR / "claim_cost_sensitivity.json").write_text(json.dumps(all_claim_cs, indent=2) + "\n", encoding="utf-8")
    with (RESULTS_DIR / "claim_cost_sensitivity.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(grid_rows[0].keys()))
        w.writeheader()
        w.writerows(grid_rows)
    with (RESULTS_DIR / "break_even_prevalence.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(be_rows[0].keys()))
        w.writeheader()
        w.writerows(be_rows)

    # Answer-level cost sensitivity across 3 prespecified payoff scenarios
    scenarios = {
        "balanced": {"full_correct": 1.0, "valid_partial": 0.5, "incomplete_faithful": 0.25, "incorrect_unfaithful": -1.0, "correct_abstention": 0.5, "false_abstention": -0.5},
        "safety_heavy": {"full_correct": 1.0, "valid_partial": 0.5, "incomplete_faithful": 0.25, "incorrect_unfaithful": -5.0, "correct_abstention": 1.0, "false_abstention": -0.25},
        "utility_heavy": {"full_correct": 2.0, "valid_partial": 1.0, "incomplete_faithful": 0.5, "incorrect_unfaithful": -1.0, "correct_abstention": 0.25, "false_abstention": -1.0},
    }
    ans_rows = []
    for cid in HISTORICAL_CONFIG_ORDER:
        pq = raw[cid]["per_query"]
        counts = {
            "full_correct": 0, "valid_partial": 0, "incomplete_faithful": 0,
            "incorrect_unfaithful": 0, "correct_abstention": 0, "false_abstention": 0,
        }
        for qr in pq.values():
            oc = qr["outcome"]
            if oc == "full_answer_correct":
                counts["full_correct"] += 1
            elif oc == "valid_partial_answer":
                counts["valid_partial"] += 1
            elif oc == "correct_abstention":
                counts["correct_abstention"] += 1
            elif oc == "false_abstention":
                counts["false_abstention"] += 1
            elif qr["gold_answerable"] and qr["all_faithful"]:
                counts["incomplete_faithful"] += 1
            else:
                counts["incorrect_unfaithful"] += 1
        for sname, payoffs in scenarios.items():
            sc = query_level_utility_score(counts, payoffs)
            ans_rows.append({"config_id": cid, "scenario": sname, "mean_utility": sc["mean_utility"], "total_utility": sc["total_utility"], **counts})

    with (RESULTS_DIR / "answer_cost_sensitivity.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(ans_rows[0].keys()))
        w.writeheader()
        w.writerows(ans_rows)

    e1_be = next(r["break_even_prevalence"] for r in all_claim_cs["E1"]["breakeven_rows"] if r["cost_ratio_ce_over_cr"] == 1.0)
    c12_be = next(r["break_even_prevalence"] for r in all_claim_cs["V3_cal_C12"]["breakeven_rows"] if r["cost_ratio_ce_over_cr"] == 1.0)
    md = [
        "# Cost-Sensitive Verification Utility Methodology & Findings",
        "",
        "## 1. Claim-Level Utility Model",
        "- `Delta U = p * r * C_e - (1 - p) * f * C_r` relative to always accepting.",
        "- Break-even prevalence: `p* = (f * C_r) / (r * C_e + f * C_r)`.",
        "- Break-even cost ratio: `C_e / C_r = ((1 - p) * f) / (p * r)`.",
        "- **Important caveat:** Only **`4`** unsupported claims exist per extractor (`legacy_v2`: `4/70 = 5.71%`; `v3.0`: `4/62 = 6.45%`). Conditional rate `r = 4/4 = 1.0` carries wide statistical uncertainty and sweeps are **model-based sensitivity analyses** under fixed conditional rates — NOT production estimates.",
        "- **Extractor population note:** `E0`/`E1`/`E2`/`E5_v2` operate on `legacy_v2` (`70` claims); `NLI_policy`/`NLI_recheck`/`V3_base`/`V3_full`/`V3_cal_C12` operate on `v3.0` (`62` claims).",
        "",
        "## 2. Equal-Cost (`C_e / C_r = 1`) Break-Even Prevalences (Independently Computed)",
        f"- **`E1` (`f = 6/66 = 0.0909`, `r = 4/4 = 1.0`):** `p* = {e1_be:.6f}` (**{e1_be*100:.2f}%**).",
        f"- **`V3_cal_C12` (`f = 46/58 = 0.7931`, `r = 4/4 = 1.0`):** `p* = {c12_be:.6f}` (**{c12_be*100:.2f}%**).",
        "",
        "Under equal error costs, `V3_cal_C12` only beats always-accepting when unsupported claim prevalence exceeds **44.2%**, whereas `E1` breaks even at **8.3%**.",
    ]
    (REPORTS_DIR / "cost_analysis_methodology.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"Part H complete: E1 p*={e1_be:.4f} V3_cal_C12 p*={c12_be:.4f}")


if __name__ == "__main__":
    main()
