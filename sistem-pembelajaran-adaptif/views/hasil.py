import streamlit as st


def _ikon(path_d, warna="#1e3a8a", ukuran=22):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{ukuran}" height="{ukuran}" '
        f'viewBox="0 0 24 24" fill="none" stroke="{warna}" stroke-width="1.8" '
        f'stroke-linecap="round" stroke-linejoin="round"><path d="{path_d}"/></svg>'
    )


def tampilkan():
    IKON_PRETEST = "M9 11l3 3L22 4 M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"
    IKON_BUKU = "M4 19.5A2.5 2.5 0 0 1 6.5 17H20 M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"
    IKON_TARGET = "M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20z M12 18a6 6 0 1 0 0-12 6 6 0 0 0 0 12z M12 14a2 2 0 1 0 0-4 2 2 0 0 0 0 4z"
    IKON_ULANG = "M17 1l4 4-4 4 M3 11V9a4 4 0 0 1 4-4h14 M7 23l-4-4 4-4 M21 13v2a4 4 0 0 1-4 4H3"

    st.markdown(
        "<p style='color:#2563eb; font-size:12px; font-weight:700; letter-spacing:1.5px; "
        "text-transform:uppercase; margin:0 0 6px 0;'>Ringkasan</p>"
        "<h1 style='color:#0f172a; font-size:2.2rem; font-weight:800; margin:0;'>"
        "Hasil Belajar</h1>"
        "<p style='color:#94a3b8; font-size:0.9rem; margin-top:6px;'>"
        "Ringkasan hasil pretest, materi, dan kuis kamu</p>",
        unsafe_allow_html=True,
    )
    st.markdown("<br>", unsafe_allow_html=True)

    def kartu_metrik(ikon_path, label, nilai, warna):
        html = (
            f'<div style="background:#ffffff; border-radius:12px; padding:18px; '
            f'border:1px solid #e2e8f0; text-align:center;">'
            f'<div style="display:flex; justify-content:center;">{_ikon(ikon_path, warna, 22)}</div>'
            f'<div style="color:#94a3b8; font-size:11px; margin-top:10px; '
            f'text-transform:uppercase; letter-spacing:0.5px;">{label}</div>'
            f'<div style="color:#0f172a; font-size:24px; font-weight:800; margin-top:4px;">{nilai}</div>'
            f'</div>'
        )
        st.markdown(html, unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        kartu_metrik(IKON_PRETEST, "Nilai Pretest", st.session_state.nilai_pretest, "#3b82f6")
    with col2:
        kartu_metrik(IKON_BUKU, "Materi Selesai", f"{st.session_state.persen_materi}%", "#10b981")
    with col3:
        kartu_metrik(IKON_TARGET, "Nilai Kuis", st.session_state.nilai_kuis, "#f59e0b")
    with col4:
        kartu_metrik(IKON_ULANG, "Percobaan Kuis", st.session_state.percobaan_kuis, "#8b5cf6")

    st.markdown("<br>", unsafe_allow_html=True)

    # ===== GRAFIK PERKEMBANGAN =====
    if st.session_state.percobaan_kuis > 0:
        nilai_pre = st.session_state.nilai_pretest
        nilai_kuis = st.session_state.nilai_kuis
        selisih = nilai_kuis - nilai_pre
        arah = "naik" if selisih > 0 else ("turun" if selisih < 0 else "sama")
        warna_sel = "#10b981" if selisih > 0 else ("#dc2626" if selisih < 0 else "#64748b")
        simbol = "▲" if selisih > 0 else ("▼" if selisih < 0 else "■")

        st.markdown(
            "<p style='color:#0f172a; font-size:1.05rem; font-weight:700; margin:0 0 12px 0;'>"
            "Perkembangan Nilai</p>",
            unsafe_allow_html=True,
        )

        # Koordinat SVG (viewBox 0 0 600 220)
        x1, x2 = 120, 480
        y_pre = 180 - (nilai_pre / 100) * 140
        y_kuis = 180 - (nilai_kuis / 100) * 140

        # Garis bantu horizontal (0, 25, 50, 75, 100)
        garis_bantu = ""
        for n in [0, 25, 50, 75, 100]:
            yy = 180 - (n / 100) * 140
            garis_bantu += (
                f'<line x1="80" y1="{yy}" x2="540" y2="{yy}" stroke="#e2e8f0" stroke-width="1" stroke-dasharray="4,4"/>'
                f'<text x="70" y="{yy + 4}" text-anchor="end" font-size="11" fill="#94a3b8">{n}</text>'
            )

        svg = (
            f'<svg viewBox="0 0 600 220" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto;">'
            # garis bantu
            + garis_bantu +
            # sumbu
            '<line x1="80" y1="40" x2="80" y2="180" stroke="#cbd5e1" stroke-width="1.5"/>'
            '<line x1="80" y1="180" x2="540" y2="180" stroke="#cbd5e1" stroke-width="1.5"/>'
            # garis pretest -> kuis
            f'<line x1="{x1}" y1="{y_pre}" x2="{x2}" y2="{y_kuis}" stroke="{warna_sel}" stroke-width="3" stroke-linecap="round"/>'
            # area di bawah garis (opsional, tipis)
            f'<polygon points="{x1},{y_pre} {x2},{y_kuis} {x2},180 {x1},180" fill="{warna_sel}" opacity="0.08"/>'
            # titik pretest
            f'<circle cx="{x1}" cy="{y_pre}" r="7" fill="#3b82f6" stroke="#ffffff" stroke-width="2"/>'
            f'<text x="{x1}" y="{y_pre - 14}" text-anchor="middle" font-size="13" font-weight="700" fill="#3b82f6">{nilai_pre}</text>'
            # titik kuis
            f'<circle cx="{x2}" cy="{y_kuis}" r="7" fill="#f59e0b" stroke="#ffffff" stroke-width="2"/>'
            f'<text x="{x2}" y="{y_kuis - 14}" text-anchor="middle" font-size="13" font-weight="700" fill="#f59e0b">{nilai_kuis}</text>'
            # label x
            f'<text x="{x1}" y="200" text-anchor="middle" font-size="12" fill="#64748b">Pretest</text>'
            f'<text x="{x2}" y="200" text-anchor="middle" font-size="12" fill="#64748b">Kuis</text>'
            # label selisih di tengah
            f'<text x="{(x1 + x2) / 2}" y="{(y_pre + y_kuis) / 2 - 10}" text-anchor="middle" font-size="13" font-weight="700" fill="{warna_sel}">{simbol} {abs(selisih)} poin</text>'
            '</svg>'
        )
        st.markdown(svg, unsafe_allow_html=True)

        # keterangan singkat
        ket_html = (
            f'<div style="text-align:center; margin-top:8px; color:#64748b; font-size:0.9rem;">'
            f'Nilai kuis <b style="color:{warna_sel};">{arah}</b> {abs(selisih)} poin dari pretest'
            f'</div>'
        )
        st.markdown(ket_html, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

    # ===== RIWAYAT KUIS =====
    riwayat = st.session_state.get("riwayat", [])
    if riwayat:
        st.markdown(
            "<p style='color:#0f172a; font-size:1.05rem; font-weight:700; margin:0 0 12px 0;'>"
            "Riwayat Kuis</p>",
            unsafe_allow_html=True,
        )

        rows = ""
        for idx, r in enumerate(riwayat, 1):
            rows += (
                f'<tr>'
                f'<td style="padding:10px 12px; border-bottom:1px solid #e2e8f0; color:#64748b;">{idx}</td>'
                f'<td style="padding:10px 12px; border-bottom:1px solid #e2e8f0; color:#64748b;">{r.get("waktu", "-")}</td>'
                f'<td style="padding:10px 12px; border-bottom:1px solid #e2e8f0; color:#0f172a; font-weight:600;">{r.get("nilai_pretest", 0)}</td>'
                f'<td style="padding:10px 12px; border-bottom:1px solid #e2e8f0; color:#0f172a; font-weight:600;">{r.get("nilai_kuis", 0)}</td>'
                f'<td style="padding:10px 12px; border-bottom:1px solid #e2e8f0; color:#64748b;">{r.get("persen_materi", 0)}%</td>'
                f'</tr>'
            )

        tabel_html = (
            '<div style="background:#ffffff; border-radius:12px; border:1px solid #e2e8f0; overflow:hidden;">'
            '<table style="width:100%; border-collapse:collapse;">'
            '<thead>'
            '<tr style="background:#f8fafc;">'
            '<th style="padding:10px 12px; text-align:left; color:#94a3b8; font-size:11px; text-transform:uppercase;">No</th>'
            '<th style="padding:10px 12px; text-align:left; color:#94a3b8; font-size:11px; text-transform:uppercase;">Waktu</th>'
            '<th style="padding:10px 12px; text-align:left; color:#94a3b8; font-size:11px; text-transform:uppercase;">Pretest</th>'
            '<th style="padding:10px 12px; text-align:left; color:#94a3b8; font-size:11px; text-transform:uppercase;">Kuis</th>'
            '<th style="padding:10px 12px; text-align:left; color:#94a3b8; font-size:11px; text-transform:uppercase;">Materi</th>'
            '</tr>'
            '</thead>'
            '<tbody>'
            + rows +
            '</tbody>'
            '</table>'
            '</div>'
        )
        st.markdown(tabel_html, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

    # ===== TOMBOL =====
    if st.session_state.nilai_kuis > 0:
        if st.button("Lihat Prediksi", use_container_width=True):
            st.session_state.halaman = "Prediksi"
            st.rerun()
    else:
        st.warning("Selesaikan kuis terlebih dahulu untuk melihat prediksi.")

    if st.session_state.nilai_kuis > 0:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Ulangi Kuis", use_container_width=True):
            st.session_state.halaman = "Kuis"
            st.rerun()