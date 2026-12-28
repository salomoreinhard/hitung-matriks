# Hitung Matriks

Kalkulator aljabar linear berbasis web untuk menghitung RREF, determinan, invers, dan sistem persamaan linear (SPL). Setiap hasil ditampilkan bersama langkah-langkahnya.

**Salomo Reinhard - 140810250034**  
Proyek Aljabar Linier - Kelas B - 2026

## Buka aplikasi

Link: (menyusul)

Kalau muncul halaman bahwa aplikasi sedang tidur, klik tombol "Yes, get this app back up!" lalu tunggu sebentar. Tidak perlu login.

## Fitur

| Menu | Ukuran maksimal | Hasil |
|---|---|---|
| RREF | 6 baris x 7 kolom | bentuk eselon baris tereduksi dan rank |
| Determinan | 6 x 6 | nilai determinan dan rinciannya |
| Invers | 6 x 6 | matriks invers, atau keterangan kalau matriksnya singular |
| SPL | 4 persamaan, 5 variabel | solusi tunggal, tak hingga banyak, atau tidak ada solusi |

- Input bisa bilangan bulat, desimal, atau pecahan seperti `3/4`. Kotak kosong dianggap 0.
- Perhitungan memakai pecahan, jadi hasilnya tidak dibulatkan.
- Tiap langkah operasi baris ada alasannya dan bisa diputar satu per satu.
- Jawaban invers dan SPL diperiksa lagi oleh program.
- SPL dengan 2 variabel dilengkapi grafik.
- Hasil dan langkahnya bisa diunduh sebagai file `.txt`.
- Ada riwayat 5 perhitungan terakhir dan mode gelap.

## Cara pakai

1. Pilih menu RREF, Determinan, Invers, atau SPL.
2. Atur ukuran matriksnya.
3. Isi angkanya, atau tekan **Isi contoh**.
4. Tekan **Hitung**.

## Cara menghitungnya

Semua menu memakai eliminasi Gauss-Jordan yang ditulis sendiri di `hitung.py`, tanpa library matematika.

- **RREF:** cari pivot, tukar baris kalau perlu, jadikan pivot 1, lalu nolkan angka lain di kolom itu.
- **Determinan:** hasil kali semua pembagi pivot, tandanya dibalik setiap kali baris ditukar.
- **Invers:** matriks `[A | I]` direduksi sampai menjadi `[I | A⁻¹]`.
- **SPL:** matriks `[A | b]` direduksi, lalu jenis solusinya dilihat dari pivot dan variabel bebasnya.

## Isi file

| File | Isi |
|---|---|
| `streamlit_app.py` | file utama yang dijalankan |
| `hitung.py` | pecahan dan semua perhitungan matriks |
| `tampilan.py` | formulir, hasil, dan langkah-langkah |
| `grafik.py` | grafik SPL 2 variabel |
| `gaya.py` | CSS |
| `skrip.py` | JavaScript untuk halaman awal, tombol tema, dan pemutar langkah |
| `requirements.txt` | library yang dipakai (hanya Streamlit) |

## Menjalankan di laptop

```
pip install -r requirements.txt
streamlit run streamlit_app.py
```
