"""
Unit tests for supplementary evaluation-only joint gold-claim coverage
(`research/evaluation/joint_coverage.py`) and validation of the verified
calibration mapping (`calibration_joint_gold_coverage.json`).

Uses only synthetic records and verified `calibration` artifacts; never
accesses the `test` split or modifies the frozen verifier.
"""

import pytest

from research.data.benchmark_schema import AnnotationStatus, DatasetSplit, load_benchmark_jsonl
from research.evaluation.claim_audit import (
    factual_correctness_to_optional_bool,
    is_claim_supported_label,
    load_claim_annotations_jsonl,
)
from research.evaluation.joint_coverage import (
    GoldClaimCoverageEntry,
    JointCoverageMappingFile,
    compute_joint_gold_claim_coverage,
    load_joint_coverage_mapping,
)
from research.evaluation.metrics import EvaluatedClaimRecord, EvaluatedQueryRecord
from research.verification.schemas import DecisionType


def _claim(cid: str, gold_sup=True, pred_sup=True, fact_ok=True, cit_sup=True) -> EvaluatedClaimRecord:
    return EvaluatedClaimRecord(
        claim_id=cid,
        gold_supported=gold_sup,
        predicted_supported=pred_sup,
        gold_factually_correct=fact_ok,
        gold_citation_supported=cit_sup,
    )


def _query(qid: str, decision: DecisionType, claims, cfg="E4") -> EvaluatedQueryRecord:
    return EvaluatedQueryRecord(
        query_id=qid,
        config_name=cfg,
        gold_answerable=True,
        predicted_decision=decision,
        answer_is_correct=True,
        claims=claims,
    )


def test_complete_joint_coverage_and_citation_independence():
    # Q-015: all three fragments {C3, C4, C5} retained & supported
    # Q-016: {C4, C5} retained & supported even with C4 citation_supported=False
    mapping = {
        "Q-015": [
            GoldClaimCoverageEntry(gold_claim_id="Q-015_C1", sufficient_claim_sets=[["C2"]]),
            GoldClaimCoverageEntry(gold_claim_id="Q-015_C2", sufficient_claim_sets=[["C3", "C4", "C5"]]),
        ],
        "Q-016": [
            GoldClaimCoverageEntry(gold_claim_id="Q-016_C1", sufficient_claim_sets=[["C1"]]),
            GoldClaimCoverageEntry(gold_claim_id="Q-016_C2", sufficient_claim_sets=[["C4", "C5"]]),
        ],
    }
    recs = [
        _query("Q-015", DecisionType.ANSWER, [_claim("C2"), _claim("C3"), _claim("C4"), _claim("C5")], cfg="E0"),
        _query(
            "Q-016",
            DecisionType.ANSWER,
            [_claim("C1"), _claim("C4", cit_sup=False), _claim("C5", cit_sup=True)],
            cfg="E0",
        ),
    ]
    res = compute_joint_gold_claim_coverage(recs, mapping)
    assert res["total_gold_claims"] == 4
    assert res["covered_gold_claims"] == 4
    assert res["micro_joint_coverage"] == 1.0
    assert res["macro_joint_coverage"] == 1.0
    assert res["per_question"]["Q-016"]["gold_claims"]["Q-016_C2"]["covered"] is True


def test_missing_constituent_and_duplicate_claims_cannot_substitute():
    mapping = {
        "Q-015": [
            GoldClaimCoverageEntry(gold_claim_id="Q-015_C2", sufficient_claim_sets=[["C3", "C4", "C5"]]),
        ],
        "Q-013": [
            GoldClaimCoverageEntry(gold_claim_id="Q-013_C1", sufficient_claim_sets=[["C1", "C2"]]),
        ],
    }
    recs = [
        # Missing C5 -> joint coverage must be 0
        _query("Q-015", DecisionType.PARTIAL_ANSWER, [_claim("C3"), _claim("C4")]),
        # Duplicate C1 rows cannot substitute for missing C2
        _query("Q-013", DecisionType.ANSWER, [_claim("C1"), _claim("C1")]),
    ]
    res = compute_joint_gold_claim_coverage(recs, mapping)
    assert res["covered_gold_claims"] == 0
    assert res["micro_joint_coverage"] == 0.0
    assert res["macro_joint_coverage"] == 0.0

    # Duplicate valid claim_id rows and duplicate gold_claim_id entries never inflate > 1.0
    dup_map = {
        "Q-013": [
            GoldClaimCoverageEntry(gold_claim_id="Q-013_C1", sufficient_claim_sets=[["C1", "C1", "C2"]]),
            GoldClaimCoverageEntry(gold_claim_id="Q-013_C1", sufficient_claim_sets=[["C1", "C2"]]),
        ]
    }
    dup_rec = [_query("Q-013", DecisionType.ANSWER, [_claim("C1"), _claim("C1"), _claim("C2")])]
    res_dup = compute_joint_gold_claim_coverage(dup_rec, dup_map)
    assert res_dup["total_gold_claims"] == 1
    assert res_dup["covered_gold_claims"] == 1
    assert res_dup["micro_joint_coverage"] == 1.0


def test_unsupported_constituent_and_conflicting_duplicate_block_credit():
    mapping = {
        "Q-013": [GoldClaimCoverageEntry(gold_claim_id="Q-013_C1", sufficient_claim_sets=[["C1", "C2"]])],
        "Q-017": [GoldClaimCoverageEntry(gold_claim_id="Q-017_C2", sufficient_claim_sets=[["C2", "C3"]])],
        "Q-033": [GoldClaimCoverageEntry(gold_claim_id="Q-033_C1", sufficient_claim_sets=[["C1", "C2"]])],
        "Q-038": [GoldClaimCoverageEntry(gold_claim_id="Q-038_C1", sufficient_claim_sets=[["C1", "C2"]])],
    }
    recs = [
        # predicted_supported=False (dropped by verifier)
        _query("Q-013", DecisionType.PARTIAL_ANSWER, [_claim("C1"), _claim("C2", pred_sup=False)]),
        # gold_supported=False
        _query("Q-017", DecisionType.ANSWER, [_claim("C2"), _claim("C3", gold_sup=False)]),
        # factually_correct=False
        _query("Q-033", DecisionType.ANSWER, [_claim("C1"), _claim("C2", fact_ok=False)]),
        # Conflicting duplicate claim_id occurrence (one ok, one unsupported)
        _query("Q-038", DecisionType.ANSWER, [_claim("C1"), _claim("C2"), _claim("C2", pred_sup=False)]),
    ]
    res = compute_joint_gold_claim_coverage(recs, mapping)
    assert res["covered_gold_claims"] == 0
    assert res["micro_joint_coverage"] == 0.0


def test_abstention_zeroes_joint_coverage_even_with_supported_claims():
    mapping = {
        "Q-013": [GoldClaimCoverageEntry(gold_claim_id="Q-013_C1", sufficient_claim_sets=[["C1", "C2"]])],
    }
    recs = [_query("Q-013", DecisionType.ABSTAIN, [_claim("C1"), _claim("C2")], cfg="E5")]
    res = compute_joint_gold_claim_coverage(recs, mapping)
    assert res["covered_gold_claims"] == 0
    assert res["micro_joint_coverage"] == 0.0
    assert res["per_question"]["Q-013"]["decision"] == "abstain"


def test_alternative_sufficient_sets_or_semantics():
    mapping = {
        "Q-ALT": [GoldClaimCoverageEntry(gold_claim_id="Q-ALT_C1", sufficient_claim_sets=[["C1", "C2"], ["C3"]])],
    }
    res_only_c3 = compute_joint_gold_claim_coverage([_query("Q-ALT", DecisionType.ANSWER, [_claim("C3")])], mapping)
    assert res_only_c3["covered_gold_claims"] == 1
    assert res_only_c3["per_question"]["Q-ALT"]["gold_claims"]["Q-ALT_C1"]["matched_constituent_set"] == ["C3"]


def test_calibration_joint_coverage_mapping_valid_and_e0_counts():
    jf = load_joint_coverage_mapping(
        "research/data/gold_labels/calibration_joint_gold_coverage.json",
        require_verified=True,
    )
    assert jf.annotation_status == AnnotationStatus.VERIFIED
    assert jf.annotated_by == "pragyan"
    assert len(jf.questions) == 20

    # Verify against verified calibration benchmark + verified 79 calibration claim audit
    cal_items = {
        it.question_id: it
        for p in (
            "research/data/questions/natural_questions_batch20.jsonl",
            "research/data/questions/natural_questions_batch30.jsonl",
        )
        for it in load_benchmark_jsonl(p)
        if it.split == DatasetSplit.CALIBRATION
    }
    anns = load_claim_annotations_jsonl("research/data/gold_labels/calibration_claim_audit_draft.jsonl")
    assert all(a.annotation_status == AnnotationStatus.VERIFIED and a.annotated_by == "pragyan" for a in anns)
    by_q = {}
    for a in anns:
        by_q.setdefault(a.question_id, []).append(a)

    # Every calibration gold claim must be represented exactly once, and every referenced constituent must exist
    for qid, item in cal_items.items():
        gold_ids = {gc.claim_id for gc in item.gold_claims}
        entries = jf.questions[qid]
        assert {e.gold_claim_id for e in entries} == gold_ids
        valid_cids = {c.claim_id for c in by_q[qid]}
        for e in entries:
            for cand in e.sufficient_claim_sets:
                assert set(cand).issubset(valid_cids)

    # Unfiltered E0 simulation: all 79 claims retained, gold support from verified audit
    e0_recs = [
        _query(
            qid,
            DecisionType.ANSWER,
            [
                _claim(
                    c.claim_id,
                    gold_sup=is_claim_supported_label(c.retrieved_evidence_supported),
                    pred_sup=True,
                    fact_ok=factual_correctness_to_optional_bool(c.factually_correct),
                    cit_sup=c.citation_supported,
                )
                for c in by_q[qid]
            ],
            cfg="E0",
        )
        for qid in sorted(cal_items.keys())
    ]
    e0_jc = compute_joint_gold_claim_coverage(e0_recs, jf.questions)
    assert e0_jc["total_gold_claims"] == 43
    assert e0_jc["covered_gold_claims"] == 37
    assert e0_jc["per_question"]["Q-015"]["covered_gold_claims"] == 2
    assert e0_jc["per_question"]["Q-016"]["covered_gold_claims"] == 2
    assert e0_jc["per_question"]["Q-039"]["gold_claims"]["Q-039_C1"]["covered"] is False

    # Reject placeholder annotators for verified mappings
    with pytest.raises(ValueError):
        JointCoverageMappingFile(
            split="calibration",
            annotation_status=AnnotationStatus.VERIFIED,
            annotated_by="gemini",
            questions={},
        )
