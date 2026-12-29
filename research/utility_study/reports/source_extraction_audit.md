# Original Source Document & Extraction Audit (Part J)

- **Local binary `.docx` source files found in workspace:** `0`
- **Local binary `.pdf` source files found in workspace:** `0`
- **Indexed `.txt` corpus files audited:** `16` (`existing_application/data/`)
- **Total suspected stripped-math double-space patterns across TXT corpus:** `1326`

## Inventory Summary
| File | Spec | Release | Size (bytes) | Lines | Clause Headings | Table Refs | `1>..7>` Lines | Stripped-Math Hints |
|---|---|---|---:|---:|---:|---:|---:|---:|
| `ts_38_211_rel17.txt` | `38.211` | `rel17` | `175367` | `1829` | `497` | `153` | `0` | `126` |
| `ts_38_211_rel18.txt` | `38.211` | `rel18` | `195213` | `1993` | `505` | `201` | `0` | `132` |
| `ts_38_212_rel17.txt` | `38.212` | `rel17` | `330971` | `2923` | `315` | `399` | `0` | `171` |
| `ts_38_212_rel18.txt` | `38.212` | `rel18` | `480859` | `3700` | `318` | `635` | `0` | `204` |
| `ts_38_213_rel17.txt` | `38.213` | `rel17` | `842502` | `4074` | `215` | `202` | `0` | `204` |
| `ts_38_213_rel18.txt` | `38.213` | `rel18` | `989019` | `4794` | `233` | `223` | `0` | `242` |
| `ts_38_214_rel17.txt` | `38.214` | `rel17` | `722693` | `3034` | `307` | `377` | `0` | `107` |
| `ts_38_214_rel18.txt` | `38.214` | `rel18` | `954579` | `3828` | `347` | `456` | `0` | `138` |
| `ts_38_321_rel17.txt` | `38.321` | `rel17` | `646948` | `4794` | `475` | `142` | `2314` | `1` |
| `ts_38_321_rel18.txt` | `38.321` | `rel18` | `891533` | `6196` | `552` | `197` | `3152` | `1` |
| `ts_38_322_rel17.txt` | `38.322` | `rel17` | `57144` | `722` | `203` | `12` | `0` | `0` |
| `ts_38_322_rel18.txt` | `38.322` | `rel18` | `58019` | `728` | `203` | `12` | `0` | `0` |
| `ts_38_323_rel17.txt` | `38.323` | `rel17` | `85408` | `911` | `217` | `8` | `0` | `0` |
| `ts_38_323_rel18.txt` | `38.323` | `rel18` | `102620` | `1053` | `231` | `9` | `0` | `0` |
| `ts_38_331_rel17.txt` | `38.331` | `rel17` | `2477212` | `32421` | `995` | `15` | `5827` | `0` |
| `ts_38_331_rel18.txt` | `38.331` | `rel18` | `3180856` | `41555` | `1153` | `14` | `7978` | `0` |

## Document Recovery Limitations
- Because **zero** original binary `.docx`/`.pdf` 3GPP specification files are present in the repository (and this sandboxed session does not download multi-hundred-MB ETSI PDFs automatically), no synthetic DOCX recovery metrics are reported here.
- Confirmed real-world extraction losses observed directly in the `.txt` corpus include stripped inline OMML equations (e.g., `TS 38.212 cl.6.2.1` and `cl.6.3.1.2.1` underlying `FTST-015 C3` and `FTST-023 C2`) and flattened table rows.
- Recommended follow-up: download exact matching ETSI editions (`TS 38.212 V17.13.0`, etc.) locally to run structure-preserving DOCX sidecar recovery outside the frozen Qdrant index.
