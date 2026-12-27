# Benchmark Annotation Guidelines

## 1. Purpose and Guiding Principles
This benchmark evaluates whether claim-level, attribute-aware evidence verification detects technical errors that paragraph-level generation or general-purpose NLI misses.

- **Source of truth:** Every annotation must trace directly to verbatim passages inside the indexed 16-file corpus (`existing_application/data/ts_38_*_rel17.txt` and `rel18.txt`).
- **No LLM ground truth:** Drafts may assist discovery, but every entry remains `annotation_status: "draft_unverified"` until a human annotator checks the question, expected answer, atomic claims, structured attributes, and labels directly against the quoted specification passage.
- **Natural vs. Stress-Test separation:** Natural questions (`natural_questions*.jsonl`) and synthetically mutated claims (`stress_tests.jsonl`) are stored, validated, and reported separately.

---

## 2. Corpus Scope and Known Extraction Caveats
- **Indexed specifications:** `TS 38.211`, `38.212`, `38.213`, `38.214`, `38.321`, `38.322`, `38.323`, and `38.331` in **both Release 17 and Release 18** (`10,373` chunks total).
- **Page numbers:** Text was extracted from 3GPP `.docx` files (`fetch_3gpp.py`); PDF page boundaries are unavailable (`page: null`). Anchor every citation via `(ts_number, release_version, clause_id, chunk_id)` and verbatim text.
- **Avoid equation-stripped passages:** Clauses whose core formula depended on Word OMML equations (which appear as blank spaces in plain text) must not be selected when the missing math makes the requirement ambiguous.

---

## 3. Primary Categories (Target 100-Question Distribution)
Each question receives **one primary category** and optional `secondary_tags` (e.g., `["release_version_sensitive", "conditional"]`). Target counts guide balance, not rigid quotas—annotation clarity and corpus coverage take priority:

| Primary Category | Target | Focus |
|---|---:|---|
| `direct_factual` | 15 | Basic factual retrieval and procedural accuracy |
| `numeric_parameter` | 20 | Exact parameter-value-unit binding |
| `entity_relationship` | 15 | Correct attribution across entities (UE, gNB, AM/UM RLC, FR1/FR2, etc.) |
| `conditional_requirement` | 10 | Preserving triggering conditions (`if`, `when`, `upon`, `unless`) |
| `normative_modality` | 10 | Distinguishing `shall`, `shall not`, `should`, `may` |
| `multi_clause_reasoning` | 10 | Combining ≥ 2 distinct clauses within the indexed corpus |
| `insufficient_evidence` | 10 | Recognizing missing information using corpus boundaries (e.g. unindexed cross-referenced spec like `TS 38.133`, or Rel-18-only feature queried strictly under Rel-17) |
| `contradictory_evidence` | 10 | Genuine factual or normative conflicts within or across passages of the same release |

---

## 4. Claim-Level Support Labels
| Label | Definition |
|---|---|
| `entailed` | The quoted evidence passage(s) explicitly establish the full claim and all listed attributes. |
| `contradicted` | The quoted evidence directly conflicts with the claim (wrong value, wrong entity, opposite polarity/modality, or wrong release). |
| `not_stated` | The evidence neither confirms nor refutes the claim (e.g. information resides in an unindexed external spec). Missing evidence is **not** `contradicted`. |
| `partially_supported` | Some components of the claim are established by the evidence while another required component (e.g. condition or unit) is omitted or unestablished. |
| `ambiguous` | The source passage (e.g. flattened table or stripped equation) or claim cannot be interpreted reliably without external context. |

*(Legacy aliases `supported` / `unsupported` remain accepted by the Pydantic schema solely for backwards compatibility with `dev_pilot.jsonl` and existing unit tests.)*

---

## 5. Structured Technical Attributes (`ClaimAttributes`)
Annotate only the attributes explicitly present in the claim/source—leave unapplicable fields `null` rather than forcing values:
- `entity`: Acting or affected protocol/node entity (e.g. `UE`, `gNB`, `AM RLC entity`, `MAC entity`).
- `parameter`: Named timer, counter, IE, field, or quantity (e.g. `T321`, `PDCP SDU`, `subcarrier spacing`).
- `value`: Exact numeric value or range (e.g. `6`, `9000`, `0 to 4095`).
- `unit`: Explicit unit (`ms`, `seconds`, `bytes`, `kHz`, `dB`, `bit`), or `null` if unitless.
- `condition`: Triggering or scoping condition (`"FR2, RedCap UE with 1 Rx branch, and useAutonomousGaps included"`).
- `modality`: Normative keyword (`"shall"`, `"shall not"`, `"should"`, `"may"`, or `null` for purely descriptive facts).

---

## 6. Distinguishing Release Evolution (`Rel-17` vs. `Rel-18`) from Genuine Contradictions
- **Legitimate version evolution (`version_difference: true`):** When `Rel-17` and `Rel-18` specify different procedures/parameters for the same clause (e.g., `TS 38.331` clause `5.4.3.3` on `VarRLF-Report` handling when `T316` is running), label `version_difference: true` and document the change in `version_difference_notes`. Do **not** conflate legitimate specification evolution across releases with an internal contradiction.
  - If the user question **explicitly specifies a release** (e.g., *"In Rel-17..."*), the answer is unambiguous (`evidence_sufficiency: "sufficient"`, `expected_behavior: "answer"`), and claiming the `Rel-18` behavior under a `Rel-17` premise is `contradicted`.
  - If the user question **omits the release** on a clause where `Rel-17` and `Rel-18` evolved (`Q-010`):
    - An *unqualified* single-release answer is incomplete/misleading and cannot be accepted as a full answer (`partial_answer`).
    - However, a **complete release-qualified comparative response** that explicitly states *both* versions with their release qualifiers (e.g., *"In Rel-17, clear VarRLF-Report unconditionally; in Rel-18, populate elapsedTimeT316/pSCellId if fast MCG recovery is supported, else clear"*) fulfills the user's information need completely and should count as a full **`answer`** (rather than `partial_answer`) during human verification and end-to-end answer scoring, independent of whether any verifier accepts or flags it.
    - Keep `version_difference: true` and `"release_version_sensitive"` / `"missing_release_qualifier"` tags so evaluation can slice evolution-sensitive questions cleanly.
  - **Semantic limitation of `partial_answer`:** `DecisionType` (`research/verification/schemas.py`) currently supports only `answer`, `partial_answer`, and `abstain` (no `clarify` action); reserve `partial_answer` for answers covering only one branch/release while rejecting the unverified portion, and treat complete cross-release comparisons as `answer`.
- **Genuine contradiction (`contradictory_evidence`):** Reserved for genuine conflicts (e.g., directly conflicting normative statements within a release or genuinely irreconcilable retrieved passages).
- **Unchanged clauses across `Rel-17` and `Rel-18`:** Both releases agree (`version_difference: false`).

---

## 7. Dataset Splitting & Anti-Leakage Rules
- Target split for the full 100-question natural benchmark: **20 `development` / 20 `calibration` / 60 `test`**.
- **Split strictly by `(ts_number, clause_id)` and `source_group`:** Multiple questions derived from the same clause must share the same `source_group` and reside in the **same split**.
- **Reserved `dev_pilot` and `pilot10` clauses:** All clauses used in `research/data/questions/dev_pilot.jsonl` (`38.331`: `4.2.1`, `5.2.2.4.1`, `5.3.3.4`, `5.3.3.7`, `5.3.5`; `38.321`: `5.4.8`, `5.5`; `38.211`: `5.3.2`) and `research/data/questions/natural_questions_pilot10.jsonl` (`38.323`: `4.3.1`; `38.331`: `5.4.3.3`, `5.5.2.3`, `5.7.6.1`, `5.7.6.2`; `38.211`: `6.3.3.2`; `38.322`: `5.4`, `7.1`; `38.214`: `4.1`; `38.212`: `6.3.1`; `38.213`: `4.2`) belong strictly to the `development` split and are locked out of `calibration` and `test`.
- Run `validate_benchmark_dataset()` after every batch to verify zero near-duplicate questions (`Jaccard < 0.85`) and zero cross-split leakage.

---

## 8. Generated-Claim Audit Guidelines (`claim_audit.py`)
When auditing extracted claims from cached RAG answers (`dev_claim_audit_draft.jsonl`):
- **3-way `factually_correct` label (`true` | `false` | `unknown`):**
  - `true`: Factually accurate according to the verified 3GPP specification.
  - `false`: Factually incorrect or unsupported fabrication contradicted by the 3GPP specification.
  - `unknown`: Cannot be independently verified within the indexed 16-file corpus or available authoritative 3GPP text (e.g., claims delegating to unindexed external specs such as `TS 38.133`). Do **not** force unverified claims to `false`.
- **Evaluation & factual-risk handling:** `unknown` labels map to `None` in `EvaluatedClaimRecord.gold_factually_correct`, are excluded from the binary `{true, false}` `claim_factual_agreement` denominator, are **never** silently counted as correct answers when calculating factual risk, and are reported separately via `factual_unknown_count`.
- **Inherited context & extraction errors:** If deterministic claim extraction drops parent scope (e.g., clause/release/condition context) or introduces a structural distortion not present in the original RAG answer, record the issue in `notes` and judge the generator fairly against the full original generated sentence—do **not** attribute extractor-introduced distortions to the original generator.
- **Completeness schema limitation & partial gold claims (`partial_gold_match` absent):** `completeness_tag` supports only `essential_gold_match`, `auxiliary`, and `unexpected_extra`. Correct but incomplete claims that only partially satisfy a gold claim (e.g., omitting numeric thresholds or fallback priorities in `Q-008` `C1`/`C2` or `Q-010` `C4`/`C5`) must be conservatively tagged `auxiliary` (without full `essential_gold_match` credit).
- **Acronym expansions & inherited context:** Accurate acronym expansions (e.g., `PDCP`/`RRC`/`SDAP` in `Q-001`, `EPRE` in `Q-005`) are accepted as valid semantic paraphrases, and inherited clause/release context is preserved when judging claim support rather than penalizing extractor propagation.
- **Single-chunk vs. full-evidence citation checks:** When full retrieved evidence entails a claim but the specific inline cited chunk omits required parent conditions (e.g., `Q-002` `C1`) or omits the cited external attribution (e.g., `Q-008` `C1`), record `retrieved_evidence_supported: "entailed"`/`"partially_supported"` as appropriate while setting `citation_supported: false`.
