"""
Frozen Retrieval + `constrained_v3` Answer Generation & Blind Claim-Audit Exporter
for the Locked 20-Question Fresh Calibration Benchmark (`fresh_calibration_20_verified.jsonl`).

Strictly guarantees:
  1. Uses frozen local hybrid retrieval (Steps 02-07, strict_local=True, top_k=5,
     max_context_tokens=4000, enable_hyde=False, web_fallback=False).
  2. Uses the human-approved `constrained_v3` prompt with free-tier Gemini pacing.
  3. Extracts BOTH `legacy_v2` (`extract_claims`) and `v3.0` (`extract_claims_v3`)
     claims independently, keeping ZERO verifier predictions in blind packages/JSONLs
     and keeping all generated claims `draft_unverified`.
  4. Exports separate joint-coverage annotation templates (`legacy_v2` and `v3.0`).
  5. NEVER runs C01-C12 calibration or touches the 40 held-out test questions!
"""

import json
import os
import sys
import time
from pathlib import Path
from typing import Any, Dict, List

REPO_ROOT = Path(__file__).resolve().parents[2]
BACKEND_DIR = REPO_ROOT / "existing_application"
sys.path.insert(0, str(REPO_ROOT))
sys.path.insert(0, str(BACKEND_DIR))

from dotenv import load_dotenv
from core.schemas import GenerationResponse
from core.structured_llm import generate_structured
from research.data.benchmark_schema import AnnotationStatus, BenchmarkItem, load_benchmark_jsonl
from research.evaluation.joint_coverage import GoldClaimCoverageEntry, JointCoverageMappingFile
from research.experiments.baseline_cache import (
    CachedGenerationRecord,
    load_cached_generations_jsonl,
    run_retrieval_and_optional_generation,
    save_cached_generations_jsonl,
)
from research.v3.context_extractor import extract_claims_v3, v3_claim_hash
from research.v3.evaluation import LEGACY_EXTRACTION_VERSION, V3ClaimAnnotationRecord
from research.v3.generation_prompts import build_prompt_constrained_v3
from research.v3.schemas import EXTRACTION_VERSION
from research.verification.claim_extraction import extract_claims
from services.llm_gemini import GeminiGenerator


def _generate_with_backoff(gen: GeminiGenerator, prompt: str, context: List[Any], max_attempts: int = 5) -> GenerationResponse:
    wait_s = 6.0
    for attempt in range(1, max_attempts + 1):
        try:
            return generate_structured(
                generator=gen,
                prompt=prompt,
                response_model=GenerationResponse,
                max_retries=2,
                context=context,
            )
        except Exception as exc:
            msg = str(exc).lower()
            is_rate = ("429" in msg or "quota" in msg or "resource_exhausted" in msg or "rate" in msg)
            if attempt == max_attempts or not is_rate:
                raise
            print(f"  rate-limit/transient error ({exc}); sleeping {wait_s:.0f}s (attempt {attempt}/{max_attempts})...")
            time.sleep(wait_s)
            wait_s = min(60.0, wait_s * 1.8)
    raise RuntimeError("Unreachable")


def _export_blind_audit_files(
    items: List[BenchmarkItem],
    cached: List[CachedGenerationRecord],
    mode: str,  # "legacy_v2" | "v3.0"
    out_jsonl: Path,
    out_md: Path,
    out_jc: Path,
) -> int:
    item_by_id = {it.question_id: it for it in items}
    audit_rows: List[V3ClaimAnnotationRecord] = []
    jc_questions: Dict[str, List[GoldClaimCoverageEntry]] = {}
    md_lines = [
        f"# Blind Calibration Claim-Audit Package (`{mode}`, `n=20`, `draft_unverified`)",
        "",
        f"> **Extraction Version:** `{mode}` (strictly separated from `{LEGACY_EXTRACTION_VERSION if mode == EXTRACTION_VERSION else EXTRACTION_VERSION}`).",
        "> **Blind Rule:** Zero verifier predictions included. Judge every claim independently on `factually_correct` (`true|false|unknown`), `retrieved_evidence_supported` (`entailed|contradicted|not_stated|partially_supported|ambiguous`), `citation_supported` (`true|false`), `completeness_tag` (`essential_gold_match|supporting|auxiliary|header|unexpected_extra`), and `matched_gold_claim_id`.",
        "",
        "---",
        "",
    ]

    for rec in cached:
        it = item_by_id[rec.question_id]
        ev_by_cid = {c.metadata.chunk_id: c for c in rec.selected_evidence}

        if mode == LEGACY_EXTRACTION_VERSION:
            ext = extract_claims(rec.generated_answer)
            claim_tuples = [
                (c.claim_id, c.text, v3_claim_hash(c.text), None, None, list(c.inline_citations), None)
                for c in ext.claims
            ]
        else:
            ext = extract_claims_v3(rec.generated_answer)
            claim_tuples = [
                (c.claim_id, c.raw_text, c.claim_hash, c.span_start, c.span_end, list(dict.fromkeys(c.inline_citations + c.inherited_citations)), c.inherited_release)
                for c in ext.claims
            ]

        md_lines.extend([
            f"## `{it.question_id}` — `TS {', '.join(it.source_specs)}` (`{it.category.value}` | expected `{it.expected_behavior.value}`)",
            f"- **Question:** {it.question}",
            f"- **Gold Expected Answer:** {it.expected_answer}",
            "- **Gold Claims:**",
        ])
        jc_entries = []
        for gc in it.gold_claims:
            md_lines.append(f"  - `{gc.claim_id}` ({gc.support_label.value}): {gc.text}")
            jc_entries.append(GoldClaimCoverageEntry(gold_claim_id=gc.claim_id, sufficient_claim_sets=[], notes="pending_human_review"))
        jc_questions[it.question_id] = jc_entries

        md_lines.extend([
            f"- **Generated Answer (`{rec.generator_model}`, prompt `constrained_v3`):**",
            f"  > {rec.generated_answer}",
            f"- **Extracted Claims (`{mode}`, count=`{len(claim_tuples)}`):**",
        ])

        for cid, ctext, chash, s0, s1, cits, inh_rel in claim_tuples:
            audit_rows.append(
                V3ClaimAnnotationRecord(
                    question_id=it.question_id,
                    claim_id=cid,
                    claim_text=ctext,
                    claim_hash=chash,
                    extraction_version=mode,
                    span_start=s0,
                    span_end=s1,
                    factually_correct="unknown",
                    citation_supported=False,
                    completeness_tag="auxiliary",
                    matched_gold_claim_id=None,
                    annotation_status=AnnotationStatus.DRAFT_UNVERIFIED,
                    annotated_by="pending_human_verification",
                )
            )
            rel_note = f" | `inherited_release={inh_rel}`" if inh_rel else ""
            md_lines.append(f"  - **`{cid}`** (`cits={cits}`{rel_note}): {ctext}")
            md_lines.append("    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`")

        md_lines.append("- **Retrieved Evidence Chunks (`selected_evidence`):**")
        for idx, ch in enumerate(rec.selected_evidence, start=1):
            m = ch.metadata
            md_lines.append(f"  - **Chunk {idx}** `{m.chunk_id}` (`TS {m.ts_number}`, `{m.release_version}`, `cl.{m.clause_id}`):")
            md_lines.append("    ```text")
            md_lines.append(ch.text)
            md_lines.append("    ```")
        md_lines.extend(["", "---", ""])

    out_jsonl.parent.mkdir(parents=True, exist_ok=True)
    out_jsonl.write_text("\n".join(r.model_dump_json() for r in audit_rows) + "\n", encoding="utf-8")
    out_md.write_text("\n".join(md_lines), encoding="utf-8")

    jc_file = JointCoverageMappingFile(
        split="fresh_calibration",
        annotation_status=AnnotationStatus.DRAFT_UNVERIFIED,
        annotated_by="pending_human_verification",
        provenance_notes=f"Blank template generated from {mode} extraction on locked fresh_calibration_20_verified.jsonl.",
        questions=jc_questions,
    )
    out_jc.write_text(json.dumps(jc_file.model_dump(mode="json"), indent=2) + "\n", encoding="utf-8")
    return len(audit_rows)


def main() -> None:
    load_dotenv(REPO_ROOT / ".env")
    q_path = REPO_ROOT / "research" / "data" / "questions" / "fresh_calibration_20_verified.jsonl"
    items = load_benchmark_jsonl(str(q_path))
    assert len(items) == 20 and all(it.annotation_status == AnnotationStatus.VERIFIED for it in items)

    raw_dir = REPO_ROOT / "research" / "results" / "raw"
    ret_path = raw_dir / "fresh_calibration_20_retrieval_only.jsonl"
    gen_path = raw_dir / "fresh_calibration_20_generations.jsonl"

    # Stage 1: Frozen local hybrid retrieval (cached to JSONL)
    if ret_path.exists():
        ret_records = load_cached_generations_jsonl(str(ret_path))
        assert len(ret_records) == 20
        print(f"Loaded cached retrieval: {ret_path}")
    else:
        ret_records = run_retrieval_and_optional_generation(
            items=items,
            qdrant_path=str(REPO_ROOT / "qdrant_storage"),
            retrieval_only=True,
            enable_hyde=False,
            top_k=5,
            max_context_tokens=4000,
        )
        save_cached_generations_jsonl(ret_records, str(ret_path))
        print(f"Saved frozen retrieval cache: {ret_path}")

    # Stage 2: Constrained_v3 Gemini generation (resumable, cached)
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY missing in .env")
    gen = GeminiGenerator(api_key=api_key)

    existing: Dict[str, CachedGenerationRecord] = {}
    if gen_path.exists():
        for rec in load_cached_generations_jsonl(str(gen_path)):
            if rec.generated_answer and not rec.generated_answer.startswith("ERROR:"):
                existing[rec.question_id] = rec

    final_records: List[CachedGenerationRecord] = []
    calls = 0
    for idx, r_ret in enumerate(ret_records, start=1):
        if r_ret.question_id in existing:
            final_records.append(existing[r_ret.question_id])
            print(f"[{idx}/20] {r_ret.question_id}: cached generation")
            continue

        prompt = build_prompt_constrained_v3(r_ret.question, r_ret.selected_evidence)
        t0 = time.perf_counter()
        res = _generate_with_backoff(gen, prompt, r_ret.selected_evidence)
        gen_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        calls += 1

        rec = r_ret.model_copy(update={
            "generated_answer": (res.content or "").strip(),
            "citations": list(res.citations or []),
            "answered_from_general_knowledge": bool(res.answered_from_general_knowledge),
            "is_abstained_in_e0": bool(getattr(res, "is_abstained", False)),
            "generation_latency_ms": gen_ms,
            "generator_model": gen.model_name,
            "retrieval_config": {**(r_ret.retrieval_config or {}), "prompt_version": "constrained_v3"},
        })
        final_records.append(rec)
        # Checkpoint after every call
        save_cached_generations_jsonl(final_records, str(gen_path))
        print(f"[{idx}/20] {rec.question_id}: OK (len={len(rec.generated_answer)}, cits={len(rec.citations)}, gk={rec.answered_from_general_knowledge}, {gen_ms:.0f} ms)")
        if idx < len(ret_records):
            time.sleep(4.5)

    save_cached_generations_jsonl(final_records, str(gen_path))
    print(f"Saved {len(final_records)} calibration generations ({calls} new API calls) -> {gen_path}")

    # Stage 3: Export separate blind legacy_v2 and v3.0 claim audits + joint coverage templates
    gl_dir = REPO_ROOT / "research" / "data" / "gold_labels"
    n_leg = _export_blind_audit_files(
        items, final_records, LEGACY_EXTRACTION_VERSION,
        gl_dir / "fresh_calibration_legacy_claim_audit_draft.jsonl",
        REPO_ROOT / "fresh_calibration_legacy_claim_audit_package.md",
        gl_dir / "fresh_calibration_legacy_joint_coverage_template.json",
    )
    n_v3 = _export_blind_audit_files(
        items, final_records, EXTRACTION_VERSION,
        gl_dir / "fresh_calibration_v3_claim_audit_draft.jsonl",
        REPO_ROOT / "fresh_calibration_v3_claim_audit_package.md",
        gl_dir / "fresh_calibration_v3_joint_coverage_template.json",
    )
    print(f"Exported blind audits: legacy_v2={n_leg} claims | v3.0={n_v3} claims (ALL draft_unverified).")


if __name__ == "__main__":
    main()
