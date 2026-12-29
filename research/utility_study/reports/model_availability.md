# Model Availability & Runtime Profile

- **Environment:** Python `3.13.5`, `macOS-15.5-arm64-arm-64bit-Mach-O`, `arm64`.
- **`DeBERTa-v3-base-mnli-fever-anli`:** **AVAILABLE (cached locally)** | rev `6f5cf0a2b59cabb106aca4c287eed12e357e90eb` | load `2061.3 ms` | device `cpu`.
- **`lytang/MiniCheck-Flan-T5-Large`:** **NOT CACHED LOCALLY (adapter & tests ready)**
  - Offline check detail: `OSError: We couldn't connect to 'https://huggingface.co' to load the files, and couldn't find them in the cached files.
Check your internet connection or see how to run the library in offline mode at 'https://huggingface.co/docs/transformers/installation#offli`
  - **To enable online caching later:** run `python3 -c "from research.utility_study.verifiers.minicheck_adapter import MiniCheckVerifierAdapter; m=MiniCheckVerifierAdapter(local_files_only=False); m.load()"` once with internet access.
