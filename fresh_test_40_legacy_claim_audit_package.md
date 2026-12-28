# Blind Held-Out Test Claim-Audit Package (`legacy_v2`, `n=40`, `draft_unverified`)

> **Extraction Version:** `legacy_v2` (strictly separated from `v3.0`).
> **Blind Rule:** Zero verifier predictions included. Judge every claim independently on `factually_correct` (`true|false|unknown`), `retrieved_evidence_supported` (`entailed|contradicted|not_stated|partially_supported|ambiguous`), `citation_supported` (`true|false`), `completeness_tag` (`essential_gold_match|supporting|auxiliary|header|unexpected_extra`), and `matched_gold_claim_id`.

---

## `FTST-001` — `TS 38.321` (`insufficient_evidence` | expected `abstain`)
- **Question:** In 3GPP TS 38.321 Release 17, when cg-RRC-Configuration is not configured during a RACH-less handover first PUSCH transmission, what information shall the MAC entity indicate to lower layers if tci-StateID is configured?
- **Gold Expected Answer:** Insufficient evidence in the indexed Release 17 corpus to answer this question. The supplied evidence is from Release 18; do not transfer the Release 18 rule to Release 17.
- **Gold Claims:**
  - `FTST-001_C1` (not_stated): The supplied evidence is Release 18; the indexed Release 17 corpus has not established the tci-StateID lower-layer indication for RACH-less handover first PUSCH transmission.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.321 Release 17, when cg-RRC-Configuration is not configured during the first PUSCH transmission of RACH-less handover and tci-StateID is configured in rach-LessHO, the MAC entity shall indicate to lower layers the TCI state information included in tci-StateID [e9769acd-5af0-5a24-b045-d05a2d556643].
- **Extracted Claims (`legacy_v2`, count=`1`):**
  - **`C1`** (`cits=['e9769acd-5af0-5a24-b045-d05a2d556643']`): In 3GPP TS 38.321 Release 17, when cg-RRC-Configuration is not configured during the first PUSCH transmission of RACH-less handover and tci-StateID is configured in rach-LessHO, the MAC entity shall indicate to lower layers the TCI state information included in tci-StateID.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `e9769acd-5af0-5a24-b045-d05a2d556643` (`TS 38.321`, `Rel-18`, `cl.5.33`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.33 First PUSCH transmission of RACH-less handover
---
[5.32 Void]


The first PUSCH uplink transmission of a RACH-less handover procedure can be performed either using a dynamic uplink grant or a configured uplink grant Type 1 preallocated by RRC, if configured.
When rach-LessHO is configured, the MAC entity shall:
1>	if cg-RRC-Configuration is configured:
2>	select a configured uplink grant for the first PUSCH transmission according to clause 5.8.2;
2>	perform the first PUSCH transmission in the first available CG occasion for RACH-less handover according to clause 5.8.2;
2>	monitor the PDCCH as specified in clause 5.7 and TS 38.213 [6].
1>	else:
2>	if tci-StateID is configured in rach-LessHO:
3>	indicate to lower layers the TCI state information included in tci-StateID.
2>	else if ssb-Index is configured in rach-LessHO:
3>	indicate to lower layers the SSB index included in ssb-Index.
2>	monitor the PDCCH as specified in TS 38.213 [6].
    ```
  - **Chunk 2** `12bd4d5b-eab6-5e0b-ba32-8db518f35a4f` (`TS 38.321`, `Rel-18`, `cl.5.8.2`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.8 Transmission and reception without dynamic scheduling > 5.8.2 Uplink
---
1>	if an SSB corresponding to the configured UL grant has the same SSB index as the SSB associated with the TCI state indicated by the UL TCI state ID field, if present, or by the TCI state ID field otherwise, in the LTM Cell Switch Command MAC CE, as specified in clause 21.1 in TS 38.213 [6]:
2>	select the SSB associated with the TCI state indicated by LTM Cell Switch Command MAC CE.
2>	indicate the SSB index to the lower layer;
2>	consider this configured uplink grant as valid.
1>	else:
2>	consider this configured uplink grant as not valid.
NOTE 1a:	When there is an ongoing RACH-less LTM cell switch, the configured grant Type 1 which is not specifically configured for LTM (see cg-LTM-Configuration in TS 38.331 [5]) is not used.
NOTE 1b:	After completion of LTM cell switch, the UE stops using the grant configured for RACH-less LTM cell switch (see cg-LTM-Configuration in TS 38.331 [5]).
For the uplink grant configured for configured grant Type 1 for RACH-less handover, if the configured uplink grant is valid according to TS 38.214 [7] for which the above formula is satisfied and RACH-less handover is not successfully completed, the MAC entity shall:
1>	if the first PUSCH transmission of RACH-less handover has been performed according to clause 5.4.1 and 5.33:
2>	if the SSB corresponding to the configured UL grant has the same SSB index as the SSB selected for the first PUSCH transmission of RACH-less handover (i.e., retransmission of the first PUSCH transmission of RACH-less handover):
3>	select this SSB;
    ```
  - **Chunk 3** `6a7dae2e-1853-5365-9387-51529d7b32f0` (`TS 38.321`, `Rel-18`, `cl.5.8.2`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.8 Transmission and reception without dynamic scheduling > 5.8.2 Uplink
---
RRC configures the following parameter when retransmissions on configured uplink grant is configured:
-	cg-RetransmissionTimer: the duration after a configured grant (re)transmission of a HARQ process when the UE shall not autonomously retransmit that HARQ process;
-	cg-SDT-RetransmissionTimer: the duration after a configured grant (re)transmission of a HARQ process of the initial CG-SDT transmission with CCCH message when the UE shall not autonomously retransmit the HARQ process;
-	cg-RRC-RetransmissionTimer: the duration after a configured grant (re)transmission of a HARQ process of the first PUSCH transmission of RACH-less handover and RACH-less LTM cell switch when the UE shall not autonomously retransmit the HARQ process.
RRC configures the following parameter when a multi-PUSCH configured grant is configured:
-	nrofSlotsInCG-Period: the number of configured uplink grants in a periodicity of a multi-PUSCH configured grant.
RRC configures the following parameter when UTO-UCI (as specified in clause 9.3 in TS 38.213 [6]) is configured for a configured grant:
-	nrofBitsInUTO-UCI: number of bits in a UTO-UCI bitmap.
For a configured uplink grant, the MAC entity shall:
1>	if its associated configured grant is configured with UTO-UCI and it has not been indicated to the lower layers as unused for PUSCH transmission; or
1>	if its associated configured grant is not configured with UTO-UCI:
2>	if it is associated with a multi-PUSCH configured grant and meets the validity conditions specified in the clause 6.1 in TS 38.214 [7]; or
    ```
  - **Chunk 4** `ccae33bc-7927-55cc-a34d-88efdb8e3696` (`TS 38.321`, `Rel-18`, `cl.6.1.3.14`):
    ```text
CONTEXT PATH: 6 Protocol Data Units, formats and parameters > 6.1 Protocol Data Units > 6.1.3 MAC Control Elements (CEs) > 6.1.3.14 TCI States Activation/Deactivation for UE-specific PDSCH MAC CE
---
-	Ti: If there is a TCI state with TCI-StateId i as specified in TS 38.331 [5], this field indicates the activation/deactivation status of the TCI state with TCI-StateId i, otherwise MAC entity shall ignore the Ti field. The Ti field is set to 1 to indicate that the TCI state with TCI-StateId i shall be activated and mapped to the codepoint of the DCI Transmission Configuration Indication field, as specified in TS 38.214 [7]. The Ti field is set to 0 to indicate that the TCI state with TCI-StateId i shall be deactivated and is not mapped to the codepoint of the DCI Transmission Configuration Indication field. The codepoint to which the TCI State is mapped is determined by its ordinal position among all the TCI States with Ti field set to 1, i.e. the first TCI State with Ti field set to 1 shall be mapped to the codepoint value 0, second TCI State with Ti field set to 1 shall be mapped to the codepoint value 1 and so on. The maximum number of activated TCI states is 8. The activated TCI states can be associated with at most one PCI different from the Serving Cell PCI at a time;
    ```
  - **Chunk 5** `594e82a5-ba83-5bec-b5ff-59cec34a89d2` (`TS 38.321`, `Rel-17`, `cl.6.1.3.14`):
    ```text
CONTEXT PATH: 6 Protocol Data Units, formats and parameters > 6.1 Protocol Data Units > 6.1.3 MAC Control Elements (CEs) > 6.1.3.14 TCI States Activation/Deactivation for UE-specific PDSCH MAC CE
---
-	Ti: If there is a TCI state with TCI-StateId i as specified in TS 38.331 [5], this field indicates the activation/deactivation status of the TCI state with TCI-StateId i, otherwise MAC entity shall ignore the Ti field. The Ti field is set to 1 to indicate that the TCI state with TCI-StateId i shall be activated and mapped to the codepoint of the DCI Transmission Configuration Indication field, as specified in TS 38.214 [7]. The Ti field is set to 0 to indicate that the TCI state with TCI-StateId i shall be deactivated and is not mapped to the codepoint of the DCI Transmission Configuration Indication field. The codepoint to which the TCI State is mapped is determined by its ordinal position among all the TCI States with Ti field set to 1, i.e. the first TCI State with Ti field set to 1 shall be mapped to the codepoint value 0, second TCI State with Ti field set to 1 shall be mapped to the codepoint value 1 and so on. The maximum number of activated TCI states is 8. The activated TCI states can be associated with at most one PCI different from the Serving Cell PCI at a time;
    ```

---

## `FTST-002` — `TS 38.331` (`insufficient_evidence` | expected `abstain`)
- **Question:** In 3GPP TS 38.331 Release 17, what does the LSB of the multicast MCCH change-notification bitmap indicate when set to 1?
- **Gold Expected Answer:** Insufficient evidence in the indexed Release 17 corpus to answer this question. The supplied evidence is from Release 18; do not transfer the Release 18 rule to Release 17.
- **Gold Claims:**
  - `FTST-002_C1` (not_stated): The supplied evidence is Release 18; the indexed Release 17 corpus has not established the meaning of the LSB of the multicast MCCH change-notification bitmap.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > Based on 3GPP TS 38.331 Release 18 (note: Release 17 evidence for multicast MCCH change-notification is not present in the provided text), the LSB in the 2-bit bitmap, when set to '1', indicates modification of multicast MCCH information (e.g., modification of a configuration of an on-going MBS multicast session, stop of G-RNTI monitoring for the corresponding multicast session, or neighbouring cell information modification) [329e7d88-809b-5142-b9bd-73944a5dc766]. (Note: The specific details for Release 17 multicast MCCH change-notification are unresolved/not in the provided evidence, as the provided Release 17 text only covers broadcast MCCH [f66306bd-533f-5816-9906-409ac3556514]).
- **Extracted Claims (`legacy_v2`, count=`1`):**
  - **`C1`** (`cits=['329e7d88-809b-5142-b9bd-73944a5dc766', 'f66306bd-533f-5816-9906-409ac3556514']`): Based on 3GPP TS 38.331 Release 18 (note: Release 17 evidence for multicast MCCH change-notification is not present in the provided text), the LSB in the 2-bit bitmap, when set to '1', indicates modification of multicast MCCH information (e.g., modification of a configuration of an on-going MBS multicast session, stop of G-RNTI monitoring for the corresponding multicast session, or neighbouring cell information modification). (Note: The specific details for Release 17 multicast MCCH change-notification are unresolved/not in the provided evidence, as the provided Release 17 text only covers broadcast MCCH ).
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `06a3c0cc-35fa-5330-9d73-6509ade20d0b` (`TS 38.331`, `Rel-18`, `cl.5.10.1.2`):
    ```text
CONTEXT PATH: 5 Procedures > 5.10 MBS multicast reception in RRC_INACTIVE > 5.10.1 Introduction > 5.10.1.2 Multicast MCCH scheduling
---
The multicast MCCH information (if sent on multicast MCCH logical channel) is transmitted periodically, using a configurable repetition period and within a configured transmission window. The multicast MCCH transmissions (and the associated radio resources and MCS) are indicated via the PDCCH addressed to Multicast MCCH-RNTI. PDCCH monitoring occasion(s) for the multicast MCCH transmission are determined according to the common search space indicated by searchSpaceMulticastMCCH. If searchSpaceMulticastMCCH is set to zero, PDCCH monitoring occasions for the multicast MCCH message reception in the multicast MCCH transmission window are the same as PDCCH monitoring occasions for SIB1 where the mapping between PDCCH monitoring occasions and SSBs is specified in TS 38.213 [13]. If searchSpaceMulticastMCCH is not set to zero, PDCCH monitoring occasions for the multicast MCCH message are determined based on search space indicated by searchSpaceMulticastMCCH. PDCCH monitoring occasions for the multicast MCCH message which are not overlapping with UL symbols (determined according to tdd-UL-DL-ConfigurationCommon) are sequentially numbered from one in the multicast MCCH transmission window. The [x×N+K]th PDCCH monitoring occasion for the multicast MCCH message in the multicast MCCH transmission window corresponds to the Kth transmitted SSB, where x = 0, 1, ...X-1, K = 1, 2, …N, N is the number of actual transmitted SSBs determined according to ssb-PositionsInBurst in SIB1 and X is equal to CEIL(number of PDCCH monitoring occasions in multicast MCCH transmission window/N).
    ```
  - **Chunk 2** `329e7d88-809b-5142-b9bd-73944a5dc766` (`TS 38.331`, `Rel-18`, `cl.5.10.1.3`):
    ```text
CONTEXT PATH: 5 Procedures > 5.10 MBS multicast reception in RRC_INACTIVE > 5.10.1 Introduction > 5.10.1.3 Multicast MCCH information validity and notification of changes
---
Change of multicast MCCH information only occurs at specific radio frames, i.e. the concept of a modification period is used. Within a modification period, the same multicast MCCH information may be transmitted a number of times, as defined by its scheduling (which is based on a repetition period).
When the network changes (some of) the multicast MCCH information, it notifies the UEs about the change starting from the beginning of the multicast MCCH modification period via PDCCH which schedules the multicast MCCH in every repetition in that modification period.
Upon receiving a change notification, a UE receiving MBS multicast service(s) in RRC_INACTIVE acquires the new multicast MCCH information starting from the same slot. The UE applies the previously acquired multicast MCCH information until the UE acquires the new multicast MCCH information. The notification is transmitted with a 2-bit bitmap, see TS 38.212 [17] clause 7.3.1.5.1. The MSB in the 2-bit bitmap is reserved. The LSB in the 2-bit bitmap, when set to '1', indicates modification of multicast MCCH information, e.g. modification of a configuration of an on-going MBS multicast session, stop of G-RNTI monitoring for the corresponding multicast session or neighbouring cell information modification.
    ```
  - **Chunk 3** `be874cde-86e4-5787-b9cf-7c979b85a990` (`TS 38.331`, `Rel-18`, `cl.5.9.1.2`):
    ```text
CONTEXT PATH: 5 Procedures > 5.9 MBS Broadcast > 5.9.1 Introduction > 5.9.1.2 MCCH scheduling
---
The MCCH information (i.e. information transmitted in messages sent over MCCH) is transmitted periodically, using a configurable repetition period and within a configured transmission window. MCCH transmissions (and the associated radio resources and MCS) are indicated via the PDCCH addressed to MCCH-RNTI. PDCCH monitoring occasion(s) for MCCH transmission are determined according to the common search space indicated by searchspaceMCCH. If searchspaceMCCH is set to zero, PDCCH monitoring occasions for MCCH message reception in the MCCH transmission window are the same as PDCCH monitoring occasions for SIB1 where the mapping between PDCCH monitoring occasions and SSBs is specified in TS 38.213[13]. If searchspaceMCCH is not set to zero, PDCCH monitoring occasions for MCCH message are determined based on search space indicated by searchspaceMCCH. PDCCH monitoring occasions for MCCH message which are not overlapping with UL symbols (determined according to tdd-UL-DL-ConfigurationCommon) are sequentially numbered from one in the MCCH transmission window. The [x×N+K]th PDCCH monitoring occasion for MCCH message in MCCH transmission window corresponds to the Kth transmitted SSB, where x = 0, 1, ...X-1, K = 1, 2, …N, N is the number of actual transmitted SSBs determined according to ssb-PositionsInBurst in SIB1 and X is equal to CEIL(number of PDCCH monitoring occasions in MCCH transmission window/N). The actual transmitted SSBs are sequentially numbered from one in ascending order of their SSB indexes.
    ```
  - **Chunk 4** `143aff4d-a5ed-5c85-a3c2-5e7291f89ecb` (`TS 38.331`, `Rel-18`, `cl.5.9.1.3`):
    ```text
CONTEXT PATH: 5 Procedures > 5.9 MBS Broadcast > 5.9.1 Introduction > 5.9.1.3 MCCH information validity and notification of changes
---
Change of MCCH information only occurs at specific radio frames, i.e. the concept of a modification period is used. Within a modification period, the same MCCH information may be transmitted a number of times, as defined by its scheduling (which is based on a repetition period).
When the network changes (some of) the MCCH information, it notifies the UEs about the change starting from the beginning of the MCCH modification period via PDCCH which schedules the MCCH in every repetition in that modification period.
Upon receiving a change notification, a UE receiving or interested to receive MBS services transmitted using MBS broadcast acquires the new MCCH information starting from the same slot. The UE applies the previously acquired MCCH information until the UE acquires the new MCCH information. The notification is transmitted with a 2-bit bitmap, see TS 38.212 [17] clause 7.3.1.5.1. The MSB in the 2-bit bitmap, when set to '1', indicates the start of new MBS service(s). The LSB in the 2-bit bitmap, when set to '1', indicates modification of MCCH information other than the change caused by start of new MBS service(s), e.g. modification of a configuration of an on-going MBS session(s), MBS session(s) stop or neighbouring cell information modification.
    ```
  - **Chunk 5** `f66306bd-533f-5816-9906-409ac3556514` (`TS 38.331`, `Rel-17`, `cl.5.9.1.3`):
    ```text
CONTEXT PATH: 5 Procedures > 5.9 MBS Broadcast > 5.9.1 Introduction > 5.9.1.3 MCCH information validity and notification of changes
---
Change of MCCH information only occurs at specific radio frames, i.e. the concept of a modification period is used. Within a modification period, the same MCCH information may be transmitted a number of times, as defined by its scheduling (which is based on a repetition period).
When the network changes (some of) the MCCH information, it notifies the UEs about the change starting from the beginning of the MCCH modification period via PDCCH which schedules the MCCH in every repetition in that modification period.
Upon receiving a change notification, a UE receiving or interested to receive MBS services transmitted using MBS broadcast acquires the new MCCH information starting from the same slot. The UE applies the previously acquired MCCH information until the UE acquires the new MCCH information. The notification is transmitted with a 2-bit bitmap, see TS 38.212 [17] clause 7.3.1.5.1. The MSB in the 2-bit bitmap, when set to '1', indicates the start of new MBS service(s). The LSB in the 2-bit bitmap, when set to '1', indicates modification of MCCH information other than the change caused by start of new MBS service(s), e.g. modification of a configuration of an on-going MBS session(s), MBS session(s) stop or neighbouring cell information modification.
    ```

---

## `FTST-003` — `TS 38.211` (`insufficient_evidence` | expected `abstain`)
- **Question:** In 3GPP TS 38.211 Release 17, which higher-layer parameter provides the starting symbol for a dedicated sidelink PRS resource pool?
- **Gold Expected Answer:** Insufficient evidence in the indexed Release 17 corpus to answer this question. The supplied evidence is from Release 18; do not transfer the Release 18 rule to Release 17.
- **Gold Claims:**
  - `FTST-003_C1` (not_stated): The supplied evidence is Release 18; the indexed Release 17 corpus has not established the starting-symbol configuration for a dedicated sidelink PRS resource pool.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > Based on the provided evidence for Release 17, the retrieved evidence does not contain information regarding the higher-layer parameter that provides the starting symbol for a dedicated sidelink PRS resource pool (this specification detail appears in the provided Release 18 evidence under clause 8.4.1.6.3 as sl-PRS-starting-symbol, but no Release 17 evidence is provided for this parameter).
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=[]`): Based on the provided evidence for Release 17, the retrieved evidence does not contain information regarding the higher-layer parameter that provides the starting symbol for a dedicated sidelink PRS resource pool (this specification detail appears in the provided Release 18 evidence under clause 8.4.1.6.3 as sl-PRS-starting-symbol.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=[]`): no Release 17 evidence is provided for this parameter).
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `7ab9a7e0-f8e5-522f-8f03-aafa02d7c0f7` (`TS 38.211`, `Rel-17`, `cl.7.4.1.7.3`):
    ```text
CONTEXT PATH: 7 Downlink > 7.4 Physical signals > 7.4.1 Reference signals > 7.4.1.7 Positioning reference signals > 7.4.1.7.3 Mapping to physical resources in a downlink PRS resource
---
For each downlink PRS resource configured, the UE shall assume the sequence  is scaled with a factor  and mapped to resources elements  according to
when the following conditions are fulfilled:
-	the resource element  is within the resource blocks occupied by the downlink PRS resource for which the UE is configured;
-	the symbol  is not used by any SS/PBCH block used by a serving cell for downlink PRS transmitted from the same serving cell or any SS/PBCH block from a non-serving cell whose time frequency location is provided to the UE by higher layers for downlink PRS transmitted from the same non-serving cell;
-	the slot number satisfies the conditions in clause 7.4.1.7.4.
and where
-	the antenna port
-	 is the first symbol of the downlink PRS within a slot and given by the higher-layer parameter dl-PRS-ResourceSymbolOffset;
-	the size of the downlink PRS resource in the time domain  is given by the higher-layer parameter dl-PRS-NumSymbols;
-	the comb size  is given by the higher-layer parameter dl-PRS-CombSizeN-AndReOffset for a downlink PRS resource configured for RTT-based propagation delay compensation, otherwise by the higher-layer parameter dl-PRS-CombSizeN such that the combination  is one of {2, 2},{4, 2}, {6, 2}, {12, 2}, {4, 4}, {12, 4}, {6, 6}, {12, 6} and {12, 12};
-	the resource-element offset  is obtained from the higher-layer parameter dl-PRS-CombSizeN-AndReOffset;
-	the quantity  is given by Table 7.4.1.7.3-1.
    ```
  - **Chunk 2** `cbfd315d-2e8c-5ad2-994f-0c4e35625271` (`TS 38.211`, `Rel-18`, `cl.7.4.1.7.3`):
    ```text
CONTEXT PATH: 7 Downlink > 7.4 Physical signals > 7.4.1 Reference signals > 7.4.1.7 Positioning reference signals > 7.4.1.7.3 Mapping to physical resources in a downlink PRS resource
---
For each downlink PRS resource configured, the UE shall assume the sequence  is scaled with a factor  and mapped to resources elements  according to
when the following conditions are fulfilled:
-	the resource element  is within the resource blocks occupied by the downlink PRS resource for which the UE is configured;
-	the symbol  is not used by any SS/PBCH block used by a serving cell for downlink PRS transmitted from the same serving cell or any SS/PBCH block from a non-serving cell whose time frequency location is provided to the UE by higher layers for downlink PRS transmitted from the same non-serving cell;
-	the slot number satisfies the conditions in clause 7.4.1.7.4.
and where
-	the antenna port
-	 is the first symbol of the downlink PRS within a slot and given by the higher-layer parameter dl-PRS-ResourceSymbolOffset;
-	the size of the downlink PRS resource in the time domain  is given by the higher-layer parameter dl-PRS-NumSymbols;
-	the comb size  is given by the higher-layer parameter dl-PRS-CombSizeN-AndReOffset for a downlink PRS resource configured for RTT-based propagation delay compensation, otherwise by the higher-layer parameter dl-PRS-CombSizeN such that the combination  is one of {1, 2}, {2, 2},{4, 2}, {6, 2}, {12, 2}, {1, 4}, {4, 4}, {12, 4}, {1, 6}, {6, 6}, {12, 6}, {1, 12} and {12, 12};
-	the resource-element offset  is obtained from the higher-layer parameter dl-PRS-CombSizeN-AndReOffset;
-	the quantity  is given by Table 7.4.1.7.3-1.
    ```
  - **Chunk 3** `97361427-2178-5b5e-9c69-3e2d8bea9bf7` (`TS 38.211`, `Rel-17`, `cl.8.2.5`):
    ```text
CONTEXT PATH: 8 Sidelink > 8.2 Physical resources > 8.2.5 Resource grid
---
The resource grid for sidelink transmission is defined in clause 4.4.2.
For sidelink, the carrier bandwidth  and the starting position  for subcarrier spacing configuration  are obtained from the higher-layer parameter sl-SCS-SpecificCarrierList. 
For the sidelink, the higher-layer parameter sl-TxDirectCurrentLocation indicates the location of the transmitter DC subcarrier in the sidelink for each of the configured bandwidth parts. Values in the range 0 – 3299 represent the number of the DC subcarrier, the value 3300 indicates that the DC subcarrier is located outside the resource grid, and the value 3301 indicates that the position of the DC subcarrier in the sidelink is undetermined. The DC subcarrier location offset relative to the center of the indicated subcarrier is given by  if frequencyShift7p5khzSL is provided and by   otherwise, where  is given by the higher-layer parameter valueN.
    ```
  - **Chunk 4** `f44c9bdc-8547-51e4-b3f7-f41447ecdb41` (`TS 38.211`, `Rel-18`, `cl.8.2.5`):
    ```text
CONTEXT PATH: 8 Sidelink > 8.2 Physical resources > 8.2.5 Resource grid
---
The resource grid for sidelink transmission is defined in clause 4.4.2.
For sidelink, the carrier bandwidth  and the starting position  for subcarrier spacing configuration  are obtained from the higher-layer parameter sl-SCS-SpecificCarrierList.
For the sidelink, the higher-layer parameter sl-TxDirectCurrentLocation indicates the location of the transmitter DC subcarrier in the sidelink for each of the configured bandwidth parts. Values in the range 0 – 3299 represent the number of the DC subcarrier, the value 3300 indicates that the DC subcarrier is located outside the resource grid, and the value 3301 indicates that the position of the DC subcarrier in the sidelink is undetermined. The DC subcarrier location offset relative to the center of the indicated subcarrier is given by  if frequencyShift7p5khzSL is provided and by   otherwise, where  is given by the higher-layer parameter valueN.
    ```
  - **Chunk 5** `31d0a582-57f6-5b24-bb25-808bbeff328c` (`TS 38.211`, `Rel-18`, `cl.8.4.1.6.3`):
    ```text
CONTEXT PATH: 8 Sidelink > 8.4 Physical signals > 8.4.1 Reference signals > 8.4.1.6 Positioning reference signals > 8.4.1.6.3 Mapping to physical resources
---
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
    ```

---

## `FTST-004` — `TS 38.214` (`insufficient_evidence` | expected `abstain`)
- **Question:** In 3GPP TS 38.214 Release 17, which higher-layer parameter determines the codebook parameter combination for a Type II Doppler codebook with predicted PMI?
- **Gold Expected Answer:** Insufficient evidence in the indexed Release 17 corpus to answer this question. The supplied evidence is from Release 18; do not transfer the Release 18 rule to Release 17.
- **Gold Claims:**
  - `FTST-004_C1` (not_stated): The supplied evidence is Release 18; the indexed Release 17 corpus has not established the parameter combination for typeII-Doppler-r18.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > Based on the provided evidence from 3GPP TS 38.214 Release 18 (note: the prompt refers to Release 17, but the retrieved evidence explicitly corresponds to Release 18), the higher layer parameter that determines the codebook parameter combination for a Type II Doppler codebook with predicted PMI is paramCombination-Doppler-r18 [bee6a22f-da4a-5fd3-9fdc-d5c31ec5d236].
- **Extracted Claims (`legacy_v2`, count=`1`):**
  - **`C1`** (`cits=['bee6a22f-da4a-5fd3-9fdc-d5c31ec5d236']`): Based on the provided evidence from 3GPP TS 38.214 Release 18 (note: the prompt refers to Release 17, but the retrieved evidence explicitly corresponds to Release 18), the higher layer parameter that determines the codebook parameter combination for a Type II Doppler codebook with predicted PMI is paramCombination-Doppler-r18.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `21670edd-befc-5f66-8314-872d9e548bb4` (`TS 38.214`, `Rel-18`, `cl.5.2.1.4.2`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.2 UE procedure for reporting channel state information (CSI) > 5.2.1 Channel state information framework > 5.2.1.4 Reporting configurations > 5.2.1.4.2 Report quantity configurations
---
-	For , the UE is expected to report a predicted PMI for slot interval  and the slot offset value  can be configured only for . A UE can be configured with  if the higher layer parameter codebookType is set to 'typeII-Doppler-r18', or 'typeII-Doppler-PortSelection-r18'.
-	The reported CQI is associated with slot  and the reported PMI.
-	For , the UE is expected to report a PMI which indicates predicted precoder matrices associated with slot intervals , for . A UE can be configured with  if the higher layer parameter codebookType is set to 'typeII-Doppler-r18'.
-	The UE is configured by higher layer parameter tdCQI to report  CQIs for each subband in the CSI reporting band, if cqi-FormatIndicator is set to 'subbandCQI', or   CQIs for the entire CSI reporting band, if cqi-FormatIndicator is set to 'widebandCQI'. For , the second CQI includes a 4-bit wideband CQI index and, if subband CQI reporting is configured, a 2-bit subband CQI index, calculated independently from the first CQI, as described in Clause 5.2.2.1, and the two CQIs are reported in the same CSI report.
-	If the higher layer parameter tdCQI is set to '1-1',  and the CQI is associated with slot  and the precoder matrices for slot interval .
-	If the higher layer parameter tdCQI is set to '1-2',  and the CQI is associated with slot  and the precoder matrices for slot interval  and with slot  and the precoder matrices for slot interval .
    ```
  - **Chunk 2** `bee6a22f-da4a-5fd3-9fdc-d5c31ec5d236` (`TS 38.214`, `Rel-18`, `cl.5.2.2.2.10`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.2 UE procedure for reporting channel state information (CSI) > 5.2.2 Channel state information > 5.2.2.2 Precoding matrix indicator (PMI) > 5.2.2.2.10 Enhanced Type II codebook for predicted PMI
---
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
    ```
  - **Chunk 3** `99807fa6-2249-5a2f-bd70-774e99d87dc6` (`TS 38.214`, `Rel-18`, `cl.5.2.2.2.10`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.2 UE procedure for reporting channel state information (CSI) > 5.2.2 Channel state information > 5.2.2.2 Precoding matrix indicator (PMI) > 5.2.2.2.10 Enhanced Type II codebook for predicted PMI
---
-	The UE shall report the RI value  according to the configured higher layer parameter typeII-RI-Restriction-r18. The UE shall not report . The bitmap parameter typeII-RI-Restriction-r18 forms the bit sequence  where  is the LSB and  is the MSB. When  is zero, , PMI and RI reporting are not allowed to correspond to any precoder associated with  layers.
-	The value of  is configured by the higher layer parameter vectorLengthDD, such that the PMI indicates  precoder matrices for each of the  consecutive slot intervals of duration  slots, as defined in Clause 5.2.1.4.2.
If , the PMI value corresponds to the codebook indices of  and  as described in Clause 5.2.2.2.5 and the precoder matrices for 1-4 layers are obtained from the PMI codebook as in Table 5.2.2.2.5-5.
If , the PMI value corresponds to the codebook indices of  and , where
The precoding matrices indicated by the PMI are determined from  vectors, where .
The  vectors, , indicated by ,  and the  vectors, , , for layer , indicated by  (for ) and  , are obtained as in Clause 5.2.2.2.5.
The  vectors, , , for layer   are identified by , where
with the indices  assigned such that  increases with .  is indicated by the index , for layer , where
-	If , , for layer  are not reported.
-	If, the nonzero offset between  and  is reported with  assuming that  (reference for the offset) is 0. The nonzero offset values are mapped to the index values of  in increasing order with offset value 1 mapped to index value '0'.
The  vectors' elements are given by
for , and .
    ```
  - **Chunk 4** `a7dd702b-d4a2-5457-99c1-0af985a142ff` (`TS 38.214`, `Rel-18`, `cl.5.2.2.2.11`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.2 UE procedure for reporting channel state information (CSI) > 5.2.2 Channel state information > 5.2.2.2 Precoding matrix indicator (PMI) > 5.2.2.2.11 Further enhanced Type II port selection codebook for predicted PMI
---
For 4 antenna ports {3000, 3001, …, 3003}, 8 antenna ports {3000, 3001, …, 3007}, 12 antenna ports {3000, 3001, …, 3011}, 16 antenna ports {3000, 3001, …, 3015}, 24 antenna ports {3000, 3001, …, 3023}, and 32 antenna ports {3000, 3001, …, 3031} per CSI-RS resource, the UE configured with  aperiodic CSI-RS resources or with a single periodic or semi-persistent CSI-RS resource in the resource set for channel measurement and with codebookType set to 'typeII-Doppler-PortSelection-r18'
-	the number of CSI-RS ports, , is configured as in clause 5.2.2.2.4.
-	The values ,  and  are determined by the higher layer parameter paramCombinationDoppler-PS-r18, where the mapping is given in Table 5.2.2.2.7-1 and the applicable configuration restrictions are described in Clause 5.2.2.2.7.
-	The parameter  is configured with the higher-layer parameter valueOfN-Doppler-r18, when .
-	The parameter  is configured with the higher-layer parameter numberOfPMI-SubbandsPerCQI-Subband-r18, when , and  when , where  and the corresponding value of parameter  are defined as in clause 5.2.2.2.5.
-	The UE shall report the RI value  according to the configured higher layer parameter typeII-PortSelectionRI-Restriction-r18. The UE shall not report . The bitmap parameter typeII-PortSelectionRI-Restriction-r18 forms the bit sequence  where  is the LSB and  is the MSB. When  is zero, , PMI and RI reporting are not allowed to correspond to any precoder associated with  layers.
    ```
  - **Chunk 5** `8331fec1-6526-5f55-8603-1bed4dcd155d` (`TS 38.214`, `Rel-18`, `cl.5.2.2.2.11`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.2 UE procedure for reporting channel state information (CSI) > 5.2.2 Channel state information > 5.2.2.2 Precoding matrix indicator (PMI) > 5.2.2.2.11 Further enhanced Type II port selection codebook for predicted PMI
---
-	The value of  is configured by the higher layer parameter vectorLengthDD, such that the PMI indicates  precoder matrices for one slot interval of duration  slots, as defined in Clause 5.2.1.4.2.
The PMI value corresponds to the codebook indices of  and  as described in Clause 5.2.2.2.7 and the precoder matrices for 1-4 layers are obtained from the PMI codebook as in Table 5.2.2.2.7-3.
    ```

---

## `FTST-005` — `TS 38.321` (`insufficient_evidence` | expected `abstain`)
- **Question:** In 3GPP TS 38.321 Release 17, how does the MAC entity set the 12-bit Source ID for an initial SL-PRS transmission on a dedicated pool?
- **Gold Expected Answer:** Insufficient evidence in the indexed Release 17 corpus to answer this question. The supplied evidence is from Release 18; do not transfer the Release 18 rule to Release 17.
- **Gold Claims:**
  - `FTST-005_C1` (not_stated): The supplied evidence is Release 18; the indexed Release 17 corpus has not established the 12-bit Source ID assignment for initial dedicated-pool SL-PRS transmission.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > Regarding 3GPP TS 38.321 Release 17, the requested details are not present in the provided evidence (which is from Release 18) [371ceb84-a435-5f4a-a088-2384b581f532].
- **Extracted Claims (`legacy_v2`, count=`1`):**
  - **`C1`** (`cits=['371ceb84-a435-5f4a-a088-2384b581f532']`): Regarding 3GPP TS 38.321 Release 17, the requested details are not present in the provided evidence (which is from Release 18).
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `371ceb84-a435-5f4a-a088-2384b581f532` (`TS 38.321`, `Rel-18`, `cl.5.22.1.1`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.22 SL-SCH Data transfer and SL-PRS transmission > 5.22.1 SL-SCH Data and SL-PRS transmission > 5.22.1.1 SL Grant reception and SCI transmission
---
2>	set the SL-PRS Process ID to the SL-PRS Process ID associated with this PSCCH duration and, if available, all subsequent SL-PRS transmission occasion(s) occuring in this sl-PRS-PeriodCG for the configured sidelink grant;
2>	determine that this SL-PRS transmission occasion is used for initial transmission.
1>	process the sidelink grant according to clause 5.22.1.3.4 with the corresponding SL-PRS transmission information.
For configured sidelink grants not on Dedicated SL-PRS resource pool, the HARQ Process ID associated with the first slot of an SL transmission is derived from the following equation:
HARQ Process ID = [floor(CURRENT_slot / PeriodicitySL)] modulo sl-NrOfHARQ-Processes
+ sl-HARQ-ProcID-offset
For configured sidelink grant on Dedicated SL-PRS resource pool, the SL-PRS Process ID associated with the first slot of an SL transmission is derived from the following equation:
SL-PRS Process ID = [floor(CURRENT_slot / PeriodicitySL)] modulo nrOfSL-PRSProc
where CURRENT_slot refers to current logical slot in the associated resource pool, and PeriodicitySL is defined in clause 5.8.3.
NOTE 6:	It is up to UE implementation on the maximum number of parallel SL-PRS transmissions that it can maintain (i.e., nrOfSL-PRSProc), corresponding to different SL positioning sessions.
    ```
  - **Chunk 2** `adf5a398-37ff-5998-b26d-d935d7c0d7f4` (`TS 38.321`, `Rel-18`, `cl.5.22.1.3.1`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.22 SL-SCH Data transfer and SL-PRS transmission > 5.22.1 SL-SCH Data and SL-PRS transmission > 5.22.1.3 Sidelink HARQ operation and SL-PRS transmission > 5.22.1.3.1 Sidelink HARQ Entity
---
6>	if both a group size and a member ID are provided by upper layers and the group size is not greater than the number of candidate PSFCH resources in a slot associated with this sidelink grant:
7>	select either positive-negative acknowledgement or negative-only acknowledgement.
NOTE 4:	Selection of positive-negative acknowledgement or negative-only acknowledgement is up to UE implementation.
6>	else:
7>	select negative-only acknowledgement.
NOTE 5:	UE operating in SL unlicensed does not use negative-only acknowledgement for groupcast HARQ feedback.
6>	if negative-only acknowledgement is selected, UE's location information is available, and sl-TransRange has been configured for a logical channel in the MAC PDU, and sl-ZoneConfig is configured as specified in TS 38.331 [5]:
7>	set the communication range requirement to the value of the longest communication range of the logical channel(s) in the MAC PDU;
7>	determine the value of sl-ZoneLength corresponding to the communication range requirement and set Zone_id to the value of Zone_id calculated using the determined value of sl-ZoneLength as specified in TS 38.331 [5].
5>	set the Redundancy version to the selected value.
5>	if the upper layers triggers the SL-PRS transmission of the peer UE identified by the Destination layer-2 ID:
6>	set the SL-PRS request to request.
5>	set the SL-PRS resource ID, if SL-PRS is available, within Sidelink transmission information.
NOTE 6:	The SL-PRS resource ID(s) for initial transmission and retransmission(s) are determined by the UE's own upper layers by implementation.
    ```
  - **Chunk 3** `0d86609d-ed6b-5850-a25b-a47945650fe3` (`TS 38.321`, `Rel-18`, `cl.5.22.1.3.4`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.22 SL-SCH Data transfer and SL-PRS transmission > 5.22.1 SL-SCH Data and SL-PRS transmission > 5.22.1.3 Sidelink HARQ operation and SL-PRS transmission > 5.22.1.3.4 Processing of sidelink grant on Dedicated SL-PRS resource pool
---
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
    ```
  - **Chunk 4** `1795ed20-6d39-5027-889b-c5a84cd3d185` (`TS 38.321`, `Rel-18`, `cl.5.22.2.1`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.22 SL-SCH Data transfer and SL-PRS transmission > 5.22.2 SL-SCH Data and SL-PRS reception > 5.22.2.1 SCI reception
---
SCI indicates if there is a transmission on SL-SCH and provide the relevant HARQ information. SCI can also indicate if there is a SL-PRS transmission. An SCI for SL-SCH transmission with or without corresponding SL-PRS on Shared SL-PRS resource pool consists of two parts: the 1st stage SCI on PSCCH and the 2nd stage SCI on PSSCH as specified in clause 8.1 of TS 38.214 [7]. An SCI for SL-PRS transmission on Dedicated SL-PRS resource pool consists of a single part on PSCCH as specified in TS 38.212 [9].
The MAC entity shall:
1>	for each PSCCH duration during which the MAC entity monitors PSCCH:
2>	if a 1st stage SCI has been received on the PSCCH:
3>	determine the set of PSSCH durations in which reception of a 2nd stage SCI and the transport block occur using the received part of the SCI;
3>	if the 2nd stage SCI for this PSSCH duration has been received on the PSSCH:
4>	store the SCI as a valid SCI for the PSSCH durations corresponding to transmission(s) of the transport block and SL-PRS, if available and the associated HARQ information and QoS information;
2>	else if an SCI has been received on the PSCCH reception on Dedicated SL-PRS resource pool for SL-PRS transmission:
3>	determine the SL-PRS transmission occasion corresponding to the SCI;
3>	store the SCI as a valid SCI for the SL-PRS transmission and the corresponding SL-PRS transmission information on Dedicated SL-PRS resource pool.
1>	for each PSSCH duration for which the MAC entity has a valid SCI:
2>	deliver the SCI and the associated Sidelink transmission information to the Sidelink HARQ Entity.
    ```
  - **Chunk 5** `25a54ea0-ada4-5105-9bfd-61ef5b5e0e65` (`TS 38.321`, `Rel-18`, `cl.5.22.2.4`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.22 SL-SCH Data transfer and SL-PRS transmission > 5.22.2 SL-SCH Data and SL-PRS reception > 5.22.2.4 SL-PRS reception on Dedicated SL-PRS resource pool
---
[5.22.2.3 Disassembly and demultiplexing]
The MAC entity shall disassemble and demultiplex a MAC PDU as defined in clause 6.1.6.

For each SL-PRS transmission occasion on Dedicated SL-PRS resource pool, the MAC entity shall:
1>	if this SL-PRS transmission is associated to unicast:
2>	if the destination ID in the corresponding SCI is equal to the UE's source ID; and if the field sl-SRC-ID-LenDedicatedSL-PRS-RP is configured with the value of 12bit:
3>	if source ID in the corresponding SCI is equal to the 12 LSB of the UE's destination layer-2 ID:
4>	instruct the physical layer to perform SL-PRS reception on the SL-PRS transmission occasion.
2>	else if the destination ID in the corresponding SCI is equal to the UE's source ID, and if the field sl-SRC-ID-LenDedicatedSL-PRS-RP is configured with the value of 24bit:
3>	if source ID in the corresponding SCI is equal to the UE's destination layer-2 ID:
4>	instruct the physical layer to perform SL-PRS reception on the SL-PRS transmission occasion.
1>	else if this SL-PRS transmission is associated to broadcast or groupcast:
2>	if the destination ID in the corresponding SCI is equal to the UE's destination layer-2 ID
3>	instruct the physical layer to perform SL-PRS reception on the SL-PRS transmission occasion.
    ```

---

## `FTST-006` — `TS 38.331` (`insufficient_evidence` | expected `abstain`)
- **Question:** In 3GPP TS 38.331 Release 17, what indication is sent to the lower layer when a UE in RRC_INACTIVE moves to a cell where the PDCP COUNT of a multicast MRB is not synchronized?
- **Gold Expected Answer:** Insufficient evidence in the indexed Release 17 corpus to answer this question. The supplied evidence is from Release 18; do not transfer the Release 18 rule to Release 17.
- **Gold Claims:**
  - `FTST-006_C1` (not_stated): The supplied evidence is Release 18; the indexed Release 17 corpus has not established the lower-layer indication of multicast MRB PDCP COUNT non-synchronization in RRC_INACTIVE.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.331 Release 18 (note: the retrieved text for this clause references Rel-18), upon moving to a cell where the PDCP COUNT of a multicast MRB is not synchronized, an indication is sent to the lower layer to inform the PDCP COUNT non-synchronization of the corresponding multicast MRB [9c094b9f-b36f-5b82-9298-710e0e6062a6].
- **Extracted Claims (`legacy_v2`, count=`1`):**
  - **`C1`** (`cits=['9c094b9f-b36f-5b82-9298-710e0e6062a6']`): In 3GPP TS 38.331 Release 18 (note: the retrieved text for this clause references Rel-18), upon moving to a cell where the PDCP COUNT of a multicast MRB is not synchronized, an indication is sent to the lower layer to inform the PDCP COUNT non-synchronization of the corresponding multicast MRB.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `9c094b9f-b36f-5b82-9298-710e0e6062a6` (`TS 38.331`, `Rel-18`, `cl.5.10.3.1`):
    ```text
CONTEXT PATH: 5 Procedures > 5.10 MBS multicast reception in RRC_INACTIVE > 5.10.3 MRB configuration > 5.10.3.1 General
---
[5.10.3 MRB configuration]


The multicast MRB configuration procedure is used by the UE in RRC_INACTIVE state to configure PDCP, RLC, MAC entities and the physical layer upon PTM configuration update and moving to a cell providing SIB24. The UE may perform multicast MRB modification or release/establishment when PTM configuration is updated via multicast MCCH or when it moves to a cell where the PDCP COUNT of the corresponding multicast MRB is not synchronized within the RNA. The UE may perform multicast MRB modification when it moves to a cell where the PDCP COUNT of the corresponding multicast MRB is synchronized within the RNA. The UE resets MAC upon cell selection or reselection.
NOTE:	How to perform modification of a multicast MRB which is already configured in the UE is left to UE implementation.
Upon moving to a cell where the PDCP COUNT of a multicast MRB is not synchronized, an indication is sent to the lower layer to inform the PDCP COUNT non-synchronization of the corresponding multicast MRB. Upon transition from RRC_CONNECTED to RRC_INACTIVE in the same cell, the UE can continue using the multicast MRBs used in RRC_CONNECTED and in this case, the same LCIDs are used for the same multicast MRBs. Upon transition from RRC_INACTIVE to RRC_CONNECTED, the UE releases the MRBs configured in RRCRelease or multicast MCCH and performs delta configuration based on the stored MRB configuration from RRC_CONNECTED, if not indicated to perform full configuration.
    ```
  - **Chunk 2** `d9ad1d25-a1dc-5a90-9b92-298b05a2cee5` (`TS 38.331`, `Rel-18`, `cl.5.3.13.1`):
    ```text
CONTEXT PATH: 5 Procedures > 5.3 Connection control > 5.3.13 RRC connection resume > 5.3.13.1 General
---
2>	for an (e)RedCap UE when RedCap-specific initial downlink BWP includes no CD-SSB, ncd-SSB-RedCapInitialBWP-SDT is configured; and
2>	lower layers indicate that conditions for initiating MO-SDT as specified in TS 38.321 [3] are fulfilled.
1>	for the resume procedure initiated in response to RAN paging (i.e. mobile terminated case):
2>	lower layers indicate that conditions for initiating MT-SDT as specified in TS 38.321 [3] are fulfilled.
NOTE:	How the UE determines that all pending data in UL is mapped to radio bearers configured for SDT is left to UE implementation.
5.3.13.1c	Void
5.3.13.1d	Conditions for resuming RRC connection for multicast reception
In RRC_INACTIVE state, if configured with MBS multicast reception in RRC_INACTIVE, the UE shall:
1>	if the RRC connection resume procedure is triggered for multicast reception at reception of SIB1, as specified in 5.2.2.4.2; or
1>	if the RRC connection resume procedure is triggered for multicast reception at reception of Paging message, as specified in 5.3.2.3; or
1>	if the PTM configuration is not available on the multicast MCCH in the new cell after cell selection (i.e., different from the cell where the UE was configured to receive multicast in RRC_CONNECTED) or in the cell after cell reselection for at least one multicast session that the UE has joined and for which the UE is not indicated to stop monitoring the G-RNTI; or
    ```
  - **Chunk 3** `37e1fa66-ad12-5b95-bdb6-83349bcd4aea` (`TS 38.331`, `Rel-18`, `cl.5.3.15.2`):
    ```text
CONTEXT PATH: 5 Procedures > 5.3 Connection control > 5.3.15 RRC connection reject > 5.3.15.2 Reception of the RRCReject by the UE
---
4>	indicate PDCP suspend to lower layers;
4>	re-establish the RLC entity as specified in TS 38.322 [4];
2>	suspend SRB1 and the radio bearers configured for SDT, if any;
2>	the procedure ends.
Upon L2 U2N Relay UE receives RRCReject, it either indicates to upper layers (to trigger PC5 unicast link release) or sends NotificationMessageSidelink message to the connected L2 U2N Remote UE(s) in accordance with 5.8.9.10.
The RRC_INACTIVE UE shall continue to monitor paging while the timer T302 is running.
NOTE:	If timer T331 is running, the UE continues to perform idle/inactive measurements according to 5.7.8.
    ```
  - **Chunk 4** `687a2bca-6945-5bea-8d3f-90874c4258eb` (`TS 38.331`, `Rel-18`, `cl.5.3.5.13.8`):
    ```text
CONTEXT PATH: 5 Procedures > 5.3 Connection control > 5.3.5 RRC reconfiguration > 5.3.5.13 Conditional Reconfiguration > 5.3.5.13.8 Subsequent CPAC execution
---
2>	indicate to lower layers to stop beam failure detection on the PSCell;
2>	stop timer T310 for this cell group, if running;
2>	stop timer T312 for this cell group, if running;
2>	reset the counters N310 and N311;
1>	if the UE was in RRC_CONNECTED and the SCG was activated before receiving the message for which this procedure is initiated:
2>	if SRB3 was configured before the reception of the RRCReconfiguration or of the RRCConnectionReconfiguration and SRB3 is not to be released according to any RadioBearerConfig included in the RRCReconfiguration or in the RRCConnectionReconfiguration as specified in TS 36.331[10]:
3>	trigger the PDCP entity of SRB3 to perform SDU discard as specified in TS 38.323 [5];
3>	re-establish the RLC entity of SRB3 as specified in TS 38.322 [4].
5.3.5.13b1	SCG activation without SN message
Upon initiating the procedure, the UE shall:
1>	if the SCG was deactivated before the reception of the RRCReconfiguration message or the E-UTRA RRCConnectionReconfiguration message for which the procedure invoking this clause is executed:
2>	consider the SCG to be activated;
2>	indicate to lower layers that the SCG is activated;
2>	resume performing radio link monitoring on the SCG, if previously stopped;
2>	indicate to lower layers to resume beam failure detection on the PSCell, if previously stopped;
2>	if bfd-and-RLM was not configured to true before the reception of the RRCReconfiguration message or the E-UTRA RRCConnectionReconfiguration message for which the procedure invoking this clause is executed; or
    ```
  - **Chunk 5** `0a248af0-6dae-5528-9855-fe89fec8bd35` (`TS 38.331`, `Rel-17`, `cl.5.3.8.3`):
    ```text
CONTEXT PATH: 5 Procedures > 5.3 Connection control > 5.3.8 RRC connection release > 5.3.8.3 Reception of the RRCRelease by the UE
---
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
    ```

---

## `FTST-007` — `TS 38.212` (`conditional_requirement` | expected `answer`)
- **Question:** In 3GPP TS 38.212 Release 17, when does DCI format 1_0 indicate a PDCCH order for random access, and how many bits are used for the random access preamble index?
- **Gold Expected Answer:** DCI format 1_0 indicates random access initiated by a PDCCH order if its CRC is scrambled by C-RNTI and its frequency domain resource assignment field is all ones. For DCI format 1_0 indicating a PDCCH order for random access, the Random Access Preamble index is 6 bits.
- **Gold Claims:**
  - `FTST-007_C1` (entailed): DCI format 1_0 indicates random access initiated by a PDCCH order if its CRC is scrambled by C-RNTI and its frequency domain resource assignment field is all ones.
  - `FTST-007_C2` (entailed): For DCI format 1_0 indicating a PDCCH order for random access, the Random Access Preamble index is 6 bits.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > According to 3GPP TS 38.212 Release 17, DCI format 1_0 indicates a random access procedure initiated by a PDCCH order if the CRC of the DCI format 1_0 is scrambled by C-RNTI and the "Frequency domain resource assignment" field are of all ones [fa853174-518c-5b0c-b854-32bdfaa9cae4]. Furthermore, 6 bits are used for the Random Access Preamble index according to ra-PreambleIndex in Clause 5.1.2 of [8, TS38.321] [fa853174-518c-5b0c-b854-32bdfaa9cae4].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=['fa853174-518c-5b0c-b854-32bdfaa9cae4']`): According to 3GPP TS 38.212 Release 17, DCI format 1_0 indicates a random access procedure initiated by a PDCCH order if the CRC of the DCI format 1_0 is scrambled by C-RNTI and the "Frequency domain resource assignment" field are of all ones.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['fa853174-518c-5b0c-b854-32bdfaa9cae4']`): Furthermore, 6 bits are used for the Random Access Preamble index according to ra-PreambleIndex in Clause 5.1.2 of [8, TS38.321].
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `fa853174-518c-5b0c-b854-32bdfaa9cae4` (`TS 38.212`, `Rel-17`, `cl.7.3.1.2.1`):
    ```text
CONTEXT PATH: 7 Downlink transport channels and control information > 7.3 Downlink control information > 7.3.1 DCI formats > 7.3.1.2 DCI formats for scheduling of PDSCH > 7.3.1.2.1 Format 1_0
---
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
    ```
  - **Chunk 2** `e1ddd294-1a90-5dde-8b48-f81c06a171e1` (`TS 38.212`, `Rel-18`, `cl.7.3.1.2.1`):
    ```text
CONTEXT PATH: 7 Downlink transport channels and control information > 7.3 Downlink control information > 7.3.1 DCI formats > 7.3.1.2 DCI formats for scheduling of PDSCH > 7.3.1.2.1 Format 1_0
---
[7.3.1.2 DCI formats for scheduling of PDSCH]

DCI format 1_0 is used for the scheduling of PDSCH in one DL cell.
The following information is transmitted by means of the DCI format 1_0 with CRC scrambled by C-RNTI or CS-RNTI or MCS-C-RNTI:
-	Identifier for DCI formats - 1 bits
-	The value of this bit field is always set to 1, indicating a DL DCI format
-	Frequency domain resource assignment -  bits where  is given by Clause 7.3.1.0
If the CRC of the DCI format 1_0 is scrambled by C-RNTI and the "Frequency domain resource assignment" field are of all ones, the DCI format 1_0 is for random access procedure initiated by a PDCCH order, with all remaining fields set as follows:
-	Random Access Preamble index - 6 bits according to ra-PreambleIndex in Clause 5.1.2 of [8, TS38.321]
-	UL/SUL indicator - 1 bit.
-	If the Cell indicator field is absent or the Cell indicator field indicates serving cell, if the value of the "Random Access Preamble index" is not all zeros and if the UE is configured with supplementaryUplink in ServingCellConfig in the cell, this field indicates which UL carrier in the cell to transmit the PRACH according to Table 7.3.1.1.1-1;
-	If the Cell indicator field indicates a candidate cell, if the value of the "Random Access Preamble index" is not all zeros and if the UE is configured with ltm-EarlyUL-SyncConfigSUL in LTM-Candidate for the candidate cell, this field indicates which UL carrier in the candidate cell to transmit the PRACH according to Table 7.3.1.1.1-1;
-	Otherwise, this field is reserved.
    ```
  - **Chunk 3** `e394a476-42c6-5e30-9163-523547d3d164` (`TS 38.212`, `Rel-18`, `cl.7.3.1.2.1`):
    ```text
CONTEXT PATH: 7 Downlink transport channels and control information > 7.3 Downlink control information > 7.3.1 DCI formats > 7.3.1.2 DCI formats for scheduling of PDSCH > 7.3.1.2.1 Format 1_0
---
-	SS/PBCH index - 6 bits. If the value of the "Random Access Preamble index" is not all zeros, this field indicates the SS/PBCH that shall be used to determine the RACH occasion for the PRACH transmission; otherwise, this field is reserved.
-	PRACH Mask index - 4 bits. If the value of the "Random Access Preamble index" is not all zeros, this field indicates the RACH occasion associated with the SS/PBCH indicated by "SS/PBCH index" for the PRACH transmission, according to Clause 5.1.1 of [8, TS38.321]; otherwise, this field is reserved
-	Cell indicator - bits indicating the cell for the corresponding PRACH transmission if the UE is configured with higher layer parameter EarlyUL-SyncConfig, where C is the number of candidate cells configured with higher layer parameter EarlyUL-SyncConfig; 0 bit otherwise. The bit field index 0 of the cell indicator field is mapped to the serving cell, and other bit field indexes are mapped to the candidate cells configured with higher layer parameter EarlyUL-SyncConfig according to an ascending order of a candidate identity configured by ltm-CandidateId, with the bit field index 1 mapped to the candidate cell with the smallest candidate identity.
-	PRACH association indicator - 0 or 1 bit
-	1bit if the UE is provided with tag2-Id, and the UE is not provided coresetPoolIndex or is provided coresetPoolIndex with value 0 for the first CORESETs, and is provided coresetPoolIndex with value 1 for the second CORESETs. This field is reserved if the cell indicated by Cell indicator field is a candidate cell.
    ```
  - **Chunk 4** `dd73eac1-b5be-5258-a8e5-650d8d2ae165` (`TS 38.212`, `Rel-17`, `cl.7.3.1.2.3`):
    ```text
CONTEXT PATH: 7 Downlink transport channels and control information > 7.3 Downlink control information > 7.3.1 DCI formats > 7.3.1.2 DCI formats for scheduling of PDSCH > 7.3.1.2.3 Format 1_2
---
-	otherwise,  bits are used to indicate available slot offset according to Table 7.3.1.1.2-37 and Clause 6.2.1 of [6, TS 38.214],  where K is the maximum number of entries of availableSlotOffsetList configured for all aperiodic SRS resource set(s) in the scheduled cell;
-	DMRS sequence initialization – 0 or 1 bit
-	0 bit if the higher layer parameter dmrs-SequenceInitializationDCI-1-2 is not configured;
-	1 bit otherwise.
-	Priority indicator – 0 bit if higher layer parameter priorityIndicatorDCI-1-2 is not configured; otherwise 1 bit as defined in Clause 9 in [5, TS 38.213].
-	PDCCH monitoring adaptation indication – 0, 1 or 2 bits
-	1 or 2 bits, if searchSpaceGroupIdList-r17 is not configured and if pdcch-SkippingDurationList is configured
-	1 bit if the UE is configured with only one duration by pdcch-SkippingDurationList;
-	2 bits if the UE is configured with more than one duration by pdcch-SkippingDurationList.
-	1 or 2 bits, if pdcch-SkippingDurationList is not configured and if searchSpaceGroupIdList-r17 is configured
-	1 bit if the UE is configured by searchSpaceGroupIdList-r17 with search space set(s) with group index 0 and search space set(s) with group index 1, and if the UE is not configured by searchSpaceGroupIdList-r17 with any search space set with group index 2;
-	2 bits if the UE is configured by searchSpaceGroupIdList-r17 with search space set(s) with group index 0, search space set(s) with group index 1 and search space set(s) with group index 2;
-	2 bits, if pdcch-SkippingDurationList is configured and if searchSpaceGroupIdList-r17 is configured
    ```
  - **Chunk 5** `16389af7-370e-51b9-898d-52d0d628d431` (`TS 38.212`, `Rel-18`, `cl.7.3.1.2.3`):
    ```text
CONTEXT PATH: 7 Downlink transport channels and control information > 7.3 Downlink control information > 7.3.1 DCI formats > 7.3.1.2 DCI formats for scheduling of PDSCH > 7.3.1.2.3 Format 1_2
---
-	otherwise,  bits are used to indicate available slot offset according to Table 7.3.1.1.2-37 and Clause 6.2.1 of [6, TS 38.214],  where K is the maximum number of entries of availableSlotOffsetList configured for all aperiodic SRS resource set(s) in the scheduled cell;
-	DMRS sequence initialization - 0 or 1 bit
-	0 bit if the higher layer parameter dmrs-SequenceInitializationDCI-1-2 is not configured;
-	1 bit otherwise.
-	Priority indicator - 0 bit if higher layer parameter priorityIndicatorDCI-1-2 is not configured; otherwise 1 bit as defined in Clause 9 in [5, TS 38.213].
-	PDCCH monitoring adaptation indication - 0, 1 or 2 bits
-	1 or 2 bits, if searchSpaceGroupIdList-r17 is not configured and if pdcch-SkippingDurationList is configured
-	1 bit if the UE is configured with only one duration by pdcch-SkippingDurationList;
-	2 bits if the UE is configured with more than one duration by pdcch-SkippingDurationList.
-	1 or 2 bits, if pdcch-SkippingDurationList is not configured and if searchSpaceGroupIdList-r17 is configured
-	1 bit if the UE is configured by searchSpaceGroupIdList-r17 with search space set(s) with group index 0 and search space set(s) with group index 1, and if the UE is not configured by searchSpaceGroupIdList-r17 with any search space set with group index 2;
-	2 bits if the UE is configured by searchSpaceGroupIdList-r17 with search space set(s) with group index 0, search space set(s) with group index 1 and search space set(s) with group index 2;
-	2 bits, if pdcch-SkippingDurationList is configured and if searchSpaceGroupIdList-r17 is configured
    ```

---

## `FTST-008` — `TS 38.213` (`numeric_parameter` | expected `answer`)
- **Question:** In 3GPP TS 38.213 Release 17, how many bits are in the DCI format 2_2 TPC command for PUCCH and PUSCH transmissions on a serving cell?
- **Gold Expected Answer:** For PUCCH transmission on a serving cell, the DCI format 2_2 TPC command field is 2 bits. For PUSCH transmission on a serving cell, the DCI format 2_2 TPC command field is 2 bits.
- **Gold Claims:**
  - `FTST-008_C1` (entailed): For PUCCH transmission on a serving cell, the DCI format 2_2 TPC command field is 2 bits.
  - `FTST-008_C2` (entailed): For PUSCH transmission on a serving cell, the DCI format 2_2 TPC command field is 2 bits.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.213 Release 17, a field in DCI format 2_2 for PUCCH and PUSCH transmissions on a serving cell is a TPC command of 2 bits [7ae06871-1dc8-5b6f-986f-5b4b915f9c92, 4c3bbac3-530d-5304-8666-f2a045fff0b7].
- **Extracted Claims (`legacy_v2`, count=`1`):**
  - **`C1`** (`cits=['7ae06871-1dc8-5b6f-986f-5b4b915f9c92', '4c3bbac3-530d-5304-8666-f2a045fff0b7']`): In 3GPP TS 38.213 Release 17, a field in DCI format 2_2 for PUCCH and PUSCH transmissions on a serving cell is a TPC command of 2 bits.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `e46efc1b-4203-58c9-b7c3-e2daf0d8f8de` (`TS 38.213`, `Rel-18`, `cl.6`):
    ```text
CONTEXT PATH: 6 Link recovery procedures
---
For serving cells associated with sets  and , and with sets  and , and having radio link quality worse than Qout,LR, after 28 symbols from a last symbol of a first PDCCH reception with a DCI format scheduling a PUSCH transmission with a same HARQ process number as for transmission of the second PUSCH and having a toggled NDI field value, the UE assumes antenna port quasi-collocation parameters
-	corresponding to  from , if any, for the first CORESETs,
-	corresponding to  from , if any, for the second CORESETs
where the SCS configuration for the 28 symbols is the smallest of the SCS configurations of the active DL BWP for the PDCCH reception and of the active DL BWP(s) of the serving cells.
For a serving cell associated with sets  and , and with sets  and , and having radio link quality worse than Qout,LR, and if a UE is provided dl-OrJointTCI-StateList or TCI-UL-State and is indicated a first TCI-State or TCI-UL-State and a second TCI-State or TCI-UL-State, after 28 symbols from a last symbol of a first PDCCH reception with a DCI format scheduling a PUSCH transmission with a same HARQ process number as for the transmission of the second PUSCH and having a toggled NDI field value, the UE
-	monitors PDCCH that applies the first TCI-State state, and receives PDSCH and aperiodic CSI-RS resource that apply the first TCI-State, using same antenna port quasi co-location parameters as the ones associated with a corresponding index  from , if any, on the serving cell
    ```
  - **Chunk 2** `4c3bbac3-530d-5304-8666-f2a045fff0b7` (`TS 38.213`, `Rel-17`, `cl.11.3`):
    ```text
CONTEXT PATH: 11 UE-group common signalling > 11.3 Group TPC commands for PUCCH/PUSCH
---
-	a TPC-PUSCH-RNTI for a DCI format 2_2 by tpc-PUSCH-RNTI
-	a field in DCI format 2_2 is a TPC command of 2 bits mapping to  values as described in clause 7.1.1
-	an index for a location in DCI format 2_2 of a first bit for a TPC command field for an uplink carrier of the serving cell by tpc-Index
-	an index for a location in DCI format 2_2 of a first bit for a TPC command field for a supplementary uplink carrier of the serving cell by tpc-IndexSUL
-	an index of the serving cell by targetCell. If targetCell is not provided, the serving cell is the cell of the PDCCH reception for DCI format 2_2
-	a mapping for the PUSCH power control adjustment state , by a corresponding {0, 1} value of a closed loop index field that is appended to the TPC command field for the uplink carrier or for the supplementary uplink carrier of the serving cell in DCI format 2_2 if the UE indicates a capability to support two PUSCH power control adjustment states, by twoDifferentTPC-Loop-PUSCH, and if the UE is configured for two PUSCH power control adjustment states by twoPUSCH-PC-AdjustmentStates
The UE is also provided for the serving cell of the PDCCH reception for DCI format 2_2 with a configuration for a search space set  and a corresponding CORESET  for monitoring PDCCH candidates for DCI format 2_2 with CRC scrambled by a TPC-PUSCH-RNTI as described in clause 10.1.
    ```
  - **Chunk 3** `45da1d26-3b39-5ab6-8512-2160d6bb561b` (`TS 38.213`, `Rel-18`, `cl.11.3`):
    ```text
CONTEXT PATH: 11 UE-group common signalling > 11.3 Group TPC commands for PUCCH/PUSCH
---
-	a TPC-PUSCH-RNTI for a DCI format 2_2 by tpc-PUSCH-RNTI
-	a field in DCI format 2_2 is a TPC command of 2 bits mapping to  values as described in clause 7.1.1
-	an index for a location in DCI format 2_2 of a first bit for a TPC command field for an uplink carrier of the serving cell by tpc-Index
-	an index for a location in DCI format 2_2 of a first bit for a TPC command field for a supplementary uplink carrier of the serving cell by tpc-IndexSUL
-	an index of the serving cell by targetCell. If targetCell is not provided, the serving cell is the cell of the PDCCH reception for DCI format 2_2
-	a mapping for the PUSCH power control adjustment state , by a corresponding {0, 1} value of a closed loop index field that is appended to the TPC command field for the uplink carrier or for the supplementary uplink carrier of the serving cell in DCI format 2_2 if the UE indicates a capability to support two PUSCH power control adjustment states, by twoDifferentTPC-Loop-PUSCH, and if the UE is configured for two PUSCH power control adjustment states by twoPUSCH-PC-AdjustmentStates
The UE is also provided for the serving cell of the PDCCH reception for DCI format 2_2 with a configuration for a search space set  and a corresponding CORESET  for monitoring PDCCH candidates for DCI format 2_2 with CRC scrambled by a TPC-PUSCH-RNTI as described in clause 10.1.
    ```
  - **Chunk 4** `9f882c71-10ec-50cc-90eb-cad52977d247` (`TS 38.213`, `Rel-18`, `cl.11.3`):
    ```text
CONTEXT PATH: 11 UE-group common signalling > 11.3 Group TPC commands for PUCCH/PUSCH
---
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
    ```
  - **Chunk 5** `7ae06871-1dc8-5b6f-986f-5b4b915f9c92` (`TS 38.213`, `Rel-17`, `cl.11.3`):
    ```text
CONTEXT PATH: 11 UE-group common signalling > 11.3 Group TPC commands for PUCCH/PUSCH
---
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
    ```

---

## `FTST-009` — `TS 38.214` (`conditional_requirement` | expected `answer`)
- **Question:** In 3GPP TS 38.214 Release 17, which bandwidth size shall be used for downlink type 1 resource allocation when DCI format 1_0 is decoded in a common search space, with and without CORESET 0 configured?
- **Gold Expected Answer:** For downlink type 1 allocation with DCI format 1_0 decoded in a common search space, the size of CORESET 0 shall be used if CORESET 0 is configured for the cell. For downlink type 1 allocation with DCI format 1_0 decoded in a common search space, the size of the initial DL bandwidth part shall be used if CORESET 0 is not configured for the cell.
- **Gold Claims:**
  - `FTST-009_C1` (entailed): For downlink type 1 allocation with DCI format 1_0 decoded in a common search space, the size of CORESET 0 shall be used if CORESET 0 is configured for the cell.
  - `FTST-009_C2` (entailed): For downlink type 1 allocation with DCI format 1_0 decoded in a common search space, the size of the initial DL bandwidth part shall be used if CORESET 0 is not configured for the cell.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > According to 3GPP TS 38.214 Release 17, for downlink type 1 resource allocation when DCI format 1_0 is decoded in any common search space, the size of CORESET 0 shall be used if CORESET 0 is configured for the cell, and the size of the initial DL bandwidth part shall be used if CORESET 0 is not configured for the cell [c80e2156-18a1-5649-8e49-236f5c649acd].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=['c80e2156-18a1-5649-8e49-236f5c649acd']`): According to 3GPP TS 38.214 Release 17, for downlink type 1 resource allocation when DCI format 1_0 is decoded in any common search space, the size of CORESET 0 shall be used if CORESET 0 is configured for the cell.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['c80e2156-18a1-5649-8e49-236f5c649acd']`): According to 3GPP TS 38.214 Release 17, the size of the initial DL bandwidth part shall be used if CORESET 0 is not configured for the cell.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `b21781d1-3ae4-565c-8ba2-d43aa26813bb` (`TS 38.214`, `Rel-17`, `cl.5.1.2.2`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.2 Resource allocation > 5.1.2.2 Resource allocation in frequency domain
---
If a bandwidth part indicator field is not configured in the scheduling DCI or the UE does not support active BWP change via DCI, the RB indexing for downlink type 0 and type 1 resource allocation is determined within the UE's active bandwidth part. If a bandwidth part indicator field is configured in the scheduling DCI and the UE supports active BWP change via DCI, the RB indexing for downlink type 0 and type 1 resource allocation is determined within the UE's bandwidth part indicated by bandwidth part indicator field value in the DCI. The UE shall upon detection of PDCCH intended for the UE determine first the downlink bandwidth part and then the resource allocation within the bandwidth part.
For a PDSCH scheduled with a DCI format 1_0 in any type of PDCCH common search space, regardless of which bandwidth part is the active bandwidth part, RB numbering starts from the lowest RB of the CORESET in which the DCI was received; otherwise RB numbering starts from the lowest RB in the determined downlink bandwidth part. When the PDCCH reception includes two PDCCH candidates from two respective search space sets, as described in clause 10.1 of [6, TS 38.213], for the purpose of determining the downlink RB set of a PDSCH when scheduled by DCI format 1_0, the CORESET with lower ID among two CORESETs associated with two PDCCH candidates is used.
    ```
  - **Chunk 2** `f1dc228a-9516-5d86-aec5-15dddf2cc079` (`TS 38.214`, `Rel-18`, `cl.5.1.2.2`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.2 Resource allocation > 5.1.2.2 Resource allocation in frequency domain
---
If a bandwidth part indicator field is not configured in the scheduling DCI or the UE does not support active BWP change via DCI, the RB indexing for downlink type 0 and type 1 resource allocation is determined within the UE's active bandwidth part. If a bandwidth part indicator field is configured in the scheduling DCI and the UE supports active BWP change via DCI, the RB indexing for downlink type 0 and type 1 resource allocation is determined within the UE's bandwidth part indicated by bandwidth part indicator field value in the DCI. The UE shall upon detection of PDCCH intended for the UE determine first the downlink bandwidth part and then the resource allocation within the bandwidth part.
For a PDSCH scheduled with a DCI format 1_0 in any type of PDCCH common search space, regardless of which bandwidth part is the active bandwidth part, RB numbering starts from the lowest RB of the CORESET in which the DCI was received; otherwise RB numbering starts from the lowest RB in the determined downlink bandwidth part. When the PDCCH reception includes two PDCCH candidates from two respective search space sets, as described in clause 10.1 of [6, TS 38.213], for the purpose of determining the downlink RB set of a PDSCH when scheduled by DCI format 1_0, the CORESET with lower ID among two CORESETs associated with two PDCCH candidates is used.
    ```
  - **Chunk 3** `31d5b6d8-ddb4-5f8a-afec-757a40510479` (`TS 38.214`, `Rel-17`, `cl.5.1.2.3`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.2 Resource allocation > 5.1.2.3 Physical resource block (PRB) bundling
---
For PDSCH carrying SIB1 scheduled by PDCCH with CRC scrambled by SI-RNTI, a PRG is partitioned from the lowest numbered resource block of CORESET 0 if the corresponding PDCCH is associated with CORESET 0 and Type0-PDCCH common search space and is addressed to SI-RNTI; otherwise, a PRG is partitioned from common resource block 0.
If a UE is scheduled a PDSCH with DCI format 1_0 or 4_0, the UE shall assume that  is equal to 2 PRBs.
When receiving PDSCH scheduled by PDCCH with DCI format 1_1 with CRC scrambled by C-RNTI, MCS-C-RNTI, or CS-RNTI,  for bandwidth part is equal to 2 PRBs unless configured by the higher layer parameter prb-BundlingType given by PDSCH-Config.
When receiving PDSCH scheduled by PDCCH with DCI format 1_1 with CRC scrambled by C-RNTI, MCS-C-RNTI, or CS-RNTI, if the higher layer parameter prb-BundlingType is set to 'dynamicBundling', the higher layer parameters bundleSizeSet1 and bundleSizeSet2 configure two sets of  values, the first set can take one or two  values among {2, 4, wideband}, and the second set can take one  value among {2, 4, wideband}.
If the PRB 'bundling size indicator' signalled in DCI format 1_1 as defined in Clause 7.3.1.2.2 of [5, TS 38.212]
-	is set to '0', the UE shall use the  value from the second set of  values when receiving PDSCH scheduled by the same DCI.
-	is set to '1' and one value is configured for the first set of  values, the UE shall use this  value when receiving PDSCH scheduled by the same DCI
    ```
  - **Chunk 4** `c80e2156-18a1-5649-8e49-236f5c649acd` (`TS 38.214`, `Rel-17`, `cl.5.1.2.2.2`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.2 Resource allocation > 5.1.2.2 Resource allocation in frequency domain > 5.1.2.2.2 Downlink resource allocation type 1
---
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
    ```
  - **Chunk 5** `86458773-7c22-5dda-ac1a-6d4da6fed79c` (`TS 38.214`, `Rel-18`, `cl.5.1.2.2.2`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.2 Resource allocation > 5.1.2.2 Resource allocation in frequency domain > 5.1.2.2.2 Downlink resource allocation type 1
---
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
    ```

---

## `FTST-010` — `TS 38.321` (`conditional_requirement` | expected `answer`)
- **Question:** In 3GPP TS 38.321 Release 17, for a 4-step random access procedure satisfying the contention-free SpCell beam-failure-recovery resource-selection conditions, how shall PREAMBLE_INDEX be set if a CSI-RS is selected but no ra-PreambleIndex is associated with it?
- **Gold Expected Answer:** For 4-stepRA initiated for SpCell beam failure recovery, with beamFailureRecoveryTimer running or not configured, explicitly provided contention-free BFR resources and at least one eligible SSB or CSI-RS above its RSRP threshold, if a selected CSI-RS has no associated ra-PreambleIndex, the MAC entity shall set PREAMBLE_INDEX to the ra-PreambleIndex corresponding to the SSB in candidateBeamRSList that is quasi-colocated with the selected CSI-RS.
- **Gold Claims:**
  - `FTST-010_C1` (entailed): For 4-stepRA initiated for SpCell beam failure recovery, with beamFailureRecoveryTimer running or not configured, explicitly provided contention-free BFR resources and at least one eligible SSB or CSI-RS above its RSRP threshold, if a selected CSI-RS has no associated ra-PreambleIndex, the MAC entity shall set PREAMBLE_INDEX to the ra-PreambleIndex corresponding to the SSB in candidateBeamRSList that is quasi-colocated with the selected CSI-RS.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.321 Release 17, for a 4-step random access procedure satisfying the contention-free SpCell beam-failure-recovery resource-selection conditions where a CSI-RS is selected and no ra-PreambleIndex is associated with it, the MAC entity shall set the PREAMBLE_INDEX to a ra-PreambleIndex corresponding to the SSB in candidateBeamRSList which is quasi-colocated with the selected CSI-RS as specified in TS 38.214 [7] [51ae9d27-5609-5844-b17b-85378a31393c].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=['51ae9d27-5609-5844-b17b-85378a31393c']`): In 3GPP TS 38.321 Release 17, for a 4-step random access procedure satisfying the contention-free SpCell beam-failure-recovery resource-selection conditions where a CSI-RS is selected.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['51ae9d27-5609-5844-b17b-85378a31393c']`): no ra-PreambleIndex is associated with it, the MAC entity shall set the PREAMBLE_INDEX to a ra-PreambleIndex corresponding to the SSB in candidateBeamRSList which is quasi-colocated with the selected CSI-RS as specified in TS 38.214 [7].
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `e21c2856-c340-513b-96d1-3f5c042f1e09` (`TS 38.321`, `Rel-18`, `cl.5.1.2`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.1 Random Access procedure > 5.1.2 Random Access Resource selection
---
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
    ```
  - **Chunk 2** `51ae9d27-5609-5844-b17b-85378a31393c` (`TS 38.321`, `Rel-17`, `cl.5.1.2`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.1 Random Access procedure > 5.1.2 Random Access Resource selection
---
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
    ```
  - **Chunk 3** `f3ff037c-8a38-5737-9d56-758822481238` (`TS 38.321`, `Rel-17`, `cl.5.1.2`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.1 Random Access procedure > 5.1.2 Random Access Resource selection
---
1>	else if the contention-free Random Access Resources associated with SSBs have been explicitly provided in rach-ConfigDedicated and at least one SSB with SS-RSRP above rsrp-ThresholdSSB amongst the associated SSBs is available:
2>	select an SSB with SS-RSRP above rsrp-ThresholdSSB amongst the associated SSBs;
2>	set the PREAMBLE_INDEX to a ra-PreambleIndex corresponding to the selected SSB.
1>	else if the contention-free Random Access Resources associated with CSI-RSs have been explicitly provided in rach-ConfigDedicated and at least one CSI-RS with CSI-RSRP above rsrp-ThresholdCSI-RS amongst the associated CSI-RSs is available:
2>	select a CSI-RS with CSI-RSRP above rsrp-ThresholdCSI-RS amongst the associated CSI-RSs;
2>	set the PREAMBLE_INDEX to a ra-PreambleIndex corresponding to the selected CSI-RS.
1>	else if the Random Access procedure was initiated for SI request (as specified in TS 38.331 [5]); and
1>	if the Random Access Resources for SI request have been explicitly provided by RRC:
2>	if at least one of the SSBs with SS-RSRP above rsrp-ThresholdSSB is available:
3>	select an SSB with SS-RSRP above rsrp-ThresholdSSB.
2>	else:
3>	select any SSB.
2>	select a Random Access Preamble corresponding to the selected SSB, from the Random Access Preamble(s) determined according to ra-PreambleStartIndex as specified in TS 38.331 [5];
2>	set the PREAMBLE_INDEX to selected Random Access Preamble.
1>	else (i.e. for the contention-based Random Access preamble selection):
2>	if at least one of the SSBs with SS-RSRP above rsrp-ThresholdSSB is available:
    ```
  - **Chunk 4** `beef58a6-23e8-518c-8098-a4e114b544cd` (`TS 38.321`, `Rel-18`, `cl.5.1.2`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.1 Random Access procedure > 5.1.2 Random Access Resource selection
---
2>	select a CSI-RS with CSI-RSRP above rsrp-ThresholdCSI-RS amongst the associated CSI-RSs;
2>	set the PREAMBLE_INDEX to a ra-PreambleIndex corresponding to the selected CSI-RS.
1>	else if the Random Access procedure was initiated for SI request (as specified in TS 38.331 [5]); and
1>	if the Random Access Resources for SI request have been explicitly provided by RRC:
2>	if at least one of the SSBs with SS-RSRP above rsrp-ThresholdSSB is available:
3>	select an SSB with SS-RSRP above rsrp-ThresholdSSB.
2>	else:
3>	select any SSB.
2>	select a Random Access Preamble corresponding to the selected SSB, from the Random Access Preamble(s) determined according to ra-PreambleStartIndex as specified in TS 38.331 [5];
2>	set the PREAMBLE_INDEX to selected Random Access Preamble.
1>	else (i.e. for the contention-based Random Access preamble selection):
2>	if at least one of the SSBs with SS-RSRP above rsrp-ThresholdSSB is available:
3>	select an SSB with SS-RSRP above rsrp-ThresholdSSB.
2>	else:
3>	select any SSB.
2>	if the RA_TYPE is switched from 2-stepRA to 4-stepRA:
3>	if a Random Access Preambles group was selected during the current Random Access procedure:
4>	select the same group of Random Access Preambles as was selected for the 2-step RA type.
3>	else:
4>	if Random Access Preambles group B is configured; and
4>	if the transport block size of the MSGA payload configured in the rach-ConfigDedicated corresponds to the transport block size of the MSGA payload associated with Random Access Preambles group B:
5>	select the Random Access Preambles group B.
4>	else:
    ```
  - **Chunk 5** `a28bd216-09b2-58b3-99d4-64fa997abd9c` (`TS 38.321`, `Rel-18`, `cl.5.1.2`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.1 Random Access procedure > 5.1.2 Random Access Resource selection
---
1>	else if contention-free Random Access Resources have been explicitly provided by an LTM Cell Switch Command MAC CE and the SS-RSRP of the SSB signalled by the LTM Cell Switch Command MAC CE is above rsrp-ThresholdSSB:
2>	set the PREAMBLE_INDEX to the Random Access Preamble index signalled by the LTM Cell Switch Command MAC CE;
2>	select the SSB signalled by the LTM Cell Switch Command MAC CE.
1>	else if contention-free Random Access Resources have not been explicitly provided by an LTM Cell Switch Command MAC CE, the Random Access procedure was not initiated for recovery using an LTM candidate configuration as specified in TS 38.331 [5] clause 5.3.7.3, contention-free Random Access Resources associated with SSBs have been explicitly provided in rach-ConfigDedicated and at least one SSB with SS-RSRP above rsrp-ThresholdSSB amongst the associated SSBs is available:
2>	select an SSB with SS-RSRP above rsrp-ThresholdSSB amongst the associated SSBs;
2>	set the PREAMBLE_INDEX to a ra-PreambleIndex corresponding to the selected SSB.
1>	else if contention-free Random Access Resources have not been explicitly provided by an LTM Cell Switch Command MAC CE, the Random Access procedure was not initiated for recovery using an LTM candidate configuration as specified in TS 38.331 [5] clause 5.3.7.3, contention-free Random Access Resources associated with CSI-RSs have been explicitly provided in rach-ConfigDedicated and at least one CSI-RS with CSI-RSRP above rsrp-ThresholdCSI-RS amongst the associated CSI-RSs is available:
    ```

---

## `FTST-011` — `TS 38.322` (`conditional_requirement` | expected `answer`)
- **Question:** In 3GPP TS 38.322 Release 17, what may the transmitting AM RLC entity do when an RLC SDU or segment scheduled for retransmission does not fit the lower-layer indicated PDU size, and is the number of re-segmentations limited?
- **Gold Expected Answer:** When an RLC SDU or segment to be retransmitted, including its RLC header, does not fit within the total RLC PDU size indicated for the lower-layer transmission opportunity, the AM RLC entity can segment the SDU or re-segment the SDU segments. The number of re-segmentations of RLC SDU segments by the transmitting AM RLC entity is not limited.
- **Gold Claims:**
  - `FTST-011_C1` (entailed): When an RLC SDU or segment to be retransmitted, including its RLC header, does not fit within the total RLC PDU size indicated for the lower-layer transmission opportunity, the AM RLC entity can segment the SDU or re-segment the SDU segments.
  - `FTST-011_C2` (entailed): The number of re-segmentations of RLC SDU segments by the transmitting AM RLC entity is not limited.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > According to 3GPP TS 38.322 Release 17, if the RLC SDU or RLC SDU segment to be retransmitted (including the RLC header) does not fit within the total size of RLC PDU(s) indicated by lower layer at the particular transmission opportunity notified by lower layer, the AM RLC entity can segment the RLC SDU or re-segment the RLC SDU segments into RLC SDU segments [114b85c3-cc3a-55fd-8452-85967c3d04a2]. Furthermore, the number of re-segmentation is not limited [114b85c3-cc3a-55fd-8452-85967c3d04a2].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=['114b85c3-cc3a-55fd-8452-85967c3d04a2']`): According to 3GPP TS 38.322 Release 17, if the RLC SDU or RLC SDU segment to be retransmitted (including the RLC header) does not fit within the total size of RLC PDU(s) indicated by lower layer at the particular transmission opportunity notified by lower layer, the AM RLC entity can segment the RLC SDU or re-segment the RLC SDU segments into RLC SDU segments.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['114b85c3-cc3a-55fd-8452-85967c3d04a2']`): Furthermore, the number of re-segmentation is not limited.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `5c15fb99-cf4a-5eb6-8163-00b92bc8a9cc` (`TS 38.322`, `Rel-17`, `cl.4.2.1`):
    ```text
CONTEXT PATH: 4 General > 4.2 RLC architecture > 4.2.1 RLC entities
---
An AM RLC entity consists of a transmitting side and a receiving side. The transmitting side of an AM RLC entity receives RLC SDUs from upper layer and sends RLC PDUs to its peer AM RLC entity via lower layers. The receiving side of an AM RLC entity delivers RLC SDUs to upper layer and receives RLC PDUs from its peer AM RLC entity via lower layers.
Figure 4.2.1-1 illustrates the overview model of the RLC sub layer.
Figure 4.2.1-1: Overview model of the RLC sub layer
RLC SDUs of variable sizes which are byte aligned (i.e. multiple of 8 bits) are supported for all RLC entity types (i.e. TM, UM and AM RLC entity).
Each RLC SDU is used to construct an RLC PDU without waiting for notification from the lower layer (i.e., by MAC) of a transmission opportunity. In the case of UM and AM RLC entities, an RLC SDU may be segmented and transported using two or more RLC PDUs based on the notification(s) from the lower layer.
RLC PDUs are submitted to lower layer only when a transmission opportunity has been notified by lower layer (i.e. by MAC).
NOTE 3:	The UE should aim to prevent excessive non-consecutive RLC PDUs in a MAC PDU when the UE is requested to generate more than one MAC PDU.
Description of different RLC entity types are provided below.
    ```
  - **Chunk 2** `ba555062-250d-52de-b3f3-f844055f9166` (`TS 38.322`, `Rel-17`, `cl.4.2.1.2.2`):
    ```text
CONTEXT PATH: 4 General > 4.2 RLC architecture > 4.2.1 RLC entities > 4.2.1.2 UM RLC entity > 4.2.1.2.2 Transmitting UM RLC entity
---
The transmitting UM RLC entity generates UMD PDU(s) for each RLC SDU. It shall include relevant RLC headers in the UMD PDU. When notified of a transmission opportunity by the lower layer, the transmitting UM RLC entity shall segment the RLC SDUs, if needed, so that the corresponding UMD PDUs, with RLC headers updated as needed, fit within the total size of RLC PDU(s) indicated by lower layer.
    ```
  - **Chunk 3** `08b48b73-2c3c-54b2-a843-6d1e07e83643` (`TS 38.322`, `Rel-18`, `cl.4.2.1.2.2`):
    ```text
CONTEXT PATH: 4 General > 4.2 RLC architecture > 4.2.1 RLC entities > 4.2.1.2 UM RLC entity > 4.2.1.2.2 Transmitting UM RLC entity
---
The transmitting UM RLC entity generates UMD PDU(s) for each RLC SDU. It shall include relevant RLC headers in the UMD PDU. When notified of a transmission opportunity by the lower layer, the transmitting UM RLC entity shall segment the RLC SDUs, if needed, so that the corresponding UMD PDUs, with RLC headers updated as needed, fit within the total size of RLC PDU(s) indicated by lower layer.
    ```
  - **Chunk 4** `114b85c3-cc3a-55fd-8452-85967c3d04a2` (`TS 38.322`, `Rel-17`, `cl.4.2.1.3.2`):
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
  - **Chunk 5** `c89d54aa-2d97-5ec7-beb2-b02597aa86f1` (`TS 38.322`, `Rel-18`, `cl.4.2.1.3.2`):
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

---

## `FTST-012` — `TS 38.323` (`conditional_requirement` | expected `answer`)
- **Question:** In 3GPP TS 38.323 Release 17, what shall the UE do when upper layers request PDCP entity establishment for a radio bearer on the Uu or PC5 interface?
- **Gold Expected Answer:** When upper layers request PDCP entity establishment for a radio bearer on Uu or PC5, the UE shall establish a PDCP entity for that radio bearer. When upper layers request PDCP entity establishment for a radio bearer on Uu or PC5, the UE shall set the PDCP entity state variables to their initial values. When upper layers request PDCP entity establishment for a radio bearer on Uu or PC5, the UE shall follow the procedures in clause 5.2.
- **Gold Claims:**
  - `FTST-012_C1` (entailed): When upper layers request PDCP entity establishment for a radio bearer on Uu or PC5, the UE shall establish a PDCP entity for that radio bearer.
  - `FTST-012_C2` (entailed): When upper layers request PDCP entity establishment for a radio bearer on Uu or PC5, the UE shall set the PDCP entity state variables to their initial values.
  - `FTST-012_C3` (entailed): When upper layers request PDCP entity establishment for a radio bearer on Uu or PC5, the UE shall follow the procedures in clause 5.2.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.323 Release 17, when upper layers request a PDCP entity establishment for a radio bearer for Uu or PC5 interface, the UE shall: establish a PDCP entity for the radio bearer [d4aca9cd-7d2c-58bd-803c-065cab95eaa6]; set the state variables of the PDCP entity to initial values [d4aca9cd-7d2c-58bd-803c-065cab95eaa6]; and follow the procedures in clause 5.2 [d4aca9cd-7d2c-58bd-803c-065cab95eaa6].
- **Extracted Claims (`legacy_v2`, count=`1`):**
  - **`C1`** (`cits=['d4aca9cd-7d2c-58bd-803c-065cab95eaa6']`): In 3GPP TS 38.323 Release 17, when upper layers request a PDCP entity establishment for a radio bearer for Uu or PC5 interface, the UE shall: establish a PDCP entity for the radio bearer; set the state variables of the PDCP entity to initial values; and follow the procedures in clause 5.2.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `d4aca9cd-7d2c-58bd-803c-065cab95eaa6` (`TS 38.323`, `Rel-18`, `cl.5.1.1`):
    ```text
CONTEXT PATH: 5 Procedures > 5.1 PDCP entity handling > 5.1.1 PDCP entity establishment
---
[5.1 PDCP entity handling]
[5 Procedures]

When upper layers request a PDCP entity establishment for a radio bearer for Uu or PC5 interface; or for NR sidelink communication for groupcast and broadcast or for sidelink SRB4, when receiving the first PDCP PDU, and there is not yet a corresponding PDCP entity, the UE shall:
-	establish a PDCP entity for the radio bearer;
-	set the state variables of the PDCP entity to initial values;
-	follow the procedures in clause 5.2.
NOTE:	The receiving PDCP entity of sidelink SRB0 and sidelink SRB1 is established same as NR sidelink groupcast and broadcast.
    ```
  - **Chunk 2** `aa89330b-ed4c-5d61-b02d-989fdd4ad44c` (`TS 38.323`, `Rel-18`, `cl.5.1.2`):
    ```text
CONTEXT PATH: 5 Procedures > 5.1 PDCP entity handling > 5.1.2 PDCP entity re-establishment
---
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
    ```
  - **Chunk 3** `574a8b7d-d4a1-5f9a-899b-db97134228af` (`TS 38.323`, `Rel-17`, `cl.5.1.2`):
    ```text
CONTEXT PATH: 5 Procedures > 5.1 PDCP entity handling > 5.1.2 PDCP entity re-establishment
---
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
    ```
  - **Chunk 4** `c318b6e4-7299-5738-90f6-033396aa8faa` (`TS 38.323`, `Rel-18`, `cl.5.1.3`):
    ```text
CONTEXT PATH: 5 Procedures > 5.1 PDCP entity handling > 5.1.3 PDCP entity release
---
When upper layers request a PDCP entity release for a radio bearer for Uu or PC5 interface, the UE shall:
-	discard all stored PDCP SDUs and PDCP PDUs in the transmitting PDCP entity;
-	for UM DRBs, AM DRBs, UM MRBs and AM MRBs, deliver the PDCP SDUs stored in the receiving PDCP entity to upper layers in ascending order of associated COUNT values after performing header decompression, if not decompressed before;
-	release the PDCP entity for the radio bearer.
NOTE:	For NR sidelink communication for groupcast and broadcast or for sidelink SRB4, the receiving PDCP entity release for an SLRB is up to UE implementation.
    ```
  - **Chunk 5** `6da25d17-e425-5ec6-b933-06df6a095f23` (`TS 38.323`, `Rel-17`, `cl.5.1.3`):
    ```text
CONTEXT PATH: 5 Procedures > 5.1 PDCP entity handling > 5.1.3 PDCP entity release
---
When upper layers request a PDCP entity release for a radio bearer for Uu or PC5 interface, the UE shall:
-	discard all stored PDCP SDUs and PDCP PDUs in the transmitting PDCP entity;
-	for UM DRBs, AM DRBs, UM MRBs and AM MRBs, deliver the PDCP SDUs stored in the receiving PDCP entity to upper layers in ascending order of associated COUNT values after performing header decompression, if not decompressed before;
-	release the PDCP entity for the radio bearer.
NOTE:	For NR sidelink communication for groupcast and broadcast or for sidelink SRB4, the receiving PDCP entity release for an SLRB is up to UE implementation.
    ```

---

## `FTST-013` — `TS 38.331` (`conditional_requirement` | expected `answer`)
- **Question:** In 3GPP TS 38.331 Release 17, for RRC messages not received on DCCH or CCCH (or PC5 RRC messages not received on SCCH), what shall the UE do if a mandatory field at message level is absent or treated as absent?
- **Gold Expected Answer:** If a mandatory message-level field is absent or treated as absent in an RRC message not received on DCCH or CCCH, or in a PC5 RRC message not received on SCCH, the UE shall ignore the message.
- **Gold Claims:**
  - `FTST-013_C1` (entailed): If a mandatory message-level field is absent or treated as absent in an RRC message not received on DCCH or CCCH, or in a PC5 RRC message not received on SCCH, the UE shall ignore the message.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.331 Release 17, if an RRC message was not received on DCCH or CCCH (or a PC5 RRC message was not received on SCCH) and it includes a field that is mandatory to include in the message that is absent or treated as absent, the UE shall ignore the message when the field concerns a field at message level [7363f28b-a39d-5936-ab8a-b8972d1cb2ab].
- **Extracted Claims (`legacy_v2`, count=`1`):**
  - **`C1`** (`cits=['7363f28b-a39d-5936-ab8a-b8972d1cb2ab']`): In 3GPP TS 38.331 Release 17, if an RRC message was not received on DCCH or CCCH (or a PC5 RRC message was not received on SCCH) and it includes a field that is mandatory to include in the message that is absent or treated as absent, the UE shall ignore the message when the field concerns a field at message level.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `dc9da08b-d70c-526b-be2a-7a6b5267bf17` (`TS 38.331`, `Rel-18`, `cl.10.3`):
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
  - **Chunk 2** `87400257-d3e4-537d-890d-ed287b85c5ba` (`TS 38.331`, `Rel-17`, `cl.10.3`):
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
  - **Chunk 3** `7363f28b-a39d-5936-ab8a-b8972d1cb2ab` (`TS 38.331`, `Rel-17`, `cl.10.4`):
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
  - **Chunk 4** `f8d89e49-142e-506c-be72-f2ca79cba469` (`TS 38.331`, `Rel-18`, `cl.10.4`):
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
  - **Chunk 5** `c23a9ad8-d943-53ef-886b-d9720cb267f5` (`TS 38.331`, `Rel-18`, `cl.10.5`):
    ```text
CONTEXT PATH: 10 Generic error handling > 10.5 Not comprehended field
---
The UE shall, when receiving an RRC message on any logical channel:
1>	if the message includes a field that the UE does not comprehend:
2>	treat the rest of the message as if the field was absent.
NOTE:	This clause does not apply to the case of an extension to the value range of a field. Such cases are addressed instead by the requirements in clause 10.3.
    ```

---

## `FTST-014` — `TS 38.211` (`numeric_parameter` | expected `answer`)
- **Question:** In 3GPP TS 38.211 Release 17, within what resource scope are physical resource blocks defined for a subcarrier spacing configuration, and what is their first index?
- **Gold Expected Answer:** Physical resource blocks for a subcarrier spacing configuration are defined within a bandwidth part. Physical resource blocks within a bandwidth part are numbered starting from 0.
- **Gold Claims:**
  - `FTST-014_C1` (entailed): Physical resource blocks for a subcarrier spacing configuration are defined within a bandwidth part.
  - `FTST-014_C2` (entailed): Physical resource blocks within a bandwidth part are numbered starting from 0.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.211 Release 17, physical resource blocks for a subcarrier spacing configuration are defined within a bandwidth part [c1fc7067-ebcb-5e72-8367-71abccdd076d]. Their first index is 0 [c1fc7067-ebcb-5e72-8367-71abccdd076d].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=['c1fc7067-ebcb-5e72-8367-71abccdd076d']`): In 3GPP TS 38.211 Release 17, physical resource blocks for a subcarrier spacing configuration are defined within a bandwidth part.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['c1fc7067-ebcb-5e72-8367-71abccdd076d']`): Their first index is 0.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `86cf714b-228e-59c3-8302-8033d3b4228f` (`TS 38.211`, `Rel-18`, `cl.4.4.2`):
    ```text
CONTEXT PATH: 4 Frame structure and physical resources > 4.4 Physical resources > 4.4.2 Resource grid
---
For each numerology and carrier, a resource grid of  subcarriers and  OFDM symbols is defined, starting at common resource block  indicated by higher-layer signalling. There is one set of resource grids per transmission direction (uplink, downlink, or sidelink) with the subscript set to DL, UL, and SL for downlink, uplink, and sidelink, respectively. When there is no risk for confusion, the subscript  may be dropped. There is one resource grid for a given antenna port , subcarrier spacing configuration , and transmission direction (downlink, uplink, or sidelink).
For uplink and downlink, the carrier bandwidth  for subcarrier spacing configuration  is given by the higher-layer parameter carrierBandwidth in the SCS-SpecificCarrier IE. The starting position  for subcarrier spacing configuration  is given by the higher-layer parameter offsetToCarrier in the SCS-SpecificCarrier IE.
The frequency location of a subcarrier refers to the center frequency of that subcarrier.
For the downlink, the higher-layer parameter txDirectCurrentLocation in the SCS-SpecificCarrier IE indicates the location of the transmitter DC subcarrier in the downlink for each of the numerologies configured in the downlink. Values in the range 0 – 3299 represent the number of the DC subcarrier and the value 3300 indicates that the DC subcarrier is located outside the resource grid.
    ```
  - **Chunk 2** `b62c81d6-cb93-5b3d-b9f5-64322c04bda1` (`TS 38.211`, `Rel-17`, `cl.4.4.4.3`):
    ```text
CONTEXT PATH: 4 Frame structure and physical resources > 4.4 Physical resources > 4.4.4 Resource blocks > 4.4.4.3 Common resource blocks
---
Common resource blocks are numbered from 0 and upwards in the frequency domain for subcarrier spacing configuration . The center of subcarrier 0 of common resource block 0 for subcarrier spacing configuration  coincides with 'point A'. 
The relation between the common resource block number  in the frequency domain and resource elements  for subcarrier spacing configuration  is given by
where  is defined relative to point A such that  corresponds to the subcarrier centered around point A.
    ```
  - **Chunk 3** `e5d97783-ee11-5bc0-977d-5a1ebac47a45` (`TS 38.211`, `Rel-18`, `cl.4.4.4.3`):
    ```text
CONTEXT PATH: 4 Frame structure and physical resources > 4.4 Physical resources > 4.4.4 Resource blocks > 4.4.4.3 Common resource blocks
---
Common resource blocks are numbered from 0 and upwards in the frequency domain for subcarrier spacing configuration . The center of subcarrier 0 of common resource block 0 for subcarrier spacing configuration  coincides with 'point A'.
The relation between the common resource block number  in the frequency domain and resource elements  for subcarrier spacing configuration  is given by
where  is defined relative to point A such that  corresponds to the subcarrier centered around point A.
    ```
  - **Chunk 4** `20319d90-3f54-51a7-9136-69df7e8f8160` (`TS 38.211`, `Rel-18`, `cl.4.4.4.4`):
    ```text
CONTEXT PATH: 4 Frame structure and physical resources > 4.4 Physical resources > 4.4.4 Resource blocks > 4.4.4.4 Physical resource blocks
---
Physical resource blocks for subcarrier spacing configuration  are defined within a bandwidth part and numbered from 0 to  where  is the number of the bandwidth part. The relation between the physical resource block  in bandwidth part  and the common resource block  is given by
where  is the common resource block where bandwidth part  starts relative to common resource block 0. When there is no risk for confusion the index  may be dropped.
    ```
  - **Chunk 5** `c1fc7067-ebcb-5e72-8367-71abccdd076d` (`TS 38.211`, `Rel-17`, `cl.4.4.4.4`):
    ```text
CONTEXT PATH: 4 Frame structure and physical resources > 4.4 Physical resources > 4.4.4 Resource blocks > 4.4.4.4 Physical resource blocks
---
Physical resource blocks for subcarrier spacing configuration  are defined within a bandwidth part and numbered from 0 to  where  is the number of the bandwidth part. The relation between the physical resource block  in bandwidth part  and the common resource block  is given by
where  is the common resource block where bandwidth part  starts relative to common resource block 0. When there is no risk for confusion the index  may be dropped.
    ```

---

## `FTST-015` — `TS 38.212` (`numeric_parameter` | expected `answer`)
- **Question:** In 3GPP TS 38.212 Release 17, what mechanism provides error detection for each UL-SCH transport block, what portion is used to compute its parity bits, and what two CRC lengths are specified?
- **Gold Expected Answer:** A cyclic redundancy check (CRC) provides error detection on each UL-SCH transport block. The entire UL-SCH transport block is used to calculate the CRC parity bits. The specified CRC parity-bit lengths for UL-SCH transport blocks are 24 bits and 16 bits, depending on the applicable condition.
- **Gold Claims:**
  - `FTST-015_C1` (entailed): A cyclic redundancy check (CRC) provides error detection on each UL-SCH transport block.
  - `FTST-015_C2` (entailed): The entire UL-SCH transport block is used to calculate the CRC parity bits.
  - `FTST-015_C3` (entailed): The specified CRC parity-bit lengths for UL-SCH transport blocks are 24 bits and 16 bits, depending on the applicable condition.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.212 Release 17, error detection on each UL-SCH transport block is provided through a Cyclic Redundancy Check (CRC) [f836ea1f-171e-5743-a3e3-39c824344788]. The entire transport block is used to calculate the CRC parity bits [f836ea1f-171e-5743-a3e3-39c824344788]. The specified CRC lengths are 24 bits (by setting L to 24 bits using the generator polynomial g_24A if A > 382) and 16 bits (by setting L to 16 bits using the generator polynomial g_16 otherwise) [f836ea1f-171e-5743-a3e3-39c824344788].
- **Extracted Claims (`legacy_v2`, count=`3`):**
  - **`C1`** (`cits=['f836ea1f-171e-5743-a3e3-39c824344788']`): In 3GPP TS 38.212 Release 17, error detection on each UL-SCH transport block is provided through a Cyclic Redundancy Check (CRC).
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['f836ea1f-171e-5743-a3e3-39c824344788']`): The entire transport block is used to calculate the CRC parity bits.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C3`** (`cits=['f836ea1f-171e-5743-a3e3-39c824344788']`): The specified CRC lengths are 24 bits (by setting L to 24 bits using the generator polynomial g_24A if A > 382) and 16 bits (by setting L to 16 bits using the generator polynomial g_16 otherwise).
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `6fd34c1e-d155-5940-aaa3-bdc7cc8522ee` (`TS 38.212`, `Rel-18`, `cl.6.2.1`):
    ```text
CONTEXT PATH: 6 Uplink transport channels and control information > 6.2 Uplink shared channel > 6.2.1 Transport block CRC attachment
---
[6.2 Uplink shared channel]


Error detection is provided on each UL-SCH transport block through a Cyclic Redundancy Check (CRC).
The entire transport block is used to calculate the CRC parity bits. Denote the bits in a transport block delivered to layer 1 by, and the parity bits by, where  is the payload size and  is the number of parity bits. The lowest order information bit  is mapped to the most significant bit of the transport block as defined in Clause 6.1.1 of [TS38.321].
The parity bits are computed and attached to the UL-SCH transport block according to Clause 5.1, by setting  to 24 bits and using the generator polynomial  if ; and by setting  to 16 bits and using the generator polynomial  otherwise.
The bits after CRC attachment are denoted by , where .
    ```
  - **Chunk 2** `f836ea1f-171e-5743-a3e3-39c824344788` (`TS 38.212`, `Rel-17`, `cl.6.2.1`):
    ```text
CONTEXT PATH: 6 Uplink transport channels and control information > 6.2 Uplink shared channel > 6.2.1 Transport block CRC attachment
---
[6.2 Uplink shared channel]


Error detection is provided on each UL-SCH transport block through a Cyclic Redundancy Check (CRC). 
The entire transport block is used to calculate the CRC parity bits. Denote the bits in a transport block delivered to layer 1 by, and the parity bits by, where  is the payload size and  is the number of parity bits. The lowest order information bit  is mapped to the most significant bit of the transport block as defined in Clause 6.1.1 of [TS38.321].
The parity bits are computed and attached to the UL-SCH transport block according to Clause 5.1, by setting  to 24 bits and using the generator polynomial  if ; and by setting  to 16 bits and using the generator polynomial  otherwise.
The bits after CRC attachment are denoted by , where .
    ```
  - **Chunk 3** `2c35efe8-e734-5ad4-9aee-78d9e460bc4c` (`TS 38.212`, `Rel-17`, `cl.7.1.3`):
    ```text
CONTEXT PATH: 7 Downlink transport channels and control information > 7.1 Broadcast channel > 7.1.3 Transport block CRC attachment
---
Error detection is provided on BCH transport blocks through a Cyclic Redundancy Check (CRC). 
The entire transport block is used to calculate the CRC parity bits. The input bit sequence is denoted by , and the parity bits by, where  is the payload size and  is the number of parity bits. 
The parity bits are computed and attached to the BCH transport block according to Clause 5.1 by setting  to 24 bits and using the generator polynomial , resulting in the sequence, where . 
The bit sequence  is the input bit sequence  to the channel encoder, where  for  and .
    ```
  - **Chunk 4** `11c2f77b-d4e2-5cba-bb5e-cce4c92f9fe7` (`TS 38.212`, `Rel-17`, `cl.7.2.1`):
    ```text
CONTEXT PATH: 7 Downlink transport channels and control information > 7.2 Downlink shared channel and paging channel > 7.2.1 Transport block CRC attachment
---
[7.2 Downlink shared channel and paging channel]


Error detection is provided on each transport block through a Cyclic Redundancy Check (CRC). 
The entire transport block is used to calculate the CRC parity bits. Denote the bits in a transport block delivered to layer 1 by, and the parity bits by, where  is the payload size and  is the number of parity bits. The lowest order information bit  is mapped to the most significant bit of the transport block as defined in Clause 6.1.1 of [TS38.321].
The parity bits are computed and attached to the DL-SCH transport block according to Clause 5.1, by setting  to 24 bits and using the generator polynomial  if ; and by setting  to 16 bits and using the generator polynomial  otherwise.
The bits after CRC attachment are denoted by , where .
    ```
  - **Chunk 5** `9620f215-239c-546b-83e9-2d15ac7f97ac` (`TS 38.212`, `Rel-18`, `cl.7.2.1`):
    ```text
CONTEXT PATH: 7 Downlink transport channels and control information > 7.2 Downlink shared channel and paging channel > 7.2.1 Transport block CRC attachment
---
[7.2 Downlink shared channel and paging channel]


Error detection is provided on each transport block through a Cyclic Redundancy Check (CRC).
The entire transport block is used to calculate the CRC parity bits. Denote the bits in a transport block delivered to layer 1 by, and the parity bits by, where  is the payload size and  is the number of parity bits. The lowest order information bit  is mapped to the most significant bit of the transport block as defined in Clause 6.1.1 of [TS38.321].
The parity bits are computed and attached to the DL-SCH transport block according to Clause 5.1, by setting  to 24 bits and using the generator polynomial  if ; and by setting  to 16 bits and using the generator polynomial  otherwise.
The bits after CRC attachment are denoted by , where .
    ```

---

## `FTST-016` — `TS 38.213` (`conditional_requirement` | expected `answer`)
- **Question:** In 3GPP TS 38.213 Release 17, what HARQ-ACK feedback can PSFCH carry in response to PSSCH reception, and what happens in a resource pool when sl-PSFCH-Period is zero?
- **Gold Expected Answer:** In response to a PSSCH reception, PSFCH HARQ-ACK information includes ACK or NACK, or only NACK. If sl-PSFCH-Period is zero for a resource pool, PSFCH transmissions from the UE in that resource pool are disabled.
- **Gold Claims:**
  - `FTST-016_C1` (entailed): In response to a PSSCH reception, PSFCH HARQ-ACK information includes ACK or NACK, or only NACK.
  - `FTST-016_C2` (entailed): If sl-PSFCH-Period is zero for a resource pool, PSFCH transmissions from the UE in that resource pool are disabled.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.213 Release 17, in response to PSSCH reception, the HARQ-ACK feedback carried by PSFCH can include ACK or NACK, or only NACK [7c6b76d1-e981-5d26-8e02-8888f5b82128]. Furthermore, when sl-PSFCH-Period is zero, PSFCH transmissions from the UE in the resource pool are disabled [7c6b76d1-e981-5d26-8e02-8888f5b82128].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=['7c6b76d1-e981-5d26-8e02-8888f5b82128']`): In 3GPP TS 38.213 Release 17, in response to PSSCH reception, the HARQ-ACK feedback carried by PSFCH can include ACK or NACK, or only NACK.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['7c6b76d1-e981-5d26-8e02-8888f5b82128']`): Furthermore, when sl-PSFCH-Period is zero, PSFCH transmissions from the UE in the resource pool are disabled.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `00a1a8f0-b1d4-5190-ab09-e98e564690fe` (`TS 38.213`, `Rel-17`, `cl.16.5`):
    ```text
CONTEXT PATH: 16 UE procedures for sidelink > 16.5 UE procedure for reporting HARQ-ACK on uplink
---
For a PSSCH transmission by a UE that is scheduled by a DCI format, or for a SL configured grant Type 2 PSSCH transmission activated by a DCI format, the DCI format indicates to the UE that a PUCCH resource is not provided when a value of the PUCCH resource indicator field is zero and a value of PSFCH-to-HARQ feedback timing indicator field, if present, is zero. For a SL configured grant Type 2 PSSCH transmission without a corresponding PDCCH, the DCI format activating the SL configured grant Type 2 indicates to the UE that a PUCCH resource is not provided when a value of the PUCCH resource indicator field is zero and a value of PSFCH-to-HARQ feedback timing indicator field, if present, is zero. For a SL configured grant Type 1 PSSCH transmission, a PUCCH resource can be provided by sl-N1PUCCH-AN and sl-PSFCH-ToPUCCH-CG-Type1. For transmission of HARQ-ACK information corresponding only to a SL configured grant Type 2 PSSCH transmission, including the PSSCH transmission(s) associated with the corresponding activation DCI format 3_0, a UE can be provided a PUCCH resource by sl-N1PUCCH-AN-Type2. If a PUCCH resource is not provided, the UE does not transmit a PUCCH with generated HARQ-ACK information from PSFCH reception occasions.
    ```
  - **Chunk 2** `7c6b76d1-e981-5d26-8e02-8888f5b82128` (`TS 38.213`, `Rel-17`, `cl.16.3.0`):
    ```text
CONTEXT PATH: 16 UE procedures for sidelink > 16.3 UE procedure for reporting and obtaining control information in PSFCH > 16.3.0 UE procedure for transmitting PSFCH with control information
---
[16.3 UE procedure for reporting and obtaining control information in PSFCH]
Control information provided by a PSFCH transmission includes HARQ-ACK information or conflict information.

A UE can be indicated by an SCI format scheduling a PSSCH reception to transmit a PSFCH with HARQ-ACK information in response to the PSSCH reception. The UE provides HARQ-ACK information that includes ACK or NACK, or only NACK.
A UE can be provided, by sl-PSFCH-Period, a number of slots in a resource pool for a period of PSFCH transmission occasion resources. If the number is zero, PSFCH transmissions from the UE in the resource pool are disabled.
A UE can be enabled, by sl-InterUE-CoordinationScheme2, to transmit a PSFCH with conflict information in a resource pool. The UE can determine, based on an indication by a SCI format 1-A, a set of resources that includes one or more slots and resource blocks that are reserved for PSSCH transmission. If the UE determines a conflict for a reserved resource for PSSCH transmission, the UE provides conflict information in a PSFCH.
A UE expects that a slot  ) has a PSFCH transmission occasion resource if , where  is defined in [6, TS 38.214], and  is a number of slots that belong to the resource pool within 10240 msec according to [6, TS 38.214], and  is provided by sl-PSFCH-Period.
A UE may be indicated by higher layers to not transmit a PSFCH that includes HARQ-ACK information in response to a PSSCH reception [11, TS 38.321].
    ```
  - **Chunk 3** `b363ddac-7035-5397-8253-03643c65e33d` (`TS 38.213`, `Rel-18`, `cl.16.3.0`):
    ```text
CONTEXT PATH: 16 UE procedures for sidelink > 16.3 UE procedure for reporting and obtaining control information in PSFCH > 16.3.0 UE procedure for transmitting PSFCH with control information
---
[16.3 UE procedure for reporting and obtaining control information in PSFCH]
Control information provided by a PSFCH transmission includes HARQ-ACK information or conflict information.

A UE can be indicated by an SCI format scheduling a PSSCH reception to transmit a PSFCH with HARQ-ACK information in response to the PSSCH reception. The UE provides HARQ-ACK information that includes ACK or NACK, or only NACK.
A UE can be provided, by sl-PSFCH-Period, a number of slots in a resource pool for a period of PSFCH transmission occasion resources. If the number is zero, PSFCH transmissions from the UE in the resource pool are disabled.
A UE can be enabled, by sl-InterUE-CoordinationScheme2, to transmit a PSFCH with conflict information in a resource pool. The UE can determine, based on an indication by a SCI format 1-A, a set of resources that includes one or more slots and resource blocks that are reserved for PSSCH transmission. If the UE determines a conflict for a reserved resource for PSSCH transmission, the UE provides conflict information in a PSFCH.
A UE expects that a slot  ) has a PSFCH transmission occasion resource if , where  is defined in [6, TS 38.214],  is a number of slots that belong to the resource pool within 10240 msec according to [6, TS 38.214], and  is provided by sl-PSFCH-Period.
A UE may be indicated by higher layers to not transmit a PSFCH that includes HARQ-ACK information in response to a PSSCH reception [11, TS 38.321].
    ```
  - **Chunk 4** `cb1ac5b2-0f4b-53c5-a779-492cd4558830` (`TS 38.213`, `Rel-17`, `cl.16.3.0`):
    ```text
CONTEXT PATH: 16 UE procedures for sidelink > 16.3 UE procedure for reporting and obtaining control information in PSFCH > 16.3.0 UE procedure for transmitting PSFCH with control information
---
A UE determines a number of PSFCH resources available for multiplexing HARQ-ACK or conflict information in a PSFCH transmission as  where  is a number of cyclic shift pairs for the resource pool provided by sl-NumMuxCS-Pair and, based on an indication by sl-PSFCH-CandidateResourceType,
-	if sl-PSFCH-CandidateResourceType is configured as startSubCH,  and the  PRBs are associated with the starting sub-channel of the corresponding PSSCH
-	if sl-PSFCH-CandidateResourceType is configured as allocSubCH,  and the  PRBs are associated with the  sub-channels of the corresponding PSSCH
-	for conflict information, the corresponding PSSCH is determined based on sl-PSFCH-Occasion
The PSFCH resources are first indexed according to an ascending order of the PRB index, from the  PRBs, and then according to an ascending order of the cyclic shift pair index from the  cyclic shift pairs.
A UE determines an index of a PSFCH resource for a PSFCH transmission with HARQ-ACK information in response to a PSSCH reception or with conflict information corresponding to a reserved resource as  where  is a physical layer source ID provided by SCI format 2-A/2-B/2-C [5, TS 38.212] scheduling the PSSCH reception, or by SCI format 2-A/2-B/2-C with corresponding SCI format 1-A reserving the resource from another UE to be provided with the conflict information. For HARQ-ACK information,  is the identity of the UE receiving the PSSCH as indicated by higher layers if the UE detects a SCI format 2-A with Cast type indicator field value of "01"; otherwise,  is zero. For conflict information,  is zero.
    ```
  - **Chunk 5** `8e55ab3b-16c8-5772-858f-647c531f3fae` (`TS 38.213`, `Rel-18`, `cl.16.3.0`):
    ```text
CONTEXT PATH: 16 UE procedures for sidelink > 16.3 UE procedure for reporting and obtaining control information in PSFCH > 16.3.0 UE procedure for transmitting PSFCH with control information
---
When sl-TransmissionStructureForPSFCH is provided, the PSFCH resources are first indexed according to an ascending order of the interlace or PRB subset index, second according to an ascending order of the RB-set index, and then according to an ascending order of the cyclic shift pair index from the  cyclic shift pairs. When sl-TransmissionStructureForPSFCH is not provided, the PSFCH resources are first indexed according to an ascending order of the PRB index, from the  PRBs, and then according to an ascending order of the cyclic shift pair index from the  cyclic shift pairs. The UE applies CP extension to the first symbol of a PSFCH and within the first symbol before the first symbol of the PSFCH according to an index [4, TS 38.211] provided by sl-CPE-StartingPositionPSFCH.
A UE determines an index of a PSFCH resource for a PSFCH transmission with HARQ-ACK information in response to a PSSCH reception or with conflict information corresponding to a reserved resource as  where  is a physical layer source ID provided by SCI format 2-A/2-B/2-C [5, TS 38.212] scheduling the PSSCH reception, or by SCI format 2-A/2-B/2-C with corresponding SCI format 1-A reserving the resource from another UE to be provided with the conflict information. For HARQ-ACK information,  is the identity of the UE receiving the PSSCH as indicated by higher layers if the UE detects a SCI format 2-A with Cast type indicator field value of "01"; otherwise,  is zero. For conflict information,  is zero.
    ```

---

## `FTST-017` — `TS 38.214` (`direct_factual` | expected `answer`)
- **Question:** In 3GPP TS 38.214 Release 17, for downlink type 1 resource allocation scheduled by DCI format 4_0 or 4_1 with CRC scrambled by G-RNTI, G-CS-RNTI or MCCH-RNTI, what starting reference and length does the RIV represent?
- **Gold Expected Answer:** For downlink type 1 allocation scheduled by DCI format 4_0 or 4_1 with CRC scrambled by G-RNTI, G-CS-RNTI or MCCH-RNTI, the RIV corresponds to a starting resource block relative to the lowest RB of the CFR. For downlink type 1 allocation scheduled by DCI format 4_0 or 4_1 with CRC scrambled by G-RNTI, G-CS-RNTI or MCCH-RNTI, the RIV represents a length in virtually contiguously allocated resource blocks.
- **Gold Claims:**
  - `FTST-017_C1` (entailed): For downlink type 1 allocation scheduled by DCI format 4_0 or 4_1 with CRC scrambled by G-RNTI, G-CS-RNTI or MCCH-RNTI, the RIV corresponds to a starting resource block relative to the lowest RB of the CFR.
  - `FTST-017_C2` (entailed): For downlink type 1 allocation scheduled by DCI format 4_0 or 4_1 with CRC scrambled by G-RNTI, G-CS-RNTI or MCCH-RNTI, the RIV represents a length in virtually contiguously allocated resource blocks.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.214 Release 17, for downlink type 1 resource allocation scheduled by DCI format 4_0 or 4_1 with CRC scrambled by G-RNTI, G-CS-RNTI or MCCH-RNTI, a downlink type 1 resource block assignment field consists of a RIV corresponding to a starting resource block in reference to the lowest RB of the CFR and a length in terms of virtually contiguously allocated resource blocks LRBs [b2c11911-5411-541d-bd24-0ab35cbb2b79].
- **Extracted Claims (`legacy_v2`, count=`1`):**
  - **`C1`** (`cits=['b2c11911-5411-541d-bd24-0ab35cbb2b79']`): In 3GPP TS 38.214 Release 17, for downlink type 1 resource allocation scheduled by DCI format 4_0 or 4_1 with CRC scrambled by G-RNTI, G-CS-RNTI or MCCH-RNTI, a downlink type 1 resource block assignment field consists of a RIV corresponding to a starting resource block in reference to the lowest RB of the CFR and a length in terms of virtually contiguously allocated resource blocks LRBs.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `86458773-7c22-5dda-ac1a-6d4da6fed79c` (`TS 38.214`, `Rel-18`, `cl.5.1.2.2.2`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.2 Resource allocation > 5.1.2.2 Resource allocation in frequency domain > 5.1.2.2.2 Downlink resource allocation type 1
---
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
    ```
  - **Chunk 2** `c80e2156-18a1-5649-8e49-236f5c649acd` (`TS 38.214`, `Rel-17`, `cl.5.1.2.2.2`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.2 Resource allocation > 5.1.2.2 Resource allocation in frequency domain > 5.1.2.2.2 Downlink resource allocation type 1
---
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
    ```
  - **Chunk 3** `24fbddf2-ec16-57c1-9ec8-afbe904dcf64` (`TS 38.214`, `Rel-18`, `cl.5.1.2.2.2`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.2 Resource allocation > 5.1.2.2 Resource allocation in frequency domain > 5.1.2.2.2 Downlink resource allocation type 1
---
When the scheduling grant is received with DCI format 1_2 or 1_3, a downlink type 1 resource allocation field consists of a resource indication value (RIV) corresponding to a starting resource block group RBGstart=0, 1, …, NRBG-1 and a length in terms of virtually contiguously allocated resource block groups LRBGs=1, …, NRBG, where the resource block groups are defined as in 5.1.2.2.1 with P defined by resourceAllocationType1GranularityDCI-1-2 for DCI format 1_2 and resourceAllocationType1GranularityDCI-1-3 for DCI format 1_3 if the UE is configured with higher layer parameter resourceAllocationType1GranularityDCI-1-2 or resourceAllocationType1GranularityDCI-1-3, and P=1 otherwise. The resource indication value is defined by
if  then
else
where 1 and shall not exceed .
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

## `FTST-018` — `TS 38.321` (`conditional_requirement` | expected `answer`)
- **Question:** In 3GPP TS 38.321 Release 17, under what conditions shall the MAC entity increment PREAMBLE_POWER_RAMPING_COUNTER for a Random Access Preamble, and by how much?
- **Gold Expected Answer:** For each Random Access Preamble, the MAC entity shall increment PREAMBLE_POWER_RAMPING_COUNTER by 1 if PREAMBLE_TRANSMISSION_COUNTER exceeds one, no suspension notification has been received from lower layers, no LBT failure indication was received for the last Random Access Preamble transmission, and the selected SSB or CSI-RS has not changed since that transmission.
- **Gold Claims:**
  - `FTST-018_C1` (entailed): For each Random Access Preamble, the MAC entity shall increment PREAMBLE_POWER_RAMPING_COUNTER by 1 if PREAMBLE_TRANSMISSION_COUNTER exceeds one, no suspension notification has been received from lower layers, no LBT failure indication was received for the last Random Access Preamble transmission, and the selected SSB or CSI-RS has not changed since that transmission.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.321 Release 17, the MAC entity shall increment PREAMBLE_POWER_RAMPING_COUNTER by 1 for each Random Access Preamble if all of the following conditions are met: PREAMBLE_TRANSMISSION_COUNTER is greater than one; the notification of suspending power ramping counter has not been received from lower layers; LBT failure indication was not received from lower layers for the last Random Access Preamble transmission; and SSB or CSI-RS selected is not changed from the selection in the last Random Access Preamble transmission [77f6af50-80a7-5273-9154-eee4cda50982].
- **Extracted Claims (`legacy_v2`, count=`4`):**
  - **`C1`** (`cits=['77f6af50-80a7-5273-9154-eee4cda50982']`): In 3GPP TS 38.321 Release 17, the MAC entity shall increment PREAMBLE_POWER_RAMPING_COUNTER by 1 for each Random Access Preamble if all of the following conditions are met: PREAMBLE_TRANSMISSION_COUNTER is greater than one.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['77f6af50-80a7-5273-9154-eee4cda50982']`): In 3GPP TS 38.321 Release 17, the notification of suspending power ramping counter has not been received from lower layers.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C3`** (`cits=['77f6af50-80a7-5273-9154-eee4cda50982']`): In 3GPP TS 38.321 Release 17, LBT failure indication was not received from lower layers for the last Random Access Preamble transmission.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C4`** (`cits=['77f6af50-80a7-5273-9154-eee4cda50982']`): In 3GPP TS 38.321 Release 17, and SSB or CSI-RS selected is not changed from the selection in the last Random Access Preamble transmission.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `619b2597-ad6d-5609-86bb-f0da49a47bc9` (`TS 38.321`, `Rel-18`, `cl.5.1.3`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.1 Random Access procedure > 5.1.3 Random Access Preamble transmission
---
The MAC entity shall, for each Random Access Preamble:
1>	if PREAMBLE_TRANSMISSION_COUNTER is greater than one; and
1>	if the notification of suspending power ramping counter has not been received from lower layers; and
1>	if LBT failure indication was not received from lower layers for the last Random Access Preamble transmission; and
1>	if SSB or CSI-RS selected is not changed from the selection in the last Random Access Preamble transmission; and
1>	if the Random Access procedure is not initiated by the PDCCH order for an LTM candidate cell:
2>	increment PREAMBLE_POWER_RAMPING_COUNTER by 1.
1>	if the Random Access procedure is initiated by the PDCCH order for an LTM candidate cell as preamble re-transmission; and
1>	if the PDCCH order indicates the same LTM candidate cell and the same SSB as the last Random Access Preamble transmission:
2>	increment PREAMBLE_POWER_RAMPING_COUNTER by 1.
1>	select the value of DELTA_PREAMBLE according to clause 7.3;
1>	set PREAMBLE_RECEIVED_TARGET_POWER to preambleReceivedTargetPower + DELTA_PREAMBLE + (PREAMBLE_POWER_RAMPING_COUNTER – 1) × PREAMBLE_POWER_RAMPING_STEP + POWER_OFFSET_2STEP_RA;
1>	except for contention-free Random Access Preamble for beam failure recovery request and contention-free Random Access Preamble triggered by a PDCCH order for an LTM candidate cell, compute the RA-RNTI associated with the PRACH occasion in which the Random Access Preamble is transmitted;
    ```
  - **Chunk 2** `dbdd5bcd-357b-5257-9cf4-e0246901c21f` (`TS 38.321`, `Rel-18`, `cl.5.1.3`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.1 Random Access procedure > 5.1.3 Random Access Preamble transmission
---
where s_id is the index of the first OFDM symbol of the PRACH occasion (0 ≤ s_id < 14), t_id is the index of the first slot of the PRACH occasion in a system frame (0 ≤ t_id < 80), where the subcarrier spacing to determine t_id is based on the value of μ specified in clause 5.3.2 in TS 38.211 [8] for μ = {0, 1, 2, 3}, and for μ = {5, 6}, t_id is the index of the 120 kHz slot in a system frame that contains the PRACH occasion (0 ≤ t_id < 80), f_id is the index of the PRACH occasion in the frequency domain (0 ≤ f_id < 8), and ul_carrier_id is the UL carrier used for Random Access Preamble transmission (0 for NUL carrier, and 1 for SUL carrier).
5.1.3a	MSGA transmission
The MAC entity shall, for each MSGA:
1>	if PREAMBLE_TRANSMISSION_COUNTER is greater than one; and
1>	if the notification of suspending power ramping counter has not been received from lower layers; and
1>	if LBT failure indication was not received from lower layers for the last MSGA Random Access Preamble transmission; and
1>	if SSB selected is not changed from the selection in the last Random Access Preamble transmission:
2>	increment PREAMBLE_POWER_RAMPING_COUNTER by 1.
1>	select the value of DELTA_PREAMBLE according to clause 7.3;
1>	set PREAMBLE_RECEIVED_TARGET_POWER to msgA-PreambleReceivedTargetPower + DELTA_PREAMBLE + (PREAMBLE_POWER_RAMPING_COUNTER – 1) × PREAMBLE_POWER_RAMPING_STEP;
1>	if this is the first MSGA transmission within this Random Access procedure:
2>	if the transmission is not being made for the CCCH logical channel:
    ```
  - **Chunk 3** `77f6af50-80a7-5273-9154-eee4cda50982` (`TS 38.321`, `Rel-17`, `cl.5.1.3`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.1 Random Access procedure > 5.1.3 Random Access Preamble transmission
---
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
    ```
  - **Chunk 4** `bb929605-600a-5d3d-8db4-42a1a69cf28e` (`TS 38.321`, `Rel-17`, `cl.5.1.3`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.1 Random Access procedure > 5.1.3 Random Access Preamble transmission
---
1>	if SSB selected is not changed from the selection in the last Random Access Preamble transmission:
2>	increment PREAMBLE_POWER_RAMPING_COUNTER by 1.
1>	select the value of DELTA_PREAMBLE according to clause 7.3;
1>	set PREAMBLE_RECEIVED_TARGET_POWER to msgA-PreambleReceivedTargetPower + DELTA_PREAMBLE + (PREAMBLE_POWER_RAMPING_COUNTER – 1) × PREAMBLE_POWER_RAMPING_STEP;
1>	if this is the first MSGA transmission within this Random Access procedure:
2>	if the transmission is not being made for the CCCH logical channel:
3>	indicate to the Multiplexing and assembly entity to include a C-RNTI MAC CE in the subsequent uplink transmission.
2>	if the Random Access procedure was initiated for SpCell beam failure recovery and spCell-BFR-CBRA with value true is configured:
3>	if there is at least one Serving Cell of this MAC entity configured with two BFD-RS sets:
4>	indicate to the Multiplexing and assembly entity to include an Enhanced BFR MAC CE or a Truncated Enhanced BFR MAC CE in the subsequent uplink transmission.
3>	else:
4>	indicate to the Multiplexing and assembly entity to include a BFR MAC CE or a Truncated BFR MAC CE in the subsequent uplink transmission.
2>	else if the Random Access procedure was initiated for beam failure recovery of both BFD-RS sets of SpCell:
3>	indicate to the Multiplexing and assembly entity to include an Enhanced BFR MAC CE or a Truncated Enhanced BFR MAC CE in the subsequent uplink transmission.
    ```
  - **Chunk 5** `e0375f45-36cf-58c5-86cc-17980667611a` (`TS 38.321`, `Rel-18`, `cl.5.1.3`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.1 Random Access procedure > 5.1.3 Random Access Preamble transmission
---
1>	instruct the physical layer to transmit the MSGA using the selected PRACH occasion and the associated PUSCH resource of MSGA (if the selected preamble and PRACH occasion is mapped to a valid PUSCH occasion), using the corresponding RA-RNTI, MSGB-RNTI, PREAMBLE_INDEX, PREAMBLE_RECEIVED_TARGET_POWER, msgA-PreambleReceivedTargetPower, and the amount of power ramping applied to the latest MSGA preamble transmission (i.e. (PREAMBLE_POWER_RAMPING_COUNTER – 1) × PREAMBLE_POWER_RAMPING_STEP);
1>	if LBT failure indication is received from lower layers for the transmission of this MSGA Random Access Preamble:
2>	instruct the physical layer to cancel the transmission of the MSGA payload on the associated PUSCH resource;
2>	if lbt-FailureRecoveryConfig is configured:
3>	perform the Random Access Resource selection procedure for 2-step RA type (see clause 5.1.2a).
2>	else:
3>	increment PREAMBLE_TRANSMISSION_COUNTER by 1;
3>	if PREAMBLE_TRANSMISSION_COUNTER = preambleTransMax + 1:
4>	indicate a Random Access problem to upper layers;
4>	if this Random Access procedure was triggered for SI request:
5>	consider this Random Access procedure unsuccessfully completed.
3>	if the Random Access procedure is not completed:
4>	if msgA-TransMax is applied (see clause 5.1.1a) and PREAMBLE_TRANSMISSION_COUNTER = msgA-TransMax + 1:
5>	set the RA_TYPE to 4-stepRA;
5>	perform initialization of variables specific to Random Access type as specified in clause 5.1.1a;
5>	if the Msg3 buffer is empty:
6>	obtain the MAC PDU to transmit from the MSGA buffer and store it in the Msg3 buffer;
    ```

---

## `FTST-019` — `TS 38.322` (`normative_modality` | expected `answer`)
- **Question:** In 3GPP TS 38.322 Release 17, how shall the receiving AM RLC entity handle loss of AMD PDUs detected at lower layers?
- **Gold Expected Answer:** When receiving AMD PDUs, the receiving AM RLC entity shall detect losses at lower layers and request retransmissions to its peer AM RLC entity.
- **Gold Claims:**
  - `FTST-019_C1` (entailed): When receiving AMD PDUs, the receiving AM RLC entity shall detect losses at lower layers and request retransmissions to its peer AM RLC entity.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > According to 3GPP TS 38.322 Release 17, when the receiving side of an AM RLC entity receives AMD PDUs, it shall detect the loss of AMD PDUs at lower layers and request retransmissions to its peer AM RLC entity [998a3e28-24fb-5f57-ae10-44cac1322dcf].
- **Extracted Claims (`legacy_v2`, count=`1`):**
  - **`C1`** (`cits=['998a3e28-24fb-5f57-ae10-44cac1322dcf']`): According to 3GPP TS 38.322 Release 17, when the receiving side of an AM RLC entity receives AMD PDUs, it shall detect the loss of AMD PDUs at lower layers and request retransmissions to its peer AM RLC entity.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `2e155432-56e9-508c-9c18-7a796d556134` (`TS 38.322`, `Rel-18`, `cl.4.2.1.2.3`):
    ```text
CONTEXT PATH: 4 General > 4.2 RLC architecture > 4.2.1 RLC entities > 4.2.1.2 UM RLC entity > 4.2.1.2.3 Receiving UM RLC entity
---
When a receiving UM RLC entity receives UMD PDUs, it shall:
-	detect the loss of RLC SDU segments at lower layers;
-	reassemble RLC SDUs from the received UMD PDUs and deliver the RLC SDUs to upper layer as soon as they are available;
-	discard received UMD PDUs that cannot be re-assembled into an RLC SDU due to loss at lower layers of an UMD PDU which belonged to the particular RLC SDU.
    ```
  - **Chunk 2** `8b6988f9-342a-5ed3-bebe-36f298f3d921` (`TS 38.322`, `Rel-17`, `cl.4.2.1.2.3`):
    ```text
CONTEXT PATH: 4 General > 4.2 RLC architecture > 4.2.1 RLC entities > 4.2.1.2 UM RLC entity > 4.2.1.2.3 Receiving UM RLC entity
---
When a receiving UM RLC entity receives UMD PDUs, it shall:
-	detect the loss of RLC SDU segments at lower layers;
-	reassemble RLC SDUs from the received UMD PDUs and deliver the RLC SDUs to upper layer as soon as they are available;
-	discard received UMD PDUs that cannot be re-assembled into an RLC SDU due to loss at lower layers of an UMD PDU which belonged to the particular RLC SDU.
    ```
  - **Chunk 3** `460d2695-98f7-5c33-93fc-32e576aa7d6e` (`TS 38.322`, `Rel-18`, `cl.4.2.1.3.3`):
    ```text
CONTEXT PATH: 4 General > 4.2 RLC architecture > 4.2.1 RLC entities > 4.2.1.3 AM RLC entity > 4.2.1.3.3 Receiving side
---
When the receiving side of an AM RLC entity receives AMD PDUs, it shall:
-	detect whether or not the AMD PDUs have been received in duplication, and discard duplicated AMD PDUs;
-	detect the loss of AMD PDUs at lower layers and request retransmissions to its peer AM RLC entity;
-	reassemble RLC SDUs from the received AMD PDUs and deliver the RLC SDUs to upper layer as soon as they are available.
    ```
  - **Chunk 4** `998a3e28-24fb-5f57-ae10-44cac1322dcf` (`TS 38.322`, `Rel-17`, `cl.4.2.1.3.3`):
    ```text
CONTEXT PATH: 4 General > 4.2 RLC architecture > 4.2.1 RLC entities > 4.2.1.3 AM RLC entity > 4.2.1.3.3 Receiving side
---
When the receiving side of an AM RLC entity receives AMD PDUs, it shall:
-	detect whether or not the AMD PDUs have been received in duplication, and discard duplicated AMD PDUs;
-	detect the loss of AMD PDUs at lower layers and request retransmissions to its peer AM RLC entity;
-	reassemble RLC SDUs from the received AMD PDUs and deliver the RLC SDUs to upper layer as soon as they are available.
    ```
  - **Chunk 5** `fc6579c2-0a01-5869-b527-f43848ee9f9f` (`TS 38.322`, `Rel-18`, `cl.5.2.3.2.1`):
    ```text
CONTEXT PATH: 5 Procedures > 5.2 Data transfer procedures > 5.2.3 AM data transfer > 5.2.3.2 Receive operations > 5.2.3.2.1 General
---
[5.2.3.2 Receive operations]


The receiving side of an AM RLC entity shall maintain a receiving window according to the state variable RX_Next as follows:
-	a SN falls within the receiving window if RX_Next <= SN < RX_Next + AM_Window_Size;
-	a SN falls outside of the receiving window otherwise.
When receiving an AMD PDU from lower layer, the receiving side of an AM RLC entity shall:
-	either discard the received AMD PDU or place it in the reception buffer (see clause 5.2.3.2.2);
-	if the received AMD PDU was placed in the reception buffer:
-	update state variables, reassemble and deliver RLC SDUs to upper layer and start/stop t-Reassembly as needed (see clause 5.2.3.2.3).
When t-Reassembly expires, the receiving side of an AM RLC entity shall:
-	update state variables and start t-Reassembly as needed (see clause 5.2.3.2.4).
    ```

---

## `FTST-020` — `TS 38.323` (`conditional_requirement` | expected `answer`)
- **Question:** In 3GPP TS 38.323 Release 17, during upper-layer-requested PDCP re-establishment, for which bearer types shall the transmitting entity reset TX_NEXT, and for which bearer types shall it discard all stored PDCP SDUs and PDUs?
- **Gold Expected Answer:** Upon upper-layer-requested PDCP re-establishment, the transmitting PDCP entity shall set TX_NEXT to the initial value for SRBs and UM DRBs. Upon upper-layer-requested PDCP re-establishment, the transmitting PDCP entity shall discard all stored PDCP SDUs and PDCP PDUs for SRBs.
- **Gold Claims:**
  - `FTST-020_C1` (entailed): Upon upper-layer-requested PDCP re-establishment, the transmitting PDCP entity shall set TX_NEXT to the initial value for SRBs and UM DRBs.
  - `FTST-020_C2` (entailed): Upon upper-layer-requested PDCP re-establishment, the transmitting PDCP entity shall discard all stored PDCP SDUs and PDCP PDUs for SRBs.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.323 Release 17, during upper-layer-requested PDCP entity re-establishment, the transmitting PDCP entity shall reset TX_NEXT to the initial value for SRBs and UM DRBs [574a8b7d-d4a1-5f9a-899b-db97134228af]. Furthermore, the transmitting PDCP entity shall discard all stored PDCP SDUs and PDCP PDUs for SRBs [574a8b7d-d4a1-5f9a-899b-db97134228af].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=['574a8b7d-d4a1-5f9a-899b-db97134228af']`): In 3GPP TS 38.323 Release 17, during upper-layer-requested PDCP entity re-establishment, the transmitting PDCP entity shall reset TX_NEXT to the initial value for SRBs and UM DRBs.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['574a8b7d-d4a1-5f9a-899b-db97134228af']`): Furthermore, the transmitting PDCP entity shall discard all stored PDCP SDUs and PDCP PDUs for SRBs.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `034cf221-4078-5eb3-8ee2-9f9cc26f980e` (`TS 38.323`, `Rel-18`, `cl.5.3`):
    ```text
CONTEXT PATH: 5 Procedures > 5.3 SDU discard
---
When the successful delivery of a PDCP SDU is confirmed by PDCP status report, the transmitting PDCP entity shall discard the PDCP SDU along with the corresponding PDCP Data PDU.
When the discardTimer or discardTimerForLowImportance expires for a PDCP SDU, the transmitting PDCP entity shall:
-	if pdu-SetDiscard is configured:
-	discard all PDCP SDUs belonging to the PDU Set to which the PDCP SDU belongs along with the corresponding PDCP Data PDUs;
NOTE 1:	PDCP SDUs subsequently received from upper layers are also discarded if they belong to the PDU Set.
-	else:
-	discard the PDCP SDU along with the corresponding PDCP Data PDU.
If the corresponding PDCP Data PDU has already been submitted to lower layers, the discard is indicated to lower layers.
For SRBs, when upper layers request a PDCP SDU discard, the PDCP entity shall discard all stored PDCP SDUs and PDCP PDUs.
NOTE 2:	Discarding a PDCP SDU already associated with a PDCP SN causes a SN gap in the transmitted PDCP Data PDUs, which increases PDCP reordering delay in the receiving PDCP entity. It is up to UE implementation how to minimize SN gap after SDU discard.
    ```
  - **Chunk 2** `2ab95ff7-1103-53a6-a5df-2e7928b8b1ef` (`TS 38.323`, `Rel-17`, `cl.5.3`):
    ```text
CONTEXT PATH: 5 Procedures > 5.3 SDU discard
---
When the discardTimer expires for a PDCP SDU, or the successful delivery of a PDCP SDU is confirmed by PDCP status report, the transmitting PDCP entity shall discard the PDCP SDU along with the corresponding PDCP Data PDU. If the corresponding PDCP Data PDU has already been submitted to lower layers, the discard is indicated to lower layers.
For SRBs, when upper layers request a PDCP SDU discard, the PDCP entity shall discard all stored PDCP SDUs and PDCP PDUs.
NOTE:	Discarding a PDCP SDU already associated with a PDCP SN causes a SN gap in the transmitted PDCP Data PDUs, which increases PDCP reordering delay in the receiving PDCP entity. It is up to UE implementation how to minimize SN gap after SDU discard.
    ```
  - **Chunk 3** `574a8b7d-d4a1-5f9a-899b-db97134228af` (`TS 38.323`, `Rel-17`, `cl.5.1.2`):
    ```text
CONTEXT PATH: 5 Procedures > 5.1 PDCP entity handling > 5.1.2 PDCP entity re-establishment
---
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
    ```
  - **Chunk 4** `aa89330b-ed4c-5d61-b02d-989fdd4ad44c` (`TS 38.323`, `Rel-18`, `cl.5.1.2`):
    ```text
CONTEXT PATH: 5 Procedures > 5.1 PDCP entity handling > 5.1.2 PDCP entity re-establishment
---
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
    ```
  - **Chunk 5** `6da25d17-e425-5ec6-b933-06df6a095f23` (`TS 38.323`, `Rel-17`, `cl.5.1.3`):
    ```text
CONTEXT PATH: 5 Procedures > 5.1 PDCP entity handling > 5.1.3 PDCP entity release
---
When upper layers request a PDCP entity release for a radio bearer for Uu or PC5 interface, the UE shall:
-	discard all stored PDCP SDUs and PDCP PDUs in the transmitting PDCP entity;
-	for UM DRBs, AM DRBs, UM MRBs and AM MRBs, deliver the PDCP SDUs stored in the receiving PDCP entity to upper layers in ascending order of associated COUNT values after performing header decompression, if not decompressed before;
-	release the PDCP entity for the radio bearer.
NOTE:	For NR sidelink communication for groupcast and broadcast or for sidelink SRB4, the receiving PDCP entity release for an SLRB is up to UE implementation.
    ```

---

## `FTST-021` — `TS 38.331` (`conditional_requirement` | expected `answer`)
- **Question:** In 3GPP TS 38.331 Release 17, what shall the source node include in AS-Config transferred within HandoverPreparationInformation, and which fields may be omitted when the source MN has not received the latest configuration from the source SN?
- **Gold Expected Answer:** For AS-Config transferred within HandoverPreparationInformation, the source node shall include all fields necessary to reflect the current UE AS configuration, subject to the specified omissions. For AS-Config transferred within HandoverPreparationInformation, sourceSCG-NR-Config, sourceSCG-EUTRA-Config and sourceRB-SN-Config can be omitted if the source MN did not receive the latest configuration from the source SN.
- **Gold Claims:**
  - `FTST-021_C1` (entailed): For AS-Config transferred within HandoverPreparationInformation, the source node shall include all fields necessary to reflect the current UE AS configuration, subject to the specified omissions.
  - `FTST-021_C2` (entailed): For AS-Config transferred within HandoverPreparationInformation, sourceSCG-NR-Config, sourceSCG-EUTRA-Config and sourceRB-SN-Config can be omitted if the source MN did not receive the latest configuration from the source SN.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > According to 3GPP TS 38.331 Release 17, for the AS-Config transferred within HandoverPreparationInformation, the source node shall include all fields necessary to reflect the current AS configuration of the UE [2d573105-47a1-51c0-8b09-5ae77ce9bddb]. The fields that may be omitted in case the source MN has not received the latest configuration from the source SN are sourceSCG-NR-Config, sourceSCG-EUTRA-Config, and sourceRB-SN-Config [2d573105-47a1-51c0-8b09-5ae77ce9bddb].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=['2d573105-47a1-51c0-8b09-5ae77ce9bddb']`): According to 3GPP TS 38.331 Release 17, for the AS-Config transferred within HandoverPreparationInformation, the source node shall include all fields necessary to reflect the current AS configuration of the UE.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['2d573105-47a1-51c0-8b09-5ae77ce9bddb']`): The fields that may be omitted in case the source MN has not received the latest configuration from the source SN are sourceSCG-NR-Config, sourceSCG-EUTRA-Config, and sourceRB-SN-Config.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `19eaff5a-a95c-5672-82ac-2a7bb84e40ef` (`TS 38.331`, `Rel-18`, `cl.11.2.2`):
    ```text
CONTEXT PATH: 11 Radio information related interactions between network nodes > 11.2 Inter-node RRC messages > 11.2.2 Message definitions
---
Direction: source gNB/source RAN to target gNB or CU to DU.
HandoverPreparationInformation message
-- ASN1START
-- TAG-HANDOVER-PREPARATION-INFORMATION-START
HandoverPreparationInformation ::=      SEQUENCE {
criticalExtensions                      CHOICE {
c1                                      CHOICE{
handoverPreparationInformation          HandoverPreparationInformation-IEs,
spare3 NULL, spare2 NULL, spare1 NULL
},
criticalExtensionsFuture            SEQUENCE {}
}
}
HandoverPreparationInformation-IEs ::=  SEQUENCE {
ue-CapabilityRAT-List                   UE-CapabilityRAT-ContainerList,
sourceConfig                            AS-Config                                       OPTIONAL, -- Cond HO
rrm-Config                              RRM-Config                                      OPTIONAL,
as-Context                              AS-Context                                      OPTIONAL,
nonCriticalExtension                    SEQUENCE {}                                     OPTIONAL
}
AS-Config ::=                           SEQUENCE {
rrcReconfiguration                      OCTET STRING (CONTAINING RRCReconfiguration),
...,
[[
sourceRB-SN-Config                      OCTET STRING (CONTAINING RadioBearerConfig)     OPTIONAL,
sourceSCG-NR-Config                     OCTET STRING (CONTAINING RRCReconfiguration)    OPTIONAL,
sourceSCG-EUTRA-Config                  OCTET STRING                                    OPTIONAL
]],
[[
sourceSCG-Configured                    ENUMERATED {true}                               OPTIONAL
]],
[[
    ```
  - **Chunk 2** `5e257678-cf7c-5980-bd45-62e8061d1fac` (`TS 38.331`, `Rel-18`, `cl.11.2.3`):
    ```text
CONTEXT PATH: 11 Radio information related interactions between network nodes > 11.2 Inter-node RRC messages > 11.2.3 Mandatory information in inter-node RRC messages
---
For the AS-Config transferred within the HandoverPreparationInformation:
-	The source node shall include all fields necessary to reflect the current AS configuration of the UE, except for the fields sourceSCG-NR-Config, sourceSCG-EUTRA-Config and sourceRB-SN-Config, which can be omitted in case the source MN did not receive the latest configuration from the source SN. For RRCReconfiguration included in the field rrcReconfiguration, ReconfigurationWithSync is included with only the mandatory subfields (e.g. newUE-Identity and t304) and ServingCellConfigCommon;
-	Need codes or conditions specified for subfields according to IEs defined in clause 6 do not apply. I.e. some fields shall be included regardless of the "Need" or "Cond" e.g. discardTimer;
-	Based on the received AS configuration, the target node can indicate the delta (difference) to the current AS configuration (as included in HandoverCommand) to the UE. The fields newUE-Identity and t304 included in ReconfigurationWithSync are not used for delta configuration purpose.
The candidateCellInfoListSN(-EUTRA) in CG-Config and the candidateCellInfoListMN(-EUTRA)/candidateCellInfoListSN(-EUTRA) in CG-ConfigInfo need not be included in procedures that do not involve a change of node.
For fields scg-CellGroupConfig, scg-CellGroupConfigEUTRA and scg-RB-Config in CG-Config (sent upon SN initiated SN change or other conditions as specified in field descriptions) and fields mcg-RB-Config, scg-RB-Config and sourceConfigSCG in CG-ConfigInfo (sent upon change of SN):
    ```
  - **Chunk 3** `2d573105-47a1-51c0-8b09-5ae77ce9bddb` (`TS 38.331`, `Rel-17`, `cl.11.2.3`):
    ```text
CONTEXT PATH: 11 Radio information related interactions between network nodes > 11.2 Inter-node RRC messages > 11.2.3 Mandatory information in inter-node RRC messages
---
For the AS-Config transferred within the HandoverPreparationInformation:
-	The source node shall include all fields necessary to reflect the current AS configuration of the UE, except for the fields sourceSCG-NR-Config, sourceSCG-EUTRA-Config and sourceRB-SN-Config, which can be omitted in case the source MN did not receive the latest configuration from the source SN. For RRCReconfiguration included in the field rrcReconfiguration, ReconfigurationWithSync is included with only the mandatory subfields (e.g. newUE-Identity and t304) and ServingCellConfigCommon;
-	Need codes or conditions specified for subfields according to IEs defined in clause 6 do not apply. I.e. some fields shall be included regardless of the "Need" or "Cond" e.g. discardTimer;
-	Based on the received AS configuration, the target node can indicate the delta (difference) to the current AS configuration (as included in HandoverCommand)to the UE. The fields newUE-Identity and t304 included in ReconfigurationWithSync are not used for delta configuration purpose.
The candidateCellInfoListSN(-EUTRA) in CG-Config and the candidateCellInfoListMN(-EUTRA)/candidateCellInfoListSN(-EUTRA) in CG-ConfigInfo need not be included in procedures that do not involve a change of node.
For fields scg-CellGroupConfig, scg-CellGroupConfigEUTRA and scg-RB-Config in CG-Config (sent upon SN initiated SN change or other conditions as specified in field descriptions) and fields mcg-RB-Config, scg-RB-Config and sourceConfigSCG in CG-ConfigInfo (sent upon change of SN):
    ```
  - **Chunk 4** `181d56f4-f4ec-5d38-9348-3ddb93e95653` (`TS 38.331`, `Rel-18`, `cl.11.2.3`):
    ```text
CONTEXT PATH: 11 Radio information related interactions between network nodes > 11.2 Inter-node RRC messages > 11.2.3 Mandatory information in inter-node RRC messages
---
-	The source node shall include all fields necessary to reflect the current AS configuration of the UE, unless stated otherwise in the field description. For RRCReconfiguration included in the field scg-CellGroupConfig in CG-Config, ReconfigurationWithSync is included with only the mandatory subfields (e.g. newUE-Identity and t304) and ServingCellConfigCommon;
-	Need codes or conditions specified for subfields according to IEs defined in clause 6 do not apply;
-	Based on the received AS configuration, the target node can indicate the delta (difference) as compared to the current AS configuration to the UE. The fields newUE-Identity and t304 in ReconfigurationWithSync are always included by the target node, i.e. they are not used for delta configuration purpose to UE.
For fields in CG-Config and CG-ConfigInfo listed below, absence of the field means that the receiver maintains the values informed via the previous message. Note that every time there is a change in the configuration covered by a listed field, the MN or SN shall include the field and it shall provide the full configuration provided by that field unless stated otherwise. Otherwise, if there is no change, the field can be omitted:
-	configRestrictInfo;
-	gapPurpose;
-	measGapConfig (for which delta signaling applies);
-	measGapConfigFR2 (for which delta signaling applies);
-	measResultCellListSFTD;
-	measResultSFTD-EUTRA;
-	sftdFrequencyList-EUTRA;
-	sftdFrequencyList-NR;
-	ue-CapabilityInfo;
-	servFrequenciesMN-NR;
-	musim-GapConfigInfo-r18;
-	musim-CapRestrictionInfo-r18.
    ```
  - **Chunk 5** `cb35ba7e-487c-5f5d-8cfe-74274dbc2dd7` (`TS 38.331`, `Rel-17`, `cl.11.2.3`):
    ```text
CONTEXT PATH: 11 Radio information related interactions between network nodes > 11.2 Inter-node RRC messages > 11.2.3 Mandatory information in inter-node RRC messages
---
-	The source node shall include all fields necessary to reflect the current AS configuration of the UE, unless stated otherwise in the field description. For RRCReconfiguration included in the field scg-CellGroupConfig in CG-Config, ReconfigurationWithSync is included with only the mandatory subfields (e.g. newUE-Identity and t304) and ServingCellConfigCommon;
-	Need codes or conditions specified for subfields according to IEs defined in clause 6 do not apply;
-	Based on the received AS configuration, the target node can indicate the delta (difference) as compared to the current AS configuration to the UE. The fields newUE-Identity and t304 in ReconfigurationWithSync are always included by the target node, i.e. they are not used for delta configuration purpose to UE.
For fields in CG-Config and CG-ConfigInfo listed below, absence of the field means that the receiver maintains the values informed via the previous message. Note that every time there is a change in the configuration covered by a listed field, the MN or SN shall include the field and it shall provide the full configuration provided by that field unless stated otherwise. Otherwise, if there is no change, the field can be omitted:
-	configRestrictInfo;
-	gapPurpose;
-	measGapConfig (for which delta signaling applies);
-	measGapConfigFR2 (for which delta signaling applies);
-	measResultCellListSFTD;
-	measResultSFTD-EUTRA;
-	sftdFrequencyList-EUTRA;
-	sftdFrequencyList-NR;
-	ue-CapabilityInfo;
-	servFrequenciesMN-NR.
    ```

---

## `FTST-022` — `TS 38.211` (`numeric_parameter` | expected `answer`)
- **Question:** In 3GPP TS 38.211 Release 17, what minimum number of common resource blocks does the UE expect in an interlace contained within a bandwidth part?
- **Gold Expected Answer:** The UE expects no fewer than 10 common resource blocks in an interlace contained within a bandwidth part.
- **Gold Claims:**
  - `FTST-022_C1` (entailed): The UE expects no fewer than 10 common resource blocks in an interlace contained within a bandwidth part.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.211 Release 17, the UE expects that the number of common resource blocks in an interlace contained within a bandwidth part is no less than 10 [f923e102-2353-5973-839f-18b8165aa5fa].
- **Extracted Claims (`legacy_v2`, count=`1`):**
  - **`C1`** (`cits=['f923e102-2353-5973-839f-18b8165aa5fa']`): In 3GPP TS 38.211 Release 17, the UE expects that the number of common resource blocks in an interlace contained within a bandwidth part is no less than 10.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `18f9783c-1804-5041-ab4a-25589784ad07` (`TS 38.211`, `Rel-18`, `cl.4.4.5`):
    ```text
CONTEXT PATH: 4 Frame structure and physical resources > 4.4 Physical resources > 4.4.5 Bandwidth part
---
A bandwidth part is a subset of contiguous common resource blocks defined in clause 4.4.4.3 for a given numerology  in bandwidth part  on a given carrier. The starting position  and the number of resource blocks  in a bandwidth part shall fulfil  and , respectively. Configuration of a bandwidth part is described in clause 12 of [5, TS 38.213].
A UE can be configured with up to four bandwidth parts in the downlink with a single downlink bandwidth part being active at a given time. The UE is not expected to receive PDSCH, PDCCH, or CSI-RS (except for RRM) outside an active bandwidth part.
A UE can be configured with up to four bandwidth parts in the uplink with a single uplink bandwidth part being active at a given time. If a UE is configured with a supplementary uplink, the UE can in addition be configured with up to four bandwidth parts in the supplementary uplink with a single supplementary uplink bandwidth part being active at a given time. The UE shall not transmit PUSCH or PUCCH outside an active bandwidth part. For an active cell, the UE shall not transmit SRS configured by SRS-Resource outside an active bandwidth part.
Unless otherwise noted, the description in this specification applies to each of the bandwidth parts. When there is no risk of confusion, the index  may be dropped from , , , and .
    ```
  - **Chunk 2** `7b5bc4a1-39ce-5f0d-a2d3-049be4ada77f` (`TS 38.211`, `Rel-17`, `cl.4.4.5`):
    ```text
CONTEXT PATH: 4 Frame structure and physical resources > 4.4 Physical resources > 4.4.5 Bandwidth part
---
A bandwidth part is a subset of contiguous common resource blocks defined in clause 4.4.4.3 for a given numerology  in bandwidth part  on a given carrier. The starting position  and the number of resource blocks  in a bandwidth part shall fulfil  and , respectively. Configuration of a bandwidth part is described in clause 12 of [5, TS 38.213].
A UE can be configured with up to four bandwidth parts in the downlink with a single downlink bandwidth part being active at a given time. The UE is not expected to receive PDSCH, PDCCH, or CSI-RS (except for RRM) outside an active bandwidth part.
A UE can be configured with up to four bandwidth parts in the uplink with a single uplink bandwidth part being active at a given time. If a UE is configured with a supplementary uplink, the UE can in addition be configured with up to four bandwidth parts in the supplementary uplink with a single supplementary uplink bandwidth part being active at a given time. The UE shall not transmit PUSCH or PUCCH outside an active bandwidth part. For an active cell, the UE shall not transmit SRS outside an active bandwidth part.
Unless otherwise noted, the description in this specification applies to each of the bandwidth parts. When there is no risk of confusion, the index  may be dropped from , , , and .
    ```
  - **Chunk 3** `ef86fe7c-d541-5680-938d-276ba6118755` (`TS 38.211`, `Rel-18`, `cl.4.4.4.6`):
    ```text
CONTEXT PATH: 4 Frame structure and physical resources > 4.4 Physical resources > 4.4.4 Resource blocks > 4.4.4.6 Interlaced resource blocks
---
Multiple interlaces of resource blocks are defined where interlace  consists of common resource blocks , with  being the number of interlaces given by Table 4.4.4.6-1. The relation between the interlaced resource block  in bandwidth part  and interlace  and the common resource block  is given by
where  is the common resource block where bandwidth part starts relative to common resource block 0. When there is no risk for confusion the index  may be dropped.
The UE expects that the number of common resource blocks in an interlace contained within bandwidth part  is no less than 10.
Table 4.4.4.6-1: The number of resource block interlaces.
    ```
  - **Chunk 4** `f923e102-2353-5973-839f-18b8165aa5fa` (`TS 38.211`, `Rel-17`, `cl.4.4.4.6`):
    ```text
CONTEXT PATH: 4 Frame structure and physical resources > 4.4 Physical resources > 4.4.4 Resource blocks > 4.4.4.6 Interlaced resource blocks
---
Multiple interlaces of resource blocks are defined where interlace  consists of common resource blocks , with  being the number of interlaces given by Table 4.4.4.6-1. The relation between the interlaced resource block  in bandwidth part  and interlace  and the common resource block  is given by
where  is the common resource block where bandwidth part starts relative to common resource block 0. When there is no risk for confusion the index  may be dropped. 
The UE expects that the number of common resource blocks in an interlace contained within bandwidth part  is no less than 10.
Table 4.4.4.6-1: The number of resource block interlaces.
    ```
  - **Chunk 5** `d4c5f2bb-199a-52cf-94c9-33c77340abbf` (`TS 38.211`, `Rel-18`, `cl.7.4.3.1`):
    ```text
CONTEXT PATH: 7 Downlink > 7.4 Physical signals > 7.4.3 SS/PBCH block > 7.4.3.1 Time-frequency structure of an SS/PBCH block
---
-	same as the subcarrier spacing of the SS/PBCH block for operation without shared spectrum access in FR2-2 and for operation with shared spectrum channel access.
-	This common resource block overlaps with subcarrier 0 of the lowest-numbered resource block of the SS/PBCH block, or the SS/PBCH block after puncturing if applicable.
The UE may assume that SS/PBCH blocks transmitted with the same block index on the same center frequency location are quasi co-located with respect to Doppler spread, Doppler shift, average gain, average delay, delay spread, and, when applicable, spatial Rx parameters. The UE shall not assume quasi co-location for any other SS/PBCH block transmissions other than what is specified in [5, TS 38.213].
For cell search on a carrier with a channel bandwidth of 3 MHz, the UE is not expected to receive subcarriers 0 to 47 and 192 to 239 in any of the 4 OFDM symbols of the SS/PBCH block, where the remaining 12 resource blocks form the SS/PBCH block after puncturing.
Table 7.4.3.1-1: Resources within an SS/PBCH block for PSS, SSS, PBCH, and DM-RS for PBCH.
    ```

---

## `FTST-023` — `TS 38.212` (`numeric_parameter` | expected `answer`)
- **Question:** In 3GPP TS 38.212 Release 17, which two CRC parity-bit lengths are specified for the polar-coded UCI procedure in clause 6.3.1.2.1?
- **Gold Expected Answer:** The two CRC parity-bit lengths specified for the polar-coded UCI procedure in clause 6.3.1.2.1 are 6 bits and 11 bits.
- **Gold Claims:**
  - `FTST-023_C1` (entailed): The two CRC parity-bit lengths specified for the polar-coded UCI procedure in clause 6.3.1.2.1 are 6 bits and 11 bits.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.212 Release 17, clause 6.3.1.2.1 specifies two CRC parity-bit lengths for the polar-coded UCI procedure: 6 bits and 11 bits [43ef2ca9-bf0c-5efe-8025-57f896e5a383]. Specifically, 6 bits are used when $A \le 19$ [43ef2ca9-bf0c-5efe-8025-57f896e5a383], and 11 bits are used when $A > 19$ [43ef2ca9-bf0c-5efe-8025-57f896e5a383].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=['43ef2ca9-bf0c-5efe-8025-57f896e5a383']`): In 3GPP TS 38.212 Release 17, clause 6.3.1.2.1 specifies two CRC parity-bit lengths for the polar-coded UCI procedure: 6 bits and 11 bits.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['43ef2ca9-bf0c-5efe-8025-57f896e5a383']`): Specifically, 6 bits are used when $A \le 19$, and 11 bits are used when $A > 19$.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `43ef2ca9-bf0c-5efe-8025-57f896e5a383` (`TS 38.212`, `Rel-17`, `cl.6.3.1.2.1`):
    ```text
CONTEXT PATH: 6 Uplink transport channels and control information > 6.3 Uplink control information > 6.3.1 Uplink control information on PUCCH > 6.3.1.2 Code block segmentation and CRC attachment > 6.3.1.2.1 UCI encoded by Polar code
---
If the payload size , code block segmentation and CRC attachment is performed according to Clause 5.2.1. If ( and ) or if , ; otherwise , where  is the rate matching output sequence length as given in Clauses 6.3.1.4.1 and 6.3.1.4.3.
If , the parity bits  in Clause 5.2.1 are computed by setting  to 6 bits and using the generator polynomial  in Clause 5.1, resulting in the sequence  where  is the code block number and  is the number of bits for code block number . 
If , the parity bits  in Clause 5.2.1 are computed by setting  to 11 bits and using the generator polynomial  in Clause 5.1, resulting in the sequence  where  is the code block number and  is the number of bits for code block number .
    ```
  - **Chunk 2** `7787dcbd-dbd6-5d6a-ab77-9a5160d2a33b` (`TS 38.212`, `Rel-18`, `cl.6.3.1.2.1`):
    ```text
CONTEXT PATH: 6 Uplink transport channels and control information > 6.3 Uplink control information > 6.3.1 Uplink control information on PUCCH > 6.3.1.2 Code block segmentation and CRC attachment > 6.3.1.2.1 UCI encoded by Polar code
---
If the payload size , code block segmentation and CRC attachment is performed according to Clause 5.2.1. If ( and ) or if , ; otherwise , where  is the rate matching output sequence length as given in Clauses 6.3.1.4.1 and 6.3.1.4.3.
If , the parity bits  in Clause 5.2.1 are computed by setting  to 6 bits and using the generator polynomial  in Clause 5.1, resulting in the sequence  where  is the code block number and  is the number of bits for code block number .
If , the parity bits  in Clause 5.2.1 are computed by setting  to 11 bits and using the generator polynomial  in Clause 5.1, resulting in the sequence  where  is the code block number and  is the number of bits for code block number .
    ```
  - **Chunk 3** `5287663e-2ed6-5a23-9ad2-26df8dc60e3d` (`TS 38.212`, `Rel-17`, `cl.6.3.1.4.1`):
    ```text
CONTEXT PATH: 6 Uplink transport channels and control information > 6.3 Uplink control information > 6.3.1 Uplink control information on PUCCH > 6.3.1.4 Rate matching > 6.3.1.4.1 UCI encoded by Polar code
---
The input bit sequence to rate matching is  where  is the code block number, and  is the number of coded bits in code block number . 
 Table 6.3.1.4.1-1: Rate matching output sequence length 
Rate matching is performed according to Clause 5.4.1 by setting  and the rate matching output sequence length to , where  is the number of code blocks for UCI determined according to Clause 6.3.1.2.1 and the value of  is given by Table 6.3.1.4.1-1:
-	 is the number of bits for HARQ-ACK for transmission on the current PUCCH;
-	 is the number of bits for SR for transmission on the current PUCCH;
-	 is the number of bits for CSI part 1 for transmission on the current PUCCH;
-	 is the number of bits for CSI part 2 for transmission on the current PUCCH;
-	if ,  ; otherwise,  is the number of CRC bits determined according to clause 6.3.1.2.1, where  equals  for "CSI (CSI of two parts)", equals  for "HARQ-ACK, CSI (CSI of two parts)", and equals  for "HARQ-ACK, SR, CSI (CSI of two parts)" respectively in Table 6.3.1.4.1-1;;
-	 is the configured maximum PUCCH coding rate;
-	 is given by Table 6.3.1.4-1.
The output bit sequence after rate matching is denoted as  where  is the length of rate matching output sequence in code block number .
    ```
  - **Chunk 4** `6393129a-f726-5ccf-90d7-f377f94c264c` (`TS 38.212`, `Rel-17`, `cl.6.3.1.4.3`):
    ```text
CONTEXT PATH: 6 Uplink transport channels and control information > 6.3 Uplink control information > 6.3.1 Uplink control information on PUCCH > 6.3.1.4 Rate matching > 6.3.1.4.3 UCI with different priority indexes encoded by Polar code
---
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
  - **Chunk 5** `cc6a59e0-e994-5c41-a839-ee2e7779f231` (`TS 38.212`, `Rel-18`, `cl.6.3.1.4.3`):
    ```text
CONTEXT PATH: 6 Uplink transport channels and control information > 6.3 Uplink control information > 6.3.1 Uplink control information on PUCCH > 6.3.1.4 Rate matching > 6.3.1.4.3 UCI with different priority indexes encoded by Polar code
---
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

---

## `FTST-024` — `TS 38.213` (`conditional_requirement` | expected `answer`)
- **Question:** In 3GPP TS 38.213 Release 17, what initial and active downlink BWP bandwidth does a RedCap UE expect after (re)establishing a dedicated RRC connection?
- **Gold Expected Answer:** A RedCap UE expects the initial DL BWP and active DL BWP after (re)establishing a dedicated RRC connection to be no larger than the maximum DL bandwidth it supports.
- **Gold Claims:**
  - `FTST-024_C1` (entailed): A RedCap UE expects the initial DL BWP and active DL BWP after (re)establishing a dedicated RRC connection to be no larger than the maximum DL bandwidth it supports.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.213 Release 17, a RedCap UE expects the initial DL BWP and the active DL BWP after the UE (re)establishes a dedicated RRC connection to be smaller than or equal to the maximum DL bandwidth that the UE supports [05009dec-db24-5015-9c42-80fccc130a6c].
- **Extracted Claims (`legacy_v2`, count=`1`):**
  - **`C1`** (`cits=['05009dec-db24-5015-9c42-80fccc130a6c']`): In 3GPP TS 38.213 Release 17, a RedCap UE expects the initial DL BWP and the active DL BWP after the UE (re)establishes a dedicated RRC connection to be smaller than or equal to the maximum DL bandwidth that the UE supports.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `e18c731b-9028-54b3-ad19-742ac2647391` (`TS 38.213`, `Rel-18`, `cl.17.1`):
    ```text
CONTEXT PATH: 17 UE with reduced capabilities > 17.1 First procedures for RedCap UE
---
In this clause, the term 'UE' refers to a RedCap UE that indicates supportOfRedCap or supportOfERedCap.
A UE expects the initial DL BWP and the active DL BWP after the UE (re)establishes dedicated RRC connection to be smaller than or equal to the maximum DL bandwidth that the UE supports. A UE can be provided a DL BWP by initialDownlinkBWP-RedCap, and an UL BWP by initialUplinkBWP-RedCap. If initialUplinkBWP indicates an UL BWP that is larger than a maximum UL BWP that a UE supports, the UE expects to be provided an UL BWP by initialUplinkBWP-RedCap that is smaller than or equal to the maximum UL bandwidth that the UE supports.
If a UE is provided controlResourceSetZero and searchSpaceZero in PDCCH-ConfigSIB1 or PDCCH-ConfigCommon, the UE determines a CORESET for a search space set from controlResourcesetZero as described in clause 13 and for Tables 13-1 through 13-10, and determines corresponding PDCCH monitoring occasions as described in clause 13 and for Tables 13-11 through 13-15. If the active DL BWP is not the initial DL BWP, the UE determines PDCCH monitoring occasions for the search space set if the CORESET bandwidth is within the active DL BWP and the active DL BWP has same SCS configuration and same cyclic prefix
-	as the DL BWP by initialDownlinkBWP-RedCap if provided, and
-	as the DL BWP provided by initialDownlinkBWP if provided or as those for the PDCCH reception in the CORESET for Type0-PDCCH CSS set if initialDownlinkBWP is not provided.
    ```
  - **Chunk 2** `05009dec-db24-5015-9c42-80fccc130a6c` (`TS 38.213`, `Rel-17`, `cl.17.1`):
    ```text
CONTEXT PATH: 17 UE with reduced capabilities > 17.1 RedCap UE procedures
---
Procedures for a RedCap UE are same as described for a UE in all other clauses of this document unless stated otherwise. In this clause, the term 'UE' refers to a RedCap UE.
A UE expects the initial DL BWP and the active DL BWP after the UE (re)establishes dedicated RRC connection to be smaller than or equal to the maximum DL bandwidth that the UE supports. A UE can be provided a DL BWP by initialDownlinkBWP-RedCap, and an UL BWP by initialUplinkBWP-RedCap. If initialUplinkBWP indicates an UL BWP that is larger than a maximum UL BWP that a UE supports, the UE expects to be provided an UL BWP by initialUplinkBWP-RedCap that is smaller than or equal to the maximum UL bandwidth that the UE supports.
If a UE is provided controlResourceSetZero and searchSpaceZero in PDCCH-ConfigSIB1 or PDCCH-ConfigCommon, the UE determines a CORESET for a search space set from controlResourcesetZero as described in clause 13 and for Tables 13-1 through 13-10, and determines corresponding PDCCH monitoring occasions as described in clause 13 and for Tables 13-11 through 13-15. If the active DL BWP is not the initial DL BWP, the UE determines PDCCH monitoring occasions for the search space set if the CORESET bandwidth is within the active DL BWP and the active DL BWP has same SCS configuration and same cyclic prefix
-	as the DL BWP by initialDownlinkBWP-RedCap if provided, and
-	as the DL BWP provided by initialDownlinkBWP if provided or as those for the PDCCH reception in the CORESET for Type0-PDCCH CSS set if initialDownlinkBWP is not provided.
    ```
  - **Chunk 3** `adaf8b4b-e3ce-5d6d-ab03-3ec66d49f874` (`TS 38.213`, `Rel-18`, `cl.17.1`):
    ```text
CONTEXT PATH: 17 UE with reduced capabilities > 17.1 First procedures for RedCap UE
---
For unpaired spectrum operation, a RedCap UE does not expect to receive a configuration where the center frequency for an initial DL BWP in which the UE is configured to monitor Type1-PDCCH CSS set, or a CSS set provided by sdt-SearchSpace for PUSCH transmission in RRC_INACTIVE state as described in clause 19.1 or clause 19.2, is different than the center frequency for an initial UL BWP in which the RedCap UE may transmit Msg1/Msg3 or MsgA.
A UE can be provided by BWP-DownlinkDedicated a DL BWP, other than the initial DL BWP. A UE can be provided by BWP-UplinkDedicated an UL BWP, other than the initial UL BWP, that is smaller than or equal to the maximum UL bandwidth that the UE supports.
If a UE is provided an UL BWP by initialUplinkBWP-RedCap and is provided rach-ConfigCommon or msgA-ConfigCommon in BWP-UplinkCommon for the UL BWP, the UE uses corresponding parameters to perform the procedures in clauses 8.1, 8.1A, and 8.3; otherwise, the UE uses corresponding parameters from rach-ConfigCommon or msgA-ConfigCommon in BWP-UplinkCommon for the UL BWP provided by initialUplinkBWP.
    ```
  - **Chunk 4** `c83baab7-32df-5a1e-9856-eabcef051e12` (`TS 38.213`, `Rel-17`, `cl.17.1`):
    ```text
CONTEXT PATH: 17 UE with reduced capabilities > 17.1 RedCap UE procedures
---
For unpaired spectrum operation, a RedCap UE does not expect to receive a configuration where the center frequency for an initial DL BWP in which the UE is configured to monitor Type1-PDCCH CSS set, or a CSS set provided by sdt-SearchSpace for PUSCH transmission in RRC_INACTIVE state as described in clause 19.1 or clause 19.2, is different than the center frequency for an initial UL BWP in which the RedCap UE may transmit Msg1/Msg3 or MsgA.
A UE can be provided by BWP-DownlinkDedicated a DL BWP, other than the initial DL BWP. A UE can be provided by BWP-UplinkDedicated an UL BWP, other than the initial UL BWP, that is smaller than or equal to the maximum UL bandwidth that the UE supports.
If a UE is provided an UL BWP by initialUplinkBWP-RedCap and is provided rach-ConfigCommon or msgA-ConfigCommon in BWP-UplinkCommon for the UL BWP, the UE uses corresponding parameters to perform the procedures in clauses 8.1, 8.1A, and 8.3; otherwise, the UE uses corresponding parameters from rach-ConfigCommon or msgA-ConfigCommon in BWP-UplinkCommon for the UL BWP provided by initialUplinkBWP.
    ```
  - **Chunk 5** `4f8af823-6e98-5c1c-9f8f-9759cc43c1a0` (`TS 38.213`, `Rel-17`, `cl.17.1`):
    ```text
CONTEXT PATH: 17 UE with reduced capabilities > 17.1 RedCap UE procedures
---
If a UE is provided initialUplinkBWP-RedCap and does not have dedicated PUCCH resource configuration, the UE transmits PUCCH with HARQ-ACK information as described in clause 9.2.1 using a PUCCH resource set provided by pucch-ResourceCommonRedCap, except that frequency hopping for the PUCCH transmission is disabled if intra-SlotFH is present in PUCCH-ConfigCommon. If frequency hopping of the PUCCH transmission is disabled then, for the PUCCH transmission, the UE determines the initial cyclic shift index in the set of initial cyclic shift indexes as  and determines the PRB index as
-	, if intra-SlotFH = 'fromLowerEdge'
-	, otherwise
where  is provided by additionalPRBOffset, if provided; otherwise,
If a UE is not provided initialUplinkBWP-RedCap and does not have dedicated PUCCH resource configuration, the UE transmits PUCCH with HARQ-ACK information as described in clause 9.2.1 using a PUCCH resource set provided by pucch-ResourceCommonRedCap if pucch-ResourceCommonRedCap is present or by pucch-ResourceCommon if pucch-ResourceCommonRedCap is absent. For an initial DL BWP provided by initialDownlinkBWP-RedCap, if a UE in RRC_IDLE state or in RRC_INACTIVE state monitors PDCCH according to Type1-PDCCH CSS set and does not monitor PDCCH according to Type2-PDCCH CSS set, the UE does not expect the initial DL BWP to include SS/PBCH blocks and the CORESET with index 0.
    ```

---

## `FTST-025` — `TS 38.214` (`normative_modality` | expected `answer`)
- **Question:** In 3GPP TS 38.214 Release 17, when precoding granularity is determined as wideband for PDSCH, what scheduling and precoding assumptions does the UE make?
- **Gold Expected Answer:** For wideband precoding granularity, the UE is not expected to be scheduled with non-contiguous PRBs. For wideband precoding granularity, the UE may assume the same precoding is applied to the allocated resource associated with the same TCI state or the same QCL assumption.
- **Gold Claims:**
  - `FTST-025_C1` (entailed): For wideband precoding granularity, the UE is not expected to be scheduled with non-contiguous PRBs.
  - `FTST-025_C2` (entailed): For wideband precoding granularity, the UE may assume the same precoding is applied to the allocated resource associated with the same TCI state or the same QCL assumption.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > According to 3GPP TS 38.214 Release 17, when the precoding granularity is determined as wideband for PDSCH, the UE is not expected to be scheduled with non-contiguous PRBs [a13e651b-b1ff-5394-9ad9-2a1b56bb8c42]. Additionally, the UE may assume that the same precoding is applied to the allocated resource associated with a same TCI state or a same QCL assumption [a13e651b-b1ff-5394-9ad9-2a1b56bb8c42].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=['a13e651b-b1ff-5394-9ad9-2a1b56bb8c42']`): According to 3GPP TS 38.214 Release 17, when the precoding granularity is determined as wideband for PDSCH, the UE is not expected to be scheduled with non-contiguous PRBs.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['a13e651b-b1ff-5394-9ad9-2a1b56bb8c42']`): Additionally, the UE may assume that the same precoding is applied to the allocated resource associated with a same TCI state or a same QCL assumption.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `508aa4e4-bc78-50a2-b54c-39cd24fc6146` (`TS 38.214`, `Rel-18`, `cl.5.1.2.3`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.2 Resource allocation > 5.1.2.3 Physical resource block (PRB) bundling
---
The PRB bundling procedures for PDSCH scheduled by PDCCH with DCI format 1_1 described in this clause equally apply to PDSCH scheduled by PDCCH with DCI format 1_2, by applying the parameters of prb-BundlingTypeDCI-1-2 instead of prb-BundlingType as well as vrb-ToPRB-InterleaverDCI-1-2 instead of vrb-ToPRB-Interleaver. The PRB bundling procedures for PDSCH scheduled by PDCCH with DCI format 1_1 described in this clause equally apply to PDSCH scheduled by PDCCH with DCI format 1_3. The PRB bundling procedures for PDSCH scheduled by PDCCH with DCI format 1_1 described in this clause equally apply to PDSCH scheduled by PDCCH with DCI format 4_2, by applying the parameters of prb-BundlingType given by pdsch-ConfigMulticast as well as vrb-ToPRB-Interleaver given by pdsch-ConfigMulticast.
A UE may assume that precoding granularity is  consecutive resource blocks in the frequency domain.  can be equal to one of the values among {2, 4, wideband}.
If  is determined as "wideband", the UE is not expected to be scheduled with non-contiguous PRBs and the UE may assume that the same precoding is applied to the allocated resource associated with a same TCI state or a same QCL assumption.
If  is determined as one of the values among {2, 4}, Precoding Resource Block Group (PRGs) partitions the bandwidth part i with  consecutive PRBs. Actual number of consecutive PRBs in each PRG could be one or more.
    ```
  - **Chunk 2** `a13e651b-b1ff-5394-9ad9-2a1b56bb8c42` (`TS 38.214`, `Rel-17`, `cl.5.1.2.3`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.2 Resource allocation > 5.1.2.3 Physical resource block (PRB) bundling
---
The PRB bundling procedures for PDSCH scheduled by PDCCH with DCI format 1_1 described in this clause equally apply to PDSCH scheduled by PDCCH with DCI format 1_2, by applying the parameters of prb-BundlingTypeDCI-1-2 instead of prb-BundlingType as well as vrb-ToPRB-InterleaverDCI-1-2 instead of vrb-ToPRB-Interleaver. The PRB bundling procedures for PDSCH scheduled by PDCCH with DCI format 1_1 described in this clause equally apply to PDSCH scheduled by PDCCH with DCI format 4_2, by applying the parameters of prb-BundlingType given by pdsch-ConfigMulticast as well as vrb-ToPRB-Interleaver given by pdsch-ConfigMulticast.
A UE may assume that precoding granularity is  consecutive resource blocks in the frequency domain.  can be equal to one of the values among {2, 4, wideband}.
If  is determined as "wideband", the UE is not expected to be scheduled with non-contiguous PRBs and the UE may assume that the same precoding is applied to the allocated resource associated with a same TCI state or a same QCL assumption.
If  is determined as one of the values among {2, 4}, Precoding Resource Block Group (PRGs) partitions the bandwidth part i with  consecutive PRBs. Actual number of consecutive PRBs in each PRG could be one or more.
The first PRG size is given by  and the last PRG size given by  if , and the last PRG size is if . For PDSCH scheduled by PDCCH with DCI scrambled using G-RNTI or G-CS-RNTI,  is the starting PRB of the CFR and  is the CFR.
The UE may assume the same precoding is applied for any downlink contiguous allocation of PRBs in a PRG.
    ```
  - **Chunk 3** `b89c41ea-86f0-54a2-9c3d-59bdf66db875` (`TS 38.214`, `Rel-17`, `cl.5.2.1.4.2`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.2 UE procedure for reporting channel state information (CSI) > 5.2.1 Channel state information framework > 5.2.1.4 Reporting configurations > 5.2.1.4.2 Report Quantity Configurations
---
-	the UE shall report a PMI consisting of a single wideband indication ( in Clause 5.2.2.2.1) for the entire CSI reporting band. The CQI is calculated conditioned on the reported assuming PDSCH transmission with  precoders (corresponding to the same but different  in Clause 5.2.2.2.1), where the UE assumes that one precoder is randomly selected from the set of  precoders for each PRG on PDSCH, where the PRG size for CQI calculation is configured by the higher layer parameter pdsch-BundleSizeForCSI.
If the UE is configured with a CSI-ReportConfig with the higher layer parameter reportQuantity set to 'cri-RI-CQI',
-	if the UE is configured with higher layer parameter non-PMI-PortIndication contained in a CSI-ReportConfig, r ports are indicated in the order of layer ordering for rank r and each CSI-RS resource in the CSI resource setting is linked to the CSI-ReportConfig based on the order of the associated NZP-CSI-RS-ResourceId in the linked CSI resource setting for channel measurement given by higher layer parameter resourcesForChannelMeasurement. The configured higher layer parameter non-PMI-PortIndication contains a sequence  of port indices, where  are the CSI-RS port indices associated with rank ν and  where is the number of ports in the CSI-RS resource. The UE shall only report RI corresponding to the configured fields of PortIndexFor8Ranks.
    ```
  - **Chunk 4** `14cbb7a0-03e1-5c00-80e3-0d95cefda0a0` (`TS 38.214`, `Rel-18`, `cl.5.2.1.4.2`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.2 UE procedure for reporting channel state information (CSI) > 5.2.1 Channel state information framework > 5.2.1.4 Reporting configurations > 5.2.1.4.2 Report quantity configurations
---
-	the UE shall report a PMI consisting of a single wideband indication ( in Clause 5.2.2.2.1) for the entire CSI reporting band. The CQI is calculated conditioned on the reported assuming PDSCH transmission with  precoders (corresponding to the same but different  in Clause 5.2.2.2.1), where the UE assumes that one precoder is randomly selected from the set of  precoders for each PRG on PDSCH, where the PRG size for CQI calculation is configured by the higher layer parameter pdsch-BundleSizeForCSI.
If the UE is configured with a CSI-ReportConfig with the higher layer parameter reportQuantity set to 'cri-RI-CQI',
    ```
  - **Chunk 5** `0d0e09d6-14fb-57a1-8c6c-3b38223668fa` (`TS 38.214`, `Rel-18`, `cl.5.2.2.5.1`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.2 UE procedure for reporting channel state information (CSI) > 5.2.2 Channel state information > 5.2.2.5 CSI reference resource definition > 5.2.2.5.1 UE assumptions for CQI/PMI/RI calculation
---
-	PDSCH signals on antenna ports in the set  for  layers would result in signals equivalent to corresponding symbols transmitted on antenna ports  of the Group 1 CSI-RS resource in the Resource Pair indicated by the CRI, and PDSCH signals on antenna ports in the set  for  layers would result in signals equivalent to corresponding symbols transmitted on antenna ports  of the Group 2 CSI-RS resource in the Resource Pair indicated by the CRI, as given by
where ,  are the two precoding matrices corresponding to the two reported PMIs applicable to , as described in clause 5.2.1.4.2; and the indices  are associated to the two Resource Groups configured in the corresponding CSI-RS Resource Set for channel measurement; that the signals , , fully overlap in time and frequency, and that, for the calculation of RI, PMI and LI (if configured) of  layers, , the interference from the other  layers is derived from channel measurement and precoding matrix corresponding to the other  layers.
-	The UE shall assume that the corresponding PDSCH signals for  layers transmitted on the  antenna ports of the CSI-RS resource in Group  would have a ratio of EPRE to CSI-RS EPRE equal to the powerControlOffset of the respective CSI-RS resource, for .
5.2.2.5.1b	UE assumptions for CQI/PMI/RI calculation for CJT
    ```

---

## `FTST-026` — `TS 38.321` (`conditional_requirement` | expected `answer`)
- **Question:** In 3GPP TS 38.321 Release 17, after a contention-free Random Access Preamble for beam failure recovery is transmitted on a terrestrial network, when shall the MAC entity start ra-ResponseWindow and what PDCCH shall it monitor while the window runs?
- **Gold Expected Answer:** For a contention-free beam-failure-recovery Random Access Preamble transmitted on a terrestrial network, the MAC entity shall start ra-ResponseWindow configured in BeamFailureRecoveryConfig at the first PDCCH occasion specified by TS 38.213 from the end of preamble transmission, regardless of a possible measurement gap. After a contention-free beam-failure-recovery Random Access Preamble on a terrestrial network, the MAC entity shall monitor PDCCH in the SpCell search space indicated by recoverySearchSpaceId, identified by C-RNTI, while ra-ResponseWindow is running.
- **Gold Claims:**
  - `FTST-026_C1` (entailed): For a contention-free beam-failure-recovery Random Access Preamble transmitted on a terrestrial network, the MAC entity shall start ra-ResponseWindow configured in BeamFailureRecoveryConfig at the first PDCCH occasion specified by TS 38.213 from the end of preamble transmission, regardless of a possible measurement gap.
  - `FTST-026_C2` (entailed): After a contention-free beam-failure-recovery Random Access Preamble on a terrestrial network, the MAC entity shall monitor PDCCH in the SpCell search space indicated by recoverySearchSpaceId, identified by C-RNTI, while ra-ResponseWindow is running.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > According to 3GPP TS 38.321 Release 17, once the contention-free Random Access Preamble for beam failure recovery request is transmitted by the MAC entity and not transmitted on a non-terrestrial network (i.e., transmitted on a terrestrial network), the MAC entity shall start the ra-ResponseWindow configured in BeamFailureRecoveryConfig at the first PDCCH occasion as specified in TS 38.213 [6] from the end of the Random Access Preamble transmission [25582629-8ed6-5825-8d59-655b9f3306c6]. While ra-ResponseWindow is running, the MAC entity shall monitor for a PDCCH transmission on the search space indicated by recoverySearchSpaceId of the SpCell identified by the C-RNTI [25582629-8ed6-5825-8d59-655b9f3306c6].
- **Extracted Claims (`legacy_v2`, count=`3`):**
  - **`C1`** (`cits=['25582629-8ed6-5825-8d59-655b9f3306c6']`): According to 3GPP TS 38.321 Release 17, once the contention-free Random Access Preamble for beam failure recovery request is transmitted by the MAC entity.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['25582629-8ed6-5825-8d59-655b9f3306c6']`): not transmitted on a non-terrestrial network (i.e., transmitted on a terrestrial network), the MAC entity shall start the ra-ResponseWindow configured in BeamFailureRecoveryConfig at the first PDCCH occasion as specified in TS 38.213 [6] from the end of the Random Access Preamble transmission.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C3`** (`cits=['25582629-8ed6-5825-8d59-655b9f3306c6']`): While ra-ResponseWindow is running, the MAC entity shall monitor for a PDCCH transmission on the search space indicated by recoverySearchSpaceId of the SpCell identified by the C-RNTI.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `145de37f-0b85-51f2-b922-e119e8a10ba7` (`TS 38.321`, `Rel-18`, `cl.5.1.4`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.1 Random Access procedure > 5.1.4 Random Access Response reception
---
Once the Random Access Preamble is transmitted and regardless of the possible occurrence of a measurement gap, the MAC entity shall:
1>	if the contention-free Random Access Preamble for beam failure recovery request was transmitted by the MAC entity:
2>	if the contention-free Random Access Preamble for beam failure recovery request was transmitted on a non-terrestrial network:
3>	start the ra-ResponseWindow configured in BeamFailureRecoveryConfig at the PDCCH occasion as specified in TS 38.213 [6].
2>	else:
3>	start the ra-ResponseWindow configured in BeamFailureRecoveryConfig at the first PDCCH occasion as specified in TS 38.213 [6] from the end of the Random Access Preamble transmission.
2>	monitor for a PDCCH transmission on the search space indicated by recoverySearchSpaceId of the SpCell identified by the C-RNTI while ra-ResponseWindow is running.
1>	else:
2>	if the Random Access Preamble was transmitted on a non-terrestrial network:
3>	if the Random Access Preamble is transmitted with repetitions:
4>	start the ra-ResponseWindow configured in RACH-ConfigCommon at the PDCCH occasion from the end of all repetitions of the Random Access Preamble transmission as specified in TS 38.213 [6].
3>	else:
4>	start the ra-ResponseWindow configured in RACH-ConfigCommon at the PDCCH occasion as specified in TS 38.213 [6].
2>	else if the Random Access Preamble is transmitted with repetitions:
3>	start the ra-ResponseWindow configured in RACH-ConfigCommon at the first PDCCH occasion from the end of all repetitions of the Random Access Preamble transmission as specified in TS 38.213 [6].
    ```
  - **Chunk 2** `25582629-8ed6-5825-8d59-655b9f3306c6` (`TS 38.321`, `Rel-17`, `cl.5.1.4`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.1 Random Access procedure > 5.1.4 Random Access Response reception
---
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
    ```
  - **Chunk 3** `0df8419f-bf44-5723-9db7-c792ed49798c` (`TS 38.321`, `Rel-17`, `cl.5.1.4`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.1 Random Access procedure > 5.1.4 Random Access Response reception
---
2>	if the Random Access procedure is not completed:
3>	select a random backoff time according to a uniform distribution between 0 and the PREAMBLE_BACKOFF;
3>	if the criteria (as defined in clause 5.1.2) to select contention-free Random Access Resources is met during the backoff time:
4>	perform the Random Access Resource selection procedure (see clause 5.1.2).
3>	else if the Random Access procedure for an SCell is performed on uplink carrier where pusch-Config is not configured:
4>	delay the subsequent Random Access transmission until the Random Access Procedure is triggered by a PDCCH order with the same ra-PreambleIndex, ra-ssb-OccasionMaskIndex, and UL/SUL indicator TS 38.212 [9].
3>	else:
4>	perform the Random Access Resource selection procedure (see clause 5.1.2) after the backoff time.
The MAC entity may stop ra-ResponseWindow (and hence monitoring for Random Access Response(s)) after successful reception of a Random Access Response containing Random Access Preamble identifiers that matches the transmitted PREAMBLE_INDEX.
HARQ operation is not applicable to the Random Access Response reception.
5.1.4a	MSGB reception and contention resolution for 2-step RA type
Once the MSGA preamble is transmitted, regardless of the possible occurrence of a measurement gap, the MAC entity shall:
1>	start the msgB-ResponseWindow at the PDCCH occasion as specified in TS 38.213 [6], clause 8.2A;
1>	monitor the PDCCH of the SpCell for a Random Access Response identified by MSGB-RNTI while the msgB-ResponseWindow is running;
1>	if C-RNTI MAC CE was included in the MSGA:
    ```
  - **Chunk 4** `45742fc0-b80e-54d1-9c1d-a1e4cbcf29e8` (`TS 38.321`, `Rel-18`, `cl.5.1.4`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.1 Random Access procedure > 5.1.4 Random Access Response reception
---
Once the MSGA preamble is transmitted, regardless of the possible occurrence of a measurement gap, the MAC entity shall:
1>	start the msgB-ResponseWindow at the PDCCH occasion as specified in TS 38.213 [6], clause 8.2A;
1>	monitor the PDCCH of the SpCell for a Random Access Response identified by MSGB-RNTI while the msgB-ResponseWindow is running;
1>	if C-RNTI MAC CE was included in the MSGA:
2>	monitor the PDCCH of the SpCell for Random Access Response identified by the C-RNTI while the msgB-ResponseWindow is running.
1>	if notification of a reception of a PDCCH transmission of the SpCell is received from lower layers:
2>	if the C-RNTI MAC CE was included in MSGA:
3>	if the Random Access procedure was initiated for SpCell beam failure recovery or for beam failure recovery of both BFD-RS sets of SpCell (as specified in clause 5.17) and the PDCCH transmission is addressed to the C-RNTI; or
3>	if the Random Access procedure was initiated for SDT beam failure recovery (as specified in clause 5.27.1) and the PDCCH transmission is addressed to the C-RNTI:
4>	consider this Random Access Response reception successful;
4>	stop the msgB-ResponseWindow;
4>	consider this Random Access procedure successfully completed.
3>	else if the timeAlignmentTimer associated with at least one PTAG is running; or
3>	if CG-SDT procedure is ongoing and cg-SDT-TimeAlignmentTimer is running:
4>	if the PDCCH transmission is addressed to the C-RNTI and contains a UL grant for a new transmission:
5>	consider this Random Access Response reception successful;
5>	stop the msgB-ResponseWindow;
    ```
  - **Chunk 5** `2f07a21b-3f2f-56dc-b2ad-df458baffcf6` (`TS 38.321`, `Rel-18`, `cl.5.1.4`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.1 Random Access procedure > 5.1.4 Random Access Response reception
---
2>	else:
3>	start the ra-ResponseWindow configured in RACH-ConfigCommon at the first PDCCH occasion as specified in TS 38.213 [6] from the end of the Random Access Preamble transmission.
2>	monitor the PDCCH of the SpCell for Random Access Response(s) identified by the RA-RNTI while the ra-ResponseWindow is running.
1>	if notification of a reception of a PDCCH transmission on the search space indicated by recoverySearchSpaceId is received from lower layers on the Serving Cell where the preamble was transmitted; and
1>	if PDCCH transmission is addressed to the C-RNTI; and
1>	if the contention-free Random Access Preamble for beam failure recovery request was transmitted by the MAC entity:
2>	consider the Random Access procedure successfully completed.
1>	else if a valid (as specified in TS 38.213 [6]) downlink assignment has been received on the PDCCH for the RA-RNTI and the received TB is successfully decoded:
2>	if the Random Access Response contains a MAC subPDU with Backoff Indicator:
3>	set the PREAMBLE_BACKOFF to value of the BI field of the MAC subPDU using Table 7.2-1, multiplied with SCALING_FACTOR_BI.
2>	else:
3>	set the PREAMBLE_BACKOFF to 0 ms.
2>	if the Random Access Response contains a MAC subPDU with Random Access Preamble identifier corresponding to the transmitted PREAMBLE_INDEX (see clause 5.1.3):
3>	consider this Random Access Response reception successful.
2>	if the Random Access Response reception is considered successful:
3>	if the Random Access Response includes a MAC subPDU with RAPID only:
4>	consider this Random Access procedure successfully completed;
    ```

---

## `FTST-027` — `TS 38.322` (`conditional_requirement` | expected `answer`)
- **Question:** In 3GPP TS 38.322 Release 17, for NR sidelink groupcast or broadcast, when the first UMD PDU is received for a Source Layer 2 ID and Destination Layer 2 ID pair and an LCID without a corresponding receiving RLC entity, what shall the UE do?
- **Gold Expected Answer:** For NR sidelink groupcast or broadcast, if the first UMD PDU is received for a Source Layer 2 ID and Destination Layer 2 ID pair and LCID and no corresponding receiving RLC entity exists for the radio bearer, the UE shall establish a receiving RLC entity. For NR sidelink groupcast or broadcast, if the first UMD PDU is received for a Source Layer 2 ID and Destination Layer 2 ID pair and LCID and no corresponding receiving RLC entity exists for the radio bearer, the UE shall set the receiving RLC entity state variables to initial values. For NR sidelink groupcast or broadcast, if the first UMD PDU is received for a Source Layer 2 ID and Destination Layer 2 ID pair and LCID and no corresponding receiving RLC entity exists for the radio bearer, the UE shall follow clause 5.2 procedures.
- **Gold Claims:**
  - `FTST-027_C1` (entailed): For NR sidelink groupcast or broadcast, if the first UMD PDU is received for a Source Layer 2 ID and Destination Layer 2 ID pair and LCID and no corresponding receiving RLC entity exists for the radio bearer, the UE shall establish a receiving RLC entity.
  - `FTST-027_C2` (entailed): For NR sidelink groupcast or broadcast, if the first UMD PDU is received for a Source Layer 2 ID and Destination Layer 2 ID pair and LCID and no corresponding receiving RLC entity exists for the radio bearer, the UE shall set the receiving RLC entity state variables to initial values.
  - `FTST-027_C3` (entailed): For NR sidelink groupcast or broadcast, if the first UMD PDU is received for a Source Layer 2 ID and Destination Layer 2 ID pair and LCID and no corresponding receiving RLC entity exists for the radio bearer, the UE shall follow clause 5.2 procedures.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.322 Release 17, for NR sidelink groupcast and broadcast, when receiving the first UMD PDU from a Source Layer 2 ID and Destination Layer 2 ID pair for an LCID, and there is not yet a corresponding receiving RLC entity for a radio bearer, the UE shall:
- establish a receiving RLC entity [1b18cce7-f380-51ed-b6f0-3bb1f7eea190];
- set the state variables of the RLC entity to initial values [1b18cce7-f380-51ed-b6f0-3bb1f7eea190];
- follow the procedures in clause 5.2 [1b18cce7-f380-51ed-b6f0-3bb1f7eea190].
- **Extracted Claims (`legacy_v2`, count=`3`):**
  - **`C1`** (`cits=['1b18cce7-f380-51ed-b6f0-3bb1f7eea190']`): In 3GPP TS 38.322 Release 17, for NR sidelink groupcast and broadcast, when receiving the first UMD PDU from a Source Layer 2 ID and Destination Layer 2 ID pair for an LCID, and there is not yet a corresponding receiving RLC entity for a radio bearer, the UE shall: establish a receiving RLC entity.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['1b18cce7-f380-51ed-b6f0-3bb1f7eea190']`): In 3GPP TS 38.322 Release 17, for NR sidelink groupcast and broadcast, when receiving the first UMD PDU from a Source Layer 2 ID and Destination Layer 2 ID pair for an LCID, and there is not yet a corresponding receiving RLC entity for a radio bearer, the UE shall: set the state variables of the RLC entity to initial values.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C3`** (`cits=['1b18cce7-f380-51ed-b6f0-3bb1f7eea190']`): In 3GPP TS 38.322 Release 17, for NR sidelink groupcast and broadcast, when receiving the first UMD PDU from a Source Layer 2 ID and Destination Layer 2 ID pair for an LCID, and there is not yet a corresponding receiving RLC entity for a radio bearer, the UE shall: follow the procedures in clause 5.2.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `1b18cce7-f380-51ed-b6f0-3bb1f7eea190` (`TS 38.322`, `Rel-17`, `cl.5.1.1`):
    ```text
CONTEXT PATH: 5 Procedures > 5.1 RLC entity handling > 5.1.1 RLC entity establishment
---
[5.1 RLC entity handling]
[5 Procedures]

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
  - **Chunk 2** `d1dff005-5c00-553f-81d3-461fe56da2e6` (`TS 38.322`, `Rel-18`, `cl.5.1.1`):
    ```text
CONTEXT PATH: 5 Procedures > 5.1 RLC entity handling > 5.1.1 RLC entity establishment
---
[5.1 RLC entity handling]
[5 Procedures]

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
  - **Chunk 3** `f98631be-8cc3-5126-971c-feec74e70043` (`TS 38.322`, `Rel-18`, `cl.5.1.3`):
    ```text
CONTEXT PATH: 5 Procedures > 5.1 RLC entity handling > 5.1.3 RLC entity release
---
When upper layers request an RLC entity release, the UE shall:
-	discard all RLC SDUs, RLC SDU segments, and RLC PDUs, if any;
-	release the RLC entity.
NOTE:	For groupcast and broadcast of NR sidelink communication or for SL-SRB4, the receiving UM RLC entity release is up to UE implementation.
    ```
  - **Chunk 4** `644cfcb8-3341-5136-bc84-ae31172778aa` (`TS 38.322`, `Rel-17`, `cl.5.1.3`):
    ```text
CONTEXT PATH: 5 Procedures > 5.1 RLC entity handling > 5.1.3 RLC entity release
---
When upper layers request an RLC entity release, the UE shall:
-	discard all RLC SDUs, RLC SDU segments, and RLC PDUs, if any;
-	release the RLC entity.
NOTE:	For groupcast and broadcast of NR sidelink communication or for SL-SRB4, the receiving UM RLC entity release is up to UE implementation.
    ```
  - **Chunk 5** `62e73ef5-0807-555f-8d83-dec7860fff39` (`TS 38.322`, `Rel-17`, `cl.5.2.2.2.2`):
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

---

## `FTST-028` — `TS 38.323` (`conditional_requirement` | expected `answer`)
- **Question:** In 3GPP TS 38.323 Release 17, when upper layers request PDCP entity release for a Uu or PC5 radio bearer, what shall happen to stored data in the transmitting and receiving entities for UM DRBs, AM DRBs, UM MRBs and AM MRBs?
- **Gold Expected Answer:** Upon upper-layer-requested PDCP entity release for a Uu or PC5 radio bearer, the UE shall discard all stored PDCP SDUs and PDCP PDUs in the transmitting PDCP entity. Upon upper-layer-requested PDCP entity release for a Uu or PC5 radio bearer for UM DRBs, AM DRBs, UM MRBs or AM MRBs, the UE shall deliver stored receiving PDCP SDUs to upper layers in ascending COUNT order, performing header decompression if not already performed.
- **Gold Claims:**
  - `FTST-028_C1` (entailed): Upon upper-layer-requested PDCP entity release for a Uu or PC5 radio bearer, the UE shall discard all stored PDCP SDUs and PDCP PDUs in the transmitting PDCP entity.
  - `FTST-028_C2` (entailed): Upon upper-layer-requested PDCP entity release for a Uu or PC5 radio bearer for UM DRBs, AM DRBs, UM MRBs or AM MRBs, the UE shall deliver stored receiving PDCP SDUs to upper layers in ascending COUNT order, performing header decompression if not already performed.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.323 Release 17, when upper layers request a PDCP entity release for a radio bearer for Uu or PC5 interface, the UE shall discard all stored PDCP SDUs and PDCP PDUs in the transmitting PDCP entity [6da25d17-e425-5ec6-b933-06df6a095f23]. Furthermore, for UM DRBs, AM DRBs, UM MRBs and AM MRBs, the UE shall deliver the PDCP SDUs stored in the receiving PDCP entity to upper layers in ascending order of associated COUNT values after performing header decompression, if not decompressed before [6da25d17-e425-5ec6-b933-06df6a095f23].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=['6da25d17-e425-5ec6-b933-06df6a095f23']`): In 3GPP TS 38.323 Release 17, when upper layers request a PDCP entity release for a radio bearer for Uu or PC5 interface, the UE shall discard all stored PDCP SDUs and PDCP PDUs in the transmitting PDCP entity.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['6da25d17-e425-5ec6-b933-06df6a095f23']`): Furthermore, for UM DRBs, AM DRBs, UM MRBs and AM MRBs, the UE shall deliver the PDCP SDUs stored in the receiving PDCP entity to upper layers in ascending order of associated COUNT values after performing header decompression, if not decompressed before.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `2d78e6ed-0f08-5c7c-9c67-e43154c1de8e` (`TS 38.323`, `Rel-18`, `cl.5.1.2`):
    ```text
CONTEXT PATH: 5 Procedures > 5.1 PDCP entity handling > 5.1.2 PDCP entity re-establishment
---
-	process the PDCP Data PDUs that are received from lower layers due to the re-establishment of the lower layers, as specified in the clause 5.2.2.1;
-	for SRBs, discard all stored PDCP SDUs and PDCP PDUs;
-	for SRBs, UM DRBs and UM MRBs, if t-Reordering is running:
-	stop and reset t-Reordering;
-	for UM DRBs and UM MRBs, deliver all stored PDCP SDUs to the upper layers in ascending order of associated COUNT values after performing header decompression;
-	for AM DRBs and AM MRBs for Uu interface, perform header decompression using ROHC for all stored PDCP SDUs if drb-ContinueROHC is not configured in TS 38.331 [3];
-	for AM DRBs for PC5 interface, perform header decompression using ROHC for all stored PDCP IP SDUs;
-	for AM DRBs and AM MRBs for Uu interface, perform header decompression using EHC for all stored PDCP SDUs if drb-ContinueEHC-DL is not configured in TS 38.331 [3];
-	for UM DRBs, AM DRBs, UM MRBs and AM MRBs, reset the ROHC protocol for downlink and start with NC state in U-mode (as defined in RFC 3095 [8] and RFC 4815 [9]) if drb-ContinueROHC is not configured in TS 38.331 [3];
-	for UM DRBs, AM DRBs, UM MRBs and AM MRBs, reset the EHC protocol for downlink if drb-ContinueEHC-DL is not configured in TS 38.331 [3];
-	for SRBs and UM DRBs, set RX_NEXT and RX_DELIV to the initial value;
-	for UM MRBs and AM MRBs, set RX_NEXT and RX_DELIV to the initial value if initialRX-DELIV is configured in TS 38.331 [3];
-	apply the ciphering algorithm and key provided by upper layers during the PDCP entity re-establishment procedure;
    ```
  - **Chunk 2** `b7a83349-d10c-59ff-bf18-9b1594d098d5` (`TS 38.323`, `Rel-17`, `cl.5.1.2`):
    ```text
CONTEXT PATH: 5 Procedures > 5.1 PDCP entity handling > 5.1.2 PDCP entity re-establishment
---
-	process the PDCP Data PDUs that are received from lower layers due to the re-establishment of the lower layers, as specified in the clause 5.2.2.1;
-	for SRBs, discard all stored PDCP SDUs and PDCP PDUs;
-	for SRBs, UM DRBs and UM MRBs, if t-Reordering is running:
-	stop and reset t-Reordering;
-	for UM DRBs and UM MRBs, deliver all stored PDCP SDUs to the upper layers in ascending order of associated COUNT values after performing header decompression;
-	for AM DRBs and AM MRBs for Uu interface, perform header decompression using ROHC for all stored PDCP SDUs if drb-ContinueROHC is not configured in TS 38.331 [3];
-	for AM DRBs for PC5 interface, perform header decompression using ROHC for all stored PDCP IP SDUs;
-	for AM DRBs and AM MRBs for Uu interface, perform header decompression using EHC for all stored PDCP SDUs if drb-ContinueEHC-DL is not configured in TS 38.331 [3];
-	for UM DRBs, AM DRBs, UM MRBs and AM MRBs, reset the ROHC protocol for downlink and start with NC state in U-mode (as defined in RFC 3095 [8] and RFC 4815 [9]) if drb-ContinueROHC is not configured in TS 38.331 [3];
-	for UM DRBs, AM DRBs, UM MRBs and AM MRBs, reset the EHC protocol for downlink if drb-ContinueEHC-DL is not configured in TS 38.331 [3];
-	for SRBs and UM DRBs, set RX_NEXT and RX_DELIV to the initial value;
-	for UM MRBs and AM MRBs, set RX_NEXT and RX_DELIV to the initial value if initialRX-DELIV is configured in TS 38.331 [3];
-	apply the ciphering algorithm and key provided by upper layers during the PDCP entity re-establishment procedure;
    ```
  - **Chunk 3** `574a8b7d-d4a1-5f9a-899b-db97134228af` (`TS 38.323`, `Rel-17`, `cl.5.1.2`):
    ```text
CONTEXT PATH: 5 Procedures > 5.1 PDCP entity handling > 5.1.2 PDCP entity re-establishment
---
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
    ```
  - **Chunk 4** `c318b6e4-7299-5738-90f6-033396aa8faa` (`TS 38.323`, `Rel-18`, `cl.5.1.3`):
    ```text
CONTEXT PATH: 5 Procedures > 5.1 PDCP entity handling > 5.1.3 PDCP entity release
---
When upper layers request a PDCP entity release for a radio bearer for Uu or PC5 interface, the UE shall:
-	discard all stored PDCP SDUs and PDCP PDUs in the transmitting PDCP entity;
-	for UM DRBs, AM DRBs, UM MRBs and AM MRBs, deliver the PDCP SDUs stored in the receiving PDCP entity to upper layers in ascending order of associated COUNT values after performing header decompression, if not decompressed before;
-	release the PDCP entity for the radio bearer.
NOTE:	For NR sidelink communication for groupcast and broadcast or for sidelink SRB4, the receiving PDCP entity release for an SLRB is up to UE implementation.
    ```
  - **Chunk 5** `6da25d17-e425-5ec6-b933-06df6a095f23` (`TS 38.323`, `Rel-17`, `cl.5.1.3`):
    ```text
CONTEXT PATH: 5 Procedures > 5.1 PDCP entity handling > 5.1.3 PDCP entity release
---
When upper layers request a PDCP entity release for a radio bearer for Uu or PC5 interface, the UE shall:
-	discard all stored PDCP SDUs and PDCP PDUs in the transmitting PDCP entity;
-	for UM DRBs, AM DRBs, UM MRBs and AM MRBs, deliver the PDCP SDUs stored in the receiving PDCP entity to upper layers in ascending order of associated COUNT values after performing header decompression, if not decompressed before;
-	release the PDCP entity for the radio bearer.
NOTE:	For NR sidelink communication for groupcast and broadcast or for sidelink SRB4, the receiving PDCP entity release for an SLRB is up to UE implementation.
    ```

---

## `FTST-029` — `TS 38.331` (`numeric_parameter` | expected `answer`)
- **Question:** In 3GPP TS 38.331 Release 17, what maximum number of measurement frequencies is specified separately for MN and SN in the NR inter-node multiplicity constraints, and what maximum number of measurement identities is specified by maxMeasIdentitiesMN?
- **Gold Expected Answer:** The maxMeasFreqsMN constraint is 32 MN-configured measurement frequencies. The maxMeasFreqsSN constraint is 32 SN-configured measurement frequencies. The maxMeasIdentitiesMN constraint is 62 measurement identities that a UE can be configured with.
- **Gold Claims:**
  - `FTST-029_C1` (entailed): The maxMeasFreqsMN constraint is 32 MN-configured measurement frequencies.
  - `FTST-029_C2` (entailed): The maxMeasFreqsSN constraint is 32 SN-configured measurement frequencies.
  - `FTST-029_C3` (entailed): The maxMeasIdentitiesMN constraint is 62 measurement identities that a UE can be configured with.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.331 Release 17, the maximum number of measurement frequencies specified separately for MN and SN in the NR inter-node multiplicity constraints is 32 for MN-configured measurement frequencies (maxMeasFreqsMN) and 32 for SN-configured measurement frequencies (maxMeasFreqsSN) [7975b5e9-6019-5905-9c4f-0210ca665fbe]. The maximum number of measurement identities specified by maxMeasIdentitiesMN is 62 [7975b5e9-6019-5905-9c4f-0210ca665fbe].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=['7975b5e9-6019-5905-9c4f-0210ca665fbe']`): In 3GPP TS 38.331 Release 17, the maximum number of measurement frequencies specified separately for MN and SN in the NR inter-node multiplicity constraints is 32 for MN-configured measurement frequencies (maxMeasFreqsMN) and 32 for SN-configured measurement frequencies (maxMeasFreqsSN).
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['7975b5e9-6019-5905-9c4f-0210ca665fbe']`): The maximum number of measurement identities specified by maxMeasIdentitiesMN is 62.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `7975b5e9-6019-5905-9c4f-0210ca665fbe` (`TS 38.331`, `Rel-17`, `cl.11.4`):
    ```text
CONTEXT PATH: 11 Radio information related interactions between network nodes > 11.4 Inter-node RRC multiplicity and type constraint values
---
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
    ```
  - **Chunk 2** `1a2d8013-6977-5196-8966-b30230791aac` (`TS 38.331`, `Rel-18`, `cl.11.4`):
    ```text
CONTEXT PATH: 11 Radio information related interactions between network nodes > 11.4 Inter-node RRC multiplicity and type constraint values
---
–	Multiplicity and type constraints definitions
-- ASN1START
-- TAG-NR-MULTIPLICITY-AND-CONSTRAINTS-START
maxMeasFreqsMN              INTEGER ::= 32  -- Maximum number of MN-configured measurement frequencies
maxMeasFreqsSN              INTEGER ::= 32  -- Maximum number of SN-configured measurement frequencies
maxMeasIdentitiesMN         INTEGER ::= 62  -- Maximum number of measurement identities that a UE can be configured with
maxCellPrep                 INTEGER ::= 32  -- Maximum number of cells prepared for handover
maxNrofL1-MeasNoGap-r18           INTEGER ::= 8  -- Maximum number of frequencies layers for L1 measurements UE can measure without gaps
maxNrofL1-MeasWithGap-r18         INTEGER ::= 8  -- Maximum number of frequencies layers for L1 measurements UE can measure with gaps
maxNrofCellsL1-MeasNoGap-r18      INTEGER ::= 8  -- Maximum number of neighboring cells for L1 measurements UE can measure without gaps
maxNrofCellsL1-MeasWithGap-r18    INTEGER ::= 8  -- Maximum number of neighboring cells for L1 measurements UE can measure with gaps
maxNrofTotalCellsL1-MeasNoGap-r18 INTEGER ::= 24 -- Maximum total number of cell across all frequencies layers UE can measure
maxNrofSSBsL1-MeasNoGap-r18       INTEGER ::= 8  -- Maximum number of SSB resources for L1 measurements without gaps
maxNrofSSBsL1-MeasNoGapExt-r18    INTEGER ::= 24  -- Maximum number of SSB resources for L1 measurements without gaps
maxNrofSSBsL1-MeasWithGap-r18     INTEGER ::= 8  -- Maximum number of SSB resources for L1 measurements with gaps
    ```
  - **Chunk 3** `b96e6d7e-7f77-5a1e-b6fb-f0a80488f040` (`TS 38.331`, `Rel-18`, `cl.11.2.2`):
    ```text
CONTEXT PATH: 11 Radio information related interactions between network nodes > 11.2 Inter-node RRC messages > 11.2.2 Message definitions
---
measuredFrequenciesSN               SEQUENCE (SIZE (1..maxMeasFreqsSN)) OF NR-FreqInfo  OPTIONAL,
...
}
NR-FreqInfo ::=                     SEQUENCE {
measuredFrequency                   ARFCN-ValueNR                                       OPTIONAL,
...
}
ConfigRestrictModReqSCG ::=         SEQUENCE {
requestedBC-MRDC                    BandCombinationInfoSN                               OPTIONAL,
requestedP-MaxFR1                   P-Max                                               OPTIONAL,
...,
[[
requestedPDCCH-BlindDetectionSCG    INTEGER (1..15)                                     OPTIONAL,
requestedP-MaxEUTRA                 P-Max                                               OPTIONAL
]],
[[
requestedP-MaxFR2-r16               P-Max                                               OPTIONAL,
requestedMaxInterFreqMeasIdSCG-r16  INTEGER(1..maxMeasIdentitiesMN)                     OPTIONAL,
requestedMaxIntraFreqMeasIdSCG-r16  INTEGER(1..maxMeasIdentitiesMN)                     OPTIONAL,
requestedToffset-r16                T-Offset-r16                                        OPTIONAL
]],
[[
reservedResourceConfigNRDC-r17      ResourceConfigNRDC-r17                              OPTIONAL
]],
[[
aggregatedBandwidthSN-r17           AggregatedBandwidthSN-r17                           OPTIONAL
]],
[[
requestedMaxLTM-CandidateIdSCG-r18  INTEGER(0..maxNrofLTM-Configs-r18)                  OPTIONAL
]],
[[
requestedL1-MeasConfigNRDC-r18      L1-MeasConfigNRDC-r18                               OPTIONAL
]],
[[
    ```
  - **Chunk 4** `db7ada42-e642-58af-baf2-56eb3971e9a2` (`TS 38.331`, `Rel-17`, `cl.11.2.2`):
    ```text
CONTEXT PATH: 11 Radio information related interactions between network nodes > 11.2 Inter-node RRC messages > 11.2.2 Message definitions
---
maxIntraFreqMeasIdentitiesSCG     INTEGER(1..maxMeasIdentitiesMN)                                 OPTIONAL,
maxInterFreqMeasIdentitiesSCG     INTEGER(1..maxMeasIdentitiesMN)                                 OPTIONAL
]],
[[
p-maxNR-FR1-MCG-r16               P-Max                                                           OPTIONAL,
powerCoordination-FR2-r16         SEQUENCE {
p-maxNR-FR2-MCG-r16                P-Max                                                      OPTIONAL,
p-maxNR-FR2-SCG-r16                P-Max                                                      OPTIONAL,
p-maxUE-FR2-r16                    P-Max                                                      OPTIONAL
}                                                                                                 OPTIONAL,
nrdc-PC-mode-FR1-r16    ENUMERATED {semi-static-mode1, semi-static-mode2, dynamic}                OPTIONAL,
nrdc-PC-mode-FR2-r16    ENUMERATED {semi-static-mode1, semi-static-mode2, dynamic}                OPTIONAL,
maxMeasSRS-ResourceSCG-r16       INTEGER(0..maxNrofCLI-SRS-Resources-r16)                         OPTIONAL,
maxMeasCLI-ResourceSCG-r16       INTEGER(0..maxNrofCLI-RSSI-Resources-r16)                        OPTIONAL,
maxNumberEHC-ContextsSN-r16      INTEGER(0..65536)                                                OPTIONAL,
allowedReducedConfigForOverheating-r16      OverheatingAssistance                                 OPTIONAL,
maxToffset-r16                   T-Offset-r16                                                     OPTIONAL
]],
[[
    ```
  - **Chunk 5** `190492d9-8e26-5e20-b73e-ab294ef8c8a1` (`TS 38.331`, `Rel-17`, `cl.6.4`):
    ```text
CONTEXT PATH: 6 Protocol data units, formats and parameters (ASN.1) > 6.4 RRC multiplicity and type constraint values
---
maxFreqSL-EUTRA-r16                     INTEGER ::= 8       -- Maximum number of EUTRA anchor carrier frequency for NR sidelink communication
maxNrofSL-MeasId-r16                    INTEGER ::= 64      -- Maximum number of sidelink measurement identity (RSRP) per destination
maxNrofSL-ObjectId-r16                  INTEGER ::= 64      -- Maximum number of sidelink measurement objects (RSRP) per destination
maxNrofSL-ReportConfigId-r16            INTEGER ::= 64      -- Maximum number of sidelink measurement reporting configuration(RSRP) per destination
maxNrofSL-PoolToMeasureNR-r16           INTEGER ::= 8       -- Maximum number of resource pool for NR sidelink measurement to measure for
-- each measurement object (for CBR)
maxFreqSL-NR-r16                        INTEGER ::= 8       -- Maximum number of NR anchor carrier frequency for NR sidelink communication
maxNrofSL-QFIs-r16                      INTEGER ::= 2048    -- Maximum number of QoS flow for NR sidelink communication per UE
maxNrofSL-QFIsPerDest-r16               INTEGER ::= 64      -- Maximum number of QoS flow per destination for NR sidelink communication
maxNrofObjectId                         INTEGER ::= 64      -- Maximum number of measurement objects
maxNrofPageRec                          INTEGER ::= 32      -- Maximum number of page records
maxNrofPCI-Ranges                       INTEGER ::= 8       -- Maximum number of PCI ranges
maxPLMN                                 INTEGER ::= 12      -- Maximum number of PLMNs broadcast and reported by UE at establishment
    ```

---

## `FTST-030` — `TS 38.211` (`direct_factual` | expected `answer`)
- **Question:** In 3GPP TS 38.211 Release 17, which physical channel is excluded from the time-continuous OFDM signal definition in clause 5.3.1?
- **Gold Expected Answer:** The time-continuous OFDM signal definition in clause 5.3.1 applies to physical channels or signals except PRACH.
- **Gold Claims:**
  - `FTST-030_C1` (entailed): The time-continuous OFDM signal definition in clause 5.3.1 applies to physical channels or signals except PRACH.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.211 Release 17, clause 5.3.1 defines the time-continuous OFDM baseband signal for any physical channel or signal except PRACH [3a32e586-3055-57e2-a3ac-dd315fa5a775].
- **Extracted Claims (`legacy_v2`, count=`1`):**
  - **`C1`** (`cits=['3a32e586-3055-57e2-a3ac-dd315fa5a775']`): In 3GPP TS 38.211 Release 17, clause 5.3.1 defines the time-continuous OFDM baseband signal for any physical channel or signal except PRACH.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `a2931e74-2c63-5c87-8054-3dddeafa3586` (`TS 38.211`, `Rel-18`, `cl.5.3.1`):
    ```text
CONTEXT PATH: 5 Generic functions > 5.3 OFDM baseband signal generation > 5.3.1 OFDM baseband signal generation for all channels except PRACH and RIM-RS
---
[5.3 OFDM baseband signal generation]

The time-continuous signal  on antenna port  and subcarrier spacing configuration  for OFDM symbol  in a subframe for any physical channel or signal except PRACH is defined by
where  at the start of the subframe,
and
-	 is given by clause 4.2;
-	 is the subcarrier spacing configuration;
-	 is the largest  value among the subcarrier spacing configurations by scs-SpecificCarrierList for each of uplink and downlink and by sl-SCS-SpecificCarrierList for sidelink.
The starting position of OFDM symbol  for subcarrier spacing configuration  in a subframe is given by
In case of cyclic prefix extension of the first OFDM symbol  allocated for PUSCH, SRS, PUCCH, PSCCH/PSSCH, PSFCH, or S-SS/PSBCH block transmission, the time-continuous signal  for the interval  preceding the first OFDM symbol for PUSCH, SRS, PUCCH, PSCCH/PSSCH, PSFCH, or S-SS/PSBCH block is given by
where  refers to the signal in the previous subframe and
-	for dynamically scheduled PUSCH, SRS, and PUCCH transmissions
where  is given by Table 5.3.1-1 with  for ,  for , and  and  given by the higher-layer parameters cp-ExtensionC2 and cp-ExtensionC3, respectively, and  given by clause 4.3.1. For contention-based random access, or in absence of higher-layer configuration of  and , the value of shall be set to the largest integer fulfilling  for each of the values of . Text is applied to the first UL transmission scheduled by the scheduling DCI.
-	for a PUSCH transmission using configured grant
where   is given by Table 5.3.1-2 with the index  given by the procedure in [6, TS 38.214].
    ```
  - **Chunk 2** `3a32e586-3055-57e2-a3ac-dd315fa5a775` (`TS 38.211`, `Rel-17`, `cl.5.3.1`):
    ```text
CONTEXT PATH: 5 Generic functions > 5.3 OFDM baseband signal generation > 5.3.1 OFDM baseband signal generation for all channels except PRACH and RIM-RS
---
[5.3 OFDM baseband signal generation]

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
    ```
  - **Chunk 3** `3f5ce88f-f88b-5b04-8560-ec82e0ac5176` (`TS 38.211`, `Rel-18`, `cl.5.3.1`):
    ```text
CONTEXT PATH: 5 Generic functions > 5.3 OFDM baseband signal generation > 5.3.1 OFDM baseband signal generation for all channels except PRACH and RIM-RS
---
-	for PSCCH/PSSCH, PSFCH, and S-SS/PSBCH block transmission
where   and  are given by Table 5.3.1-3 with the index  given by the procedure in [5, TS 38.213] or [6, TS 38.214].
Table 5.3.1-1: The variables  and  for uplink cyclic prefix extension
Table 5.3.1-2: The variable  for uplink cyclic prefix extension with configured grants.
Table 5.3.1-3: The variables  and  for sidelink cyclic prefix extension
    ```
  - **Chunk 4** `5ee61af7-2b09-5ae3-83b9-334e60128004` (`TS 38.211`, `Rel-18`, `cl.5.3.2`):
    ```text
CONTEXT PATH: 5 Generic functions > 5.3 OFDM baseband signal generation > 5.3.2 OFDM baseband signal generation for PRACH
---
The time-continuous signal  on antenna port  for PRACH is defined by
where  and
-	 is given by clause 6.3.3;
-	 is the subcarrier spacing of the initial uplink bandwidth part during initial access. If the PRACH transmission is for a candidate cell,  is provided by subcarrierSpacing in bwp-GenericParameters in EarlyUL-SyncConfig. Otherwise,  is the subcarrier spacing of the active uplink bandwidth part;
-	 is the largest  value among the subcarrier spacing configurations by the higher-layer parameter scs-SpecificCarrierList;
-	 is the lowest numbered resource block of the initial uplink bandwidth part and is derived by the higher-layer parameter initialUplinkBWP or initialUplinkBWP-RedCap during initial access and from the higher-layer parameters bwp-GenericParameters in EarlyUL-SyncConfig if the PRACH transmission is for a candidate cell. Otherwise,  is the lowest numbered resource block of the active uplink bandwidth part and is derived by the higher-layer parameter BWP-Uplink;
-	 is the frequency offset of the lowest PRACH transmission occasion in frequency domain with respect to physical resource block 0 of the active uplink bandwidth part. The quantity  is given by the higher-layer parameter msgA-RO-FrequencyStart if configured and a type-2 random-access procedure is initiated as described in clause 8.1 of [5, TS 38.213], otherwise by msg1-FrequencyStart as described in clause 8.1 of [5 TS 38.213];
-	 is the PRACH transmission occasion index in frequency domain for a given PRACH transmission occasion in one time instance as given by clause 6.3.3.2;
    ```
  - **Chunk 5** `9fbffc5d-9430-517f-958d-6823d78fe6ec` (`TS 38.211`, `Rel-17`, `cl.5.3.2`):
    ```text
CONTEXT PATH: 5 Generic functions > 5.3 OFDM baseband signal generation > 5.3.2 OFDM baseband signal generation for PRACH
---
The time-continuous signal  on antenna port  for PRACH is defined by
where  and
-	 is given by clause 6.3.3;
-	 is the subcarrier spacing of the initial uplink bandwidth part during initial access. Otherwise,  is the subcarrier spacing of the active uplink bandwidth part;
-	 is the largest  value among the subcarrier spacing configurations by the higher-layer parameter scs-SpecificCarrierList;
-	 is the lowest numbered resource block of the initial uplink bandwidth part and is derived by the higher-layer parameter initialUplinkBWP or initialUplinkBWP-RedCap during initial access. Otherwise,  is the lowest numbered resource block of the active uplink bandwidth part and is derived by the higher-layer parameter BWP-Uplink;
-	 is the frequency offset of the lowest PRACH transmission occasion in frequency domain with respect to physical resource block 0 of the active uplink bandwidth part. The quantity  is given by the higher-layer parameter msgA-RO-FrequencyStart if configured and a type-2 random-access procedure is initiated as described in clause 8.1 of [5, TS 38.213], otherwise by msg1-FrequencyStart as described in clause 8.1 of [5 TS 38.213];
-	 is the PRACH transmission occasion index in frequency domain for a given PRACH transmission occasion in one time instance as given by clause 6.3.3.2;
-	 is the number of resource blocks occupied and is given by the parameter allocation expressed in number of RBs for PUSCH in Table 6.3.3.2-1.
    ```

---

## `FTST-031` — `TS 38.212` (`direct_factual` | expected `answer`)
- **Question:** In 3GPP TS 38.212 Release 17, which specification clause supplies the HARQ-ACK bit sequence in the procedure for transmitting HARQ-ACK bits on PUSCH?
- **Gold Expected Answer:** In the HARQ-ACK bit-sequence procedure for PUSCH, the HARQ-ACK bit sequence is given by TS 38.213 clause 9.1.
- **Gold Claims:**
  - `FTST-031_C1` (entailed): In the HARQ-ACK bit-sequence procedure for PUSCH, the HARQ-ACK bit sequence is given by TS 38.213 clause 9.1.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > Based on the provided evidence for 3GPP TS 38.212, the retrieved text for Release 17 (e.g., Clause 6.3.1.1.1 and Clause 6.3.2.7) does not explicitly specify the clause supplying the HARQ-ACK bit sequence in the procedure for transmitting HARQ-ACK bits on PUSCH [5571a1f8-5374-5191-a434-7051b49f2ff1, 21ba401e-19ea-530d-a39d-89fc36e6f945]. (Note: While Release 18 evidence in Clause 6.3.2.1.4 states that the HARQ-ACK bit sequence \(o_0, o_1, \dots, o_{O^{\text{ACK}}-1}\) is given by Clause 9.1 of [5, TS 38.213] [781e14b4-b747-587f-8730-08f17aca8ba8], specific Release-17 evidence for the PUSCH procedure containing this mapping is not present in the provided text).
- **Extracted Claims (`legacy_v2`, count=`1`):**
  - **`C1`** (`cits=['5571a1f8-5374-5191-a434-7051b49f2ff1', '21ba401e-19ea-530d-a39d-89fc36e6f945', '781e14b4-b747-587f-8730-08f17aca8ba8']`): Based on the provided evidence for 3GPP TS 38.212, the retrieved text for Release 17 (e.g., Clause 6.3.1.1.1 and Clause 6.3.2.7) does not explicitly specify the clause supplying the HARQ-ACK bit sequence in the procedure for transmitting HARQ-ACK bits on PUSCH. (Note: While Release 18 evidence in Clause 6.3.2.1.4 states that the HARQ-ACK bit sequence \(o_0, o_1, \dots, o_{O^{\text{ACK}}-1}\) is given by Clause 9.1 of [5, TS 38.213], specific Release-17 evidence for the PUSCH procedure containing this mapping is not present in the provided text).
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `5571a1f8-5374-5191-a434-7051b49f2ff1` (`TS 38.212`, `Rel-17`, `cl.6.3.1.1.1`):
    ```text
CONTEXT PATH: 6 Uplink transport channels and control information > 6.3 Uplink control information > 6.3.1 Uplink control information on PUCCH > 6.3.1.1 UCI bit sequence generation > 6.3.1.1.1 HARQ-ACK/SR only
---
[6.3.1.1 UCI bit sequence generation]


If only HARQ-ACK bits are transmitted on a PUCCH, the UCI bit sequence  is determined by setting  for  and , where the HARQ-ACK bit sequence  is given by Clause 9.1 of [5, TS38.213].
If only HARQ-ACK and SR bits are transmitted on a PUCCH, the UCI bit sequence  is determined by setting  for ,  for , and , where the HARQ-ACK bit sequence  is given by Clause 9.1 of [5, TS 38.213], and the SR bit sequence  is given by Clause 9.2.5.1 of [5, TS 38.213].
    ```
  - **Chunk 2** `53b878a9-e4fe-5294-8fbd-19b52601d05b` (`TS 38.212`, `Rel-18`, `cl.6.3.1.1.1`):
    ```text
CONTEXT PATH: 6 Uplink transport channels and control information > 6.3 Uplink control information > 6.3.1 Uplink control information on PUCCH > 6.3.1.1 UCI bit sequence generation > 6.3.1.1.1 HARQ-ACK/SR only
---
[6.3.1.1 UCI bit sequence generation]


If only HARQ-ACK bits are transmitted on a PUCCH, the UCI bit sequence  is determined by setting  for  and , where the HARQ-ACK bit sequence  is given by Clause 9.1 of [5, TS38.213].
If only HARQ-ACK and SR bits are transmitted on a PUCCH, the UCI bit sequence  is determined by setting  for ,  for , and , where the HARQ-ACK bit sequence  is given by Clause 9.1 of [5, TS 38.213], and the SR bit sequence  is given by Clause 9.2.5.1 of [5, TS 38.213].
    ```
  - **Chunk 3** `21ba401e-19ea-530d-a39d-89fc36e6f945` (`TS 38.212`, `Rel-17`, `cl.6.3.2.7`):
    ```text
CONTEXT PATH: 6 Uplink transport channels and control information > 6.3 Uplink control information > 6.3.2 Uplink control information on PUSCH > 6.3.2.7 Multiplexing of coded UCI bits with different priority indexes to PUSCH
---
If uci-MuxWithDiffPrio is configured, and HARQ-ACK bits associated with priority index 0, and CSI part 1 if any are transmitted on a PUSCH associated with priority index 1,
-	If CSI part 1 is also transmitted on the PUSCH, the coded UCI bits are multiplexed onto PUSCH according to the procedures in Clause 6.2.7 by taking HARQ-ACK with priority index 0 as CSI part 2, and assuming the number of HARQ-ACK information in Clause 6.2.7 is 0 bit;
-	Otherwise, the coded UCI bits are multiplexed onto PUSCH according to the procedures in Clause 6.2.7 by taking HARQ-ACK with priority index 0 as CSI-part 1, and assuming the number of HARQ-ACK information in Clause 6.2.7 is 0 bit.
If uci-MuxWithDiffPrio is configured, and HARQ-ACK bits associated with priority index 1, and CSI if any are transmitted on a PUSCH associated with priority index 0, the coded UCI bits are multiplexed onto PUSCH according to the procedures in Clause 6.2.7 by taking HARQ-ACK with priority index 1 as HARQ-ACK.
If uci-MuxWithDiffPrio is configured, and HARQ-ACK bits associated with priority index 0, HARQ-ACK bits associated with priority index 1 and/or CG-UCI associated with priority index 1, and CSI part 1 if any are transmitted on a PUSCH,
-	if CSI part 1 is also transmitted on the PUSCH and the PUSCH is associated with priority index 1, the coded UCI bits are multiplexed onto PUSCH according to the procedures in Clause 6.2.7 by taking HARQ-ACK with priority index 1 as HARQ-ACK, and taking HARQ-ACK with priority index 0 as CSI part 2;
    ```
  - **Chunk 4** `781e14b4-b747-587f-8730-08f17aca8ba8` (`TS 38.212`, `Rel-18`, `cl.6.3.2.1.4`):
    ```text
CONTEXT PATH: 6 Uplink transport channels and control information > 6.3 Uplink control information > 6.3.2 Uplink control information on PUSCH > 6.3.2.1 UCI bit sequence generation > 6.3.2.1.4 HARQ-ACK and CG-UCI/UTO-UCI
---
If the higher layer parameter nrofBitsInUTO-UCI is configured, the procedure in this clause 6.3.2.1.4 applies by replacing CG-UCI with UTO-UCI in all the notations and texts, replacing "When higher layer parameter cg-UCI-Multiplexing is configured" with "When UTO-UCI and HARQ-ACK have the same priority index and are jointly encoded and transmitted on a PUSCH" and replacing "is given by Table 6.3.2.1.3-1 mapped in the order from upper part to lower part " with "is given by Clause 9.3.1 of [5, TS 38.213]".
When higher layer parameter cg-UCI-Multiplexing is configured, the UCI bit sequence  is determined as follows, where .
-	The CG-UCI bits are mapped to the UCI bit sequence, where for . The CG-UCI bit sequence  is given by Table 6.3.2.1.3-1 mapped in the order from upper part to lower part, and  is number of CG-UCI bits;
-	The HARQ-ACK bits are mapped to the UCI bit sequence , where  for . The HARQ-ACK bit sequence  is given by Clause 9.1 of [5, TS38.213], and  is number of HARQ-ACK bits.
    ```
  - **Chunk 5** `d800da0a-3a07-5486-9abc-04d5363d41bc` (`TS 38.212`, `Rel-18`, `cl.6.3.2.4.2.1`):
    ```text
CONTEXT PATH: 6 Uplink transport channels and control information > 6.3 Uplink control information > 6.3.2 Uplink control information on PUSCH > 6.3.2.4 Rate matching > 6.3.2.4.2 UCI encoded by channel coding of small block lengths > 6.3.2.4.2.1 HARQ-ACK
---
For HARQ-ACK transmission on PUSCH, the number of coded modulation symbols per layer for HARQ-ACK transmission, denoted as , is determined according to Clause 6.3.2.4.1.1, by setting the number of CRC bits .
The input bit sequence to rate matching is .
Rate matching is performed according to Clause 5.4.3, by setting the rate matching output sequence length , where
-	 is the number of transmission layers of the PUSCH;
-	 is the modulation order of the PUSCH.
The output bit sequence after rate matching is denoted as .
    ```

---

## `FTST-032` — `TS 38.213` (`conditional_requirement` | expected `answer`)
- **Question:** In 3GPP TS 38.213 Release 17, after contention resolution in the described random-access procedure, which common search space does the UE monitor if sdt-SearchSpace is not provided?
- **Gold Expected Answer:** After contention resolution in the described random-access procedure, if sdt-SearchSpace is not provided, the UE monitors PDCCH according to a Type1-PDCCH CSS set as described in clause 10.1.
- **Gold Claims:**
  - `FTST-032_C1` (entailed): After contention resolution in the described random-access procedure, if sdt-SearchSpace is not provided, the UE monitors PDCCH according to a Type1-PDCCH CSS set as described in clause 10.1.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.213 Release 17, if the UE is not provided sdt-SearchSpace, the UE monitors PDCCH according to a Type1-PDCCH CSS set as described in clause 10.1, after contention resolution according to [11, TS 38.321] [d571b906-f670-5677-8cd3-d77f3eb081ea].
- **Extracted Claims (`legacy_v2`, count=`1`):**
  - **`C1`** (`cits=['d571b906-f670-5677-8cd3-d77f3eb081ea']`): In 3GPP TS 38.213 Release 17, if the UE is not provided sdt-SearchSpace, the UE monitors PDCCH according to a Type1-PDCCH CSS set as described in clause 10.1, after contention resolution according to [11, TS 38.321].
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `9647c840-2b80-59c4-9713-a9d5752b177d` (`TS 38.213`, `Rel-17`, `cl.10.1`):
    ```text
CONTEXT PATH: 10 UE procedure for receiving control information > 10.1 UE procedure for determining physical downlink control channel assignment
---
If a UE is not provided pei-SearchSpace for Type2A-PDCCH CSS set, the UE does not monitor PDCCH for Type2A-PDCCH CSS set on the DL BWP. The CCE aggregation levels and the maximum number of PDCCH candidates per CCE aggregation level for Type2A-PDCCH CSS set are given in Table 10.1-1. If the UE is provided pei-SearchSpace with zero value for the Type2A-PDCCH CSS set index, and for the SS/PBCH block and CORESET multiplexing patterns 2 and 3, the UE determines PDCCH monitoring occasions as described in clause 13 and the CCE aggregation levels and the number of PDCCH candidates per CCE aggregation level for Type2A-PDCCH CSS set are given in Table 10.1-1.
If a UE is provided a zero value for searchSpaceID in PDCCH-ConfigCommon for a Type0/0A/1A/2-PDCCH CSS set, the UE determines monitoring occasions for PDCCH candidates of the Type0/0A/1A/2-PDCCH CSS set as described in clause 13, and the UE is provided a C-RNTI, the UE monitors PDCCH candidates only at monitoring occasions associated with a SS/PBCH block, where the SS/PBCH block is determined by the most recent of
-	a DCI format or a MAC CE activation command indicating a TCI state of the active BWP that includes a CORESET with index 0, as described in [6, TS 38.214], where the TCI-state includes a CSI-RS which is quasi-co-located with the SS/PBCH block, or
-	a random access procedure that is not initiated by a PDCCH order that triggers a contention-free random access procedure, or
-	configured-grant based PUSCH transmission in RRC_INACTIVE state as described in clause 19.1.
    ```
  - **Chunk 2** `8c4be70c-b499-5ec6-b2a3-f35c8c23cafd` (`TS 38.213`, `Rel-18`, `cl.10.1`):
    ```text
CONTEXT PATH: 10 UE procedure for receiving control information > 10.1 UE procedure for determining physical downlink control channel assignment
---
If a UE is not provided pagingSearchSpace for Type2-PDCCH CSS set, the UE does not monitor PDCCH for Type2-PDCCH CSS set on the DL BWP. The CCE aggregation levels and the number of PDCCH candidates per CCE aggregation level for Type2-PDCCH CSS set are given in Table 10.1-1.
If a UE is not provided pei-SearchSpace for Type2A-PDCCH CSS set, the UE does not monitor PDCCH for Type2A-PDCCH CSS set on the DL BWP. The CCE aggregation levels and the maximum number of PDCCH candidates per CCE aggregation level for Type2A-PDCCH CSS set are given in Table 10.1-1. If the UE is provided pei-SearchSpace with zero value for the Type2A-PDCCH CSS set index, and for the SS/PBCH block and CORESET multiplexing patterns 2 and 3, the UE determines PDCCH monitoring occasions as described in clause 13 and the CCE aggregation levels and the number of PDCCH candidates per CCE aggregation level for Type2A-PDCCH CSS set are given in Table 10.1-1.
If a UE is provided a zero value for searchSpaceID in PDCCH-ConfigCommon for a Type0/0A/1A/2-PDCCH CSS set, the UE determines monitoring occasions for PDCCH candidates of the Type0/0A/1A/2-PDCCH CSS set as described in clause 13, and the UE is provided a C-RNTI, the UE monitors PDCCH candidates only at monitoring occasions associated with a SS/PBCH block, where the SS/PBCH block is determined by the most recent of
-	a DCI format or a MAC CE activation command indicating a TCI state of the active BWP that includes a CORESET with index 0, as described in [6, TS 38.214], where the TCI-state includes a CSI-RS which is quasi-co-located with the SS/PBCH block, or
    ```
  - **Chunk 3** `373463cd-b75c-557a-a053-44947d61aaaa` (`TS 38.213`, `Rel-17`, `cl.10.4`):
    ```text
CONTEXT PATH: 10 UE procedure for receiving control information > 10.4 Search space set group switching and skipping of PDCCH monitoring
---
After the UE detects a DCI format providing the PDCCH monitoring adaptation field indicating to the UE to skip PDCCH monitoring for the duration on the active DL BWP of a SpCell, when contention resolution is successful [11, TS 38.321], the UE resumes PDCCH monitoring on the SpCell. After the UE detects a DCI format providing the PDCCH monitoring adaptation field indicating to the UE to skip PDCCH monitoring for the duration on the active DL BWP of a serving cell, when a pending SR is cancelled [11, TS 38.321], the UE resumes PDCCH monitoring in all serving cells of the corresponding Cell Group. If UE transmits a RACH due to positive SR, the UE shall not skip PDCCH monitoring on any serving cell of the corresponding Cell Group during the time of ra-ResponseWindow or msgB-ResponseWindow or the duration where ra-ContentionResolutionTimer is running. If DRX is configured and the DRX group of the serving cell enters outside Active Time, the UE terminates PDCCH skipping for the serving cell.
If the UE changes to a new active DL BWP of the serving cell by the expiration of bwp-InactivityTimer, or by RA procedure requested by higher layers [11, TS 38.321], or by RRC configuration, the UE
-	resumes PDCCH monitoring according to the search space sets on the new active BWP of the serving cell when UE is in a PDCCH skipping duration, if the UE is not provided searchSpaceGroupIdList-r17 on the new active DL BWP
-	monitors PDCCH according to search space sets with group index 0 on the new active BWP of the serving cell, if the UE is provided searchSpaceGroupIdList-r17.
    ```
  - **Chunk 4** `83951436-05bc-5ebc-90a6-463878495462` (`TS 38.213`, `Rel-18`, `cl.19.2`):
    ```text
CONTEXT PATH: 19 PUSCH transmission in RRC_INACTIVE state > 19.2 Random-access based PUSCH transmission
---
A UE can be provided by sdt-SearchSpace a CSS set to monitor, after contention resolution according to [11, TS 38.321], PDCCH for detection of a DCI format 0_0 or DCI format 1_0 with CRC scrambled by C-RNTI for scheduling respective PUSCH transmissions or PDSCH receptions; otherwise, if the UE is not provided sdt-SearchSpace, the UE monitors PDCCH according to a Type1-PDCCH CSS set as described in clause 10.1. The UE may assume that the DM-RS antenna port associated with the PDCCH receptions, the DM-RS antenna port associated with the PDSCH receptions, and the SS/PBCH block associated with the PRACH transmission are quasi co-located with respect to average gain and quasi co-location 'typeA' or 'typeD' properties.
    ```
  - **Chunk 5** `d571b906-f670-5677-8cd3-d77f3eb081ea` (`TS 38.213`, `Rel-17`, `cl.19.2`):
    ```text
CONTEXT PATH: 19 PUSCH transmission in RRC_INACTIVE state > 19.2 Random-access based PUSCH transmission
---
A UE can be provided by sdt-SearchSpace a CSS set to monitor, after contention resolution according to [11, TS 38.321], PDCCH for detection of a DCI format 0_0 or DCI format 1_0 with CRC scrambled by C-RNTI for scheduling respective PUSCH transmissions or PDSCH receptions; otherwise, if the UE is not provided sdt-SearchSpace, the UE monitors PDCCH according to a Type1-PDCCH CSS set as described in clause 10.1. The UE may assume that the DM-RS antenna port associated with the PDCCH receptions, the DM-RS antenna port associated with the PDSCH receptions, and the SS/PBCH block associated with the PRACH transmission are quasi co-located with respect to average gain and quasi co-location 'typeA' or 'typeD' properties.
Annex A:
Change history
    ```

---

## `FTST-033` — `TS 38.214` (`conditional_requirement` | expected `answer`)
- **Question:** In 3GPP TS 38.214 Release 17, which MCS table shall the UE use to determine PDSCH modulation order and target code rate when mcs-TableDCI-1-2-r17 is set to qam1024 and DCI format 1_2 has CRC scrambled by C-RNTI?
- **Gold Expected Answer:** When mcs-TableDCI-1-2-r17 in PDSCH-Config is set to qam1024 and PDSCH is scheduled by PDCCH using DCI format 1_2 with CRC scrambled by C-RNTI, the UE shall use IMCS and Table 5.1.3.1-4 to determine modulation order and target code rate.
- **Gold Claims:**
  - `FTST-033_C1` (entailed): When mcs-TableDCI-1-2-r17 in PDSCH-Config is set to qam1024 and PDSCH is scheduled by PDCCH using DCI format 1_2 with CRC scrambled by C-RNTI, the UE shall use IMCS and Table 5.1.3.1-4 to determine modulation order and target code rate.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.214 Release 17, when mcs-TableDCI-1-2-r17 given by PDSCH-Config is set to 'qam1024', and the PDSCH is scheduled by a PDCCH with DCI format 1_2 with CRC scrambled by C-RNTI, the UE shall use $I_{MCS}$ and Table 5.1.3.1-4 to determine the modulation order ($Q_m$) and target code rate ($R$) used in the physical downlink shared channel [6d431645-473d-5a4c-a9bf-34aca0b3b4dd].
- **Extracted Claims (`legacy_v2`, count=`1`):**
  - **`C1`** (`cits=['6d431645-473d-5a4c-a9bf-34aca0b3b4dd']`): In 3GPP TS 38.214 Release 17, when mcs-TableDCI-1-2-r17 given by PDSCH-Config is set to 'qam1024', and the PDSCH is scheduled by a PDCCH with DCI format 1_2 with CRC scrambled by C-RNTI, the UE shall use $I_{MCS}$ and Table 5.1.3.1-4 to determine the modulation order ($Q_m$) and target code rate ($R$) used in the physical downlink shared channel.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `6d431645-473d-5a4c-a9bf-34aca0b3b4dd` (`TS 38.214`, `Rel-17`, `cl.5.1.3.1`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.3 Modulation order, target code rate, redundancy version and transport block size determination > 5.1.3.1 Modulation order and target code rate determination
---
For the PDSCH scheduled by a PDCCH with DCI format 1_0, format 1_1, format 1_2, format 4_0, format 4_1 or format 4_2 with CRC scrambled by C-RNTI, MCS-C-RNTI, TC-RNTI, CS-RNTI, SI-RNTI, RA-RNTI, MSGB-RNTI, G-RNTI, G-CS-RNTI, MCCH-RNTI or P-RNTI, or for the PDSCH scheduled without corresponding PDCCH transmissions using the higher-layer-provided PDSCH configuration SPS-Config,
if the higher layer parameter mcs-Table-r17 given by PDSCH-Config is set to 'qam1024', and the PDSCH is scheduled by a PDCCH with DCI format 1_1 with CRC scrambled by C-RNTI
-	the UE shall use IMCS and Table 5.1.3.1-4 to determine the modulation order (Qm) and Target code rate (R) used in the physical downlink shared channel.
elseif mcs-TableDCI-1-2-r17 given by PDSCH-Config is set to 'qam1024', and the PDSCH is scheduled by a PDCCH with DCI format 1_2 with CRC scrambled by C-RNTI
-	the UE shall use IMCS and Table 5.1.3.1-4 to determine the modulation order (Qm) and Target code rate (R) used in the physical downlink shared channel.
elseif the higher layer parameter mcs-TableDCI-1-2 given by PDSCH-Config is set to 'qam256', and the PDSCH is scheduled by a PDCCH with DCI format 1_2 with CRC scrambled by C-RNTI
-	the UE shall use IMCS and Table 5.1.3.1-2 to determine the modulation order (Qm) and Target code rate (R) used in the physical downlink shared channel.
elseif the UE is not configured with MCS-C-RNTI, the higher layer parameter mcs-TableDCI-1-2 given by PDSCH-Config is set to 'qam64LowSE', and the PDSCH is scheduled by a PDCCH with DCI format 1_2 scrambled by C-RNTI
    ```
  - **Chunk 2** `bfcba901-0bec-5a7f-b479-b79bfd0d9bf7` (`TS 38.214`, `Rel-18`, `cl.5.1.3.1`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.3 Modulation order, target code rate, redundancy version and transport block size determination > 5.1.3.1 Modulation order and target code rate determination
---
For the PDSCH scheduled by a PDCCH with DCI format 1_0, format 1_1, format 1_2, format 1_3, format 4_0, format 4_1 or format 4_2 with CRC scrambled by C-RNTI, MCS-C-RNTI, TC-RNTI, CS-RNTI, SI-RNTI, RA-RNTI, MSGB-RNTI, G-RNTI, G-CS-RNTI, Multicast MCCH-RNTI, MCCH-RNTI or P-RNTI, or for the PDSCH scheduled without corresponding PDCCH transmissions using the higher-layer-provided PDSCH configuration SPS-Config,
if the higher layer parameter mcs-Table-r17 given by PDSCH-Config is set to 'qam1024', and the PDSCH is scheduled by a PDCCH with DCI format 1_1 or 1_3 with CRC scrambled by C-RNTI
-	the UE shall use IMCS and Table 5.1.3.1-4 to determine the modulation order (Qm) and Target code rate (R) used in the physical downlink shared channel.
elseif mcs-TableDCI-1-2-r17 given by PDSCH-Config is set to 'qam1024', and the PDSCH is scheduled by a PDCCH with DCI format 1_2 with CRC scrambled by C-RNTI
-	the UE shall use IMCS and Table 5.1.3.1-4 to determine the modulation order (Qm) and Target code rate (R) used in the physical downlink shared channel.
elseif the higher layer parameter mcs-TableDCI-1-2 given by PDSCH-Config is set to 'qam256', and the PDSCH is scheduled by a PDCCH with DCI format 1_2 with CRC scrambled by C-RNTI
-	the UE shall use IMCS and Table 5.1.3.1-2 to determine the modulation order (Qm) and Target code rate (R) used in the physical downlink shared channel.
    ```
  - **Chunk 3** `713aa51b-b193-5d11-8e7a-c35d57f9d737` (`TS 38.214`, `Rel-18`, `cl.5.1.3.1`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.3 Modulation order, target code rate, redundancy version and transport block size determination > 5.1.3.1 Modulation order and target code rate determination
---
-	the UE shall use IMCS and Table 5.1.3.1-3 to determine the modulation order (Qm) and Target code rate (R) used in the physical downlink shared channel.
elseif the UE is not configured with MCS-C-RNTI, the higher layer parameter mcs-Table given by PDSCH-Config is set to 'qam64LowSE', and the PDSCH is scheduled by a PDCCH with a DCI format other than DCI format 1_2 in a UE-specific search space with CRC scrambled by C-RNTI
-	the UE shall use IMCS and Table 5.1.3.1-3 to determine the modulation order (Qm) and Target code rate (R) used in the physical downlink shared channel.
elseif the UE is configured with MCS-C-RNTI, and the PDSCH is scheduled by a PDCCH with CRC scrambled by MCS-C-RNTI
-	the UE shall use IMCS and Table 5.1.3.1-3 to determine the modulation order (Qm) and Target code rate (R) used in the physical downlink shared channel.
elseif the UE is not configured with the higher layer parameter mcs-Table given by SPS-config, and the higher layer parameter mcs-Table-r17 given by PDSCH-Config is set to 'qam1024',
-	if the PDSCH is scheduled by a PDCCH with DCI format 1_1 with CRC scrambled by CS-RNTI or
-	if the PDSCH with SPS activated by DCI format 1_1 is scheduled without corresponding PDCCH transmission using SPS-Config,
-	the UE shall use IMCS and Table 5.1.3.1-4 to determine the modulation order (Qm) and Target code rate (R) used in the physical downlink shared channel.
elseif the UE is not configured with the higher layer parameter mcs-Table given by SPS-config, and the higher layer parameter mcs-TableDCI-1-2-r17 given by PDSCH-Config is set to 'qam1024',
    ```
  - **Chunk 4** `aee6f699-b9d7-5191-833c-339f41422098` (`TS 38.214`, `Rel-17`, `cl.5.1.3.1`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.3 Modulation order, target code rate, redundancy version and transport block size determination > 5.1.3.1 Modulation order and target code rate determination
---
-	the UE shall use IMCS and Table 5.1.3.1-4 to determine the modulation order (Qm) and Target code rate (R) used in the physical downlink shared channel.
elseif the UE is not configured with the higher layer parameter mcs-Table given by SPS-config, and the higher layer parameter mcs-TableDCI-1-2-r17 given by PDSCH-Config is set to 'qam1024',
-	if the PDSCH is scheduled by a PDCCH with DCI format 1_2 with CRC scrambled by CS-RNTI or
-	if the PDSCH with SPS activated by DCI format 1_2 is scheduled without corresponding PDCCH transmission using SPS-Config,
-	the UE shall use IMCS and Table 5.1.3.1-4 to determine the modulation order (Qm) and Target code rate (R) used in the physical downlink shared channel.
elseif the UE is not configured with the higher layer parameter mcs-Table given by SPS-config, and the higher layer parameter mcs-TableDCI-1-2 given by PDSCH-Config is set to 'qam256',
-	if the PDSCH is scheduled by a PDCCH with DCI format 1_2 with CRC scrambled by CS-RNTI or
-	if the PDSCH with SPS activated by DCI format 1_2 is scheduled without corresponding PDCCH transmission using SPS-Config,
-	the UE shall use IMCS and Table 5.1.3.1-2 to determine the modulation order (Qm) and Target code rate (R) used in the physical downlink shared channel.
elseif the UE is not configured with the higher layer parameter mcs-Table given by SPS-Config, and the higher layer parameter mcs-Table given by PDSCH-Config is set to 'qam256',
-	if the PDSCH is scheduled by a PDCCH with DCI format 1_1 with CRC scrambled by CS-RNTI or
    ```
  - **Chunk 5** `c775c9d0-e61e-51cc-940a-103c1428aeea` (`TS 38.214`, `Rel-18`, `cl.5.1.3.1`):
    ```text
CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.3 Modulation order, target code rate, redundancy version and transport block size determination > 5.1.3.1 Modulation order and target code rate determination
---
-	if the PDSCH is scheduled by a PDCCH with DCI format 1_2 with CRC scrambled by CS-RNTI or
-	if the PDSCH with SPS activated by DCI format 1_2 is scheduled without corresponding PDCCH transmission using SPS-Config,
-	the UE shall use IMCS and Table 5.1.3.1-4 to determine the modulation order (Qm) and Target code rate (R) used in the physical downlink shared channel.
elseif the UE is not configured with the higher layer parameter mcs-Table given by SPS-config, and the higher layer parameter mcs-TableDCI-1-2 given by PDSCH-Config is set to 'qam256',
-	if the PDSCH is scheduled by a PDCCH with DCI format 1_2 with CRC scrambled by CS-RNTI or
-	if the PDSCH with SPS activated by DCI format 1_2 is scheduled without corresponding PDCCH transmission using SPS-Config,
-	the UE shall use IMCS and Table 5.1.3.1-2 to determine the modulation order (Qm) and Target code rate (R) used in the physical downlink shared channel.
elseif the UE is not configured with the higher layer parameter mcs-Table given by SPS-Config, and the higher layer parameter mcs-Table given by PDSCH-Config is set to 'qam256',
-	if the PDSCH is scheduled by a PDCCH with DCI format 1_1 with CRC scrambled by CS-RNTI or
-	if the PDSCH with SPS activated by DCI format 1_1 is scheduled without corresponding PDCCH transmission using SPS-Config,
-	the UE shall use IMCS and Table 5.1.3.1-2 to determine the modulation order (Qm) and Target code rate (R) used in the physical downlink shared channel.
elseif the UE is configured with the higher layer parameter mcs-Table given by SPS-Config set to 'qam64LowSE'
    ```

---

## `FTST-034` — `TS 38.321` (`conditional_requirement` | expected `answer`)
- **Question:** In 3GPP TS 38.321 Release 17, when shall the MAC entity start or restart ra-ContentionResolutionTimer for Msg3 scheduled with PUSCH repetition Type A on a terrestrial versus a non-terrestrial network?
- **Gold Expected Answer:** For Msg3 initial transmission or HARQ retransmission scheduled with PUSCH repetition Type A on a non-terrestrial network, the MAC entity shall start or restart ra-ContentionResolutionTimer in the first symbol after the end of all repetitions of Msg3 plus the UE-gNB RTT. For Msg3 initial transmission or HARQ retransmission scheduled with PUSCH repetition Type A on a terrestrial network, the MAC entity shall start or restart ra-ContentionResolutionTimer in the first symbol after the end of all repetitions of Msg3.
- **Gold Claims:**
  - `FTST-034_C1` (entailed): For Msg3 initial transmission or HARQ retransmission scheduled with PUSCH repetition Type A on a non-terrestrial network, the MAC entity shall start or restart ra-ContentionResolutionTimer in the first symbol after the end of all repetitions of Msg3 plus the UE-gNB RTT.
  - `FTST-034_C2` (entailed): For Msg3 initial transmission or HARQ retransmission scheduled with PUSCH repetition Type A on a terrestrial network, the MAC entity shall start or restart ra-ContentionResolutionTimer in the first symbol after the end of all repetitions of Msg3.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.321 Release 17, once Msg3 scheduled with PUSCH repetition Type A is transmitted, the MAC entity shall start or restart the ra-ContentionResolutionTimer:
- On a non-terrestrial network, in the first symbol after the end of all repetitions of the Msg3 transmission plus the UE-gNB RTT [99bd2d38-ecc3-5d7b-bad7-dccd48907f62].
- On a terrestrial network (i.e., when Msg3 is not transmitted on a non-terrestrial network), in the first symbol after the end of all repetitions of the Msg3 transmission [99bd2d38-ecc3-5d7b-bad7-dccd48907f62].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=['99bd2d38-ecc3-5d7b-bad7-dccd48907f62']`): In 3GPP TS 38.321 Release 17, once Msg3 scheduled with PUSCH repetition Type A is transmitted, the MAC entity shall start or restart the ra-ContentionResolutionTimer: On a non-terrestrial network, in the first symbol after the end of all repetitions of the Msg3 transmission plus the UE-gNB RTT.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['99bd2d38-ecc3-5d7b-bad7-dccd48907f62']`): In 3GPP TS 38.321 Release 17, once Msg3 scheduled with PUSCH repetition Type A is transmitted, the MAC entity shall start or restart the ra-ContentionResolutionTimer: On a terrestrial network (i.e., when Msg3 is not transmitted on a non-terrestrial network), in the first symbol after the end of all repetitions of the Msg3 transmission.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `ec8e456b-1171-5e13-9878-09e71d0fb723` (`TS 38.321`, `Rel-18`, `cl.5.14`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.14 Handling of measurement gaps
---
During an activated measurement gap, the MAC entity shall, on the Serving Cell(s) in the corresponding frequency range of the measurement gap configured by measGapConfig as specified in TS 38.331 [5]:
1>	not perform the transmission of HARQ feedback, SR, and CSI;
1>	not report SRS;
1>	not transmit on UL-SCH except for Msg3 or the MSGA payload as specified in clause 5.4.2.2;
1>	if the ra-ResponseWindow or the ra-ContentionResolutionTimer or the msgB-ResponseWindow is running, or if there is an ongoing RACH-less LTM cell switch, or if there is an ongoing RACH-less handover:
2>	monitor the PDCCH as specified in clauses 5.1.4, 5.1.4a, 5.1.5, and 5.7.
1>	else:
2>	not monitor the PDCCH;
2>	not receive on DL-SCH.
    ```
  - **Chunk 2** `145de37f-0b85-51f2-b922-e119e8a10ba7` (`TS 38.321`, `Rel-18`, `cl.5.1.4`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.1 Random Access procedure > 5.1.4 Random Access Response reception
---
Once the Random Access Preamble is transmitted and regardless of the possible occurrence of a measurement gap, the MAC entity shall:
1>	if the contention-free Random Access Preamble for beam failure recovery request was transmitted by the MAC entity:
2>	if the contention-free Random Access Preamble for beam failure recovery request was transmitted on a non-terrestrial network:
3>	start the ra-ResponseWindow configured in BeamFailureRecoveryConfig at the PDCCH occasion as specified in TS 38.213 [6].
2>	else:
3>	start the ra-ResponseWindow configured in BeamFailureRecoveryConfig at the first PDCCH occasion as specified in TS 38.213 [6] from the end of the Random Access Preamble transmission.
2>	monitor for a PDCCH transmission on the search space indicated by recoverySearchSpaceId of the SpCell identified by the C-RNTI while ra-ResponseWindow is running.
1>	else:
2>	if the Random Access Preamble was transmitted on a non-terrestrial network:
3>	if the Random Access Preamble is transmitted with repetitions:
4>	start the ra-ResponseWindow configured in RACH-ConfigCommon at the PDCCH occasion from the end of all repetitions of the Random Access Preamble transmission as specified in TS 38.213 [6].
3>	else:
4>	start the ra-ResponseWindow configured in RACH-ConfigCommon at the PDCCH occasion as specified in TS 38.213 [6].
2>	else if the Random Access Preamble is transmitted with repetitions:
3>	start the ra-ResponseWindow configured in RACH-ConfigCommon at the first PDCCH occasion from the end of all repetitions of the Random Access Preamble transmission as specified in TS 38.213 [6].
    ```
  - **Chunk 3** `99b3e656-9f93-5010-8502-140affc40eda` (`TS 38.321`, `Rel-18`, `cl.5.1.4`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.1 Random Access procedure > 5.1.4 Random Access Response reception
---
3>	select a random backoff time according to a uniform distribution between 0 and the PREAMBLE_BACKOFF;
3>	if the criteria (as defined in clause 5.1.2) to select contention-free Random Access Resources is met during the backoff time:
4>	perform the Random Access Resource selection procedure (see clause 5.1.2).
3>	else if the Random Access procedure for an SCell is performed on uplink carrier where pusch-Config is not configured:
4>	delay the subsequent Random Access transmission until the Random Access Procedure is triggered by a PDCCH order with the same ra-PreambleIndex, ra-ssb-OccasionMaskIndex, and UL/SUL indicator TS 38.212 [9].
3>	else:
4>	perform the Random Access Resource selection procedure (see clause 5.1.2) after the backoff time.
The MAC entity may stop ra-ResponseWindow (and hence monitoring for Random Access Response(s)) after successful reception of a Random Access Response containing Random Access Preamble identifiers that matches the transmitted PREAMBLE_INDEX.
HARQ operation is not applicable to the Random Access Response reception.
NOTE 2:	For the case that RAR PDSCH bandwidth is larger than the bandwidth the eRedCap UE can receive or process per slot, and the UL grant in RAR indicates that the time is not enough for Msg3 transmission, as specified in TS 38.213 [6], it is up to UE implementation, e.g. either to consider the Random Access Response reception not successful, or transmit Msg3.
5.1.4a	MSGB reception and contention resolution for 2-step RA type
    ```
  - **Chunk 4** `99bd2d38-ecc3-5d7b-bad7-dccd48907f62` (`TS 38.321`, `Rel-17`, `cl.5.1.5`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.1 Random Access procedure > 5.1.5 Contention Resolution
---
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
    ```
  - **Chunk 5** `fcfbbe15-005c-5019-81a1-5d220a512217` (`TS 38.321`, `Rel-18`, `cl.5.1.5`):
    ```text
CONTEXT PATH: 5 MAC procedures > 5.1 Random Access procedure > 5.1.5 Contention Resolution
---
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
    ```

---

## `FTST-035` — `TS 38.322` (`normative_modality` | expected `answer`)
- **Question:** In 3GPP TS 38.322 Release 17, what shall the UE discard when upper layers request RLC entity release, and what action shall it take on the entity?
- **Gold Expected Answer:** When upper layers request RLC entity release, the UE shall discard all RLC SDUs, RLC SDU segments and RLC PDUs, if any. When upper layers request RLC entity release, the UE shall release the RLC entity.
- **Gold Claims:**
  - `FTST-035_C1` (entailed): When upper layers request RLC entity release, the UE shall discard all RLC SDUs, RLC SDU segments and RLC PDUs, if any.
  - `FTST-035_C2` (entailed): When upper layers request RLC entity release, the UE shall release the RLC entity.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.322 Release 17, when upper layers request an RLC entity release, the UE shall discard all RLC SDUs, RLC SDU segments, and RLC PDUs, if any [644cfcb8-3341-5136-bc84-ae31172778aa]. Furthermore, the UE shall release the RLC entity [644cfcb8-3341-5136-bc84-ae31172778aa].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=['644cfcb8-3341-5136-bc84-ae31172778aa']`): In 3GPP TS 38.322 Release 17, when upper layers request an RLC entity release, the UE shall discard all RLC SDUs, RLC SDU segments, and RLC PDUs, if any.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['644cfcb8-3341-5136-bc84-ae31172778aa']`): Furthermore, the UE shall release the RLC entity.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `fd5867dc-6b93-529d-9053-2e5a5f0f1f9b` (`TS 38.322`, `Rel-18`, `cl.5.4`):
    ```text
CONTEXT PATH: 5 Procedures > 5.4 SDU discard procedures
---
When indicated from upper layer (e.g. PDCP) to discard a particular RLC SDU, the transmitting side of an AM RLC entity or the transmitting UM RLC entity shall discard the indicated RLC SDU, if neither the RLC SDU nor a segment thereof has been submitted to the lower layers. The transmitting side of an AM RLC entity shall not introduce an RLC SN gap when discarding an RLC SDU.
    ```
  - **Chunk 2** `fdfb07f5-79ea-5526-b6b7-38eb25f61ecf` (`TS 38.322`, `Rel-18`, `cl.5.1.2`):
    ```text
CONTEXT PATH: 5 Procedures > 5.1 RLC entity handling > 5.1.2 RLC entity re-establishment
---
When upper layers request an RLC entity re-establishment, the UE shall:
-	discard all RLC SDUs, RLC SDU segments, and RLC PDUs, if any;
-	stop and reset all timers;
-	reset all state variables to their initial values.
    ```
  - **Chunk 3** `76265250-3ec5-54bd-bfe2-7e15347c4e20` (`TS 38.322`, `Rel-17`, `cl.5.1.2`):
    ```text
CONTEXT PATH: 5 Procedures > 5.1 RLC entity handling > 5.1.2 RLC entity re-establishment
---
When upper layers request an RLC entity re-establishment, the UE shall:
-	discard all RLC SDUs, RLC SDU segments, and RLC PDUs, if any;
-	stop and reset all timers;
-	reset all state variables to their initial values.
    ```
  - **Chunk 4** `f98631be-8cc3-5126-971c-feec74e70043` (`TS 38.322`, `Rel-18`, `cl.5.1.3`):
    ```text
CONTEXT PATH: 5 Procedures > 5.1 RLC entity handling > 5.1.3 RLC entity release
---
When upper layers request an RLC entity release, the UE shall:
-	discard all RLC SDUs, RLC SDU segments, and RLC PDUs, if any;
-	release the RLC entity.
NOTE:	For groupcast and broadcast of NR sidelink communication or for SL-SRB4, the receiving UM RLC entity release is up to UE implementation.
    ```
  - **Chunk 5** `644cfcb8-3341-5136-bc84-ae31172778aa` (`TS 38.322`, `Rel-17`, `cl.5.1.3`):
    ```text
CONTEXT PATH: 5 Procedures > 5.1 RLC entity handling > 5.1.3 RLC entity release
---
When upper layers request an RLC entity release, the UE shall:
-	discard all RLC SDUs, RLC SDU segments, and RLC PDUs, if any;
-	release the RLC entity.
NOTE:	For groupcast and broadcast of NR sidelink communication or for SL-SRB4, the receiving UM RLC entity release is up to UE implementation.
    ```

---

## `FTST-036` — `TS 38.323` (`conditional_requirement` | expected `answer`)
- **Question:** In 3GPP TS 38.323 Release 17, when upper layers reconfigure a PDCP entity to configure DAPS, what ciphering, integrity protection and header compression functions shall the UE establish and configure?
- **Gold Expected Answer:** When upper layers reconfigure the PDCP entity to configure DAPS, the UE shall establish a ciphering function for the radio bearer and apply the ciphering algorithm and key provided by upper layers. When upper layers reconfigure the PDCP entity to configure DAPS, the UE shall establish an integrity protection function for the radio bearer and apply the integrity protection algorithm and key provided by upper layers. When upper layers reconfigure the PDCP entity to configure DAPS, the UE shall establish a header compression protocol for the radio bearer and apply the header compression configuration provided by upper layers.
- **Gold Claims:**
  - `FTST-036_C1` (entailed): When upper layers reconfigure the PDCP entity to configure DAPS, the UE shall establish a ciphering function for the radio bearer and apply the ciphering algorithm and key provided by upper layers.
  - `FTST-036_C2` (entailed): When upper layers reconfigure the PDCP entity to configure DAPS, the UE shall establish an integrity protection function for the radio bearer and apply the integrity protection algorithm and key provided by upper layers.
  - `FTST-036_C3` (entailed): When upper layers reconfigure the PDCP entity to configure DAPS, the UE shall establish a header compression protocol for the radio bearer and apply the header compression configuration provided by upper layers.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > According to 3GPP TS 38.323 Release 17, when upper layers reconfigure the PDCP entity to configure DAPS, the UE shall: establish a ciphering function for the radio bearer and apply the ciphering algorithm and key provided by upper layers for the ciphering function [0b06abb5-802c-543c-bc86-bed3e87b58a2]; establish an integrity protection function for the radio bearer and apply the integrity protection algorithm and key provided by upper layers for the integrity protection function [0b06abb5-802c-543c-bc86-bed3e87b58a2]; and establish a header compression protocol for the radio bearer and apply the header compression configuration provided by upper layers for the header compression protocol [0b06abb5-802c-543c-bc86-bed3e87b58a2].
- **Extracted Claims (`legacy_v2`, count=`4`):**
  - **`C1`** (`cits=['0b06abb5-802c-543c-bc86-bed3e87b58a2']`): According to 3GPP TS 38.323 Release 17, when upper layers reconfigure the PDCP entity to configure DAPS, the UE shall: establish a ciphering function for the radio bearer.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['0b06abb5-802c-543c-bc86-bed3e87b58a2']`): According to 3GPP TS 38.323 Release 17, when upper layers reconfigure the PDCP entity to configure DAPS, the UE shall: apply the ciphering algorithm and key provided by upper layers for the ciphering function.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C3`** (`cits=['0b06abb5-802c-543c-bc86-bed3e87b58a2']`): According to 3GPP TS 38.323 Release 17, establish an integrity protection function for the radio bearer and apply the integrity protection algorithm and key provided by upper layers for the integrity protection function.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C4`** (`cits=['0b06abb5-802c-543c-bc86-bed3e87b58a2']`): According to 3GPP TS 38.323 Release 17, and establish a header compression protocol for the radio bearer and apply the header compression configuration provided by upper layers for the header compression protocol.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `b24d4cb3-1c27-5872-8926-e09068d5db39` (`TS 38.323`, `Rel-18`, `cl.5.9`):
    ```text
CONTEXT PATH: 5 Procedures > 5.9 Integrity protection and verification
---
The integrity protection function includes both integrity protection and integrity verification and is performed in PDCP, if configured. The data unit that is integrity protected is the PDU header and the data part of the PDU before ciphering. The integrity protection is always applied to PDCP Data PDUs of SRBs. The integrity protection is applied to sidelink SRB1, SRB2 and SRB3. The integrity protection is applied to PDCP Data PDUs of DRBs (including sidelink DRBs for unicast) for which integrity protection is configured. The integrity protection is not applicable to PDCP Control PDUs.
For downlink and uplink, the integrity protection algorithm and key to be used by the PDCP entity are configured by upper layers TS 38.331 [3] and the integrity protection method shall be applied as specified in TS 33.501 [6] for NR and in TS 33.401 [17] for E-UTRA/EPC.
The integrity protection function is activated/suspended/resumed by upper layers TS 38.331 [3]. When security is activated and not suspended, the integrity protection function shall be applied to all PDUs including and subsequent to the PDU indicated by upper layers TS 38.331 [3] for the downlink and the uplink, respectively.
NOTE 1:	As the RRC message which activates the integrity protection function is itself integrity protected with the configuration included in this RRC message, this message needs first be decoded by RRC before the integrity protection verification could be performed for the PDU in which the message was received.
    ```
  - **Chunk 2** `aa89330b-ed4c-5d61-b02d-989fdd4ad44c` (`TS 38.323`, `Rel-18`, `cl.5.1.2`):
    ```text
CONTEXT PATH: 5 Procedures > 5.1 PDCP entity handling > 5.1.2 PDCP entity re-establishment
---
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
    ```
  - **Chunk 3** `574a8b7d-d4a1-5f9a-899b-db97134228af` (`TS 38.323`, `Rel-17`, `cl.5.1.2`):
    ```text
CONTEXT PATH: 5 Procedures > 5.1 PDCP entity handling > 5.1.2 PDCP entity re-establishment
---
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
    ```
  - **Chunk 4** `015365d0-47b3-55e1-9f1d-a7e42ead2cac` (`TS 38.323`, `Rel-18`, `cl.5.1.5`):
    ```text
CONTEXT PATH: 5 Procedures > 5.1 PDCP entity handling > 5.1.5 PDCP entity reconfiguration
---
When upper layers reconfigure the PDCP entity to configure DAPS, the UE shall:
-	establish a ciphering function for the radio bearer and apply the ciphering algorithm and key provided by upper layers for the ciphering function;
-	establish an integrity protection function for the radio bearer and apply the integrity protection algorithm and key provided by upper layers for the integrity protection function;
-	establish a header compression protocol for the radio bearer and apply the header compression configuration provided by upper layers for the header compression protocol.
When upper layers reconfigure the PDCP entity to release DAPS, the UE shall:
-	release the ciphering function associated to the released RLC entity for the radio bearer;
-	release the integrity protection function associated to the released RLC entity for the radio bearer;
-	release the header compression protocol associated to the released RLC entity for the radio bearer.
NOTE 1:	The state variables which control the transmission and reception operation should not be reset, and the timers including t-Reordering, discardTimer, and discardTimerForLowImportance keep running during PDCP entity reconfiguration procedure.
NOTE 2:	Before releasing the header compression protocol associated to the released RLC entity, how to handle all stored PDCP SDUs received from the released RLC entity is left up to UE implementation.
NOTE 3:	No special handling for the header compression protocol is defined to avoid potential security issue (e.g. keystream reuse) for DAPS handover with no security key change.
    ```
  - **Chunk 5** `0b06abb5-802c-543c-bc86-bed3e87b58a2` (`TS 38.323`, `Rel-17`, `cl.5.1.5`):
    ```text
CONTEXT PATH: 5 Procedures > 5.1 PDCP entity handling > 5.1.5 PDCP entity reconfiguration
---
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

---

## `FTST-037` — `TS 38.331` (`entity_relationship` | expected `answer`)
- **Question:** In 3GPP TS 38.331 Release 17, what is a BH RLC channel and what is it used to transport?
- **Gold Expected Answer:** A BH RLC channel is an RLC channel between two nodes used to transport backhaul packets.
- **Gold Claims:**
  - `FTST-037_C1` (entailed): A BH RLC channel is an RLC channel between two nodes used to transport backhaul packets.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.331 Release 17, a BH RLC channel is defined as an RLC channel between two nodes [5e6d956a-fbd6-5ea7-81f2-348213dba4af]. It is used to transport backhaul packets [5e6d956a-fbd6-5ea7-81f2-348213dba4af].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=['5e6d956a-fbd6-5ea7-81f2-348213dba4af']`): In 3GPP TS 38.331 Release 17, a BH RLC channel is defined as an RLC channel between two nodes.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['5e6d956a-fbd6-5ea7-81f2-348213dba4af']`): It is used to transport backhaul packets.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `5e6d956a-fbd6-5ea7-81f2-348213dba4af` (`TS 38.331`, `Rel-17`, `cl.3.1`):
    ```text
CONTEXT PATH: 3 Definitions, symbols and abbreviations > 3.1 Definitions
---
[3 Definitions, symbols and abbreviations]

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
    ```
  - **Chunk 2** `06e7f99a-3c03-5685-b3b0-83c5c95eb84b` (`TS 38.331`, `Rel-18`, `cl.3.1`):
    ```text
CONTEXT PATH: 3 Definitions, symbols and abbreviations > 3.1 Definitions
---
For the purposes of the present document, the terms and definitions given in TR 21.905 [1] and the following apply. A term defined in the present document takes precedence over the definition of the same term, if any, in TR 21.905 [1].
2Rx XR UE: Two antenna port XR UE as specified in TS 38.101-1 [15].
A2X communication: A communication to support A2X services leveraging PC5 reference points, as defined in TS 23.256 [76]. A2X services are realized by various types of A2X applications, e.g., BRID or DAA.
Additional sidelink RLC bearer: If the sidelink PDCP entity is associated with two sidelink RLC entities, the additional sidelink RLC bearer is the RLC bearer configured by sl-RLC-BearerToAddModListSizeExt in sl-ConfigDedicatedNR, or sl-RLC-BearerConfigListSizeExt in SIB12 or in SidelinkPreconfigNR.
Aerial UE: UE performing Aerial UE communication, as defined in TS 38.300 [2], clause 16.18 and TS 23.256 [76].
AM MRB: An MRB associated with at least an AM RLC bearer for PTP transmission.
BH RLC channel: An RLC channel between two nodes, which is used to transport backhaul packets.
Broadcast MRB: A radio bearer configured for MBS broadcast delivery.
CEIL: Mathematical function used to 'round up' i.e. to the nearest integer having a higher or equal value.
DAPS bearer: a bearer whose radio protocols are located in both the source gNB and the target gNB during DAPS handover to use both source gNB and target gNB resources.
Data Burst: A set of multiple PDUs generated and sent by the application in a short period of time, as defined in TS 23.501 [32].
    ```
  - **Chunk 3** `e5a45926-8a97-5992-b99e-0d86a0622210` (`TS 38.331`, `Rel-18`, `cl.6.3.2`):
    ```text
CONTEXT PATH: 6 Protocol data units, formats and parameters (ASN.1) > 6.3 RRC information elements > 6.3.2 Radio resource control information elements
---
The IE BH-LogicalChannelIdentity-Ext is used to identify a logical channel between an IAB-node and its parent node.
BH-LogicalChannelIdentity-Ext information element
-- ASN1START
-- TAG-BHLOGICALCHANNELIDENTITYEXT-START
BH-LogicalChannelIdentity-Ext-r16 ::=   INTEGER (320.. maxLC-ID-Iab-r16)
-- TAG-BHLOGICALCHANNELIDENTITYEXT-STOP
-- ASN1STOP
–	BH-RLC-ChannelConfig
The IE BH-RLC-ChannelConfig is used to configure an RLC entity, a corresponding logical channel in MAC for BH RLC channel between IAB-node and its parent node.
BH-RLC-ChannelConfig information element
-- ASN1START
-- TAG-BHRLCCHANNELCONFIG-START
BH-RLC-ChannelConfig-r16::=      SEQUENCE {
bh-LogicalChannelIdentity-r16    BH-LogicalChannelIdentity-r16     OPTIONAL,   -- Cond LCH-SetupOnly
bh-RLC-ChannelID-r16             BH-RLC-ChannelID-r16,
reestablishRLC-r16               ENUMERATED {true}                 OPTIONAL,   -- Need N
rlc-Config-r16                   RLC-Config                        OPTIONAL,   -- Cond LCH-Setup
mac-LogicalChannelConfig-r16     LogicalChannelConfig              OPTIONAL,   -- Cond LCH-Setup
...
}
-- TAG-BHRLCCHANNELCONFIG-STOP
-- ASN1STOP
–	BH-RLC-ChannelID
The IE BH-RLC-ChannelID is used to identify a BH RLC channel in the link between IAB-MT of the IAB-node and IAB-DU of the parent IAB-node or IAB-donor-DU.
BH-RLC-ChannelID information element
-- ASN1START
-- TAG-BHRLCCHANNELID-START
BH-RLC-ChannelID-r16 ::=    BIT STRING (SIZE (16))
-- TAG-BHRLCCHANNELID-STOP
-- ASN1STOP
–	BSR-Config
The IE BSR-Config is used to configure buffer status reporting.
BSR-Config information element
    ```
  - **Chunk 4** `75252a7e-2421-5153-81c4-a01a99f3f97a` (`TS 38.331`, `Rel-17`, `cl.6.3.2`):
    ```text
CONTEXT PATH: 6 Protocol data units, formats and parameters (ASN.1) > 6.3 RRC information elements > 6.3.2 Radio resource control information elements
---
The IE BH-LogicalChannelIdentity-Ext is used to identify a logical channel between an IAB-node and its parent node.
BH-LogicalChannelIdentity-Ext information element
-- ASN1START
-- TAG-BHLOGICALCHANNELIDENTITYEXT-START
BH-LogicalChannelIdentity-Ext-r16 ::=   INTEGER (320.. maxLC-ID-Iab-r16)
-- TAG-BHLOGICALCHANNELIDENTITYEXT-STOP
-- ASN1STOP
–	BH-RLC-ChannelConfig
The IE BH-RLC-ChannelConfig is used to configure an RLC entity, a corresponding logical channel in MAC for BH RLC channel between IAB-node and its parent node.
BH-RLC-ChannelConfig information element
-- ASN1START
-- TAG-BHRLCCHANNELCONFIG-START
BH-RLC-ChannelConfig-r16::=      SEQUENCE {
bh-LogicalChannelIdentity-r16    BH-LogicalChannelIdentity-r16     OPTIONAL,   -- Cond LCH-SetupOnly
bh-RLC-ChannelID-r16             BH-RLC-ChannelID-r16,
reestablishRLC-r16               ENUMERATED {true}                 OPTIONAL,   -- Need N
rlc-Config-r16                   RLC-Config                        OPTIONAL,   -- Cond LCH-Setup
mac-LogicalChannelConfig-r16     LogicalChannelConfig              OPTIONAL,   -- Cond LCH-Setup
...
}
-- TAG-BHRLCCHANNELCONFIG-STOP
-- ASN1STOP
–	BH-RLC-ChannelID
The IE BH-RLC-ChannelID is used to identify a BH RLC channel in the link between IAB-MT of the IAB-node and IAB-DU of the parent IAB-node or IAB-donor-DU.
BH-RLC-ChannelID information element
-- ASN1START
-- TAG-BHRLCCHANNELID-START
BH-RLC-ChannelID-r16 ::=    BIT STRING (SIZE (16))
-- TAG-BHRLCCHANNELID-STOP
-- ASN1STOP
–	BSR-Config
The IE BSR-Config is used to configure buffer status reporting.
BSR-Config information element
    ```
  - **Chunk 5** `9fb43964-bc50-5450-864e-04efe169aa82` (`TS 38.331`, `Rel-17`, `cl.6.3.2`):
    ```text
CONTEXT PATH: 6 Protocol data units, formats and parameters (ASN.1) > 6.3 RRC information elements > 6.3.2 Radio resource control information elements
---
–	LogicalChannelIdentity
The IE LogicalChannelIdentity is used to identify one logical channel (LogicalChannelConfig) and the corresponding RLC bearer (RLC-BearerConfig) or BH RLC channel (BH-RLC-ChannelConfig) or Uu Relay RLC channel (Uu-RelayRLC-ChannelConfig) or PC5 Relay RLC channel (SL-RLC-ChannelConfigPC5).
LogicalChannelIdentity information element
-- ASN1START
-- TAG-LOGICALCHANNELIDENTITY-START
LogicalChannelIdentity ::=          INTEGER (1..maxLC-ID)
-- TAG-LOGICALCHANNELIDENTITY-STOP
-- ASN1STOP
–	LTE-NeighCellsCRS-AssistInfoList
The IE LTE-NeighCellsCRS-AssistInfoList-r17 is used to provide configuration information of neighbour LTE cells to assist the UE to perform CRS interference mitigation (CRS-IM) in scenarios with overlapping spectrum for LTE and NR.
LTE-NeighCellsCRS-AssistInfoList information element
-- ASN1START
-- TAG-LTE-NEIGHCELLSCRS-ASSISTINFOLIST-START
LTE-NeighCellsCRS-AssistInfoList-r17 ::= SEQUENCE (SIZE (1..maxNrofCRS-IM-InterfCell-r17)) OF LTE-NeighCellsCRS-AssistInfo-r17
LTE-NeighCellsCRS-AssistInfo-r17 ::=     SEQUENCE {
neighCarrierBandwidthDL-r17              ENUMERATED {n6, n15, n25, n50, n75, n100, spare2, spare1}   OPTIONAL,   -- Cond CRS-IM
neighCarrierFreqDL-r17                   INTEGER (0..16383)                                          OPTIONAL,   -- Need S
neighCellId-r17                          EUTRA-PhysCellId                                            OPTIONAL,   -- Need S
neighCRS-muting-r17                      ENUMERATED {enabled}                                        OPTIONAL,   -- Need R
    ```

---

## `FTST-038` — `TS 38.211` (`numeric_parameter` | expected `answer`)
- **Question:** In 3GPP TS 38.211 Release 17, what starting antenna port numbers are defined for PUCCH and SRS/PUSCH, and which antenna port is defined for PRACH in the uplink?
- **Gold Expected Answer:** Uplink antenna ports starting with 2000 are defined for PUCCH. Uplink antenna ports starting with 1000 are defined for SRS and PUSCH. Uplink antenna port 4000 is defined for PRACH.
- **Gold Claims:**
  - `FTST-038_C1` (entailed): Uplink antenna ports starting with 2000 are defined for PUCCH.
  - `FTST-038_C2` (entailed): Uplink antenna ports starting with 1000 are defined for SRS and PUSCH.
  - `FTST-038_C3` (entailed): Uplink antenna port 4000 is defined for PRACH.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > According to 3GPP TS 38.211 Release 17 (Clause 6.2), the following antenna ports are defined for the uplink: antenna ports starting with 2000 for PUCCH, antenna ports starting with 1000 for SRS and PUSCH, and antenna port 4000 for PRACH [6efad00c-b7b6-5add-86b9-343f3b406b86]. Additionally, antenna ports starting with 0 are defined for demodulation reference signals for PUSCH [6efad00c-b7b6-5add-86b9-343f3b406b86].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=['6efad00c-b7b6-5add-86b9-343f3b406b86']`): According to 3GPP TS 38.211 Release 17 (Clause 6.2), the following antenna ports are defined for the uplink: antenna ports starting with 2000 for PUCCH, antenna ports starting with 1000 for SRS and PUSCH, and antenna port 4000 for PRACH.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['6efad00c-b7b6-5add-86b9-343f3b406b86']`): Additionally, antenna ports starting with 0 are defined for demodulation reference signals for PUSCH.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `a2931e74-2c63-5c87-8054-3dddeafa3586` (`TS 38.211`, `Rel-18`, `cl.5.3.1`):
    ```text
CONTEXT PATH: 5 Generic functions > 5.3 OFDM baseband signal generation > 5.3.1 OFDM baseband signal generation for all channels except PRACH and RIM-RS
---
[5.3 OFDM baseband signal generation]

The time-continuous signal  on antenna port  and subcarrier spacing configuration  for OFDM symbol  in a subframe for any physical channel or signal except PRACH is defined by
where  at the start of the subframe,
and
-	 is given by clause 4.2;
-	 is the subcarrier spacing configuration;
-	 is the largest  value among the subcarrier spacing configurations by scs-SpecificCarrierList for each of uplink and downlink and by sl-SCS-SpecificCarrierList for sidelink.
The starting position of OFDM symbol  for subcarrier spacing configuration  in a subframe is given by
In case of cyclic prefix extension of the first OFDM symbol  allocated for PUSCH, SRS, PUCCH, PSCCH/PSSCH, PSFCH, or S-SS/PSBCH block transmission, the time-continuous signal  for the interval  preceding the first OFDM symbol for PUSCH, SRS, PUCCH, PSCCH/PSSCH, PSFCH, or S-SS/PSBCH block is given by
where  refers to the signal in the previous subframe and
-	for dynamically scheduled PUSCH, SRS, and PUCCH transmissions
where  is given by Table 5.3.1-1 with  for ,  for , and  and  given by the higher-layer parameters cp-ExtensionC2 and cp-ExtensionC3, respectively, and  given by clause 4.3.1. For contention-based random access, or in absence of higher-layer configuration of  and , the value of shall be set to the largest integer fulfilling  for each of the values of . Text is applied to the first UL transmission scheduled by the scheduling DCI.
-	for a PUSCH transmission using configured grant
where   is given by Table 5.3.1-2 with the index  given by the procedure in [6, TS 38.214].
    ```
  - **Chunk 2** `c7820710-f781-5a7f-bb72-602d98e0ca1b` (`TS 38.211`, `Rel-18`, `cl.5.3.2`):
    ```text
CONTEXT PATH: 5 Generic functions > 5.3 OFDM baseband signal generation > 5.3.2 OFDM baseband signal generation for PRACH
---
-	 is the number of resource blocks occupied and is given by the parameter allocation expressed in number of RBs for PUSCH in Table 6.3.3.2-1.
-	 is the start CRB index of uplink RB set  corresponding to the quantity . The UE assumes that the RB set is defined as when the UE is not provided IntraCellGuardBandsPerSCS for an UL carrier as described in Clause 7 of [6, TS 38.214]
-	 is the index of the RB set which contains the lowest PRACH transmission occasion in frequency domain indicated by . The UE may assume that  is configured such that each PRACH transmission occasion is fully contained within an RB set.
-	 and  are given by clause 6.3.3
-	 where
-	for ,
-	for kHz,  is the number of times the interval  overlaps with either time instance 0 or time instance  in a subframe
The starting position  of the PRACH preamble in a subframe (for ) or in a 60 kHz slot (for kHz) is given by
where
-	the subframe or 60 kHz slot is assumed to start at ;
-	a timing advance value  shall be assumed;
-	 and  are given by clause 5.3.1;
-	 shall be assumed for  kHz, otherwise the value of  corresponds to  kHz and the symbol position  is given by
where
-	 is given by the parameter "starting symbol" in Tables 6.3.3.2-2 to 6.3.3.2-4;
-	 is the PRACH transmission occasion within the PRACH slot, numbered in increasing order from 0 to  within a RACH slot where  is given Tables 6.3.3.2-2 to 6.3.3.2-4 for  and fixed to 1 for ;
-	 is given by Tables 6.3.3.2-2 to 6.3.3.2-4;
-	 is given by
-	if  kHz, then
    ```
  - **Chunk 3** `00406770-57ff-5099-94d0-f92fca76ff5e` (`TS 38.211`, `Rel-17`, `cl.5.3.2`):
    ```text
CONTEXT PATH: 5 Generic functions > 5.3 OFDM baseband signal generation > 5.3.2 OFDM baseband signal generation for PRACH
---
-	 is the start CRB index of uplink RB set  corresponding to the quantity . The UE assumes that the RB set is defined as when the UE is not provided IntraCellGuardBandsPerSCS for an UL carrier as described in Clause 7 of [6, TS 38.214]
-	 is the index of the RB set which contains the lowest PRACH transmission occasion in frequency domain indicated by . The UE may assume that  is configured such that each PRACH transmission occasion is fully contained within an RB set.
-	 and  are given by clause 6.3.3
-	 where
-	for ,
-	for kHz,  is the number of times the interval  overlaps with either time instance 0 or time instance  in a subframe
The starting position  of the PRACH preamble in a subframe (for ) or in a 60 kHz slot (for kHz) is given by
where
-	the subframe or 60 kHz slot is assumed to start at ;
-	a timing advance value  shall be assumed;
-	 and  are given by clause 5.3.1;
-	 shall be assumed for  kHz, otherwise the value of  corresponds to  kHz and the symbol position  is given by
where
-	 is given by the parameter "starting symbol" in Tables 6.3.3.2-2 to 6.3.3.2-4;
-	 is the PRACH transmission occasion within the PRACH slot, numbered in increasing order from 0 to  within a RACH slot where  is given Tables 6.3.3.2-2 to 6.3.3.2-4 for  and fixed to 1 for ;
-	 is given by Tables 6.3.3.2-2 to 6.3.3.2-4;
-	 is given by
-	if  kHz, then
-	if  kHz and either of "Number of PRACH slots within a subframe" in Tables 6.3.3.2-2 to 6.3.3.2-3 or "Number of PRACH slots within a 60 kHz slot" in Table 6.3.3.2-4 is equal to 1, then , otherwise
-	if  kHz and
    ```
  - **Chunk 4** `8f7028fa-ab85-57cb-a0e4-0b3878a06353` (`TS 38.211`, `Rel-18`, `cl.6.2`):
    ```text
CONTEXT PATH: 6 Uplink > 6.2 Physical resources
---
The frame structure and physical resources the UE shall use when transmitting in the uplink transmissions are defined in Clause 4.
The following antenna ports are defined for the uplink:
-	Antenna ports starting with 0 for demodulation reference signals for PUSCH
-	Antenna ports starting with 1000 for SRS, PUSCH
-	Antenna ports starting with 2000 for PUCCH
-	Antenna port 4000 for PRACH
If PUSCH repetition Type B as described in clause 6.1 of [6, TS38.214] is applied to a physical channel, the UE transmission shall be such that the channel over which a symbol on the antenna port used for uplink transmission is conveyed can be inferred from the channel over which another symbol on the same antenna port is conveyed if the two symbols correspond to the same actual repetition of a PUSCH transmission with repetition Type B.
If intra-slot frequency hopping is not enabled for a physical channel and PUSCH repetition Type B is not applied to the physical channel, the UE transmission shall be such that the channel over which a symbol on the antenna port used for uplink transmission is conveyed can be inferred from the channel over which another symbol on the same antenna port is conveyed if the two symbols correspond to the same slot.
    ```
  - **Chunk 5** `6efad00c-b7b6-5add-86b9-343f3b406b86` (`TS 38.211`, `Rel-17`, `cl.6.2`):
    ```text
CONTEXT PATH: 6 Uplink > 6.2 Physical resources
---
The frame structure and physical resources the UE shall use when transmitting in the uplink transmissions are defined in Clause 4.
The following antenna ports are defined for the uplink:
-	Antenna ports starting with 0 for demodulation reference signals for PUSCH
-	Antenna ports starting with 1000 for SRS, PUSCH
-	Antenna ports starting with 2000 for PUCCH
-	Antenna port 4000 for PRACH
If PUSCH repetition Type B as described in clause 6.1 of [6, TS38.214] is applied to a physical channel, the UE transmission shall be such that the channel over which a symbol on the antenna port used for uplink transmission is conveyed can be inferred from the channel over which another symbol on the same antenna port is conveyed if the two symbols correspond to the same actual repetition of a PUSCH transmission with repetition Type B.
If intra-slot frequency hopping is not enabled for a physical channel and PUSCH repetition Type B is not applied to the physical channel, the UE transmission shall be such that the channel over which a symbol on the antenna port used for uplink transmission is conveyed can be inferred from the channel over which another symbol on the same antenna port is conveyed if the two symbols correspond to the same slot.
    ```

---

## `FTST-039` — `TS 38.212` (`direct_factual` | expected `answer`)
- **Question:** In 3GPP TS 38.212 Release 17, for HARQ-ACK transmission on PUSCH not using repetition Type B with UL-SCH, and with numberOfSlotsTBoMS absent or equal to 1 in the DCI-indicated allocation row, in what unit is the scheduled PUSCH bandwidth expressed in the coded modulation symbol determination?
- **Gold Expected Answer:** For the HARQ-ACK coded modulation symbol determination on PUSCH not using repetition Type B with UL-SCH, when numberOfSlotsTBoMS is absent from the allocation table or equals 1 in the DCI-indicated row, the scheduled PUSCH bandwidth is expressed as a number of subcarriers.
- **Gold Claims:**
  - `FTST-039_C1` (entailed): For the HARQ-ACK coded modulation symbol determination on PUSCH not using repetition Type B with UL-SCH, when numberOfSlotsTBoMS is absent from the allocation table or equals 1 in the DCI-indicated row, the scheduled PUSCH bandwidth is expressed as a number of subcarriers.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.212 Release 17, for HARQ-ACK transmission on PUSCH not using repetition type B with UL-SCH and with numberOfSlotsTBoMS absent or equal to 1 in the DCI-indicated allocation row, the scheduled PUSCH bandwidth is expressed as a number of subcarriers [f4543c7a-4da2-5e7e-9799-0532a2392906].
- **Extracted Claims (`legacy_v2`, count=`1`):**
  - **`C1`** (`cits=['f4543c7a-4da2-5e7e-9799-0532a2392906']`): In 3GPP TS 38.212 Release 17, for HARQ-ACK transmission on PUSCH not using repetition type B with UL-SCH and with numberOfSlotsTBoMS absent or equal to 1 in the DCI-indicated allocation row, the scheduled PUSCH bandwidth is expressed as a number of subcarriers.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `f4543c7a-4da2-5e7e-9799-0532a2392906` (`TS 38.212`, `Rel-17`, `cl.6.3.2.4.1.1`):
    ```text
CONTEXT PATH: 6 Uplink transport channels and control information > 6.3 Uplink control information > 6.3.2 Uplink control information on PUSCH > 6.3.2.4 Rate matching > 6.3.2.4.1 UCI encoded by Polar code > 6.3.2.4.1.1 HARQ-ACK
---
[6.3.2.4.1 UCI encoded by Polar code]
[6.3.2.4 Rate matching]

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
    ```
  - **Chunk 2** `93658b30-a578-555d-a47a-618346da1830` (`TS 38.212`, `Rel-17`, `cl.6.3.2.4.1.2`):
    ```text
CONTEXT PATH: 6 Uplink transport channels and control information > 6.3 Uplink control information > 6.3.2 Uplink control information on PUSCH > 6.3.2.4 Rate matching > 6.3.2.4.1 UCI encoded by Polar code > 6.3.2.4.1.2 CSI part 1
---
For CSI part 1 transmission on PUSCH not using repetition type B with UL-SCH and if numberOfSlotsTBoMS is not present in the resource allocation table, or if numberOfSlotsTBoMS is present in the resource allocation table and the value of numberOfSlotsTBoMS in the row indicated by the Time domain resource assignment field in DCI is equal to 1, the number of coded modulation symbols per layer for CSI part 1 transmission, denoted as , is determined as follows:
where
-	 is the number of bits for CSI part 1;
-	if , ; otherwise  is the number of CRC bits for CSI part 1 determined according to Clause 6.3.1.2.1;
-	;
-	 is the number of code blocks for UL-SCH of the PUSCH transmission;
-	if the DCI format scheduling the PUSCH transmission includes a CBGTI field indicating that the UE shall not transmit the -th code block, =0; otherwise, is the -th code block size for UL-SCH of the PUSCH transmission;
-	 is the scheduled bandwidth of the PUSCH transmission, expressed as a number of subcarriers;
-	 is the number of subcarriers in OFDM symbol  that carries PTRS, in the PUSCH transmission;
    ```
  - **Chunk 3** `0711f73c-b405-5e4d-8a11-8164eecad495` (`TS 38.212`, `Rel-18`, `cl.6.3.2.4.1.2`):
    ```text
CONTEXT PATH: 6 Uplink transport channels and control information > 6.3 Uplink control information > 6.3.2 Uplink control information on PUSCH > 6.3.2.4 Rate matching > 6.3.2.4.1 UCI encoded by Polar code > 6.3.2.4.1.2 CSI part 1
---
For CSI part 1 transmission on PUSCH not using repetition type B with UL-SCH and if numberOfSlotsTBoMS is not present in the resource allocation table, or if numberOfSlotsTBoMS is present in the resource allocation table and the value of numberOfSlotsTBoMS in the row indicated by the Time domain resource assignment field in DCI is equal to 1, the number of coded modulation symbols per layer for CSI part 1 transmission, denoted as , is determined as follows:
where
-	 is the number of bits for CSI part 1;
-	if , ; otherwise  is the number of CRC bits for CSI part 1 determined according to Clause 6.3.1.2.1;
-	;
-	 is the number of code blocks for UL-SCH of the PUSCH transmission;
-	if the DCI format scheduling the PUSCH transmission includes a CBGTI field indicating that the UE shall not transmit the -th code block, =0; otherwise, is the -th code block size for UL-SCH of the PUSCH transmission;
-	 is the scheduled bandwidth of the PUSCH transmission, expressed as a number of subcarriers;
-	 is the number of subcarriers in OFDM symbol  that carries PTRS, in the PUSCH transmission;
    ```
  - **Chunk 4** `0de6038e-e866-5e2b-8991-b482175a2932` (`TS 38.212`, `Rel-18`, `cl.6.3.2.4.1.5`):
    ```text
CONTEXT PATH: 6 Uplink transport channels and control information > 6.3 Uplink control information > 6.3.2 Uplink control information on PUSCH > 6.3.2.4 Rate matching > 6.3.2.4.1 UCI encoded by Polar code > 6.3.2.4.1.5 HARQ-ACK and CG-UCI
---
For HARQ-ACK and CG-UCI transmission on PUSCH with UL-SCH and if numberOfSlotsTBoMS is not present in the resource allocation table, or if numberOfSlotsTBoMS is present in the resource allocation table and the value of numberOfSlotsTBoMS in the row indicated by the Time domain resource assignment field in DCI is equal to 1, the number of coded modulation symbols per layer for HARQ-ACK and CG-UCI transmission, denoted as , is determined as follows:
where
-	 is the number of HARQ-ACK bits;
-	 is the number of CG-UCI bits;
-	if , ; otherwise  is the number of CRC bits for HARQ-ACK and CG-UCI determined according to Clause 6.3.1.2.1;
-	;
-	 is the number of code blocks for UL-SCH of the PUSCH transmission;
-	 is the r-th code block size for UL-SCH of the PUSCH transmission;
-	 is the scheduled bandwidth of the PUSCH transmission, expressed as a number of subcarriers;
-	 is the number of subcarriers in OFDM symbol l that carries PTRS, in the PUSCH transmission;
-	 is the number of resource elements that can be used for transmission of UCI in OFDM symbol l, for =0,1,2,…, , in the PUSCH transmission and  is the total number of OFDM symbols of the PUSCH, including all OFDM symbols used for DMRS;
-	for any OFDM symbol that carries DMRS of the PUSCH, ;
-	for any OFDM symbol that does not carry DMRS of the PUSCH, ;
-	 is configured by higher layer parameter scaling;
-	 is the symbol index of the first OFDM symbol that does not carry DMRS of the PUSCH, after the first DMRS symbol(s), in the PUSCH transmission.
    ```
  - **Chunk 5** `e8b57863-b9bd-5b9a-bcd5-a58d630fbbb4` (`TS 38.212`, `Rel-17`, `cl.6.3.2.4.1.5`):
    ```text
CONTEXT PATH: 6 Uplink transport channels and control information > 6.3 Uplink control information > 6.3.2 Uplink control information on PUSCH > 6.3.2.4 Rate matching > 6.3.2.4.1 UCI encoded by Polar code > 6.3.2.4.1.5 HARQ-ACK and CG-UCI
---
For HARQ-ACK and CG-UCI transmission on PUSCH with UL-SCH and if numberOfSlotsTBoMS is not present in the resource allocation table, or if numberOfSlotsTBoMS is present in the resource allocation table and the value of numberOfSlotsTBoMS in the row indicated by the Time domain resource assignment field in DCI is equal to 1, the number of coded modulation symbols per layer for HARQ-ACK and CG-UCI transmission, denoted as , is determined as follows:
where
-	 is the number of HARQ-ACK bits;
-	 is the number of CG-UCI bits;
-	if , ; otherwise  is the number of CRC bits for HARQ-ACK and CG-UCI determined according to Clause 6.3.1.2.1;
-	;
-	 is the number of code blocks for UL-SCH of the PUSCH transmission;
-	 is the r-th code block size for UL-SCH of the PUSCH transmission;
-	 is the scheduled bandwidth of the PUSCH transmission, expressed as a number of subcarriers;
-	 is the number of subcarriers in OFDM symbol l that carries PTRS, in the PUSCH transmission;
-	 is the number of resource elements that can be used for transmission of UCI in OFDM symbol l, for =0,1,2,…, , in the PUSCH transmission and  is the total number of OFDM symbols of the PUSCH, including all OFDM symbols used for DMRS;
-	for any OFDM symbol that carries DMRS of the PUSCH, ;
-	for any OFDM symbol that does not carry DMRS of the PUSCH, ;
-	 is configured by higher layer parameter scaling;
-	 is the symbol index of the first OFDM symbol that does not carry DMRS of the PUSCH, after the first DMRS symbol(s), in the PUSCH transmission.
    ```

---

## `FTST-040` — `TS 38.213` (`conditional_requirement` | expected `answer`)
- **Question:** In 3GPP TS 38.213 Release 17, when the UE applies clause 7.2 PUCCH procedures for the secondary PUCCH group, what does primary cell refer to, and which codebook parameter replaces pdsch-HARQ-ACK-Codebook if provided?
- **Gold Expected Answer:** When clause 7.2 PUCCH procedures are applied for the secondary PUCCH group, the term primary cell refers to the PUCCH-SCell of that group. When clause 7.2 PUCCH procedures are applied for the secondary PUCCH group, pdsch-HARQ-ACK-Codebook is replaced by pdsch-HARQ-ACK-Codebook-secondaryPUCCHgroup-r16 if the latter is provided.
- **Gold Claims:**
  - `FTST-040_C1` (entailed): When clause 7.2 PUCCH procedures are applied for the secondary PUCCH group, the term primary cell refers to the PUCCH-SCell of that group.
  - `FTST-040_C2` (entailed): When clause 7.2 PUCCH procedures are applied for the secondary PUCCH group, pdsch-HARQ-ACK-Codebook is replaced by pdsch-HARQ-ACK-Codebook-secondaryPUCCHgroup-r16 if the latter is provided.
- **Generated Answer (`gemini-3.5-flash-lite`, prompt `constrained_v3`):**
  > In 3GPP TS 38.213 Release 17, when the UE applies clause 7.2 PUCCH procedures for the secondary PUCCH group, the term 'primary cell' refers to the PUCCH-SCell of the secondary PUCCH group [9d1da5d2-92bf-5c73-bc9d-87ea579f4855]. If provided, pdsch-HARQ-ACK-Codebook is replaced by pdsch-HARQ-ACK-Codebook-secondaryPUCCHgroup-r16 [9d1da5d2-92bf-5c73-bc9d-87ea579f4855].
- **Extracted Claims (`legacy_v2`, count=`2`):**
  - **`C1`** (`cits=['9d1da5d2-92bf-5c73-bc9d-87ea579f4855']`): In 3GPP TS 38.213 Release 17, when the UE applies clause 7.2 PUCCH procedures for the secondary PUCCH group, the term 'primary cell' refers to the PUCCH-SCell of the secondary PUCCH group.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
  - **`C2`** (`cits=['9d1da5d2-92bf-5c73-bc9d-87ea579f4855']`): If provided, pdsch-HARQ-ACK-Codebook is replaced by pdsch-HARQ-ACK-Codebook-secondaryPUCCHgroup-r16.
    - Labels: `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **Retrieved Evidence Chunks (`selected_evidence`):**
  - **Chunk 1** `42d04bfa-001e-50c5-b8e6-3ee49755633e` (`TS 38.213`, `Rel-17`, `cl.9`):
    ```text
CONTEXT PATH: 9 UE procedure for reporting control information
---
-	When the procedures are applied for secondary PUCCH group, the terms 'secondary cell', 'secondary cells', 'serving cell', 'serving cells' in this clause refer to secondary cell, secondary cells (not including the PUCCH-SCell), serving cell, serving cells belonging to the secondary PUCCH group respectively. The term 'primary cell' in this clause refers to the PUCCH-SCell of the secondary PUCCH group. If pdsch-HARQ-ACK-Codebook-secondaryPUCCHgroup-r16 is provided, pdsch-HARQ-ACK-Codebook is replaced by pdsch-HARQ-ACK-Codebook-secondaryPUCCHgroup-r16. If harq-ACK-SpatialBundlingPUCCH-secondaryPUCCHgroup is provided, harq-ACK-SpatialBundlingPUCCH is replaced by harq-ACK-SpatialBundlingPUCCH-secondaryPUCCHgroup. If harq-ACK-SpatialBundlingPUSCH-secondaryPUCCHgroup is provided, harq-ACK-SpatialBundlingPUSCH is replaced by harq-ACK-SpatialBundlingPUSCH-secondaryPUCCHgroup. If uci-MuxWithDiffPrioSecondaryPUCCHgroup is provided, uci-MuxWithDiffPrio is replaced by uci-MuxWithDiffPrioSecondaryPUCCHgroup. If simultaneousPUCCH-PUSCH-secondaryPUCCHgroup is provided, simultaneousPUCCH-PUSCH is replaced by simultaneousPUCCH-PUSCH-SecondaryPUCCHgroup. If simultaneousPUCCH-PUSCH-SamePriority-secondaryPUCCHgroup is provided, simultaneousPUCCH-PUSCH-SamePriority is replaced by simultaneousPUCCH-PUSCH- SamePriority-SecondaryPUCCHgroup. If pucch-sSCellSecondaryPUCCHgroup is provided, pucch-sSCell is replaced by pucch-sSCellSecondaryPUCCHgroup. If pucch-sSCellPatternSecondaryPUCCHgroup is provided, pucch-sSCellPattern is replaced by pucch-sSCellPatternSecondaryPUCCHgroup.
    ```
  - **Chunk 2** `d41c444f-115b-550d-8810-88e5714c51cd` (`TS 38.213`, `Rel-18`, `cl.9`):
    ```text
CONTEXT PATH: 9 UE procedure for reporting control information
---
-	When the procedures are applied for secondary PUCCH group, the terms 'secondary cell', 'secondary cells', 'serving cell', 'serving cells' in this clause refer to secondary cell, secondary cells (not including the PUCCH-SCell), serving cell, serving cells belonging to the secondary PUCCH group respectively. The term 'primary cell' in this clause refers to the PUCCH-SCell of the secondary PUCCH group. If pdsch-HARQ-ACK-Codebook-secondaryPUCCHgroup-r16 is provided, pdsch-HARQ-ACK-Codebook is replaced by pdsch-HARQ-ACK-Codebook-secondaryPUCCHgroup-r16. If harq-ACK-SpatialBundlingPUCCH-secondaryPUCCHgroup is provided, harq-ACK-SpatialBundlingPUCCH is replaced by harq-ACK-SpatialBundlingPUCCH-secondaryPUCCHgroup. If harq-ACK-SpatialBundlingPUSCH-secondaryPUCCHgroup is provided, harq-ACK-SpatialBundlingPUSCH is replaced by harq-ACK-SpatialBundlingPUSCH-secondaryPUCCHgroup. If uci-MuxWithDiffPrioSecondaryPUCCHgroup is provided, uci-MuxWithDiffPrio is replaced by uci-MuxWithDiffPrioSecondaryPUCCHgroup. If simultaneousPUCCH-PUSCH-secondaryPUCCHgroup is provided, simultaneousPUCCH-PUSCH is replaced by simultaneousPUCCH-PUSCH-SecondaryPUCCHgroup. If simultaneousPUCCH-PUSCH-SamePriority-secondaryPUCCHgroup is provided, simultaneousPUCCH-PUSCH-SamePriority is replaced by simultaneousPUCCH-PUSCH- SamePriority-SecondaryPUCCHgroup. If pucch-sSCellSecondaryPUCCHgroup is provided, pucch-sSCell is replaced by pucch-sSCellSecondaryPUCCHgroup. If pucch-sSCellPatternSecondaryPUCCHgroup is provided, pucch-sSCellPattern is replaced by pucch-sSCellPatternSecondaryPUCCHgroup.
    ```
  - **Chunk 3** `56e74f12-aae8-5ede-a83a-3e54c7271e4d` (`TS 38.213`, `Rel-18`, `cl.7.2`):
    ```text
CONTEXT PATH: 7 Uplink Power control > 7.2 Physical uplink control channel
---
If the UE is configured with a SCG, the UE shall apply the procedures described in this clause for both MCG and SCG.
-	When the procedures are applied for MCG, the term 'serving cell' in this clause refers to serving cell belonging to the MCG.
-	When the procedures are applied for SCG, the term 'serving cell' in this clause refers to serving cell belonging to the SCG. The term 'primary cell' in this clause refers to the PSCell of the SCG.
If the UE is configured with a PUCCH-SCell, the UE shall apply the procedures described in this clause for both primary PUCCH group and secondary PUCCH group.
-	When the procedures are applied for the primary PUCCH group, the term 'serving cell' in this clause refers to serving cell belonging to the primary PUCCH group.
-	When the procedures are applied for the secondary PUCCH group, the term 'serving cell' in this clause refers to serving cell belonging to the secondary PUCCH group. The term 'primary cell' in this clause refers to the PUCCH-SCell of the secondary PUCCH group. If pdsch-HARQ-ACK-Codebook-secondaryPUCCHgroup-r16 is provided, pdsch-HARQ-ACK-Codebook is replaced by pdsch-HARQ-ACK-Codebook-secondaryPUCCHgroup-r16.
For unpaired spectrum operation, if the UE is provided a PUCCH-sSCell by pucch-sSCell as described in clause 9.A, the UE shall apply the procedures described in this clause for both the primary cell and the PUCCH-sSCell.
    ```
  - **Chunk 4** `9d1da5d2-92bf-5c73-bc9d-87ea579f4855` (`TS 38.213`, `Rel-17`, `cl.7.2`):
    ```text
CONTEXT PATH: 7 Uplink Power control > 7.2 Physical uplink control channel
---
If the UE is configured with a SCG, the UE shall apply the procedures described in this clause for both MCG and SCG.
-	When the procedures are applied for MCG, the term 'serving cell' in this clause refers to serving cell belonging to the MCG.
-	When the procedures are applied for SCG, the term 'serving cell' in this clause refers to serving cell belonging to the SCG. The term 'primary cell' in this clause refers to the PSCell of the SCG. 
If the UE is configured with a PUCCH-SCell, the UE shall apply the procedures described in this clause for both primary PUCCH group and secondary PUCCH group.
-	When the procedures are applied for the primary PUCCH group, the term 'serving cell' in this clause refers to serving cell belonging to the primary PUCCH group.
-	When the procedures are applied for the secondary PUCCH group, the term 'serving cell' in this clause refers to serving cell belonging to the secondary PUCCH group. The term 'primary cell' in this clause refers to the PUCCH-SCell of the secondary PUCCH group. If pdsch-HARQ-ACK-Codebook-secondaryPUCCHgroup-r16 is provided, pdsch-HARQ-ACK-Codebook is replaced by pdsch-HARQ-ACK-Codebook-secondaryPUCCHgroup-r16.
For unpaired spectrum operation, if the UE is provided a PUCCH-sSCell by pucch-sSCell as described in clause 9.A, the UE shall apply the procedures described in this clause for both the primary cell and the PUCCH-sSCell.
    ```
  - **Chunk 5** `ad75abac-deb2-56da-a3cd-366ea64d7d05` (`TS 38.213`, `Rel-17`, `cl.9.1.2`):
    ```text
CONTEXT PATH: 9 UE procedure for reporting control information > 9.1 HARQ-ACK codebook determination > 9.1.2 Type-1 HARQ-ACK codebook determination
---
-	from DL slot  to DL slot , if  is provided by pdsch-AggregationFactor or pdsch-AggregationFactor-r16 [6, TS 38.214], or
-	from DL slot  to DL slot , if the time domain resource assignment field in the DCI format scheduling the PDSCH reception indicates an entry containing repetitionNumber, or
-	in DL slot , otherwise
only in a HARQ-ACK codebook that the UE includes in a PUCCH or PUSCH transmission in slot , where  is
-	an UL slot overlapping with the end of the PDSCH reception in DL slot  if the UE is provided subslotLengthForPUCCH for the HARQ-ACK codebook
-	the UL slot is on the primary cell if the UE is provided pucch-sSCellPattern; otherwise, the UL slot is on the serving cell of the PUCCH transmission
-	the last UL slot for PUCCH transmission overlapping with DL slot  if the UE is not provided subslotLengthForPUCCH for the HARQ-ACK codebook
-	the last UL slot is on the primary cell if the UE is provided pucch-sSCellPattern; otherwise, the last UL slot is on the serving cell of the PUCCH transmission
and  is a number of slots indicated by the PDSCH-to-HARQ_feedback timing indicator field in a corresponding DCI format, or provided by dl-DataToUL-ACK or dl-DataToUL-ACK-r16 or dl-DataToUL-ACK-DCI-1-2 or dl-DataToUL-ACK-r17 or dl-DataToUL-ACK-v1700 or dl-DataToUL-ACK-DCI-1-2-r17 if the PDSCH-to-HARQ_feedback timing indicator field is not present in the DCI format. If the UE reports HARQ-ACK information for the PDSCH reception in a slot other than slot , the UE sets a value for each corresponding HARQ-ACK information bit to NACK.
    ```

---
