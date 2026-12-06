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

## Cara Menjalankan Kode Analisis

1. Pastikan **Python 3** sudah terpasang di komputer kamu.
2. Pasang *library* yang dibutuhkan dari `requirements.txt` (seperti `pandas`, `numpy`, `statsmodels`, `scipy`, dan `matplotlib`).
3. Jalankan skrip analisis yang ada di folder `code/` sambil memastikan path file di `data/` sudah sesuai.

## Publikasi Poster Infografis

- **Repositori GitHub:** `https://github.com/SakihF/pengaruh-harga-pengiriman-kualitas-kepuasan-ecommerce`
- **Instagram:** Poster infografis berukuran **1080 × 1350 px** (rasio **4:5**, 1 lembar) diunggah dengan fitur **Kolaborasi** ke akun **`@infograteknik`**.
