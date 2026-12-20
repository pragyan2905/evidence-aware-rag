"""
Reproducible corpus validation script.
Chunks every 3GPP specification file under existing_application/data/,
prints summary statistics, checks token budgets and ID uniqueness,
and writes a JSON summary table to research/results/tables/.
"""

import argparse
import glob
import json
import os
import re
import statistics
import sys
from typing import Any, Dict, List

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.dirname(SCRIPT_DIR)
REPO_ROOT = os.path.dirname(BACKEND_DIR)
sys.path.insert(0, BACKEND_DIR)

from utils.chunking import ClauseAwareChunker


def validate_corpus(data_dir: str, max_tokens: int = 400, min_tokens: int = 30) -> Dict[str, Any]:
    chunker = ClauseAwareChunker(max_tokens=max_tokens, min_tokens=min_tokens)
    files = sorted(glob.glob(os.path.join(data_dir, "ts_*.txt")))
    if not files:
        raise FileNotFoundError(f"No ts_*.txt files found in {data_dir}")

    per_spec: List[Dict[str, Any]] = []
    all_content_tokens: List[int] = []
    all_embedded_tokens: List[int] = []
    all_ids: List[str] = []
    total_chars = 0

    for path in files:
        basename = os.path.basename(path)
        match = re.search(r"ts_(\d+)_(\d+)_rel(\d+)", basename)
        if not match:
            continue
        ts_number = f"{match.group(1)}.{match.group(2)}"
        series = f"{match.group(1)}-series"
        release = f"Rel-{match.group(3)}"

        with open(path, encoding="utf-8") as f:
            text = f.read()

        chunks = chunker.chunk_document(
            text=text,
            ts_number=ts_number,
            series=series,
            release_version=release,
        )

        content_toks = [c["metadata"].token_count for c in chunks]
        embedded_toks = [len(c["text"]) // 4 for c in chunks]
        chunk_ids = [c["metadata"].chunk_id for c in chunks]

        total_chars += len(text)
        all_content_tokens.extend(content_toks)
        all_embedded_tokens.extend(embedded_toks)
        all_ids.extend(chunk_ids)

        per_spec.append({
            "spec": ts_number,
            "release": release,
            "file": basename,
            "chars": len(text),
            "chunks": len(chunks),
            "mean_tokens": round(statistics.mean(content_toks), 1),
            "median_tokens": round(statistics.median(content_toks), 1),
            "max_content_tokens": max(content_toks),
            "max_embedded_tokens": max(embedded_toks),
            "content_gt_max_tokens": sum(1 for t in content_toks if t > max_tokens),
            "embedded_gt_8192_tokens": sum(1 for t in embedded_toks if t > 8192),
        })

    duplicate_ids = len(all_ids) - len(set(all_ids))

    return {
        "config": {
            "data_dir": os.path.relpath(data_dir, REPO_ROOT),
            "max_tokens": max_tokens,
            "min_tokens": min_tokens,
            "token_estimator": "len(text) // 4",
        },
        "totals": {
            "specs": len(per_spec),
            "chars": total_chars,
            "chunks": len(all_content_tokens),
            "mean_tokens": round(statistics.mean(all_content_tokens), 1),
            "median_tokens": round(statistics.median(all_content_tokens), 1),
            "max_content_tokens": max(all_content_tokens),
            "max_embedded_tokens": max(all_embedded_tokens),
            "content_gt_max_tokens": sum(1 for t in all_content_tokens if t > max_tokens),
            "embedded_gt_8192_tokens": sum(1 for t in all_embedded_tokens if t > 8192),
            "duplicate_chunk_ids": duplicate_ids,
        },
        "per_spec": per_spec,
    }


def print_table(report: Dict[str, Any]) -> None:
    print(f"{'Spec':<8} {'Rel':<7} {'Chars':>10} {'Chunks':>7} {'Mean':>6} {'Med':>6} {'MaxTok':>7} {'>400':>5} {'>8192':>6}")
    print("-" * 70)
    for row in report["per_spec"]:
        print(
            f"{row['spec']:<8} {row['release']:<7} {row['chars']:>10,} {row['chunks']:>7,} "
            f"{row['mean_tokens']:>6.1f} {row['median_tokens']:>6.1f} {row['max_content_tokens']:>7,} "
            f"{row['content_gt_max_tokens']:>5} {row['embedded_gt_8192_tokens']:>6}"
        )
    t = report["totals"]
    print("-" * 70)
    print(
        f"{'TOTAL':<8} {'':<7} {t['chars']:>10,} {t['chunks']:>7,} "
        f"{t['mean_tokens']:>6.1f} {t['median_tokens']:>6.1f} {t['max_content_tokens']:>7,} "
        f"{t['content_gt_max_tokens']:>5} {t['embedded_gt_8192_tokens']:>6}"
    )
    print(f"Duplicate chunk IDs: {t['duplicate_chunk_ids']}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate 3GPP corpus chunking statistics.")
    parser.add_argument(
        "--data-dir",
        default=os.path.join(BACKEND_DIR, "data"),
        help="Directory containing ts_*.txt corpus files.",
    )
    parser.add_argument(
        "--out",
        default=os.path.join(REPO_ROOT, "research", "results", "tables", "corpus_stats_rel17.json"),
        help="Output JSON report path.",
    )
    parser.add_argument("--max-tokens", type=int, default=400)
    parser.add_argument("--min-tokens", type=int, default=30)
    args = parser.parse_args()

    report = validate_corpus(args.data_dir, max_tokens=args.max_tokens, min_tokens=args.min_tokens)
    print_table(report)

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    print(f"\nSaved report to {os.path.relpath(args.out, REPO_ROOT)}")


if __name__ == "__main__":
    main()
