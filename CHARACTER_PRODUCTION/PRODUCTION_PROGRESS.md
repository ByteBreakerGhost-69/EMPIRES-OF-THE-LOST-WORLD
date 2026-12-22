# PRODUCTION_PROGRESS

Diperbarui otomatis 2026-12-22 16:08 oleh `SHARED_ASSETS/SCRIPTS/registry.py`.

| Tahap | Jumlah |
|---|---|
| Dibutuhkan | 112 |
| Diteliti dan didesain | 112 |
| Dimodelkan | 112 |
| Bertekstur | 112 |
| Di-rig | 112 |
| Dirender | 112 |
| FINALIZED | 112 |
| Perlu revisi | 0 |
| Tersisa | 0 |

| Kategori | Total | FINALIZED |
|---|---|---|
| IMPERIAL_FAMILY | 9 | 9 |
| GRAND_COUNCIL | 7 | 7 |
| GOVERNMENT_OFFICIALS | 45 | 45 |
| MILITARY | 26 | 26 |
| PALACE_ADMINISTRATION | 12 | 12 |
| OTHER_NPCS | 13 | 13 |

Berikutnya: tidak ada karakter tersisa; lihat BLOCKERS_AND_ISSUES.md untuk slot yang sengaja tidak dibuat.

Melanjutkan di sesi baru (dari `CHARACTER_PRODUCTION/SHARED_ASSETS/SCRIPTS`):

```
blender -b --python produce.py -- ID [ID ...] [--skip-done]
python registry.py
```

Setelah membuat ulang karakter, periksa rendernya dan catat hasilnya di `MASTER_REGISTRY/VISUAL_QA.json` sebelum menjalankan `registry.py`.

| ID | Nama | Peran | Status |
|---|---|---|---|
| CHR-47D84D76 | Kaisar Qianlong (乾隆帝) | Kaisar | FINALIZED |
| CHR-19ED1319 | Yongyan (永琰) | Putra kaisar | FINALIZED |
| CHR-6DA46409 | Yonglin (永璘) | Putra kaisar | FINALIZED |
| CHR-9D822563 | Putri Gulun Hexiao (固伦和孝公主) | Putri kaisar | FINALIZED |
| CHR-971EA13B | Putri Gulun Hejing (固伦和敬公主) | Putri kaisar | FINALIZED |
| CHR-C7EA0060 | Selir Mulia Wan (婉贵妃) | Selir kaisar | FINALIZED |
| CHR-7738BB95 | Selir Mulia Xun (循贵妃) | Selir kaisar | FINALIZED |
| CHR-2368D830 | Selir Mulia Yu (愉贵妃) | Selir kaisar | FINALIZED |
| CHR-B2D3E956 | Selir Mulia Ying (穎贵妃) | Selir kaisar | FINALIZED |
| CHR-D918F53F | Heshen (和珅) | Dewan Agung dan Sekretaris Agung | FINALIZED |
| CHR-6DC42B47 | Agui (阿桂) | Dewan Agung dan Sekretaris Agung; juga slot militer kosong | FINALIZED |
| CHR-8D7E2271 | Qinggui (庆桂) | Dewan Agung | FINALIZED |
| CHR-E11654D7 | Wang Jie (王杰) | Dewan Agung dan Sekretaris Agung | FINALIZED |
| CHR-F514BADF | Fuchang'an (福长安) | Dewan Agung | FINALIZED |
| CHR-E3EE828B | Dong Gao (Dewan Agung) (董诰) | Dewan Agung | FINALIZED |
| CHR-BD72319C | Ji Huang (Sekretaris Agung) (嵇璜) | Sekretaris Agung | FINALIZED |
| CHR-98F45FC6 | Mingliang (Kementerian Hukum) (明亮) | Menteri Hukum | FINALIZED |
| CHR-35CF77DF | Bayansan (巴延三) | Menteri Keuangan (Manchu) | FINALIZED |
| CHR-B106CB0F | Dong Gao (Kementerian Keuangan) (董诰) | Menteri Keuangan (Han) | FINALIZED |
| CHR-E90BDECE | Ji Huang (Kementerian Pekerjaan Umum) (嵇璜) | Menteri Pekerjaan Umum | FINALIZED |
| CHR-D01EE04E | Liu E (刘峨) | Menteri Perang | FINALIZED |
| CHR-01814D51 | E'ertai (鄂尔泰) | Menteri Personalia | FINALIZED |
| CHR-6E231F9F | Jin Shisong (金士松) | Kepala Censorate (Han) | FINALIZED |
| CHR-783647B8 | Shuchang (舒常) | Kepala Censorate (Manchu) | FINALIZED |
| CHR-40FF4D12 | Kaning'a (喀宁阿) | Mantan Menteri Hukum (Manchu) | FINALIZED |
| CHR-53BC4096 | Mingliang (Censorate) (明亮) | Censorate / Menteri Hukum | FINALIZED |
| CHR-AF91CA02 | Hailancha (海兰察) | Komandan militer senior | FINALIZED |
| CHR-5B7E4CDE | Fukang'an (福康安) | Komandan militer senior dan Gubernur Jenderal | FINALIZED |
| CHR-11C5A66A | Ehui (鄂辉) | Komandan militer senior dan Gubernur Jenderal | FINALIZED |
| CHR-0CFA7660 | Wulana (伍拉纳) | Gubernur Jenderal | FINALIZED |
| CHR-BD16C907 | Baoning (保宁) | Gubernur Jenderal | FINALIZED |
| CHR-7EF7C89B | Lebao (勒保) | Gubernur Jenderal | FINALIZED |
| CHR-D82303D7 | Sun Shiyi (孙士毅) | Gubernur Jenderal | FINALIZED |
| CHR-9F73EB9B | Fugang (富纲) | Gubernur Jenderal | FINALIZED |
| CHR-D762BF32 | Liang Kentang (梁肯堂) | Gubernur Jenderal; juga lembar Henan | FINALIZED |
| CHR-DB82E96B | Bi Yuan (毕沅) | Gubernur Jenderal | FINALIZED |
| CHR-5B7E4CDE-V2 | Fukang'an (Gubernur Jenderal) (福康安) | Gubernur Jenderal | FINALIZED |
| CHR-11C5A66A-V2 | Ehui (Gubernur Jenderal) (鄂辉) | Gubernur Jenderal | FINALIZED |
| CHR-150944A0 | He Yucheng (何裕城) | Gubernur provinsi Anhui; juga slot Jiangxi | FINALIZED |
| CHR-A8E83BEA | Kang Jitian (康基田) | Gubernur provinsi Anhui | FINALIZED |
| CHR-46CC0430 | Zhu Gui (朱珪) | Gubernur provinsi Anhui | FINALIZED |
| CHR-8CC0EF81 | Xu Sizeng (徐嗣曾) | Gubernur provinsi Fujian | FINALIZED |
| CHR-279F0E18 | Pu Lin (浦霖) | Gubernur provinsi Fujian; juga lembar Hunan | FINALIZED |
| CHR-BF5036C7 | Guo Shixun (郭世勋) | Gubernur provinsi Guangdong | FINALIZED |
| CHR-4DDC13D7 | Sun Yongqing (孙永清) | Gubernur provinsi Guangxi | FINALIZED |
| CHR-5A323708 | Chen Yongfu (陈用敷) | Gubernur provinsi Guangxi | FINALIZED |
| CHR-4CDDC0A5 | Elechun (额勒春) | Gubernur provinsi Guizhou | FINALIZED |
| CHR-67C17EFF | Muhelin (穆和蔺) | Gubernur provinsi Henan | FINALIZED |
| CHR-9B5C6663 | Huiling (惠龄) | Gubernur provinsi Hubei; juga lembar Shandong | FINALIZED |
| CHR-385CB5F0 | Funing (福宁) | Gubernur provinsi Hubei | FINALIZED |
| CHR-261E2720 | Feng Guangxiong (冯光熊) | Gubernur provinsi Hunan | FINALIZED |
| CHR-F4DD3C86 | Fusong (福崧) | Gubernur provinsi Jiangsu; juga slot Zhejiang | FINALIZED |
| CHR-422762F5 | Yao Fen (姚棻) | Gubernur provinsi Jiangxi | FINALIZED |
| CHR-F11A44CC | Qin Cheng'en (秦承恩) | Gubernur provinsi Shaanxi | FINALIZED |
| CHR-D7DFAB16 | Changlin (长麟) | Gubernur provinsi Shandong | FINALIZED |
| CHR-26CCA78A | Shulin (书麟) | Gubernur provinsi Shanxi | FINALIZED |
| CHR-4AAAECDF | Haining (海宁) | Gubernur provinsi Shanxi; juga lembar Zhejiang | FINALIZED |
| CHR-4A1E16A2 | Tan Shangzhong (谭尚忠) | Gubernur provinsi Yunnan | FINALIZED |
| CHR-FD37A392 | Langgan (琅玕) | Gubernur provinsi Zhejiang | FINALIZED |
| GEN-PAL-01 | Kepala Kasim (总管太监) | Kepala kasim | FINALIZED |
| GEN-PAL-02 | Kasim Senior (首领太监) | Kasim senior | FINALIZED |
| GEN-PAL-03 | Menteri Rumah Tangga Istana (总管内务府大臣) | Kepala administrasi istana | FINALIZED |
| GEN-PAL-04 | Pelayan Istana (太监) | Kasim pelayan pembawa nampan | FINALIZED |
| GEN-PAL-05 | Dayang Istana (宫女) | Dayang pelayan | FINALIZED |
| GEN-PAL-06 | Petugas Departemen Perbendaharaan (广储司) | Staf gudang dan perbendaharaan | FINALIZED |
| GEN-PAL-07 | Petugas Departemen Pengawal dan Perburuan (都虞司) | Staf personalia dan perburuan | FINALIZED |
| GEN-PAL-08 | Petugas Departemen Upacara (掌仪司) | Staf upacara | FINALIZED |
| GEN-PAL-09 | Petugas Departemen Akuntansi (会计司) | Juru hitung tanah dan pendapatan | FINALIZED |
| GEN-PAL-10 | Petugas Departemen Konstruksi (营造司) | Pengawas bangunan istana | FINALIZED |
| GEN-PAL-11 | Petugas Departemen Peradilan (慎刑司) | Penegak disiplin istana | FINALIZED |
| GEN-PAL-12 | Petugas Departemen Peternakan (庆丰司) | Pengurus ternak istana | FINALIZED |
| GEN-GOV-01 | Menteri Ritus (礼部尚书) | Menteri Ritus (tokoh generik) | FINALIZED |
| GEN-GOV-02 | Staf Kementerian Ritus (礼部司官) | Petugas upacara | FINALIZED |
| GEN-GOV-03 | Juru Tulis Provinsi (书吏) | Juru tulis kantor provinsi | FINALIZED |
| GEN-GOV-04 | Pembawa Dokumen Provinsi (差役) | Pembawa dokumen kantor | FINALIZED |
| GEN-GOV-05 | Petugas Loket (典吏) | Petugas loket pemerintahan; memenuhi peran administrator roster induk | FINALIZED |
| GEN-MIL-01 | Komandan Delapan Panji (八旗都统) | Komandan panji | FINALIZED |
| GEN-MIL-02 | Wakil Komandan Panji (八旗副都统) | Wakil komandan panji | FINALIZED |
| GEN-MIL-03 | Pengawal Kaisar (御前侍卫) | Pengawal pribadi kaisar; memenuhi bodyguard roster induk | FINALIZED |
| GEN-MIL-04 | Komandan Lapangan (将领) | Komandan lapangan; memenuhi commander roster induk | FINALIZED |
| GEN-MIL-05 | Kapten (千总) | Kapten; memenuhi captain roster induk | FINALIZED |
| GEN-MIL-06 | Pembawa Perintah (传令兵) | Pembawa perintah lapangan | FINALIZED |
| GEN-MIL-07 | Pengatur Formasi (教习) | Pengatur formasi dan pelatih | FINALIZED |
| GEN-MIL-08 | Prajurit Garda Depan (前锋兵) | Garda depan | FINALIZED |
| GEN-MIL-09 | Pemanah (弓箭手) | Pemanah; memenuhi archer roster induk | FINALIZED |
| GEN-MIL-10 | Garda Elite Istana (护军兵) | Garda elite istana | FINALIZED |
| GEN-MIL-11 | Prajurit Panji (旗兵) | Pembawa panji | FINALIZED |
| GEN-MIL-12 | Prajurit Senapan Sundut (火枪兵) | Penembak senapan sundut | FINALIZED |
| GEN-MIL-13 | Prajurit Meriam Panji (炮兵) | Awak meriam panji | FINALIZED |
| GEN-MIL-14 | Penunggang Kavaleri (骑兵) | Penunggang kavaleri; memenuhi cavalry rider roster induk | FINALIZED |
| GEN-MIL-15 | Prajurit Penjaga Tembok (守城兵) | Penjaga tembok kota | FINALIZED |
| GEN-MIL-16 | Prajurit Penjaga Gerbang (守门兵) | Penjaga gerbang; memenuhi gate guard roster induk | FINALIZED |
| GEN-MIL-17 | Prajurit Patroli (巡逻兵) | Patroli malam; memenuhi patrol guard roster induk | FINALIZED |
| GEN-MIL-18 | Prajurit Infanteri (步兵) | Infanteri | FINALIZED |
| GEN-MIL-19 | Prajurit Angkatan Air (水师兵) | Prajurit angkatan air | FINALIZED |
| GEN-MIL-20 | Prajurit Pos Jaga (汛兵) | Prajurit pos jaga daerah | FINALIZED |
| GEN-MIL-21 | Prajurit Meriam Provinsi (炮兵（省）) | Awak meriam provinsi | FINALIZED |
| GEN-MIL-22 | Prajurit Berkuda Provinsi (马兵) | Prajurit berkuda provinsi | FINALIZED |
| GEN-MIL-23 | Penjaga Gudang Bawah Tanah (地库守卫) | Penjaga gudang bawah tanah kekaisaran | FINALIZED |
| GEN-OTH-01 | Warga Pria (居民（男）) | Warga kota | FINALIZED |
| GEN-OTH-02 | Warga Wanita (居民（女）) | Warga kota | FINALIZED |
| GEN-OTH-03 | Petani (农民) | Petani | FINALIZED |
| GEN-OTH-04 | Juru Masak (厨师) | Juru masak | FINALIZED |
| GEN-OTH-05 | Pedagang (商人) | Pedagang kain | FINALIZED |
| GEN-OTH-06 | Perajin (工匠) | Tukang kayu | FINALIZED |
| GEN-OTH-07 | Tabib (郎中) | Tabib | FINALIZED |
| GEN-OTH-08 | Cendekiawan (书生) | Cendekiawan | FINALIZED |
| GEN-OTH-09 | Kurir Pos (驿卒) | Kurir pos | FINALIZED |
| GEN-OTH-10 | Kurator Museum (典藏官) | Kurator Aula Sejarah | FINALIZED |
| GEN-OTH-11 | Pengurus Kandang (马夫) | Pengurus kandang kuda | FINALIZED |
| GEN-OTH-12 | Pekerja Servis (杂役) | Pekerja kebersihan dan air | FINALIZED |
| GEN-OTH-13 | Penjaga Fasilitas (看守) | Penjaga lampu dan fasilitas | FINALIZED |
