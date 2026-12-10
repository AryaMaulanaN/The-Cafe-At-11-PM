# ==============================================================================
# THE CAFE AT 11:11 — SCRIPT UTAMA
# ==============================================================================

init python:
    # Channel ambience terpisah agar suara hujan / dengung lampu berjalan paralel dengan BGM
    renpy.music.register_channel("ambience", mixer="sfx", loop=True)

# Indikator klik lanjut (panah emas di pojok kanan bawah textbox)
transform ctc_bob:
    xpos 1742
    ypos 992
    block:
        ease 0.55 yoffset 6 alpha 1.0
        ease 0.55 yoffset 0 alpha 0.45
        repeat

image ctc_arrow = At("gui/custom/ctc_triangle.png", ctc_bob)

# Deklarasi Karakter
define n = Character("Nara", color="#e0be8a", image="nara", ctc="ctc_arrow", ctc_position="fixed")
define a = Character("Arsen", color="#b7d7dc", image="arsen", ctc="ctc_arrow", ctc_position="fixed")
define d = Character("Dimas (Suara)", color="#ebd292", what_italic=True, ctc="ctc_arrow", ctc_position="fixed")
define narrator = Character(None, what_color="#f4ede2", ctc="ctc_arrow", ctc_position="fixed")

# ------------------------------------------------------------------------------
# DEKLARASI BACKGROUND (Disesuaikan ke rasio 1920x1080 agar proporsional)
# ------------------------------------------------------------------------------
image bg cafe_exterior_malam = Transform("images/bg/cafe_exterior_malam.jpg", xysize=(1920, 1080), fit="cover")
image bg cafe_exterior_pagi = Transform("images/bg/cafe_exterior_pagi.jpg", xysize=(1920, 1080), fit="cover")
image bg cafe_counter_malam = Transform("images/bg/cafe_counter_malam.jpg", xysize=(1920, 1080), fit="cover")
image bg cafe_counter_pagi = Transform("images/bg/cafe_counter_pagi.jpg", xysize=(1920, 1080), fit="cover")
image bg cafe_malam = Transform("images/bg/cafe_malam.jpg", xysize=(1920, 1080), fit="cover")
image bg cafe_kursi_arsen = Transform("images/bg/cafe_kursi_arsen.jpg", xysize=(1920, 1080), fit="cover")
image bg cafe_malam_redup = Transform("images/bg/cafe_malam_redup.jpg", xysize=(1920, 1080), fit="cover")
image bg taman_kota_1111 = Transform("images/bg/taman_kota_1111.jpg", xysize=(1920, 1080), fit="cover")
image bg cafe_pagi = Transform("images/bg/cafe_pagi.jpg", xysize=(1920, 1080), fit="cover")
image bg cafe_hujan = Transform("images/bg/cafe_hujan.jpg", xysize=(1920, 1080), fit="cover")

# Penyesuaian tone gelap biru pucat untuk adegan listrik padam & bayangan jendela
image bg cafe_listrik_padam = Transform(
    "images/bg/cafe_listrik_padam.jpg",
    xysize=(1920, 1080),
    fit="cover",
    matrixcolor=BrightnessMatrix(-0.48) * TintMatrix("#42628c")
)
image bg cafe_jendela_bayangan = Transform(
    "images/bg/cafe_malam_redup.jpg",
    xysize=(1920, 1080),
    fit="cover",
    matrixcolor=BrightnessMatrix(-0.46) * TintMatrix("#3d5c84")
)

# ------------------------------------------------------------------------------
# DEKLARASI CG & ITEM BUKTI (Dibingkai panel kaca gelap agar kontras & elegan)
# ------------------------------------------------------------------------------
image cg konfrontasi_1111 = Transform("images/cg/cg konfrontasi_1111 .jpg", xysize=(1920, 1080), fit="cover")

image item kopi_americano = Fixed(
    Frame("gui/custom/panel_glass.png", 24, 24),
    Transform("images/cg/item kopi_americano.png", xysize=(540, 400), fit="contain", align=(0.5, 0.5)),
    xysize=(620, 450)
)
image item es_cokelat_boba = Fixed(
    Frame("gui/custom/panel_glass.png", 24, 24),
    Transform("images/cg/item es_cokelat_boba.png", xysize=(540, 400), fit="contain", align=(0.5, 0.5)),
    xysize=(620, 450)
)
image item potongan_kertas = Fixed(
    Frame("gui/custom/panel_glass.png", 24, 24),
    Transform("images/cg/item potongan_kertas.png", xysize=(540, 400), fit="contain", align=(0.5, 0.5)),
    xysize=(620, 450)
)
image item arsip_lama = Fixed(
    Frame("gui/custom/panel_glass.png", 24, 24),
    Transform("images/cg/item arsip_lama.png", xysize=(540, 400), fit="contain", align=(0.5, 0.5)),
    xysize=(620, 450)
)

# ------------------------------------------------------------------------------
# DEKLARASI SPRITE KARAKTER (Nara & Arsen — PNG hasil render dari SVG)
# ------------------------------------------------------------------------------
# Nara
image nara biasa = "images/character/rendered/Nara-biasa.png"
image nara diam = "images/character/rendered/Nara-diam.png"
image nara marah = "images/character/rendered/Nara-marah.png"
image nara ngomong = "images/character/rendered/Nara-ngomong.png"
image nara senang = "images/character/rendered/Nara-senang.png"
image nara senyum = "images/character/rendered/Nara-senyum.png"
image nara serius = "images/character/rendered/Nara-serius.png"

# Alias ekspresi Nara
image nara neutral = "images/character/rendered/Nara-biasa.png"
image nara sad = "images/character/rendered/Nara-diam.png"
image nara angry = "images/character/rendered/Nara-marah.png"
image nara talk = "images/character/rendered/Nara-ngomong.png"
image nara happy = "images/character/rendered/Nara-senang.png"
image nara smile = "images/character/rendered/Nara-senyum.png"
image nara serious = "images/character/rendered/Nara-serius.png"

# Arsen
image arsen biasa = "images/character/rendered/Arsen_biasa.png"
image arsen bimbang = "images/character/rendered/Arsen_bimbang.png"
image arsen kaget = "images/character/rendered/Arsen_kaget.png"
image arsen ngomong = "images/character/rendered/Arsen_ngomong.png"
image arsen sedih = "images/character/rendered/Arsen_sedih.png"
image arsen senang = "images/character/rendered/Arsen_senang.png"
image arsen senyum = "images/character/rendered/Arsen_senyum.png"
image arsen serius = "images/character/rendered/Arsen_serius.png"

# Alias ekspresi Arsen
image arsen neutral = "images/character/rendered/Arsen_biasa.png"
image arsen hesitant = "images/character/rendered/Arsen_bimbang.png"
image arsen surprised = "images/character/rendered/Arsen_kaget.png"
image arsen talk = "images/character/rendered/Arsen_ngomong.png"
image arsen sad = "images/character/rendered/Arsen_sedih.png"
image arsen happy = "images/character/rendered/Arsen_senang.png"
image arsen smile = "images/character/rendered/Arsen_senyum.png"
image arsen serious = "images/character/rendered/Arsen_serius.png"

# ------------------------------------------------------------------------------
# TRANSFORMASI & POSISI SPRITE (Selaras dengan rasio BG 1920x1080 & textbox)
# ------------------------------------------------------------------------------
transform item_popup:
    xalign 0.5
    yalign 0.36
    alpha 0.0
    zoom 0.88
    easein 0.28 alpha 1.0 zoom 1.0

transform flashback_tint:
    matrixcolor TintMatrix("#8da9c4") * BrightnessMatrix(-0.15)

transform posisi_kiri:
    xalign 0.16
    yalign 1.0
    zoom 0.72

transform posisi_kanan:
    xalign 0.84
    yalign 1.0
    zoom 0.72

transform posisi_tengah:
    xalign 0.5
    yalign 1.0
    zoom 0.72

# ------------------------------------------------------------------------------
# VARIABEL CERITA, POIN PER BABAK, & BRANCHING
# ------------------------------------------------------------------------------
default trust_points = 0
default clue_points = 0
default skor_babak_1 = 0
default skor_babak_2 = 0
default skor_babak_3 = 0
default skor_babak_4 = 0

default observasi_minuman = False
default arsip_ditemukan = False
default sikap_konfrontasi = "rasional"
default keputusan_akhir = "terima"
default hasil_ending = ""

# ------------------------------------------------------------------------------
# MULAI PERMAINAN
# ------------------------------------------------------------------------------
label start:
    $ quick_menu = True
    $ trust_points = 0
    $ clue_points = 0
    $ skor_babak_1 = 0
    $ skor_babak_2 = 0
    $ skor_babak_3 = 0
    $ skor_babak_4 = 0
    $ observasi_minuman = False
    $ arsip_ditemukan = False
    $ sikap_konfrontasi = "rasional"
    $ keputusan_akhir = "terima"
    $ hasil_ending = ""
    $ current_chapter = "Babak 1 : Pengamat di Pukul 11:11"

    jump babak_1

# ------------------------------------------------------------------------------
# BABAK 1: PENGENALAN — PENGAMAT DI PUKUL 11:11
# ------------------------------------------------------------------------------
label babak_1:
    $ current_chapter = "Babak 1 : Pengamat di Pukul 11:11"

    scene bg cafe_exterior_malam with fade
    play music "audio/BGM/bgm_shift_malam.mp3" fadein 1.5
    play ambience "audio/BGM/amb_hujan_kaca.mp3" fadein 1.5

    "Hujan deras mengguyur aspal di depan Kafe Eleven. Di jam-jam menjelang tengah malam seperti ini, jalanan kota lengang, menyisakan pantulan lampu jalan di genangan air."
    "Bagi Nara, shift malam adalah cara untuk membiayai kuliahnya—sekaligus tempat di mana ia sering merasa diawasi dari balik kegelapan di luar kaca jendela."

    scene bg cafe_counter_malam with dissolve
    show nara biasa at posisi_tengah with dissolve

    n "Sebelas lewat sepuluh... Lima puluh menit lagi waktunya mengunci pintu."

    pause 1.0

    scene bg cafe_malam with dissolve
    "Pintu kayu kafe terbuka. Seorang pria tinggi berkacamata dengan rambut krem, kemeja putih berkerah, mantel gelap panjang, dan janggut tipis melangkah masuk."
    "Tatapannya di balik lensa kacamata langsung menyapu seluruh sudut ruangan sebelum mengunci ke arah Nara."

    show nara senyum at posisi_kiri with dissolve
    show arsen biasa at posisi_kanan with dissolve

    n "Selamat malam, Kak. Kafe sudah hampir tutup, tapi kami masih melayani pesanan terakhir."

    show arsen ngomong at posisi_kanan
    a "Satu Americano panas tanpa gula. Dan satu es cokelat boba."

    show item kopi_americano at item_popup
    $ unlock_evidence("kopi_americano")
    "Petunjuk diperoleh: Americano Panas Tanpa Gula."
    hide item kopi_americano with dissolve

    show item es_cokelat_boba at item_popup
    $ unlock_evidence("es_cokelat_boba")
    "Petunjuk diperoleh: Es Cokelat Boba."
    hide item es_cokelat_boba with dissolve

    show nara serius at posisi_kiri
    show arsen biasa at posisi_kanan
    "Nara terdiam sepersekian detik sebelum berbalik ke mesin kopi."
    "Sudah malam ketujuh berturut-turut pelanggan bernama Arsen ini datang tepat pukul 11:11 malam dan memesan dua minuman yang sama persis:"
    "Kopi hitam pekat tanpa pemanis kesukaan almarhum Kak Dimas, dan es cokelat boba kesukaan Nara yang tidak pernah ia sentuh sama sekali—hanya dibiarkan mencair di meja sudut sementara matanya mengamati setiap gerak-gerik Nara."

    pause 0.8

    scene bg cafe_kursi_arsen with dissolve
    show nara ngomong at posisi_kiri with dissolve
    show arsen senyum at posisi_kanan with dissolve

    n "Ini pesanannya, Kak. Hati-hati, Americano-nya masih sangat panas."

    show arsen ngomong at posisi_kanan
    a "Terima kasih. Kamu selalu meletakkan gagang cangkirnya miring ke kanan... persis seperti kebiasaan orang yang kidal. Sangat teliti."

    pause 0.6

    show nara diam at posisi_kiri
    "Punggung Nara terasa dingin. Bagaimana pelanggan yang baru datang tujuh kali bisa memperhatikan kebiasaan tangannya sekecil itu?"

    menu:
        "Tetap tenang dan membalas pengamatan Arsen (+Trust, +Clue)":
            $ trust_points += 1
            $ clue_points += 1
            $ skor_babak_1 += 2
            $ observasi_minuman = True
            show nara serius at posisi_kiri
            n "Pekerjaan barista memang menuntut ketelitian, Kak. Sama seperti memperhatikan pelanggan yang selalu mengetuk meja empat kali setiap pukul 11:11."
            show arsen senang at posisi_kanan
            "Arsen tersenyum hangat penuh arti, seolah melihat bayangan seseorang yang sangat ia kenal dalam ketajaman insting Nara."

        "Tanyakan langsung alasan dua minuman itu (+Trust)":
            $ trust_points += 1
            $ skor_babak_1 += 1
            show nara ngomong at posisi_kiri
            n "Maaf bertanya, Kak... apa memang sengaja memesan dua gelas untuk seseorang yang masih ditunggu?"
            show arsen bimbang at posisi_kanan
            a "Anggap saja aku menjaga kursi itu agar tetap hangat. Di jam 11:11, kebiasaan kecil kadang lebih jujur daripada kata-kata."

        "Menyindir dengan nada curiga":
            $ skor_babak_1 += 0
            show nara marah at posisi_kiri
            n "Kenapa Kakak selalu memesan dua minuman padahal tidak pernah ada teman yang datang?"
            show arsen serius at posisi_kanan
            a "Karena di jam 11:11, tidak ada orang yang benar-benar sendirian."

    show nara serius at posisi_kiri
    "Sebelum kembali ke balik meja kasir, Nara melirik ke arah meja sudut. Gelas es cokelat boba itu bahkan belum disentuh sedotannya sama sekali."

    menu:
        "Catat pola waktu & pesanan Arsen di buku saku kasir (+Clue)":
            $ clue_points += 1
            $ skor_babak_1 += 1
            show nara biasa at posisi_kiri
            "Nara menyelipkan catatan kecil berisi jam kedatangan dan dua menu itu di buku saku celemeknya. Jika terjadi sesuatu, ia punya catatan kronologi yang jelas."

        "Biarkan saja dan bersiap membereskan mesin kopi":
            show nara diam at posisi_kiri
            "Nara memilih tidak memikirkannya terlalu jauh dan bergegas kembali membersihkan mesin espresso."

    $ renpy.notify("Babak 1 selesai — Skor Babak: %d | Trust: %d | Clue: %d" % (skor_babak_1, trust_points, clue_points))
    jump babak_2

# ------------------------------------------------------------------------------
# BABAK 2: KONFLIK — POTONGAN KERTAS MISTERIUS
# ------------------------------------------------------------------------------
label babak_2:
    $ current_chapter = "Babak 2 : Potongan Kertas Misterius"

    scene bg cafe_malam_redup with dissolve
    play music "audio/BGM/bgm_curiga.mp3" fadein 1.0

    "Lampu-lampu di sudut ruangan terasa semakin redup, meninggalkan bayangan panjang di dinding bata kafe."

    play sound "audio/BGM/menghantam kaca jendela kafe.mp3"
    show nara diam at posisi_kiri with vpunch
    "Tiba-tiba terdengar suara hantaman keras di kaca jendela luar—entah cabang pohon yang tersapu angin atau seseorang yang melintas terburu-buru. Di saat bersamaan, ponsel di atas meja Arsen bergetar kasar."

    pause 0.8

    hide nara with dissolve
    show arsen serius at posisi_tengah with dissolve
    "Begitu melihat nama di layar, raut wajah Arsen menegang. Ia segera bangkit meninggalkan tas dan map kulit cokelatnya di kursi, lalu melangkah keluar ke teras depan kafe yang diguyur hujan."

    show arsen ngomong at posisi_tengah
    a "Aku sudah di posisi. Jangan bergerak sebelum pukul 12..."

    hide arsen with dissolve

    "Nara segera menghampiri meja sudut dengan alasan mengelap sisa embun gelas. Namun saat kain lapnya menyentuh pinggiran map kulit milik Arsen, selembar potongan kertas robek meluncur jatuh ke lantai."

    show item potongan_kertas at item_popup
    $ unlock_evidence("potongan_kertas")

    show nara serius at posisi_kiri with dissolve
    n "Potongan jadwal apa ini...?"

    "Nara membalik kertas itu. Seketika napasnya tertahan. Di bagian atas tertulis catatan observasi dengan tulisan tangan rapi milik Arsen:"
    "{i}'Subjek: Nara. Shift malam Kafe Eleven. Belum menyadari koneksi 11:11.'{/i}"
    "Namun di bagian bawah potongan kertas itu, terdapat robekan kertas bergaris dengan tulisan tangan yang sangat ia kenali—tulisan tangan almarhum kakaknya, Dimas:"
    "{i}'11:11 — Taman Kota. Kalau aku gagal menghentikannya malam ini, dia pasti akan mengincar Nara berikutnya. Jangan biarkan adikku tahu kebenarannya.' — Dimas.{/i}"

    hide item potongan_kertas with dissolve
    show nara diam at posisi_kiri with vpunch

    n "Tulisan tangan Kak Dimas... dan catatan pengawasan tentang diriku?! Jadi selama tujuh malam ini, Arsen datang jam 11:11 bukan sebagai pelanggan... dia sedang memantauku?!"

    "Keringat dingin membasahi tengkuk Nara. Dua tahun lalu, Kak Dimas ditemukan tewas di dekat Taman Kota tepat setelah pukul 11:11 malam dalam insiden yang dinyatakan polisi sebagai kecelakaan tunggal."
    "Namun catatan ini menyiratkan bahwa Kak Dimas sedang berusaha menghentikan seseorang—dan sekarang orang itu duduk di kafe ini setiap malam!"

    menu:
        "Buka map arsip cokelat di kursi Arsen (+Trust, +Clue)":
            $ trust_points += 1
            $ clue_points += 1
            $ skor_babak_2 += 2
            $ arsip_ditemukan = True
            $ unlock_evidence("arsip_lama")
            show item arsip_lama at item_popup
            "Meski tangannya gemetar hebat, naluri Nara mendorongnya membuka sedikit map cokelat tua milik Arsen."
            "Di dalamnya terdapat foto bangku Taman Kota malam hari, akta kepemilikan Kafe Eleven, serta amplop surat lama bersegel atas nama Dimas Pratama."
            hide item arsip_lama with dissolve

        "Foto isi potongan kertas dengan ponsel, lalu mundur (+Clue)":
            $ clue_points += 1
            $ skor_babak_2 += 1
            $ arsip_ditemukan = False
            show nara serius at posisi_kiri
            "Nara tidak berani membuka map Arsen lebih jauh, namun ia cepat memotret catatan tersebut sebagai bukti sebelum melangkah mundur."

        "Sembunyikan potongan kertas di saku dan mundur ke kasir":
            $ skor_babak_2 += 0
            $ arsip_ditemukan = False
            show nara diam at posisi_kiri
            "Nara menyelipkan potongan kertas itu ke saku apronnya dan mundur cepat ke balik meja kasir untuk bersiap membela diri."

    $ renpy.notify("Babak 2 selesai — Skor Babak: %d | Trust: %d | Clue: %d" % (skor_babak_2, trust_points, clue_points))
    jump babak_3

# ------------------------------------------------------------------------------
# BABAK 3: PENGUNGKAPAN & PLOT TWIST
# ------------------------------------------------------------------------------
label babak_3:
    $ current_chapter = "Babak 3 : Pengungkapan di Balik Kaca"

    stop music fadeout 0.6
    play ambience "audio/BGM/amb_dengung_lampu.mp3" fadein 0.5
    play music "audio/BGM/bgm_curiga (2).mp3" fadein 0.8

    $ unlock_evidence("cg_konfrontasi")
    scene cg konfrontasi_1111 with fade

    "Pintu kafe terbuka. Arsen masuk kembali dan langsung menyadari potongan kertas di bawah mapnya telah hilang. Tatapannya perlahan terangkat, mengunci mata Nara dari seberang ruangan."
    "Hanya ada mereka berdua di dalam Kafe Eleven yang terkunci dari dalam."

    a "Kamu mengambil sesuatu dari mejaku, Nara."
    n "Dari mana Kakak tahu namaku?! Dan apa maksud tulisan Kak Dimas di kertas ini?!"
    a "...Jadi kamu sudah melihatnya. Lebih cepat dari perkiraanku."
    n "Dimas Pratama adalah kakak kandungku! Dua tahun lalu dia meninggal di Taman Kota pukul 11:11 setelah menulis bahwa dia harus menghentikan seseorang agar orang itu tidak mengincarku! Orang yang dia maksud... Kakak, kan?!"

    scene bg cafe_counter_malam with dissolve
    show nara marah at posisi_kiri with dissolve
    show arsen kaget at posisi_kanan with dissolve

    "Arsen terkesiap mendengar teriakan Nara, lalu perlahan menurunkan bahunya. Ia melangkah dua meter mendekati meja kasir lalu berhenti dan meletakkan kedua tangannya di atas meja kayu agar terlihat jelas."

    show arsen sedih at posisi_kanan with dissolve

    a "Kamu salah mengartikan kalimat kakakmu, Nara. Orang yang ingin dihentikan Dimas malam itu... bukan aku."

    menu:
        "Tahan amarah dan tuntut penjelasan lengkap tentang Kak Dimas (+Trust, +Clue)":
            $ trust_points += 1
            $ clue_points += 1
            $ skor_babak_3 += 2
            $ sikap_konfrontasi = "rasional"
            show nara serius at posisi_kiri
            n "Kalau memang bukan Kakak... lalu siapa yang mengejar Kak Dimas sampai ke Taman Kota malam itu?! Jawab dengan jujur sekarang!"
            show arsen bimbang at posisi_kanan
            "Arsen menghela napas panjang, melihat keteguhan Nara yang begitu mirip dengan Dimas."

        "Tuduh Arsen mengarang alasan sambil menjaga jarak":
            $ skor_babak_3 += 1
            $ sikap_konfrontasi = "defensif"
            show nara marah at posisi_kiri
            n "Jangan membual! Tidak ada alasan masuk akal untuk mencatat jadwalku selama seminggu penuh!"
            show arsen serius at posisi_kanan
            a "Dengarkan aku satu menit saja, Nara. Setelah itu kau boleh memanggil polisi sekalipun."

    stop ambience fadeout 1.0
    play music "audio/BGM/bgm_sedih.mp3" fadein 1.5

    # ADEGAN FLASHBACK — TAMAN KOTA PUKUL 11:11
    $ unlock_evidence("taman_1111")
    scene bg taman_kota_1111 at flashback_tint with fade
    play ambience "audio/BGM/amb_hujan_kaca.mp3" fadein 1.0

    a "Aku adalah rekan sekaligus sahabat rahasia kakakmu. Dua tahun lalu, Dimas menemukan bukti bahwa seseorang di lingkaran terdekat keluarga kalian memalsukan dokumen asuransi dan berencana mencelakai kalian berdua demi menguasai warisan."
    d "Arsen, simpan seluruh arsip bukti ini. Pukul 11:11 malam ini aku akan memancing pelaku utamanya ke Taman Kota agar dia menjauh dari Kafe Eleven—tempat adikku sering menghabiskan waktu. Kalau aku tidak kembali, awasi Nara dari jauh setiap jam 11:11... pastikan dia aman."
    a "Aku terlambat tiba di Taman Kota malam itu. Saat aku sampai di bangku lampu itu pukul 11:11, Dimas sudah tiada. Pelakunya masih berkeliaran bebas selama dua tahun ini—dan minggu lalu, aku melihat orang yang sama mulai mengintai di sekitar kafe ini."

    if sikap_konfrontasi == "rasional":
        a "Suara benturan di kaca jendela tadi berasal dari pelaku itu saat menyadari tempat ini diawasi. Itulah kenapa aku buru-buru keluar mengangkat telepon dari penyidik."

    # KEMBALI KE KAFE ELEVEN — MASA KINI
    scene bg cafe_counter_malam with fade
    play music "audio/BGM/bgm_pengungkapan.mp3" fadein 1.2
    show nara diam at posisi_kiri with dissolve
    show arsen serius at posisi_kanan with dissolve

    a "Telepon yang baru saja kuangkat tadi adalah kabar dari penyidik yang bekerja sama denganku. Pelaku sebenarnya baru saja tertangkap di gang belakang lima menit lalu saat mencoba menyelinap masuk ke kafemu."

    show nara ngomong at posisi_kiri
    n "A-apa...?"

    show arsen sedih at posisi_kanan
    a "Aku memesan dua minuman setiap pukul 11:11 karena itu kode pengawasan yang kubuat bersama Dimas: selama es cokelat boba kesukaanmu masih tersaji utuh di mejaku, artinya kamu masih aman di dalam kafe ini."

    show arsen bimbang at posisi_kanan
    a "Dan ini... surat lama serta seluruh arsip yang dititipkan Dimas untukmu."

    $ renpy.notify("Babak 3 selesai — Skor Babak: %d | Trust: %d | Clue: %d" % (skor_babak_3, trust_points, clue_points))
    jump babak_4

# ------------------------------------------------------------------------------
# BABAK 4: KLIMAKS & RESOLUSI (GABUNGAN BRANCHING + SKOR BABAK 1-4)
# ------------------------------------------------------------------------------
label babak_4:
    $ current_chapter = "Babak 4 : Keputusan Pukul 11:11"

    play music "audio/BGM/bgm_pengungkapan (2).mp3" fadein 1.2

    "Seluruh teka-teki yang selama ini membuat Nara ketakutan kini berbalik 180 derajat. Orang yang ia sangka penguntit berbahaya ternyata adalah pelindung yang menjaga keselamatannya dalam diam selama dua tahun terakhir."
    "Keputusan Nara di detik ini—bersama seluruh kepercayaan dan petunjuk yang terkumpul sepanjang malam—akan menentukan akhir kisah mereka."

    menu:
        "Terima map arsip dan baca surat lama Dimas dengan kepala dingin (+Trust, +Clue)":
            $ trust_points += 1
            $ clue_points += 1
            $ skor_babak_4 += 2
            $ keputusan_akhir = "terima"

        "Terima amplop surat Dimas dengan ragu, namun minta Arsen tetap menjaga jarak (+Trust)":
            $ trust_points += 1
            $ skor_babak_4 += 1
            $ keputusan_akhir = "ragu"

        "Tuduh berkas itu palsu, panik, dan usir Arsen keluar dari kafe":
            $ skor_babak_4 += 0
            $ keputusan_akhir = "usir"

    # PENENTUAN ENDING: KOMBINASI BRANCHING + TOTAL SKOR (trust_points + clue_points)
    $ total_skor = trust_points + clue_points

    if keputusan_akhir == "usir" or total_skor < 3:
        jump ending_bad
    elif keputusan_akhir == "terima" and arsip_ditemukan and total_skor >= 6 and trust_points >= 3:
        jump ending_good
    else:
        jump ending_bittersweet

# ------------------------------------------------------------------------------
# 1. GOOD ENDING: FAJAR DI BALIK BAYANGAN 11:11
# ------------------------------------------------------------------------------
label ending_good:
    $ current_chapter = "Epilog : Fajar di Balik 11:11"
    $ hasil_ending = "GOOD ENDING — Fajar di Balik Bayangan 11:11"
    $ unlock_ending("ending_good")
    $ unlock_evidence("arsip_lama")

    show item arsip_lama at item_popup
    show nara diam at posisi_kiri
    n "Akta pembelian Kafe Eleven ini atas nama Kak Dimas... Dia menyisihkan seluruh tabungannya sebelum pergi agar aku punya tempat bekerja yang aman sambil kuliah, dan meminta Kak Arsen mengawasiku setiap jam 11:11..."
    hide item arsip_lama with dissolve

    show nara senyum at posisi_kiri
    show arsen senyum at posisi_kanan

    if observasi_minuman:
        n "Terima kasih sudah menepati janji pada Kak Dimas, Kak Arsen... termasuk membiarkan es cokelat boba itu tetap dingin di mejamu setiap malam."

    show arsen senang at posisi_kanan
    a "Sekarang ancaman terhadapmu sudah berakhir, Nara. Tugasku sebagai pengamat di meja sudut juga sudah selesai. Mulai besok, aku tidak perlu lagi datang sebagai pelanggan misterius di jam 11:11."

    show nara senang at posisi_kiri
    n "Tapi kalau Kakak mau datang sebagai pelanggan biasa... Americano panas tanpa gula selalu tersedia di sini."

    stop ambience fadeout 1.5
    play music "audio/BGM/bgm_fajar_pagi.mp3" fadein 1.5
    scene bg cafe_pagi with fade
    pause 0.8
    scene bg cafe_counter_pagi with dissolve
    pause 0.8
    scene bg cafe_exterior_pagi with dissolve

    "Seluruh rahasia dan arsip masa lalu terungkap tuntas. Arsen berdamai sepenuhnya dengan janji masa lalunya dan melangkah maju, sementara Nara akhirnya bisa membuka pintu Kafe Eleven di bawah sinar matahari pagi—bebas dari bayang-bayang teror pukul 11:11."

    centered "{b}— GOOD ENDING: Fajar di Balik Bayangan 11:11 —{/b}"
    jump credits

# ------------------------------------------------------------------------------
# 2. BITTERSWEET ENDING: SISA BAYANGAN DI JAM 11:11
# ------------------------------------------------------------------------------
label ending_bittersweet:
    $ current_chapter = "Epilog : Sisa Bayangan 11:11"
    $ hasil_ending = "BITTERSWEET ENDING — Sisa Bayangan di Jam 11:11"
    $ unlock_ending("ending_bittersweet")

    scene bg cafe_hujan with fade
    play music "audio/BGM/bgm_pengungkapan.mp3" fadein 1.0

    show nara diam at posisi_kiri with dissolve
    show arsen biasa at posisi_kanan with dissolve

    n "Aku percaya Kakak tidak berniat jahat padaku, Kak Arsen... Tapi terlalu banyak ketakutan dan teka-teki yang belum siap kupikul seminggu terakhir. Aku butuh waktu untuk mencerna semuanya sendirian."

    show arsen sedih at posisi_kanan
    a "Aku mengerti. Tidak mudah memercayai seseorang yang mengawasimu dari kegelapan. Simpan surat dan arsip dari Dimas ini baik-baik, Nara. Jaga dirimu."

    hide arsen with dissolve

    "Arsen melangkah keluar menembus sisa hujan malam dan menghilang di balik kabut jalanan. Sebagian besar kebenaran telah terungkap dan surat Dimas kini berada di tangan Nara, tetapi masih ada bagian cerita yang belum terjawab serta jarak emosional di antara keduanya."

    centered "{b}— BITTERSWEET ENDING: Sisa Bayangan di Jam 11:11 —{/b}"
    jump credits

# ------------------------------------------------------------------------------
# 3. BAD ENDING: TERKUNCI DI PUKUL 11:11
# ------------------------------------------------------------------------------
label ending_bad:
    $ current_chapter = "Epilog : Terkunci di Pukul 11:11"
    $ hasil_ending = "BAD ENDING — Terkunci di Pukul 11:11"
    $ unlock_ending("ending_bad")

    stop music fadeout 0.3
    stop ambience fadeout 0.3
    play ambience "audio/BGM/amb_dengung_lampu.mp3" fadein 0.5
    play music "audio/BGM/bgm_sedih.mp3" fadein 0.6

    scene bg cafe_malam_redup with dissolve
    show nara marah at posisi_kiri with vpunch
    show arsen sedih at posisi_kanan with dissolve

    n "Semua berkas itu palsu! Kau hanya mengarang cerita untuk menjebakku seperti kau menjebak Kak Dimas! Keluar dari kafe ini sekarang sebelum aku berteriak minta tolong!"

    show arsen bimbang at posisi_kanan
    a "...Baik, aku pergi. Tapi kumohon, kunci semua pintu dan jangan keluar kafe sendirian malam ini."

    hide arsen with dissolve

    "Nara gagal mengungkap kebenaran karena dikuasai paranoia dan ketakutannya sendiri. Arsen pergi meninggalkan kafe tepat pukul 11:11 dengan beban masa lalu yang belum selesai—membawa pergi seluruh arsip bukti di dalam tasnya."

    play sound "audio/BGM/menghantam kaca jendela kafe.mp3"
    scene bg cafe_listrik_padam with vpunch
    pause 0.9
    scene bg cafe_jendela_bayangan with dissolve

    "Lampu utama Kafe Eleven tiba-tiba padam, menyisakan cahaya biru pucat dari jalanan luar. Begitu sosok Arsen menghilang di ujung jalan, bayangan sosok asing lain perlahan mendekat dan berhenti tepat di balik kaca jendela kafe yang gelap—menatap lurus ke arah Nara yang kini sendirian tanpa pelindung."

    centered "{b}— BAD ENDING: Terkunci di Pukul 11:11 —{/b}"
    jump credits

# ------------------------------------------------------------------------------
# LAYAR PENUTUP & RINGKASAN SKOR (CREDITS)
# ------------------------------------------------------------------------------
label credits:
    $ quick_menu = False
    $ current_chapter = ""
    stop music fadeout 2.0
    stop ambience fadeout 2.0
    scene black with fade

    $ total_skor = trust_points + clue_points

    centered "{size=+4}{b}[hasil_ending]{/b}{/size}\n\n{color=#e0be8a}Skor Kepercayaan (Trust): [trust_points]   |   Skor Petunjuk (Clue): [clue_points]   |   Total Skor: [total_skor]{/color}\n{size=-3}Rincian Babak — Babak 1: [skor_babak_1] • Babak 2: [skor_babak_2] • Babak 3: [skor_babak_3] • Babak 4: [skor_babak_4]{/size}"

    centered "{size=+4}TIDAK SEMUA LUKA BISA DIHAPUS OLEH WAKTU.\nTERKADANG, SESEORANG HANYA MEMBUTUHKAN KEBERANIAN UNTUK MENGATAKAN KEBENARAN SEBELUM SEMUANYA TERLAMBAT.{/size}"

    return
