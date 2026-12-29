"""
Controlled Technical Verification Benchmark evaluation runner (Part K2-K3).

Features:
  - Fail-closed gate: REFUSES to run on `draft_unverified` annotations.
    The sole override `--allow-unverified-dev-only` is strictly restricted to `--split dev`.
  - Runs actual local offline inference across E1, DeBERTa, MiniCheck, E5_v2, V3_cal_C12.
  - Builds strictly leak-free verifier inputs preserving individual evidence chunk provenance.
  - Evaluates dual targets: strict technical fidelity AND ordinary logical entailment.
  - Reports aggregate metrics, meaningful-paraphrase subset metrics, mutation-level breakdown,
    contrastive pair accuracy (micro, source-balanced macro, pairwise ranking), latency stats,
    and dependency-cluster bootstrap 95% confidence intervals.
  - Saves both JSON summary and per-case JSONL traces.
"""

import argparse
import json
import random
import statistics
import time
from collections import defaultdict
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

from research.utility_study.annotation_validation import (
    build_leak_free_verifier_input,
    filter_meaningful_subset,
    get_dual_evaluation_targets,
    validate_controlled_benchmark_gate,
)
from research.utility_study.configs import DEFAULT_BOOTSTRAP_REPLICATES, DEFAULT_SEED
from research.utility_study.statistical_analysis import error_detection_metrics, matched_pair_metrics
from research.utility_study.technical_warnings import check_claim_stv
from research.utility_study.verifiers.base import ClaimVerifier
from research.utility_study.verifiers.deberta_adapter import DeBERTaVerifierAdapter
from research.utility_study.verifiers.e1_adapter import E1VerifierAdapter
from research.utility_study.verifiers.metadata_prefix import MetadataAwareVerifierWrapper
from research.utility_study.verifiers.minicheck_adapter import MiniCheckVerifierAdapter
from research.utility_study.verifiers.v2_adapter import V2VerifierAdapter
from research.utility_study.verifiers.v3_adapter import V3VerifierAdapter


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


def _latency_summary(latencies_ms: Sequence[float], load_ms: float) -> Dict[str, float]:
    if not latencies_ms:
        return {"load_ms": round(load_ms, 2), "mean_ms": 0.0, "median_ms": 0.0, "p95_ms": 0.0, "total_ms": 0.0}
    sv = sorted(latencies_ms)
    return {
        "load_ms": round(load_ms, 2),
        "mean_ms": round(statistics.mean(sv), 3),
        "median_ms": round(statistics.median(sv), 3),
        "p95_ms": round(_percentile(sv, 0.95), 3),
        "total_ms": round(sum(sv), 2),
    }


def _build_verifier(
    name: str,
    local_files_only: bool = True,
    shared_deberta: Optional[DeBERTaVerifierAdapter] = None,
    shared_minicheck: Optional[MiniCheckVerifierAdapter] = None,
) -> ClaimVerifier:
    key = name.strip().lower()
    if key == "e1":
        return E1VerifierAdapter()
    if key in ("deberta", "deberta-mnli"):
        return shared_deberta if shared_deberta is not None else DeBERTaVerifierAdapter(local_files_only=local_files_only)
    if key in ("deberta_meta", "deberta-mnli+meta"):
        base = shared_deberta if shared_deberta is not None else DeBERTaVerifierAdapter(local_files_only=local_files_only)
        return MetadataAwareVerifierWrapper(base)
    if key in ("minicheck", "minicheck-flan-t5-large"):
        return shared_minicheck if shared_minicheck is not None else MiniCheckVerifierAdapter(local_files_only=local_files_only)
    if key in ("minicheck_meta", "minicheck-flan-t5-large+meta"):
        base = shared_minicheck if shared_minicheck is not None else MiniCheckVerifierAdapter(local_files_only=local_files_only)
        return MetadataAwareVerifierWrapper(base)
    if key in ("e5_v2", "v2"):
        nli = shared_deberta.inner if shared_deberta is not None else None
        return V2VerifierAdapter(nli=nli)
    if key in ("v3_cal_c12", "v3", "c12"):
        nli = shared_deberta.inner if shared_deberta is not None else None
        return V3VerifierAdapter(nli=nli)
    raise ValueError(f"Unsupported verifier '{name}'. Choose from: E1, DeBERTa, DeBERTa_meta, MiniCheck, MiniCheck_meta, E5_v2, V3_cal_C12.")


def _cluster_bootstrap_ci(
    records: Sequence[Dict[str, Any]],
    metric_fn: Callable[[Sequence[Dict[str, Any]]], Optional[float]],
    n_replicates: int,
    seed: int,
    cluster_key: str = "dependency_cluster",
) -> Optional[Dict[str, Any]]:
    if not records or n_replicates <= 0:
        return None
    by_cluster: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    for r in records:
        by_cluster[str(r.get(cluster_key) or r.get("source_group") or "unknown")].append(r)
    clusters = list(by_cluster.keys())
    if len(clusters) < 2:
        return {"n_clusters": len(clusters), "ci_95_low": None, "ci_95_high": None, "note": "insufficient_clusters"}

    rng = random.Random(seed)
    vals: List[float] = []
    for _ in range(n_replicates):
        sampled: List[Dict[str, Any]] = []
        for _ in range(len(clusters)):
            ck = clusters[rng.randrange(len(clusters))]
            sampled.extend(by_cluster[ck])
        v = metric_fn(sampled)
        if v is not None:
            vals.append(v)
    if not vals:
        return {"n_clusters": len(clusters), "ci_95_low": None, "ci_95_high": None, "note": "undefined_on_resamples"}
    vals.sort()
    return {
        "n_clusters": len(clusters),
        "n_valid_replicates": len(vals),
        "ci_95_low": round(_percentile(vals, 0.025), 4),
        "ci_95_high": round(_percentile(vals, 0.975), 4),
    }


def _evaluate_traces_for_target(
    traces: Sequence[Dict[str, Any]],
    target_key: str,
    n_replicates: int,
    seed: int,
) -> Dict[str, Any]:
    evaluable = [t for t in traces if t["predicted_support"] is not None]
    y_true_unsupp = [not bool(t[target_key]) for t in evaluable]
    y_pred_rej = [not bool(t["predicted_support"]) for t in evaluable]
    has_scores = all(t["support_score"] is not None for t in evaluable) and bool(evaluable)
    rej_scores = [1.0 - float(t["support_score"]) for t in evaluable] if has_scores else None
    metrics = error_detection_metrics(y_true_unsupp, y_pred_rej, continuous_reject_scores=rej_scores)

    def _bal_acc(rs: Sequence[Dict[str, Any]]) -> Optional[float]:
        return error_detection_metrics(
            [not bool(x[target_key]) for x in rs],
            [not bool(x["predicted_support"]) for x in rs],
        )["balanced_accuracy"]

    def _rec(rs: Sequence[Dict[str, Any]]) -> Optional[float]:
        return error_detection_metrics(
            [not bool(x[target_key]) for x in rs],
            [not bool(x["predicted_support"]) for x in rs],
        )["unsupported_recall"]

    def _spec(rs: Sequence[Dict[str, Any]]) -> Optional[float]:
        return error_detection_metrics(
            [not bool(x[target_key]) for x in rs],
            [not bool(x["predicted_support"]) for x in rs],
        )["supported_acceptance_rate"]

    return {
        "metrics": metrics,
        "n_evaluable": len(evaluable),
        "n_unavailable_or_error": len(traces) - len(evaluable),
        "bootstrap_95_ci": {
            "balanced_accuracy": _cluster_bootstrap_ci(evaluable, _bal_acc, n_replicates, seed),
            "unsupported_recall": _cluster_bootstrap_ci(evaluable, _rec, n_replicates, seed + 1),
            "supported_acceptance_rate": _cluster_bootstrap_ci(evaluable, _spec, n_replicates, seed + 2),
        },
    }


def _mutation_breakdown(traces: Sequence[Dict[str, Any]]) -> Dict[str, Any]:
    by_mut: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    for t in traces:
        by_mut[str(t.get("mutation_type") or "unknown")].append(t)
    out: Dict[str, Any] = {}
    for mt, grp in sorted(by_mut.items()):
        ev = [x for x in grp if x["predicted_support"] is not None]
        n = len(ev)
        acc = sum(1 for x in ev if x["predicted_support"])
        rej = n - acc
        out[mt] = {
            "n_total": len(grp),
            "n_evaluable": n,
            "accepted": acc,
            "rejected": rej,
            "acceptance_rate": round(acc / n, 4) if n else None,
            "rejection_rate": round(rej / n, 4) if n else None,
            "mean_latency_ms": round(statistics.mean(x["latency_ms"] for x in grp), 3) if grp else 0.0,
        }
    return out


def _pair_eval(
    traces_by_id: Dict[str, Dict[str, Any]],
    pairs: Sequence[Dict[str, Any]],
    n_replicates: int,
    seed: int,
) -> Dict[str, Any]:
    pair_rows: List[Dict[str, Any]] = []
    for p in pairs:
        sid = p.get("supported_case_id")
        mid = p.get("mutated_case_id")
        if sid not in traces_by_id or mid not in traces_by_id:
            continue
        st = traces_by_id[sid]
        mt = traces_by_id[mid]
        if st["predicted_support"] is None or mt["predicted_support"] is None:
            continue
        pair_rows.append({
            "pair_id": p.get("pair_id"),
            "source_group": st.get("dependency_cluster") or p.get("source_group") or "unknown",
            "dependency_cluster": st.get("dependency_cluster") or p.get("source_group") or "unknown",
            "supported_accepted": bool(st["predicted_support"]),
            "mutated_accepted": bool(mt["predicted_support"]),
            "supported_score": st.get("support_score"),
            "mutated_score": mt.get("support_score"),
        })
    res = matched_pair_metrics(pair_rows)
    res["bootstrap_95_ci_strict_micro"] = _cluster_bootstrap_ci(
        pair_rows,
        lambda rs: matched_pair_metrics(rs)["strict_paired_correctness_micro"],
        n_replicates,
        seed + 10,
    )
    return res


def run_controlled_evaluation(
    dataset_path: Path,
    output_path: Path,
    split: str = "test",
    pairs_path: Optional[Path] = None,
    verifier_names: Sequence[str] = ("E1", "DeBERTa", "MiniCheck", "E5_v2", "V3_cal_C12"),
    allow_unverified_dev_only: bool = False,
    limit: Optional[int] = None,
    bootstrap_replicates: int = DEFAULT_BOOTSTRAP_REPLICATES,
    seed: int = DEFAULT_SEED,
    local_files_only: bool = True,
) -> Dict[str, Any]:
    all_rows = [json.loads(l) for l in dataset_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    if split == "all":
        rows = all_rows
        expected_split = None
    else:
        rows = [r for r in all_rows if r.get("split") == split]
        expected_split = split

    if allow_unverified_dev_only and split != "dev":
        raise ValueError(
            f"Refusing --allow-unverified-dev-only on split='{split}'. "
            "Unverified overrides are strictly prohibited outside split='dev'."
        )
    require_verified = not allow_unverified_dev_only
    gate = validate_controlled_benchmark_gate(rows, require_verified=require_verified, expected_split=expected_split)
    if limit is not None:
        rows = rows[:limit]

    if pairs_path is None:
        cand = dataset_path.parent / "contrastive_pair_mapping_draft.json"
        if cand.exists():
            pairs_path = cand
    pairs: List[Dict[str, Any]] = []
    if pairs_path is None or not pairs_path.is_file():
        raise ValueError("A contrastive pair map is required.")
    full_pairs = json.loads(pairs_path.read_text(encoding="utf-8"))
    case_split = {r["stress_id"]: r["split"] for r in all_rows}
    pair_ids = set()
    for pair in full_pairs:
        sid, mid = pair["supported_case_id"], pair["mutated_case_id"]
        if split != "all" and pair["split"] != split and split not in (case_split.get(sid), case_split.get(mid)):
            continue
        if pair["pair_id"] in pair_ids or pair["split"] != case_split.get(sid) or pair["split"] != case_split.get(mid):
            raise ValueError(f"Duplicate or split-misaligned pair {pair['pair_id']}")
        pair_ids.add(pair["pair_id"])
        if require_verified and pair.get("annotation_status") != "verified":
            raise ValueError(f"Unverified contrastive pair {pair['pair_id']}")
        pairs.append(pair)
    if not pairs and require_verified:
        raise ValueError("No contrastive pairs for requested split.")

    # Resolve output paths cleanly (supports .json file path or directory)
    if output_path.suffix == ".json":
        summary_path = output_path
        traces_path = output_path.with_name(output_path.stem + "_traces.jsonl")
    else:
        output_path.mkdir(parents=True, exist_ok=True)
        summary_path = output_path / "controlled_eval_summary.json"
        traces_path = output_path / "controlled_eval_traces.jsonl"
    summary_path.parent.mkdir(parents=True, exist_ok=True)

    # Share loaded neural model instances to save memory/load time (never alters predictions)
    need_deberta = any(v.strip().lower() in ("deberta", "deberta-mnli", "deberta_meta", "deberta-mnli+meta", "e5_v2", "v2", "v3_cal_c12", "v3", "c12") for v in verifier_names)
    need_minicheck = any(v.strip().lower() in ("minicheck", "minicheck-flan-t5-large", "minicheck_meta", "minicheck-flan-t5-large+meta") for v in verifier_names)
    shared_deb = DeBERTaVerifierAdapter(local_files_only=local_files_only) if need_deberta else None
    shared_mc = MiniCheckVerifierAdapter(local_files_only=local_files_only) if need_minicheck else None

    all_traces: List[Dict[str, Any]] = []
    verifier_summaries: Dict[str, Any] = {}

    for vname in verifier_names:
        verifier = _build_verifier(vname, local_files_only=local_files_only, shared_deberta=shared_deb, shared_minicheck=shared_mc)
        if isinstance(verifier, MiniCheckVerifierAdapter):
            verifier.allow_diagnostic_tokenizer = allow_unverified_dev_only
        elif isinstance(verifier, MetadataAwareVerifierWrapper) and isinstance(verifier.inner, MiniCheckVerifierAdapter):
            verifier.inner.allow_diagnostic_tokenizer = allow_unverified_dev_only
        t_load = time.perf_counter()
        load_err: Optional[str] = None
        try:
            verifier.load()
        except Exception as exc:
            load_err = f"{type(exc).__name__}: {exc}"
        load_ms = (time.perf_counter() - t_load) * 1000.0

        v_traces: List[Dict[str, Any]] = []
        v_traces_by_id: Dict[str, Dict[str, Any]] = {}
        for row in rows:
            # STRICT LEAK-FREE INPUT: zero gold labels, mutation_type, notes, or requested_release
            lf = build_leak_free_verifier_input(row)
            ev_chunks = lf["evidence"]
            ev_text = "\n\n".join(e["text"] for e in ev_chunks if e.get("text"))
            ev_ids = [str(e.get("chunk_id") or e.get("evidence_id") or "") for e in ev_chunks if (e.get("chunk_id") or e.get("evidence_id"))]
            meta = {
                "chunk_id": ev_ids[0] if ev_ids else f"chunk_{lf['stress_id']}",
                "evidence_ids": ev_ids,
                "evidence_chunks": ev_chunks,
                "ts_number": lf.get("ts_number") or "",
                "release_version": lf.get("evidence_release") or "",
                "source_clause_id": lf.get("source_clause_id") or "",
            }
            if load_err and require_verified:
                raise RuntimeError(f"{vname}: {load_err}")
            if load_err:
                from research.utility_study.schemas import ClaimVerificationOutput
                out = ClaimVerificationOutput(
                    verifier_name=verifier.name,
                    claim_id=str(lf["stress_id"]),
                    evidence_ids=ev_ids,
                    verdict="unavailable",
                    error=load_err,
                )
            else:
                out = verifier.verify("claim", lf["claim_text"], ev_text, meta)

            if require_verified and (out.error or out.predicted_support is None):
                raise RuntimeError(f"{vname} inference failed on {lf['stress_id']}: {out.error or out.verdict}")
            # Evaluation labels attached strictly AFTER inference
            strict_sup, logical_sup = get_dual_evaluation_targets(row)
            tr = {
                "verifier_name": verifier.name,
                "model_revision": out.model_revision,
                "stress_id": lf["stress_id"],
                "split": row.get("split"),
                "dependency_cluster": row.get("dependency_cluster") or row.get("source_group"),
                "source_group": row.get("source_group"),
                "mutation_type": row.get("mutation_type"),
                "is_superficial_paraphrase": bool(row.get("is_superficial_paraphrase", False)),
                "strict_technical_fidelity_supported": strict_sup,
                "ordinary_logical_entailment_supported": logical_sup,
                "predicted_support": out.predicted_support,
                "support_score": out.support_score,
                "contradiction_score": out.contradiction_score,
                "verdict": out.verdict,
                "evidence_ids": out.evidence_ids,
                "input_token_count": out.input_token_count,
                "truncated": out.truncated,
                "latency_ms": out.latency_ms,
                "error": out.error,
                "native_metadata": out.native_metadata,
            }
            if verifier.name == "E1":
                start_warnings = time.perf_counter()
                warnings = (check_claim_stv("claim", lf["claim_text"], ev_text, ev_ids,
                                            evidence_release=lf["evidence_release"],
                                            source_clause=lf["source_clause_id"]) if out.predicted_support else [])
                tr["stv_warning_only"] = {
                    "checked": out.predicted_support is True,
                    "warnings": [w.model_dump(mode="json") for w in warnings],
                    "has_warning": any(w.severity != "none" for w in warnings),
                    "latency_ms": (time.perf_counter() - start_warnings) * 1000,
                }
            v_traces.append(tr)
            v_traces_by_id[str(lf["stress_id"])] = tr
            all_traces.append(tr)

        meaningful_traces = filter_meaningful_subset(v_traces)
        verifier_summaries[verifier.name] = {
            "load_error": load_err,
            "latency": _latency_summary([t["latency_ms"] for t in v_traces], load_ms),
            "truncated_count": sum(1 for t in v_traces if t["truncated"]),
            "strict_technical_fidelity": _evaluate_traces_for_target(
                v_traces, "strict_technical_fidelity_supported", bootstrap_replicates, seed
            ),
            "ordinary_logical_entailment": _evaluate_traces_for_target(
                v_traces, "ordinary_logical_entailment_supported", bootstrap_replicates, seed + 100
            ),
            "meaningful_subset_strict_fidelity": _evaluate_traces_for_target(
                meaningful_traces, "strict_technical_fidelity_supported", bootstrap_replicates, seed + 200
            ),
            "mutation_breakdown": _mutation_breakdown(v_traces),
            "contrastive_pairs": _pair_eval(v_traces_by_id, pairs, bootstrap_replicates, seed + 300),
        }

        if verifier.name == "E1":
            checked = [t for t in v_traces if t["stv_warning_only"]["checked"]]
            verifier_summaries["E1"]["stv_warning_only"] = {
                "n_e1_retained": len(checked),
                "warning_detection_on_retained": error_detection_metrics(
                    [not t["strict_technical_fidelity_supported"] for t in checked],
                    [t["stv_warning_only"]["has_warning"] for t in checked]),
                "total_warning_latency_ms": sum(t["stv_warning_only"]["latency_ms"] for t in checked),
            }

        if verifier is not shared_deb and verifier is not shared_mc and vname.strip().lower() in ("minicheck", "minicheck-flan-t5-large"):
            verifier.unload()

    if shared_mc is not None:
        shared_mc.unload()
    if shared_deb is not None:
        shared_deb.unload()

    summary = {
        "gate": gate,
        "dataset": str(dataset_path),
        "pairs_path": str(pairs_path) if pairs_path else None,
        "split": split,
        "n_evaluated_cases": len(rows),
        "n_meaningful_cases": len(filter_meaningful_subset(rows)),
        "verifiers_requested": list(verifier_names),
        "offline_local_files_only": local_files_only,
        "unverified_dev_diagnostic_mode": allow_unverified_dev_only,
        "warning": (
            "DIAGNOSTIC ONLY on unverified dev split — NOT confirmatory research results."
            if allow_unverified_dev_only else None
        ),
        "bootstrap_replicates": bootstrap_replicates,
        "seed": seed,
        "results": verifier_summaries,
        "traces_path": str(traces_path),
    }

    summary_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    traces_path.write_text("\n".join(json.dumps(t) for t in all_traces) + "\n", encoding="utf-8")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Fail-closed controlled stress-test evaluator.")
    parser.add_argument("--dataset", type=Path, required=True)
    parser.add_argument("--pairs", type=Path, default=None)
    parser.add_argument("--split", type=str, default="test", choices=["dev", "calibration", "test", "all"])
    parser.add_argument("--verifiers", type=str, default="E1,DeBERTa,MiniCheck,E5_v2,V3_cal_C12")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--allow-unverified-dev-only", action="store_true")
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--bootstrap-replicates", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    args = parser.parse_args()

    vlist = [v.strip() for v in args.verifiers.split(",") if v.strip()]
    summary = run_controlled_evaluation(
        dataset_path=args.dataset,
        output_path=args.output,
        split=args.split,
        pairs_path=args.pairs,
        verifier_names=vlist,
        allow_unverified_dev_only=args.allow_unverified_dev_only,
        limit=args.limit,
        bootstrap_replicates=args.bootstrap_replicates,
        seed=args.seed,
        local_files_only=True,
    )
    print(f"Controlled evaluation complete: split={args.split} cases={summary['n_evaluated_cases']} verifiers={list(summary['results'].keys())}")


if __name__ == "__main__":
    main()
