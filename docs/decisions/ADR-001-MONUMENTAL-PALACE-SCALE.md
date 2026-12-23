# ADR-001 — Skala istana monumental

- Status: Accepted
- Tanggal: 2026-12-23
- Pemilik keputusan: pemilik proyek ("Istana monumental")
- PRD terkait: Stage 03 PRD 00 (D-001, D-005), 02, 03, 14; `docs/04`, `docs/05`

## Konteks
Kota dibatasi 5.000 × 10.000 blok. Istana asli sekitar 753 × 961 m dan mengisi sekitar 11% Imperial City menurut peta Qianlong 1747–1776. Pada usulan 1.200 × 1.550 blok, istana memakai sekitar 1,6 blok per meter, sedangkan Inner City sekitar 0,57. Perbedaan ini sebelumnya tidak tertulis sebagai keputusan.

## Pilihan yang dipertimbangkan
1. **Istana monumental**, 1.200 × 1.550 blok, dengan jarak di sekitarnya dimampatkan.
2. Satu skala untuk seluruh kota, sekitar 0,57 blok/m. Istana menjadi sekitar 430 × 550 blok.
3. Skala tengah, misalnya 900 × 1.150 blok.

## Keputusan
Pilihan 1. Skala permainan dibagi menjadi tiga:

| Lapisan | Aturan |
|---|---|
| Di dalam tembok istana | Sekitar 1,6 blok/m; letak relatif mengikuti `PALACE_MODERN_POSITIONS.csv` sampai ada sumber periode yang lebih baik |
| Bangunan monumental di poros (Duanmen, Tian'anmen, dan sejenisnya) | Skala bangunan mengikuti istana; jarak antarbangunan dimampatkan |
| Kota di luarnya | Sekitar 0,57 blok/m; urutan dan arah dipertahankan, jarak tidak diklaim historis |

## Alasan dan bukti
Sesuai arahan D-005. Istana monumental dan kota berskala seragam tidak muat bersama dalam 5.000 blok: Inner City pada skala istana membutuhkan lebar lebih dari 10.000 blok.

## Akibat
- Istana mengisi porsi Imperial City yang jauh lebih besar daripada aslinya. Hal ini wajib dilabeli sebagai penyesuaian skala permainan, bukan ukuran sejarah.
- Ukuran aula V3 perlu ditinjau. Contoh: Taihe Dian sekitar 67 × 40 m, atau sekitar 107 × 64 blok pada skala ini, sedangkan registri lama memakai 151 × 111. Registri lama **tidak diubah** oleh ADR ini.
- Batas Imperial City 2.200 × 2.350 perlu ditinjau bersama rencana tapak.

## Yang tidak diputuskan di sini
Titik jangkar istana (ADR-002), nasib vault dan History Hall lama (ADR-003), sudut poros (ADR-005), ukuran ganjil/genap 1.200 atau 1.201 (ADR-012), dan pemetaan koordinat lokal ke dunia.

## Migrasi dan rollback
Tidak ada data kanonis yang berubah. Rollback: ubah status menjadi `Superseded` lewat ADR baru.

## Kriteria penerimaan
- Setiap denah menyebut lapisan skala yang dipakai.
- Tidak ada teks yang menyebut ukuran blok sebagai ukuran historis.
- Urutan bangunan dari selatan ke utara sama dengan hasil pencocokan peta.

## Rujukan
`QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/QING-IMPERIAL-CAPITAL-STAGE-03-PRD-PACK/11_MAP_GEOREFERENCE/HISTORIC_TO_GAME_COORDINATE_REPORT.md`
