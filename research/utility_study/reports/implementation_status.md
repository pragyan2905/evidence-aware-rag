# Implementation Status & Remaining Human Tasks

## Completed Engineering Work
- Freeze manifest & integrity checker (`historical_freeze_manifest.json`, `all_frozen_checks_match=True`)
- Historical results reconciliation (`all_exact=True`), `L(B,V)` 2×2 transitions, `E0→E1` reconciliation, `V3_cal_C12` false-rejection taxonomy, recheck analysis, corrected semantic abstention review (`FTST-001`–`FTST-006`)
- Audited patch integrated (`utility_changes.patch`), `6` regression tests added (`tests/test_utility_export_regressions.py`)
- Official MiniCheck-Flan-T5-Large adapter (`predict: {doc}</s>{claim}`, logits `[3, 209]`, word-count chunking, pinned rev `96eafd01cee2d16cf81aaa2fb226b14f422a37b3`, `nltk_sent_tokenize` via `nltk 3.10.4` + `punkt`/`punkt_tab`), validated against both official model-card examples (`0.980592`, `0.007121`)
- Complete offline controlled evaluator (`run_controlled_evaluation.py`) with separate pair-level sign-off gate, `STV_WARNING_ONLY` tracking, dual labels, dependency-cluster bootstrap CIs, and ID-leak prevention
- Complete offline evidence ablation runner (`run_evidence_ablation.py`) with explicit `evidence_chunks` provenance, unique variant IDs, and fail-closed verification gates
- Full development diagnostics executed cleanly with `0` errors / `0` truncations:
  - `full_dev_controlled_eval.json` (`n=45` dev cases, `27` pairs, `5` verifiers)
  - `full_dev_evidence_ablation.json` (`60` dev `G0`–`G3` variants, `2` verifiers)
- Full annotation integrity verified: `187` cases, `89` pairs, `0` discrepancies, `60` unique variants (`0` pre-filled `variant_support_label`)
- Full research test suite passing: **`133 passed in 13.22s`** (`149` total collected in `tests/` including `16` legacy `existing_application` tests)

## Remaining Human Decisions (see `remaining_human_decisions.md`)
1. Review and sign off on the `187` controlled benchmark cases (`stress_benchmark_review.csv`).
2. Review and sign off separately on the `89` contrastive pairs (`contrastive_pair_mapping_draft.json`).
3. Confirm semantic vs. structural abstention labels on `FTST-001`–`FTST-006` (`semantic_abstention_review.md`).
4. Review the `60` dev `G0`–`G3` evidence variants (`dev_evidence_variants_g0_g3_draft.jsonl`): assign `sufficiency_status` and independent `variant_support_label` values.
5. After sign-off, run the confirmatory `test`-split evaluation (`split=test`, `n=92` cases, `44` pairs) without `--allow-unverified-dev-only`.
