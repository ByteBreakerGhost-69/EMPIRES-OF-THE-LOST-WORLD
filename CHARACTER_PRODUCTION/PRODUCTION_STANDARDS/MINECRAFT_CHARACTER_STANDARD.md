# MINECRAFT_CHARACTER_STANDARD: angka produksi resmi

Pelengkap `STYLE_GUIDE.md`, `MODEL_SPEC.md`, dan `RIG_SPEC.md`. Dokumen itu tetap berlaku; di sini hanya angkanya.
Dasar: diukur dari lembar SOURCE_013 dan diuji pada CHR-47D84D76. Kode: `CHARACTER_PRODUCTION/SHARED_ASSETS/SCRIPTS/`.

**Satuan:** 1 u = 1 piksel model Minecraft = 0,05625 BU. Tinggi badan tanpa topi 32 u = 1,8 BU.
**Sumbu:** Z atas, wajah ke -Y, kiri karakter = +X, root di lantai di antara kedua kaki.

## A. Proporsi (u, lebar x tebal x tinggi)
| Bagian | Ukuran | Z |
|---|---|---|
| Kepala | 8 x 8 x 8 | 24-32 |
| Badan berjubah | 8,7 x 5,3 | 12-24 |
| Lengan + tangan | lebar 2,65 di bahu, 4,2 di manset | 10,4-24 |
| Rok jubah | 9 di pinggang, 10,3 di ujung | 2,9-12,7 |
| Kaki (tiap sisi) | 3,6 x 3,6; sepatu 4 x 5 | 0-12 |

Topi dan hiasan boleh melewati 32 u. Proporsi ini sama untuk semua orang dewasa; yang berbeda kostum, wajah, dan aksesori.

## B. Geometri
- Hanya balok dan prisma bersisi datar. Tanpa permukaan halus, subdivision, sculpt, atau simulasi kain.
- Bentuk membulat (kubah topi, bulu merak, kerah) dibuat bertingkat.
- Manik kalung = kubus 0,68 u. Aksesori = objek terpisah.
- Patokan kepadatan: Kaisar 2.052 face / 4.104 tris.

## C. Wajah dan kepala
- Wajah dilukis di grid besar (0,5-1 u): alis 2 u, mata 2 u (putih di luar, iris di dalam).
- Kumis/janggut = balok timbul 0,25-0,5 u. Rambut dilukis; kepang = balok bersegmen.

## D. Pakaian
- Lapisan harus terpisah: kerah dalam, kerah bahu, badan, lengan atas/bawah, manset, sabuk, rok depan/belakang.
- Belahan rok di sisi memperlihatkan lapisan dalam.
- Lambang pangkat hanya bila terlihat di referensi.

## E. Tekstur dan material
- 6 texel per u di semua bagian, satu atlas PNG per karakter, interpolasi `Closest`.
- Warna dari `palette.json`; tambah warna di sana, bukan di skrip karakter.
- Tepi balok digelapkan 1 texel. Motif diambil dari lembar dengan `extract_motifs.py`, atau digambar ulang bila terlalu kecil.
- Material `MAT_QING_*`: roughness 0,95; emas 0,5.

## F. Rig dan pose
- Bone sesuai `RIG_SPEC.md`. Tambahan: `skirt.F/B`, `queue.1-3`, `feather`.
- Tiap objek terikat 100% ke satu bone. Aksi mengunci semua bone; sol terendah selalu di lantai (`plant()`).
- Nama aksi `ACT_<ID>_<AKSI>`.

## G. Organisasi
- Hasil disimpan di `<folder utama proyek>/CHARACTER_PRODUCTION/CHARACTERS/<KATEGORI>/<ID>/`, **bukan** `OUTPUTS/CHARACTERS/`: path di sana mencapai 265-278 karakter, dan Blender di Windows gagal membukanya (batas 260).
- Isi: `<ID>.blend`, `exports/`, `renders/`, `textures/`, `scripts/`, `reference/`, `metadata.json`, `CHARACTER_NOTES.md`, `qa.json`.

## H. Status
NOT APPROVED, NEEDS REVISION, APPROVED, FINALIZED. APPROVED dan FINALIZED diberikan setelah pemilik proyek melihat rendernya.
