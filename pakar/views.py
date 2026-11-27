from django.shortcuts import render
from .mesin_inferensi import diagnosa
from .basis_pengetahuan import POLUTAN

# Warna kartu hasil untuk tiap kategori
WARNA = {
    "BAIK": "#2e7d32",
    "SEDANG": "#d98c00",
    "TIDAK SEHAT": "#ef6c00",
    "SANGAT TIDAK SEHAT": "#c62828",
    "BERBAHAYA": "#4a148c",
}

# Keterangan singkat tiap polutan (ditampilkan di samping kotak isian)
INFO = {
    "PM10": "Debu halus (asap kendaraan, debu jalan)",
    "PM25": "Partikel sangat halus (asap pembakaran)",
    "SO2": "Sulfur dioksida (industri)",
    "CO": "Karbon monoksida (knalpot kendaraan)",
    "O3": "Ozon permukaan",
    "NO2": "Nitrogen dioksida (kendaraan)",
}

# Daftar skenario uji kasus untuk ditampilkan di halaman web
SKENARIO_UJI = [
    {
        "no": 1,
        "input_teks": "PM10 = 250, CO = 100",
        "nilai": {"PM10": 250.0, "CO": 100.0},
        "diharapkan": "SANGAT TIDAK SEHAT",
    },
    {
        "no": 2,
        "input_teks": "PM10 = 600",
        "nilai": {"PM10": 600.0},
        "diharapkan": "BERBAHAYA",
    },
    {
        "no": 3,
        "input_teks": "PM10 = 40, O3 = 35",
        "nilai": {"PM10": 40.0, "O3": 35.0},
        "diharapkan": "BAIK",
    },
    {
        "no": 4,
        "input_teks": "CO = 75",
        "nilai": {"CO": 75.0},
        "diharapkan": "SEDANG",
    },
    {
        "no": 5,
        "input_teks": "(Semua kosong)",
        "nilai": {},
        "diharapkan": "Belum bisa disimpulkan",
    },
]


def buat_tabel_uji_kasus():
    tabel = []
    for item in SKENARIO_UJI:
        res = diagnosa(item["nilai"])
        if res.get("kategori"):
            hasil_sistem = res["kategori"]
        elif res.get("pesan"):
            hasil_sistem = res["pesan"]
        else:
            hasil_sistem = "Belum bisa disimpulkan"

        status = "Sesuai" if hasil_sistem == item["diharapkan"] else "Cek Lagi"
        tabel.append({
            "no": item["no"],
            "input_teks": item["input_teks"],
            "diharapkan": item["diharapkan"],
            "hasil_sistem": hasil_sistem,
            "status": status,
        })
    return tabel


def index(request):
    hasil = None
    error = None
    isian = {}
    nilai = {}

    if request.method == "POST":
        for p in POLUTAN:
            teks = request.POST.get(p, "").strip()
            isian[p] = teks
            if teks != "":
                try:
                    angka = float(teks)
                    if angka < 0:
                        raise ValueError
                    nilai[p] = angka
                except ValueError:
                    error = f"Nilai {p} harus berupa angka (tidak boleh negatif)."
        if error is None:
            hasil = diagnosa(nilai)
            hasil["warna"] = WARNA.get(hasil["kategori"], "#555555")

    kolom = [(p, INFO[p], isian.get(p, "")) for p in POLUTAN]
    tabel_uji_kasus = buat_tabel_uji_kasus()
    return render(
        request,
        "pakar/index.html",
        {
            "kolom": kolom,
            "hasil": hasil,
            "error": error,
            "tabel_uji_kasus": tabel_uji_kasus,
        },
    )