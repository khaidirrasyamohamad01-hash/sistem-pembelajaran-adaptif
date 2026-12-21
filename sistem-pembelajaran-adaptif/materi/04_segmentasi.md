## Segmentasi

> **Tujuan:** Memahami konsep segmentasi, segment table, pemetaan alamat, proteksi, sharing, dan perbandingan dengan paging.

## 1. Konsep Segmentasi

Segmentasi adalah teknik manajemen memori yang membagi program menurut **bagian logisnya** — sesuai cara pandang programmer. Berbeda dengan paging yang membagi berdasarkan ukuran tetap, segmentasi membagi program menjadi segmen-segmen yang ukurannya **berbeda-beda** mengikuti fungsi masing-masing bagian. Program utama adalah satu segmen, setiap fungsi adalah segmen tersendiri, stack adalah segmen lain, tabel simbol, array, dan sebagainya — masing-masing punya segmen.

Ukuran tiap segmen tidak harus sama dan tidak harus berurutan di memori. Segmen satu bisa berada di alamat yang jauh dari segmen lainnya — tidak masalah, karena segment table mencatat lokasi masing-masing. Yang penting, **di dalam satu segmen**, alamat tetap berurutan.

Analogi yang mudah dipahami: seperti buku yang dibagi per bab. Panjang tiap bab berbeda — ada bab yang pendek, ada yang panjang — karena mengikuti isinya. Setiap bab punya nomor halaman sendiri. Paging, sebaliknya, seperti memotong buku per jumlah halaman yang sama tanpa melihat isi — setiap potongan selalu sama tebalnya.

Kelebihan segmentasi dibanding paging adalah **pandangan logis** yang sesuai cara programmer berpikir. Programmer tidak perlu memikirkan page atau frame — cukup memikirkan segmen (fungsi, data, stack). Segmentasi juga memudahkan proteksi per segmen — misalnya segmen kode read-only, segmen data read-write. Kekurangannya, segmentasi bisa menimbulkan **fragmentasi eksternal** — karena segmen berukuran variabel, hole yang tersisa juga bervariasi.

## 2. Arsitektur Segmentasi

Alamat logika dalam segmentasi ditulis sebagai pasangan `<nomor segmen s, offset d>`. Nomor segmen s menunjukkan segmen mana yang diakses, sedangkan offset d menunjukkan posisi di dalam segmen tersebut. Berbeda dengan paging yang alamat logikanya `<page, offset>`, segmentasi menggunakan `<segmen, offset>`.

**Segment table** menyimpan dua informasi untuk setiap segmen: **base** — alamat fisik awal segmen tersebut — dan **limit** — panjang segmen. Base menunjukkan di mana segmen dimulai di memori fisik, sedangkan limit menunjukkan seberapa panjang segmen — batas offset yang valid.

Dua register khusus mengatur segment table. **STBR** (Segment Table Base Register) menunjukkan lokasi tabel segmen di memori. **STLR** (Segment Table Length Register) menyimpan jumlah segmen yang ada — berapa banyak entri dalam tabel. Keduanya digunakan untuk memvalidasi akses: nomor segmen s harus lebih kecil dari STLR.

Aturan pemetaan alamat pada segmentasi cukup sederhana. Pertama, cek apakah nomor segmen s lebih kecil dari STLR — jika tidak, segmen tidak ada, terjadi trap. Kedua, cek apakah offset d lebih kecil dari limit segmen tersebut — jika tidak, offset melewati batas segmen, terjadi trap. Jika kedua pengecekan lolos, alamat fisik dihitung dengan menambahkan base dan offset: **alamat fisik = base + d**.

<svg viewBox="0 0 560 180" xmlns="http://www.w3.org/2000/svg" style="width:100%; max-width:560px; display:block; margin:16px auto;">
  <rect x="15" y="70" width="70" height="50" rx="6" fill="#f8fafc" stroke="#2563eb" stroke-width="1.5"/>
  <text x="50" y="100" text-anchor="middle" font-size="11" fill="#0f172a" font-family="sans-serif">CPU</text>
  <rect x="110" y="70" width="40" height="50" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="130" y="100" text-anchor="middle" font-size="11" fill="#2563eb" font-family="sans-serif">s</text>
  <rect x="150" y="70" width="40" height="50" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="170" y="100" text-anchor="middle" font-size="11" fill="#2563eb" font-family="sans-serif">d</text>
  <text x="150" y="60" text-anchor="middle" font-size="10" fill="#64748b" font-family="sans-serif">alamat logika</text>
  <line x1="130" y1="120" x2="130" y2="145" stroke="#2563eb" stroke-width="1.5" marker-end="url(#s1)"/>
  <rect x="90" y="145" width="100" height="30" rx="6" fill="#fef3c7" stroke="#d97706" stroke-width="1.5"/>
  <text x="140" y="165" text-anchor="middle" font-size="10" fill="#92400e" font-family="sans-serif">Segment table</text>
  <line x1="190" y1="160" x2="260" y2="160" stroke="#d97706" stroke-width="1.5" marker-end="url(#s2)"/>
  <rect x="260" y="145" width="140" height="30" rx="6" fill="#fef3c7" stroke="#d97706" stroke-width="1.5"/>
  <text x="330" y="165" text-anchor="middle" font-size="10" fill="#92400e" font-family="sans-serif">base | limit</text>
  <line x1="400" y1="160" x2="460" y2="160" stroke="#2563eb" stroke-width="1.5" marker-end="url(#s1)"/>
  <rect x="460" y="70" width="80" height="50" rx="6" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="500" y="92" text-anchor="middle" font-size="10" fill="#2563eb" font-family="sans-serif">base + d</text>
  <text x="500" y="108" text-anchor="middle" font-size="10" fill="#2563eb" font-family="sans-serif">= fisik</text>
  <defs>
    <marker id="s1" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#2563eb"/></marker>
    <marker id="s2" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#d97706"/></marker>
  </defs>
</svg>

Contoh perhitungan segmentasi. Misalnya segment table menyimpan: segmen 0 — base 1400, limit 1000; segmen 1 — base 6300, limit 400; segmen 2 — base 4300, limit 400. Alamat logika `<0, 88>` — offset 88 lebih kecil dari limit 1000 — alamat fisik = 1400 + 88 = 1488. Alamat logika `<1, 412>` — offset 412 lebih besar dari limit 400 — terjadi trap, karena offset melewati batas segmen. Alamat logika `<2, 320>` — offset 320 lebih kecil dari limit 400 — alamat fisik = 4300 + 320 = 4620.

Jika nomor segmen melebihi STLR — misalnya STLR = 3 (segmen 0, 1, 2), lalu ada akses ke segmen 3 — terjadi trap karena segmen tidak ada. Pengecekan STLR dilakukan sebelum pengecekan limit, sehingga akses ke segmen yang tidak ada langsung ditolak.

## 3. Proteksi dan Sharing

Setiap segmen dapat diberi atribut proteksi tersendiri. Segmen instruksi — kode program — dapat dibuat **read-only** atau **execute-only**, sehingga proses tidak bisa menulis ke kode. Segmen data dapat dibuat **read-write**, sehingga proses bisa membaca dan mengubah data. Segmen stack bisa read-write. Dengan proteksi per segmen, keamanan program lebih terjamin — misalnya kode tidak bisa dimodifikasi oleh proses itu sendiri.

Sharing segmen memungkinkan dua proses berbagi segmen yang sama. Jika dua proses memiliki entri segment table yang menunjuk ke **lokasi fisik yang sama**, maka segmen tersebut dipakai bersama. Contohnya library kode — dipakai oleh banyak proses — cukup satu salinan di memori, dan semua proses menunjuk ke lokasi yang sama. Data pribadi tiap proses tetap di segmen terpisah, sehingga tidak saling mengganggu.

Berbeda dengan paging, segmentasi memungkinkan **sharing per bagian logis** — misalnya hanya segmen kode yang dibagi, sedangkan segmen data tetap pribadi. Pada paging, sharing dilakukan per page — lebih granular, tetapi programmer harus tahu page mana yang dibagi.

## 4. Perbandingan Paging dan Segmentasi

Paging dan segmentasi sama-sama memungkinkan alokasi tidak berurutan, tetapi ada perbedaan mendasar. Paging membagi memori berdasarkan **ukuran tetap** — page dan frame — tanpa memperhatikan isi program. Segmentasi membagi memori berdasarkan **bagian logis** — sesuai cara pandang programmer — dengan ukuran yang bervariasi.

Paging tidak menimbulkan fragmentasi eksternal — karena setiap blok berukuran sama — tetapi bisa menimbulkan fragmentasi internal pada frame terakhir. Segmentasi sebaliknya — bisa menimbulkan fragmentasi eksternal karena segmen berukuran variabel, tetapi tidak ada fragmentasi internal (karena ukuran segmen sesuai kebutuhan).

Dari sisi pandangan programmer, segmentasi lebih alami — programmer berpikir dalam fungsi, data, stack — bukan page atau frame. Dari sisi efisiensi memori, paging lebih teratur — tidak ada hole yang terpencar. Keduanya bisa **digabung** — segmentasi dengan paging — di mana setiap segmen dibagi menjadi beberapa page. Pendekatan gabungan ini memberi pandangan logis segmentasi sekaligus menghilangkan fragmentasi eksternal paging.

## 5. Ringkasan

Segmentasi membagi program menurut bagian logis — program utama, fungsi, stack, tabel simbol, array — dengan ukuran bervariasi. Alamat logika ditulis `<segmen, offset>`. Segment table menyimpan base dan limit. Aturan pemetaan: jika s < STLR dan d < limit, alamat fisik = base + d; jika tidak, trap. Proteksi per segmen memungkinkan kode read-only dan data read-write. Sharing segmen memungkinkan dua proses berbagi kode yang sama. Dibanding paging, segmentasi lebih sesuai pandangan programmer tetapi menimbulkan fragmentasi eksternal.