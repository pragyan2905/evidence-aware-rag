import json
import os
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(__file__))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "existing_application"))

from core.schemas import ChunkMetadata, RetrievedChunk, SourceType
from research.data.benchmark_schema import (
    BenchmarkCategory,
    BenchmarkItem,
    DatasetSplit,
    EvidenceSufficiency,
    GoldClaim,
    GoldClaimSupport,
)
from research.evaluation.calibration import (
    ClaimConfidenceCalibrator,
    compute_calibration_metrics,
    compute_ece,
    extract_claim_features,
)
from research.evaluation.plots import generate_all_plots
from research.evaluation.run_experiments import run_e0_to_e3
from research.experiments.baseline_cache import (
    CachedGenerationRecord,
    load_cached_generations_jsonl,
    save_cached_generations_jsonl,
)
from research.verification.nli_verifier import LocalNLIVerifier
from research.verification.schemas import (
    DecisionType,
    DeterministicCheckResult,
    EvidenceMapping,
    MappingStatus,
    NLILabel,
    NLIVerificationResult,
)


def _chunk(cid: str, text: str, release: str = "Rel-17") -> RetrievedChunk:
    return RetrievedChunk(
        text=text,
        metadata=ChunkMetadata(
            chunk_id=cid,
            ts_number="38.331",
            series="38-series",
            release_version=release,
            clause_id="5.3.3.7",
            clause_title="T300",
            breadcrumb="5.3 > 5.3.3.7",
            token_count=15,
            source_type=SourceType.CORPUS,
        ),
        score=1.0,
    )


def test_calibration_metrics_and_calibrator_isolation():
    assert compute_ece([1, 0, 1, 0], [0.9, 0.1, 0.9, 0.1]) == 0.1
    single = compute_calibration_metrics([1, 1], [0.8, 0.9])
    assert single["auroc"] is None
    assert single["brier_score"] == 0.025

    cal = ClaimConfidenceCalibrator()
    with pytest.raises(RuntimeError):
        cal.predict_proba([[0.9, 0.05, 1.0, 1.0, 1.0, 1.0]])

    with pytest.raises(ValueError, match="both"):
        cal.fit([[0.9, 0.05, 1.0, 1.0, 1.0, 1.0]], [1])

    X_cal = [
        [0.95, 0.02, 1.0, 1.0, 1.0, 1.0],
        [0.88, 0.04, 1.0, 1.0, 1.0, 1.0],
        [0.10, 0.85, 1.0, 0.0, 0.0, 1.0],
        [0.20, 0.70, 0.0, 1.0, 1.0, 1.0],
    ]
    y_cal = [1, 1, 0, 0]
    cal.fit(X_cal, y_cal)

    probs = cal.predict_proba([
        [0.92, 0.03, 1.0, 1.0, 1.0, 1.0],
        [0.05, 0.90, 0.0, 0.0, 0.0, 0.0],
    ])
    assert probs[0] > 0.6
    assert probs[1] < 0.4
    assert probs[0] > probs[1]

    feats = extract_claim_features(
        EvidenceMapping(claim_id="C1", claim_text="x", mapping_status=MappingStatus.MAPPED),
        NLIVerificationResult(claim_id="C1", label=NLILabel.ENTAILMENT, scores={"entailment": 0.9, "contradiction": 0.05}),
        DeterministicCheckResult(claim_id="C1"),
    )
    assert feats == [0.9, 0.05, 1.0, 1.0, 1.0, 1.0]


def test_cached_generation_roundtrip_and_experiment_runner(tmp_path):
    c1 = _chunk("c1", "Timer T300 is 100 ms and T319 is 200 ms.")
    cached = [
        CachedGenerationRecord(
            question_id="q1",
            question="What is T300?",
            split="test",
            category="numeric_parameter",
            selected_evidence=[c1],
            generated_answer="Timer T300 is 100 ms [c1].",
            citations=["c1"],
        ),
        CachedGenerationRecord(
            question_id="q2",
            question="What is T300 wrong?",
            split="test",
            category="adversarial_misleading",
            selected_evidence=[c1],
            generated_answer="Timer T300 is 200 ms [c1].",
            citations=["c1"],
        ),
    ]
    cache_path = tmp_path / "cache.jsonl"
    save_cached_generations_jsonl(cached, str(cache_path))
    reloaded = load_cached_generations_jsonl(str(cache_path))
    assert len(reloaded) == 2

    gold = [
        BenchmarkItem(
            question_id="q1",
            question="What is T300?",
            expected_answer="100 ms",
            source_specs=["38.331"],
            relevant_releases=["Rel-17"],
            gold_clause_ids=["5.3.3.7"],
            gold_claims=[GoldClaim(claim_id="C1", text="Timer T300 is 100 ms.", support_label=GoldClaimSupport.SUPPORTED)],
            evidence_sufficiency=EvidenceSufficiency.SUFFICIENT,
            expected_behavior=DecisionType.ANSWER,
            category=BenchmarkCategory.NUMERIC_PARAMETER,
            split=DatasetSplit.TEST,
            verified_by="pragyan",
        ),
        BenchmarkItem(
            question_id="q2",
            question="What is T300 wrong?",
            expected_answer="Abstain on swap",
            source_specs=["38.331"],
            relevant_releases=["Rel-17"],
            gold_clause_ids=["5.3.3.8"],
            gold_claims=[GoldClaim(claim_id="C1", text="Timer T300 is 200 ms.", support_label=GoldClaimSupport.CONTRADICTED)],
            evidence_sufficiency=EvidenceSufficiency.CONTRADICTORY,
            expected_behavior=DecisionType.ABSTAIN,
            category=BenchmarkCategory.ADVERSARIAL_MISLEADING,
            split=DatasetSplit.TEST,
            verified_by="pragyan",
        ),
    ]

    mock_nli = LocalNLIVerifier(
        model_name="mock-nli",
        score_pairs_fn=lambda pairs: [
            {"entailment": 0.92, "neutral": 0.05, "contradiction": 0.03}
            if "100 ms" in hyp
            else {"entailment": 0.04, "neutral": 0.06, "contradiction": 0.90}
            for _p, hyp in pairs
        ],
    )

    res = run_e0_to_e3(reloaded, gold, split_filter="test", nli_verifier=mock_nli)
    assert res["num_queries"] == 2
    assert res["configs"]["E0_baseline"]["metrics"]["selective_risk"] == 0.5
    assert res["configs"]["E3_combined"]["metrics"]["selective_risk"] == 0.0
    assert res["configs"]["E3_combined"]["metrics"]["abstention_accuracy"] == 1.0
    assert "E3_vs_E0_accuracy" in res["statistical_tests"]

    eval_json = tmp_path / "exp.json"
    eval_json.write_text(json.dumps(res), encoding="utf-8")
    figs = generate_all_plots(str(eval_json), str(tmp_path / "figs"), prefix="unit")
    assert len(figs) == 3
    for p in figs:
        assert os.path.exists(p) and os.path.getsize(p) > 1000
