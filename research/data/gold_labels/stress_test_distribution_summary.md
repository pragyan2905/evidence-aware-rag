# Controlled Stress-Test Benchmark Distribution Summary (v3 Corrected, `draft_unverified`)

- **Total cases:** **`187`** across **`22`** parent questions (**`21`** independent source-clause clusters; `Q-001` & `Q-008` merged under `ts38.323_cl4.3.1`).
- **Strict technical support balance:** **`98` supported (`entailed`, `52.4%`)** vs **`89` non-entailed (`47.6%`: `contradicted=37`, `partially_supported=32`, `not_stated=20`)**.
- **Multi-dimensional sidecar:** `research/data/gold_labels/controlled_stress_tests_dimensions_draft.jsonl` (`semantic_support`: `{'entailed': 98, 'contradicted': 37, 'not_stated': 20, 'partially_supported': 25, 'not_stated_strengthening': 4, 'entailed_narrower_case': 3}`; `technical_fidelity`: `{'preserved': 98, 'violated': 65, 'violated_extremum_swap': 1, 'violated_entity_mismatch': 9, 'violated_parameter_mismatch': 4, 'violated_release_attribution': 3, 'violated_unsupported_strengthening': 4, 'violated_boundary_omitted': 3}`).
- **Changes vs archived `188`-case snapshot (`research/results/raw/controlled_stress_tests_pre_v3_188_draft.jsonl`):** Removed dangling `ST_Q044_Q-044_C2_COND_OMIT` + `24` semantic/fidelity label & cluster corrections (`Q-055` `<= -> <` -> `partially_supported`, `Q-001` `max -> min` -> `not_stated`, `may -> shall` -> `partially_supported`, entity/parameter swaps -> `not_stated`, 3 Rel-18 additions in Rel-17 -> `not_stated`).
- **Inference-leakage check:** Verification only receives `(claim_text, evidence, question_context)`; `attributes`, `expected_verification`, `mutation_type`, `notes`, sidecar dimensions, and parent gold answers are strictly evaluation-only.
- **Status:** All items remain **`draft_unverified`**. **Do NOT execute evaluation until human review completes.**

## By Split
| Split | Count |
|---|---:|
| `calibration` | `50` |
| `dev` | `45` |
| `test` | `92` |

## By Mutation Type
| Mutation Type | Count | Expected Label(s) |
|---|---:|---|
| `condition_omission` | `9` | `['partially_supported']` |
| `else_branch_swap` | `6` | `['contradicted']` |
| `entity_mismatch` | `9` | `['not_stated']` |
| `equivalent_conversion` | `2` | `['entailed']` |
| `inequality_direction_mismatch` | `3` | `['contradicted']` |
| `modality_mismatch` | `4` | `['partially_supported']` |
| `modality_weakening` | `16` | `['partially_supported']` |
| `negation_mismatch` | `16` | `['contradicted']` |
| `none` | `56` | `['entailed']` |
| `numeric_mismatch` | `3` | `['contradicted']` |
| `parameter_mismatch` | `4` | `['not_stated']` |
| `paraphrase` | `40` | `['entailed']` |
| `range_boundary_mismatch` | `4` | `['not_stated', 'partially_supported']` |
| `release_mismatch` | `12` | `['contradicted', 'not_stated']` |
| `unit_mismatch` | `3` | `['contradicted']` |

## By Independent Source-Clause Cluster (`21` Clusters)
| Cluster | Count |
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
| `ts38.321_cl6.1.3.75` | `4` |
| `ts38.322_cl5.3.4` | `11` |
| `ts38.322_cl5.5` | `10` |
| `ts38.322_cl6.2.3.3_cl7.2` | `8` |
| `ts38.322_cl7.1` | `2` |
| `ts38.323_cl4.3.1` | `12` |
| `ts38.323_cl5.11.2` | `15` |
| `ts38.323_cl5.16.2_cl6.3.16` | `20` |
| `ts38.331_cl4.2.2` | `9` |
| `ts38.331_cl5.10.2.2` | `9` |
| `ts38.331_cl5.4.3.3` | `22` |
| `ts38.331_cl5.5.2.3` | `9` |

## By Primary Source Clause (`TS`, `clause_id`)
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
| `TS 38.321` cl.`6.1.3.75` | `4` |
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
