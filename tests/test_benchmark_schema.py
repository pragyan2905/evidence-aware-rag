import os
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(__file__))
sys.path.insert(0, ROOT)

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
    StressTestItem,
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
    annotation_status: AnnotationStatus = AnnotationStatus.VERIFIED,
    source_group: str | None = None,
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
                support_label=GoldClaimSupport.ENTAILED,
                source_clause_id=clause or None,
                release_version="Rel-17",
                attributes=ClaimAttributes(entity="UE", parameter="T300", value=100, unit="ms", modality="shall"),
            )
        ],
        evidence_sufficiency=sufficiency,
        expected_behavior=behavior,
        category=BenchmarkCategory.NUMERIC_PARAMETER,
        split=split,
        source_group=source_group,
        annotation_status=annotation_status,
        verified_by=verified_by,
        verified_quote="Verbatim quote.",
    )


def test_rejects_llm_gold_annotator_and_unverified_verified_status():
    with pytest.raises(ValueError, match="human-verified"):
        _item("q1", "What is T300?", DatasetSplit.DEV, verified_by="gemini")

    with pytest.raises(ValueError, match="placeholder"):
        _item(
            "q2",
            "What is T300?",
            DatasetSplit.DEV,
            verified_by="pending_human_verification",
            annotation_status=AnnotationStatus.VERIFIED,
        )


def test_detects_cross_split_clause_and_source_group_leakage():
    i1 = _item("q1", "What happens upon expiry of timer T300 in RRC setup?", DatasetSplit.CALIBRATION, clause="5.3.3.7")
    i2 = _item("q2", "Explain RRCReconfiguration actions in Rel-17.", DatasetSplit.TEST, clause="5.3.3.7")
    res_leak = validate_benchmark_dataset([i1, i2])
    assert res_leak["valid"] is False
    assert any("leakage" in err.lower() for err in res_leak["errors"])

    g1 = _item("q3", "First question from group X.", DatasetSplit.DEV, clause="5.1", source_group="grp_X")
    g2 = _item("q4", "Second question from group X.", DatasetSplit.TEST, clause="5.2", source_group="grp_X")
    res_grp = validate_benchmark_dataset([g1, g2])
    assert res_grp["valid"] is False
    assert any("source_group leakage" in err for err in res_grp["errors"])


def test_valid_dataset_roundtrip_and_stress_test_schema(tmp_path):
    items = [
        _item("q1", "What happens upon T300 expiry in RRC setup?", DatasetSplit.DEV, clause="5.3.3.7"),
        _item("q2", "What is the purpose of RRCReconfiguration?", DatasetSplit.CALIBRATION, clause="5.3.5"),
        _item(
            "q3",
            "What is the default offset when n-TimingAdvanceOffset is absent?",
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

    stress = StressTestItem(
        stress_id="S001",
        original_question_id="q1",
        original_claim_id="C1",
        mutation_type=MutationType.UNIT_MISMATCH,
        claim_text="UE shall configure T300 to 100 dB.",
        evidence=[
            EvidencePassage(
                evidence_id="EV1",
                ts_number="38.331",
                release_version="Rel-17",
                clause_id="5.3.3.7",
                text="Timer T300 is 100 ms.",
            )
        ],
        expected_verification=GoldClaimSupport.CONTRADICTED,
    )
    assert stress.stress_test is True
    assert stress.annotation_status == AnnotationStatus.DRAFT_UNVERIFIED


def test_pilot10_validates_cleanly_and_is_verified():
    pilot_path = os.path.join(ROOT, "research", "data", "questions", "natural_questions_pilot10.jsonl")
    dev_pilot_path = os.path.join(ROOT, "research", "data", "questions", "dev_pilot.jsonl")

    pilot_items = load_benchmark_jsonl(pilot_path)
    dev_items = load_benchmark_jsonl(dev_pilot_path)

    assert len(pilot_items) == 10
    assert all(item.annotation_status == AnnotationStatus.VERIFIED for item in pilot_items)
    assert all(item.verified_by == "pragyan" for item in pilot_items)
    assert all(item.split == DatasetSplit.DEV for item in pilot_items)

    by_id = {item.question_id: item for item in pilot_items}
    assert by_id["Q-004"].category == BenchmarkCategory.NUMERIC_PARAMETER
    assert "entity_relationship" in by_id["Q-004"].secondary_tags
    assert len(by_id["Q-002"].evidence) == 2
    assert len(by_id["Q-008"].evidence) == 3
    assert by_id["Q-010"].category == BenchmarkCategory.CONDITIONAL_REQUIREMENT
    assert "release_version_sensitive" in by_id["Q-010"].secondary_tags
    assert by_id["Q-010"].evidence_sufficiency == EvidenceSufficiency.AMBIGUOUS
    assert by_id["Q-010"].expected_behavior == DecisionType.ANSWER
    assert len(by_id["Q-010"].gold_claims) == 3
    assert by_id["Q-010"].version_difference is True

    # Validate pilot10 + dev_pilot together to guarantee zero cross-split leakage
    combined_report = validate_benchmark_dataset(pilot_items + dev_items)
    assert combined_report["valid"] is True, combined_report["errors"]


def test_batch20_validates_jointly_without_leakage():
    pilot_path = os.path.join(ROOT, "research", "data", "questions", "natural_questions_pilot10.jsonl")
    dev_pilot_path = os.path.join(ROOT, "research", "data", "questions", "dev_pilot.jsonl")
    batch20_path = os.path.join(ROOT, "research", "data", "questions", "natural_questions_batch20.jsonl")

    pilot_items = load_benchmark_jsonl(pilot_path)
    dev_items = load_benchmark_jsonl(dev_pilot_path)
    batch20_items = load_benchmark_jsonl(batch20_path)

    assert len(batch20_items) == 20
    cal20 = [it for it in batch20_items if it.split == DatasetSplit.CALIBRATION]
    test20 = [it for it in batch20_items if it.split == DatasetSplit.TEST]
    assert len(cal20) == 10 and len(test20) == 10
    assert all(it.annotation_status == AnnotationStatus.VERIFIED and it.verified_by == "pragyan" for it in cal20)
    assert all(it.annotation_status == AnnotationStatus.DRAFT_UNVERIFIED and it.verified_by == "pending_human_verification" for it in test20)
    assert all(len(item.evidence) >= 1 and all(e.chunk_id for e in item.evidence) for item in batch20_items)

    # All 8 specifications must be represented in batch20
    specs = {spec for item in batch20_items for spec in item.source_specs}
    assert specs == {"38.211", "38.212", "38.213", "38.214", "38.321", "38.322", "38.323", "38.331"}

    # Ensure zero (ts_number, clause_id) overlap against all dev clauses
    dev_clauses = {
        (ev.ts_number, ev.clause_id)
        for item in pilot_items
        for ev in item.evidence
    } | {
        (spec, cid)
        for item in dev_items
        for spec in item.source_specs
        for cid in item.gold_clause_ids
    }
    batch_clauses = {
        (ev.ts_number, ev.clause_id)
        for item in batch20_items
        for ev in item.evidence
    }
    assert dev_clauses.isdisjoint(batch_clauses), f"Dev leakage: {dev_clauses & batch_clauses}"

    # Joint validation across all 42 questions guarantees split isolation and uniqueness
    combined_report = validate_benchmark_dataset(dev_items + pilot_items + batch20_items)
    assert combined_report["valid"] is True, combined_report["errors"]
    assert combined_report["total_items"] == 42
    assert combined_report["split_counts"] == {"dev": 22, "calibration": 10, "test": 10}


def test_batch30_and_full_benchmark_60_isolated():
    pilot_path = os.path.join(ROOT, "research", "data", "questions", "natural_questions_pilot10.jsonl")
    dev_pilot_path = os.path.join(ROOT, "research", "data", "questions", "dev_pilot.jsonl")
    batch20_path = os.path.join(ROOT, "research", "data", "questions", "natural_questions_batch20.jsonl")
    batch30_path = os.path.join(ROOT, "research", "data", "questions", "natural_questions_batch30.jsonl")

    pilot_items = load_benchmark_jsonl(pilot_path)
    dev_items = load_benchmark_jsonl(dev_pilot_path)
    batch20_items = load_benchmark_jsonl(batch20_path)
    batch30_items = load_benchmark_jsonl(batch30_path)

    assert len(batch30_items) == 30
    cal30 = [it for it in batch30_items if it.split == DatasetSplit.CALIBRATION]
    test30 = [it for it in batch30_items if it.split == DatasetSplit.TEST]
    assert len(cal30) == 10 and len(test30) == 20
    assert all(it.annotation_status == AnnotationStatus.VERIFIED and it.verified_by == "pragyan" for it in cal30)
    assert all(it.annotation_status == AnnotationStatus.DRAFT_UNVERIFIED and it.verified_by == "pending_human_verification" for it in test30)
    assert all(len(item.evidence) >= 1 and all(e.chunk_id for e in item.evidence) for item in batch30_items)

    # New structured benchmark = 60 items (10 dev, 20 calibration, 30 test)
    structured_benchmark = pilot_items + batch20_items + batch30_items
    assert len(structured_benchmark) == 60
    assert len(dev_items) == 12  # Legacy pilot placeholders kept distinct

    # Verify full (ts_number, clause_id) isolation across splits including multi-clause evidence
    clauses_by_split = {DatasetSplit.DEV: set(), DatasetSplit.CALIBRATION: set(), DatasetSplit.TEST: set()}
    for item in dev_items:
        for spec in item.source_specs:
            for cid in item.gold_clause_ids:
                clauses_by_split[item.split].add((spec, cid))
    for item in structured_benchmark:
        for ev in item.evidence:
            clauses_by_split[item.split].add((ev.ts_number, ev.clause_id))
        if len(item.source_specs) == 1:
            for cid in item.gold_clause_ids:
                clauses_by_split[item.split].add((item.source_specs[0], cid))

    assert clauses_by_split[DatasetSplit.DEV].isdisjoint(clauses_by_split[DatasetSplit.CALIBRATION])
    assert clauses_by_split[DatasetSplit.DEV].isdisjoint(clauses_by_split[DatasetSplit.TEST])
    assert clauses_by_split[DatasetSplit.CALIBRATION].isdisjoint(clauses_by_split[DatasetSplit.TEST])

    rep_structured = validate_benchmark_dataset(structured_benchmark)
    assert rep_structured["valid"] is True, rep_structured["errors"]
    assert rep_structured["total_items"] == 60
    assert rep_structured["split_counts"] == {"dev": 10, "calibration": 20, "test": 30}

    rep_combined = validate_benchmark_dataset(dev_items + structured_benchmark)
    assert rep_combined["valid"] is True, rep_combined["errors"]
    assert rep_combined["total_items"] == 72
    assert rep_combined["split_counts"] == {"dev": 22, "calibration": 20, "test": 30}
