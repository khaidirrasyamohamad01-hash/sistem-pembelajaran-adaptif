## Evaluasi Akhir — Manajemen Memori

> **Tujuan:** Menguji pemahamanmu tentang seluruh materi Manajemen Memori — dari dasar memori, alokasi berurutan, paging, segmentasi, hingga virtual memory.

## Petunjuk

Kerjakan soal berikut tanpa melihat materi. Evaluasi ini terdiri dari tiga bagian: **A. Esai** (10 soal), **B. Isian Singkat** (10 soal), dan **C. Benar/Salah** (5 soal). Studi kasus interaktif dikerjakan langsung di halaman ini (bagian atas). Setelah selesai, cocokkan jawabanmu dengan pembahasan di bagian akhir.

## A. Esai (10 soal)

**1.** Jelaskan fungsi manajemen memori dalam sistem operasi. Sebutkan tiga tugas utama sistem operasi terkait memori.

**2.** Jelaskan perbedaan alamat logika dan alamat fisik. Berikan contoh perhitungan MMU.

**3.** Sebutkan tiga strategi alokasi memori berurutan (first-fit, best-fit, worst-fit) dan jelaskan cara kerjanya masing-masing.

**4.** Jelaskan perbedaan fragmentasi internal dan eksternal. Berikan contoh konkret untuk masing-masing.

**5.** Jelaskan cara kerja paging dalam pemetaan alamat — dari alamat logika hingga alamat fisik.

**6.** Jelaskan perbedaan paging dan segmentasi. Sebutkan kelebihan dan kekurangan masing-masing.

**7.** Apa yang dimaksud virtual memory? Jelaskan bagaimana virtual memory memungkinkan program yang lebih besar dari RAM tetap berjalan.

**8.** Sebutkan komponen yang menyusun segment table dan jelaskan fungsinya masing-masing.

**9.** Jelaskan fungsi TLB dalam paging. Bagaimana TLB mempengaruhi Effective Access Time (EAT)?

**10.** Jelaskan proses swapping — kapan terjadi, apa yang dipindahkan, dan bagaimana prosesnya.

## B. Isian Singkat (10 soal)

**1.** Memori utama komputer disebut ______.

**2.** Perangkat keras yang mengubah alamat logika menjadi alamat fisik adalah ______.

**3.** Register yang menyimpan alamat fisik terkecil pada single partition allocation adalah ______.

**4.** Strategi alokasi memori yang memilih hole pertama yang cukup adalah ______.

**5.** Fragmentasi yang terjadi karena memori kosong terpencar disebut ______.

**6.** Teknik menggabungkan hole kecil menjadi hole besar dengan memindahkan proses disebut ______.

**7.** Blok berukuran tetap di memori fisik pada paging disebut ______.

**8.** Rumus alamat fisik pada paging adalah ______.

**9.** Cache kecil yang menyimpan pasangan page-frame disebut ______.

**10.** Perintah Linux untuk melihat penggunaan memori adalah ______.

## C. Benar atau Salah (5 soal)

**1.** Program harus berada di memori utama agar dapat dieksekusi oleh CPU. — **Benar / Salah**

**2.** Alamat fisik dibuat langsung oleh program pengguna. — **Benar / Salah**

**3.** Best-fit memilih hole terbesar yang tersedia. — **Benar / Salah**

**4.** Pemadatan (compaction) digunakan untuk mengatasi fragmentasi eksternal. — **Benar / Salah**

**5.** Segmentasi membagi program berdasarkan ukuran tetap — sama seperti paging. — **Benar / Salah**

## Pembahasan A — Esai

**1.** Manajemen memori adalah tugas sistem operasi untuk mencatat bagian memori yang terpakai dan kosong, memberi memori kepada proses, melindunginya, dan mengambilnya kembali saat proses selesai. Tiga tugas utama: mengalokasikan memori kepada proses, melindungi memori antar proses, dan mengelola swap ketika memori fisik tidak mencukupi.

**2.** Alamat logika dibuat CPU dan dilihat program — berada di ruang alamat proses. Alamat fisik adalah hasil pemetaan oleh MMU — lokasi nyata di RAM, tidak dilihat program. Contoh: register relokasi 14000, alamat logika 346 → alamat fisik = 14000 + 346 = 14346.

**3.** First-fit memilih hole pertama yang cukup — cepat tetapi bisa meninggalkan hole kecil. Best-fit memilih hole terkecil yang cukup — efisien tetapi harus memeriksa semua hole. Worst-fit memilih hole terbesar yang cukup — sisa hole besar tetapi boros.

**4.** Fragmentasi eksternal terjadi ketika total memori kosong cukup tetapi terpencar — misalnya hole 100K dan 150K, proses minta 200K. Fragmentasi internal terjadi ketika memori yang diberikan lebih besar dari yang diminta — misalnya diminta 18.462 byte, diberi 18.464 byte, sisa 2 byte terbuang.

**5.** Alamat logika terdiri dari page number (p) dan offset (d). p = alamat logika DIV ukuran page; d = alamat logika MOD ukuran page. Page table mencatat page mana berada di frame mana. Alamat fisik = (nomor frame × ukuran page) + offset.

**6.** Paging membagi memori berdasarkan ukuran tetap — page dan frame — tanpa memperhatikan isi program. Segmentasi membagi berdasarkan bagian logis — sesuai pandangan programmer — dengan ukuran bervariasi. Paging tidak menimbulkan fragmentasi eksternal tetapi bisa internal; segmentasi sebaliknya. Paging lebih teratur, segmentasi lebih alami bagi programmer.

**7.** Virtual memory adalah teknik yang memungkinkan sistem operasi menggunakan sebagian ruang disk sebagai pendukung memori utama. Program yang lebih besar dari RAM tetap bisa berjalan karena halaman yang tidak aktif dipindah ke disk (swap), dan halaman yang dibutuhkan dimuat kembali ke RAM (page in). Proses ini transparan bagi program.

**8.** Segment table menyimpan dua komponen: base — alamat fisik awal segmen — dan limit — panjang segmen. Base menunjukkan di mana segmen dimulai di memori fisik; limit menunjukkan batas offset yang valid. STBR menunjukkan lokasi tabel segmen; STLR menyimpan jumlah segmen.

**9.** TLB adalah cache kecil dan cepat yang berisi pasangan page-frame yang sering dipakai. Ketika CPU mengakses alamat logika, TLB dicek dulu — jika hit, frame langsung didapat tanpa membaca page table di memori. Jika miss, page table di memori harus dibaca. Semakin tinggi hit ratio, semakin cepat EAT — semakin dekat ke waktu akses TLB + memori.

**10.** Swapping adalah memindahkan proses sementara dari memori ke backing store (disk cepat), lalu mengembalikannya. Swap out = keluar dari memori; swap in = masuk ke memori. Terjadi ketika memori fisik tidak mencukupi — proses yang tidak aktif dipindah ke disk agar proses lain bisa berjalan. Pada round-robin, proses yang habis quantum-nya dapat ditukar; pada penjadwalan prioritas, proses berprioritas rendah dikeluarkan.

## Pembahasan B — Isian Singkat

**1.** RAM  
**2.** MMU  
**3.** Register relokasi  
**4.** First-fit  
**5.** Fragmentasi eksternal  
**6.** Compaction (pemadatan)  
**7.** Frame  
**8.** (frame × ukuran page) + offset  
**9.** TLB  
**10.** free -h

## Pembahasan C — Benar/Salah

**1.** Benar — program harus berada di memori agar bisa diambil instruksinya oleh CPU.

**2.** Salah — alamat fisik dihasilkan oleh MMU, bukan dibuat langsung oleh program. Program hanya melihat alamat logika.

**3.** Salah — best-fit memilih hole terkecil yang cukup. Worst-fit yang memilih hole terbesar.

**4.** Benar — compaction menggabungkan hole-hole kecil menjadi satu hole besar dengan memindahkan proses.

**5.** Salah — segmentasi membagi program berdasarkan bagian logis (program utama, fungsi, stack, data), bukan ukuran tetap.

## Ringkasan Kunci

| Bagian | Jumlah | Kunci |
|---|---|---|
| A — Esai | 10 | Lihat pembahasan |
| B — Isian singkat | 10 | RAM, MMU, relokasi, first-fit, eksternal, compaction, frame, rumus, TLB, free -h |
| C — Benar/salah | 5 | B, S, S, B, S |

## Cara Menilai

Bagian A: setiap esai dinilai berdasarkan kelengkapan penjelasan — total 100 poin. Bagian B: setiap isian benar bernilai 10 poin — total 100 poin. Bagian C: setiap benar/salah benar bernilai 20 poin — total 100 poin. Nilai akhir = rata-rata dari ketiga bagian.