<img width="1080" height="1260" alt="WhatsApp Image 2026-12-06 at 11 40 23" src="https://github.com/user-attachments/assets/66fb1fac-44be-44b4-8ae3-f85e97b57464" />
<img width="1600" height="874" alt="4" src="https://github.com/user-attachments/assets/408f7081-8f6b-413e-9746-0b8d84214617" />
<img width="1600" height="893" alt="3" src="https://github.com/user-attachments/assets/b8cd7d70-ed29-4ebb-81d7-1e365fd94d89" />
<img width="1600" height="1040" alt="2" src="https://github.com/user-attachments/assets/9591e103-ffc6-4c52-83b8-a1d5b1edc701" />
<img width="1600" height="1028" alt="5" src="https://github.com/user-attachments/assets/3c2a8dae-630b-4bfe-bcb9-6556c8e31fb5" />
# Kepuasan Berbelanja di E-Commerce pada Mahasiswa Fakultas Teknik

Repositori ini berisi data, kuesioner, dan kode analisis untuk tugas *Project Based Learning* (PBL) mata kuliah Statistika. Tujuan proyek ini adalah melihat seberapa puas mahasiswa Fakultas Teknik berbelanja di *e-commerce* serta faktor apa saja yang paling memengaruhinya.

## Apa yang Ada di Repositori Ini?

- `kuesioner/` — Daftar pernyataan survei, arti tiap variabel, dan aturan skor (skala 1 sampai 3).
- `data/` — Data survei yang sudah dibersihkan dari **57 responden** mahasiswa Fakultas Teknik.
- `code/` — Kode program Python untuk mengolah data, menghitung rata-rata, dan menjalankan analisis regresi linear berganda (OLS), lengkap dengan `requirements.txt`.
- `hasil/` — Gambar grafik dan ringkasan keluaran dari kode analisis.

## Variabel yang Diteliti

- **Harga & Promo (`X1`)** — Seberapa murah harga, sesuai dengan uang saku mahasiswa, dan terbantu promo/gratis ongkir (3 pertanyaan, skor 1–3).
- **Kecepatan & Keandalan Pengiriman (`X2`)** — Seberapa cepat pesanan diproses, ketepatan waktu tiba, dan minim kendala pengiriman (3 pertanyaan, skor 1–3).
- **Kualitas & Kesesuaian Produk (`X3`)** — Kesesuaian barang yang diterima dengan foto, deskripsi, kondisi fisik tanpa cacat, dan ulasan (4 pertanyaan, skor 1–3).
- **Kepuasan Berbelanja (`Y`)** — Tingkat kepuasan belanja secara umum dan keinginan merekomendasikan ke teman (2 pertanyaan, skor 1–3).

## Ringkasan Temuan Utama (57 Responden)

- **Seberapa kuat pengaruhnya secara bersama-sama?** Ketiga faktor di atas bersama-sama menjelaskan sekitar **54,9%** variasi tingkat kepuasan belanja pada data ini ($R^2 = 0.549$, *Adjusted* $R^2 = 0.524$, uji $F = 21.53$ dengan $p < 0.001$). Sisanya sekitar **45,1%** dipengaruhi faktor lain di luar model.
- **Apakah tiap faktor berpengaruh?** Ya, secara statistik ketiga faktor berpengaruh positif dan signifikan terhadap kepuasan belanja:
  - **Harga & Promo (`X1`):** berpengaruh positif signifikan ($p = 0.003$).
  - **Kecepatan & Keandalan Pengiriman (`X2`):** berpengaruh positif signifikan ($p = 0.016$).
  - **Kualitas & Kesesuaian Produk (`X3`):** berpengaruh positif signifikan ($p = 0.011$).
- **Rumus garis tren skor total:**

$$\widehat{\mathrm{Total\_Y}} = 0.0596 + 0.2231\,\mathrm{Total\_X1} + 0.2306\,\mathrm{Total\_X2} + 0.1645\,\mathrm{Total\_X3}$$

- **Catatan kualitas model & keterbatasan:** Sisa galat (selisih nilai asli dan prediksi) terdistribusi normal (Shapiro-Wilk $p = 0.3202$, Jarque-Bera $p = 0.7702$), tidak menunjukkan autokorelasi kuat ($\mathrm{DW} = 2.0421$), dan antarvariabel bebas tidak saling tumpang tindih berlebihan ($\mathrm{VIF} \le 1.72$). Namun, ada indikasi penyebaran galat yang tidak merata (*heteroskedastisitas*, Breusch-Pagan $p = 0.0042$), jumlah responden didominasi angkatan 2026, dan hubungan statistik pada survei tidak otomatis membuktikan sebab-akibat mutlak.

## Visualisasi & Keterangan Gambar

- **Ringkasan Sampel & Skor Rata-Rata Variabel** (`hasil/ringkasan_sampel_skor.png`):
  ![Ringkasan Sampel & Skor Rata-Rata Variabel](hasil/ringkasan_sampel_skor.png)
  *Keterangan:* Menunjukkan profil 57 responden mahasiswa Fakultas Teknik Untirta yang didominasi angkatan 2026 (50 orang atau 87,72%, diikuti angkatan 2025 sebanyak 5 orang / 8,77%, angkatan 2024 sebanyak 1 orang / 1,75%, dan angkatan 2023 sebanyak 1 orang / 1,75%) serta rata-rata skor pada skala 1–3 (`1 = Sangat Tidak Setuju`, `2 = Netral/Cukup`, `3 = Sangat Setuju`): Harga & Promo (`X1`) sebesar `2,73` (`SD = 0,46`), Kepuasan Berbelanja (`Y`) sebesar `2,65` (`SD = 0,48`), Kecepatan Pengiriman (`X2`) sebesar `2,53` (`SD = 0,42`), dan Kualitas Produk (`X3`) sebesar `2,52` (`SD = 0,45`).

- **Daya Jelaskan Model Regresi ($R^2$)** (`hasil/daya_jelaskan_r2.png`):
  ![Daya Jelaskan Model Regresi](hasil/daya_jelaskan_r2.png)
  *Keterangan:* Memperlihatkan bahwa 54,9% variasi kepuasan berbelanja (`R² = 0,549`) dijelaskan oleh Harga, Kualitas, dan Pengiriman secara simultan (`F(3, 53) = 21,53; p < 0,001`), sedangkan 45,1% sisanya berasal dari faktor lain di luar model (seperti UI/UX dan keamanan).

- **Koefisien Regresi (B) & Selang Kepercayaan 95%** (`hasil/koefisien_b_ci95.png`):
  ![Koefisien Regresi (B) & Selang Kepercayaan 95%](hasil/koefisien_b_ci95.png)
  *Keterangan:* Menampilkan estimasi koefisien regresi tak terstandarisasi dan selang kepercayaan 95% (skala 1–3) yang seluruhnya berada di kanan garis `0` (`F(3, 53) = 21,53; p < 0,001`): Harga & Promo (`X1`) `0,335 [0,118; 0,551]` (`p = 0,003`), Kualitas Produk (`X3`) `0,329 [0,078; 0,580]` (`p = 0,011`), dan Kecepatan Pengiriman (`X2`) `0,346 [0,066; 0,626]` (`p = 0,016`).

- **Peringkat Faktor Penentu Kepuasan Berbelanja (Beta)** (`hasil/peringkat_faktor_beta.png`):
  ![Peringkat Faktor Penentu Kepuasan Berbelanja](hasil/peringkat_faktor_beta.png)
  *Keterangan:* Mengurutkan kekuatan pengaruh relatif berdasarkan koefisien terstandarisasi (`Beta`) pada regresi OLS (`n = 57, α = 0,05`): `#1 Harga & Promo (X1)` (`0,317`, `p = 0,003`), `#2 Kualitas Produk (X3)` (`0,310`, `p = 0,011`), dan `#3 Kecepatan Pengiriman (X2)` (`0,300`, `p = 0,016`).

- **QR Code Akses Data & Kode** (`hasil/qr_github_sakihf.png`):
  ![QR Code GitHub SakihF](hasil/qr_github_sakihf.png)
  *Keterangan:* Kode QR *"SCAN DATA & KODE — GitHub • SakihF"* untuk membuka repositori GitHub proyek secara langsung.

## Cara Menjalankan Kode Analisis

1. Pastikan **Python 3** sudah terpasang di komputer kamu.
2. Pasang *library* yang dibutuhkan dari `requirements.txt` (seperti `pandas`, `numpy`, `statsmodels`, `scipy`, dan `matplotlib`).
3. Jalankan skrip analisis yang ada di folder `code/` sambil memastikan path file di `data/` sudah sesuai.

## Publikasi Poster Infografis

- **Repositori GitHub:** `https://github.com/SakihF/pengaruh-harga-pengiriman-kualitas-kepuasan-ecommerce`
- **Instagram:** Poster infografis berukuran **1080 × 1350 px** (rasio **4:5**, 1 lembar) diunggah dengan fitur **Kolaborasi** ke akun **`@infograteknik`**.
```[cite: 12, 13, 14, 15, 16, 17]
