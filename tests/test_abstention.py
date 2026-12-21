import os
import sys

ROOT = os.path.dirname(os.path.dirname(__file__))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "existing_application"))

from core.schemas import ChunkMetadata, RetrievedChunk, SourceType
from research.verification.nli_verifier import LocalNLIVerifier
from research.verification.pipeline import verify_answer
from research.verification.schemas import DecisionType


def _chunk(chunk_id: str, text: str, release: str = "Rel-17") -> RetrievedChunk:
    meta = ChunkMetadata(
        chunk_id=chunk_id,
        ts_number="38.331",
        series="38-series",
        release_version=release,
        clause_id="5.3.3.7",
        clause_title="T300 expiry",
        breadcrumb="5.3 > 5.3.3.7",
        token_count=20,
        source_type=SourceType.CORPUS,
    )
    return RetrievedChunk(text=text, metadata=meta, score=1.0)


def _mock_nli(label_map):
    def scorer(pairs):
        out = []
        for _premise, hyp in pairs:
            lbl = "entailment"
            for key, val in label_map.items():
                if key in hyp:
                    lbl = val
                    break
            scores = {"entailment": 0.05, "neutral": 0.05, "contradiction": 0.05}
            scores[lbl] = 0.90
            out.append(scores)
        return out

    return LocalNLIVerifier(model_name="mock-nli", score_pairs_fn=scorer)


def test_all_claims_supported_returns_answer():
    c1 = _chunk("c1", "Timer T300 is 100 ms in Rel-17.")
    answer = "Timer T300 is 100 ms in Rel-17 [c1]."
    report = verify_answer(
        answer=answer,
        evidence_chunks=[c1],
        config_name="E3",
        nli_verifier=_mock_nli({"T300": "entailment"}),
    )

    assert report.abstention_decision.decision == DecisionType.ANSWER
    assert report.abstention_decision.supported_claim_ids == ["C1"]
    assert report.abstention_decision.removed_claim_ids == []
    assert "T300 is 100 ms" in report.abstention_decision.final_answer


def test_critical_contradiction_triggers_abstention():
    c1 = _chunk("c1", "Timer T300 is 100 ms and the UE enters RRC_CONNECTED.")
    answer = "The UE enters RRC_CONNECTED [c1]. Timer T300 is 200 ms [c1]."
    report = verify_answer(
        answer=answer,
        evidence_chunks=[c1],
        config_name="E3",
        nli_verifier=_mock_nli({"RRC_CONNECTED": "entailment", "T300": "contradiction"}),
        abstain_on_critical_failure=True,
    )

    assert report.abstention_decision.decision == DecisionType.ABSTAIN
    assert "C2" in report.abstention_decision.removed_claim_ids
    assert report.abstention_decision.final_answer == ""


def test_partial_answer_retains_only_supported_claims():
    c1 = _chunk("c1", "Upon receiving RRCSetup, the UE enters RRC_CONNECTED.")
    # C2 is uncited (unassigned), not contradicted -> safe to drop C2 and keep C1
    answer = "The UE enters RRC_CONNECTED [c1]. It also logs extra diagnostics."
    report = verify_answer(
        answer=answer,
        evidence_chunks=[c1],
        config_name="E3",
        nli_verifier=_mock_nli({"RRC_CONNECTED": "entailment"}),
        min_supported_ratio=0.5,
    )

    assert report.abstention_decision.decision == DecisionType.PARTIAL_ANSWER
    assert report.abstention_decision.supported_claim_ids == ["C1"]
    assert report.abstention_decision.removed_claim_ids == ["C2"]
    assert report.abstention_decision.final_answer == "The UE enters RRC_CONNECTED."


def test_swapped_parameter_caught_even_if_nli_says_entailment():
    c1 = _chunk("c1", "T300 is 100 ms and T319 is 200 ms.", release="Rel-17")
    answer = "The UE stops timers [c1]. T300 is 200 ms [c1]."
    report = verify_answer(
        answer=answer,
        evidence_chunks=[c1],
        config_name="E3",
        nli_verifier=_mock_nli({"stops": "entailment", "T300": "entailment"}),
    )

    assert report.abstention_decision.decision == DecisionType.ABSTAIN
    assert "entity_value_mismatch" in report.abstention_decision.reason


def test_e1_deterministic_only_skips_nli_and_abstention():
    c1 = _chunk("c1", "T300 is 100 ms.", release="Rel-17")
    report = verify_answer(
        answer="T300 is 200 ms [c1].",
        evidence_chunks=[c1],
        config_name="E1",
        use_nli=False,
        use_deterministic=True,
        use_abstention=False,
    )

    assert report.nli_claim_results == []
    assert len(report.deterministic_results) == 1
    assert report.deterministic_results[0].numeric_grounded is False
    assert report.abstention_decision.decision == DecisionType.ANSWER


def test_empty_answer_abstains_cleanly():
    report = verify_answer(
        answer="   ",
        evidence_chunks=[],
        config_name="E3",
        use_nli=False,
    )
    assert report.abstention_decision.decision == DecisionType.ABSTAIN
    assert report.abstention_decision.final_answer == ""
