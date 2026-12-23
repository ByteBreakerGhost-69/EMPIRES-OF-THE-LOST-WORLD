# Spesifikasi Kuantisasi Grid Minecraft

**Status:** `PROPOSED`, bagian dari ADR-012.
**Implementasi acuan:** `grid_quantization.py`. **Uji:** `python -m unittest test_grid_quantization`.

## 1. Ruang dan blok
- Blok `i` menempati `[i, i+1)`. Titik tengahnya `i + 0,5`. Aturan yang sama berlaku untuk X, Y, dan Z.
- +X timur, +Z selatan, utara = −Z. Batas memakai minimum inklusif dan maksimum eksklusif.
- Dunia = lokal + (21500, −5000). Transformasi ini berasal dari paket Stage 03 dan belum kanonis.

## 2. Jangkar
- **Jangkar adalah satu blok**, ditulis sebagai bilangan bulat, misalnya (2378, 3033).
- Titik geometrisnya berada di tengah blok itu: (2378,5; 3033,5).
- Ini sama dengan seluruh data kanonis: 54 dari 54 dimensi situs bertempat tetap memakai blok pusat.
- Skrip Stage 03 yang ada memakai (2378, 3033) sebagai titik di sudut blok. Selisihnya setengah blok.

## 3. Ukuran

| Jenis | Aturan | Batas |
|---|---|---|
| Berpusat pada blok: kompleks, gerbang, aula, jalan dengan garis tengah | **Wajib ganjil** | `min = jangkar − (n−1)/2`, `maks = jangkar + (n+1)/2` |
| Diikat pada satu muka: tembok, jalur tanah, pita air | Boleh ganjil atau genap | `min = muka`, `maks = muka + n` |
| Zona pembagi wilayah | Boleh ganjil atau genap | Garis batas bersama |

Bila satu muka sudah ditetapkan **dan** bangunan harus berpusat di sumbu, muka didahulukan, lalu blok pusatnya diturunkan. Contoh: Zhengyangmen bermula di Z 5483; dengan kedalaman kerja 37, blok pusatnya Z 5501.

## 4. Sumbu utama
ADR-005 menetapkan 2,2°. Di grid, sumbu diwakili perbandingan bilangan bulat **1 blok ke barat setiap 26 blok ke utara**, yaitu 2,2026°. Selisihnya 0,19 blok di Yongdingmen.

```
kolom(z) = jangkar_x + floor((2·(z − jangkar_z) + 26) / 52)
```

Semua operasinya bilangan bulat, jadi hasilnya sama di setiap bahasa. `floor` harus membulatkan ke bawah, juga untuk bilangan negatif (`Math.floorDiv` di Java, `Math.floor` di JavaScript).

**Kasus seri:** sekali setiap 26 baris, sumbu jatuh tepat di antara dua blok. Aturannya selalu memilih blok timur.

## 5. Footprint yang diputar
Hanya berlaku untuk benda yang **tercatat** memakai orientasi `AXIS`. Tidak ada nilai bawaan.

Blok (x, z) terisi bila titik tengahnya di dalam persegi panjang W × L yang berpusat di jangkar. Dengan `dx = 2(x − jx)` dan `dz = 2(z − jz)`:

```
(26·dx − dz)² ≤ 677·W²   dan   (dx + 26·dz)² ≤ 677·L²
```

- 677 = 26² + 1 adalah bilangan prima. Karena itu tidak ada titik tengah blok yang bisa jatuh tepat di tepi, dan tidak ada kasus seri.
- Bentuk dirasterkan sekali dari geometri ideal. Sudut dan sisi tidak dibulatkan sendiri-sendiri.
- Tembok = bentuk luar dikurangi bentuk dalam, dengan jangkar yang sama.

## 6. Orientasi badan

| Nilai | Arti |
|---|---|
| `GRID` | Sejajar blok |
| `AXIS` | Mengikuti sumbu 1:26 |
| `UNRESOLVED` | Belum diputuskan; tidak boleh dibangun |

Setiap bangunan baru wajib mengisi salah satu nilai. Tembok kota dan grid jalan tetap `GRID` pada rencana sekarang. Badan gerbang dan bentuk tembok istana masih `UNRESOLVED`.

## 7. Asal gambar bangunan
Blueprint baru memakai sudut **barat laut-bawah** sebagai (0, 0, 0), sehingga ketiga sumbu bertambah searah dunia. Blueprint lama yang memakai barat daya tetap berlaku. Konversinya: `z_baratlaut = L − 1 − z_baratdaya`.

## 8. Kecocokan dengan Minecraft
Entitas dan NPC berdiri di tengah blok, `x + 0,5`. Itu sama dengan `Vec3.atBottomCenterOf` yang sudah dipakai di pengujian mod.
