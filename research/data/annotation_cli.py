"""
Simplified Human Benchmark Verification CLI for the 60 Natural Questions
(Q-001 through Q-060 across `pilot10`, `batch20`, and `batch30`).

Excludes legacy `dev_pilot.jsonl` placeholders (`12` items) from the formal benchmark.
Never automatically marks items as verified: requires explicit human reviewer
identification and inspection per question.

Usage:
  python3 -m research.data.annotation_cli progress
  python3 -m research.data.annotation_cli show Q-001
  python3 -m research.data.annotation_cli verify Q-001 --reviewer pragyan
  python3 -m research.data.annotation_cli interactive --split dev --reviewer pragyan
"""

import argparse
from collections import Counter
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from research.data.benchmark_schema import (
    AnnotationStatus,
    BenchmarkItem,
    EvidenceSufficiency,
    load_benchmark_jsonl,
    save_benchmark_jsonl,
)
from research.verification.schemas import DecisionType

QUESTIONS_DIR = Path(__file__).resolve().parent / "questions"
BENCHMARK_FILES = [
    QUESTIONS_DIR / "natural_questions_pilot10.jsonl",
    QUESTIONS_DIR / "natural_questions_batch20.jsonl",
    QUESTIONS_DIR / "natural_questions_batch30.jsonl",
]


def load_benchmark_batches() -> Tuple[Dict[Path, List[BenchmarkItem]], Dict[str, Path]]:
    by_file: Dict[Path, List[BenchmarkItem]] = {}
    qid_to_file: Dict[str, Path] = {}
    for p in BENCHMARK_FILES:
        if p.exists():
            items = load_benchmark_jsonl(str(p))
            by_file[p] = items
            for it in items:
                qid_to_file[it.question_id] = p
    return by_file, qid_to_file


def get_verification_progress() -> Dict[str, object]:
    by_file, _ = load_benchmark_batches()
    total = 0
    verified = 0
    unverified = 0
    by_split: Dict[str, Counter] = {}
    per_file: Dict[str, Dict[str, int]] = {}

    for p, items in by_file.items():
        st_c = Counter(it.annotation_status.value for it in items)
        per_file[p.name] = {
            "total": len(items),
            "verified": st_c.get(AnnotationStatus.VERIFIED.value, 0),
            "draft_unverified": st_c.get(AnnotationStatus.DRAFT_UNVERIFIED.value, 0),
        }
        for it in items:
            total += 1
            if it.annotation_status == AnnotationStatus.VERIFIED:
                verified += 1
            else:
                unverified += 1
            by_split.setdefault(it.split.value, Counter())[it.annotation_status.value] += 1

    return {
        "total_natural_questions": total,
        "verified": verified,
        "draft_unverified": unverified,
        "by_split": {s: dict(c) for s, c in sorted(by_split.items())},
        "by_file": per_file,
    }


def format_item_for_review(item: BenchmarkItem) -> str:
    lines = [
        "=" * 78,
        f"ID: {item.question_id}  | Split: {item.split.value}  | Group: {item.source_group}  | Status: {item.annotation_status.value}",
        f"Category: {item.category.value}  | Tags: {item.secondary_tags}  | VersionDiff: {item.version_difference}",
        f"Specs: {item.source_specs}  | Releases: {item.relevant_releases}  | Clauses: {item.gold_clause_ids}",
        "-" * 78,
        f"QUESTION:\n  {item.question}",
        f"EXPECTED ANSWER:\n  {item.expected_answer}",
        f"SUFFICIENCY: {item.evidence_sufficiency.value}  | EXPECTED BEHAVIOR: {item.expected_behavior.value}",
        "SOURCE PASSAGES:",
    ]
    for ev in item.evidence:
        lines.append(
            f"  [{ev.evidence_id}] TS {ev.ts_number} ({ev.release_version}) cl.{ev.clause_id} [chunk={ev.chunk_id}]:"
        )
        for ln in ev.text.splitlines():
            lines.append(f"    | {ln}")
    lines.append("ATOMIC GOLD CLAIMS & ATTRIBUTES:")
    for gc in item.gold_claims:
        lines.append(
            f"  - {gc.claim_id} [{gc.support_label.value}] (ev={gc.evidence_ids}, cl={gc.source_clause_id}, rel={gc.release_version}):"
        )
        lines.append(f"      {gc.text}")
        if gc.attributes:
            lines.append(f"      attrs={gc.attributes.model_dump(exclude_none=True)}")
    if item.version_difference_notes:
        lines.append(f"VERSION NOTES: {item.version_difference_notes}")
    if item.notes:
        lines.append(f"NOTES: {item.notes}")
    lines.append("=" * 78)
    return "\n".join(lines)


def verify_and_save_item(
    question_id: str,
    reviewer: str,
    expected_answer: Optional[str] = None,
    expected_behavior: Optional[DecisionType] = None,
    evidence_sufficiency: Optional[EvidenceSufficiency] = None,
    verified_quote: Optional[str] = None,
    notes: Optional[str] = None,
) -> BenchmarkItem:
    by_file, qid_to_file = load_benchmark_batches()
    if question_id not in qid_to_file:
        raise KeyError(f"Unknown question_id {question_id!r}")
    target_path = qid_to_file[question_id]
    items = by_file[target_path]
    updated_item: Optional[BenchmarkItem] = None

    new_list: List[BenchmarkItem] = []
    for it in items:
        if it.question_id != question_id:
            new_list.append(it)
            continue
        updates = {
            "annotation_status": AnnotationStatus.VERIFIED,
            "verified_by": reviewer.strip(),
        }
        if expected_answer is not None:
            updates["expected_answer"] = expected_answer
        if expected_behavior is not None:
            updates["expected_behavior"] = expected_behavior
        if evidence_sufficiency is not None:
            updates["evidence_sufficiency"] = evidence_sufficiency
        if verified_quote is not None:
            updates["verified_quote"] = verified_quote
        if notes is not None:
            updates["notes"] = notes
        updated_item = BenchmarkItem.model_validate({**it.model_dump(), **updates})
        new_list.append(updated_item)

    save_benchmark_jsonl(new_list, str(target_path))
    assert updated_item is not None
    return updated_item


def main() -> None:
    parser = argparse.ArgumentParser(description="Benchmark annotation verification workflow (Q-001 to Q-060).")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("progress", help="Show verified vs draft_unverified counts (safe across splits).")

    p_show = sub.add_parser("show", help="Display one question, source passage, and gold attributes.")
    p_show.add_argument("question_id")

    p_ver = sub.add_parser("verify", help="Explicitly mark one reviewed question as human-verified.")
    p_ver.add_argument("question_id")
    p_ver.add_argument("--reviewer", required=True, help="Human reviewer identifier (never LLM).")
    p_ver.add_argument("--expected-answer", default=None)
    p_ver.add_argument("--expected-behavior", choices=[d.value for d in DecisionType], default=None)
    p_ver.add_argument("--sufficiency", choices=[e.value for e in EvidenceSufficiency], default=None)
    p_ver.add_argument("--quote", default=None)
    p_ver.add_argument("--notes", default=None)

    p_int = sub.add_parser("interactive", help="Interactively review draft_unverified questions.")
    p_int.add_argument("--reviewer", required=True)
    p_int.add_argument("--split", choices=["dev", "calibration", "test"], default="dev")

    args = parser.parse_args()
    if args.cmd == "progress":
        prog = get_verification_progress()
        print(f"Total natural benchmark questions: {prog['total_natural_questions']}")
        print(f"  Verified:         {prog['verified']}")
        print(f"  Draft unverified: {prog['draft_unverified']}")
        print(f"  By split:         {prog['by_split']}")
        for fn, counts in prog["by_file"].items():
            print(f"  - {fn}: {counts}")
    elif args.cmd == "show":
        by_file, qid_to_file = load_benchmark_batches()
        path = qid_to_file.get(args.question_id)
        if not path:
            raise SystemExit(f"Question {args.question_id!r} not found.")
        item = next(it for it in by_file[path] if it.question_id == args.question_id)
        print(format_item_for_review(item))
    elif args.cmd == "verify":
        updated = verify_and_save_item(
            question_id=args.question_id,
            reviewer=args.reviewer,
            expected_answer=args.expected_answer,
            expected_behavior=DecisionType(args.expected_behavior) if args.expected_behavior else None,
            evidence_sufficiency=EvidenceSufficiency(args.sufficiency) if args.sufficiency else None,
            verified_quote=args.quote,
            notes=args.notes,
        )
        print(f"Marked {updated.question_id} as VERIFIED by {updated.verified_by!r}.")
    elif args.cmd == "interactive":
        by_file, _ = load_benchmark_batches()
        for path, items in by_file.items():
            for it in items:
                if it.split.value != args.split or it.annotation_status == AnnotationStatus.VERIFIED:
                    continue
                print(format_item_for_review(it))
                choice = input("[v]erify as shown, [s]kip, [q]uit > ").strip().lower()
                if choice == "v":
                    verify_and_save_item(it.question_id, reviewer=args.reviewer)
                    print(f"Saved {it.question_id} as VERIFIED.")
                elif choice == "q":
                    return


if __name__ == "__main__":
    main()
