# Reproducible Command Runbook

```bash
# 1. Verify frozen hashes & manifest
python3 -m research.utility_study.historical_audit

# 2. Reproduce historical audit, utility transitions, and false-rejection taxonomy
python3 -m research.utility_study.experiments.audit_historical_results

# 3. Reconstruct NLI token/truncation audit & dev evidence variants (G0-G3)
python3 -m research.utility_study.experiments.audit_nli_inputs
python3 -m research.utility_study.experiments.prepare_evidence_variants

# 4. Reconcile controlled stress benchmark & blind review package
python3 -m research.utility_study.experiments.prepare_stress_benchmark

# 5. Compute claim-level & answer-level cost sensitivity
python3 -m research.utility_study.experiments.run_cost_analysis

# 6. Run smoke tests, dev STV diagnostics, and document extraction audit
python3 -m research.utility_study.experiments.run_model_smoke_tests
python3 -m research.utility_study.experiments.run_development_diagnostics
python3 -m research.utility_study.experiments.audit_document_extraction

# 7. Generate all 7 publication figures (PNG + PDF + SVG)
python3 -m research.utility_study.experiments.generate_reports

# 8. Run full research test suite
python3 -m pytest tests/ -q

# 9. (Later, with internet access) Cache MiniCheck weights once
python3 -c "from research.utility_study.verifiers.minicheck_adapter import MiniCheckVerifierAdapter; m=MiniCheckVerifierAdapter(local_files_only=False); m.load()"

# 10. (Later, ONLY after human verification of 187 items) Run fail-closed controlled eval
python3 -m research.utility_study.experiments.run_controlled_evaluation --dataset <verified.jsonl> --split test --output <out.json>
```
