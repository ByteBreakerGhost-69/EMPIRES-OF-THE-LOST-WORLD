# CHARACTER_PRODUCTION

Koleksi karakter Qing bergaya Minecraft untuk Kota Terlarang sekitar 1790 (Blender 5.2 LTS).

- `PRODUCTION_PROGRESS.md`: jumlah dan status setiap karakter.
- `MASTER_REGISTRY/`: `CHARACTER_MASTER_REGISTRY.csv` dan `.json`, `SOURCE_INDEX.csv` (78 gambar sumber ke karakter), `VISUAL_QA.json` (hasil pemeriksaan mata).
- `CHARACTERS/<KATEGORI>/<ID>/`: `<ID>.blend`, `exports/<ID>.glb`, `textures/`, `renders/`, `scripts/spec.json`, `CHARACTER_NOTES.md` (spesifikasi), `QA_REPORT.md`, `qa.json`, `metadata.json`.
- `RENDERS/`: lembar kontak per kategori.
- `SHARED_ASSETS/SCRIPTS/`: `roster.py` (data desain), `factory.py` (tubuh dan kostum), `props.py`, `voxelkit.py`, `produce.py`, `qa_export.py`, `registry.py`, `assets.py`.
- `SHARED_ASSETS/PROPS/`: kuda dan meriam, aset terpisah yang diminta brief kavaleri dan artileri.

ID `CHR-…` berasal dari Production Bible; `GEN-…` adalah NPC generik fiktif untuk slot tanpa gambar.
Folder ini berada di dekat akar proyek karena Blender di Windows gagal membuka jalur di atas 260 karakter, dan `OUTPUTS/` di dalam Bible melewati batas itu.
