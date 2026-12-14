init offset = -2

init python:
    gui.init(1920, 1080)

define config.check_conflicting_properties = True

define gui.accent_color = '#99ccff'
define gui.idle_color = '#888888'
define gui.idle_small_color = '#aaaaaa'
define gui.hover_color = '#c1e0ff'
define gui.selected_color = '#ffffff'
define gui.insensitive_color = '#8888887f'
define gui.muted_color = '#3d5166'
define gui.hover_muted_color = '#5b7a99'
define gui.text_color = '#ffffff'
define gui.interface_text_color = '#ffffff'

define gui.text_font = "DejaVuSans.ttf"
define gui.name_text_font = "DejaVuSans.ttf"
define gui.interface_text_font = "DejaVuSans.ttf"

define gui.text_size = 33
define gui.name_text_size = 45
define gui.interface_text_size = 33
define gui.label_text_size = 36
define gui.notify_text_size = 24
define gui.title_text_size = 75

define gui.main_menu_background = "gui/main_menu.png"
define gui.game_menu_background = Solid("#0b1420f2")

define gui.textbox_height = 278
define gui.textbox_yalign = 1.0

define gui.name_xpos = 360
define gui.name_ypos = 0
define gui.name_xalign = 0.0
define gui.namebox_width = None
define gui.namebox_height = None
define gui.namebox_borders = Borders(5, 5, 5, 5)
define gui.namebox_tile = False

define gui.dialogue_xpos = 402
define gui.dialogue_ypos = 75
define gui.dialogue_width = 1116
define gui.dialogue_text_xalign = 0.0

define gui.button_width = None
define gui.button_height = None
define gui.button_borders = Borders(6, 6, 6, 6)
define gui.button_tile = False
define gui.button_text_font = gui.interface_text_font
define gui.button_text_size = gui.interface_text_size
define gui.button_text_idle_color = gui.idle_color
define gui.button_text_hover_color = gui.hover_color
define gui.button_text_selected_color = gui.selected_color
define gui.button_text_insensitive_color = gui.insensitive_color
define gui.button_text_xalign = 0.0

define gui.radio_button_borders = Borders(27, 6, 6, 6)
define gui.check_button_borders = Borders(27, 6, 6, 6)
define gui.confirm_button_text_xalign = 0.5
define gui.page_button_borders = Borders(15, 6, 15, 6)
define gui.quick_button_borders = Borders(10, 6, 10, 6)
define gui.quick_button_text_xalign = 0.5

define gui.bar_size = 38
define gui.scrollbar_size = 18
define gui.slider_size = 38

define gui.bar_borders = Borders(6, 6, 6, 6)
define gui.vbar_borders = Borders(6, 6, 6, 6)
define gui.scrollbar_borders = Borders(6, 6, 6, 6)
define gui.vscrollbar_borders = Borders(6, 6, 6, 6)
define gui.slider_borders = Borders(6, 6, 6, 6)
define gui.vslider_borders = Borders(6, 6, 6, 6)

define gui.bar_tile = False
define gui.vbar_tile = False
define gui.scrollbar_tile = False
define gui.vscrollbar_tile = False
define gui.slider_tile = False
define gui.vslider_tile = False

define gui.frame_borders = Borders(6, 6, 6, 6)
define gui.frame_tile = False

define gui.confirm_frame_borders = Borders(60, 60, 60, 60)
define gui.confirm_prompt_width = 500

define gui.navigation_xpos = 60
define gui.navigation_spacing = 6
define gui.pref_spacing = 15
define gui.pref_button_spacing = 6

define gui.history_height = 210
define gui.history_spacing = 15
define gui.history_name_xpos = 240
define gui.history_name_ypos = 0
define gui.history_name_width = 210
define gui.history_name_xalign = 1.0
define gui.history_text_xpos = 270
define gui.history_text_ypos = 3
define gui.history_text_width = 1140
define gui.history_text_xalign = 0.0

define gui.file_slot_cols = 3
define gui.file_slot_rows = 2
define gui.slot_spacing = 15
define gui.page_spacing = 6

define gui.unscrollable = "hide"

define gui.show_name = False

define gui.about = _p("""
ТИТРЫ

Автор: Давид Белоцерковский
Сценарист: Давид Белоцерковский
Автор идеи: Давид Белоцерковский
Геймдизайнер: Давид Белоцерковский
""")