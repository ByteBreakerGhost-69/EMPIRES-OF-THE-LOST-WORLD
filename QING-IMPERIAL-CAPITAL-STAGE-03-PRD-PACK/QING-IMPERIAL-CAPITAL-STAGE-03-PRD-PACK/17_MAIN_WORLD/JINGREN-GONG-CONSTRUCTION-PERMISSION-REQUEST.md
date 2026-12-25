# Permintaan Izin Konstruksi: Jingren Gong

Tanggal: 25 Desember 2026. Diajukan kembali setelah tinjauan pemilik. Status: **diberikan pemilik pada 25 Desember 2026 dan sudah terpakai**. Hasilnya: [laporan konstruksi](JINGREN-GONG-FIRST-CONSTRUCTION-REPORT.md). Isi di bawah adalah permintaan sebelum izin diberikan.

**Semua persiapan selesai. Yang belum ada hanya izin Anda.** Persetujuan koordinat dan blueprint tidak dihitung sebagai izin membangun.

![Hasil gladi di salinan dunia produksi](../../../mod-java/QA/acceptance/production/built/production/10_compound_southeast.jpg)

## 1. Yang diminta

Izin untuk memasang **satu** bangunan di dunia produksi:

| Hal | Isi |
|---|---|
| Bangunan | Seluruh kompleks Jingren Gong, blueprint revisi 3 |
| Dunia | EMPIRES OF THE LOST WORLD |
| Pusat aula utama | (24009, −2359), [ADR-018](../../../docs/decisions/ADR-018-JINGREN-GONG-PLACEMENT.md) |
| Area | 79 × 95 blok: X 23970 sampai 24048, Z −2407 sampai −2313 |
| Halaman | Y 64 |
| Isi | 40.197 blok: 13 bangunan beratap, 17 ruang berperabot |

**Tidak termasuk:** istana lain, Gerbang Chengqian, perubahan medan, dan penempatan NPC. NPC bisa ditambahkan setelah Anda melihat bangunannya.

**(24009, −2359) adalah pusat aula utama, bukan pusat geometris kompleks.** Tengah area 79 × 95 ada satu blok di utaranya, di Z −2360. Area ini persis yang disurvei dan digladi.

## 2. Kesiapan

| Syarat | Keadaan |
|---|---|
| Koordinat dan blueprint | Ditetapkan pemilik |
| Lahan | Rata di Y 64, tanpa air dan tanpa benturan |
| Alat | Mod 0.8.0, identik dengan yang diuji; 38 dari 38 uji server lulus. Hanya memuat satu blueprint, yaitu Jingren Gong revisi 3 |
| Izin khusus produksi | Dibuat, dan **masih terkunci** |
| Backup | Lokal 0001, 0002, dan **0003 yang terakhir**, ditambah salinan di awan. Semuanya memulihkan dunia yang sama |
| Rollback | Diuji di jalur produksi, juga tanpa berkas izin |
| Pemeriksaan pada dunia asli | Hanya satu hal terbuka: *"the owner has not given permission to build"* |

| Sidik jari sebelum pemasangan | SHA-256 |
|---|---|
| Dunia produksi, 14 berkas | `1335aff6490e68d70bd2ef7513e6fd9b44405cab2071c85d0305e4e50acef1ad` |
| Backup 0001, 0002, 0003, dan awan | `b55fa1f97d53b3572c29f42d62ed2b78724ba1c5c10deb1bb700ced7718dccc0` |
| Blueprint revisi 3 | `e1aedcebd3e3dc703eda1a91cc21b7abb3bd41929205c1c2a3dd63fb9928d7e6` |
| Mod 0.8.0 | `b99f6009149004f02d4a35e090c4f107204830c05e654688b1f76e81b954b09d` |

Semua backup identik karena dunia belum berubah sejak dibuat.

## 3. Cara kerja kuncinya

Dunia produksi terbuka hanya bila **dua** hal ada:

1. Keputusan Anda, dengan kata-kata Anda sendiri, tercatat di [`CONSTRUCTION-PERMISSION.json`](CONSTRUCTION-PERMISSION.json).
2. Berkas izin di dalam dunia, yang hanya ditulis alat setelah nomor 1 ada dan semua pemeriksaan lolos.

Izin itu berlaku **hanya untuk Jingren Gong**: satu blueprint, satu titik, satu arah, dan satu folder dunia. Mod membacanya lagi sebelum setiap pekerjaan.

**Satu izin berlaku untuk satu percobaan.** Sesudahnya dunia langsung terkunci lagi, berhasil atau tidak. Percobaan kedua memerlukan izin baru.

Kunci ini mencegah kekeliruan. Ia tidak menahan orang yang sengaja mengubah berkas di PC ini.

## 4. Gladi jalur produksi

Dijalankan di salinan yang **tetap bernama** EMPIRES OF THE LOST WORLD, dengan perintah yang sama seperti nanti.

| Uji | Hasil |
|---|---|
| Sepuluh percobaan tanpa izin yang benar | Semuanya ditolak, tidak ada blok yang berubah |
| Pemasangan lengkap | 10,7 detik, sama persis dengan blueprint |
| Berkas dunia dibaca tanpa Minecraft | 40.200 sel bangunan benar, 0 salah; 0 blok berubah di luar bangunan |
| Rollback tanpa izin | 0 blok berbeda dari kondisi awal |
| Aturan gim, titik lahir, dan posisi pemain | Tidak berubah |
| Gambar | Dilihat langsung; tidak ada tekstur hilang atau blok melayang |

Yang wajar ikut berubah: waktu di dunia maju sekitar satu setengah menit, dan Minecraft mencatat daftar mod yang aktif.

### Tiga kegagalan yang disengaja

| Kegagalan | Yang dilakukan alat |
|---|---|
| Proses Minecraft dimatikan pada 51% | Berhenti, terkunci, footprint dipulihkan; 0 blok berbeda |
| Hasil akhir tidak cocok: satu blok atap hilang | Berhenti, terkunci, footprint dipulihkan; 0 blok berbeda |
| Ada blok asing di dalam footprint | Berhenti dan terkunci. Rollback dinilai **tidak aman**, jadi tidak ada lagi yang disentuh |

**Ditemukan saat persiapan:** alat penguji lama mengubah waktu, cuaca, dan aturan gim setiap kali membuka dunia. Untuk salinan itu tidak masalah, tetapi tidak boleh terjadi di dunia produksi. Jalur produksi sekarang memakai penguji sendiri yang tidak menyentuhnya.

## 5. Yang terjadi setelah izin diberikan

1. Kata-kata izin Anda dicatat, dan backup diperiksa sekali lagi. Bila dunia sudah berubah sejak backup terakhir, alat berhenti.
2. Kompleks dipasang lengkap, lalu dunia ditutup, dibuka lagi, dan diperiksa.
3. Berkas dunia dibandingkan dengan blueprint, blok demi blok.
4. Backup 0004 dibuat. Anda menerima gambar dan laporan hasilnya.

Tutup Minecraft selama proses ini.

### Bila gagal atau tidak cocok
1. Alat **berhenti** dan mengunci dunia. Pemasangan tidak pernah dilanjutkan otomatis.
2. Alat memeriksa berkas dunia, apakah rollback aman:
   - setiap sel bangunan berisi blok lama atau blok blueprint;
   - tidak ada yang berubah di luar area;
   - backup milik alat utuh.
3. **Bila aman,** hanya footprint Jingren Gong yang dipulihkan, lalu dibandingkan lagi dengan kondisi awal.
4. **Bila tidak aman,** tidak ada lagi yang disentuh, dan Anda menerima laporannya.

## 6. Batas

- Hanya diuji untuk satu pemain. Listrik padam sungguhan tidak dicoba.
- Rencana Gerbang Chengqian memakai 12 kotak lorong utara. Itu pekerjaan desain gerbang, dan Jingren Gong tidak digeser.
- `SITE_PLACEMENT_MASTER.json` masih memuat Forbidden City lama. Penggantiannya memerlukan persetujuan tersendiri menurut ADR-002.
- Tinggi, perabot, dan ornamen tetap asumsi desain, bukan fakta sejarah.

## 7. Keputusan yang diperlukan

> Saya memberi izin konstruksi untuk seluruh kompleks Jingren Gong, blueprint revisi 3, di dunia produksi EMPIRES OF THE LOST WORLD pada (24009, −2359).

Balas dengan kalimat itu, atau dengan kata-kata Anda sendiri yang sama jelasnya. **Sebelum itu tidak ada blok yang dipasang.**
