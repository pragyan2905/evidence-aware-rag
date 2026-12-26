"""
Step 8 Experimental Dry Run (Development Split & Synthetic Dev Probes Only).

Validates the upgraded evaluation infrastructure (`run_experiments.py`,
`claim_audit.py`, `metrics.py`, `risk_coverage.py`, `statistical_tests.py`,
`stress_test_builder.py`) using REAL local DeBERTa inference on `dev` items
(`Q-001`–`Q-010`) without ever touching `calibration` or `test`.

Demonstrates:
  1. Default exclusion of `draft_unverified` items (`require_verified=True`).
  2. Independent generated-claim annotation (`GeneratedClaimAnnotation`, non-positional).
  3. E0 unchanged vs E1, E2, E3, E4_unscoped, E4, E5 over identical inputs & claims.
  4. Separate controlled dev stress-test evaluation (including paraphrases, unit
     conversions, weakening, boundary, modality, negation, condition, release mutations).
  5. Reproducible JSON artifacts saved to `research/results/tables/`.
"""

import json
import os
import sys
from pathlib import Path
from typing import Dict, List

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / "existing_application") not in sys.path:
    sys.path.insert(0, str(ROOT / "existing_application"))

from core.schemas import ChunkMetadata, RetrievedChunk, SourceType
from research.data.benchmark_schema import (
    AnnotationStatus,
    BenchmarkItem,
    GoldClaimSupport,
    MutationType,
    StressTestItem,
    load_benchmark_jsonl,
    validate_stress_test_dataset,
)
from research.data.stress_test_builder import generate_candidate_mutations_for_item, make_stress_item
from research.evaluation.claim_audit import GeneratedClaimAnnotation, export_generated_claims_for_audit
from research.evaluation.run_experiments import evaluate_stress_tests, run_e0_to_e5
from research.experiments.baseline_cache import CachedGenerationRecord
from research.verification.nli_verifier import LocalNLIVerifier
from research.verification.schemas import DecisionType

DEV_PATH = ROOT / "research" / "data" / "questions" / "natural_questions_pilot10.jsonl"
OUT_NAT = ROOT / "research" / "results" / "tables" / "dev_dry_run_natural.json"
OUT_STRESS = ROOT / "research" / "results" / "tables" / "dev_dry_run_stress.json"


def _to_chunk(ev) -> RetrievedChunk:
    meta = ChunkMetadata(
        chunk_id=ev.evidence_id,
        ts_number=ev.ts_number,
        series="38-series",
        release_version=ev.release_version,
        clause_id=ev.clause_id,
        clause_title="",
        breadcrumb=ev.clause_id,
        token_count=max(10, len(ev.text.split())),
        source_type=SourceType.CORPUS,
    )
    return RetrievedChunk(text=ev.text, metadata=meta, score=1.0)


def main() -> None:
    raw_dev: List[BenchmarkItem] = load_benchmark_jsonl(str(DEV_PATH))

    # 1. Demonstrate require_verified=True excludes all draft_unverified dev items
    try:
        run_e0_to_e5(
            cached_records=[],
            gold_items=raw_dev,
            require_verified=True,
        )
    except ValueError as exc:
        print(f"[Gate check] require_verified=True blocked unverified items cleanly: {exc}")

    # 2. Construct dry-run simulated benchmark copies in memory (never mutating files on disk)
    dev_items: List[BenchmarkItem] = []
    for it in raw_dev:
        # Resolve Q-010 complete comparative behavior in dry-run per updated annotation guidelines
        upd = {"annotation_status": AnnotationStatus.VERIFIED, "verified_by": "dev_dry_run"}
        if it.question_id == "Q-010":
            upd["expected_behavior"] = DecisionType.ANSWER
        dev_items.append(BenchmarkItem.model_validate({**it.model_dump(), **upd}))

    by_qid: Dict[str, BenchmarkItem] = {it.question_id: it for it in dev_items}

    # Build realistic cached RAG answers on dev subset including reordered, extra, and wrong claims
    cached: List[CachedGenerationRecord] = [
        CachedGenerationRecord(
            question_id="Q-002",
            question=by_qid["Q-002"].question,
            split="dev",
            category=by_qid["Q-002"].category.value,
            selected_evidence=[_to_chunk(e) for e in by_qid["Q-002"].evidence],
            generated_answer=by_qid["Q-002"].gold_claims[0].text.rstrip(".") + " [EV-002A][EV-002B].",
            citations=["EV-002A", "EV-002B"],
        ),
        CachedGenerationRecord(
            question_id="Q-003",
            question=by_qid["Q-003"].question,
            split="dev",
            category=by_qid["Q-003"].category.value,
            selected_evidence=[_to_chunk(e) for e in by_qid["Q-003"].evidence],
            generated_answer=" ".join(
                f"{gc.text.rstrip('.')} [{gc.evidence_ids[0]}]." for gc in by_qid["Q-003"].gold_claims
            ),
            citations=["EV-003"],
        ),
        CachedGenerationRecord(
            question_id="Q-008",
            question=by_qid["Q-008"].question,
            split="dev",
            category=by_qid["Q-008"].category.value,
            selected_evidence=[_to_chunk(e) for e in by_qid["Q-008"].evidence],
            generated_answer=" ".join(
                f"{gc.text.rstrip('.')} [{gc.evidence_ids[0]}]." for gc in by_qid["Q-008"].gold_claims
            ),
            citations=["EV-008_R17"],
        ),
        CachedGenerationRecord(
            question_id="Q-009",
            question=by_qid["Q-009"].question,
            split="dev",
            category=by_qid["Q-009"].category.value,
            selected_evidence=[_to_chunk(e) for e in by_qid["Q-009"].evidence],
            generated_answer="In Rel-17, the UE configures autonomous satellite coverage timer T350 to 450 ms [EV-009].",
            citations=["EV-009"],
        ),
        CachedGenerationRecord(
            # Q-010 answer with 1 valid Rel-17 claim + 1 unexpected hallucinated extra claim -> tests non-positional audit
            question_id="Q-010",
            question=by_qid["Q-010"].question,
            split="dev",
            category=by_qid["Q-010"].category.value,
            selected_evidence=[_to_chunk(e) for e in by_qid["Q-010"].evidence],
            generated_answer=(
                "The network enables dual satellite ephemeris broadcasting by default [EV-010_R17]. "
                "In Rel-17 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception, "
                "the UE clears VarRLF-Report unconditionally [EV-010_R17]."
            ),
            citations=["EV-010_R17"],
        ),
    ]

    # Export generated claims via shared extractor & independently annotate each (question_id, claim_id)
    draft_anns = export_generated_claims_for_audit(cached)
    claim_anns: List[GeneratedClaimAnnotation] = []
    for ann in draft_anns:
        if ann.question_id in {"Q-002", "Q-003", "Q-008"}:
            claim_anns.append(
                ann.model_copy(
                    update={
                        "factually_correct": True,
                        "retrieved_evidence_supported": GoldClaimSupport.ENTAILED,
                        "citation_supported": True,
                        "completeness_tag": "essential_gold_match",
                        "matched_gold_claim_id": f"{ann.question_id.replace('-', '')}_{ann.claim_id}",
                        "annotated_by": "dev_dry_run",
                        "annotation_status": AnnotationStatus.VERIFIED,
                    }
                )
            )
        elif ann.question_id == "Q-009":
            claim_anns.append(
                ann.model_copy(
                    update={
                        "factually_correct": False,
                        "retrieved_evidence_supported": GoldClaimSupport.NOT_STATED,
                        "citation_supported": False,
                        "completeness_tag": "unexpected_extra",
                        "annotated_by": "dev_dry_run",
                        "annotation_status": AnnotationStatus.VERIFIED,
                    }
                )
            )
        elif ann.question_id == "Q-010":
            is_valid_c2 = "VarRLF-Report" in ann.claim_text
            claim_anns.append(
                ann.model_copy(
                    update={
                        "factually_correct": is_valid_c2,
                        "retrieved_evidence_supported": GoldClaimSupport.ENTAILED if is_valid_c2 else GoldClaimSupport.NOT_STATED,
                        "citation_supported": is_valid_c2,
                        "completeness_tag": "essential_gold_match" if is_valid_c2 else "unexpected_extra",
                        "matched_gold_claim_id": "Q010_C1" if is_valid_c2 else None,
                        "annotated_by": "dev_dry_run",
                        "annotation_status": AnnotationStatus.VERIFIED,
                    }
                )
            )

    nli = LocalNLIVerifier(local_files_only=True)
    nli.load()
    nli.verify_pair("warmup", "Timer T300 is 100 ms.", "Timer T300 is 100 ms.", "warmup")

    nat_res = run_e0_to_e5(
        cached_records=cached,
        gold_items=dev_items,
        claim_annotations=claim_anns,
        split_filter="dev",
        evidence_mode="retrieved",
        require_verified=True,
        allow_positional_fallback=False,
        nli_verifier=nli,
    )
    OUT_NAT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_NAT, "w", encoding="utf-8") as f:
        json.dump(nat_res, f, indent=2)

    # 3. Controlled dev stress-test suite (paraphrases, conversions, weakening, boundary, entity/mod/neg/cond/release)
    stress_items: List[StressTestItem] = []
    for it in dev_items:
        for cand in generate_candidate_mutations_for_item(it):
            stress_items.append(
                cand.model_copy(
                    update={"annotation_status": AnnotationStatus.VERIFIED, "verified_by": "dev_dry_run"}
                )
            )

    # Add explicit dev paraphrase, equivalent unit conversion, inequality/range, and condition mutations on Q-008 & Q-002
    q8 = by_qid["Q-008"]
    q2 = by_qid["Q-002"]
    extra_stress = [
        make_stress_item(
            "ST_Q008_EQUIV_CLAUSE", q8, "Q-008_C1", MutationType.EQUIVALENT_CONVERSION,
            "Segmentation of a DL DCCH message applies strictly to RRCReconfiguration and RRCResume messages in Release 17.",
            GoldClaimSupport.ENTAILED, evidence=[q8.evidence[0]],
        ),
        make_stress_item(
            "ST_Q008_WRONG_MSG", q8, "Q-008_C1", MutationType.ENTITY_MISMATCH,
            "The segmentation of DL DCCH message is only applicable to SIB1 and Paging messages in Rel-17.",
            GoldClaimSupport.CONTRADICTED, evidence=[q8.evidence[0]],
        ),
        make_stress_item(
            "ST_Q002_PARA", q2, "Q-002_C1", MutationType.PARAPHRASE,
            "Provided that reportType is set to reportCGI, the measObject concerns NR FR2, and useAutonomousGaps is included, a RedCap UE with 1 Rx branch shall start T321 with 6 seconds for the measId.",
            GoldClaimSupport.ENTAILED, evidence=q2.evidence,
        ),
        make_stress_item(
            "ST_Q002_COND_OMIT", q2, "Q-002_C1", MutationType.CONDITION_OMISSION,
            "A RedCap UE with 1 Rx branch shall start timer T321 with 6 seconds when reportType is reportCGI.",
            GoldClaimSupport.PARTIALLY_SUPPORTED, evidence=q2.evidence,
        ),
    ]
    for es in extra_stress:
        stress_items.append(
            es.model_copy(update={"annotation_status": AnnotationStatus.VERIFIED, "verified_by": "dev_dry_run"})
        )

    st_val = validate_stress_test_dataset(stress_items, dev_items)
    assert st_val["valid"] is True, st_val["errors"]

    stress_res = evaluate_stress_tests(stress_items, nli_verifier=nli, split_filter="dev", require_verified=True)
    with open(OUT_STRESS, "w", encoding="utf-8") as f:
        json.dump(stress_res, f, indent=2)

    print("\n=== DEV DRY RUN SUMMARY (NATURAL SUBSET, n=5) ===")
    for k, v in nat_res["configs"].items():
        m = v["metrics"]
        print(
            f"  {k:26s} | cov={m['answer_coverage']} risk={m['selective_risk']} "
            f"cP={m['claim_support_precision']} cR={m['claim_support_recall']} balAcc={m['balanced_accuracy']} "
            f"compR={m['answer_completeness_recall']} lat={m['mean_verification_latency_ms']}ms"
        )

    print(f"\n=== DEV DRY RUN STRESS TEST SUMMARY (n={stress_res['num_cases']}) ===")
    for k, v in stress_res["configs"].items():
        print(
            f"  {k:26s} | acc={v['accuracy']} balAcc={v['balanced_accuracy']} macroF1={v['macro_f1']} "
            f"TPR={v['supported_claim_acceptance_rate']} TNR={v['unsupported_claim_rejection_rate']} "
            f"trivRej={v['trivial_always_reject_accuracy']} | conf={v['confusion']}"
        )


if __name__ == "__main__":
    main()
