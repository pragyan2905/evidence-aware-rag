# Fresh Calibration (`FCAL-001`–`FCAL-020`) & Blind Prompt Review Report

> **Status:** Prompt **`constrained_v3`** approved by `pragyan`. After applying all 7 final calibration corrections, all `20` calibration items (`36` atomic gold claims) are validated and **locked** in `research/data/questions/fresh_calibration_20_verified.jsonl` (`annotation_status="verified"`, `verified_by="pragyan"`, `sha256: 843f6ab8bae9b15f10edf252dc119389658d11bd9b886a24d2a5ef2ae79a2906`). Held-out `40` test items (`fresh_test_40_draft.jsonl`), frozen v2/v3 verifier (`ab8a18e`), and pre-registered `C01`–`C12` calibration grid were **not touched**.

---

## 1. Decoded Blind A/B Generation-Prompt Selection

Decoded against `research/results/raw/dev_prompt_blind_key.json` (`10` `dev` pilot questions):

| Question | Preference | `A` Was | `B` Was | Selected Prompt | Summary Reason |
|---|---|---|---|---|---|
| `Q-001` | `B` | `orig_v1` | `constrained_v3` | **`constrained_v3`** | Correct and concise |
| `Q-002` | `A` | `constrained_v3` | `orig_v1` | **`constrained_v3`** | Cites both chunks needed for conditional scope |
| `Q-003` | `Tie` | `orig_v1` | `constrained_v3` | **Tie** | Both preserve the two frequency ranges |
| `Q-004` | `B` | `orig_v1` | `constrained_v3` | **`constrained_v3`** | Complete without unnecessary extra info |
| `Q-005` | `B` | `orig_v1` | `constrained_v3` | **`constrained_v3`** | Preserves technical meaning with less redundancy |
| `Q-006` | `B` | `constrained_v3` | `orig_v1` | **`orig_v1`** | Explicitly preserves PUCCH formats 2/3/4 |
| `Q-007` | `A` | `orig_v1` | `constrained_v3` | **`orig_v1`** | Explicitly preserves upper-layer discard indication |
| `Q-008` | `A` | `constrained_v3` | `orig_v1` | **`constrained_v3`** | Avoids ungrounded attribution (both omit 9000-byte threshold) |
| `Q-009` | `B` | `orig_v1` | `constrained_v3` | **`constrained_v3`** | Correctly acknowledges unavailable numeric info |
| `Q-010` | `B` | `orig_v1` | `constrained_v3` | **`constrained_v3`** | Correctly distinguishes Rel-17 from Rel-18 |

- **Decoded Tally:** **`constrained_v3` = 7**, **`orig_v1` = 2**, **`Tie` = 1**.
- **Recommended Prompt for Calibration Generation (pending human approval):** **`constrained_v3`**.

---

## 2. `FCAL-001`–`FCAL-003` Full Indexed Release 17 Absence Audit

Searched **all 8** Release 17 corpus files (`existing_application/data/ts_38_{211,212,213,214,321,322,323,331}_rel17.txt`) using equivalent terminology (not just clause numbers):

| ID | Spec & Rel-17 / Rel-18 Corpus Versions | Search Patterns Tested Across All 8 Rel-17 Files | Rel-17 Hits | Verdict |
|---|---|---|---:|---|
| `FCAL-001` | `TS 38.211` `V17.10.0 (2024-12)` vs `V18.10.0 (2026-09)` | `sidelink PRS`, `SL-PRS`, `SL PRS`, `sl-PRS` | **0** | Confirmed absent from indexed Rel-17 |
| `FCAL-002` | `TS 38.213` `V17.13.0 (2025-06)` vs `V18.9.0 (2026-09)` | `UTO-UCI`, `uto-UCI`, `unused transmission occasion` | **0** | Confirmed absent from indexed Rel-17 |
| `FCAL-003` | `TS 38.214` `V17.16.0 (2026-03)` vs `V18.11.0 (2026-09)` | `bandwidth aggregation`, `prs-BandwidthAggregation`, `PRS bandwidth aggregation`, `linkage.*PRS` | **0** | Confirmed absent from indexed Rel-17 |

---

## 3. Source Isolation & Passage Verification (`FCAL-004`–`FCAL-020`)

- **Exact clause overlap:** `0` (`cal` vs `fresh_test_40_draft.jsonl` and all `72` prior questions).
- **Passage text overlap (100-char shingles):** **`0` overlapping shingles** between `cal` and `test`/prior (and `0` between `FCAL-007` and `FCAL-015`).
- **Structural parent-child clause numbering links (zero shared text):**
  - `FCAL-013` (`38.212 cl.7.3.1` general `<12 bits` zero-padding intro) is parent section of prior `38.212 cl.7.3.1.x` DCI format clauses.
  - `FCAL-007` (`38.214 cl.5.1.2.2`, downlink resource allocation scheme intro) is parent section of `FCAL-015` (`38.214 cl.5.1.2.2.1`, type 0 RBG bitmap indexing) and of held-out `38.214 cl.5.1.2.2.2`/`5.1.2.2.3`; prior `38.214 cl.5.1` is parent of `FCAL-007`.
  - `FCAL-005` (`38.212 cl.6.3.1.1.3`) sits under prior `38.212 cl.6.3.1`.
- **Final 7 corrections applied prior to lock:** (1) Restored explicit `3GPP TS XX.XXX` + `Release 17` references in `FCAL-004`–`020`; (2) Preserved PUCCH transmission condition in `FCAL-005` question & both claim `condition` attributes; (3) Removed unrequested `BCH`/`DL-SCH` channel names from essential `FCAL-011` claims `C1`/`C2`; (4) Preserved `"the UE may assume"` and `"last monitoring period"` in `FCAL-014` answer & `C1`; (5) Preserved upper-layer delivery in `FCAL-017` answer & `C2`; (6) Corrected `FCAL-007` (`5.1.2.2`) & `FCAL-015` (`5.1.2.2.1`) clause references; (7) Strictly restricted `FCAL-001`–`003` absence statements to the **indexed Rel-17 corpus**.
- **Verbatim check:** All `20/20` `verified_quote` anchors and expected-answer facts verified directly against supplied corpus passages. Missing LaTeX/Word math symbols in extracted `.txt` (`FCAL-004`, `005`, `012`, `020`) were **not** invented.

---

## 4. Locked `FCAL-001`–`FCAL-020` Summary (`36` Atomic Gold Claims, `verified` by `pragyan`)

- **Categories:** `numeric_parameter=5`, `normative_modality=5`, `conditional_requirement=4`, `insufficient_evidence=3`, `entity_relationship=2`, `direct_factual=1`.
- **Expected behaviors:** `answer=17`, `abstain=3`.
- **Locked Dataset:** `research/data/questions/fresh_calibration_20_verified.jsonl` (`sha256: 843f6ab8bae9b15f10edf252dc119389658d11bd9b886a24d2a5ef2ae79a2906`).
