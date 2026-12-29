# Smoke-Test Runtime Profile (Engineering Fixtures Only)

## Official MiniCheck-Flan-T5-Large Model-Card Validation

| Case | Expected | Predicted | Support Prob | Pass | Lat (ms) |
|---|---|---|---:|---|---:|
| `MC_OFFICIAL_1` | `True` | `True` | `0.9805923700332642` | `True` | `2618.458` |
| `MC_OFFICIAL_2` | `False` | `False` | `0.007121328264474869` | `True` | `488.286` |

## 3GPP Engineering Smoke Fixtures

| Case | DeBERTa Verdict | Entail | Contra | MiniCheck Verdict | MC Prob | STV Warning(s) |
|---|---|---:|---:|---|---:|---|
| `SMK_SUP` | `entailment` | `0.997272` | `0.000685` | `supported` | `0.673026442527771` | `NO_CONFIRMED_CONFLICT` |
| `SMK_UNSUP` | `contradiction` | `0.000862` | `0.998148` | `unsupported` | `0.04751121625304222` | `NUMERIC_VALUE_CONFLICT` |
| `SMK_UNIT_EQ` | `entailment` | `0.96893` | `0.018061` | `unsupported` | `0.07970328629016876` | `NO_CONFIRMED_CONFLICT` |
| `SMK_UNIT_BAD` | `contradiction` | `0.169132` | `0.805477` | `unsupported` | `0.42009231448173523` | `UNIT_CONFLICT` |
| `SMK_MOD_STR` | `neutral` | `0.07264` | `0.062926` | `unsupported` | `0.07964574545621872` | `MODALITY_STRENGTHENING` |
| `SMK_REL_BAD` | `contradiction` | `0.004314` | `0.909946` | `unsupported` | `0.061194539070129395` | `RELEASE_ATTRIBUTION_CONFLICT` |
| `SMK_ASN_OK` | `neutral` | `0.000947` | `0.000239` | `unsupported` | `0.0416177436709404` | `NO_CONFIRMED_CONFLICT` |
| `SMK_HEADER` | `entailment` | `0.917884` | `0.036972` | `unsupported` | `0.10675694048404694` | `NO_CONFIRMED_CONFLICT` |
