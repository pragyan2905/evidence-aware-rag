# Independent Post-Hoc Failure Analysis of Frozen v2 (`E2` vs `E4` on Held-Out `test`)

> **Methodological Disclosure:** This analysis uses **only** existing saved evaluation traces (`research/results/tables/held_out_test_e0_e5_results.json`, `test_e0_generations.jsonl`, `test_claim_audit_draft.jsonl`). It is strictly **post-hoc diagnostic analysis**. No rules were tuned against test IDs, no cached generations or labels were altered, and no evaluation was rerun.

---

## 1. Reproduced `E2` vs `E4` Paired Claim-Level 2×2 Contingency Table (`n=126` Verified Claims)

| Cell | Supported (`entailed`) | Unsupported (non-`entailed`) | Total |
|---|---:|---:|---:|
| **Both accepted** (`E2=1, E4=1`) | **`31`** | **`10`** | `41` |
| **`E2` accepted, `E4` rejected** (`E2=1, E4=0`) | **`27`** | **`6`** | `33` |
| **`E2` rejected, `E4` accepted** (`E2=0, E4=1`) | **`4`** | **`1`** | `5` |
| **Both rejected** (`E2=0, E4=0`) | **`31`** | **`16`** | `47` |
| **Total** | **`93`** | **`33`** | **`126`** |

*(Exact match to the target counts.)*

---

## 2. All `27` Supported Claims Lost Between `E2` and `E4` (`E2=1, E4=0`)

First blocking fusion rule counts across the `27` lost supported claims:
- `R2_deterministic_direct_contradiction`: **`8`** (`Q-047 C2`, `Q-050 C1`, `Q-050 C3`, `Q-055 C5`, `Q-055 C6`, `Q-055 C8`, `Q-055 C9`, `Q-057 C8`)
- `R3_deterministic_attribute_mismatch`: **`6`** (`Q-024 C3`, `Q-024 C4`, `Q-029 C1`, `Q-029 C2`, `Q-041 C1`, `Q-057 C6`)
- `R4_deterministic_unsupported_strengthening`: **`4`** (`Q-025 C1`, `Q-025 C2`, `Q-025 C3`, `Q-054 C7`)
- `R12_insufficient_evidence`: **`3`** (`Q-024 C1`, `Q-045 C2`, `Q-049 C8`)
- `R8_nli_entailment_blocked_by_ungrounded_attributes`: **`3`** (`Q-056 C1`, `Q-056 C2`, `Q-057 C5`)
- `R5_deterministic_information_loss_weakening`: **`2`** (`Q-024 C2`, `Q-052 C1`)
- `R7_nli_semantic_contradiction`: **`1`** (`Q-054 C4`)

| # | Claim | First Blocking Rule | Contributing Verifier Flags (`rejected_reasons`) | `nli` in `E4` | Completeness | Primary Origin |
|---:|---|---|---|---|---|---|
| 1 | `Q-024 C1` | `R12_insufficient_evidence` | `release:missing_evidence` | `neutral` | `essential` | `release` + `attr` uncertainty + NLI neutral |
| 2 | `Q-024 C2` | `R5_information_loss_weakening` | `condition:unsupported_generalization` | `entailment` | `auxiliary` | `condition` (inherited parent context) |
| 3 | `Q-024 C3` | `R3_attribute_mismatch` | `attr:entity_mismatch` | `neutral` | `auxiliary` | `entity_attribute` alignment |
| 4 | `Q-024 C4` | `R3_attribute_mismatch` | `attr:entity_mismatch` | `neutral` | `auxiliary` | `entity_attribute` alignment |
| 5 | `Q-025 C1` | `R4_unsupported_strengthening` | `condition:overspecification` | `entailment` | `essential` | `condition` parser false overspec |
| 6 | `Q-025 C2` | `R4_unsupported_strengthening` | `condition:overspecification` | `entailment` | `essential` | `condition` parser false overspec |
| 7 | `Q-025 C3` | `R4_unsupported_strengthening` | `condition:overspecification` | `entailment` | `essential` | `condition` parser false overspec |
| 8 | `Q-029 C1` | `R3_attribute_mismatch` | `numeric:missing_unit`, `attr:value_or_unit_mismatch` | `entailment` | `auxiliary` | `numeric` + `attr` alignment |
| 9 | `Q-029 C2` | `R3_attribute_mismatch` | `numeric:missing_unit`, `attr:entity_mismatch` | `entailment` | `auxiliary` | `numeric` + `attr` alignment |
| 10 | `Q-041 C1` | `R3_attribute_mismatch` | `attr:entity_mismatch` | `entailment` | `auxiliary` | `entity_attribute` alignment |
| 11 | `Q-045 C2` | `R12_insufficient_evidence` | `release:missing_evidence` | `neutral` | `essential` | `release` missing + NLI neutral |
| 12 | `Q-047 C2` | `R2_direct_contradiction` | `condition:branch_misattribution`, `numeric:value_mismatch` | `entailment` | `auxiliary` | `condition` + `numeric` override NLI |
| 13 | `Q-049 C8` | `R12_insufficient_evidence` | `release:missing_evidence` | `neutral` | `auxiliary` | `release` missing + NLI neutral |
| 14 | `Q-050 C1` | `R2_direct_contradiction` | `modality:polarity_reversal` | `entailment` | `essential` | `modality` regex polarity FP |
| 15 | `Q-050 C3` | `R2_direct_contradiction` | `modality:polarity_reversal` | `neutral` | `auxiliary` | `modality` regex polarity FP |
| 16 | `Q-052 C1` | `R5_information_loss_weakening` | `condition:unsupported_generalization` | `entailment` | `essential` | `condition` parser FP |
| 17 | `Q-054 C4` | `R7_nli_semantic_contradiction` | `nli:scoped_contradiction` | `contradiction` | `auxiliary` | **NLI scoping** (E2 saw entailment!) |
| 18 | `Q-054 C7` | `R4_unsupported_strengthening` | `condition:overspecification` | `entailment` | `essential` | `condition` parser FP |
| 19 | `Q-055 C5` | `R2_direct_contradiction` | `modality:polarity_reversal`, `numeric:entity_or_condition_mismatch` | `entailment` | `auxiliary` | `modality` + `numeric` override NLI |
| 20 | `Q-055 C6` | `R2_direct_contradiction` | `numeric:value_mismatch`, `attr:parameter_mismatch` | `entailment` | `auxiliary` | `numeric` + `attr` override NLI |
| 21 | `Q-055 C8` | `R2_direct_contradiction` | `modality:polarity_reversal` | `entailment` | `auxiliary` | `modality` regex polarity FP |
| 22 | `Q-055 C9` | `R2_direct_contradiction` | `modality:polarity_reversal`, `attr:value_or_unit_mismatch` | `entailment` | `auxiliary` | `modality` + `attr` override NLI |
| 23 | `Q-056 C1` | `R8_blocked_by_ungrounded_attr` | `missing_evidence:entity_attribute,release` | `entailment` | `essential` | `release` + `attr` unaligned |
| 24 | `Q-056 C2` | `R8_blocked_by_ungrounded_attr` | `missing_evidence:entity_attribute,release` | `entailment` | `auxiliary` | `release` + `attr` unaligned |
| 25 | `Q-057 C5` | `R8_blocked_by_ungrounded_attr` | `missing_evidence:numeric` | `entailment` | `auxiliary` | `numeric` unaligned |
| 26 | `Q-057 C6` | `R3_attribute_mismatch` | `numeric:entity_or_condition_mismatch`, `attr:parameter_mismatch` | `neutral` | `auxiliary` | `numeric` + `attr` alignment |
| 27 | `Q-057 C8` | `R2_direct_contradiction` | `numeric:value_mismatch` | `entailment` | `auxiliary` | `numeric` overrides NLI |

**Crucial causal insight:** In **`18 / 27` (`66.7%`)** of these lost supported claims, **`E4`'s own scoped DeBERTa NLI returned `entailment`** — yet fusion rules `R2`–`R5` and `R8` **unconditionally vetoed** NLI! Only **`1 / 27`** (`Q-054 C4`) was caused by NLI scoping flipping entailment to contradiction.

*(Note: `0 / 27` were blocked by `citation_missing`, because `E2` also dropped un-cited claims — those `16` `citation_missing` claims sit in the `both_rej` cell!)*

---

## 3. All `6` Unsupported Claims Correctly Caught by `E4` (`E2=1, E4=0`)

| Claim | Human Label (`fact/ev/cit`) | Blocking Rule & Reason | Genuine Technical Safeguard? |
|---|---|---|---|
| `Q-028 C1` | `unknown/not_stated/False` | `R2`: `release:supported_in_other_release_only` | **YES — genuine Step 5 release win** (`Rel-17` vs `Rel-18`) |
| `Q-049 C2` | `unknown/ambiguous/False` | `R3`: `attr:entity_mismatch` | **Incidental** (caught due to `attr` mismatch rather than release qualifier check) |
| `Q-049 C4` | `unknown/ambiguous/False` | `R3`: `attr:entity_mismatch` | **Incidental** (same as above) |
| `Q-049 C5` | `unknown/ambiguous/False` | `R3`: `attr:value_or_unit_mismatch` | **Incidental** (same as above) |
| `Q-051 C2` | `unknown/partially_supported/False` | `R2`: `condition:branch_misattribution` | **YES — genuine Step 4 conditional scope catch** |
| `Q-056 C3` | `unknown/partially_supported/False` | `R8`: `missing_evidence:release` | **Incidental** (`release` missing, not missing MAC reset precondition) |

**Honest takeaway:** Only **`2 / 6`** (`Q-028 C1`, `Q-051 C2`) represent clean, intended technical-safeguard detections; the other `4 / 6` were caught incidentally by brittle regex mismatches/missing alignment (the same mechanisms that rejected `23` supported claims).

---

## 4. All `4` Supported Claims Rescued by `E4` (`E2=0, E4=1`) + `1` Unsupported

| Claim | Rule | `E4` NLI | Mechanism |
|---|---|---|---|
| `Q-030 C5` | `R9_nli_compensated_uncertainty` | `entailment` | Scoped NLI saw entailment where unscoped `E2` did not |
| `Q-044 C3` | `R9_nli_compensated_uncertainty` | `entailment` | Scoped NLI saw entailment where unscoped `E2` did not |
| `Q-046 C1` | `R10_structured_match_over_nli_neutral` | `neutral` | **Genuine structured complementarity** (`essential_gold_match`) |
| `Q-047 C1` | `R9_nli_compensated_uncertainty` | `entailment` | Scoped NLI saw entailment where unscoped `E2` did not (`essential_gold_match`) |
| `Q-055 C11` *(unsup)* | `R9_nli_compensated_uncertainty` | `entailment` | Overgeneralized fragment (missing outer `RX_DELIV <= ...`) |

**Key lesson:** Scoped NLI rescued `3 / 4` supported claims, and `R10_structured_match_over_nli_neutral` rescued `1 / 4` (`Q-046 C1`) — proving genuine complementarity exists worth preserving in v3!

---

## 5. Per-Sub-Verifier False Rejection & False Acceptance Rates (Applicable Claims Only)

| Sub-Verifier | Sup `n` | Match | Mismatch | Uncertain | Other | **FRR (Mismatch)** | Unsup `n` | Match | Mismatch | Uncertain | Other | **FAR (Match)** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `citation` | `93` | `82` | `11` | `0` | `0` | **`0.118`** | `33` | `28` | `5` | `0` | `0` | **`0.848`** |
| `entity_attribute` | `91` | `11` | `15` | `44` | `21` | **`0.165`** | `33` | `2` | `3` | `17` | `11` | **`0.061`** |
| `numeric` | `29` | `13` | `12` | `2` | `2` | **`0.414`** | `9` | `1` | `0` | `8` | `0` | **`0.111`** |
| `modality` | `93` | `43` | `8` | `9` | `33` | **`0.086`** | `33` | `9` | `0` | `5` | `19` | **`0.273`** |
| `condition` | `47` | `9` | `6` | `5` | `27` | **`0.128`** | `15` | `3` | `1` | `3` | `8` | **`0.200`** |
| `release` | `93` | `39` | `33` | `1` | `20` | **`0.355`** | `33` | `17` | `5` | `0` | `11` | **`0.515`** |
| `nli` *(scoped)* | `93` | `52` | `9` | `0` | `32` | **`0.097`** | `33` | `14` | `8` | `0` | `11` | **`0.424`** |

*(Warning: Do NOT interpret raw `mismatch` counts causally in isolation because `release` echoes sub-verifier mismatches when comparing releases; first blocking rules in Section 2 are the causal attribution.)*

---

## 6. Effect of Answer Length, Claim Count, Auxiliary Claims & Fragmentation on Abstention

- **`E5` answered (`n=3`):** mean length **`646` chars**, mean claims **`3.67`** vs abstained (`n=27`): mean length **`1,017` chars**, mean claims **`4.26`**.
- **`E2` answered (`n=9`):** mean length **`781` chars**, mean claims **`3.00`** vs abstained (`n=21`): mean length **`1,064` chars**, mean claims **`4.71`**.
- **Critical finding:** On **`13 / 23` (`56.5%`)** answerable queries abstained by `E5`, **every single `E4`-rejected claim was labeled `auxiliary`** (`Q-023`, `Q-026`, `Q-027`, `Q-029`, `Q-042`, `Q-044`, `Q-046`, `Q-047`, `Q-048`, `Q-049`, `Q-051`, `Q-055`, `Q-057`)! Longer, fragmented answers suffer multiplicative rejection under `min_supported_ratio=1.0`.

---

## 7. Retrieval vs Generation Limitations & Theoretical Completeness Ceiling (Cached `E0`)

- **Strict `essential_gold_match` ceiling (`E0`):** **`0.3937`** (`25/64` gold claims).
- **Joint gold-claim coverage ceiling (`E0`):** **`0.5938`** (`38/64` gold claims; macro **`0.5889`**).
- **Audit of the `26` uncovered gold claims in cached `E0`:**
  - **`23 / 26` (`88.5%`) WERE available in retrieved chunks** (generation omitted release qualifiers, thresholds, capability conditions, or introduced double-negation/unconditioned wording — or `Q-059`/`Q-060` intentionally abstained on external specs).
  - **`3 / 26` (`11.5%`) were missing from retrieved chunks:** `Q-027_C2` (`cl. 10.3`), `Q-028_C1` (`Rel-17 cl. 5.1.7.1`, absent from corpus), and `Q-055_C1` (`cl. 6.3.16`).
- **Implication:** Even a *perfect* verifier cannot exceed `59.4%` joint completeness on the cached `E0` answers; improving answer-level usefulness also requires upstream hierarchy/math preservation and better generation prompt discipline.
