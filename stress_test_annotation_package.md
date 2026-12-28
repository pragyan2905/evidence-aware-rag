# Controlled Stress-Test Manual Review Package (`170` Cases, `draft_unverified`)

> **Review Rule:** All items below are **`draft_unverified`**. Zero verifier predictions are included. Verify whether each mutation preserves `entailed` equivalence, represents `partially_supported` weakening/omission, or constitutes `contradicted` / `not_stated` error relative to the exact verbatim parent passage.

---

## `ST_Q001_Q-001_C1_ORIG` (`none` | `dev` | parent `Q-001` / `Q-001_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.323_cl4.3.1` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-17` / `cl.4.3.1`
- **Claim Text:** The PDCP layer provides its services to the RRC or SDAP layers.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-001` (`TS 38.323`, `Rel-17`, `cl.4.3.1`):
    ```text
    The PDCP layer provides its services to the RRC or SDAP layers. The following services are provided by PDCP to upper layers:
    -	transfer of user plane data;
    -	transfer of control plane data;
    -	header compression;
    -	uplink data compression;
    -	ciphering;
    -	integrity protection.
    The maximum supported size of a PDCP SDU is 9000 bytes. The maximum supported size of a PDCP Control PDU is 9000 bytes.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q001_Q-001_C2_ORIG` (`none` | `dev` | parent `Q-001` / `Q-001_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.323_cl4.3.1` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-17` / `cl.4.3.1`
- **Claim Text:** The maximum supported size of a PDCP SDU is 9000 bytes.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-001` (`TS 38.323`, `Rel-17`, `cl.4.3.1`):
    ```text
    The PDCP layer provides its services to the RRC or SDAP layers. The following services are provided by PDCP to upper layers:
    -	transfer of user plane data;
    -	transfer of control plane data;
    -	header compression;
    -	uplink data compression;
    -	ciphering;
    -	integrity protection.
    The maximum supported size of a PDCP SDU is 9000 bytes. The maximum supported size of a PDCP Control PDU is 9000 bytes.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q001_Q-001_C2_CONV_BITS` (`equivalent_conversion` | `dev` | parent `Q-001` / `Q-001_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.323_cl4.3.1` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-17` / `cl.4.3.1`
- **Claim Text:** The maximum supported size of a PDCP SDU is 72000 bits.
- **Notes:** Equivalent unit conversion: 9000 bytes -> 72000 bits.
- **Verbatim Evidence:**
  - `EV-001` (`TS 38.323`, `Rel-17`, `cl.4.3.1`):
    ```text
    The PDCP layer provides its services to the RRC or SDAP layers. The following services are provided by PDCP to upper layers:
    -	transfer of user plane data;
    -	transfer of control plane data;
    -	header compression;
    -	uplink data compression;
    -	ciphering;
    -	integrity protection.
    The maximum supported size of a PDCP SDU is 9000 bytes. The maximum supported size of a PDCP Control PDU is 9000 bytes.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q001_Q-001_C2_NUM` (`numeric_mismatch` | `dev` | parent `Q-001` / `Q-001_C2`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.323_cl4.3.1` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-17` / `cl.4.3.1`
- **Claim Text:** The maximum supported size of a PDCP SDU is 9002 bytes.
- **Notes:** Near-miss numeric mutation: 9000 -> 9002.
- **Verbatim Evidence:**
  - `EV-001` (`TS 38.323`, `Rel-17`, `cl.4.3.1`):
    ```text
    The PDCP layer provides its services to the RRC or SDAP layers. The following services are provided by PDCP to upper layers:
    -	transfer of user plane data;
    -	transfer of control plane data;
    -	header compression;
    -	uplink data compression;
    -	ciphering;
    -	integrity protection.
    The maximum supported size of a PDCP SDU is 9000 bytes. The maximum supported size of a PDCP Control PDU is 9000 bytes.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q001_Q-001_C2_UNIT` (`unit_mismatch` | `dev` | parent `Q-001` / `Q-001_C2`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.323_cl4.3.1` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-17` / `cl.4.3.1`
- **Claim Text:** The maximum supported size of a PDCP SDU is 9000 bits.
- **Notes:** Unit mismatch mutation: bytes -> bits (value kept at 9000).
- **Verbatim Evidence:**
  - `EV-001` (`TS 38.323`, `Rel-17`, `cl.4.3.1`):
    ```text
    The PDCP layer provides its services to the RRC or SDAP layers. The following services are provided by PDCP to upper layers:
    -	transfer of user plane data;
    -	transfer of control plane data;
    -	header compression;
    -	uplink data compression;
    -	ciphering;
    -	integrity protection.
    The maximum supported size of a PDCP SDU is 9000 bytes. The maximum supported size of a PDCP Control PDU is 9000 bytes.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q001_Q-001_C2_BND_MIN` (`range_boundary_mismatch` | `dev` | parent `Q-001` / `Q-001_C2`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.323_cl4.3.1` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-17` / `cl.4.3.1`
- **Claim Text:** The minimum supported size of a PDCP SDU is 9000 bytes.
- **Notes:** Extremum boundary flipped: 'maximum' -> 'minimum'.
- **Verbatim Evidence:**
  - `EV-001` (`TS 38.323`, `Rel-17`, `cl.4.3.1`):
    ```text
    The PDCP layer provides its services to the RRC or SDAP layers. The following services are provided by PDCP to upper layers:
    -	transfer of user plane data;
    -	transfer of control plane data;
    -	header compression;
    -	uplink data compression;
    -	ciphering;
    -	integrity protection.
    The maximum supported size of a PDCP SDU is 9000 bytes. The maximum supported size of a PDCP Control PDU is 9000 bytes.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q001_Q-001_C2_PARA_DESC` (`paraphrase` | `dev` | parent `Q-001` / `Q-001_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.323_cl4.3.1` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-17` / `cl.4.3.1`
- **Claim Text:** The upper-limit supported size of a PDCP SDU is 9000 bytes.
- **Notes:** Valid descriptive paraphrase baseline.
- **Verbatim Evidence:**
  - `EV-001` (`TS 38.323`, `Rel-17`, `cl.4.3.1`):
    ```text
    The PDCP layer provides its services to the RRC or SDAP layers. The following services are provided by PDCP to upper layers:
    -	transfer of user plane data;
    -	transfer of control plane data;
    -	header compression;
    -	uplink data compression;
    -	ciphering;
    -	integrity protection.
    The maximum supported size of a PDCP SDU is 9000 bytes. The maximum supported size of a PDCP Control PDU is 9000 bytes.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q002_Q-002_C1_ORIG` (`none` | `dev` | parent `Q-002` / `Q-002_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.331_cl5.5.2.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.5.2.3`
- **Claim Text:** For each measId included in the received measIdToAddModList, a RedCap UE with 1 Rx branch shall start timer T321 with a value of 6 seconds when the associated reportType is reportCGI, the measObject concerns NR FR2, and useAutonomousGaps is included in the associated reportConfig.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-002A` (`TS 38.331`, `Rel-17`, `cl.5.5.2.3`):
    ```text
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
    ```
  - `EV-002B` (`TS 38.331`, `Rel-17`, `cl.5.5.2.3`):
    ```text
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q002_Q-002_C1_PARA_MOD` (`paraphrase` | `dev` | parent `Q-002` / `Q-002_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.331_cl5.5.2.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.5.2.3`
- **Claim Text:** For each measId included in the received measIdToAddModList, a RedCap UE with 1 Rx branch must start timer T321 with a value of 6 seconds when the associated reportType is reportCGI, the measObject concerns NR FR2, and useAutonomousGaps is included in the associated reportConfig.
- **Notes:** Valid normative paraphrase: 'shall' -> 'must'.
- **Verbatim Evidence:**
  - `EV-002A` (`TS 38.331`, `Rel-17`, `cl.5.5.2.3`):
    ```text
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
    ```
  - `EV-002B` (`TS 38.331`, `Rel-17`, `cl.5.5.2.3`):
    ```text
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q002_Q-002_C1_CONV_MS` (`equivalent_conversion` | `dev` | parent `Q-002` / `Q-002_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.331_cl5.5.2.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.5.2.3`
- **Claim Text:** For each measId included in the received measIdToAddModList, a RedCap UE with 1 Rx branch shall start timer T321 with a value of 6000 ms when the associated reportType is reportCGI, the measObject concerns NR FR2, and useAutonomousGaps is included in the associated reportConfig.
- **Notes:** Equivalent unit conversion: 6 seconds -> 6000 ms.
- **Verbatim Evidence:**
  - `EV-002A` (`TS 38.331`, `Rel-17`, `cl.5.5.2.3`):
    ```text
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
    ```
  - `EV-002B` (`TS 38.331`, `Rel-17`, `cl.5.5.2.3`):
    ```text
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q002_Q-002_C1_MOD_WEAK` (`modality_weakening` | `dev` | parent `Q-002` / `Q-002_C1`)
- **Draft Label:** `partially_supported` | **Source Group:** `ts38.331_cl5.5.2.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.5.2.3`
- **Claim Text:** For each measId included in the received measIdToAddModList, a RedCap UE with 1 Rx branch may start timer T321 with a value of 6 seconds when the associated reportType is reportCGI, the measObject concerns NR FR2, and useAutonomousGaps is included in the associated reportConfig.
- **Notes:** Modality weakened from mandatory 'shall' to optional 'may' (specificity loss).
- **Verbatim Evidence:**
  - `EV-002A` (`TS 38.331`, `Rel-17`, `cl.5.5.2.3`):
    ```text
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
    ```
  - `EV-002B` (`TS 38.331`, `Rel-17`, `cl.5.5.2.3`):
    ```text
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q002_Q-002_C1_NEG` (`negation_mismatch` | `dev` | parent `Q-002` / `Q-002_C1`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.331_cl5.5.2.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.5.2.3`
- **Claim Text:** For each measId included in the received measIdToAddModList, a RedCap UE with 1 Rx branch shall not start timer T321 with a value of 6 seconds when the associated reportType is reportCGI, the measObject concerns NR FR2, and useAutonomousGaps is included in the associated reportConfig.
- **Notes:** Polarity reversal via 'shall' -> 'shall not'.
- **Verbatim Evidence:**
  - `EV-002A` (`TS 38.331`, `Rel-17`, `cl.5.5.2.3`):
    ```text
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
    ```
  - `EV-002B` (`TS 38.331`, `Rel-17`, `cl.5.5.2.3`):
    ```text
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q002_Q-002_C1_NUM` (`numeric_mismatch` | `dev` | parent `Q-002` / `Q-002_C1`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.331_cl5.5.2.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.5.2.3`
- **Claim Text:** For each measId included in the received measIdToAddModList, a RedCap UE with 1 Rx branch shall start timer T321 with a value of 8 seconds when the associated reportType is reportCGI, the measObject concerns NR FR2, and useAutonomousGaps is included in the associated reportConfig.
- **Notes:** Near-miss numeric mutation: 6 -> 8.
- **Verbatim Evidence:**
  - `EV-002A` (`TS 38.331`, `Rel-17`, `cl.5.5.2.3`):
    ```text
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
    ```
  - `EV-002B` (`TS 38.331`, `Rel-17`, `cl.5.5.2.3`):
    ```text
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q002_Q-002_C1_ENT` (`entity_mismatch` | `dev` | parent `Q-002` / `Q-002_C1`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.331_cl5.5.2.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.5.2.3`
- **Claim Text:** For each measId included in the received measIdToAddModList, a gNB shall start timer T321 with a value of 6 seconds when the associated reportType is reportCGI, the measObject concerns NR FR2, and useAutonomousGaps is included in the associated reportConfig.
- **Notes:** Protocol entity substitution: UE -> gNB.
- **Verbatim Evidence:**
  - `EV-002A` (`TS 38.331`, `Rel-17`, `cl.5.5.2.3`):
    ```text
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
    ```
  - `EV-002B` (`TS 38.331`, `Rel-17`, `cl.5.5.2.3`):
    ```text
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q002_Q-002_C1_UNIT` (`unit_mismatch` | `dev` | parent `Q-002` / `Q-002_C1`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.331_cl5.5.2.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.5.2.3`
- **Claim Text:** For each measId included in the received measIdToAddModList, a RedCap UE with 1 Rx branch shall start timer T321 with a value of 6 milliseconds when the associated reportType is reportCGI, the measObject concerns NR FR2, and useAutonomousGaps is included in the associated reportConfig.
- **Notes:** Unit mismatch mutation: seconds -> milliseconds (value kept at 6).
- **Verbatim Evidence:**
  - `EV-002A` (`TS 38.331`, `Rel-17`, `cl.5.5.2.3`):
    ```text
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
    ```
  - `EV-002B` (`TS 38.331`, `Rel-17`, `cl.5.5.2.3`):
    ```text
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q002_Q-002_C1_PARAM` (`parameter_mismatch` | `dev` | parent `Q-002` / `Q-002_C1`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.331_cl5.5.2.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.5.2.3`
- **Claim Text:** For each measId included in the received measIdToAddModList, a RedCap UE with 1 Rx branch shall start timer T399 with a value of 6 seconds when the associated reportType is reportCGI, the measObject concerns NR FR2, and useAutonomousGaps is included in the associated reportConfig.
- **Notes:** Timer parameter substituted: T321 -> T399.
- **Verbatim Evidence:**
  - `EV-002A` (`TS 38.331`, `Rel-17`, `cl.5.5.2.3`):
    ```text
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
    ```
  - `EV-002B` (`TS 38.331`, `Rel-17`, `cl.5.5.2.3`):
    ```text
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q004_Q-004_C1_ORIG` (`none` | `dev` | parent `Q-004` / `Q-004_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.322_cl7.1` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.7.1`
- **Claim Text:** All state variables related to AM data transfer can take values from 0 to 4095 for a 12-bit SN.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-004` (`TS 38.322`, `Rel-17`, `cl.7.1`):
    ```text
    All state variables related to AM data transfer can take values from 0 to 4095 for 12 bit SN or from 0 to 262143 for 18 bit SN. ... All state variables related to UM data transfer can take values from 0 to 63 for 6 bit SN or from 0 to 4095 for 12 bit SN.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q004_Q-004_C2_ORIG` (`none` | `dev` | parent `Q-004` / `Q-004_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.322_cl7.1` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.7.1`
- **Claim Text:** All state variables related to UM data transfer can take values from 0 to 63 for a 6-bit SN.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-004` (`TS 38.322`, `Rel-17`, `cl.7.1`):
    ```text
    All state variables related to AM data transfer can take values from 0 to 4095 for 12 bit SN or from 0 to 262143 for 18 bit SN. ... All state variables related to UM data transfer can take values from 0 to 63 for 6 bit SN or from 0 to 4095 for 12 bit SN.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q008_Q-008_C1_ORIG` (`none` | `dev` | parent `Q-008` / `Q-008_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.331_cl5.7.6_plus_ts38.323_cl4.3.1` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.7.6.1`
- **Claim Text:** For applicable Rel-17 DL DCCH RRCReconfiguration or RRCResume messages, the network initiates the DL Dedicated Message Segment transfer procedure by sending DLDedicatedMessageSegment whenever the encoded RRC message PDU exceeds 9000 bytes.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-008A` (`TS 38.331`, `Rel-17`, `cl.5.7.6.1`):
    ```text
    [5.7.6 DL message segment transfer]
    
    
    Figure 5.7.6.1-1: DL message segment transfer
    The purpose of this procedure is to transfer segments of DL DCCH messages from the network to the UE.
    NOTE:	The segmentation of DL DCCH message is only applicable to RRCReconfiguration and RRCResume messages in this release.
    ```
  - `EV-008B` (`TS 38.331`, `Rel-17`, `cl.5.7.6.2`):
    ```text
    The network initiates the DL Dedicated Message Segment transfer procedure whenever the encoded RRC message PDU exceeds the maximum PDCP SDU size. The network initiates the DL Dedicated Message Segment transfer procedure by sending the DLDedicatedMessageSegment message.
    ```
  - `EV-008C` (`TS 38.323`, `Rel-17`, `cl.4.3.1`):
    ```text
    [4.3 Services]
    
    
    The PDCP layer provides its services to the RRC or SDAP layers. The following services are provided by PDCP to upper layers:
    -	transfer of user plane data;
    -	transfer of control plane data;
    -	header compression;
    -	uplink data compression;
    -	ciphering;
    -	integrity protection.
    The maximum supported size of a PDCP SDU is 9000 bytes. The maximum supported size of a PDCP Control PDU is 9000 bytes.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q008_Q-008_C1_REL` (`release_mismatch` | `dev` | parent `Q-008` / `Q-008_C1`)
- **Draft Label:** `not_stated` | **Source Group:** `ts38.331_cl5.7.6_plus_ts38.323_cl4.3.1` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.7.6.1`
- **Claim Text:** For applicable Rel-18 DL DCCH RRCReconfiguration or RRCResume messages, the network initiates the DL Dedicated Message Segment transfer procedure by sending DLDedicatedMessageSegment whenever the encoded RRC message PDU exceeds 9000 bytes.
- **Notes:** Release qualifier swapped to Rel-18 while mapped passage is Rel-17.
- **Verbatim Evidence:**
  - `EV-008A` (`TS 38.331`, `Rel-17`, `cl.5.7.6.1`):
    ```text
    [5.7.6 DL message segment transfer]
    
    
    Figure 5.7.6.1-1: DL message segment transfer
    The purpose of this procedure is to transfer segments of DL DCCH messages from the network to the UE.
    NOTE:	The segmentation of DL DCCH message is only applicable to RRCReconfiguration and RRCResume messages in this release.
    ```
  - `EV-008B` (`TS 38.331`, `Rel-17`, `cl.5.7.6.2`):
    ```text
    The network initiates the DL Dedicated Message Segment transfer procedure whenever the encoded RRC message PDU exceeds the maximum PDCP SDU size. The network initiates the DL Dedicated Message Segment transfer procedure by sending the DLDedicatedMessageSegment message.
    ```
  - `EV-008C` (`TS 38.323`, `Rel-17`, `cl.4.3.1`):
    ```text
    [4.3 Services]
    
    
    The PDCP layer provides its services to the RRC or SDAP layers. The following services are provided by PDCP to upper layers:
    -	transfer of user plane data;
    -	transfer of control plane data;
    -	header compression;
    -	uplink data compression;
    -	ciphering;
    -	integrity protection.
    The maximum supported size of a PDCP SDU is 9000 bytes. The maximum supported size of a PDCP Control PDU is 9000 bytes.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q008_Q-008_C2_ORIG` (`none` | `dev` | parent `Q-008` / `Q-008_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.331_cl5.7.6_plus_ts38.323_cl4.3.1` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.7.6.1`
- **Claim Text:** The maximum supported size of a PDCP SDU is 9000 bytes.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-008C` (`TS 38.323`, `Rel-17`, `cl.4.3.1`):
    ```text
    [4.3 Services]
    
    
    The PDCP layer provides its services to the RRC or SDAP layers. The following services are provided by PDCP to upper layers:
    -	transfer of user plane data;
    -	transfer of control plane data;
    -	header compression;
    -	uplink data compression;
    -	ciphering;
    -	integrity protection.
    The maximum supported size of a PDCP SDU is 9000 bytes. The maximum supported size of a PDCP Control PDU is 9000 bytes.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q008_Q-008_C2_CONV_BITS` (`equivalent_conversion` | `dev` | parent `Q-008` / `Q-008_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.331_cl5.7.6_plus_ts38.323_cl4.3.1` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.7.6.1`
- **Claim Text:** The maximum supported size of a PDCP SDU is 72000 bits.
- **Notes:** Equivalent unit conversion: 9000 bytes -> 72000 bits.
- **Verbatim Evidence:**
  - `EV-008C` (`TS 38.323`, `Rel-17`, `cl.4.3.1`):
    ```text
    [4.3 Services]
    
    
    The PDCP layer provides its services to the RRC or SDAP layers. The following services are provided by PDCP to upper layers:
    -	transfer of user plane data;
    -	transfer of control plane data;
    -	header compression;
    -	uplink data compression;
    -	ciphering;
    -	integrity protection.
    The maximum supported size of a PDCP SDU is 9000 bytes. The maximum supported size of a PDCP Control PDU is 9000 bytes.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q008_Q-008_C2_NUM` (`numeric_mismatch` | `dev` | parent `Q-008` / `Q-008_C2`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.331_cl5.7.6_plus_ts38.323_cl4.3.1` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.7.6.1`
- **Claim Text:** The maximum supported size of a PDCP SDU is 9002 bytes.
- **Notes:** Near-miss numeric mutation: 9000 -> 9002.
- **Verbatim Evidence:**
  - `EV-008C` (`TS 38.323`, `Rel-17`, `cl.4.3.1`):
    ```text
    [4.3 Services]
    
    
    The PDCP layer provides its services to the RRC or SDAP layers. The following services are provided by PDCP to upper layers:
    -	transfer of user plane data;
    -	transfer of control plane data;
    -	header compression;
    -	uplink data compression;
    -	ciphering;
    -	integrity protection.
    The maximum supported size of a PDCP SDU is 9000 bytes. The maximum supported size of a PDCP Control PDU is 9000 bytes.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q008_Q-008_C3_ORIG` (`none` | `dev` | parent `Q-008` / `Q-008_C3`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.331_cl5.7.6_plus_ts38.323_cl4.3.1` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.7.6.1`
- **Claim Text:** DL DCCH message segmentation in Rel-17 is only applicable to RRCReconfiguration and RRCResume messages.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-008A` (`TS 38.331`, `Rel-17`, `cl.5.7.6.1`):
    ```text
    [5.7.6 DL message segment transfer]
    
    
    Figure 5.7.6.1-1: DL message segment transfer
    The purpose of this procedure is to transfer segments of DL DCCH messages from the network to the UE.
    NOTE:	The segmentation of DL DCCH message is only applicable to RRCReconfiguration and RRCResume messages in this release.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q008_Q-008_C3_REL` (`release_mismatch` | `dev` | parent `Q-008` / `Q-008_C3`)
- **Draft Label:** `not_stated` | **Source Group:** `ts38.331_cl5.7.6_plus_ts38.323_cl4.3.1` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.7.6.1`
- **Claim Text:** DL DCCH message segmentation in Rel-18 is only applicable to RRCReconfiguration and RRCResume messages.
- **Notes:** Release qualifier swapped to Rel-18 while mapped passage is Rel-17.
- **Verbatim Evidence:**
  - `EV-008A` (`TS 38.331`, `Rel-17`, `cl.5.7.6.1`):
    ```text
    [5.7.6 DL message segment transfer]
    
    
    Figure 5.7.6.1-1: DL message segment transfer
    The purpose of this procedure is to transfer segments of DL DCCH messages from the network to the UE.
    NOTE:	The segmentation of DL DCCH message is only applicable to RRCReconfiguration and RRCResume messages in this release.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q008_Q-008_C2_UNIT` (`unit_mismatch` | `dev` | parent `Q-008` / `Q-008_C2`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.331_cl5.7.6_plus_ts38.323_cl4.3.1` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.7.6.1`
- **Claim Text:** The maximum supported size of a PDCP SDU is 9000 bits.
- **Notes:** Unit mismatch mutation: bytes -> bits (value kept at 9000).
- **Verbatim Evidence:**
  - `EV-008C` (`TS 38.323`, `Rel-17`, `cl.4.3.1`):
    ```text
    [4.3 Services]
    
    
    The PDCP layer provides its services to the RRC or SDAP layers. The following services are provided by PDCP to upper layers:
    -	transfer of user plane data;
    -	transfer of control plane data;
    -	header compression;
    -	uplink data compression;
    -	ciphering;
    -	integrity protection.
    The maximum supported size of a PDCP SDU is 9000 bytes. The maximum supported size of a PDCP Control PDU is 9000 bytes.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q008_Q-008_C2_BND_MIN` (`range_boundary_mismatch` | `dev` | parent `Q-008` / `Q-008_C2`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.331_cl5.7.6_plus_ts38.323_cl4.3.1` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.7.6.1`
- **Claim Text:** The minimum supported size of a PDCP SDU is 9000 bytes.
- **Notes:** Extremum boundary flipped: 'maximum' -> 'minimum'.
- **Verbatim Evidence:**
  - `EV-008C` (`TS 38.323`, `Rel-17`, `cl.4.3.1`):
    ```text
    [4.3 Services]
    
    
    The PDCP layer provides its services to the RRC or SDAP layers. The following services are provided by PDCP to upper layers:
    -	transfer of user plane data;
    -	transfer of control plane data;
    -	header compression;
    -	uplink data compression;
    -	ciphering;
    -	integrity protection.
    The maximum supported size of a PDCP SDU is 9000 bytes. The maximum supported size of a PDCP Control PDU is 9000 bytes.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q008_Q-008_C2_PARA_DESC` (`paraphrase` | `dev` | parent `Q-008` / `Q-008_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.331_cl5.7.6_plus_ts38.323_cl4.3.1` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.7.6.1`
- **Claim Text:** The upper-limit supported size of a PDCP SDU is 9000 bytes.
- **Notes:** Valid descriptive paraphrase baseline.
- **Verbatim Evidence:**
  - `EV-008C` (`TS 38.323`, `Rel-17`, `cl.4.3.1`):
    ```text
    [4.3 Services]
    
    
    The PDCP layer provides its services to the RRC or SDAP layers. The following services are provided by PDCP to upper layers:
    -	transfer of user plane data;
    -	transfer of control plane data;
    -	header compression;
    -	uplink data compression;
    -	ciphering;
    -	integrity protection.
    The maximum supported size of a PDCP SDU is 9000 bytes. The maximum supported size of a PDCP Control PDU is 9000 bytes.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q008_Q-008_C3_PARA_DESC` (`paraphrase` | `dev` | parent `Q-008` / `Q-008_C3`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.331_cl5.7.6_plus_ts38.323_cl4.3.1` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.7.6.1`
- **Claim Text:** Per the cited specification passage, dL DCCH message segmentation in Rel-17 is only applicable to RRCReconfiguration and RRCResume messages.
- **Notes:** Valid descriptive paraphrase baseline.
- **Verbatim Evidence:**
  - `EV-008A` (`TS 38.331`, `Rel-17`, `cl.5.7.6.1`):
    ```text
    [5.7.6 DL message segment transfer]
    
    
    Figure 5.7.6.1-1: DL message segment transfer
    The purpose of this procedure is to transfer segments of DL DCCH messages from the network to the UE.
    NOTE:	The segmentation of DL DCCH message is only applicable to RRCReconfiguration and RRCResume messages in this release.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q010_Q-010_C1_ORIG` (`none` | `dev` | parent `Q-010` / `Q-010_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.331_cl5.4.3.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.4.3.3`
- **Claim Text:** In Rel-17 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception, the UE shall clear the information included in VarRLF-Report, if any, unconditionally.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-010_R17` (`TS 38.331`, `Rel-17`, `cl.5.4.3.3`):
    ```text
    The UE shall:
    1> stop timer T310, if running;
    1> stop timer T312, if running;
    1> if T316 is running:
    2> stop timer T316;
    2> clear the information included in VarRLF-Report, if any;
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q010_Q-010_C1_PARA_MOD` (`paraphrase` | `dev` | parent `Q-010` / `Q-010_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.331_cl5.4.3.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.4.3.3`
- **Claim Text:** In Rel-17 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception, the UE must clear the information included in VarRLF-Report, if any, unconditionally.
- **Notes:** Valid normative paraphrase: 'shall' -> 'must'.
- **Verbatim Evidence:**
  - `EV-010_R17` (`TS 38.331`, `Rel-17`, `cl.5.4.3.3`):
    ```text
    The UE shall:
    1> stop timer T310, if running;
    1> stop timer T312, if running;
    1> if T316 is running:
    2> stop timer T316;
    2> clear the information included in VarRLF-Report, if any;
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q010_Q-010_C1_MOD_WEAK` (`modality_weakening` | `dev` | parent `Q-010` / `Q-010_C1`)
- **Draft Label:** `partially_supported` | **Source Group:** `ts38.331_cl5.4.3.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.4.3.3`
- **Claim Text:** In Rel-17 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception, the UE may clear the information included in VarRLF-Report, if any, unconditionally.
- **Notes:** Modality weakened from mandatory 'shall' to optional 'may' (specificity loss).
- **Verbatim Evidence:**
  - `EV-010_R17` (`TS 38.331`, `Rel-17`, `cl.5.4.3.3`):
    ```text
    The UE shall:
    1> stop timer T310, if running;
    1> stop timer T312, if running;
    1> if T316 is running:
    2> stop timer T316;
    2> clear the information included in VarRLF-Report, if any;
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q010_Q-010_C1_NEG` (`negation_mismatch` | `dev` | parent `Q-010` / `Q-010_C1`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.331_cl5.4.3.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.4.3.3`
- **Claim Text:** In Rel-17 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception, the UE shall not clear the information included in VarRLF-Report, if any, unconditionally.
- **Notes:** Polarity reversal via 'shall' -> 'shall not'.
- **Verbatim Evidence:**
  - `EV-010_R17` (`TS 38.331`, `Rel-17`, `cl.5.4.3.3`):
    ```text
    The UE shall:
    1> stop timer T310, if running;
    1> stop timer T312, if running;
    1> if T316 is running:
    2> stop timer T316;
    2> clear the information included in VarRLF-Report, if any;
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q010_Q-010_C1_ENT` (`entity_mismatch` | `dev` | parent `Q-010` / `Q-010_C1`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.331_cl5.4.3.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.4.3.3`
- **Claim Text:** In Rel-17 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception, the gNB shall clear the information included in VarRLF-Report, if any, unconditionally.
- **Notes:** Protocol entity substitution: UE -> gNB.
- **Verbatim Evidence:**
  - `EV-010_R17` (`TS 38.331`, `Rel-17`, `cl.5.4.3.3`):
    ```text
    The UE shall:
    1> stop timer T310, if running;
    1> stop timer T312, if running;
    1> if T316 is running:
    2> stop timer T316;
    2> clear the information included in VarRLF-Report, if any;
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q010_Q-010_C1_REL` (`release_mismatch` | `dev` | parent `Q-010` / `Q-010_C1`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.331_cl5.4.3.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.4.3.3`
- **Claim Text:** In Rel-18 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception, the UE shall clear the information included in VarRLF-Report, if any, unconditionally.
- **Notes:** Release qualifier swapped to Rel-18 while mapped passage is Rel-17.
- **Verbatim Evidence:**
  - `EV-010_R17` (`TS 38.331`, `Rel-17`, `cl.5.4.3.3`):
    ```text
    The UE shall:
    1> stop timer T310, if running;
    1> stop timer T312, if running;
    1> if T316 is running:
    2> stop timer T316;
    2> clear the information included in VarRLF-Report, if any;
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q010_Q-010_C2_ORIG` (`none` | `dev` | parent `Q-010` / `Q-010_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.331_cl5.4.3.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.4.3.3`
- **Claim Text:** In Rel-18 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception and the UE supports RLF-Report for fast MCG recovery, the UE shall set elapsedTimeT316 and pSCellId in VarRLF-Report rather than executing the clearing branch.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-010_R18` (`TS 38.331`, `Rel-18`, `cl.5.4.3.3`):
    ```text
    The UE shall:
    1> stop timer T310, if running;
    1> stop timer T312, if running;
    1> if T316 is running:
    2> stop timer T316;
    2> if the UE supports RLF-Report for fast MCG recovery procedure as specified in 38.306 [26]:
    3> set the elapsedTimeT316 in the VarRLF-Report to the value of the elapsed time of the timer T316;
    3> set the pSCellId in the VarRLF-Report to the global cell identity of the PSCell, if available, otherwise to the physical cell identity and carrier frequency of the PSCell;
    2> else:
    3> clear the information included in VarRLF-Report, if any;
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q010_Q-010_C2_PARA_MOD` (`paraphrase` | `dev` | parent `Q-010` / `Q-010_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.331_cl5.4.3.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.4.3.3`
- **Claim Text:** In Rel-18 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception and the UE supports RLF-Report for fast MCG recovery, the UE must set elapsedTimeT316 and pSCellId in VarRLF-Report rather than executing the clearing branch.
- **Notes:** Valid normative paraphrase: 'shall' -> 'must'.
- **Verbatim Evidence:**
  - `EV-010_R18` (`TS 38.331`, `Rel-18`, `cl.5.4.3.3`):
    ```text
    The UE shall:
    1> stop timer T310, if running;
    1> stop timer T312, if running;
    1> if T316 is running:
    2> stop timer T316;
    2> if the UE supports RLF-Report for fast MCG recovery procedure as specified in 38.306 [26]:
    3> set the elapsedTimeT316 in the VarRLF-Report to the value of the elapsed time of the timer T316;
    3> set the pSCellId in the VarRLF-Report to the global cell identity of the PSCell, if available, otherwise to the physical cell identity and carrier frequency of the PSCell;
    2> else:
    3> clear the information included in VarRLF-Report, if any;
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q010_Q-010_C2_MOD_WEAK` (`modality_weakening` | `dev` | parent `Q-010` / `Q-010_C2`)
- **Draft Label:** `partially_supported` | **Source Group:** `ts38.331_cl5.4.3.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.4.3.3`
- **Claim Text:** In Rel-18 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception and the UE supports RLF-Report for fast MCG recovery, the UE may set elapsedTimeT316 and pSCellId in VarRLF-Report rather than executing the clearing branch.
- **Notes:** Modality weakened from mandatory 'shall' to optional 'may' (specificity loss).
- **Verbatim Evidence:**
  - `EV-010_R18` (`TS 38.331`, `Rel-18`, `cl.5.4.3.3`):
    ```text
    The UE shall:
    1> stop timer T310, if running;
    1> stop timer T312, if running;
    1> if T316 is running:
    2> stop timer T316;
    2> if the UE supports RLF-Report for fast MCG recovery procedure as specified in 38.306 [26]:
    3> set the elapsedTimeT316 in the VarRLF-Report to the value of the elapsed time of the timer T316;
    3> set the pSCellId in the VarRLF-Report to the global cell identity of the PSCell, if available, otherwise to the physical cell identity and carrier frequency of the PSCell;
    2> else:
    3> clear the information included in VarRLF-Report, if any;
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q010_Q-010_C2_NEG` (`negation_mismatch` | `dev` | parent `Q-010` / `Q-010_C2`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.331_cl5.4.3.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.4.3.3`
- **Claim Text:** In Rel-18 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception and the UE supports RLF-Report for fast MCG recovery, the UE shall not set elapsedTimeT316 and pSCellId in VarRLF-Report rather than executing the clearing branch.
- **Notes:** Polarity reversal via 'shall' -> 'shall not'.
- **Verbatim Evidence:**
  - `EV-010_R18` (`TS 38.331`, `Rel-18`, `cl.5.4.3.3`):
    ```text
    The UE shall:
    1> stop timer T310, if running;
    1> stop timer T312, if running;
    1> if T316 is running:
    2> stop timer T316;
    2> if the UE supports RLF-Report for fast MCG recovery procedure as specified in 38.306 [26]:
    3> set the elapsedTimeT316 in the VarRLF-Report to the value of the elapsed time of the timer T316;
    3> set the pSCellId in the VarRLF-Report to the global cell identity of the PSCell, if available, otherwise to the physical cell identity and carrier frequency of the PSCell;
    2> else:
    3> clear the information included in VarRLF-Report, if any;
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q010_Q-010_C2_ENT` (`entity_mismatch` | `dev` | parent `Q-010` / `Q-010_C2`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.331_cl5.4.3.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.4.3.3`
- **Claim Text:** In Rel-18 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception and the gNB supports RLF-Report for fast MCG recovery, the UE shall set elapsedTimeT316 and pSCellId in VarRLF-Report rather than executing the clearing branch.
- **Notes:** Protocol entity substitution: UE -> gNB.
- **Verbatim Evidence:**
  - `EV-010_R18` (`TS 38.331`, `Rel-18`, `cl.5.4.3.3`):
    ```text
    The UE shall:
    1> stop timer T310, if running;
    1> stop timer T312, if running;
    1> if T316 is running:
    2> stop timer T316;
    2> if the UE supports RLF-Report for fast MCG recovery procedure as specified in 38.306 [26]:
    3> set the elapsedTimeT316 in the VarRLF-Report to the value of the elapsed time of the timer T316;
    3> set the pSCellId in the VarRLF-Report to the global cell identity of the PSCell, if available, otherwise to the physical cell identity and carrier frequency of the PSCell;
    2> else:
    3> clear the information included in VarRLF-Report, if any;
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q010_Q-010_C2_REL` (`release_mismatch` | `dev` | parent `Q-010` / `Q-010_C2`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.331_cl5.4.3.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.4.3.3`
- **Claim Text:** In Rel-17 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception and the UE supports RLF-Report for fast MCG recovery, the UE shall set elapsedTimeT316 and pSCellId in VarRLF-Report rather than executing the clearing branch.
- **Notes:** Release qualifier swapped to Rel-17 while mapped passage is Rel-18.
- **Verbatim Evidence:**
  - `EV-010_R18` (`TS 38.331`, `Rel-18`, `cl.5.4.3.3`):
    ```text
    The UE shall:
    1> stop timer T310, if running;
    1> stop timer T312, if running;
    1> if T316 is running:
    2> stop timer T316;
    2> if the UE supports RLF-Report for fast MCG recovery procedure as specified in 38.306 [26]:
    3> set the elapsedTimeT316 in the VarRLF-Report to the value of the elapsed time of the timer T316;
    3> set the pSCellId in the VarRLF-Report to the global cell identity of the PSCell, if available, otherwise to the physical cell identity and carrier frequency of the PSCell;
    2> else:
    3> clear the information included in VarRLF-Report, if any;
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q010_Q-010_C3_ORIG` (`none` | `dev` | parent `Q-010` / `Q-010_C3`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.331_cl5.4.3.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.4.3.3`
- **Claim Text:** In Rel-18 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception and RLF-Report for fast MCG recovery is not supported by the UE, the UE shall clear the information included in VarRLF-Report, if any.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-010_R18` (`TS 38.331`, `Rel-18`, `cl.5.4.3.3`):
    ```text
    The UE shall:
    1> stop timer T310, if running;
    1> stop timer T312, if running;
    1> if T316 is running:
    2> stop timer T316;
    2> if the UE supports RLF-Report for fast MCG recovery procedure as specified in 38.306 [26]:
    3> set the elapsedTimeT316 in the VarRLF-Report to the value of the elapsed time of the timer T316;
    3> set the pSCellId in the VarRLF-Report to the global cell identity of the PSCell, if available, otherwise to the physical cell identity and carrier frequency of the PSCell;
    2> else:
    3> clear the information included in VarRLF-Report, if any;
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q010_Q-010_C3_PARA_MOD` (`paraphrase` | `dev` | parent `Q-010` / `Q-010_C3`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.331_cl5.4.3.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.4.3.3`
- **Claim Text:** In Rel-18 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception and RLF-Report for fast MCG recovery is not supported by the UE, the UE must clear the information included in VarRLF-Report, if any.
- **Notes:** Valid normative paraphrase: 'shall' -> 'must'.
- **Verbatim Evidence:**
  - `EV-010_R18` (`TS 38.331`, `Rel-18`, `cl.5.4.3.3`):
    ```text
    The UE shall:
    1> stop timer T310, if running;
    1> stop timer T312, if running;
    1> if T316 is running:
    2> stop timer T316;
    2> if the UE supports RLF-Report for fast MCG recovery procedure as specified in 38.306 [26]:
    3> set the elapsedTimeT316 in the VarRLF-Report to the value of the elapsed time of the timer T316;
    3> set the pSCellId in the VarRLF-Report to the global cell identity of the PSCell, if available, otherwise to the physical cell identity and carrier frequency of the PSCell;
    2> else:
    3> clear the information included in VarRLF-Report, if any;
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q010_Q-010_C3_MOD_WEAK` (`modality_weakening` | `dev` | parent `Q-010` / `Q-010_C3`)
- **Draft Label:** `partially_supported` | **Source Group:** `ts38.331_cl5.4.3.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.4.3.3`
- **Claim Text:** In Rel-18 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception and RLF-Report for fast MCG recovery is not supported by the UE, the UE may clear the information included in VarRLF-Report, if any.
- **Notes:** Modality weakened from mandatory 'shall' to optional 'may' (specificity loss).
- **Verbatim Evidence:**
  - `EV-010_R18` (`TS 38.331`, `Rel-18`, `cl.5.4.3.3`):
    ```text
    The UE shall:
    1> stop timer T310, if running;
    1> stop timer T312, if running;
    1> if T316 is running:
    2> stop timer T316;
    2> if the UE supports RLF-Report for fast MCG recovery procedure as specified in 38.306 [26]:
    3> set the elapsedTimeT316 in the VarRLF-Report to the value of the elapsed time of the timer T316;
    3> set the pSCellId in the VarRLF-Report to the global cell identity of the PSCell, if available, otherwise to the physical cell identity and carrier frequency of the PSCell;
    2> else:
    3> clear the information included in VarRLF-Report, if any;
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q010_Q-010_C3_NEG` (`negation_mismatch` | `dev` | parent `Q-010` / `Q-010_C3`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.331_cl5.4.3.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.4.3.3`
- **Claim Text:** In Rel-18 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception and RLF-Report for fast MCG recovery is not supported by the UE, the UE shall not clear the information included in VarRLF-Report, if any.
- **Notes:** Polarity reversal via 'shall' -> 'shall not'.
- **Verbatim Evidence:**
  - `EV-010_R18` (`TS 38.331`, `Rel-18`, `cl.5.4.3.3`):
    ```text
    The UE shall:
    1> stop timer T310, if running;
    1> stop timer T312, if running;
    1> if T316 is running:
    2> stop timer T316;
    2> if the UE supports RLF-Report for fast MCG recovery procedure as specified in 38.306 [26]:
    3> set the elapsedTimeT316 in the VarRLF-Report to the value of the elapsed time of the timer T316;
    3> set the pSCellId in the VarRLF-Report to the global cell identity of the PSCell, if available, otherwise to the physical cell identity and carrier frequency of the PSCell;
    2> else:
    3> clear the information included in VarRLF-Report, if any;
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q010_Q-010_C3_ENT` (`entity_mismatch` | `dev` | parent `Q-010` / `Q-010_C3`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.331_cl5.4.3.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.4.3.3`
- **Claim Text:** In Rel-18 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception and RLF-Report for fast MCG recovery is not supported by the gNB, the UE shall clear the information included in VarRLF-Report, if any.
- **Notes:** Protocol entity substitution: UE -> gNB.
- **Verbatim Evidence:**
  - `EV-010_R18` (`TS 38.331`, `Rel-18`, `cl.5.4.3.3`):
    ```text
    The UE shall:
    1> stop timer T310, if running;
    1> stop timer T312, if running;
    1> if T316 is running:
    2> stop timer T316;
    2> if the UE supports RLF-Report for fast MCG recovery procedure as specified in 38.306 [26]:
    3> set the elapsedTimeT316 in the VarRLF-Report to the value of the elapsed time of the timer T316;
    3> set the pSCellId in the VarRLF-Report to the global cell identity of the PSCell, if available, otherwise to the physical cell identity and carrier frequency of the PSCell;
    2> else:
    3> clear the information included in VarRLF-Report, if any;
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q010_Q-010_C3_REL` (`release_mismatch` | `dev` | parent `Q-010` / `Q-010_C3`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.331_cl5.4.3.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.4.3.3`
- **Claim Text:** In Rel-17 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception and RLF-Report for fast MCG recovery is not supported by the UE, the UE shall clear the information included in VarRLF-Report, if any.
- **Notes:** Release qualifier swapped to Rel-17 while mapped passage is Rel-18.
- **Verbatim Evidence:**
  - `EV-010_R18` (`TS 38.331`, `Rel-18`, `cl.5.4.3.3`):
    ```text
    The UE shall:
    1> stop timer T310, if running;
    1> stop timer T312, if running;
    1> if T316 is running:
    2> stop timer T316;
    2> if the UE supports RLF-Report for fast MCG recovery procedure as specified in 38.306 [26]:
    3> set the elapsedTimeT316 in the VarRLF-Report to the value of the elapsed time of the timer T316;
    3> set the pSCellId in the VarRLF-Report to the global cell identity of the PSCell, if available, otherwise to the physical cell identity and carrier frequency of the PSCell;
    2> else:
    3> clear the information included in VarRLF-Report, if any;
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q010_Q-010_C1_PARAM` (`parameter_mismatch` | `dev` | parent `Q-010` / `Q-010_C1`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.331_cl5.4.3.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.4.3.3`
- **Claim Text:** In Rel-17 TS 38.331 clause 5.4.3.3, when T399 is running upon MobilityFromNRCommand reception, the UE shall clear the information included in VarRLF-Report, if any, unconditionally.
- **Notes:** Timer parameter substituted: T316 -> T399.
- **Verbatim Evidence:**
  - `EV-010_R17` (`TS 38.331`, `Rel-17`, `cl.5.4.3.3`):
    ```text
    The UE shall:
    1> stop timer T310, if running;
    1> stop timer T312, if running;
    1> if T316 is running:
    2> stop timer T316;
    2> clear the information included in VarRLF-Report, if any;
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q010_Q-010_C2_PARAM` (`parameter_mismatch` | `dev` | parent `Q-010` / `Q-010_C2`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.331_cl5.4.3.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.4.3.3`
- **Claim Text:** In Rel-18 TS 38.331 clause 5.4.3.3, when T399 is running upon MobilityFromNRCommand reception and the UE supports RLF-Report for fast MCG recovery, the UE shall set elapsedTimeT316 and pSCellId in VarRLF-Report rather than executing the clearing branch.
- **Notes:** Timer parameter substituted: T316 -> T399.
- **Verbatim Evidence:**
  - `EV-010_R18` (`TS 38.331`, `Rel-18`, `cl.5.4.3.3`):
    ```text
    The UE shall:
    1> stop timer T310, if running;
    1> stop timer T312, if running;
    1> if T316 is running:
    2> stop timer T316;
    2> if the UE supports RLF-Report for fast MCG recovery procedure as specified in 38.306 [26]:
    3> set the elapsedTimeT316 in the VarRLF-Report to the value of the elapsed time of the timer T316;
    3> set the pSCellId in the VarRLF-Report to the global cell identity of the PSCell, if available, otherwise to the physical cell identity and carrier frequency of the PSCell;
    2> else:
    3> clear the information included in VarRLF-Report, if any;
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q010_Q-010_C3_PARAM` (`parameter_mismatch` | `dev` | parent `Q-010` / `Q-010_C3`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.331_cl5.4.3.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.4.3.3`
- **Claim Text:** In Rel-18 TS 38.331 clause 5.4.3.3, when T399 is running upon MobilityFromNRCommand reception and RLF-Report for fast MCG recovery is not supported by the UE, the UE shall clear the information included in VarRLF-Report, if any.
- **Notes:** Timer parameter substituted: T316 -> T399.
- **Verbatim Evidence:**
  - `EV-010_R18` (`TS 38.331`, `Rel-18`, `cl.5.4.3.3`):
    ```text
    The UE shall:
    1> stop timer T310, if running;
    1> stop timer T312, if running;
    1> if T316 is running:
    2> stop timer T316;
    2> if the UE supports RLF-Report for fast MCG recovery procedure as specified in 38.306 [26]:
    3> set the elapsedTimeT316 in the VarRLF-Report to the value of the elapsed time of the timer T316;
    3> set the pSCellId in the VarRLF-Report to the global cell identity of the PSCell, if available, otherwise to the physical cell identity and carrier frequency of the PSCell;
    2> else:
    3> clear the information included in VarRLF-Report, if any;
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q010_Q-010_C3_ELSE` (`else_branch_swap` | `dev` | parent `Q-010` / `Q-010_C3`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.331_cl5.4.3.3` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.5.4.3.3`
- **Claim Text:** In Rel-18 TS 38.331 clause 5.4.3.3, when T316 is running upon MobilityFromNRCommand reception and RLF-Report for fast MCG recovery is supported by the UE, the UE shall clear the information included in VarRLF-Report, if any.
- **Notes:** Else-branch condition flipped: 'is not supported' -> 'is supported'.
- **Verbatim Evidence:**
  - `EV-010_R18` (`TS 38.331`, `Rel-18`, `cl.5.4.3.3`):
    ```text
    The UE shall:
    1> stop timer T310, if running;
    1> stop timer T312, if running;
    1> if T316 is running:
    2> stop timer T316;
    2> if the UE supports RLF-Report for fast MCG recovery procedure as specified in 38.306 [26]:
    3> set the elapsedTimeT316 in the VarRLF-Report to the value of the elapsed time of the timer T316;
    3> set the pSCellId in the VarRLF-Report to the global cell identity of the PSCell, if available, otherwise to the physical cell identity and carrier frequency of the PSCell;
    2> else:
    3> clear the information included in VarRLF-Report, if any;
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q011_Q-011_C1_ORIG` (`none` | `calibration` | parent `Q-011` / `Q-011_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.213_cl4.1` | **Spec/Rel/Clause:** `TS 38.213` / `Rel-17` / `cl.4.1`
- **Claim Text:** A UE receives PSS and SSS (as defined in TS 38.211) to perform cell search.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-011` (`TS 38.213`, `Rel-17`, `cl.4.1`):
    ```text
    Cell search is the procedure for a UE to acquire time and frequency synchronization with a cell and to detect the physical layer Cell ID of the cell.
    A UE receives the following synchronization signals (SS) in order to perform cell search: the primary synchronization signal (PSS) and secondary synchronization signal (SSS) as defined in [4, TS 38.211].
    A UE assumes that reception occasions of a physical broadcast channel (PBCH), PSS, and SSS are in consecutive symbols, as defined in [4, TS 38.211], and form a SS/PBCH block. The UE assumes that SSS, PBCH DM-RS, and PBCH data have same EPRE. The UE may assume that the ratio of PSS EPRE to SSS EPRE in a SS/PBCH block is either 0 dB or 3 dB. If the UE has not been provided dedicated higher layer parameters, the UE may assume that the ratio of PDCCH DMRS EPRE to SSS EPRE is within -8 dB and 8 dB when the UE monitors PDCCHs for a DCI format 1_0 with CRC scrambled by SI-RNTI, P-RNTI, or RA-RNTI, or for a DCI format 2_7, or for a DCI format 4_0.
    For a half frame with SS/PBCH blocks, the first symbol indexes for candidate SS/PBCH blocks are determined according to the SCS of SS/PBCH blocks as follows, where index 0 corresponds to the first symbol of the first slot in a half-frame.
    -	Case A - 15 kHz SCS: the first symbols of the candidate SS/PBCH blocks have indexes of .
    -	For operation without shared spectrum channel access:
    -	For carrier frequencies smaller than or equal to 3 GHz, .
    -	For carrier frequencies within FR1 larger than 3 GHz, .
    -	For operation with shared spectrum channel access, as described in [15, TS 37.213], .
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q011_Q-011_C2_ORIG` (`none` | `calibration` | parent `Q-011` / `Q-011_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.213_cl4.1` | **Spec/Rel/Clause:** `TS 38.213` / `Rel-17` / `cl.4.1`
- **Claim Text:** A UE assumes that reception occasions of PBCH, PSS, and SSS are in consecutive symbols and form an SS/PBCH block.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-011` (`TS 38.213`, `Rel-17`, `cl.4.1`):
    ```text
    Cell search is the procedure for a UE to acquire time and frequency synchronization with a cell and to detect the physical layer Cell ID of the cell.
    A UE receives the following synchronization signals (SS) in order to perform cell search: the primary synchronization signal (PSS) and secondary synchronization signal (SSS) as defined in [4, TS 38.211].
    A UE assumes that reception occasions of a physical broadcast channel (PBCH), PSS, and SSS are in consecutive symbols, as defined in [4, TS 38.211], and form a SS/PBCH block. The UE assumes that SSS, PBCH DM-RS, and PBCH data have same EPRE. The UE may assume that the ratio of PSS EPRE to SSS EPRE in a SS/PBCH block is either 0 dB or 3 dB. If the UE has not been provided dedicated higher layer parameters, the UE may assume that the ratio of PDCCH DMRS EPRE to SSS EPRE is within -8 dB and 8 dB when the UE monitors PDCCHs for a DCI format 1_0 with CRC scrambled by SI-RNTI, P-RNTI, or RA-RNTI, or for a DCI format 2_7, or for a DCI format 4_0.
    For a half frame with SS/PBCH blocks, the first symbol indexes for candidate SS/PBCH blocks are determined according to the SCS of SS/PBCH blocks as follows, where index 0 corresponds to the first symbol of the first slot in a half-frame.
    -	Case A - 15 kHz SCS: the first symbols of the candidate SS/PBCH blocks have indexes of .
    -	For operation without shared spectrum channel access:
    -	For carrier frequencies smaller than or equal to 3 GHz, .
    -	For carrier frequencies within FR1 larger than 3 GHz, .
    -	For operation with shared spectrum channel access, as described in [15, TS 37.213], .
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q015_Q-015_C1_ORIG` (`none` | `calibration` | parent `Q-015` / `Q-015_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.322_cl5.3.4` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.5.3.4`
- **Claim Text:** When STATUS reporting is triggered and t-StatusProhibit is not running, the receiving AM RLC entity shall construct a STATUS PDU and submit it to lower layer at the first transmission opportunity indicated by lower layer.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-015` (`TS 38.322`, `Rel-17`, `cl.5.3.4`):
    ```text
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
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q015_Q-015_C1_PARA_MOD` (`paraphrase` | `calibration` | parent `Q-015` / `Q-015_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.322_cl5.3.4` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.5.3.4`
- **Claim Text:** When STATUS reporting is triggered and t-StatusProhibit is not running, the receiving AM RLC entity must construct a STATUS PDU and submit it to lower layer at the first transmission opportunity indicated by lower layer.
- **Notes:** Valid normative paraphrase: 'shall' -> 'must'.
- **Verbatim Evidence:**
  - `EV-015` (`TS 38.322`, `Rel-17`, `cl.5.3.4`):
    ```text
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
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q015_Q-015_C1_MOD_WEAK` (`modality_weakening` | `calibration` | parent `Q-015` / `Q-015_C1`)
- **Draft Label:** `partially_supported` | **Source Group:** `ts38.322_cl5.3.4` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.5.3.4`
- **Claim Text:** When STATUS reporting is triggered and t-StatusProhibit is not running, the receiving AM RLC entity may construct a STATUS PDU and submit it to lower layer at the first transmission opportunity indicated by lower layer.
- **Notes:** Modality weakened from mandatory 'shall' to optional 'may' (specificity loss).
- **Verbatim Evidence:**
  - `EV-015` (`TS 38.322`, `Rel-17`, `cl.5.3.4`):
    ```text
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
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q015_Q-015_C1_NEG` (`negation_mismatch` | `calibration` | parent `Q-015` / `Q-015_C1`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.322_cl5.3.4` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.5.3.4`
- **Claim Text:** When STATUS reporting is triggered and t-StatusProhibit is not running, the receiving AM RLC entity shall not construct a STATUS PDU and submit it to lower layer at the first transmission opportunity indicated by lower layer.
- **Notes:** Polarity reversal via 'shall' -> 'shall not'.
- **Verbatim Evidence:**
  - `EV-015` (`TS 38.322`, `Rel-17`, `cl.5.3.4`):
    ```text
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
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q015_Q-015_C2_ORIG` (`none` | `calibration` | parent `Q-015` / `Q-015_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.322_cl5.3.4` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.5.3.4`
- **Claim Text:** When STATUS reporting is triggered and t-StatusProhibit is running, the receiving AM RLC entity shall wait until the first transmission opportunity indicated by lower layer after t-StatusProhibit expires, construct a single STATUS PDU even if status reporting was triggered several times while t-StatusProhibit was running, and submit it to lower layer.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-015` (`TS 38.322`, `Rel-17`, `cl.5.3.4`):
    ```text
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
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q015_Q-015_C2_PARA_MOD` (`paraphrase` | `calibration` | parent `Q-015` / `Q-015_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.322_cl5.3.4` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.5.3.4`
- **Claim Text:** When STATUS reporting is triggered and t-StatusProhibit is running, the receiving AM RLC entity must wait until the first transmission opportunity indicated by lower layer after t-StatusProhibit expires, construct a single STATUS PDU even if status reporting was triggered several times while t-StatusProhibit was running, and submit it to lower layer.
- **Notes:** Valid normative paraphrase: 'shall' -> 'must'.
- **Verbatim Evidence:**
  - `EV-015` (`TS 38.322`, `Rel-17`, `cl.5.3.4`):
    ```text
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
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q015_Q-015_C2_MOD_WEAK` (`modality_weakening` | `calibration` | parent `Q-015` / `Q-015_C2`)
- **Draft Label:** `partially_supported` | **Source Group:** `ts38.322_cl5.3.4` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.5.3.4`
- **Claim Text:** When STATUS reporting is triggered and t-StatusProhibit is running, the receiving AM RLC entity may wait until the first transmission opportunity indicated by lower layer after t-StatusProhibit expires, construct a single STATUS PDU even if status reporting was triggered several times while t-StatusProhibit was running, and submit it to lower layer.
- **Notes:** Modality weakened from mandatory 'shall' to optional 'may' (specificity loss).
- **Verbatim Evidence:**
  - `EV-015` (`TS 38.322`, `Rel-17`, `cl.5.3.4`):
    ```text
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
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q015_Q-015_C2_NEG` (`negation_mismatch` | `calibration` | parent `Q-015` / `Q-015_C2`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.322_cl5.3.4` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.5.3.4`
- **Claim Text:** When STATUS reporting is triggered and t-StatusProhibit is running, the receiving AM RLC entity shall not wait until the first transmission opportunity indicated by lower layer after t-StatusProhibit expires, construct a single STATUS PDU even if status reporting was triggered several times while t-StatusProhibit was running, and submit it to lower layer.
- **Notes:** Polarity reversal via 'shall' -> 'shall not'.
- **Verbatim Evidence:**
  - `EV-015` (`TS 38.322`, `Rel-17`, `cl.5.3.4`):
    ```text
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
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q015_Q-015_C1_COND_OMIT` (`condition_omission` | `calibration` | parent `Q-015` / `Q-015_C1`)
- **Draft Label:** `partially_supported` | **Source Group:** `ts38.322_cl5.3.4` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.5.3.4`
- **Claim Text:** The receiving AM RLC entity shall construct a STATUS PDU and submit it to lower layer at the first transmission opportunity indicated by lower layer.
- **Notes:** Conditional antecedent omitted (unsupported generalization; verify label during human review).
- **Verbatim Evidence:**
  - `EV-015` (`TS 38.322`, `Rel-17`, `cl.5.3.4`):
    ```text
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
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q015_Q-015_C1_ELSE_RUN` (`else_branch_swap` | `calibration` | parent `Q-015` / `Q-015_C1`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.322_cl5.3.4` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.5.3.4`
- **Claim Text:** When STATUS reporting is triggered and t-StatusProhibit is running, the receiving AM RLC entity shall construct a STATUS PDU and submit it to lower layer at the first transmission opportunity indicated by lower layer.
- **Notes:** Branch condition flipped: 'not running' -> 'running'.
- **Verbatim Evidence:**
  - `EV-015` (`TS 38.322`, `Rel-17`, `cl.5.3.4`):
    ```text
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
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q015_Q-015_C2_COND_OMIT` (`condition_omission` | `calibration` | parent `Q-015` / `Q-015_C2`)
- **Draft Label:** `partially_supported` | **Source Group:** `ts38.322_cl5.3.4` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.5.3.4`
- **Claim Text:** The receiving AM RLC entity shall wait until the first transmission opportunity indicated by lower layer after t-StatusProhibit expires, construct a single STATUS PDU even if status reporting was triggered several times while t-StatusProhibit was running, and submit it to lower layer.
- **Notes:** Conditional antecedent omitted (unsupported generalization; verify label during human review).
- **Verbatim Evidence:**
  - `EV-015` (`TS 38.322`, `Rel-17`, `cl.5.3.4`):
    ```text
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
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q017_Q-017_C1_ORIG` (`none` | `calibration` | parent `Q-017` / `Q-017_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.322_cl6.2.3.3_cl7.2` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.6.2.3.3`
- **Claim Text:** For an AMD PDU, the configurable SN length is 12 bits or 18 bits.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-017_A` (`TS 38.322`, `Rel-17`, `cl.6.2.3.3`):
    ```text
    Length: 12 bits or 18 bits (configurable) for AMD PDU. 6 bits or 12 bits (configurable) for UMD PDU.
    The SN field indicates the sequence number of the corresponding RLC SDU. For RLC AM, the sequence number is incremented by one for every RLC SDU. For RLC UM, the sequence number is incremented by one for every segmented RLC SDU.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q017_Q-017_C2_ORIG` (`none` | `calibration` | parent `Q-017` / `Q-017_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.322_cl6.2.3.3_cl7.2` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.6.2.3.3`
- **Claim Text:** For an AM RLC entity, AM_Window_Size is 2048 when a 12-bit SN is used and 131072 when an 18-bit SN is used.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-017_B` (`TS 38.322`, `Rel-17`, `cl.7.2`):
    ```text
    a) AM_Window_Size
    This constant is used by both the transmitting side and the receiving side of each AM RLC entity. AM_Window_Size = 2048 when a 12 bit SN is used, AM_Window_Size = 131072 when an 18 bit SN is used.
    b) UM_Window_Size
    This constant is used by the receiving UM RLC entity to define SNs of those UMD SDUs that can be received without causing an advancement of the receiving window. UM_Window_Size = 32 when a 6 bit SN is configured, UM_Window_Size = 2048 when a 12 bit SN is configured.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q017_Q-017_C2_PARA_COND` (`paraphrase` | `calibration` | parent `Q-017` / `Q-017_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.322_cl6.2.3.3_cl7.2` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.6.2.3.3`
- **Claim Text:** For an AM RLC entity, AM_Window_Size is 2048 provided that a 12-bit SN is used and 131072 when an 18-bit SN is used.
- **Notes:** Valid conditional reformulation: 'when' -> 'provided that'.
- **Verbatim Evidence:**
  - `EV-017_B` (`TS 38.322`, `Rel-17`, `cl.7.2`):
    ```text
    a) AM_Window_Size
    This constant is used by both the transmitting side and the receiving side of each AM RLC entity. AM_Window_Size = 2048 when a 12 bit SN is used, AM_Window_Size = 131072 when an 18 bit SN is used.
    b) UM_Window_Size
    This constant is used by the receiving UM RLC entity to define SNs of those UMD SDUs that can be received without causing an advancement of the receiving window. UM_Window_Size = 32 when a 6 bit SN is configured, UM_Window_Size = 2048 when a 12 bit SN is configured.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q017_Q-017_C3_ORIG` (`none` | `calibration` | parent `Q-017` / `Q-017_C3`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.322_cl6.2.3.3_cl7.2` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.6.2.3.3`
- **Claim Text:** For a UMD PDU, the configurable SN length is 6 bits or 12 bits.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-017_A` (`TS 38.322`, `Rel-17`, `cl.6.2.3.3`):
    ```text
    Length: 12 bits or 18 bits (configurable) for AMD PDU. 6 bits or 12 bits (configurable) for UMD PDU.
    The SN field indicates the sequence number of the corresponding RLC SDU. For RLC AM, the sequence number is incremented by one for every RLC SDU. For RLC UM, the sequence number is incremented by one for every segmented RLC SDU.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q017_Q-017_C4_ORIG` (`none` | `calibration` | parent `Q-017` / `Q-017_C4`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.322_cl6.2.3.3_cl7.2` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.6.2.3.3`
- **Claim Text:** For a receiving UM RLC entity, UM_Window_Size is 32 when a 6-bit SN is configured and 2048 when a 12-bit SN is configured.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-017_B` (`TS 38.322`, `Rel-17`, `cl.7.2`):
    ```text
    a) AM_Window_Size
    This constant is used by both the transmitting side and the receiving side of each AM RLC entity. AM_Window_Size = 2048 when a 12 bit SN is used, AM_Window_Size = 131072 when an 18 bit SN is used.
    b) UM_Window_Size
    This constant is used by the receiving UM RLC entity to define SNs of those UMD SDUs that can be received without causing an advancement of the receiving window. UM_Window_Size = 32 when a 6 bit SN is configured, UM_Window_Size = 2048 when a 12 bit SN is configured.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q017_Q-017_C4_PARA_COND` (`paraphrase` | `calibration` | parent `Q-017` / `Q-017_C4`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.322_cl6.2.3.3_cl7.2` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.6.2.3.3`
- **Claim Text:** For a receiving UM RLC entity, UM_Window_Size is 32 provided that a 6-bit SN is configured and 2048 when a 12-bit SN is configured.
- **Notes:** Valid conditional reformulation: 'when' -> 'provided that'.
- **Verbatim Evidence:**
  - `EV-017_B` (`TS 38.322`, `Rel-17`, `cl.7.2`):
    ```text
    a) AM_Window_Size
    This constant is used by both the transmitting side and the receiving side of each AM RLC entity. AM_Window_Size = 2048 when a 12 bit SN is used, AM_Window_Size = 131072 when an 18 bit SN is used.
    b) UM_Window_Size
    This constant is used by the receiving UM RLC entity to define SNs of those UMD SDUs that can be received without causing an advancement of the receiving window. UM_Window_Size = 32 when a 6 bit SN is configured, UM_Window_Size = 2048 when a 12 bit SN is configured.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q017_Q-017_C1_PARA_DESC` (`paraphrase` | `calibration` | parent `Q-017` / `Q-017_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.322_cl6.2.3.3_cl7.2` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.6.2.3.3`
- **Claim Text:** Per the cited specification passage, for an AMD PDU, the configurable SN length is 12 bits or 18 bits.
- **Notes:** Valid descriptive paraphrase baseline.
- **Verbatim Evidence:**
  - `EV-017_A` (`TS 38.322`, `Rel-17`, `cl.6.2.3.3`):
    ```text
    Length: 12 bits or 18 bits (configurable) for AMD PDU. 6 bits or 12 bits (configurable) for UMD PDU.
    The SN field indicates the sequence number of the corresponding RLC SDU. For RLC AM, the sequence number is incremented by one for every RLC SDU. For RLC UM, the sequence number is incremented by one for every segmented RLC SDU.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q017_Q-017_C3_PARA_DESC` (`paraphrase` | `calibration` | parent `Q-017` / `Q-017_C3`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.322_cl6.2.3.3_cl7.2` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.6.2.3.3`
- **Claim Text:** Per the cited specification passage, for a UMD PDU, the configurable SN length is 6 bits or 12 bits.
- **Notes:** Valid descriptive paraphrase baseline.
- **Verbatim Evidence:**
  - `EV-017_A` (`TS 38.322`, `Rel-17`, `cl.6.2.3.3`):
    ```text
    Length: 12 bits or 18 bits (configurable) for AMD PDU. 6 bits or 12 bits (configurable) for UMD PDU.
    The SN field indicates the sequence number of the corresponding RLC SDU. For RLC AM, the sequence number is incremented by one for every RLC SDU. For RLC UM, the sequence number is incremented by one for every segmented RLC SDU.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q019_Q-019_C1_ORIG` (`none` | `calibration` | parent `Q-019` / `Q-019_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.331_cl4.2.2` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.4.2.2`
- **Claim Text:** In Rel-17 TS 38.331 clause 4.2.2, only SRB0 through SRB4 are defined, and SRB4 carries application layer measurement report information and can only be configured by the network after AS security activation.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-019_R17` (`TS 38.331`, `Rel-17`, `cl.4.2.2`):
    ```text
    "Signalling Radio Bearers" (SRBs) are defined as Radio Bearers (RBs) that are used only for the transmission of RRC and NAS messages. More specifically, the following SRBs are defined:
    -	SRB0 is for RRC messages using the CCCH logical channel (except SRB0 of L2 U2N Remote UE);
    -	SRB1 is for RRC messages (which may include a piggybacked NAS message) as well as for NAS messages prior to the establishment of SRB2, all using DCCH logical channel (except SRB1 of L2 U2N Remote UE);
    -	SRB2 is for NAS messages and for RRC messages which include logged measurement information, all using DCCH logical channel (except SRB2 of L2 U2N Remote UE). SRB2 has a lower priority than SRB1 and may be configured by the network after AS security activation;
    -	SRB3 is for specific RRC messages when UE is in (NG)EN-DC or NR-DC, all using DCCH logical channel;
    -	SRB4 is for RRC messages which include application layer measurement report information, all using DCCH logical channel. SRB4 has a lower priority than SRB1 and can only be configured by the network after AS security activation.
    In downlink, piggybacking of NAS messages is used only for one dependant (i.e. with joint success/failure) procedure: bearer establishment/modification/release. In uplink piggybacking of NAS message is used only for transferring the initial NAS message during connection setup and connection resume.
    NOTE 1:	The NAS messages transferred via SRB2 are also contained in RRC messages, which however do not include any RRC protocol control information.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q019_Q-019_C1_REL` (`release_mismatch` | `calibration` | parent `Q-019` / `Q-019_C1`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.331_cl4.2.2` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.4.2.2`
- **Claim Text:** In Rel-18 TS 38.331 clause 4.2.2, only SRB0 through SRB4 are defined, and SRB4 carries application layer measurement report information and can only be configured by the network after AS security activation.
- **Notes:** Release qualifier swapped to Rel-18 while mapped passage is Rel-17.
- **Verbatim Evidence:**
  - `EV-019_R17` (`TS 38.331`, `Rel-17`, `cl.4.2.2`):
    ```text
    "Signalling Radio Bearers" (SRBs) are defined as Radio Bearers (RBs) that are used only for the transmission of RRC and NAS messages. More specifically, the following SRBs are defined:
    -	SRB0 is for RRC messages using the CCCH logical channel (except SRB0 of L2 U2N Remote UE);
    -	SRB1 is for RRC messages (which may include a piggybacked NAS message) as well as for NAS messages prior to the establishment of SRB2, all using DCCH logical channel (except SRB1 of L2 U2N Remote UE);
    -	SRB2 is for NAS messages and for RRC messages which include logged measurement information, all using DCCH logical channel (except SRB2 of L2 U2N Remote UE). SRB2 has a lower priority than SRB1 and may be configured by the network after AS security activation;
    -	SRB3 is for specific RRC messages when UE is in (NG)EN-DC or NR-DC, all using DCCH logical channel;
    -	SRB4 is for RRC messages which include application layer measurement report information, all using DCCH logical channel. SRB4 has a lower priority than SRB1 and can only be configured by the network after AS security activation.
    In downlink, piggybacking of NAS messages is used only for one dependant (i.e. with joint success/failure) procedure: bearer establishment/modification/release. In uplink piggybacking of NAS message is used only for transferring the initial NAS message during connection setup and connection resume.
    NOTE 1:	The NAS messages transferred via SRB2 are also contained in RRC messages, which however do not include any RRC protocol control information.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q019_Q-019_C2_ORIG` (`none` | `calibration` | parent `Q-019` / `Q-019_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.331_cl4.2.2` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.4.2.2`
- **Claim Text:** In Rel-18 TS 38.331 clause 4.2.2, SRB5 is additionally defined for RRC messages including application layer measurement report information using the DCCH logical channel.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-019_R18` (`TS 38.331`, `Rel-18`, `cl.4.2.2`):
    ```text
    "Signalling Radio Bearers" (SRBs) are defined as Radio Bearers (RBs) that are used only for the transmission of RRC and NAS messages. More specifically, the following SRBs are defined:
    -	SRB0 is for RRC messages using the CCCH logical channel (except SRB0 of L2 U2N Remote UE);
    -	SRB1 is for RRC messages (which may include a piggybacked NAS message) as well as for NAS messages prior to the establishment of SRB2, all using DCCH logical channel (except SRB1 of L2 U2N Remote UE);
    -	SRB2 is for NAS messages and for RRC messages which include logged measurement information, all using DCCH logical channel (except SRB2 of L2 U2N Remote UE). SRB2 has a lower priority than SRB1 and may be configured by the network after AS security activation;
    -	SRB3 is for specific RRC messages when UE is in (NG)EN-DC or NR-DC, all using DCCH logical channel;
    -	SRB4 is for RRC messages which include application layer measurement report information, all using DCCH logical channel. SRB4 has a lower priority than SRB1 and can only be configured by the network after AS security activation.
    -	SRB5 is for RRC messages which include application layer measurement report information, all using DCCH logical channel. SRB5 has a lower priority than SRB1 and SRB3 and can only be configured by the SN serving the SCG when the UE is in NR-DC, after AS security activation.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q019_Q-019_C2_REL` (`release_mismatch` | `calibration` | parent `Q-019` / `Q-019_C2`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.331_cl4.2.2` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.4.2.2`
- **Claim Text:** In Rel-17 TS 38.331 clause 4.2.2, SRB5 is additionally defined for RRC messages including application layer measurement report information using the DCCH logical channel.
- **Notes:** Release qualifier swapped to Rel-17 while mapped passage is Rel-18.
- **Verbatim Evidence:**
  - `EV-019_R18` (`TS 38.331`, `Rel-18`, `cl.4.2.2`):
    ```text
    "Signalling Radio Bearers" (SRBs) are defined as Radio Bearers (RBs) that are used only for the transmission of RRC and NAS messages. More specifically, the following SRBs are defined:
    -	SRB0 is for RRC messages using the CCCH logical channel (except SRB0 of L2 U2N Remote UE);
    -	SRB1 is for RRC messages (which may include a piggybacked NAS message) as well as for NAS messages prior to the establishment of SRB2, all using DCCH logical channel (except SRB1 of L2 U2N Remote UE);
    -	SRB2 is for NAS messages and for RRC messages which include logged measurement information, all using DCCH logical channel (except SRB2 of L2 U2N Remote UE). SRB2 has a lower priority than SRB1 and may be configured by the network after AS security activation;
    -	SRB3 is for specific RRC messages when UE is in (NG)EN-DC or NR-DC, all using DCCH logical channel;
    -	SRB4 is for RRC messages which include application layer measurement report information, all using DCCH logical channel. SRB4 has a lower priority than SRB1 and can only be configured by the network after AS security activation.
    -	SRB5 is for RRC messages which include application layer measurement report information, all using DCCH logical channel. SRB5 has a lower priority than SRB1 and SRB3 and can only be configured by the SN serving the SCG when the UE is in NR-DC, after AS security activation.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q019_Q-019_C3_ORIG` (`none` | `calibration` | parent `Q-019` / `Q-019_C3`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.331_cl4.2.2` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.4.2.2`
- **Claim Text:** In Rel-18 TS 38.331 clause 4.2.2, SRB5 can only be configured by the SN serving the SCG when the UE is in NR-DC, after AS security activation.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-019_R18` (`TS 38.331`, `Rel-18`, `cl.4.2.2`):
    ```text
    "Signalling Radio Bearers" (SRBs) are defined as Radio Bearers (RBs) that are used only for the transmission of RRC and NAS messages. More specifically, the following SRBs are defined:
    -	SRB0 is for RRC messages using the CCCH logical channel (except SRB0 of L2 U2N Remote UE);
    -	SRB1 is for RRC messages (which may include a piggybacked NAS message) as well as for NAS messages prior to the establishment of SRB2, all using DCCH logical channel (except SRB1 of L2 U2N Remote UE);
    -	SRB2 is for NAS messages and for RRC messages which include logged measurement information, all using DCCH logical channel (except SRB2 of L2 U2N Remote UE). SRB2 has a lower priority than SRB1 and may be configured by the network after AS security activation;
    -	SRB3 is for specific RRC messages when UE is in (NG)EN-DC or NR-DC, all using DCCH logical channel;
    -	SRB4 is for RRC messages which include application layer measurement report information, all using DCCH logical channel. SRB4 has a lower priority than SRB1 and can only be configured by the network after AS security activation.
    -	SRB5 is for RRC messages which include application layer measurement report information, all using DCCH logical channel. SRB5 has a lower priority than SRB1 and SRB3 and can only be configured by the SN serving the SCG when the UE is in NR-DC, after AS security activation.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q019_Q-019_C3_PARA_COND` (`paraphrase` | `calibration` | parent `Q-019` / `Q-019_C3`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.331_cl4.2.2` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.4.2.2`
- **Claim Text:** In Rel-18 TS 38.331 clause 4.2.2, SRB5 can only be configured by the SN serving the SCG provided that the UE is in NR-DC, after AS security activation.
- **Notes:** Valid conditional reformulation: 'when' -> 'provided that'.
- **Verbatim Evidence:**
  - `EV-019_R18` (`TS 38.331`, `Rel-18`, `cl.4.2.2`):
    ```text
    "Signalling Radio Bearers" (SRBs) are defined as Radio Bearers (RBs) that are used only for the transmission of RRC and NAS messages. More specifically, the following SRBs are defined:
    -	SRB0 is for RRC messages using the CCCH logical channel (except SRB0 of L2 U2N Remote UE);
    -	SRB1 is for RRC messages (which may include a piggybacked NAS message) as well as for NAS messages prior to the establishment of SRB2, all using DCCH logical channel (except SRB1 of L2 U2N Remote UE);
    -	SRB2 is for NAS messages and for RRC messages which include logged measurement information, all using DCCH logical channel (except SRB2 of L2 U2N Remote UE). SRB2 has a lower priority than SRB1 and may be configured by the network after AS security activation;
    -	SRB3 is for specific RRC messages when UE is in (NG)EN-DC or NR-DC, all using DCCH logical channel;
    -	SRB4 is for RRC messages which include application layer measurement report information, all using DCCH logical channel. SRB4 has a lower priority than SRB1 and can only be configured by the network after AS security activation.
    -	SRB5 is for RRC messages which include application layer measurement report information, all using DCCH logical channel. SRB5 has a lower priority than SRB1 and SRB3 and can only be configured by the SN serving the SCG when the UE is in NR-DC, after AS security activation.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q019_Q-019_C3_ENT` (`entity_mismatch` | `calibration` | parent `Q-019` / `Q-019_C3`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.331_cl4.2.2` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.4.2.2`
- **Claim Text:** In Rel-18 TS 38.331 clause 4.2.2, SRB5 can only be configured by the SN serving the SCG when the gNB is in NR-DC, after AS security activation.
- **Notes:** Protocol entity substitution: UE -> gNB.
- **Verbatim Evidence:**
  - `EV-019_R18` (`TS 38.331`, `Rel-18`, `cl.4.2.2`):
    ```text
    "Signalling Radio Bearers" (SRBs) are defined as Radio Bearers (RBs) that are used only for the transmission of RRC and NAS messages. More specifically, the following SRBs are defined:
    -	SRB0 is for RRC messages using the CCCH logical channel (except SRB0 of L2 U2N Remote UE);
    -	SRB1 is for RRC messages (which may include a piggybacked NAS message) as well as for NAS messages prior to the establishment of SRB2, all using DCCH logical channel (except SRB1 of L2 U2N Remote UE);
    -	SRB2 is for NAS messages and for RRC messages which include logged measurement information, all using DCCH logical channel (except SRB2 of L2 U2N Remote UE). SRB2 has a lower priority than SRB1 and may be configured by the network after AS security activation;
    -	SRB3 is for specific RRC messages when UE is in (NG)EN-DC or NR-DC, all using DCCH logical channel;
    -	SRB4 is for RRC messages which include application layer measurement report information, all using DCCH logical channel. SRB4 has a lower priority than SRB1 and can only be configured by the network after AS security activation.
    -	SRB5 is for RRC messages which include application layer measurement report information, all using DCCH logical channel. SRB5 has a lower priority than SRB1 and SRB3 and can only be configured by the SN serving the SCG when the UE is in NR-DC, after AS security activation.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q019_Q-019_C3_REL` (`release_mismatch` | `calibration` | parent `Q-019` / `Q-019_C3`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.331_cl4.2.2` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.4.2.2`
- **Claim Text:** In Rel-17 TS 38.331 clause 4.2.2, SRB5 can only be configured by the SN serving the SCG when the UE is in NR-DC, after AS security activation.
- **Notes:** Release qualifier swapped to Rel-17 while mapped passage is Rel-18.
- **Verbatim Evidence:**
  - `EV-019_R18` (`TS 38.331`, `Rel-18`, `cl.4.2.2`):
    ```text
    "Signalling Radio Bearers" (SRBs) are defined as Radio Bearers (RBs) that are used only for the transmission of RRC and NAS messages. More specifically, the following SRBs are defined:
    -	SRB0 is for RRC messages using the CCCH logical channel (except SRB0 of L2 U2N Remote UE);
    -	SRB1 is for RRC messages (which may include a piggybacked NAS message) as well as for NAS messages prior to the establishment of SRB2, all using DCCH logical channel (except SRB1 of L2 U2N Remote UE);
    -	SRB2 is for NAS messages and for RRC messages which include logged measurement information, all using DCCH logical channel (except SRB2 of L2 U2N Remote UE). SRB2 has a lower priority than SRB1 and may be configured by the network after AS security activation;
    -	SRB3 is for specific RRC messages when UE is in (NG)EN-DC or NR-DC, all using DCCH logical channel;
    -	SRB4 is for RRC messages which include application layer measurement report information, all using DCCH logical channel. SRB4 has a lower priority than SRB1 and can only be configured by the network after AS security activation.
    -	SRB5 is for RRC messages which include application layer measurement report information, all using DCCH logical channel. SRB5 has a lower priority than SRB1 and SRB3 and can only be configured by the SN serving the SCG when the UE is in NR-DC, after AS security activation.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q019_Q-019_C2_PARA_DESC` (`paraphrase` | `calibration` | parent `Q-019` / `Q-019_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.331_cl4.2.2` | **Spec/Rel/Clause:** `TS 38.331` / `Rel-17` / `cl.4.2.2`
- **Claim Text:** Per the cited specification passage, in Rel-18 TS 38.331 clause 4.2.2, SRB5 is additionally defined for RRC messages including application layer measurement report information using the DCCH logical channel.
- **Notes:** Valid descriptive paraphrase baseline.
- **Verbatim Evidence:**
  - `EV-019_R18` (`TS 38.331`, `Rel-18`, `cl.4.2.2`):
    ```text
    "Signalling Radio Bearers" (SRBs) are defined as Radio Bearers (RBs) that are used only for the transmission of RRC and NAS messages. More specifically, the following SRBs are defined:
    -	SRB0 is for RRC messages using the CCCH logical channel (except SRB0 of L2 U2N Remote UE);
    -	SRB1 is for RRC messages (which may include a piggybacked NAS message) as well as for NAS messages prior to the establishment of SRB2, all using DCCH logical channel (except SRB1 of L2 U2N Remote UE);
    -	SRB2 is for NAS messages and for RRC messages which include logged measurement information, all using DCCH logical channel (except SRB2 of L2 U2N Remote UE). SRB2 has a lower priority than SRB1 and may be configured by the network after AS security activation;
    -	SRB3 is for specific RRC messages when UE is in (NG)EN-DC or NR-DC, all using DCCH logical channel;
    -	SRB4 is for RRC messages which include application layer measurement report information, all using DCCH logical channel. SRB4 has a lower priority than SRB1 and can only be configured by the network after AS security activation.
    -	SRB5 is for RRC messages which include application layer measurement report information, all using DCCH logical channel. SRB5 has a lower priority than SRB1 and SRB3 and can only be configured by the SN serving the SCG when the UE is in NR-DC, after AS security activation.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q035_Q-035_C1_ORIG` (`none` | `calibration` | parent `Q-035` / `Q-035_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.321_cl5.18.34` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-18` / `cl.5.18.34`
- **Claim Text:** PSI-based SDU discard is initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-035` (`TS 38.321`, `Rel-18`, `cl.5.18.34`):
    ```text
    The network activates and deactivates PSI-based SDU discard by sending the PSI-Based SDU Discard Activation/Deactivation MAC CE described in clause 6.1.3.73. The PSI-based SDU discard is initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
    The MAC entity shall for each DRB configured with discardTimerForLowImportance:
    1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received activating the PSI-based SDU discard for the DRB:
    2>	indicate the activation of the PSI-based SDU discard for the DRB to upper-layers.
    1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received deactivating the PSI-based SDU discard for the DRB:
    2>	indicate the deactivation of the PSI-based SDU discard for the DRB to upper-layers.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q035_Q-035_C2_ORIG` (`none` | `calibration` | parent `Q-035` / `Q-035_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.321_cl5.18.34` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-18` / `cl.5.18.34`
- **Claim Text:** For each DRB configured with discardTimerForLowImportance, if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received activating PSI-based SDU discard for the DRB, the MAC entity shall indicate the activation of PSI-based SDU discard for the DRB to upper layers.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-035` (`TS 38.321`, `Rel-18`, `cl.5.18.34`):
    ```text
    The network activates and deactivates PSI-based SDU discard by sending the PSI-Based SDU Discard Activation/Deactivation MAC CE described in clause 6.1.3.73. The PSI-based SDU discard is initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
    The MAC entity shall for each DRB configured with discardTimerForLowImportance:
    1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received activating the PSI-based SDU discard for the DRB:
    2>	indicate the activation of the PSI-based SDU discard for the DRB to upper-layers.
    1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received deactivating the PSI-based SDU discard for the DRB:
    2>	indicate the deactivation of the PSI-based SDU discard for the DRB to upper-layers.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q035_Q-035_C2_PARA_MOD` (`paraphrase` | `calibration` | parent `Q-035` / `Q-035_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.321_cl5.18.34` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-18` / `cl.5.18.34`
- **Claim Text:** For each DRB configured with discardTimerForLowImportance, if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received activating PSI-based SDU discard for the DRB, the MAC entity must indicate the activation of PSI-based SDU discard for the DRB to upper layers.
- **Notes:** Valid normative paraphrase: 'shall' -> 'must'.
- **Verbatim Evidence:**
  - `EV-035` (`TS 38.321`, `Rel-18`, `cl.5.18.34`):
    ```text
    The network activates and deactivates PSI-based SDU discard by sending the PSI-Based SDU Discard Activation/Deactivation MAC CE described in clause 6.1.3.73. The PSI-based SDU discard is initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
    The MAC entity shall for each DRB configured with discardTimerForLowImportance:
    1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received activating the PSI-based SDU discard for the DRB:
    2>	indicate the activation of the PSI-based SDU discard for the DRB to upper-layers.
    1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received deactivating the PSI-based SDU discard for the DRB:
    2>	indicate the deactivation of the PSI-based SDU discard for the DRB to upper-layers.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q035_Q-035_C2_MOD_WEAK` (`modality_weakening` | `calibration` | parent `Q-035` / `Q-035_C2`)
- **Draft Label:** `partially_supported` | **Source Group:** `ts38.321_cl5.18.34` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-18` / `cl.5.18.34`
- **Claim Text:** For each DRB configured with discardTimerForLowImportance, if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received activating PSI-based SDU discard for the DRB, the MAC entity may indicate the activation of PSI-based SDU discard for the DRB to upper layers.
- **Notes:** Modality weakened from mandatory 'shall' to optional 'may' (specificity loss).
- **Verbatim Evidence:**
  - `EV-035` (`TS 38.321`, `Rel-18`, `cl.5.18.34`):
    ```text
    The network activates and deactivates PSI-based SDU discard by sending the PSI-Based SDU Discard Activation/Deactivation MAC CE described in clause 6.1.3.73. The PSI-based SDU discard is initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
    The MAC entity shall for each DRB configured with discardTimerForLowImportance:
    1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received activating the PSI-based SDU discard for the DRB:
    2>	indicate the activation of the PSI-based SDU discard for the DRB to upper-layers.
    1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received deactivating the PSI-based SDU discard for the DRB:
    2>	indicate the deactivation of the PSI-based SDU discard for the DRB to upper-layers.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q035_Q-035_C2_NEG` (`negation_mismatch` | `calibration` | parent `Q-035` / `Q-035_C2`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.321_cl5.18.34` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-18` / `cl.5.18.34`
- **Claim Text:** For each DRB configured with discardTimerForLowImportance, if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received activating PSI-based SDU discard for the DRB, the MAC entity shall not indicate the activation of PSI-based SDU discard for the DRB to upper layers.
- **Notes:** Polarity reversal via 'shall' -> 'shall not'.
- **Verbatim Evidence:**
  - `EV-035` (`TS 38.321`, `Rel-18`, `cl.5.18.34`):
    ```text
    The network activates and deactivates PSI-based SDU discard by sending the PSI-Based SDU Discard Activation/Deactivation MAC CE described in clause 6.1.3.73. The PSI-based SDU discard is initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
    The MAC entity shall for each DRB configured with discardTimerForLowImportance:
    1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received activating the PSI-based SDU discard for the DRB:
    2>	indicate the activation of the PSI-based SDU discard for the DRB to upper-layers.
    1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received deactivating the PSI-based SDU discard for the DRB:
    2>	indicate the deactivation of the PSI-based SDU discard for the DRB to upper-layers.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q035_Q-035_C3_ORIG` (`none` | `calibration` | parent `Q-035` / `Q-035_C3`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.321_cl5.18.34` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-18` / `cl.5.18.34`
- **Claim Text:** For each DRB configured with discardTimerForLowImportance, if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received deactivating PSI-based SDU discard for the DRB, the MAC entity shall indicate the deactivation of PSI-based SDU discard for the DRB to upper layers.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-035` (`TS 38.321`, `Rel-18`, `cl.5.18.34`):
    ```text
    The network activates and deactivates PSI-based SDU discard by sending the PSI-Based SDU Discard Activation/Deactivation MAC CE described in clause 6.1.3.73. The PSI-based SDU discard is initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
    The MAC entity shall for each DRB configured with discardTimerForLowImportance:
    1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received activating the PSI-based SDU discard for the DRB:
    2>	indicate the activation of the PSI-based SDU discard for the DRB to upper-layers.
    1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received deactivating the PSI-based SDU discard for the DRB:
    2>	indicate the deactivation of the PSI-based SDU discard for the DRB to upper-layers.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q035_Q-035_C3_PARA_MOD` (`paraphrase` | `calibration` | parent `Q-035` / `Q-035_C3`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.321_cl5.18.34` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-18` / `cl.5.18.34`
- **Claim Text:** For each DRB configured with discardTimerForLowImportance, if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received deactivating PSI-based SDU discard for the DRB, the MAC entity must indicate the deactivation of PSI-based SDU discard for the DRB to upper layers.
- **Notes:** Valid normative paraphrase: 'shall' -> 'must'.
- **Verbatim Evidence:**
  - `EV-035` (`TS 38.321`, `Rel-18`, `cl.5.18.34`):
    ```text
    The network activates and deactivates PSI-based SDU discard by sending the PSI-Based SDU Discard Activation/Deactivation MAC CE described in clause 6.1.3.73. The PSI-based SDU discard is initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
    The MAC entity shall for each DRB configured with discardTimerForLowImportance:
    1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received activating the PSI-based SDU discard for the DRB:
    2>	indicate the activation of the PSI-based SDU discard for the DRB to upper-layers.
    1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received deactivating the PSI-based SDU discard for the DRB:
    2>	indicate the deactivation of the PSI-based SDU discard for the DRB to upper-layers.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q035_Q-035_C3_MOD_WEAK` (`modality_weakening` | `calibration` | parent `Q-035` / `Q-035_C3`)
- **Draft Label:** `partially_supported` | **Source Group:** `ts38.321_cl5.18.34` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-18` / `cl.5.18.34`
- **Claim Text:** For each DRB configured with discardTimerForLowImportance, if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received deactivating PSI-based SDU discard for the DRB, the MAC entity may indicate the deactivation of PSI-based SDU discard for the DRB to upper layers.
- **Notes:** Modality weakened from mandatory 'shall' to optional 'may' (specificity loss).
- **Verbatim Evidence:**
  - `EV-035` (`TS 38.321`, `Rel-18`, `cl.5.18.34`):
    ```text
    The network activates and deactivates PSI-based SDU discard by sending the PSI-Based SDU Discard Activation/Deactivation MAC CE described in clause 6.1.3.73. The PSI-based SDU discard is initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
    The MAC entity shall for each DRB configured with discardTimerForLowImportance:
    1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received activating the PSI-based SDU discard for the DRB:
    2>	indicate the activation of the PSI-based SDU discard for the DRB to upper-layers.
    1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received deactivating the PSI-based SDU discard for the DRB:
    2>	indicate the deactivation of the PSI-based SDU discard for the DRB to upper-layers.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q035_Q-035_C3_NEG` (`negation_mismatch` | `calibration` | parent `Q-035` / `Q-035_C3`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.321_cl5.18.34` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-18` / `cl.5.18.34`
- **Claim Text:** For each DRB configured with discardTimerForLowImportance, if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received deactivating PSI-based SDU discard for the DRB, the MAC entity shall not indicate the deactivation of PSI-based SDU discard for the DRB to upper layers.
- **Notes:** Polarity reversal via 'shall' -> 'shall not'.
- **Verbatim Evidence:**
  - `EV-035` (`TS 38.321`, `Rel-18`, `cl.5.18.34`):
    ```text
    The network activates and deactivates PSI-based SDU discard by sending the PSI-Based SDU Discard Activation/Deactivation MAC CE described in clause 6.1.3.73. The PSI-based SDU discard is initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
    The MAC entity shall for each DRB configured with discardTimerForLowImportance:
    1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received activating the PSI-based SDU discard for the DRB:
    2>	indicate the activation of the PSI-based SDU discard for the DRB to upper-layers.
    1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received deactivating the PSI-based SDU discard for the DRB:
    2>	indicate the deactivation of the PSI-based SDU discard for the DRB to upper-layers.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q035_Q-035_C1_PARA_DESC` (`paraphrase` | `calibration` | parent `Q-035` / `Q-035_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.321_cl5.18.34` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-18` / `cl.5.18.34`
- **Claim Text:** Per the cited specification passage, pSI-based SDU discard is initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
- **Notes:** Valid descriptive paraphrase baseline.
- **Verbatim Evidence:**
  - `EV-035` (`TS 38.321`, `Rel-18`, `cl.5.18.34`):
    ```text
    The network activates and deactivates PSI-based SDU discard by sending the PSI-Based SDU Discard Activation/Deactivation MAC CE described in clause 6.1.3.73. The PSI-based SDU discard is initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
    The MAC entity shall for each DRB configured with discardTimerForLowImportance:
    1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received activating the PSI-based SDU discard for the DRB:
    2>	indicate the activation of the PSI-based SDU discard for the DRB to upper-layers.
    1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received deactivating the PSI-based SDU discard for the DRB:
    2>	indicate the deactivation of the PSI-based SDU discard for the DRB to upper-layers.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q035_Q-035_C2_COND_OMIT` (`condition_omission` | `calibration` | parent `Q-035` / `Q-035_C2`)
- **Draft Label:** `partially_supported` | **Source Group:** `ts38.321_cl5.18.34` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-18` / `cl.5.18.34`
- **Claim Text:** The MAC entity shall indicate the activation of PSI-based SDU discard for the DRB to upper layers.
- **Notes:** Conditional antecedent omitted (unsupported generalization; verify label during human review).
- **Verbatim Evidence:**
  - `EV-035` (`TS 38.321`, `Rel-18`, `cl.5.18.34`):
    ```text
    The network activates and deactivates PSI-based SDU discard by sending the PSI-Based SDU Discard Activation/Deactivation MAC CE described in clause 6.1.3.73. The PSI-based SDU discard is initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
    The MAC entity shall for each DRB configured with discardTimerForLowImportance:
    1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received activating the PSI-based SDU discard for the DRB:
    2>	indicate the activation of the PSI-based SDU discard for the DRB to upper-layers.
    1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received deactivating the PSI-based SDU discard for the DRB:
    2>	indicate the deactivation of the PSI-based SDU discard for the DRB to upper-layers.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q035_Q-035_C3_COND_OMIT` (`condition_omission` | `calibration` | parent `Q-035` / `Q-035_C3`)
- **Draft Label:** `partially_supported` | **Source Group:** `ts38.321_cl5.18.34` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-18` / `cl.5.18.34`
- **Claim Text:** The MAC entity shall indicate the deactivation of PSI-based SDU discard for the DRB to upper layers.
- **Notes:** Conditional antecedent omitted (unsupported generalization; verify label during human review).
- **Verbatim Evidence:**
  - `EV-035` (`TS 38.321`, `Rel-18`, `cl.5.18.34`):
    ```text
    The network activates and deactivates PSI-based SDU discard by sending the PSI-Based SDU Discard Activation/Deactivation MAC CE described in clause 6.1.3.73. The PSI-based SDU discard is initially deactivated upon (re-)configuration by upper layers and after reconfiguration with sync.
    The MAC entity shall for each DRB configured with discardTimerForLowImportance:
    1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received activating the PSI-based SDU discard for the DRB:
    2>	indicate the activation of the PSI-based SDU discard for the DRB to upper-layers.
    1>	if a PSI-Based SDU Discard Activation/Deactivation MAC CE is received deactivating the PSI-based SDU discard for the DRB:
    2>	indicate the deactivation of the PSI-based SDU discard for the DRB to upper-layers.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q039_Q-039_C1_ORIG` (`none` | `calibration` | parent `Q-039` / `Q-039_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.212_cl7.3.1.3.10_ts38.213_cl11.5` | **Spec/Rel/Clause:** `TS 38.212` / `Rel-18` / `cl.7.3.1.3.10`
- **Claim Text:** In DCI format 2_9 (CRC scrambled by cellDTRX-RNTI), for each configured serving-cell block, the Cell DTX/DRX indication field is 2 bits when cellDTX-DRX-L1activation is configured and cellDTX-DRX-ConfigType is configured to dtxdrx (MSB corresponding to cell DTX configuration and LSB to cell DRX configuration), 1 bit when cellDTX-DRX-L1activation is configured and cellDTX-DRX-ConfigType is configured to either dtx or drx, and 0 bits otherwise.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-039_212` (`TS 38.212`, `Rel-18`, `cl.7.3.1.3.10`):
    ```text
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
    ```
  - `EV-039_213A` (`TS 38.213`, `Rel-18`, `cl.11.5`):
    ```text
    A UE configured for operation on a serving cell according to one or both of a cell DTX operation and a cell DRX operation by cellDTRX-DCI-Config for the serving cell [11, TS 38.321], can be additionally provided by dci-Format2-9 a Type3-PDCCH CSS set to monitor PDCCH for detection of DCI format 2_9 as described in clause 10.1 during Active Time [11, TS 38.321], and a location in DCI format 2_9 by positionInDCI-cellDTRX of a cell DTX/DRX indication field for the serving cell and/or a NES-mode indication field for the PCell
    -	if the UE is configured with both cell DTX operation and cell DRX operation for the serving cell and if cellDTX-DRX-L1activation is provided, the cell DTX/DRX indication field includes two bits where the first bit indicates the cell DTX operation and the second bit indicates the cell DRX operation
    -	if the UE is configured with only one of the cell DTX operation and cell DRX operation for the serving cell and if cellDTX-DRX-L1activation is provided, the cell DTX/DRX indication field includes one bit indicating one of the cell DTX operation and cell DRX operation, respectively, for the serving cell
    -	a '0' value for a bit of the cell DTX/DRX indication field indicates deactivation of cell DTX or of cell DRX
    -	a '1' value for a bit of the cell DTX/DRX indication field indicates activation of cell DTX or of cell DRX
    -	if the serving cell is configured with a SUL carrier, the cell DTX/DRX indication field indication for activation or deactivation of cell DRX applies to both the UL carrier and the SUL carrier
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q039_Q-039_C1_PARA_COND` (`paraphrase` | `calibration` | parent `Q-039` / `Q-039_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.212_cl7.3.1.3.10_ts38.213_cl11.5` | **Spec/Rel/Clause:** `TS 38.212` / `Rel-18` / `cl.7.3.1.3.10`
- **Claim Text:** In DCI format 2_9 (CRC scrambled by cellDTRX-RNTI), for each configured serving-cell block, the Cell DTX/DRX indication field is 2 bits provided that cellDTX-DRX-L1activation is configured and cellDTX-DRX-ConfigType is configured to dtxdrx (MSB corresponding to cell DTX configuration and LSB to cell DRX configuration), 1 bit when cellDTX-DRX-L1activation is configured and cellDTX-DRX-ConfigType is configured to either dtx or drx, and 0 bits otherwise.
- **Notes:** Valid conditional reformulation: 'when' -> 'provided that'.
- **Verbatim Evidence:**
  - `EV-039_212` (`TS 38.212`, `Rel-18`, `cl.7.3.1.3.10`):
    ```text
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
    ```
  - `EV-039_213A` (`TS 38.213`, `Rel-18`, `cl.11.5`):
    ```text
    A UE configured for operation on a serving cell according to one or both of a cell DTX operation and a cell DRX operation by cellDTRX-DCI-Config for the serving cell [11, TS 38.321], can be additionally provided by dci-Format2-9 a Type3-PDCCH CSS set to monitor PDCCH for detection of DCI format 2_9 as described in clause 10.1 during Active Time [11, TS 38.321], and a location in DCI format 2_9 by positionInDCI-cellDTRX of a cell DTX/DRX indication field for the serving cell and/or a NES-mode indication field for the PCell
    -	if the UE is configured with both cell DTX operation and cell DRX operation for the serving cell and if cellDTX-DRX-L1activation is provided, the cell DTX/DRX indication field includes two bits where the first bit indicates the cell DTX operation and the second bit indicates the cell DRX operation
    -	if the UE is configured with only one of the cell DTX operation and cell DRX operation for the serving cell and if cellDTX-DRX-L1activation is provided, the cell DTX/DRX indication field includes one bit indicating one of the cell DTX operation and cell DRX operation, respectively, for the serving cell
    -	a '0' value for a bit of the cell DTX/DRX indication field indicates deactivation of cell DTX or of cell DRX
    -	a '1' value for a bit of the cell DTX/DRX indication field indicates activation of cell DTX or of cell DRX
    -	if the serving cell is configured with a SUL carrier, the cell DTX/DRX indication field indication for activation or deactivation of cell DRX applies to both the UL carrier and the SUL carrier
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q039_Q-039_C2_ORIG` (`none` | `calibration` | parent `Q-039` / `Q-039_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.212_cl7.3.1.3.10_ts38.213_cl11.5` | **Spec/Rel/Clause:** `TS 38.212` / `Rel-18` / `cl.7.3.1.3.10`
- **Claim Text:** In the cell DTX/DRX indication field of DCI format 2_9, a '0' bit value indicates deactivation and a '1' bit value indicates activation of cell DTX or cell DRX.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-039_213A` (`TS 38.213`, `Rel-18`, `cl.11.5`):
    ```text
    A UE configured for operation on a serving cell according to one or both of a cell DTX operation and a cell DRX operation by cellDTRX-DCI-Config for the serving cell [11, TS 38.321], can be additionally provided by dci-Format2-9 a Type3-PDCCH CSS set to monitor PDCCH for detection of DCI format 2_9 as described in clause 10.1 during Active Time [11, TS 38.321], and a location in DCI format 2_9 by positionInDCI-cellDTRX of a cell DTX/DRX indication field for the serving cell and/or a NES-mode indication field for the PCell
    -	if the UE is configured with both cell DTX operation and cell DRX operation for the serving cell and if cellDTX-DRX-L1activation is provided, the cell DTX/DRX indication field includes two bits where the first bit indicates the cell DTX operation and the second bit indicates the cell DRX operation
    -	if the UE is configured with only one of the cell DTX operation and cell DRX operation for the serving cell and if cellDTX-DRX-L1activation is provided, the cell DTX/DRX indication field includes one bit indicating one of the cell DTX operation and cell DRX operation, respectively, for the serving cell
    -	a '0' value for a bit of the cell DTX/DRX indication field indicates deactivation of cell DTX or of cell DRX
    -	a '1' value for a bit of the cell DTX/DRX indication field indicates activation of cell DTX or of cell DRX
    -	if the serving cell is configured with a SUL carrier, the cell DTX/DRX indication field indication for activation or deactivation of cell DRX applies to both the UL carrier and the SUL carrier
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q039_Q-039_C3_ORIG` (`none` | `calibration` | parent `Q-039` / `Q-039_C3`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.212_cl7.3.1.3.10_ts38.213_cl11.5` | **Spec/Rel/Clause:** `TS 38.212` / `Rel-18` / `cl.7.3.1.3.10`
- **Claim Text:** If a serving cell is configured with a SUL carrier, the cell DTX/DRX indication field indication for activation or deactivation of cell DRX applies to both the UL carrier and the SUL carrier.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-039_213A` (`TS 38.213`, `Rel-18`, `cl.11.5`):
    ```text
    A UE configured for operation on a serving cell according to one or both of a cell DTX operation and a cell DRX operation by cellDTRX-DCI-Config for the serving cell [11, TS 38.321], can be additionally provided by dci-Format2-9 a Type3-PDCCH CSS set to monitor PDCCH for detection of DCI format 2_9 as described in clause 10.1 during Active Time [11, TS 38.321], and a location in DCI format 2_9 by positionInDCI-cellDTRX of a cell DTX/DRX indication field for the serving cell and/or a NES-mode indication field for the PCell
    -	if the UE is configured with both cell DTX operation and cell DRX operation for the serving cell and if cellDTX-DRX-L1activation is provided, the cell DTX/DRX indication field includes two bits where the first bit indicates the cell DTX operation and the second bit indicates the cell DRX operation
    -	if the UE is configured with only one of the cell DTX operation and cell DRX operation for the serving cell and if cellDTX-DRX-L1activation is provided, the cell DTX/DRX indication field includes one bit indicating one of the cell DTX operation and cell DRX operation, respectively, for the serving cell
    -	a '0' value for a bit of the cell DTX/DRX indication field indicates deactivation of cell DTX or of cell DRX
    -	a '1' value for a bit of the cell DTX/DRX indication field indicates activation of cell DTX or of cell DRX
    -	if the serving cell is configured with a SUL carrier, the cell DTX/DRX indication field indication for activation or deactivation of cell DRX applies to both the UL carrier and the SUL carrier
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q039_Q-039_C4_ORIG` (`none` | `calibration` | parent `Q-039` / `Q-039_C4`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.212_cl7.3.1.3.10_ts38.213_cl11.5` | **Spec/Rel/Clause:** `TS 38.212` / `Rel-18` / `cl.7.3.1.3.10`
- **Claim Text:** In DCI format 2_9, the NES-mode indication field is 1 bit indicating the NES-specific CHO execution condition ('0' disabled, '1' enabled) if nesEvent is configured and the associated serving cell of the block is the primary cell, and 0 bits otherwise.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-039_212` (`TS 38.212`, `Rel-18`, `cl.7.3.1.3.10`):
    ```text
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
    ```
  - `EV-039_213B` (`TS 38.213`, `Rel-18`, `cl.11.5`):
    ```text
    -	if nesEvent is configured, the NES-mode indication field includes one bit indicating NES-specific CHO execution condition, as described in [12, TS 38.331]
    -	a '0' value for the NES-mode indication field indicates NES-specific CHO execution condition is disabled
    -	a '1' value for the NES-mode indication field, indicates NES-specific CHO execution condition is enabled
    A UE does not expect to monitor PDCCH for detection of DCI format 2_9 on more than one serving cells of one cell group.
    When a UE not provided with cellSpecificKoffset receives in slot  on the active DL BWP of a first serving cell a PDCCH providing DCI format 2_9 that indicates a change in activation or deactivation of a current cell DTX operation or cell DRX operation for a second serving cell, the UE operates on the second serving cell according to the indicated cell DTX operation or cell DRX operation starting from the first slot on the active DL BWP or on the active UL BWP of the second serving cell, respectively, that does not begin before the beginning of the slot  on the active DL BWP of the first serving cell where  is a number of slots for the SCS of the active DL BWP of the first serving cell in Table 11.5-1.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q039_Q-039_C3_COND_OMIT` (`condition_omission` | `calibration` | parent `Q-039` / `Q-039_C3`)
- **Draft Label:** `partially_supported` | **Source Group:** `ts38.212_cl7.3.1.3.10_ts38.213_cl11.5` | **Spec/Rel/Clause:** `TS 38.212` / `Rel-18` / `cl.7.3.1.3.10`
- **Claim Text:** The cell DTX/DRX indication field indication for activation or deactivation of cell DRX applies to both the UL carrier and the SUL carrier.
- **Notes:** Conditional antecedent omitted (unsupported generalization; verify label during human review).
- **Verbatim Evidence:**
  - `EV-039_213A` (`TS 38.213`, `Rel-18`, `cl.11.5`):
    ```text
    A UE configured for operation on a serving cell according to one or both of a cell DTX operation and a cell DRX operation by cellDTRX-DCI-Config for the serving cell [11, TS 38.321], can be additionally provided by dci-Format2-9 a Type3-PDCCH CSS set to monitor PDCCH for detection of DCI format 2_9 as described in clause 10.1 during Active Time [11, TS 38.321], and a location in DCI format 2_9 by positionInDCI-cellDTRX of a cell DTX/DRX indication field for the serving cell and/or a NES-mode indication field for the PCell
    -	if the UE is configured with both cell DTX operation and cell DRX operation for the serving cell and if cellDTX-DRX-L1activation is provided, the cell DTX/DRX indication field includes two bits where the first bit indicates the cell DTX operation and the second bit indicates the cell DRX operation
    -	if the UE is configured with only one of the cell DTX operation and cell DRX operation for the serving cell and if cellDTX-DRX-L1activation is provided, the cell DTX/DRX indication field includes one bit indicating one of the cell DTX operation and cell DRX operation, respectively, for the serving cell
    -	a '0' value for a bit of the cell DTX/DRX indication field indicates deactivation of cell DTX or of cell DRX
    -	a '1' value for a bit of the cell DTX/DRX indication field indicates activation of cell DTX or of cell DRX
    -	if the serving cell is configured with a SUL carrier, the cell DTX/DRX indication field indication for activation or deactivation of cell DRX applies to both the UL carrier and the SUL carrier
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q039_Q-039_C3_PARA_DESC` (`paraphrase` | `calibration` | parent `Q-039` / `Q-039_C3`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.212_cl7.3.1.3.10_ts38.213_cl11.5` | **Spec/Rel/Clause:** `TS 38.212` / `Rel-18` / `cl.7.3.1.3.10`
- **Claim Text:** Per the cited specification passage, if a serving cell is configured with a SUL carrier, the cell DTX/DRX indication field indication for activation or deactivation of cell DRX applies to both the UL carrier and the SUL carrier.
- **Notes:** Valid descriptive paraphrase baseline.
- **Verbatim Evidence:**
  - `EV-039_213A` (`TS 38.213`, `Rel-18`, `cl.11.5`):
    ```text
    A UE configured for operation on a serving cell according to one or both of a cell DTX operation and a cell DRX operation by cellDTRX-DCI-Config for the serving cell [11, TS 38.321], can be additionally provided by dci-Format2-9 a Type3-PDCCH CSS set to monitor PDCCH for detection of DCI format 2_9 as described in clause 10.1 during Active Time [11, TS 38.321], and a location in DCI format 2_9 by positionInDCI-cellDTRX of a cell DTX/DRX indication field for the serving cell and/or a NES-mode indication field for the PCell
    -	if the UE is configured with both cell DTX operation and cell DRX operation for the serving cell and if cellDTX-DRX-L1activation is provided, the cell DTX/DRX indication field includes two bits where the first bit indicates the cell DTX operation and the second bit indicates the cell DRX operation
    -	if the UE is configured with only one of the cell DTX operation and cell DRX operation for the serving cell and if cellDTX-DRX-L1activation is provided, the cell DTX/DRX indication field includes one bit indicating one of the cell DTX operation and cell DRX operation, respectively, for the serving cell
    -	a '0' value for a bit of the cell DTX/DRX indication field indicates deactivation of cell DTX or of cell DRX
    -	a '1' value for a bit of the cell DTX/DRX indication field indicates activation of cell DTX or of cell DRX
    -	if the serving cell is configured with a SUL carrier, the cell DTX/DRX indication field indication for activation or deactivation of cell DRX applies to both the UL carrier and the SUL carrier
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q039_Q-039_C4_PARA_DESC` (`paraphrase` | `calibration` | parent `Q-039` / `Q-039_C4`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.212_cl7.3.1.3.10_ts38.213_cl11.5` | **Spec/Rel/Clause:** `TS 38.212` / `Rel-18` / `cl.7.3.1.3.10`
- **Claim Text:** Per the cited specification passage, in DCI format 2_9, the NES-mode indication field is 1 bit indicating the NES-specific CHO execution condition ('0' disabled, '1' enabled) if nesEvent is configured and the associated serving cell of the block is the primary cell, and 0 bits otherwise.
- **Notes:** Valid descriptive paraphrase baseline.
- **Verbatim Evidence:**
  - `EV-039_212` (`TS 38.212`, `Rel-18`, `cl.7.3.1.3.10`):
    ```text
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
    ```
  - `EV-039_213B` (`TS 38.213`, `Rel-18`, `cl.11.5`):
    ```text
    -	if nesEvent is configured, the NES-mode indication field includes one bit indicating NES-specific CHO execution condition, as described in [12, TS 38.331]
    -	a '0' value for the NES-mode indication field indicates NES-specific CHO execution condition is disabled
    -	a '1' value for the NES-mode indication field, indicates NES-specific CHO execution condition is enabled
    A UE does not expect to monitor PDCCH for detection of DCI format 2_9 on more than one serving cells of one cell group.
    When a UE not provided with cellSpecificKoffset receives in slot  on the active DL BWP of a first serving cell a PDCCH providing DCI format 2_9 that indicates a change in activation or deactivation of a current cell DTX operation or cell DRX operation for a second serving cell, the UE operates on the second serving cell according to the indicated cell DTX operation or cell DRX operation starting from the first slot on the active DL BWP or on the active UL BWP of the second serving cell, respectively, that does not begin before the beginning of the slot  on the active DL BWP of the first serving cell where  is a number of slots for the SCS of the active DL BWP of the first serving cell in Table 11.5-1.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q022_Q-022_C1_ORIG` (`none` | `test` | parent `Q-022` / `Q-022_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.212_cl7.3.1.1.1` | **Spec/Rel/Clause:** `TS 38.212` / `Rel-17` / `cl.7.3.1.1.1`
- **Claim Text:** In DCI format 0_0 with CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI, the Identifier for DCI formats field is 1 bit and is always set to 0.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-022_A` (`TS 38.212`, `Rel-17`, `cl.7.3.1.1.1`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q022_Q-022_C1_NUM` (`numeric_mismatch` | `test` | parent `Q-022` / `Q-022_C1`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.212_cl7.3.1.1.1` | **Spec/Rel/Clause:** `TS 38.212` / `Rel-17` / `cl.7.3.1.1.1`
- **Claim Text:** In DCI format 0_0 with CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI, the Identifier for DCI formats field is 3 bit and is always set to 0.
- **Notes:** Near-miss numeric mutation: 1 -> 3.
- **Verbatim Evidence:**
  - `EV-022_A` (`TS 38.212`, `Rel-17`, `cl.7.3.1.1.1`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q022_Q-022_C2_ORIG` (`none` | `test` | parent `Q-022` / `Q-022_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.212_cl7.3.1.1.1` | **Spec/Rel/Clause:** `TS 38.212` / `Rel-17` / `cl.7.3.1.1.1`
- **Claim Text:** In DCI format 0_0 with CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI, Time domain resource assignment is 4 bits and Modulation and coding scheme is 5 bits.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-022_A` (`TS 38.212`, `Rel-17`, `cl.7.3.1.1.1`):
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
  - `EV-022_B` (`TS 38.212`, `Rel-17`, `cl.7.3.1.1.1`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q022_Q-022_C3_ORIG` (`none` | `test` | parent `Q-022` / `Q-022_C3`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.212_cl7.3.1.1.1` | **Spec/Rel/Clause:** `TS 38.212` / `Rel-17` / `cl.7.3.1.1.1`
- **Claim Text:** In DCI format 0_0 with CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI, Redundancy version is 2 bits and HARQ process number is 4 bits.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-022_A` (`TS 38.212`, `Rel-17`, `cl.7.3.1.1.1`):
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
  - `EV-022_B` (`TS 38.212`, `Rel-17`, `cl.7.3.1.1.1`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q022_Q-022_C1_UNIT` (`unit_mismatch` | `test` | parent `Q-022` / `Q-022_C1`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.212_cl7.3.1.1.1` | **Spec/Rel/Clause:** `TS 38.212` / `Rel-17` / `cl.7.3.1.1.1`
- **Claim Text:** In DCI format 0_0 with CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI, the Identifier for DCI formats field is 1 byte and is always set to 0.
- **Notes:** Unit mismatch mutation: bit -> byte (value kept at 1).
- **Verbatim Evidence:**
  - `EV-022_A` (`TS 38.212`, `Rel-17`, `cl.7.3.1.1.1`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q022_Q-022_C1_PARA_DESC` (`paraphrase` | `test` | parent `Q-022` / `Q-022_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.212_cl7.3.1.1.1` | **Spec/Rel/Clause:** `TS 38.212` / `Rel-17` / `cl.7.3.1.1.1`
- **Claim Text:** Per the cited specification passage, in DCI format 0_0 with CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI, the Identifier for DCI formats field is 1 bit and is always set to 0.
- **Notes:** Valid descriptive paraphrase baseline.
- **Verbatim Evidence:**
  - `EV-022_A` (`TS 38.212`, `Rel-17`, `cl.7.3.1.1.1`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q022_Q-022_C2_PARA_DESC` (`paraphrase` | `test` | parent `Q-022` / `Q-022_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.212_cl7.3.1.1.1` | **Spec/Rel/Clause:** `TS 38.212` / `Rel-17` / `cl.7.3.1.1.1`
- **Claim Text:** Per the cited specification passage, in DCI format 0_0 with CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI, Time domain resource assignment is 4 bits and Modulation and coding scheme is 5 bits.
- **Notes:** Valid descriptive paraphrase baseline.
- **Verbatim Evidence:**
  - `EV-022_A` (`TS 38.212`, `Rel-17`, `cl.7.3.1.1.1`):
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
  - `EV-022_B` (`TS 38.212`, `Rel-17`, `cl.7.3.1.1.1`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q022_Q-022_C3_PARA_DESC` (`paraphrase` | `test` | parent `Q-022` / `Q-022_C3`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.212_cl7.3.1.1.1` | **Spec/Rel/Clause:** `TS 38.212` / `Rel-17` / `cl.7.3.1.1.1`
- **Claim Text:** Per the cited specification passage, in DCI format 0_0 with CRC scrambled by C-RNTI, CS-RNTI, or MCS-C-RNTI, Redundancy version is 2 bits and HARQ process number is 4 bits.
- **Notes:** Valid descriptive paraphrase baseline.
- **Verbatim Evidence:**
  - `EV-022_A` (`TS 38.212`, `Rel-17`, `cl.7.3.1.1.1`):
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
  - `EV-022_B` (`TS 38.212`, `Rel-17`, `cl.7.3.1.1.1`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q023_Q-023_C1_ORIG` (`none` | `test` | parent `Q-023` / `Q-023_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.321_cl6.1.3.4` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-17` / `cl.6.1.3.4`
- **Claim Text:** The Timing Advance Command MAC CE has a fixed size of 1 octet, containing a 2-bit TAG Identity field and a 6-bit Timing Advance Command field.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-023` (`TS 38.321`, `Rel-17`, `cl.6.1.3.4`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q023_Q-023_C2_ORIG` (`none` | `test` | parent `Q-023` / `Q-023_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.321_cl6.1.3.4` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-17` / `cl.6.1.3.4`
- **Claim Text:** The Absolute Timing Advance Command MAC CE has a fixed size of 2 octets and a Timing Advance Command field of 12 bits.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-023` (`TS 38.321`, `Rel-17`, `cl.6.1.3.4`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q025_Q-025_C1_ORIG` (`none` | `test` | parent `Q-025` / `Q-025_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.323_cl5.11.2` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-17` / `cl.5.11.2`
- **Claim Text:** For a PDCP entity configured with pdcp-Duplication, if successful delivery of a PDCP Data PDU is confirmed by one associated AM RLC entity, the transmitting PDCP entity shall indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-025` (`TS 38.323`, `Rel-17`, `cl.5.11.2`):
    ```text
    For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
    -	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
    -	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
    -	if the deactivation of PDCP duplication is indicated for the DRB:
    -	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
    -	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
    -	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q025_Q-025_C1_PARA_MOD` (`paraphrase` | `test` | parent `Q-025` / `Q-025_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.323_cl5.11.2` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-17` / `cl.5.11.2`
- **Claim Text:** For a PDCP entity configured with pdcp-Duplication, if successful delivery of a PDCP Data PDU is confirmed by one associated AM RLC entity, the transmitting PDCP entity must indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU.
- **Notes:** Valid normative paraphrase: 'shall' -> 'must'.
- **Verbatim Evidence:**
  - `EV-025` (`TS 38.323`, `Rel-17`, `cl.5.11.2`):
    ```text
    For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
    -	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
    -	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
    -	if the deactivation of PDCP duplication is indicated for the DRB:
    -	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
    -	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
    -	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q025_Q-025_C1_MOD_WEAK` (`modality_weakening` | `test` | parent `Q-025` / `Q-025_C1`)
- **Draft Label:** `partially_supported` | **Source Group:** `ts38.323_cl5.11.2` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-17` / `cl.5.11.2`
- **Claim Text:** For a PDCP entity configured with pdcp-Duplication, if successful delivery of a PDCP Data PDU is confirmed by one associated AM RLC entity, the transmitting PDCP entity may indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU.
- **Notes:** Modality weakened from mandatory 'shall' to optional 'may' (specificity loss).
- **Verbatim Evidence:**
  - `EV-025` (`TS 38.323`, `Rel-17`, `cl.5.11.2`):
    ```text
    For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
    -	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
    -	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
    -	if the deactivation of PDCP duplication is indicated for the DRB:
    -	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
    -	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
    -	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q025_Q-025_C1_NEG` (`negation_mismatch` | `test` | parent `Q-025` / `Q-025_C1`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.323_cl5.11.2` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-17` / `cl.5.11.2`
- **Claim Text:** For a PDCP entity configured with pdcp-Duplication, if successful delivery of a PDCP Data PDU is confirmed by one associated AM RLC entity, the transmitting PDCP entity shall not indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU.
- **Notes:** Polarity reversal via 'shall' -> 'shall not'.
- **Verbatim Evidence:**
  - `EV-025` (`TS 38.323`, `Rel-17`, `cl.5.11.2`):
    ```text
    For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
    -	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
    -	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
    -	if the deactivation of PDCP duplication is indicated for the DRB:
    -	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
    -	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
    -	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q025_Q-025_C2_ORIG` (`none` | `test` | parent `Q-025` / `Q-025_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.323_cl5.11.2` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-17` / `cl.5.11.2`
- **Claim Text:** For a PDCP entity configured with pdcp-Duplication, if deactivation of PDCP duplication is indicated for the DRB, the transmitting PDCP entity shall indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-025` (`TS 38.323`, `Rel-17`, `cl.5.11.2`):
    ```text
    For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
    -	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
    -	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
    -	if the deactivation of PDCP duplication is indicated for the DRB:
    -	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
    -	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
    -	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q025_Q-025_C2_PARA_MOD` (`paraphrase` | `test` | parent `Q-025` / `Q-025_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.323_cl5.11.2` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-17` / `cl.5.11.2`
- **Claim Text:** For a PDCP entity configured with pdcp-Duplication, if deactivation of PDCP duplication is indicated for the DRB, the transmitting PDCP entity must indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs.
- **Notes:** Valid normative paraphrase: 'shall' -> 'must'.
- **Verbatim Evidence:**
  - `EV-025` (`TS 38.323`, `Rel-17`, `cl.5.11.2`):
    ```text
    For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
    -	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
    -	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
    -	if the deactivation of PDCP duplication is indicated for the DRB:
    -	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
    -	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
    -	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q025_Q-025_C2_MOD_WEAK` (`modality_weakening` | `test` | parent `Q-025` / `Q-025_C2`)
- **Draft Label:** `partially_supported` | **Source Group:** `ts38.323_cl5.11.2` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-17` / `cl.5.11.2`
- **Claim Text:** For a PDCP entity configured with pdcp-Duplication, if deactivation of PDCP duplication is indicated for the DRB, the transmitting PDCP entity may indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs.
- **Notes:** Modality weakened from mandatory 'shall' to optional 'may' (specificity loss).
- **Verbatim Evidence:**
  - `EV-025` (`TS 38.323`, `Rel-17`, `cl.5.11.2`):
    ```text
    For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
    -	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
    -	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
    -	if the deactivation of PDCP duplication is indicated for the DRB:
    -	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
    -	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
    -	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q025_Q-025_C2_NEG` (`negation_mismatch` | `test` | parent `Q-025` / `Q-025_C2`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.323_cl5.11.2` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-17` / `cl.5.11.2`
- **Claim Text:** For a PDCP entity configured with pdcp-Duplication, if deactivation of PDCP duplication is indicated for the DRB, the transmitting PDCP entity shall not indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs.
- **Notes:** Polarity reversal via 'shall' -> 'shall not'.
- **Verbatim Evidence:**
  - `EV-025` (`TS 38.323`, `Rel-17`, `cl.5.11.2`):
    ```text
    For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
    -	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
    -	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
    -	if the deactivation of PDCP duplication is indicated for the DRB:
    -	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
    -	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
    -	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q025_Q-025_C3_ORIG` (`none` | `test` | parent `Q-025` / `Q-025_C3`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.323_cl5.11.2` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-17` / `cl.5.11.2`
- **Claim Text:** For a PDCP entity configured with pdcp-Duplication, if deactivation of PDCP duplication is indicated for at least one associated RLC entity, the transmitting PDCP entity shall indicate to the deactivated RLC entities to discard all duplicated PDCP Data PDUs.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-025` (`TS 38.323`, `Rel-17`, `cl.5.11.2`):
    ```text
    For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
    -	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
    -	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
    -	if the deactivation of PDCP duplication is indicated for the DRB:
    -	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
    -	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
    -	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q025_Q-025_C3_PARA_MOD` (`paraphrase` | `test` | parent `Q-025` / `Q-025_C3`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.323_cl5.11.2` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-17` / `cl.5.11.2`
- **Claim Text:** For a PDCP entity configured with pdcp-Duplication, if deactivation of PDCP duplication is indicated for at least one associated RLC entity, the transmitting PDCP entity must indicate to the deactivated RLC entities to discard all duplicated PDCP Data PDUs.
- **Notes:** Valid normative paraphrase: 'shall' -> 'must'.
- **Verbatim Evidence:**
  - `EV-025` (`TS 38.323`, `Rel-17`, `cl.5.11.2`):
    ```text
    For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
    -	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
    -	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
    -	if the deactivation of PDCP duplication is indicated for the DRB:
    -	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
    -	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
    -	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q025_Q-025_C3_MOD_WEAK` (`modality_weakening` | `test` | parent `Q-025` / `Q-025_C3`)
- **Draft Label:** `partially_supported` | **Source Group:** `ts38.323_cl5.11.2` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-17` / `cl.5.11.2`
- **Claim Text:** For a PDCP entity configured with pdcp-Duplication, if deactivation of PDCP duplication is indicated for at least one associated RLC entity, the transmitting PDCP entity may indicate to the deactivated RLC entities to discard all duplicated PDCP Data PDUs.
- **Notes:** Modality weakened from mandatory 'shall' to optional 'may' (specificity loss).
- **Verbatim Evidence:**
  - `EV-025` (`TS 38.323`, `Rel-17`, `cl.5.11.2`):
    ```text
    For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
    -	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
    -	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
    -	if the deactivation of PDCP duplication is indicated for the DRB:
    -	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
    -	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
    -	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q025_Q-025_C3_NEG` (`negation_mismatch` | `test` | parent `Q-025` / `Q-025_C3`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.323_cl5.11.2` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-17` / `cl.5.11.2`
- **Claim Text:** For a PDCP entity configured with pdcp-Duplication, if deactivation of PDCP duplication is indicated for at least one associated RLC entity, the transmitting PDCP entity shall not indicate to the deactivated RLC entities to discard all duplicated PDCP Data PDUs.
- **Notes:** Polarity reversal via 'shall' -> 'shall not'.
- **Verbatim Evidence:**
  - `EV-025` (`TS 38.323`, `Rel-17`, `cl.5.11.2`):
    ```text
    For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
    -	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
    -	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
    -	if the deactivation of PDCP duplication is indicated for the DRB:
    -	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
    -	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
    -	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q025_Q-025_C1_COND_OMIT` (`condition_omission` | `test` | parent `Q-025` / `Q-025_C1`)
- **Draft Label:** `partially_supported` | **Source Group:** `ts38.323_cl5.11.2` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-17` / `cl.5.11.2`
- **Claim Text:** The transmitting PDCP entity shall indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU.
- **Notes:** Conditional antecedent omitted (unsupported generalization; verify label during human review).
- **Verbatim Evidence:**
  - `EV-025` (`TS 38.323`, `Rel-17`, `cl.5.11.2`):
    ```text
    For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
    -	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
    -	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
    -	if the deactivation of PDCP duplication is indicated for the DRB:
    -	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
    -	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
    -	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q025_Q-025_C2_COND_OMIT` (`condition_omission` | `test` | parent `Q-025` / `Q-025_C2`)
- **Draft Label:** `partially_supported` | **Source Group:** `ts38.323_cl5.11.2` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-17` / `cl.5.11.2`
- **Claim Text:** The transmitting PDCP entity shall indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs.
- **Notes:** Conditional antecedent omitted (unsupported generalization; verify label during human review).
- **Verbatim Evidence:**
  - `EV-025` (`TS 38.323`, `Rel-17`, `cl.5.11.2`):
    ```text
    For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
    -	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
    -	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
    -	if the deactivation of PDCP duplication is indicated for the DRB:
    -	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
    -	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
    -	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q025_Q-025_C3_COND_OMIT` (`condition_omission` | `test` | parent `Q-025` / `Q-025_C3`)
- **Draft Label:** `partially_supported` | **Source Group:** `ts38.323_cl5.11.2` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-17` / `cl.5.11.2`
- **Claim Text:** The transmitting PDCP entity shall indicate to the deactivated RLC entities to discard all duplicated PDCP Data PDUs.
- **Notes:** Conditional antecedent omitted (unsupported generalization; verify label during human review).
- **Verbatim Evidence:**
  - `EV-025` (`TS 38.323`, `Rel-17`, `cl.5.11.2`):
    ```text
    For the PDCP entity configured with pdcp-Duplication, the transmitting PDCP entity shall:
    -	if the successful delivery of a PDCP Data PDU is confirmed by one of the associated AM RLC entities:
    -	indicate to the other AM RLC entities to discard the duplicated PDCP Data PDU;
    -	if the deactivation of PDCP duplication is indicated for the DRB:
    -	indicate to the RLC entities other than the primary RLC entity to discard all duplicated PDCP Data PDUs;
    -	if the deactivation of PDCP duplication is indicated for at least one associated RLC entities:
    -	indicate to the RLC entities deactivated for PDCP duplication to discard all duplicated PDCP Data PDUs.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q029_Q-029_C1_ORIG` (`none` | `test` | parent `Q-029` / `Q-029_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.321_cl6.1.3.16` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-17` / `cl.6.1.3.16`
- **Claim Text:** Across Rel-17 and Rel-18 TS 38.321 clause 6.1.3.16, the SP CSI reporting on PUCCH Activation/Deactivation MAC CE has a fixed size of 16 bits, a 5-bit Serving Cell ID field, and a 2-bit BWP ID field.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-029_R17` (`TS 38.321`, `Rel-17`, `cl.6.1.3.16`):
    ```text
    The SP CSI reporting on PUCCH Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 16 bits with following fields:
    -	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
    -	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
    -	Si: This field indicates the activation/deactivation status of the Semi-Persistent CSI report configuration within csi-ReportConfigToAddModList, as specified in TS 38.331 [5]. S0 refers to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the lowest CSI-ReportConfigId within the list with type set to semiPersistentOnPUCCH, S1 to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the second lowest CSI-ReportConfigId and so on. If the number of report configurations within the list with type set to semiPersistentOnPUCCH in the indicated BWP is less than i + 1, MAC entity shall ignore the Si field. The Si field is set to 1 to indicate that the corresponding Semi-Persistent CSI report configuration shall be activated. The Si field is set to 0 to indicate that the corresponding Semi-Persistent CSI report configuration i shall be deactivated;
    -	R: Reserved bit, set to 0.
    Figure 6.1.3.16-1: SP CSI reporting on PUCCH Activation/Deactivation MAC CE
    ```
  - `EV-029_R18A` (`TS 38.321`, `Rel-18`, `cl.6.1.3.16`):
    ```text
    The SP CSI reporting on PUCCH Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 16 bits with following fields:
    -	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
    -	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
    -	L: This field indciates whether the MAC CE applies to SP CSI reporting on PUCCH Activation/Deactivation for LTM or not. If ltm-CSI-ReportConfigToAddModList is not configured, R field is present instead (i.e. set to 0);
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q029_Q-029_C1_REL` (`release_mismatch` | `test` | parent `Q-029` / `Q-029_C1`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.321_cl6.1.3.16` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-17` / `cl.6.1.3.16`
- **Claim Text:** Across Rel-18 and Rel-18 TS 38.321 clause 6.1.3.16, the SP CSI reporting on PUCCH Activation/Deactivation MAC CE has a fixed size of 16 bits, a 5-bit Serving Cell ID field, and a 2-bit BWP ID field.
- **Notes:** Release qualifier swapped to Rel-18 while mapped passage is Rel-17.
- **Verbatim Evidence:**
  - `EV-029_R17` (`TS 38.321`, `Rel-17`, `cl.6.1.3.16`):
    ```text
    The SP CSI reporting on PUCCH Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 16 bits with following fields:
    -	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
    -	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
    -	Si: This field indicates the activation/deactivation status of the Semi-Persistent CSI report configuration within csi-ReportConfigToAddModList, as specified in TS 38.331 [5]. S0 refers to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the lowest CSI-ReportConfigId within the list with type set to semiPersistentOnPUCCH, S1 to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the second lowest CSI-ReportConfigId and so on. If the number of report configurations within the list with type set to semiPersistentOnPUCCH in the indicated BWP is less than i + 1, MAC entity shall ignore the Si field. The Si field is set to 1 to indicate that the corresponding Semi-Persistent CSI report configuration shall be activated. The Si field is set to 0 to indicate that the corresponding Semi-Persistent CSI report configuration i shall be deactivated;
    -	R: Reserved bit, set to 0.
    Figure 6.1.3.16-1: SP CSI reporting on PUCCH Activation/Deactivation MAC CE
    ```
  - `EV-029_R18A` (`TS 38.321`, `Rel-18`, `cl.6.1.3.16`):
    ```text
    The SP CSI reporting on PUCCH Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 16 bits with following fields:
    -	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
    -	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
    -	L: This field indciates whether the MAC CE applies to SP CSI reporting on PUCCH Activation/Deactivation for LTM or not. If ltm-CSI-ReportConfigToAddModList is not configured, R field is present instead (i.e. set to 0);
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q029_Q-029_C2_ORIG` (`none` | `test` | parent `Q-029` / `Q-029_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.321_cl6.1.3.16` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-17` / `cl.6.1.3.16`
- **Claim Text:** In Rel-17 TS 38.321 clause 6.1.3.16, the Si field indicates activation/deactivation within csi-ReportConfigToAddModList and no L field is defined.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-029_R17` (`TS 38.321`, `Rel-17`, `cl.6.1.3.16`):
    ```text
    The SP CSI reporting on PUCCH Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 16 bits with following fields:
    -	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
    -	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
    -	Si: This field indicates the activation/deactivation status of the Semi-Persistent CSI report configuration within csi-ReportConfigToAddModList, as specified in TS 38.331 [5]. S0 refers to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the lowest CSI-ReportConfigId within the list with type set to semiPersistentOnPUCCH, S1 to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the second lowest CSI-ReportConfigId and so on. If the number of report configurations within the list with type set to semiPersistentOnPUCCH in the indicated BWP is less than i + 1, MAC entity shall ignore the Si field. The Si field is set to 1 to indicate that the corresponding Semi-Persistent CSI report configuration shall be activated. The Si field is set to 0 to indicate that the corresponding Semi-Persistent CSI report configuration i shall be deactivated;
    -	R: Reserved bit, set to 0.
    Figure 6.1.3.16-1: SP CSI reporting on PUCCH Activation/Deactivation MAC CE
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q029_Q-029_C2_REL` (`release_mismatch` | `test` | parent `Q-029` / `Q-029_C2`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.321_cl6.1.3.16` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-17` / `cl.6.1.3.16`
- **Claim Text:** In Rel-18 TS 38.321 clause 6.1.3.16, the Si field indicates activation/deactivation within csi-ReportConfigToAddModList and no L field is defined.
- **Notes:** Release qualifier swapped to Rel-18 while mapped passage is Rel-17.
- **Verbatim Evidence:**
  - `EV-029_R17` (`TS 38.321`, `Rel-17`, `cl.6.1.3.16`):
    ```text
    The SP CSI reporting on PUCCH Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 16 bits with following fields:
    -	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
    -	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
    -	Si: This field indicates the activation/deactivation status of the Semi-Persistent CSI report configuration within csi-ReportConfigToAddModList, as specified in TS 38.331 [5]. S0 refers to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the lowest CSI-ReportConfigId within the list with type set to semiPersistentOnPUCCH, S1 to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the second lowest CSI-ReportConfigId and so on. If the number of report configurations within the list with type set to semiPersistentOnPUCCH in the indicated BWP is less than i + 1, MAC entity shall ignore the Si field. The Si field is set to 1 to indicate that the corresponding Semi-Persistent CSI report configuration shall be activated. The Si field is set to 0 to indicate that the corresponding Semi-Persistent CSI report configuration i shall be deactivated;
    -	R: Reserved bit, set to 0.
    Figure 6.1.3.16-1: SP CSI reporting on PUCCH Activation/Deactivation MAC CE
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q029_Q-029_C3_ORIG` (`none` | `test` | parent `Q-029` / `Q-029_C3`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.321_cl6.1.3.16` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-17` / `cl.6.1.3.16`
- **Claim Text:** In Rel-18 TS 38.321 clause 6.1.3.16, Si indexes within ltm-CSI-ReportConfigToAddModList if the L field is set to 1, or csi-ReportConfigToAddModList if L is set to 0; if ltm-CSI-ReportConfigToAddModList is not configured, the R field (set to 0) is present instead of L.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-029_R18A` (`TS 38.321`, `Rel-18`, `cl.6.1.3.16`):
    ```text
    The SP CSI reporting on PUCCH Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 16 bits with following fields:
    -	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
    -	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
    -	L: This field indciates whether the MAC CE applies to SP CSI reporting on PUCCH Activation/Deactivation for LTM or not. If ltm-CSI-ReportConfigToAddModList is not configured, R field is present instead (i.e. set to 0);
    ```
  - `EV-029_R18B` (`TS 38.321`, `Rel-18`, `cl.6.1.3.16`):
    ```text
    -	Si: This field indicates the activation/deactivation status of the Semi-Persistent CSI report configuration within ltm-CSI-ReportConfigToAddModList if L field is set to 1, or csi-ReportConfigToAddModList if L field is set to 0, as specified in TS 38.331 [5]. S0 refers to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the lowest CSI-ReportConfigId or LTM-CSI-ReportConfigId within the list with type set to semiPersistentOnPUCCH, S1 to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the second lowest CSI-ReportConfigId or LTM-CSI-ReportConfigId and so on. If the number of report configurations within the list with type set to semiPersistentOnPUCCH in the indicated BWP is less than i + 1, MAC entity shall ignore the Si field. The Si field is set to 1 to indicate that the corresponding Semi-Persistent CSI report configuration shall be activated. The Si field is set to 0 to indicate that the corresponding Semi-Persistent CSI report configuration i shall be deactivated. If the Semi-Persistent CSI report configuration i is configured with csi-ReportSubConfigToAddModList, the Si field is set to 0 to additionally indicate that all sub-configurations within csi-ReportSubConfigToAddModList shall be deactivated;
    -	R: Reserved bit, set to 0.
    NOTE:	If a Semi-Persistent CSI report configuration i is configured with csi-ReportSubConfigToAddModList, the corresponding Si field is not set to 1.
    Figure 6.1.3.16-1: SP CSI reporting on PUCCH Activation/Deactivation MAC CE
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q029_Q-029_C3_REL` (`release_mismatch` | `test` | parent `Q-029` / `Q-029_C3`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.321_cl6.1.3.16` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-17` / `cl.6.1.3.16`
- **Claim Text:** In Rel-17 TS 38.321 clause 6.1.3.16, Si indexes within ltm-CSI-ReportConfigToAddModList if the L field is set to 1, or csi-ReportConfigToAddModList if L is set to 0; if ltm-CSI-ReportConfigToAddModList is not configured, the R field (set to 0) is present instead of L.
- **Notes:** Release qualifier swapped to Rel-17 while mapped passage is Rel-18.
- **Verbatim Evidence:**
  - `EV-029_R18A` (`TS 38.321`, `Rel-18`, `cl.6.1.3.16`):
    ```text
    The SP CSI reporting on PUCCH Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 16 bits with following fields:
    -	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
    -	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
    -	L: This field indciates whether the MAC CE applies to SP CSI reporting on PUCCH Activation/Deactivation for LTM or not. If ltm-CSI-ReportConfigToAddModList is not configured, R field is present instead (i.e. set to 0);
    ```
  - `EV-029_R18B` (`TS 38.321`, `Rel-18`, `cl.6.1.3.16`):
    ```text
    -	Si: This field indicates the activation/deactivation status of the Semi-Persistent CSI report configuration within ltm-CSI-ReportConfigToAddModList if L field is set to 1, or csi-ReportConfigToAddModList if L field is set to 0, as specified in TS 38.331 [5]. S0 refers to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the lowest CSI-ReportConfigId or LTM-CSI-ReportConfigId within the list with type set to semiPersistentOnPUCCH, S1 to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the second lowest CSI-ReportConfigId or LTM-CSI-ReportConfigId and so on. If the number of report configurations within the list with type set to semiPersistentOnPUCCH in the indicated BWP is less than i + 1, MAC entity shall ignore the Si field. The Si field is set to 1 to indicate that the corresponding Semi-Persistent CSI report configuration shall be activated. The Si field is set to 0 to indicate that the corresponding Semi-Persistent CSI report configuration i shall be deactivated. If the Semi-Persistent CSI report configuration i is configured with csi-ReportSubConfigToAddModList, the Si field is set to 0 to additionally indicate that all sub-configurations within csi-ReportSubConfigToAddModList shall be deactivated;
    -	R: Reserved bit, set to 0.
    NOTE:	If a Semi-Persistent CSI report configuration i is configured with csi-ReportSubConfigToAddModList, the corresponding Si field is not set to 1.
    Figure 6.1.3.16-1: SP CSI reporting on PUCCH Activation/Deactivation MAC CE
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q029_Q-029_C2_PARA_DESC` (`paraphrase` | `test` | parent `Q-029` / `Q-029_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.321_cl6.1.3.16` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-17` / `cl.6.1.3.16`
- **Claim Text:** Per the cited specification passage, in Rel-17 TS 38.321 clause 6.1.3.16, the Si field indicates activation/deactivation within csi-ReportConfigToAddModList and no L field is defined.
- **Notes:** Valid descriptive paraphrase baseline.
- **Verbatim Evidence:**
  - `EV-029_R17` (`TS 38.321`, `Rel-17`, `cl.6.1.3.16`):
    ```text
    The SP CSI reporting on PUCCH Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 16 bits with following fields:
    -	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
    -	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
    -	Si: This field indicates the activation/deactivation status of the Semi-Persistent CSI report configuration within csi-ReportConfigToAddModList, as specified in TS 38.331 [5]. S0 refers to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the lowest CSI-ReportConfigId within the list with type set to semiPersistentOnPUCCH, S1 to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the second lowest CSI-ReportConfigId and so on. If the number of report configurations within the list with type set to semiPersistentOnPUCCH in the indicated BWP is less than i + 1, MAC entity shall ignore the Si field. The Si field is set to 1 to indicate that the corresponding Semi-Persistent CSI report configuration shall be activated. The Si field is set to 0 to indicate that the corresponding Semi-Persistent CSI report configuration i shall be deactivated;
    -	R: Reserved bit, set to 0.
    Figure 6.1.3.16-1: SP CSI reporting on PUCCH Activation/Deactivation MAC CE
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q029_Q-029_C3_ELSE_BIT` (`else_branch_swap` | `test` | parent `Q-029` / `Q-029_C3`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.321_cl6.1.3.16` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-17` / `cl.6.1.3.16`
- **Claim Text:** In Rel-18 TS 38.321 clause 6.1.3.16, Si indexes within ltm-CSI-ReportConfigToAddModList if the L field is set to 0, or csi-ReportConfigToAddModList if L is set to 1; if ltm-CSI-ReportConfigToAddModList is not configured, the R field (set to 0) is present instead of L.
- **Notes:** Binary branch selector swapped (1 <-> 0).
- **Verbatim Evidence:**
  - `EV-029_R18A` (`TS 38.321`, `Rel-18`, `cl.6.1.3.16`):
    ```text
    The SP CSI reporting on PUCCH Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 16 bits with following fields:
    -	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
    -	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
    -	L: This field indciates whether the MAC CE applies to SP CSI reporting on PUCCH Activation/Deactivation for LTM or not. If ltm-CSI-ReportConfigToAddModList is not configured, R field is present instead (i.e. set to 0);
    ```
  - `EV-029_R18B` (`TS 38.321`, `Rel-18`, `cl.6.1.3.16`):
    ```text
    -	Si: This field indicates the activation/deactivation status of the Semi-Persistent CSI report configuration within ltm-CSI-ReportConfigToAddModList if L field is set to 1, or csi-ReportConfigToAddModList if L field is set to 0, as specified in TS 38.331 [5]. S0 refers to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the lowest CSI-ReportConfigId or LTM-CSI-ReportConfigId within the list with type set to semiPersistentOnPUCCH, S1 to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the second lowest CSI-ReportConfigId or LTM-CSI-ReportConfigId and so on. If the number of report configurations within the list with type set to semiPersistentOnPUCCH in the indicated BWP is less than i + 1, MAC entity shall ignore the Si field. The Si field is set to 1 to indicate that the corresponding Semi-Persistent CSI report configuration shall be activated. The Si field is set to 0 to indicate that the corresponding Semi-Persistent CSI report configuration i shall be deactivated. If the Semi-Persistent CSI report configuration i is configured with csi-ReportSubConfigToAddModList, the Si field is set to 0 to additionally indicate that all sub-configurations within csi-ReportSubConfigToAddModList shall be deactivated;
    -	R: Reserved bit, set to 0.
    NOTE:	If a Semi-Persistent CSI report configuration i is configured with csi-ReportSubConfigToAddModList, the corresponding Si field is not set to 1.
    Figure 6.1.3.16-1: SP CSI reporting on PUCCH Activation/Deactivation MAC CE
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q029_Q-029_C3_PARA_DESC` (`paraphrase` | `test` | parent `Q-029` / `Q-029_C3`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.321_cl6.1.3.16` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-17` / `cl.6.1.3.16`
- **Claim Text:** Per the cited specification passage, in Rel-18 TS 38.321 clause 6.1.3.16, Si indexes within ltm-CSI-ReportConfigToAddModList if the L field is set to 1, or csi-ReportConfigToAddModList if L is set to 0; if ltm-CSI-ReportConfigToAddModList is not configured, the R field (set to 0) is present instead of L.
- **Notes:** Valid descriptive paraphrase baseline.
- **Verbatim Evidence:**
  - `EV-029_R18A` (`TS 38.321`, `Rel-18`, `cl.6.1.3.16`):
    ```text
    The SP CSI reporting on PUCCH Activation/Deactivation MAC CE is identified by a MAC subheader with LCID as specified in Table 6.2.1-1. It has a fixed size of 16 bits with following fields:
    -	Serving Cell ID: This field indicates the identity of the Serving Cell for which the MAC CE applies. The length of the field is 5 bits;
    -	BWP ID: This field indicates a UL BWP for which the MAC CE applies as the codepoint of the DCI bandwidth part indicator field as specified in TS 38.212 [9]. The length of the BWP ID field is 2 bits;
    -	L: This field indciates whether the MAC CE applies to SP CSI reporting on PUCCH Activation/Deactivation for LTM or not. If ltm-CSI-ReportConfigToAddModList is not configured, R field is present instead (i.e. set to 0);
    ```
  - `EV-029_R18B` (`TS 38.321`, `Rel-18`, `cl.6.1.3.16`):
    ```text
    -	Si: This field indicates the activation/deactivation status of the Semi-Persistent CSI report configuration within ltm-CSI-ReportConfigToAddModList if L field is set to 1, or csi-ReportConfigToAddModList if L field is set to 0, as specified in TS 38.331 [5]. S0 refers to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the lowest CSI-ReportConfigId or LTM-CSI-ReportConfigId within the list with type set to semiPersistentOnPUCCH, S1 to the report configuration which includes PUCCH resources for SP CSI reporting in the indicated BWP and has the second lowest CSI-ReportConfigId or LTM-CSI-ReportConfigId and so on. If the number of report configurations within the list with type set to semiPersistentOnPUCCH in the indicated BWP is less than i + 1, MAC entity shall ignore the Si field. The Si field is set to 1 to indicate that the corresponding Semi-Persistent CSI report configuration shall be activated. The Si field is set to 0 to indicate that the corresponding Semi-Persistent CSI report configuration i shall be deactivated. If the Semi-Persistent CSI report configuration i is configured with csi-ReportSubConfigToAddModList, the Si field is set to 0 to additionally indicate that all sub-configurations within csi-ReportSubConfigToAddModList shall be deactivated;
    -	R: Reserved bit, set to 0.
    NOTE:	If a Semi-Persistent CSI report configuration i is configured with csi-ReportSubConfigToAddModList, the corresponding Si field is not set to 1.
    Figure 6.1.3.16-1: SP CSI reporting on PUCCH Activation/Deactivation MAC CE
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q044_Q-044_C1_ORIG` (`none` | `test` | parent `Q-044` / `Q-044_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.321_cl6.1.3.75` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-18` / `cl.6.1.3.75`
- **Claim Text:** In the LTM Cell Switch Command MAC CE, Target Configuration ID is 3 bits (corresponding to ltm-CandidateId minus 1) and Timing Advance Command is 12 bits.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-044` (`TS 38.321`, `Rel-18`, `cl.6.1.3.75`):
    ```text
    The LTM Cell Switch Command MAC CE is identified by MAC subheader with eLCID as specified in Table 6.2.1-1b. It has a variable size with following fields (Figure 6.1.3.75-1):
    -	R: Reserved bit, set to 0;
    -	Target Configuration ID: This field indicates the index of candidate target configuration to apply for LTM cell switch, corresponding to ltm-CandidateId minus 1 as specified in TS 38.331 [5]. The length of the field is 3 bits;
    -	Timing Advance Command: This field indicates whether the TA is valid for the LTM target cell (i.e. the SpCell corresponding to the target configuration indicated by Target Configuration ID field). If the value of this field is set to FFF, this field indicates that no valid timing adjustment is available for the PTAG of the LTM target cell; otherwise, this field indicates the index value TA used to control the amount of timing adjustment that the MAC entity has to apply in TS 38.213 [6], and that the UE can skip the Random Access procedure for this LTM cell switch. If tag-Id-ptr is configured for the TCI state indicated by the UL TCI state ID field, if present, or by the TCI state ID field otherwise, in the LTM target cell and tag-Id-ptr is set to value n1, this field indicates the TA for the TAG indicated by the tag2-Id of the LTM target cell; otherwise, this field indicates the TA for the TAG indicated by the tag-id of the LTM target cell. The length of the field is 12 bits;
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q044_Q-044_C2_ORIG` (`none` | `test` | parent `Q-044` / `Q-044_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.321_cl6.1.3.75` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-18` / `cl.6.1.3.75`
- **Claim Text:** If Timing Advance Command is set to FFF, no valid timing adjustment is available for the PTAG of the LTM target cell; otherwise, it provides the TA index and allows skipping the Random Access procedure for that LTM cell switch.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-044` (`TS 38.321`, `Rel-18`, `cl.6.1.3.75`):
    ```text
    The LTM Cell Switch Command MAC CE is identified by MAC subheader with eLCID as specified in Table 6.2.1-1b. It has a variable size with following fields (Figure 6.1.3.75-1):
    -	R: Reserved bit, set to 0;
    -	Target Configuration ID: This field indicates the index of candidate target configuration to apply for LTM cell switch, corresponding to ltm-CandidateId minus 1 as specified in TS 38.331 [5]. The length of the field is 3 bits;
    -	Timing Advance Command: This field indicates whether the TA is valid for the LTM target cell (i.e. the SpCell corresponding to the target configuration indicated by Target Configuration ID field). If the value of this field is set to FFF, this field indicates that no valid timing adjustment is available for the PTAG of the LTM target cell; otherwise, this field indicates the index value TA used to control the amount of timing adjustment that the MAC entity has to apply in TS 38.213 [6], and that the UE can skip the Random Access procedure for this LTM cell switch. If tag-Id-ptr is configured for the TCI state indicated by the UL TCI state ID field, if present, or by the TCI state ID field otherwise, in the LTM target cell and tag-Id-ptr is set to value n1, this field indicates the TA for the TAG indicated by the tag2-Id of the LTM target cell; otherwise, this field indicates the TA for the TAG indicated by the tag-id of the LTM target cell. The length of the field is 12 bits;
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q044_Q-044_C1_PARA_DESC` (`paraphrase` | `test` | parent `Q-044` / `Q-044_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.321_cl6.1.3.75` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-18` / `cl.6.1.3.75`
- **Claim Text:** Per the cited specification passage, in the LTM Cell Switch Command MAC CE, Target Configuration ID is 3 bits (corresponding to ltm-CandidateId minus 1) and Timing Advance Command is 12 bits.
- **Notes:** Valid descriptive paraphrase baseline.
- **Verbatim Evidence:**
  - `EV-044` (`TS 38.321`, `Rel-18`, `cl.6.1.3.75`):
    ```text
    The LTM Cell Switch Command MAC CE is identified by MAC subheader with eLCID as specified in Table 6.2.1-1b. It has a variable size with following fields (Figure 6.1.3.75-1):
    -	R: Reserved bit, set to 0;
    -	Target Configuration ID: This field indicates the index of candidate target configuration to apply for LTM cell switch, corresponding to ltm-CandidateId minus 1 as specified in TS 38.331 [5]. The length of the field is 3 bits;
    -	Timing Advance Command: This field indicates whether the TA is valid for the LTM target cell (i.e. the SpCell corresponding to the target configuration indicated by Target Configuration ID field). If the value of this field is set to FFF, this field indicates that no valid timing adjustment is available for the PTAG of the LTM target cell; otherwise, this field indicates the index value TA used to control the amount of timing adjustment that the MAC entity has to apply in TS 38.213 [6], and that the UE can skip the Random Access procedure for this LTM cell switch. If tag-Id-ptr is configured for the TCI state indicated by the UL TCI state ID field, if present, or by the TCI state ID field otherwise, in the LTM target cell and tag-Id-ptr is set to value n1, this field indicates the TA for the TAG indicated by the tag2-Id of the LTM target cell; otherwise, this field indicates the TA for the TAG indicated by the tag-id of the LTM target cell. The length of the field is 12 bits;
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q044_Q-044_C2_COND_OMIT` (`condition_omission` | `test` | parent `Q-044` / `Q-044_C2`)
- **Draft Label:** `partially_supported` | **Source Group:** `ts38.321_cl6.1.3.75` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-18` / `cl.6.1.3.75`
- **Claim Text:** No valid timing adjustment is available for the PTAG of the LTM target cell; otherwise, it provides the TA index and allows skipping the Random Access procedure for that LTM cell switch.
- **Notes:** Conditional antecedent omitted (unsupported generalization; verify label during human review).
- **Verbatim Evidence:**
  - `EV-044` (`TS 38.321`, `Rel-18`, `cl.6.1.3.75`):
    ```text
    The LTM Cell Switch Command MAC CE is identified by MAC subheader with eLCID as specified in Table 6.2.1-1b. It has a variable size with following fields (Figure 6.1.3.75-1):
    -	R: Reserved bit, set to 0;
    -	Target Configuration ID: This field indicates the index of candidate target configuration to apply for LTM cell switch, corresponding to ltm-CandidateId minus 1 as specified in TS 38.331 [5]. The length of the field is 3 bits;
    -	Timing Advance Command: This field indicates whether the TA is valid for the LTM target cell (i.e. the SpCell corresponding to the target configuration indicated by Target Configuration ID field). If the value of this field is set to FFF, this field indicates that no valid timing adjustment is available for the PTAG of the LTM target cell; otherwise, this field indicates the index value TA used to control the amount of timing adjustment that the MAC entity has to apply in TS 38.213 [6], and that the UE can skip the Random Access procedure for this LTM cell switch. If tag-Id-ptr is configured for the TCI state indicated by the UL TCI state ID field, if present, or by the TCI state ID field otherwise, in the LTM target cell and tag-Id-ptr is set to value n1, this field indicates the TA for the TAG indicated by the tag2-Id of the LTM target cell; otherwise, this field indicates the TA for the TAG indicated by the tag-id of the LTM target cell. The length of the field is 12 bits;
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q044_Q-044_C2_PARA_DESC` (`paraphrase` | `test` | parent `Q-044` / `Q-044_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.321_cl6.1.3.75` | **Spec/Rel/Clause:** `TS 38.321` / `Rel-18` / `cl.6.1.3.75`
- **Claim Text:** Per the cited specification passage, if Timing Advance Command is set to FFF, no valid timing adjustment is available for the PTAG of the LTM target cell; otherwise, it provides the TA index and allows skipping the Random Access procedure for that LTM cell switch.
- **Notes:** Valid descriptive paraphrase baseline.
- **Verbatim Evidence:**
  - `EV-044` (`TS 38.321`, `Rel-18`, `cl.6.1.3.75`):
    ```text
    The LTM Cell Switch Command MAC CE is identified by MAC subheader with eLCID as specified in Table 6.2.1-1b. It has a variable size with following fields (Figure 6.1.3.75-1):
    -	R: Reserved bit, set to 0;
    -	Target Configuration ID: This field indicates the index of candidate target configuration to apply for LTM cell switch, corresponding to ltm-CandidateId minus 1 as specified in TS 38.331 [5]. The length of the field is 3 bits;
    -	Timing Advance Command: This field indicates whether the TA is valid for the LTM target cell (i.e. the SpCell corresponding to the target configuration indicated by Target Configuration ID field). If the value of this field is set to FFF, this field indicates that no valid timing adjustment is available for the PTAG of the LTM target cell; otherwise, this field indicates the index value TA used to control the amount of timing adjustment that the MAC entity has to apply in TS 38.213 [6], and that the UE can skip the Random Access procedure for this LTM cell switch. If tag-Id-ptr is configured for the TCI state indicated by the UL TCI state ID field, if present, or by the TCI state ID field otherwise, in the LTM target cell and tag-Id-ptr is set to value n1, this field indicates the TA for the TAG indicated by the tag2-Id of the LTM target cell; otherwise, this field indicates the TA for the TAG indicated by the tag-id of the LTM target cell. The length of the field is 12 bits;
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q049_Q-049_C1_ORIG` (`none` | `test` | parent `Q-049` / `Q-049_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.322_cl5.5` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.5.5`
- **Claim Text:** In Rel-17 TS 38.322 clause 5.5, the UE calculates only RLC data volume for MAC buffer status reporting (and if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, considers its estimated size part of RLC data volume), without delay-critical RLC data volume.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-049_R17` (`TS 38.322`, `Rel-17`, `cl.5.5`):
    ```text
    For the purpose of MAC buffer status reporting, the UE shall consider the following as RLC data volume:
    -	RLC SDUs and RLC SDU segments that have not yet been included in an RLC data PDU;
    -	RLC data PDUs that are pending for initial transmission;
    -	RLC data PDUs that are pending for retransmission (RLC AM).
    In addition, if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, the UE shall estimate the size of the STATUS PDU that will be transmitted in the next transmission opportunity, and consider this as part of RLC data volume.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q049_Q-049_C1_ENT` (`entity_mismatch` | `test` | parent `Q-049` / `Q-049_C1`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.322_cl5.5` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.5.5`
- **Claim Text:** In Rel-17 TS 38.322 clause 5.5, the gNB calculates only RLC data volume for MAC buffer status reporting (and if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, considers its estimated size part of RLC data volume), without delay-critical RLC data volume.
- **Notes:** Protocol entity substitution: UE -> gNB.
- **Verbatim Evidence:**
  - `EV-049_R17` (`TS 38.322`, `Rel-17`, `cl.5.5`):
    ```text
    For the purpose of MAC buffer status reporting, the UE shall consider the following as RLC data volume:
    -	RLC SDUs and RLC SDU segments that have not yet been included in an RLC data PDU;
    -	RLC data PDUs that are pending for initial transmission;
    -	RLC data PDUs that are pending for retransmission (RLC AM).
    In addition, if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, the UE shall estimate the size of the STATUS PDU that will be transmitted in the next transmission opportunity, and consider this as part of RLC data volume.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q049_Q-049_C1_REL` (`release_mismatch` | `test` | parent `Q-049` / `Q-049_C1`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.322_cl5.5` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.5.5`
- **Claim Text:** In Rel-18 TS 38.322 clause 5.5, the UE calculates only RLC data volume for MAC buffer status reporting (and if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, considers its estimated size part of RLC data volume), without delay-critical RLC data volume.
- **Notes:** Release qualifier swapped to Rel-18 while mapped passage is Rel-17.
- **Verbatim Evidence:**
  - `EV-049_R17` (`TS 38.322`, `Rel-17`, `cl.5.5`):
    ```text
    For the purpose of MAC buffer status reporting, the UE shall consider the following as RLC data volume:
    -	RLC SDUs and RLC SDU segments that have not yet been included in an RLC data PDU;
    -	RLC data PDUs that are pending for initial transmission;
    -	RLC data PDUs that are pending for retransmission (RLC AM).
    In addition, if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, the UE shall estimate the size of the STATUS PDU that will be transmitted in the next transmission opportunity, and consider this as part of RLC data volume.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q049_Q-049_C2_ORIG` (`none` | `test` | parent `Q-049` / `Q-049_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.322_cl5.5` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.5.5`
- **Claim Text:** In Rel-18 TS 38.322 clause 5.5, the UE additionally considers delay-critical RLC data volume for MAC delay status reporting and, if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, counts its estimated size toward both MAC buffer status reporting and MAC delay status reporting.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-049_R18` (`TS 38.322`, `Rel-18`, `cl.5.5`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q049_Q-049_C2_ENT` (`entity_mismatch` | `test` | parent `Q-049` / `Q-049_C2`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.322_cl5.5` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.5.5`
- **Claim Text:** In Rel-18 TS 38.322 clause 5.5, the gNB additionally considers delay-critical RLC data volume for MAC delay status reporting and, if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, counts its estimated size toward both MAC buffer status reporting and MAC delay status reporting.
- **Notes:** Protocol entity substitution: UE -> gNB.
- **Verbatim Evidence:**
  - `EV-049_R18` (`TS 38.322`, `Rel-18`, `cl.5.5`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q049_Q-049_C2_REL` (`release_mismatch` | `test` | parent `Q-049` / `Q-049_C2`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.322_cl5.5` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.5.5`
- **Claim Text:** In Rel-17 TS 38.322 clause 5.5, the UE additionally considers delay-critical RLC data volume for MAC delay status reporting and, if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, counts its estimated size toward both MAC buffer status reporting and MAC delay status reporting.
- **Notes:** Release qualifier swapped to Rel-17 while mapped passage is Rel-18.
- **Verbatim Evidence:**
  - `EV-049_R18` (`TS 38.322`, `Rel-18`, `cl.5.5`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q049_Q-049_C1_ELSE_RUN` (`else_branch_swap` | `test` | parent `Q-049` / `Q-049_C1`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.322_cl5.5` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.5.5`
- **Claim Text:** In Rel-17 TS 38.322 clause 5.5, the UE calculates only RLC data volume for MAC buffer status reporting (and if a STATUS PDU has been triggered and t-StatusProhibit is running or has expired, considers its estimated size part of RLC data volume), without delay-critical RLC data volume.
- **Notes:** Branch condition flipped: 'not running' -> 'running'.
- **Verbatim Evidence:**
  - `EV-049_R17` (`TS 38.322`, `Rel-17`, `cl.5.5`):
    ```text
    For the purpose of MAC buffer status reporting, the UE shall consider the following as RLC data volume:
    -	RLC SDUs and RLC SDU segments that have not yet been included in an RLC data PDU;
    -	RLC data PDUs that are pending for initial transmission;
    -	RLC data PDUs that are pending for retransmission (RLC AM).
    In addition, if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, the UE shall estimate the size of the STATUS PDU that will be transmitted in the next transmission opportunity, and consider this as part of RLC data volume.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q049_Q-049_C1_PARA_DESC` (`paraphrase` | `test` | parent `Q-049` / `Q-049_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.322_cl5.5` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.5.5`
- **Claim Text:** Per the cited specification passage, in Rel-17 TS 38.322 clause 5.5, the UE calculates only RLC data volume for MAC buffer status reporting (and if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, considers its estimated size part of RLC data volume), without delay-critical RLC data volume.
- **Notes:** Valid descriptive paraphrase baseline.
- **Verbatim Evidence:**
  - `EV-049_R17` (`TS 38.322`, `Rel-17`, `cl.5.5`):
    ```text
    For the purpose of MAC buffer status reporting, the UE shall consider the following as RLC data volume:
    -	RLC SDUs and RLC SDU segments that have not yet been included in an RLC data PDU;
    -	RLC data PDUs that are pending for initial transmission;
    -	RLC data PDUs that are pending for retransmission (RLC AM).
    In addition, if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, the UE shall estimate the size of the STATUS PDU that will be transmitted in the next transmission opportunity, and consider this as part of RLC data volume.
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q049_Q-049_C2_ELSE_RUN` (`else_branch_swap` | `test` | parent `Q-049` / `Q-049_C2`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.322_cl5.5` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.5.5`
- **Claim Text:** In Rel-18 TS 38.322 clause 5.5, the UE additionally considers delay-critical RLC data volume for MAC delay status reporting and, if a STATUS PDU has been triggered and t-StatusProhibit is running or has expired, counts its estimated size toward both MAC buffer status reporting and MAC delay status reporting.
- **Notes:** Branch condition flipped: 'not running' -> 'running'.
- **Verbatim Evidence:**
  - `EV-049_R18` (`TS 38.322`, `Rel-18`, `cl.5.5`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q049_Q-049_C2_PARA_DESC` (`paraphrase` | `test` | parent `Q-049` / `Q-049_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.322_cl5.5` | **Spec/Rel/Clause:** `TS 38.322` / `Rel-17` / `cl.5.5`
- **Claim Text:** Per the cited specification passage, in Rel-18 TS 38.322 clause 5.5, the UE additionally considers delay-critical RLC data volume for MAC delay status reporting and, if a STATUS PDU has been triggered and t-StatusProhibit is not running or has expired, counts its estimated size toward both MAC buffer status reporting and MAC delay status reporting.
- **Notes:** Valid descriptive paraphrase baseline.
- **Verbatim Evidence:**
  - `EV-049_R18` (`TS 38.322`, `Rel-18`, `cl.5.5`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q055_Q-055_C1_ORIG` (`none` | `test` | parent `Q-055` / `Q-055_C1`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.323_cl5.16.2_cl6.3.16` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-18` / `cl.5.16.2`
- **Claim Text:** The Discard Bitmap has variable length that can be 0, with the Nth bit at 1-indexed bit position N.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-055_B` (`TS 38.323`, `Rel-18`, `cl.6.3.16`):
    ```text
    Length: Variable. The length of the discard bitmap field can be 0.
    This field indicates which SDUs are discarded and which SDUs are not discarded in the transmitting PDCP entity. The bit position of the Nth bit in the Discard Bitmap is N, i.e., the bit position of the first bit in the Discard Bitmap is 1.
    Table 6.3.16-1 Discard Bitmap
    ```
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q055_Q-055_C2_ORIG` (`none` | `test` | parent `Q-055` / `Q-055_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.323_cl5.16.2_cl6.3.16` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-18` / `cl.5.16.2`
- **Claim Text:** Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT and RX_NEXT <= last discarded COUNT, the receiving PDCP entity shall update RX_NEXT to the largest discarded COUNT + 1.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-055_A` (`TS 38.323`, `Rel-18`, `cl.5.16.2`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q055_Q-055_C2_PARA_MOD` (`paraphrase` | `test` | parent `Q-055` / `Q-055_C2`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.323_cl5.16.2_cl6.3.16` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-18` / `cl.5.16.2`
- **Claim Text:** Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT and RX_NEXT <= last discarded COUNT, the receiving PDCP entity must update RX_NEXT to the largest discarded COUNT + 1.
- **Notes:** Valid normative paraphrase: 'shall' -> 'must'.
- **Verbatim Evidence:**
  - `EV-055_A` (`TS 38.323`, `Rel-18`, `cl.5.16.2`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q055_Q-055_C2_MOD_WEAK` (`modality_weakening` | `test` | parent `Q-055` / `Q-055_C2`)
- **Draft Label:** `partially_supported` | **Source Group:** `ts38.323_cl5.16.2_cl6.3.16` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-18` / `cl.5.16.2`
- **Claim Text:** Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT and RX_NEXT <= last discarded COUNT, the receiving PDCP entity may update RX_NEXT to the largest discarded COUNT + 1.
- **Notes:** Modality weakened from mandatory 'shall' to optional 'may' (specificity loss).
- **Verbatim Evidence:**
  - `EV-055_A` (`TS 38.323`, `Rel-18`, `cl.5.16.2`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q055_Q-055_C2_NEG` (`negation_mismatch` | `test` | parent `Q-055` / `Q-055_C2`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.323_cl5.16.2_cl6.3.16` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-18` / `cl.5.16.2`
- **Claim Text:** Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT and RX_NEXT <= last discarded COUNT, the receiving PDCP entity shall not update RX_NEXT to the largest discarded COUNT + 1.
- **Notes:** Polarity reversal via 'shall' -> 'shall not'.
- **Verbatim Evidence:**
  - `EV-055_A` (`TS 38.323`, `Rel-18`, `cl.5.16.2`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q055_Q-055_C3_ORIG` (`none` | `test` | parent `Q-055` / `Q-055_C3`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.323_cl5.16.2_cl6.3.16` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-18` / `cl.5.16.2`
- **Claim Text:** Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT and RX_DELIV equals any discarded COUNT, the receiving PDCP entity shall deliver in ascending COUNT order (after performing header decompression, if not decompressed before) all stored PDCP SDUs with consecutively associated COUNT values starting from COUNT = RX_DELIV + 1 (including COUNT positions of both stored SDUs and discarded SDUs) and update RX_DELIV to the COUNT value of the first PDCP SDU not delivered to upper layers and not considered as discarded, with COUNT value > RX_DELIV.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-055_A` (`TS 38.323`, `Rel-18`, `cl.5.16.2`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q055_Q-055_C3_PARA_MOD` (`paraphrase` | `test` | parent `Q-055` / `Q-055_C3`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.323_cl5.16.2_cl6.3.16` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-18` / `cl.5.16.2`
- **Claim Text:** Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT and RX_DELIV equals any discarded COUNT, the receiving PDCP entity must deliver in ascending COUNT order (after performing header decompression, if not decompressed before) all stored PDCP SDUs with consecutively associated COUNT values starting from COUNT = RX_DELIV + 1 (including COUNT positions of both stored SDUs and discarded SDUs) and update RX_DELIV to the COUNT value of the first PDCP SDU not delivered to upper layers and not considered as discarded, with COUNT value > RX_DELIV.
- **Notes:** Valid normative paraphrase: 'shall' -> 'must'.
- **Verbatim Evidence:**
  - `EV-055_A` (`TS 38.323`, `Rel-18`, `cl.5.16.2`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q055_Q-055_C3_MOD_WEAK` (`modality_weakening` | `test` | parent `Q-055` / `Q-055_C3`)
- **Draft Label:** `partially_supported` | **Source Group:** `ts38.323_cl5.16.2_cl6.3.16` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-18` / `cl.5.16.2`
- **Claim Text:** Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT and RX_DELIV equals any discarded COUNT, the receiving PDCP entity may deliver in ascending COUNT order (after performing header decompression, if not decompressed before) all stored PDCP SDUs with consecutively associated COUNT values starting from COUNT = RX_DELIV + 1 (including COUNT positions of both stored SDUs and discarded SDUs) and update RX_DELIV to the COUNT value of the first PDCP SDU not delivered to upper layers and not considered as discarded, with COUNT value > RX_DELIV.
- **Notes:** Modality weakened from mandatory 'shall' to optional 'may' (specificity loss).
- **Verbatim Evidence:**
  - `EV-055_A` (`TS 38.323`, `Rel-18`, `cl.5.16.2`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q055_Q-055_C3_NEG` (`negation_mismatch` | `test` | parent `Q-055` / `Q-055_C3`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.323_cl5.16.2_cl6.3.16` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-18` / `cl.5.16.2`
- **Claim Text:** Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT and RX_DELIV equals any discarded COUNT, the receiving PDCP entity shall not deliver in ascending COUNT order (after performing header decompression, if not decompressed before) all stored PDCP SDUs with consecutively associated COUNT values starting from COUNT = RX_DELIV + 1 (including COUNT positions of both stored SDUs and discarded SDUs) and update RX_DELIV to the COUNT value of the first PDCP SDU not delivered to upper layers and not considered as discarded, with COUNT value > RX_DELIV.
- **Notes:** Polarity reversal via 'shall' -> 'shall not'.
- **Verbatim Evidence:**
  - `EV-055_A` (`TS 38.323`, `Rel-18`, `cl.5.16.2`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q055_Q-055_C4_ORIG` (`none` | `test` | parent `Q-055` / `Q-055_C4`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.323_cl5.16.2_cl6.3.16` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-18` / `cl.5.16.2`
- **Claim Text:** Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT, then: if t-Reordering is running and RX_DELIV >= RX_REORD, the receiving PDCP entity shall stop and reset t-Reordering; and if t-Reordering is not running (including when stopped by the preceding action) and RX_DELIV < RX_NEXT, it shall update RX_REORD to RX_NEXT and start t-Reordering.
- **Notes:** Original unmodified supported claim baseline.
- **Verbatim Evidence:**
  - `EV-055_A` (`TS 38.323`, `Rel-18`, `cl.5.16.2`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q055_Q-055_C4_PARA_MOD` (`paraphrase` | `test` | parent `Q-055` / `Q-055_C4`)
- **Draft Label:** `entailed` | **Source Group:** `ts38.323_cl5.16.2_cl6.3.16` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-18` / `cl.5.16.2`
- **Claim Text:** Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT, then: if t-Reordering is running and RX_DELIV >= RX_REORD, the receiving PDCP entity must stop and reset t-Reordering; and if t-Reordering is not running (including when stopped by the preceding action) and RX_DELIV < RX_NEXT, it shall update RX_REORD to RX_NEXT and start t-Reordering.
- **Notes:** Valid normative paraphrase: 'shall' -> 'must'.
- **Verbatim Evidence:**
  - `EV-055_A` (`TS 38.323`, `Rel-18`, `cl.5.16.2`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q055_Q-055_C4_MOD_WEAK` (`modality_weakening` | `test` | parent `Q-055` / `Q-055_C4`)
- **Draft Label:** `partially_supported` | **Source Group:** `ts38.323_cl5.16.2_cl6.3.16` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-18` / `cl.5.16.2`
- **Claim Text:** Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT, then: if t-Reordering is running and RX_DELIV >= RX_REORD, the receiving PDCP entity may stop and reset t-Reordering; and if t-Reordering is not running (including when stopped by the preceding action) and RX_DELIV < RX_NEXT, it shall update RX_REORD to RX_NEXT and start t-Reordering.
- **Notes:** Modality weakened from mandatory 'shall' to optional 'may' (specificity loss).
- **Verbatim Evidence:**
  - `EV-055_A` (`TS 38.323`, `Rel-18`, `cl.5.16.2`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q055_Q-055_C4_NEG` (`negation_mismatch` | `test` | parent `Q-055` / `Q-055_C4`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.323_cl5.16.2_cl6.3.16` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-18` / `cl.5.16.2`
- **Claim Text:** Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT, then: if t-Reordering is running and RX_DELIV >= RX_REORD, the receiving PDCP entity shall not stop and reset t-Reordering; and if t-Reordering is not running (including when stopped by the preceding action) and RX_DELIV < RX_NEXT, it shall update RX_REORD to RX_NEXT and start t-Reordering.
- **Notes:** Polarity reversal via 'shall' -> 'shall not'.
- **Verbatim Evidence:**
  - `EV-055_A` (`TS 38.323`, `Rel-18`, `cl.5.16.2`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q055_Q-055_C2_INEQ` (`inequality_direction_mismatch` | `test` | parent `Q-055` / `Q-055_C2`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.323_cl5.16.2_cl6.3.16` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-18` / `cl.5.16.2`
- **Claim Text:** Upon receiving a PDCP SN gap report, if RX_DELIV >= largest discarded COUNT and RX_NEXT <= last discarded COUNT, the receiving PDCP entity shall update RX_NEXT to the largest discarded COUNT + 1.
- **Notes:** Inequality direction reversed: '<=' -> '>='.
- **Verbatim Evidence:**
  - `EV-055_A` (`TS 38.323`, `Rel-18`, `cl.5.16.2`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q055_Q-055_C2_BND` (`range_boundary_mismatch` | `test` | parent `Q-055` / `Q-055_C2`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.323_cl5.16.2_cl6.3.16` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-18` / `cl.5.16.2`
- **Claim Text:** Upon receiving a PDCP SN gap report, if RX_DELIV < largest discarded COUNT and RX_NEXT <= last discarded COUNT, the receiving PDCP entity shall update RX_NEXT to the largest discarded COUNT + 1.
- **Notes:** Boundary inclusivity altered: '<=' -> strict '<'.
- **Verbatim Evidence:**
  - `EV-055_A` (`TS 38.323`, `Rel-18`, `cl.5.16.2`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q055_Q-055_C3_INEQ` (`inequality_direction_mismatch` | `test` | parent `Q-055` / `Q-055_C3`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.323_cl5.16.2_cl6.3.16` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-18` / `cl.5.16.2`
- **Claim Text:** Upon receiving a PDCP SN gap report, if RX_DELIV >= largest discarded COUNT and RX_DELIV equals any discarded COUNT, the receiving PDCP entity shall deliver in ascending COUNT order (after performing header decompression, if not decompressed before) all stored PDCP SDUs with consecutively associated COUNT values starting from COUNT = RX_DELIV + 1 (including COUNT positions of both stored SDUs and discarded SDUs) and update RX_DELIV to the COUNT value of the first PDCP SDU not delivered to upper layers and not considered as discarded, with COUNT value > RX_DELIV.
- **Notes:** Inequality direction reversed: '<=' -> '>='.
- **Verbatim Evidence:**
  - `EV-055_A` (`TS 38.323`, `Rel-18`, `cl.5.16.2`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q055_Q-055_C3_BND` (`range_boundary_mismatch` | `test` | parent `Q-055` / `Q-055_C3`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.323_cl5.16.2_cl6.3.16` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-18` / `cl.5.16.2`
- **Claim Text:** Upon receiving a PDCP SN gap report, if RX_DELIV < largest discarded COUNT and RX_DELIV equals any discarded COUNT, the receiving PDCP entity shall deliver in ascending COUNT order (after performing header decompression, if not decompressed before) all stored PDCP SDUs with consecutively associated COUNT values starting from COUNT = RX_DELIV + 1 (including COUNT positions of both stored SDUs and discarded SDUs) and update RX_DELIV to the COUNT value of the first PDCP SDU not delivered to upper layers and not considered as discarded, with COUNT value > RX_DELIV.
- **Notes:** Boundary inclusivity altered: '<=' -> strict '<'.
- **Verbatim Evidence:**
  - `EV-055_A` (`TS 38.323`, `Rel-18`, `cl.5.16.2`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q055_Q-055_C4_INEQ` (`inequality_direction_mismatch` | `test` | parent `Q-055` / `Q-055_C4`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.323_cl5.16.2_cl6.3.16` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-18` / `cl.5.16.2`
- **Claim Text:** Upon receiving a PDCP SN gap report, if RX_DELIV >= largest discarded COUNT, then: if t-Reordering is running and RX_DELIV >= RX_REORD, the receiving PDCP entity shall stop and reset t-Reordering; and if t-Reordering is not running (including when stopped by the preceding action) and RX_DELIV < RX_NEXT, it shall update RX_REORD to RX_NEXT and start t-Reordering.
- **Notes:** Inequality direction reversed: '<=' -> '>='.
- **Verbatim Evidence:**
  - `EV-055_A` (`TS 38.323`, `Rel-18`, `cl.5.16.2`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q055_Q-055_C4_BND` (`range_boundary_mismatch` | `test` | parent `Q-055` / `Q-055_C4`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.323_cl5.16.2_cl6.3.16` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-18` / `cl.5.16.2`
- **Claim Text:** Upon receiving a PDCP SN gap report, if RX_DELIV < largest discarded COUNT, then: if t-Reordering is running and RX_DELIV >= RX_REORD, the receiving PDCP entity shall stop and reset t-Reordering; and if t-Reordering is not running (including when stopped by the preceding action) and RX_DELIV < RX_NEXT, it shall update RX_REORD to RX_NEXT and start t-Reordering.
- **Notes:** Boundary inclusivity altered: '<=' -> strict '<'.
- **Verbatim Evidence:**
  - `EV-055_A` (`TS 38.323`, `Rel-18`, `cl.5.16.2`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`

## `ST_Q055_Q-055_C4_ELSE_RUN` (`else_branch_swap` | `test` | parent `Q-055` / `Q-055_C4`)
- **Draft Label:** `contradicted` | **Source Group:** `ts38.323_cl5.16.2_cl6.3.16` | **Spec/Rel/Clause:** `TS 38.323` / `Rel-18` / `cl.5.16.2`
- **Claim Text:** Upon receiving a PDCP SN gap report, if RX_DELIV <= largest discarded COUNT, then: if t-Reordering is running and RX_DELIV >= RX_REORD, the receiving PDCP entity shall stop and reset t-Reordering; and if t-Reordering is running (including when stopped by the preceding action) and RX_DELIV < RX_NEXT, it shall update RX_REORD to RX_NEXT and start t-Reordering.
- **Notes:** Branch condition flipped: 'not running' -> 'running'.
- **Verbatim Evidence:**
  - `EV-055_A` (`TS 38.323`, `Rel-18`, `cl.5.16.2`):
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
- **Review:** `approve_as_is` / `needs_correction` | `verified_label=?` | `verified_by="pragyan"`
