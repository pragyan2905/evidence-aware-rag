# Experimental Protocol — Technical RAG Verification Reliability & Utility Study

**Protocol Status:** Post-hoc revised research protocol created **after** observing frozen V2/V3 held-out results (`commit a9ef957`). **Not** preregistered prior to the original `FTST-001`–`FTST-040` evaluation.

## 1. Distinction of Experimental Regimes
1. **Historical frozen experiments:** `fresh_test_40_heldout_results.json` (`E0`–`E5_v2`, `NLI_policy`, `NLI_recheck`, `V3_base`, `V3_full`, `V3_cal_C12`).
2. **Post-hoc historical analyses:** `L(B,V)` transitions, false-rejection taxonomy, NLI token/truncation audit, cost sensitivity, semantic abstention proposals.
3. **Development diagnostics:** `dev` split smoke tests (`STV_WARNING_ONLY`, `DeBERTa`, `G0`–`G3` variants).
4. **Pending confirmatory controlled evaluation:** `187` controlled items (`89` contrastive pairs) **blocked by fail-closed gate until human approval completes**.
5. **Pending independent natural evaluation:** Any future evaluation of `STV` or `MiniCheck` on natural 3GPP RAG requires a **fresh unseen question split**.

## 2. Primary Metrics & Statistical Safeguards
- **Natural RAG:** Useful answer coverage (joint & strict), empirical selective risk (`num/den` + one-sided 95% Clopper–Pearson upper bound), `L(B,V)` paired transitions, verification latency separated from retrieval/generation.
- **Controlled Stress-Test (positive class = unsupported):** TP/FP/TN/FN, precision, recall, balanced accuracy, macro-F1, MCC, AUROC/AUPRC (continuous scores only), strict paired correctness (micro & source-balanced macro), pairwise ranking accuracy.
- **Hypothesis Testing:** Grouped paired bootstrap (`n_boot=10,000`, `seed=42`, clustered by `source_group` / `question_id`), exact two-sided McNemar, Holm–Bonferroni correction across prespecified comparison families.

## 3. Hardware & Reproducibility Constraints
- Apple Silicon M4, 16 GB unified memory, macOS, Python 3.13.5, local CPU/MPS inference only, zero paid APIs.
