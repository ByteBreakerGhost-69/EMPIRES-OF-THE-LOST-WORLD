# Laporan Konstruksi Pertama: Jingren Gong (景仁宫)

Tanggal: 25 Desember 2026, pukul 14.48 sampai 14.54. Dunia: **EMPIRES OF THE LOST WORLD**.

**Hasil: berhasil dalam satu percobaan.** Jingren Gong revisi 3 berdiri di dunia produksi. Ke-40.197 bloknya sama persis dengan blueprint, dan tidak ada satu blok pun yang berubah di luar footprint.

![Jingren Gong di dunia produksi](../../../mod-java/QA/acceptance/first_construction/production/10_compound_southeast.jpg)

## 1. Pelaksanaan

| Instruksi pemilik | Hasil |
|---|---|
| Verifikasi backup 0003 | Hash cocok, dan terbukti memulihkan dunia yang sama |
| Izin satu kali | Dicatat dengan kata-kata pemilik, dipakai sekali, lalu terkunci lagi |
| Pasang seluruh struktur | 585 dari 585 langkah, dalam 9,3 detik |
| Pantau dan simpan progres | Setiap langkah tercatat di [jurnal](../../../mod-java/QA/acceptance/first_construction/journal.txt); dunia disimpan 7 kali |
| Berhenti bila ada masalah | Tidak terjadi: 0 crash, 0 langkah diulang, rollback tidak dipakai |
| Periksa semua blok | 40.197 dari 40.197 benar, dibaca dengan dua cara |
| Tidak membangun yang lain | 0 blok di luar footprint; tanpa Gerbang Chengqian dan tanpa NPC |
| Backup baru | 0004, terbukti bisa dipulihkan |

## 2. Pemeriksaan blok

| Pemeriksaan | Hasil |
|---|---|
| Oleh mod, saat selesai dan setelah dunia dibuka lagi | Sama dengan blueprint |
| Dari berkas dunia, tanpa Minecraft | 40.197 benar, 0 salah |
| Pembacaan kedua yang terpisah, dengan [`recheck_building.py`](../../../mod-java/tools/recheck_building.py) | 40.197 benar, 0 salah |
| Berubah di luar footprint, dari 1.160 chunk | 0 |
| Berubah di dalam footprint tetapi bukan blueprint | 0 |
| Seed, generator, aturan gim, titik lahir, posisi pemain | Tidak berubah |

Blok yang benar-benar diganti berjumlah 40.183. Sisanya sudah sama dengan tanah aslinya.

| Letak | X | Y | Z |
|---|---|---|---|
| Blok bangunan | 23970 sampai 24048 | 59 sampai 85 | −2404 sampai −2313 |
| Pusat aula utama | 24009 | halaman 64 | −2359 |

## 3. Gambar dari dunia produksi

| Gerbang | Aula utama | Atap |
|---|---|---|
| ![Gerbang](../../../mod-java/QA/acceptance/first_construction/production/20_gate.jpg) | ![Aula utama](../../../mod-java/QA/acceptance/first_construction/production/22_main_hall_front.jpg) | ![Atap](../../../mod-java/QA/acceptance/first_construction/production/24_roof.jpg) |
| **Singgasana** | **Kamar tidur** | **Halaman belakang** |
| ![Singgasana](../../../mod-java/QA/acceptance/first_construction/production/30_throne.jpg) | ![Kamar tidur](../../../mod-java/QA/acceptance/first_construction/production/34_bedroom.jpg) | ![Halaman belakang](../../../mod-java/QA/acceptance/first_construction/production/50_rear_court.jpg) |
| **Dari atas** | **Halaman depan** | **Dari barat daya** |
| ![Dari atas](../../../mod-java/QA/acceptance/first_construction/production/12_top.jpg) | ![Halaman depan](../../../mod-java/QA/acceptance/first_construction/production/21_front_court.jpg) | ![Dari barat daya](../../../mod-java/QA/acceptance/first_construction/production/11_compound_southwest.jpg) |

Gambar dilihat langsung: tidak ada tekstur hilang, blok melayang, atau lubang di atap. Di gambar dari atas, tepi kanan padang rumput belum selesai digambar layar; berkas dunianya utuh. Dari 17 ruang, dua yang difoto di dunia produksi. Semua ruang sudah difoto saat gladi bersih, dan bloknya sama.

## 4. Status dunia produksi

| Hal | Keadaan |
|---|---|
| Bangunan | Jingren Gong, satu-satunya |
| Izin konstruksi | **Tidak ada yang berlaku.** Bangunan lain memerlukan izin baru |
| Sidik jari dunia | `96f793d17bb7ec90b87518a37a4dcfe723d872dbdf51fd77151b039655385b09` |
| Backup 0004, lokal dan awan | `4069c5c25996fcc1801f2b688fba139ed4c3f5bfcf0c4f5aff5affe9db21f612` |
| Backup 0001 sampai 0003 | Tidak berubah; isinya dunia kosong sebelum konstruksi |

**Salinan awan backup 0004 sudah diuji.** File diunduh kembali dari awan, hash-nya cocok, dan dunia yang dipulihkan di folder terpisah memuat ke-40.197 blok dengan benar.

Rollback tetap tersedia tanpa izin, selama belum ada yang mengubah bangunannya.

## 5. Melihat bangunannya

> **Jangan membuka dunia ini tanpa mod proyek.** Minecraft akan menghapus ke-14.276 blok kustom di setiap bagian yang dimuatnya.

Pakai Minecraft Java 1.21.1 dengan Fabric, mod proyek 0.8.0, Fabric API, dan GeckoLib. Perintah ini membawa Anda ke depan gerbang:

```text
/tp @s 24009 65 -2303 180 0
```

## 6. Yang masih terbuka

- **NPC belum ditempatkan.** Itu memerlukan izin tersendiri.
- Sebelum bangunan kedua, alat gladi dan pembanding perlu disesuaikan. Sekarang keduanya menganggap dunia asal datar dan kosong.
- Dua kekurangan kecil alat dari audit sebelumnya belum diperbaiki. Keduanya tidak muncul pada konstruksi ini.
- 12 kotak Gerbang Chengqian diselesaikan saat gerbang itu digambar.
- Tinggi, perabot, dan ornamen tetap asumsi desain, bukan fakta sejarah.
