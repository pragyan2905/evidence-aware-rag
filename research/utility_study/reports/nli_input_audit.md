# NLI Input & Token-Level Truncation Audit (`DeBERTa-v3-base-mnli-fever-anli`)

- **Model snapshot revision:** `6f5cf0a2b59cabb106aca4c287eed12e357e90eb`
- **Tokenizer `model_max_length`:** `1000000000000000019884624838656` (DeBERTa-v3 uses relative positional encodings; MNLI/FEVER/ANLI fine-tuning sequences are typically `<= 512` tokens).
- **Configured `LocalNLIVerifier.max_length`:** `768`, `truncation='only_first'`, `stride = max(16, avail // 4)`, `max_windows_per_pair = 8`.
- **Method:** Reconstructed from saved `fresh_test_40_generations.jsonl` and `fresh_test_40_heldout_raw_traces.json` without executing new model forward passes.

## Summary Statistics

| Extraction | Claims | Exceeds 512 | Exceeds 768 | Multi-Window | Truncated @ 8-Window Cap | Empty Premise | Mean Premise Tokens | Max Premise Tokens |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `legacy_v2` (`E2`) | `70` | `7` | `2` | `2` | `0` | `2` | `333.5` | `1008` |
| `v3.0` (`V3_cal_C12`) | `62` | `11` | `5` | `5` | `0` | `0` | `360.1` | `1008` |

## Key Diagnostic Takeaway

- **Silent cap truncation is NOT the dominant cause of `V3_cal_C12`'s 46 false negatives.** Rather, large multi-sentence procedural premises frequently exceed MNLI's typical training regime (`>512` tokens) and contain substantial surrounding text irrelevant to the atomic hypothesis, triggering DeBERTa's neutral collapse.
