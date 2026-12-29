"""Adapter wrapping frozen E5_v2 pipeline (read-only)."""

import time
from types import SimpleNamespace
from typing import Any, Dict, Optional
from research.utility_study.schemas import ClaimVerificationOutput
from research.utility_study.verifiers.base import ClaimVerifier
from research.v3.configs import V3_CONFIGS
from research.v3.pipeline import run_v3_pipeline
from research.verification.nli_verifier import LocalNLIVerifier


class V2VerifierAdapter(ClaimVerifier):
    name = "E5_v2"

    def __init__(self, nli: Optional[LocalNLIVerifier] = None):
        self.nli = nli or LocalNLIVerifier(local_files_only=True)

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
        cid = meta.get("chunk_id", f"chunk_{claim_id}")
        ch = SimpleNamespace(
            text=evidence_text,
            metadata=SimpleNamespace(
                chunk_id=cid,
                ts_number=meta.get("ts_number", ""),
                release_version=meta.get("release_version", ""),
                clause_id=meta.get("source_clause_id", ""),
            ),
        )
        t0 = time.perf_counter()
        rep = run_v3_pipeline(
            question=meta.get("question", claim_text),
            answer=f"{claim_text} [{cid}]",
            evidence_chunks=[ch],
            policy=V3_CONFIGS["E5_v2"],
            nli_verifier=self.nli,
        )
        lat = round((time.perf_counter() - t0) * 1000.0, 3)
        accepted = bool(rep.claim_verifications and all(c.accepted_for_retention for c in rep.claim_verifications))
        return ClaimVerificationOutput(
            verifier_name=self.name,
            model_revision=self.nli.model_revision,
            claim_id=claim_id,
            support_score=None,
            contradiction_score=None,
            predicted_support=accepted,
            verdict=rep.selective_answer.decision.value,
            evidence_ids=[cid],
            latency_ms=lat,
            native_metadata={"reasons": [r for c in rep.claim_verifications for r in c.reasons]},
        )
