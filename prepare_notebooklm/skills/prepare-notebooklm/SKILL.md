---
name: prepare-notebooklm
description: >-
  Audits, deduplicates, converts, runs parallel Ghostscript + Tesseract OCR,
  auto-splits oversized PDFs (>200 MB or >500,000 words), and builds domain-specific
  00_MASTER_PRE_CONTEXT guides to prepare any ebook/document folder as clean sources
  for Google NotebookLM. Use this skill whenever the user wants to prepare a folder
  of PDFs/ebooks for Google NotebookLM, audit NotebookLM source readiness, run batch
  OCR/split/deduplication on an ebook corpus, or generate a NotebookLM Pre-Context
  document for a new topic or theme.
---

# Prepare Sources & Pre-Context for Google NotebookLM

Follow this workflow to turn any raw folder of ebooks/PDFs/Office files into a verified, deduplicated, 100% searchable `NotebookLM_Ready` folder using the installed daily pipeline at `C:\apps\prepare_notebooklm\prepare_notebooklm.py`.

## Prerequisites & Local SSD Performance Check

1. Verify whether the target folder is on Google Drive (`G:\My Drive\...`) or a network mount:
   - For small folders (< 15 PDFs, no heavy OCR), running directly is fine.
   - For large collections or heavy OCR queues, advise copying the folder to a local SSD directory first (e.g., `C:\Users\wikus\Downloads\use case\<Theme>\`), running the pipeline locally, uploading `NotebookLM_Ready\` to NotebookLM, and then storing `NotebookLM_Ready\` back to Google Drive.
2. Installed daily toolchain paths on this machine:
   - Runner: `C:\apps\python\python.exe C:\apps\prepare_notebooklm\prepare_notebooklm.py` (or `prepare_notebooklm` in `PATH`)
   - Ghostscript: `C:\apps\gs\bin\gswin64c.exe`
   - Tesseract: `C:\Program Files\Tesseract-OCR\tesseract.exe` (`TESSDATA_PREFIX=C:\apps\Tesseract-OCR\tessdata`, languages: `ind`, `ara`, `eng`, `osd`)

## Step 1 — Run Readiness Audit (Read-Only)

Run the audit subcommand against the user's source folder:

```powershell
& "C:\apps\python\python.exe" "C:\apps\prepare_notebooklm\prepare_notebooklm.py" audit "<SOURCE_FOLDER>"
```

Inspect `<SOURCE_FOLDER>\_audit_notebooklm.md` and `<SOURCE_FOLDER>\_audit_notebooklm.json` to check:
- **Google NotebookLM Hard Limits:** Max **200 MB** and **500,000 words** per PDF source.
- **Redundant Giant Compilations:** Before splitting any >200 MB or >500k-word PDF, check its PDF outline/bookmarks or compare its page count against individual per-volume PDFs in the same folder. If individual volumes already exist, pass `--exclude "<GiantBundle.pdf>"` during `run` instead of splitting it.
- **OCR Queue:** Identify both `IMAGE_ONLY` (0 chars/page) and `WATERMARK_ONLY` (< 150 chars/page, where body text is an image behind a text watermark).
- **SHA-256 & `_ocred.pdf` Duplicates:** Automatically handled by `run`.
- **Blocked Files:** Flag `.crdownload` (incomplete downloads) and encrypted/corrupt PDFs to the user.

## Step 2 — Confirm Key Decisions with the User

Present a concise audit summary and confirm:
1. **Output Layout (`--layout`):**
   - `thematic` *(default, recommended for NotebookLM Plus/Pro 300-source tier)*: Preserves thematic subfolders inside `<SOURCE_FOLDER>\NotebookLM_Ready\`.
   - `batches50`: Splits output into `Notebook_01`, `Notebook_02`, ... (max 48 PDFs each) for NotebookLM Free (50-source limit).
   - `flat`: Single folder with `[Subfolder]` filename prefixes.
2. **OCR Language (`--lang`):** Pick the leanest accurate Tesseract model combination for speed (`ind`, `eng`, `ind+eng`, `ind+ara`, `eng+ara`, or `ara`). If a new language `.traineddata` is needed, download it from `https://raw.githubusercontent.com/tesseract-ocr/tessdata_fast/main/<lang>.traineddata` into `C:\apps\Tesseract-OCR\tessdata\`.
3. **Exclusions (`--exclude`):** Confirm any giant merged bundles or unwanted editions to skip.

## Step 3 — Execute Full Preparation Pipeline

Run the `run` subcommand (use `NotificationTimeoutSeconds: 1800` for large OCR batches; the pipeline is resumable across interruptions):

```powershell
& "C:\apps\python\python.exe" "C:\apps\prepare_notebooklm\prepare_notebooklm.py" run "<SOURCE_FOLDER>" --theme "<THEME_NAME>" --lang "<LANG>" --layout thematic
```

Add `--exclude "<FileName.pdf>"` for each redundant bundle to skip.

## Step 4 — Customize Domain-Specific `00_MASTER_PRE_CONTEXT`

The `run` command generates a baseline `NotebookLM_Ready\00_MASTER_PRE_CONTEXT.md` and `.pdf` with the exact catalog of staged files. To maximize NotebookLM RAG quality for the user's specific domain:

1. Read [pre_context_templates.md](./references/pre_context_templates.md) and enrich Section 2 (*Hierarki Otoritas Rujukan*) and Section 3 (*Custom Instructions*) of `NotebookLM_Ready\00_MASTER_PRE_CONTEXT.md` to reflect:
   - The domain's **authority hierarchy** (e.g., Primary Laws/Standards → Official Guidelines/Commentaries → Textbooks → Secondary Articles).
   - Explicit **corpus gap notes** (e.g., missing volume numbers in a multi-volume series so NotebookLM never hallucinates citations from missing volumes).
   - Explicit **critical/external source separation** (flagging polemical, outdated, or opposing-viewpoint documents stored for comparative study so NotebookLM does not blend them into normative answers).
2. Re-render `00_MASTER_PRE_CONTEXT.pdf` after editing the Markdown file:

```powershell
& "C:\apps\python\python.exe" "C:\apps\prepare_notebooklm\prepare_notebooklm.py" render-precontext "<SOURCE_FOLDER>\NotebookLM_Ready\00_MASTER_PRE_CONTEXT.md"
```

## Step 5 — Final Verification

Confirm and report to the user:
- Total staged PDFs per subfolder (verify `0` files > 200 MB, `0` corrupt PDFs, `0` zero-text PDFs).
- Clickable links to `00_MASTER_PRE_CONTEXT.pdf` and `00_MASTER_PRE_CONTEXT.md` (remind the user to upload `00_MASTER_PRE_CONTEXT.pdf` first and paste Section 3 into NotebookLM's *Custom Instructions*).
