testcase verify_all:
    python:
        import os
        shot_dir = r"C:\Users\user\.gemini\antigravity\brain\55a4ec61-bdb5-4712-b240-005a395de619\scratch\ui_shots"
        os.makedirs(shot_dir, exist_ok=True)

    move "New Game"
    pause 0.3
    $ renpy.screenshot(os.path.join(shot_dir, "01_main_menu.png"))

    click "Settings"
    pause 0.4
    $ renpy.screenshot(os.path.join(shot_dir, "02_settings_audio.png"))

    click "Visual"
    pause 0.3
    $ renpy.screenshot(os.path.join(shot_dir, "03_settings_visual.png"))

    click "Return"
    pause 0.4

    click "Gallery"
    pause 0.4
    $ renpy.screenshot(os.path.join(shot_dir, "04_gallery.png"))

    click "Return"
    pause 0.4

    click "New Game"
    advance until "Selamat malam, Kak"
    pause 0.4
    $ renpy.screenshot(os.path.join(shot_dir, "05_dialogue_duo.png"))

    advance until "Americano Panas Tanpa Gula"
    pause 0.4
    $ renpy.screenshot(os.path.join(shot_dir, "06_item_popup.png"))

    advance until "Tetap tenang dan membalas pengamatan Arsen"
    pause 0.3
    $ renpy.screenshot(os.path.join(shot_dir, "07_choice_menu.png"))

    click "Tetap tenang dan membalas pengamatan Arsen"
    advance until "Catat pola waktu"
    click "Catat pola waktu"

    advance until "Buka map arsip cokelat"
    click "Buka map arsip cokelat"

    advance until "Tahan amarah dan tuntut penjelasan"
    pause 0.3
    $ renpy.screenshot(os.path.join(shot_dir, "08_cg_confrontation.png"))
    click "Tahan amarah dan tuntut penjelasan"

    advance until "Terima map arsip dan baca surat lama"
    click "Terima map arsip dan baca surat lama"

    advance until "GOOD ENDING"
    pause 0.3
    $ renpy.screenshot(os.path.join(shot_dir, "09_good_ending.png"))

    advance until "Skor Kepercayaan"
    pause 0.3
    $ renpy.screenshot(os.path.join(shot_dir, "10_score_summary.png"))

    advance until "New Game"
    pause 0.3

    # Also test Bad Ending path quickly
    click "New Game"
    advance until "Menyindir dengan nada curiga"
    click "Menyindir dengan nada curiga"
    advance until "Biarkan saja"
    click "Biarkan saja"
    advance until "Sembunyikan potongan kertas"
    click "Sembunyikan potongan kertas"
    advance until "Tuduh Arsen mengarang alasan"
    click "Tuduh Arsen mengarang alasan"
    advance until "Tuduh berkas itu palsu"
    click "Tuduh berkas itu palsu"
    advance until "BAD ENDING"
    pause 0.3
    $ renpy.screenshot(os.path.join(shot_dir, "11_bad_ending.png"))
    advance until "New Game"
    pause 0.2
