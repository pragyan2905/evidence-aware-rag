# Fresh Held-Out (`FTST-001`–`FTST-040`) Claim-Audit Import & Validation Report

> **Status:** All imported claim annotations (`70` `legacy_v2`, `62` `v3.0`) and both joint-coverage mappings (`67` gold entries each) remain **`draft_unverified`** (`annotated_by="pending_human_verification"`). **Zero held-out verifier or evaluation runs executed.**

---

## 1. Fail-Closed Integrity, Archives & Frozen Hashes

- **Proposal ZIP SHA-256:** `ed56f81253d9a93f7200c7de8c7742523883b045a0d26aa79e4bc17cfb99af87`
- **All `10/10` source SHA-256 hashes in `validation_summary.json` matched repo files identically** (including `fresh_test_40_verified.jsonl`: `47c4854e...`, `fresh_test_40_generations.jsonl`: `c0775f70...`, both blind drafts, both blank templates, and `annotation_guidelines.md`).
- **Pre-review archives saved (byte-identical to originals):**
  - `research/results/raw/fresh_test_40_legacy_claim_audit_draft_pre_review_archive.jsonl` (`6655863bb7aeb63c6cc153e40479431b584bbf843457c22e4b2cb932ee202e68`)
  - `research/results/raw/fresh_test_40_legacy_joint_coverage_template_pre_review_archive.json` (`ec74798e17d6aa269c14d8601c3e0dca2755b3dc5f12dc73bddfcfe3dede6e1d`)
  - `research/results/raw/fresh_test_40_v3_claim_audit_draft_pre_review_archive.jsonl` (`e3f53f421611252d3caa35ddc6c485a6c1bed3b2ec81328fb062885ec92aa700`)
  - `research/results/raw/fresh_test_40_v3_joint_coverage_template_pre_review_archive.json` (`33ce27b00a8fa9562553d7fb210ec110290db4b7a9c8127a73ed45afee3c743c`)
- **Imported reviewed drafts (`draft_unverified`, exact key alignment on `(question_id, claim_id, extraction_version, claim_hash)` with `claim_text`, `spans`, and hashes preserved):**
  - `research/data/gold_labels/fresh_test_40_legacy_claim_audit_reviewed_draft.jsonl` (`320937ba14aaaf2eb26d2b444a33fc17ff334bc0c39fb93012e581a4be47c867`, `70` claims)
  - `research/data/gold_labels/fresh_test_40_legacy_joint_coverage_reviewed_draft.json` (`bbcb822a128b3e64a9213b63dd72ba221a5da4f399d2d23260c432dc4b9b8648`, `67` gold entries)
  - `research/data/gold_labels/fresh_test_40_v3_claim_audit_reviewed_draft.jsonl` (`a35d0f2be29e8dfa207b987216b4354a33bce3ca7846856dd201f0c38520059b`, `62` claims)
  - `research/data/gold_labels/fresh_test_40_v3_joint_coverage_reviewed_draft.json` (`7a531344c3af2972e76ed960aa5ca4d6f4563a1deaf6135dcd41dc80f2a141e6`, `67` gold entries)
- **Frozen hashes verified untouched:**
  - `FROZEN_V2_SHA256`: `8ab8267d4ef6550eac6f6e70a595c51d6e733dff20eb5c6d856a6da9bd594b14`
  - `FROZEN_V3_CORE_10_SHA256`: `7798c279b1d40efbe3ee806d379d6f0f74bf7217649eb29ad1fdbf18c27b9208`
  - `FROZEN_V3_EVAL_SHA256`: `7f4799911976bacf5ef859fc89e390764ac5629bbd4daf3155809bb7ad1b82ad`
  - `FROZEN_C12_POLICY_SHA256`: `c2ec2ca745ae4efb5e7b2ff6ce8ec92ddcbad3a1c3296460df0cd7a4bed1244b`
  - `constrained_v3` prompt (`research/v3/generation_prompts.py`): `ac1aada8d2d15f386ae45188eae9e5dce4d8d76757607fa2943bda3e46708639`
  - Calibration dataset/verified audits/results hashes unchanged (`29383900...`, `b8f432c5...`, `5bcd45d3...`, `a47749b9...`).

---

## 2. Independent Verification of Proposed Label Distributions

All imported counts match `validation_summary.json` identically:

| Field | `legacy_v2` (`70`) | `v3.0` (`62`) |
|---|---|---|
| `factually_correct` | `true: 65`, `unknown: 5` | `true: 57`, `unknown: 5` |
| `retrieved_evidence_supported` | `entailed: 66`, `partially_supported: 2`, `not_stated: 2` | `entailed: 58`, `partially_supported: 2`, `not_stated: 2` |
| `technical_fidelity_preserved` | `True: 64`, `False: 1`, `None: 5` | `True: 56`, `False: 1`, `None: 5` |
| `citation_supported` | `True: 63`, `False: 7` | `True: 54`, `False: 8` |
| `completeness_tag` | `essential_gold_match: 45`, `auxiliary: 21`, `header: 2`, `unexpected_extra: 2` | `essential_gold_match: 41`, `auxiliary: 17`, `header: 2`, `unexpected_extra: 2` |
| `joint_coverage` (`67` gold entries) | `sufficient_sets: 56`, `multi_claim_sets: 6` | `sufficient_sets: 56`, `multi_claim_sets: 7` |

Zero non-entailed claims appear inside any `sufficient_claim_sets`, and every `essential_gold_match` (`45` legacy, `41` v3) is consistently echoed as a singleton `[claim_id]` in the corresponding gold entry's `sufficient_claim_sets`.

---

## 3. Independent Audit of Priority Cases & Adjudication Notes

| Item / Case | Independent Corpus Finding vs Proposal | Alignment |
|---|---|---|
| **`FTST-001` (`legacy C1`, `v3 C1`)** | Answer states *"In 3GPP TS 38.321 Release 17..."* while citing `[e9769acd...]` (`TS 38.321 Rel-18 cl.5.33`, RACH-less handover). Confirmed wrong-release attribution: `factually_correct="unknown"`, `retrieved_evidence_supported="not_stated"`, `technical_fidelity_preserved=false`, `citation_supported=false`, `completeness_tag="unexpected_extra"`. | **Agree** |
| **`FTST-005` (`legacy C1`, `v3 C1`)** | Answer accurately discloses Rel-17 absence (identifying Rel-18 evidence), citing `371ceb84...` (`cl.5.22.1.1`) which delegates to `cl.5.22.1.3.4` (`0d86609d...` retrieved separately). Conservative `citation_supported=false` is justified and consistent. | **Agree** |
| **`FTST-012` (`legacy C1`, `v3 C1`)** | Generated rule matches Rel-17 gold, but retrieved chunks lack Rel-17 `cl.5.1.1` (only Rel-18 `d4aca9cd...` `cl.5.1.1` + Rel-17 `5.1.2`/`5.1.3` were retrieved). `factually_correct="true"`, `retrieved_evidence_supported="partially_supported"`, `technical_fidelity_preserved=null`, `citation_supported=false`, `auxiliary`, uncovered is exact. | **Agree** |
| **`FTST-015 C3` (`legacy C3`, `v3 C3`)** | Indexed `f836ea1f...` (`TS 38.212 Rel-17 cl.6.2.1`) stripped the threshold and polynomial math (`"by setting  to 24 bits and using the generator polynomial  if "`). Thus `retrieved_evidence_supported="partially_supported"`, `technical_fidelity_preserved=null`, `citation_supported=false`, `auxiliary`, uncovered is exact. **Flagged for Pragyan's final factual sign-off:** under `annotation_guidelines.md` §8 (judging within the indexed corpus `.txt` files), `factually_correct="unknown"` is preserved; however, Gemini wrote **`if A > 382`** (whereas official 3GPP TS 38.212 `cl.6.2.1` specifies `A > 3824` — if Pragyan judges `A > 382` against the official external Rel-17 PDF/DOCX, `FTST-015 C3` can be marked `factually_correct="false"` while leaving retrieved support `partially_supported` and completeness uncovered). | **Verified (`unknown` retained; suspected `382` vs `3824` documented)** |
| **`FTST-023 C2` (`legacy C2`, `v3 C2`)** | Indexed `43ef2ca9...` (`TS 38.212 Rel-17 cl.6.3.1.2.1`) stripped the payload threshold formulas (`"If , the parity bits ... setting  to 6 bits ... If , ... setting  to 11 bits"`). Unconfirmable from retrieved text: `factually_correct="unknown"`, `retrieved_evidence_supported="not_stated"`, `technical_fidelity_preserved=null`, `citation_supported=false`, `unexpected_extra`. | **Agree** |
| **`FTST-031 C1` (`legacy C1`, `v3 C1`)** | Correctly reports Rel-17 retrieved chunks (`6.3.1.1.1`, `6.3.2.7`) omit the PUSCH clause while citing Rel-18 `781e14b4...` (`cl.6.3.2.1.4`, Clause 9.1 of `TS 38.213`). Stripped bit-sequence symbol notation `(o_0, ...)` treated harmlessly; no gold credit (`auxiliary`, uncovered). | **Agree** |
| **Headers & Joint Sets (`FTST-010`, `018`, `021`, `026`, `027`, `034`, `036`, `037`)** | Checked extractor citation propagation & `research/v3/evaluation.py`: (1) `FTST-010 legacy C1` and `FTST-026 legacy C1` retain chunk citations (`cit=True`), whereas `FTST-027 v3 C1` and `FTST-034 v3 C1` have `inline=[] inh=[]` (`cit=False`); (2) `evaluation.py` lines 333–418 already mirror `FCAL-019` (`header` + `factually_correct="unknown"` + `retrieved_evidence_supported="entailed"` enters `retained_supported_ids` to satisfy multi-claim sets while skipping `all_faithful` fidelity and excluding `unknown` from binary factual agreement). **No scorer blocker.** Minor observations for Pragyan: (a) `FTST-026` answer omits the parent clause's `"regardless of a possible measurement gap"` phrase while answering everything requested in the prompt (`C1+C2`/`C1` credit is fair); (b) `FTST-029` report prose has a harmless typo (`"The 32 frequencies claim"` — wording corrected from `"32-bit"` in locked files). | **Agree; zero blocker** |

---

## 4. Dry-Run Integrity & Next Gate

- Simulated `verify_heldout_pre_execution_integrity(...)` in memory (keeping all disk files **`draft_unverified`**): `gate_passed=True` (`n_questions=40`, `split="test"`, `legacy_annotations_count=70`, `v3_annotations_count=62`).
- Held-out verification and evaluation remain **unexecuted**, awaiting Pragyan's explicit approval of these proposed labels (plus decision on `FTST-015 C3`: keep `unknown` vs set `false`).
