# Fresh Calibration Results, Pre-Registered `C12` Freeze & Flagged-Case Audit (`n=20`)

> **Experimental Integrity:** Frozen v2 (`8ab8267d4ef6550eac6f6e70a595c51d6e733dff20eb5c6d856a6da9bd594b14`), frozen v3 (`ab8a18e`), and all `40` held-out test questions (`fresh_test_40_draft.jsonl`) were **not touched**. Zero post-calibration tuning or methodology rewrites performed.

---

## 1. Imported Annotations, Provenance & Narrow `FCAL-018` Archive

- **Archived pre-FCAL-018 benchmark:** `research/results/raw/fresh_calibration_20_verified_pre_fcal018_archive.jsonl` (`sha256: 843f6ab8bae9b15f10edf252dc119389658d11bd9b886a24d2a5ef2ae79a2906`).
- **Updated calibration benchmark (narrow `FCAL-018` gold-only fix):** `research/data/questions/fresh_calibration_20_verified.jsonl` (`sha256: 29383900d3cd463185f7d898086e4a698375ea5de83b77177fcf24c71404bc1e`). Cached `constrained_v3` generations unchanged (`a04df34d842be42048f54788a868b9bb1e40597cadef0cb911e1b06cfeb6cd9b`).
- **Verified human annotations (single-reviewer `pragyan` + AI-assisted blind proposal import from `fresh_calibration_reviewed_proposals.zip`):**
  - `legacy_v2` (`46` claims): `fresh_calibration_legacy_claim_audit_verified.jsonl` (`b8f432c55a68b015...`) + `fresh_calibration_legacy_joint_coverage_verified.json` (`1daa36635b52be1c...`).
  - `v3.0` (`39` claims): `fresh_calibration_v3_claim_audit_verified.jsonl` (`5bcd45d30df97158...`) + `fresh_calibration_v3_joint_coverage_verified.json` (`bbf02eca2db928aa...`).
  - Validated `85/85` claim hashes, span offsets, extraction versions, and `72/72` joint entries (`0` mismatches).

---

## 2. Pre-Registered `C01`–`C12` Calibration Sweep (`fresh_calibration_c01_c12_results.json`)

Executed with deterministic pair caching (`1,117` hits / `101` misses):

| Grid | `risk_num/den` (`risk`) | `CP95_ub` | `full/part` | `useful_cov` | `strict_cov` | `P` | `R` | `F1` | `balAcc` | `microJC` | `fb` | Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `C01` | `1/12 (0.0833)` | `0.3387` | `7 / 2` | `0.45` | `0.40` | `1.000` | `0.444` | `0.615` | `0.722` | `0.4444` | `13` | Feasible; loses tie-break #3 (`fb=13 > 12`) |
| `C02` | `1/11 (0.0909)` | `0.3644` | `6 / 2` | `0.40` | `0.35` | `1.000` | `0.417` | `0.588` | `0.708` | `0.4167` | `14` | Pre-cal dev default |
| `C03` | `0/10 (0.0000)` | `0.2589` | `6 / 2` | `0.40` | `0.35` | `1.000` | `0.389` | `0.560` | `0.694` | `0.4167` | `14` | Lowest risk; lower coverage |
| `C04` | `2/14 (0.1429)` | `0.3854` | `6 / 2` | `0.40` | `0.35` | `1.000` | `0.500` | `0.667` | `0.750` | `0.4444` | `36` | **Infeasible** (`risk > 0.10`), unbounded recheck |
| `C05` | `2/12 (0.1667)` | `0.4381` | `5 / 2` | `0.35` | `0.30` | `1.000` | `0.444` | `0.615` | `0.722` | `0.4167` | `36` | **Infeasible** (`risk > 0.10`), unbounded recheck |
| `C06` | `1/11 (0.0909)` | `0.3644` | `5 / 2` | `0.35` | `0.30` | `1.000` | `0.417` | `0.588` | `0.708` | `0.4167` | `36` | High fallback cost, lower coverage |
| `C07` | `1/11 (0.0909)` | `0.3644` | `6 / 1` | `0.35` | `0.30` | `1.000` | `0.417` | `0.588` | `0.708` | `0.4167` | `14` | Tighter req overlap reduced partial cov |
| `C08` | `1/11 (0.0909)` | `0.3644` | `6 / 2` | `0.40` | `0.35` | `1.000` | `0.417` | `0.588` | `0.708` | `0.4167` | `13` | `band=0.15` |
| `C09` | `1/11 (0.0909)` | `0.3644` | `7 / 2` | `0.45` | `0.40` | `1.000` | `0.444` | `0.615` | `0.722` | `0.4444` | `12` | Tied top; loses tie-break #4 (`band=0.20`) |
| `C10` | `1/11 (0.0909)` | `0.3644` | `6 / 2` | `0.40` | `0.35` | `1.000` | `0.417` | `0.588` | `0.708` | `0.4167` | `14` | `max_win=2` |
| `C11` | `1/11 (0.0909)` | `0.3644` | `6 / 2` | `0.40` | `0.35` | `1.000` | `0.417` | `0.588` | `0.708` | `0.4167` | `14` | `max_win=3` |
| **`C12`** | **`1/11 (0.0909)`** | **`0.3644`** | **`7 / 2`** | **`0.45`** | **`0.40`** | **`1.000`** | **`0.444`** | **`0.615`** | **`0.722`** | **`0.4444`** | **`12`** | **SELECTED & FROZEN (`c2ec2ca7...`)** |

- **Frozen Winning Operating Point (`C12`):** `research/results/tables/fresh_calibration_frozen_v3_policy.json` (`policy_sha256: c2ec2ca745ae4efb5e7b2ff6ce8ec92ddcbad3a1c3296460df0cd7a4bed1244b`; `nli_ent=0.50`, `nli_con=0.60`, `req_ov=0.25/0.12`, `recheck_margin_band=0.25`, `max_win=4`, `fb_soft=False`, `fb_unc=False`).

---

## 3. Uncached Calibration Baseline & Ablation Comparison (`fresh_calibration_baseline_comparison.json`)

| Config | Ext Ver | `risk_num/den` (`risk`) | `CP95_ub` | `full/part/abs` | `useful_cov` | `strict_cov` | `P / R / F1 / balAcc` | `oCit / aCit / uMatch` | `microJC` | `fb` | Mean Uncached Lat (ms) |
|---|---|---|---:|---:|---:|---:|---|---|---:|---:|---:|
| `E0` | `legacy_v2` | `5/20 (0.2500)` | `0.456` | `15/0/0` | `0.75` | `0.55` | `0.935 / 1.000 / 0.966 / 0.500` | `0.891 / 0.891 / 0.891` | `0.8333` | `0` | `0.29` |
| `E1` | `legacy_v2` | `4/19 (0.2105)` | `0.419` | `14/0/1` | `0.70` | `0.50` | `0.932 / 0.954 / 0.943 / 0.477` | `0.891 / 0.930 / 0.891` | `0.8056` | `0` | `1.02` |
| `E2` | `legacy_v2` | `2/11 (0.1818)` | `0.470` | `5/0/9` | `0.25` | `0.25` | `1.000 / 0.535 / 0.697 / 0.767` | `0.891 / 1.000 / 0.891` | `0.3611` | `0` | `2,479.06` |
| `E5_v2` | `legacy_v2` | `1/7 (0.1429)` | `0.521` | `6/0/13` | `0.30` | `0.25` | `1.000 / 0.558 / 0.716 / 0.779` | `0.891 / 1.000 / 0.891` | `0.2778` | `0` | `1,449.65` |
| `NLI_policy` | `v3.0` | `0/3 (0.0000)` | `0.632` | `3/0/17` | `0.15` | `0.10` | `1.000 / 0.111 / 0.200 / 0.556` | `0.846 / 1.000 / 0.897` | `0.1667` | `0` | `960.06` |
| `NLI_recheck` | `v3.0` | `2/9 (0.2222)` | `0.550` | `3/2/11` | `0.25` | `0.20` | `1.000 / 0.306 / 0.468 / 0.653` | `0.846 / 1.000 / 0.949` | `0.2778` | `33` | `3,764.61` |
| `V3_base` | `v3.0` | `0/10 (0.0000)` | `0.259` | `7/2/10` | `0.45` | `0.40` | `1.000 / 0.417 / 0.588 / 0.708` | `0.846 / 1.000 / 0.897` | `0.4444` | `0` | `1,103.48` |
| `V3_full` | `v3.0` | `1/11 (0.0909)` | `0.364` | `6/2/9` | `0.40` | `0.35` | `1.000 / 0.417 / 0.588 / 0.708` | `0.846 / 1.000 / 0.949` | `0.4167` | `14` | `2,525.14` |
| **`V3_cal_C12`** | **`v3.0`** | **`1/11 (0.0909)`** | **`0.364`** | **`7/2/9`** | **`0.45`** | **`0.40`** | **`1.000 / 0.444 / 0.615 / 0.722`** | **`0.846 / 1.000 / 0.949`** | **`0.4444`** | **`12`** | **`2,271.77`** |

---

## 4. Evaluator Audit on Flagged Cases & Honest Limitations

1. **`FCAL-001`–`003` Textual Insufficiency Disclosures vs Structural Abstention:**
   - All `20` cached `is_abstained_in_e0` flags are `False`, yet `constrained_v3` wrote explicit insufficiency disclosures on `FCAL-001` (scoped to Rel-18), `FCAL-002`, and `FCAL-003`.
   - Frozen `evaluate_v3_reports()` scores abstention strictly by **verifier `decision == ABSTAIN`**, NOT textual refusal phrases in prose. Consequently:
     - `E0` receives `0/3` structural `correct_abstention` (`3` counted toward `risk=5/20`) even though the generated prose stated Rel-17 absence on `FCAL-002` and `FCAL-003`.
     - `V3_cal_C12` **correctly abstained** on `FCAL-001` and `FCAL-002`, and **solely** accepted the valid textual refusal sentence on `FCAL-003` (`T9_nli_verified_support`) — accounting for the **entire `1/11 (0.0909)` empirical risk** of `V3_cal_C12`!
2. **Dependency-Sensitive Claims (`FCAL-011`, `014`, `017`, `019`):**
   - `FCAL-011`: `C2` (SIB1) passed `T10` while `C1` (MIB `80 ms`) and `C3` (SSB exception) failed `T7_nli_contradiction`. Because `C1` missed `R1` overlap without `"SIB1"`, `C2` alone satisfied `R1`+`R2` structurally and `V3_cal_C12` emitted `decision="answer"` with `['C2']` (correctly scored `incorrect_full_answer` since MIB gold `C1` was missing, though `0` risk since `C2` is faithful).
   - `FCAL-014` & `FCAL-017` & `FCAL-018`: `V3_cal_C12` retained `['C1','C2']` (`FCAL-014`), `['C1']` covering all 3 UM RLC actions (`FCAL-017`), and `['C1']` (`FCAL-018`) — all 3 earned full joint completeness credit!
   - `FCAL-019`: `v3.0` `C1` is a `header` frame (`depends_on` link preserved by `C2`/`C3`); under `V3_cal_C12` all 3 claims rejected so `FCAL-019` abstained safely. As a minor pre-registered evaluator limitation, `FCAL-019 C1` (`header`) is included in the claim-level TN count without silent metric changes.
3. **Class Imbalance & Bound Width:** Only `3/46` (`legacy`) and `3/39` (`v3`) generated claims are non-entailed; one-sided 95% Clopper–Pearson upper bound at `1/11` is **`0.3644`** (so `≤0.10` is strictly an empirical calibration target, **not** a statistical guarantee). Notice `V3_base` (`0/10 = 0.000`, `CP95 = 0.259`, `lat = 1,103.5 ms`) achieved identical `0.45` useful coverage with lower latency on this 20-question calibration set — both `V3_base` and frozen `V3_cal_C12` remain in the pre-registered held-out ablation ladder!

- **`V3_base` vs `C12` Equivalence Note (`19/20` Calibration Questions):** Verified directly against `research/results/raw/fresh_calibration_c12_vs_baselines_traces.json` that **`V3_base` (`872e1cc7...`) and frozen `C12` (`c2ec2ca7...`) produce identical `decision` and identical `retained_claim_ids` on `19/20` calibration questions** (`FCAL-001`–`002`, `FCAL-004`–`020`). The **sole difference** is **`FCAL-003`** (`expected_behavior="abstain"`), where `V3_base` abstained (`extraction_uncertainty / T11`) while `C12` ran recheck and accepted the faithful Rel-17 absence disclosure (`verified_support / T9`). Both `C12` (primary calibrated configuration) and `V3_base` (separately reported ablation) remain preserved unmodified for held-out evaluation.
