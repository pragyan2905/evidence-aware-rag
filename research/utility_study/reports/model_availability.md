# Model Availability & Runtime Profile

- **Environment:** Python `3.13.5`, `macOS-15.5-arm64-arm-64bit-Mach-O`, `arm64`.
- **`DeBERTa-v3-base-mnli-fever-anli`:** **AVAILABLE (cached locally)** | rev `6f5cf0a2b59cabb106aca4c287eed12e357e90eb` | load `3845.98 ms` | device `cpu`.
- **`lytang/MiniCheck-Flan-T5-Large`:** **AVAILABLE (cached locally, official protocol)** | pinned rev `96eafd01cee2d16cf81aaa2fb226b14f422a37b3` | load `1698.22 ms`.
  - Official format: `predict: {doc}</s>{claim}`, decoder start token `0`, label token IDs `[3, 209]` (`3`=no support, `209`=support), word-count chunking (`500` words, max aggregation).
  - Official model-card examples passed: **`True`** (`2/2`).
  - Previous incorrect prompt/token smoke-test results archived at `research/utility_study/results/archives/minicheck_smoke_test_pre_official_fix_archive.json`.
