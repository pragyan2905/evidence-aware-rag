# Remaining Human Decisions Before Final Controlled Evaluation

All engineering, model validation, development diagnostics, integrity checks, and regression tests are complete. The confirmatory `test`-split evaluation remains **fail-closed** until the following human approvals are recorded:

1. **Controlled Benchmark Case Sign-Off (`n=187`, `draft_unverified`)**
   - File: `02_STRESS_BENCHMARK/stress_benchmark_review.csv` (paired with `stress_benchmark_annotation_package.md`).
   - Verify claim wording, `strict_technical_fidelity_label`, `ordinary_logical_entailment_label`, and release metadata (`requested_release`, `claim_release`, `evidence_release`).
   - Set `annotation_status="verified"` only after manual review.

2. **Contrastive Pair Sign-Off (`n=89`, `draft_unverified`)**
   - File: `02_STRESS_BENCHMARK/contrastive_pair_mapping_draft.json`.
   - Separate pair-level verification is now enforced by `run_controlled_evaluation.py`.

3. **Semantic Abstention Review (`FTST-001`–`FTST-006`, `draft_unverified`)**
   - File: `01_HISTORICAL_AUDIT/semantic_abstention_review.md`.
   - Confirm: `FTST-001` (`UNQUALIFIED_WRONG_RELEASE_ANSWER`), `FTST-005` (`EXPLICIT_INSUFFICIENCY_DISCLOSURE`), `FTST-002/003/004/006` (`QUALIFIED_OTHER_RELEASE_INFORMATION`).

4. **Evidence Variant Sufficiency & Support Labels (`n=60` dev `G0`–`G3`, `draft_unverified_needs_check`)**
   - File: `03_EVIDENCE_DIAGNOSTICS/dev_evidence_variants_g0_g3_draft.jsonl`.
   - Assign `sufficiency_status` (`verified_sufficient` or `verified_insufficient`) and independent `variant_support_label` before scoring variant-level accuracy.

5. **Confirmatory Execution (Once Approved)**
   - Run `run_controlled_evaluation.py --split test` (without `--allow-unverified-dev-only`) on the `92` test cases / `44` test pairs.
   - *(Optional)* Decide whether to run `G0`–`G3` evidence ablation on the verified `test` split and whether to pursue ETSI DOCX equation recovery.
