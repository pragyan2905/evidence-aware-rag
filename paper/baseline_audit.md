# Baseline Audit and Fixes

This document records the defects found in the original `domain_adapted_rag` baseline (commit `25c220405dd8d77ac9ddaadb243042855da40eb2`) and the minimal fixes applied before starting the new claim-verification research experiments.

## Corpus Chunking Before vs. After

Root cause: `fetch_3gpp.py` joins Word paragraphs with single newlines (`\n`), while the original `ClauseAwareChunker._split_oversized` split only on blank lines (`\n\n`). Long clauses (such as ASN.1 definitions) were never split and exceeded the BGE-M3 8,192-token limit.

Fix (`existing_application/utils/chunking.py`):
- Recursive splitting hierarchy: `\n\n` → `\n` → sentence boundaries → word boundaries → hard character cap.
- Deterministic UUIDv5 `chunk_id` derived from `(ts_number, release_version, clause_id, part_index, sha256(content)[:16])` so re-indexing always produces identical identifiers.

| Metric | Before (Original) | After (Fixed) |
|---|---:|---:|
| Specifications | 8 (3GPP Rel-17, 38-series) | 8 (3GPP Rel-17, 38-series) |
| Total characters | 5,333,693 | 5,333,693 |
| Total chunks | 1,744 | 4,578 |
| Mean tokens / chunk | 754.0 | 280.8 |
| Median tokens / chunk | 131.0 | 354.0 |
| Max content tokens | 140,246 | 400 |
| Chunks > 400 tokens | 493 | 0 |
| Embedded chunks > 8,192 tokens | 20 | 0 |
| Duplicate chunk IDs | — (random UUIDv4) | 0 (deterministic UUIDv5) |

Raw per-spec statistics are saved in `research/results/tables/corpus_stats_rel17.json`.

## Other Baseline Fixes Applied

| File | Original Defect | Fix |
|---|---|---|
| `existing_application/pipeline/step05_filtering.py` | `MIN_FUSION_SCORE = 0.005` was below the lowest possible RRF score (`1/80 = 0.0125`), so nothing was ever pruned. | Raised threshold to `0.013`, added `MAX_CANDIDATES = 25`, and logged counts via `trace_step`. |
| `existing_application/services/embed_bge.py` | Silently fell back to remote API, zero vectors (`[0.0] * 1024`), and CRC32 sparse hashes on local load failure. | Added `strict_local=True` default so missing local models raise `RuntimeError` immediately. |
| `existing_application/services/rerank_bge.py` | Silently fell back to remote API or word-overlap heuristic on failure. | Added `strict_local=True` default so missing local models raise `RuntimeError` immediately. |
| `existing_application/pipeline/step12_guardrails.py` | Included web chunks (`release_version="Unknown"`) in release-conflict detection, producing false conflicts on mixed sources. | Restricted release-conflict check to `SourceType.CORPUS` chunks with known releases. |
| `existing_application/pipeline/step07_selection.py` | Comment described the sigmoid of mean reranker logits as "Calibrated Confidence Score". | Updated comment to clarify it is a heuristic retrieval score, not a calibrated probability. |
| `existing_application/services/llm_gemini.py` | Hardcoded default `gemini-3.5-flash-lite` vs. README naming `Gemini 2.5 Flash`. | Reads model name from `GEMINI_MODEL` env var while keeping original default explicit. |

## Intentionally Left Unchanged in `existing_application/`

To keep `E0` vs. `E1`–`E3` ablations fair:
- `step12_guardrails.py` still retains the original raw regex numeric substring check as the `E0` baseline check. Upgraded numeric/entity/claim verification lives under `research/verification/`.
- `step01` sub-queries, `step09` web fallback, and `step10` permissive abstention are kept intact inside `existing_application/` as historical baseline code; controlled research experiments disable web fallback and implement new abstention rules in `research/`.

## Reproduce These Checks

```bash
# Run unit tests for all baseline fixes
python3 -m pytest tests/ -v

# Recompute and save Rel-17 corpus chunk statistics
python3 existing_application/scripts/validate_corpus.py
```

Environment noted during audit:
- Hardware: Apple Silicon M4, 16 GB unified memory
- System Python: `3.13.5` (report used `3.11`; pin exact ML dependencies inside a dedicated venv before installing PyTorch / `FlagEmbedding` / `transformers`)
