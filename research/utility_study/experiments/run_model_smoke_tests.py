"""Part F4 — Local smoke tests for DeBERTa-MNLI (cached) and MiniCheck-Flan-T5-Large."""

import json
import os
import platform
import time
from typing import Any, Dict, List

from research.utility_study.configs import DEFAULT_MINICHECK_MODEL, REPORTS_DIR, RESULTS_DIR
from research.utility_study.technical_warnings import check_claim_stv
from research.utility_study.verifiers.deberta_adapter import DeBERTaVerifierAdapter
from research.utility_study.verifiers.minicheck_adapter import MiniCheckVerifierAdapter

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

    # MiniCheck availability check (local cache first, no long blocking download in offline sandbox)
    mc = MiniCheckVerifierAdapter(model_name=DEFAULT_MINICHECK_MODEL, local_files_only=True)
    mc_status = {"model_name": DEFAULT_MINICHECK_MODEL, "cached_locally": False, "error": None, "load_latency_ms": 0.0, "results": []}
    try:
        mc.load()
        mc_status["cached_locally"] = True
        mc_status["model_revision"] = mc.model_revision
        mc_status["load_latency_ms"] = mc.load_latency_ms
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
        f"- **`{DEFAULT_MINICHECK_MODEL}`:** **{'AVAILABLE' if mc_status['cached_locally'] else 'NOT CACHED LOCALLY (adapter & tests ready)'}**",
    ]
    if mc_status["error"]:
        md.append(f"  - Offline check detail: `{mc_status['error'][:260]}`")
        md.append("  - **To enable online caching later:** run `python3 -c \"from research.utility_study.verifiers.minicheck_adapter import MiniCheckVerifierAdapter; m=MiniCheckVerifierAdapter(local_files_only=False); m.load()\"` once with internet access.")
    (REPORTS_DIR / "model_availability.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    rt_md = [
        "# Smoke-Test Runtime Profile (Engineering Fixtures Only)",
        "",
        "| Case | DeBERTa Verdict | Entail | Contra | Lat (ms) | STV Warning(s) |",
        "|---|---|---:|---:|---:|---|",
    ]
    for r in deb_rows:
        d = r["deberta"]
        rt_md.append(f"| `{r['case_id']}` | `{d['verdict']}` | `{d['support_score']}` | `{d['contradiction_score']}` | `{d['latency_ms']}` | `{', '.join(r['stv_warnings'])}` |")
    (REPORTS_DIR / "runtime_profile.md").write_text("\n".join(rt_md) + "\n", encoding="utf-8")
    print(f"Smoke tests done: deberta_cases={len(deb_rows)} minicheck_cached={mc_status['cached_locally']}")


if __name__ == "__main__":
    main()
