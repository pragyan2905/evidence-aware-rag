# Literature Review

This review organizes prior work around the seven dimensions of our research question, verifying each cited work's authors, venue, year, and scope.

---

## 1. Retrieval-Augmented Generation
Lewis et al. [1] introduced Retrieval-Augmented Generation (RAG), coupling a parametric sequence-to-sequence generator with a non-parametric dense retrieval index so knowledge can be updated without retraining model weights. Karpukhin et al. [2] showed with Dense Passage Retrieval (DPR) that retrieval quality is often the primary bottleneck in open-domain QA, while Izacard and Grave [3] demonstrated with Fusion-in-Decoder that aggregating multiple retrieved passages improves multi-fact synthesis. For hybrid lexical-semantic matching, Xiao et al. [4] released the open-weight BGE family (`BGE-M3`), unifying 1,024-dimensional dense embeddings, learned sparse lexical weights, and cross-encoder reranking (`bge-reranker-v2-m3`) within an 8,192-token window. However, standard retrieval pipelines assume passages are self-contained units and provide no post-generation claim verification.

## 2. Factuality and Atomic Claim Evaluation
Evaluating paragraph-level answers as single binary judgments hides partial hallucinations. Min et al. [5] introduced **FActScore**, decomposing long-form generations into atomic facts and measuring factual precision as the fraction of atomic facts supported by a knowledge source. Song et al. [6] extended this paradigm with **VeriScore**, distinguishing verifiable factual claims from non-verifiable prose in long-form outputs. Chiang and Lee [7] (**Merging Facts, Crafting Fallacies**) further showed that aggregating individually plausible facts across retrieved passages can introduce subtle contradictions when combined into a single long-form answer. While FActScore and VeriScore rely on LLM-based decomposition and verification, our setting prioritizes zero-API, reproducible local decomposition (`RuleBasedClaimExtractor`) and strict per-claim citation binding.

## 3. Evidence Attribution and NLI-Based Verification
Natural Language Inference (NLI) models classify whether a premise (retrieved evidence) *entails*, *contradicts*, or is *neutral* with respect to a hypothesis (generated claim). Williams et al. [8] established **MNLI** as a broad-coverage multi-genre benchmark for textual entailment. Building on MNLI, FEVER, and ANLI, Laurer et al. [9] showed that DeBERTa-v3 NLI models generalize effectively to zero-shot and low-resource classification without task-specific fine-tuning. In RAG faithfulness, Wu et al. [10] proposed **Synchronous Faithfulness Monitoring** to detect unfaithful spans during generation and intervene via abstention or correction. Unlike LLM-as-a-judge monitoring—which risks correlated generator-judge failures—we pair a lightweight local DeBERTa-v3 NLI verifier with deterministic domain checks.

## 4. Confidence Estimation and Calibration
A reliable system must distinguish surface retrieval similarity from true answer correctness. Geng et al. [11] surveyed confidence estimation and calibration in LLMs, reporting that models are systematically overconfident and that verbalized or heuristic confidence scores correlate poorly with factual correctness. Huang et al. [12] analyzed calibration specifically for long-form multi-claim generations, showing that paragraph-level confidence aggregates hide claim-level errors. Accordingly, we explicitly avoid reporting heuristic reranker sigmoids or raw NLI softmax outputs as calibrated probabilities, and separate any optional post-hoc `LogisticRegression` calibration (fit strictly on a held-out calibration split) from verification accuracy.

## 5. Selective Prediction and Abstention
Selective prediction formalizes the trade-off between *answer coverage* (fraction of queries answered) and *selective risk* (error rate conditioned on answering). Geifman and El-Yaniv [13] established selective classification for neural networks via risk-coverage curves and rejection thresholds. In RAG, Chen et al. [14] proposed counterfactual prompting to estimate how strongly an answer depends on retrieved evidence and abstain when support is weak. Our Component E implements transparent, rule-based selective answering (`ANSWER`, `PARTIAL_ANSWER`, `ABSTAIN`) driven by claim-level NLI and deterministic failures rather than opaque model-generated confidence.

## 6. RAG Evaluation in Technical Domains
Automated RAG evaluation frameworks include **RAGAS** (Es et al. [15]), which scores faithfulness, answer relevance, and context relevance without ground-truth references, and **ARES** (Saad-Falcon et al. [16]), which calibrates lightweight judges via prediction-powered inference against small human-labeled validation sets to compute confidence intervals. Yu et al. [17] surveyed RAG evaluation dimensions, highlighting persistent gaps in fine-grained attribution, unanswerable query handling, and multi-document conflicts.

In the 3GPP telecommunications domain, the closest prior work is **Chat3GPP** (Huang et al. [18]), an open-source RAG framework using structure-aware 3GPP chunking, hybrid retrieval, and reranking without generator fine-tuning. Chat3GPP demonstrates that retrieval structure dominates answer accuracy on 3GPP specs, but evaluates offline QA accuracy without post-generation claim verification, deterministic parameter-value binding, cross-release conflict detection, or selective abstention.

## 7. Research Gap and Proposed Contribution
| Work | Domain / Focus | Claim-Level Attribution | Local NLI Verification | Deterministic Param / Release Checks | Selective Abstention | Dual-Release 3GPP Corpus |
|---|---|---|---|---|---|---|
| FActScore [5] / VeriScore [6] | Open-domain long-form | Yes (LLM) | No (LLM / search) | No | No | No |
| Synchronous Faithfulness [10] | General RAG | Sentence-level | Model-based | No | Yes | No |
| Risk-Controlled RAG [14] | General RAG | No (query-level) | No | No | Yes | No |
| Chat3GPP [18] | 3GPP specs | No | No | No | No | No |
| **This Work (`evidence-aware-rag`)** | **3GPP Rel-17 + Rel-18** | **Yes (deterministic + citation-bound)** | **Yes (local DeBERTa-v3)** | **Yes (unit, entity-binding, release)** | **Yes (answer / partial / abstain)** | **Yes (16 specs)** |

**Gap addressed:** Technical standards require exact numeric units, strict parameter-to-value attribution, and release-specific consistency across revisions. General NLI models alone suffer from domain confusion (e.g., classifying unrelated timer facts as contradictions and missing unit conversions), while deterministic regex checks alone cannot detect semantic negation or contradiction across passages. Combining local NLI with deterministic technical attribute checks and selective abstention provides a reproducible, zero-API-cost verification layer evaluated against Chat3GPP-style retrieval baselines.

---

## Verified References
- **[1]** P. Lewis et al., "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks," *Advances in Neural Information Processing Systems (NeurIPS)*, vol. 33, pp. 9459–9474, 2020.
- **[2]** V. Karpukhin et al., "Dense Passage Retrieval for Open-Domain Question Answering," *Proc. EMNLP*, pp. 6769–6781, 2020.
- **[3]** G. Izacard and E. Grave, "Leveraging Passage Retrieval with Generative Models for Open Domain Question Answering," *Proc. EACL*, pp. 874–880, 2021.
- **[4]** S. Xiao, Z. Liu, P. Zhang, and N. Muennighoff, "C-Pack: Packaged Resources To Advance General Chinese Embedding," *arXiv:2309.07597*, 2023.
- **[5]** S. Min, K. Krishna, X. Lyu, M. Lewis, W.-t. Yih, P. W. Koh, M. Iyyer, L. Zettlemoyer, and H. Hajishirzi, "FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation," *Proc. EMNLP*, 2023.
- **[6]** Y. Song, Y. Kim, and M. Iyyer, "VeriScore: Evaluating the Factuality of Verifiable Claims in Long-form Text Generation," *Findings of the ACL: EMNLP*, 2024.
- **[7]** C.-H. Chiang and H.-y. Lee, "Merging Facts, Crafting Fallacies: Evaluating the Contradictory Nature of Aggregated Factual Claims in Long-Form Generations," *Findings of the ACL*, 2024.
- **[8]** A. Williams, N. Nangia, and S. R. Bowman, "A Broad-Coverage Challenge Corpus for Sentence Understanding through Inference," *Proc. NAACL-HLT*, 2018.
- **[9]** M. Laurer, W. van Atteveldt, A. Casas, and K. Welbers, "Less Annotating, More Classifying: Addressing the Data Scarcity Issue of Supervised Machine Learning with Deep Transfer Learning and BERT-NLI," *Political Analysis*, vol. 32, no. 1, 2024 (early online 2023).
- **[10]** D. Wu, J.-C. Gu, F. Yin, N. Peng, and K.-W. Chang, "Synchronous Faithfulness Monitoring for Trustworthy Retrieval-Augmented Generation," *Proc. EMNLP*, pp. 9390–9406, 2024.
- **[11]** J. Geng, F. Cai, Y. Wang, H. Koeppl, P. Nakov, and I. Gurevych, "A Survey of Confidence Estimation and Calibration in Large Language Models," *Proc. NAACL-HLT*, pp. 6577–6595, 2024.
- **[12]** Y. Huang, Y. Liu, R. Thirukovalluru, A. Cohan, and B. Dhingra, "Calibrating Long-form Generations From Large Language Models," *Findings of EMNLP*, pp. 13441–13460, 2024.
- **[13]** Y. Geifman and R. El-Yaniv, "Selective Classification for Deep Neural Networks," *Advances in Neural Information Processing Systems (NIPS)*, 2017.
- **[14]** L. Chen, R. Zhang, J. Guo, Y. Fan, and X. Cheng, "Controlling Risk of Retrieval-Augmented Generation: A Counterfactual Prompting Framework," *Findings of EMNLP*, pp. 2380–2393, 2024.
- **[15]** S. Es, J. James, L. Espinosa Anke, and S. Schockaert, "RAGAS: Automated Evaluation of Retrieval Augmented Generation," *Proc. EACL: System Demonstrations*, 2024 (arXiv:2309.15217, 2023).
- **[16]** J. Saad-Falcon, O. Khattab, C. Potts, and M. Zaharia, "ARES: An Automated Evaluation Framework for Retrieval-Augmented Generation Systems," *Proc. NAACL-HLT*, pp. 338–354, 2024.
- **[17]** H. Yu, A.-R. Gan, K. Zhang, S.-W. Tong, Q. Liu, and Z.-F. Liu, "Evaluation of Retrieval-Augmented Generation: A Survey," *arXiv preprint*, 2024.
- **[18]** L. Huang, M. Zhao, L. Xiao, X. Zhang, and J. Hu, "Chat3GPP: An Open-Source Retrieval-Augmented Generation Framework for 3GPP Documents," *Proc. IEEE ICC Workshops*, 2025.
