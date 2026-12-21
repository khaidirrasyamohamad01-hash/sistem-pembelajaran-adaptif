## Paging

> **Tujuan:** Memahami konsep paging, page table, TLB, proteksi memori, multilevel paging, dan shared page.

## 1. Konsep Dasar Paging

Paging adalah teknik manajemen memori yang memungkinkan proses ditempatkan pada memori fisik yang **tidak berurutan**. Berbeda dengan alokasi berurutan yang menuntut satu blok utuh, paging membagi memori menjadi blok-blok berukuran tetap sehingga proses bisa tersebar di beberapa lokasi — tidak harus bersebelahan.

Memori fisik dibagi menjadi blok berukuran tetap yang disebut **frame**. Memori logika (ruang alamat proses) dibagi menjadi blok berukuran sama yang disebut **page**. Ukuran page dan frame selalu sama — biasanya 4 KB, 8 KB, atau 16 KB, tergantung arsitektur. Setiap page dipetakan ke satu frame melalui **page table**.

Analogi yang mudah dipahami: buku difotokopi per halaman lalu disimpan di loker yang terpisah. Setiap halaman (page) bisa berada di loker (frame) mana saja — tidak harus berurutan. Daftar isi loker — page table — memberi tahu halaman mana ada di loker mana. Dengan cara ini, buku bisa disimpan walau loker yang tersedia tidak berurutan.

Alamat logika dalam paging terdiri dari dua bagian: **page number (p)** dan **page offset (d)**. Page number menunjukkan nomor halaman, sedangkan offset menunjukkan posisi di dalam halaman tersebut. Ukuran page merupakan pangkat dua — misalnya 512 sampai 8192 byte pada arsitektur klasik — sehingga pemisahan p dan d bisa dilakukan dengan operasi bit.

Rumus untuk menghitung alamat fisik: pertama, cari page number dengan membagi alamat logika dengan ukuran page (DIV). Kedua, cari offset dengan sisa pembagian (MOD). Ketiga, lihat page table untuk mendapatkan nomor frame. Terakhir, alamat fisik = (nomor frame × ukuran page) + offset.

<svg viewBox="0 0 580 200" xmlns="http://www.w3.org/2000/svg" style="width:100%; max-width:580px; display:block; margin:16px auto;">
  <rect x="20" y="80" width="70" height="40" rx="6" fill="#f8fafc" stroke="#2563eb" stroke-width="1.5"/>
  <text x="55" y="105" text-anchor="middle" font-size="11" fill="#0f172a" font-family="sans-serif">CPU</text>
  <rect x="120" y="80" width="40" height="40" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="140" y="105" text-anchor="middle" font-size="11" fill="#2563eb" font-family="sans-serif">p</text>
  <rect x="160" y="80" width="40" height="40" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="180" y="105" text-anchor="middle" font-size="11" fill="#2563eb" font-family="sans-serif">d</text>
  <text x="160" y="70" text-anchor="middle" font-size="10" fill="#64748b" font-family="sans-serif">alamat logika</text>
  <line x1="140" y1="120" x2="140" y2="150" stroke="#2563eb" stroke-width="1.5" marker-end="url(#p1)"/>
  <rect x="100" y="150" width="80" height="40" rx="6" fill="#fef3c7" stroke="#d97706" stroke-width="1.5"/>
  <text x="140" y="175" text-anchor="middle" font-size="10" fill="#92400e" font-family="sans-serif">Page table</text>
  <line x1="180" y1="170" x2="260" y2="170" stroke="#d97706" stroke-width="1.5" marker-end="url(#p2)"/>
  <rect x="260" y="150" width="70" height="40" rx="6" fill="#fef3c7" stroke="#d97706" stroke-width="1.5"/>
  <text x="295" y="175" text-anchor="middle" font-size="11" fill="#92400e" font-family="sans-serif">Frame</text>
  <line x1="330" y1="170" x2="400" y2="170" stroke="#2563eb" stroke-width="1.5" marker-end="url(#p1)"/>
  <rect x="400" y="80" width="60" height="40" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="430" y="105" text-anchor="middle" font-size="11" fill="#2563eb" font-family="sans-serif">f</text>
  <rect x="460" y="80" width="60" height="40" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="490" y="105" text-anchor="middle" font-size="11" fill="#2563eb" font-family="sans-serif">d</text>
  <text x="460" y="70" text-anchor="middle" font-size="10" fill="#64748b" font-family="sans-serif">alamat fisik</text>
  <defs>
    <marker id="p1" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#2563eb"/></marker>
    <marker id="p2" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#d97706"/></marker>
  </defs>
</svg>

Contoh perhitungan: ukuran page 4 byte, page table 0→5, 1→6, 2→1, 3→2. Alamat logika 2 — page 0, offset 2, frame 5 — alamat fisik 5×4+2 = 22. Alamat logika 4 — page 1, offset 0, frame 6 — alamat fisik 6×4+0 = 24. Alamat logika 9 — page 2, offset 1, frame 1 — alamat fisik 1×4+1 = 5. Alamat logika 15 — page 3, offset 3, frame 2 — alamat fisik 2×4+3 = 11.

Yang perlu diingat: paging tidak menimbulkan fragmentasi eksternal — karena proses bisa ditempatkan di frame mana saja — tetapi masih bisa menimbulkan fragmentasi internal pada frame terakhir. Contohnya proses 10 KB dengan page 4 KB membutuhkan 3 frame (12 KB), sehingga 2 KB terbuang di frame terakhir. Ini karena ukuran proses tidak selalu kelipatan ukuran page.

Sistem operasi mencatat frame yang terpakai dan kosong dalam frame table — tabel terpisah dari page table. Frame table digunakan untuk mengetahui frame mana yang masih kosong saat akan mengalokasikan proses baru.

## 2. Implementasi Page Table dan TLB

Page table bisa diimplementasikan dengan beberapa cara. Pertama, menggunakan register khusus — sangat cepat, tetapi hanya cocok untuk tabel kecil karena jumlah register terbatas. Kedua, menggunakan memori utama dengan PTBR (Page Table Base Register) — bisa menampung tabel besar, tetapi setiap akses data memerlukan dua kali akses memori: satu untuk membaca page table, satu untuk membaca data. Ketiga, menggunakan TLB (Translation Look-aside Buffer) — cache kecil dan cepat yang berisi pasangan page-frame yang sering dipakai.

TLB adalah cache khusus yang menyimpan entri page table yang baru diakses. Ketika CPU mengakses alamat logika, TLB dicek terlebih dahulu. Jika entri ditemukan — TLB hit — frame langsung didapat tanpa membaca page table di memori. Jika tidak ditemukan — TLB miss — page table di memori harus dibaca. Semakin tinggi hit ratio, semakin cepat rata-rata akses memori.

<svg viewBox="0 0 560 200" xmlns="http://www.w3.org/2000/svg" style="width:100%; max-width:560px; display:block; margin:16px auto;">
  <rect x="15" y="75" width="70" height="50" rx="6" fill="#f8fafc" stroke="#2563eb" stroke-width="1.5"/>
  <text x="50" y="105" text-anchor="middle" font-size="11" fill="#0f172a" font-family="sans-serif">CPU</text>
  <rect x="110" y="75" width="40" height="50" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="130" y="105" text-anchor="middle" font-size="11" fill="#2563eb" font-family="sans-serif">p</text>
  <rect x="150" y="75" width="40" height="50" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="170" y="105" text-anchor="middle" font-size="11" fill="#2563eb" font-family="sans-serif">d</text>
  <line x1="130" y1="125" x2="130" y2="150" stroke="#10b981" stroke-width="1.5" marker-end="url(#p3)"/>
  <rect x="100" y="150" width="80" height="40" rx="6" fill="#dcfce7" stroke="#16a34a" stroke-width="1.5"/>
  <text x="140" y="175" text-anchor="middle" font-size="10" fill="#166534" font-family="sans-serif">TLB</text>
  <line x1="180" y1="170" x2="260" y2="170" stroke="#10b981" stroke-width="1.5" marker-end="url(#p3)"/>
  <text x="220" y="160" text-anchor="middle" font-size="9" fill="#166534" font-family="sans-serif">TLB hit</text>
  <line x1="130" y1="125" x2="130" y2="200" stroke="#d97706" stroke-width="1.5" marker-end="url(#p4)"/>
  <text x="155" y="145" font-size="9" fill="#d97706" font-family="sans-serif">TLB miss</text>
  <rect x="100" y="200" width="80" height="35" rx="6" fill="#fef3c7" stroke="#d97706" stroke-width="1.5"/>
  <text x="140" y="222" text-anchor="middle" font-size="10" fill="#92400e" font-family="sans-serif">Page table</text>
  <line x1="180" y1="218" x2="260" y2="218" stroke="#d97706" stroke-width="1.5" marker-end="url(#p2)"/>
  <line x1="330" y1="170" x2="400" y2="170" stroke="#2563eb" stroke-width="1.5" marker-end="url(#p1)"/>
  <rect x="400" y="75" width="60" height="50" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="430" y="105" text-anchor="middle" font-size="11" fill="#2563eb" font-family="sans-serif">f</text>
  <rect x="460" y="75" width="60" height="50" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="490" y="105" text-anchor="middle" font-size="11" fill="#2563eb" font-family="sans-serif">d</text>
  <text x="460" y="65" text-anchor="middle" font-size="10" fill="#64748b" font-family="sans-serif">alamat fisik</text>
  <defs>
    <marker id="p3" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#10b981"/></marker>
    <marker id="p4" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#d97706"/></marker>
  </defs>
</svg>

Contoh Effective Access Time (EAT): jika mencari di TLB memerlukan 20 ns, akses memori 100 ns, dan hit ratio 80%, maka untuk hit: 20 + 100 = 120 ns; untuk miss: 20 + 100 + 100 = 220 ns (karena harus membaca page table lalu data). EAT = (0,8 × 120) + (0,2 × 220) = 96 + 44 = 140 ns. Semakin tinggi hit ratio, semakin dekat EAT ke 120 ns.

## 3. Proteksi Memori

Page table dapat diberi bit proteksi untuk mengatur hak akses setiap halaman. Bit read-only berarti halaman hanya boleh dibaca, sedangkan read-write berarti halaman boleh dibaca dan ditulis. Selain itu, ada bit valid-invalid: valid berarti halaman termasuk ruang alamat proses — boleh diakses; invalid berarti akses tidak sah — akan memicu trap.

Dengan bit proteksi ini, sistem operasi bisa melindungi kode program dari modifikasi yang tidak diinginkan. Misalnya, segmen kode biasanya read-only — jika proses mencoba menulis ke kode, akan trap. Segmen data read-write — boleh diubah. Bit valid-invalid mencegah proses mengakses halaman yang bukan miliknya — misalnya halaman yang belum dialokasikan atau milik proses lain.

## 4. Multilevel Paging

Pada alamat 32 bit dengan ukuran page 4 KB, page table berisi sekitar 1 juta entri — terlalu besar untuk disimpan di satu tabel. Solusinya adalah multilevel paging — page table dipecah menjadi beberapa tingkat. Pada two-level paging, alamat logika dibagi menjadi tiga bagian: p1 = 10 bit (tabel luar / outer page table), p2 = 10 bit (tabel dalam / inner page table), dan d = 12 bit (offset).

Dengan two-level paging, tabel dalam tidak perlu dimuat semua — hanya tabel yang dipakai yang dimuat. Ini menghemat memori. Sistem 64 bit memerlukan tingkat yang lebih banyak — biasanya 3 sampai 4 level — karena ruang alamatnya jauh lebih besar.

## 5. Shared Page

Kode yang hanya dibaca — misalnya editor teks atau compiler — cukup disimpan satu salinan dan dipakai bersama oleh banyak proses. Data pribadi tiap proses tetap dipisahkan. Dua proses dapat berbagi halaman yang sama jika page table-nya menunjuk ke frame yang sama.

Contohnya library libc di Linux — dipakai bersama oleh banyak program. Satu salinan di memori, banyak proses yang mengaksesnya. Ini menghemat RAM dan disk. Yang penting, data pribadi tiap proses — variabel, stack, heap — tetap di halaman terpisah, sehingga tidak saling mengganggu.

## 6. Ringkasan

Paging membagi memori fisik menjadi frame dan memori logika menjadi page berukuran sama. Alamat logika terdiri dari page number dan offset — alamat fisik dihitung dari nomor frame dikali ukuran page ditambah offset. Page table mencatat pemetaan page ke frame. TLB adalah cache page-frame untuk mempercepat akses. Proteksi memori menggunakan bit read-only/read-write dan valid-invalid. Multilevel paging mengatasi page table yang terlalu besar. Shared page memungkinkan kode yang sama dipakai banyak proses.