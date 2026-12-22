# PRODUCTION_LOG

## 22 Desember 2026

1. **Audit.** 78 gambar sumber, 57 PRD slot kosong, dan roster `docs/10` dipetakan ke 112 karakter: 54 tokoh bernama, 5 varian kostum, 53 NPC generik.
2. **Struktur.** Kaisar dan kit pembuat karakter dipindahkan ke `CHARACTER_PRODUCTION/`. Berkas di `SOURCE_ASSETS/` tidak disentuh.
3. **Pembuat karakter.** `factory.py`, `props.py`, dan `roster.py` ditulis memakai proporsi, kerapatan texel, dan tulang yang sama dengan Kaisar.
4. **Produksi pertama.** 110 dari 111 karakter baru jadi; CHR-E90BDECE gagal karena nama warna kerah, lalu diperbaiki.
5. **Pemeriksaan mata.** Semua render depan, belakang, kiri, kanan, tiga perempat, kepala, jalan, dan pose peran dilihat di lembar kontak. Cacat yang ditemukan dan diperbaiki:
   - kunci dan bendera komando melayang mendatar saat lengan terangkat;
   - kipas terbuka tertutup manset dan terbaca sebagai jari;
   - ikat kepala tidak menutup dahi, bagian atas kepala tanpa rambut;
   - celah kulit di puncak kopiah;
   - bendera punggung menyatu dengan ikat kepala;
   - kalung merah tidak terbaca di jubah merah tua;
   - lutut menembus tanah sampai 0,51 u di antara keyframe berlutut;
   - pose dengan senjata panjang terpotong bingkai.
6. **Aset pendamping.** Kuda berpelana (WALK, IDLE) dan meriam (RECOIL) di `SHARED_ASSETS/PROPS/`.
