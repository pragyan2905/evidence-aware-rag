"""Adapter wrapping frozen V3_cal_C12 pipeline (read-only)."""

import time
from pathlib import Path
from typing import Any, Dict, Optional
from research.utility_study.configs import REPO_ROOT
from research.utility_study.schemas import ClaimVerificationOutput
from research.utility_study.verifiers.base import ClaimVerifier
from research.utility_study.verifiers.chunk_utils import build_pipeline_chunks
from research.v3.pipeline import run_v3_pipeline
from research.v3.schemas import V3ConfigPolicy
from research.verification.nli_verifier import LocalNLIVerifier


class V3VerifierAdapter(ClaimVerifier):
    name = "V3_cal_C12"

    def __init__(self, nli: Optional[LocalNLIVerifier] = None, policy_path: Optional[Path] = None):
        self.nli = nli or LocalNLIVerifier(local_files_only=True)
        p = policy_path or (REPO_ROOT / "research" / "results" / "tables" / "fresh_calibration_frozen_v3_policy.json")
        self.policy = V3ConfigPolicy.model_validate_json(p.read_text(encoding="utf-8"))

    def load(self) -> None:
        self.nli.load()

    def verify(
        self,
        claim_id: str,
        claim_text: str,
        evidence_text: str,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> ClaimVerificationOutput:
        meta = metadata or {}
        chunks, ev_ids = build_pipeline_chunks(claim_id, evidence_text, meta)
        cite_str = " ".join(f"[{c}]" for c in ev_ids)
        t0 = time.perf_counter()
        rep = run_v3_pipeline(
            question=meta.get("question", claim_text),
            answer=f"{claim_text} {cite_str}",
            evidence_chunks=chunks,
            policy=self.policy,
            nli_verifier=self.nli,
        )
        lat = round((time.perf_counter() - t0) * 1000.0, 3)
        accepted = bool(rep.claim_verifications and all(c.accepted_for_retention for c in rep.claim_verifications))
        fusion_rules = [c.fusion_rule for c in rep.claim_verifications]
        return ClaimVerificationOutput(
            verifier_name=self.name,
            model_revision=self.nli.model_revision,
            claim_id=claim_id,
            support_score=None,
            contradiction_score=None,
            predicted_support=accepted,
            verdict=rep.selective_answer.decision.value,
            evidence_ids=ev_ids,
            latency_ms=lat,
            native_metadata={"fusion_rules": fusion_rules},
        )
