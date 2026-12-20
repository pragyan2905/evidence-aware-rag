import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from research.verification.claim_extraction import extract_claims

UUID_1 = "123e4567-e89b-12d3-a456-426614174001"
UUID_2 = "123e4567-e89b-12d3-a456-426614174002"


def test_handoff_shared_subject_example():
    answer = "The UE supports feature X in Release 17 and uses parameter Y with a configured value of 100 ms."
    result = extract_claims(answer)

    texts = [c.text for c in result.claims]
    assert texts == [
        "The UE supports feature X in Release 17.",
        "The UE uses parameter Y with a configured value of 100 ms.",
    ]
    assert all(c.is_critical for c in result.claims)
    assert [c.claim_id for c in result.claims] == ["C1", "C2"]


def test_preserves_3gpp_clause_ids_decimals_and_abbreviations():
    answer = (
        f"According to TS 38.331 clause 5.3.3.7, the UE stops timer T300 at 3.5 GHz (e.g. FR1 band) [{UUID_1}]. "
        f"See also clause 5.3.5 for RRCReconfiguration details [{UUID_2}]."
    )
    result = extract_claims(answer)

    assert len(result.claims) == 2
    assert "38.331" in result.claims[0].text
    assert "5.3.3.7" in result.claims[0].text
    assert "3.5 GHz" in result.claims[0].text
    assert result.claims[0].inline_citations == [UUID_1]
    assert result.claims[1].inline_citations == [UUID_2]


def test_per_clause_citations_vs_sentence_final_citation():
    answer_per_clause = f"Timer T300 is 100 ms [{UUID_1}] and timer T319 is 200 ms [{UUID_2}]."
    res1 = extract_claims(answer_per_clause)
    assert len(res1.claims) == 2
    assert res1.claims[0].inline_citations == [UUID_1]
    assert res1.claims[1].inline_citations == [UUID_2]

    answer_shared = f"Timer T300 is 100 ms and timer T319 is 200 ms [{UUID_1}]."
    res2 = extract_claims(answer_shared)
    assert len(res2.claims) == 2
    assert res2.claims[0].inline_citations == [UUID_1]
    assert res2.claims[1].inline_citations == [UUID_1]


def test_citation_after_period_attaches_to_previous_sentence():
    answer = f"The UE stops timer T300. [{UUID_1}] The UE enters RRC_CONNECTED. [{UUID_2}]"
    result = extract_claims(answer)

    assert len(result.claims) == 2
    assert result.claims[0].inline_citations == [UUID_1]
    assert result.claims[1].inline_citations == [UUID_2]


def test_strips_disclaimers_and_preserves_non_citation_brackets():
    answer = (
        f"The UE uses parameter P [Note 1] with a value of 40 ms [{UUID_1}].\n\n"
        "[DISCLAIMER: This answer incorporates evidence retrieved from the live web via fallback search.]"
    )
    result = extract_claims(answer)

    assert len(result.claims) == 1
    assert "[Note 1]" in result.claims[0].text
    assert result.claims[0].inline_citations == [UUID_1]
    assert "DISCLAIMER" not in result.cleaned_answer


def test_does_not_fragment_noun_lists_or_headings():
    answer = (
        "## Overview\n"
        "Summary:\n"
        f"- The UE monitors timers T300 and T319 during setup [{UUID_1}].\n"
    )
    result = extract_claims(answer)

    assert len(result.claims) == 1
    assert result.claims[0].text == "The UE monitors timers T300 and T319 during setup."


def test_empty_answer_and_reproducibility():
    empty = extract_claims("   ")
    assert empty.claims == []
    assert empty.warnings

    sample = f"In Rel-17, the UE stops T300 upon RRCSetup; the UE moves to RRC_CONNECTED [{UUID_1}]."
    r1 = extract_claims(sample)
    r2 = extract_claims(sample)
    assert r1.model_dump() == r2.model_dump()
    # Confirm clean JSON serialization
    assert json.loads(r1.model_dump_json())["claims"][0]["claim_id"] == "C1"
