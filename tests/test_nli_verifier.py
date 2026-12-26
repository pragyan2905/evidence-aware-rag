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
    assert agg_res[1].inference_status == "skipped_no_mapped_evidence"


def test_inference_error_separated_from_contradiction_and_metadata_preserved():
    def failing_scorer(_pairs):
        raise RuntimeError("simulated runtime OOM")

    verifier = LocalNLIVerifier(model_name="mock-nli", score_pairs_fn=failing_scorer)
    res = verifier.verify_pair(
        claim_id="C_err",
        premise="The UE stops T300.",
        hypothesis="The UE stops T300.",
        evidence_chunk_id="c1",
        source_specs=["38.331"],
        releases=["Rel-17"],
    )
    assert res.inference_status == "inference_error"
    assert "RuntimeError" in (res.error_message or "")
    assert res.label == NLILabel.NEUTRAL  # Never misclassified as contradiction
    assert res.evidence_chunk_ids == ["c1"]
    assert res.source_specs == ["38.331"]
    assert res.releases == ["Rel-17"]


def test_real_cached_deberta_inference_logits_revision_and_sliding_window():
    from research.verification.nli_verifier import DEFAULT_NLI_MODEL, _resolve_local_hf_snapshot

    snap_path, rev = _resolve_local_hf_snapshot(DEFAULT_NLI_MODEL)
    if not os.path.isdir(snap_path):
        pytest.skip("Cached DeBERTa NLI snapshot not present locally")

    v1 = LocalNLIVerifier(local_files_only=True)
    v2 = LocalNLIVerifier(local_files_only=True)
    v1.load()
    v2.load()
    assert v1._model is v2._model  # Reuses singleton cache cleanly
    assert v1.model_revision == rev

    # Verify real raw logits + softmax scores on dev-style entailment
    r_ent = v1.verify_pair(
        claim_id="C_live_ent",
        premise="Upon expiry of T300, the UE shall stop timer T300.",
        hypothesis="When T300 expires, the UE stops T300.",
        evidence_chunk_id="ev1",
        source_specs=["38.331"],
        releases=["Rel-17"],
    )
    assert r_ent.inference_status == "ok"
    assert r_ent.label == NLILabel.ENTAILMENT
    assert set(r_ent.raw_logits.keys()) == {"entailment", "neutral", "contradiction"}
    assert abs(sum(r_ent.scores.values()) - 1.0) < 1e-4

    # Verify sliding-window rescues supporting clause placed at the tail (> max_length tokens)
    long_premise = (
        "The UE checks intermediate carrier configurations and band combinations. " * 90
    ) + "In Rel-17 TS 38.331 clause 5.4.3.3, upon expiry of T316, the UE clears VarRLF-Report unconditionally."
    r_win = v1.verify_pair(
        claim_id="C_live_tail",
        premise=long_premise,
        hypothesis="Upon expiry of T316, the UE clears VarRLF-Report unconditionally in Rel-17.",
        evidence_chunk_id="ev_long",
    )
    assert r_win.context_window_count >= 2
    assert r_win.truncated is False
    assert r_win.aggregation_strategy == "sliding_window_max"
    assert r_win.label == NLILabel.ENTAILMENT
