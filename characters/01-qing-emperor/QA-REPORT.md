> **Status: NOT APPROVED (22 Des 2026).** Anatomi realistis dan permukaan halus (548 ribu face), tidak terbaca sebagai karakter Minecraft.
> Kostumnya juga tidak cocok dengan SOURCE_013: topi bulu hitam alih-alih topi merah beremas dengan bulu merak, dan kalung biru alih-alih merah. Diganti oleh `../../CHARACTER_PRODUCTION/CHARACTERS/IMPERIAL_FAMILY/CHR-47D84D76/`.

# QA — Kaisar Qing v1 (Blender 5.2.0 LTS)

Angka dari `scripts/qa.py`, data lengkap di `qa-measurements.json`.

| Cek | Hasil |
|---|---|
| File .blend dibuka ulang dan dirender | Lulus |
| Vertex tanpa bobot rig | 0 |
| Tekstur hilang / path absolut | 0 / 0 |
| Edge dengan >2 face, vertex NaN | 0 / 0 |
| Jubah menembus kerah, tangan menembus rok (pose presentasi dan pose uji) | 0 / 0 |
| Face berluas nol | 40, di sudut empat medali naga; tidak terlihat |
| Uji rig (lengan diangkat, siku ditekuk, kepala menoleh) | Lulus secara visual, `renders/rig_stress_test.png` |

## Diperbaiki selama produksi
Bahu menembus kerah; kalung terkubur; medali lengan melayang; medali rok lonjong; kumis terlalu tebal; telinga datar; helai rumbai topi terpelintir; leher tertutup.

## Keterbatasan
- Kemiripan dengan referensi **tidak bisa dinilai**: belum ada gambar.
- Tubuh di balik busana tidak dimodelkan (hanya kepala, leher, tangan, sepatu bot).
- Jari bergerak berkelompok, belum per jari; tidak ada rig ekspresi wajah.
- Kepala/tangan/jubah atas memakai topologi grid padat, belum diretopologi untuk animasi wajah. Kulit memakai vertex color, belum tekstur pori.
- Uji tembus hanya mencakup kerah-jubah dan tangan-rok.
- Review budaya/sejarah (PRD 16) belum dilakukan.
- Terlihat di render final, belum diperbaiki: kalung menghilang di balik tepi kerah lalu muncul lagi di dada; rambut belakang masih berupa cangkang halus bertepi tajam; kulit agak seperti lilin; pola medali rok masih sedikit lonjong.
