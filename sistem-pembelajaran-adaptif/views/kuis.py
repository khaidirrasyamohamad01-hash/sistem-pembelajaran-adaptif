import streamlit as st
import sys


def _ikon(path_d, warna="#2563eb", ukuran=20):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{ukuran}" height="{ukuran}" '
        f'viewBox="0 0 24 24" fill="none" stroke="{warna}" stroke-width="1.8" '
        f'stroke-linecap="round" stroke-linejoin="round"><path d="{path_d}"/></svg>'
    )


def tampilkan(model):
    st.markdown("""
    <style>
    .kuis-header {
        background: linear-gradient(135deg, #1e3a8a 0%, #2563eb 100%);
        border-radius: 18px;
        padding: 32px 36px;
        color: #ffffff;
        margin-bottom: 20px;
        box-shadow: 0 10px 28px rgba(30, 58, 138, 0.20);
    }
    .kuis-header h1 {
        color: #ffffff !important;
        margin: 0;
        font-size: 2rem;
        font-weight: 800;
    }
    .kuis-header p {
        color: #dbeafe;
        margin: 8px 0 0 0;
        font-size: 0.95rem;
    }
    .kuis-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-left: 5px solid #2563eb;
        border-radius: 14px;
        padding: 20px 22px 10px 22px;
        margin-bottom: 6px;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
    }
    .kuis-badge {
        display: inline-block;
        background: #eff6ff;
        color: #2563eb;
        font-size: 12px;
        font-weight: 700;
        padding: 4px 12px;
        border-radius: 999px;
        margin-bottom: 10px;
    }
    .kuis-question {
        color: #0f172a;
        font-size: 1.05rem;
        font-weight: 600;
        line-height: 1.55;
        margin: 0 0 12px 0;
    }
    </style>
    """, unsafe_allow_html=True)

    # ===== HEADER =====
    st.markdown(
        '<div class="kuis-header">'
        '<h1>Kuis Manajemen Memori</h1>'
        '<p>Jawab 10 soal pilihan ganda berikut. Pastikan semua soal dijawab sebelum menekan Selesai Kuis.</p>'
        '</div>',
        unsafe_allow_html=True,
    )

    sys.path.append("data")
    from data.bank_soal import SOAL_KUIS

    # ===== STATE JAWABAN =====
    if "jawaban_kuis" not in st.session_state:
        st.session_state.jawaban_kuis = {}

    total = len(SOAL_KUIS)

    # ===== PROGRESS =====
    dijawab = sum(1 for v in st.session_state.jawaban_kuis.values() if v is not None)
    st.progress(dijawab / total if total else 0)
    st.caption(f"Terjawab: **{dijawab}/{total}** soal")

    st.markdown("<br>", unsafe_allow_html=True)

    # ===== SOAL =====
    for i, soal in enumerate(SOAL_KUIS):
        st.markdown(
            f'<div class="kuis-card">'
            f'<div class="kuis-badge">Soal {i+1} dari {total}</div>'
            f'<div class="kuis-question">{soal["pertanyaan"]}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

        pilihan = st.radio(
            "Pilih jawaban:",
            soal["pilihan"],
            index=None,
            key=f"soal_{i}",
            label_visibility="collapsed",
        )
        st.session_state.jawaban_kuis[i] = pilihan

    st.markdown("<br>", unsafe_allow_html=True)

    # ===== TOMBOL =====
    if st.button("Selesai Kuis", use_container_width=True):
        belum = [i for i in range(total) if st.session_state.jawaban_kuis.get(i) is None]
        if belum:
            st.warning(f"Masih ada {len(belum)} soal yang belum dijawab. Harap jawab semua soal.")
        else:
            benar = 0
            for i, soal in enumerate(SOAL_KUIS):
                if st.session_state.jawaban_kuis.get(i) == soal["jawaban"]:
                    benar += 1
            st.session_state.nilai_kuis = int((benar / total) * 100)
            st.session_state.percobaan_kuis += 1

            from data.progress import tambah_riwayat
            tambah_riwayat(
                st.session_state.username,
                st.session_state.nilai_pretest,
                st.session_state.nilai_kuis,
                st.session_state.persen_materi,
                st.session_state.percobaan_kuis,
            )

            st.session_state.halaman = "Hasil"
            st.rerun()
