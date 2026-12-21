## Materi Lanjutan — Manajemen Memori

> **Tujuan:** Memahami pendalaman manajemen memori — multilevel paging, shared page, proteksi memori, segmentasi dengan paging, dan studi kasus Linux/Windows.

Materi ini untuk siswa dengan tingkat kemampuan **Tinggi**. Isinya pendalaman dari topik yang sudah dipelajari — bukan materi baru, melainkan perluasan konsep paging, segmentasi, dan virtual memory.

## 1. Multilevel Paging

Pada sistem 32-bit dengan ukuran page 4 KB, page table berisi sekitar 1 juta entri — satu entri untuk setiap page di ruang alamat proses. Jika disimpan dalam satu tabel besar, ukurannya terlalu besar — sekitar 4 MB per proses. Ini tidak efisien, apalagi jika banyak proses berjalan bersamaan.

Solusinya adalah **two-level paging** — page table dipecah menjadi dua tingkat. Alamat logika dibagi menjadi tiga bagian: p1 = 10 bit untuk tabel luar (outer page table), p2 = 10 bit untuk tabel dalam (inner page table), dan d = 12 bit untuk offset. Dengan pembagian ini, tabel dalam tidak perlu dimuat semua — hanya tabel yang dipakai yang dimuat. Ini menghemat memori secara signifikan.

<svg viewBox="0 0 560 180" xmlns="http://www.w3.org/2000/svg" style="width:100%; max-width:560px; display:block; margin:16px auto;">
  <rect x="20" y="20" width="120" height="40" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="80" y="45" text-anchor="middle" font-size="11" fill="#2563eb" font-family="sans-serif">p1 (10 bit)</text>
  <rect x="140" y="20" width="120" height="40" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="200" y="45" text-anchor="middle" font-size="11" fill="#2563eb" font-family="sans-serif">p2 (10 bit)</text>
  <rect x="260" y="20" width="120" height="40" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="320" y="45" text-anchor="middle" font-size="11" fill="#2563eb" font-family="sans-serif">d (12 bit)</text>
  <text x="200" y="15" text-anchor="middle" font-size="10" fill="#64748b" font-family="sans-serif">alamat logika 32-bit</text>
  <line x1="80" y1="60" x2="80" y2="95" stroke="#d97706" stroke-width="1.5" marker-end="url(#m1)"/>
  <rect x="20" y="95" width="120" height="40" fill="#fef3c7" stroke="#d97706" stroke-width="1.5"/>
  <text x="80" y="120" text-anchor="middle" font-size="10" fill="#92400e" font-family="sans-serif">Outer table</text>
  <line x1="140" y1="115" x2="200" y2="115" stroke="#d97706" stroke-width="1.5" marker-end="url(#m1)"/>
  <rect x="200" y="95" width="120" height="40" fill="#fef3c7" stroke="#d97706" stroke-width="1.5"/>
  <text x="260" y="120" text-anchor="middle" font-size="10" fill="#92400e" font-family="sans-serif">Inner table</text>
  <line x1="320" y1="115" x2="380" y2="115" stroke="#2563eb" stroke-width="1.5" marker-end="url(#m1)"/>
  <rect x="380" y="95" width="80" height="40" fill="#dcfce7" stroke="#16a34a" stroke-width="1.5"/>
  <text x="420" y="120" text-anchor="middle" font-size="10" fill="#166534" font-family="sans-serif">Frame</text>
  <defs>
    <marker id="m1" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#2563eb"/></marker>
  </defs>
</svg>

Sistem 64-bit memerlukan tingkat yang lebih banyak — biasanya 3 sampai 4 level — karena ruang alamatnya jauh lebih besar. Semakin banyak level, semakin hemat memori tetapi semakin banyak akses memori yang dibutuhkan untuk menerjemahkan alamat — ini trade-off yang harus dipertimbangkan sistem operasi.

## 2. Shared Page

Kode yang hanya dibaca — misalnya editor teks, compiler, atau library — cukup disimpan satu salinan dan dipakai bersama oleh banyak proses. Data pribadi tiap proses tetap dipisahkan — variabel, stack, heap tetap di halaman terpisah.

Dua proses dapat berbagi halaman yang sama jika page table-nya menunjuk ke frame yang sama. Contohnya library `libc` di Linux — dipakai bersama oleh banyak program. Satu salinan di memori, banyak proses yang mengaksesnya — hemat RAM dan hemat disk. Yang penting, proses tidak bisa saling memodifikasi data pribadi masing-masing karena data pribadi ada di halaman terpisah.

<svg viewBox="0 0 560 180" xmlns="http://www.w3.org/2000/svg" style="width:100%; max-width:560px; display:block; margin:16px auto;">
  <text x="80" y="20" text-anchor="middle" font-size="10" fill="#0f172a" font-family="sans-serif">Proses 1</text>
  <rect x="20" y="30" width="120" height="30" fill="#dbeafe" stroke="#2563eb" stroke-width="1"/>
  <text x="80" y="50" text-anchor="middle" font-size="9" fill="#2563eb" font-family="sans-serif">page kode</text>
  <rect x="20" y="60" width="120" height="30" fill="#fef3c7" stroke="#d97706" stroke-width="1"/>
  <text x="80" y="80" text-anchor="middle" font-size="9" fill="#92400e" font-family="sans-serif">page data</text>
  <text x="80" y="120" text-anchor="middle" font-size="10" fill="#0f172a" font-family="sans-serif">Proses 2</text>
  <rect x="20" y="130" width="120" height="30" fill="#dbeafe" stroke="#2563eb" stroke-width="1"/>
  <text x="80" y="150" text-anchor="middle" font-size="9" fill="#2563eb" font-family="sans-serif">page kode</text>
  <rect x="20" y="160" width="120" height="30" fill="#fef3c7" stroke="#d97706" stroke-width="1"/>
  <text x="80" y="180" text-anchor="middle" font-size="9" fill="#92400e" font-family="sans-serif">page data</text>
  <line x1="140" y1="45" x2="260" y2="45" stroke="#2563eb" stroke-width="1.5" marker-end="url(#m2)"/>
  <line x1="140" y1="145" x2="260" y2="45" stroke="#2563eb" stroke-width="1.5" marker-end="url(#m2)"/>
  <rect x="260" y="30" width="140" height="30" fill="#dcfce7" stroke="#16a34a" stroke-width="1.5"/>
  <text x="330" y="50" text-anchor="middle" font-size="9" fill="#166534" font-family="sans-serif">frame kode bersama</text>
  <line x1="140" y1="75" x2="260" y2="90" stroke="#d97706" stroke-width="1.5" marker-end="url(#m3)"/>
  <line x1="140" y1="175" x2="260" y2="110" stroke="#d97706" stroke-width="1.5" marker-end="url(#m3)"/>
  <rect x="260" y="75" width="140" height="30" fill="#fee2e2" stroke="#dc2626" stroke-width="1.5"/>
  <text x="330" y="95" text-anchor="middle" font-size="9" fill="#991b1b" font-family="sans-serif">frame data P1</text>
  <rect x="260" y="110" width="140" height="30" fill="#fee2e2" stroke="#dc2626" stroke-width="1.5"/>
  <text x="330" y="130" text-anchor="middle" font-size="9" fill="#991b1b" font-family="sans-serif">frame data P2</text>
  <defs>
    <marker id="m2" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#2563eb"/></marker>
    <marker id="m3" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#d97706"/></marker>
  </defs>
</svg>

## 3. Proteksi Memori

Page table dapat diberi bit proteksi untuk mengatur hak akses setiap halaman. Bit read-only berarti halaman hanya boleh dibaca — jika proses mencoba menulis, akan trap. Bit read-write berarti halaman boleh dibaca dan ditulis. Bit execute-only — halaman hanya boleh dieksekusi — cocok untuk kode program.

Selain bit proteksi, ada bit valid-invalid. Valid berarti halaman termasuk ruang alamat proses — boleh diakses. Invalid berarti akses tidak sah — akan memicu trap. Dengan bit valid-invalid, sistem operasi mencegah proses mengakses halaman yang belum dialokasikan atau milik proses lain.

Tujuan proteksi memori adalah mencegah proses lain mengakses memori yang bukan miliknya. Tanpa proteksi, satu proses bisa merusak data proses lain — menyebabkan sistem tidak stabil. Dengan proteksi, setiap proses terisolasi — hanya bisa mengakses ruang alamatnya sendiri.

## 4. Segmentasi dengan Paging

Segmentasi dan paging dapat digabung — pendekatan ini disebut segmentasi dengan paging. Setiap segmen dibagi menjadi beberapa page. Segment table menunjuk ke page table — tidak langsung ke frame. Alamat logika terdiri dari tiga bagian: segmen, page, dan offset.

Dengan segmentasi dengan paging, programmer tetap melihat pandangan logis segmentasi — program terbagi menjadi segmen-segmen — tetapi di bawahnya, setiap segmen dikelola dengan paging — sehingga tidak ada fragmentasi eksternal. Pendekatan ini menggabungkan kelebihan keduanya: pandangan logis segmentasi dan kebebasan fragmentasi eksternal paging.

## 5. Studi Kasus: Manajemen Memori di Linux

Linux menggunakan virtual memory dengan paging. Setiap proses memiliki ruang alamat virtual sendiri — tidak saling mengganggu. Halaman yang tidak aktif dapat dipindah ke disk melalui swap — sehingga proses lain bisa memakai RAM. Page fault terjadi ketika halaman yang dibutuhkan tidak ada di RAM — sistem memuat dari disk.

<svg viewBox="0 0 540 140" xmlns="http://www.w3.org/2000/svg" style="width:100%; max-width:540px; display:block; margin:16px auto;">
  <rect x="20" y="20" width="160" height="100" rx="6" fill="#f8fafc" stroke="#2563eb" stroke-width="1.5"/>
  <text x="100" y="45" text-anchor="middle" font-size="10" fill="#0f172a" font-family="sans-serif">Ruang alamat virtual</text>
  <text x="100" y="65" text-anchor="middle" font-size="9" fill="#64748b" font-family="sans-serif">halaman aktif di RAM</text>
  <rect x="360" y="20" width="160" height="100" rx="6" fill="#f8fafc" stroke="#2563eb" stroke-width="1.5"/>
  <text x="440" y="45" text-anchor="middle" font-size="10" fill="#0f172a" font-family="sans-serif">Swap (disk)</text>
  <text x="440" y="65" text-anchor="middle" font-size="9" fill="#64748b" font-family="sans-serif">halaman tidak aktif</text>
  <line x1="180" y1="70" x2="360" y2="70" stroke="#d97706" stroke-width="1.5" marker-end="url(#m4)"/>
  <text x="270" y="60" text-anchor="middle" font-size="9" fill="#d97706" font-family="sans-serif">swap out</text>
  <line x1="360" y1="100" x2="180" y2="100" stroke="#10b981" stroke-width="1.5" marker-end="url(#m5)"/>
  <text x="270" y="120" text-anchor="middle" font-size="9" fill="#10b981" font-family="sans-serif">page in</text>
  <defs>
    <marker id="m4" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#d97706"/></marker>
    <marker id="m5" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#10b981"/></marker>
  </defs>
</svg>

Perintah untuk memantau memori di Linux: `free -h` menampilkan ringkasan memori — total, used, free, buff/cache, available. `cat /proc/meminfo` menampilkan informasi detail memori. `top` menampilkan daftar proses dan penggunaan memori masing-masing.

## 6. Studi Kasus: Manajemen Memori di Windows

Windows menggunakan demand paging — halaman dimuat saat dibutuhkan. Working set adalah kumpulan halaman yang sedang aktif dipakai proses. Task Manager → Performance → Memory menunjukkan total RAM, terpakai, tersedia, kecepatan, dan slot terpakai.

Di Windows, setiap proses juga memiliki ruang alamat virtual sendiri. Halaman yang tidak aktif dapat dipindah ke page file — padanan swap di Linux. Page fault terjadi ketika halaman yang dibutuhkan tidak ada di RAM — sistem memuat dari page file.

## 7. Perbandingan Linux dan Windows

| Aspek | Linux | Windows |
|---|---|---|
| Teknik paging | Paging + virtual memory | Demand paging |
| Swap | Swap space (partisi/file) | Page file |
| Alat pantau | free, top, /proc/meminfo | Task Manager |
| Working set | Aktif di RAM | Kumpulan halaman aktif |

## 8. Ringkasan

Multilevel paging memecah page table menjadi beberapa tingkat untuk menghemat memori — two-level paging pada 32-bit: p1, p2, d. Shared page memungkinkan satu salinan kode dipakai banyak proses — hemat RAM dan disk. Proteksi memori menggunakan bit read-only/read-write/execute-only dan valid-invalid — mencegah akses tidak sah. Segmentasi dengan paging menggabungkan pandangan logis segmentasi dan kebebasan fragmentasi eksternal paging. Linux dan Windows sama-sama menggunakan virtual memory dengan paging — swap di Linux, page file di Windows.

## 9. Latihan

Jelaskan mengapa multilevel paging menghemat memori — kaitkan dengan tabel dalam yang tidak perlu dimuat semua.

Apa keuntungan shared page? Jelaskan dengan contoh library.

Apa perbedaan bit proteksi read-only dan execute-only? Kapan masing-masing dipakai?

Jelaskan bagaimana segmentasi dengan paging menggabungkan kelebihan keduanya.

Apa itu page fault? Bagaimana sistem operasi menanganinya?