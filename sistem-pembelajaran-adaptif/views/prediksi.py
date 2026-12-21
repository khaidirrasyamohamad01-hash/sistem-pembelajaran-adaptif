import streamlit as st
import pandas as pd


def _ikon(path_d, warna="#1e3a8a", ukuran=22):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{ukuran}" height="{ukuran}" '
        f'viewBox="0 0 24 24" fill="none" stroke="{warna}" stroke-width="1.8" '
        f'stroke-linecap="round" stroke-linejoin="round"><path d="{path_d}"/></svg>'
    )


def tampilkan(model):
    IKON_TARGET = "M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20z M12 18a6 6 0 1 0 0-12 6 6 0 0 0 0 12z M12 14a2 2 0 1 0 0-4 2 2 0 0 0 0 4z"
    IKON_BUKU = "M4 19.5A2.5 2.5 0 0 1 6.5 17H20 M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"

    st.markdown(
        "<p style='color:#2563eb; font-size:12px; font-weight:700; letter-spacing:1.5px; "
        "text-transform:uppercase; margin:0 0 6px 0;'>Hasil Analisis</p>"
        "<h1 style='color:#0f172a; font-size:2.2rem; font-weight:800; margin:0;'>"
        "Prediksi & Rekomendasi</h1>"
        "<p style='color:#94a3b8; font-size:0.9rem; margin-top:6px;'>"
        "Berdasarkan nilai pretest, materi, dan kuis kamu</p>",
        unsafe_allow_html=True,
    )
    st.markdown("<br>", unsafe_allow_html=True)

    data_masukan = pd.DataFrame(
        [[
            st.session_state.nilai_pretest,
            st.session_state.persen_materi,
            st.session_state.percobaan_kuis,
            st.session_state.nilai_kuis,
        ]],
        columns=["nilai_pretest", "persen_materi", "percobaan_kuis", "nilai_kuis"],
    )
    prediksi = model.predict(data_masukan)[0]

    st.markdown(
        "<p style='color:#0f172a; font-size:1.05rem; font-weight:700; margin:0 0 12px 0;'>"
        "Data Kamu</p>",
        unsafe_allow_html=True,
    )

    def kartu_data(label, nilai, warna):
        html = (
            f'<div style="background:#ffffff; border-radius:12px; padding:16px; '
            f'border:1px solid #e2e8f0; text-align:center;">'
            f'<div style="color:#94a3b8; font-size:11px; text-transform:uppercase; '
            f'letter-spacing:0.5px;">{label}</div>'
            f'<div style="color:{warna}; font-size:22px; font-weight:800; margin-top:4px;">{nilai}</div>'
            f'</div>'
        )
        st.markdown(html, unsafe_allow_html=True)

    d1, d2, d3, d4 = st.columns(4)
    with d1:
        kartu_data("Nilai Pretest", st.session_state.nilai_pretest, "#3b82f6")
    with d2:
        kartu_data("Materi Selesai", f"{st.session_state.persen_materi}%", "#10b981")
    with d3:
        kartu_data("Nilai Kuis", st.session_state.nilai_kuis, "#f59e0b")
    with d4:
        kartu_data("Percobaan Kuis", st.session_state.percobaan_kuis, "#8b5cf6")

    st.markdown("<br>", unsafe_allow_html=True)

    if prediksi == "Rendah":
        warna, bg = "#dc2626", "#fef2f2"
    elif prediksi == "Sedang":
        warna, bg = "#d97706", "#fffbeb"
    else:
        warna, bg = "#059669", "#ecfdf5"

    # ===== DIAGRAM MINIMAL =====
    st.markdown(
        "<p style='color:#0f172a; font-size:1.3rem; font-weight:700; margin:0 0 4px 0;'>"
        "Hasil Analisis</p>"
        "<p style='color:#94a3b8; font-size:0.85rem; margin:0 0 16px 0;'>"
        "Kategori kemampuan dan aturan yang cocok</p>",
        unsafe_allow_html=True,
    )

    aturan = {
        "Rendah": ["Nilai kuis < 60"],
        "Sedang": ["Nilai kuis 60–79", "atau nilai kuis ≥ 80 dengan pretest < 70"],
        "Tinggi": ["Nilai kuis ≥ 80", "pretest ≥ 70", "materi ≥ 80%"],
    }[prediksi]

    daftar = "".join(
        f'<li style="margin-bottom:4px; color:#334155;">{a}</li>' for a in aturan
    )

    diagram_html = (
        f'<div style="background:#ffffff; border-radius:14px; padding:24px; '
        f'border-left:6px solid {warna}; border-top:1px solid #e2e8f0; '
        f'border-right:1px solid #e2e8f0; border-bottom:1px solid #e2e8f0;">'
        f'<div style="color:#94a3b8; font-size:11px; text-transform:uppercase; '
        f'letter-spacing:1px;">Tingkat Kemampuan</div>'
        f'<div style="color:{warna}; font-size:1.8rem; font-weight:800; margin:4px 0 12px;">'
        f'{prediksi}</div>'
        f'<div style="color:#0f172a; font-weight:700; font-size:0.9rem; margin-bottom:6px;">'
        f'Aturan yang cocok:</div>'
        f'<ul style="margin:0; padding-left:18px;">{daftar}</ul>'
        f'</div>'
    )
    st.markdown(diagram_html, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ===== REKOMENDASI =====
    st.markdown(
        "<p style='color:#0f172a; font-size:1.3rem; font-weight:700; margin:0 0 4px 0;'>"
        "Rekomendasi Pembelajaran</p>"
        "<p style='color:#94a3b8; font-size:0.85rem; margin:0 0 16px 0;'>"
        "Sesuai dengan tingkat kemampuanmu</p>",
        unsafe_allow_html=True,
    )

    if prediksi == "Rendah":
        rekomendasi = [
            ("Mengulang materi dasar", "Pelajari kembali topik dasar yang belum dipahami"),
            ("Membaca penjelasan tambahan", "Baca ulang materi dengan lebih teliti"),
            ("Mengerjakan latihan dasar", "Latihan soal dasar untuk memperkuat pemahaman"),
        ]
        pesan = "Kamu masih perlu memperkuat dasar pemahaman. Disarankan mengulang materi dasar dan mengerjakan latihan dasar."
        tombol = "Lanjut ke Materi & Latihan Dasar"
    elif prediksi == "Sedang":
        rekomendasi = [
            ("Mengerjakan latihan tambahan", "Latihan soal untuk memperkuat materi yang sudah dipahami"),
            ("Mempelajari kembali materi yang belum dikuasai", "Fokus pada topik yang masih lemah"),
        ]
        pesan = "Kamu sudah memahami sebagian materi. Disarankan mengerjakan latihan tambahan dan mempelajari kembali materi yang belum dikuasai."
        tombol = "Lanjut ke Penguatan Terarah"
    else:
        rekomendasi = [
            ("Mempelajari materi lanjutan", "Pelajari topik lanjutan untuk memperdalam pemahaman"),
            ("Mengerjakan soal tantangan", "Soal tingkat sulit untuk menguji pemahaman"),
        ]
        pesan = "Kamu sudah memiliki pemahaman yang baik. Disarankan mempelajari materi lanjutan dan mengerjakan soal tantangan."
        tombol = "Lanjut ke Materi Lanjutan & Soal Tantangan"

    pesan_html = (
        f'<div style="background:#f8fafc; border-radius:12px; padding:18px 22px; '
        f'border-left:4px solid {warna}; margin-bottom:16px;">'
        f'<p style="color:#334155; line-height:1.7; margin:0; font-size:0.95rem;">{pesan}</p>'
        f'</div>'
    )
    st.markdown(pesan_html, unsafe_allow_html=True)

    for judul, ket in rekomendasi:
        item_html = (
            f'<div style="background:#ffffff; border-radius:10px; padding:14px 18px; '
            f'border:1px solid #e2e8f0; margin-bottom:10px; display:flex; align-items:center; gap:12px;">'
            f'<div style="display:flex;">{_ikon(IKON_BUKU, warna, 20)}</div>'
            f'<div>'
            f'<div style="color:#0f172a; font-weight:600; font-size:0.95rem;">{judul}</div>'
            f'<div style="color:#94a3b8; font-size:12px;">{ket}</div>'
            f'</div>'
            f'</div>'
        )
        st.markdown(item_html, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button(tombol, use_container_width=True):
        st.session_state.halaman = "Lanjutan"
        st.rerun()

    info_html = (
        '<div style="background:#f8fafc; border-radius:10px; padding:14px 18px; '
        'border:1px solid #e2e8f0; margin-top:16px;">'
        '<p style="color:#94a3b8; font-size:12px; margin:0; line-height:1.6;">'
        'Prediksi dihasilkan oleh model <b>Decision Tree</b> berdasarkan data aktivitas '
        'belajarmu. Rekomendasi disesuaikan dengan kategori kemampuan.</p>'
        '</div>'
    )
    st.markdown(info_html, unsafe_allow_html=True)