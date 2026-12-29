# Cost-Sensitive Verification Utility Methodology & Findings

## 1. Claim-Level Utility Model
- `Delta U = p * r * C_e - (1 - p) * f * C_r` relative to always accepting.
- Break-even prevalence: `p* = (f * C_r) / (r * C_e + f * C_r)`.
- Break-even cost ratio: `C_e / C_r = ((1 - p) * f) / (p * r)`.
- **Important caveat:** Only **`4`** unsupported claims exist per extractor (`legacy_v2`: `4/70 = 5.71%`; `v3.0`: `4/62 = 6.45%`). Conditional rate `r = 4/4 = 1.0` carries wide statistical uncertainty and sweeps are **model-based sensitivity analyses** under fixed conditional rates — NOT production estimates.
- **Extractor population note:** `E0`/`E1`/`E2`/`E5_v2` operate on `legacy_v2` (`70` claims); `NLI_policy`/`NLI_recheck`/`V3_base`/`V3_full`/`V3_cal_C12` operate on `v3.0` (`62` claims).

## 2. Equal-Cost (`C_e / C_r = 1`) Break-Even Prevalences (Independently Computed)
- **`E1` (`f = 6/66 = 0.0909`, `r = 4/4 = 1.0`):** `p* = 0.083333` (**8.33%**).
- **`V3_cal_C12` (`f = 46/58 = 0.7931`, `r = 4/4 = 1.0`):** `p* = 0.442308` (**44.23%**).

Under equal error costs, `V3_cal_C12` only beats always-accepting when unsupported claim prevalence exceeds **44.2%**, whereas `E1` breaks even at **8.3%**.
