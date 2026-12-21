
import streamlit as st
from pathlib import Path


# Lokasi utama proyek
BASE_DIR = Path(__file__).resolve().parent.parent

DAFTAR_TOPIK = [
    ("1. Dasar-Dasar Manajemen Memori", "materi/01_dasar_memori.md"),
    ("2. Alokasi Memori Berurutan", "materi/02_alokasi_berurutan.md"),
    ("3. Paging", "materi/03_paging.md"),
    ("4. Segmentasi", "materi/04_segmentasi.md"),
    ("5. Praktikum", "materi/05_praktikum.md"),
    ("6. Evaluasi", "materi/06_evaluasi.md"),
]

SOAL_VALIDASI = {
    "1. Dasar-Dasar Manajemen Memori": [
        {"tanya": "Apa fungsi utama memori?", "pilihan": ["Menyimpan data & instruksi", "Menampilkan gambar", "Mencetak", "Mengolah suara"], "jawab": "Menyimpan data & instruksi"},
        {"tanya": "Alamat yang dibuat CPU disebut?", "pilihan": ["Alamat logika", "Alamat fisik", "Alamat absolut", "Alamat relatif"], "jawab": "Alamat logika"},
        {"tanya": "MMU mengubah alamat...", "pilihan": ["Logika → fisik", "Fisik → logika", "Logika → simbolik", "Fisik → simbolik"], "jawab": "Logika → fisik"},
        {"tanya": "Swapping adalah...", "pilihan": ["Pindah proses ke disk", "Hapus memori", "Tambah RAM", "Reset CPU"], "jawab": "Pindah proses ke disk"},
        {"tanya": "Overlay dipakai bila...", "pilihan": ["Program lebih besar dari memori", "Memori penuh", "CPU lambat", "Disk penuh"], "jawab": "Program lebih besar dari memori"},
    ],
    "2. Alokasi Memori Berurutan": [
        {"tanya": "Strategi yang memilih hole pertama yang cukup?", "pilihan": ["First-fit", "Best-fit", "Worst-fit", "Next-fit"], "jawab": "First-fit"},
        {"tanya": "Fragmentasi karena memori terpencar disebut?", "pilihan": ["Internal", "Eksternal", "Logika", "Fisik"], "jawab": "Eksternal"},
        {"tanya": "Algoritma yang memilih hole terkecil yang cukup?", "pilihan": ["First-fit", "Best-fit", "Worst-fit", "Next-fit"], "jawab": "Best-fit"},
        {"tanya": "Pemadatan (compaction) mengatasi fragmentasi...", "pilihan": ["Eksternal", "Internal", "Logika", "Fisik"], "jawab": "Eksternal"},
        {"tanya": "Partisi dinamis (MVT) berarti...", "pilihan": ["Ukuran partisi mengikuti kebutuhan", "Partisi tetap", "Satu proses satu partisi", "Partisi dibagi rata"], "jawab": "Ukuran partisi mengikuti kebutuhan"},
    ],
    "3. Paging": [
        {"tanya": "Blok berukuran tetap di memori fisik disebut?", "pilihan": ["Page", "Frame", "Segment", "Offset"], "jawab": "Frame"},
        {"tanya": "Apa fungsi TLB?", "pilihan": ["Cache page-frame", "Menyimpan data", "Mengolah angka", "Mencetak"], "jawab": "Cache page-frame"},
        {"tanya": "Bagian alamat logika yang menunjukkan nomor halaman?", "pilihan": ["Page number", "Offset", "Frame", "Segment"], "jawab": "Page number"},
        {"tanya": "Rumus alamat fisik pada paging?", "pilihan": ["(frame × ukuran page) + offset", "base + offset", "relokasi + logika", "page + frame"], "jawab": "(frame × ukuran page) + offset"},
        {"tanya": "Paging menimbulkan fragmentasi...", "pilihan": ["Internal", "Eksternal", "Logika", "Fisik"], "jawab": "Internal"},
    ],
    "4. Segmentasi": [
        {"tanya": "Segmentasi membagi program berdasarkan?", "pilihan": ["Bagian logis", "Ukuran tetap", "Waktu", "Alamat fisik"], "jawab": "Bagian logis"},
        {"tanya": "Segment table menyimpan?", "pilihan": ["Base & limit", "Page & frame", "Offset saja", "Cache"], "jawab": "Base & limit"},
        {"tanya": "Alamat fisik segmentasi = ?", "pilihan": ["base + offset", "frame × page", "relokasi + logika", "page + frame"], "jawab": "base + offset"},
        {"tanya": "Jika offset > limit, terjadi...", "pilihan": ["Trap", "Swap", "Page fault", "Compaction"], "jawab": "Trap"},
        {"tanya": "Segmentasi membagi berdasarkan...", "pilihan": ["Pandangan programmer", "Ukuran tetap", "Waktu akses", "Alamat fisik"], "jawab": "Pandangan programmer"},
    ],
    "5. Praktikum": [
        {"tanya": "Perintah Linux untuk melihat memori?", "pilihan": ["free -h", "ls", "cd", "pwd"], "jawab": "free -h"},
        {"tanya": "Task Manager di Windows ada di tab?", "pilihan": ["Performance", "Network", "Users", "Startup"], "jawab": "Performance"},
        {"tanya": "File Linux berisi info memori?", "pilihan": ["/proc/meminfo", "/etc/passwd", "/var/log", "/home"], "jawab": "/proc/meminfo"},
        {"tanya": "Perintah Linux untuk melihat proses + memori?", "pilihan": ["top", "ls", "cd", "cat"], "jawab": "top"},
        {"tanya": "Task Manager dibuka dengan shortcut?", "pilihan": ["Ctrl + Shift + Esc", "Ctrl + C", "Alt + F4", "Ctrl + Z"], "jawab": "Ctrl + Shift + Esc"},
    ],
    "6. Evaluasi": [
        {"tanya": "Virtual memory menggunakan?", "pilihan": ["Sebagian disk", "Hanya RAM", "Hanya cache", "Register"], "jawab": "Sebagian disk"},
        {"tanya": "Swapping adalah?", "pilihan": ["Pindah proses ke disk", "Hapus memori", "Tambah RAM", "Reset CPU"], "jawab": "Pindah proses ke disk"},
        {"tanya": "First-fit memilih?", "pilihan": ["Hole pertama yang cukup", "Hole terkecil", "Hole terbesar", "Hole terakhir"], "jawab": "Hole pertama yang cukup"},
        {"tanya": "Paging membagi memori menjadi?", "pilihan": ["Blok tetap", "Bagian logis", "Segmen", "Partisi dinamis"], "jawab": "Blok tetap"},
        {"tanya": "TLB adalah?", "pilihan": ["Cache page-frame", "Register", "Disk", "RAM"], "jawab": "Cache page-frame"},
    ],
}


def praktikum_interaktif():
    with st.container(border=True):
        st.markdown(
            "<p style='color:#2563eb; font-size:11px; font-weight:700; letter-spacing:1px; "
            "text-transform:uppercase; margin:0 0 4px 0;'>Praktikum Interaktif</p>"
            "<p style='color:#0f172a; font-size:1.05rem; font-weight:700; margin:0 0 8px 0;'>"
            "Checklist Praktikum</p>",
            unsafe_allow_html=True,
        )

        langkah = [
            "Buka Task Manager (Ctrl + Shift + Esc)",
            "Pilih tab Performance → Memory",
            "Catat total RAM & terpakai",
            "Jalankan free -h di Linux",
            "Jalankan cat /proc/meminfo",
        ]

        selesai = 0
        for i, l in enumerate(langkah):
            if st.checkbox(l, key=f"praktikum_{i}"):
                selesai += 1

        st.progress(selesai / len(langkah))
        st.caption(f"{selesai}/{len(langkah)} langkah selesai")


def tampilkan():
    st.markdown("""
    <style>
    .materi-box {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 14px;
        padding: 32px 36px;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
        line-height: 1.8;
        color: #334155;
        font-size: 15px;
    }
    .materi-box h1 {
        color: #0f172a;
        font-weight: 800;
        font-size: 1.6rem;
        margin-top: 0;
        margin-bottom: 16px;
        border-bottom: 2px solid #e2e8f0;
        padding-bottom: 12px;
    }
    .materi-box h2 {
        color: #0f172a;
        font-weight: 700;
        font-size: 1.25rem;
        margin-top: 28px;
        margin-bottom: 10px;
    }
    .materi-box h3 {
        color: #0f172a;
        font-weight: 700;
        font-size: 1.05rem;
        margin-top: 22px;
        margin-bottom: 8px;
    }
    .materi-box p { margin: 10px 0; }
    .materi-box table {
        border-collapse: collapse;
        width: 100%;
        margin: 16px 0;
        font-size: 13px;
    }
    .materi-box th, .materi-box td {
        border: 1px solid #e2e8f0;
        padding: 10px 14px;
        text-align: left;
    }
    .materi-box th {
        background: #f8fafc;
        color: #0f172a;
        font-weight: 700;
    }
    .materi-box code {
        background: #f1f5f9;
        padding: 2px 6px;
        border-radius: 4px;
        font-size: 0.9em;
    }
    .materi-box ul, .materi-box ol {
        padding-left: 22px;
        margin: 10px 0;
    }
    .materi-box li { margin: 6px 0; }
    .materi-box strong { color: #0f172a; }
    .materi-box blockquote {
        border-left: 4px solid #2563eb;
        background: #eff6ff;
        padding: 12px 16px;
        margin: 14px 0;
        border-radius: 0 8px 8px 0;
        color: #1e3a8a;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown(
        "<p style='color:#2563eb; font-size:12px; font-weight:700; letter-spacing:1.5px; "
        "text-transform:uppercase; margin:0 0 6px 0;'>Materi Pembelajaran</p>"
        "<h1 style='color:#0f172a; font-size:2.2rem; font-weight:800; margin:0;'>"
        "Pengelolaan Memori</h1>"
        "<p style='color:#94a3b8; font-size:0.9rem; margin-top:6px;'>"
        "Pilih topik, baca materi, lalu jawab validasi</p>",
        unsafe_allow_html=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)

    col_kiri, col_kanan = st.columns([1, 3])

    if "bab_aktif" not in st.session_state:
        st.session_state.bab_aktif = 0

    # ===== DAFTAR ISI =====
    with col_kiri:
        st.markdown("#### Daftar Isi")

        for i, (judul, _) in enumerate(DAFTAR_TOPIK):
            selesai = judul in st.session_state.materi_selesai
            label = f"{'✓ ' if selesai else ''}{judul}"

            if st.button(label, key=f"bab_{i}", use_container_width=True):
                st.session_state.bab_aktif = i

        st.markdown("<br>", unsafe_allow_html=True)

        selesai_count = len(st.session_state.materi_selesai)
        st.progress(selesai_count / 6)
        st.caption(f"{selesai_count}/6 topik selesai")

    # ===== KONTEN =====
    with col_kanan:
        judul_aktif, path_aktif = DAFTAR_TOPIK[st.session_state.bab_aktif]

        # Gunakan lokasi absolut berdasarkan posisi file materi.py
        file_materi = BASE_DIR / path_aktif

        if not file_materi.is_file():
            st.error(f"File materi tidak ditemukan: {file_materi}")
            st.info("Pastikan file materi sudah tersedia di folder materi dan sudah diunggah ke GitHub.")
            return

        with open(file_materi, "r", encoding="utf-8") as f:
            isi = f.read()

        materi_html = "<div class='materi-box'>" + isi + "</div>"
        st.markdown(materi_html, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # ===== PRAKTIKUM INTERAKTIF (khusus topik 5) =====
        if st.session_state.bab_aktif == 4:
            praktikum_interaktif()
            st.markdown("<br>", unsafe_allow_html=True)

        # ===== STATUS SELESAI =====
        if judul_aktif in st.session_state.materi_selesai:
            st.success("Bab ini sudah selesai dan tervalidasi.")

            nav1, nav2 = st.columns([1, 1])

            with nav1:
                if st.session_state.bab_aktif > 0:
                    if st.button("Bab Sebelumnya", use_container_width=True):
                        st.session_state.bab_aktif -= 1
                        st.rerun()

            with nav2:
                if st.session_state.bab_aktif < len(DAFTAR_TOPIK) - 1:
                    if st.button("Bab Berikutnya", use_container_width=True):
                        st.session_state.bab_aktif += 1
                        st.rerun()

            if st.button("Lanjut ke Kuis", use_container_width=True):
                st.session_state.halaman = "Kuis"
                st.rerun()

            return

        # ===== VALIDASI 5 SOAL =====
        with st.container(border=True):
            st.markdown(
                "<p style='color:#2563eb; font-size:12px; font-weight:700; letter-spacing:1px; "
                "text-transform:uppercase; margin:0 0 4px 0;'>Validasi Pemahaman</p>"
                "<p style='color:#0f172a; font-size:1.1rem; font-weight:700; margin:0 0 4px 0;'>"
                "Jawab 5 soal berikut</p>"
                "<p style='color:#94a3b8; font-size:0.85rem; margin:0 0 12px 0;'>"
                "Minimal 4 benar agar bab ini ditandai selesai</p>",
                unsafe_allow_html=True,
            )

            soal_list = SOAL_VALIDASI.get(judul_aktif, [])
            jawaban = {}

            for i, s in enumerate(soal_list):
                st.markdown(
                    f"<p style='color:#0f172a; font-size:0.95rem; font-weight:600; "
                    f"margin:12px 0 4px 0;'>Soal {i+1}: {s['tanya']}</p>",
                    unsafe_allow_html=True,
                )

                jawaban[i] = st.radio(
                    "Pilih jawaban:",
                    s["pilihan"],
                    index=None,
                    key=f"val_{st.session_state.bab_aktif}_{i}",
                    label_visibility="collapsed",
                )

            if st.button("Verifikasi Jawaban", use_container_width=True):
                belum = [
                    i for i in range(len(soal_list))
                    if jawaban[i] is None
                ]

                if belum:
                    st.warning(f"Masih ada {len(belum)} soal yang belum dijawab.")

                else:
                    benar = sum(
                        1 for i, s in enumerate(soal_list)
                        if jawaban[i] == s["jawab"]
                    )

                    if benar >= 4:
                        st.session_state.materi_selesai.add(judul_aktif)
                        st.session_state.persen_materi = int(
                            (len(st.session_state.materi_selesai) / 6) * 100
                        )
                        st.success(
                            f"Jawaban benar {benar}/5 — bab ditandai selesai."
                        )
                        st.rerun()

                    else:
                        st.error(
                            f"Baru {benar}/5 jawaban benar. Minimal 4 benar."
                        )

        st.markdown("<br>", unsafe_allow_html=True)

        nav1, nav2 = st.columns([1, 1])

        with nav1:
            if st.session_state.bab_aktif > 0:
                if st.button("Bab Sebelumnya", use_container_width=True):
                    st.session_state.bab_aktif -= 1
                    st.rerun()

        with nav2:
            if st.session_state.bab_aktif < len(DAFTAR_TOPIK) - 1:
                if st.button("Bab Berikutnya", use_container_width=True):
                    st.session_state.bab_aktif += 1
                    st.rerun()
