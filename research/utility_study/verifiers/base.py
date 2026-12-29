"""Common ClaimVerifier interface (Part F3)."""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional
from research.utility_study.schemas import ClaimVerificationOutput


class ClaimVerifier(ABC):
    name: str = "base"

    @abstractmethod
    def load(self) -> None:
        ...

    @abstractmethod
    def verify(
        self,
        claim_id: str,
        claim_text: str,
        evidence_text: str,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> ClaimVerificationOutput:
        ...

    def unload(self) -> None:
        return None
