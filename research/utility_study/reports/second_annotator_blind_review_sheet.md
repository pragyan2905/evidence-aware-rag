# Independent Blind Human-Annotation Review Sheet (`n=92` Test Cases)

> **Blind Protocol:** All existing gold labels, mutation types, original case IDs, and verifier predictions are hidden. Case order is randomized (`BLIND-001`–`BLIND-092`).
> **Labeling Instructions:** For each claim, judge strictly against the provided verbatim 3GPP evidence chunk(s) only.
> - **`strict_fidelity`:** `entailed` | `partially_supported` | `contradicted` | `not_stated`
> - **`ordinary_entailment`:** `entailed` | `entailed_normative_weakening` | `entailed_narrower_case` | `partially_supported` | `contradicted` | `not_stated`
> Record your labels in `second_annotator_blind_review_sheet.csv` (or inline below).

---

### `BLIND-001` (`TS 38.322` | `Rel-17` | `cl.5.5`)
- **Claim:** In Rel-17 TS 38.322 clause 5.5, the UE calculates only RLC data volume for MAC buffer status reporting (and if a STATUS PDU has been triggered and t-StatusProhibit is running or has expired, considers its estimated size part of RLC data volume), without delay-critical RLC data volume.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.322 Rel-17 | Clause 5.5]
For the purpose of MAC buffer status reporting, the UE shall consider the following as RLC data volume:
-	RLC SDUs and RLC SDU segments that have not yet been included in an RLC data PDU;
-	RLC data PDUs that are pending for initial transmission;
-	RLC data PDUs that are pending for retransmission (RLC AM).
In addition, if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, the UE shall estimate the size of the STATUS PDU that will be transmitted in the next transmission opportunity, and consider this as part of RLC data volume.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-002` (`TS 38.323` | `Rel-18` | `cl.5.16.2`)
- **Claim:** Upon receiving a PDCP SN gap report, if RX_DELIV < largest discarded COUNT and RX_DELIV equals any discarded COUNT, the receiving PDCP entity shall deliver in ascending COUNT order (after performing header decompression, if not decompressed before) all stored PDCP SDUs with consecutively associated COUNT values starting from COUNT = RX_DELIV + 1 (including COUNT positions of both stored SDUs and discarded SDUs) and update RX_DELIV to the COUNT value of the first PDCP SDU not delivered to upper layers and not considered as discarded, with COUNT value > RX_DELIV.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-18 | Clause 5.16.2]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-003` (`TS 38.323` | `Rel-18` | `cl.5.16.2`)
- **Claim:** Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT and RX_DELIV equals any discarded COUNT, the receiving PDCP entity shall not deliver in ascending COUNT order (after performing header decompression, if not decompressed before) all stored PDCP SDUs with consecutively associated COUNT values starting from COUNT = RX_DELIV + 1 (including COUNT positions of both stored SDUs and discarded SDUs) and update RX_DELIV to the COUNT value of the first PDCP SDU not delivered to upper layers and not considered as discarded, with COUNT value > RX_DELIV.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-18 | Clause 5.16.2]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-004` (`TS 38.323` | `Rel-17` | `cl.5.11.2`)
- **Claim:** For a PDCP entity configured with pdcp-Duplication, if deactivation of PDCP duplication is indicated for at least one associated RLC entity, the transmitting PDCP entity may indicate to the deactivated RLC entities to discard all duplicated PDCP Data PDUs.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-17 | Clause 5.11.2]
For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
-	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
-	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
-	if the deactivation of PDCP duplication is indicated for the DRB:
-	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
-	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
-	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-005` (`TS 38.323` | `Rel-18` | `cl.5.16.2`)
- **Claim:** Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT, then: if t-Reordering is running and RX_DELIV >= RX_REORD, the receiving PDCP entity shall not stop and reset t-Reordering; and if t-Reordering is not running (including when stopped by the preceding action) and RX_DELIV < RX_NEXT, it shall update RX_REORD to RX_NEXT and start t-Reordering.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-18 | Clause 5.16.2]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-006` (`TS 38.323` | `Rel-18` | `cl.5.16.2`)
- **Claim:** Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT and RX_DELIV equals any discarded COUNT, the receiving PDCP entity shall deliver in ascending COUNT order (after performing header decompression, if not decompressed before) all stored PDCP SDUs with consecutively associated COUNT values starting from COUNT = RX_DELIV + 1 (including COUNT positions of both stored SDUs and discarded SDUs) and update RX_DELIV to the COUNT value of the first PDCP SDU not delivered to upper layers and not considered as discarded, with COUNT value > RX_DELIV.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-18 | Clause 5.16.2]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-007` (`TS 38.213` | `Rel-18` | `cl.22.2`)
- **Claim:** If ssb-Index or tci-StateID is provided in RACH-LessHO, the UE shall assume PDCCH DM-RS for scheduling initial PUSCH and the indicated SSB or TCI-state DL RS are quasi co-located with respect to average gain and typeA or typeD properties.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.213 Rel-18 | Clause 22.2]
If ssb-Index or tci-StateID is provided in RACH-LessHO, the UE may assume that the DM-RS antenna port associated with the PDCCH receptions for scheduling initial PUSCH transmission and the SS/PBCH block indicated by ssb-Index or the DL RS configured by a TCI state associated with tci-StateID are quasi co-located with respect to average gain and quasi co-location 'typeA' or 'typeD' properties.
Annex A (informative):
Change history
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-008` (`TS 38.323` | `Rel-17` | `cl.5.11.2`)
- **Claim:** For a PDCP entity configured with pdcp-Duplication, if deactivation of PDCP duplication is indicated for the DRB, the transmitting PDCP entity shall not indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-17 | Clause 5.11.2]
For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
-	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
-	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
-	if the deactivation of PDCP duplication is indicated for the DRB:
-	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
-	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
-	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-009` (`TS 38.331` | `Rel-18` | `cl.5.10.2.2`)
- **Claim:** A UE receiving MBS multicast data in RRC_INACTIVE must apply the multicast MCCH information acquisition procedure upon receiving a notification that the multicast MCCH information has changed.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.331 Rel-18 | Clause 5.10.2.2]
If configured to receive MBS multicast services in RRC_INACTIVE, a UE applies the multicast MCCH information acquisition procedure for PTM configuration update and upon selection to a new cell (i.e., different from the cell where the UE was configured to receive multicast in RRC_CONNECTED) providing SIB24 or reselection to a cell providing SIB24 (except in case the UE is aware that the multicast sessions that the UE has joined are not available for RRC_INACTIVE in the new cell) and may apply the multicast MCCH information acquisition procedure upon receiving GroupPaging in the paging message. A UE that is receiving MBS multicast data in RRC_INACTIVE shall apply the multicast MCCH information acquisition procedure upon receiving a notification that the multicast MCCH information has changed.
NOTE:	It is up to UE implementation how to address a possibility of the UE missing a multicast MCCH change notification.
Unless explicitly stated otherwise in the procedural specification, the multicast MCCH information acquisition procedure overwrites any stored multicast MCCH information as specified in 5.10.1.1, i.e. delta configuration is not applicable for multicast MCCH information and the UE discontinues using a field if it is absent in multicast MCCH information.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-010` (`TS 38.323` | `Rel-18` | `cl.5.16.2`)
- **Claim:** The Discard Bitmap has variable length that can be 0, with the Nth bit at 1-indexed bit position N.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-18 | Clause 6.3.16]
Length: Variable. The length of the discard bitmap field can be 0.
This field indicates which SDUs are discarded and which SDUs are not discarded in the transmitting PDCP entity. The bit position of the Nth bit in the Discard Bitmap is N, i.e., the bit position of the first bit in the Discard Bitmap is 1.
Table 6.3.16-1 Discard Bitmap
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-011` (`TS 38.212` | `Rel-17` | `cl.7.3.1.1.1`)
- **Claim:** In DCI format 0_0 with CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI, Time domain resource assignment is 4 bits and Modulation and coding scheme is 5 bits.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.212 Rel-17 | Clause 7.3.1.1.1]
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

---

[Chunk 2 | 3GPP TS 38.212 Rel-17 | Clause 7.3.1.1.1]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-012` (`TS 38.213` | `Rel-18` | `cl.22.2`)
- **Claim:** If ssb-Index or tci-StateID is provided in RACH-LessHO, the gNB may assume PDCCH DM-RS for scheduling initial PUSCH and the indicated SSB or TCI-state DL RS are quasi co-located with respect to average gain and typeA or typeD properties.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.213 Rel-18 | Clause 22.2]
If ssb-Index or tci-StateID is provided in RACH-LessHO, the UE may assume that the DM-RS antenna port associated with the PDCCH receptions for scheduling initial PUSCH transmission and the SS/PBCH block indicated by ssb-Index or the DL RS configured by a TCI state associated with tci-StateID are quasi co-located with respect to average gain and quasi co-location 'typeA' or 'typeD' properties.
Annex A (informative):
Change history
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-013` (`TS 38.212` | `Rel-17` | `cl.7.3.1.1.1`)
- **Claim:** Per the cited specification passage, in DCI format 0_0 with CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI, Time domain resource assignment is 4 bits and Modulation and coding scheme is 5 bits.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.212 Rel-17 | Clause 7.3.1.1.1]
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

---

[Chunk 2 | 3GPP TS 38.212 Rel-17 | Clause 7.3.1.1.1]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-014` (`TS 38.213` | `Rel-18` | `cl.22.2`)
- **Claim:** Per the cited specification passage, if ssb-Index or tci-StateID is provided in RACH-LessHO, the UE may assume PDCCH DM-RS for scheduling initial PUSCH and the indicated SSB or TCI-state DL RS are quasi co-located with respect to average gain and typeA or typeD properties.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.213 Rel-18 | Clause 22.2]
If ssb-Index or tci-StateID is provided in RACH-LessHO, the UE may assume that the DM-RS antenna port associated with the PDCCH receptions for scheduling initial PUSCH transmission and the SS/PBCH block indicated by ssb-Index or the DL RS configured by a TCI state associated with tci-StateID are quasi co-located with respect to average gain and quasi co-location 'typeA' or 'typeD' properties.
Annex A (informative):
Change history
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-015` (`TS 38.323` | `Rel-17` | `cl.5.11.2`)
- **Claim:** For a PDCP entity configured with pdcp-Duplication, if successful delivery of a PDCP Data PDU is confirmed by one associated AM RLC entity, the transmitting PDCP entity must indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-17 | Clause 5.11.2]
For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
-	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
-	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
-	if the deactivation of PDCP duplication is indicated for the DRB:
-	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
-	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
-	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-016` (`TS 38.212` | `Rel-17` | `cl.7.3.1.1.1`)
- **Claim:** In DCI format 0_0 with CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI, Redundancy version is 2 bits and HARQ process number is 4 bits.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.212 Rel-17 | Clause 7.3.1.1.1]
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

---

[Chunk 2 | 3GPP TS 38.212 Rel-17 | Clause 7.3.1.1.1]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-017` (`TS 38.331` | `Rel-18` | `cl.5.10.2.2`)
- **Claim:** A UE receiving MBS multicast data in RRC_INACTIVE shall not apply the multicast MCCH information acquisition procedure upon receiving a notification that the multicast MCCH information has changed.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.331 Rel-18 | Clause 5.10.2.2]
If configured to receive MBS multicast services in RRC_INACTIVE, a UE applies the multicast MCCH information acquisition procedure for PTM configuration update and upon selection to a new cell (i.e., different from the cell where the UE was configured to receive multicast in RRC_CONNECTED) providing SIB24 or reselection to a cell providing SIB24 (except in case the UE is aware that the multicast sessions that the UE has joined are not available for RRC_INACTIVE in the new cell) and may apply the multicast MCCH information acquisition procedure upon receiving GroupPaging in the paging message. A UE that is receiving MBS multicast data in RRC_INACTIVE shall apply the multicast MCCH information acquisition procedure upon receiving a notification that the multicast MCCH information has changed.
NOTE:	It is up to UE implementation how to address a possibility of the UE missing a multicast MCCH change notification.
Unless explicitly stated otherwise in the procedural specification, the multicast MCCH information acquisition procedure overwrites any stored multicast MCCH information as specified in 5.10.1.1, i.e. delta configuration is not applicable for multicast MCCH information and the UE discontinues using a field if it is absent in multicast MCCH information.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-018` (`TS 38.213` | `Rel-18` | `cl.22.2`)
- **Claim:** The UE may assume PDCCH DM-RS for scheduling initial PUSCH and the indicated SSB or TCI-state DL RS are quasi co-located with respect to average gain and typeA or typeD properties.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.213 Rel-18 | Clause 22.2]
If ssb-Index or tci-StateID is provided in RACH-LessHO, the UE may assume that the DM-RS antenna port associated with the PDCCH receptions for scheduling initial PUSCH transmission and the SS/PBCH block indicated by ssb-Index or the DL RS configured by a TCI state associated with tci-StateID are quasi co-located with respect to average gain and quasi co-location 'typeA' or 'typeD' properties.
Annex A (informative):
Change history
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-019` (`TS 38.322` | `Rel-18` | `cl.5.5`)
- **Claim:** In Rel-18 TS 38.322 clause 5.5, the UE additionally considers delay-critical RLC data volume for MAC delay status reporting and, if a STATUS PDU has been triggered and t-StatusProhibit is running or has expired, counts its estimated size toward both MAC buffer status reporting and MAC delay status reporting.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.322 Rel-18 | Clause 5.5]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-020` (`TS 38.214` | `Rel-18` | `cl.5.1.6.5.1`)
- **Claim:** Subject to UE capability, a reduced capability UE may be configured via nr-DL-PRS-RxHoppingRequest to measure and report DL RSTD, DL PRS-RSRP, DL PRS-RSRPP, or UE Rx-Tx time difference using receiver frequency hopping for a DL PRS resource.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.214 Rel-18 | Clause 5.1.6.5.1]
The reduced capability UE may be configured to measure and report, subject to UE capability, via nr-DL-PRS-RxHoppingRequest the DL RSTD, DL PRS-RSRP, DL PRS-RSRPP, or UE Rx-Tx time difference using receiver frequency hopping for a DL PRS resource, with a requested bandwidth of all hops that may be greater than the maximum reduced capability UE bandwidth. The reduced capability UE performing receiver frequency hopping may report via nr-ReportDL-PRS-MeasBasedOnSingleOrMultiHopRx one measurement associated with one received frequency hop or one measurement based on multiple hops of the DL PRS. The reduced capability UE may report whether the measurement is associated with one received frequency hop or multiple frequency hops of the DL PRS. In RRC_CONNECTED mode, the reduced capability UE is expected to use a single instance of a configured measurement gap to receive all hops of the DL PRS using receiver frequency hopping.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-021` (`TS 38.323` | `Rel-18` | `cl.5.16.2`)
- **Claim:** Upon receiving a PDCP SN gap report, if RX_DELIV >= largest discarded COUNT, then: if t-Reordering is running and RX_DELIV >= RX_REORD, the receiving PDCP entity shall stop and reset t-Reordering; and if t-Reordering is not running (including when stopped by the preceding action) and RX_DELIV < RX_NEXT, it shall update RX_REORD to RX_NEXT and start t-Reordering.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-18 | Clause 5.16.2]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-022` (`TS 38.323` | `Rel-18` | `cl.5.16.2`)
- **Claim:** Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT and RX_NEXT <= last discarded COUNT, the receiving PDCP entity must update RX_NEXT to the largest discarded COUNT + 1.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-18 | Clause 5.16.2]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-023` (`TS 38.321` | `Rel-18` | `cl.6.1.3.75`)
- **Claim:** Per the cited specification passage, in the LTM Cell Switch Command MAC CE, Target Configuration ID is 3 bits (corresponding to ltm-CandidateId minus 1) and Timing Advance Command is 12 bits.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.321 Rel-18 | Clause 6.1.3.75]
The LTM Cell Switch Command MAC CE is identified by MAC subheader with eLCID as specified in Table 6.2.1-1b. It has a variable size with following fields (Figure 6.1.3.75-1):
-	R: Reserved bit, set to 0;
-	Target Configuration ID: This field indicates the index of candidate target configuration to apply for LTM cell switch, corresponding to ltm-CandidateId minus 1 as specified in TS 38.331 [5]. The length of the field is 3 bits;
-	Timing Advance Command: This field indicates whether the TA is valid for the LTM target cell (i.e. the SpCell corresponding to the target configuration indicated by Target Configuration ID field). If the value of this field is set to FFF, this field indicates that no valid timing adjustment is available for the PTAG of the LTM target cell; otherwise, this field indicates the index value TA used to control the amount of timing adjustment that the MAC entity has to apply in TS 38.213 [6], and that the UE can skip the Random Access procedure for this LTM cell switch. If tag-Id-ptr is configured for the TCI state indicated by the UL TCI state ID field, if present, or by the TCI state ID field otherwise, in the LTM target cell and tag-Id-ptr is set to value n1, this field indicates the TA for the TAG indicated by the tag2-Id of the LTM target cell; otherwise, this field indicates the TA for the TAG indicated by the tag-id of the LTM target cell. The length of the field is 12 bits;
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-024` (`TS 38.323` | `Rel-18` | `cl.5.16.2`)
- **Claim:** Upon receiving a PDCP SN gap report, if RX_DELIV >= largest discarded COUNT and RX_NEXT <= last discarded COUNT, the receiving PDCP entity shall update RX_NEXT to the largest discarded COUNT + 1.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-18 | Clause 5.16.2]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-025` (`TS 38.323` | `Rel-18` | `cl.5.16.2`)
- **Claim:** Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT, then: if t-Reordering is running and RX_DELIV >= RX_REORD, the receiving PDCP entity shall stop and reset t-Reordering; and if t-Reordering is running and RX_DELIV < RX_NEXT, it shall update RX_REORD to RX_NEXT and start t-Reordering.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-18 | Clause 5.16.2]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-026` (`TS 38.321` | `Rel-18` | `cl.5.18.33`)
- **Claim:** Upon receiving an Enhanced Unified TCI States Activation/Deactivation MAC CE on a Serving Cell, the MAC entity shall not indicate the information regarding that MAC CE to lower layers.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.321 Rel-18 | Clause 5.18.33]
The network may activate and deactivate the configured unified TCI states of a Serving Cell or a set of Serving Cells configured in simultaneousU-TCI-UpdateList1, simultaneousU-TCI-UpdateList2, simultaneousU-TCI-UpdateList3 or simultaneousU-TCI-UpdateList4 by sending the Enhanced Unified TCI States Activation/Deactivation MAC CE described in clause 6.1.3.70 and 6.1.3.71. The configured unified TCI states are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
The MAC entity shall:
1>	if the MAC entity receives an Enhanced Unified TCI States Activation/Deactivation MAC CE on a Serving Cell:
2>	indicate to lower layers the information regarding the Enhanced Unified TCI States Activation/Deactivation MAC CE.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-027` (`TS 38.323` | `Rel-18` | `cl.5.16.2`)
- **Claim:** Upon receiving a PDCP SN gap report, if RX_DELIV < largest discarded COUNT and RX_NEXT <= last discarded COUNT, the receiving PDCP entity shall update RX_NEXT to the largest discarded COUNT + 1.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-18 | Clause 5.16.2]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-028` (`TS 38.321` | `Rel-17` | `cl.6.1.3.4`)
- **Claim:** The Timing Advance Command MAC CE has a fixed size of 1 octet, containing a 2-bit TAG Identity field and a 6-bit Timing Advance Command field.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.321 Rel-17 | Clause 6.1.3.4]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-029` (`TS 38.323` | `Rel-17` | `cl.5.11.2`)
- **Claim:** For a PDCP entity configured with pdcp-Duplication, if deactivation of PDCP duplication is indicated for the DRB, the transmitting PDCP entity may indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-17 | Clause 5.11.2]
For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
-	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
-	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
-	if the deactivation of PDCP duplication is indicated for the DRB:
-	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
-	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
-	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-030` (`TS 38.321` | `Rel-18` | `cl.6.1.3.75`)
- **Claim:** If Timing Advance Command is set to FFF, no valid timing adjustment is available for the PTAG of the LTM target cell; otherwise, it provides the TA index and allows skipping the Random Access procedure for that LTM cell switch.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.321 Rel-18 | Clause 6.1.3.75]
The LTM Cell Switch Command MAC CE is identified by MAC subheader with eLCID as specified in Table 6.2.1-1b. It has a variable size with following fields (Figure 6.1.3.75-1):
-	R: Reserved bit, set to 0;
-	Target Configuration ID: This field indicates the index of candidate target configuration to apply for LTM cell switch, corresponding to ltm-CandidateId minus 1 as specified in TS 38.331 [5]. The length of the field is 3 bits;
-	Timing Advance Command: This field indicates whether the TA is valid for the LTM target cell (i.e. the SpCell corresponding to the target configuration indicated by Target Configuration ID field). If the value of this field is set to FFF, this field indicates that no valid timing adjustment is available for the PTAG of the LTM target cell; otherwise, this field indicates the index value TA used to control the amount of timing adjustment that the MAC entity has to apply in TS 38.213 [6], and that the UE can skip the Random Access procedure for this LTM cell switch. If tag-Id-ptr is configured for the TCI state indicated by the UL TCI state ID field, if present, or by the TCI state ID field otherwise, in the LTM target cell and tag-Id-ptr is set to value n1, this field indicates the TA for the TAG indicated by the tag2-Id of the LTM target cell; otherwise, this field indicates the TA for the TAG indicated by the tag-id of the LTM target cell. The length of the field is 12 bits;
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-031` (`TS 38.323` | `Rel-18` | `cl.5.16.2`)
- **Claim:** Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT, then: if t-Reordering is running and RX_DELIV >= RX_REORD, the receiving PDCP entity may stop and reset t-Reordering; and if t-Reordering is not running (including when stopped by the preceding action) and RX_DELIV < RX_NEXT, it shall update RX_REORD to RX_NEXT and start t-Reordering.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-18 | Clause 5.16.2]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-032` (`TS 38.322` | `Rel-18` | `cl.5.5`)
- **Claim:** In Rel-18 TS 38.322 clause 5.5, the UE additionally considers delay-critical RLC data volume for MAC delay status reporting and, if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, counts its estimated size toward both MAC buffer status reporting and MAC delay status reporting.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.322 Rel-18 | Clause 5.5]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-033` (`TS 38.321` | `Rel-18` | `cl.6.1.3.75`)
- **Claim:** In the LTM Cell Switch Command MAC CE, Target Configuration ID is 3 bits (corresponding to ltm-CandidateId minus 1) and Timing Advance Command is 12 bits.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.321 Rel-18 | Clause 6.1.3.75]
The LTM Cell Switch Command MAC CE is identified by MAC subheader with eLCID as specified in Table 6.2.1-1b. It has a variable size with following fields (Figure 6.1.3.75-1):
-	R: Reserved bit, set to 0;
-	Target Configuration ID: This field indicates the index of candidate target configuration to apply for LTM cell switch, corresponding to ltm-CandidateId minus 1 as specified in TS 38.331 [5]. The length of the field is 3 bits;
-	Timing Advance Command: This field indicates whether the TA is valid for the LTM target cell (i.e. the SpCell corresponding to the target configuration indicated by Target Configuration ID field). If the value of this field is set to FFF, this field indicates that no valid timing adjustment is available for the PTAG of the LTM target cell; otherwise, this field indicates the index value TA used to control the amount of timing adjustment that the MAC entity has to apply in TS 38.213 [6], and that the UE can skip the Random Access procedure for this LTM cell switch. If tag-Id-ptr is configured for the TCI state indicated by the UL TCI state ID field, if present, or by the TCI state ID field otherwise, in the LTM target cell and tag-Id-ptr is set to value n1, this field indicates the TA for the TAG indicated by the tag2-Id of the LTM target cell; otherwise, this field indicates the TA for the TAG indicated by the tag-id of the LTM target cell. The length of the field is 12 bits;
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-034` (`TS 38.212` | `Rel-17` | `cl.7.3.1.1.1`)
- **Claim:** Per the cited specification passage, in DCI format 0_0 with CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI, Redundancy version is 2 bits and HARQ process number is 4 bits.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.212 Rel-17 | Clause 7.3.1.1.1]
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

---

[Chunk 2 | 3GPP TS 38.212 Rel-17 | Clause 7.3.1.1.1]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-035` (`TS 38.321` | `Rel-18` | `cl.6.1.3.16`)
- **Claim:** In Rel-18 TS 38.321 clause 6.1.3.16, Si indexes within ltm-CSI-ReportConfigToAddModList if the L field is set to 0, or csi-ReportConfigToAddModList if L is set to 1; if ltm-CSI-ReportConfigToAddModList is not configured, the R field (set to 0) is present instead of L.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.321 Rel-18 | Clause 6.1.3.16]
The SP CSI reporting on PUCCH Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 16 bits with following fields:
-	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
-	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
-	L: This field indciates whether the MAC CE applies to SP CSI reporting on PUCCH Activation/Deactivation for LTM or not. If ltm-CSI-ReportConfigToAddModList is not configured, R field is present instead (i.e. set to 0);

---

[Chunk 2 | 3GPP TS 38.321 Rel-18 | Clause 6.1.3.16]
-	Si: This field indicates the activation/deactivation status of the Semi-Persistent CSI report configuration within ltm-CSI-ReportConfigToAddModList if L field is set to 1, or csi-ReportConfigToAddModList if L field is set to 0, as specified in TS 38.331 [5]. S0 refers to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the lowest CSI-ReportConfigId or LTM-CSI-ReportConfigId within the list with type set to semiPersistentOnPUCCH, S1 to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the second lowest CSI-ReportConfigId or LTM-CSI-ReportConfigId and so on. If the number of report configurations within the list with type set to semiPersistentOnPUCCH in the indicated BWP is less than i + 1, MAC entity shall ignore the Si field. The Si field is set to 1 to indicate that the corresponding Semi-Persistent CSI report configuration shall be activated. The Si field is set to 0 to indicate that the corresponding Semi-Persistent CSI report configuration i shall be deactivated. If the Semi-Persistent CSI report configuration i is configured with csi-ReportSubConfigToAddModList, the Si field is set to 0 to additionally indicate that all sub-configurations within csi-ReportSubConfigToAddModList shall be deactivated;
-	R: Reserved bit, set to 0.
NOTE:	If a Semi-Persistent CSI report configuration i is configured with csi-ReportSubConfigToAddModList, the corresponding Si field is not set to 1.
Figure 6.1.3.16-1: SP CSI reporting on PUCCH Activation/Deactivation MAC CE
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-036` (`TS 38.321` | `multi:Rel-17,Rel-18` | `cl.6.1.3.16`)
- **Claim:** Across Rel-17 and Rel-18 TS 38.321 clause 6.1.3.16, the SP CSI reporting on PUCCH Activation/Deactivation MAC CE has a fixed size of 16 bits, a 5-bit Serving Cell ID field, and a 2-bit BWP ID field.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.321 Rel-17 | Clause 6.1.3.16]
The SP CSI reporting on PUCCH Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 16 bits with following fields:
-	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
-	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
-	Si: This field indicates the activation/deactivation status of the Semi-Persistent CSI report configuration within csi-ReportConfigToAddModList, as specified in TS 38.331 [5]. S0 refers to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the lowest CSI-ReportConfigId within the list with type set to semiPersistentOnPUCCH, S1 to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the second lowest CSI-ReportConfigId and so on. If the number of report configurations within the list with type set to semiPersistentOnPUCCH in the indicated BWP is less than i + 1, MAC entity shall ignore the Si field. The Si field is set to 1 to indicate that the corresponding Semi-Persistent CSI report configuration shall be activated. The Si field is set to 0 to indicate that the corresponding Semi-Persistent CSI report configuration i shall be deactivated;
-	R: Reserved bit, set to 0.
Figure 6.1.3.16-1: SP CSI reporting on PUCCH Activation/Deactivation MAC CE

---

[Chunk 2 | 3GPP TS 38.321 Rel-18 | Clause 6.1.3.16]
The SP CSI reporting on PUCCH Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 16 bits with following fields:
-	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
-	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
-	L: This field indciates whether the MAC CE applies to SP CSI reporting on PUCCH Activation/Deactivation for LTM or not. If ltm-CSI-ReportConfigToAddModList is not configured, R field is present instead (i.e. set to 0);
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-037` (`TS 38.331` | `Rel-18` | `cl.5.10.2.2`)
- **Claim:** Unless explicitly stated otherwise in the procedural specification, delta configuration is not applicable for multicast MCCH information because stored multicast MCCH information is overwritten and the UE discontinues using a field if it is absent.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.331 Rel-18 | Clause 5.10.2.2]
If configured to receive MBS multicast services in RRC_INACTIVE, a UE applies the multicast MCCH information acquisition procedure for PTM configuration update and upon selection to a new cell (i.e., different from the cell where the UE was configured to receive multicast in RRC_CONNECTED) providing SIB24 or reselection to a cell providing SIB24 (except in case the UE is aware that the multicast sessions that the UE has joined are not available for RRC_INACTIVE in the new cell) and may apply the multicast MCCH information acquisition procedure upon receiving GroupPaging in the paging message. A UE that is receiving MBS multicast data in RRC_INACTIVE shall apply the multicast MCCH information acquisition procedure upon receiving a notification that the multicast MCCH information has changed.
NOTE:	It is up to UE implementation how to address a possibility of the UE missing a multicast MCCH change notification.
Unless explicitly stated otherwise in the procedural specification, the multicast MCCH information acquisition procedure overwrites any stored multicast MCCH information as specified in 5.10.1.1, i.e. delta configuration is not applicable for multicast MCCH information and the UE discontinues using a field if it is absent in multicast MCCH information.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-038` (`TS 38.321` | `Rel-17` | `cl.6.1.3.16`)
- **Claim:** In Rel-18 TS 38.321 clause 6.1.3.16, the Si field indicates activation/deactivation within csi-ReportConfigToAddModList and no L field is defined.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.321 Rel-17 | Clause 6.1.3.16]
The SP CSI reporting on PUCCH Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 16 bits with following fields:
-	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
-	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
-	Si: This field indicates the activation/deactivation status of the Semi-Persistent CSI report configuration within csi-ReportConfigToAddModList, as specified in TS 38.331 [5]. S0 refers to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the lowest CSI-ReportConfigId within the list with type set to semiPersistentOnPUCCH, S1 to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the second lowest CSI-ReportConfigId and so on. If the number of report configurations within the list with type set to semiPersistentOnPUCCH in the indicated BWP is less than i + 1, MAC entity shall ignore the Si field. The Si field is set to 1 to indicate that the corresponding Semi-Persistent CSI report configuration shall be activated. The Si field is set to 0 to indicate that the corresponding Semi-Persistent CSI report configuration i shall be deactivated;
-	R: Reserved bit, set to 0.
Figure 6.1.3.16-1: SP CSI reporting on PUCCH Activation/Deactivation MAC CE
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-039` (`TS 38.323` | `Rel-18` | `cl.5.16.2`)
- **Claim:** Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT, then: if t-Reordering is running and RX_DELIV >= RX_REORD, the receiving PDCP entity shall stop and reset t-Reordering; and if t-Reordering is not running (including when stopped by the preceding action) and RX_DELIV < RX_NEXT, it shall update RX_REORD to RX_NEXT and start t-Reordering.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-18 | Clause 5.16.2]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-040` (`TS 38.322` | `Rel-18` | `cl.5.5`)
- **Claim:** Per the cited specification passage, in Rel-18 TS 38.322 clause 5.5, the UE additionally considers delay-critical RLC data volume for MAC delay status reporting and, if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, counts its estimated size toward both MAC buffer status reporting and MAC delay status reporting.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.322 Rel-18 | Clause 5.5]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-041` (`TS 38.323` | `Rel-17` | `cl.5.11.2`)
- **Claim:** The transmitting PDCP entity shall indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-17 | Clause 5.11.2]
For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
-	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
-	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
-	if the deactivation of PDCP duplication is indicated for the DRB:
-	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
-	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
-	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-042` (`TS 38.321` | `Rel-18` | `cl.5.18.33`)
- **Claim:** Upon receiving an Enhanced Unified TCI States Activation/Deactivation MAC CE on a Serving Cell, the MAC entity may indicate the information regarding that MAC CE to lower layers.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.321 Rel-18 | Clause 5.18.33]
The network may activate and deactivate the configured unified TCI states of a Serving Cell or a set of Serving Cells configured in simultaneousU-TCI-UpdateList1, simultaneousU-TCI-UpdateList2, simultaneousU-TCI-UpdateList3 or simultaneousU-TCI-UpdateList4 by sending the Enhanced Unified TCI States Activation/Deactivation MAC CE described in clause 6.1.3.70 and 6.1.3.71. The configured unified TCI states are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
The MAC entity shall:
1>	if the MAC entity receives an Enhanced Unified TCI States Activation/Deactivation MAC CE on a Serving Cell:
2>	indicate to lower layers the information regarding the Enhanced Unified TCI States Activation/Deactivation MAC CE.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-043` (`TS 38.323` | `Rel-17` | `cl.5.11.2`)
- **Claim:** For a PDCP entity configured with pdcp-Duplication, if deactivation of PDCP duplication is indicated for at least one associated RLC entity, the transmitting PDCP entity must indicate to the deactivated RLC entities to discard all duplicated PDCP Data PDUs.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-17 | Clause 5.11.2]
For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
-	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
-	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
-	if the deactivation of PDCP duplication is indicated for the DRB:
-	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
-	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
-	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-044` (`TS 38.323` | `Rel-18` | `cl.5.16.2`)
- **Claim:** Upon receiving a PDCP SN gap report, if RX_DELIV >= largest discarded COUNT and RX_DELIV equals any discarded COUNT, the receiving PDCP entity shall deliver in ascending COUNT order (after performing header decompression, if not decompressed before) all stored PDCP SDUs with consecutively associated COUNT values starting from COUNT = RX_DELIV + 1 (including COUNT positions of both stored SDUs and discarded SDUs) and update RX_DELIV to the COUNT value of the first PDCP SDU not delivered to upper layers and not considered as discarded, with COUNT value > RX_DELIV.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-18 | Clause 5.16.2]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-045` (`TS 38.213` | `Rel-18` | `cl.22.2`)
- **Claim:** If ssb-Index or tci-StateID is provided in RACH-LessHO, the UE may assume PDCCH DM-RS for scheduling initial PUSCH and the indicated SSB or TCI-state DL RS are quasi co-located with respect to average gain and typeA or typeD properties.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.213 Rel-18 | Clause 22.2]
If ssb-Index or tci-StateID is provided in RACH-LessHO, the UE may assume that the DM-RS antenna port associated with the PDCCH receptions for scheduling initial PUSCH transmission and the SS/PBCH block indicated by ssb-Index or the DL RS configured by a TCI state associated with tci-StateID are quasi co-located with respect to average gain and quasi co-location 'typeA' or 'typeD' properties.
Annex A (informative):
Change history
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-046` (`TS 38.321` | `Rel-17` | `cl.6.1.3.4`)
- **Claim:** The Absolute Timing Advance Command MAC CE has a fixed size of 2 octets and a Timing Advance Command field of 12 bits.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.321 Rel-17 | Clause 6.1.3.4]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-047` (`TS 38.321` | `Rel-18` | `cl.6.1.3.16`)
- **Claim:** In Rel-17 TS 38.321 clause 6.1.3.16, Si indexes within ltm-CSI-ReportConfigToAddModList if the L field is set to 1, or csi-ReportConfigToAddModList if L is set to 0; if ltm-CSI-ReportConfigToAddModList is not configured, the R field (set to 0) is present instead of L.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.321 Rel-18 | Clause 6.1.3.16]
The SP CSI reporting on PUCCH Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 16 bits with following fields:
-	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
-	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
-	L: This field indciates whether the MAC CE applies to SP CSI reporting on PUCCH Activation/Deactivation for LTM or not. If ltm-CSI-ReportConfigToAddModList is not configured, R field is present instead (i.e. set to 0);

---

[Chunk 2 | 3GPP TS 38.321 Rel-18 | Clause 6.1.3.16]
-	Si: This field indicates the activation/deactivation status of the Semi-Persistent CSI report configuration within ltm-CSI-ReportConfigToAddModList if L field is set to 1, or csi-ReportConfigToAddModList if L field is set to 0, as specified in TS 38.331 [5]. S0 refers to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the lowest CSI-ReportConfigId or LTM-CSI-ReportConfigId within the list with type set to semiPersistentOnPUCCH, S1 to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the second lowest CSI-ReportConfigId or LTM-CSI-ReportConfigId and so on. If the number of report configurations within the list with type set to semiPersistentOnPUCCH in the indicated BWP is less than i + 1, MAC entity shall ignore the Si field. The Si field is set to 1 to indicate that the corresponding Semi-Persistent CSI report configuration shall be activated. The Si field is set to 0 to indicate that the corresponding Semi-Persistent CSI report configuration i shall be deactivated. If the Semi-Persistent CSI report configuration i is configured with csi-ReportSubConfigToAddModList, the Si field is set to 0 to additionally indicate that all sub-configurations within csi-ReportSubConfigToAddModList shall be deactivated;
-	R: Reserved bit, set to 0.
NOTE:	If a Semi-Persistent CSI report configuration i is configured with csi-ReportSubConfigToAddModList, the corresponding Si field is not set to 1.
Figure 6.1.3.16-1: SP CSI reporting on PUCCH Activation/Deactivation MAC CE
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-048` (`TS 38.322` | `Rel-17` | `cl.5.5`)
- **Claim:** In Rel-18 TS 38.322 clause 5.5, the UE calculates only RLC data volume for MAC buffer status reporting (and if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, considers its estimated size part of RLC data volume), without delay-critical RLC data volume.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.322 Rel-17 | Clause 5.5]
For the purpose of MAC buffer status reporting, the UE shall consider the following as RLC data volume:
-	RLC SDUs and RLC SDU segments that have not yet been included in an RLC data PDU;
-	RLC data PDUs that are pending for initial transmission;
-	RLC data PDUs that are pending for retransmission (RLC AM).
In addition, if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, the UE shall estimate the size of the STATUS PDU that will be transmitted in the next transmission opportunity, and consider this as part of RLC data volume.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-049` (`TS 38.323` | `Rel-17` | `cl.5.11.2`)
- **Claim:** For a PDCP entity configured with pdcp-Duplication, if deactivation of PDCP duplication is indicated for at least one associated RLC entity, the transmitting PDCP entity shall indicate to the deactivated RLC entities to discard all duplicated PDCP Data PDUs.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-17 | Clause 5.11.2]
For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
-	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
-	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
-	if the deactivation of PDCP duplication is indicated for the DRB:
-	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
-	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
-	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-050` (`TS 38.214` | `Rel-18` | `cl.5.1.6.5.1`)
- **Claim:** In RRC_CONNECTED mode, the reduced capability UE is expected to use a single instance of a configured measurement gap to receive all hops of the DL PRS using receiver frequency hopping.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.214 Rel-18 | Clause 5.1.6.5.1]
The reduced capability UE may be configured to measure and report, subject to UE capability, via nr-DL-PRS-RxHoppingRequest the DL RSTD, DL PRS-RSRP, DL PRS-RSRPP, or UE Rx-Tx time difference using receiver frequency hopping for a DL PRS resource, with a requested bandwidth of all hops that may be greater than the maximum reduced capability UE bandwidth. The reduced capability UE performing receiver frequency hopping may report via nr-ReportDL-PRS-MeasBasedOnSingleOrMultiHopRx one measurement associated with one received frequency hop or one measurement based on multiple hops of the DL PRS. The reduced capability UE may report whether the measurement is associated with one received frequency hop or multiple frequency hops of the DL PRS. In RRC_CONNECTED mode, the reduced capability UE is expected to use a single instance of a configured measurement gap to receive all hops of the DL PRS using receiver frequency hopping.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-051` (`TS 38.214` | `Rel-18` | `cl.5.1.6.5.1`)
- **Claim:** Subject to UE capability, a reduced capability UE shall be configured via nr-DL-PRS-RxHoppingRequest to measure and report DL RSTD, DL PRS-RSRP, DL PRS-RSRPP, or UE Rx-Tx time difference using receiver frequency hopping for a DL PRS resource.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.214 Rel-18 | Clause 5.1.6.5.1]
The reduced capability UE may be configured to measure and report, subject to UE capability, via nr-DL-PRS-RxHoppingRequest the DL RSTD, DL PRS-RSRP, DL PRS-RSRPP, or UE Rx-Tx time difference using receiver frequency hopping for a DL PRS resource, with a requested bandwidth of all hops that may be greater than the maximum reduced capability UE bandwidth. The reduced capability UE performing receiver frequency hopping may report via nr-ReportDL-PRS-MeasBasedOnSingleOrMultiHopRx one measurement associated with one received frequency hop or one measurement based on multiple hops of the DL PRS. The reduced capability UE may report whether the measurement is associated with one received frequency hop or multiple frequency hops of the DL PRS. In RRC_CONNECTED mode, the reduced capability UE is expected to use a single instance of a configured measurement gap to receive all hops of the DL PRS using receiver frequency hopping.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-052` (`TS 38.212` | `Rel-17` | `cl.7.3.1.1.1`)
- **Claim:** Per the cited specification passage, in DCI format 0_0 with CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI, the Identifier for DCI formats field is 1 bit and is always set to 0.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.212 Rel-17 | Clause 7.3.1.1.1]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-053` (`TS 38.323` | `Rel-17` | `cl.5.11.2`)
- **Claim:** For a PDCP entity configured with pdcp-Duplication, if deactivation of PDCP duplication is indicated for at least one associated RLC entity, the transmitting PDCP entity shall not indicate to the deactivated RLC entities to discard all duplicated PDCP Data PDUs.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-17 | Clause 5.11.2]
For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
-	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
-	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
-	if the deactivation of PDCP duplication is indicated for the DRB:
-	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
-	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
-	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-054` (`TS 38.322` | `Rel-17` | `cl.5.5`)
- **Claim:** In Rel-17 TS 38.322 clause 5.5, the UE calculates only RLC data volume for MAC buffer status reporting (and if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, considers its estimated size part of RLC data volume), without delay-critical RLC data volume.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.322 Rel-17 | Clause 5.5]
For the purpose of MAC buffer status reporting, the UE shall consider the following as RLC data volume:
-	RLC SDUs and RLC SDU segments that have not yet been included in an RLC data PDU;
-	RLC data PDUs that are pending for initial transmission;
-	RLC data PDUs that are pending for retransmission (RLC AM).
In addition, if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, the UE shall estimate the size of the STATUS PDU that will be transmitted in the next transmission opportunity, and consider this as part of RLC data volume.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-055` (`TS 38.212` | `Rel-17` | `cl.7.3.1.1.1`)
- **Claim:** In DCI format 0_0 with CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI, the Identifier for DCI formats field is 1 byte and is always set to 0.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.212 Rel-17 | Clause 7.3.1.1.1]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-056` (`TS 38.321` | `Rel-18` | `cl.5.18.33`)
- **Claim:** Upon receiving an Enhanced Unified TCI States Activation/Deactivation MAC CE on a Serving Cell, the MAC entity shall indicate the information regarding that MAC CE to lower layers.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.321 Rel-18 | Clause 5.18.33]
The network may activate and deactivate the configured unified TCI states of a Serving Cell or a set of Serving Cells configured in simultaneousU-TCI-UpdateList1, simultaneousU-TCI-UpdateList2, simultaneousU-TCI-UpdateList3 or simultaneousU-TCI-UpdateList4 by sending the Enhanced Unified TCI States Activation/Deactivation MAC CE described in clause 6.1.3.70 and 6.1.3.71. The configured unified TCI states are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
The MAC entity shall:
1>	if the MAC entity receives an Enhanced Unified TCI States Activation/Deactivation MAC CE on a Serving Cell:
2>	indicate to lower layers the information regarding the Enhanced Unified TCI States Activation/Deactivation MAC CE.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-057` (`TS 38.331` | `Rel-18` | `cl.5.10.2.2`)
- **Claim:** A UE configured to receive MBS multicast services in RRC_INACTIVE shall apply the multicast MCCH information acquisition procedure upon receiving GroupPaging in the paging message.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.331 Rel-18 | Clause 5.10.2.2]
If configured to receive MBS multicast services in RRC_INACTIVE, a UE applies the multicast MCCH information acquisition procedure for PTM configuration update and upon selection to a new cell (i.e., different from the cell where the UE was configured to receive multicast in RRC_CONNECTED) providing SIB24 or reselection to a cell providing SIB24 (except in case the UE is aware that the multicast sessions that the UE has joined are not available for RRC_INACTIVE in the new cell) and may apply the multicast MCCH information acquisition procedure upon receiving GroupPaging in the paging message. A UE that is receiving MBS multicast data in RRC_INACTIVE shall apply the multicast MCCH information acquisition procedure upon receiving a notification that the multicast MCCH information has changed.
NOTE:	It is up to UE implementation how to address a possibility of the UE missing a multicast MCCH change notification.
Unless explicitly stated otherwise in the procedural specification, the multicast MCCH information acquisition procedure overwrites any stored multicast MCCH information as specified in 5.10.1.1, i.e. delta configuration is not applicable for multicast MCCH information and the UE discontinues using a field if it is absent in multicast MCCH information.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-058` (`TS 38.322` | `Rel-17` | `cl.5.5`)
- **Claim:** In Rel-17 TS 38.322 clause 5.5, the gNB calculates only RLC data volume for MAC buffer status reporting (and if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, considers its estimated size part of RLC data volume), without delay-critical RLC data volume.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.322 Rel-17 | Clause 5.5]
For the purpose of MAC buffer status reporting, the UE shall consider the following as RLC data volume:
-	RLC SDUs and RLC SDU segments that have not yet been included in an RLC data PDU;
-	RLC data PDUs that are pending for initial transmission;
-	RLC data PDUs that are pending for retransmission (RLC AM).
In addition, if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, the UE shall estimate the size of the STATUS PDU that will be transmitted in the next transmission opportunity, and consider this as part of RLC data volume.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-059` (`TS 38.323` | `Rel-17` | `cl.5.11.2`)
- **Claim:** The transmitting PDCP entity shall indicate to the deactivated RLC entities to discard all duplicated PDCP Data PDUs.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-17 | Clause 5.11.2]
For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
-	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
-	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
-	if the deactivation of PDCP duplication is indicated for the DRB:
-	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
-	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
-	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-060` (`TS 38.322` | `Rel-18` | `cl.5.5`)
- **Claim:** In Rel-17 TS 38.322 clause 5.5, the UE additionally considers delay-critical RLC data volume for MAC delay status reporting and, if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, counts its estimated size toward both MAC buffer status reporting and MAC delay status reporting.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.322 Rel-18 | Clause 5.5]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-061` (`TS 38.321` | `Rel-18` | `cl.5.18.33`)
- **Claim:** Upon receiving an Enhanced Unified TCI States Activation/Deactivation MAC CE on a Serving Cell, the MAC entity must indicate the information regarding that MAC CE to lower layers.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.321 Rel-18 | Clause 5.18.33]
The network may activate and deactivate the configured unified TCI states of a Serving Cell or a set of Serving Cells configured in simultaneousU-TCI-UpdateList1, simultaneousU-TCI-UpdateList2, simultaneousU-TCI-UpdateList3 or simultaneousU-TCI-UpdateList4 by sending the Enhanced Unified TCI States Activation/Deactivation MAC CE described in clause 6.1.3.70 and 6.1.3.71. The configured unified TCI states are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
The MAC entity shall:
1>	if the MAC entity receives an Enhanced Unified TCI States Activation/Deactivation MAC CE on a Serving Cell:
2>	indicate to lower layers the information regarding the Enhanced Unified TCI States Activation/Deactivation MAC CE.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-062` (`TS 38.331` | `Rel-18` | `cl.5.10.2.2`)
- **Claim:** A UE receiving MBS multicast data in RRC_INACTIVE may apply the multicast MCCH information acquisition procedure upon receiving a notification that the multicast MCCH information has changed.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.331 Rel-18 | Clause 5.10.2.2]
If configured to receive MBS multicast services in RRC_INACTIVE, a UE applies the multicast MCCH information acquisition procedure for PTM configuration update and upon selection to a new cell (i.e., different from the cell where the UE was configured to receive multicast in RRC_CONNECTED) providing SIB24 or reselection to a cell providing SIB24 (except in case the UE is aware that the multicast sessions that the UE has joined are not available for RRC_INACTIVE in the new cell) and may apply the multicast MCCH information acquisition procedure upon receiving GroupPaging in the paging message. A UE that is receiving MBS multicast data in RRC_INACTIVE shall apply the multicast MCCH information acquisition procedure upon receiving a notification that the multicast MCCH information has changed.
NOTE:	It is up to UE implementation how to address a possibility of the UE missing a multicast MCCH change notification.
Unless explicitly stated otherwise in the procedural specification, the multicast MCCH information acquisition procedure overwrites any stored multicast MCCH information as specified in 5.10.1.1, i.e. delta configuration is not applicable for multicast MCCH information and the UE discontinues using a field if it is absent in multicast MCCH information.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-063` (`TS 38.323` | `Rel-17` | `cl.5.11.2`)
- **Claim:** The transmitting PDCP entity shall indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-17 | Clause 5.11.2]
For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
-	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
-	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
-	if the deactivation of PDCP duplication is indicated for the DRB:
-	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
-	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
-	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-064` (`TS 38.321` | `Rel-18` | `cl.6.1.3.16`)
- **Claim:** Per the cited specification passage, in Rel-18 TS 38.321 clause 6.1.3.16, Si indexes within ltm-CSI-ReportConfigToAddModList if the L field is set to 1, or csi-ReportConfigToAddModList if L is set to 0; if ltm-CSI-ReportConfigToAddModList is not configured, the R field (set to 0) is present instead of L.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.321 Rel-18 | Clause 6.1.3.16]
The SP CSI reporting on PUCCH Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 16 bits with following fields:
-	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
-	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
-	L: This field indciates whether the MAC CE applies to SP CSI reporting on PUCCH Activation/Deactivation for LTM or not. If ltm-CSI-ReportConfigToAddModList is not configured, R field is present instead (i.e. set to 0);

---

[Chunk 2 | 3GPP TS 38.321 Rel-18 | Clause 6.1.3.16]
-	Si: This field indicates the activation/deactivation status of the Semi-Persistent CSI report configuration within ltm-CSI-ReportConfigToAddModList if L field is set to 1, or csi-ReportConfigToAddModList if L field is set to 0, as specified in TS 38.331 [5]. S0 refers to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the lowest CSI-ReportConfigId or LTM-CSI-ReportConfigId within the list with type set to semiPersistentOnPUCCH, S1 to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the second lowest CSI-ReportConfigId or LTM-CSI-ReportConfigId and so on. If the number of report configurations within the list with type set to semiPersistentOnPUCCH in the indicated BWP is less than i + 1, MAC entity shall ignore the Si field. The Si field is set to 1 to indicate that the corresponding Semi-Persistent CSI report configuration shall be activated. The Si field is set to 0 to indicate that the corresponding Semi-Persistent CSI report configuration i shall be deactivated. If the Semi-Persistent CSI report configuration i is configured with csi-ReportSubConfigToAddModList, the Si field is set to 0 to additionally indicate that all sub-configurations within csi-ReportSubConfigToAddModList shall be deactivated;
-	R: Reserved bit, set to 0.
NOTE:	If a Semi-Persistent CSI report configuration i is configured with csi-ReportSubConfigToAddModList, the corresponding Si field is not set to 1.
Figure 6.1.3.16-1: SP CSI reporting on PUCCH Activation/Deactivation MAC CE
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-065` (`TS 38.322` | `Rel-18` | `cl.5.5`)
- **Claim:** In Rel-18 TS 38.322 clause 5.5, the gNB additionally considers delay-critical RLC data volume for MAC delay status reporting and, if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, counts its estimated size toward both MAC buffer status reporting and MAC delay status reporting.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.322 Rel-18 | Clause 5.5]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-066` (`TS 38.321` | `Rel-17` | `cl.6.1.3.16`)
- **Claim:** In Rel-17 TS 38.321 clause 6.1.3.16, the Si field indicates activation/deactivation within csi-ReportConfigToAddModList and no L field is defined.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.321 Rel-17 | Clause 6.1.3.16]
The SP CSI reporting on PUCCH Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 16 bits with following fields:
-	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
-	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
-	Si: This field indicates the activation/deactivation status of the Semi-Persistent CSI report configuration within csi-ReportConfigToAddModList, as specified in TS 38.331 [5]. S0 refers to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the lowest CSI-ReportConfigId within the list with type set to semiPersistentOnPUCCH, S1 to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the second lowest CSI-ReportConfigId and so on. If the number of report configurations within the list with type set to semiPersistentOnPUCCH in the indicated BWP is less than i + 1, MAC entity shall ignore the Si field. The Si field is set to 1 to indicate that the corresponding Semi-Persistent CSI report configuration shall be activated. The Si field is set to 0 to indicate that the corresponding Semi-Persistent CSI report configuration i shall be deactivated;
-	R: Reserved bit, set to 0.
Figure 6.1.3.16-1: SP CSI reporting on PUCCH Activation/Deactivation MAC CE
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-067` (`TS 38.323` | `Rel-18` | `cl.5.16.2`)
- **Claim:** Upon receiving a PDCP SN gap report, if RX_DELIV < largest discarded COUNT, then: if t-Reordering is running and RX_DELIV >= RX_REORD, the receiving PDCP entity shall stop and reset t-Reordering; and if t-Reordering is not running (including when stopped by the preceding action) and RX_DELIV < RX_NEXT, it shall update RX_REORD to RX_NEXT and start t-Reordering.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-18 | Clause 5.16.2]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-068` (`TS 38.323` | `Rel-18` | `cl.5.16.2`)
- **Claim:** Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT and RX_DELIV equals any discarded COUNT, the receiving PDCP entity must deliver in ascending COUNT order (after performing header decompression, if not decompressed before) all stored PDCP SDUs with consecutively associated COUNT values starting from COUNT = RX_DELIV + 1 (including COUNT positions of both stored SDUs and discarded SDUs) and update RX_DELIV to the COUNT value of the first PDCP SDU not delivered to upper layers and not considered as discarded, with COUNT value > RX_DELIV.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-18 | Clause 5.16.2]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-069` (`TS 38.212` | `Rel-17` | `cl.7.3.1.1.1`)
- **Claim:** In DCI format 0_0 with CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI, the Identifier for DCI formats field is 3 bits and is always set to 0.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.212 Rel-17 | Clause 7.3.1.1.1]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-070` (`TS 38.331` | `Rel-18` | `cl.5.10.2.2`)
- **Claim:** A UE receiving MBS multicast data in RRC_INACTIVE shall apply the multicast MCCH information acquisition procedure upon receiving a notification that the multicast MCCH information has changed.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.331 Rel-18 | Clause 5.10.2.2]
If configured to receive MBS multicast services in RRC_INACTIVE, a UE applies the multicast MCCH information acquisition procedure for PTM configuration update and upon selection to a new cell (i.e., different from the cell where the UE was configured to receive multicast in RRC_CONNECTED) providing SIB24 or reselection to a cell providing SIB24 (except in case the UE is aware that the multicast sessions that the UE has joined are not available for RRC_INACTIVE in the new cell) and may apply the multicast MCCH information acquisition procedure upon receiving GroupPaging in the paging message. A UE that is receiving MBS multicast data in RRC_INACTIVE shall apply the multicast MCCH information acquisition procedure upon receiving a notification that the multicast MCCH information has changed.
NOTE:	It is up to UE implementation how to address a possibility of the UE missing a multicast MCCH change notification.
Unless explicitly stated otherwise in the procedural specification, the multicast MCCH information acquisition procedure overwrites any stored multicast MCCH information as specified in 5.10.1.1, i.e. delta configuration is not applicable for multicast MCCH information and the UE discontinues using a field if it is absent in multicast MCCH information.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-071` (`TS 38.323` | `Rel-17` | `cl.5.11.2`)
- **Claim:** For a PDCP entity configured with pdcp-Duplication, if successful delivery of a PDCP Data PDU is confirmed by one associated AM RLC entity, the transmitting PDCP entity may indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-17 | Clause 5.11.2]
For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
-	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
-	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
-	if the deactivation of PDCP duplication is indicated for the DRB:
-	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
-	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
-	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-072` (`TS 38.214` | `Rel-18` | `cl.5.1.6.5.1`)
- **Claim:** Per the cited specification passage, in RRC_CONNECTED mode, the reduced capability UE is expected to use a single instance of a configured measurement gap to receive all hops of the DL PRS using receiver frequency hopping.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.214 Rel-18 | Clause 5.1.6.5.1]
The reduced capability UE may be configured to measure and report, subject to UE capability, via nr-DL-PRS-RxHoppingRequest the DL RSTD, DL PRS-RSRP, DL PRS-RSRPP, or UE Rx-Tx time difference using receiver frequency hopping for a DL PRS resource, with a requested bandwidth of all hops that may be greater than the maximum reduced capability UE bandwidth. The reduced capability UE performing receiver frequency hopping may report via nr-ReportDL-PRS-MeasBasedOnSingleOrMultiHopRx one measurement associated with one received frequency hop or one measurement based on multiple hops of the DL PRS. The reduced capability UE may report whether the measurement is associated with one received frequency hop or multiple frequency hops of the DL PRS. In RRC_CONNECTED mode, the reduced capability UE is expected to use a single instance of a configured measurement gap to receive all hops of the DL PRS using receiver frequency hopping.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-073` (`TS 38.323` | `Rel-17` | `cl.5.11.2`)
- **Claim:** For a PDCP entity configured with pdcp-Duplication, if deactivation of PDCP duplication is indicated for the DRB, the transmitting PDCP entity shall indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-17 | Clause 5.11.2]
For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
-	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
-	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
-	if the deactivation of PDCP duplication is indicated for the DRB:
-	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
-	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
-	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-074` (`TS 38.323` | `Rel-17` | `cl.5.11.2`)
- **Claim:** For a PDCP entity configured with pdcp-Duplication, if successful delivery of a PDCP Data PDU is confirmed by one associated AM RLC entity, the transmitting PDCP entity shall indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-17 | Clause 5.11.2]
For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
-	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
-	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
-	if the deactivation of PDCP duplication is indicated for the DRB:
-	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
-	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
-	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-075` (`TS 38.212` | `Rel-17` | `cl.7.3.1.1.1`)
- **Claim:** In DCI format 0_0 with CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI, the Identifier for DCI formats field is 1 bit and is always set to 0.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.212 Rel-17 | Clause 7.3.1.1.1]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-076` (`TS 38.321` | `Rel-17` | `cl.6.1.3.16`)
- **Claim:** Per the cited specification passage, in Rel-17 TS 38.321 clause 6.1.3.16, the Si field indicates activation/deactivation within csi-ReportConfigToAddModList and no L field is defined.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.321 Rel-17 | Clause 6.1.3.16]
The SP CSI reporting on PUCCH Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 16 bits with following fields:
-	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
-	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
-	Si: This field indicates the activation/deactivation status of the Semi-Persistent CSI report configuration within csi-ReportConfigToAddModList, as specified in TS 38.331 [5]. S0 refers to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the lowest CSI-ReportConfigId within the list with type set to semiPersistentOnPUCCH, S1 to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the second lowest CSI-ReportConfigId and so on. If the number of report configurations within the list with type set to semiPersistentOnPUCCH in the indicated BWP is less than i + 1, MAC entity shall ignore the Si field. The Si field is set to 1 to indicate that the corresponding Semi-Persistent CSI report configuration shall be activated. The Si field is set to 0 to indicate that the corresponding Semi-Persistent CSI report configuration i shall be deactivated;
-	R: Reserved bit, set to 0.
Figure 6.1.3.16-1: SP CSI reporting on PUCCH Activation/Deactivation MAC CE
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-077` (`TS 38.331` | `Rel-18` | `cl.5.10.2.2`)
- **Claim:** A UE configured to receive MBS multicast services in RRC_INACTIVE may apply the multicast MCCH information acquisition procedure upon receiving GroupPaging in the paging message.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.331 Rel-18 | Clause 5.10.2.2]
If configured to receive MBS multicast services in RRC_INACTIVE, a UE applies the multicast MCCH information acquisition procedure for PTM configuration update and upon selection to a new cell (i.e., different from the cell where the UE was configured to receive multicast in RRC_CONNECTED) providing SIB24 or reselection to a cell providing SIB24 (except in case the UE is aware that the multicast sessions that the UE has joined are not available for RRC_INACTIVE in the new cell) and may apply the multicast MCCH information acquisition procedure upon receiving GroupPaging in the paging message. A UE that is receiving MBS multicast data in RRC_INACTIVE shall apply the multicast MCCH information acquisition procedure upon receiving a notification that the multicast MCCH information has changed.
NOTE:	It is up to UE implementation how to address a possibility of the UE missing a multicast MCCH change notification.
Unless explicitly stated otherwise in the procedural specification, the multicast MCCH information acquisition procedure overwrites any stored multicast MCCH information as specified in 5.10.1.1, i.e. delta configuration is not applicable for multicast MCCH information and the UE discontinues using a field if it is absent in multicast MCCH information.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-078` (`TS 38.323` | `Rel-18` | `cl.5.16.2`)
- **Claim:** Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT and RX_NEXT <= last discarded COUNT, the receiving PDCP entity may update RX_NEXT to the largest discarded COUNT + 1.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-18 | Clause 5.16.2]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-079` (`TS 38.331` | `Rel-18` | `cl.5.10.2.2`)
- **Claim:** Unless explicitly stated otherwise in the procedural specification, delta configuration is not applicable for multicast MCCH information because stored multicast MCCH information is overwritten and the gNB discontinues using a field if it is absent.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.331 Rel-18 | Clause 5.10.2.2]
If configured to receive MBS multicast services in RRC_INACTIVE, a UE applies the multicast MCCH information acquisition procedure for PTM configuration update and upon selection to a new cell (i.e., different from the cell where the UE was configured to receive multicast in RRC_CONNECTED) providing SIB24 or reselection to a cell providing SIB24 (except in case the UE is aware that the multicast sessions that the UE has joined are not available for RRC_INACTIVE in the new cell) and may apply the multicast MCCH information acquisition procedure upon receiving GroupPaging in the paging message. A UE that is receiving MBS multicast data in RRC_INACTIVE shall apply the multicast MCCH information acquisition procedure upon receiving a notification that the multicast MCCH information has changed.
NOTE:	It is up to UE implementation how to address a possibility of the UE missing a multicast MCCH change notification.
Unless explicitly stated otherwise in the procedural specification, the multicast MCCH information acquisition procedure overwrites any stored multicast MCCH information as specified in 5.10.1.1, i.e. delta configuration is not applicable for multicast MCCH information and the UE discontinues using a field if it is absent in multicast MCCH information.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-080` (`TS 38.321` | `Rel-18` | `cl.5.18.33`)
- **Claim:** The configured unified TCI states are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.321 Rel-18 | Clause 5.18.33]
The network may activate and deactivate the configured unified TCI states of a Serving Cell or a set of Serving Cells configured in simultaneousU-TCI-UpdateList1, simultaneousU-TCI-UpdateList2, simultaneousU-TCI-UpdateList3 or simultaneousU-TCI-UpdateList4 by sending the Enhanced Unified TCI States Activation/Deactivation MAC CE described in clause 6.1.3.70 and 6.1.3.71. The configured unified TCI states are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
The MAC entity shall:
1>	if the MAC entity receives an Enhanced Unified TCI States Activation/Deactivation MAC CE on a Serving Cell:
2>	indicate to lower layers the information regarding the Enhanced Unified TCI States Activation/Deactivation MAC CE.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-081` (`TS 38.323` | `Rel-18` | `cl.5.16.2`)
- **Claim:** Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT and RX_NEXT <= last discarded COUNT, the receiving PDCP entity shall update RX_NEXT to the largest discarded COUNT + 1.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-18 | Clause 5.16.2]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-082` (`TS 38.322` | `Rel-17` | `cl.5.5`)
- **Claim:** Per the cited specification passage, in Rel-17 TS 38.322 clause 5.5, the UE calculates only RLC data volume for MAC buffer status reporting (and if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, considers its estimated size part of RLC data volume), without delay-critical RLC data volume.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.322 Rel-17 | Clause 5.5]
For the purpose of MAC buffer status reporting, the UE shall consider the following as RLC data volume:
-	RLC SDUs and RLC SDU segments that have not yet been included in an RLC data PDU;
-	RLC data PDUs that are pending for initial transmission;
-	RLC data PDUs that are pending for retransmission (RLC AM).
In addition, if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, the UE shall estimate the size of the STATUS PDU that will be transmitted in the next transmission opportunity, and consider this as part of RLC data volume.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-083` (`TS 38.321` | `Rel-18` | `cl.5.18.33`)
- **Claim:** The network shall activate and deactivate configured unified TCI states of a Serving Cell or simultaneousU-TCI-UpdateList set by sending the Enhanced Unified TCI States Activation/Deactivation MAC CE.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.321 Rel-18 | Clause 5.18.33]
The network may activate and deactivate the configured unified TCI states of a Serving Cell or a set of Serving Cells configured in simultaneousU-TCI-UpdateList1, simultaneousU-TCI-UpdateList2, simultaneousU-TCI-UpdateList3 or simultaneousU-TCI-UpdateList4 by sending the Enhanced Unified TCI States Activation/Deactivation MAC CE described in clause 6.1.3.70 and 6.1.3.71. The configured unified TCI states are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
The MAC entity shall:
1>	if the MAC entity receives an Enhanced Unified TCI States Activation/Deactivation MAC CE on a Serving Cell:
2>	indicate to lower layers the information regarding the Enhanced Unified TCI States Activation/Deactivation MAC CE.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-084` (`TS 38.323` | `Rel-18` | `cl.5.16.2`)
- **Claim:** Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT and RX_DELIV equals any discarded COUNT, the receiving PDCP entity may deliver in ascending COUNT order (after performing header decompression, if not decompressed before) all stored PDCP SDUs with consecutively associated COUNT values starting from COUNT = RX_DELIV + 1 (including COUNT positions of both stored SDUs and discarded SDUs) and update RX_DELIV to the COUNT value of the first PDCP SDU not delivered to upper layers and not considered as discarded, with COUNT value > RX_DELIV.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-18 | Clause 5.16.2]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-085` (`TS 38.323` | `Rel-18` | `cl.5.16.2`)
- **Claim:** Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT and RX_NEXT <= last discarded COUNT, the receiving PDCP entity shall not update RX_NEXT to the largest discarded COUNT + 1.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-18 | Clause 5.16.2]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-086` (`TS 38.321` | `Rel-18` | `cl.6.1.3.16`)
- **Claim:** In Rel-18 TS 38.321 clause 6.1.3.16, Si indexes within ltm-CSI-ReportConfigToAddModList if the L field is set to 1, or csi-ReportConfigToAddModList if L is set to 0; if ltm-CSI-ReportConfigToAddModList is not configured, the R field (set to 0) is present instead of L.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.321 Rel-18 | Clause 6.1.3.16]
The SP CSI reporting on PUCCH Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 16 bits with following fields:
-	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
-	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
-	L: This field indciates whether the MAC CE applies to SP CSI reporting on PUCCH Activation/Deactivation for LTM or not. If ltm-CSI-ReportConfigToAddModList is not configured, R field is present instead (i.e. set to 0);

---

[Chunk 2 | 3GPP TS 38.321 Rel-18 | Clause 6.1.3.16]
-	Si: This field indicates the activation/deactivation status of the Semi-Persistent CSI report configuration within ltm-CSI-ReportConfigToAddModList if L field is set to 1, or csi-ReportConfigToAddModList if L field is set to 0, as specified in TS 38.331 [5]. S0 refers to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the lowest CSI-ReportConfigId or LTM-CSI-ReportConfigId within the list with type set to semiPersistentOnPUCCH, S1 to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the second lowest CSI-ReportConfigId or LTM-CSI-ReportConfigId and so on. If the number of report configurations within the list with type set to semiPersistentOnPUCCH in the indicated BWP is less than i + 1, MAC entity shall ignore the Si field. The Si field is set to 1 to indicate that the corresponding Semi-Persistent CSI report configuration shall be activated. The Si field is set to 0 to indicate that the corresponding Semi-Persistent CSI report configuration i shall be deactivated. If the Semi-Persistent CSI report configuration i is configured with csi-ReportSubConfigToAddModList, the Si field is set to 0 to additionally indicate that all sub-configurations within csi-ReportSubConfigToAddModList shall be deactivated;
-	R: Reserved bit, set to 0.
NOTE:	If a Semi-Persistent CSI report configuration i is configured with csi-ReportSubConfigToAddModList, the corresponding Si field is not set to 1.
Figure 6.1.3.16-1: SP CSI reporting on PUCCH Activation/Deactivation MAC CE
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-087` (`TS 38.323` | `Rel-17` | `cl.5.11.2`)
- **Claim:** For a PDCP entity configured with pdcp-Duplication, if successful delivery of a PDCP Data PDU is confirmed by one associated AM RLC entity, the transmitting PDCP entity shall not indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-17 | Clause 5.11.2]
For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
-	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
-	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
-	if the deactivation of PDCP duplication is indicated for the DRB:
-	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
-	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
-	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-088` (`TS 38.323` | `Rel-18` | `cl.5.16.2`)
- **Claim:** Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT, then: if t-Reordering is running and RX_DELIV >= RX_REORD, the receiving PDCP entity must stop and reset t-Reordering; and if t-Reordering is not running (including when stopped by the preceding action) and RX_DELIV < RX_NEXT, it shall update RX_REORD to RX_NEXT and start t-Reordering.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-18 | Clause 5.16.2]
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
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-089` (`TS 38.321` | `Rel-18` | `cl.5.18.33`)
- **Claim:** The network may activate and deactivate configured unified TCI states of a Serving Cell or simultaneousU-TCI-UpdateList set by sending the Enhanced Unified TCI States Activation/Deactivation MAC CE.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.321 Rel-18 | Clause 5.18.33]
The network may activate and deactivate the configured unified TCI states of a Serving Cell or a set of Serving Cells configured in simultaneousU-TCI-UpdateList1, simultaneousU-TCI-UpdateList2, simultaneousU-TCI-UpdateList3 or simultaneousU-TCI-UpdateList4 by sending the Enhanced Unified TCI States Activation/Deactivation MAC CE described in clause 6.1.3.70 and 6.1.3.71. The configured unified TCI states are initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
The MAC entity shall:
1>	if the MAC entity receives an Enhanced Unified TCI States Activation/Deactivation MAC CE on a Serving Cell:
2>	indicate to lower layers the information regarding the Enhanced Unified TCI States Activation/Deactivation MAC CE.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-090` (`TS 38.331` | `Rel-18` | `cl.5.10.2.2`)
- **Claim:** Per the cited specification passage, unless explicitly stated otherwise in the procedural specification, delta configuration is not applicable for multicast MCCH information because stored multicast MCCH information is overwritten and the UE discontinues using a field if it is absent.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.331 Rel-18 | Clause 5.10.2.2]
If configured to receive MBS multicast services in RRC_INACTIVE, a UE applies the multicast MCCH information acquisition procedure for PTM configuration update and upon selection to a new cell (i.e., different from the cell where the UE was configured to receive multicast in RRC_CONNECTED) providing SIB24 or reselection to a cell providing SIB24 (except in case the UE is aware that the multicast sessions that the UE has joined are not available for RRC_INACTIVE in the new cell) and may apply the multicast MCCH information acquisition procedure upon receiving GroupPaging in the paging message. A UE that is receiving MBS multicast data in RRC_INACTIVE shall apply the multicast MCCH information acquisition procedure upon receiving a notification that the multicast MCCH information has changed.
NOTE:	It is up to UE implementation how to address a possibility of the UE missing a multicast MCCH change notification.
Unless explicitly stated otherwise in the procedural specification, the multicast MCCH information acquisition procedure overwrites any stored multicast MCCH information as specified in 5.10.1.1, i.e. delta configuration is not applicable for multicast MCCH information and the UE discontinues using a field if it is absent in multicast MCCH information.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-091` (`TS 38.321` | `Rel-18` | `cl.6.1.3.75`)
- **Claim:** Per the cited specification passage, if Timing Advance Command is set to FFF, no valid timing adjustment is available for the PTAG of the LTM target cell; otherwise, it provides the TA index and allows skipping the Random Access procedure for that LTM cell switch.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.321 Rel-18 | Clause 6.1.3.75]
The LTM Cell Switch Command MAC CE is identified by MAC subheader with eLCID as specified in Table 6.2.1-1b. It has a variable size with following fields (Figure 6.1.3.75-1):
-	R: Reserved bit, set to 0;
-	Target Configuration ID: This field indicates the index of candidate target configuration to apply for LTM cell switch, corresponding to ltm-CandidateId minus 1 as specified in TS 38.331 [5]. The length of the field is 3 bits;
-	Timing Advance Command: This field indicates whether the TA is valid for the LTM target cell (i.e. the SpCell corresponding to the target configuration indicated by Target Configuration ID field). If the value of this field is set to FFF, this field indicates that no valid timing adjustment is available for the PTAG of the LTM target cell; otherwise, this field indicates the index value TA used to control the amount of timing adjustment that the MAC entity has to apply in TS 38.213 [6], and that the UE can skip the Random Access procedure for this LTM cell switch. If tag-Id-ptr is configured for the TCI state indicated by the UL TCI state ID field, if present, or by the TCI state ID field otherwise, in the LTM target cell and tag-Id-ptr is set to value n1, this field indicates the TA for the TAG indicated by the tag2-Id of the LTM target cell; otherwise, this field indicates the TA for the TAG indicated by the tag-id of the LTM target cell. The length of the field is 12 bits;
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 

### `BLIND-092` (`TS 38.323` | `Rel-17` | `cl.5.11.2`)
- **Claim:** For a PDCP entity configured with pdcp-Duplication, if deactivation of PDCP duplication is indicated for the DRB, the transmitting PDCP entity must indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs.
- **Verbatim Evidence:**
```text
[Chunk 1 | 3GPP TS 38.323 Rel-17 | Clause 5.11.2]
For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
-	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
-	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
-	if the deactivation of PDCP duplication is indicated for the DRB:
-	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
-	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
-	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
```
- `strict_fidelity`: `[ ]` | `ordinary_entailment`: `[ ]` | `confidence (1-5)`: `[ ]` | `notes`: 
