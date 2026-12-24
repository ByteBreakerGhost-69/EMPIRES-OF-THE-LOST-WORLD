# ADR-014 — Ukuran aula utama pada skala monumental

- Status: Proposed, menunggu persetujuan pemilik proyek
- Tanggal: 2026-12-23
- Pemilik keputusan: pemilik proyek
- PRD terkait: ADR-001; Stage 03 PRD 03, 04, 05, 09; `docs/05`; blueprint 03 dan 04

## Konteks
ADR-001 menetapkan sekitar 1,6 blok per meter di dalam istana. Ukuran registri V3 dibuat untuk istana lama 1.201 × 901 dan tidak mengikuti skala itu.

## Pilihan yang dipertimbangkan
1. **Denah skala 1,6.**
2. Pertahankan ukuran lama. Qianqing Gong lalu menabrak Jiaotai Dian, dan jeda di sekitar Zhonghe Dian menyusut menjadi 18–24 blok.
3. Skala 1,6 dengan pembesaran khusus untuk Taihe Dian. Mengurangi ruang teras bersama tiga aula.

## Usulan keputusan
Pilihan 1, dengan **badan bangunan** sebagai dasar denah dan **garis luar** sebagai ruang cadangan. Faktor skala 1,594 (timur–barat) dan 1,613 (utara–selatan) blok/m.

| Bangunan | Badan (X × Z) | Garis luar (X × Z) | Registri V3 | Sumber badan |
|---|---:|---:|---:|---|
| Wumen, menara gerbang | 95 × 41 | 303 × 175, bentuk U | 161 × 91 | Ukuran resmi |
| Taihemen | belum ditetapkan | 115 × 85 | belum ada | Hanya luas resmi |
| Taihe Dian | 103 × 59 | 107 × 65 | 151 × 111 | Luas resmi 2.377 m² |
| Zhonghe Dian | 39 × 39 | 43 × 43 | 81 × 61 | Luas resmi 580 m² |
| Baohe Dian | 79 × 41 | 85 × 45 | 121 × 81 | Luas resmi 1.240 m² |
| Qianqing Gong | 81 × 45 | 83 × 45 | 141 × 91 | Luas resmi 1.400 m² |
| Jiaotai Dian | belum ditetapkan | 35 × 35 | belum ada | Garis luar saja |
| Kunning Gong | belum ditetapkan | 79 × 39 | belum ada | Garis luar saja |
| Shenwumen | belum ditetapkan | 183 × 41 | belum ada | Garis luar saja |

Tinggi usulan dari angka resmi: Taihe Dian 43 blok di atas teras 13 blok, total 56; Shenwumen 50; menara sudut 44; lantai gerbang Wumen 19. Tinggi 69 untuk Taihe Dian di registri lama tetap berlaku sampai pemilik memutuskan.

Versi awal ADR ini memakai garis luar sebagai denah. Angka itu dikoreksi pada 23 Desember 2026 setelah data resmi Museum Istana diperiksa.

## Akibat
- Registri, CSV, blueprint, dan tes V3 tidak berubah sampai paket migrasi disetujui.
- Program ruang di blueprint 04 perlu digambar ulang dan dicek agar muat di badan 103 × 59.
- Wumen menjadi jauh lebih besar dan memerlukan blueprint baru.

## Migrasi dan rollback
Nilai ditulis dulu di registri usulan Stage 03. Rollback: status `Superseded`.

## Kriteria penerimaan
- Tidak ada aula yang bertabrakan pada poros.
- Bentang ruang utama Taihe Dian minimal 21 blok dan jalur utama minimal 5 blok.
- Setiap tinggi punya sumber atau dilabeli keputusan desain.

## Rujukan
`11_MAP_GEOREFERENCE/CANDIDATE_C_FINAL_AUDIT.md`, bagian 5
