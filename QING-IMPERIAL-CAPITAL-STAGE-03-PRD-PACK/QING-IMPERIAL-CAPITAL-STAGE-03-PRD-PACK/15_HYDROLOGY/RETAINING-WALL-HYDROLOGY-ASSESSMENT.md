# Dinding penahan dan fondasi Jingshan

Status: **PROPOSED**. Hitungan dengan asumsi, bukan verifikasi teknik.

**Kedua dinding belum boleh dinyatakan aman.** Rancangan ADR-008 sekarang gagal di ketujuh keadaan air. Rancangan pengganti memenuhi patokan dinding, tetapi penurunan tanahnya masih melewati batas dan tanahnya belum disurvei.

## Patokan yang diusulkan

| Keadaan | Geser | Guling | Daya dukung | Pergeseran gaya |
|---|---|---|---|---|
| Normal | 1,5 | 2,0 | 3,0 | 1/6 telapak |
| Terganggu | 1,3 | 1,5 | 2,5 | 1/4 |
| Ekstrem | 1,1 | 1,3 | 2,0 | 1/3 |

Tambahan: lereng 1,5 saat kering dan 1,1 saat sangat basah; penurunan paling besar 50 mm. Patokan ini usulan. Pedoman teknik resmi tidak bisa dibuka untuk memeriksanya.

## Rancangan ADR-008 sekarang: telapak 11 dan 9
Geser / guling / daya dukung, sudut geser tanah 30°:

| Keadaan | Utara | Selatan | Hasil |
|---|---|---|---|
| Drainase bekerja, moat 62,3 | 1,67 / 4,47 / **2,21** | 1,65 / 4,40 / **2,42** | Gagal |
| Drainase bekerja, moat 63 | 1,66 / 4,33 / **2,04** | 1,63 / 4,22 / **2,20** | Gagal |
| Drainase bekerja, moat 64 | 1,60 / 3,78 / **2,02** | 1,56 / 3,60 / **2,18** | Gagal |
| Setengah tersumbat, moat 62,3 | 1,46 / 3,27 / **1,85** | 1,46 / 3,33 / **2,06** | Gagal |
| Setengah tersumbat, moat 64 | 1,44 / 3,09 / **1,72** | 1,44 / 3,10 / **1,93** | Gagal |
| Jenuh penuh | **1,09** / 2,24 / **0,96** | 1,11 / 2,31 / **1,16** | Gagal |
| Jenuh penuh, moat surut cepat | 1,10 / 2,25 / **1,02** | 1,12 / 2,34 / **1,23** | Gagal |

Daya dukung di bawah 1 berarti tanahnya runtuh menurut hitungan ini.

**Usulan pertama saya, telapak 15 dan 11, juga tidak cukup.** Utara masih gagal pada moat Y 63 (2,98), dan selatan gagal di tiga keadaan. Perhitungan lama belum memasukkan air moat setinggi itu.

## Rancangan pengganti: telapak 15 dan 13

| Bagian | Perubahan |
|---|---|
| Telapak | Utara 15, selatan 13, dilebarkan ke dalam bukit |
| Isian di belakang dinding | Kerikil padat, sudut geser 35° |
| Bawah telapak | Bantalan kerikil padat setebal 3 blok |
| Muka dinding, tinggi, bangunan | **Tidak berubah** |

| Keadaan | Utara | Selatan |
|---|---|---|
| Drainase bekerja, moat 63 | 2,44 / 6,76 / 6,41 | 2,45 / 6,75 / 7,10 |
| Setengah tersumbat, moat 64 | 2,10 / 4,21 / 6,31 | 2,16 / 4,37 / 7,04 |
| Jenuh penuh | 1,55 / 2,95 / 4,67 | 1,64 / 3,17 / 5,86 |

Ketujuh keadaan memenuhi patokan dinding, juga pada tanah yang lebih lemah (28°).

## Yang masih menghalangi

| Pemeriksaan | Hasil | Status |
|---|---|---|
| Penurunan, tanah dipadatkan (60 MPa) | 58 mm utara, 42 mm selatan | **Utara gagal** |
| Penurunan, tanah biasa (30 MPa) | 116 dan 84 mm | **Gagal** |
| Longsoran dalam, 30°: kering / basah / sangat basah | 1,73 / 1,43 / 1,14 utara; 1,69 / 1,40 / 1,11 selatan | Memenuhi, tipis |
| Longsoran permukaan lereng 1:2 tanpa kohesi | 1,15 kering, 0,72 sangat basah | **Gagal** |
| Lereng yang sama dengan tanah padat berkohesi 10 kPa | 1,81 dan 1,38 | Memenuhi |
| Jenis tanah, gempa, kekuatan batu, aliran di bawah telapak | – | **Belum diperiksa** |

Bukit karena itu memerlukan penutup tanah padat berkohesi setebal 2 blok, dan fondasi utara memerlukan tanah yang lebih kaku atau penurunan yang direncanakan.

## Asumsi
1 blok = 1 m; tanah 19 dan 20,5 kN/m³; batu 23 kN/m³; beban atas 5 kPa; koefisien gesek 0,5; air di kaki dinding setinggi dasar saluran Y 63 walau pengering bekerja. Angka penurunan hanya petunjuk kasar.

Di Minecraft dinding tidak menahan beban. Hitungan ini menjaga bentuknya masuk akal.

Data: [WALL_WATER_STATES.csv](WALL_WATER_STATES.csv), [SLOPE_CHECK.csv](SLOPE_CHECK.csv), [WEDGE_FILLING_TIME.csv](WEDGE_FILLING_TIME.csv). ADR-008 **tidak diubah**.
