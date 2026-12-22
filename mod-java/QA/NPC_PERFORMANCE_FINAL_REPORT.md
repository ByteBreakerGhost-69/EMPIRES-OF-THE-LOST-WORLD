# NPC_PERFORMANCE_FINAL_REPORT

2026-12-23. Angka diambil dari `acceptance/perf/report.json`, diukur pada jar rilis di Minecraft produksi.

Intel Core 3 N355, grafis Intel terintegrasi, RAM 7,7 GB, heap 2 GB, jendela 1920x974, FOV 70, jarak pandang 6 chunk, dunia datar, tanpa shader, vsync mati. "Cara lama" adalah penggambaran GeckoLib apa adanya. Kedua cara diukur bergantian (lama, baru, lama, baru; masing-masing 2 × 4 detik) pada NPC dan kamera yang sama, jadi perbandingannya setara. Kolom "FPS laporan lama" berasal dari `PERFORMANCE_REPORT.md` tanggal 22 Desember.

## Kerumunan yang berjalan bebas

| NPC | Terlihat | FPS laporan lama | FPS cara lama | FPS sekarang | ms p95 lama | ms p95 sekarang | ms NPC lama | ms NPC sekarang |
|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 264 | 303.5 | **317.8** | 8.1 | 7.82 | - | - |
| 10 | 10 | 139 | 178.2 | **264.0** | 9.96 | 8.21 | 2.3 | 0.6 |
| 25 | 25 | 110 | 119.0 | **204.7** | 12.29 | 9.23 | 5.1 | 1.7 |
| 50 | 50 | 67 | 73.3 | **160.1** | 18.03 | 10.42 | 10.4 | 3.1 |
| 100 | 97 | 43 | 47.0 | **101.5** | 26.71 | 14.53 | 18.0 | 6.7 |

"ms NPC" adalah waktu per frame dikurangi waktu tanpa NPC.

## Jarak dekat dan jauh, NPC diam

| NPC | Terlihat | FPS laporan lama | FPS cara lama | FPS sekarang | ms p95 lama | ms p95 sekarang | ms NPC lama | ms NPC sekarang |
|---|---|---|---|---|---|---|---|---|
| 25, dari dekat | 25 | - | 120.5 | **179.0** | 12.45 | 9.08 | 5.0 | 2.4 |
| 100, dari jauh | 100 | - | 51.9 | **119.1** | 23.21 | 12.17 | 16.0 | 5.2 |

Heap terpakai: 358 MB tanpa NPC, 369 MB dengan 100 NPC. Tick server dengan 100 NPC: 3.9 ms dari batas 50 ms.

## Penyebab dan perbaikan

GeckoLib menyusun matriks untuk setiap kubus dan membuat objek baru untuk setiap titik sudut, pada setiap frame. Satu karakter rata-rata punya 779 sisi, jadi hambatannya adalah CPU.

| Optimasi | Cara kerja | Status |
|---|---|---|
| Mesh siap pakai (`NpcMesh`) | Rotasi kubus dihitung sekali; tiap frame cukup satu matriks per tulang | PASSED |
| Sisi yang membelakangi kamera dilewati | Tidak terlihat, jadi tidak digambar. Dimatikan bila Iris terpasang, karena bayangan memerlukannya | PASSED; dengan Iris NOT TESTED |
| Tiga tingkat detail | Dipilih dari ukuran piksel model di layar, jadi teropong tetap memunculkan model penuh. Model asli dipakai utuh dari dekat | PASSED |
| Animasi lebih jarang di kejauhan | Setiap frame dari dekat, 20 kali per detik di jarak sedang, 10 kali per detik di kejauhan. Perpindahan tetap mulus | PASSED |
| NPC di luar pandangan tidak digambar atau dianimasikan | Bawaan Minecraft; dibuktikan lewat jumlah entitas tergambar | PASSED |
| NPC di balik tembok dilewati | Belum dibuat; Minecraft tetap menggambarnya | NOT TESTED |

## Kesamaan gambar

Gambar cara lama dan baru dibandingkan piksel demi piksel saat waktu game dihentikan (`acceptance/lod/comparison.jpg`), pada 4 karakter.

| Jarak | Piksel berubah, terbanyak pada satu karakter |
|---|---|
| 5 balok | 2 |
| 20 balok | 5 |
| 40 balok | 13 |

Ambang pertama yang dicoba menghilangkan kalung Kaisar pada 20 balok dan bunga hiasan kepala pada 40 balok, jadi ditolak. Dengan ambang sekarang, yang hilang hanya butiran kalung pada jarak di atas sekitar 30 balok, saat satu butir lebih kecil dari 1,5 piksel layar.

## Batas pengukuran

Dunia uji datar dan kosong. Istana dengan banyak balok akan menurunkan semua angka; ukur lagi setelah bangunan pertama ada. FPS bisa berubah mengikuti beban program lain di PC.

## Mengulang

```
python tools/run_prod.py clean --fresh --qa perf
```
