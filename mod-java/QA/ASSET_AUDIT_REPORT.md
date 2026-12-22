# ASSET_AUDIT_REPORT

Dibuat dari berkas di repositori oleh `tools/audit_character_assets.py`, 2026-12-22.

| Aset | Jumlah |
|---|---|
| Karakter (folder dan registry cocok) | 112 |
| Tokoh bernama / varian kostum / NPC generik | 54 / 5 / 53 |
| File `.blend`, `.glb`, atlas PNG | 112 masing-masing |
| Rig | 112, 33 sampai 35 tulang |
| Status produksi FINALIZED | 112 |
| Masalah ditemukan | 0 |
| Perubahan pada folder sumber sejak commit terakhir | 0 |

## Kategori

| Kategori | Karakter |
|---|---|
| GOVERNMENT_OFFICIALS | 45 |
| GRAND_COUNCIL | 7 |
| IMPERIAL_FAMILY | 9 |
| MILITARY | 26 |
| OTHER_NPCS | 13 |
| PALACE_ADMINISTRATION | 12 |

## Aksi di file Blender

| Aksi | Karakter |
|---|---|
| IDLE | 112 |
| WALK | 112 |
| BOW | 111 |
| KOWTOW | 75 |
| PRESENT | 61 |
| SALUTE_KNEEL | 28 |
| WORK | 14 |
| GREET | 10 |
| GUARD | 10 |
| POINT | 9 |
| CURTSY | 8 |
| STRIKE | 2 |
| DRAW | 2 |
| RIDE | 2 |
| COURT_AUDIENCE | 1 |
| AIM | 1 |

## Penamaan

- `CHR-XXXXXXXX`: ID dari Production Bible. Akhiran `-V2` adalah varian kostum tokoh yang sama.
- `GEN-PAL/GOV/MIL/OTH-NN`: NPC generik.
- Aksi Blender: `ACT_<ID>_<AKSI>`. Sumber daya Minecraft memakai ID huruf kecil dengan garis bawah, misalnya `chr_47d84d76`.

## Aset yang tidak ada

- Tidak ada animasi lari, duduk biasa, atau serangan umum. Tidak dibuatkan.
- Permaisuri dan MISS-053 tidak ada di koleksi (lihat `CHARACTER_PRODUCTION/BLOCKERS_AND_ISSUES.md`).
- Brief menyebut `DOCUMENTATION/EXPORT_SPEC.md` hanya mengatur GLB; tidak ada spesifikasi Minecraft sebelumnya.

## Masalah

Tidak ada.
