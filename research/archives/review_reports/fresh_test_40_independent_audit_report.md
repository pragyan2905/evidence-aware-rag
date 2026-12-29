# Fresh Held-Out Test (`FTST-001`–`FTST-040`) Independent Corpus Audit & Lock Report

> **Status:** Locked & human-verified (`annotation_status="verified"`, `verified_by="pragyan"`) in `research/data/questions/fresh_test_40_verified.jsonl` (`sha256: 47c4854edaa01f3d1c1ac4311e8bc5ef50eabcc06de2f343ebe5caec4b0bdf72`, `n=40`, `67` gold claims). Supersedes reviewed draft `fresh_test_40_reviewed_draft.jsonl` (`sha256: ea3d5e276fa5b2756e426a5b1b3450a272aa185afd3870a5fd25e7d854b93118`) after aligning `FTST-001_C1` (`release_version="Rel-17"`, `value=null`, `modality=null`) with the calibration convention. **Zero held-out evaluations executed.**

---

## 1. Input Integrity, Archive & Frozen Hashes Verified

- **Archived original draft:** `research/results/raw/fresh_test_40_draft_pre_review_archive.jsonl` (`sha256: 10a1b492c354f31620109288520f0f736d4f8bd528d7b719e41bf1e3aa8230c3` — exact match to `validation_summary.json`).
- **Imported proposal SHA-256:** `cf037307f3bdaededf7483ff1c379b0ea29beefde577db6854850aaa2e8d818a` (exact match).
- **Combined dataset validation (`validate_benchmark_dataset` on fresh `20 cal + 40 test`):** `valid=True`, `total_items=60`, `errors=[]`, `warnings=[]`.
- **Frozen pipeline & methodology verified untouched:**
  - `frozen_v2_sha256`: `8ab8267d4ef6550eac6f6e70a595c51d6e733dff20eb5c6d856a6da9bd594b14`
  - `frozen_v3_core_10_sha256`: `7798c279b1d40efbe3ee806d379d6f0f74bf7217649eb29ad1fdbf18c27b9208`
  - `frozen_v3_eval_sha256`: `7f4799911976bacf5ef859fc89e390764ac5629bbd4daf3155809bb7ad1b82ad`
  - `frozen_C12_policy_sha256`: `c2ec2ca745ae4efb5e7b2ff6ce8ec92ddcbad3a1c3296460df0cd7a4bed1244b`

---

## 2. Independent Search Audit of `FTST-001`–`FTST-006` Across All 8 Rel-17 Specs

**Indexed Rel-17 editions checked:** `TS 38.211 V17.10.0`, `TS 38.212 V17.13.0`, `TS 38.213 V17.13.0`, `TS 38.214 V17.16.0`, `TS 38.321 V17.15.0`, `TS 38.322 V17.4.0`, `TS 38.323 V17.5.0`, `TS 38.331 V17.17.0`.

| ID | Proposal Clause | Rel-17 Terms Searched Across All 8 Files | Rel-17 Hits | Independent Ruling & Action |
|---|---|---|---:|---|
| **`FTST-001`** | `38.321 cl.5.22.1.11` | `TX carrier (re-)selection`, `sl-DefaultTxConfigIndex`, `sl-threshCBR-FreqReselection`, `sl-threshCBR-FreqKeeping` | **`sl-DefaultTxConfigIndex` = 5 hits in `ts_38_321_rel17.txt` (`cl.5.22.1.1`) + 1 ASN.1 hit in `38.331`** | **DISAGREEMENT / REPLACED:** Rel-17 `cl.5.22.1.1` defines `sl-defaultTxConfigIndex` CBR fallback when CBR measurements are unavailable. Replaced `FTST-001` with **`TS 38.321 cl.5.33` (`First PUSCH transmission of RACH-less handover`)**: `RACH-less`/`rach-Less` = **0 hits** across all 8 Rel-17 files. |
| `FTST-002` | `38.331 cl.5.10.1.3` | `multicast MCCH`, `RRC_INACTIVE multicast`, `MCCH modification period`, `MCCH.*bitmap` | `0` for `multicast MCCH`; `1` broadcast `MCCH` (`5.9.1.3`) | **CONFIRMED** (`multicast MCCH` absent from indexed Rel-17; broadcast `MCCH` is distinct in `5.9.1.3`). |
| `FTST-003` | `38.211 cl.8.4.1.6.3` | `SL PRS`, `SL-PRS`, `sidelink PRS`, `sl-PRS-starting-symbol` | `0` across all 8 files | **CONFIRMED** absent from indexed Rel-17 corpus (`sl-PRS` topical sibling of `FCAL-001` with disjoint clause & parameter). |
| `FTST-004` | `38.214 cl.5.2.2.2.10` | `Doppler codebook`, `predicted PMI`, `paramCombination-Doppler`, `typeII-Doppler` | `0` across all 8 files | **CONFIRMED** absent from indexed Rel-17 corpus (`-r18` suffix avoided in question). |
| `FTST-005` | `38.321 cl.5.22.1.3.4` | `SL-PRS`, `sl-PRS`, `12 LSB`, `set the Source ID` | `0` for `SL-PRS` & `12 LSB`; `21` general unicast `Source Layer-2 ID` | **CONFIRMED** absent from indexed Rel-17 corpus (SL-PRS initial dedicated-pool 12-bit Source ID absent). |
| `FTST-006` | `38.331 cl.5.10.3.1` | `multicast MRB`, `PDCP COUNT non-synchroni[sz]ation`, `not synchroni[sz]ed`, `PTM update` | `55` general `multicast MRB`; `0` for non-synchronization / `PTM update` | **CONFIRMED** (`RRC_INACTIVE` multicast MRB COUNT non-synchronization indication absent from indexed Rel-17). |

### Replacement Draft Exposed for Manual Review (`FTST-001` → `TS 38.321 cl.5.33`)
- **Replacement Question (`draft_unverified`):** *"In 3GPP TS 38.321 Release 17, when cg-RRC-Configuration is not configured during a RACH-less handover first PUSCH transmission, what information shall the MAC entity indicate to lower layers if tci-StateID is configured?"*
- **Draft Expected Answer:** *"Insufficient evidence in the indexed Release 17 corpus to answer this question. The supplied evidence is from Release 18; do not transfer the Release 18 rule to Release 17."*
- **Verbatim Quote:** `indicate to lower layers the TCI state information included in tci-StateID.`
- **Verbatim Rel-18 Evidence (`TS 38.321 V18.11.0 cl.5.33`):**
  ```text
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

---

## 3. Source Isolation & Normalized Overlap Audit

- **Exact `(ts_number, clause_id)` & `source_group` overlap:** **`0`** against `fresh_benchmark_exclusion_manifest.json` (`72` prior Qs, `187` stress-test parents, `84` excluded clauses, `60` excluded groups) and **`0`** against `fresh_calibration_20_verified.jsonl` (`38.321:5.33` verified unused in both).
- **Structural parent-child clause relationships (`9` cross-split ancestor links across `6` test items, `0` child-in-prior links, `2` within-item links; zero shared passage text):**
  - **Test clause whose ancestor clause appears in prior/cal/exclusion manifest (`9` links):**
    - `FTST-007` (`38.212:7.3.1.2`, `38.212:7.3.1.2.1`) ← parent `38.212:7.3.1` (`FCAL-013`) [`2` links]
    - `FTST-009` (`38.214:5.1.2.2.2`) ← parents `38.214:5.1` (`Q-020`, `exclusion_manifest`) and `38.214:5.1.2.2` (`FCAL-007`) [`2` links]
    - `FTST-017` (`38.214:5.1.2.2.3`) ← parents `38.214:5.1` (`Q-020`, `exclusion_manifest`) and `38.214:5.1.2.2` (`FCAL-007`) [`2` links; corrected from previous `FTST-018` mislabel]
    - `FTST-023` (`38.212:6.3.1.2.1`) ← parent `38.212:6.3.1` (`Q-006`, `exclusion_manifest`) [`1` link]
    - `FTST-025` (`38.214:5.1.2.3`) ← parent `38.214:5.1` (`Q-020`, `exclusion_manifest`) [`1` link]
    - `FTST-033` (`38.214:5.1.3.1`) ← parent `38.214:5.1` (`Q-020`, `exclusion_manifest`) [`1` link]
  - **Test clause whose descendant clause appears in prior/cal/manifest:** `0` links.
  - **Internal `FTST` ↔ `FTST` parent-child links (`2` within-item links, `0` cross-item links):**
    - `FTST-007` (`38.212:7.3.1.2.1`) ← `FTST-007` (`38.212:7.3.1.2`)
    - `FTST-039` (`38.212:6.3.2.4.1.1`) ← `FTST-039` (`38.212:6.3.2.4.1`) *(clarification: sits under `38.212:6.3.2.4.1`, not `6.3.1`)*
- **Three normalized 100-char boilerplate overlaps audited (`0` overlap in queried gold facts):**
  1. `FTST-011` (`38.322 cl.4.2.1.3.2`) ↔ `FCAL-009` (`38.322 cl.4.2.1.2.2`): `11` shingles on the shared standard RLC initial segmentation clause preamble (`"...fit within the total size of RLC PDU(s) indicated by lower layer"`). Queries **AM retransmission re-segmentation capability & unlimited count** (distinct from `FCAL-009` UM initial segmentation). **Preserved** under the registered `(spec, clause_id)` & `source_group` protocol as permitted standard boilerplate.
  2. `FTST-032` (`38.213 cl.19.2`) ↔ `Q-048`: `4` shingles on standard QCL wording (`"...quasi co-located with respect to average gain and quasi co-location 'typeA' or 'typeD' properties"`). Queries **`sdt-SearchSpace` common search space fallback** (distinct clause & distinct fact). **Preserved** and disclosed.
  3. `FTST-040` (`38.213 cl.7.2`) ↔ `FCAL-002` (`38.213 cl.9.3.1`): `16` shingles on the standard TS 38.213 MCG/SCG section preamble (`"If the UE is configured with a SCG, the UE shall apply the procedures described in this clause for both MCG and SCG"`). Queries **secondary PUCCH group `primary cell` & `pdsch-HARQ-ACK-Codebook-secondaryPUCCHgroup-r16`**. **Preserved** and disclosed.
- **Explicit child-clause headings (`FTST-007`, `FTST-039`):** Independently verified directly in `TS 38.212 V17.13.0 (2025-12)`: `7.3.1.2.1\tFormat 1_0` (`FTST-007`) and `6.3.2.4.1.1\tHARQ-ACK` (`FTST-039`) are genuine child headings enclosed under parent-labelled passages (`7.3.1.2` and `6.3.2.4.1`).

---

## 4. Per-Item Summary (`FTST-001`–`FTST-040`, `67` Draft Gold Claims)

- **`FTST-001`:** Replaced (`38.321 cl.5.22.1.11` → `38.321 cl.5.33` RACH-less handover) — **sole disagreement** after Rel-17 corpus verification (`sl-defaultTxConfigIndex` found in Rel-17 `cl.5.22.1.1`); gold claim aligned with calibration convention (`release_version="Rel-17"`, `value=null`, `modality=null`) while preserving Rel-18 `cl.5.33` evidence.
- **`FTST-002`–`FTST-040` (`39/40`):** Accepted all `39` reviewed revisions (`0` quote mismatches, `0` missing attribute values, `0` invented equations); all `40` items locked & verified (`annotation_status="verified"`, `verified_by="pragyan"`).
- **Distribution (`test=40`, `67` gold claims):** `conditional_requirement=19`, `numeric_parameter=7`, `insufficient_evidence=6`, `direct_factual=4`, `normative_modality=3`, `entity_relationship=1`.
