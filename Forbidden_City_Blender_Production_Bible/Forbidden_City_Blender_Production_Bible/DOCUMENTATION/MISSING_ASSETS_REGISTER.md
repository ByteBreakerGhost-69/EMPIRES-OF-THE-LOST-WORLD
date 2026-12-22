# Source and missing-assets register

- JPEG source files: 78
- Source folders: 133
- Empty folders: 28
- Image-specific conversion PRDs: 78
- Total PRDs in project: 237

## Source image count by category

- Enam Kementerian: 12
- Keluarga Kekaisaran: 9
- Pengawasan dan Hukum: 4
- Militer Kekaisaran: 3
- Pemerintahan Daerah: 36
- Penasihat Kekaisaran: 14

## Empty folders detected in original ZIP

- `asset project/Struktur NPC untuk forbidden city/Administrasi Istana/`
- `asset project/Struktur NPC untuk forbidden city/Administrasi Istana/Kasim senior dan kepala kasim/`
- `asset project/Struktur NPC untuk forbidden city/Administrasi Istana/Kepala Administrasi Istana (总管内务府大臣)/`
- `asset project/Struktur NPC untuk forbidden city/Administrasi Istana/NPC pelayanan istana/`
- `asset project/Struktur NPC untuk forbidden city/Administrasi Istana/Tujuh bagian Administrasi Istana/`
- `asset project/Struktur NPC untuk forbidden city/Enam kementrian/Enam kementerian utama (六部)/Kementerian Ritus (礼部)/`
- `asset project/Struktur NPC untuk forbidden city/Militer Kekaisaran/Komandan dan pejabat militer senior/阿桂/`
- `asset project/Struktur NPC untuk forbidden city/Militer Kekaisaran/Komandan Delapan Panji (八旗)/`
- `asset project/Struktur NPC untuk forbidden city/Militer Kekaisaran/Pengawal Istana Kekaisaran/`
- `asset project/Struktur NPC untuk forbidden city/Militer Kekaisaran/Perwira dan komandan pasukan/`
- `asset project/Struktur NPC untuk forbidden city/Militer Kekaisaran/Tentara Kekaisaran dan Tentara Provinsi/`
- `asset project/Struktur NPC untuk forbidden city/Militer Kekaisaran/Tentara Kekaisaran dan Tentara Provinsi/tentara kekaisaran/`
- `asset project/Struktur NPC untuk forbidden city/Militer Kekaisaran/Tentara Kekaisaran dan Tentara Provinsi/tentara kekaisaran/前锋兵/`
- `asset project/Struktur NPC untuk forbidden city/Militer Kekaisaran/Tentara Kekaisaran dan Tentara Provinsi/tentara kekaisaran/弓箭手/`
- `asset project/Struktur NPC untuk forbidden city/Militer Kekaisaran/Tentara Kekaisaran dan Tentara Provinsi/tentara kekaisaran/护军兵/`
- `asset project/Struktur NPC untuk forbidden city/Militer Kekaisaran/Tentara Kekaisaran dan Tentara Provinsi/tentara kekaisaran/旗兵/`
- `asset project/Struktur NPC untuk forbidden city/Militer Kekaisaran/Tentara Kekaisaran dan Tentara Provinsi/tentara kekaisaran/火枪兵/`
- `asset project/Struktur NPC untuk forbidden city/Militer Kekaisaran/Tentara Kekaisaran dan Tentara Provinsi/tentara kekaisaran/炮兵/`
- `asset project/Struktur NPC untuk forbidden city/Militer Kekaisaran/Tentara Kekaisaran dan Tentara Provinsi/tentara kekaisaran/骑兵/`
- `asset project/Struktur NPC untuk forbidden city/Militer Kekaisaran/Tentara Kekaisaran dan Tentara Provinsi/tentara provinsi/`
- `asset project/Struktur NPC untuk forbidden city/Militer Kekaisaran/Tentara Kekaisaran dan Tentara Provinsi/tentara provinsi/守城兵/`
- `asset project/Struktur NPC untuk forbidden city/Militer Kekaisaran/Tentara Kekaisaran dan Tentara Provinsi/tentara provinsi/守门兵/`
- `asset project/Struktur NPC untuk forbidden city/Militer Kekaisaran/Tentara Kekaisaran dan Tentara Provinsi/tentara provinsi/巡逻兵/`
- `asset project/Struktur NPC untuk forbidden city/Militer Kekaisaran/Tentara Kekaisaran dan Tentara Provinsi/tentara provinsi/步兵/`
- `asset project/Struktur NPC untuk forbidden city/Militer Kekaisaran/Tentara Kekaisaran dan Tentara Provinsi/tentara provinsi/水师兵/`
- `asset project/Struktur NPC untuk forbidden city/Militer Kekaisaran/Tentara Kekaisaran dan Tentara Provinsi/tentara provinsi/汛兵/`
- `asset project/Struktur NPC untuk forbidden city/Militer Kekaisaran/Tentara Kekaisaran dan Tentara Provinsi/tentara provinsi/炮兵/`
- `asset project/Struktur NPC untuk forbidden city/Militer Kekaisaran/Tentara Kekaisaran dan Tentara Provinsi/tentara provinsi/马兵/`

## Metadata conflicts and cautions

- `asset project/Struktur NPC untuk forbidden city/Lembaga Pengawasan dan Hukum/Kepala Censorate, Han/金士松/舒常.jpeg` — KONFLIK METADATA: folder bernama 金士松 tetapi file bernama 舒常.jpeg. Jangan tetapkan identitas final sebelum inspeksi visual dan verifikasi.
- `asset project/Struktur NPC untuk forbidden city/Penasihat Kekaisaran/Grand Councillors (军机大臣)/阿桂/阿桂.jpeg` — Nama karakter berada di folder komandan senior; karakter 阿桂 juga memiliki referensi di kategori Penasihat Kekaisaran. Gunakan master character ID lintas kategori setelah identitas dan kostum diverifikasi.
- `asset project/Struktur NPC untuk forbidden city/Penasihat Kekaisaran/Grand Secretaries (大学士)/阿桂/阿桂.jpeg` — Nama karakter berada di folder komandan senior; karakter 阿桂 juga memiliki referensi di kategori Penasihat Kekaisaran. Gunakan master character ID lintas kategori setelah identitas dan kostum diverifikasi.

## Important interpretation

- The 78 JPEGs are already character reference sheets, not finished Blender models. The visible contact-sheet review shows Minecraft/voxel characters, multiple direction views and action/pose panels.
- Files prefixed `sujud` are treated as bowing/prostration pose references; do not produce a duplicate character mesh solely from these files.
- A directory with no images is a missing slot, not proof that a named historical person held a position.
- The folder/file mismatch listed above must be resolved through image inspection and evidence; do not auto-correct the identity.