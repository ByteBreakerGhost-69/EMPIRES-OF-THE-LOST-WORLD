# ADR-002 — Titik jangkar Forbidden City

- Status: Proposed, menunggu persetujuan pemilik proyek
- Tanggal: 2026-12-23
- Pemilik keputusan: pemilik proyek
- PRD terkait: Stage 03 PRD 01, 02, 03, 14; ADR-001; ADR-003

## Konteks
Posisi istana ditunda sampai peta historis dicocokkan. Putaran pertama pencocokan sudah selesai dan skala sudah dipilih (ADR-001). Peta hanya memberi letak relatif. Karena istana diperbesar, jarak di sekitarnya harus dimampatkan, dan tidak ada satu titik yang "benar secara historis".

Aturan yang berlaku: istana tidak digeser ke utara secara spekulatif; vault dan History Hall lama tetap `LEGACY / MIGRATION_PENDING`; data kanonis tidak diubah.

## Pilihan yang dipertimbangkan
Angka lengkap dan diagram ada di `11_MAP_GEOREFERENCE/PALACE_ANCHOR_ALTERNATIVES_REPORT.md`.

| | A. Jangkar paket | B. Proporsi peta | C. Bebas konflik |
|---|---|---|---|
| Pusat lokal | (2600, 3275) | (2583, 3462) | (2380, 3050) |
| Pusat dunia, bila translasi usulan disetujui | (24100, −1725) | (24083, −1538) | (23880, −1950) |
| Batas Inner City (Z) | 1750–4700 | 1750–4700 | 1400–4550 |
| Vault di bawah istana dan parit | 66% | 100% | 0% |
| Taman Timur tertutup | 9% | 11% | 0% |
| Panjang terbuka jalur upacara | 412 | 225 | 487 |
| Bagian ruang di utara (peta: 0,68) | 0,54 | 0,68 | 0,55 |

Pergeseran murni ke utara, (2600, 3108), ditolak pemilik dan tetap mengenai Vault dengan badan Wumen.

## Usulan keputusan
**Pilihan C, (2380, 3050).** Usulan awal, yaitu pilihan A, tidak difinalkan atas permintaan pemilik.

C berada 220 blok ke barat dan 225 blok ke utara dari A. Karena ada larangan menggeser istana ke utara secara spekulatif, C hanya berlaku bila pemilik menyetujui pergeseran ini secara tegas.

## Alasan dan bukti
- C adalah posisi terdekat dengan A yang menjaga jarak 32 blok dari semua parcel Qing lama, dengan sedikit kelonggaran. Hasil ini berlaku untuk sudut 2,5° dan 2,2°.
- Vault dan Taman Timur bisa dipertahankan di tempat, sesuai status `LEGACY / MIGRATION_PENDING`.
- Jalur upacara C paling panjang, dan bentuk Inner City-nya paling dekat dengan peta.
- Kelemahan C: pembagian ruang utara–selatan masih jauh dari peta, sama seperti A. Batas zona usulan juga harus digeser.

## Akibat
- Duanmen dan Tian'anmen tidak boleh berdiri di atas Vault selama Vault belum dipindahkan.
- Tembok timur Imperial City perlu rancangan khusus karena parit hanya sekitar 48 blok dari Taman Timur.
- Tembok luar lama dan jalan lingkar utara lama melewati istana pada semua pilihan, jadi tetap perlu keputusan migrasi.
- Area cadangan harus mencakup badan Wumen yang menjorok ke selatan.

## Migrasi dan rollback
Bila disetujui, nilai ini masuk ke file usulan lebih dulu, bukan ke master JSON. Data kanonis tetap memakai (24000, 0) sampai paket migrasi disetujui. Rollback: status `Superseded`.

## Kriteria penerimaan
- Wumen, Taihemen, dan tiga aula utama berada pada satu poros.
- Tidak ada tabrakan yang belum disetujui.
- Skrip menghasilkan angka yang sama dari data yang sama.

## Rujukan
- `11_MAP_GEOREFERENCE/palace_anchor_alternatives.py`, `CONTROL_POINTS.csv`, `PALACE_MODERN_POSITIONS.csv`
- `STAGE-03-MASTER-AUDIT-REPORT.md`, bagian 5 dan 16
