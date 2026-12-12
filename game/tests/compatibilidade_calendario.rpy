# Copie este arquivo para 76dda90 e rode calendario_base. No jogo atual,
# rode calendario_carregado com o mesmo --savedir exclusivo.
testsuite calendario_base:
    enabled False
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 0
    testcase saude:
        $ chosen_job = "saude"
        run Jump("_scene_9_retorno_casa_sem2")
        pause until screen "im_parada"
        run FileSave("saude", page="calendario76", confirm=False)
        pause 0.3
        assert eval renpy.can_load("calendario76-saude")
    testcase startup:
        $ chosen_job = "startup"
        run Jump("st_03_casa_sem1")
        advance until "Sexta, 19h40"
        assert eval st_viu_duplicado
        run Jump("st_05_entrevista")
        advance until "O aquário do coworking"
        run FileSave("startup", page="calendario76", confirm=False)
        pause 0.3
        assert eval renpy.can_load("calendario76-startup")

testsuite calendario_carregado:
    enabled False
    setup:
        $ renpy._rw_calendario_pular = persistent.im_pular
    teardown:
        $ persistent.im_pular = renpy._rw_calendario_pular
        $ del renpy._rw_calendario_pular
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        $ persistent.im_pular = True
    testcase saude:
        run FileLoad("saude", page="calendario76", confirm=False)
        pause until eval renpy.get_screen("im_parada") or renpy.get_screen("agenda_virada")
        if screen "agenda_virada":
            click id "agenda_virada_comecar"
        pause until screen "im_parada"
        click id "im_parada_continuar"
        advance until "Quinta-feira da semana 3"
        assert eval "grupo de estudos" not in renpy.get_screen("say").scope["what"]
        assert eval not agenda_estado(3)["realizadas"] and renpy.showing("bg escritorio_interior_manha_ocupado")
    testcase startup:
        run FileLoad("startup", page="calendario76", confirm=False)
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until "O ônibus, o sinal caindo"
        assert eval st_viu_duplicado and not st_incidente_sabado
        assert eval "lanche de sexta" in renpy.get_screen("say").scope["what"]
