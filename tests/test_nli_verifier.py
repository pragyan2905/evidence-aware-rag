import os
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(__file__))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "existing_application"))

from core.schemas import ChunkMetadata, RetrievedChunk, SourceType
from research.verification.nli_verifier import (
    LocalNLIVerifier,
    aggregate_claim_nli,
    resolve_label_map,
)
from research.verification.schemas import (
    EvidenceMapping,
    MappingStatus,
    NLILabel,
    NLIVerificationResult,
)


def _chunk(chunk_id: str, text: str) -> RetrievedChunk:
    meta = ChunkMetadata(
        chunk_id=chunk_id,
        ts_number="38.331",
        series="38-series",
        release_version="Rel-17",
        clause_id="5.3.3.7",
        clause_title="T300 expiry",
        breadcrumb="5.3 > 5.3.3.7",
        token_count=20,
        source_type=SourceType.CORPUS,
    )
    return RetrievedChunk(text=text, metadata=meta, score=1.0)


def test_resolve_label_map_handles_arbitrary_class_order():
    # DeBERTa MNLI/FEVER/ANLI uses 0=entailment, 1=neutral, 2=contradiction,
    # while RoBERTa MNLI uses 0=contradiction, 1=neutral, 2=entailment.
    roberta_map = resolve_label_map({0: "CONTRADICTION", 1: "NEUTRAL", 2: "ENTAILMENT"})
    assert roberta_map[0] == NLILabel.CONTRADICTION
    assert roberta_map[1] == NLILabel.NEUTRAL
    assert roberta_map[2] == NLILabel.ENTAILMENT

    with pytest.raises(ValueError, match="Unrecognized"):
        resolve_label_map({0: "POSITIVE", 1: "NEGATIVE"})

    with pytest.raises(ValueError, match="Expected NLI labels"):
        resolve_label_map({0: "ENTAILMENT", 1: "NEUTRAL"})


def test_verify_pair_preserves_premise_hypothesis_order():
    seen_pairs = []

    def fake_scorer(pairs):
        seen_pairs.extend(pairs)
        return [{"entailment": 0.91, "neutral": 0.07, "contradiction": 0.02}]

    verifier = LocalNLIVerifier(model_name="mock-nli", score_pairs_fn=fake_scorer)
    res = verifier.verify_pair(
        claim_id="C1",
        premise="Upon expiry of T300, the UE stops the timer.",
        hypothesis="The UE stops T300 when it expires.",
        evidence_chunk_id="c1",
    )

    assert seen_pairs == [("Upon expiry of T300, the UE stops the timer.", "The UE stops T300 when it expires.")]
    assert res.label == NLILabel.ENTAILMENT
    assert res.evidence_chunk_id == "c1"
    assert res.scores["entailment"] == 0.91
    assert res.latency_ms >= 0.0


def test_contradiction_takes_precedence_in_aggregation():
    r1 = NLIVerificationResult(
        claim_id="C1",
        evidence_chunk_id="c1",
        label=NLILabel.ENTAILMENT,
        scores={"entailment": 0.95, "neutral": 0.03, "contradiction": 0.02},
        model_name="mock",
        latency_ms=10.0,
    )
    r2 = NLIVerificationResult(
        claim_id="C1",
        evidence_chunk_id="c2",
        label=NLILabel.CONTRADICTION,
        scores={"entailment": 0.02, "neutral": 0.08, "contradiction": 0.90},
        model_name="mock",
        latency_ms=12.0,
    )

    agg = aggregate_claim_nli([r1, r2])
    assert agg.label == NLILabel.CONTRADICTION
    assert agg.evidence_chunk_id == "c2"
    assert agg.latency_ms == 22.0


def test_unassigned_claim_skips_nli_model_and_returns_neutral():
    called = {"count": 0}

    def fake_scorer(pairs):
        called["count"] += len(pairs)
        return [{"entailment": 0.85, "neutral": 0.10, "contradiction": 0.05} for _ in pairs]

    mappings = [
        EvidenceMapping(
            claim_id="C1",
            claim_text="T300 is 100 ms.",
            citation_ids=["c1"],
            evidence_chunk_ids=["c1"],
            mapping_status=MappingStatus.MAPPED,
        ),
        EvidenceMapping(
            claim_id="C2",
            claim_text="T319 is 200 ms.",
            citation_ids=[],
            evidence_chunk_ids=[],
            mapping_status=MappingStatus.UNASSIGNED,
        ),
    ]
    chunks = [_chunk("c1", "Timer T300 is 100 ms.")]

    verifier = LocalNLIVerifier(model_name="mock-nli", score_pairs_fn=fake_scorer)
    pair_res, agg_res = verifier.verify_claim_mappings(mappings, chunks)

    assert called["count"] == 1  # C2 was NOT sent to NLI
    assert len(pair_res) == 2
    assert agg_res[0].label == NLILabel.ENTAILMENT
    assert agg_res[1].label == NLILabel.NEUTRAL
    assert agg_res[1].model_name == "skipped_no_mapped_evidence"
