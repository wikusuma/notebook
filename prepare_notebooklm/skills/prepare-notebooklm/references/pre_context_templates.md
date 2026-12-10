# Domain-Specific `00_MASTER_PRE_CONTEXT` Hierarchy Templates

Use these domain templates when customizing Section 2 (*Hierarki Otoritas Keilmuan / Rujukan*) and Section 3 (*Notebook Guide / Custom Instructions*) of `00_MASTER_PRE_CONTEXT.md` for a new NotebookLM project.

---

## 1. Hukum, Regulasi & Perpajakan (Legal, Compliance & Tax)
- **Tingkat 1 (Sumber Hukum Primer Berjenjang — Lex Superior):** UUD 1945 → Undang-Undang (UU / Perppu) → Peraturan Pemerintah (PP) → Peraturan Presiden (Perpres) → Peraturan Menteri / PMK → Peraturan Dirjen / SE / Kepdirjen.
- **Tingkat 2 (Asas Berlaku Waktu — Lex Posterior & Lex Specialis):** Periksa status keberlakuan tahun regulasi; tandai eksplisit regulasi lama yang sudah dicabut/diubah di dalam korpus agar tidak dikutip sebagai aturan aktif.
- **Tingkat 3 (Putusan Pengadilan / Yurisprudensi & Literatur Akademik):** Putusan MK/MA/Pengadilan Pajak, disusul buku ajar hukum dan artikel jurnal sebagai penjelasan doktrinal.
- **Instruksi Sitasi:** Wajib menyebutkan Nomor Peraturan, Tahun, Pasal, dan Ayat secara eksplisit.

---

## 2. Teknologi, Software Engineering & Cloud Architecture (IT / Engineering)
- **Tingkat 1 (Spesifikasi Resmi & Dokumentasi Vendor):** RFC / Standar ISO / Official Vendor Documentation & Architecture Whitepapers.
- **Tingkat 2 (Buku Referensi Arsitektur & Engineering):** Buku teknis utama (*O'Reilly, Manning, Addison-Wesley*, dsb.) untuk pola desain (*design patterns*) dan *best practices*.
- **Tingkat 3 (Catatan Operasional, Slide & Tutorial):** Panduan internal, *cheat sheets*, atau artikel blog.
- **Aturan Versi:** Waspadai perbedaan versi *framework/SDK/API*; sebutkan versi yang dirujuk dokumen bila terdapat *breaking changes*.

---

## 3. Kedokteran, Kesehatan & Farmasi (Medical & Clinical)
- **Tingkat 1 (Pedoman Praktik Klinis & Konsensus Resmi):** *Clinical Practice Guidelines* (WHO, Kemenkes, Perhimpunan Dokter Spesialis), Farmakope / Formularium Nasional.
- **Tingkat 2 (Systematic Review, Meta-Analisis & Buku Teks Utama):** *Harrison's, Guyton, Nelson*, Cochrane / jurnal *peer-reviewed*.
- **Tingkat 3 (Materi Edukasi Populer / Catatan Kuliah):** Hanya sebagai pelengkap penjelasan awam.
- **Instruksi Sitasi:** Pisahkan indikasi klinis berbasis bukti (*evidence-based*) dari studi kasus tunggal atau panduan edisi lama.

---

## 4. Keuangan, Bisnis, Investasi & Manajemen (Finance & Strategy)
- **Tingkat 1 (Standar Akuntansi & Laporan Resmi):** PSAK / IFRS, Laporan Tahunan (*Annual Report*), Prospektus, dan Regulasi OJK/BI.
- **Tingkat 2 (Buku Teks Keuangan & Metodologi Valuasi):** Literatur *corporate finance*, manajemen risiko, dan strategi bisnis.
- **Tingkat 3 (Riset Sekuritas, Opini Pasar & Studi Kasus):** Catat tanggal publikasi riset karena asumsi makroekonomi terikat konteks waktu.

---

## 5. Kajian Keislaman & Studi Agama (Islamic Studies)
- **Tingkat 1:** Nash Al-Qur'an & Terjemahan Resmi (sebutkan Surah & Ayat).
- **Tingkat 2:** Tafsir Mu'tabar (*Bil-Ma'tsur*, *Ahkam*, Kontemporer, & *Tafsir Ilmi*) serta Kamus Mufradat Al-Qur'an.
- **Tingkat 3:** Kutubus Sittah & Syarah Hadits (catat jilid yang tidak tersedia dalam korpus).
- **Tingkat 4:** Fiqih Perbandingan Mazhab (*Hanafi, Maliki, Syafi'i, Hanbali*), Ushul Fiqih, Akidah, & Faraidh (paparkan *khilafiyah* secara objektif beserta dalil).
- **Tingkat 5:** Sirah Nabawiyah & Sejarah Islam; **pisahkan secara tegas** buku karya penulis orientalis/sekuler/polemis eksternal yang hanya boleh dikutip bila ditanyakan perspektif kajian eksternal.

---

## 6. Riset Akademik, Sejarah & Ilmu Sosial (Academic & Humanities)
- **Tingkat 1:** Dokumen Arsip Primer, Data Statistik Resmi (BPS/Bank Dunia), dan Naskah Asli.
- **Tingkat 2:** Monograf Akademik & Jurnal *Peer-Reviewed*.
- **Tingkat 3:** Esai Populer, Biografi Sekunder, & Opini; bedakan fakta historis terverifikasi dari interpretasi historiografis penulis.
