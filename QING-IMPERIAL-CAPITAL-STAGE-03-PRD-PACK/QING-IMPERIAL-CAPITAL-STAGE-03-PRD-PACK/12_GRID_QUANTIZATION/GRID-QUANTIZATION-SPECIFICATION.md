# Spesifikasi Kuantisasi Grid Minecraft

**Status:** `ACCEPTED` bersama ADR-012, 23 Desember 2026.
**Implementasi acuan:** `grid_quantization.py`. **Uji:** `python -m unittest test_grid_quantization`.

## 1. Definisi matematis
Berlaku sama untuk X, Y, dan Z. +X timur, +Z selatan, utara = −Z.

| Istilah | Definisi |
|---|---|
| Titik | Bilangan real `x` |
| Blok | Bilangan bulat `i`, yang menempati selang `[i, i + 1)` |
| Pusat blok | `c(i) = i + 1/2` |
| Garis grid | Bilangan bulat; garis `k` memisahkan blok `k − 1` dan blok `k` |
| Tepi | Bilangan real; letak ideal suatu muka, sebelum menjadi garis grid |
| Titik ke blok | `β(x) = ⌊x⌋` |
| Tepi ke garis grid | `σ(x) = ⌊x + 1/2⌋` |
| Batas | `[min, maks)`: blok `i` termasuk bila `min ≤ i < maks`; jumlahnya `n = maks − min` |
| Pusat footprint | `(min + maks) / 2`; berupa satu blok hanya bila `n` ganjil |

**Sifat yang dijamin:**
- **Bebas bingkai.** Untuk bilangan bulat `k`: `β(x + k) = β(x) + k` dan `σ(x + k) = σ(x) + k`. Jadi lokal dan dunia selalu sepakat, juga untuk koordinat negatif.
- **Jangkar.** Untuk blok pusat `j` dan `n` ganjil: `min = j − (n − 1)/2`, `maks = j + (n + 1)/2`, dan pusatnya `j + 1/2`.
- **Tanpa celah.** Bentuk sejajar grid dengan tepi ideal `a` dan `b` mengisi blok yang memenuhi `a < i + 1/2 ≤ b`. Hasilnya tepat `[σ(a), σ(b))`, sehingga dua bentuk yang berbagi satu tepi tidak pernah bertumpuk atau berjarak.

Dunia = lokal + (21500, −5000). Transformasi ini berasal dari paket Stage 03 dan belum kanonis.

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
**Sudut resmi tetap 2,2° (ADR-005).** Khusus untuk rasterisasi, sumbu diwakili perbandingan bilangan bulat **1 blok ke barat setiap 26 blok ke utara**, yaitu 2,2026°. Selisihnya 0,19 blok di Yongdingmen.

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

## 7. Lapisan Forbidden City
**1.201 × 1.551 diukur pada muka luar tembok istana.** Semua lapisan memakai jangkar dan sumbu yang sama.

| Lapisan | Rumus | Pada angka kerja |
|---|---|---|
| Area istana | (1.201 − 2t) × (1.551 − 2t) | 1.183 × 1.533 untuk t = 9 |
| Footprint, muka luar tembok | 1.201 × 1.551 | 1.201 × 1.551 |
| Tepi luar jalur tanah | + 2 × 20 | 1.241 × 1.591 |
| Tepi luar moat | + 2 × (20 + 80) | 1.401 × 1.751 |

Tebal tembok, jalur tanah, dan moat masih angka kerja. Badan gerbang yang menjorok, menara sudut, jembatan, dan barbikan dicatat sebagai struktur sendiri dan tidak menambah ukuran istana.

## 8. Asal gambar bangunan
Blueprint baru memakai sudut **barat laut-bawah** sebagai (0, 0, 0), sehingga ketiga sumbu bertambah searah dunia. Blueprint lama yang memakai barat daya tetap berlaku. Konversinya: `z_baratlaut = L − 1 − z_baratdaya`.

## 9. Kecocokan dengan Minecraft
Entitas dan NPC berdiri di tengah blok, `x + 0,5`. Itu sama dengan `Vec3.atBottomCenterOf` yang sudah dipakai di pengujian mod.
