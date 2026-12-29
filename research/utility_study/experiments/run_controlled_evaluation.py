"""
Fail-closed runner for the Controlled Technical Verification Benchmark (Part K2-K3).
REFUSES to execute on `draft_unverified` annotations.
"""

import argparse
import json
from pathlib import Path
from research.utility_study.annotation_validation import validate_controlled_benchmark_gate


def main() -> None:
    parser = argparse.ArgumentParser(description="Fail-closed controlled stress-test evaluator.")
    parser.add_argument("--dataset", type=Path, required=True)
    parser.add_argument("--split", type=str, default="test")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    rows = [json.loads(l) for l in args.dataset.read_text(encoding="utf-8").splitlines() if l.strip()]
    gate = validate_controlled_benchmark_gate(rows, require_verified=True, expected_split=args.split)
    print(f"Gate passed: {gate}")


if __name__ == "__main__":
    main()
