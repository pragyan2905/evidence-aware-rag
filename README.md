# Evidence-Aware RAG

Evidence-aware claim verification, selective abstention, and verification-utility analysis for technical Retrieval-Augmented Generation (RAG) over 3GPP 5G NR specifications (Release 17 and Release 18).

- **Research Release Tag:** `research-v1.0` (annotated tag at frozen research commit `5ae25d5`)
- **Primary Branch:** `main` (fast-forwarded linearly from `v3-architecture` and `research-verification-utility`)
- **Original Application Baseline:** [`domain_adapted_rag`](https://github.com/pragyan2905/domain_adapted_rag) @ `25c220405dd8d77ac9ddaadb243042855da40eb2`

## Research Summary & Final Contribution

This repository investigates whether claim-level verification—comparing pretrained local NLI (`DeBERTa-v3-base-mnli-fever-anli`), a specialized grounding verifier (`MiniCheck-Flan-T5-Large`), deterministic technical checks (`E1`, `STV`), and combined attribute-aware pipelines (`E5_v2`, `V3_cal_C12`)—improves technical reliability over 3GPP specifications **without destroying useful answer coverage**.

Three locked experimental phases are preserved in full:

1. **Historical Held-Out Natural RAG Evaluation (`FTST-001`–`FTST-040`, `n=40`)** — branch `v3-architecture` (`a9ef957`), audited read-only in `research/utility_study/reports/historical_results_reconciliation.md`.
   - `E0 → E1` preserved `29/30` originally useful answers (`L(E0, E1) = 0.0333`) while lowering empirical selective risk from `9/40` to `2/34`.
   - `E0 → V3_cal_C12` lowered empirical selective risk to `0/12` (`CP95_ub` still wide due to small `n`), **but lost `24/30` originally useful answers** (`L(E0, V3_cal_C12) = 0.8000`).
2. **Locked Controlled Technical Verification Benchmark (`n=187` cases, `89` contrastive pairs, `21` dependency clusters)** — tag `research-v1.0` (`5ae25d5`), verified by single human reviewer with AI-assisted evidence auditing (`controlled_stress_canonical_verified.jsonl` SHA-256 `3480bd506be2e983036a0ce38ea3609dcdb97fbaf4d4d8a95d7648e04501be60`).
   - Final test split: **`n=92` cases (`80` meaningful paraphrases/mutations, `44` strict contrastive pairs, `11` independent clusters)**, evaluated offline with zero errors (`644` raw prediction traces).
3. **Supplementary Metadata-Aware Neural Comparison (`metadata_aware_v1_frozen`)** — prepends only authentic per-chunk `TS`, `release_version`, `clause_id`, and verbatim corpus-verified clause headings (no gold labels, mutation types, or `requested_release`). Original raw-evidence baselines are preserved intact.

## Final Controlled Test Results (`n=92`, `44` Pairs, `11` Clusters)

Strict technical fidelity with `5,000` dependency-cluster bootstrap 95% confidence intervals (full report: [`final_controlled_evaluation_report.md`](research/utility_study/reports/final_controlled_evaluation_report.md)):

| System | TP/FP/FN/TN | Bal Acc [95% CI] | Macro-F1 | Unsupp Rec | Supp Acc | Pairs (`n=44`) Micro / Macro | Mean Lat |
|---|---|---|---:|---:|---:|---|---:|
| `E1` (deterministic) | `2/6/42/42` | `0.4602` `[0.3810, 0.5531]` | `0.3566` | `0.0455` | `0.8750` | `2/44 (0.0455)` / `0.1111` | `0.72 ms` |
| `DeBERTa-MNLI` (raw) | `16/15/28/33` | `0.5256` `[0.4176, 0.6402]` | `0.5161` | `0.3636` | `0.6875` | `12/44 (0.2727)` / `0.3419` | `101.22 ms` |
| `DeBERTa-MNLI+meta` | `16/14/28/34` | `0.5360` `[0.4255, 0.6559]` | `0.5253` | `0.3636` | `0.7083` | `12/44 (0.2727)` / `0.3419` | `103.81 ms` |
| `MiniCheck-Flan-T5-Large` (raw) | `30/19/14/29` | `0.6430` `[0.5532, 0.7088]` | `0.6413` | `0.6818` | `0.6042` | `8/44 (0.1818)` / `0.2222` | `612.31 ms` |
| `MiniCheck-Flan-T5-Large+meta` | `29/13/15/35` | `0.6941` `[0.6218, 0.7415]` | `0.6944` | `0.6591` | `0.7292` | `12/44 (0.2727)` / `0.3333` | `717.87 ms` |
| `E5_v2` (frozen) | `40/33/4/15` | `0.6108` `[0.5235, 0.7154]` | `0.5658` | `0.9091` | `0.3125` | `11/44 (0.2500)` / `0.2901` | `133.04 ms` |
| `V3_cal_C12` (frozen) | `31/22/13/26` | `0.6231` `[0.5025, 0.7467]` | `0.6184` | `0.7045` | `0.5417` | `15/44 (0.3409)` / `0.4252` | `75.53 ms` |

- **`E1 + STV_WARNING_ONLY` (detection flags only, NOT automatic rejection):** On the `84` cases retained by `E1`, STV flagged `5/42` (`11.9%`) missed errors with `0/42` false warnings (`11.66 ms` total).
- **Ordinary logical entailment (`n=92`):** `MiniCheck+meta` (`0.6771`) > `MiniCheck` raw (`0.6427`) > `DeBERTa+meta` (`0.6333`) > `DeBERTa` raw (`0.6250`) > `E5_v2` (`0.6104`) > `V3_cal_C12` (`0.5854`) > `E1` (`0.4813`).

## Honest Limitations

- **No statistically significant pairwise win after correction:** None of the `7` Holm-Bonferroni adjusted paired McNemar tests reached `p < 0.05` (closest: `E1` vs `MiniCheck` raw `p = 0.040`, Holm `p = 0.280`). Improvements from metadata headers are positive directional trends on `11` clusters, not proven universal superiority.
- **Complementary blind spots:** `MiniCheck` (raw & `+meta`) caught `0/4` `modality_mismatch`, `0/4` `condition_omission`, and `0/1` `unit_mismatch`, whereas `E5_v2`/`V3_cal_C12` caught `100%` of `modality_mismatch` and `unit_mismatch`. Conversely, `MiniCheck` caught `100%` of `inequality_direction_mismatch` (`3/3`) and `range_boundary_mismatch` (`3/3`), where `DeBERTa` caught `0%`.
- **Over-rejection in frozen pipelines:** `E5_v2` rejected `71.4%` and `V3_cal_C12` rejected `50.0%` of unmodified (`none`) supported claims; `V3_cal_C12` still achieved the highest strict contrastive pair score (`15/44`, `0` reversed).
- **Annotation provenance & scope:** All `187` controlled cases and `89` pairs carry `single_human_reviewer_approval_with_ai_assisted_evidence_audit` provenance (not independent multi-annotator double coding). The controlled benchmark is derived from earlier 3GPP source clauses, not a new blind RAG generation evaluation.
- **Deferred work:** The `60`-variant `G0`–`G3` evidence-representation ablation (`dev_evidence_variants_g0_g3_draft.jsonl`) remains **deferred pending human review**.
- **Source corpus extraction & redistribution:** The `16` plain-text files in `existing_application/data/` are extracted research excerpts derived from publicly available ETSI/3GPP TS 38.x specifications (copyright © ETSI/3GPP; see `research/utility_study/reports/document_recovery_limitations.md`). Original DOCX/PDF binaries are not redistributed here. Some mathematical notation and procedural indentation were lost during text extraction.

## Repository Structure

```text
evidence-aware-rag/
├── existing_application/          # Retained baseline RAG backend & 16 TS 38.x TXT excerpts
├── research/
│   ├── data/                      # Natural benchmarks (dev/cal/test) & verified gold labels
│   ├── verification/              # Frozen v2 verification modules
│   ├── v3/                        # Frozen v3 verification modules & C12 policy
│   ├── evaluation/                # Metrics, paired bootstrap, McNemar tests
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
├── paper/                         # Research log (through LOG-55), protocol, BibTeX, outline
└── tests/                         # 134 research tests + 16 legacy app tests (150 total)
```

## Exact Reproduction Commands

All verification evaluations run **100% locally and offline** (zero paid APIs, zero model training).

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

# 4. Reproduce the locked 92-case test-split controlled evaluation (644 traces)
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
