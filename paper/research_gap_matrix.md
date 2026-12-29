# Research Gap Matrix

| Dimension | SummaC (2022) | VitaminC (2021) | MiniCheck (2024) | Telco-RAG / TSpec-LLM (2024) | This Study (Current Status) |
|---|---|---|---|---|---|
| Multi-release technical specs (3GPP Rel-17/18) | No | No | No | Yes (mostly QA/retrieval) | **Completed** (`n=40` held-out + `n=20` cal) |
| Verification-induced utility loss `L(B,V)` | Partial | No | No | No | **Completed** (`E0→E1/E2/E5_v2/V3`) |
| NLI neutral collapse & truncation audit | Yes (news) | No | Partial | No | **Completed** (reconstructed tokens, 0% cap truncation) |
| Cost-sensitive break-even analysis | No | No | No | No | **Completed** (`E1 p*=8.3%`, `C12 p*=44.2%`) |
| Contrastive technical mutation benchmark | No | General wiki | No | No | **Draft prepared** (`187` items, `89` pairs, pending human verification) |
| Specialized grounding model (`MiniCheck`) | No | No | Yes | No | **Adapter ready** (pending online weight caching & verified benchmark run) |
| Selective Technical Warning (`STV_WARNING_ONLY`) | No | No | No | No | **Implemented & unit-tested** (pending verified stress evaluation) |

*Note:* We explicitly avoid claiming "first-ever." Established components (NLI cross-encoders, paired bootstrap, McNemar, Clopper–Pearson, VitaminC-style contrastive pairs) are reused transparently.
