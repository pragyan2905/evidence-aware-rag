"""Part K1 — Development-only diagnostics comparing E1, STV_WARNING_ONLY, and STV_CONFIRMED_CONFLICT_FILTER."""

import json
from collections import Counter
from research.utility_study.configs import REPORTS_DIR, REPO_ROOT, RESULTS_DIR
from research.utility_study.technical_warnings import apply_stv_on_e1_decision, check_claim_stv
from research.utility_study.verifiers.e1_adapter import E1VerifierAdapter


def main() -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    dev_rows = [
        json.loads(l)
        for l in (REPO_ROOT / "research" / "data" / "questions" / "controlled_stress_tests_draft.jsonl").read_text(encoding="utf-8").splitlines()
        if l.strip() and json.loads(l).get("split") == "dev"
    ]
    e1 = E1VerifierAdapter()
    warn_counts = Counter()
    e1_invariance_ok = 0
    diag_rows = []
    for r in dev_rows:
        ev_text = "\n\n".join(e.get("text", "") for e in r.get("evidence", []))
        cid = r["stress_id"]
        e1_out = e1.verify(cid, r["claim_text"], ev_text, {
            "chunk_id": cid, "ts_number": r["ts_number"],
            "release_version": r["release_version"], "source_clause_id": r["source_clause_id"],
            "question": r.get("question_context", r["claim_text"]),
        })
        ret_ids = [cid] if e1_out.predicted_support else []
        stv_w = apply_stv_on_e1_decision(
            e1_answer_text=r["claim_text"] if ret_ids else "",
            e1_retained_claim_ids=ret_ids,
            e1_decision="answer" if ret_ids else "abstain",
            claim_texts_by_id={cid: r["claim_text"]},
            evidence_texts_by_id={cid: ev_text},
            evidence_meta_by_id={cid: {"evidence_ids": [cid], "evidence_release": r["release_version"], "source_clause": r["source_clause_id"]}},
            mode="STV_WARNING_ONLY",
        )
        assert stv_w["retained_claim_ids"] == ret_ids
        assert stv_w["answer_modified"] is False
        e1_invariance_ok += 1
        standalone = [w.warning_type.value for w in check_claim_stv(cid, r["claim_text"], ev_text, [cid], evidence_release=r["release_version"], source_clause=r["source_clause_id"])]
        for wt in standalone:
            warn_counts[wt] += 1
        diag_rows.append({
            "stress_id": cid,
            "mutation_type": r["mutation_type"],
            "draft_expected": r["expected_verification"],
            "e1_accepted": e1_out.predicted_support,
            "stv_standalone_warnings": standalone,
            "stv_incremental_warnings": [w["warning_type"] for w in stv_w["warnings"]],
        })

    out = {
        "note": "DIAGNOSTIC ONLY on draft_unverified dev split (n=45). NOT confirmatory evaluation.",
        "n_dev_cases": len(dev_rows),
        "e1_preservation_invariant_passed": e1_invariance_ok == len(dev_rows),
        "standalone_warning_counts": dict(warn_counts),
        "rows": diag_rows,
    }
    (RESULTS_DIR / "dev_diagnostics_stv_summary.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"Dev diagnostics complete: n={len(dev_rows)} invariance={e1_invariance_ok}/{len(dev_rows)} warnings={dict(warn_counts)}")


if __name__ == "__main__":
    main()
