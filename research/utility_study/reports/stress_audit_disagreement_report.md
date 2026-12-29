# Controlled Stress-Test Audit Import & Disagreement Report (`draft_unverified`)

- **Proposal ZIP SHA-256:** `10a8691e5d3c91623e8677200125dd09272944aba434013df23d8e81a3a9749e`
- **Pre-audit archive SHA-256:** `b0f58089e407ac7d778e6e3b42fcac0df9306ce5e5bc41a1b592bd79d50fa029` (exact match to `validation_summary.json`).
- **Status:** All `187` canonical items and `89` contrastive pairs remain **`draft_unverified`** (`verified_by="pending_human_verification"`). Zero final controlled benchmark evaluation executed.

## 1. Outcome on All 16 Proposed Corrections
- **Applied:** `16/16` (`13` label updates + `4` wording updates, `1` overlap: `ST_Q055_Q-055_C4_ELSE_RUN`).
- **Hard rejections:** `0`.
- **Two nuanced disagreements / alternative readings flagged for Pragyan's final sign-off:**
  1. **`ST_Q055_Q-055_C2_INEQ`, `C4_INEQ`, `C4_ELSE_RUN` (`contradicted -> partially_supported`):** Conservative `partially_supported` applied as proposed. However, because `TS 38.323 V18.5.0 cl.5.16.2` specifies a deterministic procedural branch (`if RX_DELIV <= ...`), strict procedural reviewers may alternatively classify flipping `<= -> >=` or `not running -> running` as `contradicted`.
  2. **`ST_Q010_Q-010_C2_NEG` (text edit):** Proposed wording `"shall not set elapsedTimeT316 or pSCellId"` is unambiguous and cleanly fixes `"rather than executing the clearing branch"`; note it strengthens negation slightly from `"not (X and Y)"` to `"not X and not Y"`—clearly `contradicted` under either reading.

## 2. Metadata, Clusters, Paraphrases & `Q-055` Hierarchy
- **31 release metadata discrepancies resolved:** Added explicit `requested_release`, `claim_release`, and `evidence_release` fields across all `187` items; aligned single-release `release_version` to `evidence_release`. Added `build_leak_free_verifier_input()` so gold attributes/labels/notes never enter verifier inputs.
- **Strict technical fidelity vs ordinary logical entailment:** Added `strict_technical_fidelity_label` (`{'entailed': 98, 'partially_supported': 39, 'contradicted': 25, 'not_stated': 25}`) and `ordinary_logical_entailment_label` (`16` `entailed_normative_weakening` + `4` `entailed_narrower_case` tracked separately) + `get_dual_evaluation_targets()`.
- **19 superficial paraphrases flagged:** Tagged `is_superficial_paraphrase=True` on all `19` `"Per the cited specification passage,"` items; retained in full `187`-item benchmark and excluded via `filter_meaningful_subset()` (`168` meaningful items).
- **Cluster validation:** Confirmed **`22`** raw `source_group` values merge into **`21`** independent `dependency_cluster` IDs (`Q-001` & `Q-008` share `ts38.323_cl4.3.1`, both in `dev`).
- **`Q-055` procedural hierarchy verified from prior human verification:** `natural_questions_batch30.jsonl` confirms `Q-055` is `verified` by `pragyan` against **ETSI TS 38.323 V18.5.0 (2025-03) clause 5.16.2, printed page 36** (noting `.txt` flattening).
