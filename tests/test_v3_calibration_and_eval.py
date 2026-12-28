"""
Smoke & Unit Tests for Frozen v3 Evaluation Fixes and Pre-Registered C01-C12 Calibration Runner.
"""

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / "existing_application") not in sys.path:
    sys.path.insert(0, str(ROOT / "existing_application"))

from core.schemas import ChunkMetadata, RetrievedChunk, SourceType
from research.data.benchmark_schema import (
    AnnotationStatus,
    BenchmarkCategory,
    BenchmarkItem,
    DatasetSplit,
    EvidencePassage,
    EvidenceSufficiency,
    GoldClaim,
    GoldClaimSupport,
)
from research.evaluation.joint_coverage import GoldClaimCoverageEntry, JointCoverageMappingFile
from research.experiments.baseline_cache import CachedGenerationRecord
from research.experiments.run_v3_calibration_and_eval import (
    FROZEN_C12_POLICY_SHA256,
    build_preregistered_calibration_grid,
    run_calibration_sweep,
    run_full_evaluation,
    select_calibration_winner,
    verify_heldout_pre_execution_integrity,
)
from research.v3.configs import V3_CONFIGS
from research.v3.evaluation import (
    LEGACY_EXTRACTION_VERSION,
    V3ClaimAnnotationRecord,
    clopper_pearson_one_sided_upper,
    evaluate_v3_reports,
    resolve_gold_evidence_chunk_uuids,
    validate_dual_extraction_annotations,
)
from research.v3.pipeline import run_v3_pipeline
from research.v3.schemas import EXTRACTION_VERSION
from research.verification.nli_verifier import LocalNLIVerifier
from research.verification.schemas import DecisionType


def _ch(cid: str, text: str, rel: str = "Rel-17", ts: str = "38.331", cl: str = "5.3.3.7") -> RetrievedChunk:
    return RetrievedChunk(
        text=text,
        metadata=ChunkMetadata(
            chunk_id=cid, ts_number=ts, series="38-series", release_version=rel,
            clause_id=cl, clause_title="", breadcrumb=cl, token_count=30, source_type=SourceType.CORPUS,
        ),
        score=1.0,
    )


def _mock_nli(ent: float = 0.90, neu: float = 0.05, con: float = 0.05) -> LocalNLIVerifier:
    return LocalNLIVerifier(
        model_name="mock-cal-nli",
        score_pairs_fn=lambda ps: [{"entailment": ent, "neutral": neu, "contradiction": con} for _ in ps],
    )


def test_clopper_pearson_and_zero_coverage_handling():
    assert clopper_pearson_one_sided_upper(0, 0) is None
    assert clopper_pearson_one_sided_upper(0, 4) == pytest.approx(0.5271, abs=1e-3)
    assert clopper_pearson_one_sided_upper(4, 4) == 1.0

    # Zero-coverage candidate MUST NOT be selected as 0% risk feasible winner!
    base_pol = V3_CONFIGS["V3_full"].model_dump(mode="json")
    c_zero = {
        "grid_id": "C01", "policy_sha256": "aaa", "policy": base_pol,
        "metrics": {
            "zero_coverage": True, "empirical_selective_risk": None, "overall_useful_answer_coverage": 0.0,
            "claim_balanced_accuracy": 0.5, "claim_tp": 0, "claim_fp": 0, "claim_fn": 1, "claim_tn": 1,
            "fallback_triggered_total": 0, "joint_gold_claim_coverage": None,
        },
    }
    sel_zero = select_calibration_winner([c_zero], risk_target=0.10)
    assert sel_zero["winner_grid_id"] is None
    assert sel_zero["risk_target_met"] is False
    assert sel_zero["selection_mode"] == "all_candidates_zero_coverage_no_winner"

    # Feasible candidate beats higher-risk candidate
    c_good = {
        "grid_id": "C02", "policy_sha256": "bbb", "policy": base_pol,
        "metrics": {
            "zero_coverage": False, "empirical_selective_risk": 0.0, "overall_useful_answer_coverage": 0.6,
            "claim_balanced_accuracy": 0.9, "claim_tp": 5, "claim_fp": 0, "claim_fn": 1, "claim_tn": 4,
            "fallback_triggered_total": 1, "joint_gold_claim_coverage": {"micro_joint_coverage": 0.8},
        },
    }
    sel_ok = select_calibration_winner([c_zero, c_good], risk_target=0.10)
    assert sel_ok["winner_grid_id"] == "C02"
    assert sel_ok["risk_target_met"] is True


def test_gold_uuid_resolution_and_joint_completeness_credit():
    chunk_uuid = "12345678-1234-4234-8234-123456789abc"
    txt = "The UE shall configure timer T300 to 100 ms. The UE shall configure timer T301 to 200 ms."
    ch = _ch(chunk_uuid, txt, rel="Rel-17", ts="38.331", cl="5.3.3.7")
    item = BenchmarkItem(
        question_id="Q1", question="What are timers T300 and T301?", expected_answer="T300=100ms, T301=200ms",
        source_specs=["38.331"], relevant_releases=["Rel-17"], gold_clause_ids=["5.3.3.7"],
        evidence=[EvidencePassage(evidence_id="EV-001", text=txt, ts_number="38.331", release_version="Rel-17", clause_id="5.3.3.7")],
        gold_claims=[GoldClaim(claim_id="Q1_C1", text="T300 is 100 ms and T301 is 200 ms.", support_label=GoldClaimSupport.ENTAILED, evidence_ids=["EV-001"])],
        evidence_sufficiency=EvidenceSufficiency.SUFFICIENT, expected_behavior=DecisionType.ANSWER,
        category=BenchmarkCategory.NUMERIC_PARAMETER, split=DatasetSplit.CALIBRATION,
        annotation_status=AnnotationStatus.VERIFIED, verified_by="pragyan",
    )
    resolved = resolve_gold_evidence_chunk_uuids(item, [ch])
    assert resolved["EV-001"] == [chunk_uuid]

    cached = [CachedGenerationRecord(
        question_id="Q1", question=item.question, split="calibration", category="numeric_parameter",
        selected_evidence=[ch],
        generated_answer=f"The UE shall configure timer T300 to 100 ms [{chunk_uuid}]. The UE shall configure timer T301 to 200 ms [{chunk_uuid}].",
        citations=[chunk_uuid],
    )]
    rep = run_v3_pipeline(item.question, cached[0].generated_answer, [ch], config_id="V3_base", nli_verifier=_mock_nli())
    assert len(rep.extraction.claims) == 2
    c1, c2 = rep.extraction.claims[0], rep.extraction.claims[1]

    # Mark BOTH as auxiliary (no 1-to-1 match), semantic citation_supported=False,
    # BUT together they jointly satisfy Q1_C1!
    anns = {
        ("Q1", c.claim_id): V3ClaimAnnotationRecord(
            question_id="Q1", claim_id=c.claim_id, claim_text=c.raw_text, claim_hash=c.claim_hash,
            span_start=c.span_start, span_end=c.span_end, factually_correct="true",
            retrieved_evidence_supported=GoldClaimSupport.ENTAILED, citation_supported=False,
            completeness_tag="auxiliary", matched_gold_claim_id=None,
            annotation_status=AnnotationStatus.VERIFIED, annotated_by="pragyan",
        )
        for c in (c1, c2)
    }
    jc = {"Q1": [GoldClaimCoverageEntry(gold_claim_id="Q1_C1", sufficient_claim_sets=[[c1.claim_id, c2.claim_id]])]}
    ev = evaluate_v3_reports([item], {"Q1": rep}, anns, joint_coverage_mapping=jc, cached_records=cached)
    # Chunk UUID matched, yet semantic citation support stayed strictly 0.0!
    assert ev["original_citation_support_rate"] == 0.0
    assert ev["repaired_evidence_gold_chunk_uuid_match_rate"] == 1.0
    assert ev["gold_chunk_uuid_resolution_rate"] == 1.0
    # Strict 1-to-1 = 0, joint-aware = 1!
    assert ev["strict_full_answer_correct"] == 0
    assert ev["full_answer_correct"] == 1
    assert ev["empirical_selective_risk"] == 0.0
    assert ev["risk_denominator"] == 1
    assert ev["clopper_pearson_95_upper"] == pytest.approx(0.95, abs=1e-2)


def test_preregistered_grid_and_dual_extraction_smoke_test():
    grid = build_preregistered_calibration_grid()
    assert len(grid) == 12
    assert [g for g, _ in grid] == [f"C{i:02d}" for i in range(1, 13)]

    chunk_uuid = "aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee"
    txt = "The UE shall configure timer T300 to 100 ms."
    ch = _ch(chunk_uuid, txt)
    item = BenchmarkItem(
        question_id="Q1", question="What timer value shall the UE configure for T300?", expected_answer="100 ms",
        source_specs=["38.331"], relevant_releases=["Rel-17"], gold_clause_ids=["5.3.3.7"],
        evidence=[EvidencePassage(evidence_id="EV-001", text=txt, ts_number="38.331", release_version="Rel-17", clause_id="5.3.3.7")],
        gold_claims=[GoldClaim(claim_id="Q1_C1", text=txt, support_label=GoldClaimSupport.ENTAILED, evidence_ids=["EV-001"])],
        evidence_sufficiency=EvidenceSufficiency.SUFFICIENT, expected_behavior=DecisionType.ANSWER,
        category=BenchmarkCategory.NUMERIC_PARAMETER, split=DatasetSplit.CALIBRATION,
        annotation_status=AnnotationStatus.VERIFIED, verified_by="pragyan",
    )
    cached = [CachedGenerationRecord(
        question_id="Q1", question=item.question, split="calibration", category="numeric_parameter",
        selected_evidence=[ch], generated_answer=f"{txt} [{chunk_uuid}].", citations=[chunk_uuid],
    )]
    nli = _mock_nli()
    r_leg = run_v3_pipeline(item.question, cached[0].generated_answer, [ch], config_id="E2", nli_verifier=nli)
    r_v3 = run_v3_pipeline(item.question, cached[0].generated_answer, [ch], config_id="V3_full", nli_verifier=nli)

    leg_anns = [
        V3ClaimAnnotationRecord(
            question_id="Q1", claim_id=c.claim_id, claim_text=c.raw_text, claim_hash=c.claim_hash,
            extraction_version=LEGACY_EXTRACTION_VERSION, factually_correct="true",
            retrieved_evidence_supported=GoldClaimSupport.ENTAILED, citation_supported=True,
            completeness_tag="essential_gold_match", matched_gold_claim_id="Q1_C1",
            annotation_status=AnnotationStatus.VERIFIED, annotated_by="pragyan",
        )
        for c in r_leg.extraction.claims
    ]
    v3_anns = [
        V3ClaimAnnotationRecord(
            question_id="Q1", claim_id=c.claim_id, claim_text=c.raw_text, claim_hash=c.claim_hash,
            extraction_version=EXTRACTION_VERSION, span_start=c.span_start, span_end=c.span_end,
            factually_correct="true", retrieved_evidence_supported=GoldClaimSupport.ENTAILED,
            citation_supported=True, completeness_tag="essential_gold_match", matched_gold_claim_id="Q1_C1",
            annotation_status=AnnotationStatus.VERIFIED, annotated_by="pragyan",
        )
        for c in r_v3.extraction.claims
    ]

    # Cross-reusing v3 annotations on legacy extraction MUST fail closed!
    with pytest.raises(ValueError, match="Stale extraction_version"):
        validate_dual_extraction_annotations([item], cached, {"Q1": r_leg}, v3_anns, {"Q1": r_v3}, v3_anns)

    # Proper dual validation succeeds
    validate_dual_extraction_annotations([item], cached, {"Q1": r_leg}, leg_anns, {"Q1": r_v3}, v3_anns)

    # Smoke test full C01-C12 calibration sweep & full evaluation runner
    cal_out = run_calibration_sweep([item], cached, v3_anns, nli, require_verified=True)
    assert len(cal_out["candidates"]) == 12
    assert cal_out["selection"]["winner_grid_id"] is not None

    eval_out = run_full_evaluation([item], cached, leg_anns, v3_anns, nli, require_verified=True)
    assert set(eval_out["configurations"].keys()) == {"E0", "E1", "E2", "E5_v2", "NLI_policy", "NLI_recheck", "V3_base", "V3_full"}


def test_heldout_pre_execution_integrity_gate_fails_closed():
    from research.v3.schemas import V3ConfigPolicy
    c12_pol = V3ConfigPolicy.model_validate_json(
        (ROOT / "research" / "results" / "tables" / "fresh_calibration_frozen_v3_policy.json").read_text(encoding="utf-8")
    )
    chunk_uuid = "99999999-aaaa-4bbb-8ccc-dddddddddddd"
    txt = "The UE shall configure timer T399 to 150 ms."
    ch = _ch(chunk_uuid, txt, cl="9.9.9")
    item = BenchmarkItem(
        question_id="FTST-SMOKE", question="What timer value shall the UE configure for T399?",
        expected_answer="150 ms", source_specs=["38.331"], relevant_releases=["Rel-17"],
        gold_clause_ids=["9.9.9"], source_group="ts38.331_cl9.9.9",
        evidence=[EvidencePassage(evidence_id="EV-SMOKE", text=txt, ts_number="38.331", release_version="Rel-17", clause_id="9.9.9")],
        gold_claims=[GoldClaim(claim_id="FTST-SMOKE_C1", text=txt, support_label=GoldClaimSupport.ENTAILED, evidence_ids=["EV-SMOKE"])],
        evidence_sufficiency=EvidenceSufficiency.SUFFICIENT, expected_behavior=DecisionType.ANSWER,
        category=BenchmarkCategory.NUMERIC_PARAMETER, split=DatasetSplit.TEST,
        annotation_status=AnnotationStatus.VERIFIED, verified_by="pragyan",
    )
    cached = [CachedGenerationRecord(
        question_id="FTST-SMOKE", question=item.question, split="test", category="numeric_parameter",
        selected_evidence=[ch], generated_answer=f"{txt} [{chunk_uuid}].", citations=[chunk_uuid],
    )]
    nli = _mock_nli()
    r_leg = run_v3_pipeline(item.question, cached[0].generated_answer, [ch], config_id="E2", nli_verifier=nli)
    r_v3 = run_v3_pipeline(item.question, cached[0].generated_answer, [ch], policy=c12_pol, nli_verifier=nli)
    leg_anns = [
        V3ClaimAnnotationRecord(
            question_id="FTST-SMOKE", claim_id=c.claim_id, claim_text=c.raw_text, claim_hash=c.claim_hash,
            extraction_version=LEGACY_EXTRACTION_VERSION, factually_correct="true",
            retrieved_evidence_supported=GoldClaimSupport.ENTAILED, citation_supported=True,
            completeness_tag="essential_gold_match", matched_gold_claim_id="FTST-SMOKE_C1",
            annotation_status=AnnotationStatus.VERIFIED, annotated_by="pragyan",
        )
        for c in r_leg.extraction.claims
    ]
    v3_anns = [
        V3ClaimAnnotationRecord(
            question_id="FTST-SMOKE", claim_id=c.claim_id, claim_text=c.raw_text, claim_hash=c.claim_hash,
            extraction_version=EXTRACTION_VERSION, span_start=c.span_start, span_end=c.span_end,
            factually_correct="true", retrieved_evidence_supported=GoldClaimSupport.ENTAILED,
            citation_supported=True, completeness_tag="essential_gold_match", matched_gold_claim_id="FTST-SMOKE_C1",
            annotation_status=AnnotationStatus.VERIFIED, annotated_by="pragyan",
        )
        for c in r_v3.extraction.claims
    ]
    jc_leg = JointCoverageMappingFile(
        split="test", annotation_status=AnnotationStatus.VERIFIED, annotated_by="pragyan",
        questions={"FTST-SMOKE": [GoldClaimCoverageEntry(gold_claim_id="FTST-SMOKE_C1", sufficient_claim_sets=[["C1"]])]},
    )
    jc_v3 = JointCoverageMappingFile(
        split="test", annotation_status=AnnotationStatus.VERIFIED, annotated_by="pragyan",
        questions={"FTST-SMOKE": [GoldClaimCoverageEntry(gold_claim_id="FTST-SMOKE_C1", sufficient_claim_sets=[["C1"]])]},
    )

    # 1. Valid test state passes all checks
    audit = verify_heldout_pre_execution_integrity(
        [item], cached, leg_anns, v3_anns, c12_pol,
        legacy_jc_file=jc_leg, v3_jc_file=jc_v3,
        legacy_reports={"FTST-SMOKE": r_leg}, v3_reports={"FTST-SMOKE": r_v3},
        expected_policy_sha256=FROZEN_C12_POLICY_SHA256,
        prior_benchmark_paths=[ROOT / "research" / "data" / "questions" / "fresh_calibration_20_verified.jsonl"],
        exclusion_manifest_path=ROOT / "research" / "data" / "questions" / "fresh_benchmark_exclusion_manifest.json",
    )
    assert audit["gate_passed"] is True

    # 2. Unverified benchmark item fails
    unv_item = item.model_copy(update={"annotation_status": AnnotationStatus.DRAFT_UNVERIFIED})
    with pytest.raises(ValueError, match="unverified benchmark items"):
        verify_heldout_pre_execution_integrity([unv_item], cached, leg_anns, v3_anns, c12_pol)

    # 3. Wrong split fails
    cal_item = item.model_copy(update={"split": DatasetSplit.CALIBRATION})
    with pytest.raises(ValueError, match="split mismatch"):
        verify_heldout_pre_execution_integrity([cal_item], cached, leg_anns, v3_anns, c12_pol)

    # 4. Calibrated policy tampering fails
    with pytest.raises(ValueError, match="policy hash mismatch"):
        verify_heldout_pre_execution_integrity([item], cached, leg_anns, v3_anns, V3_CONFIGS["V3_base"])

    # 5. Frozen architecture tampering check fails
    with pytest.raises(ValueError, match="Frozen v2 hash mismatch"):
        verify_heldout_pre_execution_integrity([item], cached, leg_anns, v3_anns, c12_pol, expected_v2_sha256="0" * 64)

    # 6. Clause leakage against calibration fails
    leak_item = item.model_copy(update={"gold_clause_ids": ["4.4.2"], "source_specs": ["38.211"]})
    with pytest.raises(ValueError, match="clause/group overlap"):
        verify_heldout_pre_execution_integrity(
            [leak_item], cached, leg_anns, v3_anns, c12_pol,
            prior_benchmark_paths=[ROOT / "research" / "data" / "questions" / "fresh_calibration_20_verified.jsonl"],
        )

    # 7. Cache question drift fails
    bad_cache = [cached[0].model_copy(update={"question": "Drifted question?"})]
    with pytest.raises(ValueError, match="question text drift"):
        verify_heldout_pre_execution_integrity([item], bad_cache, leg_anns, v3_anns, c12_pol)

    # 8. Unverified or mismatched joint coverage fails
    bad_jc = jc_v3.model_copy(update={"annotation_status": AnnotationStatus.DRAFT_UNVERIFIED})
    with pytest.raises(ValueError, match="not verified"):
        verify_heldout_pre_execution_integrity([item], cached, leg_anns, v3_anns, c12_pol, v3_jc_file=bad_jc)
