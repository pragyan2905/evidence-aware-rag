# Verifier v3 Experimental Protocol & Fresh Benchmark Design (Design Only)

> **Contamination Rule:** The previous `60`-question benchmark (`10 dev` + `20 calibration` + `30 test`) has been **fully inspected/consumed** during v1–v2 development and v2 post-hoc failure analysis. **None of those `60` questions or their source clauses may be presented as independent v3 evaluation results.** All v3 comparisons on the old `30` questions are strictly **diagnostic**.

---

## 1. Minimal, Computationally Feasible Ablation Plan (`8` Configurations)

All configurations run **locally on M4 16 GB** over **identical cached generations and evidence** (`0` additional Gemini calls for verification ablations):

| ID | Configuration | Purpose |
|---|---|---|
| `B0` | Existing `E2_nli_only` baseline | Strongest single-component baseline from v2 cal & test |
| `B1` | Frozen `v2` combined verifier (`8ab8267d...`) | Exact prior-version anchor |
| `V3_0` | NLI-first v3 fusion (no extra safeguards beyond B3 base) | Isolates effect of inverting fusion precedence |
| `V3_1` | `V3_0` + aligned high-precision technical safeguards | Isolates genuine veto value (e.g., release, exact-ID numeric) |
| `V3_2` | `V3_1` + bounded disagreement rechecking (B4) | Isolates second-pass fallback gain vs latency |
| `V3_3` | `V3_2` + requirement-aware selective answering (B1+B2+B5) | Isolates coverage gain from dropping unsupported `auxiliary` claims |
| `V3_full` | Complete v3 (`V3_3` + conservative citation recovery B6) | Full proposed method (fixed Qdrant index) |
| `V3_struct` *(optional)* | `V3_full` + verification-time DOCX/PDF structure recovery (B7) | **Separate intervention** isolating hierarchy/math recovery |

---

## 2. Mandatory Metrics Reported for Every Configuration

1. **Claim-level:** Precision, recall, F1, balanced accuracy, macro-F1, false acceptance rate (FAR), false rejection rate (FRR), `trivial_always_reject_accuracy`, `unknown` factual count.
2. **Answer-level:** `CA`, `IA` (`ans_err` + `unans_err`), `CAb`, `IAb`, false abstention rate (FAR on answerable), unanswerable rejection rate, coverage, selective risk, trivial always-answer / always-abstain baselines.
3. **Completeness & utility:** Strict `essential_gold_match`, supplementary joint gold-claim coverage, **required-information coverage** (from B1 requirement units), **partial-answer usefulness & fidelity** (human-rated on `partial_answer` outputs).
4. **Attribution:** Original `citation_support_rate` vs repaired `citation_support_rate` (reported **strictly separately**), accepted-claim citation support rate.
5. **Compute:** Per-stage latency (claim extraction, deterministic checks, first-pass NLI, B4 fallback, abstention) separately from end-to-end RAG latency (`Ret+Gen`), plus peak RSS (MB).
6. **Comparisons:** Matched-coverage risk comparisons **where coverage spans overlap** (never compare `AURC` across differing spans!), and **question/source-group clustered paired bootstrap `95%` CIs** (`10,000` resamples) alongside exploratory unadjusted McNemar p-values.

---

## 3. Fresh Independent Natural Benchmark Design

- **Zero clause overlap:** Exclude **every** `(ts_number, clause_id)` and `source_group` present in all `60` previous questions, the `12` legacy `dev_pilot` items, and all `187` controlled stress-test cases (`21` independent source-clause clusters). Exclusion manifest prepared at `research/data/questions/fresh_benchmark_exclusion_manifest.json` (`72` excluded question IDs, `60` excluded source groups, `84` excluded clause pairs, **`103` unused candidate clauses** across all `8` specs: `38.211:14, 38.212:13, 38.213:9, 38.214:14, 38.321:11, 38.322:11, 38.323:18, 38.331:13`).
- **Curation timing (strict isolation):** Fresh `20` calibration + `40` held-out test questions are **not curated during v3 development**; curation begins only after architecture, generation prompt, and protocol freeze.
- **Recommended sizes (honest engineering trade-off):**
  - **Realistic minimum (conference workshop / short paper):** **`60` fresh questions** (`20` calibration + `40` held-out test; ~`10` unanswerable/release-sensitive, ~`50` answerable across all `8` 3GPP specs). Yields `±15%` CI width on answer-level rates.
  - **Preferred target (strong IEEE conference paper):** **`120` fresh questions** (`40` calibration + `80` held-out test; ~`20` unanswerable/release-sensitive, ~`100` answerable; **2 independent annotators** on at least a `30%` overlap subset to report **Cohen's κ**!). Yields `±10%` CI width and tighter Clopper–Pearson bounds.
- **Stratification:** Balanced across `direct_factual`, `numeric_parameter`, `entity_relationship`, `conditional_requirement`, `normative_modality`, `multi_clause_reasoning`, `insufficient_evidence` (incl. cross-release), and explicit `contradictory_evidence` where genuinely present in the corpus.
- **Controlled stress-test separation:** Report the verified `187`-case controlled stress benchmark (`research/data/questions/controlled_stress_tests_draft.jsonl` + multi-dimensional sidecar `controlled_stress_tests_dimensions_draft.jsonl`) **strictly separately** from natural RAG evaluation.

---

## 4. Observed M4 Dev Compute Profile & Reproduction Commands

- **Environment:** `macOS-15.5-arm64` (M4 16 GB), Python `3.13.5`, `torch 2.10.0`, `transformers 5.27.1`, `sentence_transformers 6.3.0`, `pydantic 2.13.4`, `pytest 8.3.4`.
- **Cached NLI model:** `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli` (`6f5cf0a2b59cabb106aca4c287eed12e357e90eb`). Load+warmup: `2,473.8 ms`. Peak RSS: **`813.44 MB`**.
- **Observed `DEV-10` latency & fallback rate:** `V3_base` (`fb=0.00`, `873.57 ms/q`) vs `V3_full` (`fb=0.76`, `4,615.40 ms/q` — ~2.5× higher fallback rate than initial `0.25–0.35` projection; still ~25% of `18.5 s` E2E RAG).
- **Known limitations kept visible:** `SYN_02_UNIT_CONV` (DeBERTa neural contradiction on `1 second` vs `1000 ms` despite matching deterministic `numeric`), `SYN_14_UNQUAL_REL` (frozen-v2 `release_verification.py` verb-level blind spot, tracked via `@pytest.mark.xfail(strict=True)`).
- **Reproduction commands (local, zero paid API calls):**
  ```bash
  # Research test suite (excludes existing_application/tests/run_pipeline_test.py optional ddgs dep)
  pytest tests/ -q

  # Cached DeBERTa dev diagnostics (dev split + synthetic DEV-16 only)
  python3 -m research.experiments.run_v3_dev_diagnostics

  # Dev prompt pilot (10 free-tier Gemini calls; outputs blind A/B comparison)
  python3 -m research.experiments.run_dev_prompt_pilot
  ```

