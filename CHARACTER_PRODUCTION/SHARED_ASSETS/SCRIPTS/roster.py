"""Master roster: one entry per unique character. Appearance fields feed factory.build(); the rest feeds the registry.
src = reference sheet numbers (see MASTER_REGISTRY/SOURCE_INDEX.csv). interp = what is my interpretation, not evidence."""
F = dict(IMP="IMPERIAL_FAMILY", COU="GRAND_COUNCIL", GOV="GOVERNMENT_OFFICIALS", PAL="PALACE_ADMINISTRATION", MIL="MILITARY", OTH="OTHER_NPCS")
R = []
def add(id, name, zh, py, cat, role, base, src=(), **k):
    d = {**base, **k}; d.update(id=id, name=name, zh=zh, pinyin=py, cat=F[cat], role=role, src=list(src)); d.setdefault("kind", "NAMED" if src else "GENERIC_FICTIONAL"); R.append(d)

OFF = dict(style="official", cap="court", feather=1, hem="wave", slit=1, wide=1, act="PRESENT")
MIN = dict(OFF, collar="stepped", chest="crane", shoulder="GOLD", cuff="GREYBLUE", hem="scroll", under="STRIPEB", ustripe="WAVE_LIGHT", beads="BEAD", right="scroll", left="tablet", finial="JADE", neck="NAVY")
NAVY = dict(OFF, robe="NAVY", collar="pointed", chest="dragon", cuff="NAVY", under="STRIPEB", ustripe="WAVE_LIGHT", beads="BEAD", beads2="BLUEBEAD", belt="BLACK", finial="RUBY", left="tablet")
CEN = dict(NAVY, waist=[("tassel", 2.6)])
GG = dict(NAVY, waist=[("pouch", 2.6)])
PG = dict(NAVY, finial="SAPPHIRE", waist=[("pouch", 2.6, "BRASS", "GREEN")])
COU = dict(MIN, robe="NAVY", finial="GOLD", cuff="NAVY", collarc=("NAVY", "GOLD_DARK"), shoulder=None)
LADY = dict(style="lady", female=1, cap="liangbatou", queue=0, lapel="pipa", collar="round", wide=1, beads="PALEBEAD", hem=None, right="handkerchief", undercuff="PEARL", boot="CREAM", sole="PEARL", act="GREET", neck="SKIN")

# ================= imperial family
add("CHR-47D84D76", "Kaisar Qianlong", "乾隆帝", "Qianlong Di", "IMP", "Kaisar", {}, [13], prebuilt=1)
PR_ = dict(NAVY, cuff="YELLOW", cuffp="GOLD_CLOTH_LIGHT", under="YELLOW", ustripe=None, shoulder="GOLD", belt="GOLD_CLOTH", waist=[("tassel", 2.6, "JADE")])
add("CHR-19ED1319", "Yongyan", "永琰", "Yongyan", "IMP", "Putra kaisar", PR_, [14], beard="none", brow="flat", right="folio", interp="folio kuning di tangan kanan")
add("CHR-6DA46409", "Yonglin", "永璘", "Yonglin", "IMP", "Putra kaisar", PR_, [15], beard="goatee_s", brow="angry", right="fan", waist=[("tassel", 2.6, "JADE"), ("jade", -2.6)], interp="kipas lipat dan liontin giok kedua")
add("CHR-9D822563", "Putri Gulun Hexiao", "固伦和孝公主", "Gulun Hexiao Gongzhu", "IMP", "Putri kaisar", LADY, [16], robe="YELLOW", edge="TRIMTEAL", cuff="TRIMTEAL", under="TRIMTEAL", motif=16, crown=("RED", "peony"), sidef="KING", backf="KING", tassel="PEARL", pendant="RED", braid=1)
add("CHR-971EA13B", "Putri Gulun Hejing", "固伦和敬公主", "Gulun Hejing Gongzhu", "IMP", "Putri kaisar", LADY, [17], robe="ORANGE", edge="TRIMRED", cuff="TRIMRED", under="TRIMRED", motif=17, crown=("PINK", "peony"), sidef="ORANGE", backf="PINK", tassel="ORANGE", pendant="JADE", braid=1, right="openfan", interp="kipas terbuka menggantikan saputangan agar siluetnya berbeda dari Hexiao")
add("CHR-C7EA0060", "Selir Mulia Wan", "婉贵妃", "Wan Guifei", "IMP", "Selir kaisar", LADY, [18], robe="CORAL", edge="TRIMGREEN", cuff="TRIMGREEN", under="PALETEAL", motif=18, crown=("RED", "peony"), sidef="CORAL", backf="RED", tassel="JADE", pendant="JADE")
add("CHR-7738BB95", "Selir Mulia Xun", "循贵妃", "Xun Guifei", "IMP", "Selir kaisar", LADY, [19], robe="PINK", edge="TRIMGOLD", cuff="TRIMGOLD", under="PALEPINK", motif=19, crown=("PINK", "lotus"), sidef="PINK", backf="GOLD_CLOTH", tassel="PINK", pendant="JADE", right="openfan", interp="kipas terbuka")
add("CHR-2368D830", "Selir Mulia Yu", "愉贵妃", "Yu Guifei", "IMP", "Selir kaisar", LADY, [20], robe="PEACH", edge="TRIMGREEN", cuff="TRIMGREEN", under="PALETEAL", motif=20, crown=("PINK", "peony"), sidef="KING", backf="PINK", tassel="PINK", pendant="PINK", left="sealbox", interp="kotak perhiasan di tangan kiri")
add("CHR-B2D3E956", "Selir Mulia Ying", "穎贵妃", "Ying Guifei", "IMP", "Selir kaisar", LADY, [21], robe="PURPLE", edge="TRIMGOLD", cuff="TRIMGOLD", under="BEIGE", motif=21, crown=("KING", "fan"), sidef="RED", backf="RED", tassel="RED", pendant="RED")

# ================= Grand Council / Grand Secretariat
add("CHR-D918F53F", "Heshen", "和珅", "Heshen", "COU", "Dewan Agung dan Sekretaris Agung", COU, [66, 74, 65, 73], beard="goatee", brow="flat", shoulder="GOLD", waist=[("jade", 2.6)], interp="giok pinggang")
add("CHR-6DC42B47", "Agui", "阿桂", "Agui", "COU", "Dewan Agung dan Sekretaris Agung; juga slot militer kosong", COU, [72, 78, 71, 77], hair="GREYHAIR", beard="goatee_l", elder=1, finial="JADE", waist=[("sabre", 4.9)], left=("books",), cap="fur", interp="topi berbulu, pedang pinggang (slot militer MISS-007) dan buku")
add("CHR-8D7E2271", "Qinggui", "庆桂", "Qinggui", "COU", "Dewan Agung", COU, [67], hair="WHITEHAIR", beard="droop", elder=1, right="tube")
add("CHR-E11654D7", "Wang Jie", "王杰", "Wang Jie", "COU", "Dewan Agung dan Sekretaris Agung", COU, [68, 76], beard="fu", brow="thick", right="brush", left="folio", interp="kuas dan folio")
add("CHR-F514BADF", "Fuchang'an", "福长安", "Fuchang'an", "COU", "Dewan Agung", COU, [69], hair="GREYHAIR", beard="goatee_l", elder=1, glasses="square", right="sealbox", left=None, waist=[("pouch", 2.6)], interp="kotak segel")
add("CHR-E3EE828B", "Dong Gao (Dewan Agung)", "董诰", "Dong Gao", "COU", "Dewan Agung", COU, [70], beard="full", brow="thick", right="map", interp="gulungan lukisan terbuka")
add("CHR-BD72319C", "Ji Huang (Sekretaris Agung)", "嵇璜", "Ji Huang", "COU", "Sekretaris Agung", COU, [75], beard="mou", brow="flat", right="books", left="tablet", cheek=1, interp="tumpukan buku")

# ================= ministers
add("CHR-98F45FC6", "Mingliang (Kementerian Hukum)", "明亮", "Mingliang", "GOV", "Menteri Hukum", MIN, [2, 1], robe="MAROON", beads="CORAL", finial="GOLD", beard="circle")
add("CHR-35CF77DF", "Bayansan", "巴延三", "Bayansan", "GOV", "Menteri Keuangan (Manchu)", MIN, [3, 4], robe="MAROON", beads="CORAL", beard="circle", blong=1, chest="bird", left="abacus", waist=[("pouch", 2.6)], interp="sempoa dan lencana burung emas")
add("CHR-B106CB0F", "Dong Gao (Kementerian Keuangan)", "董诰", "Dong Gao", "GOV", "Menteri Keuangan (Han)", MIN, [5, 6], robe="MAROON", beads="CORAL", hair="GREYHAIR", elder=1, beard="circle", blong=1, variant_of="CHR-E3EE828B", left="folio", interp="folio")
add("CHR-E90BDECE", "Ji Huang (Kementerian Pekerjaan Umum)", "嵇璜", "Ji Huang", "GOV", "Menteri Pekerjaan Umum", MIN, [8, 7], robe="PURPLENAVY", sleeve="GREEN", collar="plain", chest="bird", shoulder=None, slitc="PURPLE", beads="BEAD", beads2="JADE", beard="circle", variant_of="CHR-BD72319C")
add("CHR-D01EE04E", "Liu E", "刘峨", "Liu E", "GOV", "Menteri Perang", MIN, [10, 9], robe="CRIMSON", beads="YELLOW", chest="beast", beard="circle", brow="angry", waist=[("sabre", 4.9)], belt="LEATHER", buckle="GOLD")
add("CHR-01814D51", "E'ertai", "鄂尔泰", "E'ertai", "GOV", "Menteri Personalia", MIN, [12, 11], robe="TEALBLUE", finial="GOLD", beard="circle", brow="soft", right="books", left="scroll", history="KEMUNGKINAN OUT_OF_PERIOD untuk 1790 (perlu verifikasi)")

# ================= censorate and judicial
add("CHR-6E231F9F", "Jin Shisong", "金士松", "Jin Shisong", "GOV", "Kepala Censorate (Han)", CEN, [22], hair="GREYHAIR", beard="goatee_l", elder=1, right="scroll", conflict="Folder menyebut 金士松, nama berkas 舒常; nama folder dipakai")
add("CHR-783647B8", "Shuchang", "舒常", "Shuchang", "GOV", "Kepala Censorate (Manchu)", CEN, [23], beard="goatee_s", brow="angry", right="fan", interp="kipas lipat")
add("CHR-40FF4D12", "Kaning'a", "喀宁阿", "Kaning'a", "GOV", "Mantan Menteri Hukum (Manchu)", CEN, [24], hair="WHITEHAIR", elder=1, glasses="square", beard="droop", under="PURPLE", ustripe="PURPLE_LIGHT", right="books")
add("CHR-53BC4096", "Mingliang (Censorate)", "明亮", "Mingliang", "GOV", "Censorate / Menteri Hukum", CEN, [25], beard="mou", brow="angry", right="folio", shoulder="GOLD", interp="folio dan medali lengan", variant_of="CHR-98F45FC6", conflict="Folder Menteri Hukum, judul lembar Censor-in-Chief")

# ================= senior military
MO = dict(style="officer", cap="court", brim="MIDNIGHT", feather=1, robe="MIDNIGHT", finial="AMBER", chest="geo", cuff="SKYF", cuffs="plain", belt="LEATHER", buckle="STEEL", hem="trim", slit=1, under="STRIPEB", neck="STRIPEB", greet="one_knee", act="POINT", zlo=5.4, zund=3.2)
add("CHR-AF91CA02", "Hailancha", "海兰察", "Hailancha", "MIL", "Komandan militer senior", MO, [26], beard="circle", brow="angry", collar="epaulette", right="sabre", waist=[("pouch", -2.5, "LEATHER", "BROWN"), ("dagger", 2.6)])
add("CHR-5B7E4CDE", "Fukang'an", "福康安", "Fukang'an", "MIL", "Komandan militer senior dan Gubernur Jenderal", MO, [27], beard="goatee", brow="angry", chest="beast", shoulder="GOLD", right="command", waist=[("sabre", 4.9), ("tassel", -2.4, "TAN", "WHITE"), ("tassel", 2.4, "TAN", "WHITE")], interp="bendera komando kecil")
add("CHR-11C5A66A", "Ehui", "鄂辉", "Ehui", "MIL", "Komandan militer senior dan Gubernur Jenderal", MO, [28], beard="goatee", brow="thick", collar="scallop", right="mace", waist=[("sword" if 0 else "sabre", 4.9), ("tassel", -2.4, "RED"), ("tassel", 2.4, "RED")], cape=1, interp="gada komando")

# ================= governors-general
add("CHR-0CFA7660", "Wulana", "伍拉纳", "Wulana", "GOV", "Gubernur Jenderal", GG, [29], beard="goatee_s", brow="angry", cheek=1, right="tube", interp="tabung surat")
add("CHR-BD16C907", "Baoning", "保宁", "Baoning", "GOV", "Gubernur Jenderal", GG, [30], hair="WHITEHAIR", elder=1, beard="droop", right="scroll")
add("CHR-7EF7C89B", "Lebao", "勒保", "Lebao", "GOV", "Gubernur Jenderal", GG, [31], beard="square", brow="thick", right="command", interp="bendera perintah")
add("CHR-D82303D7", "Sun Shiyi", "孙士毅", "Sun Shiyi", "GOV", "Gubernur Jenderal", GG, [32], beard="mou", brow="angry", right="map", interp="peta")
add("CHR-9F73EB9B", "Fugang", "富纲", "Fugang", "GOV", "Gubernur Jenderal", GG, [33], glasses="round", bcol="GREYHAIR", beard="goatee_l", right="folio", interp="folio")
add("CHR-D762BF32", "Liang Kentang", "梁肯堂", "Liang Kentang", "GOV", "Gubernur Jenderal; juga lembar Henan", GG, [34, 47], beard="goatee_l", bcol="DARKGREY", brow="angry", right="sealbox", interp="kotak segel")
add("CHR-DB82E96B", "Bi Yuan", "毕沅", "Bi Yuan", "GOV", "Gubernur Jenderal", GG, [35], hair="WHITEHAIR", elder=1, beard="droop", brow="soft", right="brush", left="books", interp="kuas dan buku")
add("CHR-5B7E4CDE-V2", "Fukang'an (Gubernur Jenderal)", "福康安", "Fukang'an", "GOV", "Gubernur Jenderal", GG, [36], beard="mou", brow="angry", cheek=1, variant_of="CHR-5B7E4CDE", right="command", waist=[("pouch", 2.6), ("sabre", 4.9)], interp="pedang pinggang")
add("CHR-11C5A66A-V2", "Ehui (Gubernur Jenderal)", "鄂辉", "Ehui", "GOV", "Gubernur Jenderal", GG, [37], beard="goatee", brow="thick", variant_of="CHR-11C5A66A", right="scroll", waist=[("pouch", 2.6), ("fancase", -2.6)], interp="kotak kipas")

# ================= provincial governors
g = lambda *a, **k: add(a[0], a[1], a[2], a[3], "GOV", "Gubernur provinsi "+a[4], PG, a[5], **k)
g("CHR-150944A0", "He Yucheng", "何裕城", "He Yucheng", "Anhui; juga slot Jiangxi", [38, 55], beard="mou", brow="angry", right="scroll", conflict="Pada slot Jiangxi, nama folder dan nama berkas 何裕城/姚棻 tertukar (CHR-F0A322CE)")
g("CHR-A8E83BEA", "Kang Jitian", "康基田", "Kang Jitian", "Anhui", [39], beard="circle", blong=1, bcol="GREYHAIR", elder=1, cheek=1, right="ruler", undercuff="TRIMTEAL", interp="tongkat ukur air")
g("CHR-46CC0430", "Zhu Gui", "朱珪", "Zhu Gui", "Anhui", [40], hair="WHITEHAIR", elder=1, glasses="square", beard="droop", right="books")
g("CHR-8CC0EF81", "Xu Sizeng", "徐嗣曾", "Xu Sizeng", "Fujian", [41], hair="WHITEHAIR", elder=1, glasses="square", beard="goatee_l", cuff="TRIMTEAL", right="scroll", waist=[("jade", 2.6)], dup=40)
g("CHR-279F0E18", "Pu Lin", "浦霖", "Pu Lin", "Fujian; juga lembar Hunan", [42, 52], beard="goatee", brow="angry", right="sealbox", waist=[("pouch", 2.6), ("jade", -2.6)], interp="kotak segel dan giok")
g("CHR-BF5036C7", "Guo Shixun", "郭世勋", "Guo Shixun", "Guangdong", [43], hair="GREYHAIR", elder=1, glasses="round", beard="droop", cuff="TRIMTEAL", wavec=("TEALW_LIGHT", "TEALW", "TEALW_DARK"), right="openfan", interp="kipas")
g("CHR-4DDC13D7", "Sun Yongqing", "孙永清", "Sun Yongqing", "Guangxi", [44], beard="mou", brow="flat", scar=1, right="tube", interp="tabung surat; bekas luka alis terlihat samar di lembar")
g("CHR-5A323708", "Chen Yongfu", "陈用敷", "Chen Yongfu", "Guangxi", [45], beard="thin", brow="angry", cuff="TRIMTEAL", waist=[("tassel", 2.6, "JADE")], wavec=("TEALW_LIGHT", "TEALW", "TEALW_DARK"), right="map", interp="peta")
g("CHR-4CDDC0A5", "Elechun", "额勒春", "Elechun", "Guizhou", [46], beard="goatee", brow="flat", cuff="PURPLE", right="baton", waist=[("tassel", 2.6, "VIOLET")], dup=42, interp="tongkat dan manset ungu")
g("CHR-67C17EFF", "Muhelin", "穆和蔺", "Muhelin", "Henan", [48], hair="WHITEHAIR", elder=1, beard="droop", right="folio", waist=[("gourd", 2.6)], interp="labu dan folio")
g("CHR-9B5C6663", "Huiling", "惠龄", "Huiling", "Hubei; juga lembar Shandong", [49, 57], hair="WHITEHAIR", elder=1, glasses="round", beard="droop", right="brush", left="censusbook", interp="kuas dan buku terbuka", conflict="Lembar Shandong menampilkan wajah muda berkumis; wajah Hubei dipakai")
g("CHR-385CB5F0", "Funing", "福宁", "Funing", "Hubei", [50], beard="fu", brow="thick", right="scroll", waist=[("fancase", 2.6)], interp="kotak kipas")
g("CHR-261E2720", "Feng Guangxiong", "冯光熊", "Feng Guangxiong", "Hunan", [51], beard="goatee_l", brow="angry", cuff="TRIMTEAL", right="abacus", interp="sempoa")
g("CHR-F4DD3C86", "Fusong", "福崧", "Fusong", "Jiangsu; juga slot Zhejiang", [53, 64], beard="goatee_s", brow="soft", right="fan", conflict="Slot Zhejiang (CHR-5C2FCE52) memakai gambar yang identik dengan 郭世勋; wajah Jiangsu dipakai")
g("CHR-422762F5", "Yao Fen", "姚棻", "Yao Fen", "Jiangxi", [54], beard="square", brow="flat", cuff="GREYBLUE", right="books", dup=53, conflict="Nama folder dan nama berkas tertukar", interp="jenggot persegi dan manset kelabu membedakan dari 福崧")
g("CHR-F11A44CC", "Qin Cheng'en", "秦承恩", "Qin Cheng'en", "Shaanxi", [56], beard="mou", brow="thick", right="spillbox" if 0 else "sealbox", cuff="MAROON", waist=[("jade", 2.6), ("fancase", -2.6)], dup=44, interp="manset merah tua")
g("CHR-D7DFAB16", "Changlin", "长麟", "Changlin", "Shandong", [58], beard="thin", brow="soft", right="folio", left=None, waist=[("dagger", 2.6), ("pouch", -2.6)], dup=44, interp="pisau pinggang")
g("CHR-26CCA78A", "Shulin", "书麟", "Shulin", "Shanxi", [59], hair="WHITEHAIR", elder=1, beard="goatee_l", glasses="round", right="tube", waist=[("tassel", 2.6, "SAPPHIRE")], dup=40, interp="tabung surat")
g("CHR-4AAAECDF", "Haining", "海宁", "Haining", "Shanxi; juga lembar Zhejiang", [60, 62], hair="GREYHAIR", elder=1, glasses="square", beard="goatee", right="map", cuff="GREYBLUE", dup=40, interp="peta")
g("CHR-4A1E16A2", "Tan Shangzhong", "谭尚忠", "Tan Shangzhong", "Yunnan", [61], hair="WHITEHAIR", elder=1, beard="full", right="crook", dup=48, interp="tongkat jalan dan jenggot penuh")
g("CHR-FD37A392", "Langgan", "琅玕", "Langgan", "Zhejiang", [63], beard="fu", brow="angry", cuff="TRIMTEAL", right="openfan", waist=[("jade", 2.6, "JADE", "GREEN")], dup=51, interp="kipas")

# ================= palace administration (generic)
EU = dict(style="servant", cap="summer", robe="INDIGO", lapel="center", belt="BLACK", cuff="NAVY", cuffs="plain", neck="WHITE", act="PRESENT", wide=1)
p = lambda i, n, zh, py, role, base, m, **k: add(f"GEN-PAL-{i:02d}", n, zh, py, "PAL", role, base, miss=m, **k)
p(1, "Kepala Kasim", "总管太监", "Zongguan Taijian", "Kepala kasim", OFF, "MISS-002, MISS-029", robe="PURPLENAVY", hem="scroll", chest="bird", bframe="SILVER", cuff="PURPLE", collar="stepped", collarc=("PURPLE", "GOLD"), under="PURPLE", belt="PURPLE", buckle="GOLD", beads=None, finial="CLEAR", feather=None, elder=1, hair="GREYHAIR", right="whisk", waist=[("keys", 2.4)])
p(2, "Kasim Senior", "首领太监", "Shouling Taijian", "Kasim senior", EU, "MISS-002, MISS-029", robe="TEALBLUE", hem="band", hemc="NAVY", trim="SILVER", finial="BRASS", vest="NAVY", vestc="SILVER", right="whisk", left="keys", brow="soft", belt=None)
p(3, "Menteri Rumah Tangga Istana", "总管内务府大臣", "Zongguan Neiwufu Dachen", "Kepala administrasi istana", MIN, "MISS-003, MISS-030", robe="GREEN", finial="CORAL", cuff="GREEN", cuffp="GOLD", collarc=("GREEN", "GOLD"), belt="GOLD_CLOTH", buckle="JADE", beard="square", hair="DARKGREY", elder=1, right="keys", left="folio", feather=1)
p(4, "Pelayan Istana", "太监", "Taijian", "Kasim pelayan pembawa nampan", EU, "MISS-001, MISS-004, MISS-031", robe="SLATE", belt="NAVY", right=("tray", "CRIMSON", "tea"), finial=None, cuff=None, neck="WHITE", freckle=1)
p(5, "Dayang Istana", "宫女", "Gongnü", "Dayang pelayan", dict(style="servant", female=1, cap="bun", bunstyle="maid", queue=0, robe="TRIMGREEN", lapel="pipa", edge="PINK", edge2="WHITE", cuff="PINK", cuffs="plain", neck="SKIN", trim="PINK", hem="band", hemc="PINK", flower="PINK", boot="PINK", trouser="PALEPINK", undercuff="WHITE", act="PRESENT"), "MISS-001, MISS-004, MISS-031", right="lantern", braid=0, zlo=4.2)
D7 = dict(style="servant", cap="court", brim="BLACK", finial="CLEAR", robe="NAVY", lapel="center", chest="crane", bframe="SILVER", chest1=0, trim="SILVER", cuff="BLACK", cuffs="plain", belt="BLACK", under=None, act="WORK", wide=1, neck="WHITE")
M5 = "MISS-005, MISS-032"
p(6, "Petugas Departemen Perbendaharaan", "广储司", "Guangchu Si", "Staf gudang dan perbendaharaan", D7, M5, robe="MAROON", right="sealbox", left="keys", beard="mou", waist=[("keys", -2.4)])
p(7, "Petugas Departemen Pengawal dan Perburuan", "都虞司", "Duyu Si", "Staf personalia dan perburuan", D7, M5, robe="OLIVEC", chest=None, cap="fur", left="bow", back=[("quiver",)], beard="goatee", brow="angry", length="jacket", trouser="BROWN", act="DRAW", greet="one_knee", wide=0)
p(8, "Petugas Departemen Upacara", "掌仪司", "Zhangyi Si", "Staf upacara", D7, M5, robe="CRIMSON", hem="scroll", trim="GOLD", bframe="GOLD", right="bell", left="censer", collar="stepped", collarc=("CRIMSON", "GOLD"), act="PRESENT", elder=1, hair="GREYHAIR", beard="goatee_s")
p(9, "Petugas Departemen Akuntansi", "会计司", "Kuaiji Si", "Juru hitung tanah dan pendapatan", D7, M5, robe="INDIGO", chest=None, cap="skull", capjade=1, vest="BLACK", vestc="SILVER", belt=None, right="abacus", left="censusbook", glasses="round", beard="thin")
p(10, "Petugas Departemen Konstruksi", "营造司", "Yingzao Si", "Pengawas bangunan istana", D7, M5, robe="TAN", chest=None, cap="summer", finial=None, length="jacket", trouser="INDIGO", right="ruler", left="map", waist=[("tools", -2.2)], beard="square", brow="thick", wide=0, cuff="BROWN")
p(11, "Petugas Departemen Peradilan", "慎刑司", "Shenxing Si", "Penegak disiplin istana", D7, M5, robe="BLACK", chest="beast", hem="band", hemc="CRIMSON", trim="CRIMSON", belt="CRIMSON", right="baton", waist=[("rope", 2.4)], beard="full", brow="angry", act="GUARD", cuff="CRIMSON")
p(12, "Petugas Departemen Peternakan", "庆丰司", "Qingfeng Si", "Pengurus ternak istana", D7, M5, robe="BROWN", chest=None, cap="straw", finial=None, length="jacket", trouser="TAN", wrap="CREAM", right="crook", left="hay", beard="stubble", skin="SKIN2", wide=0, cuff=None, roll=1, apron=None)

# ================= rites ministry and provincial civil staff (generic)
q = lambda i, *a, **k: add(f"GEN-GOV-{i:02d}", *a[:3], "GOV", a[3], a[4], miss=a[5], **k)
q(1, "Menteri Ritus", "礼部尚书", "Libu Shangshu", "Menteri Ritus (tokoh generik)", MIN, "MISS-006, MISS-033", robe="PLUM", finial="CORAL", collarc=("PLUM", "GOLD"), cuff="PLUM", beard="goatee_l", hair="GREYHAIR", elder=1, brow="soft", right="censer", left="tablet")
q(2, "Staf Kementerian Ritus", "礼部司官", "Libu Siguan", "Petugas upacara", D7, "MISS-006, MISS-033", robe="PLUM", chest="bird", hem="trim", trim="GOLD", finial="BRASS", right="bell", left="scroll", act="PRESENT", beard="thin", belt="GOLD_CLOTH")
CV = dict(style="civil", cap="skull", robe="SLATE", lapel="cross", edge="NAVY", neck="WHITE", belt=None, cuff=None, act="WORK", trouser="INDIGO", boot="BLACK")
q(3, "Juru Tulis Provinsi", "书吏", "Shuli", "Juru tulis kantor provinsi", CV, "MISS-052", robe="GREYBLUE", vest="NAVY", vestc="GREYBLUE", right="brush", left="censusbook", beard="thin", glasses="square")
q(4, "Pembawa Dokumen Provinsi", "差役", "Chaiyi", "Pembawa dokumen kantor", CV, "MISS-052", cap="summer", robe="NAVY", length="jacket", lapel="center", vest="CRIMSON", vestc="BLACK", belt="BLACK", trouser="NAVY", wrap="WHITE", right="folio", left="tube", act="GREET", waist=[("token", -2.4)], brow="flat")
q(5, "Petugas Loket", "典吏", "Dianli", "Petugas loket pemerintahan; memenuhi peran administrator roster induk", CV, "MISS-052; docs/10 administrator", robe="OLIVEC", edge="BLACK", capcol="NAVY", knob="JADE", right="sealbox", left="folio", beard="goatee", elder=1, hair="DARKGREY", belt="BLACK", waist=[("keys", 2.4)], act="PRESENT")

# ================= military (generic)
m = lambda i, n, zh, py, role, base, ms, **k: add(f"GEN-MIL-{i:02d}", n, zh, py, "MIL", role, base, miss=ms, **k)
AR = dict(style="armor", armor=1, cap="helmet", belt="LEATHER", buckle="GOLD", slit=0, hem="trim", length="long", zlo=4.4, cuff="LEATHER", cuffs="plain", greet="one_knee", act="GUARD", trouser="BLACK", brow="angry", wide=0)
SO = dict(style="soldier", cap="turban", length="jacket", lapel="none", belt="LEATHER", neck="WHITE", trouser="INDIGO", wrap="WHITE", greet="one_knee", act="GUARD", brow="flat", wide=0, chest1=0)
m(1, "Komandan Delapan Panji", "八旗都统", "Baqi Dutong", "Komandan panji", AR, "MISS-008, MISS-034", robe="YELLOW", trim="CRIMSON", helm="BRASS", plume="BLACK", chest="beast", right="mace", waist=[("sabre", 4.9)], beard="goatee", collar="scallop")
m(2, "Wakil Komandan Panji", "八旗副都统", "Baqi Fu Dutong", "Wakil komandan panji", AR, "MISS-008, MISS-034", robe="WHITE", trim="CRIMSON", plume="RED", chest="lion", right=("banner", "WHITE", "CRIMSON"), waist=[("sabre", 4.9)], beard="mou")
m(3, "Pengawal Kaisar", "御前侍卫", "Yuqian Shiwei", "Pengawal pribadi kaisar; memenuhi bodyguard roster induk", MO, "MISS-009, MISS-035; docs/10 bodyguard", robe="YELLOW", brim="BLACK", finial="CORAL", chest=None, vest=None, lapel="center", edge="BLACK", under="NAVY", cuff="BLACK", belt="BLACK", buckle="GOLD", hem="band", hemc="BLACK", right="sabre", waist=[("dagger", 2.6)], act="STRIKE", beard="thin", feather="plain", zlo=4.6)
m(4, "Komandan Lapangan", "将领", "Jiangling", "Komandan lapangan; memenuhi commander roster induk", AR, "MISS-010, MISS-036; docs/10 commander", robe="NAVY", trim="GOLD", chest="lion", right="command", waist=[("sabre", 4.9)], collar="cape", capec="CRIMSON", beard="full", brow="thick", act="POINT")
m(5, "Kapten", "千总", "Qianzong", "Kapten; memenuhi captain roster induk", MO, "MISS-010, MISS-036; docs/10 captain", robe="GREEN", cap="summer", finial="BRASS", feather="plain", chest="beast", cuff="LEATHER", collar=None, under=None, length="jacket", trouser="BLACK", right="sabre", waist=[("token", -2.4)], beard="mou", brow="thick", zlo=8.6)
m(6, "Pembawa Perintah", "传令兵", "Chuanling Bing", "Pembawa perintah lapangan", SO, "MISS-036", robe="ORANGE", vest="NAVY", vestc="YELLOW", right="flag", left="horn", back=[("flags", "YELLOW")], beard="none", act="POINT", capcol="CRIMSON")
m(7, "Pengatur Formasi", "教习", "Jiaoxi", "Pengatur formasi dan pelatih", SO, "MISS-036", cap="summer", robe="PURPLENAVY", lapel="center", edge="GOLD_CLOTH", right="mallet", left="gong", waist=[("token", -2.4)], beard="square", elder=1, hair="GREYHAIR", act="STRIKE", finial="CLEAR")
m(8, "Prajurit Garda Depan", "前锋兵", "Qianfeng Bing", "Garda depan", AR, "MISS-013, MISS-037", robe="CRIMSON", trim="YELLOW", right="halberd", left="shield", helm="IRON", plume="WHITE", length="long", beard="stubble", zlo=6.2, wrap="BLACK")
m(9, "Pemanah", "弓箭手", "Gongjian Shou", "Pemanah; memenuhi archer roster induk", SO, "MISS-014, MISS-038; docs/10 archer", cap="summer", robe="TEALBLUE", lapel="center", edge="WHITE", cuff="LEATHER", cuffs="plain", left="bow", back=[("quiver",)], act="DRAW", beard="none")
m(10, "Garda Elite Istana", "护军兵", "Hujun Bing", "Garda elite istana", AR, "MISS-015, MISS-039; docs/10 elite palace guard", robe="NAVY", trim="SILVER", right="axe", waist=[("sabre", 4.9)], helm="STEEL", plume="SAPPHIRE", beard="none", brow="thick", chest="geo")
m(11, "Prajurit Panji", "旗兵", "Qi Bing", "Pembawa panji", SO, "MISS-016, MISS-040", robe="YELLOW", trim="CRIMSON", hem="trim", lapel="center", edge="CRIMSON", cap="summer", trouser="NAVY", right=("banner", "YELLOW", "CRIMSON"), beard="mou", wrap="BLACK")
m(12, "Prajurit Senapan Sundut", "火枪兵", "Huoqiang Bing", "Penembak senapan sundut", SO, "MISS-017, MISS-041", robe="INDIGO", vest="CRIMSON", vestm=("勇",), right="matchlock", waist=[("powder", 2.4), ("cartridge", -1.9)], act="AIM", beard="stubble")
m(13, "Prajurit Meriam Panji", "炮兵", "Pao Bing", "Awak meriam panji", SO, "MISS-018, MISS-042", robe="BLACK", vest="ORANGE", vestc="BLACK", right="ramrod", left="ball", waist=[("powder", 2.4)], capcol="CRIMSON", skin="SKIN2", beard="full", act="WORK")
m(14, "Penunggang Kavaleri", "骑兵", "Qi Bing (kavaleri)", "Penunggang kavaleri; memenuhi cavalry rider roster induk", MO, "MISS-019, MISS-043; docs/10 cavalry rider", robe="CRIMSON", cap="fur", brim="DARKGREY", finial=None, feather=None, chest=None, lapel="center", edge="GOLD_CLOTH", vest="LEATHER", vestc="BRASS", belt="BLACK", right=("pennon", "YELLOW", "CRIMSON"), left="whip", back=[("quiver",)], under=None, length="jacket", trouser="TAN", boot="LEATHER", act="RIDE", beard="mou", zlo=8.4, cuff="FUR", hem=None)
m(15, "Prajurit Penjaga Tembok", "守城兵", "Shoucheng Bing", "Penjaga tembok kota", SO, "MISS-021, MISS-044", robe="SLATE", vest="GREEN", vestm=("兵",), right="spear", back=[("shield",)], beard="goatee", capcol="BLACK")
m(16, "Prajurit Penjaga Gerbang", "守门兵", "Shoumen Bing", "Penjaga gerbang; memenuhi gate guard roster induk", SO, "MISS-022, MISS-045; docs/10 gate guard", cap="summer", robe="CRIMSON", length="long", zlo=4.0, lapel="center", edge="BLACK", right="halberd", waist=[("keys", 2.4)], wrap=None, trouser="BLACK", beard="square", brow="thick", girth=.5)
m(17, "Prajurit Patroli", "巡逻兵", "Xunluo Bing", "Patroli malam; memenuhi patrol guard roster induk", SO, "MISS-023, MISS-046; docs/10 patrol guard", robe="NAVY", vest="TRIMTEAL", vestc="WHITE", right="lantern", left="mallet", waist=[("sabre", 4.9)], beard="thin", act="POINT", capcol="TRIMTEAL")
m(18, "Prajurit Infanteri", "步兵", "Bu Bing", "Infanteri", SO, "MISS-024, MISS-047; MISS-011, MISS-012", robe="GREEN", vest="BROWN", vestm=("兵",), right="spear", left="shield", beard="none", cap="turban", capcol="GREEN", freckle=1)
m(19, "Prajurit Angkatan Air", "水师兵", "Shuishi Bing", "Prajurit angkatan air", SO, "MISS-025, MISS-048", robe="SKYBLUE", vest="WHITE", vestc="SAPPHIRE", cap="straw", trouser="WHITE", wrap=None, boot="STRAW", roll=1, right="oar", waist=[("rope", 2.4), ("dagger", -2.4)], skin="SKIN2", beard="stubble", act="WORK")
m(20, "Prajurit Pos Jaga", "汛兵", "Xun Bing", "Prajurit pos jaga daerah", SO, "MISS-026, MISS-049", robe="OLIVEC", vest="YELLOW", vestc="GREEN", vestm=("汛",), right="sign", left="gong", beard="goatee_s", capcol="OLIVEC", act="POINT")
m(21, "Prajurit Meriam Provinsi", "炮兵（省）", "Pao Bing (Sheng)", "Awak meriam provinsi", SO, "MISS-027, MISS-050; MISS-020", robe="GREYBLUE", vest="GREYBLUE", vestc="CRIMSON", vestm=("兵",), cap="cloth", capcol="CRIMSON", right="linstock", left="bucket", waist=[("powder", -2.4)], beard="mou", roll=1, act="WORK")
m(22, "Prajurit Berkuda Provinsi", "马兵", "Ma Bing", "Prajurit berkuda provinsi", SO, "MISS-028, MISS-051; MISS-020", robe="BROWN", vest="GREEN", vestc="CRIMSON", cap="fur", finial=None, boot="LEATHER", wrap=None, trouser="TAN", right="sabre", left="whip", back=[("saddle",)], beard="goatee", act="RIDE")
m(23, "Penjaga Gudang Bawah Tanah", "地库守卫", "Diku Shouwei", "Penjaga gudang bawah tanah kekaisaran", AR, "docs/10 underground vault guardian", robe="BLACK", trim="JADE", helm="IRON", plume="JADE", chest="geo", right="axe", left="lantern", waist=[("keys", 2.4)], beard="full", brow="thick", girth=.6, belt="JADE")

# ================= other NPCs (generic)
o = lambda i, n, zh, py, role, ms, **k: add(f"GEN-OTH-{i:02d}", n, zh, py, "OTH", role, CV, miss=ms, **k)
PEA = dict(length="jacket", belt="TAN", wrap="CREAM", trouser="BROWN", boot="TAN", roll=1)
o(1, "Warga Pria", "居民（男）", "Jumin (Nan)", "Warga kota", "docs/10 resident", robe="TAN", edge="BROWN", length="jacket", right="umbrella", left="parcel", beard="mou", act="GREET", capcol="BROWN", belt="BROWN")
o(2, "Warga Wanita", "居民（女）", "Jumin (Nü)", "Warga kota", "docs/10 resident", female=1, queue=0, cap="bun", flower="YELLOW", robe="PEACH", lapel="pipa", edge="TRIMRED", edge2="CREAM", cuff="TRIMRED", cuffs="plain", length="long", zlo=7.0, trouser="TRIMRED", boot="TRIMRED", right="basket", act="GREET", neck="SKIN", pattern=("flower", "CREAM"), hem="band", hemc="TRIMRED")
o(3, "Petani", "农民", "Nongmin", "Petani", "docs/10 farmer", **PEA, cap="straw", robe="OLIVEC", edge="BROWN", right="hoe", back=[("basket",)], skin="SKIN3", beard="stubble", elder=1)
o(4, "Juru Masak", "厨师", "Chushi", "Juru masak", "docs/10 cook", cap="cloth", robe="CREAM", edge="CORAL", length="jacket", trouser="SLATE", apron="CORAL", bib=1, roll=1, belt="CORAL", right="ladle", left="cleaver", girth=.8, beard="thin", waist=[("towel", 3.4)])
o(5, "Pedagang", "商人", "Shangren", "Pedagang kain", "docs/10 merchant", robe="AMBER", lapel="center", edge="CRIMSON", vest="CRIMSON", vestc="GOLD_CLOTH", pattern=("coin", "TRIMGOLD"), capjade=1, right="scale", left="cloth", beard="goatee_s", girth=.7, act="PRESENT", waist=[("pouch", 2.4)])
o(6, "Perajin", "工匠", "Gongjiang", "Tukang kayu", "docs/10 craftsperson", length="jacket", belt="LEATHER", trouser="INDIGO", roll=1, cap="scarf", capcol="RUST", robe="RUST", edge="CREAM", apron="LEATHER", bib=1, right="hammer", left="plane", waist=[("tools", -2.8)], beard="square", brow="thick", skin="SKIN2")
o(7, "Tabib", "郎中", "Langzhong", "Tabib", "docs/10 physician/healer", robe="GREEN", edge="CREAM", capcol="GREEN", knob="CREAM", hair="WHITEHAIR", beard="droop", elder=1, right="medbox", waist=[("gourd", -2.4)], belt="CREAM", sash=1, act="GREET")
o(8, "Cendekiawan", "书生", "Shusheng", "Cendekiawan", "docs/10 scholar", cap="scholar", robe="PALETEAL", edge="INDIGO", belt="INDIGO", sash=1, wide=1, cuff="INDIGO", cuffs="plain", right="fan", left="books", brow="soft", beard="none", act="PRESENT")
o(9, "Kurir Pos", "驿卒", "Yizu", "Kurir pos", "docs/10 courier; MISS-054", length="jacket", robe="NAVY", vest="ORANGE", vestm=("驿", "FOAM", "NAVY"), belt="BLACK", trouser="ORANGE", wrap="BLACK", cap="summer", right="tube", back=[("mail",)], waist=[("token", -2.4)], beard="none", freckle=1, act="POINT", greet="one_knee")
o(10, "Kurator Museum", "典藏官", "Diancang Guan", "Kurator Aula Sejarah", "docs/10 museum curator", robe="BLACK", lapel="center", edge="JADE", button="JADE", pattern=("coin", "DARKGREY"), cuff="JADE", cuffs="plain", capcol="BLACK", knob="JADE", glasses="round", hair="GREYHAIR", beard="goatee", elder=1, right="vase", left="duster", act="PRESENT", wide=1)
o(11, "Pengurus Kandang", "马夫", "Mafu", "Pengurus kandang kuda", "docs/10 stable worker", length="jacket", belt="LEATHER", trouser="SLATE", boot="LEATHER", roll=1, cap="scarf", capcol="SLATE", robe="BROWN", vest="FUR", vestc="TAN", edge="TAN", right="horsebrush", left="hay", beard="stubble", skin="SKIN2")
o(12, "Pekerja Servis", "杂役", "Zayi", "Pekerja kebersihan dan air", "MISS-054", **{**PEA, "trouser": "SLATE"}, cap="bare", robe="GREYBLUE", edge="SLATE", pattern=("patch", "TAN"), right="broom", left="bucket", beard="none", waist=[("towel", -2.6)])
o(13, "Penjaga Fasilitas", "看守", "Kanshou", "Penjaga lampu dan fasilitas", "MISS-054", robe="PURPLENAVY", length="jacket", trouser="BLACK", edge="AMBER", cap="cloth", capcol="PURPLENAVY", right="oillamp", left="keys", belt="AMBER", beard="full", hair="GREYHAIR", elder=1, back=[("pack", "BROWN")])

BY = {r["id"]: r for r in R}
FIELDS = ("robe", "sleeve", "cap", "capcol", "finial", "feather", "collar", "chest", "cuff", "under", "hair", "bcol", "beard", "blong", "glasses", "brow", "elder", "scar", "cheek", "right", "left", "waist", "back", "vest", "vestm", "belt", "trim", "length", "girth", "crown", "sidef", "motif", "apron", "plume", "helm", "pattern", "skin", "edge", "shoulder", "undercuff", "freckle", "beads")
def distinct():
    """Pairs of characters whose designs differ in fewer than three visible fields."""
    b = [r for r in R if not r.get("prebuilt")]; bad = []
    for i, x in enumerate(b):
        for y in b[:i]:
            d = [f for f in FIELDS if x.get(f) != y.get(f)]
            if len(d) < 3: bad.append((y["id"], x["id"], d))
    return bad
if __name__ == "__main__":
    import collections
    print(len(R), collections.Counter(r["cat"] for r in R), collections.Counter(r["kind"] for r in R), "variants", sum("variant_of" in r for r in R)); print("too similar:", distinct())
