# ADR-002 — Titik jangkar Forbidden City

- Status: Proposed. Kandidat C `PROVISIONAL`, menunggu persetujuan pemilik proyek
- Tanggal: 2026-12-23
- Pemilik keputusan: pemilik proyek
- PRD terkait: Stage 03 PRD 01, 02, 03, 14; ADR-001; ADR-003

## Konteks
Posisi istana ditunda sampai peta historis dicocokkan. Putaran pertama pencocokan sudah selesai dan skala sudah dipilih (ADR-001). Peta hanya memberi letak relatif. Karena istana diperbesar, jarak di sekitarnya harus dimampatkan, dan tidak ada satu titik yang "benar secara historis".

Aturan yang berlaku: istana tidak digeser ke utara secara spekulatif; vault dan History Hall lama tetap `LEGACY / MIGRATION_PENDING`; data kanonis tidak diubah.

## Pilihan yang dipertimbangkan
Angka lengkap dan diagram ada di `11_MAP_GEOREFERENCE/PALACE_ANCHOR_ALTERNATIVES_REPORT.md`.

| | A. Jangkar paket | B. Proporsi peta | C. Kandidat utama |
|---|---|---|---|
| Pusat lokal | (2600, 3275) | (2583, 3462) | (2378, 3033) |
| Pusat dunia, bila translasi usulan disetujui | (24100, −1725) | (24083, −1538) | (23878, −1967) |
| Batas Inner City (Z) | 1750–4700 | 1750–4700 | 1400–4550 |
| Vault di bawah istana dan parit | 66% | 100% | 0% |
| Taman Timur tertutup | 9% | 11% | 0% |
| Panjang terbuka jalur upacara | 386 | 199 | 478 |
| Bagian ruang di utara (peta: 0,68) | 0,54 | 0,68 | 0,54 |

Pergeseran murni ke utara, (2600, 3108), ditolak pemilik dan tetap mengenai Vault dengan badan Wumen.

## Usulan keputusan
**Kandidat C di (2378, 3033), dunia (23878, −1967), status `PROVISIONAL`.**

Riwayat titik, 23 Desember 2026:
1. (2600, 3275), usulan paket: tidak difinalkan atas permintaan pemilik.
2. (2380, 3050): dipilih pemilik sebagai kandidat utama.
3. (2378, 3033): koreksi disetujui pemilik agar jarak ke Vault minimal 32 blok. Status tetap `PROVISIONAL`.

Titik ini belum menjadi jangkar resmi dan bukan izin konstruksi. Koordinat kanonis tidak berubah.

## Alasan dan bukti
Rinciannya di `11_MAP_GEOREFERENCE/CANDIDATE_C_FINAL_AUDIT.md`.
- C tidak bertabrakan dengan Vault, Taman Timur, atau parcel lama lainnya. Jarak minimum 32 blok terpenuhi pada 134 pasangan struktur, untuk sudut 2,5° dan 2,2°. Jarak ke Vault dan Taman Timur juga aman untuk ukuran 1.201 × 1.551.
- Transformasi lokal ke dunia lolos pada kedua sudut.
- Kelemahan: istana lebih ke utara daripada di semua peta yang diperiksa.

## Akibat
- Parit memakai jalur tanah 20 blok dan air 80 blok.
- Vault tetap di lokasi lama. Duanmen dan Tian'anmen berada di selatannya, Z 4253–4317 dan 4416–4480.
- Jalur upacara hanya masuk akal bila tembok selatan Inner City berada di sekitar Z 5483 (opsi S2). **Batas ini `PROPOSED` sebagai dasar perencanaan; lihat ADR-015.** Batas usulan sebelumnya, Z 4550, menyisakan 39 blok untuk alun-alun Tian'anmen.
- Tembok luar lama, jalan lingkar utara lama, dan Forbidden City lama masih menghalangi.

## Syarat sebelum status `Accepted`
1. ~~Pemilik memilih titik kandidat.~~ Selesai: (2378, 3033), `PROVISIONAL`.
2. Pemilik memilih batas selatan Inner City.
3. ADR-016 (Forbidden City lama) dan ADR-017 (tembok luar lama) disetujui, dan jalan lingkar utara punya rute pengganti. Ketiganya sudah berstatus `LEGACY / MIGRATION_PENDING` sejak 23 Desember 2026.
4. Persetujuan tegas dari pemilik bahwa titik ini menjadi jangkar resmi.

## Migrasi dan rollback
Bila disetujui, nilai ini masuk ke file usulan lebih dulu, bukan ke master JSON. Data kanonis tetap memakai (24000, 0) sampai paket migrasi disetujui. Rollback: status `Superseded`.

## Kriteria penerimaan
- Wumen, Taihemen, dan tiga aula utama berada pada satu poros.
- Tidak ada tabrakan yang belum disetujui.
- Skrip menghasilkan angka yang sama dari data yang sama.

## Rujukan
- `11_MAP_GEOREFERENCE/CANDIDATE_C_FINAL_AUDIT.md`, `candidate_c_audit.py`
- `11_MAP_GEOREFERENCE/palace_anchor_alternatives.py`, `CONTROL_POINTS.csv`, `PALACE_MODERN_POSITIONS.csv`
- `STAGE-03-MASTER-AUDIT-REPORT.md`, bagian 5 dan 16
