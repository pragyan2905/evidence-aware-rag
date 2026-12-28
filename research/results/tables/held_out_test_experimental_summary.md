# Final Frozen Held-Out Test Evaluation Summary (`n=30`, `126` Claims, `64` Gold Claims)

> **Experimental Integrity:** Executed ONCE with the frozen v2 verifier (`verifier_code_sha256: 8ab8267d4ef6550eac6f6e70a595c51d6e733dff20eb5c6d856a6da9bd594b14`), frozen operating point (`min_supported_ratio=1.0`, `abstain_on_critical_failure=True`), locked `test` questions (`5d5fa8c`), cached `gemini-3.5-flash-lite` `E0` generations (`test_e0_generations.jsonl`), verified `126` blind claim annotations (`39c0f5d4...`), and verified `64`-entry joint gold-claim coverage mapping (`c967fcd1...`). Controlled stress-test evaluation is kept strictly separate.
>
> **Environment & Overhead:** `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli` (offline local cache), load+warmup `1,770.27 ms`, total runtime `324.93 s`, peak RSS `1,816.95 MB`.

---

## 1. Main Comparative Table (`E0`–`E5` & `E4_unscoped`)

| Config | Full / Part / Abst | Cov | Sel Risk | Unans Rej | Claim P / R / F1 | BalAcc / MacroF1 | Factual Agree (`unk=21`) | InCit / AccCit | Strict Comp | Joint Comp (Micro / Macro) | Lat mean/med/p95 (ms) | AURC (`span`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `E0_baseline` | `30 / 0 / 0` | `1.0000` | `0.4333` | `0.0000` (`0/4`) | `0.7381 / 1.0000 / 0.8493` | `0.5000 / None` | `0.9333` | `0.6349 / 0.6349` | `0.3937` | `0.5938 (38/64) / 0.5889` | `0.0 / 0.0 / 0.1` | `None` |
| `E1_guardrails` | `19 / 0 / 11` | `0.6333` | `0.4211` | `0.2500` (`1/4`) | `0.7600 / 0.8172 / 0.7876` | `0.5450 / 0.5464` | `0.7238` | `0.6349 / 0.7400` | `0.2816` | `0.3750 (24/64) / 0.3833` | `1.9 / 1.5 / 4.1` | `0.0973 ([0.633, 0.867])` |
| `E2_nli_only` | `9 / 0 / 21` | `0.3000` | `0.3333` | `0.7500` (`3/4`) | `0.7838 / 0.6237 / 0.6946` | `0.5695 / 0.5473` | `0.5905` | `0.6349 / 0.7838` | `0.1839` | `0.2188 (14/64) / 0.2056` | `3,275.2 / 2,766.0 / 7,824.7` | `0.1199 ([0.300, 0.600])` |
| `E3_attr_only` | `30 / 0 / 0` | `1.0000` | `0.4333` | `0.0000` (`0/4`) | `1.0000 / 0.1183 / 0.2116` | `0.5592 / 0.3288` | `0.1714` | `0.6349 / 1.0000` | `0.3937` | `0.5938 (38/64) / 0.5889` | `57.0 / 39.4 / 144.9` | `0.0000 ([0.067, 0.100])` |
| `E4_unscoped` | `30 / 0 / 0` | `1.0000` | `0.4333` | `0.0000` (`0/4`) | `0.7826 / 0.3871 / 0.5180` | `0.5420 / 0.4626` | `0.3810` | `0.6349 / 0.7826` | `0.3937` | `0.5938 (38/64) / 0.5889` | `3,171.7 / 2,534.9 / 6,838.6` | `0.0238 ([0.100, 0.233])` |
| `E4_combined` | `30 / 0 / 0` | `1.0000` | `0.4333` | `0.0000` (`0/4`) | `0.7609 / 0.3763 / 0.5036` | `0.5215 / 0.4465` | `0.3619` | `0.6349 / 0.7609` | `0.3937` | `0.5938 (38/64) / 0.5889` | `2,144.6 / 1,504.0 / 5,129.4` | `0.0473 ([0.100, 0.233])` |
| **`E5_combined` (frozen `1.0`)** | **`3 / 0 / 27`** | **`0.1000`** | **`0.3333`** | **`1.0000` (`4/4`)** | *(same claim verifier)* | *(same)* | *(same)* | *(same)* | **`0.0690`** | **`0.0781 (5/64) / 0.0833`** | `2,176.1 / 1,557.8 / 5,211.2` | `0.0473 ([0.100, 0.233])` |

- **Non-abstaining parity verified:** `E0`, `E3`, `E4`, and `E4_unscoped` return identical full answers and report identical retained-content metrics (`cov=1.0000`, `risk=0.4333`, `strict=0.3937`, `joint=0.5938`).
- **`AURC` comparability caveat:** `AURC` values are integrated over different coverage intervals (`aurc_coverage_span`) and are **not directly comparable** across configurations.
- **`unknown` factual labels (`21/126`):** Excluded from binary `claim_factual_agreement` denominator; never counted as correct.

---

## 2. Paired Statistical Comparisons

| Comparison | Unit | Diff (`B − A`) | 95% Grouped Bootstrap CI | McNemar (`n10`/`n01`, `p`) | Note |
|---|---|---:|---:|---:|---|
| `E5 vs E0` | question (`n=30`) | `−0.3667` | `[−0.6000, −0.1333]` | `15 / 4`, `p=0.0192` | question-level paired |
| `E5 vs E1` | question (`n=30`) | `−0.2000` | `[−0.4000, 0.0000]` | `9 / 3`, `p=0.1460` | question-level paired |
| `E5 vs E2` | question (`n=30`) | `−0.1000` | `[−0.2333, +0.0333]` | `4 / 1`, `p=0.3750` | question-level paired |
| `E4 vs E2` | claim (`n=126`, `30` groups) | `−0.1429` | `[−0.2672, −0.0250]` | `28 / 10`, `p=0.0051` | McNemar exploratory/unadjusted for clustering |
| `E4 vs E3` | claim (`n=126`, `30` groups) | `+0.1032` | `[−0.0147, +0.2222]` | `11 / 24`, `p=0.0410` | McNemar exploratory/unadjusted (CI crosses `0`!) |
| `E4 vs E4_unscoped` | claim (`n=126`, `30` groups) | `−0.0159` | `[−0.0602, +0.0265]` | `5 / 3`, `p=0.7266` | McNemar exploratory/unadjusted |

*(Note `E4 vs E3`: cluster-aware bootstrap CI crosses `0` while unadjusted claim-level McNemar yields `p=0.041`, illustrating why grouped resampling is essential.)*

---

## 3. Key Findings — Both Positive & Unfavorable

### Positive / Hypothesis-Supporting Results
1. **Only `E5` rejected all `4/4` unanswerable test questions (`100%` vs `E2` `75%`, `E1` `25%`, `E0` `0%`):**
   - On **`Q-028`** (`Rel-17` question citing a **`Rel-18`** `TS 38.214 cl. 5.1.7` chunk), `citation`, `entity_attribute`, `numeric`, `modality`, `condition`, AND **DeBERTa NLI (`entailment`)** ALL accepted the claim. Only Step 5 release verification caught `supported_in_other_release_only` (`R2_deterministic_direct_contradiction`), blocking the wrong-release hallucination!
2. **Narrow v2 release-echo fix generalized cleanly out-of-sample:** **`release:same_release_conflict` fired `0` times** on the untouched `test` split (no regression to v1's false echo cascade).
3. **`E3_attr_only` precision = `1.0000` (`accepted_claim_citation_support_rate = 1.0000`)** on the narrow subset it accepted (`11/93` entailed claims).
4. **Scope-aware NLI filtering cut mean verification latency by `32.4%`** (`3,171.7 ms` → `2,144.6 ms`) with no statistically significant accuracy loss (`−0.0159`, CI `[−0.0602, +0.0265]`).

### Unfavorable Results & Root Causes (Reported Honestly)
1. **Severe over-abstention & lower claim-verification accuracy vs `E2_nli_only`:**
   - Frozen `E5` answered only **`3/30` (`10.0%` coverage)** vs `E2` **`9/30` (`30.0%`)** and `E1` **`19/30` (`63.3%`)**.
   - `E4` significantly trailed `E2_nli_only` on claim accuracy (`−0.1429`, 95% grouped CI `[−0.2672, −0.0250]`, `F1` `0.5036` vs `0.6946`).
   - `E5` significantly trailed `E0` on overall answer accuracy (`−0.3667`, CI `[−0.6000, −0.1333]`, `p=0.0192`).
   - Dominant `E4` rejection reasons (`80/126` rejected): `citation_missing` (`16`), `nli:scoped_contradiction` (`12`), `attr:entity_mismatch` (`9`), `numeric:value_mismatch` (`8`), `modality:polarity_reversal` (`8`), `attr:value_or_unit_mismatch` (`7`), `condition:unsupported_generalization` (`5`), `condition:overspecification` (`5`).
2. **Notable `E5` false acceptance (`Q-030 C4` → `1/3` error, `33.3%` selective risk):**
   - `Q-030 C4` omitted the parent `if t-Reordering is running` condition on stored-SDU delivery. Both `entity_attribute` and `condition` returned `extraction_uncertain`, and DeBERTa NLI returned `entailment` (because `.txt` conversion flattened Word bullet indentation). Fusion rule `R9_nli_compensated_uncertainty` accepted the claim, causing `E5` to answer `Q-030` wrongly.
3. **Small sample size & single-reviewer provenance:** `n=30` queries (`4` unanswerable) yields wide uncertainty intervals (`1` error on `3` answered queries shifts `E5` selective risk by `33.3` percentage points). All annotations reflect single-human-reviewer (`pragyan`), AI-assisted auditing rather than independent multi-annotator validation.
4. **Corpus-extraction limitations:** Flattened procedural bullet indentation (`TS 38.323` `5.1.4`, `5.16.2`) and stripped mathematical symbols (`TS 38.213` `16.2.5`) limit both NLI and deterministic verification independently of algorithm design.
