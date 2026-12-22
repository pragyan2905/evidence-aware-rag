# Experimental Setup

## 1. Hardware & Software Environment
- **Machine:** Apple MacBook Air (Apple Silicon M4), 16 GB unified memory, macOS
- **Python:** `3.13.5`
- **Core pinned versions (`requirements.txt`):**
  - Retrieval & vector store: `FlagEmbedding==1.4.2`, `qdrant-client==1.20.1`
  - Verification NLI: `torch==2.10.0`, `transformers==5.27.1`, `sentencepiece==0.2.3`, `protobuf==6.33.4`, `safetensors==0.8.0`
  - Evaluation & visualization: `numpy==2.5.5`, `scipy==1.17.0`, `scikit-learn==1.8.0`, `matplotlib==3.10.8`, `pytest==8.3.4`
  - Baseline generator SDK: `google-genai==3.12.0`

## 2. Dual-Release 3GPP Corpus (`Rel-17` + `Rel-18`)
We index eight 5G NR 38-series specifications across **both Release 17 and Release 18** (16 files total, downloaded from `ftp.3gpp.org`; Release 18 SHA-256 provenance recorded in `research/data/raw/manifest_rel18.json`):
- **PHY:** TS 38.211, TS 38.212, TS 38.213, TS 38.214
- **Layer 2:** TS 38.321 (MAC), TS 38.322 (RLC), TS 38.323 (PDCP)
- **Layer 3:** TS 38.331 (RRC)

After fixing `ClauseAwareChunker` (`max_tokens=400`, `min_tokens=30`, recursive splitting + deterministic UUIDv5 IDs), corpus validation (`research/results/tables/corpus_stats_rel17_rel18.json`) yields:
- **Total text:** `12,181,376` characters
- **Total indexed chunks:** **`10,373`** (`4,578` Rel-17 + `5,795` Rel-18)
- **Mean / Median / Max tokens:** `286.7` / `359.0` / `400`
- **Chunks > 400 tokens:** `0` (down from 493 on Rel-17 alone)
- **Embedded chunks > 8,192 tokens:** `0` (down from 20)
- **Duplicate chunk IDs:** `0`

Core network (`TS 23.501`/`23.502`) and security (`TS 33.501`) specifications are intentionally **excluded** from the index to provide realistic in-domain unanswerable queries for abstention testing.

## 3. Fixed Retrieval & Generation Baseline
Across all primary experiments (`E0`–`E3`), the following remain strictly fixed:
- **Embeddings:** `BAAI/bge-m3` (FP16, 1,024-d dense + sparse lexical weights, `strict_local=True`)
- **Vector Index:** Embedded local Qdrant (`./qdrant_storage`), hybrid dense + sparse search (`limit=20` each)
- **Fusion & Filtering:** RRF (`k=60`), minimum fusion score `0.013`, max candidates `25`
- **Reranking & Selection:** `BAAI/bge-reranker-v2-m3` (FP16, `strict_local=True`), top-5 chunks within `4,000` tokens (`score >= -2.0`)
- **Web fallback & semantic cache:** Disabled (`web_fallback=False`, no Redis cache)
- **Generation caching (`research/experiments/baseline_cache.py`):** Retrieval and baseline LLM generations (`gemini-3.5-flash-lite` via `google-genai`) are cached once to JSONL so all verification configurations evaluate identical evidence and prose.

## 4. Experimental Configurations (`E0`–`E3`)
| ID | Configuration | Deterministic Checks | Local NLI | Abstention Gate |
|---|---|---|---|---|
| `E0` | Existing RAG baseline (`step12_guardrails.py`) | Legacy substring + corpus release check | No | Legacy `step10` only |
| `E1` | Baseline + Component D + Component E | Yes (citation, numeric, entity, version) | No | Yes |
| `E2` | Baseline + Component C + Component E | No (mapping status only) | Yes (`DeBERTa-v3-base`) | Yes |
| `E3` | Full proposed verification (`A`–`E`) | Yes | Yes (`DeBERTa-v3-base`) | Yes |

## 5. Metrics & Statistical Testing
- **Claim-level:** Claim support precision, recall, F1; unsupported claim rate among accepted claims; citation precision; numeric grounding error rate (`research/evaluation/metrics.py`).
- **Answer-level selective prediction:** Answer coverage, selective risk ($\text{error} \mid \text{answered}$), false abstention rate on answerable queries, abstention accuracy, and Area Under the Risk-Coverage Curve (AURC via `research/evaluation/risk_coverage.py`).
- **Efficiency:** Mean, median, and p95 verification latency (ms) on Apple Silicon M4 after one warmup pass.
- **Statistical inference:** Paired bootstrap 95% confidence intervals (`n_boot=2000`, `seed=42`) for metric differences and exact two-sided McNemar tests for paired binary outcomes (`research/evaluation/statistical_tests.py`).
- **Calibration (optional, reported separately):** AUROC, AUPRC, Brier score, and ECE (`research/evaluation/calibration.py`), with any `LogisticRegression` calibrator fit strictly on the `calibration` split and evaluated on the `test` split.

## 6. Completed Pre-Benchmark Controlled Adversarial Check
Before running on human-verified RAG generations, all configurations were stress-tested on a 12-case controlled verifier suite (`research/experiments/adversarial_eval.py`, `research/results/tables/adversarial_eval.json`) covering 10 adversarial perturbations plus 2 positive controls (`52/52` unit tests passing). Figures are generated automatically via `research/evaluation/plots.py`.
