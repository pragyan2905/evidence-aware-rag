# Blind Calibration Claim-Audit Package (`legacy_v2`, `n=20`, `draft_unverified`)

> **Extraction Version:** `legacy_v2` (strictly separated from `v3.0`).
> **Blind Rule:** Zero verifier predictions included. Judge every claim independently on `factually_correct` (`true|false|unknown`), `retrieved_evidence_supported` (`entailed|contradicted|not_stated|partially_supported|ambiguous`), `citation_supported` (`true|false`), `completeness_tag` (`essential_gold_match|supporting|auxiliary|header|unexpected_extra`), and `matched_gold_claim_id`.

---

## `FCAL-001` — `TS 38.211` (`insufficient_evidence` | expected `abstain`)
- **Question:** In Rel-17, from what information is the sidelink PRS sequence ID derived if higher layers do not provide it?
- **Gold Expected Answer:** Insufficient evidence in the indexed Rel-17 corpus. The supplied passage is from Rel-18.
- **Gold Claims:**
  - `FCAL-001_C1` (not_stated): Insufficient evidence in the indexed Rel-17 corpus for sidelink PRS sequence ID derivation; the supplied clause is from Rel-18.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > According to the provided evidence for Rel-18, if higher layers do not provide the sidelink PRS sequence ID, it is obtained from the decimal representation of the CRC for the sidelink control information mapped to the PSCCH associated with the SL PRS [9ff0eb7d-0464-57f7-bf97-ee757a86382e]. Note: The provided text references specifications for Rel-18, and information specifically restricted to Rel-17 is not present in the retrieved evidence [9ff0eb7d-0464-57f7-bf97-ee757a86382e].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=['9ff0eb7d-0464-57f7-bf97-ee757a86382e']`): According to the provided evidence for Rel-18, if higher layers do not provide the sidelink PRS sequence ID, it is obtained from the decimal representation of the CRC for the sidelink control information mapped to the PSCCH associated with the SL PRS.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['9ff0eb7d-0464-57f7-bf97-ee757a86382e']`): Note: The provided text references specifications for Rel-18, and information specifically restricted to Rel-17 is not present in the retrieved evidence.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `330eae75-a442-5940-848a-ad8676d62a16` (`TS 38.211`, `Rel-18`, `cl.8.1.2`):
    ```text
CONTEXT PATH: 8 Sidelink > 8.1 Overview > 8.1.2 Overview of physical signals
---
A sidelink physical signal corresponds to a set of resource elements used by the physical layer but does not carry information originating from higher layers.
The following sidelink physical signals are defined:
-	Demodulation reference signals, DM-RS
-	Channel-state information reference signal, CSI-RS
-	Phase-tracking reference signals, PT-RS
-	Sidelink primary synchronization signal, S-PSS
-	Sidelink secondary synchronization signal, S-SSS
-	Sidelink positioning reference signal, SL PRS
    ```
  - **Chunk 2** `9ff0eb7d-0464-57f7-bf97-ee757a86382e` (`TS 38.211`, `Rel-18`, `cl.8.4.1.6.2`):
    ```text
CONTEXT PATH: 8 Sidelink > 8.4 Physical signals > 8.4.1 Reference signals > 8.4.1.6 Positioning reference signals > 8.4.1.6.2 Sequence generation
---
The sequence  is defined by
where the pseudo-random sequence  is defined in clause 5.2.1. The pseudo-random sequence generator shall be initialised with
where
-	 is the slot number within the radio frame
-	 is the OFDM symbol number within the slot to which the sequence is mapped
-	 is the sidelink PRS sequence ID, which, if not provided by higher layers, is obtained from the decimal representation of the CRC for the sidelink control information mapped to the PSCCH associated with the SL PRS according to  with  and  given by clause 7.3.2 in [4, TS 38.212].
    ```
  - **Chunk 3** `73805959-dbf2-579c-b2f8-b306552ea394` (`TS 38.212`, `Rel-18`, `cl.8.3.1.2`):
    ```text
CONTEXT PATH: 8 Sidelink transport channels and control information > 8.3 Sidelink control information on PSCCH > 8.3.1 1st-stage SCI formats > 8.3.1.2 SCI format 1-B
---
-	Resource ID indication –bits when the value of the higher layer parameter sl-MaxNumPerReserveDedicatedSL-PRS-RP is configured to 2; otherwise  bits when the value of the higher layer parameter sl-MaxNumPerReserveDedicatedSL-PRS-RP is configured to 3. The value  is the total number of SL PRS resources within a slot in a dedicated SL PRS resource pool and provided by the higher layer parameter sl-PRS-ResourcesDedicatedSL-PRS-RP.
-	SL PRS request – 1 bit as defined in clause 8.4.4 of [6, TS 38.214] when the higher layer parameter sl-SCI-basedSL-PRS-TxTriggerSCI1-B is provided; 0 bit otherwise.
-	Reserved –  bits as configured by higher layer parameter sl-NumReservedBitsSCI1B-DedicatedSL-PRS-RP, with value set to zero.
Table 8.3.1.2-1: Cast type indicator
    ```
  - **Chunk 4** `9e874540-1478-5202-a34c-e9758fdad294` (`TS 38.214`, `Rel-18`, `cl.8`):
    ```text
CONTEXT PATH: 8 Physical sidelink shared channel related procedures
---
A UE can be configured by higher layers with one or more sidelink resource pools. A sidelink resource pool can be for transmission of PSSCH, as described in Clause 8.1, and/or SL PRS, as described in Clause 8.2.4, or for reception of PSSCH, as described in Clause 8.3, and/or SL PRS, as described in Clause 8.4.4, and can be associated with either sidelink resource allocation mode 1 or sidelink resource allocation mode 2.
A sidelink resource pool which can be used for transmission of both SL PRS and PSSCH will be referred to as shared SL PRS resource pool.
A sidelink resource pool which can be used for transmission of SL PRS and cannot be used for transmission of PSSCH will be referred to as dedicated SL PRS resource pool.
In the frequency domain,
-	If the higher layer parameter sl-TransmissionStructureForPSCCHandPSSCH is not provided, or it is set to 'contiguousRB', a sidelink resource pool consists of sl-NumSubchannel contiguous sub-channels. A sub-channel consists of sl-SubchannelSize contiguous PRBs, where sl-NumSubchannel and sl-SubchannelSize are higher layer parameters.
-	If the higher layer parameter sl-TransmissionStructureForPSCCHandPSSCH is set to 'interlaceRB', in the frequency domain, each RB set of a sidelink resource pool consists of integer number of sub-channels, where each sub-channel consists of sl-NumInterlacePerSubchannel interlaces having contiguous interlace indices.
    ```
  - **Chunk 5** `2df583e8-798d-55af-a65a-9e533bfca7df` (`TS 38.214`, `Rel-18`, `cl.8.2.4.2`):
    ```text
CONTEXT PATH: 8 Physical sidelink shared channel related procedures > 8.2 UE procedure for transmitting sidelink reference signals > 8.2.4 SL PRS transmission procedure > 8.2.4.2 UE procedure for determining the subset of resources to be reported to higher layers in SL PRS resource selection in a dedicated SL PRS resource pool in sidelink resource allocation mode 2
---
The first SL PRS resource is determined according to the sub-channel used for the PSCCH transmission containing the associated SCI format 1-B, where the index of the sub-channel in the resource pool is identical to the index of the SL PRS resource provided by sl-PRS-ResourceID.
The second SL-PRS and third SL PRS resource, if reserved by SCI format 1-B, are determined from " Resource ID indication" which is equal to a PRS Resource ID value (PRIV) where,
If sl-MaxNumPerReserveDedicatedSL-PRS-RP is 2 then
If sl-MaxNumPerReserveDedicatedSL-PRS-RP is 3 then
Where
-	  denotes the SL PRS resource ID for the second resource
-	  denotes the SL PRS resource ID for the third resource
-	  is the number of SL-PRS resources (pre-)configured in a slot of a resource pool.
If TRIV determined according to clause 8.1.5 indicates N < sl-MaxNumPerReserveDedicatedSL-PRS-RP, the SL PRS resource indices corresponding to sl-MaxNumPerReserveDedicatedSL-PRS-RP minus N last resources are not used.
The number of slots in one set of the time and frequency resources for transmission opportunities of SL PRS is given by  where = 10*SL_RESOURCE_RESELECTION_COUNTER [10, TS 38.321] if configured else  is set to 1.
    ```

---

## `FCAL-002` — `TS 38.213` (`insufficient_evidence` | expected `abstain`)
- **Question:** In Rel-17, what do UTO-UCI bitmap values 0 and 1 indicate for a corresponding CG-PUSCH transmission occasion?
- **Gold Expected Answer:** Insufficient evidence in the indexed Rel-17 corpus. The supplied definition is from Rel-18.
- **Gold Claims:**
  - `FCAL-002_C1` (not_stated): Insufficient evidence in the indexed Rel-17 corpus for UTO-UCI bitmap values 0 and 1; the supplied definition is from Rel-18.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > The retrieved evidence for Rel-17 does not contain information about UTO-UCI bitmap values 0 and 1 indicating anything for a corresponding CG-PUSCH transmission occasion (this information is only present in Rel-18 evidence) [55fbdb2f-a766-5769-bed3-7cd52a521aec, 67de02ba-2174-57a8-97e1-f842ed0920cd, 76cbdff4-7c70-5a69-aed3-96375ddf6a1c, 2a9aeb45-e8ae-57ce-a320-cbfadafe06a5, 84859fe2-ed5a-53a6-9b74-42d7ac77b2d4].
- **Extracted Claims (`legacy_v2`, count=`1`):**
  - **`C1`** (`cits=['55fbdb2f-a766-5769-bed3-7cd52a521aec', '67de02ba-2174-57a8-97e1-f842ed0920cd', '76cbdff4-7c70-5a69-aed3-96375ddf6a1c', '2a9aeb45-e8ae-57ce-a320-cbfadafe06a5', '84859fe2-ed5a-53a6-9b74-42d7ac77b2d4']`): The retrieved evidence for Rel-17 does not contain information about UTO-UCI bitmap values 0 and 1 indicating anything for a corresponding CG-PUSCH transmission occasion (this information is only present in Rel-18 evidence).
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `55fbdb2f-a766-5769-bed3-7cd52a521aec` (`TS 38.212`, `Rel-17`, `cl.7.3.1.1.2`):
    ```text
CONTEXT PATH: 7 Downlink transport channels and control information > 7.3 Downlink control information > 7.3.1 DCI formats > 7.3.1.1 DCI formats for scheduling of PUSCH > 7.3.1.1.2 Format 0_1
---
DCI format 0_1 is used for the scheduling of one or multiple PUSCH in one cell, or indicating CG downlink feedback information (CG-DFI) to a UE.
The following information is transmitted by means of the DCI format 0_1 with CRC scrambled by C-RNTI or CS-RNTI or SP-CSI-RNTI or MCS-C-RNTI:
-	Identifier for DCI formats – 1 bit
-	The value of this bit field is always set to 0, indicating an UL DCI format
-	Carrier indicator – 0 or 3 bits, as defined in Clause 10.1 of [5, TS38.213]. This field is reserved when this format is carried by PDCCH on the primary cell and the UE is configured for scheduling on the primary cell from an SCell, with the same number of bits as that in this format carried by PDCCH on the SCell for scheduling on the primary cell.
-	DFI flag – 0 or 1 bit
-	1 bit if the UE is configured to monitor DCI format 0_1 with CRC scrambled by CS-RNTI and for operation in a cell with shared spectrum channel access when the higher layer parameter cg-RetransmissionTimer is configured. For a DCI format 0_1 with CRC scrambled by CS-RNTI, the bit value of 0 indicates activating or releasing type 2 CG transmission and the bit value of 1 indicates CG-DFI. For a DCI format 0_1 with CRC scrambled by C-RNTI/SP-CSI-RNTI/MCS-C-RNTI and for operation in a cell with shared spectrum channel access, the bit is reserved.
-	0 bit otherwise;
If DCI format 0_1 is used for indicating CG-DFI, all the remaining fields are set as follows:
    ```
  - **Chunk 2** `67de02ba-2174-57a8-97e1-f842ed0920cd` (`TS 38.212`, `Rel-18`, `cl.7.3.1.1.2`):
    ```text
CONTEXT PATH: 7 Downlink transport channels and control information > 7.3 Downlink control information > 7.3.1 DCI formats > 7.3.1.1 DCI formats for scheduling of PUSCH > 7.3.1.1.2 Format 0_1
---
DCI format 0_1 is used for the scheduling of one or multiple PUSCH in one cell, or indicating CG downlink feedback information (CG-DFI) to a UE.
The following information is transmitted by means of the DCI format 0_1 with CRC scrambled by C-RNTI or CS-RNTI or SP-CSI-RNTI or MCS-C-RNTI:
-	Identifier for DCI formats - 1 bit
-	The value of this bit field is always set to 0, indicating an UL DCI format
-	Carrier indicator - 0 or 3 bits, as defined in Clause 10.1 of [5, TS38.213]. This field is reserved when this format is carried by PDCCH on the primary cell and the UE is configured for scheduling on the primary cell from an SCell, with the same number of bits as that in this format carried by PDCCH on the SCell for scheduling on the primary cell.
-	DFI flag - 0 or 1 bit
-	1 bit if the UE is configured to monitor DCI format 0_1 with CRC scrambled by CS-RNTI and for operation in a cell with shared spectrum channel access when the higher layer parameter cg-RetransmissionTimer is configured. For a DCI format 0_1 with CRC scrambled by CS-RNTI, the bit value of 0 indicates activating or releasing type 2 CG transmission and the bit value of 1 indicates CG-DFI. For a DCI format 0_1 with CRC scrambled by C-RNTI/SP-CSI-RNTI/MCS-C-RNTI and for operation in a cell with shared spectrum channel access, the bit is reserved.
-	0 bit otherwise;
If DCI format 0_1 is used for indicating CG-DFI, all the remaining fields are set as follows:
    ```
  - **Chunk 3** `76cbdff4-7c70-5a69-aed3-96375ddf6a1c` (`TS 38.213`, `Rel-17`, `cl.9.3`):
    ```text
CONTEXT PATH: 9 UE procedure for reporting control information > 9.3 UCI reporting in physical uplink shared channel
---
If the PUSCH transmission is a configured grant Type 2 PUSCH and the UE is provided CG-UCI-OnPUSCH ='dynamic', the UE applies the , , and  values that are determined from the first value of CG-UCI-OnPUSCH = 'dynamic'. If the PUSCH transmission has priority 0 or priority 1 and the UE is configured by uci-MuxWithDiffPrio to multiplex HARQ-ACK information of priority 1 or priority 0, respectively, and if the UE multiplexes HARQ-ACK information of priority 1 or priority 0, the UE applies corresponding  or  provided by the first value of cg-betaOffsetsCrossPri1 = 'dynamic' or cg-betaOffsetsCrossPri0 = 'dynamic', respectively.
HARQ-ACK information offsets  are configured to values according to Table 9.3-1. The betaOffsetACK-Index1, betaOffsetACK-Index2, and betaOffsetACK-Index3 respectively provide indexes , , and  for the UE to use if the UE multiplexes up to 2 HARQ-ACK information bits, more than 2 and up to 11 HARQ-ACK information bits, and more than 11 bits in the PUSCH, respectively.
Offsets  for multiplexing HARQ-ACK information with priority 0 in a PUSCH transmission with priority 1 are configured to values according to Table 9.3-1. The first, second and third values provided by any of betaOffsetsCrossPri0, betaOffsetsCrossPri0DCI-0-2, or cg-betaOffsetsCrossPri0 respectively provide indexes , , and  for the UE to use if the UE multiplexes up to 2 bits, more than 2 and up to 11 bits, and more than 11 bits of HARQ-ACK information with priority 0 in the PUSCH transmission with priority 1, respectively.
    ```
  - **Chunk 4** `2a9aeb45-e8ae-57ce-a320-cbfadafe06a5` (`TS 38.213`, `Rel-18`, `cl.9.3`):
    ```text
CONTEXT PATH: 9 UE procedure for reporting control information > 9.3 UCI reporting in physical uplink shared channel
---
If the PUSCH transmission is a configured grant Type 2 PUSCH and the UE is provided CG-UCI-OnPUSCH ='dynamic', the UE applies the , , and  values that are determined from the first value of CG-UCI-OnPUSCH = 'dynamic'. If the PUSCH transmission has priority 0 or priority 1 and the UE is configured by uci-MuxWithDiffPrio to multiplex HARQ-ACK information of priority 1 or priority 0, respectively, and if the UE multiplexes HARQ-ACK information of priority 1 or priority 0, the UE applies corresponding  or  provided by the first value of cg-betaOffsetsCrossPri1 = 'dynamic' or cg-betaOffsetsCrossPri0 = 'dynamic', respectively.
HARQ-ACK information offsets  are configured to values according to Table 9.3-1. The betaOffsetACK-Index1, betaOffsetACK-Index2, and betaOffsetACK-Index3 respectively provide indexes , , and  for the UE to use if the UE multiplexes up to 2 HARQ-ACK information bits, more than 2 and up to 11 HARQ-ACK information bits, and more than 11 bits in the PUSCH, respectively.
Offsets  for multiplexing HARQ-ACK information with priority 0 in a PUSCH transmission with priority 1 are configured to values according to Table 9.3-1. The first, second and third values provided by any of betaOffsetsCrossPri0, betaOffsetsCrossPri0DCI-0-2, or cg-betaOffsetsCrossPri0 respectively provide indexes , , and  for the UE to use if the UE multiplexes up to 2 bits, more than 2 and up to 11 bits, and more than 11 bits of HARQ-ACK information with priority 0 in the PUSCH transmission with priority 1, respectively.
    ```
  - **Chunk 5** `84859fe2-ed5a-53a6-9b74-42d7ac77b2d4` (`TS 38.213`, `Rel-18`, `cl.9.3.1`):
    ```text
CONTEXT PATH: 9 UE procedure for reporting control information > 9.3 UCI reporting in physical uplink shared channel > 9.3.1 UE procedure for reporting UTO-UCI
---
If the UE is provided nrofBitsInUTO-UCI with value equal to  in configuredGrantConfig of a CG-PUSCH configuration, the UE multiplexes UTO-UCI represented by a bitmap of  bits in each CG-PUSCH transmission for the CG-PUSCH configuration. The  bits of UTO-UCI, , have a one-to-one mapping to  subsequent CG-PUSCH TOs of the CG-PUSCH configuration in ascending order of start time. For unpaired spectrum operation, the  subsequent CG-PUSCH TOs exclude invalid ones where a UE does not transmit a PUSCH due to collision of the PUSCH with DL symbol(s) indicated by tdd-UL-DL-ConfigurationCommon or tdd-UL-DL-ConfigurationDedicated if provided, or with symbol(s) of an SS/PBCH block with index provided by ssb-PositionsInBurst, based on the procedures in Clause 11.1. A bit value of '0' indicates that the UE may transmit CG-PUSCH, and a bit value of '1' indicates that the UE will not transmit CG-PUSCH, in a corresponding CG-PUSCH TO. When the UE indicates by UTO-UCI a value of '1' for a CG-PUSCH TO, the UE continues to indicate the value of '1' for the CG-PUSCH TO by UTO-UCI multiplexed in subsequent CG-PUSCH transmissions, and the UE does not transmit CG-PUSCH in the CG-PUSCH TO.
    ```

---

## `FCAL-003` — `TS 38.214` (`insufficient_evidence` | expected `abstain`)
- **Question:** In Rel-17, which higher-layer parameter provides linkage information between DL PRS resource sets for positioning bandwidth aggregation?
- **Gold Expected Answer:** Insufficient evidence in the indexed Rel-17 corpus. The supplied linkage parameter is documented in Rel-18.
- **Gold Claims:**
  - `FCAL-003_C1` (not_stated): Insufficient evidence in the indexed Rel-17 corpus for the DL PRS bandwidth-aggregation linkage parameter; the supplied parameter nr-DL-PRS-AggregationInfo is documented in Rel-18.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > Based on the provided evidence, the retrieved text for Rel-17 (3GPP TS 38.214 clause 5.1.6.5) does not mention the higher layer parameter providing linkage information between DL PRS resource sets for positioning bandwidth aggregation. (Note: The higher layer parameter `nr-DL-PRS-AggregationInfo` is mentioned in Rel-18 context, but specific Rel-17 information for this parameter is unresolved/not in the provided evidence) [a28e2ce3-c6d3-5d18-8f9b-dfd4ab9bc073, 814f7158-7e99-5ee8-af26-4c53e9306a20].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=['a28e2ce3-c6d3-5d18-8f9b-dfd4ab9bc073', '814f7158-7e99-5ee8-af26-4c53e9306a20']`): Based on the provided evidence, the retrieved text for Rel-17 (3GPP TS 38.214 clause 5.1.6.5) does not mention the higher layer parameter providing linkage information between DL PRS resource sets for positioning bandwidth aggregation. (Note: The higher layer parameter `nr-DL-PRS-AggregationInfo` is mentioned in Rel-18 context.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['a28e2ce3-c6d3-5d18-8f9b-dfd4ab9bc073', '814f7158-7e99-5ee8-af26-4c53e9306a20']`): specific Rel-17 information for this parameter is unresolved/not in the provided evidence).
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `9d05340b-2456-5fc2-b8b5-dd5c48119a74` (`TS 38.214`, `Rel-18`, `cl.5.1.6.5`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.6 UE procedure for receiving reference signals > 5.1.6.5 PRS reception procedure
---
-	Up to 64 NR-SelectedDL-PRS-IndexPerTRP of the DL PRS positioning frequency layer are sorted according to priority if nr-SelectedDL-PRS-IndexListPerFreq is provided, or up to 64 NR-DL-PRS-AssistanceDataPerTRP of the frequency layer are sorted according to priority; except when the UE is requested to perform aggregated measurement(s), in which case:
-	A DL-PRS ID associated with DL PRS bandwidth aggregation linkage has higher priority than a DL-PRS ID not associated with DL PRS bandwidth aggregation linkage. If multiple DL-PRS ID are associated with DL PRS bandwidth aggregation linkage, they are sorted according to priority.
-	Up to 2 DL-SelectedPRS-ResourceSetIndex per dl-PRS-ID of the DL PRS positioning frequency layer are sorted according to priority if dl-SelectedPRS-ResourceSetIndexList is provided, or up to 2 NR-DL-PRS-ResourceSet per dl-PRS-ID of the DL PRS positioning frequency layer are sorted according to priority except when the UE is requested to perform aggregated measurement(s), in which case:
-	A DL PRS resource set linked for a DL PRS bandwidth aggregation has higher priority than a DL PRS resource set not linked for DL PRS bandwidth aggregation. If multiple DL PRS resource sets are linked for DL PRS bandwidth aggregation, then they are sorted according to priority.
The UE DL PRS processing capability is defined in [TS 37.355]. For the purpose of DL PRS processing capability, the duration K msec of DL PRS symbols within P msec window, is calculated by
-	Type 1 duration calculation with UE symbol level buffering capability
    ```
  - **Chunk 2** `a28e2ce3-c6d3-5d18-8f9b-dfd4ab9bc073` (`TS 38.214`, `Rel-17`, `cl.5.1.6.5`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.6 UE procedure for receiving reference signals > 5.1.6.5 PRS reception procedure
---
The UE can be configured with one or more DL PRS resource set configuration(s) as indicated by the higher layer parameters NR-DL-PRS-ResourceSet and NR-DL-PRS-Resource as defined by Clause 6.4.3 [17, TS 37.355]. Each DL PRS resource set consists of K≥1 DL PRS resource(s) where each has an associated spatial transmission filter. The UE can be configured with one or more DL PRS positioning frequency layer configuration(s) as indicated by the higher layer parameter NR-DL-PRS-PositioningFrequencyLayer. A DL PRS positioning frequency layer is defined as a collection of DL PRS resource sets which have common parameters configured by NR-DL-PRS-PositioningFrequencyLayer.
The UE assumes that the following parameters for each DL PRS resource(s) are configured via higher layer parameters NR-DL-PRS-PositioningFrequencyLayer, NR-DL-PRS-ResourceSet and NR-DL-PRS-Resource.
A DL PRS positioning frequency layer is configured by NR-DL-PRS-PositioningFrequencyLayer, consists of one or more DL PRS resource sets and it is defined by:
-	dl-PRS-SubcarrierSpacing defines the subcarrier spacing for the DL PRS resource. All DL PRS resources and DL PRS resource sets in the same DL PRS positioning frequency layer have the same value of dl-PRS-SubcarrierSpacing. The supported values of dl-PRS-SubcarrierSpacing are given in Table 4.2-1 of [4, TS38.211], excluding the values of 240kHz, 480 kHz, and 960 kHz.
    ```
  - **Chunk 3** `797493a4-1682-58e5-b95d-910cc90cabed` (`TS 38.214`, `Rel-18`, `cl.5.1.6.5`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.6 UE procedure for receiving reference signals > 5.1.6.5 PRS reception procedure
---
The UE can be configured with one or more DL PRS resource set configuration(s) as indicated by the higher layer parameters NR-DL-PRS-ResourceSet and NR-DL-PRS-Resource as defined by Clause 6.4.3 [17, TS 37.355]. Each DL PRS resource set consists of K≥1 DL PRS resource(s) where each has an associated spatial transmission filter. The UE can be configured with one or more DL PRS positioning frequency layer configuration(s) as indicated by the higher layer parameter NR-DL-PRS-PositioningFrequencyLayer. A DL PRS positioning frequency layer is defined as a collection of DL PRS resource sets which have common parameters configured by NR-DL-PRS-PositioningFrequencyLayer.
The UE assumes that the following parameters for each DL PRS resource(s) are configured via higher layer parameters NR-DL-PRS-PositioningFrequencyLayer, NR-DL-PRS-ResourceSet and NR-DL-PRS-Resource.
A DL PRS positioning frequency layer is configured by NR-DL-PRS-PositioningFrequencyLayer, consists of one or more DL PRS resource sets and it is defined by:
-	dl-PRS-SubcarrierSpacing defines the subcarrier spacing for the DL PRS resource. All DL PRS resources and DL PRS resource sets in the same DL PRS positioning frequency layer have the same value of dl-PRS-SubcarrierSpacing. The supported values of dl-PRS-SubcarrierSpacing are given in Table 4.2-1 of [4, TS 38.211], excluding the values of 240kHz, 480 kHz, and 960 kHz.
    ```
  - **Chunk 4** `814f7158-7e99-5ee8-af26-4c53e9306a20` (`TS 38.214`, `Rel-18`, `cl.5.1.6.5.3`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.6 UE procedure for receiving reference signals > 5.1.6.5 PRS reception procedure > 5.1.6.5.3 PRS bandwidth aggregation for positioning measurements
---
When the UE is expected to perform aggregated measurements for bandwidth aggregation across DL PRS positioning frequency layers, the UE expects to be configured with linkage information, via higher layer parameter nr-DL-PRS-AggregationInfo, between DL PRS resource sets across DL PRS positioning frequency layers. For the linked DL PRS resource sets, the UE is expected to be configured with the same values of dl-PRS-QCL-Info, dl-PRS-Periodicity-and-ResourceSetSlotOffset, dl-PRS-NumSymbols, dl-PRS-ResourceTimeGap, dl-PRS-ResourceRepetitionFactor, dl-PRS-ResourceSymbolOffset, dl-PRS-MutingBitRepetitionFactor, dl-PRS-SubcarrierSpacing, dl-PRS-CyclicPrefix, dl-PRS-CombSizeN, dl-PRS-ResourcePower, NR-MutingPattern, and NR-DL-PRS-SFN0-Offset, and the UE is expected to be configured with DL PRS resources that maintain uniformly spaced DL PRS RE pattern within a symbol across aggregated DL PRS positioning frequency layers. The UE assumes that DL PRS resources across the linked DL PRS resource sets which satisfy the above conditions are linked for bandwidth aggregation, and the UE may assume phase continuity on the DL PRS resources on same symbol(s); otherwise, the UE does not assume that PRS resources from the linked DL PRS resource sets are linked for bandwidth aggregation.
The UE may be indicated by the network that aggregated DL PRS resource set(s) can be used as the reference for the aggregated DL RSTD, DL PRS-RSRP, DL PRS-RSRPP, and UE Rx-Tx time difference measurements.
    ```
  - **Chunk 5** `c2f67e8f-7c54-50a0-8dfc-bf58b86c1eaa` (`TS 38.214`, `Rel-18`, `cl.5.1.6.5.3`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.6 UE procedure for receiving reference signals > 5.1.6.5 PRS reception procedure > 5.1.6.5.3 PRS bandwidth aggregation for positioning measurements
---
The UE may be configured to measure and report, subject to UE capability, up to 4 aggregated DL RSTD measurement(s) per pair of dl-PRS-ID, from a different pair of aggregated DL PRS resources across two or three DL PRS positioning frequency layers. The UE may report up to 4 RSTD measurements associated with different aggregated DL PRS resources per UE Rx TEG per dl-PRS-ID.
The UE may be configured to measure and report, subject to UE capability, up to 4 aggregated UE Rx-Tx time difference measurement(s) from aggregated DL PRS resources across two or three DL PRS positioning frequency layers. The UE may report up to 4 UE Rx-Tx time difference measurements associated with different aggregated DL PRS resources per UE RxTx TEG per dl-PRS-ID.
The UE may be requested via higher layer parameter nr-DL-PRS-JointMeasurementRequestedPFL-List in nr-DL-PRS-JointMeasurementRequest to perform the aggregated DL RSTD measurement(s) or the aggregated UE Rx-Tx time difference measurement(s) across two or three DL PRS positioning frequency layers.
The UE may report via higher layer parameter nr-MeasBasedOnAggregatedResources in a measurement report whether the aggregated DL RSTD measurement(s) or the aggregated UE Rx-Tx time difference measurement(s) is performed. If any aggregated measurement is performed, the two or three DL PRS positioning frequency layers to be used may also be reported by reporting PRS resource set IDs via higher layer parameter nr-AggregatedDL-PRS-ResourceInfo-List.
    ```

---

## `FCAL-004` — `TS 38.211` (`numeric_parameter` | expected `answer`)
- **Question:** In 3GPP TS 38.211 Release 17, what does `txDirectCurrentLocation` value 3300 indicate for downlink and uplink, and what does uplink value 3301 indicate?
- **Gold Expected Answer:** 3300 indicates that the DC subcarrier lies outside the resource grid. Uplink 3301 indicates that its position is undetermined.
- **Gold Claims:**
  - `FCAL-004_C1` (entailed): txDirectCurrentLocation value 3300 indicates that the DC subcarrier is located outside the resource grid.
  - `FCAL-004_C2` (entailed): txDirectCurrentLocation value 3301 indicates that the position of the DC subcarrier in the uplink is undetermined.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.211 Release-17, for the downlink, the value 3300 of txDirectCurrentLocation indicates that the DC subcarrier is located outside the resource grid [ce729654-6992-5f5b-9976-f6353b3169b4, 86cf714b-228e-59c3-8302-8033d3b4228f]. For the uplink in Release-17, the value 3300 indicates that the DC subcarrier is located outside the resource grid, and the value 3301 indicates that the position of the DC subcarrier in the uplink is undetermined [ce729654-6992-5f5b-9976-f6353b3169b4].
- **Extracted Claims (`legacy_v2`, count=`3`):**
  - **`C1`** (`cits=['ce729654-6992-5f5b-9976-f6353b3169b4', '86cf714b-228e-59c3-8302-8033d3b4228f']`): In 3GPP TS 38.211 Release-17, for the downlink, the value 3300 of txDirectCurrentLocation indicates that the DC subcarrier is located outside the resource grid.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['ce729654-6992-5f5b-9976-f6353b3169b4']`): For the uplink in Release-17, the value 3300 indicates that the DC subcarrier is located outside the resource grid.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C3`** (`cits=['ce729654-6992-5f5b-9976-f6353b3169b4']`): For the uplink in Release-17, the value 3301 indicates that the position of the DC subcarrier in the uplink is undetermined.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `655943be-83f4-5aa4-a9c1-51f7ea29d25a` (`TS 38.211`, `Rel-18`, `cl.4.4.2`):
    ```text
CONTEXT PATH: 4 Frame structure and physical resources > 4.4 Physical resources > 4.4.2 Resource grid
---
For the uplink, the higher-layer parameter txDirectCurrentLocation in the UplinkTxDirectCurrentBWP IE indicates the location of the transmitter DC subcarrier in the uplink for each of the configured bandwidth parts, including whether the DC subcarrier location is offset by 7.5 kHz relative to the center of the indicated subcarrier or not. Values in the range 0 – 3299 represent the number of the DC subcarrier, the value 3300 indicates that the DC subcarrier is located outside the resource grid, and the value 3301 indicates that the position of the DC subcarrier in the uplink is undetermined.
    ```
  - **Chunk 2** `ce729654-6992-5f5b-9976-f6353b3169b4` (`TS 38.211`, `Rel-17`, `cl.4.4.2`):
    ```text
CONTEXT PATH: 4 Frame structure and physical resources > 4.4 Physical resources > 4.4.2 Resource grid
---
For the uplink, the higher-layer parameter txDirectCurrentLocation in the UplinkTxDirectCurrentBWP IE indicates the location of the transmitter DC subcarrier in the uplink for each of the configured bandwidth parts, including whether the DC subcarrier location is offset by 7.5 kHz relative to the center of the indicated subcarrier or not. Values in the range 0 – 3299 represent the number of the DC subcarrier, the value 3300 indicates that the DC subcarrier is located outside the resource grid, and the value 3301 indicates that the position of the DC subcarrier in the uplink is undetermined.
    ```
  - **Chunk 3** `86cf714b-228e-59c3-8302-8033d3b4228f` (`TS 38.211`, `Rel-18`, `cl.4.4.2`):
    ```text
CONTEXT PATH: 4 Frame structure and physical resources > 4.4 Physical resources > 4.4.2 Resource grid
---
For each numerology and carrier, a resource grid of  subcarriers and  OFDM symbols is defined, starting at common resource block  indicated by higher-layer signalling. There is one set of resource grids per transmission direction (uplink, downlink, or sidelink) with the subscript set to DL, UL, and SL for downlink, uplink, and sidelink, respectively. When there is no risk for confusion, the subscript  may be dropped. There is one resource grid for a given antenna port , subcarrier spacing configuration , and transmission direction (downlink, uplink, or sidelink).
For uplink and downlink, the carrier bandwidth  for subcarrier spacing configuration  is given by the higher-layer parameter carrierBandwidth in the SCS-SpecificCarrier IE. The starting position  for subcarrier spacing configuration  is given by the higher-layer parameter offsetToCarrier in the SCS-SpecificCarrier IE.
The frequency location of a subcarrier refers to the center frequency of that subcarrier.
For the downlink, the higher-layer parameter txDirectCurrentLocation in the SCS-SpecificCarrier IE indicates the location of the transmitter DC subcarrier in the downlink for each of the numerologies configured in the downlink. Values in the range 0 – 3299 represent the number of the DC subcarrier and the value 3300 indicates that the DC subcarrier is located outside the resource grid.
    ```
  - **Chunk 4** `97361427-2178-5b5e-9c69-3e2d8bea9bf7` (`TS 38.211`, `Rel-17`, `cl.8.2.5`):
    ```text
CONTEXT PATH: 8 Sidelink > 8.2 Physical resources > 8.2.5 Resource grid
---
The resource grid for sidelink transmission is defined in clause 4.4.2.
For sidelink, the carrier bandwidth  and the starting position  for subcarrier spacing configuration  are obtained from the higher-layer parameter sl-SCS-SpecificCarrierList. 
For the sidelink, the higher-layer parameter sl-TxDirectCurrentLocation indicates the location of the transmitter DC subcarrier in the sidelink for each of the configured bandwidth parts. Values in the range 0 – 3299 represent the number of the DC subcarrier, the value 3300 indicates that the DC subcarrier is located outside the resource grid, and the value 3301 indicates that the position of the DC subcarrier in the sidelink is undetermined. The DC subcarrier location offset relative to the center of the indicated subcarrier is given by  if frequencyShift7p5khzSL is provided and by   otherwise, where  is given by the higher-layer parameter valueN.
    ```
  - **Chunk 5** `f44c9bdc-8547-51e4-b3f7-f41447ecdb41` (`TS 38.211`, `Rel-18`, `cl.8.2.5`):
    ```text
CONTEXT PATH: 8 Sidelink > 8.2 Physical resources > 8.2.5 Resource grid
---
The resource grid for sidelink transmission is defined in clause 4.4.2.
For sidelink, the carrier bandwidth  and the starting position  for subcarrier spacing configuration  are obtained from the higher-layer parameter sl-SCS-SpecificCarrierList.
For the sidelink, the higher-layer parameter sl-TxDirectCurrentLocation indicates the location of the transmitter DC subcarrier in the sidelink for each of the configured bandwidth parts. Values in the range 0 – 3299 represent the number of the DC subcarrier, the value 3300 indicates that the DC subcarrier is located outside the resource grid, and the value 3301 indicates that the position of the DC subcarrier in the sidelink is undetermined. The DC subcarrier location offset relative to the center of the indicated subcarrier is given by  if frequencyShift7p5khzSL is provided and by   otherwise, where  is given by the higher-layer parameter valueN.
    ```

---

## `FCAL-005` — `TS 38.212` (`conditional_requirement` | expected `answer`)
- **Question:** In 3GPP TS 38.212 Release 17, for transmission on a PUCCH, how many UCI bit sequences are generated when none of the CSI reports has two parts, compared with when at least one report has two parts?
- **Gold Expected Answer:** One sequence in the first case; two sequences in the second.
- **Gold Claims:**
  - `FCAL-005_C1` (entailed): When none of the CSI reports for transmission on a PUCCH is of two parts, one UCI bit sequence is generated.
  - `FCAL-005_C2` (entailed): When at least one of the CSI reports for transmission on a PUCCH is of two parts, two UCI bit sequences are generated.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.212 Release 17, for transmission on a PUCCH when none of the CSI reports has two parts, a single UCI bit sequence is generated [7311228d-af0c-5c09-853c-8141117160cb, 910ed9bc-4506-5b9d-a081-fbcbadcad287]. By comparison, when at least one of the CSI reports for transmission on a PUCCH is of two parts, two UCI bit sequences are generated [7311228d-af0c-5c09-853c-8141117160cb, 910ed9bc-4506-5b9d-a081-fbcbadcad287].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=['7311228d-af0c-5c09-853c-8141117160cb', '910ed9bc-4506-5b9d-a081-fbcbadcad287']`): In 3GPP TS 38.212 Release 17, for transmission on a PUCCH when none of the CSI reports has two parts, a single UCI bit sequence is generated.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['7311228d-af0c-5c09-853c-8141117160cb', '910ed9bc-4506-5b9d-a081-fbcbadcad287']`): By comparison, when at least one of the CSI reports for transmission on a PUCCH is of two parts, two UCI bit sequences are generated.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `cda03638-4f71-57d5-a7ba-b9c5e57f8c8e` (`TS 38.212`, `Rel-18`, `cl.6.3.1.1.2`):
    ```text
CONTEXT PATH: 6 Uplink transport channels and control information > 6.3 Uplink control information > 6.3.1 Uplink control information on PUCCH > 6.3.1.1 UCI bit sequence generation > 6.3.1.1.2 CSI only
---
If at least one of the CSI reports for transmission on a PUCCH is of two parts, two UCI bit sequences are generated,  and . The CSI fields of all CSI reports, in the order from upper part to lower part in Table 6.3.1.1.2-13, are mapped to the UCI bit sequence  starting with . The most significant bit of each field is mapped to the lowest order information bit for that field, e.g. the most significant bit of the first field is mapped to. The CSI fields of all CSI reports, in the order from upper part to lower part in Table 6.3.1.1.2-14, are mapped to the UCI bit sequence  starting with . The most significant bit of each field is mapped to the lowest order information bit for that field, e.g. the most significant bit of the first field is mapped to . If the length of UCI bit sequence  is less than 3 bits, zeros shall be appended to the UCI bit sequence until its length equals 3.
Table 6.3.1.1.2-13: Mapping order of CSI reports to UCI bit sequence ,
with two-part CSI report(s)
where CSI report #1, CSI report #2, …, CSI report #n in Table 6.3.1.1.2-13 correspond to the CSI reports in increasing order of CSI report priority values according to Clause 5.2.5 of [6, TS38.214].
Table 6.3.1.1.2-14: Mapping order of CSI reports to UCI bit sequence ,
with two-part CSI report(s)
where CSI report #1, CSI report #2, …, CSI report #n in Table 6.3.1.1.2-14 correspond to the CSI reports in increasing order of CSI report priority values according to Clause 5.2.5 of [6, TS38.214].
    ```
  - **Chunk 2** `7311228d-af0c-5c09-853c-8141117160cb` (`TS 38.212`, `Rel-17`, `cl.6.3.1.1.2`):
    ```text
CONTEXT PATH: 6 Uplink transport channels and control information > 6.3 Uplink control information > 6.3.1 Uplink control information on PUCCH > 6.3.1.1 UCI bit sequence generation > 6.3.1.1.2 CSI only
---
Table 6.3.1.1.2-11A: Mapping order of CSI fields of one CSI report, CSI part 2 subband, csi-ReportMode= Mode 1
Table 6.3.1.1.2-11B: Mapping order of CSI fields of one CSI report, CSI part 2 subband, csi-ReportMode= Mode 2
If none of the CSI reports for transmission on a PUCCH is of two parts, the CSI fields of all CSI reports, in the order from upper part to lower part in Table 6.3.1.1.2-12, are mapped to the UCI bit sequence  starting with . The most significant bit of each field is mapped to the lowest order information bit for that field, e.g. the most significant bit of the first field is mapped to.
Table 6.3.1.1.2-12: Mapping order of CSI reports to UCI bit sequence , without two-part CSI report(s)
If at least one of the CSI reports for transmission on a PUCCH is of two parts, two UCI bit sequences are generated,  and . The CSI fields of all CSI reports, in the order from upper part to lower part in Table 6.3.1.1.2-13, are mapped to the UCI bit sequence  starting with . The most significant bit of each field is mapped to the lowest order information bit for that field, e.g. the most significant bit of the first field is mapped to. The CSI fields of all CSI reports, in the order from upper part to lower part in Table 6.3.1.1.2-14, are mapped to the UCI bit sequence  starting with . The most significant bit of each field is mapped to the lowest order information bit for that field, e.g. the most significant bit of the first field is mapped to . If the length of UCI bit sequence  is less than 3 bits, zeros shall be appended to the UCI bit sequence until its length equals 3.
    ```
  - **Chunk 3** `fd1e57de-40f0-559c-bcbf-d91c837a82c7` (`TS 38.212`, `Rel-18`, `cl.6.3.1.1.3`):
    ```text
CONTEXT PATH: 6 Uplink transport channels and control information > 6.3 Uplink control information > 6.3.1 Uplink control information on PUCCH > 6.3.1.1 UCI bit sequence generation > 6.3.1.1.3 HARQ-ACK/SR and CSI
---
If none of the CSI reports for transmission on a PUCCH is of two parts, the UCI bit sequence  is generated according to the following, where :
-	if there is HARQ-ACK for transmission on the PUCCH, the HARQ-ACK bits are mapped to the UCI bit sequence , where  for , the HARQ-ACK bit sequence  is given by Clause 9.1 of [5, TS38.213], and  is number of HARQ-ACK bits; if there is no HARQ-ACK for transmission on the PUCCH, set ;
-	if there is SR for transmission on the PUCCH, set  for , where the SR bit sequence  is given by Clause 9.2.5.1 of [5, TS 38.213]; if there is no SR for transmission on the PUCCH, set ;
-	the CSI fields of all CSI reports, in the order from upper part to lower part in Table 6.3.1.1.2-12, are mapped to the UCI bit sequence  starting with , where  is the number of CSI bits.
If at least one of the CSI reports for transmission on a PUCCH is of two parts, two UCI bit sequences are generated,  and , according to the following, where  and :
-	if there is HARQ-ACK for transmission on the PUCCH, the HARQ-ACK bits are mapped to the UCI bit sequence , where  for , the HARQ-ACK bit sequence  is given by Clause 9.1 of [5, TS38.213], and  is number of HARQ-ACK bits; if there is no HARQ-ACK for transmission on the PUCCH, set ;
-	if there is SR for transmission on the PUCCH, set  for , where the SR bit sequence  is given by Clause 9.2.5.1 of [5, TS 38.213]; if there is no SR for transmission on the PUCCH, set ;
    ```
  - **Chunk 4** `910ed9bc-4506-5b9d-a081-fbcbadcad287` (`TS 38.212`, `Rel-17`, `cl.6.3.1.1.3`):
    ```text
CONTEXT PATH: 6 Uplink transport channels and control information > 6.3 Uplink control information > 6.3.1 Uplink control information on PUCCH > 6.3.1.1 UCI bit sequence generation > 6.3.1.1.3 HARQ-ACK/SR and CSI
---
If none of the CSI reports for transmission on a PUCCH is of two parts, the UCI bit sequence  is generated according to the following, where :
-	if there is HARQ-ACK for transmission on the PUCCH, the HARQ-ACK bits are mapped to the UCI bit sequence , where  for , the HARQ-ACK bit sequence  is given by Clause 9.1 of [5, TS38.213], and  is number of HARQ-ACK bits; if there is no HARQ-ACK for transmission on the PUCCH, set ;
-	if there is SR for transmission on the PUCCH, set  for , where the SR bit sequence  is given by Clause 9.2.5.1 of [5, TS 38.213]; if there is no SR for transmission on the PUCCH, set ;
-	the CSI fields of all CSI reports, in the order from upper part to lower part in Table 6.3.1.1.2-12, are mapped to the UCI bit sequence  starting with , where  is the number of CSI bits.
If at least one of the CSI reports for transmission on a PUCCH is of two parts, two UCI bit sequences are generated,  and , according to the following, where  and :
-	if there is HARQ-ACK for transmission on the PUCCH, the HARQ-ACK bits are mapped to the UCI bit sequence , where  for , the HARQ-ACK bit sequence  is given by Clause 9.1 of [5, TS38.213], and  is number of HARQ-ACK bits; if there is no HARQ-ACK for transmission on the PUCCH, set ;
-	if there is SR for transmission on the PUCCH, set  for , where the SR bit sequence  is given by Clause 9.2.5.1 of [5, TS 38.213]; if there is no SR for transmission on the PUCCH, set ;
    ```
  - **Chunk 5** `76a79cf6-d739-5965-83bc-43fdc5701b5a` (`TS 38.212`, `Rel-17`, `cl.6.3.2.1.2`):
    ```text
CONTEXT PATH: 6 Uplink transport channels and control information > 6.3 Uplink control information > 6.3.2 Uplink control information on PUSCH > 6.3.2.1 UCI bit sequence generation > 6.3.2.1.2 CSI
---
For CSI on PUSCH, two UCI bit sequences are generated,  and . The CSI fields of all CSI reports, in the order from upper part to lower part in Table 6.3.2.1.2-6, are mapped to the UCI bit sequence  starting with . The CSI fields of all CSI reports, in the order from upper part to lower part in Table 6.3.2.1.2-7, are mapped to the UCI bit sequence  starting with .
The mapping order of CSI fields of one report for CRI/RSRP or SSBRI/RSRP or CRI/RSRP/CapabilityIndex or SSBRI/RSRP/CapabilityIndex reporting is provided in Table 6.3.1.1.2-8. The mapping order of CSI fields of one report for inter-cell SSBRI/RSRP reporting is provided in Table 6.3.1.1.2-8. The mapping order of CSI fields of one report for CRI/SINR or SSBRI/SINR or CRI/SINR/CapabilityIndex or SSBRI/SINR/CapabilityIndex reporting is provided in Table 6.3.1.1.2-8A. The mapping order of CSI fields of one report for group-based CRI/RSRP or SSBRI/RSRP reporting is provided in Table 6.3.1.1.2-8B. The procedure in clause 6.3.2 described for CSI part 1 is also applicable for one report for CRI/RSRP, SSBRI/RSRP, CRI/SINR, or SSBRI/SINR reporting.
Table 6.3.2.1.2-3: Mapping order of CSI fields of one CSI report, CSI part 1
Table 6.3.2.1.2-3A: Mapping order of CSI fields of one CSI report, CSI part 1, csi-ReportMode= Mode 1
Table 6.3.2.1.2-3B: Mapping order of CSI fields of one CSI report, CSI part 1, csi-ReportMode= Mode 2
The number of zero padding bits  in Table 6.3.2.1.2-3B is 0 for 1 CSI-RS port and  for more than 1 CSI-RS port, where
    ```

---

## `FCAL-006` — `TS 38.213` (`entity_relationship` | expected `answer`)
- **Question:** In 3GPP TS 38.213 Release 17, which higher-layer parameter determines the length of the random access response window, and what defines the slot duration used?
- **Gold Expected Answer:** `ra-ResponseWindow` provides the length in slots, based on the SCS for the Type1-PDCCH CSS set.
- **Gold Claims:**
  - `FCAL-006_C1` (entailed): The length of the RAR window in number of slots is provided by higher-layer parameter ra-ResponseWindow.
  - `FCAL-006_C2` (entailed): The slot duration for the RAR window is based on the SCS for the Type1-PDCCH CSS set.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.213 Release 17, the length of the random access response window in number of slots is provided by the higher-layer parameter ra-ResponseWindow [1973b229-cea4-5317-9d9b-a71d66605f2a]. The slot duration used for the window length is based on the subcarrier spacing (SCS) for the Type1-PDCCH common search space (CSS) set [1973b229-cea4-5317-9d9b-a71d66605f2a].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=['1973b229-cea4-5317-9d9b-a71d66605f2a']`): In 3GPP TS 38.213 Release 17, the length of the random access response window in number of slots is provided by the higher-layer parameter ra-ResponseWindow.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['1973b229-cea4-5317-9d9b-a71d66605f2a']`): The slot duration used for the window length is based on the subcarrier spacing (SCS) for the Type1-PDCCH common search space (CSS) set.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `1973b229-cea4-5317-9d9b-a71d66605f2a` (`TS 38.213`, `Rel-17`, `cl.8.2`):
    ```text
CONTEXT PATH: 8 Random access procedure > 8.2 Random access response - Type-1 random access procedure
---
In response to a PRACH transmission, a UE attempts to detect a DCI format 1_0 with CRC scrambled by a corresponding RA-RNTI during a window controlled by higher layers [11, TS 38.321]. The window starts at the first symbol of the earliest CORESET the UE is configured to receive PDCCH for Type1-PDCCH CSS set, as defined in clause 10.1, that is at least one symbol, after the last symbol of the PRACH occasion corresponding to the PRACH transmission, where the symbol duration corresponds to the SCS for Type1-PDCCH CSS set as defined in clause 10.1. If  or , as defined in [4, TS 38.211], is not zero, the window starts after an additional  msec where  is defined in [4, TS 38.211] and  is provided by kmac or  if kmac is not provided. The length of the window in number of slots, based on the SCS for Type1-PDCCH CSS set, is provided by ra-ResponseWindow.
If the UE detects the DCI format 1_0 with CRC scrambled by the corresponding RA-RNTI and LSBs of a SFN field in the DCI format 1_0, if included and applicable, are same as corresponding LSBs of the SFN where the UE transmitted PRACH, and the UE receives a transport block in a corresponding PDSCH within the window, the UE passes the transport block to higher layers. The higher layers parse the transport block for a random access preamble identity (RAPID) associated with the PRACH transmission. If the higher layers identify the RAPID in RAR message(s) of the transport block, the higher layers indicate an uplink grant to the physical layer. This is referred to as random access response (RAR) UL grant in the physical layer.
    ```
  - **Chunk 2** `79ca7b91-ac1d-57f6-941b-e0f5ed4321e1` (`TS 38.213`, `Rel-18`, `cl.8.2`):
    ```text
CONTEXT PATH: 8 Random access procedure > 8.2 Random access response - Type-1 random access procedure
---
In response to a transmission of a PRACH and a PUSCH, or to a transmission of only a PRACH if the PRACH preamble is mapped to a valid PUSCH occasion, a UE attempts to detect a DCI format 1_0 with CRC scrambled by a corresponding MsgB-RNTI during a window controlled by higher layers [11, TS 38.321]. The window starts at the first symbol of the earliest CORESET the UE is configured to receive PDCCH for Type1-PDCCH CSS set, as defined in clause 10.1, that is at least one symbol, after the last symbol of the PUSCH occasion corresponding to the PRACH transmission, where the symbol duration corresponds to the SCS for Type1-PDCCH CSS set. If  or , as defined in [4, TS 38.211], is not zero, the window starts after an additional  msec where  is defined in [4, TS 38.211] and  is provided by kmac or  if kmac is not provided. The length of the window in number of slots, based on the SCS for Type1-PDCCH CSS set, is provided by msgB-ResponseWindow.
    ```
  - **Chunk 3** `a73d860e-1c3e-56be-9af5-032d4e3e8d7e` (`TS 38.213`, `Rel-18`, `cl.8.2`):
    ```text
CONTEXT PATH: 8 Random access procedure > 8.2 Random access response - Type-1 random access procedure
---
In response to a transmission of a PRACH, if the PRACH preamble is not mapped to a valid PUSCH occasion, a UE attempts to detect a DCI format 1_0 with CRC scrambled by a corresponding MsgB-RNTI during a window controlled by higher layers [11, TS 38.321]. The window starts at the first symbol of the earliest CORESET the UE is configured to receive PDCCH for Type1-PDCCH CSS set, as defined in clause 10.1, that is at least one symbol, after the last symbol of the PRACH occasion corresponding to the PRACH transmission, where the symbol duration corresponds to the SCS for Type1-PDCCH CSS set. The length of the window in number of slots, based on the SCS for Type1-PDCCH CSS set, is provided by msgB-ResponseWindow.
If the UE detects the DCI format 1_0, with CRC scrambled by the corresponding MsgB-RNTI and LSBs of a SFN field in the DCI format 1_0, if applicable, are same as corresponding LSBs of the SFN where the UE transmitted PRACH, and the UE receives a transport block in a corresponding PDSCH within the window, the UE passes the transport block to higher layers. The higher layers indicate to the physical layer
-	an uplink grant if the RAR message(s) is for fallbackRAR and a random access preamble identity (RAPID) associated with the PRACH transmission is identified, and the UE procedure continues as described in clauses 8.2, 8.3, and 8.4 when the UE detects a RAR UL grant, or
-	transmission of a PUCCH with HARQ-ACK information having ACK value if the RAR message(s) is for successRAR, where
    ```
  - **Chunk 4** `805b6f5c-9e0c-5b26-8d83-188d45c83425` (`TS 38.213`, `Rel-17`, `cl.8.2`):
    ```text
CONTEXT PATH: 8 Random access procedure > 8.2 Random access response - Type-1 random access procedure
---
In response to a transmission of a PRACH, if the PRACH preamble is not mapped to a valid PUSCH occasion, a UE attempts to detect a DCI format 1_0 with CRC scrambled by a corresponding MsgB-RNTI during a window controlled by higher layers [11, TS 38.321]. The window starts at the first symbol of the earliest CORESET the UE is configured to receive PDCCH for Type1-PDCCH CSS set, as defined in clause 10.1, that is at least one symbol, after the last symbol of the PRACH occasion corresponding to the PRACH transmission, where the symbol duration corresponds to the SCS for Type1-PDCCH CSS set. The length of the window in number of slots, based on the SCS for Type1-PDCCH CSS set, is provided by msgB-ResponseWindow.
If the UE detects the DCI format 1_0, with CRC scrambled by the corresponding MsgB-RNTI and LSBs of a SFN field in the DCI format 1_0, if applicable, are same as corresponding LSBs of the SFN where the UE transmitted PRACH, and the UE receives a transport block in a corresponding PDSCH within the window, the UE passes the transport block to higher layers. The higher layers indicate to the physical layer
-	an uplink grant if the RAR message(s) is for fallbackRAR and a random access preamble identity (RAPID) associated with the PRACH transmission is identified, and the UE procedure continues as described in clauses 8.2, 8.3, and 8.4 when the UE detects a RAR UL grant, or
-	transmission of a PUCCH with HARQ-ACK information having ACK value if the RAR message(s) is for successRAR, where
    ```
  - **Chunk 5** `37cd23e0-6762-5f1a-adfb-7a44a8956627` (`TS 38.213`, `Rel-18`, `cl.8.2`):
    ```text
CONTEXT PATH: 8 Random access procedure > 8.2 Random access response - Type-1 random access procedure
---
In response to a PRACH transmission, a UE attempts to detect a DCI format 1_0 with CRC scrambled by a corresponding RA-RNTI during a window controlled by higher layers [11, TS 38.321] if the PRACH transmission is not triggered by a PDCCH order that includes a Cell Indicator field with non-zero value; otherwise, the UE does not attempt to detect the DCI format 1_0. The window starts at the first symbol of the earliest CORESET the UE is configured to receive PDCCH for Type1-PDCCH CSS set, as defined in clause 10.1, that is at least one symbol, after the last symbol of the last PRACH occasion corresponding to the PRACH transmission, where the symbol duration corresponds to the SCS for Type1-PDCCH CSS set as defined in clause 10.1. If  or , as defined in [4, TS 38.211], is not zero, the window starts after an additional  msec where  is defined in [4, TS 38.211] and  is provided by kmac or  if kmac is not provided. The length of the window in number of slots, based on the SCS for Type1-PDCCH CSS set, is provided by ra-ResponseWindow.
    ```

---

## `FCAL-007` — `TS 38.214` (`normative_modality` | expected `answer`)
- **Question:** In 3GPP TS 38.214 Release 17, which downlink resource allocation types are supported, and which must the UE assume for scheduling grants received using DCI formats 1_0, 4_0 or 4_1?
- **Gold Expected Answer:** Types 0 and 1 are supported. The UE shall assume type 1 for all three listed formats.
- **Gold Claims:**
  - `FCAL-007_C1` (entailed): Both downlink resource allocation type 0 and resource allocation type 1 are supported.
  - `FCAL-007_C2` (entailed): The UE shall assume downlink resource allocation type 1 when the scheduling grant is received with DCI format 1_0, 4_0, or 4_1.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > According to 3GPP TS 38.214 Release 17, two downlink resource allocation schemes, type 0 and type 1, are supported [b73f0b68-2ad4-5002-b7b4-4bcd10e52961]. The UE shall assume that when the scheduling grant is received with DCI format 1_0, 4_0 or 4_1 then downlink resource allocation type 1 is used [b73f0b68-2ad4-5002-b7b4-4bcd10e52961].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=['b73f0b68-2ad4-5002-b7b4-4bcd10e52961']`): According to 3GPP TS 38.214 Release 17, two downlink resource allocation schemes, type 0 and type 1, are supported.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['b73f0b68-2ad4-5002-b7b4-4bcd10e52961']`): The UE shall assume that when the scheduling grant is received with DCI format 1_0, 4_0 or 4_1 then downlink resource allocation type 1 is used.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `eb30bc9f-ef50-5071-bd51-7ddad7186566` (`TS 38.214`, `Rel-17`, `cl.5.1.2.1`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.2 Resource allocation > 5.1.2.1 Resource allocation in time domain
---
When receiving PDSCH scheduled by DCI format 4_1, or 4_2 in PDCCH with CRC scrambled by G-RNTI for multicast, if the UE is configured with pdsch-AggregationFactor in the MBS-RNTI-SpecificConfig associated with the corresponding G-RNTI for multicast, the same symbol allocation is applied across the pdsch-AggregationFactor consecutive slots. When receiving PDSCH scheduled by DCI format 4_1 or 4_2 for multicast reception in PDCCH with CRC scrambled by G-CS-RNTI, or PDSCH without corresponding PDCCH transmission using associated SPS-Config and activated by the DCI format 4_1 or 4_2 in PDCCH with CRC scrambled by G-CS-RNTI, the same symbol allocation is applied across the pdsch-AggregationFactor in associated SPS-Config if configured, or across repetitionNumber in PDSCH-TimeDomainResourceAllocation in pdsch-ConfigMulticast if provided by an entry indicated by the 'Time domain resource assignment' field of the activating DCI, or 1 otherwise, consecutive slots. The redundancy version to be applied on the nth transmission occasion of the TB, where n = 0, 1, …pdsch-AggregationFactor -1, is determined according to table 5.1.2.1-2 and "rvid indicated by the DCI scheduling the PDSCH" in table 5.1.2.1-2 is assumed to be 0 for PDSCH scheduled without corresponding PDCCH transmission using SPS-Config and activated by DCI format 4_1 or 4_2.
    ```
  - **Chunk 2** `b73f0b68-2ad4-5002-b7b4-4bcd10e52961` (`TS 38.214`, `Rel-17`, `cl.5.1.2.2`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.2 Resource allocation > 5.1.2.2 Resource allocation in frequency domain
---
Two downlink resource allocation schemes, type 0 and type 1, are supported. The UE shall assume that when the scheduling grant is received with DCI format 1_0, 4_0 or 4_1 then downlink resource allocation type 1 is used.
If the scheduling DCI is configured to indicate the downlink resource allocation type as part of the 'Frequency domain resource assignment' field by setting a higher layer parameter resourceAllocation in PDSCH-Config to 'dynamicSwitch', for DCI format 1_1 or setting a higher layer parameter resourceAllocationDCI-1-2 in PDSCH-Config to 'dynamicSwitch' for DCI format 1_2 or setting a higher layer parameter resourceAllocation in pdsch-ConfigMulticast to 'dynamicSwitch' for DCI format 4_2, the UE shall use downlink resource allocation type 0 or type 1 as defined by this DCI field. Otherwise the UE shall use the downlink frequency resource allocation type as defined by the higher layer parameter resourceAllocation in PDSCH-Config for DCI format 1_1 or by the higher layer parameter resourceAllocationDCI-1-2 for DCI format 1_2 or by the higher layer parameter resourceAllocation in pdsch-ConfigMulticast for DCI format 4_2.
    ```
  - **Chunk 3** `13652dba-3184-5d7b-b08f-fe6e9775fa72` (`TS 38.214`, `Rel-18`, `cl.5.1.2.2`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.2 Resource allocation > 5.1.2.2 Resource allocation in frequency domain
---
Two downlink resource allocation schemes, type 0 and type 1, are supported. The UE shall assume that when the scheduling grant is received with DCI format 1_0, 4_0 or 4_1 then downlink resource allocation type 1 is used.
If the scheduling DCI is configured to indicate the downlink resource allocation type as part of the 'Frequency domain resource assignment' field by setting a higher layer parameter resourceAllocation in PDSCH-Config to 'dynamicSwitch', for DCI format 1_1 or setting a higher layer parameter resourceAllocationDCI-1-2 in PDSCH-Config to 'dynamicSwitch' for DCI format 1_2 or setting a higher layer parameter resourceAllocationDCI-1-3 in PDSCH-ConfigDCI-1-3 to 'dynamicSwitch' for DCI format 1_3 or setting a higher layer parameter resourceAllocation in pdsch-ConfigMulticast to 'dynamicSwitch' for DCI format 4_2, the UE shall use downlink resource allocation type 0 or type 1 as defined by this DCI field. Otherwise the UE shall use the downlink frequency resource allocation type as defined by the higher layer parameter resourceAllocation in PDSCH-Config for DCI format 1_1 or by the higher layer parameter resourceAllocationDCI-1-2 for DCI format 1_2 or by the higher layer parameter resourceAllocationDCI-1-3 for DCI format 1_3 or by the higher layer parameter resourceAllocation in pdsch-ConfigMulticast for DCI format 4_2.
    ```
  - **Chunk 4** `b2c11911-5411-541d-bd24-0ab35cbb2b79` (`TS 38.214`, `Rel-17`, `cl.5.1.2.2.3`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.2 Resource allocation > 5.1.2.2 Resource allocation in frequency domain > 5.1.2.2.3 Downlink resource allocation type 1 for multicast/broadcast
---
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
  - **Chunk 5** `d9173c34-c562-5731-91ab-2c3ae45fc03e` (`TS 38.214`, `Rel-18`, `cl.5.1.2.2.3`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.2 Resource allocation > 5.1.2.2 Resource allocation in frequency domain > 5.1.2.2.3 Downlink resource allocation type 1 for multicast/broadcast
---
In downlink resource allocation of type 1 scheduled using DCI format 4_0 or DCI format 4_1 with CRC scrambled by G-RNTI, G-CS-RNTI, MCCH-RNTI or Multicast MCCH-RNTI, the resource block assignment information indicates to a scheduled UE a set of contiguously allocated non-interleaved or interleaved virtual resource blocks.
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

---

## `FCAL-008` — `TS 38.321` (`entity_relationship` | expected `answer`)
- **Question:** In 3GPP TS 38.321 Release 17, how are the UE's two MAC entities assigned when SCG is configured and when DAPS handover is configured?
- **Gold Expected Answer:** SCG configuration: one for MCG and one for SCG. DAPS handover: one for source cell and one for target cell.
- **Gold Claims:**
  - `FCAL-008_C1` (entailed): When configured with SCG, the UE has one MAC entity for the MCG and one MAC entity for the SCG.
  - `FCAL-008_C2` (entailed): When configured with DAPS handover, the UE has one MAC entity for the source cell and one MAC entity for the target cell.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > According to 3GPP TS 38.321 Release 17 (clause 4.2.2), when the UE is configured with SCG, two MAC entities are configured to the UE: one for the MCG and one for the SCG [2828e65a-49ac-5069-a3e4-88a86bab0efb]. When the UE is configured with DAPS handover, two MAC entities are used by the UE: one for the source cell (source MAC entity) and one for the target cell (target MAC entity) [2828e65a-49ac-5069-a3e4-88a86bab0efb].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=['2828e65a-49ac-5069-a3e4-88a86bab0efb']`): According to 3GPP TS 38.321 Release 17 (clause 4.2.2), when the UE is configured with SCG, two MAC entities are configured to the UE: one for the MCG and one for the SCG.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['2828e65a-49ac-5069-a3e4-88a86bab0efb']`): When the UE is configured with DAPS handover, two MAC entities are used by the UE: one for the source cell (source MAC entity) and one for the target cell (target MAC entity).
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `2828e65a-49ac-5069-a3e4-88a86bab0efb` (`TS 38.321`, `Rel-17`, `cl.4.2.2`):
    ```text
CONTEXT PATH: 4 General > 4.2 MAC architecture > 4.2.2 MAC Entities
---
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
    ```
  - **Chunk 2** `5a150970-c52e-501f-b0c5-c3fff7398518` (`TS 38.321`, `Rel-18`, `cl.4.2.2`):
    ```text
CONTEXT PATH: 4 General > 4.2 MAC architecture > 4.2.2 MAC Entities
---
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
If the UE is configured with LTM candidate cell(s), there may be zero or one RACH for each LTM candidate cell, which shares the same corresponding MAC entity with Serving Cell.
    ```
  - **Chunk 3** `07be97e2-7158-5966-8073-78cf0b5da91d` (`TS 38.321`, `Rel-18`, `cl.4.2.2`):
    ```text
CONTEXT PATH: 4 General > 4.2 MAC architecture > 4.2.2 MAC Entities
---
Figure 4.2.2-1 illustrates one possible structure of the MAC entity when SCG is not configured and for each MAC entity during DAPS handover.
Figure 4.2.2-1: MAC structure overview
Figure 4.2.2-2 illustrates one possible structure for the MAC entities when MCG and SCG are configured.
Figure 4.2.2-2: MAC structure overview with two MAC entities
In addition, the MAC entity of the UE handles the following transport channel for sidelink:
-	Sidelink Shared Channel (SL-SCH);
-	Sidelink Broadcast Channel (SL-BCH).
Figure 4.2.2-3 illustrates one possible structure for the MAC entity when sidelink is configured.
Figure 4.2.2-3: MAC structure overview for sidelink
    ```
  - **Chunk 4** `1b1cee32-606e-525f-a71e-90bf5725cf2e` (`TS 38.321`, `Rel-17`, `cl.5.29`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.29 Activation/Deactivation of SCG
---
The network may activate and deactivate the configured SCG.
The MAC entity shall for the configured SCG:
1>	if upper layers indicate that SCG is activated:
2>	if BFI_COUNTER >= beamFailureInstanceMaxCount for the PSCell or the timeAlignmentTimer associated with PTAG is not running:
3>	indicate to upper layers that a Random Access Procedure (as specified in clause 5.1.1) is needed for SCG activation.
2>	activate the SCG according to the timing defined in TS 38.133 [11].
2>	(re-)initialize any suspended configured uplink grants of configured grant Type 1 associated with this PSCell according to the stored configuration, if any, and to start in the symbol according to rules in clause 5.8.2.2;
2>	apply normal SCG operation including:
3>	SRS transmissions on the PSCell;
3>	CSI reporting for the PSCell;
3>	PDCCH monitoring on the PSCell;
3>	PUCCH transmissions on the PSCell;
3>	transmit on RACH on the PSCell;
3>	initialize Bj for each logical channel to zero.
1>	else if upper layers indicate that the SCG is deactivated:
2>	deactivate all the SCells of the SCG according to clause 5.9;
2>	deactivate SCG according to the timing defined in TS 38.133 [11];
2>	clear any configured downlink assignment and any configured uplink grant Type 2 associated with the PSCell respectively;
2>	suspend any configured uplink grant Type 1 associated with the PSCell;
2>	reset MAC according to clause 5.12.
1>	if the SCG is deactivated:
2>	not transmit SRS on the PSCell;
2>	not report CSI for the PSCell;
2>	not transmit on UL-SCH on the PSCell;
2>	not transmit PUCCH on the PSCell;
    ```
  - **Chunk 5** `38201aa0-c848-5950-9dc3-0f49c06165eb` (`TS 38.321`, `Rel-18`, `cl.5.29`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.29 Activation/Deactivation of SCG
---
The network may activate and deactivate the configured SCG.
The MAC entity shall for the configured SCG:
1>	if upper layers indicate that SCG is activated:
2>	if BFI_COUNTER >= beamFailureInstanceMaxCount for the PSCell or the timeAlignmentTimer associated with PTAG is not running:
3>	indicate to upper layers that a Random Access Procedure (as specified in clause 5.1.1) is needed for SCG activation.
2>	activate the SCG according to the timing defined in TS 38.133 [11].
2>	(re-)initialize any suspended configured uplink grants of configured grant Type 1 associated with this PSCell according to the stored configuration, if any, and to start in the symbol according to rules in clause 5.8.2.2;
2>	apply normal SCG operation including:
3>	SRS transmissions on the PSCell;
3>	CSI reporting for the PSCell;
3>	PDCCH monitoring on the PSCell;
3>	PUCCH transmissions on the PSCell;
3>	transmit on RACH on the PSCell;
3>	initialize Bj for each logical channel to zero.
1>	else if upper layers indicate that the SCG is deactivated:
2>	deactivate all the SCells of the SCG according to clause 5.9;
2>	deactivate SCG according to the timing defined in TS 38.133 [11];
2>	clear any configured downlink assignment and any configured uplink grant Type 2 associated with the PSCell respectively;
2>	suspend any configured uplink grant Type 1 associated with the PSCell;
2>	reset MAC according to clause 5.12;
2>	flush all HARQ buffers associated with the PSCell.
1>	if the SCG is deactivated:
2>	not transmit SRS on the PSCell;
2>	not report CSI for the PSCell;
2>	not transmit on UL-SCH on the PSCell;
    ```

---

## `FCAL-009` — `TS 38.322` (`conditional_requirement` | expected `answer`)
- **Question:** In 3GPP TS 38.322 Release 17, when notified of a transmission opportunity by the lower layer, what segmentation action shall the transmitting UM RLC entity perform?
- **Gold Expected Answer:** Segment RLC SDUs if needed so that corresponding UMD PDUs, with headers updated as needed, fit within the total size indicated by the lower layer.
- **Gold Claims:**
  - `FCAL-009_C1` (entailed): When notified of a transmission opportunity by the lower layer, the transmitting UM RLC entity shall segment RLC SDUs if needed so that the corresponding UMD PDUs, with updated RLC headers as needed, fit within the total size indicated by the lower layer.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.322 Release 17, when notified of a transmission opportunity by the lower layer, the transmitting UM RLC entity shall segment the RLC SDUs, if needed, so that the corresponding UMD PDUs, with RLC headers updated as needed, fit within the total size of RLC PDU(s) indicated by the lower layer [ba555062-250d-52de-b3f3-f844055f9166].
- **Extracted Claims (`legacy_v2`, count=`1`):**
  - **`C1`** (`cits=['ba555062-250d-52de-b3f3-f844055f9166']`): In 3GPP TS 38.322 Release 17, when notified of a transmission opportunity by the lower layer, the transmitting UM RLC entity shall segment the RLC SDUs, if needed, so that the corresponding UMD PDUs, with RLC headers updated as needed, fit within the total size of RLC PDU(s) indicated by the lower layer.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `08b48b73-2c3c-54b2-a843-6d1e07e83643` (`TS 38.322`, `Rel-18`, `cl.4.2.1.2.2`):
    ```text
CONTEXT PATH: 4 General > 4.2 RLC architecture > 4.2.1 RLC entities > 4.2.1.2 UM RLC entity > 4.2.1.2.2 Transmitting UM RLC entity
---
The transmitting UM RLC entity generates UMD PDU(s) for each RLC SDU. It shall include relevant RLC headers in the UMD PDU. When notified of a transmission opportunity by the lower layer, the transmitting UM RLC entity shall segment the RLC SDUs, if needed, so that the corresponding UMD PDUs, with RLC headers updated as needed, fit within the total size of RLC PDU(s) indicated by lower layer.
    ```
  - **Chunk 2** `ba555062-250d-52de-b3f3-f844055f9166` (`TS 38.322`, `Rel-17`, `cl.4.2.1.2.2`):
    ```text
CONTEXT PATH: 4 General > 4.2 RLC architecture > 4.2.1 RLC entities > 4.2.1.2 UM RLC entity > 4.2.1.2.2 Transmitting UM RLC entity
---
The transmitting UM RLC entity generates UMD PDU(s) for each RLC SDU. It shall include relevant RLC headers in the UMD PDU. When notified of a transmission opportunity by the lower layer, the transmitting UM RLC entity shall segment the RLC SDUs, if needed, so that the corresponding UMD PDUs, with RLC headers updated as needed, fit within the total size of RLC PDU(s) indicated by lower layer.
    ```
  - **Chunk 3** `114b85c3-cc3a-55fd-8452-85967c3d04a2` (`TS 38.322`, `Rel-17`, `cl.4.2.1.3.2`):
    ```text
CONTEXT PATH: 4 General > 4.2 RLC architecture > 4.2.1 RLC entities > 4.2.1.3 AM RLC entity > 4.2.1.3.2 Transmitting side
---
The transmitting side of an AM RLC entity generates AMD PDU(s) for each RLC SDU. When notified of a transmission opportunity by the lower layer, the transmitting AM RLC entity shall segment the RLC SDUs, if needed, so that the corresponding AMD PDUs, with RLC headers updated as needed, fit within the total size of RLC PDU(s) indicated by lower layer.
The transmitting side of an AM RLC entity supports retransmission of RLC SDUs or RLC SDU segments (ARQ):
-	if the RLC SDU or RLC SDU segment to be retransmitted (including the RLC header) does not fit within the total size of RLC PDU(s) indicated by lower layer at the particular transmission opportunity notified by lower layer, the AM RLC entity can segment the RLC SDU or re-segment the RLC SDU segments into RLC SDU segments;
-	the number of re-segmentation is not limited.
When the transmitting side of an AM RLC entity forms AMD PDUs from RLC SDUs or RLC SDU segments, it shall:
-	include relevant RLC headers in the AMD PDU.
    ```
  - **Chunk 4** `c89d54aa-2d97-5ec7-beb2-b02597aa86f1` (`TS 38.322`, `Rel-18`, `cl.4.2.1.3.2`):
    ```text
CONTEXT PATH: 4 General > 4.2 RLC architecture > 4.2.1 RLC entities > 4.2.1.3 AM RLC entity > 4.2.1.3.2 Transmitting side
---
The transmitting side of an AM RLC entity generates AMD PDU(s) for each RLC SDU. When notified of a transmission opportunity by the lower layer, the transmitting AM RLC entity shall segment the RLC SDUs, if needed, so that the corresponding AMD PDUs, with RLC headers updated as needed, fit within the total size of RLC PDU(s) indicated by lower layer.
The transmitting side of an AM RLC entity supports retransmission of RLC SDUs or RLC SDU segments (ARQ):
-	if the RLC SDU or RLC SDU segment to be retransmitted (including the RLC header) does not fit within the total size of RLC PDU(s) indicated by lower layer at the particular transmission opportunity notified by lower layer, the AM RLC entity can segment the RLC SDU or re-segment the RLC SDU segments into RLC SDU segments;
-	the number of re-segmentation is not limited.
When the transmitting side of an AM RLC entity forms AMD PDUs from RLC SDUs or RLC SDU segments, it shall:
-	include relevant RLC headers in the AMD PDU.
    ```
  - **Chunk 5** `8c1a2e07-eec4-52bb-be37-887bf90ff2ed` (`TS 38.322`, `Rel-18`, `cl.5.3.3.2`):
    ```text
CONTEXT PATH: 5 Procedures > 5.3 ARQ procedures > 5.3.3 Polling > 5.3.3.2 Transmission of a AMD PDU
---
Upon notification of a transmission opportunity by lower layer, for each AMD PDU submitted for transmission such that the AMD PDU contains either a not previously transmitted RLC SDU or an RLC SDU segment containing not previously transmitted byte segment, the transmitting side of an AM RLC entity shall:
-	increment PDU_WITHOUT_POLL by one;
-	increment BYTE_WITHOUT_POLL by every new byte of Data field element that it maps to the Data field of the AMD PDU;
-	if PDU_WITHOUT_POLL >= pollPDU; or
-	if BYTE_WITHOUT_POLL >= pollByte:
-	include a poll in the AMD PDU as described below.
Upon notification of a transmission opportunity by lower layer, for each AMD PDU submitted for transmission, the transmitting side of an AM RLC entity shall:
-	if both the transmission buffer and the retransmission buffer becomes empty (excluding transmitted RLC SDUs or RLC SDU segments awaiting acknowledgements) after the transmission of the AMD PDU; or
-	if no new RLC SDU can be transmitted after the transmission of the AMD PDU (e.g. due to window stalling);
-	include a poll in the AMD PDU as described below.
NOTE:	Empty RLC buffer (excluding transmitted RLC SDUs or RLC SDU segments awaiting acknowledgements) should not lead to unnecessary polling when data awaits in the upper layer. Details are left up to UE implementation.
To include a poll in an AMD PDU, the transmitting side of an AM RLC entity shall:
-	set the P field of the AMD PDU to "1";
-	set PDU_WITHOUT_POLL to 0;
-	set BYTE_WITHOUT_POLL to 0.
    ```

---

## `FCAL-010` — `TS 38.323` (`numeric_parameter` | expected `answer`)
- **Question:** In 3GPP TS 38.323 Release 17, what is the UDC header size, and where shall it be located if both SDAP and UDC are configured for a DRB?
- **Gold Expected Answer:** 1 byte; after the SDAP header under the specified condition.
- **Gold Claims:**
  - `FCAL-010_C1` (entailed): The UDC header size is 1 byte.
  - `FCAL-010_C2` (entailed): If both SDAP and UDC are configured for a DRB, the UDC header shall be located after the SDAP header.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.323 Release 17, the UDC header size is 1 byte [e6040a1e-2a19-5893-a9d1-ec6233d69e95]. If both SDAP and UDC are configured for a DRB, the UDC header shall be located after the SDAP header [e6040a1e-2a19-5893-a9d1-ec6233d69e95].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=['e6040a1e-2a19-5893-a9d1-ec6233d69e95']`): In 3GPP TS 38.323 Release 17, the UDC header size is 1 byte.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['e6040a1e-2a19-5893-a9d1-ec6233d69e95']`): If both SDAP and UDC are configured for a DRB, the UDC header shall be located after the SDAP header.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `664945bf-e4bf-5dd3-9e3c-afe8f590baab` (`TS 38.323`, `Rel-17`, `cl.4.2.2`):
    ```text
CONTEXT PATH: 4 General > 4.2 Architecture > 4.2.2 PDCP entities
---
The PDCP entities are located in the PDCP sublayer. Several PDCP entities may be defined for a UE. Each PDCP entity is carrying the data of one radio bearer. A PDCP entity is associated either to the control plane or the user plane depending on which radio bearer it is carrying data for.
Figure 4.2.2-1 represents the functional view of the PDCP entity for the PDCP sublayer; it should not restrict implementation. The figure is based on the radio interface protocol architecture defined in TS 38.300 [2].
For split bearers and DAPS bearers, routing is performed in the transmitting PDCP entity.
A PDCP entity associated with DRB can be configured by upper layers TS 38.331 [3] to use header compression or uplink data compression (UDC). A PDCP entity associated with MRB can be configured by upper layers TS 38.331 [3] to use header compression. In this version of the specification, the robust header compression protocol (ROHC), the Ethernet header compression protocol (EHC) and UDC are supported. Each header compression protocol is independently configured for a DRB/MRB.
Figure 4.2.2-1: PDCP layer, functional view
Figure 4.2.2-2 represents the functional view of the PDCP entity associated with the DAPS bearer for the PDCP sublayer; it should not restrict implementation. The figure is based on the radio interface protocol architecture defined in TS 38.300 [2].
For DAPS bearers, the PDCP entity is configured with two sets of security functions and keys and two sets of header compression protocols.
Figure 4.2.2-2: PDCP layer associated with DAPS bearer, functional view
    ```
  - **Chunk 2** `380a9b82-12e1-5633-a04f-591d527cb744` (`TS 38.323`, `Rel-17`, `cl.5.14.2`):
    ```text
CONTEXT PATH: 5 Procedures > 5.14 Uplink Data compression and decompression > 5.14.2 Configuration of UDC
---
The PDCP entities associated with DRBs can be configured by upper layers, see TS 38.331 [3], to use UDC. If UDC is configured, the UE shall apply UDC compression function (details see Annex B) to process the received PDCP SDU from upper layers corresponding to the configured DRB. The size of compression buffer is configured by upper layers via bufferSize. If pre-defined dictionary is configured by upper layers, the UE shall first set the compression buffer to all zeros and then prefill the configured pre-defined dictionary in the compression buffer upon configuration of UDC. If pre-defined dictionary is not configured by upper layers, UE shall set the compression buffer to all zeros.
    ```
  - **Chunk 3** `d3416878-462d-5416-9e7c-62329bc2817d` (`TS 38.323`, `Rel-18`, `cl.5.14.2`):
    ```text
CONTEXT PATH: 5 Procedures > 5.14 Uplink Data compression and decompression > 5.14.2 Configuration of UDC
---
The PDCP entities associated with DRBs can be configured by upper layers, see TS 38.331 [3], to use UDC. If UDC is configured, the UE shall apply UDC compression function (details see Annex B) to process the received PDCP SDU from upper layers corresponding to the configured DRB. The size of compression buffer is configured by upper layers via bufferSize. If pre-defined dictionary is configured by upper layers, the UE shall first set the compression buffer to all zeros and then prefill the configured pre-defined dictionary in the compression buffer upon configuration of UDC. If pre-defined dictionary is not configured by upper layers, UE shall set the compression buffer to all zeros.
    ```
  - **Chunk 4** `f80c4366-0776-5d71-8797-ab41e231fbd0` (`TS 38.323`, `Rel-18`, `cl.5.14.3`):
    ```text
CONTEXT PATH: 5 Procedures > 5.14 Uplink Data compression and decompression > 5.14.3 UDC header
---
UDC header (1 byte) is added in UDC compression function followed by UDC data block. The UDC header contains the information about whether the current PDCP SDU is compressed by UDC protocol or not. Only the compressed packets are stored in the buffer. The UDC header also contains a reset bit to inform the decompressor that the compression buffer has been reset. The validation bits (checksum) of the compression buffer are also contained in UDC header. Checksum mechanism could be used to resolve miss-match (if any) between the compression and de-compression buffers. If both SDAP and UDC are configured for a DRB, the UDC header shall be located after the SDAP header. Figure 5.14.3-1 shows the location of the UDC header in a PDCP data PDU.
Figure 5.14.3-1: Location of UDC header in a PDCP Data PDU
    ```
  - **Chunk 5** `e6040a1e-2a19-5893-a9d1-ec6233d69e95` (`TS 38.323`, `Rel-17`, `cl.5.14.3`):
    ```text
CONTEXT PATH: 5 Procedures > 5.14 Uplink Data compression and decompression > 5.14.3 UDC header
---
UDC header (1 byte) is added in UDC compression function followed by UDC data block. The UDC header contains the information about whether the current PDCP SDU is compressed by UDC protocol or not. Only the compressed packets are stored in the buffer. The UDC header also contains a reset bit to inform the decompressor that the compression buffer has been reset. The validation bits (checksum) of the compression buffer are also contained in UDC header. Checksum mechanism could be used to resolve miss-match (if any) between the compression and de-compression buffers. If both SDAP and UDC are configured for a DRB, the UDC header shall be located after the SDAP header. Figure 5.14.3-1 shows the location of the UDC header in a PDCP data PDU.
Figure 5.14.3-1: Location of UDC header in a PDCP Data PDU
    ```

---

## `FCAL-011` — `TS 38.331` (`numeric_parameter` | expected `answer`)
- **Question:** In 3GPP TS 38.331 Release 17, what are the normal transmission periodicities of MIB and SIB1, and what exception applies to MIB when the SSB period exceeds 80 ms?
- **Gold Expected Answer:** MIB: 80 ms. SIB1: 160 ms. If the SSB period exceeds 80 ms, MIB follows the SSB periodicity.
- **Gold Claims:**
  - `FCAL-011_C1` (entailed): The MIB has a normal transmission periodicity of 80 ms.
  - `FCAL-011_C2` (entailed): The SIB1 has a normal transmission periodicity of 160 ms.
  - `FCAL-011_C3` (entailed): If the period of SSB is larger than 80 ms, the MIB is transmitted with the same periodicity as that of SSB.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > According to 3GPP TS 38.331 Release 17, the MIB is always transmitted on the BCH with a periodicity of 80 ms and repetitions made within 80 ms [4f00a2a8-5c41-5f48-9f1c-3519c7315b00]. SIB1 is transmitted on the DL-SCH with a periodicity of 160 ms and variable transmission repetition periodicity within 160 ms, with a default transmission repetition periodicity of 20 ms (though the actual transmission repetition periodicity is up to network implementation) [4f00a2a8-5c41-5f48-9f1c-3519c7315b00]. Regarding the exception for MIB, if the period of the SSB is larger than 80 ms, the MIB is transmitted with the same periodicity as that of the SSB [4f00a2a8-5c41-5f48-9f1c-3519c7315b00].
- **Extracted Claims (`legacy_v2`, count=`3`):**
  - **`C1`** (`cits=['4f00a2a8-5c41-5f48-9f1c-3519c7315b00']`): According to 3GPP TS 38.331 Release 17, the MIB is always transmitted on the BCH with a periodicity of 80 ms and repetitions made within 80 ms.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['4f00a2a8-5c41-5f48-9f1c-3519c7315b00']`): SIB1 is transmitted on the DL-SCH with a periodicity of 160 ms and variable transmission repetition periodicity within 160 ms, with a default transmission repetition periodicity of 20 ms (though the actual transmission repetition periodicity is up to network implementation).
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C3`** (`cits=['4f00a2a8-5c41-5f48-9f1c-3519c7315b00']`): Regarding the exception for MIB, if the period of the SSB is larger than 80 ms, the MIB is transmitted with the same periodicity as that of the SSB.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `4f00a2a8-5c41-5f48-9f1c-3519c7315b00` (`TS 38.331`, `Rel-17`, `cl.5.2.1`):
    ```text
CONTEXT PATH: 5 Procedures > 5.2 System information > 5.2.1 Introduction
---
[5.2 System information]

System Information (SI) is divided into the MIB and a number of SIBs and posSIBs where:
-	the MIB is always transmitted on the BCH with a periodicity of 80 ms and repetitions made within 80 ms (TS 38.212 [17], clause 7.1) and it includes parameters that are needed to acquire SIB1 from the cell. The first transmission of the MIB is scheduled in subframes as defined in TS 38.213 [13], clause 4.1 and repetitions are scheduled according to the period of SSB;
NOTE 1:	If the period of SSB is larger than 80 ms, the MIB is transmitted with the same periodicity as that of SSB.
-	the SIB1 is transmitted on the DL-SCH with a periodicity of 160 ms and variable transmission repetition periodicity within 160 ms as specified in TS 38.213 [13], clause 13. The default transmission repetition periodicity of SIB1 is 20 ms but the actual transmission repetition periodicity is up to network implementation. For SSB and CORESET multiplexing pattern 1, SIB1 repetition transmission period is 20 ms. For SSB and CORESET multiplexing pattern 2/3, SIB1 transmission repetition period is the same as the SSB period (TS 38.213 [13], clause 13). SIB1 includes information regarding the availability and scheduling (e.g. mapping of SIBs to SI message, periodicity, SI-window size) of other SIBs with an indication whether one or more SIBs are only provided on-demand and, in that case, the configuration needed by the UE to perform the SI request. SIB1 is cell-specific SIB;
    ```
  - **Chunk 2** `795ed015-0779-504e-90c6-df83ab13cef9` (`TS 38.331`, `Rel-18`, `cl.5.2.1`):
    ```text
CONTEXT PATH: 5 Procedures > 5.2 System information > 5.2.1 Introduction
---
[5.2 System information]

System Information (SI) is divided into the MIB and a number of SIBs and posSIBs where:
-	the MIB is always transmitted on the BCH with a periodicity of 80 ms and repetitions made within 80 ms (TS 38.212 [17], clause 7.1) and it includes parameters that are needed to acquire SIB1 from the cell. The first transmission of the MIB is scheduled in subframes as defined in TS 38.213 [13], clause 4.1 and repetitions are scheduled according to the period of SSB;
NOTE 1:	If the period of SSB is larger than 80 ms, the MIB is transmitted with the same periodicity as that of SSB.
-	the SIB1 is transmitted on the DL-SCH with a periodicity of 160 ms and variable transmission repetition periodicity within 160 ms as specified in TS 38.213 [13], clause 13. The default transmission repetition periodicity of SIB1 is 20 ms but the actual transmission repetition periodicity is up to network implementation. For SSB and CORESET multiplexing pattern 1, SIB1 repetition transmission period is 20 ms. For SSB and CORESET multiplexing pattern 2/3, SIB1 transmission repetition period is the same as the SSB period (TS 38.213 [13], clause 13). SIB1 includes information regarding the availability and scheduling (e.g. mapping of SIBs to SI message, periodicity, SI-window size) of other SIBs with an indication whether one or more SIBs are only provided on-demand and, in that case, the configuration needed by the UE to perform the SI request. SIB1 is cell-specific SIB;
    ```
  - **Chunk 3** `ab0c9b1c-6e4a-5a65-b7ba-e1609e973f15` (`TS 38.331`, `Rel-18`, `cl.5.2.1`):
    ```text
CONTEXT PATH: 5 Procedures > 5.2 System information > 5.2.1 Introduction
---
Each SIB and posSIB is contained at most once in an SI message.
For SIBs and posSIBs with segments, the segments contained in SI messages are transmitted according to the SI message periodicity, with one segment of a particular sibType/posSibType in each SI message;
-	For a UE in RRC_CONNECTED, the network can provide system information through dedicated signalling using the RRCReconfiguration message, e.g. if the UE has an active BWP with no common search space configured to monitor system information, paging, or upon request from the UE;
-	For a UE in RRC_CONNECTED, the network may provide multiple segments of a posSIB of the same posSIB type through dedicated signalling using the RRCReconfiguration message;
-	For PSCell and SCells, the network provides the required SI by dedicated signalling, i.e. within an RRCReconfiguration message. Nevertheless, the UE shall acquire MIB of the PSCell to get SFN timing of the SCG (which may be different from MCG). Upon change of relevant SI for SCell, the network releases and adds the concerned SCell. For PSCell, the required SI can only be changed with Reconfiguration with Sync.
NOTE 2:	The physical layer imposes a limit to the maximum size a SIB can take. The maximum SIB1 or SI message size is 2976 bits.
    ```
  - **Chunk 4** `8f7818df-615a-5032-9b39-960204ed1ae3` (`TS 38.331`, `Rel-18`, `cl.5.2.2.3.1`):
    ```text
CONTEXT PATH: 5 Procedures > 5.2 System information > 5.2.2 System information acquisition > 5.2.2.3 Acquisition of System Information > 5.2.2.3.1 Acquisition of MIB and SIB1
---
2>	if ssb-SubcarrierOffset indicates SIB1 is transmitted in the cell (TS 38.213 [13]) and if SIB1 acquisition is required for the UE:
3>	acquire the SIB1, which is scheduled as specified in TS 38.213 [13];
3>	if the UE is unable to acquire the SIB1:
4>	perform the actions as specified in clause 5.2.2.5;
3>	else:
4>	upon acquiring SIB1, perform the actions specified in clause 5.2.2.4.2.
2>	else if SIB1 acquisition is required for the UE and ssb-SubcarrierOffset indicates that SIB1 is not scheduled in the cell:
3>	perform the actions as specified in clause 5.2.2.5.
NOTE 1:	The UE in RRC_CONNECTED is only required to acquire broadcasted SIB1 if the UE can acquire it without disrupting unicast or MBS multicast data reception, i.e., the broadcast and unicast/MBS multicast beams are quasi co-located. The UE in RRC_INACTIVE state while T319a is running, is only required to acquire broadcasted SIB1 and MIB if the UE can acquire them without disrupting unicast data reception, i.e. the broadcast and unicast beams are quasi co-located.
NOTE 2:	UE in RRC_INACTIVE that does not support inactiveStateNTN-r17 enters RRC_IDLE upon cell reselection between TN cell and NTN cell, and initiates the NAS signalling connection recovery (see TS 24.501 [23]).
    ```
  - **Chunk 5** `678a0913-c711-52c9-80de-b7cf9d6df448` (`TS 38.331`, `Rel-17`, `cl.5.2.2.4.1`):
    ```text
CONTEXT PATH: 5 Procedures > 5.2 System information > 5.2.2 System information acquisition > 5.2.2.4 Actions upon receipt of System Information > 5.2.2.4.1 Actions upon reception of the MIB
---
[5.2.2.4 Actions upon receipt of System Information]


Upon receiving the MIB the UE shall:
1>	store the acquired MIB;
1>	if the UE is in RRC_IDLE or in RRC_INACTIVE, or if the UE is in RRC_CONNECTED while T311 is running:
2>	if the access is not for NTN or the UE is not capable of NTN; and
2>	if the cellBarred in the acquired MIB is set to barred:
3>	if the UE is a RedCap UE and ssb-SubcarrierOffset indicates SIB1 is transmitted in the cell (TS 38.213 [13]):
4>	acquire the SIB1, which is scheduled as specified in TS 38.213 [13];
3>	consider the cell as barred in accordance with TS 38.304 [20];
3>	perform cell re-selection to other cells on the same frequency as the barred cell as specified in TS 38.304 [20];
2>	else:
3>	apply the received systemFrameNumber, pdcch-ConfigSIB1, subCarrierSpacingCommon, ssb-SubcarrierOffset and dmrs-TypeA-Position.
NOTE:	A UE capable of NTN access should acquire SIB1 to determine whether the cell is an NTN cell.
    ```

---

## `FCAL-012` — `TS 38.211` (`numeric_parameter` | expected `answer`)
- **Question:** In 3GPP TS 38.211 Release 17, how many subframes are contained in a frame, and which subframes belong to half-frames 0 and 1?
- **Gold Expected Answer:** Ten subframes. Half-frame 0 contains 0–4; half-frame 1 contains 5–9.
- **Gold Claims:**
  - `FCAL-012_C1` (entailed): Each frame consists of ten subframes.
  - `FCAL-012_C2` (entailed): Half-frame 0 consists of subframes 0 to 4, and half-frame 1 consists of subframes 5 to 9.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > According to 3GPP TS 38.211 Release 17, each frame consists of ten subframes [c84a667d-561d-52e2-81af-a729196cb076]. Each frame is divided into two equally-sized half-frames of five subframes each, with half-frame 0 consisting of subframes 0 – 4 and half-frame 1 consisting of subframes 5 – 9 [c84a667d-561d-52e2-81af-a729196cb076].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=['c84a667d-561d-52e2-81af-a729196cb076']`): According to 3GPP TS 38.211 Release 17, each frame consists of ten subframes.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['c84a667d-561d-52e2-81af-a729196cb076']`): Each frame is divided into two equally-sized half-frames of five subframes each, with half-frame 0 consisting of subframes 0 – 4 and half-frame 1 consisting of subframes 5 – 9.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `c69764d6-0515-5df3-a3dd-27501ed0d63f` (`TS 38.211`, `Rel-18`, `cl.4.3.1`):
    ```text
CONTEXT PATH: 4 Frame structure and physical resources > 4.3 Frame structure > 4.3.1 Frames and subframes
---
[4.3 Frame structure]


Downlink, uplink, and sidelink transmissions are organized into frames with  duration, each consisting of ten subframes of  duration. The number of consecutive OFDM symbols per subframe is . Each frame is divided into two equally-sized half-frames of five subframes each with half-frame 0 consisting of subframes 0 – 4 and half-frame 1 consisting of subframes 5 – 9.
There is one set of frames in the uplink and one set of frames in the downlink on a carrier.
Uplink frame number  for transmission from the UE shall start  before the start of the corresponding downlink frame at the UE where
-  and  are given by clause 4.2 of [5, TS 38.213], except for msgA transmission on PUSCH where  shall be used;
-	 given by clause 4.2 of [5, TS 38.213] is derived from the higher-layer parameters ta-Common, ta-CommonDrift, and ta-CommonDriftVariant if configured, otherwise ;
-	 given by clause 4.2 of [5, TS 38.213] is computed by the UE based on UE position and serving-satellite-ephemeris-related higher-layers parameters if configured, or is computed by the UE based on UE position and gNB location provided by atg-gNB-Location if configured, otherwise .
Figure 4.3.1-1: Uplink-downlink timing relation.
    ```
  - **Chunk 2** `c84a667d-561d-52e2-81af-a729196cb076` (`TS 38.211`, `Rel-17`, `cl.4.3.1`):
    ```text
CONTEXT PATH: 4 Frame structure and physical resources > 4.3 Frame structure > 4.3.1 Frames and subframes
---
[4.3 Frame structure]


Downlink, uplink, and sidelink transmissions are organized into frames with  duration, each consisting of ten subframes of  duration. The number of consecutive OFDM symbols per subframe is . Each frame is divided into two equally-sized half-frames of five subframes each with half-frame 0 consisting of subframes 0 – 4 and half-frame 1 consisting of subframes 5 – 9.
There is one set of frames in the uplink and one set of frames in the downlink on a carrier. 
Uplink frame number  for transmission from the UE shall start  before the start of the corresponding downlink frame at the UE where
-  and  are given by clause 4.2 of [5, TS 38.213], except for msgA transmission on PUSCH where  shall be used;
-	 given by clause 4.2 of [5, TS 38.213] is derived from the higher-layer parameters ta-Common, ta-CommonDrift, and ta-CommonDriftVariant if configured, otherwise ;
-	 given by clause 4.2 of [5, TS 38.213] is computed by the UE based on UE position and serving-satellite-ephemeris-related higher-layers parameters if configured, otherwise .
Figure 4.3.1-1: Uplink-downlink timing relation.
    ```

---

## `FCAL-013` — `TS 38.212` (`numeric_parameter` | expected `answer`)
- **Question:** In 3GPP TS 38.212 Release 17, what shall happen when a DCI format contains fewer than 12 information bits?
- **Gold Expected Answer:** Zeros shall be appended until its payload size equals 12 bits.
- **Gold Claims:**
  - `FCAL-013_C1` (entailed): If the number of information bits in a DCI format is less than 12 bits, zeros shall be appended to the DCI format until the payload size equals 12 bits.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > According to 3GPP TS 38.212 Release 17, if the number of information bits in a DCI format is less than 12 bits, zeros shall be appended to the DCI format until the payload size equals 12 [99f25db6-1891-57b8-8a3a-6157817ced91].
- **Extracted Claims (`legacy_v2`, count=`1`):**
  - **`C1`** (`cits=['99f25db6-1891-57b8-8a3a-6157817ced91']`): According to 3GPP TS 38.212 Release 17, if the number of information bits in a DCI format is less than 12 bits, zeros shall be appended to the DCI format until the payload size equals 12.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `99f25db6-1891-57b8-8a3a-6157817ced91` (`TS 38.212`, `Rel-17`, `cl.7.3.1`):
    ```text
CONTEXT PATH: 7 Downlink transport channels and control information > 7.3 Downlink control information > 7.3.1 DCI formats
---
The DCI formats defined in table 7.3.1-1 are supported.
Table 7.3.1-1: DCI formats
The fields defined in the DCI formats below are mapped to the information bits  to  as follows.
Each field is mapped in the order in which it appears in the description, including the zero-padding bit(s), if any, with the first field mapped to the lowest order information bit  and each successive field mapped to higher order information bits. The most significant bit of each field is mapped to the lowest order information bit for that field, e.g. the most significant bit of the first field is mapped to .
If the number of information bits in a DCI format is less than 12 bits, zeros shall be appended to the DCI format until the payload size equals 12.
The size of each DCI format is determined by the configuration of the corresponding active bandwidth part of the scheduled cell and shall be adjusted as described in clause 7.3.1.0 if necessary.
If a UE is configured with pdsch-HARQ-ACK-CodebookList-r16, pdsch-HARQ-ACK-Codebook is replaced by the relevant entry in pdsch-HARQ-ACK-CodebookList-r16 in this clause.
If a UE is configured with pdsch-HARQ-ACK-CodebookListMulticast-r17, pdsch-HARQ-ACK-Codebook is replaced by the relevant entry in pdsch-HARQ-ACK-CodebookListMulticast-r17 in this clause.
    ```
  - **Chunk 2** `30a17857-991c-5d18-af57-163899903c8b` (`TS 38.212`, `Rel-18`, `cl.7.3.1`):
    ```text
CONTEXT PATH: 7 Downlink transport channels and control information > 7.3 Downlink control information > 7.3.1 DCI formats
---
The DCI formats defined in table 7.3.1-1 are supported.
Table 7.3.1-1: DCI formats
The fields defined in the DCI formats below are mapped to the information bits  to  as follows.
Each field is mapped in the order in which it appears in the description, including the zero-padding bit(s), if any, with the first field mapped to the lowest order information bit  and each successive field mapped to higher order information bits. The most significant bit of each field is mapped to the lowest order information bit for that field, e.g. the most significant bit of the first field is mapped to .
If the number of information bits in a DCI format is less than 12 bits, zeros shall be appended to the DCI format until the payload size equals 12.
The size of each DCI format except for DCI format 0_3/1_3 is determined by the configuration of the corresponding active bandwidth part of the scheduled cell and shall be adjusted as described in clause 7.3.1.0 if necessary.
For a cell set configured by higher layer parameter mc-DCI-SetofCellsToAddModList, the size of DCI format 0_3/1_3 is determined as follows and shall be adjusted as described in Clause 7.3.1.0 if necessary:
    ```
  - **Chunk 3** `64f8347c-5e9a-536e-8049-b13734d494a2` (`TS 38.212`, `Rel-17`, `cl.7.3.1.2.1`):
    ```text
CONTEXT PATH: 7 Downlink transport channels and control information > 7.3 Downlink control information > 7.3.1 DCI formats > 7.3.1.2 DCI formats for scheduling of PDSCH > 7.3.1.2.1 Format 1_0
---
-	Reserved bits – 12 bits for operation in a cell with shared spectrum channel access in frequency range 1 or when the DCI format is monitored in common search space for operation in a cell in frequency range 2-2; otherwise 10 bits
Otherwise, all remaining fields are set as follows:
-	Time domain resource assignment – 4 bits as defined in Clause 5.1.2.1 of [6, TS 38.214]
-	VRB-to-PRB mapping – 1 bit according to Table 7.3.1.2.2-5
-	Modulation and coding scheme – 5 bits as defined in Clause 5.1.3 of [6, TS 38.214]
-	New data indicator – 1 bit
-	Redundancy version – 2 bits as defined in Table 7.3.1.1.1-2
-	HARQ process number – 4 bits
-	Downlink assignment index – 2 bits as defined in Clause 9.1.3 of [5, TS 38.213], as counter DAI
-	TPC command for scheduled PUCCH – 2 bits as defined in Clause 7.2.1 of [5, TS 38.213]
-	PUCCH resource indicator – 3 bits as defined in Clause 9.2.3 of [5, TS 38.213]
-	PDSCH-to-HARQ_feedback timing indicator – 3 bits as defined in Clause 9.2.3 of [5, TS38.213]
-	ChannelAccess-CPext – 2 bits indicating combinations of channel access type and CP extension as defined in Table 7.3.1.1.1-4, or Table 7.3.1.1.1-4A if channelAccessMode-r16 = "semiStatic" is provided, for operation in a cell with shared spectrum channel access in frequency range 1; 2 bits indicating channel access type as defined in Table 7.3.1.1.1-4B if ChannelAccessMode2-r17 is provided for operation in a cell in frequency range 2-2; 0 bits otherwise
    ```
  - **Chunk 4** `8f5f57b2-00cd-57a0-b714-b6db34e3ef5a` (`TS 38.212`, `Rel-18`, `cl.7.3.1.4.2`):
    ```text
CONTEXT PATH: 7 Downlink transport channels and control information > 7.3 Downlink control information > 7.3.1 DCI formats > 7.3.1.4 DCI formats for scheduling of sidelink > 7.3.1.4.2 Format 3_1
---
DCI format 3_1 is used for scheduling of LTE PSCCH and LTE PSSCH in one cell.
The following information is transmitted by means of the DCI format 3_1 with CRC scrambled by SL Semi-Persistent Scheduling V-RNTI:
-	Timing offset - 3 bits determined by higher layer parameter sl-TimeOffsetEUTRA-List, as defined in clause 16.6 of [5, TS 38.213]
-	Carrier indicator -3 bits as defined in 5.3.3.1.9A of [11, TS 36.212].
-	Lowest index of the subchannel allocation to the initial transmission -  bits as defined in 5.3.3.1.9A of [11, TS 36.212].
-	Frequency resource location of initial transmission and retransmission, as defined in 5.3.3.1.9A of [11, TS 36.212]
-	Time gap between initial transmission and retransmission, as defined in 5.3.3.1.9A of [11, TS 36.212]
-	SL index - 2 bits as defined in 5.3.3.1.9A of [11, TS 36.212]
-	SL SPS configuration index - 3 bits as defined in clause 5.3.3.1.9A of [11, TS 36.212].
-	Activation/release indication - 1 bit as defined in clause 5.3.3.1.9A of [11, TS 36.212].
If the UE is configured to monitor DCI format 3_0 and/or DCI format 3_2 and the number of information bits in DCI format 3_1 is less than the larger payload size of DCI format 3_0 if configured and DCI format 3_2 if configured, zeros shall be appended to DCI format 3_1 until the payload size equals the larger payload size of DCI format 3_0 if configured and DCI format 3_2 if configured.
    ```
  - **Chunk 5** `ea516bb3-57e2-5c4a-b736-063be55c88d1` (`TS 38.212`, `Rel-17`, `cl.7.3.1.4.2`):
    ```text
CONTEXT PATH: 7 Downlink transport channels and control information > 7.3 Downlink control information > 7.3.1 DCI formats > 7.3.1.4 DCI formats for scheduling of sidelink > 7.3.1.4.2 Format 3_1
---
DCI format 3_1 is used for scheduling of LTE PSCCH and LTE PSSCH in one cell. 
The following information is transmitted by means of the DCI format 3_1 with CRC scrambled by SL Semi-Persistent Scheduling V-RNTI:
-	Timing offset – 3 bits determined by higher layer parameter sl-TimeOffsetEUTRA-List, as defined in clause 16.6 of [5, TS 38.213] 
-	Carrier indicator –3 bits as defined in 5.3.3.1.9A of [11, TS 36.212].
-	Lowest index of the subchannel allocation to the initial transmission -  bits as defined in 5.3.3.1.9A of [11, TS 36.212].
-	Frequency resource location of initial transmission and retransmission, as defined in 5.3.3.1.9A of [11, TS 36.212]
-	Time gap between initial transmission and retransmission, as defined in 5.3.3.1.9A of [11, TS 36.212]
-	SL index – 2 bits as defined in 5.3.3.1.9A of [11, TS 36.212]
-	SL SPS configuration index – 3 bits as defined in clause 5.3.3.1.9A of [11, TS 36.212].
-	Activation/release indication – 1 bit as defined in clause 5.3.3.1.9A of [11, TS 36.212].
If the UE is configured to monitor DCI format 3_0 and the number of information bits in DCI format 3_1 is less than the payload of DCI format 3_0, zeros shall be appended to DCI format 3_1 until the payload size equals that of DCI format 3_0.
    ```

---

## `FCAL-014` — `TS 38.213` (`conditional_requirement` | expected `answer`)
- **Question:** In 3GPP TS 38.213 Release 17, on detecting DCI format 2_1 for a configured serving cell, what may the UE assume about indicated resources, and which reception is excluded from this indication?
- **Gold Expected Answer:** When detecting DCI format 2_1 for a configured serving cell, the UE may assume that no transmission to the UE is present in the indicated PRBs and symbols of the last monitoring period. The indication does not apply to SS/PBCH block reception.
- **Gold Claims:**
  - `FCAL-014_C1` (entailed): On detecting DCI format 2_1 for a configured serving cell, the UE may assume that no transmission to the UE is present in the indicated PRBs and symbols of the last monitoring period.
  - `FCAL-014_C2` (entailed): The indication of PRBs and symbols from DCI format 2_1 is not applicable to SS/PBCH block reception.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > According to 3GPP TS 38.213 Release 17 (clause 11.2), if a UE detects a DCI format 2_1 for a serving cell from the configured set of serving cells, the UE may assume that no transmission to the UE is present in PRBs and in symbols that are indicated by the DCI format 2_1, from a set of PRBs and a set of symbols of the last monitoring period [38d70c29-314d-51b7-badf-0a1c5ae6940f]. Furthermore, the indication by the DCI format 2_1 is not applicable to receptions of SS/PBCH blocks [38d70c29-314d-51b7-badf-0a1c5ae6940f].
- **Extracted Claims (`legacy_v2`, count=`3`):**
  - **`C1`** (`cits=['38d70c29-314d-51b7-badf-0a1c5ae6940f']`): According to 3GPP TS 38.213 Release 17 (clause 11.2), if a UE detects a DCI format 2_1 for a serving cell from the configured set of serving cells, the UE may assume that no transmission to the UE is present in PRBs.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['38d70c29-314d-51b7-badf-0a1c5ae6940f']`): in symbols that are indicated by the DCI format 2_1, from a set of PRBs and a set of symbols of the last monitoring period.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C3`** (`cits=['38d70c29-314d-51b7-badf-0a1c5ae6940f']`): Furthermore, the indication by the DCI format 2_1 is not applicable to receptions of SS/PBCH blocks.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `414eb2d3-a7b2-5303-bcb2-add2116baea2` (`TS 38.213`, `Rel-18`, `cl.10.3`):
    ```text
CONTEXT PATH: 10 UE procedure for receiving control information > 10.3 PDCCH monitoring indication and dormancy/non-dormancy behaviour for SCells
---
-	resourceAllocation = dynamicSwitch and all bits of the frequency domain resource assignment field in DCI format 1_1, or for one or more blocks of the frequency domain resource assignment field in DCI format 1_3, are equal to 0 or 1
the UE considers the DCI format 1_1 or the DCI format 1_3 as indicating SCell dormancy, not scheduling a PDSCH reception on a serving cell, where for DCI format 1_3 the serving cell is the one with the smallest index that is associated with a block from the one or more blocks of the frequency domain resource assignment field, and for transport block 1 interprets the sequence of fields of
-	modulation and coding scheme
-	new data indicator
-	redundancy version
and of
-	HARQ process number
-	antenna port(s) for DCI format 1_1, or for DCI format 1_3 if AntennaPortsDCI1-3 is configured as 'type2'
-	DMRS sequence initialization for DCI format 1_1
as providing a bitmap to each configured SCell, in an ascending order of the SCell index, where
-	a '0' value for a bit of the bitmap indicates an active DL BWP, provided by dormantBWP-Id, for the UE for a corresponding activated SCell
-	a '1' value for a bit of the bitmap indicates
-	an active DL BWP, provided by firstWithinActiveTimeBWP-Id, for the UE for a corresponding activated SCell, if a current active DL BWP is the dormant DL BWP
-	a current active DL BWP, for the UE for a corresponding activated SCell, if the current active DL BWP is not the dormant DL BWP
-	the UE sets the active DL BWP to the indicated active DL BWP
    ```
  - **Chunk 2** `6bdbe4ab-a4ec-5b01-9536-98eccf82d55d` (`TS 38.213`, `Rel-18`, `cl.11.2`):
    ```text
CONTEXT PATH: 11 UE-group common signalling > 11.2 Interrupted transmission indication
---
If a UE is provided DownlinkPreemption, the UE is configured with an INT-RNTI provided by int-RNTI for monitoring PDCCH conveying DCI format 2_1 [5, TS 38.212]. The UE is additionally configured with
-	a set of serving cells by int-ConfigurationPerServingCell that includes a set of serving cell indexes provided by corresponding servingCellId and a corresponding set of locations for fields in DCI format 2_1 by positionInDCI
-	an information payload size for DCI format 2_1 by dci-PayloadSize
-	an indication granularity for time-frequency resources by timeFrequencySet
If a UE detects a DCI format 2_1 for a serving cell from the configured set of serving cells, the UE may assume that no transmission to the UE is present in PRBs and in symbols that are indicated by the DCI format 2_1, from a set of PRBs and a set of symbols of the last monitoring period. The indication by the DCI format 2_1 is not applicable to receptions of SS/PBCH blocks.
The set of PRBs is equal to the active DL BWP as defined in clause 12 and includes  PRBs.
    ```
  - **Chunk 3** `38d70c29-314d-51b7-badf-0a1c5ae6940f` (`TS 38.213`, `Rel-17`, `cl.11.2`):
    ```text
CONTEXT PATH: 11 UE-group common signalling > 11.2 Interrupted transmission indication
---
If a UE is provided DownlinkPreemption, the UE is configured with an INT-RNTI provided by int-RNTI for monitoring PDCCH conveying DCI format 2_1 [5, TS 38.212]. The UE is additionally configured with
-	a set of serving cells by int-ConfigurationPerServingCell that includes a set of serving cell indexes provided by corresponding servingCellId and a corresponding set of locations for fields in DCI format 2_1 by positionInDCI
-	an information payload size for DCI format 2_1 by dci-PayloadSize
-	an indication granularity for time-frequency resources by timeFrequencySet
If a UE detects a DCI format 2_1 for a serving cell from the configured set of serving cells, the UE may assume that no transmission to the UE is present in PRBs and in symbols that are indicated by the DCI format 2_1, from a set of PRBs and a set of symbols of the last monitoring period. The indication by the DCI format 2_1 is not applicable to receptions of SS/PBCH blocks.
The set of PRBs is equal to the active DL BWP as defined in clause 12 and includes  PRBs.
    ```
  - **Chunk 4** `3b662018-19fb-54b4-b0d7-c78c415aee1f` (`TS 38.213`, `Rel-17`, `cl.11.2`):
    ```text
CONTEXT PATH: 11 UE-group common signalling > 11.2 Interrupted transmission indication
---
If a UE detects a DCI format 2_1 in a PDCCH reception in a slot, the set of symbols is the last  symbols prior to the first symbol of the PDCCH reception in the slot where  is the PDCCH monitoring periodicity provided by the value of monitoringSlotPeriodicityAndOffset, as described in clause 10.1,  is the number of symbols per slot,  is the SCS configuration for a serving cell with mapping to a respective field in the DCI format 2_1,  is the SCS configuration of the DL BWP where the UE receives the PDCCH with the DCI format 2_1. If the UE is provided tdd-UL-DL-ConfigurationCommon, symbols indicated as uplink by tdd-UL-DL-ConfigurationCommon are excluded from the last  symbols prior to the first symbol of the PDCCH reception in the slot. The resulting set of symbols includes a number of symbols that is denoted as .
The UE does not expect to be provided values of , , and  resulting to a value of  that is not an integer. The UE does not expect to be configured by monitoringSymbolsWithinSlot with more than one PDCCH monitoring occasion for DCI format 2_1 in a slot.
A UE is provided the indication granularity for the set of PRBs and for the set of symbols by timeFrequencySet.
    ```
  - **Chunk 5** `3e55d9c6-e5aa-5061-a67f-0bc2a96a6158` (`TS 38.213`, `Rel-18`, `cl.11.2`):
    ```text
CONTEXT PATH: 11 UE-group common signalling > 11.2 Interrupted transmission indication
---
If a UE detects a DCI format 2_1 in a PDCCH reception in a slot, the set of symbols is the last  symbols prior to the first symbol of the PDCCH reception in the slot where  is the PDCCH monitoring periodicity provided by the value of monitoringSlotPeriodicityAndOffset, as described in clause 10.1,  is the number of symbols per slot,  is the SCS configuration for a serving cell with mapping to a respective field in the DCI format 2_1,  is the SCS configuration of the DL BWP where the UE receives the PDCCH with the DCI format 2_1. If the UE is provided tdd-UL-DL-ConfigurationCommon, symbols indicated as uplink by tdd-UL-DL-ConfigurationCommon are excluded from the last  symbols prior to the first symbol of the PDCCH reception in the slot. The resulting set of symbols includes a number of symbols that is denoted as .
The UE does not expect to be provided values of , , and  resulting to a value of  that is not an integer. The UE does not expect to be configured by monitoringSymbolsWithinSlot with more than one PDCCH monitoring occasion for DCI format 2_1 in a slot.
A UE is provided the indication granularity for the set of PRBs and for the set of symbols by timeFrequencySet.
    ```

---

## `FCAL-015` — `TS 38.214` (`normative_modality` | expected `answer`)
- **Question:** In 3GPP TS 38.214 Release 17, in downlink resource allocation type 0, how shall RBGs be indexed, how are they ordered in the bitmap, and what does a corresponding bit value of 1 mean?
- **Gold Expected Answer:** Increasing frequency starting from the lowest frequency of the BWP; RBG order mapped from MSB to LSB; bit 1 indicates allocation to the UE.
- **Gold Claims:**
  - `FCAL-015_C1` (entailed): In downlink resource allocation type 0, RBGs shall be indexed in the order of increasing frequency starting at the lowest frequency of the bandwidth part.
  - `FCAL-015_C2` (entailed): The RBG bitmap order maps RBGs from MSB to LSB, and a bit value of 1 indicates the RBG is allocated to the UE.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.214 Release 17, in downlink resource allocation type 0, the RBGs shall be indexed in the order of increasing frequency and starting at the lowest frequency of the bandwidth part [6dcf14e4-2bd8-539f-ad7d-c58d604a1e4b]. The order of the RBG bitmap is such that RBG 0 to RBG are mapped from MSB to LSB [6dcf14e4-2bd8-539f-ad7d-c58d604a1e4b]. A corresponding bit value of 1 in the bitmap means the RBG is allocated to the UE, and the RBG is not allocated to the UE otherwise [6dcf14e4-2bd8-539f-ad7d-c58d604a1e4b].
- **Extracted Claims (`legacy_v2`, count=`4`):**
  - **`C1`** (`cits=['6dcf14e4-2bd8-539f-ad7d-c58d604a1e4b']`): In 3GPP TS 38.214 Release 17, in downlink resource allocation type 0, the RBGs shall be indexed in the order of increasing frequency and starting at the lowest frequency of the bandwidth part.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['6dcf14e4-2bd8-539f-ad7d-c58d604a1e4b']`): The order of the RBG bitmap is such that RBG 0 to RBG are mapped from MSB to LSB.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C3`** (`cits=['6dcf14e4-2bd8-539f-ad7d-c58d604a1e4b']`): A corresponding bit value of 1 in the bitmap means the RBG is allocated to the UE.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C4`** (`cits=['6dcf14e4-2bd8-539f-ad7d-c58d604a1e4b']`): the RBG is not allocated to the UE otherwise.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `4e4d6faa-e488-5daf-b789-65914a1b96c3` (`TS 38.214`, `Rel-18`, `cl.5.1.2.2.1`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.2 Resource allocation > 5.1.2.2 Resource allocation in frequency domain > 5.1.2.2.1 Downlink resource allocation type 0
---
The bitmap is of size bits with one bitmap bit per RBG such that each RBG is addressable. The RBGs shall be indexed in the order of increasing frequency and starting at the lowest frequency of the bandwidth part. The order of RBG bitmap is such that RBG 0 to RBG are mapped from MSB to LSB. The RBG is allocated to the UE if the corresponding bit value in the bitmap is 1, the RBG is not allocated to the UE otherwise.
    ```
  - **Chunk 2** `6dcf14e4-2bd8-539f-ad7d-c58d604a1e4b` (`TS 38.214`, `Rel-17`, `cl.5.1.2.2.1`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.2 Resource allocation > 5.1.2.2 Resource allocation in frequency domain > 5.1.2.2.1 Downlink resource allocation type 0
---
In downlink resource allocation of type 0, the resource block assignment information includes a bitmap indicating the Resource Block Groups (RBGs) that are allocated to the scheduled UE where a RBG is a set of consecutive virtual resource blocks defined by higher layer parameter rbg-Size configured by PDSCH-Config and the size of the bandwidth part as defined in Table 5.1.2.2.1-1.
Table 5.1.2.2.1-1: Nominal RBG size P
The total number of RBGs () for a downlink bandwidth part i of size  PRBs is given by , where
-	the size of the first RBG is ,
-	the size of last RBG is  if  and P otherwise,
-	the size of all other RBGs is P.
In downlink resource allocation of type 0 scheduled using a DCI with CRC scrambled by G-RNTI for multicast or G-CS-RNTI, the resource block assignment information bitmap is calculated based on the description above with the following changes: the parameter  is the starting PRB of the CFR,  is the size of the common frequency resource (CFR) and the value of the higher layer parameter rbg-Size is configured by pdsch-ConfigMulticast.
The bitmap is of size bits with one bitmap bit per RBG such that each RBG is addressable. The RBGs shall be indexed in the order of increasing frequency and starting at the lowest frequency of the bandwidth part. The order of RBG bitmap is such that RBG 0 to RBG are mapped from MSB to LSB. The RBG is allocated to the UE if the corresponding bit value in the bitmap is 1, the RBG is not allocated to the UE otherwise.
    ```
  - **Chunk 3** `2b79a35e-4256-5908-a707-ed3c4f9cc66c` (`TS 38.214`, `Rel-18`, `cl.5.1.2.2.1`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.2 Resource allocation > 5.1.2.2 Resource allocation in frequency domain > 5.1.2.2.1 Downlink resource allocation type 0
---
In downlink resource allocation of type 0, the resource block assignment information includes a bitmap indicating the Resource Block Groups (RBGs) that are allocated to the scheduled UE where a RBG is a set of consecutive virtual resource blocks defined by higher layer parameter rbg-Size configured by PDSCH-Config for DCI format 1_1 or 1_2 or by higher layer parameter rbg-SizeDCI-1-3 configured by PDSCH-ConfigDCI-1-3 for DCI format 1_3 and the size of the bandwidth part as defined in Table 5.1.2.2.1-1.
Table 5.1.2.2.1-1: Nominal RBG size P
The total number of RBGs () for a downlink bandwidth part i of size  PRBs is given by , where
-	the size of the first RBG is ,
-	the size of last RBG is  if  and P otherwise,
-	the size of all other RBGs is P.
In downlink resource allocation of type 0 scheduled using a DCI with CRC scrambled by G-RNTI for multicast or G-CS-RNTI, the resource block assignment information bitmap is calculated based on the description above with the following changes: the parameter  is the starting PRB of the CFR,  is the size of the common frequency resource (CFR) and the value of the higher layer parameter rbg-Size is configured by pdsch-ConfigMulticast.
    ```
  - **Chunk 4** `dd1e7e82-9695-5153-8c34-cfaa6be9803f` (`TS 38.214`, `Rel-18`, `cl.6.1.2.2.1`):
    ```text
CONTEXT PATH: 6 Physical uplink shared channel related procedure > 6.1 UE procedure for transmitting the physical uplink shared channel > 6.1.2 Resource allocation > 6.1.2.2 Resource allocation in frequency domain > 6.1.2.2.1 Uplink resource allocation type 0
---
In uplink resource allocation of type 0, the resource block assignment information includes a bitmap indicating the Resource Block Groups (RBGs) that are allocated to the scheduled UE where a RBG is a set of consecutive virtual resource blocks defined by higher layer parameter rbg-Size for DCI format 0_1/0_2 configured in pusch-Config or rbg-SizeDCI-0-3 for DCI format 0_3 configured in pusch-ConfigDCI-0-3 and the size of the bandwidth part as defined in Table 6.1.2.2.1-1.
Table 6.1.2.2.1-1: Nominal RBG size P
The total number of RBGs () for a uplink bandwidth part i of sizePRBs is given by  where
-	the size of the first RBG is ,
-	the size of the last RBG is if and P otherwise.
-	the size of all other RBG is P.
The bitmap is of size bits with one bitmap bit per RBG such that each RBG is addressable. The RBGs shall be indexed in the order of increasing frequency of the bandwidth part and starting at the lowest frequency. The order of RBG bitmap is such that RBG 0 to RBG are mapped from MSB to LSB of the bitmap. The RBG is allocated to the UE if the corresponding bit value in the bitmap is 1, the RBG is not allocated to the UE otherwise.
In frequency range 1, only 'almost contiguous allocation' defined in [8, TS 38.101-1] is allowed as non-contiguous allocation per component carrier for UL RB allocation for CP-OFDM.
In frequency range 2, non-contiguous allocation per component carrier for UL RB allocation for CP-OFDM is not supported.
    ```
  - **Chunk 5** `e8eca556-81fa-5d37-92cf-814af412ebae` (`TS 38.214`, `Rel-17`, `cl.6.1.2.2.1`):
    ```text
CONTEXT PATH: 6 Physical uplink shared channel related procedure > 6.1 UE procedure for transmitting the physical uplink shared channel > 6.1.2 Resource allocation > 6.1.2.2 Resource allocation in frequency domain > 6.1.2.2.1 Uplink resource allocation type 0
---
In uplink resource allocation of type 0, the resource block assignment information includes a bitmap indicating the Resource Block Groups (RBGs) that are allocated to the scheduled UE where a RBG is a set of consecutive virtual resource blocks defined by higher layer parameter rbg-Size configured in pusch-Config and the size of the bandwidth part as defined in Table 6.1.2.2.1-1.
Table 6.1.2.2.1-1: Nominal RBG size P
The total number of RBGs () for a uplink bandwidth part i of sizePRBs is given by  where 
-	the size of the first RBG is ,
-	the size of the last RBG is if and P otherwise.
-	the size of all other RBG is P. 
The bitmap is of size bits with one bitmap bit per RBG such that each RBG is addressable. The RBGs shall be indexed in the order of increasing frequency of the bandwidth part and starting at the lowest frequency. The order of RBG bitmap is such that RBG 0 to RBG are mapped from MSB to LSB of the bitmap. The RBG is allocated to the UE if the corresponding bit value in the bitmap is 1, the RBG is not allocated to the UE otherwise. 
In frequency range 1, only 'almost contiguous allocation' defined in [8, TS 38.101-1] is allowed as non-contiguous allocation per component carrier for UL RB allocation for CP-OFDM.
In frequency range 2, non-contiguous allocation per component carrier for UL RB allocation for CP-OFDM is not supported.
    ```

---

## `FCAL-016` — `TS 38.321` (`normative_modality` | expected `answer`)
- **Question:** In 3GPP TS 38.321 Release 17, what restrictions apply to initiating random access on an SCell, and how many random access procedures may be ongoing simultaneously within one MAC entity?
- **Gold Expected Answer:** Initiation shall only occur through a PDCCH order with `ra-PreambleIndex` different from `0b000000`. Only one procedure may be ongoing per MAC entity.
- **Gold Claims:**
  - `FCAL-016_C1` (entailed): The Random Access procedure on an SCell shall only be initiated by a PDCCH order with ra-PreambleIndex different from 0b000000.
  - `FCAL-016_C2` (entailed): Only one Random Access procedure may be ongoing at any point in time in a MAC entity.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.321 Release 17, the Random Access procedure on an SCell shall only be initiated by a PDCCH order with ra-PreambleIndex different from 0b000000 [e296b1be-acba-598e-8854-9dc2d4a08fcf]. Furthermore, there is only one Random Access procedure ongoing at any point in time in a MAC entity [e296b1be-acba-598e-8854-9dc2d4a08fcf].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=['e296b1be-acba-598e-8854-9dc2d4a08fcf']`): In 3GPP TS 38.321 Release 17, the Random Access procedure on an SCell shall only be initiated by a PDCCH order with ra-PreambleIndex different from 0b000000.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['e296b1be-acba-598e-8854-9dc2d4a08fcf']`): Furthermore, there is only one Random Access procedure ongoing at any point in time in a MAC entity.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `e296b1be-acba-598e-8854-9dc2d4a08fcf` (`TS 38.321`, `Rel-17`, `cl.5.1.1`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.1 Random Access procedure > 5.1.1 Random Access procedure initialization
---
[5.1 Random Access procedure]

The Random Access procedure described in this clause is initiated by a PDCCH order, by the MAC entity itself, or by RRC for the events in accordance with TS 38.300 [2]. There is only one Random Access procedure ongoing at any point in time in a MAC entity. The Random Access procedure on an SCell shall only be initiated by a PDCCH order with ra-PreambleIndex different from 0b000000.
NOTE 1:	If a new Random Access procedure is triggered while another is already ongoing in the MAC entity, it is up to UE implementation whether to continue with the ongoing procedure or start with the new procedure (e.g. for SI request).
NOTE 2:	If there was an ongoing Random Access procedure that is triggered by a PDCCH order while the UE receives another PDCCH order indicating the same Random Access Preamble, PRACH mask index and uplink carrier, the Random Access procedure is considered as the same Random Access procedure as the ongoing one and not initialized again.
When a Random Access procedure is initiated, UE selects a set of Random Access resources as specified in clause 5.1.1b and initialises the following parameters for the Random Access procedure according to the values configured by RRC for the selected set of Random Access resources:
-	prach-ConfigurationIndex: the available set of PRACH occasions for the transmission of the Random Access Preamble for Msg1. These are also applicable to the MSGA PRACH if the PRACH occasions are shared between 2-step and 4-step RA types;
    ```
  - **Chunk 2** `a92bd4fd-59b6-58e7-aa02-a09b66884121` (`TS 38.321`, `Rel-18`, `cl.5.1.1`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.1 Random Access procedure > 5.1.1 Random Access procedure initialization
---
[5.1 Random Access procedure]

The Random Access procedure described in this clause is initiated by a PDCCH order, by the MAC entity itself, or by RRC for the events in accordance with TS 38.300 [2]. There is only one Random Access procedure ongoing at any point in time in a MAC entity. The Random Access procedure on an SCell or an LTM candidate cell shall only be initiated by a PDCCH order with ra-PreambleIndex different from 0b000000.
NOTE 1:	If a new Random Access procedure is triggered while another is already ongoing in the MAC entity, it is up to UE implementation whether to continue with the ongoing procedure or start with the new procedure (e.g. for SI request).
NOTE 2:	If there was an ongoing Random Access procedure that is triggered by a PDCCH order while the UE receives another PDCCH order for the same serving cell indicating the same Random Access Preamble, PRACH mask index and uplink carrier, the Random Access procedure is considered as the same Random Access procedure as the ongoing one and not initialized again.
When a Random Access procedure is initiated, UE selects a set of Random Access resources as specified in clause 5.1.1b and initialises the following parameters for the Random Access procedure according to the values configured by RRC for the selected set of Random Access resources:
-	prach-ConfigurationIndex: the available set of PRACH occasions for the transmission of the Random Access Preamble for Msg1. These are also applicable to the MSGA PRACH if the PRACH occasions are shared between 2-step and 4-step RA types;
    ```
  - **Chunk 3** `5d1f51ab-7877-55a8-87ed-4b1e34c0cf87` (`TS 38.321`, `Rel-18`, `cl.5.4.4`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.4 UL-SCH data transfer > 5.4.4 Scheduling Request
---
NOTE 5:	If the MAC entity is configured with lch-basedPrioritization, the MAC entity does not take UCI multiplexing according to the procedure specified in TS 38.213 [6] into account when determining whether the valid PUCCH resource for the SR transmission can be signalled by the physical layer and the SR transmission occasion overlaps with the PUSCH duration of an uplink grant of a MSGA payload.
NOTE 6:	When the MAC entity has PUCCH resource for pending SR for SCell beam failure recovery overlapping with PUCCH resource for pending SR for beam failure recovery of a BFD-RS set for the SR transmission occasion, it is up to UE implementation to select PUCCH resource for SCell beam failure recovery or PUCCH resource for beam failure recovery of a BFD-RS set.
NOTE 7:	If an SL-SCH resource overlaps with the PUCCH resource for the SR transmission occasion for the pending SR triggered by Uu MAC CEs except BSR/SL-BSR MAC CE, and the MAC entity is not able to perform this SR transmission simultaneously with the transmission of the SL-SCH resource, it is left to UE implementation to determine whether this SR transmission is prioritized over the SL transmission.
The MAC entity may stop, if any, ongoing Random Access procedure due to a pending SR for BSR, which was initiated by the MAC entity prior to the MAC PDU assembly and which has no valid PUCCH resources configured, if:
    ```
  - **Chunk 4** `bcfcea9c-a2f2-58ed-b440-9e5f4b6eee62` (`TS 38.321`, `Rel-17`, `cl.5.4.4`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.4 UL-SCH data transfer > 5.4.4 Scheduling Request
---
-	a MAC PDU is transmitted using a UL grant other than a UL grant provided by Random Access Response or a UL grant determined as specified in clause 5.1.2a for the transmission of the MSGA payload, and the ongoing Random Access procedure was initiated by the MAC entity prior to the MAC PDU assembly, and this PDU includes an SL-BSR MAC CE which contains buffer status up to (and including) the last event that triggered an SL-BSR (see clause 5.22.1.6) prior to the MAC PDU assembly; or
-	the SL grant(s) can accommodate all pending data available for transmission, and the ongoing Random Access procedure was initiated by the MAC entity prior to the sidelink MAC PDU assembly.
The MAC entity may stop, if any, ongoing Random Access procedure due to a pending SR for SL-CSI reporting, which has no valid PUCCH resources configured, if:
-	the SL grant can accommodate SL-CSI reporting MAC CE for transmission.
The MAC entity may stop, if any, ongoing Random Access procedure due to a pending SR for SL-DRX command indication, which has no valid PUCCH resources configured, if:
-	the SL grant can accommodate SL-DRX command indication for transmission.
The MAC entity may stop, if any, ongoing Random Access procedure due to a pending SR for BFR of an SCell, which has no valid PUCCH resources configured, if:
    ```
  - **Chunk 5** `f6af413d-34bb-5ee8-8b0f-6f0181f04770` (`TS 38.321`, `Rel-18`, `cl.5.4.4`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.4 UL-SCH data transfer > 5.4.4 Scheduling Request
---
The MAC entity may stop, if any, ongoing Random Access procedure due to a pending SR for SL-DRX command indication, which has no valid PUCCH resources configured, if:
-	the SL grant can accommodate SL-DRX command indication for transmission.
The MAC entity may stop, if any, ongoing Random Access procedure due to a pending SR for BFR of an SCell, which has no valid PUCCH resources configured, if:
-	a MAC PDU is transmitted using a UL grant other than a UL grant provided by Random Access Response or a UL grant determined as specified in clause 5.1.2a for the transmission of the MSGA payload, and this PDU contains a MAC CE for BFR which includes beam failure recovery information of that SCell; or
-	the SCell is deactivated (as specified in clause 5.9) and all triggered BFRs for SCells are cancelled.
The MAC entity may stop, if any, ongoing Random Access procedure due to a pending SR for BFR of a BFD-RS set of a Serving Cell, which has no valid PUCCH resources configured, if:
-	a MAC PDU is transmitted using a UL grant other than a UL grant provided by Random Access Response or a UL grant determined as specified in clause 5.1.2a for the transmission of the MSGA payload, and this PDU contains an Enhanced BFR MAC CE or a Truncated Enhanced BFR MAC CE which includes beam failure recovery information of that BFD-RS set of the Serving Cell.
The MAC entity may stop, if any, ongoing Random Access procedure due to a pending SR for consistent LBT failure recovery, which has no valid PUCCH resources configured, if:
    ```

---

## `FCAL-017` — `TS 38.322` (`normative_modality` | expected `answer`)
- **Question:** In 3GPP TS 38.322 Release 17, what actions shall a receiving UM RLC entity perform when it receives UMD PDUs?
- **Gold Expected Answer:** Detect lost RLC SDU segments at lower layers; reassemble RLC SDUs from the received UMD PDUs and deliver them to the upper layer as soon as they are available; discard received UMD PDUs that cannot be reassembled because a constituent UMD PDU was lost at lower layers.
- **Gold Claims:**
  - `FCAL-017_C1` (entailed): When a receiving UM RLC entity receives UMD PDUs, it shall detect the loss of RLC SDU segments at lower layers.
  - `FCAL-017_C2` (entailed): When a receiving UM RLC entity receives UMD PDUs, it shall reassemble RLC SDUs from the received UMD PDUs and deliver them to the upper layer as soon as they are available.
  - `FCAL-017_C3` (entailed): When a receiving UM RLC entity receives UMD PDUs, it shall discard received UMD PDUs that cannot be reassembled into an RLC SDU due to lower-layer loss of a constituent UMD PDU.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > According to 3GPP TS 38.322 Release 17, when a receiving UM RLC entity receives UMD PDUs, it shall: detect the loss of RLC SDU segments at lower layers; reassemble RLC SDUs from the received UMD PDUs and deliver the RLC SDUs to upper layer as soon as they are available; and discard received UMD PDUs that cannot be re-assembled into an RLC SDU due to loss at lower layers of an UMD PDU which belonged to the particular RLC SDU [8b6988f9-342a-5ed3-bebe-36f298f3d921]. Furthermore, when an UMD PDU is received from a lower layer, the receiving UM RLC entity shall: if the UMD PDU header does not contain an SN, remove the RLC header and deliver the RLC SDU to upper layer; else if (RX_Next_Highest – UM_Window_Size) <= SN < RX_Next_Reassembly, discard the received UMD PDU; else, place the received UMD PDU in the reception buffer [62e73ef5-0807-555f-8d83-dec7860fff39]. When an UMD PDU with SN = x is placed in the reception buffer, the receiving UM RLC entity shall perform additional reassembly, window updating, timer management, and discard actions as specified in clause 5.2.2.2.3 [42f45803-021f-5b31-af6f-13e6729b88d5].
- **Extracted Claims (`legacy_v2`, count=`7`):**
  - **`C1`** (`cits=['8b6988f9-342a-5ed3-bebe-36f298f3d921']`): According to 3GPP TS 38.322 Release 17, when a receiving UM RLC entity receives UMD PDUs, it shall: detect the loss of RLC SDU segments at lower layers.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['8b6988f9-342a-5ed3-bebe-36f298f3d921']`): According to 3GPP TS 38.322 Release 17, reassemble RLC SDUs from the received UMD PDUs and deliver the RLC SDUs to upper layer as soon as they are available.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C3`** (`cits=['8b6988f9-342a-5ed3-bebe-36f298f3d921']`): According to 3GPP TS 38.322 Release 17, and discard received UMD PDUs that cannot be re-assembled into an RLC SDU due to loss at lower layers of an UMD PDU which belonged to the particular RLC SDU.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C4`** (`cits=['62e73ef5-0807-555f-8d83-dec7860fff39']`): Furthermore, when an UMD PDU is received from a lower layer, the receiving UM RLC entity shall: if the UMD PDU header does not contain an SN, remove the RLC header.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C5`** (`cits=['62e73ef5-0807-555f-8d83-dec7860fff39']`): deliver the RLC SDU to upper layer; else if (RX_Next_Highest – UM_Window_Size) <= SN < RX_Next_Reassembly, discard the received UMD PDU; else, place the received UMD PDU in the reception buffer.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C6`** (`cits=['42f45803-021f-5b31-af6f-13e6729b88d5']`): When an UMD PDU with SN = x is placed in the reception buffer, the receiving UM RLC entity shall perform additional reassembly, window updating, timer management.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C7`** (`cits=['42f45803-021f-5b31-af6f-13e6729b88d5']`): When an UMD PDU with SN = x is placed in the reception buffer, the receiving UM RLC entity shall discard actions as specified in clause 5.2.2.2.3.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `8b6988f9-342a-5ed3-bebe-36f298f3d921` (`TS 38.322`, `Rel-17`, `cl.4.2.1.2.3`):
    ```text
CONTEXT PATH: 4 General > 4.2 RLC architecture > 4.2.1 RLC entities > 4.2.1.2 UM RLC entity > 4.2.1.2.3 Receiving UM RLC entity
---
When a receiving UM RLC entity receives UMD PDUs, it shall:
-	detect the loss of RLC SDU segments at lower layers;
-	reassemble RLC SDUs from the received UMD PDUs and deliver the RLC SDUs to upper layer as soon as they are available;
-	discard received UMD PDUs that cannot be re-assembled into an RLC SDU due to loss at lower layers of an UMD PDU which belonged to the particular RLC SDU.
    ```
  - **Chunk 2** `42611026-039b-5800-98cb-2229e4720402` (`TS 38.322`, `Rel-18`, `cl.5.2.2.2.2`):
    ```text
CONTEXT PATH: 5 Procedures > 5.2 Data transfer procedures > 5.2.2 UM data transfer > 5.2.2.2 Receive operations > 5.2.2.2.2 Actions when an UMD PDU is received from lower layer
---
When an UMD PDU is received from lower layer, the receiving UM RLC entity shall:
-	if the UMD PDU header does not contain an SN:
-	remove the RLC header and deliver the RLC SDU to upper layer.
-	else if (RX_Next_Highest – UM_Window_Size) <= SN < RX_Next_Reassembly:
-	discard the received UMD PDU.
-	else:
-	place the received UMD PDU in the reception buffer.
    ```
  - **Chunk 3** `62e73ef5-0807-555f-8d83-dec7860fff39` (`TS 38.322`, `Rel-17`, `cl.5.2.2.2.2`):
    ```text
CONTEXT PATH: 5 Procedures > 5.2 Data transfer procedures > 5.2.2 UM data transfer > 5.2.2.2 Receive operations > 5.2.2.2.2 Actions when an UMD PDU is received from lower layer
---
When an UMD PDU is received from lower layer, the receiving UM RLC entity shall:
-	if the UMD PDU header does not contain an SN:
-	remove the RLC header and deliver the RLC SDU to upper layer.
-	else if (RX_Next_Highest – UM_Window_Size) <= SN < RX_Next_Reassembly:
-	discard the received UMD PDU.
-	else:
-	place the received UMD PDU in the reception buffer.
    ```
  - **Chunk 4** `8be9aa2c-a8f7-5525-a700-47a7924b1160` (`TS 38.322`, `Rel-18`, `cl.5.2.2.2.3`):
    ```text
CONTEXT PATH: 5 Procedures > 5.2 Data transfer procedures > 5.2.2 UM data transfer > 5.2.2.2 Receive operations > 5.2.2.2.3 Actions when an UMD PDU is placed in the reception buffer
---
When an UMD PDU with SN = x is placed in the reception buffer, the receiving UM RLC entity shall:
-	if all byte segments with SN = x are received:
-	reassemble the RLC SDU from all byte segments with SN = x, remove RLC headers and deliver the reassembled RLC SDU to upper layer;
-	if x = RX_Next_Reassembly:
-	update RX_Next_Reassembly to the SN of the first SN > current RX_Next_Reassembly that has not been reassembled and delivered to upper layer.
-	else if x falls outside of the reassembly window:
-	update RX_Next_Highest to x + 1;
-	discard any UMD PDUs with SN that falls outside of the reassembly window;
-	if RX_Next_Reassembly falls outside of the reassembly window:
-	set RX_Next_Reassembly to the SN of the first SN >= (RX_Next_Highest – UM_Window_Size) that has not been reassembled and delivered to upper layer.
-	if t-Reassembly is running:
-	if RX_Timer_Trigger <= RX_Next_Reassembly; or
-	if RX_Timer_Trigger falls outside of the reassembly window and RX_Timer_Trigger is not equal to RX_Next_Highest; or
-	if RX_Next_Highest = RX_Next_Reassembly + 1 and there is no missing byte segment of the RLC SDU associated with SN = RX_Next_Reassembly before the last byte of all received segments of this RLC SDU:
-	stop and reset t-Reassembly.
-	if t-Reassembly is not running (includes the case when t-Reassembly is stopped due to actions above):
-	if RX_Next_Highest > RX_Next_Reassembly + 1; or
    ```
  - **Chunk 5** `42f45803-021f-5b31-af6f-13e6729b88d5` (`TS 38.322`, `Rel-17`, `cl.5.2.2.2.3`):
    ```text
CONTEXT PATH: 5 Procedures > 5.2 Data transfer procedures > 5.2.2 UM data transfer > 5.2.2.2 Receive operations > 5.2.2.2.3 Actions when an UMD PDU is placed in the reception buffer
---
When an UMD PDU with SN = x is placed in the reception buffer, the receiving UM RLC entity shall:
-	if all byte segments with SN = x are received:
-	reassemble the RLC SDU from all byte segments with SN = x, remove RLC headers and deliver the reassembled RLC SDU to upper layer;
-	if x = RX_Next_Reassembly:
-	update RX_Next_Reassembly to the SN of the first SN > current RX_Next_Reassembly that has not been reassembled and delivered to upper layer.
-	else if x falls outside of the reassembly window:
-	update RX_Next_Highest to x + 1;
-	discard any UMD PDUs with SN that falls outside of the reassembly window;
-	if RX_Next_Reassembly falls outside of the reassembly window:
-	set RX_Next_Reassembly to the SN of the first SN >= (RX_Next_Highest – UM_Window_Size) that has not been reassembled and delivered to upper layer.
-	if t-Reassembly is running:
-	if RX_Timer_Trigger <= RX_Next_Reassembly; or
-	if RX_Timer_Trigger falls outside of the reassembly window and RX_Timer_Trigger is not equal to RX_Next_Highest; or
-	if RX_Next_Highest = RX_Next_Reassembly + 1 and there is no missing byte segment of the RLC SDU associated with SN = RX_Next_Reassembly before the last byte of all received segments of this RLC SDU:
-	stop and reset t-Reassembly.
-	if t-Reassembly is not running (includes the case when t-Reassembly is stopped due to actions above):
-	if RX_Next_Highest > RX_Next_Reassembly + 1; or
    ```

---

## `FCAL-018` — `TS 38.323` (`normative_modality` | expected `answer`)
- **Question:** In 3GPP TS 38.323 Release 17, do the PDCP structures illustrated in Figures 4.2.1-1 and 4.2.1-2 impose implementation restrictions?
- **Gold Expected Answer:** No. They represent possible normal and L2 U2N relay structures respectively, and should not restrict implementation.
- **Gold Claims:**
  - `FCAL-018_C1` (entailed): Figures 4.2.1-1 and 4.2.1-2 represent possible normal and L2 U2N relay PDCP sublayer structures respectively and should not restrict implementation.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.323 Release 17, the PDCP structures illustrated in Figures 4.2.1-1 and 4.2.1-2 should not restrict implementation [fdfd51ea-8e2c-5279-ac6b-73e56e1a5f98].
- **Extracted Claims (`legacy_v2`, count=`1`):**
  - **`C1`** (`cits=['fdfd51ea-8e2c-5279-ac6b-73e56e1a5f98']`): In 3GPP TS 38.323 Release 17, the PDCP structures illustrated in Figures 4.2.1-1 and 4.2.1-2 should not restrict implementation.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `fdfd51ea-8e2c-5279-ac6b-73e56e1a5f98` (`TS 38.323`, `Rel-17`, `cl.4.2.1`):
    ```text
CONTEXT PATH: 4 General > 4.2 Architecture > 4.2.1 PDCP structure
---
Figure 4.2.1-1 represents one possible structure for the PDCP sublayer, and Figure 4.2.1-2 represents one possible structure for the PDCP sublayer used in L2 U2N relay case; they should not restrict implementation. The figures are based on the radio interface protocol architecture defined in TS 38.300 [2].
Figure 4.2.1-1: PDCP layer, structure view (normal)
Figure 4.2.1-2: PDCP layer, structure view (L2 U2N relay)
The PDCP sublayer is configured by upper layers TS 38.331 [3]. The PDCP sublayer is used for RBs mapped on DCCH, DTCH, MTCH, SCCH, and STCH type of logical channels. The PDCP sublayer is not used for any other type of logical channels.
Each RB (except for SRB0 for Uu interface) is associated with one PDCP entity. Each PDCP entity is associated with one, two, three, four, six, or eight RLC entities depending on the RB characteristic (e.g. uni-directional/bi-directional or split/non-split) or RLC mode:
-	For split bearers, each PDCP entity is associated with two UM RLC entities (for same direction), four UM RLC entities (two for each direction), or two AM RLC entities;
-	For RBs configured with PDCP duplication, each PDCP entity is associated with N UM RLC entities (for same direction), 2 × N UM RLC entities (N for each direction), or N AM RLC entities, where 2 <= N <= 4;
-	For DAPS bearers, each PDCP entity is associated with two UM RLC entities (for same direction, one for source and one for target cell), four UM RLC entities (two for each direction on source cell and target cell), or two AM RLC entities (one for source cell and one for target cell);
    ```
  - **Chunk 2** `ef7a5454-97e8-5b0e-84db-caf4763a5e24` (`TS 38.323`, `Rel-18`, `cl.4.2.1`):
    ```text
CONTEXT PATH: 4 General > 4.2 Architecture > 4.2.1 PDCP structure
---
[4.2 Architecture]
[4.1 Introduction]
[4 General]

The present document describes the functionality of the PDCP.

Figure 4.2.1-1 represents one possible structure for the PDCP sublayer for non-relay scenario. Figure 4.2.1-2 represents one possible structure for the PDCP sublayer used in L2 U2N relay case, L2 U2U relay case, and for the indirect path in the case of multi-path with SL indirect path. Figure 4.2.1-3 represents one possible structure for the PDCP sublayer used for the indirect path in the case of multi-path with N3C indirect path. These structures should not restrict implementation. The figures are based on the radio interface protocol architecture defined in TS 38.300 [2].
NOTE:	The structure and interface of non-3GPP connection for the case of multi-path with N3C indirect path is out of the scope of this specification.
Figure 4.2.1-1: PDCP layer, structure view (normal)
Figure 4.2.1-2: PDCP layer, structure view (L2 U2N relay), L2 U2U relay and SL indirect path in multi-path
Figure 4.2.1-3: PDCP layer, structure view (N3C indirect path in multi-path)
The PDCP sublayer is configured by upper layers TS 38.331 [3]. The PDCP sublayer is used for RBs mapped on DCCH, DTCH, MTCH, SCCH, and STCH type of logical channels. The PDCP sublayer is not used for any other type of logical channels.
Each RB (except for SRB0 for Uu interface) is associated with one PDCP entity. Each PDCP entity is associated with one, two, three, four, six, or eight RLC entities depending on the RB characteristic (e.g. uni-directional/bi-directional or split/non-split) or RLC mode:
    ```
  - **Chunk 3** `664945bf-e4bf-5dd3-9e3c-afe8f590baab` (`TS 38.323`, `Rel-17`, `cl.4.2.2`):
    ```text
CONTEXT PATH: 4 General > 4.2 Architecture > 4.2.2 PDCP entities
---
The PDCP entities are located in the PDCP sublayer. Several PDCP entities may be defined for a UE. Each PDCP entity is carrying the data of one radio bearer. A PDCP entity is associated either to the control plane or the user plane depending on which radio bearer it is carrying data for.
Figure 4.2.2-1 represents the functional view of the PDCP entity for the PDCP sublayer; it should not restrict implementation. The figure is based on the radio interface protocol architecture defined in TS 38.300 [2].
For split bearers and DAPS bearers, routing is performed in the transmitting PDCP entity.
A PDCP entity associated with DRB can be configured by upper layers TS 38.331 [3] to use header compression or uplink data compression (UDC). A PDCP entity associated with MRB can be configured by upper layers TS 38.331 [3] to use header compression. In this version of the specification, the robust header compression protocol (ROHC), the Ethernet header compression protocol (EHC) and UDC are supported. Each header compression protocol is independently configured for a DRB/MRB.
Figure 4.2.2-1: PDCP layer, functional view
Figure 4.2.2-2 represents the functional view of the PDCP entity associated with the DAPS bearer for the PDCP sublayer; it should not restrict implementation. The figure is based on the radio interface protocol architecture defined in TS 38.300 [2].
For DAPS bearers, the PDCP entity is configured with two sets of security functions and keys and two sets of header compression protocols.
Figure 4.2.2-2: PDCP layer associated with DAPS bearer, functional view
    ```
  - **Chunk 4** `0121da08-c5b7-5d00-971c-ad2f4c0e2325` (`TS 38.323`, `Rel-18`, `cl.4.2.2`):
    ```text
CONTEXT PATH: 4 General > 4.2 Architecture > 4.2.2 PDCP entities
---
The PDCP entities are located in the PDCP sublayer. Several PDCP entities may be defined for a UE. Each PDCP entity is carrying the data of one radio bearer. A PDCP entity is associated either to the control plane or the user plane depending on which radio bearer it is carrying data for.
Figure 4.2.2-1 represents the functional view of the PDCP entity for the PDCP sublayer; it should not restrict implementation. The figure is based on the radio interface protocol architecture defined in TS 38.300 [2].
For split bearers, MP split bearers, and DAPS bearers, routing is performed in the transmitting PDCP entity.
A PDCP entity associated with DRB can be configured by upper layers TS 38.331 [3] to use header compression or uplink data compression (UDC). A PDCP entity associated with MRB can be configured by upper layers TS 38.331 [3] to use header compression. In this version of the specification, the robust header compression protocol (ROHC), the Ethernet header compression protocol (EHC) and UDC are supported. Each header compression protocol is independently configured for a DRB/MRB.
Figure 4.2.2-1: PDCP layer, functional view
Figure 4.2.2-2 represents the functional view of the PDCP entity associated with the DAPS bearer for the PDCP sublayer; it should not restrict implementation. The figure is based on the radio interface protocol architecture defined in TS 38.300 [2].
For DAPS bearers, the PDCP entity is configured with two sets of security functions and keys and two sets of header compression protocols.
Figure 4.2.2-2: PDCP layer associated with DAPS bearer, functional view
    ```
  - **Chunk 5** `0feee280-1875-538f-b5c9-c8c7d9878d8e` (`TS 38.323`, `Rel-17`, `cl.7.3`):
    ```text
CONTEXT PATH: 7 State variables, constants, and timers > 7.3 Timers
---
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

---

## `FCAL-019` — `TS 38.331` (`conditional_requirement` | expected `answer`)
- **Question:** In 3GPP TS 38.331 Release 17, under what conditions shall the UE consider a received value as not comprehended?
- **Gold Expected Answer:** When an extended value is undefined in the supported transfer-syntax version, or when a value is spare/reserved unless specific handling behaviour is defined.
- **Gold Claims:**
  - `FCAL-019_C1` (entailed): The UE shall consider a value as not comprehended when it is set to an extended value not defined in the version of the transfer syntax supported by the UE.
  - `FCAL-019_C2` (entailed): The UE shall consider a value as not comprehended when it is set to a spare or reserved value unless the specification defines specific behaviour upon receiving it.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.331 Release 17, the UE shall consider a received value as not comprehended when it is set: 
- to an extended value that is not defined in the version of the transfer syntax supported by the UE; 
- to a spare or reserved value unless the specification defines specific behaviour that the UE shall apply upon receiving the concerned spare/reserved value [021f8318-563b-51e0-99a8-e121339c06c6].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=[]`): In 3GPP TS 38.331 Release 17, the UE shall consider a received value as not comprehended when it is set: to an extended value that is not defined in the version of the transfer syntax supported by the UE.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['021f8318-563b-51e0-99a8-e121339c06c6']`): In 3GPP TS 38.331 Release 17, the UE shall consider a received value as not comprehended when it is set: to a spare or reserved value unless the specification defines specific behaviour that the UE shall apply upon receiving the concerned spare/reserved value.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `1e473e0d-573f-5bc5-aac0-922cef0766cf` (`TS 38.331`, `Rel-18`, `cl.10.1`):
    ```text
CONTEXT PATH: 10 Generic error handling > 10.1 General
---
[10 Generic error handling]
[9.5 Void]

The generic error handling defined in the subsequent clauses applies unless explicitly specified otherwise e.g. within the procedure specific error handling.
The UE shall consider a value as not comprehended when it is set:
-	to an extended value that is not defined in the version of the transfer syntax supported by the UE;
-	to a spare or reserved value unless the specification defines specific behaviour that the UE shall apply upon receiving the concerned spare/reserved value.
The UE shall consider a field as not comprehended when it is defined:
-	as spare or reserved unless the specification defines specific behaviour that the UE shall apply upon receiving the concerned spare/reserved field.
    ```
  - **Chunk 2** `021f8318-563b-51e0-99a8-e121339c06c6` (`TS 38.331`, `Rel-17`, `cl.10.1`):
    ```text
CONTEXT PATH: 10 Generic error handling > 10.1 General
---
[10 Generic error handling]


The generic error handling defined in the subsequent clauses applies unless explicitly specified otherwise e.g. within the procedure specific error handling.
The UE shall consider a value as not comprehended when it is set:
-	to an extended value that is not defined in the version of the transfer syntax supported by the UE;
-	to a spare or reserved value unless the specification defines specific behaviour that the UE shall apply upon receiving the concerned spare/reserved value.
The UE shall consider a field as not comprehended when it is defined:
-	as spare or reserved unless the specification defines specific behaviour that the UE shall apply upon receiving the concerned spare/reserved field.
    ```
  - **Chunk 3** `dc9da08b-d70c-526b-be2a-7a6b5267bf17` (`TS 38.331`, `Rel-18`, `cl.10.3`):
    ```text
CONTEXT PATH: 10 Generic error handling > 10.3 Field set to a not comprehended value
---
The UE shall, when receiving an RRC message or PC5 RRC message on any logical channel:
1>	if the message includes a field that has a value that the UE does not comprehend:
2>	if a default value is defined for this field:
3>	treat the message while using the default value defined for this field;
2>	else if the concerned field is optional:
3>	treat the message as if the field were absent and in accordance with the need code for absence of the concerned field;
2>	else:
3>	treat the message as if the field were absent and in accordance with clause 10.4.
    ```
  - **Chunk 4** `7363f28b-a39d-5936-ab8a-b8972d1cb2ab` (`TS 38.331`, `Rel-17`, `cl.10.4`):
    ```text
CONTEXT PATH: 10 Generic error handling > 10.4 Mandatory field missing
---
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
    ```
  - **Chunk 5** `f8d89e49-142e-506c-be72-f2ca79cba469` (`TS 38.331`, `Rel-18`, `cl.10.4`):
    ```text
CONTEXT PATH: 10 Generic error handling > 10.4 Mandatory field missing
---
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
    ```

---

## `FCAL-020` — `TS 38.211` (`direct_factual` | expected `answer`)
- **Question:** In 3GPP TS 38.211 Release 17, what is a resource element, and what do its frequency-domain and time-domain indices represent?
- **Gold Expected Answer:** An element of a resource grid for a given antenna port and SCS configuration. The indices identify frequency location and symbol position relative to a reference point.
- **Gold Claims:**
  - `FCAL-020_C1` (entailed): A resource element is each element in the resource grid for a given antenna port and subcarrier spacing configuration.
  - `FCAL-020_C2` (entailed): The frequency-domain and time-domain indices of a resource element identify its frequency-domain index and time-domain symbol position relative to a reference point.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > According to 3GPP TS 38.211 Release 17, each element in the resource grid for antenna port π and subcarrier spacing configuration μ is called a resource element [634b3814-d26c-56c2-9fe7-f9074456b4ac, 9c8ee5c4-84a6-50e1-b0c0-e0755cc31c46]. Its frequency-domain index k represents the index in the frequency domain, and its time-domain index l refers to the symbol position in the time domain relative to some reference point [9c8ee5c4-84a6-50e1-b0c0-e0755cc31c46].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=['634b3814-d26c-56c2-9fe7-f9074456b4ac', '9c8ee5c4-84a6-50e1-b0c0-e0755cc31c46']`): According to 3GPP TS 38.211 Release 17, each element in the resource grid for antenna port π and subcarrier spacing configuration μ is called a resource element.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['9c8ee5c4-84a6-50e1-b0c0-e0755cc31c46']`): Its frequency-domain index k represents the index in the frequency domain, and its time-domain index l refers to the symbol position in the time domain relative to some reference point.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `634b3814-d26c-56c2-9fe7-f9074456b4ac` (`TS 38.211`, `Rel-17`, `cl.3.2`):
    ```text
CONTEXT PATH: 3 Definitions, symbols and abbreviations > 3.2 Symbols
---
For the purposes of the present document, the following symbols apply:
Resource element with frequency-domain index  and time-domain index  for antenna port  and subcarrier spacing configuration ; see clause 4.4.3
Value of resource element  for antenna port and subcarrier spacing configuration ; see clause 4.4.3
Amplitude scaling for a physical channel/signal
PN sequence; see clause 5.2.1
Subcarrier spacing
Subcarrier spacing for random-access preambles
The ratio between  and ; see clause 4.1
Subcarrier index relative to a reference
OFDM symbol index relative to a reference
Subcarrier spacing configuration,
Number of coded bits to transmit on a physical channel [for codeword ]
Number of modulation symbols to transmit on a physical channel [for codeword ]
Number of modulation symbols to transmit per layer for a physical channel
Scheduled bandwidth for uplink transmission, expressed as a number of subcarriers
Scheduled bandwidth for uplink transmission, expressed as a number of resource blocks
Number of modulation symbols to transmit per antenna port for a physical channel
Number of transmission layers
Size of bandwidth part ; see clause 4.4.4.4
Start of bandwidth part ; see clause 4.4.4.4
Cyclic prefix length; see clause 5.3.1
The size of the resource grid; see clauses 4.4.2 and 5.3
The start of the resource grid; see clause 4.4.2
The number of PT-RS groups; see clause 6.3.1.4
Physical layer cell identity; see clause 7.4.2.1
Physical-layer sidelink identity; see clause 8.4.2.1
Frequency-domain size of a control resource set; see clause 7.3.2.2
    ```
  - **Chunk 2** `4991b57d-006c-5c45-85db-9b2cb266ae95` (`TS 38.211`, `Rel-18`, `cl.3.2`):
    ```text
CONTEXT PATH: 3 Definitions of terms, symbols and abbreviations > 3.2 Symbols
---
For the purposes of the present document, the following symbols apply:
Resource element with frequency-domain index  and time-domain index  for antenna port  and subcarrier spacing configuration ; see clause 4.4.3
Value of resource element  for antenna port and subcarrier spacing configuration ; see clause 4.4.3
Amplitude scaling for a physical channel/signal
PN sequence; see clause 5.2.1
Subcarrier spacing
Subcarrier spacing for random-access preambles
The ratio between  and ; see clause 4.1
Subcarrier index relative to a reference
OFDM symbol index relative to a reference
Subcarrier spacing configuration,
Number of coded bits to transmit on a physical channel [for codeword ]
Number of modulation symbols to transmit on a physical channel [for codeword ]
Number of modulation symbols to transmit per layer for a physical channel
Scheduled bandwidth for uplink transmission, expressed as a number of subcarriers
Scheduled bandwidth for uplink transmission, expressed as a number of resource blocks
Number of modulation symbols to transmit per antenna port for a physical channel
Number of transmission layers
Size of bandwidth part ; see clause 4.4.4.4
Start of bandwidth part ; see clause 4.4.4.4
Cyclic prefix length; see clause 5.3.1
The size of the resource grid; see clauses 4.4.2 and 5.3
The start of the resource grid; see clause 4.4.2
The number of PT-RS groups; see clause 6.3.1.4
Physical layer cell identity; see clause 7.4.2.1
Physical-layer sidelink identity; see clause 8.4.2.1
Frequency-domain size of a control resource set; see clause 7.3.2.2
    ```
  - **Chunk 3** `9c8ee5c4-84a6-50e1-b0c0-e0755cc31c46` (`TS 38.211`, `Rel-17`, `cl.4.4.3`):
    ```text
CONTEXT PATH: 4 Frame structure and physical resources > 4.4 Physical resources > 4.4.3 Resource elements
---
Each element in the resource grid for antenna port  and subcarrier spacing configuration  is called a resource element and is uniquely identified by  where  is the index in the frequency domain and  refers to the symbol position in the time domain relative to some reference point. Resource element  corresponds to a physical resource and the complex value . When there is no risk for confusion, or no particular antenna port or subcarrier spacing is specified, the indices  and  may be dropped, resulting in  or .
    ```
  - **Chunk 4** `f7634035-9eda-54a1-81b6-17aa688ad2c2` (`TS 38.211`, `Rel-18`, `cl.4.4.3`):
    ```text
CONTEXT PATH: 4 Frame structure and physical resources > 4.4 Physical resources > 4.4.3 Resource elements
---
Each element in the resource grid for antenna port  and subcarrier spacing configuration  is called a resource element and is uniquely identified by  where  is the index in the frequency domain and  refers to the symbol position in the time domain relative to some reference point. Resource element  corresponds to a physical resource and the complex value . When there is no risk for confusion, or no particular antenna port or subcarrier spacing is specified, the indices  and  may be dropped, resulting in  or .
    ```
  - **Chunk 5** `face26bd-9c9f-5d05-b41f-a37606ee0e8c` (`TS 38.211`, `Rel-17`, `cl.7.4.3.1`):
    ```text
CONTEXT PATH: 7 Downlink > 7.4 Physical signals > 7.4.3 SS/PBCH block > 7.4.3.1 Time-frequency structure of an SS/PBCH block
---
In the time domain, an SS/PBCH block consists of 4 OFDM symbols, numbered in increasing order from 0 to 3 within the SS/PBCH block, where PSS, SSS, and PBCH with associated DM-RS are mapped to symbols as given by Table 7.4.3.1-1.
In the frequency domain, an SS/PBCH block consists of 240 contiguous subcarriers with the subcarriers numbered in increasing order from 0 to 239 within the SS/PBCH block. The quantities  and  represent the frequency and time indices, respectively, within one SS/PBCH block. The UE may assume that the complex-valued symbols corresponding to resource elements denoted as 'Set to 0' in Table 7.4.3.1-1 are set to zero. The quantity  in Table 7.4.3.1-1 is given by . The quantity  is the subcarrier offset from subcarrier 0 in common resource block  to subcarrier 0 of the SS/PBCH block, where  is obtained from the higher-layer parameter offsetToPointA.
-	For operation with shared spectrum channel access in FR2-2 and for operation without shared spectrum channel access, the 4 least significant bits of  are given by the higher-layer parameter ssb-SubcarrierOffset and for FR1 the most significant bit of  is given by  in the PBCH payload as defined in clause 7.1.1 of [4, TS 38.212].
-	For operation with shared spectrum channel access in FR1, the 4 least significant bits of  are given by the higher-layer parameter ssb-SubcarrierOffset and the most significant bit of  is given by  in the PBCH payload as defined in clause 7.1.1 of [4, TS 38.212]. If  ,  ; otherwise, .
    ```

---
