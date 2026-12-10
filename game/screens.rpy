################################################################################
## Initialization & Helper Logic
################################################################################

init offset = -1

init python:

    class ContinueLatest(Action, DictEquality):
        """Loads the most recently saved slot (manual or automatic)."""

        def _latest_slot(self):
            return renpy.newest_slot(r".*")

        def get_sensitive(self):
            return self._latest_slot() is not None

        def __call__(self):
            slot = self._latest_slot()
            if slot is not None:
                renpy.load(slot)


    def speed_label(cps):
        if cps <= 0:
            return _("Instant")
        elif cps < 35:
            return _("Slow")
        elif cps < 75:
            return _("Normal")
        else:
            return _("Fast")


    def unlock_evidence(item_id):
        if persistent.unlocked_evidence is None:
            persistent.unlocked_evidence = set()
        persistent.unlocked_evidence.add(item_id)


    def unlock_ending(ending_id):
        if persistent.unlocked_endings is None:
            persistent.unlocked_endings = set()
        persistent.unlocked_endings.add(ending_id)


default persistent.unlocked_evidence = set()
default persistent.unlocked_endings = set()
default persistent.language_choice = "id"

default current_chapter = ""
default quick_menu = True

init python:
    if "chapter_hud" not in config.overlay_screens:
        config.overlay_screens.append("chapter_hud")
    if "quick_menu" not in config.overlay_screens:
        config.overlay_screens.append("quick_menu")


################################################################################
## Styles
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")

style button:
    properties gui.button_properties("button")

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5

style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")

style bar:
    ysize gui.bar_size
    left_bar Frame("gui/custom/slider_fill.png", 6, 0)
    right_bar Frame("gui/custom/slider_track.png", 6, 0)

style vbar:
    xsize gui.bar_size
    top_bar Frame("gui/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Frame("gui/custom/slider_track.png", 6, 0)
    thumb Frame("gui/custom/slider_fill.png", 6, 0)

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Frame("gui/custom/vscroll_bar.png", 0, 6)
    thumb Frame("gui/custom/vscroll_thumb.png", 0, 6)

style slider:
    ysize 26
    left_bar Frame("gui/custom/slider_fill.png", 6, 0)
    right_bar Frame("gui/custom/slider_track.png", 6, 0)
    thumb "gui/custom/slider_thumb.png"
    thumb_offset 11

style vslider:
    xsize gui.slider_size
    base_bar Frame("gui/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/slider/vertical_[prefix_]thumb.png"

style frame:
    padding (24, 24)
    background Frame("gui/custom/panel_glass.png", 24, 24)


################################################################################
## In-game screens
################################################################################

## Chapter HUD Badge (Pojok Kiri Atas) #########################################

screen chapter_hud():
    zorder 90

    if quick_menu and not main_menu and current_chapter:
        frame:
            xpos 26
            ypos 18
            background Frame("gui/custom/chapter_badge_bg.png", 16, 8, 60, 8)
            padding (18, 10, 52, 10)

            hbox:
                spacing 12
                add "gui/custom/icon_book.png" yalign 0.5
                text "[current_chapter]" font gui.serif_italic_font size 25 color "#f2e7d5" yalign 0.5 outlines [(1, "#0c0907cc", 0, 1)]


## Say screen ##################################################################

screen say(who, what):

    window:
        id "window"

        fixed:
            xalign 0.5
            yalign 1.0
            yoffset -46
            xsize 1680
            ysize 232

            add "gui/custom/textbox.png"

            if who is not None:
                window:
                    id "namebox"
                    style "namebox"
                    text who id "who"

            text what id "what"

    if not renpy.variant("small"):
        add SideImage() xalign 0.0 yalign 1.0


init python:
    config.character_id_prefixes.append('namebox')

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue

style namebox is default
style namebox_label is say_label

style window:
    xfill True
    yfill True
    background None
    padding (0, 0)

style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    xsize gui.namebox_width
    ypos gui.name_ypos
    ysize gui.namebox_height
    background Frame("gui/custom/namebox.png", 24, 12)
    padding gui.namebox_borders.padding

style say_label:
    properties gui.text_properties("name", accent=True)
    xalign gui.name_xalign
    yalign 0.5
    outlines [(1, "#0b0806dd", 0, 1)]

style say_dialogue:
    properties gui.text_properties("dialogue")
    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos
    line_spacing 6
    adjust_spacing False
    outlines [(1, "#0b0806aa", 0, 1)]


## Input screen ################################################################

screen input(prompt):
    style_prefix "input"

    window:
        fixed:
            xalign 0.5
            yalign 1.0
            yoffset -46
            xsize 1680
            ysize 232

            add "gui/custom/textbox.png"

            vbox:
                xpos gui.dialogue_xpos
                xsize gui.dialogue_width
                ypos gui.dialogue_ypos
                spacing 10

                text prompt style "input_prompt"
                input id "input"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width


## Choice screen ###############################################################

screen choice(items):
    style_prefix "choice"

    vbox:
        for i in items:
            textbutton i.caption action i.action


style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_vbox:
    xalign 0.5
    yalign 0.47
    spacing 22

style choice_button is default:
    properties gui.button_properties("choice_button")
    idle_background Frame("gui/custom/choice_idle.png", 28, 14)
    hover_background Frame("gui/custom/choice_hover.png", 28, 14)
    insensitive_background Frame("gui/custom/choice_idle.png", 28, 14)

style choice_button_text is default:
    properties gui.text_properties("choice_button")
    outlines [(1, "#0b0806aa", 0, 1)]


## Quick Menu screen ###########################################################

screen quick_menu():

    zorder 100

    if quick_menu:

        hbox:
            style_prefix "quick"
            style "quick_menu"

            textbutton _("Back") action Rollback()
            text "•" style "quick_sep"
            textbutton _("History") action ShowMenu('history')
            text "•" style "quick_sep"
            textbutton _("Auto") action Preference("auto-forward", "toggle")
            text "•" style "quick_sep"
            textbutton _("Skip") action Skip() alternate Skip(fast=True, confirm=True)
            text "•" style "quick_sep"
            textbutton _("Save") action ShowMenu('save')
            text "•" style "quick_sep"
            textbutton _("Load") action ShowMenu('load')
            text "•" style "quick_sep"
            textbutton _("Prefs") action ShowMenu('preferences')


style quick_menu is hbox
style quick_button is default
style quick_button_text is button_text
style quick_sep is default

style quick_menu:
    xalign 0.5
    yalign 1.0
    yoffset -10
    spacing 6

style quick_button:
    properties gui.button_properties("quick_button")
    background None

style quick_button_text:
    properties gui.text_properties("quick_button")
    outlines [(1, "#000000cc", 0, 1)]

style quick_sep:
    font gui.sans_font
    size 18
    color "#8e7a62"
    yalign 0.5


################################################################################
## Main and Game Menu Screens
################################################################################

## Main Menu screen ############################################################

screen main_menu():

    tag menu

    add gui.main_menu_background
    add "gui/custom/main_menu_vignette.png"

    ## Title & Subtitle (Top-Left)
    vbox:
        xpos 76
        ypos 82
        spacing 18

        text gui.main_menu_title_display:
            font gui.serif_bold_italic_font
            size 90
            line_spacing -8
            color "#f6eee0"
            outlines [(2, "#0d0907cc", 0, 2)]

        text gui.main_menu_subtitle_display:
            font gui.serif_italic_font
            size 26
            line_spacing 4
            color "#d9cbb7"
            outlines [(1, "#0d0907cc", 0, 1)]

    ## Main Menu Navigation (Left Column)
    vbox:
        xpos 58
        ypos 475
        spacing 4
        style_prefix "mm"

        textbutton _("New Game") action Start()
        textbutton _("Continue") action ContinueLatest()
        textbutton _("Load") action ShowMenu("load")
        textbutton _("Settings") action ShowMenu("preferences")
        textbutton _("Gallery") action ShowMenu("gallery")
        if renpy.variant("pc"):
            textbutton _("Exit") action Quit(confirm=False)

    ## Bottom-right glowing 11:11 clock
    add "gui/custom/clock_1111_main.png" xalign 1.0 yalign 1.0 xoffset -48 yoffset -40

    ## Subtle version tag bottom-left
    text "v[config.version]" xpos 76 yalign 1.0 yoffset -28 font gui.sans_font size 18 color "#7e6e5c"


style mm_button is default
style mm_button_text is default

style mm_button:
    xsize 480
    ysize 54
    padding (52, 6, 20, 6)
    idle_background None
    hover_background "gui/custom/main_btn_hover.png"
    selected_background "gui/custom/main_btn_hover.png"

style mm_button_text:
    font gui.serif_font
    size 31
    yalign 0.5
    idle_color "#e7dbc9"
    hover_color "#1b130d"
    selected_color "#1b130d"
    insensitive_color "#6e615477"


## Navigation screen (Used inside Game Menu: Save, Load, History, Help, About) ##

screen navigation():

    vbox:
        style_prefix "navigation"

        xpos 48
        ypos 168
        spacing 8

        if main_menu:
            textbutton _("New Game") action Start()
        else:
            textbutton _("History") action ShowMenu("history")
            textbutton _("Save") action ShowMenu("save")

        textbutton _("Load") action ShowMenu("load")
        textbutton _("Settings") action ShowMenu("preferences")
        textbutton _("Evidence") action ShowMenu("gallery")

        if _in_replay:
            textbutton _("End Replay") action EndReplay(confirm=True)
        elif not main_menu:
            textbutton _("Main Menu") action MainMenu()

        textbutton _("About") action ShowMenu("about")

        if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):
            textbutton _("Help") action ShowMenu("help")

        if renpy.variant("pc"):
            textbutton _("Quit") action Quit(confirm=not main_menu)


style navigation_button is default
style navigation_button_text is default

style navigation_button:
    size_group "navigation"
    xsize 340
    ysize 54
    padding (46, 6, 16, 6)
    idle_background None
    hover_background "gui/custom/main_btn_hover.png"
    selected_background "gui/custom/main_btn_hover.png"

style navigation_button_text:
    font gui.serif_font
    size 27
    yalign 0.5
    idle_color "#dfd2bf"
    hover_color "#1b130d"
    selected_color "#1b130d"


## Game Menu screen ############################################################

screen game_menu(title, scroll=None, yinitial=0.0, spacing=0):

    style_prefix "game_menu"

    if main_menu:
        add gui.main_menu_background
    else:
        add gui.game_menu_background

    add "gui/custom/settings_bg_overlay.png"

    frame:
        style "game_menu_outer_frame"

        hbox:
            frame:
                style "game_menu_navigation_frame"

            frame:
                style "game_menu_content_frame"
                background Frame("gui/custom/panel_glass.png", 24, 24)
                padding (42, 36)

                if scroll == "viewport":
                    viewport:
                        yinitial yinitial
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True
                        side_yfill True

                        vbox:
                            spacing spacing
                            transclude

                elif scroll == "vpgrid":
                    vpgrid:
                        cols 1
                        yinitial yinitial
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True
                        side_yfill True
                        spacing spacing
                        transclude

                else:
                    transclude

    use navigation

    textbutton _("Return"):
        style "return_button"
        action Return()

    label title

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")


style game_menu_outer_frame is empty
style game_menu_navigation_frame is empty
style game_menu_content_frame is empty
style game_menu_viewport is gui_viewport
style game_menu_side is gui_side
style game_menu_scrollbar is gui_vscrollbar

style game_menu_label is gui_label
style game_menu_label_text is gui_label_text

style return_button is navigation_button
style return_button_text is navigation_button_text

style game_menu_outer_frame:
    bottom_padding 48
    top_padding 150
    right_padding 72
    background None

style game_menu_navigation_frame:
    xsize 410
    yfill True

style game_menu_content_frame:
    xfill True
    yfill True
    left_margin 24

style game_menu_viewport:
    xsize 1320

style game_menu_vscrollbar:
    unscrollable gui.unscrollable

style game_menu_side:
    spacing 16

style game_menu_label:
    xpos 68
    ypos 44
    ysize 90

style game_menu_label_text:
    font gui.serif_italic_font
    size 54
    color "#f3eadc"
    yalign 0.5

style return_button:
    xpos 48
    yalign 1.0
    yoffset -48


## Preferences (Settings) screen ###############################################

screen preferences():

    tag menu

    default pref_tab = "audio"

    if main_menu:
        add gui.main_menu_background
    else:
        add gui.game_menu_background

    add "gui/custom/settings_bg_overlay.png"

    ## Top-left Header with Gear Icon
    hbox:
        xpos 88
        ypos 50
        spacing 16

        add "gui/custom/icon_gear.png" yalign 0.5
        text _("Settings") font gui.serif_italic_font size 52 color "#f3eadc" yalign 0.5

    ## Main Two-Column Settings Layout
    hbox:
        xpos 88
        ypos 142
        spacing 36

        ## Left Sidebar Tabs
        frame:
            background Frame("gui/custom/panel_glass.png", 24, 24)
            xsize 340
            ysize 780
            padding (18, 22)

            vbox:
                yfill True
                spacing 10

                button:
                    style "pref_tab_btn"
                    action SetScreenVariable("pref_tab", "audio")
                    selected (pref_tab == "audio")
                    hbox:
                        spacing 16
                        add "gui/custom/icon_audio.png" yalign 0.5
                        text _("Audio") style "pref_tab_text" color ("#1b120b" if pref_tab == "audio" else "#e7dbc9")

                button:
                    style "pref_tab_btn"
                    action SetScreenVariable("pref_tab", "visual")
                    selected (pref_tab == "visual")
                    hbox:
                        spacing 16
                        add "gui/custom/icon_visual.png" yalign 0.5
                        text _("Visual") style "pref_tab_text" color ("#1b120b" if pref_tab == "visual" else "#e7dbc9")

                button:
                    style "pref_tab_btn"
                    action SetScreenVariable("pref_tab", "text")
                    selected (pref_tab == "text")
                    hbox:
                        spacing 16
                        add "gui/custom/icon_text.png" yalign 0.5
                        text _("Text") style "pref_tab_text" color ("#1b120b" if pref_tab == "text" else "#e7dbc9")

                button:
                    style "pref_tab_btn"
                    action SetScreenVariable("pref_tab", "gameplay")
                    selected (pref_tab == "gameplay")
                    hbox:
                        spacing 16
                        add "gui/custom/icon_gameplay.png" yalign 0.5
                        text _("Gameplay") style "pref_tab_text" color ("#1b120b" if pref_tab == "gameplay" else "#e7dbc9")

                button:
                    style "pref_tab_btn"
                    action SetScreenVariable("pref_tab", "language")
                    selected (pref_tab == "language")
                    hbox:
                        spacing 16
                        add "gui/custom/icon_language.png" yalign 0.5
                        text _("Language") style "pref_tab_text" color ("#1b120b" if pref_tab == "language" else "#e7dbc9")

                null height 230

                button:
                    style "pref_tab_btn"
                    action Return()
                    hbox:
                        spacing 16
                        add "gui/custom/icon_return.png" yalign 0.5
                        text _("Return") style "pref_tab_text" color "#d9cbb7"

        ## Right Content Card
        frame:
            background Frame("gui/custom/panel_glass.png", 24, 24)
            xsize 1368
            ysize 780
            padding (62, 54)

            if pref_tab == "audio":
                vbox:
                    spacing 32

                    ## Audio Sliders
                    vbox:
                        spacing 24

                        if config.has_music:
                            hbox:
                                spacing 24
                                text _("Music Volume") style "pref_row_label"
                                bar value Preference("music volume") style "pref_slider" yalign 0.5
                                text "[int(round(_preferences.get_volume('music') * 100))]%" style "pref_row_val"

                        if config.has_sound:
                            hbox:
                                spacing 24
                                text _("Sound Volume") style "pref_row_label"
                                bar value Preference("sound volume") style "pref_slider" yalign 0.5
                                text "[int(round(_preferences.get_volume('sfx') * 100))]%" style "pref_row_val"

                        if config.has_voice:
                            hbox:
                                spacing 24
                                text _("Voice Volume") style "pref_row_label"
                                bar value Preference("voice volume") style "pref_slider" yalign 0.5
                                text "[int(round(_preferences.get_volume('voice') * 100))]%" style "pref_row_val"

                    add Solid("#4f3e2f") xsize 960 ysize 1

                    ## Quick Text & Auto-Forward Sliders (matching reference layout)
                    vbox:
                        spacing 24

                        hbox:
                            spacing 24
                            text _("Text Speed") style "pref_row_label"
                            bar value Preference("text speed") style "pref_slider" yalign 0.5
                            text "[speed_label(_preferences.text_cps)]" style "pref_row_val"

                        hbox:
                            spacing 24
                            text _("Auto-Forward Time") style "pref_row_label"
                            bar value Preference("auto-forward time") style "pref_slider" yalign 0.5
                            text "[_preferences.afm_time:.1f]s" style "pref_row_val"

                    add Solid("#4f3e2f") xsize 960 ysize 1

                    ## Display Mode & Mute All
                    hbox:
                        spacing 24

                        text _("Display Mode") style "pref_row_label"

                        if renpy.variant("pc") or renpy.variant("web"):
                            hbox:
                                spacing 14
                                textbutton _("Window") style "pill_btn" action Preference("display", "window")
                                textbutton _("Fullscreen") style "pill_btn" action Preference("display", "fullscreen")
                                textbutton _("Compact") style "pill_btn" action Preference("display", 0.75)

                        textbutton _("Mute All") style "pill_btn" action Preference("all mute", "toggle")

            elif pref_tab == "visual":
                vbox:
                    spacing 34

                    text _("Display & Visual Settings") font gui.serif_italic_font size 36 color "#e8cda0"

                    if renpy.variant("pc") or renpy.variant("web"):
                        hbox:
                            spacing 24
                            text _("Display Mode") style "pref_row_label"
                            hbox:
                                spacing 16
                                textbutton _("Window (100%)") style "pill_btn" action Preference("display", "window")
                                textbutton _("Fullscreen") style "pill_btn" action Preference("display", "fullscreen")
                                textbutton _("Compact (75%)") style "pill_btn" action Preference("display", 0.75)

                    hbox:
                        spacing 24
                        text _("Transitions") style "pref_row_label"
                        hbox:
                            spacing 16
                            textbutton _("All Effects") style "pill_btn" action Preference("transitions", "all")
                            textbutton _("No Transitions") style "pill_btn" action Preference("transitions", "none")

                    hbox:
                        spacing 24
                        text _("High Contrast Text") style "pref_row_label"
                        textbutton _("Toggle High Contrast") style "pill_btn" action Preference("high contrast text", "toggle")

            elif pref_tab == "text":
                vbox:
                    spacing 32

                    text _("Text & Auto-Forward") font gui.serif_italic_font size 36 color "#e8cda0"

                    hbox:
                        spacing 24
                        text _("Text Speed") style "pref_row_label"
                        bar value Preference("text speed") style "pref_slider" yalign 0.5
                        text "[speed_label(_preferences.text_cps)]" style "pref_row_val"

                    hbox:
                        spacing 24
                        text _("Auto-Forward Time") style "pref_row_label"
                        bar value Preference("auto-forward time") style "pref_slider" yalign 0.5
                        text "[_preferences.afm_time:.1f]s" style "pref_row_val"

                    hbox:
                        spacing 24
                        text _("Auto-Forward Mode") style "pref_row_label"
                        hbox:
                            spacing 16
                            textbutton _("Toggle Auto") style "pill_btn" action Preference("auto-forward", "toggle")
                            textbutton _("After Click") style "pill_btn" action Preference("auto-forward after click", "toggle")

            elif pref_tab == "gameplay":
                vbox:
                    spacing 32

                    text _("Gameplay & Skipping") font gui.serif_italic_font size 36 color "#e8cda0"

                    hbox:
                        spacing 24
                        text _("Skip Unseen Text") style "pref_row_label"
                        textbutton _("Unseen Text") style "pill_btn" action Preference("skip", "toggle")

                    hbox:
                        spacing 24
                        text _("Skip After Choices") style "pref_row_label"
                        textbutton _("After Choices") style "pill_btn" action Preference("after choices", "toggle")

                    hbox:
                        spacing 24
                        text _("Emphasize Audio") style "pref_row_label"
                        textbutton _("Voice Priority") style "pill_btn" action Preference("emphasize audio", "toggle")

            elif pref_tab == "language":
                vbox:
                    spacing 30

                    text _("Bahasa / Language") font gui.serif_italic_font size 36 color "#e8cda0"

                    hbox:
                        spacing 20
                        textbutton _("Bahasa Indonesia (Aktif)") style "pill_btn" action SetField(persistent, "language_choice", "id")

                    text _("Naskah dan dialog utama gim ini disajikan dalam Bahasa Indonesia.") font gui.sans_font size 24 color "#c6b7a2"

    ## Bottom-right crumpled 11:11 sticky note
    add "gui/custom/sticky_note_1111.png" xalign 1.0 yalign 1.0 xoffset -42 yoffset -30

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")
    else:
        key "game_menu" action Return()


style pref_tab_btn is default
style pref_tab_text is default
style pref_row_label is default
style pref_row_val is default
style pref_slider is slider
style pill_btn is default
style pill_btn_text is default

style pref_tab_btn:
    xsize 304
    ysize 62
    padding (20, 8)
    idle_background None
    hover_background "gui/custom/tab_hover.png"
    selected_background "gui/custom/tab_active.png"

style pref_tab_text:
    font gui.serif_font
    size 26
    yalign 0.5

style pref_row_label:
    font gui.serif_font
    size 26
    color "#e8dccb"
    xsize 300
    yalign 0.5

style pref_row_val:
    font gui.sans_bold_font
    size 24
    color "#d8c6ae"
    xsize 120
    yalign 0.5

style pref_slider is slider:
    xsize 480

style pill_btn:
    xminimum 152
    ysize 48
    padding (22, 8)
    idle_background Frame("gui/custom/pill_idle.png", 12, 12)
    hover_background Frame("gui/custom/pill_hover.png", 12, 12)
    selected_background Frame("gui/custom/pill_active.png", 12, 12)

style pill_btn_text:
    font gui.serif_font
    size 22
    xalign 0.5
    yalign 0.5
    idle_color "#e2d4c0"
    hover_color "#fff4df"
    selected_color "#1b120b"


## Evidence & Gallery screen (Referensi Panel Kanan-Bawah) #####################

screen gallery():

    tag menu

    default gal_tab = "items"
    default selected_id = "kopi_americano"

    if main_menu:
        add gui.main_menu_background
    else:
        add gui.game_menu_background

    add "gui/custom/settings_bg_overlay.png"

    $ ev_items = [
        ("kopi_americano", _("Americano Panas"), "images/cg/item kopi_americano.png", _("Kopi hitam pekat tanpa gula kesukaan almarhum Kak Dimas yang selalu dipesan Arsen pukul 11:11.")),
        ("es_cokelat_boba", _("Es Cokelat Boba"), "images/cg/item es_cokelat_boba.png", _("Minuman favorit Nara yang dipesan setiap malam namun tak pernah diminum Arsen—kode bahwa Nara masih aman.")),
        ("potongan_kertas", _("Potongan Kertas"), "images/cg/item potongan_kertas.png", _("Sobekan catatan observasi Arsen yang menyatu dengan pesan darurat terakhir tulisan tangan Kak Dimas.")),
        ("arsip_lama", _("Map Arsip Lama"), "images/cg/item arsip_lama.png", _("Dokumen akta Kafe Eleven atas nama Dimas Pratama, foto Taman Kota, dan surat wasiat untuk Nara.")),
        ("cg_konfrontasi", _("Konfrontasi 11:11"), "images/cg/cg konfrontasi_1111 .jpg", _("Momen ketegangan di meja kasir saat Nara menuntut jawaban di balik catatan pengawasan Arsen.")),
        ("taman_1111", _("Taman Kota 11:11"), "images/bg/taman_kota_1111.jpg", _("Bangku kayu di bawah lampu jalan dan jam tua 11:11—tempat Dimas mengorbankan dirinya dua tahun lalu.")),
    ]

    $ end_items = [
        ("ending_good", _("Good Ending: Fajar di Balik 11:11"), "images/bg/cafe_pagi.jpg", _("Seluruh arsip dan kebenaran terungkap tuntas. Nara dan Arsen berdamai dengan masa lalu di bawah matahari pagi.")),
        ("ending_bittersweet", _("Bittersweet Ending: Sisa Bayangan"), "images/bg/cafe_hujan.jpg", _("Kebenaran terungkap, tetapi rasa takut dan jarak emosional masih menyisakan bayangan di malam hujan.")),
        ("ending_bad", _("Bad Ending: Terkunci di Pukul 11:11"), "images/bg/cafe_kursi_arsen.jpg", _("Paranoia membuat Nara mengusir pelindungnya sendiri, menyisakan kegelapan dan sosok asing di balik jendela.")),
    ]

    $ active_list = ev_items if gal_tab == "items" else end_items

    ## Top bar
    hbox:
        xpos 88
        ypos 48
        spacing 16
        add "gui/custom/icon_evidence.png" yalign 0.5
        text _("Evidence & Memories") font gui.serif_italic_font size 50 color "#f3eadc" yalign 0.5

    ## Tabs at top-center
    hbox:
        xalign 0.5
        ypos 58
        spacing 14

        textbutton _("Inventory & CG") style "pill_btn" action [SetScreenVariable("gal_tab", "items"), SetScreenVariable("selected_id", "kopi_americano")] selected (gal_tab == "items")
        textbutton _("Endings Archive") style "pill_btn" action [SetScreenVariable("gal_tab", "endings"), SetScreenVariable("selected_id", "ending_good")] selected (gal_tab == "endings")

    ## Close / Return button top-right
    textbutton _("Return") style "pill_btn" xpos 1832 xanchor 1.0 ypos 58 action Return()

    ## Main Board + Detail Panel
    hbox:
        xpos 88
        ypos 142
        spacing 32

        ## Left Parchment Evidence Board
        frame:
            background Frame("gui/custom/evidence_board.png", 18, 18)
            xsize 1040
            ysize 770
            padding (36, 36)

            grid (3 if gal_tab == "items" else 3) 2:
                xalign 0.5
                yalign 0.5
                spacing 24

                for eid, etitle, eimg, edesc in active_list:
                    $ is_unlocked = (eid in persistent.unlocked_endings) if gal_tab == "endings" else (eid in persistent.unlocked_evidence)
                    button:
                        xsize 296
                        ysize 320
                        padding (14, 14)
                        idle_background Frame("gui/custom/panel_glass.png", 24, 24)
                        hover_background Frame("gui/custom/tab_hover.png", 18, 18)
                        selected_background Frame("gui/custom/pill_active.png", 14, 14)
                        selected (selected_id == eid)
                        action SetScreenVariable("selected_id", eid)

                        vbox:
                            xfill True
                            yfill True
                            spacing 10

                            frame:
                                background Solid("#16110e")
                                xsize 268
                                ysize 210
                                padding (8, 8)
                                if is_unlocked:
                                    add Transform(eimg, xysize=(252, 194), fit="contain") align (0.5, 0.5)
                                else:
                                    text "?" font gui.serif_bold_italic_font size 72 color "#7e6b54" align (0.5, 0.5)

                            text (etitle if is_unlocked else _("Belum Terbuka")) font gui.serif_font size 21 color ("#1b120b" if selected_id == eid else "#e8dccb") xalign 0.5 text_align 0.5

        ## Right Detail Card
        frame:
            background Frame("gui/custom/panel_glass.png", 24, 24)
            xsize 672
            ysize 770
            padding (40, 40)

            $ sel_item = next((x for x in active_list if x[0] == selected_id), active_list[0])
            $ sel_unlocked = (sel_item[0] in persistent.unlocked_endings) if gal_tab == "endings" else (sel_item[0] in persistent.unlocked_evidence)

            vbox:
                spacing 24
                xfill True

                frame:
                    background Solid("#110d0b")
                    xsize 592
                    ysize 340
                    padding (16, 16)
                    if sel_unlocked:
                        add Transform(sel_item[2], xysize=(560, 308), fit="contain") align (0.5, 0.5)
                    else:
                        vbox:
                            align (0.5, 0.5)
                            spacing 8
                            text "?" font gui.serif_bold_italic_font size 96 color "#6a5945" xalign 0.5
                            text _("Mainkan cerita untuk membuka petunjuk ini.") font gui.sans_font size 20 color "#9c8b76" xalign 0.5

                text (sel_item[1] if sel_unlocked else _("Misteri Terkunci")) font gui.serif_italic_font size 36 color "#e8cda0"
                add Solid("#524130") xsize 592 ysize 1
                text (sel_item[3] if sel_unlocked else _("Temukan dan periksa objek atau selesaikan rute cerita terkait di dalam permainan untuk membuka arsip ini.")) font gui.sans_font size 24 color "#dfd2bf" line_spacing 6

    ## Bottom atmospheric quote
    text _("Some secrets are written in the smallest pieces.") xalign 0.5 yalign 1.0 yoffset -40 font gui.serif_italic_font size 25 color "#cbbba4"

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")
    else:
        key "game_menu" action Return()


## About screen ################################################################

screen about():

    tag menu

    use game_menu(_("About"), scroll="viewport"):

        style_prefix "about"

        vbox:
            spacing 16

            label "[config.name!t]"
            text _("Version [config.version!t]\n") color "#d2c2ac"

            if gui.about:
                text "[gui.about!t]\n" color "#e8dccb"

            text _("Made with {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only].\n\n[renpy.license!t]") color "#b3a38e" size 22


style about_label is gui_label
style about_label_text is gui_label_text
style about_text is gui_text

style about_label_text:
    size 38
    font gui.serif_italic_font
    color "#e8cda0"


## Load and Save screens #######################################################

screen save():
    tag menu
    use file_slots(_("Save"))

screen load():
    tag menu
    use file_slots(_("Load"))

screen file_slots(title):

    default page_name_value = FilePageNameInputValue(pattern=_("Page {}"), auto=_("Automatic saves"), quick=_("Quick saves"))

    use game_menu(title):

        fixed:
            order_reverse True

            button:
                style "page_label"
                key_events True
                xalign 0.5
                action page_name_value.Toggle()

                input:
                    style "page_label_text"
                    value page_name_value

            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"
                xalign 0.5
                yalign 0.48
                spacing 22

                for i in range(gui.file_slot_cols * gui.file_slot_rows):
                    $ slot = i + 1

                    button:
                        action FileAction(slot)

                        has vbox
                        spacing 6

                        add FileScreenshot(slot) xalign 0.5

                        text FileTime(slot, format=_("{#file_time}%d %b %Y, %H:%M"), empty=_("empty slot")):
                            style "slot_time_text"

                        text FileSaveName(slot):
                            style "slot_name_text"

                        key "save_delete" action FileDelete(slot)

            vbox:
                style_prefix "page"
                xalign 0.5
                yalign 1.0

                hbox:
                    xalign 0.5
                    spacing 6

                    textbutton _("<") action FilePagePrevious()
                    key "save_page_prev" action FilePagePrevious()

                    if config.has_autosave:
                        textbutton _("{#auto_page}A") action FilePage("auto")

                    if config.has_quicksave:
                        textbutton _("{#quick_page}Q") action FilePage("quick")

                    for page in range(1, 10):
                        textbutton "[page]" action FilePage(page)

                    textbutton _(">") action FilePageNext()
                    key "save_page_next" action FilePageNext()


style page_label is gui_label
style page_label_text is gui_label_text
style page_button is gui_button
style page_button_text is gui_button_text

style slot_button is gui_button
style slot_button_text is gui_button_text
style slot_time_text is slot_button_text
style slot_name_text is slot_button_text

style page_label:
    xpadding 40
    ypadding 4
    xalign 0.5

style page_label_text:
    textalign 0.5
    layout "subtitle"
    font gui.serif_italic_font
    size 32
    color "#e8cda0"
    hover_color "#fff4df"

style page_button:
    properties gui.button_properties("page_button")
    padding (14, 6)
    background None

style page_button_text:
    properties gui.text_properties("page_button")
    font gui.sans_bold_font
    size 24
    idle_color "#a69580"
    hover_color "#f6dfb8"
    selected_color "#e0be8a"

style slot_button:
    properties gui.button_properties("slot_button")
    idle_background Frame("gui/custom/slot_idle.png", 16, 16)
    hover_background Frame("gui/custom/slot_hover.png", 16, 16)
    selected_background Frame("gui/custom/slot_hover.png", 16, 16)

style slot_button_text:
    properties gui.text_properties("slot_button")
    font gui.sans_font
    size 19
    idle_color "#cfc1ae"
    hover_color "#fff4df"


## History screen ##############################################################

screen history():

    tag menu
    predict False

    use game_menu(_("History"), scroll=("vpgrid" if gui.history_height else "viewport"), yinitial=1.0, spacing=12):

        style_prefix "history"

        for h in _history_list:
            window:
                has fixed:
                    yfit True

                if h.who:
                    label h.who:
                        style "history_name"
                        substitute False
                        if "color" in h.who_args:
                            text_color h.who_args["color"]

                $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                text what:
                    substitute False

        if not _history_list:
            label _("The dialogue history is empty.")


define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art" }

style history_window is empty
style history_name is gui_label
style history_name_text is gui_label_text
style history_text is gui_text
style history_label is gui_label
style history_label_text is gui_label_text

style history_window:
    xfill True
    ysize 160

style history_name:
    xpos 10
    xanchor 0.0
    ypos 4
    xsize 220

style history_name_text:
    font gui.serif_font
    size 26
    textalign 0.0

style history_text:
    xpos 245
    ypos 6
    xanchor 0.0
    xsize 1020
    min_width 1020
    textalign 0.0
    font gui.sans_font
    size 26
    color "#ece1d0"
    layout "tex"

style history_label:
    xfill True

style history_label_text:
    xalign 0.5
    color "#c7b69e"


## Help screen #################################################################

screen help():

    tag menu
    default device = "keyboard"

    use game_menu(_("Help"), scroll="viewport"):

        style_prefix "help"

        vbox:
            spacing 20

            hbox:
                spacing 14
                textbutton _("Keyboard") style "pill_btn" action SetScreenVariable("device", "keyboard")
                textbutton _("Mouse") style "pill_btn" action SetScreenVariable("device", "mouse")
                if GamepadExists():
                    textbutton _("Gamepad") style "pill_btn" action SetScreenVariable("device", "gamepad")

            if device == "keyboard":
                use keyboard_help
            elif device == "mouse":
                use mouse_help
            elif device == "gamepad":
                use gamepad_help


screen keyboard_help():
    hbox:
        label _("Enter")
        text _("Advances dialogue and activates the interface.")
    hbox:
        label _("Space")
        text _("Advances dialogue without selecting choices.")
    hbox:
        label _("Arrow Keys")
        text _("Navigate the interface.")
    hbox:
        label _("Escape")
        text _("Accesses the game menu.")
    hbox:
        label _("Ctrl")
        text _("Skips dialogue while held down.")
    hbox:
        label _("Tab")
        text _("Toggles dialogue skipping.")
    hbox:
        label _("Page Up")
        text _("Rolls back to earlier dialogue.")
    hbox:
        label _("Page Down")
        text _("Rolls forward to later dialogue.")
    hbox:
        label "H"
        text _("Hides the user interface.")
    hbox:
        label "S"
        text _("Takes a screenshot.")


screen mouse_help():
    hbox:
        label _("Left Click")
        text _("Advances dialogue and activates the interface.")
    hbox:
        label _("Middle Click")
        text _("Hides the user interface.")
    hbox:
        label _("Right Click")
        text _("Accesses the game menu.")
    hbox:
        label _("Mouse Wheel Up")
        text _("Rolls back to earlier dialogue.")
    hbox:
        label _("Mouse Wheel Down")
        text _("Rolls forward to later dialogue.")


screen gamepad_help():
    hbox:
        label _("Right Trigger / A")
        text _("Advances dialogue and activates the interface.")
    hbox:
        label _("Left Trigger / LB")
        text _("Rolls back to earlier dialogue.")
    hbox:
        label _("Right Shoulder")
        text _("Rolls forward to later dialogue.")
    hbox:
        label _("D-Pad / Sticks")
        text _("Navigate the interface.")
    hbox:
        label _("Start / B")
        text _("Accesses the game menu.")
    textbutton _("Calibrate") style "pill_btn" action GamepadCalibrate()


style help_button is gui_button
style help_button_text is gui_button_text
style help_label is gui_label
style help_label_text is gui_label_text
style help_text is gui_text

style help_label:
    xsize 320
    right_padding 30

style help_label_text:
    font gui.serif_font
    size 26
    color "#e8cda0"
    xalign 1.0
    textalign 1.0

style help_text:
    font gui.sans_font
    size 26
    color "#e5d8c5"


################################################################################
## Additional screens
################################################################################

## Confirm screen ##############################################################

screen confirm(message, yes_action, no_action):

    modal True
    zorder 200
    style_prefix "confirm"

    add Solid("#0b0807c8")

    frame:
        background Frame("gui/custom/panel_glass.png", 24, 24)
        padding (64, 48)
        xalign 0.5
        yalign 0.5

        vbox:
            xalign 0.5
            yalign 0.5
            spacing 36

            label _(message):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 48

                textbutton _("Yes") style "pill_btn" action yes_action
                textbutton _("No") style "pill_btn" action no_action

    key "game_menu" action no_action


style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is pill_btn
style confirm_button_text is pill_btn_text

style confirm_prompt_text:
    textalign 0.5
    layout "subtitle"
    font gui.serif_font
    size 30
    color "#f2e7d5"


## Skip indicator screen #######################################################

screen skip_indicator():

    zorder 100
    style_prefix "skip"

    frame:
        background Frame("gui/custom/chapter_badge_bg.png", 16, 8, 60, 8)
        padding (20, 8, 48, 8)
        xalign 1.0
        ypos 18
        xoffset -24

        hbox:
            spacing 8
            text _("Skipping") font gui.serif_italic_font size 24 color "#f2e7d5"
            text "▸" at delayed_blink(0.0, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.2, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.4, 1.0) style "skip_triangle"


transform delayed_blink(delay, cycle):
    alpha .5
    pause delay
    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat


style skip_frame is empty
style skip_text is gui_text
style skip_triangle is skip_text

style skip_triangle:
    font "DejaVuSans.ttf"
    size 22
    color "#e0be8a"


## Notify screen ###############################################################

screen notify(message):

    zorder 100
    style_prefix "notify"

    frame at notify_appear:
        background Frame("gui/custom/chapter_badge_bg.png", 16, 8, 60, 8)
        padding (22, 10, 52, 10)
        xpos 26
        ypos 82
        text "[message!tq]" font gui.sans_font size 22 color "#f2e7d5"

    timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0
        linear .25 alpha 1.0
    on hide:
        linear .5 alpha 0.0


style notify_frame is empty
style notify_text is gui_text


## NVL & Bubble screens (Preserved for compatibility) ##########################

screen nvl(dialogue, items=None):

    window:
        style "nvl_window"

        has vbox:
            spacing gui.nvl_spacing

        if gui.nvl_height:
            vpgrid:
                cols 1
                yinitial 1.0
                use nvl_dialogue(dialogue)
        else:
            use nvl_dialogue(dialogue)

        for i in items:
            textbutton i.caption:
                action i.action
                style "nvl_button"

    add SideImage() xalign 0.0 yalign 1.0


screen nvl_dialogue(dialogue):

    for d in dialogue:
        window:
            id d.window_id

            fixed:
                yfit gui.nvl_height is None

                if d.who is not None:
                    text d.who:
                        id d.who_id

                text d.what:
                    id d.what_id


define config.nvl_list_length = gui.nvl_list_length

style nvl_window is default
style nvl_entry is default
style nvl_label is say_label
style nvl_dialogue is say_dialogue
style nvl_button is button
style nvl_button_text is button_text

style nvl_window:
    xfill True
    yfill True
    background Solid("#120e0ce6")
    padding gui.nvl_borders.padding

style nvl_entry:
    xfill True
    ysize gui.nvl_height

style nvl_label:
    xpos gui.nvl_name_xpos
    xanchor gui.nvl_name_xalign
    ypos gui.nvl_name_ypos
    yanchor 0.0
    xsize gui.nvl_name_width
    min_width gui.nvl_name_width
    textalign gui.nvl_name_xalign

style nvl_dialogue:
    xpos gui.nvl_text_xpos
    xanchor gui.nvl_text_xalign
    ypos gui.nvl_text_ypos
    xsize gui.nvl_text_width
    min_width gui.nvl_text_width
    textalign gui.nvl_text_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_thought:
    xpos gui.nvl_thought_xpos
    xanchor gui.nvl_thought_xalign
    ypos gui.nvl_thought_ypos
    xsize gui.nvl_thought_width
    min_width gui.nvl_thought_width
    textalign gui.nvl_thought_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_button:
    properties gui.button_properties("nvl_button")
    xpos gui.nvl_button_xpos
    xanchor gui.nvl_button_xalign

style nvl_button_text:
    properties gui.text_properties("nvl_button")


screen bubble(who, what):
    style_prefix "bubble"

    window:
        id "window"

        if who is not None:
            window:
                id "namebox"
                style "bubble_namebox"
                text who id "who"

        text what id "what"

        default ctc = None
        showif ctc:
            add ctc

style bubble_window is empty
style bubble_namebox is empty
style bubble_who is default
style bubble_what is default

style bubble_window:
    xpadding 30
    top_padding 5
    bottom_padding 5

style bubble_namebox:
    xalign 0.5

style bubble_who:
    xalign 0.5
    textalign 0.5
    color "#000"

style bubble_what:
    align (0.5, 0.5)
    text_align 0.5
    layout "subtitle"
    color "#000"

define bubble.frame = Frame("gui/bubble.png", 55, 55, 55, 95)
define bubble.thoughtframe = Frame("gui/thoughtbubble.png", 55, 55, 55, 55)

define bubble.properties = {
    "bottom_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=1),
        "window_bottom_padding" : 27,
    },
    "bottom_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=1),
        "window_bottom_padding" : 27,
    },
    "top_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=-1),
        "window_top_padding" : 27,
    },
    "top_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=-1),
        "window_top_padding" : 27,
    },
    "thought" : {
        "window_background" : bubble.thoughtframe,
    }
}

define bubble.expand_area = {
    "bottom_left" : (0, 0, 0, 22),
    "bottom_right" : (0, 0, 0, 22),
    "top_left" : (0, 22, 0, 0),
    "top_right" : (0, 22, 0, 0),
    "thought" : (0, 0, 0, 0),
}


################################################################################
## Mobile Variants
################################################################################

screen quick_menu():
    variant "touch"
    zorder 100

    if quick_menu:
        hbox:
            style "quick_menu"
            style_prefix "quick"
            textbutton _("Back") action Rollback()
            textbutton _("Skip") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Auto") action Preference("auto-forward", "toggle")
            textbutton _("Menu") action ShowMenu()
