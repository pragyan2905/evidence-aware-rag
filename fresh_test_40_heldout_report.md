# Fresh Held-Out Test (`FTST-001`–`FTST-040`, `n=40`) Final Frozen Evaluation Report

> **Experimental Integrity:** Executed once after locking single-reviewer (`pragyan`), AI-assisted human-verified annotations (`legacy_v2`: `70` claims, `v3.0`: `62` claims) and joint-coverage mappings (`67` gold entries each). Fail-closed `verify_heldout_pre_execution_integrity` passed both pre-run and post-run. All frozen hashes remain unchanged (`FROZEN_V2_SHA256: 8ab8267d...`, `FROZEN_V3_CORE_10_SHA256: 7798c279...`, `FROZEN_V3_EVAL_SHA256: 7f479991...`, `FROZEN_C12_POLICY_SHA256: c2ec2ca7...`). Unfavorable results are reported honestly without post-hoc modification.

---

## 1. Locked Annotations & Provenance

- **Benchmark (`n=40`, `67` gold claims, `34` answerable / `6` insufficient-evidence):** `research/data/questions/fresh_test_40_verified.jsonl` (`sha256: 47c4854edaa01f3d1c1ac4311e8bc5ef50eabcc06de2f343ebe5caec4b0bdf72`).
- **Cached Generations (`constrained_v3`, `gemini-3.5-flash-lite`):** `research/results/raw/fresh_test_40_generations.jsonl` (`sha256: c0775f70eb5ff9e072f2e5d32ab73e55fc712e67210ef19dcf9494ead39edb9c`; retrieval mean `8,440.8 ms`, generation mean `4,873.5 ms`).
- **Verified Annotations & Joint Coverage (`annotation_status="verified"`, `annotated_by="pragyan"`):**
  - `legacy_v2`: `fresh_test_40_legacy_claim_audit_verified.jsonl` (`e7630b94...`, `70` claims) + `fresh_test_40_legacy_joint_coverage_verified.json` (`439c330e...`, `67` entries).
  - `v3.0`: `fresh_test_40_v3_claim_audit_verified.jsonl` (`f7cd3f25...`, `62` claims) + `fresh_test_40_v3_joint_coverage_verified.json` (`e47f2798...`, `67` entries).
  - Adjudication notes: `FTST-015 C3` retained as `factually_correct="unknown"` (bounded to indexed corpus `.txt` where math was stripped), with the suspected numerical error (`if A > 382` vs official `3824`) explicitly documented; `FTST-029` joint-coverage note wording corrected from `"32-bit"` to `"32 frequencies"`.

---

## 2. Primary Comparative Results (`n=40` Held-Out Questions)

| Config | Ext Ver | `risk_num/den` (`risk`) | `CP95_ub` | `full/incF/part/incP` | `cAbs / fAbs` | `useful_cov` | `strict_cov` | `Rej (n=6)` | `P / R / F1 / balAcc` | `oCit / aCit` | `microJC` | `fb` | Mean / Med / p95 Lat (ms) |
|---|---|---|---:|---|---|---:|---:|---:|---|---|---:|---:|---|
| `always_abstain` | — | `0/0 (undef)` | `undef` | `0 / 0 / 0 / 0` | `6 / 34` | `0.000` | `0.000` | `1.000` | — | — | — | `0` | `0.00` |
| `E0` (`always_answer`) | `legacy_v2` | `9/40 (0.2250)` | `0.3598` | `30 / 10 / 0 / 0` | `0 / 0` | `0.750` | `0.500` | `0.000` | `0.943 / 1.000 / 0.971 / 0.500` | `0.900 / 0.900` | `0.8358` | `0` | `0.22 / 0.19 / 0.39` |
| **`E1` (Det. only)** | `legacy_v2` | **`2/34 (0.0588)`** | **`0.1738`** | **`29 / 2 / 0 / 3`** | **`4 / 2`** | **`0.725`** | **`0.475`** | `0.667` | **`1.000 / 0.909 / 0.952 / 0.955`** | `0.900 / 1.000` | **`0.8209`** | `0` | `0.80 / 0.68 / 1.69` |
| `E2` (NLI only) | `legacy_v2` | `2/16 (0.1250)` | `0.3438` | `7 / 3 / 0 / 6` | `5 / 19` | `0.175` | `0.150` | `0.833` | `0.958 / 0.349 / 0.511 / 0.549` | `0.900 / 0.950` | `0.2239` | `0` | `1,605.65 / 1,419.04 / 2,927.85` |
| `E5_v2` (Frozen v2) | `legacy_v2` | `2/8 (0.2500)` | `0.5997` | `6 / 2 / 0 / 0` | `4 / 28` | `0.150` | `0.100` | `0.667` | `1.000 / 0.288 / 0.447 / 0.644` | `0.900 / 1.000` | `0.1194` | `0` | `1,377.43 / 1,181.86 / 3,167.68` |
| `NLI_policy` | `v3.0` | `0/6 (0.0000)` | `0.3930` | `2 / 2 / 2 / 0` | `6 / 28` | `0.100` | `0.075` | `1.000` | `1.000 / 0.103 / 0.188 / 0.552` | `0.871 / 1.000` | `0.0896` | `0` | `688.26 / 584.93 / 1,321.92` |
| `NLI_recheck` | `v3.0` | `0/11 (0.0000)` | `0.2384` | `4 / 3 / 3 / 1` | `6 / 23` | `0.175` | `0.150` | `1.000` | `1.000 / 0.190 / 0.319 / 0.595` | `0.871 / 1.000` | `0.1493` | `55` | `2,959.33 / 2,679.95 / 5,037.23` |
| `V3_base` (Ablation) | `v3.0` | `1/9 (0.1111)` | `0.4291` | `4 / 4 / 1 / 0` | `5 / 26` | `0.125` | `0.100` | `0.833` | `1.000 / 0.207 / 0.343 / 0.603` | `0.871 / 1.000` | `0.1493` | `0` | `732.73 / 606.50 / 1,306.29` |
| `V3_full` | `v3.0` | `0/9 (0.0000)` | `0.2831` | `5 / 3 / 1 / 0` | `6 / 25` | `0.150` | `0.125` | `1.000` | `1.000 / 0.207 / 0.343 / 0.603` | `0.871 / 1.000` | `0.1642` | `19` | `1,638.50 / 1,000.73 / 3,941.63` |
| **`V3_cal_C12` (Primary)** | **`v3.0`** | **`0/9 (0.0000)`** | **`0.2831`** | **`5 / 3 / 1 / 0`** | **`6 / 25`** | **`0.150`** | **`0.125`** | **`1.000`** | **`1.000 / 0.207 / 0.343 / 0.603`** | **`0.871 / 1.000`** | **`0.1642`** | **`18`** | **`1,660.57 / 965.40 / 4,300.05`** |

---

## 3. Paired Statistical Tests (`V3_cal_C12` vs Baselines & Ablations)

Clustered paired bootstrap (2,000 resamples grouped by `source_group` / `question_id`) and exact two-sided McNemar tests:

| Comparator `A` | Useful Coverage `diff (C12 - A)` [95% CI] (`McNemar p`) | Sys Reliability (Faithful OR Correct Abstain) `diff` [95% CI] (`McNemar p`) | Answerable Retention (`n=34`) `diff` (`McNemar p`) | Claim Acc (`v3.0`, `n=62`) `diff` [95% CI] (`McNemar p`) |
|---|---|---|---|---|
| `E0` | `-0.6000` `[-0.7500, -0.4500]` (`p=0.000000`) | `-0.4000` `[-0.6250, -0.1500]` (`p=0.005223`) | `-0.7353` (`p=0.000000`) | — |
| `E1` | `-0.5750` `[-0.7250, -0.4250]` (`p=0.000000`) | `-0.5250` `[-0.7000, -0.3250]` (`p=0.000049`) | `-0.6765` (`p=0.000002`) | — |
| `E2` | `-0.0250` `[-0.1500, +0.0750]` (`p=1.000000`) | `-0.1000` `[-0.2750, +0.0750]` (`p=0.387695`) | `-0.1765` (`p=0.145996`) | — |
| `E5_v2` | `+0.0000` `[-0.1250, +0.1250]` (`p=1.000000`) | `+0.1250` `[-0.0250, +0.3000]` (`p=0.226562`) | `+0.0882` (`p=0.507812`) | — |
| `NLI_policy` | `+0.0500` `[-0.0500, +0.1500]` (`p=0.625000`) | `+0.0750` `[-0.0250, +0.1750]` (`p=0.375000`) | `+0.0882` (`p=0.375000`) | `+0.0968` `[+0.0000, +0.2083]` (`p=0.070312`) |
| `NLI_recheck` | `-0.0250` `[-0.1250, +0.0500]` (`p=1.000000`) | `-0.0500` `[-0.1500, +0.0500]` (`p=0.625000`) | `-0.0588` (`p=0.625000`) | `+0.0161` `[-0.0536, +0.0833]` (`p=1.000000`) |
| `V3_base` | `+0.0250` `[+0.0000, +0.0750]` (`p=1.000000`) | `+0.0500` `[+0.0000, +0.1250]` (`p=0.500000`) | `+0.0294` (`p=1.000000`) | `+0.0000` `[-0.0476, +0.0476]` (`p=1.000000`) |
| `V3_full` | `+0.0000` `[+0.0000, +0.0000]` (`p=1.000000`) | `+0.0000` `[+0.0000, +0.0000]` (`p=1.000000`) | `+0.0000` (`p=1.000000`) | `+0.0000` `[+0.0000, +0.0000]` (`p=1.000000`) |

---

## 4. Honest Failure Analysis & Scientific Interpretation

1. **Calibration risk target met, but severe coverage collapse on held-out test:**
   - **`V3_cal_C12`** met `0%` (`0/9`, `CP95_ub = 0.2831`) empirical selective risk and `100%` (`6/6`) unanswerable rejection on held-out test, eliminating `V3_base`'s lone risk error (`FTST-006`) and rescuing `FTST-013` with `18` targeted rechecks (`1,660.6 ms` mean vs `1,103–2,959 ms` in `NLI_recheck`).
   - **HOWEVER**, `V3_cal_C12` falsely abstained on **`25/34` (`73.53%`)** answerable questions, dropping useful answer coverage from `75.0%` (`E0`) and `72.5%` (`E1`) down to **`15.0%` (`6/40`)** (`p < 1e-6`). Even `NLI_recheck` (`17.5%`) and `E2` (`17.5%`) suffered the same collapse.

2. **Root causes of the `46` false negatives out of `58` entailed `v3.0` claims in `V3_cal_C12`:**
   - **`T11_insufficient_evidence` (`28/46` = `60.9%`):** Zero-shot `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli` routinely assigns `< 0.20` entailment (`neutral > 0.80`) on dense 3GPP procedural/ASN.1 passages (`FTST-007 C2: 0.0067`, `014 C1: 0.0188`, `016 C2: 0.0048`, `022 C1: 0.0207`, `028 C1/C2: 0.026/0.005`, `035 C1/C2: 0.025/0.003`). Because `T10` requires **all** applicable deterministic safeguards to return `matched`, a single `condition` or `modality` `missing_evidence` blocks deterministic promotion whenever NLI falls below `0.50`.
   - **False `T7_nli_contradiction` (`8/46` = `17.4%`):** E.g. `FTST-003 C1`, `005 C1`, `006 C1`, `019 C1`, `026 C1`, `033 C1`, `034 C2/C3`.
   - **False deterministic vetoes (`5/46` = `10.9%`):**
     - `FTST-040 C2` (`T3_release_veto` despite `nli_entailment = 0.8402` triggered by `-r16` parameter `pdsch-HARQ-ACK-Codebook-secondaryPUCCHgroup-r16`),
     - `FTST-025 C2` (`T4_aligned_hard_contradiction_veto`: `polarity_reversal` on `"may assume"` + `"not expected"`),
     - `FTST-027 C1` (`T4`: `numeric:value_mismatch` on list header `"Source Layer 2 ID"`),
     - `FTST-020 C2` (`T5`: `modality:unsupported_strengthening`),
     - `FTST-021 C1` (`T5`: `condition:exception_omission` from cross-sentence exception split).
   - **`T11_extraction_uncertainty` (`4/46` = `8.7%`)** & **`T8` (`1/46`):** `FTST-002`, `004`, `023 C1`, `037 C1`, `018 C1`.

3. **Why `E1` (Deterministic guardrails without NLI) outperformed all NLI-gated systems on utility:**
   - Under strong `constrained_v3` grounded generation (`66/70` `legacy_v2` and `58/62` `v3.0` claims already entailed by retrieved text!), **`E1`** achieved **`72.5%` useful coverage** (`29/40` full correct + `4/6` correct abstention) with only **`2/34 (5.88%, CP95_ub = 0.1738)`** risk and `0.9545` claim balanced accuracy at `0.80 ms` per query.
   - This reveals a central domain-verification lesson for the paper: when base generation precision is high (`>93%`) and passages are structurally dense (`TS 38.xxx`), **requiring zero-shot NLI entailment `>= 0.50` across every claim induces severe over-abstention** unless NLI is domain-calibrated or safeguards can independently certify procedural clauses without brittle `missing_evidence` cascades. Meanwhile, `V3_cal_C12` succeeded cleanly on safety (`0%` risk, `100%` unanswerable rejection, catching `FTST-001` wrong-release attribution and `FTST-015 C3` ungrounded threshold `A > 382`).

---

## 5. Artifacts & Figures Generated

- Results JSON: `research/results/tables/fresh_test_40_heldout_results.json`
- Raw traces JSON: `research/results/raw/fresh_test_40_heldout_raw_traces.json`
- Figures (300 DPI):
  - `research/results/figures/fresh_test_40_risk_coverage.png`
  - `research/results/figures/fresh_test_40_metric_comparison.png`
  - `research/results/figures/fresh_test_40_category_breakdown.png`
  - `research/results/figures/fresh_test_40_latency_comparison.png`
