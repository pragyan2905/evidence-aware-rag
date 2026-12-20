import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), "existing_application"))

from core.schemas import ChunkMetadata, QueryContext, RetrievedChunk, SourceType
from pipeline import step05_filtering


def _make_chunk(chunk_id: str, score: float) -> RetrievedChunk:
    meta = ChunkMetadata(
        chunk_id=chunk_id,
        ts_number="38.331",
        series="38-series",
        release_version="Rel-17",
        clause_id="5.3.3",
        clause_title="RRC connection establishment",
        breadcrumb="5.3 > 5.3.3",
        token_count=100,
        source_type=SourceType.CORPUS,
    )
    return RetrievedChunk(text="sample", metadata=meta, score=score)


def test_prunes_tail_rrf_scores_and_duplicates():
    ctx = QueryContext(
        original_query="test",
        fused_candidates=[
            _make_chunk("c1", 1 / 61 + 1 / 61),  # rank 1 both
            _make_chunk("c1", 1 / 61 + 1 / 61),  # duplicate
            _make_chunk("c2", 1 / 65),           # single-list rank 5 (~0.0154)
            _make_chunk("c3", 1 / 80),           # single-list rank 20 (0.0125) -> pruned
        ],
    )
    ctx = step05_filtering.execute(ctx)
    ids = [c.metadata.chunk_id for c in ctx.filtered_candidates]

    assert ids == ["c1", "c2"]
    trace = ctx.pipeline_trace.steps[-1]
    assert trace.metadata["pruned_by_score"] == 1
    assert trace.metadata["duplicates_removed"] == 1


def test_enforces_max_candidates_cap():
    ctx = QueryContext(
        original_query="test",
        fused_candidates=[_make_chunk(f"c{i}", 0.03 - i * 0.0001) for i in range(30)],
    )
    ctx = step05_filtering.execute(ctx, min_fusion_score=0.013, max_candidates=10)
    assert len(ctx.filtered_candidates) == 10
    assert ctx.pipeline_trace.steps[-1].metadata["pruned_by_cap"] == 20
