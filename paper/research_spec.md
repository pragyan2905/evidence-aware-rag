# Research Specification

## Provisional Title
**Evidence-Aware Claim Verification and Risk-Calibrated Abstention for Technical Retrieval-Augmented Generation**

## Central Research Question
Can claim-level semantic evidence verification using a local Natural Language Inference (NLI) model, combined with deterministic checks over technical attributes (citations, unit-normalized quantities, parameter-value bindings, and specification releases), reduce unsupported answers in technical RAG systems while maintaining useful answer coverage?

## Hypotheses
- **H1 (Verification Precision):** Pairing claim-level NLI (`E2`) with deterministic technical attribute checks (`E3`) reduces selective risk and unsupported claim rate compared to both the original RAG baseline (`E0`) and deterministic checks alone (`E1`).
- **H2 (Complementary Failure Modes):** Deterministic checks catch parameter-to-value swaps and release-metadata mismatches that general-purpose NLI misses or misclassifies, whereas NLI catches semantic contradictions (e.g., negated normative rules) that deterministic rules miss.
- **H3 (Risk-Coverage Trade-off):** Rule-based selective answering (`ANSWER`, `PARTIAL_ANSWER`, `ABSTAIN`) reduces error rate among answered queries at a measurable coverage cost, yielding lower Area Under the Risk-Coverage Curve (AURC) than answering unconditionally.

## Scope Boundaries

### Retained from `domain_adapted_rag` (`25c2204`)
- Clause-aware hierarchical chunking (fixed in `existing_application/utils/chunking.py` for zero chunks > 400 tokens).
- `BAAI/bge-m3` dense (1,024-d) and sparse hybrid retrieval + Qdrant + RRF (`k=60`) + `BAAI/bge-reranker-v2-m3` cross-encoder reranking.
- Single fixed answer generator cached once per query (`E0`) so `E1`–`E3` verification experiments run reproducibly without repeated API calls.

### Added in `evidence-aware-rag`
- Dual-release 3GPP 38-series corpus (`Rel-17` + `Rel-18`, 16 files, 10,373 chunks).
- Component A (`claim_extraction.py`): deterministic atomic claim decomposition with inline citation preservation.
- Component B (`evidence_mapping.py`): strict per-claim evidence mapping (`mapped`, `partial`, `unassigned`, `invalid_citation`).
- Component C (`nli_verifier.py`): local `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli` semantic verification.
- Component D (`citation_check.py`, `numeric_check.py`, `entity_check.py`, `version_check.py`): explainable deterministic technical attribute checks.
- Component E (`abstention.py`): configurable rule-based `ANSWER` / `PARTIAL_ANSWER` / `ABSTAIN` policy.
- Reproducible evaluation suite (`metrics.py`, `statistical_tests.py`, `risk_coverage.py`, `calibration.py`, `run_experiments.py`, `plots.py`, `adversarial_eval.py`).

### Explicitly Excluded
- Foundation-model fine-tuning (LoRA/QLoRA/Unsloth), Mamba/SSM models, or training new embeddings/NLI models.
- Web search fallback (`DuckDuckGo`) and Redis semantic caching during controlled experiments.
- Frontend UI, OAuth authentication, rate limiting, and cloud deployment infrastructure.
- Multi-agent architectures or LLM-as-a-judge evaluation as gold truth.

## Honest Novelty Positioning
Individual techniques used here—atomic claim decomposition, NLI verification, deterministic guardrails, and selective abstention—are established in prior work. Our contribution lies in:
1. Combining local semantic NLI with parameter-binding, unit-aware, and release-consistency deterministic checks specifically designed for versioned technical standards.
2. Evaluating against a real dual-release (`Rel-17` + `Rel-18`) 3GPP corpus where cross-release retrieval naturally occurs, alongside hard in-domain unanswerable queries (unindexed 5GC/Security topics).
3. Isolating each verification mechanism (`E0`–`E3`) on fixed cached generations with human-verified claim labels, statistical intervals, and adversarial verifier stress tests.
