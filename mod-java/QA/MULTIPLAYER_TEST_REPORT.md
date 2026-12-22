# MULTIPLAYER_TEST_REPORT

23 Desember 2026. Jar rilis 0.3.0, dua klien Minecraft sungguhan di satu PC. Angka dari `acceptance/multiplayer.json`.

Klien pertama membuka dunia, dan servernya menerima klien kedua lewat TCP di 127.0.0.1. Dunia berisi 117 NPC: ke-112 karakter, ditambah 5 yang berjalan. Kedua sisi mencatat sendiri apa yang mereka lihat, lalu catatannya dibandingkan. Pemeriksaan akun dimatikan hanya untuk uji ini, karena kedua klien memakai nama uji tanpa akun.

| Pemeriksaan | Hasil | Rincian |
|---|---|---|
| Klien kedua bergabung | PASSED | - |
| NPC dan identitasnya sama di klien kedua | PASSED | 117 dari 117, 0 berbeda |
| Gerakan | PASSED | 5 NPC, 6.55 sampai 6.99 balok; selisih rata-rata paling besar 0.033 balok, sesaat paling besar 0.187 balok, setelah jeda jaringan wajar 3 tick |
| Aksi terlihat di kedua klien | PASSED | terputar 42 tick di klien pertama, 41 tick di klien kedua |
| Dua pemain menyapa NPC yang sama bersamaan | PASSED | keduanya mendapat perkenalan, aksi diputar sekali, NPC bebas kembali, identitas tetap |
| Pemain kedua pergi jauh lalu kembali | PASSED | 0 NPC saat jauh, 117 dari 117 benar saat kembali |
| Chunk dilepas dan dimuat lagi di server | PASSED | 112 dari 112, `acceptance/persist1` |
| Pemain kedua keluar dan masuk lagi | PASSED | 117 dari 117 |
| Server ditutup, dunia dibuka lagi, pemain bergabung lagi | PASSED | 117 dari 117 |
| Game test pada proses server tanpa klien | PASSED | 9 dari 9 |
| Server khusus (`server.jar`) dengan pemain | **BLOCKED** | Memerlukan persetujuan EULA Minecraft. Pemilik proyek memilih tidak menyetujuinya saat ditanya. |
| Lebih dari dua pemain, PC berbeda, internet, akun sungguhan | **NOT TESTED** | Hanya satu PC, RAM 7,7 GB |

Server bawaan dan server khusus memakai kode NPC yang sama, dan mod dimuat tanpa galat di proses server game test. Itu mengurangi risikonya, tetapi tidak menggantikan uji server khusus.

## Cacat yang ditemukan di uji ini

1. NPC yang dipasang tanpa AI (`NoAI`) hanya membalas sapaan pertama, lalu dianggap sibuk selamanya. Diperbaiki, dan ada game test.
2. Pemain yang menyapa NPC yang sedang beraksi tidak mendapat jawaban. Kini setiap pemain mendapat perkenalan.

## Mengulang

```
python tools/run_multiplayer.py
```

Untuk server khusus: pasang Fabric Server 1.21.1, setujui EULA sendiri di `eula.txt`, salin tiga jar ke `mods`, lalu jalankan `/empires spawn` dari konsol atau sebagai operator.
