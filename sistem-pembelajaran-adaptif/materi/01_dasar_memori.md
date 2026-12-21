## Dasar-Dasar Manajemen Memori

> **Tujuan:** Memahami apa itu memori, fungsi manajemen memori, hierarki memori, pengikatan alamat, alamat logika vs fisik, dan swapping.

## Apa Itu Memori?

Memori utama (RAM) adalah **pusat kerja komputer**. Memori berupa deretan besar word atau byte, dan setiap lokasi mempunyai alamat. Program harus berada di memori agar dapat dijalankan CPU. Tanpa memori, CPU tidak bisa mengambil instruksi, membaca data, atau menyimpan hasil perhitungan.

> **Analogi:** Memori seperti **meja belajar**, disk seperti **lemari buku**. Buku harus diambil dari lemari ke meja sebelum dibaca. Meja terbatas, jadi harus diatur. Pengaturan itulah manajemen memori.

### Siklus Instruksi

<svg viewBox="0 0 580 130" xmlns="http://www.w3.org/2000/svg" style="width:100%; max-width:580px; display:block; margin:16px auto;">
  <rect x="15" y="35" width="80" height="55" rx="8" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="55" y="67" text-anchor="middle" font-size="13" fill="#2563eb" font-family="sans-serif">CPU</text>
  <line x1="95" y1="62" x2="170" y2="62" stroke="#2563eb" stroke-width="1.5" marker-end="url(#a1)"/>
  <text x="132" y="52" text-anchor="middle" font-size="10" fill="#64748b" font-family="sans-serif">PC</text>
  <rect x="170" y="30" width="120" height="65" rx="8" fill="#f8fafc" stroke="#2563eb" stroke-width="1.5"/>
  <text x="230" y="55" text-anchor="middle" font-size="11" fill="#0f172a" font-family="sans-serif">Ambil instruksi</text>
  <text x="230" y="72" text-anchor="middle" font-size="10" fill="#64748b" font-family="sans-serif">dari memori</text>
  <line x1="290" y1="62" x2="365" y2="62" stroke="#2563eb" stroke-width="1.5" marker-end="url(#a1)"/>
  <rect x="365" y="30" width="120" height="65" rx="8" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="425" y="55" text-anchor="middle" font-size="11" fill="#2563eb" font-family="sans-serif">Eksekusi</text>
  <text x="425" y="72" text-anchor="middle" font-size="10" fill="#64748b" font-family="sans-serif">&amp; simpan hasil</text>
  <line x1="425" y1="95" x2="425" y2="120" stroke="#10b981" stroke-width="1.5" marker-end="url(#a2)"/>
  <text x="445" y="118" font-size="10" fill="#10b981" font-family="sans-serif">kembali ke memori</text>
  <defs>
    <marker id="a1" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#2563eb"/></marker>
    <marker id="a2" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#10b981"/></marker>
  </defs>
</svg>

Siklus instruksi: CPU mengambil instruksi dari memori (berdasarkan program counter / PC), menerjemahkan instruksi, mengambil data (operand) bila perlu, mengeksekusi, lalu menyimpan hasil kembali ke memori. Siklus ini berulang **jutaan kali per detik**.

## Fungsi Manajemen Memori

Manajemen memori adalah tugas sistem operasi untuk mencatat bagian memori yang terpakai dan kosong, memberi memori kepada proses, melindunginya, dan mengambilnya kembali saat proses selesai.

> **Ingat:** Sistem operasi bertugas:
> - **Mengalokasikan** memori kepada proses
> - **Melindungi** memori antar proses
> - **Mengelola swap** ketika memori fisik tidak mencukupi

## Hierarki Memori

<svg viewBox="0 0 540 220" xmlns="http://www.w3.org/2000/svg" style="width:100%; max-width:540px; display:block; margin:16px auto;">
  <polygon points="270,10 70,210 470,210" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>
  <line x1="270" y1="10" x2="270" y2="210" stroke="#bfdbfe" stroke-width="1"/>
  <line x1="200" y1="75" x2="340" y2="75" stroke="#bfdbfe" stroke-width="1"/>
  <line x1="145" y1="140" x2="395" y2="140" stroke="#bfdbfe" stroke-width="1"/>
  <text x="270" y="40" text-anchor="middle" font-size="11" fill="#2563eb" font-family="sans-serif">Register</text>
  <text x="270" y="62" text-anchor="middle" font-size="11" fill="#2563eb" font-family="sans-serif">Cache</text>
  <text x="270" y="105" text-anchor="middle" font-size="11" fill="#2563eb" font-family="sans-serif">RAM</text>
  <text x="270" y="175" text-anchor="middle" font-size="11" fill="#2563eb" font-family="sans-serif">Disk</text>
  <text x="15" y="30" font-size="10" fill="#64748b" font-family="sans-serif">Cepat</text>
  <text x="15" y="200" font-size="10" fill="#64748b" font-family="sans-serif">Lambat</text>
  <text x="470" y="30" font-size="10" fill="#64748b" font-family="sans-serif">Kecil</text>
  <text x="470" y="200" font-size="10" fill="#64748b" font-family="sans-serif">Besar</text>
</svg>

| Jenis | Kecepatan | Kapasitas | Sifat |
|---|---|---|---|
| Register | Paling cepat | Paling kecil (bit) | Volatil |
| Cache | Sangat cepat | Kecil (KB–MB) | Volatil |
| RAM | Cepat | Sedang (GB) | Volatil |
| Disk | Lambat | Besar (TB) | Non-volatil |

> **Volatil** = data hilang saat komputer mati. RAM dan cache volatil; disk tidak.

## Pengikatan Alamat (Address Binding)

Pengikatan alamat adalah cara instruksi dan data dipetakan ke alamat memori.

| Waktu | Penjelasan | Catatan |
|---|---|---|
| **Compile time** | Lokasi memori diketahui sejak kompilasi | Harus kompilasi ulang jika alamat berubah |
| **Load time** | Compiler membuat kode relokasi; alamat ditentukan saat dimuat | Dipakai bila lokasi belum diketahui |
| **Execution time** | Pengikatan ditunda sampai program berjalan | Proses bisa dipindah; butuh hardware |

**Contoh alur pengikatan:**
- Program ditulis dengan variabel `x` (alamat simbolik)
- Compiler → alamat relokasi (`offset 0x100`)
- Linker → alamat relokasi gabungan
- Loader → alamat absolut (`0x14000`)

## Dynamic Loading, Dynamic Linking, Overlay

- **Dynamic loading** — rutin tidak dimuat sampai dipanggil
- **Dynamic linking** — pustaka digabung saat eksekusi; satu salinan dipakai bersama (contoh: `.dll`)
- **Overlay** — program lebih besar dari memori; bagian dimuat bergantian

<svg viewBox="0 0 540 210" xmlns="http://www.w3.org/2000/svg" style="width:100%; max-width:540px; display:block; margin:16px auto;">
  <rect x="210" y="10" width="120" height="40" rx="6" fill="#f8fafc" stroke="#2563eb" stroke-width="1.5"/>
  <text x="270" y="35" text-anchor="middle" font-size="11" fill="#0f172a" font-family="sans-serif">Tabel simbol 20K</text>
  <rect x="210" y="55" width="120" height="40" rx="6" fill="#f8fafc" stroke="#2563eb" stroke-width="1.5"/>
  <text x="270" y="80" text-anchor="middle" font-size="11" fill="#0f172a" font-family="sans-serif">Rutin umum 30K</text>
  <rect x="210" y="100" width="120" height="35" rx="6" fill="#f8fafc" stroke="#2563eb" stroke-width="1.5"/>
  <text x="270" y="122" text-anchor="middle" font-size="11" fill="#0f172a" font-family="sans-serif">Driver overlay 10K</text>
  <rect x="210" y="140" width="120" height="40" rx="6" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="270" y="165" text-anchor="middle" font-size="11" fill="#2563eb" font-family="sans-serif">Area overlay</text>
  <rect x="45" y="105" width="105" height="40" rx="6" fill="#fef3c7" stroke="#d97706" stroke-width="1.5"/>
  <text x="97" y="130" text-anchor="middle" font-size="11" fill="#92400e" font-family="sans-serif">Pass 1 (70K)</text>
  <line x1="150" y1="125" x2="205" y2="155" stroke="#d97706" stroke-width="1.5" marker-end="url(#a3)"/>
  <rect x="390" y="105" width="105" height="40" rx="6" fill="#fef3c7" stroke="#d97706" stroke-width="1.5"/>
  <text x="442" y="130" text-anchor="middle" font-size="11" fill="#92400e" font-family="sans-serif">Pass 2 (80K)</text>
  <line x1="390" y1="125" x2="335" y2="155" stroke="#d97706" stroke-width="1.5" marker-end="url(#a3)"/>
  <defs>
    <marker id="a3" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#d97706"/></marker>
  </defs>
</svg>

> **Contoh overlay:** Two-pass assembler. Pass 1 = 70K, Pass 2 = 80K, tabel simbol = 20K, rutin umum = 30K. Total 200K, memori hanya 150K. Overlay A = 120K, Overlay B = 130K. Ditambah driver 10K → kebutuhan terbesar 140K → program bisa jalan.

## Alamat Logika vs Alamat Fisik

| Aspek | Alamat Logika | Alamat Fisik |
|---|---|---|
| Dibuat oleh | CPU / program | MMU |
| Dilihat program? | Ya | Tidak |
| Lokasi | Ruang alamat proses | Lokasi nyata di RAM |

<svg viewBox="0 0 580 130" xmlns="http://www.w3.org/2000/svg" style="width:100%; max-width:580px; display:block; margin:16px auto;">
  <rect x="15" y="40" width="75" height="50" rx="8" fill="#f8fafc" stroke="#2563eb" stroke-width="1.5"/>
  <text x="52" y="70" text-anchor="middle" font-size="12" fill="#0f172a" font-family="sans-serif">CPU</text>
  <text x="145" y="50" text-anchor="middle" font-size="10" fill="#64748b" font-family="sans-serif">alamat logika</text>
  <text x="145" y="70" text-anchor="middle" font-size="12" fill="#2563eb" font-family="sans-serif">346</text>
  <line x1="90" y1="65" x2="205" y2="65" stroke="#2563eb" stroke-width="1.5" marker-end="url(#a4)"/>
  <rect x="205" y="25" width="140" height="80" rx="8" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="275" y="45" text-anchor="middle" font-size="11" fill="#2563eb" font-family="sans-serif">MMU</text>
  <text x="275" y="66" text-anchor="middle" font-size="10" fill="#64748b" font-family="sans-serif">Register relokasi</text>
  <text x="275" y="86" text-anchor="middle" font-size="12" fill="#2563eb" font-family="sans-serif">14000</text>
  <text x="415" y="50" text-anchor="middle" font-size="10" fill="#64748b" font-family="sans-serif">alamat fisik</text>
  <text x="415" y="70" text-anchor="middle" font-size="12" fill="#2563eb" font-family="sans-serif">14346</text>
  <line x1="345" y1="65" x2="490" y2="65" stroke="#2563eb" stroke-width="1.5" marker-end="url(#a4)"/>
  <rect x="490" y="40" width="70" height="50" rx="8" fill="#f8fafc" stroke="#2563eb" stroke-width="1.5"/>
  <text x="525" y="70" text-anchor="middle" font-size="11" fill="#0f172a" font-family="sans-serif">RAM</text>
  <defs>
    <marker id="a4" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#2563eb"/></marker>
  </defs>
</svg>

> **Contoh MMU:**
> - Relokasi 14000 + logika 346 = **14346**
> - Relokasi 5000 + logika 200 = **5200**
> - Relokasi 20000 + logika 1500 = **21500**

## Swapping

Swapping = memindahkan proses sementara dari memori ke backing store, lalu mengembalikannya. **Swap out** = keluar dari memori; **swap in** = masuk ke memori.

<svg viewBox="0 0 540 170" xmlns="http://www.w3.org/2000/svg" style="width:100%; max-width:540px; display:block; margin:16px auto;">
  <rect x="30" y="20" width="170" height="130" rx="8" fill="#f8fafc" stroke="#2563eb" stroke-width="1.5"/>
  <text x="115" y="45" text-anchor="middle" font-size="11" fill="#0f172a" font-family="sans-serif">Memori Utama</text>
  <rect x="60" y="60" width="110" height="30" rx="4" fill="#eff6ff" stroke="#2563eb" stroke-width="1"/>
  <text x="115" y="80" text-anchor="middle" font-size="10" fill="#2563eb" font-family="sans-serif">Proses A</text>
  <rect x="340" y="20" width="170" height="130" rx="8" fill="#f8fafc" stroke="#2563eb" stroke-width="1.5"/>
  <text x="425" y="45" text-anchor="middle" font-size="11" fill="#0f172a" font-family="sans-serif">Backing Store</text>
  <rect x="370" y="60" width="110" height="30" rx="4" fill="#fef3c7" stroke="#d97706" stroke-width="1"/>
  <text x="425" y="80" text-anchor="middle" font-size="10" fill="#92400e" font-family="sans-serif">Proses A</text>
  <line x1="200" y1="75" x2="330" y2="75" stroke="#d97706" stroke-width="1.5" marker-end="url(#a5)"/>
  <text x="265" y="65" text-anchor="middle" font-size="10" fill="#d97706" font-family="sans-serif">swap out</text>
  <line x1="330" y1="110" x2="200" y2="110" stroke="#10b981" stroke-width="1.5" marker-end="url(#a6)"/>
  <text x="265" y="130" text-anchor="middle" font-size="10" fill="#10b981" font-family="sans-serif">swap in</text>
  <defs>
    <marker id="a5" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#d97706"/></marker>
    <marker id="a6" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#10b981"/></marker>
  </defs>
</svg>

- Round-robin — proses yang habis quantum ditukar dengan proses lain
- Prioritas — proses berprioritas rendah dikeluarkan
- Load time — proses harus kembali ke lokasi semula
- Execution time — boleh ke lokasi lain

## Ringkasan

| Konsep | Inti |
|---|---|
| Memori | Tempat program & data agar bisa dijalankan CPU |
| Manajemen memori | OS mencatat, mengalokasikan, melindungi, membebaskan |
| Hierarki memori | Register → Cache → RAM → Disk |
| Pengikatan alamat | Compile / load / execution time |
| Dynamic loading | Rutin dimuat saat dipanggil |
| Dynamic linking | Pustaka digabung saat eksekusi |
| Overlay | Program lebih besar dari memori |
| Alamat logika | Dibuat CPU |
| Alamat fisik | Hasil MMU |
| Swapping | Pindah proses ke disk sementara |