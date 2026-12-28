# Proposed Verifier v3 NLI-First Fusion Decision Table (Design Only)

> Applies **per atomic claim** after B1 (requirement tagging), B2 (context/dependency extraction), B6 (citation separation), and optional B4 (single bounded second-pass recheck on disagreements). All thresholds marked `*` are **uncalibrated heuristics** to be fixed before evaluating any fresh independent benchmark.

## Input Signals
- **Primary semantic signal:** `nli_label ∈ {entailment, neutral, contradiction}` + `nli_ent` (raw DeBERTa softmax score; **NOT** a calibrated probability; threshold `τ_ent = 0.50*`, `τ_con = 0.60*`).
- **Targeted high-precision deterministic vetoes** (require verbatim/high-confidence alignment on entity, parameter, action, condition, branch, release, and evidence scope):
  - `REL_VETO`: `supported_in_other_release_only` | `missing_release_qualifier` (verified multi-release passage) | `unsupported_absence_claim`.
  - `NUM_VETO`: numeric/unit contradiction OR reversed inequality on **verbatim matched** `(entity, parameter)` identifier.
  - `MOD_VETO`: confirmed `shall` vs `shall not` polarity reversal on **aligned** action clause.
  - `COND_VETO`: demonstrably omitted essential condition OR `if`/`else` branch swap on **aligned** procedural block.
  - `ENT_VETO`: confirmed wrong entity/parameter (e.g., `UE` vs `gNB`, `T310` vs `T321`) on **aligned** clause.
- **Soft warnings (non-vetoing):** low-confidence regex mismatches, `extraction_uncertain`, missing inline citation (`citation_unattributed`).

## Formal Claim-Level Fusion Decision Table

| Priority | Condition | Second-Pass B4 Trigger? | Output State | Retained in `partial_answer`? | Technical Fidelity Flag |
|---:|---|:---:|---|:---:|---|
| 1 | `REL_VETO` triggered | No | `confirmed_contradiction` *(or `information_loss` if missing qualifier)* | **No** | `False` |
| 2 | Any high-precision veto (`NUM_VETO`, `MOD_VETO`, `COND_VETO`, `ENT_VETO`) **AND** aligned scope verified | Only if `nli == entailment` & `nli_ent >= 0.85*` *(recheck scope once)* | `confirmed_contradiction` *(if polarity/value/branch/entity)* / `unsupported_strengthening` *(if `may→shall`)* / `information_loss` *(if `shall→may` or condition omission)* | **No** | `False` |
| 3 | `nli == contradiction` (`nli_con >= τ_con*`) **AND** no release/branch scoping error after B4 | Yes (once) | `confirmed_contradiction` | **No** | `False` |
| 4 | `nli == entailment` (`nli_ent >= τ_ent*`) **AND** no hard veto **AND** no soft warning | No | `verified_support` | **Yes** | `True` *(track `citation_unattributed` separately)* |
| 5 | `nli == entailment` (`nli_ent >= τ_ent*`) **AND** procedural chunk (`1>`/`2>`/bullets) with `condition`/`modality == extraction_uncertain` | Yes (once, B7 span if available) | `extraction_uncertainty` *(never merged silently into `verified_support`!)* | **Policy-gated** *(conservative: No for `essential` unless B7 resolves)* | `Unconfirmed` |
| 6 | `nli == entailment` (`nli_ent >= τ_ent*`) **AND** non-procedural soft warning only | Yes (once) | `verified_support` *(with `soft_warning` tag)* | **Yes** | `True` (caveated) |
| 7 | `nli == neutral` **AND** `>= 2` high-precision deterministic checks `matched` with `0` mismatches | Yes (once) | `verified_support` *(preserves `Q-046 C1` complementarity)* | **Yes** | `True` |
| 8 | `nli == contradiction` vs `>= 2` aligned deterministic `matched` (persists after B4) | Already ran | `unresolved_semantic_conflict` | **No** | `Unconfirmed` |
| 9 | Missing corpus evidence / no aligned passage / unaligned citation + no retrieved support | No | `insufficient_evidence` | **No** | `False` |
| 10 | Missing/invalid inline citation **only**, when retrieved evidence supports claim | No | Separate **`citation_failure`** attribution flag *(paired with states 4/6/7)* | **Config-dependent** *(strict-cited vs support-only reporting)* | Preserved from evidence check |

## Second-Pass B4 Guardrails
- **Hard cap:** Maximum **`1` fallback pass** and **`<= 4` candidate evidence windows** per claim.
- **No cherry-picking:** If any compatible-release, same-branch window strongly contradicts while another entails → `unresolved_semantic_conflict` (never take `max(entailment)`).
- **Zero API cost:** Uses only the cached local DeBERTa model (`MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli`).
