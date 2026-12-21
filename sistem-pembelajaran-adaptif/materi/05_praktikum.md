## Praktikum — Memantau Memori di Windows dan Linux

> **Tujuan:** Memantau penggunaan memori di Windows dan Linux, memahami informasi yang ditampilkan, serta mengaitkannya dengan konsep manajemen memori.

## 1. Pengantar Praktikum

Teori manajemen memori — paging, segmentasi, swapping, fragmentasi — akan lebih mudah dipahami jika kita melihat langsung bagaimana sistem operasi mengelola memori. Praktikum ini mengajak kamu memantau penggunaan memori di Windows dan Linux, membaca informasi yang ditampilkan, lalu mengaitkannya dengan konsep yang sudah dipelajari.

Di Windows, alat utama adalah **Task Manager** — menampilkan total RAM, RAM terpakai, RAM tersedia, kecepatan, dan slot yang terpakai. Di Linux, alat utama adalah perintah **free**, **top**, dan file **/proc/meminfo** — menampilkan informasi serupa dalam format teks. Keduanya memberi gambaran tentang bagaimana sistem operasi mengelola memori secara real-time.

## 2. Memantau Memori di Windows

Cara paling mudah membuka Task Manager adalah menekan **Ctrl + Shift + Esc** secara bersamaan. Setelah jendela Task Manager terbuka, pilih tab **Performance** di bagian atas, lalu klik **Memory** di panel kiri. Panel kanan akan menampilkan grafik penggunaan memori dan informasi detail: total RAM, RAM terpakai, RAM tersedia, kecepatan, slot terpakai, dan cache.

<svg viewBox="0 0 560 200" xmlns="http://www.w3.org/2000/svg" style="width:100%; max-width:560px; display:block; margin:16px auto;">
  <rect x="20" y="20" width="520" height="160" rx="8" fill="#f8fafc" stroke="#2563eb" stroke-width="1.5"/>
  <rect x="20" y="20" width="520" height="28" rx="8" fill="#eff6ff" stroke="#2563eb" stroke-width="1"/>
  <text x="40" y="39" font-size="10" fill="#0f172a" font-family="sans-serif">Task Manager — Performance → Memory</text>
  <text x="40" y="70" font-size="9" fill="#64748b" font-family="sans-serif">Total RAM: 16 GB</text>
  <text x="40" y="88" font-size="9" fill="#64748b" font-family="sans-serif">Terpakai: 8,2 GB</text>
  <text x="40" y="106" font-size="9" fill="#64748b" font-family="sans-serif">Tersedia: 7,8 GB</text>
  <text x="40" y="124" font-size="9" fill="#64748b" font-family="sans-serif">Kecepatan: 3200 MHz</text>
  <text x="40" y="142" font-size="9" fill="#64748b" font-family="sans-serif">Slot terpakai: 2 dari 4</text>
  <rect x="260" y="60" width="260" height="100" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>
  <polyline points="270,150 300,130 330,140 360,110 390,120 420,90 450,100 480,80 510,95" fill="none" stroke="#2563eb" stroke-width="2"/>
  <text x="390" y="175" text-anchor="middle" font-size="8" fill="#94a3b8" font-family="sans-serif">grafik penggunaan memori</text>
</svg>

Selain lewat Task Manager, kamu juga bisa memantau memori lewat Command Prompt dengan perintah `wmic OS get FreePhysicalMemory,TotalVisibleMemorySize /Value`. Perintah ini menampilkan dua nilai dalam satuan kilobyte: **FreePhysicalMemory** — memori fisik yang tersedia — dan **TotalVisibleMemorySize** — total memori fisik yang terlihat oleh sistem operasi. Hasilnya berupa teks, cocok untuk dicatat atau diolah lebih lanjut.

Yang perlu dicatat dari Task Manager: **total RAM** — kapasitas memori fisik terpasang; **RAM terpakai** — memori yang sedang dipakai proses; **RAM tersedia** — memori yang masih bisa dipakai; **kecepatan** — kecepatan akses memori dalam MHz; **slot terpakai** — berapa slot memori yang terisi dari total slot yang tersedia.

## 3. Memantau Memori di Linux

Di Linux, perintah `free -h` menampilkan ringkasan penggunaan memori dalam format yang mudah dibaca — angka dalam satuan K, M, G. Kolom **total** menunjukkan total RAM, **used** menunjukkan memori terpakai, **free** menunjukkan memori kosong, **shared** menunjukkan memori bersama, **buff/cache** menunjukkan memori yang dipakai untuk cache, dan **available** menunjukkan perkiraan memori yang tersedia untuk proses baru.

<svg viewBox="0 0 560 160" xmlns="http://www.w3.org/2000/svg" style="width:100%; max-width:560px; display:block; margin:16px auto;">
  <rect x="20" y="20" width="520" height="120" rx="8" fill="#0f172a" stroke="#1e293b" stroke-width="1.5"/>
  <text x="40" y="45" font-size="10" fill="#10b981" font-family="monospace">$ free -h</text>
  <text x="40" y="65" font-size="10" fill="#e2e8f0" font-family="monospace">              total        used        free      shared  buff/cache   available</text>
  <text x="40" y="83" font-size="10" fill="#e2e8f0" font-family="monospace">Mem:           15Gi       8,2Gi       2,1Gi       312Mi       4,7Gi       6,5Gi</text>
  <text x="40" y="101" font-size="10" fill="#e2e8f0" font-family="monospace">Swap:         2,0Gi       128Mi       1,9Gi</text>
  <text x="40" y="125" font-size="9" fill="#64748b" font-family="monospace">$ cat /proc/meminfo | head -5</text>
</svg>

Perintah `top` menampilkan daftar proses yang sedang berjalan beserta penggunaan CPU dan memori masing-masing proses. Di bagian atas, ada ringkasan memori — total, free, used, buff/cache. Di bawahnya, daftar proses diurutkan berdasarkan penggunaan CPU atau memori. Perintah ini cocok untuk melihat proses mana yang paling banyak memakai memori.

File `/proc/meminfo` di Linux berisi informasi memori yang lebih detail — total, free, available, buffers, cached, swap, dan banyak lainnya. Isinya berupa teks — bisa dibaca dengan `cat /proc/meminfo`. File ini adalah sumber data yang dipakai oleh perintah `free` dan `top`.

## 4. Checklist Praktikum

Lakukan langkah berikut di komputer kamu — centang setiap langkah yang sudah selesai.

<svg viewBox="0 0 560 180" xmlns="http://www.w3.org/2000/svg" style="width:100%; max-width:560px; display:block; margin:16px auto;">
  <rect x="20" y="20" width="520" height="140" rx="8" fill="#f8fafc" stroke="#2563eb" stroke-width="1.5"/>
  <rect x="40" y="38" width="14" height="14" rx="2" fill="#ffffff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="64" y="50" font-size="9" fill="#0f172a" font-family="sans-serif">Buka Task Manager (Ctrl + Shift + Esc)</text>
  <rect x="40" y="62" width="14" height="14" rx="2" fill="#ffffff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="64" y="74" font-size="9" fill="#0f172a" font-family="sans-serif">Pilih tab Performance → Memory</text>
  <rect x="40" y="86" width="14" height="14" rx="2" fill="#ffffff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="64" y="98" font-size="9" fill="#0f172a" font-family="sans-serif">Catat total RAM &amp; terpakai</text>
  <rect x="40" y="110" width="14" height="14" rx="2" fill="#ffffff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="64" y="122" font-size="9" fill="#0f172a" font-family="sans-serif">Jalankan free -h di Linux</text>
  <rect x="40" y="134" width="14" height="14" rx="2" fill="#ffffff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="64" y="146" font-size="9" fill="#0f172a" font-family="sans-serif">Jalankan cat /proc/meminfo</text>
</svg>

## 5. Tugas Praktikum

Setelah memantau memori di komputer kamu, catat hasilnya dan jawab pertanyaan berikut. Berapa total RAM di komputer kamu? Berapa RAM yang terpakai saat praktikum? Berapa RAM yang tersedia? Berapa kecepatan memori (MHz)? Berapa slot memori yang terpakai? Bandingkan hasil Task Manager dengan hasil `free -h` — apakah angkanya sama? Jelaskan mengapa bisa berbeda. Proses mana yang paling banyak memakai memori — lihat di `top` atau Task Manager?

## 6. Ringkasan

Di Windows, Task Manager (Ctrl + Shift + Esc) menampilkan total RAM, terpakai, tersedia, kecepatan, dan slot terpakai. Di Linux, `free -h` menampilkan ringkasan memori, `top` menampilkan proses + memori, dan `/proc/meminfo` berisi informasi detail. Praktikum ini membantu memahami bagaimana sistem operasi mengelola memori secara nyata — mengaitkan teori paging, segmentasi, dan swapping dengan yang terjadi di komputer.