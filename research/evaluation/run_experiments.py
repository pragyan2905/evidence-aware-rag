"""
Main Reproducible Experiment Runner (E0 -> E5 + E4_unscoped Ablation & Stress Tests).

Addresses all Step 8 Part A methodological requirements:
  1. Keeps E0's original generated answer completely unchanged; shared claim extraction
     measures E0 claims without altering E0's response or abstention flag.
  2. Uses identical generated answers, retrieved/oracle evidence, and shared extracted
     claims across E0-E5 and E4_unscoped.
  3. Eliminates positional matching (`gold_claims[idx]`) by requiring key-matched
     `GeneratedClaimAnnotation` records (with explicit opt-in legacy fallback only for tests).
  4. Rejects `draft_unverified` benchmark and stress-test items by default (`require_verified=True`).
  5. Independently evaluates factual correctness, retrieved-evidence support, citation support,
     and answer completeness (`gold_claim_recall`), separating verification accuracy (E3/E4)
     from selective answering (E5).
  6. Uses cluster/grouped paired bootstrap CIs (`question_id` / `source_group`) and exact
     McNemar tests on paired binary outcomes.
  7. Keeps natural benchmark, controlled stress-test, and oracle-evidence results strictly separate.
"""

import argparse
import hashlib
import json
import os
import sys
import time
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence, Tuple

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BACKEND_DIR = os.path.join(REPO_ROOT, "existing_application")
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from core.schemas import ChunkMetadata, QueryContext, RetrievedChunk, SourceType
from pipeline import step12_guardrails
from research.data.benchmark_schema import (
    AnnotationStatus,
    BenchmarkItem,
    EvidencePassage,
    StressTestItem,
    load_benchmark_jsonl,
    load_stress_tests_jsonl,
)
from research.evaluation.claim_audit import (
    GeneratedClaimAnnotation,
    factual_correctness_to_optional_bool,
    index_claim_annotations,
    is_claim_supported_label,
    load_claim_annotations_jsonl,
)
from research.evaluation.joint_coverage import (
    GoldClaimCoverageEntry,
    compute_joint_gold_claim_coverage,
    load_joint_coverage_mapping,
)
from research.evaluation.metrics import (
    EvaluatedClaimRecord,
    EvaluatedQueryRecord,
    compute_evaluation_metrics,
)
from research.evaluation.risk_coverage import sweep_risk_coverage
from research.evaluation.statistical_tests import (
    grouped_paired_bootstrap_ci,
    mcnemar_test,
    paired_bootstrap_ci,
)
from research.experiments.baseline_cache import (
    CachedGenerationRecord,
    load_cached_generations_jsonl,
)
from research.verification.claim_extraction import extract_claims
from research.verification.combined_verifier import (
    DEFAULT_MIN_SUPPORTED_RATIO,
    verify_claims_combined,
)
from research.verification.evidence_mapping import map_claims_to_evidence
from research.verification.nli_verifier import DEFAULT_NLI_MODEL, LocalNLIVerifier
from research.verification.pipeline import VerificationReport, run_pipeline_config, verify_answer
from research.verification.schemas import DecisionType, ExtractedClaim, FusionVerdictType


def _gold_answerable(item: BenchmarkItem) -> bool:
    return item.expected_behavior != DecisionType.ABSTAIN


def _evidence_passages_to_chunks(passages: Sequence[EvidencePassage]) -> List[RetrievedChunk]:
    chunks: List[RetrievedChunk] = []
    for p in passages:
        cid = p.chunk_id or p.evidence_id
        meta = ChunkMetadata(
            chunk_id=cid,
            ts_number=p.ts_number or "",
            series="38-series",
            release_version=p.release_version or "Unknown",
            clause_id=p.clause_id or "",
            clause_title="",
            breadcrumb=p.clause_id or "",
            token_count=max(1, len(p.text.split())),
            source_type=SourceType.CORPUS,
        )
        chunks.append(RetrievedChunk(text=p.text, metadata=meta, score=1.0))
    return chunks


def _filter_verified_benchmark(
    gold_items: Sequence[BenchmarkItem],
    split_filter: Optional[str],
    require_verified: bool,
) -> Tuple[List[BenchmarkItem], List[str]]:
    kept: List[BenchmarkItem] = []
    excluded_ids: List[str] = []
    for item in gold_items:
        if split_filter and item.split.value != split_filter:
            continue
        if require_verified and item.annotation_status != AnnotationStatus.VERIFIED:
            excluded_ids.append(item.question_id)
            continue
        kept.append(item)
    return kept, excluded_ids


def _resolve_claim_ground_truth(
    question_id: str,
    claim: ExtractedClaim,
    claim_idx: int,
    gold: BenchmarkItem,
    claim_ann_index: Optional[Dict[Tuple[str, str], GeneratedClaimAnnotation]],
    allow_positional_fallback: bool,
) -> Tuple[bool, Optional[str], Optional[bool], Optional[bool], Optional[bool], Optional[str]]:
    """
    Resolves independent gold labels for one extracted claim without positional bugs.
    Returns:
      (gold_supported, gold_label, factually_correct, citation_supported, completeness_relevant, matched_gold_id)
    """
    if claim_ann_index is not None:
        ann = claim_ann_index.get((question_id, claim.claim_id))
        if ann is None:
            raise ValueError(
                f"Missing independent GeneratedClaimAnnotation for ({question_id}, {claim.claim_id}); "
                "all generated claims (including unexpected claims) must be annotated."
            )
        sup = is_claim_supported_label(ann.retrieved_evidence_supported)
        return (
            sup,
            ann.retrieved_evidence_supported.value,
            factual_correctness_to_optional_bool(ann.factually_correct),
            ann.citation_supported,
            ann.completeness_tag == "essential_gold_match",
            ann.matched_gold_claim_id,
        )

    if allow_positional_fallback:
        if claim_idx < len(gold.gold_claims):
            gc = gold.gold_claims[claim_idx]
            sup = is_claim_supported_label(gc.support_label)
            return sup, gc.support_label.value, sup, None, sup, gc.claim_id
        return False, "not_stated", False, False, False, None

    raise ValueError(
        f"No GeneratedClaimAnnotation map provided for ({question_id}, {claim.claim_id}). "
        "Provide --claim-annotations for RAG evaluation or use stress/gold-diagnostic mode."
    )


def _eval_e0_record(
    cached: CachedGenerationRecord,
    gold: BenchmarkItem,
    shared_claims: Sequence[ExtractedClaim],
    evidence_chunks: Sequence[RetrievedChunk],
    claim_ann_index: Optional[Dict[Tuple[str, str], GeneratedClaimAnnotation]],
    allow_positional_fallback: bool,
) -> EvaluatedQueryRecord:
    """Evaluates E0 unchanged RAG response while measuring shared extracted claims."""
    ctx = QueryContext(
        original_query=cached.question,
        selected_evidence=list(evidence_chunks),
        final_answer=cached.generated_answer,
        citations=list(cached.citations),
        is_abstained=cached.is_abstained_in_e0,
    )
    ctx = step12_guardrails.execute(ctx)
    trace = ctx.pipeline_trace.steps[-1] if ctx.pipeline_trace.steps else None
    lat_ms = trace.duration_ms if trace else 0.0

    # E0 never uses post-hoc abstention from verification; its prediction reflects E0 only
    pred_decision = DecisionType.ABSTAIN if ctx.is_abstained else DecisionType.ANSWER
    gold_ans = _gold_answerable(gold)

    mappings = map_claims_to_evidence(shared_claims, evidence_chunks)
    map_by_id = {m.claim_id: m for m in mappings}

    entailed_gold_count = sum(1 for gc in gold.gold_claims if is_claim_supported_label(gc.support_label))
    matched_gold_ids: set[str] = set()
    claims_eval: List[EvaluatedClaimRecord] = []

    for idx, cl in enumerate(shared_claims):
        sup, lbl, fact_ok, cit_sup, comp_rel, mg_id = _resolve_claim_ground_truth(
            gold.question_id, cl, idx, gold, claim_ann_index, allow_positional_fallback
        )
        mp = map_by_id[cl.claim_id]
        pred_sup = pred_decision != DecisionType.ABSTAIN
        if pred_sup and comp_rel and mg_id:
            matched_gold_ids.add(mg_id)
        claims_eval.append(
            EvaluatedClaimRecord(
                claim_id=cl.claim_id,
                gold_supported=sup,
                predicted_supported=pred_sup,
                valid_citations_count=len(mp.evidence_chunk_ids),
                total_citations_count=len(mp.citation_ids),
                has_numeric_error=len(ctx.guardrails.ungrounded_numbers) > 0,
                gold_label=lbl,
                gold_factually_correct=fact_ok,
                gold_evidence_supported=sup,
                gold_citation_supported=cit_sup,
                completeness_relevant=comp_rel,
            )
        )

    completeness_recall = (
        round(len(matched_gold_ids) / entailed_gold_count, 4)
        if entailed_gold_count > 0
        else None
    )
    if not gold_ans:
        answer_ok = pred_decision == DecisionType.ABSTAIN
    else:
        answer_ok = (pred_decision != DecisionType.ABSTAIN) and (
            all(c.gold_supported for c in claims_eval) if claims_eval else True
        )

    return EvaluatedQueryRecord(
        query_id=gold.question_id,
        source_group=gold.source_group or gold.question_id,
        config_name="E0",
        category=gold.category.value,
        gold_answerable=gold_ans,
        predicted_decision=pred_decision,
        answer_is_correct=answer_ok,
        gold_claim_recall=completeness_recall,
        verification_latency_ms=lat_ms,
        retained_claim_ids=[] if pred_decision == DecisionType.ABSTAIN else [cl.claim_id for cl in shared_claims],
        claims=claims_eval,
    )


def _eval_config_record(
    paired: Sequence[Tuple[CachedGenerationRecord, BenchmarkItem]],
    config_id: str,
    evidence_mode: str,
    nli_verifier: Optional[LocalNLIVerifier],
    claim_ann_index: Optional[Dict[Tuple[str, str], GeneratedClaimAnnotation]],
    allow_positional_fallback: bool,
    enable_nli_scoping: bool = True,
    min_supported_ratio: float = DEFAULT_MIN_SUPPORTED_RATIO,
) -> Dict[str, Any]:
    """Runs one pipeline configuration (E1-E5 or E4_unscoped) over identical inputs."""
    records: List[EvaluatedQueryRecord] = []
    reports: List[VerificationReport] = []
    gold_answerable_flags: List[bool] = []
    gold_correct_if_answered: List[bool] = []
    per_query: List[Dict[str, Any]] = []
    raw_traces: List[Dict[str, Any]] = []

    for cached, gold in paired:
        chunks = (
            _evidence_passages_to_chunks(gold.evidence)
            if evidence_mode == "oracle"
            else list(cached.selected_evidence)
        )
        rep = run_pipeline_config(
            answer=cached.generated_answer,
            evidence_chunks=chunks,
            config_id=config_id,
            nli_verifier=nli_verifier,
            question_context=cached.question,
            min_supported_ratio=min_supported_ratio,
            enable_nli_scoping=enable_nli_scoping,
        )
        reports.append(rep)

        dec = rep.abstention_decision
        supported_set = set(dec.supported_claim_ids)
        # Non-abstaining verification-only configs (E3/E4/E4_unscoped) return the FULL
        # unfiltered answer verbatim, so retained-content answer-quality metrics
        # (`answer_is_correct`, `gold_claim_recall`, `joint_gold_claim_coverage`) must
        # evaluate what was actually returned (`retained_set`), while claim verification
        # metrics (`predicted_supported`) evaluate the verifier (`supported_set`).
        uses_abstention = config_id in {"E1", "E2", "E5"}
        all_claim_ids = [cl.claim_id for cl in rep.claim_extraction.claims]
        if uses_abstention:
            retained_set = set() if dec.decision == DecisionType.ABSTAIN else set(supported_set)
        else:
            retained_set = set(all_claim_ids)
        det_by_id = {d.claim_id: d for d in rep.deterministic_results}
        comb_by_id = {cv.claim_id: cv for cv in rep.combined_claim_results}
        map_by_id = {m.claim_id: m for m in rep.evidence_mappings}

        entailed_gold_count = sum(1 for gc in gold.gold_claims if is_claim_supported_label(gc.support_label))
        matched_gold_ids: set[str] = set()
        eval_claims: List[EvaluatedClaimRecord] = []

        for idx, cl in enumerate(rep.claim_extraction.claims):
            sup, lbl, fact_ok, cit_sup, comp_rel, mg_id = _resolve_claim_ground_truth(
                gold.question_id, cl, idx, gold, claim_ann_index, allow_positional_fallback
            )
            pred_sup = cl.claim_id in supported_set
            mp = map_by_id[cl.claim_id]
            dt = det_by_id.get(cl.claim_id)
            cv = comb_by_id.get(cl.claim_id)

            num_err = False
            if dt is not None:
                num_err = not dt.numeric_grounded
            elif cv is not None and "numeric" in cv.verifier_outputs:
                num_err = cv.verifier_outputs["numeric"].status == "mismatch"

            if dec.decision != DecisionType.ABSTAIN and (cl.claim_id in retained_set) and comp_rel and mg_id:
                matched_gold_ids.add(mg_id)

            eval_claims.append(
                EvaluatedClaimRecord(
                    claim_id=cl.claim_id,
                    gold_supported=sup,
                    predicted_supported=pred_sup,
                    valid_citations_count=len(mp.evidence_chunk_ids),
                    total_citations_count=len(mp.citation_ids),
                    has_numeric_error=num_err,
                    gold_label=lbl,
                    gold_factually_correct=fact_ok,
                    gold_evidence_supported=sup,
                    gold_citation_supported=cit_sup,
                    completeness_relevant=comp_rel,
                )
            )

        completeness_recall = (
            round(len(matched_gold_ids) / entailed_gold_count, 4)
            if entailed_gold_count > 0
            else None
        )
        gold_ans = _gold_answerable(gold)
        if not gold_ans:
            answer_ok = dec.decision == DecisionType.ABSTAIN
            correct_if_ans = False
        else:
            # For counterfactual risk-coverage sweep (`sweep_risk_coverage`),
            # `correct_if_ans` evaluates the subset retained IF abstention is enabled.
            verifier_retained_ok = (
                all(c.gold_supported for c in eval_claims if c.claim_id in supported_set)
                and len(supported_set) > 0
            )
            actual_retained_ok = (
                (all(c.gold_supported for c in eval_claims if c.claim_id in retained_set) if eval_claims else True)
                and (len(retained_set) > 0 if eval_claims else True)
            )
            correct_if_ans = verifier_retained_ok
            answer_ok = (dec.decision != DecisionType.ABSTAIN) and actual_retained_ok

        gold_answerable_flags.append(gold_ans)
        gold_correct_if_answered.append(correct_if_ans)

        eff_cfg = rep.config_name
        records.append(
            EvaluatedQueryRecord(
                query_id=gold.question_id,
                source_group=gold.source_group or gold.question_id,
                config_name=eff_cfg,
                category=gold.category.value,
                gold_answerable=gold_ans,
                predicted_decision=dec.decision,
                answer_is_correct=answer_ok,
                gold_claim_recall=completeness_recall,
                verification_latency_ms=rep.total_verification_latency_ms,
                retained_claim_ids=sorted(retained_set),
                claims=eval_claims,
            )
        )
        per_query.append({
            "question_id": gold.question_id,
            "source_group": gold.source_group or gold.question_id,
            "category": gold.category.value,
            "gold_answerable": gold_ans,
            "decision": dec.decision.value,
            "answer_is_correct": answer_ok,
            "gold_claim_recall": completeness_recall,
            "reason": dec.reason,
            "latency_ms": rep.total_verification_latency_ms,
            "num_claims": len(eval_claims),
            "supported_claims": len(supported_set),
        })
        raw_traces.append(rep.model_dump(mode="json"))

    rc_sweep = sweep_risk_coverage(
        reports=reports,
        gold_answerable=gold_answerable_flags,
        gold_correct_if_answered=gold_correct_if_answered,
    )

    return {
        "metrics": compute_evaluation_metrics(records),
        "risk_coverage": rc_sweep,
        "records": records,
        "per_query": per_query,
        "raw_traces": raw_traces,
    }


def run_e0_to_e5(
    cached_records: Sequence[CachedGenerationRecord],
    gold_items: Sequence[BenchmarkItem],
    claim_annotations: Optional[Sequence[GeneratedClaimAnnotation]] = None,
    joint_coverage_map: Optional[Dict[str, List[GoldClaimCoverageEntry]]] = None,
    split_filter: Optional[str] = None,
    evidence_mode: str = "retrieved",
    require_verified: bool = True,
    allow_positional_fallback: bool = False,
    nli_verifier: Optional[LocalNLIVerifier] = None,
    min_supported_ratio: float = DEFAULT_MIN_SUPPORTED_RATIO,
) -> Dict[str, Any]:
    """
    Runs all experimental configurations E0, E1, E2, E3, E4_unscoped, E4, E5
    over identical generated answers, evidence chunks, and extracted claims.
    """
    if evidence_mode not in {"retrieved", "oracle"}:
        raise ValueError(f"evidence_mode must be 'retrieved' or 'oracle', got {evidence_mode!r}")

    filtered_gold, excluded_unverified = _filter_verified_benchmark(
        gold_items, split_filter=split_filter, require_verified=require_verified
    )
    if not filtered_gold:
        raise ValueError(
            f"No eligible benchmark items remain (split={split_filter!r}, "
            f"require_verified={require_verified}, excluded_unverified={len(excluded_unverified)})."
        )

    cache_by_id = {c.question_id: c for c in cached_records}
    paired: List[Tuple[CachedGenerationRecord, BenchmarkItem]] = []
    for g in filtered_gold:
        if g.question_id in cache_by_id:
            paired.append((cache_by_id[g.question_id], g))

    if not paired:
        raise ValueError("No overlapping question_ids between verified benchmark items and cached generations.")

    claim_ann_index = (
        index_claim_annotations(claim_annotations, require_verified=require_verified)
        if claim_annotations is not None
        else None
    )

    # Compute E0 using original RAG output & shared deterministic claim extraction
    e0_records: List[EvaluatedQueryRecord] = []
    for cached, gold in paired:
        chunks = (
            _evidence_passages_to_chunks(gold.evidence)
            if evidence_mode == "oracle"
            else list(cached.selected_evidence)
        )
        shared_claims = extract_claims(cached.generated_answer).claims
        e0_records.append(
            _eval_e0_record(
                cached, gold, shared_claims, chunks, claim_ann_index, allow_positional_fallback
            )
        )
    e0_metrics = compute_evaluation_metrics(e0_records)

    cfg_specs = [
        ("E1_guardrails_baseline", "E1", False, True),
        ("E2_nli_only_baseline", "E2", True, True),
        ("E3_attribute_only", "E3", False, True),
        ("E4_unscoped_ablation", "E4", True, False),
        ("E4_combined_verification", "E4", True, True),
        ("E5_combined_abstention", "E5", True, True),
    ]
    cfg_results: Dict[str, Any] = {}
    for label, cfg_id, uses_nli, scoping in cfg_specs:
        cfg_results[label] = _eval_config_record(
            paired=paired,
            config_id=cfg_id,
            evidence_mode=evidence_mode,
            nli_verifier=nli_verifier if uses_nli else None,
            claim_ann_index=claim_ann_index,
            allow_positional_fallback=allow_positional_fallback,
            enable_nli_scoping=scoping,
            min_supported_ratio=min_supported_ratio,
        )

    # Grouped bootstrap CIs (clustered by source_group) & exact McNemar tests
    groups = [r.source_group or r.query_id for r in e0_records]
    e0_acc = [float(r.answer_is_correct) for r in e0_records]
    e1_acc = [float(r.answer_is_correct) for r in cfg_results["E1_guardrails_baseline"]["records"]]
    e2_acc = [float(r.answer_is_correct) for r in cfg_results["E2_nli_only_baseline"]["records"]]
    e5_acc = [float(r.answer_is_correct) for r in cfg_results["E5_combined_abstention"]["records"]]

    # Claim-level F1 / accuracy binary indicators for verification-only E3 / E4_unscoped / E4
    def _claim_correct_vec(recs: Sequence[EvaluatedQueryRecord]) -> Tuple[List[str], List[float]]:
        gids: List[str] = []
        vals: List[float] = []
        for r in recs:
            for c in r.claims:
                gids.append(r.source_group or r.query_id)
                vals.append(1.0 if c.predicted_supported == c.gold_supported else 0.0)
        return gids, vals

    c_groups, e2_claim_ok = _claim_correct_vec(cfg_results["E2_nli_only_baseline"]["records"])
    _, e3_claim_ok = _claim_correct_vec(cfg_results["E3_attribute_only"]["records"])
    _, e4u_claim_ok = _claim_correct_vec(cfg_results["E4_unscoped_ablation"]["records"])
    _, e4_claim_ok = _claim_correct_vec(cfg_results["E4_combined_verification"]["records"])

    stat_tests = {
        "E5_vs_E0_answer_accuracy": {
            "unit": "question",
            "grouped_bootstrap_ci": grouped_paired_bootstrap_ci(groups, e0_acc, e5_acc),
            "mcnemar": mcnemar_test([bool(x) for x in e0_acc], [bool(x) for x in e5_acc]),
            "assumption_note": "question_level_paired",
        },
        "E5_vs_E1_answer_accuracy": {
            "unit": "question",
            "grouped_bootstrap_ci": grouped_paired_bootstrap_ci(groups, e1_acc, e5_acc),
            "mcnemar": mcnemar_test([bool(x) for x in e1_acc], [bool(x) for x in e5_acc]),
            "assumption_note": "question_level_paired",
        },
        "E5_vs_E2_answer_accuracy": {
            "unit": "question",
            "grouped_bootstrap_ci": grouped_paired_bootstrap_ci(groups, e2_acc, e5_acc),
            "mcnemar": mcnemar_test([bool(x) for x in e2_acc], [bool(x) for x in e5_acc]),
            "assumption_note": "question_level_paired",
        },
        "E4_vs_E2_claim_verification": {
            "unit": "claim_clustered_by_source_group",
            "grouped_bootstrap_ci": grouped_paired_bootstrap_ci(c_groups, e2_claim_ok, e4_claim_ok),
            "mcnemar": mcnemar_test([bool(x) for x in e2_claim_ok], [bool(x) for x in e4_claim_ok]),
            "assumption_note": "mcnemar_exploratory_unadjusted_for_clustering; prefer grouped_bootstrap_ci",
        },
        "E4_vs_E3_claim_verification": {
            "unit": "claim_clustered_by_source_group",
            "grouped_bootstrap_ci": grouped_paired_bootstrap_ci(c_groups, e3_claim_ok, e4_claim_ok),
            "mcnemar": mcnemar_test([bool(x) for x in e3_claim_ok], [bool(x) for x in e4_claim_ok]),
            "assumption_note": "mcnemar_exploratory_unadjusted_for_clustering; prefer grouped_bootstrap_ci",
        },
        "E4_vs_E4unscoped_claim_verification": {
            "unit": "claim_clustered_by_source_group",
            "grouped_bootstrap_ci": grouped_paired_bootstrap_ci(c_groups, e4u_claim_ok, e4_claim_ok),
            "mcnemar": mcnemar_test([bool(x) for x in e4u_claim_ok], [bool(x) for x in e4_claim_ok]),
            "assumption_note": "mcnemar_exploratory_unadjusted_for_clustering; prefer grouped_bootstrap_ci",
        },
    }

    configs_out: Dict[str, Any] = {
        "E0_baseline": {
            "metrics": e0_metrics,
            "per_query": [
                {
                    "question_id": r.query_id,
                    "source_group": r.source_group,
                    "category": r.category,
                    "gold_answerable": r.gold_answerable,
                    "decision": r.predicted_decision.value,
                    "answer_is_correct": r.answer_is_correct,
                    "gold_claim_recall": r.gold_claim_recall,
                    "latency_ms": r.verification_latency_ms,
                }
                for r in e0_records
            ],
        }
    }
    for label, res in cfg_results.items():
        configs_out[label] = {
            "metrics": res["metrics"],
            "risk_coverage": res["risk_coverage"],
            "per_query": res["per_query"],
            "raw_traces": res["raw_traces"],
        }

    # Supplementary joint gold-claim coverage (evaluation-only, separate from strict
    # individual `answer_completeness_recall`, applied uniformly to E0..E5 & E4_unscoped)
    if joint_coverage_map is not None:
        configs_out["E0_baseline"]["joint_gold_claim_coverage"] = compute_joint_gold_claim_coverage(
            e0_records, joint_coverage_map
        )
        for label, res in cfg_results.items():
            configs_out[label]["joint_gold_claim_coverage"] = compute_joint_gold_claim_coverage(
                res["records"], joint_coverage_map
            )

    return {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "eval_mode": "natural",
        "evidence_mode": evidence_mode,
        "split": split_filter or "all",
        "require_verified": require_verified,
        "excluded_unverified_count": len(excluded_unverified),
        "excluded_unverified_ids": excluded_unverified,
        "num_queries": len(paired),
        "nli_model": nli_verifier.model_name if nli_verifier else DEFAULT_NLI_MODEL,
        "nli_model_revision": getattr(nli_verifier, "model_revision", None),
        "configs": configs_out,
        "statistical_tests": stat_tests,
    }


def evaluate_stress_tests(
    stress_items: Sequence[StressTestItem],
    nli_verifier: Optional[LocalNLIVerifier] = None,
    split_filter: Optional[str] = None,
    require_verified: bool = True,
) -> Dict[str, Any]:
    """
    Evaluates controlled synthetic mutations completely separately from the natural
    benchmark across E2 (NLI only), E3 (attribute only), E4_unscoped, and E4 (combined).
    Uses grouped paired bootstrap clustered by source_group / original_question_id.
    """
    filtered: List[StressTestItem] = []
    excluded_ids: List[str] = []
    for item in stress_items:
        if split_filter and item.split.value != split_filter:
            continue
        if require_verified and item.annotation_status != AnnotationStatus.VERIFIED:
            excluded_ids.append(item.stress_id)
            continue
        filtered.append(item)

    if not filtered:
        raise ValueError(
            f"No eligible stress-test items remain (split={split_filter!r}, "
            f"require_verified={require_verified}, excluded={len(excluded_ids)})."
        )

    nli = nli_verifier or LocalNLIVerifier(local_files_only=True)
    modes = [
        ("E2_nli_only_baseline", False, True, True),
        ("E3_attribute_only", True, False, True),
        ("E4_unscoped_ablation", True, True, False),
        ("E4_combined_verification", True, True, True),
    ]

    results_by_mode: Dict[str, Any] = {}
    correct_vecs: Dict[str, List[float]] = {}
    group_ids = [it.source_group or it.original_question_id for it in filtered]

    for label, uses_det, uses_nli, scoping in modes:
        t0 = time.perf_counter()
        per_item: List[Dict[str, Any]] = []
        by_mut: Dict[str, List[bool]] = {}
        ok_flags: List[float] = []

        for it in filtered:
            chunks = _evidence_passages_to_chunks(it.evidence)
            cids = [c.metadata.chunk_id for c in chunks]
            gold_sup = is_claim_supported_label(it.expected_verification)

            claim = ExtractedClaim(
                claim_id=it.stress_id,
                text=it.claim_text,
                source_sentence=it.claim_text,
                inline_citations=cids,
                is_critical=True,
                extraction_method="stress_test_input",
            )
            mappings = map_claims_to_evidence([claim], chunks)

            if not uses_det:
                _, agg_nli = nli.verify_claim_mappings(mappings, chunks)
                nli_res = agg_nli[0]
                pred_sup = (nli_res.inference_status == "ok" and nli_res.label.value == "entailment")
                verdict = nli_res.label.value
                reasons = [nli_res.error_message] if nli_res.inference_status == "inference_error" else []
            else:
                cvs = verify_claims_combined(
                    claims=[claim],
                    mappings=mappings,
                    evidence_chunks=chunks,
                    nli_verifier=nli if uses_nli else None,
                    use_nli=uses_nli,
                    question_context=it.question_context,
                    enable_nli_scoping=scoping,
                )
                cv = cvs[0]
                pred_sup = cv.claim_accepted
                verdict = cv.verdict.value
                reasons = cv.rejected_reasons

            is_ok = (pred_sup == gold_sup)
            ok_flags.append(1.0 if is_ok else 0.0)
            by_mut.setdefault(it.mutation_type.value, []).append(is_ok)
            per_item.append({
                "stress_id": it.stress_id,
                "original_question_id": it.original_question_id,
                "source_group": it.source_group or it.original_question_id,
                "mutation_type": it.mutation_type.value,
                "expected_verification": it.expected_verification.value,
                "gold_supported": gold_sup,
                "predicted_supported": pred_sup,
                "correct": is_ok,
                "verdict": verdict,
                "reasons": reasons,
            })

        total_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        n_tot = len(ok_flags)
        acc = round(sum(ok_flags) / n_tot, 4)
        tp = sum(1 for r in per_item if r["predicted_supported"] and r["gold_supported"])
        fp = sum(1 for r in per_item if r["predicted_supported"] and not r["gold_supported"])
        fn = sum(1 for r in per_item if not r["predicted_supported"] and r["gold_supported"])
        tn = sum(1 for r in per_item if not r["predicted_supported"] and not r["gold_supported"])

        tpr = round(tp / (tp + fn), 4) if (tp + fn) > 0 else None
        tnr = round(tn / (tn + fp), 4) if (tn + fp) > 0 else None
        bal_acc = round(0.5 * (tpr + tnr), 4) if (tpr is not None and tnr is not None) else None
        p_pos = (tp / (tp + fp)) if (tp + fp) > 0 else 0.0
        f1_pos = (2 * p_pos * (tpr or 0.0) / (p_pos + (tpr or 0.0))) if (p_pos + (tpr or 0.0)) > 0 else 0.0
        p_neg = (tn / (tn + fn)) if (tn + fn) > 0 else 0.0
        f1_neg = (2 * p_neg * (tnr or 0.0) / (p_neg + (tnr or 0.0))) if (p_neg + (tnr or 0.0)) > 0 else 0.0
        macro_f1 = round(0.5 * (f1_pos + f1_neg), 4)
        trivial_reject = round((tn + fp) / n_tot, 4) if n_tot > 0 else None

        # Separate contradiction detection vs technical fidelity/weakening awareness from strict support
        contra_items = [r for r in per_item if r["expected_verification"] == "contradicted"]
        contra_rej_rate = (
            round(sum(1 for r in contra_items if not r["predicted_supported"]) / len(contra_items), 4)
            if contra_items else None
        )
        weak_items = [r for r in per_item if r["expected_verification"] == "partially_supported"]
        weak_rej_rate = (
            round(sum(1 for r in weak_items if not r["predicted_supported"]) / len(weak_items), 4)
            if weak_items else None
        )
        weak_exact_rate = (
            round(sum(1 for r in weak_items if r["verdict"] == "information_loss_weakening") / len(weak_items), 4)
            if weak_items else None
        )

        correct_vecs[label] = ok_flags
        results_by_mode[label] = {
            "accuracy": acc,
            "balanced_accuracy": bal_acc,
            "macro_f1": macro_f1,
            "supported_claim_acceptance_rate": tpr,
            "unsupported_claim_rejection_rate": tnr,
            "contradiction_rejection_rate": contra_rej_rate,
            "weakening_rejection_rate": weak_rej_rate,
            "weakening_fidelity_exact_rate": weak_exact_rate,
            "rejection_specificity": tnr,
            "support_recall": tpr,
            "trivial_always_reject_accuracy": trivial_reject,
            "confusion": {"tp": tp, "fp": fp, "tn": tn, "fn": fn},
            "by_mutation_type": {
                m: {"count": len(vs), "accuracy": round(sum(vs) / len(vs), 4)}
                for m, vs in sorted(by_mut.items())
            },
            "total_latency_ms": total_ms,
            "per_item": per_item,
        }

    stat_tests = {
        "E4_vs_E2_stress_accuracy": {
            "grouped_bootstrap_ci": grouped_paired_bootstrap_ci(
                group_ids, correct_vecs["E2_nli_only_baseline"], correct_vecs["E4_combined_verification"]
            ),
            "mcnemar": mcnemar_test(
                [bool(x) for x in correct_vecs["E2_nli_only_baseline"]],
                [bool(x) for x in correct_vecs["E4_combined_verification"]],
            ),
        },
        "E4_vs_E3_stress_accuracy": {
            "grouped_bootstrap_ci": grouped_paired_bootstrap_ci(
                group_ids, correct_vecs["E3_attribute_only"], correct_vecs["E4_combined_verification"]
            ),
            "mcnemar": mcnemar_test(
                [bool(x) for x in correct_vecs["E3_attribute_only"]],
                [bool(x) for x in correct_vecs["E4_combined_verification"]],
            ),
        },
    }

    n_cases = len(filtered)
    n_pos = sum(1 for it in filtered if is_claim_supported_label(it.expected_verification))
    n_neg = n_cases - n_pos
    acc_rej = round(n_neg / n_cases, 4) if n_cases else 0.0
    acc_acc = round(n_pos / n_cases, 4) if n_cases else 0.0
    trivial_baselines = {
        "always_reject": {
            "accuracy": acc_rej,
            "balanced_accuracy": 0.5,
            "macro_f1": round((2 * acc_rej / (1.0 + acc_rej)) * 0.5, 4) if acc_rej > 0 else 0.0,
            "supported_claim_acceptance_rate": 0.0,
            "unsupported_claim_rejection_rate": 1.0 if n_neg > 0 else None,
            "confusion": {"tp": 0, "fp": 0, "tn": n_neg, "fn": n_pos},
        },
        "always_accept": {
            "accuracy": acc_acc,
            "balanced_accuracy": 0.5,
            "macro_f1": round((2 * acc_acc / (1.0 + acc_acc)) * 0.5, 4) if acc_acc > 0 else 0.0,
            "supported_claim_acceptance_rate": 1.0 if n_pos > 0 else None,
            "unsupported_claim_rejection_rate": 0.0,
            "confusion": {"tp": n_pos, "fp": n_neg, "tn": 0, "fn": 0},
        },
    }

    return {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "eval_mode": "stress_test",
        "split": split_filter or "all",
        "require_verified": require_verified,
        "excluded_unverified_count": len(excluded_ids),
        "num_cases": n_cases,
        "class_distribution": {"supported_positive": n_pos, "unsupported_or_weakened_negative": n_neg},
        "nli_model": nli.model_name,
        "nli_model_revision": getattr(nli, "model_revision", None),
        "trivial_baselines": trivial_baselines,
        "configs": results_by_mode,
        "statistical_tests": stat_tests,
    }


def run_e0_to_e3(
    cached_records: Sequence[CachedGenerationRecord],
    gold_items: Sequence[BenchmarkItem],
    split_filter: Optional[str] = None,
    nli_verifier: Optional[LocalNLIVerifier] = None,
) -> Dict[str, Any]:
    """
    Backward-compatible E0-E3 wrapper preserved for existing unit tests (`test_calibration_and_runner.py`).
    Uses legacy `deterministic_checks` + NLI (`use_attribute_verifier=False`).
    Use `run_e0_to_e5(..., require_verified=True)` for all formal Step 7/8 experiments.
    """
    cache_by_id = {c.question_id: c for c in cached_records}
    paired: List[Tuple[CachedGenerationRecord, BenchmarkItem]] = []
    for gold in gold_items:
        if split_filter and gold.split.value != split_filter:
            continue
        if gold.question_id in cache_by_id:
            paired.append((cache_by_id[gold.question_id], gold))
    if not paired:
        raise ValueError("No overlapping question_ids found between cached generations and gold items.")

    e0_records = [
        _eval_e0_record(
            c, g, extract_claims(c.generated_answer).claims, c.selected_evidence, None, True
        )
        for c, g in paired
    ]

    def _legacy_eval(cfg: str, uses_nli: bool, uses_det: bool) -> Dict[str, Any]:
        recs: List[EvaluatedQueryRecord] = []
        reports: List[VerificationReport] = []
        g_ans: List[bool] = []
        g_ok: List[bool] = []
        pq: List[Dict[str, Any]] = []
        for c, g in paired:
            rep = verify_answer(
                answer=c.generated_answer,
                evidence_chunks=c.selected_evidence,
                config_name=cfg,
                use_nli=uses_nli,
                use_deterministic=uses_det,
                use_attribute_verifier=False,
                use_abstention=True,
                nli_verifier=nli_verifier,
            )
            reports.append(rep)
            dec = rep.abstention_decision
            supp = set(dec.supported_claim_ids)
            m_map = {m.claim_id: m for m in rep.evidence_mappings}
            d_map = {d.claim_id: d for d in rep.deterministic_results}
            ev_cls = [
                EvaluatedClaimRecord(
                    claim_id=cl.claim_id,
                    gold_supported=(
                        is_claim_supported_label(g.gold_claims[i].support_label)
                        if i < len(g.gold_claims)
                        else False
                    ),
                    predicted_supported=cl.claim_id in supp,
                    valid_citations_count=len(m_map[cl.claim_id].evidence_chunk_ids),
                    total_citations_count=len(m_map[cl.claim_id].citation_ids),
                    has_numeric_error=(not d_map[cl.claim_id].numeric_grounded) if cl.claim_id in d_map else False,
                )
                for i, cl in enumerate(rep.claim_extraction.claims)
            ]
            ga = _gold_answerable(g)
            ans_ok = (dec.decision == DecisionType.ABSTAIN) if not ga else (
                dec.decision != DecisionType.ABSTAIN
                and len(supp) > 0
                and all(ec.gold_supported for ec in ev_cls if ec.claim_id in supp)
            )
            g_ans.append(ga)
            g_ok.append(ans_ok if ga else False)
            recs.append(
                EvaluatedQueryRecord(
                    query_id=g.question_id,
                    config_name=cfg,
                    category=g.category.value,
                    gold_answerable=ga,
                    predicted_decision=dec.decision,
                    answer_is_correct=ans_ok,
                    verification_latency_ms=rep.total_verification_latency_ms,
                    claims=ev_cls,
                )
            )
            pq.append({"question_id": g.question_id, "decision": dec.decision.value, "answer_is_correct": ans_ok})
        return recs, {
            "metrics": compute_evaluation_metrics(recs),
            "risk_coverage": sweep_risk_coverage(reports, g_ans, g_ok),
            "per_query": pq,
        }

    e1_recs, e1 = _legacy_eval("E1", False, True)
    e2_recs, e2 = _legacy_eval("E2", True, False)
    e3_recs, e3 = _legacy_eval("E3", True, True)
    return {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "split": split_filter or "all",
        "num_queries": len(paired),
        "configs": {
            "E0_baseline": {"metrics": compute_evaluation_metrics(e0_records)},
            "E1_deterministic": e1,
            "E2_nli": e2,
            "E3_combined": e3,
        },
        "statistical_tests": {
            "E3_vs_E0_accuracy": {
                "bootstrap_ci": paired_bootstrap_ci(
                    [float(r.answer_is_correct) for r in e0_records],
                    [float(r.answer_is_correct) for r in e3_recs],
                ),
                "mcnemar": mcnemar_test(
                    [r.answer_is_correct for r in e0_records],
                    [r.answer_is_correct for r in e3_recs],
                ),
            },
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run E0-E5 evaluation on natural or stress-test benchmarks.")
    parser.add_argument("--eval-mode", choices=["natural", "stress_test"], default="natural")
    parser.add_argument("--evidence-mode", choices=["retrieved", "oracle"], default="retrieved")
    parser.add_argument("--cache", help="CachedGenerationRecord JSONL (required for natural mode).")
    parser.add_argument("--gold", help="BenchmarkItem JSONL (for natural mode).")
    parser.add_argument("--claim-annotations", help="Verified GeneratedClaimAnnotation JSONL.")
    parser.add_argument("--joint-coverage", help="Optional verified evaluation-only joint gold-claim coverage JSON.")
    parser.add_argument("--stress", help="StressTestItem JSONL (required for stress_test mode).")
    parser.add_argument("--split", default=None, help="Split filter: dev, calibration, or test.")
    parser.add_argument("--allow-unverified", action="store_true", help="Dev dry-run override to allow draft_unverified items.")
    parser.add_argument("--out", default=os.path.join(REPO_ROOT, "research", "results", "tables", "experiment_results.json"))
    args = parser.parse_args()

    nli = LocalNLIVerifier(local_files_only=True)
    nli.load()
    nli.verify_pair("warmup", "Timer T300 is 100 ms.", "Timer T300 is 100 ms.", "warmup")

    if args.eval_mode == "natural":
        if not args.cache or not args.gold:
            parser.error("--cache and --gold are required for --eval-mode natural")
        cached = load_cached_generations_jsonl(args.cache)
        gold = load_benchmark_jsonl(args.gold)
        claim_anns = load_claim_annotations_jsonl(args.claim_annotations) if args.claim_annotations else None
        joint_cov = (
            load_joint_coverage_mapping(args.joint_coverage, require_verified=not args.allow_unverified).questions
            if args.joint_coverage
            else None
        )
        summary = run_e0_to_e5(
            cached_records=cached,
            gold_items=gold,
            claim_annotations=claim_anns,
            joint_coverage_map=joint_cov,
            split_filter=args.split,
            evidence_mode=args.evidence_mode,
            require_verified=not args.allow_unverified,
            allow_positional_fallback=False,
            nli_verifier=nli,
        )
    else:
        if not args.stress:
            parser.error("--stress is required for --eval-mode stress_test")
        stress_items = load_stress_tests_jsonl(args.stress)
        summary = evaluate_stress_tests(
            stress_items=stress_items,
            nli_verifier=nli,
            split_filter=args.split,
            require_verified=not args.allow_unverified,
        )

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print(f"Saved {args.eval_mode} results to {args.out}")


if __name__ == "__main__":
    main()
