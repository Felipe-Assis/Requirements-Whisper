label rw_localidades_finais_mapa:
    call screen im_mapa(im_semana_atual)
    if isinstance(_return, (tuple, list)) and _return[0] == "visitar":
        call im_visitar(im_semana_atual, _return[1])
        call screen im_interior(im_semana_atual)
    "Retorno da visita comum."
    return

label rw_localidades_finais_rollback:
    $ im_mostrar_local({"poi": "favor_cine_foyer"})
    "Foyer com programa."
    $ im_mostrar_local({"poi": "favor_aterro"})
    "Abrigo sem programa do cinema."
    return

testsuite localidades_finais:
    enabled False
    setup:
        $ _test.timeout = 25
    teardown:
        $ _test.timeout = 45
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ cg_retirar(False, False)
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 0
        $ player_name = "Ana"
        $ chosen_job = "saude"
        $ inventory_enabled = True
        $ item_notebook = True
        $ favores_dados = {}
        $ favores_aceitos = {}
        $ favores_itens = {}
        $ im_iniciar(3)
        $ im_minutos = 240
        $ set_time(14, 0)
        $ hud_avisos_limpar()
        $ persistent.im_mapa_lista = False

    testcase foyer_por_mapa:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter maior = [False, True]
        $ chosen_job = rota
        $ im_iniciar(3)
        $ im_minutos = 240
        $ set_time(14, 0)
        $ persistent.texto_maior = maior
        $ rw_lf_antes = im_minutos
        run Jump("rw_localidades_finais_mapa")
        pause until screen "im_mapa"
        # Texto maior não força a lista; ela só abre por escolha da pessoa.
        assert eval not renpy.get_screen("im_mapa").scope["lista"]
        screenshot rw_insp.cap("localidades_mapa_" + rota, maior)
        click id "im_lugar_cineclube"
        click id "im_entrar_favor_cine_foyer"
        pause until screen "cenario_endereco"
        keysym "K_RETURN"
        pause until screen "im_interior"
        assert eval im_local == "favor_cine_foyer"
        assert eval renpy.showing("celina") and renpy.showing("foyer_cartaz")
        assert eval im_minutos < rw_lf_antes
        assert eval not favor_estado("cineclube")["concluido"]
        pause .4
        screenshot rw_insp.cap("localidades_foyer_" + rota, maior)
        run FileSave("rw_localidades_foyer", confirm=False)
        pause .2
        $ rw_lf_depois = im_minutos
        $ favor_iniciar("cineclube")
        $ renpy.restart_interaction()
        click id "favor_explorar_entrada"
        pause until screen "favor_explorar"
        screenshot rw_insp.cap("localidades_foyer_objetos_" + rota, maior)
        keysym "K_ESCAPE"
        pause until screen "im_interior"
        assert eval im_minutos == rw_lf_depois
        run FileLoad("rw_localidades_foyer", confirm=False)
        pause until screen "im_interior"
        assert eval renpy.showing("celina")
        keysym "K_ESCAPE"
        pause until screen "say"

    testcase abrigo_antes_depois:
        parameter hora = [14, 19]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ set_time(hora, 0)
        $ im_local = "favor_aterro"
        assert eval "exposicao" not in im_poi_bg(im_local, 3)
        $ favor_iniciar("varal_chuva")
        $ favor_escolher("varal_chuva", "composicao", "rodizio")
        $ favor_escolher("varal_chuva", "etapa_posterior", "troca_realizada")
        $ favor_concluir("varal_chuva", "montagem_confirmada")
        assert eval ("exposicao" in im_poi_bg(im_local, 3)) == (hora == 14)
        $ im_mostrar_local({"poi": im_local})
        assert eval rw_audio_resolve("bg " + im_poi_bg(im_local, 3), "saude", "") is not None
        run Show("im_interior", semana=3)
        pause .4
        screenshot rw_insp.cap("localidades_abrigo_" + str(hora), maior)
        run Hide("im_interior")
        $ im_mostrar_local({"poi": "favor_cine_foyer"})
        assert eval renpy.showing("celina") and renpy.showing("foyer_cartaz")

    testcase retorno_rollback:
        run Jump("rw_localidades_finais_rollback")
        pause until "Foyer com programa."
        assert eval renpy.showing("celina") and renpy.showing("foyer_cartaz")
        advance
        pause until "Abrigo sem programa"
        assert not eval renpy.showing("celina") or renpy.showing("foyer_cartaz")
        run Rollback()
        pause until "Foyer com programa."
        assert eval renpy.showing("celina") and renpy.showing("foyer_cartaz")
        assert eval rw_audio_resolve("bg favor_cine_foyer", "saude", "") is not None
