# Controlled Stress-Test Correction Report (`Part C`)

- **Previous draft:** `170` items (`0` `modality_mismatch` strengthening, `1` malformed dual-release item, `6` duplicate `Q-008_C2`/`Q-001_C2` texts, `'dL DCCH'` typo, stale parent attributes on mutations).
- **Corrected draft:** **`188` `draft_unverified` items** (`98` `entailed` / `90` non-entailed; `4` `modality_mismatch` strengthening items).
- **Zero malformed dual-release items, zero `'dL DCCH'` casing bugs, zero duplicate `(split, mutation_type, claim_text)` tuples.**

## Specific Changes

- Removed duplicate claim_text `ST_Q008_Q-008_C2_ORIG` (shared ts38.323_cl4.3.1 content already covered by earlier parent).
- Removed duplicate claim_text `ST_Q008_Q-008_C2_CONV_BITS` (shared ts38.323_cl4.3.1 content already covered by earlier parent).
- Removed duplicate claim_text `ST_Q008_Q-008_C2_NUM` (shared ts38.323_cl4.3.1 content already covered by earlier parent).
- Removed duplicate claim_text `ST_Q008_Q-008_C2_UNIT` (shared ts38.323_cl4.3.1 content already covered by earlier parent).
- Removed duplicate claim_text `ST_Q008_Q-008_C2_BND_MIN` (shared ts38.323_cl4.3.1 content already covered by earlier parent).
- Removed duplicate claim_text `ST_Q008_Q-008_C2_PARA_DESC` (shared ts38.323_cl4.3.1 content already covered by earlier parent).
- Removed malformed dual-release mutation `ST_Q029_Q-029_C1_REL`: `Across Rel-18 and Rel-18 TS 38.321 clause 6.1.3.16, the SP CSI reporting on PUCCH Activati...`
- Reassessed `ST_Q010_Q-010_C3_REL`: `contradicted` -> `not_stated` (Rel-17 clears `VarRLF-Report` without mentioning fast MCG recovery).
- Updated mutated `attributes` across numeric/unit/modality/negation/entity/parameter/condition/release mutations (`original -> mutated` delta logged in `notes`; `None` for structural boundary/inequality/else-swap mutations).
- Added parents `Q-042`, `Q-048`, `Q-051`, `Q-052` providing authentic `may -> shall` `modality_mismatch` strengthening items.
- Preserved strict distinction between logical entailment (`entailed`), technical fidelity loss (`partially_supported`: `modality_weakening`, `condition_omission`), missing/unmentioned release scope (`not_stated`), and genuine contradiction (`contradicted`).
