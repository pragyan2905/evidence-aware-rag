# Smoke-Test Runtime Profile (Engineering Fixtures Only)

## Official MiniCheck-Flan-T5-Large Model-Card Validation

| Case | Expected | Predicted | Support Prob | Pass | Lat (ms) |
|---|---|---|---:|---|---:|
| `MC_OFFICIAL_1` | `True` | `True` | `0.980592` | `True` | `6707.668` |
| `MC_OFFICIAL_2` | `False` | `False` | `0.007121` | `True` | `520.171` |
| `MC_OFFICIAL_3` | `True` | `True` | `0.9796` | `True` | `139.654` |

## 3GPP Engineering Smoke Fixtures

| Case | DeBERTa Verdict | Entail | Contra | MiniCheck Verdict | MC Prob | STV Warning(s) |
|---|---|---:|---:|---|---:|---|
| `SMK_SUP` | `entailment` | `0.99727` | `0.000685` | `supported` | `0.673026` | `NO_CONFIRMED_CONFLICT` |
| `SMK_UNSUP` | `contradiction` | `0.000862` | `0.998148` | `unsupported` | `0.047511` | `NUMERIC_VALUE_CONFLICT` |
| `SMK_UNIT_EQ` | `entailment` | `0.968913` | `0.018079` | `unsupported` | `0.079703` | `NO_CONFIRMED_CONFLICT` |
| `SMK_UNIT_BAD` | `contradiction` | `0.169379` | `0.805141` | `unsupported` | `0.420092` | `UNIT_CONFLICT` |
| `SMK_MOD_STR` | `neutral` | `0.072802` | `0.062944` | `unsupported` | `0.079646` | `MODALITY_STRENGTHENING` |
| `SMK_REL_BAD` | `contradiction` | `0.004307` | `0.910239` | `unsupported` | `0.061195` | `RELEASE_ATTRIBUTION_CONFLICT` |
| `SMK_ASN_OK` | `neutral` | `0.000947` | `0.000239` | `unsupported` | `0.041618` | `NO_CONFIRMED_CONFLICT` |
| `SMK_HEADER` | `entailment` | `0.91829` | `0.0367` | `unsupported` | `0.106757` | `NO_CONFIRMED_CONFLICT` |
