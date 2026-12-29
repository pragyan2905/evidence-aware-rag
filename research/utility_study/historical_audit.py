"""Historical freeze manifest builder & reusable integrity checker (Part B2)."""

import hashlib
import json
import subprocess
from pathlib import Path
from typing import Any, Dict

from research.utility_study.configs import (
    EXPECTED_FROZEN_C12_POLICY_SHA256,
    EXPECTED_FROZEN_V2_SHA256,
    EXPECTED_FROZEN_V3_CORE_10_SHA256,
    EXPECTED_FROZEN_V3_EVAL_SHA256,
    MANIFESTS_DIR,
    REPO_ROOT,
)
from research.experiments.run_v3_calibration_and_eval import _dir_py_sha256, _v3_core_sha256
from research.v3.configs import policy_sha256
from research.v3.schemas import V3ConfigPolicy


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _git_info() -> Dict[str, str]:
    def _run(args):
        return subprocess.check_output(args, cwd=REPO_ROOT, text=True).strip()
    try:
        return {
            "commit": _run(["git", "rev-parse", "HEAD"]),
            "branch": _run(["git", "branch", "--show-current"]),
        }
    except Exception as exc:
        return {"commit": "unknown", "branch": "unknown", "error": str(exc)}


def build_and_verify_freeze_manifest(write_path: Path | None = None) -> Dict[str, Any]:
    """Computes and verifies all frozen artifact hashes against expected locked values."""
    actual_v2 = _dir_py_sha256(REPO_ROOT / "research" / "verification")
    actual_v3_core = _v3_core_sha256()
    actual_v3_eval = sha256_file(REPO_ROOT / "research" / "v3" / "evaluation.py")
    pol_path = REPO_ROOT / "research" / "results" / "tables" / "fresh_calibration_frozen_v3_policy.json"
    pol = V3ConfigPolicy.model_validate_json(pol_path.read_text(encoding="utf-8"))
    actual_c12 = policy_sha256(pol)

    checks = {
        "v2_verification_dir": {"actual": actual_v2, "expected": EXPECTED_FROZEN_V2_SHA256, "match": actual_v2 == EXPECTED_FROZEN_V2_SHA256},
        "v3_core_10": {"actual": actual_v3_core, "expected": EXPECTED_FROZEN_V3_CORE_10_SHA256, "match": actual_v3_core == EXPECTED_FROZEN_V3_CORE_10_SHA256},
        "v3_evaluation_py": {"actual": actual_v3_eval, "expected": EXPECTED_FROZEN_V3_EVAL_SHA256, "match": actual_v3_eval == EXPECTED_FROZEN_V3_EVAL_SHA256},
        "c12_policy_sha256": {"actual": actual_c12, "expected": EXPECTED_FROZEN_C12_POLICY_SHA256, "match": actual_c12 == EXPECTED_FROZEN_C12_POLICY_SHA256},
    }

    rel_files = [
        "research/v3/generation_prompts.py",
        "research/results/tables/fresh_calibration_frozen_v3_policy.json",
        "research/results/tables/fresh_calibration_c01_c12_results.json",
        "research/results/tables/fresh_calibration_baseline_comparison.json",
        "research/data/questions/fresh_calibration_20_verified.jsonl",
        "research/data/gold_labels/fresh_calibration_legacy_claim_audit_verified.jsonl",
        "research/data/gold_labels/fresh_calibration_legacy_joint_coverage_verified.json",
        "research/data/gold_labels/fresh_calibration_v3_claim_audit_verified.jsonl",
        "research/data/gold_labels/fresh_calibration_v3_joint_coverage_verified.json",
        "research/results/raw/fresh_calibration_20_generations.jsonl",
        "research/data/questions/fresh_test_40_verified.jsonl",
        "research/data/gold_labels/fresh_test_40_legacy_claim_audit_verified.jsonl",
        "research/data/gold_labels/fresh_test_40_legacy_joint_coverage_verified.json",
        "research/data/gold_labels/fresh_test_40_v3_claim_audit_verified.jsonl",
        "research/data/gold_labels/fresh_test_40_v3_joint_coverage_verified.json",
        "research/results/raw/fresh_test_40_retrieval_only.jsonl",
        "research/results/raw/fresh_test_40_generations.jsonl",
        "research/results/tables/fresh_test_40_heldout_results.json",
        "research/results/raw/fresh_test_40_heldout_raw_traces.json",
        "research/results/tables/held_out_test_e0_e5_results.json",
        "research/results/tables/held_out_test_summary_metrics.json",
        "research/data/questions/controlled_stress_tests_draft.jsonl",
        "research/results/raw/controlled_stress_tests_pre_v3_188_draft.jsonl",
        "research/data/gold_labels/controlled_stress_tests_dimensions_draft.jsonl",
        "research/data/questions/fresh_benchmark_exclusion_manifest.json",
    ]
    artifact_hashes: Dict[str, str] = {}
    for rel in rel_files:
        p = REPO_ROOT / rel
        artifact_hashes[rel] = sha256_file(p) if p.exists() else "MISSING"

    manifest = {
        "git": _git_info(),
        "frozen_code_and_policy_checks": checks,
        "all_frozen_checks_match": all(v["match"] for v in checks.values()),
        "artifact_sha256": artifact_hashes,
    }
    if write_path is not None:
        write_path.parent.mkdir(parents=True, exist_ok=True)
        write_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return manifest


if __name__ == "__main__":
    m = build_and_verify_freeze_manifest(MANIFESTS_DIR / "historical_freeze_manifest.json")
    print(f"all_frozen_checks_match={m['all_frozen_checks_match']} commit={m['git']['commit']}")
    if not m["all_frozen_checks_match"]:
        raise SystemExit(1)
