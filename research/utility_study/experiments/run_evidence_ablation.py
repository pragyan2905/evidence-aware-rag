"""
Fail-closed runner for DeBERTa/MiniCheck x G0/G1/G2/G3 evidence ablation (Part D4).
REFUSES to execute confirmatory scoring on unverified evidence variants.
"""

import argparse
import json
from pathlib import Path
from research.utility_study.annotation_validation import validate_controlled_benchmark_gate


def main() -> None:
    parser = argparse.ArgumentParser(description="Fail-closed evidence-representation ablation runner.")
    parser.add_argument("--variants", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    rows = [json.loads(l) for l in args.variants.read_text(encoding="utf-8").splitlines() if l.strip()]
    gate = validate_controlled_benchmark_gate(rows, require_verified=True)
    print(f"Gate passed: {gate}")


if __name__ == "__main__":
    main()
