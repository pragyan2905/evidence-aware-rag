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
