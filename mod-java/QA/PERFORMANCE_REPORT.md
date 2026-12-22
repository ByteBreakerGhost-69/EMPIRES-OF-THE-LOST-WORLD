# PERFORMANCE_REPORT

> Catatan 22 Desember 2026 untuk versi 0.2.0. Keadaan terbaru ada di `NPC_PERFORMANCE_FINAL_REPORT.md`.

Diukur di dalam game, 22 Desember 2026: Intel Core 3 N355 dengan grafis Intel terintegrasi, RAM 7,7 GB, heap Minecraft 2 GB, jendela 1920×974, jarak pandang 6 chunk, dunia datar, tanpa shader, vsync mati. Semua NPC aktif dan terlihat di layar. FPS adalah rata-rata 8 sampel selama 8 detik.

| NPC terlihat | FPS | Heap terpakai (MB) | Tick server (ms) |
|---|---|---|---|
| 0 | 264 | 382 | 2,7 |
| 10 | 139 | 381 | 3,1 |
| 25 | 110 | 382 | 2,0 |
| 50 | 67 | 383 | 2,3 |
| 100 | 43 | 385 | 2,8 |

- Yang membatasi adalah menggambar model, bukan server. Batas tick server 50 ms masih jauh.
- Jumlah NPC hampir tidak menambah heap, karena model dan animasi dimuat sekali dan dipakai bersama.
- Rata-rata 136 kubus per karakter, 58 sampai 218. Model pemain biasa memakai 12.
- Ukuran jar 2,6 MB.

Saran: usahakan paling banyak sekitar 50 NPC terlihat sekaligus di PC sekelas ini. Untuk kerumunan istana, model sederhana untuk jarak jauh adalah langkah berikutnya. Dunia dengan bangunan akan menurunkan angka di atas; itu belum diukur.
