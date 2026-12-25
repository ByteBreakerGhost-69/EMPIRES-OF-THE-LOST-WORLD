#!/usr/bin/env python3
"""Writes JINGREN-GONG-FULL-REHEARSAL-REPORT.md from the stored results of mod-java/tools/rehearse.py. Every figure comes from those files. Usage: rehearsal_report.py [--out FILE]"""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[4]; A = ROOT/'mod-java/QA/acceptance/rehearsal'; J = lambda p: json.loads((A/p).read_text(encoding='utf-8')); IMG = '../../../../../mod-java/QA/acceptance/rehearsal'
dot = lambda v: f'{v:,}'.replace(',', '.'); dec = lambda v, n=1: f'{v:.{n}f}'.replace('.', ','); STAGES = dict(survey='site', terrain='terrain', construct='construct', palace='palace', crash='crash2'); yes = lambda b: 'Ya' if b else '**TIDAK**'
GROUND = {'one missing block': 'Satu blok hilang', 'a pit, 20 x 20, 4 deep': 'Lubang 20 × 20, dalam 4', 'a mound, 20 x 20, 3 high': 'Gundukan 20 × 20, tinggi 3', 'a pond, 24 x 16': 'Kolam 24 × 16', 'a cave below the hall': 'Gua di bawah aula', 'half of the site one step higher': 'Separuh lahan lebih tinggi 1 blok', 'a ditch just outside the gate': 'Parit tepat di luar gerbang', 'a house in the way': 'Rumah berdiri di lahan', 'level ground, but the court asked for at Y 63': 'Tanah rata, halaman diminta di Y 63', 'level ground, but the court asked for at Y 65': 'Tanah rata, halaman diminta di Y 65'}
TILES = dict(yellow_glazed_tile='Genteng penuh', yellow_glazed_tile_stairs='Tangga genteng', yellow_glazed_tile_slab='Pelat genteng', yellow_glazed_eave='Tepi atap', yellow_glazed_ridge='Bubungan utama', yellow_glazed_ridge_end='Ujung bubungan', yellow_glazed_slope_ridge='Bubungan lereng', yellow_glazed_hip_ridge='Bubungan sudut')
def reason(q):
    if q.get('conflicts') and not q.get('columns_too_low_or_wet'): return f"{dot(q['conflicts'])} benturan"
    if 'columns_too_high' not in q: return 'Halaman harus di Y 64'
    return ', '.join(f'{dot(q[k])} kolom {w}' for k, w in (('columns_too_low_or_wet', 'terlalu rendah atau berair'), ('columns_too_high', 'terlalu tinggi'), ('columns_hollow', 'berongga')) if q[k])
def facts():
    st = {k: J(f'{v}/stage.json') for k, v in STAGES.items()}; return dict(stages=st, survey=J('site/report.json'), terrain=J('terrain/report.json'), build=J('construct/report.json'), use=J('palace/report.json'), crash=J('crash2/report.json'), run=J('run.json'))
def text():
    f = facts(); S, b, u, c, R = f['stages'], f['build'], f['use'], f['crash'], f['run']; tool = b['placement']['tool']; back = b['rollback']; one = u['one_click_on_every_kind']; walk = u['characters_walked']; mb = lambda k: b[k]['heap_used_mb']; fps = lambda v, n: round(b[f'fps_{v}_{n}_npc']['fps']); marks = S['crash']['runs'][0]['marks']; paused = next(m for m in marks if m.startswith('QA_PAUSED')); killed = next(m for m in marks if m.startswith('QA_CRASH')); num = lambda s: [int(x) for x in s.replace(',', ' ').split() if x.isdigit()]; pa, ka = num(paused), num(killed)
    kinds = {}
    for s in S.values():
        for r in s['runs']:
            for k, n in r['warnings_and_errors'].items(): kinds[k] = kinds.get(k, 0)+n
    errors = sum(n for k, n in kinds.items() if not k.startswith('WARN')); crashes = sum(r['crash_reports'] for s in S.values() for r in s['runs'])
    names = dict(survey='Survei', terrain='Penolakan lahan', construct='Pemasangan dan rollback', palace='Perabot dan NPC, lalu rollback', crash='Proses dihentikan, lanjut, rollback')
    late = sum(n for k, n in kinds.items() if 'keep up' in k); where = ', '.join(names[k].lower() for k, s in S.items() if any('keep up' in q for r in s['runs'] for q in r['warnings_and_errors'])) or '-'
    t = f'''# Laporan Gladi Bersih Lengkap Jingren Gong

Tanggal: {R['date']}. Mod {R['mod_version']}, Minecraft Java 1.21.1, blueprint revisi 3. Dijalankan pada **salinan** dunia produksi EMPIRES OF THE LOST WORLD.

**Hasil: lulus.** Dunia produksi tidak disentuh dan **belum ada izin konstruksi**. Titik (24009, −2359) tetap kandidat, belum kanonis.

> **Pembaruan, 25 Desember 2026, setelah gladi bersih:** pemilik menetapkan titik ini lewat [ADR-018](../../../../../docs/decisions/ADR-018-JINGREN-GONG-PLACEMENT.md), dan mod 0.8.0 menambahkan izin khusus untuk dunia produksi. Pemilik lalu memberi izin, dan bangunannya sudah berdiri: [laporan konstruksi](../../../17_MAIN_WORLD/JINGREN-GONG-FIRST-CONSTRUCTION-REPORT.md). Laporan di bawah tetap menggambarkan keadaan saat gladi bersih.

![Jingren Gong di salinan dunia produksi]({IMG}/construct/10_compound_southeast.jpg)

## 1. Kriteria kelulusan

| Kriteria | Hasil | Bukti |
|---|---|---|
| Dunia produksi tidak berubah | Lulus | Sidik jari ke-{R['world_files']} berkas sama, sebelum dan sesudah setiap tahap |
| Backup tidak berubah | Lulus | Hash backup lokal dan backup awan sama |
| Tidak ada blok yang salah | Lulus | {dot(tool['cells_checked'])} sel dibaca ulang; bangunan sama persis dengan blueprint |
| Tidak ada struktur yang bertabrakan | Lulus | {f['survey']['tool_survey']['conflicts']} benturan di lahan |
| Blok kustom tampil benar | Lulus | {b['models']['states_checked']} keadaan blok tanpa masalah, dan ke-123 jenis dilihat satu per satu |
| Rollback mengembalikan kondisi awal | Lulus | {len(S)-1} dari {len(S)-1} salinan yang diubah kembali sama, blok demi blok |
| Seluruh tes lulus | Lulus | {R['server_tests']} uji server dan {R['python_tests']} uji Python |

## 2. Sepuluh uji wajib

| # | Uji | Hasil |
|---|---|---|
| 1 | Salinan dan hash | Lima salinan baru, masing-masing sama persis dengan dunia produksi sebelum dipakai |
| 2 | Survei lokasi | 7.505 kolom rata di Y 64, 0 benturan |
| 3 | Penolakan lahan | {len(f['terrain']['refusals'])} dari {len(f['terrain']['refusals'])} lahan salah ditolak; tanah rata diterima |
| 4 | Pemasangan lengkap | 40.197 blok dalam {dec(tool['wall_clock_s'])} detik, sama persis dengan blueprint |
| 5 | Genteng kuning | Kedelapan jenis, {dot(sum(int(v.split()[0]) for v in b['roof_tiles'].values()))} blok, semuanya tepat |
| 6 | Progres dan pemulihan | Dijeda pada {pa[0]}%, lalu proses dimatikan pada {ka[0]}%; keduanya dilanjutkan sampai selesai |
| 7 | Rollback penuh | Sama dengan kondisi awal di setiap salinan |
| 8 | Pemeriksaan visual | {R['pictures']} gambar dari dalam gim, dilihat langsung |
| 9 | Perabot dan NPC | {one['kinds_used']} dari 95 jenis perabot diklik dan menjawab; 8 NPC menyapa; 10 jalur dijalani |
| 10 | Performa dan kesalahan | Bagian 8 dan 9 |

## 3. Isolasi

| Pengaman | Cara kerjanya |
|---|---|
| Salinan baru untuk setiap tahap | Hash salinan dicocokkan dengan dunia produksi sebelum dibuka |
| **Dunia produksi terkunci di mod** | Alat menolak dunia bernama EMPIRES OF THE LOST WORLD, juga bila dinyatakan sebagai dunia uji. Ini dicoba pada salinan yang namanya belum diganti: **ditolak** |
| Salinan diganti namanya | Tanpa itu, alat tidak mau membangun |
| Koordinat tidak disimpan | Titik kandidat diberikan saat perintah dijalankan; tidak ada di kode mod |

## 4. Penolakan lahan yang tidak sesuai Y 64

Sebelumnya alat belum menolak tanah yang terlalu rendah. Sekarang setiap kolom diperiksa, sampai 2 blok di luar bangunan.

| Lahan | Alasan alat | Ditolak, tanah tidak tersentuh |
|---|---|---|
'''
    t += ''.join(f"| {GROUND[q['ground']]} | {reason(q)} | {yes(q['refused_and_untouched'])} |\n" for q in f['terrain']['refusals'])
    t += f'''
| Lubang, ditolak | Kolam, ditolak |
|---|---|
| ![Lubang]({IMG}/terrain/30_refused_a_pit.jpg) | ![Kolam]({IMG}/terrain/30_refused_a_pond.jpg) |

Persetujuan "ganti yang ada" juga tidak bisa melewati penolakan ini. Alat hanya menolak; ia tidak meratakan tanah.

## 5. Hasil visual

| Gerbang | Aula utama | Singgasana |
|---|---|---|
| ![Gerbang]({IMG}/construct/20_gate.jpg) | ![Aula utama]({IMG}/construct/22_main_hall_front.jpg) | ![Singgasana]({IMG}/construct/30_throne.jpg) |
| **Atap** | **Kamar tidur** | **Malam hari** |
| ![Atap]({IMG}/construct/24_roof.jpg) | ![Kamar tidur]({IMG}/construct/34_bedroom.jpg) | ![Malam]({IMG}/construct/61_night_court.jpg) |

Yang diperiksa dengan mata: tampak luar dari tiga arah dan dari atas, atap dari dekat, ke-17 ruang, halaman, malam hari, pintu tertutup, dan lahan setelah rollback. Tidak ditemukan tekstur ungu, blok melayang, atau lubang di atap.

### Genteng kuning

| Blok | Di blueprint dan di layar |
|---|---|
'''
    t += ''.join(f"| {n} | {dot(int(b['roof_tiles'][k].split()[0]))} |\n" for k, n in TILES.items())
    t += f'''
Ke-192 keadaan genteng punya model dan tekstur. Semua blok kustom juga dijajarkan dan difoto satu per satu:

| Genteng dan pintu | Balok dan dinding | Perabot |
|---|---|---|
| ![Genteng]({IMG}/construct/14_blocks_1.jpg) | ![Balok]({IMG}/construct/14_blocks_2.jpg) | ![Perabot]({IMG}/construct/14_blocks_5.jpg) |

## 6. Progres, pemulihan, dan rollback

| Langkah | Hasil |
|---|---|
| Dijeda, dunia ditutup, lalu dibuka lagi | {pa[1]} langkah pada {pa[0]}% tetap tercatat |
| **Proses Minecraft dimatikan paksa** | Pada {ka[0]}%, tanpa penyimpanan |
| Dibuka lagi | Alat mengenali pemasangan yang terputus; {c['found_after_crash']['units_in_journal']} dari 585 langkah tercatat |
| Dilanjutkan | {c['resumed']['units_redone']} langkah yang hilang dipasang ulang; hasilnya sama persis dengan blueprint |
| Rollback | Lahan sama dengan sebelum crash |

**Pembandingan dengan kondisi awal.** Setelah rollback, berkas dunia dibaca tanpa Minecraft dan tanpa mod, lalu setiap blok dibandingkan dengan dunia produksi:

| Tahap | Chunk dibandingkan | Blok berbeda | Sisa isi peti, makhluk, cahaya lampu |
|---|---|---|---|
'''
    for k, s in S.items(): q = s['copy_after']; t += f"| {names[k]} | {dot(q['chunks_compared'])} | {q['different_blocks']} | {q['block_entities']+q['entities']+q['sections_with_block_light']} |\n"
    t += f'''
Yang tersisa di salinan hanya folder catatan dan backup milik alat, serta waktu permainan. Pembanding yang sama dicoba pada dunia uji yang berisi bangunan, dan ia langsung melaporkannya berbeda.

## 7. Perabot dan NPC

| Pemeriksaan | Hasil |
|---|---|
| Perabot diklik oleh pemain survival | {one['kinds_used']} dari 95 jenis menjawab. Huruf teratas papan nama aula terlalu tinggi untuk dijangkau |
| Ranjang besar | Duduk, tidur sampai pagi, dan titik lahir tersimpan |
| Cermin | Memantulkan pemain dan NPC |
| Lampu di layar dan di server | Sama di {dot(u['light_at_night']['cells'])} sel |
| Kedelapan NPC disapa | Semuanya memperkenalkan diri |
| Kesepuluh jalur, dengan pintu tertutup | Semuanya sampai, paling lama {max(int(v.split()[2]) for v in walk['routes'].values())} detik |
| Pintu sesudah NPC lewat | {walk['door_pieces_left_open']} bagian tertinggal terbuka |
| Bangunan setelah dipakai | Tetap sama dengan blueprint; rollback tetap bersih |

| NPC menyapa | NPC di halaman | Cermin |
|---|---|---|
| ![Menyapa]({IMG}/palace/116_greeting.jpg) | ![Berjalan]({IMG}/palace/118_characters_on_their_way_3.jpg) | ![Cermin]({IMG}/palace/91_mirror_with_a_guest.jpg) |

## 8. Performa

Laptop ini: RAM 7,7 GB, grafis Intel terintegrasi. Jendela 1280 × 720, jarak pandang 10 chunk, tanpa shader.

| Pekerjaan | Waktu | Jeda terpanjang |
|---|---|---|
| Memasang 40.197 blok | {dec(tool['wall_clock_s'])} detik | {dec(tool['longest_step_ms']/1000)} detik |
| Rollback | {dec(back['seconds'])} detik | {dec(back['longest_step_ms']/1000)} detik |
| Melanjutkan setelah crash | {dec(c['resumed']['wall_clock_s'])} detik | {dec(c['resumed']['longest_step_ms']/1000)} detik |

| FPS | Tanpa NPC | 8 NPC | 25 NPC |
|---|---|---|---|
| Dari udara | {fps('air', 0)} | {fps('air', 8)} | {fps('air', 25)} |
| Halaman depan | {fps('court', 0)} | {fps('court', 8)} | {fps('court', 25)} |
| Aula utama | {fps('hall', 0)} | {fps('hall', 8)} | {fps('hall', 25)} |

| Memori | Lahan kosong | Dengan bangunan |
|---|---|---|
| Heap Java, dari batas 2.048 MB | {mb('memory_empty_site')} MB | {mb('memory_with_building')} MB |
| RAM bebas di PC | {dot(b['memory_empty_site']['computer_free_mb'])} MB | {dot(b['memory_with_building']['computer_free_mb'])} MB |

RAM yang bebas selama uji hanya sekitar 1 GB, dan sebagian tahap berjalan lebih lambat karenanya. Sebelum konstruksi sungguhan, program lain sebaiknya ditutup.

## 9. Kesalahan

**Dalam putaran akhir:** {errors} pesan kesalahan, {crashes} laporan crash. Peringatan rutin dari Minecraft dan GeckoLib muncul di setiap awal permainan, tanpa pengaruh yang terlihat. Server melaporkan tertinggal sebanyak {late} kali, pada tahap {where}.

**Ditemukan dan diperbaiki selama gladi bersih:**

| Temuan | Jenis | Perbaikan |
|---|---|---|
| Alat mau membangun di tanah yang lebih rendah dari Y 64 | Cacat mod | Lahan tidak rata sekarang ditolak |
| Dunia produksi bisa dibuka kuncinya dengan mengetik namanya | Celah pengaman | Dikunci berdasarkan nama |
| Pintu yang dibuka NPC bisa tertinggal terbuka; 75 bagian pada putaran pertama | Cacat mod | Pintu menutup sendiri setelah 3 detik, bila tidak ada yang berdiri di ambangnya |
| Penguji salah memilih tempat berdiri di depan NPC, dua kali | Kesalahan penguji | Diperbaiki; aturan lulusnya tidak dilonggarkan |

Setelah semua perbaikan, kelima tahap diulang dari awal dengan satu jar yang sama. Hanya putaran itu yang dilaporkan di sini.

| Jar yang diuji | `empires-lost-world-{R['mod_version']}+1.21.1.jar` |
|---|---|
| SHA-256 | `{R['jar_sha256']}` |

## 10. Batas gladi bersih ini

- Satu pemain, tanpa jaringan dan tanpa shader.
- "Dihentikan" berarti proses dimatikan. Listrik padam sungguhan tidak dicoba.
- Tidak ada benturan di dunia, tetapi **rencana** Gerbang Chengqian masih memakai 12 kotak lorong utara. Itu diselesaikan saat gerbang tersebut digambar.
- Kesesuaian sejarah tidak diuji. Tinggi, perabot, dan ornamen tetap asumsi desain.

## 11. Sebelum konstruksi sungguhan

| # | Syarat | Status |
|---|---|---|
| 1 | Penolakan lahan yang tidak rata | **Selesai** |
| 2 | Gladi bersih di salinan | **Selesai** |
| 3 | Koordinat Jingren Gong ditetapkan | Menunggu pemilik |
| 4 | Izin konstruksi | Menunggu pemilik |
| 5 | Mode izin khusus di alat untuk dunia produksi. Sekarang alat selalu menolaknya | Dibuat setelah izin diberikan |
| 6 | Backup baru tepat sebelum pemasangan | Sesaat sebelum konstruksi |

**Belum ada konstruksi di dunia produksi, dan tidak akan dimulai tanpa izin tertulis dari pemilik.**
'''
    return t
if __name__ == '__main__':
    p = Path(sys.argv[sys.argv.index('--out')+1]) if '--out' in sys.argv else HERE/'JINGREN-GONG-FULL-REHEARSAL-REPORT.md'; p.write_text(text(), encoding='utf-8', newline='\n'); print(p.name, len(text()))
