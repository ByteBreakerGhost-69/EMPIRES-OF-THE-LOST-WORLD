# Pembuangan air kompleks bawah tanah

Status: **PROPOSED**. Bahan untuk ADR-004. Tidak ada lantai atau ruang yang diputuskan di sini.

**Saran:** selubung kedap, sump di setiap lantai, dan pengangkatan bertahap ke mulut buangan Y 65. Batasi lantai baru sampai Y 32. Lantai yang lebih dalam hanya masuk akal dengan **pompa ekuivalen**, yaitu rekaan proyek.

## Mengapa gravitasi tidak bisa
Semua air di permukaan berada di Y 62 atau lebih tinggi, sedangkan lantai tertinggi berada di Y 52. Tidak ada tempat yang lebih rendah di dalam peta untuk membuang airnya.

## Beban setiap lantai

| Ruang | Lantai | Rembesan, selubung baik | Angkat | Tahap 4 blok | Pekerja bersamaan | Sump 3 hari |
|---|---|---|---|---|---|---|
| Konsep kompleks | Y 48 | 97 m³/hari | 20 | 5 | 6 | 291 m³ |
| Konsep kompleks | Y 32 | 230 | 36 | 9 | 25 | 691 |
| Konsep kompleks | Y 16 | 387 | 52 | 13 | 61 | 1.162 |
| Konsep kompleks | Y 0 | 569 | 68 | 17 | 117 | 1.706 |
| History Hall lama | Y 52 | 953 | 16 | 4 | 46 | 2.859 |
| Imperial Vault lama | Y −56 | 1.392 | 124 | 31 | 523 | 4.175 |

- Ukuran 301 × 241 untuk konsep kompleks hanya **contoh**, diambil dari Vault lama. Ukuran sebenarnya belum diputuskan.
- Bila lapisan kedap rusak, rembesan menjadi 100 kali lebih besar. Itu tidak bisa diatasi tenaga manusia di lantai mana pun.
- Jumlah pekerja berlaku terus-menerus. Untuk tiga giliran, kalikan tiga.

## Pilihan

| Pilihan | Kelayakan | Perawatan | Golongan |
|---|---|---|---|
| Terowongan gravitasi | **Tidak mungkin** | – | – |
| **Sump dan pompa rantai bertahap** | Layak sampai Y 32 | Papan dan rantai diganti berkala | Teknologinya historis, pemakaiannya di sini kreatif |
| Ember dan kerekan di sumuran | Hanya untuk debit kecil | Mudah | Teknologinya historis, pemakaiannya di sini kreatif |
| **Naikkan lantai, kurangi kedalaman** | Paling aman | Paling ringan | Keputusan proyek |
| Pompa ekuivalen | Semua kedalaman, di game saja | Ruang mesin harus terjangkau | **Rekayasa kreatif proyek** |
| Bangunan di atas Y 65 dengan teras | Gravitasi berfungsi | Paling ringan | Mengubah gagasan bawah tanah |

## Historis dan kreatif
- **Historis:** pompa rantai berpapan (龙骨水车) sudah dikenal di Tiongkok sejak Dinasti Han dan terutama dipakai untuk irigasi. Sumbernya menyebut daya angkat hanya beberapa meter.
- **Tidak ada bukti** bahwa Forbidden City punya museum, arsip, atau perbendaharaan bawah tanah dengan pompa seperti ini. Seluruh kompleks adalah `EXPANDED_CANON`.
- Papan informasi di dalam game tidak boleh menyebut sistem ini rekonstruksi.

## Syarat rancangan
1. Mulut buangan dan semua ambang pintu masuk paling rendah **Y 65**, karena banjir bisa mencapai Y 64,02.
2. Buangan masuk ke Air Emas Luar atau kanal buangan, bukan ke moat istana.
3. Dua jalur angkat terpisah, masing-masing mampu menampung seluruh rembesan.
4. Setiap sump terjangkau lewat lorong perawatan, tanpa melewati ruang publik.
5. Drainase keliling mengelilingi bangunan. PRD melarang cekungan tertutup.

## Di Minecraft
Air tidak merembes menembus blok padat. Selubung cukup dibangun tanpa celah, dan sump serta pompa menjadi ruang yang bisa dikunjungi. Semuanya harus diuji setelah simpan dan muat ulang di Java dan Bedrock. Pengecualian kedalaman Vault lama tidak berlaku untuk galian baru.

Data: [UNDERGROUND_PUMPING.csv](UNDERGROUND_PUMPING.csv).
