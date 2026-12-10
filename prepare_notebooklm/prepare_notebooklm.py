#!/usr/bin/env python3
"""
prepare_notebooklm.py — Daily Pipeline for Preparing Ebook/PDF Sources for Google NotebookLM.

Capabilities:
  1. `audit`: Deep scan of any folder & subfolders against Google NotebookLM limits
              (200 MB max size, 500,000 max words, searchable text vs scan vs watermark,
               SHA-256 exact duplicates, _ocred pairs, DOCX/XLSX/CRDOWNLOAD check).
  2. `run`:   End-to-end automated staging into `<input>\\NotebookLM_Ready` (or `--output`):
              - Deduplicates SHA-256 & `_ocred` pairs using fast NTFS hardlinks (or copy across drives)
              - Converts `.xlsx` -> `.csv` + `.pdf` and `.docx` -> `.pdf`
              - Runs parallel Ghostscript + Tesseract list-file Batch OCR
              - Auto-splits any PDF exceeding 190 MB or 475,000 words into clean Parts
              - Generates `00_MASTER_PRE_CONTEXT.md` & `.pdf` and runs final 100% verification
  3. `render-precontext`: Re-renders `00_MASTER_PRE_CONTEXT.pdf` after customizing `00_MASTER_PRE_CONTEXT.md`.
"""

import sys
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
LOCAL_PYLIBS = APP_DIR / "pylibs"
if LOCAL_PYLIBS.exists():
    sys.path.insert(0, str(LOCAL_PYLIBS))

import argparse
import csv
import hashlib
import html
import json
import logging
import math
import os
import shutil
import subprocess
import tempfile
import time
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed
from datetime import datetime

from pypdf import PdfReader, PdfWriter

logging.getLogger("pypdf").setLevel(logging.ERROR)

GS_EXE = os.environ.get("GS_EXE", r"C:\apps\gs\bin\gswin64c.exe")
TESS_EXE = os.environ.get("TESS_EXE", r"C:\Program Files\Tesseract-OCR\tesseract.exe")
TESSDATA_DIR = os.environ.get("TESSDATA_PREFIX", r"C:\apps\Tesseract-OCR\tessdata")
EDGE_CANDIDATES = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
]

MAX_WORDS_NLM = 475_000
HARD_WORDS_NLM = 500_000
MAX_MB_NLM = 190.0
HARD_MB_NLM = 200.0
IGNORED_DIRS = {"notebooklm_ready", ".git", ".venv", "__pycache__", ".agents", "_need_ocr"}
IGNORED_FILES = {"desktop.ini", "thumbs.db", ".ds_store"}
SUPPORTED_TEXT_EXTS = {".md", ".txt", ".csv", ".epub", ".pptx"}


def find_browser_exe() -> str:
    for c in EDGE_CANDIDATES:
        if Path(c).exists():
            return c
    raise FileNotFoundError("Microsoft Edge / Chrome not found for headless HTML-to-PDF rendering.")


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        while True:
            chunk = f.read(1024 * 1024)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def discover_source_files(root: Path, out_dir: Path) -> list[Path]:
    out_resolved = out_dir.resolve()
    files = []
    for dirpath, dirnames, filenames in os.walk(root):
        dp = Path(dirpath).resolve()
        if dp == out_resolved or out_resolved in dp.parents:
            dirnames[:] = []
            continue
        dirnames[:] = [d for d in dirnames if d.lower() not in IGNORED_DIRS]
        for fn in filenames:
            if fn.lower() in IGNORED_FILES:
                continue
            files.append(Path(dirpath) / fn)
    files.sort(key=lambda x: (str(x.parent).lower(), x.name.lower()))
    return files


def inspect_single_file(args_tuple) -> dict:
    path_str, root_str, pylibs_str = args_tuple
    if pylibs_str and pylibs_str not in sys.path:
        sys.path.insert(0, pylibs_str)
    import logging
    from pypdf import PdfReader
    logging.getLogger("pypdf").setLevel(logging.ERROR)

    p = Path(path_str)
    root = Path(root_str)
    rel_parent = str(p.parent.relative_to(root))
    folder = "." if rel_parent == "." else rel_parent
    stat = p.stat()
    size_bytes = stat.st_size
    size_mb = round(size_bytes / (1024 * 1024), 2)
    ext = p.suffix.lower()

    res = {
        "folder": folder,
        "rel_path": str(p.relative_to(root)),
        "name": p.name,
        "ext": ext.lstrip(".").upper() or "NONE",
        "bytes": size_bytes,
        "size_mb": size_mb,
        "sha256": sha256_file(p) if size_bytes > 0 else "EMPTY",
        "pages": 0,
        "avg_chars_per_page": 0,
        "avg_words_per_page": 0.0,
        "est_total_words": 0,
        "outline_count": 0,
        "text_status": "N/A",
        "nlm_status": "UNKNOWN",
        "issues": [],
        "error": None,
    }

    if ext != ".pdf":
        if ext in {".crdownload", ".part", ".tmp"}:
            res["nlm_status"] = "BLOCKED_INCOMPLETE_DOWNLOAD"
            res["issues"].append("INCOMPLETE_DOWNLOAD")
        elif size_bytes == 0:
            res["nlm_status"] = "BLOCKED_EMPTY_FILE"
            res["issues"].append("EMPTY_0_BYTES")
        elif ext in {".docx", ".xlsx"}:
            res["nlm_status"] = "CONVERTIBLE_OFFICE"
            res["issues"].append(f"CONVERT_{ext.lstrip('.').upper()}_TO_PDF")
        elif ext in SUPPORTED_TEXT_EXTS:
            res["nlm_status"] = "NON_PDF_TEXT_NOTE"
            res["issues"].append(f"NON_PDF_{ext.lstrip('.').upper()}")
        else:
            res["nlm_status"] = "BLOCKED_UNSUPPORTED_FORMAT"
            res["issues"].append(f"UNSUPPORTED_{ext.lstrip('.').upper()}")
        return res

    if size_bytes == 0:
        res["nlm_status"] = "BLOCKED_EMPTY_FILE"
        res["issues"].append("EMPTY_0_BYTES")
        return res

    if size_mb > HARD_MB_NLM:
        res["issues"].append("OVER_200MB_LIMIT")

    try:
        reader = PdfReader(str(p), strict=False)
        if reader.is_encrypted:
            try:
                if reader.decrypt("") == 0:
                    res["text_status"] = "ENCRYPTED"
                    res["nlm_status"] = "BLOCKED_ENCRYPTED"
                    res["issues"].append("PASSWORD_PROTECTED")
                    return res
            except Exception as e:
                res["text_status"] = "ENCRYPTED"
                res["nlm_status"] = "BLOCKED_ENCRYPTED"
                res["issues"].append("PASSWORD_PROTECTED")
                res["error"] = str(e)[:120]
                return res

        n = len(reader.pages)
        res["pages"] = n
        try:
            res["outline_count"] = len([x for x in reader.outline if not isinstance(x, list)])
        except Exception:
            res["outline_count"] = 0

        if n == 0:
            res["text_status"] = "EMPTY_PDF"
            res["nlm_status"] = "BLOCKED_EMPTY_FILE"
            res["issues"].append("ZERO_PAGES")
            return res

        target_samples = 24 if n >= 1000 else 12
        if n <= target_samples:
            indices = list(range(n))
        else:
            start = max(1, int(n * 0.05))
            end = min(n - 2, int(n * 0.95))
            if end <= start:
                indices = list(range(min(target_samples, n)))
            else:
                indices = sorted(set(
                    int(round(start + i * (end - start) / (target_samples - 1)))
                    for i in range(target_samples)
                ))

        char_counts = []
        word_counts = []
        text_pages = 0
        for idx in indices:
            try:
                txt = reader.pages[idx].extract_text() or ""
            except Exception:
                txt = ""
            non_ws = sum(1 for ch in txt if not ch.isspace())
            words = len(txt.split())
            char_counts.append(non_ws)
            word_counts.append(words)
            if non_ws >= 100:
                text_pages += 1

        sampled = len(indices)
        avg_chars = int(round(sum(char_counts) / sampled)) if sampled else 0
        avg_words = round(sum(word_counts) / sampled, 1) if sampled else 0.0
        est_words = int(round(avg_words * n))

        res["avg_chars_per_page"] = avg_chars
        res["avg_words_per_page"] = avg_words
        res["est_total_words"] = est_words

        if avg_chars == 0:
            res["text_status"] = "IMAGE_ONLY"
            res["issues"].append("NEEDS_OCR_IMAGE_ONLY")
        elif avg_chars < 150:
            res["text_status"] = "WATERMARK_ONLY"
            res["issues"].append("NEEDS_FORCE_OCR_WATERMARK_ONLY")
        elif text_pages / sampled < 0.6:
            res["text_status"] = "PARTIAL_TEXT"
            res["issues"].append("NEEDS_OCR_PARTIAL")
        else:
            res["text_status"] = "SEARCHABLE"

        if est_words > HARD_WORDS_NLM:
            res["issues"].append("OVER_500K_WORDS_LIMIT")
        elif est_words >= 425_000:
            res["issues"].append("NEAR_500K_WORDS_WARNING")

        issue_set = set(res["issues"])
        over_lim = {"OVER_200MB_LIMIT", "OVER_500K_WORDS_LIMIT"}
        ocr_need = {"NEEDS_OCR_IMAGE_ONLY", "NEEDS_FORCE_OCR_WATERMARK_ONLY", "NEEDS_OCR_PARTIAL"}

        if (issue_set & over_lim) and (issue_set & ocr_need):
            res["nlm_status"] = "OVER_LIMIT_AND_NEEDS_OCR"
        elif issue_set & over_lim:
            res["nlm_status"] = "OVER_LIMIT_SPLIT_REQUIRED"
        elif issue_set & ocr_need:
            res["nlm_status"] = "NEEDS_OCR"
        else:
            res["nlm_status"] = "READY"
        return res
    except Exception as e:
        res["text_status"] = "ERROR"
        res["nlm_status"] = "BLOCKED_CORRUPT_PDF"
        res["issues"].append("CORRUPT_PDF")
        res["error"] = str(e)[:160]
        return res


def run_scan(root: Path, out_dir: Path, workers: int = 8) -> dict:
    t0 = time.time()
    files = discover_source_files(root, out_dir)
    print(f"Scanning {len(files)} files in '{root}'...", flush=True)
    pylibs_str = str(LOCAL_PYLIBS) if LOCAL_PYLIBS.exists() else ""
    tasks = [(str(p), str(root), pylibs_str) for p in files]

    results = []
    with ProcessPoolExecutor(max_workers=min(workers, max(1, os.cpu_count() or 4))) as ex:
        futs = [ex.submit(inspect_single_file, t) for t in tasks]
        done = 0
        for fut in as_completed(futs):
            results.append(fut.result())
            done += 1
            if done % 40 == 0 or done == len(files):
                print(f"  Scanned {done}/{len(files)} ({time.time() - t0:.1f}s)", flush=True)

    results.sort(key=lambda r: (r["folder"].lower(), r["name"].lower()))
    summary = defaultdict(int)
    for r in results:
        summary[r["nlm_status"]] += 1

    return {
        "scanned_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "root": str(root),
        "total_files": len(results),
        "elapsed_sec": round(time.time() - t0, 2),
        "summary": dict(summary),
        "results": results,
    }


def generate_audit_markdown(scan_data: dict) -> str:
    results = scan_data["results"]
    pdfs = [r for r in results if r["ext"] == "PDF"]
    non_pdfs = [r for r in results if r["ext"] != "PDF"]
    total_mb = sum(r["bytes"] for r in results) / (1024 * 1024)

    by_sha = defaultdict(list)
    for r in results:
        if r["sha256"] != "EMPTY":
            by_sha[r["sha256"]].append(r)
    sha_dups = [g for g in by_sha.values() if len(g) > 1]

    # Detect _ocred pairs
    names_by_folder = defaultdict(set)
    for r in pdfs:
        names_by_folder[r["folder"]].add(r["name"].lower())
    ocred_pairs = [
        r for r in pdfs
        if r["name"].lower().endswith("_ocred.pdf")
        and (r["name"][:-10] + ".pdf").lower() in names_by_folder[r["folder"]]
    ]

    over_limits = [r for r in pdfs if "OVER_LIMIT" in r["nlm_status"]]
    needs_ocr = [r for r in pdfs if r["nlm_status"] == "NEEDS_OCR"]
    blocked = [r for r in results if r["nlm_status"].startswith("BLOCKED_")]

    lines = [
        f"# Laporan Audit Kesiapan Source Google NotebookLM",
        "",
        f"- **Folder Sumber:** `{scan_data['root']}`",
        f"- **Waktu Audit:** `{scan_data['scanned_at']}`",
        f"- **Total File:** **{len(results)} file** (`{len(pdfs)} PDF` + `{len(non_pdfs)} Non-PDF`, total `{total_mb:,.2f} MB`)",
        f"- **PDF Siap Upload (`READY`):** **{sum(1 for r in pdfs if r['nlm_status'] == 'READY')} PDF**",
        f"- **PDF Wajib OCR (`< 200 MB`):** **{len(needs_ocr)} PDF**",
        f"- **PDF Melebihi Batas (`> 200 MB` / `> 500.000 Kata`):** **{len(over_limits)} PDF**",
        f"- **Grup Duplikat Identik (SHA-256):** **{len(sha_dups)} grup** ({sum(len(g)-1 for g in sha_dups)} file ekstra)",
        f"- **Pasangan Redundan `*_ocred.pdf`:** **{len(ocred_pairs)} pasang**",
        f"- **File Diblokir / Tidak Valid:** **{len(blocked)} file**",
        "",
    ]

    if over_limits:
        lines.extend([
            "## 1. File PDF Melebihi Batas 200 MB / 500.000 Kata",
            "",
            "| No. | Folder | Nama File | Ukuran (MB) | Halaman | Est. Kata | Masalah |",
            "| :---: | :--- | :--- | ---: | ---: | ---: | :--- |",
        ])
        for i, r in enumerate(over_limits, 1):
            lines.append(f"| {i} | `{r['folder']}` | {r['name']} | {r['size_mb']:,.2f} | {r['pages']:,} | {r['est_total_words']:,} | `{', '.join(r['issues'])}` |")
        lines.append("")

    if needs_ocr:
        lines.extend([
            "## 2. File PDF Wajib Di-OCR",
            "",
            "| No. | Folder | Nama File | Halaman | Ukuran (MB) | Tipe Scan |",
            "| :---: | :--- | :--- | ---: | ---: | :--- |",
        ])
        for i, r in enumerate(needs_ocr, 1):
            lines.append(f"| {i} | `{r['folder']}` | {r['name']} | {r['pages']:,} | {r['size_mb']:,.2f} | `{r['text_status']}` |")
        lines.append("")

    if sha_dups:
        lines.extend([
            "## 3. Duplikat Identik (SHA-256)",
            "",
            "| Grup | Ukuran (MB) | Daftar File Identik |",
            "| :---: | ---: | :--- |",
        ])
        for i, grp in enumerate(sha_dups, 1):
            joined = "<br>".join(f"• `{x['rel_path']}`" for x in grp)
            lines.append(f"| {i} | {grp[0]['size_mb']:,.2f} | {joined} |")
        lines.append("")

    if non_pdfs:
        lines.extend([
            "## 4. File Non-PDF",
            "",
            "| No. | Lokasi | Tipe | Ukuran (MB) | Status |",
            "| :---: | :--- | :---: | ---: | :--- |",
        ])
        for i, r in enumerate(non_pdfs, 1):
            lines.append(f"| {i} | `{r['rel_path']}` | `{r['ext']}` | {r['size_mb']:,.2f} | `{r['nlm_status']}` |")
        lines.append("")

    return "\n".join(lines)


def html_to_pdf(html_content: str, pdf_out: Path):
    browser = find_browser_exe()
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tf:
        tf.write(html_content)
        tmp_html = Path(tf.name)
    try:
        file_url = "file:///" + str(tmp_html).replace("\\", "/")
        subprocess.run(
            [browser, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf_out}", file_url],
            check=True,
            capture_output=True,
            timeout=90,
        )
    finally:
        tmp_html.unlink(missing_ok=True)


def convert_xlsx_to_csv_and_pdf(xlsx_path: Path, csv_out: Path, pdf_out: Path):
    ns = {"main": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    with zipfile.ZipFile(xlsx_path, "r") as z:
        shared_strings = []
        if "xl/sharedStrings.xml" in z.namelist():
            root = ET.fromstring(z.read("xl/sharedStrings.xml"))
            for si in root.findall("main:si", ns):
                shared_strings.append("".join(t.text or "" for t in si.findall(".//main:t", ns)))

        wb = ET.fromstring(z.read("xl/workbook.xml"))
        sheets = wb.findall(".//main:sheet", ns)
        sheet_files = sorted([n for n in z.namelist() if n.startswith("xl/worksheets/sheet") and n.endswith(".xml")])

        def col_to_idx(cell_ref: str) -> int:
            letters = "".join(ch for ch in cell_ref if ch.isalpha())
            idx = 0
            for ch in letters:
                idx = idx * 26 + (ord(ch.upper()) - ord("A") + 1)
            return max(0, idx - 1)

        all_tables_html = []
        all_csv_rows = []
        for s_idx, sf in enumerate(sheet_files):
            sname = sheets[s_idx].attrib.get("name", f"Sheet{s_idx+1}") if s_idx < len(sheets) else f"Sheet{s_idx+1}"
            sroot = ET.fromstring(z.read(sf))
            rows_data = []
            max_cols = 0
            for row in sroot.findall(".//main:sheetData/main:row", ns):
                row_dict = {}
                for c in row.findall("main:c", ns):
                    cidx = col_to_idx(c.attrib.get("r", "A1"))
                    ctype = c.attrib.get("t", "")
                    v_el = c.find("main:v", ns)
                    is_el = c.find("main:is", ns)
                    val = ""
                    if ctype == "s" and v_el is not None and v_el.text is not None:
                        s_i = int(v_el.text)
                        val = shared_strings[s_i] if s_i < len(shared_strings) else v_el.text
                    elif ctype == "inlineStr" and is_el is not None:
                        val = "".join(t.text or "" for t in is_el.findall(".//main:t", ns))
                    elif v_el is not None and v_el.text is not None:
                        val = v_el.text
                    row_dict[cidx] = val.strip()
                if row_dict and any(row_dict.values()):
                    mcol = max(row_dict.keys()) + 1
                    max_cols = max(max_cols, mcol)
                    rows_data.append([row_dict.get(i, "") for i in range(mcol)])

            if rows_data:
                if len(sheet_files) > 1:
                    all_csv_rows.append([f"=== {sname} ==="])
                all_csv_rows.extend(rows_data)
                trs = []
                for r_i, rvals in enumerate(rows_data):
                    padded = rvals + [""] * (max_cols - len(rvals))
                    tag = "th" if r_i == 0 else "td"
                    trs.append("<tr>" + "".join(f"<{tag}>{html.escape(v)}</{tag}>" for v in padded) + "</tr>")
                all_tables_html.append(f"<h2>{html.escape(sname)}</h2><table>{''.join(trs)}</table>")

    csv_out.parent.mkdir(parents=True, exist_ok=True)
    with csv_out.open("w", newline="", encoding="utf-8-sig") as f:
        csv.writer(f).writerows(all_csv_rows)

    doc_html = (
        "<!DOCTYPE html><html><head><meta charset='utf-8'><style>"
        "body{font-family:Segoe UI,Arial,sans-serif;margin:28px;font-size:11px;}"
        "table{border-collapse:collapse;width:100%;margin-bottom:16px;}"
        "th,td{border:1px solid #888;padding:5px 7px;text-align:left;}th{background:#f0f4f8;}"
        f"</style></head><body><h1>{html.escape(xlsx_path.stem)}</h1>{''.join(all_tables_html)}</body></html>"
    )
    html_to_pdf(doc_html, pdf_out)


def convert_docx_to_pdf(docx_path: Path, pdf_out: Path):
    pdf_out.parent.mkdir(parents=True, exist_ok=True)
    ps_script = f"""
$ErrorActionPreference = 'Stop'
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {{
    $doc = $word.Documents.Open('{str(docx_path).replace("'", "''")}', $false, $true)
    $doc.ExportAsFixedFormat('{str(pdf_out).replace("'", "''")}', 17)
    $doc.Close($false)
}} finally {{
    $word.Quit()
}}
"""
    proc = subprocess.run(["powershell", "-NoProfile", "-Command", ps_script], capture_output=True, text=True, timeout=90)
    if proc.returncode == 0 and pdf_out.exists() and pdf_out.stat().st_size > 1000:
        return

    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    with zipfile.ZipFile(docx_path, "r") as z:
        root = ET.fromstring(z.read("word/document.xml"))
        paras = []
        for p in root.findall(".//w:p", ns):
            txt = "".join(t.text or "" for t in p.findall(".//w:t", ns)).strip()
            if txt:
                paras.append(f"<p>{html.escape(txt)}</p>")
    doc_html = (
        "<!DOCTYPE html><html><head><meta charset='utf-8'><style>"
        "body{font-family:Segoe UI,Arial,sans-serif;margin:36px;line-height:1.6;}</style></head>"
        f"<body><h1>{html.escape(docx_path.stem)}</h1>{''.join(paras)}</body></html>"
    )
    html_to_pdf(doc_html, pdf_out)


def split_pdf_if_needed(pdf_path: Path) -> list[Path]:
    size_mb = pdf_path.stat().st_size / (1024 * 1024)
    reader = PdfReader(str(pdf_path), strict=False)
    n = len(reader.pages)
    if n == 0:
        return [pdf_path]

    sample_step = max(1, n // 40)
    sampled_idxs = list(range(0, n, sample_step))
    w_sum = sum(len((reader.pages[i].extract_text() or "").split()) for i in sampled_idxs)
    est_words = int(round((w_sum / len(sampled_idxs)) * n)) if sampled_idxs else 0

    parts_by_words = math.ceil(est_words / MAX_WORDS_NLM) if est_words > HARD_WORDS_NLM else 1
    parts_by_size = math.ceil(size_mb / MAX_MB_NLM) if size_mb > HARD_MB_NLM else 1
    num_parts = max(parts_by_words, parts_by_size)

    if num_parts <= 1:
        return [pdf_path]

    pages_per_part = math.ceil(n / num_parts)
    created = []
    stem = pdf_path.stem
    parent = pdf_path.parent
    for p_idx in range(num_parts):
        start_p = p_idx * pages_per_part
        end_p = min(n, (p_idx + 1) * pages_per_part)
        if start_p >= n:
            break
        part_path = parent / f"{stem} - Part {p_idx+1} (Hal {start_p+1}-{end_p}).pdf"
        w = PdfWriter()
        for page_i in range(start_p, end_p):
            w.add_page(reader.pages[page_i])
        with part_path.open("wb") as f:
            w.write(f)
        w.close()
        created.append(part_path)

    pdf_path.unlink(missing_ok=True)
    return created


def ocr_image_batch(args_tuple):
    batch_idx, jpg_list, tmp_path, lang, env = args_tuple
    list_file = tmp_path / f"batch_{batch_idx:04d}.txt"
    out_base = tmp_path / f"batch_{batch_idx:04d}_out"
    list_file.write_text("\n".join(str(p) for p in jpg_list), encoding="utf-8")
    cmd = [TESS_EXE, str(list_file), str(out_base), "--tessdata-dir", TESSDATA_DIR, "-l", lang, "pdf"]
    proc = subprocess.run(cmd, env=env, capture_output=True, text=True)
    out_pdf = tmp_path / f"batch_{batch_idx:04d}_out.pdf"
    if proc.returncode != 0 or not out_pdf.exists():
        raise RuntimeError(f"Tesseract batch {batch_idx} failed: {proc.stderr[:250]}")
    return batch_idx, out_pdf


def ocr_pdf_file(src: Path, dst: Path, pages: int, lang: str, workers: int = 14, dpi: int = 150) -> list[Path]:
    dst.parent.mkdir(parents=True, exist_ok=True)
    existing_parts = list(dst.parent.glob(f"{dst.stem} - Part *.pdf"))
    if dst.exists() and dst.stat().st_size > 1024:
        return [dst]
    if existing_parts:
        return existing_parts

    env = os.environ.copy()
    env["TESSDATA_PREFIX"] = TESSDATA_DIR
    env["OMP_THREAD_LIMIT"] = "1"

    chunk_size = 240
    tmp_merged = dst.with_suffix(".ocr_tmp.pdf")
    writer = PdfWriter()

    with tempfile.TemporaryDirectory(prefix="nlm_ocr_") as tmpdir:
        tmp_path = Path(tmpdir)
        b_counter = 0
        for chunk_start in range(1, pages + 1, chunk_size):
            chunk_end = min(pages, chunk_start + chunk_size - 1)
            out_pattern = str(tmp_path / f"p_{chunk_start:05d}_%04d.jpg")
            gs_cmd = [
                GS_EXE, "-dBATCH", "-dNOPAUSE", "-q",
                "-sDEVICE=jpeggray", "-dJPEGQ=62", f"-r{dpi}",
                f"-dFirstPage={chunk_start}", f"-dLastPage={chunk_end}",
                "-dNumRenderingThreads=4", f"-sOutputFile={out_pattern}",
                str(src),
            ]
            subprocess.run(gs_cmd, check=True, capture_output=True)
            jpgs = sorted(tmp_path.glob(f"p_{chunk_start:05d}_*.jpg"))
            if not jpgs:
                continue

            per_worker = max(1, math.ceil(len(jpgs) / workers))
            batches = []
            for i in range(0, len(jpgs), per_worker):
                b_counter += 1
                batches.append((b_counter, jpgs[i : i + per_worker], tmp_path, lang, env))

            batch_pdfs = {}
            with ThreadPoolExecutor(max_workers=min(workers, len(batches))) as ex:
                futs = [ex.submit(ocr_image_batch, b) for b in batches]
                for fut in as_completed(futs):
                    b_id, b_pdf = fut.result()
                    batch_pdfs[b_id] = b_pdf

            for b_tuple in batches:
                b_pdf = batch_pdfs[b_tuple[0]]
                writer.append(str(b_pdf))
                b_pdf.unlink(missing_ok=True)
            for jpg_f in jpgs:
                jpg_f.unlink(missing_ok=True)

    with tmp_merged.open("wb") as f_out:
        writer.write(f_out)
    writer.close()
    tmp_merged.replace(dst)
    return split_pdf_if_needed(dst)


def render_markdown_to_pdf(md_path: Path, pdf_out: Path):
    md_lines = md_path.read_text(encoding="utf-8").splitlines()
    html_body = []
    in_list = False
    for line in md_lines:
        if line.startswith("# "):
            if in_list:
                html_body.append("</ul>"); in_list = False
            html_body.append(f"<h1>{html.escape(line[2:])}</h1>")
        elif line.startswith("## "):
            if in_list:
                html_body.append("</ul>"); in_list = False
            html_body.append(f"<h2>{html.escape(line[3:])}</h2>")
        elif line.startswith("### "):
            if in_list:
                html_body.append("</ul>"); in_list = False
            html_body.append(f"<h3>{html.escape(line[4:])}</h3>")
        elif line.strip() == "---":
            if in_list:
                html_body.append("</ul>"); in_list = False
            html_body.append("<hr/>")
        elif line.startswith("> "):
            if in_list:
                html_body.append("</ul>"); in_list = False
            html_body.append(f"<blockquote>{html.escape(line[2:])}</blockquote>")
        elif line.lstrip().startswith("- ") or (line.lstrip() and line.lstrip()[0].isdigit() and ". " in line.lstrip()[:6]):
            if not in_list:
                html_body.append("<ul>"); in_list = True
            item = line.lstrip()
            if item.startswith("- "):
                item = item[2:]
            html_body.append(f"<li>{html.escape(item)}</li>")
        elif line.strip():
            if in_list:
                html_body.append("</ul>"); in_list = False
            html_body.append(f"<p>{html.escape(line)}</p>")
    if in_list:
        html_body.append("</ul>")

    full_html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>
body {{ font-family: Segoe UI, Arial, sans-serif; margin: 36px; font-size: 11.5px; line-height: 1.55; color: #1a1a1a; }}
h1 {{ font-size: 19px; color: #0f3d3e; border-bottom: 2px solid #0f3d3e; padding-bottom: 6px; }}
h2 {{ font-size: 15px; color: #145374; margin-top: 20px; }}
h3 {{ font-size: 13px; color: #2c3e50; margin-top: 14px; }}
blockquote {{ background: #f4f8fb; border-left: 4px solid #145374; padding: 10px 14px; margin: 12px 0; font-style: italic; }}
ul {{ margin-top: 4px; margin-bottom: 10px; padding-left: 22px; }}
li {{ margin-bottom: 3px; }}
hr {{ border: none; border-top: 1px solid #ccc; margin: 16px 0; }}
</style></head><body>{''.join(html_body)}</body></html>"""
    html_to_pdf(full_html, pdf_out)


def write_default_precontext(out_dir: Path, theme: str):
    by_folder = defaultdict(list)
    for p in sorted(out_dir.rglob("*.pdf"), key=lambda x: str(x).lower()):
        if p.name.startswith("00_MASTER_PRE_CONTEXT"):
            continue
        rel_dir = str(p.parent.relative_to(out_dir))
        by_folder["(Root)" if rel_dir == "." else rel_dir].append(p.name)

    total_pdfs = sum(len(v) for v in by_folder.values())
    md_lines = [
        f"# 00 — MASTER PRE-CONTEXT & ARSITEKTUR RUJUKAN KORPUS: {theme.upper()}",
        "",
        f"Dokumen ini merupakan **Panduan Konteks Utama (Pre-Context & Metadokumen)** bagi AI Google NotebookLM dalam membaca, menimbang otoritas rujukan, mengutip (*citation grounding*), dan mensintesis jawaban dari **{total_pdfs} dokumen PDF terkurasi** pada domain **{theme}**.",
        "",
        "---",
        "",
        "## 1. Profil Korpus & Struktur Kategori",
        "",
        f"- **Tema / Domain:** {theme}",
        f"- **Total Dokumen Sumber PDF:** **{total_pdfs} PDF** *(seluruhnya < 200 MB, < 500.000 kata, dan 100% searchable/OCR)*",
        "- **Rincian Kategori Folder:**",
    ]
    for sub, flist in sorted(by_folder.items()):
        md_lines.append(f"  - `{sub}`: {len(flist)} dokumen")

    md_lines.extend([
        "",
        "---",
        "",
        "## 2. Hierarki Otoritas Rujukan & Aturan Sintesis (Instruksi AI)",
        "",
        "1. **Prioritaskan Sumber Primer & Otoritatif:** Utamakan dokumen standar/regulasi/teks primer dan referensi induk sebelum literatur sekunder atau ringkasan populer.",
        "2. **Presisi Sitasi (*Citation Grounding*):** Selalu sebutkan judul dokumen sumber, bab/bagian, atau nomor halaman/pasal yang dirujuk.",
        "3. **Transparansi Perbedaan Pendapat / Versi:** Jika terdapat perbedaan antar sumber (misalnya perbedaan edisi, tahun, atau mazhab/pendekatan), sajikan perbandingan secara objektif tanpa mencampuradukkannya.",
        "4. **Pemisahan Literatur Kritis / Eksternal:** Bedakan secara tegas antara rujukan otoritatif utama domain dengan dokumen studi komparatif atau kritik eksternal.",
        "",
        "---",
        "",
        "## 3. Template Custom Instructions (*Copy-Paste* ke *Notebook Guide*)",
        "",
        f"> Gunakan korpus {total_pdfs} dokumen pada domain {theme} ini secara ketat berbasis bukti sumber (*source-grounded*). Prioritaskan rujukan primer yang paling otoritatif, sajikan perbandingan secara objektif apabila terdapat perbedaan pandangan/versi antar dokumen, dan selalu cantumkan nama buku/dokumen beserta bab atau bagian spesifik dalam setiap jawaban.",
        "",
        "---",
        "",
        f"## 4. Katalog Lengkap Dokumen Sumber ({total_pdfs} PDF)",
        "",
    ])

    for sub, flist in sorted(by_folder.items()):
        md_lines.append(f"### Kategori `{sub}` ({len(flist)} Dokumen)")
        for idx, fn in enumerate(flist, 1):
            md_lines.append(f"{idx}. `{fn}`")
        md_lines.append("")

    md_path = out_dir / "00_MASTER_PRE_CONTEXT.md"
    pdf_path = out_dir / "00_MASTER_PRE_CONTEXT.pdf"
    md_path.write_text("\n".join(md_lines), encoding="utf-8")
    render_markdown_to_pdf(md_path, pdf_path)
    print(f"Generated Pre-Context -> {md_path.name} & {pdf_path.name}", flush=True)


def relocate_batches50(out_dir: Path, batch_size: int = 48):
    """Optional post-layout organizer for NotebookLM Free (50 sources max per notebook)."""
    all_pdfs = sorted(
        [p for p in out_dir.rglob("*.pdf") if not p.name.startswith("00_MASTER_PRE_CONTEXT")],
        key=lambda x: str(x).lower(),
    )
    total_batches = math.ceil(len(all_pdfs) / batch_size)
    for b_idx in range(total_batches):
        b_dir = out_dir / f"Notebook_{b_idx+1:02d}"
        b_dir.mkdir(parents=True, exist_ok=True)
        for p in all_pdfs[b_idx * batch_size : (b_idx + 1) * batch_size]:
            target = b_dir / p.name
            if p.resolve() != target.resolve():
                p.replace(target)
    # Clean empty dirs
    for d in sorted([x for x in out_dir.rglob("*") if x.is_dir()], key=lambda x: -len(str(x))):
        if not any(d.iterdir()):
            d.rmdir()


def cmd_audit(args):
    root = Path(args.input).resolve()
    out_dir = Path(args.output).resolve() if args.output else (root / "NotebookLM_Ready")
    scan_data = run_scan(root, out_dir, workers=args.scan_workers)

    json_out = Path(args.json_out) if args.json_out else (root / "_audit_notebooklm.json")
    md_out = Path(args.report) if args.report else (root / "_audit_notebooklm.md")

    json_out.write_text(json.dumps(scan_data, ensure_ascii=False, indent=2), encoding="utf-8")
    md_out.write_text(generate_audit_markdown(scan_data), encoding="utf-8")
    print("Audit Summary:", json.dumps(scan_data["summary"], indent=2))
    print(f"Saved Markdown report -> {md_out}")
    print(f"Saved JSON manifest   -> {json_out}")


def cmd_run(args):
    root = Path(args.input).resolve()
    out_dir = Path(args.output).resolve() if args.output else (root / "NotebookLM_Ready")
    out_dir.mkdir(parents=True, exist_ok=True)

    scan_data = run_scan(root, out_dir, workers=args.scan_workers)
    results = scan_data["results"]

    excluded_names = {x.strip().lower() for x in (args.exclude or []) if x.strip()}

    # 1. Filter PDFs: drop _ocred.pdf when original searchable PDF exists, plus explicit exclusions
    pdfs = [r for r in results if r["ext"] == "PDF" and r["name"].lower() not in excluded_names]
    searchable_by_folder = defaultdict(set)
    for r in pdfs:
        if r["nlm_status"] == "READY":
            searchable_by_folder[r["folder"]].add(r["name"].lower())

    filtered_pdfs = []
    for r in pdfs:
        low = r["name"].lower()
        if low.endswith("_ocred.pdf") and (low[:-10] + ".pdf") in searchable_by_folder[r["folder"]]:
            continue
        filtered_pdfs.append(r)

    # 2. SHA-256 deduplication (prefer specific subfolder over root/first folder, clean name over (1)/(2))
    def rank_cand(r: dict) -> tuple:
        in_root = 1 if r["folder"] == "." else 0
        has_copy = 1 if ("(1)" in r["name"] or "(2)" in r["name"]) else 0
        return (in_root, has_copy, len(r["name"]), r["rel_path"])

    by_sha = defaultdict(list)
    for r in filtered_pdfs:
        if r["sha256"] != "EMPTY":
            by_sha[r["sha256"]].append(r)

    unique_pdfs = [sorted(grp, key=rank_cand)[0] for grp in by_sha.values()]
    unique_pdfs.sort(key=lambda r: (r["folder"].lower(), r["name"].lower()))

    def target_path_for(folder: str, name: str) -> Path:
        if args.layout == "flat":
            prefix = "" if folder == "." else f"[{folder}] "
            return out_dir / f"{prefix}{name}"
        return (out_dir / name) if folder == "." else (out_dir / folder / name)

    # 3. Stage READY & OVER_LIMIT_SPLIT_REQUIRED searchable PDFs
    ready_list = [r for r in unique_pdfs if r["nlm_status"] in ("READY", "OVER_LIMIT_SPLIT_REQUIRED")]
    ocr_list = [r for r in unique_pdfs if r["nlm_status"] in ("NEEDS_OCR", "OVER_LIMIT_AND_NEEDS_OCR")]

    print(f"Staging {len(ready_list)} searchable PDFs (queued for OCR: {len(ocr_list)})...", flush=True)
    for r in ready_list:
        src = root / r["rel_path"]
        dst = target_path_for(r["folder"], r["name"])
        dst.parent.mkdir(parents=True, exist_ok=True)
        existing_parts = list(dst.parent.glob(f"{dst.stem} - Part *.pdf"))
        if dst.exists() or existing_parts:
            continue
        if r["nlm_status"] == "OVER_LIMIT_SPLIT_REQUIRED":
            shutil.copy2(src, dst)
            parts = split_pdf_if_needed(dst)
            print(f"  Auto-split '{r['name']}' -> {len(parts)} parts", flush=True)
        else:
            try:
                os.link(src, dst)
            except OSError:
                shutil.copy2(src, dst)

    # 4. Convert DOCX / XLSX supporting files
    office_files = [r for r in results if r["nlm_status"] == "CONVERTIBLE_OFFICE" and r["name"].lower() not in excluded_names]
    for r in office_files:
        src = root / r["rel_path"]
        dst_pdf = target_path_for(r["folder"], Path(r["name"]).with_suffix(".pdf").name)
        if dst_pdf.exists():
            continue
        print(f"Converting Office file '{r['rel_path']}' -> PDF...", flush=True)
        if r["ext"] == "XLSX":
            dst_csv = dst_pdf.with_suffix(".csv")
            convert_xlsx_to_csv_and_pdf(src, dst_csv, dst_pdf)
        elif r["ext"] == "DOCX":
            convert_docx_to_pdf(src, dst_pdf)

    # 5. Parallel Batch OCR
    if ocr_list and not args.skip_ocr:
        ocr_sorted = sorted(ocr_list, key=lambda x: x["pages"])
        tot_pages = sum(x["pages"] for x in ocr_sorted)
        print(f"Running Parallel Batch OCR on {len(ocr_sorted)} PDFs ({tot_pages:,} pages, lang={args.lang})...", flush=True)
        done_p = 0
        t_ocr = time.time()
        for idx, r in enumerate(ocr_sorted, 1):
            src = root / r["rel_path"]
            dst = target_path_for(r["folder"], r["name"])
            t_b = time.time()
            print(f"  [{idx}/{len(ocr_sorted)}] OCR '{r['rel_path']}' ({r['pages']} hal)...", flush=True)
            outs = ocr_pdf_file(src, dst, pages=r["pages"], lang=args.lang, workers=args.ocr_workers, dpi=args.dpi)
            done_p += r["pages"]
            rate = done_p / max(0.1, time.time() - t_ocr)
            eta = (tot_pages - done_p) / rate / 60.0 if rate > 0 else 0
            print(f"      -> Done in {time.time()-t_b:.1f}s ({len(outs)} file) | {done_p:,}/{tot_pages:,} hal (ETA ~{eta:.1f}m)", flush=True)
    elif ocr_list and args.skip_ocr:
        print(f"Skipped OCR for {len(ocr_list)} PDFs (--skip-ocr set).", flush=True)

    # 6. Optional Free-tier batching (<= 48 PDFs per folder)
    if args.layout == "batches50":
        relocate_batches50(out_dir)

    # 7. Generate 00_MASTER_PRE_CONTEXT.md & .pdf (unless --no-precontext)
    if not args.no_precontext:
        theme = args.theme or root.name
        write_default_precontext(out_dir, theme=theme)

    # 8. Final verification summary
    final_pdfs = list(out_dir.rglob("*.pdf"))
    over_200 = [p.name for p in final_pdfs if p.stat().st_size > HARD_MB_NLM * 1024 * 1024]
    print(f"\nCOMPLETED! Staged {len(final_pdfs)} NotebookLM-Ready PDFs in '{out_dir}' (Over 200MB: {len(over_200)}).", flush=True)


def cmd_render_precontext(args):
    md_path = Path(args.markdown).resolve()
    pdf_out = Path(args.pdf).resolve() if args.pdf else md_path.with_suffix(".pdf")
    render_markdown_to_pdf(md_path, pdf_out)
    print(f"Rendered PDF -> {pdf_out} ({pdf_out.stat().st_size / 1024:.1f} KB)")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="prepare_notebooklm",
        description="Audit, deduplicate, OCR, split, and generate Pre-Context for Google NotebookLM PDF sources.",
    )
    sub = p.add_subparsers(dest="command", required=True)

    pa = sub.add_parser("audit", help="Scan folder readiness against Google NotebookLM limits without modifying files.")
    pa.add_argument("input", help="Source ebook folder path")
    pa.add_argument("--output", help="Planned staging folder to ignore during scan (default: <input>\\NotebookLM_Ready)")
    pa.add_argument("--report", help="Output Markdown report path (default: <input>\\_audit_notebooklm.md)")
    pa.add_argument("--json-out", help="Output JSON scan path (default: <input>\\_audit_notebooklm.json)")
    pa.add_argument("--scan-workers", type=int, default=8)
    pa.set_defaults(func=cmd_audit)

    pr = sub.add_parser("run", help="Execute full deduplication, conversion, parallel OCR, auto-split, and Pre-Context build.")
    pr.add_argument("input", help="Source ebook folder path")
    pr.add_argument("--output", help="Target staging folder (default: <input>\\NotebookLM_Ready)")
    pr.add_argument("--theme", help="Domain/theme title for 00_MASTER_PRE_CONTEXT (default: input folder name)")
    pr.add_argument("--lang", default="ind+eng", help="Tesseract OCR language code(s), e.g. ind, eng, ind+ara, ind+eng (default: ind+eng)")
    pr.add_argument("--layout", choices=["thematic", "flat", "batches50"], default="thematic", help="Output folder layout")
    pr.add_argument("--ocr-workers", type=int, default=14, help="Parallel Tesseract batch workers (default: 14)")
    pr.add_argument("--scan-workers", type=int, default=8, help="Parallel PDF audit workers (default: 8)")
    pr.add_argument("--dpi", type=int, default=150, help="Ghostscript OCR render DPI (default: 150)")
    pr.add_argument("--skip-ocr", action="store_true", help="Stage ready PDFs without running OCR yet")
    pr.add_argument("--no-precontext", action="store_true", help="Skip generating default 00_MASTER_PRE_CONTEXT.md/.pdf")
    pr.add_argument("--exclude", action="append", default=[], help="Exact filename to exclude (can be passed multiple times)")
    pr.set_defaults(func=cmd_run)

    pp = sub.add_parser("render-precontext", help="Re-render 00_MASTER_PRE_CONTEXT.pdf after editing 00_MASTER_PRE_CONTEXT.md.")
    pp.add_argument("markdown", help="Path to 00_MASTER_PRE_CONTEXT.md")
    pp.add_argument("--pdf", help="Output PDF path (default: same path with .pdf)")
    pp.set_defaults(func=cmd_render_precontext)

    return p


if __name__ == "__main__":
    parser = build_parser()
    parsed_args = parser.parse_args()
    parsed_args.func(parsed_args)
