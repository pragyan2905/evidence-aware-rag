import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), "existing_application"))

from utils.chunking import ClauseAwareChunker


def test_single_newline_oversized_clause_is_split():
    lines = [f"Line {i}: The UE shall monitor timer T300 and apply configuration parameters." for i in range(120)]
    text = "5.3.3.7 T300 expiry\n" + "\n".join(lines)

    chunker = ClauseAwareChunker(max_tokens=400, min_tokens=30)
    chunks = chunker.chunk_document(text, ts_number="38.331", series="38-series", release_version="Rel-17")

    assert len(chunks) > 1
    assert all(c["metadata"].token_count <= 400 for c in chunks)
    assert all(c["metadata"].clause_id == "5.3.3.7" for c in chunks)
    assert all("5.3.3.7 T300 expiry" in c["metadata"].breadcrumb for c in chunks)


def test_single_long_line_without_newlines_is_split():
    sentences = [" ".join(["The UE shall evaluate condition A upon receiving RRCReconfiguration."]) for _ in range(120)]
    text = "5.3.5.1 General\n" + " ".join(sentences)

    chunker = ClauseAwareChunker(max_tokens=400, min_tokens=30)
    chunks = chunker.chunk_document(text, ts_number="38.331", series="38-series", release_version="Rel-17")

    assert len(chunks) > 1
    assert all(c["metadata"].token_count <= 400 for c in chunks)


def test_unbroken_token_blob_is_hard_split():
    blob = "X" * 10000
    text = "16.1 ASN1Blob\n" + blob

    chunker = ClauseAwareChunker(max_tokens=400, min_tokens=30)
    chunks = chunker.chunk_document(text, ts_number="38.331", series="38-series", release_version="Rel-17")

    assert len(chunks) >= 6
    assert all(c["metadata"].token_count <= 400 for c in chunks)


def test_chunk_ids_are_deterministic_and_unique():
    lines = [f"Entry {i}: parameter value is {i * 10} ms for RRC state handling." for i in range(60)]
    text = "5.3 RRC control\n" + "\n".join(lines)

    chunker = ClauseAwareChunker(max_tokens=200, min_tokens=30)
    run1 = chunker.chunk_document(text, ts_number="38.331", series="38-series", release_version="Rel-17")
    run2 = chunker.chunk_document(text, ts_number="38.331", series="38-series", release_version="Rel-17")

    ids1 = [c["metadata"].chunk_id for c in run1]
    ids2 = [c["metadata"].chunk_id for c in run2]

    assert ids1 == ids2
    assert len(ids1) == len(set(ids1))


def test_breadcrumbs_and_parent_clause_preserved():
    text = (
        "5 RRC procedures\n"
        "Short intro.\n"
        "5.3 Connection control\n"
        "Short parent intro.\n"
        "5.3.3 RRC connection establishment\n"
        + ("The UE initiates the RRC setup procedure to establish SRB1. " * 20)
    )
    chunker = ClauseAwareChunker(max_tokens=400, min_tokens=30)
    chunks = chunker.chunk_document(text, ts_number="38.331", series="38-series", release_version="Rel-17")

    assert len(chunks) == 1
    meta = chunks[0]["metadata"]
    assert meta.clause_id == "5.3.3"
    assert meta.parent_clause_id == "5.3"
    assert "5 RRC procedures > 5.3 Connection control > 5.3.3 RRC connection establishment" == meta.breadcrumb
    assert chunks[0]["text"].startswith("CONTEXT PATH: 5 RRC procedures")


def test_real_corpus_has_zero_oversized_chunks():
    import re

    data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "existing_application", "data")
    chunker = ClauseAwareChunker(max_tokens=400, min_tokens=30)

    all_ids = []
    files_checked = 0
    for fname in sorted(os.listdir(data_dir)):
        match = re.search(r"ts_(\d+)_(\d+)_rel(\d+)\.txt$", fname)
        if not match:
            continue
        files_checked += 1
        spec = f"{match.group(1)}.{match.group(2)}"
        release = f"Rel-{match.group(3)}"
        with open(os.path.join(data_dir, fname), encoding="utf-8") as f:
            text = f.read()
        chunks = chunker.chunk_document(text, ts_number=spec, series="38-series", release_version=release)
        assert len(chunks) > 0
        for c in chunks:
            assert c["metadata"].token_count <= 400, f"{spec} {release} clause {c['metadata'].clause_id} exceeded 400 tokens"
            assert (len(c["text"]) // 4) <= 8192, f"{spec} {release} clause {c['metadata'].clause_id} exceeded 8192 tokens"
            all_ids.append(c["metadata"].chunk_id)

    assert files_checked == 16
    assert len(all_ids) == len(set(all_ids)), "Duplicate chunk_id detected across corpus"
