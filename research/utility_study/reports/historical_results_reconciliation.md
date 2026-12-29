# Historical Results Reconciliation (`FTST-001`–`FTST-040`, `n=40`)

> **Exact reconciliation with saved `fresh_test_40_heldout_results.json`:** `True` (`9/9` configurations matched identically).
> **Read-only audit:** Recomputed strictly from saved traces without regenerating answers or rerunning held-out inference.

## 1. Recomputed Summary Table

| Config | Ext Ver | Ans. | Useful | `L(E0, V)` | Risk `num/den` (`rate`) | `CP95_ub` | `full/part/incF/incP/cAbs/fAbs` | `TP/FP/FN/TN` | Supp Acc | Unsupp Det | FRR | Mean Lat (ms) |
|---|---|---:|---:|---:|---|---:|---|---|---:|---:|---:|---:|
| `E0` | `legacy_v2` | `40` | `30/40 (0.750)` | `0.0` | `9/40 (0.225)` | `0.3598` | `30/0/10/0/0/0` | `66/4/0/0` | `1.0000` | `0.0000` | `0.0000` | `0.22` |
| `E1` | `legacy_v2` | `34` | `29/40 (0.725)` | `0.033333` | `2/34 (0.058824)` | `0.1738` | `29/0/2/3/4/2` | `60/0/6/4` | `0.9091` | `1.0000` | `0.0909` | `0.8` |
| `E2` | `legacy_v2` | `16` | `7/40 (0.175)` | `0.766667` | `2/16 (0.125)` | `0.3438` | `7/0/3/6/5/19` | `23/1/43/3` | `0.3485` | `0.7500` | `0.6515` | `1605.65` |
| `E5_v2` | `legacy_v2` | `8` | `6/40 (0.150)` | `0.8` | `2/8 (0.25)` | `0.5997` | `6/0/2/0/4/28` | `19/0/47/4` | `0.2879` | `1.0000` | `0.7121` | `1377.43` |
| `NLI_policy` | `v3.0` | `6` | `4/40 (0.100)` | `0.0` | `0/6 (0.0)` | `0.393` | `2/2/2/0/6/28` | `6/0/52/4` | `0.1034` | `1.0000` | `0.8966` | `688.26` |
| `NLI_recheck` | `v3.0` | `11` | `7/40 (0.175)` | `0.0` | `0/11 (0.0)` | `0.2384` | `4/3/3/1/6/23` | `11/0/47/4` | `0.1897` | `1.0000` | `0.8103` | `2959.33` |
| `V3_base` | `v3.0` | `9` | `5/40 (0.125)` | `0.833333` | `1/9 (0.111111)` | `0.4291` | `4/1/4/0/5/26` | `12/0/46/4` | `0.2069` | `1.0000` | `0.7931` | `732.73` |
| `V3_full` | `v3.0` | `9` | `6/40 (0.150)` | `0.0` | `0/9 (0.0)` | `0.2831` | `5/1/3/0/6/25` | `12/0/46/4` | `0.2069` | `1.0000` | `0.7931` | `1638.5` |
| `V3_cal_C12` | `v3.0` | `9` | `6/40 (0.150)` | `0.8` | `0/9 (0.0)` | `0.2831` | `5/1/3/0/6/25` | `12/0/46/4` | `0.2069` | `1.0000` | `0.7931` | `1660.57` |

## 2. E0 → E1 Risk Discrepancy Reconciliation

Exact differing queries between `E0` (`risk=9/40`) and `E1` (`risk=2/34`): `9` questions.

| Question ID | Answerable | E0 Outcome | E1 Outcome | E1 Retained | E1 Reason |
|---|---|---|---|---|---|
| `FTST-001` | `False` | `incorrect_answer_unanswerable` | `correct_abstention` | `[]` | No claims passed verification (C1: version_claim_mismatch). |
| `FTST-003` | `False` | `incorrect_answer_unanswerable` | `correct_abstention` | `[]` | No claims passed verification (C1: citation_missing; C2: citation_missing). |
| `FTST-004` | `False` | `incorrect_answer_unanswerable` | `correct_abstention` | `[]` | No claims passed verification (C1: version_claim_mismatch). |
| `FTST-005` | `False` | `incorrect_answer_unanswerable` | `correct_abstention` | `[]` | No claims passed verification (C1: version_claim_mismatch). |
| `FTST-012` | `True` | `incorrect_full_answer` | `false_abstention` | `[]` | No claims passed verification (C1: version_claim_mismatch). |
| `FTST-015` | `True` | `incorrect_full_answer` | `incorrect_partial_answer` | `['C1', 'C2']` | Retained 2/3 supported claim(s); removed 1 (C3: numeric_ungrounded). |
| `FTST-023` | `True` | `incorrect_full_answer` | `incorrect_partial_answer` | `['C1']` | Retained 1/2 supported claim(s); removed 1 (C2: numeric_ungrounded). |
| `FTST-031` | `True` | `incorrect_full_answer` | `false_abstention` | `[]` | No claims passed verification (C1: entity_value_mismatch). |
| `FTST-040` | `True` | `full_answer_correct` | `incorrect_partial_answer` | `['C1']` | Retained 1/2 supported claim(s); removed 1 (C2: version_claim_mismatch). |

## 3. V3_cal_C12 False-Rejection Taxonomy Reconciliation (`n=46` rejected entailed claims)

- **Fusion-rule counts:** `{'T11_extraction_uncertainty': 4, 'T7_nli_contradiction': 8, 'T11_insufficient_evidence': 28, 'T8_procedural_condition_unconfirmed': 1, 'T5_aligned_strengthening_veto': 1, 'T5_aligned_information_loss_veto': 1, 'T4_aligned_hard_contradiction_veto': 2, 'T3_release_veto': 1}`
- **`T11_insufficient_evidence` with final entailment `< 0.20`:** **`27 / 28`**
- **`T7_nli_contradiction` whose final NLI label is NOT `contradiction` (neutral after recheck preserving cited contradiction):** **`5 / 8`**
- *Note on initial probabilities:* For claims where `recheck_triggered=True`, the saved `V3VerificationReport` stores the post-recheck `nli_label`/`nli_scores` rather than separate pre-recheck logits; those rows are explicitly flagged `unavailable_when_overwritten_by_recheck` in `false_rejection_taxonomy.csv`.
