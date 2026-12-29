# Smoke-Test Runtime Profile (Engineering Fixtures Only)

| Case | DeBERTa Verdict | Entail | Contra | Lat (ms) | STV Warning(s) |
|---|---|---:|---:|---:|---|
| `SMK_SUP` | `entailment` | `0.99727` | `0.000685` | `380.61` | `NO_CONFIRMED_CONFLICT` |
| `SMK_UNSUP` | `contradiction` | `0.000862` | `0.998148` | `115.779` | `NUMERIC_VALUE_CONFLICT` |
| `SMK_UNIT_EQ` | `entailment` | `0.968913` | `0.018079` | `115.413` | `NO_CONFIRMED_CONFLICT` |
| `SMK_UNIT_BAD` | `contradiction` | `0.169379` | `0.805141` | `111.68` | `UNIT_CONFLICT` |
| `SMK_MOD_STR` | `neutral` | `0.072802` | `0.062944` | `104.574` | `MODALITY_STRENGTHENING` |
| `SMK_REL_BAD` | `contradiction` | `0.004307` | `0.910239` | `131.953` | `RELEASE_ATTRIBUTION_CONFLICT` |
| `SMK_ASN_OK` | `neutral` | `0.000947` | `0.000239` | `193.442` | `NO_CONFIRMED_CONFLICT` |
| `SMK_HEADER` | `entailment` | `0.91829` | `0.0367` | `126.545` | `NO_CONFIRMED_CONFLICT` |
