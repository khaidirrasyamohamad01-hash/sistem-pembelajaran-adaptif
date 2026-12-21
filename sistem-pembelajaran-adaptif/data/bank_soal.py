# ====== SOAL PRETEST (10 soal) ======
SOAL_PRETEST = [
    {
        "pertanyaan": "Memori utama komputer disebut...",
        "pilihan": ["RAM", "ROM", "CPU", "Harddisk"],
        "jawaban": "RAM",
    },
    {
        "pertanyaan": "Alamat yang dibuat oleh CPU dan dilihat oleh program disebut...",
        "pilihan": ["Alamat logika", "Alamat fisik", "Alamat absolut", "Alamat relatif"],
        "jawaban": "Alamat logika",
    },
    {
        "pertanyaan": "Perangkat keras yang mengubah alamat logika menjadi alamat fisik adalah...",
        "pilihan": ["CPU", "MMU", "RAM", "Disk"],
        "jawaban": "MMU",
    },
    {
        "pertanyaan": "Strategi alokasi yang memilih hole pertama yang cukup adalah...",
        "pilihan": ["First-fit", "Best-fit", "Worst-fit", "Next-fit"],
        "jawaban": "First-fit",
    },
    {
        "pertanyaan": "Teknik membagi memori menjadi blok berukuran tetap disebut...",
        "pilihan": ["Paging", "Segmentasi", "Swapping", "Overlay"],
        "jawaban": "Paging",
    },
    {
        "pertanyaan": "Memori yang bersifat volatil (hilang saat komputer mati) adalah...",
        "pilihan": ["RAM", "ROM", "Harddisk", "Flashdisk"],
        "jawaban": "RAM",
    },
    {
        "pertanyaan": "Proses memindahkan proses sementara dari memori ke disk disebut...",
        "pilihan": ["Swapping", "Paging", "Segmentasi", "Compaction"],
        "jawaban": "Swapping",
    },
    {
        "pertanyaan": "Algoritma yang memilih hole terkecil yang cukup adalah...",
        "pilihan": ["First-fit", "Best-fit", "Worst-fit", "Next-fit"],
        "jawaban": "Best-fit",
    },
    {
        "pertanyaan": "Fragmentasi yang terjadi karena memori kosong terpencar disebut...",
        "pilihan": ["Internal", "Eksternal", "Logika", "Fisik"],
        "jawaban": "Eksternal",
    },
    {
        "pertanyaan": "Teknik yang memungkinkan sebagian disk jadi pendukung RAM disebut...",
        "pilihan": ["Virtual memory", "Cache", "Register", "ROM"],
        "jawaban": "Virtual memory",
    },
]

# ====== SOAL KUIS (10 soal) ======
SOAL_KUIS = [
    {
        "pertanyaan": "Program harus berada di memori utama agar dapat dieksekusi oleh CPU.",
        "pilihan": ["Benar", "Salah"],
        "jawaban": "Benar",
    },
    {
        "pertanyaan": "Alamat fisik dibuat langsung oleh program pengguna.",
        "pilihan": ["Benar", "Salah"],
        "jawaban": "Salah",
    },
    {
        "pertanyaan": "Jika register relokasi 5000 dan alamat logika 200, alamat fisiknya 5200.",
        "pilihan": ["Benar", "Salah"],
        "jawaban": "Benar",
    },
    {
        "pertanyaan": "Best-fit memilih hole terbesar yang tersedia.",
        "pilihan": ["Benar", "Salah"],
        "jawaban": "Salah",
    },
    {
        "pertanyaan": "Pemadatan (compaction) digunakan untuk mengatasi fragmentasi eksternal.",
        "pilihan": ["Benar", "Salah"],
        "jawaban": "Benar",
    },
    {
        "pertanyaan": "Blok berukuran tetap di memori fisik pada paging disebut...",
        "pilihan": ["Page", "Frame", "Segment", "Offset"],
        "jawaban": "Frame",
    },
    {
        "pertanyaan": "Apa fungsi TLB dalam paging?",
        "pilihan": ["Cache page-frame", "Menyimpan data", "Mengolah angka", "Mencetak dokumen"],
        "jawaban": "Cache page-frame",
    },
    {
        "pertanyaan": "Bagian alamat logika yang menunjukkan nomor halaman disebut...",
        "pilihan": ["Page number", "Offset", "Frame", "Segment"],
        "jawaban": "Page number",
    },
    {
        "pertanyaan": "Rumus alamat fisik pada paging adalah...",
        "pilihan": ["(frame × ukuran page) + offset", "base + offset", "relokasi + logika", "page + frame"],
        "jawaban": "(frame × ukuran page) + offset",
    },
    {
        "pertanyaan": "Segmentasi membagi program berdasarkan...",
        "pilihan": ["Bagian logis", "Ukuran tetap", "Waktu akses", "Alamat fisik"],
        "jawaban": "Bagian logis",
    },
]


# ====== SOAL LATIHAN DASAR (untuk Rendah) ======
SOAL_LATIHAN_DASAR = [
    {
        "pertanyaan": "Memori utama komputer disebut...",
        "pilihan": ["RAM", "ROM", "CPU", "Harddisk"],
        "jawaban": "RAM",
    },
    {
        "pertanyaan": "Alamat yang dibuat CPU disebut...",
        "pilihan": ["Alamat logika", "Alamat fisik", "Alamat absolut", "Alamat relatif"],
        "jawaban": "Alamat logika",
    },
    {
        "pertanyaan": "Strategi alokasi yang memilih hole pertama yang cukup adalah...",
        "pilihan": ["First-fit", "Best-fit", "Worst-fit", "Next-fit"],
        "jawaban": "First-fit",
    },
    {
        "pertanyaan": "Memori yang bersifat volatil (hilang saat mati) adalah...",
        "pilihan": ["RAM", "ROM", "Harddisk", "Flashdisk"],
        "jawaban": "RAM",
    },
    {
        "pertanyaan": "Teknik membagi memori menjadi blok berukuran tetap disebut...",
        "pilihan": ["Paging", "Segmentasi", "Swapping", "Overlay"],
        "jawaban": "Paging",
    },
]


# ====== SOAL LATIHAN TAMBAHAN (untuk Sedang) ======
SOAL_LATIHAN_TAMBAHAN = [
    {
        "pertanyaan": "Fragmentasi yang terjadi karena memori terpencar disebut...",
        "pilihan": ["Internal", "Eksternal", "Logika", "Fisik"],
        "jawaban": "Eksternal",
    },
    {
        "pertanyaan": "Algoritma yang memilih hole terkecil yang cukup adalah...",
        "pilihan": ["First-fit", "Best-fit", "Worst-fit", "Next-fit"],
        "jawaban": "Best-fit",
    },
    {
        "pertanyaan": "Bagian alamat logika yang menunjukkan nomor halaman disebut...",
        "pilihan": ["Page number", "Offset", "Frame", "Segment"],
        "jawaban": "Page number",
    },
    {
        "pertanyaan": "Proses memindahkan proses sementara ke disk disebut...",
        "pilihan": ["Swapping", "Paging", "Segmentasi", "Compaction"],
        "jawaban": "Swapping",
    },
    {
        "pertanyaan": "Teknik yang memungkinkan sebagian disk jadi pendukung RAM disebut...",
        "pilihan": ["Virtual memory", "Cache", "Register", "ROM"],
        "jawaban": "Virtual memory",
    },
]


# ====== SOAL TANTANGAN (untuk Tinggi) ======
SOAL_TANTANGAN = [
    {
        "pertanyaan": "Pada two-level paging 32-bit, komponen alamat logika terdiri dari...",
        "pilihan": ["p1, p2, d", "p, d", "s, d", "base, limit"],
        "jawaban": "p1, p2, d",
    },
    {
        "pertanyaan": "Apa keuntungan shared page?",
        "pilihan": ["Hemat RAM dan disk", "Mempercepat CPU", "Menambah kapasitas RAM", "Menghapus page table"],
        "jawaban": "Hemat RAM dan disk",
    },
    {
        "pertanyaan": "Bit valid-invalid pada page table berfungsi untuk...",
        "pilihan": ["Menandai halaman sah atau tidak", "Menghitung offset", "Menyimpan data", "Mengatur cache"],
        "jawaban": "Menandai halaman sah atau tidak",
    },
    {
        "pertanyaan": "Segmentasi dengan paging menggabungkan...",
        "pilihan": ["Pandangan logis dan bebas fragmentasi eksternal", "RAM dan ROM", "CPU dan GPU", "Disk dan cache"],
        "jawaban": "Pandangan logis dan bebas fragmentasi eksternal",
    },
    {
        "pertanyaan": "Page fault terjadi ketika...",
        "pilihan": ["Halaman tidak ada di RAM", "CPU terlalu cepat", "Disk penuh", "Cache penuh"],
        "jawaban": "Halaman tidak ada di RAM",
    },
]