# ADR-015 — Batas selatan Inner City

- Status: Proposed. Dipakai sebagai dasar perencanaan, belum kanonis
- Tanggal: 2026-12-23
- Pemilik keputusan: pemilik proyek
- PRD terkait: Stage 03 PRD 02, 08, 14; ADR-001, ADR-002

## Konteks
Dengan batas di Z 4550, ruang antara Tian'anmen dan Zhengyangmen hanya 39 blok. Vault lama juga harus tetap di tempatnya, sehingga Duanmen dan Tian'anmen berada di selatannya.

## Pilihan yang dipertimbangkan
1. **Z 5483.** Jalur upacara utuh; istana berada jauh di sisi utara kota.
2. Z 4550. Proporsi lebih dekat ke peta; plaza Tian'anmen praktis hilang.

## Usulan keputusan
Pilihan 1 sebagai dasar perencanaan, dengan akibat berikut pada denah usulan:

| Zona | X | Z |
|---|---|---|
| Inner City | 600–4450 | 1400–5483 |
| Outer City | 400–4540 | 5483–7250 |
| Perluasan selatan | 100–4900 | 7250–9900 |

## Alasan dan bukti
Jalur upacara mengikuti urutan pada peta 1747–1776: Tian'anmen, plaza T, Daqingmen, lalu Zhengyangmen. Target 5.000 × 10.000 tetap terpenuhi.

## Akibat
- Proporsi Inner City dan Outer City ditandai `EXPANDED_CANON`.
- Forbidden City lama, tembok luar lama, dan beberapa parcel lama menghalangi; lihat laporan dampak bagian 5.

## Migrasi dan rollback
Tidak ada data kanonis yang berubah. Rollback: kembali ke `ZONE_LAYOUT.csv` asli, yang tetap disimpan.

## Kriteria penerimaan
- Zona menutup 47.040.000 blok² tanpa tumpang tindih.
- Ruang di jalur upacara tidak terhalang situs yang masih berlaku.
- Label `EXPANDED_CANON` tercatat di data dan teks.

## Rujukan
`11_MAP_GEOREFERENCE/CAPITAL_S2_IMPACT_REPORT.md`
