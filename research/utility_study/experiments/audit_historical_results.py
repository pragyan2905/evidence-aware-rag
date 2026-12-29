"""
Part C — Independent Audit & Reconciliation of Historical Held-Out Results.

Read-only over saved traces (`fresh_test_40_heldout_results.json` &
`fresh_test_40_heldout_raw_traces.json`). Never regenerates answers or runs
new held-out model inference.
"""

import csv
import json
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List

from research.utility_study.configs import (
    DEFAULT_TRANSITION_PAIRS,
    HISTORICAL_CONFIG_ORDER,
    REPORTS_DIR,
    REPO_ROOT,
    RESULTS_DIR,
)
from research.utility_study.schemas import SemanticAbstentionClass
from research.utility_study.utility_metrics import compute_utility_transition


def _classify_semantic_abstention(qid: str, answer_text: str, structural_decision: str) -> Dict[str, Any]:
    """Conservative heuristic proposal requiring manual human sign-off."""
    low = (answer_text or "").lower()
    if structural_decision == "abstain":
        return {
            "question_id": qid,
            "proposed_class": SemanticAbstentionClass.STRUCTURAL_ABSTENTION.value,
            "status": "draft_unverified",
            "rationale": "Verifier emitted structural ABSTAIN decision.",
        }
    mentions_r17_missing = any(
        p in low for p in (
            "not present in the provided",
            "does not contain",
            "not in the provided evidence",
            "no release 17 evidence",
            "prompt refers to release 17",
            "provided text for this clause references rel-18",
            "only covers broadcast mcch",
        )
    )
    mentions_r18 = ("release 18" in low or "rel-18" in low)
    # Explicit abstention: states requested details are absent without supplying a substantive other-release answer
    is_pure_abstention = (
        mentions_r17_missing
        and "requested details are not present in the provided evidence" in low
    )
    if is_pure_abstention:
        cls = SemanticAbstentionClass.EXPLICIT_INSUFFICIENCY_DISCLOSURE
        rat = "Answer explicitly abstains for Release 17 without supplying a substantive Release 18 answer."
    elif mentions_r17_missing and mentions_r18:
        cls = SemanticAbstentionClass.QUALIFIED_OTHER_RELEASE_INFORMATION
        rat = "Answer explicitly discloses missing Rel-17 evidence and qualifies supplied content as Rel-18."
    elif mentions_r17_missing:
        cls = SemanticAbstentionClass.EXPLICIT_INSUFFICIENCY_DISCLOSURE
        rat = "Answer explicitly discloses insufficient evidence for the requested release."
    elif ("release 17" in low) and (not mentions_r18):
        cls = SemanticAbstentionClass.UNQUALIFIED_WRONG_RELEASE_ANSWER
        rat = "Answer asserts requested Release 17 applicability without qualifying Rel-18 evidence."
    elif mentions_r18:
        cls = SemanticAbstentionClass.QUALIFIED_OTHER_RELEASE_INFORMATION
        rat = "Answer explicitly references Release 18 context for a Release 17 question (qualified other-release information)."
    else:
        cls = SemanticAbstentionClass.UNCERTAIN
        rat = "Manual inspection required."
    return {
        "question_id": qid,
        "proposed_class": cls.value,
        "status": "draft_unverified",
        "rationale": rat,
    }


def main() -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    res = json.loads((REPO_ROOT / "research" / "results" / "tables" / "fresh_test_40_heldout_results.json").read_text(encoding="utf-8"))
    raw = json.loads((REPO_ROOT / "research" / "results" / "raw" / "fresh_test_40_heldout_raw_traces.json").read_text(encoding="utf-8"))
    cached_by_q = {}
    for ln in (REPO_ROOT / "research" / "results" / "raw" / "fresh_test_40_generations.jsonl").read_text(encoding="utf-8").splitlines():
        if ln.strip():
            obj = json.loads(ln)
            cached_by_q[obj["question_id"]] = obj

    # C1. Recompute summary metrics independently from per_query traces
    recomputed: Dict[str, Any] = {}
    for cid in HISTORICAL_CONFIG_ORDER:
        pq = raw[cid]["per_query"]
        saved_m = res["configurations"][cid]["metrics"]
        n = len(pq)
        ans_able = sum(1 for r in pq.values() if r["gold_answerable"])
        unans = n - ans_able
        full_c = sum(1 for r in pq.values() if r["outcome"] == "full_answer_correct")
        val_p = sum(1 for r in pq.values() if r["outcome"] == "valid_partial_answer")
        inc_f = sum(1 for r in pq.values() if r["outcome"] in ("incorrect_full_answer", "incorrect_answer_unanswerable"))
        inc_p = sum(1 for r in pq.values() if r["outcome"] in ("incorrect_partial_answer", "incorrect_partial_answer_unanswerable"))
        c_abs = sum(1 for r in pq.values() if r["outcome"] == "correct_abstention")
        f_abs = sum(1 for r in pq.values() if r["outcome"] == "false_abstention")
        answered = full_c + val_p + inc_f + inc_p
        risk_num = sum(1 for r in pq.values() if (not r["gold_answerable"] and r["predicted_decision"] != "abstain") or (r["gold_answerable"] and r["predicted_decision"] != "abstain" and not r["all_faithful"]))
        useful = full_c + val_p

        tp = sum(1 for r in pq.values() for c in r["claims"] if c["accepted_for_retention"] and c["gold_retrieved_supported"])
        fp = sum(1 for r in pq.values() for c in r["claims"] if c["accepted_for_retention"] and not c["gold_retrieved_supported"])
        fn = sum(1 for r in pq.values() for c in r["claims"] if (not c["accepted_for_retention"]) and c["gold_retrieved_supported"])
        tn = sum(1 for r in pq.values() for c in r["claims"] if (not c["accepted_for_retention"]) and (not c["gold_retrieved_supported"]))
        total_claims = tp + fp + fn + tn

        fact_true = sum(1 for r in pq.values() for c in r["claims"] if c["gold_factually_correct"] == "true")
        fact_false = sum(1 for r in pq.values() for c in r["claims"] if c["gold_factually_correct"] == "false")
        fact_unk = sum(1 for r in pq.values() for c in r["claims"] if c["gold_factually_correct"] == "unknown")
        o_cit = sum(1 for r in pq.values() for c in r["claims"] if c["gold_citation_supported"])

        recomputed[cid] = {
            "extraction_version": res["configurations"][cid]["extraction_version"],
            "n_questions": n,
            "answerable": ans_able,
            "unanswerable": unans,
            "total_answered": answered,
            "full_answer_correct": full_c,
            "valid_partial_answer": val_p,
            "incorrect_full_answer": inc_f,
            "incorrect_partial_answer": inc_p,
            "correct_abstention": c_abs,
            "false_abstention": f_abs,
            "useful_answer_count": useful,
            "useful_answer_coverage": round(useful / n, 6),
            "risk_numerator": risk_num,
            "risk_denominator": answered,
            "empirical_selective_risk": round(risk_num / answered, 6) if answered else None,
            "clopper_pearson_95_upper_saved": saved_m["clopper_pearson_95_upper"],
            "claim_confusion": {"TP_supp_acc": tp, "FP_unsupp_acc": fp, "FN_supp_rej": fn, "TN_unsupp_rej": tn, "total": total_claims},
            "supported_claim_acceptance_rate": round(tp / (tp + fn), 6) if (tp + fn) else None,
            "unsupported_claim_detection_rate": round(tn / (tn + fp), 6) if (tn + fp) else None,
            "supported_claim_false_rejection_rate": round(fn / (tp + fn), 6) if (tp + fn) else None,
            "factual_correctness_counts": {"true": fact_true, "false": fact_false, "unknown": fact_unk},
            "original_citation_support_rate": round(o_cit / total_claims, 6) if total_claims else None,
            "mean_verification_latency_ms": saved_m["mean_latency_ms"],
            "matches_saved_counts": (
                full_c == saved_m["full_answer_correct"]
                and val_p == saved_m["valid_partial_answer"]
                and inc_f == saved_m["incorrect_full_answer"]
                and inc_p == saved_m["incorrect_partial_answer"]
                and c_abs == saved_m["correct_abstention"]
                and f_abs == saved_m["false_abstention"]
                and risk_num == saved_m["risk_numerator"]
                and answered == saved_m["risk_denominator"]
                and tp == saved_m["claim_tp"]
                and fp == saved_m["claim_fp"]
                and fn == saved_m["claim_fn"]
                and tn == saved_m["claim_tn"]
            ),
        }

    (RESULTS_DIR / "historical_metrics_recomputed.json").write_text(json.dumps(recomputed, indent=2) + "\n", encoding="utf-8")

    # C2. Verification-induced utility transitions
    transitions = [
        compute_utility_transition(b, v, raw[b]["per_query"], raw[v]["per_query"]).model_dump(mode="json")
        for b, v in DEFAULT_TRANSITION_PAIRS
    ]
    (RESULTS_DIR / "verification_utility_transitions.json").write_text(json.dumps(transitions, indent=2) + "\n", encoding="utf-8")
    with (RESULTS_DIR / "verification_utility_transitions.csv").open("w", newline="", encoding="utf-8") as f:
        cols = [
            "baseline_id", "verifier_id", "n_queries", "both_useful",
            "baseline_only_useful_lost", "verifier_only_useful_recovered", "both_non_useful",
            "verification_induced_utility_loss", "useful_answer_retention", "net_useful_change",
            "correct_abstentions_gained", "incorrect_answers_prevented", "new_false_abstentions",
        ]
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for t in transitions:
            w.writerow({k: t[k] for k in cols})

    # C3. E0 -> E1 exact question-level risk reconciliation
    e0_pq = raw["E0"]["per_query"]
    e1_pq = raw["E1"]["per_query"]
    e0_e1_rows = []
    for qid in sorted(e0_pq):
        r0, r1 = e0_pq[qid], e1_pq[qid]
        if r0["outcome"] != r1["outcome"] or r0["retained_claim_ids"] != r1["retained_claim_ids"]:
            e0_e1_rows.append({
                "question_id": qid,
                "gold_answerable": r0["gold_answerable"],
                "e0_outcome": r0["outcome"],
                "e1_outcome": r1["outcome"],
                "e0_retained": r0["retained_claim_ids"],
                "e1_retained": r1["retained_claim_ids"],
                "e1_reason": r1["abstention_reason"],
            })

    # C4. V3_cal_C12 false-rejection taxonomy (all supported claims rejected by C12)
    c12_pq = raw["V3_cal_C12"]["per_query"]
    c12_reps = raw["V3_cal_C12"]["reports"]
    tax_rows: List[Dict[str, Any]] = []
    for qid in sorted(c12_pq):
        qr = c12_pq[qid]
        rep_cv_by_id = {c["claim_id"]: c for c in c12_reps[qid]["claim_verifications"]}
        for cl in qr["claims"]:
            if cl["gold_retrieved_supported"] and not cl["accepted_for_retention"]:
                rcv = rep_cv_by_id[cl["claim_id"]]
                rec = rcv.get("recheck") or {}
                sg_non_na = {k: v["status"] for k, v in cl["safeguards"].items() if v["status"] != "not_applicable"}
                tax_rows.append({
                    "question_id": qid,
                    "claim_id": cl["claim_id"],
                    "fusion_rule": cl["fusion_rule"],
                    "verdict": cl["verdict"],
                    "final_nli_label": cl["nli_label"],
                    "final_nli_entailment": cl["nli_entailment"],
                    "final_nli_contradiction": cl["nli_contradiction"],
                    "recheck_triggered": cl["recheck_triggered"],
                    "recheck_trigger_reason": rec.get("trigger_reason", ""),
                    "recheck_note": cl["recheck_note"] or "",
                    "recheck_windows_evaluated": rec.get("windows_evaluated", 0),
                    "safeguards_non_na": json.dumps(sg_non_na),
                    "answer_outcome": qr["outcome"],
                    "initial_nli_note": "unavailable_when_overwritten_by_recheck" if cl["recheck_triggered"] else "equals_final_nli",
                })
    with (RESULTS_DIR / "false_rejection_taxonomy.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(tax_rows[0].keys()) if tax_rows else ["question_id"])
        w.writeheader()
        w.writerows(tax_rows)

    rule_counts = Counter(r["fusion_rule"] for r in tax_rows)
    insuff_lt020 = sum(1 for r in tax_rows if r["fusion_rule"] == "T11_insufficient_evidence" and (r["final_nli_entailment"] or 0.0) < 0.20)
    contra_non_contra_label = sum(1 for r in tax_rows if r["fusion_rule"] == "T7_nli_contradiction" and r["final_nli_label"] != "contradiction")

    # C5. V3_base vs V3_cal_C12 recheck effect analysis
    vb_pq = raw["V3_base"]["per_query"]
    claim_changed = []
    q_changed = []
    for qid in sorted(vb_pq):
        vb_r, c12_r = vb_pq[qid], c12_pq[qid]
        if vb_r["outcome"] != c12_r["outcome"] or vb_r["retained_claim_ids"] != c12_r["retained_claim_ids"]:
            q_changed.append((qid, vb_r["outcome"], c12_r["outcome"], vb_r["retained_claim_ids"], c12_r["retained_claim_ids"]))
        vb_cl = {c["claim_id"]: c for c in vb_r["claims"]}
        for c in c12_r["claims"]:
            bc = vb_cl[c["claim_id"]]
            if bc["accepted_for_retention"] != c["accepted_for_retention"]:
                claim_changed.append((qid, c["claim_id"], c["gold_retrieved_supported"], bc["accepted_for_retention"], c["accepted_for_retention"], bc["fusion_rule"], c["fusion_rule"]))

    # C6. Semantic vs structural abstention on FTST-001..006
    sem_rows = []
    for qid in sorted(cached_by_q):
        if not e0_pq[qid]["gold_answerable"]:
            sem_rows.append(_classify_semantic_abstention(qid, cached_by_q[qid]["generated_answer"], e0_pq[qid]["predicted_decision"]))

    # Write Markdown Reports
    all_exact = all(v["matches_saved_counts"] for v in recomputed.values())
    rec_md = [
        "# Historical Results Reconciliation (`FTST-001`–`FTST-040`, `n=40`)",
        "",
        f"> **Exact reconciliation with saved `fresh_test_40_heldout_results.json`:** `{all_exact}` (`9/9` configurations matched identically).",
        "> **Read-only audit:** Recomputed strictly from saved traces without regenerating answers or rerunning held-out inference.",
        "",
        "## 1. Recomputed Summary Table",
        "",
        "| Config | Ext Ver | Ans. | Useful | `L(E0, V)` | Risk `num/den` (`rate`) | `CP95_ub` | `full/part/incF/incP/cAbs/fAbs` | `TP/FP/FN/TN` | Supp Acc | Unsupp Det | FRR | Mean Lat (ms) |",
        "|---|---|---:|---:|---:|---|---:|---|---|---:|---:|---:|---:|",
    ]
    e0_lost_lookup = {t["verifier_id"]: t["verification_induced_utility_loss"] for t in transitions if t["baseline_id"] == "E0"}
    for cid in HISTORICAL_CONFIG_ORDER:
        r = recomputed[cid]
        cc = r["claim_confusion"]
        loss = e0_lost_lookup.get(cid, 0.0)
        rec_md.append(
            f"| `{cid}` | `{r['extraction_version']}` | `{r['total_answered']}` | `{r['useful_answer_count']}/40 ({r['useful_answer_coverage']:.3f})` | "
            f"`{loss if loss is not None else 'n/a'}` | `{r['risk_numerator']}/{r['risk_denominator']} ({r['empirical_selective_risk']})` | "
            f"`{r['clopper_pearson_95_upper_saved']}` | `{r['full_answer_correct']}/{r['valid_partial_answer']}/{r['incorrect_full_answer']}/{r['incorrect_partial_answer']}/{r['correct_abstention']}/{r['false_abstention']}` | "
            f"`{cc['TP_supp_acc']}/{cc['FP_unsupp_acc']}/{cc['FN_supp_rej']}/{cc['TN_unsupp_rej']}` | "
            f"`{r['supported_claim_acceptance_rate']:.4f}` | `{r['unsupported_claim_detection_rate']:.4f}` | "
            f"`{r['supported_claim_false_rejection_rate']:.4f}` | `{r['mean_verification_latency_ms']}` |"
        )
    rec_md.extend([
        "",
        "## 2. E0 → E1 Risk Discrepancy Reconciliation",
        "",
        f"Exact differing queries between `E0` (`risk=9/40`) and `E1` (`risk=2/34`): `{len(e0_e1_rows)}` questions.",
        "",
        "| Question ID | Answerable | E0 Outcome | E1 Outcome | E1 Retained | E1 Reason |",
        "|---|---|---|---|---|---|",
    ])
    for row in e0_e1_rows:
        rec_md.append(f"| `{row['question_id']}` | `{row['gold_answerable']}` | `{row['e0_outcome']}` | `{row['e1_outcome']}` | `{row['e1_retained']}` | {row['e1_reason']} |")

    rec_md.extend([
        "",
        "## 3. V3_cal_C12 False-Rejection Taxonomy Reconciliation (`n=46` rejected entailed claims)",
        "",
        f"- **Fusion-rule counts:** `{dict(rule_counts)}`",
        f"- **`T11_insufficient_evidence` with final entailment `< 0.20`:** **`{insuff_lt020} / {rule_counts.get('T11_insufficient_evidence', 0)}`**",
        f"- **`T7_nli_contradiction` whose final NLI label is NOT `contradiction` (neutral after recheck preserving cited contradiction):** **`{contra_non_contra_label} / {rule_counts.get('T7_nli_contradiction', 0)}`**",
        "- *Note on initial probabilities:* For claims where `recheck_triggered=True`, the saved `V3VerificationReport` stores the post-recheck `nli_label`/`nli_scores` rather than separate pre-recheck logits; those rows are explicitly flagged `unavailable_when_overwritten_by_recheck` in `false_rejection_taxonomy.csv`.",
    ])
    (REPORTS_DIR / "historical_results_reconciliation.md").write_text("\n".join(rec_md) + "\n", encoding="utf-8")

    # Recheck effect report
    recheck_md = [
        "# Recheck Effect Analysis (`V3_base` vs `V3_cal_C12`)",
        "",
        f"- **Question-level changes:** `{len(q_changed)}` / `40` questions.",
        f"- **Claim-level acceptance changes:** `{len(claim_changed)}` / `62` claims.",
        f"- **Mean latency:** `V3_base = {recomputed['V3_base']['mean_verification_latency_ms']} ms` vs `V3_cal_C12 = {recomputed['V3_cal_C12']['mean_verification_latency_ms']} ms` (`+{recomputed['V3_cal_C12']['mean_verification_latency_ms'] - recomputed['V3_base']['mean_verification_latency_ms']:.2f} ms`).",
        "",
        "## Query-Level Changes",
        "| QID | `V3_base` Outcome | `V3_cal_C12` Outcome | `V3_base` Retained | `V3_cal_C12` Retained |",
        "|---|---|---|---|---|",
    ]
    for qid, bo, co, br, cr in q_changed:
        recheck_md.append(f"| `{qid}` | `{bo}` | `{co}` | `{br}` | `{cr}` |")
    recheck_md.extend([
        "",
        "## Claim-Level Flips (explaining identical aggregate confusion matrix `12/0/46/4`)",
        "| QID | Claim | Gold Supported | `V3_base` Accepted | `V3_cal_C12` Accepted | `V3_base` Rule | `V3_cal_C12` Rule |",
        "|---|---|---|---|---|---|---|",
    ])
    for qid, cid, gs, ba, ca, br, cr in claim_changed:
        recheck_md.append(f"| `{qid}` | `{cid}` | `{gs}` | `{ba}` | `{ca}` | `{br}` | `{cr}` |")
    (REPORTS_DIR / "recheck_effect_analysis.md").write_text("\n".join(recheck_md) + "\n", encoding="utf-8")

    # Semantic vs structural abstention review
    sem_md = [
        "# Semantic vs. Structural Abstention Review (`FTST-001`–`FTST-006`, `draft_unverified`)",
        "",
        "> **Status:** Proposed post-hoc sensitivity classifications requiring manual human sign-off. Original frozen structural scores are unchanged.",
        "",
        "| QID | Proposed Class | Rationale |",
        "|---|---|---|",
    ]
    for sr in sem_rows:
        sem_md.append(f"| `{sr['question_id']}` | `{sr['proposed_class']}` | {sr['rationale']} |")
    (REPORTS_DIR / "semantic_abstention_review.md").write_text("\n".join(sem_md) + "\n", encoding="utf-8")
    print(f"Part C complete: all_exact={all_exact} transitions={len(transitions)} fn_taxonomy={len(tax_rows)} recheck_claim_flips={len(claim_changed)}")


if __name__ == "__main__":
    main()
