# Third-Party Copyright Notices & Model Attributions

The original source code, verification harness, evaluation framework, and documentation in this repository are licensed under the [MIT License](LICENSE). Third-party materials used or referenced by this project remain the property of their respective copyright holders and are governed by their own license terms.

## 1. 3GPP / ETSI Technical Specification Excerpts

- **Location:** `existing_application/data/ts_38_*.txt` (`16` extracted plain-text files covering 3GPP TS 38.211, 38.212, 38.213, 38.214, 38.321, 38.322, 38.323, and 38.331 across Release 17 and Release 18).
- **Ownership:** Copyright © ETSI / 3GPP Organizational Partners (ARIB, ATIS, CCSA, ETSI, TSDSI, TTA, TTC). All rights reserved by the respective rights holders.
- **Usage Scope:** Included solely as non-commercial research and reproducibility excerpts for technical RAG verification research. Original official ETSI/3GPP DOCX and PDF specifications are not redistributed here and may be obtained directly from the [ETSI Standards Portal](https://www.etsi.org/standards) and [3GPP Portal](https://www.3gpp.org/specifications-technologies).

## 2. Pretrained Models & NLP Resources

Evaluations use unmodified, publicly released open-weight models downloaded from Hugging Face Hub at inference time (not redistributed in this repository):

| Resource | Upstream Source | Upstream License |
|---|---|---|
| `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli` | Moritz Laurer / Hugging Face | MIT License |
| `lytang/MiniCheck-Flan-T5-Large` | Liyan Tang et al. (EMNLP 2024) | Apache-2.0 / Flan-T5 terms |
| `BAAI/bge-large-en-v1.5`, `BAAI/bge-reranker-large`, `BAAI/bge-m3` | BAAI | MIT License |
| `NLTK` & `Punkt` / `punkt_tab` tokenizer models | NLTK Project | Apache-2.0 License |

## 3. Software Libraries

Core Python dependencies (including PyTorch, Transformers, Pydantic, NumPy, SciPy, scikit-learn, Matplotlib, Qdrant Client, FlagEmbedding, Google GenAI SDK, and pytest) are governed by their respective BSD, MIT, PSF, or Apache-2.0 licenses.
