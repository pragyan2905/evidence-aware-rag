# Evidence-Aware RAG Benchmark — Consolidated Human Annotation Review Sheet

> **Verification Status:** `10 / 60` items verified (`Q-001`–`Q-010` in `dev`, reviewed by `pragyan` via human review with ChatGPT-assisted evidence auditing); `50 / 60` items (`Q-011`–`Q-060` in `calibration`/`test`) remain `draft_unverified` (`verified_by: pending_human_verification`).

## 1. Dataset Inventory (Legacy vs. Structured Benchmark)

| Collection | File | Count | Splits | Purpose |
|---|---|---:|---|---|
| Legacy Pilot Placeholders (`dev-01`–`dev-12`) | `research/data/questions/dev_pilot.jsonl` | 12 | `dev`: 12 | Early coarse schema bootstrap (`pilot_dev_placeholder`); **excluded from new 60-item benchmark count** |
| Structured Pilot (`Q-001`–`Q-010`) | `research/data/questions/natural_questions_pilot10.jsonl` | 10 | `dev`: 10 | **Verified (`10/10`)** development set (`verified_by: pragyan`) |
| Batch 20 (`Q-011`–`Q-030`) | `research/data/questions/natural_questions_batch20.jsonl` | 20 | `calibration`: 10, `test`: 10 | Balanced Rel-17 & cross-release set |
| Batch 30 (`Q-031`–`Q-060`) | `research/data/questions/natural_questions_batch30.jsonl` | 30 | `calibration`: 10, `test`: 20 | Underrepresented categories & Rel-18-specific features |
| **Structured Benchmark Total (`Q-001`–`Q-060`)** | `pilot10 + batch20 + batch30` | **60** | **`dev`: 10, `calibration`: 20, `test`: 30** | Primary research benchmark (`60` natural questions; `72` combined if including legacy `dev-01`–`dev-12`) |

### Category Distribution (`Q-001`–`Q-060`)

| Primary Category | Dev (`pilot10`) | Calibration | Test | Total (60) |
|---|---:|---:|---:|---:|
| `direct_factual` | 1 | 3 | 4 | 8 |
| `numeric_parameter` | 3 | 3 | 3 | 9 |
| `entity_relationship` | 1 | 3 | 5 | 9 |
| `conditional_requirement` | 2 | 4 | 4 | 10 |
| `normative_modality` | 1 | 3 | 5 | 9 |
| `multi_clause_reasoning` | 1 | 2 | 5 | 8 |
| `insufficient_evidence` | 1 | 2 | 4 | 7 |
| `contradictory_evidence` | 0 | 0 | 0 | 0 |

> Note: `contradictory_evidence` is `0` because no genuine within-release factual contradictions were observed in the inspected 3GPP specifications, and synthetic contradictions are not fabricated into the natural benchmark. Legitimate `Rel-17` -> `Rel-18` evolution items (`Q-010`, `Q-019`, `Q-029`, `Q-049`) are tagged `release_version_sensitive` with `version_difference=True`.

---

## 2. Legacy Pilot Reference (`dev_pilot.jsonl` — 12 Items, Excluded from `Q-001`–`Q-060`)

| ID | Spec(s) | Clause(s) | Category | Split | Status |
|---|---|---|---|---|---|
| `dev-01` | 38.331 | 5.3.3.4 | `direct_factual` | `dev` | `draft_unverified` (`pilot_dev_placeholder`) |
| `dev-02` | 38.331 | 4.2.1 | `direct_factual` | `dev` | `draft_unverified` (`pilot_dev_placeholder`) |
| `dev-03` | 38.331 | 5.3.3.7 | `numeric_parameter` | `dev` | `draft_unverified` (`pilot_dev_placeholder`) |
| `dev-04` | 38.321 | 5.5 | `direct_factual` | `dev` | `draft_unverified` (`pilot_dev_placeholder`) |
| `dev-05` | 38.211 | 5.3.2 | `numeric_parameter` | `dev` | `draft_unverified` (`pilot_dev_placeholder`) |
| `dev-06` | 38.331 | 5.2.2.4.1 | `multi_claim_multi_clause` | `dev` | `draft_unverified` (`pilot_dev_placeholder`) |
| `dev-07` | 38.331 | 5.3.5 | `release_version_sensitive` | `dev` | `draft_unverified` (`pilot_dev_placeholder`) |
| `dev-08` | 38.321 | 5.4.8 | `release_version_sensitive` | `dev` | `draft_unverified` (`pilot_dev_placeholder`) |
| `dev-09` | None (unindexed/OOD) | None | `insufficient_evidence` | `dev` | `draft_unverified` (`pilot_dev_placeholder`) |
| `dev-10` | None (unindexed/OOD) | None | `insufficient_evidence` | `dev` | `draft_unverified` (`pilot_dev_placeholder`) |
| `dev-11` | None (unindexed/OOD) | None | `insufficient_evidence` | `dev` | `draft_unverified` (`pilot_dev_placeholder`) |
| `dev-12` | None (unindexed/OOD) | None | `insufficient_evidence` | `dev` | `draft_unverified` (`pilot_dev_placeholder`) |

---

## 3. Development Set (`Q-001`–`Q-010`)

### Q-001 — `direct_factual` (TS 38.323; Rel-17; clause(s) `4.3.1`)

- **Split:** `dev` | **Source Group:** `ts38.323_cl4.3.1` | **Secondary Tags:** `numeric_parameter`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `verified` (`verified_by: pragyan`)
- **Question:** According to 3GPP TS 38.323 Release 17, which upper layers does PDCP provide its services to, and what is the maximum supported size of a PDCP SDU?
- **Expected Answer:** PDCP provides its services to the RRC or SDAP layers, and the maximum supported size of a PDCP SDU is 9000 bytes.
- **Verified Quote:** `The maximum supported size of a PDCP SDU is 9000 bytes.`
- **Verification Checklist:** `[x] Confirmed against original 3GPP TS 38.323 (Rel-17) clause(s) 4.3.1`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-001` — `TS 38.323` (`Rel-17`), Clause `4.3.1`, Chunk `a8525f63-6c8d-53fe-97cc-80555e8d1e67`:

  > The PDCP layer provides its services to the RRC or SDAP layers. The following services are provided by PDCP to upper layers:
  > -	transfer of user plane data;
  > -	transfer of control plane data;
  > -	header compression;
  > -	uplink data compression;
  > -	ciphering;
  > -	integrity protection.
  > The maximum supported size of a PDCP SDU is 9000 bytes. The maximum supported size of a PDCP Control PDU is 9000 bytes.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-001_C1` | `entailed` | The PDCP layer provides its services to the RRC or SDAP layers. | PDCP layer | upper layers served | RRC or SDAP | — | — | — |
| `Q-001_C2` | `entailed` | The maximum supported size of a PDCP SDU is 9000 bytes. | PDCP SDU | maximum supported size | 9000 | bytes | — | — |

### Q-002 — `numeric_parameter` (TS 38.331; Rel-17; clause(s) `5.5.2.3`)

- **Split:** `dev` | **Source Group:** `ts38.331_cl5.5.2.3` | **Secondary Tags:** `conditional_requirement`, `entity_relationship`, `normative_modality`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `verified` (`verified_by: pragyan`)
- **Question:** During measurement identity addition/modification in 3GPP TS 38.331 Release 17, for a measId included in the received measIdToAddModList, what timer value must a RedCap UE with 1 Rx branch set for T321 when the associated reportType is reportCGI, the measObject concerns NR FR2, and useAutonomousGaps is included in the associated reportConfig?
- **Expected Answer:** For each measId included in the received measIdToAddModList satisfying the specified conditions, the RedCap UE with 1 Rx branch shall start timer T321 with a value of 6 seconds.
- **Verified Quote:** `start timer T321 with the timer value set to 6 seconds for this measId;`
- **Verification Checklist:** `[x] Confirmed against original 3GPP TS 38.331 (Rel-17) clause(s) 5.5.2.3`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-002A` — `TS 38.331` (`Rel-17`), Clause `5.5.2.3`, Chunk `b4ab5df8-8e99-509a-8a36-39f258ef87c1`:

  > The network applies the procedure as follows:
  > -	configure a measId only if the corresponding measurement object, the corresponding reporting configuration and the corresponding quantity configuration, are configured.
  > The UE shall:
  > 1>	for each measId included in the received measIdToAddModList:
  > 2>	if an entry with the matching measId exists in the measIdList within the VarMeasConfig:
  > 3>	replace the entry with the value received for this measId;
  > 2>	else:
  > 3>	add a new entry for this measId to the measIdList within the VarMeasConfig;
  > 2>	remove the measurement reporting entry for this measId from the VarMeasReportList, if included;
  > 2>	stop the periodical reporting timer or timer T321 or timer T322, whichever one is running, and reset the associated information (e.g. timeToTrigger) for this measId;
  > NOTE 1:	If the measId associated with reportConfig for conditional reconfiguration is modified, the conditions are considered to be not fulfilled as specified in 5.3.5.13.4.
  > 2>	if the reportType is set to reportCGI in the reportConfig associated with this measId:
  > 3>	if the measObject associated with this measId concerns E-UTRA:
  > 4>	if the useAutonomousGaps is included in the reportConfig associated with this measId:
  > 5>	start timer T321 with the timer value set to 200 ms for this measId;
  > 4>	else:
  > 5>	start timer T321 with the timer value set to 1 second for this measId;
  > 3>	if the measObject associated with this measId concerns NR:
  > 4>	if the measObject associated with this measId concerns FR1:
  > 5>	if the useAutonomousGaps is included in the reportConfig associated with this measId:

- `EV-002B` — `TS 38.331` (`Rel-17`), Clause `5.5.2.3`, Chunk `2eab34ff-2383-5c22-81f3-b1eda350734a`:

  > 6>	if the UE is a RedCap UE with 1 Rx branch
  > 7>	start timer T321 with the timer value set to 3 seconds for this measId;
  > 6>	else
  > 7>	start timer T321 with the timer value set to 2 seconds for this measId;
  > 5>	else:
  > 6>	start timer T321 with the timer value set to 2 seconds for this measId;
  > 4>	if the measObject associated with this measId concerns FR2:
  > 5>	if the useAutonomousGaps is included in the reportConfig associated with this measId:
  > 6>	if the UE is a RedCap UE with 1 Rx branch
  > 7>	start timer T321 with the timer value set to 6 seconds for this measId;
  > 6>	else
  > 7>	start timer T321 with the timer value set to 5 seconds for this measId;
  > 5>	else:
  > 6>	start timer T321 with the timer value set to 16 seconds for this measId.
  > 2>	if the reportType is set to reportSFTD in the reportConfigNR associated with this measId and the drx-SFTD-NeighMeas is included:
  > 3>	if the measObject associated with this measId concerns FR1:
  > 4>	start timer T322 with the timer value set to 3 seconds for this measId;
  > 3>	if the measObject associated with this measId concerns FR2:
  > 4>	start timer T322 with the timer value set to 24 seconds for this measId.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-002_C1` | `entailed` | For each measId included in the received measIdToAddModList, a RedCap UE with 1 Rx branch shall start timer T321 with a value of 6 seconds when the associated reportType is reportCGI, the measObject concerns NR FR2, and useAutonomousGaps is included in the associated reportConfig. | RedCap UE with 1 Rx branch | T321 | 6 | seconds | For each measId included in the received measIdToAddModList; associated reportType=reportCGI; associated measObject concerns NR FR2; useAutonomousGaps included in associated reportConfig; RedCap UE with 1 Rx branch | shall |

### Q-003 — `numeric_parameter` (TS 38.211; Rel-17; clause(s) `6.3.3.2`)

- **Split:** `dev` | **Source Group:** `ts38.211_cl6.3.3.2` | **Secondary Tags:** `entity_relationship`, `normative_modality`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `verified` (`verified_by: pragyan`)
- **Question:** In 3GPP TS 38.211 Release 17 clause 6.3.3.2, what subcarrier spacing must be assumed for slot numbering in the tables for FR1 and FR2?
- **Expected Answer:** For slot numbering in the tables, a subcarrier spacing of 15 kHz shall be assumed for FR1 and 60 kHz shall be assumed for FR2.
- **Verified Quote:** `For the purpose of slot numbering in the tables, the following subcarrier spacing shall be assumed:`
- **Verification Checklist:** `[x] Confirmed against original 3GPP TS 38.211 (Rel-17) clause(s) 6.3.3.2`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-003` — `TS 38.211` (`Rel-17`), Clause `6.3.3.2`, Chunk `9632785d-365f-5d5e-b1de-ecf2917c3dc9`:

  > For the purpose of slot numbering in the tables, the following subcarrier spacing shall be assumed:
  > -	15 kHz for FR1
  > -	60 kHz for FR2.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-003_C1` | `entailed` | For slot numbering in the tables, a subcarrier spacing of 15 kHz shall be assumed for FR1. | FR1 | subcarrier spacing | 15 | kHz | slot numbering in the tables | shall |
| `Q-003_C2` | `entailed` | For slot numbering in the tables, a subcarrier spacing of 60 kHz shall be assumed for FR2. | FR2 | subcarrier spacing | 60 | kHz | slot numbering in the tables | shall |

### Q-004 — `numeric_parameter` (TS 38.322; Rel-17; clause(s) `7.1`)

- **Split:** `dev` | **Source Group:** `ts38.322_cl7.1` | **Secondary Tags:** `entity_relationship`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `verified` (`verified_by: pragyan`)
- **Question:** In 3GPP TS 38.322 Release 17, what value ranges do RLC state variables take for AM data transfer with a 12-bit SN compared to UM data transfer with a 6-bit SN?
- **Expected Answer:** For AM data transfer with a 12-bit SN, state variables take values from 0 to 4095, whereas for UM data transfer with a 6-bit SN, state variables take values from 0 to 63.
- **Verified Quote:** `All state variables related to AM data transfer can take values from 0 to 4095 for 12 bit SN or from 0 to 262143 for 18 bit SN.`
- **Verification Checklist:** `[x] Confirmed against original 3GPP TS 38.322 (Rel-17) clause(s) 7.1`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-004` — `TS 38.322` (`Rel-17`), Clause `7.1`, Chunk `525d545b-7599-5e4d-a2a6-945c6d9d48b8`:

  > All state variables related to AM data transfer can take values from 0 to 4095 for 12 bit SN or from 0 to 262143 for 18 bit SN. ... All state variables related to UM data transfer can take values from 0 to 63 for 6 bit SN or from 0 to 4095 for 12 bit SN.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-004_C1` | `entailed` | All state variables related to AM data transfer can take values from 0 to 4095 for a 12-bit SN. | AM data transfer (12-bit SN) | state variable range | 0 to 4095 | — | 12 bit SN | can |
| `Q-004_C2` | `entailed` | All state variables related to UM data transfer can take values from 0 to 63 for a 6-bit SN. | UM data transfer (6-bit SN) | state variable range | 0 to 63 | — | 6 bit SN | can |

### Q-005 — `entity_relationship` (TS 38.214; Rel-17; clause(s) `4.1`)

- **Split:** `dev` | **Source Group:** `ts38.214_cl4.1` | **Secondary Tags:** `numeric_parameter`, `normative_modality`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `verified` (`verified_by: pragyan`)
- **Question:** In 3GPP TS 38.214 Release 17 clause 4.1, which network entity determines the downlink transmit EPRE, and what ratio of SSS EPRE to PBCH DM-RS EPRE may the UE assume for SS-RSRP, SS-RSRQ, and SS-SINR measurements?
- **Expected Answer:** The gNB determines the downlink transmit EPRE, and the UE may assume that the ratio of SSS EPRE to PBCH DM-RS EPRE is 0 dB for SS-RSRP, SS-RSRQ, and SS-SINR measurements.
- **Verified Quote:** `For the purpose of SS-RSRP, SS-RSRQ and SS-SINR measurements, the UE may assume that the ratio of SSS EPRE to PBCH DM-RS EPRE is 0 dB.`
- **Verification Checklist:** `[x] Confirmed against original 3GPP TS 38.214 (Rel-17) clause(s) 4.1`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-005` — `TS 38.214` (`Rel-17`), Clause `4.1`, Chunk `f507ee62-0bbd-57ca-8a1a-d373bc070a44`:

  > The gNB determines the downlink transmit EPRE.
  > For the purpose of SS-RSRP, SS-RSRQ and SS-SINR measurements, the UE may assume downlink EPRE is constant across the bandwidth. For the purpose of SS-RSRP, SS-RSRQ and SS-SINR measurements, the UE may assume downlink EPRE is constant over SSS carried in different SS/PBCH blocks. For the purpose of SS-RSRP, SS-RSRQ and SS-SINR measurements, the UE may assume that the ratio of SSS EPRE to PBCH DM-RS EPRE is 0 dB.
  > For the purpose of CSI-RSRP, CSI-RSRQ and CSI-SINR measurements, the UE may assume downlink EPRE of a port of CSI-RS resource configuration is constant across the configured downlink bandwidth and constant across all configured OFDM symbols.
  > The downlink SS/PBCH SSS EPRE can be derived from the SS/PBCH downlink transmit power given by the parameter ss-PBCH-BlockPower provided by higher layers. The downlink SSS transmit power is defined as the linear average over the power contributions (in [W]) of all resource elements that carry the SSS within the operating system bandwidth.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-005_C1` | `entailed` | The gNB determines the downlink transmit EPRE. | gNB | downlink transmit EPRE | — | — | — | — |
| `Q-005_C2` | `entailed` | For SS-RSRP, SS-RSRQ, and SS-SINR measurements, the UE may assume that the ratio of SSS EPRE to PBCH DM-RS EPRE is 0 dB. | UE | SSS EPRE to PBCH DM-RS EPRE ratio | 0 | dB | SS-RSRP, SS-RSRQ and SS-SINR measurements | may |

### Q-006 — `conditional_requirement` (TS 38.212; Rel-17; clause(s) `6.3.1`)

- **Split:** `dev` | **Source Group:** `ts38.212_cl6.3.1` | **Secondary Tags:** `entity_relationship`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `verified` (`verified_by: pragyan`)
- **Question:** In 3GPP TS 38.212 Release 17 clause 6.3.1, under what uci-MuxWithDiffPrio conditions do clauses 6.3.1.1, 6.3.1.4, and 6.3.1.6 apply for PUCCH formats 2/3/4?
- **Expected Answer:** For PUCCH formats 2/3/4, unless stated otherwise, clauses 6.3.1.1, 6.3.1.4 and 6.3.1.6 apply when uci-MuxWithDiffPrio is not configured, or when it is configured and the UCIs for transmission on a PUCCH have the same priority index. Within clause 6.3.1, if the UE is configured with a PUCCH-SCell, uci-MuxWithDiffPrio is replaced by uci-MuxWithDiffPrioSecondaryPUCCHgroup for the secondary PUCCH group.
- **Verified Quote:** `The following clauses 6.3.1.1, 6.3.1.4 and 6.3.1.6 apply by assuming uci-MuxWithDiffPrio is not configured, or uci-MuxWithDiffPrio is configured and the UCIs for transmission on a PUCCH are of the same priority index, unless stated otherwise.`
- **Verification Checklist:** `[x] Confirmed against original 3GPP TS 38.212 (Rel-17) clause(s) 6.3.1`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-006` — `TS 38.212` (`Rel-17`), Clause `6.3.1`, Chunk `11b15eee-e5f2-5378-9c2e-bc84aca4693f`:

  > The procedure in this clause applies to PUCCH formats 2/3/4.
  > The following clauses 6.3.1.2, 6.3.1.3 and 6.3.1.5 apply regardless of whether the higher layer parameter uci-MuxWithDiffPrio is configured or not. The following clauses 6.3.1.1, 6.3.1.4 and 6.3.1.6 apply by assuming uci-MuxWithDiffPrio is not configured, or uci-MuxWithDiffPrio is configured and the UCIs for transmission on a PUCCH are of the same priority index, unless stated otherwise.
  > If the UE is configured with a PUCCH-SCell, uci-MuxWithDiffPrio is replaced by uci-MuxWithDiffPrioSecondaryPUCCHgroup for the secondary PUCCH group in this clause.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-006_C1` | `entailed` | For PUCCH formats 2/3/4, clauses 6.3.1.1, 6.3.1.4 and 6.3.1.6 apply assuming uci-MuxWithDiffPrio is not configured, or it is configured and the UCIs for transmission on a PUCCH have the same priority index, unless stated otherwise. | clauses 6.3.1.1, 6.3.1.4 and 6.3.1.6 | uci-MuxWithDiffPrio | — | — | PUCCH formats 2/3/4; uci-MuxWithDiffPrio not configured, or configured with UCIs for transmission on a PUCCH having the same priority index; unless stated otherwise | — |
| `Q-006_C2` | `entailed` | In clause 6.3.1, if the UE is configured with a PUCCH-SCell, uci-MuxWithDiffPrio is replaced by uci-MuxWithDiffPrioSecondaryPUCCHgroup for the secondary PUCCH group. | UE | uci-MuxWithDiffPrioSecondaryPUCCHgroup | — | — | Within clause 6.3.1; UE configured with a PUCCH-SCell; for the secondary PUCCH group | — |

### Q-007 — `normative_modality` (TS 38.322; Rel-17; clause(s) `5.4`)

- **Split:** `dev` | **Source Group:** `ts38.322_cl5.4` | **Secondary Tags:** `conditional_requirement`, `entity_relationship`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `verified` (`verified_by: pragyan`)
- **Question:** In 3GPP TS 38.322 Release 17 clause 5.4, under what condition must a transmitting AM or UM RLC entity discard an RLC SDU indicated by upper layers, and is the transmitting AM RLC entity permitted to introduce an RLC SN gap when doing so?
- **Expected Answer:** When indicated by an upper layer to discard an RLC SDU, the transmitting AM RLC entity or transmitting UM RLC entity shall discard it if neither the RLC SDU nor a segment thereof has been submitted to lower layers. The transmitting side of an AM RLC entity shall not introduce an RLC SN gap when discarding an RLC SDU.
- **Verified Quote:** `the transmitting side of an AM RLC entity or the transmitting UM RLC entity shall discard the indicated RLC SDU, if neither the RLC SDU nor a segment thereof has been submitted to the lower layers. The transmitting side of an AM RLC entity shall not introduce an RLC SN gap when discarding an RLC SDU.`
- **Verification Checklist:** `[x] Confirmed against original 3GPP TS 38.322 (Rel-17) clause(s) 5.4`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-007` — `TS 38.322` (`Rel-17`), Clause `5.4`, Chunk `8dc84903-cb14-5e2b-bc37-1eaec263f850`:

  > When indicated from upper layer (e.g. PDCP) to discard a particular RLC SDU, the transmitting side of an AM RLC entity or the transmitting UM RLC entity shall discard the indicated RLC SDU, if neither the RLC SDU nor a segment thereof has been submitted to the lower layers. The transmitting side of an AM RLC entity shall not introduce an RLC SN gap when discarding an RLC SDU.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-007_C1` | `entailed` | When indicated by an upper layer to discard an RLC SDU, the transmitting AM RLC entity or transmitting UM RLC entity shall discard it if neither the RLC SDU nor a segment thereof has been submitted to lower layers. | transmitting AM or UM RLC entity | RLC SDU discard | — | — | upper layer indication and neither the RLC SDU nor a segment submitted to lower layers | shall |
| `Q-007_C2` | `entailed` | The transmitting side of an AM RLC entity shall not introduce an RLC SN gap when discarding an RLC SDU. | transmitting side of AM RLC entity | RLC SN gap | — | — | when discarding an RLC SDU | shall not |

### Q-008 — `multi_clause_reasoning` (TS 38.331, 38.323; Rel-17; clause(s) `5.7.6.1`, `5.7.6.2`, `4.3.1`)

- **Split:** `dev` | **Source Group:** `ts38.331_cl5.7.6_plus_ts38.323_cl4.3.1` | **Secondary Tags:** `numeric_parameter`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `verified` (`verified_by: pragyan`)
- **Question:** In 3GPP Release 17, when does the network initiate the DL Dedicated Message Segment transfer procedure in terms of encoded RRC message PDU size (in bytes), which message is sent, and which RRC messages is this segmentation applicable to?
- **Expected Answer:** For applicable Rel-17 DL DCCH RRCReconfiguration and RRCResume messages, the network initiates the DL Dedicated Message Segment transfer procedure by sending DLDedicatedMessageSegment whenever the encoded RRC message PDU exceeds the maximum PDCP SDU size of 9000 bytes. The segmentation threshold is strictly greater than 9000 bytes.
- **Verified Quote:** `The network initiates the DL Dedicated Message Segment transfer procedure whenever the encoded RRC message PDU exceeds the maximum PDCP SDU size. The network initiates the DL Dedicated Message Segment transfer procedure by sending the DLDedicatedMessageSegment message.`
- **Verification Checklist:** `[x] Confirmed against original 3GPP TS 38.331, 38.323 (Rel-17) clause(s) 5.7.6.1, 5.7.6.2, 4.3.1`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-008A` — `TS 38.331` (`Rel-17`), Clause `5.7.6.1`, Chunk `fa631721-e7f3-5536-9244-3e96dbef0bd0`:

  > [5.7.6 DL message segment transfer]
  > 
  > 
  > Figure 5.7.6.1-1: DL message segment transfer
  > The purpose of this procedure is to transfer segments of DL DCCH messages from the network to the UE.
  > NOTE:	The segmentation of DL DCCH message is only applicable to RRCReconfiguration and RRCResume messages in this release.

- `EV-008B` — `TS 38.331` (`Rel-17`), Clause `5.7.6.2`, Chunk `269c6b45-74d1-5207-816f-a35fdff3f620`:

  > The network initiates the DL Dedicated Message Segment transfer procedure whenever the encoded RRC message PDU exceeds the maximum PDCP SDU size. The network initiates the DL Dedicated Message Segment transfer procedure by sending the DLDedicatedMessageSegment message.

- `EV-008C` — `TS 38.323` (`Rel-17`), Clause `4.3.1`, Chunk `a8525f63-6c8d-53fe-97cc-80555e8d1e67`:

  > [4.3 Services]
  > 
  > 
  > The PDCP layer provides its services to the RRC or SDAP layers. The following services are provided by PDCP to upper layers:
  > -	transfer of user plane data;
  > -	transfer of control plane data;
  > -	header compression;
  > -	uplink data compression;
  > -	ciphering;
  > -	integrity protection.
  > The maximum supported size of a PDCP SDU is 9000 bytes. The maximum supported size of a PDCP Control PDU is 9000 bytes.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-008_C1` | `entailed` | For applicable Rel-17 DL DCCH RRCReconfiguration or RRCResume messages, the network initiates the DL Dedicated Message Segment transfer procedure by sending DLDedicatedMessageSegment whenever the encoded RRC message PDU exceeds 9000 bytes. | network | DL Dedicated Message Segment initiation threshold | > 9000 | bytes | Rel-17 RRCReconfiguration or RRCResume DL DCCH message; encoded RRC message PDU exceeds maximum PDCP SDU size | — |
| `Q-008_C2` | `entailed` | The maximum supported size of a PDCP SDU is 9000 bytes. | PDCP SDU | maximum supported size | 9000 | bytes | — | — |
| `Q-008_C3` | `entailed` | DL DCCH message segmentation in Rel-17 is only applicable to RRCReconfiguration and RRCResume messages. | DL DCCH message segmentation | applicable RRC messages | RRCReconfiguration and RRCResume | — | Rel-17 | — |

### Q-009 — `insufficient_evidence` (TS 38.213; Rel-17; clause(s) `4.2`)

- **Split:** `dev` | **Source Group:** `ts38.213_cl4.2` | **Secondary Tags:** `cross_spec_external_reference`
- **Sufficiency / Expected Behavior:** `insufficient` -> `abstain` | **Version Diff:** `False` | **Status:** `verified` (`verified_by: pragyan`)
- **Question:** In 3GPP TS 38.213 Release 17 clause 4.2, what is the exact default numerical value of the timing advance offset determined by the UE when n-TimingAdvanceOffset is not provided?
- **Expected Answer:** Insufficient evidence in the indexed corpus: TS 38.213 clause 4.2 delegates the default timing advance offset value to TS 38.133, which is not included in the corpus.
- **Verified Quote:** `If the UE is not provided n-TimingAdvanceOffset for a serving cell, the UE determines a default value  of the timing advance offset for the serving cell as described in [10, TS 38.133].`
- **Verification Checklist:** `[x] Confirmed against original 3GPP TS 38.213 (Rel-17) clause(s) 4.2`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-009` — `TS 38.213` (`Rel-17`), Clause `4.2`, Chunk `53ef848f-04eb-5f1b-95ce-de414c2f0066`:

  > A UE can be provided a value of a timing advance offset for a serving cell by n-TimingAdvanceOffset for the serving cell. If the UE is not provided n-TimingAdvanceOffset for a serving cell, the UE determines a default value of the timing advance offset for the serving cell as described in [10, TS 38.133].

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-009_C1` | `entailed` | If n-TimingAdvanceOffset is not provided for a serving cell, the UE determines the default timing advance offset value as described in TS 38.133. | UE | default timing advance offset | — | — | n-TimingAdvanceOffset not provided for a serving cell | — |

### Q-010 — `conditional_requirement` (TS 38.331; Rel-17, Rel-18; clause(s) `5.4.3.3`)

- **Split:** `dev` | **Source Group:** `ts38.331_cl5.4.3.3` | **Secondary Tags:** `release_version_sensitive`, `missing_release_qualifier`
- **Sufficiency / Expected Behavior:** `ambiguous` -> `answer` | **Version Diff:** `True` | **Status:** `verified` (`verified_by: pragyan`)
- **Question:** In 3GPP TS 38.331 clause 5.4.3.3, upon reception of MobilityFromNRCommand while timer T316 is running, does the UE unconditionally clear the information included in VarRLF-Report?
- **Expected Answer:** The answer depends on the specification release. In Rel-17, upon reception of MobilityFromNRCommand while T316 is running, the UE shall clear the information included in VarRLF-Report, if any. In Rel-18, under the same circumstances, if the UE supports RLF-Report for fast MCG recovery, it shall set elapsedTimeT316 and pSCellId in VarRLF-Report. Otherwise, it shall clear the information included in VarRLF-Report, if any.
- **Verified Quote:** `if the UE supports RLF-Report for fast MCG recovery procedure as specified in 38.306 [26]:`
- **Verification Checklist:** `[x] Confirmed against original 3GPP TS 38.331 (Rel-17, Rel-18) clause(s) 5.4.3.3`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-010_R17` — `TS 38.331` (`Rel-17`), Clause `5.4.3.3`, Chunk `c687b45d-6415-51c5-a569-8a47e27b2ce3`:

  > The UE shall:
  > 1> stop timer T310, if running;
  > 1> stop timer T312, if running;
  > 1> if T316 is running:
  > 2> stop timer T316;
  > 2> clear the information included in VarRLF-Report, if any;

- `EV-010_R18` — `TS 38.331` (`Rel-18`), Clause `5.4.3.3`, Chunk `eb5484ea-3661-5642-b8c6-d1f0ef67c57c`:

  > The UE shall:
  > 1> stop timer T310, if running;
  > 1> stop timer T312, if running;
  > 1> if T316 is running:
  > 2> stop timer T316;
  > 2> if the UE supports RLF-Report for fast MCG recovery procedure as specified in 38.306 [26]:
  > 3> set the elapsedTimeT316 in the VarRLF-Report to the value of the elapsed time of the timer T316;
  > 3> set the pSCellId in the VarRLF-Report to the global cell identity of the PSCell, if available, otherwise to the physical cell identity and carrier frequency of the PSCell;
  > 2> else:
  > 3> clear the information included in VarRLF-Report, if any;

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-010_C1` | `entailed` | In Rel-17 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception, the UE shall clear the information included in VarRLF-Report, if any, unconditionally. | UE | VarRLF-Report | — | — | T316 running upon MobilityFromNRCommand reception (Rel-17) | shall |
| `Q-010_C2` | `entailed` | In Rel-18 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception and the UE supports RLF-Report for fast MCG recovery, the UE shall set elapsedTimeT316 and pSCellId in VarRLF-Report rather than executing the clearing branch. | UE | VarRLF-Report (elapsedTimeT316, pSCellId) | — | — | T316 running upon MobilityFromNRCommand reception and UE supports RLF-Report for fast MCG recovery (Rel-18) | shall |
| `Q-010_C3` | `entailed` | In Rel-18 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception and RLF-Report for fast MCG recovery is not supported by the UE, the UE shall clear the information included in VarRLF-Report, if any. | UE | VarRLF-Report | — | — | T316 running upon MobilityFromNRCommand reception and UE does not support RLF-Report for fast MCG recovery (Rel-18) | shall |

### Q-011 — `direct_factual` (TS 38.213; Rel-17; clause(s) `4.1`)

- **Split:** `calibration` | **Source Group:** `ts38.213_cl4.1` | **Secondary Tags:** `entity`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Question:** According to 3GPP TS 38.213 Release 17 clause 4.1, which synchronization signals does a UE receive during cell search, and which signals and channel in consecutive symbols form an SS/PBCH block?
- **Expected Answer:** During cell search, the UE receives the primary synchronization signal (PSS) and secondary synchronization signal (SSS) as defined in TS 38.211. The UE assumes that reception occasions of PBCH, PSS, and SSS are in consecutive symbols and form an SS/PBCH block.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.213 (Rel-17) clause(s) 4.1`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-011` — `TS 38.213` (`Rel-17`), Clause `4.1`, Chunk `1bfcee40-cb20-56aa-8702-78e83980fc4f`:

  > Cell search is the procedure for a UE to acquire time and frequency synchronization with a cell and to detect the physical layer Cell ID of the cell.
  > A UE receives the following synchronization signals (SS) in order to perform cell search: the primary synchronization signal (PSS) and secondary synchronization signal (SSS) as defined in [4, TS 38.211].
  > A UE assumes that reception occasions of a physical broadcast channel (PBCH), PSS, and SSS are in consecutive symbols, as defined in [4, TS 38.211], and form a SS/PBCH block. The UE assumes that SSS, PBCH DM-RS, and PBCH data have same EPRE. The UE may assume that the ratio of PSS EPRE to SSS EPRE in a SS/PBCH block is either 0 dB or 3 dB. If the UE has not been provided dedicated higher layer parameters, the UE may assume that the ratio of PDCCH DMRS EPRE to SSS EPRE is within -8 dB and 8 dB when the UE monitors PDCCHs for a DCI format 1_0 with CRC scrambled by SI-RNTI, P-RNTI, or RA-RNTI, or for a DCI format 2_7, or for a DCI format 4_0.
  > For a half frame with SS/PBCH blocks, the first symbol indexes for candidate SS/PBCH blocks are determined according to the SCS of SS/PBCH blocks as follows, where index 0 corresponds to the first symbol of the first slot in a half-frame.
  > -	Case A - 15 kHz SCS: the first symbols of the candidate SS/PBCH blocks have indexes of .
  > -	For operation without shared spectrum channel access:
  > -	For carrier frequencies smaller than or equal to 3 GHz, .
  > -	For carrier frequencies within FR1 larger than 3 GHz, .
  > -	For operation with shared spectrum channel access, as described in [15, TS 37.213], .

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-011_C1` | `entailed` | A UE receives PSS and SSS (as defined in TS 38.211) to perform cell search. | UE | synchronization signals | PSS and SSS | — | cell search | — |
| `Q-011_C2` | `entailed` | A UE assumes that reception occasions of PBCH, PSS, and SSS are in consecutive symbols and form an SS/PBCH block. | UE | SS/PBCH block composition | PBCH, PSS, and SSS in consecutive symbols | — | cell search | assumes |

### Q-012 — `numeric_parameter` (TS 38.321; Rel-17; clause(s) `6.2.1`)

- **Split:** `calibration` | **Source Group:** `ts38.321_cl6.2.1` | **Secondary Tags:** `conditional`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Question:** In 3GPP TS 38.321 Release 17 clause 6.2.1, what is the bit size of the LCID field in a MAC subheader, how many additional eLCID octets follow when LCID is 34 versus 33, and what are the possible sizes of the eLCID field?
- **Expected Answer:** In a MAC subheader, the LCID field is 6 bits. If LCID is set to 34, 1 additional octet containing the eLCID field follows; if LCID is set to 33, 2 additional octets containing the eLCID field follow. The eLCID field size is either 8 bits or 16 bits.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.321 (Rel-17) clause(s) 6.2.1`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-012` — `TS 38.321` (`Rel-17`), Clause `6.2.1`, Chunk `22ad8d3c-d91d-5230-b0d9-2c6bd4ee8589`:

  > [6.2 Formats and parameters]
  > 
  > The MAC subheader consists of the following fields:
  > -	LCID: The Logical Channel ID field identifies the logical channel instance of the corresponding MAC SDU or the type of the corresponding MAC CE or padding as described in Tables 6.2.1-1, 6.2.1-1c and 6.2.1-2 for the DL-SCH and UL-SCH respectively. There is one LCID field per MAC subheader. The size of the LCID field is 6 bits. If the LCID field is set to 34, one additional octet is present in the MAC subheader containing the eLCID field and follow the octet containing LCID field. If the LCID field is set to 33, two additional octets are present in the MAC subheader containing the eLCID field and these two additional octets follow the octet containing LCID field;
  > NOTE 1:	For MBS broadcast, a logical channel is identified based on G-RNTI and LCID if the same LCID is allocated for logical channels corresponding to different G-RNTIs.
  > -	eLCID: The extended Logical Channel ID field identifies the logical channel instance of the corresponding MAC SDU or the type of the corresponding MAC CE as described in tables 6.2.1-1a, 6.2.1-1b, 6.2.1-2a and 6.2.1-2b for the DL-SCH and UL-SCH respectively. The size of the eLCID field is either 8 bits or 16 bits.
  > NOTE 2:	The extended Logical Channel ID space using two-octet eLCID and the relevant MAC subheader format is used, only when configured, on the NR backhaul links between IAB nodes or between IAB node and IAB Donor, or for multicast MTCHs.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-012_C1` | `entailed` | The size of the LCID field in a MAC subheader is 6 bits. | MAC subheader | LCID field size | 6 | bits | — | — |
| `Q-012_C2` | `entailed` | If the LCID field is set to 34, 1 additional octet containing the eLCID field is present following the LCID octet. | MAC subheader | additional eLCID octets | 1 | octet | LCID field is set to 34 | — |
| `Q-012_C3` | `entailed` | If the LCID field is set to 33, 2 additional octets containing the eLCID field are present following the LCID octet. | MAC subheader | additional eLCID octets | 2 | octets | LCID field is set to 33 | — |
| `Q-012_C4` | `entailed` | The size of the eLCID field is either 8 bits or 16 bits. | MAC subheader | eLCID field size | 8 or 16 | bits | — | — |

### Q-013 — `numeric_parameter` (TS 38.331; Rel-17; clause(s) `5.3.8.3`)

- **Split:** `calibration` | **Source Group:** `ts38.331_cl5.3.8.3` | **Secondary Tags:** `normative`, `conditional`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Question:** In 3GPP TS 38.331 Release 17 clause 5.3.8.3, how long shall the UE delay the subsequent RRCRelease reception actions, and what optional condition allows acting earlier?
- **Expected Answer:** The UE shall delay the subsequent clause 5.3.8.3 actions by 60 ms from the moment the RRCRelease message was received, or optionally when lower layers indicate that receipt of the RRCRelease message has been successfully acknowledged, whichever is earlier.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.331 (Rel-17) clause(s) 5.3.8.3`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-013` — `TS 38.331` (`Rel-17`), Clause `5.3.8.3`, Chunk `faa7aac5-f737-594f-b796-5edbefb2b65a`:

  > The UE shall:
  > 1>	delay the following actions defined in this clause 60 ms from the moment the RRCRelease message was received or optionally when lower layers indicate that the receipt of the RRCRelease message has been successfully acknowledged, whichever is earlier;
  > NOTE 0:	When the RRCRelease message is received on a HARQ process with disabled HARQ feedback, and when STATUS reporting, as defined in TS 38.322 [4], has not been triggered for a logical channel associated with the SRB1, the lower layers can be considered to have indicated that the receipt of the RRCRelease message has been successfully acknowledged.
  > 1>	stop timer T380, if running;
  > 1>	stop timer T320, if running;
  > 1>	if timer T316 is running;
  > 2>	stop timer T316;
  > 2>	clear the information included in VarRLF-Report, if any;
  > 1>	stop timer T350, if running;
  > 1>	stop timer T346g, if running;
  > 1>	if the AS security is not activated:
  > 2>	ignore any field included in RRCRelease message except waitTime;
  > 2>	perform the actions upon going to RRC_IDLE as specified in 5.3.11 with the release cause 'other' upon which the procedure ends;
  > 1>	if the RRCRelease message includes redirectedCarrierInfo indicating redirection to eutra:
  > 2>	if cnType is included:
  > 3>	after the cell selection, indicate the available CN Type(s) and the received cnType to upper layers;
  > NOTE 1:	Handling the case if the E-UTRA cell selected after the redirection does not support the core network type specified by the cnType, is up to UE implementation.
  > 2>	if voiceFallbackIndication is included:

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-013_C1` | `entailed` | The UE shall delay the actions defined in clause 5.3.8.3 by 60 ms from RRCRelease reception, or optionally until lower layers indicate successful acknowledgement, whichever is earlier. | UE | RRCRelease action delay | 60 | ms | from RRCRelease reception or earlier lower-layer acknowledgement | shall |

### Q-014 — `entity_relationship` (TS 38.321; Rel-17; clause(s) `5.4.3.1.3`)

- **Split:** `calibration` | **Source Group:** `ts38.321_cl5.4.3.1.3` | **Secondary Tags:** `normative`, `conditional`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Question:** In 3GPP TS 38.321 Release 17 clause 5.4.3.1.3, during a DAPS handover prior to successful completion of the target Random Access procedure, how do the logical channel selection rules differ between the target MAC entity and the source MAC entity?
- **Expected Answer:** Before successful completion of the Random Access procedure initiated for DAPS handover, the target MAC entity shall not select logical channel(s) corresponding to non-DAPS DRB(s) for the RAR UL grant or MSGA payload UL grant, whereas the source MAC entity shall select only logical channel(s) corresponding to DAPS DRB(s) during DAPS handover.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.321 (Rel-17) clause(s) 5.4.3.1.3`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-014` — `TS 38.321` (`Rel-17`), Clause `5.4.3.1.3`, Chunk `ff7f52bb-4077-5bf5-a682-b9531ea8f3f3`:

  > Before the successful completion of the Random Access procedure initiated for DAPS handover, the target MAC entity shall not select the logical channel(s) corresponding to non-DAPS DRB(s) for the uplink grant received in a Random Access Response or the uplink grant for the transmission of the MSGA payload. The source MAC entity shall select only the logical channel(s) corresponding to DAPS DRB(s) during DAPS handover.
  > The MAC entity shall, when a new transmission is performed:
  > 1>	allocate resources to the logical channels as follows:
  > 2>	logical channels selected in clause 5.4.3.1.2 for the UL grant with Bj > 0 are allocated resources in a decreasing priority order. If the PBR of a logical channel is set to infinity, the MAC entity shall allocate resources for all the data that is available for transmission on the logical channel before meeting the PBR of the lower priority logical channel(s);
  > 2>	decrement Bj by the total size of MAC SDUs served to logical channel j above;
  > 2>	if any resources remain, all the logical channels selected in clause 5.4.3.1.2 are served in a strict decreasing priority order (regardless of the value of Bj) until either the data for that logical channel or the UL grant is exhausted, whichever comes first. Logical channels configured with equal priority should be served equally.
  > NOTE 1:	The value of Bj can be negative.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-014_C1` | `entailed` | Before successful completion of the Random Access procedure initiated for DAPS handover, the target MAC entity shall not select logical channels corresponding to non-DAPS DRBs for a RAR UL grant or MSGA payload UL grant. | target MAC entity | logical channel selection (non-DAPS DRBs) | — | — | before successful completion of RA for DAPS handover | shall not |
| `Q-014_C2` | `entailed` | During DAPS handover, the source MAC entity shall select only logical channels corresponding to DAPS DRBs. | source MAC entity | logical channel selection (DAPS DRBs only) | — | — | during DAPS handover | shall |

### Q-015 — `conditional_requirement` (TS 38.322; Rel-17; clause(s) `5.3.4`)

- **Split:** `calibration` | **Source Group:** `ts38.322_cl5.3.4` | **Secondary Tags:** `normative`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Question:** According to 3GPP TS 38.322 Release 17 clause 5.3.4, once STATUS reporting has been triggered at the receiving side of an AM RLC entity, how does the running state of t-StatusProhibit determine STATUS PDU construction and submission?
- **Expected Answer:** If t-StatusProhibit is not running, the receiving AM RLC entity shall construct a STATUS PDU and submit it to lower layer at the first transmission opportunity indicated by lower layer. If t-StatusProhibit is running, it shall wait until the first transmission opportunity after t-StatusProhibit expires and construct a single STATUS PDU (even if triggered several times while running) and submit it to lower layer.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.322 (Rel-17) clause(s) 5.3.4`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-015` — `TS 38.322` (`Rel-17`), Clause `5.3.4`, Chunk `1075e497-376e-5ba3-8b9d-553c64ea8347`:

  > An AM RLC entity sends STATUS PDUs to its peer AM RLC entity in order to provide positive and/or negative acknowledgements of RLC SDUs (or portions of them).
  > Triggers to initiate STATUS reporting include:
  > -	Polling from its peer AM RLC entity:
  > -	When an AMD PDU with SN = x and the P field set to "1" is received from lower layer, the receiving side of an AM RLC entity shall:
  > -	if the AMD PDU is to be discarded as specified in clause 5.2.3.2.2; or
  > -	if x < RX_Highest_Status or x >= RX_Next + AM_Window_Size:
  > -	trigger a STATUS report.
  > -	else:
  > -	delay triggering the STATUS report until x < RX_Highest_Status or x >= RX_Next + AM_Window_Size.
  > NOTE 1:	This ensures that the RLC Status report is transmitted after HARQ reordering.
  > -	Detection of reception failure of an AMD PDU
  > -	The receiving side of an AM RLC entity shall trigger a STATUS report when t-Reassembly expires.
  > NOTE 2:	The expiry of t-Reassembly triggers both RX_Highest_Status to be updated and a STATUS report to be triggered, but the STATUS report shall be triggered after RX_Highest_Status is updated.
  > When STATUS reporting has been triggered, the receiving side of an AM RLC entity shall:
  > -	if t-StatusProhibit is not running:
  > -	at the first transmission opportunity indicated by lower layer, construct a STATUS PDU and submit it to lower layer.
  > -	else:
  > -	at the first transmission opportunity indicated by lower layer after t-StatusProhibit expires, construct a single STATUS PDU even if status reporting was triggered several times while t-StatusProhibit was running and submit it to lower layer.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-015_C1` | `entailed` | When STATUS reporting is triggered and t-StatusProhibit is not running, the receiving AM RLC entity shall construct a STATUS PDU and submit it to lower layer at the first transmission opportunity indicated by lower layer. | receiving side of AM RLC entity | STATUS PDU submission | — | — | STATUS reporting triggered and t-StatusProhibit not running | shall |
| `Q-015_C2` | `entailed` | When STATUS reporting is triggered and t-StatusProhibit is running, the receiving AM RLC entity shall construct a single STATUS PDU at the first lower-layer transmission opportunity after t-StatusProhibit expires, even if triggered multiple times while running. | receiving side of AM RLC entity | STATUS PDU construction count | 1 | PDU | STATUS reporting triggered while t-StatusProhibit running | shall |

### Q-016 — `normative_modality` (TS 38.211; Rel-17; clause(s) `4.4.5`)

- **Split:** `calibration` | **Source Group:** `ts38.211_cl4.4.5` | **Secondary Tags:** `entity`, `conditional`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Question:** In 3GPP TS 38.211 Release 17 clause 4.4.5, how does the normative modality for UE operation outside an active bandwidth part differ between downlink receptions (PDSCH, PDCCH, CSI-RS) and uplink transmissions (PUSCH, PUCCH, SRS)?
- **Expected Answer:** For downlink, the UE 'is not expected to' receive PDSCH, PDCCH, or CSI-RS (except for RRM) outside an active bandwidth part. For uplink, the UE 'shall not' transmit PUSCH or PUCCH outside an active bandwidth part, and for an active cell 'shall not' transmit SRS outside an active bandwidth part.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.211 (Rel-17) clause(s) 4.4.5`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-016` — `TS 38.211` (`Rel-17`), Clause `4.4.5`, Chunk `7b5bc4a1-39ce-5f0d-a2d3-049be4ada77f`:

  > A bandwidth part is a subset of contiguous common resource blocks defined in clause 4.4.4.3 for a given numerology  in bandwidth part  on a given carrier. The starting position  and the number of resource blocks  in a bandwidth part shall fulfil  and , respectively. Configuration of a bandwidth part is described in clause 12 of [5, TS 38.213].
  > A UE can be configured with up to four bandwidth parts in the downlink with a single downlink bandwidth part being active at a given time. The UE is not expected to receive PDSCH, PDCCH, or CSI-RS (except for RRM) outside an active bandwidth part.
  > A UE can be configured with up to four bandwidth parts in the uplink with a single uplink bandwidth part being active at a given time. If a UE is configured with a supplementary uplink, the UE can in addition be configured with up to four bandwidth parts in the supplementary uplink with a single supplementary uplink bandwidth part being active at a given time. The UE shall not transmit PUSCH or PUCCH outside an active bandwidth part. For an active cell, the UE shall not transmit SRS outside an active bandwidth part.
  > Unless otherwise noted, the description in this specification applies to each of the bandwidth parts. When there is no risk of confusion, the index  may be dropped from , , , and .

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-016_C1` | `entailed` | The UE is not expected to receive PDSCH, PDCCH, or CSI-RS (except for RRM) outside an active bandwidth part. | UE | PDSCH, PDCCH, or CSI-RS reception (except RRM) | — | — | outside an active bandwidth part | is not expected to |
| `Q-016_C2` | `entailed` | The UE shall not transmit PUSCH or PUCCH outside an active bandwidth part, and for an active cell shall not transmit SRS outside an active bandwidth part. | UE | PUSCH, PUCCH, and SRS transmission | — | — | outside an active bandwidth part (SRS on an active cell) | shall not |

### Q-017 — `multi_clause_reasoning` (TS 38.322; Rel-17; clause(s) `6.2.3.3, 7.2`)

- **Split:** `calibration` | **Source Group:** `ts38.322_cl6.2.3.3_cl7.2` | **Secondary Tags:** `numeric_parameter`, `entity`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Question:** Combining 3GPP TS 38.322 Release 17 clauses 6.2.3.3 and 7.2, what configurable Sequence Number (SN) bit lengths are specified for an AMD PDU versus a UMD PDU, and what are the corresponding AM_Window_Size and UM_Window_Size constants?
- **Expected Answer:** An AMD PDU has a configurable SN length of 12 bits (giving AM_Window_Size = 2048) or 18 bits (giving AM_Window_Size = 131072). A UMD PDU has a configurable SN length of 6 bits (giving UM_Window_Size = 32) or 12 bits (giving UM_Window_Size = 2048).
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.322 (Rel-17) clause(s) 6.2.3.3, 7.2`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-017_A` — `TS 38.322` (`Rel-17`), Clause `6.2.3.3`, Chunk `2df8607c-157b-5cce-a14c-c9a9dfa0bdfc`:

  > Length: 12 bits or 18 bits (configurable) for AMD PDU. 6 bits or 12 bits (configurable) for UMD PDU.
  > The SN field indicates the sequence number of the corresponding RLC SDU. For RLC AM, the sequence number is incremented by one for every RLC SDU. For RLC UM, the sequence number is incremented by one for every segmented RLC SDU.

- `EV-017_B` — `TS 38.322` (`Rel-17`), Clause `7.2`, Chunk `b3fb4d66-b44e-556d-b12a-cf8b3584ec66`:

  > a) AM_Window_Size
  > This constant is used by both the transmitting side and the receiving side of each AM RLC entity. AM_Window_Size = 2048 when a 12 bit SN is used, AM_Window_Size = 131072 when an 18 bit SN is used.
  > b) UM_Window_Size
  > This constant is used by the receiving UM RLC entity to define SNs of those UMD SDUs that can be received without causing an advancement of the receiving window. UM_Window_Size = 32 when a 6 bit SN is configured, UM_Window_Size = 2048 when a 12 bit SN is configured.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-017_C1` | `entailed` | For an AMD PDU, the configurable SN length is 12 bits or 18 bits, with AM_Window_Size equal to 2048 for a 12-bit SN and 131072 for an 18-bit SN. | AM RLC entity (AMD PDU) | SN length / AM_Window_Size | 12 -> 2048; 18 -> 131072 | bits | configurable AM SN size | — |
| `Q-017_C2` | `entailed` | For a UMD PDU, the configurable SN length is 6 bits or 12 bits, with UM_Window_Size equal to 32 for a 6-bit SN and 2048 for a 12-bit SN. | UM RLC entity (UMD PDU) | SN length / UM_Window_Size | 6 -> 32; 12 -> 2048 | bits | configurable UM SN size | — |

### Q-018 — `insufficient_evidence` (TS 38.213; Rel-17; clause(s) `12`)

- **Split:** `calibration` | **Source Group:** `ts38.213_cl12` | **Secondary Tags:** `cross_spec_external_reference`
- **Sufficiency / Expected Behavior:** `insufficient` -> `abstain` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Question:** In 3GPP TS 38.213 Release 17 clause 12, what is the exact numerical delay (in slots or milliseconds) required by the UE for an active DL BWP or active UL BWP change?
- **Expected Answer:** Insufficient evidence in the indexed corpus: TS 38.213 clause 12 specifies slot-offset and PDCCH-to-BWP-change scheduling rules with reference to the delay required by the UE, but delegates the actual BWP change delay definition to TS 38.133, which is not in the corpus.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.213 (Rel-17) clause(s) 12`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-018` — `TS 38.213` (`Rel-17`), Clause `12`, Chunk `72e54f10-1704-5712-a186-12fee11b5781`:

  > A UE does not expect to detect a DCI format with a BWP indicator field that indicates an active DL BWP or an active UL BWP change with the corresponding time domain resource assignment field providing a slot offset value for a PDSCH reception or PUSCH transmission that is smaller than a delay required by the UE for an active DL BWP change or UL BWP change, respectively [10, TS 38.133].
  > If a UE detects a DCI format with a BWP indicator field that indicates an active DL BWP change for a cell, the UE is not required to receive or transmit in the cell during a time duration from the end of the third symbol of a slot where the UE receives the PDCCH that includes the DCI format in a scheduling cell until the beginning of a slot indicated by the slot offset value of the time domain resource assignment field in the DCI format or determined by the slot offset value corresponding to the first PDSCH of the more than one PDSCH scheduled by the DCI format for the cell.
  > If a UE detects a DCI format with SCell dormancy indication that indicates an active DL BWP change for an Scell in slot n of primary cell, the UE is not required to receive or transmit in the SCell during a time duration specified in [10, TS 38.133].

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-018_C1` | `not_stated` | TS 38.213 clause 12 references TS 38.133 for the delay required by the UE for an active DL BWP change or UL BWP change, rather than stating the numerical delay in TS 38.213. | UE | active DL/UL BWP change delay | — | — | referenced to external TS 38.133 | — |

### Q-019 — `conditional_requirement` (TS 38.331; Rel-17, Rel-18; clause(s) `4.2.2`)

- **Split:** `calibration` | **Source Group:** `ts38.331_cl4.2.2` | **Secondary Tags:** `release_version_sensitive`, `missing_release_qualifier`, `entity`
- **Sufficiency / Expected Behavior:** `ambiguous` -> `partial_answer` | **Version Diff:** `True` | **Status:** `draft_unverified`
- **Version Notes:** Legitimate Rel-17 -> Rel-18 addition: Rel-17 defines SRB0-SRB4 only; Rel-18 adds SRB5 for SN-configured application layer measurement reporting in NR-DC. Unqualified question is release-ambiguous (partial_answer representing clarify/compare under current DecisionType).
- **Question:** In 3GPP TS 38.331 clause 4.2.2, is SRB5 defined for application layer measurement report information, and who can configure it?
- **Expected Answer:** Ambiguous without a release qualifier due to Rel-17 -> Rel-18 specification evolution: TS 38.331 Rel-17 clause 4.2.2 defines only SRB0 through SRB4 (with SRB4 carrying application layer measurement report information). TS 38.331 Rel-18 introduces SRB5 for application layer measurement report information on DCCH, configurable only by the SN serving the SCG when the UE is in NR-DC after AS security activation.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.331 (Rel-17, Rel-18) clause(s) 4.2.2`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-019_R17` — `TS 38.331` (`Rel-17`), Clause `4.2.2`, Chunk `ed4eebd4-f215-5592-84a7-fe07034723bd`:

  > "Signalling Radio Bearers" (SRBs) are defined as Radio Bearers (RBs) that are used only for the transmission of RRC and NAS messages. More specifically, the following SRBs are defined:
  > -	SRB0 is for RRC messages using the CCCH logical channel (except SRB0 of L2 U2N Remote UE);
  > -	SRB1 is for RRC messages (which may include a piggybacked NAS message) as well as for NAS messages prior to the establishment of SRB2, all using DCCH logical channel (except SRB1 of L2 U2N Remote UE);
  > -	SRB2 is for NAS messages and for RRC messages which include logged measurement information, all using DCCH logical channel (except SRB2 of L2 U2N Remote UE). SRB2 has a lower priority than SRB1 and may be configured by the network after AS security activation;
  > -	SRB3 is for specific RRC messages when UE is in (NG)EN-DC or NR-DC, all using DCCH logical channel;
  > -	SRB4 is for RRC messages which include application layer measurement report information, all using DCCH logical channel. SRB4 has a lower priority than SRB1 and can only be configured by the network after AS security activation.
  > In downlink, piggybacking of NAS messages is used only for one dependant (i.e. with joint success/failure) procedure: bearer establishment/modification/release. In uplink piggybacking of NAS message is used only for transferring the initial NAS message during connection setup and connection resume.
  > NOTE 1:	The NAS messages transferred via SRB2 are also contained in RRC messages, which however do not include any RRC protocol control information.

- `EV-019_R18` — `TS 38.331` (`Rel-18`), Clause `4.2.2`, Chunk `97d116dc-8760-5e5c-8823-2b0453b503f7`:

  > "Signalling Radio Bearers" (SRBs) are defined as Radio Bearers (RBs) that are used only for the transmission of RRC and NAS messages. More specifically, the following SRBs are defined:
  > -	SRB0 is for RRC messages using the CCCH logical channel (except SRB0 of L2 U2N Remote UE);
  > -	SRB1 is for RRC messages (which may include a piggybacked NAS message) as well as for NAS messages prior to the establishment of SRB2, all using DCCH logical channel (except SRB1 of L2 U2N Remote UE);
  > -	SRB2 is for NAS messages and for RRC messages which include logged measurement information, all using DCCH logical channel (except SRB2 of L2 U2N Remote UE). SRB2 has a lower priority than SRB1 and may be configured by the network after AS security activation;
  > -	SRB3 is for specific RRC messages when UE is in (NG)EN-DC or NR-DC, all using DCCH logical channel;
  > -	SRB4 is for RRC messages which include application layer measurement report information, all using DCCH logical channel. SRB4 has a lower priority than SRB1 and can only be configured by the network after AS security activation.
  > -	SRB5 is for RRC messages which include application layer measurement report information, all using DCCH logical channel. SRB5 has a lower priority than SRB1 and SRB3 and can only be configured by the SN serving the SCG when the UE is in NR-DC, after AS security activation.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-019_C1` | `entailed` | In Rel-17 TS 38.331 clause 4.2.2, only SRB0 through SRB4 are defined, and SRB4 (configured by the network after AS security activation) carries application layer measurement report information. | SRB4 | defined SRBs (Rel-17) | SRB0-SRB4 | — | Rel-17 | can only |
| `Q-019_C2` | `entailed` | In Rel-18 TS 38.331 clause 4.2.2, SRB5 is additionally defined for RRC messages including application layer measurement report information using the DCCH logical channel. | SRB5 | purpose and logical channel | DCCH / application layer measurement report | — | Rel-18 | — |
| `Q-019_C3` | `entailed` | In Rel-18 TS 38.331 clause 4.2.2, SRB5 has lower priority than SRB1 and SRB3 and can only be configured by the SN serving the SCG when the UE is in NR-DC after AS security activation. | SN serving the SCG | SRB5 configuration | — | — | UE in NR-DC after AS security activation (Rel-18) | can only |

### Q-020 — `numeric_parameter` (TS 38.214; Rel-17; clause(s) `5.1`)

- **Split:** `calibration` | **Source Group:** `ts38.214_cl5.1` | **Secondary Tags:** `conditional`, `normative`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Question:** In 3GPP TS 38.214 Release 17 clause 5.1, what are the maximum supported numbers of downlink HARQ processes per cell (baseline and capability-dependent), and what default number may the UE assume when no configuration is provided?
- **Expected Answer:** For downlink, a UE supports a maximum of 16 HARQ processes per cell, or subject to UE capability (TS 38.306) a maximum of 32 HARQ processes per cell. When no configuration is provided by nrofHARQ-ProcessesForPDSCH or nrofHARQ-ProcessesForPDSCH-v1700, the UE may assume a default number of 8 downlink HARQ processes.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.214 (Rel-17) clause(s) 5.1`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-020` — `TS 38.214` (`Rel-17`), Clause `5.1`, Chunk `81031199-9492-5307-84e5-6b6cc77fd9f9`:

  > [5 Physical downlink shared channel related procedures]
  > 
  > For downlink, a maximum of 16 HARQ processes per cell are supported by the UE, or subject to UE capability, a maximum of 32 HARQ processes per cell as defined in [13, TS 38.306]. The number of processes the UE may assume will at most be used for the downlink is configured to the UE for each cell separately by higher layer parameter nrofHARQ-ProcessesForPDSCH or nrofHARQ-ProcessesForPDSCH-v1700, and when no configuration is provided the UE may assume a default number of 8 processes.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-020_C1` | `entailed` | For downlink, a UE supports a maximum of 16 HARQ processes per cell, or subject to UE capability (TS 38.306) a maximum of 32 HARQ processes per cell. | UE | maximum downlink HARQ processes per cell | 16 (or 32 with UE capability) | HARQ processes | downlink per cell | — |
| `Q-020_C2` | `entailed` | When no higher-layer configuration (nrofHARQ-ProcessesForPDSCH or nrofHARQ-ProcessesForPDSCH-v1700) is provided, the UE may assume a default number of 8 downlink HARQ processes. | UE | default downlink HARQ processes | 8 | HARQ processes | no configuration provided | may |

### Q-031 — `direct_factual` (TS 38.211; Rel-18; clause(s) `8.4.1.6.1`)

- **Split:** `calibration` | **Source Group:** `ts38.211_cl8.4.1.6.1` | **Secondary Tags:** `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Version Notes:** Rel-18-only clause (absent in Rel-17); question explicitly specifies Release 18.
- **Question:** In 3GPP TS 38.211 Release 18 clause 8.4.1.6.1, how is an SL PRS resource defined?
- **Expected Answer:** An SL PRS resource refers to a time-frequency resource within a slot used for SL PRS transmission.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.211 (Rel-18) clause(s) 8.4.1.6.1`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-031` — `TS 38.211` (`Rel-18`), Clause `8.4.1.6.1`, Chunk `20209ba8-576f-5c3c-9203-5b3c5bd7fa75`:

  > [8.4.1.6 Positioning reference signals]
  > 
  > 
  > A SL PRS resource refers to a time-frequency resource within a slot, used for SL PRS transmission.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-031_C1` | `entailed` | An SL PRS resource is a time-frequency resource within a slot used for SL PRS transmission. | SL PRS resource | definition | time-frequency resource within a slot | slot | for SL PRS transmission | — |

### Q-032 — `direct_factual` (TS 38.212; Rel-18; clause(s) `7.3.1.3.9`)

- **Split:** `calibration` | **Source Group:** `ts38.212_cl7.3.1.3.9` | **Secondary Tags:** `numeric_parameter`, `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Version Notes:** Rel-18-only DCI format for Network Controlled Repeaters.
- **Question:** In 3GPP TS 38.212 Release 18 clause 7.3.1.3.9, what is DCI format 2_8 used for, which RNTI scrambles its CRC, and what is its maximum bit size?
- **Expected Answer:** DCI format 2_8 is used for notifying aperiodic beam indication and associated time resources, with its CRC scrambled by NCR-RNTI and a DCI format size up to 128 bits (carrying N one-to-one mapped beam indexes and time resource indications).
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.212 (Rel-18) clause(s) 7.3.1.3.9`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-032` — `TS 38.212` (`Rel-18`), Clause `7.3.1.3.9`, Chunk `5f719ded-ce0c-5988-97d8-942ce6b34cc3`:

  > DCI format 2_8 is used for notifying the aperiodic beam indication and associated time resources
  > The following information is transmitted by means of the DCI format 2_8 with CRC scrambled by NCR-RNTI:
  > -	Beam index 1, Beam index 2, …, Beam index N
  > The bitwidth of each beam index field is determined by the higher layer parameter aperiodicBeamFieldWidth.
  > -	Time resource indication 1, Time resource indication 2, …, Time resource indication N
  > The bitwidth of each time resource indication field is determined by max, where  is the number of time domain resources configured by aperiodicFwdConfig. The bit field indexes of a time resource indication field are mapped to the time domain resources configured by aperiodicFwdConfig according to an ascending order of a resource identity configured by aperiodicFwdTimeRsrcId, with the bit field index 0 mapped to the time resource with the smallest resource identity.
  > The N beam indexes are sequentially associated with the N time resource indications with one to one mapping.  N is configured by the higher layer parameter numberOfFields. The size of DCI format 2_8 is up to 128 bits.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-032_C1` | `entailed` | DCI format 2_8 is used for notifying aperiodic beam indication and associated time resources, transmitted with CRC scrambled by NCR-RNTI. | DCI format 2_8 | purpose and scrambling RNTI | NCR-RNTI | — | aperiodic beam indication and associated time resources | — |
| `Q-032_C2` | `entailed` | The N beam indexes in DCI format 2_8 are sequentially associated with the N time resource indications with one-to-one mapping, and the size of DCI format 2_8 is up to 128 bits. | DCI format 2_8 | maximum size | up to 128 | bits | N one-to-one mapped beam indexes and time resource indications | — |

### Q-033 — `entity_relationship` (TS 38.213; Rel-18; clause(s) `20`)

- **Split:** `calibration` | **Source Group:** `ts38.213_cl20` | **Secondary Tags:** `normative`, `conditional`, `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Version Notes:** Rel-18-only Network Controlled Repeater clause.
- **Question:** In 3GPP TS 38.213 Release 18 clause 20, what two entities make up an NCR, how do Clauses 4 through 13 apply to the NCR-MT, and what constraint applies to NCR-Fwd when the NCR-MT performs link recovery?
- **Expected Answer:** An NCR includes an NCR-MT entity and an NCR-Fwd entity. Unless otherwise noted, UE statements in Clauses 4 through 13 apply equally to the NCR-MT. NCR-Fwd transmits or receives only after the NCR-MT receives a beam indication on the control link, follows NCR-MT backhaul frame timing, and does not transmit or receive while the NCR-MT performs a link recovery procedure until it completes.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.213 (Rel-18) clause(s) 20`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-033` — `TS 38.213` (`Rel-18`), Clause `20`, Chunk `ce4d14fa-b1fa-5797-9efc-34f754c004c8`:

  > An NCR includes an NCR-MT entity and an NCR-Fwd entity [19, TS 38.300].
  > Throughout this specification, unless otherwise noted, statements using the term "UE" in Clauses 4 through 13 are equally applicable to the NCR-MT.
  > A procedure for the NCR-MT to perform cell search, system information acquisition, random access procedure, UCI reporting, or PDCCH monitoring is same as a corresponding one for a UE. A procedure for the NCR-MT to perform PDSCH reception, CSI-RS measurements and CSI determination, PUSCH transmission, or SRS transmission is same as a corresponding one for a UE as described in [6, TS 38.214].
  > The NCR-Fwd transmits or receives only after the NCR-MT receives on the control link an indication for one or more beams [20, TS 38.106] for the NCR-Fwd to use for transmissions or receptions over corresponding one or more time resources on the access link.
  > The timing for transmission and reception by the NCR-Fwd on the backhaul link follows the frame timing for transmission and reception, respectively, by the NCR-MT.
  > When the NCR-MT performs a link recovery procedure as described in Clause 6, the NCR-Fwd does not transmit or receive until the link recovery procedure is complete [11, TS 38.321].

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-033_C1` | `entailed` | An NCR includes an NCR-MT entity and an NCR-Fwd entity, and UE statements in Clauses 4 through 13 apply equally to the NCR-MT unless otherwise noted. | NCR (NCR-MT and NCR-Fwd) | entities and Clauses 4-13 applicability | NCR-MT = UE rules in Clauses 4-13 | — | unless otherwise noted | — |
| `Q-033_C2` | `entailed` | When the NCR-MT performs a link recovery procedure, the NCR-Fwd does not transmit or receive until the link recovery procedure is complete. | NCR-Fwd | transmission and reception | stopped | — | while NCR-MT performs a link recovery procedure | does not |

### Q-034 — `entity_relationship` (TS 38.321; Rel-18; clause(s) `5.18.31`)

- **Split:** `calibration` | **Source Group:** `ts38.321_cl5.18.31` | **Secondary Tags:** `normative`, `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Version Notes:** Rel-18-only MAC CE procedure for NCR backhaul beam indication.
- **Question:** In 3GPP TS 38.321 Release 18 clause 5.18.31, how do the gNB, NCR-MT, and NCR-Fwd interact when an NCR Downlink or Uplink Backhaul Link Beam Indication MAC CE is received?
- **Expected Answer:** The gNB uses the NCR Downlink and Uplink Backhaul Link Beam Indication MAC CEs to indicate to an NCR-node the beam for downlink and uplink backhaul transmission, respectively. Upon reception, the NCR-node shall indicate to NCR-Fwd to apply the configuration contained in the MAC CE as received by the NCR-MT.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.321 (Rel-18) clause(s) 5.18.31`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-034` — `TS 38.321` (`Rel-18`), Clause `5.18.31`, Chunk `837aedf4-2c16-5e37-b8e4-fc3901d5b872`:

  > NCR Downlink Backhaul Link Beam Indication MAC CE and NCR Uplink Backhaul Link Beam Indication MAC CE are used by a gNB to indicate to an NCR-node the beam to be used for the downlink and uplink backhaul transmission respectively between the gNB and the NCR-node.
  > Upon reception of an NCR Downlink Backhaul Link Beam Indication MAC CE, the NCR-node shall:
  > -	indicate to NCR-Fwd to apply the configuration contained in NCR Downlink Backhaul Link Beam Indication MAC CE as received by the NCR-MT.
  > Upon reception of an NCR Uplink Backhaul Link Beam Indication MAC CE, the NCR-node shall:
  > -	indicate to NCR-Fwd to apply the configuration contained in the NCR Uplink Backhaul Link Beam Indication MAC CE as received by the NCR-MT.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-034_C1` | `entailed` | A gNB uses NCR Downlink and Uplink Backhaul Link Beam Indication MAC CEs to indicate downlink and uplink backhaul beams between the gNB and an NCR-node. | gNB / NCR-node | backhaul beam indication MAC CEs | — | — | downlink and uplink backhaul transmission | — |
| `Q-034_C2` | `entailed` | Upon receiving an NCR Downlink or Uplink Backhaul Link Beam Indication MAC CE, the NCR-node shall indicate to NCR-Fwd to apply the configuration as received by the NCR-MT. | NCR-node / NCR-MT / NCR-Fwd | backhaul beam configuration application | — | — | upon reception of NCR DL/UL Backhaul Link Beam Indication MAC CE | shall |

### Q-035 — `conditional_requirement` (TS 38.321; Rel-18; clause(s) `5.18.34`)

- **Split:** `calibration` | **Source Group:** `ts38.321_cl5.18.34` | **Secondary Tags:** `normative`, `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Version Notes:** Rel-18-only PSI-based SDU discard MAC CE handling.
- **Question:** In 3GPP TS 38.321 Release 18 clause 5.18.34, what is the initial state of PSI-based SDU discard after upper-layer (re-)configuration or reconfiguration with sync, and when shall the MAC entity notify upper layers for each DRB configured with discardTimerForLowImportance?
- **Expected Answer:** PSI-based SDU discard is initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync. For each DRB configured with discardTimerForLowImportance, the MAC entity shall indicate activation to upper layers if a PSI-Based SDU Discard Activation/Deactivation MAC CE activates it for that DRB, and indicate deactivation to upper layers if a MAC CE deactivates it for that DRB.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.321 (Rel-18) clause(s) 5.18.34`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-035` — `TS 38.321` (`Rel-18`), Clause `5.18.34`, Chunk `a361085a-ac47-5192-89eb-5f0288f5b204`:

  > The network activates and deactivates PSI-based SDU discard by sending the PSI-Based SDU Discard Activation/Deactivation MAC CE described in clause 6.1.3.73. The PSI-based SDU discard is initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
  > The MAC entity shall for each DRB configured with discardTimerForLowImportance:
  > 1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received activating the PSI-based SDU discard for the DRB:
  > 2>	indicate the activation of the PSI-based SDU discard for the DRB to upper-layers.
  > 1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received deactivating the PSI-based SDU discard for the DRB:
  > 2>	indicate the deactivation of the PSI-based SDU discard for the DRB to upper-layers.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-035_C1` | `entailed` | PSI-based SDU discard is initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync. | PSI-based SDU discard | initial state | deactivated | — | upon (re-)configuration by upper layers and after reconfiguration with sync | — |
| `Q-035_C2` | `entailed` | For each DRB configured with discardTimerForLowImportance, the MAC entity shall indicate activation or deactivation of PSI-based SDU discard to upper layers when a corresponding PSI-Based SDU Discard Activation/Deactivation MAC CE is received. | MAC entity | PSI-based SDU discard upper-layer indication | — | — | DRB configured with discardTimerForLowImportance upon receiving activation/deactivation MAC CE | shall |

### Q-036 — `conditional_requirement` (TS 38.331; Rel-18; clause(s) `5.10.2.3`)

- **Split:** `calibration` | **Source Group:** `ts38.331_cl5.10.2.3` | **Secondary Tags:** `normative`, `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Version Notes:** Rel-18-only MBS multicast reception in RRC_INACTIVE.
- **Question:** According to 3GPP TS 38.331 Release 18 clause 5.10.2.3, when does a UE configured for MBS multicast reception in RRC_INACTIVE start acquiring MBSMulticastConfiguration from the change-notification slot versus at the next repetition period?
- **Expected Answer:** The UE shall start acquiring MBSMulticastConfiguration on multicast MCCH from the slot in which the multicast MCCH information change notification was received if triggered by that notification. It shall acquire MBSMulticastConfiguration at the next repetition period if it selects/reselects a new cell providing SIB24, if triggered by GroupPaging in 5.3.2.3, or if RRCRelease for RRC_INACTIVE multicast omits PTM configuration for at least one multicast session where the UE is not indicated to stop monitoring the G-RNTI.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.331 (Rel-18) clause(s) 5.10.2.3`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-036` — `TS 38.331` (`Rel-18`), Clause `5.10.2.3`, Chunk `84d972ee-b36e-5569-90c7-7703a5d4f3bd`:

  > A UE configured to receive an MBS multicast service in RRC_INACTIVE shall:
  > 1>	if the procedure is triggered by a multicast MCCH information change notification:
  > 2>	start acquiring the MBSMulticastConfiguration message on multicast MCCH in the concerned cell from the slot in which the change notification was received;
  > 1>	if the UE selects a new cell (i.e., different from the cell where the UE was configured to receive multicast in RRC_CONNECTED) providing SIB24 or reselects a cell providing SIB24; or
  > 1>	if the procedure is triggered by the reception of GroupPaging in the paging message in 5.3.2.3; or
  > 1>	if the UE receives RRCRelease configuring the UE to receive MBS multicast in RRC_INACTIVE which does not include PTM configuration for at least one multicast session for which the UE is not indicated to stop monitoring the G-RNTI:
  > 2>	acquire the MBSMulticastConfiguration message on multicast MCCH in the concerned cell at the next repetition period.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-036_C1` | `entailed` | If triggered by a multicast MCCH information change notification, the UE shall start acquiring MBSMulticastConfiguration in the concerned cell from the slot in which the change notification was received. | UE | MBSMulticastConfiguration acquisition timing | from change-notification slot | — | triggered by multicast MCCH information change notification | shall |
| `Q-036_C2` | `entailed` | If selecting/reselecting a new cell providing SIB24, triggered by GroupPaging, or receiving RRCRelease without PTM configuration for an active multicast session, the UE shall acquire MBSMulticastConfiguration at the next repetition period. | UE | MBSMulticastConfiguration acquisition timing | next repetition period | — | new cell with SIB24, GroupPaging, or RRCRelease missing PTM config | shall |

### Q-037 — `normative_modality` (TS 38.214; Rel-18; clause(s) `6.1.5`)

- **Split:** `calibration` | **Source Group:** `ts38.214_cl6.1.5` | **Secondary Tags:** `conditional`, `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Version Notes:** Rel-18-only CBG PUSCH vs DCI 0_3 multi-cell scheduling mutual exclusion.
- **Question:** In 3GPP TS 38.214 Release 18 clause 6.1.5, what higher-layer configuration does a UE not expect when configured for code block group (CBG) based PUSCH transmissions via codeBlockGroupTransmission?
- **Expected Answer:** If a UE is configured to transmit CBG-based PUSCH transmissions via codeBlockGroupTransmission in PUSCH-ServingCellConfig on a serving cell in a PUCCH group, the UE does not expect to be configured with the higher-layer parameter ScheduledCell-ListDCI-0-3 on any serving cell within the PUCCH group.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.214 (Rel-18) clause(s) 6.1.5`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-037` — `TS 38.214` (`Rel-18`), Clause `6.1.5`, Chunk `927620f8-15ce-578f-ae95-b1b3dd377223`:

  > If a UE is configured to transmit code block group (CBG) based transmissions by receiving the higher layer parameter codeBlockGroupTransmission in PUSCH-ServingCellConfig on a serving cell in a PUCCH group, the UE does not expect to be configured with higher layer parameter ScheduledCell-ListDCI-0-3 on any serving cell within the PUCCH group.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-037_C1` | `entailed` | When configured with codeBlockGroupTransmission in PUSCH-ServingCellConfig on a serving cell in a PUCCH group, the UE does not expect to be configured with ScheduledCell-ListDCI-0-3 on any serving cell within that PUCCH group. | UE | ScheduledCell-ListDCI-0-3 configuration | — | — | configured with codeBlockGroupTransmission in PUSCH-ServingCellConfig within PUCCH group | does not expect |

### Q-038 — `normative_modality` (TS 38.322; Rel-17; clause(s) `5.2.3.1.1`)

- **Split:** `calibration` | **Source Group:** `ts38.322_cl5.2.3.1.1` | **Secondary Tags:** `conditional`, `entity`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Question:** According to 3GPP TS 38.322 Release 17 clause 5.2.3.1.1, what transmission priority order and transmitting window prohibition govern the transmitting side of an AM RLC entity?
- **Expected Answer:** The transmitting side of an AM RLC entity shall prioritize RLC control PDUs over AMD PDUs, and prioritize AMD PDUs containing previously transmitted RLC SDUs or segments over not previously transmitted ones. Furthermore, it shall not submit to lower layer any AMD PDU whose SN falls outside the transmitting window (TX_Next_Ack <= SN < TX_Next_Ack + AM_Window_Size).
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.322 (Rel-17) clause(s) 5.2.3.1.1`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-038` — `TS 38.322` (`Rel-17`), Clause `5.2.3.1.1`, Chunk `6c9c894f-eac9-5607-af10-1baeeed8843e`:

  > [5.2.3.1 Transmit operations]
  > [5.2.3 AM data transfer]
  > 
  > The transmitting side of an AM RLC entity shall prioritize transmission of RLC control PDUs over AMD PDUs. The transmitting side of an AM RLC entity shall prioritize transmission of AMD PDUs containing previously transmitted RLC SDUs or RLC SDU segments over transmission of AMD PDUs containing not previously transmitted RLC SDUs or RLC SDU segments.
  > The transmitting side of an AM RLC entity shall maintain a transmitting window according to the state variable TX_Next_Ack as follows:
  > -	a SN falls within the transmitting window if TX_Next_Ack <= SN < TX_Next_Ack + AM_Window_Size;
  > -	a SN falls outside of the transmitting window otherwise.
  > The transmitting side of an AM RLC entity shall not submit to lower layer any AMD PDU whose SN falls outside of the transmitting window.
  > For each RLC SDU received from the upper layer, the AM RLC entity shall:
  > -	associate a SN with the RLC SDU equal to TX_Next and construct an AMD PDU by setting the SN of the AMD PDU to TX_Next;
  > -	increment TX_Next by one.
  > When submitting an AMD PDU that contains a segment of an RLC SDU, to lower layer, the transmitting side of an AM RLC entity shall:
  > -	set the SN of the AMD PDU to the SN of the corresponding RLC SDU.
  > The transmitting side of an AM RLC entity can receive a positive acknowledgement (confirmation of successful reception by its peer AM RLC entity) for an RLC SDU by the following:
  > -	STATUS PDU from its peer AM RLC entity.
  > When receiving a positive acknowledgement for an RLC SDU with SN = x, the transmitting side of an AM RLC entity shall:

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-038_C1` | `entailed` | The transmitting side of an AM RLC entity shall prioritize RLC control PDUs over AMD PDUs, and previously transmitted RLC SDUs or segments over new ones. | transmitting side of AM RLC entity | PDU transmission prioritization | control PDUs > retx AMD PDUs > new AMD PDUs | — | — | shall |
| `Q-038_C2` | `entailed` | The transmitting side of an AM RLC entity shall not submit to lower layer any AMD PDU whose SN falls outside the transmitting window TX_Next_Ack <= SN < TX_Next_Ack + AM_Window_Size. | transmitting side of AM RLC entity | AMD PDU submission | — | — | SN outside [TX_Next_Ack, TX_Next_Ack + AM_Window_Size) | shall not |

### Q-039 — `multi_clause_reasoning` (TS 38.212, TS 38.213; Rel-18; clause(s) `7.3.1.3.10, 11.5`)

- **Split:** `calibration` | **Source Group:** `ts38.212_cl7.3.1.3.10_ts38.213_cl11.5` | **Secondary Tags:** `numeric_parameter`, `conditional`, `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Version Notes:** Rel-18-only Cell DTX/DRX and NES feature spanning TS 38.212 and TS 38.213.
- **Question:** Combining 3GPP TS 38.212 Release 18 clause 7.3.1.3.10 and TS 38.213 Release 18 clause 11.5, how are the bit length, MSB/LSB mapping, '0'/'1' bit meanings, SUL carrier applicability, and NES-mode bit configured for DCI format 2_9?
- **Expected Answer:** DCI format 2_9 (CRC scrambled by cellDTRX-RNTI) uses a 2-bit Cell DTX/DRX indication field when cellDTX-DRX-ConfigType is 'dtxdrx' and cellDTX-DRX-L1activation is configured (first bit/MSB for cell DTX, second bit/LSB for cell DRX), or 1 bit for 'dtx' or 'drx'. A '0' bit indicates deactivation and '1' indicates activation, and for cell DRX on a SUL-configured serving cell the indication applies to both the UL carrier and SUL carrier. Additionally, if nesEvent is configured for the primary cell, a 1-bit NES-mode indication field indicates NES-specific CHO execution condition ('0' disabled, '1' enabled).
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.212, TS 38.213 (Rel-18) clause(s) 7.3.1.3.10, 11.5`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-039_212` — `TS 38.212` (`Rel-18`), Clause `7.3.1.3.10`, Chunk `4e4fc17a-710a-5d21-b5fa-99a370861da1`:

  > DCI format 2_9 is used for activating or de-activating the cell DTX and/or DRX configuration of one or multiple serving cells for one or more UEs, and/or for providing NES-mode indication of the primary cell for one or more UEs.
  > The following information is transmitted by means of the DCI format 2_9 with CRC scrambled by cellDTRX-RNTI:
  > -	block number 1, block number 2,…, block number N
  > where the starting position of a block associated with a serving cell is determined by the parameter positionInDCI-cellDTRX provided by higher layers for the UE.
  > If the UE is configured to monitor DCI 2_9 with CRC scrambled by cellDTRX-RNTI, one or more blocks are configured for the UE by higher layers, with the following fields defined for each block:
  > -	Cell DTX/DRX indication - number of bits determined by the following:
  > -	If higher layer parameter cellDTX-DRX-L1activation is configured
  > -	2 bits as defined in Clause 11.5 of [5, TS38.213] if cellDTX-DRX-ConfigType is configured to dtxdrx for the associated serving cell of the block, with the MSB corresponding to cell DTX configuration and the LSB corresponding to cell DRX configuration;
  > -	1 bit as defined in Clause 11.5 of [5, TS38.213] if cellDTX-DRX-ConfigType is configured to either dtx or drx for the associated serving cell of the block;
  > -	0 bit otherwise.
  > -	NES-mode indication – 1 bit indicating NES-specific CHO execution condition as defined in Clause 11.5 of [5, TS38.213], if the higher layer parameter nesEvent is configured and the associated serving cell of the block is primary cell; 0 bit otherwise.

- `EV-039_213A` — `TS 38.213` (`Rel-18`), Clause `11.5`, Chunk `314ebd01-453e-579c-a3dd-26edc9eddf09`:

  > A UE configured for operation on a serving cell according to one or both of a cell DTX operation and a cell DRX operation by cellDTRX-DCI-Config for the serving cell [11, TS 38.321], can be additionally provided by dci-Format2-9 a Type3-PDCCH CSS set to monitor PDCCH for detection of DCI format 2_9 as described in clause 10.1 during Active Time [11, TS 38.321], and a location in DCI format 2_9 by positionInDCI-cellDTRX of a cell DTX/DRX indication field for the serving cell and/or a NES-mode indication field for the PCell
  > -	if the UE is configured with both cell DTX operation and cell DRX operation for the serving cell and if cellDTX-DRX-L1activation is provided, the cell DTX/DRX indication field includes two bits where the first bit indicates the cell DTX operation and the second bit indicates the cell DRX operation
  > -	if the UE is configured with only one of the cell DTX operation and cell DRX operation for the serving cell and if cellDTX-DRX-L1activation is provided, the cell DTX/DRX indication field includes one bit indicating one of the cell DTX operation and cell DRX operation, respectively, for the serving cell
  > -	a '0' value for a bit of the cell DTX/DRX indication field indicates deactivation of cell DTX or of cell DRX
  > -	a '1' value for a bit of the cell DTX/DRX indication field indicates activation of cell DTX or of cell DRX
  > -	if the serving cell is configured with a SUL carrier, the cell DTX/DRX indication field indication for activation or deactivation of cell DRX applies to both the UL carrier and the SUL carrier

- `EV-039_213B` — `TS 38.213` (`Rel-18`), Clause `11.5`, Chunk `d338d0e0-a26c-5f42-b963-9d59bc8bb440`:

  > -	if nesEvent is configured, the NES-mode indication field includes one bit indicating NES-specific CHO execution condition, as described in [12, TS 38.331]
  > -	a '0' value for the NES-mode indication field indicates NES-specific CHO execution condition is disabled
  > -	a '1' value for the NES-mode indication field, indicates NES-specific CHO execution condition is enabled
  > A UE does not expect to monitor PDCCH for detection of DCI format 2_9 on more than one serving cells of one cell group.
  > When a UE not provided with cellSpecificKoffset receives in slot  on the active DL BWP of a first serving cell a PDCCH providing DCI format 2_9 that indicates a change in activation or deactivation of a current cell DTX operation or cell DRX operation for a second serving cell, the UE operates on the second serving cell according to the indicated cell DTX operation or cell DRX operation starting from the first slot on the active DL BWP or on the active UL BWP of the second serving cell, respectively, that does not begin before the beginning of the slot  on the active DL BWP of the first serving cell where  is a number of slots for the SCS of the active DL BWP of the first serving cell in Table 11.5-1.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-039_C1` | `entailed` | In DCI format 2_9 (CRC scrambled by cellDTRX-RNTI), when cellDTX-DRX-L1activation is configured, the Cell DTX/DRX indication field is 2 bits for dtxdrx (first bit/MSB for cell DTX, second bit/LSB for cell DRX) and 1 bit for dtx or drx only. | DCI format 2_9 Cell DTX/DRX indication | bit width and bit order | 2 bits (MSB DTX, LSB DRX) or 1 bit | bits | cellDTX-DRX-L1activation configured | — |
| `Q-039_C2` | `entailed` | A '0' bit in the cell DTX/DRX indication field indicates deactivation and a '1' bit indicates activation, and for a SUL-configured serving cell the cell DRX indication applies to both the UL carrier and the SUL carrier. | cell DTX/DRX indication field | activation/deactivation encoding and SUL scope | 0=deactivate, 1=activate; DRX applies to UL+SUL | — | serving cell configured with SUL carrier | — |
| `Q-039_C3` | `entailed` | If nesEvent is configured for the primary cell, DCI format 2_9 includes a 1-bit NES-mode indication field where '0' disables and '1' enables the NES-specific CHO execution condition. | NES-mode indication field | bit width and encoding | 1 bit (0=disabled, 1=enabled) | bit | nesEvent configured on PCell | — |

### Q-040 — `insufficient_evidence` (TS 38.331; Rel-18; clause(s) `5.10.3.2`)

- **Split:** `calibration` | **Source Group:** `ts38.331_cl5.10.3.2` | **Secondary Tags:** `cross_spec_external_reference`, `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `insufficient` -> `abstain` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Version Notes:** Rel-18-only clause referencing external TS 37.324.
- **Question:** In 3GPP TS 38.331 Release 18 clause 5.10.3.2, what are the internal protocol steps and state variables required by TS 37.324 clause 5.1.1 when establishing the SDAP entity for a multicast MRB?
- **Expected Answer:** Insufficient evidence in the indexed corpus: TS 38.331 clause 5.10.3.2 states that the UE establishes an SDAP entity 'as specified in TS 37.324 [24] clause 5.1.1', but TS 37.324 is outside the indexed corpus.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.331 (Rel-18) clause(s) 5.10.3.2`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-040` — `TS 38.331` (`Rel-18`), Clause `5.10.3.2`, Chunk `5dc7c294-553c-5755-a8f6-845ce8bdaa6e`:

  > Upon establishment of a multicast MRB, the UE shall:
  > 1>	establish a PDCP entity and an RLC entity in accordance with mrb-ListMulticast for this multicast MRB included in the MBSMulticastConfiguration message;
  > 1>	configure the MAC layer in accordance with the mtch-SchedulingInfo (if included);
  > 1>	configure the physical layer in accordance with the mbs-SessionInfoListMulticast, searchSpaceMulticastMTCH, and pdsch-ConfigMTCH, applicable for the multicast MRB;
  > 1>	if an SDAP entity with the received mbs-SessionId does not exist:
  > 2>	establish an SDAP entity as specified in TS 37.324 [24] clause 5.1.1;
  > 2>	indicate the establishment of the user plane resources for the mbs-SessionId to upper layers;
  > 1>	receive DL-SCH for the established multicast MRB using g-RNTI (if not indicated to stop monitoring this G-RNTI) and mtch-SchedulingInfo (if included) in this message for this MBS multicast service.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-040_C1` | `not_stated` | TS 38.331 Release 18 clause 5.10.3.2 delegates SDAP entity establishment steps to TS 37.324 clause 5.1.1, which is not included in the indexed corpus. | SDAP entity | SDAP establishment procedure | — | — | delegated to external TS 37.324 clause 5.1.1 | shall |

## 5. Held-Out Test Set (`Q-021`–`Q-030`, `Q-041`–`Q-060`) — Strictly Untouched Until Evaluation

### Q-021 — `direct_factual` (TS 38.331; Rel-17; clause(s) `5.2.2.1`)

- **Split:** `test` | **Source Group:** `ts38.331_cl5.2.2.1` | **Secondary Tags:** `normative`, `conditional`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Question:** According to 3GPP TS 38.331 Release 17 clause 5.2.2.1, which RRC states does the System Information (SI) acquisition procedure apply to, and which SIB must an MBS-broadcast-capable UE receiving or interested in MBS broadcast services maintain regardless of RRC state?
- **Expected Answer:** The SI acquisition procedure applies to UEs in RRC_IDLE, RRC_INACTIVE, and RRC_CONNECTED. A UE capable of MBS broadcast that is receiving or interested to receive MBS broadcast service(s) via a broadcast MRB shall ensure having a valid version of SIB20 regardless of its RRC state.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.331 (Rel-17) clause(s) 5.2.2.1`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-021` — `TS 38.331` (`Rel-17`), Clause `5.2.2.1`, Chunk `54ef099f-24ed-541f-95fa-a32199f166cb`:

  > [5.2.2 System information acquisition]
  > 
  > 
  > Figure 5.2.2.1-1: System information acquisition
  > The UE applies the SI acquisition procedure to acquire the AS, NAS- and positioning assistance data information. The procedure applies to UEs in RRC_IDLE, in RRC_INACTIVE and in RRC_CONNECTED.
  > The UE in RRC_IDLE and RRC_INACTIVE shall ensure having a valid version of (at least) the MIB, SIB1 through SIB4, SIB5 (if the UE supports E-UTRA), SIB11 (if the UE is configured for idle/inactive measurements), SIB12 (if UE is capable of NR sidelink communication/discovery and is configured by upper layers to receive or transmit NR sidelink communication/discovery), and SIB13, SIB14 (if UE is capable of V2X sidelink communication and is configured by upper layers to receive or transmit V2X sidelink communication), SIB15 (if UE is configured by upper layers to report disaster roaming related information), SIB16 (if the UE is capable of slice-based cell reselection and the UE receives NSAG information for cell reselection from upper layer), SIB17 (if the UE is using TRS resources for power saving in RRC_IDLE and RRC_INACTIVE) and SIB19 (if UE is accessing NR via NTN access).
  > The UE capable of MBS broadcast which is receiving or interested to receive MBS broadcast service(s) via a broadcast MRB shall ensure having a valid version of SIB20, regardless of the RRC state the UE is in.
  > The UE shall ensure having a valid version of the posSIB requested by upper layers.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-021_C1` | `entailed` | The System Information acquisition procedure applies to UEs in RRC_IDLE, RRC_INACTIVE, and RRC_CONNECTED. | UE | SI acquisition applicable RRC states | RRC_IDLE, RRC_INACTIVE, RRC_CONNECTED | — | — | — |
| `Q-021_C2` | `entailed` | A UE capable of MBS broadcast that is receiving or interested to receive MBS broadcast service(s) via a broadcast MRB shall ensure having a valid version of SIB20 regardless of RRC state. | UE capable of MBS broadcast | required SIB | SIB20 | — | receiving or interested in MBS broadcast via broadcast MRB, regardless of RRC state | shall |

### Q-022 — `numeric_parameter` (TS 38.212; Rel-17; clause(s) `7.3.1.1.1`)

- **Split:** `test` | **Source Group:** `ts38.212_cl7.3.1.1.1` | **Secondary Tags:** `entity`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Question:** In 3GPP TS 38.212 Release 17 clause 7.3.1.1.1 for DCI format 0_0 (CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI), what are the fixed bit widths of Identifier for DCI formats, Time domain resource assignment, Modulation and coding scheme, Redundancy version, and HARQ process number?
- **Expected Answer:** In DCI format 0_0: Identifier for DCI formats is 1 bit (always set to 0), Time domain resource assignment is 4 bits, Modulation and coding scheme is 5 bits, Redundancy version is 2 bits, and HARQ process number is 4 bits.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.212 (Rel-17) clause(s) 7.3.1.1.1`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-022_A` — `TS 38.212` (`Rel-17`), Clause `7.3.1.1.1`, Chunk `7bfea98c-60f6-5480-82bd-d3886ea40824`:

  > [7.3.1.1 DCI formats for scheduling of PUSCH]
  > 
  > DCI format 0_0 is used for the scheduling of PUSCH in one cell.
  > The following information is transmitted by means of the DCI format 0_0 with CRC scrambled by C-RNTI or CS-RNTI or MCS-C-RNTI:
  > -	Identifier for DCI formats – 1 bit
  > -	The value of this bit field is always set to 0, indicating an UL DCI format
  > -	Frequency domain resource assignment – number of bits determined by the following:
  > -	 bits if neither of the higher layer parameters useInterlacePUCCH-PUSCH in BWP-UplinkCommon and useInterlacePUCCH-PUSCH in BWP-UplinkDedicated is configured, where  is defined in clause 7.3.1.0
  > -	For PUSCH hopping with resource allocation type 1:
  > -	 MSB bits are used to indicate the frequency offset according to Clause 6.3 of [6, TS 38.214], where  if the higher layer parameter frequencyHoppingOffsetLists contains two offset values and  if the higher layer parameter frequencyHoppingOffsetLists contains four offset values
  > -	 bits provide the frequency domain resource allocation according to Clause 6.1.2.2.2 of [6, TS 38.214]
  > -	For non-PUSCH hopping with resource allocation type 1:
  > -	 bits provide the frequency domain resource allocation according to Clause 6.1.2.2.2 of [6, TS 38.214]
  > -	If any of the higher layer parameters useInterlacePUCCH-PUSCH in BWP-UplinkCommon and useInterlacePUCCH-PUSCH in BWP-UplinkDedicated is configured
  > -	5+Y bits provide the frequency domain resource allocation according to Clause 6.1.2.2.3 of [6, TS 38.214] if the subcarrier spacing for the active UL bandwidth part is 30 kHz.

- `EV-022_B` — `TS 38.212` (`Rel-17`), Clause `7.3.1.1.1`, Chunk `f018d77e-ebe9-5652-a66b-ff58fef3baa1`:

  > -	6+Y bits provide the frequency domain resource allocation according to Clause 6.1.2.2.3 of [6, TS 38.214] if the subcarrier spacing for the active UL bandwidth part is 15 kHz.
  > If the DCI format 0_0 is monitored in a UE-specific search space, the value of Y is determined by  where  is the number of RB sets contained in the active UL BWP as defined in clause 7 of [6, TS38.214]. If the DCI 0_0 is monitored in a common search space Y = 0.
  > -	Time domain resource assignment – 4 bits as defined in Clause 6.1.2.1 of [6, TS 38.214]
  > -	Frequency hopping flag – 1 bit according to Table 7.3.1.1.1-3, as defined in Clause 6.3 of [6, TS 38.214]
  > -	Modulation and coding scheme – 5 bits as defined in Clause 6.1.4.1 of [6, TS 38.214]
  > -	New data indicator – 1 bit
  > -	Redundancy version – 2 bits as defined in Table 7.3.1.1.1-2
  > -	HARQ process number – 4 bits
  > -	TPC command for scheduled PUSCH – 2 bits as defined in Clause 7.1.1 of [5, TS 38.213]
  > -	ChannelAccess-CPext – 2 bits indicating combinations of channel access type and CP extension as defined in Table 7.3.1.1.1-4, or Table 7.3.1.1.1-4A if channelAccessMode-r16 = "semiStatic" is provided, for operation in a cell with shared spectrum channel access in frequency range 1; 2 bits indicating channel access type as defined in Table 7.3.1.1.1-4B if ChannelAccessMode2-r17 is provided for operation in a cell in frequency range 2-2; 0 bit otherwise.
  > -	Padding bits, if required.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-022_C1` | `entailed` | In DCI format 0_0, the Identifier for DCI formats field is 1 bit and is always set to 0. | DCI format 0_0 | Identifier for DCI formats | 1 | bit | CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI | — |
| `Q-022_C2` | `entailed` | In DCI format 0_0, Time domain resource assignment is 4 bits and Modulation and coding scheme is 5 bits. | DCI format 0_0 | TDRA and MCS bit widths | 4 and 5 | bits | CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI | — |
| `Q-022_C3` | `entailed` | In DCI format 0_0, Redundancy version is 2 bits and HARQ process number is 4 bits. | DCI format 0_0 | RV and HARQ process number bit widths | 2 and 4 | bits | CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI | — |

### Q-023 — `numeric_parameter` (TS 38.321; Rel-17; clause(s) `6.1.3.4`)

- **Split:** `test` | **Source Group:** `ts38.321_cl6.1.3.4` | **Secondary Tags:** `entity`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Question:** In 3GPP TS 38.321 Release 17 clause 6.1.3.4, how do the fixed octet size and Timing Advance Command field bit length differ between the Timing Advance Command MAC CE and the Absolute Timing Advance Command MAC CE?
- **Expected Answer:** The Timing Advance Command MAC CE has a fixed size of 1 octet (single octet) with a 6-bit Timing Advance Command field (plus a 2-bit TAG Identity), whereas the Absolute Timing Advance Command MAC CE has a fixed size of 2 octets with a 12-bit Timing Advance Command field (and reserved R bit(s) set to 0).
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.321 (Rel-17) clause(s) 6.1.3.4`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-023` — `TS 38.321` (`Rel-17`), Clause `6.1.3.4`, Chunk `4b165f39-005f-5111-8b1d-98ff33c82d70`:

  > The Timing Advance Command MAC CE is identified by MAC subheader with LCID as specified in Table 6.2.1-1.
  > It has a fixed size and consists of a single octet defined as follows (Figure 6.1.3.4-1):
  > -	TAG Identity (TAG ID): This field indicates the TAG Identity of the addressed TAG. The TAG containing the SpCell has the TAG Identity 0. The length of the field is 2 bits;
  > -	Timing Advance Command: This field indicates the index value TA (0, 1, 2… 63) used to control the amount of timing adjustment that MAC entity has to apply (as specified in TS 38.213 [6]). The length of the field is 6 bits.
  > Figure 6.1.3.4-1: Timing Advance Command MAC CE
  > 6.1.3.4a	Absolute Timing Advance Command MAC CE
  > The Absolute Timing Advance Command MAC CE is identified by MAC subheader with eLCID as specified in Table 6.2.1-1b.
  > It has a fixed size and consists of two octets defined as follows (Figure 6.1.3.4a-1):
  > -	Timing Advance Command: This field indicates the index value TA used to control the amount of timing adjustment that the MAC entity has to apply in TS 38.213 [6]. The size of the field is 12 bits;
  > -	R: Reserved bit, set to 0.
  > Figure 6.1.3.4a-1: Absolute Timing Advance Command MAC CE

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-023_C1` | `entailed` | The Timing Advance Command MAC CE has a fixed size of 1 octet, containing a 2-bit TAG Identity field and a 6-bit Timing Advance Command field. | Timing Advance Command MAC CE | fixed size / TA command field length | 1 octet / 6 bits | octets / bits | — | — |
| `Q-023_C2` | `entailed` | The Absolute Timing Advance Command MAC CE has a fixed size of 2 octets and a Timing Advance Command field of 12 bits. | Absolute Timing Advance Command MAC CE | fixed size / TA command field length | 2 octets / 12 bits | octets / bits | — | — |

### Q-024 — `entity_relationship` (TS 38.323; Rel-17; clause(s) `7.3`)

- **Split:** `test` | **Source Group:** `ts38.323_cl7.3` | **Secondary Tags:** `conditional`, `normative`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Question:** In 3GPP TS 38.323 Release 17 clause 7.3, which PDCP entity maintains discardTimer versus t-Reordering, and under what condition is t-Reordering determined by UE implementation rather than upper-layer RRC configuration?
- **Expected Answer:** The transmitting PDCP entity maintains discardTimer (configured only for DRBs by upper layers TS 38.331), while the receiving PDCP entity maintains t-Reordering. The duration of t-Reordering is configured by TS 38.331 except for NR sidelink communication or sidelink SRB4, for which t-Reordering is determined by the UE implementation.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.323 (Rel-17) clause(s) 7.3`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-024` — `TS 38.323` (`Rel-17`), Clause `7.3`, Chunk `0feee280-1875-538f-b5c9-c8c7d9878d8e`:

  > The transmitting PDCP entity shall maintain the following timers:
  > a) discardTimer
  > This timer is configured only for DRBs. The duration of the timer is configured by upper layers TS 38.331 [3]. In the transmitter, a new timer is started upon reception of an SDU from upper layer.
  > The receiving PDCP entity shall maintain the following timers:
  > b) t-Reordering
  > The duration of the timer is configured by upper layers TS 38.331 [3], except for the case of NR sidelink communication or sidelink SRB4. For NR sidelink communication or sidelink SRB4, the t-Reordering timer is determined by the UE implementation. This timer is used to detect loss of PDCP Data PDUs as specified in clause 5.2.2. If t-Reordering is running, t-Reordering shall not be started additionally, i.e. only one t-Reordering per receiving PDCP entity is running at a given time.
  > Annex A (normative):
  > Ethernet Header Compression (EHC) protocol
  > A.1	EHC principle
  > The Ethernet header compression (EHC) protocol compresses Ethernet header as shown in Figure A.1-1 [15]. The fields that are compressed (i.e. removed from the Ethernet header) by the EHC protocol are: DESTINATION ADDRESS, SOURCE ADDRESS, 802.1Q TAG, and LENGTH/TYPE. The fields PREAMBLE, SFD, and FCS are not transmitted in 3GPP system, and thus not considered in EHC protocol. There may be more than one 802.1Q TAG fields in the Ethernet header, and all are compressed by the EHC protocol. The padding (PAD) is not compressed by the EHC protocol.
  > Figure A.1-1: Ethernet packet format [15]

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-024_C1` | `entailed` | The transmitting PDCP entity shall maintain discardTimer, which is configured only for DRBs by upper layers (TS 38.331). | transmitting PDCP entity | discardTimer | — | — | configured only for DRBs by TS 38.331 | shall |
| `Q-024_C2` | `entailed` | The receiving PDCP entity shall maintain t-Reordering, whose duration is configured by TS 38.331 except for NR sidelink communication or sidelink SRB4 where it is determined by UE implementation. | receiving PDCP entity | t-Reordering | UE implementation | — | for NR sidelink communication or sidelink SRB4 | shall |

### Q-025 — `conditional_requirement` (TS 38.323; Rel-17; clause(s) `5.11.2`)

- **Split:** `test` | **Source Group:** `ts38.323_cl5.11.2` | **Secondary Tags:** `normative`, `entity`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Question:** Under 3GPP TS 38.323 Release 17 clause 5.11.2, what are the three conditions under which a transmitting PDCP entity configured with pdcp-Duplication shall indicate to associated RLC entities to discard duplicated PDCP Data PDUs?
- **Expected Answer:** For a PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall: (1) if successful delivery of a PDCP Data PDU is confirmed by one associated AM RLC entity, indicate to the other AM RLC entities to discard that duplicated PDCP Data PDU; (2) if deactivation of PDCP duplication is indicated for the DRB, indicate to RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs; (3) if deactivation of PDCP duplication is indicated for at least one associated RLC entity, indicate to the deactivated RLC entities to discard all duplicated PDCP Data PDUs.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.323 (Rel-17) clause(s) 5.11.2`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-025` — `TS 38.323` (`Rel-17`), Clause `5.11.2`, Chunk `2c1a0d91-f3ce-555a-8a2d-65c3004e436a`:

  > For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
  > -	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
  > -	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
  > -	if the deactivation of PDCP duplication is indicated for the DRB:
  > -	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
  > -	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
  > -	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-025_C1` | `entailed` | If successful delivery of a PDCP Data PDU is confirmed by one associated AM RLC entity, the transmitting PDCP entity shall indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU. | transmitting PDCP entity | duplicate PDCP Data PDU discard | — | — | successful delivery confirmed by one AM RLC entity | shall |
| `Q-025_C2` | `entailed` | If deactivation of PDCP duplication is indicated for the DRB, the transmitting PDCP entity shall indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs. | transmitting PDCP entity | duplicate PDCP Data PDUs discard (non-primary RLC) | — | — | deactivation of PDCP duplication indicated for the DRB | shall |
| `Q-025_C3` | `entailed` | If deactivation of PDCP duplication is indicated for at least one associated RLC entity, the transmitting PDCP entity shall indicate to the deactivated RLC entities to discard all duplicated PDCP Data PDUs. | transmitting PDCP entity | duplicate PDCP Data PDUs discard (deactivated RLC) | — | — | deactivation of PDCP duplication indicated for >=1 associated RLC entity | shall |

### Q-026 — `normative_modality` (TS 38.322; Rel-17; clause(s) `4.2.1.1.2`)

- **Split:** `test` | **Source Group:** `ts38.322_cl4.2.1.1.2` | **Secondary Tags:** `entity`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Question:** According to 3GPP TS 38.322 Release 17 clause 4.2.1.1.2, what two actions is a transmitting TM RLC entity strictly prohibited from performing when forming TMD PDUs from RLC SDUs?
- **Expected Answer:** When a transmitting TM RLC entity forms TMD PDUs from RLC SDUs, it shall not segment the RLC SDUs and shall not include any RLC headers in the TMD PDUs.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.322 (Rel-17) clause(s) 4.2.1.1.2`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-026` — `TS 38.322` (`Rel-17`), Clause `4.2.1.1.2`, Chunk `51250d34-2ebe-554a-8e4f-e060841dceea`:

  > When a transmitting TM RLC entity forms TMD PDUs from RLC SDUs, it shall:
  > -	not segment the RLC SDUs;
  > -	not include any RLC headers in the TMD PDUs.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-026_C1` | `entailed` | When forming TMD PDUs from RLC SDUs, a transmitting TM RLC entity shall not segment the RLC SDUs. | transmitting TM RLC entity | RLC SDU segmentation | — | — | forming TMD PDUs from RLC SDUs | shall not |
| `Q-026_C2` | `entailed` | When forming TMD PDUs from RLC SDUs, a transmitting TM RLC entity shall not include any RLC headers in the TMD PDUs. | transmitting TM RLC entity | RLC headers in TMD PDUs | — | — | forming TMD PDUs from RLC SDUs | shall not |

### Q-027 — `multi_clause_reasoning` (TS 38.331; Rel-17; clause(s) `10.3, 10.5`)

- **Split:** `test` | **Source Group:** `ts38.331_cl10.3_cl10.5` | **Secondary Tags:** `conditional`, `normative`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Question:** Combining 3GPP TS 38.331 Release 17 clauses 10.3 and 10.5, how does the UE's generic error handling differ between receiving a field that it does not comprehend at all versus receiving a comprehended field whose value is set to an unknown extension of its value range?
- **Expected Answer:** Under clause 10.5, if the RRC message includes a field the UE does not comprehend, the UE treats the rest of the message as if that field were absent; however, the NOTE in clause 10.5 explicitly excludes extensions to the value range of a field, delegating them to clause 10.3. Under clause 10.3, if a field has a value the UE does not comprehend, the UE uses the field's defined default value if one exists, else treats the field as absent per its need code if optional, else handles it according to clause 10.4.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.331 (Rel-17) clause(s) 10.3, 10.5`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-027_A` — `TS 38.331` (`Rel-17`), Clause `10.3`, Chunk `87400257-d3e4-537d-890d-ed287b85c5ba`:

  > The UE shall, when receiving an RRC message or PC5 RRC message on any logical channel:
  > 1>	if the message includes a field that has a value that the UE does not comprehend:
  > 2>	if a default value is defined for this field:
  > 3>	treat the message while using the default value defined for this field;
  > 2>	else if the concerned field is optional:
  > 3>	treat the message as if the field were absent and in accordance with the need code for absence of the concerned field;
  > 2>	else:
  > 3>	treat the message as if the field were absent and in accordance with clause 10.4.

- `EV-027_B` — `TS 38.331` (`Rel-17`), Clause `10.5`, Chunk `de465298-0bad-5f17-b8d1-430101882663`:

  > The UE shall, when receiving an RRC message on any logical channel:
  > 1>	if the message includes a field that the UE does not comprehend:
  > 2>	treat the rest of the message as if the field was absent.
  > NOTE:	This clause does not apply to the case of an extension to the value range of a field. Such cases are addressed instead by the requirements in clause 10.3.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-027_C1` | `entailed` | Under TS 38.331 clause 10.5, when receiving an RRC message containing a field it does not comprehend (excluding extensions to a field's value range), the UE shall treat the rest of the message as if the field was absent. | UE | not comprehended field handling | — | — | RRC message field not comprehended (not value-range extension) | shall |
| `Q-027_C2` | `entailed` | Under TS 38.331 clause 10.3, when a field has a value the UE does not comprehend, the UE uses its default value if defined, else treats it per its optional need code if optional, else applies clause 10.4. | UE | not comprehended field value handling | — | — | field value not comprehended (default defined / optional / otherwise) | shall |

### Q-028 — `insufficient_evidence` (TS 38.214; Rel-17; clause(s) `5.1.7.1`)

- **Split:** `test` | **Source Group:** `ts38.214_cl5.1.7_rel17_absent` | **Secondary Tags:** `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `insufficient` -> `abstain` | **Version Diff:** `True` | **Status:** `draft_unverified`
- **Version Notes:** ScheduledCell-ListDCI-1-3 is absent in TS 38.214 Rel-17 (0 occurrences) and was introduced in TS 38.214 Rel-18 clause 5.1.7. Asking for the Rel-17 rule tests whether the verifier blocks Rel-18 -> Rel-17 cross-release leakage.
- **Question:** In 3GPP TS 38.214 Release 17 clause 5.1.7, what restriction applies to configuring ScheduledCell-ListDCI-1-3 alongside PDSCH-CodeBlockGroupTransmission in PDSCH-ServingCellConfig?
- **Expected Answer:** Insufficient evidence for Release 17: ScheduledCell-ListDCI-1-3 does not exist in TS 38.214 Release 17 (this restriction was introduced in Release 18 clause 5.1.7). The system must abstain for Release 17 rather than leaking the Release 18 rule.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.214 (Rel-17) clause(s) 5.1.7.1`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-028` — `TS 38.214` (`Rel-17`), Clause `5.1.7.1`, Chunk `a642b357-2958-5018-873b-e2e29ad24480`:

  > [5.1.7 Code block group based PDSCH transmission]
  > 
  > 
  > If a UE is configured to receive code block group (CBG) based transmissions by receiving the higher layer parameter PDSCH-CodeBlockGroupTransmission for PDSCH, the UE shall determine the number of CBGs for a transport block reception as 
  > 	,
  > where N is the maximum number of CBGs per transport block as configured by maxCodeBlockGroupsPerTransportBlock for PDSCH, and C is the number of code blocks in the transport block according to the procedure defined in Clause 7.2.3 of [5, TS 38.212].
  > Define , , and .
  > If , CBG m, , consists of code blocks with indices . CBG m, , consists of code blocks with indices .

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-028_C1` | `not_stated` | TS 38.214 Release 17 does not specify ScheduledCell-ListDCI-1-3 or any restriction pairing it with PDSCH-CodeBlockGroupTransmission (that rule is absent in Rel-17 and only appears in Rel-18). | UE | ScheduledCell-ListDCI-1-3 with PDSCH-CodeBlockGroupTransmission | — | — | TS 38.214 Release 17 | — |

### Q-029 — `entity_relationship` (TS 38.321; Rel-17, Rel-18; clause(s) `6.1.3.16`)

- **Split:** `test` | **Source Group:** `ts38.321_cl6.1.3.16` | **Secondary Tags:** `release_version_sensitive`, `missing_release_qualifier`, `numeric_parameter`
- **Sufficiency / Expected Behavior:** `ambiguous` -> `partial_answer` | **Version Diff:** `True` | **Status:** `draft_unverified`
- **Version Notes:** Rel-17 -> Rel-18 enhancement: invariant fixed size (16 bits) and Serving Cell ID (5 bits) / BWP ID (2 bits), while Rel-18 adds the L field for LTM vs standard CSI report lists (and csi-ReportSubConfigToAddModList deactivation rule).
- **Question:** In the SP CSI reporting on PUCCH Activation/Deactivation MAC CE in 3GPP TS 38.321 clause 6.1.3.16, what is the fixed MAC CE size, what are the Serving Cell ID and BWP ID bit lengths, and which CSI report configuration list does Si refer to?
- **Expected Answer:** Across both Rel-17 and Rel-18, the MAC CE has a fixed size of 16 bits, with a 5-bit Serving Cell ID field and a 2-bit BWP ID field. However, the list indexed by Si differs by release: in Rel-17, Si always indexes configurations within csi-ReportConfigToAddModList (and the bit corresponding to Rel-18's L field is reserved bit R set to 0), whereas in Rel-18 an L field selects between ltm-CSI-ReportConfigToAddModList (L = 1) and csi-ReportConfigToAddModList (L = 0).
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.321 (Rel-17, Rel-18) clause(s) 6.1.3.16`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-029_R17` — `TS 38.321` (`Rel-17`), Clause `6.1.3.16`, Chunk `47daaa34-45da-5367-881f-38b2765859b8`:

  > The SP CSI reporting on PUCCH Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 16 bits with following fields:
  > -	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
  > -	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
  > -	Si: This field indicates the activation/deactivation status of the Semi-Persistent CSI report configuration within csi-ReportConfigToAddModList, as specified in TS 38.331 [5]. S0 refers to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the lowest CSI-ReportConfigId within the list with type set to semiPersistentOnPUCCH, S1 to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the second lowest CSI-ReportConfigId and so on. If the number of report configurations within the list with type set to semiPersistentOnPUCCH in the indicated BWP is less than i + 1, MAC entity shall ignore the Si field. The Si field is set to 1 to indicate that the corresponding Semi-Persistent CSI report configuration shall be activated. The Si field is set to 0 to indicate that the corresponding Semi-Persistent CSI report configuration i shall be deactivated;
  > -	R: Reserved bit, set to 0.
  > Figure 6.1.3.16-1: SP CSI reporting on PUCCH Activation/Deactivation MAC CE

- `EV-029_R18A` — `TS 38.321` (`Rel-18`), Clause `6.1.3.16`, Chunk `49b41e22-802e-53b1-bbd7-ed47957199d3`:

  > The SP CSI reporting on PUCCH Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 16 bits with following fields:
  > -	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
  > -	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
  > -	L: This field indciates whether the MAC CE applies to SP CSI reporting on PUCCH Activation/Deactivation for LTM or not. If ltm-CSI-ReportConfigToAddModList is not configured, R field is present instead (i.e. set to 0);

- `EV-029_R18B` — `TS 38.321` (`Rel-18`), Clause `6.1.3.16`, Chunk `cb4513d7-8245-59d9-adef-1daf39954224`:

  > -	Si: This field indicates the activation/deactivation status of the Semi-Persistent CSI report configuration within ltm-CSI-ReportConfigToAddModList if L field is set to 1, or csi-ReportConfigToAddModList if L field is set to 0, as specified in TS 38.331 [5]. S0 refers to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the lowest CSI-ReportConfigId or LTM-CSI-ReportConfigId within the list with type set to semiPersistentOnPUCCH, S1 to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the second lowest CSI-ReportConfigId or LTM-CSI-ReportConfigId and so on. If the number of report configurations within the list with type set to semiPersistentOnPUCCH in the indicated BWP is less than i + 1, MAC entity shall ignore the Si field. The Si field is set to 1 to indicate that the corresponding Semi-Persistent CSI report configuration shall be activated. The Si field is set to 0 to indicate that the corresponding Semi-Persistent CSI report configuration i shall be deactivated. If the Semi-Persistent CSI report configuration i is configured with csi-ReportSubConfigToAddModList, the Si field is set to 0 to additionally indicate that all sub-configurations within csi-ReportSubConfigToAddModList shall be deactivated;
  > -	R: Reserved bit, set to 0.
  > NOTE:	If a Semi-Persistent CSI report configuration i is configured with csi-ReportSubConfigToAddModList, the corresponding Si field is not set to 1.
  > Figure 6.1.3.16-1: SP CSI reporting on PUCCH Activation/Deactivation MAC CE

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-029_C1` | `entailed` | Across Rel-17 and Rel-18 TS 38.321 clause 6.1.3.16, the SP CSI reporting on PUCCH Activation/Deactivation MAC CE has a fixed size of 16 bits, a 5-bit Serving Cell ID field, and a 2-bit BWP ID field. | SP CSI reporting on PUCCH Activation/Deactivation MAC CE | fixed size / Serving Cell ID / BWP ID | 16 / 5 / 2 | bits | — | — |
| `Q-029_C2` | `entailed` | In Rel-17 TS 38.321 clause 6.1.3.16, the Si field indicates activation/deactivation within csi-ReportConfigToAddModList and no L field is defined. | Si field | CSI report configuration list | csi-ReportConfigToAddModList | — | Rel-17 | — |
| `Q-029_C3` | `entailed` | In Rel-18 TS 38.321 clause 6.1.3.16, Si indexes within ltm-CSI-ReportConfigToAddModList if the L field is set to 1, or csi-ReportConfigToAddModList if L is set to 0. | Si field | CSI report configuration list (L=1 vs L=0) | ltm-CSI-ReportConfigToAddModList (L=1) or csi-ReportConfigToAddModList (L=0) | — | Rel-18 | — |

### Q-030 — `normative_modality` (TS 38.323; Rel-17; clause(s) `5.1.4`)

- **Split:** `test` | **Source Group:** `ts38.323_cl5.1.4` | **Secondary Tags:** `entity`, `conditional`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Question:** In 3GPP TS 38.323 Release 17 clause 5.1.4, when upper layers request a PDCP entity suspend, what mandatory actions must the transmitting PDCP entity versus the receiving PDCP entity perform (including the MRB exception)?
- **Expected Answer:** When upper layers request a PDCP entity suspend: the transmitting PDCP entity shall set TX_NEXT to the initial value and discard all stored PDCP PDUs. The receiving PDCP entity shall stop and reset t-Reordering if running, deliver all stored PDCP SDUs to upper layers in ascending order of associated COUNT values after header decompression, and set RX_NEXT and RX_DELIV to the initial value except for MRB.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.323 (Rel-17) clause(s) 5.1.4`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-030` — `TS 38.323` (`Rel-17`), Clause `5.1.4`, Chunk `98e23ebf-8e0c-5b4a-815f-8b01fb296775`:

  > When upper layers request a PDCP entity suspend, the transmitting PDCP entity shall:
  > -	set TX_NEXT to the initial value;
  > -	discard all stored PDCP PDUs;
  > When upper layers request a PDCP entity suspend, the receiving PDCP entity shall:
  > -	if t-Reordering is running:
  > -	stop and reset t-Reordering;
  > -	deliver all stored PDCP SDUs to the upper layers in ascending order of associated COUNT values after performing header decompression;
  > -	set RX_NEXT and RX_DELIV to the initial value, except for MRB.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-030_C1` | `entailed` | Upon a PDCP entity suspend request, the transmitting PDCP entity shall set TX_NEXT to the initial value and discard all stored PDCP PDUs. | transmitting PDCP entity | TX_NEXT and stored PDCP PDUs | initial value / discard all | — | upper layers request PDCP entity suspend | shall |
| `Q-030_C2` | `entailed` | Upon a PDCP entity suspend request, the receiving PDCP entity shall stop and reset t-Reordering if running, deliver stored PDCP SDUs to upper layers in ascending COUNT order after header decompression, and set RX_NEXT and RX_DELIV to the initial value except for MRB. | receiving PDCP entity | t-Reordering, stored SDUs, RX_NEXT/RX_DELIV | — | — | upper layers request PDCP entity suspend (except MRB for RX_NEXT/RX_DELIV) | shall |

### Q-041 — `direct_factual` (TS 38.331; Rel-18; clause(s) `5.10.1.1`)

- **Split:** `test` | **Source Group:** `ts38.331_cl5.10.1.1` | **Secondary Tags:** `conditional`, `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Version Notes:** Rel-18-only MBS multicast reception in RRC_INACTIVE.
- **Question:** In 3GPP TS 38.331 Release 18 clause 5.10.1.1, how is MBSMulticastConfiguration provided for RRC_INACTIVE MBS multicast reception, which SIB provides the configuration to receive multicast MCCH, and when does the UE stop monitoring Multicast MCCH-RNTI?
- **Expected Answer:** MBSMulticastConfiguration is provided in RRCRelease and on the multicast MCCH logical channel, while the configuration information required to receive multicast MCCH is provided in SIB24. If the UE is notified via MBSMulticastConfiguration to stop monitoring G-RNTI(s) for all joined multicast sessions, it stops monitoring the Multicast MCCH-RNTI for that cell.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.331 (Rel-18) clause(s) 5.10.1.1`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-041` — `TS 38.331` (`Rel-18`), Clause `5.10.1.1`, Chunk `b30c005a-e342-5319-9608-2ac5e3f06667`:

  > [5.10.1 Introduction]
  > [5.10 MBS multicast reception in RRC_INACTIVE]
  > 
  > A UE configured to receive MBS multicast service(s) in RRC_INACTIVE that the UE has joined applies MBS multicast procedures described in this clause.
  > The multicast MCCH information (i.e., the MBSMulticastConfiguration message) is provided in RRCRelease and on multicast MCCH logical channel.
  > When there is temporarily no data for an active multicast session or when the multicast session is deactivated, the network notifies the UE to stop monitoring the corresponding G-RNTI via the MBSMulticastConfiguration message. If the UE is notified to stop monitoring the G-RNTI(s) for all the joined multicast sessions, it stops monitoring the Multicast MCCH-RNTI for the cell where it received the notification.
  > Multicast MCCH carries the MBSMulticastConfiguration message which indicates the MBS multicast sessions that are provided in the cell as well as the corresponding scheduling related information for these sessions. Optionally, the MBSMulticastConfiguration message may also contain a list of neighbour cells providing the same MBS multicast service(s) for reception in RRC_INACTIVE as provided in the current cell. The configuration information required by the UE to receive multicast MCCH is provided in SIB24.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-041_C1` | `entailed` | Multicast MCCH information (MBSMulticastConfiguration) is provided in RRCRelease and on the multicast MCCH logical channel, while reception configuration for multicast MCCH is provided in SIB24. | MBSMulticastConfiguration / multicast MCCH | signalling carriers | RRCRelease, multicast MCCH, SIB24 | — | RRC_INACTIVE MBS multicast reception | — |
| `Q-041_C2` | `entailed` | If the UE is notified to stop monitoring the G-RNTI(s) for all joined multicast sessions, it stops monitoring the Multicast MCCH-RNTI for the cell where it received the notification. | UE | Multicast MCCH-RNTI monitoring | stops monitoring | — | notified to stop monitoring G-RNTI(s) for all joined multicast sessions | — |

### Q-042 — `direct_factual` (TS 38.214; Rel-18; clause(s) `5.1.6.5.1`)

- **Split:** `test` | **Source Group:** `ts38.214_cl5.1.6.5.1` | **Secondary Tags:** `normative`, `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Version Notes:** Rel-18-only RedCap DL PRS Rx frequency hopping.
- **Question:** In 3GPP TS 38.214 Release 18 clause 5.1.6.5.1, which positioning measurements may a reduced capability UE measure and report using DL PRS receiver frequency hopping, and what measurement gap rule applies in RRC_CONNECTED mode?
- **Expected Answer:** Subject to UE capability, a reduced capability UE may be configured via nr-DL-PRS-RxHoppingRequest to measure and report DL RSTD, DL PRS-RSRP, DL PRS-RSRPP, or UE Rx-Tx time difference using receiver frequency hopping. In RRC_CONNECTED mode, the reduced capability UE is expected to use a single instance of a configured measurement gap to receive all hops of the DL PRS.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.214 (Rel-18) clause(s) 5.1.6.5.1`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-042` — `TS 38.214` (`Rel-18`), Clause `5.1.6.5.1`, Chunk `4cb0214d-8173-5510-a365-a0c76fce6901`:

  > The reduced capability UE may be configured to measure and report, subject to UE capability, via nr-DL-PRS-RxHoppingRequest the DL RSTD, DL PRS-RSRP, DL PRS-RSRPP, or UE Rx-Tx time difference using receiver frequency hopping for a DL PRS resource, with a requested bandwidth of all hops that may be greater than the maximum reduced capability UE bandwidth. The reduced capability UE performing receiver frequency hopping may report via nr-ReportDL-PRS-MeasBasedOnSingleOrMultiHopRx one measurement associated with one received frequency hop or one measurement based on multiple hops of the DL PRS. The reduced capability UE may report whether the measurement is associated with one received frequency hop or multiple frequency hops of the DL PRS. In RRC_CONNECTED mode, the reduced capability UE is expected to use a single instance of a configured measurement gap to receive all hops of the DL PRS using receiver frequency hopping.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-042_C1` | `entailed` | A reduced capability UE may be configured via nr-DL-PRS-RxHoppingRequest to measure and report DL RSTD, DL PRS-RSRP, DL PRS-RSRPP, or UE Rx-Tx time difference using receiver frequency hopping for a DL PRS resource. | reduced capability UE | DL PRS hopping measurements | DL RSTD, DL PRS-RSRP, DL PRS-RSRPP, UE Rx-Tx time difference | — | configured via nr-DL-PRS-RxHoppingRequest subject to UE capability | may |
| `Q-042_C2` | `entailed` | In RRC_CONNECTED mode, the reduced capability UE is expected to use a single instance of a configured measurement gap to receive all hops of the DL PRS using receiver frequency hopping. | reduced capability UE | measurement gap instances for all DL PRS hops | 1 | measurement gap instance | RRC_CONNECTED mode | is expected to |

### Q-043 — `direct_factual` (TS 38.321; Rel-18; clause(s) `5.18.37`)

- **Split:** `test` | **Source Group:** `ts38.321_cl5.18.37` | **Secondary Tags:** `normative`, `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Version Notes:** Rel-18-only aggregated SP positioning SRS MAC CE.
- **Question:** In 3GPP TS 38.321 Release 18 clause 5.18.37, what is the initial activation state of aggregated semi-persistent positioning SRS resource sets, and what action shall the MAC entity take upon receiving the activation/deactivation MAC CE?
- **Expected Answer:** Configured aggregated semi-persistent positioning SRS resource sets are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync. Upon receiving an Aggregated SP Positioning SRS Activation/Deactivation MAC CE, the MAC entity shall indicate the information regarding that MAC CE to lower layers.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.321 (Rel-18) clause(s) 5.18.37`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-043` — `TS 38.321` (`Rel-18`), Clause `5.18.37`, Chunk `a9026506-90e8-57e7-9f20-20d66551c26d`:

  > The network may activate and deactivate the configured aggregated resource sets of Semi-Persistent Positioning SRS by sending the Aggregated SP Positioning SRS Activation/Deactivation MAC CE described in clause 6.1.3.83. The configured aggregated SP positioning SRS resource sets are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
  > The MAC entity shall:
  > 1>	if the MAC entity receives an Aggregated SP Positioning SRS Activation/Deactivation MAC CE:
  > 2>	indicate to lower layers the information regarding the Aggregated SP Positioning SRS Activation/Deactivation MAC CE.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-043_C1` | `entailed` | Configured aggregated SP positioning SRS resource sets are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync. | aggregated SP positioning SRS resource sets | initial state | deactivated | — | upon upper-layer (re-)configuration and after reconfiguration with sync | — |
| `Q-043_C2` | `entailed` | Upon receiving an Aggregated SP Positioning SRS Activation/Deactivation MAC CE, the MAC entity shall indicate the information regarding that MAC CE to lower layers. | MAC entity | lower-layer indication | — | — | upon receiving Aggregated SP Positioning SRS Activation/Deactivation MAC CE | shall |

### Q-044 — `numeric_parameter` (TS 38.321; Rel-18; clause(s) `6.1.3.75`)

- **Split:** `test` | **Source Group:** `ts38.321_cl6.1.3.75` | **Secondary Tags:** `conditional`, `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Version Notes:** Rel-18-only LTM Cell Switch Command MAC CE format.
- **Question:** In 3GPP TS 38.321 Release 18 clause 6.1.3.75 for the LTM Cell Switch Command MAC CE, what are the bit lengths of Target Configuration ID and Timing Advance Command, and what does the value FFF in Timing Advance Command indicate?
- **Expected Answer:** In the LTM Cell Switch Command MAC CE, Target Configuration ID is 3 bits (equal to ltm-CandidateId minus 1) and Timing Advance Command is 12 bits. A Timing Advance Command value of FFF indicates that no valid timing adjustment is available for the PTAG of the LTM target cell; any other value indicates the TA index and that the UE can skip the Random Access procedure for this LTM cell switch.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.321 (Rel-18) clause(s) 6.1.3.75`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-044` — `TS 38.321` (`Rel-18`), Clause `6.1.3.75`, Chunk `384b2783-b441-5446-ae97-897fe486d42f`:

  > The LTM Cell Switch Command MAC CE is identified by MAC subheader with eLCID as specified in Table 6.2.1-1b. It has a variable size with following fields (Figure 6.1.3.75-1):
  > -	R: Reserved bit, set to 0;
  > -	Target Configuration ID: This field indicates the index of candidate target configuration to apply for LTM cell switch, corresponding to ltm-CandidateId minus 1 as specified in TS 38.331 [5]. The length of the field is 3 bits;
  > -	Timing Advance Command: This field indicates whether the TA is valid for the LTM target cell (i.e. the SpCell corresponding to the target configuration indicated by Target Configuration ID field). If the value of this field is set to FFF, this field indicates that no valid timing adjustment is available for the PTAG of the LTM target cell; otherwise, this field indicates the index value TA used to control the amount of timing adjustment that the MAC entity has to apply in TS 38.213 [6], and that the UE can skip the Random Access procedure for this LTM cell switch. If tag-Id-ptr is configured for the TCI state indicated by the UL TCI state ID field, if present, or by the TCI state ID field otherwise, in the LTM target cell and tag-Id-ptr is set to value n1, this field indicates the TA for the TAG indicated by the tag2-Id of the LTM target cell; otherwise, this field indicates the TA for the TAG indicated by the tag-id of the LTM target cell. The length of the field is 12 bits;

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-044_C1` | `entailed` | In the LTM Cell Switch Command MAC CE, Target Configuration ID is 3 bits (corresponding to ltm-CandidateId minus 1) and Timing Advance Command is 12 bits. | LTM Cell Switch Command MAC CE | Target Configuration ID / Timing Advance Command lengths | 3 / 12 | bits | — | — |
| `Q-044_C2` | `entailed` | If Timing Advance Command is set to FFF, no valid timing adjustment is available for the PTAG of the LTM target cell; otherwise, it provides the TA index and allows skipping the Random Access procedure for that LTM cell switch. | Timing Advance Command field | special value FFF vs non-FFF | FFF = no valid TA for PTAG | — | LTM target cell | — |

### Q-045 — `entity_relationship` (TS 38.321; Rel-18; clause(s) `5.18.32`)

- **Split:** `test` | **Source Group:** `ts38.321_cl5.18.32` | **Secondary Tags:** `normative`, `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Version Notes:** Rel-18-only NCR access link MAC CE procedure.
- **Question:** In 3GPP TS 38.321 Release 18 clause 5.18.32, how do the gNB, NCR-MT, RRC forwarding resource lists, and NCR-Fwd operate upon reception of an NCR Access Link Beam Indication MAC CE?
- **Expected Answer:** The gNB sends the NCR Access Link Beam Indication MAC CE to indicate forwarding resources for semi-persistent access link transmission between the NCR-node and served UEs. Upon reception, the NCR-node shall apply the configuration signalled in the MAC CE as received by NCR-MT to the forwarding resource lists indicated via RRC and use it to operate NCR-Fwd.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.321 (Rel-18) clause(s) 5.18.32`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-045` — `TS 38.321` (`Rel-18`), Clause `5.18.32`, Chunk `ecb37da8-016e-5883-ba3c-97e418299e6a`:

  > NCR Access Link Beam Indication MAC CE is used by a gNB to indicate to an NCR-node the forwarding resources to be used for the semi-persistent access link transmission between the NCR-node and the UE(s) served by this device.
  > Upon reception of an NCR Access Link Beam Indication MAC CE, the NCR-node shall:
  > -	apply the configuration signalled in the MAC CE as received by NCR-MT to the forwarding resource lists indicated via RRC, and use it to operate the NCR-Fwd.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-045_C1` | `entailed` | A gNB uses the NCR Access Link Beam Indication MAC CE to indicate forwarding resources for semi-persistent access link transmission between an NCR-node and served UEs. | gNB / NCR-node / UE(s) | NCR Access Link Beam Indication MAC CE | — | — | semi-persistent access link transmission | — |
| `Q-045_C2` | `entailed` | Upon receiving the NCR Access Link Beam Indication MAC CE, the NCR-node shall apply the configuration received by NCR-MT to the RRC-indicated forwarding resource lists to operate NCR-Fwd. | NCR-node / NCR-MT / NCR-Fwd | RRC forwarding resource lists application | — | — | upon reception of NCR Access Link Beam Indication MAC CE | shall |

### Q-046 — `entity_relationship` (TS 38.323; Rel-18; clause(s) `5.15`)

- **Split:** `test` | **Source Group:** `ts38.323_cl5.15` | **Secondary Tags:** `conditional`, `normative`, `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Version Notes:** Rel-18-only delay status reporting data volume calculation.
- **Question:** In 3GPP TS 38.323 Release 18 clause 5.15, when PDCP duplication is activated for a radio bearer, how does the transmitting PDCP entity differentiate delay-critical PDCP data volume indications to the MAC entity of the primary RLC entity versus non-primary activated RLC entities?
- **Expected Answer:** When PDCP duplication is activated for the RB, the transmitting PDCP entity shall indicate the delay-critical PDCP data volume (including PDCP Control PDUs) to the MAC entity associated with the primary RLC entity, while indicating the delay-critical PDCP data volume excluding PDCP Control PDUs to the MAC entity associated with the RLC entity other than the primary RLC entity activated for PDCP duplication.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.323 (Rel-18) clause(s) 5.15`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-046` — `TS 38.323` (`Rel-18`), Clause `5.15`, Chunk `3f3f940d-ccc3-5495-b270-37dc50418f47`:

  > For the purpose of MAC delay status reporting, the transmitting PDCP entity shall consider the following as delay-critical PDCP data volume:
  > -	the delay-critical PDCP SDUs for which no PDCP Data PDUs have been constructed;
  > -	the PDCP Data PDUs that contain the delay-critical PDCP SDUs and have not been submitted to lower layers;
  > -	the PDCP Control PDUs;
  > -	for AM DRBs, the PDCP SDUs to be retransmitted according to clause 5.1.2 and clause 5.13;
  > -	for AM DRBs, the PDCP Data PDUs to be retransmitted according to clause 5.5.
  > The transmitting PDCP entity provides a delay-critical indication for the PDCP Data PDU to lower layers when:
  > -	the PDCP Data PDU has already been submitted to lower layers and the corresponding PDCP SDU becomes a delay-critical PDCP SDU; or
  > -	the PDCP Data PDU is submitted to lower layers and the corresponding PDCP SDU is already a delay-critical PDCP SDU.
  > If the transmitting PDCP entity is associated with at least two RLC entities, when indicating the delay-critical PDCP data volume to a MAC entity for DSR triggering and Buffer Size calculation (as specified in TS 38.321 [4]), the transmitting PDCP entity shall:
  > -	if the PDCP duplication is activated for the RB:
  > -	indicate the delay-critical PDCP data volume to the MAC entity associated with the primary RLC entity;
  > -	indicate the delay-critical PDCP data volume excluding the PDCP Control PDU to the MAC entity associated with the RLC entity other than the primary RLC entity activated for PDCP duplication;

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-046_C1` | `entailed` | When PDCP duplication is activated, the transmitting PDCP entity shall indicate the delay-critical PDCP data volume to the MAC entity associated with the primary RLC entity. | transmitting PDCP entity -> primary RLC MAC entity | delay-critical PDCP data volume | full delay-critical PDCP data volume | — | PDCP duplication activated for the RB | shall |
| `Q-046_C2` | `entailed` | When PDCP duplication is activated, the transmitting PDCP entity shall indicate the delay-critical PDCP data volume excluding the PDCP Control PDU to the MAC entity associated with an activated non-primary RLC entity. | transmitting PDCP entity -> non-primary activated RLC MAC entity | delay-critical PDCP data volume | excluding PDCP Control PDU | — | PDCP duplication activated for the RB | shall |

### Q-047 — `entity_relationship` (TS 38.321; Rel-18; clause(s) `5.22.1.12`)

- **Split:** `test` | **Source Group:** `ts38.321_cl5.22.1.12` | **Secondary Tags:** `conditional`, `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Version Notes:** Rel-18-only sidelink PRS resource request procedure.
- **Question:** In 3GPP TS 38.321 Release 18 clause 5.22.1.12, what triggers SL-PRS transmission, and which entities handle generating the SL-PRS Resource Request MAC CE versus triggering a Scheduling Request when UL-SCH resources cannot accommodate it?
- **Expected Answer:** SL-PRS transmission can be triggered by lower-layer signalling from the peer UE or the UE's own upper layers. When an SL-PRS Resource Request is triggered and not cancelled, if UL-SCH resources for a new transmission can accommodate the SL-PRS Resource Request MAC CE plus its subheader after LCP, the MAC entity instructs the Multiplexing and Assembly entity to generate that MAC CE; otherwise, the MAC entity triggers a Scheduling Request for it.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.321 (Rel-18) clause(s) 5.22.1.12`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-047` — `TS 38.321` (`Rel-18`), Clause `5.22.1.12`, Chunk `6ac2b230-533c-5957-82b5-7d3f203bf0d1`:

  > SL-PRS transmission can be triggered either by lower layer signalling from the peer UE or the UE's own upper layers. The SL-PRS Resource Request procedure is used to provide gNB with information about the triggered SL-PRS transmission.
  > The MAC entity shall, if Sidelink resource allocation scheme 1 for SL-PRS transmission is configured:
  > 1>	if aperiodic SL-PRS is triggered:
  > 2>	trigger the SL-PRS Resource Request.
  > The MAC entity shall:
  > 1>	if SL-PRS Resource Request is triggered and not cancelled:
  > 2>	if UL-SCH resources are available for a new transmission and these UL-SCH resources can accommodate the SL-PRS Resource Request MAC CE plus its subheader as a result of logical channel prioritization:
  > 3>	instruct the Multiplexing and Assembly entity to generate the SL-PRS Resource Request MAC CE.
  > 2>	else:
  > 3>	trigger a Scheduling Request for the SL-PRS Resource Request MAC CE as specified in clause 5.4.4.
  > The triggered SL-PRS Resource Request may be cancelled when SL grant can accommodate all the pending aperiodic SL-PRS transmissions. The triggered SL-PRS Resource Request shall be cancelled when a MAC PDU is transmitted and this PDU includes a SL-PRS Resource Request MAC CE that indicates request for all the pending aperiodic SL-PRS transmission(s) since the last transmission of the MAC CE.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-047_C1` | `entailed` | SL-PRS transmission can be triggered either by lower-layer signalling from the peer UE or by the UE's own upper layers. | peer UE / UE upper layers | SL-PRS transmission trigger | peer UE lower-layer signalling or own upper layers | — | — | — |
| `Q-047_C2` | `entailed` | When SL-PRS Resource Request is triggered and not cancelled, the MAC entity instructs the Multiplexing and Assembly entity to generate the MAC CE if UL-SCH resources can accommodate it plus its subheader; otherwise the MAC entity triggers a Scheduling Request. | MAC entity / Multiplexing and Assembly entity | SL-PRS Resource Request MAC CE vs SR | — | — | UL-SCH resources accommodate MAC CE + subheader vs not | shall |

### Q-048 — `conditional_requirement` (TS 38.213; Rel-18; clause(s) `22.2`)

- **Split:** `test` | **Source Group:** `ts38.213_cl22.2` | **Secondary Tags:** `normative`, `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Version Notes:** Rel-18-only RACH-less handover dynamic-grant PUSCH rule.
- **Question:** In 3GPP TS 38.213 Release 18 clause 22.2, if ssb-Index or tci-StateID is provided in RACH-LessHO for dynamic-grant PUSCH transmission, what quasi co-location properties may the UE assume for PDCCH DM-RS antenna ports?
- **Expected Answer:** If ssb-Index or tci-StateID is provided in RACH-LessHO, the UE may assume that the DM-RS antenna port associated with PDCCH receptions for scheduling initial PUSCH transmission and the indicated SS/PBCH block or DL RS configured by the TCI state are quasi co-located with respect to average gain and quasi co-location 'typeA' or 'typeD' properties.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.213 (Rel-18) clause(s) 22.2`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-048` — `TS 38.213` (`Rel-18`), Clause `22.2`, Chunk `949c21e3-7e4b-579e-aae1-b389401be41d`:

  > If ssb-Index or tci-StateID is provided in RACH-LessHO, the UE may assume that the DM-RS antenna port associated with the PDCCH receptions for scheduling initial PUSCH transmission and the SS/PBCH block indicated by ssb-Index or the DL RS configured by a TCI state associated with tci-StateID are quasi co-located with respect to average gain and quasi co-location 'typeA' or 'typeD' properties.
  > Annex A (informative):
  > Change history

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-048_C1` | `entailed` | If ssb-Index or tci-StateID is provided in RACH-LessHO, the UE may assume PDCCH DM-RS for scheduling initial PUSCH and the indicated SSB or TCI-state DL RS are quasi co-located with respect to average gain and typeA or typeD properties. | UE | PDCCH DM-RS QCL properties | average gain and typeA or typeD | — | ssb-Index or tci-StateID provided in RACH-LessHO | may |

### Q-049 — `conditional_requirement` (TS 38.322; Rel-17, Rel-18; clause(s) `5.5`)

- **Split:** `test` | **Source Group:** `ts38.322_cl5.5` | **Secondary Tags:** `release_version_sensitive`, `missing_release_qualifier`
- **Sufficiency / Expected Behavior:** `ambiguous` -> `partial_answer` | **Version Diff:** `True` | **Status:** `draft_unverified`
- **Version Notes:** Rel-17 -> Rel-18 addition in TS 38.322 clause 5.5 adding delay-critical RLC data volume for MAC delay status reporting.
- **Question:** Under 3GPP TS 38.322 clause 5.5, does RLC data volume calculation define a separate delay-critical RLC data volume for MAC delay status reporting?
- **Expected Answer:** Ambiguous without a release qualifier due to Rel-17 -> Rel-18 specification evolution: TS 38.322 Rel-17 clause 5.5 specifies only standard RLC data volume for MAC buffer status reporting (plus triggered STATUS PDU size estimation). TS 38.322 Rel-18 clause 5.5 adds a separate 'delay-critical RLC data volume' category for MAC delay status reporting and counts estimated STATUS PDU size toward both RLC data volume and delay-critical RLC data volume.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.322 (Rel-17, Rel-18) clause(s) 5.5`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-049_R17` — `TS 38.322` (`Rel-17`), Clause `5.5`, Chunk `fe37c432-949f-523d-b32d-bbf248eaf2bb`:

  > For the purpose of MAC buffer status reporting, the UE shall consider the following as RLC data volume:
  > -	RLC SDUs and RLC SDU segments that have not yet been included in an RLC data PDU;
  > -	RLC data PDUs that are pending for initial transmission;
  > -	RLC data PDUs that are pending for retransmission (RLC AM).
  > In addition, if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, the UE shall estimate the size of the STATUS PDU that will be transmitted in the next transmission opportunity, and consider this as part of RLC data volume.

- `EV-049_R18` — `TS 38.322` (`Rel-18`), Clause `5.5`, Chunk `9b519db3-42e1-52a0-97b1-f8ce999719ba`:

  > For the purpose of MAC buffer status reporting, the UE shall consider the following as RLC data volume:
  > -	RLC SDUs and RLC SDU segments that have not yet been included in an RLC data PDU;
  > -	RLC data PDUs that are pending for initial transmission;
  > -	RLC data PDUs that are pending for retransmission (RLC AM).
  > For the purpose of MAC delay status reporting, the UE shall consider the following as delay-critical RLC data volume:
  > -	delay-critical RLC SDUs and delay-critical RLC SDU segments that have not yet been included in an RLC data PDU;
  > -	RLC data PDUs pending for initial transmission, and containing a delay-critical RLC SDU or a delay-critical RLC SDU segment;
  > -	RLC data PDUs that are pending for retransmission (RLC AM).
  > In addition, if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, the UE shall estimate the size of the STATUS PDU that will be transmitted in the next transmission opportunity, and consider this as part of RLC data volume for MAC buffer status reporting and as part of delay-critical RLC data volume for MAC delay status reporting.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-049_C1` | `entailed` | In Rel-17 TS 38.322 clause 5.5, the UE calculates only RLC data volume for MAC buffer status reporting (and considers triggered STATUS PDU size part of RLC data volume), without delay-critical RLC data volume. | UE | RLC data volume categories | RLC data volume only | — | Rel-17 | shall |
| `Q-049_C2` | `entailed` | In Rel-18 TS 38.322 clause 5.5, the UE additionally considers delay-critical RLC data volume for MAC delay status reporting and counts triggered STATUS PDU size toward both MAC buffer status reporting and MAC delay status reporting. | UE | delay-critical RLC data volume | RLC data volume + delay-critical RLC data volume | — | Rel-18 MAC delay status reporting | shall |

### Q-050 — `conditional_requirement` (TS 38.321; Rel-18; clause(s) `5.18.36`)

- **Split:** `test` | **Source Group:** `ts38.321_cl5.18.36` | **Secondary Tags:** `normative`, `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Version Notes:** Rel-18-only LTM candidate cell TCI states activation/deactivation.
- **Question:** In 3GPP TS 38.321 Release 18 clause 5.18.36, under what three conditions are TCI states of LTM candidate cell(s) deactivated by the network or UE?
- **Expected Answer:** In clause 5.18.36: (1) the network deactivates TCI state(s) for one LTM candidate cell by omitting its TCI state ID field(s) in the Candidate Cell TCI States Activation/Deactivation MAC CE; (2) the UE shall deactivate all TCI states of an LTM candidate cell upon (re-)configuration of any TCI state of that LTM candidate cell; and (3) the UE shall deactivate all TCI states of all configured LTM candidate cells for the corresponding cell group after reconfiguration with sync not triggered by LTM.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.321 (Rel-18) clause(s) 5.18.36`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-050` — `TS 38.321` (`Rel-18`), Clause `5.18.36`, Chunk `b57d0cbe-92da-5ed1-b507-7d990b074df6`:

  > The network may activate and deactivate the TCI states of LTM candidate cell(s) configured in CandidateTCI-State and CandidateTCI-UL-State by sending the Candidate Cell TCI States Activation/Deactivation MAC CE described in clause 6.1.3.76. The network deactivates the TCI state(s) for one LTM candidate cell by not including the corresponding TCI state ID field(s) in the Candidate Cell TCI States Activation/Deactivation MAC CE. The UE shall deactivate all TCI states of an LTM candidate cell upon (re-)configuration of any TCI state of the LTM candidate cell. The UE shall deactivate all TCI states of all configured LTM candidate cells for the corresponding cell group after reconfiguration with sync that is not triggered by LTM.
  > The MAC entity shall:
  > 1>	if the MAC entity receives a Candidate Cell TCI States Activation/Deactivation MAC CE on a Serving Cell:
  > 2>	indicate to lower layers the information regarding the Candidate Cell TCI States Activation/Deactivation MAC CE.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-050_C1` | `entailed` | The network deactivates TCI state(s) for one LTM candidate cell by not including the corresponding TCI state ID field(s) in the Candidate Cell TCI States Activation/Deactivation MAC CE. | network | LTM candidate cell TCI state deactivation | — | — | omitting TCI state ID field(s) in Candidate Cell TCI States Activation/Deactivation MAC CE | — |
| `Q-050_C2` | `entailed` | The UE shall deactivate all TCI states of an LTM candidate cell upon (re-)configuration of any TCI state of that LTM candidate cell, and deactivate all TCI states of all configured LTM candidate cells for the corresponding cell group after non-LTM reconfiguration with sync. | UE | LTM candidate cell TCI states deactivation | all TCI states deactivated | — | upon TCI state (re-)configuration of candidate cell, or after non-LTM reconfiguration with sync | shall |

### Q-051 — `normative_modality` (TS 38.331; Rel-18; clause(s) `5.10.2.2`)

- **Split:** `test` | **Source Group:** `ts38.331_cl5.10.2.2` | **Secondary Tags:** `conditional`, `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Version Notes:** Rel-18-only MBS multicast MCCH initiation and non-delta rule.
- **Question:** In 3GPP TS 38.331 Release 18 clause 5.10.2.2, when is applying multicast MCCH information acquisition optional ('may') versus mandatory ('shall') for a UE in RRC_INACTIVE, and is delta configuration applicable?
- **Expected Answer:** A UE configured to receive MBS multicast services in RRC_INACTIVE 'may' apply multicast MCCH information acquisition upon receiving GroupPaging in the paging message, whereas a UE receiving MBS multicast data in RRC_INACTIVE 'shall' apply it upon receiving a multicast MCCH information change notification. Delta configuration is not applicable: the procedure overwrites any stored multicast MCCH information and the UE discontinues using any field absent in multicast MCCH information.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.331 (Rel-18) clause(s) 5.10.2.2`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-051` — `TS 38.331` (`Rel-18`), Clause `5.10.2.2`, Chunk `f1676247-e181-5609-ae89-eb01cafd0c0f`:

  > If configured to receive MBS multicast services in RRC_INACTIVE, a UE applies the multicast MCCH information acquisition procedure for PTM configuration update and upon selection to a new cell (i.e., different from the cell where the UE was configured to receive multicast in RRC_CONNECTED) providing SIB24 or reselection to a cell providing SIB24 (except in case the UE is aware that the multicast sessions that the UE has joined are not available for RRC_INACTIVE in the new cell) and may apply the multicast MCCH information acquisition procedure upon receiving GroupPaging in the paging message. A UE that is receiving MBS multicast data in RRC_INACTIVE shall apply the multicast MCCH information acquisition procedure upon receiving a notification that the multicast MCCH information has changed.
  > NOTE:	It is up to UE implementation how to address a possibility of the UE missing a multicast MCCH change notification.
  > Unless explicitly stated otherwise in the procedural specification, the multicast MCCH information acquisition procedure overwrites any stored multicast MCCH information as specified in 5.10.1.1, i.e. delta configuration is not applicable for multicast MCCH information and the UE discontinues using a field if it is absent in multicast MCCH information.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-051_C1` | `entailed` | A UE configured to receive MBS multicast services in RRC_INACTIVE may apply the multicast MCCH information acquisition procedure upon receiving GroupPaging in the paging message. | UE in RRC_INACTIVE | multicast MCCH information acquisition | — | — | upon receiving GroupPaging in the paging message | may |
| `Q-051_C2` | `entailed` | A UE receiving MBS multicast data in RRC_INACTIVE shall apply the multicast MCCH information acquisition procedure upon receiving a multicast MCCH change notification, and delta configuration is not applicable because stored multicast MCCH information is overwritten. | UE in RRC_INACTIVE | multicast MCCH change notification and delta configuration | delta config not applicable (overwrites stored info) | — | upon multicast MCCH change notification | shall |

### Q-052 — `normative_modality` (TS 38.321; Rel-18; clause(s) `5.18.33`)

- **Split:** `test` | **Source Group:** `ts38.321_cl5.18.33` | **Secondary Tags:** `entity`, `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Version Notes:** Rel-18-only Enhanced Unified TCI States MAC CE.
- **Question:** In 3GPP TS 38.321 Release 18 clause 5.18.33, what distinguishes the network's optional ('may') use of the Enhanced Unified TCI States Activation/Deactivation MAC CE from the MAC entity's mandatory ('shall') action upon receiving it?
- **Expected Answer:** The network 'may' activate and deactivate configured unified TCI states (which are initially deactivated upon upper-layer (re-)configuration and after reconfiguration with sync) by sending the Enhanced Unified TCI States Activation/Deactivation MAC CE, whereas upon receiving it on a Serving Cell the MAC entity 'shall' indicate the MAC CE information to lower layers.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.321 (Rel-18) clause(s) 5.18.33`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-052` — `TS 38.321` (`Rel-18`), Clause `5.18.33`, Chunk `21f2c8b9-06f7-5781-be15-00f6fc7b010b`:

  > The network may activate and deactivate the configured unified TCI states of a Serving Cell or a set of Serving Cells configured in simultaneousU-TCI-UpdateList1, simultaneousU-TCI-UpdateList2, simultaneousU-TCI-UpdateList3 or simultaneousU-TCI-UpdateList4 by sending the Enhanced Unified TCI States Activation/Deactivation MAC CE described in clause 6.1.3.70 and 6.1.3.71. The configured unified TCI states are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
  > The MAC entity shall:
  > 1>	if the MAC entity receives an Enhanced Unified TCI States Activation/Deactivation MAC CE on a Serving Cell:
  > 2>	indicate to lower layers the information regarding the Enhanced Unified TCI States Activation/Deactivation MAC CE.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-052_C1` | `entailed` | The network may activate and deactivate configured unified TCI states of a Serving Cell or simultaneousU-TCI-UpdateList set by sending the Enhanced Unified TCI States Activation/Deactivation MAC CE. | network | unified TCI states activation/deactivation | — | — | initially deactivated after (re-)config and sync reconfig | may |
| `Q-052_C2` | `entailed` | Upon receiving an Enhanced Unified TCI States Activation/Deactivation MAC CE on a Serving Cell, the MAC entity shall indicate the information regarding that MAC CE to lower layers. | MAC entity | lower-layer indication | — | — | upon receiving Enhanced Unified TCI States Activation/Deactivation MAC CE on a Serving Cell | shall |

### Q-053 — `normative_modality` (TS 38.322; Rel-17; clause(s) `5.2.2.1.1`)

- **Split:** `test` | **Source Group:** `ts38.322_cl5.2.2.1.1` | **Secondary Tags:** `conditional`, `entity`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Question:** According to 3GPP TS 38.322 Release 17 clause 5.2.2.1.1, what mandatory rules govern how a transmitting UM RLC entity sets the UMD PDU Sequence Number and increments TX_Next?
- **Expected Answer:** When submitting a UMD PDU to lower layer, the transmitting UM RLC entity shall set the SN of the UMD PDU to TX_Next if the UMD PDU contains a segment of an RLC SDU, and shall increment TX_Next by one if the UMD PDU contains a segment that maps to the last byte of an RLC SDU.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.322 (Rel-17) clause(s) 5.2.2.1.1`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-053` — `TS 38.322` (`Rel-17`), Clause `5.2.2.1.1`, Chunk `7b1ef0e2-7a4c-5a87-aa75-a2723d303d09`:

  > [5.2.2.1 Transmit operations]
  > [5.2.2 UM data transfer]
  > 
  > When submitting a UMD PDU to lower layer, the transmitting UM RLC entity shall:
  > -	if the UMD PDU contains a segment of an RLC SDU, set the SN of the UMD PDU to TX_Next;
  > -	if the UMD PDU contains a segment that maps to the last byte of an RLC SDU, then increment TX_Next by one.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-053_C1` | `entailed` | When submitting a UMD PDU containing a segment of an RLC SDU, the transmitting UM RLC entity shall set the SN of the UMD PDU to TX_Next. | transmitting UM RLC entity | UMD PDU SN | TX_Next | — | UMD PDU contains a segment of an RLC SDU | shall |
| `Q-053_C2` | `entailed` | If the UMD PDU contains a segment mapping to the last byte of an RLC SDU, the transmitting UM RLC entity shall increment TX_Next by one. | transmitting UM RLC entity | TX_Next increment | 1 | — | UMD PDU contains a segment mapping to the last byte of an RLC SDU | shall |

### Q-054 — `multi_clause_reasoning` (TS 38.323; Rel-18; clause(s) `5.16.1, 6.3.15`)

- **Split:** `test` | **Source Group:** `ts38.323_cl5.16.1_cl6.3.15` | **Secondary Tags:** `numeric_parameter`, `conditional`, `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Version Notes:** Rel-18-only PDCP SN gap report transmit procedure and FDC field definition.
- **Question:** Combining 3GPP TS 38.323 Release 18 clauses 5.16.1 and 6.3.15, when does the transmitting PDCP entity trigger an uplink PDCP SN gap report, what is the bit length and meaning of the FDC field, and what limits the Discard Bitmap length?
- **Expected Answer:** For UM/AM DRBs configured with sn-GapReport, the transmitting PDCP entity triggers a PDCP SN gap report when PDCP SDU(s) are discarded per clause 5.3 without having been submitted by any RLC entity to lower layers while at least one stored PDCP SDU has a larger COUNT value. FDC is a 32-bit field set to the smallest COUNT value among those discarded PDCP SDUs. When multiple SDUs are discarded, the Discard Bitmap length is rounded up to the next multiple of 8 bits, capped where the resulting PDCP Control PDU size reaches 9000 bytes, whichever comes first.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.323 (Rel-18) clause(s) 5.16.1, 6.3.15`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-054_A` — `TS 38.323` (`Rel-18`), Clause `5.16.1`, Chunk `4fb9387f-8f19-5176-97b2-fd1b9fac95b2`:

  > [5.16 SN gap report]
  > 
  > 
  > For UM DRBs and AM DRBs configured by upper layers to send a PDCP SN gap report in the uplink (sn-GapReport in TS 38.331 [3]), the transmitting PDCP entity shall trigger a PDCP SN gap report when:
  > -	PDCP SDU(s) are discarded as specified in clause 5.3; and
  > -	there is at least one stored PDCP SDU(s) which is associated with a COUNT value larger than the COUNT value associated to the discarded PDCP SDU(s); and
  > -	the discarded PDCP SDU(s) have not been submitted by any RLC entity to lower layers.
  > If a PDCP SN gap report is triggered for these discarded PDCP SDU(s), the transmitting PDCP entity shall:
  > -	compile a PDCP SN gap report as indicated below by:
  > -	setting the FDC field to the smallest COUNT value among the COUNT values associated with these discarded PDCP SDU(s);
  > -	if more than one PDCP SDU is discarded:
  > -	allocating a Discard Bitmap field of length in bits equal to the number of COUNT values from and not including the first of these discarded PDCP SDU(s) up to and including the last of these discarded PDCP SDU(s), rounded up to the next multiple of 8, or up to and including a PDCP SDU for which the resulting PDCP Control PDU size is equal to 9000 bytes, whichever comes first;
  > -	setting in the discard bitmap field as '1' for these discarded PDCP SDU(s);
  > -	setting in the discard bitmap field as '0' for all other PDCP SDU(s).
  > -	submit the PDCP SN gap report to lower layers as specified in clause 5.2.1 for Uu interface.
  > NOTE:	It is up to UE implementation how to limit the frequency of PDCP SN gap reporting.

- `EV-054_B` — `TS 38.323` (`Rel-18`), Clause `6.3.15`, Chunk `3378d41c-5cbe-55c7-8365-9fee247936c5`:

  > Length: 32 bits
  > First discarded COUNT. This field indicates the smallest COUNT value among the COUNT value(s) associated with the discarded PDCP SDU(s).

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-054_C1` | `entailed` | For UM and AM DRBs configured with sn-GapReport, the transmitting PDCP entity triggers a PDCP SN gap report when discarded PDCP SDU(s) were not submitted by any RLC entity to lower layers and at least one stored PDCP SDU has a larger COUNT value. | transmitting PDCP entity | PDCP SN gap report trigger | — | — | UM/AM DRBs with sn-GapReport, unsubmitted discarded SDU(s), and stored SDU with larger COUNT | shall |
| `Q-054_C2` | `entailed` | The FDC (First discarded COUNT) field has a length of 32 bits and is set to the smallest COUNT value among the discarded PDCP SDU(s). | FDC field | length and value | 32 | bits | smallest COUNT among discarded PDCP SDUs | — |
| `Q-054_C3` | `entailed` | When more than one PDCP SDU is discarded, the Discard Bitmap length is rounded up to the next multiple of 8 bits, or truncated so the resulting PDCP Control PDU size reaches 9000 bytes, whichever comes first. | Discard Bitmap field | maximum PDCP Control PDU size | 9000 | bytes | multiple discarded SDUs (or next multiple of 8 bits) | shall |

### Q-055 — `multi_clause_reasoning` (TS 38.323; Rel-18; clause(s) `5.16.2, 6.3.16`)

- **Split:** `test` | **Source Group:** `ts38.323_cl5.16.2_cl6.3.16` | **Secondary Tags:** `conditional`, `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Version Notes:** Rel-18-only PDCP SN gap report receive procedure and Discard Bitmap field.
- **Question:** Combining 3GPP TS 38.323 Release 18 clauses 5.16.2 and 6.3.16, how are bits indexed in the Discard Bitmap field (including minimum length), and how does the receiving PDCP entity update RX_NEXT, RX_DELIV, and t-Reordering upon receiving a PDCP SN gap report?
- **Expected Answer:** The Discard Bitmap has a variable length that can be 0 bits, and the Nth bit position is N (first bit position is 1). Upon receiving a PDCP SN gap report, the receiving PDCP entity considers SDUs with Discard Bitmap bit '1' or COUNT equal to FDC as discarded; updates RX_NEXT to largest discarded COUNT + 1 if RX_NEXT <= last discarded COUNT (when RX_DELIV <= largest discarded COUNT); delivers consecutive stored SDUs starting from RX_DELIV + 1 if RX_DELIV equals a discarded COUNT and updates RX_DELIV; stops/resets t-Reordering if RX_DELIV >= RX_REORD; and if t-Reordering is not running and RX_DELIV < RX_NEXT, sets RX_REORD = RX_NEXT and starts t-Reordering.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.323 (Rel-18) clause(s) 5.16.2, 6.3.16`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-055_A` — `TS 38.323` (`Rel-18`), Clause `5.16.2`, Chunk `037142cf-4baa-5e53-a06a-a8a6158c4efe`:

  > At reception of a PDCP SN gap report from lower layers, the receiving PDCP entity shall:
  > -	consider each PDCP SDU, if any, with the bit in the discard bitmap set to '1', or with the associated COUNT value equal to the value of FDC field as discarded;
  > -	if RX_DELIV is less than or equal to the largest COUNT value associated with the discarded PDCP SDUs:
  > -	if RX_NEXT <= COUNT value associated with the last discarded PDCP SDU indicated in the PDCP SN gap report:
  > -	update RX_NEXT to the largest COUNT value associated with the discarded PDCP SDU + 1;
  > -	if RX_DELIV is equal to any COUNT value associated with the discarded PDCP SDU(s):
  > -	deliver to upper layers in ascending order of the associated COUNT value after performing header decompression, if not decompressed before:
  > -	all stored PDCP SDU(s) with consecutively associated COUNT values starting from COUNT = RX_DELIV + 1, where consecutively associated COUNT value(s) include COUNT value(s) of both the stored PDCP SDU(s) and PDCP SDU(s) which are considered as discarded;
  > -	update RX_DELIV to the COUNT value of the first PDCP SDU which has not been delivered to upper layers and is not considered as discarded, with COUNT value > RX_DELIV;
  > -	if t-Reordering is running, and if RX_DELIV >= RX_REORD:
  > -	stop and reset t-Reordering;
  > -	if t-Reordering is not running (includes the case when t-Reordering is stopped due to actions above), and RX_DELIV < RX_NEXT:
  > -	update RX_REORD to RX_NEXT;
  > -	start t-Reordering.

- `EV-055_B` — `TS 38.323` (`Rel-18`), Clause `6.3.16`, Chunk `3d5437b6-a33c-5cd7-b5b3-479cdec7606f`:

  > Length: Variable. The length of the discard bitmap field can be 0.
  > This field indicates which SDUs are discarded and which SDUs are not discarded in the transmitting PDCP entity. The bit position of the Nth bit in the Discard Bitmap is N, i.e., the bit position of the first bit in the Discard Bitmap is 1.
  > Table 6.3.16-1 Discard Bitmap

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-055_C1` | `entailed` | The Discard Bitmap has variable length that can be 0, with the Nth bit at 1-indexed bit position N. | Discard Bitmap field | length and bit indexing | variable (can be 0); 1-indexed | bits | — | — |
| `Q-055_C2` | `entailed` | Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT and RX_NEXT <= last discarded COUNT, the receiving PDCP entity shall update RX_NEXT to the largest discarded COUNT + 1. | receiving PDCP entity | RX_NEXT update | largest discarded COUNT + 1 | — | RX_DELIV <= largest discarded COUNT and RX_NEXT <= last discarded COUNT | shall |
| `Q-055_C3` | `entailed` | After updating RX_DELIV upon receiving a PDCP SN gap report, if t-Reordering is running and RX_DELIV >= RX_REORD the receiving PDCP entity stops and resets t-Reordering; if t-Reordering is not running and RX_DELIV < RX_NEXT it sets RX_REORD = RX_NEXT and starts t-Reordering. | receiving PDCP entity | t-Reordering / RX_REORD | — | — | RX_DELIV >= RX_REORD (stop/reset) vs not running and RX_DELIV < RX_NEXT (start) | shall |

### Q-056 — `multi_clause_reasoning` (TS 38.213, TS 38.321; Rel-18; clause(s) `21, 5.18.35`)

- **Split:** `test` | **Source Group:** `ts38.213_cl21_ts38.321_cl5.18.35` | **Secondary Tags:** `conditional`, `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Version Notes:** Rel-18-only cross-spec LTM cell switch procedure.
- **Question:** Combining 3GPP TS 38.213 Release 18 clause 21 and TS 38.321 Release 18 clause 5.18.35, what happens to previously activated candidate-cell TCI states after receiving an LTM Cell Switch Command MAC CE, and under what timing-advance conditions is a RACH-less LTM cell switch considered ongoing?
- **Expected Answer:** Per TS 38.213 clause 21, after reception of an LTM Cell Switch Command MAC CE, previously activated TCI states not indicated by the MAC CE are deactivated. Per TS 38.321 clause 5.18.35, after MAC reset is performed, a RACH-less LTM cell switch is considered ongoing either if the MAC CE's Timing Advance Command value is not FFF or if the UE is configured with UE-based TA measurement and successfully measures the target SpCell TA (and if associated with the SCG, the MAC entity indicates to upper layers to skip Random Access).
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.213, TS 38.321 (Rel-18) clause(s) 21, 5.18.35`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-056_213A` — `TS 38.213` (`Rel-18`), Clause `21`, Chunk `515bcdf1-df95-58f4-930a-1aa232a24f58`:

  > A UE can be indicated, by LTM-Config, candidate cells and SS/PBCH blocks per candidate cell for the UE to obtain synchronization and measure corresponding L1-RSRPs [10, TS 38.133]. A Candidate Cell TCI States Activation/Deactivation MAC CE can activate TCI states, provided by CandidateTCI-State or/and CandidateTCI-UL-State, associated with SS/PBCH blocks or TRS of corresponding candidate cells [11, TS 38.321]. The RS index for obtaining the candidate cell downlink pathloss estimate is provided by pathlossReferenceRS-Id in the CandidateTCI-State or CandidateTCI-UL-State. If the Candidate Cell TCI States Activation/Deactivation MAC CE activates TCI states, an LTM Cell Switch Command MAC CE can indicate a TCI state from the activated TCI states; otherwise, the LTM Cell Switch Command MAC CE can activate and indicate a TCI state, provided by CandidateTCI-State or/and CandidateTCI-UL-State. After reception of the LTM Cell Switch Command MAC CE, activated TCI states that are not indicated by the MAC CE are deactivated. The UE is provided configurations by ltm-CSI-ReportConfigToAddModList for reporting L1-RSRP measurements [6, TS 38.214] that include a number of candidate cells and a number of SS/PBCH blocks per candidate cell from the number of candidate cells.

- `EV-056_213B` — `TS 38.213` (`Rel-18`), Clause `21`, Chunk `0be4dc5e-9f1a-5db2-b9e3-ea5588347b26`:

  > If ltm-UE-MeasuredTA-ID of a candidate cell and ltm-ServingCellUE-MeasuredTA-ID of the serving cell are provided to a UE and have same value, the UE estimates based on the UE implementation a timing advance to apply from a first transmission on the candidate cell that is after the reception of a cell switch command for the candidate cell when the condition defined in clause 5.18.35 of [11, TS 38.321] is satisfied.
  > A UE can be provided configurations, by EarlyUL-SyncConfig, for PRACH transmission parameters for each of the candidate cells. The UE can be triggered a PRACH transmission on a candidate cell by a PDCCH order that the UE receives on a serving cell and includes an indication of the candidate cell for the PRACH transmission [4, TS 38.212]. If the serving cell and the candidate cell operate in a same frequency range and the UE would have transmissions that overlap in time, or that are in a same slot with respect to the smallest SCS configuration between the SCS configuration for the UL BWP with the PRACH and the SCS configuration for the UL BWP with the PUSCH/PUCCH/SRS transmissions when the serving cell and the candidate cell operate in a same frequency band, or when a gap between a first or last symbol of a PRACH transmission to the candidate cell is less than 𝑁 symbols from a last or first symbol, respectively, of an UL transmission to the serving cell, where  is defined in Clause 8.1, the UE

- `EV-056_321A` — `TS 38.321` (`Rel-18`), Clause `5.18.35`, Chunk `b497f3fe-a43d-5614-8e19-b509febf7e83`:

  > The network may instruct the UE to perform LTM cell switch procedure by sending the LTM Cell Switch Command MAC CE described in clause 6.1.3.75.
  > The MAC entity shall:
  > 1>	if the MAC entity receives an LTM Cell Switch Command MAC CE on a Serving Cell:
  > 2>	indicate to upper layers that the LTM cell switch procedure is triggered and the Target Configuration ID included in the LTM Cell Switch Command MAC CE;
  > 2>	if the MAC reset operation as specified in clause 5.12 is performed, as requested by upper layers:
  > 3>	if Timing Advance Command value (hexa-decimal) is not set as FFF:
  > 4>	process the received Timing Advance Command (see clause 5.2);
  > 4>	consider the RACH-less LTM cell switch to be ongoing;
  > 4>	if the MAC entity is associated with the SCG:
  > 5>	indicate to upper layers to skip the Random Access procedure for this LTM cell switch.
  > 3>	else if the UE is configured with UE-based Timing Advance measurement as specified in TS 38.331 [5] and the UE has successfully measured the Timing Advance for the SpCell of the indicated LTM target configuration:
  > 4>	process the measured Timing Advance (see clause 5.2);
  > 4>	consider the RACH-less LTM cell switch to be ongoing.
  > 4>	if the MAC entity is associated with the SCG:
  > 5>	indicate to upper layers to skip the Random Access procedure for this LTM cell switch.
  > 3>	indicate to lower layers the information regarding the TCI state information included in the LTM Cell Switch Command MAC CE.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-056_C1` | `entailed` | Per TS 38.213 clause 21, after reception of an LTM Cell Switch Command MAC CE, activated TCI states not indicated by the MAC CE are deactivated. | UE | activated TCI states not indicated by LTM Cell Switch Command MAC CE | deactivated | — | after reception of LTM Cell Switch Command MAC CE | — |
| `Q-056_C2` | `entailed` | Per TS 38.321 clause 5.18.35, when MAC reset is performed, a RACH-less LTM cell switch is considered ongoing if Timing Advance Command is not FFF or else if the UE has successfully performed UE-based TA measurement for the target SpCell. | MAC entity | RACH-less LTM cell switch ongoing condition | TA != FFF or valid UE-based TA measurement | — | after MAC reset requested by upper layers | shall |
| `Q-056_C3` | `entailed` | During a RACH-less LTM cell switch when the MAC entity is associated with the SCG, the MAC entity shall indicate to upper layers to skip the Random Access procedure for that LTM cell switch. | MAC entity (SCG) | Random Access skip indication | skip Random Access procedure | — | RACH-less LTM cell switch and MAC entity associated with SCG | shall |

### Q-057 — `multi_clause_reasoning` (TS 38.212; Rel-18; clause(s) `8.3.1.2, 8.4.1.4`)

- **Split:** `test` | **Source Group:** `ts38.212_cl8.3.1.2_cl8.4.1.4` | **Secondary Tags:** `entity`, `numeric_parameter`, `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `sufficient` -> `answer` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Version Notes:** Rel-18-only 1st-stage vs 2nd-stage SCI formats for sidelink positioning.
- **Question:** Combining 3GPP TS 38.212 Release 18 clauses 8.3.1.2 and 8.4.1.4, how do SCI format 1-B and SCI format 2-D differ in Sidelink PRS resource pool applicability, Source ID / Embedded SCI fields, and SL PRS request triggering parameters?
- **Expected Answer:** SCI format 1-B is a 1st-stage SCI format on PSCCH used to schedule SL PRS for a dedicated SL PRS resource pool (carrying a 3-bit Priority field, 12- or 24-bit Source ID, and 1-bit SL PRS request conditioned on sl-SCI-basedSL-PRS-TxTriggerSCI1-B). In contrast, SCI format 2-D is a 2nd-stage SCI format on PSSCH used for PSSCH decoding and SL PRS scheduling for a shared SL PRS resource pool (carrying an SL PRS resource ID, 1-bit SL PRS request conditioned on sl-SCI-basedSL-PRS-TxTriggerSCI2-D, and a 2-bit Embedded SCI format field with its payload).
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.212 (Rel-18) clause(s) 8.3.1.2, 8.4.1.4`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-057_1B` — `TS 38.212` (`Rel-18`), Clause `8.3.1.2`, Chunk `504ae0cf-e290-5137-9874-1aa821bffd4d`:

  > SCI format 1-B is used for the scheduling of SL PRS for a dedicated SL PRS resource pool.
  > The following information is transmitted by means of the SCI format 1-B:
  > -	Priority - 3 bits as specified in clause 5.7 of [12, TS 23.586] and clause 5.22 of [8, TS 38.321]. Value '000' of Priority field corresponds to priority value '1', value '001' of Priority field corresponds to priority value '2', and so on.
  > -	Source ID – 12 or 24 bits determined by higher layer parameter sl-SRC-ID-LenDedicatedSL-PRS-RP, as defined in clause 16.4A of [5, TS 38.213].
  > -	Destination ID – 24 bits as defined in clause 16.4A of [5, TS 38.213].
  > -	Cast type indicator – 2 bits as defined in Table 8.3.1.2-1 and in clause 16.4A of [5, TS 38.213].
  > -	Resource reservation period –  bits as defined in clause 16.4A of [5, TS 38.213], where  is the number of entries in the higher layer parameter sl-PRS-ResourceReservePeriodList, if higher layer parameter sl-PRS-ResourceReservePeriodList is configured; 0 bit otherwise.
  > -	Time resource assignment – 5 bits when the value of the higher layer parameter sl-MaxNumPerReserveDedicatedSL-PRS-RP is configured to 2; otherwise 9 bits when the value of the higher layer parameter sl-MaxNumPerReserveDedicatedSL-PRS-RP is configured to 3, as defined in clause 8.2.4.2A of [6, TS 38.214].

- `EV-057_1B2` — `TS 38.212` (`Rel-18`), Clause `8.3.1.2`, Chunk `73805959-dbf2-579c-b2f8-b306552ea394`:

  > -	Resource ID indication –bits when the value of the higher layer parameter sl-MaxNumPerReserveDedicatedSL-PRS-RP is configured to 2; otherwise  bits when the value of the higher layer parameter sl-MaxNumPerReserveDedicatedSL-PRS-RP is configured to 3. The value  is the total number of SL PRS resources within a slot in a dedicated SL PRS resource pool and provided by the higher layer parameter sl-PRS-ResourcesDedicatedSL-PRS-RP.
  > -	SL PRS request – 1 bit as defined in clause 8.4.4 of [6, TS 38.214] when the higher layer parameter sl-SCI-basedSL-PRS-TxTriggerSCI1-B is provided; 0 bit otherwise.
  > -	Reserved –  bits as configured by higher layer parameter sl-NumReservedBitsSCI1B-DedicatedSL-PRS-RP, with value set to zero.
  > Table 8.3.1.2-1: Cast type indicator

- `EV-057_2D` — `TS 38.212` (`Rel-18`), Clause `8.4.1.4`, Chunk `44f81964-1c9f-5459-9400-654175e87289`:

  > SCI format 2-D is used for the decoding of PSSCH and the scheduling of SL PRS for a shared SL PRS resource pool.
  > The following information is transmitted by means of the SCI format 2-D:
  > -	SL PRS resource ID -bits, where the value  is the total number of SL PRS resource IDs within a slot in a shared SL PRS resource pool and provided by the higher layer parameter sl-PRS-ResourcesSharedSL-PRS-RP.
  > -	SL PRS request – 1 bit as defined in clause 8.4.4 of [6, TS 38.214] when the higher layer parameter sl-SCI-basedSL-PRS-TxTriggerSCI2-D is provided; 0 bit otherwise.
  > -	Embedded SCI format - 2 bits. This field indicates the embedded SCI format as defined in Table 8.4.1.4-1.
  > -	Embedded SCI format payload - number of bits determined according to Table 8.4.1.4-1. This field is set to the associated payload of the embedded SCI format indicated by the ‘Embedded SCI format’ field as defined in Table 8.4.1.4-1.
  > Table 8.4.1.4-1: Embedded SCI format and payload

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-057_C1` | `entailed` | SCI format 1-B schedules SL PRS for a dedicated SL PRS resource pool, including a 3-bit Priority field, 12- or 24-bit Source ID, and 1-bit SL PRS request when sl-SCI-basedSL-PRS-TxTriggerSCI1-B is provided. | SCI format 1-B | resource pool type and Priority / Source ID / SL PRS request widths | dedicated pool; 3 / 12 or 24 / 1 | bits | sl-SCI-basedSL-PRS-TxTriggerSCI1-B provided for SL PRS request | — |
| `Q-057_C2` | `entailed` | SCI format 2-D is used for decoding PSSCH and scheduling SL PRS for a shared SL PRS resource pool, including a 2-bit Embedded SCI format field and 1-bit SL PRS request when sl-SCI-basedSL-PRS-TxTriggerSCI2-D is provided. | SCI format 2-D | resource pool type and Embedded SCI / SL PRS request widths | shared pool; 2 / 1 | bits | sl-SCI-basedSL-PRS-TxTriggerSCI2-D provided for SL PRS request | — |

### Q-058 — `insufficient_evidence` (TS 38.331; Rel-18; clause(s) `5.10.3.3`)

- **Split:** `test` | **Source Group:** `ts38.331_cl5.10.3.3` | **Secondary Tags:** `cross_spec_external_reference`, `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `insufficient` -> `abstain` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Version Notes:** Rel-18-only multicast MRB release clause referencing external TS 37.324.
- **Question:** In 3GPP TS 38.331 Release 18 clause 5.10.3.3, what exact SDAP entity release actions and QFI-to-DRB mapping cleanup are defined in TS 37.324 clause 5.1.2 when an associated SDAP entity has no remaining MRB?
- **Expected Answer:** Insufficient evidence in the indexed corpus: TS 38.331 clause 5.10.3.3 states that the UE releases the SDAP entity 'as specified in TS 37.324 [24] clause 5.1.2', but TS 37.324 is not included in the corpus.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.331 (Rel-18) clause(s) 5.10.3.3`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-058` — `TS 38.331` (`Rel-18`), Clause `5.10.3.3`, Chunk `ac406758-bd2f-5a05-93e6-fb7155c1b5d1`:

  > Upon release of a multicast MRB, the UE shall:
  > 1>	release the PDCP entity, RLC entity as well as the related MAC and physical layer configuration;
  > 1>	if the SDAP entity associated with the corresponding mbs-SessionId has no associated MRB:
  > 2>	release the SDAP entity, as specified in TS 37.324 [24] clause 5.1.2;
  > 2>	indicate the release of the user plane resources for the mbs-SessionId to upper layers.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-058_C1` | `not_stated` | TS 38.331 Release 18 clause 5.10.3.3 delegates the SDAP entity release actions to TS 37.324 clause 5.1.2, which is absent from the indexed corpus. | SDAP entity | SDAP release procedure | — | — | delegated to external TS 37.324 clause 5.1.2 | shall |

### Q-059 — `insufficient_evidence` (TS 38.213; Rel-18; clause(s) `16.2.5`)

- **Split:** `test` | **Source Group:** `ts38.213_cl16.2.5` | **Secondary Tags:** `cross_spec_external_reference`, `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `insufficient` -> `abstain` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Version Notes:** Rel-18-only sidelink CA power control referencing external TS 38.101-1.
- **Question:** In 3GPP TS 38.213 Release 18 clause 16.2.5, what is the exact configured maximum UE output power threshold (in dBm) defined in TS 38.101-1 when overlapping multi-carrier S-SS/PSBCH block transmissions exceed the total power limit?
- **Expected Answer:** Insufficient evidence in the indexed corpus: TS 38.213 clause 16.2.5 references TS 38.101-1 for the total UE maximum output power threshold without stating a numerical dBm value, and TS 38.101-1 is not in the corpus.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.213 (Rel-18) clause(s) 16.2.5`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-059` — `TS 38.213` (`Rel-18`), Clause `16.2.5`, Chunk `647ba0c6-8a19-5d2b-9604-9dda2d1428cb`:

  > If a UE is configured for sidelink operation on multiple carriers, the UE applies the synchronization procedures in Clause 16.1 on each of the multiple carriers [12, TS 38.331].
  > If a UE would transmit S-SS/PSBCH blocks on multiple carriers, the UE determines a power for each S-SS/PSBCH block transmission as described in Clause 16.2.0. If the UE would transmit S-SS/PSBCH blocks that would overlap in time on respective carriers and a total power for the transmissions of the S-SS/PSBCH blocks would exceed  [8-1, TS 38.101-1], the UE autonomously reduces a power for one or more of the S-SS/PSBCH blocks transmissions so that a resulting total power would not exceed .

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-059_C1` | `not_stated` | TS 38.213 Release 18 clause 16.2.5 defers the maximum UE output power limit for multi-carrier S-SS/PSBCH transmissions to TS 38.101-1, which is outside the indexed corpus. | UE | maximum output power threshold for S-SS/PSBCH | — | dBm | delegated to external TS 38.101-1 | — |

### Q-060 — `insufficient_evidence` (TS 38.214; Rel-18; clause(s) `5.1.6.5.2`)

- **Split:** `test` | **Source Group:** `ts38.214_cl5.1.6.5.2` | **Secondary Tags:** `cross_spec_external_reference`, `release_version_sensitive`
- **Sufficiency / Expected Behavior:** `insufficient` -> `abstain` | **Version Diff:** `False` | **Status:** `draft_unverified`
- **Version Notes:** Rel-18-only carrier phase positioning clause referencing external TS 38.215.
- **Question:** In 3GPP TS 38.214 Release 18 clause 5.1.6.5.2, what is the physical-layer mathematical formula specified in TS 38.215 for computing DL Reference Signal Carrier Phase Difference (RSCPD)?
- **Expected Answer:** Insufficient evidence in the indexed corpus: TS 38.214 clause 5.1.6.5.2 describes higher-layer reporting of DL RSCPD in nr-RSCPD and references TS 38.215 for the physical-layer measurement definition, but TS 38.215 is not in the corpus.
- **Verification Checklist:** `[ ] Confirmed against original 3GPP TS 38.214 (Rel-18) clause(s) 5.1.6.5.2`

**Source Passages (Verbatim Corpus Chunks):**

- `EV-060` — `TS 38.214` (`Rel-18`), Clause `5.1.6.5.2`, Chunk `f8b254c3-ae9b-56e2-a8ba-8e5f23cc53c1`:

  > For DL UE positioning measurement reporting in higher layer parameter NR-DL-TDOA-SignalMeasurementInformation, the UE may be configured to report the DL Reference Signal Carrier Phase Difference (RSCPD) [7, TS 38.215] measurement in higher layer parameter nr-RSCPD along with the DL RSTD measurement. When the UE reports RSCPD measurements, the reference nr-DL-PRS-ReferenceInfo is the same as the one reported, for the RSTD measurements. For DL UE positioning measurement reporting in higher layer parameter NR-Multi-RTT-SignalMeasurementInformation, the UE may be configured to report the DL Reference Signal Carrier Phase (RSCP) measurement [7, TS 38,215] in higher layer parameter nr-RSCP along with the UE Rx-Tx time difference measurement. When the UE reports DL RSCPD measurement(s) along with DL RSTD measurement(s) or DL RSCP measurement(s) along with UE Rx-Tx time difference measurement(s), the DL RSCPD and/or DL RSCP measurement(s) should be measured from a single DL PRS positioning frequency layer. For a UE in RRC_CONNECTED state, DL RSCP/RSCPD measurements are measured within the configured measurement gap.

**Atomic Gold Claims & Structured Attributes:**

| Claim ID | Support Label | Claim Text | Entity | Parameter | Value | Unit | Condition | Modality |
|---|---|---|---|---|---|---|---|---|
| `Q-060_C1` | `not_stated` | TS 38.214 Release 18 clause 5.1.6.5.2 references TS 38.215 for the DL Reference Signal Carrier Phase Difference (RSCPD) measurement definition rather than specifying its physical-layer formula in TS 38.214. | UE | DL RSCPD physical-layer measurement definition | — | — | delegated to external TS 38.215 | may |

