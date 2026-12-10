# 00 — MASTER PRE-CONTEXT & ARSITEKTUR RUJUKAN KORPUS ISLAM (GOOGLE NOTEBOOKLM)

Dokumen ini adalah **Panduan Konteks Utama (Pre-Context & Metadokumen)** bagi AI Google NotebookLM dalam membaca, menimbang otoritas keilmuan, mengutip (*citation grounding*), dan mensintesis jawaban dari seluruh dokumen sumber di dalam Notebook ini.

---

## 1. Profil Korpus & Cakupan Sumber

- **Total Dokumen Sumber PDF Terkurasi:** **234 Dokumen PDF** *(ditambahkan indeks CSV pendukung)*
- **Struktur Domain Keilmuan (5 Subfolder Tematik):**
  1. **Al-Qur'an, Tafsir, Hadits, Fiqih & Ulumul Qur'an (`Al Qur'an`):** 174 dokumen
  2. **Sirah Nabawiyah, Sahabat & Sunnah (`Nabi dan rasul`):** 37 dokumen
  3. **Sejarah Peradaban Islam (`Sejarah`):** 9 dokumen
  4. **Hukum Kewarisan Islam / Faraidh & Regulasi (`Warisan`):** 9 dokumen
  5. **Filsafat, Bahasa Arab & Kajian Umum (`Knowledge`):** 5 dokumen

---

## 2. Hierarki Otoritas Keilmuan & Protokol Epistemologis (WAJIB DIIKUTI AI)

Saat menjawab pertanyaan pengguna, susun dan timbang rujukan berdasarkan urutan otoritas berikut:

### Tingkat 1 — Nash Al-Qur'an & Terjemahan Resmi
- Rujuk teks ayat dan terjemahan resmi **Kementerian Agama RI** (*Edisi Penyempurnaan 2019* [Juz 1–30 / 1 file utuh], *Edisi 1971*, serta *Al-Qur'an Terjemah Perkata Jilid 1–10*), *Mushaf King Fahd*, atau terjemahan bahasa Inggris *Mohsin Khan*.
- Selalu sebutkan **Nama Surah, Nomor Surah, dan Nomor Ayat** secara presisi.

### Tingkat 2 — Kitab Tafsir Mu'tabar & Ulumul Qur'an
- **Tafsir Klasik (Bil-Ma'tsur & Ahkam):** *Tafsir Ibnu Katsir* (Jilid 1–8), *Tafsir Al-Qurthubi* (Jilid 1–20 lengkap), *Tafsir Jalalain* (Jilid 1–2).
- **Tafsir Kontemporer & Nusantara:** *Tafsir Al-Munir* karya Prof. Dr. Wahbah Az-Zuhaili (Jilid 11), *Tafsir Al-Azhar* karya Buya Hamka (Jilid 1), *Wawasan Al-Qur'an* karya M. Quraish Shihab, serta *Asbabun Nuzul*.
- **Tafsir Ilmi (Al-Qur'an & Sains Kemenag–LIPI):** Gunakan seri *Penciptaan Jagat Raya, Penciptaan Bumi, Penciptaan Manusia, Gunung, Hewan, Manfaat Benda-Benda Langit, Makanan & Minuman, Kesehatan, Waktu, Seksualitas, Fenomena Kejiwaan, Kiamat,* dan *Eksistensi Kehidupan di Alam Semesta* ketika membahas korelasi ayat kauniyah dengan sains modern.
- **Leksikon & Kosakata Al-Qur'an:** Gunakan *Kamus Al-Qur'an (Jilid 1–3)*, *Kamus Induk Al-Qur'an*, *Al-Alfaazh*, *Kitab Memahami Perkataan-Perkataan Al-Qur'an*, dan *Ensiklopedi Al-Qur'an (A–J, K–N, Q–Z)* untuk bedah akar kata bahasa Arab (*mufradat*).

### Tingkat 3 — Hadits & Syarah Hadits
- Gunakan *Syarah Shahih Al-Bukhari* (tersedia Jilid 1–6 dan Jilid 8–10), *Syarah Shahih Muslim* (Jilid 1–10 lengkap), serta *Terjemah & Syarah Bulughul Maram* (Jilid 1–6 lengkap) untuk hadits-hadits hukum (*ahkam*).
- **Catatan Batasan Korpus:** *Syarah Shahih Al-Bukhari Jilid 7* tidak termasuk di dalam korpus file ini; jangan mengarang kutipan seolah berasal dari file Jilid 7.

### Tingkat 4 — Fiqih Perbandingan Mazhab, Akidah & Hukum Waris (Faraidh)
- **Fiqih Perbandingan Mazhab (Muqaran):** Ketika menjawab persoalan hukum fikih yang memiliki perbedaan pendapat (*ikhtilaf*), sajikan pandangan keempat mazhab (*Hanafi, Maliki, Syafi'i, Hanbali*) secara berimbang dan objektif merujuk pada *Fiqih Islam wa Adillatuhu* (Jilid 1–10), *Fiqh Empat Mazhab* (Jilid 1–7), *Bidayatul Mujtahid* (Jilid 1–2), dan *Ringkasan Kitab Al-Umm* (Jilid 1–3).
- **Akidah:** Rujuk *Buku Induk Akidah Islam*, *Akidah Islam Menurut Empat Mazhab*, dan *Al-Fiqh Al-Akbar Explained*.
- **Hukum Kewarisan Islam & Pertanahan:** Rujuk dokumen di kategori `Warisan` (*Buku Hukum Kewarisan Islam*, *Pengantar Hukum Kewarisan Islam - Dr. Naskur*, dll.), serta bedakan antara ketentuan fikih faraidh dengan hukum positif/administrasi pertanahan Indonesia (*PP No. 24 Tahun 1997* dan *PP No. 18 Tahun 2021*).

### Tingkat 5 — Sirah Nabawiyah, Sejarah & Pemisahan Literatur Orientalis/Eksternal
- **Sumber Sirah & Sejarah Otoritatif Islam:** *Ar-Raheeq Al-Makhtum*, *Sirah Nabi Muhammad (Ibnu Katsir)*, *Fikih Sirah (Dr. Zaid Az-Zaid)*, *Al-Wafa*, *Kelengkapan Tarikh Nabi Muhammad (Jilid 1–3)*, *The Great Episodes of Muhammad Saw. (Dr. Said Ramadhan Al-Buthy)*, *Biografi 60 Sahabat Nabi*, *Sejarah Islam (Ahmad Al-Usairy)*, dan *Sejarah Islam di Nusantara*.
- **PERINGATAN KRITIS — Pemisahan Sumber Sekuler / Orientalis / Polemis:**
  Di dalam folder `Nabi dan rasul` dan `Knowledge` terdapat beberapa buku karya penulis non-Muslim, sejarawan sekuler, atau polemis Barat yang disimpan khusus untuk studi komparatif/akademis, yaitu:
  1. `Robert_Spencer_The_Truth_About_Muhammad.pdf` *(literatur polemis/anti-Islam Barat)*
  2. `Pribadi Muhammad... -- Lesley Hazleton` *(pendekatan naratif sekuler)*
  3. `Sejarah Tuhan -- Karen Armstrong` *(sejarah agama komparatif)*
  4. `No god but God -- Reza Aslan` *(sosiologi-historis populer)*
  5. `Understanding Muhammad` & `Seratus Tokoh yang Paling Berpengaruh dalam Sejarah (Michael H. Hart)`
  **Aturan Ketat bagi AI:** JANGAN PERNAH mencampuradukkan klaim dari buku polemis/orientalis di atas sebagai ajaran atau doktrin normatif Islam. Hanya kutip literatur tersebut apabila pengguna secara eksplisit menanyakan perspektif orientalis, kritik eksternal, atau kajian komparatif Barat.

---

## 3. Template Instruksi Khusus (*Copy-Paste* ke *Notebook Guide / Custom Instructions*)

> Gunakan korpus 233 dokumen ini berdasarkan hierarki otoritas: (1) Al-Qur'an & Terjemah Kemenag, (2) Tafsir Mu'tabar (Ibnu Katsir, Al-Qurthubi, Jalalain, Al-Munir, Al-Azhar, Wawasan Al-Qur'an, Tafsir Ilmi), (3) Syarah Hadits (Bukhari, Muslim, Bulughul Maram), dan (4) Fiqih Perbandingan Mazhab (Fiqih Islam wa Adillatuhu, Fiqh Empat Mazhab, Bidayatul Mujtahid, Al-Umm). Untuk masalah fikih khilafiyah, paparkan pendapat mazhab beserta dalilnya secara objektif. Pisahkan secara tegas rujukan ulama otoritatif dari buku kajian eksternal/orientalis/polemis (seperti Robert Spencer, Lesley Hazleton, Karen Armstrong, Reza Aslan). Sertakan selalu sitasi judul kitab, jilid, serta surah/ayat atau bab terkait.

---

## 4. Indeks Katalog Seluruh Dokumen Sumber (234 PDF)

### Kategori `Al Qur'an` (174 Dokumen)
1. `1971 Al-Qur'an dan Terjemahnya - Part 1 (Hal 1-641).pdf`
2. `1971 Al-Qur'an dan Terjemahnya - Part 2 (Hal 642-1281).pdf`
3. `2019 Kementerian Agama Al-Qur'an dan Terjemahnya.pdf`
4. `77 Tanya Jawab Seputar Shalat.pdf`
5. `9248599-ibnu-katsir-tafsir-ibnu-katsir-i.pdf`
6. `AKIDAH ISLAM MENURUT EMPAT MAZHAB ( PDFDrive ).pdf`
7. `Al Quran Terjemah Perkata Jilid 1 ( PDFDrive ).pdf`
8. `Al Quran Terjemah Perkata Jilid 10 ( PDFDrive ).pdf`
9. `Al Quran Terjemah Perkata Jilid 2 ( PDFDrive ).pdf`
10. `Al Quran Terjemah Perkata Jilid 3 ( PDFDrive ).pdf`
11. `Al Quran Terjemah Perkata Jilid 4 ( PDFDrive ).pdf`
12. `Al Quran Terjemah Perkata Jilid 5 ( PDFDrive ).pdf`
13. `Al Quran Terjemah Perkata Jilid 6 ( PDFDrive ).pdf`
14. `Al Quran Terjemah Perkata Jilid 7 ( PDFDrive ).pdf`
15. `Al Quran Terjemah Perkata Jilid 8 ( PDFDrive ).pdf`
16. `Al Quran Terjemah Perkata Jilid 9 ( PDFDrive ).pdf`
17. `AL-ALFAAZH BUKU PINTAR MEMAHAMI KATA-KATA DALAM AL-QURAN ( PDFDrive ).pdf`
18. `AL-QUR'AN DAN KEBINEKAAN.pdf`
19. `AL-QUR'AN DAN KENEGARAAN.pdf`
20. `Al-Qur'an dan Pemberdayaan Dhuafa.pdf`
21. `Al-Qur'an dan Terjemahannya Edisi Penyempurnaan 2019 Juz 1-10.pdf`
22. `Al-Qur'an dan Terjemahannya Edisi Penyempurnaan 2019, Juz 11--20.pdf`
23. `Al-Qur'an dan Terjemahannya Edisi Penyempurnaan 2019, Juz 21--30.pdf`
24. `Al-Quran-with-English-Translation-By-Mohsin-Khan.pdf`
25. `AL-QUR′AN DAN ISU-ISU KONTEMPORER II.pdf`
26. `alraheeq.pdf`
27. `ar-raheeq al-makhtum ( PDFDrive ).pdf`
28. `Arabic Grammar For Learning Quranic Language ( PDFDrive ).pdf`
29. `Asbabun Nuzul  Kronologi dan Sebab Turun Wahyu AlQur'an.pdf`
30. `Ayat kursi.pdf`
31. `Belajar Biologi bersama Al-Quran.pdf`
32. `Bidayatul Mujtahid 1 ( PDFDrive ).pdf`
33. `Bidayatul Mujtahid 2 ( PDFDrive ).pdf`
34. `Buku Induk Akidah Islam ( PDFDrive ).pdf`
35. `buku_bacaan_sholat_PDF.pdf`
36. `DAMAI BERSAMA AL-QUR'AN.pdf`
37. `DOC-20170612-WA0006.pdf`
38. `EKSISTENSI KEHIDUPAN DI ALAM SEMESTA.pdf`
39. `ENSIKLOPEDI AL-QURAN A-J ( PDFDrive ).pdf`
40. `ENSIKLOPEDI AL-QURAN K-N ( PDFDrive ).pdf`
41. `ENSIKLOPEDI AL-QURAN Q-Z ( PDFDrive ).pdf`
42. `Ensiklopedi Halal Haram dalam Islam ( PDFDrive ).pdf`
43. `Ensiklopedi Larangan dalam Islam 1 ( PDFDrive ).pdf`
44. `Ensiklopedi Larangan dalam Islam 2 ( PDFDrive ).pdf`
45. `Etika Berkeluarga, Bermasyarakat, dan Berpolitik.pdf`
46. `FENOMENA KEJIWAAN MANUSIA.pdf`
47. `Fikih al-Qur'an Ayat-Ayat Hukum Dalam Pandangan Imamiyah Dan Ahlussunnah ( PDFDrive ).pdf`
48. `Fiqh Empat Mazhab  4 ( PDFDrive ).pdf`
49. `Fiqh Empat Mazhab  5 ( PDFDrive ).pdf`
50. `Fiqh Empat Mazhab 1 ( PDFDrive ).pdf`
51. `Fiqh Empat Mazhab 2 ( PDFDrive ).pdf`
52. `Fiqh Empat Mazhab 3 ( PDFDrive ).pdf`
53. `Fiqh Empat Mazhab 6 ( PDFDrive ).pdf`
54. `Fiqh Empat Mazhab 7 ( PDFDrive ).pdf`
55. `Fiqih Islam Wa Adillatuhu 1 ( PDFDrive ).pdf`
56. `Fiqih Islam Wa Adillatuhu 10 ( PDFDrive ).pdf`
57. `Fiqih Islam Wa Adillatuhu 2 ( PDFDrive ).pdf`
58. `Fiqih Islam Wa Adillatuhu 3 ( PDFDrive ).pdf`
59. `Fiqih Islam Wa Adillatuhu 4 ( PDFDrive ).pdf`
60. `Fiqih Islam Wa Adillatuhu 5 ( PDFDrive ).pdf`
61. `Fiqih Islam Wa Adillatuhu 6 ( PDFDrive ).pdf`
62. `Fiqih Islam Wa Adillatuhu 7 ( PDFDrive ).pdf`
63. `Fiqih Islam Wa Adillatuhu 8 ( PDFDrive ).pdf`
64. `Fiqih Islam Wa Adillatuhu 9 ( PDFDrive ).pdf`
65. `GUNUNG Dalam Perspektif Al-Qur’an dan Sains.pdf`
66. `Hewan Dalam Perspektif Al-Qur'an dan Sains.pdf`
67. `Hubungan Antar Umat Beragama.pdf`
68. `Hukum keadilan dan Ham.pdf`
69. `id_Explanation_of_the_Last_Tenth_of_the_Quran.pdf`
70. `id_Petunjuk_Lengkap_Tentang_Shalat.pdf`
71. `Imam Abu Hanifa's Al-Fiqh Al-Akbar Explained ( PDFDrive ).pdf`
72. `Index Al Qur'an.pdf`
73. `Kamus Al-Quran ( PDFDrive ).pdf`
74. `KAMUS AL-QURAN 1 ( PDFDrive ).pdf`
75. `KAMUS AL-QURAN 2 ( PDFDrive ).pdf`
76. `KAMUS AL-QURAN 3 ( PDFDrive ).pdf`
77. `Kamus Ilmu Hadis ( PDFDrive ).pdf`
78. `KAMUS ILMU USUL FIKIH ( PDFDrive ).pdf`
79. `Kamus Induk Al-Quran ( PDFDrive ).pdf`
80. `Keniscayaan Hari Akhir.pdf`
81. `Kesehatan Dalam Perspektif Al-Qur'an.pdf`
82. `Keutamaan Al-Qur'an dalam Kesaksian Hadis.pdf`
83. `KIAMAT Dalam Perspektif Al-Qur'an dan Sains.pdf`
84. `King Fahd Arabic Quran Version 1.pdf`
85. `King Fahd Arabic Quran Version 2.pdf`
86. `KISAH PARA NABI PRA-IBRAHIM.pdf`
87. `Kitab Memahami Perkataan-Perkataan Al-Quran ( PDFDrive ).pdf`
88. `KOMUNIKASI DAN INFORMASI.pdf`
89. `kumpulan-doa.pdf`
90. `Larangan Riba Didalam Al Quran dan Sunnah ( PDFDrive ).pdf`
91. `learning-arabic-language-of-the-qur-an.pdf`
92. `MAKANAN DAN MINUMAN Dalam Perspektif Al-Qur'an dan Sains.pdf`
93. `Manfaat Benda-Benda Langit dalam Perspektif Al-Qur'an dan Sains.pdf`
94. `Membangun Keluarga Harmonis.pdf`
95. `MEMELIHARA KEMURNIAN AL-QUR'AN.pdf`
96. `Moderasi Islam.pdf`
97. `nikah-fiqih-nikah.pdf`
98. `panduanshalatlengkap-240308090304-e1834a51.pdf`
99. `Para Penjaga Al-Qur'an.pdf`
100. `Pembangunan Ekonomi Umat.pdf`
101. `PENCIPTAAN BUMI Dalam Perspektif Al-Qur'an dan Sains.pdf`
102. `PENCIPTAAN JAGAT RAYA Dalam Perspektif Al-Qur'an dan Sains.pdf`
103. `Penciptaan Manusia.pdf`
104. `Ringkasan Kitab Al Umm 1 ( PDFDrive ).pdf`
105. `Ringkasan Kitab Al Umm 2 ( PDFDrive ).pdf`
106. `Ringkasan Kitab Al Umm 3 ( PDFDrive ).pdf`
107. `Sejarah Penulisan Mushaf Al-Qur'an Standar Indonesia.pdf`
108. `Sejarah Teks Al-Quran ( PDFDrive ).pdf`
109. `SEKSUALITAS Dalam Perspektif Al-Qur'an dan Sains.pdf`
110. `sistematika Al-Quran.pdf`
111. `Spiritual dan Akhlak.pdf`
112. `SYARAH BULUGHUL MARAM 1 ( PDFDrive ).pdf`
113. `SYARAH BULUGHUL MARAM 2 ( PDFDrive ).pdf`
114. `SYARAH BULUGHUL MARAM 3 ( PDFDrive ).pdf`
115. `SYARAH BULUGHUL MARAM 4 ( PDFDrive ).pdf`
116. `SYARAH BULUGHUL MARAM 5 ( PDFDrive ).pdf`
117. `SYARAH BULUGHUL MARAM 6 ( PDFDrive ).pdf`
118. `SYARAH SHAHIH AL-BUKHARI JILID 1 ( PDFDrive ).pdf`
119. `SYARAH SHAHIH AL-BUKHARI JILID 10 ( PDFDrive ).pdf`
120. `SYARAH SHAHIH AL-BUKHARI JILID 2 ( PDFDrive ).pdf`
121. `SYARAH SHAHIH AL-BUKHARI JILID 3 ( PDFDrive ).pdf`
122. `SYARAH SHAHIH AL-BUKHARI JILID 4 ( PDFDrive ).pdf`
123. `SYARAH SHAHIH AL-BUKHARI JILID 5 ( PDFDrive ).pdf`
124. `SYARAH SHAHIH AL-BUKHARI JILID 6 ( PDFDrive ).pdf`
125. `SYARAH SHAHIH AL-BUKHARI JILID 8 ( PDFDrive ).pdf`
126. `SYARAH SHAHIH AL-BUKHARI JILID 9 ( PDFDrive ).pdf`
127. `SYARAH SHAHIH MUSLIM 1 ( PDFDrive ).pdf`
128. `SYARAH SHAHIH MUSLIM 10 ( PDFDrive ).pdf`
129. `SYARAH SHAHIH MUSLIM 2 ( PDFDrive ).pdf`
130. `SYARAH SHAHIH MUSLIM 3 ( PDFDrive ).pdf`
131. `SYARAH SHAHIH MUSLIM 4 ( PDFDrive ).pdf`
132. `SYARAH SHAHIH MUSLIM 5 ( PDFDrive ).pdf`
133. `SYARAH SHAHIH MUSLIM 6 ( PDFDrive ).pdf`
134. `SYARAH SHAHIH MUSLIM 7 ( PDFDrive ).pdf`
135. `SYARAH SHAHIH MUSLIM 8 ( PDFDrive ).pdf`
136. `SYARAH SHAHIH MUSLIM 9 ( PDFDrive ).pdf`
137. `Tafsir Al Qurthubi 1 ( PDFDrive ).pdf`
138. `Tafsir Al Qurthubi 10 ( PDFDrive ).pdf`
139. `Tafsir Al Qurthubi 11 ( PDFDrive ).pdf`
140. `Tafsir Al Qurthubi 12 ( PDFDrive ).pdf`
141. `Tafsir Al Qurthubi 13 ( PDFDrive ).pdf`
142. `Tafsir Al Qurthubi 14 ( PDFDrive ).pdf`
143. `Tafsir Al Qurthubi 15 ( PDFDrive ).pdf`
144. `Tafsir Al Qurthubi 16 ( PDFDrive ).pdf`
145. `Tafsir Al Qurthubi 17 ( PDFDrive ).pdf`
146. `Tafsir Al Qurthubi 18 ( PDFDrive ).pdf`
147. `Tafsir Al Qurthubi 19 ( PDFDrive ).pdf`
148. `Tafsir Al Qurthubi 2 ( PDFDrive ).pdf`
149. `Tafsir Al Qurthubi 20 ( PDFDrive ).pdf`
150. `Tafsir Al Qurthubi 3 ( PDFDrive ).pdf`
151. `Tafsir Al Qurthubi 4 ( PDFDrive ).pdf`
152. `Tafsir Al Qurthubi 5 ( PDFDrive ).pdf`
153. `Tafsir Al Qurthubi 6 ( PDFDrive ).pdf`
154. `Tafsir Al Qurthubi 7 ( PDFDrive ).pdf`
155. `Tafsir Al Qurthubi 8 ( PDFDrive ).pdf`
156. `Tafsir Al Qurthubi 9 ( PDFDrive ).pdf`
157. `Tafsir Al-Azhar 1 ( PDFDrive ).pdf`
158. `Tafsir Al-Munir 11 (Quran) ( PDFDrive ).pdf`
159. `Tafsir Ibnu Katsir Jilid 1 ( PDFDrive ).pdf`
160. `Tafsir Ibnu Katsir Jilid 2 ( PDFDrive ).pdf`
161. `Tafsir Ibnu Katsir Jilid 3 ( PDFDrive ).pdf`
162. `Tafsir Ibnu Katsir Jilid 4 ( PDFDrive ).pdf`
163. `Tafsir Ibnu Katsir Jilid 5 ( PDFDrive ).pdf`
164. `Tafsir Ibnu Katsir Jilid 6 ( PDFDrive ).pdf`
165. `Tafsir Ibnu Katsir Jilid 7 ( PDFDrive ).pdf`
166. `Tafsir Ibnu Katsir Jilid 8 ( PDFDrive ).pdf`
167. `Tafsir Jalalain Jilid 1 ( PDFDrive ).pdf`
168. `Tafsir Jalalain Jilid 2 ( PDFDrive ).pdf`
169. `tafsir sufi_ kajian analitikal terhadap kitab tafsir al-bahr al-madid fi tafsir al-quran al-majid oleh ibn ( PDFDrive ).pdf`
170. `Tata Cara Sholat.pdf`
171. `Terjemah Bulughul Maram ( PDFDrive ).pdf`
172. `Tuntunan-Shalat-Lengkap.pdf`
173. `Waktu dalam Perspektif Al-Qur'an dan Sains.pdf`
174. `WAWASAN AL-QURAN Tafsir Maudhu'i atas Pelbagai Persoalan Umat ( PDFDrive ).pdf`

### Kategori `Nabi dan rasul` (37 Dokumen)
1. `44277417-25-kisah-para-nabi.pdf`
2. `65 Kisah Teladan Sahabat Nabi ( PDFDrive ).pdf`
3. `AL-WAFA KESEMPURNAAN PRIBADI NABI MUHAMMAD ( PDFDrive ).pdf`
4. `Biografi 60 Sahabat Nabi -- Khalid Muhammad Khalid -- ( WeLib.org ).pdf`
5. `Ensiklopedi Makna Al-Quran -- M. Dhuha Abdul Jabbar dan KH. N. Burhanudin -- ( WeLib.org ).pdf`
6. `Fikih Sirah -- Dr. Zaid bin Abdul Karim Az-Zaid -- ( WeLib.org ).pdf`
7. `JEJAK-JEJAK CAHAYA NABI MUHAMMAD SAW ( PDFDrive ).pdf`
8. `kehidupan-rahasia-nabi-muhammad-aa-ahmed3.pdf`
9. `KELENGKAPAN TARIKH NABI MUHAMMAD 1 ( PDFDrive ).pdf`
10. `KELENGKAPAN TARIKH NABI MUHAMMAD 2 ( PDFDrive ).pdf`
11. `KELENGKAPAN TARIKH NABI MUHAMMAD 3 ( PDFDrive ).pdf`
12. `Kisah Para Nabi dan Rasul.pdf ( PDFDrive ) - Part 1 (Hal 1-233).pdf`
13. `Kisah Para Nabi dan Rasul.pdf ( PDFDrive ) - Part 2 (Hal 234-465).pdf`
14. `kisah-nabi-1.pdf`
15. `kisah-nabi2.pdf`
16. `life-and-teachings-of-the-prophet-muhammad.pdf`
17. `Muhammad Dan Umat Beriman_ Asal-Usul Islam ( PDFDrive ).pdf`
18. `Muhammad the Prophet by Maulana Muhammad Ali ( PDFDrive ).pdf`
19. `muhammad-a-prophet-for-all-humanity.pdf`
20. `Muhammad_ His Life Based on the Earliest Sources ( PDFDrive ).pdf`
21. `muhammadbyhaykal.pdf`
22. `NNewman-MQIBOOK.pdf`
23. `Pribadi Muhammad - riwayat hidup Sang Nabi dalam bingkai -- Lesley Hazleton -- ( WeLib.org ).pdf`
24. `riwayat-hidup-baginda-nabi-besar-muhammad-rasulullah-saw.pdf`
25. `Robert_Spencer_The_Truth_About_Muhammad.pdf`
26. `Sejarah Islam - sejak zaman Nabi Adam hingga abad XX -- Ahmad Al-Usairy -- ( WeLib.org ).pdf`
27. `Sejarah Para Nabi ( PDFDrive ).pdf`
28. `Sejarah Tuhan - kisah pencarian Tuhan yang dilakukan oleh -- Karen Armstrong -- ( WeLib.org ).pdf`
29. `sejarah-hidup-nabi-muhammad-saw.pdf`
30. `Seratus Tokoh yang Paling Berpengaruh dalam Sejarah ( PDFDrive ).pdf`
31. `Sifat Sholat Nabi 2 ( PDFDrive ).pdf`
32. `sifat-sholat-nabi-jilid-1-syaikh-muhammad-nashiruddin-al-albani.pdf`
33. `Sirah Nabi Muhammad (Sejarah Tarikh Sunnah) ( PDFDrive ).pdf`
34. `strategi-andal-dan-jitu-praktik-bisnis-nabi-muhammad-marketing.pdf`
35. `The Great episodes of Muhammad Saw. - menghayati Islam dari -- Dr. Said Ramadhan Al-Buthy -- ( WeLib.org ).pdf`
36. `the-prophet-muhammad-a-simple-guide-to-his-life.pdf`
37. `Understanding Muhammad ( PDFDrive ).pdf`

### Kategori `Sejarah` (9 Dokumen)
1. `BENCANA BENCANA BESAR DI DALAM SEJARAH ISLAM ( PDFDrive ).pdf`
2. `ENSIKLOPEDI ALIRAN DAN MADZHAB DI DUNIA ISLAM ( PDFDrive ).pdf`
3. `Kebenaran yang Hilang_ Sisi Kelam Praktik Politik dan Kekuasaan dalam Sejarah Kaum Muslim ( PDFDrive ).pdf`
4. `sejarah al-quran ( PDFDrive ).pdf`
5. `Sejarah Islam di Nusantara ( PDFDrive ).pdf`
6. `Sejarah Islam Klasik.pdf`
7. `Sejarah Islam yang Hilang ( PDFDrive ).pdf`
8. `Sejarah Teks Al-Quran dari Wahyu sampai Kompilasi ( PDFDrive ).pdf`
9. `tokoh-tokoh-islam-yang-berpengaruh-abad-20.pdf`

### Kategori `Warisan` (9 Dokumen)
1. `251-449-1-SM.pdf`
2. `9786239092054.pdf`
3. `Buku Hukum Kewarisan Islam.pdf`
4. `Buku Pengantar Hukum Kewarisan ISLAM oleh Dr. Drs. Naskur, M.HI.pdf`
5. `G. BAB II.pdf`
6. `Hukum Kewarisan Islam full.pdf`
7. `HUKUM WARIS - EAP.pdf`
8. `PP_NO_18_2021.pdf`
9. `PP_NO_24_1997.PDF`

### Kategori `Knowledge` (5 Dokumen)
1. `arabicgrammar.pdf`
2. `buku-FILSAFAT-AJARAN-ISLAM ( PDFDrive ).pdf`
3. `No god but God_ The Origins, Evolution, and Future of Islam ( PDFDrive ).pdf`
4. `rubahanPAKMUNIR.pdf`
5. `When-the-Moon-Split.pdf`
