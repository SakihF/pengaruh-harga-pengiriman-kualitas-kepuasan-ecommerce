# Project Based Learning Statistika: Tingkat Kepuasan Berbelanja di E-Commerce pada Mahasiswa Fakultas Teknik

Repositori ini berisi material analisis untuk tugas *Project Based Learning* (PBL) mata kuliah Statistika dengan topik **"Tingkat Kepuasan Berbelanja di E-Commerce pada Mahasiswa Fakultas Teknik"**.

## 📂 Struktur Repositori
- `kuesioner/` — Instrumen pernyataan kuesioner, kamus variabel, dan skala pengukuran (skala 1–3).
- `data/` — Dataset bersih hasil pembersihan (`Data_Bersih.csv`, $n = 57$ responden mahasiswa Fakultas Teknik).
- `analisis/` — Kodingan analisis statistik deskriptif, korelasi, pemodelan regresi linear berganda (OLS), dan uji asumsi klasik.
- `README.md` — Ringkasan proyek, variabel, hasil utama, dan panduan reproduksi analisis.

## 📋 Kamus Variabel
- **X1 — Harga & Promo** (`X1_1`–`X1_3`, 3 item, skala 1–3)
- **X2 — Kecepatan & Keandalan Pengiriman** (`X2_1`–`X2_3`, 3 item, skala 1–3)
- **X3 — Kualitas & Kesesuaian Produk** (`X3_1`–`X3_4`, 4 item, skala 1–3)
- **Y — Kepuasan Berbelanja** (`Y1`–`Y2`, 2 item, skala 1–3)

## 📊 Ringkasan Hasil Utama (OLS, $n = 57$)
- **Persamaan regresi (skor total):**
  $$\widehat{\text{Total\_Y}} = 0{,}0596 + 0{,}2231\,\text{Total\_X1} + 0{,}2306\,\text{Total\_X2} + 0{,}1645\,\text{Total\_X3}$$
- **Kebaikan model:** $R^2 = 0{,}549$ (*Adjusted* $R^2 = 0{,}524$), uji $F = 21{,}53$ ($p = 2{,}98 \times 10^{-9}$).
- **Uji parsial ($t$):** `Total_X1` ($p = 0{,}003$), `Total_X2` ($p = 0{,}016$), dan `Total_X3` ($p = 0{,}011$) seluruhnya berpengaruh positif signifikan terhadap `Total_Y`.
- **Asumsi klasik:** Residual berdistribusi normal (Shapiro-Wilk $p = 0{,}3202$; Jarque-Bera $p = 0{,}7702$), bebas autokorelasi kuat ($\text{DW} = 2{,}0421$), dan multikolinearitas rendah ($\text{VIF} \le 1{,}72$), namun terdeteksi gejala heteroskedastisitas (Breusch-Pagan $p = 0{,}0042$).

## 🚀 Cara Menjalankan Analisis
1. Pastikan Python 3 terinstal beserta paket `pandas`, `numpy`, `statsmodels`, `scipy`, dan `matplotlib`.
2. Letakkan `Data_Bersih.csv` di folder kerja yang sesuai dengan skrip analisis.
3. Jalankan skrip analisis di folder `analisis/` untuk mereplikasi statistik deskriptif, model OLS, dan uji asumsi klasik.

## 🔗 Publikasi Luaran
- **GitHub:** https://github.com/cyrusdimitri0-blip/pbl-kepuasan-ecommerce-ft
- **Instagram:** Dipublikasikan dalam 1 lembar poster infografis (1080 × 1350 px / rasio 4:5) dengan fitur **Kolaborasi** ke **`@infograteknik`**.
