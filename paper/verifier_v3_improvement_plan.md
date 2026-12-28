# Verifier v3 Improvement Plan (Design Proposal Only — NOT Implemented)

> **Freeze & Independence Notice:** This document is strictly a post-evaluation engineering roadmap derived from the observed failure modes of frozen **v2** (`8ab8267d...`) across the `calibration` (`n=20`, `79` claims) and `test` (`n=30`, `126` claims) splits. **No v3 code changes have been implemented.** All existing v1/v2 code, thresholds, cached generations, and held-out results are preserved untouched. **Any v3 system MUST be evaluated on a newly collected, independent held-out benchmark** — the existing `30`-question `test` split is now consumed for diagnostics and cannot serve as an independent evaluation of v3.

---

## Executive Diagnosis of Frozen v2

On the untouched held-out `test` split (`n=30`, `126` claims, `26` answerable / `4` unanswerable), frozen **v2** achieved `4/4` (`100%`) unanswerable rejection (notably catching `Q-028` wrong-release attribution missed by `E1`/`E2`), but suffered severe over-abstention: **`23/26` (`88.5%`) false abstentions**, **`10.0%` coverage** (`3/30`), **`33.3%` selective risk** (`1/3` error on `Q-030 C4`), and **lower claim-verification accuracy than standalone DeBERTa NLI (`E2`)** (`-0.1429`, 95% grouped CI `[-0.2672, -0.0250]`, `F1` `0.5036` vs `0.6946`).

---

## Detailed Improvement Matrix

Each proposed change clearly separates **architectural correctness fixes** from **tunable heuristics** and notes its explicit **assumptions, thresholds, complexity, benefits, trade-offs, and required experiments**.

### 1. Excessive False Abstention & Rigid All-or-Nothing Policy (`abstention`)
- **Type:** Tunable heuristic / policy design *(not a bug in arithmetic)*.
- **Root cause:** Frozen `min_supported_ratio=1.0` + `abstain_on_critical_failure=True` forces abstention whenever **even one** auxiliary/minor claim in a multi-claim answer fails any sub-verifier (`E5` abstained on `27/30` test queries; `23/26` answerable lost).
- **Proposed solution:** Distinguish **essential/core claims** from **auxiliary/introductory claims** (e.g., excluding non-substantive headers like `Q-044 C1`, `Q-052 C2`, `Q-053 C1`), and adopt **selective claim retention (`partial_answer`)** rather than full abstention when an essential claim set is verified and dangling discourse openers are absent.
- **Affected modules:** `research/verification/combined_verifier.py` (`decide_combined_abstention`), `research/verification/claim_extraction.py` (`is_critical` flag).
- **Complexity:** Medium.
- **Assumptions & thresholds:** `min_supported_ratio` and `abstain_on_critical_failure` are uncalibrated policy parameters; critical vs auxiliary classification heuristic requires validation without gold labels.
- **Expected benefits:** Substantially higher answer coverage (`10%` → `40–65%` target range) while preserving unanswerable rejection.
- **Potential disadvantages:** Partial answers risk hiding omitted caveats or creating misleadingly terse responses unless dependency checks prevent dangling context.
- **Required experiments:** Re-sweep operating points on a **new** independent calibration split; measure risk–coverage, strict/joint completeness, and human-rated partial-answer safety.

### 2. Deterministic False Rejections (`entity_attribute`, `numeric`, `modality`, `condition`)
- **Type:** Mix of architectural correctness (scope alignment) & brittle regex heuristics.
- **Root cause:** On held-out `test`, `E4` rejected `80/126` claims — driven by `attr:entity_mismatch` (`9`), `numeric:value_mismatch` (`8`), `modality:polarity_reversal` (`8`), `attr:value_or_unit_mismatch` (`7`), `condition:unsupported_generalization` (`5`), and `condition:overspecification` (`5`) — often on valid paraphrases or multi-sentence prose where a regex matched the wrong subject/number in the evidence passage.
- **Proposed solution:**
  1. **Clause-pair alignment before attribute comparison:** Align each claim to its highest-overlap *sentence/bullet span* inside the mapped chunk rather than pooling values/entities across the entire 512-token chunk.
  2. **Downgrade low-confidence regex mismatches** (e.g., when entity/parameter alignment confidence falls below a threshold) to `extraction_uncertain` rather than hard `MISMATCH`.
- **Affected modules:** `research/verification/attribute_extractor.py`, `numeric_consistency.py`, `modality_verification.py`, `condition_verification.py`.
- **Complexity:** Medium–High.
- **Assumptions & thresholds:** Requires explicit alignment-confidence cutoff (uncalibrated heuristic until validated).
- **Expected benefits:** Cuts false rejections on valid multi-clause answers (`E3` recall was only `11.8%` on `test` and `10.8%` on `cal`).
- **Potential disadvantages:** Looser matching risks letting genuine subtle near-miss errors slip through (higher false-acceptance risk on the controlled stress test).
- **Required experiments:** Ablate each sub-verifier individually on the **verified balanced controlled stress test** (`170` cases) AND on a new natural benchmark.

### 3. NLI-First Verification with Targeted Deterministic Safeguards
- **Type:** Architectural redesign of fusion precedence.
- **Root cause:** In v2, **every** deterministic `MISMATCH` unconditionally overrides high-confidence NLI entailment (`R2`–`R5`), even when the deterministic parser mis-aligned an unrelated token — explaining why `E4` trailed standalone `E2_nli_only` on **both** `calibration` (`-0.1646`) and `test` (`-0.1429`). Conversely, `E2` was fooled on `Q-028` where Step 5 release verification excelled.
- **Proposed solution:** Invert default precedence to **NLI-first with high-precision deterministic vetoes** only for the categories where structured checks have demonstrated near-zero false-positive rates:
  1. **Hard veto:** Release-attribution mismatches (`supported_in_other_release_only`, `missing_release_qualifier` on verified multi-release chunks) and explicit `unsupported_absence_claim`.
  2. **Hard veto:** Exact numeric/unit contradictions **only** when the same `(entity, parameter)` identifier matches verbatim in both claim and aligned evidence sentence.
  3. **Soft warning / abstention tie-breaker:** Low-confidence `entity`, `modality`, and `condition` regex flags (preventing blind veto of strong NLI entailment on prose paraphrases).
- **Affected modules:** `research/verification/combined_verifier.py` (`fuse_claim_verdicts`).
- **Complexity:** Medium.
- **Assumptions & thresholds:** Assumes high-precision subset of deterministic rules generalizes beyond `Q-028`; requires an explicit NLI entailment threshold (currently uncalibrated `0.50`) and verbatim-identifier matching requirement.
- **Expected benefits:** Targets **`E2`-level recall/coverage or better** while retaining v2's `Q-028`-style release-attribution safeguard.
- **Potential disadvantages:** Softening deterministic vetoes reduces sensitivity to subtle paraphrases that fool DeBERTa (e.g., `shall` → `may`, `<=` → `<`, nested-condition drops).
- **Required experiments:** Controlled head-to-head: `v2` vs `E2_nli_only` vs `v3 NLI-first + vetoes` on both the verified stress test and a new natural held-out set, reporting `balanced_accuracy`, `macro_f1`, `contradiction_rejection_rate`, and `false_abstention_rate`.

### 4. Separation of Confirmed Contradictions from Extraction Uncertainty (`Q-030 C4` failure)
- **Type:** Architectural correctness fix.
- **Root cause:** On `Q-030 C4`, `entity_attribute` and `condition` returned `extraction_uncertain` while DeBERTa NLI returned `entailment` on flattened `.txt` evidence; rule `R9_nli_compensated_uncertainty` silently accepted the unconditioned delivery bullet as `VERIFIED_SUPPORT`, causing `E5`'s single held-out error (`1/3` = `33.3%` risk).
- **Proposed solution:** Introduce a distinct downstream state **`nli_only_unconfirmed_structure`** (never merged into `VERIFIED_SUPPORT`) when NLI says `entailment` but a **conditional or normative** sub-verifier returns `extraction_uncertain` on a procedural chunk (`1>`, `2>`, or bulleted `shall:`). Surface it transparently in abstention/confidence policies instead of silently awarding full verified status.
- **Affected modules:** `research/verification/schemas.py`, `combined_verifier.py`.
- **Complexity:** Low–Medium.
- **Assumptions & thresholds:** Procedural-chunk marker detector (`1>`, bulleted `shall:`) is domain-specific to 3GPP specs.
- **Expected benefits:** Honest separation between *"verified by both semantics and structure"* vs *"semantics only; structure unparsed"*.
- **Potential disadvantages:** Slightly more conservative `VERIFIED_SUPPORT` counts if applied rigidly.
- **Required experiments:** Evaluate selective risk stratified by `fusion_rule_triggered` (`R9_combined_support` vs `R9_nli_compensated_uncertainty` vs `nli_only_unconfirmed_structure`).

### 5. Preservation of Document Hierarchy and Mathematical Expressions (Upstream Corpus)
- **Type:** Upstream data-engineering / architectural correctness fix.
- **Root cause:** Converting 3GPP Word/PDF specifications to plain `.txt` **flattened nested bullet indentation to single-level `-\t`** (`TS 38.323` `5.1.4` `Q-030`, `5.16.2` `Q-055`) and **stripped inline mathematical symbols** (`TS 38.213` `16.2.5` `Q-059`, leaving blank spaces around `[8-1, TS 38.101-1]`, plus missing formulas in `TS 38.212`). Neither NLI nor deterministic verifiers can reason reliably over missing hierarchy or deleted formulas.
- **Proposed solution:** Re-parse source **ETSI DOCX / PDF** directly using structure-preserving extraction (`python-docx` list-level XML `w:ilvl` → explicit `1>`/`2>`/`3>` or indented Markdown; MathML/OMML → LaTeX strings) and store chunk-level `clause_hierarchy` metadata.
- **Affected modules:** `existing_application/scripts/parse_3gpp.py` (new/updated ingestion), `qdrant_storage` index rebuild (separate versioned index — preserve original index untouched!).
- **Complexity:** High (one-time ingestion engineering + re-indexing).
- **Assumptions & thresholds:** Assumes original ETSI `.docx`/`.pdf` sources are downloaded for the same spec revisions (`V17.5.0`, `V18.5.0`, etc.).
- **Expected benefits:** Fixes the root cause of `Q-030`, `Q-055`, and `Q-059` errors for **every** verifier (`E1`–`E5`) and the generator itself.
- **Potential disadvantages:** Changing the corpus/index alters retrieval results, requiring a **clean new benchmark generation & annotation baseline** to avoid confounding corpus vs verifier gains.
- **Required experiments:** Isolated A/B ablation comparing **identical frozen v2 verifier** on flattened `.txt` index vs hierarchy+math-preserving index.

### 6. Improved Citation Mapping (`citation_missing` was #1 rejection reason!)
- **Type:** Architectural correctness fix (`claim_extraction.py` + `evidence_mapping.py`).
- **Root cause:** `citation_missing` was the **single largest `E4` rejection reason** on both `calibration` (`11/79`) and `test` (`16/126`), driven by a mix of (a) generator omitting `[uuid]` on introductory/bullet lines (`Q-018 C1`, `Q-034 C2`, `Q-042 C1–C4`), (b) mid-quote splitting dropping a trailing `[uuid]` (`Q-016 C4`), and (c) multi-chunk answers where a cited clause sits in sibling chunk #2 (`Q-046 C3`).
- **Proposed solution:**
  1. **Quote-span & list-scope citation propagation:** Keep inline `[uuid]` attached to all atomic claims split from within the same quotation marks or semicolon-joined clause (never fabricate citations across unrelated paragraphs).
  2. **Separate `citation_valid` from `claim_factually_supported`:** Treat missing inline citation as an **attribution warning** (`citation_unattributed`) rather than conflating it with factual contradiction (`MISSING_EVIDENCE` / hard block) when a retrieved passage supports the claim — while still requiring attribution in strict citation-grounded modes.
  3. **Prompt/format compliance:** Enforce per-bullet `[chunk_id]` citation formatting in `step11_generation` (for future generations only).
- **Affected modules:** `research/verification/claim_extraction.py`, `evidence_mapping.py`, `citation_check.py`, `combined_verifier.py` (`R1`).
- **Complexity:** Low–Medium.
- **Assumptions & thresholds:** Must never invent citations for truly ungrounded/speculative sentences (e.g., `Q-040 C2–C5`).
- **Expected benefits:** Eliminates extractor-induced citation drops and stops penalizing factually valid claims purely for paragraph-level citation placement.
- **Potential disadvantages:** Risk of masking genuinely uncited hallucinations if unattributed claims are accepted too liberally.
- **Required experiments:** Measure `accepted_claim_citation_support_rate`, `citation_unattributed` false-positive rate, and hallucinated-citation rate separately.

### 7. Selective Retention & Dependency-Aware Partial Answering
- **Type:** Post-processing correctness & UX design.
- **Root cause:** Current `partial_answer` drops sentences independently with a simple regex opener check (`_DANGLING_OPENER_RE`), which risks breaking cross-sentence conditions (e.g., dropping an `if` header while keeping an `else` action).
- **Proposed solution:** Attach `parent_context_claim_id` / `branch_group_id` edges during claim extraction so selective retention keeps or removes **complete conditional groups atomically** (all-or-none per condition block) and emits a concise disclaimer naming omitted uncertain items.
- **Affected modules:** `research/verification/claim_extraction.py`, `combined_verifier.py`.
- **Complexity:** Medium.
- **Assumptions & thresholds:** Atomic-group dependency graph is heuristic on raw LLM prose.
- **Expected benefits:** Safer partial answers without silently stripping essential preconditions.
- **Potential disadvantages:** Coarser retention units can lower partial-answer coverage compared to independent sentence retention.
- **Required experiments:** Human evaluation of partial-answer faithfulness and completeness vs full-answer/abstain baselines.

### 8. Better Fusion & Statistical Risk Calibration (Conformal / Split-Valid)
- **Type:** Tunable calibration methodology (requires larger sample!).
- **Root cause:** Our `n=20` calibration split selected `min_supported_ratio=1.0` (`0%` empirical risk on `4/20` answered), which collapsed to **`33.3%` risk on `3/30` answered** on held-out `test` — proving empirically that naive grid search on `n=20` does **not** yield a finite-sample risk guarantee.
- **Proposed solution:** Replace point-estimate empirical risk selection with **Learn-then-Test (LTT) / Clopper–Pearson upper-confidence-bound risk control** (targeting e.g. $P(\text{risk} \le \alpha) \ge 1 - \delta$) on a substantially larger calibration set (`n >= 100–200` questions, preferably multi-annotator verified), optimizing a continuous scalar score (calibrated via Platt/temperature scaling on out-of-fold NLI logits + structured indicators) rather than a coarse 5-point `min_supported_ratio` grid.
- **Affected modules:** `research/experiments/run_calibration.py`, `research/evaluation/risk_coverage.py`, new `research/verification/calibration.py`.
- **Complexity:** High (statistical + data collection effort).
- **Assumptions & thresholds:** Exchangeability between calibration and test splits; Clopper–Pearson requires independent question units (zero source-clause leakage).
- **Expected benefits:** Statistically valid finite-sample risk guarantees instead of brittle `n=20` point targets.
- **Potential disadvantages:** Requires much larger human-verified calibration/test datasets (`100–200+` questions) — at `n=20`, exact upper bounds are vacuously wide (`1.0` cannot be beaten cleanly at `δ=0.05` when `k=4`).
- **Required experiments:** Compare empirical vs upper-bounded risk-control curves on a new `>=100`-question multi-annotator benchmark.

---

## Summary Priority Table

| Priority | Improvement | Category | Complexity | Data Needed |
|---|---|---|---|---|
| 1 | NLI-first fusion with targeted release/exact-ID vetoes | Architectural | Medium | New held-out split |
| 2 | Document hierarchy + math preservation (DOCX/PDF ingestion) | Correctness | High | Same specs, re-indexed |
| 3 | Quote/list citation propagation + attribution vs contradiction split | Correctness | Low–Medium | New claim audit |
| 4 | Separate `nli_only_unconfirmed_structure` from `VERIFIED_SUPPORT` | Correctness | Low–Medium | Stress + new natural |
| 5 | Clause-pair alignment before deterministic checks | Correctness / Heuristic | Medium–High | Balanced stress test |
| 6 | Atomic conditional-group selective retention (`partial_answer`) | Policy / UX | Medium | Human safety rating |
| 7 | Finite-sample risk calibration (LTT / Clopper–Pearson) | Statistical | High | `>=100–200` cal/test Qs |
| 8 | Multi-annotator verification (Cohen's κ / Fleiss' κ) | Methodology | Operational | 2+ domain annotators |

---

## Next Scientific Step (Before Implementing v3)
1. Manually review and verify the newly prepared **`170`-case balanced controlled stress-test benchmark** (`controlled_stress_tests_draft.jsonl`), then run **frozen v2** on it as an independent diagnostic baseline *(do NOT modify v2)*.
2. Only after establishing the v2 stress-test baseline and collecting a **new, larger, uninspected held-out natural benchmark**, implement and evaluate **v3** cleanly as a separate versioned branch/tag so **v1, v2, and v3** remain strictly comparable.
