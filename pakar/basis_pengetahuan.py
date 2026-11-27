# ============================================================
# BASIS PENGETAHUAN - Sistem Pakar Kualitas Udara (ISPU)
# Pengetahuan disimpan sebagai data (list of dictionary), terpisah
# dari mesin inferensi.
# Acuan kategori: ISPU (0-50 baik, 51-100 sedang, 101-200 tidak sehat,
# 201-300 sangat tidak sehat, >300 berbahaya).
# ============================================================

POLUTAN = ["PM10", "PM25", "SO2", "CO", "O3", "NO2"]
TINGKAT = ["baik", "sedang", "tidak sehat", "sangat tidak sehat", "berbahaya"]

# Urutan keparahan (dipakai untuk memilih kategori terburuk)
URUTAN_KATEGORI = [
    "KATEGORI: BAIK",
    "KATEGORI: SEDANG",
    "KATEGORI: TIDAK SEHAT",
    "KATEGORI: SANGAT TIDAK SEHAT",
    "KATEGORI: BERBAHAYA",
]

aturan = []

# --- Lapis 1: tingkat tiap polutan -> "ada polutan <tingkat>" ---9
# Contoh: JIKA "PM10 sedang" MAKA "ada polutan sedang"
for p in POLUTAN:
    for t in TINGKAT:
        aturan.append({"jika": [f"{p} {t}"], "maka": f"ada polutan {t}"})

# --- Lapis 2: "ada polutan <tingkat>" -> kategori udara ---
for t in TINGKAT:
    aturan.append({"jika": [f"ada polutan {t}"], "maka": f"KATEGORI: {t.upper()}"})

# --- Lapis 3: kategori -> saran ---
aturan += [
    {"jika": ["KATEGORI: BAIK"],
     "maka": "SARAN: Udara bersih. Aman beraktivitas di luar ruangan."},
    {"jika": ["KATEGORI: SEDANG"],
     "maka": "SARAN: Kelompok sensitif (anak, lansia, penderita asma) sebaiknya mengurangi aktivitas berat di luar."},
    {"jika": ["KATEGORI: TIDAK SEHAT"],
     "maka": "SARAN: Gunakan masker di luar ruangan dan kurangi aktivitas fisik berat."},
    {"jika": ["KATEGORI: SANGAT TIDAK SEHAT"],
     "maka": "SARAN: Hindari aktivitas di luar ruangan; tutup jendela dan gunakan masker."},
    {"jika": ["KATEGORI: BERBAHAYA"],
     "maka": "SARAN: Tetap di dalam ruangan dan segera cari bantuan medis bila sesak napas."},
]