"""
Separate DEV-Only Generation Prompt Pilot (`orig_v1` vs `constrained_v3`).

Strictly capped at AT MOST 10 Gemini free-tier calls by reusing existing cached
`dev_e0_generations.jsonl` as `orig_v1` and generating `constrained_v3` once per
DEV question (`Q-001`–`Q-010`) using identical `dev_retrieval_only.jsonl` chunks.

Exports a blind A/B comparison package (`dev_prompt_blind_comparison.md`) with
randomized A/B ordering (mapping saved separately) — zero automatic selection!
"""

import json
import os
import random
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
BACKEND_DIR = REPO_ROOT / "existing_application"
sys.path.insert(0, str(REPO_ROOT))
sys.path.insert(0, str(BACKEND_DIR))

from dotenv import load_dotenv
from core.schemas import GenerationResponse
from core.structured_llm import generate_structured
from services.llm_gemini import GeminiGenerator
from research.experiments.baseline_cache import load_cached_generations_jsonl
from research.v3.generation_prompts import build_prompt_constrained_v3


def main() -> None:
    load_dotenv(REPO_ROOT / ".env")
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY missing in .env")

    orig_cache = load_cached_generations_jsonl(str(REPO_ROOT / "research" / "results" / "raw" / "dev_e0_generations.jsonl"))
    assert len(orig_cache) == 10

    out_jsonl = REPO_ROOT / "research" / "results" / "raw" / "dev_prompt_constrained_v3_generations.jsonl"
    done = {}
    if out_jsonl.exists():
        for line in out_jsonl.read_text(encoding="utf-8").splitlines():
            if line.strip():
                r = json.loads(line)
                if r.get("generated_answer") and "Error communicating" not in r["generated_answer"]:
                    done[r["question_id"]] = r

    gen = GeminiGenerator(api_key=api_key)
    model_name = gen.model_name
    records = []
    calls_made = 0

    for idx, rec in enumerate(orig_cache, start=1):
        if rec.question_id in done:
            records.append(done[rec.question_id])
            print(f"[{idx}/10] {rec.question_id}: cached")
            continue
        if calls_made >= 10:
            raise RuntimeError("Hard cap of 10 Gemini calls reached!")

        prompt = build_prompt_constrained_v3(rec.question, rec.selected_evidence)
        t0 = time.perf_counter()
        try:
            res = generate_structured(
                generator=gen,
                prompt=prompt,
                response_model=GenerationResponse,
                max_retries=2,
                context=rec.selected_evidence,
            )
            calls_made += 1
            ans = res.content or ""
            cits = list(res.citations or [])
            gk = bool(res.answered_from_general_knowledge)
        except Exception as exc:
            calls_made += 1
            ans = f"ERROR: {exc}"
            cits = []
            gk = False
        ms = round((time.perf_counter() - t0) * 1000.0, 2)
        row = {
            "question_id": rec.question_id,
            "question": rec.question,
            "prompt_version": "constrained_v3",
            "generator_model": model_name,
            "generated_answer": ans,
            "citations": cits,
            "answered_from_general_knowledge": gk,
            "generation_latency_ms": ms,
        }
        records.append(row)
        out_jsonl.write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in records) + "\n", encoding="utf-8")
        print(f"[{idx}/10] {rec.question_id}: OK (len={len(ans)}, cit={len(cits)}, gk={gk}, {ms:.0f} ms)")
        if idx < 10:
            time.sleep(5.0)

    # Build blind A/B comparison package (deterministic seed for reproducibility)
    rng = random.Random(20261228)
    blind_lines = [
        "# Blind DEV Generation Prompt Comparison (`orig_v1` vs `constrained_v3`, `n=10` DEV Questions)",
        "",
        "> **Blind Rule:** Order of `Response A` vs `Response B` is randomized per question. Key is saved separately in `research/results/raw/dev_prompt_blind_key.json`. Evaluate conciseness, requirement coverage, qualifier preservation, citation accuracy, and honesty on unresolved info.",
        "",
        "---",
        "",
    ]
    key_map = {}
    for orig, new_r in zip(orig_cache, records):
        if rng.random() < 0.5:
            a_lbl, b_lbl = "orig_v1", "constrained_v3"
            a_txt, b_txt = orig.generated_answer, new_r["generated_answer"]
        else:
            a_lbl, b_lbl = "constrained_v3", "orig_v1"
            a_txt, b_txt = new_r["generated_answer"], orig.generated_answer
        key_map[orig.question_id] = {"A": a_lbl, "B": b_lbl}
        blind_lines.extend([
            f"## {orig.question_id}",
            f"- **Question:** {orig.question}",
            "",
            "### Response A",
            a_txt,
            "",
            "### Response B",
            b_txt,
            "",
            "- **Human Preference:** `A` / `B` / `tie` | **Notes:** ",
            "",
            "---",
            "",
        ])

    blind_path = REPO_ROOT / "dev_prompt_blind_comparison.md"
    blind_path.write_text("\n".join(blind_lines), encoding="utf-8")
    key_path = REPO_ROOT / "research" / "results" / "raw" / "dev_prompt_blind_key.json"
    key_path.write_text(json.dumps(key_map, indent=2) + "\n", encoding="utf-8")
    print(f"Pilot done: {calls_made} new Gemini calls. Exported {blind_path} and key {key_path}")


if __name__ == "__main__":
    main()
