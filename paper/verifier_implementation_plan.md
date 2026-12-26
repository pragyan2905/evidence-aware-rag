# Attribute-Aware Verifier Implementation Plan

> **Scope & Isolation Guarantee:** This document plans the upgrade of `research/verification/` into a full 6-attribute technical verifier (`entity`, `parameter`, `value`, `unit`, `condition`, `modality`). **Do not** inspect or tune thresholds against `calibration` (`Q-011`–`Q-020`, `Q-031`–`Q-040`) or `test` (`Q-021`–`Q-030`, `Q-041`–`Q-060`) during verifier development; use only `dev` (`Q-001`–`Q-010`) and controlled synthetic stress mutations for debugging and unit testing.

---

## 1. Current Baseline State vs. Required Gaps

Inspection of the existing verification modules in `research/verification/` and `research/evaluation/run_experiments.py` shows:

| Area | Already Implemented | Identified Gap to Close |
|---|---|---|
| Claim Extraction & Mapping | `claim_extraction.py`, `evidence_mapping.py` (strict citation-to-chunk mapping) | `ExtractedClaim` stores text + citations only; no structured attribute extraction (`entity`, `parameter`, `value`, `unit`, `condition`, `modality`). |
| Numeric & Unit Check | `numeric_check.py` (ID masking, canonical unit normalization) | Needs cross-validation paired with condition/entity scope; minor missing Rel-18 token masks (`octet`/`bit` compound phrases already covered, check hex constants like `FFF`). |
| Entity & Parameter Binding | `entity_check.py` (`T/N\d{3,4}`, `SRB/DRB/...`, RRC msgs, PHY channels, `55`-char local binding window) | Misses Rel-18 & L2/L3 entities/parameters (`NCR-MT`, `NCR-Fwd`, `SL PRS`, `LTM`, `PTAG`, `MCCH`, `MTCH`, `MRB`, `SDAP`, `TX_NEXT`, `RX_NEXT`, `RX_DELIV`, `AM_Window_Size`, `UM_Window_Size`, `DCI format \d_\d`, `SCI format \d-[A-Z]`) and camelCase/hyphenated 3GPP IEs (e.g., `ScheduledCell-ListDCI-1-3`, `sn-GapReport`, `bwp-InactivityTimer`). |
| Condition Preservation | Not implemented | Condition omissions (e.g., dropping `"before successful completion of RA for DAPS handover"`, `"except for MRB"`, `"when t-StatusProhibit is not running"`) are not flagged deterministically. |
| Normative Modality Check | Not implemented | Swapping `"shall not"` -> `"may"` or `"does not expect"` -> `"shall"` is not flagged deterministically. |
| Release/Version Check | `version_check.py` (`version_claim_mismatch` flag, computes `multi_release_evidence`) | `multi_release_evidence` is computed in `details`, **not emitted as a flag** (`"version_conflict_evidence"` is listed in `abstention.py::_CRITICAL_FAILURE_TAGS` but never added by `version_check.py`). Also needs `rel18_only` leakage check (claim cites `Rel-17` chunk while asking/claiming a `Rel-18`-introduced IE). |
| Abstention & Runner Compatibility | `abstention.py`, `pipeline.py` (`E0`–`E3`) | `research/evaluation/run_experiments.py` lines `74` and `137` compare `gc.support_label == GoldClaimSupport.SUPPORTED`, which no longer matches the 5-way `GoldClaimSupport` enum (`entailed`, `contradicted`, `not_stated`, `partially_supported`, `ambiguous`) used by `Q-001`–`Q-060`. |

---

## 2. Exact Files to Create and Modify

### New Files
1. `research/verification/attribute_extractor.py`
   - Deterministic rule/regex extractor producing structured `ExtractedAttributes(entity, parameter, value, unit, condition, modality)` tuples from both atomic claim sentences and mapped evidence clauses.
2. `research/verification/condition_check.py`
   - Compares conditional scopes (`if`, `when`, `unless`, `except`, `while`, `before`, `after`, `for <context>`, nested `1>`/`2>` 3GPP guards) between claim and mapped evidence; emits `condition_omitted` or `condition_mismatch`.
3. `research/verification/modality_check.py`
   - Classifies deontic modality into normalized poles (`mandatory_positive`: `shall`/`must`, `mandatory_negative`: `shall not`/`does not expect`/`is not expected to`, `recommended`: `should`, `optional`: `may`/`optionally`) and compares claim vs mapped evidence; emits `modality_mismatch` when polarity or obligation strength weakens/inverts.
4. `tests/test_attribute_extractor.py`
   - Unit tests for extracting all 6 attributes on `dev`-style sentences (`T300`, `PDCP`, `MAC`, `DCI`).
5. `tests/test_condition_and_modality_checks.py`
   - Unit tests for condition omission/substitution (`condition_omitted`, `condition_mismatch`) and normative modality shifts (`modality_mismatch`: `shall not` -> `may`, `shall` -> `may`, `is not expected to` -> `shall`).
6. `tests/test_verifier_stress_mutations.py`
   - Tests the full `verify_answer()` pipeline against `StressTestItem` controlled perturbations (`numeric_mismatch`, `unit_mismatch`, `entity_mismatch`, `parameter_swap`, `condition_omission`, `modality_mismatch`, `negation_mismatch`, `version_mismatch`).

### Existing Files to Modify
1. `research/verification/schemas.py`
   - Add `ClaimAttributeSpan` / `ExtractedAttributes`, extend `DeterministicCheckResult` with `condition_consistent: bool = True`, `modality_consistent: bool = True`, and `attribute_comparison: Dict[str, Any]`.
2. `research/verification/entity_check.py`
   - Extend `_ENTITY_PATTERNS` to cover L2/L3 protocol entities, Rel-18 entities (`NCR-MT`, `NCR-Fwd`, `SL PRS`, `LTM`, `MCCH`, `MTCH`, `MRB`, `SDAP`, `DCI format \d_\d`, `SCI format \d-[A-Z]`, `SIB\d+`, state variables `TX_NEXT`/`RX_NEXT`/`RX_DELIV`), and camelCase/hyphenated 3GPP IE names (`[a-z][a-zA-Z0-9]*-[A-Za-z0-9-]+`). Check parameter/IE binding consistency alongside entity consistency.
3. `research/verification/version_check.py`
   - Emit `"version_conflict_evidence"` in `flags` when `multi_release_evidence` is `True` (aligning with `abstention.py::_CRITICAL_FAILURE_TAGS`).
4. `research/verification/deterministic_checks.py`
   - Wire `check_condition_consistency` and `check_modality_consistency` into `run_deterministic_checks_for_claim`.
5. `research/verification/abstention.py`
   - Add `"condition_mismatch"`, `"condition_omitted"`, and `"modality_mismatch"` to failure evaluation (treating `modality_mismatch` and `condition_mismatch` as `_CRITICAL_FAILURE_TAGS`).
6. `research/evaluation/run_experiments.py`
   - Update `GoldClaimSupport` alignment in `_eval_e0_record` and `_eval_verification_config` from `.SUPPORTED` only to accept `GoldClaimSupport.ENTAILED` (plus legacy `"supported"` compatibility for `dev_pilot.jsonl`) so `Q-001`–`Q-060` evaluate cleanly.
7. `tests/test_deterministic_checks.py` & `tests/test_abstention.py`
   - Add assertions covering `version_conflict_evidence` emission, IE/parameter swaps, and modality/condition policy behavior.

### Explicitly Untouched Files
- `existing_application/**` (preserve original baseline completely).
- `research/data/questions/natural_questions_batch20.jsonl` & `natural_questions_batch30.jsonl` (keep `calibration` and `test` splits frozen and untouched during verifier implementation).

---

## 3. Dependencies & Hardware Compatibility

- **Verified Machine Environment:** macOS (`arm64`, Apple Silicon M4), `16.0 GB` unified memory, Python `3.13.5`.
- **Existing Pinned Dependencies (`requirements.txt`):**
  - `torch==2.10.0` (MPS backend available)
  - `transformers==5.27.1`
  - `sentencepiece==0.2.3`, `protobuf==6.33.4`, `safetensors==0.8.0`, `huggingface-hub==2.8.0`
  - `pydantic==2.13.4`, `numpy==2.5.5`, `scipy==1.17.0`, `scikit-learn==1.8.0`, `pytest==8.3.4`
- **New Dependencies Required:** **None.** Every module in this plan uses pure Python, regex/deterministic parsing, Pydantic, and already-pinned Hugging Face `transformers` + PyTorch packages.

---

## 4. Local NLI Model Selection

| Role | Model Checkpoint | Size / Params | License | Local Cache Status | Usage Rule |
|---|---|---|---|---|---|
| **Primary Verifier** | `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli` | ~184M params | MIT | Already cached in `~/.cache/huggingface/hub/` | Default `DEFAULT_NLI_MODEL` in `nli_verifier.py` via MPS/CPU. Scores premise = mapped chunk text, hypothesis = claim text. |
| **Fast Ablation (Optional)** | `cross-encoder/nli-deberta-v3-small` | ~44M params | Apache-2.0 | Download only if latency ablation needed | Latency vs. accuracy check on `dev` only if `base` exceeds latency budget. |
| **Strict Calibration Rule** | — | — | — | — | Raw NLI softmax outputs (`scores`) are **never** treated as calibrated probabilities without post-hoc fitting strictly on the `20`-item `calibration` split *after* all verifier rules are frozen. |

---

## 5. Development & Evaluation Protocol (Leakage Prevention)

1. **Stage A (Unit & Module Development):** Develop `attribute_extractor.py`, `condition_check.py`, `modality_check.py`, and updates to `entity_check.py` / `version_check.py` / `abstention.py` using synthetic unit tests + `dev` (`Q-001`–`Q-010`, plus `dev_pilot.jsonl` if needed for smoke runs).
2. **Stage B (Calibration Freeze):** Once verifier code is frozen and all unit tests pass, freeze generated outputs on `calibration` (`Q-011`–`Q-020`, `Q-031`–`Q-040`) and tune only scalar thresholds (`min_supported_ratio`, NLI score threshold if swept) or optional Platt/temperature scaling on `calibration`.
3. **Stage C (Single-Shot Held-Out Test Run):** Run `E0`–`E3` once on `test` (`Q-021`–`Q-030`, `Q-041`–`Q-060`) and report metrics separately from `StressTestItem` synthetic suites.
