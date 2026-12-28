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

- **Zero clause overlap:** Exclude **every** `(ts_number, clause_id)` and `source_group` present in all `60` previous questions, the `12` legacy `dev_pilot` items, and all `188` controlled stress-test cases.
- **Recommended sizes (honest engineering trade-off):**
  - **Realistic minimum (conference workshop / short paper):** **`60` fresh questions** (`20` calibration + `40` held-out test; ~`10` unanswerable/release-sensitive, ~`50` answerable across all `8` 3GPP specs). Yields `±15%` CI width on answer-level rates.
  - **Preferred target (strong IEEE conference paper):** **`120` fresh questions** (`40` calibration + `80` held-out test; ~`20` unanswerable/release-sensitive, ~`100` answerable; **2 independent annotators** on at least a `30%` overlap subset to report **Cohen's κ**!). Yields `±10%` CI width and tighter Clopper–Pearson bounds.
- **Stratification:** Balanced across `direct_factual`, `numeric_parameter`, `entity_relationship`, `conditional_requirement`, `normative_modality`, `multi_clause_reasoning`, `insufficient_evidence` (incl. cross-release), and explicit `contradictory_evidence` where genuinely present in the corpus.
- **Controlled stress-test separation:** Report the verified `188`-case controlled stress benchmark **strictly separately** from natural RAG evaluation.
