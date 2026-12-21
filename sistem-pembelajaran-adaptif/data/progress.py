
import json
import os
from datetime import datetime

# Lokasi folder data berdasarkan lokasi file ini
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(BASE_DIR, "progress.json")


def _load_all():
    os.makedirs(BASE_DIR, exist_ok=True)

    if not os.path.exists(FILE):
        return {}

    with open(FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}


def _save_all(data):
    os.makedirs(BASE_DIR, exist_ok=True)

    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def simpan_progress(username, state):
    data = _load_all()

    data[username] = {
        "halaman": state.get("halaman", "Beranda"),
        "nilai_pretest": state.get("nilai_pretest", 0),
        "nilai_kuis": state.get("nilai_kuis", 0),
        "persen_materi": state.get("persen_materi", 0),
        "percobaan_kuis": state.get("percobaan_kuis", 0),
        "materi_selesai": list(state.get("materi_selesai", set())),
        "riwayat": state.get("riwayat", []),
    }

    _save_all(data)


def muat_progress(username):
    data = _load_all()

    if username not in data:
        return None

    p = data[username]

    return {
        "halaman": p.get("halaman", "Beranda"),
        "nilai_pretest": p.get("nilai_pretest", 0),
        "nilai_kuis": p.get("nilai_kuis", 0),
        "persen_materi": p.get("persen_materi", 0),
        "percobaan_kuis": p.get("percobaan_kuis", 0),
        "materi_selesai": set(p.get("materi_selesai", [])),
        "riwayat": p.get("riwayat", []),
    }


def tambah_riwayat(username, nilai_pretest, nilai_kuis, persen_materi, percobaan):
    data = _load_all()

    if username not in data:
        data[username] = {}

    riwayat = data[username].get("riwayat", [])

    riwayat.append({
        "waktu": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "nilai_pretest": nilai_pretest,
        "nilai_kuis": nilai_kuis,
        "persen_materi": persen_materi,
        "percobaan": percobaan,
    })

    data[username]["riwayat"] = riwayat

    _save_all(data)
