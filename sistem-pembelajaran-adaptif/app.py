
import streamlit as st
import joblib
import os

st.set_page_config(
    page_title="Pembelajaran Adaptif",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ===== LOKASI MODEL =====
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model", "model.pkl")


def _ikon(path_d, warna="#ffffff", ukuran=16, stroke=1.8):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{ukuran}" height="{ukuran}" '
        f'viewBox="0 0 24 24" fill="none" stroke="{warna}" stroke-width="{stroke}" '
        f'stroke-linecap="round" stroke-linejoin="round"><path d="{path_d}"/></svg>'
    )


st.markdown("""
<style>
.stApp { background: #f1f5f9; }
.block-container { padding-top: 2rem; padding-bottom: 2rem; max-width: 1100px; }
h1, h2, h3 { color: #0f172a; font-weight: 800; letter-spacing: -0.3px; }

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%);
    border-right: 1px solid #1e293b;
    min-width: 240px !important;
    max-width: 240px !important;
}
section[data-testid="stSidebar"] > div { padding-top: 1.2rem; }
section[data-testid="stSidebar"] * { color: #e2e8f0 !important; }
section[data-testid="stSidebar"] .stButton > button {
    background: transparent; color: #cbd5e1; border: none; border-radius: 8px;
    padding: 8px 12px; text-align: left; font-weight: 500; font-size: 0.88rem;
    width: 100%; box-shadow: none; transition: all 0.15s ease;
}
section[data-testid="stSidebar"] .stButton > button:hover {
    background: rgba(59, 130, 246, 0.15); color: #ffffff;
}
.stButton > button {
    background: #2563eb; color: #ffffff; border: none; border-radius: 8px;
    padding: 8px 18px; font-weight: 600; font-size: 0.9rem; transition: all 0.2s ease;
}
.stButton > button:hover { background: #1d4ed8; }
.stTextInput > div > div > input {
    border-radius: 8px; border: 1.5px solid #cbd5e1; padding: 8px 12px; background: #ffffff;
}
.stTextInput > div > div > input:focus {
    border-color: #2563eb; box-shadow: 0 0 0 2px rgba(37, 99, 235, 0.15);
}
.stAlert { border-radius: 10px; border: 1px solid #cbd5e1; }
div[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 12px; border: 1px solid #e2e8f0; background: #ffffff;
    box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
}
.stSelectbox > div > div { border-radius: 8px; border: 1.5px solid #cbd5e1; background: #ffffff; }
section[data-testid="stSidebar"] hr { border-color: #334155; }
</style>
""", unsafe_allow_html=True)


# ===== LOGIN =====

if "login" not in st.session_state:
    st.session_state.login = False

if "username" not in st.session_state:
    st.session_state.username = ""

if not st.session_state.login:
    from data.auth import cek_login, register

    st.markdown("<br>", unsafe_allow_html=True)

    col_kiri, col_kanan = st.columns([1.1, 1])

    # ===== KIRI: FORM LOGIN / REGISTER =====
    with col_kiri:
        with st.container(border=True):
            st.markdown(
                "<p style='color:#2563eb; font-size:11px; font-weight:700; letter-spacing:1.5px; "
                "text-transform:uppercase; margin:0 0 6px 0;'>Masuk</p>"
                "<h1 style='color:#0f172a; font-size:1.5rem; font-weight:800; margin:0 0 4px 0;'>"
                "Pembelajaran Adaptif</h1>"
                "<p style='color:#64748b; font-size:0.85rem; margin:0 0 16px 0;'>"
                "Silakan login atau daftar akun baru</p>",
                unsafe_allow_html=True,
            )

            tab_login, tab_register = st.tabs(["Login", "Register"])

            with tab_login:
                username = st.text_input("Username", key="login_user")
                password = st.text_input("Password", type="password", key="login_pass")

                if st.button("Masuk", use_container_width=True, key="btn_login"):
                    if cek_login(username, password):
                        st.session_state.login = True
                        st.session_state.username = username
                        st.rerun()
                    else:
                        st.error("Username atau password salah")

            with tab_register:
                new_user = st.text_input("Username baru", key="reg_user")
                new_pass = st.text_input("Password baru", type="password", key="reg_pass")

                if st.button("Daftar", use_container_width=True, key="btn_register"):
                    if not new_user or not new_pass:
                        st.warning("Username dan password wajib diisi")
                    else:
                        ok, pesan = register(new_user, new_pass)
                        if ok:
                            st.success(pesan + " — silakan login di tab Login")
                        else:
                            st.error(pesan)

    # ===== KANAN: PENJELASAN + LOGO =====
    with col_kanan:
        info_html = (
            '<div style="background: linear-gradient(135deg, #1e3a8a 0%, #2563eb 100%); '
            'border-radius: 16px; padding: 36px 32px; color: #ffffff; '
            'box-shadow: 0 10px 30px rgba(30, 58, 138, 0.25);">'
            '<div style="display:flex; align-items:center; gap:12px; margin-bottom:16px;">'
            '<svg xmlns="http://www.w3.org/2000/svg" width="34" height="34" '
            'viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="1.8" '
            'stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20 M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>'
            '</svg>'
            '<div>'
            '<div style="font-size:0.75rem; letter-spacing:1.5px; text-transform:uppercase; '
            'color:#bfdbfe;">Media Pembelajaran</div>'
            '<div style="font-size:1.3rem; font-weight:800; line-height:1.2;">Adaptif</div>'
            '</div>'
            '</div>'
            '<p style="color:#dbeafe; line-height:1.75; font-size:0.92rem; margin:0 0 14px 0;">'
            'Web pembelajaran adaptif untuk siswa SMK TKJ pada materi '
            '<b>Pengelolaan Memori dalam Sistem Operasi</b>.</p>'
            '<p style="color:#dbeafe; line-height:1.75; font-size:0.92rem; margin:0;">'
            'Kerjakan pretest, pelajari materi, ikuti kuis, lalu dapatkan '
            '<b>prediksi kemampuan</b> dan <b>rekomendasi belajar</b> dari model Decision Tree.</p>'
            '</div>'
        )

        st.markdown(info_html, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        fitur_html = (
            '<div style="background:#ffffff; border-radius:12px; padding:18px 20px; '
            'border:1px solid #e2e8f0;">'
            '<div style="color:#0f172a; font-weight:700; font-size:0.9rem; margin-bottom:10px;">'
            'Yang bisa dilakukan:</div>'
            '<ul style="margin:0; padding-left:18px; color:#475569; font-size:0.85rem; line-height:1.9;">'
            '<li>Pretest 10 soal</li>'
            '<li>Materi 6 topik Pengelolaan Memori</li>'
            '<li>Kuis 10 soal pilihan ganda</li>'
            '<li>Prediksi tingkat kemampuan</li>'
            '<li>Rekomendasi materi & latihan</li>'
            '</ul>'
            '</div>'
        )

        st.markdown(fitur_html, unsafe_allow_html=True)

    st.stop()


# ===== MEMUAT MODEL DECISION TREE =====

try:
    if not os.path.exists(MODEL_PATH):
        st.error(f"File model tidak ditemukan: {MODEL_PATH}")
        st.stop()

    model = joblib.load(MODEL_PATH)

except Exception as e:
    st.error(f"Gagal memuat model: {e}")
    st.stop()


# ===== PROGRESS PENGGUNA =====

from data.progress import muat_progress, simpan_progress

if "halaman" not in st.session_state:
    st.session_state.halaman = "Beranda"

if "nilai_pretest" not in st.session_state:
    st.session_state.nilai_pretest = 0

if "nilai_kuis" not in st.session_state:
    st.session_state.nilai_kuis = 0

if "persen_materi" not in st.session_state:
    st.session_state.persen_materi = 0

if "percobaan_kuis" not in st.session_state:
    st.session_state.percobaan_kuis = 0

if "materi_selesai" not in st.session_state:
    st.session_state.materi_selesai = set()

if "riwayat" not in st.session_state:
    st.session_state.riwayat = []

if "progress_loaded" not in st.session_state:
    st.session_state.progress_loaded = False

if not st.session_state.progress_loaded:
    p = muat_progress(st.session_state.username)

    if p:
        st.session_state.halaman = p["halaman"]
        st.session_state.nilai_pretest = p["nilai_pretest"]
        st.session_state.nilai_kuis = p["nilai_kuis"]
        st.session_state.persen_materi = p["persen_materi"]
        st.session_state.percobaan_kuis = p["percobaan_kuis"]
        st.session_state.materi_selesai = p["materi_selesai"]
        st.session_state.riwayat = p.get("riwayat", [])

    st.session_state.progress_loaded = True


# ===== MENU =====

HALAMAN = [
    "Beranda",
    "Pretest",
    "Materi",
    "Kuis",
    "Hasil",
    "Prediksi",
    "Lanjutan"
]

IKON_MENU = {
    "Beranda": "M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6",
    "Pretest": "M9 11l3 3L22 4 M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11",
    "Materi": "M4 19.5A2.5 2.5 0 0 1 6.5 17H20 M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z",
    "Kuis": "M12 20h9 M16.5 3.5a2.121 2.121 0 0 1 3 3L7 19l-4 1 1-4L16.5 3.5z",
    "Hasil": "M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20z M12 18a6 6 0 1 0 0-12 6 6 0 0 0 0 12z M12 14a2 2 0 1 0 0-4 2 2 0 0 0 0 4z",
    "Prediksi": "M12 2a2 2 0 0 1 2 2c0 .74-.4 1.39-1 1.73V7h1a7 7 0 0 1 7 7h1a1 1 0 0 1 1 1v3a1 1 0 0 1-1 1h-1v1a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-1H2a1 1 0 0 1-1-1v-3a1 1 0 0 1 1-1h1a7 7 0 0 1 7-7h1V5.73c-.6-.34-1-.99-1-1.73a2 2 0 0 1 2-2z M8 14h.01 M16 14h.01 M9 17h6",
    "Lanjutan": "M12 19l7-7 3 3-7 7-3-3z M18 13l-1.5-7.5L2 2l3.5 14.5L13 18l5-5z M2 2l7.586 7.586",
}


# ===== SIDEBAR =====

with st.sidebar:
    st.markdown(
        "<div style='display:flex; align-items:center; gap:10px; padding:4px 4px 16px 4px; "
        "border-bottom:1px solid #334155; margin-bottom:16px;'>"
        "<svg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24' "
        "fill='none' stroke='#3b82f6' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'>"
        "<path d='M4 19.5A2.5 2.5 0 0 1 6.5 17H20 M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z'/></svg>"
        "<div>"
        "<div style='color:#ffffff; font-size:0.9rem; font-weight:700; line-height:1.1;'>Pembelajaran</div>"
        "<div style='color:#94a3b8; font-size:0.7rem;'>Adaptif</div>"
        "</div>"
        "</div>",
        unsafe_allow_html=True,
    )

    st.markdown(
        f"<div style='display:flex; align-items:center; gap:8px; padding:8px 10px; "
        f"background:#1e293b; border-radius:8px; margin-bottom:14px;'>"
        f"<svg xmlns='http://www.w3.org/2000/svg' width='15' height='15' viewBox='0 0 24 24' "
        f"fill='none' stroke='#94a3b8' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'>"
        f"<path d='M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2 M12 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8z'/></svg>"
        f"<span style='color:#e2e8f0; font-size:0.82rem; font-weight:500;'>{st.session_state.username}</span>"
        f"</div>",
        unsafe_allow_html=True,
    )

    for h in HALAMAN:
        aktif = st.session_state.halaman == h
        warna_ikon = "#60a5fa" if aktif else "#94a3b8"
        bg = "rgba(59, 130, 246, 0.18)" if aktif else "transparent"
        ikon = _ikon(IKON_MENU[h], warna_ikon, 15)

        if aktif:
            st.markdown(
                f"<div style='background:{bg}; border-radius:8px; padding:7px 10px; "
                f"display:flex; align-items:center; gap:8px; margin-bottom:2px;'>"
                f"{ikon}<span style='color:#ffffff; font-size:0.85rem; font-weight:600;'>{h}</span></div>",
                unsafe_allow_html=True,
            )
        else:
            if st.button(h, key=f"menu_{h}", use_container_width=True):
                st.session_state.halaman = h
                simpan_progress(st.session_state.username, st.session_state)
                st.rerun()

    st.divider()

    if st.button("Logout", key="btn_logout", use_container_width=True):
        simpan_progress(st.session_state.username, st.session_state)
        st.session_state.login = False
        st.session_state.username = ""
        st.session_state.halaman = "Beranda"
        st.session_state.nilai_pretest = 0
        st.session_state.nilai_kuis = 0
        st.session_state.persen_materi = 0
        st.session_state.percobaan_kuis = 0
        st.session_state.materi_selesai = set()
        st.session_state.riwayat = []
        st.session_state.progress_loaded = False
        st.rerun()


# ===== SIMPAN PROGRESS =====

simpan_progress(st.session_state.username, st.session_state)


# ===== IMPORT HALAMAN =====

from views import (
    beranda,
    pretest,
    materi,
    kuis,
    hasil,
    prediksi,
    lanjutan,
)


# ===== TAMPILKAN HALAMAN =====

if st.session_state.halaman == "Beranda":
    beranda.tampilkan()

elif st.session_state.halaman == "Pretest":
    pretest.tampilkan()

elif st.session_state.halaman == "Materi":
    materi.tampilkan()

elif st.session_state.halaman == "Kuis":
    kuis.tampilkan(model)

elif st.session_state.halaman == "Hasil":
    hasil.tampilkan()

elif st.session_state.halaman == "Prediksi":
    prediksi.tampilkan(model)

elif st.session_state.halaman == "Lanjutan":
    lanjutan.tampilkan(model)
