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
from enum import Enum
from typing import Any, Dict, List, Optional, Sequence
from pydantic import BaseModel, Field, field_validator, model_validator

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


class FactualCorrectness(str, Enum):
    TRUE = "true"
    FALSE = "false"
    UNKNOWN = "unknown"


def factual_correctness_to_optional_bool(value: Any) -> Optional[bool]:
    """Maps 3-way FactualCorrectness (or legacy bool) to Optional[bool]; 'unknown' -> None."""
    if value is True or value == FactualCorrectness.TRUE or value == "true":
        return True
    if value is False or value == FactualCorrectness.FALSE or value == "false":
        return False
    return None


class GeneratedClaimAnnotation(BaseModel):
    """Human-verified evaluation record for one claim extracted from a cached RAG answer."""

    question_id: str
    claim_id: str
    claim_text: str
    claim_hash: str = ""
    inline_citations: List[str] = Field(default_factory=list)
    factually_correct: FactualCorrectness = FactualCorrectness.UNKNOWN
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

    @field_validator("factually_correct", mode="before")
    @classmethod
    def _normalize_factually_correct(cls, v: Any) -> FactualCorrectness:
        if v is True:
            return FactualCorrectness.TRUE
        if v is False:
            return FactualCorrectness.FALSE
        if v is None:
            return FactualCorrectness.UNKNOWN
        if isinstance(v, FactualCorrectness):
            return v
        return FactualCorrectness(str(v).strip().lower())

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
                    factually_correct=FactualCorrectness.UNKNOWN,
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


def _main() -> None:
    """Blind CLI workflow to annotate extracted RAG claims without verifier predictions."""
    import argparse
    from collections import Counter
    from research.experiments.baseline_cache import load_cached_generations_jsonl

    parser = argparse.ArgumentParser(description="Blind generated-claim annotation CLI (zero verifier output shown).")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_prog = sub.add_parser("progress")
    p_prog.add_argument("--claims", required=True)

    p_show = sub.add_parser("show")
    p_show.add_argument("--claims", required=True)
    p_show.add_argument("--cache", required=True)
    p_show.add_argument("question_id")
    p_show.add_argument("claim_id")

    p_ver = sub.add_parser("verify")
    p_ver.add_argument("--claims", required=True)
    p_ver.add_argument("question_id")
    p_ver.add_argument("claim_id")
    p_ver.add_argument("--reviewer", required=True)
    p_ver.add_argument("--factually-correct", choices=[f.value for f in FactualCorrectness], required=True)
    p_ver.add_argument("--evidence-support", choices=[g.value for g in GoldClaimSupport], required=True)
    p_ver.add_argument("--citation-supported", choices=["true", "false"], required=True)
    p_ver.add_argument("--completeness", choices=["essential_gold_match", "auxiliary", "unexpected_extra"], default="essential_gold_match")
    p_ver.add_argument("--gold-claim-id", default=None)
    p_ver.add_argument("--notes", default="")

    args = parser.parse_args()
    anns = load_claim_annotations_jsonl(args.claims)

    if args.cmd == "progress":
        st = Counter(a.annotation_status.value for a in anns)
        print(f"Total generated claims: {len(anns)} | verified={st.get('verified', 0)} | draft_unverified={st.get('draft_unverified', 0)}")
    elif args.cmd == "show":
        cache_by_id = {c.question_id: c for c in load_cached_generations_jsonl(args.cache)}
        ann = next((a for a in anns if a.question_id == args.question_id and a.claim_id == args.claim_id), None)
        if not ann:
            raise SystemExit(f"Claim ({args.question_id}, {args.claim_id}) not found.")
        rec = cache_by_id.get(args.question_id)
        print("=" * 72)
        print(f"QID: {ann.question_id} | Claim: {ann.claim_id} | Status: {ann.annotation_status.value}")
        if rec:
            print(f"Question: {rec.question}")
            print(f"Full RAG Answer: {rec.generated_answer}")
            print("Retrieved Evidence Chunks:")
            for ch in rec.selected_evidence:
                print(f"  [{ch.metadata.chunk_id}] TS {ch.metadata.ts_number} ({ch.metadata.release_version}) cl.{ch.metadata.clause_id}:")
                print(f"    {ch.text[:400]}{'...' if len(ch.text) > 400 else ''}")
        print("-" * 72)
        print(f"Extracted Claim: {ann.claim_text}")
        print(f"Citations:       {ann.inline_citations}")
        print("=" * 72)
    elif args.cmd == "verify":
        updated: List[GeneratedClaimAnnotation] = []
        hit = False
        for a in anns:
            if a.question_id == args.question_id and a.claim_id == args.claim_id:
                hit = True
                a = a.model_copy(
                    update={
                        "factually_correct": FactualCorrectness(args.factually_correct),
                        "retrieved_evidence_supported": GoldClaimSupport(args.evidence_support),
                        "citation_supported": args.citation_supported == "true",
                        "completeness_tag": args.completeness,
                        "matched_gold_claim_id": args.gold_claim_id,
                        "annotated_by": args.reviewer.strip(),
                        "annotation_status": AnnotationStatus.VERIFIED,
                        "notes": args.notes,
                    }
                )
            updated.append(a)
        if not hit:
            raise SystemExit(f"Claim ({args.question_id}, {args.claim_id}) not found.")
        save_claim_annotations_jsonl(updated, args.claims)
        print(f"Verified ({args.question_id}, {args.claim_id}) by {args.reviewer!r}.")


if __name__ == "__main__":
    _main()
