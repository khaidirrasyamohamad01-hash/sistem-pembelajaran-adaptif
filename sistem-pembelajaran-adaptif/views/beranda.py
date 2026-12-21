import streamlit as st


def _ikon(path_d, warna="#1e3a8a", ukuran=22):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{ukuran}" height="{ukuran}" '
        f'viewBox="0 0 24 24" fill="none" stroke="{warna}" stroke-width="1.8" '
        f'stroke-linecap="round" stroke-linejoin="round"><path d="{path_d}"/></svg>'
    )


def tampilkan():
    IKON_BUKU = "M4 19.5A2.5 2.5 0 0 1 6.5 17H20 M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"
    IKON_PRETEST = "M9 11l3 3L22 4 M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"
    IKON_EDIT = "M12 20h9 M16.5 3.5a2.121 2.121 0 0 1 3 3L7 19l-4 1 1-4L16.5 3.5z"
    IKON_AI = "M12 2a2 2 0 0 1 2 2c0 .74-.4 1.39-1 1.73V7h1a7 7 0 0 1 7 7h1a1 1 0 0 1 1 1v3a1 1 0 0 1-1 1h-1v1a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-1H2a1 1 0 0 1-1-1v-3a1 1 0 0 1 1-1h1a7 7 0 0 1 7-7h1V5.73c-.6-.34-1-.99-1-1.73a2 2 0 0 1 2-2z M8 14h.01 M16 14h.01 M9 17h6"
    IKON_TARGET = "M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20z M12 18a6 6 0 1 0 0-12 6 6 0 0 0 0 12z M12 14a2 2 0 1 0 0-4 2 2 0 0 0 0 4z"
    IKON_ULANG = "M17 1l4 4-4 4 M3 11V9a4 4 0 0 1 4-4h14 M7 23l-4-4 4-4 M21 13v2a4 4 0 0 1-4 4H3"
    IKON_CEK = "M20 6L9 17l-5-5"
    IKON_JAM = "M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20z M12 6v6l4 2"

    # ===== HEADER — hierarki tegas =====
    header_html = (
        '<div style="padding: 40px 0 32px 0; text-align:center; border-bottom:1px solid #e2e8f0; margin-bottom:32px;">'
        '<p style="color:#2563eb; font-size:12px; font-weight:700; letter-spacing:1.5px; '
        'text-transform:uppercase; margin:0 0 14px 0;">Media Pembelajaran</p>'
        '<div style="display:flex; justify-content:center; margin-bottom:14px;">'
        + _ikon(IKON_BUKU, "#2563eb", 40) +
        '</div>'
        '<h1 style="color:#0f172a; margin:0; font-size:2.8rem; font-weight:800; letter-spacing:-1px; line-height:1.15;">'
        'Pembelajaran Adaptif</h1>'
        '<p style="color:#475569; margin-top:14px; font-size:1.1rem; font-weight:400;">'
        'Pengelolaan Memori dalam Sistem Operasi</p>'
        '</div>'
    )
    st.markdown(header_html, unsafe_allow_html=True)

    # ===== TENTANG =====
    tentang_html = (
        '<div style="background:#f8fafc; border-radius:12px; padding:20px 24px; '
        'border-left:4px solid #2563eb; margin-bottom:32px;">'
        '<p style="color:#334155; line-height:1.8; margin:0; font-size:0.95rem;">'
        'Media pembelajaran <b>adaptif</b> untuk siswa SMK TKJ pada materi '
        '<b>Pengelolaan Memori dalam Sistem Operasi</b>. Kerjakan pretest, pelajari '
        '6 topik materi, lalu ikuti kuis. Hasilnya diproses model <b>Decision Tree</b> '
        'untuk memprediksi kemampuanmu dan memberi rekomendasi belajar.</p>'
        '</div>'
    )
    st.markdown(tentang_html, unsafe_allow_html=True)

    # ===== STATUS =====
    st.markdown(
        "<p style='color:#0f172a; font-size:1.3rem; font-weight:700; margin:0 0 4px 0;'>"
        "Ringkasan Belajarmu</p>"
        "<p style='color:#94a3b8; font-size:0.85rem; margin:0 0 16px 0;'>"
        "Progres kamu saat ini</p>",
        unsafe_allow_html=True,
    )

    def kartu_status(ikon_path, label, nilai, warna):
        html = (
            f'<div style="background:#ffffff; border-radius:12px; padding:18px 16px; '
            f'border:1px solid #e2e8f0; text-align:center;">'
            f'<div style="display:flex; justify-content:center;">{_ikon(ikon_path, warna, 20)}</div>'
            f'<div style="color:#94a3b8; font-size:11px; margin-top:10px; '
            f'text-transform:uppercase; letter-spacing:0.5px;">{label}</div>'
            f'<div style="color:#0f172a; font-size:24px; font-weight:800; margin-top:4px;">{nilai}</div>'
            f'</div>'
        )
        st.markdown(html, unsafe_allow_html=True)

    s1, s2, s3, s4 = st.columns(4)
    with s1:
        kartu_status(IKON_PRETEST, "Nilai Pretest", st.session_state.nilai_pretest, "#3b82f6")
    with s2:
        kartu_status(IKON_BUKU, "Materi Selesai", f"{st.session_state.persen_materi}%", "#10b981")
    with s3:
        kartu_status(IKON_TARGET, "Nilai Kuis", st.session_state.nilai_kuis, "#f59e0b")
    with s4:
        kartu_status(IKON_ULANG, "Percobaan Kuis", st.session_state.percobaan_kuis, "#8b5cf6")

    st.markdown("<br>", unsafe_allow_html=True)

    # ===== NAVIGASI =====
    st.markdown(
        "<p style='color:#0f172a; font-size:1.3rem; font-weight:700; margin:0 0 4px 0;'>"
        "Mulai Belajar</p>"
        "<p style='color:#94a3b8; font-size:0.85rem; margin:0 0 16px 0;'>"
        "Pilih menu untuk memulai</p>",
        unsafe_allow_html=True,
    )

    def kartu_navigasi(ikon_path, judul, deskripsi, tombol_label, halaman_tujuan, key, selesai=False):
        ikon_badge = _ikon(IKON_CEK if selesai else IKON_JAM, "#10b981" if selesai else "#cbd5e1", 14)
        html = (
            '<div style="text-align:center; padding: 8px 0;">'
            f'<div style="display:flex; justify-content:center;">{_ikon(ikon_path, "#2563eb", 30)}</div>'
            f'<h4 style="color:#0f172a; margin: 12px 0 4px; font-size:1rem; font-weight:700; '
            f'display:flex; justify-content:center; align-items:center; gap:5px;">'
            f'{judul} {ikon_badge}</h4>'
            f'<p style="color:#94a3b8; font-size: 12px; margin: 0;">{deskripsi}</p>'
            '</div>'
        )
        with st.container(border=True):
            st.markdown(html, unsafe_allow_html=True)
            if st.button(tombol_label, key=key, use_container_width=True):
                st.session_state.halaman = halaman_tujuan
                st.rerun()

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        kartu_navigasi(IKON_PRETEST, "Pretest", "10 soal awal", "Buka Pretest", "Pretest", "btn_pretest", selesai=st.session_state.nilai_pretest > 0)
    with col2:
        kartu_navigasi(IKON_BUKU, "Materi", "6 topik", "Buka Materi", "Materi", "btn_materi", selesai=st.session_state.persen_materi == 100)
    with col3:
        kartu_navigasi(IKON_EDIT, "Kuis", "10 soal", "Buka Kuis", "Kuis", "btn_kuis", selesai=st.session_state.nilai_kuis > 0)
    with col4:
        kartu_navigasi(IKON_AI, "Prediksi", "Kemampuan & rekomendasi", "Buka Prediksi", "Prediksi", "btn_prediksi", selesai=st.session_state.nilai_kuis > 0)

    st.markdown("<br>", unsafe_allow_html=True)

    # ===== ALUR =====
    st.markdown(
        "<p style='color:#0f172a; font-size:1.3rem; font-weight:700; margin:0 0 4px 0;'>"
        "Alur Belajar</p>"
        "<p style='color:#94a3b8; font-size:0.85rem; margin:0 0 16px 0;'>"
        "Empat langkah belajar yang terarah</p>",
        unsafe_allow_html=True,
    )

    def langkah(ikon_path, judul, ket):
        return (
            '<div style="text-align:center; flex:1;">'
            f'<div style="display:flex; justify-content:center;">{_ikon(ikon_path, "#64748b", 22)}</div>'
            f'<div style="color:#0f172a; font-weight:600; margin-top:10px; font-size:0.9rem;">{judul}</div>'
            f'<div style="color:#94a3b8; font-size:11px; margin-top:2px;">{ket}</div>'
            '</div>'
        )

    alur_html = (
        '<div style="background:#ffffff; border-radius:12px; padding:24px; '
        'border:1px solid #e2e8f0; display:flex; justify-content:space-between; align-items:center;">'
        + langkah(IKON_PRETEST, "1. Pretest", "10 soal") +
        '<div style="color:#cbd5e1; font-size:20px;">&#8594;</div>'
        + langkah(IKON_BUKU, "2. Materi", "6 topik") +
        '<div style="color:#cbd5e1; font-size:20px;">&#8594;</div>'
        + langkah(IKON_EDIT, "3. Kuis", "10 soal") +
        '<div style="color:#cbd5e1; font-size:20px;">&#8594;</div>'
        + langkah(IKON_AI, "4. Prediksi", "Rekomendasi") +
        '</div>'
    )
    st.markdown(alur_html, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ===== TOMBOL =====
    if st.button("Mulai Belajar Sekarang", use_container_width=True):
        if st.session_state.nilai_pretest == 0:
            st.session_state.halaman = "Pretest"
        elif st.session_state.nilai_kuis == 0:
            st.session_state.halaman = "Materi"
        else:
            st.session_state.halaman = "Prediksi"
        st.rerun()