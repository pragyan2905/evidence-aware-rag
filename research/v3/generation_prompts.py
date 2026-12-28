"""
Versioned Generation Prompt Variants (`research/v3/generation_prompts.py`).

Separate intervention from verifier v3: compares original baseline prompt (`orig_v1`)
against an evidence-constrained prompt (`constrained_v3`) on identical DEV retrieved
evidence. Never mixed into primary verifier ablations.
"""

from typing import Sequence

PROMPT_VERSIONS = ("orig_v1", "constrained_v3")


def format_evidence_block(chunks: Sequence[object]) -> str:
    parts = []
    for ch in chunks:
        meta = getattr(ch, "metadata", None)
        cid = getattr(meta, "chunk_id", "unknown")
        ts = getattr(meta, "ts_number", "unknown")
        rel = getattr(meta, "release_version", "unknown")
        cl = getattr(meta, "clause_id", "")
        parts.append(f"--- EVIDENCE ID: {cid} [3GPP TS {ts} | {rel} | cl.{cl}] ---\n{getattr(ch, 'text', '')}\n")
    return "\n".join(parts) if parts else "[No specification chunks retrieved]"


def build_prompt_orig_v1(query: str, chunks: Sequence[object]) -> str:
    """Preserved baseline prompt matching `existing_application/pipeline/step11_generation.py`."""
    ev = format_evidence_block(chunks)
    return f"""You are an expert telecom 3GPP standards and wireless communication systems engineer.

A user asked: "{query}"

Retrieved evidence (from local 3GPP specifications or web fallback search):
{ev}

Task:
1. If the provided evidence contains relevant technical information, synthesize a comprehensive, rigorous answer. When citing specific evidence chunks, use the Evidence ID in brackets, like: [123e4567-e89b-12d3-a456-426614174000]. Do NOT combine brackets.
2. If the provided evidence is partial or does not fully cover all aspects of the user's question, synthesize a detailed answer using your domain knowledge and set "answered_from_general_knowledge" to true.
3. If unanswerable, leave "content" blank.

Return strictly valid JSON:
{{
  "content": "...",
  "citations": ["Evidence-UUID-1"],
  "needs_web_search": false,
  "answered_from_general_knowledge": false
}}
"""


def build_prompt_constrained_v3(query: str, chunks: Sequence[object]) -> str:
    """Evidence-constrained v3 prompt variant (concise, cited per claim, preserves qualifiers)."""
    ev = format_evidence_block(chunks)
    return f"""You are a rigorous 3GPP technical specification assistant. Answer ONLY from the retrieved evidence below.

Question: "{query}"

Retrieved evidence:
{ev}

Strict rules:
1. Be concise and direct. Address every requested subquestion explicitly; omit unnecessary background.
2. Do NOT use external knowledge. If any requested detail or external specification is missing from the retrieved evidence, explicitly state that it is unresolved/not in the provided evidence.
3. Preserve all exact conditions, exceptions ("unless", "except"), nested branches, and normative modality ("shall", "shall not", "should", "may", "can").
4. Explicitly state the 3GPP release (Rel-17 vs Rel-18) for every release-specific fact. Never mix releases.
5. Preserve exact numerical values, units, ranges, and inclusive/exclusive inequality boundaries.
6. Attach an inline Evidence ID in brackets directly to EVERY substantive sentence or bullet, e.g. [123e4567-e89b-12d3-a456-426614174000]. Do NOT fabricate or combine unrelated IDs.

Return strictly valid JSON:
{{
  "content": "Concise evidence-grounded answer with inline [uuid] per substantive claim",
  "citations": ["Evidence-UUID-1"],
  "needs_web_search": false,
  "answered_from_general_knowledge": false
}}
"""


def build_prompt(version: str, query: str, chunks: Sequence[object]) -> str:
    if version == "orig_v1":
        return build_prompt_orig_v1(query, chunks)
    if version == "constrained_v3":
        return build_prompt_constrained_v3(query, chunks)
    raise ValueError(f"Unknown prompt version {version!r}; expected one of {PROMPT_VERSIONS}")
