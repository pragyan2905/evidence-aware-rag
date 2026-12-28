# Verifier v3 Architecture & Improvement Plan (Revised — Design Only, NOT Implemented)

> **Hard Constraints & Freeze Notice:** Apple Silicon M4 (16 GB unified memory), local/free-tier only, no paid APIs, no fine-tuning, no generative LLM judge, reuse cached `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli`, preserve existing Qdrant retrieval initially, preserve all frozen v1/v2 artifacts/labels/caches. **Zero v3 code implemented.** All previous held-out natural questions (`n=30`) are now **diagnostic data** and must NEVER be presented as independent v3 results.

*(See [v2_failure_analysis.md](file:///Users/pragyan2905/research_paper/paper/v2_failure_analysis.md) for the exact empirical diagnosis motivating each component, and [v3_fusion_decision_table.md](file:///Users/pragyan2905/research_paper/paper/v3_fusion_decision_table.md) for the formal rule table.)*

---

## B1. Question Requirement Extraction (`research/verification/question_requirements.py`, planned)
- **Type:** Deterministic lightweight parser *(zero LLM calls, zero gold inputs)*.
- **Extracts:** requested entities, parameters/identifiers (`T\d{3}`, camelCase/hyphenated 3GPP IEs), requested numeric quantities/units, requested releases (`Rel-17`/`Rel-18`), explicit conditions, subquestions (split on `and`/`versus`/numbered clauses), comparison requirements, and expected answer type (`fact`, `comparison`, `numeric`, `procedure`, `normative`).
- **Claim mapping:** Maps extracted generated claims to requirements via deterministic entity/parameter/lexical overlap (strictly inference-time — **never** reads gold claims, gold attributes, human completeness tags, mutation labels, or reference answers).
- **Claim tiers:** `essential` (directly addresses a requested requirement), `supporting` (dependency/precondition of an essential claim), `auxiliary` (bonus context), `header` (non-substantive intro like `"According to clause X:"`).
- **Risk / limitation:** Heuristic subquestion splitting may misclassify an essential caveat as `auxiliary` (mitigated by B2 dependency links).

## B2. Context-Preserving Claim Extraction (`claim_extraction.py`, planned)
- **Type:** Architectural correctness fix.
- **Preserves:** parent conditions, nested procedural branches, exceptions (`unless`, `except`), release qualifiers, shared subjects/entities across bullets, units & numeric boundaries, citation scope (quote/semicolon propagation), and cross-sentence dependencies (`parent_context_claim_id`, `branch_group_id`).
- **Hard guarantee:** Never silently rewrites semantic content of a generated claim (keeps `raw_text` verbatim alongside inherited-context metadata!).
- **Motivation:** `Q-030 C5/C6`, `Q-044 C1`, `Q-048`, `Q-052 C2`, `Q-053 C1`, `Q-055 C10–C13` showed fragmentation inflating claim counts (`4.26` vs `3.67` on `E5` abstained vs answered) and stripping inherited conditions.

## B3. NLI-First Fusion with Targeted High-Precision Safeguards
- **Type:** Architectural fusion redesign *(see full rule matrix in `v3_fusion_decision_table.md`)*.
- **Motivation:** In `18/27` (`66.7%`) supported claims lost between `E2` and `E4`, `E4`'s own scoped DeBERTa returned `entailment` — yet v2's deterministic rules vetoed it!
- **Principle:** Local DeBERTa NLI is the **primary semantic-support signal**; deterministic verifiers act as **targeted safeguards** that can issue a **hard veto ONLY when** entity, action, parameter, condition, branch, release, and evidence scope are reliably aligned:
  1. Incorrect release attribution (`supported_in_other_release_only`, verified `missing_release_qualifier` on multi-release chunks) — preserves `Q-028`.
  2. Explicit numeric/unit contradiction with verbatim shared `(entity, parameter)` identifier.
  3. Reversed inequality (`<=` vs `>=`, `<` vs `>`).
  4. Confirmed wrong entity or parameter in aligned sentence.
  5. Confirmed normative polarity reversal (`shall` vs `shall not`).
  6. Demonstrably omitted essential condition (with high-confidence parent-clause alignment).
  7. Incorrect branch attribution (`if` vs `else` aligned).
- **8 Explicit Output States:** `verified_support`, `confirmed_contradiction`, `unsupported_strengthening`, `information_loss`, `insufficient_evidence`, `extraction_uncertainty`, `citation_failure`, `unresolved_semantic_conflict`. Simple lexical mismatch or uncertain extraction is **never** classified as `confirmed_contradiction`.

## B4. Disagreement-Triggered Second-Pass Verification (Bounded, Zero API)
- **Type:** Lightweight fallback using the **same cached local DeBERTa model** (`0` Gemini calls).
- **Trigger:** Fired **only** when components disagree (e.g., NLI `entailment` vs soft deterministic warning, or NLI `neutral` on an `essential` claim with high lexical overlap).
- **Evidence pool (ordered, strictly bounded to `<= 4` windows / claim, `<= 1` fallback pass):**
  1. Originally cited chunk
  2. Highest-overlap claim-aligned sentence
  3. Parent procedural context (if recovered via B7)
  4. Neighbouring sentences (`±2`) inside same chunk
  5. Other *compatible-release* chunks already in `selected_evidence`
- **Anti-gaming rule:** **NEVER cherry-pick the max entailment score across unrelated windows.** Preserve all relevant contradictory windows and keep conditions + release scope attached.
- **Latency budget:** Triggers on estimated `20–35%` of claims → adds `~0.4–0.9 s/query` worst-case (`~2.5–3.2 s/query` total verification vs `18.5 s` end-to-end RAG). If still conflicting/uncertain → `unresolved_semantic_conflict` or `extraction_uncertainty`.

## B5. Dependency-Aware Selective Answering
- **Type:** Policy redesign replacing rigid global `min_supported_ratio=1.0`.
- **Three decisions (deterministic extractive reconstruction — zero extra LLM calls):**
  - `answer`: All `essential` requirements (plus their dependency closure) are sufficiently supported.
  - `partial_answer`: `>=1` independently useful `essential` requirement (plus full dependency closure: condition, exception, entity, release, numeric qualifier) is supported; unresolved requirements are **explicitly listed** as unanswered.
  - `abstain`: No meaningful `essential` requirement is supported, OR unresolved dependencies would render the retained text misleading.
- **Key gain:** Unsupported `auxiliary`/`header` claims (which alone blocked **`13/23` (`56.5%`)** answerable queries in frozen `E5`!) are dropped cleanly without blocking valid essential claims.

## B6. Citation Handling Separation & Conservative Recovery
- **Type:** Architectural correctness fix.
- **Decouples:** `factual_correctness`, `evidence_support`, `technical_fidelity`, and `citation_attribution`.
- **Conservative recovery (zero fabrication):** Propagate inline `[uuid]` within the same quoted block or semicolon-joined clause; match against *already retrieved* chunks when a valid inline citation points to a sibling chunk from the same clause (`Q-046 C3` pattern). Report **original citation support** and **repaired citation support** strictly separately.

## B7. Source Structure Recovery (Light Verification-Time Layer)
- **DOCX/PDF availability audit (observed on disk):** **`0` `.docx` and `0` `.pdf` files exist anywhere in the repository**; `existing_application/data/` holds only the `16` extracted `.txt` files (`ts_38_211..38_331_rel17/18.txt`).
- **Design:** Once original ETSI `.docx`/`.pdf` sources for the exact revisions (`V17.5.0`, `V18.5.0`, etc.) are fetched offline, build a sidecar JSON map (`chunk_id` → Word `w:ilvl` nesting levels, table headers, MathML/LaTeX expressions, conditional parent spans) queried **only at verification time**. Preserve the current Qdrant index initially; treat any full corpus re-index or retrieval change as a **separate experimental intervention**. If sidecar alignment fails → return explicit `extraction_uncertainty`.

## B8. Low-Dimensional Calibration & Corrected Statistical Risk Bound
- **Explicit correction of prior Clopper–Pearson note:** For a **fixed** policy observing **`k = 0` errors out of `n = 4` independent answered examples**, the exact one-sided `95%` (`δ = 0.05`) upper bound is:
  $$p_{\text{upper}} = 1 - \delta^{1/n} = 1 - 0.05^{1/4} \approx \mathbf{52.71\%}$$
  (and for `k = 1` error out of `n = 3` answered on held-out `test`, the bound is far wider: `~90.6%`!).
- **Multi-policy selection penalty:** Searching `M` candidate policies inflates false-discovery risk; apply Bonferroni (`δ / M`) or Learn-then-Test (LTT) fixed-sequence testing when selecting thresholds.
- **Comparison strategy for small data:**
  1. Fixed interpretable rule policy (zero fitted parameters — safest when `n < 50`).
  2. Grouped `k`-fold CV on dev/cal data (clustered by `source_group`).
  3. Empirical risk–coverage curve reporting (descriptive only, never framed as a guarantee).
  4. Finite-sample risk control (Clopper–Pearson / LTT) **only** if an independent `n >= 100–200` calibration set becomes available.
- **Explicit exclusion:** Do **NOT** introduce learned fusion weights, Platt scaling, or conformal guarantees on `n = 20–50` data without methodological justification.
