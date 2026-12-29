"""Part F4 — Local smoke tests for DeBERTa-MNLI (cached) and MiniCheck-Flan-T5-Large (official protocol)."""

import json
import os
import platform
import time
from typing import Any, Dict, List

from research.utility_study.configs import (
    DEFAULT_MINICHECK_MODEL,
    DEFAULT_MINICHECK_REVISION,
    REPORTS_DIR,
    RESULTS_DIR,
)
from research.utility_study.technical_warnings import check_claim_stv
from research.utility_study.verifiers.deberta_adapter import DeBERTaVerifierAdapter
from research.utility_study.verifiers.minicheck_adapter import MiniCheckVerifierAdapter

# Official MiniCheck model-card / README examples for sanity validation
OFFICIAL_MINICHECK_EXAMPLES = [
    (
        "MC_OFFICIAL_1",
        "The students are preparing for an examination.",
        "A group of students gather in the school library to study for their upcoming final exams.",
        True,
    ),
    (
        "MC_OFFICIAL_2",
        "The students are on vacation.",
        "A group of students gather in the school library to study for their upcoming final exams.",
        False,
    ),
]

SMOKE_CASES = [
    ("SMK_SUP", "The maximum supported size of a PDCP SDU is 9000 bytes.", "The maximum supported size of a PDCP SDU is 9000 bytes.", "Rel-17"),
    ("SMK_UNSUP", "The maximum supported size of a PDCP SDU is 4096 bytes.", "The maximum supported size of a PDCP SDU is 9000 bytes.", "Rel-17"),
    ("SMK_UNIT_EQ", "The maximum supported size of a PDCP SDU is 72000 bits.", "The maximum supported size of a PDCP SDU is 9000 bytes.", "Rel-17"),
    ("SMK_UNIT_BAD", "The maximum supported size of a PDCP SDU is 9000 bits.", "The maximum supported size of a PDCP SDU is 9000 bytes.", "Rel-17"),
    ("SMK_MOD_STR", "The UE shall assume the same precoding is applied.", "The UE may assume the same precoding is applied.", "Rel-17"),
    ("SMK_REL_BAD", "In 3GPP TS 38.321 Release 17, the MAC entity shall indicate the TCI state.", "In 3GPP TS 38.321 Release 18, the MAC entity shall indicate the TCI state.", "Rel-18"),
    ("SMK_ASN_OK", "If pdsch-HARQ-ACK-Codebook-secondaryPUCCHgroup-r16 is provided in Release 17, it replaces pdsch-HARQ-ACK-Codebook.", "If pdsch-HARQ-ACK-Codebook-secondaryPUCCHgroup-r16 is provided, pdsch-HARQ-ACK-Codebook is replaced.", "Rel-17"),
    ("SMK_HEADER", "When upper layers request an RLC entity release, the UE shall:", "When upper layers request an RLC entity release, the UE shall: discard all RLC SDUs.", "Rel-17"),
]


def main() -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    # DeBERTa-MNLI cached smoke test
    deb = DeBERTaVerifierAdapter(local_files_only=True)
    t0 = time.perf_counter()
    deb.load()
    deb_load_ms = round((time.perf_counter() - t0) * 1000.0, 2)
    deb_rows: List[Dict[str, Any]] = []
    for cid, claim, ev, rel in SMOKE_CASES:
        out = deb.verify(cid, claim, ev, {"chunk_id": cid, "release_version": rel})
        stv_w = [w.model_dump(mode="json") for w in check_claim_stv(cid, claim, ev, [cid], evidence_release=rel)]
        deb_rows.append({"case_id": cid, "deberta": out.model_dump(mode="json"), "stv_warnings": [w["warning_type"] for w in stv_w]})

    # MiniCheck official-protocol smoke test (pinned revision, local offline cache)
    mc = MiniCheckVerifierAdapter(
        model_name=DEFAULT_MINICHECK_MODEL,
        revision=DEFAULT_MINICHECK_REVISION,
        allow_diagnostic_tokenizer=True,
        local_files_only=True,
    )
    mc_status: Dict[str, Any] = {
        "model_name": DEFAULT_MINICHECK_MODEL,
        "pinned_revision": DEFAULT_MINICHECK_REVISION,
        "input_format": "predict: {doc}</s>{claim}",
        "label_token_ids": [3, 209],
        "cached_locally": False,
        "error": None,
        "load_latency_ms": 0.0,
        "official_example_validation": [],
        "official_examples_all_passed": False,
        "results": [],
    }
    try:
        mc.load()
        mc_status["cached_locally"] = True
        mc_status["model_revision"] = mc.model_revision
        mc_status["load_latency_ms"] = mc.load_latency_ms
        all_ok = True
        for cid, claim, ev, exp_sup in OFFICIAL_MINICHECK_EXAMPLES:
            res = mc.verify(cid, claim, ev, {"chunk_id": cid}).model_dump(mode="json")
            reference = {"MC_OFFICIAL_1": 0.98059237, "MC_OFFICIAL_2": 0.00712131}[cid]
            passed = (res["predicted_support"] == exp_sup and res["support_score"] is not None
                      and abs(res["support_score"] - reference) <= 0.001)
            all_ok = all_ok and passed
            mc_status["official_example_validation"].append({
                "case_id": cid,
                "expected_support": exp_sup,
                "reference_score": reference,
                "predicted_support": res["predicted_support"],
                "support_score": res["support_score"],
                "passed": passed,
                "latency_ms": res["latency_ms"],
                "input_token_count": res["input_token_count"],
                "sentence_tokenizer": res["native_metadata"].get("sentence_tokenizer"),
            })
        mc_status["official_examples_all_passed"] = all_ok
        for cid, claim, ev, rel in SMOKE_CASES:
            mc_status["results"].append(mc.verify(cid, claim, ev, {"chunk_id": cid}).model_dump(mode="json"))
        mc.unload()
    except Exception as exc:
        mc_status["error"] = f"{type(exc).__name__}: {exc}"

    payload = {
        "environment": {
            "python": platform.python_version(),
            "platform": platform.platform(),
            "machine": platform.machine(),
            "cwd": os.getcwd(),
        },
        "previous_smoke_test_archive": "research/utility_study/results/archives/minicheck_smoke_test_pre_official_fix_archive.json",
        "deberta_load_latency_ms": deb_load_ms,
        "deberta_model_revision": deb.inner.model_revision,
        "deberta_smoke_results": deb_rows,
        "minicheck": mc_status,
    }
    (RESULTS_DIR / "minicheck_smoke_test.json").write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    md = [
        "# Model Availability & Runtime Profile",
        "",
        f"- **Environment:** Python `{platform.python_version()}`, `{platform.platform()}`, `{platform.machine()}`.",
        f"- **`DeBERTa-v3-base-mnli-fever-anli`:** **AVAILABLE (cached locally)** | rev `{deb.inner.model_revision}` | load `{deb_load_ms} ms` | device `cpu`.",
        f"- **`{DEFAULT_MINICHECK_MODEL}`:** **{'AVAILABLE (cached locally, official protocol)' if mc_status['cached_locally'] else 'NOT CACHED LOCALLY'}** | pinned rev `{DEFAULT_MINICHECK_REVISION}` | load `{mc_status['load_latency_ms']} ms`.",
        f"  - Official format: `predict: {{doc}}</s>{{claim}}`, decoder start token `0`, label token IDs `[3, 209]` (`3`=no support, `209`=support), word-count chunking (`500` words, max aggregation).",
        f"  - Official model-card examples passed: **`{mc_status['official_examples_all_passed']}`** (`{sum(1 for x in mc_status['official_example_validation'] if x['passed'])}/{len(mc_status['official_example_validation'])}`).",
        "  - Previous incorrect prompt/token smoke-test results archived at `research/utility_study/results/archives/minicheck_smoke_test_pre_official_fix_archive.json`.",
    ]
    if mc_status["error"]:
        md.append(f"  - Error: `{mc_status['error'][:260]}`")
    (REPORTS_DIR / "model_availability.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    rt_md = [
        "# Smoke-Test Runtime Profile (Engineering Fixtures Only)",
        "",
        "## Official MiniCheck-Flan-T5-Large Model-Card Validation",
        "",
        "| Case | Expected | Predicted | Support Prob | Pass | Lat (ms) |",
        "|---|---|---|---:|---|---:|",
    ]
    for r in mc_status["official_example_validation"]:
        rt_md.append(f"| `{r['case_id']}` | `{r['expected_support']}` | `{r['predicted_support']}` | `{r['support_score']}` | `{r['passed']}` | `{r['latency_ms']}` |")

    rt_md.extend([
        "",
        "## 3GPP Engineering Smoke Fixtures",
        "",
        "| Case | DeBERTa Verdict | Entail | Contra | MiniCheck Verdict | MC Prob | STV Warning(s) |",
        "|---|---|---:|---:|---|---:|---|",
    ])
    mc_by_id = {r["claim_id"]: r for r in mc_status["results"]}
    for r in deb_rows:
        d = r["deberta"]
        m = mc_by_id.get(r["case_id"], {})
        rt_md.append(
            f"| `{r['case_id']}` | `{d['verdict']}` | `{d['support_score']}` | `{d['contradiction_score']}` | "
            f"`{m.get('verdict', 'n/a')}` | `{m.get('support_score', 'n/a')}` | `{', '.join(r['stv_warnings'])}` |"
        )
    (REPORTS_DIR / "runtime_profile.md").write_text("\n".join(rt_md) + "\n", encoding="utf-8")
    if not mc_status["official_examples_all_passed"]:
        raise RuntimeError(f"MiniCheck reference parity failed: {mc_status['error'] or mc_status['official_example_validation']}")
    print(f"Smoke tests done: deberta_cases={len(deb_rows)} minicheck_cached={mc_status['cached_locally']} official_ok={mc_status['official_examples_all_passed']}")


if __name__ == "__main__":
    main()
