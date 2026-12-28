"""
Finalized Pre-Registered C01-C12 Calibration & Evaluation Runner (Frozen v3 @ ab8a18e).

Features:
  - Exact pre-registered C01-C12 grid from `paper/v3_calibration_grid.md`.
  - Fail-closed verification: refuses unverified `draft_unverified` benchmark
    items or annotations by default.
  - Separate independent annotation validation for `legacy_v2` (`E0`, `E1`,
    `E2`, `E5_v2`) and `v3.0` (`NLI_policy`, `NLI_recheck`, `V3_base`, `V3_full`).
  - Explicit risk denominators (`risk_numerator / risk_denominator`), exact
    one-sided 95% Clopper-Pearson upper bounds, and honest zero-coverage
    handling (`empirical_selective_risk=None`, `feasible=False`).
  - Writes reproducible policy freeze JSON (`policy_sha256`, `v3_code_sha256`,
    `frozen_v2_verifier_code_sha256`, `dataset_sha256`).

DO NOT run on unverified fresh benchmarks. Only execute after human sign-off.
"""

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))
sys.path.insert(0, str(REPO_ROOT / "existing_application"))

from research.data.benchmark_schema import AnnotationStatus, BenchmarkItem
from research.evaluation.joint_coverage import GoldClaimCoverageEntry, load_joint_coverage_mapping
from research.experiments.baseline_cache import CachedGenerationRecord, load_cached_generations_jsonl
from research.v3.configs import V3_CONFIGS, policy_sha256
from research.v3.disagreement_recheck import clear_recheck_cache
from research.v3.evaluation import (
    LEGACY_EXTRACTION_VERSION,
    V3ClaimAnnotationRecord,
    evaluate_v3_reports,
    validate_v3_annotation_integrity,
)
from research.v3.pipeline import run_v3_pipeline
from research.v3.schemas import EXTRACTION_VERSION, V3ConfigPolicy, V3VerificationReport
from research.verification.nli_verifier import LocalNLIVerifier
from research.verification.schemas import NLILabel, NLIVerificationResult


class DeterministicPairCacheVerifier:
    """In-memory deterministic NLI cache across repeated threshold-grid sweeps."""

    def __init__(self, inner: LocalNLIVerifier):
        self._inner = inner
        self.model_name = inner.model_name
        self.model_revision = getattr(inner, "model_revision", None)
        self.max_length = int(getattr(inner, "max_length", 512))
        self.hits = 0
        self.misses = 0
        self._store: Dict[Tuple[str, int, str, str], Dict[str, float]] = {}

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
        key = (str(self.model_revision or self.model_name), self.max_length, premise, hypothesis)
        if key in self._store:
            self.hits += 1
            scores = self._store[key]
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
            self._store[key] = dict(r.scores)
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

LEGACY_CONFIG_IDS = ("E0", "E1", "E2", "E5_v2")
V3_ABLATION_CONFIG_IDS = ("NLI_policy", "NLI_recheck", "V3_base", "V3_full")


def _dir_py_sha256(directory: Path) -> str:
    h = hashlib.sha256()
    for f in sorted(directory.glob("*.py")):
        h.update(f.name.encode("utf-8"))
        h.update(f.read_bytes())
    return h.hexdigest()


def build_preregistered_calibration_grid() -> List[Tuple[str, V3ConfigPolicy]]:
    """Returns the EXACT 12 pre-registered calibration points (C01-C12)."""
    base = V3_CONFIGS["V3_full"]
    specs: List[Tuple[str, Dict[str, Any]]] = [
        ("C01", {"nli_entailment_threshold": 0.45, "nli_contradiction_threshold": 0.55, "req_overlap_threshold": 0.25, "req_uncertain_overlap_threshold": 0.12, "recheck_margin_band": 0.25, "max_recheck_windows": 4, "recheck_on_soft_warning": True, "recheck_on_uncertainty": True}),
        ("C02", {"nli_entailment_threshold": 0.50, "nli_contradiction_threshold": 0.60, "req_overlap_threshold": 0.25, "req_uncertain_overlap_threshold": 0.12, "recheck_margin_band": 0.25, "max_recheck_windows": 4, "recheck_on_soft_warning": True, "recheck_on_uncertainty": True}),
        ("C03", {"nli_entailment_threshold": 0.55, "nli_contradiction_threshold": 0.65, "req_overlap_threshold": 0.25, "req_uncertain_overlap_threshold": 0.12, "recheck_margin_band": 0.25, "max_recheck_windows": 4, "recheck_on_soft_warning": True, "recheck_on_uncertainty": True}),
        ("C04", {"nli_entailment_threshold": 0.45, "nli_contradiction_threshold": 0.55, "req_overlap_threshold": 0.25, "req_uncertain_overlap_threshold": 0.12, "recheck_margin_band": None, "max_recheck_windows": 4, "recheck_on_soft_warning": True, "recheck_on_uncertainty": True}),
        ("C05", {"nli_entailment_threshold": 0.50, "nli_contradiction_threshold": 0.60, "req_overlap_threshold": 0.25, "req_uncertain_overlap_threshold": 0.12, "recheck_margin_band": None, "max_recheck_windows": 4, "recheck_on_soft_warning": True, "recheck_on_uncertainty": True}),
        ("C06", {"nli_entailment_threshold": 0.55, "nli_contradiction_threshold": 0.65, "req_overlap_threshold": 0.25, "req_uncertain_overlap_threshold": 0.12, "recheck_margin_band": None, "max_recheck_windows": 4, "recheck_on_soft_warning": True, "recheck_on_uncertainty": True}),
        ("C07", {"nli_entailment_threshold": 0.50, "nli_contradiction_threshold": 0.60, "req_overlap_threshold": 0.20, "req_uncertain_overlap_threshold": 0.10, "recheck_margin_band": 0.25, "max_recheck_windows": 4, "recheck_on_soft_warning": True, "recheck_on_uncertainty": True}),
        ("C08", {"nli_entailment_threshold": 0.50, "nli_contradiction_threshold": 0.60, "req_overlap_threshold": 0.25, "req_uncertain_overlap_threshold": 0.12, "recheck_margin_band": 0.15, "max_recheck_windows": 4, "recheck_on_soft_warning": True, "recheck_on_uncertainty": True}),
        ("C09", {"nli_entailment_threshold": 0.50, "nli_contradiction_threshold": 0.60, "req_overlap_threshold": 0.25, "req_uncertain_overlap_threshold": 0.12, "recheck_margin_band": 0.20, "max_recheck_windows": 4, "recheck_on_soft_warning": False, "recheck_on_uncertainty": False}),
        ("C10", {"nli_entailment_threshold": 0.50, "nli_contradiction_threshold": 0.60, "req_overlap_threshold": 0.25, "req_uncertain_overlap_threshold": 0.12, "recheck_margin_band": 0.25, "max_recheck_windows": 2, "recheck_on_soft_warning": True, "recheck_on_uncertainty": True}),
        ("C11", {"nli_entailment_threshold": 0.50, "nli_contradiction_threshold": 0.60, "req_overlap_threshold": 0.25, "req_uncertain_overlap_threshold": 0.12, "recheck_margin_band": 0.25, "max_recheck_windows": 3, "recheck_on_soft_warning": True, "recheck_on_uncertainty": True}),
        ("C12", {"nli_entailment_threshold": 0.50, "nli_contradiction_threshold": 0.60, "req_overlap_threshold": 0.25, "req_uncertain_overlap_threshold": 0.12, "recheck_margin_band": 0.25, "max_recheck_windows": 4, "recheck_on_soft_warning": False, "recheck_on_uncertainty": False}),
    ]
    return [(gid, base.model_copy(update={"config_id": f"V3_cal_{gid}", **upd})) for gid, upd in specs]


def _simplicity_rank(pol: V3ConfigPolicy) -> Tuple[int, int, int, int]:
    """Higher tuple = preferred conservative/simple setting during exact ties."""
    band_pref = 2 if pol.recheck_margin_band == 0.25 else (1 if pol.recheck_margin_band is None else 0)
    req_pref = 1 if pol.req_overlap_threshold == 0.25 else 0
    win_pref = 1 if pol.max_recheck_windows == 4 else 0
    trig_pref = 1 if (pol.recheck_on_soft_warning and pol.recheck_on_uncertainty) else 0
    return (band_pref, req_pref, win_pref, trig_pref)


def select_calibration_winner(
    candidates: Sequence[Dict[str, Any]],
    risk_target: float = 0.10,
    min_fallback_coverage: float = 0.30,
) -> Dict[str, Any]:
    """
    Applies the pre-registered selection objective & tie-breakers from `paper/v3_calibration_grid.md`.
    Handles zero-coverage candidates safely (never treated as 0% risk / feasible!).
    """
    if not candidates:
        raise ValueError("Cannot select winner from empty calibration candidate list.")

    def _feasible(c: Dict[str, Any]) -> bool:
        m = c["metrics"]
        risk = m.get("empirical_selective_risk")
        return (not m.get("zero_coverage", True)) and (risk is not None) and (risk <= risk_target)

    def _sort_key(c: Dict[str, Any]) -> Tuple[Any, ...]:
        m = c["metrics"]
        jc = m.get("joint_gold_claim_coverage") or {}
        micro_jc = jc.get("micro_joint_coverage")
        bal = m.get("claim_balanced_accuracy")
        total_claims = max(1, m["claim_tp"] + m["claim_fp"] + m["claim_fn"] + m["claim_tn"])
        fb_rate = m["fallback_triggered_total"] / total_claims
        return (
            float(m["overall_useful_answer_coverage"]),
            float(bal) if bal is not None else -1.0,
            float(micro_jc) if micro_jc is not None else -1.0,
            -fb_rate,
            _simplicity_rank(V3ConfigPolicy.model_validate(c["policy"])),
        )

    feasible = [c for c in candidates if _feasible(c)]
    if feasible:
        winner = max(feasible, key=_sort_key)
        return {
            "winner_grid_id": winner["grid_id"],
            "winner_policy_sha256": winner["policy_sha256"],
            "risk_target_met": True,
            "selection_mode": "feasible_max_useful_coverage",
            "winner": winner,
        }

    # Honest fallback when zero points meet risk <= 0.10
    non_zero = [
        c for c in candidates
        if (not c["metrics"].get("zero_coverage", True))
        and c["metrics"].get("empirical_selective_risk") is not None
    ]
    cov_ok = [c for c in non_zero if c["metrics"]["overall_useful_answer_coverage"] >= min_fallback_coverage]
    pool = cov_ok if cov_ok else non_zero
    if not pool:
        return {
            "winner_grid_id": None,
            "winner_policy_sha256": None,
            "risk_target_met": False,
            "selection_mode": "all_candidates_zero_coverage_no_winner",
            "winner": None,
        }
    winner = min(
        pool,
        key=lambda c: (
            c["metrics"]["empirical_selective_risk"],
            tuple(-x if isinstance(x, (int, float)) else 0 for x in _sort_key(c)[:4]),
        ),
    )
    return {
        "winner_grid_id": winner["grid_id"],
        "winner_policy_sha256": winner["policy_sha256"],
        "risk_target_met": False,
        "selection_mode": "fallback_lowest_risk_with_min_coverage" if cov_ok else "fallback_lowest_risk_any_coverage",
        "winner": winner,
    }


def _load_benchmark_jsonl(path: Path, require_verified: bool = True) -> List[BenchmarkItem]:
    items = [BenchmarkItem.model_validate_json(ln) for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if require_verified:
        unv = [it.question_id for it in items if it.annotation_status != AnnotationStatus.VERIFIED]
        if unv:
            raise ValueError(f"Fail-closed: unverified benchmark items rejected from {path}: {unv[:10]}")
    return items


def _load_annotations_jsonl(path: Path) -> List[V3ClaimAnnotationRecord]:
    return [V3ClaimAnnotationRecord.model_validate_json(ln) for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]


def run_calibration_sweep(
    benchmark_items: Sequence[BenchmarkItem],
    cached_records: Sequence[CachedGenerationRecord],
    v3_annotations: Sequence[V3ClaimAnnotationRecord],
    nli_verifier: LocalNLIVerifier,
    joint_coverage_mapping: Optional[Dict[str, List[GoldClaimCoverageEntry]]] = None,
    require_verified: bool = True,
    risk_target: float = 0.10,
    use_pair_cache: bool = True,
) -> Dict[str, Any]:
    """Executes the exact pre-registered C01-C12 sweep on a verified calibration split."""
    grid = build_preregistered_calibration_grid()
    candidates: List[Dict[str, Any]] = []
    cached_nli = DeterministicPairCacheVerifier(nli_verifier) if use_pair_cache else nli_verifier

    for gid, pol in grid:
        clear_recheck_cache()
        reports: Dict[str, V3VerificationReport] = {}
        for rec in cached_records:
            reports[rec.question_id] = run_v3_pipeline(
                rec.question, rec.generated_answer, rec.selected_evidence,
                policy=pol, nli_verifier=cached_nli,
            )
        ann_idx = validate_v3_annotation_integrity(
            benchmark_items, cached_records, reports, v3_annotations,
            require_verified=require_verified, expected_extraction_version=EXTRACTION_VERSION,
        )
        metrics = evaluate_v3_reports(
            benchmark_items, reports, ann_idx,
            joint_coverage_mapping=joint_coverage_mapping, cached_records=cached_records,
        )
        print(
            f"[{gid}] risk={metrics['risk_numerator']}/{metrics['risk_denominator']} ({metrics['empirical_selective_risk']}) "
            f"useful_cov={metrics['overall_useful_answer_coverage']} balAcc={metrics['claim_balanced_accuracy']} "
            f"fb={metrics['fallback_triggered_total']} cached_lat={metrics['mean_latency_ms']}ms",
            flush=True,
        )
        candidates.append({
            "grid_id": gid,
            "policy_sha256": policy_sha256(pol),
            "policy": pol.model_dump(mode="json"),
            "metrics": metrics,
        })

    selection = select_calibration_winner(candidates, risk_target=risk_target)
    return {
        "n_calibration_questions": len(benchmark_items),
        "risk_target": risk_target,
        "pair_cache_stats": (
            {"hits": cached_nli.hits, "misses": cached_nli.misses, "entries": len(cached_nli._store)}
            if use_pair_cache else None
        ),
        "frozen_v2_verifier_code_sha256": _dir_py_sha256(REPO_ROOT / "research" / "verification"),
        "v3_code_sha256": _dir_py_sha256(REPO_ROOT / "research" / "v3"),
        "candidates": candidates,
        "selection": selection,
    }


def run_full_evaluation(
    benchmark_items: Sequence[BenchmarkItem],
    cached_records: Sequence[CachedGenerationRecord],
    legacy_annotations: Sequence[V3ClaimAnnotationRecord],
    v3_annotations: Sequence[V3ClaimAnnotationRecord],
    nli_verifier: LocalNLIVerifier,
    calibrated_policy: Optional[V3ConfigPolicy] = None,
    legacy_joint_coverage: Optional[Dict[str, List[GoldClaimCoverageEntry]]] = None,
    v3_joint_coverage: Optional[Dict[str, List[GoldClaimCoverageEntry]]] = None,
    require_verified: bool = True,
) -> Dict[str, Any]:
    """Runs legacy baselines + v3 ablations (+ calibrated winner) with strictly separate annotation validation."""
    results: Dict[str, Any] = {}

    for cid in LEGACY_CONFIG_IDS:
        pol = V3_CONFIGS[cid]
        reports = {
            rec.question_id: run_v3_pipeline(
                rec.question, rec.generated_answer, rec.selected_evidence,
                policy=pol, nli_verifier=(nli_verifier if pol.use_nli else None),
            )
            for rec in cached_records
        }
        ann_idx = validate_v3_annotation_integrity(
            benchmark_items, cached_records, reports, legacy_annotations,
            require_verified=require_verified, expected_extraction_version=LEGACY_EXTRACTION_VERSION,
        )
        results[cid] = {
            "extraction_version": LEGACY_EXTRACTION_VERSION,
            "policy_sha256": policy_sha256(pol),
            "metrics": evaluate_v3_reports(
                benchmark_items, reports, ann_idx,
                joint_coverage_mapping=legacy_joint_coverage, cached_records=cached_records,
            ),
        }

    v3_list: List[Tuple[str, V3ConfigPolicy]] = [(cid, V3_CONFIGS[cid]) for cid in V3_ABLATION_CONFIG_IDS]
    if calibrated_policy is not None:
        v3_list.append((calibrated_policy.config_id, calibrated_policy))

    for cid, pol in v3_list:
        clear_recheck_cache()
        reports = {
            rec.question_id: run_v3_pipeline(
                rec.question, rec.generated_answer, rec.selected_evidence,
                policy=pol, nli_verifier=nli_verifier,
            )
            for rec in cached_records
        }
        ann_idx = validate_v3_annotation_integrity(
            benchmark_items, cached_records, reports, v3_annotations,
            require_verified=require_verified, expected_extraction_version=EXTRACTION_VERSION,
        )
        results[cid] = {
            "extraction_version": EXTRACTION_VERSION,
            "policy_sha256": policy_sha256(pol),
            "metrics": evaluate_v3_reports(
                benchmark_items, reports, ann_idx,
                joint_coverage_mapping=v3_joint_coverage, cached_records=cached_records,
            ),
        }

    return {
        "n_questions": len(benchmark_items),
        "frozen_v2_verifier_code_sha256": _dir_py_sha256(REPO_ROOT / "research" / "verification"),
        "v3_code_sha256": _dir_py_sha256(REPO_ROOT / "research" / "v3"),
        "configurations": results,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Pre-registered C01-C12 calibration & evaluation runner (frozen v3).")
    parser.add_argument("--mode", choices=["calibrate", "evaluate"], required=True)
    parser.add_argument("--benchmark", type=Path, required=True)
    parser.add_argument("--cached-generations", type=Path, required=True)
    parser.add_argument("--v3-annotations", type=Path, required=True)
    parser.add_argument("--legacy-annotations", type=Path, default=None)
    parser.add_argument("--v3-joint-coverage", type=Path, default=None)
    parser.add_argument("--legacy-joint-coverage", type=Path, default=None)
    parser.add_argument("--frozen-policy-json", type=Path, default=None)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    bench = _load_benchmark_jsonl(args.benchmark, require_verified=True)
    cached = load_cached_generations_jsonl(str(args.cached_generations))
    v3_anns = _load_annotations_jsonl(args.v3_annotations)
    v3_jc = load_joint_coverage_mapping(str(args.v3_joint_coverage), require_verified=True).questions if args.v3_joint_coverage else None
    nli = LocalNLIVerifier(local_files_only=True)
    nli.load()

    if args.mode == "calibrate":
        out = run_calibration_sweep(bench, cached, v3_anns, nli, joint_coverage_mapping=v3_jc, require_verified=True)
    else:
        if args.legacy_annotations is None:
            raise ValueError("--legacy-annotations is required in --mode evaluate (never reuse v3 annotations for legacy baselines!).")
        leg_anns = _load_annotations_jsonl(args.legacy_annotations)
        leg_jc = load_joint_coverage_mapping(str(args.legacy_joint_coverage), require_verified=True).questions if args.legacy_joint_coverage else None
        cal_pol = V3ConfigPolicy.model_validate_json(args.frozen_policy_json.read_text(encoding="utf-8")) if args.frozen_policy_json else None
        out = run_full_evaluation(
            bench, cached, leg_anns, v3_anns, nli,
            calibrated_policy=cal_pol, legacy_joint_coverage=leg_jc, v3_joint_coverage=v3_jc, require_verified=True,
        )

    out["dataset_sha256"] = hashlib.sha256(args.benchmark.read_bytes()).hexdigest()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"Saved {args.output}")


if __name__ == "__main__":
    main()
