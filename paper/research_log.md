# Research Log and Methodology Decision Ledger (`evidence-aware-rag`)

> **Purpose:** Central, continuously updated trace of all architectural decisions, heuristics, thresholds, assumptions, limitations, experimental controls, failed attempts, and validation states from initial baseline audit (`a12582b`) through Verifier Step 3 (`modality_verification.py`).
>
> **Methodological Commitment:** All numeric thresholds and confidence heuristics below are documented **honestly as observed**—where a constant is a manually chosen initial heuristic rather than a statistically calibrated parameter, this log explicitly marks it as uncalibrated and identifies the required validation/sensitivity experiment.

---

## 1. Design Decisions (`LOG-01` – `LOG-07`)

### `LOG-01` Separate Research Repository + Read-Only `legacy-baseline` Preservation (`a12582b`–`62d79e6`)
- **Decision:** Forked the original project (`pragyan2905/domain_adapted_rag`, commit `25c220405dd8d77ac9ddaadb243042855da40eb2`) into a clean research repository with original backend modules under `existing_application/` and all new verification, benchmark, and evaluation code isolated under `research/` and `paper/`.
- **Why chosen:** Preserves the exact original retrieval (`BAAI/bge-m3`, hybrid dense/sparse Qdrant, RRF, `BAAI/bge-reranker-v2-m3`) and baseline guardrail path (`step12_guardrails.py`) so `E0` vs `E1`–`E3` ablations isolate only the verification contribution.
- **Alternatives rejected:** Rebuilding the RAG retriever or rewriting `existing_application/` in place, which would confound verification improvements with retrieval changes and destroy reproducibility against the reported baseline.

### `LOG-02` Dual-Release Indexed Corpus (`Rel-17` + `Rel-18`, Excluding External Specs) (`2f96a0b`)
- **Decision:** Expanded the eight 3GPP 38-series specifications (`TS 38.211`–`38.214`, `38.321`–`38.323`, `38.331`) to include both `Rel-17` and `Rel-18` (16 `.txt` files, `12,181,376` chars, `10,373` chunks), while intentionally keeping core network (`TS 23.501`/`23.502`), security (`TS 33.501`), RF (`TS 38.101-1`, `38.133`), and measurement (`TS 38.215`, `37.324`) specs out of the index.
- **Why chosen:** Provides controlled within-corpus release evolution pairs (`Rel-17` vs `Rel-18`) plus realistic out-of-index cross-references for testing evidence insufficiency and release leakage.
- **Alternatives rejected:** Indexing the entire 3GPP archive (would require hardware/latency overhead outside MacBook Air M4 16 GB budget and remove natural external-spec abstention test cases).

### `LOG-03` Deterministic Zero-Cost Claim Extraction & Strict Citation Mapping (`a1d9328`, `db5e418`)
- **Decision:** Implemented rule-based atomic claim extraction (`research/verification/claim_extraction.py`) preserving decimal clause IDs, abbreviations, and inline UUID citations, paired with strict per-claim evidence mapping (`research/verification/evidence_mapping.py`) that binds each claim **only** to its cited chunk(s).
- **Why chosen:** Zero paid API dependency, bit-for-bit reproducibility across verification runs, and prevents masking citation misattribution by feeding the entire retrieved context window to downstream NLI.
- **Alternatives rejected:** LLM-based claim decomposition (introduces paid API / non-determinism and circular LLM-judge dependency). *Note:* `claim_extraction.py` retains `method` extensibility for future offline comparison.

### `LOG-04` Local Pretrained NLI Model Selection (`77068c4`, `35b3cae`)
- **Decision:** Selected `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli` (`~184M` params, MIT license, `mps`/CPU execution) with strict `premise = evidence_chunk`, `hypothesis = claim_text`, `max_length = 768`, and `truncation = "only_first"`. Label indices are dynamically mapped via `resolve_label_map(id2label)`.
- **Why chosen:** Already cached locally (`~/.cache/huggingface/hub/`), fits comfortably in 16 GB unified memory alongside retrieval models, trained on factual + adversarial NLI (`MNLI + FEVER + ANLI`), and avoids unverified NLI checkpoints.
- **Alternatives rejected:**
  - Paying/calling a second LLM as a judge (violates non-circular, zero-cost verification principle).
  - Fine-tuning a domain NLI model (explicitly excluded from research scope; would require labeled NLI training pairs and risk overfitting the small corpus).
  - `cross-encoder/nli-deberta-v3-small` (`~44M`): retained in plan (`paper/verifier_implementation_plan.md`) only as an optional latency ablation if needed, avoiding speculative downloads.

### `LOG-05` Preservation of Original `E1` Deterministic Verifier Alongside Incremental 6-Attribute Verifier (`4ce117a`, `22a4dfe`)
- **Decision:** Retained the initial heuristic verifier (`citation_check.py`, `numeric_check.py`, `entity_check.py`, `version_check.py`, `deterministic_checks.py`) intact as the `E1` baseline, while implementing the upgraded 6-attribute verifier (`entity`, `parameter`, `value`, `unit`, `condition`, `modality`) incrementally (`attribute_extractor.py` in Step 1 `22a4dfe`, Steps 2–7 following sequentially).
- **Why chosen:** Allows clean ablation between naive entity/number co-occurrence (`E1`), NLI-only (`E2`), and relational attribute-aware verification.

### `LOG-06` Four-Way Attribute Binding Verdict Taxonomy (`22a4dfe`)
- **Decision:** `verify_entity_parameter_binding()` (`research/verification/attribute_extractor.py`) outputs a 4-way `BindingStatus` (`matched`, `mismatch`, `missing_evidence`, `extraction_uncertain`) rather than a binary pass/fail.
- **Why chosen:** Distinguishes real factual contradictions (entity swap, parameter swap, conflicting value/unit) from unstated parameters (`T319` absent in evidence) and syntactic extraction uncertainty (stripped `.docx` equations, leading pronouns, unsplit competing entities+quantities), preventing uncertain parses from generating spurious mismatch abstentions.

### `LOG-07` Representing Release-Unqualified Ambiguous Queries via `partial_answer` (`27e63f0`, `5fbae2e`)
- **Decision:** Kept `DecisionType` at `{answer, partial_answer, abstain}` (`research/verification/schemas.py`) and annotated release-unqualified evolution items (`Q-010`, `Q-019`, `Q-029`, `Q-049`) as `evidence_sufficiency = "ambiguous"`, `expected_behavior = "partial_answer"`, and `secondary_tags = ["release_version_sensitive", ...]` with `version_difference = True`.
- **Why chosen:** Avoids schema churn across downstream abstention/evaluation modules before Step 7, while explicitly documenting the semantic limitation in `research/data/gold_labels/annotation_guidelines.md` (namely that `partial_answer` stands in for a dedicated `clarify` / release-qualified comparison response).

---

## 2. Heuristics, Thresholds, and Scoring Parameters (`LOG-08` – `LOG-13`)

> **Important:** None of the thresholds or weights below have been statistically calibrated on a held-out calibration set yet. Every manually selected value is listed with its honest rationale.

| Log ID | Constant / Parameter | Value | Location | Rationale & Justification Type | Calibration / Validation Status |
|---|---|---|---|---|---|
| `LOG-08` | `max_tokens`, `min_tokens`, char/token heuristic | `400`, `30`, `len(text)//4` | `existing_application/utils/chunking.py:31-38` | Original baseline design budget (`400` tokens target per clause, merge `<30` token stubs; fast heuristic avoids tokenizer overhead during chunking). | Post-fix Rel-17+18 chunk distribution verified (`max=400`, `0` oversized chunks); retrieval quality vs chunk size not ablated. |
| `LOG-08` | `MIN_FUSION_SCORE`, `MAX_CANDIDATES`, RRF `k` | `0.013`, `25`, `60` | `existing_application/pipeline/step05_filtering.py:5-8` | Standard RRF `k=60`; `0.013 > 1/(60+20)=0.0125` prunes tail hits appearing in only 1 retriever (`ranks 17–20`) while keeping all dual-list hits (`>=0.025`). | Manual analytical fix for dead `0.005` threshold; unit-tested (`test_step05_filtering.py`); retrieval recall impact not re-tuned. |
| `LOG-08` | Selection `score_threshold`, sigmoid scale | `-2.0`, `0.5`, fallback `{0.75, 0.70, 0.50}` | `existing_application/pipeline/step07_selection.py:10,56`, `step11_generation.py:83-87` | Retained from original baseline (`BAAI/bge-reranker-v2-m3` logit cutoff `-2.0`; `sigmoid(0.5 * mean_logit)`). | **Uncalibrated heuristic retrieval score** (relabeled in `45d2f89` so it is never claimed as a probability). |
| `LOG-08` | Numeric match `rel_tol`, `abs_tol` | `1e-4`, `1e-9` | `research/verification/numeric_check.py:155` | Tolerates floating-point representation drift during unit conversions (e.g., `0.1 s == 100 ms`) while rejecting genuine numeric differences (`15` vs `15.1`). | Unit-tested on conversion cases (`test_deterministic_checks.py`, `test_attribute_extractor.py`). |
| `LOG-08` | `_BINDING_WINDOW_CHARS` | `55` | `research/verification/entity_check.py:39` | Manually chosen local character window for original baseline `entity_check.py` (approx. 8–10 words around an entity inside a split clause). **Arbitrary initial choice.** | Unit-tested on `dev` adversarial pairs; not swept (superseded in Step 1 by syntactic clause + list + stack binding in `attribute_extractor.py`). |
| `LOG-09` | NLI `max_length`, `truncation` | `768`, `"only_first"` | `research/verification/nli_verifier.py:130,175` | Raised from `512` (where long 3GPP premises truncated claims) to `768` tokens (~2x chunk size) with premise-only truncation so the claim hypothesis is never cut off. | Verified empirically during `dev_pilot` inspection (`35b3cae`); fits DeBERTa-v3 relative positional embeddings on M4 16 GB. |
| `LOG-09` | Claim-level NLI aggregation precedence | `CONTRADICTION > ENTAILMENT > NEUTRAL` | `research/verification/nli_verifier.py:72-96` | Conservative reliability design choice: if any cited chunk directly contradicts a claim, contradiction takes precedence over another chunk's entailment. | Unit-tested (`test_nli_verifier.py`); does not yet disambiguate `Rel-17` vs `Rel-18` across two cited chunks (handled in Step 5). |
| `LOG-10` | `version_check` multi-release policy | Informational only (`version_conflict_evidence` not emitted automatically) | `research/verification/version_check.py:61-75` | Observed in `dev_pilot` (`35b3cae`): retrieving both `Rel-17` and `Rel-18` chunks that state the **same** rule is valid corroboration, not a conflict. Automatic flagging would cause unnecessary abstentions. | Tested in `test_deterministic_checks.py`; release-aware conflict detection when claims/evidence actually diverge is deferred to Step 5. |
| `LOG-11` | `min_supported_ratio`, `abstain_on_critical_failure` | `0.5`, `True` | `research/verification/abstention.py:74-75`, `pipeline.py:45-46` | Default selective answering cutoffs: abstain immediately on any contradicted/swapped critical claim; otherwise require `>= 50%` supported claims for `partial_answer`. **Manually chosen initial cutoff.** | Unit-tested (`test_abstention.py`); `risk_coverage.py` sweeps `{0.0, 0.25, 0.5, 0.75, 1.0}` for empirical selection strictly on `calibration` in Stage 4. |
| `LOG-12` | `DEFAULT_CONFIDENCE_THRESHOLD` & binding confidence formula | `0.6`, `base=0.90`, penalties `{-0.45, -0.40, -0.35}`, actor-inherit `0.85` | `research/verification/attribute_extractor.py:139,409-424,598` | **Manually chosen, uncalibrated extraction-certainty gate** (NOT a calibrated probability of factual correctness). Separates clean parses (`0.85–0.90`) from uncertain parses (`<= 0.50`, e.g., stripped equations `-0.45`, leading pronouns `-0.45`, unsplit competing entity+quantity ties `-0.40`, actorless/paramless `-0.35`) so uncertain parses return `EXTRACTION_UNCERTAIN` instead of false `MISMATCH`. | Tuned/verified on `dev` `Q-001`–`Q-005` + synthetic mutations (`test_attribute_extractor.py`). **Requires sensitivity analysis** in Step 7 on `dev`/`calibration` (must not be called calibrated). |
| `LOG-12` | Lexical compatibility thresholds (`_entities_compatible`, `_parameters_compatible`, `_values_compatible`) | `>= 0.75`, `>= 0.65`, `>= 0.75` | `research/verification/attribute_extractor.py:216,238,655` | Minimum non-stopword token overlap ratios (`|A∩B| / min(|A|,|B|)` for entity/parameter phrases after contrasting-qualifier veto; `|A∩B| / max(|A|,|B|)` for symbolic RHS values). **Manually chosen initial heuristics.** | Tested on `dev` phrasing variations (`Q-001`–`Q-005`); subject to sensitivity check during Step 7. |
| `LOG-13` | `near_dup_threshold` (`validate_benchmark_dataset`) | `0.85` | `research/data/benchmark_schema.py:195` | Token-Jaccard similarity warning threshold to flag near-duplicate benchmark questions across or within splits. **Initial heuristic choice.** | Run across all `60` structured + `12` legacy questions (`0` warnings/errors). |
| `LOG-13` | `alpha_ratio >= 0.65`, `0.45 <= sim <= 0.98` | `0.65`, `[0.45, 0.98]` | `research/data/extract_benchmark_candidates.py:64,94` | Filters TOC stubs/ASN.1 punctuation blocks (`alpha_ratio`) and excludes either identical (`>0.98`) or renumbered/unrelated (`<0.45`) clauses when mining `Rel-17` vs `Rel-18` diffs. | Heuristic data-mining filter; all mined items are manually reviewed before inclusion in `Q-001`–`Q-060`. |
| `LOG-13` | `n_bins=10` (ECE), `n_boot=2000`, `alpha=0.05` | `10`, `2000`, `0.05` | `research/evaluation/calibration.py:25`, `statistical_tests.py:16-17` | Standard 10-bin ECE, 2,000 paired bootstrap resamples (`seed=42`), 95% two-sided confidence intervals. | Unit-tested with synthetic binary inputs (`test_calibration_and_runner.py`, `test_evaluation_metrics.py`). |
| `LOG-14` | `_INEQ_CUES` prefix scan (`90` chars), `rel_tol=1e-4`, Part B `missing_unit` vs `dimension_mismatch` | `90` chars, `1e-4`, `abs_tol=1e-9` | `research/verification/numeric_consistency.py:92,475,695` | Longest/negated-first cue priority (`does not exceed` before `exceed`) within `90` chars left of a quantity (truncated at `:`), distinguishing `missing_unit` (`unitless` vs physical unit) from true `dimension_mismatch` (`time_ms` vs `freq_mhz`), and exact-vs-bound strengthening/weakening. **Initial heuristic window (`90` chars) is uncalibrated.** | Unit-tested (`test_numeric_consistency.py`, `5/5` tests on `dev` + mutations). Pending sensitivity sweep on window width and boundary strictness in Step 7. |
| `LOG-15` | `_ACTION_MATCH_THRESHOLD`, modality confidence gate, deontic strength ranks | `0.50`, `0.60`, pos `{1,2,3}` / neg `{1,2,3}` | `research/verification/modality_verification.py:204,782` | Action-bound `(entity, modal_category, polarity, verb, object)` matching with verb morphology normalization; ranks action similarity strictly before agreement status; separates `polarity_reversal`, `unsupported_strengthening`, `unsupported_weakening`, and `negation_scope_mismatch`. **Cutoffs `0.50`/`0.60` and heuristic ordinal ranks are uncalibrated initial choices.** | Unit-tested (`test_modality_verification.py`, `4/4` tests on `dev` + mutations). Pending sensitivity sweep on `_ACTION_MATCH_THRESHOLD` in Step 7. |

---

## 3. Assumptions

1. **Corpus Text Extraction:** Assumes `existing_application/scripts/fetch_3gpp.py` `.docx` -> `.txt` extraction preserves plain prose, numbered RRC sub-steps (`1>`, `2>`, ...), and bullet lists cleanly, while Word OMML equations may be silently dropped leaving double whitespace (`_STRIPPED_EQUATION_RE`). Clauses reliant on missing OMML equations were excluded from `Q-001`–`Q-060` and flagged as `EXTRACTION_UNCERTAIN` if encountered.
2. **Closed-World Corpus Boundary:** Assumes answerability and insufficiency are judged strictly against the **indexed 8 specs in Rel-17 and Rel-18**, so external normative deferrals (`TS 38.133`, `38.101-1`, `38.215`, `38.306`, `37.324`, `23.501`, `33.501`) are legitimately unanswerable (`insufficient_evidence`).
3. **Citation Fidelity at Claim Level:** Assumes verifiable answers attach chunk UUIDs (`[uuid]`) inline or sentence-finally; uncited claims are treated as `UNASSIGNED` (`evidence_mapping.py`) rather than credited to uncited passages in the context window.
4. **3GPP Technical Grammar in Step 1:** `attribute_extractor.py` assumes entities/parameters appear via known 3GPP naming conventions (timers `T\d{3,4}`, `SRB/DRB/FR/BWP`, hyphenated camelCase IEs, listed actor tokens) and that list headers ending in `:` scope subsequent `-`/`*`/`•` items until the next non-bullet sentence period.
5. **Version Evolution Semantics:** Assumes differences between `Rel-17` and `Rel-18` on the same `(ts_number, clause_id)` reflect **standard specification evolution**, not factual self-contradictions—requiring release qualification rather than binary contradiction labeling.
6. **Zero Contradiction Fabrication:** Assumes a technical standard corpus may contain `0` genuine within-release factual self-contradictions; natural benchmark evaluation reports `contradictory_evidence = 0` while controlled contradiction testing is handled separately in synthetic `StressTestItem` suites.

---

## 4. Limitations

1. **Benchmark Annotation Status (`CRITICAL`):** All `60` natural benchmark questions (`Q-001`–`Q-060` across `pilot10`, `batch20`, `batch30`) and the `12` legacy `dev_pilot` items currently hold `annotation_status = "draft_unverified"` (`verified_by = "pending_human_verification"`). Quantitative evaluation metrics on the real RAG pipeline remain blocked on manual verification against official 3GPP specs.
2. **Stepwise Pending Verifier Capabilities (Steps 4–7):**
   - `attribute_extractor.py`, `numeric_consistency.py`, and `modality_verification.py` (Steps 1–3) do **not** yet perform full nested conditional-scope completeness verification (`except`, `unless`, `else` omission checks beyond `condition_hint` tracking) or cross-release semantic conflict rules; those remain scheduled for Steps 4–5 before NLI + combined abstention integration in Steps 6–7.
   - Worded number quantities without digits (`"one octet"`, `"four bandwidth parts"`) and multi-hop symbolic algebraic substitution (`CEIL(N/2)`, `6+Y bits`) are intentionally classified as unparsed / `EXTRACTION_UNCERTAIN` in Step 2 rather than guessed.
   - In Step 3, `DESCRIPTIVE_POS` indicative summaries (`"UE clears VarRLF-Report"`) are allowed to align with `MANDATORY` evidence (`"UE shall: 2> clear VarRLF-Report"`) to avoid false positives on accurate technical summaries (e.g. `Q-010_C1`), meaning plain indicative omissions of optional/conditional cues rely on Step 4 (`condition_check`) and Step 6 (`NLI`) when relevant.
   - `run_experiments.py` lines `74` & `137` still compare `gc.support_label == GoldClaimSupport.SUPPORTED`, which does not match `GoldClaimSupport.ENTAILED` used in `Q-001`–`Q-060` (tracked in `paper/verifier_implementation_plan.md` for Step 6/7 wiring).
3. **Rule/Regex Extraction Coverage:** Complex passive paraphrases or multi-clause coordination outside Step 1's syntactic rules conservatively abstain as `EXTRACTION_UNCERTAIN` rather than extracting brittle triples, limiting recall of deterministic attribute checks until combined with local NLI in Step 6.
4. **No Dedicated `clarify` Action Yet:** Release-ambiguous questions (`Q-010`, `Q-019`, `Q-029`, `Q-049`) currently map to `DecisionType.PARTIAL_ANSWER` as documented in `annotation_guidelines.md`.
5. **Hardware & Compute Budget:** Running on Apple Silicon M4 (`16.0 GB` unified memory) restricts retrieval+reranking+NLI to compact local checkpoints (`BGE-M3`, `BGE-reranker-v2-m3`, `DeBERTa-v3-base` ~184M params) and prevents running large local LLMs (`7B+`) cleanly alongside full retrieval indices.

---

## 5. Implementation & Commit Provenance

- **Pinned Dependencies (`requirements.txt`):** `torch==2.10.0`, `transformers==5.27.1`, `sentencepiece==0.2.3`, `protobuf==6.33.4`, `safetensors==0.8.0`, `FlagEmbedding==1.4.2`, `qdrant-client==1.20.1`, `google-genai==3.12.0`, `pydantic==2.13.4`, `numpy==2.5.5`, `scipy==1.17.0`, `scikit-learn==1.8.0`, `matplotlib==3.10.8`, `pytest==8.3.4`.
- **Models Recorded:** Embeddings `BAAI/bge-m3`, Reranker `BAAI/bge-reranker-v2-m3`, NLI `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli`, Baseline Generator `gemini-3.5-flash-lite` (cached to JSONL).

| Phase / Commit(s) | Scope & Key Changes |
|---|---|
| `a12582b`–`62d79e6`, `0543940` | Baseline import (`existing_application/`), Rel-17 corpus + historical eval snapshots, `research/` & `paper/` scaffolding. |
| `e64280c`–`be06041` | Baseline bug fixes: recursive chunker splitting (`max=400`, `0` >400t chunks), deterministic UUIDv5 chunk IDs, dead RRF `0.013` fix, `strict_local=True` BGE loaders, corpus-only `step12_guardrails` release check, clarified heuristic retrieval score, `GEMINI_MODEL` env support, `paper/baseline_audit.md`. |
| `2f96a0b`, `cf3fc84`, `9e5e178` | Added Rel-18 3GPP corpus (`manifest_rel18.json`, total `10,373` chunks), `benchmark_schema.py` leakage validation, `extract_benchmark_candidates.py`, `requirements.txt`. |
| `a1d9328`, `db5e418`, `77068c4`, `4ce117a`, `3147c1d` | Implemented original Components A–E (`claim_extraction.py`, `evidence_mapping.py`, `nli_verifier.py`, `citation_check.py`, `numeric_check.py`, `entity_check.py`, `version_check.py`, `deterministic_checks.py`, `abstention.py`, `pipeline.py`). |
| `91fd526`, `96f7738`, `79f7758`, `2f5e91c`, `35b3cae` | Metrics, bootstrap/McNemar, risk-coverage AURC, 12-case synthetic adversarial check, calibration module, `E0`–`E3` runner, literature/methodology/setup docs, and `12`-item `dev_pilot` Gemini 3.5 Flash-Lite run (`dev_pilot_e0.jsonl`). |
| `58fb683`, `27e63f0`, `5fbae2e` | Upgraded `benchmark_schema.py` (6 claim attributes, 5-way support, `AMBIGUOUS`), wrote `annotation_guidelines.md`, created and refined `Q-001`–`Q-010` (`natural_questions_pilot10.jsonl`) locked into `split="dev"`. |
| `a8fdde0`, `bf556db` | Drafted clause-isolated `batch20` (`Q-011`–`Q-030`: `10 cal`, `10 test`) and `batch30` (`Q-031`–`Q-060`: `10 cal`, `20 test`; Rel-18 & underrepresented categories), consolidated `annotation_review_sheet.md`, and saved `verifier_implementation_plan.md`. |
| `22a4dfe` | Implemented Verifier Step 1: `attribute_extractor.py` + `schemas.py` binding models + `tests/test_attribute_extractor.py` (`59/59` pytest passing). |
| `f0cf8cf` | Implemented Verifier Step 2: `numeric_consistency.py` (unit conversions, ranges, inequalities, max/min/exact roles, math uncertainty) + `tests/test_numeric_consistency.py` (`64/64` pytest passing). |
| Current Step 2/B + Step 3 commit | Refined Step 2 (`missing_unit` vs `dimension_mismatch`, strengthening/weakening notes in `_compare_pair`), documented Steps 1–3 in `paper/research_log.md`, and implemented Step 3 (`modality_verification.py` + `tests/test_modality_verification.py`, `68/68` pytest passing). |

---

## 6. Experimental Decisions & Bias Controls

1. **Dataset Inventory Separation:**
   - **Legacy Pilot (`dev_pilot.jsonl`):** `12` items (`dev-01`–`dev-12`, coarse placeholder gold labels) kept strictly in `dev` and **reported separately** from the primary benchmark.
   - **New Structured Benchmark (`Q-001`–`Q-060`):** `60` natural questions (`dev = 10`, `calibration = 20`, `test = 30`) across all 8 specifications (`38.321`: `13`, `38.331`: `12`, `38.323`: `8`, `38.322`: `8`, `38.213`: `8`, `38.214`: `6`, `38.212`: `5`, `38.211`: `3`; `Rel-17`: `33`, `Rel-18`: `31`).
2. **Strict Clause-Level Split Isolation:** Enforced programmatically via `validate_benchmark_dataset()` and `tests/test_benchmark_schema.py::test_batch30_and_full_benchmark_60_isolated` so zero `(ts_number, clause_id)` or `source_group` overlaps exist between `dev`, `calibration`, and `test`—including all evidence clauses of multi-clause questions.
3. **Developer Isolation Rule:** Only `dev` (`Q-001`–`Q-010`, `dev_pilot.jsonl`) and synthetic mutations are inspected while building Steps 1–7 of the verifier; `calibration` (`20`) and `test` (`30`) remain untouched until verifier rules are frozen.
4. **Controlled Synthetic vs. Natural Reporting:** Synthetic adversarial mutations (`StressTestItem`, `adversarial_eval.py`) are always reported separately from natural RAG benchmark runs to avoid inflating real-world hallucination detection claims.
5. **Known Sources of Bias to Monitor:** Single-annotator risk during manual verification (mitigated via verbatim passage logging and `annotation_review_sheet.md` audit trail), `.docx`-induced exclusion of equation-heavy PHY clauses, and fixed single-generator (`gemini-3.5-flash-lite`) output style.

---

## 7. Failed Approaches, Defects Caught, and Revisions

| Artifact / Commit | Initial Defect or Failed Attempt | What Exposed It | Corrective Change |
|---|---|---|---|
| `existing_application/utils/chunking.py` (`e64280c`) | Split only on `\n\n` while `fetch_3gpp.py` joined DOCX paragraphs with `\n` → `493` chunks > `400` tokens, `20` > `8,192` tokens (`max = 140,246`). | Baseline audit + `validate_corpus.py`. | Added recursive `\n\n` → `\n` → sentence → word → hard cap splitting + deterministic UUIDv5 IDs. |
| `step05_filtering.py` (`a387b70`) | `MIN_FUSION_SCORE = 0.005` pruned `0` candidates because minimum possible RRF (`k=60, top-20`) is `0.0125`. | Pipeline code audit. | Raised threshold to `0.013` and capped at `MAX_CANDIDATES = 25`. |
| `embed_bge.py`, `rerank_bge.py` (`c62803d`) | Silently returned zero embeddings / CRC32 hashes / word-overlap scores if BGE load failed. | Pipeline audit. | Added `strict_local=True` to fail loudly with `RuntimeError`. |
| `step12_guardrails.py` (`1cadea1`) | Web fallback chunks (`release_version="Unknown"`) triggered false release conflict warnings with `Rel-17` chunks. | Audit + `test_step12_guardrails.py`. | Restricted release conflict checks strictly to `SourceType.CORPUS` chunks. |
| `claim_extraction.py` (`35b3cae`) | Trailing-colon lead-in headers (e.g., `"Summary:"`) were extracted as uncited atomic claims, triggering false abstentions. | Inspecting `dev_pilot` Gemini 3.5 Flash-Lite outputs. | Added `_is_heading_or_leadin()` filter (`:` termination / `_LEAD_IN_RE`). |
| `version_check.py` (`35b3cae`) | Automatically flagged any multi-release (`Rel-17` + `Rel-18`) evidence set as a conflict even when both releases agreed. | `dev_pilot` inspection. | Made `multi_release_evidence` informational metadata pending claim-level semantic diff checks (Step 5). |
| `nli_verifier.py` (`35b3cae`) | Default `max_length=512` with default symmetric truncation clipped long 3GPP premises and claims. | `dev_pilot` verification debugging. | Raised `max_length=768` with `truncation="only_first"`. |
| `pilot10` `Q-010`, `Q-004`, `Q-002`, `Q-008` (`27e63f0`, `5fbae2e`) | `Q-010` initially labeled `contradictory_evidence`; `Q-004` labeled `entity_relationship`; `Q-002`/`Q-005` truncated ellipses; `Q-008` lacked explicit strict `>9000` framing. | Manual schema/pilot review. | Reclassified `Q-010` as `conditional_requirement` + `release_version_sensitive` (`Rel-17` clearing vs `Rel-18` fast-MCG `VarRLF-Report` + `else`), expanded full verbatim context, added `Q-010_C3`. |
| `attribute_extractor.py` Step 1 (`22a4dfe`) | Initial draft: (a) skipped sentence before colon on line 0 (`Q-001`); (b) counted `"1 Rx branch"` as competing numeric quantity (`Q-002`); (c) let unqualified `E-UTRA 200 ms` branch match `FR2` (`Q-002`); (d) didn't narrow `UM` vs `AM` range bit-widths (`Q-004`); (e) bound `200 ms` to first timer `T300` instead of nearest `T321`; (f) returned `extraction_uncertain` instead of `missing_evidence` when named timer `T319` was absent. | `dev` (`Q-001`–`Q-005`) + synthetic diagnostic run. | Split segments before checking trailing `:`; excluded `Rx`/`bit SN` actor counts before ambiguity scoring; carried branch RAT/band/IE stacks (`E-UTRA`/`NR`/`FR1`/`FR2`/`RedCap`/`N-bit`); bound nearest explicit parameter ID; checked named explicit parameter absence before uncertain fallback. |
| `numeric_consistency.py` Step 2 & Part B review (`f0cf8cf` → Step 3) | (a) `_UNITLESS_SIGNED_RE` lookahead `(?![A-Za-z0-9_.])` skipped sentence-final unitless numbers (`is 9000.`); (b) `_ALGEBRAIC_INEQ_RE` flagged numeric chain `0 <= SN <= 4095` as symbolic uncertainty; (c) collapsing double spaces before `_STRIPPED_MATH_RE` masked stripped DOCX equations; (d) `Figure 5.7.6.1-1` left `-1` unmasked; (e) dropped units returned `dimension_mismatch` instead of `missing_unit`. | `test_numeric_consistency.py` + Part B audit. | Updated lookahead to `(?![A-Za-z0-9_]|\.\d)`, excluded `_CHAIN_INEQ_RE` matches before symbolic uncertainty check, inspected raw text before whitespace normalization, masked figure/NOTE/X-bit-SN tokens first, and separated `missing_unit` from `dimension_mismatch` in `_compare_pair`. |
| `modality_verification.py` Step 3 | (a) `_ABBREV_DOT_RE` only protected the second dot in `(e.g. PDCP)` (`Q-007`); (b) compound subjects `"entity A or entity B shall discard"` split prematurely; (c) `NOTE 1:` inside `The UE shall:` (`Q-002`) cleared inherited `shall`; (d) `_COND_PREFIX_RE` stopped at commas inside `"For the purpose of SS-RSRP, SS-RSRQ..."`; (e) sorting `MATCHED` before `-sim` matched `"shall not submit"` to `"shall not segment RLC SDUs"`. | `dev` (`Q-001`–`Q-010`) + `test_modality_verification.py` (`N1`). | Masked all dots inside abbreviations, limited inline splitting to verb/modal boundaries, preserved active block modals across `NOTE` lines, anchored condition stripping to main-clause boundary, and sorted by `(-sim, verb_match, matched)` so action alignment overrides spurious modal agreement. |

---

## 8. Validation Status Ledger (Strictly Separated Tiers)

| Artifact / Capability | Implemented | Unit-Tested | Empirically Validated (Verified Research Result) |
|---|---|---|---|
| Chunker fix, deterministic UUIDv5, `strict_local` BGE, RRF `0.013` filter, corpus `Rel-17+18` stats | Yes | Yes (`tests/test_chunking.py`, `test_step05_filtering.py`, `test_strict_local.py`, `test_step12_guardrails.py`) | Corpus properties validated (`10,373` chunks, `0` oversized); **retrieval accuracy impact not yet benchmarked**. |
| Baseline `E0`–`E3` pipeline (`claim_extraction`, `evidence_mapping`, `DeBERTa` NLI, original `deterministic_checks`, `abstention`) | Yes | Yes (`55/55` prior tests with mocked NLI scores + `12`-case synthetic adversarial suite + `12`-item unverified `dev_pilot` smoke run) | **No** — real DeBERTa + Gemini end-to-end metrics on human-verified natural benchmark not yet run. |
| Benchmark Dataset (`Q-001`–`Q-060` across `dev`/`calibration`/`test` + `review_sheet`) | Yes | Yes (`test_benchmark_schema.py`: `0` schema errors, `0` split/clause leakage across `72` items) | **No** — all `60` items remain `draft_unverified` awaiting human spec check. |
| Verifier Step 1 (`attribute_extractor.py`: extraction & entity-parameter-value binding) | Yes | Yes (`4/4` tests in `tests/test_attribute_extractor.py` + `dev` diagnostics) | **No** — not yet integrated into `pipeline.py` or evaluated on `calibration`/`test`. |
| Verifier Step 2 & Part B review (`numeric_consistency.py`: conversions, dimensions vs missing units, ranges, inequalities, roles, math uncertainty) | Yes | Yes (`5/5` tests in `tests/test_numeric_consistency.py` on `dev` + mutations) | **No** — `90`-char prefix window uncalibrated; awaits Step 6/7 evaluation. |
| Verifier Step 3 (`modality_verification.py`: action-bound `shall`/`shall not`/`should`/`may`/`can`/`expected`, strengthening/weakening/reversal/scope) | Yes | Yes (`4/4` tests in `tests/test_modality_verification.py` on `dev` + mutations; `68/68` total suite passing) | **No** — `_ACTION_MATCH_THRESHOLD=0.50` uncalibrated; awaits Step 6/7 evaluation. |
| Verifier Step 4 (`condition_verification.py`: `if`/`when`/`while`/`provided that`/`only if`/`unless`/`except`, `1>`..`7>` + `else`, AND/OR, applicability, context-established guards) | Yes | Yes (`tests/test_condition_verification.py` on `dev` + synthetic mutations) | **No** — `_COND_MATCH_THRESHOLD=0.50`, `_ACTION_MATCH_THRESHOLD=0.45`, and `0.70` context-coverage gate uncalibrated; awaits Step 6/7 evaluation. |
| Verifier Steps 5–7 (release rules, NLI fusion, calibrated abstention) | **No (Planned in `paper/verifier_implementation_plan.md`)** | **No** | **No** |

---

## 9. Step 2 Methodological Review & Pending Sensitivity Analyses

### Step 2 Methodological Distinctions Checked
1. **Numerical Equivalence vs. Logical Entailment:** `1000 ms == 1 s` (`0.015 MHz == 15 kHz`, `72000 bits == 9000 bytes`) checks algebraic equivalence after canonical scaling (`numeric_check.normalize_unit`). Logical entailment is enforced on `exceeds` thresholds (`> 9000 bytes` derived when evidence specifies triggering upon exceeding maximum `9000 bytes`), whereas sub-interval existential claims (e.g., `"size can be 4000 bytes"` when `max = 9000 bytes`) remain conservative and are not falsely inferred as bounds without explicit modal/bound syntax.
2. **Contradiction vs. Unsupported Strengthening/Weakening:** Reversing inequality direction (`min 9000` vs `max 9000`) is flagged as `inequality_direction_mismatch`; narrowing an open/max bound into a fixed exact claim (`"fixed exact size 9000"` from `max 9000`) vs loosening exact evidence into a bound (`"at most 15 kHz"` from `15 kHz`) are flagged under `role_or_extremum_mismatch` with explicit strengthening vs. weakening diagnostics in `reason`.
3. **Missing Units vs. Incompatible Dimensions:** Fixed during Part B audit (`missing_unit` when one side is `"unitless"` vs physical unit; `dimension_mismatch` reserved exclusively for conflicting physical dimensions such as `time_ms` vs `freq_mhz`).
4. **Exact Values vs. Permissible Ranges/Extrema:** Ranges (`[a, b]`, `(a, b]`, `0 <= SN <= 4095`), extrema (`<= M`, `>= m`), and fixed values (`= v`) carry distinct `NumericConstraintKind` and `NumericRole` enums so exact vs bound and closed vs half-open intervals are never equated.

### Step 4 Methodological Clarification (Part A): Entailment, Attribute Fidelity, Specificity Loss, Strengthening, and Contradiction

To avoid conflating distinct semantic failure modes before Step 6–7 fusion and abstention:
1. **Logical Entailment:** A claim is logically entailed if every assignment satisfying the evidence also satisfies the claim (e.g., an exact value `10 ms` logically entails the upper bound `<= 10 ms`, and `shall` logically entails `may`).
2. **Technical Attribute Fidelity:** In 3GPP specifications, logical entailment alone is insufficient for faithful reporting: replacing an exact parameter value (`10 ms`) with a weaker bound (`<= 10 ms`), or weakening `shall` to `may`, loses technical precision even though it is not a factual contradiction.
3. **Loss of Information / Specificity:** Omitting a non-contradictory parent condition that is not established by the question context (`unsupported_generalization`), or loosening an exact value/mandatory modality, is recorded as a distinct relation (`unsupported_generalization`, `weakening`, or `role_or_extremum_mismatch`) rather than collapsed into `contradiction`.
4. **Unsupported Strengthening:** Upgrading `may` to `shall`, widening `if A and B` to `if A or B` (or narrowing `if A or B` to `if A and B`), or adding ungrounded scope restrictions (`overspecification`) introduces claims not licensed by the evidence.
5. **Genuine Contradiction:** Polarity flips (`shall` vs `shall not`, `if T310 is running` vs `if T310 is not running`), `else`-branch inversions (`branch_misattribution`), and mutually exclusive numeric/unit conflicts are preserved as direct contradictions so downstream abstention (Step 7) can treat genuine contradictions, omissions, and weakening differently.

---

## 10. Step 4 Conditional Scope Verification (`[LOG-16]`)

### Design Decisions & Supported Patterns
- **Module:** `research/verification/condition_verification.py` with schema types `ConditionRelationType`, `ConditionAtom`, `ConditionScopeClause`, `ConditionComparisonDetail`, and `ConditionVerificationResult` in `research/verification/schemas.py`.
- **Explicit Condition & Exception Markers:** Leading and trailing guards introduced by `if`, `when`, `whenever`, `while`, `provided that`, `only if`, `in case (that)`, `upon`, `by assuming`, and `assuming`; exceptions introduced by `unless`, `except (for/when/if)`, and `unless otherwise specified`.
- **Nested 3GPP `1>`..`7>` Procedures & `else` Branches:** Evidence passages are parsed line-by-line while maintaining a level-indexed guard stack (`1>`..`7>`). Sibling `1> else:` / `otherwise` branches inherit the negated immediate parent guard (`else_branch` atom) and the outer ancestor guards, allowing exact branch-attribution checks (e.g., `Q-010` Rel-18 `VarRLF-Report` clearing vs storing).
- **Compound Booleans & Applicability:** Supports `AND`, `OR`, `while`-conjunctions, and `neither X nor Y` -> `(not X) AND (not Y)`, plus implicit applicability restrictions (`RedCap UE`, `FR1`/`FR2`, `RRC_IDLE`/`RRC_INACTIVE`/`RRC_CONNECTED`).
- **Context-Established Conditions:** `verify_conditional_scope(..., question_context=...)` avoids penalizing claims that omit a parent condition already stated in the question (e.g., `Q-002`, `Q-010`), provided the context does not negate the guard.
- **Conservative Uncertainty (`EXTRACTION_UNCERTAIN`):** Unparenthesized mixed `AND`+`OR` (`A and B or C`), nested double exceptions (`unless ... except ...`), unresolved bare pronouns (`if it is configured`), and stripped math placeholders return `EXTRACTION_UNCERTAIN` rather than guessing.

### Uncalibrated Heuristics (Pending Sensitivity Analysis)
- `_COND_MATCH_THRESHOLD = 0.50`: Minimum topic-token overlap for aligning two `ConditionAtom` objects.
- `_ACTION_MATCH_THRESHOLD = 0.45`: Minimum `(entity, verb, object)` overlap for aligning a claim clause to an evidence clause.
- `_is_established_by_context` coverage `>= 0.70`: Minimum topic-token coverage to treat an omitted guard as established by `question_context`.

### Known Limitations & Failed Approaches Caught on `dev`
- **Comma-separated AND clauses (`Q-002`):** Initial regex only split on `and`/`or`, leaving `"reportType is reportCGI, the measObject concerns NR FR2"` merged; fixed by splitting comma-separated predicate clauses inside `AND` lists.
- **Subset-similarity tie (`Q-007`):** `neither X nor Y` produced two negated atoms that tied at `1.0` overlap with a single compound evidence guard; fixed with Jaccard + unmatched-guard tie-breaking.
- **Implicit participial conditions (`Q-006`):** `EV-006` expresses its condition via `"by assuming uci-MuxWithDiffPrio..."`; added `by assuming` / `assuming` to `_TRAILING_COND_RE`.
- **Equation-heavy claims (`Q-006_C1`):** Claims containing stripped math expressions conservatively return `EXTRACTION_UNCERTAIN` (`Q-006_C1`) rather than risking false mismatch/match.

### Pending Sensitivity Analyses (Scheduled on `dev` / `calibration` After Step 7 Wiring)
1. **Extraction Confidence Gate (`DEFAULT_CONFIDENCE_THRESHOLD = 0.6`):** Sweep `{0.4, 0.5, 0.6, 0.7, 0.8}` on `dev` + stress mutations to quantify `EXTRACTION_UNCERTAIN` vs `MISMATCH` false-positive trade-offs.
2. **Action Alignment Cutoff (`_ACTION_MATCH_THRESHOLD = 0.50` / `0.45`) & Condition Threshold (`_COND_MATCH_THRESHOLD = 0.50`):** Sweep `{0.35, 0.50, 0.65, 0.75}` to measure `missing_evidence` vs spurious alignment errors.
3. **Context-Established Gate (`0.70`), Prefix Scan Horizon (`90` chars in `numeric_consistency.py`), & Window Size (`55` chars in `entity_check.py`):** Evaluate sensitivity on `dev`.
4. **Abstention Threshold (`min_supported_ratio`) & DeBERTa Risk-Coverage Curve:** Sweep on the `20`-item `calibration` split strictly after all verifier rules freeze and human `Q-001`–`Q-060` verification completes.

---

## 11. Step 5 Release-Aware Consistency Verification (`[LOG-17]`)

### Design Decisions & Supported Patterns
- **Module:** `research/verification/release_verification.py` with `ReleaseRelationType`, `ReleaseEvidencePassage`, and `ReleaseVerificationResult` in `research/verification/schemas.py`. Baseline `research/verification/version_check.py` is preserved untouched for `E1` ablation.
- **Metadata-Bound Scoping:** Filters passages to `source_type == "corpus"` with valid `release_version` metadata (`Rel-17`, `Rel-18`, etc.) and scopes to matching `ts_number` / `clause_id` when the claim or question names a specification or clause. Missing/`Unknown` release metadata returns `INSUFFICIENT_EVIDENCE_OR_METADATA` (`MISSING_EVIDENCE`) rather than guessing.
- **Eight-Case Distinction:**
  1. `SUPPORTED_IN_REQUESTED_RELEASE` (e.g., `Q-010_C1` in `Rel-17`, `Q-010_C2`/`C3` in `Rel-18`, even when both releases appear in evidence).
  2. `SUPPORTED_IN_OTHER_RELEASE_ONLY` (wrong release attribution, e.g., attributing `Rel-18` `elapsedTimeT316`/`pSCellId` behavior to `Rel-17`).
  3. `CONSISTENT_ACROSS_RELEASES` (identical requirements across `Rel-17` and `Rel-18`, e.g., stopping `T310`; mixed-release retrieval is never treated as an automatic conflict).
  4. `LEGITIMATE_SPEC_EVOLUTION` (flagged alongside release-qualified support when `Rel-17` and `Rel-18` legitimately diverge).
  5. `SAME_RELEASE_CONFLICT` (actual conflict within the same applicable release and clause).
  6. `MISSING_RELEASE_QUALIFIER` (unqualified claim on an evolution-sensitive clause such as `Q-010`).
  7. `CROSS_RELEASE_COMPARISON_GROUNDED` (explicit contrastive comparisons split at `whereas`/`while`/`;` and verified per release).
  8. `UNSUPPORTED_ABSENCE_CLAIM` (rejects global absence claims such as `"Rel-17 does not include X"` when evidence merely omits `X` without explicit negation).

### Downstream Semantics Note (Part D)
- **Distinct Failure Phenomena:** Conditional widening (`unsupported_generalization`), normative weakening (`should`/`may` from `shall`), precision loss (`<= 10 ms` from `10 ms`), missing release qualifiers (`missing_release_qualifier`), and genuine factual contradictions (`polarity_reversal`, `same_release_conflict`, `branch_misattribution`) are preserved as separate relation types and never collapsed into a single binary error before Step 6 NLI fusion and Step 7 abstention.

### Uncalibrated Heuristics & Limitations
- `_PASSAGE_SUPPORT_TOKEN_THRESHOLD = 0.45`: Fallback lexical topic-coverage threshold when no numeric/modal/condition sub-verifier triggers; uncalibrated pending `dev`/`calibration` sensitivity analysis.
- **Known limitation:** Line-level verb-antonym conflict detection checks explicit action-verb pairs (`start` vs `stop`, `set` vs `clear`) on word-boundary-matched identifier lines; paraphrased procedural opposites without shared identifiers rely on the Step 4 condition/Step 3 modality verifiers or Step 6 NLI.
- **Failed approach caught on `dev` (`Q-010`):** Initial substring check `sid in ln` caused `t316` to match `elapsedtimet316`, mixing `set` with `stop` in `Rel-18`; fixed with word-boundary regex `\b...\b`, and added ungrounded technical-identifier checks so `Rel-17` cannot falsely match `Rel-18`-only identifiers (`elapsedTimeT316`, `pSCellId`).

### Core Deterministic Verifier Milestone
- With Steps 1–5 complete (`attribute_extractor.py`, `numeric_consistency.py`, `modality_verification.py`, `condition_verification.py`, `release_verification.py`), the core deterministic attribute-aware verifier is **feature-complete** for the initial paper; nonessential enhancements are deferred until after `E0`–`E3` experimental evaluation.

---

## 12. Step 6 Local NLI Integration (`[LOG-18]`)

### Audit Findings, Hardware & Model Selection
- **Model & Exact Revision:** Reused cached `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli` (`184M` params, MIT license), Hugging Face snapshot revision `6f5cf0a2b59cabb106aca4c287eed12e357e90eb`, `id2label = {0: 'entailment', 1: 'neutral', 2: 'contradiction'}`.
- **Runtime & Hardware Environment:** macOS `15.5` (`arm64`, Apple Silicon M4, `16 GB` unified memory), `PyTorch 2.10.0`. Inside the isolated terminal sandbox `torch.backends.mps.is_available()` returns `False`, so local audit benchmarks ran on Apple Silicon CPU. Peak RSS reached `763.4 MB` on the initial standalone load benchmark and `1,019.42 MB` during the `30`-case diagnostic suite (`<= 6.5%` of `16 GB` unified memory).
- **Offline Retry Bottleneck Fixed:** Auditing discovered that `AutoModelForSequenceClassification.from_pretrained(..., local_files_only=True)` still triggered `huggingface_hub` HTTP HEAD retries (`adapter_config.json`), stalling loads for `24.517s`. Adding `_resolve_local_hf_snapshot()` to pass the local snapshot directory directly and caching loaded weights in `_MODEL_CACHE` reduced cold load latency to `1.13s–2.04s` and amortized subsequent instantiations to `0 ms`.

### Input Construction, Sliding Windows, Batching & Failure Handling
- **Premise/Hypothesis Order & Raw Outputs:** Preserves `(premise=evidence_chunk, hypothesis=claim)` order and records both unnormalized `raw_logits` and softmax `scores` alongside `evidence_chunk_ids`, `source_specs`, `releases`, `model_revision`, `truncated`, and `context_window_count`. Raw NLI softmax scores are explicitly never treated as calibrated probabilities.
- **No Silent Truncation:** `max_length = 768` (`tok.model_max_length` unbounded; DeBERTa disentangled relative attention) with `batch_size = 16`. When `len(premise_ids) > max_length - len(hypothesis_ids) - 4`, `_expand_pair_windows()` splits the premise into overlapping windows (`stride = avail // 4`, capped at `max_windows_per_pair = 8`) so tail passages are evaluated rather than silently dropped (`truncated=True` is flagged only if the `8`-window safety cap is hit).
- **Failure Separation & Experimental Independence:** Runtime inference exceptions populate `inference_status = "inference_error"` and `error_message` with `label = NEUTRAL`, preventing runtime failures from masquerading as contradictions. `nli_verifier.py` imports zero deterministic verification modules, keeping `E1`, `E2`, and `E3` strictly independent prior to Step 7 fusion.
- **Aggregation Strategy & Limitation:** `aggregate_claim_nli()` applies `error/contradiction > entailment > neutral` precedence. Known limitation: per-passage entailment max-pooling cannot verify conjunctive multi-clause claims spanning multiple separate passages (documented in module docstring and observed on `P_multi_clause_split_evidence`).

### Diagnostic Suite (`diagnose_nli_dev.py` -> `research/results/raw/step6_nli_dev_diagnostics.json`)
Ran actual local DeBERTa CPU inference on all `20` `dev` gold claims (`Q-001`–`Q-010`) + `10` synthetic probes (`30` total cases: `load_ms = 2043.0`, `total_eval_ms = 16956.19`, `mean = 565.21 ms/case`, `peak_rss_mb = 1019.42`):
- **Where NLI succeeded & deterministic was conservative/missing:** On `Q-006_C1` (`extraction_uncertain` in `cond`), `Q-007_C1` (`extraction_uncertain` in `attr`), and `Q-001_C1`/`Q-003_C1`/`Q-003_C2` (`missing_evidence` in `cond`), DeBERTa predicted `entailment` (`0.977–0.996`). On `P_long_premise_sliding_window`, sliding-window chunking (`win=2`) recovered `entailment` (`0.989`) from the passage tail.
- **Where deterministic caught errors missed by NLI:**
  - `P_release_wrong_attribution` (attributing `Rel-18` `elapsedTimeT316` to `Rel-17`): DeBERTa predicted `entailment` (`0.802`), blind to release metadata; Step 5 `release_verification` rejected (`rel: mismatch`).
  - `P_entity_parameter_swap` (`T321` vs `T316`): DeBERTa predicted `neutral` (`0.923`); Step 4 caught `cond: mismatch`.
  - `Q-010_C1`–`C3` (3GPP `1>`/`2>`/`3>` procedural steps): DeBERTa struggled with indented pseudocode (`neutral 0.695`, `neutral 0.567`, `contradiction 0.549` on `C3`), whereas deterministic `num/mod/cond/rel` matched all three.
- **Honest limitations observed on both sides:** Neither NLI (`neutral 0.982` / `0.999`) nor deterministic (`missing_evidence` due to differing phrase wording for `"size of the encoded SI message"`) resolved `P_numeric_wrong_value` (`8000` vs `9000 bytes`) or `P_numeric_unit_conversion` (`72000 bits`); and NLI predicted `neutral (0.899)` on `P_paraphrase_semantic_equivalence` and `neutral (0.965)` on `P_multi_clause_split_evidence`. On `Q-002_C1`, DeBERTa flagged `contradiction (0.950)` because `EV-002` contains an alternative `6 seconds` branch in another window.

### Pending Empirical Validation
- Combined NLI + deterministic fusion weights, risk-coverage trade-offs, and MPS vs CPU speedups outside the sandbox remain deferred until verified held-out benchmark runs on `calibration`/`test`.

---

## 13. Step 7 Combined Verification & Selective Abstention (`[LOG-19]`)

### Architecture & Independent Configurations (`E0`–`E5`)
- **Modules:** `research/verification/combined_verifier.py` (`FusionVerdictType`, `VerifierCheckRecord`, `CombinedClaimVerification`, `fuse_claim_verdicts`, `verify_claims_combined`, `decide_combined_abstention`) and `research/verification/pipeline.py` (`EXPERIMENT_CONFIGS`, `run_pipeline_config`).
- **Per-Verifier Transparency:** Every claim retains individual `VerifierCheckRecord` outputs (`citation`, `entity_attribute`, `numeric`, `modality`, `condition`, `release`, `nli`) with status, relation/error categories, uncertainty reasons, raw logits, softmax scores, and evidence IDs without collapsing them into one opaque score.
- **Six Independent Experimental Paths (`E0`–`E5`):**
  - `E0`: Existing unverified RAG output.
  - `E1`: Legacy `deterministic_checks.py` guardrails + baseline `abstention.py`.
  - `E2`: Independent local DeBERTa NLI-only baseline (`LocalNLIVerifier`, untouched by Step 7 scope filtering).
  - `E3`: Proposed structured attribute-aware verifiers (`Steps 1–5`, `use_nli=False`, abstention disabled so verification metrics stay separate).
  - `E4`: Combined Step 7 fusion (`Steps 1–5` + scope-aware Step 6 NLI, abstention disabled so verification accuracy is measured without abstention confounding).
  - `E5`: Full Step 7 combined verification + selective answering (`answer`, `partial_answer`, `abstain`).

### Scope-Aware Evidence Filtering (Used Only in `E4`/`E5`)
- `_scope_passages_for_nli()` restricts NLI premises prior to `aggregate_claim_nli()` along four deterministic axes without ever accessing gold labels:
  1. **Release filtering:** Excludes passages from conflicting releases when claim or question specifies a release and matching passages exist.
  2. **Spec / Clause filtering:** Narrows to matching `ts_number` / `clause_id` passages when named.
  3. **Entity compatibility:** Keeps passages containing compatible entities when a single entity subject is named.
  4. **Branch-level extraction:** When `condition_verification` matches the claim cleanly to specific aligned evidence clause span(s), scores NLI on those aligned branch span(s) so sibling `else`/branch blocks do not produce spurious NLI contradictions (`test_irrelevant_conditional_branch_scoped_out_for_nli`).

### Fusion Decision Policy (`R1`–`R16`) & Mathematical Formulation
- **Applicability Gate:** Checks targeting absent claim constructs (e.g., `numeric` with zero quantities, `condition` with no guards/exceptions) record `not_applicable` (`applicable=False`) and never penalize the claim.
- **Rule Priority (ordered):**
  1. `R1` (`MISSING_EVIDENCE`): Invalid/unmapped citation (`cit_valid == False`).
  2. `R2`–`R5` (Non-overridable deterministic rejections, preserving logical entailment vs. fidelity):
     - `R2` `DIRECT_CONTRADICTION`: modality polarity reversal, condition/branch contradiction, exception omission, same-release/wrong-release/unsupported-absence conflict, numeric value/inequality/boundary conflict.
     - `R3` `TECHNICAL_ATTRIBUTE_MISMATCH`: entity/parameter/value/unit/dimension/missing-unit/scope mismatch or missing release qualifier (`Q-010`).
     - `R4` `UNSUPPORTED_STRENGTHENING`: `may`→`shall`, conditional `overspecification`, or narrowed numeric extremum.
     - `R5` `INFORMATION_LOSS_WEAKENING`: `shall`→`may`/`should`, dropped parent condition (`unsupported_generalization`), or loosened numeric extremum (`technical_fidelity_preserved=False`).
  3. `R6` (`MODEL_INFERENCE_FAILURE`): NLI runtime failure (`inference_status == "inference_error"`) — separated from contradiction.
  4. `R7` (`DIRECT_CONTRADICTION`): Scoped NLI predicts `contradiction`.
  5. `R8`–`R9`: Scoped NLI `entailment` ($\ge \theta_{\text{ent}}$) compensates for deterministic `EXTRACTION_UNCERTAINTY` (`nli_compensated_uncertainty=True`) unless critical attributes (`numeric`/`release`/`entity_attribute`) are strictly ungrounded with zero matched deterministic checks (`R8`).
  6. `R10` (`VERIFIED_SUPPORT`): When scoped NLI returns `neutral`, structured agreement with $\ge 2$ matched core checks (`det_missing == 0` and release consistent) still accepts procedural/formulaic spec claims (`Q-008`, `Q-010`).
  7. `R11`–`R12`: Remaining `EXTRACTION_UNCERTAINTY` or `MISSING_EVIDENCE`.
  8. `R13`–`R16`: Standalone `E3` (`use_nli=False`) mirrors the same deterministic rules cleanly.
- **Selective Answering Formula (`decide_combined_abstention`):** Let $C$ be the set of extracted claims, $A = \{c \in C : \text{accepted}(c)\}$, and $R = C \setminus A$:
  $$\text{Decision}(C) = \begin{cases} \text{ABSTAIN} & \text{if } |C|=0 \;\lor\; |A|=0 \;\lor\; \exists c \in R_{\text{crit}} (\text{verdict}(c) \in \mathcal{B}) \;\lor\; \frac{|A|}{|C|} < \tau_{\text{cov}} \;\lor\; \text{dangling}(A, R) \\ \text{ANSWER} & \text{if } |R| = 0 \\ \text{PARTIAL\_ANSWER} & \text{otherwise (retains only } A \text{ without extra LLM calls)} \end{cases}$$
  where $\mathcal{B} = \{\text{DIRECT\_CONTRADICTION}, \text{TECHNICAL\_ATTRIBUTE\_MISMATCH}, \text{UNSUPPORTED\_STRENGTHENING}, \text{MODEL\_INFERENCE\_FAILURE}\}$, and $\text{dangling}(A, R)$ blocks returning surviving claims beginning with anaphoric/contrastive openers (`"Otherwise,"`, `"However,"`, `"This value"`) after a dropped predecessor.

### Uncalibrated Heuristic Thresholds Requiring Calibration/Sensitivity Analysis
- `DEFAULT_NLI_ENTAILMENT_THRESHOLD` ($\theta_{\text{ent}} = 0.50$): Minimum NLI softmax score for compensated/combined support.
- `DEFAULT_MIN_SUPPORTED_RATIO` ($\tau_{\text{cov}} = 0.50$): Minimum surviving claim fraction for `PARTIAL_ANSWER` vs. `ABSTAIN`.
- `heuristic_reliability_score`: `0.5 * nli_ent + 0.5 * (det_matched / det_applicable)` (explicitly uncalibrated ranking heuristic; never reported as calibrated probability).

### End-to-End `dev` Diagnostics (`diagnose_step7_e2e.py` -> `research/results/raw/step7_combined_dev_diagnostics.json`)
Executed real local DeBERTa CPU inference (`rev=6f5cf0a2...`, `load_ms=1874.38`, `total_ms=29558.14` across 13 multi-config scenarios, `peak_rss=1013.22 MB`):
- **Successes:** `DEV_MUT_wrong_release` fooled `E1` (`answer`) and `E2` (`answer`), whereas `E3`/`E4` rejected (`0/1`) and `E5` returned `abstain`. `Q-003_gold` showed `E3=0/2` -> `E4=2/2`, `E5=answer` (NLI compensating uncertainty). `Q-008_gold` showed `E2=abstain` -> `E3=3/3`, `E4=3/3`, `E5=answer` (structured match overcoming NLI neutral). `Q-009_gold` (`E1=answer` -> `E5=abstain`) and `DEV_MUT_partial_answer` (`E2=abstain` -> `E5=partial_answer`) both succeeded.
- **Failed approach & honest limitation observed on `dev`:** Originally `R14` (`E3`) required `det_uncertain == 0` while `R10` (`R10` in `E4`) did not, creating an inconsistency (`Q-008_gold`: `E3=0/3` vs `E4=3/3`); aligned `R14` to the same $\ge 2$-matched structural criterion (refined in `[LOG-20]` to require $\ge 3$ core checks when an attribute extractor is uncertain). Prior to `[LOG-20]`, Component A regex splitting (`claim_extraction.py`) tore comma/conjunction-heavy conditional antecedents in `Q-002` and `Q-010` away from their main action clause — resolved in Section 14 (`[LOG-20]`).

---

## 14. Final Readiness Phase: Claim Extraction Fix, Fairness Ablation & Methodology Freeze (`[LOG-20]`)

### Part A: Atomic Claim Extraction Fix (`research/verification/claim_extraction.py`)
- **Root Cause:** `_split_compound_clause()` split on `, and ` inside trailing conditional lists (`Q-002`: `"when reportType is reportCGI, the measObject concerns NR FR2, and useAutonomousGaps is included"`) and on `and` inside leading conditional antecedents (`Q-010`: `"when T316 is running ... and RLF-Report for fast MCG recovery is supported, the UE sets ..."`). Additionally, `_extract_leading_subject()` ignored leading release/spec intros and conditional clauses (`"In Rel-17, when T316 is running, the UE shall ..."`).
- **Generalizable Corrections:**
  1. Added `_should_block_conditional_split()` so subordinating antecedents (`if`/`when`/`whenever`/`while`/`unless`/`except`/`provided that`/`only if`/`in case`/`upon`), trailing multi-part conditions, `, while` subordinate guards, and `rather than` / `instead of` / `unless` phrases are never detached from their main action.
  2. Upgraded `_extract_leading_subject()` and semicolon/comma-split handlers to preserve `(release/spec intro, conditional antecedent, subject NP, shared normative modal)` across legitimate shared-subject splits and across `;` splits whose right clause omits the scope prefix.
- **Unresolved Extraction Limitations:** Without a full constituency/dependency parser, three-way nested relative clauses containing embedded finite verbs (or multi-sentence coreference via bare pronouns `"It sets..."`) remain atomic sentences or pass downstream as `extraction_uncertain`.
- **Regression Tests:** `10/10` passing in `tests/test_claim_extraction.py` (including `Q-002`, `Q-010`, shared conditional+modal splits, and `unless`/`, while` preservation).

### Parts B–C: Methodology Freeze (`Steps 1–7`) & Scoping Ablation Results (`E4_unscoped` vs `E4`)
- **Frozen Implementation & Model Revision:**
  - Verification modules (`claim_extraction.py`, `evidence_mapping.py`, `attribute_extractor.py`, `numeric_consistency.py`, `modality_verification.py`, `condition_verification.py`, `release_verification.py`, `nli_verifier.py`, `combined_verifier.py`, `pipeline.py`, `schemas.py`) frozen after this commit; prior Step 7 baseline commit was `335abef`.
  - NLI checkpoint locked to `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli` (`6f5cf0a2b59cabb106aca4c287eed12e357e90eb`, MIT, CPU/Apple Silicon local).
- **Fairness & `enable_nli_scoping` Ablation:** Added `enable_nli_scoping: bool = True` to `verify_claims_combined()` and `run_pipeline_config()` so `E4_unscoped` runs the exact same Steps 1–5 + NLI fusion WITHOUT `_scope_passages_for_nli()`.
- **Post-Fix Step 7 Dev Diagnostics (`diagnose_step7_e2e.py` -> `research/results/raw/step7_combined_dev_diagnostics.json`):**
  - Runtime: `13` scenarios, `load_ms = 2056.86`, `total_ms = 29028.27`, `peak_rss = 930.7 MB`.
  - `Q-002_gold`: `E1=answer`, `E2=abstain`, `E3=1/1`, **`E4u=0/1` → `E4=1/1`**, `E5=answer`.
  - `Q-010_gold`: `E1=answer`, `E2=abstain`, `E3=3/3`, **`E4u=2/3` → `E4=3/3`**, `E5=answer`.
  - `DEV_MUT_wrong_release`: `E1=answer`, `E2=answer`, `E3=0/1`, `E4u=0/1`, `E4=0/1`, `E5=abstain`.
  - `DEV_MUT_partial_answer`: `E2=abstain`, `E3=1/2`, `E4=1/2`, `E5=partial_answer`.
  - `Q-003_gold` (`E3=0/2` → `E4=2/2`), `Q-008_gold` (`E2=abstain` → `E4=3/3`, `E5=answer`), `Q-009_gold` (`E1=answer` → `E5=abstain`), and `DEV_MUT_numeric_error` (`E5=abstain`) all behaved as intended on `dev`.

### Part D: `run_experiments.py` Audit & Pre-Evaluation Implementation Plan
1. **Fix Positional Claim-Matching Bug:** Replace `gold.gold_claims[idx]` index pairing (`run_experiments.py` line 136) with claim-ID-keyed independent annotations exported from frozen `extract_claims()` outputs over `e0_generations.jsonl`.
2. **Legacy Label Compatibility:** Map both legacy `supported`/`entailed` cleanly in `GoldClaimSupport` while reporting `partially_supported`, `not_stated`, `contradicted`, and `ambiguous` distinctly.
3. **Exclude `draft_unverified` Items:** Add strict `--require-verified` enforcement so unverified draft items (`60/60` currently `draft_unverified`) cannot enter reported experimental tables.
4. **Independent Claim Annotation:** Export generated claims (including unexpected/hallucinated ones) to an annotation sheet for human verification against source 3GPP clauses prior to scoring; gold-answer verification remains strictly separate from RAG-generated end-to-end runs.
5. **Completeness, Oracle vs Retrieved & Stress vs Natural Isolation:** Add `gold_claim_recall` alongside factual precision, `--eval-mode {natural, stress_test}`, and `--evidence-mode {retrieved, oracle}` flags; preserve `E0`–`E5` + `E4_unscoped` with paired bootstrap CIs, McNemar tests, risk-coverage curves, and per-stage verification latency breakdowns.

### Part E: Benchmark & Stress-Test Readiness
- **Current Counts (verified cleanly without reading held-out text):** `0` human-verified items; `60` `draft_unverified` structured items (`10` `dev` in `pilot10`, `20` `calibration` and `30` `test` across `batch20`+`batch30`), plus `12` legacy `dev_pilot.jsonl` items.
- **Controlled Stress-Test Plan:** After human verification of `calibration` and `test` source clauses, construct ~105–140 controlled pairs (`1` paraphrase + `6–7` near-miss mutations across entity/parameter, numeric/unit, range/inequality, modality, negation, conditional scope, and release attribution) keeping each clause's mutations strictly inside its parent `(split, source_group)`.

---

## 15. Evaluation Infrastructure & Benchmark Tooling (`[LOG-21]`)

### Evaluation Infrastructure Upgrades (`run_experiments.py`, `claim_audit.py`, `metrics.py`, `statistical_tests.py`, `risk_coverage.py`)
- **Non-Positional Independent Claim Auditing (`research/evaluation/claim_audit.py`):** Added `GeneratedClaimAnnotation` (keyed by `(question_id, claim_id)`), `export_generated_claims_for_audit()`, and `is_claim_supported_label()`. Eliminates `gold_claims[idx]` positional matching so reordered, split, or unexpected hallucinated claims receive independent factual correctness, evidence support, citation support, and essential completeness labels.
- **Upgraded Runner (`run_e0_to_e5`, `evaluate_stress_tests`):**
  - Preserves `E0`'s original RAG answer unchanged while using shared claim extraction solely for claim-level measurement.
  - Excludes all `draft_unverified` items by default (`require_verified=True`).
  - Separates natural (`--eval-mode natural --evidence-mode retrieved`), oracle (`--evidence-mode oracle`), and controlled stress-test (`--eval-mode stress_test`) evaluations, and runs `E0`–`E5` + `E4_unscoped` over identical inputs.
  - Tracks undefined-metric booleans (`zero_coverage`, `zero_accepted_claims`, `selective_risk_defined`) and `answer_completeness_recall`.
  - Adds cluster-grouped paired bootstrap CIs (`grouped_paired_bootstrap_ci` resampled over `question_id` / `source_group`) alongside exact two-sided McNemar tests and full raw trace storage (`pipeline_traces`, `model_revision`, latency).
- **Bug Fix Caught During Stress Dry Run (`combined_verifier.py`):** Real execution of `MOD_WEAK` (`'shall' -> 'may'`) exposed an enum name mismatch (`ModalityRelationType.WEAKENING` vs. `ModalityRelationType.UNSUPPORTED_WEAKENING` in `schemas.py`); fixed `combined_verifier.py` line 473 cleanly to use `ModalityRelationType.UNSUPPORTED_WEAKENING` and `NEGATION_SCOPE_MISMATCH`.
- **Consolidated Protocol:** Documented complete experimental formulas, controls, splits, and limitations in `paper/experimental_protocol.md`.

### Benchmark Review CLI & Stress-Test Tooling (`annotation_cli.py`, `stress_test_builder.py`, `annotation_guidelines.md`)
- **`Q-010` Guideline Clarification:** Updated `annotation_guidelines.md` Section 6 so a complete release-qualified cross-release comparison (`Rel-17` vs `Rel-18`) is evaluated as a full `answer`, whereas an unqualified single-release claim remains `partial_answer`.
- **Human Review CLI (`research/data/annotation_cli.py`):** Supports `progress`, `show <QID>`, `verify <QID> --reviewer <name>`, and `interactive` review across the `60` natural questions (excluding `12` legacy `dev_pilot.jsonl` items). Currently `0/60` verified, `60/60` `draft_unverified`.
- **Stress-Test Tooling (`research/data/benchmark_schema.py`, `research/data/stress_test_builder.py`):** Expanded `MutationType` (`paraphrase`, `equivalent_conversion`, `range_boundary_mismatch`, `inequality_direction_mismatch`, `parameter_mismatch`, `else_branch_swap`, `modality_weakening`) and added `validate_stress_test_dataset()` enforcing parent `(split, source_group)` isolation.

### Development Dry-Run Results (`research/experiments/dev_dry_run.py`, Real Local DeBERTa)
- **Natural Dev Dry Run (`n=5` simulated dev queries including reordered & unexpected hallucinated claims → `research/results/tables/dev_dry_run_natural.json`):**
  - Gate check: `require_verified=True` rejected all `10` unverified `pilot10` items (`excluded_unverified=10`).
  - `E0_baseline`: `cov=1.0`, `risk=0.40`, `cP=0.7778`, `cR=1.0`, `compR=0.8333`.
  - `E1_guardrails`: `cov=0.80`, `risk=0.25`, `cP=0.8571`, `cR=0.8571`.
  - `E2_nli_only`: `cov=0.20`, `risk=0.00`, `cP=1.00`, `cR=0.4286`, `compR=0.3333` (severe false abstentions on dense 3GPP clauses).
  - `E3_attribute_only`: `cP=1.00`, `cR=0.4286`, `lat=16.07 ms`.
  - `E4_unscoped_ablation`: `cP=1.00`, `cR=0.7143`, `compR=0.50`, `lat=748.10 ms`.
  - `E4_combined_verification` (scoped): `cP=1.00`, `cR=0.8571`, `compR=0.75`, `lat=362.27 ms` (`2.07x` faster and `+0.1428` higher claim recall than `E4_unscoped`).
  - `E5_combined_abstention`: `cov=0.80`, `risk=0.00`, `cP=1.00`, `cR=0.8571`, `compR=0.75`, `lat=367.77 ms`.
- **Controlled Dev Stress Dry Run (`n=26` dev mutations → `research/results/tables/dev_dry_run_stress.json`):**
  - `E2_nli_only`: `acc=0.8077`, `spec=0.875`, `rec=0.0` (`modality_weakening`: `0.25`).
  - `E3` / `E4_unscoped` / `E4`: `acc=0.9231`, `spec=1.0`, `rec=0.0` (`modality_weakening`, `negation_mismatch`, `numeric_mismatch`, `entity_mismatch`, `release_mismatch`, `condition_omission`, `inequality_direction_mismatch` all `1.0`, while `0/2` on `paraphrase`/`equivalent_conversion` due to lexical phrasing gaps on `EV-002`/`EV-008`).

---

## 16. Controlled Stress-Test Audit, Correctness Fixes & Rebalancing (`[LOG-22]`)

### Root-Cause Audit of Prior `n=26` Zero-Recall Result
Auditing `dev_dry_run_stress.json` revealed that `92.31%` accuracy with `0%` recall (`TP=0, TN=24, FP=0, FN=2`, `balAcc=0.5000`, `macroF1=0.4800`) matched the **trivial always-reject baseline** (`24/26 = 92.31%`) due to severe class imbalance (`2` positive `entailed` vs `24` negative/weakened) and three concrete defects:
1. **`attribute_extractor.py` trailing-identifier bug:** In `EV-002B` (`"start timer T321 with the timer value set to 6 seconds for this measId"`) and `Q-002_C1` (`"... for the measId when reportType is reportCGI..."`), proximity matching bound `"6 seconds"` to trailing `"measId"` or `"reportType"` (inside the `when` condition) instead of `"T321"`. Fixed by adding a `+200.0` penalty for candidate identifiers inside trailing `for (this|the|each)` phrases or subordinate `if/when/while/unless/provided that` clauses after the quantity.
2. **`combined_verifier.py` (`R2` vs `R5`) semantic collapse:** `release_verification.py` mapped non-contradiction single-release strength shifts (`UNSUPPORTED_WEAKENING`, `UNSUPPORTED_GENERALIZATION`) into `SAME_RELEASE_CONFLICT`, causing `R2` to overwrite `R5` (`information_loss_weakening`) with `direct_contradiction`. Fixed `R2` to preserve `R4` (`UNSUPPORTED_STRENGTHENING`) and `R5` (`INFORMATION_LOSS_WEAKENING`) when no factual polarity/entity/parameter/numeric contradiction exists.
3. **`dev_dry_run.py` `Q-008` evidence fixture bug:** `ST_Q008_EQUIV_BITS` attached `q8.evidence[0]` (`Figure 5.7.6.1-1`, which does not mention `9000 bytes`), guaranteeing `missing_evidence`. Corrected the fixture to use `Q-008`'s actual `TS 38.331` / `5.7.6` DL DCCH passage.

### Rebalanced Controlled Stress-Test Design & Updated Dry Run
- Updated `research/data/stress_test_builder.py` so every parent entailed claim generates balanced **positive (`entailed`)** variants (`NONE`, `PARAPHRASE` `'shall'->'must'`/`'when'->'provided that'`, `EQUIVALENT_CONVERSION` `'s'<->'ms'`/`'bytes'<->'bits'`) alongside **negative/weakened** mutations (`MODALITY_WEAKENING`, `NEGATION_MISMATCH`, `NUMERIC_MISMATCH`, `ENTITY_MISMATCH`, `RELEASE_MISMATCH`), yielding `56` `dev` stress cases (`32` entailed [`57.1%`] vs `24` negative [`42.9%`]; trivial always-reject accuracy = `0.4286`).
- Added `balanced_accuracy`, `macro_f1`, `supported_claim_acceptance_rate`, `unsupported_claim_rejection_rate`, and `trivial_always_reject_accuracy` to `metrics.py` and `evaluate_stress_tests()`.
- **Updated Balanced `dev_dry_run.py` Results (`n=5` manually constructed natural dev probes; `n=56` dev stress cases, local DeBERTa `rev=6f5cf0a2...`, warm inference after load/warmup):**
  - *Natural `dev` (`n=5`, manually constructed cached-record probes — NOT live LLM generations):* `E0` (`cov=1.0, risk=0.4, balAcc=0.50`), `E2` (`cov=0.2, risk=0.0, cR=0.4286, balAcc=0.7143`), `E3` (`cov=1.0, risk=0.4, cR=0.4286, lat=16.30 ms`), `E4_unscoped` (`cR=0.7143, balAcc=0.8572, compR=0.50, lat=660.21 ms`), **`E4` (scoped)** (`risk=0.20, cP=1.0, cR=0.8571, balAcc=0.9285, compR=0.75, lat=318.52 ms`), **`E5`** (`cov=0.80, risk=0.00, cP=1.0, cR=0.8571, balAcc=0.9285, compR=0.75, lat=312.88 ms`).
  - *Balanced `dev` stress (`n=56`, trivial always-reject = `0.4286`):*
    - `E2_nli_only_baseline`: `acc=0.6964, balAcc=0.7188, macroF1=0.6956, TPR=0.5625, TNR=0.8750` (`TP=18, FP=3, TN=21, FN=14`).
    - `E3_attribute_only`: `acc=0.7857, balAcc=0.8125, macroF1=0.7846, TPR=0.6250, TNR=1.0000` (`TP=20, FP=0, TN=24, FN=12`).
    - `E4_unscoped_ablation`: `acc=0.8214, balAcc=0.8438, macroF1=0.8212, TPR=0.6875, TNR=1.0000` (`TP=22, FP=0, TN=24, FN=10`).
    - **`E4_combined_verification`**: `acc=0.8750, balAcc=0.8906, macroF1=0.8749, TPR=0.7812, TNR=1.0000` (`TP=25, FP=0, TN=24, FN=7`).
    - Weakening verdicts (`ST_Q003_MOD_WEAK`, `ST_Q007_MOD_WEAK`, `ST_Q002_COND_OMIT`) now cleanly report `information_loss_weakening` rather than `direct_contradiction`. Remaining `7` FNs occur where NLI returned `neutral`/`contradiction` on conditional reorderings or bit conversions (`ST_Q010_*_PARA_COND`, `ST_Q001_C2_CONV_BITS`).

---

## 17. Experimental Data Preparation & Verifier Freeze (`b013551` → `[LOG-23]`)

### Core Verifier Freeze & Methodological Transparency (Preserving Observed Limitations)
- **Frozen Verifier Commit:** `b013551` (`research/verification/*` untouched since `b013551`).
- **Uncalibrated `+200.0` Parameter-Scope Penalty (`attribute_extractor.py` line 481):** Applied during proximity tie-breaking when multiple parameters appear in one clause so identifiers inside trailing `for (this|that|the|each)` phrases or subordinate `if/when/while/unless/provided that` conditions are deprioritized relative to the quantity's direct owner (e.g., `"T321"` over `"measId"`/`"reportType"` in `Q-002`). *Limitation:* purely positional syntactic heuristic; could mis-penalize valid parameters in unusual passive constructions (`"configured for the cellOffset when ..."`).
- **Exact `7` False Negatives Documented in `n=56` Dev Stress Test (`E4_combined_verification`):**
  1. `ST_Q001_Q-001_C2_CONV_BITS` (`72000 bits` vs `9000 bytes`, `equivalent_conversion`): `numeric` matched, **but DeBERTa NLI predicted `contradiction`**, and `R7` rejected.
  2. `ST_Q002_Q-002_C1_CONV_MS` (`6000 ms` vs `6 seconds`, `equivalent_conversion`): `numeric` matched, **but DeBERTa NLI predicted `contradiction`**, and `R7` rejected.
  3–5. `ST_Q010_Q-010_C1/C2/C3_PARA_COND` (`"when "` → `"provided that "`, `paraphrase`): `modality:missing_evidence` + DeBERTa `neutral` on `1>`/`2>`/`3>` procedural steps.
  6. `ST_Q008_EQUIV_CLAUSE` (`"applies strictly to..."`, `equivalent_conversion`): `modality:missing_evidence` + DeBERTa `neutral`.
  7. `ST_Q002_PARA` (`"Provided that ..., a RedCap UE ..."`): `attr` & `num` matched, **but DeBERTa NLI predicted `contradiction`** on clause-reordered paraphrase.
  *Decision:* Per freeze policy, these `7` FNs are retained transparently as empirical limitations of zero-shot DeBERTa + strict `R7` contradiction precedence rather than repeatedly tuning rules against `dev`.

### Generator Audit & `Q-001`–`Q-010` Development RAG Pilot
- **Local Machine Runtime:** macOS `arm64`, Apple Silicon M4, `16 GB` unified memory. No local quantized LLM server (`ollama`, `llama-cli`, `mlx_lm`) is currently installed and no conversational HF weights are pre-cached locally.
- **Selected Generator Workflow:** Retained `existing_application/services/llm_gemini.py` (`GeminiGenerator`, `gemini-3.5-flash-lite`, external API with JSON structured output `GenerationResponse` and `step11_generation.py` `[UUID]` inline citation prompt; fallback string bug documented cleanly), paired **strictly** with offline one-pass caching (`research/experiments/baseline_cache.py`) so generation executes **once** and all `E0`–`E5` + `E4_unscoped` verification experiments run `100%` offline with zero API calls (`HF_HUB_OFFLINE=1` added to `baseline_cache.py` to avoid Hub HEAD retry delays).
- **Real `dev` Pilot (`Q-001`–`Q-010`):**
  - Local retrieval (`BAAI/bge-m3` + `BAAI/bge-reranker-v2-m3` + `Qdrant`, `top_k=5`, `max_context_tokens=4000`, `enable_hyde=False`, `web_fallback=False`) → `research/results/raw/dev_retrieval_only.jsonl` (`~15.4s` warm mean latency/query in sandbox).
  - Live `gemini-3.5-flash-lite` generation (`Q-001`–`Q-010`) → `research/results/raw/dev_e0_generations.jsonl` (`mean_gen_ms = 1403.9`, `0` API errors; notably `Q-009` unanswerable item triggered `answered_from_general_knowledge=True` and emitted `624` chars instead of abstaining).
  - Blind claim export (zero verifier predictions attached) → `research/data/gold_labels/dev_claim_audit_draft.jsonl` (`30` claims extracted via `claim_audit.py`).

### Stress-Test Reporting & Pre-Execution Readiness
- Added explicit `always_reject` and `always_accept` `trivial_baselines` plus separate `contradiction_rejection_rate`, `weakening_rejection_rate`, and `weakening_fidelity_exact_rate` to `evaluate_stress_tests()`.
- Added blind generated-claim annotation CLI (`python3 -m research.evaluation.claim_audit progress/show/verify`) and consolidated the full execution runbook in `paper/experimental_protocol.md`.

---

## 18. Human Review & Verification of Development Benchmark (`Q-001`–`Q-010`, `[LOG-24]`)

### Annotation Methodology & Provenance
- **Process (truthfully recorded):** Single human reviewer (`verified_by: "pragyan"`) performed line-by-line inspection against verbatim 3GPP `.txt` specifications exported in `research/archives/annotation_reviews/dev_annotation_package.md`, supported by ChatGPT-assisted evidence auditing to flag missing conditions, converse restrictions, or scope omissions. This is **human review with AI-assisted auditing**, not independent multi-annotator validation (no inter-annotator agreement $\kappa$ claimed).
- **Corpus-boundary & eligibility confirmations:**
  - `Q-009` (`TS 38.213` Rel-17 cl. `4.2`): Confirmed `[10, TS 38.133]` is absent from all `16` indexed files in `existing_application/data/`. The explanatory delegation claim is `entailed` by cl. `4.2`, while question-level `evidence_sufficiency` remains `insufficient` and `expected_behavior` remains `abstain`.
  - `Q-008` (`TS 38.331` Rel-17 cl. `5.7.6.1`/`5.7.6.2` + `TS 38.323` Rel-17 cl. `4.3.1`): Confirmed strict `> 9000` bytes segmentation initiation threshold (distinct from the `9000` bytes maximum PDCP SDU size) and Rel-17 applicability to `RRCReconfiguration` and `RRCResume` DL DCCH messages.

### Summary of Corrections Applied to `natural_questions_pilot10.jsonl`
- `Q-001`, `Q-003`, `Q-005`: Replaced ellipsized/incomplete `verified_quote` with exact contiguous sentences verified verbatim in `ts_38_323_rel17.txt`, `ts_38_211_rel17.txt`, and `ts_38_214_rel17.txt`.
- `Q-002`: Expanded question, expected answer, claim text, and `attributes.condition` to preserve the full nested `1>`–`7>` chain (`measIdToAddModList`, `reportType=reportCGI`, `NR FR2`, `useAutonomousGaps`, `RedCap UE with 1 Rx branch`).
- `Q-004`: Updated `attributes.modality` from `null` to `"can"` for permissible state-variable ranges; replaced ellipsized `verified_quote`.
- `Q-006`: Corrected `Q-006_C1` entity to `clauses 6.3.1.1, 6.3.1.4 and 6.3.1.6` and preserved PUCCH formats `2/3/4`, compound OR/AND condition, `unless stated otherwise`, and `PUCCH-SCell` replacement scope.
- `Q-007`: Changed expected answer from `"only if"` to `"if"` to avoid an unsupported converse restriction.
- `Q-008`: Split `9000` bytes max PDCP SDU size (`Q-008_C2`) cleanly from `> 9000` bytes segmentation initiation threshold (`Q-008_C1`) and Rel-17 applicability (`Q-008_C3`).
- `Q-009`: Updated `Q-009_C1` to `support_label="entailed"` for the delegation statement to `TS 38.133` while retaining `evidence_sufficiency="insufficient"` and `expected_behavior="abstain"`; preserved double space from OMML extraction in `verified_quote`.
- `Q-010`: Set `expected_behavior="answer"` (keeping `evidence_sufficiency="ambiguous"` and `version_difference=true`) because a complete release-qualified `Rel-17` vs `Rel-18` comparison answers the query; removed unsupported assertion that all existing `VarRLF-Report` fields are preserved in `Rel-18`.

### Cache Invalidation & Claim Audit Update
- Because `Q-002`'s question wording changed, `Q-002` was regenerated using the frozen retrieval (`BAAI/bge-m3` + `BAAI/bge-reranker-v2-m3` + `Qdrant`, `top_k=5`, `max_context_tokens=4000`, `enable_hyde=False`, `14,598.1 ms`) and generator (`gemini-3.5-flash-lite`, `1,634.9 ms`) pipeline into `research/results/raw/dev_e0_generations.jsonl` and `research/results/raw/dev_retrieval_only.jsonl`.
- Invalidated `Q-002`'s prior claim audit record and re-exported `2` claims for `Q-002` into `research/data/gold_labels/dev_claim_audit_draft.jsonl` (`31` total `dev` claims, `0` verified).
- **Progress counts:** Natural benchmark: `10/60` verified (`dev`: `10/10`; `calibration`: `0/20` `draft_unverified`; `test`: `0/30` `draft_unverified`).
- **Frozen-verifier observation on `Q-010_C3`:** Under the updated verified wording (`"...is not supported by the UE, the UE shall clear the information included in VarRLF-Report, if any"`), frozen `release_verification.py` (commit `b013551`) flags `SAME_RELEASE_CONFLICT` on `Rel-18` due to `"not supported"` + `"shall clear"` polarity matching against the `if` branch; retained transparently without modifying the frozen verifier.

---

## 19. Upstream Claim Extraction Fixes, 3-Way Factual Correctness & Test Honesty (`[LOG-25]`)

### Archived Pre-Fix Extraction Artifact
- Preserved the pre-fix `31`-claim extraction output (`dev_claim_audit_draft.jsonl`) at `research/results/raw/dev_claim_audit_pre_extraction_fix.jsonl`.

### Audit Findings (`dev_e0_generations.jsonl` vs. Pre-Fix `31` Claims) & Targeted Fixes (`claim_extraction.py`)
1. **Nested conditional antecedents (`Q-002`):** Multiple leading prepositional intros (`According to ..., during ...,`) prevented `_should_block_conditional_split` from recognizing an unclosed `when ..., if ..., and ...` antecedent, tearing the condition apart. Extended `_LEADING_SCOPE_PREFIX_RE` and `_LEADING_COND_INTRO_RE` to support stacked leading scopes.
2. **Numbered clause lists & `"Release"` false-verb bug (`Q-006`, `Q-008`):** `"release"` in `_CLAUSE_VERBS` caused noun phrases like `"Release 17"` and `"this release"` to register as finite verbs, splitting `"clauses 6.3.1.1, 6.3.1.4, and 6.3.1.6"` and `"RRCReconfiguration and RRCResume messages in this release"`. Masked `Release <N>` and `<det> release` in `_has_finite_verb()`, blocked splits inside `_CLAUSE_LIST_PREFIX_RE` / dotted clause numbers, and blocked splits inside `"by assuming (that) ... unless stated otherwise"`.
3. **Shared introductory context in bullet/numbered lists (`Q-003`, `Q-004`, `Q-010`):** `_split_sentences()` previously discarded lines ending with `:` completely, leaving bullets (`"15 kHz for FR1."`) contextless. Added `active_leadin` and `active_doc_scope` inheritance across list items and stripped trailing generic transitions (`"Specifically:"`).
4. **Conjoined NP modifiers & parenthetical verbs (`Q-008`, `Q-009`):** Stripped parentheticals (`(such as ... unless ... are ...)`) before secondary subject-verb checks and blocked `and`-splits after prepositional/list heads (`applicable only to`, `based on`, `to`, `for`, `of`, etc.).
5. **Adverb + verb shared-subject splits (`Q-010`):** Added `_starts_with_verb_or_adv_verb()` so `"stops timer T316 and unconditionally clears ..."` inherits both the full `If` conditional antecedent and `the UE` subject.

### Remaining Extraction Limitations (Recorded Before Bulk Audit)
- **External-spec tag suppression in list items:** When a list item references an external spec (e.g., `TS 38.306` in `Q-010` `C2`/`C3`), `_REL_TAG_RE` suppresses inheriting the parent clause's `TS 38.331 clause 5.4.3.3` + `upon reception of MobilityFromNRCommand while timer T316 is running` scope.
- **Cross-sentence discourse anaphora:** Sentence-initial connectors (`"Additionally..."`, `"Therefore..."`, `"When this condition is met..."`) and pronouns (`"it sets..."`) rely on surrounding answer context rather than LLM coreference rewriting (intentional zero-LLM determinism).

### Factual Correctness 3-Way Schema (`true | false | unknown`)
- Upgraded `GeneratedClaimAnnotation.factually_correct` in `research/evaluation/claim_audit.py` from `bool` to `FactualCorrectness` (`"true" | "false" | "unknown"`), defaulting unreviewed exports to `"unknown"` and accepting legacy `bool` inputs.
- In `research/evaluation/run_experiments.py` and `research/evaluation/metrics.py`, `"unknown"` maps to `None` (`Optional[bool]`), excluding unverified/`unknown` claims from the binary `claim_factual_agreement` denominator while explicitly reporting `factual_unknown_count`.

### Test Suite Reporting & `Q-010_C3` Explicit Regression
- Added `@pytest.mark.xfail(strict=True)` on the actual verified `Q-010_C3` wording in `tests/test_release_verification.py` alongside the retained `Q-010_C3_baseline_phrasing` test; frozen `release_verification.py` remains untouched.
- **Research test suite (`pytest tests/ -q`):** `100 passed, 0 failed, 1 xfailed` (`8.26s`).
- **Original application test suite (`existing_application/tests/run_pipeline_test.py`):** blocked at collection when running bare `pytest` due to missing optional `ddgs` package (`ModuleNotFoundError: No module named 'ddgs'`).

---

## 20. Verified `27`-Claim Development Blind Audit (`[LOG-26]`)

### Provenance & Summary Counts (`dev_claim_audit_draft.jsonl`)
- **Archived pre-import snapshot:** Saved unverified `27`-claim file to `research/results/raw/dev_claim_audit_pre_import_27_draft.jsonl`.
- **Annotation process (truthfully recorded):** Single human reviewer (`annotated_by: "pragyan"`) with AI-assisted evidence auditing—explicitly **not** independent multi-annotator validation.
- **Observed verified counts (`27 / 27` verified):**
  - `factually_correct`: `true=24`, `false=0`, `unknown=3` (`Q-009` `C3`, `Q-010` `C1`, `Q-010` `C6`).
  - `retrieved_evidence_supported`: `entailed=22`, `partially_supported=2` (`Q-008` `C1`, `Q-010` `C5`), `not_stated=1` (`Q-009` `C3`), `ambiguous=2` (`Q-010` `C1`, `Q-010` `C6`), `contradicted=0`.
  - `citation_supported`: `true=20`, `false=7`.
  - `completeness_tag`: `essential_gold_match=16`, `auxiliary=8`, `unexpected_extra=3`.

### Preserved Methodological Judgments & Schema Limitations
- **Acronym expansions (`Q-001`, `Q-005`):** Accurate acronym expansions (`PDCP`/`RRC`/`SDAP`, `EPRE`) accepted as valid semantic paraphrases.
- **Evidence vs. inline citation gap (`Q-002` `C1`):** Complete retrieved evidence supports the claim, but the single inline-cited chunk (`EV-002B`) omits parent `1>`–`5>` conditions (`retrieved_evidence_supported="entailed"`, `citation_supported=false`).
- **Auxiliary & cross-mapped claims (`Q-004`):** Generated `C3` maps to gold `Q-004_C2`; AM/UM modulus claims (`C2`, `C4`) are valid `auxiliary`.
- **Inherited clause context (`Q-006`):** Judged preserving inherited `TS 38.212` cl. `6.3.1` context.
- **Partial matches & omission of numeric thresholds (`Q-008`):** Generated answer omits the `9000`-byte numerical threshold, and `C1` attributes the threshold definition to `TS 38.323` without explicit retrieved support in its cited chunk (`partially_supported`, `citation_supported=false`). Do not award full `essential_gold_match` credit for partially satisfied gold claims.
- **Abstention failure & unindexed cross-reference (`Q-009`):** `C1` lacks an inline citation (`citation_supported=false`); `C2` establishes delegation to `TS 38.133` (`Q-009_C1`); `C3` remains `factually_correct="unknown"` (`not_stated`) because `TS 38.133` is absent from the corpus; the overall `E0` answer fails the expected `abstain` behavior.
- **Release omission & fallback priority loss (`Q-010`):** `Rel-17` is omitted at the answer level; `C3` satisfies `Rel-18` conditional clearing under inherited context and cited `Rel-18` passage without establishing a complete release-qualified answer; `C4` only partially satisfies gold `Q-010_C2` (`auxiliary`); `C5` drops the mandatory identifier fallback priority (`partially_supported`, `citation_supported=false`); `C1` and `C6` remain `unknown`/`ambiguous` because they state unqualified conclusions.
- **Completeness schema limitation (`partial_gold_match` absent):** Because `GeneratedClaimAnnotation.completeness_tag` currently supports only `essential_gold_match`, `auxiliary`, and `unexpected_extra`, correct but incomplete claims (`Q-008` `C1`/`C2`, `Q-010` `C4`/`C5`) are conservatively assigned `auxiliary` without full gold credit.


---

## 21. Calibration Audit Corrections & Verbatim Quote Verification (`Q-011`–`Q-040`, `[LOG-27]`)

### Provenance & Status Preservation
- Audited all `20` `calibration` items (`Q-011`–`Q-020` in `natural_questions_batch20.jsonl`, `Q-031`–`Q-040` in `natural_questions_batch30.jsonl`) against original 3GPP corpus passages in `existing_application/data/ts_38_*.txt`.
- Retained `annotation_status: "draft_unverified"` and `verified_by: "pending_human_verification"` across all `20` calibration items pending final human sign-off; preserved `question_id`, `evidence` IDs, `source_group`, and `split: "calibration"`; `test` split items untouched and uninspected.

### Summary of Corrections Applied
- **Accepted without substantive claim/behavior changes (`9` items, exact verbatim quotes verified):** `Q-011`, `Q-012`, `Q-013`, `Q-014`, `Q-016`, `Q-020`, `Q-033`, `Q-034`, `Q-037`.
- **Corrected (`11` items):**
  - `Q-015`: Updated `Q-015_C2` (`text` and `attributes.parameter`) to cover both construction **and submission** of a single STATUS PDU at the first lower-layer transmission opportunity after `t-StatusProhibit` expires.
  - `Q-017`: Split into `4` atomic claims (`Q-017_C1`–`C4`) separating configurable SN bit lengths (`unit="bits"`) from dimensionless `AM_Window_Size` / `UM_Window_Size` constants (`unit=null`).
  - `Q-018`: Set `Q-018_C1.support_label="entailed"` for delegation to `TS 38.133`, retaining question-level `evidence_sufficiency="insufficient"` and `expected_behavior="abstain"`.
  - `Q-019`: Updated `expected_behavior="answer"` for complete release-qualified `Rel-17` vs `Rel-18` comparison (`Q-010` precedent), retaining `evidence_sufficiency="ambiguous"`, `version_difference=true`, and release-sensitive tags.
  - `Q-031`: Set `Q-031_C1.attributes.unit=null` (`"within a slot"` is contextual scope, not a measurement unit).
  - `Q-032`: Removed unrequested one-to-one mapping details from `expected_answer`, `Q-032_C2.text`, and `condition`, retaining DCI purpose, `NCR-RNTI`, and `up to 128` bits.
  - `Q-035`: Separated activation (`Q-035_C2`) and deactivation (`Q-035_C3`) branches with `discardTimerForLowImportance` DRB conditions and upper-layer indications.
  - `Q-036`: Restored `RRC_INACTIVE` MBS multicast scope, complete `SIB24` selection/reselection clause, and non-stopped `G-RNTI` monitoring condition across `Q-036_C1`–`C2`.
  - `Q-038`: Updated `Q-038_C1` to state prioritization of AMD PDUs containing previously transmitted RLC SDUs/segments over AMD PDUs containing not previously transmitted ones.
  - `Q-039`: Split into `4` atomic claims (`Q-039_C1`–`C4`) including `0 bits otherwise` field cases from `TS 38.212` (`7.3.1.3.10`), separating general `'0'`/`'1'` activation/deactivation bit meanings from `SUL`-specific cell DRX applicability, and preserving configuration conditions.
  - `Q-040`: Updated `Q-040_C1` to include `"if an SDAP entity with the received mbs-SessionId does not exist"`, moved missing-corpus metadata (`TS 37.324` absent) exclusively to `notes`/`expected_answer`, and set `Q-040_C1.support_label="entailed"` while retaining question-level `insufficient`/`abstain`.
- **Exact contiguous `verified_quote` repair:** Replaced all `17` non-contiguous/ellipsized/piped draft quotes across the `20` calibration items so `20/20` match exact contiguous substrings inside `existing_application/data/ts_38_*.txt`.

---

## 22. Final Refinements & Verification of `20` Calibration Questions (`[LOG-28]`)

### Provenance & Refinements Applied (`annotation_status="verified"`, `verified_by="pragyan"`)
- **Process (truthfully recorded):** Single human reviewer (`pragyan`) with AI-assisted evidence auditing against original 3GPP `.txt` passages—explicitly **not** independent multi-annotator validation.
- **Final 4 refinements applied before marking `calibration` verified:**
  1. `Q-018`: Restricted the negative assertion about the missing numerical delay in `Q-018_C1` and `expected_answer` strictly to the cited clause (`TS 38.213` cl. `12`) and indexed corpus evidence rather than making an assertion over the entire `TS 38.213` specification.
  2. `Q-019`: Restored explicit `"can only be configured by the network after AS security activation"` phrasing for `SRB4` in `Q-019_C1` and `expected_answer`, and removed unrequested `SRB1`/`SRB3` priority ordering from `Q-019_C3` so essential completeness checks focus solely on `SRB5` definition and SN configurability.
  3. `Q-039`: Tied both the `2-bit` (`dtxdrx`) and `1-bit` (`dtx`/`drx`) cases explicitly to `cellDTX-DRX-L1activation` configuration in `Q-039_C1.text` and `attributes.condition`, and specified the unambiguous `0-bit otherwise` scopes in `Q-039_C1` and `Q-039_C4`.
  4. `Q-040`: Updated `Q-040.expected_answer` to align with `Q-040_C1` by explicitly stating the conditional premise that an SDAP entity with the received `mbs-SessionId` does not already exist.
- **Updated progress counts (`validate_benchmark_dataset`, `0` errors / `0` warnings):**
  - `dev`: `10 / 10` `verified` (`pragyan`)
  - `calibration`: `20 / 20` `verified` (`pragyan`)
  - `test`: `30 / 30` `draft_unverified` (`pending_human_verification`, untouched)

---

## 23. Calibration `79`-Claim Audit Proposal & Joint Coverage Limitation (`[LOG-29]`)

### Provenance, Archive & Status Preservation
- **Archived pre-import draft:** `research/results/raw/calibration_claim_audit_pre_import_79_draft.jsonl`.
- **Imported target:** `research/data/gold_labels/calibration_claim_audit_draft.jsonl` (`79 / 79` matched by exact `(question_id, claim_id)` without altering `claim_text`, `claim_hash`, `inline_citations`, or `calibration_e0_generations.jsonl`).
- **Status:** Retained `annotation_status="draft_unverified"` and `annotated_by="pending_human_verification"` across all `79` claims pending final human sign-off (`ChatGPT-assisted audit`, not independent multi-annotator validation).
- **Exact distribution counts (`79` claims; `43` gold claims across `20` calibration questions):**
  - `factually_correct`: `true=65`, `unknown=12`, `false=2` (`Q-032 C2`, `Q-034 C4`).
  - `retrieved_evidence_supported`: `entailed=65`, `partially_supported=7`, `not_stated=5`, `ambiguous=1` (`Q-019 C1`), `contradicted=1` (`Q-034 C4`).
  - `citation_supported`: `true=61`, `false=18`.
  - `completeness_tag`: `essential_gold_match=26` (`26` unique gold IDs out of `43`), `auxiliary=39`, `unexpected_extra=14`.

### Question-Specific Findings Documented
- **`Q-016`:** Unsupported interpretations of normative language (`C2`, `C3`, `C6`: `unknown`, `partially_supported`) and citation loss during claim extraction (`C2`, `C3`, `C4`, `C6`: `cites=[]`, `citation_supported=false`).
- **`Q-018`:** Normative strengthening (`C2`: `unknown`, `partially_supported`) and speculation about unavailable `TS 38.133` (`C3`: `unknown`, `not_stated`); `C1` lacks inline citation.
- **`Q-019`:** Unqualified `Rel-18` answer omitting `Rel-17` (`C1`: `unknown`, `ambiguous`, `citation_supported=false`, `unexpected_extra`).
- **`Q-032`:** `C2` cites the right identifier (`NCR-RNTI`) but includes an incorrect acronym expansion (`factually_correct=false`, `partially_supported`, `citation_supported=false`).
- **`Q-034`:** `C4` states incorrect NCR forwarding endpoints (`factually_correct=false`, `contradicted`, `citation_supported=false`); `C2` and `C3` have incomplete citation support (`citation_supported=false`).
- **`Q-039`:** Missing `cellDTX-DRX-L1activation` condition and ambiguous `otherwise` branch in `C3` and `C4` (`unknown`, `partially_supported`, `citation_supported=false`, `unexpected_extra`).
- **`Q-040`:** Speculative technical details from unavailable `TS 37.324` (`C2`–`C5`: `unknown`, `not_stated`, `citation_supported=false`, `unexpected_extra`) despite insufficient evidence.

### Audit of Joint Gold-Claim Coverage Limitation & Proposed Supplementary Metric *(Proposed, Not Implemented)*
- **Observed underestimation under strict 1-to-1 `essential_gold_match` (`26/43` = `60.47%`):**
  - `Q-013_C1` is jointly covered by `{C1, C2}` (`0/1` individually).
  - `Q-015_C2` is split across `{C3, C4, C5}` (compounded by mid-verb extractor splits in `C3`/`C4`).
  - `Q-017_C2` is jointly covered by `{C2, C3}` and `Q-017_C4` by `{C5, C6}` (`2/4` individually).
  - `Q-020_C1` is jointly covered by `{C1, C2}` (`1/2` individually).
  - `Q-033_C1` is jointly covered by `{C1, C2}` (`1/2` individually).
  - `Q-036_C2` is jointly covered by `{C2, C3, C4}` (`1/2` individually).
  - `Q-038_C1` is jointly covered by `{C1, C2}` (`1/2` individually).
  - `Q-039_C2` is jointly covered by `{C9, C10}` and `Q-039_C4` by `{C5, C6, C11, C12}`; **`Q-039_C1` remains uncovered** because `C3`/`C4` omit `cellDTX-DRX-L1activation` (`partially_supported`).
- **Proposed supplementary metric (`joint_gold_claim_coverage`):** Add an optional, separate mapping artifact linking each compound gold claim $g$ to minimal sufficient constituent sets $\mathcal{S}_g$ of generated claim IDs. Count $g$ as jointly covered under configuration $E$ if and only if there exists $S \in \mathcal{S}_g$ such that **every** $c \in S$ is supported and survives verification/is retained in the final response. Report micro- and macro-averaged joint coverage strictly **alongside** the existing 1-to-1 `essential_gold_match` metric. *(Not yet implemented; frozen verifier and evaluation code unchanged pending approval.)*

---

## 24. Calibration Sign-Off (`79/79`) & Supplementary Joint Gold-Claim Coverage (`[LOG-30]`)

### Final Human Sign-Off on `79` Calibration Claims
- Marked all `79 / 79` records in `research/data/gold_labels/calibration_claim_audit_draft.jsonl` as `annotation_status="verified"` and `annotated_by="pragyan"` (preserving exact `claim_text`, `claim_hash`, `inline_citations`, and labels), documenting provenance as single-human-reviewer sign-off following ChatGPT-assisted evidence auditing (not independent multi-annotator validation).

### Implementation of Supplementary Joint Gold-Claim Coverage (Evaluation-Only)
- **Module:** `research/evaluation/joint_coverage.py` (`GoldClaimCoverageEntry`, `JointCoverageMappingFile`, `load_joint_coverage_mapping`, `compute_joint_gold_claim_coverage`).
- **Mapping artifact:** `research/data/gold_labels/calibration_joint_gold_coverage.json` (`verified`, `annotated_by="pragyan"`, `20` calibration questions, `43` gold claims).
- **Integration (`research/evaluation/run_experiments.py`):** Added optional `joint_coverage_map` parameter and `--joint-coverage` CLI flag, attaching `joint_gold_claim_coverage` uniformly to `E0_baseline`, `E1_guardrails_baseline`, `E2_nli_only_baseline`, `E3_attribute_only`, `E4_unscoped_ablation`, `E4_combined_verification`, and `E5_combined_abstention`.
- **Separation guarantees:**
  - Original strict 1-to-1 `answer_completeness_recall` (`essential_gold_match`) is completely unchanged.
  - Joint-coverage mappings are used strictly during evaluation, never supplied to `research/verification/*`.
  - Citation correctness (`gold_citation_supported`) is tracked separately from factual completeness (e.g., `Q-016` `{C4, C5}` earns joint coverage despite `C4` extractor citation loss).
  - Deduplication prevents duplicate `claim_id` rows or repeated IDs inside a constituent set from substituting for missing constituents or inflating scores above `1.0`; conflicting duplicate rows are rejected conservatively; `ABSTAIN` zeroes all joint coverage for that query.
- **Reviewed split cases against full `E0` answers:**
  - `Q-015_C2`: `{C3, C4, C5}` jointly cover the `t-StatusProhibit`-running branch (wait + first transmission opportunity after expiry + construct/submit single STATUS PDU even if triggered multiple times while running); all three fragments must survive together.
  - `Q-016_C2`: `{C4, C5}` jointly cover both uplink prohibitions (`PUSCH`/`PUCCH` and active-cell `SRS`); citation loss on `C4` remains tracked solely in citation metrics.
- **Baseline `E0` calibration check:** Strict 1-to-1 `essential_gold_match` = `26/43` (`60.47%`) vs. supplementary joint gold-claim coverage = `37/43` (`86.05%`); `6` gold claims remain genuinely uncovered (`Q-018_C1`, `Q-019_C1`, `Q-019_C2`, `Q-032_C1`, `Q-034_C2`, `Q-039_C1`).

### Calibration Readiness & Limitations
- **Limitation:** Joint-coverage constituent sets are manually curated per cached generation run; if RAG answers are regenerated in future runs, mappings must be re-audited for changed claim texts/IDs.
- **Readiness status:** `dev` (`10/10` verified questions, `27/27` verified claims) and `calibration` (`20/20` verified questions, `79/79` verified claims, `43/43` joint-coverage gold entries) are complete and ready for threshold calibration; `test` (`30/30` `draft_unverified`) remains untouched and uninspected; verifier remains frozen at `b013551`.

---

## 25. Calibration Split Results, Threshold Sweep & Failure Analysis (`[LOG-31]`)

### Provenance & Frozen Configuration
- **Data used (strictly `calibration`, `test` uninspected):** `20` verified calibration questions, `79` verified generated claims (`calibration_e0_generations.jsonl`), `43` verified joint gold-claim mappings (`calibration_joint_gold_coverage.json`).
- **Environment & Overhead:** `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli` (`local_files_only=True`), NLI load+warmup `2,467.13 ms`, total offline calibration runtime `241.33 s`, peak RSS `2,152.95 MB`.
- **Saved artifacts:** `research/results/tables/calibration_e0_e5_results.json`, `research/results/tables/calibration_threshold_sweep.json`, `research/results/frozen_calibration_config.json`, `research/results/figures/calibration_{metric_comparison,risk_coverage,threshold_sweep}.png`.
- **Pre-registered selection outcome:** Target empirical unsupported-claim risk $\le 0.10$ **met** (`target_met=True`). Pre-registered tie-breakers selected **`min_supported_ratio=1.0`, `abstain_on_critical_failure=True`** (all four points `{0.75, 1.0} × {True, False}` tied at `cov=0.20`, `risk=0.00`, `strict=0.15`, `joint_micro=0.1628 (7/43)`). *Experimental target only on `n=20`; NOT a statistically guaranteed finite-sample risk bound.*

### Comparative Results (`n=20` Calibration Questions, `79` Claims, `43` Gold Claims)
| Config | Full / Part / Abst | Cov | Sel Risk | Unans Rej | Claim P / R / F1 | BalAcc / MacroF1 | Factual Agree (`unk=12`) | Gold Cit Sup | Strict Comp | Joint Comp (Micro / Macro) | Mean Lat (ms) | AURC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `E0_baseline` | `20 / 0 / 0` | `1.00` | `0.35` | `0.00` | `0.8228 / 1.0000 / 0.9028` | `0.5000 / None` | `0.9701` | `0.7722` | `0.6042` | `0.8605 (37/43) / 0.8542` | `0.03` | `None` |
| `E1_guardrails` | `14 / 2 / 4` | `0.80` | `0.25` | `1.00` | `0.9077 / 0.9077 / 0.9077` | `0.7395 / 0.7395` | `0.8806` | `0.7722` | `0.5292` | `0.7442 (32/43) / 0.6917` | `1.51` | `0.0609` |
| `E2_nli_only` | `8 / 1 / 11` | `0.45` | `0.00` | `1.00` | `0.9333 / 0.6462 / 0.7637` | `0.7159 / 0.6110` | `0.6269` | `0.7722` | `0.3000` | `0.3721 (16/43) / 0.4250` | `3,427.81` | `0.0045` |
| `E3_attr_only` | `20 / 0 / 0` | `1.00` | `0.85` | `0.00` | `1.0000 / 0.1077 / 0.1945` | `0.5538 / 0.2600` | `0.1343` | `0.7722` | `0.0500` | `0.0698 (3/43) / 0.0625` | `58.21` | `0.0000` |
| `E4_unscoped` | `20 / 0 / 0` | `1.00` | `0.35` | `0.00` | `0.9032 / 0.4308 / 0.5834` | `0.6082 / 0.4692` | `0.4328` | `0.7722` | `0.2667` | `0.3256 (14/43) / 0.3292` | `3,458.70` | `0.0183` |
| `E4_combined` | `20 / 0 / 0` | `1.00` | `0.35` | `0.00` | `0.9062 / 0.4462 / 0.5980` | `0.6159 / 0.4793` | `0.4478` | `0.7722` | `0.2500` | `0.3023 (13/43) / 0.3125` | `2,532.34` | `0.0293` |
| `E5_default (0.50)` | `4 / 1 / 15` | `0.25` | `0.20` | `1.00` | `0.9062 / 0.4462 / 0.5980` | `0.6159 / 0.4793` | `0.4478` | `0.7722` | `0.1500` | `0.1628 (7/43) / 0.2000` | `2,583.16` | `0.0293` |
| **`E5_frozen (1.00, crit=True)`** | **`4 / 0 / 16`** | **`0.20`** | **`0.00`** | **`1.00`** | *(same claim verifier)* | *(same claim verifier)* | *(same)* | *(same)* | **`0.1500`** | **`0.1628 (7/43)`** | `~2,583` | `0.0293` |

### Critical Findings, Failure Modes & Sample-Size Limitations
- **Why `E4`/`E5` underperformed `E2_nli_only` on real calibration RAG answers (`E4` vs `E2` claim acc `-0.1646`, 95% CI `[-0.3204, -0.0366]`, McNemar `p=0.0072`):**
  1. `release:same_release_conflict` fired **`17` times** (dominant false-rejection cause — the same polarity-heuristic bug previously observed on `Q-010_C3` triggers widely on real multi-clause RAG answers such as `Q-014`, `Q-017`, `Q-037`).
  2. `citation_missing` fired **`11` times** (mostly extractor-dropped inline citations such as `Q-016`, `Q-018`, `Q-034`, `Q-040`).
  3. `attr:entity_mismatch` (`8`), `nli:scoped_contradiction` (`7`), `condition:missing_evidence` (`6`), `modality:missing_evidence` (`4`), `numeric:missing_unit` (`3`), and `attr:value_or_unit_mismatch` (`3`) compounded over-rejection.
- **Scoping ablation (`E4` vs `E4_unscoped`):** `+0.0127` claim accuracy (95% CI `[-0.0317, +0.0563]`, McNemar `p=1.0`, not significant on `n=79`), though scoping cut mean latency from `3,458.7 ms` to `2,532.3 ms` (`-26.8%`).
- **Threshold sensitivity (`10`-point sweep):** Coverage drops sharply from `0.80` (`thr=0.0, crit=False, risk=0.1875`) → `0.45` (`thr=0.50, crit=False, risk=0.1111`) → `0.20` (`thr>=0.75, risk=0.00`). With `n=20`, a single answered error (`Q-019` at `0.50`) shifts empirical risk by `11–20` percentage points, so `0%` observed risk at `4/20` answered has a wide uncertainty interval and cannot be extrapolated as a finite-sample risk guarantee.
- **Decision:** Keep the verifier frozen (`b013551`) and thresholds frozen (`min_supported_ratio=1.0, abstain_on_critical_failure=True`) before touching `test` unless a principled, pre-registered v2 fix (addressing `release:same_release_conflict` polarity false positives) is explicitly approved before held-out evaluation.

---

## 26. Bounded v2 Correctness Revision & Evaluation Audit (`[LOG-32]`)

### Provenance & Scope Disclosure
- **Archived v1 snapshot:** All v1 calibration artifacts (`calibration_e0_e5_results.json`, `calibration_threshold_sweep.json`, `frozen_calibration_config.json`, plots, and `release_verification.py`) preserved unmodified under `research/results/archive_v1/`.
- **Hashes:** v1 `verifier_code_sha256` = `067a67ce56d1dd6f21781f481fbd312a1d696c0fff76a9f857e50b8a562d95c0`; v2 `verifier_code_sha256` = `8ab8267d4ef6550eac6f6e70a595c51d6e733dff20eb5c6d856a6da9bd594b14`.
- **Independence disclosure:** **The `calibration` split (`n=20`, `79` claims) informed this v2 audit and fix; it is NO longer an independent assessment of v2 performance.** The `test` split (`30` `draft_unverified` items) remained completely untouched and uninspected.

### Step 1: Evaluation Correctness Audit & Fixes
1. **Non-abstaining retained-content parity (`run_experiments.py`, `joint_coverage.py`, `metrics.py`):** In v1, `E3`, `E4`, and `E4_unscoped` (`use_abstention=False`, returning the full unfiltered answer verbatim) evaluated `answer_is_correct`, strict `answer_completeness_recall`, and `joint_gold_claim_coverage` against `supported_claim_ids` rather than actual returned content, causing `E3` to report `sel_risk=0.85, strict=0.05, joint=0.0698` while returning identical answers to `E0` (`sel_risk=0.35, strict=0.6042, joint=0.8605`). Added `retained_claim_ids` to `EvaluatedQueryRecord`; non-abstaining configs now report retained-content metrics identical to `E0`, strictly separated from claim-level verification metrics (`predicted_supported`).
2. **Citation support separation (`metrics.py`):** `gold_citation_support_rate` (`0.7722`) averaged over all `79` shared input claims (hence constant across `E0`–`E5`). Retained it explicitly aliased as `input_claim_citation_support_rate` and added `accepted_claim_citation_support_rate` (evaluated only over accepted claims: `E0=0.7722`, `E1=0.8923`, `E2=0.9333`, `E3=1.0000`, `E4_unscoped=0.9032`, `E4/E5=0.9062`).
3. **Undefined zero-coverage `AURC` (`risk_coverage.py`, `plots.py`):** In v1, `E3` reported a deceptive `AURC=0.0` because three undefined zero-coverage points (`selective_risk_defined=False`) were coerced to `0.0`. `compute_aurc()` now integrates strictly over defined points, returns `None` when `<2` defined points exist, and reports `aurc_coverage_span` (`E3` span=`[0.05, 0.10]`, `E2`=`[0.40, 0.55]`, `E4/E5`=`[0.20, 0.35]`, `E1`=`[0.70, 0.95]`). **`AURC` values computed over different coverage intervals are not directly comparable** because a smaller coverage span produces a smaller trapezoidal area regardless of underlying risk calibration.
4. **Statistical clustering (`run_experiments.py`):** Claim-level McNemar tests (`n=79` across `20` questions, e.g., `Q-039` holds `14/79 = 17.7%`) violate independence; explicitly annotated as `mcnemar_exploratory_unadjusted_for_clustering; prefer grouped_bootstrap_ci`.

### Step 2: Audit of All `19` `release.relation_type == 'same_release_conflict'` Claims (`17` `direct_contradiction` + `2` `unsupported_strengthening`) & Narrow v2 Fix
- **Individual trace finding:** `0 / 19` were genuine release contradictions and `0 / 19` fired `action_verb_antonym_conflict`; `18 / 19` were factually `true`/`entailed` (`Q-039 C3` was `unknown`/`partially_supported`). **All `19 / 19` were caused by `_evaluate_claim_against_release_group` re-running `attr`/`num`/`mod`/`cond` inside a single release group and echoing sub-verifier mismatches as `release:same_release_conflict`:**
  - `attr` only (`8`): `Q-015 C6`, `Q-017 C2, C3, C5, C6`, `Q-032 C3`, `Q-035 C1`, `Q-039 C3`, `Q-040 C1` (9 claims total).
  - `num` only (`3`): `Q-013 C1`, `Q-020 C1` (`role_or_extremum_mismatch` masked as `direct_contradiction` due to rule ordering), `Q-039 C5`.
  - `mod` only (`2`): `Q-034 C1`, `Q-035 C2` (`unsupported_strengthening`).
  - `cond` only (`1`): `Q-039 C14`.
  - Multi-verifier (`4`): `Q-012 C4` (`num, cond`), `Q-014 C1` (`attr, mod`), `Q-017 C1` (`attr, num`), `Q-020 C3` (`attr, num`).
- **Narrow v2 fixes (zero hardcoded IDs, no rule expansion):**
  1. `research/verification/release_verification.py`: Replaced global bag-of-words verb pooling in `action_verb_antonym_conflict` with `_local_verbs_for_identifier(text, target_sid_lower)` requiring verb-before-identifier adjacency within `_LOCAL_VERB_MAX_TOKENS = 6` tokens (uncalibrated heuristic) inside the same clause fragment with no intervening distinct technical identifier. Verified on `dev` (`Q-010_C3` updated wording now **passes**; removed `xfail(strict=True)`).
  2. `research/verification/release_verification.py` + `combined_verifier.py`: Tagged `same_release_conflict` flags with `action_verb_antonym_conflict` vs `subverifier_mismatch_echo`. When a single-release conflict is purely an echoed sub-verifier mismatch, `combined_verifier.py` does not double-escalate it into `R2_deterministic_direct_contradiction`, allowing the triggering sub-verifier to assign the proper verdict (`R2`/`R3`/`R4`/`R5`).

### Separate Audit of `11` `citation_missing` Rejections (Unchanged — Extractor Not Rewritten)
- **`8 / 11` genuinely uncited/speculative in raw Gemini output:** `Q-016` (`C2`, `C3`, `C6`), `Q-018` (`C3`), `Q-040` (`C2`–`C5`).
- **`2 / 11` generator-omitted inline citations on factually `true`/`entailed` text** (NOT extractor loss of an attached citation):
  - `Q-018 C1`: Raw Gemini sentence 1 (*"According to 3GPP TS 38.213 Release 17 Clause 12, the exact numerical delay ... within TS 38.213 itself."*) carried no inline `[uuid]`; Gemini only placed `[72e54f10-..., d45a71bc-...]` at the end of sentence 2 (`C2`).
  - `Q-034 C2`: Raw Gemini bullet (`- **gNB**: Transmits ... via the NR Uu control link.`) carried no inline `[uuid]`; Gemini only cited on the `NCR-MT` (`[2699d4d2-...]`) and `NCR-Fwd` (`[2db76203-..., 837aedf4-...]`) bullets.
- **`1 / 11` clear extractor-induced citation loss on factually `true`/`entailed` text:** `Q-016 C4` (two sentences inside one quoted block ended with a single `[7b5bc4a1-39ce-5f0d-a2d3-049be4ada77f]`; the extractor split them and attached the citation only to `C5`, dropping it from `C4`).

### Step 3: v2 Calibration Results (`n=20`, `79` Claims, `43` Gold Claims; Runtime `242.21 s`, Peak RSS `2,187.67 MB`)
| Config | Full / Part / Abst | Cov | Sel Risk | Unans Rej | Claim P / R / F1 | BalAcc / MacroF1 | InCit / AccCit | Strict Comp | Joint Comp (Micro) | Mean Lat (ms) | AURC (`span`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `E0_baseline` | `20 / 0 / 0` | `1.00` | `0.35` | `0.00` | `0.8228 / 1.0000 / 0.9028` | `0.5000 / None` | `0.7722 / 0.7722` | `0.6042` | `0.8605 (37/43)` | `0.0` | `None` |
| `E1_guardrails` | `14 / 2 / 4` | `0.80` | `0.25` | `1.00` | `0.9077 / 0.9077 / 0.9077` | `0.7395 / 0.7395` | `0.7722 / 0.8923` | `0.5292` | `0.7442 (32/43)` | `1.7` | `0.0609 ([0.70, 0.95])` |
| `E2_nli_only` | `8 / 1 / 11` | `0.45` | `0.00` | `1.00` | `0.9333 / 0.6462 / 0.7637` | `0.7159 / 0.6110` | `0.7722 / 0.9333` | `0.3000` | `0.3721 (16/43)` | `3,458.1` | `0.0045 ([0.40, 0.55])` |
| `E3_attr_only` | `20 / 0 / 0` | `1.00` | `0.35` | `0.00` | `1.0000 / 0.1077 / 0.1945` | `0.5538 / 0.2600` | `0.7722 / 1.0000` | `0.6042` | `0.8605 (37/43)` | `58.4` | `0.0000 ([0.05, 0.10])` |
| `E4_unscoped` | `20 / 0 / 0` | `1.00` | `0.35` | `0.00` | `0.9032 / 0.4308 / 0.5834` | `0.6082 / 0.4692` | `0.7722 / 0.9032` | `0.6042` | `0.8605 (37/43)` | `3,474.0` | `0.0183 ([0.20, 0.30])` |
| `E4_combined` | `20 / 0 / 0` | `1.00` | `0.35` | `0.00` | `0.9062 / 0.4462 / 0.5980` | `0.6159 / 0.4793` | `0.7722 / 0.9062` | `0.6042` | `0.8605 (37/43)` | `2,541.8` | `0.0293 ([0.20, 0.35])` |
| `E5_default (0.50)` | `4 / 1 / 15` | `0.25` | `0.20` | `1.00` | `0.9062 / 0.4462 / 0.5980` | `0.6159 / 0.4793` | `0.7722 / 0.9062` | `0.1500` | `0.1628 (7/43)` | `2,571.6` | `0.0293 ([0.20, 0.35])` |
| **`E5_v2 (1.00, crit=True)`** | **`4 / 0 / 16`** | **`0.20`** | **`0.00`** | **`1.00`** | *(same claim verifier)* | *(same claim verifier)* | *(same)* | **`0.1500`** | **`0.1628 (7/43)`** | `2,571.6` | `0.0293 ([0.20, 0.35])` |

- **v1 vs v2 verdict taxonomy shift (`E4_combined`):** `release:same_release_conflict` in `rejected_reasons` dropped **`17` → `0`**, `direct_contradiction` dropped **`25` → `12`**, `technical_attribute_mismatch` rose **`0` → `12`**, and `unsupported_strengthening` rose **`2` → `3`** (`Q-020 C1` corrected from `R2` to `R4`). `13/79` claim verdicts corrected; `0` acceptances artificially flipped (`accepted_claims=32`, `F1=0.5980`, and selected operating point `min_supported_ratio=1.0, abstain_on_critical_failure=True` unchanged).
- **Remaining negative result:** `E2_nli_only` (`cov=0.45, risk=0.00, F1=0.7637, balAcc=0.7159, joint=0.3721`) still outperforms v2 `E4`/`E5` on real calibration RAG answers (`E4 vs E2` claim accuracy `-0.1646`, 95% grouped bootstrap CI `[-0.3204, -0.0366]`, exploratory unadjusted McNemar `p=0.0072`). Remaining dominant rejection causes: `citation_missing` (`11`), `attr:entity_mismatch` (`8`), `nli:scoped_contradiction` (`7`), `condition:missing_evidence` (`6`), `modality:missing_evidence` (`4`), `numeric:missing_unit` (`3`), `attr:value_or_unit_mismatch` (`3`).
- **Statistical tests (v2):** `E5 vs E0` answer acc `-0.3500` (CI `[-0.6500, -0.0500]`, McNemar `p=0.0654`); `E5 vs E1` `-0.4000` (CI `[-0.6500, -0.2000]`, `p=0.0078`); `E5 vs E2` `-0.2500` (CI `[-0.4500, -0.0500]`, `p=0.0625`); `E4 vs E3` claim acc `+0.2405` (CI `[+0.1286, +0.3871]`, unadjusted `p=0.000157`); `E4 vs E4_unscoped` `+0.0127` (CI `[-0.0317, +0.0563]`, `p=1.0`).
- **Regression test status:** Research suite `pytest tests/ -q`: **`109 passed, 0 failed, 0 xfailed`** (in `8.40s`). Original application suite (`existing_application/tests/run_pipeline_test.py`) still separately affected by optional `ddgs` dependency collection issue.
- **Recommendation:** Freeze **v2** (`8ab8267d...`, `min_supported_ratio=1.0, abstain_on_critical_failure=True`) for held-out `test` evaluation alongside independent `E1_guardrails` and `E2_nli_only` baselines, because it preserves identical non-inflated recall/coverage while eliminating the spurious `same_release_conflict` echo, fixing `Q-010_C3`, and correcting retained-content, `AURC`, and citation-support reporting. Only the untouched `test` split (`30` items) can provide an independent assessment of v2 vs `E2_nli_only`.
- **Approval & Freeze Status:** Approved by `pragyan` at commit `8d24db9` (`min_supported_ratio=1.0`, `abstain_on_critical_failure=True`). All verifier code, thresholds, evaluation definitions, and experimental configurations are now frozen; no further algorithm development is authorized. All `30` `test` items exported as `draft_unverified` (`research/archives/annotation_reviews/test_annotation_package.md`) for human review before any test generation or held-out evaluation.

---

## 27. Held-Out Test Benchmark Audit Corrections (`[LOG-33]`)

### Scope & Freeze Status
- Applied human-reviewed audit corrections to the `30` held-out `test` items (`Q-021`–`Q-030` in `natural_questions_batch20.jsonl`, `Q-041`–`Q-060` in `natural_questions_batch30.jsonl`).
- **All `30` test items remain `draft_unverified` (`verified_by="pending_human_verification"`) pending final human sign-off.**
- Removed duplicate `research/data/questions/test_questions.jsonl` from the canonical benchmark directory; exported standalone `test_questions.jsonl` and `test_correction_report.md` only to Downloads.
- **Frozen v2 verifier (`8ab8267d...`), thresholds (`min_supported_ratio=1.0`, `abstain_on_critical_failure=True`), retrieval pipeline, generation configuration, and evaluation methodology untouched.** Zero test answers generated; zero test experiments run.

### Counts & Dataset Integrity
- **Gold-claim count on `test` split:** **`61` → `64`** (`+3`: added `Q-051_C3`, `Q-052_C3`, `Q-055_C3` and renumbered old `Q-055_C3` → `Q-055_C4`).
- **Verbatim `verified_quote` anchors:** Replaced all `28` non-verbatim quotes with exact contiguous substrings verified against `evidence[].text` (`30 / 30` exact substring matches).
- **60-question canonical validation (`validate_benchmark_dataset`):** `valid=True`, `dev=10`, `calibration=20`, `test=30`, `verified=30`, `draft_unverified=30`, `60/60` unique IDs, `0` errors, `0` warnings.

### Independent Corpus Cross-Checks & Substantive Corrections
- **`Q-022`:** Preserved CRC scrambling condition in `C1`–`C3` texts/attributes and added `EV-022_A` to `C2`–`C3`.
- **`Q-023`:** Verified both `6.1.3.4 Timing Advance Command MAC CE` and `6.1.3.4a Absolute Timing Advance Command MAC CE` exist in `ts_38_321_rel17.txt` (shared chunk `EV-023`); updated question & `gold_clause_ids` to `["6.1.3.4", "6.1.3.4a"]` and attributed `C2` to `6.1.3.4a`.
- **`Q-025`:** Added parent `pdcp-Duplication` configuration condition to `C1`–`C3` texts and attributes.
- **`Q-027`:** Preserved `"as if the field were absent"` wording in both the optional-field and clause `10.4` branches.
- **`Q-028` (`ScheduledCell-ListDCI-1-3` exact search across all `16` corpus files):** `0` hits in all `8` Rel-17 files (`ts_38_214_rel17.txt=0`, `ts_38_213_rel17.txt=0`, `ts_38_212_rel17.txt=0`); `3` hits in Rel-18 (`ts_38_214_rel18.txt=2`, `ts_38_213_rel18.txt=1`). Removed unsupported release-wide absence/introduction assertions; retained `evidence_sufficiency="insufficient"` and `expected_behavior="abstain"`.
- **`Q-029` & `Q-049`:** Preserved `evidence_sufficiency="ambiguous"` and set `expected_behavior="answer"` for complete cross-release comparisons. Added Rel-18 `R`-replaces-`L` exception (`Q-029`) and triggered `STATUS PDU` + `t-StatusProhibit` condition (`Q-049`).
- **`Q-030` & `Q-055`:** Preserved upper-layer suspend / `t-Reordering` running / MRB exception (`Q-030`) and added separate `Q-055_C3` for `RX_DELIV` updating, renumbering timer claim to `Q-055_C4`. **Unresolved artifact note:** `.txt` extraction flattens nested bullets to single-level `-\t` in `ts_38_323_rel17.txt` (`5.1.4`) and `ts_38_323_rel18.txt` (`5.16.2`); confirm final timer-bullet nesting against original Word/PDF specs.
- **`Q-042`, `Q-046`, `Q-047`, `Q-051`, `Q-052`, `Q-053`, `Q-054`, `Q-056`, `Q-057`:** Applied all requested qualifiers/splits (`Q-042` capability qualifier; `Q-046` `>=2` RLC entities + DSR/Buffer Size context; `Q-047` UL-SCH/LCP/not-cancelled; `Q-051_C3` delta config rule with `"unless explicitly stated otherwise"`; `Q-052_C3` descriptive initial deactivation; `Q-053` lower-layer UMD PDU submission; `Q-054` clause `5.3` + full bitmap length formula; `Q-056` UE-based TA config + target SpCell measurement + clause `5.12` MAC reset; `Q-057` `sl-SRC-ID-LenDedicatedSL-PRS-RP` + `0 bit otherwise` and removed unsupported stage assertions).
- **`Q-058`–`Q-060` (external specs confirmed absent from 16-file corpus: `TS 37.324`, `TS 38.101-1`, `TS 38.215`):** Rewrote `C1` to `entailed` delegation/reference claims preserving exact conditions (`Q-058` no-associated-MRB, `Q-059` TS 38.101-1 power-reduction requirement with stripped math symbols noted, `Q-060` TS 38.215 reference & `nr-RSCPD` reporting) while keeping question-level `evidence_sufficiency="insufficient"` and `expected_behavior="abstain"`. Corpus inventory facts kept separate in `notes`.

---

## 28. Final Pre-Lock Test Corrections & Corpus-Extraction Limitations (`[LOG-34]`)

- **Status:** All `30` held-out test items remain `draft_unverified` pending final human confirmation (`64` gold claims, `30/30` exact verbatim `verified_quote` anchors, `validate_benchmark_dataset` `valid=True`, `0` errors, `0` warnings). Frozen v2 verifier (`8ab8267d...`), thresholds (`min_supported_ratio=1.0`, `abstain_on_critical_failure=True`), retrieval, generation, and evaluation methodology unchanged.
- **`Q-030` (TS 38.323 cl. `5.1.4`):** Both stopping/resetting `t-Reordering` and delivering stored PDCP SDUs are conditioned on `t-Reordering` running; `RX_NEXT`/`RX_DELIV` initialization remains outside that timer condition (except for MRB). **Revision check:** Corpus file `ts_38_323_rel17.txt` is **`3GPP TS 38.323 V17.5.0 (2023-06)`**, a minor revision discrepancy relative to the referenced ETSI PDF `V17.4.0` (clause `5.1.4` text matches).
- **`Q-055` (TS 38.323 cl. `5.16.2`):** Added outer `RX_DELIV <= largest discarded COUNT` condition to both timer branches of `Q-055_C4`, `expected_answer`, and attributes; preserved consecutive delivery including discarded SDU COUNT positions with header decompression (if not decompressed before) in `Q-055_C3` and `expected_answer`. **Revision check:** Corpus file `ts_38_323_rel18.txt` is **`3GPP TS 38.323 V18.5.0 (2025-03)`**, exact match to the referenced ETSI PDF `V18.5.0`.
- **`Q-059`:** Set `Q-059_C1.attributes.unit = null` because extracted evidence does not explicitly establish `dBm`; retained `insufficient` / `abstain`.
- **`Q-028`:** Kept `insufficient` / `abstain`; moved corpus search counts (`0` Rel-17 / `3` Rel-18 hits for `ScheduledCell-ListDCI-1-3`) into `notes` so they are not required in a correct generated answer.
- **Corpus-extraction limitations (indexed evidence NOT modified or reconstructed):**
  1. Loss of nested procedural bullet indentation (flattened to single-level `-\t` markers) in `.txt` conversions (e.g., `TS 38.323` `5.1.4`, `5.16.2`).
  2. Stripping of inline mathematical symbols/formulas (e.g., `TS 38.213` `16.2.5`, leaving blank placeholders around `[8-1, TS 38.101-1]`).

---

## 29. Held-Out Benchmark Lock (`60 / 60` Verified) & SHA-256 Hashes (`[LOG-35]`)

- **Approval & Provenance:** Approved by `pragyan` (single human reviewer, AI-assisted evidence auditing; not independent multi-annotator verification). All `30` `test` items (`Q-021`–`Q-030`, `Q-041`–`Q-060`; `64` gold claims) marked `annotation_status="verified"`, `verified_by="pragyan"`.
- **Canonical validation (`validate_benchmark_dataset`):** `valid=True`, `total_items=60` (`dev=10`, `calibration=20`, `test=30`), `verified=60`, `draft_unverified=0`, `0` errors, `0` warnings.
- **Locked SHA-256 hashes** (also saved at `research/results/locked_benchmark_hashes.json`):
  - `natural_questions_pilot10.jsonl`: `26e41d6697bba0bf2d87d028c39e35898b2f17e5d761cd8522925b1e9ee44ca5`
  - `natural_questions_batch20.jsonl`: `e48a7db25127052186136b8873907997e4a3d033c55998ed441deb275934afcf`
  - `natural_questions_batch30.jsonl`: `3b865d89f61ca756c4701f411a06ffd5a402a79613be0f5df1b099613b84e907`
  - `canonical_60_sorted_json`: `52f59681f2fc0fba2ddf2b653088ab7a5b0bd936acf4a29f1c28bf0f6f601711`
  - `test_30_sorted_json`: `e9ece3050d61728c1fba9b64fedc216c14039e3f27a3955efc976d7e2131292b`
- **Freeze status:** Frozen v2 verifier (`8ab8267d...`), thresholds (`min_supported_ratio=1.0`, `abstain_on_critical_failure=True`), retrieval (`enable_hyde=False, top_k=5, max_context_tokens=4000, web_fallback=False`), and generator (`gemini-3.5-flash-lite`) remain untouched.
- **Frozen `test` retrieval & E0 generation cache:**
  - Offline retrieval (`test_retrieval_only.jsonl`): `30 / 30` queries, `5` chunks each (`7m45s`, BGE-M3 + BGE cross-encoder strict local); SHA-256 `77eb3989d05a5fa37addedacfe3091d4858aa6b04de09a9b360e0799d98e916c`.
  - Generation (`test_e0_generations.jsonl`): `30 / 30` valid `gemini-3.5-flash-lite` answers (`5m18s`, `12 RPM` pacing; `Q-055` recovered automatically on attempt 2 after transient `503 UNAVAILABLE` with 65s backoff; zero model changes; zero error sentinels; `E0` abstained=`0/30`, general-knowledge flag=`0/30`, lengths `437`–`3,173` chars); SHA-256 `dd0c0f10071b0c2d2ca8eebb8f560a8d10d235f1b6b43681be14e284e15883bd`.
- **Blind generated-claim audit export (zero verifier predictions; all `draft_unverified`):**
  - `research/data/gold_labels/test_claim_audit_draft.jsonl`: **`126` `draft_unverified` claims** across `30` test questions (`Q-021`:2, `Q-022`:6, `Q-023`:4, `Q-024`:4, `Q-025`:3, `Q-026`:2, `Q-027`:3, `Q-028`:1, `Q-029`:6, `Q-030`:6, `Q-041`:3, `Q-042`:7, `Q-043`:2, `Q-044`:5, `Q-045`:2, `Q-046`:3, `Q-047`:5, `Q-048`:2, `Q-049`:8, `Q-050`:3, `Q-051`:5, `Q-052`:3, `Q-053`:3, `Q-054`:8, `Q-055`:13, `Q-056`:3, `Q-057`:8, `Q-058`:2, `Q-059`:2, `Q-060`:2); SHA-256 `160f9ef856093805606e078b0d8dd5230e9a41435e88d00b63cce1f6b9b653d3`.
  - `research/archives/annotation_reviews/test_claim_audit_package.md`: SHA-256 `53168ce041009a58115f095b9b2461e465c573e1fe087a55fa3e2a495b6bb69f`.
  - Exported all three deliverables (`research/archives/annotation_reviews/test_claim_audit_package.md`, `test_claim_audit_draft.jsonl`, `test_e0_generations.jsonl`) to `/Users/pragyan2905/Downloads/`. Held-out evaluation **NOT** executed pending completion of human claim annotation.

---

## 30. Import of AI-Assisted Held-Out Claim Proposals & `64`-Entry Joint Coverage Draft (`[LOG-36]`)

- **Status:** All `126` generated claims in `research/data/gold_labels/test_claim_audit_draft.jsonl` and all `64` gold-claim entries in `research/data/gold_labels/test_joint_gold_coverage.json` remain **`draft_unverified`** (`annotated_by="pending_human_verification"`) pending single-human-reviewer sign-off by `pragyan` (not independent multi-annotator verification).
- **Pre-import archive:** Original unlabelled `126`-claim draft preserved at `research/results/raw/test_claim_audit_pre_import_126_draft.jsonl`.
- **Integrity:** `126/126` records matched by exact `(question_id, claim_id, immutable claim_hash)`; `claim_text`, `inline_citations`, cached answers, evidence, locked `60`-question benchmark, frozen v2 verifier (`8ab8267d...`), and thresholds (`min_supported_ratio=1.0`, `abstain_on_critical_failure=True`) untouched. Zero held-out evaluation executed.
- **Proposed distributions (`126` claims):** `factually_correct` (`true=98`, `unknown=20`, `false=8`), `retrieved_evidence_supported` (`entailed=93`, `partially_supported=15`, `ambiguous=10`, `not_stated=5`, `contradicted=3`), `citation_supported` (`true=80`, `false=46`), `completeness_tag` (`essential_gold_match=25`, `auxiliary=96`, `unexpected_extra=5`).
- **Joint coverage draft (`64` gold claims):** `38` with `>=1` candidate set (`25` singleton + `13` joint, `0` overlaps; `Q-029_C1` restricted strictly to invariant numerical facts across both releases), `26` explicitly uncovered (`sufficient_claim_sets: []`).
- **Flagged borderline items for human sign-off (no silent edits):** `Q-026 C1/C2` (double negation vs parentheticals), `Q-054 C6` (`COUNT` vs explicit `32 bits`), `Q-059 C1/C2` (`P_CMAX` stripped from `.txt` corpus), and `Q-057 C4` (negative field-absence claim without inline citation). Full cross-check exported to Downloads (`test_claim_import_disagreement_report.md`).

---

## 31. Final Human Sign-Off on `126` Test Claims & `64` Joint Coverage Entries (`[LOG-37]`)

### Adjudication of Four Disputed / Borderline Cases
1. **`Q-026 C1, C2` — Retained `false` / `contradicted` / `citation_supported=false` / `auxiliary`:** Raw Gemini text literally prohibits `"not segmenting"` and `"not including any RLC headers"` (double negation directly contradicting TS 38.322 cl. `4.2.1.1.2`), even though parentheticals state the intended rules; retained literal judgment rather than applying a charitable override.
2. **`Q-054 C6` — Updated to `factually_correct="unknown"`, `retrieved_evidence_supported="not_stated"` (retaining `citation_supported=false`, `completeness_tag="unexpected_extra"`, `matched_gold_claim_id=null`):** While NR PDCP `COUNT` is 32 bits, the generated claim says `"the full COUNT length (or associated sub-fields depending on configuration such as Length of PDCP SN)"` without stating 32 bits, making it indeterminate/ungrounded rather than definitively contradicted.
3. **`Q-059 C1, C2` — Retained `unknown` / `partially_supported` / `citation_supported=false` / `auxiliary`:** Because `.txt` extraction stripped inline threshold symbols from `ts_38_213_rel18.txt` cl. `16.2.5`, Gemini's `$P_{\text{CMAX}}$` cannot be independently verified from the indexed corpus alone (conservative corpus-grounded labeling preserved).
4. **`Q-057 C4` — Retained `true` / `entailed` / `citation_supported=false` / `auxiliary`:** *"It does not carry an embedded SCI format."* Grounded by the complete `8.3.1.2` field listing (no embedded SCI field in SCI 1-B), while `citation_supported=false` accurately penalizes the missing inline citation.

### Locked Verified State & SHA-256 Hashes
- **Provenance:** Final human sign-off by `pragyan` (single human reviewer, AI-assisted blind audit; not independent multi-annotator verification).
- **Verified `126`-claim distributions (`research/data/gold_labels/test_claim_audit_draft.jsonl`):**
  - `factually_correct`: `true=98`, `unknown=21`, `false=7`
  - `retrieved_evidence_supported`: `entailed=93`, `partially_supported=15`, `ambiguous=10`, `not_stated=6`, `contradicted=2`
  - `citation_supported`: `true=80`, `false=46`
  - `completeness_tag`: `essential_gold_match=25`, `auxiliary=96`, `unexpected_extra=5`
- **Verified SHA-256 hashes:**
  - `research/data/gold_labels/test_claim_audit_draft.jsonl`: `39c0f5d44f3bda41f0580ad2a2e4c923fa48f14e68499f387840f7dbdc5a360b`
  - `research/data/gold_labels/test_joint_gold_coverage.json`: `c967fcd1488856834160a04df8b98407293d192bc61552ae4146fd8eb00b100c` (`64/64` gold claims: `38` covered via `25` singleton + `13` joint, `26` explicitly uncovered).
- **Tests:** Updated only the two stale pre-lock status assertions in `tests/test_benchmark_schema.py` (`test20`, `test30`) from `DRAFT_UNVERIFIED`/`pending_human_verification` to `VERIFIED`/`pragyan`; all substantive schema, uniqueness, and cross-split isolation checks preserved.

---

## 32. Final Frozen Held-Out Test Evaluation (`[LOG-38]`)

- **Strict single-shot execution:** Run at commit `474302e` with exact frozen v2 verifier (`verifier_code_sha256: 8ab8267d4ef6550eac6f6e70a595c51d6e733dff20eb5c6d856a6da9bd594b14`), frozen operating point (`min_supported_ratio=1.0`, `abstain_on_critical_failure=True`), offline `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli`, runtime `324.93 s`, NLI load+warmup `1,770.27 ms`, peak RSS `1,816.95 MB`. Zero post-hoc edits or tuning. Controlled stress-test evaluation kept strictly separate.
- **Core held-out results (`n=30`, `126` claims, `64` gold claims, `21` `unknown` factual labels excluded from binary denominator):**
  - `E0_baseline`: `30/0/0`, `cov=1.00`, `risk=0.4333`, `unans_rej=0.00 (0/4)`, `P/R/F1=0.7381/1.0000/0.8493`, `strict=0.3937`, `joint=0.5938 (38/64)`, `lat=0.0 ms`.
  - `E1_guardrails`: `19/0/11`, `cov=0.6333`, `risk=0.4211`, `unans_rej=0.25 (1/4)`, `P/R/F1=0.7600/0.8172/0.7876`, `balAcc=0.5450`, `accCit=0.7400`, `strict=0.2816`, `joint=0.3750 (24/64)`, `lat=1.9 ms`, `AURC=0.0973 [0.633, 0.867]`.
  - `E2_nli_only`: `9/0/21`, `cov=0.3000`, `risk=0.3333`, `unans_rej=0.75 (3/4)`, `P/R/F1=0.7838/0.6237/0.6946`, `balAcc=0.5695`, `accCit=0.7838`, `strict=0.1839`, `joint=0.2188 (14/64)`, `lat=3,275.2 ms`, `AURC=0.1199 [0.300, 0.600]`.
  - `E3_attr_only`: `30/0/0`, `cov=1.00`, `risk=0.4333` (returned full answer), `P/R/F1=1.0000/0.1183/0.2116`, `balAcc=0.5592`, `accCit=1.0000`, `strict=0.3937`, `joint=0.5938`, `lat=57.0 ms`, `AURC=0.0000 [0.067, 0.100]`.
  - `E4_unscoped`: `30/0/0`, `P/R/F1=0.7826/0.3871/0.5180`, `balAcc=0.5420`, `accCit=0.7826`, `lat=3,171.7 ms`, `AURC=0.0238 [0.100, 0.233]`.
  - `E4_combined`: `30/0/0`, `P/R/F1=0.7609/0.3763/0.5036`, `balAcc=0.5215`, `accCit=0.7609`, `lat=2,144.6 ms` (`-32.4%` vs unscoped), `AURC=0.0473 [0.100, 0.233]`.
  - `E5_combined` (frozen `1.0`): `3/0/27`, `cov=0.1000`, `risk=0.3333`, **`unans_rej=1.00 (4/4)`**, `strict=0.0690`, `joint=0.0781 (5/64)`, `lat=2,176.1 ms`, `AURC=0.0473 [0.100, 0.233]`.
- **Key positive validation (`Q-028`):** Every other check — `citation`, `entity_attribute`, `numeric`, `modality`, `condition`, and DeBERTa NLI (`entailment`) — accepted `Q-028 C1`; only Step 5 release verification caught `supported_in_other_release_only` (`Rel-17` vs `Rel-18`). **`release:same_release_conflict` fired `0` times on `test`**, confirming v2's echo fix generalized out-of-sample.
- **Key unfavorable findings:**
  1. `E5` severely over-abstained (`10%` coverage vs `E2` `30%`, `E1` `63.3%`). `E4` significantly trailed `E2` on claim accuracy (`-0.1429`, 95% grouped CI `[-0.2672, -0.0250]`, unadjusted McNemar `p=0.0051`). `E5` significantly trailed `E0` on answer accuracy (`-0.3667`, CI `[-0.6000, -0.1333]`, `p=0.0192`).
  2. `Q-030 C4` (`1/3` error inside `E5` → `33.3%` selective risk): `entity_attribute` and `condition` returned `extraction_uncertain`, and DeBERTa NLI returned `entailment` on flattened `.txt` evidence, letting `R9_nli_compensated_uncertainty` pass an unconditioned delivery bullet.
  3. Dominant `E4` rejection reasons (`80/126`): `citation_missing` (`16`), `nli:scoped_contradiction` (`12`), `attr:entity_mismatch` (`9`), `numeric:value_mismatch` (`8`), `modality:polarity_reversal` (`8`), `attr:value_or_unit_mismatch` (`7`), `condition:unsupported_generalization` (`5`), `condition:overspecification` (`5`).
  4. `E4 vs E3` highlights why cluster-aware CIs matter: diff `+0.1032`, 95% grouped bootstrap CI `[-0.0147, +0.2222]` (crosses `0`), vs exploratory unadjusted McNemar `p=0.0410`.
  5. `E4 vs E4_unscoped`: `-0.0159` (CI `[-0.0602, +0.0265]`, `p=0.7266`, not significant), while scoping saved `32.4%` latency.
- **Saved artifacts:** `research/results/tables/held_out_test_{e0_e5_results.json,summary_metrics.json,experimental_summary.md}` and `research/results/figures/held_out_test_{metric_comparison,risk_coverage,latency_comparison,category_breakdown}.png` (also copied to `/Users/pragyan2905/Downloads/held_out_test_results/`).

---

## 33. Post-Evaluation Audit, Draft Controlled Stress-Test Benchmark & v3 Improvement Plan (`[LOG-39]`)

### A. Final Natural Held-Out Audit (`n=30`: `26` Answerable, `4` Unanswerable; `126` Claims)
- **Exact 4-way outcome counts (`CA` / `IA` / `CAb` / `IAb`):**
  | Config | `CA` | `IA` (`ans_err + unans_err`) | `CAb` | `IAb` (FAR on `26`) | Overall Acc | Verif Lat Mean (ms) |
  |---|---:|---:|---:|---:|---:|---:|
  | `E0_baseline` / `Trivial Always-Answer` | `17` | `13` (`9 + 4`) | `0` | `0` (`0.0%`) | `0.5667` | `0.0` |
  | `E1_guardrails_baseline` | `11` | `8` (`5 + 3`) | `1` | `10` (`38.5%`) | `0.4000` | `1.9` |
  | `E2_nli_only_baseline` | `6` | `3` (`2 + 1`) | `3` | `18` (`69.2%`) | `0.3000` | `3,275.2` |
  | `E3` / `E4_unscoped` / `E4` *(non-abstaining)* | `17` | `13` (`9 + 4`) | `0` | `0` (`0.0%`) | `0.5667` | `57.0` / `3,171.7` / `2,144.6` |
  | **`E5_combined_abstention` (frozen `1.0`)** | **`2`** | **`1` (`1 + 0`)** | **`4`** | **`23` (`88.5%`)** | **`0.2000`** | **`2,176.1`** |
  | `Trivial Always-Abstain` | `0` | `0` | `4` | `26` (`100.0%`) | `0.1333` | `—` |
- **Key audit disclosures:**
  1. **`E5` achieved `100%` unanswerable rejection on only `4` unanswerable questions while incorrectly abstaining on `23/26` (`88.5%`) answerable questions.**
  2. **Calibration risk target did NOT generalize:** `0%` empirical risk (`≤10%` target on `4/20` answered calibration queries) shifted to **`33.3%` risk** (`1/3` answered held-out test queries).
  3. **Verification latency vs end-to-end RAG latency:** On `test_e0_generations.jsonl`, baseline retrieval mean/median = `15,118.0 / 14,874.3 ms`, generation mean/median = `3,333.2 / 2,684.3 ms`, end-to-end (`Ret+Gen`) = **`18,451.1 / 18,199.3 ms`**. Verification overhead adds `~11.8%` (`E5`: `2,176.1 ms`) vs `~17.8%` (`E2`: `3,275.2 ms`).
  4. **Class distribution & denominators (`126` verified test claims):** `93` entailed positive vs `33` non-entailed negative (`trivial_always_reject_accuracy = 0.2619`); `21` `unknown` factual claims excluded from binary `claim_factual_agreement` denominator (`n=105`). `AURC` values span differing coverage intervals and are **not directly comparable**.
  5. **`Q-028` framing:** Treated strictly as an **illustrative case study** of wrong-release attribution detection, NOT proof of universal superiority. Zero `release:same_release_conflict` flags on `test` alone does NOT prove absence of regressions.

### B. Controlled Stress-Test Benchmark Preparation (`draft_unverified`, NOT Executed)
- **Audit finding:** Only generator tooling (`research/data/stress_test_builder.py`) existed previously; no controlled stress-test JSONL dataset had been created.
- **Prepared dataset (`research/experiments/build_controlled_stress_tests.py` → `research/data/questions/controlled_stress_tests_draft.jsonl`):**
  - **`170` `draft_unverified` cases** across `18` systematically selected parent questions (`dev`: `5` / `51` cases; `calibration`: `6` / `50` cases; `test`: `7` / `69` cases) — **NOT selected from observed held-out verifier successes or failures**.
  - **Class balance:** `87` `entailed` (`51.2%`) vs `83` non-entailed (`48.8%`: `contradicted=58`, `partially_supported=23`, `not_stated=2`).
  - **Validation:** `validate_stress_test_dataset` → `valid=True`, `0` errors, strict `(split, source_group)` isolation verified.
  - **Coverage gap flagged for review:** `modality_mismatch` (strengthening `may`/`should` → `shall`) has `0` auto-generated items among these 18 parents; reviewer may optionally add 2–3 `may→shall` items from existing clauses (`Q-042`, `Q-051`, `Q-052`).
- **Pre-planned vs post-hoc distinction:** Pre-planned evaluations = natural `E0`–`E5` + `E4_unscoped` + balanced controlled stress test (pending human verification). Any future v3 changes or diagnostics triggered by held-out failures are explicitly **post-hoc** and require a **new independent held-out benchmark**.
- **Review package exported to Downloads (`/Users/pragyan2905/Downloads/stress_test_review_package/`):** `controlled_stress_tests_draft.jsonl`, `research/archives/annotation_reviews/stress_test_annotation_package.md`, `annotation_guidelines.md`, `stress_test_distribution_summary.md`. **Stress tests NOT executed.**

### C. Verifier v3 Improvement Plan (Design Only — Zero Code Changes)
- Created `paper/verifier_v3_improvement_plan.md` documenting root causes, proposed solutions, affected modules, complexity, assumptions/thresholds, benefits, disadvantages, and required experiments across all 8 limitation areas. Frozen v2 remains completely untouched.

---

## 34. Verifier v3 Strategy Revision, Independent `E2` vs `E4` Failure Analysis & Corrected `188`-Case Stress Tests (`[LOG-40]`)

- **Strict freeze verified:** Zero v3 code implemented; zero edits to `research/verification/*`, thresholds, held-out labels, or cached generations; frozen v2 `verifier_code_sha256` confirmed unchanged at `8ab8267d4ef6550eac6f6e70a595c51d6e733dff20eb5c6d856a6da9bd594b14`. Zero held-out or stress-test evaluations executed.
- **Reproduced `E2` vs `E4` paired 2×2 table (`n=126` verified test claims):** `both_acc`: `31` sup / `10` unsup; `E2_only`: `27` sup / `6` unsup; `E4_only`: `4` sup / `1` unsup; `both_rej`: `31` sup / `16` unsup.
- **Post-hoc diagnosis (`paper/v2_failure_analysis.md`):**
  - In **`18 / 27` (`66.7%`)** supported claims lost between `E2` and `E4`, `E4`'s own scoped DeBERTa returned `entailment` yet v2 deterministic rules vetoed it (`R2`: `8`, `R3`: `6`, `R4`: `4`, `R8`: `3`, `R12`: `3`, `R5`: `2`, `R7`: `1`).
  - Of `6` unsupported claims caught by `E4` but missed by `E2`, only `2/6` (`Q-028 C1` release, `Q-051 C2` condition branch) were intended technical-safeguard detections; `4/6` were incidental (`attr`/`release` missing).
  - On `13 / 23` (`56.5%`) answerable queries abstained by `E5`, **all** `E4`-rejected claims were `auxiliary`.
  - Cached `E0` theoretical completeness ceiling: `0.3937` strict (`25/64`), `0.5938` joint (`38/64`). Of `26` uncovered gold claims, `23` (`88.5%`) were available in retrieved chunks and `3` (`Q-027_C2`, `Q-028_C1`, `Q-055_C1`) were missing from retrieval.
- **Source structure audit (B7):** `0` `.docx` and `0` `.pdf` files exist in the repository; only the `16` extracted `.txt` files exist in `existing_application/data/`.
- **Clopper–Pearson correction (B8):** For a **fixed** policy observing `k=0` errors in `n=4` independent answered examples, the one-sided `95%` upper bound is `1 - 0.05^(1/4) ≈ 52.71%` (not vacuously `1.0`). Multi-policy selection requires Bonferroni/LTT adjustment.
- **Controlled stress-test corrections (`Part C`, `draft_unverified`, NOT executed):**
  - Rebuilt `research/data/questions/controlled_stress_tests_draft.jsonl` (`188` cases: `dev=45`, `calibration=50`, `test=93`; **`98` `entailed` (`52.1%`) vs `90` non-`entailed` (`47.9%`: `contradicted=61`, `partially_supported=26`, `not_stated=3`)**, `valid=True`, `0` errors).
  - Fixed: removed malformed `ST_Q029_Q-029_C1_REL` (`Rel-18 and Rel-18`), removed `6` duplicate `Q-008_C2`/`Q-001_C2` claim texts, reassessed `ST_Q010_Q-010_C3_REL` → `not_stated`, fixed `'dL DCCH'` casing, updated mutated `attributes` (logged deltas in `notes`), and added `4` authentic `may → shall` `modality_mismatch` strengthening items (`Q-042`, `Q-048`, `Q-051`, `Q-052`).
- **Design deliverables created:** `paper/v2_failure_analysis.md`, revised `paper/verifier_v3_improvement_plan.md` (B1–B8), `paper/v3_fusion_decision_table.md`, `paper/v3_experimental_protocol.md`, `paper/v3_compute_and_annotation_budget.md`, `research/data/gold_labels/stress_test_correction_report.md`, updated `research/archives/annotation_reviews/stress_test_annotation_package.md` & `stress_test_distribution_summary.md`, and review ZIP `/Users/pragyan2905/Downloads/v3_design_review_package.zip`.

---

## 35. Isolated Verifier v3 Implementation, Corrected `187`-Case Stress Tests & `dev`-Only Diagnostics (`[LOG-41]`)

- **Branch & Integrity:** Branch `v3-architecture` branched from `add4e4a` (`main`). Frozen v2 (`research/verification/*`) is **completely untouched**: `verifier_code_sha256` verified exact match at `8ab8267d4ef6550eac6f6e70a595c51d6e733dff20eb5c6d856a6da9bd594b14`. Zero historical results, cached answers, or verified gold labels modified; zero formal stress, calibration, or held-out evaluations executed; zero pushes to GitHub.
- **Commits on `v3-architecture`:**
  - `e3d8443` — Isolated `research/v3/` package (`12` modules: `schemas.py`, `question_requirements.py`, `context_extractor.py`, `evidence_mapper.py`, `nli_first_fusion.py`, `disagreement_recheck.py`, `selective_answering.py`, `configs.py`, `pipeline.py`, `evaluation.py`, `generation_prompts.py`, `__init__.py`). Implements B1–B6: NLI-first 11-rule / 9-state fusion table, non-circular entity alignment, scope-safe `_aggregate_v3_nli()` (no blind v2 `contradiction_precedence`), bounded 1-pass B4 recheck (`≤4` dedup windows, median entailment, pair cache), requirement-aware B5 selective answering (auxiliary drop without blocking essential claims; aux-only → abstain), independent per-config thresholds, fail-closed annotation hash/span/pairing validator, and explicit micro vs macro strict completeness.
  - `3bb49e0` — Corrected controlled stress benchmark from `188` → **`187` `draft_unverified` cases** (`research/data/questions/controlled_stress_tests_draft.jsonl`), archived pre-v3 snapshot (`research/results/raw/controlled_stress_tests_pre_v3_188_draft.jsonl`), and added evaluation-only multi-dimensional sidecar (`research/data/gold_labels/controlled_stress_tests_dimensions_draft.jsonl`, `21` independent source-clause clusters merging `Q-001` & `Q-008` under `ts38.323_cl4.3.1`). `25` diffs vs `188`: removed dangling `ST_Q044_Q-044_C2_COND_OMIT` + `24` semantic/fidelity label & cluster corrections (`Q-055` `<=→<` → `partially_supported`, `Q-001` `max→min` → `not_stated`, `may→shall` → `partially_supported`, entity/parameter swaps → `not_stated`, 3 Rel-18 additions in Rel-17 → `not_stated`). Updated `stress_test_distribution_summary.md` and `research/archives/annotation_reviews/stress_test_annotation_package.md` to match `187`.
  - Follow-up commit on `v3-architecture` — Added `all_retrieved_chunks` forwarding in `evaluate_safeguards` / `pipeline.py` (so cross-release checks inspect all retrieved corpus passages rather than only the single cited chunk), `tests/test_v3_architecture.py`, `run_v3_dev_diagnostics.py`, `run_dev_prompt_pilot.py`, `paper/ieee_methodology_outline.md`, `fresh_benchmark_exclusion_manifest.json`, and updated docs/logs.
- **Test Suite Status (`pytest tests/ -q`):** **`118 passed, 0 failed, 1 xfailed in 9.70s`**.
  - Expected strict failure (`@pytest.mark.xfail(strict=True)`): `test_syn14_unqualified_release_verb_evolution_known_limitation` — documents an unpatched frozen-v2 `release_verification.py` limitation where Rel-17 (`clear VarRLF-Report`) vs Rel-18 (`set elapsedTimeT316 in VarRLF-Report`) differing only in action verb returns `consistent_across_releases` even when `all_retrieved_chunks` forwards both releases. Structured numeric cross-release diff (`T316: 100 ms` vs `200 ms`) correctly triggers `release:missing_release_qualifier` veto.
  - Known separate app test note: `existing_application/tests/run_pipeline_test.py` requires optional `ddgs` package (`ModuleNotFoundError: No module named 'ddgs'`) and is excluded from the research suite.
- **Real Cached DeBERTa `dev` Diagnostics (`research/results/raw/v3_dev_diagnostics.json`):**
  - Hardware/runtime: `macOS-15.5-arm64` (M4 16 GB), Python `3.13.5`, `torch 2.10.0`, `transformers 5.27.1`, `sentence_transformers 6.3.0`, `pydantic 2.13.4`, `pytest 8.3.4`.
  - NLI model: `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli` (`6f5cf0a2b59cabb106aca4c287eed12e357e90eb`), load+warmup **`2473.8 ms`**, peak RSS **`813.44 MB`**.
  - **`DEV-10` observed (unlabelled for v3 extractor — NO stale v2 claim labels reused):**
    | Config | Decisions | Claims | `fb_rate` | Inf Err | Mean Lat (ms) |
    |---|---|---:|---:|---:|---:|
    | `NLI_policy` | `abstain=7, partial=1, answer=2` | `25` | `0.00` | `0` | `905.90` |
    | `NLI_recheck` | `abstain=6, partial=1, answer=3` | `25` | `0.72` | `0` | `4,106.24` |
    | `V3_base` | `abstain=6, partial=1, answer=3` | `25` | `0.00` | `0` | `873.57` |
    | `V3_full` | `abstain=5, partial=1, answer=4` | `25` | `0.76` | `0` | `4,615.40` |
    - **Honest compute finding:** Real B4 fallback rate (`0.72–0.76`) is ~2.5× higher than the initial `0.25–0.35` projection, raising `V3_full` mean verification latency from `874 ms` → `4,615 ms` (`~25%` of `18.5 s` end-to-end RAG latency, still comfortably inside `813 MB` RSS).
  - **`Synthetic DEV-16 Suite` (real DeBERTa, balanced `7` supported / `9` unsupported):**
    | Config | `P` | `R` | `F1` | `balAcc` | `FRR` | `FAR` | `fb` | Lat (ms) |
    |---|---:|---:|---:|---:|---:|---:|---:|---:|
    | `NLI_policy` | `0.625` | `0.714` | `0.667` | `0.691` | `0.286` | `0.333` | `0` | `212.97` |
    | `NLI_recheck` | `0.667` | `0.857` | `0.750` | `0.762` | `0.143` | `0.333` | `7` | `246.84` |
    | `V3_base` | `0.833` | `0.714` | `0.769` | `0.802` | `0.286` | `0.111` | `0` | `142.71` |
    | `V3_full` | `0.857` | `0.857` | `0.857` | `0.873` | `0.143` | `0.111` | `8` | `240.92` |
    - **Two remaining `V3_full` misses (both honestly documented, no heuristic hacks):**
      1. `SYN_02_UNIT_CONV` (`1 second` vs `1000 ms`): DeBERTa-v3 neural tokenizer predicted `contradiction` (`T7_nli_contradiction`) even though deterministic `numeric` verified equivalence.
      2. `SYN_14_UNQUAL_REL`: Frozen-v2 `verify_release_consistency` verb-level evolution blind spot (`xfail(strict=True)`).
- **`DEV` Generation Prompt Pilot (`orig_v1` vs `constrained_v3`):** `10` free-tier `gemini-3.5-flash-lite` calls completed cleanly (`0` errors, `answered_from_general_knowledge=0`, mean length `385.3` chars [range `218–599`] vs `549.1` chars baseline, mean citations `1.3` [range `1–2`] vs `1.1` baseline, mean latency `2,802.6 ms`). Exported blind randomized A/B comparison (`research/archives/annotation_reviews/dev_prompt_blind_comparison.md` + `research/results/raw/dev_prompt_blind_key.json`) for human review; no prompt auto-selected.
- **Fresh Independent Benchmark Isolation (`research/data/questions/fresh_benchmark_exclusion_manifest.json`):** Excludes all `72` prior question IDs, `60` source groups, and `84` `(ts_number, clause_id)` pairs; **`103` unused candidate clauses** remain across all `8` specs (`38.211:14, 38.212:13, 38.213:9, 38.214:14, 38.321:11, 38.322:11, 38.323:18, 38.331:13`). Actual curation of the fresh `20 cal + 40 test` questions is **deferred until after architecture, prompt, and protocol freeze** per the isolation requirement.

---

## 36. Final Time-Bounded v3 Correctness & Cached Empirical Optimization Pass (`[LOG-42]`)

- **Integrity Verified:** Frozen v2 (`research/verification/*`) remains **completely untouched** (`verifier_code_sha256: 8ab8267d4ef6550eac6f6e70a595c51d6e733dff20eb5c6d856a6da9bd594b14`). Zero paid APIs, zero new heavyweight models, zero calibration or held-out test data used for optimization (strictly `dev_e0_generations.jsonl` + `SYN-16`). No push to GitHub.
- **Targeted Correctness Fixes (`research/v3/`):**
  1. **Requirement completeness & compound requirements (`question_requirements.py`, `selective_answering.py`):** Expanded `_SUBQ_SPLIT_RE` for compound imperatives (`list/state/explain/identify/specify/describe`) without splitting coordinated entities (`Serving Cell ID and BWP ID`); exposed `req_overlap_threshold` / `req_uncertain_overlap_threshold`; promoted `role_uncertain` claims that serve as direct dependencies of essential claims; added multi-release comparison completeness (a `Rel-17 vs Rel-18` comparison is unresolved unless accepted claims cover **every** requested release).
  2. **Cross-release evidence filtering (`evidence_mapper.py`, `disagreement_recheck.py`):** Hard `_release_compatible()` filter prevents incompatible-release chunks from entering `inh_valid`, recovery, conjunctive missing-ID lookup, or B4 recheck windows (while `evaluate_safeguards(..., all_retrieved_chunks=...)` still sees all retrieved passages for `missing_release_qualifier` detection).
  3. **Equivalent-unit normalized NLI (`nli_first_fusion.py`, `pipeline.py`):** Added `build_unit_normalized_hypothesis()` — ONLY when deterministic `numeric` returns `matched` AND raw NLI predicts `contradiction` AND claim/evidence use different surface units for the exact same canonical value/range/dim/inclusivity (`1 second` ↔ `1000 ms`), rewrites only that span to the evidence unit and re-scores with cached DeBERTa. Transparently emits `T9_nli_unit_normalized_support` while preserving raw NLI contradiction in traces. Wrong values/entities still reject!
  4. **Verb-level cross-release evolution (`nli_first_fusion.py`):** Added `_detect_unqualified_verb_release_evolution()` (uses `(?<![A-Za-z0-9-])` boundaries so hyphenated IDs like `VarRLF-Report` never trigger false verb matches!). Resolves `SYN_14_UNQUAL_REL` inside v3 (`release:missing_release_qualifier_verb_evolution`) with zero edits to frozen v2; identical actions across releases stay `matched`.
  5. **Recheck aggregation (`disagreement_recheck.py`):** Added `_window_shares_claim_anchor()` so unrelated supporting windows cannot rescue contradictions or manufacture conflicts; cited contradictions with zero anchor-matched supporting windows stay `CONTRADICTION`; genuine anchor-matched conflicts emit `final_label="neutral"` (never `"entailment"`) with `contradictory_window_found=True` (caught directly by updated `T6`).
  6. **Honest citation-support evaluation & joint coverage (`evaluation.py`):** Replaced misleading non-empty repair check with separate `original_citation_support_rate`, `accepted_claim_original_citation_support_rate`, `repaired_evidence_gold_hit_rate` (overlap with gold evidence IDs), and `repaired_evidence_available_rate`. Integrated `compute_joint_gold_claim_coverage` from `research/evaluation/joint_coverage.py` (evaluation-only).
  7. **True independent legacy baseline execution (`pipeline.py`):** `E0`, `E1`, `E2`, and `E5_v2` now dispatch directly to the actual frozen v2 modules (`extract_claims`, `map_claims_to_evidence`, `run_deterministic_checks`, `LocalNLIVerifier`, `decide_abstention`, `verify_claims_combined`, `decide_combined_abstention`).
- **Regression Tests (`pytest tests/ -q`):** **`124 passed, 0 failed, 0 xfailed in 9.78s`** (6 new tests added; `SYN_14_UNQUAL_REL` promoted from `xfail` to passing!).
- **Cached Empirical `dev` Threshold Sweep (`research/experiments/run_v3_dev_threshold_sweep.py` → `research/results/raw/v3_dev_threshold_sweep.json`):**
  - `35` settings tested in **`66.86s`** using disk+memory pair cache (`v3_dev_nli_pair_cache.json`: `2,916` hits / `108` misses, peak RSS **`977.06 MB`**).
  - **Key comparative results (`SYN-16` + `DEV-10` runtime):**
    - `E0` (`legacy`): `P=0.438, R=1.000, F1=0.609, balAcc=0.500`
    - `E1` (`legacy`): `P=0.500, R=0.857, F1=0.632, balAcc=0.595`
    - `E2` (`legacy`, `min_ratio=0.50`): `P=0.625, R=0.714, F1=0.667, balAcc=0.691` (`DEV-10: 2/4/4`)
    - `E5_v2` (`legacy`, `min_ratio=1.0`): `P=0.833, R=0.714, F1=0.769, balAcc=0.802` (`DEV-10: 3/0/7`)
    - `NLI_policy`: `P=0.625, R=0.714, F1=0.667, balAcc=0.691` (`DEV-10: 2/1/7, covR=4/14`)
    - `NLI_recheck`: `P=0.667, R=0.857, F1=0.750, balAcc=0.762` (`DEV-10: 4/1/5, covR=6/14, fb=0.76`)
    - `V3_base`: `P=1.000, R=0.857, F1=0.923, balAcc=0.929` (`DEV-10: 4/0/6, covR=7/14`)
    - **`V3_full` (with `recheck_margin_band=0.25`):** **`P=1.000, R=1.000, F1=1.000, balAcc=1.000`** (`DEV-10: 6/0/4, covR=9/14, fb=0.16`)
    - `no_unit_norm` ablation: `R` drops `1.000 → 0.857` (`F1=0.923`, missing `SYN_02_UNIT_CONV`).
    - `req_matching` (`ov=0.35_unc=0.15`): `DEV-10` drops `6/0/4 (9/14)` → `4/2/4 (8/14)`.
  - **Real uncached M4 wall-clock latency (`DEV-10`):**
    - `band=None` (`fb=20/25 = 0.80`): **`4,224.80 ms/q`**
    - `band=0.25` (`fb=4/25 = 0.16`): **`1,649.51 ms/q`** (**`2.56×` faster verification**, **`5×` fewer fallbacks**, identical `SYN-16` & `DEV-10` decisions!).
- **Honest Limitations:** `SYN-16` (`n=16`) saturated at `1.000` for `V3_full`, so `nli_thresholds`, `evidence_alignment`, and `max_recheck_windows` are flat on `dev` — **do NOT claim they are empirically optimal**. Final operating-point selection is deferred strictly to the **pre-registered `12`-point grid** in `paper/v3_calibration_grid.md` on the **fresh `20`-question calibration split** prior to unlocking the fresh `40`-question held-out test.

---

## 37. v3 Freeze at `ab8a18e`, Evaluation Fixes, C01–C12 Runner & Fresh `20 + 40` Draft Natural Benchmark (`[LOG-43]`)

- **Architectural Freeze:** Verifier v3 core architecture (`research/v3/{configs,context_extractor,disagreement_recheck,evidence_mapper,generation_prompts,nli_first_fusion,pipeline,question_requirements,schemas,selective_answering}.py`) is **frozen at commit `ab8a18e`** — zero architectural redesign or heuristic optimization performed.
  - `frozen_v2_verifier_code_sha256`: `8ab8267d4ef6550eac6f6e70a595c51d6e733dff20eb5c6d856a6da9bd594b14` (unchanged).
  - Pre-freeze `v3_code_sha256` (`ab8a18e`): `824068beb3cdbddc0ea9ceb1c23f5f5e86f042c48ad0ebf07ba5062829697e36`.
- **Evaluation-Only & Runner Updates:**
  1. **Gold evidence ID → retrieved chunk UUID resolution (`research/v3/evaluation.py`):** Added `resolve_gold_evidence_chunk_uuids()` mapping `EV-*` to actual retrieved chunk UUIDs via explicit `chunk_id` or exact `(ts_number, release_version, clause_id)` + text-anchor match. Strictly separated `original_citation_support_rate` (human semantic citation support) from `repaired_evidence_gold_chunk_uuid_match_rate` (structural UUID match ONLY, explicitly NOT semantic citation support).
  2. **Jointly satisfied gold claims & dual annotation validation (`research/v3/evaluation.py`):** `evaluate_v3_reports()` now credits jointly satisfied compound gold claims in `full_answer_correct` / `valid_partial_answer` / `overall_useful_answer_coverage` while preserving `strict_*` 1-to-1 metrics separately. Added `validate_dual_extraction_annotations()` enforcing separate independent annotation files for `legacy_v2` (`E0`, `E1`, `E2`, `E5_v2`) and `v3.0` (`NLI_policy`, `NLI_recheck`, `V3_base`, `V3_full`).
  3. **Explicit risk denominators & zero-coverage handling (`research/v3/evaluation.py`, `research/experiments/run_v3_calibration_and_eval.py`):** Added `risk_numerator`, `risk_denominator`, `empirical_selective_risk` (`None` on zero coverage), `clopper_pearson_95_upper` (`None` on zero coverage), and fail-closed `C01`–`C12` calibration runner (`select_calibration_winner` never treats zero coverage as `0%` risk!).
- **Tests (`pytest tests/ -q`):** **`127 passed, 0 failed, 0 xfailed in 9.14s`** (3 new smoke/unit tests in `tests/test_v3_calibration_and_eval.py`).
- **Fresh Independent Natural Benchmark Draft (`draft_unverified`, zero evaluation run):**
  - Prioritized over the `187`-case stress benchmark due to the one-week submission deadline.
  - **`fresh_calibration_20_draft.jsonl` (`20` items):** All `8` specs (`38.211:4, 38.212:2, 38.213:3, 38.214:3, 38.321:2, 38.322:2, 38.323:2, 38.331:2`), `3` Rel-18-only `insufficient_evidence` + `17` shared answerable.
  - **`fresh_test_40_draft.jsonl` (`40` items):** All `8` specs (`38.211:5, 38.212:5, 38.213:5, 38.214:5, 38.321:6, 38.322:4, 38.323:4, 38.331:6`), `6` Rel-18-only `insufficient_evidence` + `34` shared answerable.
  - **Strict isolation verified:** Zero overlap with all `72` prior questions, all `187` controlled stress-test parents, and between fresh `calibration` and `test`.
  - **All `60` remain `draft_unverified` (`verified_by="pending_human_verification"`).** Human must review/refine draft question phrasing, gold claims, structured attributes, and confirm Rel-18-only absence against official ETSI PDFs before verification.
- **Exported Review Folders:**
  - `/Users/pragyan2905/Downloads/fresh_natural_benchmark_review/` (both Markdown annotation packages, both JSONLs, `annotation_guidelines.md`, `v3_calibration_grid.md`).
  - `/Users/pragyan2905/Downloads/blind_generation_prompt_comparison/` (`research/archives/annotation_reviews/dev_prompt_blind_comparison.md` ONLY — key intentionally withheld for blind human selection!).
- **Remaining Limitations:** Draft fresh questions are template-phrased starting points from verbatim corpus clauses and require human refinement/verification; `187`-case stress set remains secondary/unverified; `nli_thresholds` & `max_recheck_windows` await empirical selection via `C01`–`C12` on the verified fresh `20`-question calibration split.

---

## 38. Decoded Blind Prompt Selection & Revised `FCAL-001`–`FCAL-020` Draft Calibration Set (`[LOG-44]`)

- **Frozen Architecture & Isolation:** Frozen v2 (`8ab8267d4ef6550eac6f6e70a595c51d6e733dff20eb5c6d856a6da9bd594b14`), frozen v3 (`ab8a18e`), `fresh_test_40_draft.jsonl`, and `paper/v3_calibration_grid.md` remain **untouched**.
- **Blind A/B Prompt Key Decoded (`dev_prompt_blind_key.json`):** `Q-001..Q-010` preferences (`B, A, Tie, B, B, B, A, A, B, B`) decode to **`constrained_v3` = 7**, **`orig_v1` = 2**, **`Tie` = 1** (`constrained_v3` recommended pending human approval).
- **`FCAL-001`–`FCAL-003` Rel-17 Absence Audit:** Confirmed **`0` hits** across all 8 `ts_*_rel17.txt` files for equivalent terminology (`sidelink PRS`/`SL-PRS` in `TS 38.211 V17.10.0` vs `V18.10.0`; `UTO-UCI`/`unused transmission occasion` in `TS 38.213 V17.13.0` vs `V18.9.0`; `bandwidth aggregation`/`prs-BandwidthAggregation`/`linkage.*PRS` in `TS 38.214 V17.16.0` vs `V18.11.0`).
- **Source Isolation & Revised Calibration Dataset:** Applied all `20` revised Q/A pairs, rebuilt **`36` atomic gold claims** and structured `ClaimAttributes` from verbatim corpus passages (`20/20` `verified_quote` checks passed; `0` exact clause overlap; `0` 100-char passage shingle overlap; `4` structural parent-child section links documented in `research/archives/review_reports/fresh_calibration_20_review_report.md`). All `20` items remain **`draft_unverified`** (`verified_by="pending_human_verification"`).

---

## 39. Calibration Benchmark Lock, `constrained_v3` Generation & Blind Dual-Extraction Audit Export (`[LOG-45]`)

- **Approved Prompt & Freeze Verified:** User (`pragyan`) approved `constrained_v3` (`7` vs `2`, `1` tie in decoded blind dev comparison). Frozen v2 (`8ab8267d4ef6550eac6f6e70a595c51d6e733dff20eb5c6d856a6da9bd594b14`), frozen v3 architecture (`ab8a18e`), pre-registered `C01`–`C12` grid (`paper/v3_calibration_grid.md`), and all `40` held-out test questions (`fresh_test_40_draft.jsonl`) remain **untouched**.
- **Correction to `[LOG-44]` / `research/archives/review_reports/fresh_calibration_20_review_report.md`:** Corrected clause references for `FCAL-007` (`TS 38.214 cl.5.1.2.2`, parent of `FCAL-015` `TS 38.214 cl.5.1.2.2.1` and held-out `5.1.2.2.2`/`5.1.2.2.3`; prior `5.1` is parent of `FCAL-007` with zero shared passage text).
- **Final 7 Calibration Corrections & Lock (`research/data/questions/fresh_calibration_20_verified.jsonl`):**
  1. Restored explicit `3GPP TS XX.XXX Release 17` references in `FCAL-004`–`020`.
  2. Preserved PUCCH transmission condition in `FCAL-005` question and both gold-claim `condition` attributes.
  3. Removed unrequested `BCH`/`DL-SCH` channel names from essential `FCAL-011` claims `C1`/`C2`.
  4. Preserved `"the UE may assume"` and `"last monitoring period"` in `FCAL-014` expected answer and `C1`.
  5. Explicitly preserved upper-layer delivery as soon as RLC SDUs are available in `FCAL-017` expected answer and `C2`.
  6. Corrected `FCAL-007`/`FCAL-015` clause references in `research/archives/review_reports/fresh_calibration_20_review_report.md` and log.
  7. Strictly limited `FCAL-001`–`003` absence statements to the **indexed Rel-17 corpus** (not entire 3GPP releases).
  - **Locked SHA-256 (`fresh_calibration_20_verified.jsonl`, `20` items, `36` atomic gold claims, `verified_by="pragyan"`):** `843f6ab8bae9b15f10edf252dc119389658d11bd9b886a24d2a5ef2ae79a2906`.
- **Frozen Retrieval & `constrained_v3` Generation (`research/experiments/generate_fresh_calibration_v3.py`):**
  - Retrieval cache (`research/results/raw/fresh_calibration_20_retrieval_only.jsonl`, `sha256: b902a0a0f68064fa...`): frozen Steps 02–07 (`strict_local=True`, `top_k=5`, `max_context_tokens=4000`, `enable_hyde=False`, `mean_ret_ms=8,600.3 ms`).
  - Cached generations (`research/results/raw/fresh_calibration_20_generations.jsonl`, `sha256: a04df34d842be420...`): `20/20` valid `gemini-3.5-flash-lite` responses under `constrained_v3` (`answered_from_general_knowledge=0`, `mean_gen_ms=4,010.2 ms`, `mean_len=441.1` chars).
- **Separate Blind Claim-Audit Exports (ZERO Verifier Predictions, ALL `draft_unverified`):**
  - **`legacy_v2` (`46` claims):** `research/data/gold_labels/fresh_calibration_legacy_claim_audit_draft.jsonl` (`e67889584525307c...`), `research/archives/annotation_reviews/fresh_calibration_legacy_claim_audit_package.md`, and `research/data/gold_labels/fresh_calibration_legacy_joint_coverage_template.json` (`4221a189a514ae7a...`).
  - **`v3.0` (`39` claims):** `research/data/gold_labels/fresh_calibration_v3_claim_audit_draft.jsonl` (`0a2088e7049347f9...`), `research/archives/annotation_reviews/fresh_calibration_v3_claim_audit_package.md`, and `research/data/gold_labels/fresh_calibration_v3_joint_coverage_template.json` (`d209f639fdfefd24...`).
  - **Calibration (`C01`–`C12`) NOT executed:** Awaits human review of the `legacy_v2` and `v3.0` claim audits and joint-coverage templates.

---

## 40. Reviewed Calibration Import, Narrow `FCAL-018` Fix & Pre-Registered `C01`–`C12` Execution (`[LOG-46]`)

- **Strict Freeze & Isolation Maintained:** Frozen v2 (`8ab8267d4ef6550eac6f6e70a595c51d6e733dff20eb5c6d856a6da9bd594b14`), frozen v3 architecture (`ab8a18e`), and all `40` held-out test questions (`fresh_test_40_draft.jsonl`) remain **untouched**. Zero post-calibration tuning performed.
- **Proposal Validation & Archive:** Validated all `85` claim annotations (`46` `legacy_v2`, `39` `v3.0`) and `72` joint-coverage entries (`0` hash/span/version mismatches) from `fresh_calibration_reviewed_proposals.zip` (`sha256: 3e54c2c8b5d8d2fb...`). Archived pre-`FCAL-018` benchmark (`843f6ab8bae9b15f...`) to `research/results/raw/fresh_calibration_20_verified_pre_fcal018_archive.jsonl` and applied the narrow `FCAL-018` gold-only fix (`expected_answer` & `FCAL-018_C1` omit unrequested normal/relay details, keeping cached generations `a04df34d...` unchanged; new dataset `sha256: 29383900d3cd463185f7d898086e4a698375ea5de83b77177fcf24c71404bc1e`).
- **Verified Calibration Annotations (`annotated_by="pragyan"`, single-reviewer AI-assisted provenance):**
  - `fresh_calibration_legacy_claim_audit_verified.jsonl` (`b8f432c55a68b015...`) + `fresh_calibration_legacy_joint_coverage_verified.json` (`1daa36635b52be1c...`).
  - `fresh_calibration_v3_claim_audit_verified.jsonl` (`5bcd45d30df97158...`) + `fresh_calibration_v3_joint_coverage_verified.json` (`bbf02eca2db928aa...`).
- **Pre-Registered `C01`–`C12` Sweep & Frozen Winner (`research/results/tables/fresh_calibration_c01_c12_results.json`):**
  - Runner optimization: added `DeterministicPairCacheVerifier` in `run_v3_calibration_and_eval.py` (no frozen verifier edits) completing `C01`–`C12` in `1m17s` (`1,117` cache hits / `101` misses).
  - **`C12` won** via pre-registered objective & tie-breakers (`risk=1/11 = 0.0909 ≤ 0.10`, `CP95_ub=0.3644`, `useful_cov=0.45` [joint] / `0.40` [strict], `P=1.000, R=0.444, F1=0.615, balAcc=0.7222, microJC=0.4444, fb=12`, conservative `band=0.25, fb_soft=False, fb_unc=False`). Frozen at `research/results/tables/fresh_calibration_frozen_v3_policy.json` (`policy_sha256: c2ec2ca745ae4efb5e7b2ff6ce8ec92ddcbad3a1c3296460df0cd7a4bed1244b`).
- **Uncached M4 Baseline Comparison (`fresh_calibration_baseline_comparison.json` + traces `fresh_calibration_c12_vs_baselines_traces.json`):**
  - `E0`: `risk=5/20 (0.25)`, `useful_cov=0.75`, `0.29 ms` | `E1`: `4/19 (0.2105)`, `0.70`, `1.02 ms` | `E2`: `2/11 (0.1818)`, `0.25`, `2,479.06 ms` | `E5_v2`: `1/7 (0.1429)`, `0.30`, `1,449.65 ms` | `NLI_policy`: `0/3 (0.0)`, `0.15`, `960.06 ms` | `NLI_recheck`: `2/9 (0.2222)`, `0.25`, `3,764.61 ms` | `V3_base`: `0/10 (0.0)`, `0.45`, `1,103.48 ms` | `V3_full`: `1/11 (0.0909)`, `0.40`, `2,525.14 ms` | **`V3_cal_C12`: `1/11 (0.0909)`, `0.45`, `2,271.77 ms`**.
- **Documented Evaluator Findings (No Silent Methodology Edits):**
  - `V3_cal_C12`'s single risk query (`1/11`) is `FCAL-003` — an accurate textual insufficiency disclosure accepted via `T9_nli_verified_support` when `evaluate_v3_reports()` requires structural `ABSTAIN`. `FCAL-011` retained only `C2` (`SIB1`) under `answer` (`incorrect_full_answer`) because `C1` missed `R1` overlap. Only `3` non-entailed claims exist per extraction (`CP95_ub=0.3644`).

---

## 41. Calibration Approval, `V3_base` vs `C12` Trace Audit, Held-Out Pre-Execution Gate & 40-Question Blind Package (`[LOG-47]`)

- **Approved Calibration Selection:** `pragyan` approved **`C12`** (`policy_sha256: c2ec2ca745ae4efb5e7b2ff6ce8ec92ddcbad3a1c3296460df0cd7a4bed1244b`) as the frozen primary configuration and **`V3_base`** (`policy_sha256: 872e1cc767855ae4...`) as a separately reported ablation.
- **`V3_base` vs `C12` Identity (`19/20`):** Verified on `fresh_calibration_c12_vs_baselines_traces.json` (`Diff count: 1`): `V3_base` and `C12` emit identical `decision` and `retained_claim_ids` on `19/20` calibration questions (`FCAL-001`–`002`, `FCAL-004`–`020`), differing solely on **`FCAL-003`** (`V3_base: abstain / []`, `C12: answer / ['C1']`). Documented in `research/archives/review_reports/fresh_calibration_results_report.md`.
- **Fail-Closed Pre-Execution Integrity Gate (`verify_heldout_pre_execution_integrity` in `research/experiments/run_v3_calibration_and_eval.py`):**
  - Verifies exact SHA-256 hashes of frozen v2 (`8ab8267d4ef6550eac6f6e70a595c51d6e733dff20eb5c6d856a6da9bd594b14`), frozen v3 core 10 modules (`7798c279b1d40efbe3ee806d379d6f0f74bf7217649eb29ad1fdbf18c27b9208`), `evaluation.py` (`7f4799911976bacf5ef859fc89e390764ac5629bbd4daf3155809bb7ad1b82ad`), and frozen `C12` policy (`c2ec2ca7...`); split purity (`test`), verified status, and cross-split clause/group isolation; question/cache ID & text alignment; independent `legacy_v2` vs `v3.0` annotation hashes/spans; and verified joint-coverage question/gold-ID alignment.
  - Zero verifier behavior or scoring methodology modifications.
- **40-Question Blind Held-Out Review ZIP Exported (`/Users/pragyan2905/Downloads/fresh_test_40_blind_review.zip`):** Contains `fresh_test_40_draft.jsonl` (`40` items, unchanged, all `draft_unverified`), regenerated `research/archives/annotation_reviews/fresh_test_40_annotation_package.md` (displaying draft questions, expected answers, verbatim corpus evidence, gold claims, structured `ClaimAttributes`, and `verified_quote`), and `annotation_guidelines.md`. Zero held-out answers generated and zero held-out evaluations executed.

---

## 42. Held-Out 40-Question Reviewed Proposals Import & Independent Corpus Audit (`[LOG-48]`)

- **Strict Freeze & Status Maintained:** Frozen v2 (`8ab8267d...`), frozen v3 core (`7798c279...`), `evaluation.py` (`7f479991...`), frozen `C12` (`c2ec2ca7...`), `V3_base`, and all calibration results remain **untouched**. Zero held-out generations or evaluations executed; all `40` test items remain **`draft_unverified`** (`verified_by="pending_human_verification"`).
- **Archive & Validation:** Archived pre-review draft (`sha256: 10a1b492c354f316...`) to `research/results/raw/fresh_test_40_draft_pre_review_archive.jsonl`; verified proposal archive SHA-256 (`cf037307f3bdaede...`). Saved `research/data/questions/fresh_test_40_reviewed_draft.jsonl` (`sha256: ea3d5e276fa5b2756e426a5b1b3450a272aa185afd3870a5fd25e7d854b93118`, `67` draft gold claims). `validate_benchmark_dataset` on fresh `20 cal + 40 test`: `valid=True, errors=[], warnings=[]`.
- **Independent Rel-17 Audit & `FTST-001` Replacement:**
  - `FTST-001` (`38.321 cl.5.22.1.11`) failed Rel-17 absence check (`sl-defaultTxConfigIndex` found 5× in `ts_38_321_rel17.txt cl.5.22.1.1` + 1× ASN.1 in `38.331`). Replaced with verified unused Rel-18 clause **`TS 38.321 cl.5.33`** (`RACH-less handover`, `0` Rel-17 hits across all 8 files, `0` exclusion collisions).
  - `FTST-002`–`FTST-006` independently confirmed absent from indexed Rel-17 across all 8 specs (`TS 38.211 V17.10.0` .. `TS 38.331 V17.17.0`).
- **Overlaps & Child Headings Audited (`research/archives/review_reports/fresh_test_40_independent_audit_report.md`):**
  - `FTST-011 ↔ FCAL-009` (`11` RLC segmentation preamble shingles), `FTST-032 ↔ Q-048` (`4` QCL wording shingles), and `FTST-040 ↔ FCAL-002` (`16` MCG/SCG preamble shingles) confirmed as permitted standard 3GPP boilerplate across disjoint clauses querying disjoint technical rules; documented without relaxing the registered `(spec, clause_id)` & `source_group` protocol.
  - Verified `FTST-007` (`7.3.1.2.1\tFormat 1_0`) and `FTST-039` (`6.3.2.4.1.1\tHARQ-ACK`) directly in `TS 38.212 V17.13.0`.


---

## 43. Held-Out 40-Question Lock, Parent-Child Audit Fix, Frozen `constrained_v3` Generation & Blind Audit Export (`[LOG-49]`)

- **Strict Freeze & Isolation Maintained:** Verified unchanged SHA-256 hashes for frozen v2 (`8ab8267d4ef6550eac6f6e70a595c51d6e733dff20eb5c6d856a6da9bd594b14`), frozen v3 core 10 modules (`7798c279b1d40efbe3ee806d379d6f0f74bf7217649eb29ad1fdbf18c27b9208`), `evaluation.py` (`7f4799911976bacf5ef859fc89e390764ac5629bbd4daf3155809bb7ad1b82ad`), and frozen `C12` policy (`c2ec2ca745ae4efb5e7b2ff6ce8ec92ddcbad3a1c3296460df0cd7a4bed1244b`). Calibration results (`V3_base`, `C01`–`C12`) remain untouched. **Zero held-out verification or evaluation executed.**
- **Final Held-Out Benchmark Corrections & Lock (`research/data/questions/fresh_test_40_verified.jsonl`):**
  1. Aligned `FTST-001_C1` with the calibration insufficient-evidence convention (`release_version="Rel-17"`, `attributes.value=null`, `attributes.modality=null`), preserving the Rel-18 `TS 38.321 cl.5.33` evidence, question, `condition`, and `not_stated` / `insufficient` / `abstain` labels.
  2. Recomputed all parent-child clause links programmatically in `research/archives/review_reports/fresh_test_40_independent_audit_report.md` (`sha256: 2b0aecb673fd3a66edf26833e6a964846962866f7ac506b475228391c6d69d5a`): **`9` cross-split ancestor links across `6` test items** (`FTST-007` [`38.212:7.3.1.2`, `7.3.1.2.1` ← `FCAL-013` `7.3.1`], `FTST-009` [`38.214:5.1.2.2.2` ← `Q-020` `5.1`, `FCAL-007` `5.1.2.2`], `FTST-017` [`38.214:5.1.2.2.3` ← `Q-020` `5.1`, `FCAL-007` `5.1.2.2`, fixing prior `FTST-018` mislabel], `FTST-023` [`38.212:6.3.1.2.1` ← `Q-006` `6.3.1`], `FTST-025` [`38.214:5.1.2.3` ← `Q-020` `5.1`], `FTST-033` [`38.214:5.1.3.1` ← `Q-020` `5.1`]), **`0` child-in-prior links**, and **`2` within-item links** (`FTST-007`, `FTST-039` clarifying `6.3.2.4.1.1` sits under `6.3.2.4.1`, not `6.3.1`).
  3. Revalidated combined `20 cal + 40 test` (`valid=True, errors=[], warnings=[]`) and locked `research/data/questions/fresh_test_40_verified.jsonl` (`40` items, `67` gold claims, `annotation_status="verified"`, `verified_by="pragyan"`, **`sha256: 47c4854edaa01f3d1c1ac4311e8bc5ef50eabcc06de2f343ebe5caec4b0bdf72`**).
- **Frozen Retrieval & `constrained_v3` Generation (`research/experiments/generate_fresh_test_v3.py`):**
  - Retrieval cache (`research/results/raw/fresh_test_40_retrieval_only.jsonl`, `sha256: 92b6c4fb084c7bb34a7649e7e9b263e26f48c423dc0c8b69a499db4209d923da`): frozen Steps 02–07 (`strict_local=True`, `top_k=5`, `max_context_tokens=4000`, `enable_hyde=False`), retrieval latency `mean=8,440.8 ms` (`median=8,509.0 ms`, `min=7,027.5 ms`, `max=14,277.3 ms`).
  - Cached generations (`research/results/raw/fresh_test_40_generations.jsonl`, `sha256: c0775f70eb5ff9e072f2e5d32ab73e55fc712e67210ef19dcf9494ead39edb9c`): `40/40` `gemini-3.5-flash-lite` answers under `constrained_v3` (`answered_from_general_knowledge=0`, `is_abstained_in_e0=0`, `zero_citations=1` on `FTST-003`), generation latency `mean=4,873.5 ms` (`median=3,229.7 ms`, `min=1,044.4 ms`, `max=23,561.6 ms` including transient 503/connection retries).
- **Separate Blind Claim-Audit Exports (ZERO Verifier Predictions, ALL `draft_unverified`, `annotated_by="pending_human_verification"`):**
  - **`legacy_v2` (`70` claims):** `research/data/gold_labels/fresh_test_40_legacy_claim_audit_draft.jsonl` (`sha256: 6655863bb7aeb63c6cc153e40479431b584bbf843457c22e4b2cb932ee202e68`), `research/archives/annotation_reviews/fresh_test_40_legacy_claim_audit_package.md` (`sha256: c6139e405485f6c2fc676e74991f74d06cf408cea3bca95f4e01daf17078e6ca`), `research/data/gold_labels/fresh_test_40_legacy_joint_coverage_template.json` (`sha256: ec74798e17d6aa269c14d8601c3e0dca2755b3dc5f12dc73bddfcfe3dede6e1d`).
  - **`v3.0` (`62` claims):** `research/data/gold_labels/fresh_test_40_v3_claim_audit_draft.jsonl` (`sha256: e3f53f421611252d3caa35ddc6c485a6c1bed3b2ec81328fb062885ec92aa700`), `research/archives/annotation_reviews/fresh_test_40_v3_claim_audit_package.md` (`sha256: 60be27dd683bac4c07d3152bd080e4a33b5e7d4e7049f971ade7cb67bc6f0abb`), `research/data/gold_labels/fresh_test_40_v3_joint_coverage_template.json` (`sha256: 33ce27b00a8fa9562553d7fb210ec110290db4b7a9c8127a73ed45afee3c743c`).
- **Downloads Bundle & Verification:** Exported `/Users/pragyan2905/Downloads/fresh_test_40_generation_and_audit.zip`; `pytest tests/ -q` (`128 passed`, `existing_application/tests/run_pipeline_test.py` excluded due to optional `ddgs` dep).


---

## 44. Held-Out Claim-Audit Proposals Import & Cross-Check (`[LOG-50]`)

- **Strict Freeze Maintained:** Frozen v2 (`8ab8267d4ef6550eac6f6e70a595c51d6e733dff20eb5c6d856a6da9bd594b14`), frozen v3 core 10 modules (`7798c279b1d40efbe3ee806d379d6f0f74bf7217649eb29ad1fdbf18c27b9208`), `evaluation.py` (`7f4799911976bacf5ef859fc89e390764ac5629bbd4daf3155809bb7ad1b82ad`), frozen `C12` policy (`c2ec2ca745ae4efb5e7b2ff6ce8ec92ddcbad3a1c3296460df0cd7a4bed1244b`), `constrained_v3` prompt (`ac1aada8d2d15f386ae45188eae9e5dce4d8d76757607fa2943bda3e46708639`), calibration assets, locked `fresh_test_40_verified.jsonl` (`47c4854e...`), and cached test generations (`c0775f70...`) all verified unchanged. **Zero held-out verification or evaluation executed.**
- **Validation, Archives & Reviewed Draft Import (`fresh_test_40_claim_audit_reviewed_proposals.zip`, `sha256: ed56f81253d9a93f7200c7de8c7742523883b045a0d26aa79e4bc17cfb99af87`):**
  - Matched `10/10` source hashes from `validation_summary.json`. Archived original blank drafts/templates in `research/results/raw/fresh_test_40_*_pre_review_archive.*`.
  - Imported all `70` `legacy_v2` and `62` `v3.0` claim proposals + `67` + `67` joint-coverage entries by `(question_id, claim_id, extraction_version, claim_hash)` into `research/data/gold_labels/fresh_test_40_*_reviewed_draft.*` (`ALL draft_unverified`, `annotated_by="pending_human_verification"`).
- **Independent Cross-Check & Pre-Execution Readiness (`research/archives/review_reports/fresh_test_40_claim_audit_validation_report.md`):**
  - Audited `FTST-001`, `005`, `012`, `015 C3`, `023 C2`, `031`, and all joint/header dependency sets (`FTST-010`, `018`, `021`, `026`, `027`, `034`, `036`, `037`), confirming `evaluation.py` handles `header` sets identically to `FCAL-019` and flagging `FTST-015 C3` (`if A > 382` under stripped equation in indexed `ts_38_212_rel17.txt`) for Pragyan's final factual sign-off (`unknown` vs `false`).
  - In-memory dry-run of `verify_heldout_pre_execution_integrity(...)` passed (`gate_passed=True`); awaits Pragyan's final sign-off before locking `_verified` files and executing the single held-out evaluation.


---

## 45. Final Verification Lock & Single Held-Out Evaluation (`[LOG-51]`)

- **Final Human Approval & Verified Lock (`annotation_status="verified"`, `annotated_by="pragyan"`, single-human-reviewer + AI-assisted provenance):**
  - Retained `FTST-015 C3` as `factually_correct="unknown"` (indexed corpus `.txt` math stripped), documenting the suspected numerical error (`if A > 382` vs official `3824`). Corrected `FTST-029` wording from `"32-bit"` to `"32 frequencies"`.
  - Locked `legacy_v2`: `fresh_test_40_legacy_claim_audit_verified.jsonl` (`e7630b94...`, `70` claims) + `fresh_test_40_legacy_joint_coverage_verified.json` (`439c330e...`, `67` entries).
  - Locked `v3.0`: `fresh_test_40_v3_claim_audit_verified.jsonl` (`f7cd3f25...`, `62` claims) + `fresh_test_40_v3_joint_coverage_verified.json` (`e47f2798...`, `67` entries).
- **Pre-Execution Integrity Gate & Single Frozen Execution (`research/experiments/run_fresh_test_40_eval.py`):**
  - Passed fail-closed gate both pre-run and post-run (`FROZEN_V2_SHA256: 8ab8267d...`, `FROZEN_V3_CORE_10_SHA256: 7798c279...`, `FROZEN_V3_EVAL_SHA256: 7f479991...`, `FROZEN_C12_POLICY_SHA256: c2ec2ca7...`). Zero modifications to verifier, thresholds, benchmark, cached generations, or evaluation code.
  - Local NLI: `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli` (`rev=6f5cf0a2b59cabb106aca4c287eed12e357e90eb`, CPU, uncached, `load=1,997.68 ms`).
- **Held-Out Results (`n=40`, `34` answerable / `6` unanswerable):**
  - `E0` (`always_answer`): `risk=9/40 (0.2250, CP95_ub=0.3598)`, `useful=0.750`, `strict=0.500`, `rej=0.000`, `balAcc=0.500`.
  - `E1` (`legacy` det. only): `risk=2/34 (0.0588, CP95_ub=0.1738)`, `useful=0.725`, `strict=0.475`, `rej=0.667`, `balAcc=0.9545`, `mean=0.80 ms`.
  - `E2` (`legacy` NLI only): `risk=2/16 (0.1250, CP95_ub=0.3438)`, `useful=0.175`, `strict=0.150`, `rej=0.833`, `balAcc=0.5492`, `mean=1,605.65 ms`.
  - `E5_v2`: `risk=2/8 (0.2500, CP95_ub=0.5997)`, `useful=0.150`, `strict=0.100`, `rej=0.667`, `balAcc=0.6439`, `mean=1,377.43 ms`.
  - `NLI_policy`: `risk=0/6 (0.0000, CP95_ub=0.3930)`, `useful=0.100`, `strict=0.075`, `rej=1.000`, `balAcc=0.5517`, `mean=688.26 ms`.
  - `NLI_recheck`: `risk=0/11 (0.0000, CP95_ub=0.2384)`, `useful=0.175`, `strict=0.150`, `rej=1.000`, `balAcc=0.5948`, `fb=55`, `mean=2,959.33 ms`.
  - `V3_base`: `risk=1/9 (0.1111, CP95_ub=0.4291)`, `useful=0.125`, `strict=0.100`, `rej=0.833`, `balAcc=0.6034`, `mean=732.73 ms`.
  - `V3_full`: `risk=0/9 (0.0000, CP95_ub=0.2831)`, `useful=0.150`, `strict=0.125`, `rej=1.000`, `balAcc=0.6034`, `fb=19`, `mean=1,638.50 ms`.
  - `V3_cal_C12`: `risk=0/9 (0.0000, CP95_ub=0.2831)`, `useful=0.150`, `strict=0.125`, `rej=1.000`, `balAcc=0.6034`, `fb=18`, `mean=1,660.57 ms` (`median=965.40 ms`, `p95=4,300.05 ms`).
- **Key Scientific Finding (Honest Disclosure):** `V3_cal_C12` eliminated all selective risk (`0/9`) and achieved `100%` unanswerable rejection (`6/6`), but suffered `25/34 (73.53%)` false abstentions on answerable queries — trailing `E1` (`72.5%` useful coverage at `5.88%` risk, `p < 1e-6`) primarily due to zero-shot DeBERTa neutral collapse (`28/46` FNs in `T11_insufficient_evidence`), false NLI contradictions (`8/46`), and strict `T3/T4/T5` vetoes (`5/46`, e.g. `-r16` false release mismatch on `FTST-040 C2`).
- **Artifacts & Export:** Saved `fresh_test_40_heldout_results.json`, `fresh_test_40_heldout_raw_traces.json`, `research/archives/review_reports/fresh_test_40_heldout_report.md`, `4` PNG figures (`300` DPI), and `/Users/pragyan2905/Downloads/fresh_test_40_heldout_evaluation_bundle.zip`.


---

## 46. Revised Research Direction — Verification Reliability & Utility Study (`[LOG-52]`)

- **New Branch:** `research-verification-utility` (branched from frozen `v3-architecture` commit `a9ef957`; zero modifications to frozen V2, V3, historical annotations, cached generations, or historical results).
- **Freeze Manifest:** Verified `4/4` locked SHA-256 hashes (`V2: 8ab8267d...`, `V3 core: 7798c279...`, `V3 eval: 7f479991...`, `C12: c2ec2ca7...`) in `research/utility_study/manifests/historical_freeze_manifest.json`.
- **Historical Audit Reconciled (`9/9` exact match to saved results):**
  - Confirmed `E0 → V3_cal_C12` lost `24/30` originally useful answers (`L(E0, V3_cal_C12) = 0.8000`); `E0 → E1` preserved `29/30` (`L(E0, E1) = 0.0333`) while reducing risk from `9/40` to `2/34`.
  - Reconstructed `V3_cal_C12` false-rejection taxonomy (`46` FNs: `28` `T11_insufficient_evidence`, `8` `T7_nli_contradiction`, `5` `T3/T4/T5` vetoes, `4` `T11_extraction_uncertainty`, `1` `T8`).
  - `V3_base` vs `V3_cal_C12` recheck analysis documented (`2` query-level changes, `2` claim-level flips hidden by identical aggregate confusion matrix `12/0/46/4`).
- **NLI Token/Truncation Audit (`audit_nli_inputs.py`):** `0/70` `legacy_v2` and `0/62` `v3.0` claims truncated at the 8-window cap; `7/70` legacy and `11/62` v3 exceeded 512 tokens (neutral collapse driven by dense procedural premises, not cap truncation).
- **Controlled Benchmark (`draft_unverified`, zero verifier predictions):** Reconciled `187` canonical items across `22` parent questions / `21` source-clause clusters with `89` contrastive pairs (`0` automated quality flags); exported blind review package & CSV.
- **Selective Technical Verification (`STV`), MiniCheck Adapter & Cost Analysis:**
  - Implemented `STV_WARNING_ONLY` (45/45 E1-preservation invariance on dev split) + `STV_CONFIRMED_CONFLICT_FILTER`.
  - Implemented `MiniCheckVerifierAdapter` (`lytang/MiniCheck-Flan-T5-Large`, not cached locally in offline sandbox; smoke test & blocker documented) and verified cached `DeBERTa-MNLI` (`8` fixtures).
  - Equal-cost (`C_e/C_r=1`) break-even prevalence verified: **`E1 p*=8.33%`** vs **`V3_cal_C12 p*=44.23%`**.
- **Document Extraction Audit, Literature, Protocol & Figures:** Audited `16` `.txt` corpus files (`0` local `.docx`/`.pdf`, `1,326` stripped-math hints), authored related work, BibTeX, gap matrix, post-hoc protocol, paper outline, and `7` publication figures (`PNG` + `PDF` + `SVG`).


---

## 47. Controlled Benchmark Audit Proposals Import & MiniCheck Caching (`[LOG-53]`)

- **Archive & Integrity:** Archived pre-audit canonical benchmark (`b0f58089e407ac7d778e6e3b42fcac0df9306ce5e5bc41a1b592bd79d50fa029`, matching `validation_summary.json`) and pair map (`2b1ec725...`) under `research/utility_study/data/archives/`.
- **Applied Corrections (`16/16`, `draft_unverified`, `0` hard rejections, `2` nuance flags):** See `research/utility_study/reports/stress_audit_disagreement_report.md`. Updated `89` contrastive pairs; strict fidelity distribution is now `{'entailed': 98, 'partially_supported': 39, 'contradicted': 25, 'not_stated': 25}`.
- **Metadata Split, Dual Labels, Paraphrases, Clusters & `Q-055`:** Resolved `31` single-release metadata discrepancies (`requested_release`, `claim_release`, `evidence_release`), added `build_leak_free_verifier_input()`, added `strict_technical_fidelity_label` vs `ordinary_logical_entailment_label` (`16` `entailed_normative_weakening` + `4` `entailed_narrower_case`), flagged `19` superficial paraphrases (`168` meaningful subset), merged `Q-001`+`Q-008` into `21` independent clusters, and verified `Q-055` against prior human verification (`TS 38.323 V18.5.0 cl.5.16.2 p.36`).
- **MiniCheck-Flan-T5-Large Cached & Smoke-Tested (`lytang/MiniCheck-Flan-T5-Large`, `3.13 GB`, offline load `274.92 ms`, CPU warm `117–295 ms`):** Early `8`-fixture smoke test (`minicheck_smoke_test.json`) showed MiniCheck catches direct numeric (`0.0455`) & release (`0.0551`) conflicts, but misclassifies equivalent unit conversion (`72000 bits = 9000 bytes`, `0.0967`), modality strengthening (`shall` vs `may`, `0.7547`), and `-r16` ASN.1 identifier (`0.3366`), while `STV` flagged all `8/8` accurately.


---

## 48. Audited Package Integration, Official MiniCheck Validation & Full Dev Diagnostics (`[LOG-54]`)

- **Audited Patch Integrated:** Applied `09_IMPLEMENTATION/utility_changes.patch` cleanly with zero conflicts (`git apply --check`), adding `tests/test_utility_export_regressions.py` (`6` regression tests), separate contrastive pair sign-off gates, explicit per-chunk `evidence_chunks` tracking in `G0`–`G3` variants, `binary_auprc` tie fix, strict `>` threshold matching official MiniCheck, `STV_WARNING_ONLY` evaluation on E1-retained claims, and `verifier.verify("claim", ...)` ID leak prevention.
- **Official MiniCheck Validation (Pinned Rev `96eafd01cee2d16cf81aaa2fb226b14f422a37b3`, `nltk_sent_tokenize`):**
  - Installed `nltk 3.10.4` with `punkt` and `punkt_tab`; archived prior regex-fallback run at `results/archives/minicheck_smoke_test_regex_fallback_archive.json` (and pre-official prompt run at `results/archives/minicheck_smoke_test_pre_official_fix_archive.json`).
  - Verified both published model-card examples within tolerance `0.001` using `nltk_sent_tokenize` offline:
    - `MC_OFFICIAL_1` (`True`): **`0.980592`** (PASS)
    - `MC_OFFICIAL_2` (`False`): **`0.007121`** (PASS)
- **Full Development Controlled Evaluation (`split=dev`, `n=45` cases, `27` pairs, `4` dependency clusters, `draft_unverified`, `0` load/inference errors, `0` truncations):**
  - `E1`: `TP=7 FP=0 FN=20 TN=18`, `bal_acc=0.6296` (95% CI `[0.5938, 0.7000]`), `rec=0.2593`, `supp_acc=1.0000`, `pairs=7/27 (0.2593)`, `mean_lat=1.28 ms`.
  - `STV_WARNING_ONLY` on `38` E1-retained claims: catches `11/20` (`55.0%`) missed errors with `4/18` false warnings (`supp_acc=0.7778`), total overhead `4.54 ms`.
  - `DeBERTa-MNLI`: `TP=25 FP=12 FN=2 TN=6`, `bal_acc=0.6296` (`[0.4773, 0.7846]`), `rec=0.9259`, `supp_acc=0.3333`, `AUROC=0.6831`, `AUPRC=0.7700`, `pairs=3/27 (0.1111)`, `rank=0.5185`, `mean_lat=1455.33 ms`.
  - `MiniCheck-Flan-T5-Large`: `TP=27 FP=14 FN=0 TN=4`, `bal_acc=0.6111` (`[0.5000, 0.7222]`), `rec=1.0000`, `supp_acc=0.2222`, `AUROC=0.6996`, `AUPRC=0.7421`, `pairs=3/27 (0.1111)`, `rank=0.6667`, `mean_lat=1032.73 ms`.
  - `E5_v2`: `TP=27 FP=12 FN=0 TN=6`, `bal_acc=0.6667` (`[0.5476, 0.9000]`), `rec=1.0000`, `supp_acc=0.3333`, `pairs=9/27 (0.3333)`, `mean_lat=370.36 ms`.
  - `V3_cal_C12`: `TP=27 FP=13 FN=0 TN=5`, `bal_acc=0.6389` (`[0.5000, 0.8333]`), `rec=1.0000`, `supp_acc=0.2778`, `pairs=3/27 (0.1111)`, `mean_lat=730.74 ms`.
- **Full Development `G0`–`G3` Evidence Ablation (`60` variants, `0` gold-scored pending human review):**
  - `DeBERTa-MNLI`: `G1`–`G3` cut tokens `463.7 → 69.6–87.1` and latency `3111.6 → 255.0–294.6 ms` with `0` verdict flips (`3/15` supported across all 4 variants).
  - `MiniCheck-Flan-T5-Large`: `G1`/`G2` drop support `3/15 → 1/15` (`2` flips each); `G3` (parent lines) recovers `2/15` (`1` flip) at `461.1 ms` vs `1749.9 ms`.
- **Test Count Reconciliation (`127` vs `139`):**
  - Legacy `existing_application` tests (`5` files): **`16`** (`test_chunking.py`, `test_fetch_3gpp_xml.py`, `test_step05_filtering.py`, `test_step12_guardrails.py`, `test_strict_local.py`).
  - Research suite before this patch: **`127`** (`123` earlier + `4` added in previous turn; `123 + 16 = 139` explained the prior `139` figure).
  - Added regression tests (`tests/test_utility_export_regressions.py`): **`6`**.
  - Current counts: **`133` research tests collected and passing (`133 passed in 13.22s`)**, **`149` total tests in `tests/` (`133 + 16`)**.
- **Annotation Integrity & Freeze:** `187` cases (`draft_unverified`), `89` pairs (`draft_unverified`), `0` export discrepancies, `60` unique dev variants (`draft_unverified_needs_check`, `0` pre-filled `variant_support_label`). All frozen V2/V3/C12 hashes match (`all_frozen_checks_match=True`). Final `test`-split evaluation remains blocked pending human annotation approval.


---

## 49. Final Benchmark Locking & Controlled Test-Split Evaluation (`[LOG-55]`)

- **Approved Review Package Imported (`utility_final_annotation_review.zip`):**
  - Pre-lock drafts archived under `research/utility_study/data/archives/` (`cases`: `2f45669f90032fa206a2bdbfc6b9abaddfbb7ecd138de8602c8cd62465baa8db`, `pairs`: `0a7c79fc647ea5a42eb4cc2dff34bd1f0e2e6287c75ad331109783ed921474db`).
  - Applied **49 case** and **29 pair** `requested_release=null` metadata corrections (`Q-010/019/029/049`); zero drift in claim text, evidence, actual claim/evidence release, strict/ordinary labels (including `Q-055` and `Q-010` adjudications), or splits.
  - Locked with truthful provenance (`verified_by="pragyan"`, `annotation_provenance="single_human_reviewer_approval_with_ai_assisted_evidence_audit"`):
    - `controlled_stress_canonical_verified.jsonl`: `187` cases (`sha256=3480bd506be2e983036a0ce38ea3609dcdb97fbaf4d4d8a95d7648e04501be60`)
    - `contrastive_pair_mapping_verified.json`: `89` pairs (`sha256=bb1e44d6f7fdc3470950b6581c17de01392c0df74eddf10f721e8b971da43140`)
    - `semantic_abstention_verified.json`: `6` supplementary classifications (`FTST-001`–`FTST-006`)
- **Q-010 & Test-Split Heading Provenance:** Verified verbatim in `existing_application/data/ts_38_331_rel17.txt` (L5286) and `ts_38_331_rel18.txt` (L6772): `5.4.3.3 Reception of the MobilityFromNRCommand by the UE`. All `14` unique test-split `(TS, release, clause)` headings resolved (`0` missing). Froze `metadata_aware_v1_frozen` before test inference; original raw-evidence comparison kept intact.
- **Final Controlled Test Evaluation (`split=test`, `n=92` cases, `80` meaningful, `44` pairs, `11` clusters, `644` traces, `5000` bootstrap reps, offline, `nltk_sent_tokenize`, `0` errors):**
  - `MiniCheck-Flan-T5-Large+meta` achieved the highest strict `Bal Acc=0.6941` (`[0.6218, 0.7415]`), `Macro-F1=0.6944`, `AUROC=0.7022`, `AUPRC=0.7305`, `Supp Acc=0.7292`, and ordinary `Bal Acc=0.6771`.
  - `MiniCheck-Flan-T5-Large` (raw): strict `Bal Acc=0.6430`, `Macro-F1=0.6413`, `AUROC=0.6728`, `AUPRC=0.6689`.
  - `V3_cal_C12` (frozen): strict `Bal Acc=0.6231`, highest strict pair accuracy `15/44 (0.3409, macro=0.4252, 0 reversed)`, `Supp Acc=0.5417`.
  - `E5_v2` (frozen): strict `Bal Acc=0.6108`, `Unsupp Rec=0.9091`, `Supp Acc=0.3125`, `1` reversed pair.
  - `DeBERTa-MNLI` (raw / `+meta`): strict `Bal Acc=0.5256 / 0.5360`, `AUROC=0.6046 / 0.6515`, `pairs=12/44 (0.2727)`, `rank=0.7500 / 0.7955`.
  - `E1` (det.): strict `Bal Acc=0.4602`, `Supp Acc=0.8750`, `Unsupp Rec=0.0455`, `0.72 ms`. `E1 + STV_WARNING_ONLY` flags `5/42` (`11.9%`) missed errors with `0/42` false warnings (`11.66 ms` total; detection flags only, not claim rejection).
  - **Statistical significance:** No Holm-Bonferroni adjusted paired McNemar comparison reaches `p < 0.05` (closest: `E1` vs `MiniCheck` raw `p=0.040`, Holm `p=0.280`).
  - **Complementary failure modes:** `MiniCheck` catches `0/4` `modality_mismatch`, `0/4` `condition_omission`, `0/1` `unit_mismatch`, whereas `E5_v2`/`V3_cal_C12` catch `100%` of `modality_mismatch` and `unit_mismatch`. Conversely, `MiniCheck` catches `100%` of `inequality_direction_mismatch` (`3/3`) and `range_boundary_mismatch` (`3/3`) where `DeBERTa` catches `0%`.
- **Deferred Work:** Evidence-representation ablation (`G0`–`G3`, `60` dev variants) remains deferred pending human review.
- **No post-hoc tuning, relabeling, or architecture changes performed.** All frozen V2/V3/C12 hashes match (`all_frozen_checks_match=True`).


---

## 50. Supplementary Statistical Validation & Pooled Cluster-Swap Correction (`[LOG-56]`)

- **Estimand-to-Test Audit Fix:** Replaced the earlier unweighted per-cluster mean sign-flip test (which dropped `2` single-class/zero-pair clusters) as the primary permutation test with an **exact paired cluster-swap permutation test on the pooled metric across all `K=11` dependency clusters** ($2^{11}=2{,}048$ swaps). The unweighted per-cluster mean test and Wilcoxon test are retained separately as secondary sensitivity analyses.
- **Primary Pooled Cluster-Swap Results (`EXPLORATORY`, Holm-Bonferroni family = `4`):**
  - `MiniCheck+meta vs MiniCheck` (`strict_bal_acc`): `Δ=+0.0511`, `p=0.250000` (`512/2048`), `Holm p=0.7500`, `K_eff=3` (`pred_dis.=3`), `min_p_eff=0.2500`, supp. 10k-rep cluster boot CI `[+0.0000, +0.1171]`, LOCO 11/11 positive (`+0.0227` to `+0.0596`).
  - `DeBERTa+meta vs DeBERTa` (`strict_bal_acc`): `Δ=+0.0104`, `p=1.000000` (`2048/2048`), `Holm p=1.0000`, `K_eff=1` (`pred_dis.=1`), `min_p_eff=1.0000`, boot CI `[+0.0000, +0.0349]`.
  - `V3_cal_C12 vs E1` (`pair_acc_micro`): `Δ=+0.2955`, `p=0.109375` (`224/2048`), `Holm p=0.4375`, `K_eff=7` (`pred_dis.=10`), `min_p_eff=0.0156`, boot CI `[+0.0278, +0.5893]`, LOCO 11/11 positive (`+0.2000` to `+0.3871`).
  - `V3_cal_C12 vs MiniCheck+meta` (`pair_acc_micro`): `Δ=+0.0682`, `p=0.695312` (`1424/2048`), `Holm p=1.0000`, `K_eff=9` (`pred_dis.=11`), `min_p_eff=0.0039`, boot CI `[-0.1842, +0.2703]`.
- **`K_eff` Definition & CI/Permutation Disagreement:** `K_eff` (`k_eff_metric_nonzero`) counts only clusters whose individual swap produces a non-zero change in the pooled metric difference, distinguished from `k_pred_disagreement`. Noted objectively that for `V3_cal_C12 vs E1` (pairs), the percentile cluster-bootstrap CI excludes zero while the exact pooled swap test yields `p=0.109375` (`Holm p=0.4375`), without asserting that bootstrap undercoverage has been established.
- **Trivial Baselines & Blind Second-Annotator Sheet:** Recorded `always_accept` / `always_reject` (`0.5000` Bal Acc, `0.0000` pair acc) alongside all 7 systems across strict, ordinary, and meaningful (`n=80`) subsets, and exported a blind `92`-row review sheet (`BLIND-001`–`BLIND-092`, zero leaked columns, separate mapping key).
- **Regression Test Added:** `test_supplementary_exact_pooled_cluster_swap_pvalues` in `tests/test_utility_study.py` asserts exact verified values (`0.2500`, `1.0000`, `0.109375`, `0.6953125`) and Holm-adjusted values.
- **Artifacts:** `supplementary_statistical_validation_report.md`, `supplementary_stat_validation.json`, `supplementary_paired_contrasts.csv`, `supplementary_loco_sensitivity.csv`, `supplementary_baselines_and_subsets.csv`, `fig11`–`fig12`. Zero frozen code, labels, thresholds, or predictions altered.
