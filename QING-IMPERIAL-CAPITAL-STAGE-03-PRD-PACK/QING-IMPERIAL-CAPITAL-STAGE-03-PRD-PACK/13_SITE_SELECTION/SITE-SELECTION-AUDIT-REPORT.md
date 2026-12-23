# Audit Pemilihan Lokasi Forbidden City: Kandidat C

**Tanggal:** 23 Desember 2026
**Status saat audit ditulis:** pendukung draf ADR-002 yang masih `PROPOSED`, dengan Kandidat C `PROVISIONAL`. Tidak ada data kanonis yang berubah.
**Keputusan sesudahnya:** ADR-002 `ACCEPTED` pada 23 Desember 2026, hanya untuk lokasi dan titik jangkar istana. Isi audit di bawah tidak diubah.
**Dasar:** ADR-001, 005, 012, 015, 016, 017 (`ACCEPTED`).
**Hitung ulang:** `python site_selection_audit.py`

## 1. Kesimpulan

**Kandidat C layak diterima di (2378, 3033), tanpa digeser, dengan syarat di bagian 9.**

1. Tidak ada tabrakan dengan situs lama. Jarak terkecil 32 blok, dari Duanmen ke Vault.
2. **Istana tidak bisa lebih ke selatan.** Dari 53.345 titik di seluruh Inner City, yang paling selatan hanya Z 3039, enam blok dari C. Penghalangnya Vault lama.
3. Jadi rasio 0,40 bukan kelalaian, melainkan akibat langsung dari Vault yang dipertahankan dan istana yang diperbesar.
4. Jalan lingkar utara punya rute pengganti yang nyata. Syarat itu bukan lagi penghalang.
5. Ada satu alternatif sebanding, 37 blok ke barat. Ia memperbaiki sisi timur tetapi memperburuk sisi barat.

## 2. Titik, pusat, dan footprint

![Kandidat C](CANDIDATE-C-SITE-MAP.svg)

| Hal | Lokal | Dunia |
|---|---|---|
| **Blok pusat (jangkar)** | (2378, 3033) | (23878, −1967) |
| Titik geometris, tengah blok | (2378,5; 3033,5) | (23878,5; −1966,5) |

Semua hitungan di laporan ini memakai satu sistem: jangkar adalah blok, sesuai ADR-012. Transformasi bolak-balik kembali ke angka semula, dan ujung utara sumbu condong ke barat.

| Lapisan | Ukuran | X lokal | Z lokal | X dunia | Z dunia |
|---|---|---|---|---|---|
| Muka luar tembok | 1.201 × 1.551 | 1749–3008 | 2236–3831 | 23249–24508 | −2764 sampai −1169 |
| Tepi luar jalur tanah | 1.241 × 1.591 | 1728–3029 | 2215–3852 | 23228–24529 | −2785 sampai −1148 |
| Tepi luar moat | 1.401 × 1.751 | 1645–3112 | 2132–3935 | 23145–24612 | −2868 sampai −1065 |
| Badan Wumen, ukuran kerja | 305 × 177 | 2255–2566 | 3759–3948 | 23755–24066 | −1241 sampai −1052 |

Rentang memakai minimum inklusif dan maksimum eksklusif. Rentangnya lebih besar daripada ukuran karena istana miring.

**Struktur yang menjorok:**
- Wumen menjorok 140 blok ke selatan garis tembok dan 40 blok melewati tepi moat.
- Menara sudut selebar 26 blok, bila dipakai, menonjol 13 blok dan masih berada di jalur tanah.

## 3. Jarak antarbatas

Jarak bersih antarblok terluar, bukan antarpusat. Tabel lengkap di `BOUNDARY_DISTANCES.csv`.

| Dari | Ke | C | C-barat |
|---|---|---:|---:|
| Duanmen | Vault | **32,0** | 32,0 |
| Wumen | Vault | 35,1 | 37,0 |
| Moat | Taman Timur | 38,0 | 75,0 |
| Moat | Militer | 103,9 | 67,0 |
| Moat | Vault | 69,0 | 70,2 |
| Moat | History Hall | 674 | 680 |
| Wumen | Duanmen | 307 | 307 |
| Duanmen | Tian'anmen | 100 | 100 |
| Tian'anmen | Daqingmen | 693 | 693 |
| Daqingmen | Zhengyangmen | 290 | 290 |
| Zhengyangmen | Yongdingmen | 1.730 | 1.730 |
| Moat | Garis timur Imperial City (usulan) | 18 | 55 |
| Moat | Garis barat daya Imperial City (usulan) | 63 | 26 |
| Moat | Zona danau Xiyuan (usulan) | 45 | 8 |
| Moat | Tembok utara Inner City | 732 | 732 |

### Duanmen dan Vault

| Arah badan Duanmen | Baris Z | Jarak ke Vault |
|---|---|---:|
| Sejajar grid, pusat (2426, 4284) | 4253–4316 | 32 |
| Mengikuti sumbu, pusat yang sama | 4249–4320 | **28**, melanggar |
| Mengikuti sumbu, digeser 4 blok ke selatan, pusat (2426, 4288) | 4253–4324 | 32 |

**Masalah Duanmen bukan lagi penghalang lokasi.** Kedua arah bisa memenuhi 32 blok. Pilihan arahnya tetap `UNRESOLVED`.

### Ruang akses
- **Di permukaan, Vault tidak menghalangi.** Atapnya rata dengan plaza. Pejalan dari Wumen ke Duanmen mendapat ruang terbuka sekitar 305 blok.
- Jarak 32 blok itu adalah ruang **fondasi dan penggalian**, bukan lebar jalan.
- Sela 38 blok antara moat dan Taman Timur cukup untuk jalur servis, tetapi tidak untuk tembok Imperial City beserta jalan di kedua sisinya.

## 4. Konflik satu per satu

| Objek | Hasil | Status |
|---|---|---|
| Duanmen – Vault | 32 blok untuk kedua arah badan | Terpenuhi, tepat di batas |
| Wumen – plaza selatan | 307 blok ke Duanmen | Terpenuhi |
| Tian'anmen – Daqingmen | 693 blok; plaza T muat | Terpenuhi |
| Tembok istana – Taman Timur | Tembok 142 blok, moat 38 blok | Terpenuhi; tembok Imperial City belum |
| History Hall | 674 blok dari moat | Terpenuhi |
| Jalan lingkar utara lama | Melintasi istana | Ada rute pengganti, bagian 6 |
| Jalur upacara | Semua pusat gerbang di sumbu 2,2° | Terpenuhi |
| Gerbang kota | Zhengyangmen (2473, 5501), Yongdingmen (2541, 7265) | Letak terpenuhi; sisi lain belum punya gerbang |
| Moat | **Terputus di Wumen**; badan gerbang menutup 24.392 blok air | Perlu sumber di barat dan pembuangan di timur |
| Drainase | Pembuangan ke Sungai Timur ada sketsanya; sumber dari danau hanya 68 blok | `UNRESOLVED`, ADR-007 |
| Vault di bawah plaza | Jalan upacara 41 blok menutup 9.881 blok² atap Vault tanpa lapisan penutup | `UNRESOLVED`, ADR-004 |
| Fondasi Duanmen | Jalur survei 32 blok di sekeliling Vault (blueprint 06) tepat menyentuh Duanmen | Perlu survei bersama |
| Kompleks bawah tanah baru | Belum punya denah | `BLOCKED`, ADR-004 |

## 5. Alternatif

![Alternatif lokasi](SITE-ALTERNATIVES-MAP.svg)

**Pencarian:** semua titik di Inner City pada jarak 10 blok, lalu tiap 1 blok di sekitar C. Syaratnya moat dan Wumen berjarak 32 blok dari semua situs lama, dan ada ruang jalan di utara dan barat.

- 8.783 dari 53.345 titik layak. Hampir semuanya di utara, Z 2810 atau kurang.
- Di selatan hanya ada satu **kantong sempit**: X 2305–2383, sampai Z 3039. C berada di sana.

| | **C** | C-barat | C-selatan | C-utara |
|---|---:|---:|---:|---:|
| Blok pusat | (2378, 3033) | (2341, 3033) | (2341, 3038) | (2378, 2750) |
| Jarak terkecil ke situs lama | 32,0 | 32,0 | 32,0 | 32,0 |
| Letak istana dari utara; asli 0,64 | 0,400 | 0,400 | 0,401 | **0,331** |
| Letak istana dari barat; asli 0,50–0,53 | 0,462 | 0,452 | 0,452 | 0,462 |
| Ruang di utara tembok istana | 858 | 858 | 863 | 575 |
| Plaza Tian'anmen – Z 5483 | 1.004 | 1.004 | 1.004 | 1.167 |
| Moat ke Taman Timur | 38 | 75 | 75 | 64 |
| Moat ke Militer | 104 | 67 | 67 | 148 |
| X Zhengyangmen | 2473 | 2436 | 2436 | 2484 |
| Rute pengganti jalan utara | Ada | Ada | Ada | Perlu disesuaikan |

Tidak layak: usulan paket (2600, 3275) dan proporsi peta (2583, 3462). Keduanya bertumpuk dengan Vault.

**C dibandingkan C-barat:**
- **Kelebihan C-barat:** tersedia 75 blok di timur, cukup untuk tembok Imperial City 9 blok dengan 33 blok di tiap sisi.
- **Kekurangannya:** zona danau tinggal 8 blok dari moat dan zona Shejitan 5 blok dari Duanmen, jadi keduanya harus diperkecil. Istana juga sedikit lebih jauh dari letak asli timur–barat.
- **Tembok timur punya jalan lain untuk C:** melingkari Taman Timur, seperti diusulkan sebelumnya. Itu tidak mengorbankan sisi barat.

Karena itu C tetap didahulukan, dan C-barat disimpan sebagai cadangan.

## 6. Pengganti jalan lingkar utara
Rute sepanjang 7.226 blok memutar di utara Imperial City, dari jalan lingkar barat ke jalan lingkar timur. Rute itu tidak menyentuh bangunan, moat, atau situs lama. Rinciannya di `NORTH-RING-REPLACEMENT-PLAN.md`.

## 7. Proporsi historis

| Ukuran | Survei asli | Kandidat C |
|---|---:|---:|
| Pusat istana, dari tembok utara kota | 0,64 | 0,40 |
| Tembok utara istana | 0,55 | 0,21 |
| Tembok selatan istana | 0,73 | 0,59 |
| Bagian ruang terbuka yang berada di utara istana | 0,67 | 0,34 |
| Skala ruang utara, blok per meter | – | 0,29 |
| Skala istana | – | 1,61 |
| Skala ruang selatan | – | 1,14 |

Pada kota asli, dua pertiga ruang di poros berada di utara istana. Pada rencana ini terbalik: dua pertiga berada di selatan.

| Akibat | Penjelasan | Alasan desain |
|---|---|---|
| Ruang utara | 858 blok untuk kawasan yang aslinya 2.956 m. Jingshan, Menara Genderang, dan Menara Lonceng harus rapat | Perluasan Utara menyediakan 1.300 blok lagi di luar tembok |
| Kawasan pemerintahan | Tersedia 1,26 juta blok² di kedua sisi plaza, selebar 762 dan 663 blok | Pada peta 1747–1776, deretan kantor memang mengapit plaza |
| Plaza selatan | 1.004 blok, lebih longgar daripada ruang lain | Jalur upacara menjadi pengalaman utama pemain |
| Inner dan Outer City | Istana lebih jauh dari Zhengyangmen dan Outer City | Jarak itu menampung History Hall dan Administrasi yang dipertahankan |
| Komposisi era Qianlong | Urutan bangunan di poros tetap benar; jaraknya tidak | Diberi label `EXPANDED_CANON` |

**Bisakah diperbaiki?** Tidak dengan menggeser istana. Batas utara Z 1400 masih usulan. Memindahkannya ke Z 600 menaikkan rasio menjadi 0,50, tetapi lebar dibanding kedalaman kota turun menjadi 0,79 (asli 1,24). Saya tidak menyarankannya.

## 8. Fakta, asumsi, dan keputusan

| Fakta terukur | Asumsi desain | Keputusan pemilik |
|---|---|---|
| Letak dan ukuran situs lama dari data kanonis | Jalur tanah 20, moat 80 | ADR-001, 005, 012, 015, 016, 017 |
| Footprint 1.201 × 1.551 dan rasternya | Ukuran semua badan gerbang | Vault, History Hall, dan distrik dipertahankan |
| Semua jarak di bagian 3 | Garis dan zona Imperial City | Menerima atau menolak lokasi C |
| Batas selatan letak layak, Z 3039 | Batas utara Z 1400 | Menerima rasio 0,40 |
| Rasio asli 0,64 dari survei Uno dan OpenStreetMap | Letak Menara Genderang | Menerima rute jalan pengganti |

Rasio asli memakai survei modern, jadi bukan ukuran langsung tahun 1790.

## 9. Rekomendasi

**Terima Kandidat C di (2378, 3033).** Alasannya:
- Memenuhi semua jarak minimal tanpa memindahkan satu pun situs lama.
- Hanya enam blok dari letak paling selatan yang mungkin, jadi sudah mendekati rasio terbaik yang bisa dicapai.
- Menyediakan plaza upacara lengkap sampai Z 5483.
- Menggesernya ke barat hanya memindahkan masalah dari timur ke barat.

**Syarat yang disarankan melekat pada penerimaan:**
1. Berlaku selama Vault, Taman Timur, dan Militer tidak dipindahkan. Bila berubah, ADR-002 dibuka kembali.
2. Muka utara Duanmen tidak boleh melewati Z 4253.
3. Rute pengganti jalan lingkar utara diterima sebagai arah, dengan rincian di ADR jalan.
4. Rasio 0,40 dicatat sebagai `EXPANDED_CANON`.
5. Vault, plaza, dan fondasi Duanmen dirancang dalam satu penampang sebelum blueprint.

**Keyakinan:** tinggi bahwa C layak dan hampir terbaik untuk syarat sekarang. Sedang bahwa ruang utara 858 blok cukup untuk semua bangunan yang direncanakan; itu belum diuji.

## 10. Konflik tersisa

| No. | Hal | Status | Diselesaikan lewat |
|---:|---|---|---|
| 1 | Tembok timur Imperial City; sela hanya 38 blok | `UNRESOLVED` | ADR batas Imperial City |
| 2 | Arah badan Duanmen dan gerbang lain | `UNRESOLVED` | Pekerjaan tersendiri |
| 3 | Bentuk dan tebal tembok istana | `UNRESOLVED` | Pekerjaan tersendiri |
| 4 | Gerbang di tembok barat untuk rute pengganti | `UNRESOLVED` | ADR jalan dan gerbang |
| 5 | Moat terputus di Wumen; sumber dan pembuangan | `UNRESOLVED` | ADR-007 |
| 6 | Atap Vault di bawah jalan upacara | `UNRESOLVED` | ADR-004 |
| 7 | Ruang utara: Jingshan dan dua menara | `UNRESOLVED` | ADR-008 dan denah utara |
| 8 | Jalan Qianmen dan Temple of Heaven | `UNRESOLVED` | ADR-015, daftar terbuka |

Tidak satu pun menghalangi pemilihan lokasi.

## 11. Batas audit
- Semua uji statis; belum ada uji di dalam Minecraft dan belum ada survei tanah.
- Ukuran badan gerbang adalah angka kerja. Bila Wumen lebih dalam, jaraknya ke Vault berkurang dan perlu diuji lagi.
