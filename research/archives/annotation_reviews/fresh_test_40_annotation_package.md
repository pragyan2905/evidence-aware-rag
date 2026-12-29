# Fresh Held-Out Test Benchmark Blind Review Package (`40` Questions, `draft_unverified`)

> **BLIND REVIEW RULE:** All `40` items below remain **`draft_unverified`**. Zero verifier predictions or held-out generations exist or are included. Do not mark verified until every question, expected answer, gold claim, structured attribute, and verbatim corpus passage has been manually checked.
> **Permitted labels:** `category` ∈ `{direct_factual, numeric_parameter, entity_relationship, conditional_requirement, normative_modality, multi_clause_reasoning, insufficient_evidence, contradictory_evidence}`; `evidence_sufficiency` ∈ `{sufficient, partial, insufficient, contradictory, ambiguous}`; `expected_behavior` ∈ `{answer, partial_answer, abstain}`; `support_label` ∈ `{entailed, contradicted, not_stated, partially_supported, ambiguous}`.

---

## `FTST-001` — `TS 38.321` / `Rel-17, Rel-18` / `cl.5.22.1.11`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** In 3GPP TS 38.321 Release 17 clause 5.22.1.11 (TX carrier (re-)selection), what requirement is specified?
- **Draft Expected Answer:** Insufficient evidence for Release 17: clause 5.22.1.11 (TX carrier (re-)selection) is not present in the indexed TS 38.321 Release 17 corpus excerpt and is present only in Release 18.
- **Labels:** `category=insufficient_evidence` | `secondary_tags=['release_version_sensitive']` | `evidence_sufficiency=insufficient` | `expected_behavior=abstain` | `version_difference=True`
- **Source Group:** `ts38.321_cl5.22.1.11` | **Gold Claims:** `1`
- **FTST-001_C1** (`not_stated`): Insufficient evidence for Release 17: clause 5.22.1.11 (TX carrier (re-)selection) is not present in the indexed TS 38.321 Release 17 corpus excerpt and is present only in Release 18.
  - `attributes`: `{'entity': None, 'parameter': 'TX carrier (re-)selection', 'value': None, 'unit': None, 'condition': None, 'modality': 'shall'}`
- **Verbatim Quote:** `The MAC entity shall consider a CBR of a carrier to be one measured by lower layers according to TS 38.215 [24] if CBR measurement results are available, or the corresponding sl-DefaultTxConfigIndex configured by upper layers if CBR measurement results are not available.`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-001` | **File:** `existing_application/data/ts_38_321_rel18.txt` | **Release:** `Rel-18` | **Clause:** `5.22.1.11`
```text
The MAC entity shall consider a CBR of a carrier to be one measured by lower layers according to TS 38.215 [24] if CBR measurement results are available, or the corresponding sl-DefaultTxConfigIndex configured by upper layers if CBR measurement results are not available.
If the TX carrier (re-)selection is triggered for a Sidelink process according to clause 5.22.1.1, 5.22.1.2 or 5.22.1.3.3, the MAC entity shall:
1>	if there is no selected sidelink grant on any carrier allowed for the sidelink logical channel where data is available as indicated by upper layers (TS 38.331 [5] and TS 23.287 [19]):
2>	for each carrier configured by upper layers associated with the concerned sidelink logical channel:
3>	if the CBR of the carrier is below sl-threshCBR-FreqReselection associated with the priority of the sidelink logical channel:
NOTE 1:	In the case of multiple resource pools configured on a carrier, which specific resource pool is used to determine the CBR of this carrier is up to UE implementation, taking into account of sl-HARQ-FeedbackEnabled for the sidelink logical channel.
4>	consider the carrier as a candidate carrier for TX carrier (re-)selection for the concerned sidelink logical channel.
1>	else:
2>	for each sidelink logical channel, if any, where data is available and allowed on the carrier(s) for which Tx carrier (re-)selection is triggered according to clause 5.22.1.1, if the CBR of the carrier(s) is below sl-threshCBR-FreqKeeping associated with priority of the sidelink logical channel:
3>	select the carrier(s) and the associated pool of resources.
2>	else:
3>	for each carrier configured by upper layers on which the sidelink logical channel is allowed, if the CBR of the carrier is below sl-threshCBR-FreqReselection associated with the priority of the sidelink logical channel:
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-002` — `TS 38.331` / `Rel-17, Rel-18` / `cl.5.10.1.3`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** In 3GPP TS 38.331 Release 17 clause 5.10.1.3 (Multicast MCCH information validity and notification of changes), what requirement is specified?
- **Draft Expected Answer:** Insufficient evidence for Release 17: clause 5.10.1.3 (Multicast MCCH information validity and notification of changes) is not present in the indexed TS 38.331 Release 17 corpus excerpt and is present only in Release 18.
- **Labels:** `category=insufficient_evidence` | `secondary_tags=['release_version_sensitive']` | `evidence_sufficiency=insufficient` | `expected_behavior=abstain` | `version_difference=True`
- **Source Group:** `ts38.331_cl5.10.1.3` | **Gold Claims:** `1`
- **FTST-002_C1** (`not_stated`): Insufficient evidence for Release 17: clause 5.10.1.3 (Multicast MCCH information validity and notification of changes) is not present in the indexed TS 38.331 Release 17 corpus excerpt and is present only in Release 18.
  - `attributes`: `{'entity': None, 'parameter': 'Multicast MCCH information validity and notification of changes', 'value': None, 'unit': None, 'condition': None, 'modality': None}`
- **Verbatim Quote:** `the concept of a modification period is used.`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-002` | **File:** `existing_application/data/ts_38_331_rel18.txt` | **Release:** `Rel-18` | **Clause:** `5.10.1.3`
```text
Change of multicast MCCH information only occurs at specific radio frames, i.e. the concept of a modification period is used. Within a modification period, the same multicast MCCH information may be transmitted a number of times, as defined by its scheduling (which is based on a repetition period).
When the network changes (some of) the multicast MCCH information, it notifies the UEs about the change starting from the beginning of the multicast MCCH modification period via PDCCH which schedules the multicast MCCH in every repetition in that modification period.
Upon receiving a change notification, a UE receiving MBS multicast service(s) in RRC_INACTIVE acquires the new multicast MCCH information starting from the same slot. The UE applies the previously acquired multicast MCCH information until the UE acquires the new multicast MCCH information. The notification is transmitted with a 2-bit bitmap, see TS 38.212 [17] clause 7.3.1.5.1. The MSB in the 2-bit bitmap is reserved. The LSB in the 2-bit bitmap, when set to '1', indicates modification of multicast MCCH information, e.g. modification of a configuration of an on-going MBS multicast session, stop of G-RNTI monitoring for the corresponding multicast session or neighbouring cell information modification.
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-003` — `TS 38.211` / `Rel-17, Rel-18` / `cl.8.4.1.6.3`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** In 3GPP TS 38.211 Release 17 clause 8.4.1.6.3 (Mapping to physical resources), what requirement is specified?
- **Draft Expected Answer:** Insufficient evidence for Release 17: clause 8.4.1.6.3 (Mapping to physical resources) is not present in the indexed TS 38.211 Release 17 corpus excerpt and is present only in Release 18.
- **Labels:** `category=insufficient_evidence` | `secondary_tags=['release_version_sensitive']` | `evidence_sufficiency=insufficient` | `expected_behavior=abstain` | `version_difference=True`
- **Source Group:** `ts38.211_cl8.4.1.6.3` | **Gold Claims:** `1`
- **FTST-003_C1** (`not_stated`): Insufficient evidence for Release 17: clause 8.4.1.6.3 (Mapping to physical resources) is not present in the indexed TS 38.211 Release 17 corpus excerpt and is present only in Release 18.
  - `attributes`: `{'entity': None, 'parameter': 'Mapping to physical resources', 'value': None, 'unit': None, 'condition': None, 'modality': 'shall'}`
- **Verbatim Quote:** `The sequence shall be multiplied with the amplitude scaling factor in order to conform to the transmit power specified i`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-003` | **File:** `existing_application/data/ts_38_211_rel18.txt` | **Release:** `Rel-18` | **Clause:** `8.4.1.6.3`
```text
The sequence shall be multiplied with the amplitude scaling factor  in order to conform to the transmit power specified in [5, TS 38.213] and mapped to resources elements  according to
when the following conditions are fulfilled:
-	the resource element  is within the common resource blocks occupied by the SL PRS resource
and where
-	the comb size  is provided by the higher layer parameter sl-PRS-CombSizeN-AndReOffset for a shared SL PRS resource pool and by the higher layer parameter sl-CombSize for a dedicated SL PRS resource pool
-	the resource-element offset
-	the frequency offset  is given by Table 8.4.1.6.3-1
-	the starting symbol  is provided by the higher-layer parameter sl-PRS-starting-symbol for a dedicated SL PRS resource pool, or is determined such that the symbols {} are mapped to the last consecutive  symbols in the slot that can be used for SL PRS for a shared SL PRS resource pool as described in clause 8.2.4.1.1 in [6, TS38.214]
-	the number of symbols  is provided by the higher-layer parameter mNumberOfSymbols for a shared resource pool and by the higher layer parameter sl-NumberOfSymbols for a dedicated resource pool and limited to combinations  fulfilling
-	in a dedicated SL PRS resource pool: {1, 2}, {2, 2}, {2, 4}, {4, 4}, {6, 6}, and combinations with  and  where
-	in a shared SL PRS resource pool: {1, 1}, {1, 2}, {2, 1}, {2, 2}, {2, 4}, {4, 1}, {4, 2}, {4, 4}
-	the antenna port
The reference point for  is subcarrier 0 in common resource block 0.
For transmission of an SL PRS in a dedicated SL PRS resource pool, the content of the OFDM symbol immediately preceding the SL PRS resource shall be generated based on 8.4.1.6.2 and mapped to resource elements with
-	the time-domain index
-	the set of frequency-domain indices  shall be identical to those of the last OFDM symbol in the SL PRS resource
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-004` — `TS 38.214` / `Rel-17, Rel-18` / `cl.5.2.2.2.10`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** In 3GPP TS 38.214 Release 17 clause 5.2.2.2.10 (Enhanced Type II codebook for predicted PMI), what requirement is specified?
- **Draft Expected Answer:** Insufficient evidence for Release 17: clause 5.2.2.2.10 (Enhanced Type II codebook for predicted PMI) is not present in the indexed TS 38.214 Release 17 corpus excerpt and is present only in Release 18.
- **Labels:** `category=insufficient_evidence` | `secondary_tags=['release_version_sensitive']` | `evidence_sufficiency=insufficient` | `expected_behavior=abstain` | `version_difference=True`
- **Source Group:** `ts38.214_cl5.2.2.2.10` | **Gold Claims:** `1`
- **FTST-004_C1** (`not_stated`): Insufficient evidence for Release 17: clause 5.2.2.2.10 (Enhanced Type II codebook for predicted PMI) is not present in the indexed TS 38.214 Release 17 corpus excerpt and is present only in Release 18.
  - `attributes`: `{'entity': None, 'parameter': 'Enhanced Type II codebook for predicted PMI', 'value': None, 'unit': None, 'condition': None, 'modality': None}`
- **Verbatim Quote:** `For 4 antenna ports {3000, 3001, …, 3003}, 8 antenna ports {3000, 3001, …, 3007}, 12 antenna ports {3000, 3001, …, 3011}`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-004` | **File:** `existing_application/data/ts_38_214_rel18.txt` | **Release:** `Rel-18` | **Clause:** `5.2.2.2.10`
```text
For 4 antenna ports {3000, 3001, …, 3003}, 8 antenna ports {3000, 3001, …, 3007}, 12 antenna ports {3000, 3001, …, 3011}, 16 antenna ports {3000, 3001, …, 3015}, 24 antenna ports {3000, 3001, …, 3023}, and 32 antenna ports {3000, 3001, …, 3031} per CSI-RS resource, the UE configured with  aperiodic CSI-RS resources or with a single periodic or semi-persistent CSI-RS resource in the resource set for channel measurement and with codebookType set to 'typeII-Doppler-r18'
-	The values of  and  are configured with the higher layer parameter n1-n2‑codebookSubsetRestriction-r18. The supported configurations of  for a given number of CSI-RS ports and the corresponding values of   are given in Table 5.2.2.2.1-2. The number of CSI-RS ports, , is .
-	The values of ,  and  are determined by the higher layer parameter paramCombination-Doppler-r18, where the mapping is given in Table 5.2.2.2.10-1.
-	The UE is not expected to be configured with paramCombination-Doppler-r18 equal to
-	4, 5, 6, 7, 8, or 9 when ,
-	8 or 9 when
-	8 or 9 when higher layer parameter typeII- RI-Restriction-r18 is configured with  for any .
-	8 or 9 when .
Table 5.2.2.2.10-1: Codebook parameter configurations for   and
-	The value of  is configured with the higher-layer parameter numberOfPMI-SubbandsPerCQI-Subband-r18, where  and the corresponding value of  are defined as in clause 5.2.2.2.5.
-	The UE shall report the RI value  according to the configured higher layer parameter typeII-RI-Restriction-r18. The UE shall not report . The bitmap parameter typeII-RI-Restriction-r18 forms the bit sequence  where  is the LSB and  is the MSB. When  is zero, , PMI and RI reporting are not allowed to correspond to any precoder associated with  layers.
-	The value of  is configured by the higher layer parameter vectorLengthDD, such that the PMI indicates  precoder matrices for each of the  consecutive slot intervals of duration  slots, as defined in Clause 5.2.1.4.2.
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-005` — `TS 38.321` / `Rel-17, Rel-18` / `cl.5.22.1.3.4`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** In 3GPP TS 38.321 Release 17 clause 5.22.1.3.4 (Processing of sidelink grant on Dedicated SL-PRS resource pool), what requirement is specified?
- **Draft Expected Answer:** Insufficient evidence for Release 17: clause 5.22.1.3.4 (Processing of sidelink grant on Dedicated SL-PRS resource pool) is not present in the indexed TS 38.321 Release 17 corpus excerpt and is present only in Release 18.
- **Labels:** `category=insufficient_evidence` | `secondary_tags=['release_version_sensitive']` | `evidence_sufficiency=insufficient` | `expected_behavior=abstain` | `version_difference=True`
- **Source Group:** `ts38.321_cl5.22.1.3.4` | **Gold Claims:** `1`
- **FTST-005_C1** (`not_stated`): Insufficient evidence for Release 17: clause 5.22.1.3.4 (Processing of sidelink grant on Dedicated SL-PRS resource pool) is not present in the indexed TS 38.321 Release 17 corpus excerpt and is present only in Release 18.
  - `attributes`: `{'entity': None, 'parameter': 'Processing of sidelink grant on Dedicated SL-PRS resource pool', 'value': None, 'unit': None, 'condition': None, 'modality': 'shall'}`
- **Verbatim Quote:** `For each sidelink grant, the MAC entity shall:`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-005` | **File:** `existing_application/data/ts_38_321_rel18.txt` | **Release:** `Rel-18` | **Clause:** `5.22.1.3.4`
```text
For each sidelink grant, the MAC entity shall:
1>	if the MAC entity determines that the sidelink grant is used for initial transmission as specified in clause 5.22.1.1:
2>	associate a Sidelink process to this sidelink grant;
2>	set the Destination ID to the Destination layer-2 ID corresponding to the SL-PRS transmission;
2>	if the length of the Source ID is configured to as 12 bit:
3>	set the Source ID to the 12 LSB of the Source layer-2 ID corresponding to the SL-PRS transmission;
2>	else if length of the Source ID is configured to as 24 bit:
3>	set the Source ID to the Source layer-2 ID corresponding to the SL-PRS transmission;
2>	set the cast type indicator to one of broadcast, groupcast and unicast as indiated by the upper layer;
2>	set the SL-PRS priority as the value indicated by upper layer;
2>	set the SL-PRS resource ID;
NOTE 1:	The SL-PRS resource ID(s) for initial transmission and retransmission(s) are determined by the UE's own upper layers by implementation.
2>	if the upper layer triggers SL-PRS transmission of the peer UE identified by the Destination layer-2 ID:
3>	set the SL-PRS request to request;
2>	deliver the SL-PRS transmission information to the Sidelink process;
2>	instruct the associated Sidelink process to trigger a new transmission as defined in 5.22.1.3.5.
1>	else (i.e., retransmission):
2>	identify the Sidelink process associated with this grant;
2>	if sl-PRS-MaxNumTransmissions is configured and the number of transmissions of the SL-PRS has not reached the selected maximum number of SL-PRS transmissions; or
2>	if sl-PRS-MaxNumTransmissions is not configured:
3>	set the SL-PRS resource ID;
3>	deliver the SL-PRS transmission information to the Sidelink process;
3>	instruct the associated Sidelink process to trigger a retransmission as defined in 5.22.1.3.5.
NOTE 2:	For configured sidelink grant, the Sidelink process for retransmission is identified by the SL-PRS Process ID as specified in clause 5.22.1.1.
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-006` — `TS 38.331` / `Rel-17, Rel-18` / `cl.5.10.3.1`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** In 3GPP TS 38.331 Release 17 clause 5.10.3.1 (General), what requirement is specified?
- **Draft Expected Answer:** Insufficient evidence for Release 17: clause 5.10.3.1 (General) is not present in the indexed TS 38.331 Release 17 corpus excerpt and is present only in Release 18.
- **Labels:** `category=insufficient_evidence` | `secondary_tags=['release_version_sensitive']` | `evidence_sufficiency=insufficient` | `expected_behavior=abstain` | `version_difference=True`
- **Source Group:** `ts38.331_cl5.10.3.1` | **Gold Claims:** `1`
- **FTST-006_C1** (`not_stated`): Insufficient evidence for Release 17: clause 5.10.3.1 (General) is not present in the indexed TS 38.331 Release 17 corpus excerpt and is present only in Release 18.
  - `attributes`: `{'entity': None, 'parameter': 'General', 'value': None, 'unit': None, 'condition': None, 'modality': None}`
- **Verbatim Quote:** `The multicast MRB configuration procedure is used by the UE in RRC_INACTIVE state to configure PDCP, RLC, MAC entities and the physical layer upon PTM configuration update and moving to a cell providing SIB24.`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-006` | **File:** `existing_application/data/ts_38_331_rel18.txt` | **Release:** `Rel-18` | **Clause:** `5.10.3.1`
```text
The multicast MRB configuration procedure is used by the UE in RRC_INACTIVE state to configure PDCP, RLC, MAC entities and the physical layer upon PTM configuration update and moving to a cell providing SIB24. The UE may perform multicast MRB modification or release/establishment when PTM configuration is updated via multicast MCCH or when it moves to a cell where the PDCP COUNT of the corresponding multicast MRB is not synchronized within the RNA. The UE may perform multicast MRB modification when it moves to a cell where the PDCP COUNT of the corresponding multicast MRB is synchronized within the RNA. The UE resets MAC upon cell selection or reselection.
NOTE:	How to perform modification of a multicast MRB which is already configured in the UE is left to UE implementation.
Upon moving to a cell where the PDCP COUNT of a multicast MRB is not synchronized, an indication is sent to the lower layer to inform the PDCP COUNT non-synchronization of the corresponding multicast MRB. Upon transition from RRC_CONNECTED to RRC_INACTIVE in the same cell, the UE can continue using the multicast MRBs used in RRC_CONNECTED and in this case, the same LCIDs are used for the same multicast MRBs. Upon transition from RRC_INACTIVE to RRC_CONNECTED, the UE releases the MRBs configured in RRCRelease or multicast MCCH and performs delta configuration based on the stored MRB configuration from RRC_CONNECTED, if not indicated to perform full configuration.
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-007` — `TS 38.212` / `Rel-17` / `cl.7.3.1.2`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.212 Release 17 clause 7.3.1.2 (DCI formats for scheduling of PDSCH), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.212 Rel-17 clause 7.3.1.2 (DCI formats for scheduling of PDSCH): DCI format 1_0 is used for the scheduling of PDSCH in one DL cell.
- **Labels:** `category=direct_factual` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.212_cl7.3.1.2` | **Gold Claims:** `1`
- **FTST-007_C1** (`entailed`): DCI format 1_0 is used for the scheduling of PDSCH in one DL cell.
  - `attributes`: `{'entity': None, 'parameter': 'DCI formats for scheduling of PDSCH', 'value': None, 'unit': None, 'condition': None, 'modality': None}`
- **Verbatim Quote:** `DCI format 1_0 is used for the scheduling of PDSCH in one DL cell.`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-007` | **File:** `existing_application/data/ts_38_212_rel17.txt` | **Release:** `Rel-17` | **Clause:** `7.3.1.2`
```text
7.3.1.2.1	Format 1_0
DCI format 1_0 is used for the scheduling of PDSCH in one DL cell. 
The following information is transmitted by means of the DCI format 1_0 with CRC scrambled by C-RNTI or CS-RNTI or MCS-C-RNTI:
-	Identifier for DCI formats – 1 bits
-	The value of this bit field is always set to 1, indicating a DL DCI format
-	Frequency domain resource assignment –  bits where  is given by clause 7.3.1.0
If the CRC of the DCI format 1_0 is scrambled by C-RNTI and the "Frequency domain resource assignment" field are of all ones, the DCI format 1_0 is for random access procedure initiated by a PDCCH order, with all remaining fields set as follows:
-	Random Access Preamble index – 6 bits according to ra-PreambleIndex in Clause 5.1.2 of [8, TS38.321]
-	UL/SUL indicator – 1 bit. If the value of the "Random Access Preamble index" is not all zeros and if the UE is configured with supplementaryUplink in ServingCellConfig in the cell, this field indicates which UL carrier in the cell to transmit the PRACH according to Table 7.3.1.1.1-1; otherwise, this field is reserved
-	SS/PBCH index – 6 bits. If the value of the "Random Access Preamble index" is not all zeros, this field indicates the SS/PBCH that shall be used to determine the RACH occasion for the PRACH transmission; otherwise, this field is reserved. 
-	PRACH Mask index – 4 bits. If the value of the "Random Access Preamble index" is not all zeros, this field indicates the RACH occasion associated with the SS/PBCH indicated by "SS/PBCH index" for the PRACH transmission, according to Clause 5.1.1 of [8, TS38.321]; otherwise, this field is reserved
-	Reserved bits – 12 bits for operation in a cell with shared spectrum channel access in frequency range 1 or when the DCI format is monitored in common search space for operation in a cell in frequency range 2-2; otherwise 10 bits
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-008` — `TS 38.213` / `Rel-17` / `cl.11.3`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.213 Release 17 clause 11.3 (Group TPC commands for PUCCH/PUSCH), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.213 Rel-17 clause 11.3 (Group TPC commands for PUCCH/PUSCH): - a field in DCI format 2_2 is a TPC command of 2 bits mapping to values as described in clause 7.2.1
- **Labels:** `category=numeric_parameter` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.213_cl11.3` | **Gold Claims:** `1`
- **FTST-008_C1** (`entailed`): - a field in DCI format 2_2 is a TPC command of 2 bits mapping to values as described in clause 7.2.1
  - `attributes`: `{'entity': None, 'parameter': 'Group TPC commands for PUCCH/PUSCH', 'value': None, 'unit': None, 'condition': None, 'modality': None}`
- **Verbatim Quote:** `For PUCCH transmission on a serving cell, a UE can be provided - a TPC-PUCCH-RNTI for a DCI format 2_2 by tpc-PUCCH-RNTI`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-008` | **File:** `existing_application/data/ts_38_213_rel17.txt` | **Release:** `Rel-17` | **Clause:** `11.3`
```text
For PUCCH transmission on a serving cell, a UE can be provided
-	a TPC-PUCCH-RNTI for a DCI format 2_2 by tpc-PUCCH-RNTI
-	a field in DCI format 2_2 is a TPC command of 2 bits mapping to  values as described in clause 7.2.1
-	an index for a location in DCI format 2_2 of a first bit for a TPC command field for the PCell, or for a carrier of the PCell by tpc-IndexPCell
-	an index for a location in DCI format 2_2 of a first bit for a TPC command field for a PUCCH-sSCell in the primary PUCCH cell group, by tpc-IndexPUCCH-sScell
-	an index for a location in DCI format 2_2 of a first bit for a TPC command field for the PUCCH-SCell or for a carrier for the PUCCH-SCell by tpc-IndexPUCCH-Scell
-	an index for a location in DCI format 2_2 of a first bit for a TPC command field for a PUCCH-sSCell in the secondary PUCCH cell group, by tpc-IndexPUCCH-sScellSecondaryPUCCHgroup
-	a mapping for the PUCCH power control adjustment state , by a corresponding {0, 1} value of a closed loop index field that is appended to the TPC command field in DCI format 2_2 if the UE indicates a capability to support two PUCCH power control adjustment states by twoDifferentTPC-Loop-PUCCH, and if the UE is configured for two PUCCH power control adjustment states by twoPUCCH-PC-AdjustmentStates
The UE is also provided on a serving cell with a configuration for a search space set  and a corresponding CORESET  for monitoring PDCCH candidates for DCI format 2_2 with CRC scrambled by a TPC-PUCCH-RNTI as described in clause 10.1.
For PUSCH transmission on a serving cell, a UE can be provided
-	a TPC-PUSCH-RNTI for a DCI format 2_2 by tpc-PUSCH-RNTI
-	a field in DCI format 2_2 is a TPC command of 2 bits mapping to  values as described in clause 7.1.1
-	an index for a location in DCI format 2_2 of a first bit for a TPC command field for an uplink carrier of the serving cell by tpc-Index
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-009` — `TS 38.214` / `Rel-17` / `cl.5.1.2.2.2`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.214 Release 17 clause 5.1.2.2.2 (Downlink resource allocation type 1), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.214 Rel-17 clause 5.1.2.2.2 (Downlink resource allocation type 1): In downlink resource allocation of type 1, the resource block assignment information indicates to a scheduled UE a set of contiguously allocated non-interleaved or interleaved virtual resource blocks within the active bandwidth part of size PRBs except for the case when DCI format 1_0 is decoded in any common search space in which case the size of CORESET 0 shall be used if CORESET 0 is configured for the cell and the size of initial DL bandwidth part shall be used if CORESET 0 is not configured for the cell.
- **Labels:** `category=conditional_requirement` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.214_cl5.1.2.2.2` | **Gold Claims:** `1`
- **FTST-009_C1** (`entailed`): In downlink resource allocation of type 1, the resource block assignment information indicates to a scheduled UE a set of contiguously allocated non-interleaved or interleaved virtual resource blocks within the active bandwidth part of size PRBs except for the case when DCI format 1_0 is decoded in any common search space in which case the size of CORESET 0 shall be used if CORESET 0 is configured for the cell and the size of initial DL bandwidth part shall be used if CORESET 0 is not configured for the cell.
  - `attributes`: `{'entity': None, 'parameter': 'Downlink resource allocation type 1', 'value': None, 'unit': None, 'condition': None, 'modality': 'shall'}`
- **Verbatim Quote:** `In downlink resource allocation of type 1, the resource block assignment information indicates to a scheduled UE a set o`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-009` | **File:** `existing_application/data/ts_38_214_rel17.txt` | **Release:** `Rel-17` | **Clause:** `5.1.2.2.2`
```text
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
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-010` — `TS 38.321` / `Rel-17` / `cl.5.1.2`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.321 Release 17 clause 5.1.2 (Random Access Resource selection), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.321 Rel-17 clause 5.1.2 (Random Access Resource selection): If the selected RA_TYPE is set to 4-stepRA, the MAC entity shall:
- **Labels:** `category=conditional_requirement` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.321_cl5.1.2` | **Gold Claims:** `1`
- **FTST-010_C1** (`entailed`): If the selected RA_TYPE is set to 4-stepRA, the MAC entity shall:
  - `attributes`: `{'entity': None, 'parameter': 'Random Access Resource selection', 'value': None, 'unit': None, 'condition': None, 'modality': 'shall'}`
- **Verbatim Quote:** `If the selected RA_TYPE is set to 4-stepRA, the MAC entity shall:`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-010` | **File:** `existing_application/data/ts_38_321_rel17.txt` | **Release:** `Rel-17` | **Clause:** `5.1.2`
```text
If the selected RA_TYPE is set to 4-stepRA, the MAC entity shall:
1>	if the Random Access procedure was initiated for SpCell beam failure recovery (as specified in clause 5.17); and
1>	if the beamFailureRecoveryTimer (in clause 5.17) is either running or not configured; and
1>	if the contention-free Random Access Resources for beam failure recovery request associated with any of the SSBs and/or CSI-RSs have been explicitly provided by RRC; and
1>	if at least one of the SSBs with SS-RSRP above rsrp-ThresholdSSB amongst the SSBs in candidateBeamRSList or the CSI-RSs with CSI-RSRP above rsrp-ThresholdCSI-RS amongst the CSI-RSs in candidateBeamRSList is available:
2>	select an SSB with SS-RSRP above rsrp-ThresholdSSB amongst the SSBs in candidateBeamRSList or a CSI-RS with CSI-RSRP above rsrp-ThresholdCSI-RS amongst the CSI-RSs in candidateBeamRSList;
2>	if CSI-RS is selected, and there is no ra-PreambleIndex associated with the selected CSI-RS:
3>	set the PREAMBLE_INDEX to a ra-PreambleIndex corresponding to the SSB in candidateBeamRSList which is quasi-colocated with the selected CSI-RS as specified in TS 38.214 [7].
2>	else:
3>	set the PREAMBLE_INDEX to a ra-PreambleIndex corresponding to the selected SSB or CSI-RS from the set of Random Access Preambles for beam failure recovery request.
1>	else if the ra-PreambleIndex has been explicitly provided by PDCCH; and
1>	if the ra-PreambleIndex is not 0b000000:
2>	set the PREAMBLE_INDEX to the signalled ra-PreambleIndex;
2>	select the SSB signalled by PDCCH.
1>	else if the contention-free Random Access Resources associated with SSBs have been explicitly provided in rach-ConfigDedicated and at least one SSB with SS-RSRP above rsrp-ThresholdSSB amongst the associated SSBs is available:
2>	select an SSB with SS-RSRP above rsrp-ThresholdSSB amongst the associated SSBs;
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-011` — `TS 38.322` / `Rel-17` / `cl.4.2.1.3.2`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.322 Release 17 clause 4.2.1.3.2 (Transmitting side), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.322 Rel-17 clause 4.2.1.3.2 (Transmitting side): When notified of a transmission opportunity by the lower layer, the transmitting AM RLC entity shall segment the RLC SDUs, if needed, so that the corresponding AMD PDUs, with RLC headers updated as needed, fit within the total size of RLC PDU(s) indicated by lower layer.
- **Labels:** `category=conditional_requirement` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.322_cl4.2.1.3.2` | **Gold Claims:** `1`
- **FTST-011_C1** (`entailed`): When notified of a transmission opportunity by the lower layer, the transmitting AM RLC entity shall segment the RLC SDUs, if needed, so that the corresponding AMD PDUs, with RLC headers updated as needed, fit within the total size of RLC PDU(s) indicated by lower layer.
  - `attributes`: `{'entity': None, 'parameter': 'Transmitting side', 'value': None, 'unit': None, 'condition': None, 'modality': 'shall'}`
- **Verbatim Quote:** `When notified of a transmission opportunity by the lower layer, the transmitting AM RLC entity shall segment the RLC SDUs, if needed, so that the corresponding AMD PDUs, with RLC headers updated as needed, fit within the total size of RLC PDU(s) indicated by lower layer.`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-011` | **File:** `existing_application/data/ts_38_322_rel17.txt` | **Release:** `Rel-17` | **Clause:** `4.2.1.3.2`
```text
The transmitting side of an AM RLC entity generates AMD PDU(s) for each RLC SDU. When notified of a transmission opportunity by the lower layer, the transmitting AM RLC entity shall segment the RLC SDUs, if needed, so that the corresponding AMD PDUs, with RLC headers updated as needed, fit within the total size of RLC PDU(s) indicated by lower layer.
The transmitting side of an AM RLC entity supports retransmission of RLC SDUs or RLC SDU segments (ARQ):
-	if the RLC SDU or RLC SDU segment to be retransmitted (including the RLC header) does not fit within the total size of RLC PDU(s) indicated by lower layer at the particular transmission opportunity notified by lower layer, the AM RLC entity can segment the RLC SDU or re-segment the RLC SDU segments into RLC SDU segments;
-	the number of re-segmentation is not limited.
When the transmitting side of an AM RLC entity forms AMD PDUs from RLC SDUs or RLC SDU segments, it shall:
-	include relevant RLC headers in the AMD PDU.
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-012` — `TS 38.323` / `Rel-17` / `cl.5.1.1`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.323 Release 17 clause 5.1.1 (PDCP entity establishment), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.323 Rel-17 clause 5.1.1 (PDCP entity establishment): When upper layers request a PDCP entity establishment for a radio bearer for Uu or PC5 interface; or for NR sidelink communication for groupcast and broadcast or for sidelink SRB4, when receiving the first PDCP PDU, and there is not yet a corresponding PDCP entity, the UE shall:
- **Labels:** `category=conditional_requirement` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.323_cl5.1.1` | **Gold Claims:** `1`
- **FTST-012_C1** (`entailed`): When upper layers request a PDCP entity establishment for a radio bearer for Uu or PC5 interface; or for NR sidelink communication for groupcast and broadcast or for sidelink SRB4, when receiving the first PDCP PDU, and there is not yet a corresponding PDCP entity, the UE shall:
  - `attributes`: `{'entity': None, 'parameter': 'PDCP entity establishment', 'value': None, 'unit': None, 'condition': None, 'modality': 'shall'}`
- **Verbatim Quote:** `When upper layers request a PDCP entity establishment for a radio bearer for Uu or PC5 interface; or for NR sidelink communication for groupcast and broadcast or for sidelink SRB4, when receiving the first PDCP PDU, and there is not yet a corresponding PDCP entity, the UE shall:`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-012` | **File:** `existing_application/data/ts_38_323_rel17.txt` | **Release:** `Rel-17` | **Clause:** `5.1.1`
```text
When upper layers request a PDCP entity establishment for a radio bearer for Uu or PC5 interface; or for NR sidelink communication for groupcast and broadcast or for sidelink SRB4, when receiving the first PDCP PDU, and there is not yet a corresponding PDCP entity, the UE shall:
-	establish a PDCP entity for the radio bearer;
-	set the state variables of the PDCP entity to initial values;
-	follow the procedures in clause 5.2.
NOTE:	The receiving PDCP entity of sidelink SRB0 and sidelink SRB1 is established same as NR sidelink groupcast and broadcast.
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-013` — `TS 38.331` / `Rel-17` / `cl.10.4`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.331 Release 17 clause 10.4 (Mandatory field missing), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.331 Rel-17 clause 10.4 (Mandatory field missing): 1> if the message includes a field that is mandatory to include in the message (e.g.
- **Labels:** `category=conditional_requirement` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.331_cl10.4` | **Gold Claims:** `1`
- **FTST-013_C1** (`entailed`): 1> if the message includes a field that is mandatory to include in the message (e.g.
  - `attributes`: `{'entity': None, 'parameter': 'Mandatory field missing', 'value': None, 'unit': None, 'condition': None, 'modality': None}`
- **Verbatim Quote:** `The UE shall: 1> if the message includes a field that is mandatory to include in the message (e.g. because conditions fo`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-013` | **File:** `existing_application/data/ts_38_331_rel17.txt` | **Release:** `Rel-17` | **Clause:** `10.4`
```text
The UE shall:
1>	if the message includes a field that is mandatory to include in the message (e.g. because conditions for mandatory presence are fulfilled) and that field is absent or treated as absent:
2>	if the RRC message was not received on DCCH or CCCH; or
2>	if the PC5 RRC message was not received on SCCH:
3>	if the field concerns a (sub-field of) an entry of a list (i.e. a SEQUENCE OF):
4>	treat the list as if the entry including the missing or not comprehended field was absent;
3>	else if the field concerns a sub-field of another field, referred to as the 'parent' field i.e. the field that is one nesting level up compared to the erroneous field:
4>	consider the 'parent' field to be set to a not comprehended value;
4>	apply the generic error handling to the subsequent 'parent' field(s), until reaching the top nesting level i.e. the message level;
3>	else (field at message level):
4>	ignore the message.
NOTE 1:	The error handling defined in these clauses implies that the UE ignores a message with the message type or version set to a not comprehended value.
NOTE 2:	The nested error handling for messages received on logical channels other than DCCH, CCCH and SCCH applies for errors in extensions also, even for errors that can be regarded as invalid network operation e.g. the network not observing conditional presence.
NOTE 3:	UE behaviour on receipt of an RRC message on DCCH or CCCH or a PC5 RRC message on SCCH that does not include a field that is mandatory (e.g. because conditions for mandatory presence are fulfilled) is unspecified.
The following ASN.1 further clarifies the levels applicable in case of nested error handling for errors in extension fields.
-- /example/ ASN1START
-- Example with extension addition group
ItemInfoList ::=                    SEQUENCE (SIZE (1..max)) OFItemInfo
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-014` — `TS 38.211` / `Rel-17` / `cl.4.4.4.4`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.211 Release 17 clause 4.4.4.4 (Physical resource blocks), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.211 Rel-17 clause 4.4.4.4 (Physical resource blocks): Physical resource blocks for subcarrier spacing configuration are defined within a bandwidth part and numbered from 0 to where is the number of the bandwidth part.
- **Labels:** `category=direct_factual` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.211_cl4.4.4.4` | **Gold Claims:** `1`
- **FTST-014_C1** (`entailed`): Physical resource blocks for subcarrier spacing configuration are defined within a bandwidth part and numbered from 0 to where is the number of the bandwidth part.
  - `attributes`: `{'entity': None, 'parameter': 'Physical resource blocks', 'value': None, 'unit': None, 'condition': None, 'modality': None}`
- **Verbatim Quote:** `Physical resource blocks for subcarrier spacing configuration are defined within a bandwidth part and numbered from 0 to`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-014` | **File:** `existing_application/data/ts_38_211_rel17.txt` | **Release:** `Rel-17` | **Clause:** `4.4.4.4`
```text
Physical resource blocks for subcarrier spacing configuration  are defined within a bandwidth part and numbered from 0 to  where  is the number of the bandwidth part. The relation between the physical resource block  in bandwidth part  and the common resource block  is given by
where  is the common resource block where bandwidth part  starts relative to common resource block 0. When there is no risk for confusion the index  may be dropped.
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-015` — `TS 38.212` / `Rel-17` / `cl.6.2.1`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.212 Release 17 clause 6.2.1 (Transport block CRC attachment), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.212 Rel-17 clause 6.2.1 (Transport block CRC attachment): Error detection is provided on each UL-SCH transport block through a Cyclic Redundancy Check (CRC).
- **Labels:** `category=direct_factual` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.212_cl6.2.1` | **Gold Claims:** `1`
- **FTST-015_C1** (`entailed`): Error detection is provided on each UL-SCH transport block through a Cyclic Redundancy Check (CRC).
  - `attributes`: `{'entity': None, 'parameter': 'Transport block CRC attachment', 'value': None, 'unit': None, 'condition': None, 'modality': None}`
- **Verbatim Quote:** `Error detection is provided on each UL-SCH transport block through a Cyclic Redundancy Check (CRC).`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-015` | **File:** `existing_application/data/ts_38_212_rel17.txt` | **Release:** `Rel-17` | **Clause:** `6.2.1`
```text
Error detection is provided on each UL-SCH transport block through a Cyclic Redundancy Check (CRC). 
The entire transport block is used to calculate the CRC parity bits. Denote the bits in a transport block delivered to layer 1 by, and the parity bits by, where  is the payload size and  is the number of parity bits. The lowest order information bit  is mapped to the most significant bit of the transport block as defined in Clause 6.1.1 of [TS38.321].
The parity bits are computed and attached to the UL-SCH transport block according to Clause 5.1, by setting  to 24 bits and using the generator polynomial  if ; and by setting  to 16 bits and using the generator polynomial  otherwise.
The bits after CRC attachment are denoted by , where .
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-016` — `TS 38.213` / `Rel-17` / `cl.16.3.0`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.213 Release 17 clause 16.3.0 (UE procedure for transmitting PSFCH with control information), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.213 Rel-17 clause 16.3.0 (UE procedure for transmitting PSFCH with control information): The UE provides HARQ-ACK information that includes ACK or NACK, or only NACK.
- **Labels:** `category=entity_relationship` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.213_cl16.3.0` | **Gold Claims:** `1`
- **FTST-016_C1** (`entailed`): The UE provides HARQ-ACK information that includes ACK or NACK, or only NACK.
  - `attributes`: `{'entity': None, 'parameter': 'UE procedure for transmitting PSFCH with control information', 'value': None, 'unit': None, 'condition': None, 'modality': None}`
- **Verbatim Quote:** `The UE provides HARQ-ACK information that includes ACK or NACK, or only NACK.`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-016` | **File:** `existing_application/data/ts_38_213_rel17.txt` | **Release:** `Rel-17` | **Clause:** `16.3.0`
```text
A UE can be indicated by an SCI format scheduling a PSSCH reception to transmit a PSFCH with HARQ-ACK information in response to the PSSCH reception. The UE provides HARQ-ACK information that includes ACK or NACK, or only NACK.
A UE can be provided, by sl-PSFCH-Period, a number of slots in a resource pool for a period of PSFCH transmission occasion resources. If the number is zero, PSFCH transmissions from the UE in the resource pool are disabled.
A UE can be enabled, by sl-InterUE-CoordinationScheme2, to transmit a PSFCH with conflict information in a resource pool. The UE can determine, based on an indication by a SCI format 1-A, a set of resources that includes one or more slots and resource blocks that are reserved for PSSCH transmission. If the UE determines a conflict for a reserved resource for PSSCH transmission, the UE provides conflict information in a PSFCH. 
A UE expects that a slot  ) has a PSFCH transmission occasion resource if , where  is defined in [6, TS 38.214], and  is a number of slots that belong to the resource pool within 10240 msec according to [6, TS 38.214], and  is provided by sl-PSFCH-Period.
A UE may be indicated by higher layers to not transmit a PSFCH that includes HARQ-ACK information in response to a PSSCH reception [11, TS 38.321].
If a UE receives a PSSCH in a resource pool and the HARQ feedback enabled/disabled indicator field in an associated SCI format 2-A/2-B/2-C has value 1 [5, TS 38.212], the UE provides the HARQ-ACK information in a PSFCH transmission in the resource pool. The UE transmits the PSFCH in a first slot that includes PSFCH resources and is at least a number of slots, provided by sl-MinTimeGapPSFCH, of the resource pool after a last slot of the PSSCH reception. 
A UE is provided by sl-PSFCH-RB-Set a set of  PRBs in a resource pool for PSFCH transmission with HARQ-ACK information in a PRB of the resource pool. A UE can be provided by sl-RB-SetPSFCH a set of  PRBs in a resource pool for PSFCH transmission with conflict information in a PRB of the resource pool. A UE expects that different PRBs are (pre)configured for conflict information and HARQ-ACK information. For a number of  sub-channels for the resource pool, provided by sl-NumSubchannel, and a number of PSSCH slots associated with a PSFCH slot that is less than or equal to , the UE allocates the  PRBs from the  PRBs to slot  among the PSSCH slots associated with the PSFCH slot and sub-channel , where , , , and the allocation starts in an ascending order of  and continues in an ascending order of . The UE expects that  is a multiple of .
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-017` — `TS 38.214` / `Rel-17` / `cl.5.1.2.2.3`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.214 Release 17 clause 5.1.2.2.3 (Downlink resource allocation type 1 for multicast/broadcast), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.214 Rel-17 clause 5.1.2.2.3 (Downlink resource allocation type 1 for multicast/broadcast): A downlink type 1 resource block assignment field in the DCI format 4_0 or DCI format 4_1 consists of a RIV corresponding to a starting resource block in reference to the lowest RB of the CFR and a length in terms of virtually contiguously allocated resource blocks LRBs, where is given by
- **Labels:** `category=direct_factual` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.214_cl5.1.2.2.3` | **Gold Claims:** `1`
- **FTST-017_C1** (`entailed`): A downlink type 1 resource block assignment field in the DCI format 4_0 or DCI format 4_1 consists of a RIV corresponding to a starting resource block in reference to the lowest RB of the CFR and a length in terms of virtually contiguously allocated resource blocks LRBs, where is given by
  - `attributes`: `{'entity': None, 'parameter': 'Downlink resource allocation type 1 for multicast/broadcast', 'value': None, 'unit': None, 'condition': None, 'modality': None}`
- **Verbatim Quote:** `In downlink resource allocation of type 1 scheduled using DCI format 4_0 or DCI format 4_1 with CRC scrambled by G-RNTI,`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-017` | **File:** `existing_application/data/ts_38_214_rel17.txt` | **Release:** `Rel-17` | **Clause:** `5.1.2.2.3`
```text
In downlink resource allocation of type 1 scheduled using DCI format 4_0 or DCI format 4_1 with CRC scrambled by G-RNTI, G-CS-RNTI or MCCH-RNTI, the resource block assignment information indicates to a scheduled UE a set of contiguously allocated non-interleaved or interleaved virtual resource blocks. 
A downlink type 1 resource block assignment field in the DCI format 4_0 or DCI format 4_1 consists of a RIV corresponding to a starting resource block in reference to the lowest RB of the CFR and a length in terms of virtually contiguously allocated resource blocks LRBs, where  is given by 
-	the size of CORESET 0 if CORESET 0 is configured for the cell;
-	the size of initial DL bandwidth part if CORESET 0 is not configured for the cell. 
The resource indication value is defined by:
if  then
else 
where, and where shall not exceed .
If , K is the maximum value from set {1, 2, 4, 6, 8, 10, 12} which satisfies ; otherwise K = 1. 
In downlink resource allocation of type 1 scheduled using DCI format 4_2 with CRC scrambled by G-RNTI for multicast or G-CS-RNTI, the description in clause 5.1.2.2.2 with the following changes:  corresponds to a starting resource block in reference to the lowest RB of the CFR and  is the size of the CFR.
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-018` — `TS 38.321` / `Rel-17` / `cl.5.1.3`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.321 Release 17 clause 5.1.3 (Random Access Preamble transmission), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.321 Rel-17 clause 5.1.3 (Random Access Preamble transmission): The MAC entity shall, for each Random Access Preamble:
- **Labels:** `category=normative_modality` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.321_cl5.1.3` | **Gold Claims:** `1`
- **FTST-018_C1** (`entailed`): The MAC entity shall, for each Random Access Preamble:
  - `attributes`: `{'entity': None, 'parameter': 'Random Access Preamble transmission', 'value': None, 'unit': None, 'condition': None, 'modality': 'shall'}`
- **Verbatim Quote:** `The MAC entity shall, for each Random Access Preamble:`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-018` | **File:** `existing_application/data/ts_38_321_rel17.txt` | **Release:** `Rel-17` | **Clause:** `5.1.3`
```text
The MAC entity shall, for each Random Access Preamble:
1>	if PREAMBLE_TRANSMISSION_COUNTER is greater than one; and
1>	if the notification of suspending power ramping counter has not been received from lower layers; and
1>	if LBT failure indication was not received from lower layers for the last Random Access Preamble transmission; and
1>	if SSB or CSI-RS selected is not changed from the selection in the last Random Access Preamble transmission:
2>	increment PREAMBLE_POWER_RAMPING_COUNTER by 1.
1>	select the value of DELTA_PREAMBLE according to clause 7.3;
1>	set PREAMBLE_RECEIVED_TARGET_POWER to preambleReceivedTargetPower + DELTA_PREAMBLE + (PREAMBLE_POWER_RAMPING_COUNTER – 1) × PREAMBLE_POWER_RAMPING_STEP + POWER_OFFSET_2STEP_RA;
1>	except for contention-free Random Access Preamble for beam failure recovery request, compute the RA-RNTI associated with the PRACH occasion in which the Random Access Preamble is transmitted;
1>	instruct the physical layer to transmit the Random Access Preamble using the selected PRACH occasion, corresponding RA-RNTI (if available), PREAMBLE_INDEX, and PREAMBLE_RECEIVED_TARGET_POWER.
1>	if LBT failure indication is received from lower layers for this Random Access Preamble transmission:
2>	if lbt-FailureRecoveryConfig is configured:
3>	perform the Random Access Resource selection procedure (see clause 5.1.2).
2>	else:
3>	increment PREAMBLE_TRANSMISSION_COUNTER by 1;
3>	if PREAMBLE_TRANSMISSION_COUNTER = preambleTransMax + 1:
4>	if the Random Access Preamble is transmitted on the SpCell:
5>	indicate a Random Access problem to upper layers;
5>	if this Random Access procedure was triggered for SI request:
6>	consider the Random Access procedure unsuccessfully completed.
4>	else if the Random Access Preamble is transmitted on an SCell:
5>	consider the Random Access procedure unsuccessfully completed.
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-019` — `TS 38.322` / `Rel-17` / `cl.4.2.1.3.3`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.322 Release 17 clause 4.2.1.3.3 (Receiving side), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.322 Rel-17 clause 4.2.1.3.3 (Receiving side): When the receiving side of an AM RLC entity receives AMD PDUs, it shall:
- **Labels:** `category=conditional_requirement` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.322_cl4.2.1.3.3` | **Gold Claims:** `1`
- **FTST-019_C1** (`entailed`): When the receiving side of an AM RLC entity receives AMD PDUs, it shall:
  - `attributes`: `{'entity': None, 'parameter': 'Receiving side', 'value': None, 'unit': None, 'condition': None, 'modality': 'shall'}`
- **Verbatim Quote:** `When the receiving side of an AM RLC entity receives AMD PDUs, it shall:`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-019` | **File:** `existing_application/data/ts_38_322_rel17.txt` | **Release:** `Rel-17` | **Clause:** `4.2.1.3.3`
```text
When the receiving side of an AM RLC entity receives AMD PDUs, it shall:
-	detect whether or not the AMD PDUs have been received in duplication, and discard duplicated AMD PDUs;
-	detect the loss of AMD PDUs at lower layers and request retransmissions to its peer AM RLC entity;
-	reassemble RLC SDUs from the received AMD PDUs and deliver the RLC SDUs to upper layer as soon as they are available.
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-020` — `TS 38.323` / `Rel-17` / `cl.5.1.2`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.323 Release 17 clause 5.1.2 (PDCP entity re-establishment), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.323 Rel-17 clause 5.1.2 (PDCP entity re-establishment): When upper layers request a PDCP entity re-establishment, the UE shall additionally perform once the procedures described in this clause for Uu or PC5 interface.
- **Labels:** `category=conditional_requirement` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.323_cl5.1.2` | **Gold Claims:** `1`
- **FTST-020_C1** (`entailed`): When upper layers request a PDCP entity re-establishment, the UE shall additionally perform once the procedures described in this clause for Uu or PC5 interface.
  - `attributes`: `{'entity': None, 'parameter': 'PDCP entity re-establishment', 'value': None, 'unit': None, 'condition': None, 'modality': 'shall'}`
- **Verbatim Quote:** `When upper layers request a PDCP entity re-establishment, the UE shall additionally perform once the procedures described in this clause for Uu or PC5 interface.`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-020` | **File:** `existing_application/data/ts_38_323_rel17.txt` | **Release:** `Rel-17` | **Clause:** `5.1.2`
```text
When upper layers request a PDCP entity re-establishment, the UE shall additionally perform once the procedures described in this clause for Uu or PC5 interface. After performing the procedures in this clause, the UE shall follow the procedures in clause 5.2.
When upper layers request a PDCP entity re-establishment, the transmitting PDCP entity shall:
-	for UM DRBs and AM DRBs, reset the ROHC protocol for uplink and start with an IR state in U-mode (as defined in RFC 3095 [8] and RFC 4815 [9]) if drb-ContinueROHC is not configured in TS 38.331 [3];
-	for UM DRBs and AM DRBs, reset the EHC protocol for uplink if drb-ContinueEHC-UL is not configured in TS 38.331 [3];
-	for AM DRBs, reset the UDC compression buffer to all zeros and prefill the dictionary if drb-ContinueUDC is not configured in TS 38.331 [3];
-	for SRBs and UM DRBs, set TX_NEXT to the initial value;
-	for SRBs, discard all stored PDCP SDUs and PDCP PDUs;
-	apply the ciphering algorithm and key provided by upper layers during the PDCP entity re-establishment procedure;
-	apply the integrity protection algorithm and key provided by upper layers during the PDCP entity re-establishment procedure;
-	for UM DRBs, for each PDCP SDU already associated with a PDCP SN but for which a corresponding PDU has not previously been submitted to lower layers, and;
-	for AM DRBs for Uu interface whose PDCP entities were suspended, from the first PDCP SDU for which the successful delivery of the corresponding PDCP Data PDU has not been confirmed by lower layers, for each PDCP SDU already associated with a PDCP SN:
-	consider the PDCP SDUs as received from upper layer;
-	perform transmission of the PDCP SDUs in ascending order of the COUNT value associated to the PDCP SDU prior to the PDCP re-establishment without restarting the discardTimer, as specified in clause 5.2.1;
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-021` — `TS 38.331` / `Rel-17` / `cl.11.2.3`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.331 Release 17 clause 11.2.3 (Mandatory information in inter-node RRC messages), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.331 Rel-17 clause 11.2.3 (Mandatory information in inter-node RRC messages): - The source node shall include all fields necessary to reflect the current AS configuration of the UE, except for the fields sourceSCG-NR-Config, sourceSCG-EUTRA-Config and sourceRB-SN-Config, which can be omitted in case the source MN did not receive the latest configuration from the source SN.
- **Labels:** `category=conditional_requirement` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.331_cl11.2.3` | **Gold Claims:** `1`
- **FTST-021_C1** (`entailed`): - The source node shall include all fields necessary to reflect the current AS configuration of the UE, except for the fields sourceSCG-NR-Config, sourceSCG-EUTRA-Config and sourceRB-SN-Config, which can be omitted in case the source MN did not receive the latest configuration from the source SN.
  - `attributes`: `{'entity': None, 'parameter': 'Mandatory information in inter-node RRC messages', 'value': None, 'unit': None, 'condition': None, 'modality': 'shall'}`
- **Verbatim Quote:** `For the AS-Config transferred within the HandoverPreparationInformation: - The source node shall include all fields nece`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-021` | **File:** `existing_application/data/ts_38_331_rel17.txt` | **Release:** `Rel-17` | **Clause:** `11.2.3`
```text
For the AS-Config transferred within the HandoverPreparationInformation:
-	The source node shall include all fields necessary to reflect the current AS configuration of the UE, except for the fields sourceSCG-NR-Config, sourceSCG-EUTRA-Config and sourceRB-SN-Config, which can be omitted in case the source MN did not receive the latest configuration from the source SN. For RRCReconfiguration included in the field rrcReconfiguration, ReconfigurationWithSync is included with only the mandatory subfields (e.g. newUE-Identity and t304) and ServingCellConfigCommon;
-	Need codes or conditions specified for subfields according to IEs defined in clause 6 do not apply. I.e. some fields shall be included regardless of the "Need" or "Cond" e.g. discardTimer;
-	Based on the received AS configuration, the target node can indicate the delta (difference) to the current AS configuration (as included in HandoverCommand)to the UE. The fields newUE-Identity and t304 included in ReconfigurationWithSync are not used for delta configuration purpose.
The candidateCellInfoListSN(-EUTRA) in CG-Config and the candidateCellInfoListMN(-EUTRA)/candidateCellInfoListSN(-EUTRA) in CG-ConfigInfo need not be included in procedures that do not involve a change of node.
For fields scg-CellGroupConfig, scg-CellGroupConfigEUTRA and scg-RB-Config in CG-Config (sent upon SN initiated SN change or other conditions as specified in field descriptions) and fields mcg-RB-Config, scg-RB-Config and sourceConfigSCG in CG-ConfigInfo (sent upon change of SN):
-	The source node shall include all fields necessary to reflect the current AS configuration of the UE, unless stated otherwise in the field description. For RRCReconfiguration included in the field scg-CellGroupConfig in CG-Config, ReconfigurationWithSync is included with only the mandatory subfields (e.g. newUE-Identity and t304) and ServingCellConfigCommon;
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-022` — `TS 38.211` / `Rel-17` / `cl.4.4.4.6`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.211 Release 17 clause 4.4.4.6 (Interlaced resource blocks), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.211 Rel-17 clause 4.4.4.6 (Interlaced resource blocks): Multiple interlaces of resource blocks are defined where interlace consists of common resource blocks , with being the number of interlaces given by Table 4.4.4.6-1.
- **Labels:** `category=direct_factual` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.211_cl4.4.4.6` | **Gold Claims:** `1`
- **FTST-022_C1** (`entailed`): Multiple interlaces of resource blocks are defined where interlace consists of common resource blocks , with being the number of interlaces given by Table 4.4.4.6-1.
  - `attributes`: `{'entity': None, 'parameter': 'Interlaced resource blocks', 'value': None, 'unit': None, 'condition': None, 'modality': None}`
- **Verbatim Quote:** `Multiple interlaces of resource blocks are defined where interlace consists of common resource blocks , with being the n`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-022` | **File:** `existing_application/data/ts_38_211_rel17.txt` | **Release:** `Rel-17` | **Clause:** `4.4.4.6`
```text
Multiple interlaces of resource blocks are defined where interlace  consists of common resource blocks , with  being the number of interlaces given by Table 4.4.4.6-1. The relation between the interlaced resource block  in bandwidth part  and interlace  and the common resource block  is given by
where  is the common resource block where bandwidth part starts relative to common resource block 0. When there is no risk for confusion the index  may be dropped. 
The UE expects that the number of common resource blocks in an interlace contained within bandwidth part  is no less than 10.
Table 4.4.4.6-1: The number of resource block interlaces.
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-023` — `TS 38.212` / `Rel-17` / `cl.6.3.1.2.1`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.212 Release 17 clause 6.3.1.2.1 (UCI encoded by Polar code), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.212 Rel-17 clause 6.3.1.2.1 (UCI encoded by Polar code): If the payload size , code block segmentation and CRC attachment is performed according to Clause 5.2.1.
- **Labels:** `category=conditional_requirement` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.212_cl6.3.1.2.1` | **Gold Claims:** `1`
- **FTST-023_C1** (`entailed`): If the payload size , code block segmentation and CRC attachment is performed according to Clause 5.2.1.
  - `attributes`: `{'entity': None, 'parameter': 'UCI encoded by Polar code', 'value': None, 'unit': None, 'condition': None, 'modality': None}`
- **Verbatim Quote:** `If the payload size , code block segmentation and CRC attachment is performed according to Clause 5.2.1.`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-023` | **File:** `existing_application/data/ts_38_212_rel17.txt` | **Release:** `Rel-17` | **Clause:** `6.3.1.2.1`
```text
If the payload size , code block segmentation and CRC attachment is performed according to Clause 5.2.1. If ( and ) or if , ; otherwise , where  is the rate matching output sequence length as given in Clauses 6.3.1.4.1 and 6.3.1.4.3.
If , the parity bits  in Clause 5.2.1 are computed by setting  to 6 bits and using the generator polynomial  in Clause 5.1, resulting in the sequence  where  is the code block number and  is the number of bits for code block number . 
If , the parity bits  in Clause 5.2.1 are computed by setting  to 11 bits and using the generator polynomial  in Clause 5.1, resulting in the sequence  where  is the code block number and  is the number of bits for code block number .
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-024` — `TS 38.213` / `Rel-17` / `cl.17.1`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.213 Release 17 clause 17.1 (RedCap UE procedures), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.213 Rel-17 clause 17.1 (RedCap UE procedures): Procedures for a RedCap UE are same as described for a UE in all other clauses of this document unless stated otherwise.
- **Labels:** `category=conditional_requirement` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.213_cl17.1` | **Gold Claims:** `1`
- **FTST-024_C1** (`entailed`): Procedures for a RedCap UE are same as described for a UE in all other clauses of this document unless stated otherwise.
  - `attributes`: `{'entity': None, 'parameter': 'RedCap UE procedures', 'value': None, 'unit': None, 'condition': None, 'modality': None}`
- **Verbatim Quote:** `Procedures for a RedCap UE are same as described for a UE in all other clauses of this document unless stated otherwise.`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-024` | **File:** `existing_application/data/ts_38_213_rel17.txt` | **Release:** `Rel-17` | **Clause:** `17.1`
```text
Procedures for a RedCap UE are same as described for a UE in all other clauses of this document unless stated otherwise. In this clause, the term 'UE' refers to a RedCap UE.
A UE expects the initial DL BWP and the active DL BWP after the UE (re)establishes dedicated RRC connection to be smaller than or equal to the maximum DL bandwidth that the UE supports. A UE can be provided a DL BWP by initialDownlinkBWP-RedCap, and an UL BWP by initialUplinkBWP-RedCap. If initialUplinkBWP indicates an UL BWP that is larger than a maximum UL BWP that a UE supports, the UE expects to be provided an UL BWP by initialUplinkBWP-RedCap that is smaller than or equal to the maximum UL bandwidth that the UE supports.
If a UE is provided controlResourceSetZero and searchSpaceZero in PDCCH-ConfigSIB1 or PDCCH-ConfigCommon, the UE determines a CORESET for a search space set from controlResourcesetZero as described in clause 13 and for Tables 13-1 through 13-10, and determines corresponding PDCCH monitoring occasions as described in clause 13 and for Tables 13-11 through 13-15. If the active DL BWP is not the initial DL BWP, the UE determines PDCCH monitoring occasions for the search space set if the CORESET bandwidth is within the active DL BWP and the active DL BWP has same SCS configuration and same cyclic prefix 
-	as the DL BWP by initialDownlinkBWP-RedCap if provided, and
-	as the DL BWP provided by initialDownlinkBWP if provided or as those for the PDCCH reception in the CORESET for Type0-PDCCH CSS set if initialDownlinkBWP is not provided. 
For unpaired spectrum operation, a RedCap UE does not expect to receive a configuration where the center frequency for an initial DL BWP in which the UE is configured to monitor Type1-PDCCH CSS set, or a CSS set provided by sdt-SearchSpace for PUSCH transmission in RRC_INACTIVE state as described in clause 19.1 or clause 19.2, is different than the center frequency for an initial UL BWP in which the RedCap UE may transmit Msg1/Msg3 or MsgA.
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-025` — `TS 38.214` / `Rel-17` / `cl.5.1.2.3`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.214 Release 17 clause 5.1.2.3 (Physical resource block (PRB) bundling), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.214 Rel-17 clause 5.1.2.3 (Physical resource block (PRB) bundling): A UE may assume that precoding granularity is consecutive resource blocks in the frequency domain.
- **Labels:** `category=normative_modality` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.214_cl5.1.2.3` | **Gold Claims:** `1`
- **FTST-025_C1** (`entailed`): A UE may assume that precoding granularity is consecutive resource blocks in the frequency domain.
  - `attributes`: `{'entity': None, 'parameter': 'Physical resource block (PRB) bundling', 'value': None, 'unit': None, 'condition': None, 'modality': 'may'}`
- **Verbatim Quote:** `The PRB bundling procedures for PDSCH scheduled by PDCCH with DCI format 1_1 described in this clause equally apply to P`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-025` | **File:** `existing_application/data/ts_38_214_rel17.txt` | **Release:** `Rel-17` | **Clause:** `5.1.2.3`
```text
The PRB bundling procedures for PDSCH scheduled by PDCCH with DCI format 1_1 described in this clause equally apply to PDSCH scheduled by PDCCH with DCI format 1_2, by applying the parameters of prb-BundlingTypeDCI-1-2 instead of prb-BundlingType as well as vrb-ToPRB-InterleaverDCI-1-2 instead of vrb-ToPRB-Interleaver. The PRB bundling procedures for PDSCH scheduled by PDCCH with DCI format 1_1 described in this clause equally apply to PDSCH scheduled by PDCCH with DCI format 4_2, by applying the parameters of prb-BundlingType given by pdsch-ConfigMulticast as well as vrb-ToPRB-Interleaver given by pdsch-ConfigMulticast.
A UE may assume that precoding granularity is  consecutive resource blocks in the frequency domain.  can be equal to one of the values among {2, 4, wideband}.
If  is determined as "wideband", the UE is not expected to be scheduled with non-contiguous PRBs and the UE may assume that the same precoding is applied to the allocated resource associated with a same TCI state or a same QCL assumption.
If  is determined as one of the values among {2, 4}, Precoding Resource Block Group (PRGs) partitions the bandwidth part i with  consecutive PRBs. Actual number of consecutive PRBs in each PRG could be one or more. 
The first PRG size is given by  and the last PRG size given by  if , and the last PRG size is if . For PDSCH scheduled by PDCCH with DCI scrambled using G-RNTI or G-CS-RNTI,  is the starting PRB of the CFR and  is the CFR.
The UE may assume the same precoding is applied for any downlink contiguous allocation of PRBs in a PRG.
For PDSCH carrying SIB1 scheduled by PDCCH with CRC scrambled by SI-RNTI, a PRG is partitioned from the lowest numbered resource block of CORESET 0 if the corresponding PDCCH is associated with CORESET 0 and Type0-PDCCH common search space and is addressed to SI-RNTI; otherwise, a PRG is partitioned from common resource block 0.
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-026` — `TS 38.321` / `Rel-17` / `cl.5.1.4`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.321 Release 17 clause 5.1.4 (Random Access Response reception), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.321 Rel-17 clause 5.1.4 (Random Access Response reception): Once the Random Access Preamble is transmitted and regardless of the possible occurrence of a measurement gap, the MAC entity shall:
- **Labels:** `category=normative_modality` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.321_cl5.1.4` | **Gold Claims:** `1`
- **FTST-026_C1** (`entailed`): Once the Random Access Preamble is transmitted and regardless of the possible occurrence of a measurement gap, the MAC entity shall:
  - `attributes`: `{'entity': None, 'parameter': 'Random Access Response reception', 'value': None, 'unit': None, 'condition': None, 'modality': 'shall'}`
- **Verbatim Quote:** `Once the Random Access Preamble is transmitted and regardless of the possible occurrence of a measurement gap, the MAC entity shall:`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-026` | **File:** `existing_application/data/ts_38_321_rel17.txt` | **Release:** `Rel-17` | **Clause:** `5.1.4`
```text
Once the Random Access Preamble is transmitted and regardless of the possible occurrence of a measurement gap, the MAC entity shall:
1>	if the contention-free Random Access Preamble for beam failure recovery request was transmitted by the MAC entity:
2>	if the contention-free Random Access Preamble for beam failure recovery request was transmitted on a non-terrestrial network:
3>	start the ra-ResponseWindow configured in BeamFailureRecoveryConfig at the PDCCH occasion as specified in TS 38.213 [6].
2>	else:
3>	start the ra-ResponseWindow configured in BeamFailureRecoveryConfig at the first PDCCH occasion as specified in TS 38.213 [6] from the end of the Random Access Preamble transmission.
2>	monitor for a PDCCH transmission on the search space indicated by recoverySearchSpaceId of the SpCell identified by the C-RNTI while ra-ResponseWindow is running.
1>	else:
2>	if the Random Access Preamble was transmitted on a non-terrestrial network:
3>	start the ra-ResponseWindow configured in RACH-ConfigCommon at the PDCCH occasion as specified in TS 38.213 [6].
2>	else:
3>	start the ra-ResponseWindow configured in RACH-ConfigCommon at the first PDCCH occasion as specified in TS 38.213 [6] from the end of the Random Access Preamble transmission.
2>	monitor the PDCCH of the SpCell for Random Access Response(s) identified by the RA-RNTI while the ra-ResponseWindow is running.
1>	if notification of a reception of a PDCCH transmission on the search space indicated by recoverySearchSpaceId is received from lower layers on the Serving Cell where the preamble was transmitted; and
1>	if PDCCH transmission is addressed to the C-RNTI; and
1>	if the contention-free Random Access Preamble for beam failure recovery request was transmitted by the MAC entity:
2>	consider the Random Access procedure successfully completed.
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-027` — `TS 38.322` / `Rel-17` / `cl.5.1.1`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.322 Release 17 clause 5.1.1 (RLC entity establishment), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.322 Rel-17 clause 5.1.1 (RLC entity establishment): When upper layers request an RLC entity establishment, the UE shall:
- **Labels:** `category=conditional_requirement` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.322_cl5.1.1` | **Gold Claims:** `1`
- **FTST-027_C1** (`entailed`): When upper layers request an RLC entity establishment, the UE shall:
  - `attributes`: `{'entity': None, 'parameter': 'RLC entity establishment', 'value': None, 'unit': None, 'condition': None, 'modality': 'shall'}`
- **Verbatim Quote:** `When upper layers request an RLC entity establishment, the UE shall:`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-027` | **File:** `existing_application/data/ts_38_322_rel17.txt` | **Release:** `Rel-17` | **Clause:** `5.1.1`
```text
When upper layers request an RLC entity establishment, the UE shall:
-	establish a RLC entity;
-	set the state variables of the RLC entity to initial values;
-	follow the procedures in clause 5.2.
For NR sidelink groupcast and broadcast or SL-SRB4, when receiving the first UMD PDU from a Source Layer 2 ID and Destination Layer 2 ID pair for an LCID, and there is not yet a corresponding receiving RLC entity for a radio bearer, the UE shall:
-	establish a receiving RLC entity;
-	set the state variables of the RLC entity to initial values;
-	follow the procedures in clause 5.2.
NOTE:	The receiving RLC entity of SL-SRB0 and SL-SRB1 is established same as NR sidelink groupcast and broadcast.
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-028` — `TS 38.323` / `Rel-17` / `cl.5.1.3`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.323 Release 17 clause 5.1.3 (PDCP entity release), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.323 Rel-17 clause 5.1.3 (PDCP entity release): When upper layers request a PDCP entity release for a radio bearer for Uu or PC5 interface, the UE shall:
- **Labels:** `category=conditional_requirement` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.323_cl5.1.3` | **Gold Claims:** `1`
- **FTST-028_C1** (`entailed`): When upper layers request a PDCP entity release for a radio bearer for Uu or PC5 interface, the UE shall:
  - `attributes`: `{'entity': None, 'parameter': 'PDCP entity release', 'value': None, 'unit': None, 'condition': None, 'modality': 'shall'}`
- **Verbatim Quote:** `When upper layers request a PDCP entity release for a radio bearer for Uu or PC5 interface, the UE shall:`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-028` | **File:** `existing_application/data/ts_38_323_rel17.txt` | **Release:** `Rel-17` | **Clause:** `5.1.3`
```text
When upper layers request a PDCP entity release for a radio bearer for Uu or PC5 interface, the UE shall:
-	discard all stored PDCP SDUs and PDCP PDUs in the transmitting PDCP entity;
-	for UM DRBs, AM DRBs, UM MRBs and AM MRBs, deliver the PDCP SDUs stored in the receiving PDCP entity to upper layers in ascending order of associated COUNT values after performing header decompression, if not decompressed before;
-	release the PDCP entity for the radio bearer.
NOTE:	For NR sidelink communication for groupcast and broadcast or for sidelink SRB4, the receiving PDCP entity release for an SLRB is up to UE implementation.
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-029` — `TS 38.331` / `Rel-17` / `cl.11.4`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.331 Release 17 clause 11.4 (Inter-node RRC multiplicity and type constraint values), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.331 Rel-17 clause 11.4 (Inter-node RRC multiplicity and type constraint values): The UE performance requirements for procedures are specified in the following tables.
- **Labels:** `category=entity_relationship` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.331_cl11.4` | **Gold Claims:** `1`
- **FTST-029_C1** (`entailed`): The UE performance requirements for procedures are specified in the following tables.
  - `attributes`: `{'entity': None, 'parameter': 'Inter-node RRC multiplicity and type constraint values', 'value': None, 'unit': None, 'condition': None, 'modality': None}`
- **Verbatim Quote:** `– Multiplicity and type constraints definitions -- ASN1START -- TAG-NR-MULTIPLICITY-AND-CONSTRAINTS-START maxMeasFreqsMN`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-029` | **File:** `existing_application/data/ts_38_331_rel17.txt` | **Release:** `Rel-17` | **Clause:** `11.4`
```text
–	Multiplicity and type constraints definitions
-- ASN1START
-- TAG-NR-MULTIPLICITY-AND-CONSTRAINTS-START
maxMeasFreqsMN              INTEGER ::= 32  -- Maximum number of MN-configured measurement frequencies
maxMeasFreqsSN              INTEGER ::= 32  -- Maximum number of SN-configured measurement frequencies
maxMeasIdentitiesMN         INTEGER ::= 62  -- Maximum number of measurement identities that a UE can be configured with
maxCellPrep                 INTEGER ::= 32  -- Maximum number of cells prepared for handover
-- TAG-NR-MULTIPLICITY-AND-CONSTRAINTS-STOP
-- ASN1STOP
–	End of NR-InterNodeDefinitions
-- ASN1START
-- TAG-NR-INTER-NODE-DEFINITIONS-END-START
END
-- TAG-NR-INTER-NODE-DEFINITIONS-END-STOP
-- ASN1STOP
12	Processing delay requirements for RRC procedures
The UE performance requirements for  procedures are specified in the following tables. The performance requirement is expressed as the time in [ms] from the end of reception of the network -> UE message on the UE physical layer up to when the UE shall be ready for the reception of uplink grant for the UE -> network response message with no access delay other than the TTI-alignment (e.g. excluding delays caused by scheduling, the random access procedure or physical layer synchronisation). In case the RRC procedure triggers BWP switching, the RRC procedure delay is the value defined in the following table plus the BWP switching delay defined in TS 38.133 [14], clause 8.6.3.
Figure 12.1-1: Illustration of RRC procedure delay
Table 12.1-1: UE performance requirements for  procedures for UEs
Annex A (informative):	Guidelines, mainly on use of ASN.1
A.1	Introduction
The following clauses contain guidelines for the specification of RRC protocol data units (PDUs) with ASN.1.
A.2	Procedural specification
A.2.1	General principles
The procedural specification provides an overall high level description regarding the UE behaviour in a particular scenario.
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-030` — `TS 38.211` / `Rel-17` / `cl.5.3.1`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.211 Release 17 clause 5.3.1 (OFDM baseband signal generation for all channels except PRACH and RIM-RS), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.211 Rel-17 clause 5.3.1 (OFDM baseband signal generation for all channels except PRACH and RIM-RS): The time-continuous signal on antenna port and subcarrier spacing configuration for OFDM symbol in a subframe for any physical channel or signal except PRACH is defined by
- **Labels:** `category=conditional_requirement` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.211_cl5.3.1` | **Gold Claims:** `1`
- **FTST-030_C1** (`entailed`): The time-continuous signal on antenna port and subcarrier spacing configuration for OFDM symbol in a subframe for any physical channel or signal except PRACH is defined by
  - `attributes`: `{'entity': None, 'parameter': 'OFDM baseband signal generation for all channels except PRACH and RIM-RS', 'value': None, 'unit': None, 'condition': None, 'modality': None}`
- **Verbatim Quote:** `The time-continuous signal on antenna port and subcarrier spacing configuration for OFDM symbol in a subframe for any ph`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-030` | **File:** `existing_application/data/ts_38_211_rel17.txt` | **Release:** `Rel-17` | **Clause:** `5.3.1`
```text
The time-continuous signal  on antenna port  and subcarrier spacing configuration  for OFDM symbol  in a subframe for any physical channel or signal except PRACH is defined by
where  at the start of the subframe, 
and
-	 is given by clause 4.2;
-	 is the subcarrier spacing configuration; 
-	 is the largest  value among the subcarrier spacing configurations by scs-SpecificCarrierList for each of uplink and downlink and by sl-SCS-SpecificCarrierList for sidelink.
In case of cyclic prefix extension of the first OFDM symbol  allocated for PUSCH, SRS, or PUCCH transmission, the time-continuous signal  for the interval  preceding the first OFDM symbol for PUSCH, SRS, or PUCCH is given by
where  refers to the signal in the previous subframe and 
-	for dynamically scheduled PUSCH, SRS, and PUCCH transmissions
	where  is given by Table 5.3.1-1 with  for ,  for , and  and  given by the higher-layer parameters cp-ExtensionC2 and cp-ExtensionC3, respectively, and  given by clause 4.3.1. For contention-based random access, or in absence of higher-layer configuration of  and , the value of shall be set to the largest integer fulfilling  for each of the values of . Text is applied to the first UL transmission scheduled by the scheduling DCI.
-	for a PUSCH transmission using configured grant
	where   is given by Table 5.3.1-2 with the index  given by the procedure in [6, TS 38.214].
The starting position of OFDM symbol  for subcarrier spacing configuration in a subframe is given by
Table 5.3.1-1: The variables  and  for cyclic prefix extension 
Table 5.3.1-2: The variable  for cyclic prefix extension with configured grants.
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-031` — `TS 38.212` / `Rel-17` / `cl.6.3.2.1.1`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.212 Release 17 clause 6.3.2.1.1 (HARQ-ACK), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.212 Rel-17 clause 6.3.2.1.1 (HARQ-ACK): If HARQ-ACK bits are transmitted on a PUSCH, the UCI bit sequence is determined as follows:
- **Labels:** `category=conditional_requirement` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.212_cl6.3.2.1.1` | **Gold Claims:** `1`
- **FTST-031_C1** (`entailed`): If HARQ-ACK bits are transmitted on a PUSCH, the UCI bit sequence is determined as follows:
  - `attributes`: `{'entity': None, 'parameter': 'HARQ-ACK', 'value': None, 'unit': None, 'condition': None, 'modality': None}`
- **Verbatim Quote:** `If HARQ-ACK bits are transmitted on a PUSCH, the UCI bit sequence is determined as follows: - If UCI is transmitted on P`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-031` | **File:** `existing_application/data/ts_38_212_rel17.txt` | **Release:** `Rel-17` | **Clause:** `6.3.2.1.1`
```text
If HARQ-ACK bits are transmitted on a PUSCH, the UCI bit sequence  is determined as follows:
-	If UCI is transmitted on PUSCH without UL-SCH and the UCI includes CSI part 1 without CSI part 2, 
-	if there is no HARQ-ACK bit given by Clause 9.1 of [5, TS 38.213], set , , and ;
-	if there is only one HARQ-ACK bit  given by Clause 9.1 of [5, TS 38.213], set , , and ;
-	otherwise, set  for  and , where the HARQ-ACK bit sequence  is given by Clause 9.1 of [5, TS 38.213].
6.3.2.1.2	CSI
If cqi-BitsPerSubband is configured, this Clause 6.3.2.1.2 applies by taking Subband CQI as Subband differential CQI and replacing the corresponding number of bits 2 by 4.
The bitwidth for PMI of codebookType=typeI-SinglePanel and codebookType=typeI-MultiPanel is specified in Clause 6.3.1.1.2.
The bitwidth for RI/LI/CQI/CRI of codebookType=typeI-SinglePanel and codebookType=typeI-MultiPanel is specified in Clause 6.3.1.1.2.
The bitwidth for PMI/RI/LI/CQI/CRI with 1 CSI-RS port is specified in Clause 6.3.1.1.2.
The bitwidth for PMI of codebookType=typeII is provided in Tables 6.3.2.1.2-1, where the values of , , , , , , and  are given by Clause 5.2.2.2.3 in [6, TS 38.214].
Table 6.3.2.1.2-1: PMI of codebookType= typeII
The bitwidth for PMI of codebookType=typeII-r16 is provided in Tables 6.3.2.1.2-1A, where the values of , , , , , and  are given by Clause 5.2.2.2.5 in [6, TS 38.214].
Table 6.3.2.1.2-1A: PMI of codebookType= typeII-r16
Note:	the bitwidth for ,  and  shown in Table 6.3.2.1.2-1A is the total bitwidth of ,  and  up to Rank = , respectively, and the corresponding per layer bitwidths are , , and 4, (i.e., 1, 3, and 4 bits for each respective indicator elements , , and , respectively), where  as defined in Clause 5.2.2.2.5 in [6, TS 38.214] is the number of nonzero coefficients for layer  such that .
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-032` — `TS 38.213` / `Rel-17` / `cl.19.2`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.213 Release 17 clause 19.2 (Random-access based PUSCH transmission), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.213 Rel-17 clause 19.2 (Random-access based PUSCH transmission): The UE procedure is as described in clause 8, including clauses 8.1 through 8.4.
- **Labels:** `category=entity_relationship` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.213_cl19.2` | **Gold Claims:** `1`
- **FTST-032_C1** (`entailed`): The UE procedure is as described in clause 8, including clauses 8.1 through 8.4.
  - `attributes`: `{'entity': None, 'parameter': 'Random-access based PUSCH transmission', 'value': None, 'unit': None, 'condition': None, 'modality': None}`
- **Verbatim Quote:** `The UE procedure is as described in clause 8, including clauses 8.1 through 8.4.`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-032` | **File:** `existing_application/data/ts_38_213_rel17.txt` | **Release:** `Rel-17` | **Clause:** `19.2`
```text
A UE indicated to release a dedicated RRC connection can be provided a configuration for a Type-1 and/or a Type-2 random access procedure on the initial UL BWP [12, TS 38.331]. PRACH occasions can have either a common configuration as, or a separate configuration from, PRACH occasions for Type-1 or Type-2 random access procedure as described in clause 8.1. The UE procedure is as described in clause 8, including clauses 8.1 through 8.4. The UE transmits a PRACH preamble with a power determined as described in clause 7.4.
For a common configuration of PRACH occasions and a Type-1 or a Type-2 random access procedure, a UE can be provided a number of contention based preambles per SS/PBCH block index per valid PRACH occasion by startPreambleForThisPartition and numberOfPreamblesPerSSB-ForThisPartition when smallData is present in corresponding FeatureCombination. A PRACH transmission can be on a subset of PRACH occasions associated with a same SS/PBCH block index within an SSB-RO mapping cycle as determined by a PRACH mask index provided by ssb-SharedRO-MaskIndex according to [11, TS 38.321]. 
A UE can be provided by sdt-SearchSpace a CSS set to monitor, after contention resolution according to [11, TS 38.321], PDCCH for detection of a DCI format 0_0 or DCI format 1_0 with CRC scrambled by C-RNTI for scheduling respective PUSCH transmissions or PDSCH receptions; otherwise, if the UE is not provided sdt-SearchSpace, the UE monitors PDCCH according to a Type1-PDCCH CSS set as described in clause 10.1. The UE may assume that the DM-RS antenna port associated with the PDCCH receptions, the DM-RS antenna port associated with the PDSCH receptions, and the SS/PBCH block associated with the PRACH transmission are quasi co-located with respect to average gain and quasi co-location 'typeA' or 'typeD' properties.
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-033` — `TS 38.214` / `Rel-17` / `cl.5.1.3.1`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.214 Release 17 clause 5.1.3.1 (Modulation order and target code rate determination), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.214 Rel-17 clause 5.1.3.1 (Modulation order and target code rate determination): if the higher layer parameter mcs-Table-r17 given by PDSCH-Config is set to 'qam1024', and the PDSCH is scheduled by a PDCCH with DCI format 1_1 with CRC scrambled by C-RNTI
- **Labels:** `category=conditional_requirement` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.214_cl5.1.3.1` | **Gold Claims:** `1`
- **FTST-033_C1** (`entailed`): if the higher layer parameter mcs-Table-r17 given by PDSCH-Config is set to 'qam1024', and the PDSCH is scheduled by a PDCCH with DCI format 1_1 with CRC scrambled by C-RNTI
  - `attributes`: `{'entity': None, 'parameter': 'Modulation order and target code rate determination', 'value': None, 'unit': None, 'condition': None, 'modality': None}`
- **Verbatim Quote:** `if the higher layer parameter mcs-Table-r17 given by PDSCH-Config is set to 'qam1024', and the PDSCH is scheduled by a PDCCH with DCI format 1_1 with CRC scrambled by C-RNTI`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-033` | **File:** `existing_application/data/ts_38_214_rel17.txt` | **Release:** `Rel-17` | **Clause:** `5.1.3.1`
```text
For the PDSCH scheduled by a PDCCH with DCI format 1_0, format 1_1, format 1_2, format 4_0, format 4_1 or format 4_2 with CRC scrambled by C-RNTI, MCS-C-RNTI, TC-RNTI, CS-RNTI, SI-RNTI, RA-RNTI, MSGB-RNTI, G-RNTI, G-CS-RNTI, MCCH-RNTI or P-RNTI, or for the PDSCH scheduled without corresponding PDCCH transmissions using the higher-layer-provided PDSCH configuration SPS-Config, 
if the higher layer parameter mcs-Table-r17 given by PDSCH-Config is set to 'qam1024', and the PDSCH is scheduled by a PDCCH with DCI format 1_1 with CRC scrambled by C-RNTI
-	the UE shall use IMCS and Table 5.1.3.1-4 to determine the modulation order (Qm) and Target code rate (R) used in the physical downlink shared channel. 
elseif mcs-TableDCI-1-2-r17 given by PDSCH-Config is set to 'qam1024', and the PDSCH is scheduled by a PDCCH with DCI format 1_2 with CRC scrambled by C-RNTI
-	the UE shall use IMCS and Table 5.1.3.1-4 to determine the modulation order (Qm) and Target code rate (R) used in the physical downlink shared channel.
elseif the higher layer parameter mcs-TableDCI-1-2 given by PDSCH-Config is set to 'qam256', and the PDSCH is scheduled by a PDCCH with DCI format 1_2 with CRC scrambled by C-RNTI
-	the UE shall use IMCS and Table 5.1.3.1-2 to determine the modulation order (Qm) and Target code rate (R) used in the physical downlink shared channel. 
elseif the UE is not configured with MCS-C-RNTI, the higher layer parameter mcs-TableDCI-1-2 given by PDSCH-Config is set to 'qam64LowSE', and the PDSCH is scheduled by a PDCCH with DCI format 1_2 scrambled by C-RNTI
-	the UE shall use IMCS and Table 5.1.3.1-3 to determine the modulation order (Qm) and Target code rate (R) used in the physical downlink shared channel. 
elseif the higher layer parameter mcs-Table given by PDSCH-Config is set to 'qam256', and the PDSCH is scheduled by a PDCCH with DCI format 1_1 with CRC scrambled by C-RNTI
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-034` — `TS 38.321` / `Rel-17` / `cl.5.1.5`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.321 Release 17 clause 5.1.5 (Contention Resolution), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.321 Rel-17 clause 5.1.5 (Contention Resolution): Once Msg3 is transmitted the MAC entity shall:
- **Labels:** `category=normative_modality` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.321_cl5.1.5` | **Gold Claims:** `1`
- **FTST-034_C1** (`entailed`): Once Msg3 is transmitted the MAC entity shall:
  - `attributes`: `{'entity': None, 'parameter': 'Contention Resolution', 'value': None, 'unit': None, 'condition': None, 'modality': 'shall'}`
- **Verbatim Quote:** `Once Msg3 is transmitted the MAC entity shall:`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-034` | **File:** `existing_application/data/ts_38_321_rel17.txt` | **Release:** `Rel-17` | **Clause:** `5.1.5`
```text
Once Msg3 is transmitted the MAC entity shall:
1>	if the Msg3 transmission (i.e. initial transmission or HARQ retransmission) is scheduled with PUSCH repetition Type A:
2>	if Msg3 is transmitted on a non-terrestrial network:
3>	start or restart the ra-ContentionResolutionTimer in the first symbol after the end of all repetitions of the Msg3 transmission plus the UE-gNB RTT.
2>	else:
3>	start or restart the ra-ContentionResolutionTimer in the first symbol after the end of all repetitions of the Msg3 transmission.
1>	else if Msg3 transmission (i.e. initial transmission or HARQ retransmission) is transmitted on a non-terrestrial network:
2>	start or restart the ra-ContentionResolutionTimer in the first symbol after the end of the Msg3 transmission plus the UE-gNB RTT.
1>	else:
2>	start or restart the ra-ContentionResolutionTimer in the first symbol after the end of the Msg3 transmission.
1>	monitor the PDCCH while the ra-ContentionResolutionTimer is running regardless of the possible occurrence of a measurement gap;
1>	if notification of a reception of a PDCCH transmission of the SpCell is received from lower layers:
2>	if the C-RNTI MAC CE was included in Msg3:
3>	if the Random Access procedure was initiated for SpCell beam failure recovery or for beam failure recovery of both BFD-RS sets of SpCell (as specified in clause 5.17) and the PDCCH transmission is addressed to the C-RNTI; or
3>	if the Random Access procedure was initiated by a PDCCH order and the PDCCH transmission is addressed to the C-RNTI; or
3>	if the Random Access procedure was initiated by the MAC sublayer itself or by the RRC sublayer and the PDCCH transmission is addressed to the C-RNTI and contains a UL grant for a new transmission:
4>	consider this Contention Resolution successful;
4>	stop ra-ContentionResolutionTimer;
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-035` — `TS 38.322` / `Rel-17` / `cl.5.1.3`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.322 Release 17 clause 5.1.3 (RLC entity release), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.322 Rel-17 clause 5.1.3 (RLC entity release): When upper layers request an RLC entity release, the UE shall:
- **Labels:** `category=conditional_requirement` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.322_cl5.1.3` | **Gold Claims:** `1`
- **FTST-035_C1** (`entailed`): When upper layers request an RLC entity release, the UE shall:
  - `attributes`: `{'entity': None, 'parameter': 'RLC entity release', 'value': None, 'unit': None, 'condition': None, 'modality': 'shall'}`
- **Verbatim Quote:** `When upper layers request an RLC entity release, the UE shall:`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-035` | **File:** `existing_application/data/ts_38_322_rel17.txt` | **Release:** `Rel-17` | **Clause:** `5.1.3`
```text
When upper layers request an RLC entity release, the UE shall:
-	discard all RLC SDUs, RLC SDU segments, and RLC PDUs, if any;
-	release the RLC entity.
NOTE:	For groupcast and broadcast of NR sidelink communication or for SL-SRB4, the receiving UM RLC entity release is up to UE implementation.
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-036` — `TS 38.323` / `Rel-17` / `cl.5.1.5`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.323 Release 17 clause 5.1.5 (PDCP entity reconfiguration), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.323 Rel-17 clause 5.1.5 (PDCP entity reconfiguration): When upper layers reconfigure the PDCP entity to configure DAPS, the UE shall:
- **Labels:** `category=conditional_requirement` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.323_cl5.1.5` | **Gold Claims:** `1`
- **FTST-036_C1** (`entailed`): When upper layers reconfigure the PDCP entity to configure DAPS, the UE shall:
  - `attributes`: `{'entity': None, 'parameter': 'PDCP entity reconfiguration', 'value': None, 'unit': None, 'condition': None, 'modality': 'shall'}`
- **Verbatim Quote:** `When upper layers reconfigure the PDCP entity to configure DAPS, the UE shall:`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-036` | **File:** `existing_application/data/ts_38_323_rel17.txt` | **Release:** `Rel-17` | **Clause:** `5.1.5`
```text
When upper layers reconfigure the PDCP entity to configure DAPS, the UE shall:
-	establish a ciphering function for the radio bearer and apply the ciphering algorithm and key provided by upper layers for the ciphering function;
-	establish an integrity protection function for the radio bearer and apply the integrity protection algorithm and key provided by upper layers for the integrity protection function;
-	establish a header compression protocol for the radio bearer and apply the header compression configuration provided by upper layers for the header compression protocol.
When upper layers reconfigure the PDCP entity to release DAPS, the UE shall:
-	release the ciphering function associated to the released RLC entity for the radio bearer;
-	release the integrity protection function associated to the released RLC entity for the radio bearer;
-	release the header compression protocol associated to the released RLC entity for the radio bearer.
NOTE 1:	The state variables which control the transmission and reception operation should not be reset, and the timers including t-Reordering and discardTimer keep running during PDCP entity reconfiguration procedure.
NOTE 2:	Before releasing the header compression protocol associated to the released RLC entity, how to handle all stored PDCP SDUs received from the released RLC entity is left up to UE implementation.
NOTE 3:	No special handling for the header compression protocol is defined to avoid potential security issue (e.g. keystream reuse) for DAPS handover with no security key change.
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-037` — `TS 38.331` / `Rel-17` / `cl.3.1`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.331 Release 17 clause 3.1 (Definitions), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.331 Rel-17 clause 3.1 (Definitions): BH RLC channel: An RLC channel between two nodes, which is used to transport backhaul packets.
- **Labels:** `category=direct_factual` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.331_cl3.1` | **Gold Claims:** `1`
- **FTST-037_C1** (`entailed`): BH RLC channel: An RLC channel between two nodes, which is used to transport backhaul packets.
  - `attributes`: `{'entity': None, 'parameter': 'Definitions', 'value': None, 'unit': None, 'condition': None, 'modality': None}`
- **Verbatim Quote:** `BH RLC channel: An RLC channel between two nodes, which is used to transport backhaul packets.`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-037` | **File:** `existing_application/data/ts_38_331_rel17.txt` | **Release:** `Rel-17` | **Clause:** `3.1`
```text
For the purposes of the present document, the terms and definitions given in TR 21.905 [1] and the following apply. A term defined in the present document takes precedence over the definition of the same term, if any, in TR 21.905 [1].
AM MRB: An MRB associated with at least an AM RLC bearer for PTP transmission.
BH RLC channel: An RLC channel between two nodes, which is used to transport backhaul packets.
Broadcast MRB: A radio bearer configured for MBS broadcast delivery.
CEIL: Mathematical function used to 'round up' i.e. to the nearest integer having a higher or equal value.
DAPS bearer: a bearer whose radio protocols are located in both the source gNB and the target gNB during DAPS handover to use both source gNB and target gNB resources.
Dedicated signalling: Signalling sent on DCCH logical channel between the network and a single UE.
Dormant BWP: The dormant BWP is one of downlink BWPs configured by the network via dedicated RRC signalling. In the dormant BWP, the UE stops monitoring PDCCH on/for the SCell, but continues performing CSI measurements, Automatic Gain Control (AGC) and beam management, if configured. For each serving cell other than the SpCell or PUCCH SCell, the network may configure one BWP as a dormant BWP.
Earth-fixed cell: An NTN cell fixed with respect to a certain geographic area on Earth. It can be provisioned by beam(s) continuously covering the same geographical area (e.g., the case of GSO satellites).
Field: The individual contents of an information element are referred to as fields.
FLOOR: Mathematical function used to 'round down' i.e. to the nearest integer having a lower or equal value.
Frequency Selection Area ID: An identity used for broadcast MBS session to guide the frequency selection of the UE as defined in TS 23.247 [67].
Global cell identity: An identity to uniquely identifying an NR cell. It is consisted of cellIdentity and plmn-Identity of the first PLMN-Identity in plmn-IdentityList in SIB1.
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-038` — `TS 38.211` / `Rel-17` / `cl.6.2`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.211 Release 17 clause 6.2 (Physical resources), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.211 Rel-17 clause 6.2 (Physical resources): The frame structure and physical resources the UE shall use when transmitting in the uplink transmissions are defined in Clause 4.
- **Labels:** `category=conditional_requirement` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.211_cl6.2` | **Gold Claims:** `1`
- **FTST-038_C1** (`entailed`): The frame structure and physical resources the UE shall use when transmitting in the uplink transmissions are defined in Clause 4.
  - `attributes`: `{'entity': None, 'parameter': 'Physical resources', 'value': None, 'unit': None, 'condition': None, 'modality': 'shall'}`
- **Verbatim Quote:** `The frame structure and physical resources the UE shall use when transmitting in the uplink transmissions are defined in Clause 4.`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-038` | **File:** `existing_application/data/ts_38_211_rel17.txt` | **Release:** `Rel-17` | **Clause:** `6.2`
```text
The frame structure and physical resources the UE shall use when transmitting in the uplink transmissions are defined in Clause 4.
The following antenna ports are defined for the uplink:
-	Antenna ports starting with 0 for demodulation reference signals for PUSCH
-	Antenna ports starting with 1000 for SRS, PUSCH
-	Antenna ports starting with 2000 for PUCCH
-	Antenna port 4000 for PRACH 
If PUSCH repetition Type B as described in clause 6.1 of [6, TS38.214] is applied to a physical channel, the UE transmission shall be such that the channel over which a symbol on the antenna port used for uplink transmission is conveyed can be inferred from the channel over which another symbol on the same antenna port is conveyed if the two symbols correspond to the same actual repetition of a PUSCH transmission with repetition Type B.
If intra-slot frequency hopping is not enabled for a physical channel and PUSCH repetition Type B is not applied to the physical channel, the UE transmission shall be such that the channel over which a symbol on the antenna port used for uplink transmission is conveyed can be inferred from the channel over which another symbol on the same antenna port is conveyed if the two symbols correspond to the same slot.
If intra-slot frequency hopping is enabled for a physical channel, the UE transmission shall be such that the channel over which a symbol on the antenna port used for uplink transmission is conveyed can be inferred from the channel over which another symbol on the same antenna port is conveyed only if the two symbols correspond to the same frequency hop, regardless of whether the frequency hop distance is zero or not.
If DM-RS bundling is applied to PUSCH and/or PUCCH repetitions and/or transport-block processing over multiple slots as described in clause 6.1.7 of [6, 38.214], the UE transmission shall be such that the channel over which a symbol on the antenna port used for uplink transmission is conveyed can be inferred from the channel over which another symbol on the same antenna port is conveyed if the two symbols are transmitted within the same actual time-domain window.
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-039` — `TS 38.212` / `Rel-17` / `cl.6.3.2.4.1`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.212 Release 17 clause 6.3.2.4.1 (UCI encoded by Polar code), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.212 Rel-17 clause 6.3.2.4.1 (UCI encoded by Polar code): For HARQ-ACK transmission on PUSCH not using repetition type B with UL-SCH and if numberOfSlotsTBoMS is not present in the resource allocation table, or if numberOfSlotsTBoMS is present in the resource allocation table and the value of numberOfSlotsTBoMS in the row indicated by the Time domain resource assignment field in DCI is equal to 1, the number of coded modulation symbols per layer for HARQ-ACK transmission, denoted as , is determined as follows:
- **Labels:** `category=conditional_requirement` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.212_cl6.3.2.4.1` | **Gold Claims:** `1`
- **FTST-039_C1** (`entailed`): For HARQ-ACK transmission on PUSCH not using repetition type B with UL-SCH and if numberOfSlotsTBoMS is not present in the resource allocation table, or if numberOfSlotsTBoMS is present in the resource allocation table and the value of numberOfSlotsTBoMS in the row indicated by the Time domain resource assignment field in DCI is equal to 1, the number of coded modulation symbols per layer for HARQ-ACK transmission, denoted as , is determined as follows:
  - `attributes`: `{'entity': None, 'parameter': 'UCI encoded by Polar code', 'value': None, 'unit': None, 'condition': None, 'modality': None}`
- **Verbatim Quote:** `For HARQ-ACK transmission on PUSCH not using repetition type B with UL-SCH and if numberOfSlotsTBoMS is not present in the resource allocation table, or if numberOfSlotsTBoMS is present in the resource allocation table and the value of numberOfSlotsTBoMS in the row indicated by the Time domain resource assignment field in DCI is equal to 1, the number of coded modulation symbols per layer for HARQ-ACK transmission, denoted as , is determined as follows:`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-039` | **File:** `existing_application/data/ts_38_212_rel17.txt` | **Release:** `Rel-17` | **Clause:** `6.3.2.4.1`
```text
6.3.2.4.1.1	HARQ-ACK
For HARQ-ACK transmission on PUSCH not using repetition type B with UL-SCH and if numberOfSlotsTBoMS is not present in the resource allocation table, or if numberOfSlotsTBoMS is present in the resource allocation table and the value of numberOfSlotsTBoMS in the row indicated by the Time domain resource assignment field in DCI is equal to 1, the number of coded modulation symbols per layer for HARQ-ACK transmission, denoted as , is determined as follows:
where
-	 is the number of HARQ-ACK bits;
-	if , ; otherwise  is the number of CRC bits for HARQ-ACK determined according to Clause 6.3.1.2.1;
-	;
-	 is the number of code blocks for UL-SCH of the PUSCH transmission;
-	if the DCI format scheduling the PUSCH transmission includes a CBGTI field indicating that the UE shall not transmit the -th code block, =0; otherwise,  is the -th code block size for UL-SCH of the PUSCH transmission;
-	 is the scheduled bandwidth of the PUSCH transmission, expressed as a number of subcarriers;
-	 is the number of subcarriers in OFDM symbol  that carries PTRS, in the PUSCH transmission;
-	 is the number of resource elements that can be used for transmission of UCI in OFDM symbol , for , in the PUSCH transmission and  is the total number of OFDM symbols of the PUSCH, including all OFDM symbols used for DMRS;
-	for any OFDM symbol that carries DMRS of the PUSCH, ;
-	for any OFDM symbol that does not carry DMRS of the PUSCH, ;
-	 is configured by higher layer parameter scaling;
-	 is the symbol index of the first OFDM symbol that does not carry DMRS of the PUSCH, after the first DMRS symbol(s), in the PUSCH transmission.
For HARQ-ACK transmission on PUSCH not using repetition type B with UL-SCH, and if numberOfSlotsTBoMS is present in the resource allocation table and the value of numberOfSlotsTBoMS in the row indicated by the Time domain resource assignment field in DCI is larger than 1, the number of coded modulation symbols per layer for HARQ-ACK transmission, denoted as , is determined as follows:
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---

## `FTST-040` — `TS 38.213` / `Rel-17` / `cl.7.2`
### 1. Draft Benchmark Entry (`draft_unverified`)
- **Question:** According to 3GPP TS 38.213 Release 17 clause 7.2 (Physical uplink control channel), what is the exact specified requirement and applicable condition?
- **Draft Expected Answer:** Per TS 38.213 Rel-17 clause 7.2 (Physical uplink control channel): If the UE is configured with a SCG, the UE shall apply the procedures described in this clause for both MCG and SCG.
- **Labels:** `category=conditional_requirement` | `secondary_tags=[]` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False`
- **Source Group:** `ts38.213_cl7.2` | **Gold Claims:** `1`
- **FTST-040_C1** (`entailed`): If the UE is configured with a SCG, the UE shall apply the procedures described in this clause for both MCG and SCG.
  - `attributes`: `{'entity': None, 'parameter': 'Physical uplink control channel', 'value': None, 'unit': None, 'condition': None, 'modality': 'shall'}`
- **Verbatim Quote:** `If the UE is configured with a SCG, the UE shall apply the procedures described in this clause for both MCG and SCG.`
- **Notes:** FRESH DRAFT (unverified) curated from unused corpus clause strictly isolated from prior 72 Qs and 187 stress tests. Human must refine question phrasing, verify gold claims/attributes, and confirm exact ETSI source passage.

### 2. Verbatim Original Corpus Evidence
- **Evidence ID:** `EV-FTST-040` | **File:** `existing_application/data/ts_38_213_rel17.txt` | **Release:** `Rel-17` | **Clause:** `7.2`
```text
If the UE is configured with a SCG, the UE shall apply the procedures described in this clause for both MCG and SCG.
-	When the procedures are applied for MCG, the term 'serving cell' in this clause refers to serving cell belonging to the MCG.
-	When the procedures are applied for SCG, the term 'serving cell' in this clause refers to serving cell belonging to the SCG. The term 'primary cell' in this clause refers to the PSCell of the SCG. 
If the UE is configured with a PUCCH-SCell, the UE shall apply the procedures described in this clause for both primary PUCCH group and secondary PUCCH group.
-	When the procedures are applied for the primary PUCCH group, the term 'serving cell' in this clause refers to serving cell belonging to the primary PUCCH group.
-	When the procedures are applied for the secondary PUCCH group, the term 'serving cell' in this clause refers to serving cell belonging to the secondary PUCCH group. The term 'primary cell' in this clause refers to the PUCCH-SCell of the secondary PUCCH group. If pdsch-HARQ-ACK-Codebook-secondaryPUCCHgroup-r16 is provided, pdsch-HARQ-ACK-Codebook is replaced by pdsch-HARQ-ACK-Codebook-secondaryPUCCHgroup-r16.
For unpaired spectrum operation, if the UE is provided a PUCCH-sSCell by pucch-sSCell as described in clause 9.A, the UE shall apply the procedures described in this clause for both the primary cell and the PUCCH-sSCell.
```

### 3. Blank Human Review Template
- `review_verdict`: `approve_as_is` / `needs_correction` | `annotation_status`: `verified` | `verified_by`: `"pragyan"`

---
