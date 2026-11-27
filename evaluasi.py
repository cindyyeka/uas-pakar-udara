# Evaluasi sistem pakar terhadap dataset ISPU (kolom "categori" sebagai kunci jawaban)
import csv
from collections import Counter
from pakar.mesin_inferensi import diagnosa
from pakar.basis_pengetahuan import POLUTAN

with open("ispu_dki1.csv", encoding="utf-8") as f:
    baris = list(csv.DictReader(f))

def baca(r):
    nilai = {}
    for p in POLUTAN:
        teks = (r.get(p.lower()) or "").strip()
        if teks != "":
            nilai[p] = float(teks)
    return nilai

data = [r for r in baris if r["categori"] != "TIDAK ADA DATA"]
benar = 0
cocok = Counter()
total = Counter()
salah = []
contoh = {}                       # satu contoh benar untuk tiap kategori
for r in data:
    nilai = baca(r)
    prediksi = diagnosa(nilai)["kategori"]
    total[r["categori"]] += 1
    if prediksi == r["categori"]:
        benar += 1
        cocok[r["categori"]] += 1
        contoh.setdefault(r["categori"], (r["tanggal"], nilai, prediksi))
    else:
        salah.append((r["tanggal"], nilai, r["categori"], prediksi))

print(f"Jumlah baris diuji : {len(data)}")
print(f"Prediksi benar     : {benar}")
print(f"Akurasi            : {benar/len(data)*100:.2f}%")
print()
for k in total:
    print(f"{k:12s} benar {cocok[k]} dari {total[k]}")
print()
print("Contoh kasus salah (5 pertama):")
for s in salah[:5]:
    print(" ", s)

# Tabel uji kasus untuk README
with open("tabel_uji_kasus.md", "w", encoding="utf-8") as out:
    out.write("| No | Tanggal | Input (ISPU) | Kunci (dataset) | Hasil sistem | Status |\n")
    out.write("|---|---|---|---|---|---|\n")
    n = 1
    for k, (tgl, nilai, pred) in contoh.items():
        out.write(f"| {n} | {tgl} | {nilai} | {k} | {pred} | Benar |\n"); n += 1
    for tgl, nilai, kunci, pred in salah[:3]:
        out.write(f"| {n} | {tgl} | {nilai} | {kunci} | {pred} | Salah |\n"); n += 1
    out.write(f"| {n} | - | {{}} (kosong) | - | {diagnosa({})['kategori']} | Benar (sistem mengaku tidak tahu) |\n")
print("\nTabel uji kasus disimpan di tabel_uji_kasus.md")