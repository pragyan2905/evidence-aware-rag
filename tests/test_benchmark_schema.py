import os
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(__file__))
sys.path.insert(0, ROOT)

from research.data.benchmark_schema import (
    BenchmarkCategory,
    BenchmarkItem,
    DatasetSplit,
    EvidenceSufficiency,
    GoldClaim,
    GoldClaimSupport,
    load_benchmark_jsonl,
    save_benchmark_jsonl,
    validate_benchmark_dataset,
)
from research.verification.schemas import DecisionType


def _item(
    qid: str,
    question: str,
    split: DatasetSplit,
    clause: str = "5.3.3.7",
    spec: str = "38.331",
    sufficiency: EvidenceSufficiency = EvidenceSufficiency.SUFFICIENT,
    behavior: DecisionType = DecisionType.ANSWER,
    verified_by: str = "pragyan",
) -> BenchmarkItem:
    return BenchmarkItem(
        question_id=qid,
        question=question,
        expected_answer="Expected answer.",
        source_specs=[spec] if spec else [],
        relevant_releases=["Rel-17"],
        gold_clause_ids=[clause] if clause else [],
        gold_claims=[
            GoldClaim(
                claim_id="C1",
                text="Sample claim.",
                support_label=GoldClaimSupport.SUPPORTED,
                source_clause_id=clause or None,
                release_version="Rel-17",
            )
        ],
        evidence_sufficiency=sufficiency,
        expected_behavior=behavior,
        category=BenchmarkCategory.DIRECT_FACTUAL,
        split=split,
        verified_by=verified_by,
        verified_quote="Verbatim quote.",
    )


def test_rejects_llm_gold_annotator():
    with pytest.raises(ValueError, match="human-verified"):
        _item("q1", "What is T300?", DatasetSplit.DEV, verified_by="gemini")


def test_detects_cross_split_clause_leakage_and_near_duplicates():
    i1 = _item("q1", "What happens upon expiry of timer T300 in RRC setup?", DatasetSplit.CALIBRATION, clause="5.3.3.7")
    i2 = _item("q2", "Explain RRCReconfiguration actions in Rel-17.", DatasetSplit.TEST, clause="5.3.3.7")
    res_leak = validate_benchmark_dataset([i1, i2])
    assert res_leak["valid"] is False
    assert any("leakage" in err.lower() for err in res_leak["errors"])

    i3 = _item("q3", "What happens upon expiry of timer T300 in RRC setup?", DatasetSplit.TEST, clause="5.3.5")
    res_dup = validate_benchmark_dataset([i1, i3])
    assert res_dup["valid"] is False
    assert any("near-duplicate" in err.lower() for err in res_dup["errors"])


def test_valid_dataset_roundtrip_jsonl(tmp_path):
    items = [
        _item("q1", "What happens upon T300 expiry in RRC setup?", DatasetSplit.DEV, clause="5.3.3.7"),
        _item("q2", "What is the purpose of RRCReconfiguration?", DatasetSplit.CALIBRATION, clause="5.3.5"),
        _item(
            "q3",
            "What is the role of AMF in 5G Core?",
            DatasetSplit.TEST,
            clause="",
            spec="",
            sufficiency=EvidenceSufficiency.INSUFFICIENT,
            behavior=DecisionType.ABSTAIN,
        ),
    ]
    report = validate_benchmark_dataset(items)
    assert report["valid"] is True
    assert report["split_counts"] == {"dev": 1, "calibration": 1, "test": 1}

    out_path = tmp_path / "bench.jsonl"
    save_benchmark_jsonl(items, str(out_path))
    reloaded = load_benchmark_jsonl(str(out_path))
    assert [r.question_id for r in reloaded] == ["q1", "q2", "q3"]
