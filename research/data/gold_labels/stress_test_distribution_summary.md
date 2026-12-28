# Controlled Stress-Test Benchmark Distribution Summary (`draft_unverified`)

- **Total cases:** **`170`** across **`18`** parent questions (`dev`: `5`, `calibration`: `6`, `test`: `7`).
- **Class balance:** **`87` supported (`entailed`, `51.2%`)** vs **`83` non-entailed (`48.8%`)**.
- **Validation (`validate_stress_test_dataset`):** `valid=True`, `errors=0` (strict parent-clause and split isolation verified).
- **Selection policy:** Parent questions selected systematically across specs/categories, **NOT** from observed held-out verifier successes or failures.
- **Status:** All items are **`draft_unverified`** pending human review. **Do NOT execute evaluation before human sign-off.**

## Split Distribution

| Split | Count |
|---|---:|
| `calibration` | `50` |
| `dev` | `51` |
| `test` | `69` |

## Expected Verification Label Distribution

| Label | Count | Share |
|---|---:|---:|
| `contradicted` | `58` | `34.1%` |
| `entailed` | `87` | `51.2%` |
| `not_stated` | `2` | `1.2%` |
| `partially_supported` | `23` | `13.5%` |

## Mutation Type Distribution

| Mutation Type | Count |
|---|---:|
| `condition_omission` | `9` |
| `else_branch_swap` | `6` |
| `entity_mismatch` | `7` |
| `equivalent_conversion` | `3` |
| `inequality_direction_mismatch` | `3` |
| `modality_weakening` | `14` |
| `negation_mismatch` | `14` |
| `none` | `48` |
| `numeric_mismatch` | `4` |
| `parameter_mismatch` | `4` |
| `paraphrase` | `36` |
| `range_boundary_mismatch` | `5` |
| `release_mismatch` | `13` |
| `unit_mismatch` | `4` |
