"""
Unit tests for Step 7 combined verification and evidence-aware abstention
(`research/verification/combined_verifier.py` & `research/verification/pipeline.py`).

Uses only `dev` items (`Q-001`–`Q-010`) and synthetic development mutations.
Never accesses `calibration` or `test` splits.
"""

import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / "existing_application") not in sys.path:
    sys.path.insert(0, str(ROOT / "existing_application"))

from core.schemas import ChunkMetadata, RetrievedChunk, SourceType
from research.verification.nli_verifier import LocalNLIVerifier
from research.verification.pipeline import EXPERIMENT_CONFIGS, run_pipeline_config
from research.verification.schemas import DecisionType, FusionVerdictType

DEV_PATH = ROOT / "research" / "data" / "questions" / "natural_questions_pilot10.jsonl"


def _chunk(
    chunk_id: str,
    text: str,
    ts_number: str = "38.331",
    release_version: str = "Rel-17",
    clause_id: str = "5.4.3.3",
) -> RetrievedChunk:
    meta = ChunkMetadata(
        chunk_id=chunk_id,
        ts_number=ts_number,
        series="38-series",
        release_version=release_version,
        clause_id=clause_id,
        clause_title="Test clause",
        breadcrumb=clause_id,
        token_count=40,
        source_type=SourceType.CORPUS,
    )
    return RetrievedChunk(text=text, metadata=meta, score=1.0)


def _mock_nli_fixed(label: str, score: float = 0.92):
    rem = round((1.0 - score) / 2.0, 6)
    base = {"entailment": rem, "neutral": rem, "contradiction": rem}
    base[label] = score
    return LocalNLIVerifier(model_name="mock-nli", score_pairs_fn=lambda pairs: [dict(base) for _ in pairs])


def test_nli_entailment_does_not_override_attribute_or_release_mismatch():
    # NLI strongly says entailment (0.95), but Rel-18 behavior is attributed to Rel-17
    c17 = _chunk("ev-17", "1> if T316 is running: 2> stop timer T316; 2> clear VarRLF-Report;", release_version="Rel-17")
    c18 = _chunk("ev-18", "1> if T316 is running: 2> if UE supports RLF-Report for fast MCG recovery: 3> set elapsedTimeT316;", release_version="Rel-18")
    ans = "In Rel-17 TS 38.331 clause 5.4.3.3, if fast MCG recovery RLF-Report is supported while T316 is running, the UE sets elapsedTimeT316 [ev-17][ev-18]."

    rep = run_pipeline_config(ans, [c17, c18], "E5", nli_verifier=_mock_nli_fixed("entailment", 0.95))
    cv = rep.combined_claim_results[0]
    assert cv.verdict == FusionVerdictType.DIRECT_CONTRADICTION
    assert cv.claim_accepted is False
    assert rep.abstention_decision.decision == DecisionType.ABSTAIN


def test_nli_compensates_deterministic_extraction_uncertainty():
    # Condition parser marks unparenthesized mixed A and B or C as EXTRACTION_UNCERTAIN,
    # while NLI supports the paraphrase cleanly.
    c = _chunk("c1", "The UE transmits SRS when condition A and (condition B or condition C) hold.")
    ans = "If condition A and condition B or condition C holds, the UE transmits SRS [c1]."

    # In E3 (no NLI), deterministic uncertainty alone does not falsely assert support
    rep_e3 = run_pipeline_config(ans, [c], "E3")
    assert rep_e3.combined_claim_results[0].verdict == FusionVerdictType.EXTRACTION_UNCERTAINTY
    assert rep_e3.combined_claim_results[0].claim_accepted is False

    # In E4/E5 (with NLI entailment), NLI compensates uncertainty cleanly
    rep_e5 = run_pipeline_config(ans, [c], "E5", nli_verifier=_mock_nli_fixed("entailment", 0.91))
    cv = rep_e5.combined_claim_results[0]
    assert cv.verdict == FusionVerdictType.VERIFIED_SUPPORT
    assert cv.nli_compensated_uncertainty is True
    assert cv.claim_accepted is True
    assert rep_e5.abstention_decision.decision == DecisionType.ANSWER


def test_nli_contradiction_catches_error_when_deterministic_passes_or_na():
    # Claim with semantic inversion without fixed modal/numeric pattern: deterministic N/A or pass,
    # NLI catches semantic contradiction.
    c = _chunk("c1", "The network schedules downlink data prior to uplink grant reception.")
    ans = "Uplink grant reception always occurs prior to any downlink scheduling [c1]."

    rep = run_pipeline_config(ans, [c], "E5", nli_verifier=_mock_nli_fixed("contradiction", 0.93))
    cv = rep.combined_claim_results[0]
    assert cv.verdict == FusionVerdictType.DIRECT_CONTRADICTION
    assert cv.claim_accepted is False
    assert rep.abstention_decision.decision == DecisionType.ABSTAIN


def test_both_systems_insufficient_evidence_and_non_applicable_checks():
    # Case 1: Both systems fail to establish sufficiency -> MISSING_EVIDENCE
    c_unrel = _chunk("c1", "SIB1 carries scheduling information for other SI messages.")
    ans_unrel = "Timer T350 has a value of 450 ms during satellite handover [c1]."
    rep_miss = run_pipeline_config(ans_unrel, [c_unrel], "E5", nli_verifier=_mock_nli_fixed("neutral", 0.97))
    assert rep_miss.combined_claim_results[0].verdict == FusionVerdictType.MISSING_EVIDENCE
    assert rep_miss.abstention_decision.decision == DecisionType.ABSTAIN

    # Case 2: Non-applicable checks (claim has no numbers/conditions) do NOT penalize valid claim
    c_simple = _chunk("c2", "Upon T300 expiry, the UE stops timer T300.")
    ans_simple = "Upon T300 expiry, the UE stops timer T300 [c2]."
    rep_ok = run_pipeline_config(ans_simple, [c_simple], "E5", nli_verifier=_mock_nli_fixed("entailment", 0.96))
    cv = rep_ok.combined_claim_results[0]
    assert cv.verifier_outputs["numeric"].status == "not_applicable"
    assert cv.verifier_outputs["condition"].applicable is False or cv.verdict == FusionVerdictType.VERIFIED_SUPPORT
    assert cv.verdict == FusionVerdictType.VERIFIED_SUPPORT
    assert rep_ok.abstention_decision.decision == DecisionType.ANSWER


def test_irrelevant_conditional_branch_scoped_out_for_nli():
    # Evidence chunks have BOTH 16 seconds (else branch) AND 6 seconds (RedCap FR2 + useAutonomousGaps).
    # Mock NLI returns CONTRADICTION if fed the 16-second sibling branch text, ENTAILMENT if fed only
    # the Step-4-aligned RedCap 6-second branch!
    with open(DEV_PATH, "r", encoding="utf-8") as f:
        dev = {row["question_id"]: row for row in map(json.loads, f)}
    q2 = dev["Q-002"]
    c2a = _chunk("EV-002A", q2["evidence"][0]["text"], ts_number="38.331", release_version="Rel-17", clause_id="5.5.2.3")
    c2b = _chunk("EV-002B", q2["evidence"][1]["text"], ts_number="38.331", release_version="Rel-17", clause_id="5.5.2.3")

    def branch_sensitive_nli(pairs):
        out = []
        for prem, _hyp in pairs:
            if "16 seconds" in prem:
                out.append({"entailment": 0.02, "neutral": 0.03, "contradiction": 0.95})
            else:
                out.append({"entailment": 0.94, "neutral": 0.04, "contradiction": 0.02})
        return out

    nli = LocalNLIVerifier(model_name="mock-branch", score_pairs_fn=branch_sensitive_nli)
    claim_str = (
        "A RedCap UE with 1 Rx branch shall start timer T321 with the timer value set to 6 seconds for the measId "
        "when reportType is reportCGI while the measObject concerns NR FR2 while useAutonomousGaps is included [EV-002A][EV-002B]."
    )

    # E2 raw NLI feeds whole chunk -> contradicts on the 16-second sibling branch
    rep_e2 = run_pipeline_config(claim_str, [c2a, c2b], "E2", nli_verifier=nli)
    assert rep_e2.abstention_decision.decision == DecisionType.ABSTAIN

    # E4_unscoped ablation disables scope-aware NLI filtering while keeping Steps 1-5 active
    rep_e4u = run_pipeline_config(
        claim_str, [c2a, c2b], "E4", nli_verifier=nli, question_context=q2["question"], enable_nli_scoping=False
    )
    assert rep_e4u.config_name == "E4_unscoped"
    assert rep_e4u.combined_claim_results[0].claim_accepted is False

    # E5 scopes NLI to Step-4-aligned branch -> avoids false contradiction and answers
    rep_e5 = run_pipeline_config(
        claim_str,
        [c2a, c2b],
        "E5",
        nli_verifier=nli,
        question_context=q2["question"],
    )
    assert rep_e5.combined_claim_results[0].verdict == FusionVerdictType.VERIFIED_SUPPORT
    assert rep_e5.abstention_decision.decision == DecisionType.ANSWER


def test_multiple_valid_releases_consistent_without_conflict():
    c17 = _chunk("ev-17", "The UE shall:\n1> stop timer T310, if running;", release_version="Rel-17")
    c18 = _chunk("ev-18", "The UE shall:\n1> stop timer T310, if running;", release_version="Rel-18")
    ans = "The UE shall stop timer T310 if running [ev-17][ev-18]."

    rep = run_pipeline_config(ans, [c17, c18], "E5", nli_verifier=_mock_nli_fixed("entailment", 0.95))
    cv = rep.combined_claim_results[0]
    assert cv.verifier_outputs["release"].status == "matched"
    assert cv.verifier_outputs["release"].relation_type == "consistent_across_releases"
    assert cv.verdict == FusionVerdictType.VERIFIED_SUPPORT
    assert rep.abstention_decision.decision == DecisionType.ANSWER


def test_selective_answering_critical_block_vs_partial_answer_vs_dangling():
    c1 = _chunk("c1", "Upon T300 expiry, the UE sets timer T300 to 100 ms.")
    c2 = _chunk("c2", "SIB1 is broadcast periodically.")

    # 1. Multi-claim answer with one incorrect CRITICAL numeric claim -> ABSTAIN
    ans_crit_bad = "Upon T300 expiry, the UE sets timer T300 to 100 ms [c1]. Timer T300 is set to 999 ms [c1]."
    rep_crit = run_pipeline_config(ans_crit_bad, [c1], "E5", nli_verifier=_mock_nli_fixed("entailment", 0.90))
    assert rep_crit.abstention_decision.decision == DecisionType.ABSTAIN

    # 2. Multi-claim answer with one non-critical unsupported missing claim + one valid critical claim -> PARTIAL_ANSWER
    ans_partial = "Upon T300 expiry, the UE sets timer T300 to 100 ms [c1]. The network schedules paging cycles optimally [c2]."
    # Second claim has NLI neutral -> missing_evidence, non-critical
    def mixed_nli(pairs):
        return [
            {"entailment": 0.95, "neutral": 0.03, "contradiction": 0.02}
            if "T300" in hyp
            else {"entailment": 0.05, "neutral": 0.90, "contradiction": 0.05}
            for _p, hyp in pairs
        ]

    rep_partial = run_pipeline_config(
        ans_partial,
        [c1, c2],
        "E5",
        nli_verifier=LocalNLIVerifier(model_name="mock-mix", score_pairs_fn=mixed_nli),
    )
    assert rep_partial.abstention_decision.decision == DecisionType.PARTIAL_ANSWER
    assert len(rep_partial.abstention_decision.supported_claim_ids) == 1
    assert len(rep_partial.abstention_decision.removed_claim_ids) == 1
    assert "T300" in rep_partial.abstention_decision.final_answer

    # 3. Dangling discourse opener after removed predecessor -> ABSTAIN rather than misleading fragment
    ans_dangling = "Timer T399 equals 500 ms [c1]. Otherwise, the UE stops timer T300 [c1]."
    rep_dang = run_pipeline_config(
        ans_dangling,
        [c1],
        "E5",
        nli_verifier=LocalNLIVerifier(model_name="mock-dang", score_pairs_fn=mixed_nli),
    )
    assert rep_dang.abstention_decision.decision == DecisionType.ABSTAIN


def test_nli_inference_failure_and_e0_to_e5_separation():
    c = _chunk("c1", "Upon T300 expiry, the UE stops timer T300.")
    ans = "Upon T300 expiry, the UE stops timer T300 [c1]."

    def broken_nli(_pairs):
        raise RuntimeError("MPS out of memory")

    nli_err = LocalNLIVerifier(model_name="broken-nli", score_pairs_fn=broken_nli)
    rep_err = run_pipeline_config(ans, [c], "E5", nli_verifier=nli_err)
    cv_err = rep_err.combined_claim_results[0]
    assert cv_err.verdict == FusionVerdictType.MODEL_INFERENCE_FAILURE
    assert cv_err.verifier_outputs["nli"].status == "inference_error"
    assert rep_err.abstention_decision.decision == DecisionType.ABSTAIN

    # Verify E0-E5 registry has all 6 independent configs, and E4 disables abstention
    assert set(EXPERIMENT_CONFIGS.keys()) == {"E0", "E1", "E2", "E3", "E4", "E5"}
    rep_e4 = run_pipeline_config(ans, [c], "E4", nli_verifier=nli_err)
    assert rep_e4.combined_claim_results[0].verdict == FusionVerdictType.MODEL_INFERENCE_FAILURE
    assert rep_e4.abstention_decision.decision == DecisionType.ANSWER  # E4 keeps abstention off
    assert rep_e4.abstention_decision.removed_claim_ids == ["C1"]
