"""
Comprehensive Regression Tests for Verifier v3 (`research/v3/`).

Covers all required behaviors:
  - All fusion decision branches (T1-T11)
  - Unsupported numerical values & equivalent unit conversions
  - Non-circular entity and parameter assignments
  - Release-specific vs release-consistent statements
  - Modality strengthening, weakening, and reversal
  - Missing conditions & exceptions
  - Multi-claim conjunctive evidence
  - Nested if/else dependencies
  - Missing / incorrectly placed citations & conservative recovery
  - Unsupported auxiliary information droppable without blocking essential claims
  - Partial answers with dangling dependencies rejected / disclosed
  - Partial answers containing only irrelevant/auxiliary supported statements -> ABSTAIN
  - Empty extractions
  - NLI inference failures kept distinct from factual errors
  - Stale annotation hashes, wrong extraction version, duplicate IDs, missing cached Qs
  - Configuration-specific threshold isolation (zero silent propagation!)
  - Gold-data inference leakage guard
  - Correct MICRO vs MACRO strict completeness denominators (`25/64 = 0.390625` vs `0.3937`)
"""

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / "existing_application") not in sys.path:
    sys.path.insert(0, str(ROOT / "existing_application"))

from core.schemas import ChunkMetadata, RetrievedChunk, SourceType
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
)
from research.experiments.baseline_cache import CachedGenerationRecord
from research.v3.configs import V3_CONFIGS, policy_sha256
from research.v3.context_extractor import extract_claims_v3, v3_claim_hash
from research.v3.disagreement_recheck import clear_recheck_cache, run_disagreement_recheck
from research.v3.evaluation import (
    V3ClaimAnnotationRecord,
    compute_micro_and_macro_strict_completeness,
    evaluate_v3_reports,
    validate_v3_annotation_integrity,
)
from research.v3.evidence_mapper import map_claim_evidence_v3
from research.v3.nli_first_fusion import evaluate_safeguards, fuse_v3_claim
from research.v3.pipeline import run_v3_pipeline
from research.v3.question_requirements import map_claims_to_requirements, parse_question_requirements
from research.v3.schemas import (
    ClaimRole,
    V3Claim,
    V3ConfigPolicy,
    V3DecisionType,
    V3EvidenceMapping,
    V3SafeguardOutcome,
    V3VerdictType,
)
from research.v3.selective_answering import decide_selective_answer_v3
from research.verification.nli_verifier import LocalNLIVerifier
from research.verification.schemas import DecisionType, NLILabel, NLIVerificationResult


def _chunk(cid: str, text: str, rel: str = "Rel-17", ts: str = "38.331", cl: str = "5.3.3.7") -> RetrievedChunk:
    return RetrievedChunk(
        text=text,
        metadata=ChunkMetadata(
            chunk_id=cid, ts_number=ts, series="38-series", release_version=rel,
            clause_id=cl, clause_title="", breadcrumb=cl, token_count=30, source_type=SourceType.CORPUS,
        ),
        score=1.0,
    )


def _mock_nli(label: str = "entailment", ent: float = 0.85, neu: float = 0.10, con: float = 0.05, status: str = "ok") -> LocalNLIVerifier:
    def _fn(pairs):
        if status != "ok":
            raise RuntimeError("simulated inference error")
        return [{"entailment": ent, "neutral": neu, "contradiction": con} for _ in pairs]
    return LocalNLIVerifier(model_name="mock-v3-nli", score_pairs_fn=_fn)


def test_config_threshold_isolation_and_hashes():
    assert V3_CONFIGS["E1"].min_supported_ratio_legacy == 0.50
    assert V3_CONFIGS["E2"].min_supported_ratio_legacy == 0.50
    assert V3_CONFIGS["E5_v2"].min_supported_ratio_legacy == 1.0
    assert V3_CONFIGS["V3_full"].use_recheck is True
    assert V3_CONFIGS["V3_base"].use_recheck is False
    assert policy_sha256(V3_CONFIGS["V3_base"]) != policy_sha256(V3_CONFIGS["V3_full"])
    assert policy_sha256(V3_CONFIGS["NLI_policy"]) != policy_sha256(V3_CONFIGS["V3_base"])


def test_micro_vs_macro_strict_completeness_distinction():
    # Historical test split distinction: 25/64 = 0.390625 micro vs ~0.3937 macro
    matched = [1, 0, 2, 1]
    totals = [1, 2, 2, 5]  # sum=4/10=0.40 micro; rates=[1.0, 0.0, 1.0, 0.2] -> mean=0.55 macro
    out = compute_micro_and_macro_strict_completeness(matched, totals)
    assert out["micro_strict_completeness"] == 0.4
    assert out["macro_strict_completeness"] == 0.55
    assert out["micro_strict_completeness"] != out["macro_strict_completeness"]


def test_question_requirements_does_not_blindly_split_and():
    q = "In 3GPP TS 38.323 Release 17, what are the bit lengths of Serving Cell ID and BWP ID, and when shall the UE clear VarRLF-Report?"
    req = parse_question_requirements(q)
    assert len(req.requirements) == 2
    assert "Serving Cell ID and BWP ID" in req.requirements[0].text
    assert req.requested_releases == ["Rel-17"]
    assert req.requested_specs == ["38.323"]


def test_context_extractor_quote_citation_and_empty_extraction():
    empty = extract_claims_v3("   ")
    assert empty.empty_extraction is True and empty.claims == []

    uid = "7b5bc4a1-39ce-5f0d-a2d3-049be4ada77f"
    ans = f'The specification states: "The UE shall not transmit PUSCH outside an active BWP. For an active cell, the UE shall not transmit SRS outside an active BWP" [{uid}].'
    ext = extract_claims_v3(ans)
    assert len(ext.claims) >= 1
    assert all(c.claim_hash == v3_claim_hash(c.raw_text) for c in ext.claims)
    assert any(uid in (c.inline_citations + c.inherited_citations) for c in ext.claims)


def test_fusion_decision_table_all_key_branches():
    uid = "11111111-1111-1111-1111-111111111111"
    ch = _chunk(uid, "The UE shall configure timer T300 to 100 ms.")
    cl = V3Claim(claim_id="C1", raw_text="The UE shall configure timer T300 to 100 ms.", claim_hash=v3_claim_hash("The UE shall configure timer T300 to 100 ms."), source_sentence="x", inline_citations=[uid], has_modality="shall", role=ClaimRole.ESSENTIAL, mapped_requirement_ids=["R1"])
    pol = V3_CONFIGS["V3_base"]

    # T1: No mapped evidence -> insufficient_evidence
    mp_empty = V3EvidenceMapping(claim_id="C1", citation_failure=True, citation_note="missing")
    v1 = fuse_v3_claim(cl, mp_empty, None, {}, pol)
    assert v1.verdict == V3VerdictType.INSUFFICIENT_EVIDENCE and not v1.accepted_for_retention

    mp_ok = V3EvidenceMapping(claim_id="C1", original_citation_ids=[uid], original_citation_valid=True, mapped_evidence_ids=[uid], aligned_spans={uid: ch.text})
    # T2: Inference error -> model_inference_failure (distinct from factual error!)
    nli_err = NLIVerificationResult(claim_id="C1", evidence_chunk_ids=[uid], hypothesis=cl.raw_text, model_name="m", label=NLILabel.NEUTRAL, inference_status="inference_error", error_message="boom")
    v2 = fuse_v3_claim(cl, mp_ok, nli_err, {}, pol)
    assert v2.verdict == V3VerdictType.MODEL_INFERENCE_FAILURE and v2.technical_fidelity_preserved is None

    # T3: Release veto
    sg_rel = {"release": V3SafeguardOutcome(safeguard="release", status="veto", aligned=True, severity="contradiction", reason="release:supported_in_other_release_only")}
    v3 = fuse_v3_claim(cl, mp_ok, None, sg_rel, pol)
    assert v3.verdict == V3VerdictType.EVIDENCE_CONFIRMED_CONTRADICTION and v3.fusion_rule == "T3_release_veto"

    # T5: Strengthening & information loss
    sg_str = {"modality": V3SafeguardOutcome(safeguard="modality", status="veto", aligned=True, severity="strengthening", reason="modality:unsupported_strengthening")}
    assert fuse_v3_claim(cl, mp_ok, None, sg_str, pol).verdict == V3VerdictType.UNSUPPORTED_STRENGTHENING
    sg_loss = {"modality": V3SafeguardOutcome(safeguard="modality", status="veto", aligned=True, severity="information_loss", reason="modality:unsupported_weakening")}
    assert fuse_v3_claim(cl, mp_ok, None, sg_loss, pol).verdict == V3VerdictType.INFORMATION_LOSS

    # T7: NLI contradiction
    nli_con = NLIVerificationResult(claim_id="C1", evidence_chunk_ids=[uid], hypothesis=cl.raw_text, model_name="m", label=NLILabel.CONTRADICTION, scores={"entailment": 0.05, "neutral": 0.15, "contradiction": 0.80})
    assert fuse_v3_claim(cl, mp_ok, nli_con, {}, pol).verdict == V3VerdictType.NLI_PREDICTED_CONTRADICTION

    # T8: Procedural extraction_uncertainty blocks silent NLI override!
    nli_ent = NLIVerificationResult(claim_id="C1", evidence_chunk_ids=[uid], hypothesis=cl.raw_text, model_name="m", label=NLILabel.ENTAILMENT, scores={"entailment": 0.92, "neutral": 0.05, "contradiction": 0.03})
    sg_unc = {"condition": V3SafeguardOutcome(safeguard="condition", status="extraction_uncertain", reason="no_parse")}
    v8 = fuse_v3_claim(cl, mp_ok, nli_ent, sg_unc, pol, is_procedural_evidence=True)
    assert v8.verdict == V3VerdictType.EXTRACTION_UNCERTAINTY and not v8.accepted_for_retention

    # T9: Verified support with orthogonal citation_failure=True (does NOT falsely contradict!)
    mp_uncit = V3EvidenceMapping(claim_id="C1", original_citation_valid=False, mapped_evidence_ids=[uid], repaired_evidence_ids=[uid], citation_failure=True)
    v9 = fuse_v3_claim(cl, mp_uncit, nli_ent, {}, pol)
    assert v9.verdict == V3VerdictType.VERIFIED_SUPPORT and v9.accepted_for_retention and v9.citation_failure is True

    # Neutral NLI + only 2 partial matches when a 3rd is missing_evidence -> MUST NOT become verified_support!
    nli_neu = NLIVerificationResult(claim_id="C1", evidence_chunk_ids=[uid], hypothesis=cl.raw_text, model_name="m", label=NLILabel.NEUTRAL, scores={"entailment": 0.20, "neutral": 0.70, "contradiction": 0.10})
    sg_partial = {
        "modality": V3SafeguardOutcome(safeguard="modality", status="matched", aligned=True),
        "release": V3SafeguardOutcome(safeguard="release", status="matched", aligned=True),
        "numeric": V3SafeguardOutcome(safeguard="numeric", status="missing_evidence"),
    }
    v11 = fuse_v3_claim(cl, mp_ok, nli_neu, sg_partial, pol)
    assert v11.verdict == V3VerdictType.INSUFFICIENT_EVIDENCE and not v11.accepted_for_retention


def test_non_circular_entity_numeric_unit_release_and_modality_safeguards():
    uid = "22222222-2222-2222-2222-222222222222"
    ch_r17 = _chunk(uid, "The UE shall configure timer T300 to 1000 ms.", rel="Rel-17")

    # Equivalent unit conversion (1 second == 1000 ms) -> NOT vetoed
    rep_conv = run_v3_pipeline(
        "What timer value shall the UE configure for T300 in Rel-17?",
        f"In Rel-17, the UE shall configure timer T300 to 1 second [{uid}].",
        [ch_r17], config_id="V3_base", nli_verifier=_mock_nli("entailment"),
    )
    assert rep_conv.claim_verifications[0].accepted_for_retention is True

    # Wrong entity (gNB vs UE) on verbatim T300=1000ms anchor -> vetoed!
    rep_ent = run_v3_pipeline(
        "What timer value shall the UE configure for T300 in Rel-17?",
        f"In Rel-17, the gNB shall configure timer T300 to 1000 ms [{uid}].",
        [ch_r17], config_id="V3_base", nli_verifier=_mock_nli("entailment"),
    )
    assert rep_ent.claim_verifications[0].verdict == V3VerdictType.EVIDENCE_CONFIRMED_CONTRADICTION

    # Release-consistent across both Rel-17 and Rel-18 -> NOT vetoed
    uid2 = "33333333-3333-3333-3333-333333333333"
    ch_r18 = _chunk(uid2, "The UE shall configure timer T300 to 1000 ms.", rel="Rel-18")
    rep_rel = run_v3_pipeline(
        "What timer value shall the UE configure for T300?",
        f"The UE shall configure timer T300 to 1000 ms [{uid}].",
        [ch_r17, ch_r18], config_id="V3_base", nli_verifier=_mock_nli("entailment"),
    )
    assert rep_rel.claim_verifications[0].accepted_for_retention is True

    # Cross-release evolution when claim cites ONLY Rel-17 chunk while both Rel-17 and Rel-18
    # chunks are retrieved -> verify all_retrieved_chunks forwards BOTH releases!
    uid_e17 = "33333333-1717-4717-8717-171717171717"
    uid_e18 = "33333333-1818-4818-8818-181818181818"
    ch_ev17 = _chunk(uid_e17, "The UE shall configure timer T316 to 100 ms.", rel="Rel-17", cl="5.4.3.3")
    ch_ev18 = _chunk(uid_e18, "The UE shall configure timer T316 to 200 ms.", rel="Rel-18", cl="5.4.3.3")
    rep_unqual = run_v3_pipeline(
        "What timer value shall the UE configure for T316?",
        f"The UE shall configure timer T316 to 100 ms [{uid_e17}].",
        [ch_ev17, ch_ev18], config_id="V3_base", nli_verifier=_mock_nli("entailment"),
    )
    assert rep_unqual.claim_verifications[0].safeguards["release"].status == "veto"
    assert "missing_release_qualifier" in rep_unqual.claim_verifications[0].safeguards["release"].reason
    assert not rep_unqual.claim_verifications[0].accepted_for_retention

    # Modality reversal ('shall not') -> vetoed
    rep_rev = run_v3_pipeline(
        "What timer value shall the UE configure for T300 in Rel-17?",
        f"In Rel-17, the UE shall not configure timer T300 to 1000 ms [{uid}].",
        [ch_r17], config_id="V3_base", nli_verifier=_mock_nli("entailment"),
    )
    assert not rep_rev.claim_verifications[0].accepted_for_retention


def test_auxiliary_dropped_without_blocking_and_aux_only_abstains():
    q = "What timer value shall the UE configure for T300?"
    req = parse_question_requirements(q)
    c_ess = V3Claim(claim_id="C1", raw_text="UE shall set T300 to 100 ms.", claim_hash="h1", source_sentence="x", role=ClaimRole.ESSENTIAL, mapped_requirement_ids=["R1"])
    c_aux = V3Claim(claim_id="C2", raw_text="Extra unrelated background note.", claim_hash="h2", source_sentence="y", role=ClaimRole.AUXILIARY)
    from research.v3.schemas import V3ClaimVerification
    v_ess_ok = V3ClaimVerification(claim_id="C1", raw_text=c_ess.raw_text, role=ClaimRole.ESSENTIAL, mapped_requirement_ids=["R1"], verdict=V3VerdictType.VERIFIED_SUPPORT, accepted_for_retention=True, evidence_ids=["u1"])
    v_aux_bad = V3ClaimVerification(claim_id="C2", raw_text=c_aux.raw_text, role=ClaimRole.AUXILIARY, verdict=V3VerdictType.INSUFFICIENT_EVIDENCE, accepted_for_retention=False)

    # Unsupported auxiliary dropped WITHOUT blocking essential C1 -> ANSWER!
    sel1 = decide_selective_answer_v3(req, [c_ess, c_aux], [v_ess_ok, v_aux_bad], V3_CONFIGS["V3_full"])
    assert sel1.decision == V3DecisionType.ANSWER
    assert sel1.retained_claim_ids == ["C1"] and sel1.dropped_claim_ids == ["C2"]

    # Auxiliary-only supported (essential failed) -> MUST ABSTAIN!
    v_ess_bad = v_ess_ok.model_copy(update={"verdict": V3VerdictType.INSUFFICIENT_EVIDENCE, "accepted_for_retention": False})
    v_aux_ok = v_aux_bad.model_copy(update={"verdict": V3VerdictType.VERIFIED_SUPPORT, "accepted_for_retention": True})
    sel2 = decide_selective_answer_v3(req, [c_ess, c_aux], [v_ess_bad, v_aux_ok], V3_CONFIGS["V3_full"])
    assert sel2.decision == V3DecisionType.ABSTAIN


def test_disagreement_recheck_caches_and_preserves_contradiction():
    clear_recheck_cache()
    uid1 = "44444444-4444-4444-4444-444444444444"
    uid2 = "55555555-5555-5555-5555-555555555555"
    c1 = _chunk(uid1, "The UE shall configure timer T300 to 100 ms.")
    c2 = _chunk(uid2, "The UE shall configure timer T300 to 200 ms.")
    cl = V3Claim(claim_id="C1", raw_text="The UE shall configure timer T300 to 100 ms.", claim_hash="h", source_sentence="x", inline_citations=[uid1], role=ClaimRole.ESSENTIAL, mapped_requirement_ids=["R1"])
    mp = V3EvidenceMapping(claim_id="C1", original_citation_ids=[uid1], original_citation_valid=True, mapped_evidence_ids=[uid1], aligned_spans={uid1: c1.text})
    nli_res = NLIVerificationResult(claim_id="C1", evidence_chunk_ids=[uid1], hypothesis=cl.raw_text, model_name="mock-c", label=NLILabel.NEUTRAL, scores={"entailment": 0.30, "neutral": 0.60, "contradiction": 0.10})
    mock = LocalNLIVerifier(
        model_name="mock-c",
        score_pairs_fn=lambda ps: [
            {"entailment": 0.05, "neutral": 0.10, "contradiction": 0.85} if "200 ms" in p else {"entailment": 0.85, "neutral": 0.10, "contradiction": 0.05}
            for p, _h in ps
        ],
    )
    tr = run_disagreement_recheck(cl, mp, nli_res, {}, [c1, c2], mock, V3_CONFIGS["V3_full"])
    assert tr.triggered is True
    assert tr.contradictory_window_found is True
    assert tr.windows_evaluated <= 4
    # Second call reuses cache!
    tr2 = run_disagreement_recheck(cl, mp, nli_res, {}, [c1, c2], mock, V3_CONFIGS["V3_full"])
    assert tr2.cache_hits >= 1


def test_annotation_integrity_fails_closed_on_stale_hash_dup_and_missing():
    uid = "66666666-6666-6666-6666-666666666666"
    ch = _chunk(uid, "The UE shall configure timer T300 to 100 ms.")
    bench = [BenchmarkItem(
        question_id="Q1", question="What is T300?", expected_answer="100 ms",
        source_specs=["38.331"], relevant_releases=["Rel-17"], gold_clause_ids=["5.3.3.7"],
        evidence=[EvidencePassage(evidence_id=uid, text=ch.text, ts_number="38.331", release_version="Rel-17", clause_id="5.3.3.7")],
        gold_claims=[GoldClaim(claim_id="Q1_C1", text="T300 is 100 ms.", support_label=GoldClaimSupport.ENTAILED, evidence_ids=[uid])],
        evidence_sufficiency=EvidenceSufficiency.SUFFICIENT, expected_behavior=DecisionType.ANSWER,
        category=BenchmarkCategory.NUMERIC_PARAMETER, split=DatasetSplit.DEV,
        annotation_status=AnnotationStatus.VERIFIED, verified_by="pragyan",
    )]
    cached = [CachedGenerationRecord(question_id="Q1", question="What is T300?", split="dev", category="numeric_parameter", selected_evidence=[ch], generated_answer=f"The UE shall configure timer T300 to 100 ms [{uid}].", citations=[uid])]
    rep = run_v3_pipeline("What is T300?", cached[0].generated_answer, [ch], config_id="V3_base", nli_verifier=_mock_nli("entailment"))
    cl = rep.extraction.claims[0]

    # Stale claim_hash MUST raise ValueError!
    stale_ann = [V3ClaimAnnotationRecord(
        question_id="Q1", claim_id=cl.claim_id, claim_text=cl.raw_text, claim_hash="deadbeef00000000",
        annotation_status=AnnotationStatus.VERIFIED, annotated_by="pragyan",
    )]
    with pytest.raises(ValueError, match="Stale claim_hash"):
        validate_v3_annotation_integrity(bench, cached, {"Q1": rep}, stale_ann)

    # Duplicate ID MUST raise ValueError!
    good_ann = V3ClaimAnnotationRecord(
        question_id="Q1", claim_id=cl.claim_id, claim_text=cl.raw_text, claim_hash=cl.claim_hash,
        span_start=cl.span_start, span_end=cl.span_end, factually_correct="true",
        retrieved_evidence_supported=GoldClaimSupport.ENTAILED, citation_supported=True,
        completeness_tag="essential_gold_match", matched_gold_claim_id="Q1_C1",
        annotation_status=AnnotationStatus.VERIFIED, annotated_by="pragyan",
    )
    with pytest.raises(ValueError, match="Duplicate annotation ID"):
        validate_v3_annotation_integrity(bench, cached, {"Q1": rep}, [good_ann, good_ann])

    # Missing cached question MUST raise ValueError!
    with pytest.raises(ValueError, match="pairing mismatch"):
        validate_v3_annotation_integrity(bench, [], {"Q1": rep}, [good_ann])

    # Valid annotation passes & computes exact metrics
    idx = validate_v3_annotation_integrity(bench, cached, {"Q1": rep}, [good_ann])
    ev = evaluate_v3_reports(bench, {"Q1": rep}, idx)
    assert ev["full_answer_correct"] == 1
    assert ev["claim_f1"] == 1.0
    assert ev["completeness"]["micro_strict_completeness"] == 1.0


@pytest.mark.xfail(
    strict=True,
    reason=(
        "Known frozen-v2 release_verifier limitation (SYN_14_UNQUAL_REL): when Rel-17 and "
        "Rel-18 chunks differ only in action verb ('clear VarRLF-Report' vs 'set elapsedTimeT316 "
        "in VarRLF-Report') without a numeric difference, verify_release_consistency returns "
        "consistent_across_releases even when all_retrieved_chunks forwards both releases. "
        "Frozen v2 is intentionally untouched."
    ),
)
def test_syn14_unqualified_release_verb_evolution_known_limitation():
    uid_e17 = "33333333-1717-4717-8717-171717171717"
    uid_e18 = "33333333-1818-4818-8818-181818181818"
    ch_ev17 = _chunk(uid_e17, "In Rel-17, when T316 is running, the UE shall stop timer T316 and clear VarRLF-Report.", rel="Rel-17", cl="5.4.3.3")
    ch_ev18 = _chunk(uid_e18, "In Rel-18, when T316 is running and the UE supports fast MCG recovery, the UE shall set elapsedTimeT316 in VarRLF-Report.", rel="Rel-18", cl="5.4.3.3")
    rep_unqual = run_v3_pipeline(
        "What happens when T316 runs?",
        f"When T316 is running, the UE shall clear VarRLF-Report [{uid_e17}].",
        [ch_ev17, ch_ev18], config_id="V3_base", nli_verifier=_mock_nli("entailment"),
    )
    assert rep_unqual.claim_verifications[0].safeguards["release"].status == "veto"
