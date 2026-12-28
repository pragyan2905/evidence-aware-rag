"""
Independent Per-Configuration Policies (`research/v3/configs.py`).

Guarantees zero silent propagation of v3 thresholds to baseline configurations.
Every configuration hashes cleanly for exact reproducibility records.
"""

import hashlib
import json
from typing import Dict

from research.v3.schemas import V3ConfigPolicy

V3_CONFIGS: Dict[str, V3ConfigPolicy] = {
    # Legacy baselines (independent policy parameters — never inherit v3 cutoffs)
    "E0": V3ConfigPolicy(
        config_id="E0",
        use_nli=False,
        use_safeguards=False,
        use_recheck=False,
        use_citation_recovery=False,
        use_requirement_policy=False,
        allow_partial_answer=False,
    ),
    "E1": V3ConfigPolicy(
        config_id="E1",
        use_nli=False,
        use_safeguards=False,
        use_recheck=False,
        use_citation_recovery=False,
        use_requirement_policy=False,
        min_supported_ratio_legacy=0.50,  # original default — NOT v3's or E5_v2's threshold!
    ),
    "E2": V3ConfigPolicy(
        config_id="E2",
        use_nli=True,
        use_safeguards=False,
        use_recheck=False,
        use_citation_recovery=False,
        use_requirement_policy=False,
        nli_entailment_threshold=0.50,
        nli_contradiction_threshold=0.50,
        min_supported_ratio_legacy=0.50,  # original default — NOT 1.0!
    ),
    "E5_v2": V3ConfigPolicy(
        config_id="E5_v2",
        use_nli=True,
        use_safeguards=True,
        use_recheck=False,
        use_citation_recovery=False,
        use_requirement_policy=False,
        min_supported_ratio_legacy=1.0,  # frozen historical v2 calibration point
    ),
    # Fair matched-policy v3 ablation ladder
    "NLI_policy": V3ConfigPolicy(
        config_id="NLI_policy",
        use_nli=True,
        use_safeguards=False,
        use_recheck=False,
        use_citation_recovery=False,
        use_requirement_policy=True,
        nli_entailment_threshold=0.50,
        nli_contradiction_threshold=0.60,
        allow_partial_answer=True,
        block_on_citation_failure=False,
    ),
    "NLI_recheck": V3ConfigPolicy(
        config_id="NLI_recheck",
        use_nli=True,
        use_safeguards=False,
        use_recheck=True,
        use_citation_recovery=True,
        use_requirement_policy=True,
        nli_entailment_threshold=0.50,
        nli_contradiction_threshold=0.60,
        max_recheck_windows=4,
        allow_partial_answer=True,
        block_on_citation_failure=False,
    ),
    "V3_base": V3ConfigPolicy(
        config_id="V3_base",
        use_nli=True,
        use_safeguards=True,
        use_recheck=False,
        use_citation_recovery=False,
        use_requirement_policy=True,
        nli_entailment_threshold=0.50,
        nli_contradiction_threshold=0.60,
        allow_partial_answer=True,
        block_on_citation_failure=False,
    ),
    "V3_full": V3ConfigPolicy(
        config_id="V3_full",
        use_nli=True,
        use_safeguards=True,
        use_recheck=True,
        use_citation_recovery=True,
        use_requirement_policy=True,
        use_unit_normalized_nli=True,
        nli_entailment_threshold=0.50,
        nli_contradiction_threshold=0.60,
        recheck_entailment_override_trigger=0.85,
        recheck_margin_band=0.25,  # dev-selected fallback budget: 0.80 -> 0.16 fb_rate, identical P/R/F1/balAcc & DEV-10 decisions
        max_recheck_windows=4,
        allow_partial_answer=True,
        block_on_citation_failure=False,
    ),
}


def policy_sha256(policy: V3ConfigPolicy) -> str:
    return hashlib.sha256(json.dumps(policy.model_dump(mode="json"), sort_keys=True).encode("utf-8")).hexdigest()
