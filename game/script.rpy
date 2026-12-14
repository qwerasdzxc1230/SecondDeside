# ==============================================================================
# 1. VARIABLE INITIALIZATION & CHARACTERS
# ==============================================================================

define c_narr = Character(None)
define c_alex = Character("Алекс", color="#d0e4ff")
define c_sys = Character("Инструктор", color="#ffd27d")

default score = 0
default max_score = 100
default step_penalized = False
default cpr_had_error = False
default critical_errors = 0

transform alex_stage:
    xalign 0.5
    yalign 1.0
    zoom 0.65

init python:
    _ALEX_SPRITES = [
        "alex_pale",
        "alex_neutral",
        "alex_recovered",
        "alex_injured",
        "alex_choking",
        "alex_critical",
    ]
    renpy.music.register_channel("music", mixer="music", loop=True)

    def award_points(pts):
        global score
        score += pts
        if score < 0:
            score = 0

    def penalize_once(pts=5, critical=False):
        global step_penalized, critical_errors
        if not step_penalized:
            award_points(-pts)
            step_penalized = True
            if critical:
                critical_errors += 1

    def reset_episode():
        global score, step_penalized, cpr_had_error, critical_errors
        score = 0
        step_penalized = False
        cpr_had_error = False
        critical_errors = 0

    def play_sfx(path):
        if renpy.loadable(path):
            renpy.sound.play(path)

    def play_bgm(path="audio/bgm_main.mp3", fadein=1.5, loop=True, volume=0.5):
        renpy.music.set_volume(volume, channel="music")
        if renpy.music.get_playing(channel="music") != path:
            renpy.music.play(path, channel="music", fadein=fadein, loop=loop)

    def stop_bgm(fadeout=1.5):
        renpy.music.stop(channel="music", fadeout=fadeout)

    def show_alex_state(sprite_name, trans=alex_stage, transition=dissolve):
        for _sp in _ALEX_SPRITES:
            if _sp != sprite_name and renpy.showing(_sp):
                renpy.hide(_sp)
        renpy.show(sprite_name, at_list=[trans])
        if transition is not None and not renpy.is_init_phase():
            renpy.with_statement(transition)

    def restart_episode_now():
        renpy.call_in_new_context("start")

    _fallback_images = {
        "bg_hallway": Solid("#2b3340"),
        "bg_clinic": Solid("#243b35"),
        "bg_workshop": Solid("#3b2c2b"),
        "bg_dining": Solid("#293645"),
        "bg_gym": Solid("#22383a"),
        "alex_pale": Solid("#7b8fa6", xsize=420, ysize=780),
        "alex_neutral": Solid("#4a6fa5", xsize=420, ysize=780),
        "alex_recovered": Solid("#3e8e63", xsize=420, ysize=780),
        "alex_injured": Solid("#a84a4a", xsize=420, ysize=780),
        "alex_choking": Solid("#b87a3d", xsize=420, ysize=780),
        "alex_critical": Solid("#6b3f5d", xsize=420, ysize=780),
    }
    for _img_name, _img_disp in _fallback_images.items():
        if not renpy.has_image(_img_name):
            renpy.image(_img_name, _img_disp)

    for _bg in ["bg_hallway", "bg_clinic", "bg_workshop", "bg_dining", "bg_gym"]:
        if renpy.has_image(_bg):
            _disp = renpy.displayable(_bg)
            if _disp is not None and not isinstance(_disp, Solid):
                try:
                    renpy.image(_bg, im.Scale(_disp, config.screen_width, config.screen_height))
                except Exception:
                    pass


# ==============================================================================
# 2. SCENES & SELECTION MENUS (4 EXPANDED LEVELS + BRANCHING ENDINGS)
# ==============================================================================

label start:
    $ reset_episode()
    $ play_bgm("audio/bgm_main.mp3", fadein=1.5, loop=True, volume=0.5)
    show screen hud_score

    # ==========================================================================
    # LEVEL 1: FAINTING / HYPOGLYCEMIA / LOSS OF CONSCIOUSNESS (3 STEPS)
    # ==========================================================================
    scene bg_hallway with fade
    c_narr "Уровень 1. Обморок и потеря сознания.\nВы идёте по коридору учебного корпуса после тренировки."
    $ play_sfx("audio/thud.ogg")
    $ show_alex_state("alex_pale")
    c_alex "Ух... всё потемнело перед глазами... как будто сахар упал..."
    c_narr "Алекс медленно сползает по стене и теряет сознание. Вокруг собираются прохожие."

    # 4 options — correct is #3
    $ step_penalized = False
    label l1_step_1_choice:
        c_narr "Алекс без сознания, но дыхание ровное.\nЧто вы сделаете в первую очередь?"
        menu:
            "Приподнять ему голову и дать немного воды из бутылки, чтобы скорее освежился":
                $ penalize_once(5, critical=True)
                $ play_sfx("audio/buzz_err.ogg")
                c_sys "Неверно.\nПоить человека без сознания или в глубоком обмороке опасно: он может поперхнуться или вдохнуть воду."
                jump l1_step_1_choice

            "Энергично встряхнуть за плечи и похлопать по щекам, чтобы проверить реакцию":
                $ penalize_once(5, critical=False)
                $ play_sfx("audio/buzz_err.ogg")
                c_sys "Неверно.\nРезкая встряска травмоопасна и не улучшает кровоснабжение мозга при обмороке."
                jump l1_step_1_choice

            "Оставить лежать на спине, слегка приподнять ноги и проследить за дыханием":
                $ award_points(10)
                $ play_sfx("audio/chime_ok.ogg")
                jump l1_step_1_ok

            "Посадить спиной к стене на корточки, чтобы он не лежал на холодном полу":
                $ penalize_once(5, critical=False)
                $ play_sfx("audio/buzz_err.ogg")
                c_sys "Неверно.\nПоложение сидя или на корточках затрудняет приток крови к мозгу при обмороке."
                jump l1_step_1_choice

    label l1_step_1_ok:
        c_sys "Верно.\nГоризонтальное положение с приподнятыми ногами усиливает приток крови к мозгу, а поить без сознания нельзя."
        c_narr "Через минуту веки Алекса дрожат, он начинает приходить в себя, но выглядит бледным и растерянным."

    # 3 options — correct is #2
    $ step_penalized = False
    label l1_step_2_choice:
        c_narr "Прохожий тянет Алекса за руку, пытаясь быстро поднять на ноги.\nКак вы поступите?"
        menu:
            "Помочь побыстрее встать на ноги и сразу отвести в буфет за сладким чаем":
                $ penalize_once(5, critical=False)
                $ play_sfx("audio/buzz_err.ogg")
                c_sys "Неверно.\nРезкий подъём легко провоцирует повторный обморок, а питьё дают только при полном ясном сознании."
                jump l1_step_2_choice

            "Попросить не поднимать его сразу, расстегнуть воротник, дать приток воздуха и при необходимости вызвать скорую":
                $ award_points(10)
                $ play_sfx("audio/chime_ok.ogg")
                jump l1_step_2_ok

            "Оставить лежать в плотной толпе прохожих и самому сходить за аптечкой":
                $ penalize_once(5, critical=False)
                $ play_sfx("audio/buzz_err.ogg")
                c_sys "Неверно.\nОставлять пострадавшего без присмотра в душной толпе опасно: состояние может ухудшиться."
                jump l1_step_2_choice

    label l1_step_2_ok:
        c_sys "Верно.\nСвежий воздух, свободная одежда и отказ от резкого подъёма предотвращают повторное падение."
        scene bg_clinic with dissolve
        $ show_alex_state("alex_pale")
        c_narr "Вы перевели Алекса в прохладную комнату отдыха.\nСпустя несколько минут он дышит ровно и говорит связно."

    # 3 options — correct is #3
    $ step_penalized = False
    label l1_step_3_choice:
        c_narr "Алекс спрашивает, можно ли ему встать и идти домой одному.\nЧто вы ответите и сделаете?"
        menu:
            "Сказать, что обморок уже прошёл, и отпустить его домой одного без сопровождения":
                $ penalize_once(5, critical=False)
                $ play_sfx("audio/buzz_err.ogg")
                c_sys "Неверно.\nПосле обморока нужно убедиться в устойчивом состоянии и оценить тревожные симптомы, а не отпускать одного."
                jump l1_step_3_choice

            "Предложить сразу пройтись быстрым шагом по коридору, чтобы взбодриться":
                $ penalize_once(5, critical=False)
                $ play_sfx("audio/buzz_err.ogg")
                c_sys "Неверно.\nБыстрая ходьба сразу после обморока повышает риск повторного головокружения и падения."
                jump l1_step_3_choice

            "Сначала помочь сесть, затем медленно встать с опорой; при тревожных жалобах или повторном обмороке вызвать скорую":
                $ award_points(10)
                $ play_sfx("audio/chime_ok.ogg")
                jump l1_step_3_ok

    label l1_step_3_ok:
        c_sys "Верно.\nПостепенный переход из положения лёжа в сидячее и стоячее снижает риск резкого падения давления."
        $ show_alex_state("alex_recovered")
        c_alex "Спасибо, что не дал мне вскочить сразу и помог прийти в себя."

    # ==========================================================================
    # LEVEL 2: ARTERIAL BLEEDING (3 STEPS)
    # ==========================================================================
    scene bg_workshop with dissolve
    c_narr "Уровень 2. Артериальное кровотечение.\nВ мастерской соскользнул резак — Алекс глубоко поранил предплечье."
    $ play_sfx("audio/thud.ogg")
    $ show_alex_state("alex_injured")
    c_alex "Смотри... кровь бьёт фонтаном! Мне очень больно и кружится голова..."

    # 4 options — correct is #1
    $ step_penalized = False
    label l2_step_1_choice:
        c_narr "Кровь ярко-алая, пульсирует и быстро заливает пол.\nКаков главный приоритет прямо сейчас?"
        menu:
            "Немедленно остановить кровотечение: прижать сосуд и наложить жгут выше раны, ближе к туловищу":
                $ award_points(10)
                $ play_sfx("audio/chime_ok.ogg")
                jump l2_step_1_ok

            "Сначала тщательно промыть рану антисептиком и аккуратно наложить чистую повязку":
                $ penalize_once(5, critical=True)
                $ play_sfx("audio/buzz_err.ogg")
                c_sys "Неверно.\nПри артериальном кровотечении главная задача — остановить кровопотерю в первую секунду, а не обрабатывать рану."
                jump l2_step_1_choice

            "Сначала дать таблетку обезболивающего и подождать несколько минут, пока оно подействует":
                $ penalize_once(5, critical=True)
                $ play_sfx("audio/buzz_err.ogg")
                c_sys "Неверно.\nОбезболивающие не останавливают артериальное кровотечение; промедление опасно для жизни."
                jump l2_step_1_choice

            "Опустить предплечье вниз над раковиной, чтобы кровь стекала в одном месте":
                $ penalize_once(5, critical=True)
                $ play_sfx("audio/buzz_err.ogg")
                c_sys "Неверно.\nТерять время нельзя — нужно сразу переходить к остановке сильного кровотечения."
                jump l2_step_1_choice

    label l2_step_1_ok:
        c_sys "Верно.\nПри артериальном кровотечении остановка крови важнее антисептиков и обезболивания."
        c_narr "Вы туго наложили жгут выше раны и вызвали скорую.\nКровотечение почти прекратилось, но повязка слегка подкравливает."

    # 3 options — correct is #2
    $ step_penalized = False
    label l2_step_2_choice:
        c_narr "Вы заметили, что жгут наложен поверх толстого рукава, а время наложения ещё не записано.\nВаши действия?"
        menu:
            "Переложить жгут прямо поверх самой раны, чтобы плотнее прижать повреждённый участок":
                $ penalize_once(5, critical=False)
                $ play_sfx("audio/buzz_err.ogg")
                c_sys "Неверно.\nЖгут при артериальном кровотечении накладывается выше раны (ближе к телу), а не поверх самой раны."
                jump l2_step_2_choice

            "Зафиксировать точное время наложения жгута, проверить остановку кровотечения и не закрывать жгут плотной одеждой":
                $ award_points(10)
                $ play_sfx("audio/chime_ok.ogg")
                jump l2_step_2_ok

            "Снять или ослабить жгут на 10 минут для отдыха тканей, хотя скорая ещё не приехала":
                $ penalize_once(5, critical=True)
                $ play_sfx("audio/buzz_err.ogg")
                c_sys "Неверно.\nСамовольно ослаблять или снимать жгут до передачи пострадавшего медикам опасно возобновлением кровотечения."
                jump l2_step_2_choice

    label l2_step_2_ok:
        c_sys "Верно.\nФиксация времени наложения жгута и контроль его видимости помогают врачам избежать осложнений."
        $ show_alex_state("alex_neutral")
        c_alex "Кровь остановилась... скорая уже едет."

    # 3 options — correct is #3
    $ step_penalized = False
    label l2_step_3_choice:
        c_narr "Алекс дрожит и жалуется на сильную боль и слабость, пока вы ждёте бригаду.\nКак вы поступите?"
        menu:
            "Дать обезболивающее, чтобы ему было легче ждать приезда скорой помощи":
                $ penalize_once(5, critical=False)
                $ play_sfx("audio/buzz_err.ogg")
                c_sys "Неверно.\nПри тяжёлой травме и кровопотере давать лекарства без указания медиков не следует."
                jump l2_step_3_choice

            "Усадить на холодный пол и дать горячий кофе, чтобы согреть и взбодрить":
                $ penalize_once(5, critical=False)
                $ play_sfx("audio/buzz_err.ogg")
                c_sys "Неверно.\nПереохлаждение и самовольное питьё при кровопотере и травме не подходят."
                jump l2_step_3_choice

            "Уложить Алекса, укрыть от холода, следить за дыханием и сознанием, но не давать питьё и таблетки до осмотра врачей":
                $ award_points(10)
                $ play_sfx("audio/chime_ok.ogg")
                jump l2_step_3_ok

    label l2_step_3_ok:
        c_sys "Верно.\nПоддержка тепла, контроль состояния и отказ от самовольных лекарств и питья — безопасная тактика."
        $ show_alex_state("alex_recovered")
        c_alex "Ты вовремя остановил кровь. Спасибо!"

    # ==========================================================================
    # LEVEL 3: CHOKING / FOREIGN BODY IN AIRWAY (2 STEPS)
    # ==========================================================================
    scene bg_dining with dissolve
    c_narr "Уровень 3. Попадание инородного тела в дыхательные пути.\nВ обеденном зале Алекс резко поперхнулся."
    $ play_sfx("audio/thud.ogg")
    $ show_alex_state("alex_choking")
    c_alex "Кх-кх... застряло... не могу вдохнуть..."

    # 4 options — correct is #4
    $ step_penalized = False
    label l3_step_1_choice:
        c_narr "Сначала Алекс громко кашляет, но затем кашель стихает — он хватает себя за горло, не может говорить и задыхается.\nЧто делать?"
        menu:
            "Начать делать непрямой массаж сердца, пока пострадавший стоит в сознании":
                $ penalize_once(5, critical=False)
                $ play_sfx("audio/buzz_err.ogg")
                c_sys "Неверно.\nПри удушье инородным телом применяются удары между лопаток и приём Геймлиха, а не массаж сердца стоя."
                jump l3_step_1_choice

            "Дать кусок хлеба или стакан воды, чтобы протолкнуть застрявший предмет глубже":
                $ penalize_once(5, critical=True)
                $ play_sfx("audio/buzz_err.ogg")
                c_sys "Неверно.\nЕда и жидкость при закупорке дыхательных путей могут ещё сильнее перекрыть проход воздуха."
                jump l3_step_1_choice

            "Сильно запрокинуть голову назад и попросить сделать глубокий вдох через нос":
                $ penalize_once(5, critical=False)
                $ play_sfx("audio/buzz_err.ogg")
                c_sys "Неверно.\nПри полной закупорке дыхательных путей глубокий вдох невозможен и не устраняет препятствие."
                jump l3_step_1_choice

            "Различать состояние: при эффективном кашле побуждать кашлять (и при нужде бить между лопаток), а при полной закупорке — применить приём Геймлиха":
                $ award_points(10)
                $ play_sfx("audio/chime_ok.ogg")
                jump l3_step_1_ok

    label l3_step_1_ok:
        c_sys "Верно.\nКлючевой навык при удушье — отличать сохраняющийся кашель от полной закупорки и применять приём Геймлиха."
        c_narr "После толчков в живот инородный предмет вылетает.\nАлекс тяжело дышит, но кашляет уже свободно."

    # 3 options — correct is #2
    $ step_penalized = False
    label l3_step_2_choice:
        c_narr "Предмет вышел, но горло у Алекса саднит, а сам он напуган.\nЧто важно сделать дальше?"
        menu:
            "Сразу предложить быстро доесть остатки обеда, чтобы закрепить результат":
                $ penalize_once(5, critical=False)
                $ play_sfx("audio/buzz_err.ogg")
                c_sys "Неверно.\nПосле эпизода удушья дыхательные пути и слизистая раздражены — торопить с едой нельзя."
                jump l3_step_2_choice

            "Убедиться, что дыхание восстановилось, дать отдохнуть и обратиться к врачу при боли, хрипоте или кашле":
                $ award_points(10)
                $ play_sfx("audio/chime_ok.ogg")
                jump l3_step_2_ok

            "Сразу дать стакан газировки, чтобы успокоить раздражённое горло":
                $ penalize_once(5, critical=False)
                $ play_sfx("audio/buzz_err.ogg")
                c_sys "Неверно.\nСначала нужно дать пострадавшему спокойно восстановить дыхание и отдохнуть."
                jump l3_step_2_choice

    label l3_step_2_ok:
        c_sys "Верно.\nПроверка свободного дыхания, отдых и контроль симптомов завершают помощь при удушье."
        $ show_alex_state("alex_recovered")
        c_alex "Фух... воздух пошёл! Спасибо, что среагировал сразу."

    # ==========================================================================
    # LEVEL 4: CARDIOPULMONARY RESUSCITATION / CPR (2 STEPS + BRANCHING END)
    # ==========================================================================
    scene bg_gym with dissolve
    c_narr "Уровень 4. Сердечно-лёгочная реанимация (СЛР).\nВ спортзале Алекс внезапно рухнул на мат без сознания."
    $ play_sfx("audio/thud.ogg")
    $ show_alex_state("alex_pale")
    c_narr "Вы встряхиваете его за плечи и громко обращаетесь — ответа нет. Дыхание отсутствует."

    # 4 options — correct is #2
    $ step_penalized = False
    label l4_step_1_choice:
        c_narr "Пострадавший без сознания и не дышит.\nС чего начинается базовый алгоритм спасения жизни?"
        menu:
            "Ограничиться двумя слабыми нажатиями на грудь и сразу прекратить попытки":
                $ penalize_once(5, critical=True)
                $ cpr_had_error = True
                $ play_sfx("audio/buzz_err.ogg")
                c_sys "Неверно.\nБазовый алгоритм включает вызов экстренных служб, проверку пульса и циклы из 30 компрессий и 2 вдохов."
                jump l4_step_1_choice

            "Вызвать экстренные службы, проверить пульс и признаки жизни и начать СЛР в ритме 30 компрессий и 2 вдохов":
                $ award_points(10)
                $ play_sfx("audio/chime_ok.ogg")
                jump l4_step_1_ok

            "Подождать пару минут без вызова помощи и просто побрызгать водой на лицо":
                $ penalize_once(5, critical=True)
                $ cpr_had_error = True
                $ play_sfx("audio/buzz_err.ogg")
                c_sys "Неверно.\nПри остановке дыхания нельзя терять время: нужно срочно вызвать помощь, проверить пульс и начать СЛР."
                jump l4_step_1_choice

            "Повернуть на бок и ждать 5 минут, не проверяя дыхание, пульс и не вызывая помощь":
                $ penalize_once(5, critical=True)
                $ cpr_had_error = True
                $ play_sfx("audio/buzz_err.ogg")
                c_sys "Неверно.\nПри отсутствии дыхания и пульса промедление и отказ от СЛР критически опасны."
                jump l4_step_1_choice

    label l4_step_1_ok:
        c_sys "Верно.\nВызов экстренных служб, проверка пульса и циклы 30 компрессий на 2 вдоха — основа спасения жизни."
        c_narr "Вы продолжаете циклы компрессий и вдохов до прибытия помощи и автоматического наружного дефибриллятора (АНД)."

    # 3 options — correct is #1
    $ step_penalized = False
    label l4_step_2_choice:
        c_narr "Рядом принесли АНД и готовы сменить вас на компрессиях.\nКак вы координируете действия?"
        menu:
            "Продолжать циклы 30:2 без долгих пауз, быстро сменяться на компрессиях и следовать подсказкам до приезда медиков":
                $ award_points(10)
                $ play_sfx("audio/chime_ok.ogg")
                jump l4_step_2_ok

            "Прекратить реанимацию и отойти, как только услышали сирену где-то вдалеке":
                $ penalize_once(5, critical=True)
                $ cpr_had_error = True
                $ play_sfx("audio/buzz_err.ogg")
                c_sys "Неверно.\nРеанимационные действия продолжаются до прибытия бригады или появления чётких признаков жизни."
                jump l4_step_2_choice

            "Сделать перерыв на 3 минуты, чтобы отдохнуть, пока готовят и подключают прибор":
                $ penalize_once(5, critical=True)
                $ cpr_had_error = True
                $ play_sfx("audio/buzz_err.ogg")
                c_sys "Неверно.\nДолгие паузы в компрессиях снижают эффективность реанимации."
                jump l4_step_2_choice

    label l4_step_2_ok:
        if critical_errors >= 2 or cpr_had_error:
            jump ending_critical_review
        elif score >= 80:
            jump ending_exemplary
        else:
            jump ending_mixed

    # ==========================================================================
    # 3. ENDING BRANCHES & FINAL RESULTS SCREEN
    # ==========================================================================

    label ending_exemplary:
        c_sys "Образцовый результат.\nВы действовали последовательно, безопасно и без критических ошибок."
        $ show_alex_state("alex_recovered")
        c_alex "Помощь уже на месте — спасибо за чёткие и слаженные действия!"
        jump show_final_results

    label ending_mixed:
        c_sys "Этап завершён.\nВ ходе сценария были мелкие промахи — разберите объяснения инструктора и закрепите шаги."
        $ show_alex_state("alex_neutral")
        c_alex "Спасибо, что помог дождаться врачей, но некоторые моменты стоило сделать увереннее."
        jump show_final_results

    label ending_critical_review:
        $ show_alex_state("alex_critical")
        c_sys "Концовка «Критический разбор».\nДопущены критические ошибки или сбои в алгоритме СЛР. В реальной экстренной ситуации такие задержки опасны."
        c_narr "Инструктор останавливает симуляцию, чтобы разобрать ключевые правила:\n• нельзя поить без сознания;\n• при артериальном кровотечении сначала останавливают кровь;\n• при удушье различают кашель и приём Геймлиха;\n• при СЛР вызывают помощь, проверяют пульс и работают в ритме 30:2."
        jump show_final_results

    label show_final_results:
        hide screen hud_score
        $ stop_bgm(fadeout=1.0)
        call screen episode_results(final_score=score, total_possible=max_score)
        return


## Live score HUD shown during gameplay.
screen hud_score():
    zorder 100
    frame:
        xalign 0.98
        yalign 0.03
        padding (18, 10)
        background "#18202ce6"
        text "Очки: [score] / [max_score]" size 24 color "#ffffff"


## End-of-episode evaluation and restart screen.
screen episode_results(final_score=0, total_possible=100):
    modal True

    $ pct = (final_score * 100) // total_possible if total_possible > 0 else 0
    if pct >= 80:
        $ rating = "Отлично"
        $ rating_color = "#5cd68d"
    elif pct >= 50:
        $ rating = "Хорошо"
        $ rating_color = "#ffd27d"
    else:
        $ rating = "Нужно повторить"
        $ rating_color = "#ff7b7b"

    add "#10161fe6"

    frame:
        xalign 0.5
        yalign 0.5
        padding (48, 40)
        background "#1b2432"

        vbox:
            spacing 18
            xalign 0.5

            label _("Эпизод завершён") xalign 0.5
            text "Итоговый счёт: [final_score] / [total_possible] ([pct]%)" size 32 xalign 0.5 color "#ffffff"
            text "Оценка: [rating]" size 36 bold True xalign 0.5 color rating_color

            null height 10

            textbutton _("Играть снова"):
                xalign 0.5
                padding (36, 16)
                action [Hide("episode_results"), Function(restart_episode_now)]