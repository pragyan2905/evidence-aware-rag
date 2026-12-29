# Implementation Status & Remaining Human Tasks

## Completed (P0, P1, P2)
- Freeze manifest & integrity checker (`historical_freeze_manifest.json`)
- Historical results reconciliation, `L(B,V)` 2×2 transitions, `E0→E1` reconciliation, `V3_cal_C12` false-rejection taxonomy, recheck analysis, semantic abstention review
- NLI token/truncation audit (`truncation_report.csv`, `nli_input_audit.md`) & `G0`–`G3` dev evidence variants
- Controlled benchmark reconciliation (`187` items, `89` pairs) & blind human annotation package/CSV
- Unified verifier adapters (`E1`, `DeBERTa-MNLI`, `E5_v2`, `V3_cal_C12`, `MiniCheck-Flan-T5-Large`) & local smoke tests
- Selective Technical Verification (`STV_WARNING_ONLY` + `STV_CONFIRMED_CONFLICT_FILTER`) + dev diagnostics (`45/45` invariance)
- Claim-level & answer-level cost sensitivity + break-even tables
- Document extraction audit (`16` TXT files, `0` local DOCX/PDF, `1,326` stripped-math hints)
- Related work, verified BibTeX, research-gap matrix, post-hoc protocol, paper outline
- `7` publication-quality figures (`PNG` + `PDF` + `SVG`)
- Comprehensive unit tests (`tests/test_utility_study.py`)

## Remaining Human Tasks
1. **Review & approve the `187`-item controlled benchmark** using `verification_utility_annotation_review.zip` (`stress_benchmark_annotation_package.md` + `stress_benchmark_review.csv`).
2. **Confirm semantic vs. structural abstention labels** on `FTST-001`–`FTST-006` (`semantic_abstention_review.md`).
3. **Cache `lytang/MiniCheck-Flan-T5-Large` once online** (one command in `command_runbook.md`), then run the verified controlled benchmark (`run_controlled_evaluation.py`) and `G0`–`G3` evidence ablation (`run_evidence_ablation.py`).
4. *(Optional)* Download exact ETSI DOCX editions (`TS 38.212 V17.13.0`, etc.) if pursuing structure-preserving OMML equation recovery.
