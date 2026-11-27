# ============================================================
# MESIN INFERENSI - forward chaining (generik, tidak tahu isi aturan)
# ============================================================
from .basis_pengetahuan import aturan, POLUTAN, URUTAN_KATEGORI


def nilai_ke_tingkat(nilai):
    """Ubah angka ISPU menjadi tingkat (acuan ISPU)."""
    if nilai <= 50:
        return "baik"
    elif nilai <= 100:
        return "sedang"
    elif nilai <= 200:
        return "tidak sehat"
    elif nilai <= 300:
        return "sangat tidak sehat"
    return "berbahaya"


def forward_chaining(aturan, fakta_awal):
    """Menalar maju: ulangi selama masih lahir fakta baru. Mengembalikan (fakta, jejak)."""
    fakta = list(fakta_awal)
    jejak = []                       # catatan aturan yang terpicu (fasilitas penjelasan)
    ada_baru = True
    while ada_baru:
        ada_baru = False
        for r in aturan:
            terpenuhi = all(k in fakta for k in r["jika"])
            if terpenuhi and r["maka"] not in fakta:
                fakta.append(r["maka"])
                jejak.append((r["jika"], r["maka"]))
                ada_baru = True
    return fakta, jejak


def diagnosa(nilai_polutan):
    """nilai_polutan: dict, contoh {"PM10": 120, "SO2": 10}. Polutan yang kosong boleh dilewati."""
    fakta_awal = []
    for p in POLUTAN:
        v = nilai_polutan.get(p)
        if v is not None:
            fakta_awal.append(f"{p} {nilai_ke_tingkat(v)}")

    fakta, jejak = forward_chaining(aturan, fakta_awal)

    # Penyelesaian konflik: bila beberapa kategori terpicu, ambil yang TERBURUK
    kategori = [k for k in URUTAN_KATEGORI if k in fakta]
    if not kategori:
        return {"kategori": None, "saran": "Belum bisa disimpulkan - data polutan tidak cukup.",
                "dominan": None, "jejak": jejak}

    terburuk = kategori[-1]
    saran = [f for f in fakta if f.startswith("SARAN:") and
             any(r["maka"] == f and r["jika"] == [terburuk] for r in aturan)]
    dominan = max((p for p in POLUTAN if nilai_polutan.get(p) is not None),
                  key=lambda p: nilai_polutan[p])
    return {"kategori": terburuk.replace("KATEGORI: ", ""),
            "saran": saran[0].replace("SARAN: ", ""),
            "dominan": dominan, "jejak": jejak}