"""
Download and extract 3GPP Technical Specifications (.docx -> plain text) from the
official 3GPP FTP server. Supports selecting the release and recording a SHA-256
manifest for reproducible corpus builds.

Usage:
    python3 existing_application/scripts/fetch_3gpp.py --release 18
"""

import argparse
import ftplib
import glob
import hashlib
import json
import os
import shutil
import xml.etree.ElementTree as ET
import zipfile
from datetime import datetime, timezone
from typing import Dict, List

TARGET_SPECS = [
    "38.331",  # RRC
    "38.211",  # PHY channels
    "38.212",  # PHY multiplexing
    "38.213",  # PHY control
    "38.214",  # PHY data
    "38.321",  # MAC
    "38.322",  # RLC
    "38.323",  # PDCP
]

FTP_HOST = "ftp.3gpp.org"
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.dirname(SCRIPT_DIR)
REPO_ROOT = os.path.dirname(BACKEND_DIR)
DATA_DIR = os.path.join(BACKEND_DIR, "data")
TMP_DIR = os.path.join(DATA_DIR, "tmp")
W_NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def extract_text_from_docx(docx_path: str) -> str:
    """Extract non-empty paragraphs using python-docx when available, else stdlib XML parsing."""
    try:
        from docx import Document

        doc = Document(docx_path)
        return "\n".join(p.text for p in doc.paragraphs if p.text.strip())
    except ImportError:
        pass

    paragraphs: List[str] = []
    with zipfile.ZipFile(docx_path, "r") as zf:
        xml_bytes = zf.read("word/document.xml")
    root = ET.fromstring(xml_bytes)
    body = root.find(f"{W_NS}body")
    if body is None:
        return ""
    for p in body.findall(f"{W_NS}p"):
        parts: List[str] = []
        for elem in p.iter():
            if elem.tag == f"{W_NS}t" and elem.text:
                parts.append(elem.text)
            elif elem.tag == f"{W_NS}tab":
                parts.append("\t")
            elif elem.tag in (f"{W_NS}br", f"{W_NS}cr"):
                parts.append("\n")
        line = "".join(parts).strip()
        if line:
            paragraphs.append(line)
    return "\n".join(paragraphs)


def clear_tmp_dir() -> None:
    if os.path.isdir(TMP_DIR):
        shutil.rmtree(TMP_DIR)
    os.makedirs(TMP_DIR, exist_ok=True)


def download_and_parse(release: int, specs: List[str], series: str = "38_series") -> Dict:
    os.makedirs(DATA_DIR, exist_ok=True)
    clear_tmp_dir()

    ftp_dir = f"/Specs/latest/Rel-{release}/{series}/"
    print(f"Connecting to {FTP_HOST} ({ftp_dir})...")

    ftp = ftplib.FTP(FTP_HOST, timeout=60)
    ftp.login()
    ftp.cwd(ftp_dir)
    files = sorted(ftp.nlst())

    manifest_entries = []

    try:
        for spec in specs:
            spec_prefix = spec.replace(".", "")
            matching = [f for f in files if f.startswith(f"{spec_prefix}-") and f.endswith(".zip")]
            if not matching:
                print(f"[-] Could not find zip file for TS {spec} in {ftp_dir}")
                continue

            target_file = matching[-1]
            zip_path = os.path.join(TMP_DIR, target_file)

            print(f"[+] Downloading {target_file} for TS {spec} (Rel-{release})...")
            with open(zip_path, "wb") as f:
                ftp.retrbinary(f"RETR {target_file}", f.write)

            zip_sha256 = sha256_file(zip_path)

            with zipfile.ZipFile(zip_path, "r") as zip_ref:
                zip_ref.extractall(TMP_DIR)

            docx_files = sorted(glob.glob(os.path.join(TMP_DIR, "*.docx")))
            if not docx_files:
                print(f"  [!] No .docx found inside {target_file}")
                clear_tmp_dir()
                continue

            docx_path = docx_files[0]
            print(f"  > Extracting text from {os.path.basename(docx_path)}...")
            text = extract_text_from_docx(docx_path)

            if text:
                out_filename = f"ts_{spec.replace('.', '_')}_rel{release}.txt"
                out_path = os.path.join(DATA_DIR, out_filename)
                header = f"3GPP TS {spec} Release {release}\n====================\n\n"
                with open(out_path, "w", encoding="utf-8") as f:
                    f.write(header + text)

                manifest_entries.append({
                    "spec": spec,
                    "release": f"Rel-{release}",
                    "ftp_archive": target_file,
                    "docx_file": os.path.basename(docx_path),
                    "archive_sha256": zip_sha256,
                    "output_file": out_filename,
                    "output_sha256": sha256_file(out_path),
                    "chars": len(header + text),
                })
                print(f"  > Saved {out_filename} ({len(header + text):,} chars)")

            clear_tmp_dir()
    finally:
        ftp.quit()
        if os.path.isdir(TMP_DIR):
            shutil.rmtree(TMP_DIR)

    return {
        "release": f"Rel-{release}",
        "ftp_host": FTP_HOST,
        "ftp_dir": ftp_dir,
        "fetched_at_utc": datetime.now(timezone.utc).isoformat(),
        "specs": manifest_entries,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Fetch 3GPP TS documents from ftp.3gpp.org.")
    parser.add_argument("--release", type=int, default=18, help="3GPP release number (e.g. 17, 18).")
    parser.add_argument("--series", default="38_series", help="3GPP FTP series folder.")
    parser.add_argument("--specs", nargs="+", default=TARGET_SPECS, help="Space-separated TS numbers.")
    parser.add_argument("--manifest-out", default=None, help="Path to write download manifest JSON.")
    args = parser.parse_args()

    manifest = download_and_parse(release=args.release, specs=args.specs, series=args.series)
    manifest_out = args.manifest_out or os.path.join(
        REPO_ROOT, "research", "data", "raw", f"manifest_rel{args.release}.json"
    )
    os.makedirs(os.path.dirname(manifest_out), exist_ok=True)
    with open(manifest_out, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    print(f"Done! Manifest saved to {os.path.relpath(manifest_out, REPO_ROOT)}")


if __name__ == "__main__":
    main()
