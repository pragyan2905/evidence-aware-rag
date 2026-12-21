import os
import sys

ROOT = os.path.dirname(os.path.dirname(__file__))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "existing_application"))

from core.schemas import ChunkMetadata, RetrievedChunk, SourceType
from research.evaluation.metrics import (
    EvaluatedClaimRecord,
    EvaluatedQueryRecord,
    compute_evaluation_metrics,
)
from research.evaluation.risk_coverage import compute_aurc, sweep_risk_coverage
from research.evaluation.statistical_tests import mcnemar_test, paired_bootstrap_ci
from research.verification.nli_verifier import LocalNLIVerifier
from research.verification.pipeline import verify_answer
from research.verification.schemas import DecisionType


def test_compute_evaluation_metrics_exact_values():
    records = [
        EvaluatedQueryRecord(
            query_id="q1",
            config_name="E3",
            gold_answerable=True,
            predicted_decision=DecisionType.ANSWER,
            answer_is_correct=True,
            verification_latency_ms=100.0,
            claims=[
                EvaluatedClaimRecord(
                    claim_id="C1",
                    gold_supported=True,
                    predicted_supported=True,
                    valid_citations_count=1,
                    total_citations_count=1,
                    has_numeric_error=False,
                ),
            ],
        ),
        EvaluatedQueryRecord(
            query_id="q2",
            config_name="E3",
            gold_answerable=True,
            predicted_decision=DecisionType.ABSTAIN,  # False abstention!
            answer_is_correct=False,
            verification_latency_ms=200.0,
            claims=[
                EvaluatedClaimRecord(
                    claim_id="C1",
                    gold_supported=True,
                    predicted_supported=False,
                    valid_citations_count=1,
                    total_citations_count=2,
                    has_numeric_error=True,
                ),
            ],
        ),
        EvaluatedQueryRecord(
            query_id="q3",
            config_name="E3",
            gold_answerable=False,
            predicted_decision=DecisionType.ABSTAIN,
            answer_is_correct=True,
            verification_latency_ms=300.0,
            claims=[
                EvaluatedClaimRecord(
                    claim_id="C1",
                    gold_supported=False,
                    predicted_supported=False,
                    valid_citations_count=0,
                    total_citations_count=0,
                    has_numeric_error=False,
                ),
            ],
        ),
    ]

    m = compute_evaluation_metrics(records)
    assert m["total_queries"] == 3
    assert m["answer_coverage"] == round(1 / 3, 4)
    assert m["selective_risk"] == 0.0  # 0 errors among the 1 answered query
    assert m["false_abstention_rate"] == 0.5  # 1 of 2 answerable abstained
    assert m["abstention_accuracy"] == round(2 / 3, 4)
    assert m["claim_support_precision"] == 1.0
    assert m["claim_support_recall"] == 0.5
    assert m["unsupported_claim_rate"] == 0.0
    assert m["citation_precision"] == round(2 / 3, 4)
    assert m["numeric_grounding_error_rate"] == round(1 / 3, 4)
    assert m["mean_verification_latency_ms"] == 200.0


def test_paired_bootstrap_and_mcnemar_reproducibility():
    a = [1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
    b = [1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]

    r1 = paired_bootstrap_ci(a, b, n_boot=500, seed=7)
    r2 = paired_bootstrap_ci(a, b, n_boot=500, seed=7)
    assert r1 == r2
    assert r1["significant"] is True
    assert r1["diff_b_minus_a"] == 0.875

    mc = mcnemar_test([bool(x) for x in a], [bool(x) for x in b])
    assert mc["a_only_correct_n10"] == 0
    assert mc["b_only_correct_n01"] == 7
    assert mc["significant_p05"] is True


def test_aurc_and_risk_coverage_sweep():
    pts = [
        {"coverage": 0.5, "selective_risk": 0.0},
        {"coverage": 1.0, "selective_risk": 0.5},
    ]
    assert compute_aurc(pts) == 0.125

    c1 = RetrievedChunk(
        text="T300 is 100 ms.",
        metadata=ChunkMetadata(
            chunk_id="c1",
            ts_number="38.331",
            series="38-series",
            release_version="Rel-17",
            clause_id="5.3.3.7",
            clause_title="T300",
            breadcrumb="5.3 > 5.3.3.7",
            token_count=10,
            source_type=SourceType.CORPUS,
        ),
        score=1.0,
    )
    mock_nli = LocalNLIVerifier(
        model_name="mock",
        score_pairs_fn=lambda pairs: [{"entailment": 0.9, "neutral": 0.05, "contradiction": 0.05} for _ in pairs],
    )
    rep_partial = verify_answer(
        answer="T300 is 100 ms [c1]. The UE also logs extra diagnostics.",
        evidence_chunks=[c1],
        nli_verifier=mock_nli,
    )
    res = sweep_risk_coverage(
        reports=[rep_partial],
        gold_answerable=[True],
        gold_correct_if_answered=[True],
        thresholds=(0.4, 0.8),
    )
    assert res["points"][0]["coverage"] == 1.0  # 0.5 >= 0.4 -> answered
    assert res["points"][1]["coverage"] == 0.0  # 0.5 < 0.8 -> abstained
