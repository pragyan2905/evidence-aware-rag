# Executive Summary — Verification Reliability & Utility Study

- **Branch:** `research-verification-utility` (branched cleanly from frozen `v3-architecture` commit `a9ef957`).
- **Frozen integrity:** `4/4` locked SHA-256 hashes verified identical (`V2`, `V3 core`, `V3 eval`, `C12 policy`), `0` modifications to frozen code/annotations/caches/results.
- **Independent historical audit (`9/9` configs exact match):**
  - `E0 → V3_cal_C12`: `24/30` originally useful answers lost (`L = 0.8000`); `V3_cal_C12` returned `0/9` risk (`CP95_ub = 0.2831`) and `6/6` unanswerable rejection at `1,660.6 ms` mean verification latency.
  - `E0 → E1`: `29/30` originally useful answers preserved (`L = 0.0333`); `E1` returned `2/34 (5.88%, CP95_ub = 0.1738)` risk at `0.80 ms` mean verification latency.
  - `V3_cal_C12` false-rejection taxonomy (`46` FNs): `28` `T11_insufficient_evidence`, `8` `T7_nli_contradiction`, `5` `T3/T4/T5` vetoes, `4` `T11_extraction_uncertainty`, `1` `T8`.
- **NLI truncation audit:** `0` claims truncated at the 8-window cap; `7/70` `legacy_v2` and `11/62` `v3.0` premises exceeded `512` tokens.
- **Cost-sensitive break-even (equal error costs, `C_e/C_r = 1`):** `E1 p* = 8.33%` vs `V3_cal_C12 p* = 44.23%`.
- **Controlled benchmark ready for human review (`draft_unverified`, zero verifier predictions):** `187` canonical items, `22` parent questions, `21` source-clause clusters, `89` contrastive pairs, `0` automated quality flags.
- **New exploratory method (`STV_WARNING_ONLY`):** Implemented, unit-tested, and verified (`45/45` E1-preservation invariance on dev split).
- **Optional online download note:** `lytang/MiniCheck-Flan-T5-Large` adapter is fully implemented and tested for graceful unavailability; weights are not cached locally in this offline sandbox.
