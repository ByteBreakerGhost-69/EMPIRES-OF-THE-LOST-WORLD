# BLOCKERS_AND_ISSUES

## Sengaja tidak dibuat

| Slot | Alasan | Yang dibutuhkan |
|---|---|---|
| Permaisuri | Production Bible tidak punya nama, gambar, atau slot untuk permaisuri | Gambar atau keputusan pemilik proyek |
| MISS-053 variasi etnis dan kultural | Brief melarang variasi tanpa referensi dan sumber; tidak ada referensi | Sumber yang terverifikasi |
| Roster Mongol (docs/10 bagian 3) | Di luar cakupan koleksi Kota Terlarang | Fase terpisah |

## Konflik metadata sumber (berkas asli tidak diubah)

| Lembar | Masalah | Keputusan sementara |
|---|---|---|
| 22 | Folder 金士松, nama berkas 舒常 | Dipakai sebagai 金士松 |
| 54, 55 | Nama folder dan berkas 何裕城/姚棻 tertukar | 54 = 姚棻, 55 = 何裕城 |
| 25 | Folder Menteri Hukum, judul lembar Censor-in-Chief | Varian kostum 明亮 |
| 36, 37 | 福康安 dan 鄂辉 muncul di militer dan Gubernur Jenderal | Satu tokoh, dua kostum |
| 47, 52, 57, 62, 64 | Tokoh sama pada provinsi lain dengan gambar tokoh lain | Satu model per tokoh; wajah lembar pertama dipakai |
| 12 | 鄂尔泰 kemungkinan sudah wafat jauh sebelum 1790 | Dibuat sesuai referensi, ditandai OUT_OF_PERIOD_SUSPECTED |

## Gambar sumber yang dipakai ulang

Lembar 41, 46, 54, 56, 58, 59, 60, 61, dan 63 memakai gambar tokoh lain. Pembeda pada model tokoh tersebut (wajah, kacamata, manset, properti) adalah interpretasi dan dicatat di setiap `CHARACTER_NOTES.md`.

MISS-007 (slot militer 阿桂) dipenuhi oleh CHR-6DC42B47, bukan model kedua.

## Ketidakpastian sejarah

- Semua lembar referensi adalah gambar konsep. Kemiripan wajah, pangkat, dan warna puncak topi belum diverifikasi ke sumber primer.
- Pencarian web tidak menemukan aturan pakaian kasim, dayang, dan prajurit abad ke-18 yang bisa dikutip. Kostum NPC generik adalah interpretasi.
- Nama tujuh departemen rumah tangga istana ditemukan lewat pencarian ([Imperial Household Department](https://en.wikipedia.org/wiki/Imperial_Household_Department)); fungsi 广储司 tidak dijelaskan di hasil itu.
- Pola panji pada properti adalah motif netral, bukan lambang panji sejarah.

## Batas teknis

- Prisma meruncing (lengan, rok, tepi topi) perlu disederhanakan atau memakai GeckoLib untuk Minecraft Java.
- Belum diuji di Blender 5.3 (tidak terpasang) dan belum diuji di Minecraft.
