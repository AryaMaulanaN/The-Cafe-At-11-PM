# The script of the game goes in this file.
# init python:
#     # Mendaftarkan channel ambience agar suara hujan & dengung lampu bisa diputar bersamaan dengan BGM
#     renpy.music.register_channel("ambience", mixer="sfx", loop=True)

# Declare characters used by this game. The color argument colorizes the
# name of the character.
define n = Character("Nara", color="#d4a373", image="nara")
define a = Character("Arsen", color="#a8dadc", image="arsen")
define d = Character("Dimas (Suara)", color="#e9c46a", what_italic=True)
define narrator = Character(None, what_color="#f1faee")

#Background
image bg cafe_exterior_malam = "images/bg/cafe_exterior_malam.jpg"
image bg cafe_counter_malam = "images/bg/cafe_counter_malam.jpg"
image bg cafe_malam = "images/bg/cafe_malam.jpg"
image bg cafe_kursi_arsen = "images/bg/cafe_kursi_arsen.jpg"
image bg cafe_malam_redup = "images/bg/cafe_malam_redup.jpg"
image bg taman_kota_1111 = "images/bg/taman_kota_1111.jpg"
image bg cafe_pagi = "images/bg/cafe_pagi.jpg"
image bg cafe_counter_pagi = "images/bg/cafe_counter_pagi.jpg"
image bg cafe_hujan = "images/bg/cafe_hujan.jpg"
image bg cafe_listrik_padam = "images/bg/cafe_listrik_padam.jpg"
image bg cafe_jendela_bayangan = "images/bg/cafe_jendela_bayangan.jpg"

# TRANSFORMASI & EFEK VISUAL
# transform item_popup:
#     xalign 0.5
#     yalign 0.35
#     alpha 0.0
#     zoom 0.85
#     easein 0.3 alpha 1.0 zoom 1.0

transform flashback_tint:
    matrixcolor TintMatrix("#8da9c4") * BrightnessMatrix(-0.15)

transform posisi_kiri:
    xalign 0.25
    yalign 1.0

transform posisi_kanan:
    xalign 0.75
    yalign 1.0

transform posisi_tengah:
    xalign 0.5
    yalign 1.0

# VARIABEL CERITA
default trust_points = 0
default arsip_ditemukan = False

# MULAI PERMAINAN
label start:
    $ trust_points = 0
    $ arsip_ditemukan = False

    jump babak_1

# The game starts here.

# ------------------------------------------------------------------------------
# BABAK 1: PENGENALAN — PENGAMAT DI PUKUL 11:11
# ------------------------------------------------------------------------------
label babak_1:
    scene bg cafe_exterior_malam with fade
    # play music "audio/bgm_shift_malam.ogg" fadein 1.5
    # play ambience "audio/amb_hujan_kaca.ogg" fadein 1.5

    "Hujan deras mengguyur aspal di depan Kafe Eleven. Di jam-jam menjelang tengah malam seperti ini, jalanan kota lengang, menyisakan pantulan lampu jalan di genangan air."
    "Bagi Nara, shift malam adalah cara untuk membiayai kuliahnya—sekaligus tempat di mana ia sering merasa diawasi dari balik kegelapan di luar kaca jendela."

    scene bg cafe_counter_malam with dissolve
    show nara neutral at posisi_tengah with dissolve

    n "Sebelas lewat sepuluh... Lima puluh menit lagi waktunya mengunci pintu."

    # play sound "audio/sfx_jam_1111.ogg"
    pause 1.5
    # play sound "audio/sfx_lonceng_pintu.ogg"

    scene bg cafe_malam with dissolve
    "Pintu kayu kafe terbuka. Seorang pria tinggi berkacamata dengan rambut krem, kemeja putih berkerah, luaran gelap, dan janggut tipis melangkah masuk."
    "Tatapannya di balik lensa kacamata langsung menyapu seluruh sudut ruangan sebelum mengunci ke arah Nara."

    show nara smile at posisi_kiri with dissolve
    show arsen smile at posisi_kanan with dissolve

    n "Selamat malam, Kak. Kafe sudah hampir tutup, tapi kami masih melayani pesanan terakhir."
    a "Satu Americano panas tanpa gula. Dan satu es cokelat boba."

    # show item kopi_americano at item_popup
    "Item diperoleh: Americano Panas Tanpa Gula."
    # hide item kopi_americano with dissolve

    # show item es_cokelat_boba at item_popup
    "Item diperoleh: Es Cokelat Boba."
    # hide item es_cokelat_boba with dissolve

    show nara serious at posisi_kiri
    "Nara terdiam sepersekian detik sebelum berbalik ke mesin kopi."
    "Sudah malam ketujuh berturut-turut pelanggan bernama Arsen ini datang tepat pukul 11:11 malam dan memesan dua minuman yang sama persis:"
    "Kopi hitam pekat tanpa pemanis kesukaan almarhum Kak Dimas, dan es cokelat boba kesukaan Nara yang tidak pernah ia sentuh sama sekali—hanya dibiarkan mencair di meja sudut sementara matanya mengamati setiap gerak-gerik Nara."

    # play sound "audio/sfx_tuang_kopi.ogg"
    pause 1.2

    scene bg cafe_kursi_arsen with dissolve
    show nara neutral at posisi_kiri with dissolve
    show arsen smile at posisi_kanan with dissolve

    n "Ini pesanannya, Kak. Hati-hati, Americano-nya masih sangat panas."
    a "Terima kasih. Kamu selalu meletakkan gagang cangkirnya miring ke kanan... persis seperti kebiasaan orang yang kidal. Sangat teliti."

    # play sound "audio/sfx_ketuk_meja.ogg"
    pause 1.0

    "Punggung Nara terasa dingin. Bagaimana pelanggan yang baru datang tujuh kali bisa memperhatikan kebiasaan tangannya sekecil itu?"

    menu:
        "Tenang dan membalas pengamatan Arsen":
            $ trust_points += 1
            show nara serious at posisi_kiri
            n "Pekerjaan barista memang menuntut ketelitian, Kak. Sama seperti memperhatikan pelanggan yang selalu mengetuk meja empat kali setiap pukul 11:11."
            show arsen happy at posisi_kanan
            "Arsen tersenyum tipis penuh arti, seolah melihat bayangan seseorang yang sangat ia kenal dalam ketajaman insting Nara."

        "Menyindir dengan curiga":
            show nara serious at posisi_kiri
            n "Kenapa Kakak selalu memesan dua minuman padahal tidak pernah ada teman yang datang?"
            show arsen serious at posisi_kanan
            a "Karena di jam 11:11, tidak ada orang yang benar-benar sendirian."

    jump babak_2

# ------------------------------------------------------------------------------
# BABAK 2: KONFLIK — POTONGAN KERTAS MISTERIUS
# ------------------------------------------------------------------------------
label babak_2:
    scene bg cafe_malam_redup with dissolve
    # play music "audio/bgm_curiga.ogg" fadein 1.0
    # play sound "audio/sfx_es_mencair.ogg"

    "Lampu-lampu di sudut ruangan terasa semakin redup, meninggalkan bayangan panjang di dinding bata kafe. Tiba-tiba, ponsel di atas meja Arsen bergetar kasar."

    # play sound "audio/sfx_getar_hp.ogg"
    pause 0.8

    show arsen serious at posisi_tengah with dissolve
    "Begitu melihat nama di layar, raut wajah Arsen menegang. Ia segera bangkit meninggalkan tas dan map kulit cokelatnya di kursi, lalu melangkah keluar ke teras depan kafe yang diguyur hujan untuk mengangkat panggilan tersebut."

    a "Aku sudah di posisi. Jangan bergerak sebelum pukul 12..."

    hide arsen with dissolve
    # play sound "audio/sfx_lonceng_pintu.ogg"

    "Nara segera menghampiri meja sudut dengan alasan mengelap sisa embun gelas. Namun saat kain lapnya menyentuh pinggiran map kulit milik Arsen, selembar potongan kertas robek meluncur jatuh ke lantai."

    # play sound "audio/sfx_kertas_kusut.ogg"
    # show item potongan_kertas at item_popup

    show nara serious at posisi_kiri with dissolve
    n "Potongan jadwal apa ini...?"

    "Nara membalik kertas itu. Seketika napasnya tertahan. Di bagian atas tertulis catatan observasi dengan tulisan tangan rapi milik Arsen:"
    "{i}'Subjek: Nara. Shift malam Kafe Eleven. Belum menyadari koneksi 11:11.'{/i}"
    "Namun di bagian bawah potongan kertas itu, terdapat robekan kertas bergaris dengan tulisan tangan yang sangat ia kenali—tulisan tangan almarhum kakaknya, Dimas:"
    "{i}'11:11 — Taman Kota. Kalau aku gagal menghentikannya malam ini, dia pasti akan mengincar Nara berikutnya. Jangan biarkan adikku tahu kebenarannya.' — Dimas.{/i}"

    # hide item potongan_kertas with dissolve
    # play sound "audio/sfx_tinnitus_jantung.ogg"
    show nara sad at posisi_kiri with vpunch

    n "Tulisan tangan Kak Dimas... dan catatan pengawasan tentang diriku?! Jadi selama tujuh malam ini, Arsen datang jam 11:11 bukan sebagai pelanggan... dia sedang memantauku?!"

    "Keringat dingin membasahi tengkuk Nara. Dua tahun lalu, Kak Dimas ditemukan tewas di dekat Taman Kota tepat setelah pukul 11:11 malam dalam insiden yang dinyatakan polisi sebagai kecelakaan tunggal."
    "Namun catatan ini menyiratkan bahwa Kak Dimas sedang berusaha menghentikan seseorang—dan sekarang orang itu duduk di kafe ini setiap malam!"

    menu:
        "Buka map arsip cokelat di kursi Arsen":
            $ trust_points += 1
            $ arsip_ditemukan = True
            # play sound "audio/sfx_kertas_kusut.ogg"
            "Meski tangannya gemetar hebat, rasa penasaran dan naluri bertahan hidup Nara mendorongnya membuka sedikit map cokelat tua milik Arsen."
            "Di dalamnya terdapat foto bangku Taman Kota malam hari serta amplop surat lama bersegel atas nama Dimas."

        "Sembunyikan potongan kertas dan mundur ke balik meja kasir":
            $ arsip_ditemukan = False
            "Nara tidak berani menyentuh barang Arsen lebih jauh. Ia langsung menyelipkan potongan kertas itu ke saku apronnya dan mundur cepat ke balik meja kasir untuk bersiap membela diri."

    jump babak_3

# ------------------------------------------------------------------------------
# BABAK 3: PENGUNGKAPAN & PLOT TWIST
# ------------------------------------------------------------------------------
label babak_3:
    # stop music fadeout 0.5
    # play ambience "audio/amb_dengung_lampu.ogg" fadein 0.5
    # play sound "audio/sfx_lonceng_pintu.ogg"

    # Pengganti sementara untuk cg konfrontasi_1111 selama testing
    # scene cg konfrontasi_1111 with fade
    scene bg cafe_counter_malam with fade
    show nara angry at posisi_kiri with dissolve
    show arsen serious at posisi_kanan with dissolve

    "Pintu kafe terbuka. Arsen masuk kembali dan langsung menyadari potongan kertas di bawah mapnya telah hilang. Tatapannya perlahan terangkat, mengunci mata Nara dari seberang ruangan."
    "Hanya ada mereka berdua di dalam Kafe Eleven yang terkunci dari dalam."

    a "Kamu mengambil sesuatu dari mejaku, Nara."
    n "Dari mana Kakak tahu namaku?! Dan apa maksud tulisan Kak Dimas di kertas ini?!"
    show arsen surprised at posisi_kanan
    a "...Jadi kamu sudah melihatnya. Lebih cepat dari perkiraanku."
    n "Dimas Pratama adalah kakak kandungku! Dua tahun lalu dia meninggal di Taman Kota pukul 11:11 setelah menulis bahwa dia harus menghentikan seseorang agar orang itu tidak mengincarku! Orang yang dia maksud... Kakak, kan?!"

    show arsen sad at posisi_kanan with dissolve

    "Arsen melangkah mendekati meja kasir. Nara mundur selangkah, bersiap lari ke pintu belakang. Namun tepat dua meter di depan meja bar, Arsen berhenti dan meletakkan kedua tangannya di atas meja kayu agar terlihat jelas."

    # stop ambience fadeout 1.0
    # play music "audio/bgm_pengungkapan.ogg" fadein 1.5

    a "Kamu salah mengartikan kalimat kakakmu, Nara. Orang yang ingin dihentikan Dimas malam itu... bukan aku."
    show nara serious at posisi_kiri
    n "Jangan berbohong! Lalu kenapa Kakak mencatat kebiasaanku dan selalu datang tepat pukul 11:11?!"

    # ADEGAN FLASHBACK — TAMAN KOTA PUKUL 11:11
    scene bg taman_kota_1111 at flashback_tint with fade
    # play ambience "audio/amb_hujan_kaca.ogg" fadein 1.0

    a "Aku adalah rekan sekaligus sahabat rahasia kakakmu. Dua tahun lalu, Dimas menemukan bukti bahwa seseorang di lingkaran terdekat keluarga kalian memalsukan dokumen asuransi dan berencana mencelakai kalian berdua demi menguasai warisan."
    d "Arsen, simpan seluruh arsip bukti ini. Pukul 11:11 malam ini aku akan memancing pelaku utamanya ke Taman Kota agar dia menjauh dari Kafe Eleven—tempat adikku sering menghabiskan waktu. Kalau aku tidak kembali, awasi Nara dari jauh setiap jam 11:11... pastikan dia aman."
    a "Aku terlambat tiba di Taman Kota malam itu. Saat aku sampai di bangku lampu itu pukul 11:11, Dimas sudah tiada. Pelakunya masih berkeliaran bebas selama dua tahun ini—dan minggu lalu, aku melihat orang yang sama mulai mengintai di sekitar kafe ini."

    # KEMBALI KE KAFE ELEVEN — MASA KINI
    scene bg cafe_counter_malam with fade
    show nara sad at posisi_kiri with dissolve
    show arsen serious at posisi_kanan with dissolve

    a "Telepon yang baru saja kuangkat tadi adalah kabar dari penyidik yang bekerja sama denganku. Pelaku sebenarnya baru saja tertangkap di gang belakang lima menit lalu saat mencoba menyelinap masuk ke kafemu."
    n "A-apa...?"
    show arsen sad at posisi_kanan
    a "Aku memesan dua minuman setiap pukul 11:11 karena itu kode pengawasan yang kubuat bersama Dimas: selama es cokelat boba kesukaanmu masih tersaji utuh di mejaku, artinya kamu masih aman di dalam kafe ini."
    a "Dan ini... surat lama serta seluruh arsip yang dititipkan Dimas untukmu."

    jump babak_4

# ------------------------------------------------------------------------------
# BABAK 4: KLIMAKS & RESOLUSI (3 ENDING)
# ------------------------------------------------------------------------------
label babak_4:
    "Seluruh teka-teki yang selama ini membuat Nara ketakutan kini berbalik 180 derajat. Orang yang ia sangka penguntit berbahaya ternyata adalah pelindung yang menjaga keselamatannya dalam diam selama dua tahun terakhir."
    "Keputusan Nara di detik ini akan menentukan akhir dari malam panjang tersebut."

    menu:
        "Terima map arsip dan baca surat lama Dimas dengan kepala dingin":
            $ trust_points += 1

        "Terima amplop surat Dimas dengan ragu, namun minta Arsen tetap menjaga jarak":
            pass

        "Tuduh berkas itu palsu, panik, dan usir Arsen keluar dari kafe":
            $ trust_points = 0

    # PENENTUAN ENDING BERDASARKAN SKOR KEPERCAYAAN (trust_points)
    if trust_points >= 3:
        jump ending_good
    elif trust_points >= 1:
        jump ending_bittersweet
    else:
        jump ending_bad

# ------------------------------------------------------------------------------
# 1. GOOD ENDING: FAJAR DI BALIK BAYANGAN 11:11
# ------------------------------------------------------------------------------
label ending_good:
    # play sound "audio/sfx_kertas_kusut.ogg"
    # show item arsip_lama at item_popup

    show nara sad at posisi_kiri
    n "Akta pembelian Kafe Eleven ini atas nama Kak Dimas... Dia menyisihkan seluruh tabungannya sebelum pergi agar aku punya tempat bekerja yang aman sambil kuliah, dan meminta Kak Arsen mengawasiku setiap jam 11:11..."

    # hide item arsip_lama with dissolve
    show nara smile at posisi_kiri
    show arsen smile at posisi_kanan

    a "Sekarang ancaman terhadapmu sudah berakhir, Nara. Tugasku sebagai pengamat di meja sudut juga sudah selesai. Mulai besok, aku tidak perlu lagi datang sebagai pelanggan misterius di jam 11:11."

    # stop ambience fadeout 1.5
    # play music "audio/bgm_fajar_pagi.ogg" fadein 1.5
    scene bg cafe_pagi with fade
    pause 1.0
    scene bg cafe_counter_pagi with dissolve

    "Seluruh rahasia dan arsip masa lalu terungkap tuntas. Arsen berdamai sepenuhnya dengan janji masa lalunya dan melangkah maju, sementara Nara akhirnya bisa berdiri di dalam Kafe Eleven di bawah sinar matahari pagi—bebas dari bayang-bayang teror pukul 11:11."

    centered "{b}— GOOD ENDING: Fajar di Balik Bayangan 11:11 —{/b}"
    jump credits

# ------------------------------------------------------------------------------
# 2. BITTERSWEET ENDING: SISA BAYANGAN DI JAM 11:11
# ------------------------------------------------------------------------------
label ending_bittersweet:
    scene bg cafe_hujan with fade
    # play music "audio/bgm_pengungkapan.ogg" fadein 1.0

    show nara sad at posisi_kiri with dissolve
    show arsen neutral at posisi_kanan with dissolve

    n "Aku percaya Kakak tidak berniat jahat padaku, Kak Arsen... Tapi terlalu banyak ketakutan yang kurasakan seminggu terakhir. Aku butuh waktu untuk mencerna semuanya sendirian."
    a "Aku mengerti. Tidak mudah memercayai seseorang yang mengawasimu dari kegelapan. Simpan surat dan arsip dari Dimas ini baik-baik, Nara. Jaga dirimu."

    hide arsen with dissolve
    # play sound "audio/sfx_lonceng_pintu.ogg"

    "Arsen melangkah keluar menembus sisa hujan malam dan menghilang di balik kabut jalanan. Sebagian besar kebenaran telah terungkap dan surat Dimas kini berada di tangan Nara, tetapi masih ada sisa jarak emosional, trauma, dan penyesalan yang belum sepenuhnya terselesaikan di antara keduanya."

    centered "{b}— BITTERSWEET ENDING: Sisa Bayangan di Jam 11:11 —{/b}"
    jump credits

# ------------------------------------------------------------------------------
# 3. BAD ENDING: TERKUNCI DI PUKUL 11:11
# ------------------------------------------------------------------------------
label ending_bad:
    # stop music fadeout 0.3
    # stop ambience fadeout 0.3
    # play ambience "audio/amb_dengung_lampu.ogg" fadein 0.5

    scene bg cafe_malam_redup with dissolve
    show nara angry at posisi_kiri with vpunch
    show arsen sad at posisi_kanan with dissolve

    n "Semua berkas itu palsu! Kau hanya mengarang cerita untuk menjebakku seperti kau menjebak Kak Dimas! Keluar dari kafe ini sekarang sebelum aku berteriak minta tolong!"
    a "...Baik, aku pergi. Tapi kumohon, kunci semua pintu dan jangan keluar kafe sendirian malam ini."

    hide arsen with dissolve
    # play sound "audio/sfx_lonceng_pintu.ogg"

    "Nara gagal mengungkap kebenaran karena dikuasai paranoia dan ketakutannya sendiri. Arsen pergi meninggalkan kafe tepat pukul 11:11 dengan beban masa lalu yang belum selesai—membawa pergi seluruh arsip bukti di dalam tasnya."

    # play sound "audio/sfx_lampu_mati.ogg"
    scene bg cafe_listrik_padam with vpunch
    pause 1.0
    scene bg cafe_jendela_bayangan with dissolve

    "Lampu utama Kafe Eleven tiba-tiba padam, menyisakan cahaya biru pucat dari jalanan luar. Begitu sosok Arsen menghilang di ujung jalan, bayangan sosok asing lain perlahan mendekat dan berhenti tepat di balik kaca jendela kafe yang gelap—menatap lurus ke arah Nara yang kini sendirian tanpa pelindung."

    centered "{b}— BAD ENDING: Terkunci di Pukul 11:11 —{/b}"
    jump credits

# ------------------------------------------------------------------------------
# LAYAR PENUTUP (CREDITS)
# ------------------------------------------------------------------------------
label credits:
    # stop music fadeout 2.0
    # stop ambience fadeout 2.0
    scene black with fade
    # play sound "audio/sfx_jam_1111.ogg"

    centered "{size=+4}TIDAK SEMUA LUKA BISA DIHAPUS OLEH WAKTU.\nTERKADANG, SESEORANG HANYA MEMBUTUHKAN KEBERANIAN UNTUK MENGATAKAN KEBENARAN SEBELUM SEMUANYA TERLAMBAT.{/size}"

    return