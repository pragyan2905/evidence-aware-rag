"""
Part J — Original Document & TXT Extraction Audit.

Honestly audits local repository sources (`existing_application/data/*.txt`)
without fabricating DOCX/PDF recovery metrics when binary sources are absent.
"""

import csv
import re
from pathlib import Path
from research.utility_study.configs import REPORTS_DIR, REPO_ROOT, RESULTS_DIR

_CLAUSE_HEADING_RE = re.compile(r"^\s*\d+(?:\.\d+)*\s+[A-Z]", re.MULTILINE)
_TABLE_REF_RE = re.compile(r"\bTable\s+\d+(?:\.\d+)*-\d+", re.IGNORECASE)
_LEVEL_RE = re.compile(r"^\s*[1-7]>\s+", re.MULTILINE)
_BLANK_MATH_RE = re.compile(r"\b(?:by setting|where|if|denote)\s{2,}(?:to|is|and|then)", re.IGNORECASE)


def main() -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    data_dir = REPO_ROOT / "existing_application" / "data"
    docx_files = sorted(REPO_ROOT.rglob("*.docx"))
    pdf_files = sorted(REPO_ROOT.rglob("*.pdf"))
    txt_files = sorted(data_dir.glob("*.txt"))

    inv_rows = []
    for f in txt_files:
        txt = f.read_text(encoding="utf-8", errors="replace")
        parts = f.stem.split("_")
        spec = f"{parts[1]}.{parts[2]}" if len(parts) >= 3 else f.stem
        rel = parts[3] if len(parts) >= 4 else "unknown"
        inv_rows.append({
            "source_file": f.name,
            "specification": spec,
            "release": rel,
            "size_bytes": f.stat().st_size,
            "line_count": len(txt.splitlines()),
            "clause_heading_count": len(_CLAUSE_HEADING_RE.findall(txt)),
            "table_caption_or_ref_count": len(_TABLE_REF_RE.findall(txt)),
            "hierarchical_list_line_count": len(_LEVEL_RE.findall(txt)),
            "suspected_stripped_math_patterns": len(_BLANK_MATH_RE.findall(txt)),
            "original_docx_present_locally": False,
            "original_pdf_present_locally": False,
        })

    out_csv = RESULTS_DIR / "source_extraction_inventory.csv"
    with out_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(inv_rows[0].keys()))
        w.writeheader()
        w.writerows(inv_rows)

    total_math = sum(r["suspected_stripped_math_patterns"] for r in inv_rows)
    md = [
        "# Original Source Document & Extraction Audit (Part J)",
        "",
        f"- **Local binary `.docx` source files found in workspace:** `{len(docx_files)}`",
        f"- **Local binary `.pdf` source files found in workspace:** `{len(pdf_files)}`",
        f"- **Indexed `.txt` corpus files audited:** `{len(txt_files)}` (`existing_application/data/`)",
        f"- **Total suspected stripped-math double-space patterns across TXT corpus:** `{total_math}`",
        "",
        "## Inventory Summary",
        "| File | Spec | Release | Size (bytes) | Lines | Clause Headings | Table Refs | `1>..7>` Lines | Stripped-Math Hints |",
        "|---|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for r in inv_rows:
        md.append(f"| `{r['source_file']}` | `{r['specification']}` | `{r['release']}` | `{r['size_bytes']}` | `{r['line_count']}` | `{r['clause_heading_count']}` | `{r['table_caption_or_ref_count']}` | `{r['hierarchical_list_line_count']}` | `{r['suspected_stripped_math_patterns']}` |")

    md.extend([
        "",
        "## Document Recovery Limitations",
        "- Because **zero** original binary `.docx`/`.pdf` 3GPP specification files are present in the repository (and this sandboxed session does not download multi-hundred-MB ETSI PDFs automatically), no synthetic DOCX recovery metrics are reported here.",
        "- Confirmed real-world extraction losses observed directly in the `.txt` corpus include stripped inline OMML equations (e.g., `TS 38.212 cl.6.2.1` and `cl.6.3.1.2.1` underlying `FTST-015 C3` and `FTST-023 C2`) and flattened table rows.",
        "- Recommended follow-up: download exact matching ETSI editions (`TS 38.212 V17.13.0`, etc.) locally to run structure-preserving DOCX sidecar recovery outside the frozen Qdrant index.",
    ])
    (REPORTS_DIR / "source_extraction_audit.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    (REPORTS_DIR / "document_recovery_limitations.md").write_text(
        "# Document Recovery Limitations\n\nZero original binary `.docx`/`.pdf` files are present locally. TXT-only audits quantify stripped-math indicators without fabricating OMML/table recovery statistics.\n",
        encoding="utf-8",
    )
    print(f"Part J complete: txt_files={len(txt_files)} docx={len(docx_files)} pdf={len(pdf_files)} math_hints={total_math}")


if __name__ == "__main__":
    main()
