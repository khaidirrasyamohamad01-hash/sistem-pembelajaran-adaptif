import streamlit as st
import pandas as pd


def _ikon(path_d, warna="#2563eb", ukuran=20):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{ukuran}" height="{ukuran}" '
        f'viewBox="0 0 24 24" fill="none" stroke="{warna}" stroke-width="1.8" '
        f'stroke-linecap="round" stroke-linejoin="round"><path d="{path_d}"/></svg>'
    )


def tampilkan(model):
    IKON_BUKU = "M4 19.5A2.5 2.5 0 0 1 6.5 17H20 M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"
    IKON_TARGET = "M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20z M12 18a6 6 0 1 0 0-12 6 6 0 0 0 0 12z M12 14a2 2 0 1 0 0-4 2 2 0 0 0 0 4z"
    IKON_BINTANG = "M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z"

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

    if prediksi == "Rendah":
        warna, bg, border = "#dc2626", "#fef2f2", "#fecaca"
        judul = "Pemulihan Dasar"
        deskripsi = "Kamu masih perlu memperkuat dasar. Mulai dari ringkasan materi dan latihan dasar berikut."
        ikon_header = IKON_BUKU
    elif prediksi == "Sedang":
        warna, bg, border = "#d97706", "#fffbeb", "#fde68a"
        judul = "Penguatan Terarah"
        deskripsi = "Kamu sudah memahami sebagian materi. Fokus pada topik yang belum dikuasai dan latihan tambahan."
        ikon_header = IKON_TARGET
    else:
        warna, bg, border = "#059669", "#ecfdf5", "#a7f3d0"
        judul = "Pendalaman"
        deskripsi = "Kamu sudah memiliki pemahaman yang baik. Pelajari materi lanjutan dan kerjakan soal tantangan."
        ikon_header = IKON_BINTANG

    if "tab_lanjutan" not in st.session_state:
        st.session_state.tab_lanjutan = "materi"

    st.markdown(
        "<p style='color:#2563eb; font-size:12px; font-weight:700; letter-spacing:1.5px; "
        "text-transform:uppercase; margin:0 0 6px 0;'>Tindak Lanjut</p>"
        "<h1 style='color:#0f172a; font-size:2.2rem; font-weight:800; margin:0;'>"
        "Materi & Latihan</h1>",
        unsafe_allow_html=True,
    )
    st.markdown("<br>", unsafe_allow_html=True)

    kategori_html = (
        f'<div style="background:{bg}; border-radius:16px; padding:24px 28px; '
        f'border:1px solid {border}; border-left:6px solid {warna}; margin-bottom:28px;">'
        f'<div style="display:flex; align-items:center; gap:12px; margin-bottom:12px;">'
        f'{_ikon(ikon_header, warna, 28)}'
        f'<div>'
        f'<div style="color:{warna}; font-size:11px; font-weight:700; letter-spacing:1px; '
        f'text-transform:uppercase;">Jalur {prediksi}</div>'
        f'<div style="color:#0f172a; font-size:1.5rem; font-weight:800; margin-top:2px;">{judul}</div>'
        f'</div>'
        f'</div>'
        f'<p style="color:#334155; margin:0; line-height:1.7; font-size:0.95rem;">{deskripsi}</p>'
        f'</div>'
    )
    st.markdown(kategori_html, unsafe_allow_html=True)

    nav1, nav2 = st.columns(2)
    with nav1:
        if st.button(
            "Materi",
            use_container_width=True,
            key="nav_materi",
            type="primary" if st.session_state.tab_lanjutan == "materi" else "secondary",
        ):
            st.session_state.tab_lanjutan = "materi"
            st.rerun()
    with nav2:
        if st.button(
            "Latihan / Soal",
            use_container_width=True,
            key="nav_soal",
            type="primary" if st.session_state.tab_lanjutan == "soal" else "secondary",
        ):
            st.session_state.tab_lanjutan = "soal"
            st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    # ---------- TAB MATERI ----------
    if st.session_state.tab_lanjutan == "materi":
        if prediksi == "Rendah":
            st.markdown(
                "<p style='color:#0f172a; font-size:1.25rem; font-weight:700; margin:0 0 4px 0;'>"
                "Ringkasan Materi Dasar</p>"
                "<p style='color:#94a3b8; font-size:0.85rem; margin:0 0 16px 0;'>"
                "Klik topik untuk membuka materi lengkap</p>",
                unsafe_allow_html=True,
            )

            ringkasan = [
                (
                    "Pengertian Memori", 0,
                    "Memori utama (RAM) adalah tempat program dan data disimpan sementara agar bisa dijalankan CPU.",
                    "• Program harus berada di memori agar bisa dieksekusi CPU\n• Setiap lokasi memori punya alamat\n• CPU mengambil isi laci berdasarkan alamatnya",
                ),
                (
                    "Jenis Memori", 0,
                    "Register paling cepat, Cache cepat, RAM utama & volatil, Disk permanen & non-volatil.",
                    "• Register — paling cepat, paling kecil\n• Cache — cepat, kecil\n• RAM — utama, volatil\n• Disk — lambat, besar, non-volatil",
                ),
                (
                    "Manajemen Memori", 0,
                    "Sistem operasi mencatat memori terpakai & kosong, memberi ke proses, melindungi, dan membebaskan.",
                    "• Mencatat memori terpakai & kosong\n• Memberi memori kepada proses\n• Melindungi memori antar proses\n• Mengelola swap",
                ),
                (
                    "Alokasi & Dealokasi", 1,
                    "Alokasi menyediakan ruang; dealokasi membebaskan ruang. Strategi: first-fit, best-fit, worst-fit.",
                    "• First-fit — hole pertama yang cukup\n• Best-fit — hole terkecil yang cukup\n• Worst-fit — hole terbesar yang cukup\n• Fragmentasi eksternal = memori kosong terpencar",
                ),
                (
                    "Paging & Segmentation", 2,
                    "Paging membagi blok tetap (frame/page); segmentasi membagi bagian logis (segmen).",
                    "• Paging — blok tetap, page table\n• Alamat fisik = (frame × ukuran page) + offset\n• Segmentasi — bagian logis, segment table\n• Alamat fisik = base + offset",
                ),
                (
                    "Virtual Memory", 5,
                    "Sebagian disk dipakai sebagai pendukung RAM — halaman tidak aktif dipindah ke disk (swap).",
                    "• Sebagian disk pendukung RAM\n• Swap out = keluar dari memori\n• Swap in = masuk ke memori\n• Page fault = halaman tidak ada di RAM",
                ),
            ]

            for idx_loop, (judul_t, bab_idx, ringkas, poin) in enumerate(ringkasan):
                with st.container(border=True):
                    st.markdown(
                        f"<div style='display:flex; align-items:center; gap:8px; margin-bottom:8px;'>"
                        f"{_ikon(IKON_BUKU, warna, 18)}"
                        f"<span style='color:#0f172a; font-weight:700; font-size:0.98rem;'>{judul_t}</span>"
                        f"</div>"
                        f"<div style='color:#475569; font-size:13px; line-height:1.7; margin-bottom:8px;'>{ringkas}</div>"
                        f"<div style='color:#334155; font-size:12px; line-height:1.8; white-space:pre-line;'>{poin}</div>",
                        unsafe_allow_html=True,
                    )
                    if st.button(f"Buka Materi: {judul_t}", key=f"ke_materi_rendah_{idx_loop}", use_container_width=True):
                        st.session_state.bab_aktif = bab_idx
                        st.session_state.halaman = "Materi"
                        st.rerun()

        elif prediksi == "Sedang":
            st.markdown(
                "<p style='color:#0f172a; font-size:1.25rem; font-weight:700; margin:0 0 4px 0;'>"
                "Topik yang Perlu Diperkuat</p>"
                "<p style='color:#94a3b8; font-size:0.85rem; margin:0 0 16px 0;'>"
                "Topik yang belum ditandai selesai — klik untuk membuka materi lengkap</p>",
                unsafe_allow_html=True,
            )

            semua_topik = [
                ("1. Dasar-Dasar Manajemen Memori", 0),
                ("2. Alokasi Memori Berurutan", 1),
                ("3. Paging", 2),
                ("4. Segmentasi", 3),
                ("5. Praktikum", 4),
                ("6. Evaluasi", 5),
            ]
            lemah = [(t, idx) for t, idx in semua_topik if t not in st.session_state.materi_selesai]

            if lemah:
                for idx_loop, (t, bab_idx) in enumerate(lemah):
                    with st.container(border=True):
                        st.markdown(
                            f"<div style='display:flex; align-items:center; gap:12px;'>"
                            f"{_ikon(IKON_TARGET, warna, 18)}"
                            f"<span style='color:#0f172a; font-weight:600; font-size:0.92rem;'>{t}</span>"
                            f"</div>",
                            unsafe_allow_html=True,
                        )
                        if st.button(f"Buka Materi: {t}", key=f"ke_materi_sedang_{idx_loop}", use_container_width=True):
                            st.session_state.bab_aktif = bab_idx
                            st.session_state.halaman = "Materi"
                            st.rerun()
            else:
                st.success("Semua topik sudah selesai. Fokus ke latihan tambahan.")

            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown(
                "<p style='color:#0f172a; font-size:1.25rem; font-weight:700; margin:0 0 4px 0;'>"
                "Ringkasan Penguatan</p>"
                "<p style='color:#94a3b8; font-size:0.85rem; margin:0 0 16px 0;'>"
                "Konsep inti yang perlu diingat untuk setiap topik</p>",
                unsafe_allow_html=True,
            )

            penguatan = [
                ("Dasar-Dasar Manajemen Memori", 0,
                 "• Alamat logika dibuat CPU, alamat fisik hasil MMU\n• Relokasi + logika = alamat fisik\n• Swapping — pindah proses sementara ke disk\n• Overlay — program lebih besar dari memori"),
                ("Alokasi Memori Berurutan", 1,
                 "• First-fit — hole pertama yang cukup\n• Best-fit — hole terkecil yang cukup\n• Worst-fit — hole terbesar yang cukup\n• Fragmentasi eksternal vs internal\n• Compaction — gabung hole"),
                ("Paging", 2,
                 "• Page = memori logika, Frame = memori fisik\n• Alamat fisik = (frame × ukuran page) + offset\n• TLB — cache page-frame\n• Paging tidak menimbulkan fragmentasi eksternal"),
                ("Segmentasi", 3,
                 "• Alamat logika = <segmen, offset>\n• Segment table: base & limit\n• Alamat fisik = base + offset\n• Jika offset > limit → trap\n• Proteksi per segmen"),
                ("Praktikum", 4,
                 "• Windows: Task Manager → Performance → Memory\n• Linux: free -h, top, cat /proc/meminfo\n• Kolom available lebih bermakna daripada free"),
                ("Evaluasi", 5,
                 "• Paging = (frame × page) + offset; segmentasi = base + offset\n• Paging vs segmentasi — blok tetap vs bagian logis\n• Virtual memory, page fault, swapping"),
            ]

            for idx_loop, (judul_t, bab_idx, poin) in enumerate(penguatan):
                with st.container(border=True):
                    st.markdown(
                        f"<div style='display:flex; align-items:center; gap:8px; margin-bottom:8px;'>"
                        f"{_ikon(IKON_TARGET, warna, 18)}"
                        f"<span style='color:#0f172a; font-weight:700; font-size:0.98rem;'>{judul_t}</span>"
                        f"</div>"
                        f"<div style='color:#334155; font-size:12px; line-height:1.8; white-space:pre-line;'>{poin}</div>",
                        unsafe_allow_html=True,
                    )
                    if st.button(f"Buka Materi: {judul_t}", key=f"ke_materi_penguatan_{idx_loop}", use_container_width=True):
                        st.session_state.bab_aktif = bab_idx
                        st.session_state.halaman = "Materi"
                        st.rerun()

            st.markdown("<br>", unsafe_allow_html=True)
            st.info("Kerjakan latihan tambahan untuk menguji pemahamanmu.")

        else:  # Tinggi
            st.markdown(
                "<p style='color:#0f172a; font-size:1.25rem; font-weight:700; margin:0 0 4px 0;'>"
                "Materi Lanjutan</p>"
                "<p style='color:#94a3b8; font-size:0.85rem; margin:0 0 16px 0;'>"
                "Pendalaman untuk tingkat kemampuan tinggi</p>",
                unsafe_allow_html=True,
            )

            st.markdown("""
            <style>
            .materi-lanjutan-box {
                background: #ffffff;
                border: 1px solid #e2e8f0;
                border-radius: 14px;
                padding: 32px 36px;
                box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
                line-height: 1.8;
                color: #334155;
                font-size: 15px;
            }
            .materi-lanjutan-box h1 {
                color: #0f172a;
                font-weight: 800;
                font-size: 1.6rem;
                margin-top: 0;
                margin-bottom: 16px;
                border-bottom: 2px solid #e2e8f0;
                padding-bottom: 12px;
            }
            .materi-lanjutan-box h2 {
                color: #0f172a;
                font-weight: 700;
                font-size: 1.25rem;
                margin-top: 28px;
                margin-bottom: 10px;
            }
            .materi-lanjutan-box h3 {
                color: #0f172a;
                font-weight: 700;
                font-size: 1.05rem;
                margin-top: 22px;
                margin-bottom: 8px;
            }
            .materi-lanjutan-box p { margin: 10px 0; }
            .materi-lanjutan-box table {
                border-collapse: collapse;
                width: 100%;
                margin: 16px 0;
                font-size: 13px;
            }
            .materi-lanjutan-box th, .materi-lanjutan-box td {
                border: 1px solid #e2e8f0;
                padding: 10px 14px;
                text-align: left;
            }
            .materi-lanjutan-box th {
                background: #f8fafc;
                color: #0f172a;
                font-weight: 700;
            }
            .materi-lanjutan-box code {
                background: #f1f5f9;
                padding: 2px 6px;
                border-radius: 4px;
                font-size: 0.9em;
            }
            .materi-lanjutan-box ul, .materi-lanjutan-box ol {
                padding-left: 22px;
                margin: 10px 0;
            }
            .materi-lanjutan-box li { margin: 6px 0; }
            .materi-lanjutan-box strong { color: #0f172a; }
            .materi-lanjutan-box blockquote {
                border-left: 4px solid #059669;
                background: #ecfdf5;
                padding: 12px 16px;
                margin: 14px 0;
                border-radius: 0 8px 8px 0;
                color: #065f46;
            }
            </style>
            """, unsafe_allow_html=True)

            with open("materi/07_materi_lanjutan.md", "r", encoding="utf-8") as f:
                isi = f.read()
            materi_html = "<div class='materi-lanjutan-box'>" + isi + "</div>"
            st.markdown(materi_html, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.info("Sudah membaca materi? Lanjut ke latihan soal.")
        if st.button("Mulai Latihan Soal", use_container_width=True, key="btn_ke_soal"):
            st.session_state.tab_lanjutan = "soal"
            st.rerun()

    # ---------- TAB SOAL ----------
    else:
        if prediksi == "Rendah":
            st.markdown(
                "<p style='color:#0f172a; font-size:1.25rem; font-weight:700; margin:0 0 4px 0;'>"
                "Latihan Dasar</p>"
                "<p style='color:#94a3b8; font-size:0.85rem; margin:0 0 16px 0;'>"
                "5 soal pilihan ganda level mudah</p>",
                unsafe_allow_html=True,
            )
            import sys
            sys.path.append("data")
            from data.bank_soal import SOAL_LATIHAN_DASAR
            daftar_soal = SOAL_LATIHAN_DASAR
            prefix = "dasar"

        elif prediksi == "Sedang":
            st.markdown(
                "<p style='color:#0f172a; font-size:1.25rem; font-weight:700; margin:0 0 4px 0;'>"
                "Latihan Tambahan</p>"
                "<p style='color:#94a3b8; font-size:0.85rem; margin:0 0 16px 0;'>"
                "5 soal untuk memperkuat materi yang sudah dipahami</p>",
                unsafe_allow_html=True,
            )
            import sys
            sys.path.append("data")
            from data.bank_soal import SOAL_LATIHAN_TAMBAHAN
            daftar_soal = SOAL_LATIHAN_TAMBAHAN
            prefix = "tambahan"

        else:  # Tinggi
            st.markdown(
                "<p style='color:#0f172a; font-size:1.25rem; font-weight:700; margin:0 0 4px 0;'>"
                "Soal Tantangan</p>"
                "<p style='color:#94a3b8; font-size:0.85rem; margin:0 0 16px 0;'>"
                "5 soal tingkat sulit untuk menguji pemahaman</p>",
                unsafe_allow_html=True,
            )
            import sys
            sys.path.append("data")
            from data.bank_soal import SOAL_TANTANGAN
            daftar_soal = SOAL_TANTANGAN
            prefix = "tantangan"

        jawaban = {}
        for i, soal in enumerate(daftar_soal):
            with st.container(border=True):
                st.markdown(
                    f"<p style='color:{warna}; font-size:11px; font-weight:700; "
                    f"text-transform:uppercase; letter-spacing:1px; margin:0 0 4px 0;'>"
                    f"Soal {i+1} dari {len(daftar_soal)}</p>"
                    f"<p style='color:#0f172a; font-size:0.98rem; font-weight:600; "
                    f"margin:0 0 10px 0;'>{soal['pertanyaan']}</p>",
                    unsafe_allow_html=True,
                )
                jawaban[i] = st.radio(
                    "Pilih jawaban:",
                    soal["pilihan"],
                    index=None,
                    key=f"{prefix}_{i}",
                    label_visibility="collapsed",
                )

        if st.button("Periksa Jawaban", use_container_width=True, key=f"btn_{prefix}"):
            belum = [i for i in range(len(daftar_soal)) if jawaban[i] is None]
            if belum:
                st.warning(f"Masih ada {len(belum)} soal yang belum dijawab.")
            else:
                benar = sum(1 for i, s in enumerate(daftar_soal) if jawaban[i] == s["jawaban"])
                st.info(f"Jawaban benar: **{benar}/{len(daftar_soal)}**")

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Kembali ke Materi", use_container_width=True, key="btn_ke_materi"):
            st.session_state.tab_lanjutan = "materi"
            st.rerun()
