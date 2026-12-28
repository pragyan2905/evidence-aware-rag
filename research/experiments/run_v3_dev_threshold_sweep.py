"""
Bounded Cached Empirical Threshold Sweep for Verifier v3 (`DEV` ONLY).

Strictly restricted to:
  1. The 10 `dev` cached RAG generations (`dev_e0_generations.jsonl`) — measures
     REAL fallback rate, selective-answer decision counts, requirement coverage
     counts, and latency (NO stale v2 claim labels reused!).
  2. The 16 balanced `dev`-only synthetic mutation cases (`SYN-16`, exact
     apples-to-apples comparison against prior v3 diagnostics!).

NEVER touches `calibration`, `test`, or unverified stress tests.
Caches EVERY unique `(model_rev, premise, hypothesis, max_length)` NLI pair
both in memory and on disk (`research/results/raw/v3_dev_nli_pair_cache.json`)
so sweeping dozens of settings takes seconds after a single inference pass.
"""

import json
import os
import resource
import sys
import time
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

os.environ.setdefault("HF_HUB_OFFLINE", "1")
os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))
sys.path.insert(0, str(REPO_ROOT / "existing_application"))

from research.experiments.baseline_cache import load_cached_generations_jsonl
from research.experiments.run_v3_dev_diagnostics import _synthetic_dev_suite
from research.v3.configs import V3_CONFIGS, policy_sha256
from research.v3.disagreement_recheck import clear_recheck_cache
from research.v3.pipeline import run_v3_pipeline
from research.v3.schemas import V3ConfigPolicy
from research.verification.nli_verifier import LocalNLIVerifier
from research.verification.schemas import NLILabel, NLIVerificationResult


class DiskCachedNLIVerifier:
    """Thin caching proxy around LocalNLIVerifier keyed by (rev, premise, hyp, max_len)."""

    def __init__(self, inner: LocalNLIVerifier, cache_path: Path):
        self._inner = inner
        self._cache_path = cache_path
        self.model_name = inner.model_name
        self.model_revision = getattr(inner, "model_revision", None)
        self.max_length = int(getattr(inner, "max_length", 512))
        self.hits = 0
        self.misses = 0
        self._store: Dict[str, Dict[str, float]] = {}
        if cache_path.exists():
            self._store = json.loads(cache_path.read_text(encoding="utf-8"))

    def _key(self, premise: str, hypothesis: str) -> str:
        return json.dumps([str(self.model_revision or self.model_name), self.max_length, premise, hypothesis])

    def verify_pair(
        self,
        claim_id: str,
        premise: str,
        hypothesis: str,
        chunk_id: Optional[str] = None,
        source_specs: Optional[Sequence[str]] = None,
        releases: Optional[Sequence[str]] = None,
        evidence_chunk_id: Optional[str] = None,
        **kwargs: Any,
    ) -> NLIVerificationResult:
        eff_cid = evidence_chunk_id or chunk_id or ""
        k = self._key(premise, hypothesis)
        if k in self._store:
            self.hits += 1
            scores = self._store[k]
            lbl = NLILabel(max(scores.items(), key=lambda kv: kv[1])[0])
            return NLIVerificationResult(
                claim_id=claim_id,
                evidence_chunk_ids=[eff_cid] if eff_cid else [],
                hypothesis=hypothesis,
                model_name=self.model_name,
                model_revision=self.model_revision,
                label=lbl,
                scores=dict(scores),
                source_specs=list(source_specs or []),
                releases=list(releases or []),
                inference_status="ok",
            )
        self.misses += 1
        r = self._inner.verify_pair(
            claim_id, premise, hypothesis, eff_cid,
            source_specs=source_specs, releases=releases,
        )
        if r.inference_status == "ok":
            self._store[k] = dict(r.scores)
        return r

    def verify_claim_mappings(self, mappings: Sequence[Any], evidence_chunks: Sequence[Any]) -> Tuple[List[NLIVerificationResult], List[NLIVerificationResult]]:
        from research.verification.nli_verifier import aggregate_claim_nli
        ev_by_id = {c.metadata.chunk_id: c for c in evidence_chunks}
        all_pairs: List[NLIVerificationResult] = []
        aggs: List[NLIVerificationResult] = []
        for m in mappings:
            ps: List[NLIVerificationResult] = []
            for eid in m.evidence_chunk_ids:
                ch = ev_by_id.get(eid)
                if ch is not None:
                    r = self.verify_pair(
                        m.claim_id, ch.text, m.claim_text, eid,
                        source_specs=list(m.source_specs), releases=list(m.releases),
                    )
                    ps.append(r)
                    all_pairs.append(r)
            if not ps:
                aggs.append(NLIVerificationResult(
                    claim_id=m.claim_id, evidence_chunk_ids=[], hypothesis=m.claim_text,
                    model_name=self.model_name, model_revision=self.model_revision,
                    label=NLILabel.NEUTRAL, scores={}, inference_status="skipped_no_mapped_evidence",
                ))
            else:
                aggs.append(aggregate_claim_nli(ps))
        return all_pairs, aggs

    def save(self) -> None:
        self._cache_path.parent.mkdir(parents=True, exist_ok=True)
        self._cache_path.write_text(json.dumps(self._store, indent=2) + "\n", encoding="utf-8")


def _eval_policy(
    label: str,
    group: str,
    pol: V3ConfigPolicy,
    dev_cache: List[Any],
    syn_suite: List[Any],
    nli: DiskCachedNLIVerifier,
) -> Dict[str, Any]:
    clear_recheck_cache()
    decs = Counter()
    total_claims = 0
    fb_dev = 0
    inf_err = 0
    dev_lats: List[float] = []
    cov_reqs = 0
    tot_reqs = 0
    ret_claims = 0
    for rec in dev_cache:
        rep = run_v3_pipeline(rec.question, rec.generated_answer, rec.selected_evidence, policy=pol, nli_verifier=nli)
        decs[rep.selective_answer.decision.value] += 1
        total_claims += len(rep.claim_verifications)
        fb_dev += rep.fallback_triggered_count
        inf_err += rep.inference_error_count
        dev_lats.append(rep.total_latency_ms)
        cov_reqs += len(rep.selective_answer.covered_requirement_ids)
        tot_reqs += len(rep.requirements.requirements)
        ret_claims += len(rep.selective_answer.retained_claim_ids)

    clear_recheck_cache()
    tp = fp = fn = tn = fb_syn = 0
    syn_lats: List[float] = []
    misses: List[str] = []
    for sid, q, ans, chs, gold_sup, _fam in syn_suite:
        rep = run_v3_pipeline(q, ans, chs, policy=pol, nli_verifier=nli)
        pred_sup = bool(rep.claim_verifications) and rep.claim_verifications[0].accepted_for_retention
        fb_syn += rep.fallback_triggered_count
        syn_lats.append(rep.total_latency_ms)
        if pred_sup and gold_sup:
            tp += 1
        elif pred_sup and not gold_sup:
            fp += 1
            misses.append(sid)
        elif not pred_sup and gold_sup:
            fn += 1
            misses.append(sid)
        else:
            tn += 1

    prec = tp / (tp + fp) if (tp + fp) else 0.0
    rec_r = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = (2 * prec * rec_r / (prec + rec_r)) if (prec + rec_r) else 0.0
    tpr = tp / (tp + fn) if (tp + fn) else 0.0
    tnr = tn / (tn + fp) if (tn + fp) else 0.0
    return {
        "group": group,
        "label": label,
        "policy_sha256": policy_sha256(pol)[:12],
        "params": {
            "nli_ent": pol.nli_entailment_threshold,
            "nli_con": pol.nli_contradiction_threshold,
            "req_ov": pol.req_overlap_threshold,
            "req_unc": pol.req_uncertain_overlap_threshold,
            "ev_rec": pol.evidence_recovery_min_score,
            "max_win": pol.max_recheck_windows,
            "fb_con": pol.recheck_on_contradiction,
            "fb_neu": pol.recheck_on_neutral_essential,
            "fb_soft": pol.recheck_on_soft_warning,
            "fb_unc": pol.recheck_on_uncertainty,
            "fb_band": pol.recheck_margin_band,
        },
        "syn16": {
            "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "precision": round(prec, 4),
            "recall": round(rec_r, 4),
            "f1": round(f1, 4),
            "balanced_accuracy": round(0.5 * (tpr + tnr), 4),
            "frr": round(1 - tpr, 4),
            "far": round(1 - tnr, 4),
            "fallbacks": fb_syn,
            "mean_latency_ms": round(sum(syn_lats) / len(syn_lats), 2),
            "misses": misses,
        },
        "dev10_runtime": {
            "decisions": dict(decs),
            "total_claims": total_claims,
            "retained_claims": ret_claims,
            "covered_reqs": cov_reqs,
            "total_reqs": tot_reqs,
            "fallback_rate": round(fb_dev / total_claims, 4) if total_claims else 0.0,
            "inference_errors": inf_err,
            "mean_latency_ms": round(sum(dev_lats) / len(dev_lats), 2),
        },
    }


def main() -> None:
    out_dir = REPO_ROOT / "research" / "results" / "raw"
    out_dir.mkdir(parents=True, exist_ok=True)
    dev_cache = load_cached_generations_jsonl(str(out_dir / "dev_e0_generations.jsonl"))
    syn_suite = _synthetic_dev_suite()

    raw_nli = LocalNLIVerifier(local_files_only=True)
    t_load0 = time.perf_counter()
    raw_nli.load()
    nli_load_ms = round((time.perf_counter() - t_load0) * 1000.0, 2)
    cache_path = out_dir / "v3_dev_nli_pair_cache.json"
    nli = DiskCachedNLIVerifier(raw_nli, cache_path)

    base = V3_CONFIGS["V3_full"]
    experiments: List[Tuple[str, str, V3ConfigPolicy]] = []

    # Group 1: Reference configurations (including real independent legacy baselines!)
    for cid in ("E0", "E1", "E2", "E5_v2", "NLI_policy", "NLI_recheck", "V3_base", "V3_full"):
        experiments.append(("baselines", cid, V3_CONFIGS[cid]))

    # Group 2: NLI threshold sweep (entailment, contradiction)
    for ent, con in [(0.40, 0.50), (0.45, 0.55), (0.50, 0.60), (0.55, 0.65), (0.60, 0.70)]:
        experiments.append((
            "nli_thresholds",
            f"ent={ent:.2f}_con={con:.2f}",
            base.model_copy(update={"nli_entailment_threshold": ent, "nli_contradiction_threshold": con}),
        ))

    # Group 3: Requirement overlap matching sweep
    for rov, runc in [(0.15, 0.08), (0.20, 0.10), (0.25, 0.12), (0.35, 0.15)]:
        experiments.append((
            "req_matching",
            f"ov={rov:.2f}_unc={runc:.2f}",
            base.model_copy(update={"req_overlap_threshold": rov, "req_uncertain_overlap_threshold": runc}),
        ))

    # Group 4: Evidence recovery score threshold sweep
    for rec_s in [1.2, 1.5, 1.8, 2.2]:
        experiments.append((
            "evidence_alignment",
            f"rec_min={rec_s:.1f}",
            base.model_copy(update={"evidence_recovery_min_score": rec_s}),
        ))

    # Group 5: Fallback trigger & margin-band optimization (quality vs fallback rate!)
    trigger_variants = [
        ("all_triggers", dict(recheck_on_contradiction=True, recheck_on_neutral_essential=True, recheck_on_soft_warning=True, recheck_on_uncertainty=True, recheck_margin_band=None)),
        ("no_soft_warning", dict(recheck_on_contradiction=True, recheck_on_neutral_essential=True, recheck_on_soft_warning=False, recheck_on_uncertainty=True, recheck_margin_band=None)),
        ("no_uncertainty", dict(recheck_on_contradiction=True, recheck_on_neutral_essential=True, recheck_on_soft_warning=True, recheck_on_uncertainty=False, recheck_margin_band=None)),
        ("neutral_and_contra_only", dict(recheck_on_contradiction=True, recheck_on_neutral_essential=True, recheck_on_soft_warning=False, recheck_on_uncertainty=False, recheck_margin_band=None)),
        ("neutral_only", dict(recheck_on_contradiction=False, recheck_on_neutral_essential=True, recheck_on_soft_warning=False, recheck_on_uncertainty=False, recheck_margin_band=None)),
        ("borderline_band_0.25", dict(recheck_on_contradiction=True, recheck_on_neutral_essential=True, recheck_on_soft_warning=True, recheck_on_uncertainty=True, recheck_margin_band=0.25)),
        ("borderline_band_0.15", dict(recheck_on_contradiction=True, recheck_on_neutral_essential=True, recheck_on_soft_warning=True, recheck_on_uncertainty=True, recheck_margin_band=0.15)),
        ("nc_band_0.20", dict(recheck_on_contradiction=True, recheck_on_neutral_essential=True, recheck_on_soft_warning=False, recheck_on_uncertainty=False, recheck_margin_band=0.20)),
        ("neutral_band_0.20", dict(recheck_on_contradiction=False, recheck_on_neutral_essential=True, recheck_on_soft_warning=False, recheck_on_uncertainty=False, recheck_margin_band=0.20)),
    ]
    for name, upd in trigger_variants:
        experiments.append(("fallback_triggers", name, base.model_copy(update=upd)))

    # Group 6: Max recheck window count sweep (paired with neutral_and_contra_only)
    for mw in [1, 2, 3, 4]:
        experiments.append((
            "recheck_windows",
            f"max_win={mw}_nc_only",
            base.model_copy(update={"max_recheck_windows": mw, "recheck_on_soft_warning": False, "recheck_on_uncertainty": False}),
        ))

    # Group 7: Unit-normalization & safeguards ablation
    experiments.append(("ablations", "no_unit_norm", base.model_copy(update={"use_unit_normalized_nli": False})))

    t_sweep0 = time.perf_counter()
    results = [_eval_policy(lbl, grp, pol, dev_cache, syn_suite, nli) for grp, lbl, pol in experiments]
    nli.save()
    sweep_s = round(time.perf_counter() - t_sweep0, 2)

    rss_raw = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak_rss_mb = round(rss_raw / (1024 * 1024), 2) if sys.platform == "darwin" else round(rss_raw / 1024, 2)

    out = {
        "nli_model": nli.model_name,
        "nli_model_revision": nli.model_revision,
        "nli_load_ms": nli_load_ms,
        "peak_rss_mb": peak_rss_mb,
        "sweep_duration_s": sweep_s,
        "cache_hits": nli.hits,
        "cache_misses": nli.misses,
        "cache_entries": len(nli._store),
        "total_settings_tested": len(results),
        "results": results,
    }
    out_path = out_dir / "v3_dev_threshold_sweep.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")

    print(f"Saved {out_path} | settings={len(results)} | {sweep_s}s | cache hits/misses={nli.hits}/{nli.misses} | RSS={peak_rss_mb} MB")
    print(f"\n{'GROUP':18s} {'LABEL':24s} {'P':>5s} {'R':>5s} {'F1':>5s} {'balA':>5s} {'FRR':>5s} {'FAR':>5s} {'fb10':>5s} {'ans/prt/abs':>11s} {'covR':>5s} {'misses'}")
    for r in results:
        s = r["syn16"]
        d = r["dev10_runtime"]
        dec = d["decisions"]
        tri = f"{dec.get('answer',0)}/{dec.get('partial_answer',0)}/{dec.get('abstain',0)}"
        print(
            f"{r['group']:18s} {r['label']:24s} "
            f"{s['precision']:5.3f} {s['recall']:5.3f} {s['f1']:5.3f} {s['balanced_accuracy']:5.3f} "
            f"{s['frr']:5.3f} {s['far']:5.3f} {d['fallback_rate']:5.2f} {tri:>11s} "
            f"{d['covered_reqs']}/{d['total_reqs']:<3d} {s['misses']}"
        )


if __name__ == "__main__":
    main()
