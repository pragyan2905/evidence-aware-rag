# Recheck Effect Analysis (`V3_base` vs `V3_cal_C12`)

- **Question-level changes:** `2` / `40` questions.
- **Claim-level acceptance changes:** `2` / `62` claims.
- **Mean latency:** `V3_base = 732.73 ms` vs `V3_cal_C12 = 1660.57 ms` (`+927.84 ms`).

## Query-Level Changes
| QID | `V3_base` Outcome | `V3_cal_C12` Outcome | `V3_base` Retained | `V3_cal_C12` Retained |
|---|---|---|---|---|
| `FTST-006` | `incorrect_answer_unanswerable` | `correct_abstention` | `['C1']` | `[]` |
| `FTST-013` | `false_abstention` | `full_answer_correct` | `[]` | `['C1']` |

## Claim-Level Flips (explaining identical aggregate confusion matrix `12/0/46/4`)
| QID | Claim | Gold Supported | `V3_base` Accepted | `V3_cal_C12` Accepted | `V3_base` Rule | `V3_cal_C12` Rule |
|---|---|---|---|---|---|---|
| `FTST-006` | `C1` | `True` | `True` | `False` | `T10_all_applicable_safeguards_matched` | `T7_nli_contradiction` |
| `FTST-013` | `C1` | `True` | `False` | `True` | `T11_insufficient_evidence` | `T9_nli_verified_support` |
