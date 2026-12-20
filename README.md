# Evidence-Aware RAG

Evidence-aware claim verification and risk-calibrated abstention for technical Retrieval-Augmented Generation (RAG) over 3GPP 5G NR specifications.

## Provenance

This research repository starts from a clean snapshot of the original application repository:

- **Original repository:** https://github.com/pragyan2905/domain_adapted_rag
- **Baseline commit:** `25c220405dd8d77ac9ddaadb243042855da40eb2` (`main`)
- **Original history:** Preserved untouched in `domain_adapted_rag`.

Frontend, authentication, rate limiting, Redis caching, cloud deployment scripts, and the 43 MB prebuilt `qdrant_storage/` binary directory were excluded to keep this repository focused on reproducible research experiments.

## Central Research Question

Can claim-level semantic evidence verification (using a pretrained local NLI model), combined with deterministic technical consistency checks (citations, numbers, entities/parameters, and release/version metadata), reduce unsupported answers in technical RAG systems while maintaining useful answer coverage?

## Planned Experimental Configurations

| ID | Configuration |
|---|---|
| `E0` | Existing RAG baseline (cached generations, web fallback disabled) |
| `E1` | Baseline + deterministic checks |
| `E2` | Baseline + local NLI claim verification |
| `E3` | Baseline + local NLI + deterministic checks + abstention policy |

## Repository Layout

```text
evidence-aware-rag/
├── existing_application/   # Retained baseline RAG backend, corpus, and reference evals
├── research/
│   ├── data/               # Processed corpus, questions, and human-verified gold labels
│   ├── verification/       # Claim extraction, evidence mapping, NLI, deterministic checks, abstention
│   ├── evaluation/         # Metrics, experiment runner, risk-coverage, stats, calibration
│   ├── experiments/        # E0-E3 experiment scripts
│   └── results/            # Raw outputs, tables, and figures
├── paper/                  # Literature review, methodology, experiment notes, and paper draft
└── tests/                  # Unit tests for deterministic checks, NLI, and chunking
```

## Out of Scope

- QLoRA / model fine-tuning / Mamba experiments
- Frontend, OAuth, quotas, and Redis caching benchmarks
- Web search fallback during principal controlled experiments
- Multi-agent orchestration
