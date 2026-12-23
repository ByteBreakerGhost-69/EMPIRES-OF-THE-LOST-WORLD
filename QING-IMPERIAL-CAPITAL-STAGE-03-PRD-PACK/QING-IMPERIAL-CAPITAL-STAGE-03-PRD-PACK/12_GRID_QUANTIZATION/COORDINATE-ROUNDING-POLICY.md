# Kebijakan Pembulatan Koordinat

**Status:** `ACCEPTED` bersama ADR-012, 23 Desember 2026. Berlaku untuk geometri baru; data dan blueprint lama tidak diubah.

## 1. Dua fungsi, dua kegunaan

| Fungsi | Rumus | Dipakai untuk |
|---|---|---|
| `block_of(x)` | `floor(x)` | Titik menjadi blok: "blok mana yang memuat titik ini?" Sama dengan cara Minecraft |
| `snap(x)` | `floor(x + 0,5)` | Tepi atau panjang menjadi garis grid: "garis blok mana yang terdekat?" |

Keduanya tidak boleh ditukar. Memakai `snap` pada titik menggeser hasil rata-rata setengah blok ke timur atau selatan.

**Dilarang** memakai `round()`, `rint()`, atau pembulatan bawaan lain. Hasilnya berbeda antarbahasa:

| Nilai | Python `round`, .NET, Java `rint` | JavaScript dan Java `Math.round` | `snap` |
|---:|---:|---:|---:|
| −2,5 | −2 | −2 | −2 |
| −1,5 | −2 | −1 | −1 |
| 0,5 | 0 | 1 | 1 |
| 2,5 | 2 | 3 | 3 |

`snap` dan `block_of` diuji di Python, JavaScript, dan Java dengan vektor yang sama (`ROUNDING_TEST_VECTORS.csv`).

## 2. Perbandingan metode

Setiap metode diterapkan pada titik sumbu di 5.865 baris blok, Z 1400–7264.

| Metode | Geseran rata-rata | Terbesar | Sama di bingkai lokal dan dunia |
|---|---:|---:|---|
| **`floor`** | +0,02 | 0,50 | Ya |
| Setengah ke atas, `floor(x + 0,5)` | +0,52 | 1,00 | Ya |
| Ceiling | +0,98 | 1,46 | Ya |
| Setengah menjauhi nol | +0,52 | 1,00 | **Tidak** |
| Setengah ke genap | +0,50 | 1,00 | Ya untuk geseran genap; tidak untuk geseran ganjil |
| Snapping kelipatan 4 | +0,52 | 2,50 | Ya, karena 5.000 kelipatan 4 |
| Snapping kelipatan 16 | +0,54 | 8,50 | **Tidak** |

- **Setengah menjauhi nol ditolak.** Z lokal 4049,5 menjadi 4050, atau −950 di dunia. Dihitung langsung di dunia, −950,5 menjadi −951. Skrip paket `transform_palace_coordinates.py` memakai cara ini.
- **Snapping kelipatan 4 atau 16 ditolak** untuk letak. Geserannya melampaui batas 1 blok dari sumbu.

## 3. Kapan boleh membulatkan

| Tahap | Aturan |
|---|---|
| Transformasi dan rotasi | **Tidak pernah.** Simpan nilai ideal |
| Ukuran dan tepi footprint | Satu kali, dengan `snap` |
| Rasterisasi ke blok | Tidak membulatkan. Blok terisi bila **titik tengahnya** berada di dalam bentuk |
| Pusat gerbang dan aula di sumbu | Satu kali, dengan `axis_column` atau `block_of` |
| Lokal ke dunia | Tidak membulatkan. Tambah bilangan bulat (21500, −5000) |

**Setiap nilai hanya dibulatkan sekali, dari nilai ideal.** Contoh akibat pelanggaran: bila sumbu dihitung ulang dari dua titik gerbang yang sudah bulat, sudutnya menjadi 2,220° dan Yongdingmen meleset 1,4 blok.

## 4. Yang wajib disimpan
Nilai ideal, nilai bulat, fungsi yang dipakai, dan bingkai koordinat. Nilai bulat tidak boleh menjadi masukan perhitungan geometri berikutnya.

## 5. Batas numerik
`floor(x + 0,5)` keliru untuk nilai yang hanya sekitar 10⁻¹⁶ di bawah 0,5. Itu tidak terjadi pada koordinat proyek. Sumbu dan footprint miring tidak terpengaruh, karena dihitung dengan bilangan bulat.
