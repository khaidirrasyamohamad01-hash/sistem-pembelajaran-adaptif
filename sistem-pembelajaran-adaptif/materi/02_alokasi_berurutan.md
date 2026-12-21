## Alokasi Memori Berurutan

> **Tujuan:** Memahami alokasi memori berurutan (contiguous), single/multiple partition, strategi first-fit/best-fit/worst-fit, fragmentasi, pemadatan, dan studi kasus.

## 1. Pengantar Alokasi Memori Berurutan

Pada alokasi berurutan (contiguous), setiap proses menempati satu blok memori yang tidak terputus. Artinya, seluruh bagian proses berada di alamat yang berurutan — tidak terpecah-pecah di beberapa lokasi. Ini adalah cara paling sederhana dalam manajemen memori, tetapi memiliki kelemahan besar: memboroskan memori jika banyak lubang kecil yang terpencar. Karena proses harus menempati blok utuh, sebuah proses yang membutuhkan 200K tidak bisa dijalankan meskipun ada dua hole masing-masing 100K — karena keduanya tidak bersebelahan.

Memori utama biasanya dibagi dua. Bagian bawah (alamat rendah) ditempati sistem operasi yang dilindungi dari akses proses pengguna. Bagian atas (alamat tinggi) ditempati proses pengguna yang sedang berjalan. Pembagian ini penting karena sistem operasi tidak boleh diakses oleh proses pengguna. Jika proses pengguna mencoba menulis ke area sistem operasi, harus terjadi trap — kesalahan pengalamatan yang menghentikan proses tersebut. Mekanisme proteksi inilah yang dibahas pada single partition allocation.

Analogi yang mudah dipahami: alokasi berurutan seperti menyewa satu ruangan utuh untuk satu acara. Kalau ruangan tidak cukup besar, acara tidak bisa diadakan — meskipun ada beberapa ruangan kecil lain yang totalnya cukup. Karena itu, alokasi berurutan bisa boros jika memori terpencar.

Kelebihan alokasi berurutan adalah kesederhanaannya. Alamat mudah dihitung — cukup menambahkan register relokasi dengan alamat logika. Tidak perlu page table atau struktur data rumit. Karena itu, alokasi berurutan cepat dan cocok untuk sistem kecil. Kekurangannya adalah boros — rawan fragmentasi eksternal, proses harus menempati blok utuh, dan kompaksi memakan waktu. Semakin lama sistem berjalan, semakin banyak hole terpencar, sehingga memori makin sulit dialokasikan.

## 2. Single Partition Allocation

Pada single partition allocation, proses pengguna menempati satu partisi. Sistem operasi dilindungi dengan dua register — register relokasi dan register limit. Register relokasi menyimpan alamat fisik terkecil (batas bawah) partisi pengguna, sedangkan register limit menyimpan jangkauan alamat logika (batas atas). Setiap alamat logika yang dihasilkan CPU harus lebih kecil dari limit. Jika tidak, terjadi trap — proses dihentikan karena mencoba mengakses memori di luar jatahnya.

Cara kerjanya begini. CPU menghasilkan alamat logika, misalnya 500. MMU mengecek apakah 500 lebih kecil dari limit. Jika ya, alamat fisik dihitung dengan menambahkan relokasi dan logika. Jika tidak, trap terjadi. Register relokasi dan limit adalah dukungan hardware — bukan software — supaya pengecekan bisa cepat dilakukan setiap kali alamat diakses.

<svg viewBox="0 0 560 140" xmlns="http://www.w3.org/2000/svg" style="width:100%; max-width:560px; display:block; margin:16px auto;">
  <rect x="15" y="45" width="70" height="50" rx="6" fill="#f8fafc" stroke="#2563eb" stroke-width="1.5"/>
  <text x="50" y="75" text-anchor="middle" font-size="11" fill="#0f172a" font-family="sans-serif">CPU</text>
  <rect x="130" y="20" width="90" height="40" rx="6" fill="#fef3c7" stroke="#d97706" stroke-width="1.5"/>
  <text x="175" y="38" text-anchor="middle" font-size="9" fill="#92400e" font-family="sans-serif">Limit register</text>
  <text x="175" y="52" text-anchor="middle" font-size="9" fill="#92400e" font-family="sans-serif">jangkauan</text>
  <rect x="130" y="80" width="90" height="40" rx="6" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="175" y="98" text-anchor="middle" font-size="9" fill="#2563eb" font-family="sans-serif">Relokasi</text>
  <text x="175" y="112" text-anchor="middle" font-size="9" fill="#2563eb" font-family="sans-serif">alamat dasar</text>
  <line x1="85" y1="70" x2="130" y2="70" stroke="#2563eb" stroke-width="1.5"/>
  <text x="108" y="60" text-anchor="middle" font-size="9" fill="#64748b" font-family="sans-serif">logika</text>
  <line x1="220" y1="70" x2="290" y2="70" stroke="#2563eb" stroke-width="1.5" marker-end="url(#b1)"/>
  <rect x="290" y="45" width="110" height="50" rx="6" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="345" y="65" text-anchor="middle" font-size="10" fill="#2563eb" font-family="sans-serif">Relokasi + logika</text>
  <text x="345" y="82" text-anchor="middle" font-size="10" fill="#2563eb" font-family="sans-serif">= alamat fisik</text>
  <line x1="400" y1="70" x2="470" y2="70" stroke="#2563eb" stroke-width="1.5" marker-end="url(#b1)"/>
  <rect x="470" y="45" width="70" height="50" rx="6" fill="#f8fafc" stroke="#2563eb" stroke-width="1.5"/>
  <text x="505" y="75" text-anchor="middle" font-size="10" fill="#0f172a" font-family="sans-serif">RAM</text>
  <defs>
    <marker id="b1" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#2563eb"/></marker>
  </defs>
</svg>

Contoh perhitungan: jika register relokasi 10000 dan limit 5000, maka alamat logika 500 menghasilkan alamat fisik 10500 — valid karena 500 lebih kecil dari 5000. Alamat logika 4000 menghasilkan 14000 — juga valid. Tetapi alamat logika 6000 menghasilkan trap, karena 6000 lebih besar dari limit 5000. Jika relokasi 20000 dan limit 10000, alamat logika 500 menghasilkan 20500, sedangkan alamat logika 15000 menghasilkan trap. Dengan relokasi 50000 dan limit 20000, alamat logika 18000 menghasilkan 68000.

Kenapa perlu limit? Karena tanpa limit, proses pengguna bisa mengakses area sistem operasi. Misalnya alamat logika 6000 — padahal limit 5000 — berarti menjangkau alamat fisik 16000, yang mungkin milik sistem operasi. Limit mencegah hal itu. Dengan limit, setiap akses ke alamat di luar jatah proses langsung dihentikan.

## 3. Multiple Partition Allocation

Pada multiple partition allocation, memori dibagi menjadi beberapa partisi, dan setiap partisi berisi satu proses. Ada dua pendekatan: partisi tetap (MFT) dan partisi dinamis (MVT).

Pada MFT (Multiprogramming with a Fixed number of Tasks), memori dibagi menjadi partisi-partisi berukuran tetap sejak awal. Setiap partisi hanya bisa diisi satu proses. Jika proses lebih kecil dari partisi, sisa ruang terbuang — inilah fragmentasi internal. Jika proses lebih besar dari partisi, proses tidak bisa dimuat dan harus menunggu partisi lain yang cukup. MFT sederhana karena tidak perlu tracking hole, tetapi boros karena sisa partisi terbuang dan proses besar tidak bisa dimuat.

Pada MVT (Multiprogramming with a Variable number of Tasks), ukuran partisi mengikuti kebutuhan proses. Saat proses datang, sistem operasi mencari hole — ruang kosong — yang cukup. Jika tidak ada, proses menunggu. Saat proses selesai, ruangnya menjadi hole baru. MVT lebih fleksibel karena proses besar bisa dimuat dan memori lebih efisien, tetapi menimbulkan hole yang terpencar — fragmentasi eksternal — sehingga perlu strategi memilih hole.

<svg viewBox="0 0 540 140" xmlns="http://www.w3.org/2000/svg" style="width:100%; max-width:540px; display:block; margin:16px auto;">
  <text x="130" y="18" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" font-family="sans-serif">MFT (partisi tetap)</text>
  <rect x="20" y="30" width="60" height="40" fill="#dbeafe" stroke="#2563eb" stroke-width="1"/>
  <text x="50" y="55" text-anchor="middle" font-size="9" fill="#2563eb" font-family="sans-serif">Proses 1</text>
  <rect x="80" y="30" width="60" height="40" fill="#dbeafe" stroke="#2563eb" stroke-width="1"/>
  <text x="110" y="55" text-anchor="middle" font-size="9" fill="#2563eb" font-family="sans-serif">Proses 2</text>
  <rect x="140" y="30" width="60" height="40" fill="#fee2e2" stroke="#dc2626" stroke-width="1"/>
  <text x="170" y="55" text-anchor="middle" font-size="9" fill="#991b1b" font-family="sans-serif">Kosong</text>
  <rect x="200" y="30" width="60" height="40" fill="#dbeafe" stroke="#2563eb" stroke-width="1"/>
  <text x="230" y="55" text-anchor="middle" font-size="9" fill="#2563eb" font-family="sans-serif">Proses 3</text>

  <text x="420" y="18" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" font-family="sans-serif">MVT (partisi dinamis)</text>
  <rect x="330" y="30" width="50" height="40" fill="#dbeafe" stroke="#2563eb" stroke-width="1"/>
  <text x="355" y="55" text-anchor="middle" font-size="9" fill="#2563eb" font-family="sans-serif">Proses 1</text>
  <rect x="380" y="30" width="30" height="40" fill="#fee2e2" stroke="#dc2626" stroke-width="1"/>
  <text x="395" y="55" text-anchor="middle" font-size="9" fill="#991b1b" font-family="sans-serif">Hole</text>
  <rect x="410" y="30" width="70" height="40" fill="#dbeafe" stroke="#2563eb" stroke-width="1"/>
  <text x="445" y="55" text-anchor="middle" font-size="9" fill="#2563eb" font-family="sans-serif">Proses 2</text>
  <rect x="480" y="30" width="40" height="40" fill="#fee2e2" stroke="#dc2626" stroke-width="1"/>
  <text x="500" y="55" text-anchor="middle" font-size="9" fill="#991b1b" font-family="sans-serif">Hole</text>
</svg>

## 4. Strategi Memilih Hole

Ketika proses baru datang, sistem operasi harus memilih hole yang cukup. Ada tiga strategi: first-fit, best-fit, dan worst-fit.

First-fit mencari dari awal memori dan memilih hole pertama yang ukurannya cukup, lalu berhenti. Cepat, tetapi bisa meninggalkan hole kecil di awal yang tidak terpakai. Best-fit memeriksa semua hole dan memilih yang terkecil yang masih cukup — sisa hole paling kecil sehingga efisien, tetapi harus memeriksa semua hole sehingga lebih lambat. Worst-fit memeriksa semua hole dan memilih yang terbesar — sisa hole paling besar sehingga bisa dipakai proses lain, tetapi boros.

Untuk memahami perbedaannya, perhatikan contoh berikut. Hole yang tersedia adalah 100K, 500K, 200K, 300K, dan 600K. Proses yang datang berurutan: 212K, 417K, 112K, dan 426K.

Dengan first-fit, proses 212K masuk ke 500K (sisa 288K) — hole pertama yang cukup. Proses 417K masuk ke 600K (sisa 183K). Proses 112K masuk ke 288K (sisa 176K) — mulai dari awal lagi. Proses 426K harus menunggu karena tidak ada hole yang cukup.

Dengan best-fit, proses 212K masuk ke 300K (sisa 88K) — terkecil yang cukup. Proses 417K masuk ke 500K (sisa 83K). Proses 112K masuk ke 200K (sisa 88K). Proses 426K masuk ke 600K (sisa 174K). Semua proses dapat tempat.

Dengan worst-fit, proses 212K masuk ke 600K (sisa 388K) — terbesar. Proses 417K masuk ke 500K (sisa 83K). Proses 112K masuk ke 388K (sisa 276K). Proses 426K harus menunggu.

Pada contoh ini, best-fit paling efisien — semua proses mendapat tempat, sedangkan first-fit dan worst-fit harus menunggu satu proses. Namun efisiensi ini tergantung pada ukuran hole dan proses yang datang — tidak selalu best-fit yang terbaik.

Contoh lain: hole 200K, 400K, 300K, 100K; proses 150K, 250K, 350K. First-fit: 150K ke 200K (sisa 50K), 250K ke 400K (sisa 150K), 350K tidak cukup. Best-fit: 150K ke 200K (sisa 50K), 250K ke 300K (sisa 50K), 350K ke 400K (sisa 50K) — semua dapat tempat. Worst-fit: 150K ke 400K (sisa 250K), 250K ke 300K (sisa 50K), 350K tidak cukup. Best-fit lagi-lagi paling efisien.

Secara umum, first-fit cocok untuk sistem yang mengutamakan kecepatan alokasi. Best-fit cocok untuk sistem yang mengutamakan efisiensi memori. Worst-fit jarang dipakai — sisa hole besar memungkinkan proses lain masuk, tetapi boros.

## 5. Fragmentasi

Fragmentasi adalah pemborosan memori — memori tidak terpakai secara efisien. Ada dua jenis: fragmentasi eksternal dan fragmentasi internal.

Fragmentasi eksternal terjadi ketika total memori kosong cukup, tetapi terpencar sehingga tidak bisa dipakai. Contohnya hole 100K dan 150K — total 250K — tetapi proses yang datang butuh 200K. Karena tidak ada satu hole yang cukup, proses tidak bisa dijalankan meskipun total memori kosong lebih besar dari kebutuhan. Analoginya seperti kursi kosong di bioskop yang banyak tapi terpisah-pisah — total 10 kursi kosong, tetapi tidak ada deretan 4 kursi — grup 4 orang tidak bisa duduk.

Fragmentasi internal terjadi ketika memori yang diberikan lebih besar daripada yang diminta, sehingga sisanya terbuang. Contohnya proses meminta 18.462 byte, tetapi sistem memberikan 18.464 byte — sisa 2 byte terbuang. Contoh lain: diminta 4.000 byte, diberi 4.096 byte — sisa 96 byte; diminta 1.500 byte, diberi 2.048 byte — sisa 548 byte; diminta 10.000 byte, diberi 16.384 byte — sisa 6.384 byte. Analoginya seperti memesan meja 4 orang padahal datang 3 — satu kursi terbuang.

<svg viewBox="0 0 560 180" xmlns="http://www.w3.org/2000/svg" style="width:100%; max-width:560px; display:block; margin:16px auto;">
  <text x="130" y="18" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" font-family="sans-serif">Fragmentasi Eksternal</text>
  <rect x="20" y="28" width="50" height="40" fill="#dbeafe" stroke="#2563eb" stroke-width="1"/>
  <text x="45" y="53" text-anchor="middle" font-size="9" fill="#2563eb" font-family="sans-serif">Proses</text>
  <rect x="70" y="28" width="40" height="40" fill="#fee2e2" stroke="#dc2626" stroke-width="1"/>
  <text x="90" y="53" text-anchor="middle" font-size="9" fill="#991b1b" font-family="sans-serif">Hole 40K</text>
  <rect x="110" y="28" width="60" height="40" fill="#dbeafe" stroke="#2563eb" stroke-width="1"/>
  <text x="140" y="53" text-anchor="middle" font-size="9" fill="#2563eb" font-family="sans-serif">Proses</text>
  <rect x="170" y="28" width="40" height="40" fill="#fee2e2" stroke="#dc2626" stroke-width="1"/>
  <text x="190" y="53" text-anchor="middle" font-size="9" fill="#991b1b" font-family="sans-serif">Hole 40K</text>
  <rect x="210" y="28" width="50" height="40" fill="#dbeafe" stroke="#2563eb" stroke-width="1"/>
  <text x="235" y="53" text-anchor="middle" font-size="9" fill="#2563eb" font-family="sans-serif">Proses</text>
  <text x="140" y="90" text-anchor="middle" font-size="9" fill="#64748b" font-family="sans-serif">Total hole 80K, tapi proses butuh 70K → tidak bisa dipakai</text>

  <text x="420" y="18" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" font-family="sans-serif">Fragmentasi Internal</text>
  <rect x="330" y="28" width="180" height="40" fill="#dcfce7" stroke="#16a34a" stroke-width="1"/>
  <text x="420" y="45" text-anchor="middle" font-size="9" fill="#166534" font-family="sans-serif">Diminta 18.462 byte</text>
  <text x="420" y="62" text-anchor="middle" font-size="9" fill="#166534" font-family="sans-serif">Diberi 18.464 byte</text>
  <rect x="330" y="68" width="20" height="14" fill="#fee2e2" stroke="#dc2626" stroke-width="1"/>
  <text x="440" y="80" text-anchor="middle" font-size="8" fill="#991b1b" font-family="sans-serif">sisa 2 byte terbuang</text>
</svg>

## 6. Pemadatan (Compaction)

Pemadatan (compaction) adalah teknik untuk mengatasi fragmentasi eksternal. Compaction menggabungkan hole-hole kecil menjadi satu hole besar dengan cara memindahkan proses-proses ke alamat yang lebih rendah, sehingga hole yang tersisa terkumpul di satu tempat. Ini hanya bisa dilakukan jika relokasi bersifat dinamis — saat eksekusi — karena proses dipindah ke alamat baru dan alamat di register harus diperbarui. Jika relokasi bersifat statis (compile time atau load time), proses tidak bisa dipindah, sehingga compaction tidak mungkin dilakukan.

Compaction dilakukan ketika ada proses yang butuh hole besar, tetapi hole yang tersedia terpencar-pencar. Misalnya ada hole 30K dan 30K — total 60K — tetapi ada proses yang butuh 50K. Dengan compaction, proses-proses di antaranya dipindah, sehingga kedua hole bergabung menjadi satu hole 60K — cukup untuk proses 50K. Konsekuensinya, compaction memakan waktu karena harus memindahkan banyak proses.

<svg viewBox="0 0 560 170" xmlns="http://www.w3.org/2000/svg" style="width:100%; max-width:560px; display:block; margin:16px auto;">
  <text x="130" y="18" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" font-family="sans-serif">Sebelum Compaction</text>
  <rect x="20" y="28" width="50" height="40" fill="#dbeafe" stroke="#2563eb" stroke-width="1"/>
  <text x="45" y="53" text-anchor="middle" font-size="9" fill="#2563eb" font-family="sans-serif">A</text>
  <rect x="70" y="28" width="30" height="40" fill="#fee2e2" stroke="#dc2626" stroke-width="1"/>
  <text x="85" y="53" text-anchor="middle" font-size="9" fill="#991b1b" font-family="sans-serif">Hole</text>
  <rect x="100" y="28" width="50" height="40" fill="#dbeafe" stroke="#2563eb" stroke-width="1"/>
  <text x="125" y="53" text-anchor="middle" font-size="9" fill="#2563eb" font-family="sans-serif">B</text>
  <rect x="150" y="28" width="30" height="40" fill="#fee2e2" stroke="#dc2626" stroke-width="1"/>
  <text x="165" y="53" text-anchor="middle" font-size="9" fill="#991b1b" font-family="sans-serif">Hole</text>
  <rect x="180" y="28" width="50" height="40" fill="#dbeafe" stroke="#2563eb" stroke-width="1"/>
  <text x="205" y="53" text-anchor="middle" font-size="9" fill="#2563eb" font-family="sans-serif">C</text>

  <text x="420" y="18" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" font-family="sans-serif">Sesudah Compaction</text>
  <rect x="320" y="28" width="50" height="40" fill="#dbeafe" stroke="#2563eb" stroke-width="1"/>
  <text x="345" y="53" text-anchor="middle" font-size="9" fill="#2563eb" font-family="sans-serif">A</text>
  <rect x="370" y="28" width="50" height="40" fill="#dbeafe" stroke="#2563eb" stroke-width="1"/>
  <text x="395" y="53" text-anchor="middle" font-size="9" fill="#2563eb" font-family="sans-serif">B</text>
  <rect x="420" y="28" width="50" height="40" fill="#dbeafe" stroke="#2563eb" stroke-width="1"/>
  <text x="445" y="53" text-anchor="middle" font-size="9" fill="#2563eb" font-family="sans-serif">C</text>
  <rect x="470" y="28" width="60" height="40" fill="#dcfce7" stroke="#16a34a" stroke-width="1"/>
  <text x="500" y="53" text-anchor="middle" font-size="9" fill="#166534" font-family="sans-serif">Hole besar</text>
  <text x="420" y="90" text-anchor="middle" font-size="9" fill="#64748b" font-family="sans-serif">Proses dipindah → hole digabung</text>
</svg>

## 7. Ringkasan

Alokasi memori berurutan menempatkan setiap proses pada satu blok memori yang tidak terputus. Single partition allocation melindungi sistem operasi dengan register relokasi dan limit — alamat logika harus lebih kecil dari limit, jika tidak terjadi trap. Multiple partition allocation dibagi menjadi MFT (partisi tetap) dan MVT (partisi dinamis). Pada MVT, strategi first-fit memilih hole pertama yang cukup, best-fit memilih hole terkecil yang cukup, dan worst-fit memilih hole terbesar yang cukup. Fragmentasi eksternal terjadi ketika memori kosong terpencar, sedangkan fragmentasi internal terjadi ketika memori yang diberikan lebih besar dari yang diminta. Compaction menggabungkan hole dengan memindahkan proses, tetapi hanya bisa jika relokasi bersifat dinamis.

## 8. Latihan

Hole yang tersedia adalah 50K, 200K, 150K, dan 300K. Proses yang datang berurutan: 120K, 180K, dan 90K. Hitung alokasi dengan first-fit, best-fit, dan worst-fit — lalu tentukan strategi mana yang paling efisien.

Register relokasi bernilai 15000 dan limit 8000. Alamat logika 9000 — apakah valid atau trap? Jelaskan alasanmu.

Jelaskan perbedaan fragmentasi eksternal dan internal dengan contoh konkret.

Mengapa compaction tidak bisa dilakukan pada relokasi statis? Jelaskan kaitannya dengan pengikatan alamat.

Sebutkan kelebihan dan kekurangan MFT dibandingkan MVT.