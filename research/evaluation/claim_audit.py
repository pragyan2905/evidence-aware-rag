"""
Independent Annotation Schema & Exporter for Generated RAG Claims.

Eliminates positional claim-matching bugs (`gold_claims[idx]`) and ensures that
unexpected or reordered claims produced by the RAG generator are independently
labelled for:
  - factual correctness (`factually_correct`)
  - retrieved-evidence support (`retrieved_evidence_supported`)
  - citation support (`citation_supported`)
  - answer completeness contribution (`completeness_tag`, `matched_gold_claim_id`)
"""

import hashlib
import json
from typing import Dict, List, Optional, Sequence
from pydantic import BaseModel, Field, model_validator

from research.data.benchmark_schema import (
    _DISALLOWED_ANNOTATORS,
    AnnotationStatus,
    GoldClaimSupport,
)
from research.experiments.baseline_cache import CachedGenerationRecord
from research.verification.claim_extraction import extract_claims


def is_claim_supported_label(label: GoldClaimSupport) -> bool:
    """Normalizes 5-way GoldClaimSupport + legacy aliases into binary support."""
    return label in {GoldClaimSupport.ENTAILED, GoldClaimSupport.SUPPORTED}


def claim_text_hash(text: str) -> str:
    return hashlib.sha256(text.strip().encode("utf-8")).hexdigest()[:16]


class GeneratedClaimAnnotation(BaseModel):
    """Human-verified evaluation record for one claim extracted from a cached RAG answer."""

    question_id: str
    claim_id: str
    claim_text: str
    claim_hash: str = ""
    inline_citations: List[str] = Field(default_factory=list)
    factually_correct: bool = False
    retrieved_evidence_supported: GoldClaimSupport = GoldClaimSupport.NOT_STATED
    citation_supported: bool = False
    completeness_tag: str = Field(
        default="unexpected_extra",
        description="'essential_gold_match' | 'auxiliary' | 'unexpected_extra'",
    )
    matched_gold_claim_id: Optional[str] = None
    annotated_by: str = "pending_human_verification"
    annotation_status: AnnotationStatus = AnnotationStatus.DRAFT_UNVERIFIED
    notes: str = ""

    @model_validator(mode="after")
    def validate_annotator(self) -> "GeneratedClaimAnnotation":
        clean = self.annotated_by.strip()
        if not clean or clean.lower() in _DISALLOWED_ANNOTATORS:
            raise ValueError(
                f"annotated_by={self.annotated_by!r} is invalid; claim annotations must be human-verified."
            )
        if self.annotation_status == AnnotationStatus.VERIFIED and clean.lower() in {
            "unverified",
            "pending",
            "draft",
            "pending_human_verification",
        }:
            raise ValueError(
                f"Cannot mark GeneratedClaimAnnotation 'verified' with placeholder annotated_by={self.annotated_by!r}."
            )
        if not self.claim_hash:
            self.claim_hash = claim_text_hash(self.claim_text)
        return self


def export_generated_claims_for_audit(
    cached_records: Sequence[CachedGenerationRecord],
) -> List[GeneratedClaimAnnotation]:
    """
    Runs shared deterministic `extract_claims()` ONCE per cached RAG answer and
    exports unlabelled `draft_unverified` records for independent human review.
    """
    out: List[GeneratedClaimAnnotation] = []
    for rec in cached_records:
        extraction = extract_claims(rec.generated_answer)
        for cl in extraction.claims:
            out.append(
                GeneratedClaimAnnotation(
                    question_id=rec.question_id,
                    claim_id=cl.claim_id,
                    claim_text=cl.text,
                    claim_hash=claim_text_hash(cl.text),
                    inline_citations=list(cl.inline_citations),
                    factually_correct=False,
                    retrieved_evidence_supported=GoldClaimSupport.NOT_STATED,
                    citation_supported=False,
                    completeness_tag="unexpected_extra",
                    annotated_by="pending_human_verification",
                    annotation_status=AnnotationStatus.DRAFT_UNVERIFIED,
                )
            )
    return out


def load_claim_annotations_jsonl(path: str) -> List[GeneratedClaimAnnotation]:
    items: List[GeneratedClaimAnnotation] = []
    with open(path, "r", encoding="utf-8") as f:
        for line_no, line in enumerate(f, start=1):
            stripped = line.strip()
            if not stripped:
                continue
            try:
                items.append(GeneratedClaimAnnotation.model_validate_json(stripped))
            except Exception as exc:
                raise ValueError(f"Invalid claim annotation JSONL at {path}:{line_no}: {exc}") from exc
    return items


def save_claim_annotations_jsonl(items: Sequence[GeneratedClaimAnnotation], path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        for item in items:
            f.write(json.dumps(item.model_dump(mode="json")) + "\n")


def index_claim_annotations(
    annotations: Sequence[GeneratedClaimAnnotation],
    require_verified: bool = True,
) -> Dict[tuple[str, str], GeneratedClaimAnnotation]:
    """Indexes generated-claim annotations by (question_id, claim_id), excluding drafts if required."""
    idx: Dict[tuple[str, str], GeneratedClaimAnnotation] = {}
    for ann in annotations:
        if require_verified and ann.annotation_status != AnnotationStatus.VERIFIED:
            continue
        idx[(ann.question_id, ann.claim_id)] = ann
    return idx
