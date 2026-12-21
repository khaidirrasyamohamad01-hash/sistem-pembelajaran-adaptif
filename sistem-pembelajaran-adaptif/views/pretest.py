import streamlit as st
import sys


def tampilkan():
    st.markdown("""
    <style>
    .pretest-header {
        background: linear-gradient(135deg, #1e3a8a 0%, #2563eb 100%);
        border-radius: 18px;
        padding: 32px 36px;
        color: #ffffff;
        margin-bottom: 20px;
        box-shadow: 0 10px 28px rgba(30, 58, 138, 0.20);
    }
    .pretest-header h1 {
        color: #ffffff !important;
        margin: 0;
        font-size: 2rem;
        font-weight: 800;
    }
    .pretest-header p {
        color: #dbeafe;
        margin: 8px 0 0 0;
        font-size: 0.95rem;
    }
    .pretest-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-left: 5px solid #2563eb;
        border-radius: 14px;
        padding: 20px 22px 10px 22px;
        margin-bottom: 6px;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
    }
    .pretest-badge {
        display: inline-block;
        background: #eff6ff;
        color: #2563eb;
        font-size: 12px;
        font-weight: 700;
        padding: 4px 12px;
        border-radius: 999px;
        margin-bottom: 10px;
    }
    .pretest-question {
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
        '<div class="pretest-header">'
        '<h1>Pretest Manajemen Memori</h1>'
        '<p>Jawab 10 soal berikut sebelum mempelajari materi. Jawab semua soal sebelum menekan Selesai Pretest.</p>'
        '</div>',
        unsafe_allow_html=True,
    )

    sys.path.append("data")
    from data.bank_soal import SOAL_PRETEST

    # ===== STATE JAWABAN =====
    if "jawaban_pretest" not in st.session_state:
        st.session_state.jawaban_pretest = {}

    total = len(SOAL_PRETEST)

    # ===== PROGRESS =====
    dijawab = sum(1 for v in st.session_state.jawaban_pretest.values() if v is not None)
    st.progress(dijawab / total if total else 0)
    st.caption(f"Terjawab: **{dijawab}/{total}** soal")

    st.markdown("<br>", unsafe_allow_html=True)

    # ===== SOAL =====
    for i, soal in enumerate(SOAL_PRETEST):
        st.markdown(
            f'<div class="pretest-card">'
            f'<div class="pretest-badge">Soal {i+1} dari {total}</div>'
            f'<div class="pretest-question">{soal["pertanyaan"]}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

        pilihan = st.radio(
            "Pilih jawaban:",
            soal["pilihan"],
            index=None,
            key=f"pretest_{i}",
            label_visibility="collapsed",
        )
        st.session_state.jawaban_pretest[i] = pilihan

    st.markdown("<br>", unsafe_allow_html=True)

    # ===== TOMBOL =====
    if st.button("Selesai Pretest", use_container_width=True):
        belum = [i for i in range(total) if st.session_state.jawaban_pretest.get(i) is None]
        if belum:
            st.warning(f"Masih ada {len(belum)} soal yang belum dijawab. Harap jawab semua soal.")
        else:
            benar = 0
            for i, soal in enumerate(SOAL_PRETEST):
                if st.session_state.jawaban_pretest.get(i) == soal["jawaban"]:
                    benar += 1
            st.session_state.nilai_pretest = int((benar / total) * 100)
            st.session_state.halaman = "Materi"
            st.rerun()
