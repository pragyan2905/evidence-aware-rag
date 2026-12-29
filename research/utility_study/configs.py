"""Central paths, frozen reference hashes, and sensitivity-analysis grids."""

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
STUDY_ROOT = REPO_ROOT / "research" / "utility_study"

MANIFESTS_DIR = STUDY_ROOT / "manifests"
DATA_DIR = STUDY_ROOT / "data"
RESULTS_DIR = STUDY_ROOT / "results"
REPORTS_DIR = STUDY_ROOT / "reports"
FIGURES_DIR = STUDY_ROOT / "figures"

# Known locked SHA-256 hashes (verified, NEVER silently replaced)
EXPECTED_FROZEN_V2_SHA256 = "8ab8267d4ef6550eac6f6e70a595c51d6e733dff20eb5c6d856a6da9bd594b14"
EXPECTED_FROZEN_V3_CORE_10_SHA256 = "7798c279b1d40efbe3ee806d379d6f0f74bf7217649eb29ad1fdbf18c27b9208"
EXPECTED_FROZEN_V3_EVAL_SHA256 = "7f4799911976bacf5ef859fc89e390764ac5629bbd4daf3155809bb7ad1b82ad"
EXPECTED_FROZEN_C12_POLICY_SHA256 = "c2ec2ca745ae4efb5e7b2ff6ce8ec92ddcbad3a1c3296460df0cd7a4bed1244b"

DEFAULT_SEED = 42
DEFAULT_BOOTSTRAP_REPLICATES = 10000

PREVALENCE_GRID = [0.005, 0.01, 0.02, 0.05, 0.10, 0.15, 0.20, 0.30, 0.40, 0.50]
COST_RATIO_GRID = [1.0, 2.0, 5.0, 10.0, 15.0, 20.0, 50.0, 100.0]

HISTORICAL_CONFIG_ORDER = [
    "E0",
    "E1",
    "E2",
    "E5_v2",
    "NLI_policy",
    "NLI_recheck",
    "V3_base",
    "V3_full",
    "V3_cal_C12",
]

DEFAULT_TRANSITION_PAIRS = [
    ("E0", "E1"),
    ("E0", "E2"),
    ("E0", "E5_v2"),
    ("E0", "V3_base"),
    ("E0", "V3_cal_C12"),
    ("E1", "E2"),
    ("E1", "V3_cal_C12"),
    ("E5_v2", "V3_cal_C12"),
    ("V3_base", "V3_cal_C12"),
]

# Official MiniCheck candidate & fallback
DEFAULT_MINICHECK_MODEL = "lytang/MiniCheck-Flan-T5-Large"
DEFAULT_MINICHECK_REVISION = "96eafd01cee2d16cf81aaa2fb226b14f422a37b3"
FALLBACK_HHEM_MODEL = "vectara/hallucination_evaluation_model"
