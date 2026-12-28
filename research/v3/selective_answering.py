"""
B5 / Section 2F: Dependency-Aware, Requirement-Driven Selective Answering.

Replaces rigid global `min_supported_ratio == 1.0`:
  - FULL ANSWER (`answer`): All requested requirements (and dependency closure) verified.
  - PARTIAL ANSWER (`partial_answer`): >=1 independently meaningful requested requirement
    verified with complete dependencies; unresolved requirements explicitly disclosed.
  - ABSTAIN (`abstain`): No meaningful requested requirement verified, OR retaining any
    subset would detach conditions/exceptions/units/releases/else-branches.

Deterministic extractive reconstruction only (zero extra LLM calls).
Maintains full claim -> evidence traceability.
"""

from typing import Dict, List, Set

from research.v3.schemas import (
    ClaimRole,
    RequirementParseResult,
    V3Claim,
    V3ClaimVerification,
    V3ConfigPolicy,
    V3DecisionType,
    V3SelectiveAnswer,
)


from research.verification.version_check import extract_releases_from_text


def _dependency_closure(start_ids: Set[str], claim_by_id: Dict[str, V3Claim]) -> Set[str]:
    """Computes full transitive dependency closure so conditions/exceptions/headers never detach."""
    closure: Set[str] = set()
    stack = list(start_ids)
    while stack:
        cid = stack.pop()
        if cid in closure or cid not in claim_by_id:
            continue
        closure.add(cid)
        cl = claim_by_id[cid]
        for dep in cl.depends_on_claim_ids:
            if dep not in closure:
                stack.append(dep)
        if cl.parent_context_claim_id and cl.parent_context_claim_id not in closure:
            stack.append(cl.parent_context_claim_id)
    return closure


def decide_selective_answer_v3(
    req_result: RequirementParseResult,
    claims: List[V3Claim],
    verifications: List[V3ClaimVerification],
    policy: V3ConfigPolicy,
) -> V3SelectiveAnswer:
    """Applies requirement- & dependency-aware selective answering over verified claims."""
    if not claims or not verifications:
        return V3SelectiveAnswer(
            decision=V3DecisionType.ABSTAIN,
            emitted_text="",
            unresolved_requirement_ids=[r.requirement_id for r in req_result.requirements],
            reason="empty_extraction_no_verifiable_claims",
        )

    claim_by_id = {c.claim_id: c for c in claims}
    ver_by_id = {v.claim_id: v for v in verifications}

    # Check which claims are acceptable (unsupported auxiliary claims are ALWAYS droppable
    # unless required inside an essential claim's dependency closure).
    accepted_ids = {v.claim_id for v in verifications if v.accepted_for_retention}

    # Partition essential & role-uncertain claims
    uncertain_role_ids = {c.claim_id for c in claims if c.role == ClaimRole.ROLE_UNCERTAIN}

    # Check each requirement unit: covered iff >=1 mapped essential claim is accepted,
    # its entire dependency closure is accepted (no detached condition/exception/parent!),
    # AND for explicit multi-release comparisons every requested release is covered.
    covered_reqs: List[str] = []
    unresolved_reqs: List[str] = []
    retained_ids: Set[str] = set()

    for req in req_result.requirements:
        mapped_claims = [c.claim_id for c in claims if req.requirement_id in c.mapped_requirement_ids and c.role == ClaimRole.ESSENTIAL]
        valid_for_req: Set[str] = set()
        for cid in mapped_claims:
            cl_closure = _dependency_closure({cid}, claim_by_id)
            if all(dc in accepted_ids or claim_by_id[dc].is_header_like for dc in cl_closure if dc in claim_by_id):
                # Allow non-substantive headers through dependency closure without blocking
                valid_for_req.update(cl_closure)
        req_rels = req.releases if len(req.releases) >= 2 else (req_result.requested_releases if req.is_comparison and len(req_result.requested_releases) >= 2 else [])
        if valid_for_req and req.is_comparison and len(req_rels) >= 2:
            covered_rels: Set[str] = set()
            for cid in valid_for_req:
                cl = claim_by_id[cid]
                covered_rels.update(extract_releases_from_text(cl.raw_text))
                if cl.inherited_release:
                    covered_rels.add(cl.inherited_release)
            if not set(req_rels).issubset(covered_rels):
                valid_for_req.clear()
        if valid_for_req:
            covered_reqs.append(req.requirement_id)
            retained_ids.update(valid_for_req)
        else:
            unresolved_reqs.append(req.requirement_id)

    # Reject dangling `else`/`otherwise` branches whose sibling antecedent failed
    for cid in list(retained_ids):
        cl = claim_by_id[cid]
        if cl.branch_group_id and any(dep not in retained_ids and dep not in accepted_ids for dep in cl.depends_on_claim_ids):
            retained_ids.discard(cid)

    # Also drop unsupported headers that aren't needed by any retained claim
    retained_ordered = [c.claim_id for c in claims if c.claim_id in retained_ids and not (c.is_header_like and c.claim_id not in {p for x in retained_ids for p in claim_by_id[x].depends_on_claim_ids})]
    dropped_ordered = [c.claim_id for c in claims if c.claim_id not in retained_ordered]

    # Auxiliary-only protection: never emit a response with ZERO covered requirements!
    if not covered_reqs or not retained_ordered:
        return V3SelectiveAnswer(
            decision=V3DecisionType.ABSTAIN,
            emitted_text="",
            retained_claim_ids=[],
            dropped_claim_ids=[c.claim_id for c in claims],
            covered_requirement_ids=[],
            unresolved_requirement_ids=[r.requirement_id for r in req_result.requirements],
            reason="no_verified_essential_requirement_with_intact_dependencies",
        )

    # Check if ALL requirements (and any uncertain-role claims if policy requires) are covered
    unaccepted_uncertain = [cid for cid in uncertain_role_ids if cid not in accepted_ids]
    all_reqs_ok = (len(unresolved_reqs) == 0) and (not policy.require_all_roles_if_uncertain or not unaccepted_uncertain)

    trace_map = {cid: list(ver_by_id[cid].evidence_ids) for cid in retained_ordered if cid in ver_by_id}
    lines = []
    for cid in retained_ordered:
        cl = claim_by_id[cid]
        cits = ver_by_id[cid].evidence_ids if cid in ver_by_id else []
        cit_str = (" " + " ".join(f"[{eid}]" for eid in cits)) if cits else ""
        lines.append(f"{cl.raw_text}{cit_str}")

    if all_reqs_ok:
        return V3SelectiveAnswer(
            decision=V3DecisionType.ANSWER,
            emitted_text="\n".join(lines),
            retained_claim_ids=retained_ordered,
            dropped_claim_ids=dropped_ordered,
            covered_requirement_ids=covered_reqs,
            unresolved_requirement_ids=[],
            traceability_map=trace_map,
            reason="all_required_information_and_dependencies_verified",
        )

    if not policy.allow_partial_answer:
        return V3SelectiveAnswer(
            decision=V3DecisionType.ABSTAIN,
            emitted_text="",
            retained_claim_ids=[],
            dropped_claim_ids=[c.claim_id for c in claims],
            covered_requirement_ids=covered_reqs,
            unresolved_requirement_ids=unresolved_reqs,
            reason="partial_answer_disabled_and_some_requirements_unresolved",
        )

    unresolved_notes = [
        f"Unresolved requirement {r.requirement_id}: {r.text}"
        for r in req_result.requirements
        if r.requirement_id in unresolved_reqs
    ]
    if unaccepted_uncertain and policy.require_all_roles_if_uncertain:
        unresolved_notes.append(f"Unverified potentially relevant claim(s): {', '.join(sorted(unaccepted_uncertain))}")
    emitted = "\n".join(lines) + "\n\nUnresolved / not verified from retrieved evidence:\n" + "\n".join(f"- {n}" for n in unresolved_notes)
    return V3SelectiveAnswer(
        decision=V3DecisionType.PARTIAL_ANSWER,
        emitted_text=emitted,
        retained_claim_ids=retained_ordered,
        dropped_claim_ids=dropped_ordered,
        covered_requirement_ids=covered_reqs,
        unresolved_requirement_ids=unresolved_reqs,
        unresolved_notes=unresolved_notes,
        traceability_map=trace_map,
        reason="subset_of_requirements_verified_with_explicit_unresolved_disclosure",
    )
