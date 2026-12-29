"""Adapter wrapping frozen LocalNLIVerifier (DeBERTa-v3-base-mnli-fever-anli)."""

import time
from typing import Any, Dict, Optional
from research.utility_study.schemas import ClaimVerificationOutput
from research.utility_study.verifiers.base import ClaimVerifier
from research.verification.nli_verifier import DEFAULT_NLI_MODEL, LocalNLIVerifier


class DeBERTaVerifierAdapter(ClaimVerifier):
    name = "DeBERTa-MNLI"

    def __init__(self, model_name: str = DEFAULT_NLI_MODEL, local_files_only: bool = True, max_length: int = 768):
        self.model_name = model_name
        self.inner = LocalNLIVerifier(model_name=model_name, local_files_only=local_files_only, max_length=max_length)

    def load(self) -> None:
        self.inner.load()

    def verify(
        self,
        claim_id: str,
        claim_text: str,
        evidence_text: str,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> ClaimVerificationOutput:
        meta = metadata or {}
        raw_eids = meta.get("evidence_ids")
        if raw_eids and isinstance(raw_eids, list):
            ev_ids = [str(x) for x in raw_eids if x]
        else:
            ev_ids = [str(meta.get("chunk_id", f"chunk_{claim_id}"))]
        cid = ev_ids[0]
        t0 = time.perf_counter()
        res = self.inner.verify_pair(claim_id, evidence_text, claim_text, evidence_chunk_id=cid)
        lat = round((time.perf_counter() - t0) * 1000.0, 3)
        ent = res.scores.get("entailment")
        con = res.scores.get("contradiction")
        pred_sup = (res.label.value == "entailment") if res.inference_status == "ok" else None
        tok_count = 0
        if self.inner._tokenizer is not None:
            tok_count = len(self.inner._tokenizer.encode(evidence_text, claim_text, add_special_tokens=True))
        return ClaimVerificationOutput(
            verifier_name=self.name,
            model_revision=self.inner.model_revision,
            claim_id=claim_id,
            support_score=ent,
            contradiction_score=con,
            predicted_support=pred_sup,
            verdict=res.label.value,
            evidence_ids=ev_ids,
            input_token_count=tok_count,
            truncated=bool(res.truncated),
            latency_ms=lat,
            error=(None if res.inference_status == "ok" else res.inference_status),
            native_metadata={"scores": res.scores, "context_window_count": res.context_window_count},
        )
