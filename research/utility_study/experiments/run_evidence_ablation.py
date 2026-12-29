"""
Fail-closed runner for DeBERTa/MiniCheck x G0/G1/G2/G3 evidence ablation (Part D4).

Features:
  - Validates unique variant IDs (`variant_record_id` or `(claim_id, variant_id)`).
  - Fails closed on unverified evidence variants unless `--allow-unverified-dev-only`
    is explicitly passed AND all evaluated variants belong to the `dev` split.
  - Never assumes shortened/reconstructed evidence preserves parent gold support labels.
  - Runs actual local offline inference, records latency, truncation, token counts,
    per-variant traces, and G0 -> G1/G2/G3 verdict flip matrices.
"""

import argparse
import json
import statistics
import time
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence

from research.utility_study.verifiers.base import ClaimVerifier
from research.utility_study.verifiers.deberta_adapter import DeBERTaVerifierAdapter
from research.utility_study.verifiers.e1_adapter import E1VerifierAdapter
from research.utility_study.verifiers.minicheck_adapter import MiniCheckVerifierAdapter
from research.utility_study.verifiers.v2_adapter import V2VerifierAdapter
from research.utility_study.verifiers.v3_adapter import V3VerifierAdapter


def _build_verifier(name: str, local_files_only: bool = True, shared_deb: Optional[DeBERTaVerifierAdapter] = None) -> ClaimVerifier:
    key = name.strip().lower()
    if key == "e1":
        return E1VerifierAdapter()
    if key in ("deberta", "deberta-mnli"):
        return shared_deb if shared_deb is not None else DeBERTaVerifierAdapter(local_files_only=local_files_only)
    if key in ("minicheck", "minicheck-flan-t5-large"):
        return MiniCheckVerifierAdapter(local_files_only=local_files_only)
    if key in ("e5_v2", "v2"):
        return V2VerifierAdapter(nli=shared_deb.inner if shared_deb else None)
    if key in ("v3_cal_c12", "v3", "c12"):
        return V3VerifierAdapter(nli=shared_deb.inner if shared_deb else None)
    raise ValueError(f"Unsupported verifier '{name}'.")


def _validate_variant_rows(
    rows: Sequence[Dict[str, Any]],
    require_verified: bool = True,
) -> Dict[str, Any]:
    if not rows:
        raise ValueError("Evidence ablation gate failed: empty variants dataset.")
    seen_record_ids = set()
    seen_claim_variant = set()
    unverified = []
    for r in rows:
        cid = r.get("claim_id")
        vid = r.get("variant_id")
        if not cid or not vid:
            raise ValueError("Evidence ablation gate failed: row missing claim_id or variant_id.")
        rec_id = r.get("variant_record_id") or f"{cid}__{vid}"
        if rec_id in seen_record_ids:
            raise ValueError(f"Evidence ablation gate failed: duplicate variant_record_id '{rec_id}'.")
        seen_record_ids.add(rec_id)
        cv = (cid, vid)
        if cv in seen_claim_variant:
            raise ValueError(f"Evidence ablation gate failed: duplicate (claim_id, variant_id)={cv}.")
        seen_claim_variant.add(cv)
        st = r.get("sufficiency_status") or r.get("annotation_status")
        if require_verified and st not in ("verified_sufficient", "verified_insufficient"):
            unverified.append(rec_id)
    if unverified:
        raise ValueError(
            f"Evidence ablation gate failed: {len(unverified)} unverified evidence variants (e.g. {unverified[:5]})."
        )
    return {
        "gate_passed": True,
        "n_rows": len(rows),
        "unique_claims": len({r["claim_id"] for r in rows}),
        "unique_variant_types": sorted({r["variant_id"] for r in rows}),
        "require_verified": require_verified,
    }


def _flip_matrix(traces: Sequence[Dict[str, Any]], base_variant: str = "G0") -> Dict[str, Any]:
    by_claim: Dict[str, Dict[str, Dict[str, Any]]] = defaultdict(dict)
    for t in traces:
        by_claim[t["claim_id"]][t["variant_id"]] = t
    flips: Dict[str, Any] = {}
    all_vids = sorted({t["variant_id"] for t in traces if t["variant_id"] != base_variant})
    for vid in all_vids:
        stay_sup = stay_unsup = sup_to_unsup = unsup_to_sup = 0
        for _cid, vmap in by_claim.items():
            if base_variant not in vmap or vid not in vmap:
                continue
            b = vmap[base_variant]["predicted_support"]
            v = vmap[vid]["predicted_support"]
            if b is None or v is None:
                continue
            if b and v:
                stay_sup += 1
            elif (not b) and (not v):
                stay_unsup += 1
            elif b and (not v):
                sup_to_unsup += 1
            else:
                unsup_to_sup += 1
        flips[f"{base_variant}_to_{vid}"] = {
            "stay_supported": stay_sup,
            "stay_unsupported": stay_unsup,
            "supported_to_unsupported": sup_to_unsup,
            "unsupported_to_supported": unsup_to_sup,
            "total_paired": stay_sup + stay_unsup + sup_to_unsup + unsup_to_sup,
        }
    return flips


def run_evidence_ablation(
    variants_path: Path,
    output_path: Path,
    verifier_names: Sequence[str] = ("DeBERTa", "MiniCheck"),
    variant_ids_filter: Optional[Sequence[str]] = None,
    gold_dataset_path: Optional[Path] = None,
    allow_unverified_dev_only: bool = False,
    limit_claims: Optional[int] = None,
    local_files_only: bool = True,
    split: Optional[str] = None,
) -> Dict[str, Any]:
    rows = [json.loads(l) for l in variants_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    if split:
        rows = [row for row in rows if row.get("split") == split]
    if variant_ids_filter:
        allowed = set(variant_ids_filter)
        rows = [r for r in rows if r.get("variant_id") in allowed]

    if allow_unverified_dev_only:
        non_dev = [r.get("variant_record_id") or r.get("claim_id") for r in rows if r.get("split") != "dev"]
        if non_dev:
            raise ValueError(
                f"Refusing --allow-unverified-dev-only: {len(non_dev)} rows are not explicitly split='dev' (e.g. {non_dev[:5]})."
            )

    gate = _validate_variant_rows(rows, require_verified=not allow_unverified_dev_only)

    if limit_claims is not None:
        keep_claims = sorted({r["claim_id"] for r in rows})[:limit_claims]
        keep_set = set(keep_claims)
        rows = [r for r in rows if r["claim_id"] in keep_set]

    # Lookup parent claim texts strictly (and gold labels ONLY post-inference if provided)
    claim_texts: Dict[str, str] = {}
    gold_by_claim: Dict[str, Dict[str, Any]] = {}
    if gold_dataset_path and gold_dataset_path.exists():
        for ln in gold_dataset_path.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                obj = json.loads(ln)
                sid = obj.get("stress_id")
                if sid:
                    claim_texts[sid] = obj["claim_text"]
                    gold_by_claim[sid] = obj

    if output_path.suffix == ".json":
        summary_path = output_path
        traces_path = output_path.with_name(output_path.stem + "_traces.jsonl")
    else:
        output_path.mkdir(parents=True, exist_ok=True)
        summary_path = output_path / "evidence_ablation_summary.json"
        traces_path = output_path / "evidence_ablation_traces.jsonl"
    summary_path.parent.mkdir(parents=True, exist_ok=True)

    need_deb = any(v.strip().lower() in ("deberta", "deberta-mnli", "e5_v2", "v2", "v3_cal_c12", "v3", "c12") for v in verifier_names)
    shared_deb = DeBERTaVerifierAdapter(local_files_only=local_files_only) if need_deb else None

    all_traces: List[Dict[str, Any]] = []
    summaries: Dict[str, Any] = {}

    for vname in verifier_names:
        verifier = _build_verifier(vname, local_files_only=local_files_only, shared_deb=shared_deb)
        if isinstance(verifier, MiniCheckVerifierAdapter):
            verifier.allow_diagnostic_tokenizer = allow_unverified_dev_only
        t0 = time.perf_counter()
        load_err: Optional[str] = None
        try:
            verifier.load()
        except Exception as exc:
            load_err = f"{type(exc).__name__}: {exc}"
        load_ms = round((time.perf_counter() - t0) * 1000.0, 2)

        v_traces: List[Dict[str, Any]] = []
        for r in rows:
            cid = r["claim_id"]
            vid = r["variant_id"]
            rec_id = r.get("variant_record_id") or f"{cid}__{vid}"
            ctext = r.get("claim_text") or claim_texts.get(cid, "")
            if not ctext:
                raise ValueError(f"Missing claim_text for variant '{rec_id}'. Pass --gold-dataset or embed claim_text.")
            ev_ids = list(r.get("source_chunk_ids") or [rec_id])
            meta = {
                "chunk_id": ev_ids[0],
                "evidence_ids": ev_ids,
                "evidence_chunks": r.get("evidence_chunks", []),
                "ts_number": r.get("ts_number", ""),
                "release_version": r.get("evidence_release", ""),
                "source_clause_id": r.get("source_clause_id", ""),
            }
            if load_err and not allow_unverified_dev_only:
                raise RuntimeError(f"{vname}: {load_err}")
            if load_err:
                from research.utility_study.schemas import ClaimVerificationOutput
                out = ClaimVerificationOutput(
                    verifier_name=verifier.name,
                    claim_id=rec_id,
                    evidence_ids=ev_ids,
                    verdict="unavailable",
                    error=load_err,
                )
            else:
                out = verifier.verify("claim", ctext, r["evidence_text"], meta)

            if not allow_unverified_dev_only and (out.error or out.predicted_support is None):
                raise RuntimeError(f"{vname} inference failed on {rec_id}: {out.error or out.verdict}")
            parent_gold = gold_by_claim.get(cid, {})
            parent_lbl = parent_gold.get("strict_technical_fidelity_label") or parent_gold.get("expected_verification")
            tr = {
                "verifier_name": verifier.name,
                "model_revision": out.model_revision,
                "variant_record_id": rec_id,
                "claim_id": cid,
                "variant_id": vid,
                "sufficiency_status": r.get("sufficiency_status"),
                "char_length": r.get("char_length", len(r["evidence_text"])),
                "variant_support_label": r.get("variant_support_label"),
                "dependency_cluster": r.get("dependency_cluster"),
                "predicted_support": out.predicted_support,
                "support_score": out.support_score,
                "contradiction_score": out.contradiction_score,
                "verdict": out.verdict,
                "evidence_ids": out.evidence_ids,
                "input_token_count": out.input_token_count,
                "truncated": out.truncated,
                "latency_ms": out.latency_ms,
                "error": out.error,
                "parent_gold_label_reference_only": parent_lbl,
                "parent_label_preserved_verified": r.get("parent_label_preserved_verified"),
            }
            v_traces.append(tr)
            all_traces.append(tr)

        by_vid: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        for t in v_traces:
            by_vid[t["variant_id"]].append(t)
        per_variant: Dict[str, Any] = {}
        for vid, grp in sorted(by_vid.items()):
            ev = [x for x in grp if x["predicted_support"] is not None]
            scores = [x["support_score"] for x in ev if x["support_score"] is not None]
            labelled = [x for x in ev if x["sufficiency_status"] in ("verified_sufficient", "verified_insufficient")
                        and x["variant_support_label"] in ("entailed", "partially_supported", "contradicted", "not_stated", "ambiguous")]
            per_variant[vid] = {
                "n_variant_gold_scored": len(labelled),
                "variant_gold_accuracy": (sum(x["predicted_support"] == (x["variant_support_label"] == "entailed")
                                              for x in labelled) / len(labelled)) if labelled else None,
                "n_rows": len(grp),
                "n_evaluable": len(ev),
                "predicted_support_rate": round(sum(1 for x in ev if x["predicted_support"]) / len(ev), 4) if ev else None,
                "mean_support_score": round(statistics.mean(scores), 4) if scores else None,
                "mean_char_length": round(statistics.mean(x["char_length"] for x in grp), 1) if grp else 0.0,
                "mean_token_count": round(statistics.mean(x["input_token_count"] for x in grp), 1) if grp else 0.0,
                "truncated_count": sum(1 for x in grp if x["truncated"]),
                "mean_latency_ms": round(statistics.mean(x["latency_ms"] for x in grp), 3) if grp else 0.0,
                "n_verified_sufficient": sum(1 for x in grp if x["sufficiency_status"] == "verified_sufficient"),
            }

        summaries[verifier.name] = {
            "load_error": load_err,
            "load_ms": load_ms,
            "per_variant": per_variant,
            "flip_matrix_vs_G0": _flip_matrix(v_traces, base_variant="G0"),
        }
        if verifier is not shared_deb and vname.strip().lower() in ("minicheck", "minicheck-flan-t5-large"):
            verifier.unload()

    if shared_deb is not None:
        shared_deb.unload()

    summary = {
        "gate": gate,
        "variants_path": str(variants_path),
        "n_evaluated_rows": len(rows),
        "verifiers_requested": list(verifier_names),
        "unverified_dev_diagnostic_mode": allow_unverified_dev_only,
        "sufficiency_caveat": (
            "Shortened or reconstructed evidence variants (G1-G3) are NOT assumed to preserve parent "
            "gold support labels unless human-verified as `verified_sufficient`."
        ),
        "results": summaries,
        "traces_path": str(traces_path),
    }
    summary_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    traces_path.write_text("\n".join(json.dumps(t) for t in all_traces) + "\n", encoding="utf-8")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Fail-closed evidence-representation ablation runner.")
    parser.add_argument("--variants", type=Path, required=True)
    parser.add_argument("--verifiers", type=str, default="DeBERTa,MiniCheck")
    parser.add_argument("--split", choices=["dev", "calibration", "test"])
    parser.add_argument("--variant-ids", type=str, default=None)
    parser.add_argument("--gold-dataset", type=Path, default=None)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--allow-unverified-dev-only", action="store_true")
    parser.add_argument("--limit-claims", type=int, default=None)
    args = parser.parse_args()

    vlist = [v.strip() for v in args.verifiers.split(",") if v.strip()]
    vf = [x.strip() for x in args.variant_ids.split(",") if x.strip()] if args.variant_ids else None
    summary = run_evidence_ablation(
        variants_path=args.variants,
        output_path=args.output,
        verifier_names=vlist,
        variant_ids_filter=vf,
        split=args.split,
        gold_dataset_path=args.gold_dataset,
        allow_unverified_dev_only=args.allow_unverified_dev_only,
        limit_claims=args.limit_claims,
        local_files_only=True,
    )
    print(f"Evidence ablation complete: rows={summary['n_evaluated_rows']} verifiers={list(summary['results'].keys())}")


if __name__ == "__main__":
    main()
