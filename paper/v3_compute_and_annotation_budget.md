# Verifier v3 Compute, Memory & Human Annotation Budget (M4 16 GB, Free-Tier Only)

> Designed strictly for **Apple Silicon M4 (16 GB unified memory)**, offline local inference (`MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli`, BGE-M3, BGE reranker), and Gemini free-tier (`12 RPM` pacing). **Zero paid API spend.**

## 1. Local Compute & Memory Estimates (Observed Baselines → v3 Projections)

| Stage | Observed v2 (`n=30`, `126` claims) | Projected `V3_full` (`n=80`, `~340` claims) | Peak Memory |
|---|---:|---:|---:|
| Offline retrieval (BGE-M3 + reranker, `top_k=5`) | `7m45s` (`15.1 s/q`) | `~20 min` | `~2.4 GB` |
| Frozen `E0` generation (`gemini-3.5-flash-lite`, `12 RPM`) | `5m18s` (`~3.3 s/q` + pacing) | `~18–25 min` (free tier) | negligible |
| Local DeBERTa NLI load + warmup | `1.8 s` | `1.8 s` | `~1.8–2.2 GB` RSS |
| Deterministic checks (B1/B2/B3/B6) | `~57 ms/q` (`1.7 s` total) | `~5–8 s` total | negligible |
| First-pass scoped NLI (`E4`) | `2.14 s/q` (`64.3 s`) | `~3 min` | `~1.8–2.2 GB` RSS |
| Second-pass B4 fallback (`~25–35%` of claims, `<=4` windows) | `—` | `~1.5–2.5 min` | `~1.9–2.3 GB` RSS |
| Risk-coverage + 10k grouped bootstrap + plots | `<10 s` | `<20 s` | `<0.5 GB` |

*Hardware verdict:* Entire `V3_full` ablation suite (`8` configs sharing cached NLI/evidence) runs comfortably in **`~15–25 minutes` offline** with **`< 2.5 GB` peak RSS** (plenty of headroom inside 16 GB unified memory).

## 2. Human Annotation Budget (Single Reviewer + Optional 2nd Annotator)

| Task | Minimum Benchmark (`60` fresh Qs) | Preferred Benchmark (`120` fresh Qs) |
|---|---:|---:|
| Source-clause selection & gold QA drafting | `~6–8 hrs` | `~12–16 hrs` |
| Verbatim evidence & attribute verification (`100%` manual) | `~4–6 hrs` | `~8–12 hrs` |
| Blind generated-claim audit (`~4.2` claims/Q ≈ `250` / `500` claims) | `~4–5 hrs` | `~8–10 hrs` |
| Joint gold-claim coverage mapping | `~1.5 hrs` | `~3 hrs` |
| Controlled stress-test review (`188` draft items, one-time) | `~3–4 hrs` | `~3–4 hrs` |
| Optional 2nd annotator overlap (`30%` for Cohen's κ) | `~2.5 hrs` | `~5 hrs` |
| **Total effort** | **`~19–24 hrs`** *(~3–4 days)* | **`~39–50 hrs`** *(~1–1.5 weeks)* |

## 3. Financial Cost
- **LLM API (`gemini-3.5-flash-lite` free tier, `15 RPM`):** **`$0.00`** *(rate-limited; split into daily batches if RPD cap is approached)*.
- **Local embeddings, reranking, NLI:** **`$0.00`** *(already cached offline)*.
- **Cloud GPUs:** **`$0.00`** *(not required)*.
