from typing import Optional, Set
from core.schemas import QueryContext
from core.tracer import trace_step

# With RRF k=60 and top-20 lists per retriever, the lowest possible score is 1/80 = 0.0125.
# 0.013 prunes single-list tail hits (ranks 17-20) while keeping all dual-list matches (>= 0.025).
MIN_FUSION_SCORE = 0.013
MAX_CANDIDATES = 25


def execute(
    context: QueryContext,
    min_fusion_score: float = MIN_FUSION_SCORE,
    max_candidates: Optional[int] = MAX_CANDIDATES,
) -> QueryContext:
    """
    Step 5: Filtering and Deduplication
    1. Deduplicates by chunk_id.
    2. Prunes candidates below min_fusion_score.
    3. Caps surviving candidates at max_candidates before cross-encoder reranking.
    """
    input_count = len(context.fused_candidates)

    with trace_step(context, "Step 05: Filtering", input_count=input_count) as t:
        seen_ids: Set[str] = set()
        duplicate_count = 0
        pruned_score_count = 0
        pruned_cap_count = 0

        for chunk in context.fused_candidates:
            cid = chunk.metadata.chunk_id
            if cid in seen_ids:
                duplicate_count += 1
                continue
            seen_ids.add(cid)

            if chunk.score < min_fusion_score:
                pruned_score_count += 1
                continue

            if max_candidates is not None and len(context.filtered_candidates) >= max_candidates:
                pruned_cap_count += 1
                continue

            context.filtered_candidates.append(chunk)

        t["output_count"] = len(context.filtered_candidates)
        t["extra"] = {
            "min_fusion_score": min_fusion_score,
            "max_candidates": max_candidates,
            "duplicates_removed": duplicate_count,
            "pruned_by_score": pruned_score_count,
            "pruned_by_cap": pruned_cap_count,
        }

    return context
