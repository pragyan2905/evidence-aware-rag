# Supplementary Statistical Validation Report (`EXPLORATORY`)

> **Status:** Exploratory post-hoc statistical validation performed strictly read-only over frozen benchmark annotations and existing `644` test-split prediction traces (`n=92` cases, `80` meaningful, `44` pairs, `11` clusters). Zero model inference, tuning, or relabeling performed.

## 1. Primary Paired Comparisons (`10,000` Cluster Bootstrap Reps, Exact Sign-Flip Test)

| Contrast | Metric | `A` | `B` | `Δ (A−B)` | 95% Cluster Bootstrap CI | CI ∋ 0? | Defined Cl. | Sign-Flip `p` | Holm `p` | Wilcoxon `p` |
|---|---|---:|---:|---:|---|---|---:|---:|---:|---:|
| MiniCheck+meta vs MiniCheck | `strict_bal_acc` | `0.6941` | `0.643` | `+0.0511` | `[+0.0000, +0.1171]` | `True` | `9` | `0.5` | `1.0` | `0.5` |
| DeBERTa+meta vs DeBERTa | `strict_bal_acc` | `0.536` | `0.5256` | `+0.0104` | `[+0.0000, +0.0349]` | `True` | `9` | `1.0` | `1.0` | `1.0` |
| V3_cal_C12 vs E1 (pairs) | `pair_acc_micro` | `0.3409` | `0.0455` | `+0.2955` | `[+0.0278, +0.5893]` | `False` | `9` | `0.1875` | `0.75` | `0.234375` |
| V3_cal_C12 vs MiniCheck+meta (pairs) | `pair_acc_micro` | `0.3409` | `0.2727` | `+0.0682` | `[-0.1842, +0.2703]` | `True` | `9` | `0.636719` | `1.0` | `0.746094` |

## 2. Leave-One-Dependency-Cluster-Out (LOCO) Sensitivity

| Contrast | Min `Δ` (drop cluster) | Median `Δ` | Max `Δ` (drop cluster) | Range | Same Sign (11/11)? |
|---|---|---:|---|---:|---|
| MiniCheck+meta vs MiniCheck | `+0.0227` (`ts38.321_cl6.1.3.16`) | `+0.0551` | `+0.0596` (`ts38.212_cl7.3.1.1.1`) | `0.0369` | `True` |
| DeBERTa+meta vs DeBERTa | `+0.0000` (`ts38.322_cl5.5`) | `+0.0114` | `+0.0122` (`ts38.323_cl5.16.2_cl6.3.16`) | `0.0122` | `False` |
| V3_cal_C12 vs E1 (pairs) | `+0.2000` (`ts38.323_cl5.11.2`) | `+0.2955` | `+0.3871` (`ts38.323_cl5.16.2_cl6.3.16`) | `0.1871` | `True` |
| V3_cal_C12 vs MiniCheck+meta (pairs) | `+0.0000` (`ts38.323_cl5.11.2`) | `+0.0645` | `+0.1316` (`ts38.322_cl5.5`) | `0.1316` | `False` |

## 3. Systems & Trivial Baselines (`n=92` Strict, `n=92` Ordinary, `n=80` Meaningful, `n=44` Pairs)

| System | Strict Bal Acc | Strict Macro-F1 | Ordinary Bal Acc | Meaningful Strict Bal Acc (`n=80`) | Pair Acc (`n=44`) |
|---|---:|---:|---:|---:|---:|
| `always_accept` | `0.5000` | `0.3429` | `0.5000` | `0.5000` | `0.0000` |
| `always_reject` | `0.5000` | `0.3235` | `0.5000` | `0.5000` | `0.0000` |
| `E1` | `0.4602` | `0.3566` | `0.4813` | `0.4533` | `0.0455` |
| `DeBERTa-MNLI` | `0.5256` | `0.5161` | `0.6250` | `0.5568` | `0.2727` |
| `DeBERTa-MNLI+meta` | `0.5360` | `0.5253` | `0.6333` | `0.5568` | `0.2727` |
| `MiniCheck-Flan-T5-Large` | `0.6430` | `0.6413` | `0.6427` | `0.6604` | `0.1818` |
| `MiniCheck-Flan-T5-Large+meta` | `0.6941` | `0.6944` | `0.6771` | `0.6907` | `0.2727` |
| `E5_v2` | `0.6108` | `0.5658` | `0.6104` | `0.6490` | `0.2500` |
| `V3_cal_C12` | `0.6231` | `0.6184` | `0.5854` | `0.6301` | `0.3409` |

## 4. Secondary Exploratory Contrasts (Holm-Bonferroni Adjusted Within Family)

| Contrast | Metric | `Δ (A−B)` | 95% Cluster Bootstrap CI | Sign-Flip `p` | Holm `p` |
|---|---|---:|---|---:|---:|
| MiniCheck+meta vs MiniCheck (pairs) | `pair_acc_micro` | `+0.0909` | `[+0.0000, +0.2609]` | `0.5` | `1.0` |
| DeBERTa+meta vs DeBERTa (pairs) | `pair_acc_micro` | `+0.0000` | `[+0.0000, +0.0000]` | `1.0` | `1.0` |
| MiniCheck+meta vs MiniCheck (ordinary) | `ordinary_bal_acc` | `+0.0344` | `[+0.0000, +0.1021]` | `0.5` | `1.0` |
| DeBERTa+meta vs DeBERTa (ordinary) | `ordinary_bal_acc` | `+0.0083` | `[+0.0000, +0.0307]` | `1.0` | `1.0` |
| MiniCheck+meta vs MiniCheck (meaningful) | `meaningful_strict_bal_acc` | `+0.0303` | `[+0.0000, +0.1000]` | `0.5` | `1.0` |
| DeBERTa+meta vs DeBERTa (meaningful) | `meaningful_strict_bal_acc` | `+0.0000` | `[+0.0000, +0.0000]` | `1.0` | `1.0` |
| V3_cal_C12 vs E1 (strict bal acc) | `strict_bal_acc` | `+0.1629` | `[+0.0058, +0.3006]` | `0.1875` | `1.0` |
| V3_cal_C12 vs MiniCheck+meta (strict bal acc) | `strict_bal_acc` | `-0.0710` | `[-0.2156, +0.0894]` | `0.757812` | `1.0` |

## 5. Assumptions, Small-Cluster Limitations & Blind Review Sheet

- **Cluster dependence:** Only `K=11` independent source-clause clusters exist in the test split; bootstrap percentile CIs can be narrow/unstable with small `K`.
- **Exact sign-flip test:** Evaluates all $2^{11}=2{,}048$ sign assignments of cluster-level differences (minimum two-sided $p=2/2048\approx 0.000977$); clusters missing a class or pairs are excluded from `n_clusters_defined`.
- **Multiple comparisons:** Holm-Bonferroni correction applied separately within the 4 primary contrasts and 8 secondary exploratory contrasts.
- **Independent blind review sheet:** Generated at `research/utility_study/reports/second_annotator_blind_review_sheet.md` and `research/utility_study/data/second_annotator_blind_review_sheet.csv` (`BLIND-001`–`BLIND-092`, all gold labels, mutation types, case IDs, and verifier predictions hidden; separate key stored at `research/utility_study/data/second_annotator_blind_key.json`).
