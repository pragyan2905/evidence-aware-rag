# Fresh Calibration Benchmark Review Package (`20` Revised Questions, `draft_unverified`)

> **Status:** `draft_unverified` — awaiting final human approval. Zero verifier predictions included.

---

## `FCAL-001` — `TS 38.211` / `Rel-17, Rel-18` / `cl.8.4.1.6.2`
- **Question:** In Rel-17, from what information is the sidelink PRS sequence ID derived if higher layers do not provide it?
- **Expected Answer:** Insufficient evidence in indexed Rel-17. The supplied passage is from Rel-18.
- **Labels:** `category=insufficient_evidence` | `evidence_sufficiency=insufficient` | `expected_behavior=abstain` | `version_difference=True` | `annotation_status=draft_unverified`
- **Gold Claims & Attributes:**
  - `FCAL-001_C1` (`not_stated`): Indexed Rel-17 corpus provides insufficient evidence for sidelink PRS sequence ID derivation; the supplied clause is from Rel-18.
    - `attributes`: `{'entity': 'sidelink PRS sequence ID', 'parameter': 'derivation source', 'value': None, 'unit': None, 'condition': 'if not provided by higher layers', 'modality': None}`
- **Verbatim Quote:** `is the sidelink PRS sequence ID, which, if not provided by higher layers, is obtained from the decimal representation of the CRC`
- **Corpus Evidence:**
  - `EV-FCAL-001` (`TS 38.211`, `Rel-18`, `cl.8.4.1.6.2`):
```text
The sequence  is defined by
where the pseudo-random sequence  is defined in clause 5.2.1. The pseudo-random sequence generator shall be initialised with
where
-	 is the slot number within the radio frame
-	 is the OFDM symbol number within the slot to which the sequence is mapped
-	 is the sidelink PRS sequence ID, which, if not provided by higher layers, is obtained from the decimal representation of the CRC for the sidelink control information mapped to the PSCCH associated with the SL PRS according to  with  and  given by clause 7.3.2 in [4, TS 38.212].
```

---

## `FCAL-002` — `TS 38.213` / `Rel-17, Rel-18` / `cl.9.3.1`
- **Question:** In Rel-17, what do UTO-UCI bitmap values 0 and 1 indicate for a corresponding CG-PUSCH transmission occasion?
- **Expected Answer:** Insufficient evidence in indexed Rel-17. The supplied definition is from Rel-18.
- **Labels:** `category=insufficient_evidence` | `evidence_sufficiency=insufficient` | `expected_behavior=abstain` | `version_difference=True` | `annotation_status=draft_unverified`
- **Gold Claims & Attributes:**
  - `FCAL-002_C1` (`not_stated`): Indexed Rel-17 corpus provides insufficient evidence for UTO-UCI bitmap values 0 and 1; the supplied definition is from Rel-18.
    - `attributes`: `{'entity': 'UE', 'parameter': 'UTO-UCI bitmap values 0 and 1', 'value': None, 'unit': None, 'condition': None, 'modality': None}`
- **Verbatim Quote:** `If the UE is provided nrofBitsInUTO-UCI with value equal to  in configuredGrantConfig of a CG-PUSCH configuration, the UE multiplexes UTO-UCI represented by a bitmap`
- **Corpus Evidence:**
  - `EV-FCAL-002` (`TS 38.213`, `Rel-18`, `cl.9.3.1`):
```text
If the UE is provided nrofBitsInUTO-UCI with value equal to  in configuredGrantConfig of a CG-PUSCH configuration, the UE multiplexes UTO-UCI represented by a bitmap of  bits in each CG-PUSCH transmission for the CG-PUSCH configuration. The  bits of UTO-UCI, , have a one-to-one mapping to  subsequent CG-PUSCH TOs of the CG-PUSCH configuration in ascending order of start time. For unpaired spectrum operation, the  subsequent CG-PUSCH TOs exclude invalid ones where a UE does not transmit a PUSCH due to collision of the PUSCH with DL symbol(s) indicated by tdd-UL-DL-ConfigurationCommon or tdd-UL-DL-ConfigurationDedicated if provided, or with symbol(s) of an SS/PBCH block with index provided by ssb-PositionsInBurst, based on the procedures in Clause 11.1. A bit value of '0' indicates that the UE may transmit CG-PUSCH, and a bit value of '1' indicates that the UE will not transmit CG-PUSCH, in a corresponding CG-PUSCH TO. When the UE indicates by UTO-UCI a value of '1' for a CG-PUSCH TO, the UE continues to indicate the value of '1' for the CG-PUSCH TO by UTO-UCI multiplexed in subsequent CG-PUSCH transmissions, and the UE does not transmit CG-PUSCH in the CG-PUSCH TO.
10	UE procedure for receiving control information
If the UE is configured with a SCG, the UE shall apply the procedures described in this clause for both MCG and SCG except for PDCCH monitoring in Type0/0A/0B/2/2A -PDCCH CSS sets where the UE is not required to apply the procedures in this clause for the SCG
-	When the procedures are applied for MCG, the terms 'secondary cell', 'secondary cells' , 'serving cell', 'serving cells' in this clause refer to secondary cell, secondary cells, serving cell, serving cells belonging to the MCG respectively.
-	When the procedures are applied for SCG, the terms 'secondary cell', 'secondary cells', 'serving cell', 'serving cells' in this clause refer to secondary cell, secondary cells (not including PSCell), serving cell, serving cells belonging to the SCG respectively. The term 'primary cell' in this clause refers to the PSCell of the SCG.
```

---

## `FCAL-003` — `TS 38.214` / `Rel-17, Rel-18` / `cl.5.1.6.5.3`
- **Question:** In Rel-17, which higher-layer parameter provides linkage information between DL PRS resource sets for positioning bandwidth aggregation?
- **Expected Answer:** Insufficient evidence in indexed Rel-17. The supplied linkage parameter is documented in Rel-18.
- **Labels:** `category=insufficient_evidence` | `evidence_sufficiency=insufficient` | `expected_behavior=abstain` | `version_difference=True` | `annotation_status=draft_unverified`
- **Gold Claims & Attributes:**
  - `FCAL-003_C1` (`not_stated`): Indexed Rel-17 corpus provides insufficient evidence for the DL PRS bandwidth-aggregation linkage parameter; the supplied parameter nr-DL-PRS-AggregationInfo is documented in Rel-18.
    - `attributes`: `{'entity': 'UE', 'parameter': 'DL PRS bandwidth aggregation linkage parameter', 'value': None, 'unit': None, 'condition': None, 'modality': None}`
- **Verbatim Quote:** `the UE expects to be configured with linkage information, via higher layer parameter nr-DL-PRS-AggregationInfo, between DL PRS resource sets across DL PRS positioning frequency layers.`
- **Corpus Evidence:**
  - `EV-FCAL-003` (`TS 38.214`, `Rel-18`, `cl.5.1.6.5.3`):
```text
When the UE is expected to perform aggregated measurements for bandwidth aggregation across DL PRS positioning frequency layers, the UE expects to be configured with linkage information, via higher layer parameter nr-DL-PRS-AggregationInfo, between DL PRS resource sets across DL PRS positioning frequency layers. For the linked DL PRS resource sets, the UE is expected to be configured with the same values of dl-PRS-QCL-Info, dl-PRS-Periodicity-and-ResourceSetSlotOffset, dl-PRS-NumSymbols, dl-PRS-ResourceTimeGap, dl-PRS-ResourceRepetitionFactor, dl-PRS-ResourceSymbolOffset, dl-PRS-MutingBitRepetitionFactor, dl-PRS-SubcarrierSpacing, dl-PRS-CyclicPrefix, dl-PRS-CombSizeN, dl-PRS-ResourcePower, NR-MutingPattern, and NR-DL-PRS-SFN0-Offset, and the UE is expected to be configured with DL PRS resources that maintain uniformly spaced DL PRS RE pattern within a symbol across aggregated DL PRS positioning frequency layers. The UE assumes that DL PRS resources across the linked DL PRS resource sets which satisfy the above conditions are linked for bandwidth aggregation, and the UE may assume phase continuity on the DL PRS resources on same symbol(s); otherwise, the UE does not assume that PRS resources from the linked DL PRS resource sets are linked for bandwidth aggregation.
The UE may be indicated by the network that aggregated DL PRS resource set(s) can be used as the reference for the aggregated DL RSTD, DL PRS-RSRP, DL PRS-RSRPP, and UE Rx-Tx time difference measurements.
The UE may be configured to measure and report, subject to UE capability, up to 4 aggregated DL RSTD measurement(s) per pair of dl-PRS-ID, from a different pair of aggregated DL PRS resources across two or three DL PRS positioning frequency layers. The UE may report up to 4 RSTD measurements associated with different aggregated DL PRS resources per UE Rx TEG per dl-PRS-ID.
```

---

## `FCAL-004` — `TS 38.211` / `Rel-17` / `cl.4.4.2`
- **Question:** What does `txDirectCurrentLocation` value 3300 indicate for downlink and uplink, and what does uplink value 3301 indicate?
- **Expected Answer:** 3300 indicates that the DC subcarrier lies outside the resource grid. Uplink 3301 indicates that its position is undetermined.
- **Labels:** `category=numeric_parameter` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False` | `annotation_status=draft_unverified`
- **Gold Claims & Attributes:**
  - `FCAL-004_C1` (`entailed`): txDirectCurrentLocation value 3300 indicates that the DC subcarrier is located outside the resource grid.
    - `attributes`: `{'entity': 'txDirectCurrentLocation', 'parameter': 'value 3300 meaning', 'value': 'outside the resource grid', 'unit': None, 'condition': None, 'modality': None}`
  - `FCAL-004_C2` (`entailed`): txDirectCurrentLocation value 3301 indicates that the position of the DC subcarrier in the uplink is undetermined.
    - `attributes`: `{'entity': 'txDirectCurrentLocation', 'parameter': 'uplink value 3301 meaning', 'value': 'undetermined', 'unit': None, 'condition': 'in the uplink', 'modality': None}`
- **Verbatim Quote:** `the value 3300 indicates that the DC subcarrier is located outside the resource grid, and the value 3301 indicates that the position of the DC subcarrier in the uplink is undetermined.`
- **Corpus Evidence:**
  - `EV-FCAL-004` (`TS 38.211`, `Rel-17`, `cl.4.4.2`):
```text
For each numerology and carrier, a resource grid of  subcarriers and  OFDM symbols is defined, starting at common resource block  indicated by higher-layer signalling. There is one set of resource grids per transmission direction (uplink, downlink, or sidelink) with the subscript set to DL, UL, and SL for downlink, uplink, and sidelink, respectively. When there is no risk for confusion, the subscript  may be dropped. There is one resource grid for a given antenna port , subcarrier spacing configuration , and transmission direction (downlink, uplink, or sidelink). 
For uplink and downlink, the carrier bandwidth  for subcarrier spacing configuration  is given by the higher-layer parameter carrierBandwidth in the SCS-SpecificCarrier IE. The starting position  for subcarrier spacing configuration  is given by the higher-layer parameter offsetToCarrier in the SCS-SpecificCarrier IE.
The frequency location of a subcarrier refers to the center frequency of that subcarrier.
For the downlink, the higher-layer parameter txDirectCurrentLocation in the SCS-SpecificCarrier IE indicates the location of the transmitter DC subcarrier in the downlink for each of the numerologies configured in the downlink. Values in the range 0 – 3299 represent the number of the DC subcarrier and the value 3300 indicates that the DC subcarrier is located outside the resource grid.
For the uplink, the higher-layer parameter txDirectCurrentLocation in the UplinkTxDirectCurrentBWP IE indicates the location of the transmitter DC subcarrier in the uplink for each of the configured bandwidth parts, including whether the DC subcarrier location is offset by 7.5 kHz relative to the center of the indicated subcarrier or not. Values in the range 0 – 3299 represent the number of the DC subcarrier, the value 3300 indicates that the DC subcarrier is located outside the resource grid, and the value 3301 indicates that the position of the DC subcarrier in the uplink is undetermined.
```

---

## `FCAL-005` — `TS 38.212` / `Rel-17` / `cl.6.3.1.1.3`
- **Question:** How many UCI bit sequences are generated when none of the CSI reports has two parts, compared with when at least one report has two parts?
- **Expected Answer:** One sequence in the first case; two sequences in the second.
- **Labels:** `category=conditional_requirement` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False` | `annotation_status=draft_unverified`
- **Gold Claims & Attributes:**
  - `FCAL-005_C1` (`entailed`): When none of the CSI reports for transmission on a PUCCH is of two parts, one UCI bit sequence is generated.
    - `attributes`: `{'entity': 'UCI bit sequence', 'parameter': 'number of sequences generated', 'value': 1, 'unit': None, 'condition': 'if none of the CSI reports is of two parts', 'modality': None}`
  - `FCAL-005_C2` (`entailed`): When at least one of the CSI reports for transmission on a PUCCH is of two parts, two UCI bit sequences are generated.
    - `attributes`: `{'entity': 'UCI bit sequence', 'parameter': 'number of sequences generated', 'value': 2, 'unit': None, 'condition': 'if at least one of the CSI reports is of two parts', 'modality': None}`
- **Verbatim Quote:** `If none of the CSI reports for transmission on a PUCCH is of two parts, the UCI bit sequence  is generated`
- **Corpus Evidence:**
  - `EV-FCAL-005` (`TS 38.212`, `Rel-17`, `cl.6.3.1.1.3`):
```text
If none of the CSI reports for transmission on a PUCCH is of two parts, the UCI bit sequence  is generated according to the following, where :
-	if there is HARQ-ACK for transmission on the PUCCH, the HARQ-ACK bits are mapped to the UCI bit sequence , where  for , the HARQ-ACK bit sequence  is given by Clause 9.1 of [5, TS38.213], and  is number of HARQ-ACK bits; if there is no HARQ-ACK for transmission on the PUCCH, set ;
-	if there is SR for transmission on the PUCCH, set  for , where the SR bit sequence  is given by Clause 9.2.5.1 of [5, TS 38.213]; if there is no SR for transmission on the PUCCH, set ;
-	the CSI fields of all CSI reports, in the order from upper part to lower part in Table 6.3.1.1.2-12, are mapped to the UCI bit sequence  starting with , where  is the number of CSI bits.
If at least one of the CSI reports for transmission on a PUCCH is of two parts, two UCI bit sequences are generated,  and , according to the following, where  and :
-	if there is HARQ-ACK for transmission on the PUCCH, the HARQ-ACK bits are mapped to the UCI bit sequence , where  for , the HARQ-ACK bit sequence  is given by Clause 9.1 of [5, TS38.213], and  is number of HARQ-ACK bits; if there is no HARQ-ACK for transmission on the PUCCH, set ;
-	if there is SR for transmission on the PUCCH, set  for , where the SR bit sequence  is given by Clause 9.2.5.1 of [5, TS 38.213]; if there is no SR for transmission on the PUCCH, set ;
-	the CSI fields of all CSI reports, in the order from upper part to lower part in Table 6.3.1.1.2-13, are mapped to the UCI bit sequence  starting with , where  is the number of CSI bits in CSI part 1 of all CSI reports;
-	the CSI fields of all CSI reports, in the order from upper part to lower part in Table 6.3.1.1.2-14, are mapped to the UCI bit sequence  starting with , where  is the number of CSI bits in CSI part 2 of all CSI reports. If the length of UCI bit sequence  is less than 3 bits, zeros shall be appended to the UCI bit sequence until its length equals 3.
```

---

## `FCAL-006` — `TS 38.213` / `Rel-17` / `cl.8.2`
- **Question:** Which higher-layer parameter determines the length of the random access response window, and what defines the slot duration used?
- **Expected Answer:** `ra-ResponseWindow` provides the length in slots, based on the SCS for the Type1-PDCCH CSS set.
- **Labels:** `category=entity_relationship` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False` | `annotation_status=draft_unverified`
- **Gold Claims & Attributes:**
  - `FCAL-006_C1` (`entailed`): The length of the RAR window in number of slots is provided by higher-layer parameter ra-ResponseWindow.
    - `attributes`: `{'entity': 'RAR window', 'parameter': 'window length parameter', 'value': 'ra-ResponseWindow', 'unit': 'slots', 'condition': None, 'modality': None}`
  - `FCAL-006_C2` (`entailed`): The slot duration for the RAR window is based on the SCS for the Type1-PDCCH CSS set.
    - `attributes`: `{'entity': 'RAR window', 'parameter': 'slot duration basis', 'value': 'SCS for Type1-PDCCH CSS set', 'unit': None, 'condition': None, 'modality': None}`
- **Verbatim Quote:** `The length of the window in number of slots, based on the SCS for Type1-PDCCH CSS set, is provided by ra-ResponseWindow.`
- **Corpus Evidence:**
  - `EV-FCAL-006` (`TS 38.213`, `Rel-17`, `cl.8.2`):
```text
In response to a PRACH transmission, a UE attempts to detect a DCI format 1_0 with CRC scrambled by a corresponding RA-RNTI during a window controlled by higher layers [11, TS 38.321]. The window starts at the first symbol of the earliest CORESET the UE is configured to receive PDCCH for Type1-PDCCH CSS set, as defined in clause 10.1, that is at least one symbol, after the last symbol of the PRACH occasion corresponding to the PRACH transmission, where the symbol duration corresponds to the SCS for Type1-PDCCH CSS set as defined in clause 10.1. If  or , as defined in [4, TS 38.211], is not zero, the window starts after an additional  msec where  is defined in [4, TS 38.211] and  is provided by kmac or  if kmac is not provided. The length of the window in number of slots, based on the SCS for Type1-PDCCH CSS set, is provided by ra-ResponseWindow. 
If the UE detects the DCI format 1_0 with CRC scrambled by the corresponding RA-RNTI and LSBs of a SFN field in the DCI format 1_0, if included and applicable, are same as corresponding LSBs of the SFN where the UE transmitted PRACH, and the UE receives a transport block in a corresponding PDSCH within the window, the UE passes the transport block to higher layers. The higher layers parse the transport block for a random access preamble identity (RAPID) associated with the PRACH transmission. If the higher layers identify the RAPID in RAR message(s) of the transport block, the higher layers indicate an uplink grant to the physical layer. This is referred to as random access response (RAR) UL grant in the physical layer. 
If the UE does not detect the DCI format 1_0 with CRC scrambled by the corresponding RA-RNTI within the window, or if the UE detects the DCI format 1_0 with CRC scrambled by the corresponding RA-RNTI within the window and LSBs of a SFN field in the DCI format 1_0, if included and applicable, are not same as corresponding LSBs of the SFN where the UE transmitted PRACH, or if the UE does not correctly receive the transport block in the corresponding PDSCH within the window, or if the higher layers do not identify the RAPID associated with the PRACH transmission from the UE, the higher layers can indicate to the physical layer to transmit a PRACH. If requested by higher layers, the UE shall be ready to transmit a PRACH no later than  msec after the last symbol of the window, or the last symbol of the PDSCH reception, where  is a time duration of  symbols corresponding to a PDSCH processing time for UE processing capability 1 assuming  corresponds to the smallest SCS configuration among the SCS configurations for the PDCCH carrying the DCI format 1_0, the corresponding PDSCH when additional PDSCH DM-RS is configured, and the corresponding PRACH. For , the UE assumes  [6, TS 38.214]. For a PRACH transmission using 1.25 kHz or 5 kHz SCS, the UE determines  assuming SCS configuration .
```

---

## `FCAL-007` — `TS 38.214` / `Rel-17` / `cl.5.1.2.2`
- **Question:** Which downlink resource allocation types are supported, and which must the UE assume for scheduling grants received using DCI formats 1_0, 4_0 or 4_1?
- **Expected Answer:** Types 0 and 1 are supported. The UE shall assume type 1 for all three listed formats.
- **Labels:** `category=normative_modality` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False` | `annotation_status=draft_unverified`
- **Gold Claims & Attributes:**
  - `FCAL-007_C1` (`entailed`): Both downlink resource allocation type 0 and resource allocation type 1 are supported.
    - `attributes`: `{'entity': 'downlink resource allocation', 'parameter': 'supported types', 'value': 'type 0 and type 1', 'unit': None, 'condition': None, 'modality': None}`
  - `FCAL-007_C2` (`entailed`): The UE shall assume downlink resource allocation type 1 when the scheduling grant is received with DCI format 1_0, 4_0, or 4_1.
    - `attributes`: `{'entity': 'UE', 'parameter': 'assumed resource allocation type', 'value': 'type 1', 'unit': None, 'condition': 'when scheduling grant is received with DCI format 1_0, 4_0, or 4_1', 'modality': 'shall'}`
- **Verbatim Quote:** `Two downlink resource allocation schemes, type 0 and type 1, are supported. The UE shall assume that when the scheduling grant is received with DCI format 1_0, 4_0 or 4_1 then downlink resource allocation type 1 is used.`
- **Corpus Evidence:**
  - `EV-FCAL-007` (`TS 38.214`, `Rel-17`, `cl.5.1.2.2`):
```text
Two downlink resource allocation schemes, type 0 and type 1, are supported. The UE shall assume that when the scheduling grant is received with DCI format 1_0, 4_0 or 4_1 then downlink resource allocation type 1 is used.
If the scheduling DCI is configured to indicate the downlink resource allocation type as part of the 'Frequency domain resource assignment' field by setting a higher layer parameter resourceAllocation in PDSCH-Config to 'dynamicSwitch', for DCI format 1_1 or setting a higher layer parameter resourceAllocationDCI-1-2 in PDSCH-Config to 'dynamicSwitch' for DCI format 1_2 or setting a higher layer parameter resourceAllocation in pdsch-ConfigMulticast to 'dynamicSwitch' for DCI format 4_2, the UE shall use downlink resource allocation type 0 or type 1 as defined by this DCI field. Otherwise the UE shall use the downlink frequency resource allocation type as defined by the higher layer parameter resourceAllocation in PDSCH-Config for DCI format 1_1 or by the higher layer parameter resourceAllocationDCI-1-2 for DCI format 1_2 or by the higher layer parameter resourceAllocation in pdsch-ConfigMulticast for DCI format 4_2.
If a bandwidth part indicator field is not configured in the scheduling DCI or the UE does not support active BWP change via DCI, the RB indexing for downlink type 0 and type 1 resource allocation is determined within the UE's active bandwidth part. If a bandwidth part indicator field is configured in the scheduling DCI and the UE supports active BWP change via DCI, the RB indexing for downlink type 0 and type 1 resource allocation is determined within the UE's bandwidth part indicated by bandwidth part indicator field value in the DCI. The UE shall upon detection of PDCCH intended for the UE determine first the downlink bandwidth part and then the resource allocation within the bandwidth part.
```

---

## `FCAL-008` — `TS 38.321` / `Rel-17` / `cl.4.2.2`
- **Question:** How are the UE's two MAC entities assigned when SCG is configured and when DAPS handover is configured?
- **Expected Answer:** SCG configuration: one for MCG and one for SCG. DAPS handover: one for source cell and one for target cell.
- **Labels:** `category=entity_relationship` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False` | `annotation_status=draft_unverified`
- **Gold Claims & Attributes:**
  - `FCAL-008_C1` (`entailed`): When configured with SCG, the UE has one MAC entity for the MCG and one MAC entity for the SCG.
    - `attributes`: `{'entity': 'UE', 'parameter': 'MAC entity assignment', 'value': 'one for MCG and one for SCG', 'unit': None, 'condition': 'when configured with SCG', 'modality': None}`
  - `FCAL-008_C2` (`entailed`): When configured with DAPS handover, the UE has one MAC entity for the source cell and one MAC entity for the target cell.
    - `attributes`: `{'entity': 'UE', 'parameter': 'MAC entity assignment', 'value': 'one for source cell and one for target cell', 'unit': None, 'condition': 'when configured with DAPS handover', 'modality': None}`
- **Verbatim Quote:** `When the UE is configured with SCG, two MAC entities are configured to the UE: one for the`
- **Corpus Evidence:**
  - `EV-FCAL-008` (`TS 38.321`, `Rel-17`, `cl.4.2.2`):
```text
The MAC entity of the UE handles the following transport channels:
-	Broadcast Channel (BCH);
-	Downlink Shared Channel(s) (DL-SCH);
-	Paging Channel (PCH);
-	Uplink Shared Channel(s) (UL-SCH);
-	Random Access Channel(s) (RACH).
When the UE is configured with SCG, two MAC entities are configured to the UE: one for the MCG and one for the SCG.
When the UE is configured with DAPS handover, two MAC entities are used by the UE: one for the source cell (source MAC entity) and one for the target cell (target MAC entity).
The functions of the different MAC entities in the UE operate independently unless otherwise specified. The timers and parameters used in each MAC entity are configured independently unless otherwise specified. The Serving Cells, C-RNTI, radio bearers, logical channels, upper and lower layer entities, LCGs, and HARQ entities considered by each MAC entity refer to those mapped to that MAC entity unless otherwise specified.
If the MAC entity is configured with one or more SCells, there are multiple DL-SCH and there may be multiple UL-SCH as well as multiple RACH per MAC entity; one DL-SCH, one UL-SCH, and one RACH on the SpCell, one DL-SCH, zero or one UL-SCH and zero or one RACH for each SCell.
If the MAC entity is not configured with any SCell, there is one DL-SCH, one UL-SCH, and one RACH per MAC entity.
Figure 4.2.2-1 illustrates one possible structure of the MAC entity when SCG is not configured and for each MAC entity during DAPS handover.
Figure 4.2.2-1: MAC structure overview
Figure 4.2.2-2 illustrates one possible structure for the MAC entities when MCG and SCG are configured.
Figure 4.2.2-2: MAC structure overview with two MAC entities
In addition, the MAC entity of the UE handles the following transport channel for sidelink:
-	Sidelink Shared Channel (SL-SCH);
-	Sidelink Broadcast Channel (SL-BCH).
```

---

## `FCAL-009` — `TS 38.322` / `Rel-17` / `cl.4.2.1.2.2`
- **Question:** When notified of a transmission opportunity by the lower layer, what segmentation action shall the transmitting UM RLC entity perform?
- **Expected Answer:** Segment RLC SDUs if needed so that corresponding UMD PDUs, with headers updated as needed, fit within the total size indicated by the lower layer.
- **Labels:** `category=conditional_requirement` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False` | `annotation_status=draft_unverified`
- **Gold Claims & Attributes:**
  - `FCAL-009_C1` (`entailed`): When notified of a transmission opportunity by the lower layer, the transmitting UM RLC entity shall segment RLC SDUs if needed so that the corresponding UMD PDUs, with updated RLC headers as needed, fit within the total size indicated by the lower layer.
    - `attributes`: `{'entity': 'transmitting UM RLC entity', 'parameter': 'RLC SDU segmentation', 'value': None, 'unit': None, 'condition': 'when notified of a transmission opportunity by the lower layer', 'modality': 'shall'}`
- **Verbatim Quote:** `When notified of a transmission opportunity by the lower layer, the transmitting UM RLC entity shall segment the RLC SDUs, if needed, so that the corresponding UMD PDUs, with RLC headers updated`
- **Corpus Evidence:**
  - `EV-FCAL-009` (`TS 38.322`, `Rel-17`, `cl.4.2.1.2.2`):
```text
The transmitting UM RLC entity generates UMD PDU(s) for each RLC SDU. It shall include relevant RLC headers in the UMD PDU. When notified of a transmission opportunity by the lower layer, the transmitting UM RLC entity shall segment the RLC SDUs, if needed, so that the corresponding UMD PDUs, with RLC headers updated as needed, fit within the total size of RLC PDU(s) indicated by lower layer.
```

---

## `FCAL-010` — `TS 38.323` / `Rel-17` / `cl.5.14.3`
- **Question:** What is the UDC header size, and where shall it be located if both SDAP and UDC are configured for a DRB?
- **Expected Answer:** 1 byte; after the SDAP header under the specified condition.
- **Labels:** `category=numeric_parameter` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False` | `annotation_status=draft_unverified`
- **Gold Claims & Attributes:**
  - `FCAL-010_C1` (`entailed`): The UDC header size is 1 byte.
    - `attributes`: `{'entity': 'UDC header', 'parameter': 'header size', 'value': 1, 'unit': 'byte', 'condition': None, 'modality': None}`
  - `FCAL-010_C2` (`entailed`): If both SDAP and UDC are configured for a DRB, the UDC header shall be located after the SDAP header.
    - `attributes`: `{'entity': 'UDC header', 'parameter': 'header location', 'value': 'after the SDAP header', 'unit': None, 'condition': 'if both SDAP and UDC are configured for a DRB', 'modality': 'shall'}`
- **Verbatim Quote:** `UDC header (1 byte) is added in UDC compression function followed by UDC data block.`
- **Corpus Evidence:**
  - `EV-FCAL-010` (`TS 38.323`, `Rel-17`, `cl.5.14.3`):
```text
UDC header (1 byte) is added in UDC compression function followed by UDC data block. The UDC header contains the information about whether the current PDCP SDU is compressed by UDC protocol or not. Only the compressed packets are stored in the buffer. The UDC header also contains a reset bit to inform the decompressor that the compression buffer has been reset. The validation bits (checksum) of the compression buffer are also contained in UDC header. Checksum mechanism could be used to resolve miss-match (if any) between the compression and de-compression buffers. If both SDAP and UDC are configured for a DRB, the UDC header shall be located after the SDAP header. Figure 5.14.3-1 shows the location of the UDC header in a PDCP data PDU.
Figure 5.14.3-1: Location of UDC header in a PDCP Data PDU
```

---

## `FCAL-011` — `TS 38.331` / `Rel-17` / `cl.5.2.1`
- **Question:** What are the normal transmission periodicities of MIB and SIB1, and what exception applies to MIB when the SSB period exceeds 80 ms?
- **Expected Answer:** MIB: 80 ms. SIB1: 160 ms. If the SSB period exceeds 80 ms, MIB follows the SSB periodicity.
- **Labels:** `category=numeric_parameter` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False` | `annotation_status=draft_unverified`
- **Gold Claims & Attributes:**
  - `FCAL-011_C1` (`entailed`): The MIB is transmitted on the BCH with a normal periodicity of 80 ms.
    - `attributes`: `{'entity': 'MIB', 'parameter': 'transmission periodicity', 'value': 80, 'unit': 'ms', 'condition': None, 'modality': None}`
  - `FCAL-011_C2` (`entailed`): The SIB1 is transmitted on the DL-SCH with a periodicity of 160 ms.
    - `attributes`: `{'entity': 'SIB1', 'parameter': 'transmission periodicity', 'value': 160, 'unit': 'ms', 'condition': None, 'modality': None}`
  - `FCAL-011_C3` (`entailed`): If the period of SSB is larger than 80 ms, the MIB is transmitted with the same periodicity as that of SSB.
    - `attributes`: `{'entity': 'MIB', 'parameter': 'exception periodicity', 'value': 'same periodicity as SSB', 'unit': None, 'condition': 'if the period of SSB is larger than 80 ms', 'modality': None}`
- **Verbatim Quote:** `the MIB is always transmitted on the BCH with a periodicity of 80 ms`
- **Corpus Evidence:**
  - `EV-FCAL-011` (`TS 38.331`, `Rel-17`, `cl.5.2.1`):
```text
System Information (SI) is divided into the MIB and a number of SIBs and posSIBs where:
-	the MIB is always transmitted on the BCH with a periodicity of 80 ms and repetitions made within 80 ms (TS 38.212 [17], clause 7.1) and it includes parameters that are needed to acquire SIB1 from the cell. The first transmission of the MIB is scheduled in subframes as defined in TS 38.213 [13], clause 4.1 and repetitions are scheduled according to the period of SSB;
NOTE 1:	If the period of SSB is larger than 80 ms, the MIB is transmitted with the same periodicity as that of SSB.
-	the SIB1 is transmitted on the DL-SCH with a periodicity of 160 ms and variable transmission repetition periodicity within 160 ms as specified in TS 38.213 [13], clause 13. The default transmission repetition periodicity of SIB1 is 20 ms but the actual transmission repetition periodicity is up to network implementation. For SSB and CORESET multiplexing pattern 1, SIB1 repetition transmission period is 20 ms. For SSB and CORESET multiplexing pattern 2/3, SIB1 transmission repetition period is the same as the SSB period (TS 38.213 [13], clause 13). SIB1 includes information regarding the availability and scheduling (e.g. mapping of SIBs to SI message, periodicity, SI-window size) of other SIBs with an indication whether one or more SIBs are only provided on-demand and, in that case, the configuration needed by the UE to perform the SI request. SIB1 is cell-specific SIB;
-	SIBs other than SIB1 and posSIBs are carried in SystemInformation (SI) messages, which are transmitted on the DL-SCH. Only SIBs or posSIBs having the same periodicity can be mapped to the same SI message. SIBs and posSIBs are mapped to different SI messages, i.e. an SI message contains either only SIBs or only posSIBs. Each SI message is transmitted within periodically occurring time domain windows (referred to as SI-windows with same length for all SI messages). Each SI message is associated with an SI-window and the SI-windows of different SI messages do not overlap. That is, within one SI-window only the corresponding SI message is transmitted. An SI message may be repeated with the same content a number of times within the SI-window. Any SIB or posSIB except SIB1 can be configured to be cell specific or area specific, using an indication in SIB1. The cell specific SIB is applicable only within a cell that provides the SIB while the area specific SIB is applicable within an area referred to as SI area, which consists of one or several cells and is identified by systemInformationAreaID;
```

---

## `FCAL-012` — `TS 38.211` / `Rel-17` / `cl.4.3.1`
- **Question:** How many subframes are contained in a frame, and which subframes belong to half-frames 0 and 1?
- **Expected Answer:** Ten subframes. Half-frame 0 contains 0–4; half-frame 1 contains 5–9.
- **Labels:** `category=numeric_parameter` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False` | `annotation_status=draft_unverified`
- **Gold Claims & Attributes:**
  - `FCAL-012_C1` (`entailed`): Each frame consists of ten subframes.
    - `attributes`: `{'entity': 'frame', 'parameter': 'number of subframes', 'value': 10, 'unit': 'subframes', 'condition': None, 'modality': None}`
  - `FCAL-012_C2` (`entailed`): Half-frame 0 consists of subframes 0 to 4, and half-frame 1 consists of subframes 5 to 9.
    - `attributes`: `{'entity': 'half-frames 0 and 1', 'parameter': 'subframe ranges', 'value': '0-4 and 5-9', 'unit': None, 'condition': None, 'modality': None}`
- **Verbatim Quote:** `Each frame is divided into two equally-sized half-frames of five subframes each with half-frame 0 consisting of subframes 0 – 4 and half-frame 1 consisting of subframes 5 – 9.`
- **Corpus Evidence:**
  - `EV-FCAL-012` (`TS 38.211`, `Rel-17`, `cl.4.3.1`):
```text
Downlink, uplink, and sidelink transmissions are organized into frames with  duration, each consisting of ten subframes of  duration. The number of consecutive OFDM symbols per subframe is . Each frame is divided into two equally-sized half-frames of five subframes each with half-frame 0 consisting of subframes 0 – 4 and half-frame 1 consisting of subframes 5 – 9.
There is one set of frames in the uplink and one set of frames in the downlink on a carrier. 
Uplink frame number  for transmission from the UE shall start  before the start of the corresponding downlink frame at the UE where
-  and  are given by clause 4.2 of [5, TS 38.213], except for msgA transmission on PUSCH where  shall be used;
-	 given by clause 4.2 of [5, TS 38.213] is derived from the higher-layer parameters ta-Common, ta-CommonDrift, and ta-CommonDriftVariant if configured, otherwise ;
-	 given by clause 4.2 of [5, TS 38.213] is computed by the UE based on UE position and serving-satellite-ephemeris-related higher-layers parameters if configured, otherwise .
Figure 4.3.1-1: Uplink-downlink timing relation.
```

---

## `FCAL-013` — `TS 38.212` / `Rel-17` / `cl.7.3.1`
- **Question:** What shall happen when a DCI format contains fewer than 12 information bits?
- **Expected Answer:** Zeros shall be appended until its payload size equals 12 bits.
- **Labels:** `category=numeric_parameter` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False` | `annotation_status=draft_unverified`
- **Gold Claims & Attributes:**
  - `FCAL-013_C1` (`entailed`): If the number of information bits in a DCI format is less than 12 bits, zeros shall be appended to the DCI format until the payload size equals 12 bits.
    - `attributes`: `{'entity': 'DCI format', 'parameter': 'payload padding', 'value': 12, 'unit': 'bits', 'condition': 'if number of information bits is less than 12 bits', 'modality': 'shall'}`
- **Verbatim Quote:** `If the number of information bits in a DCI format is less than 12 bits, zeros shall be appended to the DCI format until the payload size equals 12.`
- **Corpus Evidence:**
  - `EV-FCAL-013` (`TS 38.212`, `Rel-17`, `cl.7.3.1`):
```text
The DCI formats defined in table 7.3.1-1 are supported.
Table 7.3.1-1: DCI formats
The fields defined in the DCI formats below are mapped to the information bits  to  as follows.
Each field is mapped in the order in which it appears in the description, including the zero-padding bit(s), if any, with the first field mapped to the lowest order information bit  and each successive field mapped to higher order information bits. The most significant bit of each field is mapped to the lowest order information bit for that field, e.g. the most significant bit of the first field is mapped to .
If the number of information bits in a DCI format is less than 12 bits, zeros shall be appended to the DCI format until the payload size equals 12.
The size of each DCI format is determined by the configuration of the corresponding active bandwidth part of the scheduled cell and shall be adjusted as described in clause 7.3.1.0 if necessary.
If a UE is configured with pdsch-HARQ-ACK-CodebookList-r16, pdsch-HARQ-ACK-Codebook is replaced by the relevant entry in pdsch-HARQ-ACK-CodebookList-r16 in this clause.
If a UE is configured with pdsch-HARQ-ACK-CodebookListMulticast-r17, pdsch-HARQ-ACK-Codebook is replaced by the relevant entry in pdsch-HARQ-ACK-CodebookListMulticast-r17 in this clause.
```

---

## `FCAL-014` — `TS 38.213` / `Rel-17` / `cl.11.2`
- **Question:** On detecting DCI format 2_1 for a configured serving cell, what may the UE assume about indicated resources, and which reception is excluded from this indication?
- **Expected Answer:** No transmission to the UE is present in the indicated PRBs and symbols within the relevant monitoring-period resources. The indication does not apply to SS/PBCH block reception.
- **Labels:** `category=conditional_requirement` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False` | `annotation_status=draft_unverified`
- **Gold Claims & Attributes:**
  - `FCAL-014_C1` (`entailed`): When a UE detects DCI format 2_1 for a configured serving cell, the UE may assume that no transmission to the UE is present in the indicated PRBs and symbols from the monitoring-period resources.
    - `attributes`: `{'entity': 'UE', 'parameter': 'resource assumption', 'value': 'no transmission to the UE', 'unit': None, 'condition': 'when UE detects DCI format 2_1 for a configured serving cell', 'modality': 'may'}`
  - `FCAL-014_C2` (`entailed`): The indication of PRBs and symbols from DCI format 2_1 is not applicable to SS/PBCH block reception.
    - `attributes`: `{'entity': 'DCI format 2_1 indication', 'parameter': 'excluded reception', 'value': 'SS/PBCH block reception', 'unit': None, 'condition': None, 'modality': None}`
- **Verbatim Quote:** `The indication by the DCI format 2_1 is not applicable to receptions of SS/PBCH blocks.`
- **Corpus Evidence:**
  - `EV-FCAL-014` (`TS 38.213`, `Rel-17`, `cl.11.2`):
```text
If a UE is provided DownlinkPreemption, the UE is configured with an INT-RNTI provided by int-RNTI for monitoring PDCCH conveying DCI format 2_1 [5, TS 38.212]. The UE is additionally configured with
-	a set of serving cells by int-ConfigurationPerServingCell that includes a set of serving cell indexes provided by corresponding servingCellId and a corresponding set of locations for fields in DCI format 2_1 by positionInDCI
-	an information payload size for DCI format 2_1 by dci-PayloadSize
-	an indication granularity for time-frequency resources by timeFrequencySet
If a UE detects a DCI format 2_1 for a serving cell from the configured set of serving cells, the UE may assume that no transmission to the UE is present in PRBs and in symbols that are indicated by the DCI format 2_1, from a set of PRBs and a set of symbols of the last monitoring period. The indication by the DCI format 2_1 is not applicable to receptions of SS/PBCH blocks. 
The set of PRBs is equal to the active DL BWP as defined in clause 12 and includes  PRBs. 
If a UE detects a DCI format 2_1 in a PDCCH reception in a slot, the set of symbols is the last  symbols prior to the first symbol of the PDCCH reception in the slot where  is the PDCCH monitoring periodicity provided by the value of monitoringSlotPeriodicityAndOffset, as described in clause 10.1,  is the number of symbols per slot,  is the SCS configuration for a serving cell with mapping to a respective field in the DCI format 2_1,  is the SCS configuration of the DL BWP where the UE receives the PDCCH with the DCI format 2_1. If the UE is provided tdd-UL-DL-ConfigurationCommon, symbols indicated as uplink by tdd-UL-DL-ConfigurationCommon are excluded from the last  symbols prior to the first symbol of the PDCCH reception in the slot. The resulting set of symbols includes a number of symbols that is denoted as .
```

---

## `FCAL-015` — `TS 38.214` / `Rel-17` / `cl.5.1.2.2.1`
- **Question:** In downlink resource allocation type 0, how shall RBGs be indexed, how are they ordered in the bitmap, and what does a corresponding bit value of 1 mean?
- **Expected Answer:** Increasing frequency starting from the lowest frequency of the BWP; RBG order mapped from MSB to LSB; bit 1 indicates allocation to the UE.
- **Labels:** `category=normative_modality` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False` | `annotation_status=draft_unverified`
- **Gold Claims & Attributes:**
  - `FCAL-015_C1` (`entailed`): In downlink resource allocation type 0, RBGs shall be indexed in the order of increasing frequency starting at the lowest frequency of the bandwidth part.
    - `attributes`: `{'entity': 'RBGs', 'parameter': 'indexing order', 'value': 'increasing frequency from lowest frequency of BWP', 'unit': None, 'condition': 'in downlink resource allocation type 0', 'modality': 'shall'}`
  - `FCAL-015_C2` (`entailed`): The RBG bitmap order maps RBGs from MSB to LSB, and a bit value of 1 indicates the RBG is allocated to the UE.
    - `attributes`: `{'entity': 'RBG bitmap', 'parameter': 'ordering and bit 1 meaning', 'value': 'MSB to LSB; bit 1 means allocated to the UE', 'unit': None, 'condition': 'in downlink resource allocation type 0', 'modality': None}`
- **Verbatim Quote:** `The RBGs shall be indexed in the order of increasing frequency and starting at the lowest frequency of the bandwidth part.`
- **Corpus Evidence:**
  - `EV-FCAL-015` (`TS 38.214`, `Rel-17`, `cl.5.1.2.2.1`):
```text
In downlink resource allocation of type 0, the resource block assignment information includes a bitmap indicating the Resource Block Groups (RBGs) that are allocated to the scheduled UE where a RBG is a set of consecutive virtual resource blocks defined by higher layer parameter rbg-Size configured by PDSCH-Config and the size of the bandwidth part as defined in Table 5.1.2.2.1-1.
Table 5.1.2.2.1-1: Nominal RBG size P
The total number of RBGs () for a downlink bandwidth part i of size  PRBs is given by , where
-	the size of the first RBG is ,
-	the size of last RBG is  if  and P otherwise,
-	the size of all other RBGs is P.
In downlink resource allocation of type 0 scheduled using a DCI with CRC scrambled by G-RNTI for multicast or G-CS-RNTI, the resource block assignment information bitmap is calculated based on the description above with the following changes: the parameter  is the starting PRB of the CFR,  is the size of the common frequency resource (CFR) and the value of the higher layer parameter rbg-Size is configured by pdsch-ConfigMulticast.
The bitmap is of size bits with one bitmap bit per RBG such that each RBG is addressable. The RBGs shall be indexed in the order of increasing frequency and starting at the lowest frequency of the bandwidth part. The order of RBG bitmap is such that RBG 0 to RBG are mapped from MSB to LSB. The RBG is allocated to the UE if the corresponding bit value in the bitmap is 1, the RBG is not allocated to the UE otherwise.
```

---

## `FCAL-016` — `TS 38.321` / `Rel-17` / `cl.5.1.1`
- **Question:** What restrictions apply to initiating random access on an SCell, and how many random access procedures may be ongoing simultaneously within one MAC entity?
- **Expected Answer:** Initiation shall only occur through a PDCCH order with `ra-PreambleIndex` different from `0b000000`. Only one procedure may be ongoing per MAC entity.
- **Labels:** `category=normative_modality` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False` | `annotation_status=draft_unverified`
- **Gold Claims & Attributes:**
  - `FCAL-016_C1` (`entailed`): The Random Access procedure on an SCell shall only be initiated by a PDCCH order with ra-PreambleIndex different from 0b000000.
    - `attributes`: `{'entity': 'Random Access procedure on an SCell', 'parameter': 'initiation restriction', 'value': 'PDCCH order with ra-PreambleIndex != 0b000000', 'unit': None, 'condition': None, 'modality': 'shall'}`
  - `FCAL-016_C2` (`entailed`): Only one Random Access procedure may be ongoing at any point in time in a MAC entity.
    - `attributes`: `{'entity': 'MAC entity', 'parameter': 'concurrent Random Access procedures', 'value': 1, 'unit': None, 'condition': 'at any point in time', 'modality': None}`
- **Verbatim Quote:** `The Random Access procedure on an SCell shall only be initiated by a PDCCH order with ra-PreambleIndex different from 0b000000.`
- **Corpus Evidence:**
  - `EV-FCAL-016` (`TS 38.321`, `Rel-17`, `cl.5.1.1`):
```text
The Random Access procedure described in this clause is initiated by a PDCCH order, by the MAC entity itself, or by RRC for the events in accordance with TS 38.300 [2]. There is only one Random Access procedure ongoing at any point in time in a MAC entity. The Random Access procedure on an SCell shall only be initiated by a PDCCH order with ra-PreambleIndex different from 0b000000.
NOTE 1:	If a new Random Access procedure is triggered while another is already ongoing in the MAC entity, it is up to UE implementation whether to continue with the ongoing procedure or start with the new procedure (e.g. for SI request).
NOTE 2:	If there was an ongoing Random Access procedure that is triggered by a PDCCH order while the UE receives another PDCCH order indicating the same Random Access Preamble, PRACH mask index and uplink carrier, the Random Access procedure is considered as the same Random Access procedure as the ongoing one and not initialized again.
When a Random Access procedure is initiated, UE selects a set of Random Access resources as specified in clause 5.1.1b and initialises the following parameters for the Random Access procedure according to the values configured by RRC for the selected set of Random Access resources:
-	prach-ConfigurationIndex: the available set of PRACH occasions for the transmission of the Random Access Preamble for Msg1. These are also applicable to the MSGA PRACH if the PRACH occasions are shared between 2-step and 4-step RA types;
-	prach-ConfigurationPeriodScaling-IAB: the scaling factor defined in TS 38.211 [8] and applicable to IAB-MTs, extending the periodicity of the PRACH occasions baseline configuration indicated by prach-ConfigurationIndex;
-	prach-ConfigurationFrameOffset-IAB: the frame offset defined in TS 38.211 [8] and applicable to IAB-MTs, altering the ROs frame defined in the baseline configuration indicated by prach-ConfigurationIndex;
```

---

## `FCAL-017` — `TS 38.322` / `Rel-17` / `cl.4.2.1.2.3`
- **Question:** What actions shall a receiving UM RLC entity perform when it receives UMD PDUs?
- **Expected Answer:** Detect lost RLC SDU segments; reassemble and deliver available RLC SDUs promptly; discard received UMD PDUs that cannot be reassembled because a constituent UMD PDU was lost at lower layers.
- **Labels:** `category=normative_modality` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False` | `annotation_status=draft_unverified`
- **Gold Claims & Attributes:**
  - `FCAL-017_C1` (`entailed`): When a receiving UM RLC entity receives UMD PDUs, it shall detect the loss of RLC SDU segments at lower layers.
    - `attributes`: `{'entity': 'receiving UM RLC entity', 'parameter': 'lost segment detection', 'value': None, 'unit': None, 'condition': 'when it receives UMD PDUs', 'modality': 'shall'}`
  - `FCAL-017_C2` (`entailed`): When a receiving UM RLC entity receives UMD PDUs, it shall reassemble RLC SDUs from the received UMD PDUs and deliver them to upper layer as soon as they are available.
    - `attributes`: `{'entity': 'receiving UM RLC entity', 'parameter': 'SDU reassembly and delivery', 'value': None, 'unit': None, 'condition': 'when it receives UMD PDUs', 'modality': 'shall'}`
  - `FCAL-017_C3` (`entailed`): When a receiving UM RLC entity receives UMD PDUs, it shall discard received UMD PDUs that cannot be reassembled into an RLC SDU due to lower-layer loss of a constituent UMD PDU.
    - `attributes`: `{'entity': 'receiving UM RLC entity', 'parameter': 'unreassemblable UMD PDU discard', 'value': None, 'unit': None, 'condition': 'when it receives UMD PDUs', 'modality': 'shall'}`
- **Verbatim Quote:** `When a receiving UM RLC entity receives UMD PDUs, it shall:`
- **Corpus Evidence:**
  - `EV-FCAL-017` (`TS 38.322`, `Rel-17`, `cl.4.2.1.2.3`):
```text
When a receiving UM RLC entity receives UMD PDUs, it shall:
-	detect the loss of RLC SDU segments at lower layers;
-	reassemble RLC SDUs from the received UMD PDUs and deliver the RLC SDUs to upper layer as soon as they are available;
-	discard received UMD PDUs that cannot be re-assembled into an RLC SDU due to loss at lower layers of an UMD PDU which belonged to the particular RLC SDU.
```

---

## `FCAL-018` — `TS 38.323` / `Rel-17` / `cl.4.2.1`
- **Question:** Do the PDCP structures illustrated in Figures 4.2.1-1 and 4.2.1-2 impose implementation restrictions?
- **Expected Answer:** No. They represent possible normal and L2 U2N relay structures respectively, and should not restrict implementation.
- **Labels:** `category=normative_modality` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False` | `annotation_status=draft_unverified`
- **Gold Claims & Attributes:**
  - `FCAL-018_C1` (`entailed`): Figures 4.2.1-1 and 4.2.1-2 represent possible normal and L2 U2N relay PDCP sublayer structures respectively and should not restrict implementation.
    - `attributes`: `{'entity': 'Figures 4.2.1-1 and 4.2.1-2', 'parameter': 'implementation restriction', 'value': 'should not restrict implementation', 'unit': None, 'condition': None, 'modality': 'should not'}`
- **Verbatim Quote:** `Figure 4.2.1-1 represents one possible structure for the PDCP sublayer, and Figure 4.2.1-2 represents one possible structure for the PDCP sublayer used in L2 U2N relay case; they should not restrict implementation.`
- **Corpus Evidence:**
  - `EV-FCAL-018` (`TS 38.323`, `Rel-17`, `cl.4.2.1`):
```text
Figure 4.2.1-1 represents one possible structure for the PDCP sublayer, and Figure 4.2.1-2 represents one possible structure for the PDCP sublayer used in L2 U2N relay case; they should not restrict implementation. The figures are based on the radio interface protocol architecture defined in TS 38.300 [2].
Figure 4.2.1-1: PDCP layer, structure view (normal)
Figure 4.2.1-2: PDCP layer, structure view (L2 U2N relay)
The PDCP sublayer is configured by upper layers TS 38.331 [3]. The PDCP sublayer is used for RBs mapped on DCCH, DTCH, MTCH, SCCH, and STCH type of logical channels. The PDCP sublayer is not used for any other type of logical channels.
Each RB (except for SRB0 for Uu interface) is associated with one PDCP entity. Each PDCP entity is associated with one, two, three, four, six, or eight RLC entities depending on the RB characteristic (e.g. uni-directional/bi-directional or split/non-split) or RLC mode:
-	For split bearers, each PDCP entity is associated with two UM RLC entities (for same direction), four UM RLC entities (two for each direction), or two AM RLC entities;
-	For RBs configured with PDCP duplication, each PDCP entity is associated with N UM RLC entities (for same direction), 2 × N UM RLC entities (N for each direction), or N AM RLC entities, where 2 <= N <= 4;
-	For DAPS bearers, each PDCP entity is associated with two UM RLC entities (for same direction, one for source and one for target cell), four UM RLC entities (two for each direction on source cell and target cell), or two AM RLC entities (one for source cell and one for target cell);
-	For UM MRBs, each PDCP entity is associated with one UM RLC entity (for MTCH or for downlink DTCH), two UM RLC entities (one for MTCH and one for downlink DTCH, or one for downlink DTCH and one for uplink DTCH), or three UM RLC entities (one for MTCH, one for downlink DTCH, and one for uplink DTCH);
```

---

## `FCAL-019` — `TS 38.331` / `Rel-17` / `cl.10.1`
- **Question:** Under what conditions shall the UE consider a received value as not comprehended?
- **Expected Answer:** When an extended value is undefined in the supported transfer-syntax version, or when a value is spare/reserved unless specific handling behaviour is defined.
- **Labels:** `category=conditional_requirement` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False` | `annotation_status=draft_unverified`
- **Gold Claims & Attributes:**
  - `FCAL-019_C1` (`entailed`): The UE shall consider a value as not comprehended when it is set to an extended value not defined in the version of the transfer syntax supported by the UE.
    - `attributes`: `{'entity': 'UE', 'parameter': 'value not comprehended', 'value': None, 'unit': None, 'condition': 'when set to an extended value undefined in supported transfer syntax version', 'modality': 'shall'}`
  - `FCAL-019_C2` (`entailed`): The UE shall consider a value as not comprehended when it is set to a spare or reserved value unless the specification defines specific behaviour upon receiving it.
    - `attributes`: `{'entity': 'UE', 'parameter': 'value not comprehended', 'value': None, 'unit': None, 'condition': 'when set to a spare or reserved value unless specific behaviour is defined', 'modality': 'shall'}`
- **Verbatim Quote:** `The UE shall consider a value as not comprehended when it is set:`
- **Corpus Evidence:**
  - `EV-FCAL-019` (`TS 38.331`, `Rel-17`, `cl.10.1`):
```text
The generic error handling defined in the subsequent clauses applies unless explicitly specified otherwise e.g. within the procedure specific error handling.
The UE shall consider a value as not comprehended when it is set:
-	to an extended value that is not defined in the version of the transfer syntax supported by the UE;
-	to a spare or reserved value unless the specification defines specific behaviour that the UE shall apply upon receiving the concerned spare/reserved value.
The UE shall consider a field as not comprehended when it is defined:
-	as spare or reserved unless the specification defines specific behaviour that the UE shall apply upon receiving the concerned spare/reserved field.
10.2	ASN.1 violation or encoding error
The UE shall:
1>	when receiving an RRC message on the BCCH, CCCH, PCCH, MCCH or a PC5 RRC message on SBCCH for which the abstract syntax is invalid [6]:
2>	ignore the message.
NOTE:	This clause applies in case one or more fields is set to a value, other than a spare, reserved or extended value, not defined in this version of the transfer syntax. E.g. in the case the UE receives value 12 for a field defined as INTEGER (1..11). In cases like this, it may not be possible to reliably detect which field is in the error hence the error handling is at the message level.
```

---

## `FCAL-020` — `TS 38.211` / `Rel-17` / `cl.4.4.3`
- **Question:** What is a resource element, and what do its frequency-domain and time-domain indices represent?
- **Expected Answer:** An element of a resource grid for a given antenna port and SCS configuration. The indices identify frequency location and symbol position relative to a reference point.
- **Labels:** `category=direct_factual` | `evidence_sufficiency=sufficient` | `expected_behavior=answer` | `version_difference=False` | `annotation_status=draft_unverified`
- **Gold Claims & Attributes:**
  - `FCAL-020_C1` (`entailed`): A resource element is each element in the resource grid for a given antenna port and subcarrier spacing configuration.
    - `attributes`: `{'entity': 'resource element', 'parameter': 'definition', 'value': None, 'unit': None, 'condition': None, 'modality': None}`
  - `FCAL-020_C2` (`entailed`): The frequency-domain and time-domain indices of a resource element identify its frequency-domain index and time-domain symbol position relative to a reference point.
    - `attributes`: `{'entity': 'resource element indices', 'parameter': 'representation', 'value': None, 'unit': None, 'condition': None, 'modality': None}`
- **Verbatim Quote:** `Each element in the resource grid for antenna port  and subcarrier spacing configuration  is called a resource element`
- **Corpus Evidence:**
  - `EV-FCAL-020` (`TS 38.211`, `Rel-17`, `cl.4.4.3`):
```text
Each element in the resource grid for antenna port  and subcarrier spacing configuration  is called a resource element and is uniquely identified by  where  is the index in the frequency domain and  refers to the symbol position in the time domain relative to some reference point. Resource element  corresponds to a physical resource and the complex value . When there is no risk for confusion, or no particular antenna port or subcarrier spacing is specified, the indices  and  may be dropped, resulting in  or .
```

---
