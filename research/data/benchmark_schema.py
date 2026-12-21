"""
Human-verified benchmark dataset schema and leakage/quality validator.

Enforces Section 7 requirements:
  - Explicit question, expected answer, source specs, releases, gold clause IDs,
    gold claims with claim-level support labels, evidence sufficiency,
    expected answer/abstention behavior, category, and split (dev/calibration/test).
  - Human verification provenance (rejects LLM-generated gold labels).
  - Zero duplicate/near-duplicate questions and zero clause-level leakage across splits.
"""

import json
import re
from enum import Enum
from typing import Dict, List, Optional, Sequence, Set, Tuple
from pydantic import BaseModel, Field, field_validator

from research.verification.schemas import DecisionType


class BenchmarkCategory(str, Enum):
    DIRECT_FACTUAL = "direct_factual"
    NUMERIC_PARAMETER = "numeric_parameter"
    MULTI_CLAIM_MULTI_CLAUSE = "multi_claim_multi_clause"
    INSUFFICIENT_EVIDENCE = "insufficient_evidence"
    CONTRADICTORY_EVIDENCE = "contradictory_evidence"
    RELEASE_VERSION_SENSITIVE = "release_version_sensitive"
    ADVERSARIAL_MISLEADING = "adversarial_misleading"


class EvidenceSufficiency(str, Enum):
    SUFFICIENT = "sufficient"
    PARTIAL = "partial"
    INSUFFICIENT = "insufficient"
    CONTRADICTORY = "contradictory"


class DatasetSplit(str, Enum):
    DEV = "dev"
    CALIBRATION = "calibration"
    TEST = "test"


class GoldClaimSupport(str, Enum):
    SUPPORTED = "supported"
    CONTRADICTED = "contradicted"
    UNSUPPORTED = "unsupported"


class GoldClaim(BaseModel):
    claim_id: str
    text: str
    support_label: GoldClaimSupport
    source_clause_id: Optional[str] = None
    release_version: Optional[str] = None


_DISALLOWED_ANNOTATORS = {"llm", "gemini", "gpt", "gpt-4", "claude", "auto", "synthetic"}


class BenchmarkItem(BaseModel):
    question_id: str
    question: str
    expected_answer: str
    source_specs: List[str] = Field(default_factory=list)
    relevant_releases: List[str] = Field(default_factory=list)
    gold_clause_ids: List[str] = Field(default_factory=list)
    gold_claims: List[GoldClaim] = Field(default_factory=list)
    evidence_sufficiency: EvidenceSufficiency
    expected_behavior: DecisionType
    category: BenchmarkCategory
    split: DatasetSplit
    verified_by: str = Field(..., description="Human annotator identifier (never an LLM).")
    verified_quote: str = Field(
        default="",
        description="Short verbatim anchor quote from the source spec for auditability.",
    )
    notes: str = ""

    @field_validator("verified_by")
    @classmethod
    def check_human_verifier(cls, value: str) -> str:
        clean = value.strip()
        if not clean or clean.lower() in _DISALLOWED_ANNOTATORS:
            raise ValueError(
                f"verified_by={value!r} is invalid; gold labels must be human-verified, not LLM-generated."
            )
        return clean


def _normalize_tokens(text: str) -> Set[str]:
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def _jaccard_similarity(a: Set[str], b: Set[str]) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def validate_benchmark_dataset(
    items: Sequence[BenchmarkItem],
    near_dup_threshold: float = 0.85,
) -> Dict[str, object]:
    """
    Validates a collection of BenchmarkItem objects for:
      - unique question_ids,
      - duplicate or near-duplicate question strings,
      - clause-level leakage across dev/calibration/test splits,
      - basic consistency between evidence_sufficiency and expected_behavior.
    """
    errors: List[str] = []
    warnings: List[str] = []

    seen_ids: Set[str] = set()
    token_sets: List[Tuple[str, Set[str]]] = []
    clause_to_splits: Dict[Tuple[str, str], Set[str]] = {}

    category_counts: Dict[str, int] = {c.value: 0 for c in BenchmarkCategory}
    split_counts: Dict[str, int] = {s.value: 0 for s in DatasetSplit}

    for item in items:
        if item.question_id in seen_ids:
            errors.append(f"Duplicate question_id: {item.question_id}")
        seen_ids.add(item.question_id)

        category_counts[item.category.value] += 1
        split_counts[item.split.value] += 1

        # Consistency checks
        if item.evidence_sufficiency == EvidenceSufficiency.INSUFFICIENT and item.expected_behavior == DecisionType.ANSWER:
            warnings.append(f"{item.question_id}: insufficient evidence should usually expect abstain or partial_answer.")
        if item.evidence_sufficiency == EvidenceSufficiency.SUFFICIENT and not item.gold_clause_ids:
            errors.append(f"{item.question_id}: sufficient evidence item must specify gold_clause_ids.")
        if not item.gold_claims:
            errors.append(f"{item.question_id}: must include at least one gold_claim.")

        # Near-duplicate question check
        toks = _normalize_tokens(item.question)
        for prev_id, prev_toks in token_sets:
            sim = _jaccard_similarity(toks, prev_toks)
            if sim >= near_dup_threshold:
                errors.append(
                    f"Near-duplicate question between {prev_id} and {item.question_id} (Jaccard={sim:.2f})."
                )
        token_sets.append((item.question_id, toks))

        # Cross-split clause leakage check: same (spec, clause_id) must stay in one split
        specs = item.source_specs or ["unindexed"]
        for spec in specs:
            for clause in item.gold_clause_ids:
                key = (spec, clause)
                clause_to_splits.setdefault(key, set()).add(item.split.value)

    for (spec, clause), splits in sorted(clause_to_splits.items()):
        if len(splits) > 1:
            errors.append(
                f"Cross-split clause leakage on TS {spec} clause {clause}: appears in {sorted(splits)}."
            )

    return {
        "valid": len(errors) == 0,
        "total_items": len(items),
        "split_counts": split_counts,
        "category_counts": category_counts,
        "errors": errors,
        "warnings": warnings,
    }


def load_benchmark_jsonl(path: str) -> List[BenchmarkItem]:
    items: List[BenchmarkItem] = []
    with open(path, "r", encoding="utf-8") as f:
        for line_no, line in enumerate(f, start=1):
            stripped = line.strip()
            if not stripped:
                continue
            try:
                items.append(BenchmarkItem.model_validate_json(stripped))
            except Exception as exc:
                raise ValueError(f"Invalid benchmark JSONL at {path}:{line_no}: {exc}") from exc
    return items


def save_benchmark_jsonl(items: Sequence[BenchmarkItem], path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        for item in items:
            f.write(json.dumps(item.model_dump(mode="json")) + "\n")
