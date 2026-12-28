# Experimental Protocol: Evidence-Aware Claim Verification and Selective Abstention

## 1. Frozen System Version & Models
- **Frozen verification core commit:** `0a1b2e0` (Steps 1–7 deterministic attribute-aware verifiers, claim extraction fix, scope-aware NLI integration, explainable fusion, and selective answering policy).
- **Local NLI checkpoint:** `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli` (`184M` params, MIT license, snapshot revision `6f5cf0a2b59cabb106aca4c287eed12e357e90eb`), executed strictly locally (`local_files_only=True`, offline snapshot resolution, sliding-window premise chunking up to `max_length=768`, `max_windows_per_pair=8`).
- **Retrieval corpus:** 3GPP Releases `17` and `18` across `8` technical specifications (`TS 38.211`, `38.212`, `38.213`, `38.214`, `38.321`, `38.322`, `38.323`, `38.331`; `10,373` post-fix chunks in Qdrant).

---

## 2. Experimental Configurations (`E0`–`E5` + Scoping Ablation)
All configurations run on **identical cached RAG generations** (`e0_generations.jsonl`), identical evidence chunks, and identical deterministic `extract_claims()` decompositions:

| Config | Description | Selective Abstention | NLI Scoping | Purpose |
|---|---|---:|---:|---|
| **E0** | Unchanged RAG generation + `step12_guardrails` | Original E0 only | N/A | End-to-end unverified baseline (`final_answer` unmodified) |
| **E1** | Baseline deterministic guardrails (`deterministic_checks.py`) | Yes (baseline policy) | N/A | Historical rule-based guardrail baseline |
| **E2** | Standalone local DeBERTa NLI (`LocalNLIVerifier`) | Yes (baseline policy) | No | Independent NLI-only baseline |
| **E3** | Proposed Steps 1–5 structured attribute verifiers | No (raw claim verdicts) | N/A | Isolates structured verification accuracy without NLI |
| **E4_unscoped** | Proposed Steps 1–5 + unscoped DeBERTa fusion | No (raw claim verdicts) | No | Isolates value of scope-aware NLI filtering |
| **E4** | Proposed Steps 1–5 + scope-aware DeBERTa fusion | No (raw claim verdicts) | Yes | Full combined claim-verification accuracy |
| **E5** | E4 + evidence-aware selective answering (`answer`, `partial_answer`, `abstain`) | Yes | Yes | Full proposed risk-calibrated selective answering |

*Design safeguard:* Comparing `E3` vs `E4_unscoped` vs `E4` measures factual verification improvements without abstention confounding; comparing `E4` vs `E5` isolates the effect of selective answering and abstention.

---

## 3. Evaluation Modes & Anti-Leakage Controls
1. **Verified-only gate (`require_verified=True`):** All items with `annotation_status == "draft_unverified"` are excluded by default. Legacy `dev_pilot.jsonl` (`12` placeholders) stays outside the benchmark.
2. **Non-positional independent generated-claim annotation:** Generated claims from `e0_generations.jsonl` are exported via `export_generated_claims_for_audit()` and annotated per `(question_id, claim_id)` (`GeneratedClaimAnnotation`) for factual correctness, retrieved-evidence support, citation support, and essential gold-claim match — never paired positionally against `gold_claims[idx]`.
3. **Three strictly separated evaluation regimes:**
   - **Natural RAG benchmark (`--eval-mode natural --evidence-mode retrieved`):** Primary end-to-end experiment on real generated answers and retrieved passages.
   - **Oracle-evidence diagnostic (`--eval-mode natural --evidence-mode oracle`):** Feeds verified gold passages strictly to isolate verification limits from retrieval errors.
   - **Controlled stress tests (`--eval-mode stress_test`):** Evaluates near-miss mutations and paraphrases (`StressTestItem`) grouped strictly inside their parent `(split, source_group)`.
4. **Split isolation:** Target natural split is `dev` (`Q-001`–`Q-010`), `calibration` (`20`), and held-out `test` (`30` initially, expanding to `60`). Thresholds (`DEFAULT_NLI_ENTAILMENT_THRESHOLD`, `DEFAULT_MIN_SUPPORTED_RATIO`) and any logistic-regression calibrator are tuned **strictly on `calibration`** and frozen before touching `test`.

---

## 4. Metric Definitions & Formulas
- **Answer coverage & Selective risk:**
  $$\text{Coverage} = \frac{|\{q : d_q \neq \text{abstain}\}|}{N}, \qquad \text{SelectiveRisk} = \frac{|\{q : d_q \neq \text{abstain} \land \neg \text{correct}(q)\}|}{|\{q : d_q \neq \text{abstain}\}|}$$
  Undefined when coverage is `0` (`selective_risk_defined = false`).
- **False abstention rate:** $\frac{|\{q \in Q_{\text{ans}} : d_q = \text{abstain}\}|}{|Q_{\text{ans}}|}$.
- **Answer completeness recall:** Mean per-query fraction of entailed gold claims matched cleanly by accepted generated claims (`gold_claim_recall`), ensuring systems cannot inflate precision by answering with trivial fragments.
- **Claim verification precision, recall, F1, balanced metrics & class-balance controls:** Standard `TP/(TP+FP)`, `TP/(TP+FN)`, and `FP/(TP+FP)` over binary normalized labels (`entailed`/`supported` → `True`, `contradicted`/`not_stated`/`partially_supported`/`ambiguous` → `False`). Always report **`balanced_accuracy`** ($0.5(\text{TPR}+\text{TNR})$), **`macro_f1`**, **`supported_claim_acceptance_rate`** (`TPR`), **`unsupported_claim_rejection_rate`** (`TNR`), and **`trivial_always_reject_accuracy`** alongside raw accuracy so class imbalance cannot mask degenerate rejection behavior. Note: `0` coverage sets `selective_risk_defined = false`, and an all-reject configuration cannot be compared via `selective_risk` without reporting coverage, TPR, and `balAcc`.
- **Controlled stress tests vs. natural distribution:** Controlled stress tests target balanced polarity (~`40–55%` entailed positive vs. ~`45–60%` negative/weakened), whereas the natural benchmark reports its empirical class distribution un-rebalanced.
- **Latency accounting:** Report **cold-start load latency** (`nli.load()`), **warm per-query verification latency** (after warmup), and **E0 cached generation/guardrail latency** separately.
- **Risk-coverage AURC:** Trapezoidal integral of selective risk over coverage across `min_supported_ratio` $\in \{0.0, 0.25, 0.50, 0.75, 1.0\}$ using uncalibrated `heuristic_reliability_score` / `decide_combined_abstention`.
- **Statistical inference:** Cluster-grouped paired bootstrap `95%` confidence intervals (`n_boot = 2000`, `seed = 42`) resampled over whole `source_group` / `question_id` clusters to respect within-question and within-clause correlations, paired with exact two-sided McNemar tests on binary per-query (`E5` vs `E0`/`E1`/`E2`) and per-claim (`E4` vs `E2`/`E3`/`E4_unscoped`) outcomes.
- **Controlled stress-test separation:** Report strict support classification (`accuracy`, `balanced_accuracy`, `macro_f1`, `TPR`, `TNR`, `trivial_baselines.always_reject`, `trivial_baselines.always_accept`) separately from `contradiction_rejection_rate` and `weakening_fidelity_exact_rate`.

---

## 5. Frozen RAG Generation & Hardware Specifications
- **Generator:** `gemini-3.5-flash-lite` via `existing_application/services/llm_gemini.py` (`google-genai` SDK, `response_mime_type="application/json"`, `step11_generation.py` strict `[chunk_id]` UUID citation prompt). Zero paid/external APIs are called during verification — generation runs once into `CachedGenerationRecord` JSONL and is reused identically across `E0`–`E5` + `E4_unscoped`.
- **Note on local quantized LLM fallback:** No local quantized model (`ollama`, `llama-cli`, `mlx_lm`) is currently pre-installed on the `16 GB` M4 MacBook Air (`~1.04 GB` peak RSS used by DeBERTa + Python verification alone, leaving ~`15 GB` headroom if an external local `Qwen2.5-3B-Instruct` GGUF/MLX model is ever needed offline).
- **Dev Pilot Telemetry (`Q-001`–`Q-010`):** Retrieval mean ~`16.4s/query` (`22.7s` cold, `BAAI/bge-m3` + `BAAI/bge-reranker-v2-m3` + Qdrant `top_k=5`), `gemini-3.5-flash-lite` generation mean `1,403.9 ms/query` (`30` claims extracted).

---

## 6. Complete Pre-Execution Runbook (Calibration & Held-Out Stages)

| Stage | Exact Command | Required Inputs | Expected Output | Est. Time | Prerequisites |
|---|---|---|---|---|---|
| 1. Verify Natural Questions | `python3 -m research.data.annotation_cli interactive --split dev --reviewer pragyan` (then `calibration`, `test`) | `natural_questions_{pilot10,batch20,batch30}.jsonl` | Updated `verified` entries (`60/60`) | Manual (~1–2 hrs) | Human inspection vs 3GPP specs |
| 2. Cache Real RAG Answers | `HF_HUB_OFFLINE=1 python3 -m research.experiments.baseline_cache --questions <merged_verified.jsonl> --out research/results/raw/e0_generations.jsonl --qdrant-path ./qdrant_storage` | Verified questions JSONL + `./qdrant_storage` + `.env` | `e0_generations.jsonl` (`selected_evidence`, `generated_answer`) | ~18 min (`60` q × ~18s) | Stage 1 + valid `GEMINI_API_KEY` |
| 3. Export & Blind-Label RAG Claims | `python3 -m research.evaluation.claim_audit progress/show/verify --claims research/data/gold_labels/generated_claim_audit.jsonl --cache research/results/raw/e0_generations.jsonl` | `e0_generations.jsonl` (claims exported via `export_generated_claims_for_audit`) | Verified `generated_claim_audit.jsonl` (blind to verifier) | Manual (~1 hr) | Stage 2 complete |
| 4. Calibration & Sensitivity Sweep | *(Run strictly on `--split calibration` prior to Stage 5)* via `run_e0_to_e5(..., split_filter="calibration")` + `ClaimConfidenceCalibrator` | `e0_generations.jsonl`, `merged_verified.jsonl`, `generated_claim_audit.jsonl` | `calibration_results.json` & frozen thresholds | ~1.5 min | Stages 1–3 complete |
| 5. Main Natural Experiments (`E0`–`E5` + `E4_unscoped`) | `HF_HUB_OFFLINE=1 python3 -m research.evaluation.run_experiments --eval-mode natural --evidence-mode retrieved --cache research/results/raw/e0_generations.jsonl --gold <merged_verified.jsonl> --claim-annotations research/data/gold_labels/generated_claim_audit.jsonl --split test --out research/results/tables/natural_test_results.json` | Cached `e0_generations.jsonl`, verified gold + claim audit | `natural_test_results.json` (all 7 configs + raw traces + grouped CIs) | ~2–3 min (`30–60` q) | Stages 1–4 complete + user approval |
| 6. Controlled Stress-Test Eval | `HF_HUB_OFFLINE=1 python3 -m research.evaluation.run_experiments --eval-mode stress_test --stress research/data/questions/stress_tests.jsonl --split test --out research/results/tables/stress_test_results.json` | Human-verified balanced `stress_tests.jsonl` | `stress_test_results.json` (`E2`–`E4` + trivial baselines + per-mutation) | ~1.5 min | Human-verified `stress_tests.jsonl` |
| 7. Oracle-Evidence Diagnostic | Same as Stage 5 with `--evidence-mode oracle --out research/results/tables/oracle_test_results.json` | Same as Stage 5 | `oracle_test_results.json` | ~2 min | Stage 5 complete |
| 8. Plots & Tables Generation | `python3 -m research.evaluation.plots --input research/results/tables/natural_test_results.json --out-dir research/results/figures` | `natural_test_results.json` | Publication figures & summary tables | ~3 s | Stages 5–7 complete |

---

## 7. Annotation Provenance & Current Verification State (`[LOG-24]`)
- **Annotation protocol clarification:** `Q-001`–`Q-010` (`dev` split) were verified by a single human reviewer (`pragyan`) using verbatim corpus evidence with ChatGPT-assisted auditing, not independent multi-annotator validation.
- **Current verification counts:** `10 / 60` natural benchmark items `verified` (`dev`: `10/10`, `calibration`: `0/20`, `test`: `0/30`); `0 / 31` `dev` generated RAG claims verified in `research/data/gold_labels/dev_claim_audit_draft.jsonl` (updated from `30` to `31` after `Q-002` question-wording update and regeneration).

---

## 8. Claim Extraction Fixes & 3-Way Factual Correctness Protocol (`[LOG-25]`)
- **Factual correctness 3-way annotation (`FactualCorrectness`):** `true` | `false` | `unknown`. Claims whose factual truth cannot be independently verified from the indexed 16-file corpus or authoritative 3GPP source (e.g., unindexed `TS 38.133` default values in `Q-009`) must be labeled `"unknown"` rather than forced to `"false"`.
- **Metric handling:** `unknown` maps to `None` in `EvaluatedClaimRecord.gold_factually_correct`, so `claim_factual_agreement` is computed strictly over `{true, false}` claims while `factual_unknown_count` reports the number of excluded `unknown` claims.
- **Test scope:** Research test suite (`pytest tests/ -q`) reports passed, failed, and strict `xfail` counts separately (`100 passed, 0 failed, 1 xfailed`); `existing_application/tests/run_pipeline_test.py` is tracked separately due to optional `ddgs` dependency.

---

## 9. Verified `dev` Claim-Audit State & Completeness Schema Limitation (`[LOG-26]`)
- **Verified `dev` claim audit (`27 / 27` in `research/data/gold_labels/dev_claim_audit_draft.jsonl`):** Completed by single reviewer (`pragyan`) with AI-assisted evidence auditing (not independent multi-annotator validation): `factually_correct` (`true=24`, `unknown=3`), `retrieved_evidence_supported` (`entailed=22`, `partially_supported=2`, `not_stated=1`, `ambiguous=2`), `citation_supported` (`true=20`, `false=7`), `completeness_tag` (`essential_gold_match=16`, `auxiliary=8`, `unexpected_extra=3`).
- **Completeness schema limitation:** No `partial_gold_match` enum value exists yet in `GeneratedClaimAnnotation`; partially satisfied claims (omitting thresholds or fallback priorities in `Q-008`/`Q-010`) are conservatively assigned `auxiliary` without full `essential_gold_match` credit, and single-chunk citation gaps (`Q-002` `C1`, `Q-008` `C1`, `Q-009` `C1`, `Q-010` `C5`) are preserved via `citation_supported: false`.

---

## 10. Supplementary Joint Gold-Claim Coverage Metric (`[LOG-30]`)
- **Role:** Reported strictly **alongside** (never replacing) strict 1-to-1 `answer_completeness_recall` across all configurations (`E0`–`E5`, `E4_unscoped`) via `--joint-coverage`.
- **Rule:** Gold claim $g$ counts as covered iff `decision != abstain` and there exists a human-annotated sufficient constituent set $S \in \mathcal{S}_g$ where every unique $c \in S$ is present, survived verification (`predicted_supported=True`), and is evidentially/factually supported (`gold_supported=True` and `gold_factually_correct is not False`). Citation correctness (`gold_citation_supported`) is evaluated independently.
- **Isolation:** Human-annotated mappings (`calibration_joint_gold_coverage.json`) are strictly evaluation-only and never enter `research/verification/*`.
- **Current readiness:** `calibration` split fully verified (`20/20` questions, `79/79` claims, `43/43` joint-coverage mappings) and ready for threshold calibration; `test` split (`30/30`) remains `draft_unverified` and uninspected.

---

## 11. Pre-Registered Calibration Threshold Grid & Selection Rules (`[LOG-31]`)
*(Documented BEFORE executing the calibration sweep on `n=20` verified calibration questions / `79` verified claims.)*

- **Predefined candidate operating points (`10` total, frozen verifier `b013551`):**
  - `min_supported_ratio` $\in \{0.0, 0.25, 0.50, 0.75, 1.0\}$
  - `abstain_on_critical_failure` $\in \{\text{True}, \text{False}\}$
- **Empirical risk target:** Answer-level unsupported-claim selective risk $\le 0.10$ (`10%`) among answered calibration queries (`answered >= 1`). Explicitly an empirical experimental target on `n=20`, **not** a statistically guaranteed finite-sample risk bound.
- **Selection objective & strict tie-breaking order:**
  1. Filter to feasible points (`answered >= 1` and `selective_risk <= 0.10`).
  2. Maximize `answer_coverage`.
  3. Break ties by: (a) higher micro `joint_gold_claim_coverage`, (b) lower `selective_risk`, (c) higher strict `answer_completeness_recall`, (d) `abstain_on_critical_failure = True`, (e) higher `min_supported_ratio`.
  4. **If infeasible (no point $\le 0.10$):** Report honestly; identify lowest-risk point with `answered >= 1` (ties: highest coverage → highest micro joint coverage → `abstain_on_critical_failure = True`).
- **Retained-content completeness guarantee:** Both strict `answer_completeness_recall` and supplementary `joint_gold_claim_coverage` score `0.0` for any query where `decision == abstain` (`run_experiments.py` checks `dec.decision != DecisionType.ABSTAIN`). Claim-level verification classification metrics (`precision`, `recall`, `balanced_accuracy`, `macro_f1`) remain strictly separate from answer-quality metrics.

---

## 12. v2 Evaluation Correctness Fixes & Freeze Status (`[LOG-32]`)
- **Retained-content vs verifier classification separation:** Non-abstaining configurations (`E0`, `E3`, `E4`, `E4_unscoped`) return the full unfiltered answer verbatim; `answer_is_correct`, strict `answer_completeness_recall`, and `joint_gold_claim_coverage` evaluate `retained_claim_ids` (matching `E0`), while claim classification metrics evaluate verifier predictions (`predicted_supported`).
- **Citation support reporting:** Input-level `input_claim_citation_support_rate` (`gold_citation_support_rate`, constant across `E0`–`E5`) is reported separately from `accepted_claim_citation_support_rate` (accepted claims only).
- **`AURC` definition:** Integrated strictly over `selective_risk_defined == True` points; returns `None` when `<2` defined points exist, accompanied by `aurc_coverage_span`. **`AURC` values integrated over different coverage intervals are not directly comparable** (e.g., `E3` `[0.05, 0.10]` vs `E4/E5` `[0.20, 0.35]` vs `E2` `[0.40, 0.55]` vs `E1` `[0.70, 0.95]`); report the coverage span alongside every `AURC` figure.
- **Statistical test reporting:** Grouped paired bootstrap CIs (`source_group`-clustered) are primary for claim-level comparisons; claim-level McNemar p-values are explicitly tagged as exploratory/unadjusted for clustering.
- **v2 verifier revision (`verifier_code_sha256: 8ab8267d4ef6550eac6f6e70a595c51d6e733dff20eb5c6d856a6da9bd594b14`):** Archived v1 under `research/results/archive_v1/`; fixed local clause-fragment verb-to-identifier binding in `release_verification.py` (fixing `Q-010_C3` without hardcoding IDs) and separated `subverifier_mismatch_echo` from `action_verb_antonym_conflict` in `combined_verifier.py` (eliminating `17` echoed `release:same_release_conflict` direct-contradiction escalations).
- **Calibration independence warning:** Because `calibration` (`n=20`, `79` claims) informed v2 diagnostics and verification of the polarity/echo fixes, **`calibration` is no longer an independent assessment of v2 performance.** The untouched `test` split (`30` `draft_unverified` items pending human verification) must remain strictly isolated until final approval.
- **Frozen operating point (recommended for held-out `test` run alongside `E1`/`E2` baselines):** `min_supported_ratio=1.0`, `abstain_on_critical_failure=True` (`research/results/frozen_calibration_v2_config.json`).

---

## 13. Pre-Planned vs Post-Hoc Diagnostic Experiments & v3 Governance (`[LOG-39]`)
- **Pre-planned experiments (completed or awaiting annotation):**
  1. Frozen natural held-out `test` evaluation (`n=30`, `126` claims, `64` gold claims) across `E0`–`E5` and `E4_unscoped` (**completed**, commit `cbc09e7`; preserved unmodified including unfavorable results).
  2. Balanced controlled stress-test evaluation (`research/data/questions/controlled_stress_tests_draft.jsonl`, **`170` `draft_unverified` cases**, `87` `entailed` vs `83` non-entailed across `18` parents and all `3` splits). **Must NOT be executed until human review marks items `verified`.**
- **Post-hoc / future work (NOT part of frozen v2 evaluation):**
  - Any verifier redesign described in `paper/verifier_v3_improvement_plan.md` (NLI-first fusion with targeted vetoes, DOCX/PDF hierarchy+math extraction, quote/list citation propagation, finite-sample LTT/Clopper–Pearson calibration) is strictly **post-hoc** and MUST be evaluated on a **new, independent held-out benchmark** distinct from the consumed `30`-question `test` split.
- **Latency & outcome reporting standard:** Always report verification latency separately from end-to-end RAG latency (`Ret+Gen` mean `18,451.1 ms` on `test`), include exact `CA / IA / CAb / IAb` counts + false abstention rate (`E5`: `23/26 = 88.5%`) + trivial always-answer / always-abstain baselines, and never compare `AURC` across different coverage spans.
