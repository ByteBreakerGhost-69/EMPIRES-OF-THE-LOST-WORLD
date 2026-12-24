# Usulan reservasi pengendalian banjir di dunia Java

Tanggal: 24 Desember 2026. Status dokumen: **proposal terpisah, menunggu tinjauan pemilik proyek**. Masterplan dan koordinat kanonis tidak diubah.

## 1. Keputusan pemilik

Pemilik memilih mencadangkan 110 km² tanah rendah di luar peta kota sebagai kawasan kandidat, lalu menambahkan koridor pengalihan dan jalur limpasan, 11,2 km². Jumlahnya **121,0 km²**, dengan status:

**PROVISIONAL FLOOD MANAGEMENT RESERVATION**

| Yang diputuskan | Yang tidak diputuskan |
|---|---|
| Zona R, J, dan L dicadangkan sementara di dunia Java | Lahan itu cocok menampung atau mengalirkan air |
| Penempatan final permukiman ditunda di kawasan yang berpotensi berbenturan | Permukiman dihapus, dipindah, atau dikurangi |
| Usulan ditinjau sebagai proposal | Alternatif D disahkan |
| Patokan survei: tanah tampungan paling banyak 1 blok di atas andaian | Tanahnya sudah memenuhi patokan itu |

- **ADR-007 tetap PROPOSED / REQUIRES REVISION.** Alternatif D belum memenuhi dua dari sepuluh skenario wajib: kegagalan hulu total, dan kegagalan hulu bersama jalur timur.
- **Reservasi ini tidak berlaku di Bedrock.** Wilayahnya berada di luar batas dunia Bedrock.

## 2. Peta dan penggunaan lahan

![Peta reservasi](RESERVATION-MAP.svg)

| Penggunaan | Luas, km² | Bagian dari tanah di luar kota | Permukiman |
|---|---|---|---|
| Tampungan kandidat (R1–R4) | 109,8 | 43,9% | Penempatan final ditunda |
| Koridor pengalihan kandidat (J1–J5) | 5,1 | 2,0% | Penempatan final ditunda |
| Jalur limpasan (L1–L3) | 6,2 | 2,5% | Penempatan final ditunda |
| **Jumlah reservasi sementara** | **121,0** | **48,4%** | |
| Belum dapat dipastikan (U1–U5) | 34,5 | 13,8% | Penempatan final ditunda |
| **Masih dapat dikembangkan (D1–D2)** | **94,5** | 37,8% | Calon lokasi boleh dicari |
| Peta kota | 50,0 | – | Tidak berlaku |
| **Jumlah dunia Java wilayah Qing** | **300,0** | | |

- **Luas di tabel ini dibulatkan untuk dibaca.** Jumlahnya dihitung dari luas tepat; lihat bagian 3.
- **110 km² adalah pembulatan dari 109,8**, yaitu tampungannya saja. Koridor dan jalur limpasan ditambahkan pemilik sesudahnya.
- **Batas koridor dan jalur limpasan masih asumsi kerja.** Mencadangkannya tidak membuat letak atau lebarnya sudah pasti.
- **Zona U di luar reservasi**, tetapi penempatan final permukiman di sana tetap ditunda.
- **"Masih dapat dikembangkan" bukan "aman dari banjir".** Artinya hanya tidak dipakai alternatif D. Model tidak menghitung banjir di D1 dan D2.

## 3. Aturan Penghitungan Luas, Tumpang Tindih, dan Pembulatan

1. **Total dihitung dari geometri bersih.** Area yang sama tidak pernah dihitung dua kali.
2. **Setiap petak dihitung satu kali.** Seluruh 300 km² dibagi menjadi 120.000 petak berukuran 50 × 50 blok. Setiap petak masuk ke tepat satu zona. Bila beberapa zona menutupinya, petak itu milik zona yang lebih dulu dalam urutan: peta kota, R, J, L, U, lalu D.
3. **Presisi penuh sampai akhir.** Luas zona disimpan tanpa pembulatan. Pembulatan hanya dilakukan sesudah seluruh luas bersih dijumlahkan.
4. **Angka zona yang sudah dibulatkan tidak boleh dijumlahkan** untuk memperoleh total resmi.

**Tumpang tindih di dalam reservasi hanya satu:** koridor J2 melintasi jalur limpasan L1 seluas **0,4 km²**. Area itu dihitung satu kali, sebagai bagian koridor pengalihan.

| Zona | Luas bruto, km² | Dihitung di zona lain | Luas bersih, km² |
|---|---|---|---|
| J2, sungai dari bendung ke kota | 0,4 | 0 | 0,4 |
| L1, limpasan di atas tanggul utara | 1,5 | 0,4 di J2 | **1,1** |

**Total resmi:**

| Bagian | Luas bersih tepat, km² | Dibulatkan untuk dibaca |
|---|---|---|
| Tampungan, R | 109,780 | 109,8 |
| Koridor pengalihan, J | 5,055 | 5,1 |
| Jalur limpasan, L | 6,160 | 6,2 |
| **Jumlah** | **120,995** | **121,0** |

Kolom terakhir bila dijumlahkan memberi 121,1. **Angka itu bukan total resmi**; selisih 0,1 km² berasal dari pembulatan, bukan dari lahan.

Zona di luar reservasi mengikuti aturan yang sama. Semua tumpang tindih ada di [`ZONE_OVERLAPS.csv`](ZONE_OVERLAPS.csv), dan totalnya di [`AREA_TOTALS.csv`](AREA_TOTALS.csv).

## 4. Kawasan kandidat

| Zona | Fungsi | Lokal X | Lokal Z | Dunia X | Dunia Z | km² |
|---|---|---|---|---|---|---|
| R1 | Calon retensi barat | −2300–4300 | −9700 – −2700 | 19200–25800 | −14700 – −7700 | 46,2 |
| R2 | Calon retensi timur | 5200–7400 | −9700 – −2700 | 26700–28900 | −14700 – −7700 | 15,4 |
| R3 | Calon dataran banjir timur | 5200–7400 | −2500–9900 | 26700–28900 | −7500–4900 | 27,3 |
| R4 | Calon telaga tenggara | 5200–7400 | 10200–19700 | 26700–28900 | 5200–14700 | 20,9 |

**Jalur pengalihan:** kolam bendung dan ambangnya (J1), sungai ke kota (J2), penghubung antartampungan (J3, J4), dan sungai hilir (J5).

**Jalur limpasan:** di atas tanggul utara (L1), tepi timur sungai (L2), dan pelimpah telaga ke selatan (L3). L1 dan L2 bekerja saat pengalihan gagal atau tampungan penuh. **Keduanya bukan jalur aman**, dan L1 menuju kota. Mencadangkan lahannya tidak mengatasi dua skenario yang gagal.

Semua batas zona: [`RESERVATION_ZONES.csv`](RESERVATION_ZONES.csv).

## 5. Mengapa sebagian lahan belum bisa dipastikan

| Zona | km² | Yang belum diketahui |
|---|---|---|
| U1, hulu bendung | 5,4 | Tanggul pengarah yang membawa 2.200 m³/detik ke bendung belum dirancang |
| U2, antara bendung dan kota | 18,9 | Sebaran air bila bendung gagal, dan letak jalan dari Deshengmen dan Andingmen |
| U3, pinggiran tampungan dan tepi dunia | 7,7 | Tapak tanggul Y 65 |
| U4, tepi barat sungai hilir | 2,0 | Lebar sempadan |
| U5, jalur air masuk dari barat | 0,5 | Rute pasokan di luar peta |

Batas zona J, L, U, dan D adalah asumsi kerja proposal ini, bukan hasil survei.

## 6. Permukiman Java

Rencana **24–36 permukiman tetap berlaku seluruhnya**. Tidak satu pun punya koordinat, jadi jumlah yang berbenturan belum bisa dihitung. Yang bisa ditandai hanya kawasannya.

| Kawasan | Potensi benturan | Perlakuan sekarang |
|---|---|---|
| R1–R4, 109,8 km² | **Tinggi.** Terendam saat banjir ekstrem | Tunda penempatan final |
| J dan L, 11,2 km² | **Tinggi.** Bendung, sungai, atau limpasan | Tunda penempatan final |
| U1–U5, 34,5 km² | Belum diketahui | Tunda penempatan final |
| D1–D2, 94,5 km² | Tidak berbenturan dengan alternatif D | Calon lokasi boleh dicari; final menunggu survei |

Total kawasan yang ditunda: **155,5 km²**.

## 7. Yang harus diverifikasi

Ketinggian dan kondisi tanah **belum diperiksa di zona mana pun**. Uji tambahan memberi batas awal untuk survei, dengan seluruh tanah luar dinaikkan merata:

| Tanah di atas andaian | Pengalihan bekerja | Pengalihan hulu gagal |
|---|---|---|
| 0 | Terpenuhi; sungai 63,22 | Sungai meluap; moat 62,88 |
| 0,5 blok | Terpenuhi; 63,22 | Sungai meluap; moat 62,88 |
| **1 blok** | **Terpenuhi; 63,22** | **Sungai meluap; moat 62,89** |
| 1,5 blok | Terpenuhi; 63,32 | **Moat 63,53, melewati batas** |
| 2 blok | **Sungai meluap; 64,20** | **Moat 64,07, melewati batas** |

**Patokan survei, diterima pemilik pada 24 Desember 2026: paling banyak 1 blok di atas andaian.**

| Zona | Andaian | Rata-rata tanah paling tinggi |
|---|---|---|
| R1, R2 | Y 60,5 | Y 61,5 |
| R3 | Y 61,5 di utara, 60,5 di selatan | Y 62,5 dan 61,5 |
| R4 | Y 60 | Y 61 |

- **Memenuhi patokan tidak berarti aman.** Pada 1 blok pun, sungai tetap meluap bila pengalihan hulu gagal.
- Ujinya menaikkan semua tanah secara merata. Bila hasil survei tidak merata, hitungannya harus diulang dengan tanah yang sebenarnya.

| Pemeriksaan | Mengapa perlu |
|---|---|
| Ketinggian tanah pada medan Java yang sebenarnya | Menentukan daya tampung |
| Relief paling banyak 6 blok per 128 dan 12 per 512 | Syarat kanonis tanah rendah |
| Muka air tanah, acuan Y 58 | Air yang sudah ada mengurangi daya tampung |
| Resapan tanah | Menentukan berapa lama air tertinggal |
| Kekuatan tanah di bawah tanggul | Tanggul belum punya rancangan |
| Penerima air sesudah tepi selatan | Tidak ada dalam data |

**Bila tanahnya ternyata lebih tinggi, reservasi harus ditinjau ulang**, bukan otomatis digali.

## 8. Kapan reservasi berubah

| Kejadian | Akibat |
|---|---|
| Survei memenuhi patokan, dan dua skenario yang gagal teratasi | Pemilik dapat mempertimbangkan pengesahan |
| Survei tidak memenuhi patokan | Batas zona atau alternatifnya ditinjau ulang |
| Pemilik memilih alternatif lain | Reservasi dilepas; penundaan permukiman dicabut |

## 9. Yang ditinjau pemilik

Reservasi, koridor, jalur limpasan, dan patokan survei sudah diputuskan. Yang masih menunggu keputusan:

- Rancangan penerima air di hilir. Lahannya sudah dicadangkan pemilik sebagai reservasi tersendiri; [usulannya](../SOUTHERN_RECEIVER/SOUTHERN-RECEIVER-PROPOSAL.md) memakai 53,8 km² di D2. Reservasi 121,0 km² di dokumen ini tidak berubah. Untuk D2, pakai [tabel lahan gabungan](../SOUTHERN_RECEIVER/COMBINED_LAND_USE.csv): yang masih dapat dikembangkan tinggal 39,32 km², bukan 94,5.
- Syarat batas resmi untuk Bedrock.

## 10. Data

[Zona](RESERVATION_ZONES.csv), [penggunaan lahan](LAND_USE.csv), [tumpang tindih](ZONE_OVERLAPS.csv), [total luas](AREA_TOTALS.csv), [uji ketinggian tanah](GROUND_SENSITIVITY.csv), dan [cara menjalankan](README.md). Dasar hitungan: [studi pengalihan](../EXTREME_FLOOD_DIVERSION/EXTREME-FLOOD-DIVERSION-REPORT.md).
