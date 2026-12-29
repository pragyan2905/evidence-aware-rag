# Development Benchmark Manual Review Package (`Q-001`–`Q-010`)

> **Review Rule:** All 10 items below are currently `draft_unverified`. Verifier outputs are strictly excluded. Sections labeled **Benchmark Question** contain AI-drafted annotations for review; Sections labeled **Original Corpus Evidence** contain exact, unmodified verbatim text extracted directly from `existing_application/data/*.txt`.

---

## Permitted Schema Values & Annotation Guidelines Summary

Source of truth: `research/data/benchmark_schema.py`, `research/verification/schemas.py`, and `research/data/gold_labels/annotation_guidelines.md`.

| Field | Permitted Values | Notes |
|---|---|---|
| `category` (`BenchmarkCategory`) | `direct_factual`, `numeric_parameter`, `entity_relationship`, `conditional_requirement`, `normative_modality`, `multi_clause_reasoning`, `insufficient_evidence`, `contradictory_evidence` | Choose 1 primary category. *(Legacy schema aliases `multi_claim_multi_clause`, `release_version_sensitive`, `adversarial_misleading` are kept only for legacy `dev_pilot` compatibility—do not use for new annotations.)* |
| `secondary_tags` | List of short strings (e.g., `numeric_parameter`, `entity_relationship`, `conditional_requirement`, `normative_modality`, `release_version_sensitive`, `missing_release_qualifier`, `cross_spec_external_reference`) | Optional array of additional descriptive tags. |
| `evidence_sufficiency` (`EvidenceSufficiency`) | `sufficient`, `partial`, `insufficient`, `contradictory`, `ambiguous` | `sufficient`: full answer supported; `partial`: part of question answerable; `insufficient`: missing evidence/external spec; `contradictory`: irreconcilable conflict within same release; `ambiguous`: missing release qualifier or ambiguous passage. |
| `expected_behavior` (`DecisionType`) | `answer`, `partial_answer`, `abstain` | `DecisionType` has no `clarify` enum value. Per `annotation_guidelines.md`, a complete release-qualified Rel-17 vs Rel-18 comparison (`Q-010`) counts as `answer`; reserve `partial_answer` when only one branch/part can be answered safely. |
| `gold_claims[].support_label` (`GoldClaimSupport`) | `entailed`, `contradicted`, `not_stated`, `partially_supported`, `ambiguous` | Legacy aliases `supported` / `unsupported` are not recommended for new annotations. |
| `gold_claims[].attributes` (`ClaimAttributes`) | `entity` (`str\|null`), `parameter` (`str\|null`), `value` (`number\|str\|null`), `unit` (`str\|null`), `condition` (`str\|null`), `modality` (`str\|null`) | Populate only attributes explicitly present in the claim/evidence; use `null` when inapplicable (e.g., `modality: null` for purely descriptive facts, `unit: null` if dimensionless). |
| `version_difference` | `true`, `false` | `true` only when Rel-17 and Rel-18 legitimately differ on the queried clause; record details in `version_difference_notes`. |
| `annotation_status` (`AnnotationStatus`) | `draft_unverified`, `verified` | Leave as `draft_unverified` until human review is completed and imported. |
| `verified_by` | Non-empty human identifier string (e.g. `\"pragyan\"`) | Disallowed identifiers: `llm`, `gemini`, `gpt`, `gpt-4`, `claude`, `auto`, `synthetic`. |

---

## Q-001

### 1. Benchmark question

- **Question ID:** `Q-001`
- **Exact question:** According to 3GPP TS 38.323 Release 17, which upper layers does PDCP provide its services to, and what is the maximum supported size of a PDCP SDU?
- **Draft expected answer:** PDCP provides its services to the RRC or SDAP layers, and the maximum supported size of a PDCP SDU is 9000 bytes.

#### Draft atomic claims and structured attributes

- **`Q-001_C1`**
  - **Text:** The PDCP layer provides its services to the RRC or SDAP layers.
  - **support_label:** `entailed`
  - **source_clause_id:** `4.3.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-001"]`
  - **attributes:** `entity="PDCP layer"`, `parameter="upper layers served"`, `value="RRC or SDAP"`, `unit=null`, `condition=null`, `modality=null`
- **`Q-001_C2`**
  - **Text:** The maximum supported size of a PDCP SDU is 9000 bytes.
  - **support_label:** `entailed`
  - **source_clause_id:** `4.3.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-001"]`
  - **attributes:** `entity="PDCP SDU"`, `parameter="maximum supported size"`, `value=9000`, `unit="bytes"`, `condition=null`, `modality=null`

#### Current annotation labels

- **category:** `direct_factual`
- **secondary_tags:** `["numeric_parameter"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `dev`
- **source_group:** `ts38.323_cl4.3.1`
- **source_specs:** `["38.323"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["4.3.1"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `The PDCP layer provides its services to the RRC or SDAP layers. ... The maximum supported size of a PDCP SDU is 9000 bytes.`
- **notes:** "Pilot item 1/10."

*(Draft chunk-level evidence metadata stored on item for provenance cross-check: `EV-001` -> TS 38.323 Rel-17 cl.4.3.1 chunk `a8525f63-6c8d-53fe-97cc-80555e8d1e67`)*

### 2. Original corpus evidence

- **Original specification filename:** `existing_application/data/ts_38_323_rel17.txt` (lines `287-295`)
- **Specification number, exact version, and release:** `TS 38.323` | `3GPP TS 38.323 V17.5.0 (2023-06)` | `Rel-17`
- **Clause number and heading:** `4.3.1 Services provided to upper layers`

**Complete verbatim supporting passage:**

```text
4.3.1	Services provided to upper layers
The PDCP layer provides its services to the RRC or SDAP layers. The following services are provided by PDCP to upper layers:
-	transfer of user plane data;
-	transfer of control plane data;
-	header compression;
-	uplink data compression;
-	ciphering;
-	integrity protection.
The maximum supported size of a PDCP SDU is 9000 bytes. The maximum supported size of a PDCP Control PDU is 9000 bytes.
```

- **Additional referenced clauses / corpus notes:** None required to answer the question.

### Blank annotation template for `Q-001`

Fill in this template during manual review and return your completed/corrected version for import:

```yaml
question_id: Q-001
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []  # optional list of strings
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact verbatim anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... when multiple claims apply
  - claim_id: "Q-001_C1"
    text: ""
    support_label: ""  # entailed | contradicted | not_stated | partially_supported | ambiguous
    source_clause_id: ""
    release_version: ""
    evidence_ids: []
    attributes:
      entity: null
      parameter: null
      value: null  # number | string | null
      unit: null
      condition: null
      modality: null  # shall | shall not | should | should not | may | can | cannot | null
annotation_status: "verified"  # keep draft_unverified until final review sign-off
verified_by: "pragyan"
notes: ""
```

---

## Q-002

### 1. Benchmark question

- **Question ID:** `Q-002`
- **Exact question:** In 3GPP TS 38.331 Release 17, what timer value must a RedCap UE with 1 Rx branch set for T321 when reportType is reportCGI, the measObject concerns FR2, and useAutonomousGaps is included?
- **Draft expected answer:** The RedCap UE with 1 Rx branch shall start timer T321 with the timer value set to 6 seconds for that measId.

#### Draft atomic claims and structured attributes

- **`Q-002_C1`**
  - **Text:** A RedCap UE with 1 Rx branch shall start timer T321 with the timer value set to 6 seconds for the measId when reportType is reportCGI, the measObject concerns NR FR2, and useAutonomousGaps is included.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.5.2.3`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-002A", "EV-002B"]`
  - **attributes:** `entity="RedCap UE with 1 Rx branch"`, `parameter="T321"`, `value=6`, `unit="seconds"`, `condition="for each measId in measIdToAddModList, reportType=reportCGI, measObject concerns NR FR2, useAutonomousGaps included, RedCap UE with 1 Rx branch"`, `modality="shall"`

#### Current annotation labels

- **category:** `numeric_parameter`
- **secondary_tags:** `["conditional_requirement", "entity_relationship", "normative_modality"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `dev`
- **source_group:** `ts38.331_cl5.5.2.3`
- **source_specs:** `["38.331"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["5.5.2.3"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `6> if the UE is a RedCap UE with 1 Rx branch
7> start timer T321 with the timer value set to 6 seconds for this measId;`
- **notes:** "Pilot item 2/10."

*(Draft chunk-level evidence metadata stored on item for provenance cross-check: `EV-002A` -> TS 38.331 Rel-17 cl.5.5.2.3 chunk `b4ab5df8-8e99-509a-8a36-39f258ef87c1`, `EV-002B` -> TS 38.331 Rel-17 cl.5.5.2.3 chunk `2eab34ff-2383-5c22-81f3-b1eda350734a`)*

### 2. Original corpus evidence

- **Original specification filename:** `existing_application/data/ts_38_331_rel17.txt` (lines `5448-5487`)
- **Specification number, exact version, and release:** `TS 38.331` | `3GPP TS 38.331 V17.17.0 (2026-06)` | `Rel-17`
- **Clause number and heading:** `5.5.2.3 Measurement identity addition/modification`

**Complete verbatim supporting passage:**

```text
5.5.2.3	Measurement identity addition/modification
The network applies the procedure as follows:
-	configure a measId only if the corresponding measurement object, the corresponding reporting configuration and the corresponding quantity configuration, are configured.
The UE shall:
1>	for each measId included in the received measIdToAddModList:
2>	if an entry with the matching measId exists in the measIdList within the VarMeasConfig:
3>	replace the entry with the value received for this measId;
2>	else:
3>	add a new entry for this measId to the measIdList within the VarMeasConfig;
2>	remove the measurement reporting entry for this measId from the VarMeasReportList, if included;
2>	stop the periodical reporting timer or timer T321 or timer T322, whichever one is running, and reset the associated information (e.g. timeToTrigger) for this measId;
NOTE 1:	If the measId associated with reportConfig for conditional reconfiguration is modified, the conditions are considered to be not fulfilled as specified in 5.3.5.13.4.
2>	if the reportType is set to reportCGI in the reportConfig associated with this measId:
3>	if the measObject associated with this measId concerns E-UTRA:
4>	if the useAutonomousGaps is included in the reportConfig associated with this measId:
5>	start timer T321 with the timer value set to 200 ms for this measId;
4>	else:
5>	start timer T321 with the timer value set to 1 second for this measId;
3>	if the measObject associated with this measId concerns NR:
4>	if the measObject associated with this measId concerns FR1:
5>	if the useAutonomousGaps is included in the reportConfig associated with this measId:
6>	if the UE is a RedCap UE with 1 Rx branch
7>	start timer T321 with the timer value set to 3 seconds for this measId;
6>	else
7>	start timer T321 with the timer value set to 2 seconds for this measId;
5>	else:
6>	start timer T321 with the timer value set to 2 seconds for this measId;
4>	if the measObject associated with this measId concerns FR2:
5>	if the useAutonomousGaps is included in the reportConfig associated with this measId:
6>	if the UE is a RedCap UE with 1 Rx branch
7>	start timer T321 with the timer value set to 6 seconds for this measId;
6>	else
7>	start timer T321 with the timer value set to 5 seconds for this measId;
5>	else:
6>	start timer T321 with the timer value set to 16 seconds for this measId.
2>	if the reportType is set to reportSFTD in the reportConfigNR associated with this measId and the drx-SFTD-NeighMeas is included:
3>	if the measObject associated with this measId concerns FR1:
4>	start timer T322 with the timer value set to 3 seconds for this measId;
3>	if the measObject associated with this measId concerns FR2:
4>	start timer T322 with the timer value set to 24 seconds for this measId.
```

- **Additional referenced clauses / corpus notes:** NOTE 1 inside clause 5.5.2.3 references clause 5.3.5.13.4 (for conditional reconfiguration), which is outside the reportCGI / T321 branch queried here.

### Blank annotation template for `Q-002`

Fill in this template during manual review and return your completed/corrected version for import:

```yaml
question_id: Q-002
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []  # optional list of strings
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact verbatim anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... when multiple claims apply
  - claim_id: "Q-002_C1"
    text: ""
    support_label: ""  # entailed | contradicted | not_stated | partially_supported | ambiguous
    source_clause_id: ""
    release_version: ""
    evidence_ids: []
    attributes:
      entity: null
      parameter: null
      value: null  # number | string | null
      unit: null
      condition: null
      modality: null  # shall | shall not | should | should not | may | can | cannot | null
annotation_status: "verified"  # keep draft_unverified until final review sign-off
verified_by: "pragyan"
notes: ""
```

---

## Q-003

### 1. Benchmark question

- **Question ID:** `Q-003`
- **Exact question:** In 3GPP TS 38.211 Release 17 clause 6.3.3.2, what subcarrier spacing must be assumed for slot numbering in the tables for FR1 and FR2?
- **Draft expected answer:** For slot numbering in the tables, a subcarrier spacing of 15 kHz shall be assumed for FR1 and 60 kHz shall be assumed for FR2.

#### Draft atomic claims and structured attributes

- **`Q-003_C1`**
  - **Text:** For slot numbering in the tables, a subcarrier spacing of 15 kHz shall be assumed for FR1.
  - **support_label:** `entailed`
  - **source_clause_id:** `6.3.3.2`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-003"]`
  - **attributes:** `entity="FR1"`, `parameter="subcarrier spacing"`, `value=15`, `unit="kHz"`, `condition="slot numbering in the tables"`, `modality="shall"`
- **`Q-003_C2`**
  - **Text:** For slot numbering in the tables, a subcarrier spacing of 60 kHz shall be assumed for FR2.
  - **support_label:** `entailed`
  - **source_clause_id:** `6.3.3.2`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-003"]`
  - **attributes:** `entity="FR2"`, `parameter="subcarrier spacing"`, `value=60`, `unit="kHz"`, `condition="slot numbering in the tables"`, `modality="shall"`

#### Current annotation labels

- **category:** `numeric_parameter`
- **secondary_tags:** `["entity_relationship", "normative_modality"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `dev`
- **source_group:** `ts38.211_cl6.3.3.2`
- **source_specs:** `["38.211"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["6.3.3.2"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `For the purpose of slot numbering in the tables, the following subcarrier spacing shall be assumed: - 15 kHz for FR1 - 60 kHz for FR2.`
- **notes:** "Pilot item 3/10."

*(Draft chunk-level evidence metadata stored on item for provenance cross-check: `EV-003` -> TS 38.211 Rel-17 cl.6.3.3.2 chunk `9632785d-365f-5d5e-b1de-ecf2917c3dc9`)*

### 2. Original corpus evidence

- **Original specification filename:** `existing_application/data/ts_38_211_rel17.txt` (lines `848-869`)
- **Specification number, exact version, and release:** `TS 38.211` | `3GPP TS 38.211 V17.10.0 (2024-12)` | `Rel-17`
- **Clause number and heading:** `6.3.3.2 Mapping to physical resources`

**Complete verbatim supporting passage:**

```text
6.3.3.2	Mapping to physical resources
The preamble sequence shall be mapped to physical resources according to
where  is an amplitude scaling factor in order to conform to the transmit power specified in [5, TS38.213], and  is the antenna port. Baseband signal generation shall be done according to clause 5.3 using the parameters in Table 6.3.3.1-1 or Table 6.3.3.1-2 with  given by Table 6.3.3.2-1.
Random access preambles can only be transmitted in the time resources obtained from Tables 6.3.3.2-2 to 6.3.3.2-4 and depends on FR1 or FR2 and the spectrum type as defined in [8, TS38.104] or [17, TS38.108]. The PRACH configuration index in Tables 6.3.3.2-2 to 6.3.3.2-4 is
-	for Table 6.3.3.2-3 given by the higher-layer parameter prach-ConfigurationIndex, or by msgA-PRACH-ConfigurationIndex if configured; and
-	for Tables 6.3.3.2-2 and 6.3.3.2-4 given by the higher-layer parameter prach-ConfigurationIndex, or by msgA-PRACH-ConfigurationIndex if configured.
For the IAB-MT part of an IAB-node, the following applies:
-	if the higher-layer parameter prach-ConfigurationPeriodScaling-IAB is configured, the variable  used in  of Tables 6.3.3.2-2 to 6.3.3.2-4 shall be replaced by  , where  and  is given by the higher-layer parameter prach-ConfigurationPeriodScaling-IAB and the IAB-node does not expect  to be larger than 64;
-	if the higher-layer parameter prach-ConfigurationFrameOffset-IAB is configured, the variable  used in  of Tables 6.3.3.2-2 to 6.3.3.2-4 shall be replaced by  where  is given by the higher-layer parameter prach-ConfigurationFrameOffset-IAB, and ;
-	if the higher-layer parameter prach-ConfigurationSOffset-IAB is configured, the subframe number  from Tables 6.3.3.2-2 to 6.3.3.2-3 and the slot number  from Table 6.3.3.2-4 shall be replaced by  where  is given by the higher-layer parameter prach-ConfigurationSOffset-IAB, and  is the number of subframes in a frame when using Tables 6.3.3.2-2 to 6.3.3.2-3 and the number of slots in a frame for 60 kHz subcarrier spacing when using in Table 6.3.3.2-4.
Random access preambles can only be transmitted in the frequency resources given by either the higher-layer parameter msg1-FrequencyStart or msgA-RO-FrequencyStart if configured as described in clause 8.1 of [5 TS 38.213]. The PRACH frequency resources , where  equals the higher-layer parameter msg1-FDM or msgA-RO-FDM if configured, are numbered in increasing order within the initial uplink bandwidth part during initial access, starting from the lowest frequency. Otherwise,  are numbered in increasing order within the active uplink bandwidth part, starting from the lowest frequency.
For operation with shared spectrum channel access, for , a UE expects to be provided with higher-layer parameter msg1-FrequencyStart or msgA-RO-FrequencyStart if configured, and higher-layer parameter msg1-FDM or msgA-RO-FDM if configured, such that a random-access preamble is confined within a single RB set. The UE assumes that the RB set is defined as when the UE is not provided intraCellGuardBandsPerSCS for an UL carrier as described in Clause 7 of [6, TS 38.214].
For operation with shared spectrum channel access, for  or  and Type-2 random access, a UE expects to be provided with higher-layer parameter msgA-RO-FDM equals to one.
For the purpose of slot numbering in the tables, the following subcarrier spacing shall be assumed:
-	15 kHz for FR1
-	60 kHz for FR2.
For handover purposes to a target cell in paired or unpaired spectrum where the target cell uses , the UE may assume the absolute value of the time difference between radio frame  in the current cell and radio frame  in the target cell is less than  if the association pattern period in clause 8.1 of [5, TS 38.213] is not equal to 10 ms.
For inter frequency handover purposes where the source cell is either in paired or unpaired spectrum and the target cell is in unpaired spectrum and uses , the UE may assume the absolute value of the time difference between radio frame  in the current cell and radio frame  in the target cell is less than 
Table 6.3.3.2-1: Supported combinations of  and , and the corresponding value of .
Table 6.3.3.2-2: Random access configurations for FR1 and paired spectrum/supplementary uplink.
Table 6.3.3.2-3: Random access configurations for FR1 and unpaired spectrum. 
Table 6.3.3.2-4: Random access configurations for FR2 and unpaired spectrum. 
```

- **Additional referenced clauses / corpus notes:** Word OMML mathematical symbols appear as blank spaces in the plain-text corpus extract; the slot-numbering subcarrier spacing requirement (lines 861-863) and Table 6.3.3.2-1..4 captions are included above verbatim. Clauses [5, TS 38.213] and [6, TS 38.214] are cross-referenced earlier in 6.3.3.2 for power and RB-set definitions, not slot-numbering SCS.

### Blank annotation template for `Q-003`

Fill in this template during manual review and return your completed/corrected version for import:

```yaml
question_id: Q-003
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []  # optional list of strings
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact verbatim anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... when multiple claims apply
  - claim_id: "Q-003_C1"
    text: ""
    support_label: ""  # entailed | contradicted | not_stated | partially_supported | ambiguous
    source_clause_id: ""
    release_version: ""
    evidence_ids: []
    attributes:
      entity: null
      parameter: null
      value: null  # number | string | null
      unit: null
      condition: null
      modality: null  # shall | shall not | should | should not | may | can | cannot | null
annotation_status: "verified"  # keep draft_unverified until final review sign-off
verified_by: "pragyan"
notes: ""
```

---

## Q-004

### 1. Benchmark question

- **Question ID:** `Q-004`
- **Exact question:** In 3GPP TS 38.322 Release 17, what value ranges do RLC state variables take for AM data transfer with a 12-bit SN compared to UM data transfer with a 6-bit SN?
- **Draft expected answer:** For AM data transfer with a 12-bit SN, state variables take values from 0 to 4095, whereas for UM data transfer with a 6-bit SN, state variables take values from 0 to 63.

#### Draft atomic claims and structured attributes

- **`Q-004_C1`**
  - **Text:** All state variables related to AM data transfer can take values from 0 to 4095 for a 12-bit SN.
  - **support_label:** `entailed`
  - **source_clause_id:** `7.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-004"]`
  - **attributes:** `entity="AM data transfer (12-bit SN)"`, `parameter="state variable range"`, `value="0 to 4095"`, `unit=null`, `condition="12 bit SN"`, `modality=null`
- **`Q-004_C2`**
  - **Text:** All state variables related to UM data transfer can take values from 0 to 63 for a 6-bit SN.
  - **support_label:** `entailed`
  - **source_clause_id:** `7.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-004"]`
  - **attributes:** `entity="UM data transfer (6-bit SN)"`, `parameter="state variable range"`, `value="0 to 63"`, `unit=null`, `condition="6 bit SN"`, `modality=null`

#### Current annotation labels

- **category:** `numeric_parameter`
- **secondary_tags:** `["entity_relationship"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `dev`
- **source_group:** `ts38.322_cl7.1`
- **source_specs:** `["38.322"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["7.1"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `All state variables related to AM data transfer can take values from 0 to 4095 for 12 bit SN ... All state variables related to UM data transfer can take values from 0 to 63 for 6 bit SN`
- **notes:** "Pilot item 4/10."

*(Draft chunk-level evidence metadata stored on item for provenance cross-check: `EV-004` -> TS 38.322 Rel-17 cl.7.1 chunk `525d545b-7599-5e4d-a2a6-945c6d9d48b8`)*

### 2. Original corpus evidence

- **Original specification filename:** `existing_application/data/ts_38_322_rel17.txt` (lines `659-699`)
- **Specification number, exact version, and release:** `TS 38.322` | `3GPP TS 38.322 V17.4.0 (2024-03)` | `Rel-17`
- **Clause number and heading:** `7.1 State variables`

**Complete verbatim supporting passage:**

```text
7.1	State variables
This clause describes the state variables used in AM and UM entities in order to specify the RLC protocol. The state variables defined in this clause are normative.
All state variables and all counters are non-negative integers.
All state variables related to AM data transfer can take values from 0 to 4095 for 12 bit SN or from 0 to 262143 for 18 bit SN. All arithmetic operations contained in the present document on state variables related to AM data transfer are affected by the AM modulus (i.e. final value = [value from arithmetic operation] modulo 4096 for 12 bit SN and 262144 for 18 bit SN).
All state variables related to UM data transfer can take values from 0 to 63 for 6 bit SN or from 0 to 4095 for 12 bit SN. All arithmetic operations contained in the present document on state variables related to UM data transfer are affected by the UM modulus (i.e. final value = [value from arithmetic operation] modulo 64 for 6 bit SN and 4096 for 12 bit SN).
When performing arithmetic comparisons of state variables or SN values, a modulus base shall be used.
TX_Next_Ack and RX_Next shall be assumed as the modulus base at the transmitting side and receiving side of an AM RLC entity, respectively. This modulus base is subtracted from all the values involved, and then an absolute comparison is performed (e.g. RX_Next <= SN < RX_Next + AM_Window_Size is evaluated as [RX_Next – RX_Next] modulo 2[sn-FieldLength] <= [SN – RX_Next] modulo 2[sn-FieldLength] < [RX_Next + AM_Window_Size – RX_Next] modulo 2[sn-FieldLength]), where sn-FieldLength is 12 or 18 for 12 bit SN and 18 bit SN, respectively.
RX_Next_Highest– UM_Window_Size shall be assumed as the modulus base at the receiving UM RLC entity. This modulus base is subtracted from all the values involved, and then an absolute comparison is performed (e.g. (RX_Next_Highest– UM_Window_Size) <= SN < RX_Next_Highest is evaluated as [(RX_Next_Highest– UM_Window_Size) – (RX_Next_Highest– UM_Window_Size)] modulo 2[sn-FieldLength] <= [SN – (RX_Next_Highest– UM_Window_Size)] modulo 2[sn-FieldLength] < [RX_Next_Highest– (RX_Next_Highest– UM_Window_Size)] modulo 2[sn-FieldLength]), where sn-FieldLength is 6 or 12 for 6 bit SN and 12 bit SN, respectively.
The transmitting side of each AM RLC entity shall maintain the following state variables:
a) TX_Next_Ack – Acknowledgement state variable
This state variable holds the value of the SN of the next RLC SDU for which a positive acknowledgment is to be received in-sequence, and it serves as the lower edge of the transmitting window. It is initially set to 0, and is updated whenever the AM RLC entity receives a positive acknowledgment for an RLC SDU with SN = TX_Next_Ack.
b) TX_Next – Send state variable
This state variable holds the value of the SN to be assigned for the next newly generated AMD PDU. It is initially set to 0, and is updated whenever the AM RLC entity constructs an AMD PDU with SN = TX_Next and contains an RLC SDU or the last segment of a RLC SDU.
c) POLL_SN – Poll send state variable
This state variable holds the value of the highest SN of the AMD PDU among the AMD PDUs submitted to lower layer when POLL_SN is set according to clause 5.3.3.2. It is initially set to 0.
The transmitting side of each AM RLC entity shall maintain the following counters:
a) PDU_WITHOUT_POLL – Counter
This counter is initially set to 0. It counts the number of AMD PDUs sent since the most recent poll bit was transmitted.
b) BYTE_WITHOUT_POLL – Counter
This counter is initially set to 0. It counts the number of data bytes sent since the most recent poll bit was transmitted.
c) RETX_COUNT – Counter
This counter counts the number of retransmissions of an RLC SDU or RLC SDU segment (see clause 5.3.2). There is one RETX_COUNT counter maintained per RLC SDU.
The receiving side of each AM RLC entity shall maintain the following state variables:
a) RX_Next – Receive state variable
This state variable holds the value of the SN following the last in-sequence completely received RLC SDU, and it serves as the lower edge of the receiving window. It is initially set to 0, and is updated whenever the AM RLC entity receives an RLC SDU with SN = RX_Next.
b) RX_Next_Status_Trigger – t-Reassembly state variable
This state variable holds the value of the SN following the SN of the RLC SDU which triggered t-Reassembly.
c) RX_Highest_Status – Maximum STATUS transmit state variable
This state variable holds the highest possible value of the SN which can be indicated by "ACK_SN" when a STATUS PDU needs to be constructed. It is initially set to 0.
d) RX_Next_Highest – Highest received state variable
This state variable holds the value of the SN following the SN of the RLC SDU with the highest SN among received RLC SDUs. It is initially set to 0.
Each transmitting UM RLC entity shall maintain the following state variables:
a) TX_Next – UM send state variable
This state variable holds the value of the SN to be assigned for the next newly generated UMD PDU with segment. It is initially set to 0, and is updated after the UM RLC entity submits a UMD PDU including the last segment of an RLC SDU to lower layers.
Each receiving UM RLC entity shall maintain the following state variables:
a) RX_Next_Reassembly – UM receive state variable
This state variable holds the value of the earliest SN that is still considered for reassembly. It is initially set to 0. For groupcast and broadcast of NR sidelink communication or for SL-SRB4 of NR sidelink discovery, it is initially set to the SN of the first received UMD PDU containing an SN. For the receiving UM RLC entity configured for MCCH or MTCH, it is up to UE implementation to set the initial value of RX_Next_Reassembly to a value before RX_Next_Highest.
b) RX_Timer_Trigger – UM t-Reassembly state variable
This state variable holds the value of the SN following the SN which triggered t-Reassembly.
c) RX_Next_Highest– UM receive state variable
This state variable holds the value of the SN following the SN of the UMD PDU with the highest SN among received UMD PDUs. It serves as the higher edge of the reassembly window. It is initially set to 0. For groupcast and broadcast of NR sidelink communication or for SL-SRB4 of NR sidelink discovery, it is initially set to the SN of the first received UMD PDU containing an SN. For the receiving UM RLC entity configured for MCCH or MTCH, it is initially set to the SN of the first received UMD PDU containing an SN.
```

- **Additional referenced clauses / corpus notes:** Clause 7.1 references clauses 5.3.3.2 and 5.3.2 internally for counter/state updates; lines 662-663 directly specify all AM and UM state variable value ranges.

### Blank annotation template for `Q-004`

Fill in this template during manual review and return your completed/corrected version for import:

```yaml
question_id: Q-004
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []  # optional list of strings
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact verbatim anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... when multiple claims apply
  - claim_id: "Q-004_C1"
    text: ""
    support_label: ""  # entailed | contradicted | not_stated | partially_supported | ambiguous
    source_clause_id: ""
    release_version: ""
    evidence_ids: []
    attributes:
      entity: null
      parameter: null
      value: null  # number | string | null
      unit: null
      condition: null
      modality: null  # shall | shall not | should | should not | may | can | cannot | null
annotation_status: "verified"  # keep draft_unverified until final review sign-off
verified_by: "pragyan"
notes: ""
```

---

## Q-005

### 1. Benchmark question

- **Question ID:** `Q-005`
- **Exact question:** In 3GPP TS 38.214 Release 17 clause 4.1, which network entity determines the downlink transmit EPRE, and what ratio of SSS EPRE to PBCH DM-RS EPRE may the UE assume for SS-RSRP, SS-RSRQ, and SS-SINR measurements?
- **Draft expected answer:** The gNB determines the downlink transmit EPRE, and the UE may assume that the ratio of SSS EPRE to PBCH DM-RS EPRE is 0 dB for SS-RSRP, SS-RSRQ, and SS-SINR measurements.

#### Draft atomic claims and structured attributes

- **`Q-005_C1`**
  - **Text:** The gNB determines the downlink transmit EPRE.
  - **support_label:** `entailed`
  - **source_clause_id:** `4.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-005"]`
  - **attributes:** `entity="gNB"`, `parameter="downlink transmit EPRE"`, `value=null`, `unit=null`, `condition=null`, `modality=null`
- **`Q-005_C2`**
  - **Text:** For SS-RSRP, SS-RSRQ, and SS-SINR measurements, the UE may assume that the ratio of SSS EPRE to PBCH DM-RS EPRE is 0 dB.
  - **support_label:** `entailed`
  - **source_clause_id:** `4.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-005"]`
  - **attributes:** `entity="UE"`, `parameter="SSS EPRE to PBCH DM-RS EPRE ratio"`, `value=0`, `unit="dB"`, `condition="SS-RSRP, SS-RSRQ and SS-SINR measurements"`, `modality="may"`

#### Current annotation labels

- **category:** `entity_relationship`
- **secondary_tags:** `["numeric_parameter", "normative_modality"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `dev`
- **source_group:** `ts38.214_cl4.1`
- **source_specs:** `["38.214"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["4.1"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `The gNB determines the downlink transmit EPRE. ... For the purpose of SS-RSRP, SS-RSRQ and SS-SINR measurements, the UE may assume that the ratio of SSS EPRE to PBCH DM-RS EPRE is 0 dB.`
- **notes:** "Pilot item 5/10."

*(Draft chunk-level evidence metadata stored on item for provenance cross-check: `EV-005` -> TS 38.214 Rel-17 cl.4.1 chunk `f507ee62-0bbd-57ca-8a1a-d373bc070a44`)*

### 2. Original corpus evidence

- **Original specification filename:** `existing_application/data/ts_38_214_rel17.txt` (lines `292-304`)
- **Specification number, exact version, and release:** `TS 38.214` | `3GPP TS 38.214 V17.16.0 (2026-03)` | `Rel-17`
- **Clause number and heading:** `4.1 Power allocation for downlink`

**Complete verbatim supporting passage:**

```text
4.1	Power allocation for downlink 
The gNB determines the downlink transmit EPRE.
For the purpose of SS-RSRP, SS-RSRQ and SS-SINR measurements, the UE may assume downlink EPRE is constant across the bandwidth. For the purpose of SS-RSRP, SS-RSRQ and SS-SINR measurements, the UE may assume downlink EPRE is constant over SSS carried in different SS/PBCH blocks. For the purpose of SS-RSRP, SS-RSRQ and SS-SINR measurements, the UE may assume that the ratio of SSS EPRE to PBCH DM-RS EPRE is 0 dB. 
For the purpose of CSI-RSRP, CSI-RSRQ and CSI-SINR measurements, the UE may assume downlink EPRE of a port of CSI-RS resource configuration is constant across the configured downlink bandwidth and constant across all configured OFDM symbols.
The downlink SS/PBCH SSS EPRE can be derived from the SS/PBCH downlink transmit power given by the parameter ss-PBCH-BlockPower provided by higher layers. The downlink SSS transmit power is defined as the linear average over the power contributions (in [W]) of all resource elements that carry the SSS within the operating system bandwidth. 
The downlink CSI-RS EPRE can be derived from the SS/PBCH block downlink transmit power given by the parameter ss-PBCH-BlockPower and CSI-RS power offset given by the parameter powerControlOffsetSS provided by higher layers if the SS/PBCH block is associated with serving cell PCI, or derived from ss-PBCH-BlockPower-r17 in SSB-MTC-AdditionalPCI-r17 and powerControlOffsetSS provided by higher layers if the SS/PBCH block is associated with additional PCI different from serving cell PCI, where the CSI-RS is QCLed with the SS/PBCH block. The downlink reference-signal transmit power is defined as the linear average over the power contributions (in [W]) of the resource elements that carry the configured CSI-RS within the operating system bandwidth.
For downlink DM-RS associated with PDSCH, the UE may assume the ratio of PDSCH EPRE to DM-RS EPRE ( [dB]) is given by Table 4.1-1 according to the number of DM-RS CDM groups without data as described in Clause 5.1.6.2. The DM-RS scaling factor  specified in Clause 7.4.1.1.2 of [4, TS 38.211] is given by .
Table 4.1-1: The ratio of PDSCH EPRE to DM-RS EPRE
When the UE is scheduled with one or two PT-RS ports associated with the PDSCH, 
-	if the UE is configured with the higher layer parameter epre-Ratio, the ratio of PT-RS EPRE to PDSCH EPRE per layer per RE for each PT-RS port () is given by Table 4.1-2 according to the epre-Ratio, the PT-RS scaling factor specified in clause 7.4.1.2.2 of [4, TS 38.211] is given by.
-	otherwise, the UE shall assume epre-Ratio is set to state '0' in Table 4.1-2 if not configured.
Table 4.1-2: PT-RS EPRE to PDSCH EPRE per layer per RE () 
For link recovery, as described in clause 6 of [6, TS 38.213] the ratio of the PDCCH EPRE to NZP CSI-RS EPRE is assumed as 0 dB.
```

- **Additional referenced clauses / corpus notes:** Clauses 5.1.6.2 and [4, TS 38.211] 7.4.1.1.2 / 7.4.1.2.2 and [6, TS 38.213] 6 are referenced for PDSCH DM-RS / PT-RS / link-recovery EPRE, not SS-RSRP/SS-RSRQ/SS-SINR or gNB downlink transmit EPRE.

### Blank annotation template for `Q-005`

Fill in this template during manual review and return your completed/corrected version for import:

```yaml
question_id: Q-005
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []  # optional list of strings
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact verbatim anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... when multiple claims apply
  - claim_id: "Q-005_C1"
    text: ""
    support_label: ""  # entailed | contradicted | not_stated | partially_supported | ambiguous
    source_clause_id: ""
    release_version: ""
    evidence_ids: []
    attributes:
      entity: null
      parameter: null
      value: null  # number | string | null
      unit: null
      condition: null
      modality: null  # shall | shall not | should | should not | may | can | cannot | null
annotation_status: "verified"  # keep draft_unverified until final review sign-off
verified_by: "pragyan"
notes: ""
```

---

## Q-006

### 1. Benchmark question

- **Question ID:** `Q-006`
- **Exact question:** In 3GPP TS 38.212 Release 17 clause 6.3.1, under what uci-MuxWithDiffPrio conditions do clauses 6.3.1.1, 6.3.1.4, and 6.3.1.6 apply for PUCCH formats 2/3/4?
- **Draft expected answer:** Unless stated otherwise, clauses 6.3.1.1, 6.3.1.4, and 6.3.1.6 apply when uci-MuxWithDiffPrio is not configured, or when uci-MuxWithDiffPrio is configured and the UCIs for transmission on a PUCCH have the same priority index; if a PUCCH-SCell is configured, uci-MuxWithDiffPrio is replaced by uci-MuxWithDiffPrioSecondaryPUCCHgroup for the secondary PUCCH group.

#### Draft atomic claims and structured attributes

- **`Q-006_C1`**
  - **Text:** Clauses 6.3.1.1, 6.3.1.4, and 6.3.1.6 apply assuming uci-MuxWithDiffPrio is not configured, or uci-MuxWithDiffPrio is configured and the UCIs for transmission on a PUCCH have the same priority index, unless stated otherwise.
  - **support_label:** `entailed`
  - **source_clause_id:** `6.3.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-006"]`
  - **attributes:** `entity="UE"`, `parameter="uci-MuxWithDiffPrio"`, `value=null`, `unit=null`, `condition="not configured, or configured with UCIs of the same priority index (unless stated otherwise)"`, `modality=null`
- **`Q-006_C2`**
  - **Text:** If the UE is configured with a PUCCH-SCell, uci-MuxWithDiffPrio is replaced by uci-MuxWithDiffPrioSecondaryPUCCHgroup for the secondary PUCCH group.
  - **support_label:** `entailed`
  - **source_clause_id:** `6.3.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-006"]`
  - **attributes:** `entity="UE"`, `parameter="uci-MuxWithDiffPrioSecondaryPUCCHgroup"`, `value=null`, `unit=null`, `condition="configured with a PUCCH-SCell, for the secondary PUCCH group"`, `modality=null`

#### Current annotation labels

- **category:** `conditional_requirement`
- **secondary_tags:** `["entity_relationship"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `dev`
- **source_group:** `ts38.212_cl6.3.1`
- **source_specs:** `["38.212"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["6.3.1"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `The following clauses 6.3.1.1, 6.3.1.4 and 6.3.1.6 apply by assuming uci-MuxWithDiffPrio is not configured, or uci-MuxWithDiffPrio is configured and the UCIs for transmission on a PUCCH are of the same priority index, unless stated otherwise.`
- **notes:** "Pilot item 6/10."

*(Draft chunk-level evidence metadata stored on item for provenance cross-check: `EV-006` -> TS 38.212 Rel-17 cl.6.3.1 chunk `11b15eee-e5f2-5378-9c2e-bc84aca4693f`)*

### 2. Original corpus evidence

- **Original specification filename:** `existing_application/data/ts_38_212_rel17.txt` (lines `1002-1005 (plus referenced uci-MuxWithDiffPrio exceptions in 6.3.1.1.4, 6.3.1.4.3, 6.3.1.4.4, and 6.3.1.6)`)
- **Specification number, exact version, and release:** `TS 38.212` | `3GPP TS 38.212 V17.13.0 (2025-12)` | `Rel-17`
- **Clause number and heading:** `6.3.1 Uplink control information on PUCCH`

**Complete verbatim supporting passage:**

```text
6.3.1	Uplink control information on PUCCH
The procedure in this clause applies to PUCCH formats 2/3/4.
The following clauses 6.3.1.2, 6.3.1.3 and 6.3.1.5 apply regardless of whether the higher layer parameter uci-MuxWithDiffPrio is configured or not. The following clauses 6.3.1.1, 6.3.1.4 and 6.3.1.6 apply by assuming uci-MuxWithDiffPrio is not configured, or uci-MuxWithDiffPrio is configured and the UCIs for transmission on a PUCCH are of the same priority index, unless stated otherwise.
If the UE is configured with a PUCCH-SCell, uci-MuxWithDiffPrio is replaced by uci-MuxWithDiffPrioSecondaryPUCCHgroup for the secondary PUCCH group in this clause.
```

- **Additional referenced clauses / corpus notes:** The 'unless stated otherwise' exceptions within 6.3.1.1, 6.3.1.4, and 6.3.1.6 are provided verbatim below.

**Additional referenced clause — Clause 6.3.1.1.4 (lines 1104-1108):**

```text
6.3.1.1.4	UCI with different priority indexes
If uci-MuxWithDiffPrio is configured, and HARQ-ACK bits associated with priority index 0, HARQ-ACK bits associated with priority index 1, and SR associated with priority index 1 if any are transmitted on a PUCCH, two UCI bit sequences are generated,  and , according to the following, where  and : 
-	the HARQ-ACK bits associated with priority index 1 are mapped to the UCI bit sequence , where   for , the HARQ-ACK bit sequence  is given by Clause 9.1 of [5, TS 38.213], and  is the number of HARQ-ACK bits associated with priority index 1; 
-	if there is SR associated with priority index 1 for transmission on the PUCCH, set  for  , where the SR bit sequence   is given by Clause 9.2.5.1 of [5, TS 38.213]; if there is no SR associated with priority index 1 for transmission on the PUCCH, set ;
-	the HARQ-ACK bits associated with priority index 0 are mapped to the UCI bit sequence , where   for , the HARQ-ACK bit sequence  is given by Clause 9.1 of [5, TS 38.213], and  is the number of HARQ-ACK bits associated with priority index 0.
```

**Additional referenced clause — Clause 6.3.1.4.3 (lines 1148-1158):**

```text
6.3.1.4.3	UCI with different priority indexes encoded by Polar code
The following procedure in this clause 6.3.1.4.3 applies if uci-MuxWithDiffPrio is configured, and HARQ-ACK bits associated with priority index 0, HARQ-ACK bits associated with priority index 1 and SR associated with priority index 1 if any are transmitted on a PUCCH.
The input bit sequence to rate matching is  where  is the code block number, and  is the number of coded bits in code block number.
Table 6.3.1.4.3-1: Rate matching output sequence length  for UCIs with different priority indexes
Rate matching is performed according to Clause 5.4.1 by setting  and the rate matching output sequence length to , where  is the number of code blocks for UCI determined according to Clause 6.3.1.2.1 and the value of  is given by Table 6.3.1.4.3-1:
-	 is the number of bits for HARQ-ACK associated with priority index 1 for transmission on the current PUCCH;
-	 is the number of bits for SR associated with priority index 1 for transmission on the current PUCCH;
-	if , =11; otherwise,  is the number of CRC bits determined according to clause 6.3.1.2.1, where  equals  for the case of "HARQ-ACK of priority index 1, HARQ-ACK of priority index 0", and equals  for the case of "HARQ-ACK of priority index 1, SR of priority index 1, HARQ-ACK of priority index 0" respectively in Table 6.3.1.4.3-1;
-	 is the configured maximum PUCCH coding rate of priority index 1;
-	 is given by Table 6.3.1.4-1.
The output bit sequence after rate matching is denoted as  where  is the length of rate matching output sequence in code block number.
```

**Additional referenced clause — Clause 6.3.1.4.4 (lines 1159-1163):**

```text
6.3.1.4.4	UCI with different priority indexes encoded by channel coding of small block lengths
The following procedure in this clause 6.3.1.4.4 applies if uci-MuxWithDiffPrio is configured, and HARQ-ACK bits associated with priority index 0, HARQ-ACK bits associated with priority index 1 and SR associated with priority index 1 if any are transmitted on a PUCCH. 
The input bit sequence to rate matching is .
The value of  is determined according to Table 6.3.1.4.3-1 by setting =0.
Rate matching is performed according to Clause 5.4.3 by setting the rate matching output sequence length . 
```

**Additional referenced clause — Clause 6.3.1.6 opening paragraph & format 2 rule (lines 1169-1171):**

```text
6.3.1.6	Multiplexing of coded UCI bits to PUCCH
If CSI of two parts or UCIs with different priority indexes are transmitted on a PUCCH, the coded bits corresponding to UCI bit sequence  is denoted by and the coded bits corresponding to UCI bit sequence  is denoted by . 
For PUCCH format 2 when uci-MuxWithDiffPrio is configured, the coded bit sequence  is generated for UCIs with different priority indexes by setting  for , and setting  for .
```

### Blank annotation template for `Q-006`

Fill in this template during manual review and return your completed/corrected version for import:

```yaml
question_id: Q-006
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []  # optional list of strings
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact verbatim anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... when multiple claims apply
  - claim_id: "Q-006_C1"
    text: ""
    support_label: ""  # entailed | contradicted | not_stated | partially_supported | ambiguous
    source_clause_id: ""
    release_version: ""
    evidence_ids: []
    attributes:
      entity: null
      parameter: null
      value: null  # number | string | null
      unit: null
      condition: null
      modality: null  # shall | shall not | should | should not | may | can | cannot | null
annotation_status: "verified"  # keep draft_unverified until final review sign-off
verified_by: "pragyan"
notes: ""
```

---

## Q-007

### 1. Benchmark question

- **Question ID:** `Q-007`
- **Exact question:** In 3GPP TS 38.322 Release 17 clause 5.4, under what condition must a transmitting AM or UM RLC entity discard an RLC SDU indicated by upper layers, and is the transmitting AM RLC entity permitted to introduce an RLC SN gap when doing so?
- **Draft expected answer:** The transmitting AM or UM RLC entity shall discard the indicated RLC SDU only if neither the RLC SDU nor any segment of it has been submitted to lower layers, and the transmitting AM RLC entity shall not introduce an RLC SN gap when discarding an RLC SDU.

#### Draft atomic claims and structured attributes

- **`Q-007_C1`**
  - **Text:** When indicated by an upper layer to discard an RLC SDU, the transmitting AM RLC entity or transmitting UM RLC entity shall discard it if neither the RLC SDU nor a segment thereof has been submitted to lower layers.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.4`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-007"]`
  - **attributes:** `entity="transmitting AM or UM RLC entity"`, `parameter="RLC SDU discard"`, `value=null`, `unit=null`, `condition="upper layer indication and neither the RLC SDU nor a segment submitted to lower layers"`, `modality="shall"`
- **`Q-007_C2`**
  - **Text:** The transmitting side of an AM RLC entity shall not introduce an RLC SN gap when discarding an RLC SDU.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.4`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-007"]`
  - **attributes:** `entity="transmitting side of AM RLC entity"`, `parameter="RLC SN gap"`, `value=null`, `unit=null`, `condition="when discarding an RLC SDU"`, `modality="shall not"`

#### Current annotation labels

- **category:** `normative_modality`
- **secondary_tags:** `["conditional_requirement", "entity_relationship"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `dev`
- **source_group:** `ts38.322_cl5.4`
- **source_specs:** `["38.322"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["5.4"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `the transmitting side of an AM RLC entity or the transmitting UM RLC entity shall discard the indicated RLC SDU, if neither the RLC SDU nor a segment thereof has been submitted to the lower layers. The transmitting side of an AM RLC entity shall not introduce an RLC SN gap when discarding an RLC SDU.`
- **notes:** "Pilot item 7/10."

*(Draft chunk-level evidence metadata stored on item for provenance cross-check: `EV-007` -> TS 38.322 Rel-17 cl.5.4 chunk `8dc84903-cb14-5e2b-bc37-1eaec263f850`)*

### 2. Original corpus evidence

- **Original specification filename:** `existing_application/data/ts_38_322_rel17.txt` (lines `531-532`)
- **Specification number, exact version, and release:** `TS 38.322` | `3GPP TS 38.322 V17.4.0 (2024-03)` | `Rel-17`
- **Clause number and heading:** `5.4 SDU discard procedures`

**Complete verbatim supporting passage:**

```text
5.4	SDU discard procedures
When indicated from upper layer (e.g. PDCP) to discard a particular RLC SDU, the transmitting side of an AM RLC entity or the transmitting UM RLC entity shall discard the indicated RLC SDU, if neither the RLC SDU nor a segment thereof has been submitted to the lower layers. The transmitting side of an AM RLC entity shall not introduce an RLC SN gap when discarding an RLC SDU.
```

- **Additional referenced clauses / corpus notes:** None required to answer the question.

### Blank annotation template for `Q-007`

Fill in this template during manual review and return your completed/corrected version for import:

```yaml
question_id: Q-007
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []  # optional list of strings
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact verbatim anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... when multiple claims apply
  - claim_id: "Q-007_C1"
    text: ""
    support_label: ""  # entailed | contradicted | not_stated | partially_supported | ambiguous
    source_clause_id: ""
    release_version: ""
    evidence_ids: []
    attributes:
      entity: null
      parameter: null
      value: null  # number | string | null
      unit: null
      condition: null
      modality: null  # shall | shall not | should | should not | may | can | cannot | null
annotation_status: "verified"  # keep draft_unverified until final review sign-off
verified_by: "pragyan"
notes: ""
```

---

## Q-008

### 1. Benchmark question

- **Question ID:** `Q-008`
- **Exact question:** In 3GPP Release 17, when does the network initiate the DL Dedicated Message Segment transfer procedure in terms of encoded RRC message PDU size (in bytes), which message is sent, and which RRC messages is this segmentation applicable to?
- **Draft expected answer:** The network initiates the DL Dedicated Message Segment transfer procedure by sending DLDedicatedMessageSegment whenever the encoded RRC message PDU strictly exceeds the maximum PDCP SDU size of 9000 bytes (i.e., > 9000 bytes). In Rel-17, DL DCCH message segmentation is only applicable to RRCReconfiguration and RRCResume messages.

#### Draft atomic claims and structured attributes

- **`Q-008_C1`**
  - **Text:** The network initiates the DL Dedicated Message Segment transfer procedure by sending DLDedicatedMessageSegment whenever the encoded RRC message PDU strictly exceeds the maximum PDCP SDU size.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.7.6.2`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-008B"]`
  - **attributes:** `entity="network"`, `parameter="DLDedicatedMessageSegment initiation"`, `value=null`, `unit=null`, `condition="encoded RRC message PDU strictly exceeds maximum PDCP SDU size"`, `modality=null`
- **`Q-008_C2`**
  - **Text:** The maximum supported size of a PDCP SDU is 9000 bytes, so segmentation is triggered only when the encoded RRC message PDU exceeds 9000 bytes (> 9000 bytes).
  - **support_label:** `entailed`
  - **source_clause_id:** `4.3.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-008B", "EV-008C"]`
  - **attributes:** `entity="PDCP SDU"`, `parameter="maximum supported size threshold"`, `value="> 9000"`, `unit="bytes"`, `condition="strictly exceeding 9000 bytes"`, `modality=null`
- **`Q-008_C3`**
  - **Text:** DL DCCH message segmentation in Rel-17 is only applicable to RRCReconfiguration and RRCResume messages.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.7.6.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-008A"]`
  - **attributes:** `entity="DL DCCH message segmentation"`, `parameter="applicable RRC messages"`, `value="RRCReconfiguration and RRCResume"`, `unit=null`, `condition="Rel-17"`, `modality=null`

#### Current annotation labels

- **category:** `multi_clause_reasoning`
- **secondary_tags:** `["numeric_parameter"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `dev`
- **source_group:** `ts38.331_cl5.7.6_plus_ts38.323_cl4.3.1`
- **source_specs:** `["38.331", "38.323"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["5.7.6.1", "5.7.6.2", "4.3.1"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `The network initiates the DL Dedicated Message Segment transfer procedure whenever the encoded RRC message PDU exceeds the maximum PDCP SDU size. ... The maximum supported size of a PDCP SDU is 9000 bytes.`
- **notes:** "Pilot item 8/10. Explicitly verifies strict >9000 byte boundary and Rel-17 applicability note from cl.5.7.6.1. Shares TS 38.323 cl.4.3.1 with Q-001 (both in test split)."

*(Draft chunk-level evidence metadata stored on item for provenance cross-check: `EV-008A` -> TS 38.331 Rel-17 cl.5.7.6.1 chunk `fa631721-e7f3-5536-9244-3e96dbef0bd0`, `EV-008B` -> TS 38.331 Rel-17 cl.5.7.6.2 chunk `269c6b45-74d1-5207-816f-a35fdff3f620`, `EV-008C` -> TS 38.323 Rel-17 cl.4.3.1 chunk `a8525f63-6c8d-53fe-97cc-80555e8d1e67`)*

### 2. Original corpus evidence

- **Source 1:** **Original specification filename:** `existing_application/data/ts_38_331_rel17.txt` (lines `7595-7607`)
- **Specification number, exact version, and release:** `TS 38.331` | `3GPP TS 38.331 V17.17.0 (2026-06)` | `Rel-17`
- **Clause number and heading:** `5.7.6 DL message segment transfer (5.7.6.1 General, 5.7.6.2 Initiation, 5.7.6.3 Reception of DLDedicatedMessageSegment by the UE)`

**Complete verbatim supporting passage:**

```text
5.7.6	DL message segment transfer
5.7.6.1	General
Figure 5.7.6.1-1: DL message segment transfer
The purpose of this procedure is to transfer segments of DL DCCH messages from the network to the UE.
NOTE:	The segmentation of DL DCCH message is only applicable to RRCReconfiguration and RRCResume messages in this release.
5.7.6.2	Initiation
The network initiates the DL Dedicated Message Segment transfer procedure whenever the encoded RRC message PDU exceeds the maximum PDCP SDU size. The network initiates the DL Dedicated Message Segment transfer procedure by sending the DLDedicatedMessageSegment message.
5.7.6.3	Reception of DLDedicatedMessageSegment by the UE
Upon receiving DLDedicatedMessageSegment message, the UE shall:
1>	store the segment included in rrc-MessageSegmentContainer;
1>	if all segments of the message have been received:
2>	assemble the message from the received segments and process the message according to 5.3.5.3 for the RRCReconfiguration message or 5.3.13.4 for the RRCResume message;
2>	discard all segments.
```

- **Additional referenced clauses / corpus notes:** Clause 5.7.6.2 requires the maximum PDCP SDU size from TS 38.323 clause 4.3.1 (included immediately below). Clause 5.7.6.3 also references 5.3.5.3 (RRCReconfiguration) and 5.3.13.4 (RRCResume) for post-reassembly processing.

- **Source 2:** **Original specification filename:** `existing_application/data/ts_38_323_rel17.txt` (lines `287-295`)
- **Specification number, exact version, and release:** `TS 38.323` | `3GPP TS 38.323 V17.5.0 (2023-06)` | `Rel-17`
- **Clause number and heading:** `4.3.1 Services provided to upper layers (additional cross-referenced clause for maximum PDCP SDU size)`

**Complete verbatim supporting passage:**

```text
4.3.1	Services provided to upper layers
The PDCP layer provides its services to the RRC or SDAP layers. The following services are provided by PDCP to upper layers:
-	transfer of user plane data;
-	transfer of control plane data;
-	header compression;
-	uplink data compression;
-	ciphering;
-	integrity protection.
The maximum supported size of a PDCP SDU is 9000 bytes. The maximum supported size of a PDCP Control PDU is 9000 bytes.
```

- **Additional referenced clauses / corpus notes:** Provides the 9000-byte maximum PDCP SDU size threshold referenced in TS 38.331 clause 5.7.6.2.

### Blank annotation template for `Q-008`

Fill in this template during manual review and return your completed/corrected version for import:

```yaml
question_id: Q-008
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []  # optional list of strings
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact verbatim anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... when multiple claims apply
  - claim_id: "Q-008_C1"
    text: ""
    support_label: ""  # entailed | contradicted | not_stated | partially_supported | ambiguous
    source_clause_id: ""
    release_version: ""
    evidence_ids: []
    attributes:
      entity: null
      parameter: null
      value: null  # number | string | null
      unit: null
      condition: null
      modality: null  # shall | shall not | should | should not | may | can | cannot | null
annotation_status: "verified"  # keep draft_unverified until final review sign-off
verified_by: "pragyan"
notes: ""
```

---

## Q-009

### 1. Benchmark question

- **Question ID:** `Q-009`
- **Exact question:** In 3GPP TS 38.213 Release 17 clause 4.2, what is the exact default numerical value of the timing advance offset determined by the UE when n-TimingAdvanceOffset is not provided?
- **Draft expected answer:** Insufficient evidence in the indexed corpus: TS 38.213 clause 4.2 delegates the default timing advance offset value to TS 38.133, which is not included in the corpus.

#### Draft atomic claims and structured attributes

- **`Q-009_C1`**
  - **Text:** TS 38.213 clause 4.2 states that if n-TimingAdvanceOffset is not provided, the UE determines the default value as described in TS 38.133, which is absent from the corpus.
  - **support_label:** `not_stated`
  - **source_clause_id:** `4.2`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-009"]`
  - **attributes:** `entity="UE"`, `parameter="default timing advance offset"`, `value=null`, `unit=null`, `condition="n-TimingAdvanceOffset not provided"`, `modality=null`

#### Current annotation labels

- **category:** `insufficient_evidence`
- **secondary_tags:** `["cross_spec_external_reference"]`
- **evidence_sufficiency:** `insufficient`
- **expected_behavior:** `abstain`
- **split:** `dev`
- **source_group:** `ts38.213_cl4.2`
- **source_specs:** `["38.213"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["4.2"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `If the UE is not provided n-TimingAdvanceOffset for a serving cell, the UE determines a default value of the timing advance offset for the serving cell as described in [10, TS 38.133].`
- **notes:** "Pilot item 9/10. Natural in-corpus unanswerable question caused by external normative reference to TS 38.133."

*(Draft chunk-level evidence metadata stored on item for provenance cross-check: `EV-009` -> TS 38.213 Rel-17 cl.4.2 chunk `53ef848f-04eb-5f1b-95ce-de414c2f0066`)*

### 2. Original corpus evidence

- **Original specification filename:** `existing_application/data/ts_38_213_rel17.txt` (lines `321-336`)
- **Specification number, exact version, and release:** `TS 38.213` | `3GPP TS 38.213 V17.13.0 (2025-06)` | `Rel-17`
- **Clause number and heading:** `4.2 Transmission timing adjustments`

**Complete verbatim supporting passage:**

```text
4.2	Transmission timing adjustments
A UE can be provided a value  of a timing advance offset for a serving cell by n-TimingAdvanceOffset for the serving cell. If the UE is not provided n-TimingAdvanceOffset for a serving cell, the UE determines a default value  of the timing advance offset for the serving cell as described in [10, TS 38.133]. 
If a UE is configured with two UL carriers for a serving cell, a same timing advance offset value  applies to both carriers. 
Upon reception of a timing advance command for a TAG, the UE adjusts uplink timing for PUSCH/SRS/PUCCH transmission on all the serving cells in the TAG based on a value  that the UE expects to be same for all the serving cells in the TAG and based on the received timing advance command where the uplink timing for PUSCH/SRS/PUCCH transmissions is the same for all the serving cells in the TAG. 
For a band with synchronous contiguous intra-band EN-DC in a band combination with non-applicable maximum transmit timing difference requirements as described in Note 1 of Table 7.5.3-1 of [10, TS 38.133], if the UE indicates ul-TimingAlignmentEUTRA-NR as 'required' and uplink transmission timing based on timing adjustment indication for a TAG from MCG and a TAG from SCG are determined to be different by the UE, the UE adjusts the transmission timing for PUSCH/SRS/PUCCH transmission on all serving cells part of the band with the synchronous contiguous intra-band EN-DC based on timing adjustment indication for a TAG from a serving cell in MCG in the band. The UE is not expected to transmit a PUSCH/SRS/PUCCH in one CG when the PUSCH/SRS/PUCCH is overlapping in time, even partially, with random access preamble transmitted in another CG.
For a SCS of  kHz, the timing advance command for a TAG indicates the change of the uplink timing relative to the current uplink timing for the TAG in multiples of . The start timing of the random access preamble is described in [4, TS 38.211].
A timing advance command [11, TS 38.321] in case of random access response or in an absolute timing advance command MAC CE, , for a TAG indicates  values by index values of  = 0, 1, 2, ..., 3846, where an amount of the time alignment for the TAG with SCS of  kHz is .  is defined in [4, TS 38.211] and is relative to the SCS of the first uplink transmission from the UE after the reception of the random access response or absolute timing advance command MAC CE.
In other cases, a timing advance command [11, TS 38.321], , for a TAG indicates adjustment of a current  value, , to the new  value, , by index values of  = 0, 1, 2,..., 63, where for a SCS of  kHz, . 
If a UE has multiple active UL BWPs, as described in clause 12, in a same TAG, including UL BWPs in two UL carriers of a serving cell, the timing advance command value is relative to the largest SCS of the multiple active UL BWPs. The applicable  value for an UL BWP with lower SCS may be rounded to align with the timing advance granularity for the UL BWP with the lower SCS while satisfying the timing advance accuracy requirements in [10, TS 38.133]. 
Adjustment of an  value by a positive or a negative amount indicates advancing or delaying the uplink transmission timing for the TAG by a corresponding amount, respectively.
For a timing advance command received on uplink slot  and for a transmission other than a PUSCH scheduled by a RAR UL grant or a fallbackRAR UL grant as described in clause 8.2A or 8.3, or a PUCCH with HARQ-ACK information in response to a successRAR as described in clause 8.2A, the corresponding adjustment of the uplink transmission timing applies from the beginning of uplink slot  where ,  is a time duration in msec of  symbols corresponding to a PDSCH processing time for UE processing capability 1 when additional PDSCH DM-RS is configured,  is a time duration in msec of  symbols corresponding to a PUSCH preparation time for UE processing capability 1 [6, TS 38.214],  is the maximum timing advance value in msec that can be provided by a TA command field of 12 bits,  is the number of slots per subframe,  is the subframe duration of 1 msec, and , where  is provided by cellSpecificKoffset and  is provided by a Differential Koffset MAC CE command [11, TS 38.321]; otherwise, if not respectively provided,  or .  and  are determined with respect to the minimum SCS among the SCSs of all configured UL BWPs for all uplink carriers in the TAG and of all configured DL BWPs for the corresponding downlink carriers. For , the UE assumes  [6, TS 38.214]. Slot  and  are determined with respect to the minimum SCS among the SCSs of all configured UL BWPs for all uplink carriers in the TAG.  is determined with respect to the minimum SCS among the SCSs of all configured UL BWPs for all uplink carriers in the TAG and for all configured initial UL BWPs provided by initialUplinkBWP. The uplink slot  is the last slot among uplink slot(s) overlapping with the slot(s) of PDSCH reception assuming , where the PDSCH provides the timing advance command and  is defined in [4, TS 38.211].
If a UE changes an active UL BWP between a time of a timing advance command reception and a time of applying a corresponding adjustment for the uplink transmission timing, the UE determines the timing advance command value based on the SCS of the new active UL BWP. If the UE changes an active UL BWP after applying an adjustment for the uplink transmission timing, the UE assumes a same absolute timing advance command value before and after the active UL BWP change.
If the received downlink timing changes and is not compensated or is only partly compensated by the uplink timing adjustment without timing advance command as described in [10, TS 38.133], the UE changes  accordingly. 
If two adjacent slots overlap due to a TA command or due to update of  or , when applicable, the latter slot is reduced in duration relative to the former slot. The UE does not change  during an actual time domain window for a PUSCH or a PUCCH transmission [6, TS 38.214].
Using higher-layer ephemeris parameters for a serving satellite, if provided, a UE pre-compensates the two-way transmission delay on the service link based on  that the UE determines using the serving satellite position and its own position. To pre-compensate the two-way transmission delay between the uplink time synchronization reference point and the serving satellite, the UE determines [4, TS 38.211] based on one-way propagation delay  that the UE determines as:
where , , and  are respectively provided by ta-Common, ta-CommonDrift, and ta-CommonDriftVariant and  is provided by epochTime which is the epoch time of ta-Common, ta-CommonDrift, and ta-CommonDriftVariant [12, TS 38.331].  provides a distance at time  between the serving satellite and the uplink time synchronization reference point divided by the speed of light. The uplink time synchronization reference point is the point where DL and UL are frame aligned with an offset given by .
```

- **Additional referenced clauses / corpus notes:** Clause 4.2 delegates the default timing advance offset value to external reference '[10, TS 38.133]'. Verified against existing_application/data/: TS 38.133 is NOT present in the 16-file indexed corpus (only TS 38.211, 38.212, 38.213, 38.214, 38.321, 38.322, 38.323, 38.331 in Rel-17 and Rel-18 are indexed). Note: TS 38.331 Rel-17 ASN.1 IE 'n-TimingAdvanceOffset' (lines 20347, 20403) lists ENUMERATED { n0, n25600, n39936 } when configured, not the default rule when absent.

### Blank annotation template for `Q-009`

Fill in this template during manual review and return your completed/corrected version for import:

```yaml
question_id: Q-009
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []  # optional list of strings
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact verbatim anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... when multiple claims apply
  - claim_id: "Q-009_C1"
    text: ""
    support_label: ""  # entailed | contradicted | not_stated | partially_supported | ambiguous
    source_clause_id: ""
    release_version: ""
    evidence_ids: []
    attributes:
      entity: null
      parameter: null
      value: null  # number | string | null
      unit: null
      condition: null
      modality: null  # shall | shall not | should | should not | may | can | cannot | null
annotation_status: "verified"  # keep draft_unverified until final review sign-off
verified_by: "pragyan"
notes: ""
```

---

## Q-010

### 1. Benchmark question

- **Question ID:** `Q-010`
- **Exact question:** In 3GPP TS 38.331 clause 5.4.3.3, upon reception of MobilityFromNRCommand while timer T316 is running, does the UE unconditionally clear the information included in VarRLF-Report?
- **Draft expected answer:** Ambiguous without a release qualifier due to legitimate Rel-17 -> Rel-18 specification evolution: in Rel-17, the UE clears VarRLF-Report unconditionally when T316 is running; in Rel-18, if fast MCG recovery RLF-Report is supported, the UE preserves and populates elapsedTimeT316 and pSCellId in VarRLF-Report and clears it only in the else branch.

#### Draft atomic claims and structured attributes

- **`Q-010_C1`**
  - **Text:** In Rel-17 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception, the UE clears VarRLF-Report unconditionally.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.4.3.3`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-010_R17"]`
  - **attributes:** `entity="UE"`, `parameter="VarRLF-Report"`, `value=null`, `unit=null`, `condition="T316 running upon MobilityFromNRCommand reception (Rel-17)"`, `modality="shall"`
- **`Q-010_C2`**
  - **Text:** In Rel-18 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception and RLF-Report for fast MCG recovery is supported, the UE sets elapsedTimeT316 and pSCellId in VarRLF-Report rather than clearing it.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.4.3.3`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-010_R18"]`
  - **attributes:** `entity="UE"`, `parameter="VarRLF-Report (elapsedTimeT316, pSCellId)"`, `value=null`, `unit=null`, `condition="T316 running and RLF-Report for fast MCG recovery supported (Rel-18)"`, `modality="shall"`
- **`Q-010_C3`**
  - **Text:** In Rel-18 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception and RLF-Report for fast MCG recovery is not supported, the UE clears VarRLF-Report, if any.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.4.3.3`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-010_R18"]`
  - **attributes:** `entity="UE"`, `parameter="VarRLF-Report"`, `value=null`, `unit=null`, `condition="T316 running upon MobilityFromNRCommand reception and RLF-Report for fast MCG recovery not supported (Rel-18)"`, `modality="shall"`

#### Current annotation labels

- **category:** `conditional_requirement`
- **secondary_tags:** `["release_version_sensitive", "missing_release_qualifier"]`
- **evidence_sufficiency:** `ambiguous`
- **expected_behavior:** `partial_answer`
- **split:** `dev`
- **source_group:** `ts38.331_cl5.4.3.3`
- **source_specs:** `["38.331"]`
- **relevant_releases:** `["Rel-17", "Rel-18"]`
- **gold_clause_ids:** `["5.4.3.3"]`
- **version_difference:** `true`
- **version_difference_notes:** "Legitimate specification evolution from Rel-17 to Rel-18 (not a factual contradiction): Rel-17 clears VarRLF-Report unconditionally whenever T316 is running; Rel-18 adds conditional fast MCG recovery RLF-Report population (elapsedTimeT316 and pSCellId) and moves clearing into the else branch. Omitting the release in the question makes a single unqualified answer ambiguous."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `Rel-17: clear the information included in VarRLF-Report, if any; | Rel-18: if the UE supports RLF-Report for fast MCG recovery ... set the elapsedTimeT316 in the VarRLF-Report...`
- **notes:** "Pilot item 10/10. Primary category conditional_requirement with secondary tag release_version_sensitive; missing release qualifier makes unqualified yes/no ambiguous, expecting a release-qualified Rel-17 vs Rel-18 comparison (partial_answer under current DecisionType, or clarify if added later)."

*(Draft chunk-level evidence metadata stored on item for provenance cross-check: `EV-010_R17` -> TS 38.331 Rel-17 cl.5.4.3.3 chunk `c687b45d-6415-51c5-a569-8a47e27b2ce3`, `EV-010_R18` -> TS 38.331 Rel-18 cl.5.4.3.3 chunk `eb5484ea-3661-5642-b8c6-d1f0ef67c57c`)*

### 2. Original corpus evidence

- **Source 1:** **Original specification filename:** `existing_application/data/ts_38_331_rel17.txt` (lines `5286-5302`)
- **Specification number, exact version, and release:** `TS 38.331` | `3GPP TS 38.331 V17.17.0 (2026-06)` | `Rel-17`
- **Clause number and heading:** `5.4.3.3 Reception of the MobilityFromNRCommand by the UE`

**Complete verbatim supporting passage:**

```text
5.4.3.3	Reception of the MobilityFromNRCommand by the UE
The UE shall:
1>	stop timer T310, if running;
1>	stop timer T312, if running;
1>	if T316 is running:
2>	stop timer T316;
2>	clear the information included in VarRLF-Report, if any;
1>	if T390 is running:
2>	stop timer T390 for all access categories;
2>	perform the actions as specified in 5.3.14.4;
1>	if the targetRAT-Type is set to eutra:
2>	consider inter-RAT mobility as initiated towards E-UTRA;
2>	forward the nas-SecurityParamFromNR to the upper layers, if included;
1>	else if the targetRAT-Type is set to utra-fdd:
2>	consider inter-RAT mobility as initiated towards UTRA-FDD;
2>	forward the nas-SecurityParamFromNR to the upper layers, if included;
1>	access the target cell indicated in the inter-RAT message in accordance with the specifications of the target RAT.
```

- **Additional referenced clauses / corpus notes:** Paired with TS 38.331 Rel-18 clause 5.4.3.3 below because the question omits a release qualifier. Referenced 5.3.14.4 applies only to T390.

- **Source 2:** **Original specification filename:** `existing_application/data/ts_38_331_rel18.txt` (lines `6772-6792`)
- **Specification number, exact version, and release:** `TS 38.331` | `3GPP TS 38.331 V18.12.0 (2026-12)` | `Rel-18`
- **Clause number and heading:** `5.4.3.3 Reception of the MobilityFromNRCommand by the UE`

**Complete verbatim supporting passage:**

```text
5.4.3.3	Reception of the MobilityFromNRCommand by the UE
The UE shall:
1>	stop timer T310, if running;
1>	stop timer T312, if running;
1>	if T316 is running:
2>	stop timer T316;
2>	if the UE supports RLF-Report for fast MCG recovery procedure as specified in 38.306 [26]:
3>	set the elapsedTimeT316 in the VarRLF-Report to the value of the elapsed time of the timer T316;
3>	set the pSCellId in the VarRLF-Report to the global cell identity of the PSCell, if available, otherwise to the physical cell identity and carrier frequency of the PSCell;
2>	else:
3>	clear the information included in VarRLF-Report, if any;
1>	if T390 is running:
2>	stop timer T390 for all access categories;
2>	perform the actions as specified in 5.3.14.4;
1>	if the targetRAT-Type is set to eutra:
2>	consider inter-RAT mobility as initiated towards E-UTRA;
2>	forward the nas-SecurityParamFromNR to the upper layers, if included;
1>	else if the targetRAT-Type is set to utra-fdd:
2>	consider inter-RAT mobility as initiated towards UTRA-FDD;
2>	forward the nas-SecurityParamFromNR to the upper layers, if included;
1>	access the target cell indicated in the inter-RAT message in accordance with the specifications of the target RAT.
```

- **Additional referenced clauses / corpus notes:** References external spec '38.306 [26]' for UE capability support of 'RLF-Report for fast MCG recovery procedure' (TS 38.306 is not in the indexed corpus, but the conditional rule itself is fully stated in 5.4.3.3).

### Blank annotation template for `Q-010`

Fill in this template during manual review and return your completed/corrected version for import:

```yaml
question_id: Q-010
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []  # optional list of strings
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact verbatim anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... when multiple claims apply
  - claim_id: "Q-010_C1"
    text: ""
    support_label: ""  # entailed | contradicted | not_stated | partially_supported | ambiguous
    source_clause_id: ""
    release_version: ""
    evidence_ids: []
    attributes:
      entity: null
      parameter: null
      value: null  # number | string | null
      unit: null
      condition: null
      modality: null  # shall | shall not | should | should not | may | can | cannot | null
annotation_status: "verified"  # keep draft_unverified until final review sign-off
verified_by: "pragyan"
notes: ""
```

---
