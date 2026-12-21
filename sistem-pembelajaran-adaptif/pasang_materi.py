"""Jalankan di folder utama proyek: python pasang_materi.py
Memindahkan diagram SVG lama ke materi baru. File asli dicadangkan di materi_lama/."""
import re, shutil
from pathlib import Path

lama, baru, cadangan = Path("materi"), Path("materi_baru"), Path("materi_lama")
if not cadangan.exists():
    shutil.copytree(lama, cadangan)

hasil = {}
for f in sorted(baru.glob("*.md")):
    teks = f.read_text(encoding="utf-8")
    asli = cadangan / f.name
    svg = re.findall(r"<svg.*?</svg>", asli.read_text(encoding="utf-8"), re.S) if asli.exists() else []
    butuh = len(re.findall(r"\[\[SVG\d+\]\]", teks))
    if butuh != len(svg):
        raise SystemExit(f"{f.name}: butuh {butuh} diagram, ditemukan {len(svg)}. Tidak ada file yang diubah.")
    for i, s in enumerate(svg, 1):
        teks = teks.replace(f"[[SVG{i}]]", s)
    hasil[f.name] = teks

for nama, teks in hasil.items():
    (lama / nama).write_text(teks, encoding="utf-8")
print(f"Selesai: {len(hasil)} materi diperbarui. Cadangan ada di materi_lama/.")
