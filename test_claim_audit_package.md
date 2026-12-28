# Blind Held-Out Test Claim-Audit Package (`126` Generated Claims across `30` Verified Test Questions)

> **Blind Review Rule:** This package contains **zero** verifier predictions (`E1`–`E5`, NLI scores, or deterministic checks). All extracted RAG claims are strictly **`draft_unverified`**. Judge each claim strictly against the **Verified Gold Reference** and **Retrieved Evidence Chunks** below.

## Permitted Claim-Audit Values (`research/evaluation/claim_audit.py` & `annotation_guidelines.md` Section 8)

| Field | Permitted Values | Meaning |
|---|---|---|
| `factually_correct` | `true` \| `false` \| `unknown` | Is the claim factually true per the verified 3GPP spec? Use `unknown` if it cannot be independently verified; `unknown` is excluded from the binary denominator and never counted as correct. |
| `retrieved_evidence_supported` | `entailed`, `contradicted`, `not_stated`, `partially_supported`, `ambiguous` | Does the **retrieved evidence** (Section 2 below) support, contradict, or omit this claim? |
| `citation_supported` | `true` \| `false` | Do the claim inline citations `[chunk_id]` actually support the claim? (`false` if uncited or cited chunk omits essential conditions/attribution.) |
| `completeness_tag` | `essential_gold_match`, `auxiliary`, `unexpected_extra` | `essential_gold_match`: matches a verified gold claim; `auxiliary`: true extra context OR incomplete partial gold match (conservative); `unexpected_extra`: unrequested/off-target or wrong claim. |
| `matched_gold_claim_id` | `"Q-xxx_Cy"` \| `null` | Set to the matching gold claim ID when `completeness_tag == "essential_gold_match"`, else `null`. |
| `annotation_status` | `draft_unverified` \| `verified` | Set to `verified` after human review. |
| `annotated_by` | `"pragyan"` | Human reviewer identifier (never an LLM name). |

---

## Q-021 (2 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** According to 3GPP TS 38.331 Release 17 clause 5.2.2.1, which RRC states does the System Information (SI) acquisition procedure apply to, and which SIB must an MBS-broadcast-capable UE receiving or interested in MBS broadcast services maintain regardless of RRC state?
- **Verified Expected Answer:** The SI acquisition procedure applies to UEs in RRC_IDLE, RRC_INACTIVE, and RRC_CONNECTED. A UE capable of MBS broadcast that is receiving or interested to receive MBS broadcast service(s) via a broadcast MRB shall ensure having a valid version of SIB20 regardless of its RRC state.
- **Expected Behavior / Sufficiency:** `answer` / `sufficient`
- **Verified Gold Claims:**
  - `Q-021_C1` (`entailed`, `cl.5.2.2.1`, `Rel-17`): The System Information acquisition procedure applies to UEs in RRC_IDLE, RRC_INACTIVE, and RRC_CONNECTED.
  - `Q-021_C2` (`entailed`, `cl.5.2.2.1`, `Rel-17`): A UE capable of MBS broadcast that is receiving or interested to receive MBS broadcast service(s) via a broadcast MRB shall ensure having a valid version of SIB20 regardless of RRC state.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> According to 3GPP TS 38.331 Release 17 clause 5.2.2.1, the System Information (SI) acquisition procedure applies to UEs in the following RRC states: RRC_IDLE, RRC_INACTIVE, and RRC_CONNECTED [54ef099f-24ed-541f-95fa-a32199f166cb]. Furthermore, an MBS-broadcast-capable UE that is receiving or interested in receiving MBS broadcast service(s) via a broadcast MRB must ensure it maintains a valid version of SIB20 regardless of the RRC state it is in [54ef099f-24ed-541f-95fa-a32199f166cb].

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=54ef099f-24ed-541f-95fa-a32199f166cb` | `TS 38.331` | `Rel-17` | `cl.5.2.2.1`
    ```text
    CONTEXT PATH: 5 Procedures > 5.2 System information > 5.2.2 System information acquisition > 5.2.2.1 General UE requirements
    ---
    [5.2.2 System information acquisition]
    
    
    Figure 5.2.2.1-1: System information acquisition
    The UE applies the SI acquisition procedure to acquire the AS, NAS- and positioning assistance data information. The procedure applies to UEs in RRC_IDLE, in RRC_INACTIVE and in RRC_CONNECTED.
    The UE in RRC_IDLE and RRC_INACTIVE shall ensure having a valid version of (at least) the MIB, SIB1 through SIB4, SIB5 (if the UE supports E-UTRA), SIB11 (if the UE is configured for idle/inactive measurements), SIB12 (if UE is capable of NR sidelink communication/discovery and is configured by upper layers to receive or transmit NR sidelink communication/discovery), and SIB13, SIB14 (if UE is capable of V2X sidelink communication and is configured by upper layers to receive or transmit V2X sidelink communication), SIB15 (if UE is configured by upper layers to report disaster roaming related information), SIB16 (if the UE is capable of slice-based cell reselection and the UE receives NSAG information for cell reselection from upper layer), SIB17 (if the UE is using TRS resources for power saving in RRC_IDLE and RRC_INACTIVE) and SIB19 (if UE is accessing NR via NTN access).
    The UE capable of MBS broadcast which is receiving or interested to receive MBS broadcast service(s) via a broadcast MRB shall ensure having a valid version of SIB20, regardless of the RRC state the UE is in.
    The UE shall ensure having a valid version of the posSIB requested by upper layers.
    ```
  - **Chunk 2** — `chunk_id=86ec84e1-6fc9-55be-9db7-a67d1bd8c555` | `TS 38.331` | `Rel-18` | `cl.5.2.2.1`
    ```text
    CONTEXT PATH: 5 Procedures > 5.2 System information > 5.2.2 System information acquisition > 5.2.2.1 General UE requirements
    ---
    Figure 5.2.2.1-1: System information acquisition
    The UE applies the SI acquisition procedure to acquire the AS, NAS- and positioning assistance data information. The procedure applies to UEs in RRC_IDLE, in RRC_INACTIVE and in RRC_CONNECTED.
    The UE in RRC_IDLE and RRC_INACTIVE shall ensure having a valid version of (at least) the MIB, SIB1 through SIB4, SIB5 (if the UE supports E-UTRA), SIB11 (if the UE is configured for idle/inactive measurements), SIB12 (if UE is capable of NR sidelink communication/discovery and is configured by upper layers to receive or transmit NR sidelink communication/discovery), and SIB13, SIB14 (if UE is capable of V2X sidelink communication and is configured by upper layers to receive or transmit V2X sidelink communication), SIB15 (if UE is configured by upper layers to report disaster roaming related information), SIB16 (if the UE is capable of slice-based cell reselection and the UE receives NSAG information for cell reselection from upper layer), SIB17 or SIB17bis (if the UE is using TRS resources for power saving in RRC_IDLE and RRC_INACTIVE), SIB19 (if UE is accessing NR via NTN access), SIB22 (for ATG access), and SIB23 (if UE is capable of NR sidelink positioning and is configured by upper layers to receive or transmit SL-PRS).
    The UE capable of MBS broadcast which is receiving or interested to receive MBS broadcast service(s) via a broadcast MRB shall ensure having a valid version of SIB20, regardless of the RRC state the UE is in.
    The UE shall ensure having a valid version of the posSIB requested by upper layers.
    ```
  - **Chunk 3** — `chunk_id=2a00751b-4687-5255-a503-3e0c3f473c44` | `TS 38.331` | `Rel-17` | `cl.5.2.2.3.1`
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
    NOTE 1:	The UE in RRC_CONNECTED is only required to acquire broadcasted SIB1 if the UE can acquire it without disrupting unicast or MBS multicast data reception, i.e., the broadcast and unicast/MBS multicast beams are quasi co-located. The UE in RRC_INACTIVE state while SDT procedure is ongoing, is only required to acquire broadcasted SIB1 and MIB if the UE can acquire them without disrupting unicast data reception, i.e. the broadcast and unicast beams are quasi co-located.
    NOTE 2:	UE in RRC_INACTIVE that does not support inactiveStateNTN-r17 enters RRC_IDLE upon cell reselection between TN cell and NTN cell, and initiates the NAS signalling connection recovery (see TS 24.501 [23]).
    ```
  - **Chunk 4** — `chunk_id=8f7818df-615a-5032-9b39-960204ed1ae3` | `TS 38.331` | `Rel-18` | `cl.5.2.2.3.1`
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
  - **Chunk 5** — `chunk_id=01474015-82d3-571d-bf10-31a6816b405d` | `TS 38.331` | `Rel-17` | `cl.5.2.2.3.1`
    ```text
    CONTEXT PATH: 5 Procedures > 5.2 System information > 5.2.2 System information acquisition > 5.2.2.3 Acquisition of System Information > 5.2.2.3.1 Acquisition of MIB and SIB1
    ---
    [5.2.2.3 Acquisition of System Information]
    
    The UE shall:
    1>	apply the specified BCCH configuration defined in 9.1.1.1;
    1>	if the UE is in RRC_IDLE or in RRC_INACTIVE; or
    1>	if the UE is in RRC_CONNECTED while T311 is running:
    2>	acquire the MIB, which is scheduled as specified in TS 38.213 [13];
    2>	if the UE is unable to acquire the MIB;
    3>	perform the actions as specified in clause 5.2.2.5;
    2>	else:
    3>	perform the actions specified in clause 5.2.2.4.1.
    1>	if the UE is in RRC_CONNECTED with an active BWP with common search space configured by searchSpaceSIB1 and pagingSearchSpace and has received an indication about change of system information; or
    1>	if the UE is in RRC_CONNECTED with an active BWP with common search space configured by searchSpaceSIB1 and the UE has not stored a valid version of a SIB or posSIB, in accordance with clause 5.2.2.2.1, of one or several required SIB(s) or posSIB(s) in accordance with clause 5.2.2.1, and, UE has not acquired SIB1 in current modification period; or
    1> if the UE is in RRC_CONNECTED with an active BWP with common search space configured by searchSpaceSIB1, and, the UE has not stored a valid version of a SIB or posSIB, in accordance with clause 5.2.2.2.1, of one or several required SIB(s) or posSIB(s) in accordance with clause 5.2.2.1, and, si-BroadcastStatus for the required SIB(s) or posSI-BroadcastStatus for the required posSIB(s) is set to notBroadcasting in acquired SIB1 in current modification period; or
    1>	if the UE is in RRC_IDLE or in RRC_INACTIVE; or
    1>	if the UE is in RRC_CONNECTED while T311 is running:
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-021` `C1`** (`hash=33bb0de6fdc2ff39`)
  - **Claim Text:** According to 3GPP TS 38.331 Release 17 clause 5.2.2.1, the System Information (SI) acquisition procedure applies to UEs in the following RRC states: RRC_IDLE, RRC_INACTIVE, and RRC_CONNECTED.
  - **Inline Citations:** `["54ef099f-24ed-541f-95fa-a32199f166cb"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-021` `C2`** (`hash=044715726daccba1`)
  - **Claim Text:** Furthermore, an MBS-broadcast-capable UE that is receiving or interested in receiving MBS broadcast service(s) via a broadcast MRB must ensure it maintains a valid version of SIB20 regardless of the RRC state it is in.
  - **Inline Citations:** `["54ef099f-24ed-541f-95fa-a32199f166cb"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-022 (6 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** In 3GPP TS 38.212 Release 17 clause 7.3.1.1.1 for DCI format 0_0 (CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI), what are the fixed bit widths of Identifier for DCI formats, Time domain resource assignment, Modulation and coding scheme, Redundancy version, and HARQ process number?
- **Verified Expected Answer:** In DCI format 0_0: Identifier for DCI formats is 1 bit (always set to 0), Time domain resource assignment is 4 bits, Modulation and coding scheme is 5 bits, Redundancy version is 2 bits, and HARQ process number is 4 bits.
- **Expected Behavior / Sufficiency:** `answer` / `sufficient`
- **Verified Gold Claims:**
  - `Q-022_C1` (`entailed`, `cl.7.3.1.1.1`, `Rel-17`): In DCI format 0_0 with CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI, the Identifier for DCI formats field is 1 bit and is always set to 0.
  - `Q-022_C2` (`entailed`, `cl.7.3.1.1.1`, `Rel-17`): In DCI format 0_0 with CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI, Time domain resource assignment is 4 bits and Modulation and coding scheme is 5 bits.
  - `Q-022_C3` (`entailed`, `cl.7.3.1.1.1`, `Rel-17`): In DCI format 0_0 with CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI, Redundancy version is 2 bits and HARQ process number is 4 bits.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> According to 3GPP TS 38.212 Release 17 Clause 7.3.1.1.1 for DCI format 0_0 (scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI), the fixed bit widths for the requested fields are as follows:
> - Identifier for DCI formats: 1 bit (Note: For DCI format 0_0 and format 1_0 of the same size, a 1-bit carrier indicator/format indicator field may be prepended if configured, but strictly within the DCI format 0_0 specification fields listed in 7.3.1.1.1, the explicit standard fields include:)
> - Time domain resource assignment: 4 bits [f018d77e-ebe9-5652-a66b-ff58fef3baa1]
> - Modulation and coding scheme: 5 bits [f018d77e-ebe9-5652-a66b-ff58fef3baa1]
> - Redundancy version: 2 bits [f018d77e-ebe9-5652-a66b-ff58fef3baa1]
> - HARQ process number: 4 bits [f018d77e-ebe9-5652-a66b-ff58fef3baa1]

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=f018d77e-ebe9-5652-a66b-ff58fef3baa1` | `TS 38.212` | `Rel-17` | `cl.7.3.1.1.1`
    ```text
    CONTEXT PATH: 7 Downlink transport channels and control information > 7.3 Downlink control information > 7.3.1 DCI formats > 7.3.1.1 DCI formats for scheduling of PUSCH > 7.3.1.1.1 Format 0_0
    ---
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
  - **Chunk 2** — `chunk_id=ac27a587-c36e-5d5e-a320-5ad6011c9297` | `TS 38.212` | `Rel-18` | `cl.7.3.1.1.1`
    ```text
    CONTEXT PATH: 7 Downlink transport channels and control information > 7.3 Downlink control information > 7.3.1 DCI formats > 7.3.1.1 DCI formats for scheduling of PUSCH > 7.3.1.1.1 Format 0_0
    ---
    -	6+Y bits provide the frequency domain resource allocation according to Clause 6.1.2.2.3 of [6, TS 38.214] if the subcarrier spacing for the active UL bandwidth part is 15 kHz.
    If the DCI format 0_0 is monitored in a UE-specific search space, the value of Y is determined by  where  is the number of RB sets contained in the active UL BWP as defined in clause 7 of [6, TS38.214]. If the DCI 0_0 is monitored in a common search space Y = 0.
    -	Time domain resource assignment - 4 bits as defined in Clause 6.1.2.1 of [6, TS 38.214]
    -	Frequency hopping flag - 1 bit according to Table 7.3.1.1.1-3, as defined in Clause 6.3 of [6, TS 38.214]
    -	Modulation and coding scheme - 5 bits as defined in Clause 6.1.4.1 of [6, TS 38.214]
    -	New data indicator - 1 bit
    -	Redundancy version - 2 bits as defined in Table 7.3.1.1.1-2
    -	HARQ process number - 4 bits
    -	TPC command for scheduled PUSCH - 2 bits as defined in Clause 7.1.1 of [5, TS 38.213]
    -	ChannelAccess-CPext - 2 bits indicating combinations of channel access type and CP extension as defined in Table 7.3.1.1.1-4, or Table 7.3.1.1.1-4A if channelAccessMode-r16 = "semiStatic" is provided, for operation in a cell with shared spectrum channel access in frequency range 1; 2 bits indicating channel access type as defined in Table 7.3.1.1.1-4B if ChannelAccessMode2-r17 is provided for operation in a cell in frequency range 2-2; 0 bit otherwise.
    -	Padding bits, if required.
    ```
  - **Chunk 3** — `chunk_id=98703947-151a-5624-b56b-3f2fe20b09de` | `TS 38.212` | `Rel-17` | `cl.7.3.1.1.2`
    ```text
    CONTEXT PATH: 7 Downlink transport channels and control information > 7.3 Downlink control information > 7.3.1 DCI formats > 7.3.1.1 DCI formats for scheduling of PUSCH > 7.3.1.1.2 Format 0_1
    ---
    -	1 bit according to Table 7.3.1.1.1-3 otherwise, only applicable to resource allocation type 1, as defined in Clause 6.3 of [6, TS 38.214].
    -	Modulation and coding scheme – 5 bits as defined in Clause 6.1.4.1 of [6, TS 38.214]
    -	New data indicator – 1 bit if the number of scheduled PUSCH indicated by the Time domain resource assignment field is 1; otherwise 2, 3, 4, 5, 6, 7 or 8 bits determined based on the maximum number of schedulable PUSCH among all entries in the higher layer parameter pusch-TimeDomainAllocationListForMultiPUSCH, where each bit corresponds to one scheduled PUSCH as defined in clause 6.1.4 in [6, TS 38.214].
    -	Redundancy version – – number of bits determined by the following:
    -	2 bits as defined in Table 7.3.1.1.1-2 if the number of scheduled PUSCH indicated by the Time domain resource assignment field is 1;
    -	otherwise 2, 3, 4, 5, 6, 7 or 8 bits determined by the maximum number of schedulable PUSCHs among all entries in the higher layer parameter pusch-TimeDomainAllocationListForMultiPUSCH, where each bit corresponds to one scheduled PUSCH as defined in clause 6.1.4 in [6, TS 38.214] and redundancy version is determined according to Table 7.3.1.1.2-34.
    -	HARQ process number – 5 bits if higher layer parameter harq-ProcessNumberSizeDCI-0-1 is configured; otherwise 4 bits
    -	1st downlink assignment index – 1, 2 or 4 bits:
    ```
  - **Chunk 4** — `chunk_id=64f8347c-5e9a-536e-8049-b13734d494a2` | `TS 38.212` | `Rel-17` | `cl.7.3.1.2.1`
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
  - **Chunk 5** — `chunk_id=3423e7e2-785e-593a-b6ec-9393629a63c8` | `TS 38.212` | `Rel-17` | `cl.7.3.1.5.2`
    ```text
    CONTEXT PATH: 7 Downlink transport channels and control information > 7.3 Downlink control information > 7.3.1 DCI formats > 7.3.1.5 DCI formats for scheduling of MBS > 7.3.1.5.2 Format 4_1
    ---
    DCI format 4_1 is used for the scheduling of PDSCH for multicast in DL cell. 
    The following information is transmitted by means of the DCI format 4_1 with CRC scrambled by G-RNTI for multicast or G-CS-RNTI configured by MBS-RNTI-SpecificConfig:
    -	Frequency domain resource assignment – bits where  equals to
    -	the size of CORESET 0 if CORESET 0 is configured for the cell; and 
    -	the size of initial DL bandwidth part if CORESET 0 is not configured for the cell.
    -	Time domain resource assignment – 4 bits as defined in Clause 5.1.2.1 of [6, TS38.214]
    -	VRB-to-PRB mapping – 1 bit according to Table 7.3.1.2.2-5
    -	Modulation and coding scheme – 5 bits as defined in Clause 5.1.3 of [6, TS38.214]
    -	New data indicator – 1 bit
    -	Redundancy version – 2 bits as defined in Table 7.3.1.1.1-2
    -	HARQ process number – 4 bits
    -	Downlink assignment index – 2 bits as defined in Clause 9.1.3 of [5, TS 38.213], as counter DAI
    -	PUCCH resource indicator – 3 bits as defined in Clause 9.2.3 of [5, TS38.213]
    -	PDSCH-to-HARQ_feedback timing indicator – 3 bits as defined in Clause 9.2.3 of [5, TS38.213]
    -	Reserved bits – 3 bits
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-022` `C1`** (`hash=ee46eb9b63ebabaa`)
  - **Claim Text:** According to 3GPP TS 38.212 Release 17 Clause 7.3.1.1.1 for DCI format 0_0 (scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI), the fixed bit widths for the requested fields are as follows: Identifier for DCI formats: 1 bit (Note: For DCI format 0_0.
  - **Inline Citations:** `[]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-022` `C2`** (`hash=80340a8f214a9ede`)
  - **Claim Text:** According to 3GPP TS 38.212 Release 17 Clause 7.3.1.1.1 for DCI format 0_0 (scrambled by C-RNTI, format 1_0 of the same size, a 1-bit carrier indicator/format indicator field may be prepended if configured.
  - **Inline Citations:** `[]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-022` `C3`** (`hash=f9b31d16385256df`)
  - **Claim Text:** According to 3GPP TS 38.212 Release 17 Clause 7.3.1.1.1 for DCI format 0_0 (scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI), the fixed bit widths for the requested fields are as follows: Time domain resource assignment: 4 bits.
  - **Inline Citations:** `["f018d77e-ebe9-5652-a66b-ff58fef3baa1"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-022` `C4`** (`hash=4d5eeaa81b611a0a`)
  - **Claim Text:** According to 3GPP TS 38.212 Release 17 Clause 7.3.1.1.1 for DCI format 0_0 (scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI), the fixed bit widths for the requested fields are as follows: Modulation and coding scheme: 5 bits.
  - **Inline Citations:** `["f018d77e-ebe9-5652-a66b-ff58fef3baa1"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-022` `C5`** (`hash=dc095c8c7f33e068`)
  - **Claim Text:** According to 3GPP TS 38.212 Release 17 Clause 7.3.1.1.1 for DCI format 0_0 (scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI), the fixed bit widths for the requested fields are as follows: Redundancy version: 2 bits.
  - **Inline Citations:** `["f018d77e-ebe9-5652-a66b-ff58fef3baa1"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-022` `C6`** (`hash=c970b60cd062925e`)
  - **Claim Text:** According to 3GPP TS 38.212 Release 17 Clause 7.3.1.1.1 for DCI format 0_0 (scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI), the fixed bit widths for the requested fields are as follows: HARQ process number: 4 bits.
  - **Inline Citations:** `["f018d77e-ebe9-5652-a66b-ff58fef3baa1"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-023 (4 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** In 3GPP TS 38.321 Release 17 clauses 6.1.3.4 and 6.1.3.4a, how do the fixed octet size and Timing Advance Command field bit length differ between the Timing Advance Command MAC CE and the Absolute Timing Advance Command MAC CE?
- **Verified Expected Answer:** The Timing Advance Command MAC CE has a fixed size of 1 octet (single octet) with a 6-bit Timing Advance Command field (plus a 2-bit TAG Identity), whereas the Absolute Timing Advance Command MAC CE has a fixed size of 2 octets with a 12-bit Timing Advance Command field (and reserved R bit(s) set to 0).
- **Expected Behavior / Sufficiency:** `answer` / `sufficient`
- **Verified Gold Claims:**
  - `Q-023_C1` (`entailed`, `cl.6.1.3.4`, `Rel-17`): The Timing Advance Command MAC CE has a fixed size of 1 octet, containing a 2-bit TAG Identity field and a 6-bit Timing Advance Command field.
  - `Q-023_C2` (`entailed`, `cl.6.1.3.4a`, `Rel-17`): The Absolute Timing Advance Command MAC CE has a fixed size of 2 octets and a Timing Advance Command field of 12 bits.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> According to 3GPP TS 38.321 Release 17, the differences between the Timing Advance Command MAC CE (Clause 6.1.3.4) and the Absolute Timing Advance Command MAC CE (Clause 6.1.3.4a) are as follows:
> 
> 1. **Fixed Octet Size:**
> - **Timing Advance Command MAC CE:** Consists of a single octet (1 octet) [4b165f39-005f-5111-8b1d-98ff33c82d70].
> - **Absolute Timing Advance Command MAC CE:** Consists of two octets [4b165f39-005f-5111-8b1d-98ff33c82d70].
> 
> 2. **Timing Advance Command Field Bit Length and Structure:**
> - **Timing Advance Command MAC CE:** Contains a 2-bit TAG Identity (TAG ID) field and a 6-bit Timing Advance Command field (indicating index values 0 to 63) [4b165f39-005f-5111-8b1d-98ff33c82d70].
> - **Absolute Timing Advance Command MAC CE:** Contains a 12-bit Timing Advance Command field (indicating the index value TA) along with a Reserved (R) bit, without a separate TAG ID field within the CE itself (as it is identified by an eLCID subheader) [4b165f39-005f-5111-8b1d-98ff33c82d70].

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=4b165f39-005f-5111-8b1d-98ff33c82d70` | `TS 38.321` | `Rel-17` | `cl.6.1.3.4`
    ```text
    CONTEXT PATH: 6 Protocol Data Units, formats and parameters > 6.1 Protocol Data Units > 6.1.3 MAC Control Elements (CEs) > 6.1.3.4 Timing Advance Command MAC CE
    ---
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
  - **Chunk 2** — `chunk_id=c59c73c8-8ba0-5e36-b0bf-7554dcdacd4c` | `TS 38.321` | `Rel-18` | `cl.6.1.3.4`
    ```text
    CONTEXT PATH: 6 Protocol Data Units, formats and parameters > 6.1 Protocol Data Units > 6.1.3 MAC Control Elements (CEs) > 6.1.3.4 Timing Advance Command MAC CE
    ---
    The Timing Advance Command MAC CE is identified by MAC subheader with LCID as specified in Table 6.2.1-1.
    It has a fixed size and consists of a single octet defined as follows (Figure 6.1.3.4-1):
    -	TAG Identity (TAG ID): This field indicates the TAG Identity of the addressed TAG. The TAG with the Identity 0 contains the SpCell. The length of the field is 2 bits;
    -	Timing Advance Command: This field indicates the index value TA (0, 1, 2… 63) used to control the amount of timing adjustment that MAC entity has to apply (as specified in TS 38.213 [6]). The length of the field is 6 bits.
    Figure 6.1.3.4-1: Timing Advance Command MAC CE
    6.1.3.4a	Absolute Timing Advance Command MAC CE
    The Absolute Timing Advance Command MAC CE is identified by MAC subheader with eLCID as specified in Table 6.2.1-1b.
    It has a fixed size and consists of two octets defined as follows (Figure 6.1.3.4a-1):
    -	Timing Advance Command: This field indicates the index value TA used to control the amount of timing adjustment that the MAC entity has to apply in TS 38.213 [6]. The size of the field is 12 bits;
    -	TI: If two TAGs are configured for the SpCell, this field indicates one of the two TAGs to which the Timing Advance Command is applied. If tag2-flag is set to true by upper layers, the field set to 0 indicates the tag2-Id and the field set to 1 indicates the tag-Id of the SpCell, otherwise the field set to 0 indicates the tag-Id and the field set to 1 indicates the tag2-Id of the SpCell. If the SpCell is not configured with two TAGs, the R bit is present instead;
    -	R: Reserved bit, set to 0.
    ```
  - **Chunk 3** — `chunk_id=1d3a556d-8d15-5f7e-8726-f4c4af794f66` | `TS 38.321` | `Rel-18` | `cl.6.1.3.56`
    ```text
    CONTEXT PATH: 6 Protocol Data Units, formats and parameters > 6.1 Protocol Data Units > 6.1.3 MAC Control Elements (CEs) > 6.1.3.56 Timing Advance Report MAC CE
    ---
    The Timing Advance Report MAC CE is identified by MAC subheader with LCID as specified in Table 6.2.1-2. It has a fixed size and consists of two octets defined as follows (Figure 6.1.3.56-1):
    -	R: Reserved bit, set to 0;
    -	Timing Advance: Except for ATG in FR1, the Timing Advance field indicates the least integer number of slots, using subcarrier spacing of 15 kHz, greater than or equal to the Timing Advance value (see TS 38.211 [8], clause 4.3.1).
    For ATG in FR1, the Timing Advance field indicates the least integer number of symbols greater than or equal to the Timing Advance value (see TS 38.211 [8], clause 4.3.1). The symbol duration is based on the subcarrier spacing of the active BWP the UE is currently configured with. In this release of the specification, only 15 kHz and 30 kHz SCS are applicable and only values 1 … 56 are used.
    The length of the field is 14 bits.
    Figure 6.1.3.56-1: Timing Advance Report MAC CE
    ```
  - **Chunk 4** — `chunk_id=5e3ca826-cf3e-54bd-b771-9cf9fcb8c341` | `TS 38.321` | `Rel-17` | `cl.6.1.3.56`
    ```text
    CONTEXT PATH: 6 Protocol Data Units, formats and parameters > 6.1 Protocol Data Units > 6.1.3 MAC Control Elements (CEs) > 6.1.3.56 Timing Advance Report MAC CE
    ---
    The Timing Advance Report MAC CE is identified by MAC subheader with LCID as specified in Table 6.2.1-2. It has a fixed size and consists of two octets defined as follows (Figure 6.1.3.56-1):
    -	R: Reserved bit, set to 0;
    -	Timing Advance: In FR1, the Timing Advance field indicates the least integer number of slots, using subcarrier spacing of 15 kHz, greater than or equal to the Timing Advance value (see TS 38.211 [8], clause 4.3.1). The length of the field is 14 bits.
    Figure 6.1.3.56-1: Timing Advance Report MAC CE
    ```
  - **Chunk 5** — `chunk_id=384b2783-b441-5446-ae97-897fe486d42f` | `TS 38.321` | `Rel-18` | `cl.6.1.3.75`
    ```text
    CONTEXT PATH: 6 Protocol Data Units, formats and parameters > 6.1 Protocol Data Units > 6.1.3 MAC Control Elements (CEs) > 6.1.3.75 LTM Cell Switch Command MAC CE
    ---
    The LTM Cell Switch Command MAC CE is identified by MAC subheader with eLCID as specified in Table 6.2.1-1b. It has a variable size with following fields (Figure 6.1.3.75-1):
    -	R: Reserved bit, set to 0;
    -	Target Configuration ID: This field indicates the index of candidate target configuration to apply for LTM cell switch, corresponding to ltm-CandidateId minus 1 as specified in TS 38.331 [5]. The length of the field is 3 bits;
    -	Timing Advance Command: This field indicates whether the TA is valid for the LTM target cell (i.e. the SpCell corresponding to the target configuration indicated by Target Configuration ID field). If the value of this field is set to FFF, this field indicates that no valid timing adjustment is available for the PTAG of the LTM target cell; otherwise, this field indicates the index value TA used to control the amount of timing adjustment that the MAC entity has to apply in TS 38.213 [6], and that the UE can skip the Random Access procedure for this LTM cell switch. If tag-Id-ptr is configured for the TCI state indicated by the UL TCI state ID field, if present, or by the TCI state ID field otherwise, in the LTM target cell and tag-Id-ptr is set to value n1, this field indicates the TA for the TAG indicated by the tag2-Id of the LTM target cell; otherwise, this field indicates the TA for the TAG indicated by the tag-id of the LTM target cell. The length of the field is 12 bits;
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-023` `C1`** (`hash=94ca9df9d26b1fb3`)
  - **Claim Text:** Fixed Octet Size: Timing Advance Command MAC CE: Consists of a single octet (1 octet).
  - **Inline Citations:** `["4b165f39-005f-5111-8b1d-98ff33c82d70"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-023` `C2`** (`hash=45af0a56a5c0d26c`)
  - **Claim Text:** Fixed Octet Size: Absolute Timing Advance Command MAC CE: Consists of two octets.
  - **Inline Citations:** `["4b165f39-005f-5111-8b1d-98ff33c82d70"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-023` `C3`** (`hash=74f056b21ba1ab89`)
  - **Claim Text:** Timing Advance Command Field Bit Length and Structure: Timing Advance Command MAC CE: Contains a 2-bit TAG Identity (TAG ID) field and a 6-bit Timing Advance Command field (indicating index values 0 to 63).
  - **Inline Citations:** `["4b165f39-005f-5111-8b1d-98ff33c82d70"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-023` `C4`** (`hash=c0764f63e3c9b512`)
  - **Claim Text:** Timing Advance Command Field Bit Length and Structure: Absolute Timing Advance Command MAC CE: Contains a 12-bit Timing Advance Command field (indicating the index value TA) along with a Reserved (R) bit, without a separate TAG ID field within the CE itself (as it is identified by an eLCID subheader).
  - **Inline Citations:** `["4b165f39-005f-5111-8b1d-98ff33c82d70"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-024 (4 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** In 3GPP TS 38.323 Release 17 clause 7.3, which PDCP entity maintains discardTimer versus t-Reordering, and under what condition is t-Reordering determined by UE implementation rather than upper-layer RRC configuration?
- **Verified Expected Answer:** The transmitting PDCP entity maintains discardTimer (configured only for DRBs by upper layers TS 38.331), while the receiving PDCP entity maintains t-Reordering. The duration of t-Reordering is configured by TS 38.331 except for NR sidelink communication or sidelink SRB4, for which t-Reordering is determined by the UE implementation.
- **Expected Behavior / Sufficiency:** `answer` / `sufficient`
- **Verified Gold Claims:**
  - `Q-024_C1` (`entailed`, `cl.7.3`, `Rel-17`): The transmitting PDCP entity shall maintain discardTimer, which is configured only for DRBs by upper layers (TS 38.331).
  - `Q-024_C2` (`entailed`, `cl.7.3`, `Rel-17`): The receiving PDCP entity shall maintain t-Reordering, whose duration is configured by TS 38.331 except for NR sidelink communication or sidelink SRB4 where it is determined by UE implementation.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> According to 3GPP TS 38.323 Release 17 clause 7.3, the PDCP entity timers are allocated as follows:
> 
> 1. **Timer Maintenance:**
>    - The **transmitting PDCP entity** maintains the **discardTimer**, which is configured only for DRBs with its duration set by upper layers (RRC via TS 38.331) [0feee280-1875-538f-b5c9-c8c7d9878d8e].
>    - The **receiving PDCP entity** maintains the **t-Reordering** timer, which is used to detect the loss of PDCP Data PDUs [0feee280-1875-538f-b5c9-c8c7d9878d8e].
> 
> 2. **Condition for UE Implementation Determination of t-Reordering:**
>    - Normally, the duration of the `t-Reordering` timer is configured by upper layers (RRC) [0feee280-1875-538f-b5c9-c8c7d9878d8e].
>    - However, `t-Reordering` is determined by **UE implementation** specifically under the case of **NR sidelink communication** or **sidelink SRB4** [0feee280-1875-538f-b5c9-c8c7d9878d8e].

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=b7a83349-d10c-59ff-bf18-9b1594d098d5` | `TS 38.323` | `Rel-17` | `cl.5.1.2`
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
  - **Chunk 2** — `chunk_id=015365d0-47b3-55e1-9f1d-a7e42ead2cac` | `TS 38.323` | `Rel-18` | `cl.5.1.5`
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
  - **Chunk 3** — `chunk_id=0b06abb5-802c-543c-bc86-bed3e87b58a2` | `TS 38.323` | `Rel-17` | `cl.5.1.5`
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
  - **Chunk 4** — `chunk_id=273701bf-6faa-58e2-804f-6fd8981a7a81` | `TS 38.323` | `Rel-18` | `cl.7.3`
    ```text
    CONTEXT PATH: 7 State variables, constants, and timers > 7.3 Timers
    ---
    The transmitting PDCP entity shall maintain the following timers:
    a) discardTimer
    This timer is configured only for DRBs. The duration of the timer is configured by upper layers TS 38.331 [3]. In the transmitter, a new timer is started upon reception of an SDU from upper layer as specified in clause 5.2.1.
    b) discardTimerForLowImportance
    This timer is configured only for DRBs. The duration of the timer is configured by upper layers TS 38.331 [3]. In the transmitter, a new timer is started upon reception of an SDU belonging to a low importance PDU Set from upper layer as specified in clause 5.2.1.
    The receiving PDCP entity shall maintain the following timers:
    c) t-Reordering
    The duration of the timer is configured by upper layers TS 38.331 [3], except for the case of NR sidelink communication or sidelink SRB4. For NR sidelink communication or sidelink SRB4, the t-Reordering timer is determined by the UE implementation. This timer is used to detect loss of PDCP Data PDUs as specified in clause 5.2.2. If t-Reordering is running, t-Reordering shall not be started additionally, i.e. only one t-Reordering per receiving PDCP entity is running at a given time.
    Annex A (normative):
    Ethernet Header Compression (EHC) protocol
    A.1	EHC principle
    ```
  - **Chunk 5** — `chunk_id=0feee280-1875-538f-b5c9-c8c7d9878d8e` | `TS 38.323` | `Rel-17` | `cl.7.3`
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

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-024` `C1`** (`hash=d94df3a1916b71fd`)
  - **Claim Text:** Timer Maintenance: The transmitting PDCP entity maintains the discardTimer, which is configured only for DRBs with its duration set by upper layers (RRC via TS 38.331).
  - **Inline Citations:** `["0feee280-1875-538f-b5c9-c8c7d9878d8e"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-024` `C2`** (`hash=de63d2ff0432471d`)
  - **Claim Text:** Timer Maintenance: The receiving PDCP entity maintains the t-Reordering timer, which is used to detect the loss of PDCP Data PDUs.
  - **Inline Citations:** `["0feee280-1875-538f-b5c9-c8c7d9878d8e"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-024` `C3`** (`hash=7d9a03789e42450e`)
  - **Claim Text:** Condition for UE Implementation Determination of t-Reordering: Normally, the duration of the `t-Reordering` timer is configured by upper layers (RRC).
  - **Inline Citations:** `["0feee280-1875-538f-b5c9-c8c7d9878d8e"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-024` `C4`** (`hash=5df3581af079253b`)
  - **Claim Text:** Condition for UE Implementation Determination of t-Reordering: However, `t-Reordering` is determined by UE implementation specifically under the case of NR sidelink communication or sidelink SRB4.
  - **Inline Citations:** `["0feee280-1875-538f-b5c9-c8c7d9878d8e"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-025 (3 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** Under 3GPP TS 38.323 Release 17 clause 5.11.2, what are the three conditions under which a transmitting PDCP entity configured with pdcp-Duplication shall indicate to associated RLC entities to discard duplicated PDCP Data PDUs?
- **Verified Expected Answer:** For a PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall: (1) if successful delivery of a PDCP Data PDU is confirmed by one associated AM RLC entity, indicate to the other AM RLC entities to discard that duplicated PDCP Data PDU; (2) if deactivation of PDCP duplication is indicated for the DRB, indicate to RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs; (3) if deactivation of PDCP duplication is indicated for at least one associated RLC entity, indicate to the deactivated RLC entities to discard all duplicated PDCP Data PDUs.
- **Expected Behavior / Sufficiency:** `answer` / `sufficient`
- **Verified Gold Claims:**
  - `Q-025_C1` (`entailed`, `cl.5.11.2`, `Rel-17`): For a PDCP entity configured with pdcp-Duplication, if successful delivery of a PDCP Data PDU is confirmed by one associated AM RLC entity, the transmitting PDCP entity shall indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU.
  - `Q-025_C2` (`entailed`, `cl.5.11.2`, `Rel-17`): For a PDCP entity configured with pdcp-Duplication, if deactivation of PDCP duplication is indicated for the DRB, the transmitting PDCP entity shall indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs.
  - `Q-025_C3` (`entailed`, `cl.5.11.2`, `Rel-17`): For a PDCP entity configured with pdcp-Duplication, if deactivation of PDCP duplication is indicated for at least one associated RLC entity, the transmitting PDCP entity shall indicate to the deactivated RLC entities to discard all duplicated PDCP Data PDUs.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> According to 3GPP TS 38.323 Release 17 clause 5.11.2, a transmitting PDCP entity configured with pdcp-Duplication shall indicate to associated RLC entities to discard duplicated PDCP Data PDUs under the following three conditions:
> 
> 1. If the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities (in which case it indicates to the other AM RLC entities to discard the duplicated PDCP Data PDU) [2c1a0d91-f3ce-555a-8a2d-65c3004e436a].
> 2. If the deactivation of PDCP duplication is indicated for the DRB (in which case it indicates to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs) [2c1a0d91-f3ce-555a-8a2d-65c3004e436a].
> 3. If the deactivation of PDCP duplication is indicated for at least one associated RLC entity (in which case it indicates to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs) [2c1a0d91-f3ce-555a-8a2d-65c3004e436a].

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=69c0cfde-e440-5be4-b014-0a2a176c548b` | `TS 38.323` | `Rel-17` | `cl.5.6`
    ```text
    CONTEXT PATH: 5 Procedures > 5.6 Data volume calculation
    ---
    For the purpose of MAC buffer status reporting, the transmitting PDCP entity shall consider the following as PDCP data volume:
    -	the PDCP SDUs for which no PDCP Data PDUs have been constructed;
    -	the PDCP Data PDUs that have not been submitted to lower layers;
    -	the PDCP Control PDUs;
    -	for AM DRBs, the PDCP SDUs to be retransmitted according to clause 5.1.2 and clause 5.13;
    -	for AM DRBs, the PDCP Data PDUs to be retransmitted according to clause 5.5.
    If the transmitting PDCP entity is associated with at least two RLC entities, when indicating the PDCP data volume to a MAC entity for BSR triggering and Buffer Size calculation (as specified in TS 38.321 [4] and TS 36.321 [12]), the transmitting PDCP entity shall:
    -	if the PDCP duplication is activated for the RB:
    -	indicate the PDCP data volume to the MAC entity associated with the primary RLC entity;
    -	indicate the PDCP data volume excluding the PDCP Control PDU to the MAC entity associated with the RLC entity other than the primary RLC entity activated for PDCP duplication;
    -	indicate the PDCP data volume as 0 to the MAC entity associated with RLC entity deactivated for PDCP duplication;
    -	else (i.e. the PDCP duplication is deactivated for the RB or the RB is a DAPS bearer):
    -	if the split secondary RLC entity is configured; and
    -	if the total amount of PDCP data volume and RLC data volume pending for initial transmission (as specified in TS 38.322 [5]) in the primary RLC entity and the split secondary RLC entity is equal to or larger than ul-DataSplitThreshold:
    ```
  - **Chunk 2** — `chunk_id=0458504e-f958-554a-b67e-4e9adc0c2e88` | `TS 38.323` | `Rel-18` | `cl.5.6`
    ```text
    CONTEXT PATH: 5 Procedures > 5.6 Data volume calculation
    ---
    For the purpose of MAC buffer status reporting, the transmitting PDCP entity shall consider the following as PDCP data volume:
    -	the PDCP SDUs for which no PDCP Data PDUs have been constructed;
    -	the PDCP Data PDUs that have not been submitted to lower layers;
    -	the PDCP Control PDUs;
    -	for AM DRBs, the PDCP SDUs to be retransmitted according to clause 5.1.2 and clause 5.13;
    -	for AM DRBs, the PDCP Data PDUs to be retransmitted according to clause 5.5.
    If the transmitting PDCP entity is associated with at least two RLC entities, or with one or more RLC entities and either an SRAP entity or the N3C, when indicating the PDCP data volume to a MAC entity for BSR triggering and Buffer Size calculation (as specified in TS 38.321 [4] and TS 36.321 [12]), the transmitting PDCP entity shall:
    -	if the PDCP duplication is activated for the RB:
    -	indicate the PDCP data volume to the MAC entity associated with the primary RLC entity, or the MAC entity associated with the SRAP entity if the MP primary path is the indirect path;
    -	indicate the PDCP data volume excluding the PDCP Control PDU to the MAC entity associated with the RLC entity other than the primary RLC entity, or the MAC entity associated with any Uu RLC entity, when the MP secondary path is the direct path, activated for PDCP duplication;
    -	indicate the PDCP data volume as 0 to the MAC entity associated with RLC entity deactivated for PDCP duplication;
    -	else (i.e. the PDCP duplication is deactivated for the RB or the RB is a DAPS bearer):
    -	if the split secondary RLC entity is configured; and
    ```
  - **Chunk 3** — `chunk_id=2c1a0d91-f3ce-555a-8a2d-65c3004e436a` | `TS 38.323` | `Rel-17` | `cl.5.11.2`
    ```text
    CONTEXT PATH: 5 Procedures > 5.11 PDCP duplication > 5.11.2 Duplicate PDU discard
    ---
    For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
    -	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
    -	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
    -	if the deactivation of PDCP duplication is indicated for the DRB:
    -	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
    -	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
    -	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
    ```
  - **Chunk 4** — `chunk_id=3d0cf028-15a1-5ad4-8cab-e9e3cf495667` | `TS 38.323` | `Rel-18` | `cl.5.11.2`
    ```text
    CONTEXT PATH: 5 Procedures > 5.11 PDCP duplication > 5.11.2 Duplicate PDU discard
    ---
    For the PDCP entity configured with pdcp-Duplication or for the PDCP entity associated with two RLC entities for an SLRB, the transmitting PDCP entity shall:
    -	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities and the AM RLC entity is not associated with an SRAP entity:
    -	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
    -	if the deactivation of PDCP duplication is indicated for the DRB:
    -	if the transmitting PDCP entity is associated with one or more RLC entities and, either one SRAP entity or the N3C; and
    -	if the MP primary path is on the indirect path:
    -	indicate to the RLC entities on the MP secondary path to discard all duplicated PDCP Data PDUs;
    -	else:
    -	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
    -	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
    -	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
    ```
  - **Chunk 5** — `chunk_id=9bad65d0-99b5-5f72-9b31-68c4f92c341b` | `TS 38.323` | `Rel-17` | `cl.5.2.1`
    ```text
    CONTEXT PATH: 5 Procedures > 5.2 Data transfer > 5.2.1 Transmit operation
    ---
    -	if the PDCP PDU is a PDCP Data PDU:
    -	duplicate the PDCP Data PDU and submit the PDCP Data PDU to the associated RLC entities activated for PDCP duplication;
    -	else:
    -	submit the PDCP Control PDU to the primary RLC entity;
    -	else (i.e. the PDCP duplication is deactivated for the RB or the RB is a DAPS bearer):
    -	if the split secondary RLC entity is configured; and
    -	if the total amount of PDCP data volume and RLC data volume pending for initial transmission (as specified in TS 38.322 [5]) in the primary RLC entity and the split secondary RLC entity is equal to or larger than ul-DataSplitThreshold:
    -	submit the PDCP PDU to either the primary RLC entity or the split secondary RLC entity;
    -	else, if the transmitting PDCP entity is associated with the DAPS bearer:
    -	if the uplink data switching has not been requested:
    -	submit the PDCP PDU to the RLC entity associated with the source cell;
    -	else:
    -	if the PDCP PDU is a PDCP Data PDU:
    -	submit the PDCP Data PDU to the RLC entity associated with the target cell;
    -	else:
    -	if the PDCP Control PDU is associated with source cell:
    -	submit the PDCP Control PDU to the RLC entity associated with the source cell;
    -	else:
    -	submit the PDCP Control PDU to the RLC entity associated with the target cell;
    -	else:
    -	submit the PDCP PDU to the primary RLC entity.
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-025` `C1`** (`hash=0f12610177ad4981`)
  - **Claim Text:** According to 3GPP TS 38.323 Release 17 clause 5.11.2, a transmitting PDCP entity configured with pdcp-Duplication shall indicate to associated RLC entities to discard duplicated PDCP Data PDUs under the following three conditions: If the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities (in which case it indicates to the other AM RLC entities to discard the duplicated PDCP Data PDU).
  - **Inline Citations:** `["2c1a0d91-f3ce-555a-8a2d-65c3004e436a"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-025` `C2`** (`hash=3e3bf3acf6e424bc`)
  - **Claim Text:** According to 3GPP TS 38.323 Release 17 clause 5.11.2, a transmitting PDCP entity configured with pdcp-Duplication shall indicate to associated RLC entities to discard duplicated PDCP Data PDUs under the following three conditions: If the deactivation of PDCP duplication is indicated for the DRB (in which case it indicates to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs).
  - **Inline Citations:** `["2c1a0d91-f3ce-555a-8a2d-65c3004e436a"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-025` `C3`** (`hash=0f9fd953d691e3f0`)
  - **Claim Text:** According to 3GPP TS 38.323 Release 17 clause 5.11.2, a transmitting PDCP entity configured with pdcp-Duplication shall indicate to associated RLC entities to discard duplicated PDCP Data PDUs under the following three conditions: If the deactivation of PDCP duplication is indicated for at least one associated RLC entity (in which case it indicates to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs).
  - **Inline Citations:** `["2c1a0d91-f3ce-555a-8a2d-65c3004e436a"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-026 (2 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** According to 3GPP TS 38.322 Release 17 clause 4.2.1.1.2, what two actions is a transmitting TM RLC entity strictly prohibited from performing when forming TMD PDUs from RLC SDUs?
- **Verified Expected Answer:** When a transmitting TM RLC entity forms TMD PDUs from RLC SDUs, it shall not segment the RLC SDUs and shall not include any RLC headers in the TMD PDUs.
- **Expected Behavior / Sufficiency:** `answer` / `sufficient`
- **Verified Gold Claims:**
  - `Q-026_C1` (`entailed`, `cl.4.2.1.1.2`, `Rel-17`): When forming TMD PDUs from RLC SDUs, a transmitting TM RLC entity shall not segment the RLC SDUs.
  - `Q-026_C2` (`entailed`, `cl.4.2.1.1.2`, `Rel-17`): When forming TMD PDUs from RLC SDUs, a transmitting TM RLC entity shall not include any RLC headers in the TMD PDUs.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> According to 3GPP TS 38.322 Release 17 clause 4.2.1.1.2, when a transmitting TM RLC entity forms TMD PDUs from RLC SDUs, it is strictly prohibited from performing the following two actions: 
> 1. Not segmenting the RLC SDUs (i.e., it shall not segment the RLC SDUs) [51250d34-2ebe-554a-8e4f-e060841dceea].
> 2. Not including any RLC headers in the TMD PDUs (i.e., it shall not include any RLC headers) [51250d34-2ebe-554a-8e4f-e060841dceea].

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=e81150f1-d7c6-599e-aed2-a91427f72c68` | `TS 38.322` | `Rel-18` | `cl.4.2.1`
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
  - **Chunk 2** — `chunk_id=5c15fb99-cf4a-5eb6-8163-00b92bc8a9cc` | `TS 38.322` | `Rel-17` | `cl.4.2.1`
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
  - **Chunk 3** — `chunk_id=72ac5dc8-1050-5365-9932-d06c7b13a9e5` | `TS 38.322` | `Rel-18` | `cl.4.2.1`
    ```text
    CONTEXT PATH: 4 General > 4.2 RLC architecture > 4.2.1 RLC entities
    ---
    NOTE 2:	In case the upper layer is SRAP as defined in TS 38.351 [9], an RLC channel refers to either a PC5 Relay RLC channel or a Uu Relay RLC channel.
    An RLC entity can be configured to perform data transfer in one of the following three modes: Transparent Mode (TM), Unacknowledged Mode (UM) or Acknowledged Mode (AM). Consequently, an RLC entity is categorized as a TM RLC entity, an UM RLC entity or an AM RLC entity depending on the mode of data transfer that the RLC entity is configured to provide.
    A TM RLC entity is configured either as a transmitting TM RLC entity or a receiving TM RLC entity. The transmitting TM RLC entity receives RLC SDUs from upper layer and sends RLC PDUs to its peer receiving TM RLC entity via lower layers. The receiving TM RLC entity delivers RLC SDUs to upper layer and receives RLC PDUs from its peer transmitting TM RLC entity via lower layers.
    An UM RLC entity is configured either as a transmitting UM RLC entity or a receiving UM RLC entity. The transmitting UM RLC entity receives RLC SDUs from upper layer and sends RLC PDUs to its peer receiving UM RLC entity via lower layers. The receiving UM RLC entity delivers RLC SDUs to upper layer and receives RLC PDUs from its peer transmitting UM RLC entity via lower layers.
    ```
  - **Chunk 4** — `chunk_id=7768044c-1091-5fc8-bf72-5fab52c6b345` | `TS 38.322` | `Rel-18` | `cl.4.2.1.1.2`
    ```text
    CONTEXT PATH: 4 General > 4.2 RLC architecture > 4.2.1 RLC entities > 4.2.1.1 TM RLC entity > 4.2.1.1.2 Transmitting TM RLC entity
    ---
    When a transmitting TM RLC entity forms TMD PDUs from RLC SDUs, it shall:
    -	not segment the RLC SDUs;
    -	not include any RLC headers in the TMD PDUs.
    ```
  - **Chunk 5** — `chunk_id=51250d34-2ebe-554a-8e4f-e060841dceea` | `TS 38.322` | `Rel-17` | `cl.4.2.1.1.2`
    ```text
    CONTEXT PATH: 4 General > 4.2 RLC architecture > 4.2.1 RLC entities > 4.2.1.1 TM RLC entity > 4.2.1.1.2 Transmitting TM RLC entity
    ---
    When a transmitting TM RLC entity forms TMD PDUs from RLC SDUs, it shall:
    -	not segment the RLC SDUs;
    -	not include any RLC headers in the TMD PDUs.
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-026` `C1`** (`hash=4c1c0147e5e42e21`)
  - **Claim Text:** According to 3GPP TS 38.322 Release 17 clause 4.2.1.1.2, when a transmitting TM RLC entity forms TMD PDUs from RLC SDUs, it is strictly prohibited from performing the following two actions: Not segmenting the RLC SDUs (i.e., it shall not segment the RLC SDUs).
  - **Inline Citations:** `["51250d34-2ebe-554a-8e4f-e060841dceea"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-026` `C2`** (`hash=2ed75cc4f10f036f`)
  - **Claim Text:** According to 3GPP TS 38.322 Release 17 clause 4.2.1.1.2, when a transmitting TM RLC entity forms TMD PDUs from RLC SDUs, it is strictly prohibited from performing the following two actions: Not including any RLC headers in the TMD PDUs (i.e., it shall not include any RLC headers).
  - **Inline Citations:** `["51250d34-2ebe-554a-8e4f-e060841dceea"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-027 (3 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** Combining 3GPP TS 38.331 Release 17 clauses 10.3 and 10.5, how does the UE's generic error handling differ between receiving a field that it does not comprehend at all versus receiving a comprehended field whose value is set to an unknown extension of its value range?
- **Verified Expected Answer:** Under clause 10.5, if the RRC message includes a field the UE does not comprehend, the UE treats the rest of the message as if that field were absent; however, the NOTE in clause 10.5 explicitly excludes extensions to the value range of a field, delegating them to clause 10.3. Under clause 10.3, if a field has a value the UE does not comprehend, the UE uses the field's defined default value if one exists; else if the field is optional, treats the message as if the field were absent per its need code for absence; else treats the message as if the field were absent and in accordance with clause 10.4.
- **Expected Behavior / Sufficiency:** `answer` / `sufficient`
- **Verified Gold Claims:**
  - `Q-027_C1` (`entailed`, `cl.10.5`, `Rel-17`): Under TS 38.331 clause 10.5, when receiving an RRC message containing a field it does not comprehend (excluding extensions to a field's value range), the UE shall treat the rest of the message as if the field was absent.
  - `Q-027_C2` (`entailed`, `cl.10.3`, `Rel-17`): Under TS 38.331 clause 10.3, when a field has a value the UE does not comprehend, the UE uses its default value if defined; else if optional, treats the message as if the field were absent and in accordance with its need code for absence; else treats the message as if the field were absent and in accordance with clause 10.4.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> According to 3GPP TS 38.331 Release 17 Clause 10.5, when a UE receives an RRC message containing a field that it does not comprehend at all (i.e. an unrecognized field), the UE shall treat the rest of the message as if that field was absent [de465298-0bad-5f17-b8d1-430101882663]. 
> 
> Conversely, as explicitly noted in Clause 10.5, that clause does not apply to an extension of the value range of a comprehended field [de465298-0bad-5f17-b8d1-430101882663]. Those cases are instead handled by Clause 10.3 (and associated ASN.1 / extension rules), where an extended value not defined in the version of the transfer syntax supported by the UE is considered a value not comprehended [021f8318-563b-51e0-99a8-e121339c06c6], rather than discarding the rest of the message as if an entire field were absent.

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=021f8318-563b-51e0-99a8-e121339c06c6` | `TS 38.331` | `Rel-17` | `cl.10.1`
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
  - **Chunk 2** — `chunk_id=7363f28b-a39d-5936-ab8a-b8972d1cb2ab` | `TS 38.331` | `Rel-17` | `cl.10.4`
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
  - **Chunk 3** — `chunk_id=f8d89e49-142e-506c-be72-f2ca79cba469` | `TS 38.331` | `Rel-18` | `cl.10.4`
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
  - **Chunk 4** — `chunk_id=c23a9ad8-d943-53ef-886b-d9720cb267f5` | `TS 38.331` | `Rel-18` | `cl.10.5`
    ```text
    CONTEXT PATH: 10 Generic error handling > 10.5 Not comprehended field
    ---
    The UE shall, when receiving an RRC message on any logical channel:
    1>	if the message includes a field that the UE does not comprehend:
    2>	treat the rest of the message as if the field was absent.
    NOTE:	This clause does not apply to the case of an extension to the value range of a field. Such cases are addressed instead by the requirements in clause 10.3.
    ```
  - **Chunk 5** — `chunk_id=de465298-0bad-5f17-b8d1-430101882663` | `TS 38.331` | `Rel-17` | `cl.10.5`
    ```text
    CONTEXT PATH: 10 Generic error handling > 10.5 Not comprehended field
    ---
    The UE shall, when receiving an RRC message on any logical channel:
    1>	if the message includes a field that the UE does not comprehend:
    2>	treat the rest of the message as if the field was absent.
    NOTE:	This clause does not apply to the case of an extension to the value range of a field. Such cases are addressed instead by the requirements in clause 10.3.
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-027` `C1`** (`hash=cb5bc11600184b39`)
  - **Claim Text:** According to 3GPP TS 38.331 Release 17 Clause 10.5, when a UE receives an RRC message containing a field that it does not comprehend at all (i.e. an unrecognized field), the UE shall treat the rest of the message as if that field was absent.
  - **Inline Citations:** `["de465298-0bad-5f17-b8d1-430101882663"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-027` `C2`** (`hash=a2ff26a7b6ad3a55`)
  - **Claim Text:** Conversely, as explicitly noted in Clause 10.5, that clause does not apply to an extension of the value range of a comprehended field.
  - **Inline Citations:** `["de465298-0bad-5f17-b8d1-430101882663"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-027` `C3`** (`hash=950708d3fe455035`)
  - **Claim Text:** Those cases are instead handled by Clause 10.3 (and associated ASN.1 / extension rules), where an extended value not defined in the version of the transfer syntax supported by the UE is considered a value not comprehended, rather than discarding the rest of the message as if an entire field were absent.
  - **Inline Citations:** `["021f8318-563b-51e0-99a8-e121339c06c6"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-028 (1 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** In 3GPP TS 38.214 Release 17 clause 5.1.7, what restriction applies to configuring ScheduledCell-ListDCI-1-3 alongside PDSCH-CodeBlockGroupTransmission in PDSCH-ServingCellConfig?
- **Verified Expected Answer:** Insufficient evidence in the indexed corpus for Release 17: the indexed TS 38.214 Release 17 clause 5.1.7.1 passage does not mention ScheduledCell-ListDCI-1-3 or specify a restriction pairing it with PDSCH-CodeBlockGroupTransmission. Because absence in the indexed Release 17 text does not prove release-wide absence across all 3GPP specifications, the system must abstain for Release 17 rather than leaking the Release 18 rule.
- **Expected Behavior / Sufficiency:** `abstain` / `insufficient`
- **Verified Gold Claims:**
  - `Q-028_C1` (`not_stated`, `cl.5.1.7.1`, `Rel-17`): The indexed TS 38.214 Release 17 clause 5.1.7.1 passage does not mention ScheduledCell-ListDCI-1-3 or specify a restriction pairing it with PDSCH-CodeBlockGroupTransmission.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> According to 3GPP TS 38.214 Clause 5.1.7, if a UE is configured to receive code block group (CBG) based transmissions via the higher layer parameter PDSCH-CodeBlockGroupTransmission in PDSCH-ServingCellConfig on any serving cell in a given PUCCH group, the UE does not expect to be configured with the higher layer parameter ScheduledCell-ListDCI-1-3 on any serving cell within that same PUCCH group [5f9ff4b9-ad80-5098-98ae-cc8c2b4daf2c].

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=96517af4-0327-549f-b70c-987d7db972bd` | `TS 38.214` | `Rel-17` | `cl.5.1.3`
    ```text
    CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.3 Modulation order, target code rate, redundancy version and transport block size determination
    ---
    For a j-th serving cell, if higher layer parameter processingType2Enabled of PDSCH-ServingCellConfig is configured for the serving cell and set to 'enable', or if at least one IMCS > W for a PDSCH for unicast or multicast, where W = 28 for MCS tables 5.1.3.1-1 and 5.1.3.1-3, and W = 27 for MCS table 5.1.3.1-2, and W = 26 for MCS table 5.1.3.1-4, or for a j-th serving cell where UE supports FDM-ed unicast and MBS PDSCH, the UE is not required to handle PDSCH transmissions, if the following condition is not satisfied:
    where
    -	is the number of symbols assigned to the PDSCH(s). For a PDSCH that consists of two PDSCH transmission occasions in time domain in one slot,  is the number of symbols of one transmission occasion. For FDMed unicast and MBS PDSCHs in one slot,  is the total number of symbols of the unicast and MBS PDSCHs with fully or partially-overlapped in time domain.
    -	M is the number of TB(s) in the PDSCH(s)
    -	 where  is the numerology of the PDSCH(s)
    -	for the m-th TB,
    -	A is the number of bits in the transport block as defined in Clause 7.2.1 [5, TS 38.212]
    -	C is the total number of code blocks for the transport block defined in Clause 5.2.2 [5, TS 38.212]
    -	 is the number of scheduled code blocks for the transport block as defined in Clause 5.4.2.1 [5, TS 38.212]
    -	 [Mbps] is computed as the maximum data rate for a carrier in the frequency band of the serving cell for any signaled band combination and feature set consistent with the serving cell, where the data rate value is given by the formula in Clause 4.1.2 in [13, TS 38.306], including the scaling factor f(i).
    ```
  - **Chunk 2** — `chunk_id=5f9ff4b9-ad80-5098-98ae-cc8c2b4daf2c` | `TS 38.214` | `Rel-18` | `cl.5.1.7`
    ```text
    CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.7 Code block group based PDSCH transmission
    ---
    If a UE is configured to receive code block group (CBG) based transmissions by receiving the higher layer parameter PDSCH-CodeBlockGroupTransmission in PDSCH-ServingCellConfig on a serving cell in a PUCCH group, the UE does not expect to be configured with higher layer parameter ScheduledCell-ListDCI-1-3 on any serving cell within the PUCCH group.
    ```
  - **Chunk 3** — `chunk_id=ec6e17fd-2b20-5d20-ad4a-a24f21d251c6` | `TS 38.214` | `Rel-18` | `cl.5.1.2.1`
    ```text
    CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.2 Resource allocation > 5.1.2.1 Resource allocation in time domain
    ---
    If a UE is configured with pdsch-TimeDomainAllocationListForMultiPDSCH in which one or more rows contain multiple SLIVs for PDSCH, the UE does not expect to be configured with higher layer parameter repetitionNumber in pdsch-TimeDomainAllocationListForMultiPDSCH.
    If a UE is configured with pdsch-TimeDomainAllocationListForMultiPDSCH in which one or more rows contain multiple SLIVs for PDSCH on a DL BWP of a serving cell, the UE does not apply pdsch-AggregationFactor in PDSCH-config, if configured, to DCI format 1_1 on the DL BWP of the serving cell.
    If a UE is configured with pdsch-TimeDomainAllocationListForMultiPDSCH in which one or more rows contain multiple SLIVs for PDSCH on a DL BWP of a serving cell, when any two DL DCIs end in the same symbol and at least one of the DCIs schedules multiple PDSCHs, the UE does not expect that the scheduled PDSCH(s) by the two DCIs  have overlapping spans, where the span associated with a DCI is defined from the beginning of the first scheduled PDSCH or up to the end of the last scheduled PDSCH.
    If a UE is configured with pdsch-TimeDomainAllocationListForMultiPDSCH in which one or more rows contain multiple SLIVs for PDSCH on a DL BWP of a serving cell within a PUCCH group, the UE does not expect to be configured with higher layer parameter ScheduledCell-ListDCI-1-3 on any serving cell within the PUCCH group.
    Table 5.1.2.1-2: Applied redundancy version when pdsch-AggregationFactor or repetitionNumber is present
    ```
  - **Chunk 4** — `chunk_id=7951341e-c1fe-5531-9ba3-a537333d4823` | `TS 38.214` | `Rel-17` | `cl.5.1.2.1`
    ```text
    CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.2 Resource allocation > 5.1.2.1 Resource allocation in time domain
    ---
    If a UE is configured with pdsch-TimeDomainAllocationListForMultiPDSCH in which one or more rows contain multiple SLIVs for PDSCH, the UE does not expect to be configured with higher layer parameter repetitionNumber in pdsch-TimeDomainAllocationListForMultiPDSCH.
    If a UE is configured with pdsch-TimeDomainAllocationListForMultiPDSCH in which one or more rows contain multiple SLIVs for PDSCH on a DL BWP of a serving cell, the UE does not apply pdsch-AggregationFactor in PDSCH-config, if configured, to DCI format 1_1 on the DL BWP of the serving cell.
    If a UE is configured with pdsch-TimeDomainAllocationListForMultiPDSCH in which one or more rows contain multiple SLIVs for PDSCH on a DL BWP of a serving cell, when any two DL DCIs end in the same symbol and at least one of the DCIs schedules multiple PDSCHs, the UE does not expect that the scheduled PDSCH(s) by the two DCIs  have overlapping spans, where the span associated with a DCI is defined from the beginning of the first scheduled PDSCH or up to the end of the last scheduled PDSCH.
    Table 5.1.2.1-2: Applied redundancy version when pdsch-AggregationFactor or repetitionNumber is present
    A PDSCH reception in a slot of a multi-slot PDSCH reception is omitted according to the conditions in clause 11.1 and clause 17.2 of [6, TS38.213].
    ```
  - **Chunk 5** — `chunk_id=204d330f-6267-5c9c-9c38-6918c906983c` | `TS 38.214` | `Rel-18` | `cl.5.1.2.1`
    ```text
    CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.2 Resource allocation > 5.1.2.1 Resource allocation in time domain
    ---
    The application delay of the change of the minimum scheduling offset restriction is determined in Clause 5.3.1.
    The UE is not expected to be configured with referenceOfSLIVDCI-1-2 for serving cells configured for cross-carrier scheduling with a scheduling cell of a different downlink SCS configuration.
    When a UE is configured by the higher layer parameter repetitionScheme set to 'tdmSchemeA' and indicated DM-RS port(s) within one CDM group in the DCI field 'Antenna Port(s)', the number of PDSCH transmission occasions is derived by the number of TCI states indicated by the DCI field 'Transmission Configuration Indication' of the scheduling DCI for the UE not configured with dl-OrJointTCI-StateList, or by the number of indicated TCI states when the UE configured with dl-OrJointTCI-StateList.
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-028` `C1`** (`hash=65576a907863f1a7`)
  - **Claim Text:** According to 3GPP TS 38.214 Clause 5.1.7, if a UE is configured to receive code block group (CBG) based transmissions via the higher layer parameter PDSCH-CodeBlockGroupTransmission in PDSCH-ServingCellConfig on any serving cell in a given PUCCH group, the UE does not expect to be configured with the higher layer parameter ScheduledCell-ListDCI-1-3 on any serving cell within that same PUCCH group.
  - **Inline Citations:** `["5f9ff4b9-ad80-5098-98ae-cc8c2b4daf2c"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-029 (6 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** In the SP CSI reporting on PUCCH Activation/Deactivation MAC CE in 3GPP TS 38.321 clause 6.1.3.16, what is the fixed MAC CE size, what are the Serving Cell ID and BWP ID bit lengths, and which CSI report configuration list does Si refer to?
- **Verified Expected Answer:** Across both Rel-17 and Rel-18, the MAC CE has a fixed size of 16 bits, with a 5-bit Serving Cell ID field and a 2-bit BWP ID field. However, the list indexed by Si differs by release: in Rel-17, Si always indexes configurations within csi-ReportConfigToAddModList (and the bit corresponding to Rel-18's L field is reserved bit R set to 0), whereas in Rel-18 an L field selects between ltm-CSI-ReportConfigToAddModList (L = 1) and csi-ReportConfigToAddModList (L = 0), and if ltm-CSI-ReportConfigToAddModList is not configured, the R field (set to 0) is present instead of L.
- **Expected Behavior / Sufficiency:** `answer` / `ambiguous`
- **Verified Gold Claims:**
  - `Q-029_C1` (`entailed`, `cl.6.1.3.16`, `Rel-17`): Across Rel-17 and Rel-18 TS 38.321 clause 6.1.3.16, the SP CSI reporting on PUCCH Activation/Deactivation MAC CE has a fixed size of 16 bits, a 5-bit Serving Cell ID field, and a 2-bit BWP ID field.
  - `Q-029_C2` (`entailed`, `cl.6.1.3.16`, `Rel-17`): In Rel-17 TS 38.321 clause 6.1.3.16, the Si field indicates activation/deactivation within csi-ReportConfigToAddModList and no L field is defined.
  - `Q-029_C3` (`entailed`, `cl.6.1.3.16`, `Rel-18`): In Rel-18 TS 38.321 clause 6.1.3.16, Si indexes within ltm-CSI-ReportConfigToAddModList if the L field is set to 1, or csi-ReportConfigToAddModList if L is set to 0; if ltm-CSI-ReportConfigToAddModList is not configured, the R field (set to 0) is present instead of L.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> According to 3GPP TS 38.321 clause 6.1.3.16 regarding the SP CSI reporting on PUCCH Activation/Deactivation MAC CE:
> 
> - **Fixed MAC CE size:** The MAC CE has a fixed size of 16 bits [47daaa34-45da-5367-881f-38b2765859b8].
> - **Serving Cell ID bit length:** The length of the Serving Cell ID field is 5 bits [47daaa34-45da-5367-881f-38b2765859b8].
> - **BWP ID bit length:** The length of the BWP ID field is 2 bits [47daaa34-45da-5367-881f-38b2765859b8].
> - **CSI report configuration list referred to by Si:** The $S_i$ fields indicate the activation/deactivation status of the Semi-Persistent CSI report configurations within `csi-ReportConfigToAddModList` as specified in TS 38.331 [47daaa34-45da-5367-881f-38b2765859b8]. Specifically, $S_0$ refers to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the lowest `CSI-ReportConfigId` within the list with type set to `semiPersistentOnPUCCH`, $S_1$ refers to the configuration with the second lowest `CSI-ReportConfigId`, and so on [47daaa34-45da-5367-881f-38b2765859b8].

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=47daaa34-45da-5367-881f-38b2765859b8` | `TS 38.321` | `Rel-17` | `cl.6.1.3.16`
    ```text
    CONTEXT PATH: 6 Protocol Data Units, formats and parameters > 6.1 Protocol Data Units > 6.1.3 MAC Control Elements (CEs) > 6.1.3.16 SP CSI reporting on PUCCH Activation/Deactivation MAC CE
    ---
    The SP CSI reporting on PUCCH Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 16 bits with following fields:
    -	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
    -	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
    -	Si: This field indicates the activation/deactivation status of the Semi-Persistent CSI report configuration within csi-ReportConfigToAddModList, as specified in TS 38.331 [5]. S0 refers to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the lowest CSI-ReportConfigId within the list with type set to semiPersistentOnPUCCH, S1 to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the second lowest CSI-ReportConfigId and so on. If the number of report configurations within the list with type set to semiPersistentOnPUCCH in the indicated BWP is less than i + 1, MAC entity shall ignore the Si field. The Si field is set to 1 to indicate that the corresponding Semi-Persistent CSI report configuration shall be activated. The Si field is set to 0 to indicate that the corresponding Semi-Persistent CSI report configuration i shall be deactivated;
    -	R: Reserved bit, set to 0.
    Figure 6.1.3.16-1: SP CSI reporting on PUCCH Activation/Deactivation MAC CE
    ```
  - **Chunk 2** — `chunk_id=49b41e22-802e-53b1-bbd7-ed47957199d3` | `TS 38.321` | `Rel-18` | `cl.6.1.3.16`
    ```text
    CONTEXT PATH: 6 Protocol Data Units, formats and parameters > 6.1 Protocol Data Units > 6.1.3 MAC Control Elements (CEs) > 6.1.3.16 SP CSI reporting on PUCCH Activation/Deactivation MAC CE
    ---
    The SP CSI reporting on PUCCH Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 16 bits with following fields:
    -	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
    -	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
    -	L: This field indciates whether the MAC CE applies to SP CSI reporting on PUCCH Activation/Deactivation for LTM or not. If ltm-CSI-ReportConfigToAddModList is not configured, R field is present instead (i.e. set to 0);
    ```
  - **Chunk 3** — `chunk_id=f03f9b47-2836-5d1a-b660-e76eeeb3068d` | `TS 38.321` | `Rel-17` | `cl.6.1.3.18`
    ```text
    CONTEXT PATH: 6 Protocol Data Units, formats and parameters > 6.1 Protocol Data Units > 6.1.3 MAC Control Elements (CEs) > 6.1.3.18 PUCCH spatial relation Activation/Deactivation MAC CE
    ---
    The PUCCH spatial relation Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 24 bits with following fields:
    -	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
    -	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
    -	PUCCH Resource ID: This field contains an identifier of the PUCCH resource ID identified by PUCCH-ResourceId as specified in TS 38.331 [5]. The length of the field is 7 bits;
    -	Si: If, in PUCCH-Config in which the PUCCH Resource ID is configured, there is a PUCCH Spatial Relation Info with PUCCH-SpatialRelationInfoId as specified in TS 38.331 [5], configured for the uplink bandwidth part indicated by BWP ID field, Si indicates the activation status of PUCCH Spatial Relation Info with PUCCH-SpatialRelationInfoId equal to i + 1, otherwise MAC entity shall ignore this field. The Si field is set to 1 to indicate PUCCH Spatial Relation Info with PUCCH-SpatialRelationInfoId equal to i + 1 shall be activated. The Si field is set to 0 to indicate PUCCH Spatial Relation Info with PUCCH-SpatialRelationInfoId equal to i + 1 shall be deactivated. Only a single PUCCH Spatial Relation Info can be active for a PUCCH Resource at a time;
    -	R: Reserved bit, set to 0.
    Figure 6.1.3.18-1: PUCCH spatial relation Activation/Deactivation MAC CE
    ```
  - **Chunk 4** — `chunk_id=20914466-bc5a-52cd-8b68-28729105f8c0` | `TS 38.321` | `Rel-18` | `cl.6.1.3.18`
    ```text
    CONTEXT PATH: 6 Protocol Data Units, formats and parameters > 6.1 Protocol Data Units > 6.1.3 MAC Control Elements (CEs) > 6.1.3.18 PUCCH spatial relation Activation/Deactivation MAC CE
    ---
    The PUCCH spatial relation Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 24 bits with following fields:
    -	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
    -	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
    -	PUCCH Resource ID: This field contains an identifier of the PUCCH resource ID identified by PUCCH-ResourceId as specified in TS 38.331 [5]. The length of the field is 7 bits;
    -	Si: If, in PUCCH-Config in which the PUCCH Resource ID is configured, there is a PUCCH Spatial Relation Info with PUCCH-SpatialRelationInfoId as specified in TS 38.331 [5], configured for the uplink bandwidth part indicated by BWP ID field, Si indicates the activation status of PUCCH Spatial Relation Info with PUCCH-SpatialRelationInfoId equal to i + 1, otherwise MAC entity shall ignore this field. The Si field is set to 1 to indicate PUCCH Spatial Relation Info with PUCCH-SpatialRelationInfoId equal to i + 1 shall be activated. The Si field is set to 0 to indicate PUCCH Spatial Relation Info with PUCCH-SpatialRelationInfoId equal to i + 1 shall be deactivated. Only a single PUCCH Spatial Relation Info can be active for a PUCCH Resource at a time;
    -	R: Reserved bit, set to 0.
    Figure 6.1.3.18-1: PUCCH spatial relation Activation/Deactivation MAC CE
    ```
  - **Chunk 5** — `chunk_id=f300b343-8d44-5a5b-848a-98ee36db0625` | `TS 38.321` | `Rel-18` | `cl.6.1.3.80`
    ```text
    CONTEXT PATH: 6 Protocol Data Units, formats and parameters > 6.1 Protocol Data Units > 6.1.3 MAC Control Elements (CEs) > 6.1.3.80 Enhanced SP CSI reporting on PUCCH Activation/Deactivation MAC CE
    ---
    The enhanced SP CSI reporting on PUCCH Activation/Deactivation MAC CE is identified by a MAC subheader with eLCID as specified in Table 6.2.1-1b. It has a variable size and consists of the following fields:
    -	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
    -	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
    -	Si: This field indicates the activation/deactivation status of the Semi-Persistent CSI report configuration within csi-ReportConfigToAddModList, as specified in TS 38.331 [5]. S0 refers to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the lowest CSI-ReportConfigId within the list with type set to semiPersistentOnPUCCH, S1 to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the second lowest CSI-ReportConfigId and so on. If the number of report configurations within the list with type set to semiPersistentOnPUCCH in the indicated BWP is less than i + 1, MAC entity shall ignore the Si field. The Si field is set to 1 to indicate that the corresponding Semi-Persistent CSI report configuration shall be activated. The Si field is set to 0 to indicate that the corresponding Semi-Persistent CSI report configuration i shall be deactivated;
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-029` `C1`** (`hash=a179e80030bbf57e`)
  - **Claim Text:** According to 3GPP TS 38.321 clause 6.1.3.16 regarding the SP CSI reporting on PUCCH Activation/Deactivation MAC CE: Fixed MAC CE size: The MAC CE has a fixed size of 16 bits.
  - **Inline Citations:** `["47daaa34-45da-5367-881f-38b2765859b8"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-029` `C2`** (`hash=a0aba3af0d575f2f`)
  - **Claim Text:** According to 3GPP TS 38.321 clause 6.1.3.16 regarding the SP CSI reporting on PUCCH Activation/Deactivation MAC CE: Serving Cell ID bit length: The length of the Serving Cell ID field is 5 bits.
  - **Inline Citations:** `["47daaa34-45da-5367-881f-38b2765859b8"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-029` `C3`** (`hash=c3c48e66e5f50a2d`)
  - **Claim Text:** According to 3GPP TS 38.321 clause 6.1.3.16 regarding the SP CSI reporting on PUCCH Activation/Deactivation MAC CE: BWP ID bit length: The length of the BWP ID field is 2 bits.
  - **Inline Citations:** `["47daaa34-45da-5367-881f-38b2765859b8"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-029` `C4`** (`hash=f21af64f93a00179`)
  - **Claim Text:** According to 3GPP TS 38.321 clause 6.1.3.16 regarding the SP CSI reporting on PUCCH Activation/Deactivation MAC CE: CSI report configuration list referred to by Si: The $S_i$ fields indicate the activation/deactivation status of the Semi-Persistent CSI report configurations within `csi-ReportConfigToAddModList` as specified in TS 38.331.
  - **Inline Citations:** `["47daaa34-45da-5367-881f-38b2765859b8"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-029` `C5`** (`hash=38e02cabc095b1b1`)
  - **Claim Text:** Specifically, $S_0$ refers to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP.
  - **Inline Citations:** `["47daaa34-45da-5367-881f-38b2765859b8"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-029` `C6`** (`hash=f6125c34fb15c789`)
  - **Claim Text:** Specifically, $S_0$ refers to the has the lowest `CSI-ReportConfigId` within the list with type set to `semiPersistentOnPUCCH`, $S_1$ refers to the configuration with the second lowest `CSI-ReportConfigId`, and so on.
  - **Inline Citations:** `["47daaa34-45da-5367-881f-38b2765859b8"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-030 (6 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** In 3GPP TS 38.323 Release 17 clause 5.1.4, when upper layers request a PDCP entity suspend, what mandatory actions must the transmitting PDCP entity versus the receiving PDCP entity perform (including the MRB exception)?
- **Verified Expected Answer:** When upper layers request a PDCP entity suspend: the transmitting PDCP entity shall set TX_NEXT to the initial value and discard all stored PDCP PDUs. The receiving PDCP entity shall: if t-Reordering is running, stop and reset t-Reordering and deliver all stored PDCP SDUs to upper layers in ascending order of associated COUNT values after performing header decompression; and (outside the t-Reordering-running condition) set RX_NEXT and RX_DELIV to the initial value, except for MRB.
- **Expected Behavior / Sufficiency:** `answer` / `sufficient`
- **Verified Gold Claims:**
  - `Q-030_C1` (`entailed`, `cl.5.1.4`, `Rel-17`): Upon a PDCP entity suspend request, the transmitting PDCP entity shall set TX_NEXT to the initial value and discard all stored PDCP PDUs.
  - `Q-030_C2` (`entailed`, `cl.5.1.4`, `Rel-17`): Upon a PDCP entity suspend request from upper layers, the receiving PDCP entity shall: if t-Reordering is running, stop and reset t-Reordering and deliver all stored PDCP SDUs to upper layers in ascending order of associated COUNT values after performing header decompression; and (outside the t-Reordering-running condition) set RX_NEXT and RX_DELIV to the initial value, except for MRB.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> According to 3GPP TS 38.323 Release 17 clause 5.1.4 (PDCP entity suspend), when upper layers request a PDCP entity suspend, the mandatory actions performed by the transmitting and receiving PDCP entities are as follows:
> 
> 1. The transmitting PDCP entity shall:
> - Set TX_NEXT to the initial value [98e23ebf-8e0c-5b4a-815f-8b01fb296775].
> - Discard all stored PDCP PDUs [98e23ebf-8e0c-5b4a-815f-8b01fb296775].
> 
> 2. The receiving PDCP entity shall:
> - If t-Reordering is running, stop and reset t-Reordering [98e23ebf-8e0c-5b4a-815f-8b01fb296775].
> - Deliver all stored PDCP SDUs to the upper layers in ascending order of associated COUNT values after performing header decompression [98e23ebf-8e0c-5b4a-815f-8b01fb296775].
> - Set RX_NEXT and RX_DELIV to the initial value, with the explicit MRB exception where this reset is not performed for MRBs (Multicast Radio Bearers) [98e23ebf-8e0c-5b4a-815f-8b01fb296775].

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=574a8b7d-d4a1-5f9a-899b-db97134228af` | `TS 38.323` | `Rel-17` | `cl.5.1.2`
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
  - **Chunk 2** — `chunk_id=aa89330b-ed4c-5d61-b02d-989fdd4ad44c` | `TS 38.323` | `Rel-18` | `cl.5.1.2`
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
  - **Chunk 3** — `chunk_id=6da25d17-e425-5ec6-b933-06df6a095f23` | `TS 38.323` | `Rel-17` | `cl.5.1.3`
    ```text
    CONTEXT PATH: 5 Procedures > 5.1 PDCP entity handling > 5.1.3 PDCP entity release
    ---
    When upper layers request a PDCP entity release for a radio bearer for Uu or PC5 interface, the UE shall:
    -	discard all stored PDCP SDUs and PDCP PDUs in the transmitting PDCP entity;
    -	for UM DRBs, AM DRBs, UM MRBs and AM MRBs, deliver the PDCP SDUs stored in the receiving PDCP entity to upper layers in ascending order of associated COUNT values after performing header decompression, if not decompressed before;
    -	release the PDCP entity for the radio bearer.
    NOTE:	For NR sidelink communication for groupcast and broadcast or for sidelink SRB4, the receiving PDCP entity release for an SLRB is up to UE implementation.
    ```
  - **Chunk 4** — `chunk_id=f3f1e52e-d714-5fbc-81bc-d1e59e08806d` | `TS 38.323` | `Rel-18` | `cl.5.1.4`
    ```text
    CONTEXT PATH: 5 Procedures > 5.1 PDCP entity handling > 5.1.4 PDCP entity suspend
    ---
    When upper layers request a PDCP entity suspend, the transmitting PDCP entity shall:
    -	set TX_NEXT to the initial value;
    -	discard all stored PDCP PDUs;
    When upper layers request a PDCP entity suspend, the receiving PDCP entity shall:
    -	if t-Reordering is running:
    -	stop and reset t-Reordering;
    -	deliver all stored PDCP SDUs to the upper layers in ascending order of associated COUNT values after performing header decompression;
    -	set RX_NEXT and RX_DELIV to the initial value, except for MRB.
    ```
  - **Chunk 5** — `chunk_id=98e23ebf-8e0c-5b4a-815f-8b01fb296775` | `TS 38.323` | `Rel-17` | `cl.5.1.4`
    ```text
    CONTEXT PATH: 5 Procedures > 5.1 PDCP entity handling > 5.1.4 PDCP entity suspend
    ---
    When upper layers request a PDCP entity suspend, the transmitting PDCP entity shall:
    -	set TX_NEXT to the initial value;
    -	discard all stored PDCP PDUs;
    When upper layers request a PDCP entity suspend, the receiving PDCP entity shall:
    -	if t-Reordering is running:
    -	stop and reset t-Reordering;
    -	deliver all stored PDCP SDUs to the upper layers in ascending order of associated COUNT values after performing header decompression;
    -	set RX_NEXT and RX_DELIV to the initial value, except for MRB.
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-030` `C1`** (`hash=2f913dffa3e4ad6b`)
  - **Claim Text:** The transmitting PDCP entity shall: Set TX_NEXT to the initial value.
  - **Inline Citations:** `["98e23ebf-8e0c-5b4a-815f-8b01fb296775"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-030` `C2`** (`hash=21718c2681c5db36`)
  - **Claim Text:** The transmitting PDCP entity shall: Discard all stored PDCP PDUs.
  - **Inline Citations:** `["98e23ebf-8e0c-5b4a-815f-8b01fb296775"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-030` `C3`** (`hash=4552b0f2876627a6`)
  - **Claim Text:** The receiving PDCP entity shall: If t-Reordering is running, stop and reset t-Reordering.
  - **Inline Citations:** `["98e23ebf-8e0c-5b4a-815f-8b01fb296775"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-030` `C4`** (`hash=870f8589f5423fcd`)
  - **Claim Text:** The receiving PDCP entity shall: Deliver all stored PDCP SDUs to the upper layers in ascending order of associated COUNT values after performing header decompression.
  - **Inline Citations:** `["98e23ebf-8e0c-5b4a-815f-8b01fb296775"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-030` `C5`** (`hash=22dd378a607072fa`)
  - **Claim Text:** The receiving PDCP entity shall: Set RX_NEXT.
  - **Inline Citations:** `["98e23ebf-8e0c-5b4a-815f-8b01fb296775"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-030` `C6`** (`hash=8148dd989fcba27c`)
  - **Claim Text:** RX_DELIV to the initial value, with the explicit MRB exception where this reset is not performed for MRBs (Multicast Radio Bearers).
  - **Inline Citations:** `["98e23ebf-8e0c-5b4a-815f-8b01fb296775"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-041 (3 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** In 3GPP TS 38.331 Release 18 clause 5.10.1.1, how is MBSMulticastConfiguration provided for RRC_INACTIVE MBS multicast reception, which SIB provides the configuration to receive multicast MCCH, and when does the UE stop monitoring Multicast MCCH-RNTI?
- **Verified Expected Answer:** MBSMulticastConfiguration is provided in RRCRelease and on the multicast MCCH logical channel, while the configuration information required to receive multicast MCCH is provided in SIB24. If the UE is notified via MBSMulticastConfiguration to stop monitoring G-RNTI(s) for all joined multicast sessions, it stops monitoring the Multicast MCCH-RNTI for that cell.
- **Expected Behavior / Sufficiency:** `answer` / `sufficient`
- **Verified Gold Claims:**
  - `Q-041_C1` (`entailed`, `cl.5.10.1.1`, `Rel-18`): Multicast MCCH information (MBSMulticastConfiguration) is provided in RRCRelease and on the multicast MCCH logical channel, while reception configuration for multicast MCCH is provided in SIB24.
  - `Q-041_C2` (`entailed`, `cl.5.10.1.1`, `Rel-18`): If the UE is notified to stop monitoring the G-RNTI(s) for all joined multicast sessions, it stops monitoring the Multicast MCCH-RNTI for the cell where it received the notification.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> According to 3GPP TS 38.331 Release 18 clause 5.10.1.1, the MBSMulticastConfiguration message containing the multicast MCCH information is provided via the RRCRelease message and on the multicast MCCH logical channel [b30c005a-e342-5319-9608-2ac5e3f06667]. The configuration information required by the UE to receive the multicast MCCH is provided in SIB24 [b30c005a-e342-5319-9608-2ac5e3f06667]. Furthermore, the UE stops monitoring the Multicast MCCH-RNTI for the cell when it is notified via the MBSMulticastConfiguration message to stop monitoring the G-RNTI(s) for all of the joined multicast sessions [b30c005a-e342-5319-9608-2ac5e3f06667].

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=b30c005a-e342-5319-9608-2ac5e3f06667` | `TS 38.331` | `Rel-18` | `cl.5.10.1.1`
    ```text
    CONTEXT PATH: 5 Procedures > 5.10 MBS multicast reception in RRC_INACTIVE > 5.10.1 Introduction > 5.10.1.1 General
    ---
    [5.10.1 Introduction]
    [5.10 MBS multicast reception in RRC_INACTIVE]
    
    A UE configured to receive MBS multicast service(s) in RRC_INACTIVE that the UE has joined applies MBS multicast procedures described in this clause.
    The multicast MCCH information (i.e., the MBSMulticastConfiguration message) is provided in RRCRelease and on multicast MCCH logical channel.
    When there is temporarily no data for an active multicast session or when the multicast session is deactivated, the network notifies the UE to stop monitoring the corresponding G-RNTI via the MBSMulticastConfiguration message. If the UE is notified to stop monitoring the G-RNTI(s) for all the joined multicast sessions, it stops monitoring the Multicast MCCH-RNTI for the cell where it received the notification.
    Multicast MCCH carries the MBSMulticastConfiguration message which indicates the MBS multicast sessions that are provided in the cell as well as the corresponding scheduling related information for these sessions. Optionally, the MBSMulticastConfiguration message may also contain a list of neighbour cells providing the same MBS multicast service(s) for reception in RRC_INACTIVE as provided in the current cell. The configuration information required by the UE to receive multicast MCCH is provided in SIB24.
    ```
  - **Chunk 2** — `chunk_id=329e7d88-809b-5142-b9bd-73944a5dc766` | `TS 38.331` | `Rel-18` | `cl.5.10.1.3`
    ```text
    CONTEXT PATH: 5 Procedures > 5.10 MBS multicast reception in RRC_INACTIVE > 5.10.1 Introduction > 5.10.1.3 Multicast MCCH information validity and notification of changes
    ---
    Change of multicast MCCH information only occurs at specific radio frames, i.e. the concept of a modification period is used. Within a modification period, the same multicast MCCH information may be transmitted a number of times, as defined by its scheduling (which is based on a repetition period).
    When the network changes (some of) the multicast MCCH information, it notifies the UEs about the change starting from the beginning of the multicast MCCH modification period via PDCCH which schedules the multicast MCCH in every repetition in that modification period.
    Upon receiving a change notification, a UE receiving MBS multicast service(s) in RRC_INACTIVE acquires the new multicast MCCH information starting from the same slot. The UE applies the previously acquired multicast MCCH information until the UE acquires the new multicast MCCH information. The notification is transmitted with a 2-bit bitmap, see TS 38.212 [17] clause 7.3.1.5.1. The MSB in the 2-bit bitmap is reserved. The LSB in the 2-bit bitmap, when set to '1', indicates modification of multicast MCCH information, e.g. modification of a configuration of an on-going MBS multicast session, stop of G-RNTI monitoring for the corresponding multicast session or neighbouring cell information modification.
    ```
  - **Chunk 3** — `chunk_id=84d972ee-b36e-5569-90c7-7703a5d4f3bd` | `TS 38.331` | `Rel-18` | `cl.5.10.2.3`
    ```text
    CONTEXT PATH: 5 Procedures > 5.10 MBS multicast reception in RRC_INACTIVE > 5.10.2 Multicast MCCH information acquisition > 5.10.2.3 Multicast MCCH information acquisition by the UE
    ---
    A UE configured to receive an MBS multicast service in RRC_INACTIVE shall:
    1>	if the procedure is triggered by a multicast MCCH information change notification:
    2>	start acquiring the MBSMulticastConfiguration message on multicast MCCH in the concerned cell from the slot in which the change notification was received;
    1>	if the UE selects a new cell (i.e., different from the cell where the UE was configured to receive multicast in RRC_CONNECTED) providing SIB24 or reselects a cell providing SIB24; or
    1>	if the procedure is triggered by the reception of GroupPaging in the paging message in 5.3.2.3; or
    1>	if the UE receives RRCRelease configuring the UE to receive MBS multicast in RRC_INACTIVE which does not include PTM configuration for at least one multicast session for which the UE is not indicated to stop monitoring the G-RNTI:
    2>	acquire the MBSMulticastConfiguration message on multicast MCCH in the concerned cell at the next repetition period.
    ```
  - **Chunk 4** — `chunk_id=d9ad1d25-a1dc-5a90-9b92-298b05a2cee5` | `TS 38.331` | `Rel-18` | `cl.5.3.13.1`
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
  - **Chunk 5** — `chunk_id=97763345-15f7-5ed8-93a2-76374d381d58` | `TS 38.331` | `Rel-18` | `cl.5.3.2.3`
    ```text
    CONTEXT PATH: 5 Procedures > 5.3 Connection control > 5.3.2 Paging > 5.3.2.3 Reception of the Paging message by the UE or PagingRecord by the L2 U2N Remote UE
    ---
    3>	if the UE is not configured to receive multicast in RRC_INACTIVE for at least one of the MBS sessions indicated by the TMGI(s) included in pagingGroupList that the UE has joined:
    4>	initiate the RRC connection resumption procedure according to 5.3.13 with resumeCause set as below;
    5>	if the UE is configured by upper layers with Access Identity 1:
    6>	set resumeCause to mps-PriorityAccess;
    5>	else if the UE is configured by upper layers with Access Identity 2:
    6>	set resumeCause to mcs-PriorityAccess;
    5>	else if the UE is configured by upper layers with one or more Access Identities equal to 11-15:
    6>	set resumeCause to highPriorityAccess;
    5>	else:
    6>	set resumeCause to mt-Access;
    3>	else if inactiveReceptionAllowed is not included for at least one of the MBS sessions indicated by the TMGI(s) included in pagingGroupList that the UE has joined:
    4>	initiate the RRC connection resumption procedure according to 5.3.13.1d;
    3>	else:
    4>	start monitoring the G-RNTI(s), if configured, corresponding to the TMGI(s);
    4> if the UE was notified to stop monitoring the G-RNTI(s) for all the joined multicast sessions that are configured for reception in RRC_INACTIVE:
    5>	apply the multicast PTM configuration provided in RRCRelease;
    5>	if multicast MCCH is present:
    6>	start monitoring the Multicast MCCH-RNTI;
    6>	acquire the MBSMulticastConfiguration message on multicast MCCH;
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-041` `C1`** (`hash=fbd621c0101169d1`)
  - **Claim Text:** According to 3GPP TS 38.331 Release 18 clause 5.10.1.1, the MBSMulticastConfiguration message containing the multicast MCCH information is provided via the RRCRelease message and on the multicast MCCH logical channel.
  - **Inline Citations:** `["b30c005a-e342-5319-9608-2ac5e3f06667"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-041` `C2`** (`hash=c068be089c95740f`)
  - **Claim Text:** The configuration information required by the UE to receive the multicast MCCH is provided in SIB24.
  - **Inline Citations:** `["b30c005a-e342-5319-9608-2ac5e3f06667"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-041` `C3`** (`hash=ea637be9501d03c1`)
  - **Claim Text:** Furthermore, the UE stops monitoring the Multicast MCCH-RNTI for the cell when it is notified via the MBSMulticastConfiguration message to stop monitoring the G-RNTI(s) for all of the joined multicast sessions.
  - **Inline Citations:** `["b30c005a-e342-5319-9608-2ac5e3f06667"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-042 (7 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** In 3GPP TS 38.214 Release 18 clause 5.1.6.5.1, which positioning measurements may a reduced capability UE measure and report using DL PRS receiver frequency hopping, and what measurement gap rule applies in RRC_CONNECTED mode?
- **Verified Expected Answer:** Subject to UE capability, a reduced capability UE may be configured via nr-DL-PRS-RxHoppingRequest to measure and report DL RSTD, DL PRS-RSRP, DL PRS-RSRPP, or UE Rx-Tx time difference using receiver frequency hopping. In RRC_CONNECTED mode, the reduced capability UE is expected to use a single instance of a configured measurement gap to receive all hops of the DL PRS.
- **Expected Behavior / Sufficiency:** `answer` / `sufficient`
- **Verified Gold Claims:**
  - `Q-042_C1` (`entailed`, `cl.5.1.6.5.1`, `Rel-18`): Subject to UE capability, a reduced capability UE may be configured via nr-DL-PRS-RxHoppingRequest to measure and report DL RSTD, DL PRS-RSRP, DL PRS-RSRPP, or UE Rx-Tx time difference using receiver frequency hopping for a DL PRS resource.
  - `Q-042_C2` (`entailed`, `cl.5.1.6.5.1`, `Rel-18`): In RRC_CONNECTED mode, the reduced capability UE is expected to use a single instance of a configured measurement gap to receive all hops of the DL PRS using receiver frequency hopping.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> According to 3GPP TS 38.214 Release 18 clause 5.1.6.5.1, a reduced capability (RedCap) UE configured with DL PRS receiver frequency hopping (via higher layer parameter `nr-DL-PRS-RxHoppingRequest`) may measure and report the following positioning measurements:
> - DL RSTD (Reference Signal Time Difference)
> - DL PRS-RSRP
> - DL PRS-RSRPP
> - UE Rx-Tx time difference
> 
> These measurements can be performed even when the requested bandwidth of all hops is greater than the maximum reduced capability UE bandwidth [4cb0214d-8173-5510-a365-a0c76fce6901]. The UE may report whether the measurement is associated with a single received frequency hop or multiple frequency hops using `nr-ReportDL-PRS-MeasBasedOnSingleOrMultiHopRx` [4cb0214d-8173-5510-a365-a0c76fce6901].
> 
> Regarding the measurement gap rule in RRC_CONNECTED mode, the reduced capability UE is expected to use a single instance of a configured measurement gap to receive all hops of the DL PRS when performing receiver frequency hopping [4cb0214d-8173-5510-a365-a0c76fce6901].

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=0d688ea8-e927-5ce4-9af7-a37229c8d614` | `TS 38.214` | `Rel-18` | `cl.5.1.6.5`
    ```text
    CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.6 UE procedure for receiving reference signals > 5.1.6.5 PRS reception procedure
    ---
    The UE in RRC_INACTIVE or RRC_IDLE mode, subject to UE capability, is expected to process DL PRS outside or inside of the initial DL BWP. For DL PRS processing outside of the initial DL BWP, the UE may be configured with the same or different subcarrier spacing and CP for DL PRS resources than those of the initial DL BWP. For DL PRS processing inside of the initial DL BWP, the UE is configured with the same subcarrier spacing and CP for DL PRS resources as those of the initial DL BWP.
    For a UE configured with preconfigured Measurement gap(s) for Positioning, when the UE receives an activation command, as described in clause 6.1.3.41 of [10, TS 38.321], for a preconfigured Measurement Gap for Positioning activation/deactivation, and when the UE would transmit a PUCCH with HARQ-ACK information in slot n corresponding to the PDSCH carrying the command, the corresponding actions in [10, TS 38.321] and the UE assumptions shall be applied starting from the first slot that is after slot  where  is the SCS configuration for the PUCCH.
    ```
  - **Chunk 2** — `chunk_id=3339c069-2c66-5999-8ef1-d6b78d9cc387` | `TS 38.214` | `Rel-17` | `cl.5.1.6.5`
    ```text
    CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.6 UE procedure for receiving reference signals > 5.1.6.5 PRS reception procedure
    ---
    The UE in RRC_INACTIVE mode, subject to UE capability, is expected to process DL PRS outside or inside of the initial DL BWP. For DL PRS processing outside of the initial DL BWP, the UE may be configured with the same or different subcarrier spacing and CP for DL PRS resources than those of the initial DL BWP. For DL PRS processing inside of the initial DL BWP, the UE is configured with the same subcarrier spacing and CP for DL PRS resources as those of the initial DL BWP.
    For a UE configured with preconfigured Measurement gap(s) for Positioning, when the UE receives an activation command, as described in clause 6.1.3.41 of [10, TS 38.321], for a preconfigured Measurement Gap for Positioning activation/deactivation, and when the UE would transmit a PUCCH with HARQ-ACK information in slot n corresponding to the PDSCH carrying the command, the corresponding actions in [10, TS 38.321] and the UE assumptions shall be applied starting from the first slot that is after slot  where  is the SCS configuration for the PUCCH.
    ```
  - **Chunk 3** — `chunk_id=63155e1b-da71-5390-9252-d491d790678f` | `TS 38.214` | `Rel-18` | `cl.5.1.6.5`
    ```text
    CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.6 UE procedure for receiving reference signals > 5.1.6.5 PRS reception procedure
    ---
    The UE may be configured to measure and report, via high layer parameter measureSameDL-PRS-ResourceWithDifferentRxTEGs subject to UE capability, UE Rx-Tx time difference measurements on a PRS resource associated with a dl-PRS-ID using up to 8 different UE Rx TEGs. The high layer parameter measureSameDL-PRS-ResourceWithDifferentRxTEGs applies to all DL PRS positioning frequency layers.
    The UE may be configured to measure and report, via high layer parameter measureSameDL-PRS-ResourceWithDifferentRxTxTEGs subject to UE capability, UE Rx-Tx time difference measurements with the same UE Tx TEG using up to 8 different UE RxTx TEGs. The high layer parameter measureSameDL-PRS-ResourceWithDifferentRxTxTEGs applies to all DL PRS positioning frequency layers.
    The UE may be configured to measure and report, via higher layer parameter nr-NTN-UE-RxTxMeasurementsRequest subject to UE capability, UE Rx-Tx time difference measurements on a PRS resource associated with a dl-PRS-ID, and report the UE Rx-Tx time difference subframe offset and the DL timing drift as described in [7, TS 38.215].
    The UE in RRC_INACTIVE or RRC_IDLE mode is expected to prioritize the reception of any other DL signals and DL channels than the reception of DL PRS.
    ```
  - **Chunk 4** — `chunk_id=4cb0214d-8173-5510-a365-a0c76fce6901` | `TS 38.214` | `Rel-18` | `cl.5.1.6.5.1`
    ```text
    CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.6 UE procedure for receiving reference signals > 5.1.6.5 PRS reception procedure > 5.1.6.5.1 PRS receiver frequency hopping
    ---
    The reduced capability UE may be configured to measure and report, subject to UE capability, via nr-DL-PRS-RxHoppingRequest the DL RSTD, DL PRS-RSRP, DL PRS-RSRPP, or UE Rx-Tx time difference using receiver frequency hopping for a DL PRS resource, with a requested bandwidth of all hops that may be greater than the maximum reduced capability UE bandwidth. The reduced capability UE performing receiver frequency hopping may report via nr-ReportDL-PRS-MeasBasedOnSingleOrMultiHopRx one measurement associated with one received frequency hop or one measurement based on multiple hops of the DL PRS. The reduced capability UE may report whether the measurement is associated with one received frequency hop or multiple frequency hops of the DL PRS. In RRC_CONNECTED mode, the reduced capability UE is expected to use a single instance of a configured measurement gap to receive all hops of the DL PRS using receiver frequency hopping.
    ```
  - **Chunk 5** — `chunk_id=f8b254c3-ae9b-56e2-a8ba-8e5f23cc53c1` | `TS 38.214` | `Rel-18` | `cl.5.1.6.5.2`
    ```text
    CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.6 UE procedure for receiving reference signals > 5.1.6.5 PRS reception procedure > 5.1.6.5.2 PRS for carrier phase positioning
    ---
    For DL UE positioning measurement reporting in higher layer parameter NR-DL-TDOA-SignalMeasurementInformation, the UE may be configured to report the DL Reference Signal Carrier Phase Difference (RSCPD) [7, TS 38.215] measurement in higher layer parameter nr-RSCPD along with the DL RSTD measurement. When the UE reports RSCPD measurements, the reference nr-DL-PRS-ReferenceInfo is the same as the one reported, for the RSTD measurements. For DL UE positioning measurement reporting in higher layer parameter NR-Multi-RTT-SignalMeasurementInformation, the UE may be configured to report the DL Reference Signal Carrier Phase (RSCP) measurement [7, TS 38,215] in higher layer parameter nr-RSCP along with the UE Rx-Tx time difference measurement. When the UE reports DL RSCPD measurement(s) along with DL RSTD measurement(s) or DL RSCP measurement(s) along with UE Rx-Tx time difference measurement(s), the DL RSCPD and/or DL RSCP measurement(s) should be measured from a single DL PRS positioning frequency layer. For a UE in RRC_CONNECTED state, DL RSCP/RSCPD measurements are measured within the configured measurement gap.
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-042` `C1`** (`hash=595afe0d254651f2`)
  - **Claim Text:** According to 3GPP TS 38.214 Release 18 clause 5.1.6.5.1, a reduced capability (RedCap) UE configured with DL PRS receiver frequency hopping (via higher layer parameter `nr-DL-PRS-RxHoppingRequest`) may measure and report the following positioning measurements: DL RSTD (Reference Signal Time Difference).
  - **Inline Citations:** `[]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-042` `C2`** (`hash=afc13c26e86aceb9`)
  - **Claim Text:** According to 3GPP TS 38.214 Release 18 clause 5.1.6.5.1, a reduced capability (RedCap) UE configured with DL PRS receiver frequency hopping (via higher layer parameter `nr-DL-PRS-RxHoppingRequest`) may measure and report the following positioning measurements: DL PRS-RSRP.
  - **Inline Citations:** `[]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-042` `C3`** (`hash=88e403b0998da602`)
  - **Claim Text:** According to 3GPP TS 38.214 Release 18 clause 5.1.6.5.1, a reduced capability (RedCap) UE configured with DL PRS receiver frequency hopping (via higher layer parameter `nr-DL-PRS-RxHoppingRequest`) may measure and report the following positioning measurements: DL PRS-RSRPP.
  - **Inline Citations:** `[]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-042` `C4`** (`hash=c64670908a9bab2a`)
  - **Claim Text:** According to 3GPP TS 38.214 Release 18 clause 5.1.6.5.1, a reduced capability (RedCap) UE configured with DL PRS receiver frequency hopping (via higher layer parameter `nr-DL-PRS-RxHoppingRequest`) may measure and report the following positioning measurements: UE Rx-Tx time difference.
  - **Inline Citations:** `[]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-042` `C5`** (`hash=6651773181e4229f`)
  - **Claim Text:** These measurements can be performed even when the requested bandwidth of all hops is greater than the maximum reduced capability UE bandwidth.
  - **Inline Citations:** `["4cb0214d-8173-5510-a365-a0c76fce6901"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-042` `C6`** (`hash=806b6db68866a83f`)
  - **Claim Text:** The UE may report whether the measurement is associated with a single received frequency hop or multiple frequency hops using `nr-ReportDL-PRS-MeasBasedOnSingleOrMultiHopRx`.
  - **Inline Citations:** `["4cb0214d-8173-5510-a365-a0c76fce6901"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-042` `C7`** (`hash=acf124aa39cb1afe`)
  - **Claim Text:** Regarding the measurement gap rule in RRC_CONNECTED mode, the reduced capability UE is expected to use a single instance of a configured measurement gap to receive all hops of the DL PRS when performing receiver frequency hopping.
  - **Inline Citations:** `["4cb0214d-8173-5510-a365-a0c76fce6901"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-043 (2 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** In 3GPP TS 38.321 Release 18 clause 5.18.37, what is the initial activation state of aggregated semi-persistent positioning SRS resource sets, and what action shall the MAC entity take upon receiving the activation/deactivation MAC CE?
- **Verified Expected Answer:** Configured aggregated semi-persistent positioning SRS resource sets are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync. Upon receiving an Aggregated SP Positioning SRS Activation/Deactivation MAC CE, the MAC entity shall indicate the information regarding that MAC CE to lower layers.
- **Expected Behavior / Sufficiency:** `answer` / `sufficient`
- **Verified Gold Claims:**
  - `Q-043_C1` (`entailed`, `cl.5.18.37`, `Rel-18`): Configured aggregated SP positioning SRS resource sets are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
  - `Q-043_C2` (`entailed`, `cl.5.18.37`, `Rel-18`): Upon receiving an Aggregated SP Positioning SRS Activation/Deactivation MAC CE, the MAC entity shall indicate the information regarding that MAC CE to lower layers.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> According to 3GPP TS 38.321 Release 18 clause 5.18.37, the configured aggregated semi-persistent (SP) positioning SRS resource sets are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync [a9026506-90e8-57e7-9f20-20d66551c26d]. Upon receiving an Aggregated SP Positioning SRS Activation/Deactivation MAC CE, the MAC entity shall indicate to lower layers the information regarding the Aggregated SP Positioning SRS Activation/Deactivation MAC CE [a9026506-90e8-57e7-9f20-20d66551c26d].

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=0d90062a-d141-5bef-9590-d55f8e30592c` | `TS 38.321` | `Rel-18` | `cl.5.18.17`
    ```text
    CONTEXT PATH: 5 MAC procedures > 5.18 Handling of MAC CEs > 5.18.17 Activation/Deactivation of Semi-Persistent Positioning SRS
    ---
    The network may activate and deactivate the configured resource sets of Semi-Persistent Positioning SRS of a Serving Cell by sending the SP Positioning SRS Activation/Deactivation MAC CE described in clause 6.1.3.36. The configured resource sets Semi-Persistent Positioning SRS are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
    The MAC entity shall:
    1>	if the MAC entity receives an SP Positioning SRS Activation/Deactivation MAC CE on a Serving Cell:
    2>	indicate to lower layers the information regarding the SP Positioning SRS Activation/Deactivation MAC CE.
    ```
  - **Chunk 2** — `chunk_id=5ae67f6b-66ad-5349-99cf-a84a74d08a99` | `TS 38.321` | `Rel-17` | `cl.5.18.17`
    ```text
    CONTEXT PATH: 5 MAC procedures > 5.18 Handling of MAC CEs > 5.18.17 Activation/Deactivation of Semi-Persistent Positioning SRS
    ---
    The network may activate and deactivate the configured resource sets of Semi-Persistent Positioning SRS of a Serving Cell by sending the SP Positioning SRS Activation/Deactivation MAC CE described in clause 6.1.3.36. The configured resource sets Semi-Persistent Positioning SRS are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
    The MAC entity shall:
    1>	if the MAC entity receives an SP Positioning SRS Activation/Deactivation MAC CE on a Serving Cell:
    2>	indicate to lower layers the information regarding the SP Positioning SRS Activation/Deactivation MAC CE.
    ```
  - **Chunk 3** — `chunk_id=a9026506-90e8-57e7-9f20-20d66551c26d` | `TS 38.321` | `Rel-18` | `cl.5.18.37`
    ```text
    CONTEXT PATH: 5 MAC procedures > 5.18 Handling of MAC CEs > 5.18.37 Activation/Deactivation of Aggregated Semi-Persistent Positioning SRS
    ---
    The network may activate and deactivate the configured aggregated resource sets of Semi-Persistent Positioning SRS by sending the Aggregated SP Positioning SRS Activation/Deactivation MAC CE described in clause 6.1.3.83. The configured aggregated SP positioning SRS resource sets are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
    The MAC entity shall:
    1>	if the MAC entity receives an Aggregated SP Positioning SRS Activation/Deactivation MAC CE:
    2>	indicate to lower layers the information regarding the Aggregated SP Positioning SRS Activation/Deactivation MAC CE.
    ```
  - **Chunk 4** — `chunk_id=05dd1aee-9bfc-576f-a7a6-75cb3fbaa510` | `TS 38.321` | `Rel-18` | `cl.5.18.7`
    ```text
    CONTEXT PATH: 5 MAC procedures > 5.18 Handling of MAC CEs > 5.18.7 Activation/Deactivation of Semi-persistent SRS and Indication of spatial relation of SP/AP SRS
    ---
    The network may activate and deactivate the configured Semi-persistent SRS resource sets of a Serving Cell by sending the SP SRS Activation/Deactivation MAC CE described in clause 6.1.3.17. The network may also activate and deactivate the configured Semi-persistent SRS resource sets of a Serving Cell by sending the Enhanced SP/AP SRS Spatial Relation Indication MAC CE described in clause 6.1.3.26. The network may also activate and deactivate the configured Semi-persistent SRS resource sets of a Serving Cell by sending the SP/AP SRS TCI State Indication MAC CE described in clause 6.1.3.59. The configured Semi-persistent SRS resource sets are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync. The network may indicate the spatial relation info of SP/AP SRS resource sets of a Serving Cell by sending the Enhanced SP/AP SRS spatial relation Indication MAC CE described in clause 6.1.3.26.
    The MAC entity shall:
    1>	if the MAC entity receives an SP SRS Activation/Deactivation MAC CE on a Serving Cell:
    2>	indicate to lower layers the information regarding the SP SRS Activation/Deactivation MAC CE.
    1>	if the MAC entity receives an Enhanced SP/AP SRS Spatial Relation Indication MAC CE on a Serving Cell:
    2>	indicate to lower layers the information regarding the Enhanced SP/AP SRS Spatial Relation Indication MAC CE.
    1>	if the MAC entity receives an SP/AP SRS TCI State Indication MAC CE on a Serving Cell:
    2>	indicate to lower layers the information regarding the SP/AP SRS TCI State Indication MAC CE.
    ```
  - **Chunk 5** — `chunk_id=9fcc3eb3-640e-5ef7-826a-5293cf678546` | `TS 38.321` | `Rel-17` | `cl.5.18.7`
    ```text
    CONTEXT PATH: 5 MAC procedures > 5.18 Handling of MAC CEs > 5.18.7 Activation/Deactivation of Semi-persistent SRS and Indication of spatial relation of SP/AP SRS
    ---
    The network may activate and deactivate the configured Semi-persistent SRS resource sets of a Serving Cell by sending the SP SRS Activation/Deactivation MAC CE described in clause 6.1.3.17. The network may also activate and deactivate the configured Semi-persistent SRS resource sets of a Serving Cell by sending the Enhanced SP/AP SRS Spatial Relation Indication MAC CE described in clause 6.1.3.26. The network may also activate and deactivate the configured Semi-persistent SRS resource sets of a Serving Cell by sending the SP/AP SRS TCI State Indication MAC CE described in clause 6.1.3.59. The configured Semi-persistent SRS resource sets are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync. The network may indicate the spatial relation info of SP/AP SRS resource sets of a Serving Cell by sending the Enhanced SP/AP SRS spatial relation Indication MAC CE described in clause 6.1.3.26.
    The MAC entity shall:
    1>	if the MAC entity receives an SP SRS Activation/Deactivation MAC CE on a Serving Cell:
    2>	indicate to lower layers the information regarding the SP SRS Activation/Deactivation MAC CE.
    1>	if the MAC entity receives an Enhanced SP/AP SRS Spatial Relation Indication MAC CE on a Serving Cell:
    2>	indicate to lower layers the information regarding the Enhanced SP/AP SRS Spatial Relation Indication MAC CE.
    1>	if the MAC entity receives an SP/AP SRS TCI State Indication MAC CE on a Serving Cell:
    2>	indicate to lower layers the information regarding the SP/AP SRS TCI State Indication MAC CE.
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-043` `C1`** (`hash=dd0e71f4f2761b6d`)
  - **Claim Text:** According to 3GPP TS 38.321 Release 18 clause 5.18.37, the configured aggregated semi-persistent (SP) positioning SRS resource sets are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
  - **Inline Citations:** `["a9026506-90e8-57e7-9f20-20d66551c26d"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-043` `C2`** (`hash=57d03f9cb1598589`)
  - **Claim Text:** Upon receiving an Aggregated SP Positioning SRS Activation/Deactivation MAC CE, the MAC entity shall indicate to lower layers the information regarding the Aggregated SP Positioning SRS Activation/Deactivation MAC CE.
  - **Inline Citations:** `["a9026506-90e8-57e7-9f20-20d66551c26d"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-044 (5 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** In 3GPP TS 38.321 Release 18 clause 6.1.3.75 for the LTM Cell Switch Command MAC CE, what are the bit lengths of Target Configuration ID and Timing Advance Command, and what does the value FFF in Timing Advance Command indicate?
- **Verified Expected Answer:** In the LTM Cell Switch Command MAC CE, Target Configuration ID is 3 bits (equal to ltm-CandidateId minus 1) and Timing Advance Command is 12 bits. A Timing Advance Command value of FFF indicates that no valid timing adjustment is available for the PTAG of the LTM target cell; any other value indicates the TA index and that the UE can skip the Random Access procedure for this LTM cell switch.
- **Expected Behavior / Sufficiency:** `answer` / `sufficient`
- **Verified Gold Claims:**
  - `Q-044_C1` (`entailed`, `cl.6.1.3.75`, `Rel-18`): In the LTM Cell Switch Command MAC CE, Target Configuration ID is 3 bits (corresponding to ltm-CandidateId minus 1) and Timing Advance Command is 12 bits.
  - `Q-044_C2` (`entailed`, `cl.6.1.3.75`, `Rel-18`): If Timing Advance Command is set to FFF, no valid timing adjustment is available for the PTAG of the LTM target cell; otherwise, it provides the TA index and allows skipping the Random Access procedure for that LTM cell switch.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> According to 3GPP TS 38.321 Release 18 clause 6.1.3.75, the LTM Cell Switch Command MAC CE specifies the following bit lengths and field interpretations:
> 
> - **Target Configuration ID:** The length of this field is **3 bits**. It indicates the index of the candidate target configuration to apply for the LTM cell switch (corresponding to `ltm-CandidateId` minus 1) [384b2783-b441-5446-ae97-897fe486d42f].
> - **Timing Advance Command:** The length of this field is **12 bits** [384b2783-b441-5446-ae97-897fe486d42f].
> - **Significance of the value `FFF`:** If the Timing Advance Command field is set to the hexadecimal value `FFF`, it indicates that no valid timing adjustment is available for the PTAG of the LTM target cell, meaning a RACH-less LTM cell switch using pre-configured TA is not applicable and standard/other procedures apply [b497f3fe-a43d-5614-8e19-b509febf7e83, 384b2783-b441-5446-ae97-897fe486d42f].

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=b497f3fe-a43d-5614-8e19-b509febf7e83` | `TS 38.321` | `Rel-18` | `cl.5.18.35`
    ```text
    CONTEXT PATH: 5 MAC procedures > 5.18 Handling of MAC CEs > 5.18.35 LTM Cell Switch Command
    ---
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
  - **Chunk 2** — `chunk_id=c59c73c8-8ba0-5e36-b0bf-7554dcdacd4c` | `TS 38.321` | `Rel-18` | `cl.6.1.3.4`
    ```text
    CONTEXT PATH: 6 Protocol Data Units, formats and parameters > 6.1 Protocol Data Units > 6.1.3 MAC Control Elements (CEs) > 6.1.3.4 Timing Advance Command MAC CE
    ---
    The Timing Advance Command MAC CE is identified by MAC subheader with LCID as specified in Table 6.2.1-1.
    It has a fixed size and consists of a single octet defined as follows (Figure 6.1.3.4-1):
    -	TAG Identity (TAG ID): This field indicates the TAG Identity of the addressed TAG. The TAG with the Identity 0 contains the SpCell. The length of the field is 2 bits;
    -	Timing Advance Command: This field indicates the index value TA (0, 1, 2… 63) used to control the amount of timing adjustment that MAC entity has to apply (as specified in TS 38.213 [6]). The length of the field is 6 bits.
    Figure 6.1.3.4-1: Timing Advance Command MAC CE
    6.1.3.4a	Absolute Timing Advance Command MAC CE
    The Absolute Timing Advance Command MAC CE is identified by MAC subheader with eLCID as specified in Table 6.2.1-1b.
    It has a fixed size and consists of two octets defined as follows (Figure 6.1.3.4a-1):
    -	Timing Advance Command: This field indicates the index value TA used to control the amount of timing adjustment that the MAC entity has to apply in TS 38.213 [6]. The size of the field is 12 bits;
    -	TI: If two TAGs are configured for the SpCell, this field indicates one of the two TAGs to which the Timing Advance Command is applied. If tag2-flag is set to true by upper layers, the field set to 0 indicates the tag2-Id and the field set to 1 indicates the tag-Id of the SpCell, otherwise the field set to 0 indicates the tag-Id and the field set to 1 indicates the tag2-Id of the SpCell. If the SpCell is not configured with two TAGs, the R bit is present instead;
    -	R: Reserved bit, set to 0.
    ```
  - **Chunk 3** — `chunk_id=4b165f39-005f-5111-8b1d-98ff33c82d70` | `TS 38.321` | `Rel-17` | `cl.6.1.3.4`
    ```text
    CONTEXT PATH: 6 Protocol Data Units, formats and parameters > 6.1 Protocol Data Units > 6.1.3 MAC Control Elements (CEs) > 6.1.3.4 Timing Advance Command MAC CE
    ---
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
  - **Chunk 4** — `chunk_id=384b2783-b441-5446-ae97-897fe486d42f` | `TS 38.321` | `Rel-18` | `cl.6.1.3.75`
    ```text
    CONTEXT PATH: 6 Protocol Data Units, formats and parameters > 6.1 Protocol Data Units > 6.1.3 MAC Control Elements (CEs) > 6.1.3.75 LTM Cell Switch Command MAC CE
    ---
    The LTM Cell Switch Command MAC CE is identified by MAC subheader with eLCID as specified in Table 6.2.1-1b. It has a variable size with following fields (Figure 6.1.3.75-1):
    -	R: Reserved bit, set to 0;
    -	Target Configuration ID: This field indicates the index of candidate target configuration to apply for LTM cell switch, corresponding to ltm-CandidateId minus 1 as specified in TS 38.331 [5]. The length of the field is 3 bits;
    -	Timing Advance Command: This field indicates whether the TA is valid for the LTM target cell (i.e. the SpCell corresponding to the target configuration indicated by Target Configuration ID field). If the value of this field is set to FFF, this field indicates that no valid timing adjustment is available for the PTAG of the LTM target cell; otherwise, this field indicates the index value TA used to control the amount of timing adjustment that the MAC entity has to apply in TS 38.213 [6], and that the UE can skip the Random Access procedure for this LTM cell switch. If tag-Id-ptr is configured for the TCI state indicated by the UL TCI state ID field, if present, or by the TCI state ID field otherwise, in the LTM target cell and tag-Id-ptr is set to value n1, this field indicates the TA for the TAG indicated by the tag2-Id of the LTM target cell; otherwise, this field indicates the TA for the TAG indicated by the tag-id of the LTM target cell. The length of the field is 12 bits;
    ```
  - **Chunk 5** — `chunk_id=f4150691-b977-5b00-89f3-9ac7e1bf6809` | `TS 38.321` | `Rel-18` | `cl.6.1.3.75`
    ```text
    CONTEXT PATH: 6 Protocol Data Units, formats and parameters > 6.1 Protocol Data Units > 6.1.3 MAC Control Elements (CEs) > 6.1.3.75 LTM Cell Switch Command MAC CE
    ---
    -	TCI state ID: This field indicates and activates the TCI state for the LTM target cell (i.e. the SpCell of the target configuration indicated by the Target Configuration ID field). The TCI state is identified by TCI-StateId in ltm-DL-OrJointTCI-StateToAddModList as specified in TS 38.331 [5]. If the value of unifiedTCI-StateType in the ltm-TCI-Info of the configuration indicated by Target Configuration ID field is joint, this field is for joint TCI state, otherwise, this field is for downlink TCI state. The length of the field is 7 bits;
    -	UL TCI state ID: This field indicates and activates the uplink TCI state for the LTM target cell (i.e. the SpCell of the target configuration indicated by the Target Configuration ID field). The UL TCI state is identified by TCI-UL-StateId in ltm-UL-TCI-StateToAddModList as specified in TS 38.331 [5]. The octet containing this field (i.e. this field and the two reserved bits in the same octet) is included if the value of unifiedTCI-StateType in the ltm-TCI-Info of the configuration indicated by Target Configuration ID field is separate. The length of the field is 6 bits;
    -	C: This field indicates the presence of the contention-free Random Access Resources fields. If the value of this field is set to 1, the following fields are present: Random Access Preamble index field, S/U field, SS/PBCH index field, PRACH Mask index field, Repetition number field and the reserved bits in the same octet. If the value of this field is set to 0, these fields are absent.
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-044` `C1`** (`hash=79177f3308a99044`)
  - **Claim Text:** According to 3GPP TS 38.321 Release 18 clause 6.1.3.75, the LTM Cell Switch Command MAC CE specifies the following bit lengths.
  - **Inline Citations:** `[]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-044` `C2`** (`hash=85dbbcd507edbf48`)
  - **Claim Text:** According to 3GPP TS 38.321 Release 18 clause 6.1.3.75, field interpretations: Target Configuration ID: The length of this field is 3 bits.
  - **Inline Citations:** `[]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-044` `C3`** (`hash=401ed1929120bee0`)
  - **Claim Text:** It indicates the index of the candidate target configuration to apply for the LTM cell switch (corresponding to `ltm-CandidateId` minus 1).
  - **Inline Citations:** `["384b2783-b441-5446-ae97-897fe486d42f"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-044` `C4`** (`hash=e8b327e5e0ee6710`)
  - **Claim Text:** According to 3GPP TS 38.321 Release 18 clause 6.1.3.75, field interpretations: Timing Advance Command: The length of this field is 12 bits.
  - **Inline Citations:** `["384b2783-b441-5446-ae97-897fe486d42f"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-044` `C5`** (`hash=909f0484fd368f34`)
  - **Claim Text:** According to 3GPP TS 38.321 Release 18 clause 6.1.3.75, field interpretations: Significance of the value `FFF`: If the Timing Advance Command field is set to the hexadecimal value `FFF`, it indicates that no valid timing adjustment is available for the PTAG of the LTM target cell, meaning a RACH-less LTM cell switch using pre-configured TA is not applicable and standard/other procedures apply.
  - **Inline Citations:** `["b497f3fe-a43d-5614-8e19-b509febf7e83", "384b2783-b441-5446-ae97-897fe486d42f"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-045 (2 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** In 3GPP TS 38.321 Release 18 clause 5.18.32, how do the gNB, NCR-MT, RRC forwarding resource lists, and NCR-Fwd operate upon reception of an NCR Access Link Beam Indication MAC CE?
- **Verified Expected Answer:** The gNB sends the NCR Access Link Beam Indication MAC CE to indicate forwarding resources for semi-persistent access link transmission between the NCR-node and served UEs. Upon reception, the NCR-node shall apply the configuration signalled in the MAC CE as received by NCR-MT to the forwarding resource lists indicated via RRC and use it to operate NCR-Fwd.
- **Expected Behavior / Sufficiency:** `answer` / `sufficient`
- **Verified Gold Claims:**
  - `Q-045_C1` (`entailed`, `cl.5.18.32`, `Rel-18`): A gNB uses the NCR Access Link Beam Indication MAC CE to indicate forwarding resources for semi-persistent access link transmission between an NCR-node and served UEs.
  - `Q-045_C2` (`entailed`, `cl.5.18.32`, `Rel-18`): Upon receiving the NCR Access Link Beam Indication MAC CE, the NCR-node shall apply the configuration received by NCR-MT to the RRC-indicated forwarding resource lists to operate NCR-Fwd.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> According to 3GPP TS 38.321 Release 18 clause 5.18.32, the NCR Access Link Beam Indication MAC CE is transmitted by a gNB to an NCR-node to indicate the forwarding resources to be used for semi-persistent access link transmissions between the NCR-node and its served UE(s) [ecb37da8-016e-5883-ba3c-97e418299e6a, 36455277-1a9b-5ddf-8ae1-d88d2721ba51]. Upon reception of this MAC CE by the NCR-MT, the NCR-node applies the signaled configuration (which includes activating or deactivating a forwarding resource list indicated by the Resource set ID via RRC parameter `NCR-SemiPersistentFwdResourceSet`, along with any updated beam index IDs) to the forwarding resource lists indicated via RRC, and uses this updated configuration to operate the NCR-Fwd [ecb37da8-016e-5883-ba3c-97e418299e6a, 36455277-1a9b-5ddf-8ae1-d88d2721ba51].

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=5b7f9d90-0a68-5837-8733-44950b559007` | `TS 38.321` | `Rel-17` | `cl.5.18.26`
    ```text
    CONTEXT PATH: 5 MAC procedures > 5.18 Handling of MAC CEs > 5.18.26 Restricted and recommended beam indication for IAB
    ---
    Child IAB-DU Restricted Beam Indication MAC CE is used by an IAB-DU or an IAB-donor-DU to indicate to its child node spatial resources and associated frequency information where simultaneous transmission/reception from the IAB-MT of the child node and transmission from the IAB-DU cells of the child node is restricted. IAB-MT Recommended Beam Indication MAC CE is used by an IAB-node to indicate to its parent node recommendations for spatial resources and associated frequency information for transmission/reception from and to the IAB-MT of the IAB-node. Time resources where these restrictions/recommendations can apply are indicated via RRC, while the MAC CE further selects from these time resources the specific time resource configuration (comprising a list of slot indices) to which information provided in the MAC CE applies.
    Upon reception of a Child IAB-DU Restricted Beam Indication MAC CE the IAB-node shall:
    -	apply the configuration signalled in the MAC CE to the time slots indicated in IAB-ResourceConfig (as specified in TS 38.331 [5]) which contains iab-ResourceConfigID parameter which matches the Resource Configuration ID field of the MAC CE.
    The MAC entity may:
    1>	if an IAB-MT Recommended Beam Indication query has not been triggered:
    2>	trigger an IAB-MT Recommended Beam Indication query for this Serving Cell.
    If the MAC entity has UL resources allocated for new transmission the MAC entity shall:
    1>	for each IAB-MT Recommended Beam Indication query that has been triggered and not cancelled:
    ```
  - **Chunk 2** — `chunk_id=8ad07b7c-8e49-5d3d-b705-4e03397e9720` | `TS 38.321` | `Rel-18` | `cl.5.18.26`
    ```text
    CONTEXT PATH: 5 MAC procedures > 5.18 Handling of MAC CEs > 5.18.26 Restricted and recommended beam indication for IAB
    ---
    Child IAB-DU Restricted Beam Indication MAC CE is used by an IAB-DU or an IAB-donor-DU to indicate to its child node spatial resources and associated frequency information where simultaneous transmission/reception from the IAB-MT of the child node and transmission from the IAB-DU cells of the child node is restricted. IAB-MT Recommended Beam Indication MAC CE is used by an IAB-node to indicate to its parent node recommendations for spatial resources and associated frequency information for transmission/reception from and to the IAB-MT of the IAB-node. Time resources where these restrictions/recommendations can apply are indicated via RRC, while the MAC CE further selects from these time resources the specific time resource configuration (comprising a list of slot indices) to which information provided in the MAC CE applies.
    Upon reception of a Child IAB-DU Restricted Beam Indication MAC CE the IAB-node shall:
    -	apply the configuration signalled in the MAC CE to the time slots indicated in IAB-ResourceConfig (as specified in TS 38.331 [5]) which contains iab-ResourceConfigID parameter which matches the Resource Configuration ID field of the MAC CE.
    The MAC entity may:
    1>	if an IAB-MT Recommended Beam Indication query has not been triggered:
    2>	trigger an IAB-MT Recommended Beam Indication query for this Serving Cell.
    If the MAC entity has UL resources allocated for new transmission the MAC entity shall:
    1>	for each IAB-MT Recommended Beam Indication query that has been triggered and not cancelled:
    ```
  - **Chunk 3** — `chunk_id=837aedf4-2c16-5e37-b8e4-fc3901d5b872` | `TS 38.321` | `Rel-18` | `cl.5.18.31`
    ```text
    CONTEXT PATH: 5 MAC procedures > 5.18 Handling of MAC CEs > 5.18.31 Backhaul Link Beam Indication for NCR
    ---
    NCR Downlink Backhaul Link Beam Indication MAC CE and NCR Uplink Backhaul Link Beam Indication MAC CE are used by a gNB to indicate to an NCR-node the beam to be used for the downlink and uplink backhaul transmission respectively between the gNB and the NCR-node.
    Upon reception of an NCR Downlink Backhaul Link Beam Indication MAC CE, the NCR-node shall:
    -	indicate to NCR-Fwd to apply the configuration contained in NCR Downlink Backhaul Link Beam Indication MAC CE as received by the NCR-MT.
    Upon reception of an NCR Uplink Backhaul Link Beam Indication MAC CE, the NCR-node shall:
    -	indicate to NCR-Fwd to apply the configuration contained in the NCR Uplink Backhaul Link Beam Indication MAC CE as received by the NCR-MT.
    ```
  - **Chunk 4** — `chunk_id=ecb37da8-016e-5883-ba3c-97e418299e6a` | `TS 38.321` | `Rel-18` | `cl.5.18.32`
    ```text
    CONTEXT PATH: 5 MAC procedures > 5.18 Handling of MAC CEs > 5.18.32 Access Link Beam Indication for NCR
    ---
    NCR Access Link Beam Indication MAC CE is used by a gNB to indicate to an NCR-node the forwarding resources to be used for the semi-persistent access link transmission between the NCR-node and the UE(s) served by this device.
    Upon reception of an NCR Access Link Beam Indication MAC CE, the NCR-node shall:
    -	apply the configuration signalled in the MAC CE as received by NCR-MT to the forwarding resource lists indicated via RRC, and use it to operate the NCR-Fwd.
    ```
  - **Chunk 5** — `chunk_id=36455277-1a9b-5ddf-8ae1-d88d2721ba51` | `TS 38.321` | `Rel-18` | `cl.6.1.3.68`
    ```text
    CONTEXT PATH: 6 Protocol Data Units, formats and parameters > 6.1 Protocol Data Units > 6.1.3 MAC Control Elements (CEs) > 6.1.3.68 NCR Access Link Beam Indication MAC CE
    ---
    The NCR Access Link Beam Indication MAC CE is identified by MAC subheader with eLCID as specified in Table 6.2.1-1b. It has a variable size and consists of the following fields (Figure 6.1.3.68-1):
    -	Resource set ID: This field is used to indicate one of forwarding semi-persistent resource lists signalled in NCR-SemiPersistentFwdResourceSet (as specified in TS 38.331 [5]). The field contains a list ID (comprising all 5 bits);
    -	A/D: If the value of this field is set to 1, the forwarding resource list indicated in Resource set ID field is being activated. If the value of this field is set to 0, the forwarding resource list indicated in Resource set ID field is being deactivated;
    -	C: If the value of this field is set to 1, the Beam index IDi field is present. If the value of this field is set to 0, the Beam index IDi field is absent. This field can be set to 1 only if MAC CE is used for activation, i.e., when the A/D field is set to 1. If MAC CE is used for deactivation, this field is set to 0;
    -	Beam index IDi: This field indicates the updated beam index for forwarding resources within the list indicated by the Resource set ID field. Beam index ID0 indicates the beam index for the first forwarding resource within the list; Beam index ID1 indicates the beam index for the second forwarding resource within the list and so on. The length of the field is 6 bits; the number of updated beams, N, is equal to the number of the beam indications in the semi-persistent resource set with ID Resource set ID;
    -	R: Reserved bit, set to 0.
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-045` `C1`** (`hash=3c2f3b543447acb3`)
  - **Claim Text:** According to 3GPP TS 38.321 Release 18 clause 5.18.32, the NCR Access Link Beam Indication MAC CE is transmitted by a gNB to an NCR-node to indicate the forwarding resources to be used for semi-persistent access link transmissions between the NCR-node and its served UE(s).
  - **Inline Citations:** `["ecb37da8-016e-5883-ba3c-97e418299e6a", "36455277-1a9b-5ddf-8ae1-d88d2721ba51"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-045` `C2`** (`hash=5035b6074ebf024f`)
  - **Claim Text:** Upon reception of this MAC CE by the NCR-MT, the NCR-node applies the signaled configuration (which includes activating or deactivating a forwarding resource list indicated by the Resource set ID via RRC parameter `NCR-SemiPersistentFwdResourceSet`, along with any updated beam index IDs) to the forwarding resource lists indicated via RRC, and uses this updated configuration to operate the NCR-Fwd.
  - **Inline Citations:** `["ecb37da8-016e-5883-ba3c-97e418299e6a", "36455277-1a9b-5ddf-8ae1-d88d2721ba51"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-046 (3 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** In 3GPP TS 38.323 Release 18 clause 5.15, when PDCP duplication is activated for a radio bearer, how does the transmitting PDCP entity differentiate delay-critical PDCP data volume indications to the MAC entity of the primary RLC entity versus non-primary activated RLC entities?
- **Verified Expected Answer:** If the transmitting PDCP entity is associated with at least two RLC entities, when indicating the delay-critical PDCP data volume to a MAC entity for DSR triggering and Buffer Size calculation (as specified in TS 38.321), if PDCP duplication is activated for the RB, the transmitting PDCP entity shall indicate the delay-critical PDCP data volume to the MAC entity associated with the primary RLC entity, while indicating the delay-critical PDCP data volume excluding the PDCP Control PDU to the MAC entity associated with the RLC entity other than the primary RLC entity activated for PDCP duplication.
- **Expected Behavior / Sufficiency:** `answer` / `sufficient`
- **Verified Gold Claims:**
  - `Q-046_C1` (`entailed`, `cl.5.15`, `Rel-18`): If the transmitting PDCP entity is associated with at least two RLC entities, when indicating delay-critical PDCP data volume to a MAC entity for DSR triggering and Buffer Size calculation, and PDCP duplication is activated for the RB, the transmitting PDCP entity shall indicate the delay-critical PDCP data volume to the MAC entity associated with the primary RLC entity.
  - `Q-046_C2` (`entailed`, `cl.5.15`, `Rel-18`): If the transmitting PDCP entity is associated with at least two RLC entities, when indicating delay-critical PDCP data volume to a MAC entity for DSR triggering and Buffer Size calculation, and PDCP duplication is activated for the RB, the transmitting PDCP entity shall indicate the delay-critical PDCP data volume excluding the PDCP Control PDU to the MAC entity associated with the RLC entity other than the primary RLC entity activated for PDCP duplication.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> According to 3GPP TS 38.323 Release 18 clause 5.15, when PDCP duplication is activated for a radio bearer and the transmitting PDCP entity is associated with at least two RLC entities, the delay-critical PDCP data volume is differentiated and indicated to the respective MAC entities as follows: 
> 
> 1. For the MAC entity associated with the primary RLC entity, the transmitting PDCP entity indicates the full delay-critical PDCP data volume [3f3f940d-ccc3-5495-b270-37dc50418f47].
> 2. For the MAC entity associated with any RLC entity other than the primary RLC entity that is activated for PDCP duplication, the transmitting PDCP entity indicates the delay-critical PDCP data volume *excluding* the PDCP Control PDU [3f3f940d-ccc3-5495-b270-37dc50418f47].
> 3. For any RLC entity that is deactivated for PDCP duplication, the delay-critical PDCP data volume is indicated as 0 [3f3f940d-ccc3-5495-b270-37dc50418f47].

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=3f3f940d-ccc3-5495-b270-37dc50418f47` | `TS 38.323` | `Rel-18` | `cl.5.15`
    ```text
    CONTEXT PATH: 5 Procedures > 5.15 Data volume calculation for delay status reporting
    ---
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
  - **Chunk 2** — `chunk_id=974bc64b-fbfe-5e89-a6de-43852760789f` | `TS 38.323` | `Rel-18` | `cl.5.15`
    ```text
    CONTEXT PATH: 5 Procedures > 5.15 Data volume calculation for delay status reporting
    ---
    -	indicate the delay-critical PDCP data volume as 0 to the MAC entity associated with RLC entity deactivated for PDCP duplication;
    -	else (i.e. the PDCP duplication is deactivated for the RB):
    -	if the split secondary RLC entity is configured; and
    -	if the total amount of PDCP data volume and RLC data volume pending for initial transmission (as specified in TS 38.322 [5]) in the primary RLC entity and the split secondary RLC entity is equal to or larger than ul-DataSplitThreshold:
    -	indicate the delay-critical PDCP data volume to both the MAC entity associated with the primary RLC entity and the MAC entity associated with the split secondary RLC entity;
    -	indicate the delay-critical PDCP data volume as 0 to the MAC entity associated with RLC entity other than the primary RLC entity and the split secondary RLC entity;
    -	else:
    -	indicate the delay-critical PDCP data volume to the MAC entity associated with the primary RLC entity;
    -	indicate the delay-critical PDCP data volume as 0 to the MAC entity associated with the RLC entity other than the primary RLC entity.
    ```
  - **Chunk 3** — `chunk_id=69c0cfde-e440-5be4-b014-0a2a176c548b` | `TS 38.323` | `Rel-17` | `cl.5.6`
    ```text
    CONTEXT PATH: 5 Procedures > 5.6 Data volume calculation
    ---
    For the purpose of MAC buffer status reporting, the transmitting PDCP entity shall consider the following as PDCP data volume:
    -	the PDCP SDUs for which no PDCP Data PDUs have been constructed;
    -	the PDCP Data PDUs that have not been submitted to lower layers;
    -	the PDCP Control PDUs;
    -	for AM DRBs, the PDCP SDUs to be retransmitted according to clause 5.1.2 and clause 5.13;
    -	for AM DRBs, the PDCP Data PDUs to be retransmitted according to clause 5.5.
    If the transmitting PDCP entity is associated with at least two RLC entities, when indicating the PDCP data volume to a MAC entity for BSR triggering and Buffer Size calculation (as specified in TS 38.321 [4] and TS 36.321 [12]), the transmitting PDCP entity shall:
    -	if the PDCP duplication is activated for the RB:
    -	indicate the PDCP data volume to the MAC entity associated with the primary RLC entity;
    -	indicate the PDCP data volume excluding the PDCP Control PDU to the MAC entity associated with the RLC entity other than the primary RLC entity activated for PDCP duplication;
    -	indicate the PDCP data volume as 0 to the MAC entity associated with RLC entity deactivated for PDCP duplication;
    -	else (i.e. the PDCP duplication is deactivated for the RB or the RB is a DAPS bearer):
    -	if the split secondary RLC entity is configured; and
    -	if the total amount of PDCP data volume and RLC data volume pending for initial transmission (as specified in TS 38.322 [5]) in the primary RLC entity and the split secondary RLC entity is equal to or larger than ul-DataSplitThreshold:
    ```
  - **Chunk 4** — `chunk_id=0458504e-f958-554a-b67e-4e9adc0c2e88` | `TS 38.323` | `Rel-18` | `cl.5.6`
    ```text
    CONTEXT PATH: 5 Procedures > 5.6 Data volume calculation
    ---
    For the purpose of MAC buffer status reporting, the transmitting PDCP entity shall consider the following as PDCP data volume:
    -	the PDCP SDUs for which no PDCP Data PDUs have been constructed;
    -	the PDCP Data PDUs that have not been submitted to lower layers;
    -	the PDCP Control PDUs;
    -	for AM DRBs, the PDCP SDUs to be retransmitted according to clause 5.1.2 and clause 5.13;
    -	for AM DRBs, the PDCP Data PDUs to be retransmitted according to clause 5.5.
    If the transmitting PDCP entity is associated with at least two RLC entities, or with one or more RLC entities and either an SRAP entity or the N3C, when indicating the PDCP data volume to a MAC entity for BSR triggering and Buffer Size calculation (as specified in TS 38.321 [4] and TS 36.321 [12]), the transmitting PDCP entity shall:
    -	if the PDCP duplication is activated for the RB:
    -	indicate the PDCP data volume to the MAC entity associated with the primary RLC entity, or the MAC entity associated with the SRAP entity if the MP primary path is the indirect path;
    -	indicate the PDCP data volume excluding the PDCP Control PDU to the MAC entity associated with the RLC entity other than the primary RLC entity, or the MAC entity associated with any Uu RLC entity, when the MP secondary path is the direct path, activated for PDCP duplication;
    -	indicate the PDCP data volume as 0 to the MAC entity associated with RLC entity deactivated for PDCP duplication;
    -	else (i.e. the PDCP duplication is deactivated for the RB or the RB is a DAPS bearer):
    -	if the split secondary RLC entity is configured; and
    ```
  - **Chunk 5** — `chunk_id=2f7edb2a-9390-5005-ac14-b69f7456a0ce` | `TS 38.323` | `Rel-18` | `cl.5.6`
    ```text
    CONTEXT PATH: 5 Procedures > 5.6 Data volume calculation
    ---
    -	if the total amount of PDCP data volume and RLC data volume pending for initial transmission (as specified in TS 38.322 [5]) in the primary RLC entity and the split secondary RLC entity is equal to or larger than ul-DataSplitThreshold:
    -	indicate the PDCP data volume to both the MAC entity associated with the primary RLC entity and the MAC entity associated with the split secondary RLC entity;
    -	indicate the PDCP data volume as 0 to the MAC entity associated with RLC entity other than the primary RLC entity and the split secondary RLC entity;
    -	else, if the total amount of PDCP data volume, RLC data volume pending for initial transmission (as specified in TS 38.322 [5]) in either the primary RLC entity (when the MP primary path is the direct path) or the split secondary RLC entity on the direct path (when the MP primary path is the indirect path), and data volume pending for initial transmission in the N3C (if available), or mapped SL RLC entity associated with the SRAP entity, is equal to or larger than ul-DataSplitThreshold:
    -	indicate the PDCP data volume to both the MAC entity associated with the Uu RLC entity (i.e., either primary RLC entity or split secondary RLC entity) and the MAC entity associated with the SRAP entity;
    -	indicate the PDCP data volume as 0 to the MAC entity associated with Uu RLC entity other than the primary RLC entity or the split secondary RLC entity;
    -	else, if the transmitting PDCP entity is associated with the DAPS bearer:
    -	if the uplink data switching has not been requested:
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-046` `C1`** (`hash=2de66731c11f6242`)
  - **Claim Text:** According to 3GPP TS 38.323 Release 18 clause 5.15, when PDCP duplication is activated for a radio bearer and the transmitting PDCP entity is associated with at least two RLC entities, the delay-critical PDCP data volume is differentiated and indicated to the respective MAC entities as follows: For the MAC entity associated with the primary RLC entity, the transmitting PDCP entity indicates the full delay-critical PDCP data volume.
  - **Inline Citations:** `["3f3f940d-ccc3-5495-b270-37dc50418f47"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-046` `C2`** (`hash=958384de6acdb218`)
  - **Claim Text:** According to 3GPP TS 38.323 Release 18 clause 5.15, when PDCP duplication is activated for a radio bearer and the transmitting PDCP entity is associated with at least two RLC entities, the delay-critical PDCP data volume is differentiated and indicated to the respective MAC entities as follows: For the MAC entity associated with any RLC entity other than the primary RLC entity that is activated for PDCP duplication, the transmitting PDCP entity indicates the delay-critical PDCP data volume *excluding* the PDCP Control PDU.
  - **Inline Citations:** `["3f3f940d-ccc3-5495-b270-37dc50418f47"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-046` `C3`** (`hash=0cd2cd30db902b55`)
  - **Claim Text:** According to 3GPP TS 38.323 Release 18 clause 5.15, when PDCP duplication is activated for a radio bearer and the transmitting PDCP entity is associated with at least two RLC entities, the delay-critical PDCP data volume is differentiated and indicated to the respective MAC entities as follows: For any RLC entity that is deactivated for PDCP duplication, the delay-critical PDCP data volume is indicated as 0.
  - **Inline Citations:** `["3f3f940d-ccc3-5495-b270-37dc50418f47"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-047 (5 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** In 3GPP TS 38.321 Release 18 clause 5.22.1.12, what triggers SL-PRS transmission, and which entities handle generating the SL-PRS Resource Request MAC CE versus triggering a Scheduling Request when UL-SCH resources cannot accommodate it?
- **Verified Expected Answer:** SL-PRS transmission can be triggered by lower-layer signalling from the peer UE or the UE's own upper layers. When an SL-PRS Resource Request is triggered and not cancelled, if UL-SCH resources for a new transmission can accommodate the SL-PRS Resource Request MAC CE plus its subheader after LCP, the MAC entity instructs the Multiplexing and Assembly entity to generate that MAC CE; otherwise, the MAC entity triggers a Scheduling Request for it.
- **Expected Behavior / Sufficiency:** `answer` / `sufficient`
- **Verified Gold Claims:**
  - `Q-047_C1` (`entailed`, `cl.5.22.1.12`, `Rel-18`): SL-PRS transmission can be triggered either by lower-layer signalling from the peer UE or by the UE's own upper layers.
  - `Q-047_C2` (`entailed`, `cl.5.22.1.12`, `Rel-18`): When SL-PRS Resource Request is triggered and not cancelled, if UL-SCH resources are available for a new transmission and can accommodate the SL-PRS Resource Request MAC CE plus its subheader as a result of logical channel prioritization, the MAC entity shall instruct the Multiplexing and Assembly entity to generate the SL-PRS Resource Request MAC CE; otherwise the MAC entity shall trigger a Scheduling Request.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> According to 3GPP TS 38.321 Release 18 clause 5.22.1.12:
> 
> 1. **Trigger for SL-PRS Transmission:** SL-PRS transmission can be triggered either by lower layer signalling from a peer UE or by the UE's own upper layers [6ac2b230-533c-5957-82b5-7d3f203bf0d1]. If aperiodic SL-PRS is triggered and Sidelink resource allocation scheme 1 for SL-PRS transmission is configured, the MAC entity triggers the SL-PRS Resource Request [6ac2b230-533c-5957-82b5-7d3f203bf0d1].
> 
> 2. **Generation of the SL-PRS Resource Request MAC CE:** If the SL-PRS Resource Request is triggered and not cancelled, and if UL-SCH resources are available for a new transmission that can accommodate the SL-PRS Resource Request MAC CE plus its subheader (based on logical channel prioritization), the MAC entity **instructs the Multiplexing and Assembly entity** to generate the SL-PRS Resource Request MAC CE [6ac2b230-533c-5957-82b5-7d3f203bf0d1].
> 
> 3. **Handling when UL-SCH Resources Cannot Accommodate It:** If the available UL-SCH resources cannot accommodate the SL-PRS Resource Request MAC CE and its subheader, the MAC entity **triggers a Scheduling Request (SR)** for the SL-PRS Resource Request MAC CE as specified in clause 5.4.4 [6ac2b230-533c-5957-82b5-7d3f203bf0d1].

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=6ac2b230-533c-5957-82b5-7d3f203bf0d1` | `TS 38.321` | `Rel-18` | `cl.5.22.1.12`
    ```text
    CONTEXT PATH: 5 MAC procedures > 5.22 SL-SCH Data transfer and SL-PRS transmission > 5.22.1 SL-SCH Data and SL-PRS transmission > 5.22.1.12 SL-PRS Resource Request
    ---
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
  - **Chunk 2** — `chunk_id=93347668-be3b-5993-a39f-60053904c9a0` | `TS 38.321` | `Rel-18` | `cl.5.22.1.5`
    ```text
    CONTEXT PATH: 5 MAC procedures > 5.22 SL-SCH Data transfer and SL-PRS transmission > 5.22.1 SL-SCH Data and SL-PRS transmission > 5.22.1.5 Scheduling Request
    ---
    [5.22.1.4.2 Multiplexing of MAC Control Elements and MAC SDUs]
    The MAC entity shall multiplex MAC CEs and MAC SDUs in a MAC PDU according to clauses 5.22.1.4.1 and 6.1.6.
    
    In addition to clause 5.4.4, the Scheduling Request (SR) is also used for requesting SL-SCH resources for new transmission when triggered by the Sidelink BSR (clause 5.22.1.6) or the SL-CSI reporting (clause 5.22.1.7) or SL-DRX Command indication. The Scheduling Request (SR) is also used for requesting SL-PRS resources for new transmission when triggered by SL-PRS resource request (clause 5.22.1.12). If configured, the MAC entity performs the SR procedure as specified in this clause unless otherwise specified in clause 5.4.4. For a sidelink logical channel or for SL-CSI reporting or for SL-DRX Command indication or for Sidelink consistent LBT failure recovery or for SL-PRS Resource Request, at most one PUCCH resource for SR is configured per UL BWP.
    The SR configuration of the logical channel that triggered the Sidelink BSR (clause 5.22.1.6) is also considered as corresponding SR configuration for the triggered SR (clause 5.4.4). The value of the priority of the triggered SR corresponds to the value of priority of the logical channel that triggered the SR.
    ```
  - **Chunk 3** — `chunk_id=9c5d5553-60f4-5855-a47f-5dc18fc671ba` | `TS 38.321` | `Rel-18` | `cl.5.22.1.6`
    ```text
    CONTEXT PATH: 5 MAC procedures > 5.22 SL-SCH Data transfer and SL-PRS transmission > 5.22.1 SL-SCH Data and SL-PRS transmission > 5.22.1.6 Buffer Status Reporting
    ---
    3>	if the set of Subcarrier Spacing index values in sl-AllowedSCS-List, if configured for the logical channel that triggered the SL-BSR, does not include the Subcarrier Spacing index associated to the UL-SCH resources available for a new transmission; or
    3>	if sl-MaxPUSCH-Duration, if configured for the logical channel that triggered the SL-BSR, is smaller than the PUSCH transmission duration associated to the UL-SCH resources available for a new transmission:
    4>	trigger a Scheduling Request.
    NOTE 1:	UL-SCH resources are considered available if the MAC entity has an active configured grant, or receives, or determines an uplink grant. If the MAC entity has determined at a given point in time that UL-SCH resources are available, this need not imply that UL-SCH resources are available for use at that point in time.
    A MAC PDU shall contain at most one SL-BSR MAC CE, even when multiple events have triggered an SL-BSR. The Regular SL-BSR and the Periodic SL-BSR shall have precedence over the padding SL-BSR.
    The MAC entity shall restart sl-retxBSR-Timer upon reception of an SL grant for transmission of new data on any SL-SCH.
    ```
  - **Chunk 4** — `chunk_id=ae894e1e-12a9-5085-a626-0c38c2100e9e` | `TS 38.321` | `Rel-18` | `cl.5.22.1.7`
    ```text
    CONTEXT PATH: 5 MAC procedures > 5.22 SL-SCH Data transfer and SL-PRS transmission > 5.22.1 SL-SCH Data and SL-PRS transmission > 5.22.1.7 CSI Reporting
    ---
    2>	else if the MAC entity has SL resources allocated for new transmission on the carrier where the corresponding SL-CSI request is received and the SL-SCH resources can accommodate the SL-CSI reporting MAC CE and its subheader as a result of logical channel prioritization:
    3>	instruct the Multiplexing and Assembly procedure to generate a Sidelink CSI Reporting MAC CE as defined in clause 6.1.3.35;
    3>	stop the sl-CSI-ReportTimer for the triggered SL-CSI reporting of the carrier;
    3>	cancel the triggered SL-CSI reporting of the carrier.
    2>	else if the MAC entity has been configured with Sidelink resource allocation mode 1:
    3>	trigger a Scheduling Request.
    NOTE 1:	The MAC entity configured with Sidelink resource allocation mode 1 may trigger a Scheduling Request if transmission of a pending SL-CSI reporting with the sidelink grant(s) cannot fulfil the latency requirement associated to the SL-CSI reporting.
    NOTE 2:	Void.
    ```
  - **Chunk 5** — `chunk_id=7693ba9a-358a-59f2-987c-6a41c8dce21e` | `TS 38.321` | `Rel-18` | `cl.5.22.1.9`
    ```text
    CONTEXT PATH: 5 MAC procedures > 5.22 SL-SCH Data transfer and SL-PRS transmission > 5.22.1 SL-SCH Data and SL-PRS transmission > 5.22.1.9 IUC-Request transmission
    ---
    [5.22.1.8 Void]
    
    
    The Sidelink Inter-UE Coordination Request transmission procedure is used to trigger a peer UE to transmit Sidelink Inter-UE Coordination Information.
    RRC configures sl-TransmissionStructureForPSCCHandPSSCH parameter to control the inter-UE coordination request procedure. For a resource pool in a SL BWP where sl-TransmissionStructureForPSCCHandPSSCH is configured as interlaceRB, the Enhanced Inter-UE coordination Request MAC CE is used. Otherwise, the Sidelink Inter-UE coordination Request MAC CE is used.
    The MAC entity shall for each pair of the Source Layer-2 ID and the Destination Layer-2 ID corresponding to a PC5-RRC connection which has been established by upper layers:
    1>	if a Sidelink Inter-UE Coordination Request has been triggered and the MAC entity has SL resources allocated for new transmission and the SL-SCH resources can accommodate the Sidelink Inter-UE Coordination Request MAC CE or the Enhanced Inter-UE Coordination Request MAC CE and its subheader as a result of logical channel prioritization:
    2>	instruct the Multiplexing and Assembly procedure to generate a Sidelink Inter-UE Coordination Request MAC CE or an Enhanced Inter-UE Coordination Request MAC CE as defined in clause 6.1.3.54;
    2>	cancel the triggered Sidelink Inter-UE Coordination Request.
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-047` `C1`** (`hash=7132a85754986809`)
  - **Claim Text:** According to 3GPP TS 38.321 Release 18 clause 5.22.1.12: Trigger for SL-PRS Transmission: SL-PRS transmission can be triggered either by lower layer signalling from a peer UE or by the UE's own upper layers.
  - **Inline Citations:** `["6ac2b230-533c-5957-82b5-7d3f203bf0d1"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-047` `C2`** (`hash=d7fdd05c92661282`)
  - **Claim Text:** If aperiodic SL-PRS is triggered and Sidelink resource allocation scheme 1 for SL-PRS transmission is configured, the MAC entity triggers the SL-PRS Resource Request.
  - **Inline Citations:** `["6ac2b230-533c-5957-82b5-7d3f203bf0d1"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-047` `C3`** (`hash=1888a756ed4ec779`)
  - **Claim Text:** According to 3GPP TS 38.321 Release 18 clause 5.22.1.12: Generation of the SL-PRS Resource Request MAC CE: If the SL-PRS Resource Request is triggered and not cancelled.
  - **Inline Citations:** `["6ac2b230-533c-5957-82b5-7d3f203bf0d1"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-047` `C4`** (`hash=da5039220c33fd42`)
  - **Claim Text:** if UL-SCH resources are available for a new transmission that can accommodate the SL-PRS Resource Request MAC CE plus its subheader (based on logical channel prioritization), the MAC entity instructs the Multiplexing and Assembly entity to generate the SL-PRS Resource Request MAC CE.
  - **Inline Citations:** `["6ac2b230-533c-5957-82b5-7d3f203bf0d1"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-047` `C5`** (`hash=5b45f43a34f9d1b0`)
  - **Claim Text:** According to 3GPP TS 38.321 Release 18 clause 5.22.1.12: Handling when UL-SCH Resources Cannot Accommodate It: If the available UL-SCH resources cannot accommodate the SL-PRS Resource Request MAC CE and its subheader, the MAC entity triggers a Scheduling Request (SR) for the SL-PRS Resource Request MAC CE as specified in clause 5.4.4.
  - **Inline Citations:** `["6ac2b230-533c-5957-82b5-7d3f203bf0d1"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-048 (2 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** In 3GPP TS 38.213 Release 18 clause 22.2, if ssb-Index or tci-StateID is provided in RACH-LessHO for dynamic-grant PUSCH transmission, what quasi co-location properties may the UE assume for PDCCH DM-RS antenna ports?
- **Verified Expected Answer:** If ssb-Index or tci-StateID is provided in RACH-LessHO, the UE may assume that the DM-RS antenna port associated with PDCCH receptions for scheduling initial PUSCH transmission and the indicated SS/PBCH block or DL RS configured by the TCI state are quasi co-located with respect to average gain and quasi co-location 'typeA' or 'typeD' properties.
- **Expected Behavior / Sufficiency:** `answer` / `sufficient`
- **Verified Gold Claims:**
  - `Q-048_C1` (`entailed`, `cl.22.2`, `Rel-18`): If ssb-Index or tci-StateID is provided in RACH-LessHO, the UE may assume PDCCH DM-RS for scheduling initial PUSCH and the indicated SSB or TCI-state DL RS are quasi co-located with respect to average gain and typeA or typeD properties.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> According to 3GPP TS 38.213 Release 18 clause 22.2, if ssb-Index or tci-StateID is provided in RACH-LessHO for dynamic-grant PUSCH transmission, the UE may assume that the DM-RS antenna port associated with the PDCCH receptions for scheduling the initial PUSCH transmission and the SS/PBCH block indicated by ssb-Index or the DL RS configured by a TCI state associated with tci-StateID are quasi co-located with respect to average gain and quasi co-location 'typeA' or 'typeD' properties [949c21e3-7e4b-579e-aae1-b389401be41d].

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=17a4f40f-26fa-5aa8-8be6-c3057c99441b` | `TS 38.213` | `Rel-17` | `cl.19.1`
    ```text
    CONTEXT PATH: 19 PUSCH transmission in RRC_INACTIVE state > 19.1 Configured-grant based PUSCH transmission
    ---
    A UE can be provided a USS set by SearchSpace, or a CSS set by sdt-SearchSpace, to monitor PDCCH for detection of DCI format 0_0 with CRC scrambled by C-RNTI or CS-RNTI for scheduling PUSCH transmission or of DCI format 1_0 with CRC scrambled by C-RNTI for scheduling PDSCH receptions [12, TS 38.331]. The UE may assume that the DM-RS antenna port associated with the PDCCH receptions, the DM-RS antenna port associated with the PDSCH receptions, and the SS/PBCH block associated with the PUSCH transmission are quasi co-located with respect to average gain and quasi co-location 'typeA' or 'typeD' properties. The UE transmits a PUCCH with HARQ-ACK information associated with the PDSCH receptions as described in clause 9.2.1 using a same spatial domain transmission filter as for the last PUSCH transmission.
    For initial transmission or autonomous retransmission of an initial transport block provided for the PUSCH transmission as described in clause 18.0 in [19, TS 38.300], the UE encodes the transport block using redundancy version number 0 if the UE is not provided repK-RV.
    ```
  - **Chunk 2** — `chunk_id=8e333e54-221e-5096-8442-ba8035c9d006` | `TS 38.213` | `Rel-18` | `cl.19.1`
    ```text
    CONTEXT PATH: 19 PUSCH transmission in RRC_INACTIVE state > 19.1 Configured-grant based PUSCH transmission
    ---
    A UE can be provided a USS set by SearchSpace, or a CSS set by sdt-SearchSpace, to monitor PDCCH for detection of DCI format 0_0 with CRC scrambled by C-RNTI or CS-RNTI for scheduling PUSCH transmission or of DCI format 1_0 with CRC scrambled by C-RNTI for scheduling PDSCH receptions [12, TS 38.331]. The UE may assume that the DM-RS antenna port associated with the PDCCH receptions, the DM-RS antenna port associated with the PDSCH receptions, and the SS/PBCH block associated with the PUSCH transmission are quasi co-located with respect to average gain and quasi co-location 'typeA' or 'typeD' properties. The UE transmits a PUCCH with HARQ-ACK information associated with the PDSCH receptions as described in clause 9.2.1 using a same spatial domain transmission filter as for the last PUSCH transmission.
    For initial transmission or autonomous retransmission of an initial transport block provided for the PUSCH transmission as described in clause 18.0 in [19, TS 38.300], the UE encodes the transport block using redundancy version number 0 if the UE is not provided repK-RV.
    ```
  - **Chunk 3** — `chunk_id=83951436-05bc-5ebc-90a6-463878495462` | `TS 38.213` | `Rel-18` | `cl.19.2`
    ```text
    CONTEXT PATH: 19 PUSCH transmission in RRC_INACTIVE state > 19.2 Random-access based PUSCH transmission
    ---
    A UE can be provided by sdt-SearchSpace a CSS set to monitor, after contention resolution according to [11, TS 38.321], PDCCH for detection of a DCI format 0_0 or DCI format 1_0 with CRC scrambled by C-RNTI for scheduling respective PUSCH transmissions or PDSCH receptions; otherwise, if the UE is not provided sdt-SearchSpace, the UE monitors PDCCH according to a Type1-PDCCH CSS set as described in clause 10.1. The UE may assume that the DM-RS antenna port associated with the PDCCH receptions, the DM-RS antenna port associated with the PDSCH receptions, and the SS/PBCH block associated with the PRACH transmission are quasi co-located with respect to average gain and quasi co-location 'typeA' or 'typeD' properties.
    ```
  - **Chunk 4** — `chunk_id=d571b906-f670-5677-8cd3-d77f3eb081ea` | `TS 38.213` | `Rel-17` | `cl.19.2`
    ```text
    CONTEXT PATH: 19 PUSCH transmission in RRC_INACTIVE state > 19.2 Random-access based PUSCH transmission
    ---
    A UE can be provided by sdt-SearchSpace a CSS set to monitor, after contention resolution according to [11, TS 38.321], PDCCH for detection of a DCI format 0_0 or DCI format 1_0 with CRC scrambled by C-RNTI for scheduling respective PUSCH transmissions or PDSCH receptions; otherwise, if the UE is not provided sdt-SearchSpace, the UE monitors PDCCH according to a Type1-PDCCH CSS set as described in clause 10.1. The UE may assume that the DM-RS antenna port associated with the PDCCH receptions, the DM-RS antenna port associated with the PDSCH receptions, and the SS/PBCH block associated with the PRACH transmission are quasi co-located with respect to average gain and quasi co-location 'typeA' or 'typeD' properties.
    Annex A:
    Change history
    ```
  - **Chunk 5** — `chunk_id=949c21e3-7e4b-579e-aae1-b389401be41d` | `TS 38.213` | `Rel-18` | `cl.22.2`
    ```text
    CONTEXT PATH: 22 PUSCH transmission in RACH-less handover > 22.2 Dynamic-grant PUSCH transmission
    ---
    If ssb-Index or tci-StateID is provided in RACH-LessHO, the UE may assume that the DM-RS antenna port associated with the PDCCH receptions for scheduling initial PUSCH transmission and the SS/PBCH block indicated by ssb-Index or the DL RS configured by a TCI state associated with tci-StateID are quasi co-located with respect to average gain and quasi co-location 'typeA' or 'typeD' properties.
    Annex A (informative):
    Change history
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-048` `C1`** (`hash=f7d98478b9f2d05c`)
  - **Claim Text:** According to 3GPP TS 38.213 Release 18 clause 22.2, if ssb-Index or tci-StateID is provided in RACH-LessHO for dynamic-grant PUSCH transmission, the UE may assume that the DM-RS antenna port associated with the PDCCH receptions for scheduling the initial PUSCH transmission.
  - **Inline Citations:** `["949c21e3-7e4b-579e-aae1-b389401be41d"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-048` `C2`** (`hash=9160391c50a4b203`)
  - **Claim Text:** According to 3GPP TS 38.213 Release 18 clause 22.2, the SS/PBCH block indicated by ssb-Index or the DL RS configured by a TCI state associated with tci-StateID are quasi co-located with respect to average gain and quasi co-location 'typeA' or 'typeD' properties.
  - **Inline Citations:** `["949c21e3-7e4b-579e-aae1-b389401be41d"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-049 (8 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** Under 3GPP TS 38.322 clause 5.5, does RLC data volume calculation define a separate delay-critical RLC data volume for MAC delay status reporting?
- **Verified Expected Answer:** Ambiguous without a release qualifier due to Rel-17 -> Rel-18 specification evolution: TS 38.322 Rel-17 clause 5.5 specifies only standard RLC data volume for MAC buffer status reporting (and, if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, counts its estimated size as part of RLC data volume). TS 38.322 Rel-18 clause 5.5 adds a separate 'delay-critical RLC data volume' category for MAC delay status reporting and counts that estimated STATUS PDU size toward both RLC data volume for MAC buffer status reporting and delay-critical RLC data volume for MAC delay status reporting.
- **Expected Behavior / Sufficiency:** `answer` / `ambiguous`
- **Verified Gold Claims:**
  - `Q-049_C1` (`entailed`, `cl.5.5`, `Rel-17`): In Rel-17 TS 38.322 clause 5.5, the UE calculates only RLC data volume for MAC buffer status reporting (and if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, considers its estimated size part of RLC data volume), without delay-critical RLC data volume.
  - `Q-049_C2` (`entailed`, `cl.5.5`, `Rel-18`): In Rel-18 TS 38.322 clause 5.5, the UE additionally considers delay-critical RLC data volume for MAC delay status reporting and, if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, counts its estimated size toward both MAC buffer status reporting and MAC delay status reporting.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> Yes, under 3GPP TS 38.322 clause 5.5, RLC data volume calculation defines a separate delay-critical RLC data volume specifically for MAC delay status reporting [9b519db3-42e1-52a0-97b1-f8ce999719ba]. 
> 
> According to clause 5.5, for the purpose of MAC delay status reporting, the UE shall consider the following as delay-critical RLC data volume:
> - Delay-critical RLC SDUs and delay-critical RLC SDU segments that have not yet been included in an RLC data PDU [9b519db3-42e1-52a0-97b1-f8ce999719ba];
> - RLC data PDUs pending for initial transmission, and containing a delay-critical RLC SDU or a delay-critical RLC SDU segment [9b519db3-42e1-52a0-97b1-f8ce999719ba];
> - RLC data PDUs that are pending for retransmission (RLC AM) [9b519db3-42e1-52a0-97b1-f8ce999719ba].
> 
> Furthermore, if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, the UE estimates the size of the STATUS PDU and considers it as part of the delay-critical RLC data volume for MAC delay status reporting (as well as standard RLC data volume for MAC buffer status reporting) [9b519db3-42e1-52a0-97b1-f8ce999719ba]. A delay-critical RLC SDU is defined as an RLC SDU corresponding to a PDCP PDU indicated as delay-critical by PDCP (per TS 38.323) [d10a4db3-31dc-5298-bbad-27d8b9ef59f0].

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=f2069e28-e931-5e71-a06b-4604004bab6b` | `TS 38.322` | `Rel-17` | `cl.2`
    ```text
    CONTEXT PATH: 2 References
    ---
    [1 Scope]
    The present document specifies the NR Radio Link Control (RLC) protocol for the UE – NR radio interface.
    
    The following documents contain provisions which, through reference in this text, constitute provisions of the present document.
    -	References are either specific (identified by date of publication, edition number, version number, etc.) or non-specific.
    -	For a specific reference, subsequent revisions do not apply.
    -	For a non-specific reference, the latest version applies. In the case of a reference to a 3GPP document (including a GSM document), a non-specific reference implicitly refers to the latest version of that document in the same Release as the present document.
    [1]	3GPP TR 21.905: "Vocabulary for 3GPP Specifications".
    [2]	3GPP TS 38.300: "NR Overall Description; Stage 2".
    [3]	3GPP TS 38.321: "NR MAC protocol specification".
    [4]	3GPP TS 38.323: "NR PDCP specification".
    [5]	3GPP TS 38.331: "NR RRC Protocol specification".
    [6]	3GPP TS 23.287: "Architecture enhancements for 5G System (5GS) to support Vehicle-to-Everything (V2X) services".
    [7]	3GPP TS 38.340: "NR; Backhaul Adaptation Protocol (BAP) specification".
    [8]	3GPP TS 23.304: "Proximity based Services (ProSe) in the 5G System (5GS)".
    [9]	3GPP TS 38.351: "NR; Sidelink Relay Adaptation Protocol (SRAP) Specification".
    ```
  - **Chunk 2** — `chunk_id=d10a4db3-31dc-5298-bbad-27d8b9ef59f0` | `TS 38.322` | `Rel-18` | `cl.3.1`
    ```text
    CONTEXT PATH: 3 Definitions, symbols and abbreviations > 3.1 Definitions
    ---
    [3 Definitions, symbols and abbreviations]
    
    
    For the purposes of the present document, the terms and definitions given in TR 21.905 [1] and the following apply. A term defined in the present document takes precedence over the definition of the same term, if any, in TR 21.905 [1].
    Data field element: An RLC SDU or an RLC SDU segment that is mapped to the Data field.
    Delay-critical RLC SDU: RLC SDU corresponding to a PDCP PDU indicated as delay-critical by PDCP (see TS 38.323 [4]).
    NR sidelink communication: AS functionality enabling at least V2X Communication as defined in TS 23.287 [6] and ProSe communication (including ProSe non-Relay, UE-to-Network Relay and UE-to-UE Relay communication (including ProSe UE-to-UE Relay communication with integrated discovery)) as defined in TS 23.304 [8], between two or more nearby UEs, using NR technology but not traversing any network node.
    NR sidelink discovery: AS functionality enabling ProSe non-Relay Discovery, ProSe UE-to-Network Relay discovery and ProSe UE-to-UE Relay discovery for Proximity based Services as defined in TS 23.304 [8] between two or more nearby UEs, using NR technology but not traversing any network node.
    RLC data volume: The amount of data available for transmission in an RLC entity.
    RLC SDU segment: A segment of an RLC SDU.
    ```
  - **Chunk 3** — `chunk_id=9193451b-c76e-5557-97a5-1a4508229dc7` | `TS 38.322` | `Rel-17` | `cl.3.1`
    ```text
    CONTEXT PATH: 3 Definitions, symbols and abbreviations > 3.1 Definitions
    ---
    [3 Definitions, symbols and abbreviations]
    
    
    For the purposes of the present document, the terms and definitions given in TR 21.905 [1] and the following apply. A term defined in the present document takes precedence over the definition of the same term, if any, in TR 21.905 [1].
    Data field element: An RLC SDU or an RLC SDU segment that is mapped to the Data field.
    NR sidelink communication: AS functionality enabling at least V2X Communication as defined in TS 23.287 [6] and ProSe communication (including ProSe non-Relay and UE-to-Network Relay communication) as defined in TS 23.304 [8], between two or more nearby UEs, using NR technology but not traversing any network node.
    NR sidelink discovery: AS functionality enabling ProSe non-Relay Discovery and ProSe UE-to-Network Relay discovery for Proximity based Services as defined in TS 23.304 [8] between two or more nearby UEs, using NR technology but not traversing any network node.
    RLC data volume: The amount of data available for transmission in an RLC entity.
    RLC SDU segment: A segment of an RLC SDU.
    ```
  - **Chunk 4** — `chunk_id=9b519db3-42e1-52a0-97b1-f8ce999719ba` | `TS 38.322` | `Rel-18` | `cl.5.5`
    ```text
    CONTEXT PATH: 5 Procedures > 5.5 Data volume calculation
    ---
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
  - **Chunk 5** — `chunk_id=fe37c432-949f-523d-b32d-bbf248eaf2bb` | `TS 38.322` | `Rel-17` | `cl.5.5`
    ```text
    CONTEXT PATH: 5 Procedures > 5.5 Data volume calculation
    ---
    For the purpose of MAC buffer status reporting, the UE shall consider the following as RLC data volume:
    -	RLC SDUs and RLC SDU segments that have not yet been included in an RLC data PDU;
    -	RLC data PDUs that are pending for initial transmission;
    -	RLC data PDUs that are pending for retransmission (RLC AM).
    In addition, if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, the UE shall estimate the size of the STATUS PDU that will be transmitted in the next transmission opportunity, and consider this as part of RLC data volume.
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-049` `C1`** (`hash=29c24e3f7d4536a1`)
  - **Claim Text:** Yes, under 3GPP TS 38.322 clause 5.5, RLC data volume calculation defines a separate delay-critical RLC data volume specifically for MAC delay status reporting.
  - **Inline Citations:** `["9b519db3-42e1-52a0-97b1-f8ce999719ba"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-049` `C2`** (`hash=9811a90464a84422`)
  - **Claim Text:** According to clause 5.5, for the purpose of MAC delay status reporting, the UE shall consider the following as delay-critical RLC data volume: Delay-critical RLC SDUs.
  - **Inline Citations:** `["9b519db3-42e1-52a0-97b1-f8ce999719ba"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-049` `C3`** (`hash=28e1d89b42747d9b`)
  - **Claim Text:** According to clause 5.5, for the purpose of MAC delay status reporting, delay-critical RLC SDU segments that have not yet been included in an RLC data PDU.
  - **Inline Citations:** `["9b519db3-42e1-52a0-97b1-f8ce999719ba"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-049` `C4`** (`hash=cd7d3daa0a09257c`)
  - **Claim Text:** According to clause 5.5, for the purpose of MAC delay status reporting, the UE shall consider the following as delay-critical RLC data volume: RLC data PDUs pending for initial transmission, and containing a delay-critical RLC SDU or a delay-critical RLC SDU segment.
  - **Inline Citations:** `["9b519db3-42e1-52a0-97b1-f8ce999719ba"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-049` `C5`** (`hash=5a218c117549c2c1`)
  - **Claim Text:** According to clause 5.5, for the purpose of MAC delay status reporting, the UE shall consider the following as delay-critical RLC data volume: RLC data PDUs that are pending for retransmission (RLC AM).
  - **Inline Citations:** `["9b519db3-42e1-52a0-97b1-f8ce999719ba"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-049` `C6`** (`hash=4a41a421a685e795`)
  - **Claim Text:** Furthermore, if a STATUS PDU has been triggered.
  - **Inline Citations:** `["9b519db3-42e1-52a0-97b1-f8ce999719ba"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-049` `C7`** (`hash=b35d579727f5b83b`)
  - **Claim Text:** t-StatusProhibit is not running or has expired, the UE estimates the size of the STATUS PDU and considers it as part of the delay-critical RLC data volume for MAC delay status reporting (as well as standard RLC data volume for MAC buffer status reporting).
  - **Inline Citations:** `["9b519db3-42e1-52a0-97b1-f8ce999719ba"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-049` `C8`** (`hash=2034ebc14146c32d`)
  - **Claim Text:** A delay-critical RLC SDU is defined as an RLC SDU corresponding to a PDCP PDU indicated as delay-critical by PDCP (per TS 38.323).
  - **Inline Citations:** `["d10a4db3-31dc-5298-bbad-27d8b9ef59f0"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-050 (3 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** In 3GPP TS 38.321 Release 18 clause 5.18.36, under what three conditions are TCI states of LTM candidate cell(s) deactivated by the network or UE?
- **Verified Expected Answer:** In clause 5.18.36: (1) the network deactivates TCI state(s) for one LTM candidate cell by omitting its TCI state ID field(s) in the Candidate Cell TCI States Activation/Deactivation MAC CE; (2) the UE shall deactivate all TCI states of an LTM candidate cell upon (re-)configuration of any TCI state of that LTM candidate cell; and (3) the UE shall deactivate all TCI states of all configured LTM candidate cells for the corresponding cell group after reconfiguration with sync not triggered by LTM.
- **Expected Behavior / Sufficiency:** `answer` / `sufficient`
- **Verified Gold Claims:**
  - `Q-050_C1` (`entailed`, `cl.5.18.36`, `Rel-18`): The network deactivates TCI state(s) for one LTM candidate cell by not including the corresponding TCI state ID field(s) in the Candidate Cell TCI States Activation/Deactivation MAC CE.
  - `Q-050_C2` (`entailed`, `cl.5.18.36`, `Rel-18`): The UE shall deactivate all TCI states of an LTM candidate cell upon (re-)configuration of any TCI state of that LTM candidate cell, and deactivate all TCI states of all configured LTM candidate cells for the corresponding cell group after non-LTM reconfiguration with sync.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> According to 3GPP TS 38.321 Release 18 clause 5.18.36, the TCI states of LTM candidate cell(s) are deactivated under the following three conditions:
> 
> 1. By the network, when the network deactivates the TCI state(s) for an LTM candidate cell by not including the corresponding TCI state ID field(s) in the Candidate Cell TCI States Activation/Deactivation MAC CE [b57d0cbe-92da-5ed1-b507-7d990b074df6].
> 2. By the UE, upon (re-)configuration of any TCI state of the LTM candidate cell [b57d0cbe-92da-5ed1-b507-7d990b074df6].
> 3. By the UE, after reconfiguration with sync that is not triggered by LTM, which deactivates all TCI states of all configured LTM candidate cells for the corresponding cell group [b57d0cbe-92da-5ed1-b507-7d990b074df6].

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=b57d0cbe-92da-5ed1-b507-7d990b074df6` | `TS 38.321` | `Rel-18` | `cl.5.18.36`
    ```text
    CONTEXT PATH: 5 MAC procedures > 5.18 Handling of MAC CEs > 5.18.36 Candidate Cell TCI States Activation/Deactivation
    ---
    The network may activate and deactivate the TCI states of LTM candidate cell(s) configured in CandidateTCI-State and CandidateTCI-UL-State by sending the Candidate Cell TCI States Activation/Deactivation MAC CE described in clause 6.1.3.76. The network deactivates the TCI state(s) for one LTM candidate cell by not including the corresponding TCI state ID field(s) in the Candidate Cell TCI States Activation/Deactivation MAC CE. The UE shall deactivate all TCI states of an LTM candidate cell upon (re-)configuration of any TCI state of the LTM candidate cell. The UE shall deactivate all TCI states of all configured LTM candidate cells for the corresponding cell group after reconfiguration with sync that is not triggered by LTM.
    The MAC entity shall:
    1>	if the MAC entity receives a Candidate Cell TCI States Activation/Deactivation MAC CE on a Serving Cell:
    2>	indicate to lower layers the information regarding the Candidate Cell TCI States Activation/Deactivation MAC CE.
    ```
  - **Chunk 2** — `chunk_id=10c02c05-9d5a-53ea-9b33-c0c1400e8ba9` | `TS 38.321` | `Rel-18` | `cl.5.18.4`
    ```text
    CONTEXT PATH: 5 MAC procedures > 5.18 Handling of MAC CEs > 5.18.4 Activation/Deactivation of UE-specific PDSCH TCI state
    ---
    The network may activate and deactivate the configured TCI states for PDSCH of a Serving Cell or a set of Serving Cells configured in simultaneousTCI-UpdateList1 or simultaneousTCI-UpdateList2 by sending the TCI States Activation/Deactivation for UE-specific PDSCH MAC CE described in clause 6.1.3.14. The network may activate and deactivate the configured TCI states for a codepoint of the DCI Transmission configuration indication field as specified in TS 38.212 [9] for PDSCH of a Serving Cell by sending the Enhanced TCI States Activation/Deactivation for UE-specific PDSCH MAC CE described in clause 6.1.3.24. The configured TCI states for PDSCH are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
    The MAC entity shall:
    1>	if the MAC entity receives a TCI States Activation/Deactivation for UE-specific PDSCH MAC CE on a Serving Cell:
    2>	indicate to lower layers the information regarding the TCI States Activation/Deactivation for UE-specific PDSCH MAC CE.
    1>	if the MAC entity receives an Enhanced TCI States Activation/Deactivation for UE-specific PDSCH MAC CE on a Serving Cell:
    2>	indicate to lower layers the information regarding the Enhanced TCI States Activation/Deactivation for UE-specific PDSCH MAC CE.
    ```
  - **Chunk 3** — `chunk_id=c5ff8c53-2683-59e3-a9d4-274b8dab630c` | `TS 38.321` | `Rel-17` | `cl.5.18.4`
    ```text
    CONTEXT PATH: 5 MAC procedures > 5.18 Handling of MAC CEs > 5.18.4 Activation/Deactivation of UE-specific PDSCH TCI state
    ---
    The network may activate and deactivate the configured TCI states for PDSCH of a Serving Cell or a set of Serving Cells configured in simultaneousTCI-UpdateList1 or simultaneousTCI-UpdateList2 by sending the TCI States Activation/Deactivation for UE-specific PDSCH MAC CE described in clause 6.1.3.14. The network may activate and deactivate the configured TCI states for a codepoint of the DCI Transmission configuration indication field as specified in TS 38.212 [9] for PDSCH of a Serving Cell by sending the Enhanced TCI States Activation/Deactivation for UE-specific PDSCH MAC CE described in clause 6.1.3.24. The configured TCI states for PDSCH are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
    The MAC entity shall:
    1>	if the MAC entity receives a TCI States Activation/Deactivation for UE-specific PDSCH MAC CE on a Serving Cell:
    2>	indicate to lower layers the information regarding the TCI States Activation/Deactivation for UE-specific PDSCH MAC CE.
    1>	if the MAC entity receives an Enhanced TCI States Activation/Deactivation for UE-specific PDSCH MAC CE on a Serving Cell:
    2>	indicate to lower layers the information regarding the Enhanced TCI States Activation/Deactivation for UE-specific PDSCH MAC CE.
    ```
  - **Chunk 4** — `chunk_id=594e82a5-ba83-5bec-b5ff-59cec34a89d2` | `TS 38.321` | `Rel-17` | `cl.6.1.3.14`
    ```text
    CONTEXT PATH: 6 Protocol Data Units, formats and parameters > 6.1 Protocol Data Units > 6.1.3 MAC Control Elements (CEs) > 6.1.3.14 TCI States Activation/Deactivation for UE-specific PDSCH MAC CE
    ---
    -	Ti: If there is a TCI state with TCI-StateId i as specified in TS 38.331 [5], this field indicates the activation/deactivation status of the TCI state with TCI-StateId i, otherwise MAC entity shall ignore the Ti field. The Ti field is set to 1 to indicate that the TCI state with TCI-StateId i shall be activated and mapped to the codepoint of the DCI Transmission Configuration Indication field, as specified in TS 38.214 [7]. The Ti field is set to 0 to indicate that the TCI state with TCI-StateId i shall be deactivated and is not mapped to the codepoint of the DCI Transmission Configuration Indication field. The codepoint to which the TCI State is mapped is determined by its ordinal position among all the TCI States with Ti field set to 1, i.e. the first TCI State with Ti field set to 1 shall be mapped to the codepoint value 0, second TCI State with Ti field set to 1 shall be mapped to the codepoint value 1 and so on. The maximum number of activated TCI states is 8. The activated TCI states can be associated with at most one PCI different from the Serving Cell PCI at a time;
    ```
  - **Chunk 5** — `chunk_id=ccae33bc-7927-55cc-a34d-88efdb8e3696` | `TS 38.321` | `Rel-18` | `cl.6.1.3.14`
    ```text
    CONTEXT PATH: 6 Protocol Data Units, formats and parameters > 6.1 Protocol Data Units > 6.1.3 MAC Control Elements (CEs) > 6.1.3.14 TCI States Activation/Deactivation for UE-specific PDSCH MAC CE
    ---
    -	Ti: If there is a TCI state with TCI-StateId i as specified in TS 38.331 [5], this field indicates the activation/deactivation status of the TCI state with TCI-StateId i, otherwise MAC entity shall ignore the Ti field. The Ti field is set to 1 to indicate that the TCI state with TCI-StateId i shall be activated and mapped to the codepoint of the DCI Transmission Configuration Indication field, as specified in TS 38.214 [7]. The Ti field is set to 0 to indicate that the TCI state with TCI-StateId i shall be deactivated and is not mapped to the codepoint of the DCI Transmission Configuration Indication field. The codepoint to which the TCI State is mapped is determined by its ordinal position among all the TCI States with Ti field set to 1, i.e. the first TCI State with Ti field set to 1 shall be mapped to the codepoint value 0, second TCI State with Ti field set to 1 shall be mapped to the codepoint value 1 and so on. The maximum number of activated TCI states is 8. The activated TCI states can be associated with at most one PCI different from the Serving Cell PCI at a time;
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-050` `C1`** (`hash=bb63a60f05893410`)
  - **Claim Text:** According to 3GPP TS 38.321 Release 18 clause 5.18.36, the TCI states of LTM candidate cell(s) are deactivated under the following three conditions: By the network, when the network deactivates the TCI state(s) for an LTM candidate cell by not including the corresponding TCI state ID field(s) in the Candidate Cell TCI States Activation/Deactivation MAC CE.
  - **Inline Citations:** `["b57d0cbe-92da-5ed1-b507-7d990b074df6"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-050` `C2`** (`hash=841b1789555abffa`)
  - **Claim Text:** According to 3GPP TS 38.321 Release 18 clause 5.18.36, the TCI states of LTM candidate cell(s) are deactivated under the following three conditions: By the UE, upon (re-)configuration of any TCI state of the LTM candidate cell.
  - **Inline Citations:** `["b57d0cbe-92da-5ed1-b507-7d990b074df6"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-050` `C3`** (`hash=3698b41c1eb8ee8c`)
  - **Claim Text:** According to 3GPP TS 38.321 Release 18 clause 5.18.36, the TCI states of LTM candidate cell(s) are deactivated under the following three conditions: By the UE, after reconfiguration with sync that is not triggered by LTM, which deactivates all TCI states of all configured LTM candidate cells for the corresponding cell group.
  - **Inline Citations:** `["b57d0cbe-92da-5ed1-b507-7d990b074df6"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-051 (5 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** In 3GPP TS 38.331 Release 18 clause 5.10.2.2, when is applying multicast MCCH information acquisition optional ('may') versus mandatory ('shall') for a UE in RRC_INACTIVE, and is delta configuration applicable?
- **Verified Expected Answer:** A UE configured to receive MBS multicast services in RRC_INACTIVE 'may' apply multicast MCCH information acquisition upon receiving GroupPaging in the paging message, whereas a UE receiving MBS multicast data in RRC_INACTIVE 'shall' apply it upon receiving a multicast MCCH information change notification. Unless explicitly stated otherwise in the procedural specification, delta configuration is not applicable: the procedure overwrites any stored multicast MCCH information and the UE discontinues using any field absent in multicast MCCH information.
- **Expected Behavior / Sufficiency:** `answer` / `sufficient`
- **Verified Gold Claims:**
  - `Q-051_C1` (`entailed`, `cl.5.10.2.2`, `Rel-18`): A UE configured to receive MBS multicast services in RRC_INACTIVE may apply the multicast MCCH information acquisition procedure upon receiving GroupPaging in the paging message.
  - `Q-051_C2` (`entailed`, `cl.5.10.2.2`, `Rel-18`): A UE receiving MBS multicast data in RRC_INACTIVE shall apply the multicast MCCH information acquisition procedure upon receiving a notification that the multicast MCCH information has changed.
  - `Q-051_C3` (`entailed`, `cl.5.10.2.2`, `Rel-18`): Unless explicitly stated otherwise in the procedural specification, delta configuration is not applicable for multicast MCCH information because stored multicast MCCH information is overwritten and the UE discontinues using a field if it is absent.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> According to 3GPP TS 38.331 Release 18 clause 5.10.2.2, the application of multicast MCCH information acquisition for a UE in RRC_INACTIVE is categorized as follows:
> 
> - **Optional ("may")**: Applying the multicast MCCH information acquisition procedure is optional upon receiving GroupPaging in the paging message [f1676247-e181-5609-ae89-eb01cafd0c0f]. It is also applied upon PTM configuration update and upon selection/reselection to a new cell providing SIB24 (unless the UE is aware that its joined multicast sessions are not available for RRC_INACTIVE in the new cell) [f1676247-e181-5609-ae89-eb01cafd0c0f].
> - **Mandatory ("shall")**: A UE that is actively receiving MBS multicast data in RRC_INACTIVE **shall** apply the multicast MCCH information acquisition procedure upon receiving a notification that the multicast MCCH information has changed [f1676247-e181-5609-ae89-eb01cafd0c0f].
> 
> **Applicability of Delta Configuration**: 
> Delta configuration is **not applicable** for multicast MCCH information [f1676247-e181-5609-ae89-eb01cafd0c0f]. Unless explicitly stated otherwise, the multicast MCCH information acquisition procedure completely overwrites any stored multicast MCCH information, and the UE must discontinue using any field if it is absent in the updated multicast MCCH information [f1676247-e181-5609-ae89-eb01cafd0c0f].

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=f1676247-e181-5609-ae89-eb01cafd0c0f` | `TS 38.331` | `Rel-18` | `cl.5.10.2.2`
    ```text
    CONTEXT PATH: 5 Procedures > 5.10 MBS multicast reception in RRC_INACTIVE > 5.10.2 Multicast MCCH information acquisition > 5.10.2.2 Initiation
    ---
    If configured to receive MBS multicast services in RRC_INACTIVE, a UE applies the multicast MCCH information acquisition procedure for PTM configuration update and upon selection to a new cell (i.e., different from the cell where the UE was configured to receive multicast in RRC_CONNECTED) providing SIB24 or reselection to a cell providing SIB24 (except in case the UE is aware that the multicast sessions that the UE has joined are not available for RRC_INACTIVE in the new cell) and may apply the multicast MCCH information acquisition procedure upon receiving GroupPaging in the paging message. A UE that is receiving MBS multicast data in RRC_INACTIVE shall apply the multicast MCCH information acquisition procedure upon receiving a notification that the multicast MCCH information has changed.
    NOTE:	It is up to UE implementation how to address a possibility of the UE missing a multicast MCCH change notification.
    Unless explicitly stated otherwise in the procedural specification, the multicast MCCH information acquisition procedure overwrites any stored multicast MCCH information as specified in 5.10.1.1, i.e. delta configuration is not applicable for multicast MCCH information and the UE discontinues using a field if it is absent in multicast MCCH information.
    ```
  - **Chunk 2** — `chunk_id=9c094b9f-b36f-5b82-9298-710e0e6062a6` | `TS 38.331` | `Rel-18` | `cl.5.10.3.1`
    ```text
    CONTEXT PATH: 5 Procedures > 5.10 MBS multicast reception in RRC_INACTIVE > 5.10.3 MRB configuration > 5.10.3.1 General
    ---
    [5.10.3 MRB configuration]
    
    
    The multicast MRB configuration procedure is used by the UE in RRC_INACTIVE state to configure PDCP, RLC, MAC entities and the physical layer upon PTM configuration update and moving to a cell providing SIB24. The UE may perform multicast MRB modification or release/establishment when PTM configuration is updated via multicast MCCH or when it moves to a cell where the PDCP COUNT of the corresponding multicast MRB is not synchronized within the RNA. The UE may perform multicast MRB modification when it moves to a cell where the PDCP COUNT of the corresponding multicast MRB is synchronized within the RNA. The UE resets MAC upon cell selection or reselection.
    NOTE:	How to perform modification of a multicast MRB which is already configured in the UE is left to UE implementation.
    Upon moving to a cell where the PDCP COUNT of a multicast MRB is not synchronized, an indication is sent to the lower layer to inform the PDCP COUNT non-synchronization of the corresponding multicast MRB. Upon transition from RRC_CONNECTED to RRC_INACTIVE in the same cell, the UE can continue using the multicast MRBs used in RRC_CONNECTED and in this case, the same LCIDs are used for the same multicast MRBs. Upon transition from RRC_INACTIVE to RRC_CONNECTED, the UE releases the MRBs configured in RRCRelease or multicast MCCH and performs delta configuration based on the stored MRB configuration from RRC_CONNECTED, if not indicated to perform full configuration.
    ```
  - **Chunk 3** — `chunk_id=d9ad1d25-a1dc-5a90-9b92-298b05a2cee5` | `TS 38.331` | `Rel-18` | `cl.5.3.13.1`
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
  - **Chunk 4** — `chunk_id=0ebf8935-ad49-512f-a308-8bf2c67bb12b` | `TS 38.331` | `Rel-17` | `cl.5.9.2.2`
    ```text
    CONTEXT PATH: 5 Procedures > 5.9 MBS Broadcast > 5.9.2 MCCH information acquisition > 5.9.2.2 Initiation
    ---
    A UE shall apply the MCCH information acquisition procedure upon becoming interested to receive MBS broadcast services. A UE interested to receive MBS broadcast services shall apply the MCCH information acquisition procedure upon entering the cell providing SIB20 (e.g. upon power on, following UE mobility), upon receiving SIB20 of an SCell via dedicated signalling and upon receiving a notification that the MCCH information has changed due to the start of new MBS service(s). A UE that is receiving data via broadcast MRB shall apply the MCCH information acquisition procedure upon receiving a notification that the MCCH information has changed due to MCCH information modification other than the change caused by the start of new MBS service(s).
    NOTE 1:	It is up to UE implementation how to address a possibility of the UE missing an MCCH change notification.
    NOTE 2:	It is up to UE implementation to use the cell/tracking area list in the USD to avoid acquiring the MCCH when the UE is outside the MBS service area of the MBS broadcast service.
    Unless explicitly stated otherwise in the procedural specification, the MCCH information acquisition procedure overwrites any stored MCCH information, i.e. delta configuration is not applicable for MCCH information and the UE discontinues using a field if it is absent in MCCH information.
    ```
  - **Chunk 5** — `chunk_id=32448abd-8cd1-564f-ba3d-148f42270667` | `TS 38.331` | `Rel-18` | `cl.5.9.2.2`
    ```text
    CONTEXT PATH: 5 Procedures > 5.9 MBS Broadcast > 5.9.2 MCCH information acquisition > 5.9.2.2 Initiation
    ---
    A UE shall apply the MCCH information acquisition procedure upon becoming interested to receive MBS broadcast services. A UE interested to receive MBS broadcast services shall apply the MCCH information acquisition procedure upon entering the cell providing SIB20 (e.g. upon power on, following UE mobility), upon receiving SIB20 of an SCell via dedicated signalling and upon receiving a notification that the MCCH information has changed due to the start of new MBS service(s). A UE that is receiving data via broadcast MRB shall apply the MCCH information acquisition procedure upon receiving a notification that the MCCH information has changed due to MCCH information modification other than the change caused by the start of new MBS service(s).
    NOTE 1:	It is up to UE implementation how to address a possibility of the UE missing an MCCH change notification.
    NOTE 2:	It is up to UE implementation to use the cell/tracking area list in the USD to avoid acquiring the MCCH when the UE is outside the MBS service area of the MBS broadcast service.
    Unless explicitly stated otherwise in the procedural specification, the MCCH information acquisition procedure overwrites any stored MCCH information, i.e. delta configuration is not applicable for MCCH information and the UE discontinues using a field if it is absent in MCCH information.
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-051` `C1`** (`hash=9de6502ee245cf07`)
  - **Claim Text:** According to 3GPP TS 38.331 Release 18 clause 5.10.2.2, the application of multicast MCCH information acquisition for a UE in RRC_INACTIVE is categorized as follows: Optional ("may"): Applying the multicast MCCH information acquisition procedure is optional upon receiving GroupPaging in the paging message.
  - **Inline Citations:** `["f1676247-e181-5609-ae89-eb01cafd0c0f"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-051` `C2`** (`hash=86eb19b41ada6b00`)
  - **Claim Text:** It is also applied upon PTM configuration update and upon selection/reselection to a new cell providing SIB24 (unless the UE is aware that its joined multicast sessions are not available for RRC_INACTIVE in the new cell).
  - **Inline Citations:** `["f1676247-e181-5609-ae89-eb01cafd0c0f"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-051` `C3`** (`hash=51323d14fc1b8a50`)
  - **Claim Text:** According to 3GPP TS 38.331 Release 18 clause 5.10.2.2, the application of multicast MCCH information acquisition for a UE in RRC_INACTIVE is categorized as follows: Mandatory ("shall"): A UE that is actively receiving MBS multicast data in RRC_INACTIVE shall apply the multicast MCCH information acquisition procedure upon receiving a notification that the multicast MCCH information has changed.
  - **Inline Citations:** `["f1676247-e181-5609-ae89-eb01cafd0c0f"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-051` `C4`** (`hash=ddde05abceb75941`)
  - **Claim Text:** Delta configuration is not applicable for multicast MCCH information.
  - **Inline Citations:** `["f1676247-e181-5609-ae89-eb01cafd0c0f"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-051` `C5`** (`hash=99d2d50a07bec79b`)
  - **Claim Text:** Unless explicitly stated otherwise, the multicast MCCH information acquisition procedure completely overwrites any stored multicast MCCH information, and the UE must discontinue using any field if it is absent in the updated multicast MCCH information.
  - **Inline Citations:** `["f1676247-e181-5609-ae89-eb01cafd0c0f"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-052 (3 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** In 3GPP TS 38.321 Release 18 clause 5.18.33, what distinguishes the network's optional ('may') use of the Enhanced Unified TCI States Activation/Deactivation MAC CE from the MAC entity's mandatory ('shall') action upon receiving it?
- **Verified Expected Answer:** The network 'may' activate and deactivate configured unified TCI states (which are initially deactivated upon upper-layer (re-)configuration and after reconfiguration with sync) by sending the Enhanced Unified TCI States Activation/Deactivation MAC CE, whereas upon receiving it on a Serving Cell the MAC entity 'shall' indicate the MAC CE information to lower layers.
- **Expected Behavior / Sufficiency:** `answer` / `sufficient`
- **Verified Gold Claims:**
  - `Q-052_C1` (`entailed`, `cl.5.18.33`, `Rel-18`): The network may activate and deactivate configured unified TCI states of a Serving Cell or simultaneousU-TCI-UpdateList set by sending the Enhanced Unified TCI States Activation/Deactivation MAC CE.
  - `Q-052_C2` (`entailed`, `cl.5.18.33`, `Rel-18`): Upon receiving an Enhanced Unified TCI States Activation/Deactivation MAC CE on a Serving Cell, the MAC entity shall indicate the information regarding that MAC CE to lower layers.
  - `Q-052_C3` (`entailed`, `cl.5.18.33`, `Rel-18`): The configured unified TCI states are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> According to 3GPP TS 38.321 Release 18 clause 5.18.33, the distinction between the network's optional action and the MAC entity's mandatory action regarding the Enhanced Unified TCI States Activation/Deactivation MAC CE is defined as follows:
> 
> 1. Network's optional ('may') action: The network has the discretion to activate and deactivate the configured unified TCI states of a Serving Cell or a set of Serving Cells (configured in simultaneousU-TCI-UpdateList1, simultaneousU-TCI-UpdateList2, simultaneousU-TCI-UpdateList3, or simultaneousU-TCI-UpdateList4) by sending the Enhanced Unified TCI States Activation/Deactivation MAC CE (described in clauses 6.1.3.70 and 6.1.3.71) [21f2c8b9-06f7-5781-be15-00f6fc7b010b].
> 
> 2. MAC entity's mandatory ('shall') action: Upon reception, the MAC entity is strictly required to act. Specifically, if the MAC entity receives an Enhanced Unified TCI States Activation/Deactivation MAC CE on a Serving Cell, it shall indicate to lower layers the information regarding the received MAC CE [21f2c8b9-06f7-5781-be15-00f6fc7b010b].

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=98c497b5-d6b2-5d18-9bb2-db33a966375f` | `TS 38.321` | `Rel-18` | `cl.5.18.23`
    ```text
    CONTEXT PATH: 5 MAC procedures > 5.18 Handling of MAC CEs > 5.18.23 Unified TCI States Activation/Deactivation MAC CE
    ---
    The network may activate and deactivate the configured unified TCI states of a Serving Cell or a set of Serving Cells configured in simultaneousU-TCI-UpdateList1, simultaneousU-TCI-UpdateList2, simultaneousU-TCI-UpdateList3 or simultaneousU-TCI-UpdateList4 by sending the Unified TCI States Activation/Deactivation MAC CE described in clause 6.1.3.47. The configured unified TCI states are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
    The MAC entity shall:
    1>	if the MAC entity receives a Unified TCI States Activation/Deactivation MAC CE on a Serving Cell:
    2>	indicate to lower layers the information regarding the Unified TCI States Activation/Deactivation MAC CE.
    ```
  - **Chunk 2** — `chunk_id=55166c9a-4f4a-51dd-be26-660d8a91d71c` | `TS 38.321` | `Rel-17` | `cl.5.18.23`
    ```text
    CONTEXT PATH: 5 MAC procedures > 5.18 Handling of MAC CEs > 5.18.23 Unified TCI States Activation/Deactivation MAC CE
    ---
    The network may activate and deactivate the configured unified TCI states of a Serving Cell or a set of Serving Cells configured in simultaneousU-TCI-UpdateList1, simultaneousU-TCI-UpdateList2, simultaneousU-TCI-UpdateList3 or simultaneousU-TCI-UpdateList4 by sending the Unified TCI States Activation/Deactivation MAC CE described in clause 6.1.3.47. The configured unified TCI states are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
    The MAC entity shall:
    1>	if the MAC entity receives a Unified TCI States Activation/Deactivation MAC CE on a Serving Cell:
    2>	indicate to lower layers the information regarding the Unified TCI States Activation/Deactivation MAC CE.
    ```
  - **Chunk 3** — `chunk_id=21f2c8b9-06f7-5781-be15-00f6fc7b010b` | `TS 38.321` | `Rel-18` | `cl.5.18.33`
    ```text
    CONTEXT PATH: 5 MAC procedures > 5.18 Handling of MAC CEs > 5.18.33 Enhanced Unified TCI States Activation/Deactivation MAC CE
    ---
    The network may activate and deactivate the configured unified TCI states of a Serving Cell or a set of Serving Cells configured in simultaneousU-TCI-UpdateList1, simultaneousU-TCI-UpdateList2, simultaneousU-TCI-UpdateList3 or simultaneousU-TCI-UpdateList4 by sending the Enhanced Unified TCI States Activation/Deactivation MAC CE described in clause 6.1.3.70 and 6.1.3.71. The configured unified TCI states are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
    The MAC entity shall:
    1>	if the MAC entity receives an Enhanced Unified TCI States Activation/Deactivation MAC CE on a Serving Cell:
    2>	indicate to lower layers the information regarding the Enhanced Unified TCI States Activation/Deactivation MAC CE.
    ```
  - **Chunk 4** — `chunk_id=10c02c05-9d5a-53ea-9b33-c0c1400e8ba9` | `TS 38.321` | `Rel-18` | `cl.5.18.4`
    ```text
    CONTEXT PATH: 5 MAC procedures > 5.18 Handling of MAC CEs > 5.18.4 Activation/Deactivation of UE-specific PDSCH TCI state
    ---
    The network may activate and deactivate the configured TCI states for PDSCH of a Serving Cell or a set of Serving Cells configured in simultaneousTCI-UpdateList1 or simultaneousTCI-UpdateList2 by sending the TCI States Activation/Deactivation for UE-specific PDSCH MAC CE described in clause 6.1.3.14. The network may activate and deactivate the configured TCI states for a codepoint of the DCI Transmission configuration indication field as specified in TS 38.212 [9] for PDSCH of a Serving Cell by sending the Enhanced TCI States Activation/Deactivation for UE-specific PDSCH MAC CE described in clause 6.1.3.24. The configured TCI states for PDSCH are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
    The MAC entity shall:
    1>	if the MAC entity receives a TCI States Activation/Deactivation for UE-specific PDSCH MAC CE on a Serving Cell:
    2>	indicate to lower layers the information regarding the TCI States Activation/Deactivation for UE-specific PDSCH MAC CE.
    1>	if the MAC entity receives an Enhanced TCI States Activation/Deactivation for UE-specific PDSCH MAC CE on a Serving Cell:
    2>	indicate to lower layers the information regarding the Enhanced TCI States Activation/Deactivation for UE-specific PDSCH MAC CE.
    ```
  - **Chunk 5** — `chunk_id=c5ff8c53-2683-59e3-a9d4-274b8dab630c` | `TS 38.321` | `Rel-17` | `cl.5.18.4`
    ```text
    CONTEXT PATH: 5 MAC procedures > 5.18 Handling of MAC CEs > 5.18.4 Activation/Deactivation of UE-specific PDSCH TCI state
    ---
    The network may activate and deactivate the configured TCI states for PDSCH of a Serving Cell or a set of Serving Cells configured in simultaneousTCI-UpdateList1 or simultaneousTCI-UpdateList2 by sending the TCI States Activation/Deactivation for UE-specific PDSCH MAC CE described in clause 6.1.3.14. The network may activate and deactivate the configured TCI states for a codepoint of the DCI Transmission configuration indication field as specified in TS 38.212 [9] for PDSCH of a Serving Cell by sending the Enhanced TCI States Activation/Deactivation for UE-specific PDSCH MAC CE described in clause 6.1.3.24. The configured TCI states for PDSCH are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
    The MAC entity shall:
    1>	if the MAC entity receives a TCI States Activation/Deactivation for UE-specific PDSCH MAC CE on a Serving Cell:
    2>	indicate to lower layers the information regarding the TCI States Activation/Deactivation for UE-specific PDSCH MAC CE.
    1>	if the MAC entity receives an Enhanced TCI States Activation/Deactivation for UE-specific PDSCH MAC CE on a Serving Cell:
    2>	indicate to lower layers the information regarding the Enhanced TCI States Activation/Deactivation for UE-specific PDSCH MAC CE.
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-052` `C1`** (`hash=f117695a73ee0248`)
  - **Claim Text:** According to 3GPP TS 38.321 Release 18 clause 5.18.33, the distinction between the network's optional action and the MAC entity's mandatory action regarding the Enhanced Unified TCI States Activation/Deactivation MAC CE is defined as follows: Network's optional ('may') action: The network has the discretion to activate and deactivate the configured unified TCI states of a Serving Cell or a set of Serving Cells (configured in simultaneousU-TCI-UpdateList1, simultaneousU-TCI-UpdateList2, simultaneousU-TCI-UpdateList3, or simultaneousU-TCI-UpdateList4) by sending the Enhanced Unified TCI States Activation/Deactivation MAC CE (described in clauses 6.1.3.70 and 6.1.3.71).
  - **Inline Citations:** `["21f2c8b9-06f7-5781-be15-00f6fc7b010b"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-052` `C2`** (`hash=bcc2683bc481a610`)
  - **Claim Text:** According to 3GPP TS 38.321 Release 18 clause 5.18.33, the distinction between the network's optional action and the MAC entity's mandatory action regarding the Enhanced Unified TCI States Activation/Deactivation MAC CE is defined as follows: MAC entity's mandatory ('shall') action: Upon reception, the MAC entity is strictly required to act.
  - **Inline Citations:** `[]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-052` `C3`** (`hash=d84bcbd044acb6fa`)
  - **Claim Text:** Specifically, if the MAC entity receives an Enhanced Unified TCI States Activation/Deactivation MAC CE on a Serving Cell, it shall indicate to lower layers the information regarding the received MAC CE.
  - **Inline Citations:** `["21f2c8b9-06f7-5781-be15-00f6fc7b010b"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-053 (3 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** According to 3GPP TS 38.322 Release 17 clause 5.2.2.1.1, what mandatory rules govern how a transmitting UM RLC entity sets the UMD PDU Sequence Number and increments TX_Next?
- **Verified Expected Answer:** When submitting a UMD PDU to lower layer, the transmitting UM RLC entity shall set the SN of the UMD PDU to TX_Next if the UMD PDU contains a segment of an RLC SDU, and shall increment TX_Next by one if the UMD PDU contains a segment that maps to the last byte of an RLC SDU.
- **Expected Behavior / Sufficiency:** `answer` / `sufficient`
- **Verified Gold Claims:**
  - `Q-053_C1` (`entailed`, `cl.5.2.2.1.1`, `Rel-17`): When submitting a UMD PDU to lower layer, if the UMD PDU contains a segment of an RLC SDU, the transmitting UM RLC entity shall set the SN of the UMD PDU to TX_Next.
  - `Q-053_C2` (`entailed`, `cl.5.2.2.1.1`, `Rel-17`): When submitting a UMD PDU to lower layer, if the UMD PDU contains a segment that maps to the last byte of an RLC SDU, the transmitting UM RLC entity shall increment TX_Next by one.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> According to 3GPP TS 38.322 Release 17 clause 5.2.2.1.1, when submitting a UMD PDU to the lower layer, the transmitting Unacknowledged Mode (UM) RLC entity must follow these mandatory rules regarding the Sequence Number (SN) and the state variable TX_Next:
> - If the UMD PDU contains a segment of an RLC SDU, it shall set the SN of the UMD PDU to TX_Next [7b1ef0e2-7a4c-5a87-aa75-a2723d303d09].
> - If the UMD PDU contains a segment that maps to the last byte of an RLC SDU, it shall increment TX_Next by one [7b1ef0e2-7a4c-5a87-aa75-a2723d303d09].

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=7b1ef0e2-7a4c-5a87-aa75-a2723d303d09` | `TS 38.322` | `Rel-17` | `cl.5.2.2.1.1`
    ```text
    CONTEXT PATH: 5 Procedures > 5.2 Data transfer procedures > 5.2.2 UM data transfer > 5.2.2.1 Transmit operations > 5.2.2.1.1 General
    ---
    [5.2.2.1 Transmit operations]
    [5.2.2 UM data transfer]
    
    When submitting a UMD PDU to lower layer, the transmitting UM RLC entity shall:
    -	if the UMD PDU contains a segment of an RLC SDU, set the SN of the UMD PDU to TX_Next;
    -	if the UMD PDU contains a segment that maps to the last byte of an RLC SDU, then increment TX_Next by one.
    ```
  - **Chunk 2** — `chunk_id=1ad8f00d-043b-553d-8469-178a69926d9f` | `TS 38.322` | `Rel-18` | `cl.5.2.2.1.1`
    ```text
    CONTEXT PATH: 5 Procedures > 5.2 Data transfer procedures > 5.2.2 UM data transfer > 5.2.2.1 Transmit operations > 5.2.2.1.1 General
    ---
    [5.2.2.1 Transmit operations]
    [5.2.2 UM data transfer]
    
    When submitting a UMD PDU to lower layer, the transmitting UM RLC entity shall:
    -	if the UMD PDU contains a segment of an RLC SDU, set the SN of the UMD PDU to TX_Next;
    -	if the UMD PDU contains a segment that maps to the last byte of an RLC SDU, then increment TX_Next by one.
    ```
  - **Chunk 3** — `chunk_id=6c9c894f-eac9-5607-af10-1baeeed8843e` | `TS 38.322` | `Rel-17` | `cl.5.2.3.1.1`
    ```text
    CONTEXT PATH: 5 Procedures > 5.2 Data transfer procedures > 5.2.3 AM data transfer > 5.2.3.1 Transmit operations > 5.2.3.1.1 General
    ---
    [5.2.3.1 Transmit operations]
    [5.2.3 AM data transfer]
    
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
    ```
  - **Chunk 4** — `chunk_id=3dca58a9-78fa-5c34-9da7-261c8e419e59` | `TS 38.322` | `Rel-18` | `cl.5.2.3.1.1`
    ```text
    CONTEXT PATH: 5 Procedures > 5.2 Data transfer procedures > 5.2.3 AM data transfer > 5.2.3.1 Transmit operations > 5.2.3.1.1 General
    ---
    [5.2.3.1 Transmit operations]
    [5.2.3 AM data transfer]
    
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
    ```
  - **Chunk 5** — `chunk_id=52b0fb36-8169-528a-80b9-eb613fc5aa1d` | `TS 38.322` | `Rel-17` | `cl.5.3.2`
    ```text
    CONTEXT PATH: 5 Procedures > 5.3 ARQ procedures > 5.3.2 Retransmission
    ---
    The transmitting side of an AM RLC entity can receive a negative acknowledgement (notification of reception failure by its peer AM RLC entity) for an RLC SDU or an RLC SDU segment by the following:
    -	STATUS PDU from its peer AM RLC entity.
    When receiving a negative acknowledgement for an RLC SDU or an RLC SDU segment by a STATUS PDU from its peer AM RLC entity, the transmitting side of the AM RLC entity shall:
    -	if the SN of the corresponding RLC SDU falls within the range TX_Next_Ack <= SN < = the highest SN of the AMD PDU among the AMD PDUs submitted to lower layer:
    -	consider the RLC SDU or the RLC SDU segment for which a negative acknowledgement was received for retransmission.
    When an RLC SDU or an RLC SDU segment is considered for retransmission, the transmitting side of the AM RLC entity shall:
    -	if the RLC SDU or RLC SDU segment is considered for retransmission for the first time:
    -	set the RETX_COUNT associated with the RLC SDU to zero.
    -	else, if it (the RLC SDU or the RLC SDU segment that is considered for retransmission) is not pending for retransmission already and the RETX_COUNT associated with the RLC SDU has not been incremented due to another negative acknowledgment in the same STATUS PDU:
    -	increment the RETX_COUNT.
    -	if RETX_COUNT = maxRetxThreshold:
    -	indicate to upper layers that max retransmission has been reached.
    When retransmitting an RLC SDU or an RLC SDU segment, the transmitting side of an AM RLC entity shall:
    -	if needed, segment the RLC SDU or the RLC SDU segment;
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-053` `C1`** (`hash=5700d2490c9156a4`)
  - **Claim Text:** According to 3GPP TS 38.322 Release 17 clause 5.2.2.1.1, when submitting a UMD PDU to the lower layer, the transmitting Unacknowledged Mode (UM) RLC entity must follow these mandatory rules regarding the Sequence Number (SN).
  - **Inline Citations:** `["7b1ef0e2-7a4c-5a87-aa75-a2723d303d09"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-053` `C2`** (`hash=80363034bf0516bc`)
  - **Claim Text:** According to 3GPP TS 38.322 Release 17 clause 5.2.2.1.1, the state variable TX_Next: If the UMD PDU contains a segment of an RLC SDU, it shall set the SN of the UMD PDU to TX_Next.
  - **Inline Citations:** `["7b1ef0e2-7a4c-5a87-aa75-a2723d303d09"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-053` `C3`** (`hash=47ed1e0bc6760706`)
  - **Claim Text:** According to 3GPP TS 38.322 Release 17 clause 5.2.2.1.1, the state variable TX_Next: If the UMD PDU contains a segment that maps to the last byte of an RLC SDU, it shall increment TX_Next by one.
  - **Inline Citations:** `["7b1ef0e2-7a4c-5a87-aa75-a2723d303d09"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-054 (8 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** Combining 3GPP TS 38.323 Release 18 clauses 5.16.1 and 6.3.15, when does the transmitting PDCP entity trigger an uplink PDCP SN gap report, what is the bit length and meaning of the FDC field, and what limits the Discard Bitmap length?
- **Verified Expected Answer:** For UM/AM DRBs configured with sn-GapReport, the transmitting PDCP entity triggers a PDCP SN gap report when PDCP SDU(s) are discarded per clause 5.3 without having been submitted by any RLC entity to lower layers while at least one stored PDCP SDU has a larger COUNT value. FDC is a 32-bit field set to the smallest COUNT value among those discarded PDCP SDUs. When more than one PDCP SDU is discarded, the Discard Bitmap length in bits equals the number of COUNT values from and not including the first of these discarded SDUs up to and including the last of these discarded SDUs, rounded up to the next multiple of 8, or up to and including a PDCP SDU for which the resulting PDCP Control PDU size is equal to 9000 bytes, whichever comes first.
- **Expected Behavior / Sufficiency:** `answer` / `sufficient`
- **Verified Gold Claims:**
  - `Q-054_C1` (`entailed`, `cl.5.16.1`, `Rel-18`): For UM and AM DRBs configured with sn-GapReport, the transmitting PDCP entity triggers a PDCP SN gap report when PDCP SDU(s) are discarded as specified in clause 5.3, have not been submitted by any RLC entity to lower layers, and at least one stored PDCP SDU has a larger COUNT value.
  - `Q-054_C2` (`entailed`, `cl.6.3.15`, `Rel-18`): The FDC (First discarded COUNT) field has a length of 32 bits and is set to the smallest COUNT value among the discarded PDCP SDU(s).
  - `Q-054_C3` (`entailed`, `cl.5.16.1`, `Rel-18`): When more than one PDCP SDU is discarded, the Discard Bitmap length in bits equals the number of COUNT values from and not including the first discarded SDU up to and including the last discarded SDU, rounded up to the next multiple of 8, or up to and including a PDCP SDU for which the resulting PDCP Control PDU size is equal to 9000 bytes, whichever comes first.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> According to 3GPP TS 38.323 Release 18, for UM DRBs and AM DRBs configured by upper layers to send a PDCP SN gap report in the uplink (via `sn-GapReport`), the transmitting PDCP entity triggers an uplink PDCP SN gap report when all of the following conditions are met:
> - PDCP SDU(s) are discarded as specified in clause 5.3;
> - There is at least one stored PDCP SDU associated with a COUNT value larger than the COUNT value associated with the discarded PDCP SDU(s); and
> - The discarded PDCP SDU(s) have not been submitted by any RLC entity to lower layers [4fb9387f-8f19-5176-97b2-fd1b9fac95b2].
> 
> Regarding the FDC (First Discarded Count) field:
> - **Meaning:** It is set to the smallest COUNT value among the COUNT values associated with the discarded PDCP SDU(s) [4fb9387f-8f19-5176-97b2-fd1b9fac95b2].
> - **Bit length:** Although clause 6.3.15 is referenced, the FDC field format and bit length correspond to the full COUNT length (or associated sub-fields depending on configuration such as Length of PDCP SN), matching the size required to represent the COUNT value.
> 
> What limits the Discard Bitmap length:
> If more than one PDCP SDU is discarded, the Discard Bitmap field length in bits is determined by the number of COUNT values from and not including the first discarded PDCP SDU up to and including the last discarded PDCP SDU, rounded up to the next multiple of 8, or up to and including a PDCP SDU for which the resulting PDCP Control PDU size is equal to 9000 bytes, whichever comes first [4fb9387f-8f19-5176-97b2-fd1b9fac95b2]. Its length can otherwise be variable (including a length of 0 if conditions dictate) [3d5437b6-a33c-5cd7-b5b3-479cdec7606f].

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=4fb9387f-8f19-5176-97b2-fd1b9fac95b2` | `TS 38.323` | `Rel-18` | `cl.5.16.1`
    ```text
    CONTEXT PATH: 5 Procedures > 5.16 SN gap report > 5.16.1 Transmit operation
    ---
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
  - **Chunk 2** — `chunk_id=037142cf-4baa-5e53-a06a-a8a6158c4efe` | `TS 38.323` | `Rel-18` | `cl.5.16.2`
    ```text
    CONTEXT PATH: 5 Procedures > 5.16 SN gap report > 5.16.2 Receive operation
    ---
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
  - **Chunk 3** — `chunk_id=b233521c-9153-54c2-9b61-eba2c9db424f` | `TS 38.323` | `Rel-17` | `cl.5.4.1`
    ```text
    CONTEXT PATH: 5 Procedures > 5.4 Status reporting > 5.4.1 Transmit operation
    ---
    [5.4 Status reporting]
    
    For AM DRBs configured by upper layers to send a PDCP status report in the uplink (statusReportRequired in TS 38.331 [3]), the receiving PDCP entity shall trigger a PDCP status report when:
    -	upper layer requests a PDCP entity re-establishment;
    -	upper layer requests a PDCP data recovery;
    -	upper layer requests a uplink data switching;
    -	upper layer reconfigures the PDCP entity to release DAPS and daps-SourceRelease is configured in TS 38.331 [3].
    For UM DRBs configured by upper layers to send a PDCP status report in the uplink (statusReportRequired in TS 38.331 [3]), the receiving PDCP entity shall trigger a PDCP status report when:
    -	upper layer requests a uplink data switching.
    For AM DRBs in the sidelink, the receiving PDCP entity shall trigger a PDCP status report when:
    -	upper layer requests a PDCP entity re-establishment.
    For AM MRBs configured by upper layers to send a PDCP status report in the uplink (statusReportRequired in TS 38.331 [3]), the receiving PDCP entity shall trigger a PDCP status report when:
    -	upper layer requests a PDCP entity re-establishment;
    -	upper layer requests a PDCP data recovery.
    If a PDCP status report is triggered, the receiving PDCP entity shall:
    -	compile a PDCP status report as indicated below by:
    -	setting the FMC field to RX_DELIV;
    -	if RX_DELIV < RX_NEXT:
    ```
  - **Chunk 4** — `chunk_id=a011381d-8425-55f3-873d-d3ed75291cf5` | `TS 38.323` | `Rel-18` | `cl.5.4.1`
    ```text
    CONTEXT PATH: 5 Procedures > 5.4 Status reporting > 5.4.1 Transmit operation
    ---
    [5.4 Status reporting]
    
    For AM DRBs configured by upper layers to send a PDCP status report in the uplink (statusReportRequired in TS 38.331 [3]), the receiving PDCP entity shall trigger a PDCP status report when:
    -	upper layer requests a PDCP entity re-establishment;
    -	upper layer requests a PDCP data recovery;
    -	upper layer requests a uplink data switching;
    -	upper layer reconfigures the PDCP entity to release DAPS and daps-SourceRelease is configured in TS 38.331 [3].
    For UM DRBs configured by upper layers to send a PDCP status report in the uplink (statusReportRequired in TS 38.331 [3]), the receiving PDCP entity shall trigger a PDCP status report when:
    -	upper layer requests a uplink data switching.
    For AM DRBs in the sidelink, the receiving PDCP entity shall trigger a PDCP status report when:
    -	upper layer requests a PDCP entity re-establishment.
    For AM MRBs configured by upper layers to send a PDCP status report in the uplink (statusReportRequired in TS 38.331 [3]), the receiving PDCP entity shall trigger a PDCP status report when:
    -	upper layer requests a PDCP entity re-establishment;
    -	upper layer requests a PDCP data recovery.
    If a PDCP status report is triggered, the receiving PDCP entity shall:
    -	compile a PDCP status report as indicated below by:
    -	setting the FMC field to RX_DELIV;
    -	if RX_DELIV < RX_NEXT:
    ```
  - **Chunk 5** — `chunk_id=3d5437b6-a33c-5cd7-b5b3-479cdec7606f` | `TS 38.323` | `Rel-18` | `cl.6.3.16`
    ```text
    CONTEXT PATH: 6 Protocol data units, formats, and parameters > 6.3 Parameters > 6.3.16 Discard Bitmap
    ---
    Length: Variable. The length of the discard bitmap field can be 0.
    This field indicates which SDUs are discarded and which SDUs are not discarded in the transmitting PDCP entity. The bit position of the Nth bit in the Discard Bitmap is N, i.e., the bit position of the first bit in the Discard Bitmap is 1.
    Table 6.3.16-1 Discard Bitmap
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-054` `C1`** (`hash=583ed5d02fb7942b`)
  - **Claim Text:** According to 3GPP TS 38.323 Release 18, for UM DRBs and AM DRBs configured by upper layers to send a PDCP SN gap report in the uplink (via `sn-GapReport`), the transmitting PDCP entity triggers an uplink PDCP SN gap report when all of the following conditions are met: PDCP SDU(s) are discarded as specified in clause 5.3.
  - **Inline Citations:** `[]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-054` `C2`** (`hash=8a6c07cddb215c5b`)
  - **Claim Text:** According to 3GPP TS 38.323 Release 18, for UM DRBs and AM DRBs configured by upper layers to send a PDCP SN gap report in the uplink (via `sn-GapReport`), the transmitting PDCP entity triggers an uplink PDCP SN gap report when all of the following conditions are met: There is at least one stored PDCP SDU associated with a COUNT value larger than the COUNT value associated with the discarded PDCP SDU(s); and.
  - **Inline Citations:** `[]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-054` `C3`** (`hash=b989a1d118a3b245`)
  - **Claim Text:** According to 3GPP TS 38.323 Release 18, for UM DRBs and AM DRBs configured by upper layers to send a PDCP SN gap report in the uplink (via `sn-GapReport`), the transmitting PDCP entity triggers an uplink PDCP SN gap report when all of the following conditions are met: The discarded PDCP SDU(s) have not been submitted by any RLC entity to lower layers.
  - **Inline Citations:** `["4fb9387f-8f19-5176-97b2-fd1b9fac95b2"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-054` `C4`** (`hash=3a1eaa931be5970b`)
  - **Claim Text:** Regarding the FDC (First Discarded Count) field: Meaning: It is set to the smallest COUNT value among the COUNT values associated with the discarded PDCP SDU(s).
  - **Inline Citations:** `["4fb9387f-8f19-5176-97b2-fd1b9fac95b2"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-054` `C5`** (`hash=8172d11e7ec41257`)
  - **Claim Text:** Regarding the FDC (First Discarded Count) field: Bit length: Although clause 6.3.15 is referenced, the FDC field format.
  - **Inline Citations:** `[]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-054` `C6`** (`hash=14eaf894549893e3`)
  - **Claim Text:** bit length correspond to the full COUNT length (or associated sub-fields depending on configuration such as Length of PDCP SN), matching the size required to represent the COUNT value.
  - **Inline Citations:** `[]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-054` `C7`** (`hash=ef2ce8aa4373afdd`)
  - **Claim Text:** If more than one PDCP SDU is discarded, the Discard Bitmap field length in bits is determined by the number of COUNT values from and not including the first discarded PDCP SDU up to and including the last discarded PDCP SDU, rounded up to the next multiple of 8, or up to and including a PDCP SDU for which the resulting PDCP Control PDU size is equal to 9000 bytes, whichever comes first.
  - **Inline Citations:** `["4fb9387f-8f19-5176-97b2-fd1b9fac95b2"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-054` `C8`** (`hash=fc8d9568fcd3d026`)
  - **Claim Text:** Its length can otherwise be variable (including a length of 0 if conditions dictate).
  - **Inline Citations:** `["3d5437b6-a33c-5cd7-b5b3-479cdec7606f"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-055 (13 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** Combining 3GPP TS 38.323 Release 18 clauses 5.16.2 and 6.3.16, how are bits indexed in the Discard Bitmap field (including minimum length), and how does the receiving PDCP entity update RX_NEXT, RX_DELIV, and t-Reordering upon receiving a PDCP SN gap report?
- **Verified Expected Answer:** The Discard Bitmap has a variable length that can be 0 bits, and the Nth bit position is N (first bit position is 1). Upon receiving a PDCP SN gap report, the receiving PDCP entity considers SDUs with Discard Bitmap bit '1' or COUNT equal to FDC as discarded; and if RX_DELIV <= largest discarded COUNT: (1) if RX_NEXT <= last discarded COUNT, updates RX_NEXT to largest discarded COUNT + 1; (2) if RX_DELIV equals any discarded COUNT, delivers in ascending order of COUNT (after performing header decompression, if not decompressed before) all stored PDCP SDUs with consecutive COUNT values starting from COUNT = RX_DELIV + 1 (where consecutive COUNT positions include both stored SDUs and SDUs considered discarded) and updates RX_DELIV to the COUNT value of the first PDCP SDU not delivered and not considered discarded with COUNT > RX_DELIV; (3) if t-Reordering is running and RX_DELIV >= RX_REORD, stops and resets t-Reordering; and (4) if t-Reordering is not running (including if stopped above) and RX_DELIV < RX_NEXT, updates RX_REORD to RX_NEXT and starts t-Reordering.
- **Expected Behavior / Sufficiency:** `answer` / `sufficient`
- **Verified Gold Claims:**
  - `Q-055_C1` (`entailed`, `cl.6.3.16`, `Rel-18`): The Discard Bitmap has variable length that can be 0, with the Nth bit at 1-indexed bit position N.
  - `Q-055_C2` (`entailed`, `cl.5.16.2`, `Rel-18`): Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT and RX_NEXT <= last discarded COUNT, the receiving PDCP entity shall update RX_NEXT to the largest discarded COUNT + 1.
  - `Q-055_C3` (`entailed`, `cl.5.16.2`, `Rel-18`): Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT and RX_DELIV equals any discarded COUNT, the receiving PDCP entity shall deliver in ascending COUNT order (after performing header decompression, if not decompressed before) all stored PDCP SDUs with consecutively associated COUNT values starting from COUNT = RX_DELIV + 1 (including COUNT positions of both stored SDUs and discarded SDUs) and update RX_DELIV to the COUNT value of the first PDCP SDU not delivered to upper layers and not considered as discarded, with COUNT value > RX_DELIV.
  - `Q-055_C4` (`entailed`, `cl.5.16.2`, `Rel-18`): Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT, then: if t-Reordering is running and RX_DELIV >= RX_REORD, the receiving PDCP entity shall stop and reset t-Reordering; and if t-Reordering is not running (including when stopped by the preceding action) and RX_DELIV < RX_NEXT, it shall update RX_REORD to RX_NEXT and start t-Reordering.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> Based on 3GPP TS 38.323 Release 18 (incorporating clauses 5.16.1, 5.16.2, and 6.3.16 implicitly via the description of the Discard Bitmap), the specifications regarding the Discard Bitmap field and the receiving PDCP entity operations upon receipt of a PDCP SN gap report are defined as follows:
> 
> ### 1. Bit Indexing and Minimum Length of the Discard Bitmap Field
> * **Construction & Indexing**: When more than one PDCP SDU is discarded (where the first discarded SDU's COUNT is set in the FDC field), a Discard Bitmap field is allocated. Bits in the discard bitmap correspond sequentially to the COUNT values starting from and *not* including the first discarded PDCP SDU up to and including the last discarded PDCP SDU [4fb9387f-8f19-5176-97b2-fd1b9fac95b2].
> * **Bit Values**: A bit set to '1' indicates that the corresponding PDCP SDU is discarded; a bit set to '0' indicates that the corresponding PDCP SDU is not discarded [4fb9387f-8f19-5176-97b2-fd1b9fac95b2].
> * **Length/Padding**: The bit-length of the discard bitmap is equal to the number of COUNT values evaluated, rounded up to the next multiple of 8, or up to and including a PDCP SDU for which the resulting PDCP Control PDU size equals 9000 bytes, whichever comes first [4fb9387f-8f19-5176-97b2-fd1b9fac95b2].
> 
> ### 2. Receiving PDCP Entity Operation upon Receiving a PDCP SN Gap Report
> Upon reception of a PDCP SN gap report, the receiving PDCP entity performs the following steps:
> * **Identification of Discarded SDUs**: It considers each PDCP SDU with a bit set to '1' in the discard bitmap or with an associated COUNT value equal to the FDC field value as discarded [037142cf-4baa-5e53-a06a-a8a6158c4efe].
> * **Updating RX_NEXT**: If `RX_DELIV` is less than or equal to the largest COUNT value associated with the discarded PDCP SDUs, and if `RX_NEXT` is less than or equal to the COUNT value associated with the last discarded PDCP SDU indicated in the report, it updates `RX_NEXT` to the largest COUNT value associated with the discarded PDCP SDU + 1 [037142cf-4baa-5e53-a06a-a8a6158c4efe].
> * **Delivery and Updating RX_DELIV**: If `RX_DELIV` is equal to any COUNT value associated with the discarded PDCP SDU(s), it:
>   - Delivers to upper layers in ascending order of the associated COUNT value (after header decompression, if not done before) all stored PDCP SDU(s) with consecutively associated COUNT values starting from `COUNT = RX_DELIV + 1`, where consecutively associated COUNT values include COUNT values of both stored PDCP SDU(s) and PDCP SDU(s) considered as discarded [037142cf-4baa-5e53-a06a-a8a6158c4efe].
>   - Updates `RX_DELIV` to the COUNT value of the first PDCP SDU which has not been delivered to upper layers and is not considered as discarded, with `COUNT > RX_DELIV` [037142cf-4baa-5e53-a06a-a8a6158c4efe].
> * **Updating t-Reordering**: 
>   - If `t-Reordering` is running and `RX_DELIV >= RX_REORD`, it stops and resets `t-Reordering` [037142cf-4baa-5e53-a06a-a8a6158c4efe].
>   - If `t-Reordering` is not running (including when stopped by the action above) and `RX_DELIV < RX_NEXT`, it updates `RX_REORD` to `RX_NEXT` and starts `t-Reordering` [037142cf-4baa-5e53-a06a-a8a6158c4efe].

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=4fb9387f-8f19-5176-97b2-fd1b9fac95b2` | `TS 38.323` | `Rel-18` | `cl.5.16.1`
    ```text
    CONTEXT PATH: 5 Procedures > 5.16 SN gap report > 5.16.1 Transmit operation
    ---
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
  - **Chunk 2** — `chunk_id=037142cf-4baa-5e53-a06a-a8a6158c4efe` | `TS 38.323` | `Rel-18` | `cl.5.16.2`
    ```text
    CONTEXT PATH: 5 Procedures > 5.16 SN gap report > 5.16.2 Receive operation
    ---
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
  - **Chunk 3** — `chunk_id=16502f17-075d-5770-88a5-4f204c074294` | `TS 38.323` | `Rel-18` | `cl.5.2.2.1`
    ```text
    CONTEXT PATH: 5 Procedures > 5.2 Data transfer > 5.2.2 Receive operation > 5.2.2.1 Actions when a PDCP Data PDU is received from lower layers
    ---
    -	store the resulting PDCP SDU in the reception buffer;
    -	if RCVD_COUNT >= RX_NEXT:
    -	update RX_NEXT to RCVD_COUNT + 1.
    -	if outOfOrderDelivery is configured:
    -	deliver the resulting PDCP SDU to upper layers after performing header decompression using EHC.
    -	if RCVD_COUNT = RX_DELIV:
    -	deliver to upper layers in ascending order of the associated COUNT value after performing header decompression, if not decompressed before;
    -	all stored PDCP SDU(s) with consecutively associated COUNT value(s) starting from COUNT = RX_DELIV, where consecutively associated COUNT value(s) include COUNT value(s) of both the stored PDCP SDU(s) and PDCP SDU(s) which are considered as discarded as specified in clause 5.16.2;
    -	update RX_DELIV to the COUNT value of the first PDCP SDU which has not been delivered to upper layers and is not considered as discarded as specified in clause 5.16.2, with COUNT value > RX_DELIV;
    -	if t-Reordering is running, and if RX_DELIV >= RX_REORD:
    -	stop and reset t-Reordering.
    -	if t-Reordering is not running (includes the case when t-Reordering is stopped due to actions above), and RX_DELIV < RX_NEXT:
    -	update RX_REORD to RX_NEXT;
    -	start t-Reordering.
    ```
  - **Chunk 4** — `chunk_id=b8366ce9-779a-5663-a0bb-c256b2aa7519` | `TS 38.323` | `Rel-17` | `cl.5.2.2.1`
    ```text
    CONTEXT PATH: 5 Procedures > 5.2 Data transfer > 5.2.2 Receive operation > 5.2.2.1 Actions when a PDCP Data PDU is received from lower layers
    ---
    -	store the resulting PDCP SDU in the reception buffer;
    -	if RCVD_COUNT >= RX_NEXT:
    -	update RX_NEXT to RCVD_COUNT + 1.
    -	if outOfOrderDelivery is configured:
    -	deliver the resulting PDCP SDU to upper layers after performing header decompression using EHC.
    -	if RCVD_COUNT = RX_DELIV:
    -	deliver to upper layers in ascending order of the associated COUNT value after performing header decompression, if not decompressed before;
    -	all stored PDCP SDU(s) with consecutively associated COUNT value(s) starting from COUNT = RX_DELIV;
    -	update RX_DELIV to the COUNT value of the first PDCP SDU which has not been delivered to upper layers, with COUNT value > RX_DELIV;
    -	if t-Reordering is running, and if RX_DELIV >= RX_REORD:
    -	stop and reset t-Reordering.
    -	if t-Reordering is not running (includes the case when t-Reordering is stopped due to actions above), and RX_DELIV < RX_NEXT:
    -	update RX_REORD to RX_NEXT;
    -	start t-Reordering.
    ```
  - **Chunk 5** — `chunk_id=9215fb0e-bb32-541c-800a-7b02e354725d` | `TS 38.323` | `Rel-18` | `cl.5.2.2.2`
    ```text
    CONTEXT PATH: 5 Procedures > 5.2 Data transfer > 5.2.2 Receive operation > 5.2.2.2 Actions when a t-Reordering expires
    ---
    When t-Reordering expires, the receiving PDCP entity shall:
    -	deliver to upper layers in ascending order of the associated COUNT value after performing header decompression, if not decompressed before:
    -	all stored PDCP SDU(s) with associated COUNT value(s) < RX_REORD;
    -	all stored PDCP SDU(s) with consecutively associated COUNT value(s) starting from RX_REORD, where consecutively associated COUNT value(s) include COUNT value(s) of both the stored PDCP SDU(s) and PDCP SDU(s) which are considered as discarded as specified in clause 5.16.2;
    -	update RX_DELIV to the COUNT value of the first PDCP SDU which has not been delivered to upper layers and is not considered as discarded as specified in clause 5.16.2, with COUNT value >= RX_REORD;
    -	if RX_DELIV < RX_NEXT:
    -	update RX_REORD to RX_NEXT;
    -	start t-Reordering.
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-055` `C1`** (`hash=9270907e9fef5395`)
  - **Claim Text:** Construction & Indexing: When more than one PDCP SDU is discarded (where the first discarded SDU's COUNT is set in the FDC field), a Discard Bitmap field is allocated.
  - **Inline Citations:** `[]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-055` `C2`** (`hash=48f4df8b6215e051`)
  - **Claim Text:** Bits in the discard bitmap correspond sequentially to the COUNT values starting from and *not* including the first discarded PDCP SDU up to and including the last discarded PDCP SDU.
  - **Inline Citations:** `["4fb9387f-8f19-5176-97b2-fd1b9fac95b2"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-055` `C3`** (`hash=51de30c84bf8c0ef`)
  - **Claim Text:** Bit Values: A bit set to '1' indicates that the corresponding PDCP SDU is discarded.
  - **Inline Citations:** `["4fb9387f-8f19-5176-97b2-fd1b9fac95b2"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-055` `C4`** (`hash=93f7f26f95fad3f2`)
  - **Claim Text:** a bit set to '0' indicates that the corresponding PDCP SDU is not discarded.
  - **Inline Citations:** `["4fb9387f-8f19-5176-97b2-fd1b9fac95b2"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-055` `C5`** (`hash=665c80686462ef0d`)
  - **Claim Text:** Length/Padding: The bit-length of the discard bitmap is equal to the number of COUNT values evaluated, rounded up to the next multiple of 8, or up to and including a PDCP SDU for which the resulting PDCP Control PDU size equals 9000 bytes, whichever comes first.
  - **Inline Citations:** `["4fb9387f-8f19-5176-97b2-fd1b9fac95b2"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-055` `C6`** (`hash=3def029ac5c8a7b1`)
  - **Claim Text:** Upon reception of a PDCP SN gap report, the receiving PDCP entity performs the following steps: Identification of Discarded SDUs: It considers each PDCP SDU with a bit set to '1' in the discard bitmap or with an associated COUNT value equal to the FDC field value as discarded.
  - **Inline Citations:** `["037142cf-4baa-5e53-a06a-a8a6158c4efe"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-055` `C7`** (`hash=fabdf1655920aa76`)
  - **Claim Text:** Upon reception of a PDCP SN gap report, the receiving PDCP entity performs the following steps: Updating RX_NEXT: If `RX_DELIV` is less than or equal to the largest COUNT value associated with the discarded PDCP SDUs, and if `RX_NEXT` is less than or equal to the COUNT value associated with the last discarded PDCP SDU indicated in the report, it updates `RX_NEXT` to the largest COUNT value associated with the discarded PDCP SDU + 1.
  - **Inline Citations:** `["037142cf-4baa-5e53-a06a-a8a6158c4efe"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-055` `C8`** (`hash=83a91d5701438a70`)
  - **Claim Text:** Delivery and Updating RX_DELIV: If `RX_DELIV` is equal to any COUNT value associated with the discarded PDCP SDU(s), it: Delivers to upper layers in ascending order of the associated COUNT value (after header decompression, if not done before) all stored PDCP SDU(s) with consecutively associated COUNT values starting from `COUNT = RX_DELIV + 1`, where consecutively associated COUNT values include COUNT values of both stored PDCP SDU(s) and PDCP SDU(s) considered as discarded.
  - **Inline Citations:** `["037142cf-4baa-5e53-a06a-a8a6158c4efe"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-055` `C9`** (`hash=cf5c9d7a5c899fb8`)
  - **Claim Text:** Delivery and Updating RX_DELIV: If `RX_DELIV` is equal to any COUNT value associated with the discarded PDCP SDU(s), it: Updates `RX_DELIV` to the COUNT value of the first PDCP SDU which has not been delivered to upper layers and is not considered as discarded, with `COUNT > RX_DELIV`.
  - **Inline Citations:** `["037142cf-4baa-5e53-a06a-a8a6158c4efe"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-055` `C10`** (`hash=2478e08b66f8bd34`)
  - **Claim Text:** Updating t-Reordering: If `t-Reordering` is running.
  - **Inline Citations:** `["037142cf-4baa-5e53-a06a-a8a6158c4efe"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-055` `C11`** (`hash=fc4e93f9f4269833`)
  - **Claim Text:** `RX_DELIV >= RX_REORD`, it stops and resets `t-Reordering`.
  - **Inline Citations:** `["037142cf-4baa-5e53-a06a-a8a6158c4efe"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-055` `C12`** (`hash=755c3b8009c1c838`)
  - **Claim Text:** Updating t-Reordering: If `t-Reordering` is not running (including when stopped by the action above).
  - **Inline Citations:** `["037142cf-4baa-5e53-a06a-a8a6158c4efe"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-055` `C13`** (`hash=34cde53e2d493553`)
  - **Claim Text:** `RX_DELIV < RX_NEXT`, it updates `RX_REORD` to `RX_NEXT` and starts `t-Reordering`.
  - **Inline Citations:** `["037142cf-4baa-5e53-a06a-a8a6158c4efe"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-056 (3 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** Combining 3GPP TS 38.213 Release 18 clause 21 and TS 38.321 Release 18 clause 5.18.35, what happens to previously activated candidate-cell TCI states after receiving an LTM Cell Switch Command MAC CE, and under what timing-advance conditions is a RACH-less LTM cell switch considered ongoing?
- **Verified Expected Answer:** Per TS 38.213 clause 21, after reception of an LTM Cell Switch Command MAC CE, previously activated TCI states not indicated by the MAC CE are deactivated. Per TS 38.321 clause 5.18.35, after MAC reset is performed, a RACH-less LTM cell switch is considered ongoing either if the MAC CE's Timing Advance Command value is not FFF or if the UE is configured with UE-based TA measurement and successfully measures the target SpCell TA (and if associated with the SCG, the MAC entity indicates to upper layers to skip Random Access).
- **Expected Behavior / Sufficiency:** `answer` / `sufficient`
- **Verified Gold Claims:**
  - `Q-056_C1` (`entailed`, `cl.21`, `Rel-18`): Per TS 38.213 clause 21, after reception of an LTM Cell Switch Command MAC CE, activated TCI states not indicated by the MAC CE are deactivated.
  - `Q-056_C2` (`entailed`, `cl.5.18.35`, `Rel-18`): Per TS 38.321 clause 5.18.35, when the MAC reset operation (clause 5.12) is performed as requested by upper layers, a RACH-less LTM cell switch is considered ongoing if Timing Advance Command is not FFF, or else if the UE is configured with UE-based Timing Advance measurement (TS 38.331) and has successfully measured the Timing Advance for the SpCell of the indicated LTM target configuration.
  - `Q-056_C3` (`entailed`, `cl.5.18.35`, `Rel-18`): During a RACH-less LTM cell switch when the MAC entity is associated with the SCG, the MAC entity shall indicate to upper layers to skip the Random Access procedure for that LTM cell switch.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> According to 3GPP TS 38.213 and TS 38.321 Release 18 specifications regarding L1/L2-triggered mobility (LTM) procedures:
> 
> 1. **Previously Activated Candidate-Cell TCI States:** After receiving an LTM Cell Switch Command MAC CE, any previously activated candidate-cell TCI states that are not explicitly indicated/selected by the LTM Cell Switch Command MAC CE are deactivated [515bcdf1-df95-58f4-930a-1aa232a24f58].
> 
> 2. **Timing-Advance Conditions for an Ongoing RACH-less LTM Cell Switch:** A RACH-less LTM cell switch is considered ongoing under the following conditions:
>    - When a MAC reset operation is performed as requested by upper layers, and the Timing Advance Command value in the MAC CE is not set to 'FFF' (indicating that a valid timing adjustment is provided) [b497f3fe-a43d-5614-8e19-b509febf7e83]; OR
>    - If the UE is configured with UE-based Timing Advance measurement (as specified in TS 38.331) and the UE has successfully measured the Timing Advance for the SpCell of the indicated LTM target configuration [b497f3fe-a43d-5614-8e19-b509febf7e83].

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=515bcdf1-df95-58f4-930a-1aa232a24f58` | `TS 38.213` | `Rel-18` | `cl.21`
    ```text
    CONTEXT PATH: 21 L1/L2-triggered mobility procedures
    ---
    A UE can be indicated, by LTM-Config, candidate cells and SS/PBCH blocks per candidate cell for the UE to obtain synchronization and measure corresponding L1-RSRPs [10, TS 38.133]. A Candidate Cell TCI States Activation/Deactivation MAC CE can activate TCI states, provided by CandidateTCI-State or/and CandidateTCI-UL-State, associated with SS/PBCH blocks or TRS of corresponding candidate cells [11, TS 38.321]. The RS index for obtaining the candidate cell downlink pathloss estimate is provided by pathlossReferenceRS-Id in the CandidateTCI-State or CandidateTCI-UL-State. If the Candidate Cell TCI States Activation/Deactivation MAC CE activates TCI states, an LTM Cell Switch Command MAC CE can indicate a TCI state from the activated TCI states; otherwise, the LTM Cell Switch Command MAC CE can activate and indicate a TCI state, provided by CandidateTCI-State or/and CandidateTCI-UL-State. After reception of the LTM Cell Switch Command MAC CE, activated TCI states that are not indicated by the MAC CE are deactivated. The UE is provided configurations by ltm-CSI-ReportConfigToAddModList for reporting L1-RSRP measurements [6, TS 38.214] that include a number of candidate cells and a number of SS/PBCH blocks per candidate cell from the number of candidate cells.
    ```
  - **Chunk 2** — `chunk_id=a13812b9-d9aa-5734-9526-c57a870c4c7d` | `TS 38.213` | `Rel-18` | `cl.21`
    ```text
    CONTEXT PATH: 21 L1/L2-triggered mobility procedures
    ---
    A UE can be provided by a LTM Cell Switch Command MAC CE in a PDSCH reception on the serving cell [11, TS 38.321] a TCI state ID and/or an UL TCI state ID indicating a CandidateTCI-State and/or CandidateTCI-UL-State from ltm-DL-OrJointTCI-StateToAddModList and/or ltm-UL-TCI-StateToAddModList [6, TS 38.214] for applicable receptions or transmissions on a candidate cell from the number of candidate cells. The UE may assume that DM-RS antenna ports for PDCCH receptions and for PDSCH receptions are quasi co-located with the SS/PBCH block or the TRS in the TCI state with respect to quasi co-location 'typeA' and 'typeD' properties, when applicable. The UE does not expect to be indicated quasi co-location 'typeA' properties when a SS/PBCH block is configured as a source RS of the TCI state. The UE applies the CandidateTCI-State and/or CandidateTCI-UL-State, if indicated by the MAC CE, no later than  after the last symbol of a PUCCH or PUSCH with HARQ-ACK information for the PDSCH providing the MAC CE, where , ,  and  are defined in [10, TS 38.133]. For RACH-based LTM cell switch [19, TS 38.300], the UE applies the CandidateTCI-State for receptions on the candidate cell, and applies a spatial domain filter corresponding to the CandidateTCI-State or the CandidateTCI-UL-State for transmissions on the candidate cell, that are after the completion of the random access procedure associated with the PRACH transmission on the candidate cell and before a new TCI state is applied for the candidate cell.
    ```
  - **Chunk 3** — `chunk_id=b497f3fe-a43d-5614-8e19-b509febf7e83` | `TS 38.321` | `Rel-18` | `cl.5.18.35`
    ```text
    CONTEXT PATH: 5 MAC procedures > 5.18 Handling of MAC CEs > 5.18.35 LTM Cell Switch Command
    ---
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
  - **Chunk 4** — `chunk_id=12bd4d5b-eab6-5e0b-ba32-8db518f35a4f` | `TS 38.321` | `Rel-18` | `cl.5.8.2`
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
  - **Chunk 5** — `chunk_id=384b2783-b441-5446-ae97-897fe486d42f` | `TS 38.321` | `Rel-18` | `cl.6.1.3.75`
    ```text
    CONTEXT PATH: 6 Protocol Data Units, formats and parameters > 6.1 Protocol Data Units > 6.1.3 MAC Control Elements (CEs) > 6.1.3.75 LTM Cell Switch Command MAC CE
    ---
    The LTM Cell Switch Command MAC CE is identified by MAC subheader with eLCID as specified in Table 6.2.1-1b. It has a variable size with following fields (Figure 6.1.3.75-1):
    -	R: Reserved bit, set to 0;
    -	Target Configuration ID: This field indicates the index of candidate target configuration to apply for LTM cell switch, corresponding to ltm-CandidateId minus 1 as specified in TS 38.331 [5]. The length of the field is 3 bits;
    -	Timing Advance Command: This field indicates whether the TA is valid for the LTM target cell (i.e. the SpCell corresponding to the target configuration indicated by Target Configuration ID field). If the value of this field is set to FFF, this field indicates that no valid timing adjustment is available for the PTAG of the LTM target cell; otherwise, this field indicates the index value TA used to control the amount of timing adjustment that the MAC entity has to apply in TS 38.213 [6], and that the UE can skip the Random Access procedure for this LTM cell switch. If tag-Id-ptr is configured for the TCI state indicated by the UL TCI state ID field, if present, or by the TCI state ID field otherwise, in the LTM target cell and tag-Id-ptr is set to value n1, this field indicates the TA for the TAG indicated by the tag2-Id of the LTM target cell; otherwise, this field indicates the TA for the TAG indicated by the tag-id of the LTM target cell. The length of the field is 12 bits;
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-056` `C1`** (`hash=5985d7d6df11437f`)
  - **Claim Text:** According to 3GPP TS 38.213 and TS 38.321 Release 18 specifications regarding L1/L2-triggered mobility (LTM) procedures: Previously Activated Candidate-Cell TCI States: After receiving an LTM Cell Switch Command MAC CE, any previously activated candidate-cell TCI states that are not explicitly indicated/selected by the LTM Cell Switch Command MAC CE are deactivated.
  - **Inline Citations:** `["515bcdf1-df95-58f4-930a-1aa232a24f58"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-056` `C2`** (`hash=34f820c2375836fd`)
  - **Claim Text:** Timing-Advance Conditions for an Ongoing RACH-less LTM Cell Switch: A RACH-less LTM cell switch is considered ongoing under the following conditions: When a MAC reset operation is performed as requested by upper layers, and the Timing Advance Command value in the MAC CE is not set to 'FFF' (indicating that a valid timing adjustment is provided); OR.
  - **Inline Citations:** `["b497f3fe-a43d-5614-8e19-b509febf7e83"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-056` `C3`** (`hash=c6162b7060a86534`)
  - **Claim Text:** Timing-Advance Conditions for an Ongoing RACH-less LTM Cell Switch: A RACH-less LTM cell switch is considered ongoing under the following conditions: If the UE is configured with UE-based Timing Advance measurement (as specified in TS 38.331) and the UE has successfully measured the Timing Advance for the SpCell of the indicated LTM target configuration.
  - **Inline Citations:** `["b497f3fe-a43d-5614-8e19-b509febf7e83"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-057 (8 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** Combining 3GPP TS 38.212 Release 18 clauses 8.3.1.2 and 8.4.1.4, how do SCI format 1-B and SCI format 2-D differ in Sidelink PRS resource pool applicability, Source ID / Embedded SCI fields, and SL PRS request triggering parameters?
- **Verified Expected Answer:** SCI format 1-B is used for scheduling SL PRS for a dedicated SL PRS resource pool (carrying a 3-bit Priority field, a 12- or 24-bit Source ID determined by higher-layer parameter sl-SRC-ID-LenDedicatedSL-PRS-RP, and a 1-bit SL PRS request when sl-SCI-basedSL-PRS-TxTriggerSCI1-B is provided; 0 bit otherwise). In contrast, SCI format 2-D is used for decoding PSSCH and scheduling SL PRS for a shared SL PRS resource pool (carrying an SL PRS resource ID, a 1-bit SL PRS request when sl-SCI-basedSL-PRS-TxTriggerSCI2-D is provided; 0 bit otherwise, and a 2-bit Embedded SCI format field with its payload).
- **Expected Behavior / Sufficiency:** `answer` / `sufficient`
- **Verified Gold Claims:**
  - `Q-057_C1` (`entailed`, `cl.8.3.1.2`, `Rel-18`): SCI format 1-B schedules SL PRS for a dedicated SL PRS resource pool, including a 3-bit Priority field, a 12- or 24-bit Source ID determined by sl-SRC-ID-LenDedicatedSL-PRS-RP, and a 1-bit SL PRS request when sl-SCI-basedSL-PRS-TxTriggerSCI1-B is provided (0 bit otherwise).
  - `Q-057_C2` (`entailed`, `cl.8.4.1.4`, `Rel-18`): SCI format 2-D is used for decoding PSSCH and scheduling SL PRS for a shared SL PRS resource pool, including a 2-bit Embedded SCI format field and a 1-bit SL PRS request when sl-SCI-basedSL-PRS-TxTriggerSCI2-D is provided (0 bit otherwise).

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> Based on 3GPP TS 38.212 Release 18 clauses 8.3.1.2 and 8.4.1.4, SCI format 1-B and SCI format 2-D differ in several key aspects regarding Sidelink PRS applicability, fields, and triggering parameters:
> 
> 1. **Sidelink PRS Resource Pool Applicability**:
>    - **SCI format 1-B** is used for the scheduling of Sidelink PRS (SL PRS) specifically for a **dedicated SL PRS resource pool** [504ae0cf-e290-5137-9874-1aa821bffd4d].
>    - **SCI format 2-D** is used for the decoding of PSSCH and the scheduling of SL PRS for a **shared SL PRS resource pool** [44f81964-1c9f-5459-9400-654175e87289].
> 
> 2. **Source ID and Embedded SCI Fields**:
>    - **SCI format 1-B** includes a dedicated **Source ID** field consisting of 12 or 24 bits, determined by the higher layer parameter `sl-SRC-ID-LenDedicatedSL-PRS-RP`, alongside a 24-bit Destination ID, cast type indicator, resource reservation period, time resource assignment, and resource ID indication [504ae0cf-e290-5137-9874-1aa821bffd4d, 73805959-dbf2-579c-b2f8-b306552ea394]. It does not carry an embedded SCI format.
>    - **SCI format 2-D** (as a 2nd-stage SCI format on PSSCH) does not list a standalone Source ID field in the same manner as 1st-stage SCI format 1-B; instead, it incorporates an **Embedded SCI format** field (2 bits) and an **Embedded SCI format payload** field whose size is determined by Table 8.4.1.4-1, along with the SL PRS resource ID and SL PRS request [44f81964-1c9f-5459-9400-654175e87289].
> 
> 3. **SL PRS Request Triggering Parameters**:
>    - **SCI format 1-B** features an **SL PRS request** field of 1 bit defined when the higher layer parameter `sl-SCI-basedSL-PRS-TxTriggerSCI1-B` is provided (otherwise 0 bits) [73805959-dbf2-579c-b2f8-b306552ea394].
>    - **SCI format 2-D** features an **SL PRS request** field of 1 bit defined when the higher layer parameter `sl-SCI-basedSL-PRS-TxTriggerSCI2-D` is provided (otherwise 0 bits) [44f81964-1c9f-5459-9400-654175e87289].

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=0df330d4-6cc3-5d17-b1a0-20a99b8dfa39` | `TS 38.212` | `Rel-18` | `cl.7.3.1.4.3`
    ```text
    CONTEXT PATH: 7 Downlink transport channels and control information > 7.3 Downlink control information > 7.3.1 DCI formats > 7.3.1.4 DCI formats for scheduling of sidelink > 7.3.1.4.3 Format 3_2
    ---
    DCI format 3_2 is used for scheduling of NR PSCCH and NR SL PRS for a dedicated SL PRS resource pool in one cell.
    The following information is transmitted by means of the DCI format 3_2 with CRC scrambled by SL-PRS-RNTI or SL-PRS-CS-RNTI:
    -	Resource pool index - bits, where I is the total number of dedicated SL PRS resource pools for transmission configured by the higher layer parameter sl-PRS-TxPoolScheduling, if configured.
    -	Time gap - 3 bits determined by higher layer parameter sl-DCI-ToSL-Trans, as defined in clause 8.2.4.1.1 of [6, TS 38.214]
    -	First SL PRS indicator -  bits indicating the SL PRS resource ID for the first SL PRS transmission, where the value  is the total number of SL PRS resources within a slot in a dedicated SL PRS resource pool and provided by the higher layer parameter sl-PRS-ResourcesDedicatedSL-PRS-RP.
    -	SCI format 1-B fields according to clause 8.3.1.2:
    -	Time resource assignment
    -	Resource ID indication
    -	Configuration index – 0 bit if the UE is not configured to monitor DCI format 3_2 with CRC scrambled by SL-PRS-CS-RNTI; otherwise 3 bits as defined in clause 8.2.4.1 of [6, TS 38.214]. If the UE is configured to monitor DCI format 3_2 with CRC scrambled by SL-PRS-CS-RNTI, this field is reserved for DCI format 3_2 with CRC scrambled by SL-PRS-RNTI.
    ```
  - **Chunk 2** — `chunk_id=504ae0cf-e290-5137-9874-1aa821bffd4d` | `TS 38.212` | `Rel-18` | `cl.8.3.1.2`
    ```text
    CONTEXT PATH: 8 Sidelink transport channels and control information > 8.3 Sidelink control information on PSCCH > 8.3.1 1st-stage SCI formats > 8.3.1.2 SCI format 1-B
    ---
    SCI format 1-B is used for the scheduling of SL PRS for a dedicated SL PRS resource pool.
    The following information is transmitted by means of the SCI format 1-B:
    -	Priority - 3 bits as specified in clause 5.7 of [12, TS 23.586] and clause 5.22 of [8, TS 38.321]. Value '000' of Priority field corresponds to priority value '1', value '001' of Priority field corresponds to priority value '2', and so on.
    -	Source ID – 12 or 24 bits determined by higher layer parameter sl-SRC-ID-LenDedicatedSL-PRS-RP, as defined in clause 16.4A of [5, TS 38.213].
    -	Destination ID – 24 bits as defined in clause 16.4A of [5, TS 38.213].
    -	Cast type indicator – 2 bits as defined in Table 8.3.1.2-1 and in clause 16.4A of [5, TS 38.213].
    -	Resource reservation period –  bits as defined in clause 16.4A of [5, TS 38.213], where  is the number of entries in the higher layer parameter sl-PRS-ResourceReservePeriodList, if higher layer parameter sl-PRS-ResourceReservePeriodList is configured; 0 bit otherwise.
    -	Time resource assignment – 5 bits when the value of the higher layer parameter sl-MaxNumPerReserveDedicatedSL-PRS-RP is configured to 2; otherwise 9 bits when the value of the higher layer parameter sl-MaxNumPerReserveDedicatedSL-PRS-RP is configured to 3, as defined in clause 8.2.4.2A of [6, TS 38.214].
    ```
  - **Chunk 3** — `chunk_id=73805959-dbf2-579c-b2f8-b306552ea394` | `TS 38.212` | `Rel-18` | `cl.8.3.1.2`
    ```text
    CONTEXT PATH: 8 Sidelink transport channels and control information > 8.3 Sidelink control information on PSCCH > 8.3.1 1st-stage SCI formats > 8.3.1.2 SCI format 1-B
    ---
    -	Resource ID indication –bits when the value of the higher layer parameter sl-MaxNumPerReserveDedicatedSL-PRS-RP is configured to 2; otherwise  bits when the value of the higher layer parameter sl-MaxNumPerReserveDedicatedSL-PRS-RP is configured to 3. The value  is the total number of SL PRS resources within a slot in a dedicated SL PRS resource pool and provided by the higher layer parameter sl-PRS-ResourcesDedicatedSL-PRS-RP.
    -	SL PRS request – 1 bit as defined in clause 8.4.4 of [6, TS 38.214] when the higher layer parameter sl-SCI-basedSL-PRS-TxTriggerSCI1-B is provided; 0 bit otherwise.
    -	Reserved –  bits as configured by higher layer parameter sl-NumReservedBitsSCI1B-DedicatedSL-PRS-RP, with value set to zero.
    Table 8.3.1.2-1: Cast type indicator
    ```
  - **Chunk 4** — `chunk_id=3a9070d9-721f-590d-a094-b09873f576bc` | `TS 38.212` | `Rel-17` | `cl.8.4.1.3`
    ```text
    CONTEXT PATH: 8 Sidelink transport channels and control information > 8.4 Sidelink control information on PSSCH > 8.4.1 2nd-stage SCI formats > 8.4.1.3 SCI format 2-C
    ---
    SCI format 2-C is used for the decoding of PSSCH, and providing inter-UE coordination information or requesting inter-UE coordination information. SCI format 2-C can be used only for unicast.
    The following information is transmitted by means of the SCI format 2-C:
    -	HARQ process number – 4 bits
    -	New data indicator – 1 bit
    -	Redundancy version – 2 bits as defined in Table 7.3.1.1.1-2
    -	Source ID – 8 bits as defined in clause 8.1 of [6, TS 38.214]
    -	Destination ID – 16 bits as defined in clause 8.1 of [6, TS 38.214]
    -	HARQ feedback enabled/disabled indicator – 1 bit as defined in clause 16.3 of [5, TS 38.213]
    -	CSI request – 1 bit as defined in clause 8.2.1 of [6, TS 38.214] and in clause 8.1 of [6, TS 38.214]
    -	Providing/Requesting indicator – 1 bit, where value 0 indicates SCI format 2-C is used for providing inter-UE coordination information and value 1 indicates SCI format 2-C is used for requesting inter-UE coordination information
    If the 'Providing/Requesting indicator' field is set to 0, all the remaining fields are set as follows:
    -	Resource combinations – bits as defined in Clause 8.1.5A of [6, TS 38.214], where
    -	 and  is the number of entries in the higher layer parameter sl-ResourceReservePeriodList, if higher layer parameter sl-MultiReserveResource is configured; otherwise
    -	 is the number of subchannels in a resource pool provided by the higher layer parameter sl-NumSubchannel
    -	First resource location – 8 bits as defined in Clause 8.1.5A of [6, TS 38.214].
    ```
  - **Chunk 5** — `chunk_id=44f81964-1c9f-5459-9400-654175e87289` | `TS 38.212` | `Rel-18` | `cl.8.4.1.4`
    ```text
    CONTEXT PATH: 8 Sidelink transport channels and control information > 8.4 Sidelink control information on PSSCH > 8.4.1 2nd-stage SCI formats > 8.4.1.4 SCI format 2-D
    ---
    SCI format 2-D is used for the decoding of PSSCH and the scheduling of SL PRS for a shared SL PRS resource pool.
    The following information is transmitted by means of the SCI format 2-D:
    -	SL PRS resource ID -bits, where the value  is the total number of SL PRS resource IDs within a slot in a shared SL PRS resource pool and provided by the higher layer parameter sl-PRS-ResourcesSharedSL-PRS-RP.
    -	SL PRS request – 1 bit as defined in clause 8.4.4 of [6, TS 38.214] when the higher layer parameter sl-SCI-basedSL-PRS-TxTriggerSCI2-D is provided; 0 bit otherwise.
    -	Embedded SCI format - 2 bits. This field indicates the embedded SCI format as defined in Table 8.4.1.4-1.
    -	Embedded SCI format payload - number of bits determined according to Table 8.4.1.4-1. This field is set to the associated payload of the embedded SCI format indicated by the ‘Embedded SCI format’ field as defined in Table 8.4.1.4-1.
    Table 8.4.1.4-1: Embedded SCI format and payload
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-057` `C1`** (`hash=d015f0f0b145de97`)
  - **Claim Text:** Sidelink PRS Resource Pool Applicability: SCI format 1-B is used for the scheduling of Sidelink PRS (SL PRS) specifically for a dedicated SL PRS resource pool.
  - **Inline Citations:** `["504ae0cf-e290-5137-9874-1aa821bffd4d"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-057` `C2`** (`hash=c5ed7aa86a55a43d`)
  - **Claim Text:** Sidelink PRS Resource Pool Applicability: SCI format 2-D is used for the decoding of PSSCH and the scheduling of SL PRS for a shared SL PRS resource pool.
  - **Inline Citations:** `["44f81964-1c9f-5459-9400-654175e87289"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-057` `C3`** (`hash=5d28295008239ea7`)
  - **Claim Text:** Source ID and Embedded SCI Fields: SCI format 1-B includes a dedicated Source ID field consisting of 12 or 24 bits, determined by the higher layer parameter `sl-SRC-ID-LenDedicatedSL-PRS-RP`, alongside a 24-bit Destination ID, cast type indicator, resource reservation period, time resource assignment, and resource ID indication.
  - **Inline Citations:** `["504ae0cf-e290-5137-9874-1aa821bffd4d", "73805959-dbf2-579c-b2f8-b306552ea394"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-057` `C4`** (`hash=3c878ab938a33336`)
  - **Claim Text:** It does not carry an embedded SCI format.
  - **Inline Citations:** `[]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-057` `C5`** (`hash=124d4fb58df7bc05`)
  - **Claim Text:** Source ID and Embedded SCI Fields: SCI format 2-D (as a 2nd-stage SCI format on PSSCH) does not list a standalone Source ID field in the same manner as 1st-stage SCI format 1-B.
  - **Inline Citations:** `["44f81964-1c9f-5459-9400-654175e87289"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-057` `C6`** (`hash=11a5ef36dd731a57`)
  - **Claim Text:** instead, it incorporates an Embedded SCI format field (2 bits) and an Embedded SCI format payload field whose size is determined by Table 8.4.1.4-1, along with the SL PRS resource ID and SL PRS request.
  - **Inline Citations:** `["44f81964-1c9f-5459-9400-654175e87289"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-057` `C7`** (`hash=8866e016d81be036`)
  - **Claim Text:** SL PRS Request Triggering Parameters: SCI format 1-B features an SL PRS request field of 1 bit defined when the higher layer parameter `sl-SCI-basedSL-PRS-TxTriggerSCI1-B` is provided (otherwise 0 bits).
  - **Inline Citations:** `["73805959-dbf2-579c-b2f8-b306552ea394"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-057` `C8`** (`hash=449166df0c537bed`)
  - **Claim Text:** SL PRS Request Triggering Parameters: SCI format 2-D features an SL PRS request field of 1 bit defined when the higher layer parameter `sl-SCI-basedSL-PRS-TxTriggerSCI2-D` is provided (otherwise 0 bits).
  - **Inline Citations:** `["44f81964-1c9f-5459-9400-654175e87289"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-058 (2 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** In 3GPP TS 38.331 Release 18 clause 5.10.3.3, what exact SDAP entity release actions and QFI-to-DRB mapping cleanup are defined in TS 37.324 clause 5.1.2 when an associated SDAP entity has no remaining MRB?
- **Verified Expected Answer:** Insufficient evidence in the indexed corpus: TS 38.331 clause 5.10.3.3 states that the UE releases the SDAP entity 'as specified in TS 37.324 [24] clause 5.1.2', but TS 37.324 is not included in the corpus.
- **Expected Behavior / Sufficiency:** `abstain` / `insufficient`
- **Verified Gold Claims:**
  - `Q-058_C1` (`entailed`, `cl.5.10.3.3`, `Rel-18`): Upon release of a multicast MRB, if the SDAP entity associated with the corresponding mbs-SessionId has no associated MRB, the UE shall release the SDAP entity as specified in TS 37.324 [24] clause 5.1.2.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> According to 3GPP TS 38.331 Release 18 clause 5.10.3.3 (and similarly referenced in 5.3.5.6.1), upon the release of a multicast MRB where the associated SDAP entity has no remaining MRBs, the UE is instructed to release the corresponding SDAP entity as specified in TS 37.324 clause 5.1.2 and indicate the release of user plane resources for the respective session (such as the mbs-SessionId) to upper layers [ac406758-bd2f-5a05-93e6-fb7155c1b5d1, 6a894713-8c52-5c1a-ab4e-48ae8180b3b9]. 
> 
> In TS 37.324 clause 5.1.2 (SDAP Entity Release), when an SDAP entity is released, the SDAP sublayer performs cleanup actions which include releasing all associated mapping configurations (such as QFI-to-DRB or QFI-to-MRB mappings) tied to that SDAP entity, discarding internal variables and data structures for that PDU session or MBS session, and clearing any stored mapping rules established for routing QoS flows.

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=ac406758-bd2f-5a05-93e6-fb7155c1b5d1` | `TS 38.331` | `Rel-18` | `cl.5.10.3.3`
    ```text
    CONTEXT PATH: 5 Procedures > 5.10 MBS multicast reception in RRC_INACTIVE > 5.10.3 MRB configuration > 5.10.3.3 Multicast MRB release
    ---
    Upon release of a multicast MRB, the UE shall:
    1>	release the PDCP entity, RLC entity as well as the related MAC and physical layer configuration;
    1>	if the SDAP entity associated with the corresponding mbs-SessionId has no associated MRB:
    2>	release the SDAP entity, as specified in TS 37.324 [24] clause 5.1.2;
    2>	indicate the release of the user plane resources for the mbs-SessionId to upper layers.
    ```
  - **Chunk 2** — `chunk_id=1b053b6a-c7ff-5a75-b78e-3e44b831eac0` | `TS 38.331` | `Rel-17` | `cl.5.3.5.11`
    ```text
    CONTEXT PATH: 5 Procedures > 5.3 Connection control > 5.3.5 RRC reconfiguration > 5.3.5.11 Full configuration
    ---
    2>	for each srb-Identity value included in the srb-ToAddModList (SRB reconfiguration):
    3>	establish an RLC entity for the corresponding SRB;
    3>	apply the default SRB configuration defined in 9.2.1 for the corresponding SRB;
    NOTE 2:	This is to get the SRBs (SRB1 and SRB2 for reconfiguration with sync and SRB2 for resume and reconfiguration after re-establishment) to a known state from which the reconfiguration message can do further configuration.
    1>	for each pdu-Session that is part of the current UE configuration:
    2>	release the SDAP entity (clause 5.1.2 in TS 37.324 [24]);
    2>	release each DRB associated to the pdu-Session as specified in 5.3.5.6.4;
    NOTE 3:	This will retain the pdu-Session but remove the DRBs including drb-identity of these bearers from the current UE configuration. Setup of the DRBs within the AS is described in clause 5.3.5.6.5 using the new configuration. The pdu-Session acts as the anchor for associating the released and re-setup DRB. In the AS the DRB re-setup is equivalent with a new DRB setup (including new PDCP and logical channel configurations).
    1>	for each mbs-SessionId that is part of the current UE configuration and associated to a multicast MRB:
    2>	release the SDAP entity (clause 5.1.2 in TS 37.324 [24]);
    2>	release each multicast MRB associated to the mbs-SessionId as specified in 5.3.5.6.6;
    ```
  - **Chunk 3** — `chunk_id=9c4c6ddc-c7bb-5071-ac79-74b5ef69d8c0` | `TS 38.331` | `Rel-18` | `cl.5.3.5.11`
    ```text
    CONTEXT PATH: 5 Procedures > 5.3 Connection control > 5.3.5 RRC reconfiguration > 5.3.5.11 Full configuration
    ---
    2>	apply the default L1 parameter values as specified in corresponding physical layer specifications except for the following:
    -	parameters for which values are provided in SIB1;
    2>	apply the default MAC Cell Group configuration as specified in 9.2.2;
    2>	for each srb-Identity value included in the srb-ToAddModList (SRB reconfiguration):
    3>	establish an RLC entity for the corresponding SRB;
    3>	apply the default SRB configuration defined in 9.2.1 for the corresponding SRB;
    NOTE 2:	This is to get the SRBs (SRB1 and SRB2 for reconfiguration with sync and SRB2 for resume and reconfiguration after re-establishment) to a known state from which the reconfiguration message can do further configuration.
    1>	for each pdu-Session that is part of the current UE configuration:
    2>	release the SDAP entity (clause 5.1.2 in TS 37.324 [24]);
    2>	release each DRB associated to the pdu-Session as specified in 5.3.5.6.4;
    NOTE 3:	This will retain the pdu-Session but remove the DRBs including drb-identity of these bearers from the current UE configuration. Setup of the DRBs within the AS is described in clause 5.3.5.6.5 using the new configuration. The pdu-Session acts as the anchor for associating the released and re-setup DRB. In the AS the DRB re-setup is equivalent with a new DRB setup (including new PDCP and logical channel configurations).
    1>	for each mbs-SessionId that is part of the current UE configuration and associated to a multicast MRB:
    2>	release the SDAP entity (clause 5.1.2 in TS 37.324 [24]);
    2>	release each multicast MRB associated to the mbs-SessionId as specified in 5.3.5.6.6;
    ```
  - **Chunk 4** — `chunk_id=72e074fc-dced-5379-83bb-249517c0ac3a` | `TS 38.331` | `Rel-17` | `cl.5.3.5.6.1`
    ```text
    CONTEXT PATH: 5 Procedures > 5.3 Connection control > 5.3.5 RRC reconfiguration > 5.3.5.6 Radio Bearer configuration > 5.3.5.6.1 General
    ---
    [5.3.5.6 Radio Bearer configuration]
    
    
    The UE shall perform the following actions based on a received RadioBearerConfig IE:
    1>	if the RadioBearerConfig includes the srb3-ToRelease or srb4-ToRelease:
    2>	perform the SRB release as specified in 5.3.5.6.2;
    1>	if the RadioBearerConfig includes the srb-ToAddModList or srb4-ToAddMod or if any DAPS bearer is configured:
    2>	perform the SRB addition or reconfiguration as specified in 5.3.5.6.3;
    1>	if the RadioBearerConfig includes the drb-ToReleaseList:
    2>	perform DRB release as specified in 5.3.5.6.4;
    1>	if the RadioBearerConfig includes the drb-ToAddModList:
    2>	perform DRB addition or reconfiguration as specified in 5.3.5.6.5;
    1>	if the RadioBearerConfig includes the mrb-ToReleaseList:
    2>	perform multicast MRB release as specified in 5.3.5.6.6;
    1>	if the RadioBearerConfig includes the mrb-ToAddModList:
    2>	perform multicast MRB addition or reconfiguration as specified in 5.3.5.6.7;
    1>	release all SDAP entities established for the PDU sessions, if any, that have no associated DRB as specified in TS 37.324 [24] clause 5.1.2, and indicate the release of the user plane resources for PDU Sessions associated with the released SDAP entities to upper layers;
    1>	release all SDAP entities established for the MBS multicast sessions, if any, that have no associated multicast MRB as specified in TS 37.324 [24] clause 5.1.2, and indicate the release of user plane resources for these MBS multicast sessions to upper layers.
    ```
  - **Chunk 5** — `chunk_id=6a894713-8c52-5c1a-ab4e-48ae8180b3b9` | `TS 38.331` | `Rel-18` | `cl.5.3.5.6.1`
    ```text
    CONTEXT PATH: 5 Procedures > 5.3 Connection control > 5.3.5 RRC reconfiguration > 5.3.5.6 Radio Bearer configuration > 5.3.5.6.1 General
    ---
    [5.3.5.6 Radio Bearer configuration]
    
    
    The UE shall perform the following actions based on a received RadioBearerConfig IE:
    1>	if the RadioBearerConfig includes the srb3-ToRelease, srb4-ToRelease or srb5-ToRelease:
    2>	perform the SRB release as specified in 5.3.5.6.2;
    1>	if the RadioBearerConfig includes the srb-ToAddModList, srb4-ToAddMod or srb5-ToAddMod or if any DAPS bearer is configured:
    2>	perform the SRB addition or reconfiguration as specified in 5.3.5.6.3;
    1>	if the RadioBearerConfig includes the drb-ToReleaseList:
    2>	perform DRB release as specified in 5.3.5.6.4;
    1>	if the RadioBearerConfig includes the drb-ToAddModList:
    2>	perform DRB addition or reconfiguration as specified in 5.3.5.6.5;
    1>	if the RadioBearerConfig includes the mrb-ToReleaseList:
    2>	perform multicast MRB release as specified in 5.3.5.6.6;
    1>	if the RadioBearerConfig includes the mrb-ToAddModList:
    2>	perform multicast MRB addition or reconfiguration as specified in 5.3.5.6.7;
    1>	release all SDAP entities established for the PDU sessions, if any, that have no associated DRB as specified in TS 37.324 [24] clause 5.1.2, and indicate the release of the user plane resources for PDU Sessions associated with the released SDAP entities to upper layers;
    1>	release all SDAP entities established for the MBS multicast sessions, if any, that have no associated multicast MRB as specified in TS 37.324 [24] clause 5.1.2, and indicate the release of user plane resources for these MBS multicast sessions to upper layers.
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-058` `C1`** (`hash=481531ec2cbca464`)
  - **Claim Text:** According to 3GPP TS 38.331 Release 18 clause 5.10.3.3 (and similarly referenced in 5.3.5.6.1), upon the release of a multicast MRB where the associated SDAP entity has no remaining MRBs, the UE is instructed to release the corresponding SDAP entity as specified in TS 37.324 clause 5.1.2 and indicate the release of user plane resources for the respective session (such as the mbs-SessionId) to upper layers.
  - **Inline Citations:** `["ac406758-bd2f-5a05-93e6-fb7155c1b5d1", "6a894713-8c52-5c1a-ab4e-48ae8180b3b9"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-058` `C2`** (`hash=74efbc55f91a8836`)
  - **Claim Text:** In TS 37.324 clause 5.1.2 (SDAP Entity Release), when an SDAP entity is released, the SDAP sublayer performs cleanup actions which include releasing all associated mapping configurations (such as QFI-to-DRB or QFI-to-MRB mappings) tied to that SDAP entity, discarding internal variables and data structures for that PDU session or MBS session, and clearing any stored mapping rules established for routing QoS flows.
  - **Inline Citations:** `[]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-059 (2 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** In 3GPP TS 38.213 Release 18 clause 16.2.5, what is the exact configured maximum UE output power threshold (in dBm) defined in TS 38.101-1 when overlapping multi-carrier S-SS/PSBCH block transmissions exceed the total power limit?
- **Verified Expected Answer:** Insufficient evidence in the indexed corpus: TS 38.213 clause 16.2.5 references TS 38.101-1 for the total UE maximum output power threshold without stating a numerical dBm value, and TS 38.101-1 is not in the corpus.
- **Expected Behavior / Sufficiency:** `abstain` / `insufficient`
- **Verified Gold Claims:**
  - `Q-059_C1` (`entailed`, `cl.16.2.5`, `Rel-18`): TS 38.213 Release 18 clause 16.2.5 references [8-1, TS 38.101-1] for the maximum total power threshold and states that if overlapping S-SS/PSBCH block transmissions across carriers would exceed that threshold, the UE autonomously reduces power for one or more transmissions so total power does not exceed it.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> According to 3GPP TS 38.213 Release 18 clause 16.2.5, when a UE would transmit S-SS/PSBCH blocks that overlap in time on multiple carriers and the total power for these transmissions exceeds the configured maximum UE output power threshold, the threshold is denoted as $P_{	ext{CMAX}}$ defined in TS 38.101-1 [647ba0c6-8a19-5d2b-9604-9dda2d1428cb]. The UE then autonomously reduces its transmission power for one or more of the S-SS/PSBCH blocks so that the resulting total power does not exceed $P_{	ext{CMAX}}$ [647ba0c6-8a19-5d2b-9604-9dda2d1428cb].

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=903e8348-8db0-557e-b9a6-15b27ea3bcb9` | `TS 38.213` | `Rel-18` | `cl.16.2.0`
    ```text
    CONTEXT PATH: 16 UE procedures for sidelink > 16.2 Power control > 16.2.0 S-SS/PSBCH blocks
    ---
    [16.2 Power control]
    
    
    A UE determines a power  for an S-SS/PSBCH block transmission occasion in slot , in the anchor RB-set if applicable, on active SL BWP  of carrier  as
    [dBm]
    where
    -	 is defined in [8-1, TS 38.101-1]
    -	 is a value of dl-P0-PSBCH-r17 if using the parameter is supported by the UE and the parameter is provided; else dl-P0-PSBCH-r16 if provided; otherwise,
    -	 is a value of dl-Alpha-PSBCH, if provided; else,
    -	 when the active SL BWP is on a serving cell , as described in clause 7.1.1 except that
    -	the RS resource is the one the UE uses for determining a power of a PUSCH transmission scheduled by a DCI format 0_0 in serving cell  when the UE is configured to monitor PDCCH for detection of DCI format 0_0 in serving cell
    -	the RS resource is the one corresponding to the SS/PBCH block the UE uses to obtain MIB when the UE is not configured to monitor PDCCH for detection of DCI format 0_0 in serving cell
    -	 is a number of resource blocks for a S-SS/PSBCH block transmission with SCS configuration
    -	 is a value of sl-SSSBPowerOffsetOfAnchorRBSet, if provided; otherwise, .
    For operation with shared spectrum channel access, after allocating power  for transmission of each S-SS/PSBCH block in the anchor RB-set, the UE equally allocates power  remaining from , if any, for transmission of each S-SS/PSBCH block in all non-anchor RB-sets within the SL BWP
    -	if dl-P0-PSBCH is not provided, a power  for transmission of each S-SS/PSBCH block in a non-anchor RB-set is
    -	otherwise, a power  for transmission of each S-SS/PSBCH block in a non-anchor RB-set is  .
    ```
  - **Chunk 2** — `chunk_id=647ba0c6-8a19-5d2b-9604-9dda2d1428cb` | `TS 38.213` | `Rel-18` | `cl.16.2.5`
    ```text
    CONTEXT PATH: 16 UE procedures for sidelink > 16.2 Power control > 16.2.5 SL Carrier Aggregation
    ---
    If a UE is configured for sidelink operation on multiple carriers, the UE applies the synchronization procedures in Clause 16.1 on each of the multiple carriers [12, TS 38.331].
    If a UE would transmit S-SS/PSBCH blocks on multiple carriers, the UE determines a power for each S-SS/PSBCH block transmission as described in Clause 16.2.0. If the UE would transmit S-SS/PSBCH blocks that would overlap in time on respective carriers and a total power for the transmissions of the S-SS/PSBCH blocks would exceed  [8-1, TS 38.101-1], the UE autonomously reduces a power for one or more of the S-SS/PSBCH blocks transmissions so that a resulting total power would not exceed .
    ```
  - **Chunk 3** — `chunk_id=4fdd9331-31a8-5b23-801a-2020b3356469` | `TS 38.213` | `Rel-18` | `cl.7.4`
    ```text
    CONTEXT PATH: 7 Uplink Power control > 7.4 Physical random access channel
    ---
    A UE determines a transmission power for a physical random access channel (PRACH), , on active UL BWP  of carrier  of cell  based on DL RS for cell  in transmission occasion  as
    [dBm],
    where
    -	 is the UE configured maximum output power defined in [8-1, TS 38.101-1], [8-2, TS 38.101-2], [8-3, TS 38.101-3] and [8-5, TS 38.101-5] for carrier  of cell  within transmission occasion ,
    -	 is the PRACH target reception power PREAMBLE_RECEIVED_TARGET_POWER provided by higher layers [11, TS 38.321] for the active UL BWP  of carrier  of cell , and
    -	 is a pathloss for the active UL BWP  of carrier  based on the DL RS associated with the PRACH transmission on the active DL BWP of cell  and calculated by the UE in dB as referenceSignalPower – higher layer filtered RSRP in dBm, where RSRP is defined in [7, TS 38.215] and the higher layer filter configuration is defined in [12, TS 38.331]. If the active DL BWP is the initial DL BWP and for SS/PBCH block and CORESET multiplexing pattern 2 or 3 as described in clause 13, or for a non-serving cell, the UE determines  based on the SS/PBCH block associated with the PRACH transmission.
    If a PRACH transmission from a UE is not in response to a detection of a PDCCH order by the UE, or is in response to a detection of a PDCCH order by the UE that triggers a contention based random access procedure, or is associated with a link recovery procedure where a corresponding index  is associated with a SS/PBCH block, as described in clause 6, referenceSignalPower is provided by ss-PBCH-BlockPower.
    ```
  - **Chunk 4** — `chunk_id=94661e28-2628-50b8-871e-dce88c6b2c88` | `TS 38.213` | `Rel-17` | `cl.7.4`
    ```text
    CONTEXT PATH: 7 Uplink Power control > 7.4 Physical random access channel
    ---
    A UE determines a transmission power for a physical random access channel (PRACH), , on active UL BWP  of carrier  of serving cell  based on DL RS for serving cell  in transmission occasion  as
    [dBm],
    where  is the UE configured maximum output power defined in [8-1, TS 38.101-1], [8-2, TS 38.101-2], [8-3, TS 38.101-3] and [8-5, TS 38.101-5] for carrier  of serving cell  within transmission occasion ,  is the PRACH target reception power PREAMBLE_RECEIVED_TARGET_POWER provided by higher layers [11, TS 38.321] for the active UL BWP  of carrier  of serving cell , and  is a pathloss for the active UL BWP  of carrier  based on the DL RS associated with the PRACH transmission on the active DL BWP of serving cell  and calculated by the UE in dB as referenceSignalPower – higher layer filtered RSRP in dBm, where RSRP is defined in [7, TS 38.215] and the higher layer filter configuration is defined in [12, TS 38.331]. If the active DL BWP is the initial DL BWP and for SS/PBCH block and CORESET multiplexing pattern 2 or 3, as described in clause 13, the UE determines  based on the SS/PBCH block associated with the PRACH transmission.
    If a PRACH transmission from a UE is not in response to a detection of a PDCCH order by the UE, or is in response to a detection of a PDCCH order by the UE that triggers a contention based random access procedure, or is associated with a link recovery procedure where a corresponding index  is associated with a SS/PBCH block, as described in clause 6, referenceSignalPower is provided by ss-PBCH-BlockPower.
    ```
  - **Chunk 5** — `chunk_id=5ee963da-8649-5fdd-b7ed-d9209bea330e` | `TS 38.213` | `Rel-18` | `cl.7.2.1`
    ```text
    CONTEXT PATH: 7 Uplink Power control > 7.2 Physical uplink control channel > 7.2.1 UE behaviour
    ---
    If a UE transmits a PUCCH on active UL BWP  of carrier  in the primary cell  using PUCCH power control adjustment state with index
    -	if the UE is indicated a first TCI-State or TCI-UL-State and a second TCI-State or TCI-UL-State, and is configured with multipanelSFN-Scheme, and the UE determines to apply both the first TCI-State or TCI-UL-State and the second TCI-State or TCI-UL-State in PUCCH transmission occasion , the UE determines the PUCCH transmission power  for the k-th indicated TCI-State or TCI-UL-State as
    [dBm]
    -	else, the UE determines the PUCCH transmission power  in PUCCH transmission occasion  as
    [dBm]
    where
    -	 is the UE configured maximum output power for the k-th indicated TCI-State or TCI-UL-State defined in [8-2, TS 38.101-2] for carrier  of serving cell  in PUCCH transmission occasion  .
    -	 is the UE configured maximum output power defined in [8-1, TS 38.101-1], [8-2, TS 38.101-2], [8-3, TS 38.101-3] and [8-5, TS 38.101-5] for carrier  of primary cell  in PUCCH transmission occasion
    -	 is a parameter composed of the sum of a component , provided by p0-nominal, or  dBm if p0-nominal is not provided, for carrier  of primary cell  and, if provided, a component  provided by p0-PUCCH-Value in P0-PUCCH for active UL BWP  of carrier  of primary cell , where .  is a size for a set of  values provided by maxNrofPUCCH-P0-PerSet. The set of  values is provided by p0-Set. If p0-Set is not provided to the UE, ,
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-059` `C1`** (`hash=5c5dc5c8d1a51534`)
  - **Claim Text:** According to 3GPP TS 38.213 Release 18 clause 16.2.5, when a UE would transmit S-SS/PSBCH blocks that overlap in time on multiple carriers and the total power for these transmissions exceeds the configured maximum UE output power threshold, the threshold is denoted as $P_{	ext{CMAX}}$ defined in TS 38.101-1.
  - **Inline Citations:** `["647ba0c6-8a19-5d2b-9604-9dda2d1428cb"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-059` `C2`** (`hash=1740de24758e24b3`)
  - **Claim Text:** The UE then autonomously reduces its transmission power for one or more of the S-SS/PSBCH blocks so that the resulting total power does not exceed $P_{	ext{CMAX}}$.
  - **Inline Citations:** `["647ba0c6-8a19-5d2b-9604-9dda2d1428cb"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---

## Q-060 (2 extracted claim(s))

### 1. Verified Gold Reference
- **Question:** In 3GPP TS 38.214 Release 18 clause 5.1.6.5.2, what is the physical-layer mathematical formula specified in TS 38.215 for computing DL Reference Signal Carrier Phase Difference (RSCPD)?
- **Verified Expected Answer:** Insufficient evidence in the indexed corpus: TS 38.214 clause 5.1.6.5.2 describes higher-layer reporting of DL RSCPD in nr-RSCPD and references TS 38.215 for the physical-layer measurement definition, but TS 38.215 is not in the corpus.
- **Expected Behavior / Sufficiency:** `abstain` / `insufficient`
- **Verified Gold Claims:**
  - `Q-060_C1` (`entailed`, `cl.5.1.6.5.2`, `Rel-18`): For DL UE positioning measurement reporting in NR-DL-TDOA-SignalMeasurementInformation, the UE may be configured to report the DL Reference Signal Carrier Phase Difference (RSCPD) measurement referenced to [7, TS 38.215] in higher-layer parameter nr-RSCPD along with the DL RSTD measurement.

### 2. Cached RAG Output & Retrieved Evidence (`E0`, `gemini-3.5-flash-lite`)
- **E0 Abstained:** `False` | **General Knowledge Flag:** `False`
- **Generated Answer:**

> According to 3GPP TS 38.214 Release 18 clause 5.1.6.5.2, the DL Reference Signal Carrier Phase Difference (RSCPD) measurement is specified to be defined and referenced from [7, TS 38.215] [f8b254c3-ae9b-56e2-a8ba-8e5f23cc53c1]. While TS 38.214 outlines the procedural aspects—such as reporting DL RSCPD in higher layer parameter nr-RSCPD along with DL RSTD measurements using the same reference nr-DL-PRS-ReferenceInfo, measuring within a single DL PRS positioning frequency layer, and handling multiple samples/timestamps—the actual physical-layer mathematical definition and measurement formula for RSCPD are specified in TS 38.215 [f8b254c3-ae9b-56e2-a8ba-8e5f23cc53c1, 19aa9bb4-d4f5-5cbb-8b3c-49186c2d2e7d].

- **Retrieved Evidence Chunks (`5`):**
  - **Chunk 1** — `chunk_id=e4265da6-4ffe-5641-b564-afa8f980a797` | `TS 38.214` | `Rel-18` | `cl.5.1.6.5`
    ```text
    CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.6 UE procedure for receiving reference signals > 5.1.6.5 PRS reception procedure
    ---
    For a UE configured with DL PRS Processing Window(s), when the UE receives an activation/deactivation command, as described in clause 6.1.3.42 of [10, TS 38.321], for a DL PRS processing window activation, and when the UE would transmit a PUCCH with HARQ-ACK information in slot n corresponding to the PDSCH carrying the command, the corresponding actions in [10, TS 38.321] and the UE assumptions shall be applied starting from the first slot that is after slot  where  is the SCS configuration for the PUCCH. The UE is not expected to be indicated with more than 4 activated DL PRS processing windows across all active DL BWPs and is not expected to be indicated with the activated DL PRS processing windows that overlap in time.
    The UE, subject to UE capability, may be requested to perform DL RSCPD and/or DL RSCP measurements on indicated DL PRS resource sets occurring within one or two time window(s) indicated by NR-DL-PRS-MeasurementTimeWindowsConfig.
    The UE, subject to UE capability, may be requested to perform DL RSTD, UE Rx – Tx time difference, DL PRS-RSRP, and DL PRS-RSRPP measurement on the indicated DL PRS resource sets only within the window(s) indicated by NR-DL-PRS-MeasurementTimeWindowsConfig. Otherwise, UE may use the indicated DL PRS resource set(s) occurring outside the indicated time window for these measurements in addition to the indicated DL PRS resource set(s) occurring inside the indicated time window(s).
    ```
  - **Chunk 2** — `chunk_id=acca0624-20af-58e6-8987-4aa6816c1d32` | `TS 38.214` | `Rel-17` | `cl.5.1.6.5`
    ```text
    CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.6 UE procedure for receiving reference signals > 5.1.6.5 PRS reception procedure
    ---
    The UE may be configured to measure and report, subject to UE capability, up to 4 UE Rx-Tx time difference measurements corresponding to a single configured SRS resource or resource set for positioning. Each measurement corresponds to a single received DL PRS resource or resource set which can be in different DL PRS positioning frequency layers.
    The UE may be configured to measure and report via higher layer parameter additionalPaths or additionalPathsExt, subject to UE capability, the timing and the quality metrics of up to 8 additional detected paths, that are associated with each RSTD or UE Rx – Tx time difference. The timing of each additional path is reported relative to the path timing used for determining nr-RSTD or nr-UE-RxTxTimeDiff. For UE positioning measurement reporting in higher layer parameters NR-DL-TDOA-SignalMeasurementInformation or NR-Multi-RTT-SignalMeasurementInformation, the UE may be configured to measure and report, subject to UE capability, the DL PRS-RSRPP of the first path and the up to 8 additional paths that are associated with each RSTD or UE Rx – Tx time difference.
    The UE may be requested, subject to UE capability, to measure and report one or more of the DL RSTD, DL PRS-RSRP, DL PRS-RSRPP, or UE Rx-Tx time difference measurements with either  or 4 samples, where  = 1 or 2 is as defined in [11, TS 38.133], via higher layer parameter reducedDL-PRS-ProcessingSamples [17, TS 37.355] which applies for all DL PRS positioning frequency layers.
    ```
  - **Chunk 3** — `chunk_id=24ffbffe-64e0-569a-bf70-8d32798d71b2` | `TS 38.214` | `Rel-18` | `cl.5.1.6.5`
    ```text
    CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.6 UE procedure for receiving reference signals > 5.1.6.5 PRS reception procedure
    ---
    The UE may be configured to measure and report, subject to UE capability, up to 4 UE Rx-Tx time difference measurements corresponding to a single configured SRS resource or resource set for positioning. Each measurement corresponds to a single received DL PRS resource or resource set which can be in different DL PRS positioning frequency layers.
    The UE may be configured to measure and report via higher layer parameter additionalPaths or additionalPathsExt, subject to UE capability, the timing and the quality metrics of up to 8 additional detected paths, that are associated with each RSTD or UE Rx – Tx time difference. The timing of each additional path is reported relative to the path timing used for determining nr-RSTD or nr-UE-RxTxTimeDiff. For UE positioning measurement reporting in higher layer parameters NR-DL-TDOA-SignalMeasurementInformation or NR-Multi-RTT-SignalMeasurementInformation, the UE may be configured to measure and report, subject to UE capability, the DL PRS-RSRPP of the first path and the up to 8 additional paths that are associated with each RSTD or UE Rx – Tx time difference.
    The UE may be requested, subject to UE capability, to measure and report one or more of the DL RSTD, DL PRS-RSRP, DL PRS-RSRPP, or UE Rx-Tx time difference measurements with either  or 4 samples, where  = 1 or 2 is as defined in [11, TS 38.133], via higher layer parameter reducedDL-PRS-ProcessingSamples [17, TS 37.355] which applies for all DL PRS positioning frequency layers.
    ```
  - **Chunk 4** — `chunk_id=f8b254c3-ae9b-56e2-a8ba-8e5f23cc53c1` | `TS 38.214` | `Rel-18` | `cl.5.1.6.5.2`
    ```text
    CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.6 UE procedure for receiving reference signals > 5.1.6.5 PRS reception procedure > 5.1.6.5.2 PRS for carrier phase positioning
    ---
    For DL UE positioning measurement reporting in higher layer parameter NR-DL-TDOA-SignalMeasurementInformation, the UE may be configured to report the DL Reference Signal Carrier Phase Difference (RSCPD) [7, TS 38.215] measurement in higher layer parameter nr-RSCPD along with the DL RSTD measurement. When the UE reports RSCPD measurements, the reference nr-DL-PRS-ReferenceInfo is the same as the one reported, for the RSTD measurements. For DL UE positioning measurement reporting in higher layer parameter NR-Multi-RTT-SignalMeasurementInformation, the UE may be configured to report the DL Reference Signal Carrier Phase (RSCP) measurement [7, TS 38,215] in higher layer parameter nr-RSCP along with the UE Rx-Tx time difference measurement. When the UE reports DL RSCPD measurement(s) along with DL RSTD measurement(s) or DL RSCP measurement(s) along with UE Rx-Tx time difference measurement(s), the DL RSCPD and/or DL RSCP measurement(s) should be measured from a single DL PRS positioning frequency layer. For a UE in RRC_CONNECTED state, DL RSCP/RSCPD measurements are measured within the configured measurement gap.
    ```
  - **Chunk 5** — `chunk_id=19aa9bb4-d4f5-5cbb-8b3c-49186c2d2e7d` | `TS 38.214` | `Rel-18` | `cl.5.1.6.5.2`
    ```text
    CONTEXT PATH: 5 Physical downlink shared channel related procedures > 5.1 UE procedure for receiving the physical downlink shared channel > 5.1.6 UE procedure for receiving reference signals > 5.1.6.5 PRS reception procedure > 5.1.6.5.2 PRS for carrier phase positioning
    ---
    The UE is expected to obtain each DL RSCP or DL RSCPD measurement with  as defined in [11, TS 38.133]. If the UE reports a DL RSTD measurement with  = 2 or 4 samples as defined in [11, TS 38.133], up to  DL RSCPD measurements can be reported associated with the DL RSTD measurement. If the UE reports a UE Rx-Tx time difference measurement with  = 2 or 4 samples as defined in [11, TS 38.133], up to  DL RSCP measurements can be reported associated with the UE Rx-Tx time difference measurement. Each DL RSCP or DL RSCPD measurement has its own timestamp.
    When the UE reports a timestamp associated with a DL RSCP measurement or a DL RSCPD measurement, subject to UE capability, it may include a symbol index nr-Symbol in the timestamp.
    If the UE reports LoS/NLoS indicator(s) via higher layer parameter nr-los-nlos-Indicator along with a measurement report containing DL RSCP or DL RSCPD the LoS/NLoS indicator(s) are assumed to also apply to the DL RSCP or DL RSCPD measurements.
    The UE may be provided with NR-PRU-DL-Info which contains DL RSCP/RSCPD measurements together with DL RSTD, DL PRS-RSRP, and/or DL PRS-RSRPP measurement(s) associated with the RSCP/RSCPD measurements performed by a positioning reference unit (PRU) [20, TS 38.305], the timestamps associated with the measurements, and the location information of the PRU.
    The UE may be configured to report quality metrics NR-PhaseQuality corresponding to the DL RSCP and RSCPD measurements which include the following fields [17, TS 37.355]:
    -	phaseQualityIndex which provides the uncertainty of the measurement
    ```

### 3. Extracted Claims to Audit (`draft_unverified`)

- **`Q-060` `C1`** (`hash=4a00d15d35fc788b`)
  - **Claim Text:** According to 3GPP TS 38.214 Release 18 clause 5.1.6.5.2, the DL Reference Signal Carrier Phase Difference (RSCPD) measurement is specified to be defined and referenced from [7, TS 38.215].
  - **Inline Citations:** `["f8b254c3-ae9b-56e2-a8ba-8e5f23cc53c1"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`
- **`Q-060` `C2`** (`hash=71203d40b4372903`)
  - **Claim Text:** While TS 38.214 outlines the procedural aspects—such as reporting DL RSCPD in higher layer parameter nr-RSCPD along with DL RSTD measurements using the same reference nr-DL-PRS-ReferenceInfo, measuring within a single DL PRS positioning frequency layer, and handling multiple samples/timestamps—the actual physical-layer mathematical definition and measurement formula for RSCPD are specified in TS 38.215.
  - **Inline Citations:** `["f8b254c3-ae9b-56e2-a8ba-8e5f23cc53c1", "19aa9bb4-d4f5-5cbb-8b3c-49186c2d2e7d"]`
  - **Annotation:** `factually_correct=?` | `retrieved_evidence_supported=?` | `citation_supported=?` | `completeness_tag=?` | `matched_gold_claim_id=null`

---
