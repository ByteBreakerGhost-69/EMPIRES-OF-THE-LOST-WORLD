# PRODUCTION_PROGRESS

23 Desember 2026, versi 0.3.0. Setiap status dihitung sendiri; jangan digabung menjadi satu persentase.

| Status | Karakter |
|---|---|
| Diaudit | 112 |
| Dikonversi | 112 |
| Terintegrasi (registry valid, muncul lewat server) | 112 |
| Diuji di Minecraft: tampil, diam, identitas | 112 |
| Diuji di Minecraft: berjalan dan semua aksinya | 112 |
| Tampilan disetujui pemilik proyek | 112 |

| Milestone | Status |
|---|---|
| 2.1 Audit aset | Selesai |
| 2.2 Fondasi mod | Selesai |
| 2.3 Jalur konversi | Selesai |
| 2.4 Tiga karakter contoh | Selesai |
| 2.5 Arsitektur NPC | Selesai |
| 2.6 Konversi seluruh koleksi | Selesai |
| 2.7 Validasi seluruh koleksi | Selesai |
| 2.8 QA akhir | Sebagian: launcher resmi dan server khusus terhalang; lihat `QA/FINAL_ACCEPTANCE_REPORT.md` |

Sisa pekerjaan ada di `QA/REMAINING_ISSUES.md`.

Mengulang uji aksi (membuka jendela Minecraft, Git Bash):

```
tools/run_qa.sh actions CHR-9D822563,CHR-D918F53F,CHR-01814D51,GEN-PAL-07,GEN-PAL-10,GEN-MIL-03,GEN-MIL-12,GEN-MIL-14,GEN-OTH-09
```
