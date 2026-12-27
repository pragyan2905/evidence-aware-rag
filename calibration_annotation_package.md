# Calibration Benchmark Manual Review Package (`20` Calibration Questions)

> **Review Rule:** All `20` calibration items below are currently `draft_unverified`. Verifier outputs are strictly excluded. Sections labeled **Benchmark Question** contain AI-drafted annotations for review; Sections labeled **Original Corpus Evidence** contain verbatim text directly from `existing_application/data/*.txt`.

---

## Permitted Schema Values & Annotation Guidelines Summary

Source of truth: `research/data/benchmark_schema.py`, `research/verification/schemas.py`, and `research/data/gold_labels/annotation_guidelines.md`.

| Field | Permitted Values | Notes |
|---|---|---|
| `category` (`BenchmarkCategory`) | `direct_factual`, `numeric_parameter`, `entity_relationship`, `conditional_requirement`, `normative_modality`, `multi_clause_reasoning`, `insufficient_evidence`, `contradictory_evidence` | Choose 1 primary category. |
| `secondary_tags` | List of short strings | Optional descriptive tags (e.g., `release_version_sensitive`, `missing_release_qualifier`, `cross_spec_external_reference`). |
| `evidence_sufficiency` (`EvidenceSufficiency`) | `sufficient`, `partial`, `insufficient`, `contradictory`, `ambiguous` | Use `insufficient` for missing corpus support; `ambiguous` for missing release qualifier where Rel-17 & Rel-18 differ. |
| `expected_behavior` (`DecisionType`) | `answer`, `partial_answer`, `abstain` | No `clarify` enum exists; complete release-qualified Rel-17 vs Rel-18 comparisons count as `answer`. |
| `gold_claims[].support_label` (`GoldClaimSupport`) | `entailed`, `contradicted`, `not_stated`, `partially_supported`, `ambiguous` | Use 5-way labels only. |
| `gold_claims[].attributes` (`ClaimAttributes`) | `entity`, `parameter`, `value`, `unit`, `condition`, `modality` (all nullable) | Populate only explicitly present attributes; leave `null` when inapplicable. |
| `version_difference` | `true`, `false` | `true` when Rel-17 and Rel-18 legitimately evolve on the target clause; explain in `version_difference_notes`. |
| `annotation_status` (`AnnotationStatus`) | `draft_unverified`, `verified` | Leave as `draft_unverified` until human review is imported. |
| `verified_by` | `"pragyan"` | Human reviewer identifier (never an LLM name). |

---

## Q-011

### 1. Benchmark question

- **Question ID:** `Q-011`
- **Exact question:** According to 3GPP TS 38.213 Release 17 clause 4.1, which synchronization signals does a UE receive during cell search, and which signals and channel in consecutive symbols form an SS/PBCH block?
- **Draft expected answer:** During cell search, the UE receives the primary synchronization signal (PSS) and secondary synchronization signal (SSS) as defined in TS 38.211. The UE assumes that reception occasions of PBCH, PSS, and SSS are in consecutive symbols and form an SS/PBCH block.

#### Draft atomic claims and structured attributes

- **`Q-011_C1`**
  - **Text:** A UE receives PSS and SSS (as defined in TS 38.211) to perform cell search.
  - **support_label:** `entailed`
  - **source_clause_id:** `4.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-011"]`
  - **attributes:** `entity="UE"`, `parameter="synchronization signals"`, `value="PSS and SSS"`, `unit=null`, `condition="cell search"`, `modality=null`
- **`Q-011_C2`**
  - **Text:** A UE assumes that reception occasions of PBCH, PSS, and SSS are in consecutive symbols and form an SS/PBCH block.
  - **support_label:** `entailed`
  - **source_clause_id:** `4.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-011"]`
  - **attributes:** `entity="UE"`, `parameter="SS/PBCH block composition"`, `value="PBCH, PSS, and SSS in consecutive symbols"`, `unit=null`, `condition="cell search"`, `modality="assumes"`

#### Current annotation labels

- **category:** `direct_factual`
- **secondary_tags:** `["entity"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `calibration`
- **source_group:** `ts38.213_cl4.1`
- **source_specs:** `["38.213"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["4.1"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `A UE receives the following synchronization signals (SS) in order to perform cell search: the primary synchronization signal (PSS) and secondary synchronization signal (SSS) as defined in [4, TS 38.211]. A UE assumes that reception occasions of a physical broadcast channel (PBCH), PSS, and SSS are in consecutive symbols, as defined in [4, TS 38.211], and form a SS/PBCH block.`
- **notes:** "Batch20 item 1/20 (calibration)."

### 2. Original corpus evidence

- **Original specification filename:** `existing_application/data/ts_38_213_rel17.txt` (lines `279-320`)
- **Specification number, exact version, and release:** `TS 38.213` | `3GPP TS 38.213 V17.13.0 (2025-06)` | `Rel-17`
- **Clause number and heading:** `4.1 Cell search`

**Complete verbatim supporting passage:**

```text
4.1	Cell search
Cell search is the procedure for a UE to acquire time and frequency synchronization with a cell and to detect the physical layer Cell ID of the cell. 
A UE receives the following synchronization signals (SS) in order to perform cell search: the primary synchronization signal (PSS) and secondary synchronization signal (SSS) as defined in [4, TS 38.211]. 
A UE assumes that reception occasions of a physical broadcast channel (PBCH), PSS, and SSS are in consecutive symbols, as defined in [4, TS 38.211], and form a SS/PBCH block. The UE assumes that SSS, PBCH DM-RS, and PBCH data have same EPRE. The UE may assume that the ratio of PSS EPRE to SSS EPRE in a SS/PBCH block is either 0 dB or 3 dB. If the UE has not been provided dedicated higher layer parameters, the UE may assume that the ratio of PDCCH DMRS EPRE to SSS EPRE is within -8 dB and 8 dB when the UE monitors PDCCHs for a DCI format 1_0 with CRC scrambled by SI-RNTI, P-RNTI, or RA-RNTI, or for a DCI format 2_7, or for a DCI format 4_0.
For a half frame with SS/PBCH blocks, the first symbol indexes for candidate SS/PBCH blocks are determined according to the SCS of SS/PBCH blocks as follows, where index 0 corresponds to the first symbol of the first slot in a half-frame. 
-	Case A - 15 kHz SCS: the first symbols of the candidate SS/PBCH blocks have indexes of . 
-	For operation without shared spectrum channel access:
-	For carrier frequencies smaller than or equal to 3 GHz, . 
-	For carrier frequencies within FR1 larger than 3 GHz, .
-	For operation with shared spectrum channel access, as described in [15, TS 37.213], .
-	Case B - 30 kHz SCS: the first symbols of the candidate SS/PBCH blocks have indexes . For carrier frequencies smaller than or equal to 3 GHz, . For carrier frequencies within FR1 larger than 3 GHz, .
-	Case C - 30 kHz SCS: the first symbols of the candidate SS/PBCH blocks have indexes . 
-	For operation without shared spectrum channel access
-	For paired spectrum operation
-	For carrier frequencies smaller than or equal to 3 GHz, . For carrier frequencies within FR1 larger than 3 GHz, . 
-	For unpaired spectrum operation
-	For carrier frequencies smaller than 1.88 GHz, . For carrier frequencies within FR1 equal to or larger than 1.88 GHz, .
-	For operation with shared spectrum channel access, .
-	Case D - 120 kHz SCS: the first symbols of the candidate SS/PBCH blocks have indexes . For carrier frequencies within FR2, .
-	Case E - 240 kHz SCS: the first symbols of the candidate SS/PBCH blocks have indexes . For carrier frequencies within FR2-1, .
-	Case F – 480 kHz SCS: the first symbols of the candidate SS/PBCH blocks have indexes . For carrier frequencies within FR2-2,  
-	Case G – 960 kHz SCS: the first symbols of the candidate SS/PBCH blocks have indexes . For carrier frequencies within FR2-2, 
From the above cases, if the SCS of SS/PBCH blocks is not provided by ssbSubcarrierSpacing, the applicable cases for a cell depend on a respective frequency band, as provided in [8-1, TS 38.101-1], [8-2, TS 38.101-2] and [8-5, TS 38.101-5]. A same case applies for all SS/PBCH blocks on the cell. If a 30 kHz SS/PBCH block SCS is indicated by ssbSubcarrierSpacing, Case B applies for frequency bands with only 15 kHz SS/PBCH block SCS as specified in [8-1, TS 38.101-1] and  [8-5, TS 38.101-5], and the case specified for 30 kHz SS/PBCH block SCS in [8-1, TS 38.101-1] and  [8-5, TS 38.101-5] applies for frequency bands with 30 kHz SS/PBCH block SCS or both 15 kHz and 30 kHz SS/PBCH block SCS as specified in [8-1, TS 38.101-1] and [8-5, TS 38.101-5]. For a UE configured to operate with carrier aggregation over a set of cells in a frequency band of FR2 or with frequency-contiguous carrier aggregation over a set of cells in a frequency band of FR1, if the UE is provided SCS values by ssbSubcarrierSpacing for receptions of SS/PBCH blocks on any cells from the set of cells, the UE expects the SCS values to be same. 
The candidate SS/PBCH blocks in a half frame are indexed in an ascending order in time from 0 to , where  is determined according to SS/PBCH block patterns for Cases A through G.  is a maximum number of SS/PBCH block indexes in a cell, and the maximum number of transmitted SS/PBCH blocks within a half frame is .
-	For operation without shared spectrum channel access in FR1 and FR2, and for operation with shared spectrum channel access in FR2-2, 
-	For operation with shared spectrum channel access in FR1,  for  and 15 kHz SCS of SS/PBCH blocks and for  and 30 kHz SCS of SS/PBCH blocks 
For , a UE determines the 2 LSB bits of a candidate SS/PBCH block index per half frame from a one-to-one mapping with an index of the DM-RS sequence transmitted in the PBCH as described in [4, TS 38.211].
For , a UE determines the 3 LSB bits of a candidate SS/PBCH block index per half frame from a one-to-one mapping with an index of the DM-RS sequence transmitted in the PBCH as described in [4, TS 38.211]
-	for , the UE determines the 1 MSB bit of the candidate SS/PBCH block index from PBCH payload bit  as described in [5, TS 38.212]
-	for , the UE determines the 2 MSB bits of the candidate SS/PBCH block index from PBCH payload bits  as described in [5, TS 38.212]
-	for , the UE determines the 3 MSB bits of the candidate SS/PBCH block index from PBCH payload bits  as described in [5, TS 38.212]
A UE can be provided per serving cell by ssb-periodicityServingCell a periodicity of the half frames for reception of the SS/PBCH blocks for the serving cell. If the UE is not configured a periodicity of the half frames for receptions of the SS/PBCH blocks, the UE assumes a periodicity of a half frame. A UE assumes that the periodicity is same for all SS/PBCH blocks in the serving cell.
For initial cell selection, a UE may assume that half frames with SS/PBCH blocks occur with a periodicity of 2 frames. 
For operation without shared spectrum channel access, an SS/PBCH block index is same as a candidate SS/PBCH block index.
For operation with shared spectrum channel access, a UE assumes that transmission of SS/PBCH blocks in a half frame is within a discovery burst transmission window that starts from the first symbol of the first slot in a half-frame. The UE can be provided per serving cell by discoveryBurstWindowLength a duration of the discovery burst transmission window. If discoveryBurstWindowLength is not provided, the UE assumes that the duration of the discovery burst transmission window is a half frame. For a serving cell, the UE assumes that a periodicity of the discovery burst transmission window is same as a periodicity of half frames for receptions of SS/PBCH blocks in the serving cell. The UE assumes that one or more SS/PBCH blocks indicated by ssb-PositionsInBurst may be transmitted within the discovery burst transmission window and have candidate SS/PBCH blocks indexes corresponding to SS/PBCH block indexes provided by ssb-PositionsInBurst. If MSB , , of ssb-PositionsInBurst is set to 1, the UE assumes that SS/PBCH block(s) within the discovery burst transmission window with candidate SS/PBCH block index(es) corresponding to SS/PBCH block index equal to  may be transmitted; if MSB  is set to 0, the UE assumes that the SS/PBCH block(s) are not transmitted. If MSB , , of inOneGroup is set to 1, and MSB , , of groupPresence is set to 1, the UE assumes that SS/PBCH block(s) within the discovery burst transmission window with candidate SS/PBCH block index(es) corresponding to SS/PBCH block index determined by  and  may be transmitted; otherwise, the UE assumes that the SS/PBCH block(s) are not transmitted.
For operation with shared spectrum channel access in FR1, a UE assumes that SS/PBCH blocks in a serving cell that are within a same discovery burst transmission window or across discovery burst transmission windows are quasi co-located with respect to average gain, quasi co-location 'typeA' and 'typeD' properties, when applicable [6, TS 38.214], if a value of  is same among the SS/PBCH blocks.  is an index of a DM-RS sequence transmitted in a PBCH of a corresponding SS/PBCH block, and  is either provided by ssb-PositionQCL or, if ssb-PositionQCL is not provided, obtained from a MIB provided by a SS/PBCH block according to Table 4.1-1 with  [4, TS 38.211]. The UE can determine an SS/PBCH block index according to , or according to  where  is the candidate SS/PBCH block index. The UE assumes that within a discovery burst transmission window, a number of transmitted SS/PBCH blocks on a serving cell is not larger than  and a number of transmitted SS/PBCH blocks with a same SS/PBCH block index is not larger than one.
Table 4.1-1: Mapping between the combination of subCarrierSpacingCommon and LSB of ssb-SubcarrierOffset to  for operation with shared spectrum channel access in FR1
For operation with shared spectrum channel access in FR2-2, a UE assumes that SS/PBCH blocks in a serving cell that are within a same discovery burst transmission window or across discovery burst transmission windows are quasi co-located with respect to average gain, quasi co-location 'typeA' and 'typeD' properties, when applicable, if a value of  is same among the SS/PBCH blocks, where  is the candidate SS/PBCH block index.  is either provided by ssb-PositionQCL or, if ssb-PositionQCL is not provided, obtained from a MIB provided by a SS/PBCH block according to Table 4.1-2. The UE can determine an SS/PBCH block index according to . The UE assumes that within a discovery burst transmission window, a number of transmitted SS/PBCH blocks on a serving cell is not larger than  and a number of transmitted SS/PBCH blocks with a same SS/PBCH block index is not larger than one.
Table 4.1-2: Mapping between subCarrierSpacingCommon to  for operation with shared spectrum channel access in FR2-2
For operation without shared spectrum channel access in FR2-2, a UE expects a MIB in a SS/PBCH block to provide subCarrierSpacingCommon = 'scs30or120'.
Upon detection of a SS/PBCH block, the UE determines from MIB that a CORESET for Type0-PDCCH CSS set, as described in clause 13, is present if  [4, TS 38.211] for FR1 or if  for FR2. The UE determines from MIB that a CORESET for Type0-PDCCH CSS set is not present if  for FR1 or if  for FR2; the CORESET for Type0-PDCCH CSS set may be provided by PDCCH-ConfigCommon. 
For a serving cell without transmission of SS/PBCH blocks, a UE acquires time and frequency synchronization with the serving cell based on receptions of SS/PBCH blocks on the PCell, or on the PSCell, or on an SCell if applicable as described in [10, TS 38.133], of the cell group for the serving cell.
```

### Blank annotation template for `Q-011`

```yaml
question_id: Q-011
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact contiguous anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... as needed
  - claim_id: "Q-011_C1"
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

## Q-012

### 1. Benchmark question

- **Question ID:** `Q-012`
- **Exact question:** In 3GPP TS 38.321 Release 17 clause 6.2.1, what is the bit size of the LCID field in a MAC subheader, how many additional eLCID octets follow when LCID is 34 versus 33, and what are the possible sizes of the eLCID field?
- **Draft expected answer:** In a MAC subheader, the LCID field is 6 bits. If LCID is set to 34, 1 additional octet containing the eLCID field follows; if LCID is set to 33, 2 additional octets containing the eLCID field follow. The eLCID field size is either 8 bits or 16 bits.

#### Draft atomic claims and structured attributes

- **`Q-012_C1`**
  - **Text:** The size of the LCID field in a MAC subheader is 6 bits.
  - **support_label:** `entailed`
  - **source_clause_id:** `6.2.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-012"]`
  - **attributes:** `entity="MAC subheader"`, `parameter="LCID field size"`, `value=6`, `unit="bits"`, `condition=null`, `modality=null`
- **`Q-012_C2`**
  - **Text:** If the LCID field is set to 34, 1 additional octet containing the eLCID field is present following the LCID octet.
  - **support_label:** `entailed`
  - **source_clause_id:** `6.2.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-012"]`
  - **attributes:** `entity="MAC subheader"`, `parameter="additional eLCID octets"`, `value=1`, `unit="octet"`, `condition="LCID field is set to 34"`, `modality=null`
- **`Q-012_C3`**
  - **Text:** If the LCID field is set to 33, 2 additional octets containing the eLCID field are present following the LCID octet.
  - **support_label:** `entailed`
  - **source_clause_id:** `6.2.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-012"]`
  - **attributes:** `entity="MAC subheader"`, `parameter="additional eLCID octets"`, `value=2`, `unit="octets"`, `condition="LCID field is set to 33"`, `modality=null`
- **`Q-012_C4`**
  - **Text:** The size of the eLCID field is either 8 bits or 16 bits.
  - **support_label:** `entailed`
  - **source_clause_id:** `6.2.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-012"]`
  - **attributes:** `entity="MAC subheader"`, `parameter="eLCID field size"`, `value="8 or 16"`, `unit="bits"`, `condition=null`, `modality=null`

#### Current annotation labels

- **category:** `numeric_parameter`
- **secondary_tags:** `["conditional"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `calibration`
- **source_group:** `ts38.321_cl6.2.1`
- **source_specs:** `["38.321"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["6.2.1"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `The size of the LCID field is 6 bits. If the LCID field is set to 34, one additional octet is present in the MAC subheader containing the eLCID field... If the LCID field is set to 33, two additional octets are present... The size of the eLCID field is either 8 bits or 16 bits.`
- **notes:** "Batch20 item 2/20 (calibration)."

### 2. Original corpus evidence

- **Original specification filename:** `existing_application/data/ts_38_321_rel17.txt` (lines `4705-4721`)
- **Specification number, exact version, and release:** `TS 38.321` | `3GPP TS 38.321 V17.15.0 (2025-12)` | `Rel-17`
- **Clause number and heading:** `6.2.1 MAC subheader for DL-SCH and UL-SCH`

**Complete verbatim supporting passage:**

```text
6.2.1	MAC subheader for DL-SCH and UL-SCH
The MAC subheader consists of the following fields:
-	LCID: The Logical Channel ID field identifies the logical channel instance of the corresponding MAC SDU or the type of the corresponding MAC CE or padding as described in Tables 6.2.1-1, 6.2.1-1c and 6.2.1-2 for the DL-SCH and UL-SCH respectively. There is one LCID field per MAC subheader. The size of the LCID field is 6 bits. If the LCID field is set to 34, one additional octet is present in the MAC subheader containing the eLCID field and follow the octet containing LCID field. If the LCID field is set to 33, two additional octets are present in the MAC subheader containing the eLCID field and these two additional octets follow the octet containing LCID field;
NOTE 1:	For MBS broadcast, a logical channel is identified based on G-RNTI and LCID if the same LCID is allocated for logical channels corresponding to different G-RNTIs.
-	eLCID: The extended Logical Channel ID field identifies the logical channel instance of the corresponding MAC SDU or the type of the corresponding MAC CE as described in tables 6.2.1-1a, 6.2.1-1b, 6.2.1-2a and 6.2.1-2b for the DL-SCH and UL-SCH respectively. The size of the eLCID field is either 8 bits or 16 bits.
NOTE 2:	The extended Logical Channel ID space using two-octet eLCID and the relevant MAC subheader format is used, only when configured, on the NR backhaul links between IAB nodes or between IAB node and IAB Donor, or for multicast MTCHs.
-	L: The Length field indicates the length of the corresponding MAC SDU or variable-sized MAC CE in bytes. There is one L field per MAC subheader except for subheaders corresponding to fixed-sized MAC CEs, padding, and MAC SDUs containing UL CCCH. The size of the L field is indicated by the F field;
-	F: The Format field indicates the size of the Length field. There is one F field per MAC subheader except for subheaders corresponding to fixed-sized MAC CEs, padding, and MAC SDUs containing UL CCCH. The size of the F field is 1 bit. The value 0 indicates 8 bits of the Length field. The value 1 indicates 16 bits of the Length field. If the size of the MAC SDU or variable-sized MAC control element is less than 256 bytes, the value of the F field is set to 0, otherwise it is set to 1;
-	R: Reserved bit, set to 0.
The MAC subheader is octet aligned.
Table 6.2.1-1 Values of LCID for DL-SCH
Table 6.2.1-1a Values of two-octet eLCID for DL-SCH
Table 6.2.1-1b Values of one-octet eLCID for DL-SCH
Table 6.2.1-1c Values of LCID for MBS broadcast on DL-SCH
Table 6.2.1-2 Values of LCID for UL-SCH
Table 6.2.1-2a Values of two-octet eLCID for UL-SCH
Table 6.2.1-2b Values of one-octet eLCID for UL-SCH
```

### Blank annotation template for `Q-012`

```yaml
question_id: Q-012
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact contiguous anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... as needed
  - claim_id: "Q-012_C1"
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

## Q-013

### 1. Benchmark question

- **Question ID:** `Q-013`
- **Exact question:** In 3GPP TS 38.331 Release 17 clause 5.3.8.3, how long shall the UE delay the subsequent RRCRelease reception actions, and what optional condition allows acting earlier?
- **Draft expected answer:** The UE shall delay the subsequent clause 5.3.8.3 actions by 60 ms from the moment the RRCRelease message was received, or optionally when lower layers indicate that receipt of the RRCRelease message has been successfully acknowledged, whichever is earlier.

#### Draft atomic claims and structured attributes

- **`Q-013_C1`**
  - **Text:** The UE shall delay the actions defined in clause 5.3.8.3 by 60 ms from RRCRelease reception, or optionally until lower layers indicate successful acknowledgement, whichever is earlier.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.3.8.3`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-013"]`
  - **attributes:** `entity="UE"`, `parameter="RRCRelease action delay"`, `value=60`, `unit="ms"`, `condition="from RRCRelease reception or earlier lower-layer acknowledgement"`, `modality="shall"`

#### Current annotation labels

- **category:** `numeric_parameter`
- **secondary_tags:** `["normative", "conditional"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `calibration`
- **source_group:** `ts38.331_cl5.3.8.3`
- **source_specs:** `["38.331"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["5.3.8.3"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `The UE shall: 1> delay the following actions defined in this clause 60 ms from the moment the RRCRelease message was received or optionally when lower layers indicate that the receipt of the RRCRelease message has been successfully acknowledged, whichever is earlier;`
- **notes:** "Batch20 item 3/20 (calibration). Avoids VarRLF-Report overlap with Q-010; specifically queries the 60 ms delay rule."

### 2. Original corpus evidence

- **Original specification filename:** `existing_application/data/ts_38_331_rel17.txt` (lines `4346-4467`)
- **Specification number, exact version, and release:** `TS 38.331` | `3GPP TS 38.331 V17.17.0 (2026-06)` | `Rel-17`
- **Clause number and heading:** `5.3.8.3 Reception of the RRCRelease by the UE`

**Complete verbatim supporting passage:**

```text
5.3.8.3	Reception of the RRCRelease by the UE
The UE shall:
1>	delay the following actions defined in this clause 60 ms from the moment the RRCRelease message was received or optionally when lower layers indicate that the receipt of the RRCRelease message has been successfully acknowledged, whichever is earlier;
NOTE 0:	When the RRCRelease message is received on a HARQ process with disabled HARQ feedback, and when STATUS reporting, as defined in TS 38.322 [4], has not been triggered for a logical channel associated with the SRB1, the lower layers can be considered to have indicated that the receipt of the RRCRelease message has been successfully acknowledged.
1>	stop timer T380, if running;
1>	stop timer T320, if running;
1>	if timer T316 is running;
2>	stop timer T316;
2>	clear the information included in VarRLF-Report, if any;
1>	stop timer T350, if running;
1>	stop timer T346g, if running;
1>	if the AS security is not activated:
2>	ignore any field included in RRCRelease message except waitTime;
2>	perform the actions upon going to RRC_IDLE as specified in 5.3.11 with the release cause 'other' upon which the procedure ends;
1>	if the RRCRelease message includes redirectedCarrierInfo indicating redirection to eutra:
2>	if cnType is included:
3>	after the cell selection, indicate the available CN Type(s) and the received cnType to upper layers;
NOTE 1:	Handling the case if the E-UTRA cell selected after the redirection does not support the core network type specified by the cnType, is up to UE implementation.
2>	if voiceFallbackIndication is included:
3>	consider the RRC connection release was for EPS fallback for IMS voice (see TS 23.502 [43]);
1>	if the RRCRelease message includes the cellReselectionPriorities:
2>	store the cell reselection priority information provided by the cellReselectionPriorities;
2>	if the t320 is included:
3>	start timer T320, with the timer value set according to the value of t320;
1>	else:
2>	apply the cell reselection priority information broadcast in the system information;
1>	if deprioritisationReq is included and the UE supports RRC connection release with deprioritisation:
2>	start or restart timer T325 with the timer value set to the deprioritisationTimer signalled;
2>	store the deprioritisationReq until T325 expiry;
NOTE 1a:	The UE stores the deprioritisation request irrespective of any cell reselection absolute priority assignments (by dedicated or common signalling) and regardless of RRC connections in NR or other RATs unless specified otherwise.
1>	if the RRCRelease includes the measIdleConfig:
2>	if T331 is running:
3> stop timer T331;
3>	perform the actions as specified in 5.7.8.3;
2>	if the measIdleConfig is set to setup:
3>	store the received measIdleDuration in VarMeasIdleConfig;
3>	start timer T331 with the value set to measIdleDuration;
3>	if the measIdleConfig contains measIdleCarrierListNR:
4>	store the received measIdleCarrierListNR in VarMeasIdleConfig;
3>	if the measIdleConfig contains measIdleCarrierListEUTRA:
4>	store the received measIdleCarrierListEUTRA in VarMeasIdleConfig;
3>	if the measIdleConfig contains validityAreaList:
4>	store the received validityAreaList in VarMeasIdleConfig;
1>	if the RRCRelease includes suspendConfig:
2>	reset MAC and release the default MAC Cell Group configuration, if any;
2>	apply the received suspendConfig except the received nextHopChainingCount;
2>	if the sdt-Config is configured:
3>	for each of the DRB in the sdt-DRB-List:
4>	consider the DRB to be configured for SDT;
3>	if sdt-SRB2-Indication is configured:
4>	consider the SRB2 to be configured for SDT;
3>	for each RLC bearer (except those associated with broadcast MRBs) that is not suspended:
4>	re-establish the RLC entity as specified in TS 38.322 [4];
3>	for SRB2 (if it is resumed) and for SRB1:
4>	trigger the PDCP entity to perform SDU discard as specified in TS 38.323 [5];
3>	if sdt-MAC-PHY-CG-Config is configured:
4>	configure the PCell with the configured grant resources for SDT and instruct the MAC entity to start the cg-SDT-TimeAlignmentTimer;
2>	if srs-PosRRC-Inactive is configured:
3>	apply the configuration and instruct MAC to start the inactivePosSRS-TimeAlignmentTimer;
NOTE 1b:	The Network should provide full configuration to UE for SRS for Positioning in RRC_INACTIVE.
2>	remove all the entries within the MCG and the SCG VarConditionalReconfig, if any;
2>	for each measId of the MCG measConfig and for each measId of the SCG measConfig, if configured, if the associated reportConfig has a reportType set to condTriggerConfig:
3>	for the associated reportConfigId:
4>	remove the entry with the matching reportConfigId from the reportConfigList within the VarMeasConfig;
3>	if the associated measObjectId is only associated to a reportConfig with reportType set to condTriggerConfig:
4>	remove the entry with the matching measObjectId from the measObjectList within the VarMeasConfig;
3>	remove the entry with the matching measId from the measIdList within the VarMeasConfig;
2>	if the UE is acting as L2 U2N Remote UE:
3>	if the PC5-RRC connection with the U2N Relay UE is determined to be released:
4>	indicate upper layers to trigger PC5 unicast link release;
3>	else (i.e., maintain the PC5 RRC connection):
4>	establish or re-establish (e.g. via release and add) SL RLC entity for SRB1;
2>	else:
3>	re-establish RLC entities for SRB1;
2>	if the RRCRelease message with suspendConfig was received in response to an RRCResumeRequest or an RRCResumeRequest1:
3>	stop the timer T319 if running;
3>	in the stored UE Inactive AS context:
4>	replace the KgNB and KRRCint keys with the current KgNB and KRRCint keys;
4>	replace the nextHopChainingCount with the value of nextHopChainingCount received in the RRCRelease message;
4>	replace the cellIdentity with the cellIdentity of the cell the UE has received the RRCRelease message;
4>	if the suspendConfig contains the sl-UEIdentityRemote (i.e. the UE is a L2 U2N Remote UE):
5>	replace the C-RNTI with the value of the sl-UEIdentityRemote;
5>	replace the physical cell identity with the value of the sl-PhysCellId in sl-ServingCellInfo contained in the discovery message received from the connected L2 U2N Relay UE;
4> else:
5>	replace the C-RNTI with the C-RNTI used in the cell (see TS 38.321 [3]) the UE has received the RRCRelease message;
5>	replace the physical cell identity with the physical cell identity of the cell the UE has received the RRCRelease message;
3>	replace the nextHopChainingCount with the value associated with the current KgNB;
3>	stop the timer T319a if running and consider SDT procedure is not ongoing;
2>	else:
3>	store in the UE Inactive AS Context the nextHopChainingCount received in the RRCRelease message, the current KgNB and KRRCint keys, the ROHC state, the EHC context(s), the UDC state, the stored QoS flow to DRB mapping rules, the application layer measurement configuration, the C-RNTI used in the source PCell, the cellIdentity and the physical cell identity of the source PCell, the spCellConfigCommon within ReconfigurationWithSync of the NR PSCell (if configured) and all other parameters configured except for:
-	parameters within ReconfigurationWithSync of the PCell;
-	parameters within ReconfigurationWithSync of the NR PSCell, if configured;
-	parameters within MobilityControlInfoSCG of the E-UTRA PSCell, if configured;
-	servingCellConfigCommonSIB;
-	sl-L2RelayUE-Config, if configured;
-	sl-L2RemoteUE-Config, if configured;
NOTE 1c:	suspendConfig is not stored as part of UE Inactive AS Context, except for the fields explicitly specified.
3>	store any previously or subsequently received application layer measurement report containers for which no segment, or full message, has been submitted to lower layers for transmission;
NOTE 2:	NR sidelink communication/discovery related configurations and logged measurement configuration are not stored as UE Inactive AS Context, when UE enters RRC_INACTIVE.
2>	suspend all SRB(s) and DRB(s) and multicast MRB(s), except SRB0 and broadcast MRBs;
2>	indicate PDCP suspend to lower layers of all DRBs and multicast MRBs;
2>	release Uu Relay RLC channel(s), if configured;
2>	release PC5 Relay RLC channel(s), if configured;
2>	release the SRAP entity, if configured;
NOTE 2a:	A L2 U2N Relay UE may re-establish the SL-RLC0, SL-RLC1 and SRAP entity after release.
2>	if the t380 is included:
3>	start timer T380, with the timer value set to t380;
2>	if the RRCRelease message is including the waitTime:
3>	start timer T302 with the value set to the waitTime;
3>	inform upper layers that access barring is applicable for all access categories except categories '0' and '2';
2>	if T390 is running:
3>	stop timer T390 for all access categories;
3>	perform the actions as specified in 5.3.14.4;
2>	indicate the suspension of the RRC connection to upper layers;
2>	if the UE is capable of L2 U2N Remote UE:
3>	enter RRC_INACTIVE, and perform either cell selection as specified in TS 38.304 [20], or relay selection as specified in clause 5.8.15.3, or both;
2>	else:
3>	enter RRC_INACTIVE and perform cell selection as specified in TS 38.304 [20];
1>	else:
2>	perform the actions upon going to RRC_IDLE as specified in 5.3.11, with the release cause 'other'.
NOTE 3:	Whether to release the PC5 unicast link is left to L2 U2N Remote UE's implementation.
NOTE 4:	It is left to UE implementation whether to stop T430, if running, when going to RRC_INACTIVE.
```

### Blank annotation template for `Q-013`

```yaml
question_id: Q-013
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact contiguous anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... as needed
  - claim_id: "Q-013_C1"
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

## Q-014

### 1. Benchmark question

- **Question ID:** `Q-014`
- **Exact question:** In 3GPP TS 38.321 Release 17 clause 5.4.3.1.3, during a DAPS handover prior to successful completion of the target Random Access procedure, how do the logical channel selection rules differ between the target MAC entity and the source MAC entity?
- **Draft expected answer:** Before successful completion of the Random Access procedure initiated for DAPS handover, the target MAC entity shall not select logical channel(s) corresponding to non-DAPS DRB(s) for the RAR UL grant or MSGA payload UL grant, whereas the source MAC entity shall select only logical channel(s) corresponding to DAPS DRB(s) during DAPS handover.

#### Draft atomic claims and structured attributes

- **`Q-014_C1`**
  - **Text:** Before successful completion of the Random Access procedure initiated for DAPS handover, the target MAC entity shall not select logical channels corresponding to non-DAPS DRBs for a RAR UL grant or MSGA payload UL grant.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.4.3.1.3`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-014"]`
  - **attributes:** `entity="target MAC entity"`, `parameter="logical channel selection (non-DAPS DRBs)"`, `value=null`, `unit=null`, `condition="before successful completion of RA for DAPS handover"`, `modality="shall not"`
- **`Q-014_C2`**
  - **Text:** During DAPS handover, the source MAC entity shall select only logical channels corresponding to DAPS DRBs.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.4.3.1.3`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-014"]`
  - **attributes:** `entity="source MAC entity"`, `parameter="logical channel selection (DAPS DRBs only)"`, `value=null`, `unit=null`, `condition="during DAPS handover"`, `modality="shall"`

#### Current annotation labels

- **category:** `entity_relationship`
- **secondary_tags:** `["normative", "conditional"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `calibration`
- **source_group:** `ts38.321_cl5.4.3.1.3`
- **source_specs:** `["38.321"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["5.4.3.1.3"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `Before the successful completion of the Random Access procedure initiated for DAPS handover, the target MAC entity shall not select the logical channel(s) corresponding to non-DAPS DRB(s) for the uplink grant received in a Random Access Response or the uplink grant for the transmission of the MSGA payload. The source MAC entity shall select only the logical channel(s) corresponding to DAPS DRB(s) during DAPS handover.`
- **notes:** "Batch20 item 4/20 (calibration)."

### 2. Original corpus evidence

- **Original specification filename:** `existing_application/data/ts_38_321_rel17.txt` (lines `1640-1686`)
- **Specification number, exact version, and release:** `TS 38.321` | `3GPP TS 38.321 V17.15.0 (2025-12)` | `Rel-17`
- **Clause number and heading:** `5.4.3.1.3 Allocation of resources`

**Complete verbatim supporting passage:**

```text
5.4.3.1.3	Allocation of resources
Before the successful completion of the Random Access procedure initiated for DAPS handover, the target MAC entity shall not select the logical channel(s) corresponding to non-DAPS DRB(s) for the uplink grant received in a Random Access Response or the uplink grant for the transmission of the MSGA payload. The source MAC entity shall select only the logical channel(s) corresponding to DAPS DRB(s) during DAPS handover.
The MAC entity shall, when a new transmission is performed:
1>	allocate resources to the logical channels as follows:
2>	logical channels selected in clause 5.4.3.1.2 for the UL grant with Bj > 0 are allocated resources in a decreasing priority order. If the PBR of a logical channel is set to infinity, the MAC entity shall allocate resources for all the data that is available for transmission on the logical channel before meeting the PBR of the lower priority logical channel(s);
2>	decrement Bj by the total size of MAC SDUs served to logical channel j above;
2>	if any resources remain, all the logical channels selected in clause 5.4.3.1.2 are served in a strict decreasing priority order (regardless of the value of Bj) until either the data for that logical channel or the UL grant is exhausted, whichever comes first. Logical channels configured with equal priority should be served equally.
NOTE 1:	The value of Bj can be negative.
If the MAC entity is requested to simultaneously transmit multiple MAC PDUs, or if the MAC entity receives the multiple UL grants within one or more coinciding PDCCH occasions (i.e. on different Serving Cells), it is up to UE implementation in which order the grants are processed.
The UE shall also follow the rules below during the scheduling procedures above:
-	the UE should not segment an RLC SDU (or partially transmitted SDU or retransmitted RLC PDU) if the whole SDU (or partially transmitted SDU or retransmitted RLC PDU) fits into the remaining resources of the associated MAC entity;
-	if the UE segments an RLC SDU from the logical channel, it shall maximize the size of the segment to fill the grant of the associated MAC entity as much as possible;
-	the UE should maximise the transmission of data;
-	if the MAC entity is given a UL grant size that is equal to or larger than 8 bytes (when eLCID is not used) or 10 bytes (when eLCID is used) while having data available and allowed (according to clause 5.4.3.1) for transmission, the MAC entity shall not transmit only padding BSR and/or padding.
The MAC entity shall:
1>	if the MAC entity is configured with enhancedSkipUplinkTxDynamic with value true and the grant indicated to the HARQ entity was addressed to a C-RNTI, or if the MAC entity is configured with enhancedSkipUplinkTxConfigured with value true and the grant indicated to the HARQ entity is a configured uplink grant:
2>	if there is no UCI to be multiplexed on this PUSCH transmission as specified in TS 38.213 [6]; and
2>	if there is no aperiodic CSI requested for this PUSCH transmission as specified in TS 38.212 [9]; and
2>	if the MAC PDU includes zero MAC SDUs; and
2>	if the MAC PDU includes only the periodic BSR and there is no data available for any LCG, or the MAC PDU includes only the padding BSR:
3>	not generate a MAC PDU for the HARQ entity.
1>	else if the MAC entity is configured with skipUplinkTxDynamic with value true and the grant indicated to the HARQ entity was addressed to a C-RNTI, or the grant indicated to the HARQ entity is a configured uplink grant:
2>	if there is no aperiodic CSI requested for this PUSCH transmission as specified in TS 38.212 [9]; and
2>	if the MAC PDU includes zero MAC SDUs; and
2>	if the MAC PDU includes only the periodic BSR and there is no data available for any LCG, or the MAC PDU includes only the padding BSR:
3>	not generate a MAC PDU for the HARQ entity.
Logical channels shall be prioritised in accordance with the following order (highest priority listed first):
-	MAC CE for C-RNTI, or data from UL-CCCH;
-	MAC CE for (Enhanced) BFR, or MAC CE for Configured Grant Confirmation, or MAC CE for Multiple Entry Configured Grant Confirmation;
-	MAC CE for Sidelink Configured Grant Confirmation;
-	MAC CE for LBT failure;
-	MAC CE for Timing Advance Report;
-	MAC CE for SL-BSR prioritized according to clause 5.22.1.6;
-	MAC CE for (Extended) BSR, with exception of BSR included for padding;
-	MAC CE for (Enhanced) Single Entry PHR, or MAC CE for (Enhanced) Multiple Entry PHR;
-	MAC CE for Positioning Measurement Gap Activation/Deactivation Request;
-	MAC CE for the number of Desired Guard Symbols;
-	MAC CE for Case-6 Timing Request;
-	MAC CE for (Extended) Pre-emptive BSR;
-	MAC CE for SL-BSR, with exception of SL-BSR prioritized according to clause 5.22.1.6 and SL-BSR included for padding;
-	MAC CE for IAB-MT Recommended Beam Indication, or MAC CE for Desired IAB-MT PSD range, or MAC CE for Desired DL Tx Power Adjustment;
-	data from any Logical Channel, except data from UL-CCCH;
-	MAC CE for Recommended bit rate query;
-	MAC CE for BSR included for padding;
-	MAC CE for SL-BSR included for padding.
NOTE 2:	Prioritization among MAC CEs of same priority is up to UE implementation.
The MAC entity shall prioritize any MAC CE listed in a higher order than 'data from any Logical Channel, except data from UL-CCCH' over NR sidelink transmission.
```

### Blank annotation template for `Q-014`

```yaml
question_id: Q-014
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact contiguous anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... as needed
  - claim_id: "Q-014_C1"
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

## Q-015

### 1. Benchmark question

- **Question ID:** `Q-015`
- **Exact question:** According to 3GPP TS 38.322 Release 17 clause 5.3.4, once STATUS reporting has been triggered at the receiving side of an AM RLC entity, how does the running state of t-StatusProhibit determine STATUS PDU construction and submission?
- **Draft expected answer:** If t-StatusProhibit is not running, the receiving AM RLC entity shall construct a STATUS PDU and submit it to lower layer at the first transmission opportunity indicated by lower layer. If t-StatusProhibit is running, it shall wait until the first transmission opportunity after t-StatusProhibit expires and construct a single STATUS PDU (even if triggered several times while running) and submit it to lower layer.

#### Draft atomic claims and structured attributes

- **`Q-015_C1`**
  - **Text:** When STATUS reporting is triggered and t-StatusProhibit is not running, the receiving AM RLC entity shall construct a STATUS PDU and submit it to lower layer at the first transmission opportunity indicated by lower layer.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.3.4`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-015"]`
  - **attributes:** `entity="receiving side of AM RLC entity"`, `parameter="STATUS PDU submission"`, `value=null`, `unit=null`, `condition="STATUS reporting triggered and t-StatusProhibit not running"`, `modality="shall"`
- **`Q-015_C2`**
  - **Text:** When STATUS reporting is triggered and t-StatusProhibit is running, the receiving AM RLC entity shall construct a single STATUS PDU at the first lower-layer transmission opportunity after t-StatusProhibit expires, even if triggered multiple times while running.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.3.4`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-015"]`
  - **attributes:** `entity="receiving side of AM RLC entity"`, `parameter="STATUS PDU construction count"`, `value=1`, `unit="PDU"`, `condition="STATUS reporting triggered while t-StatusProhibit running"`, `modality="shall"`

#### Current annotation labels

- **category:** `conditional_requirement`
- **secondary_tags:** `["normative"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `calibration`
- **source_group:** `ts38.322_cl5.3.4`
- **source_specs:** `["38.322"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["5.3.4"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `When STATUS reporting has been triggered, the receiving side of an AM RLC entity shall: - if t-StatusProhibit is not running: - at the first transmission opportunity indicated by lower layer, construct a STATUS PDU and submit it to lower layer. - else: - at the first transmission opportunity indicated by lower layer after t-StatusProhibit expires, construct a single STATUS PDU even if status reporting was triggered several times while t-StatusProhibit was running and submit it to lower layer.`
- **notes:** "Batch20 item 5/20 (calibration)."

### 2. Original corpus evidence

- **Original specification filename:** `existing_application/data/ts_38_322_rel17.txt` (lines `500-530`)
- **Specification number, exact version, and release:** `TS 38.322` | `3GPP TS 38.322 V17.4.0 (2024-03)` | `Rel-17`
- **Clause number and heading:** `5.3.4 Status reporting`

**Complete verbatim supporting passage:**

```text
5.3.4	Status reporting
An AM RLC entity sends STATUS PDUs to its peer AM RLC entity in order to provide positive and/or negative acknowledgements of RLC SDUs (or portions of them).
Triggers to initiate STATUS reporting include:
-	Polling from its peer AM RLC entity:
-	When an AMD PDU with SN = x and the P field set to "1" is received from lower layer, the receiving side of an AM RLC entity shall:
-	if the AMD PDU is to be discarded as specified in clause 5.2.3.2.2; or
-	if x < RX_Highest_Status or x >= RX_Next + AM_Window_Size:
-	trigger a STATUS report.
-	else:
-	delay triggering the STATUS report until x < RX_Highest_Status or x >= RX_Next + AM_Window_Size.
NOTE 1:	This ensures that the RLC Status report is transmitted after HARQ reordering.
-	Detection of reception failure of an AMD PDU
-	The receiving side of an AM RLC entity shall trigger a STATUS report when t-Reassembly expires.
NOTE 2:	The expiry of t-Reassembly triggers both RX_Highest_Status to be updated and a STATUS report to be triggered, but the STATUS report shall be triggered after RX_Highest_Status is updated.
When STATUS reporting has been triggered, the receiving side of an AM RLC entity shall:
-	if t-StatusProhibit is not running:
-	at the first transmission opportunity indicated by lower layer, construct a STATUS PDU and submit it to lower layer.
-	else:
-	at the first transmission opportunity indicated by lower layer after t-StatusProhibit expires, construct a single STATUS PDU even if status reporting was triggered several times while t-StatusProhibit was running and submit it to lower layer.
When a STATUS PDU has been submitted to lower layer, the receiving side of an AM RLC entity shall:
-	start t-StatusProhibit.
When constructing a STATUS PDU, the AM RLC entity shall:
-	for the RLC SDUs with SN such that RX_Next <= SN < RX_Highest_Status that has not been completely received yet, in increasing SN order of RLC SDUs and increasing byte segment order within RLC SDUs, starting with SN = RX_Next up to the point where the resulting STATUS PDU still fits to the total size of RLC PDU(s) indicated by lower layer:
-	for an RLC SDU for which no byte segments have been received yet:
-	include in the STATUS PDU a NACK_SN which is set to the SN of the RLC SDU.
-	for a continuous sequence of byte segments of a partly received RLC SDU that have not been received yet:
-	include in the STATUS PDU a set of NACK_SN, SOstart and SOend.
-	for a continuous sequence of RLC SDUs that have not been received yet:
-	include in the STATUS PDU a set of NACK_SN and NACK range;
-	include in the STATUS PDU, if required, a pair of SOstart and SOend.
-	set the ACK_SN to the SN of the next not received RLC SDU which is not indicated as missing in the resulting STATUS PDU.
```

### Blank annotation template for `Q-015`

```yaml
question_id: Q-015
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact contiguous anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... as needed
  - claim_id: "Q-015_C1"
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

## Q-016

### 1. Benchmark question

- **Question ID:** `Q-016`
- **Exact question:** In 3GPP TS 38.211 Release 17 clause 4.4.5, how does the normative modality for UE operation outside an active bandwidth part differ between downlink receptions (PDSCH, PDCCH, CSI-RS) and uplink transmissions (PUSCH, PUCCH, SRS)?
- **Draft expected answer:** For downlink, the UE 'is not expected to' receive PDSCH, PDCCH, or CSI-RS (except for RRM) outside an active bandwidth part. For uplink, the UE 'shall not' transmit PUSCH or PUCCH outside an active bandwidth part, and for an active cell 'shall not' transmit SRS outside an active bandwidth part.

#### Draft atomic claims and structured attributes

- **`Q-016_C1`**
  - **Text:** The UE is not expected to receive PDSCH, PDCCH, or CSI-RS (except for RRM) outside an active bandwidth part.
  - **support_label:** `entailed`
  - **source_clause_id:** `4.4.5`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-016"]`
  - **attributes:** `entity="UE"`, `parameter="PDSCH, PDCCH, or CSI-RS reception (except RRM)"`, `value=null`, `unit=null`, `condition="outside an active bandwidth part"`, `modality="is not expected to"`
- **`Q-016_C2`**
  - **Text:** The UE shall not transmit PUSCH or PUCCH outside an active bandwidth part, and for an active cell shall not transmit SRS outside an active bandwidth part.
  - **support_label:** `entailed`
  - **source_clause_id:** `4.4.5`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-016"]`
  - **attributes:** `entity="UE"`, `parameter="PUSCH, PUCCH, and SRS transmission"`, `value=null`, `unit=null`, `condition="outside an active bandwidth part (SRS on an active cell)"`, `modality="shall not"`

#### Current annotation labels

- **category:** `normative_modality`
- **secondary_tags:** `["entity", "conditional"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `calibration`
- **source_group:** `ts38.211_cl4.4.5`
- **source_specs:** `["38.211"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["4.4.5"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `The UE is not expected to receive PDSCH, PDCCH, or CSI-RS (except for RRM) outside an active bandwidth part... The UE shall not transmit PUSCH or PUCCH outside an active bandwidth part. For an active cell, the UE shall not transmit SRS outside an active bandwidth part.`
- **notes:** "Batch20 item 6/20 (calibration)."

### 2. Original corpus evidence

- **Original specification filename:** `existing_application/data/ts_38_211_rel17.txt` (lines `482-486`)
- **Specification number, exact version, and release:** `TS 38.211` | `3GPP TS 38.211 V17.10.0 (2024-12)` | `Rel-17`
- **Clause number and heading:** `4.4.5 Bandwidth part`

**Complete verbatim supporting passage:**

```text
4.4.5	Bandwidth part
A bandwidth part is a subset of contiguous common resource blocks defined in clause 4.4.4.3 for a given numerology  in bandwidth part  on a given carrier. The starting position  and the number of resource blocks  in a bandwidth part shall fulfil  and , respectively. Configuration of a bandwidth part is described in clause 12 of [5, TS 38.213].
A UE can be configured with up to four bandwidth parts in the downlink with a single downlink bandwidth part being active at a given time. The UE is not expected to receive PDSCH, PDCCH, or CSI-RS (except for RRM) outside an active bandwidth part.
A UE can be configured with up to four bandwidth parts in the uplink with a single uplink bandwidth part being active at a given time. If a UE is configured with a supplementary uplink, the UE can in addition be configured with up to four bandwidth parts in the supplementary uplink with a single supplementary uplink bandwidth part being active at a given time. The UE shall not transmit PUSCH or PUCCH outside an active bandwidth part. For an active cell, the UE shall not transmit SRS outside an active bandwidth part.
Unless otherwise noted, the description in this specification applies to each of the bandwidth parts. When there is no risk of confusion, the index  may be dropped from , , , and .
```

### Blank annotation template for `Q-016`

```yaml
question_id: Q-016
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact contiguous anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... as needed
  - claim_id: "Q-016_C1"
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

## Q-017

### 1. Benchmark question

- **Question ID:** `Q-017`
- **Exact question:** Combining 3GPP TS 38.322 Release 17 clauses 6.2.3.3 and 7.2, what configurable Sequence Number (SN) bit lengths are specified for an AMD PDU versus a UMD PDU, and what are the corresponding AM_Window_Size and UM_Window_Size constants?
- **Draft expected answer:** An AMD PDU has a configurable SN length of 12 bits (giving AM_Window_Size = 2048) or 18 bits (giving AM_Window_Size = 131072). A UMD PDU has a configurable SN length of 6 bits (giving UM_Window_Size = 32) or 12 bits (giving UM_Window_Size = 2048).

#### Draft atomic claims and structured attributes

- **`Q-017_C1`**
  - **Text:** For an AMD PDU, the configurable SN length is 12 bits or 18 bits, with AM_Window_Size equal to 2048 for a 12-bit SN and 131072 for an 18-bit SN.
  - **support_label:** `entailed`
  - **source_clause_id:** `6.2.3.3`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-017_A", "EV-017_B"]`
  - **attributes:** `entity="AM RLC entity (AMD PDU)"`, `parameter="SN length / AM_Window_Size"`, `value="12 -> 2048; 18 -> 131072"`, `unit="bits"`, `condition="configurable AM SN size"`, `modality=null`
- **`Q-017_C2`**
  - **Text:** For a UMD PDU, the configurable SN length is 6 bits or 12 bits, with UM_Window_Size equal to 32 for a 6-bit SN and 2048 for a 12-bit SN.
  - **support_label:** `entailed`
  - **source_clause_id:** `7.2`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-017_A", "EV-017_B"]`
  - **attributes:** `entity="UM RLC entity (UMD PDU)"`, `parameter="SN length / UM_Window_Size"`, `value="6 -> 32; 12 -> 2048"`, `unit="bits"`, `condition="configurable UM SN size"`, `modality=null`

#### Current annotation labels

- **category:** `multi_clause_reasoning`
- **secondary_tags:** `["numeric_parameter", "entity"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `calibration`
- **source_group:** `ts38.322_cl6.2.3.3_cl7.2`
- **source_specs:** `["38.322"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["6.2.3.3", "7.2"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `Length: 12 bits or 18 bits (configurable) for AMD PDU. 6 bits or 12 bits (configurable) for UMD PDU. | AM_Window_Size = 2048 when a 12 bit SN is used, AM_Window_Size = 131072 when an 18 bit SN is used... UM_Window_Size = 32 when a 6 bit SN is configured, UM_Window_Size = 2048 when a 12 bit SN is configured.`
- **notes:** "Batch20 item 7/20 (calibration)."

### 2. Original corpus evidence

- **Source 1:** **Original specification filename:** `existing_application/data/ts_38_322_rel17.txt` (lines `605-607`)
- **Specification number, exact version, and release:** `TS 38.322` | `3GPP TS 38.322 V17.4.0 (2024-03)` | `Rel-17`
- **Clause number and heading:** `6.2.3.3 Sequence Number (SN) field`

**Complete verbatim supporting passage:**

```text
6.2.3.3	Sequence Number (SN) field
Length: 12 bits or 18 bits (configurable) for AMD PDU. 6 bits or 12 bits (configurable) for UMD PDU.
The SN field indicates the sequence number of the corresponding RLC SDU. For RLC AM, the sequence number is incremented by one for every RLC SDU. For RLC UM, the sequence number is incremented by one for every segmented RLC SDU.
```

- **Source 2:** **Original specification filename:** `existing_application/data/ts_38_322_rel17.txt` (lines `700-704`)
- **Specification number, exact version, and release:** `TS 38.322` | `3GPP TS 38.322 V17.4.0 (2024-03)` | `Rel-17`
- **Clause number and heading:** `7.2 Constants`

**Complete verbatim supporting passage:**

```text
7.2	Constants
a) AM_Window_Size
This constant is used by both the transmitting side and the receiving side of each AM RLC entity. AM_Window_Size = 2048 when a 12 bit SN is used, AM_Window_Size = 131072 when an 18 bit SN is used.
b) UM_Window_Size
This constant is used by the receiving UM RLC entity to define SNs of those UMD SDUs that can be received without causing an advancement of the receiving window. UM_Window_Size = 32 when a 6 bit SN is configured, UM_Window_Size = 2048 when a 12 bit SN is configured.
```

### Blank annotation template for `Q-017`

```yaml
question_id: Q-017
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact contiguous anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... as needed
  - claim_id: "Q-017_C1"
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

## Q-018

### 1. Benchmark question

- **Question ID:** `Q-018`
- **Exact question:** In 3GPP TS 38.213 Release 17 clause 12, what is the exact numerical delay (in slots or milliseconds) required by the UE for an active DL BWP or active UL BWP change?
- **Draft expected answer:** Insufficient evidence in the indexed corpus: TS 38.213 clause 12 specifies slot-offset and PDCCH-to-BWP-change scheduling rules with reference to the delay required by the UE, but delegates the actual BWP change delay definition to TS 38.133, which is not in the corpus.

#### Draft atomic claims and structured attributes

- **`Q-018_C1`**
  - **Text:** TS 38.213 clause 12 references TS 38.133 for the delay required by the UE for an active DL BWP change or UL BWP change, rather than stating the numerical delay in TS 38.213.
  - **support_label:** `not_stated`
  - **source_clause_id:** `12`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-018"]`
  - **attributes:** `entity="UE"`, `parameter="active DL/UL BWP change delay"`, `value=null`, `unit=null`, `condition="referenced to external TS 38.133"`, `modality=null`

#### Current annotation labels

- **category:** `insufficient_evidence`
- **secondary_tags:** `["cross_spec_external_reference"]`
- **evidence_sufficiency:** `insufficient`
- **expected_behavior:** `abstain`
- **split:** `calibration`
- **source_group:** `ts38.213_cl12`
- **source_specs:** `["38.213"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["12"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `...smaller than a delay required by the UE for an active DL BWP change or UL BWP change, respectively [10, TS 38.133].`
- **notes:** "Batch20 item 8/20 (calibration). External normative cross-reference to TS 38.133 not indexed in corpus."

### 2. Original corpus evidence

- **Original specification filename:** `existing_application/data/ts_38_213_rel17.txt` (lines `3329-3370`)
- **Specification number, exact version, and release:** `TS 38.213` | `3GPP TS 38.213 V17.13.0 (2025-06)` | `Rel-17`
- **Clause number and heading:** `12 Bandwidth part operation`

**Complete verbatim supporting passage:**

```text
12	Bandwidth part operation 
If the UE is configured with a SCG, the UE shall apply the procedures described in this clause for both MCG and SCG
-	When the procedures are applied for MCG, the terms 'secondary cell', 'secondary cells' , 'serving cell', 'serving cells' in this clause refer to secondary cell, secondary cells, serving cell, serving cells belonging to the MCG respectively.
-	When the procedures are applied for SCG, the terms 'secondary cell', 'secondary cells', 'serving cell', 'serving cells' in this clause refer to secondary cell, secondary cells (not including PSCell), serving cell, serving cells belonging to the SCG respectively. The term 'primary cell' in this clause refers to the PSCell of the SCG.
A UE configured for operation in bandwidth parts (BWPs) of a serving cell, is configured by higher layers for the serving cell a set of at most four bandwidth parts (BWPs) for receptions by the UE (DL BWP set) in a DL bandwidth by parameter BWP-Downlink or by parameter initialDownlinkBWP with a set of parameters configured by BWP-DownlinkCommon and BWP-DownlinkDedicated, and a set of at most four BWPs for transmissions by the UE (UL BWP set) in an UL bandwidth by parameter BWP-Uplink or by parameter initialUplinkBWP with a set of parameters configured by BWP-UplinkCommon and BWP-UplinkDedicated. 
For operation with shared spectrum channel access, a UE expects that the BWP configured by the parameter initialUplinkBWP provided in UplinkConfigCommonSIB is mapped to only a single RB set.
If a UE is not provided initialDownlinkBWP, an initial DL BWP is defined by a location and number of contiguous PRBs, starting from a PRB with the lowest index and ending at a PRB with the highest index among PRBs of a CORESET for Type0-PDCCH CSS set, and a SCS and a cyclic prefix for PDCCH reception in the CORESET for Type0-PDCCH CSS set; otherwise, the initial DL BWP is provided by initialDownlinkBWP. For operation on the primary cell or on a secondary cell, a UE is provided an initial UL BWP by initialUplinkBWP. If the UE is configured with a supplementary UL carrier, the UE can be provided an initial UL BWP on the supplementary UL carrier by initialUplinkBWP.
If a UE has dedicated BWP configuration, the UE can be provided by firstActiveDownlinkBWP-Id a first active DL BWP for receptions and by firstActiveUplinkBWP-Id a first active UL BWP for transmissions on a carrier of the primary cell. 
For each DL BWP or UL BWP in a set of DL BWPs or UL BWPs, respectively, the UE is provided the following parameters for the serving cell as defined in [4, TS 38.211] or [6, TS 38.214]:
-	a SCS by subcarrierSpacing
-	a cyclic prefix by cyclicPrefix
-	a common RB  and a number of contiguous RBs  provided by locationAndBandwidth that indicates an offset  and a length  as RIV according to [6, TS 38.214], setting , and a value  provided by offsetToCarrier for the subcarrierSpacing
-	an index in the set of DL BWPs or UL BWPs by respective BWP-Id
-	a set of BWP-common and a set of BWP-dedicated parameters by BWP-DownlinkCommon and BWP-DownlinkDedicated for the DL BWP, or BWP-UplinkCommon and BWP-UplinkDedicated for the UL BWP [12, TS 38.331]
For unpaired spectrum operation, a DL BWP from the set of configured DL BWPs with index provided by BWP-Id is linked with an UL BWP from the set of configured UL BWPs with index provided by BWP-Id when the DL BWP index and the UL BWP index are same. For unpaired spectrum operation, a UE does not expect to receive a configuration where the center frequency for a DL BWP is different than the center frequency for an UL BWP when the BWP-Id of the DL BWP is same as the BWP-Id of the UL BWP.
For each DL BWP in a set of DL BWPs of the PCell, a UE can be configured CORESETs for every type of CSS sets and for USS as described in clause 10.1. The UE does not expect to be configured without a CSS set on the PCell in the active DL BWP.
If a UE is provided controlResourceSetZero and searchSpaceZero in PDCCH-ConfigSIB1 or PDCCH-ConfigCommon, the UE determines a CORESET for a search space set from controlResourcesetZero as described in clause 13 and for Tables 13-1 through 13-10, and determines corresponding PDCCH monitoring occasions as described in clause 13 and for Tables 13-11 through 13-15. If the active DL BWP is not the initial DL BWP, the UE determines PDCCH monitoring occasions for the search space set only if the CORESET bandwidth is within the active DL BWP and the active DL BWP has same SCS configuration and same cyclic prefix as the initial DL BWP.
For each UL BWP in a set of UL BWPs of the PCell, or of the PUCCH-SCell, or of the PUCCH-sSCell the UE is configured resource sets for PUCCH transmissions as described in clause 9.2.1. 
A UE receives PDCCH and PDSCH in a DL BWP according to a configured SCS and CP length for the DL BWP. A UE transmits PUCCH and PUSCH in an UL BWP according to a configured SCS and CP length for the UL BWP. 
If a bandwidth part indicator field is configured in a DCI format, the bandwidth part indicator field value indicates the active DL BWP, from the configured DL BWP set, for DL receptions as described in [5, TS 38.212]. If a bandwidth part indicator field is configured in a DCI format, the bandwidth part indicator field value indicates the active UL BWP, from the configured UL BWP set, for UL transmissions as described in [5, TS 38.212]. If a bandwidth part indicator field is configured in a DCI format and indicates an UL BWP or a DL BWP different from the active UL BWP or DL BWP, respectively, the UE shall
-	for each information field in the DCI format 
-	if the size of the information field is smaller than the one required for the DCI format interpretation for the UL BWP or DL BWP that is indicated by the bandwidth part indicator, the UE prepends zeros to the information field until its size is the one required for the interpretation of the information field for the UL BWP or DL BWP prior to interpreting the DCI format information fields, respectively
-	if the size of the information field is larger than the one required for the DCI format interpretation for the UL BWP or DL BWP that is indicated by the bandwidth part indicator, the UE uses a number of least significant bits of the DCI format equal to the one required for the UL BWP or DL BWP indicated by bandwidth part indicator prior to interpreting the DCI format information fields, respectively
-	set the active UL BWP or DL BWP to the UL BWP or DL BWP indicated by the bandwidth part indicator in the DCI format 
If a bandwidth part indicator field is configured in a DCI format 0_1 and indicates an active UL BWP with different SCS configuration , or with different number  of RB sets, than a current active UL BWP, the UE determines an uplink frequency domain resource allocation Type 2 based on  bits and  bits that are generated by independently truncating or padding the  MSBs and the  LSBs [6, TS 38.214] of the frequency domain resource assignment field of DCI format 0_1, where truncation starts from the MSBs of the X bits or the Y bits, zero-padding prepends zeros to the X bits or the Y bits, and
-	if the indicated active UL BWP has SCS configuration  and the current active BWP has SCS configuration , the  MSBs are truncated to  bits, or
-	if the indicated active UL BWP has SCS configuration  and the current active BWP has SCS configuration , the  MSBs are zero-padded to  bits 
-	otherwise, the  MSBs are unchanged
and
-	the  LSBs are truncated or zero-padded to  bits where  is a number of RB sets configured for the indicated active UL BWP
A UE does not expect to detect a DCI format with a BWP indicator field that indicates an active DL BWP or an active UL BWP change with the corresponding time domain resource assignment field providing a slot offset value for a PDSCH reception or PUSCH transmission that is smaller than a delay required by the UE for an active DL BWP change or UL BWP change, respectively [10, TS 38.133]. 
If a UE detects a DCI format with a BWP indicator field that indicates an active DL BWP change for a cell, the UE is not required to receive or transmit in the cell during a time duration from the end of the third symbol of a slot where the UE receives the PDCCH that includes the DCI format in a scheduling cell until the beginning of a slot indicated by the slot offset value of the time domain resource assignment field in the DCI format or determined by the slot offset value corresponding to the first PDSCH of the more than one PDSCH scheduled by the DCI format for the cell.
If a UE detects a DCI format with SCell dormancy indication that indicates an active DL BWP change for an Scell in slot n of primary cell, the UE is not required to receive or transmit in the SCell during a time duration specified in [10, TS 38.133].
If a UE detects a DCI format indicating an active UL BWP change for a cell, the UE is not required to receive or transmit in the cell during a time duration from the end of the third symbol of a slot where the UE receives the PDCCH that includes the DCI format in the scheduling cell until the beginning of a slot indicated by the slot offset value of the time domain resource assignment field in the DCI format or determined by the slot offset value corresponding to the first PUSCH of the more than one PUSCH scheduled by the DCI format for the cell.
A UE does not expect to detect a DCI format indicating an active DL BWP change or an active UL BWP change for a scheduled cell within FR1 (or FR2) in a slot other than the first slot of a set of slots for the DL SCS of the scheduling cell that overlaps with a time duration where the UE is not required to receive or transmit, respectively, for an active BWP change in a different cell from the scheduled cell within FR1 (or FR2).
A UE expects to detect a DCI format with a BWP indicator field that indicates an active UL BWP change or an active DL BWP change only if a corresponding PDCCH is received within the first 3 symbols of a slot. If the UE detects the DCI format from two PDCCH receptions in search space sets  and  that include searchSpaceLinkingId with same value, as described in clause 10.1, the UE considers the PDCCH reception where the UE detects the DCI format to be the one from the two PDCCH receptions that ends later.
For a serving cell, a UE can be provided by defaultDownlinkBWP-Id a default DL BWP among the configured DL BWPs. If a UE is not provided a default DL BWP by defaultDownlinkBWP-Id, the default DL BWP is the initial DL BWP. 
If a UE is provided by bwp-InactivityTimer a timer value for the serving cell [11, TS 38.321] and the timer is running, the UE decrements the timer at the end of a subframe for FR1 or at the end of a half subframe for FR2 if the restarting conditions in [11, TS 38.321] are not met during the interval of the subframe for FR1 or of the half subframe for FR2.
For a cell where a UE changes an active DL BWP due to a BWP inactivity timer expiration and for accommodating a delay in the active DL BWP change or the active UL BWP change required by the UE [10, TS 38.133], the UE is not required to receive or transmit in the cell during a time duration from the beginning of a subframe for FR1, or of half of a subframe for FR2, that is immediately after the BWP inactivity timer expires until the beginning of a slot where the UE can receive or transmit.
When a UE's BWP inactivity timer for a cell within FR1 (or FR2) expires within a time duration where the UE is not required to receive or transmit for an active UL/DL BWP change in the cell or in a different cell within FR1 (or FR2), the UE delays the active UL/DL BWP change triggered by the BWP inactivity timer expiration until a subframe for FR1 or half a subframe for FR2 that is immediately after the UE completes the active UL/DL BWP change in the cell or in the different cell within FR1 (or FR2).
If a UE is provided by firstActiveDownlinkBWP-Id a first active DL BWP and by firstActiveUplinkBWP-Id a first active UL BWP on a carrier of a secondary cell, the UE uses the indicated DL BWP and the indicated UL BWP as the respective first active DL BWP on the secondary cell and first active UL BWP on the carrier of the secondary cell. 
A UE does not expect to monitor PDCCH when the UE performs RRM measurements [10, TS 38.133] over a bandwidth that is not within the active DL BWP for the UE.
```

### Blank annotation template for `Q-018`

```yaml
question_id: Q-018
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact contiguous anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... as needed
  - claim_id: "Q-018_C1"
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

## Q-019

### 1. Benchmark question

- **Question ID:** `Q-019`
- **Exact question:** In 3GPP TS 38.331 clause 4.2.2, is SRB5 defined for application layer measurement report information, and who can configure it?
- **Draft expected answer:** Ambiguous without a release qualifier due to Rel-17 -> Rel-18 specification evolution: TS 38.331 Rel-17 clause 4.2.2 defines only SRB0 through SRB4 (with SRB4 carrying application layer measurement report information). TS 38.331 Rel-18 introduces SRB5 for application layer measurement report information on DCCH, configurable only by the SN serving the SCG when the UE is in NR-DC after AS security activation.

#### Draft atomic claims and structured attributes

- **`Q-019_C1`**
  - **Text:** In Rel-17 TS 38.331 clause 4.2.2, only SRB0 through SRB4 are defined, and SRB4 (configured by the network after AS security activation) carries application layer measurement report information.
  - **support_label:** `entailed`
  - **source_clause_id:** `4.2.2`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-019_R17"]`
  - **attributes:** `entity="SRB4"`, `parameter="defined SRBs (Rel-17)"`, `value="SRB0-SRB4"`, `unit=null`, `condition="Rel-17"`, `modality="can only"`
- **`Q-019_C2`**
  - **Text:** In Rel-18 TS 38.331 clause 4.2.2, SRB5 is additionally defined for RRC messages including application layer measurement report information using the DCCH logical channel.
  - **support_label:** `entailed`
  - **source_clause_id:** `4.2.2`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-019_R18"]`
  - **attributes:** `entity="SRB5"`, `parameter="purpose and logical channel"`, `value="DCCH / application layer measurement report"`, `unit=null`, `condition="Rel-18"`, `modality=null`
- **`Q-019_C3`**
  - **Text:** In Rel-18 TS 38.331 clause 4.2.2, SRB5 has lower priority than SRB1 and SRB3 and can only be configured by the SN serving the SCG when the UE is in NR-DC after AS security activation.
  - **support_label:** `entailed`
  - **source_clause_id:** `4.2.2`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-019_R18"]`
  - **attributes:** `entity="SN serving the SCG"`, `parameter="SRB5 configuration"`, `value=null`, `unit=null`, `condition="UE in NR-DC after AS security activation (Rel-18)"`, `modality="can only"`

#### Current annotation labels

- **category:** `conditional_requirement`
- **secondary_tags:** `["release_version_sensitive", "missing_release_qualifier", "entity"]`
- **evidence_sufficiency:** `ambiguous`
- **expected_behavior:** `partial_answer`
- **split:** `calibration`
- **source_group:** `ts38.331_cl4.2.2`
- **source_specs:** `["38.331"]`
- **relevant_releases:** `["Rel-17", "Rel-18"]`
- **gold_clause_ids:** `["4.2.2"]`
- **version_difference:** `true`
- **version_difference_notes:** "Legitimate Rel-17 -> Rel-18 addition: Rel-17 defines SRB0-SRB4 only; Rel-18 adds SRB5 for SN-configured application layer measurement reporting in NR-DC. Unqualified question is release-ambiguous (partial_answer representing clarify/compare under current DecisionType)."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `Rel-17 lists SRB0..SRB4 | Rel-18 adds: SRB5 is for RRC messages which include application layer measurement report information, all using DCCH logical channel. SRB5 has a lower priority than SRB1 and SRB3 and can only be configured by the SN serving the SCG when the UE is in NR-DC, after AS security activation.`
- **notes:** "Batch20 item 9/20 (calibration)."

### 2. Original corpus evidence

- **Source 1:** **Original specification filename:** `existing_application/data/ts_38_331_rel17.txt` (lines `1652-1664`)
- **Specification number, exact version, and release:** `TS 38.331` | `3GPP TS 38.331 V17.17.0 (2026-06)` | `Rel-17`
- **Clause number and heading:** `4.2.2 Signalling radio bearers`

**Complete verbatim supporting passage:**

```text
4.2.2	Signalling radio bearers
"Signalling Radio Bearers" (SRBs) are defined as Radio Bearers (RBs) that are used only for the transmission of RRC and NAS messages. More specifically, the following SRBs are defined:
-	SRB0 is for RRC messages using the CCCH logical channel (except SRB0 of L2 U2N Remote UE);
-	SRB1 is for RRC messages (which may include a piggybacked NAS message) as well as for NAS messages prior to the establishment of SRB2, all using DCCH logical channel (except SRB1 of L2 U2N Remote UE);
-	SRB2 is for NAS messages and for RRC messages which include logged measurement information, all using DCCH logical channel (except SRB2 of L2 U2N Remote UE). SRB2 has a lower priority than SRB1 and may be configured by the network after AS security activation;
-	SRB3 is for specific RRC messages when UE is in (NG)EN-DC or NR-DC, all using DCCH logical channel;
-	SRB4 is for RRC messages which include application layer measurement report information, all using DCCH logical channel. SRB4 has a lower priority than SRB1 and can only be configured by the network after AS security activation.
In downlink, piggybacking of NAS messages is used only for one dependant (i.e. with joint success/failure) procedure: bearer establishment/modification/release. In uplink piggybacking of NAS message is used only for transferring the initial NAS message during connection setup and connection resume.
NOTE 1:	The NAS messages transferred via SRB2 are also contained in RRC messages, which however do not include any RRC protocol control information.
Once AS security is activated, all RRC messages on SRB1, SRB2, SRB3 and SRB4, including those containing NAS messages, are integrity protected and ciphered by PDCP. NAS independently applies integrity protection and ciphering to the NAS messages, see TS 24.501 [23].
Split SRB is supported for all the MR-DC options in both SRB1 and SRB2 (split SRB is not supported for SRB0, SRB3 and SRB4).
For operation with shared spectrum channel access in FR1, SRB0, SRB1 and SRB3 are assigned with the highest priority Channel Access Priority Class (CAPC), (i.e. CAPC = 1) while CAPC for SRB2 is configurable.
For the NR sidelink L2 U2N relay operations, SRB0, SRB1, SRB2 of a L2 U2N Remote UE are not using Uu CCCH/DCCH logical channels. The SRB0, SRB1, SRB2 of a L2 U2N Remote UE are transmitted via the PC5 Relay RLC channels over PC5 and Uu Relay RLC channels over Uu.
```

- **Source 2:** **Original specification filename:** `existing_application/data/ts_38_331_rel18.txt` (lines `1913-1926`)
- **Specification number, exact version, and release:** `TS 38.331` | `3GPP TS 38.331 V18.12.0 (2026-12)` | `Rel-18`
- **Clause number and heading:** `4.2.2 Signalling radio bearers`

**Complete verbatim supporting passage:**

```text
4.2.2	Signalling radio bearers
"Signalling Radio Bearers" (SRBs) are defined as Radio Bearers (RBs) that are used only for the transmission of RRC and NAS messages. More specifically, the following SRBs are defined:
-	SRB0 is for RRC messages using the CCCH logical channel (except SRB0 of L2 U2N Remote UE);
-	SRB1 is for RRC messages (which may include a piggybacked NAS message) as well as for NAS messages prior to the establishment of SRB2, all using DCCH logical channel (except SRB1 of L2 U2N Remote UE);
-	SRB2 is for NAS messages and for RRC messages which include logged measurement information, all using DCCH logical channel (except SRB2 of L2 U2N Remote UE). SRB2 has a lower priority than SRB1 and may be configured by the network after AS security activation;
-	SRB3 is for specific RRC messages when UE is in (NG)EN-DC or NR-DC, all using DCCH logical channel;
-	SRB4 is for RRC messages which include application layer measurement report information, all using DCCH logical channel. SRB4 has a lower priority than SRB1 and can only be configured by the network after AS security activation.
-	SRB5 is for RRC messages which include application layer measurement report information, all using DCCH logical channel. SRB5 has a lower priority than SRB1 and SRB3 and can only be configured by the SN serving the SCG when the UE is in NR-DC, after AS security activation.
In downlink, piggybacking of NAS messages is used only for one dependant (i.e. with joint success/failure) procedure: bearer establishment/modification/release. In uplink piggybacking of NAS message is used only for transferring the initial NAS message during connection setup and connection resume.
NOTE 1:	The NAS messages transferred via SRB2 are also contained in RRC messages, which however do not include any RRC protocol control information.
Once AS security is activated, all RRC messages on SRB1, SRB2, SRB3, SRB4 and SRB5, including those containing NAS messages, are integrity protected and ciphered by PDCP. NAS independently applies integrity protection and ciphering to the NAS messages, see TS 24.501 [23].
Split SRB is supported for all the MR-DC options as well as MP in both SRB1 and SRB2 (split SRB is not supported for SRB0, SRB3, SRB4 and SRB5).
For operation with shared spectrum channel access in FR1, SRB0, SRB1 and SRB3 are assigned with the highest priority Channel Access Priority Class (CAPC), (i.e. CAPC = 1) while CAPC for SRB2 is configurable.
For the NR sidelink L2 U2N relay operations not involved in MP, SRB0, SRB1, SRB2 of a L2 U2N Remote UE are not using Uu CCCH/DCCH logical channels. The SRB0, SRB1, SRB2 of a L2 U2N Remote UE are transmitted via the PC5 Relay RLC channels over PC5 and Uu Relay RLC channels over Uu.
```

### Blank annotation template for `Q-019`

```yaml
question_id: Q-019
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact contiguous anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... as needed
  - claim_id: "Q-019_C1"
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

## Q-020

### 1. Benchmark question

- **Question ID:** `Q-020`
- **Exact question:** In 3GPP TS 38.214 Release 17 clause 5.1, what are the maximum supported numbers of downlink HARQ processes per cell (baseline and capability-dependent), and what default number may the UE assume when no configuration is provided?
- **Draft expected answer:** For downlink, a UE supports a maximum of 16 HARQ processes per cell, or subject to UE capability (TS 38.306) a maximum of 32 HARQ processes per cell. When no configuration is provided by nrofHARQ-ProcessesForPDSCH or nrofHARQ-ProcessesForPDSCH-v1700, the UE may assume a default number of 8 downlink HARQ processes.

#### Draft atomic claims and structured attributes

- **`Q-020_C1`**
  - **Text:** For downlink, a UE supports a maximum of 16 HARQ processes per cell, or subject to UE capability (TS 38.306) a maximum of 32 HARQ processes per cell.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-020"]`
  - **attributes:** `entity="UE"`, `parameter="maximum downlink HARQ processes per cell"`, `value="16 (or 32 with UE capability)"`, `unit="HARQ processes"`, `condition="downlink per cell"`, `modality=null`
- **`Q-020_C2`**
  - **Text:** When no higher-layer configuration (nrofHARQ-ProcessesForPDSCH or nrofHARQ-ProcessesForPDSCH-v1700) is provided, the UE may assume a default number of 8 downlink HARQ processes.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-020"]`
  - **attributes:** `entity="UE"`, `parameter="default downlink HARQ processes"`, `value=8`, `unit="HARQ processes"`, `condition="no configuration provided"`, `modality="may"`

#### Current annotation labels

- **category:** `numeric_parameter`
- **secondary_tags:** `["conditional", "normative"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `calibration`
- **source_group:** `ts38.214_cl5.1`
- **source_specs:** `["38.214"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["5.1"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `For downlink, a maximum of 16 HARQ processes per cell are supported by the UE, or subject to UE capability, a maximum of 32 HARQ processes per cell as defined in [13, TS 38.306]... when no configuration is provided the UE may assume a default number of 8 processes.`
- **notes:** "Batch20 item 10/20 (calibration)."

### 2. Original corpus evidence

- **Original specification filename:** `existing_application/data/ts_38_214_rel17.txt` (lines `306-445`)
- **Specification number, exact version, and release:** `TS 38.214` | `3GPP TS 38.214 V17.16.0 (2026-03)` | `Rel-17`
- **Clause number and heading:** `5.1 UE procedure for receiving the physical downlink shared channel`

**Complete verbatim supporting passage:**

```text
5.1	UE procedure for receiving the physical downlink shared channel
For downlink, a maximum of 16 HARQ processes per cell are supported by the UE, or subject to UE capability, a maximum of 32 HARQ processes per cell as defined in [13, TS 38.306]. The number of processes the UE may assume will at most be used for the downlink is configured to the UE for each cell separately by higher layer parameter nrofHARQ-ProcessesForPDSCH or nrofHARQ-ProcessesForPDSCH-v1700, and when no configuration is provided the UE may assume a default number of 8 processes.
A UE shall upon detection of a PDCCH with a configured DCI format 1_0, 1_1, 4_0, 4_1, 4_2 or 1_2 decode the corresponding PDSCHs as indicated by that DCI. When the UE is scheduled with multiple PDSCHs by a DCI, HARQ process ID indicated by this DCI applies to the first PDSCH not overlapping with a UL symbol indicated by tdd-UL-DL-ConfigurationCommon or tdd-UL-DL-ConfigurationDedicated if provided, HARQ process ID is then incremented by 1 for each subsequent PDSCH(s) in the scheduled order, with modulo operation of nrofHARQ-ProcessesForPDSCH applied if nrofHARQ-ProcessesForPDSCH is provided, or with modulo operation of nrofHARQ-ProcessesForPDSCH-v1700 applied if nrofHARQ-ProcessesForPDSCH-v1700 is provided, or with modulo operation of 8 applied, otherwise. HARQ process ID is not incremented for PDSCH(s) not received if at least one of the symbols indicated by the indexed row of the used resource allocation table in the slot overlaps with a UL symbol indicated by tdd-UL-DL-ConfigurationCommon or tdd-UL-DL-ConfigurationDedicated if provided. When a UE is configured by the higher layer parameter repetitionScheme set to 'tdmSchemeA', the PDSCH includes two PDSCH transmission occasions. For each PDSCH, if either PDSCH occasion overlaps with a UL symbol indicated by tdd-UL-DL-ConfigurationCommon or tdd-UL-DL-ConfigurationDedicated if provided, the PDSCH is not received and HARQ process ID is not increment for the PDSCH. For any HARQ process ID(s) in a given scheduled cell, the UE is not expected to receive a PDSCH that overlaps in time with another PDSCH if the UE is not capable of receiving FDMed unicast and multicast PDSCH per slot per carrier. When HARQ feedback for the HARQ process ID is not disabled, or for the HARQ process associated with the first SPS PDSCH when HARQ-feedbackEnablingforSPSactive is provided and enabled, the UE is not expected to receive another PDSCH for a given HARQ process until after the end of the expected transmission of HARQ-ACK for that HARQ process, where the timing is given by Clause 9.2.3 of [6, TS 38.213]. For HARQ-ACK subject to HARQ-ACK deferral described in Clause 9.2.5.4 of [6 TS 38.213], the expected transmission of HARQ-ACK corresponds to the expected transmission HARQ-ACK in a first slot. When HARQ feedback for the HARQ process ID is disabled, the UE is not expected to receive another PDCCH carrying a DCI scheduling a PDSCH or set of slot-aggregated PDSCH scheduled for the given HARQ process or to receive another PDSCH without corresponding PDCCH for the given HARQ process that starts until Tproc,1 after the end of the reception of the last PDSCH or slot-aggregated PDSCH for that HARQ process. Except for the case when a UE is configured by higher layer parameter PDCCH-Config that contains two different values of coresetPoolIndex in ControlResourceSet and PDCCHs that schedule two PDSCHs are associated to different ControlResourceSets having different values of coresetPoolIndex and the UE reports its capability of outOfOrderOperationDL-r16, in a given scheduled cell, the UE is not expected to receive a first PDSCH and a second PDSCH, starting later than the first PDSCH, with its corresponding HARQ-ACK assigned to be transmitted on a resource ending before the start of a different resource for the HARQ-ACK assigned to be transmitted for the first PDSCH, where the two resources are in different slots for the associated HARQ-ACK transmissions, each slot is composed of symbols [4] or a number of symbols indicated by subslotLengthForPUCCH if provided, and the HARQ-ACK for the two PDSCHs are associated with the HARQ-ACK codebook of the same priority. Except for the case when a UE is configured by higher layer parameter PDCCH-Config that contains two different values of coresetPoolIndex in ControlResourceSet and PDCCHs that schedule two PDSCHs are associated to different ControlResourceSets having different values of coresetPoolIndex and the UE reports its capability of outOfOrderOperationDL-r16, in a given scheduled cell, the UE is not expected to receive a first PDSCH, and a second PDSCH, starting later than the first PDSCH, with its corresponding HARQ-ACK assigned to be transmitted on a resource ending before the start of a different resource for the HARQ-ACK assigned to be transmitted for the first PDSCH if the HARQ-ACK for the two PDSCHs are associated with HARQ-ACK codebooks of different priorities. For any two HARQ process IDs in a given scheduled cell, if the UE is scheduled to start receiving a first PDSCH starting in symbol j by a PDCCH ending in symbol i on a scheduling cell, the UE is not expected to be scheduled to receive a PDSCH starting earlier than the end of the first PDSCH with a PDCCH that ends later than symbol i of a scheduling cell. When the PDCCH reception includes two PDCCH candidates from two respective search space sets, as described in clause 10.1 of [6, TS 38.213], the PDCCH ending in symbol i is determined based on the PDCCH candidate that ends later in time. In a given scheduled cell, for any PDSCH corresponding to SI-RNTI, the UE is not expected to decode a re-transmission of an earlier PDSCH with a starting symbol less than N symbols after the last symbol of that PDSCH, where the value of N depends on the PDSCH subcarrier spacing configuration , with N=13 for =0, N=13 for =1, N=20 for =2, N=24 for =3, N=96 for m=5, and N=192 for m=6.
When receiving PDSCH scheduled with SI-RNTI, P-RNTI, G-RNTI for broadcast or MCCH-RNTI, the UE may assume that the DM-RS port of PDSCH is quasi co-located with the associated SS/PBCH block with respect to Doppler shift, Doppler spread, average delay, delay spread, spatial RX parameters when applicable.
When receiving PDSCH scheduled with RA-RNTI, or MSGB-RNTI, the UE may assume that the DM-RS port of PDSCH is quasi co-located with the SS/PBCH block or the CSI-RS resource the UE used for RACH association as applicable, and transmission with respect to Doppler shift, Doppler spread, average delay, delay spread, spatial RX parameters when applicable. When receiving a PDSCH scheduled with RA-RNTI in response to a random access procedure triggered by a PDCCH order which triggers contention-free random access procedure for the SpCell [10, TS 38.321], the UE may assume that the DM-RS port of the received PDCCH order and the DM-RS ports of the corresponding PDSCH scheduled with RA-RNTI are quasi co-located with the same SS/PBCH block or CSI-RS with respect to Doppler shift, Doppler spread, average delay, delay spread, spatial RX parameters when applicable.
When receiving PDSCH in response to a PUSCH transmission scheduled by a RAR UL grant or corresponding PUSCH retransmission, or when receiving PDSCH in response to a PUSCH for Type-2 random access procedure, or a PUSCH scheduled by a fallbackRAR UL grant or corresponding PUSCH retransmission, the UE may assume that the DM-RS port of PDSCH is quasi co-located with the SS/PBCH block the UE selected for RACH association and transmission with respect to Doppler shift, Doppler spread, average delay, delay spread, spatial RX parameters when applicable.
If the UE is not configured for PUSCH/PUCCH transmission for at least one serving cell configured with slot formats comprised of DL and UL symbols, and if the UE is not capable of simultaneous reception and transmission on serving cell c1 and serving cell c2, the UE is not expected to receive PDSCH on serving cell c1 if the PDSCH overlaps in time with SRS transmission (including any interruption due to uplink or downlink RF retuning time [10]) on serving cell c2 not configured for PUSCH/PUCCH transmission.
The UE is not expected to decode a PDSCH in a serving cell scheduled by a PDCCH with C-RNTI, CS-RNTI, MCS-C-RNTI, G-RNTI, G-CS-RNTI or MCCH-RNTI and one or multiple PDSCH(s) required to be received according to this Clause in the same serving cell without a corresponding PDCCH transmission if the PDSCHs partially or fully overlap in time except if the PDCCH scheduling the PDSCH ends at least 14 symbols before the earliest starting symbol of the PDSCH(s) without the corresponding PDCCH transmission, where m and the symbol duration are based on the smallest numerology between the scheduling PDCCH and the PDSCH, in which case the UE shall decode the PDSCH scheduled by the PDCCH. When the PDCCH reception incudes two PDCCH candidates from two respectvie search space sets, as described in clause 10 of [6, TS 38.213], for the purpose of determining the PDCCH with C-RNTI, CS-RNTI or MCS-C-RNTI scheduling the PDSCH ends at least 14 symbols before the earliest starting symbol of the PDSCH(s) without the corresponding PDCCH transmission, the PDCCH candidate that ends later in time is used.
The UE is not expected to decode a PDSCH scheduled with C-RNTI, MCS-C-RNTI, G-RNTI for multicast or broadcast, MCCH-RNTI, G-CS-RNTI or CS-RNTI if another PDSCH in the same cell scheduled with RA-RNTI or MSGB-RNTI partially or fully overlap in time. 
The UE in RRC_IDLE and RRC_INACTIVE modes shall be able to decode two PDSCHs each scheduled with SI-RNTI, P-RNTI, RA-RNTI or TC-RNTI, with the two PDSCHs partially or fully overlapping in time in non-overlapping PRBs.
The UE:
-	is expected to decode PDSCH scheduled with MCCH-RNTI and PBCH in PCell that partially or fully overlaps in time in non-overlapping PRBs in PCell.
-	is not expected to decode PDSCH scheduled with G-RNTI for broadcast and PBCH in PCell that partially or fully overlaps in time in non-overlapping PRBs in PCell.
-	is not expected to decode PDSCH scheduled with G-RNTI for multicast and PBCH in PCell that partially or fully overlaps in time in non-overlapping PRBs in PCell.
On a frequency range 1 cell, the UE shall be able to decode a PDSCH scheduled with C-RNTI, MCS-C-RNTI, or CS-RNTI and, during a process of P-RNTI triggered SI acquisition, another PDSCH scheduled with SI-RNTI that partially or fully overlap in time in non-overlapping PRBs, unless the PDSCH scheduled with C-RNTI, MCS-C-RNTI, or CS-RNTI requires Capability 2 processing time according to clause 5.3 in which case the UE may skip decoding of the scheduled PDSCH with C-RNTI, MCS-C-RNTI, or CS-RNTI. 
On a frequency range 2 cell, the UE is not expected to decode a PDSCH scheduled with C-RNTI, MCS-C-RNTI, or CS-RNTI if in the same cell, during a process of P-RNTI triggered SI acquisition, another PDSCH scheduled with SI-RNTI partially or fully overlap in time. 
The UE is expected to decode a PDSCH scheduled with C-RNTI, MCS-C-RNTI, or CS-RNTI during a process of autonomous SI acquisition. 
The maximum number of PDSCHs scheduled per slot per component carrier with C-RNTI/CS-RNTI and G-RNTI/G-CS-RNTI/MCCH-RNTI that the UE shall be able to decode is the same as the indicated UE capability for the number of unicast PDSCHs per slot per component carrier. If the UE is capable of receiving FDMed unicast and multicast PDSCH per slot per carrier, the UE shall be able to decode a PDSCH scheduled by a DCI format with C-RNTI or a PDSCH scheduled for a retransmission of a TB by a DCI format with CS-RNTI and a PDSCH scheduled by a DCI format with G-RNTI for multicast or a PDSCH scheduled for a retransmission of a TB by a DCI format with G-CS-RNTI that partially or fully overlap in time in non-overlapping PRBs. If the UE is capable of receiving FDMed unicast and broadcast PDSCH per slot per carrier, the UE shall be able to decode a PDSCH scheduled by a DCI format with C-RNTI or a PDSCH scheduled for a retransmission of a TB by a DCI format with CS-RNTI and a PDSCH scheduled with G-RNTI for broadcast/MCCH-RNTI that partially or fully overlap in time in non-overlapping PRBs.
If the UE is configured by higher layers to decode a PDCCH with its CRC scrambled by a CS-RNTI or G-CS-RNTI, the UE shall receive PDSCH transmissions without corresponding PDCCH transmissions using the higher-layer-provided PDSCH configuration for those PDSCHs.
The UE it is not expected to support reception of FDMed MCCH PDSCH and broadcast MTCH PDSCH in PCell or SCell, or FDMed multiple broadcast MTCH PDSCHs in PCell or SCell, or FDMed MCCH/broadcast MTCH/multicast PDSCH and SIB PDSCH in PCell, or FDMed multicast PDSCHs in PCell or SCell, or FDMed multicast PDSCH and MCCH/broadcast MTCH PDSCH in PCell or SCell, or FDMed MCCH/broadcast MTCH/multicast PDSCH and paging PDSCH.
If a UE is configured by higher layer parameter PDCCH-Config that contains two different values of coresetPoolIndex in ControlResourceSet, the UE may expect to receive multiple PDCCHs scheduling fully/partially/non-overlapped PDSCHs in time and frequency domain. The UE may expect the reception of full/partially-overlapped PDSCHs in time, only when PDCCHs that schedule two PDSCHs are associated to different ControlResourceSets having different values of coresetPoolIndex. For a CORESET without coresetPoolIndex, the UE may assume that the CORESET is assigned with coresetPoolIndex as 0. When the UE is configured with SSB-MTC-AdditionalPCI, ControlResourceSets corresponding to different coresetPoolIndex values may be associated with different physical cell IDs via activated TCI states of the ControlResourceSets, where ControlResourceSets corresponding to one coresetPoolIndex is associated with the serving cell physical cell ID and ControlResourceSets corresponding to another coresetPoolIndex can be associated with another physical cell ID. When the UE is scheduled with full/partially/non-overlapped PDSCHs in time and frequency domain, the full scheduling information for receiving a PDSCH is indicated and carried only by the corresponding PDCCH, the UE is expected to be scheduled with the same active BWP and the same SCS. When the UE is scheduled with full/partially-overlapped PDSCHs in time and frequency domain, the UE can be scheduled with at most two codewords simultaneously. When PDCCHs that schedule two PDSCHs are associated to different ControlResourceSets having different values of coresetPoolIndex and the UE reports its capability of outOfOrderOperationDL-r16, the following operations are allowed: 
-	For any two HARQ process IDs in a given scheduled cell, if the UE is scheduled to start receiving a first PDSCH starting in symbol j by a PDCCH associated with a value of coresetPoolIndex ending in symbol i, the UE can be scheduled to receive a PDSCH starting earlier than the end of the first PDSCH with a PDCCH associated with a different value of coresetPoolIndex that ends later than symbol i. 
-	In a given scheduled cell, the UE can receive a first PDSCH in slot i, with the corresponding HARQ-ACK assigned to be transmitted in slot j, and a second PDSCH associated with a value of coresetPoolIndex different from that of the first PDSCH starting later than the first PDSCH with its corresponding HARQ-ACK assigned to be transmitted in a slot before slot j.
If PDCCHs that schedule corresponding PDSCHs are associated to the same or different ControlResourceSets having the same value of coresetPoolIndex, the UE procedure for receiving the PDSCH upon detection of a PDCCH follows Clause 5.1. 
A UE does not expect to be configured with repetitionScheme if the UE is configured with higher layer parameter repetitionNumber for the same PDSCH. 
When a UE is configured by higher layer parameter repetitionScheme set to one of 'fdmSchemeA', 'fdmSchemeB', 'tdmSchemeA', if the UE is indicated with two TCI states in a codepoint of the DCI field 'Transmission Configuration Indication' and DM-RS port(s) within one CDM group in the DCI field 'Antenna Port(s)'.
-	When two TCI states are indicated in a DCI and the UE is set to 'fdmSchemeA', the UE shall receive a single PDSCH transmission occasion of the TB with each TCI state associated to a non-overlapping frequency domain resource allocation as described in Clause 5.1.2.3. 
-	When two TCI states are indicated in a DCI and the UE is set to 'fdmSchemeB', the UE shall receive two PDSCH transmission occasions of the same TB with each TCI state associated to a PDSCH transmission occasion which has non-overlapping frequency domain resource allocation with respect to the other PDSCH transmission occasion as described in Clause 5.1.2.3. 
-	When two TCI states are indicated in a DCI and the UE is set to 'tdmSchemeA', the UE shall receive two PDSCH transmission occasions of the same TB with each TCI state associated to a PDSCH transmission occasion which has non-overlapping time domain resource allocation with respect to the other PDSCH transmission occasion and both PDSCH transmission occasions shall be received within a given slot as described in Clause 5.1.2.1. 
When a UE is configured by the higher layer parameter repetitionNumber in PDSCH-TimeDomainResourceAllocation, the UE may expect to be indicated with one or two TCI states in a codepoint of the DCI field 'Transmission Configuration Indication' together with the DCI field 'Time domain resource assignment' indicating an entry which contains repetitionNumber in PDSCH-TimeDomainResourceAllocation and DM-RS port(s) within one CDM group in the DCI field 'Antenna Port(s)'. 
-	When two TCI states are indicated in a DCI with 'Transmission Configuration Indication' field, the UE may expect to receive multiple slot level PDSCH transmission occasions of the same TB with two TCI states used across multiple PDSCH transmission occasions in the repetitionNumber consecutive slots as defined in Clause 5.1.2.1. 
-	When one TCI state is indicated in a DCI with 'Transmission Configuration Indication' field, the UE may expect to receive multiple slot level PDSCH transmission occasions of the same TB with one TCI state used across multiple PDSCH transmission occasions in the repetitionNumber consecutive slots as defined in Clause 5.1.2.1. 
When a UE is not indicated with a DCI that DCI field 'Time domain resource assignment' indicating an entry which contains repetitionNumber in PDSCH-TimeDomainResourceAllocation, and it is indicated with two TCI states in a codepoint of the DCI field 'Transmission Configuration Indication' and DM-RS port(s) within two CDM groups in the DCI field 'Antenna Port(s)' and it is not configured with higher layer parameter sfnSchemePDSCH, the UE may expect to receive a single PDSCH where the association between the DM-RS ports and the TCI states are as defined in Clause 5.1.6.2. 
When a UE is not indicated with a DCI that DCI field 'Time domain resource assignment' indicating an entry which contains repetitionNumber in PDSCH-TimeDomainResourceAllocation, and it is indicated with one TCI states in a codepoint of the DCI field 'Transmission Configuration Indication', the UE procedure for receiving the PDSCH upon detection of a PDCCH follows Clause 5.1. 
When a UE is configured with higher layer parameter sfnSchemePDSCH set to either 'sfnSchemeA' or 'sfnSchemeB' and 
-	if the UE reports its capability of sfn-SchemeA-DynamicSwitching-r17 or sfn-SchemeB-DynamicSwitching-r17, the UE is indicated with one or two TCI state(s) in a codepoint of the DCI field 'Transmission Configuration Indication' in DCI format 1_1/1_2, or
-	otherwise, the UE is not expected to be indicated with one TCI state per any of TCI codepoint by MAC CE, and the UE is indicated with two TCI states in a codepoint of the DCI field 'Transmission Configuration Indication' in DCI format 1_1/1_2, and
the UE procedure for receiving the PDSCH upon detection of a PDCCH follows clause 5.1 and the QCL assumption for the PDSCH as defined in clause 5.1.5.
When a UE is configured with both sfnSchemePDSCH and sfnSchemePDCCH, the UE shall expect that sfnSchemePDSCH and sfnSchemePDCCH are set to the same scheme, either 'sfnSchemeA' or 'sfnSchemeB'.
If a UE is configured with sfnSchemePDCCH set to 'sfnSchemeA' and activated with two TCI states by MAC CE, and the UE does not report its capability of sfn-SchemeA-PDCCH-only, the UE is expected to be configured with sfnSchemePDSCH set to 'sfnSchemeA' and indicated with two TCI states in a codepoint of the DCI field 'Transmission Configuration Indication', if the PDSCH is scheduled by DCI format 1_1/1_2.
If a UE is configured with sfnSchemePDCCH set to 'sfnSchemeB' and activated with two TCI states by MAC CE, the UE is expected to be configured with sfnSchemePDSCH set to 'sfnSchemeB' and indicated with two TCI states in a codepoint of the DCI field 'Transmission Configuration Indication', if the PDSCH is scheduled by DCI format 1_1/1_2.
When a UE is configured with sfnSchemePDSCH and/or sfnSchemePDCCH, the UE shall expect that the sfnSchemePDSCH and/or sfnSchemePDCCH configuration are the same within a CC, and the UE shall expect that the sfnSchemePDSCH and/or sfnSchemePDCCH configuration are the same in all CCs in a same frequency band if the UE is configured with CA, where the UE does not expect to be configured with sfnSchemePDSCH and/or sfnSchemePDCCH in initial BWP in each CC. 
For the PDSCH scheduled by PDCCH with DCI format 4_0 with CRC scrambled by MCCH-RNTI, the parameter pdsch-TimeDomainAllocationList, mcs-Table, xOverhead, rateMatchPatternToAddModList and RateMatchPatternLTE-CRS are provided by pdsch-ConfigMCCH. For the PDSCH scheduled by PDCCH with DCI format 4_0 with CRC scrambled by G-RNTI for broadcast, the parameter pdsch-TimeDomainAllocationList, mcs-Table, xOverhead, rateMatchPatternToAddModList and RateMatchPatternLTE-CRS are provided by pdsch-ConfigMTCH, if configured; or by pdsch-ConfigMCCH, otherwise.
If more than one PDSCH on a serving cell each without a corresponding PDCCH transmission are in a slot, after resolving overlapping with symbols in the slot indicated as uplink by tdd-UL-DL-ConfigurationCommon, or by tdd-UL-DL-ConfigurationDedicated, a UE receives one or more PDSCHs without corresponding PDCCH transmissions in the slot as specified below.
‒	Step 0: set j=0, where j is the number of selected PDSCH(s) for decoding. Q is the set of activated PDSCHs without corresponding PDCCH transmissions within the slot
‒	Step 1: A UE receives one PDSCH with the lowest configured sps-ConfigIndex within Q, set j=j+1. Designate the received PDSCH as survivor PDSCH.
‒	Step 2: The survivor PDSCH in step 1 and any other PDSCH(s) overlapping (even partially) with the survivor PDSCH in step 1 are excluded from Q. 
‒	Step 3: Repeat step 1 and 2 until Q is empty or j is equal to the number of unicast/multicast PDSCHs in a slot supported by the UE 
5.1.1	Transmission schemes
Only one transmission scheme is defined for the PDSCH, and is used for all PDSCH transmissions.
5.1.1.1	Transmission scheme 1
For transmission scheme 1 of the PDSCH, the UE may assume that a gNB transmission on the PDSCH would be performed with up to 8 transmission layers on antenna ports 1000-1011 as defined in Clause 7.3.1.4 of [4, TS 38.211], subject to the DM-RS reception procedures in Clause 5.1.6.2. 
5.1.2	Resource allocation
5.1.2.1	Resource allocation in time domain
When the UE is scheduled to receive PDSCH by a DCI, the Time domain resource assignment field value m of the DCI provides a row index m + 1 to an allocation table. The determination of the used resource allocation table is defined in Clause 5.1.2.1.1. The indexed row defines the slot offset K0, the start and length indicator SLIV, or directly the start symbol S and the allocation length L, and the PDSCH mapping type to be assumed in the PDSCH reception.
Given the parameter values of the indexed row:
-	The slot allocated for the PDSCH is Ks, where , if UE is configured with ca-SlotOffset for at least one of the scheduled and scheduling cell, and Ks = , otherwise, and where n is the slot with the scheduling DCI, and K0 is based on the numerology of PDSCH, and  and are the subcarrier spacing configurations for PDSCH and PDCCH, respectively, and
-	 and  are the  and the, respectively, which are determined by higher-layer configured ca-SlotOffset, for the cell receiving the PDCCH respectively, and  are the  and the, respectively, which are determined by higher-layer configured ca-SlotOffset for the cell receiving the PDSCH, as defined in clause 4.5 of [4, TS 38.211].
-	The reference point S0 for starting symbol S is defined as: 
-	if configured with referenceOfSLIVDCI-1-2, and when receiving PDSCH scheduled by DCI format 1_2 with CRC scrambled by C-RNTI, MCS-C-RNTI, CS-RNTI with K0=0, and PDSCH mapping Type B, the starting symbol S is relative to the starting symbol S0 of the PDCCH monitoring occasion where DCI format 1_2 is detected; when the PDCCH reception includes two PDCCH candidates from two respective search space sets, as described in clause 10.1 of [6, TS 38.213], the PDCCH candidate that starts later in time is used for the purpose of determining the starting symbol S;
-	otherwise, the starting symbol S is relative to the start of the slot using S0=0.
-	The number of consecutive symbols L counting from the starting symbol S allocated for the PDSCH are determined from the start and length indicator SLIV:
if  then
else 
where, and
-	the PDSCH mapping type is set to Type A or Type B as defined in Clause 7.4.1.1.2 of [4, TS 38.211].
The UE shall consider the S and L combinations defined in table 5.1.2.1-1 satisfying  for normal cyclic prefix and  for extended cyclic prefix as valid PDSCH allocations:
Table 5.1.2.1-1: Valid S and L combinations
When configured with SCS m = 5 or m = 6, the UE does not expect to be scheduled with more than one unicast PDSCH in a slot, by a single DCI scheduling multiple PDSCHs or by multiple DCIs, where multiple DCIs are not associated with CORESETs having different coresetpoolIndex.
When receiving PDSCH scheduled by DCI format 1_1 or 1_2 in PDCCH with CRC scrambled by C-RNTI, MCS-C-RNTI, or CS-RNTI with NDI=1, if the UE is configured with pdsch-AggregationFactor in pdsch-config, the same symbol allocation is applied across the pdsch-AggregationFactor consecutive slots. When receiving PDSCH scheduled by DCI format 1_1 or 1_2 in PDCCH with CRC scrambled by CS-RNTI with NDI=0, or PDSCH scheduled without corresponding PDCCH transmission using sps-Config and activated by DCI format 1_1 or 1_2, the same symbol allocation is applied across the pdsch-AggregationFactor, in sps-Config if configured, or across the pdsch-AggregationFactor in pdsch-config otherwise, consecutive slots. The UE may expect that the TB is repeated within each symbol allocation among each of the pdsch-AggregationFactor consecutive slots and the PDSCH is limited to a single transmission layer. For PDSCH scheduled by DCI format 1_1 or 1_2 in PDCCH with CRC scrambled by CS-RNTI with NDI=0, or PDSCH scheduled without corresponding PDCCH transmission using sps-Config and activated by DCI format 1_1 or 1_2, the UE is not expected to be configured with the time duration for the reception of pdsch-AggregationFactor repetitions, in sps-Config if configured, or across the pdsch-AggregationFactor in pdsch-config otherwise, larger than the time duration derived by the periodicity P obtained from the corresponding sps-Config. The redundancy version to be applied on the nth transmission occasion of the TB, where n = 0, 1, …pdsch-AggregationFactor -1, is determined according to table 5.1.2.1-2 and "rvid indicated by the DCI scheduling the PDSCH" in table 5.1.2.1-2 is assumed to be 0 for PDSCH scheduled without corresponding PDCCH transmission using sps-Config and activated by DCI format 1_1 or 1_2. 
When receiving PDSCH scheduled by DCI format 4_1, or 4_2 in PDCCH with CRC scrambled by G-RNTI for multicast, if the UE is configured with pdsch-AggregationFactor in the MBS-RNTI-SpecificConfig associated with the corresponding G-RNTI for multicast, the same symbol allocation is applied across the pdsch-AggregationFactor consecutive slots. When receiving PDSCH scheduled by DCI format 4_1 or 4_2 for multicast reception in PDCCH with CRC scrambled by G-CS-RNTI, or PDSCH without corresponding PDCCH transmission using associated SPS-Config and activated by the DCI format 4_1 or 4_2 in PDCCH with CRC scrambled by G-CS-RNTI, the same symbol allocation is applied across the pdsch-AggregationFactor in associated SPS-Config if configured, or across repetitionNumber in PDSCH-TimeDomainResourceAllocation in pdsch-ConfigMulticast if provided by an entry indicated by the 'Time domain resource assignment' field of the activating DCI, or 1 otherwise, consecutive slots. The redundancy version to be applied on the nth transmission occasion of the TB, where n = 0, 1, …pdsch-AggregationFactor -1, is determined according to table 5.1.2.1-2 and "rvid indicated by the DCI scheduling the PDSCH" in table 5.1.2.1-2 is assumed to be 0 for PDSCH scheduled without corresponding PDCCH transmission using SPS-Config and activated by DCI format 4_1 or 4_2. When receiving PDSCH scheduled by DCI format 4_0 in PDCCH with CRC scrambled by G-RNTI for broadcast, if the UE is configured with pdsch-AggregationFactor in the PDSCH-ConfigPTM, the same symbol allocation is applied across the pdsch-AggregationFactor consecutive slots, and the redundancy version to be applied on the nth transmission occasion of the TB, where n = 0, 1, …pdsch-AggregationFactor -1, is determined according to table 5.1.2.1-2.
When receiving PDSCH scheduled by DCI in PDCCH with CRC scrambled by G-CS-RNTI for multicast reception or G-RNTI, if the DCI field 'Time domain resource assignment' indicates an entry which contains repetitionNumber in PDSCH-TimeDomainResourceAllocation in the pdsch-ConfigMulticast or PDSCH-Config-Broadcast, the same SLIV is applied for all PDSCH transmission occasions across the repetitionNumber consecutive slots. When receiving PDSCH scheduled without corresponding PDCCH transmission using associated SPS-Config and activated by DCI in PDCCH with CRC scrambled by G-CS-RNTI for multicast reception, if the DCI field 'Time domain resource assignment' of the activating DCI indicates an entry which contains repetitionNumber in PDSCH-TimeDomainResourceAllocation in the pdsch-ConfigMulticast, the same SLIV is applied for all PDSCH transmission occasions across the repetitionNumber consecutive slots. The redundancy version to be applied on the nth transmission occasion of the TB, where n = 0, 1, …repetitionNumber -1, is determined according to table 5.1.2.1-2 and "rvid indicated by the DCI scheduling the PDSCH" in table 5.1.2.1-2 is assumed to be 0 for PDSCH scheduled without corresponding PDCCH transmission using sps-Config and activated by DCI format with CRC scrambled by G-CS-RNTI.
If a UE is configured with higher layer parameter repetitionNumber or if the UE is configured by repetitionScheme set to one of ' fdmSchemeA', ' fdmSchemeB' and 'tdmSchemeA', the UE does not expect to be configured with pdsch-AggregationFactor for the same PDSCH.
If a UE is configured with pdsch-TimeDomainAllocationListForMultiPDSCH in which one or more rows contain multiple SLIVs for PDSCH, the UE does not expect to be configured with higher layer parameter repetitionNumber in pdsch-TimeDomainAllocationListForMultiPDSCH.
If a UE is configured with pdsch-TimeDomainAllocationListForMultiPDSCH in which one or more rows contain multiple SLIVs for PDSCH on a DL BWP of a serving cell, the UE does not apply pdsch-AggregationFactor in PDSCH-config, if configured, to DCI format 1_1 on the DL BWP of the serving cell.
If a UE is configured with pdsch-TimeDomainAllocationListForMultiPDSCH in which one or more rows contain multiple SLIVs for PDSCH on a DL BWP of a serving cell, when any two DL DCIs end in the same symbol and at least one of the DCIs schedules multiple PDSCHs, the UE does not expect that the scheduled PDSCH(s) by the two DCIs  have overlapping spans, where the span associated with a DCI is defined from the beginning of the first scheduled PDSCH or up to the end of the last scheduled PDSCH.
Table 5.1.2.1-2: Applied redundancy version when pdsch-AggregationFactor or repetitionNumber is present
A PDSCH reception in a slot of a multi-slot PDSCH reception is omitted according to the conditions in clause 11.1 and clause 17.2 of [6, TS38.213].
The UE is not expected to receive a PDSCH with mapping type A in a slot, if the PDCCH scheduling the PDSCH was received in the same slot and was not contained within the first three symbols of the slot. When the PDCCH reception includes two PDCCH candidates from two respective search space sets, as described in clause 10.1 of [6, TS 38.213], if the two PDCCH candidates scheduling the PDSCH with mapping Type A were received in the same slot as the PDSCH, both PDCCH candidates are expected to be contained within the first three symbols of the slot.
The UE is not expected to receive a PDSCH with mapping type B in a slot, if the first symbol of the PDCCH scheduling the PDSCH was received in a later symbol than the first symbol indicated in the PDSCH time domain resource allocation. When the PDCCH reception includes two PDCCH candidates from two respective search space sets, as described in clause 10.1 of [6, TS 38.213], the UE is not expected to receive a PDSCH with mapping type B in a slot, if the first symbol of the PDCCH candidate that starts later in time scheduling the PDSCH was received in a later symbol than the first symbol indicated in the PDSCH time domain resource allocation.
When the UE is configured with minimumSchedulingOffsetK0 in an active DL BWP it applies a minimum scheduling offset restriction indicated by the 'Minimum applicable scheduling offset indicator' field in DCI format 1_1 or DCI format 0_1 if the same field is available. When the UE is configured with minimumSchedulingOffsetK0 in an active DL BWP and it has not received 'Minimum applicable scheduling offset indicator' field in DCI format 0_1 or 1_1, the UE shall apply a minimum scheduling offset restriction indicated based on 'Minimum applicable scheduling offset indicator' value '0'. When the minimum scheduling offset restriction is applied the UE is not expected to be scheduled with a DCI in slot n to receive a PDSCH scheduled with C-RNTI, CS-RNTI or MCS-C-RNTI with K0 smaller than , where K0min and  are the applied minimum scheduling offset restriction and the numerology of the active DL BWP of the scheduled cell when receiving the DCI in slot n, respectively, and  is the numerology of the new active DL BWP in case of active DL BWP change in the scheduled cell and is equal to , otherwise. The minimum scheduling offset restriction is not applied when PDSCH transmission is scheduled with C-RNTI, CS-RNTI or MCS-C-RNTI in common search space associated with CORESET0 and default PDSCH time domain resource allocation is used, in the search space set provided by recoverySearchSpaceId when monitoring PDCCH as described in [6, TS 38.213] or when PDSCH transmission is scheduled with SI-RNTI, MSGB-RNTI or RA-RNTI. The application delay of the change of the minimum scheduling offset restriction is determined in Clause 5.3.1.
The UE is not expected to be configured with referenceOfSLIVDCI-1-2 for serving cells configured for cross-carrier scheduling with a scheduling cell of a different downlink SCS configuration.
When a UE is configured by the higher layer parameter repetitionScheme set to 'tdmSchemeA' and indicated DM-RS port(s) within one CDM group in the DCI field 'Antenna Port(s)', the number of PDSCH transmission occasions is derived by the number of TCI states indicated by the DCI field 'Transmission Configuration Indication' of the scheduling DCI. 
-	If two TCI states are indicated by the DCI field 'Transmission Configuration Indication', the UE is expected to receive two PDSCH transmission occasions, where the first TCI state is applied to the first PDSCH transmission occasion and resource allocation in time domain for the first PDSCH transmission occasion follows Clause 5.1.2.1. The second TCI state is applied to the second PDSCH transmission occasion, and the second PDSCH transmission occasion shall have the same number of symbols as the first PDSCH transmission occasion. If the UE is configured by the higher layers with a value in StartingSymbolOffsetK, it shall determine that the first symbol of the second PDSCH transmission occasion starts after  symbols from the last symbol of the first PDSCH transmission occasion. If the value is not configured via the higher layer parameter StartingSymbolOffsetK,   = 0 shall be assumed by the UE. The UE is not expected to receive more than two PDSCH transmission layers for each PDSCH transmission occasion. For two PDSCH transmission occasions, the redundancy version to be applied is derived according to Table 5.1.2.1-2, where  applied respectively to the first and second TCI state. The UE expects the PDSCH mapping type indicated by DCI field 'Time domain resource assignment' to be mapping type B, and the indicated PDSCH mapping type is applied to both PDSCH transmission occasions.
-	Otherwise, the UE is expected to receive a single PDSCH transmission occasion, and the resource allocation in the time domain follows Clause 5.1.2.1. 
When a UE configured by the higher layer parameter PDSCH-config that indicates at least one entry contains repetitionNumber in PDSCH-TimeDomainResourceAllocation, 
-	If two TCI states are indicated by the DCI field 'Transmission Configuration Indication' together with the DCI field 'Time domain resource assignment' indicating an entry which contains repetitionNumber in PDSCH-TimeDomainResourceAllocation and DM-RS port(s) within one CDM group in the DCI field 'Antenna Port(s)', the same SLIV is applied for all PDSCH transmission occasions across the repetitionNumber consecutive slots, the first TCI state is applied to the first PDSCH transmission occasion and resource allocation in time domain for the first PDSCH transmission occasion follows Clause 5.1.2.1. 
	When the value indicated by repetitionNumber in PDSCH-TimeDomainResourceAllocation equals to two, the second TCI state is applied to the second PDSCH transmission occasion. When the value indicated by repetitionNumber in PDSCH-TimeDomainResourceAllocation is larger than two, the UE may be further configured to enable cyclicMapping or sequenticalMapping in tciMapping. 
-	When cyclicMapping is enabled, the first and second TCI states are applied to the first and second PDSCH transmission occasions, respectively, and the same TCI mapping pattern continues to the remaining PDSCH transmission occasions. 
-	When sequenticalMapping is enabled, first TCI state is applied to the first and second PDSCH transmission occasions, and the second TCI state is applied to the third and fourth PDSCH transmission occasions, and the same TCI mapping pattern continues to the remaining PDSCH transmission occasions. 
The UE may expect that each PDSCH transmission occasion is limited to two transmission layers. For all PDSCH transmission occasions associated with the first TCI state, the redundancy version to be applied is derived according to Table 5.1.2.1-2, where  is counted only considering PDSCH transmission occasions associated with the first TCI state. The redundancy version for PDSCH transmission occasions associated with the second TCI state is derived according to Table 5.1.2.1-3, where additional shifting operation for each redundancy version is configured by higher layer parameter sequenceOffsetforRV and  is counted only considering PDSCH transmission occasions associated with the second TCI state. 
Table 5.1.2.1-3: Applied redundancy version for the second TCI state when sequenceOffsetforRV is present
-	If one TCI state is indicated by the DCI field 'Transmission Configuration Indication' together with the DCI field 'Time domain resource assignment' indicating an entry which contains repetitionNumber in PDSCH-TimeDomainResourceAllocation and DM-RS port(s) within one CDM group in the DCI field 'Antenna Port(s)', the same SLIV is applied for all PDSCH transmission occasions across the repetitionNumber consecutive slots, the first PDSCH transmission occasion follows Clause 5.1.2.1, the same TCI state is applied to all PDSCH transmission occasions. The UE may expect that each PDSCH transmission occasion is limited to two transmission layers. For all PDSCH transmission occasions, the redundancy version to be applied is derived according to Table 5.1.2.1-2, where  is counted considering PDSCH transmission occasions. 
-	Otherwise, the UE is expected to receive a single PDSCH transmission occasion, and the resource allocation in the time domain follows Clause 5.1.2.1. 
For pdsch-TimeDomainAllocationListForMultiPDSCH in pdsch-Config each PDSCH has a separate SLIV, mapping type and K0. The number of scheduled PDSCHs is signalled by the number of indicated SLIVs in the row of the pdsch-TimeDomainAllocationListForMultiPDSCH signalled in DCI format 1_1.
If a UE is configured with pdsch-TimeDomainAllocationListForMultiPDSCH in which one or more rows contain multiple SLIVs for PDSCH on a DL BWP of a serving cell, and the UE is indicated re-transmission of PDSCH corresponding to a DL SPS by DCI format 1_1, the UE does not expect that the number of indicated SLIVs in the row of the pdsch-TimeDomainAllocationListForMultiPDSCH by the DCI is more than one.
If a UE is configured with pdsch-TimeDomainAllocationListForMultiPDSCH in which one or more rows contain multiple SLIVs for PDSCH on a DL BWP of a serving cell, the UE does not expect to be scheduled with one or multiple PDSCH receptions by a single DCI format 1_1, where each PDSCH reception overlaps with a UL symbol indicated by tdd-UL-DL-ConfigurationCommon or tdd-UL-DL-ConfigurationDedicated if provided.
5.1.2.1.1	Determination of the resource allocation table to be used for PDSCH
Table 5.1.2.1.1-1 and Table 5.1.2.1.1-1A define which PDSCH time domain resource allocation configuration to apply. Either a default PDSCH time domain allocation A, B or C according to tables 5.1.2.1.1-2, 5.1.2.1.1-3, 5.1.2.1.1-4 and 5.1.2.1.1-5 is applied, or the higher layer configured pdsch-TimeDomainAllocationList or pdsch-TimeDomainAllocationListForMultiPDSCH or pdsch-TimeDomainAllocationListDCI-1-2 is applied. For operation with shared spectrum channel access in frequency range 1, as described in [16, TS 37.213], UE reinterprets S and L in row 9 of Table 5.1.2.1.1-2 as S=6 and L=7.
Table 5.1.2.1.1-1: Applicable PDSCH time domain resource allocation for DCI formats 1_0, 1_1, 4_0, 4_1 and 4_2
Table 5.1.2.1.1-1A: Applicable PDSCH time domain resource allocation for DCI format 1_2
Table 5.1.2.1.1-2: Default PDSCH time domain resource allocation A for normal CP 
Table 5.1.2.1.1-3: Default PDSCH time domain resource allocation A for extended CP 
Table 5.1.2.1.1-4: Default PDSCH time domain resource allocation B
Table 5.1.2.1.1-5: Default PDSCH time domain resource allocation C 
5.1.2.2	Resource allocation in frequency domain
Two downlink resource allocation schemes, type 0 and type 1, are supported. The UE shall assume that when the scheduling grant is received with DCI format 1_0, 4_0 or 4_1 then downlink resource allocation type 1 is used.
If the scheduling DCI is configured to indicate the downlink resource allocation type as part of the 'Frequency domain resource assignment' field by setting a higher layer parameter resourceAllocation in PDSCH-Config to 'dynamicSwitch', for DCI format 1_1 or setting a higher layer parameter resourceAllocationDCI-1-2 in PDSCH-Config to 'dynamicSwitch' for DCI format 1_2 or setting a higher layer parameter resourceAllocation in pdsch-ConfigMulticast to 'dynamicSwitch' for DCI format 4_2, the UE shall use downlink resource allocation type 0 or type 1 as defined by this DCI field. Otherwise the UE shall use the downlink frequency resource allocation type as defined by the higher layer parameter resourceAllocation in PDSCH-Config for DCI format 1_1 or by the higher layer parameter resourceAllocationDCI-1-2 for DCI format 1_2 or by the higher layer parameter resourceAllocation in pdsch-ConfigMulticast for DCI format 4_2.
If a bandwidth part indicator field is not configured in the scheduling DCI or the UE does not support active BWP change via DCI, the RB indexing for downlink type 0 and type 1 resource allocation is determined within the UE's active bandwidth part. If a bandwidth part indicator field is configured in the scheduling DCI and the UE supports active BWP change via DCI, the RB indexing for downlink type 0 and type 1 resource allocation is determined within the UE's bandwidth part indicated by bandwidth part indicator field value in the DCI. The UE shall upon detection of PDCCH intended for the UE determine first the downlink bandwidth part and then the resource allocation within the bandwidth part.
For a PDSCH scheduled with a DCI format 1_0 in any type of PDCCH common search space, regardless of which bandwidth part is the active bandwidth part, RB numbering starts from the lowest RB of the CORESET in which the DCI was received; otherwise RB numbering starts from the lowest RB in the determined downlink bandwidth part. When the PDCCH reception includes two PDCCH candidates from two respective search space sets, as described in clause 10.1 of [6, TS 38.213], for the purpose of determining the downlink RB set of a PDSCH when scheduled by DCI format 1_0, the CORESET with lower ID among two CORESETs associated with two PDCCH candidates is used.
5.1.2.2.1	Downlink resource allocation type 0
In downlink resource allocation of type 0, the resource block assignment information includes a bitmap indicating the Resource Block Groups (RBGs) that are allocated to the scheduled UE where a RBG is a set of consecutive virtual resource blocks defined by higher layer parameter rbg-Size configured by PDSCH-Config and the size of the bandwidth part as defined in Table 5.1.2.2.1-1.
Table 5.1.2.2.1-1: Nominal RBG size P
The total number of RBGs () for a downlink bandwidth part i of size  PRBs is given by , where
-	the size of the first RBG is ,
-	the size of last RBG is  if  and P otherwise,
-	the size of all other RBGs is P.
In downlink resource allocation of type 0 scheduled using a DCI with CRC scrambled by G-RNTI for multicast or G-CS-RNTI, the resource block assignment information bitmap is calculated based on the description above with the following changes: the parameter  is the starting PRB of the CFR,  is the size of the common frequency resource (CFR) and the value of the higher layer parameter rbg-Size is configured by pdsch-ConfigMulticast.
The bitmap is of size bits with one bitmap bit per RBG such that each RBG is addressable. The RBGs shall be indexed in the order of increasing frequency and starting at the lowest frequency of the bandwidth part. The order of RBG bitmap is such that RBG 0 to RBG are mapped from MSB to LSB. The RBG is allocated to the UE if the corresponding bit value in the bitmap is 1, the RBG is not allocated to the UE otherwise.
5.1.2.2.2	Downlink resource allocation type 1
In downlink resource allocation of type 1, the resource block assignment information indicates to a scheduled UE a set of contiguously allocated non-interleaved or interleaved virtual resource blocks within the active bandwidth part of size  PRBs except for the case when DCI format 1_0 is decoded in any common search space in which case the size of CORESET 0 shall be used if CORESET 0 is configured for the cell and the size of initial DL bandwidth part shall be used if CORESET 0 is not configured for the cell.
A downlink type 1 resource allocation field consists of a resource indication value (RIV) corresponding to a starting virtual resource block () and a length in terms of contiguously allocated resource blocks. The resource indication value is defined by
if  then
else 
where 1 and shall not exceed . 
When the DCI size for DCI format 1_0 in USS is derived from the size of DCI format 1_0 in CSS but applied to an active BWP with size of , a downlink type 1 resource block assignment field consists of a resource indication value (RIV) corresponding to a starting resource block and a length in terms of virtually contiguously allocated resource blocks , where  is given by 
-	the size of CORESET 0 if CORESET 0 is configured for the cell;
-	the size of initial DL bandwidth part if CORESET 0 is not configured for the cell. 
The resource indication value is defined by:
if  then
else 
where, and where shall not exceed .
If , K is the maximum value from set {1, 2, 4, 8} which satisfies ; otherwise K = 1. 
When the scheduling grant is received with DCI format 1_2, a downlink type 1 resource allocation field consists of a resource indication value (RIV) corresponding to a starting resource block group RBGstart=0, 1, …, NRBG-1 and a length in terms of virtually contiguously allocated resource block groups LRBGs=1, …, NRBG, where the resource block groups are defined as in 5.1.2.2.1 with P defined by resourceAllocationType1GranularityDCI-1-2 if the UE is configured with higher layer parameter resourceAllocationType1GranularityDCI-1-2, and P=1 otherwise. The resource indication value is defined by
if  then
else 
where 1 and shall not exceed .
5.1.2.2.3	Downlink resource allocation type 1 for multicast/broadcast
In downlink resource allocation of type 1 scheduled using DCI format 4_0 or DCI format 4_1 with CRC scrambled by G-RNTI, G-CS-RNTI or MCCH-RNTI, the resource block assignment information indicates to a scheduled UE a set of contiguously allocated non-interleaved or interleaved virtual resource blocks. 
A downlink type 1 resource block assignment field in the DCI format 4_0 or DCI format 4_1 consists of a RIV corresponding to a starting resource block in reference to the lowest RB of the CFR and a length in terms of virtually contiguously allocated resource blocks LRBs, where  is given by 
```

### Blank annotation template for `Q-020`

```yaml
question_id: Q-020
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact contiguous anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... as needed
  - claim_id: "Q-020_C1"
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

## Q-031

### 1. Benchmark question

- **Question ID:** `Q-031`
- **Exact question:** In 3GPP TS 38.211 Release 18 clause 8.4.1.6.1, how is an SL PRS resource defined?
- **Draft expected answer:** An SL PRS resource refers to a time-frequency resource within a slot used for SL PRS transmission.

#### Draft atomic claims and structured attributes

- **`Q-031_C1`**
  - **Text:** An SL PRS resource is a time-frequency resource within a slot used for SL PRS transmission.
  - **support_label:** `entailed`
  - **source_clause_id:** `8.4.1.6.1`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-031"]`
  - **attributes:** `entity="SL PRS resource"`, `parameter="definition"`, `value="time-frequency resource within a slot"`, `unit="slot"`, `condition="for SL PRS transmission"`, `modality=null`

#### Current annotation labels

- **category:** `direct_factual`
- **secondary_tags:** `["release_version_sensitive"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `calibration`
- **source_group:** `ts38.211_cl8.4.1.6.1`
- **source_specs:** `["38.211"]`
- **relevant_releases:** `["Rel-18"]`
- **gold_clause_ids:** `["8.4.1.6.1"]`
- **version_difference:** `false`
- **version_difference_notes:** "Rel-18-only clause (absent in Rel-17); question explicitly specifies Release 18."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `A SL PRS resource refers to a time-frequency resource within a slot, used for SL PRS transmission.`
- **notes:** "Batch30 item 1/30 (calibration, Rel-18-only)."

### 2. Original corpus evidence

- **Original specification filename:** `existing_application/data/ts_38_211_rel18.txt` (lines `1917-1918`)
- **Specification number, exact version, and release:** `TS 38.211` | `3GPP TS 38.211 V18.10.0 (2026-09)` | `Rel-18`
- **Clause number and heading:** `8.4.1.6.1 General`

**Complete verbatim supporting passage:**

```text
8.4.1.6.1	General
A SL PRS resource refers to a time-frequency resource within a slot, used for SL PRS transmission.
```

### Blank annotation template for `Q-031`

```yaml
question_id: Q-031
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact contiguous anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... as needed
  - claim_id: "Q-031_C1"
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

## Q-032

### 1. Benchmark question

- **Question ID:** `Q-032`
- **Exact question:** In 3GPP TS 38.212 Release 18 clause 7.3.1.3.9, what is DCI format 2_8 used for, which RNTI scrambles its CRC, and what is its maximum bit size?
- **Draft expected answer:** DCI format 2_8 is used for notifying aperiodic beam indication and associated time resources, with its CRC scrambled by NCR-RNTI and a DCI format size up to 128 bits (carrying N one-to-one mapped beam indexes and time resource indications).

#### Draft atomic claims and structured attributes

- **`Q-032_C1`**
  - **Text:** DCI format 2_8 is used for notifying aperiodic beam indication and associated time resources, transmitted with CRC scrambled by NCR-RNTI.
  - **support_label:** `entailed`
  - **source_clause_id:** `7.3.1.3.9`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-032"]`
  - **attributes:** `entity="DCI format 2_8"`, `parameter="purpose and scrambling RNTI"`, `value="NCR-RNTI"`, `unit=null`, `condition="aperiodic beam indication and associated time resources"`, `modality=null`
- **`Q-032_C2`**
  - **Text:** The N beam indexes in DCI format 2_8 are sequentially associated with the N time resource indications with one-to-one mapping, and the size of DCI format 2_8 is up to 128 bits.
  - **support_label:** `entailed`
  - **source_clause_id:** `7.3.1.3.9`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-032"]`
  - **attributes:** `entity="DCI format 2_8"`, `parameter="maximum size"`, `value="up to 128"`, `unit="bits"`, `condition="N one-to-one mapped beam indexes and time resource indications"`, `modality=null`

#### Current annotation labels

- **category:** `direct_factual`
- **secondary_tags:** `["numeric_parameter", "release_version_sensitive"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `calibration`
- **source_group:** `ts38.212_cl7.3.1.3.9`
- **source_specs:** `["38.212"]`
- **relevant_releases:** `["Rel-18"]`
- **gold_clause_ids:** `["7.3.1.3.9"]`
- **version_difference:** `false`
- **version_difference_notes:** "Rel-18-only DCI format for Network Controlled Repeaters."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `DCI format 2_8 is used for notifying the aperiodic beam indication and associated time resources... CRC scrambled by NCR-RNTI... The N beam indexes are sequentially associated with the N time resource indications with one to one mapping... The size of DCI format 2_8 is up to 128 bits.`
- **notes:** "Batch30 item 2/30 (calibration, Rel-18-only)."

### 2. Original corpus evidence

- **Original specification filename:** `existing_application/data/ts_38_212_rel18.txt` (lines `3348-3355`)
- **Specification number, exact version, and release:** `TS 38.212` | `ts_38_212_rel18` | `Rel-18`
- **Clause number and heading:** `7.3.1.3.9 Format 2_8`

**Complete verbatim supporting passage:**

```text
7.3.1.3.9	Format 2_8
DCI format 2_8 is used for notifying the aperiodic beam indication and associated time resources
The following information is transmitted by means of the DCI format 2_8 with CRC scrambled by NCR-RNTI:
-	Beam index 1, Beam index 2, …, Beam index N
The bitwidth of each beam index field is determined by the higher layer parameter aperiodicBeamFieldWidth.
-	Time resource indication 1, Time resource indication 2, …, Time resource indication N
The bitwidth of each time resource indication field is determined by max, where  is the number of time domain resources configured by aperiodicFwdConfig. The bit field indexes of a time resource indication field are mapped to the time domain resources configured by aperiodicFwdConfig according to an ascending order of a resource identity configured by aperiodicFwdTimeRsrcId, with the bit field index 0 mapped to the time resource with the smallest resource identity.
The N beam indexes are sequentially associated with the N time resource indications with one to one mapping.  N is configured by the higher layer parameter numberOfFields. The size of DCI format 2_8 is up to 128 bits.
```

### Blank annotation template for `Q-032`

```yaml
question_id: Q-032
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact contiguous anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... as needed
  - claim_id: "Q-032_C1"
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

## Q-033

### 1. Benchmark question

- **Question ID:** `Q-033`
- **Exact question:** In 3GPP TS 38.213 Release 18 clause 20, what two entities make up an NCR, how do Clauses 4 through 13 apply to the NCR-MT, and what constraint applies to NCR-Fwd when the NCR-MT performs link recovery?
- **Draft expected answer:** An NCR includes an NCR-MT entity and an NCR-Fwd entity. Unless otherwise noted, UE statements in Clauses 4 through 13 apply equally to the NCR-MT. NCR-Fwd transmits or receives only after the NCR-MT receives a beam indication on the control link, follows NCR-MT backhaul frame timing, and does not transmit or receive while the NCR-MT performs a link recovery procedure until it completes.

#### Draft atomic claims and structured attributes

- **`Q-033_C1`**
  - **Text:** An NCR includes an NCR-MT entity and an NCR-Fwd entity, and UE statements in Clauses 4 through 13 apply equally to the NCR-MT unless otherwise noted.
  - **support_label:** `entailed`
  - **source_clause_id:** `20`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-033"]`
  - **attributes:** `entity="NCR (NCR-MT and NCR-Fwd)"`, `parameter="entities and Clauses 4-13 applicability"`, `value="NCR-MT = UE rules in Clauses 4-13"`, `unit=null`, `condition="unless otherwise noted"`, `modality=null`
- **`Q-033_C2`**
  - **Text:** When the NCR-MT performs a link recovery procedure, the NCR-Fwd does not transmit or receive until the link recovery procedure is complete.
  - **support_label:** `entailed`
  - **source_clause_id:** `20`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-033"]`
  - **attributes:** `entity="NCR-Fwd"`, `parameter="transmission and reception"`, `value="stopped"`, `unit=null`, `condition="while NCR-MT performs a link recovery procedure"`, `modality="does not"`

#### Current annotation labels

- **category:** `entity_relationship`
- **secondary_tags:** `["normative", "conditional", "release_version_sensitive"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `calibration`
- **source_group:** `ts38.213_cl20`
- **source_specs:** `["38.213"]`
- **relevant_releases:** `["Rel-18"]`
- **gold_clause_ids:** `["20"]`
- **version_difference:** `false`
- **version_difference_notes:** "Rel-18-only Network Controlled Repeater clause."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `An NCR includes an NCR-MT entity and an NCR-Fwd entity... statements using the term 'UE' in Clauses 4 through 13 are equally applicable to the NCR-MT... When the NCR-MT performs a link recovery procedure as described in Clause 6, the NCR-Fwd does not transmit or receive until the link recovery procedure is complete`
- **notes:** "Batch30 item 3/30 (calibration, Rel-18-only)."

### 2. Original corpus evidence

- **Original specification filename:** `existing_application/data/ts_38_213_rel18.txt` (lines `4712-4749`)
- **Specification number, exact version, and release:** `TS 38.213` | `3GPP TS 38.213 V18.9.0 (2026-09)` | `Rel-18`
- **Clause number and heading:** `20 Network controlled repeater`

**Complete verbatim supporting passage:**

```text
20	Network controlled repeater
An NCR includes an NCR-MT entity and an NCR-Fwd entity [19, TS 38.300].
Throughout this specification, unless otherwise noted, statements using the term "UE" in Clauses 4 through 13 are equally applicable to the NCR-MT.
A procedure for the NCR-MT to perform cell search, system information acquisition, random access procedure, UCI reporting, or PDCCH monitoring is same as a corresponding one for a UE. A procedure for the NCR-MT to perform PDSCH reception, CSI-RS measurements and CSI determination, PUSCH transmission, or SRS transmission is same as a corresponding one for a UE as described in [6, TS 38.214].
The NCR-Fwd transmits or receives only after the NCR-MT receives on the control link an indication for one or more beams [20, TS 38.106] for the NCR-Fwd to use for transmissions or receptions over corresponding one or more time resources on the access link.
The timing for transmission and reception by the NCR-Fwd on the backhaul link follows the frame timing for transmission and reception, respectively, by the NCR-MT.
When the NCR-MT performs a link recovery procedure as described in Clause 6, the NCR-Fwd does not transmit or receive until the link recovery procedure is complete [11, TS 38.321].
The NCR can be provided, through the NCR-MT, tdd-UL-DL-ConfigurationCommon and can be additionally provided tdd-UL-DL-ConfigurationDedicated. The NCR-Fwd receives on the backhaul link or transmits on the access link only in symbols indicated as downlink by tdd-UL-DL-ConfigurationCommon and, if provided, tdd-UL-DL-ConfigurationDedicated. The NCR-Fwd receives on the access link or transmits on the backhaul link only in symbols indicated as uplink by tdd-UL-DL-ConfigurationCommon and, if provided, tdd-UL-DL-ConfigurationDedicated.
If the NCR does not support simultaneous transmissions on control link and the backhaul link, the NCR-Fwd does not transmit over a time resource if the NCR-MT transmits over the time resource.
When the NCR simultaneously receives via both the control link and the backhaul link in a set of symbols, a TCI state for receptions on the backhaul link is same as a TCI state for receptions on the control link in the set of symbols. When the NCR simultaneously transmits via both the control link and the backhaul link in a set of symbols, a spatial filter for transmissions on the backhaul link is same as a spatial filter for transmissions on the control link in the set of symbols.
When the NCR does not simultaneously receive on the control link and the backhaul link
-	if the NCR does not support determination of a TCI state for receptions on the backhaul link based on an indication of a TCI state by the serving cell, or if the NCR does not receive an indication of a TCI state, for receptions on the backhaul link [11, TS 38.321]
-	if the NCR does not receive an indication of a unified TCI state for receptions by the NCR-MT, receptions on the backhaul link use same QCL parameters as the ones for PDCCH receptions in a CORESET with the lowest controlResourceSetId in the active DL BWP
-	else, receptions on the backhaul link use the QCL parameters provided by an indicated unified TCI state for receptions by the NCR-MT
-	else receptions on the backhaul link use QCL parameters provided by a TCI state in NCR Downlink Backhaul Link Beam Indication MAC CE [11, TS 38.321].
When the NCR does not simultaneously transmit on the control link and the backhaul link
-	if the NCR does not support determination of a spatial filter for transmissions on the backhaul link based on an indication of a unified TCI state or of an SRI by the serving cell, or if the NCR-MT does not receive an indication of a unified TCI state or of an SRI for determining a spatial filter, for transmissions on the backhaul link
-	if the NCR does not receive an indication of a unified TCI state for transmissions by the NCR-MT, transmissions on the backhaul link use a same spatial filter as the one associated with the PUCCH resource with the smallest pucch-ResourceId in PUCCH-ResourceSet in the active UL BWP
-	else, transmissions on the backhaul link use a spatial filter corresponding to the indicated unified TCI state for transmissions by the NCR-MT.
-	else transmissions on the backhaul link use a spatial filter corresponding to a unified TCI state or an SRI provided in NCR Uplink Backhaul Link Beam Indication MAC CE [11, TS 38.321].
If the NCR receives an indication of a TCI state for receptions on the backhaul link in a MAC CE command, or an indication of a unified TCI state or of an SRI for determining a spatial filter for transmissions on the backhaul link in a MAC CE command, the NCR applies the MAC CE command from the first slot that is after slot  where  is the slot where the NCR-MT would transmit a PUCCH with HARQ-ACK information associated with the PDSCH providing the MAC CE command,  is a number of slots per subframe for the SCS configuration  of the PUCCH transmission.
The NCR-Fwd uses a same beam for transmissions and receptions on the access link during respective time resources associated with a same beam index.
The NCR can be provided by periodicFwdRsrcSetToAddModList a list of sets of resources for transmissions or receptions on the access link. A set of resources, from the list of sets of resources, is provided by NCR-PeriodicFwdResourceSet and occurs with a periodicity provided by periodicityAndOffset-r18. A resource from the set of resources is provided by NCR-PeriodicFwdResource and includes a pair of a time resource provided by periodicTimeRsrc and a beam [20, TS 38.106] with an index provided by beamIndex. The time resource starts at a slot that is offset by a number of slots provided by periodicityAndOffset-r18 from the start of the period for the set of resources and at a symbol that is offset by symbolOffset from the start of the slot, and has a duration provided by durationInSymbols for a SCS provided by referenceSCS and the cyclicPrefix of the active DL BWP.
The NCR can be provided by semiPersistentFwdRsrcSetToAddModList a list of sets of resources for transmissions or receptions on the access link and the NCR Access Link Beam Indication MAC CE command can indicate a set of resources for the NCR to use or to stop using based on a corresponding identity provided by semiPersistentFwdRsrcSetId [11, TS 38.321]. The NCR uses or stops using the set of resources starting from the first slot that is after slot  where  is the slot where the NCR-MT would transmit a PUCCH with HARQ-ACK information associated with the PDSCH providing the MAC CE command and  is the SCS configuration for the PUCCH transmission. The set of resources is provided by NCR-SemiPersistentFwdResourceSet and occurs with a periodicity provided by periodicityAndOffset-r18. A resource from the set of resources is provided by NCR-SemiPersistentFwdResource and includes a pair of a time resource provided by semiPersistentTimeRsrc and a beam with an index provided by beamIndex, where beamIndex can be updated by the NCR Access Link Beam Indication MAC CE command. The time resource starts at a slot that is offset by a number of slots provided by periodicityAndOffset-r18 from the start of the period for the set of resources and at a symbol that is offset by symbolOffset from the start of the slot, and has a duration provided by durationInSymbols for a SCS provided by referenceSCS and the cyclicPrefix of the active DL BWP.
The NCR-MT can be configured to monitor PDCCH according to USS sets for detection of a DCI format 2_8 with CRC scrambled by an NCR-RNTI. A time resource and a corresponding beam index for transmissions or receptions on the access link are indicated by corresponding fields in DCI format 2_8 [4, TS 38.212]. When the NCR detects more than one DCI formats 2_8 that indicate beam indexes for time resources overlapping in a set of symbols, the NCR uses for the set of symbols a beam index that is indicated by a DCI format 2_8 that the NCR-MT detects in a most recent PDCCH monitoring occasion. If the NCR detects a DCI format 2_8 indicating more than one time resources that overlap in a set of symbols, the NCR expects that beam indexes associated with the more than one time resources have a same value. The time resource starts at a slot that is offset by slotOffsetAperiodic slots from a reference slot and at a symbol that is offset by symbolOffset from the start of the slot, and has a duration provided by durationInSymbols for a SCS provided by referenceSCS and the cyclicPrefix of the active DL BWP. The reference slot is the first slot with the SCS provided by referenceSCS that starts no earlier than the start of a slot that is after a slot of a PDCCH reception that provides the DCI format 2_8 by a number of slots indicated by ncr-AperiodicBeamInd-AccessLink [18, TS 38.306] with the SCS of PDCCH reception.
If
-	a first time resource provided by NCR-SemiPersistentFwdResourceSet is indicated by the NCR Access Link Beam Indication MAC CE command and is associated with a first beam index, and
-	a second time resource is provided by NCR-PeriodicFwdResourceSet and is associated with a second beam index, and
-	the first time resource overlaps with the second time resource in a set of symbols,
the NCR applies, for transmissions or receptions on the access link in the set of symbols, the second beam index if only NCR-PeriodicFwdResourceSet includes priorityFlag, and the first beam index otherwise.
If
-	a first time resource is provided by NCR-PeriodicFwdResourceSet, or provided by NCR-SemiPersistentFwdResourceSet and indicated by the NCR Access Link Beam Indication MAC CE command, and is associated with a first beam index, and
-	a second time resource is indicated by DCI format 2_8 and is associated with a second beam index provided by the DCI format 2_8, and
-	the first time resource overlaps with the second time resource in a set of symbols,
the NCR applies, for transmissions or receptions on the access link in the set of symbols,
-	the first beam index if NCR-PeriodicFwdResourceSet or NCR-SemiPersistentFwdResourceSet includes priorityFlag, and
-	the second beam index if NCR-PeriodicFwdResourceSet or NCR-SemiPersistentFwdResourceSet does not include priorityFlag.
The NCR does not expect overlapping time resources provided by either NCR-PeriodicFwdResourceSet or NCR-SemiPersistentFwdResourceSet to be associated with different beam indexes.
```

### Blank annotation template for `Q-033`

```yaml
question_id: Q-033
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact contiguous anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... as needed
  - claim_id: "Q-033_C1"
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

## Q-034

### 1. Benchmark question

- **Question ID:** `Q-034`
- **Exact question:** In 3GPP TS 38.321 Release 18 clause 5.18.31, how do the gNB, NCR-MT, and NCR-Fwd interact when an NCR Downlink or Uplink Backhaul Link Beam Indication MAC CE is received?
- **Draft expected answer:** The gNB uses the NCR Downlink and Uplink Backhaul Link Beam Indication MAC CEs to indicate to an NCR-node the beam for downlink and uplink backhaul transmission, respectively. Upon reception, the NCR-node shall indicate to NCR-Fwd to apply the configuration contained in the MAC CE as received by the NCR-MT.

#### Draft atomic claims and structured attributes

- **`Q-034_C1`**
  - **Text:** A gNB uses NCR Downlink and Uplink Backhaul Link Beam Indication MAC CEs to indicate downlink and uplink backhaul beams between the gNB and an NCR-node.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.18.31`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-034"]`
  - **attributes:** `entity="gNB / NCR-node"`, `parameter="backhaul beam indication MAC CEs"`, `value=null`, `unit=null`, `condition="downlink and uplink backhaul transmission"`, `modality=null`
- **`Q-034_C2`**
  - **Text:** Upon receiving an NCR Downlink or Uplink Backhaul Link Beam Indication MAC CE, the NCR-node shall indicate to NCR-Fwd to apply the configuration as received by the NCR-MT.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.18.31`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-034"]`
  - **attributes:** `entity="NCR-node / NCR-MT / NCR-Fwd"`, `parameter="backhaul beam configuration application"`, `value=null`, `unit=null`, `condition="upon reception of NCR DL/UL Backhaul Link Beam Indication MAC CE"`, `modality="shall"`

#### Current annotation labels

- **category:** `entity_relationship`
- **secondary_tags:** `["normative", "release_version_sensitive"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `calibration`
- **source_group:** `ts38.321_cl5.18.31`
- **source_specs:** `["38.321"]`
- **relevant_releases:** `["Rel-18"]`
- **gold_clause_ids:** `["5.18.31"]`
- **version_difference:** `false`
- **version_difference_notes:** "Rel-18-only MAC CE procedure for NCR backhaul beam indication."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `Upon reception of an NCR Downlink Backhaul Link Beam Indication MAC CE, the NCR-node shall: - indicate to NCR-Fwd to apply the configuration contained in NCR Downlink Backhaul Link Beam Indication MAC CE as received by the NCR-MT.`
- **notes:** "Batch30 item 4/30 (calibration, Rel-18-only)."

### 2. Original corpus evidence

- **Original specification filename:** `existing_application/data/ts_38_321_rel18.txt` (lines `3684-3689`)
- **Specification number, exact version, and release:** `TS 38.321` | `3GPP TS 38.321 V18.11.0 (2026-12)` | `Rel-18`
- **Clause number and heading:** `5.18.31 Backhaul Link Beam Indication for NCR`

**Complete verbatim supporting passage:**

```text
5.18.31	Backhaul Link Beam Indication for NCR
NCR Downlink Backhaul Link Beam Indication MAC CE and NCR Uplink Backhaul Link Beam Indication MAC CE are used by a gNB to indicate to an NCR-node the beam to be used for the downlink and uplink backhaul transmission respectively between the gNB and the NCR-node.
Upon reception of an NCR Downlink Backhaul Link Beam Indication MAC CE, the NCR-node shall:
-	indicate to NCR-Fwd to apply the configuration contained in NCR Downlink Backhaul Link Beam Indication MAC CE as received by the NCR-MT.
Upon reception of an NCR Uplink Backhaul Link Beam Indication MAC CE, the NCR-node shall:
-	indicate to NCR-Fwd to apply the configuration contained in the NCR Uplink Backhaul Link Beam Indication MAC CE as received by the NCR-MT.
```

### Blank annotation template for `Q-034`

```yaml
question_id: Q-034
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact contiguous anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... as needed
  - claim_id: "Q-034_C1"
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

## Q-035

### 1. Benchmark question

- **Question ID:** `Q-035`
- **Exact question:** In 3GPP TS 38.321 Release 18 clause 5.18.34, what is the initial state of PSI-based SDU discard after upper-layer (re-)configuration or reconfiguration with sync, and when shall the MAC entity notify upper layers for each DRB configured with discardTimerForLowImportance?
- **Draft expected answer:** PSI-based SDU discard is initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync. For each DRB configured with discardTimerForLowImportance, the MAC entity shall indicate activation to upper layers if a PSI-Based SDU Discard Activation/Deactivation MAC CE activates it for that DRB, and indicate deactivation to upper layers if a MAC CE deactivates it for that DRB.

#### Draft atomic claims and structured attributes

- **`Q-035_C1`**
  - **Text:** PSI-based SDU discard is initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.18.34`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-035"]`
  - **attributes:** `entity="PSI-based SDU discard"`, `parameter="initial state"`, `value="deactivated"`, `unit=null`, `condition="upon (re-)configuration by upper layers and after reconfiguration with sync"`, `modality=null`
- **`Q-035_C2`**
  - **Text:** For each DRB configured with discardTimerForLowImportance, the MAC entity shall indicate activation or deactivation of PSI-based SDU discard to upper layers when a corresponding PSI-Based SDU Discard Activation/Deactivation MAC CE is received.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.18.34`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-035"]`
  - **attributes:** `entity="MAC entity"`, `parameter="PSI-based SDU discard upper-layer indication"`, `value=null`, `unit=null`, `condition="DRB configured with discardTimerForLowImportance upon receiving activation/deactivation MAC CE"`, `modality="shall"`

#### Current annotation labels

- **category:** `conditional_requirement`
- **secondary_tags:** `["normative", "release_version_sensitive"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `calibration`
- **source_group:** `ts38.321_cl5.18.34`
- **source_specs:** `["38.321"]`
- **relevant_releases:** `["Rel-18"]`
- **gold_clause_ids:** `["5.18.34"]`
- **version_difference:** `false`
- **version_difference_notes:** "Rel-18-only PSI-based SDU discard MAC CE handling."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `The PSI-based SDU discard is initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync. The MAC entity shall for each DRB configured with discardTimerForLowImportance...`
- **notes:** "Batch30 item 5/30 (calibration, Rel-18-only)."

### 2. Original corpus evidence

- **Original specification filename:** `existing_application/data/ts_38_321_rel18.txt` (lines `3699-3705`)
- **Specification number, exact version, and release:** `TS 38.321` | `3GPP TS 38.321 V18.11.0 (2026-12)` | `Rel-18`
- **Clause number and heading:** `5.18.34 Activation/deactivation of PSI-based SDU discard`

**Complete verbatim supporting passage:**

```text
5.18.34	Activation/deactivation of PSI-based SDU discard
The network activates and deactivates PSI-based SDU discard by sending the PSI-Based SDU Discard Activation/Deactivation MAC CE described in clause 6.1.3.73. The PSI-based SDU discard is initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
The MAC entity shall for each DRB configured with discardTimerForLowImportance:
1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received activating the PSI-based SDU discard for the DRB:
2>	indicate the activation of the PSI-based SDU discard for the DRB to upper-layers.
1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received deactivating the PSI-based SDU discard for the DRB:
2>	indicate the deactivation of the PSI-based SDU discard for the DRB to upper-layers.
```

### Blank annotation template for `Q-035`

```yaml
question_id: Q-035
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact contiguous anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... as needed
  - claim_id: "Q-035_C1"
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

## Q-036

### 1. Benchmark question

- **Question ID:** `Q-036`
- **Exact question:** According to 3GPP TS 38.331 Release 18 clause 5.10.2.3, when does a UE configured for MBS multicast reception in RRC_INACTIVE start acquiring MBSMulticastConfiguration from the change-notification slot versus at the next repetition period?
- **Draft expected answer:** The UE shall start acquiring MBSMulticastConfiguration on multicast MCCH from the slot in which the multicast MCCH information change notification was received if triggered by that notification. It shall acquire MBSMulticastConfiguration at the next repetition period if it selects/reselects a new cell providing SIB24, if triggered by GroupPaging in 5.3.2.3, or if RRCRelease for RRC_INACTIVE multicast omits PTM configuration for at least one multicast session where the UE is not indicated to stop monitoring the G-RNTI.

#### Draft atomic claims and structured attributes

- **`Q-036_C1`**
  - **Text:** If triggered by a multicast MCCH information change notification, the UE shall start acquiring MBSMulticastConfiguration in the concerned cell from the slot in which the change notification was received.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.10.2.3`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-036"]`
  - **attributes:** `entity="UE"`, `parameter="MBSMulticastConfiguration acquisition timing"`, `value="from change-notification slot"`, `unit=null`, `condition="triggered by multicast MCCH information change notification"`, `modality="shall"`
- **`Q-036_C2`**
  - **Text:** If selecting/reselecting a new cell providing SIB24, triggered by GroupPaging, or receiving RRCRelease without PTM configuration for an active multicast session, the UE shall acquire MBSMulticastConfiguration at the next repetition period.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.10.2.3`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-036"]`
  - **attributes:** `entity="UE"`, `parameter="MBSMulticastConfiguration acquisition timing"`, `value="next repetition period"`, `unit=null`, `condition="new cell with SIB24, GroupPaging, or RRCRelease missing PTM config"`, `modality="shall"`

#### Current annotation labels

- **category:** `conditional_requirement`
- **secondary_tags:** `["normative", "release_version_sensitive"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `calibration`
- **source_group:** `ts38.331_cl5.10.2.3`
- **source_specs:** `["38.331"]`
- **relevant_releases:** `["Rel-18"]`
- **gold_clause_ids:** `["5.10.2.3"]`
- **version_difference:** `false`
- **version_difference_notes:** "Rel-18-only MBS multicast reception in RRC_INACTIVE."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `A UE configured to receive an MBS multicast service in RRC_INACTIVE shall: 1> if the procedure is triggered by a multicast MCCH information change notification: 2> start acquiring the MBSMulticastConfiguration message on multicast MCCH in the concerned cell from the slot in which the change notification was received; 1> if the UE selects a new cell... or 1> if the procedure is triggered by the reception of GroupPaging... or 1> if the UE receives RRCRelease... 2> acquire the MBSMulticastConfiguration message on multicast MCCH in the concerned cell at the next repetition period.`
- **notes:** "Batch30 item 6/30 (calibration, Rel-18-only)."

### 2. Original corpus evidence

- **Original specification filename:** `existing_application/data/ts_38_331_rel18.txt` (lines `12440-12447`)
- **Specification number, exact version, and release:** `TS 38.331` | `3GPP TS 38.331 V18.12.0 (2026-12)` | `Rel-18`
- **Clause number and heading:** `5.10.2.3 Multicast MCCH information acquisition by the UE`

**Complete verbatim supporting passage:**

```text
5.10.2.3	Multicast MCCH information acquisition by the UE
A UE configured to receive an MBS multicast service in RRC_INACTIVE shall:
1>	if the procedure is triggered by a multicast MCCH information change notification:
2>	start acquiring the MBSMulticastConfiguration message on multicast MCCH in the concerned cell from the slot in which the change notification was received;
1>	if the UE selects a new cell (i.e., different from the cell where the UE was configured to receive multicast in RRC_CONNECTED) providing SIB24 or reselects a cell providing SIB24; or
1>	if the procedure is triggered by the reception of GroupPaging in the paging message in 5.3.2.3; or
1>	if the UE receives RRCRelease configuring the UE to receive MBS multicast in RRC_INACTIVE which does not include PTM configuration for at least one multicast session for which the UE is not indicated to stop monitoring the G-RNTI:
2>	acquire the MBSMulticastConfiguration message on multicast MCCH in the concerned cell at the next repetition period.
```

### Blank annotation template for `Q-036`

```yaml
question_id: Q-036
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact contiguous anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... as needed
  - claim_id: "Q-036_C1"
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

## Q-037

### 1. Benchmark question

- **Question ID:** `Q-037`
- **Exact question:** In 3GPP TS 38.214 Release 18 clause 6.1.5, what higher-layer configuration does a UE not expect when configured for code block group (CBG) based PUSCH transmissions via codeBlockGroupTransmission?
- **Draft expected answer:** If a UE is configured to transmit CBG-based PUSCH transmissions via codeBlockGroupTransmission in PUSCH-ServingCellConfig on a serving cell in a PUCCH group, the UE does not expect to be configured with the higher-layer parameter ScheduledCell-ListDCI-0-3 on any serving cell within the PUCCH group.

#### Draft atomic claims and structured attributes

- **`Q-037_C1`**
  - **Text:** When configured with codeBlockGroupTransmission in PUSCH-ServingCellConfig on a serving cell in a PUCCH group, the UE does not expect to be configured with ScheduledCell-ListDCI-0-3 on any serving cell within that PUCCH group.
  - **support_label:** `entailed`
  - **source_clause_id:** `6.1.5`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-037"]`
  - **attributes:** `entity="UE"`, `parameter="ScheduledCell-ListDCI-0-3 configuration"`, `value=null`, `unit=null`, `condition="configured with codeBlockGroupTransmission in PUSCH-ServingCellConfig within PUCCH group"`, `modality="does not expect"`

#### Current annotation labels

- **category:** `normative_modality`
- **secondary_tags:** `["conditional", "release_version_sensitive"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `calibration`
- **source_group:** `ts38.214_cl6.1.5`
- **source_specs:** `["38.214"]`
- **relevant_releases:** `["Rel-18"]`
- **gold_clause_ids:** `["6.1.5"]`
- **version_difference:** `false`
- **version_difference_notes:** "Rel-18-only CBG PUSCH vs DCI 0_3 multi-cell scheduling mutual exclusion."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `If a UE is configured to transmit code block group (CBG) based transmissions by receiving the higher layer parameter codeBlockGroupTransmission in PUSCH-ServingCellConfig on a serving cell in a PUCCH group, the UE does not expect to be configured with higher layer parameter ScheduledCell-ListDCI-0-3 on any serving cell within the PUCCH group.`
- **notes:** "Batch30 item 7/30 (calibration, Rel-18-only)."

### 2. Original corpus evidence

- **Original specification filename:** `existing_application/data/ts_38_214_rel18.txt` (lines `2744-2757`)
- **Specification number, exact version, and release:** `TS 38.214` | `3GPP TS 38.214 V18.11.0 (2026-09)` | `Rel-18`
- **Clause number and heading:** `6.1.5 Code block group based PUSCH transmission`

**Complete verbatim supporting passage:**

```text
6.1.5	Code block group based PUSCH transmission
If a UE is configured to transmit code block group (CBG) based transmissions by receiving the higher layer parameter codeBlockGroupTransmission in PUSCH-ServingCellConfig on a serving cell in a PUCCH group, the UE does not expect to be configured with higher layer parameter ScheduledCell-ListDCI-0-3 on any serving cell within the PUCCH group.
6.1.5.1	UE procedure for grouping of code blocks to code block groups
If a UE is configured to transmit code block group (CBG) based transmissions by receiving the higher layer parameter codeBlockGroupTransmission in PUSCH-ServingCellConfig, the UE shall determine the number of CBGs for a transport block transmission as
,
where N is the maximum number of CBGs per transport block as configured by maxCodeBlockGroupsPerTransportBlock in PUSCH-ServingCellConfig, and C is the number of code blocks in the transport block according to the procedure defined in Clause 6.2.3 of [5, TS 38.212].
Define , , and .
If , CBG m, , consists of code blocks with indices . CBG m, , consists of code blocks with indices .
6.1.5.2	UE procedure for transmitting code block group based transmissions
If a UE is configured to transmit code block group-based transmissions by receiving the higher layer parameter codeBlockGroupTransmission in PUSCH-ServingCellConfig,
-	The 'CBG transmission information' (CBGTI) field of DCI format 0_1 is of length  bits if maxRank or maxMIMO-Layers is larger than 4, and  bits otherwise.  If maxRank or maxMIMO-Layers is larger than 4, the CBGTI field bits are mapped such that the first set of bits starting from the MSB corresponds to the first TB while the second set of  bits corresponds to a second TB, if scheduled. The first M bits of each set of  bits in the CBGTI field have an in-order one-to-one mapping with the M CBGs of the TB, with the MSB mapped to CBG#0.
-	For an initial transmission of a TB as indicated by the 'New Data Indicator' field of the scheduling DCI, the UE may expect that the CBGTI field indicates all the CBGs of the TB are to be transmitted, and the UE shall include all the code block groups of the TB.
-	For a retransmission of a TB as indicated by the 'New Data Indicator' field of the scheduling DCI, the UE shall include only the CBGs indicated by the CBGTI field of the scheduling DCI.
A bit value of '0' in the CBGTI field indicates that the corresponding CBG is not to be transmitted and '1' indicates that it is to be transmitted. The order of CBGTI field bits is such that the CBGs are mapped in order from CBG#0 onwards starting from the MSB.
```

### Blank annotation template for `Q-037`

```yaml
question_id: Q-037
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact contiguous anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... as needed
  - claim_id: "Q-037_C1"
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

## Q-038

### 1. Benchmark question

- **Question ID:** `Q-038`
- **Exact question:** According to 3GPP TS 38.322 Release 17 clause 5.2.3.1.1, what transmission priority order and transmitting window prohibition govern the transmitting side of an AM RLC entity?
- **Draft expected answer:** The transmitting side of an AM RLC entity shall prioritize RLC control PDUs over AMD PDUs, and prioritize AMD PDUs containing previously transmitted RLC SDUs or segments over not previously transmitted ones. Furthermore, it shall not submit to lower layer any AMD PDU whose SN falls outside the transmitting window (TX_Next_Ack <= SN < TX_Next_Ack + AM_Window_Size).

#### Draft atomic claims and structured attributes

- **`Q-038_C1`**
  - **Text:** The transmitting side of an AM RLC entity shall prioritize RLC control PDUs over AMD PDUs, and previously transmitted RLC SDUs or segments over new ones.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.2.3.1.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-038"]`
  - **attributes:** `entity="transmitting side of AM RLC entity"`, `parameter="PDU transmission prioritization"`, `value="control PDUs > retx AMD PDUs > new AMD PDUs"`, `unit=null`, `condition=null`, `modality="shall"`
- **`Q-038_C2`**
  - **Text:** The transmitting side of an AM RLC entity shall not submit to lower layer any AMD PDU whose SN falls outside the transmitting window TX_Next_Ack <= SN < TX_Next_Ack + AM_Window_Size.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.2.3.1.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-038"]`
  - **attributes:** `entity="transmitting side of AM RLC entity"`, `parameter="AMD PDU submission"`, `value=null`, `unit=null`, `condition="SN outside [TX_Next_Ack, TX_Next_Ack + AM_Window_Size)"`, `modality="shall not"`

#### Current annotation labels

- **category:** `normative_modality`
- **secondary_tags:** `["conditional", "entity"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `calibration`
- **source_group:** `ts38.322_cl5.2.3.1.1`
- **source_specs:** `["38.322"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["5.2.3.1.1"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `The transmitting side of an AM RLC entity shall prioritize transmission of RLC control PDUs over AMD PDUs. The transmitting side of an AM RLC entity shall prioritize transmission of AMD PDUs containing previously transmitted RLC SDUs or RLC SDU segments over transmission of AMD PDUs containing not previously transmitted RLC SDUs or RLC SDU segments... The transmitting side of an AM RLC entity shall not submit to lower layer any AMD PDU whose SN falls outside of the transmitting window.`
- **notes:** "Batch30 item 8/30 (calibration)."

### 2. Original corpus evidence

- **Original specification filename:** `existing_application/data/ts_38_322_rel17.txt` (lines `376-391`)
- **Specification number, exact version, and release:** `TS 38.322` | `3GPP TS 38.322 V17.4.0 (2024-03)` | `Rel-17`
- **Clause number and heading:** `5.2.3.1.1 General`

**Complete verbatim supporting passage:**

```text
5.2.3.1.1	General
The transmitting side of an AM RLC entity shall prioritize transmission of RLC control PDUs over AMD PDUs. The transmitting side of an AM RLC entity shall prioritize transmission of AMD PDUs containing previously transmitted RLC SDUs or RLC SDU segments over transmission of AMD PDUs containing not previously transmitted RLC SDUs or RLC SDU segments.
The transmitting side of an AM RLC entity shall maintain a transmitting window according to the state variable TX_Next_Ack as follows:
-	a SN falls within the transmitting window if TX_Next_Ack <= SN < TX_Next_Ack + AM_Window_Size;
-	a SN falls outside of the transmitting window otherwise.
The transmitting side of an AM RLC entity shall not submit to lower layer any AMD PDU whose SN falls outside of the transmitting window.
For each RLC SDU received from the upper layer, the AM RLC entity shall:
-	associate a SN with the RLC SDU equal to TX_Next and construct an AMD PDU by setting the SN of the AMD PDU to TX_Next;
-	increment TX_Next by one.
When submitting an AMD PDU that contains a segment of an RLC SDU, to lower layer, the transmitting side of an AM RLC entity shall:
-	set the SN of the AMD PDU to the SN of the corresponding RLC SDU.
The transmitting side of an AM RLC entity can receive a positive acknowledgement (confirmation of successful reception by its peer AM RLC entity) for an RLC SDU by the following:
-	STATUS PDU from its peer AM RLC entity.
When receiving a positive acknowledgement for an RLC SDU with SN = x, the transmitting side of an AM RLC entity shall:
-	send an indication to the upper layers of successful delivery of the RLC SDU;
-	set TX_Next_Ack equal to the SN of the RLC SDU with the smallest SN, whose SN falls within the range TX_Next_Ack <= SN <= TX_Next and for which a positive acknowledgment has not been received yet.
```

### Blank annotation template for `Q-038`

```yaml
question_id: Q-038
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact contiguous anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... as needed
  - claim_id: "Q-038_C1"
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

## Q-039

### 1. Benchmark question

- **Question ID:** `Q-039`
- **Exact question:** Combining 3GPP TS 38.212 Release 18 clause 7.3.1.3.10 and TS 38.213 Release 18 clause 11.5, how are the bit length, MSB/LSB mapping, '0'/'1' bit meanings, SUL carrier applicability, and NES-mode bit configured for DCI format 2_9?
- **Draft expected answer:** DCI format 2_9 (CRC scrambled by cellDTRX-RNTI) uses a 2-bit Cell DTX/DRX indication field when cellDTX-DRX-ConfigType is 'dtxdrx' and cellDTX-DRX-L1activation is configured (first bit/MSB for cell DTX, second bit/LSB for cell DRX), or 1 bit for 'dtx' or 'drx'. A '0' bit indicates deactivation and '1' indicates activation, and for cell DRX on a SUL-configured serving cell the indication applies to both the UL carrier and SUL carrier. Additionally, if nesEvent is configured for the primary cell, a 1-bit NES-mode indication field indicates NES-specific CHO execution condition ('0' disabled, '1' enabled).

#### Draft atomic claims and structured attributes

- **`Q-039_C1`**
  - **Text:** In DCI format 2_9 (CRC scrambled by cellDTRX-RNTI), when cellDTX-DRX-L1activation is configured, the Cell DTX/DRX indication field is 2 bits for dtxdrx (first bit/MSB for cell DTX, second bit/LSB for cell DRX) and 1 bit for dtx or drx only.
  - **support_label:** `entailed`
  - **source_clause_id:** `7.3.1.3.10`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-039_212", "EV-039_213A"]`
  - **attributes:** `entity="DCI format 2_9 Cell DTX/DRX indication"`, `parameter="bit width and bit order"`, `value="2 bits (MSB DTX, LSB DRX) or 1 bit"`, `unit="bits"`, `condition="cellDTX-DRX-L1activation configured"`, `modality=null`
- **`Q-039_C2`**
  - **Text:** A '0' bit in the cell DTX/DRX indication field indicates deactivation and a '1' bit indicates activation, and for a SUL-configured serving cell the cell DRX indication applies to both the UL carrier and the SUL carrier.
  - **support_label:** `entailed`
  - **source_clause_id:** `11.5`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-039_213A"]`
  - **attributes:** `entity="cell DTX/DRX indication field"`, `parameter="activation/deactivation encoding and SUL scope"`, `value="0=deactivate, 1=activate; DRX applies to UL+SUL"`, `unit=null`, `condition="serving cell configured with SUL carrier"`, `modality=null`
- **`Q-039_C3`**
  - **Text:** If nesEvent is configured for the primary cell, DCI format 2_9 includes a 1-bit NES-mode indication field where '0' disables and '1' enables the NES-specific CHO execution condition.
  - **support_label:** `entailed`
  - **source_clause_id:** `11.5`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-039_212", "EV-039_213B"]`
  - **attributes:** `entity="NES-mode indication field"`, `parameter="bit width and encoding"`, `value="1 bit (0=disabled, 1=enabled)"`, `unit="bit"`, `condition="nesEvent configured on PCell"`, `modality=null`

#### Current annotation labels

- **category:** `multi_clause_reasoning`
- **secondary_tags:** `["numeric_parameter", "conditional", "release_version_sensitive"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `calibration`
- **source_group:** `ts38.212_cl7.3.1.3.10_ts38.213_cl11.5`
- **source_specs:** `["38.212", "38.213"]`
- **relevant_releases:** `["Rel-18"]`
- **gold_clause_ids:** `["7.3.1.3.10", "11.5"]`
- **version_difference:** `false`
- **version_difference_notes:** "Rel-18-only Cell DTX/DRX and NES feature spanning TS 38.212 and TS 38.213."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `2 bits... MSB corresponding to cell DTX configuration and the LSB corresponding to cell DRX configuration; 1 bit... if configured to either dtx or drx... | '0' value... indicates deactivation... '1' value... indicates activation... applies to both the UL carrier and the SUL carrier.`
- **notes:** "Batch30 item 9/30 (calibration, Rel-18 cross-spec multi-clause)."

### 2. Original corpus evidence

- **Source 1:** **Original specification filename:** `existing_application/data/ts_38_212_rel18.txt` (lines `3356-3368`)
- **Specification number, exact version, and release:** `TS 38.212` | `ts_38_212_rel18` | `Rel-18`
- **Clause number and heading:** `7.3.1.3.10 Format 2_9`

**Complete verbatim supporting passage:**

```text
7.3.1.3.10	Format 2_9
DCI format 2_9 is used for activating or de-activating the cell DTX and/or DRX configuration of one or multiple serving cells for one or more UEs, and/or for providing NES-mode indication of the primary cell for one or more UEs.
The following information is transmitted by means of the DCI format 2_9 with CRC scrambled by cellDTRX-RNTI:
-	block number 1, block number 2,…, block number N
where the starting position of a block associated with a serving cell is determined by the parameter positionInDCI-cellDTRX provided by higher layers for the UE.
If the UE is configured to monitor DCI 2_9 with CRC scrambled by cellDTRX-RNTI, one or more blocks are configured for the UE by higher layers, with the following fields defined for each block:
-	Cell DTX/DRX indication - number of bits determined by the following:
-	If higher layer parameter cellDTX-DRX-L1activation is configured
-	2 bits as defined in Clause 11.5 of [5, TS38.213] if cellDTX-DRX-ConfigType is configured to dtxdrx for the associated serving cell of the block, with the MSB corresponding to cell DTX configuration and the LSB corresponding to cell DRX configuration;
-	1 bit as defined in Clause 11.5 of [5, TS38.213] if cellDTX-DRX-ConfigType is configured to either dtx or drx for the associated serving cell of the block;
-	0 bit otherwise.
-	NES-mode indication – 1 bit indicating NES-specific CHO execution condition as defined in Clause 11.5 of [5, TS38.213], if the higher layer parameter nesEvent is configured and the associated serving cell of the block is primary cell; 0 bit otherwise.
The size of DCI format 2_9 is indicated by the higher layer parameter sizeDCI-2-9.
```

- **Source 2:** **Original specification filename:** `existing_application/data/ts_38_213_rel18.txt` (lines `3775-3789`)
- **Specification number, exact version, and release:** `TS 38.213` | `3GPP TS 38.213 V18.9.0 (2026-09)` | `Rel-18`
- **Clause number and heading:** `11.5 Adaptation of cell operation`

**Complete verbatim supporting passage:**

```text
11.5	Adaptation of cell operation
A UE configured for operation on a serving cell according to one or both of a cell DTX operation and a cell DRX operation by cellDTRX-DCI-Config for the serving cell [11, TS 38.321], can be additionally provided by dci-Format2-9 a Type3-PDCCH CSS set to monitor PDCCH for detection of DCI format 2_9 as described in clause 10.1 during Active Time [11, TS 38.321], and a location in DCI format 2_9 by positionInDCI-cellDTRX of a cell DTX/DRX indication field for the serving cell and/or a NES-mode indication field for the PCell
-	if the UE is configured with both cell DTX operation and cell DRX operation for the serving cell and if cellDTX-DRX-L1activation is provided, the cell DTX/DRX indication field includes two bits where the first bit indicates the cell DTX operation and the second bit indicates the cell DRX operation
-	if the UE is configured with only one of the cell DTX operation and cell DRX operation for the serving cell and if cellDTX-DRX-L1activation is provided, the cell DTX/DRX indication field includes one bit indicating one of the cell DTX operation and cell DRX operation, respectively, for the serving cell
-	a '0' value for a bit of the cell DTX/DRX indication field indicates deactivation of cell DTX or of cell DRX
-	a '1' value for a bit of the cell DTX/DRX indication field indicates activation of cell DTX or of cell DRX
-	if the serving cell is configured with a SUL carrier, the cell DTX/DRX indication field indication for activation or deactivation of cell DRX applies to both the UL carrier and the SUL carrier
-	if nesEvent is configured, the NES-mode indication field includes one bit indicating NES-specific CHO execution condition, as described in [12, TS 38.331]
-	a '0' value for the NES-mode indication field indicates NES-specific CHO execution condition is disabled
-	a '1' value for the NES-mode indication field, indicates NES-specific CHO execution condition is enabled
A UE does not expect to monitor PDCCH for detection of DCI format 2_9 on more than one serving cells of one cell group.
When a UE not provided with cellSpecificKoffset receives in slot  on the active DL BWP of a first serving cell a PDCCH providing DCI format 2_9 that indicates a change in activation or deactivation of a current cell DTX operation or cell DRX operation for a second serving cell, the UE operates on the second serving cell according to the indicated cell DTX operation or cell DRX operation starting from the first slot on the active DL BWP or on the active UL BWP of the second serving cell, respectively, that does not begin before the beginning of the slot  on the active DL BWP of the first serving cell where  is a number of slots for the SCS of the active DL BWP of the first serving cell in Table 11.5-1.
When a UE provided with cellSpecificKoffset receives in slot  on the active DL BWP of a serving cell a PDCCH providing DCI format 2_9 that indicates a change in activation or deactivation of a current cell DTX operation for the serving cell, the UE operates on the serving cell according to the indicated cell DTX operation starting from the first slot on the active DL BWP that does not begin before the beginning of the slot  on the active DL BWP of the serving cell, where  is a number of slots for the SCS of the active DL BWP of the serving cell in Table 11.5-1.
When a UE provided with cellSpecificKoffset receives in slot  on the active DL BWP of a serving cell a PDCCH providing DCI format 2_9 that indicates a change in activation or deactivation of a current cell DRX operation for the serving cell, the UE operates on the serving cell according to the indicated cell DRX operation starting from slot  on the active UL BWP where  is a number of slots for the SCS of the active DL BWP of the cell in Table 11.5-1,  is the cellSpecificKoffset,  and  are the SCS configurations of the active DL BWP and the active UL BWP of the cell, respectively.
Table 11.5-1: Minimum time gap value
```

### Blank annotation template for `Q-039`

```yaml
question_id: Q-039
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact contiguous anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... as needed
  - claim_id: "Q-039_C1"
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

## Q-040

### 1. Benchmark question

- **Question ID:** `Q-040`
- **Exact question:** In 3GPP TS 38.331 Release 18 clause 5.10.3.2, what are the internal protocol steps and state variables required by TS 37.324 clause 5.1.1 when establishing the SDAP entity for a multicast MRB?
- **Draft expected answer:** Insufficient evidence in the indexed corpus: TS 38.331 clause 5.10.3.2 states that the UE establishes an SDAP entity 'as specified in TS 37.324 [24] clause 5.1.1', but TS 37.324 is outside the indexed corpus.

#### Draft atomic claims and structured attributes

- **`Q-040_C1`**
  - **Text:** TS 38.331 Release 18 clause 5.10.3.2 delegates SDAP entity establishment steps to TS 37.324 clause 5.1.1, which is not included in the indexed corpus.
  - **support_label:** `not_stated`
  - **source_clause_id:** `5.10.3.2`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-040"]`
  - **attributes:** `entity="SDAP entity"`, `parameter="SDAP establishment procedure"`, `value=null`, `unit=null`, `condition="delegated to external TS 37.324 clause 5.1.1"`, `modality="shall"`

#### Current annotation labels

- **category:** `insufficient_evidence`
- **secondary_tags:** `["cross_spec_external_reference", "release_version_sensitive"]`
- **evidence_sufficiency:** `insufficient`
- **expected_behavior:** `abstain`
- **split:** `calibration`
- **source_group:** `ts38.331_cl5.10.3.2`
- **source_specs:** `["38.331"]`
- **relevant_releases:** `["Rel-18"]`
- **gold_clause_ids:** `["5.10.3.2"]`
- **version_difference:** `false`
- **version_difference_notes:** "Rel-18-only clause referencing external TS 37.324."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `2> establish an SDAP entity as specified in TS 37.324 [24] clause 5.1.1;`
- **notes:** "Batch30 item 10/30 (calibration, Rel-18 external cross-reference)."

### 2. Original corpus evidence

- **Original specification filename:** `existing_application/data/ts_38_331_rel18.txt` (lines `12455-12463`)
- **Specification number, exact version, and release:** `TS 38.331` | `3GPP TS 38.331 V18.12.0 (2026-12)` | `Rel-18`
- **Clause number and heading:** `5.10.3.2 Multicast MRB establishment`

**Complete verbatim supporting passage:**

```text
5.10.3.2	Multicast MRB establishment
Upon establishment of a multicast MRB, the UE shall:
1>	establish a PDCP entity and an RLC entity in accordance with mrb-ListMulticast for this multicast MRB included in the MBSMulticastConfiguration message;
1>	configure the MAC layer in accordance with the mtch-SchedulingInfo (if included);
1>	configure the physical layer in accordance with the mbs-SessionInfoListMulticast, searchSpaceMulticastMTCH, and pdsch-ConfigMTCH, applicable for the multicast MRB;
1>	if an SDAP entity with the received mbs-SessionId does not exist:
2>	establish an SDAP entity as specified in TS 37.324 [24] clause 5.1.1;
2>	indicate the establishment of the user plane resources for the mbs-SessionId to upper layers;
1>	receive DL-SCH for the established multicast MRB using g-RNTI (if not indicated to stop monitoring this G-RNTI) and mtch-SchedulingInfo (if included) in this message for this MBS multicast service.
```

### Blank annotation template for `Q-040`

```yaml
question_id: Q-040
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""  # leave blank if unchanged
corrected_expected_answer: ""  # leave blank if unchanged
category: ""  # direct_factual | numeric_parameter | entity_relationship | conditional_requirement | normative_modality | multi_clause_reasoning | insufficient_evidence | contradictory_evidence
secondary_tags: []
evidence_sufficiency: ""  # sufficient | partial | insufficient | contradictory | ambiguous
expected_behavior: ""  # answer | partial_answer | abstain
version_difference: null  # true | false
version_difference_notes: ""
verified_quote: ""  # exact contiguous anchor quote from Original Corpus Evidence
gold_claims:  # Repeat claim block for _C2, _C3, ... as needed
  - claim_id: "Q-040_C1"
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
