# Evidence-Aware RAG: Technical Fidelity Verification for Versioned 3GPP Specifications

[![Research CI](https://github.com/pragyan2905/evidence-aware-rag/actions/workflows/research-ci.yml/badge.svg)](https://github.com/pragyan2905/evidence-aware-rag/actions/workflows/research-ci.yml)
[![Research Release](https://img.shields.io/badge/release-research--v1.0-0072B2)](https://github.com/pragyan2905/evidence-aware-rag/releases/tag/research-v1.0)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/research%20tests-134%20passed-009E73)](research/utility_study/results/test_results.txt)
[![Inference](https://img.shields.io/badge/inference-100%25%20local%20offline-56B4E9)](#7-computational-efficiency-and-practical-deployment)
[![Corpus](https://img.shields.io/badge/domain-3GPP%205G%20NR%20Rel--17%2F18-E69F00)](#5-controlled-benchmark-and-annotation-methodology)

**Evidence-Aware RAG** is a reproducible research framework for claim-level verification, technical attribute auditing, selective abstention, and verification-utility analysis in technical Retrieval-Augmented Generation (RAG) over versioned 3GPP 5G NR specifications (Release 17 and Release 18).

The project evaluates deterministic attribute-aware verifiers, pretrained local Natural Language Inference (`DeBERTa-v3-base-mnli-fever-anli`), specialized grounding verifiers (`MiniCheck-Flan-T5-Large`), and hybrid verification pipelines across both natural RAG generations and a locked, dual-labeled controlled verification benchmark—running entirely locally with zero paid API dependencies or model fine-tuning.

---

## 1. Research Motivation and Problem Statement

Standard RAG pipelines evaluate faithfulness primarily through generic lexical overlap or binary Natural Language Inference (NLI). In normative engineering standards such as 3GPP 5G NR, seemingly minor textual differences alter protocol conformance:

- **Numeric values, units, and boundaries:** confusing `9000 bytes` with `9000 bits`, weakening `<=` to `<`, or shifting an exclusive range boundary.
- **Normative modality and polarity:** strengthening a permissive clause (`may`) into a mandatory requirement (`shall`), or negating a required timer reset.
- **Conditional scope and procedural hierarchy:** dropping parent `1> ... 7>` nesting conditions, swapping `if` / `else` branches, or omitting exceptions.
- **Release-version attribution:** presenting a Release 18 procedure as applicable to Release 17, or treating legitimate cross-release evolution as a contradiction.

Conversely, overly aggressive verification introduces **verification-induced utility loss**—rejecting factually faithful answers and lowering practical coverage below acceptable operating thresholds. This project studies both sides of that trade-off: **error detection reliability** and **retained-answer utility**.

---

## 2. Key Technical and Research Contributions

1. **Multi-Layer Technical Fidelity Verification Framework (`V2` / `V3` / `STV`):** Isolated, frozen deterministic and hybrid verification pipelines covering entity–parameter–value binding, numeric/unit/inequality/range consistency, normative modality and negation, nested `1>`–`7>` conditional scope, and release-aware attribution, alongside a zero-rejection **Selective Technical Verification (`STV_WARNING_ONLY`)** warning layer.
2. **Dual-Target Evaluation Methodology:** Separates **strict technical fidelity** (exact normative reconstruction without modality weakening or scope narrowing) from **ordinary logical entailment** (logically supported weakenings and narrower cases), preventing conflation of technical precision errors with factual hallucinations.
3. **Locked Controlled Verification Benchmark (`n=187`, `89` Contrastive Pairs):** A hash-locked, leak-free 3GPP benchmark spanning `21` independent source-clause dependency clusters across `dev` (`45`), `calibration` (`50`), and `test` (`92`) splits, covering 12 controlled mutation types plus faithful paraphrases.
4. **Metadata-Aware Neural Baseline Protocol (`metadata_aware_v1_frozen`):** Demonstrates a clean, leak-free baseline that prepends authentic per-chunk specification numbers, release tags, and verbatim corpus-verified clause headings to grounding evidence—evaluated alongside untouched raw-evidence baselines.
5. **Reproducible Local Verification Infrastructure:** Unified verifier adapters (`E1`, `DeBERTa-MNLI`, `MiniCheck-Flan-T5-Large`, `E5_v2`, `V3_cal_C12`, plus `+meta` variants) validated against official reference implementations, pinned model revisions, cryptographic dataset manifests, paired cluster-bootstrap CIs, and 134 automated regression tests.

---

## 3. End-to-End System Architecture

```mermaid
flowchart LR
    Q["Technical Query (TS / Release)"] --> R["Hybrid Retrieval (Frozen 3GPP Corpus)"]
    R --> G["Cached RAG Generation (E0)"]
    G --> C["Atomic Claim Extraction & Evidence Mapping"]
    C --> D["Deterministic Checks (Attr, Num/Unit, Modality, Cond, Release)"]
    C --> N["Local Neural Verifiers (DeBERTa-MNLI / MiniCheck-Flan-T5-Large)"]
    M["Verified Chunk Metadata (metadata_aware_v1_frozen)"] -.-> N
    D --> F["Explainable Fusion & Selective Abstention (V2 / V3 / STV)"]
    N --> F
    F --> O["Retained Answer, Technical Warnings, or Abstention + Full Trace"]
```

All experimental configurations operate on **identical cached generations, retrieved evidence chunks, and leak-free verifier inputs** (no gold labels, mutation types, annotation notes, or parent `requested_release` exposed during inference). Every verification decision preserves component-level statuses, scores, evidence chunk IDs, token counts, truncation flags, and execution latency.

---

## 4. Domain-Specific Technical Fidelity Verification Framework

| Component | Module | Capability |
|---|---|---|
| **Entity–Parameter–Value Binding** | `research/verification/attribute_extractor.py` | Binds subjects, protocol parameters, timers, values, units, and conditions |
| **Numeric & Boundary Consistency** | `research/verification/numeric_consistency.py` | Exact unit conversions (`9000 bytes = 72000 bits`), dimension checks, `<`/`<=`/`>`/`>=`, ranges, extrema |
| **Normative Modality & Negation** | `research/verification/modality_verification.py` | Distinguishes `shall`, `should`, `may`, `can`, `shall not`, strengthening vs. weakening |
| **Conditional Scope** | `research/verification/condition_verification.py` | Handles `if`/`when`/`unless`/`except`, `else` branches, and 3GPP `1>`–`7>` procedural nesting |
| **Release-Aware Verification** | `research/verification/release_verification.py` | Separates same-release conflicts from legitimate Rel-17 ↔ Rel-18 specification evolution |
| **Local NLI & Grounding Adapters** | `research/utility_study/verifiers/` | Unified offline interfaces for `DeBERTa-MNLI`, official-protocol `MiniCheck-Flan-T5-Large`, and `+meta` wrappers |
| **Selective Technical Verification** | `research/utility_study/technical_warnings.py` | Emits typed technical warnings (`NUMERIC_VALUE_CONFLICT`, `UNIT_CONFLICT`, `MODALITY_STRENGTHENING`, etc.) without mutating `E1`-retained answers |

`MiniCheckVerifierAdapter` reproduces the official `Liyan06/MiniCheck` `flan-t5-large` inference protocol (`"predict: " + doc_chunk + tokenizer.eos_token + claim`, decoder start token `0`, logits at token IDs `[3, 209]`, NLTK Punkt sentence-aware 500-word chunking with `max` aggregation, pinned revision `96eafd01cee2d16cf81aaa2fb226b14f422a37b3`).

---

## 5. Controlled Benchmark and Annotation Methodology

The locked benchmark ([`controlled_stress_canonical_verified.jsonl`](research/utility_study/data/controlled_stress_canonical_verified.jsonl)) comprises **`187` claims**, **`89` matched contrastive pairs**, and **`21` independent source-clause dependency clusters** derived from 3GPP TS 38.212, 38.213, 38.214, 38.321, 38.322, 38.323, and 38.331:

| Split | Cases | Contrastive Pairs | Dependency Clusters | Primary Role |
|---|---:|---:|---:|---|
| `dev` | `45` | `27` | `4` | Engineering validation and diagnostics |
| `calibration` | `50` | `18` | `6` | Reserved calibration split |
| `test` | `92` | `44` | `11` | Locked final controlled evaluation (`80` meaningful cases) |
| **Total** | **`187`** | **`89`** | **`21`** | SHA-256 locked (`research-v1.0`) |

- **Dual-Label Taxonomy:**
  - *Strict technical fidelity:* `entailed` (`98`), `partially_supported` (`39`), `contradicted` (`25`), `not_stated` (`25`).
  - *Ordinary logical entailment:* `entailed` (`98`), `entailed_normative_weakening` (`16`), `entailed_narrower_case` (`4`), `partially_supported` (`19`), `contradicted` (`25`), `not_stated` (`25`).
- **Cryptographic Locking:** Pre-lock drafts are archived under `research/utility_study/data/archives/`. Locked SHA-256 digests: cases `3480bd50...e04501be60`, pairs `bb1e44d6...da43140` (full record in [`final_benchmark_lock_manifest.json`](research/utility_study/manifests/final_benchmark_lock_manifest.json)).
- **Clause-Heading Verification:** All `14` unique test-split `(TS, release, clause)` headings—including Q-010's `5.4.3.3 Reception of the MobilityFromNRCommand by the UE` in both Rel-17 and Rel-18—were extracted verbatim from the local corpus (`0` missing; [`verified_clause_headings.json`](research/utility_study/manifests/verified_clause_headings.json)).

---

## 6. Experimental Results and Key Empirical Findings

### 6.1 Locked Controlled Test Split (`n=92` Cases, `44` Pairs, `11` Clusters)

Evaluated offline with `5,000` dependency-cluster bootstrap 95% confidence intervals (`644` raw traces, `0` errors; full report: [`final_controlled_evaluation_report.md`](research/utility_study/reports/final_controlled_evaluation_report.md)):

| System | TP/FP/FN/TN (Strict) | Strict Bal Acc [95% CI] | Macro-F1 | Unsupp Rec | Supp Acc | Ordinary Bal Acc | Pairs (`n=44`) Micro / Macro | Pairwise Rank |
|---|---|---|---:|---:|---:|---:|---|---:|
| `E1` (deterministic) | `2/6/42/42` | `0.4602` `[0.3810, 0.5531]` | `0.3566` | `0.0455` | `0.8750` | `0.4813` | `2/44 (0.0455)` / `0.1111` | — |
| `DeBERTa-MNLI` (raw) | `16/15/28/33` | `0.5256` `[0.4176, 0.6402]` | `0.5161` | `0.3636` | `0.6875` | `0.6250` | `12/44 (0.2727)` / `0.3419` | `0.7500` |
| `DeBERTa-MNLI+meta` | `16/14/28/34` | `0.5360` `[0.4255, 0.6559]` | `0.5253` | `0.3636` | `0.7083` | `0.6333` | `12/44 (0.2727)` / `0.3419` | **`0.7955`** |
| `MiniCheck-Flan-T5-Large` (raw) | `30/19/14/29` | `0.6430` `[0.5532, 0.7088]` | `0.6413` | `0.6818` | `0.6042` | `0.6427` | `8/44 (0.1818)` / `0.2222` | `0.5682` |
| **`MiniCheck-Flan-T5-Large+meta`** | **`29/13/15/35`** | **`0.6941` `[0.6218, 0.7415]`** | **`0.6944`** | `0.6591` | `0.7292` | **`0.6771`** | `12/44 (0.2727)` / `0.3333` | `0.6364` |
| `E5_v2` (frozen) | `40/33/4/15` | `0.6108` `[0.5235, 0.7154]` | `0.5658` | **`0.9091`** | `0.3125` | `0.6104` | `11/44 (0.2500)` / `0.2901` | — |
| `V3_cal_C12` (frozen) | `31/22/13/26` | `0.6231` `[0.5025, 0.7467]` | `0.6184` | `0.7045` | `0.5417` | `0.5854` | **`15/44 (0.3409)` / `0.4252`** | — |

*(No Holm-Bonferroni adjusted paired test reaches `p < 0.05` on `n=92` across `11` clusters—exact pooled cluster-swap permutation tests yield `p = 0.2500` for `MiniCheck+meta` vs. `MiniCheck`, `p = 1.0000` for `DeBERTa+meta` vs. `DeBERTa`, `p = 0.1094` [`Holm p = 0.4375`] for `V3_cal_C12` vs. `E1` pairs, and `p = 0.6953` for `V3_cal_C12` vs. `MiniCheck+meta` pairs. Full exploratory analysis, `K_eff`, LOCO sensitivity, trivial baselines, and the blind second-annotator sheet are reported in [`supplementary_statistical_validation_report.md`](research/utility_study/reports/supplementary_statistical_validation_report.md).)*

### 6.2 Key Empirical Findings

- **Metadata-Aware Grounding Consistently Improves Both Neural Models:** Supplying authentic per-chunk `TS`, release, and clause-heading headers improved `MiniCheck-Flan-T5-Large` by **`+5.1 pp` strict balanced accuracy** (`0.6430 → 0.6941`), **`+12.5 pp` supported acceptance** (`0.6042 → 0.7292`), **`+0.062` AUPRC** (`0.6689 → 0.7305`), and `+4/44` contrastive pairs, and lifted `DeBERTa-MNLI` in AUROC (`0.6046 → 0.6515`) and pairwise ranking (`0.7500 → 0.7955`).
- **Frozen `V3_cal_C12` Achieves the Top Contrastive Pair Distinction:** `V3_cal_C12` distinguishes **`15/44` (`34.09%`, macro `0.4252`, `0` reversed pairs)**—ahead of `DeBERTa+meta` (`12/44`), `MiniCheck+meta` (`12/44`), `E5_v2` (`11/44`), and `E1` (`2/44`)—while operating at `9.5×` lower mean latency than `MiniCheck+meta`.
- **Strong Complementarity Across Error Categories:**
  - `E5_v2` and `V3_cal_C12` detect **`100%`** of `modality_mismatch` (`4/4`), `unit_mismatch` (`1/1`), `negation_mismatch` (`8/8`), and `numeric_mismatch` (`1/1`).
  - `MiniCheck` (raw & `+meta`) detects **`100%`** of `inequality_direction_mismatch` (`3/3`) and `range_boundary_mismatch` (`3/3`)—categories where `DeBERTa` detects `0%`—but misses `modality_mismatch` (`0/4`), `condition_omission` (`0/4`), and `unit_mismatch` (`0/1`).
- **Lightweight Warning-Only Layer (`E1 + STV_WARNING_ONLY`):** On the `84` claims retained by `E1`, `STV` flagged **`5/42` (`11.9%`)** missed strict errors with **`0/42` false warnings** in **`11.66 ms` total** (detection flags only, not automatic claim rejection).
- **Historical Natural Evaluation Context (`FTST-001`–`FTST-040`, `n=40`):** Preserved in full under [`historical_results_reconciliation.md`](research/utility_study/reports/historical_results_reconciliation.md), demonstrating the utility-risk trade-off between `E1` (`L(E0, E1) = 0.0333`, risk `2/34`) and `V3_cal_C12` (`L(E0, V3_cal_C12) = 0.8000`, risk `0/12`).

---

## 7. Computational Efficiency and Practical Deployment

All benchmarks execute locally on consumer Apple Silicon hardware (MacBook Air M4, 16 GB unified memory) with zero external inference APIs:

| System | Mean Verification Latency (per claim, `n=92` CPU) | Relative Cost vs. `E1` | Continuous Score (AUROC / AUPRC) |
|---|---:|---:|---:|
| `E1` (deterministic) | **`0.72 ms`** | `1×` | Binary |
| `V3_cal_C12` (frozen hybrid) | **`75.53 ms`** | `105×` | Hybrid policy |
| `DeBERTa-MNLI` (raw) | `101.22 ms` | `141×` | `0.6046` / `0.6008` |
| `DeBERTa-MNLI+meta` | `103.81 ms` | `144×` | `0.6515` / `0.6378` |
| `E5_v2` (frozen hybrid) | `133.04 ms` | `185×` | Hybrid policy |
| `MiniCheck-Flan-T5-Large` (raw) | `612.31 ms` | `850×` | `0.6728` / `0.6689` |
| `MiniCheck-Flan-T5-Large+meta` | `717.87 ms` | `997×` | **`0.7022` / `0.7305`** |

`STV_WARNING_ONLY` adds `11.66 ms` **total** across all `84` `E1`-retained claims (`0.14 ms/claim`). Both neural models run offline via Hugging Face cache (`HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1`) using pinned revisions.

---

## 8. Installation, Quick Start, and Reproduction

### Installation

```bash
git clone https://github.com/pragyan2905/evidence-aware-rag.git
cd evidence-aware-rag
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

# Required for MiniCheck sentence-aware chunking
python3 -c "import nltk; nltk.download('punkt'); nltk.download('punkt_tab')"
```

To run neural verifiers offline without downloading during evaluation, cache `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli` and `lytang/MiniCheck-Flan-T5-Large` once via Hugging Face Hub (`local_files_only=False`), then set `HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1`.

### Quick Start

```python
from research.utility_study.technical_warnings import check_claim_stv
from research.utility_study.verifiers.deberta_adapter import DeBERTaVerifierAdapter

claim = "The UE shall assume the same precoding is applied."
evidence = "The UE may assume the same precoding is applied."

# 1. Instant structured technical check (zero model download)
warnings = check_claim_stv("demo_1", claim, evidence, ["EV-1"], evidence_release="Rel-17")
print([w.warning_type.value for w in warnings])  # ['MODALITY_STRENGTHENING']

# 2. Local DeBERTa-MNLI verification (after caching)
nli = DeBERTaVerifierAdapter(local_files_only=True)
print(nli.verify("demo_1", claim, evidence, {"chunk_id": "EV-1"}).model_dump())
```

### Repository Structure

```text
evidence-aware-rag/
├── .github/workflows/             # Automated hash-integrity & regression test CI
├── LICENSE                        # MIT License for original code & harness
├── THIRD_PARTY_NOTICES.md         # 3GPP/ETSI & upstream model copyright notices
├── CITATION.cff                   # Machine-readable citation metadata
├── existing_application/          # Retained baseline RAG backend & 16 TS 38.x TXT excerpts
├── research/
│   ├── archives/                  # Organized intermediate annotation & review reports
│   ├── data/                      # Natural benchmarks (dev/cal/test) & verified gold labels
│   ├── verification/              # Frozen v2 verification modules
│   ├── v3/                        # Frozen v3 verification modules & C12 policy
│   ├── evaluation/                # Metrics, grouped bootstrap, McNemar tests
│   ├── experiments/               # Historical V2/V3 evaluation runners
│   ├── results/                   # Locked historical tables, raw traces, figures
│   └── utility_study/
│       ├── data/                  # Locked 187-case benchmark, 89 pairs, archives, dev variants
│       ├── manifests/             # Freeze manifest, lock manifest, metadata-aware config
│       ├── verifiers/             # Unified adapters (E1, DeBERTa, MiniCheck, V2, V3, +meta)
│       ├── experiments/           # Controlled eval, ablation, lock, audit, report scripts
│       ├── results/               # Final test JSON/traces, smoke tests, integrity checks
│       ├── reports/               # Reconciliation, final evaluation, limitation reports
│       └── figures/               # Publication-ready figures (fig1–fig10: PNG/PDF/SVG)
├── paper/                         # Research log (LOG-01–LOG-55), protocol, BibTeX, outline
└── tests/                         # 134 research regression tests + 16 legacy app tests
```

### Exact Offline Reproduction Commands

```bash
# 1. Verify frozen V2/V3/C12 integrity hashes
python3 -m research.utility_study.historical_audit

# 2. Run the research regression test suite (134 passed)
python3 -m pytest \
  tests/test_abstention.py tests/test_attribute_extractor.py tests/test_benchmark_schema.py \
  tests/test_calibration_and_runner.py tests/test_claim_extraction.py tests/test_combined_verifier.py \
  tests/test_condition_verification.py tests/test_deterministic_checks.py tests/test_eval_infrastructure.py \
  tests/test_evaluation_metrics.py tests/test_evidence_mapping.py tests/test_joint_coverage.py \
  tests/test_modality_verification.py tests/test_nli_verifier.py tests/test_numeric_consistency.py \
  tests/test_release_verification.py tests/test_utility_study.py tests/test_utility_export_regressions.py \
  tests/test_v3_architecture.py tests/test_v3_calibration_and_eval.py -q

# 3. Validate cached MiniCheck-Flan-T5-Large offline (pinned rev 96eafd01cee2d16cf81aaa2fb226b14f422a37b3, NLTK Punkt required)
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
python3 -m research.utility_study.experiments.run_model_smoke_tests

# 4. Reproduce the locked 92-case controlled test evaluation (644 traces)
python3 -m research.utility_study.experiments.run_controlled_evaluation \
  --dataset research/utility_study/data/controlled_stress_canonical_verified.jsonl \
  --pairs research/utility_study/data/contrastive_pair_mapping_verified.json \
  --split test \
  --verifiers E1,DeBERTa,MiniCheck,E5_v2,V3_cal_C12,DeBERTa_meta,MiniCheck_meta \
  --bootstrap-replicates 5000 \
  --seed 42 \
  --output research/utility_study/results/final_test_92_controlled_eval.json

# 5. Regenerate statistical tests, figures (fig8-fig10), and final report
python3 -m research.utility_study.experiments.generate_final_controlled_report
```

---

## 9. Scope and Documentation

This repository is scoped to reproducible verification evaluation over extracted 3GPP TS 38.x research excerpts (`existing_application/data/`, copyright © ETSI/3GPP; original DOCX/PDF binaries are not redistributed). Detailed failure taxonomies, Holm-Bonferroni statistical analyses, single-reviewer AI-assisted annotation provenance, corpus extraction characteristics, and planned evidence-representation ablations are documented in [`final_controlled_evaluation_report.md`](research/utility_study/reports/final_controlled_evaluation_report.md), [`historical_results_reconciliation.md`](research/utility_study/reports/historical_results_reconciliation.md), [`document_recovery_limitations.md`](research/utility_study/reports/document_recovery_limitations.md), and [`paper/research_log.md`](paper/research_log.md).

## 10. License, Citation & Provenance

- **License:** Original code and research harness are licensed under the [MIT License](LICENSE). Third-party 3GPP/ETSI technical specification excerpts and external pretrained models are governed by their respective terms in [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
- **Citation:** See [`CITATION.cff`](CITATION.cff) and [`paper/verification_utility_references.bib`](paper/verification_utility_references.bib).
- **Original application baseline:** [`domain_adapted_rag`](https://github.com/pragyan2905/domain_adapted_rag) @ `25c220405dd8d77ac9ddaadb243042855da40eb2`
- **Research release tag:** [`research-v1.0`](https://github.com/pragyan2905/evidence-aware-rag/releases/tag/research-v1.0) (`5ae25d5`)
