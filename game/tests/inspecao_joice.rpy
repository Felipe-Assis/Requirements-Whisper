label rw_joice_retrato:
    scene expression rw_joice_bg
    show expression ("joice " + rw_joice_attr) as joice at center_zoom
    joice "Trouxe o primeiro desenho e a versão que fiz depois. Quero te mostrar uma coisa que mudou."
    return

testsuite inspecao_joice:
    enabled False
    before testcase:
        python hide:
            renpy._rw_joice_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.im_mapa_lista)
            persistent.texto_maior = True
            _preferences.text_cps = 0
            _preferences.transitions = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ player_name = "Ana"
        $ chosen_job = "startup"
        $ set_time(15, 0)
        $ renpy.scene()
        $ renpy.show("bg joice_casa_tarde")

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.im_mapa_lista = renpy._rw_joice_prefs
            del renpy._rw_joice_prefs

    testcase cinco_figurinos_em_cena:
        parameter roupa = ["campus", "casa", "passeio", "chuva", "celebracao"]
        parameter estado = ["neutral", "thinking", "positive"]
        $ rw_joice_attr = roupa + "_" + estado
        $ rw_joice_bg = "bg joice_casa_" + ("chuva" if roupa == "chuva" else "noite" if roupa == "celebracao" else "tarde")
        $ set_time(19 if roupa == "celebracao" else 15, 0)
        run Jump("rw_joice_retrato")
        pause until eval renpy.showing("joice")
        pause 0.25
        screenshot rw_insp.cap("joice_" + rw_joice_attr, True)

    testcase caderno_visual:
        run Call("rw_teste_joice_caderno")
        pause until screen "joice_caderno"
        screenshot rw_insp.cap("joice_caderno", True)
        keysym "K_PAGEDOWN"
        pause 0.2
        screenshot rw_insp.cap("joice_caderno_legenda", True)
        keysym "K_ESCAPE"

    testcase folhas_da_faculdade:
        parameter tema = ["hierarquia", "criterio", "capacidade"]
        $ universidade_iniciar(tema)
        $ universidade_modo("exemplo")
        run Show("universidade_aula")
        pause until screen "universidade_aula"
        screenshot rw_insp.cap("faculdade_" + tema, True)
        if eval tema == "capacidade":
            click id "uni_cartao_feedback"
            assert eval universidade_minutos_selecionados() == 105
            screenshot rw_insp.cap("faculdade_capacidade_excedente", True)
        keysym "K_ESCAPE"

    testcase casa_no_mapa:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter hora = [9, 15, 19]
        $ chosen_job = rota
        $ persistent.texto_maior = False
        $ persistent.im_mapa_lista = False
        $ joice_apresentar()
        $ joice_convite_casa = True
        $ im_iniciar(3)
        $ set_time(hora, 0)
        $ im_local = "joice_casa"
        $ renpy.hide_screen("notify")
        run Show("im_mapa", semana=3)
        pause until screen "im_mapa"
        screenshot rw_insp.cap("mapa_casa_joice_" + rota + "_" + str(hora) + "h")

    testcase previa_compartilhada:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter maior = [False, True]
        $ chosen_job = rota
        $ persistent.texto_maior = maior
        $ joice_conhecida = True
        $ im_semana_atual = 6
        if eval rota == "saude":
            $ sa_cadastro_aberta = True
            $ sa_cadastro_ensaiar("nome_ausente")
        elif eval rota == "startup":
            $ st_gastos_iniciar()
            $ st_interface_ordem = ["acoes", "lancamentos", "total"]
        else:
            $ co_farol_iniciar()
        run Jump("rw_joice_previa_ui")
        advance until screen "joice_previa_projeto"
        pause 0.25
        screenshot rw_insp.cap("joice_previa_" + rota, maior)
        keysym "K_ESCAPE"
        advance until "A prévia voltou à conversa."
        assert eval rw_joice_previa_mostrou is False

    testcase aviso_no_hud:
        $ inventory_enabled = True
        $ joice_conhecida = True
        $ contato_joice = True
        $ rw_joice_attr = "casa_positive"
        $ rw_joice_bg = "bg joice_casa_tarde"
        run Jump("rw_joice_retrato")
        pause until eval renpy.get_say_image_tag() == "joice"
        run Function(renpy.notify, "Joice guardou esta revisão na conversa.")
        pause 0.2
        screenshot rw_insp.cap("joice_aviso_hud", True)
