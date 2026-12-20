import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), "existing_application"))

from core.schemas import ChunkMetadata, QueryContext, RetrievedChunk, SourceType
from pipeline import step12_guardrails


def _chunk(chunk_id: str, release: str, source_type: SourceType, text: str = "T300 is 100 ms.") -> RetrievedChunk:
    meta = ChunkMetadata(
        chunk_id=chunk_id,
        ts_number="38.331" if source_type == SourceType.CORPUS else "Web",
        series="38-series" if source_type == SourceType.CORPUS else "Web",
        release_version=release,
        clause_id="5.3.3.7",
        clause_title="T300 expiry",
        breadcrumb="5.3 > 5.3.3.7",
        token_count=20,
        source_type=source_type,
    )
    return RetrievedChunk(text=text, metadata=meta, score=1.0)


def test_web_chunk_does_not_trigger_release_conflict():
    ctx = QueryContext(
        original_query="What is T300?",
        selected_evidence=[
            _chunk("c1", "Rel-17", SourceType.CORPUS),
            _chunk("w1", "Unknown", SourceType.WEB),
        ],
        final_answer="T300 is 100 ms.",
        citations=["c1", "w1"],
    )
    ctx = step12_guardrails.execute(ctx)
    assert ctx.guardrails.version_conflict_detected is False


def test_multiple_corpus_releases_trigger_release_conflict():
    ctx = QueryContext(
        original_query="What is T300?",
        selected_evidence=[
            _chunk("c1", "Rel-17", SourceType.CORPUS),
            _chunk("c2", "Rel-18", SourceType.CORPUS),
        ],
        final_answer="T300 is 100 ms.",
        citations=["c1", "c2"],
    )
    ctx = step12_guardrails.execute(ctx)
    assert ctx.guardrails.version_conflict_detected is True


def test_unresolved_citation_is_removed_and_recorded():
    ctx = QueryContext(
        original_query="What is T300?",
        selected_evidence=[_chunk("c1", "Rel-17", SourceType.CORPUS)],
        final_answer="T300 is 100 ms.",
        citations=["c1", "fake-id"],
    )
    ctx = step12_guardrails.execute(ctx)
    assert ctx.citations == ["c1"]
    assert ctx.guardrails.unresolved_citations == ["fake-id"]
