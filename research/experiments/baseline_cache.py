"""
Baseline Retrieval & Generation Caching Artifact Builder.

Runs fixed retrieval (Steps 02-07 with strict_local=True, optional HyDE off by default
for deterministic zero-API retrieval, and NO web fallback) and optionally Step 11 LLM
generation once over a BenchmarkItem JSONL file, caching the full outputs to JSONL.

All downstream verification experiments (E0-E3) consume this cached JSONL without
repeating retrieval or paid API calls.

Usage:
    # Retrieval-only smoke test (zero API keys needed):
    python3 -m research.experiments.baseline_cache \
        --questions research/data/questions/dev.jsonl \
        --out research/results/raw/e0_retrieval_only.jsonl \
        --qdrant-path ./qdrant_storage \
        --retrieval-only

    # Full baseline E0 generation cache (requires GEMINI_API_KEY in env/.env):
    python3 -m research.experiments.baseline_cache \
        --questions research/data/questions/benchmark.jsonl \
        --out research/results/raw/e0_generations.jsonl \
        --qdrant-path ./qdrant_storage
"""

import argparse
import json
import os
import sys
import time
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BACKEND_DIR = os.path.join(REPO_ROOT, "existing_application")
sys.path.insert(0, REPO_ROOT)
sys.path.insert(0, BACKEND_DIR)

from core.schemas import QueryContext, RetrievedChunk
from research.data.benchmark_schema import BenchmarkItem, load_benchmark_jsonl


class CachedGenerationRecord(BaseModel):
    """Fixed retrieval + generation artifact reused across E0-E3 experiments."""

    question_id: str
    question: str
    split: str
    category: str
    selected_evidence: List[RetrievedChunk] = Field(default_factory=list)
    generated_answer: str = ""
    citations: List[str] = Field(default_factory=list)
    answered_from_general_knowledge: bool = False
    is_abstained_in_e0: bool = False
    retrieval_latency_ms: float = 0.0
    generation_latency_ms: float = 0.0
    generator_model: str = ""
    retrieval_config: Dict[str, Any] = Field(default_factory=dict)


def save_cached_generations_jsonl(records: List[CachedGenerationRecord], path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for rec in records:
            f.write(json.dumps(rec.model_dump(mode="json")) + "\n")


def load_cached_generations_jsonl(path: str) -> List[CachedGenerationRecord]:
    records: List[CachedGenerationRecord] = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            stripped = line.strip()
            if stripped:
                records.append(CachedGenerationRecord.model_validate_json(stripped))
    return records


def run_retrieval_and_optional_generation(
    items: List[BenchmarkItem],
    qdrant_path: Optional[str] = "./qdrant_storage",
    retrieval_only: bool = False,
    enable_hyde: bool = False,
    top_k: int = 5,
    max_context_tokens: int = 4000,
) -> List[CachedGenerationRecord]:
    from dotenv import load_dotenv
    from pipeline import (
        step02_representation,
        step03_retrieval,
        step04_fusion,
        step05_filtering,
        step06_reranking,
        step07_selection,
        step11_generation,
    )
    from services.embed_bge import BGEEmbedder
    from services.qdrant_client import QdrantStore
    from services.rerank_bge import BGEReranker

    load_dotenv(os.path.join(REPO_ROOT, ".env"))
    # Avoid Hugging Face Hub HTTP HEAD retry stalls (~23s per model) during local-only retrieval
    os.environ.setdefault("HF_HUB_OFFLINE", "1")
    os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")

    generator = None
    gen_model_name = "retrieval_only"
    if not retrieval_only:
        from services.llm_gemini import GeminiGenerator

        api_key = os.environ.get("GEMINI_API_KEY", "").strip()
        if not api_key:
            raise RuntimeError(
                "GEMINI_API_KEY is required when retrieval_only=False. "
                "Set it in .env or pass --retrieval-only."
            )
        generator = GeminiGenerator(api_key=api_key)
        gen_model_name = generator.model_name

    embedder = BGEEmbedder(use_fp16=True, strict_local=True)
    reranker = BGEReranker(use_fp16=True, strict_local=True)
    qdrant = QdrantStore(path=qdrant_path)

    records: List[CachedGenerationRecord] = []
    try:
        for idx, item in enumerate(items, start=1):
            ctx = QueryContext(original_query=item.question)
            t_ret0 = time.perf_counter()
            ctx = step02_representation.execute(ctx, embedder, generator=generator, enable_hyde=enable_hyde)
            ctx = step03_retrieval.execute(ctx, qdrant)
            ctx = step04_fusion.execute(ctx)
            ctx = step05_filtering.execute(ctx)
            ctx = step06_reranking.execute(ctx, reranker)
            ctx = step07_selection.execute(ctx, top_k=top_k, max_context_tokens=max_context_tokens)
            ret_ms = round((time.perf_counter() - t_ret0) * 1000.0, 3)

            gen_ms = 0.0
            if not retrieval_only and generator is not None:
                t_gen0 = time.perf_counter()
                ctx = step11_generation.execute(ctx, generator)
                gen_ms = round((time.perf_counter() - t_gen0) * 1000.0, 3)

            records.append(
                CachedGenerationRecord(
                    question_id=item.question_id,
                    question=item.question,
                    split=item.split.value,
                    category=item.category.value,
                    selected_evidence=ctx.selected_evidence,
                    generated_answer=ctx.final_answer or "",
                    citations=ctx.citations,
                    answered_from_general_knowledge=ctx.guardrails.answered_from_general_knowledge,
                    is_abstained_in_e0=ctx.is_abstained,
                    retrieval_latency_ms=ret_ms,
                    generation_latency_ms=gen_ms,
                    generator_model=gen_model_name,
                    retrieval_config={
                        "enable_hyde": enable_hyde,
                        "top_k": top_k,
                        "max_context_tokens": max_context_tokens,
                        "web_fallback": False,
                    },
                )
            )
            print(
                f"[{idx}/{len(items)}] {item.question_id}: "
                f"{len(ctx.selected_evidence)} chunks in {ret_ms:.1f} ms"
            )
    finally:
        qdrant.close()

    return records


def main() -> None:
    parser = argparse.ArgumentParser(description="Cache fixed retrieval and E0 generations to JSONL.")
    parser.add_argument("--questions", required=True, help="Input BenchmarkItem JSONL.")
    parser.add_argument("--out", required=True, help="Output CachedGenerationRecord JSONL.")
    parser.add_argument("--qdrant-path", default="./qdrant_storage")
    parser.add_argument("--retrieval-only", action="store_true")
    parser.add_argument("--enable-hyde", action="store_true")
    parser.add_argument("--top-k", type=int, default=5)
    parser.add_argument("--max-context-tokens", type=int, default=4000)
    args = parser.parse_args()

    items = load_benchmark_jsonl(args.questions)
    records = run_retrieval_and_optional_generation(
        items=items,
        qdrant_path=args.qdrant_path,
        retrieval_only=args.retrieval_only,
        enable_hyde=args.enable_hyde,
        top_k=args.top_k,
        max_context_tokens=args.max_context_tokens,
    )
    save_cached_generations_jsonl(records, args.out)
    print(f"Saved {len(records)} cached records to {args.out}")


if __name__ == "__main__":
    main()
