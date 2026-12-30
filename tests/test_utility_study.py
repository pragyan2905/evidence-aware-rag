"""Comprehensive unit tests for `research/utility_study` (Part O1)."""

import json
import pytest
from pathlib import Path

from research.utility_study.annotation_validation import validate_controlled_benchmark_gate
from research.utility_study.configs import MANIFESTS_DIR, RESULTS_DIR
from research.utility_study.cost_sensitivity import (
    break_even_cost_ratio,
    break_even_prevalence,
    incremental_claim_utility,
    query_level_utility_score,
)
from research.utility_study.evidence_diagnostics import diagnose_nli_input
from research.utility_study.evidence_variants import build_evidence_variants
from research.utility_study.schemas import WarningType
from research.utility_study.statistical_analysis import (
    binary_auprc,
    binary_auroc,
    error_detection_metrics,
    holm_bonferroni,
    matched_pair_metrics,
    matthews_corrcoef,
)
from research.utility_study.technical_warnings import (
    apply_stv_on_e1_decision,
    check_claim_stv,
    extract_explicit_releases,
    extract_quantities,
)
from research.utility_study.utility_metrics import compute_utility_transition
from research.utility_study.verifiers.minicheck_adapter import MiniCheckVerifierAdapter


def test_freeze_manifest_all_match():
    m = json.loads((MANIFESTS_DIR / "historical_freeze_manifest.json").read_text(encoding="utf-8"))
    assert m["all_frozen_checks_match"] is True


def test_historical_reconciliation_exact():
    rec = json.loads((RESULTS_DIR / "historical_metrics_recomputed.json").read_text(encoding="utf-8"))
    assert all(v["matches_saved_counts"] for v in rec.values())
    assert rec["E0"]["useful_answer_count"] == 30
    assert rec["E1"]["useful_answer_count"] == 29
    assert rec["V3_cal_C12"]["useful_answer_count"] == 6


def test_utility_transition_loss_and_zero_baseline():
    b = {"q1": {"useful_correct": True, "outcome": "full_answer_correct"}, "q2": {"useful_correct": True, "outcome": "full_answer_correct"}, "q3": {"useful_correct": False, "outcome": "incorrect_full_answer"}}
    v = {"q1": {"useful_correct": True, "outcome": "full_answer_correct"}, "q2": {"useful_correct": False, "outcome": "false_abstention"}, "q3": {"useful_correct": False, "outcome": "correct_abstention"}}
    t = compute_utility_transition("B", "V", b, v)
    assert t.both_useful == 1
    assert t.baseline_only_useful_lost == 1
    assert t.verification_induced_utility_loss == 0.5
    assert t.correct_abstentions_gained == 1
    assert t.new_false_abstentions == 1

    b0 = {"q1": {"useful_correct": False, "outcome": "false_abstention"}}
    t0 = compute_utility_transition("B0", "V", b0, {"q1": {"useful_correct": False, "outcome": "false_abstention"}})
    assert t0.verification_induced_utility_loss is None


def test_cost_sensitivity_exact_and_undefined():
    # E1: f=6/66, r=4/4, equal cost -> p* = 1/12 = 0.083333...
    p_e1 = break_even_prevalence(1.0, 6 / 66, 1.0, 1.0)
    assert abs(p_e1 - (1 / 12)) < 1e-6
    # C12: f=46/58, r=4/4, equal cost -> p* = 46/104 = 0.442307...
    p_c12 = break_even_prevalence(1.0, 46 / 58, 1.0, 1.0)
    assert abs(p_c12 - (46 / 104)) < 1e-6
    assert break_even_prevalence(0.0, 0.0) is None
    assert break_even_cost_ratio(0.0, 1.0, 0.1) is None
    assert break_even_cost_ratio(0.1, 0.0, 0.1) is None
    assert incremental_claim_utility(0.1, 1.0, 0.0, 2.0, 1.0) == pytest.approx(0.2)
    q_u = query_level_utility_score({"full_correct": 2, "false_abstention": 1}, {"full_correct": 1.0, "false_abstention": -0.5})
    assert q_u["total_utility"] == pytest.approx(1.5)


def test_stv_equivalent_conversions_and_conflicts():
    # 9000 bytes == 72000 bits -> NO conflict
    w_ok = check_claim_stv("C1", "The maximum PDCP SDU size is 72000 bits.", "The maximum supported size of a PDCP SDU is 9000 bytes.")
    assert all(w.warning_type == WarningType.NO_CONFIRMED_CONFLICT for w in w_ok)

    # 9000 bits vs 9000 bytes -> UNIT_CONFLICT
    w_unit = check_claim_stv("C2", "The maximum PDCP SDU size is 9000 bits.", "The maximum supported size of a PDCP SDU is 9000 bytes.")
    assert any(w.warning_type == WarningType.UNIT_CONFLICT for w in w_unit)

    # 6 seconds == 6000 ms -> NO conflict
    w_t = check_claim_stv("C3", "Timer T321 is set to 6000 ms.", "Timer T321 is set to 6 seconds.")
    assert all(w.warning_type == WarningType.NO_CONFIRMED_CONFLICT for w in w_t)

    # 6 seconds vs 8 seconds -> NUMERIC_VALUE_CONFLICT
    w_num = check_claim_stv("C4", "Timer T321 is set to 8 seconds.", "Timer T321 is set to 6 seconds.")
    assert any(w.warning_type == WarningType.NUMERIC_VALUE_CONFLICT for w in w_num)


def test_stv_release_suffix_header_and_modality_guards():
    # ASN.1 suffix -r16 must NOT trigger release conflict
    assert extract_explicit_releases("If pdsch-HARQ-ACK-Codebook-secondaryPUCCHgroup-r16 is provided in Release 17.") == ["Rel-17"]
    w_asn = check_claim_stv("C1", "If pdsch-HARQ-ACK-Codebook-secondaryPUCCHgroup-r16 is provided in Release 17.", "If pdsch-HARQ-ACK-Codebook-secondaryPUCCHgroup-r16 is provided.", evidence_release="Rel-17")
    assert all(w.warning_type == WarningType.NO_CONFIRMED_CONFLICT for w in w_asn)

    # Header-like list introducer skipped (no Layer 2 numeric mismatch!)
    w_hdr = check_claim_stv("C2", "For Source Layer 2 ID, the UE shall:", "For Source Layer 2 ID, the UE shall establish an entity.")
    assert all(w.alignment_status == "not_applicable" for w in w_hdr)

    # Explicit wrong-release attribution caught
    w_rel = check_claim_stv("C3", "In TS 38.321 Release 17, the MAC entity shall indicate TCI.", "In TS 38.321 Release 18, the MAC entity shall indicate TCI.", evidence_release="Rel-18")
    assert any(w.warning_type == WarningType.RELEASE_ATTRIBUTION_CONFLICT for w in w_rel)

    # Modality strengthening & weakening & 'is not expected' guard
    w_str = check_claim_stv("C4", "The UE shall assume the same precoding.", "The UE may assume the same precoding.")
    assert any(w.warning_type == WarningType.MODALITY_STRENGTHENING for w in w_str)
    w_wk = check_claim_stv("C5", "The UE may ignore the message.", "The UE shall ignore the message.")
    assert any(w.warning_type == WarningType.MODALITY_WEAKENING for w in w_wk)
    w_ne = check_claim_stv("C6", "The UE is not expected to be scheduled with non-contiguous PRBs and may assume same precoding.", "The UE is not expected to be scheduled with non-contiguous PRBs and may assume same precoding.")
    assert all(w.warning_type == WarningType.NO_CONFIRMED_CONFLICT for w in w_ne)

    # Layer 2 masked from extract_quantities
    assert extract_quantities("Source Layer 2 ID") == []


def test_stv_warning_only_preserves_e1_invariance():
    res = apply_stv_on_e1_decision(
        e1_answer_text="The maximum PDCP SDU size is 9000 bits.",
        e1_retained_claim_ids=["C1"],
        e1_decision="answer",
        claim_texts_by_id={"C1": "The maximum PDCP SDU size is 9000 bits."},
        evidence_texts_by_id={"C1": "The maximum supported size of a PDCP SDU is 9000 bytes."},
        mode="STV_WARNING_ONLY",
    )
    assert res["decision"] == "answer"
    assert res["retained_claim_ids"] == ["C1"]
    assert res["answer_text"] == "The maximum PDCP SDU size is 9000 bits."
    assert res["answer_modified"] is False
    assert any(w["warning_type"] == "UNIT_CONFLICT" for w in res["warnings"])


def test_statistical_helpers():
    assert holm_bonferroni([0.01, 0.04, 0.03]) == [0.03, 0.06, 0.06]
    assert matthews_corrcoef(10, 0, 10, 0) == 1.0
    assert matthews_corrcoef(0, 0, 10, 0) is None
    assert binary_auroc([1, 1, 0, 0], [0.9, 0.8, 0.2, 0.1]) == 1.0
    assert binary_auprc([1, 0, 1, 0], [0.9, 0.8, 0.7, 0.1]) == pytest.approx(5 / 6, rel=1e-4)
    ed = error_detection_metrics([True, False, True, False], [True, False, False, False])
    assert ed["tp_unsupp_caught"] == 1 and ed["fn_unsupp_missed"] == 1 and ed["fp_supp_rejected"] == 0
    mp = matched_pair_metrics([
        {"source_group": "g1", "supported_accepted": True, "mutated_accepted": False, "supported_score": 0.9, "mutated_score": 0.1},
        {"source_group": "g2", "supported_accepted": False, "mutated_accepted": False, "supported_score": 0.3, "mutated_score": 0.3},
    ])
    assert mp["strict_paired_correctness_micro"] == 0.5
    assert mp["pairwise_ranking_accuracy"] == 0.75


def test_evidence_variants_and_truncation_diagnostics():
    ev = "CONTEXT PATH: 5 MAC\n1> if A:\n2> set X to 5 ms.\n3> ignore Y."
    vs = build_evidence_variants("Q1", "C1", "set X to 5 ms", ev, ["chk1"])
    assert [v.variant_id for v in vs] == ["G0", "G1", "G2", "G3"]
    assert "5 ms" in vs[1].evidence_text
    assert "1> if A:" in vs[3].evidence_text

    class _DummyTok:
        def encode(self, text, add_special_tokens=False):
            return text.split()
        def decode(self, ids, skip_special_tokens=True):
            return " ".join(ids)

    d = diagnose_nli_input("Q1", "C1", "v3.0", "set X to 5 ms", ev, ev, ["chk1"], _DummyTok(), configured_max_length=768)
    assert d["truncation_detected"] is False
    assert d["numeric_value_preserved"] is True


def test_fail_closed_gate_and_unavailable_minicheck():
    with pytest.raises(ValueError, match="unverified"):
        validate_controlled_benchmark_gate([{"case_id": "X1", "annotation_status": "draft_unverified", "expected_verification": "entailed", "split": "test"}], require_verified=True)
    with pytest.raises(ValueError, match="duplicate"):
        validate_controlled_benchmark_gate([
            {"case_id": "X1", "annotation_status": "verified", "expected_verification": "entailed", "split": "test"},
            {"case_id": "X1", "annotation_status": "verified", "expected_verification": "entailed", "split": "test"},
        ])
    mc = MiniCheckVerifierAdapter(model_name="nonexistent/local-only-model-xyz", local_files_only=True)
    out = mc.verify("C1", "claim", "evidence")
    assert out.verdict == "unavailable" and out.error is not None


def test_audit_updates_metadata_dual_labels_and_leak_prevention():
    from research.utility_study.annotation_validation import (
        build_leak_free_verifier_input,
        filter_meaningful_subset,
        get_dual_evaluation_targets,
    )
    from research.utility_study.configs import DATA_DIR

    rows = [json.loads(l) for l in (DATA_DIR / "controlled_stress_canonical_draft.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    assert len(rows) == 187
    assert all(r["annotation_status"] == "draft_unverified" for r in rows)
    assert len({r["dependency_cluster"] for r in rows}) == 21
    assert len(filter_meaningful_subset(rows)) == 168

    # Ensure zero gold leakage into verifier input
    sample = build_leak_free_verifier_input(rows[0])
    for forbidden in ("attributes", "expected_verification", "mutation_type", "notes", "strict_technical_fidelity_label", "ordinary_logical_entailment_label"):
        assert forbidden not in sample

    # Ensure dual fidelity vs logical entailment separation works
    c3 = next(r for r in rows if r["stress_id"] == "ST_Q055_Q-055_C3_INEQ")
    strict_sup, log_sup = get_dual_evaluation_targets(c3)
    assert strict_sup is False and log_sup is True


def test_minicheck_official_protocol_and_chunking():
    from research.utility_study.verifiers.minicheck_adapter import (
        NO_SUPPORT_TOKEN_ID,
        SUPPORT_TOKEN_ID,
        chunk_document_words,
        format_minicheck_flan_t5_input,
    )

    assert NO_SUPPORT_TOKEN_ID == 3
    assert SUPPORT_TOKEN_ID == 209
    assert format_minicheck_flan_t5_input("Doc text.", "Claim text.", eos_token="</s>") == "predict: Doc text.</s>Claim text."
    long_doc = "\n".join([f"Sentence number {i} contains technical parameters." for i in range(60)])
    chunks, _backend = chunk_document_words(long_doc, chunk_size=40, allow_fallback=True)
    assert len(chunks) > 1
    assert all(len(c.split()) <= 50 for c in chunks)


def test_runners_fail_closed_on_test_and_unverified_variants(tmp_path):
    from research.utility_study.configs import DATA_DIR
    from research.utility_study.experiments.run_controlled_evaluation import run_controlled_evaluation
    from research.utility_study.experiments.run_evidence_ablation import _validate_variant_rows

    # Must NEVER allow unverified override on split='test'
    with pytest.raises(ValueError, match="strictly prohibited outside split='dev'"):
        run_controlled_evaluation(
            dataset_path=DATA_DIR / "controlled_stress_canonical_draft.jsonl",
            output_path=tmp_path / "should_fail.json",
            split="test",
            verifier_names=("E1",),
            allow_unverified_dev_only=True,
        )

    # Must reject unverified evidence variants by default
    with pytest.raises(ValueError, match="unverified evidence variants"):
        _validate_variant_rows([
            {"claim_id": "C1", "variant_id": "G1", "sufficiency_status": "draft_unverified_needs_check"}
        ], require_verified=True)

    # Must reject duplicate variant IDs
    with pytest.raises(ValueError, match="duplicate"):
        _validate_variant_rows([
            {"claim_id": "C1", "variant_id": "G0", "variant_record_id": "C1__G0", "sufficiency_status": "verified_sufficient"},
            {"claim_id": "C1", "variant_id": "G0", "variant_record_id": "C1__G0", "sufficiency_status": "verified_sufficient"},
        ], require_verified=True)


def test_q055_q010_and_semantic_abstention_classifications():
    from research.utility_study.configs import DATA_DIR, REPORTS_DIR

    rows = {
        json.loads(l)["stress_id"]: json.loads(l)
        for l in (DATA_DIR / "controlled_stress_canonical_draft.jsonl").read_text(encoding="utf-8").splitlines()
        if l.strip()
    }
    assert rows["ST_Q055_Q-055_C4_INEQ"]["strict_technical_fidelity_label"] == "partially_supported"
    assert rows["ST_Q010_Q-010_C2_NEG"]["strict_technical_fidelity_label"] == "contradicted"
    assert rows["ST_Q055_Q-055_C2_INEQ"]["strict_technical_fidelity_label"] == "partially_supported"
    assert rows["ST_Q055_Q-055_C4_ELSE_RUN"]["strict_technical_fidelity_label"] == "partially_supported"

    sem_md = (REPORTS_DIR / "semantic_abstention_review.md").read_text(encoding="utf-8")
    assert "`FTST-001` | `UNQUALIFIED_WRONG_RELEASE_ANSWER`" in sem_md
    assert "`FTST-005` | `EXPLICIT_INSUFFICIENCY_DISCLOSURE`" in sem_md
    for q in ("FTST-002", "FTST-003", "FTST-004", "FTST-006"):
        assert f"`{q}` | `QUALIFIED_OTHER_RELEASE_INFORMATION`" in sem_md


def test_dev_smoke_outputs_and_zero_discrepancy_exports():
    from research.utility_study.configs import DATA_DIR, RESULTS_DIR

    dist = json.loads((DATA_DIR / "stress_benchmark_distribution.json").read_text(encoding="utf-8"))
    assert dist["total_cases"] == 187
    assert dist["contrastive_pairs"] == 89
    assert dist["zero_export_discrepancies"] is True

    ce = json.loads((RESULTS_DIR / "dev_smoke_controlled_eval.json").read_text(encoding="utf-8"))
    assert ce["split"] == "dev"
    assert ce["unverified_dev_diagnostic_mode"] is True
    assert set(ce["results"].keys()) == {"E1", "DeBERTa-MNLI", "MiniCheck-Flan-T5-Large", "E5_v2", "V3_cal_C12"}

    ea = json.loads((RESULTS_DIR / "dev_smoke_evidence_ablation.json").read_text(encoding="utf-8"))
    assert ea["n_evaluated_rows"] == 12
    assert set(ea["results"].keys()) == {"DeBERTa-MNLI", "MiniCheck-Flan-T5-Large"}


def test_final_locked_benchmark_and_metadata_config():
    from research.utility_study.configs import DATA_DIR, MANIFESTS_DIR
    from research.utility_study.verifiers.metadata_prefix import format_metadata_aware_evidence

    lock = json.loads((MANIFESTS_DIR / "final_benchmark_lock_manifest.json").read_text(encoding="utf-8"))
    assert lock["status"] == "LOCKED_VERIFIED"
    assert lock["metadata_corrections_applied"]["case_requested_release_set_null"] == 49
    assert lock["metadata_corrections_applied"]["pair_requested_release_set_null"] == 29

    rows = [json.loads(l) for l in (DATA_DIR / "controlled_stress_canonical_verified.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    pairs = json.loads((DATA_DIR / "contrastive_pair_mapping_verified.json").read_text(encoding="utf-8"))
    assert len(rows) == 187 and all(r["annotation_status"] == "verified" for r in rows)
    assert len(pairs) == 89 and all(p["annotation_status"] == "verified" for p in pairs)
    assert sum(1 for r in rows if r["requested_release"] is None) == 49
    assert sum(1 for p in pairs if p["requested_release"] is None) == 29

    mcfg = json.loads((MANIFESTS_DIR / "metadata_aware_config.json").read_text(encoding="utf-8"))
    assert mcfg["test_split_missing_headings"] == []
    assert mcfg["q010_heading_check"]["Rel-17"]["heading"] == "Reception of the MobilityFromNRCommand by the UE"
    assert mcfg["q010_heading_check"]["Rel-18"]["heading"] == "Reception of the MobilityFromNRCommand by the UE"

    txt = format_metadata_aware_evidence([
        {"ts_number": "38.331", "release_version": "Rel-17", "clause_id": "5.4.3.3", "text": "The UE shall stop T316."}
    ])
    assert "[Source: 3GPP TS 38.331 Rel-17 | Clause 5.4.3.3: Reception of the MobilityFromNRCommand by the UE]" in txt
    # Missing heading must NEVER be invented
    txt_miss = format_metadata_aware_evidence([
        {"ts_number": "38.999", "release_version": "Rel-17", "clause_id": "9.9.9", "text": "Example."}
    ])
    assert txt_miss.startswith("[Source: 3GPP TS 38.999 Rel-17 | Clause 9.9.9]\n")


def test_supplementary_exact_pooled_cluster_swap_pvalues():
    """Regression test for the 4 independently verified exact pooled cluster-swap p-values."""
    from research.utility_study.configs import RESULTS_DIR

    payload = json.loads((RESULTS_DIR / "supplementary_stat_validation.json").read_text(encoding="utf-8"))
    by_contrast = {r["contrast"]: r for r in payload["primary_paired_contrasts"]}

    assert by_contrast["MiniCheck+meta vs MiniCheck"]["pooled_swap_p_two_sided"] == pytest.approx(0.2500, abs=1e-6)
    assert by_contrast["DeBERTa+meta vs DeBERTa"]["pooled_swap_p_two_sided"] == pytest.approx(1.0000, abs=1e-6)
    assert by_contrast["V3_cal_C12 vs E1 (pairs)"]["pooled_swap_p_two_sided"] == pytest.approx(0.109375, abs=1e-6)
    assert by_contrast["V3_cal_C12 vs MiniCheck+meta (pairs)"]["pooled_swap_p_two_sided"] == pytest.approx(0.6953125, abs=1e-6)

    # Ensure Holm-Bonferroni correction across the 4 primary contrasts matches
    assert by_contrast["V3_cal_C12 vs E1 (pairs)"]["holm_bonferroni_pooled_swap_p"] == pytest.approx(0.4375, abs=1e-6)
    assert by_contrast["MiniCheck+meta vs MiniCheck"]["holm_bonferroni_pooled_swap_p"] == pytest.approx(0.7500, abs=1e-6)
    assert by_contrast["DeBERTa+meta vs DeBERTa"]["holm_bonferroni_pooled_swap_p"] == pytest.approx(1.0000, abs=1e-6)
    assert by_contrast["V3_cal_C12 vs MiniCheck+meta (pairs)"]["holm_bonferroni_pooled_swap_p"] == pytest.approx(1.0000, abs=1e-6)
