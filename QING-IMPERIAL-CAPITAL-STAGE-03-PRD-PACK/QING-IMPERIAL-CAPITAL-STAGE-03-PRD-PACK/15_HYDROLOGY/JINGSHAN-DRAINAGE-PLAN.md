# Rencana drainase Jingshan dan Shouhuang

Status: **PROPOSED**. Tata ruang Alternatif 2 tidak diubah. Dinding mengikuti [revisi terbaru](../14_NORTH_AXIS/JINGSHAN-WALL-REVISION.md).

![Denah](JINGSHAN-DRAINAGE-PLAN.svg)

## Hubungan dengan moat
- Dasar saluran tetap di **Y 63 sampai bibir moat**. Air lalu jatuh ke moat sisi barat (62,30) atau timur (62,21), jadi tersisa 0,7–0,8 blok.
- **Moat di atas Y 63 menutup keluaran.** Dengan cadangan banjir terbaru, badai rancangan hanya mencapai 62,69 dan hujan 300 mm 62,92, jadi keluaran tetap terbuka.
- **Koreksi: keluaran juga terhalang tanpa ada komponen yang gagal.** Hujan 200 mm dalam 6 jam membawa moat ke 63,19 selama 3 jam, dan badai kedua ke 63,34 selama 27 jam. Versi sebelumnya menulis bahwa ini hanya terjadi bila pengaman gagal; itu salah.
- Dengan gelombang Sungai Timur berpuncak 250 m³/detik: moat 62,55 pada badai rancangan, jadi keluaran terbuka; 63,11 selama 2,1 jam bila puncaknya bersamaan dengan hujan 6 jam ([laporan](EAST_RIVER_FLOOD/EAST-RIVER-FLOOD-REPORT.md), bagian 10).
- Pada banjir ekstrem 2.200 m³/detik dengan [pengalihan alternatif D](EXTREME_FLOOD_DIVERSION/EXTREME-FLOOD-DIVERSION-REPORT.md): moat 62,64, keluaran terbuka. Bila pengalihan hulu dan jalur timur gagal bersamaan, moat 64,61 dan keluaran tertutup 87,7 jam.
- Bila komponen gagal: 63,27 (kedua petak utara), 63,50 (pintu X2 di rancangan lama; di revisi 1 hanya bila sambungannya tersumbat penuh), dan 64,00 (katup sungai). Pintu satu arah **wajib**, bukan pelengkap.
- **Air tertampung di saluran kaki.** Saat keluaran terhalang, muka air saluran naik sampai paling tinggi 63,77 pada kegagalan yang diuji, di bawah tepi Y 64. Rincian: [audit akhir](SYSTEM_C_FINAL_REVIEW/ADR-007-DECISION-READINESS-REPORT.md) bagian 6.
- Angka lama, 63,43 dan keluaran tertutup 15–31 jam, berasal dari sebelum pengaman banjir ditambahkan.
- Air yang merembes lewat tanah tidak sempat mencapai dinding selama banjir 31 jam pada tanah pasir lanauan.

## Kapasitas saat hujan 100 mm per jam

| Saluran | Perlu | Mampu, setengah penuh |
|---|---|---|
| Bukit, tiap sisi, lebar 3 | 0,28 m³/detik | 1,13 m³/detik |
| Halaman Shouhuang, tiap sisi, lebar 2 | 0,28 m³/detik | 0,70 m³/detik |

## Bila keluaran tertutup selama hujan 200 mm

| | Air yang datang | Ruang |
|---|---|---|
| Bukit | 2.011 m³ | 2.520 m³ di dalam saluran bukit: cukup |
| Halaman Shouhuang | 4.001 m³ | Tidak ada: tergenang sampai 18 cm |

Lantai bangunan Shouhuang karena itu paling rendah Y 65. Kedua saluran halaman tetap usulan baru dan belum ada di ADR-008.

## Lapisan pengering
- Lapisan kerikil 1 blok mengikuti tangga batu di punggung dinding. Lapisan itu dan lubang air tiap 4 blok mampu mengalirkan jauh lebih banyak daripada rembesan yang dihitung, yaitu paling banyak 0,06 liter per detik per blok dinding.
- Kapasitas bukan masalahnya; **penyumbatan** yang berbahaya. Kerikil memerlukan lapisan saringan pasir, dan setiap pipa memerlukan lubang periksa.
- Dua jalur pengering dipisah, supaya satu yang tersumbat tidak mematikan keduanya.
- Pipa pengumpul terletak di atas telapak, Y 64. Air setinggi itu di belakang dinding sudah diperiksa dan memenuhi patokan normal.
- Kegagalan pengering diperiksa sampai tanah jenuh penuh. Dindingnya masih memenuhi patokan ekstrem, tetapi longsoran pada tanah 28° tanpa kohesi tidak.

## Kejenuhan tanah

| Keadaan, tinggi bagian basah di tengah bukit | Lanau | Pasir lanauan | Pasir |
|---|---|---|---|
| Hujan 100 mm/hari, tanpa lapisan kedap | Sampai permukaan | Sampai permukaan | 4,0 |
| Dengan lapisan yang menahan 90% | Sampai permukaan | 4,0 | 1,3 |

Bila pengering tersumbat pada hujan 100 mm per hari, tanah di belakang dinding penuh air dalam 2–5 hari tanpa lapisan kedap, dan 22–48 hari dengan lapisan kedap. Timbunan lanau tidak disarankan.
