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
Pilihan 1, dengan denah berikut sebagai dasar gambar:

| Bangunan | Denah usulan (X × Z) | Registri V3 |
|---|---:|---:|
| Wumen | 305 × 175, berbentuk U | 161 × 91 |
| Taihemen | 115 × 85 | belum ada |
| Taihe Dian | 107 × 65 | 151 × 111 |
| Zhonghe Dian | 41 × 41 | 81 × 61 |
| Baohe Dian | 85 × 45 | 121 × 81 |
| Qianqing Gong | 83 × 45 | 141 × 91 |
| Jiaotai Dian | 35 × 35 | belum ada |
| Kunning Gong | 81 × 39 | belum ada |

Tinggi **belum diusulkan sebagai angka final**. Perkiraan untuk Taihe Dian sekitar 56 blok termasuk teras 13, tetapi sumbernya sekunder.

## Akibat
- Registri, CSV, blueprint, dan tes V3 tidak berubah sampai paket migrasi disetujui.
- Program ruang di blueprint 04 perlu digambar ulang dan dicek agar muat di 107 × 65.
- Wumen menjadi jauh lebih besar dan memerlukan blueprint baru.

## Migrasi dan rollback
Nilai ditulis dulu di registri usulan Stage 03. Rollback: status `Superseded`.

## Kriteria penerimaan
- Tidak ada aula yang bertabrakan pada poros.
- Bentang ruang utama Taihe Dian minimal 21 blok dan jalur utama minimal 5 blok.
- Setiap tinggi punya sumber atau dilabeli keputusan desain.

## Rujukan
`11_MAP_GEOREFERENCE/PALACE_ANCHOR_ALTERNATIVES_REPORT.md`, bagian 7
