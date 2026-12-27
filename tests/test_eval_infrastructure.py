"""
Unit tests for Step 8 evaluation infrastructure updates, stress-test isolation,
and benchmark review workflow:
  - Excludes `draft_unverified` items by default (`require_verified=True`).
  - Eliminates positional `gold_claims[idx]` matching via keyed `GeneratedClaimAnnotation`.
  - Preserves E0's original answer unchanged while sharing claim extraction.
  - Handles undefined metrics (zero coverage / zero accepted claims) explicitly.
  - Tests `grouped_paired_bootstrap_ci` clustering and `StressTestItem` split isolation.
"""

import os
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / "existing_application") not in sys.path:
    sys.path.insert(0, str(ROOT / "existing_application"))

from core.schemas import ChunkMetadata, RetrievedChunk, SourceType
from research.data.annotation_cli import format_item_for_review, get_verification_progress
from research.data.benchmark_schema import (
    AnnotationStatus,
    BenchmarkCategory,
    BenchmarkItem,
    ClaimAttributes,
    DatasetSplit,
    EvidencePassage,
    EvidenceSufficiency,
    GoldClaim,
    GoldClaimSupport,
    MutationType,
    validate_stress_test_dataset,
)
from research.data.stress_test_builder import generate_candidate_mutations_for_item, make_stress_item
from research.evaluation.claim_audit import GeneratedClaimAnnotation, export_generated_claims_for_audit
from research.evaluation.metrics import EvaluatedClaimRecord, EvaluatedQueryRecord, compute_evaluation_metrics
from research.evaluation.run_experiments import evaluate_stress_tests, run_e0_to_e5
from research.evaluation.statistical_tests import grouped_paired_bootstrap_ci
from research.experiments.baseline_cache import CachedGenerationRecord
from research.verification.nli_verifier import LocalNLIVerifier
from research.verification.schemas import DecisionType


def _chunk(cid: str, text: str, rel: str = "Rel-17") -> RetrievedChunk:
    return RetrievedChunk(
        text=text,
        metadata=ChunkMetadata(
            chunk_id=cid,
            ts_number="38.331",
            series="38-series",
            release_version=rel,
            clause_id="5.3.3.7",
            clause_title="",
            breadcrumb="5.3.3.7",
            token_count=20,
            source_type=SourceType.CORPUS,
        ),
        score=1.0,
    )


def _sample_benchmark(status: AnnotationStatus = AnnotationStatus.VERIFIED) -> BenchmarkItem:
    return BenchmarkItem(
        question_id="Q-TST-1",
        question="What timer value shall the UE configure for T300?",
        expected_answer="The UE shall configure timer T300 to 100 ms.",
        source_specs=["38.331"],
        relevant_releases=["Rel-17"],
        gold_clause_ids=["5.3.3.7"],
        source_group="grp_5337",
        evidence=[
            EvidencePassage(
                evidence_id="c1",
                ts_number="38.331",
                release_version="Rel-17",
                clause_id="5.3.3.7",
                text="The UE shall configure timer T300 to 100 ms.",
            )
        ],
        gold_claims=[
            GoldClaim(
                claim_id="C1",
                text="The UE shall configure timer T300 to 100 ms.",
                support_label=GoldClaimSupport.ENTAILED,
                evidence_ids=["c1"],
                attributes=ClaimAttributes(entity="UE", parameter="T300", value=100, unit="ms", modality="shall"),
            )
        ],
        evidence_sufficiency=EvidenceSufficiency.SUFFICIENT,
        expected_behavior=DecisionType.ANSWER,
        category=BenchmarkCategory.NUMERIC_PARAMETER,
        split=DatasetSplit.DEV,
        annotation_status=status,
        verified_by="pragyan" if status == AnnotationStatus.VERIFIED else "pending_human_verification",
    )


def test_excludes_draft_unverified_and_requires_non_positional_annotations():
    c1 = _chunk("c1", "The UE shall configure timer T300 to 100 ms.")
    cached = [
        CachedGenerationRecord(
            question_id="Q-TST-1",
            question="What timer value shall the UE configure for T300?",
            split="dev",
            category="numeric_parameter",
            selected_evidence=[c1],
            generated_answer="Timer T399 is set to 500 ms [c1]. The UE shall configure timer T300 to 100 ms [c1].",
            citations=["c1"],
        )
    ]

    draft_item = _sample_benchmark(AnnotationStatus.DRAFT_UNVERIFIED)
    with pytest.raises(ValueError, match="No eligible benchmark items"):
        run_e0_to_e5(cached, [draft_item], require_verified=True)

    ver_item = _sample_benchmark(AnnotationStatus.VERIFIED)
    # Without GeneratedClaimAnnotation and allow_positional_fallback=False -> fails loudly
    with pytest.raises(ValueError, match="GeneratedClaimAnnotation"):
        run_e0_to_e5(cached, [ver_item], require_verified=True, allow_positional_fallback=False)

    # Export claims and label in REVERSED order: C1 is unexpected false, C2 matches gold C1!
    exported = export_generated_claims_for_audit(cached)
    assert len(exported) == 2
    anns = [
        exported[0].model_copy(
            update={
                "factually_correct": False,
                "retrieved_evidence_supported": GoldClaimSupport.NOT_STATED,
                "citation_supported": False,
                "completeness_tag": "unexpected_extra",
                "annotated_by": "pragyan",
                "annotation_status": AnnotationStatus.VERIFIED,
            }
        ),
        exported[1].model_copy(
            update={
                "factually_correct": True,
                "retrieved_evidence_supported": GoldClaimSupport.ENTAILED,
                "citation_supported": True,
                "completeness_tag": "essential_gold_match",
                "matched_gold_claim_id": "C1",
                "annotated_by": "pragyan",
                "annotation_status": AnnotationStatus.VERIFIED,
            }
        ),
    ]
    nli = LocalNLIVerifier(
        model_name="mock-nli",
        score_pairs_fn=lambda ps: [
            {"entailment": 0.94, "neutral": 0.04, "contradiction": 0.02}
            if "T300" in h
            else {"entailment": 0.05, "neutral": 0.90, "contradiction": 0.05}
            for _p, h in ps
        ],
    )
    res = run_e0_to_e5(
        cached,
        [ver_item],
        claim_annotations=anns,
        require_verified=True,
        allow_positional_fallback=False,
        nli_verifier=nli,
    )
    # E0 must keep unchanged original decision (ANSWER) despite unsupported C1
    assert res["configs"]["E0_baseline"]["per_query"][0]["decision"] == "answer"
    # E5 detects T399=500ms missing/critical & blocks misleading answer OR keeps E4 separate
    assert set(res["configs"].keys()) >= {
        "E0_baseline",
        "E1_guardrails_baseline",
        "E2_nli_only_baseline",
        "E3_attribute_only",
        "E4_unscoped_ablation",
        "E4_combined_verification",
        "E5_combined_abstention",
    }
    assert "E4_vs_E4unscoped_claim_verification" in res["statistical_tests"]


def test_undefined_metrics_and_grouped_bootstrap():
    # Zero coverage & zero accepted claims -> explicit flags without ZeroDivisionError
    rec = EvaluatedQueryRecord(
        query_id="q0",
        source_group="grp0",
        config_name="E5",
        gold_answerable=True,
        predicted_decision=DecisionType.ABSTAIN,
        answer_is_correct=False,
        gold_claim_recall=0.0,
        claims=[EvaluatedClaimRecord(claim_id="C1", gold_supported=True, predicted_supported=False)],
    )
    m = compute_evaluation_metrics([rec])
    assert m["zero_coverage"] is True
    assert m["zero_accepted_claims"] is True
    assert m["selective_risk_defined"] is False
    assert m["claim_support_precision_defined"] is False

    # Grouped bootstrap preserves cluster structure
    g = grouped_paired_bootstrap_ci(
        ["g1", "g1", "g2", "g2", "g3", "g3"],
        [0.0, 0.0, 1.0, 0.0, 0.0, 0.0],
        [1.0, 1.0, 1.0, 1.0, 1.0, 1.0],
        n_boot=200,
    )
    assert g["n_items"] == 6
    assert g["n_groups"] == 3
    assert g["diff_b_minus_a"] > 0.0


def test_stress_test_builder_isolation_and_runner():
    parent = _sample_benchmark(AnnotationStatus.VERIFIED)
    cands = generate_candidate_mutations_for_item(parent)
    assert any(c.mutation_type == MutationType.MODALITY_WEAKENING for c in cands)
    assert any(c.expected_verification == GoldClaimSupport.PARTIALLY_SUPPORTED for c in cands)
    assert all(c.annotation_status == AnnotationStatus.DRAFT_UNVERIFIED for c in cands)

    # Cross-split leakage must be rejected by validate_stress_test_dataset
    leaked = make_stress_item(
        "ST_LEAK", parent, "C1", MutationType.ENTITY_MISMATCH,
        "The gNB shall configure timer T300 to 100 ms.", GoldClaimSupport.CONTRADICTED,
    ).model_copy(update={"split": DatasetSplit.TEST})
    val = validate_stress_test_dataset([leaked], [parent])
    assert val["valid"] is False
    assert any("mismatches parent" in e for e in val["errors"])

    # Verified dev stress items evaluate cleanly in evaluate_stress_tests
    verified_cands = [
        c.model_copy(update={"annotation_status": AnnotationStatus.VERIFIED, "verified_by": "pragyan"})
        for c in cands
    ]
    nli = LocalNLIVerifier(
        model_name="mock-nli",
        score_pairs_fn=lambda ps: [{"entailment": 0.80, "neutral": 0.10, "contradiction": 0.10} for _ in ps],
    )
    st_res = evaluate_stress_tests(verified_cands, nli_verifier=nli, split_filter="dev", require_verified=True)
    assert st_res["eval_mode"] == "stress_test"
    assert st_res["num_cases"] == len(verified_cands)
    e4_st = st_res["configs"]["E4_combined_verification"]
    assert e4_st["accuracy"] == 1.0
    assert e4_st["balanced_accuracy"] == 1.0
    assert e4_st["macro_f1"] == 1.0
    assert e4_st["supported_claim_acceptance_rate"] == 1.0
    assert e4_st["unsupported_claim_rejection_rate"] == 1.0
    assert e4_st["trivial_always_reject_accuracy"] < 0.80  # Balanced stress set contains positives
    assert "always_reject" in st_res["trivial_baselines"]
    assert "always_accept" in st_res["trivial_baselines"]
    assert e4_st["contradiction_rejection_rate"] == 1.0
    assert e4_st["weakening_fidelity_exact_rate"] == 1.0
    # Weakening preserves information_loss_weakening instead of collapsing to direct_contradiction
    weak_rows = [r for r in e4_st["per_item"] if r["mutation_type"] == "modality_weakening"]
    assert weak_rows and weak_rows[0]["verdict"] == "information_loss_weakening"


def test_q002_parameter_binding_ignores_trailing_scope_and_condition_identifiers():
    from research.verification.attribute_extractor import extract_claim_attributes

    q2 = (
        "A RedCap UE with 1 Rx branch shall start timer T321 with the timer value set to 6 seconds "
        "for the measId when reportType is reportCGI, the measObject concerns NR FR2, and useAutonomousGaps is included."
    )
    bindings = extract_claim_attributes(q2).bindings
    assert bindings and bindings[0].parameter == "T321"
    assert bindings[0].value == "6" and bindings[0].unit == "seconds"


def test_annotation_cli_progress_excludes_legacy_pilot():
    prog = get_verification_progress()
    assert prog["total_natural_questions"] == 60
    assert prog["draft_unverified"] + prog["verified"] == 60
    sample_text = format_item_for_review(_sample_benchmark(AnnotationStatus.DRAFT_UNVERIFIED))
    assert "QUESTION:" in sample_text and "ATOMIC GOLD CLAIMS" in sample_text


def test_factual_correctness_unknown_is_supported_and_excluded_from_binary_denominator():
    from research.evaluation.claim_audit import (
        FactualCorrectness,
        GeneratedClaimAnnotation,
        factual_correctness_to_optional_bool,
    )
    from research.evaluation.metrics import (
        EvaluatedClaimRecord,
        EvaluatedQueryRecord,
        compute_evaluation_metrics,
    )

    ann_unk = GeneratedClaimAnnotation(
        question_id="Q-009",
        claim_id="C3",
        claim_text="TS 38.133 specifies the default timing advance offset.",
        factually_correct="unknown",
        retrieved_evidence_supported=GoldClaimSupport.NOT_STATED,
        citation_supported=False,
        completeness_tag="unexpected_extra",
    )
    assert ann_unk.factually_correct == FactualCorrectness.UNKNOWN
    assert factual_correctness_to_optional_bool(ann_unk.factually_correct) is None

    # Legacy bools still normalize cleanly
    ann_true = GeneratedClaimAnnotation(
        question_id="Q-001",
        claim_id="C1",
        claim_text="PDCP serves RRC or SDAP.",
        factually_correct=True,
        retrieved_evidence_supported=GoldClaimSupport.ENTAILED,
        citation_supported=True,
        completeness_tag="essential_gold_match",
    )
    assert ann_true.factually_correct == FactualCorrectness.TRUE
    assert factual_correctness_to_optional_bool(ann_true.factually_correct) is True

    # Metric excludes unknown (None) from claim_factual_agreement denominator & reports factual_unknown_count
    qrec = EvaluatedQueryRecord(
        query_id="Q-001",
        config_name="E0",
        category="direct_factual",
        gold_answerable=True,
        predicted_decision=DecisionType.ANSWER,
        answer_is_correct=True,
        claims=[
            EvaluatedClaimRecord(
                claim_id="C1",
                gold_supported=True,
                predicted_supported=True,
                gold_factually_correct=True,
            ),
            EvaluatedClaimRecord(
                claim_id="C2",
                gold_supported=False,
                predicted_supported=False,
                gold_factually_correct=None,
            ),
        ],
    )
    m = compute_evaluation_metrics([qrec])
    assert m["claim_factual_agreement"] == 1.0
    assert m["factual_unknown_count"] == 1


def test_v2_eval_correctness_retained_content_aurc_and_accepted_citations():
    from research.evaluation.joint_coverage import GoldClaimCoverageEntry
    from research.evaluation.risk_coverage import compute_aurc

    # 1. AURC must return None when < 2 defined points exist (never deceptive 0.0)
    pts_one_def = [
        {"threshold": 0.0, "coverage": 0.1, "selective_risk": 0.0, "selective_risk_defined": True},
        {"threshold": 0.5, "coverage": 0.0, "selective_risk": None, "selective_risk_defined": False},
        {"threshold": 1.0, "coverage": 0.0, "selective_risk": None, "selective_risk_defined": False},
    ]
    assert compute_aurc(pts_one_def) is None

    # Defined points only -> exact trapezoid
    pts_two_def = [
        {"threshold": 0.0, "coverage": 1.0, "selective_risk": 0.4, "selective_risk_defined": True},
        {"threshold": 0.5, "coverage": 0.5, "selective_risk": 0.2, "selective_risk_defined": True},
        {"threshold": 1.0, "coverage": 0.0, "selective_risk": None, "selective_risk_defined": False},
    ]
    assert compute_aurc(pts_two_def) == 0.15

    # 2. Accepted-claim citation support differs from constant input-claim citation support
    qrec = EvaluatedQueryRecord(
        query_id="Q-1",
        config_name="E5",
        gold_answerable=True,
        predicted_decision=DecisionType.ANSWER,
        answer_is_correct=True,
        retained_claim_ids=["C1"],
        claims=[
            EvaluatedClaimRecord(claim_id="C1", gold_supported=True, predicted_supported=True, gold_citation_supported=True),
            EvaluatedClaimRecord(claim_id="C2", gold_supported=False, predicted_supported=False, gold_citation_supported=False),
        ],
    )
    m = compute_evaluation_metrics([qrec])
    assert m["input_claim_citation_support_rate"] == 0.5
    assert m["accepted_claim_citation_support_rate"] == 1.0
    assert m["accepted_claim_citation_support_defined"] is True

    # 3. Non-abstaining configs (E0, E3, E4, E4_unscoped) share identical retained-content metrics
    c1 = _chunk("c1", "The UE shall configure timer T300 to 100 ms.")
    cached = [
        CachedGenerationRecord(
            question_id="Q-TST-1",
            question="What timer value shall the UE configure for T300?",
            split="dev",
            category="numeric_parameter",
            selected_evidence=[c1],
            generated_answer="The UE shall configure timer T300 to 100 ms [c1].",
            citations=["c1"],
        )
    ]
    ver_item = _sample_benchmark(AnnotationStatus.VERIFIED)
    exported = export_generated_claims_for_audit(cached)
    anns = [
        exported[0].model_copy(
            update={
                "factually_correct": True,
                "retrieved_evidence_supported": GoldClaimSupport.ENTAILED,
                "citation_supported": True,
                "completeness_tag": "essential_gold_match",
                "matched_gold_claim_id": "C1",
                "annotated_by": "pragyan",
                "annotation_status": AnnotationStatus.VERIFIED,
            }
        )
    ]
    jc_map = {"Q-TST-1": [GoldClaimCoverageEntry(gold_claim_id="C1", sufficient_claim_sets=[["C1"]])]}
    # Force NLI contradiction so E4 rejects C1 at claim-level while still returning full unfiltered answer
    nli = LocalNLIVerifier(
        model_name="mock-nli",
        score_pairs_fn=lambda ps: [{"entailment": 0.02, "neutral": 0.03, "contradiction": 0.95} for _ in ps],
    )
    res = run_e0_to_e5(
        cached,
        [ver_item],
        claim_annotations=anns,
        joint_coverage_map=jc_map,
        require_verified=True,
        allow_positional_fallback=False,
        nli_verifier=nli,
    )
    e0 = res["configs"]["E0_baseline"]
    e4 = res["configs"]["E4_combined_verification"]
    assert e4["metrics"]["accepted_claims"] == 0
    assert e4["metrics"]["answer_coverage"] == e0["metrics"]["answer_coverage"] == 1.0
    assert e4["metrics"]["selective_risk"] == e0["metrics"]["selective_risk"] == 0.0
    assert e4["metrics"]["answer_completeness_recall"] == e0["metrics"]["answer_completeness_recall"] == 1.0
    assert e4["joint_gold_claim_coverage"]["micro_joint_coverage"] == e0["joint_gold_claim_coverage"]["micro_joint_coverage"] == 1.0
    assert res["statistical_tests"]["E4_vs_E2_claim_verification"]["assumption_note"].startswith("mcnemar_exploratory_unadjusted")
