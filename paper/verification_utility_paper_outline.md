# Paper Outline — *When Does Verification Hurt? Evaluating Reliability and Utility in RAG over 3GPP Specifications*

1. **Introduction** — Tension between reliability (zero selective risk) and practical utility (useful coverage) in high-precision technical RAG.
2. **Related Work** — SummaC, VitaminC, MiniCheck, selective prediction, Telco-RAG / TSpec-LLM (see `verification_utility_related_work.md`).
3. **Technical RAG Pipeline** — Hybrid retrieval (Steps 02–07, BGE + Qdrant, Rel-17/18 corpus), `constrained_v3` grounded generation, extraction (`legacy_v2` vs `v3.0`).
4. **Benchmark Construction** — Fresh locked natural splits (`20` cal + `40` test, `67` gold claims) and controlled contrastive stress benchmark (`187` draft items, `89` pairs, `[PENDING HUMAN VERIFICATION]`).
5. **Verification Methods** — `E0`, `E1`, `E2`, `E5_v2`, `NLI_policy`, `NLI_recheck`, `V3_base`, `V3_full`, `V3_cal_C12`, `MiniCheck-Flan-T5-Large` (`[PENDING EXPERIMENT]`), and `STV_WARNING_ONLY` (`[PENDING EXPERIMENT]`).
6. **Experimental Methodology** — Frozen hashes, fail-closed gates, paired transitions, Clopper–Pearson bounds, cost-sensitive utility model.
7. **Natural RAG Results (Completed)** — `E0=75.0%` (`risk=9/40`), `E1=72.5%` (`risk=2/34`, `0.80 ms`), `E2=17.5%`, `E5_v2=15.0%`, `V3_cal_C12=15.0%` (`risk=0/9`, `1,661 ms`, `24/30` useful answers lost).
8. **Controlled Technical Verification** — `[PENDING EXPERIMENT]` (awaiting human verification of `187` draft items).
9. **Evidence Representation & Truncation Analysis** — Reconstructed token audit (`0` cap truncations; `7/70` legacy and `11/62` v3 >512 tokens). `G0`–`G3` model sweep `[PENDING EXPERIMENT]`.
10. **Cost-Sensitive Utility** — Equal-cost break-even prevalence: `E1 p*=8.33%` vs `V3_cal_C12 p*=44.23%` (model-based sensitivity caveat).
11. **Discussion** — When deterministic-first warning preserves utility better than NLI-gated abstention; document extraction equation loss (`TS 38.212`).
12. **Threats to Validity** — Small natural negative class (`n=4`), single-reviewer AI-assisted annotations, post-hoc study revision, TXT-flattened equations.
13. **Conclusion** — `[PENDING FINAL CONTROLLED RESULTS]`.
