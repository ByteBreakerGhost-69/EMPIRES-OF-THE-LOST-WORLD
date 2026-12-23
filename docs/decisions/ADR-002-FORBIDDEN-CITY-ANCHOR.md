# ADR-002 — Titik jangkar Forbidden City

- Status: Proposed, menunggu persetujuan pemilik proyek
- Tanggal: 2026-12-23
- Pemilik keputusan: pemilik proyek
- PRD terkait: Stage 03 PRD 01, 02, 03, 14; ADR-001; ADR-003

## Konteks
Posisi istana ditunda sampai peta historis dicocokkan. Putaran pertama pencocokan sudah selesai dan skala sudah dipilih (ADR-001). Peta hanya memberi letak relatif. Karena istana diperbesar, jarak di sekitarnya harus dimampatkan, dan tidak ada satu titik yang "benar secara historis".

Aturan yang berlaku: istana tidak digeser ke utara secara spekulatif; vault dan History Hall lama tetap `LEGACY / MIGRATION_PENDING`; data kanonis tidak diubah.

## Pilihan yang dipertimbangkan
Semua angka dari `evaluate_palace_anchor.py`, dengan zona Inner City usulan dan sudut 2,5°.

| | A. Jangkar paket | B. Mengikuti proporsi peta |
|---|---|---|
| Pusat lokal | (2600, 3275) | (2583, 3462) |
| Pusat dunia, bila translasi usulan disetujui | (24100, −1725) | (24083, −1538) |
| Ruang utara / selatan sampai tembok Inner City | 725 / 625 | 912 / 438 |
| Bagian ruang di utara (peta: 0,68) | 0,54 | 0,68 |
| Vault lama di dalam tembok istana | 31% | 100% |
| Yang berada di atas vault | Wumen, tembok, dan parit | Wumen, Taihemen, dan Sungai Air Emas |
| Distrik taman lama yang tertutup istana | 28.166 blok² | 30.345 blok² |
| Halaman antara Wumen dan gerbang selatan Inner City | sekitar 390 blok | sekitar 205 blok |

Baris terakhir adalah ruang terbuka setelah dikurangi tonjolan Wumen (sekitar 107 blok) serta badan Duanmen dan Tian'anmen (masing-masing sekitar 63 blok).

Pergeseran ke utara (2600, 3108) sudah ditolak pemilik. Hasil hitung mendukung penolakan itu: letaknya makin jauh dari proporsi peta (0,41), dan Wumen tetap mengenai vault.

## Usulan keputusan
**Pilihan A, (2600, 3275).** Jangkar ini dipakai sebagai dasar rencana tapak, bukan izin membangun.

## Alasan dan bukti
- Rute upacara dari selatan adalah ruang yang paling sering dilalui pemain. Pilihan B menyisakan sekitar setengah ruangnya.
- Tabrakan dengan vault pada A terbatas pada Wumen, tembok, dan parit. Pada B seluruh vault berada di bawah istana.
- Kelemahan A: letaknya sekitar 190 blok lebih ke utara daripada proporsi peta. Ini harus dicatat sebagai pemampatan permainan.
- Titik kontrol gerbang kota berselisih sekitar 150 m, atau sekitar 45–65 blok pada ruang yang dimampatkan. Selisih A dan B lebih besar dari ketidakpastian itu, jadi A memang penyimpangan yang disengaja.

## Akibat
- **Vault lama tetap menghalangi pada kedua pilihan.** Fondasi Wumen, tembok selatan, dan parit tidak boleh dibangun sampai ADR-003 menyelesaikan vault.
- Distrik taman lama perlu keputusan migrasi.
- Area cadangan harus mencakup tonjolan Wumen, yang melewati garis tembok dan sedikit melewati lebar parit 85 blok.

## Migrasi dan rollback
Bila disetujui, nilai ini masuk ke file usulan lebih dulu, bukan ke master JSON. Data kanonis tetap memakai (24000, 0) sampai paket migrasi disetujui. Rollback: status `Superseded`.

## Kriteria penerimaan
- Wumen, Taihemen, dan tiga aula utama berada pada satu poros.
- Tidak ada tabrakan yang belum disetujui.
- Skrip menghasilkan angka yang sama dari data yang sama.

## Rujukan
- `11_MAP_GEOREFERENCE/evaluate_palace_anchor.py`, `CONTROL_POINTS.csv`, `PALACE_MODERN_POSITIONS.csv`
- `STAGE-03-MASTER-AUDIT-REPORT.md`, bagian 5 dan 16
