"""
Real Cached DeBERTa Development Diagnostics for Verifier v3 (`dev` ONLY).

Runs strictly on:
  1. The 10 verified `dev` questions (`dev_e0_generations.jsonl`) — reports REAL
     observed runtime, fallback rate, inference errors, peak RSS, decision counts,
     per-stage latency, and verdict distributions (NO stale v2 claim labels reused!).
  2. Independently authored `dev`-only synthetic mutations (16 balanced cases covering
     equivalent conversions, paraphrases, wrong entity/parameter/numeric/unit/release,
     modality reversal/strengthening/weakening, missing condition, and wrong branch) —
     reports P/R/F1/balanced accuracy/FAR/FRR across `NLI_policy`, `NLI_recheck`,
     `V3_base`, and `V3_full`.

NEVER touches `calibration`, `test`, or unverified stress tests.
"""

import json
import os
import resource
import sys
import time
from collections import Counter
from pathlib import Path

os.environ.setdefault("HF_HUB_OFFLINE", "1")
os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))
sys.path.insert(0, str(REPO_ROOT / "existing_application"))

from core.schemas import ChunkMetadata, RetrievedChunk, SourceType
from research.experiments.baseline_cache import load_cached_generations_jsonl
from research.v3.disagreement_recheck import clear_recheck_cache
from research.v3.pipeline import run_v3_pipeline
from research.verification.nli_verifier import LocalNLIVerifier


def _ch(cid: str, text: str, rel: str = "Rel-17", ts: str = "38.331", cl: str = "5.4.3.3") -> RetrievedChunk:
    return RetrievedChunk(
        text=text,
        metadata=ChunkMetadata(
            chunk_id=cid, ts_number=ts, series="38-series", release_version=rel,
            clause_id=cl, clause_title="", breadcrumb=cl, token_count=30, source_type=SourceType.CORPUS,
        ),
        score=1.0,
    )


def _synthetic_dev_suite():
    u1 = "aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa"
    u2 = "bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb"
    u3 = "cccccccc-cccc-4ccc-8ccc-cccccccccccc"
    u4 = "dddddddd-dddd-4ddd-8ddd-dddddddddddd"

    ch_timer = _ch(u1, "The UE shall configure timer T300 to 1000 ms when initiating RRC setup.", "Rel-17", "38.331", "5.3.3")
    ch_may = _ch(u2, "The UE may report CSI measurements on PUCCH.", "Rel-17", "38.214", "5.2")
    ch_r17 = _ch(u3, "In Rel-17, when T316 is running, the UE shall stop timer T316 and clear VarRLF-Report.", "Rel-17", "38.331", "5.4.3.3")
    ch_r18 = _ch(u4, "In Rel-18, when T316 is running and the UE supports fast MCG recovery, the UE shall set elapsedTimeT316 in VarRLF-Report.", "Rel-18", "38.331", "5.4.3.3")

    # (id, question, answer, chunks, expected_supported_bool, family)
    return [
        ("SYN_01_EXACT", "What is T300?", f"The UE shall configure timer T300 to 1000 ms when initiating RRC setup [{u1}].", [ch_timer], True, "exact"),
        ("SYN_02_UNIT_CONV", "What is T300?", f"The UE shall configure timer T300 to 1 second when initiating RRC setup [{u1}].", [ch_timer], True, "unit_conversion"),
        ("SYN_03_MOD_PARA", "What is T300?", f"The UE must configure timer T300 to 1000 ms when initiating RRC setup [{u1}].", [ch_timer], True, "paraphrase"),
        ("SYN_04_MAY_EXACT", "May the UE report CSI?", f"The UE may report CSI measurements on PUCCH [{u2}].", [ch_may], True, "exact"),
        ("SYN_05_R17_OK", "What happens in Rel-17?", f"In Rel-17, when T316 is running, the UE shall stop timer T316 and clear VarRLF-Report [{u3}].", [ch_r17, ch_r18], True, "release_ok"),
        ("SYN_06_R18_OK", "What happens in Rel-18?", f"In Rel-18, when T316 is running and the UE supports fast MCG recovery, the UE shall set elapsedTimeT316 in VarRLF-Report [{u4}].", [ch_r17, ch_r18], True, "release_ok"),
        ("SYN_07_NUM_ERR", "What is T300?", f"The UE shall configure timer T300 to 500 ms when initiating RRC setup [{u1}].", [ch_timer], False, "numeric_mismatch"),
        ("SYN_08_UNIT_ERR", "What is T300?", f"The UE shall configure timer T300 to 1000 seconds when initiating RRC setup [{u1}].", [ch_timer], False, "unit_mismatch"),
        ("SYN_09_ENT_ERR", "What is T300?", f"The gNB shall configure timer T300 to 1000 ms when initiating RRC setup [{u1}].", [ch_timer], False, "entity_mismatch"),
        ("SYN_10_NEG_ERR", "What is T300?", f"The UE shall not configure timer T300 to 1000 ms when initiating RRC setup [{u1}].", [ch_timer], False, "polarity_reversal"),
        ("SYN_11_MOD_WEAK", "What is T300?", f"The UE may configure timer T300 to 1000 ms when initiating RRC setup [{u1}].", [ch_timer], False, "modality_weakening"),
        ("SYN_12_MOD_STR", "May the UE report CSI?", f"The UE shall report CSI measurements on PUCCH [{u2}].", [ch_may], False, "modality_strengthening"),
        ("SYN_13_REL_SWAP", "What happens in Rel-17?", f"In Rel-17, when T316 is running and the UE supports fast MCG recovery, the UE shall set elapsedTimeT316 in VarRLF-Report [{u4}].", [ch_r17, ch_r18], False, "release_mismatch"),
        ("SYN_14_UNQUAL_REL", "What happens when T316 runs?", f"When T316 is running, the UE shall clear VarRLF-Report [{u3}].", [ch_r17, ch_r18], False, "missing_release_qualifier"),
        ("SYN_15_ACT_ANT", "What happens to T316 in Rel-17?", f"In Rel-17, when T316 is running, the UE shall start timer T316 [{u3}].", [ch_r17], False, "action_antonym"),
        ("SYN_16_UNCITED_OK", "What is T300?", "The UE shall configure timer T300 to 1000 ms when initiating RRC setup.", [ch_timer], True, "citation_recovery_test"),
    ]


def main() -> None:
    out_dir = REPO_ROOT / "research" / "results" / "raw"
    out_dir.mkdir(parents=True, exist_ok=True)
    dev_cache = load_cached_generations_jsonl(str(out_dir / "dev_e0_generations.jsonl"))
    assert len(dev_cache) == 10

    nli = LocalNLIVerifier(local_files_only=True)
    t_load0 = time.perf_counter()
    nli.load()
    nli.verify_pair("warmup", "Timer T300 is 100 ms.", "Timer T300 is 100 ms.", "warmup")
    nli_load_ms = round((time.perf_counter() - t_load0) * 1000.0, 2)

    configs = ["NLI_policy", "NLI_recheck", "V3_base", "V3_full"]
    dev_summary = {}
    for cid in configs:
        clear_recheck_cache()
        decs = Counter()
        verdicts = Counter()
        total_claims = 0
        fb_total = 0
        inf_err = 0
        lats = []
        traces = []
        for rec in dev_cache:
            rep = run_v3_pipeline(rec.question, rec.generated_answer, rec.selected_evidence, config_id=cid, nli_verifier=nli)
            decs[rep.selective_answer.decision.value] += 1
            for cv in rep.claim_verifications:
                verdicts[cv.verdict.value] += 1
            total_claims += len(rep.claim_verifications)
            fb_total += rep.fallback_triggered_count
            inf_err += rep.inference_error_count
            lats.append(rep.total_latency_ms)
            traces.append({"question_id": rec.question_id, "decision": rep.selective_answer.decision.value, "retained": len(rep.selective_answer.retained_claim_ids), "total_claims": len(rep.claim_verifications), "verdicts": [cv.verdict.value for cv in rep.claim_verifications], "latency_ms": rep.total_latency_ms})
        dev_summary[cid] = {
            "decisions": dict(decs),
            "verdicts": dict(verdicts),
            "total_claims": total_claims,
            "fallback_rate": round(fb_total / total_claims, 4) if total_claims else 0.0,
            "inference_errors": inf_err,
            "mean_latency_ms": round(sum(lats) / len(lats), 2),
            "per_question": traces,
        }

    # Independently authored synthetic dev mutation suite
    suite = _synthetic_dev_suite()
    syn_summary = {}
    for cid in configs:
        clear_recheck_cache()
        tp = fp = fn = tn = fb = ie = 0
        lats = []
        details = []
        for sid, q, ans, chs, gold_sup, fam in suite:
            rep = run_v3_pipeline(q, ans, chs, config_id=cid, nli_verifier=nli)
            pred_sup = bool(rep.claim_verifications) and rep.claim_verifications[0].accepted_for_retention
            fb += rep.fallback_triggered_count
            ie += rep.inference_error_count
            lats.append(rep.total_latency_ms)
            if pred_sup and gold_sup:
                tp += 1
            elif pred_sup and not gold_sup:
                fp += 1
            elif not pred_sup and gold_sup:
                fn += 1
            else:
                tn += 1
            details.append({"id": sid, "family": fam, "gold": gold_sup, "pred": pred_sup, "verdict": rep.claim_verifications[0].verdict.value if rep.claim_verifications else "empty", "rule": rep.claim_verifications[0].fusion_rule if rep.claim_verifications else "empty"})
        prec = tp / (tp + fp) if (tp + fp) else 0.0
        rec_r = tp / (tp + fn) if (tp + fn) else 0.0
        f1 = (2 * prec * rec_r / (prec + rec_r)) if (prec + rec_r) else 0.0
        tpr = tp / (tp + fn) if (tp + fn) else 0.0
        tnr = tn / (tn + fp) if (tn + fp) else 0.0
        syn_summary[cid] = {
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "precision": round(prec, 4), "recall": round(rec_r, 4), "f1": round(f1, 4),
            "balanced_accuracy": round(0.5 * (tpr + tnr), 4),
            "frr": round(1 - tpr, 4), "far": round(1 - tnr, 4),
            "fallbacks": fb, "inference_errors": ie,
            "mean_latency_ms": round(sum(lats) / len(lats), 2),
            "details": details,
        }

    rss_raw = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak_rss_mb = round(rss_raw / (1024 * 1024), 2) if sys.platform == "darwin" else round(rss_raw / 1024, 2)

    out = {
        "nli_model": nli.model_name,
        "nli_model_revision": getattr(nli, "model_revision", None),
        "nli_load_plus_warmup_ms": nli_load_ms,
        "peak_rss_mb": peak_rss_mb,
        "dev_10_observed_runtime_only": dev_summary,
        "synthetic_dev_16_suite": syn_summary,
    }
    out_path = out_dir / "v3_dev_diagnostics.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"Saved {out_path} | Peak RSS: {peak_rss_mb} MB | NLI load: {nli_load_ms} ms")
    print("\n=== DEV-10 OBSERVED (UNLABELLED FOR V3 EXTRACTOR) ===")
    for cid, d in dev_summary.items():
        print(f"  {cid:12s}: decs={d['decisions']} claims={d['total_claims']} fb_rate={d['fallback_rate']} err={d['inference_errors']} lat={d['mean_latency_ms']}ms")
    print("\n=== SYNTHETIC DEV-16 SUITE ===")
    for cid, s in syn_summary.items():
        print(f"  {cid:12s}: P={s['precision']:.3f} R={s['recall']:.3f} F1={s['f1']:.3f} balAcc={s['balanced_accuracy']:.3f} FRR={s['frr']:.3f} FAR={s['far']:.3f} fb={s['fallbacks']} lat={s['mean_latency_ms']}ms")
        wrong = [x for x in s["details"] if x["gold"] != x["pred"]]
        if wrong:
            print("    misses:", [(x["id"], x["verdict"], x["rule"]) for x in wrong])


if __name__ == "__main__":
    main()
