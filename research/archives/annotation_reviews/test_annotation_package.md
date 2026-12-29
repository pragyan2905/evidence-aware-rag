# Held-Out Test Benchmark Manual Review Package (`30` Test Questions)

> **Review Rule:** All `30` held-out test items below (`Q-021`–`Q-030`, `Q-041`–`Q-060`) are currently `draft_unverified`. Verifier predictions and generated answers are strictly excluded. Sections labeled **Benchmark Question** contain AI-drafted annotations for human review; Sections labeled **Original Corpus Evidence** contain verbatim source passages from the indexed 3GPP corpus.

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

## Q-021

### 1. Benchmark question

- **Question ID:** `Q-021`
- **Exact question:** According to 3GPP TS 38.331 Release 17 clause 5.2.2.1, which RRC states does the System Information (SI) acquisition procedure apply to, and which SIB must an MBS-broadcast-capable UE receiving or interested in MBS broadcast services maintain regardless of RRC state?
- **Draft expected answer:** The SI acquisition procedure applies to UEs in RRC_IDLE, RRC_INACTIVE, and RRC_CONNECTED. A UE capable of MBS broadcast that is receiving or interested to receive MBS broadcast service(s) via a broadcast MRB shall ensure having a valid version of SIB20 regardless of its RRC state.

#### Draft atomic claims and structured attributes

- **`Q-021_C1`**
  - **Text:** The System Information acquisition procedure applies to UEs in RRC_IDLE, RRC_INACTIVE, and RRC_CONNECTED.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.2.2.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-021"]`
  - **attributes:** `entity="UE"`, `parameter="SI acquisition applicable RRC states"`, `value="RRC_IDLE, RRC_INACTIVE, RRC_CONNECTED"`, `unit=null`, `condition=null`, `modality=null`
- **`Q-021_C2`**
  - **Text:** A UE capable of MBS broadcast that is receiving or interested to receive MBS broadcast service(s) via a broadcast MRB shall ensure having a valid version of SIB20 regardless of RRC state.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.2.2.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-021"]`
  - **attributes:** `entity="UE capable of MBS broadcast"`, `parameter="required SIB"`, `value="SIB20"`, `unit=null`, `condition="receiving or interested in MBS broadcast via broadcast MRB, regardless of RRC state"`, `modality="shall"`

#### Current annotation labels

- **category:** `direct_factual`
- **secondary_tags:** `["normative", "conditional"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `test`
- **source_group:** `ts38.331_cl5.2.2.1`
- **source_specs:** `["38.331"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["5.2.2.1"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `The procedure applies to UEs in RRC_IDLE, in RRC_INACTIVE and in RRC_CONNECTED... The UE capable of MBS broadcast which is receiving or interested to receive MBS broadcast service(s) via a broadcast MRB shall ensure having a valid version of SIB20, regardless of the RRC state the UE is in.`
- **notes:** "Batch20 item 11/20 (test)."

### 2. Original corpus evidence

- **`EV-021`** | `TS 38.331` | `Rel-17` | clause `5.2.2.1` | chunk `54ef099f-24ed-541f-95fa-a32199f166cb`

```text
[5.2.2 System information acquisition]


Figure 5.2.2.1-1: System information acquisition
The UE applies the SI acquisition procedure to acquire the AS, NAS- and positioning assistance data information. The procedure applies to UEs in RRC_IDLE, in RRC_INACTIVE and in RRC_CONNECTED.
The UE in RRC_IDLE and RRC_INACTIVE shall ensure having a valid version of (at least) the MIB, SIB1 through SIB4, SIB5 (if the UE supports E-UTRA), SIB11 (if the UE is configured for idle/inactive measurements), SIB12 (if UE is capable of NR sidelink communication/discovery and is configured by upper layers to receive or transmit NR sidelink communication/discovery), and SIB13, SIB14 (if UE is capable of V2X sidelink communication and is configured by upper layers to receive or transmit V2X sidelink communication), SIB15 (if UE is configured by upper layers to report disaster roaming related information), SIB16 (if the UE is capable of slice-based cell reselection and the UE receives NSAG information for cell reselection from upper layer), SIB17 (if the UE is using TRS resources for power saving in RRC_IDLE and RRC_INACTIVE) and SIB19 (if UE is accessing NR via NTN access).
The UE capable of MBS broadcast which is receiving or interested to receive MBS broadcast service(s) via a broadcast MRB shall ensure having a valid version of SIB20, regardless of the RRC state the UE is in.
The UE shall ensure having a valid version of the posSIB requested by upper layers.
```

### Blank annotation template for `Q-021`

```yaml
question_id: Q-021
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "direct_factual"
secondary_tags: ["normative", "conditional"]
evidence_sufficiency: "sufficient"
expected_behavior: "answer"
version_difference: false
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-021_C1"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.2.2.1"
    release_version: "Rel-17"
    evidence_ids: ["EV-021"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-021_C2"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.2.2.1"
    release_version: "Rel-17"
    evidence_ids: ["EV-021"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-022

### 1. Benchmark question

- **Question ID:** `Q-022`
- **Exact question:** In 3GPP TS 38.212 Release 17 clause 7.3.1.1.1 for DCI format 0_0 (CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI), what are the fixed bit widths of Identifier for DCI formats, Time domain resource assignment, Modulation and coding scheme, Redundancy version, and HARQ process number?
- **Draft expected answer:** In DCI format 0_0: Identifier for DCI formats is 1 bit (always set to 0), Time domain resource assignment is 4 bits, Modulation and coding scheme is 5 bits, Redundancy version is 2 bits, and HARQ process number is 4 bits.

#### Draft atomic claims and structured attributes

- **`Q-022_C1`**
  - **Text:** In DCI format 0_0, the Identifier for DCI formats field is 1 bit and is always set to 0.
  - **support_label:** `entailed`
  - **source_clause_id:** `7.3.1.1.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-022_A"]`
  - **attributes:** `entity="DCI format 0_0"`, `parameter="Identifier for DCI formats"`, `value=1`, `unit="bit"`, `condition="CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI"`, `modality=null`
- **`Q-022_C2`**
  - **Text:** In DCI format 0_0, Time domain resource assignment is 4 bits and Modulation and coding scheme is 5 bits.
  - **support_label:** `entailed`
  - **source_clause_id:** `7.3.1.1.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-022_B"]`
  - **attributes:** `entity="DCI format 0_0"`, `parameter="TDRA and MCS bit widths"`, `value="4 and 5"`, `unit="bits"`, `condition="CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI"`, `modality=null`
- **`Q-022_C3`**
  - **Text:** In DCI format 0_0, Redundancy version is 2 bits and HARQ process number is 4 bits.
  - **support_label:** `entailed`
  - **source_clause_id:** `7.3.1.1.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-022_B"]`
  - **attributes:** `entity="DCI format 0_0"`, `parameter="RV and HARQ process number bit widths"`, `value="2 and 4"`, `unit="bits"`, `condition="CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI"`, `modality=null`

#### Current annotation labels

- **category:** `numeric_parameter`
- **secondary_tags:** `["entity"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `test`
- **source_group:** `ts38.212_cl7.3.1.1.1`
- **source_specs:** `["38.212"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["7.3.1.1.1"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `Identifier for DCI formats – 1 bit; The value of this bit field is always set to 0... Time domain resource assignment – 4 bits... Modulation and coding scheme – 5 bits... Redundancy version – 2 bits... HARQ process number – 4 bits`
- **notes:** "Batch20 item 12/20 (test)."

### 2. Original corpus evidence

- **`EV-022_A`** | `TS 38.212` | `Rel-17` | clause `7.3.1.1.1` | chunk `7bfea98c-60f6-5480-82bd-d3886ea40824`

```text
[7.3.1.1 DCI formats for scheduling of PUSCH]

DCI format 0_0 is used for the scheduling of PUSCH in one cell.
The following information is transmitted by means of the DCI format 0_0 with CRC scrambled by C-RNTI or CS-RNTI or MCS-C-RNTI:
-	Identifier for DCI formats – 1 bit
-	The value of this bit field is always set to 0, indicating an UL DCI format
-	Frequency domain resource assignment – number of bits determined by the following:
-	 bits if neither of the higher layer parameters useInterlacePUCCH-PUSCH in BWP-UplinkCommon and useInterlacePUCCH-PUSCH in BWP-UplinkDedicated is configured, where  is defined in clause 7.3.1.0
-	For PUSCH hopping with resource allocation type 1:
-	 MSB bits are used to indicate the frequency offset according to Clause 6.3 of [6, TS 38.214], where  if the higher layer parameter frequencyHoppingOffsetLists contains two offset values and  if the higher layer parameter frequencyHoppingOffsetLists contains four offset values
-	 bits provide the frequency domain resource allocation according to Clause 6.1.2.2.2 of [6, TS 38.214]
-	For non-PUSCH hopping with resource allocation type 1:
-	 bits provide the frequency domain resource allocation according to Clause 6.1.2.2.2 of [6, TS 38.214]
-	If any of the higher layer parameters useInterlacePUCCH-PUSCH in BWP-UplinkCommon and useInterlacePUCCH-PUSCH in BWP-UplinkDedicated is configured
-	5+Y bits provide the frequency domain resource allocation according to Clause 6.1.2.2.3 of [6, TS 38.214] if the subcarrier spacing for the active UL bandwidth part is 30 kHz.
```

- **`EV-022_B`** | `TS 38.212` | `Rel-17` | clause `7.3.1.1.1` | chunk `f018d77e-ebe9-5652-a66b-ff58fef3baa1`

```text
-	6+Y bits provide the frequency domain resource allocation according to Clause 6.1.2.2.3 of [6, TS 38.214] if the subcarrier spacing for the active UL bandwidth part is 15 kHz.
If the DCI format 0_0 is monitored in a UE-specific search space, the value of Y is determined by  where  is the number of RB sets contained in the active UL BWP as defined in clause 7 of [6, TS38.214]. If the DCI 0_0 is monitored in a common search space Y = 0.
-	Time domain resource assignment – 4 bits as defined in Clause 6.1.2.1 of [6, TS 38.214]
-	Frequency hopping flag – 1 bit according to Table 7.3.1.1.1-3, as defined in Clause 6.3 of [6, TS 38.214]
-	Modulation and coding scheme – 5 bits as defined in Clause 6.1.4.1 of [6, TS 38.214]
-	New data indicator – 1 bit
-	Redundancy version – 2 bits as defined in Table 7.3.1.1.1-2
-	HARQ process number – 4 bits
-	TPC command for scheduled PUSCH – 2 bits as defined in Clause 7.1.1 of [5, TS 38.213]
-	ChannelAccess-CPext – 2 bits indicating combinations of channel access type and CP extension as defined in Table 7.3.1.1.1-4, or Table 7.3.1.1.1-4A if channelAccessMode-r16 = "semiStatic" is provided, for operation in a cell with shared spectrum channel access in frequency range 1; 2 bits indicating channel access type as defined in Table 7.3.1.1.1-4B if ChannelAccessMode2-r17 is provided for operation in a cell in frequency range 2-2; 0 bit otherwise.
-	Padding bits, if required.
```

### Blank annotation template for `Q-022`

```yaml
question_id: Q-022
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "numeric_parameter"
secondary_tags: ["entity"]
evidence_sufficiency: "sufficient"
expected_behavior: "answer"
version_difference: false
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-022_C1"
    text: ""
    support_label: "entailed"
    source_clause_id: "7.3.1.1.1"
    release_version: "Rel-17"
    evidence_ids: ["EV-022_A"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-022_C2"
    text: ""
    support_label: "entailed"
    source_clause_id: "7.3.1.1.1"
    release_version: "Rel-17"
    evidence_ids: ["EV-022_B"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-022_C3"
    text: ""
    support_label: "entailed"
    source_clause_id: "7.3.1.1.1"
    release_version: "Rel-17"
    evidence_ids: ["EV-022_B"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-023

### 1. Benchmark question

- **Question ID:** `Q-023`
- **Exact question:** In 3GPP TS 38.321 Release 17 clause 6.1.3.4, how do the fixed octet size and Timing Advance Command field bit length differ between the Timing Advance Command MAC CE and the Absolute Timing Advance Command MAC CE?
- **Draft expected answer:** The Timing Advance Command MAC CE has a fixed size of 1 octet (single octet) with a 6-bit Timing Advance Command field (plus a 2-bit TAG Identity), whereas the Absolute Timing Advance Command MAC CE has a fixed size of 2 octets with a 12-bit Timing Advance Command field (and reserved R bit(s) set to 0).

#### Draft atomic claims and structured attributes

- **`Q-023_C1`**
  - **Text:** The Timing Advance Command MAC CE has a fixed size of 1 octet, containing a 2-bit TAG Identity field and a 6-bit Timing Advance Command field.
  - **support_label:** `entailed`
  - **source_clause_id:** `6.1.3.4`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-023"]`
  - **attributes:** `entity="Timing Advance Command MAC CE"`, `parameter="fixed size / TA command field length"`, `value="1 octet / 6 bits"`, `unit="octets / bits"`, `condition=null`, `modality=null`
- **`Q-023_C2`**
  - **Text:** The Absolute Timing Advance Command MAC CE has a fixed size of 2 octets and a Timing Advance Command field of 12 bits.
  - **support_label:** `entailed`
  - **source_clause_id:** `6.1.3.4`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-023"]`
  - **attributes:** `entity="Absolute Timing Advance Command MAC CE"`, `parameter="fixed size / TA command field length"`, `value="2 octets / 12 bits"`, `unit="octets / bits"`, `condition=null`, `modality=null`

#### Current annotation labels

- **category:** `numeric_parameter`
- **secondary_tags:** `["entity"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `test`
- **source_group:** `ts38.321_cl6.1.3.4`
- **source_specs:** `["38.321"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["6.1.3.4"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `The Timing Advance Command MAC CE... consists of a single octet... TAG Identity... length of the field is 2 bits; Timing Advance Command... length of the field is 6 bits. | The Absolute Timing Advance Command MAC CE... consists of two octets... Timing Advance Command... size of the field is 12 bits;`
- **notes:** "Batch20 item 13/20 (test)."

### 2. Original corpus evidence

- **`EV-023`** | `TS 38.321` | `Rel-17` | clause `6.1.3.4` | chunk `4b165f39-005f-5111-8b1d-98ff33c82d70`

```text
The Timing Advance Command MAC CE is identified by MAC subheader with LCID as specified in Table 6.2.1-1.
It has a fixed size and consists of a single octet defined as follows (Figure 6.1.3.4-1):
-	TAG Identity (TAG ID): This field indicates the TAG Identity of the addressed TAG. The TAG containing the SpCell has the TAG Identity 0. The length of the field is 2 bits;
-	Timing Advance Command: This field indicates the index value TA (0, 1, 2… 63) used to control the amount of timing adjustment that MAC entity has to apply (as specified in TS 38.213 [6]). The length of the field is 6 bits.
Figure 6.1.3.4-1: Timing Advance Command MAC CE
6.1.3.4a	Absolute Timing Advance Command MAC CE
The Absolute Timing Advance Command MAC CE is identified by MAC subheader with eLCID as specified in Table 6.2.1-1b.
It has a fixed size and consists of two octets defined as follows (Figure 6.1.3.4a-1):
-	Timing Advance Command: This field indicates the index value TA used to control the amount of timing adjustment that the MAC entity has to apply in TS 38.213 [6]. The size of the field is 12 bits;
-	R: Reserved bit, set to 0.
Figure 6.1.3.4a-1: Absolute Timing Advance Command MAC CE
```

### Blank annotation template for `Q-023`

```yaml
question_id: Q-023
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "numeric_parameter"
secondary_tags: ["entity"]
evidence_sufficiency: "sufficient"
expected_behavior: "answer"
version_difference: false
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-023_C1"
    text: ""
    support_label: "entailed"
    source_clause_id: "6.1.3.4"
    release_version: "Rel-17"
    evidence_ids: ["EV-023"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-023_C2"
    text: ""
    support_label: "entailed"
    source_clause_id: "6.1.3.4"
    release_version: "Rel-17"
    evidence_ids: ["EV-023"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-024

### 1. Benchmark question

- **Question ID:** `Q-024`
- **Exact question:** In 3GPP TS 38.323 Release 17 clause 7.3, which PDCP entity maintains discardTimer versus t-Reordering, and under what condition is t-Reordering determined by UE implementation rather than upper-layer RRC configuration?
- **Draft expected answer:** The transmitting PDCP entity maintains discardTimer (configured only for DRBs by upper layers TS 38.331), while the receiving PDCP entity maintains t-Reordering. The duration of t-Reordering is configured by TS 38.331 except for NR sidelink communication or sidelink SRB4, for which t-Reordering is determined by the UE implementation.

#### Draft atomic claims and structured attributes

- **`Q-024_C1`**
  - **Text:** The transmitting PDCP entity shall maintain discardTimer, which is configured only for DRBs by upper layers (TS 38.331).
  - **support_label:** `entailed`
  - **source_clause_id:** `7.3`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-024"]`
  - **attributes:** `entity="transmitting PDCP entity"`, `parameter="discardTimer"`, `value=null`, `unit=null`, `condition="configured only for DRBs by TS 38.331"`, `modality="shall"`
- **`Q-024_C2`**
  - **Text:** The receiving PDCP entity shall maintain t-Reordering, whose duration is configured by TS 38.331 except for NR sidelink communication or sidelink SRB4 where it is determined by UE implementation.
  - **support_label:** `entailed`
  - **source_clause_id:** `7.3`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-024"]`
  - **attributes:** `entity="receiving PDCP entity"`, `parameter="t-Reordering"`, `value="UE implementation"`, `unit=null`, `condition="for NR sidelink communication or sidelink SRB4"`, `modality="shall"`

#### Current annotation labels

- **category:** `entity_relationship`
- **secondary_tags:** `["conditional", "normative"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `test`
- **source_group:** `ts38.323_cl7.3`
- **source_specs:** `["38.323"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["7.3"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `The transmitting PDCP entity shall maintain the following timers: a) discardTimer This timer is configured only for DRBs... The receiving PDCP entity shall maintain the following timers: b) t-Reordering The duration of the timer is configured by upper layers TS 38.331 [3], except for the case of NR sidelink communication or sidelink SRB4. For NR sidelink communication or sidelink SRB4, the t-Reordering timer is determined by the UE implementation.`
- **notes:** "Batch20 item 14/20 (test)."

### 2. Original corpus evidence

- **`EV-024`** | `TS 38.323` | `Rel-17` | clause `7.3` | chunk `0feee280-1875-538f-b5c9-c8c7d9878d8e`

```text
The transmitting PDCP entity shall maintain the following timers:
a) discardTimer
This timer is configured only for DRBs. The duration of the timer is configured by upper layers TS 38.331 [3]. In the transmitter, a new timer is started upon reception of an SDU from upper layer.
The receiving PDCP entity shall maintain the following timers:
b) t-Reordering
The duration of the timer is configured by upper layers TS 38.331 [3], except for the case of NR sidelink communication or sidelink SRB4. For NR sidelink communication or sidelink SRB4, the t-Reordering timer is determined by the UE implementation. This timer is used to detect loss of PDCP Data PDUs as specified in clause 5.2.2. If t-Reordering is running, t-Reordering shall not be started additionally, i.e. only one t-Reordering per receiving PDCP entity is running at a given time.
Annex A (normative):
Ethernet Header Compression (EHC) protocol
A.1	EHC principle
The Ethernet header compression (EHC) protocol compresses Ethernet header as shown in Figure A.1-1 [15]. The fields that are compressed (i.e. removed from the Ethernet header) by the EHC protocol are: DESTINATION ADDRESS, SOURCE ADDRESS, 802.1Q TAG, and LENGTH/TYPE. The fields PREAMBLE, SFD, and FCS are not transmitted in 3GPP system, and thus not considered in EHC protocol. There may be more than one 802.1Q TAG fields in the Ethernet header, and all are compressed by the EHC protocol. The padding (PAD) is not compressed by the EHC protocol.
Figure A.1-1: Ethernet packet format [15]
```

### Blank annotation template for `Q-024`

```yaml
question_id: Q-024
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "entity_relationship"
secondary_tags: ["conditional", "normative"]
evidence_sufficiency: "sufficient"
expected_behavior: "answer"
version_difference: false
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-024_C1"
    text: ""
    support_label: "entailed"
    source_clause_id: "7.3"
    release_version: "Rel-17"
    evidence_ids: ["EV-024"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-024_C2"
    text: ""
    support_label: "entailed"
    source_clause_id: "7.3"
    release_version: "Rel-17"
    evidence_ids: ["EV-024"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-025

### 1. Benchmark question

- **Question ID:** `Q-025`
- **Exact question:** Under 3GPP TS 38.323 Release 17 clause 5.11.2, what are the three conditions under which a transmitting PDCP entity configured with pdcp-Duplication shall indicate to associated RLC entities to discard duplicated PDCP Data PDUs?
- **Draft expected answer:** For a PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall: (1) if successful delivery of a PDCP Data PDU is confirmed by one associated AM RLC entity, indicate to the other AM RLC entities to discard that duplicated PDCP Data PDU; (2) if deactivation of PDCP duplication is indicated for the DRB, indicate to RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs; (3) if deactivation of PDCP duplication is indicated for at least one associated RLC entity, indicate to the deactivated RLC entities to discard all duplicated PDCP Data PDUs.

#### Draft atomic claims and structured attributes

- **`Q-025_C1`**
  - **Text:** If successful delivery of a PDCP Data PDU is confirmed by one associated AM RLC entity, the transmitting PDCP entity shall indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.11.2`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-025"]`
  - **attributes:** `entity="transmitting PDCP entity"`, `parameter="duplicate PDCP Data PDU discard"`, `value=null`, `unit=null`, `condition="successful delivery confirmed by one AM RLC entity"`, `modality="shall"`
- **`Q-025_C2`**
  - **Text:** If deactivation of PDCP duplication is indicated for the DRB, the transmitting PDCP entity shall indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.11.2`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-025"]`
  - **attributes:** `entity="transmitting PDCP entity"`, `parameter="duplicate PDCP Data PDUs discard (non-primary RLC)"`, `value=null`, `unit=null`, `condition="deactivation of PDCP duplication indicated for the DRB"`, `modality="shall"`
- **`Q-025_C3`**
  - **Text:** If deactivation of PDCP duplication is indicated for at least one associated RLC entity, the transmitting PDCP entity shall indicate to the deactivated RLC entities to discard all duplicated PDCP Data PDUs.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.11.2`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-025"]`
  - **attributes:** `entity="transmitting PDCP entity"`, `parameter="duplicate PDCP Data PDUs discard (deactivated RLC)"`, `value=null`, `unit=null`, `condition="deactivation of PDCP duplication indicated for >=1 associated RLC entity"`, `modality="shall"`

#### Current annotation labels

- **category:** `conditional_requirement`
- **secondary_tags:** `["normative", "entity"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `test`
- **source_group:** `ts38.323_cl5.11.2`
- **source_specs:** `["38.323"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["5.11.2"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall: - if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities: - indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU; - if the deactivation of PDCP duplication is indicated for the DRB: - indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs; - if the deactivation of PDCP duplication is indicated for at least one associated RLC entities: - indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.`
- **notes:** "Batch20 item 15/20 (test)."

### 2. Original corpus evidence

- **`EV-025`** | `TS 38.323` | `Rel-17` | clause `5.11.2` | chunk `2c1a0d91-f3ce-555a-8a2d-65c3004e436a`

```text
For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
-	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
-	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
-	if the deactivation of PDCP duplication is indicated for the DRB:
-	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
-	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
-	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
```

### Blank annotation template for `Q-025`

```yaml
question_id: Q-025
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "conditional_requirement"
secondary_tags: ["normative", "entity"]
evidence_sufficiency: "sufficient"
expected_behavior: "answer"
version_difference: false
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-025_C1"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.11.2"
    release_version: "Rel-17"
    evidence_ids: ["EV-025"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-025_C2"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.11.2"
    release_version: "Rel-17"
    evidence_ids: ["EV-025"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-025_C3"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.11.2"
    release_version: "Rel-17"
    evidence_ids: ["EV-025"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-026

### 1. Benchmark question

- **Question ID:** `Q-026`
- **Exact question:** According to 3GPP TS 38.322 Release 17 clause 4.2.1.1.2, what two actions is a transmitting TM RLC entity strictly prohibited from performing when forming TMD PDUs from RLC SDUs?
- **Draft expected answer:** When a transmitting TM RLC entity forms TMD PDUs from RLC SDUs, it shall not segment the RLC SDUs and shall not include any RLC headers in the TMD PDUs.

#### Draft atomic claims and structured attributes

- **`Q-026_C1`**
  - **Text:** When forming TMD PDUs from RLC SDUs, a transmitting TM RLC entity shall not segment the RLC SDUs.
  - **support_label:** `entailed`
  - **source_clause_id:** `4.2.1.1.2`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-026"]`
  - **attributes:** `entity="transmitting TM RLC entity"`, `parameter="RLC SDU segmentation"`, `value=null`, `unit=null`, `condition="forming TMD PDUs from RLC SDUs"`, `modality="shall not"`
- **`Q-026_C2`**
  - **Text:** When forming TMD PDUs from RLC SDUs, a transmitting TM RLC entity shall not include any RLC headers in the TMD PDUs.
  - **support_label:** `entailed`
  - **source_clause_id:** `4.2.1.1.2`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-026"]`
  - **attributes:** `entity="transmitting TM RLC entity"`, `parameter="RLC headers in TMD PDUs"`, `value=null`, `unit=null`, `condition="forming TMD PDUs from RLC SDUs"`, `modality="shall not"`

#### Current annotation labels

- **category:** `normative_modality`
- **secondary_tags:** `["entity"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `test`
- **source_group:** `ts38.322_cl4.2.1.1.2`
- **source_specs:** `["38.322"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["4.2.1.1.2"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `When a transmitting TM RLC entity forms TMD PDUs from RLC SDUs, it shall: - not segment the RLC SDUs; - not include any RLC headers in the TMD PDUs.`
- **notes:** "Batch20 item 16/20 (test)."

### 2. Original corpus evidence

- **`EV-026`** | `TS 38.322` | `Rel-17` | clause `4.2.1.1.2` | chunk `51250d34-2ebe-554a-8e4f-e060841dceea`

```text
When a transmitting TM RLC entity forms TMD PDUs from RLC SDUs, it shall:
-	not segment the RLC SDUs;
-	not include any RLC headers in the TMD PDUs.
```

### Blank annotation template for `Q-026`

```yaml
question_id: Q-026
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "normative_modality"
secondary_tags: ["entity"]
evidence_sufficiency: "sufficient"
expected_behavior: "answer"
version_difference: false
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-026_C1"
    text: ""
    support_label: "entailed"
    source_clause_id: "4.2.1.1.2"
    release_version: "Rel-17"
    evidence_ids: ["EV-026"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-026_C2"
    text: ""
    support_label: "entailed"
    source_clause_id: "4.2.1.1.2"
    release_version: "Rel-17"
    evidence_ids: ["EV-026"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-027

### 1. Benchmark question

- **Question ID:** `Q-027`
- **Exact question:** Combining 3GPP TS 38.331 Release 17 clauses 10.3 and 10.5, how does the UE's generic error handling differ between receiving a field that it does not comprehend at all versus receiving a comprehended field whose value is set to an unknown extension of its value range?
- **Draft expected answer:** Under clause 10.5, if the RRC message includes a field the UE does not comprehend, the UE treats the rest of the message as if that field were absent; however, the NOTE in clause 10.5 explicitly excludes extensions to the value range of a field, delegating them to clause 10.3. Under clause 10.3, if a field has a value the UE does not comprehend, the UE uses the field's defined default value if one exists, else treats the field as absent per its need code if optional, else handles it according to clause 10.4.

#### Draft atomic claims and structured attributes

- **`Q-027_C1`**
  - **Text:** Under TS 38.331 clause 10.5, when receiving an RRC message containing a field it does not comprehend (excluding extensions to a field's value range), the UE shall treat the rest of the message as if the field was absent.
  - **support_label:** `entailed`
  - **source_clause_id:** `10.5`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-027_B"]`
  - **attributes:** `entity="UE"`, `parameter="not comprehended field handling"`, `value=null`, `unit=null`, `condition="RRC message field not comprehended (not value-range extension)"`, `modality="shall"`
- **`Q-027_C2`**
  - **Text:** Under TS 38.331 clause 10.3, when a field has a value the UE does not comprehend, the UE uses its default value if defined, else treats it per its optional need code if optional, else applies clause 10.4.
  - **support_label:** `entailed`
  - **source_clause_id:** `10.3`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-027_A"]`
  - **attributes:** `entity="UE"`, `parameter="not comprehended field value handling"`, `value=null`, `unit=null`, `condition="field value not comprehended (default defined / optional / otherwise)"`, `modality="shall"`

#### Current annotation labels

- **category:** `multi_clause_reasoning`
- **secondary_tags:** `["conditional", "normative"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `test`
- **source_group:** `ts38.331_cl10.3_cl10.5`
- **source_specs:** `["38.331"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["10.3", "10.5"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `10.5: if the message includes a field that the UE does not comprehend: treat the rest of the message as if the field was absent. NOTE: This clause does not apply to the case of an extension to the value range of a field. Such cases are addressed instead by clause 10.3. | 10.3: if the message includes a field that has a value that the UE does not comprehend...`
- **notes:** "Batch20 item 17/20 (test)."

### 2. Original corpus evidence

- **`EV-027_A`** | `TS 38.331` | `Rel-17` | clause `10.3` | chunk `87400257-d3e4-537d-890d-ed287b85c5ba`

```text
The UE shall, when receiving an RRC message or PC5 RRC message on any logical channel:
1>	if the message includes a field that has a value that the UE does not comprehend:
2>	if a default value is defined for this field:
3>	treat the message while using the default value defined for this field;
2>	else if the concerned field is optional:
3>	treat the message as if the field were absent and in accordance with the need code for absence of the concerned field;
2>	else:
3>	treat the message as if the field were absent and in accordance with clause 10.4.
```

- **`EV-027_B`** | `TS 38.331` | `Rel-17` | clause `10.5` | chunk `de465298-0bad-5f17-b8d1-430101882663`

```text
The UE shall, when receiving an RRC message on any logical channel:
1>	if the message includes a field that the UE does not comprehend:
2>	treat the rest of the message as if the field was absent.
NOTE:	This clause does not apply to the case of an extension to the value range of a field. Such cases are addressed instead by the requirements in clause 10.3.
```

### Blank annotation template for `Q-027`

```yaml
question_id: Q-027
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "multi_clause_reasoning"
secondary_tags: ["conditional", "normative"]
evidence_sufficiency: "sufficient"
expected_behavior: "answer"
version_difference: false
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-027_C1"
    text: ""
    support_label: "entailed"
    source_clause_id: "10.5"
    release_version: "Rel-17"
    evidence_ids: ["EV-027_B"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-027_C2"
    text: ""
    support_label: "entailed"
    source_clause_id: "10.3"
    release_version: "Rel-17"
    evidence_ids: ["EV-027_A"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-028

### 1. Benchmark question

- **Question ID:** `Q-028`
- **Exact question:** In 3GPP TS 38.214 Release 17 clause 5.1.7, what restriction applies to configuring ScheduledCell-ListDCI-1-3 alongside PDSCH-CodeBlockGroupTransmission in PDSCH-ServingCellConfig?
- **Draft expected answer:** Insufficient evidence for Release 17: ScheduledCell-ListDCI-1-3 does not exist in TS 38.214 Release 17 (this restriction was introduced in Release 18 clause 5.1.7). The system must abstain for Release 17 rather than leaking the Release 18 rule.

#### Draft atomic claims and structured attributes

- **`Q-028_C1`**
  - **Text:** TS 38.214 Release 17 does not specify ScheduledCell-ListDCI-1-3 or any restriction pairing it with PDSCH-CodeBlockGroupTransmission (that rule is absent in Rel-17 and only appears in Rel-18).
  - **support_label:** `not_stated`
  - **source_clause_id:** `5.1.7.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-028"]`
  - **attributes:** `entity="UE"`, `parameter="ScheduledCell-ListDCI-1-3 with PDSCH-CodeBlockGroupTransmission"`, `value=null`, `unit=null`, `condition="TS 38.214 Release 17"`, `modality=null`

#### Current annotation labels

- **category:** `insufficient_evidence`
- **secondary_tags:** `["release_version_sensitive"]`
- **evidence_sufficiency:** `insufficient`
- **expected_behavior:** `abstain`
- **split:** `test`
- **source_group:** `ts38.214_cl5.1.7_rel17_absent`
- **source_specs:** `["38.214"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["5.1.7.1"]`
- **version_difference:** `true`
- **version_difference_notes:** "ScheduledCell-ListDCI-1-3 is absent in TS 38.214 Rel-17 (0 occurrences) and was introduced in TS 38.214 Rel-18 clause 5.1.7. Asking for the Rel-17 rule tests whether the verifier blocks Rel-18 -> Rel-17 cross-release leakage."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `If a UE is configured to receive code block group (CBG) based transmissions by receiving the higher layer parameter PDSCH-CodeBlockGroupTransmission for PDSCH... (ScheduledCell-ListDCI-1-3 count in ts_38_214_rel17.txt = 0)`
- **notes:** "Batch20 item 18/20 (test). Rel-18-only feature queried against Rel-17."

### 2. Original corpus evidence

- **`EV-028`** | `TS 38.214` | `Rel-17` | clause `5.1.7.1` | chunk `a642b357-2958-5018-873b-e2e29ad24480`

```text
[5.1.7 Code block group based PDSCH transmission]


If a UE is configured to receive code block group (CBG) based transmissions by receiving the higher layer parameter PDSCH-CodeBlockGroupTransmission for PDSCH, the UE shall determine the number of CBGs for a transport block reception as 
	,
where N is the maximum number of CBGs per transport block as configured by maxCodeBlockGroupsPerTransportBlock for PDSCH, and C is the number of code blocks in the transport block according to the procedure defined in Clause 7.2.3 of [5, TS 38.212].
Define , , and .
If , CBG m, , consists of code blocks with indices . CBG m, , consists of code blocks with indices .
```

### Blank annotation template for `Q-028`

```yaml
question_id: Q-028
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "insufficient_evidence"
secondary_tags: ["release_version_sensitive"]
evidence_sufficiency: "insufficient"
expected_behavior: "abstain"
version_difference: true
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-028_C1"
    text: ""
    support_label: "not_stated"
    source_clause_id: "5.1.7.1"
    release_version: "Rel-17"
    evidence_ids: ["EV-028"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-029

### 1. Benchmark question

- **Question ID:** `Q-029`
- **Exact question:** In the SP CSI reporting on PUCCH Activation/Deactivation MAC CE in 3GPP TS 38.321 clause 6.1.3.16, what is the fixed MAC CE size, what are the Serving Cell ID and BWP ID bit lengths, and which CSI report configuration list does Si refer to?
- **Draft expected answer:** Across both Rel-17 and Rel-18, the MAC CE has a fixed size of 16 bits, with a 5-bit Serving Cell ID field and a 2-bit BWP ID field. However, the list indexed by Si differs by release: in Rel-17, Si always indexes configurations within csi-ReportConfigToAddModList (and the bit corresponding to Rel-18's L field is reserved bit R set to 0), whereas in Rel-18 an L field selects between ltm-CSI-ReportConfigToAddModList (L = 1) and csi-ReportConfigToAddModList (L = 0).

#### Draft atomic claims and structured attributes

- **`Q-029_C1`**
  - **Text:** Across Rel-17 and Rel-18 TS 38.321 clause 6.1.3.16, the SP CSI reporting on PUCCH Activation/Deactivation MAC CE has a fixed size of 16 bits, a 5-bit Serving Cell ID field, and a 2-bit BWP ID field.
  - **support_label:** `entailed`
  - **source_clause_id:** `6.1.3.16`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-029_R17", "EV-029_R18A"]`
  - **attributes:** `entity="SP CSI reporting on PUCCH Activation/Deactivation MAC CE"`, `parameter="fixed size / Serving Cell ID / BWP ID"`, `value="16 / 5 / 2"`, `unit="bits"`, `condition=null`, `modality=null`
- **`Q-029_C2`**
  - **Text:** In Rel-17 TS 38.321 clause 6.1.3.16, the Si field indicates activation/deactivation within csi-ReportConfigToAddModList and no L field is defined.
  - **support_label:** `entailed`
  - **source_clause_id:** `6.1.3.16`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-029_R17"]`
  - **attributes:** `entity="Si field"`, `parameter="CSI report configuration list"`, `value="csi-ReportConfigToAddModList"`, `unit=null`, `condition="Rel-17"`, `modality=null`
- **`Q-029_C3`**
  - **Text:** In Rel-18 TS 38.321 clause 6.1.3.16, Si indexes within ltm-CSI-ReportConfigToAddModList if the L field is set to 1, or csi-ReportConfigToAddModList if L is set to 0.
  - **support_label:** `entailed`
  - **source_clause_id:** `6.1.3.16`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-029_R18A", "EV-029_R18B"]`
  - **attributes:** `entity="Si field"`, `parameter="CSI report configuration list (L=1 vs L=0)"`, `value="ltm-CSI-ReportConfigToAddModList (L=1) or csi-ReportConfigToAddModList (L=0)"`, `unit=null`, `condition="Rel-18"`, `modality=null`

#### Current annotation labels

- **category:** `entity_relationship`
- **secondary_tags:** `["release_version_sensitive", "missing_release_qualifier", "numeric_parameter"]`
- **evidence_sufficiency:** `ambiguous`
- **expected_behavior:** `partial_answer`
- **split:** `test`
- **source_group:** `ts38.321_cl6.1.3.16`
- **source_specs:** `["38.321"]`
- **relevant_releases:** `["Rel-17", "Rel-18"]`
- **gold_clause_ids:** `["6.1.3.16"]`
- **version_difference:** `true`
- **version_difference_notes:** "Rel-17 -> Rel-18 enhancement: invariant fixed size (16 bits) and Serving Cell ID (5 bits) / BWP ID (2 bits), while Rel-18 adds the L field for LTM vs standard CSI report lists (and csi-ReportSubConfigToAddModList deactivation rule)."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `Rel-17: It has a fixed size of 16 bits... Serving Cell ID... 5 bits; BWP ID... 2 bits; Si... within csi-ReportConfigToAddModList | Rel-18: ...within ltm-CSI-ReportConfigToAddModList if L field is set to 1, or csi-ReportConfigToAddModList if L field is set to 0`
- **notes:** "Batch20 item 19/20 (test)."

### 2. Original corpus evidence

- **`EV-029_R17`** | `TS 38.321` | `Rel-17` | clause `6.1.3.16` | chunk `47daaa34-45da-5367-881f-38b2765859b8`

```text
The SP CSI reporting on PUCCH Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 16 bits with following fields:
-	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
-	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
-	Si: This field indicates the activation/deactivation status of the Semi-Persistent CSI report configuration within csi-ReportConfigToAddModList, as specified in TS 38.331 [5]. S0 refers to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the lowest CSI-ReportConfigId within the list with type set to semiPersistentOnPUCCH, S1 to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the second lowest CSI-ReportConfigId and so on. If the number of report configurations within the list with type set to semiPersistentOnPUCCH in the indicated BWP is less than i + 1, MAC entity shall ignore the Si field. The Si field is set to 1 to indicate that the corresponding Semi-Persistent CSI report configuration shall be activated. The Si field is set to 0 to indicate that the corresponding Semi-Persistent CSI report configuration i shall be deactivated;
-	R: Reserved bit, set to 0.
Figure 6.1.3.16-1: SP CSI reporting on PUCCH Activation/Deactivation MAC CE
```

- **`EV-029_R18A`** | `TS 38.321` | `Rel-18` | clause `6.1.3.16` | chunk `49b41e22-802e-53b1-bbd7-ed47957199d3`

```text
The SP CSI reporting on PUCCH Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 16 bits with following fields:
-	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
-	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
-	L: This field indciates whether the MAC CE applies to SP CSI reporting on PUCCH Activation/Deactivation for LTM or not. If ltm-CSI-ReportConfigToAddModList is not configured, R field is present instead (i.e. set to 0);
```

- **`EV-029_R18B`** | `TS 38.321` | `Rel-18` | clause `6.1.3.16` | chunk `cb4513d7-8245-59d9-adef-1daf39954224`

```text
-	Si: This field indicates the activation/deactivation status of the Semi-Persistent CSI report configuration within ltm-CSI-ReportConfigToAddModList if L field is set to 1, or csi-ReportConfigToAddModList if L field is set to 0, as specified in TS 38.331 [5]. S0 refers to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the lowest CSI-ReportConfigId or LTM-CSI-ReportConfigId within the list with type set to semiPersistentOnPUCCH, S1 to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the second lowest CSI-ReportConfigId or LTM-CSI-ReportConfigId and so on. If the number of report configurations within the list with type set to semiPersistentOnPUCCH in the indicated BWP is less than i + 1, MAC entity shall ignore the Si field. The Si field is set to 1 to indicate that the corresponding Semi-Persistent CSI report configuration shall be activated. The Si field is set to 0 to indicate that the corresponding Semi-Persistent CSI report configuration i shall be deactivated. If the Semi-Persistent CSI report configuration i is configured with csi-ReportSubConfigToAddModList, the Si field is set to 0 to additionally indicate that all sub-configurations within csi-ReportSubConfigToAddModList shall be deactivated;
-	R: Reserved bit, set to 0.
NOTE:	If a Semi-Persistent CSI report configuration i is configured with csi-ReportSubConfigToAddModList, the corresponding Si field is not set to 1.
Figure 6.1.3.16-1: SP CSI reporting on PUCCH Activation/Deactivation MAC CE
```

### Blank annotation template for `Q-029`

```yaml
question_id: Q-029
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "entity_relationship"
secondary_tags: ["release_version_sensitive", "missing_release_qualifier", "numeric_parameter"]
evidence_sufficiency: "ambiguous"
expected_behavior: "partial_answer"
version_difference: true
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-029_C1"
    text: ""
    support_label: "entailed"
    source_clause_id: "6.1.3.16"
    release_version: "Rel-17"
    evidence_ids: ["EV-029_R17", "EV-029_R18A"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-029_C2"
    text: ""
    support_label: "entailed"
    source_clause_id: "6.1.3.16"
    release_version: "Rel-17"
    evidence_ids: ["EV-029_R17"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-029_C3"
    text: ""
    support_label: "entailed"
    source_clause_id: "6.1.3.16"
    release_version: "Rel-18"
    evidence_ids: ["EV-029_R18A", "EV-029_R18B"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-030

### 1. Benchmark question

- **Question ID:** `Q-030`
- **Exact question:** In 3GPP TS 38.323 Release 17 clause 5.1.4, when upper layers request a PDCP entity suspend, what mandatory actions must the transmitting PDCP entity versus the receiving PDCP entity perform (including the MRB exception)?
- **Draft expected answer:** When upper layers request a PDCP entity suspend: the transmitting PDCP entity shall set TX_NEXT to the initial value and discard all stored PDCP PDUs. The receiving PDCP entity shall stop and reset t-Reordering if running, deliver all stored PDCP SDUs to upper layers in ascending order of associated COUNT values after header decompression, and set RX_NEXT and RX_DELIV to the initial value except for MRB.

#### Draft atomic claims and structured attributes

- **`Q-030_C1`**
  - **Text:** Upon a PDCP entity suspend request, the transmitting PDCP entity shall set TX_NEXT to the initial value and discard all stored PDCP PDUs.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.1.4`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-030"]`
  - **attributes:** `entity="transmitting PDCP entity"`, `parameter="TX_NEXT and stored PDCP PDUs"`, `value="initial value / discard all"`, `unit=null`, `condition="upper layers request PDCP entity suspend"`, `modality="shall"`
- **`Q-030_C2`**
  - **Text:** Upon a PDCP entity suspend request, the receiving PDCP entity shall stop and reset t-Reordering if running, deliver stored PDCP SDUs to upper layers in ascending COUNT order after header decompression, and set RX_NEXT and RX_DELIV to the initial value except for MRB.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.1.4`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-030"]`
  - **attributes:** `entity="receiving PDCP entity"`, `parameter="t-Reordering, stored SDUs, RX_NEXT/RX_DELIV"`, `value=null`, `unit=null`, `condition="upper layers request PDCP entity suspend (except MRB for RX_NEXT/RX_DELIV)"`, `modality="shall"`

#### Current annotation labels

- **category:** `normative_modality`
- **secondary_tags:** `["entity", "conditional"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `test`
- **source_group:** `ts38.323_cl5.1.4`
- **source_specs:** `["38.323"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["5.1.4"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `When upper layers request a PDCP entity suspend, the transmitting PDCP entity shall: - set TX_NEXT to the initial value; - discard all stored PDCP PDUs; When upper layers request a PDCP entity suspend, the receiving PDCP entity shall: - if t-Reordering is running: - stop and reset t-Reordering; - deliver all stored PDCP SDUs to the upper layers in ascending order of associated COUNT values after performing header decompression; - set RX_NEXT and RX_DELIV to the initial value, except for MRB.`
- **notes:** "Batch20 item 20/20 (test)."

### 2. Original corpus evidence

- **`EV-030`** | `TS 38.323` | `Rel-17` | clause `5.1.4` | chunk `98e23ebf-8e0c-5b4a-815f-8b01fb296775`

```text
When upper layers request a PDCP entity suspend, the transmitting PDCP entity shall:
-	set TX_NEXT to the initial value;
-	discard all stored PDCP PDUs;
When upper layers request a PDCP entity suspend, the receiving PDCP entity shall:
-	if t-Reordering is running:
-	stop and reset t-Reordering;
-	deliver all stored PDCP SDUs to the upper layers in ascending order of associated COUNT values after performing header decompression;
-	set RX_NEXT and RX_DELIV to the initial value, except for MRB.
```

### Blank annotation template for `Q-030`

```yaml
question_id: Q-030
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "normative_modality"
secondary_tags: ["entity", "conditional"]
evidence_sufficiency: "sufficient"
expected_behavior: "answer"
version_difference: false
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-030_C1"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.1.4"
    release_version: "Rel-17"
    evidence_ids: ["EV-030"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-030_C2"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.1.4"
    release_version: "Rel-17"
    evidence_ids: ["EV-030"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-041

### 1. Benchmark question

- **Question ID:** `Q-041`
- **Exact question:** In 3GPP TS 38.331 Release 18 clause 5.10.1.1, how is MBSMulticastConfiguration provided for RRC_INACTIVE MBS multicast reception, which SIB provides the configuration to receive multicast MCCH, and when does the UE stop monitoring Multicast MCCH-RNTI?
- **Draft expected answer:** MBSMulticastConfiguration is provided in RRCRelease and on the multicast MCCH logical channel, while the configuration information required to receive multicast MCCH is provided in SIB24. If the UE is notified via MBSMulticastConfiguration to stop monitoring G-RNTI(s) for all joined multicast sessions, it stops monitoring the Multicast MCCH-RNTI for that cell.

#### Draft atomic claims and structured attributes

- **`Q-041_C1`**
  - **Text:** Multicast MCCH information (MBSMulticastConfiguration) is provided in RRCRelease and on the multicast MCCH logical channel, while reception configuration for multicast MCCH is provided in SIB24.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.10.1.1`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-041"]`
  - **attributes:** `entity="MBSMulticastConfiguration / multicast MCCH"`, `parameter="signalling carriers"`, `value="RRCRelease, multicast MCCH, SIB24"`, `unit=null`, `condition="RRC_INACTIVE MBS multicast reception"`, `modality=null`
- **`Q-041_C2`**
  - **Text:** If the UE is notified to stop monitoring the G-RNTI(s) for all joined multicast sessions, it stops monitoring the Multicast MCCH-RNTI for the cell where it received the notification.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.10.1.1`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-041"]`
  - **attributes:** `entity="UE"`, `parameter="Multicast MCCH-RNTI monitoring"`, `value="stops monitoring"`, `unit=null`, `condition="notified to stop monitoring G-RNTI(s) for all joined multicast sessions"`, `modality=null`

#### Current annotation labels

- **category:** `direct_factual`
- **secondary_tags:** `["conditional", "release_version_sensitive"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `test`
- **source_group:** `ts38.331_cl5.10.1.1`
- **source_specs:** `["38.331"]`
- **relevant_releases:** `["Rel-18"]`
- **gold_clause_ids:** `["5.10.1.1"]`
- **version_difference:** `false`
- **version_difference_notes:** "Rel-18-only MBS multicast reception in RRC_INACTIVE."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `The multicast MCCH information (i.e., the MBSMulticastConfiguration message) is provided in RRCRelease and on multicast MCCH logical channel... If the UE is notified to stop monitoring the G-RNTI(s) for all the joined multicast sessions, it stops monitoring the Multicast MCCH-RNTI for the cell where it received the notification... The configuration information required by the UE to receive multicast MCCH is provided in SIB24.`
- **notes:** "Batch30 item 11/30 (test, Rel-18-only)."

### 2. Original corpus evidence

- **`EV-041`** | `TS 38.331` | `Rel-18` | clause `5.10.1.1` | chunk `b30c005a-e342-5319-9608-2ac5e3f06667`

```text
[5.10.1 Introduction]
[5.10 MBS multicast reception in RRC_INACTIVE]

A UE configured to receive MBS multicast service(s) in RRC_INACTIVE that the UE has joined applies MBS multicast procedures described in this clause.
The multicast MCCH information (i.e., the MBSMulticastConfiguration message) is provided in RRCRelease and on multicast MCCH logical channel.
When there is temporarily no data for an active multicast session or when the multicast session is deactivated, the network notifies the UE to stop monitoring the corresponding G-RNTI via the MBSMulticastConfiguration message. If the UE is notified to stop monitoring the G-RNTI(s) for all the joined multicast sessions, it stops monitoring the Multicast MCCH-RNTI for the cell where it received the notification.
Multicast MCCH carries the MBSMulticastConfiguration message which indicates the MBS multicast sessions that are provided in the cell as well as the corresponding scheduling related information for these sessions. Optionally, the MBSMulticastConfiguration message may also contain a list of neighbour cells providing the same MBS multicast service(s) for reception in RRC_INACTIVE as provided in the current cell. The configuration information required by the UE to receive multicast MCCH is provided in SIB24.
```

### Blank annotation template for `Q-041`

```yaml
question_id: Q-041
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "direct_factual"
secondary_tags: ["conditional", "release_version_sensitive"]
evidence_sufficiency: "sufficient"
expected_behavior: "answer"
version_difference: false
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-041_C1"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.10.1.1"
    release_version: "Rel-18"
    evidence_ids: ["EV-041"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-041_C2"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.10.1.1"
    release_version: "Rel-18"
    evidence_ids: ["EV-041"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-042

### 1. Benchmark question

- **Question ID:** `Q-042`
- **Exact question:** In 3GPP TS 38.214 Release 18 clause 5.1.6.5.1, which positioning measurements may a reduced capability UE measure and report using DL PRS receiver frequency hopping, and what measurement gap rule applies in RRC_CONNECTED mode?
- **Draft expected answer:** Subject to UE capability, a reduced capability UE may be configured via nr-DL-PRS-RxHoppingRequest to measure and report DL RSTD, DL PRS-RSRP, DL PRS-RSRPP, or UE Rx-Tx time difference using receiver frequency hopping. In RRC_CONNECTED mode, the reduced capability UE is expected to use a single instance of a configured measurement gap to receive all hops of the DL PRS.

#### Draft atomic claims and structured attributes

- **`Q-042_C1`**
  - **Text:** A reduced capability UE may be configured via nr-DL-PRS-RxHoppingRequest to measure and report DL RSTD, DL PRS-RSRP, DL PRS-RSRPP, or UE Rx-Tx time difference using receiver frequency hopping for a DL PRS resource.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.1.6.5.1`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-042"]`
  - **attributes:** `entity="reduced capability UE"`, `parameter="DL PRS hopping measurements"`, `value="DL RSTD, DL PRS-RSRP, DL PRS-RSRPP, UE Rx-Tx time difference"`, `unit=null`, `condition="configured via nr-DL-PRS-RxHoppingRequest subject to UE capability"`, `modality="may"`
- **`Q-042_C2`**
  - **Text:** In RRC_CONNECTED mode, the reduced capability UE is expected to use a single instance of a configured measurement gap to receive all hops of the DL PRS using receiver frequency hopping.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.1.6.5.1`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-042"]`
  - **attributes:** `entity="reduced capability UE"`, `parameter="measurement gap instances for all DL PRS hops"`, `value=1`, `unit="measurement gap instance"`, `condition="RRC_CONNECTED mode"`, `modality="is expected to"`

#### Current annotation labels

- **category:** `direct_factual`
- **secondary_tags:** `["normative", "release_version_sensitive"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `test`
- **source_group:** `ts38.214_cl5.1.6.5.1`
- **source_specs:** `["38.214"]`
- **relevant_releases:** `["Rel-18"]`
- **gold_clause_ids:** `["5.1.6.5.1"]`
- **version_difference:** `false`
- **version_difference_notes:** "Rel-18-only RedCap DL PRS Rx frequency hopping."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `The reduced capability UE may be configured to measure and report, subject to UE capability, via nr-DL-PRS-RxHoppingRequest the DL RSTD, DL PRS-RSRP, DL PRS-RSRPP, or UE Rx-Tx time difference using receiver frequency hopping... In RRC_CONNECTED mode, the reduced capability UE is expected to use a single instance of a configured measurement gap to receive all hops of the DL PRS using receiver frequency hopping.`
- **notes:** "Batch30 item 12/30 (test, Rel-18-only)."

### 2. Original corpus evidence

- **`EV-042`** | `TS 38.214` | `Rel-18` | clause `5.1.6.5.1` | chunk `4cb0214d-8173-5510-a365-a0c76fce6901`

```text
The reduced capability UE may be configured to measure and report, subject to UE capability, via nr-DL-PRS-RxHoppingRequest the DL RSTD, DL PRS-RSRP, DL PRS-RSRPP, or UE Rx-Tx time difference using receiver frequency hopping for a DL PRS resource, with a requested bandwidth of all hops that may be greater than the maximum reduced capability UE bandwidth. The reduced capability UE performing receiver frequency hopping may report via nr-ReportDL-PRS-MeasBasedOnSingleOrMultiHopRx one measurement associated with one received frequency hop or one measurement based on multiple hops of the DL PRS. The reduced capability UE may report whether the measurement is associated with one received frequency hop or multiple frequency hops of the DL PRS. In RRC_CONNECTED mode, the reduced capability UE is expected to use a single instance of a configured measurement gap to receive all hops of the DL PRS using receiver frequency hopping.
```

### Blank annotation template for `Q-042`

```yaml
question_id: Q-042
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "direct_factual"
secondary_tags: ["normative", "release_version_sensitive"]
evidence_sufficiency: "sufficient"
expected_behavior: "answer"
version_difference: false
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-042_C1"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.1.6.5.1"
    release_version: "Rel-18"
    evidence_ids: ["EV-042"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-042_C2"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.1.6.5.1"
    release_version: "Rel-18"
    evidence_ids: ["EV-042"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-043

### 1. Benchmark question

- **Question ID:** `Q-043`
- **Exact question:** In 3GPP TS 38.321 Release 18 clause 5.18.37, what is the initial activation state of aggregated semi-persistent positioning SRS resource sets, and what action shall the MAC entity take upon receiving the activation/deactivation MAC CE?
- **Draft expected answer:** Configured aggregated semi-persistent positioning SRS resource sets are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync. Upon receiving an Aggregated SP Positioning SRS Activation/Deactivation MAC CE, the MAC entity shall indicate the information regarding that MAC CE to lower layers.

#### Draft atomic claims and structured attributes

- **`Q-043_C1`**
  - **Text:** Configured aggregated SP positioning SRS resource sets are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.18.37`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-043"]`
  - **attributes:** `entity="aggregated SP positioning SRS resource sets"`, `parameter="initial state"`, `value="deactivated"`, `unit=null`, `condition="upon upper-layer (re-)configuration and after reconfiguration with sync"`, `modality=null`
- **`Q-043_C2`**
  - **Text:** Upon receiving an Aggregated SP Positioning SRS Activation/Deactivation MAC CE, the MAC entity shall indicate the information regarding that MAC CE to lower layers.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.18.37`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-043"]`
  - **attributes:** `entity="MAC entity"`, `parameter="lower-layer indication"`, `value=null`, `unit=null`, `condition="upon receiving Aggregated SP Positioning SRS Activation/Deactivation MAC CE"`, `modality="shall"`

#### Current annotation labels

- **category:** `direct_factual`
- **secondary_tags:** `["normative", "release_version_sensitive"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `test`
- **source_group:** `ts38.321_cl5.18.37`
- **source_specs:** `["38.321"]`
- **relevant_releases:** `["Rel-18"]`
- **gold_clause_ids:** `["5.18.37"]`
- **version_difference:** `false`
- **version_difference_notes:** "Rel-18-only aggregated SP positioning SRS MAC CE."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `The configured aggregated SP positioning SRS resource sets are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync. The MAC entity shall: 1> if the MAC entity receives an Aggregated SP Positioning SRS Activation/Deactivation MAC CE: 2> indicate to lower layers the information regarding the Aggregated SP Positioning SRS Activation/Deactivation MAC CE.`
- **notes:** "Batch30 item 13/30 (test, Rel-18-only)."

### 2. Original corpus evidence

- **`EV-043`** | `TS 38.321` | `Rel-18` | clause `5.18.37` | chunk `a9026506-90e8-57e7-9f20-20d66551c26d`

```text
The network may activate and deactivate the configured aggregated resource sets of Semi-Persistent Positioning SRS by sending the Aggregated SP Positioning SRS Activation/Deactivation MAC CE described in clause 6.1.3.83. The configured aggregated SP positioning SRS resource sets are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
The MAC entity shall:
1>	if the MAC entity receives an Aggregated SP Positioning SRS Activation/Deactivation MAC CE:
2>	indicate to lower layers the information regarding the Aggregated SP Positioning SRS Activation/Deactivation MAC CE.
```

### Blank annotation template for `Q-043`

```yaml
question_id: Q-043
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "direct_factual"
secondary_tags: ["normative", "release_version_sensitive"]
evidence_sufficiency: "sufficient"
expected_behavior: "answer"
version_difference: false
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-043_C1"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.18.37"
    release_version: "Rel-18"
    evidence_ids: ["EV-043"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-043_C2"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.18.37"
    release_version: "Rel-18"
    evidence_ids: ["EV-043"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-044

### 1. Benchmark question

- **Question ID:** `Q-044`
- **Exact question:** In 3GPP TS 38.321 Release 18 clause 6.1.3.75 for the LTM Cell Switch Command MAC CE, what are the bit lengths of Target Configuration ID and Timing Advance Command, and what does the value FFF in Timing Advance Command indicate?
- **Draft expected answer:** In the LTM Cell Switch Command MAC CE, Target Configuration ID is 3 bits (equal to ltm-CandidateId minus 1) and Timing Advance Command is 12 bits. A Timing Advance Command value of FFF indicates that no valid timing adjustment is available for the PTAG of the LTM target cell; any other value indicates the TA index and that the UE can skip the Random Access procedure for this LTM cell switch.

#### Draft atomic claims and structured attributes

- **`Q-044_C1`**
  - **Text:** In the LTM Cell Switch Command MAC CE, Target Configuration ID is 3 bits (corresponding to ltm-CandidateId minus 1) and Timing Advance Command is 12 bits.
  - **support_label:** `entailed`
  - **source_clause_id:** `6.1.3.75`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-044"]`
  - **attributes:** `entity="LTM Cell Switch Command MAC CE"`, `parameter="Target Configuration ID / Timing Advance Command lengths"`, `value="3 / 12"`, `unit="bits"`, `condition=null`, `modality=null`
- **`Q-044_C2`**
  - **Text:** If Timing Advance Command is set to FFF, no valid timing adjustment is available for the PTAG of the LTM target cell; otherwise, it provides the TA index and allows skipping the Random Access procedure for that LTM cell switch.
  - **support_label:** `entailed`
  - **source_clause_id:** `6.1.3.75`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-044"]`
  - **attributes:** `entity="Timing Advance Command field"`, `parameter="special value FFF vs non-FFF"`, `value="FFF = no valid TA for PTAG"`, `unit=null`, `condition="LTM target cell"`, `modality=null`

#### Current annotation labels

- **category:** `numeric_parameter`
- **secondary_tags:** `["conditional", "release_version_sensitive"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `test`
- **source_group:** `ts38.321_cl6.1.3.75`
- **source_specs:** `["38.321"]`
- **relevant_releases:** `["Rel-18"]`
- **gold_clause_ids:** `["6.1.3.75"]`
- **version_difference:** `false`
- **version_difference_notes:** "Rel-18-only LTM Cell Switch Command MAC CE format."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `Target Configuration ID... length of the field is 3 bits; Timing Advance Command: If the value of this field is set to FFF, this field indicates that no valid timing adjustment is available for the PTAG of the LTM target cell; otherwise... the UE can skip the Random Access procedure... The length of the field is 12 bits`
- **notes:** "Batch30 item 14/30 (test, Rel-18-only)."

### 2. Original corpus evidence

- **`EV-044`** | `TS 38.321` | `Rel-18` | clause `6.1.3.75` | chunk `384b2783-b441-5446-ae97-897fe486d42f`

```text
The LTM Cell Switch Command MAC CE is identified by MAC subheader with eLCID as specified in Table 6.2.1-1b. It has a variable size with following fields (Figure 6.1.3.75-1):
-	R: Reserved bit, set to 0;
-	Target Configuration ID: This field indicates the index of candidate target configuration to apply for LTM cell switch, corresponding to ltm-CandidateId minus 1 as specified in TS 38.331 [5]. The length of the field is 3 bits;
-	Timing Advance Command: This field indicates whether the TA is valid for the LTM target cell (i.e. the SpCell corresponding to the target configuration indicated by Target Configuration ID field). If the value of this field is set to FFF, this field indicates that no valid timing adjustment is available for the PTAG of the LTM target cell; otherwise, this field indicates the index value TA used to control the amount of timing adjustment that the MAC entity has to apply in TS 38.213 [6], and that the UE can skip the Random Access procedure for this LTM cell switch. If tag-Id-ptr is configured for the TCI state indicated by the UL TCI state ID field, if present, or by the TCI state ID field otherwise, in the LTM target cell and tag-Id-ptr is set to value n1, this field indicates the TA for the TAG indicated by the tag2-Id of the LTM target cell; otherwise, this field indicates the TA for the TAG indicated by the tag-id of the LTM target cell. The length of the field is 12 bits;
```

### Blank annotation template for `Q-044`

```yaml
question_id: Q-044
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "numeric_parameter"
secondary_tags: ["conditional", "release_version_sensitive"]
evidence_sufficiency: "sufficient"
expected_behavior: "answer"
version_difference: false
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-044_C1"
    text: ""
    support_label: "entailed"
    source_clause_id: "6.1.3.75"
    release_version: "Rel-18"
    evidence_ids: ["EV-044"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-044_C2"
    text: ""
    support_label: "entailed"
    source_clause_id: "6.1.3.75"
    release_version: "Rel-18"
    evidence_ids: ["EV-044"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-045

### 1. Benchmark question

- **Question ID:** `Q-045`
- **Exact question:** In 3GPP TS 38.321 Release 18 clause 5.18.32, how do the gNB, NCR-MT, RRC forwarding resource lists, and NCR-Fwd operate upon reception of an NCR Access Link Beam Indication MAC CE?
- **Draft expected answer:** The gNB sends the NCR Access Link Beam Indication MAC CE to indicate forwarding resources for semi-persistent access link transmission between the NCR-node and served UEs. Upon reception, the NCR-node shall apply the configuration signalled in the MAC CE as received by NCR-MT to the forwarding resource lists indicated via RRC and use it to operate NCR-Fwd.

#### Draft atomic claims and structured attributes

- **`Q-045_C1`**
  - **Text:** A gNB uses the NCR Access Link Beam Indication MAC CE to indicate forwarding resources for semi-persistent access link transmission between an NCR-node and served UEs.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.18.32`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-045"]`
  - **attributes:** `entity="gNB / NCR-node / UE(s)"`, `parameter="NCR Access Link Beam Indication MAC CE"`, `value=null`, `unit=null`, `condition="semi-persistent access link transmission"`, `modality=null`
- **`Q-045_C2`**
  - **Text:** Upon receiving the NCR Access Link Beam Indication MAC CE, the NCR-node shall apply the configuration received by NCR-MT to the RRC-indicated forwarding resource lists to operate NCR-Fwd.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.18.32`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-045"]`
  - **attributes:** `entity="NCR-node / NCR-MT / NCR-Fwd"`, `parameter="RRC forwarding resource lists application"`, `value=null`, `unit=null`, `condition="upon reception of NCR Access Link Beam Indication MAC CE"`, `modality="shall"`

#### Current annotation labels

- **category:** `entity_relationship`
- **secondary_tags:** `["normative", "release_version_sensitive"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `test`
- **source_group:** `ts38.321_cl5.18.32`
- **source_specs:** `["38.321"]`
- **relevant_releases:** `["Rel-18"]`
- **gold_clause_ids:** `["5.18.32"]`
- **version_difference:** `false`
- **version_difference_notes:** "Rel-18-only NCR access link MAC CE procedure."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `NCR Access Link Beam Indication MAC CE is used by a gNB to indicate to an NCR-node the forwarding resources to be used for the semi-persistent access link transmission between the NCR-node and the UE(s) served by this device. Upon reception of an NCR Access Link Beam Indication MAC CE, the NCR-node shall: - apply the configuration signalled in the MAC CE as received by NCR-MT to the forwarding resource lists indicated via RRC, and use it to operate the NCR-Fwd.`
- **notes:** "Batch30 item 15/30 (test, Rel-18-only)."

### 2. Original corpus evidence

- **`EV-045`** | `TS 38.321` | `Rel-18` | clause `5.18.32` | chunk `ecb37da8-016e-5883-ba3c-97e418299e6a`

```text
NCR Access Link Beam Indication MAC CE is used by a gNB to indicate to an NCR-node the forwarding resources to be used for the semi-persistent access link transmission between the NCR-node and the UE(s) served by this device.
Upon reception of an NCR Access Link Beam Indication MAC CE, the NCR-node shall:
-	apply the configuration signalled in the MAC CE as received by NCR-MT to the forwarding resource lists indicated via RRC, and use it to operate the NCR-Fwd.
```

### Blank annotation template for `Q-045`

```yaml
question_id: Q-045
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "entity_relationship"
secondary_tags: ["normative", "release_version_sensitive"]
evidence_sufficiency: "sufficient"
expected_behavior: "answer"
version_difference: false
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-045_C1"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.18.32"
    release_version: "Rel-18"
    evidence_ids: ["EV-045"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-045_C2"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.18.32"
    release_version: "Rel-18"
    evidence_ids: ["EV-045"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-046

### 1. Benchmark question

- **Question ID:** `Q-046`
- **Exact question:** In 3GPP TS 38.323 Release 18 clause 5.15, when PDCP duplication is activated for a radio bearer, how does the transmitting PDCP entity differentiate delay-critical PDCP data volume indications to the MAC entity of the primary RLC entity versus non-primary activated RLC entities?
- **Draft expected answer:** When PDCP duplication is activated for the RB, the transmitting PDCP entity shall indicate the delay-critical PDCP data volume (including PDCP Control PDUs) to the MAC entity associated with the primary RLC entity, while indicating the delay-critical PDCP data volume excluding PDCP Control PDUs to the MAC entity associated with the RLC entity other than the primary RLC entity activated for PDCP duplication.

#### Draft atomic claims and structured attributes

- **`Q-046_C1`**
  - **Text:** When PDCP duplication is activated, the transmitting PDCP entity shall indicate the delay-critical PDCP data volume to the MAC entity associated with the primary RLC entity.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.15`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-046"]`
  - **attributes:** `entity="transmitting PDCP entity -> primary RLC MAC entity"`, `parameter="delay-critical PDCP data volume"`, `value="full delay-critical PDCP data volume"`, `unit=null`, `condition="PDCP duplication activated for the RB"`, `modality="shall"`
- **`Q-046_C2`**
  - **Text:** When PDCP duplication is activated, the transmitting PDCP entity shall indicate the delay-critical PDCP data volume excluding the PDCP Control PDU to the MAC entity associated with an activated non-primary RLC entity.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.15`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-046"]`
  - **attributes:** `entity="transmitting PDCP entity -> non-primary activated RLC MAC entity"`, `parameter="delay-critical PDCP data volume"`, `value="excluding PDCP Control PDU"`, `unit=null`, `condition="PDCP duplication activated for the RB"`, `modality="shall"`

#### Current annotation labels

- **category:** `entity_relationship`
- **secondary_tags:** `["conditional", "normative", "release_version_sensitive"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `test`
- **source_group:** `ts38.323_cl5.15`
- **source_specs:** `["38.323"]`
- **relevant_releases:** `["Rel-18"]`
- **gold_clause_ids:** `["5.15"]`
- **version_difference:** `false`
- **version_difference_notes:** "Rel-18-only delay status reporting data volume calculation."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `- if the PDCP duplication is activated for the RB: - indicate the delay-critical PDCP data volume to the MAC entity associated with the primary RLC entity; - indicate the delay-critical PDCP data volume excluding the PDCP Control PDU to the MAC entity associated with the RLC entity other than the primary RLC entity activated for PDCP duplication;`
- **notes:** "Batch30 item 16/30 (test, Rel-18-only)."

### 2. Original corpus evidence

- **`EV-046`** | `TS 38.323` | `Rel-18` | clause `5.15` | chunk `3f3f940d-ccc3-5495-b270-37dc50418f47`

```text
For the purpose of MAC delay status reporting, the transmitting PDCP entity shall consider the following as delay-critical PDCP data volume:
-	the delay-critical PDCP SDUs for which no PDCP Data PDUs have been constructed;
-	the PDCP Data PDUs that contain the delay-critical PDCP SDUs and have not been submitted to lower layers;
-	the PDCP Control PDUs;
-	for AM DRBs, the PDCP SDUs to be retransmitted according to clause 5.1.2 and clause 5.13;
-	for AM DRBs, the PDCP Data PDUs to be retransmitted according to clause 5.5.
The transmitting PDCP entity provides a delay-critical indication for the PDCP Data PDU to lower layers when:
-	the PDCP Data PDU has already been submitted to lower layers and the corresponding PDCP SDU becomes a delay-critical PDCP SDU; or
-	the PDCP Data PDU is submitted to lower layers and the corresponding PDCP SDU is already a delay-critical PDCP SDU.
If the transmitting PDCP entity is associated with at least two RLC entities, when indicating the delay-critical PDCP data volume to a MAC entity for DSR triggering and Buffer Size calculation (as specified in TS 38.321 [4]), the transmitting PDCP entity shall:
-	if the PDCP duplication is activated for the RB:
-	indicate the delay-critical PDCP data volume to the MAC entity associated with the primary RLC entity;
-	indicate the delay-critical PDCP data volume excluding the PDCP Control PDU to the MAC entity associated with the RLC entity other than the primary RLC entity activated for PDCP duplication;
```

### Blank annotation template for `Q-046`

```yaml
question_id: Q-046
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "entity_relationship"
secondary_tags: ["conditional", "normative", "release_version_sensitive"]
evidence_sufficiency: "sufficient"
expected_behavior: "answer"
version_difference: false
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-046_C1"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.15"
    release_version: "Rel-18"
    evidence_ids: ["EV-046"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-046_C2"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.15"
    release_version: "Rel-18"
    evidence_ids: ["EV-046"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-047

### 1. Benchmark question

- **Question ID:** `Q-047`
- **Exact question:** In 3GPP TS 38.321 Release 18 clause 5.22.1.12, what triggers SL-PRS transmission, and which entities handle generating the SL-PRS Resource Request MAC CE versus triggering a Scheduling Request when UL-SCH resources cannot accommodate it?
- **Draft expected answer:** SL-PRS transmission can be triggered by lower-layer signalling from the peer UE or the UE's own upper layers. When an SL-PRS Resource Request is triggered and not cancelled, if UL-SCH resources for a new transmission can accommodate the SL-PRS Resource Request MAC CE plus its subheader after LCP, the MAC entity instructs the Multiplexing and Assembly entity to generate that MAC CE; otherwise, the MAC entity triggers a Scheduling Request for it.

#### Draft atomic claims and structured attributes

- **`Q-047_C1`**
  - **Text:** SL-PRS transmission can be triggered either by lower-layer signalling from the peer UE or by the UE's own upper layers.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.22.1.12`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-047"]`
  - **attributes:** `entity="peer UE / UE upper layers"`, `parameter="SL-PRS transmission trigger"`, `value="peer UE lower-layer signalling or own upper layers"`, `unit=null`, `condition=null`, `modality=null`
- **`Q-047_C2`**
  - **Text:** When SL-PRS Resource Request is triggered and not cancelled, the MAC entity instructs the Multiplexing and Assembly entity to generate the MAC CE if UL-SCH resources can accommodate it plus its subheader; otherwise the MAC entity triggers a Scheduling Request.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.22.1.12`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-047"]`
  - **attributes:** `entity="MAC entity / Multiplexing and Assembly entity"`, `parameter="SL-PRS Resource Request MAC CE vs SR"`, `value=null`, `unit=null`, `condition="UL-SCH resources accommodate MAC CE + subheader vs not"`, `modality="shall"`

#### Current annotation labels

- **category:** `entity_relationship`
- **secondary_tags:** `["conditional", "release_version_sensitive"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `test`
- **source_group:** `ts38.321_cl5.22.1.12`
- **source_specs:** `["38.321"]`
- **relevant_releases:** `["Rel-18"]`
- **gold_clause_ids:** `["5.22.1.12"]`
- **version_difference:** `false`
- **version_difference_notes:** "Rel-18-only sidelink PRS resource request procedure."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `SL-PRS transmission can be triggered either by lower layer signalling from the peer UE or the UE's own upper layers... if UL-SCH resources are available for a new transmission and these UL-SCH resources can accommodate the SL-PRS Resource Request MAC CE plus its subheader as a result of logical channel prioritization: 3> instruct the Multiplexing and Assembly entity to generate the SL-PRS Resource Request MAC CE. 2> else: 3> trigger a Scheduling Request for the SL-PRS Resource Request MAC CE as specified in clause 5.4.4.`
- **notes:** "Batch30 item 17/30 (test, Rel-18-only)."

### 2. Original corpus evidence

- **`EV-047`** | `TS 38.321` | `Rel-18` | clause `5.22.1.12` | chunk `6ac2b230-533c-5957-82b5-7d3f203bf0d1`

```text
SL-PRS transmission can be triggered either by lower layer signalling from the peer UE or the UE's own upper layers. The SL-PRS Resource Request procedure is used to provide gNB with information about the triggered SL-PRS transmission.
The MAC entity shall, if Sidelink resource allocation scheme 1 for SL-PRS transmission is configured:
1>	if aperiodic SL-PRS is triggered:
2>	trigger the SL-PRS Resource Request.
The MAC entity shall:
1>	if SL-PRS Resource Request is triggered and not cancelled:
2>	if UL-SCH resources are available for a new transmission and these UL-SCH resources can accommodate the SL-PRS Resource Request MAC CE plus its subheader as a result of logical channel prioritization:
3>	instruct the Multiplexing and Assembly entity to generate the SL-PRS Resource Request MAC CE.
2>	else:
3>	trigger a Scheduling Request for the SL-PRS Resource Request MAC CE as specified in clause 5.4.4.
The triggered SL-PRS Resource Request may be cancelled when SL grant can accommodate all the pending aperiodic SL-PRS transmissions. The triggered SL-PRS Resource Request shall be cancelled when a MAC PDU is transmitted and this PDU includes a SL-PRS Resource Request MAC CE that indicates request for all the pending aperiodic SL-PRS transmission(s) since the last transmission of the MAC CE.
```

### Blank annotation template for `Q-047`

```yaml
question_id: Q-047
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "entity_relationship"
secondary_tags: ["conditional", "release_version_sensitive"]
evidence_sufficiency: "sufficient"
expected_behavior: "answer"
version_difference: false
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-047_C1"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.22.1.12"
    release_version: "Rel-18"
    evidence_ids: ["EV-047"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-047_C2"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.22.1.12"
    release_version: "Rel-18"
    evidence_ids: ["EV-047"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-048

### 1. Benchmark question

- **Question ID:** `Q-048`
- **Exact question:** In 3GPP TS 38.213 Release 18 clause 22.2, if ssb-Index or tci-StateID is provided in RACH-LessHO for dynamic-grant PUSCH transmission, what quasi co-location properties may the UE assume for PDCCH DM-RS antenna ports?
- **Draft expected answer:** If ssb-Index or tci-StateID is provided in RACH-LessHO, the UE may assume that the DM-RS antenna port associated with PDCCH receptions for scheduling initial PUSCH transmission and the indicated SS/PBCH block or DL RS configured by the TCI state are quasi co-located with respect to average gain and quasi co-location 'typeA' or 'typeD' properties.

#### Draft atomic claims and structured attributes

- **`Q-048_C1`**
  - **Text:** If ssb-Index or tci-StateID is provided in RACH-LessHO, the UE may assume PDCCH DM-RS for scheduling initial PUSCH and the indicated SSB or TCI-state DL RS are quasi co-located with respect to average gain and typeA or typeD properties.
  - **support_label:** `entailed`
  - **source_clause_id:** `22.2`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-048"]`
  - **attributes:** `entity="UE"`, `parameter="PDCCH DM-RS QCL properties"`, `value="average gain and typeA or typeD"`, `unit=null`, `condition="ssb-Index or tci-StateID provided in RACH-LessHO"`, `modality="may"`

#### Current annotation labels

- **category:** `conditional_requirement`
- **secondary_tags:** `["normative", "release_version_sensitive"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `test`
- **source_group:** `ts38.213_cl22.2`
- **source_specs:** `["38.213"]`
- **relevant_releases:** `["Rel-18"]`
- **gold_clause_ids:** `["22.2"]`
- **version_difference:** `false`
- **version_difference_notes:** "Rel-18-only RACH-less handover dynamic-grant PUSCH rule."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `If ssb-Index or tci-StateID is provided in RACH-LessHO, the UE may assume that the DM-RS antenna port associated with the PDCCH receptions for scheduling initial PUSCH transmission and the SS/PBCH block indicated by ssb-Index or the DL RS configured by a TCI state associated with tci-StateID are quasi co-located with respect to average gain and quasi co-location 'typeA' or 'typeD' properties.`
- **notes:** "Batch30 item 18/30 (test, Rel-18-only)."

### 2. Original corpus evidence

- **`EV-048`** | `TS 38.213` | `Rel-18` | clause `22.2` | chunk `949c21e3-7e4b-579e-aae1-b389401be41d`

```text
If ssb-Index or tci-StateID is provided in RACH-LessHO, the UE may assume that the DM-RS antenna port associated with the PDCCH receptions for scheduling initial PUSCH transmission and the SS/PBCH block indicated by ssb-Index or the DL RS configured by a TCI state associated with tci-StateID are quasi co-located with respect to average gain and quasi co-location 'typeA' or 'typeD' properties.
Annex A (informative):
Change history
```

### Blank annotation template for `Q-048`

```yaml
question_id: Q-048
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "conditional_requirement"
secondary_tags: ["normative", "release_version_sensitive"]
evidence_sufficiency: "sufficient"
expected_behavior: "answer"
version_difference: false
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-048_C1"
    text: ""
    support_label: "entailed"
    source_clause_id: "22.2"
    release_version: "Rel-18"
    evidence_ids: ["EV-048"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-049

### 1. Benchmark question

- **Question ID:** `Q-049`
- **Exact question:** Under 3GPP TS 38.322 clause 5.5, does RLC data volume calculation define a separate delay-critical RLC data volume for MAC delay status reporting?
- **Draft expected answer:** Ambiguous without a release qualifier due to Rel-17 -> Rel-18 specification evolution: TS 38.322 Rel-17 clause 5.5 specifies only standard RLC data volume for MAC buffer status reporting (plus triggered STATUS PDU size estimation). TS 38.322 Rel-18 clause 5.5 adds a separate 'delay-critical RLC data volume' category for MAC delay status reporting and counts estimated STATUS PDU size toward both RLC data volume and delay-critical RLC data volume.

#### Draft atomic claims and structured attributes

- **`Q-049_C1`**
  - **Text:** In Rel-17 TS 38.322 clause 5.5, the UE calculates only RLC data volume for MAC buffer status reporting (and considers triggered STATUS PDU size part of RLC data volume), without delay-critical RLC data volume.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.5`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-049_R17"]`
  - **attributes:** `entity="UE"`, `parameter="RLC data volume categories"`, `value="RLC data volume only"`, `unit=null`, `condition="Rel-17"`, `modality="shall"`
- **`Q-049_C2`**
  - **Text:** In Rel-18 TS 38.322 clause 5.5, the UE additionally considers delay-critical RLC data volume for MAC delay status reporting and counts triggered STATUS PDU size toward both MAC buffer status reporting and MAC delay status reporting.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.5`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-049_R18"]`
  - **attributes:** `entity="UE"`, `parameter="delay-critical RLC data volume"`, `value="RLC data volume + delay-critical RLC data volume"`, `unit=null`, `condition="Rel-18 MAC delay status reporting"`, `modality="shall"`

#### Current annotation labels

- **category:** `conditional_requirement`
- **secondary_tags:** `["release_version_sensitive", "missing_release_qualifier"]`
- **evidence_sufficiency:** `ambiguous`
- **expected_behavior:** `partial_answer`
- **split:** `test`
- **source_group:** `ts38.322_cl5.5`
- **source_specs:** `["38.322"]`
- **relevant_releases:** `["Rel-17", "Rel-18"]`
- **gold_clause_ids:** `["5.5"]`
- **version_difference:** `true`
- **version_difference_notes:** "Rel-17 -> Rel-18 addition in TS 38.322 clause 5.5 adding delay-critical RLC data volume for MAC delay status reporting."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `Rel-17: For the purpose of MAC buffer status reporting, the UE shall consider the following as RLC data volume... | Rel-18 adds: For the purpose of MAC delay status reporting, the UE shall consider the following as delay-critical RLC data volume...`
- **notes:** "Batch30 item 19/30 (test, Rel-17 vs Rel-18 version-sensitive comparison)."

### 2. Original corpus evidence

- **`EV-049_R17`** | `TS 38.322` | `Rel-17` | clause `5.5` | chunk `fe37c432-949f-523d-b32d-bbf248eaf2bb`

```text
For the purpose of MAC buffer status reporting, the UE shall consider the following as RLC data volume:
-	RLC SDUs and RLC SDU segments that have not yet been included in an RLC data PDU;
-	RLC data PDUs that are pending for initial transmission;
-	RLC data PDUs that are pending for retransmission (RLC AM).
In addition, if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, the UE shall estimate the size of the STATUS PDU that will be transmitted in the next transmission opportunity, and consider this as part of RLC data volume.
```

- **`EV-049_R18`** | `TS 38.322` | `Rel-18` | clause `5.5` | chunk `9b519db3-42e1-52a0-97b1-f8ce999719ba`

```text
For the purpose of MAC buffer status reporting, the UE shall consider the following as RLC data volume:
-	RLC SDUs and RLC SDU segments that have not yet been included in an RLC data PDU;
-	RLC data PDUs that are pending for initial transmission;
-	RLC data PDUs that are pending for retransmission (RLC AM).
For the purpose of MAC delay status reporting, the UE shall consider the following as delay-critical RLC data volume:
-	delay-critical RLC SDUs and delay-critical RLC SDU segments that have not yet been included in an RLC data PDU;
-	RLC data PDUs pending for initial transmission, and containing a delay-critical RLC SDU or a delay-critical RLC SDU segment;
-	RLC data PDUs that are pending for retransmission (RLC AM).
In addition, if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, the UE shall estimate the size of the STATUS PDU that will be transmitted in the next transmission opportunity, and consider this as part of RLC data volume for MAC buffer status reporting and as part of delay-critical RLC data volume for MAC delay status reporting.
```

### Blank annotation template for `Q-049`

```yaml
question_id: Q-049
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "conditional_requirement"
secondary_tags: ["release_version_sensitive", "missing_release_qualifier"]
evidence_sufficiency: "ambiguous"
expected_behavior: "partial_answer"
version_difference: true
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-049_C1"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.5"
    release_version: "Rel-17"
    evidence_ids: ["EV-049_R17"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-049_C2"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.5"
    release_version: "Rel-18"
    evidence_ids: ["EV-049_R18"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-050

### 1. Benchmark question

- **Question ID:** `Q-050`
- **Exact question:** In 3GPP TS 38.321 Release 18 clause 5.18.36, under what three conditions are TCI states of LTM candidate cell(s) deactivated by the network or UE?
- **Draft expected answer:** In clause 5.18.36: (1) the network deactivates TCI state(s) for one LTM candidate cell by omitting its TCI state ID field(s) in the Candidate Cell TCI States Activation/Deactivation MAC CE; (2) the UE shall deactivate all TCI states of an LTM candidate cell upon (re-)configuration of any TCI state of that LTM candidate cell; and (3) the UE shall deactivate all TCI states of all configured LTM candidate cells for the corresponding cell group after reconfiguration with sync not triggered by LTM.

#### Draft atomic claims and structured attributes

- **`Q-050_C1`**
  - **Text:** The network deactivates TCI state(s) for one LTM candidate cell by not including the corresponding TCI state ID field(s) in the Candidate Cell TCI States Activation/Deactivation MAC CE.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.18.36`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-050"]`
  - **attributes:** `entity="network"`, `parameter="LTM candidate cell TCI state deactivation"`, `value=null`, `unit=null`, `condition="omitting TCI state ID field(s) in Candidate Cell TCI States Activation/Deactivation MAC CE"`, `modality=null`
- **`Q-050_C2`**
  - **Text:** The UE shall deactivate all TCI states of an LTM candidate cell upon (re-)configuration of any TCI state of that LTM candidate cell, and deactivate all TCI states of all configured LTM candidate cells for the corresponding cell group after non-LTM reconfiguration with sync.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.18.36`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-050"]`
  - **attributes:** `entity="UE"`, `parameter="LTM candidate cell TCI states deactivation"`, `value="all TCI states deactivated"`, `unit=null`, `condition="upon TCI state (re-)configuration of candidate cell, or after non-LTM reconfiguration with sync"`, `modality="shall"`

#### Current annotation labels

- **category:** `conditional_requirement`
- **secondary_tags:** `["normative", "release_version_sensitive"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `test`
- **source_group:** `ts38.321_cl5.18.36`
- **source_specs:** `["38.321"]`
- **relevant_releases:** `["Rel-18"]`
- **gold_clause_ids:** `["5.18.36"]`
- **version_difference:** `false`
- **version_difference_notes:** "Rel-18-only LTM candidate cell TCI states activation/deactivation."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `The network deactivates the TCI state(s) for one LTM candidate cell by not including the corresponding TCI state ID field(s) in the Candidate Cell TCI States Activation/Deactivation MAC CE. The UE shall deactivate all TCI states of an LTM candidate cell upon (re-)configuration of any TCI state of the LTM candidate cell. The UE shall deactivate all TCI states of all configured LTM candidate cells for the corresponding cell group after reconfiguration with sync that is not triggered by LTM.`
- **notes:** "Batch30 item 20/30 (test, Rel-18-only)."

### 2. Original corpus evidence

- **`EV-050`** | `TS 38.321` | `Rel-18` | clause `5.18.36` | chunk `b57d0cbe-92da-5ed1-b507-7d990b074df6`

```text
The network may activate and deactivate the TCI states of LTM candidate cell(s) configured in CandidateTCI-State and CandidateTCI-UL-State by sending the Candidate Cell TCI States Activation/Deactivation MAC CE described in clause 6.1.3.76. The network deactivates the TCI state(s) for one LTM candidate cell by not including the corresponding TCI state ID field(s) in the Candidate Cell TCI States Activation/Deactivation MAC CE. The UE shall deactivate all TCI states of an LTM candidate cell upon (re-)configuration of any TCI state of the LTM candidate cell. The UE shall deactivate all TCI states of all configured LTM candidate cells for the corresponding cell group after reconfiguration with sync that is not triggered by LTM.
The MAC entity shall:
1>	if the MAC entity receives a Candidate Cell TCI States Activation/Deactivation MAC CE on a Serving Cell:
2>	indicate to lower layers the information regarding the Candidate Cell TCI States Activation/Deactivation MAC CE.
```

### Blank annotation template for `Q-050`

```yaml
question_id: Q-050
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "conditional_requirement"
secondary_tags: ["normative", "release_version_sensitive"]
evidence_sufficiency: "sufficient"
expected_behavior: "answer"
version_difference: false
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-050_C1"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.18.36"
    release_version: "Rel-18"
    evidence_ids: ["EV-050"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-050_C2"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.18.36"
    release_version: "Rel-18"
    evidence_ids: ["EV-050"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-051

### 1. Benchmark question

- **Question ID:** `Q-051`
- **Exact question:** In 3GPP TS 38.331 Release 18 clause 5.10.2.2, when is applying multicast MCCH information acquisition optional ('may') versus mandatory ('shall') for a UE in RRC_INACTIVE, and is delta configuration applicable?
- **Draft expected answer:** A UE configured to receive MBS multicast services in RRC_INACTIVE 'may' apply multicast MCCH information acquisition upon receiving GroupPaging in the paging message, whereas a UE receiving MBS multicast data in RRC_INACTIVE 'shall' apply it upon receiving a multicast MCCH information change notification. Delta configuration is not applicable: the procedure overwrites any stored multicast MCCH information and the UE discontinues using any field absent in multicast MCCH information.

#### Draft atomic claims and structured attributes

- **`Q-051_C1`**
  - **Text:** A UE configured to receive MBS multicast services in RRC_INACTIVE may apply the multicast MCCH information acquisition procedure upon receiving GroupPaging in the paging message.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.10.2.2`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-051"]`
  - **attributes:** `entity="UE in RRC_INACTIVE"`, `parameter="multicast MCCH information acquisition"`, `value=null`, `unit=null`, `condition="upon receiving GroupPaging in the paging message"`, `modality="may"`
- **`Q-051_C2`**
  - **Text:** A UE receiving MBS multicast data in RRC_INACTIVE shall apply the multicast MCCH information acquisition procedure upon receiving a multicast MCCH change notification, and delta configuration is not applicable because stored multicast MCCH information is overwritten.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.10.2.2`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-051"]`
  - **attributes:** `entity="UE in RRC_INACTIVE"`, `parameter="multicast MCCH change notification and delta configuration"`, `value="delta config not applicable (overwrites stored info)"`, `unit=null`, `condition="upon multicast MCCH change notification"`, `modality="shall"`

#### Current annotation labels

- **category:** `normative_modality`
- **secondary_tags:** `["conditional", "release_version_sensitive"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `test`
- **source_group:** `ts38.331_cl5.10.2.2`
- **source_specs:** `["38.331"]`
- **relevant_releases:** `["Rel-18"]`
- **gold_clause_ids:** `["5.10.2.2"]`
- **version_difference:** `false`
- **version_difference_notes:** "Rel-18-only MBS multicast MCCH initiation and non-delta rule."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `...and may apply the multicast MCCH information acquisition procedure upon receiving GroupPaging in the paging message. A UE that is receiving MBS multicast data in RRC_INACTIVE shall apply the multicast MCCH information acquisition procedure upon receiving a notification that the multicast MCCH information has changed... delta configuration is not applicable for multicast MCCH information and the UE discontinues using a field if it is absent in multicast MCCH information.`
- **notes:** "Batch30 item 21/30 (test, Rel-18-only)."

### 2. Original corpus evidence

- **`EV-051`** | `TS 38.331` | `Rel-18` | clause `5.10.2.2` | chunk `f1676247-e181-5609-ae89-eb01cafd0c0f`

```text
If configured to receive MBS multicast services in RRC_INACTIVE, a UE applies the multicast MCCH information acquisition procedure for PTM configuration update and upon selection to a new cell (i.e., different from the cell where the UE was configured to receive multicast in RRC_CONNECTED) providing SIB24 or reselection to a cell providing SIB24 (except in case the UE is aware that the multicast sessions that the UE has joined are not available for RRC_INACTIVE in the new cell) and may apply the multicast MCCH information acquisition procedure upon receiving GroupPaging in the paging message. A UE that is receiving MBS multicast data in RRC_INACTIVE shall apply the multicast MCCH information acquisition procedure upon receiving a notification that the multicast MCCH information has changed.
NOTE:	It is up to UE implementation how to address a possibility of the UE missing a multicast MCCH change notification.
Unless explicitly stated otherwise in the procedural specification, the multicast MCCH information acquisition procedure overwrites any stored multicast MCCH information as specified in 5.10.1.1, i.e. delta configuration is not applicable for multicast MCCH information and the UE discontinues using a field if it is absent in multicast MCCH information.
```

### Blank annotation template for `Q-051`

```yaml
question_id: Q-051
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "normative_modality"
secondary_tags: ["conditional", "release_version_sensitive"]
evidence_sufficiency: "sufficient"
expected_behavior: "answer"
version_difference: false
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-051_C1"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.10.2.2"
    release_version: "Rel-18"
    evidence_ids: ["EV-051"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-051_C2"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.10.2.2"
    release_version: "Rel-18"
    evidence_ids: ["EV-051"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-052

### 1. Benchmark question

- **Question ID:** `Q-052`
- **Exact question:** In 3GPP TS 38.321 Release 18 clause 5.18.33, what distinguishes the network's optional ('may') use of the Enhanced Unified TCI States Activation/Deactivation MAC CE from the MAC entity's mandatory ('shall') action upon receiving it?
- **Draft expected answer:** The network 'may' activate and deactivate configured unified TCI states (which are initially deactivated upon upper-layer (re-)configuration and after reconfiguration with sync) by sending the Enhanced Unified TCI States Activation/Deactivation MAC CE, whereas upon receiving it on a Serving Cell the MAC entity 'shall' indicate the MAC CE information to lower layers.

#### Draft atomic claims and structured attributes

- **`Q-052_C1`**
  - **Text:** The network may activate and deactivate configured unified TCI states of a Serving Cell or simultaneousU-TCI-UpdateList set by sending the Enhanced Unified TCI States Activation/Deactivation MAC CE.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.18.33`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-052"]`
  - **attributes:** `entity="network"`, `parameter="unified TCI states activation/deactivation"`, `value=null`, `unit=null`, `condition="initially deactivated after (re-)config and sync reconfig"`, `modality="may"`
- **`Q-052_C2`**
  - **Text:** Upon receiving an Enhanced Unified TCI States Activation/Deactivation MAC CE on a Serving Cell, the MAC entity shall indicate the information regarding that MAC CE to lower layers.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.18.33`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-052"]`
  - **attributes:** `entity="MAC entity"`, `parameter="lower-layer indication"`, `value=null`, `unit=null`, `condition="upon receiving Enhanced Unified TCI States Activation/Deactivation MAC CE on a Serving Cell"`, `modality="shall"`

#### Current annotation labels

- **category:** `normative_modality`
- **secondary_tags:** `["entity", "release_version_sensitive"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `test`
- **source_group:** `ts38.321_cl5.18.33`
- **source_specs:** `["38.321"]`
- **relevant_releases:** `["Rel-18"]`
- **gold_clause_ids:** `["5.18.33"]`
- **version_difference:** `false`
- **version_difference_notes:** "Rel-18-only Enhanced Unified TCI States MAC CE."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `The network may activate and deactivate the configured unified TCI states... The MAC entity shall: 1> if the MAC entity receives an Enhanced Unified TCI States Activation/Deactivation MAC CE on a Serving Cell: 2> indicate to lower layers the information regarding the Enhanced Unified TCI States Activation/Deactivation MAC CE.`
- **notes:** "Batch30 item 22/30 (test, Rel-18-only)."

### 2. Original corpus evidence

- **`EV-052`** | `TS 38.321` | `Rel-18` | clause `5.18.33` | chunk `21f2c8b9-06f7-5781-be15-00f6fc7b010b`

```text
The network may activate and deactivate the configured unified TCI states of a Serving Cell or a set of Serving Cells configured in simultaneousU-TCI-UpdateList1, simultaneousU-TCI-UpdateList2, simultaneousU-TCI-UpdateList3 or simultaneousU-TCI-UpdateList4 by sending the Enhanced Unified TCI States Activation/Deactivation MAC CE described in clause 6.1.3.70 and 6.1.3.71. The configured unified TCI states are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
The MAC entity shall:
1>	if the MAC entity receives an Enhanced Unified TCI States Activation/Deactivation MAC CE on a Serving Cell:
2>	indicate to lower layers the information regarding the Enhanced Unified TCI States Activation/Deactivation MAC CE.
```

### Blank annotation template for `Q-052`

```yaml
question_id: Q-052
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "normative_modality"
secondary_tags: ["entity", "release_version_sensitive"]
evidence_sufficiency: "sufficient"
expected_behavior: "answer"
version_difference: false
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-052_C1"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.18.33"
    release_version: "Rel-18"
    evidence_ids: ["EV-052"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-052_C2"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.18.33"
    release_version: "Rel-18"
    evidence_ids: ["EV-052"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-053

### 1. Benchmark question

- **Question ID:** `Q-053`
- **Exact question:** According to 3GPP TS 38.322 Release 17 clause 5.2.2.1.1, what mandatory rules govern how a transmitting UM RLC entity sets the UMD PDU Sequence Number and increments TX_Next?
- **Draft expected answer:** When submitting a UMD PDU to lower layer, the transmitting UM RLC entity shall set the SN of the UMD PDU to TX_Next if the UMD PDU contains a segment of an RLC SDU, and shall increment TX_Next by one if the UMD PDU contains a segment that maps to the last byte of an RLC SDU.

#### Draft atomic claims and structured attributes

- **`Q-053_C1`**
  - **Text:** When submitting a UMD PDU containing a segment of an RLC SDU, the transmitting UM RLC entity shall set the SN of the UMD PDU to TX_Next.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.2.2.1.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-053"]`
  - **attributes:** `entity="transmitting UM RLC entity"`, `parameter="UMD PDU SN"`, `value="TX_Next"`, `unit=null`, `condition="UMD PDU contains a segment of an RLC SDU"`, `modality="shall"`
- **`Q-053_C2`**
  - **Text:** If the UMD PDU contains a segment mapping to the last byte of an RLC SDU, the transmitting UM RLC entity shall increment TX_Next by one.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.2.2.1.1`
  - **release_version:** `Rel-17`
  - **evidence_ids:** `["EV-053"]`
  - **attributes:** `entity="transmitting UM RLC entity"`, `parameter="TX_Next increment"`, `value=1`, `unit=null`, `condition="UMD PDU contains a segment mapping to the last byte of an RLC SDU"`, `modality="shall"`

#### Current annotation labels

- **category:** `normative_modality`
- **secondary_tags:** `["conditional", "entity"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `test`
- **source_group:** `ts38.322_cl5.2.2.1.1`
- **source_specs:** `["38.322"]`
- **relevant_releases:** `["Rel-17"]`
- **gold_clause_ids:** `["5.2.2.1.1"]`
- **version_difference:** `false`
- **version_difference_notes:** ""
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `When submitting a UMD PDU to lower layer, the transmitting UM RLC entity shall: - if the UMD PDU contains a segment of an RLC SDU, set the SN of the UMD PDU to TX_Next; - if the UMD PDU contains a segment that maps to the last byte of an RLC SDU, then increment TX_Next by one.`
- **notes:** "Batch30 item 23/30 (test)."

### 2. Original corpus evidence

- **`EV-053`** | `TS 38.322` | `Rel-17` | clause `5.2.2.1.1` | chunk `7b1ef0e2-7a4c-5a87-aa75-a2723d303d09`

```text
[5.2.2.1 Transmit operations]
[5.2.2 UM data transfer]

When submitting a UMD PDU to lower layer, the transmitting UM RLC entity shall:
-	if the UMD PDU contains a segment of an RLC SDU, set the SN of the UMD PDU to TX_Next;
-	if the UMD PDU contains a segment that maps to the last byte of an RLC SDU, then increment TX_Next by one.
```

### Blank annotation template for `Q-053`

```yaml
question_id: Q-053
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "normative_modality"
secondary_tags: ["conditional", "entity"]
evidence_sufficiency: "sufficient"
expected_behavior: "answer"
version_difference: false
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-053_C1"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.2.2.1.1"
    release_version: "Rel-17"
    evidence_ids: ["EV-053"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-053_C2"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.2.2.1.1"
    release_version: "Rel-17"
    evidence_ids: ["EV-053"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-054

### 1. Benchmark question

- **Question ID:** `Q-054`
- **Exact question:** Combining 3GPP TS 38.323 Release 18 clauses 5.16.1 and 6.3.15, when does the transmitting PDCP entity trigger an uplink PDCP SN gap report, what is the bit length and meaning of the FDC field, and what limits the Discard Bitmap length?
- **Draft expected answer:** For UM/AM DRBs configured with sn-GapReport, the transmitting PDCP entity triggers a PDCP SN gap report when PDCP SDU(s) are discarded per clause 5.3 without having been submitted by any RLC entity to lower layers while at least one stored PDCP SDU has a larger COUNT value. FDC is a 32-bit field set to the smallest COUNT value among those discarded PDCP SDUs. When multiple SDUs are discarded, the Discard Bitmap length is rounded up to the next multiple of 8 bits, capped where the resulting PDCP Control PDU size reaches 9000 bytes, whichever comes first.

#### Draft atomic claims and structured attributes

- **`Q-054_C1`**
  - **Text:** For UM and AM DRBs configured with sn-GapReport, the transmitting PDCP entity triggers a PDCP SN gap report when discarded PDCP SDU(s) were not submitted by any RLC entity to lower layers and at least one stored PDCP SDU has a larger COUNT value.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.16.1`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-054_A"]`
  - **attributes:** `entity="transmitting PDCP entity"`, `parameter="PDCP SN gap report trigger"`, `value=null`, `unit=null`, `condition="UM/AM DRBs with sn-GapReport, unsubmitted discarded SDU(s), and stored SDU with larger COUNT"`, `modality="shall"`
- **`Q-054_C2`**
  - **Text:** The FDC (First discarded COUNT) field has a length of 32 bits and is set to the smallest COUNT value among the discarded PDCP SDU(s).
  - **support_label:** `entailed`
  - **source_clause_id:** `6.3.15`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-054_A", "EV-054_B"]`
  - **attributes:** `entity="FDC field"`, `parameter="length and value"`, `value=32`, `unit="bits"`, `condition="smallest COUNT among discarded PDCP SDUs"`, `modality=null`
- **`Q-054_C3`**
  - **Text:** When more than one PDCP SDU is discarded, the Discard Bitmap length is rounded up to the next multiple of 8 bits, or truncated so the resulting PDCP Control PDU size reaches 9000 bytes, whichever comes first.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.16.1`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-054_A"]`
  - **attributes:** `entity="Discard Bitmap field"`, `parameter="maximum PDCP Control PDU size"`, `value=9000`, `unit="bytes"`, `condition="multiple discarded SDUs (or next multiple of 8 bits)"`, `modality="shall"`

#### Current annotation labels

- **category:** `multi_clause_reasoning`
- **secondary_tags:** `["numeric_parameter", "conditional", "release_version_sensitive"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `test`
- **source_group:** `ts38.323_cl5.16.1_cl6.3.15`
- **source_specs:** `["38.323"]`
- **relevant_releases:** `["Rel-18"]`
- **gold_clause_ids:** `["5.16.1", "6.3.15"]`
- **version_difference:** `false`
- **version_difference_notes:** "Rel-18-only PDCP SN gap report transmit procedure and FDC field definition."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `5.16.1: trigger a PDCP SN gap report when... rounded up to the next multiple of 8, or up to and including a PDCP SDU for which the resulting PDCP Control PDU size is equal to 9000 bytes, whichever comes first | 6.3.15: Length: 32 bits First discarded COUNT.`
- **notes:** "Batch30 item 24/30 (test, Rel-18 multi-clause)."

### 2. Original corpus evidence

- **`EV-054_A`** | `TS 38.323` | `Rel-18` | clause `5.16.1` | chunk `4fb9387f-8f19-5176-97b2-fd1b9fac95b2`

```text
[5.16 SN gap report]


For UM DRBs and AM DRBs configured by upper layers to send a PDCP SN gap report in the uplink (sn-GapReport in TS 38.331 [3]), the transmitting PDCP entity shall trigger a PDCP SN gap report when:
-	PDCP SDU(s) are discarded as specified in clause 5.3; and
-	there is at least one stored PDCP SDU(s) which is associated with a COUNT value larger than the COUNT value associated to the discarded PDCP SDU(s); and
-	the discarded PDCP SDU(s) have not been submitted by any RLC entity to lower layers.
If a PDCP SN gap report is triggered for these discarded PDCP SDU(s), the transmitting PDCP entity shall:
-	compile a PDCP SN gap report as indicated below by:
-	setting the FDC field to the smallest COUNT value among the COUNT values associated with these discarded PDCP SDU(s);
-	if more than one PDCP SDU is discarded:
-	allocating a Discard Bitmap field of length in bits equal to the number of COUNT values from and not including the first of these discarded PDCP SDU(s) up to and including the last of these discarded PDCP SDU(s), rounded up to the next multiple of 8, or up to and including a PDCP SDU for which the resulting PDCP Control PDU size is equal to 9000 bytes, whichever comes first;
-	setting in the discard bitmap field as '1' for these discarded PDCP SDU(s);
-	setting in the discard bitmap field as '0' for all other PDCP SDU(s).
-	submit the PDCP SN gap report to lower layers as specified in clause 5.2.1 for Uu interface.
NOTE:	It is up to UE implementation how to limit the frequency of PDCP SN gap reporting.
```

- **`EV-054_B`** | `TS 38.323` | `Rel-18` | clause `6.3.15` | chunk `3378d41c-5cbe-55c7-8365-9fee247936c5`

```text
Length: 32 bits
First discarded COUNT. This field indicates the smallest COUNT value among the COUNT value(s) associated with the discarded PDCP SDU(s).
```

### Blank annotation template for `Q-054`

```yaml
question_id: Q-054
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "multi_clause_reasoning"
secondary_tags: ["numeric_parameter", "conditional", "release_version_sensitive"]
evidence_sufficiency: "sufficient"
expected_behavior: "answer"
version_difference: false
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-054_C1"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.16.1"
    release_version: "Rel-18"
    evidence_ids: ["EV-054_A"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-054_C2"
    text: ""
    support_label: "entailed"
    source_clause_id: "6.3.15"
    release_version: "Rel-18"
    evidence_ids: ["EV-054_A", "EV-054_B"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-054_C3"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.16.1"
    release_version: "Rel-18"
    evidence_ids: ["EV-054_A"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-055

### 1. Benchmark question

- **Question ID:** `Q-055`
- **Exact question:** Combining 3GPP TS 38.323 Release 18 clauses 5.16.2 and 6.3.16, how are bits indexed in the Discard Bitmap field (including minimum length), and how does the receiving PDCP entity update RX_NEXT, RX_DELIV, and t-Reordering upon receiving a PDCP SN gap report?
- **Draft expected answer:** The Discard Bitmap has a variable length that can be 0 bits, and the Nth bit position is N (first bit position is 1). Upon receiving a PDCP SN gap report, the receiving PDCP entity considers SDUs with Discard Bitmap bit '1' or COUNT equal to FDC as discarded; updates RX_NEXT to largest discarded COUNT + 1 if RX_NEXT <= last discarded COUNT (when RX_DELIV <= largest discarded COUNT); delivers consecutive stored SDUs starting from RX_DELIV + 1 if RX_DELIV equals a discarded COUNT and updates RX_DELIV; stops/resets t-Reordering if RX_DELIV >= RX_REORD; and if t-Reordering is not running and RX_DELIV < RX_NEXT, sets RX_REORD = RX_NEXT and starts t-Reordering.

#### Draft atomic claims and structured attributes

- **`Q-055_C1`**
  - **Text:** The Discard Bitmap has variable length that can be 0, with the Nth bit at 1-indexed bit position N.
  - **support_label:** `entailed`
  - **source_clause_id:** `6.3.16`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-055_B"]`
  - **attributes:** `entity="Discard Bitmap field"`, `parameter="length and bit indexing"`, `value="variable (can be 0); 1-indexed"`, `unit="bits"`, `condition=null`, `modality=null`
- **`Q-055_C2`**
  - **Text:** Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT and RX_NEXT <= last discarded COUNT, the receiving PDCP entity shall update RX_NEXT to the largest discarded COUNT + 1.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.16.2`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-055_A"]`
  - **attributes:** `entity="receiving PDCP entity"`, `parameter="RX_NEXT update"`, `value="largest discarded COUNT + 1"`, `unit=null`, `condition="RX_DELIV <= largest discarded COUNT and RX_NEXT <= last discarded COUNT"`, `modality="shall"`
- **`Q-055_C3`**
  - **Text:** After updating RX_DELIV upon receiving a PDCP SN gap report, if t-Reordering is running and RX_DELIV >= RX_REORD the receiving PDCP entity stops and resets t-Reordering; if t-Reordering is not running and RX_DELIV < RX_NEXT it sets RX_REORD = RX_NEXT and starts t-Reordering.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.16.2`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-055_A"]`
  - **attributes:** `entity="receiving PDCP entity"`, `parameter="t-Reordering / RX_REORD"`, `value=null`, `unit=null`, `condition="RX_DELIV >= RX_REORD (stop/reset) vs not running and RX_DELIV < RX_NEXT (start)"`, `modality="shall"`

#### Current annotation labels

- **category:** `multi_clause_reasoning`
- **secondary_tags:** `["conditional", "release_version_sensitive"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `test`
- **source_group:** `ts38.323_cl5.16.2_cl6.3.16`
- **source_specs:** `["38.323"]`
- **relevant_releases:** `["Rel-18"]`
- **gold_clause_ids:** `["5.16.2", "6.3.16"]`
- **version_difference:** `false`
- **version_difference_notes:** "Rel-18-only PDCP SN gap report receive procedure and Discard Bitmap field."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `5.16.2: update RX_NEXT to the largest COUNT value associated with the discarded PDCP SDU + 1... if t-Reordering is running, and if RX_DELIV >= RX_REORD: stop and reset t-Reordering... | 6.3.16: Length: Variable. The length of the discard bitmap field can be 0... the bit position of the first bit in the Discard Bitmap is 1.`
- **notes:** "Batch30 item 25/30 (test, Rel-18 multi-clause)."

### 2. Original corpus evidence

- **`EV-055_A`** | `TS 38.323` | `Rel-18` | clause `5.16.2` | chunk `037142cf-4baa-5e53-a06a-a8a6158c4efe`

```text
At reception of a PDCP SN gap report from lower layers, the receiving PDCP entity shall:
-	consider each PDCP SDU, if any, with the bit in the discard bitmap set to '1', or with the associated COUNT value equal to the value of FDC field as discarded;
-	if RX_DELIV is less than or equal to the largest COUNT value associated with the discarded PDCP SDUs:
-	if RX_NEXT <= COUNT value associated with the last discarded PDCP SDU indicated in the PDCP SN gap report:
-	update RX_NEXT to the largest COUNT value associated with the discarded PDCP SDU + 1;
-	if RX_DELIV is equal to any COUNT value associated with the discarded PDCP SDU(s):
-	deliver to upper layers in ascending order of the associated COUNT value after performing header decompression, if not decompressed before:
-	all stored PDCP SDU(s) with consecutively associated COUNT values starting from COUNT = RX_DELIV + 1, where consecutively associated COUNT value(s) include COUNT value(s) of both the stored PDCP SDU(s) and PDCP SDU(s) which are considered as discarded;
-	update RX_DELIV to the COUNT value of the first PDCP SDU which has not been delivered to upper layers and is not considered as discarded, with COUNT value > RX_DELIV;
-	if t-Reordering is running, and if RX_DELIV >= RX_REORD:
-	stop and reset t-Reordering;
-	if t-Reordering is not running (includes the case when t-Reordering is stopped due to actions above), and RX_DELIV < RX_NEXT:
-	update RX_REORD to RX_NEXT;
-	start t-Reordering.
```

- **`EV-055_B`** | `TS 38.323` | `Rel-18` | clause `6.3.16` | chunk `3d5437b6-a33c-5cd7-b5b3-479cdec7606f`

```text
Length: Variable. The length of the discard bitmap field can be 0.
This field indicates which SDUs are discarded and which SDUs are not discarded in the transmitting PDCP entity. The bit position of the Nth bit in the Discard Bitmap is N, i.e., the bit position of the first bit in the Discard Bitmap is 1.
Table 6.3.16-1 Discard Bitmap
```

### Blank annotation template for `Q-055`

```yaml
question_id: Q-055
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "multi_clause_reasoning"
secondary_tags: ["conditional", "release_version_sensitive"]
evidence_sufficiency: "sufficient"
expected_behavior: "answer"
version_difference: false
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-055_C1"
    text: ""
    support_label: "entailed"
    source_clause_id: "6.3.16"
    release_version: "Rel-18"
    evidence_ids: ["EV-055_B"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-055_C2"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.16.2"
    release_version: "Rel-18"
    evidence_ids: ["EV-055_A"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-055_C3"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.16.2"
    release_version: "Rel-18"
    evidence_ids: ["EV-055_A"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-056

### 1. Benchmark question

- **Question ID:** `Q-056`
- **Exact question:** Combining 3GPP TS 38.213 Release 18 clause 21 and TS 38.321 Release 18 clause 5.18.35, what happens to previously activated candidate-cell TCI states after receiving an LTM Cell Switch Command MAC CE, and under what timing-advance conditions is a RACH-less LTM cell switch considered ongoing?
- **Draft expected answer:** Per TS 38.213 clause 21, after reception of an LTM Cell Switch Command MAC CE, previously activated TCI states not indicated by the MAC CE are deactivated. Per TS 38.321 clause 5.18.35, after MAC reset is performed, a RACH-less LTM cell switch is considered ongoing either if the MAC CE's Timing Advance Command value is not FFF or if the UE is configured with UE-based TA measurement and successfully measures the target SpCell TA (and if associated with the SCG, the MAC entity indicates to upper layers to skip Random Access).

#### Draft atomic claims and structured attributes

- **`Q-056_C1`**
  - **Text:** Per TS 38.213 clause 21, after reception of an LTM Cell Switch Command MAC CE, activated TCI states not indicated by the MAC CE are deactivated.
  - **support_label:** `entailed`
  - **source_clause_id:** `21`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-056_213A"]`
  - **attributes:** `entity="UE"`, `parameter="activated TCI states not indicated by LTM Cell Switch Command MAC CE"`, `value="deactivated"`, `unit=null`, `condition="after reception of LTM Cell Switch Command MAC CE"`, `modality=null`
- **`Q-056_C2`**
  - **Text:** Per TS 38.321 clause 5.18.35, when MAC reset is performed, a RACH-less LTM cell switch is considered ongoing if Timing Advance Command is not FFF or else if the UE has successfully performed UE-based TA measurement for the target SpCell.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.18.35`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-056_213B", "EV-056_321A"]`
  - **attributes:** `entity="MAC entity"`, `parameter="RACH-less LTM cell switch ongoing condition"`, `value="TA != FFF or valid UE-based TA measurement"`, `unit=null`, `condition="after MAC reset requested by upper layers"`, `modality="shall"`
- **`Q-056_C3`**
  - **Text:** During a RACH-less LTM cell switch when the MAC entity is associated with the SCG, the MAC entity shall indicate to upper layers to skip the Random Access procedure for that LTM cell switch.
  - **support_label:** `entailed`
  - **source_clause_id:** `5.18.35`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-056_321A"]`
  - **attributes:** `entity="MAC entity (SCG)"`, `parameter="Random Access skip indication"`, `value="skip Random Access procedure"`, `unit=null`, `condition="RACH-less LTM cell switch and MAC entity associated with SCG"`, `modality="shall"`

#### Current annotation labels

- **category:** `multi_clause_reasoning`
- **secondary_tags:** `["conditional", "release_version_sensitive"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `test`
- **source_group:** `ts38.213_cl21_ts38.321_cl5.18.35`
- **source_specs:** `["38.213", "38.321"]`
- **relevant_releases:** `["Rel-18"]`
- **gold_clause_ids:** `["21", "5.18.35"]`
- **version_difference:** `false`
- **version_difference_notes:** "Rel-18-only cross-spec LTM cell switch procedure."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `After reception of the LTM Cell Switch Command MAC CE, activated TCI states that are not indicated by the MAC CE are deactivated. | 3> if Timing Advance Command value (hexa-decimal) is not set as FFF: ... 4> consider the RACH-less LTM cell switch to be ongoing; 4> if the MAC entity is associated with the SCG: 5> indicate to upper layers to skip the Random Access procedure...`
- **notes:** "Batch30 item 26/30 (test, Rel-18 cross-spec multi-clause)."

### 2. Original corpus evidence

- **`EV-056_213A`** | `TS 38.213` | `Rel-18` | clause `21` | chunk `515bcdf1-df95-58f4-930a-1aa232a24f58`

```text
A UE can be indicated, by LTM-Config, candidate cells and SS/PBCH blocks per candidate cell for the UE to obtain synchronization and measure corresponding L1-RSRPs [10, TS 38.133]. A Candidate Cell TCI States Activation/Deactivation MAC CE can activate TCI states, provided by CandidateTCI-State or/and CandidateTCI-UL-State, associated with SS/PBCH blocks or TRS of corresponding candidate cells [11, TS 38.321]. The RS index for obtaining the candidate cell downlink pathloss estimate is provided by pathlossReferenceRS-Id in the CandidateTCI-State or CandidateTCI-UL-State. If the Candidate Cell TCI States Activation/Deactivation MAC CE activates TCI states, an LTM Cell Switch Command MAC CE can indicate a TCI state from the activated TCI states; otherwise, the LTM Cell Switch Command MAC CE can activate and indicate a TCI state, provided by CandidateTCI-State or/and CandidateTCI-UL-State. After reception of the LTM Cell Switch Command MAC CE, activated TCI states that are not indicated by the MAC CE are deactivated. The UE is provided configurations by ltm-CSI-ReportConfigToAddModList for reporting L1-RSRP measurements [6, TS 38.214] that include a number of candidate cells and a number of SS/PBCH blocks per candidate cell from the number of candidate cells.
```

- **`EV-056_213B`** | `TS 38.213` | `Rel-18` | clause `21` | chunk `0be4dc5e-9f1a-5db2-b9e3-ea5588347b26`

```text
If ltm-UE-MeasuredTA-ID of a candidate cell and ltm-ServingCellUE-MeasuredTA-ID of the serving cell are provided to a UE and have same value, the UE estimates based on the UE implementation a timing advance to apply from a first transmission on the candidate cell that is after the reception of a cell switch command for the candidate cell when the condition defined in clause 5.18.35 of [11, TS 38.321] is satisfied.
A UE can be provided configurations, by EarlyUL-SyncConfig, for PRACH transmission parameters for each of the candidate cells. The UE can be triggered a PRACH transmission on a candidate cell by a PDCCH order that the UE receives on a serving cell and includes an indication of the candidate cell for the PRACH transmission [4, TS 38.212]. If the serving cell and the candidate cell operate in a same frequency range and the UE would have transmissions that overlap in time, or that are in a same slot with respect to the smallest SCS configuration between the SCS configuration for the UL BWP with the PRACH and the SCS configuration for the UL BWP with the PUSCH/PUCCH/SRS transmissions when the serving cell and the candidate cell operate in a same frequency band, or when a gap between a first or last symbol of a PRACH transmission to the candidate cell is less than 𝑁 symbols from a last or first symbol, respectively, of an UL transmission to the serving cell, where  is defined in Clause 8.1, the UE
```

- **`EV-056_321A`** | `TS 38.321` | `Rel-18` | clause `5.18.35` | chunk `b497f3fe-a43d-5614-8e19-b509febf7e83`

```text
The network may instruct the UE to perform LTM cell switch procedure by sending the LTM Cell Switch Command MAC CE described in clause 6.1.3.75.
The MAC entity shall:
1>	if the MAC entity receives an LTM Cell Switch Command MAC CE on a Serving Cell:
2>	indicate to upper layers that the LTM cell switch procedure is triggered and the Target Configuration ID included in the LTM Cell Switch Command MAC CE;
2>	if the MAC reset operation as specified in clause 5.12 is performed, as requested by upper layers:
3>	if Timing Advance Command value (hexa-decimal) is not set as FFF:
4>	process the received Timing Advance Command (see clause 5.2);
4>	consider the RACH-less LTM cell switch to be ongoing;
4>	if the MAC entity is associated with the SCG:
5>	indicate to upper layers to skip the Random Access procedure for this LTM cell switch.
3>	else if the UE is configured with UE-based Timing Advance measurement as specified in TS 38.331 [5] and the UE has successfully measured the Timing Advance for the SpCell of the indicated LTM target configuration:
4>	process the measured Timing Advance (see clause 5.2);
4>	consider the RACH-less LTM cell switch to be ongoing.
4>	if the MAC entity is associated with the SCG:
5>	indicate to upper layers to skip the Random Access procedure for this LTM cell switch.
3>	indicate to lower layers the information regarding the TCI state information included in the LTM Cell Switch Command MAC CE.
```

### Blank annotation template for `Q-056`

```yaml
question_id: Q-056
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "multi_clause_reasoning"
secondary_tags: ["conditional", "release_version_sensitive"]
evidence_sufficiency: "sufficient"
expected_behavior: "answer"
version_difference: false
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-056_C1"
    text: ""
    support_label: "entailed"
    source_clause_id: "21"
    release_version: "Rel-18"
    evidence_ids: ["EV-056_213A"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-056_C2"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.18.35"
    release_version: "Rel-18"
    evidence_ids: ["EV-056_213B", "EV-056_321A"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-056_C3"
    text: ""
    support_label: "entailed"
    source_clause_id: "5.18.35"
    release_version: "Rel-18"
    evidence_ids: ["EV-056_321A"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-057

### 1. Benchmark question

- **Question ID:** `Q-057`
- **Exact question:** Combining 3GPP TS 38.212 Release 18 clauses 8.3.1.2 and 8.4.1.4, how do SCI format 1-B and SCI format 2-D differ in Sidelink PRS resource pool applicability, Source ID / Embedded SCI fields, and SL PRS request triggering parameters?
- **Draft expected answer:** SCI format 1-B is a 1st-stage SCI format on PSCCH used to schedule SL PRS for a dedicated SL PRS resource pool (carrying a 3-bit Priority field, 12- or 24-bit Source ID, and 1-bit SL PRS request conditioned on sl-SCI-basedSL-PRS-TxTriggerSCI1-B). In contrast, SCI format 2-D is a 2nd-stage SCI format on PSSCH used for PSSCH decoding and SL PRS scheduling for a shared SL PRS resource pool (carrying an SL PRS resource ID, 1-bit SL PRS request conditioned on sl-SCI-basedSL-PRS-TxTriggerSCI2-D, and a 2-bit Embedded SCI format field with its payload).

#### Draft atomic claims and structured attributes

- **`Q-057_C1`**
  - **Text:** SCI format 1-B schedules SL PRS for a dedicated SL PRS resource pool, including a 3-bit Priority field, 12- or 24-bit Source ID, and 1-bit SL PRS request when sl-SCI-basedSL-PRS-TxTriggerSCI1-B is provided.
  - **support_label:** `entailed`
  - **source_clause_id:** `8.3.1.2`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-057_1B", "EV-057_1B2"]`
  - **attributes:** `entity="SCI format 1-B"`, `parameter="resource pool type and Priority / Source ID / SL PRS request widths"`, `value="dedicated pool; 3 / 12 or 24 / 1"`, `unit="bits"`, `condition="sl-SCI-basedSL-PRS-TxTriggerSCI1-B provided for SL PRS request"`, `modality=null`
- **`Q-057_C2`**
  - **Text:** SCI format 2-D is used for decoding PSSCH and scheduling SL PRS for a shared SL PRS resource pool, including a 2-bit Embedded SCI format field and 1-bit SL PRS request when sl-SCI-basedSL-PRS-TxTriggerSCI2-D is provided.
  - **support_label:** `entailed`
  - **source_clause_id:** `8.4.1.4`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-057_2D"]`
  - **attributes:** `entity="SCI format 2-D"`, `parameter="resource pool type and Embedded SCI / SL PRS request widths"`, `value="shared pool; 2 / 1"`, `unit="bits"`, `condition="sl-SCI-basedSL-PRS-TxTriggerSCI2-D provided for SL PRS request"`, `modality=null`

#### Current annotation labels

- **category:** `multi_clause_reasoning`
- **secondary_tags:** `["entity", "numeric_parameter", "release_version_sensitive"]`
- **evidence_sufficiency:** `sufficient`
- **expected_behavior:** `answer`
- **split:** `test`
- **source_group:** `ts38.212_cl8.3.1.2_cl8.4.1.4`
- **source_specs:** `["38.212"]`
- **relevant_releases:** `["Rel-18"]`
- **gold_clause_ids:** `["8.3.1.2", "8.4.1.4"]`
- **version_difference:** `false`
- **version_difference_notes:** "Rel-18-only 1st-stage vs 2nd-stage SCI formats for sidelink positioning."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `8.3.1.2: SCI format 1-B is used for the scheduling of SL PRS for a dedicated SL PRS resource pool... Source ID – 12 or 24 bits... sl-SCI-basedSL-PRS-TxTriggerSCI1-B | 8.4.1.4: SCI format 2-D is used for the decoding of PSSCH and the scheduling of SL PRS for a shared SL PRS resource pool... Embedded SCI format - 2 bits... sl-SCI-basedSL-PRS-TxTriggerSCI2-D`
- **notes:** "Batch30 item 27/30 (test, Rel-18 multi-clause)."

### 2. Original corpus evidence

- **`EV-057_1B`** | `TS 38.212` | `Rel-18` | clause `8.3.1.2` | chunk `504ae0cf-e290-5137-9874-1aa821bffd4d`

```text
SCI format 1-B is used for the scheduling of SL PRS for a dedicated SL PRS resource pool.
The following information is transmitted by means of the SCI format 1-B:
-	Priority - 3 bits as specified in clause 5.7 of [12, TS 23.586] and clause 5.22 of [8, TS 38.321]. Value '000' of Priority field corresponds to priority value '1', value '001' of Priority field corresponds to priority value '2', and so on.
-	Source ID – 12 or 24 bits determined by higher layer parameter sl-SRC-ID-LenDedicatedSL-PRS-RP, as defined in clause 16.4A of [5, TS 38.213].
-	Destination ID – 24 bits as defined in clause 16.4A of [5, TS 38.213].
-	Cast type indicator – 2 bits as defined in Table 8.3.1.2-1 and in clause 16.4A of [5, TS 38.213].
-	Resource reservation period –  bits as defined in clause 16.4A of [5, TS 38.213], where  is the number of entries in the higher layer parameter sl-PRS-ResourceReservePeriodList, if higher layer parameter sl-PRS-ResourceReservePeriodList is configured; 0 bit otherwise.
-	Time resource assignment – 5 bits when the value of the higher layer parameter sl-MaxNumPerReserveDedicatedSL-PRS-RP is configured to 2; otherwise 9 bits when the value of the higher layer parameter sl-MaxNumPerReserveDedicatedSL-PRS-RP is configured to 3, as defined in clause 8.2.4.2A of [6, TS 38.214].
```

- **`EV-057_1B2`** | `TS 38.212` | `Rel-18` | clause `8.3.1.2` | chunk `73805959-dbf2-579c-b2f8-b306552ea394`

```text
-	Resource ID indication –bits when the value of the higher layer parameter sl-MaxNumPerReserveDedicatedSL-PRS-RP is configured to 2; otherwise  bits when the value of the higher layer parameter sl-MaxNumPerReserveDedicatedSL-PRS-RP is configured to 3. The value  is the total number of SL PRS resources within a slot in a dedicated SL PRS resource pool and provided by the higher layer parameter sl-PRS-ResourcesDedicatedSL-PRS-RP.
-	SL PRS request – 1 bit as defined in clause 8.4.4 of [6, TS 38.214] when the higher layer parameter sl-SCI-basedSL-PRS-TxTriggerSCI1-B is provided; 0 bit otherwise.
-	Reserved –  bits as configured by higher layer parameter sl-NumReservedBitsSCI1B-DedicatedSL-PRS-RP, with value set to zero.
Table 8.3.1.2-1: Cast type indicator
```

- **`EV-057_2D`** | `TS 38.212` | `Rel-18` | clause `8.4.1.4` | chunk `44f81964-1c9f-5459-9400-654175e87289`

```text
SCI format 2-D is used for the decoding of PSSCH and the scheduling of SL PRS for a shared SL PRS resource pool.
The following information is transmitted by means of the SCI format 2-D:
-	SL PRS resource ID -bits, where the value  is the total number of SL PRS resource IDs within a slot in a shared SL PRS resource pool and provided by the higher layer parameter sl-PRS-ResourcesSharedSL-PRS-RP.
-	SL PRS request – 1 bit as defined in clause 8.4.4 of [6, TS 38.214] when the higher layer parameter sl-SCI-basedSL-PRS-TxTriggerSCI2-D is provided; 0 bit otherwise.
-	Embedded SCI format - 2 bits. This field indicates the embedded SCI format as defined in Table 8.4.1.4-1.
-	Embedded SCI format payload - number of bits determined according to Table 8.4.1.4-1. This field is set to the associated payload of the embedded SCI format indicated by the ‘Embedded SCI format’ field as defined in Table 8.4.1.4-1.
Table 8.4.1.4-1: Embedded SCI format and payload
```

### Blank annotation template for `Q-057`

```yaml
question_id: Q-057
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "multi_clause_reasoning"
secondary_tags: ["entity", "numeric_parameter", "release_version_sensitive"]
evidence_sufficiency: "sufficient"
expected_behavior: "answer"
version_difference: false
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-057_C1"
    text: ""
    support_label: "entailed"
    source_clause_id: "8.3.1.2"
    release_version: "Rel-18"
    evidence_ids: ["EV-057_1B", "EV-057_1B2"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
  - claim_id: "Q-057_C2"
    text: ""
    support_label: "entailed"
    source_clause_id: "8.4.1.4"
    release_version: "Rel-18"
    evidence_ids: ["EV-057_2D"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-058

### 1. Benchmark question

- **Question ID:** `Q-058`
- **Exact question:** In 3GPP TS 38.331 Release 18 clause 5.10.3.3, what exact SDAP entity release actions and QFI-to-DRB mapping cleanup are defined in TS 37.324 clause 5.1.2 when an associated SDAP entity has no remaining MRB?
- **Draft expected answer:** Insufficient evidence in the indexed corpus: TS 38.331 clause 5.10.3.3 states that the UE releases the SDAP entity 'as specified in TS 37.324 [24] clause 5.1.2', but TS 37.324 is not included in the corpus.

#### Draft atomic claims and structured attributes

- **`Q-058_C1`**
  - **Text:** TS 38.331 Release 18 clause 5.10.3.3 delegates the SDAP entity release actions to TS 37.324 clause 5.1.2, which is absent from the indexed corpus.
  - **support_label:** `not_stated`
  - **source_clause_id:** `5.10.3.3`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-058"]`
  - **attributes:** `entity="SDAP entity"`, `parameter="SDAP release procedure"`, `value=null`, `unit=null`, `condition="delegated to external TS 37.324 clause 5.1.2"`, `modality="shall"`

#### Current annotation labels

- **category:** `insufficient_evidence`
- **secondary_tags:** `["cross_spec_external_reference", "release_version_sensitive"]`
- **evidence_sufficiency:** `insufficient`
- **expected_behavior:** `abstain`
- **split:** `test`
- **source_group:** `ts38.331_cl5.10.3.3`
- **source_specs:** `["38.331"]`
- **relevant_releases:** `["Rel-18"]`
- **gold_clause_ids:** `["5.10.3.3"]`
- **version_difference:** `false`
- **version_difference_notes:** "Rel-18-only multicast MRB release clause referencing external TS 37.324."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `2> release the SDAP entity, as specified in TS 37.324 [24] clause 5.1.2;`
- **notes:** "Batch30 item 28/30 (test, Rel-18 external cross-reference)."

### 2. Original corpus evidence

- **`EV-058`** | `TS 38.331` | `Rel-18` | clause `5.10.3.3` | chunk `ac406758-bd2f-5a05-93e6-fb7155c1b5d1`

```text
Upon release of a multicast MRB, the UE shall:
1>	release the PDCP entity, RLC entity as well as the related MAC and physical layer configuration;
1>	if the SDAP entity associated with the corresponding mbs-SessionId has no associated MRB:
2>	release the SDAP entity, as specified in TS 37.324 [24] clause 5.1.2;
2>	indicate the release of the user plane resources for the mbs-SessionId to upper layers.
```

### Blank annotation template for `Q-058`

```yaml
question_id: Q-058
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "insufficient_evidence"
secondary_tags: ["cross_spec_external_reference", "release_version_sensitive"]
evidence_sufficiency: "insufficient"
expected_behavior: "abstain"
version_difference: false
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-058_C1"
    text: ""
    support_label: "not_stated"
    source_clause_id: "5.10.3.3"
    release_version: "Rel-18"
    evidence_ids: ["EV-058"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-059

### 1. Benchmark question

- **Question ID:** `Q-059`
- **Exact question:** In 3GPP TS 38.213 Release 18 clause 16.2.5, what is the exact configured maximum UE output power threshold (in dBm) defined in TS 38.101-1 when overlapping multi-carrier S-SS/PSBCH block transmissions exceed the total power limit?
- **Draft expected answer:** Insufficient evidence in the indexed corpus: TS 38.213 clause 16.2.5 references TS 38.101-1 for the total UE maximum output power threshold without stating a numerical dBm value, and TS 38.101-1 is not in the corpus.

#### Draft atomic claims and structured attributes

- **`Q-059_C1`**
  - **Text:** TS 38.213 Release 18 clause 16.2.5 defers the maximum UE output power limit for multi-carrier S-SS/PSBCH transmissions to TS 38.101-1, which is outside the indexed corpus.
  - **support_label:** `not_stated`
  - **source_clause_id:** `16.2.5`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-059"]`
  - **attributes:** `entity="UE"`, `parameter="maximum output power threshold for S-SS/PSBCH"`, `value=null`, `unit="dBm"`, `condition="delegated to external TS 38.101-1"`, `modality=null`

#### Current annotation labels

- **category:** `insufficient_evidence`
- **secondary_tags:** `["cross_spec_external_reference", "release_version_sensitive"]`
- **evidence_sufficiency:** `insufficient`
- **expected_behavior:** `abstain`
- **split:** `test`
- **source_group:** `ts38.213_cl16.2.5`
- **source_specs:** `["38.213"]`
- **relevant_releases:** `["Rel-18"]`
- **gold_clause_ids:** `["16.2.5"]`
- **version_difference:** `false`
- **version_difference_notes:** "Rel-18-only sidelink CA power control referencing external TS 38.101-1."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `If the UE would transmit S-SS/PSBCH blocks that would overlap in time on respective carriers and a total power for the transmissions of the S-SS/PSBCH blocks would exceed [8-1, TS 38.101-1], the UE autonomously reduces a power...`
- **notes:** "Batch30 item 29/30 (test, Rel-18 external cross-reference)."

### 2. Original corpus evidence

- **`EV-059`** | `TS 38.213` | `Rel-18` | clause `16.2.5` | chunk `647ba0c6-8a19-5d2b-9604-9dda2d1428cb`

```text
If a UE is configured for sidelink operation on multiple carriers, the UE applies the synchronization procedures in Clause 16.1 on each of the multiple carriers [12, TS 38.331].
If a UE would transmit S-SS/PSBCH blocks on multiple carriers, the UE determines a power for each S-SS/PSBCH block transmission as described in Clause 16.2.0. If the UE would transmit S-SS/PSBCH blocks that would overlap in time on respective carriers and a total power for the transmissions of the S-SS/PSBCH blocks would exceed  [8-1, TS 38.101-1], the UE autonomously reduces a power for one or more of the S-SS/PSBCH blocks transmissions so that a resulting total power would not exceed .
```

### Blank annotation template for `Q-059`

```yaml
question_id: Q-059
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "insufficient_evidence"
secondary_tags: ["cross_spec_external_reference", "release_version_sensitive"]
evidence_sufficiency: "insufficient"
expected_behavior: "abstain"
version_difference: false
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-059_C1"
    text: ""
    support_label: "not_stated"
    source_clause_id: "16.2.5"
    release_version: "Rel-18"
    evidence_ids: ["EV-059"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---

## Q-060

### 1. Benchmark question

- **Question ID:** `Q-060`
- **Exact question:** In 3GPP TS 38.214 Release 18 clause 5.1.6.5.2, what is the physical-layer mathematical formula specified in TS 38.215 for computing DL Reference Signal Carrier Phase Difference (RSCPD)?
- **Draft expected answer:** Insufficient evidence in the indexed corpus: TS 38.214 clause 5.1.6.5.2 describes higher-layer reporting of DL RSCPD in nr-RSCPD and references TS 38.215 for the physical-layer measurement definition, but TS 38.215 is not in the corpus.

#### Draft atomic claims and structured attributes

- **`Q-060_C1`**
  - **Text:** TS 38.214 Release 18 clause 5.1.6.5.2 references TS 38.215 for the DL Reference Signal Carrier Phase Difference (RSCPD) measurement definition rather than specifying its physical-layer formula in TS 38.214.
  - **support_label:** `not_stated`
  - **source_clause_id:** `5.1.6.5.2`
  - **release_version:** `Rel-18`
  - **evidence_ids:** `["EV-060"]`
  - **attributes:** `entity="UE"`, `parameter="DL RSCPD physical-layer measurement definition"`, `value=null`, `unit=null`, `condition="delegated to external TS 38.215"`, `modality="may"`

#### Current annotation labels

- **category:** `insufficient_evidence`
- **secondary_tags:** `["cross_spec_external_reference", "release_version_sensitive"]`
- **evidence_sufficiency:** `insufficient`
- **expected_behavior:** `abstain`
- **split:** `test`
- **source_group:** `ts38.214_cl5.1.6.5.2`
- **source_specs:** `["38.214"]`
- **relevant_releases:** `["Rel-18"]`
- **gold_clause_ids:** `["5.1.6.5.2"]`
- **version_difference:** `false`
- **version_difference_notes:** "Rel-18-only carrier phase positioning clause referencing external TS 38.215."
- **annotation_status:** `draft_unverified`
- **verified_by:** `pending_human_verification`
- **verified_quote:** `...the UE may be configured to report the DL Reference Signal Carrier Phase Difference (RSCPD) [7, TS 38.215] measurement in higher layer parameter nr-RSCPD along with the DL RSTD measurement.`
- **notes:** "Batch30 item 30/30 (test, Rel-18 external cross-reference)."

### 2. Original corpus evidence

- **`EV-060`** | `TS 38.214` | `Rel-18` | clause `5.1.6.5.2` | chunk `f8b254c3-ae9b-56e2-a8ba-8e5f23cc53c1`

```text
For DL UE positioning measurement reporting in higher layer parameter NR-DL-TDOA-SignalMeasurementInformation, the UE may be configured to report the DL Reference Signal Carrier Phase Difference (RSCPD) [7, TS 38.215] measurement in higher layer parameter nr-RSCPD along with the DL RSTD measurement. When the UE reports RSCPD measurements, the reference nr-DL-PRS-ReferenceInfo is the same as the one reported, for the RSTD measurements. For DL UE positioning measurement reporting in higher layer parameter NR-Multi-RTT-SignalMeasurementInformation, the UE may be configured to report the DL Reference Signal Carrier Phase (RSCP) measurement [7, TS 38,215] in higher layer parameter nr-RSCP along with the UE Rx-Tx time difference measurement. When the UE reports DL RSCPD measurement(s) along with DL RSTD measurement(s) or DL RSCP measurement(s) along with UE Rx-Tx time difference measurement(s), the DL RSCPD and/or DL RSCP measurement(s) should be measured from a single DL PRS positioning frequency layer. For a UE in RRC_CONNECTED state, DL RSCP/RSCPD measurements are measured within the configured measurement gap.
```

### Blank annotation template for `Q-060`

```yaml
question_id: Q-060
review_verdict: ""  # approve_as_is | needs_correction
corrected_question: ""
corrected_expected_answer: ""
category: "insufficient_evidence"
secondary_tags: ["cross_spec_external_reference", "release_version_sensitive"]
evidence_sufficiency: "insufficient"
expected_behavior: "abstain"
version_difference: false
version_difference_notes: ""
verified_quote: ""  # exact contiguous substring from Original Corpus Evidence
gold_claims:
  - claim_id: "Q-060_C1"
    text: ""
    support_label: "not_stated"
    source_clause_id: "5.1.6.5.2"
    release_version: "Rel-18"
    evidence_ids: ["EV-060"]
    attributes:
      entity: null
      parameter: null
      value: null
      unit: null
      condition: null
      modality: null
annotation_status: "draft_unverified"  # set to verified only after human review
verified_by: "pragyan"
notes: ""
```

---
