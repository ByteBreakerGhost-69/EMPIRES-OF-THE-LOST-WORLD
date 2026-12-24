# Dinding penahan dan fondasi Jingshan

Status: **PROPOSED**. Hitungan dengan asumsi, bukan verifikasi teknik.

**Kedua dinding belum boleh dinyatakan aman.** Rancangan lama ADR-008 gagal di ketujuh keadaan air. Rancangan baru memenuhi patokan dinding, tetapi penurunan tanah dan survei tanah masih menjadi **BLOCKER**.

## Patokan yang diusulkan

| Keadaan | Geser | Guling | Daya dukung | Pergeseran gaya |
|---|---|---|---|---|
| Normal | 1,5 | 2,0 | 3,0 | 1/6 telapak |
| Terganggu | 1,3 | 1,5 | 2,5 | 1/4 |
| Ekstrem | 1,1 | 1,3 | 2,0 | 1/3 |

Tambahan: lereng 1,5 saat kering dan 1,1 saat sangat basah; penurunan paling besar 50 mm. Patokan ini usulan. Pedoman teknik resmi tidak bisa dibuka untuk memeriksanya.

## Rancangan lama ADR-008, telapak 11 dan 9: SUPERSEDED / NOT FOR CONSTRUCTION
Di tabel CSV dan laporan yang lebih lama, rancangan ini masih bernama "ADR-008 sekarang".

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

## Usulan sementara: telapak 15 dan 13, badan 3 dan 2. SUPERSEDED / NOT FOR CONSTRUCTION
Telapak 15 dan 13 dengan isian kerikil 35° dan bantalan 3 blok memenuhi patokan luar di ketujuh keadaan. Contohnya, saat jenuh penuh 1,55 / 2,95 / 4,67 di utara dan 1,64 / 3,17 / 5,86 di selatan.

**Audit ini tidak memeriksa badan batunya.** Pemeriksaan sambungan batu kemudian menunjukkan badan 3 dan 2 blok terlalu tipis, dan terguling saat tanah jenuh. Usulan ini karena itu tidak dipakai.

## Rancangan yang berlaku: dinding bertangga
Rinciannya di [JINGSHAN-WALL-REVISION.md](../14_NORTH_AXIS/JINGSHAN-WALL-REVISION.md). Badan melebar ke bawah, 13 ke 3 di utara dan 11 ke 2 di selatan, dengan telapak 15 dan 13 serta bantalan padat 3 blok. Isiannya cukup tanah biasa 30°.

| Keadaan | Utara | Selatan |
|---|---|---|
| Drainase bekerja, moat 63 | 1,75 / 5,02 / 4,17 | 1,78 / 5,22 / 4,25 |
| Setengah tersumbat, moat 64 | 1,57 / 3,67 / 3,84 | 1,62 / 3,85 / 4,15 |
| Jenuh penuh | 1,30 / 2,81 / 2,93 | 1,36 / 3,01 / 3,31 |

Ketujuh keadaan memenuhi patokan, termasuk di setiap sambungan batu, pada tanah 30° dan 28°.

## Yang masih menghalangi

| Pemeriksaan | Hasil | Status |
|---|---|---|
| Penurunan, tanah 60 MPa, bukit ikut dihitung | 63–125 mm utara, 51–103 mm selatan | **BLOCKER** |
| Penurunan yang sama setelah prabeban | 21–42 dan 17–34 mm | Memenuhi bila anggapan prabeban benar |
| Penurunan, tanah 30 MPa, setelah prabeban | 39–80 dan 32–67 mm | **Tidak pasti memenuhi** |
| Longsoran dalam, 30°: kering / basah / sangat basah | 1,73 / 1,43 / 1,14 utara; 1,69 / 1,40 / 1,11 selatan | Memenuhi, tipis |
| Longsoran dalam, 28° tanpa kohesi, sangat basah | 1,05 dan 1,03 | **Gagal** |
| Longsoran permukaan lereng 1:2 tanpa kohesi | 1,15 kering, 0,72 sangat basah | **Gagal** |
| Lereng yang sama dengan tanah padat berkohesi 10 kPa | 1,81 dan 1,38 | Memenuhi; penutup 2 blok wajib |
| Survei tanah | Belum ada | **BLOCKER** |
| Gempa, kekuatan batu, aliran di bawah telapak | – | **Belum diperiksa** |

Angka penurunan 58 dan 42 mm yang pernah ditulis di sini terlalu rendah, karena beban bukit di belakang dinding belum dihitung.

## Asumsi
1 blok = 1 m; tanah 19 dan 20,5 kN/m³; batu 23 kN/m³; beban atas 5 kPa; koefisien gesek 0,5; air di kaki dinding setinggi dasar saluran Y 63 walau pengering bekerja. Angka penurunan hanya petunjuk kasar. Angka rancangan baru memakai hitungan yang sedikit lebih ketat; lihat dokumennya.

Di Minecraft dinding tidak menahan beban. Hitungan ini menjaga bentuknya masuk akal.

Data: [WALL_WATER_STATES.csv](WALL_WATER_STATES.csv), [SLOPE_CHECK.csv](SLOPE_CHECK.csv), [WEDGE_FILLING_TIME.csv](WEDGE_FILLING_TIME.csv). ADR-008 sudah diperbarui dengan rancangan bertangga dan **masih Proposed**.
