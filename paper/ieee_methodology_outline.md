# IEEE Conference Paper — Methodology Outline (Real Implemented v3 Architecture)

> Reflects the **actual implemented code** across frozen **v2** (`research/verification/`, commit `8d24db9`, SHA-256 `8ab8267d...`) and isolated **v3** (`research/v3/`, branch `v3-architecture`), keeping development diagnostics strictly separated from independent held-out evaluation.

## I. Introduction & Problem Formulation
- Technical-domain RAG (3GPP Rel-17 / Rel-18 specifications) suffers from silent factual/attribute errors: wrong entity/parameter binding, unit/boundary slips, normative modality drift (`shall` vs `may`), omitted nested conditions, and cross-release version confusion (e.g., `Q-028` case study).
- Empirical motivation from frozen v2 (`n=30` held-out `test`, `126` claims): while v2 rejected `4/4` unanswerable questions, rigid deterministic vetoes + `min_supported_ratio=1.0` caused `23/26` (`88.5%`) false abstentions and lower claim accuracy than standalone DeBERTa NLI (`−0.1429`, 95% grouped CI `[−0.2672, −0.0250]`), with `18/27` lost supported claims entailed by v2's own NLI.

## II. System Architecture
1. **Fixed Hybrid Retrieval Backbone (Preserved):** Clause-aware chunking across 8 3GPP specs × 2 releases (`16` files), BGE-M3 dense/sparse + RRF + BGE cross-encoder reranking (`top_k=5`, `max_context_tokens=4000`, `web_fallback=False`), local Qdrant index.
2. **B1 — Deterministic Question Requirement Extraction (`research/v3/question_requirements.py`):** Parses entities, parameters, numeric terms, releases, clauses, conditions, and interrogative subquestions (preserving coordinated `'and'` phrases) without LLM calls or gold inputs; classifies claims as `essential`, `supporting`, `auxiliary`, `header`, or `role_uncertain`.
3. **B2 — Context-Preserving Claim Extraction (`research/v3/context_extractor.py`):** Stores verbatim `raw_text`, char offsets, quote/list citation propagation, inherited metadata kept strictly separate from generated text, and parent/branch dependency links (`extraction_version="v3.0"`).
4. **B6 — Conservative Evidence Mapping (`research/v3/evidence_mapper.py`):** Prioritizes valid cited chunks; searches compatible `selected_evidence` fallbacks by release/spec/clause/identifier; preserves conjunctive multi-chunk sets; keeps `citation_failure` orthogonal to factual support.
5. **B3 — NLI-First Fusion (`research/v3/nli_first_fusion.py`):** Primary semantic scorer is cached local `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli` with scope-safe v3 aggregation (replacing blind v2 `contradiction_precedence`). Five aligned high-precision deterministic safeguards (release, numeric, non-circular entity/parameter, modality, conditional scope) yield an exhaustive 11-rule, 9-state verdict taxonomy; procedural `extraction_uncertainty` blocks silent NLI override.
6. **B4 — Bounded Disagreement-Triggered Rechecking (`research/v3/disagreement_recheck.py`):** Maximum 1 fallback pass, `<= 4` deduplicated compatible windows, median (never max) entailment aggregation, preserves compatible contradictory windows, caches `(model_revision, premise, hypothesis, max_length)`.
7. **B5 — Dependency-Aware Selective Answering (`research/v3/selective_answering.py`):** Replaces global `min_supported_ratio=1.0` with requirement-driven `answer` / `partial_answer` / `abstain`, transitive dependency closure, explicit unresolved disclosure, and auxiliary claim pruning without blocking essential verified facts.

## III. Evaluation Methodology & Statistical Protocol
- Strict fail-closed annotation integrity (`claim_hash`, `extraction_version`, `span_start`, duplicate/missing/unexpected checks, benchmark/cache pairing).
- Independent per-configuration policy parameters (no silent threshold propagation across baselines).
- Separate reporting of claim verification, actual emitted answer faithfulness, full-answer correctness, valid vs incorrect partial answers (auxiliary-only gets zero credit), false abstention, unanswerable rejection, **micro vs macro** strict completeness, supplementary joint gold-claim coverage, original vs repaired citation attribution, and verification vs end-to-end RAG latency.
- Clustered paired bootstrap `95%` CIs (`source_group` resampled) + exploratory unadjusted McNemar p-values; `AURC` never compared across differing coverage spans; Clopper–Pearson exact upper bounds ($1 - \delta^{1/n}$, e.g. $52.71\%$ for `0/4`) with Bonferroni/LTT adjustment for policy selection.

## IV. Fair Experimental Ladder & Separate Interventions
- Matched-policy ablations: `E0`, `E1`, `E2`, `E5_v2` (historical frozen), `NLI_policy`, `NLI_recheck`, `V3_base`, `V3_full`.
- Separate optional interventions: constrained generation prompt (`orig_v1` vs `constrained_v3`), DOCX/PDF structure-recovery sidecar (not yet built; `0` `.docx`/`.pdf` in repo).
- Controlled diagnostic stress benchmark (`187` `draft_unverified` cases, `21` source-clause clusters) kept strictly separate from natural evaluation.
- Fresh uncontaminated natural benchmark (`20` calibration + `40` held-out test, excluding all previous `60` + `12` legacy + `187` stress clauses) reserved for independent v3 evaluation.

## V. Known Limitations & Threats to Validity
- Flattened `.txt` bullet indentation and stripped inline math symbols (handled via explicit `extraction_uncertainty`).
- Single-human-reviewer annotations prior to multi-annotator κ study; small sample sizes (`n=20–40`) yield wide finite-sample uncertainty intervals.
- All v3 design decisions were informed by post-hoc v2 analysis on the original `60`-question benchmark; only the fresh uncontaminated benchmark can establish independent v3 generalization.
