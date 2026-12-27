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


def test_preserves_q002_trailing_compound_condition():
    # Regression test: Q-002 trailing "when A, B, and C" must NOT split C off as an independent claim
    q2_ans = (
        "A RedCap UE with 1 Rx branch shall start timer T321 with the timer value set to 6 seconds "
        "for the measId when reportType is reportCGI, the measObject concerns NR FR2, and "
        f"useAutonomousGaps is included [{UUID_1}][{UUID_2}]."
    )
    res = extract_claims(q2_ans)
    assert len(res.claims) == 1
    assert "when reportType is reportCGI" in res.claims[0].text
    assert "useAutonomousGaps is included" in res.claims[0].text
    assert res.claims[0].inline_citations == [UUID_1, UUID_2]


def test_preserves_q010_leading_compound_condition_and_release_scope():
    # Regression test: Q-010 compound "when T316 is running ... and RLF-Report ... is supported, the UE ..."
    q10_ans = (
        "In Rel-17 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception, "
        f"the UE clears VarRLF-Report unconditionally [{UUID_1}]. "
        "In Rel-18 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception and "
        "RLF-Report for fast MCG recovery is supported, the UE sets elapsedTimeT316 and pSCellId in "
        f"VarRLF-Report rather than clearing it [{UUID_2}]."
    )
    res = extract_claims(q10_ans)
    assert len(res.claims) == 2
    assert "In Rel-17 TS 38.331 clause 5.4.3.3" in res.claims[0].text
    assert "when T316 is running" in res.claims[0].text
    assert "In Rel-18 TS 38.331 clause 5.4.3.3" in res.claims[1].text
    assert "when T316 is running" in res.claims[1].text
    assert "RLF-Report for fast MCG recovery is supported" in res.claims[1].text
    assert "rather than clearing it" in res.claims[1].text


def test_preserves_scope_modal_and_exceptions_across_conditional_statements():
    # Leading conditional + modal shared-subject action split preserves BOTH condition & modal
    ans_shared = f"When T316 is running, the UE shall stop timer T316 and clear VarRLF-Report [{UUID_1}]."
    res_shared = extract_claims(ans_shared)
    for cl in res_shared.claims:
        assert "When T316 is running" in cl.text
        assert "shall" in cl.text

    # Exceptions ("unless") and compound ", while" guards are never detached
    ans_exc = (
        f"The UE shall release the RRC connection, unless T311 is running [{UUID_1}]. "
        f"If T310 expires, the UE shall initiate re-establishment, while T300 is not running [{UUID_2}]."
    )
    res_exc = extract_claims(ans_exc)
    assert len(res_exc.claims) == 2
    assert "unless T311 is running" in res_exc.claims[0].text
    assert "while T300 is not running" in res_exc.claims[1].text


def test_preserves_bullet_intro_numbered_clause_lists_and_conjoined_entities():
    # Q-003 style bullet list inherits shared introductory context
    q3_ans = (
        'According to 3GPP TS 38.211 Release 17 clause 6.3.3.2 ("Mapping to physical resources"), '
        "for the purpose of slot numbering in the PRACH tables, the following subcarrier spacings must be assumed:\n"
        f"- 15 kHz for FR1 [{UUID_1}]\n"
        f"- 60 kHz for FR2 [{UUID_1}]"
    )
    res_q3 = extract_claims(q3_ans)
    assert len(res_q3.claims) == 2
    assert all("3GPP TS 38.211 Release 17 clause 6.3.3.2" in c.text for c in res_q3.claims)
    assert "15 kHz for FR1" in res_q3.claims[0].text
    assert "60 kHz for FR2" in res_q3.claims[1].text

    # Q-006 style numbered clause list + compound OR/AND condition + unless exception stays intact
    q6_ans = (
        "According to 3GPP TS 38.212 Release 17 clause 6.3.1 for PUCCH formats 2/3/4, "
        "clauses 6.3.1.1, 6.3.1.4, and 6.3.1.6 apply by assuming that the higher layer parameter "
        "uci-MuxWithDiffPrio is not configured, or uci-MuxWithDiffPrio is configured and the UCIs "
        f"for transmission on a PUCCH are of the same priority index, unless stated otherwise [{UUID_1}]."
    )
    res_q6 = extract_claims(q6_ans)
    assert len(res_q6.claims) == 1
    assert "6.3.1.1, 6.3.1.4, and 6.3.1.6" in res_q6.claims[0].text
    assert "unless stated otherwise" in res_q6.claims[0].text

    # Q-008 & Q-009 style conjoined message types / NP modifiers are NOT fragmented
    q8_ans = (
        "Furthermore, this RRC message segmentation is specifically applicable only to "
        f"RRCReconfiguration and RRCResume messages in this release [{UUID_1}]."
    )
    res_q8 = extract_claims(q8_ans)
    assert len(res_q8.claims) == 1
    assert "RRCReconfiguration and RRCResume messages" in res_q8.claims[0].text

    q9_ans = (
        "TS 38.133 specifies the default timing advance offset based on the frequency band "
        "and duplex mode (such as 0 for most FR1/FR2 TDD/FDD cases unless specific default values "
        "are mandated for certain operation modes)."
    )
    res_q9 = extract_claims(q9_ans)
    assert len(res_q9.claims) == 1
    assert "frequency band and duplex mode" in res_q9.claims[0].text

    # Q-010 style adverb + verb preserves conditional antecedent & subject
    q10_list = (
        f"According to 3GPP TS 38.331 clause 5.4.3.3, capabilities matter [{UUID_1}]. Specifically:\n\n"
        "1. If the UE does not support RLF-Report for fast MCG recovery, the UE stops timer T316 "
        f"and unconditionally clears the information included in VarRLF-Report [{UUID_1}]."
    )
    res_q10 = extract_claims(q10_list)
    assert len(res_q10.claims) == 3
    assert "If the UE does not support RLF-Report for fast MCG recovery, the UE unconditionally clears the information included in VarRLF-Report" in res_q10.claims[2].text
