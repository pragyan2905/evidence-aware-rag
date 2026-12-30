# Supplementary Statistical Validation Report (`EXPLORATORY`)

> **Status:** Exploratory post-hoc statistical validation performed strictly read-only over frozen benchmark annotations and existing `644` test-split prediction traces (`n=92` cases, `80` meaningful, `44` pairs, `11` clusters). Zero model inference, tuning, or relabeling performed.

## 1. Primary Paired Comparisons — Exact Pooled Cluster-Swap Test (`K=11`, `2^11 = 2,048` Swaps)

Effect size `Δ (A−B)` and primary exact permutation test evaluate the **same pooled metric** across all `11` clusters.

| Contrast | Metric | `A` | `B` | `Δ (A−B)` | Pooled Swap `p` (`ext/2048`) | Holm `p` | `K_eff` (`pred_dis.`) | Min `p_eff` | 95% Cluster Boot CI (Supp.) |
|---|---|---:|---:|---:|---|---:|---|---:|---|
| MiniCheck+meta vs MiniCheck | `strict_bal_acc` | `0.6941` | `0.643` | `+0.0511` | `0.250000` (`512/2048`) | `0.7500` | `3` (`3`) | `0.2500` | `[+0.0000, +0.1171]` |
| DeBERTa+meta vs DeBERTa | `strict_bal_acc` | `0.536` | `0.5256` | `+0.0104` | `1.000000` (`2048/2048`) | `1.0000` | `1` (`1`) | `1.0000` | `[+0.0000, +0.0349]` |
| V3_cal_C12 vs E1 (pairs) | `pair_acc_micro` | `0.3409` | `0.0455` | `+0.2955` | `0.109375` (`224/2048`) | `0.4375` | `7` (`10`) | `0.0156` | `[+0.0278, +0.5893]` |
| V3_cal_C12 vs MiniCheck+meta (pairs) | `pair_acc_micro` | `0.3409` | `0.2727` | `+0.0682` | `0.695312` (`1424/2048`) | `1.0000` | `9` (`11`) | `0.0039` | `[-0.1842, +0.2703]` |

### Secondary Sensitivity: Equally Weighted Per-Cluster Mean Test (Not Pooled Estimand)

| Contrast | Defined Cl. | Mean Cluster `Δ` | Sign-Flip `p` | Holm `p` | Wilcoxon `p` |
|---|---:|---:|---:|---:|---:|
| MiniCheck+meta vs MiniCheck | `9` | `0.0519` | `0.5` | `1.0` | `0.5` |
| DeBERTa+meta vs DeBERTa | `9` | `0.0139` | `1.0` | `1.0` | `1.0` |
| V3_cal_C12 vs E1 (pairs) | `9` | `0.3141` | `0.1875` | `0.75` | `0.234375` |
| V3_cal_C12 vs MiniCheck+meta (pairs) | `9` | `0.0919` | `0.636719` | `1.0` | `0.746094` |

## 2. Leave-One-Dependency-Cluster-Out (LOCO) Sensitivity (Supplementary)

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

## 4. Secondary Exploratory Contrasts — Exact Pooled Cluster-Swap Test (Holm Family: 8)

| Contrast | Metric | `Δ (A−B)` | Pooled Swap `p` | Holm `p` | `K_eff` (`pred_dis.`) | Min `p_eff` | 95% Boot CI (Supp.) |
|---|---|---:|---:|---:|---|---:|---|
| MiniCheck+meta vs MiniCheck (pairs) | `pair_acc_micro` | `+0.0909` | `0.500000` | `1.0000` | `2` (`3`) | `0.5000` | `[+0.0000, +0.2609]` |
| DeBERTa+meta vs DeBERTa (pairs) | `pair_acc_micro` | `+0.0000` | `1.000000` | `1.0000` | `0` (`1`) | `1.0000` | `[+0.0000, +0.0000]` |
| MiniCheck+meta vs MiniCheck (ordinary) | `ordinary_bal_acc` | `+0.0344` | `0.250000` | `1.0000` | `3` (`3`) | `0.2500` | `[+0.0000, +0.1021]` |
| DeBERTa+meta vs DeBERTa (ordinary) | `ordinary_bal_acc` | `+0.0083` | `1.000000` | `1.0000` | `1` (`1`) | `1.0000` | `[+0.0000, +0.0307]` |
| MiniCheck+meta vs MiniCheck (meaningful) | `meaningful_strict_bal_acc` | `+0.0303` | `0.500000` | `1.0000` | `2` (`3`) | `0.5000` | `[+0.0000, +0.1000]` |
| DeBERTa+meta vs DeBERTa (meaningful) | `meaningful_strict_bal_acc` | `+0.0000` | `1.000000` | `1.0000` | `0` (`1`) | `1.0000` | `[+0.0000, +0.0000]` |
| V3_cal_C12 vs E1 (strict bal acc) | `strict_bal_acc` | `+0.1629` | `0.226562` | `1.0000` | `10` (`10`) | `0.0020` | `[+0.0058, +0.3006]` |
| V3_cal_C12 vs MiniCheck+meta (strict bal acc) | `strict_bal_acc` | `-0.0710` | `0.450195` | `1.0000` | `11` (`11`) | `0.0010` | `[-0.2156, +0.0894]` |

## 5. Assumptions, Effective Resolution & CI/Permutation Disagreement

- **Cluster-level exchangeability:** Under $H_0$, predictions from System A and System B are exchangeable as intact blocks within each of the `11` dependency clusters.
- **`K_eff` definition & resolution:** `K_eff` (`k_eff_metric_nonzero`) counts only clusters whose individual swap produces a **non-zero contribution to the pooled metric difference**—distinguished from `k_pred_disagreement` (clusters with any claim-level prediction difference, which may cancel inside the pooled metric). The effective minimum two-sided permutation $p$-value is $2 / 2^{K_{\text{eff}}}$ (e.g., `0.2500` for `MiniCheck+meta vs MiniCheck` with `K_eff=3`, `1.0000` for `DeBERTa+meta vs DeBERTa` with `K_eff=1`).
- **Multiple comparisons:** Holm-Bonferroni correction is applied separately within the `4` primary contrasts and `8` secondary exploratory contrasts.
- **Bootstrap CI vs. permutation test (`V3_cal_C12 vs E1`, pairs):** The 10,000-resample cluster-bootstrap percentile 95% CI `[+0.0278, +0.5893]` excludes zero while the exact pooled cluster-swap permutation test gives `p=0.109375` (`Holm p=0.4375`). Percentile bootstrap CIs and finite-sample randomization tests test slightly different constructs and can diverge when `K` is small; this report treats the bootstrap CI strictly as supplementary descriptive uncertainty without asserting that bootstrap undercoverage has been established.
- **Independent blind review sheet:** Generated at `research/utility_study/reports/second_annotator_blind_review_sheet.md` and `research/utility_study/data/second_annotator_blind_review_sheet.csv` (`BLIND-001`–`BLIND-092`, all gold labels, mutation types, case IDs, and verifier predictions hidden; separate key stored at `research/utility_study/data/second_annotator_blind_key.json`).
