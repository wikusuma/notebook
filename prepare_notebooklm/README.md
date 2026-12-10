# User Guide & SOP Harian: `prepare_notebooklm`
**Pipeline Persiapan Ebook, PDF & Master Pre-Context untuk Google NotebookLM**

Dokumen ini adalah panduan operasional harian (*Standard Operating Procedure / User Guide*) untuk menyiapkan koleksi *ebook* atau dokumen kerja bertema apa pun menjadi sumber (*sources*) yang **100% siap, bersih, ter-OCR, bebas duplikat, dan terstruktur** untuk **Google NotebookLM**.

---

## 1. Alur Kerja Harian (*End-to-End Daily Workflow*)

```mermaid
flowchart LR
    A["1. Copy Folder Ebook dari Google Drive (G:) ke SSD Lokal (C:)"] --> B["2. Jalankan Audit: prepare_notebooklm audit"]
    B --> C["3. Cek Laporan _audit_notebooklm.md"]
    C --> D["4. Jalankan Pipeline: prepare_notebooklm run"]
    D --> E["5. Sesuaikan & Render 00_MASTER_PRE_CONTEXT"]
    E --> F["6. Upload NotebookLM_Ready ke Web NotebookLM"]
    F --> G["7. Store Back NotebookLM_Ready ke Google Drive & Hapus Salinan C:"]
```

---

## 2. Peta Lokasi Aplikasi, Arsip & Infrastruktur

| Komponen | Lokasi Path | Fungsi Utama |
| :--- | :--- | :--- |
| **Aplikasi Harian (Aktif)** | `C:\apps\prepare_notebooklm\` | Eksekusi harian berkecepatan tinggi di SSD lokal (mandiri dengan `pylibs\pypdf`). |
| **Command Global (`PATH`)** | `C:\apps\python\Scripts\prepare_notebooklm.cmd` | Memungkinkan perintah `prepare_notebooklm` dipanggil dari folder mana saja di terminal. |
| **Arsip Google Drive** | `G:\My Drive\[03] Knowledge\[04] Scripts\Python\pre_context_notebooklm\` | Backup/arsip permanen *script*, dokumentasi, dan *skill* di Google Drive. |
| **Custom Skill Antigravity** | `C:\Users\wikus\.gemini\config\skills\prepare-notebooklm\SKILL.md` | Mengaktifkan otomasi penuh via *chat* Antigravity di folder kerja mana pun. |
| **Template Hierarki Domain** | `...\skills\prepare-notebooklm\references\pre_context_templates.md` | Referensi hierarki otoritas rujukan (Hukum, Pajak, IT, Medis, Keuangan, Islam, Riset). |
| **Python Runtime** | `C:\apps\python\python.exe` | Python 3.14 (64-bit). |
| **Ghostscript** | `C:\apps\gs\bin\gswin64c.exe` | Mesin *rendering* halaman PDF kecepatan tinggi untuk OCR. |
| **Tesseract OCR & Bahasa** | `C:\Program Files\Tesseract-OCR\tesseract.exe`<br>`C:\apps\Tesseract-OCR\tessdata\` | Mesin OCR paralel (`TESSDATA_PREFIX` aktif dengan bahasa: `ind`, `ara`, `eng`, `osd`). |

---

## 3. Parameter Kelayakan Google NotebookLM (Acuan Standar)

Setiap file yang masuk ke folder hasil `NotebookLM_Ready\` otomatis diverifikasi terhadap batas resmi Google NotebookLM berikut:

| Parameter | Batas Resmi NotebookLM | Penanganan Otomatis oleh `prepare_notebooklm` |
| :--- | :--- | :--- |
| **Ukuran File Maksimal** | **200 MB** per file | *Auto-split* otomatis menjadi `Part 1`, `Part 2`, dst. jika file `> 190 MB`. |
| **Jumlah Kata Maksimal** | **500.000 kata** per *source* | Estimasi kata otomatis; *auto-split* jika dokumen `> 475.000 kata`. |
| **Lapisan Teks (OCR)** | Wajib *searchable text* | Deteksi otomatis PDF *image-only* (0 teks) maupun *watermark-only* (<150 karakter/hal), lalu jalankan *Parallel Batch OCR*. |
| **Duplikasi File** | Memboroskan kuota & merusak sitasi | Deduplikasi otomatis berbasis *hash* **SHA-256** dan pasangan ganda `*_ocred.pdf`. |
| **Format Dokumen** | Tidak mendukung `.xlsx` lokal & `.crdownload` | Mengabaikan `.crdownload` / file `0 byte`; mengonversi `.xlsx` → `.csv` + `.pdf` dan `.docx` → `.pdf`. |
| **Kuota per Notebook** | **50** *(Free)* \| **100–300+** *(Plus/Pro)* | Mendukung opsi `--layout thematic` (Plus/Pro) dan `--layout batches50` (Free). |

---

## 4. SOP Harian Tahap demi Tahap (*Step-by-Step Guide*)

### Tahap 1 — Salin Koleksi dari Google Drive ke SSD Lokal
Jika koleksi *ebook* sumber berada di Google Drive (`G:\My Drive\...`), **salin (*copy*) terlebih dahulu ke SSD lokal** (contoh: `C:\Users\wikus\Downloads\use case\<NamaTema>\`).
* **Alasan:** Proses pemindaian ratusan PDF dan *rendering* ribuan halaman OCR di SSD lokal berjalan **5–10x lebih cepat** dan bebas *timeout* jaringan dibanding membaca langsung dari *virtual drive* `G:\`.

---

### Tahap 2 — Jalankan Audit Kesiapan (*Read-Only*)
Buka **PowerShell / CMD / Terminal VS Code**, lalu jalankan:

```powershell
prepare_notebooklm audit "C:\Users\wikus\Downloads\use case\Pajak"
```

Perintah ini **tidak mengubah file apa pun** dan menghasilkan 2 file laporan di dalam folder sumber:
1. `_audit_notebooklm.md` — Laporan tabel rapi yang bisa langsung dibuka di VS Code.
2. `_audit_notebooklm.json` — Manifest data lengkap hasil pemindaian.

**Hal yang Perlu Dicek di `_audit_notebooklm.md` Sebelum Lanjut:**
- **Cek Bagian 1 (*File Melebihi 200 MB / 500.000 Kata*):** Periksa apakah file raksasa tersebut merupakan **bundel gabungan** dari buku-buku per-jilid yang sudah ada di folder yang sama.
  - *Jika versi per-jilidnya sudah ada:* kecualikan file bundel tersebut dengan `--exclude "NamaBundel.pdf"` pada Tahap 3 (agar tidak di-*split* dan tidak menjadi konten ganda).
  - *Jika memang 1 buku tunggal yang sangat tebal:* biarkan saja, karena *pipeline* akan otomatis memecahnya (*auto-split*) menjadi beberapa *Part*.
- **Cek File Diblokir (`.crdownload` / *Password*):** Unduh ulang file `.crdownload` yang belum selesai jika buku tersebut memang dibutuhkan.

---

### Tahap 3 — Jalankan Pipeline Penuh (`run`)
Jalankan pemrosesan otomatis menuju sub-folder `NotebookLM_Ready\`:

```powershell
prepare_notebooklm run "C:\Users\wikus\Downloads\use case\Pajak" --theme "Hukum & Perpajakan Indonesia" --lang "ind+eng"
```

#### Daftar Lengkap Opsi / Flag Perintah `run`:

| Flag / Opsi | Nilai Default | Penjelasan & Kapan Digunakan |
| :--- | :--- | :--- |
| `--theme "..."` | Nama folder input | Judul tema/domain yang dicetak pada dokumen `00_MASTER_PRE_CONTEXT`. |
| `--lang "..."` | `ind+eng` | Kode bahasa Tesseract OCR:<br>• `ind` — Buku teks Bahasa Indonesia murni *(paling cepat)*<br>• `eng` — Buku Bahasa Inggris murni *(paling cepat)*<br>• `ind+eng` — Buku campuran Indonesia & istilah Inggris<br>• `ind+ara` — Buku kajian Islam / Al-Qur'an / Hadits (Indonesia + Arab)<br>• `ara` — Mushaf / kitab berbahasa Arab murni |
| `--layout ...` | `thematic` | Struktur folder di dalam `NotebookLM_Ready\`:<br>• `thematic` — Mempertahankan subfolder topik asli *(cocok untuk akun Plus/Pro ≥300 source)*<br>• `batches50` — Membagi rata ke folder `Notebook_01`, `Notebook_02`, dst. (@ maks 48 PDF) *(khusus akun NotebookLM Free 50 source)*<br>• `flat` — Menggabungkan semua PDF ke 1 folder dengan prefix `[Subfolder]` |
| `--exclude "..."` | *(kosong)* | Mengabaikan nama file tertentu (misal bundel kompilasi redundan). Bisa ditulis berulang: `--exclude "Bundel1.pdf" --exclude "Bundel2.pdf"`. |
| `--ocr-workers N` | `14` | Jumlah proses paralel Tesseract (optimal `12–14` pada CPU 16 *threads*). |
| `--dpi N` | `150` | Resolusi *render* halaman OCR (`150` sangat tajam & ukuran PDF hemat; gunakan `200` bila font cetakan sangat kecil). |
| `--skip-ocr` | *Off* | Hanya memasukkan PDF yang sudah *searchable* + konversi DOCX/XLSX tanpa menjalankan OCR dulu. |
| `--output "..."` | `<input>\NotebookLM_Ready` | Mengarahkan hasil ke lokasi folder *staging* lain jika diinginkan. |

> **Sifat *Resumable* (Aman Terhadap *Sleep* / Interupsi):**
> Jika komputer *sleep*, mati, atau proses dihentikan (`Ctrl+C`) di tengah ribuan halaman OCR, cukup **jalankan ulang perintah `prepare_notebooklm run` yang sama persis**. Buku yang sudah selesai di dalam `NotebookLM_Ready\` akan otomatis dilewati dan proses langsung menyambung dari buku berikutnya.

---

### Tahap 4 — Sesuaikan `00_MASTER_PRE_CONTEXT` & Render Ulang PDF
Setelah `run` selesai, di dalam folder `NotebookLM_Ready\` akan terbentuk:
- `00_MASTER_PRE_CONTEXT.md`
- `00_MASTER_PRE_CONTEXT.pdf`

Agar jawaban AI di Google NotebookLM semakin tajam sesuai disiplin ilmu:
1. Buka `NotebookLM_Ready\00_MASTER_PRE_CONTEXT.md` di VS Code.
2. Pertajam **Bagian 2 (*Hierarki Otoritas Rujukan*)** dan **Bagian 3 (*Template Custom Instructions*)** (Anda bisa menyontek pola hierarki siap pakai di file `skills\prepare-notebooklm\references\pre_context_templates.md`, termasuk menandai jika ada jilid seri yang kosong atau buku opini/kritik eksternal yang tidak boleh dicampur dengan rujukan utama).
3. Render ulang file `.md` tersebut menjadi `.pdf` dengan perintah:

```powershell
prepare_notebooklm render-precontext "C:\Users\wikus\Downloads\use case\Pajak\NotebookLM_Ready\00_MASTER_PRE_CONTEXT.md"
```

---

### Tahap 5 — Upload ke Web Google NotebookLM
1. Buat Notebook baru di **Google NotebookLM**.
2. **Unggah `00_MASTER_PRE_CONTEXT.pdf` sebagai *source* pertama** *(cukup unggah versi `.pdf` saja, tidak perlu mengunggah `.md`-nya lagi agar tidak ganda)*.
3. **Unggah seluruh file PDF** dari masing-masing subfolder di dalam `NotebookLM_Ready\` *(lakukan langsung dari disk lokal `C:` agar proses unggah ke browser berlangsung cepat)*.
4. Buka `00_MASTER_PRE_CONTEXT.md` **Bagian 3**, lalu *copy-paste* teks instruksinya ke kolom **Notebook Guide / Custom Instructions** di NotebookLM.

---

### Tahap 6 — *Store Back* ke Google Drive & Bersihkan Disk Lokal
1. Salin (*copy-paste*) folder **`NotebookLM_Ready\`** kembali ke Google Drive (`G:\My Drive\...`) sebagai koleksi bersih permanen (misalnya beri nama `<Tema>_NotebookLM_Ready`).
   * **Catatan Teknis *Hardlink*:** Di disk lokal `C:`, file PDF yang sudah *searchable* memakai *NTFS hardlink* ke folder mentah agar hemat ruang SSD. Saat Anda menyalin `NotebookLM_Ready\` ke `G:\My Drive\`, Windows otomatis menyalin seluruh isinya sebagai **file fisik utuh & mandiri** — sehingga aman berdiri sendiri tanpa bergantung pada folder mentah lagi.
   * **Hemat Kuota Drive:** Hindari menyimpan folder mentah lama sekaligus `NotebookLM_Ready\` di Google Drive agar tidak memakan kuota penyimpanan dua kali lipat.
2. Pastikan seluruh file di Google Drive Desktop sudah berstatus **centang hijau (tersinkronisasi 100%)**, baru hapus folder kerja sementara di `C:\Users\wikus\Downloads\use case\<Tema>\`.

---

## 5. Cara Instan via Chat Antigravity (Menggunakan Custom Skill)

Karena Custom Skill **`prepare-notebooklm`** sudah terpasang secara global, Anda juga dapat menyerahkan seluruh Tahap 2 s/d Tahap 4 langsung kepada **Antigravity** di jendela *chat* mana pun cukup dengan *prompt* singkat seperti:

- **Contoh Tema Hukum / Pajak:**
  > *"Siapkan folder `C:\Users\wikus\Downloads\use case\Pajak_2026` untuk Google NotebookLM dengan tema Hukum & Perpajakan Indonesia. Tolong audit dulu dan buatkan juga hierarki Pre-Context sesuai tata urutan peraturan perundang-undangan."*
- **Contoh Tema IT / Cloud / Engineering:**
  > *"Tolong jalankan prepare-notebooklm pada folder `C:\Users\wikus\Downloads\use case\Kubernetes` untuk source NotebookLM."*
- **Contoh Tema Medis / Keuangan / Riset:**
  > *"Audit dan siapkan folder `C:\Users\wikus\Downloads\use case\Riset_Ekonomi` agar siap di-upload ke NotebookLM akun Plus."*

---

## 6. Pemeliharaan & Troubleshooting

### A. Menambah Bahasa Baru pada Tesseract OCR
Cek daftar bahasa yang aktif saat ini:
```powershell
tesseract --list-langs
```
Jika suatu saat Anda memproses *ebook* berbahasa lain (misalnya Jepang `jpn`, Mandarin `chi_sim`, Jerman `deu`, Belanda `nld`), unduh model cepat resminya dari repositori `tessdata_fast` langsung ke `C:\apps\Tesseract-OCR\tessdata\`:
```powershell
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/tesseract-ocr/tessdata_fast/main/nld.traineddata" -OutFile "C:\apps\Tesseract-OCR\tessdata\nld.traineddata"
tesseract --list-langs
```

### B. Perintah `prepare_notebooklm` Tidak Dikenali di Terminal Lama
Jika jendela terminal dibuka sebelum instalasi, muat ulang variabel `PATH` & `TESSDATA_PREFIX` tanpa perlu menutup aplikasi:
```powershell
$env:Path = [Environment]::GetEnvironmentVariable("Path", "Machine") + ";" + [Environment]::GetEnvironmentVariable("Path", "User")
$env:TESSDATA_PREFIX = [Environment]::GetEnvironmentVariable("TESSDATA_PREFIX", "User")
```
Atau panggil melalui path lengkapnya:
```powershell
C:\apps\prepare_notebooklm\prepare_notebooklm.bat --help
```

### C. Hasil Konversi `.docx` Gagal Membuka Microsoft Word
Apabila Microsoft Word sedang menampilkan kotak dialog lisensi/*pop-up* yang menahan otomasi COM, tutup jendela Word yang terbuka atau biarkan *script* otomatis beralih ke mode *fallback* (`XML + Microsoft Edge Headless PDF`).
