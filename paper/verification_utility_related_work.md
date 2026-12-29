# Related Work: Reliability & Utility of Verification in Technical RAG

This focused review situates *When Does Verification Hurt? Evaluating Reliability and Utility in Retrieval-Augmented Generation over 3GPP Specifications* within peer-reviewed NLP, IR, and telecom-LLM research.

## 1. NLI-Based Faithfulness Verification & Failure Modes
- **SummaC (Laban et al., 2022, TACL):** Demonstrated that document-level NLI fails when premises exceed sentence-level distributions, motivating sentence-level chunking and aggregation (`SummaCZS`, `SummaCConv`). Our empirical finding on 3GPP specs extends this observation to procedural clauses, ASN.1 notation, and nested conditional hierarchies.
- **VitaminC (Schuster et al., 2021, NAACL):** Introduced contrastive fact-verification pairs isolating minimal factual edits against evidence revisions—motivating our contrastive supported–mutated pair representation in Part E.
- **MiniCheck (Tang et al., 2024, EMNLP):** Showed compact specialized grounding models (`~770M` Flan-T5-Large) outperform zero-shot MNLI cross-encoders and approach frontier LLM-as-a-judge accuracy at a fraction of the compute cost.
- **Verify with Caution / Metric Pitfalls:** Recent analyses of automated factuality metrics highlight that imperfect verifiers suffer high false-rejection rates under domain shift and low base rates of hallucinations, degrading downstream utility when used as hard gates.

## 2. Selective Prediction, Abstention & Risk Control
- Classical selective classification and conformal risk control theory formalize the trade-off between **risk** and **coverage**. Our cost-sensitive break-even analysis (`ΔU = p·r·C_e − (1−p)·f·C_r`, `p* = f·C_r / (r·C_e + f·C_r)`) provides an interpretable bridge showing why a high-FRR verifier (`V3_cal_C12`: `f = 46/58`) only adds value above `p* = 44.2%` at equal error costs.

## 3. 3GPP & Technical Standards RAG
- **TSpec-LLM (Nikbakht et al., 2024)**, **Telco-RAG (Borràs et al., 2024)**, and **DeepSpecs / 5G expert QA** focus primarily on retrieval accuracy, dataset curation, and answer generation quality across 3GPP Releases 15–18. Comparatively little empirical work isolates **post-generation verification-induced utility loss**, **neutral collapse**, or **release-qualified attribution** on versioned standards.

## 4. Document Structure & Table/Math Extraction
- 3GPP specifications rely heavily on nested numbered procedures (`1>`–`7>`), tables, ASN.1 blocks, and OMML equations. Naive text flattening drops equations (as observed in `TS 38.212 cl.6.2.1` and `cl.6.3.1.2.1`), turning valid numerical verification into `unknown` or false rejection.
