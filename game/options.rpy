init offset = -1

define config.name = _("Seconds Decide")
define gui.show_name = False
define config.version = "1.0"

define gui.about = _p("""
Автор: Давид Белоцерковский
""")

define build.name = "SecondsDecide"
define config.has_sound = True
define config.has_music = True
define config.has_voice = True
define config.enter_transition = dissolve
define config.exit_transition = dissolve
define config.intra_transition = dissolve
define config.after_load_transition = None
define config.end_game_transition = None
define config.window = "auto"
define config.window_show_transition = Dissolve(.2)
define config.window_hide_transition = Dissolve(.2)