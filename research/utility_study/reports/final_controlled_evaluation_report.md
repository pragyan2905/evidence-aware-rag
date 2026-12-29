# Final Controlled Technical Verification Evaluation Report (`n=92` Cases, `44` Pairs, `11` Clusters)

> **Lock Status:** `LOCKED_VERIFIED` | Verified by `pragyan` (`single_human_reviewer_approval_with_ai_assisted_evidence_audit`).
> **Locked Cases SHA-256:** `3480bd506be2e983036a0ce38ea3609dcdb97fbaf4d4d8a95d7648e04501be60`
> **Locked Pairs SHA-256:** `bb1e44d6f7fdc3470950b6581c17de01392c0df74eddf10f721e8b971da43140`
> **Metadata-Aware Config:** `metadata_aware_v1_frozen` (authentic TS, release, and verbatim corpus-verified clause headings only; original raw-evidence comparison preserved).
> **Scope Caveat:** Diagnostic controlled benchmark derived from earlier 3GPP source clauses (`11` independent test clusters), NOT a new blind natural RAG generation evaluation. Evidence-variant ablation (`G0`–`G3`) remains **deferred pending human review**.

## 1. Strict Technical Fidelity Results (`n=92`, `95%` Cluster Bootstrap CI)

| System | TP/FP/FN/TN | Bal Acc [95% CI] | Macro-F1 | Unsupp Rec | Supp Acc | MCC | AUROC | AUPRC | Mean Lat (ms) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| `E1` | `2/6/42/42` | `0.4602` `[0.3810, 0.5531]` | `0.3566` | `0.0455` | `0.8750` | `-0.141019` | `None` | `None` | `0.72` |
| `DeBERTa-MNLI` | `16/15/28/33` | `0.5256` `[0.4176, 0.6402]` | `0.5161` | `0.3636` | `0.6875` | `0.054042` | `0.60464` | `0.600828` | `101.22` |
| `DeBERTa-MNLI+meta` | `16/14/28/34` | `0.5360` `[0.4255, 0.6559]` | `0.5253` | `0.3636` | `0.7083` | `0.07669` | `0.651515` | `0.63777` | `103.81` |
| `MiniCheck-Flan-T5-Large` | `30/19/14/29` | `0.6430` `[0.5532, 0.7088]` | `0.6413` | `0.6818` | `0.6042` | `0.286324` | `0.672822` | `0.668912` | `612.31` |
| `MiniCheck-Flan-T5-Large+meta` | `29/13/15/35` | `0.6941` `[0.6218, 0.7415]` | `0.6944` | `0.6591` | `0.7292` | `0.389365` | `0.702178` | `0.730526` | `717.87` |
| `E5_v2` | `40/33/4/15` | `0.6108` `[0.5235, 0.7154]` | `0.5658` | `0.9091` | `0.3125` | `0.273439` | `None` | `None` | `133.04` |
| `V3_cal_C12` | `31/22/13/26` | `0.6231` `[0.5025, 0.7467]` | `0.6184` | `0.7045` | `0.5417` | `0.248878` | `None` | `None` | `75.53` |

### Supplementary: `E1 + STV_WARNING_ONLY` (Detection Flags Only — NOT Claim Rejection)
- Retained by `E1`: **`84`** cases.
- Warning-flag confusion on retained claims (strict unsupported = positive): `TP=5`, `FP=0`, `FN=37`, `TN=42` | `unsupported_recall=0.119` | `supported_without_warning=1.0` | `total_warning_latency=11.66 ms`.
- *Methodological note:* STV warnings are **detection flags** surfaced to reviewers/users, not automatic output rejection and not demonstrated improvements in end-user answer quality.

## 2. Ordinary Logical Entailment Results (`n=92`)

| System | TP/FP/FN/TN | Bal Acc [95% CI] | Macro-F1 | Unsupp Rec | Supp Acc |
|---|---|---|---:|---:|---:|
| `E1` | `2/6/30/54` | `0.4813` `[0.3988, 0.5762]` | `0.425` | `0.0625` | `0.9000` |
| `DeBERTa-MNLI` | `16/15/16/45` | `0.6250` `[0.4986, 0.7226]` | `0.6259` | `0.5000` | `0.7500` |
| `DeBERTa-MNLI+meta` | `16/14/16/46` | `0.6333` `[0.5043, 0.7342]` | `0.6351` | `0.5000` | `0.7667` |
| `MiniCheck-Flan-T5-Large` | `23/26/9/34` | `0.6427` `[0.5574, 0.7361]` | `0.614` | `0.7188` | `0.5667` |
| `MiniCheck-Flan-T5-Large+meta` | `22/20/10/40` | `0.6771` `[0.5893, 0.7659]` | `0.6609` | `0.6875` | `0.6667` |
| `E5_v2` | `30/43/2/17` | `0.6104` `[0.5418, 0.6989]` | `0.5009` | `0.9375` | `0.2833` |
| `V3_cal_C12` | `22/31/10/29` | `0.5854` `[0.4859, 0.7133]` | `0.5518` | `0.6875` | `0.4833` |

## 3. Meaningful-Paraphrase Subset (`strict`, excluding superficial paraphrases)

Evaluated on **`80` / `92`** cases.

| System | TP/FP/FN/TN | Bal Acc | Unsupp Rec | Supp Acc |
|---|---|---:|---:|---:|
| `E1` | `2/5/42/31` | `0.4533` | `0.0455` | `0.8611` |
| `DeBERTa-MNLI` | `16/9/28/27` | `0.5568` | `0.3636` | `0.7500` |
| `DeBERTa-MNLI+meta` | `16/9/28/27` | `0.5568` | `0.3636` | `0.7500` |
| `MiniCheck-Flan-T5-Large` | `30/13/14/23` | `0.6604` | `0.6818` | `0.6389` |
| `MiniCheck-Flan-T5-Large+meta` | `29/10/15/26` | `0.6907` | `0.6591` | `0.7222` |
| `E5_v2` | `40/22/4/14` | `0.6490` | `0.9091` | `0.3889` |
| `V3_cal_C12` | `31/16/13/20` | `0.6301` | `0.7045` | `0.5556` |

## 4. Strict Contrastive Pair Results (`n=44` Pairs)

| System | Dist. / Total | Both Acc | Both Rej | Reversed | Micro [95% CI] | Macro (by source) | Pairwise Rank |
|---|---:|---:|---:|---:|---|---:|---:|
| `E1` | `2/44` | `42` | `0` | `0` | `0.0455` `[0.0000, 0.1875]` | `0.1111` | `None` |
| `DeBERTa-MNLI` | `12/44` | `28` | `4` | `0` | `0.2727` `[0.1467, 0.4706]` | `0.3419` | `0.75` |
| `DeBERTa-MNLI+meta` | `12/44` | `28` | `4` | `0` | `0.2727` `[0.1467, 0.4706]` | `0.3419` | `0.7955` |
| `MiniCheck-Flan-T5-Large` | `8/44` | `14` | `22` | `0` | `0.1818` `[0.0580, 0.3514]` | `0.2222` | `0.5682` |
| `MiniCheck-Flan-T5-Large+meta` | `12/44` | `15` | `17` | `0` | `0.2727` `[0.1228, 0.4483]` | `0.3333` | `0.6364` |
| `E5_v2` | `11/44` | `3` | `29` | `1` | `0.2500` `[0.0357, 0.5455]` | `0.2901` | `None` |
| `V3_cal_C12` | `15/44` | `13` | `16` | `0` | `0.3409` `[0.1296, 0.6111]` | `0.4252` | `None` |

## 5. Paired McNemar Tests (Case-Level Strict Accuracy, Holm-Bonferroni Adjusted)

| System A | System B | `A_only` | `B_only` | Raw `p` | Holm `p` |
|---|---|---:|---:|---:|---:|
| `DeBERTa-MNLI` | `DeBERTa-MNLI+meta` | `1` | `2` | `1.0` | `1.0` |
| `MiniCheck-Flan-T5-Large` | `MiniCheck-Flan-T5-Large+meta` | `1` | `6` | `0.125` | `0.607245` |
| `DeBERTa-MNLI` | `MiniCheck-Flan-T5-Large` | `12` | `22` | `0.121449` | `0.607245` |
| `E1` | `V3_cal_C12` | `16` | `29` | `0.072454` | `0.434724` |
| `E5_v2` | `V3_cal_C12` | `9` | `11` | `0.823803` | `1.0` |
| `E1` | `DeBERTa-MNLI` | `10` | `15` | `0.424356` | `1.0` |
| `E1` | `MiniCheck-Flan-T5-Large` | `16` | `31` | `0.039986` | `0.279902` |

## 6. Mutation-Level Rejection Rates (%)

| Mutation (`n`) | `E1 (Det.)` | `DeBERTa (Raw)` | `DeBERTa (+Meta)` | `MiniCheck (Raw)` | `MiniCheck (+Meta)` | `E5_v2 (Frozen)` | `V3_cal_C12 (Frozen)` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `condition_omission` (`4`) | `0.0%` | `0.0%` | `0.0%` | `0.0%` | `0.0%` | `50.0%` | `0.0%` |
| `else_branch_swap` (`4`) | `0.0%` | `25.0%` | `25.0%` | `100.0%` | `75.0%` | `100.0%` | `50.0%` |
| `entity_mismatch` (`4`) | `0.0%` | `100.0%` | `75.0%` | `100.0%` | `100.0%` | `100.0%` | `75.0%` |
| `inequality_direction_mismatch` (`3`) | `0.0%` | `0.0%` | `0.0%` | `100.0%` | `100.0%` | `100.0%` | `66.7%` |
| `modality_mismatch` (`4`) | `0.0%` | `25.0%` | `25.0%` | `0.0%` | `0.0%` | `100.0%` | `100.0%` |
| `modality_weakening` (`8`) | `0.0%` | `0.0%` | `0.0%` | `37.5%` | `37.5%` | `75.0%` | `75.0%` |
| `negation_mismatch` (`8`) | `0.0%` | `75.0%` | `75.0%` | `100.0%` | `100.0%` | `100.0%` | `100.0%` |
| `none` (`28`) | `17.9%` | `32.1%` | `32.1%` | `35.7%` | `25.0%` | `71.4%` | `50.0%` |
| `numeric_mismatch` (`1`) | `100.0%` | `100.0%` | `100.0%` | `100.0%` | `100.0%` | `100.0%` | `100.0%` |
| `paraphrase` (`20`) | `5.0%` | `30.0%` | `25.0%` | `45.0%` | `30.0%` | `65.0%` | `40.0%` |
| `range_boundary_mismatch` (`3`) | `0.0%` | `0.0%` | `0.0%` | `100.0%` | `100.0%` | `100.0%` | `66.7%` |
| `release_mismatch` (`4`) | `0.0%` | `50.0%` | `75.0%` | `100.0%` | `100.0%` | `100.0%` | `50.0%` |
| `unit_mismatch` (`1`) | `100.0%` | `100.0%` | `100.0%` | `0.0%` | `0.0%` | `100.0%` | `100.0%` |
