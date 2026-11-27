# Sistem Pakar Kualitas Udara Jakarta (ISPU)
Nama: Cindy Eka Ramadani  
NIM: 253307032
Kelas: 3B

## Masalah yang diselesaikan
Angka ISPU per polutan (PM10, PM2.5, SO2, CO, O3, NO2) sering membingungkan untuk menentukan aman tidaknya aktivitas luar ruangan. Aplikasi ini membaca nilai ISPU, menentukan kategori udara (Baik sampai Berbahaya), polutan dominan, dan saran aktivitas, lengkap dengan daftar aturan yang terpicu.

## Dataset
Sumber: Air Quality Index in Jakarta (Taufiq Pohan), Kaggle (data asli Satu Data Jakarta / DLH DKI Jakarta). Tautan: https://www.kaggle.com/datasets/senadu34/air-quality-index-in-jakarta-2010-2021?resource=download
Lisensi: Database Contents License (DbCL) v1.0
Jumlah data: 5.173 baris (`ispu_dki1.csv`, stasiun DKI1 Bunderan HI, periode 2010-01-01 s.d. 2025-02-28; tahun 2022 tidak ada). Kolom: `tanggal`, `stasiun`, `pm25`, `pm10`, `so2`, `co`, `o3`, `no2`, `max`, `critical`, `categori`. Pra-pemrosesan: 114 baris `TIDAK ADA DATA` dibuang jadi 5.059 baris; `pm25` kosong di 4.027 baris sehingga diperlakukan opsional; nilai ISPU dikonversi ke tingkat sebelum masuk mesin inferensi.

## Metode
Sistem pakar berbasis aturan dengan *forward chaining* pada aplikasi web Django, memisahkan basis pengetahuan dan mesin inferensi:
- `pakar/basis_pengetahuan.py`: 40 aturan JIKA–MAKA (`list` of `dict`) — 30 aturan tingkat polutan (6 polutan × 5 tingkat), 5 aturan kategori, 5 aturan saran.
- `pakar/mesin_inferensi.py`: *forward chaining*, konversi nilai ke tingkat, dan penyelesaian konflik (memilih kategori terburuk).
- `pakar/views.py`: memproses input form, validasi angka, memanggil `diagnosa()`.
- `pakar/templates/pakar/index.html`: form input, hasil, jejak aturan, tabel kategori, tabel uji kasus.

Rentang ISPU: 0–50 Baik, 51–100 Sedang, 101–200 Tidak Sehat, 201–300 Sangat Tidak Sehat, >300 Berbahaya.

## Hasil & evaluasi

A. Uji skenario
| No | Input uji | Hasil diharapkan | Hasil sistem | Status |
|---|---|---|---|---|
| 1 | PM10 = 250, CO = 100 | SANGAT TIDAK SEHAT | SANGAT TIDAK SEHAT | Sesuai |
| 2 | PM10 = 600 | BERBAHAYA | BERBAHAYA | Sesuai |
| 3 | PM10 = 40, O3 = 35 | BAIK | BAIK | Sesuai |
| 4 | CO = 75 | SEDANG | SEDANG | Sesuai |
| 5 | (semua kosong) | Belum bisa disimpulkan | Belum bisa disimpulkan | Sesuai |

B. Uji data nyata (`evaluasi.py` pada 5.059 baris)
Benar: 5.027 / 5.059 (akurasi 99,37%) — BAIK: 1.170/1.189 (98,4%), SEDANG: 3.672/3.684 (99,7%), TIDAK SEHAT: 185/186 (99,5%).

| No | Tanggal | Input (ISPU) | Kunci (dataset) | Hasil sistem | Status |
|---|---|---|---|---|---|
| 1 | 2010-01-01 | PM10=60, SO2=4, CO=73, O3=27, NO2=14 | SEDANG | SEDANG | Benar |
| 2 | 2010-01-02 | PM10=32, SO2=2, CO=16, O3=33, NO2=9 | BAIK | BAIK | Benar |
| 3 | 2010-04-08 | PM10=65, SO2=15, CO=54, O3=102, NO2=27 | TIDAK SEHAT | TIDAK SEHAT | Benar |
| 4 | 2020-09-04 | PM10=48, SO2=19, CO=5, O3=44, NO2=9 | SEDANG | BAIK | Salah |
| 5 | 2020-09-17 | PM10=45, SO2=18, CO=4, O3=49, NO2=10 | SEDANG | BAIK | Salah |
| 6 | 2020-09-20 | PM10=44, SO2=19, CO=3, O3=35, NO2=6 | SEDANG | BAIK | Salah |
| 7 | - | (kosong) | - | Belum bisa disimpulkan | Benar |

Pada baris 4–6 yang berstatus Salah, seluruh nilai polutan yang tercatat berada di bawah 50, tetapi kunci dataset bernilai `SEDANG`—kemungkinan karena ada data polutan yang tidak tercatat (seperti `PM2.5` yang banyak kosong) atau inkonsistensi data asli.

## Cara menjalankan
Aplikasi web ini dibangun menggunakan Django. Setelah server aktif, buka `http://127.0.0.1:8000` di browser untuk memakai sistem pakar ISPU.

```
python -m venv venv
venv\Scripts\activate
pip install django
python manage.py migrate
python manage.py runserver
```

## Refleksi singkat
Yang berhasil: aplikasi web berjalan dengan baik, aturan forward chaining dapat menalar input polutan menjadi kategori dan saran, serta seluruh skenario uji dan pengujian 5.059 baris data menghasilkan akurasi 99,37%.

Keterbatasan: terdapat data kosong pada beberapa kolom polutan (terutama PM2.5) dan beberapa baris pada dataset menunjukkan perbedaan hasil karena data polutan yang tercatat tidak lengkap, serta aturan masih berbasis batas ISPU statis.

Rencana perbaikan: melengkapi penanganan data yang tidak lengkap, memperkaya variasi skenario saran kesehatan, dan menguji ke stasiun pemantau lain bila diperlukan.