"""
Chunks, embeds (BGE-M3 dense + sparse), and indexes 3GPP specification files into Qdrant.
Supports both Release 17 and Release 18 (or selected releases) and batched ingestion.

Usage:
    python3 existing_application/scripts/ingest_data.py --releases 17 18 --qdrant-path ./qdrant_local
"""

import argparse
import glob
import os
import re
import sys
from typing import List, Optional

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, BACKEND_DIR)

from services.embed_bge import BGEEmbedder
from services.qdrant_client import QdrantStore
from utils.chunking import ClauseAwareChunker


def ingest_file(
    filepath: str,
    ts_number: str,
    series: str,
    release_version: str,
    embedder: BGEEmbedder,
    qdrant: QdrantStore,
    embed_batch_size: int = 32,
    upsert_batch_size: int = 128,
) -> int:
    """Chunks one spec file, embeds in batches, and upserts to Qdrant. Returns chunk count."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Spec file not found: {filepath}")

    with open(filepath, "r", encoding="utf-8") as f:
        raw_text = f.read()

    chunker = ClauseAwareChunker(max_tokens=400, min_tokens=30)
    chunks = chunker.chunk_document(
        text=raw_text,
        ts_number=ts_number,
        series=series,
        release_version=release_version,
    )
    print(f"[{ts_number} | {release_version}] {len(raw_text):,} chars -> {len(chunks):,} chunks")

    texts = [c["text"] for c in chunks]
    dense_vecs = []
    sparse_vecs = []
    total_batches = (len(texts) + embed_batch_size - 1) // embed_batch_size
    for b_idx, start in enumerate(range(0, len(texts), embed_batch_size), start=1):
        batch = texts[start:start + embed_batch_size]
        d_batch, s_batch = embedder.embed(batch)
        dense_vecs.extend(d_batch)
        sparse_vecs.extend(s_batch)
        if b_idx % 5 == 0 or b_idx == total_batches:
            print(f"  > embedded batch {b_idx}/{total_batches} ({len(dense_vecs)}/{len(texts)} chunks)", flush=True)

    qdrant.insert_chunks(chunks, dense_vecs, sparse_vecs, batch_size=upsert_batch_size)
    return len(chunks)


def main() -> None:
    parser = argparse.ArgumentParser(description="Ingest 3GPP Rel-17/Rel-18 specs into Qdrant.")
    parser.add_argument("--data-dir", default=os.path.join(BACKEND_DIR, "data"))
    parser.add_argument("--releases", nargs="+", type=int, default=[17, 18])
    parser.add_argument("--qdrant-path", default=None, help="Optional embedded local Qdrant folder.")
    parser.add_argument("--collection", default="3gpp_standards")
    parser.add_argument("--embed-batch-size", type=int, default=32)
    parser.add_argument("--upsert-batch-size", type=int, default=128)
    args = parser.parse_args()

    target_releases = {f"Rel-{r}" for r in args.releases}
    data_files = sorted(glob.glob(os.path.join(args.data_dir, "ts_*_rel*.txt")))
    if not data_files:
        print(f"No ts_*_rel*.txt files found in {args.data_dir}.")
        sys.exit(1)

    embedder = BGEEmbedder(use_fp16=True, strict_local=True)
    qdrant = QdrantStore(path=args.qdrant_path, collection_name=args.collection)

    total_chunks = 0
    for filepath in data_files:
        basename = os.path.basename(filepath)
        match = re.search(r"ts_(\d+)_(\d+)_rel(\d+)", basename)
        if not match:
            continue
        ts_number = f"{match.group(1)}.{match.group(2)}"
        series = f"{match.group(1)}-series"
        release_version = f"Rel-{match.group(3)}"
        if release_version not in target_releases:
            continue

        total_chunks += ingest_file(
            filepath=filepath,
            ts_number=ts_number,
            series=series,
            release_version=release_version,
            embedder=embedder,
            qdrant=qdrant,
            embed_batch_size=args.embed_batch_size,
            upsert_batch_size=args.upsert_batch_size,
        )

    print(f"Done! Total indexed chunks: {total_chunks:,}")


if __name__ == "__main__":
    main()
