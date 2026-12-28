# Verifier v3 Heuristic Threshold Inventory & Pre-Registered Calibration Grid

> **Freeze Rule:** All numbers below were audited and swept **strictly on `dev` data** (`dev_e0_generations.jsonl` + `SYN-16`). Zero `calibration` or `held-out test` data were inspected or used. Before running the fresh `40`-question held-out test, select **one** operating point from Section 2 on the fresh `20`-question calibration split and **freeze its `policy_sha256`**.

---

## 1. Exhaustive Heuristic Threshold Inventory (`research/v3/*.py`)

### A. Prioritized Tunable Policy Thresholds (`V3ConfigPolicy`)
| Parameter | Default | File | Swept on `dev`? | Notes |
|---|---:|---|---|---|
| `nli_entailment_threshold` | `0.50` | `schemas.py`, `configs.py` | Yes (`0.40–0.60`) | Primary NLI support cutoff; flat `1.000` on `SYN-16`, `fb` drops `0.84→0.80` at `≥0.45`. |
| `nli_contradiction_threshold` | `0.60` | `schemas.py`, `configs.py` | Yes (`0.50–0.70`) | Primary NLI contradiction cutoff (`E2` keeps independent `0.50`). |
| `recheck_entailment_override_trigger` | `0.85` | `schemas.py`, `configs.py` | Fixed | Fires B4 recheck when high NLI entailment conflicts with a hard deterministic veto. |
| `recheck_margin_band` | **`0.25`** | `schemas.py`, `configs.py` | Yes (`None, 0.25, 0.15, 0.20`) | **Selected `dev` default:** cuts `DEV-10` fallback rate `0.80 → 0.16` (5× fewer rechecks) with identical `SYN-16` (`P=R=F1=balA=1.000`) and identical `DEV-10` decisions (`6/0/4`, `covR=9/14`). |
| `max_recheck_windows` | `4` | `schemas.py`, `configs.py` | Yes (`1, 2, 3, 4`) | Hard cap on deduplicated compatible windows per claim in B4 recheck. |
| `recheck_compat_min_score` | `1.5` | `schemas.py`, `disagreement_recheck.py` | Fixed | Minimum compatibility score for secondary `compat:` recheck windows. |
| `recheck_on_contradiction` | `True` | `schemas.py`, `disagreement_recheck.py` | Yes | Trigger toggle for borderline NLI contradictions. |
| `recheck_on_neutral_essential` | `True` | `schemas.py`, `disagreement_recheck.py` | Yes | Trigger toggle for neutral NLI on essential/supporting claims. |
| `recheck_on_soft_warning` | `True` | `schemas.py`, `disagreement_recheck.py` | Yes | Trigger toggle when NLI entails alongside a deterministic `soft_warning`. |
| `recheck_on_uncertainty` | `True` | `schemas.py`, `disagreement_recheck.py` | Yes | Trigger toggle when NLI entails alongside `extraction_uncertain`. |
| `req_overlap_threshold` | `0.25` | `schemas.py`, `question_requirements.py` | Yes (`0.15–0.35`) | Token overlap cutoff to mark a claim `essential`; `0.35` lost `1` covered requirement on `DEV-10` (`9/14 → 8/14`). |
| `req_uncertain_overlap_threshold` | `0.12` | `schemas.py`, `question_requirements.py` | Yes (`0.08–0.15`) | Borderline overlap cutoff to mark a claim `role_uncertain` instead of `auxiliary`. |
| `evidence_recovery_min_score` | `1.8` | `schemas.py`, `evidence_mapper.py` | Yes (`1.2–2.2`) | Minimum score to recover an uncited release-compatible chunk from `selected_evidence`. |
| `min_supported_ratio_legacy` | `0.50` / `1.0` | `configs.py` | Fixed (legacy) | Used strictly by legacy `E1`/`E2` (`0.50`) and frozen `E5_v2` (`1.0`). |

### B. Fixed Structural / Scoring Constants (Documented, Not Over-Tuned)
| Constant | Value | File | Purpose |
|---|---:|---|---|
| `_window_shares_claim_anchor` token overlap | `0.40` | `disagreement_recheck.py:66` | Prevents unrelated supporting windows without shared tech IDs from voting. |
| `neutral` fallback escape check | `neu <= 0.85` / `max(0.10, ent-band)` | `disagreement_recheck.py:97` | Avoids rechecking extreme high-certainty neutral pairs under margin banding. |
| `_best_aligned_span` `max_chars` | `900` | `evidence_mapper.py:39`, `disagreement_recheck.py:154` | Caps span window below DeBERTa-v3 512-token ceiling. |
| `cited` window trim | `1600` chars | `disagreement_recheck.py:129` | Caps full cited chunk trim before NLI scoring. |
| `_chunk_compatibility_score` release match / mismatch | `+2.0` / `-2.5` | `evidence_mapper.py:88-90` | Soft release ranking (hard release exclusion also enforced by `_release_compatible`). |
| `_chunk_compatibility_score` spec match / mismatch | `+1.5` / `-1.0` | `evidence_mapper.py:93-95` | Spec alignment bonus/penalty. |
| `_chunk_compatibility_score` clause match | `+1.5` | `evidence_mapper.py:98` | Clause alignment bonus. |
| `_chunk_compatibility_score` token overlap weight | `3.0` | `evidence_mapper.py:103` | Lexical overlap scaling. |
| `_chunk_compatibility_score` tech-ID bonus | `0.5` / hit | `evidence_mapper.py:106` | Technical identifier hit weight. |
| Conjunctive recovery floor | `max(1.5, rec_min - 0.3)` | `evidence_mapper.py:194` | Secondary chunk recovery when cited chunk omits claim tech IDs. |
| Header max words | `3` | `question_requirements.py:194` | Short label/header detection when no modality/value tokens exist. |

---

## 2. Pre-Registered Final Calibration Grid (`12` Exact Configurations)

To prevent overfitting on the fresh `20`-question calibration split (remembering the Clopper–Pearson upper bound of `1 - 0.05^(1/n)` on small samples!), **only the `12` pre-registered points below** may be evaluated on the fresh calibration split:

| Grid ID | `nli_ent` | `nli_con` | `req_ov` / `req_unc` | `recheck_margin_band` | `max_win` | `fb_soft`/`fb_unc` |
|---|---:|---:|---:|---:|---:|---|
| `C01` | `0.45` | `0.55` | `0.25 / 0.12` | `0.25` | `4` | `True / True` |
| `C02` | `0.50` | `0.60` | `0.25 / 0.12` | `0.25` | `4` | `True / True` *(dev default)* |
| `C03` | `0.55` | `0.65` | `0.25 / 0.12` | `0.25` | `4` | `True / True` |
| `C04` | `0.45` | `0.55` | `0.25 / 0.12` | `None` *(unbounded)* | `4` | `True / True` |
| `C05` | `0.50` | `0.60` | `0.25 / 0.12` | `None` *(unbounded)* | `4` | `True / True` |
| `C06` | `0.55` | `0.65` | `0.25 / 0.12` | `None` *(unbounded)* | `4` | `True / True` |
| `C07` | `0.50` | `0.60` | `0.20 / 0.10` | `0.25` | `4` | `True / True` |
| `C08` | `0.50` | `0.60` | `0.25 / 0.12` | `0.15` | `4` | `True / True` |
| `C09` | `0.50` | `0.60` | `0.25 / 0.12` | `0.20` | `4` | `False / False` |
| `C10` | `0.50` | `0.60` | `0.25 / 0.12` | `0.25` | `2` | `True / True` |
| `C11` | `0.50` | `0.60` | `0.25 / 0.12` | `0.25` | `3` | `True / True` |
| `C12` | `0.50` | `0.60` | `0.25 / 0.12` | `0.25` | `4` | `False / False` |

### Selection Objective & Tie-Breaking Rules (Pre-Registered)
1. **Primary safety target:** Empirical answer-level unsupported-claim risk `≤ 0.10` on the fresh `20`-question calibration split (reported explicitly with exact `k/n` and Clopper–Pearson / Bonferroni-adjusted bounds — *never* claimed as a guaranteed risk bound).
2. **Primary utility objective (among feasible points):** Maximize `overall_useful_answer_coverage` (`(full_answer_correct + valid_partial_answer) / n`). If zero configurations meet `≤ 0.10`, select the lowest-risk point that achieves `≥ 0.30` coverage and disclose honestly.
3. **Tie-breakers (in order):**
   1. Higher `claim_balanced_accuracy`.
   2. Higher supplementary `micro_joint_coverage`.
   3. Lower `fallback_rate` (compute efficiency without sacrificing accuracy).
   4. Simpler/more conservative setting (`band=0.25` over `0.15`, `req_ov=0.25` over `0.20`, `max_win=4`).
4. **Post-selection freeze:** Record the winning `Grid ID`, full JSON policy, `policy_sha256`, `v3_code_sha256`, dataset SHA-256, and model revision in `paper/research_log.md` **before** unlocking or generating answers for the fresh `40`-question held-out test split.
