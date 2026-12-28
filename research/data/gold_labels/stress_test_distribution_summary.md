# Controlled Stress-Test Benchmark Distribution Summary (Corrected, `draft_unverified`)

- **Total cases:** **`188`** across **`22`** parent questions (`22` independent source groups).
- **Class balance:** **`98` supported (`entailed`, `52.1%`)** vs **`90` non-entailed (`47.9%`: `contradicted=61`, `partially_supported=26`, `not_stated=3`)**.
- **Validation (`validate_stress_test_dataset`):** `valid=True`, `errors=0`.
- **Corrections applied:** Removed `1` malformed dual-release item (`ST_Q029_Q-029_C1_REL`), `6` duplicate claim texts (`Q-008_C2` vs `Q-001_C2`), reassessed `ST_Q010_Q-010_C3_REL` → `not_stated`, fixed `'dL DCCH'` acronym casing, updated mutated `attributes` (never stale parent values), and added `may→shall` strengthening items (`modality_mismatch=4`).
- **Inference-leakage check:** Verification only receives `(claim_text, evidence, question_context)`; `attributes`, `expected_verification`, `mutation_type`, `notes`, and parent gold answers are strictly evaluation-only.
- **Status:** All items remain **`draft_unverified`**. **Do NOT execute evaluation until human review completes.**

## By Split
| Split | Count |
|---|---:|
| `calibration` | `50` |
| `dev` | `45` |
| `test` | `93` |

## By Mutation Type
| Mutation Type | Count | Typical Label |
|---|---:|---|
| `condition_omission` | `10` | `['partially_supported']` |
| `else_branch_swap` | `6` | `['contradicted']` |
| `entity_mismatch` | `9` | `['contradicted']` |
| `equivalent_conversion` | `2` | `['entailed']` |
| `inequality_direction_mismatch` | `3` | `['contradicted']` |
| `modality_mismatch` | `4` | `['contradicted']` |
| `modality_weakening` | `16` | `['partially_supported']` |
| `negation_mismatch` | `16` | `['contradicted']` |
| `none` | `56` | `['entailed']` |
| `numeric_mismatch` | `3` | `['contradicted']` |
| `parameter_mismatch` | `4` | `['contradicted']` |
| `paraphrase` | `40` | `['entailed']` |
| `range_boundary_mismatch` | `4` | `['contradicted']` |
| `release_mismatch` | `12` | `['contradicted', 'not_stated']` |
| `unit_mismatch` | `3` | `['contradicted']` |

## By Independent Source Group
| Source Group | Count |
|---|---:|
| `ts38.212_cl7.3.1.1.1` | `8` |
| `ts38.212_cl7.3.1.3.10_ts38.213_cl11.5` | `8` |
| `ts38.213_cl22.2` | `5` |
| `ts38.213_cl4.1` | `2` |
| `ts38.214_cl5.1.6.5.1` | `4` |
| `ts38.321_cl5.18.33` | `7` |
| `ts38.321_cl5.18.34` | `12` |
| `ts38.321_cl6.1.3.16` | `8` |
| `ts38.321_cl6.1.3.4` | `2` |
| `ts38.321_cl6.1.3.75` | `5` |
| `ts38.322_cl5.3.4` | `11` |
| `ts38.322_cl5.5` | `10` |
| `ts38.322_cl6.2.3.3_cl7.2` | `8` |
| `ts38.322_cl7.1` | `2` |
| `ts38.323_cl4.3.1` | `7` |
| `ts38.323_cl5.11.2` | `15` |
| `ts38.323_cl5.16.2_cl6.3.16` | `20` |
| `ts38.331_cl4.2.2` | `9` |
| `ts38.331_cl5.10.2.2` | `9` |
| `ts38.331_cl5.4.3.3` | `22` |
| `ts38.331_cl5.5.2.3` | `9` |
| `ts38.331_cl5.7.6_plus_ts38.323_cl4.3.1` | `5` |

## By Source Clause (`TS`, `clause_id`)
| Spec & Clause | Count |
|---|---:|
| `TS 38.212` cl.`7.3.1.1.1` | `8` |
| `TS 38.212` cl.`7.3.1.3.10` | `8` |
| `TS 38.213` cl.`22.2` | `5` |
| `TS 38.213` cl.`4.1` | `2` |
| `TS 38.214` cl.`5.1.6.5.1` | `4` |
| `TS 38.321` cl.`5.18.33` | `7` |
| `TS 38.321` cl.`5.18.34` | `12` |
| `TS 38.321` cl.`6.1.3.16` | `8` |
| `TS 38.321` cl.`6.1.3.4` | `2` |
| `TS 38.321` cl.`6.1.3.75` | `5` |
| `TS 38.322` cl.`5.3.4` | `11` |
| `TS 38.322` cl.`5.5` | `10` |
| `TS 38.322` cl.`6.2.3.3` | `8` |
| `TS 38.322` cl.`7.1` | `2` |
| `TS 38.323` cl.`4.3.1` | `7` |
| `TS 38.323` cl.`5.11.2` | `15` |
| `TS 38.323` cl.`5.16.2` | `20` |
| `TS 38.331` cl.`4.2.2` | `9` |
| `TS 38.331` cl.`5.10.2.2` | `9` |
| `TS 38.331` cl.`5.4.3.3` | `22` |
| `TS 38.331` cl.`5.5.2.3` | `9` |
| `TS 38.331` cl.`5.7.6.1` | `5` |
