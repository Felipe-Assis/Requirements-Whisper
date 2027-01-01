label rw_retorno_continuidade(rota, semana):
    if rota == "saude":
        if semana == 1:
            call scene_4_retorno_casa
        else:
            call scene_9_retorno_casa_sem2
    elif rota == "startup":
        if semana == 1:
            call st_03_casa_sem1
        else:
            call st_08_casa_sem2
    else:
        if semana == 1:
            call co_03_casa_sem1
        else:
            call co_08_casa_sem2
    return

label rw_inter_pulada(semana):
    call im_intermissao(semana)
    "Intermissão pulada concluída."
    return

label rw_retorno_legado_preparado(rota, semana):
    $ chosen_job = rota
    $ im_iniciar(semana)
    $ im_encerrar(semana)
    $ im_blocos = {}
    $ set_time(20, 0)
    $ rw_legado_hora = (game_hour, game_minute)
    call rw_retorno_continuidade(rota, semana)
    return

label rw_export_saude1:
    call rw_retorno_legado_preparado("saude", 1)
    return
label rw_export_saude2:
    call rw_retorno_legado_preparado("saude", 2)
    return
label rw_export_startup1:
    call rw_retorno_legado_preparado("startup", 1)
    return
label rw_export_startup2:
    call rw_retorno_legado_preparado("startup", 2)
    return
label rw_export_corporativo1:
    call rw_retorno_legado_preparado("corporativo", 1)
    return
label rw_export_corporativo2:
    call rw_retorno_legado_preparado("corporativo", 2)
    return

testsuite retornos_continuidade:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
        $ renpy._rw_ret_prefs = (persistent.im_pular, persistent.texto_maior, _preferences.transitions, _preferences.text_cps, persistent.vida_movimento)
        $ renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        # O momento da semana 2 tem suíte própria (temas_restantes).
        $ momentos_vistos = ["numero"]
        $ persistent.texto_maior = False
        $ _preferences.text_cps = 0

    after testcase:
        run Function(rw_ft_restaurar_fontes)
        $ persistent.im_pular, persistent.texto_maior, _preferences.transitions, _preferences.text_cps, persistent.vida_movimento = renpy._rw_ret_prefs

    testcase pular_ainda_apresenta_uma_volta:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter semana = [1, 2]
        parameter preferencia = [False, True]
        $ chosen_job = rota
        $ persistent.im_pular = preferencia
        $ _preferences.transitions = 0
        $ cenarios_fachadas_vistas = []
        $ rw_retorno_telas = len(IM_DIAG.telas)
        run Call("rw_inter_pulada", semana)
        if eval not preferencia:
            pause until screen "im_abertura_cartao"
            pause 0.2
            click id "im_pular"
        advance until "Intermissão pulada concluída."
        assert eval any(lugar == "republica" for lugar, periodo in cenarios_fachadas_vistas)
        assert eval IM_DIAG.telas[rw_retorno_telas:] == ["cartao"]
        assert eval im_retorno_apresentado(semana)
        assert eval im_registro_semana(semana)["pulada"]

    # A chegada mostrava a fachada de dia e a fala seguinte já marcava 19h10 no relógio.
    testcase fachada_anoitece_com_o_relogio:
        parameter semana = [1, 2]
        $ chosen_job = "saude"
        $ persistent.im_pular = True
        $ _preferences.transitions = 0
        $ set_time(16, 0)
        $ rw_ret_fala = {1: "O caminho para casa passa", 2: "Na volta, você relembrou"}[semana]
        run Call("rw_retorno_continuidade", "saude", semana)
        advance until eval renpy.get_screen("say") and rw_ret_fala in (renpy.last_say().what or "")
        $ rw_ret_bg = " ".join(renpy.get_attributes("bg") or ())
        assert eval (game_hour, game_minute) >= (19, 10)
        assert eval rw_ret_bg.startswith("republica_exterior_noite") or "noite" in CIDADE_PLANOS[rw_ret_bg.replace("cidade_", "", 1)]["luz"]

    testcase startup_mensagem_sinal_antes_da_fala:
        $ chosen_job = "startup"
        $ st_viu_duplicado = True
        run Call("st_03_casa_sem1.chegou")
        advance until screen "av_documento_tela"
        keysym "K_ESCAPE"
        advance until "Embaixo, você cola a anotação"
        keysym "K_RETURN"
        pause until screen "mensagem_recebida_aviso"
        assert eval mensagem_remota_corrente == "st_mentora"
        advance until "Primeira semana fechada"
        assert eval mensagem_remota_corrente == "st_mentora"

    testcase indicador_mudanca_de_dia:
        parameter movimentos = [False, True]
        $ persistent.vida_movimento = movimentos
        $ _preferences.transitions = 2 if movimentos else 0
        run Call("im_indicador_dia", "sabado", 1)
        pause until screen "im_indicador_dia"
        assert eval renpy.get_screen("im_indicador_dia").scope["dia"] == "sabado"
        assert eval renpy.get_screen("im_indicador_dia").scope["semana"] == 1
        assert eval renpy.get_widget("im_indicador_dia", "im_dia_titulo") is not None
        keysym "K_RETURN"
        pause until not screen "im_indicador_dia"

    testcase startup_incidente_e_outro_dia:
        $ chosen_job = "startup"
        $ im_iniciar(1)
        $ im_encerrar(1)
        $ set_time(17, 0)
        $ _preferences.transitions = 0
        $ rw_sabado_antes = (im_feitas["startup"][1]["minutos_usados"], energia_diaria)
        $ persistent.vida_movimento = True
        $ cam_foco(0.3, z=1.2, t=0)
        assert eval cam_ativo
        run Call("st_03_casa_sem1")
        advance until "Sábado · Semana 1"
        assert eval (game_hour, game_minute) == (9, 0) and not cam_ativo
        advance until "Ao anoitecer"
        assert eval (game_hour, game_minute) == (19, 0)
        advance until screen "im_transicao"
        $ rw_sabado_info = renpy.get_screen("im_transicao").scope["desl"]
        assert eval (rw_sabado_info["de"], rw_sabado_info["para"], rw_sabado_info["meio"]) == ("casarao", "republica", "onibus")
        assert eval rw_sabado_info["hora_fim"] == 19 * 60 + 40
        assert not screen "cenario_endereco"
        advance until "É a avaliação que a Lorena leu"
        assert not screen "cenario_endereco"
        keysym "K_RETURN"
        pause until screen "cenario_endereco"
        assert eval st_viu_duplicado and st_incidente_sabado and (game_hour, game_minute) == (19, 40)
        assert eval renpy.get_screen("cenario_endereco").scope["lugar"] == "republica"
        run FileSave("rw_sabado_chegada", confirm=False)
        pause 0.3
        run FileLoad("rw_sabado_chegada", confirm=False)
        pause until screen "cenario_endereco"
        assert eval st_viu_duplicado and st_incidente_sabado and (game_hour, game_minute) == (19, 40)
        keysym "K_RETURN"
        advance until "Em casa, você larga a mochila"
        assert eval st_viu_duplicado and (game_hour, game_minute) == (19, 40)
        assert eval (im_feitas["startup"][1]["minutos_usados"], energia_diaria) == rw_sabado_antes

    testcase sabado_sem_artes_de_onibus:
        parameter transicoes = [0, 2]
        parameter caminho = [None, "images/bg/transicao_onibus_inexistente.png"]
        $ chosen_job = "startup"
        $ im_iniciar(1)
        $ im_encerrar(1)
        $ set_time(17, 0)
        $ _preferences.transitions = transicoes
        $ rw_sabado_antes = (im_feitas["startup"][1]["minutos_usados"], energia_diaria)
        $ renpy._rw_ft_cenario_original = cenario_transicao
        $ renpy._rw_ft_loadable_original = renpy.loadable
        $ renpy._rw_ft_bus_caminho = caminho
        $ store.cenario_transicao = rw_ft_cenario_sem_onibus
        $ renpy.loadable = rw_ft_bus_indisponivel
        run Call("st_03_casa_sem1")
        advance until "Sábado · Semana 1"
        advance until screen "im_transicao"
        assert eval renpy.get_screen("im_transicao").scope["desl"]["imagem"] == caminho
        assert eval renpy.get_screen("im_transicao").scope["cartao"] == (transicoes == 0)
        assert not screen "cenario_endereco"
        advance until "No ônibus, você abre o GranaGo"
        assert eval renpy.showing("bg")
        assert not screen "cenario_endereco"
        assert eval not st_viu_duplicado and (game_hour, game_minute) == (19, 40)
        advance until "É a avaliação que a Lorena leu"
        keysym "K_RETURN"
        pause until screen "cenario_endereco"
        assert eval renpy.get_screen("cenario_endereco").scope["lugar"] == "republica"
        assert eval st_viu_duplicado and st_incidente_sabado and (game_hour, game_minute) == (19, 40)
        run Function(rw_ft_restaurar_fontes)
        run FileSave("rw_sabado_sem_arte", confirm=False)
        pause 0.3
        run FileLoad("rw_sabado_sem_arte", confirm=False)
        pause until screen "cenario_endereco"
        assert eval st_viu_duplicado and (game_hour, game_minute) == (19, 40)
        assert eval (im_feitas["startup"][1]["minutos_usados"], energia_diaria) == rw_sabado_antes

    testcase startup_skip_legado_tem_sexta_e_sabado:
        $ chosen_job = "startup"
        $ im_iniciar(1)
        $ im_pular(1)
        $ im_encerrar(1)
        $ im_blocos = {}
        $ cenarios_fachadas_vistas = []
        $ _preferences.transitions = 0
        run Call("st_03_casa_sem1")
        advance until "Na sexta, você pega o ônibus"
        keysym "K_RETURN"
        pause until screen "cenario_endereco"
        assert eval renpy.get_screen("cenario_endereco").scope["lugar"] == "republica"
        assert eval (game_hour, game_minute) == (19, 30) and not st_viu_duplicado
        keysym "K_RETURN"
        advance until "Sábado · Semana 1"
        advance until "Em casa, você larga a mochila"
        assert eval st_viu_duplicado and (game_hour, game_minute) == (19, 40)

    testcase startup_relembra_dia_do_registro:
        parameter sabado = [False, True]
        parameter cena = ["st_04_preparacao", "st_08_casa_sem2"]
        $ chosen_job = "startup"
        $ st_viu_duplicado = True
        $ st_incidente_sabado = sabado
        if eval cena == "st_08_casa_sem2":
            $ im_iniciar(2)
            $ im_encerrar(2)
        run Call(cena)
        if eval cena == "st_08_casa_sem2":
            advance until screen "av_documento_tela"
            keysym "K_ESCAPE"
        if eval cena == "st_04_preparacao" and sabado:
            advance until "Você lembra do sábado no ônibus"
        elif eval cena == "st_04_preparacao":
            advance until "Você lembra da sexta-feira no ônibus"
        elif eval sabado:
            advance until "responde: sábado, por volta das 19h40"
        else:
            advance until "responde: sexta, por volta das 19h40"
        assert eval st_viu_duplicado and st_incidente_sabado == sabado

    testcase encerrar_cidade_apresenta_uma_volta:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter semana = [1, 2]
        $ chosen_job = rota
        $ persistent.im_pular = False
        $ _preferences.transitions = 0
        $ cenarios_fachadas_vistas = []
        $ rw_retorno_telas = len(IM_DIAG.telas)
        run Call("rw_inter_pulada", semana)
        pause until screen "im_abertura_cartao"
        click id "im_abrir_mapa"
        advance until screen "im_mapa"
        click id "im_encerrar"
        pause until screen "cenario_endereco" timeout 15
        assert eval renpy.get_screen("cenario_endereco").scope["lugar"] == "republica"
        assert eval IM_DIAG.telas[rw_retorno_telas:] == ["cartao"]
        keysym "K_RETURN"
        pause until screen "im_resumo"
        assert eval hud_local_dados() is None
        click id "im_resumo_continuar"
        pause until "Intermissão pulada concluída."
        assert eval im_retorno_apresentado(semana)
        assert eval not im_registro_semana(semana)["pulada"]

    testcase registro_antigo_pulado_nao_inventa_chegada:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter semana = [1, 2]
        $ chosen_job = rota
        $ im_iniciar(semana)
        $ im_pular(semana)
        $ im_encerrar(semana)
        $ im_blocos = {}
        assert eval not im_retorno_apresentado(semana)

    testcase registro_antigo_pulado_faz_a_volta:
        parameter caso = [("saude", 1, (20, 50)), ("saude", 2, (22, 0)), ("startup", 1, (19, 40)), ("startup", 2, (20, 50)), ("corporativo", 1, (20, 20)), ("corporativo", 2, (20, 50))]
        $ chosen_job = caso[0]
        $ im_iniciar(caso[1])
        $ im_pular(caso[1])
        $ im_encerrar(caso[1])
        $ im_blocos = {}
        $ cenarios_fachadas_vistas = []
        $ _preferences.transitions = 0
        $ set_time(20, 0)
        run Call("rw_retorno_continuidade", caso[0], caso[1])
        if eval caso[0] == "saude" and caso[1] == 1:
            advance until "De volta ao seu quarto"
        elif eval caso[0] == "saude":
            advance until "Já no seu quarto"
        elif eval caso[0] == "startup" and caso[1] == 1:
            advance until "Em casa, você larga a mochila"
        elif eval caso[0] == "startup":
            advance until screen "av_documento_tela"
            assert eval renpy.get_screen("av_documento_tela").scope["documento"]["id"] == "st_doc_anotacoes_sem2"
            keysym "K_ESCAPE"
            advance until "Em casa, mochila na cadeira"
        elif eval caso[1] == 1:
            advance until "Primeira semana em empresa grande"
        else:
            advance until "No quarto, você larga a mochila"
        assert eval (game_hour, game_minute) == caso[2]
        assert eval any(lugar == "republica" for lugar, periodo in cenarios_fachadas_vistas)

    testcase salvar_no_retorno_legado_nao_recobra:
        parameter caso = [("saude", 1), ("saude", 2), ("startup", 1), ("startup", 2), ("corporativo", 1), ("corporativo", 2)]
        run Jump("rw_export_" + caso[0] + str(caso[1]))
        if eval caso == ("saude", 1):
            advance until "O caminho para casa passa rápido"
        elif eval caso == ("saude", 2):
            advance until "Na volta, você relembrou"
        elif eval caso == ("startup", 1):
            advance until "De volta à república"
        elif eval caso[0] == "startup":
            advance until "Em casa, você confere as anotações"
        elif eval caso[1] == 1:
            advance until "Em casa, você pensa no primeiro dia"
        else:
            advance until "Em casa, você repassa a rotina"
        run FileSave("rw_retorno_legado_%s_%s" % caso, confirm=False)
        pause 0.3
        run FileLoad("rw_retorno_legado_%s_%s" % caso, confirm=False)
        pause until screen "say"
        assert eval chosen_job == caso[0] and im_retorno_apresentado(caso[1])
        if eval caso[0] == "saude" and caso[1] == 1:
            advance until "De volta ao seu quarto"
        elif eval caso[0] == "saude":
            advance until "Já no seu quarto"
        elif eval caso[0] == "startup" and caso[1] == 1:
            advance until "Em casa, você larga a mochila"
        elif eval caso[0] == "startup":
            advance until screen "av_documento_tela"
            keysym "K_ESCAPE"
            advance until "O celular vibra antes de você fechar o caderno"
        elif eval caso[1] == 1:
            advance until "Primeira semana em empresa grande"
        else:
            advance until "No quarto, você larga a mochila"
        if eval caso == ("startup", 1):
            assert eval (game_hour, game_minute) == (19, 40)
        else:
            assert eval (game_hour, game_minute) == rw_legado_hora

    testcase volta_concluida_nao_repete_viagem:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter semana = [1, 2]
        parameter legado = [False, True]
        $ chosen_job = rota
        $ im_iniciar(semana)
        $ im_encerrar(semana)
        if eval legado:
            $ im_blocos = {}
        $ set_time(20, 0)
        $ rw_retorno_telas = len(IM_DIAG.telas)
        run Call("rw_retorno_continuidade", rota, semana)
        if eval rota == "saude" and semana == 1:
            advance until "De volta ao seu quarto"
        elif eval rota == "saude":
            advance until "Já no seu quarto"
        elif eval rota == "startup" and semana == 1:
            advance until "Em casa, você larga a mochila"
        elif eval rota == "startup":
            advance until screen "av_documento_tela"
            keysym "K_ESCAPE"
            advance until "O celular vibra antes de você fechar o caderno"
        elif eval semana == 1:
            advance until "Primeira semana em empresa grande"
        else:
            advance until "No quarto, você larga a mochila"
        if eval rota == "startup" and semana == 1:
            assert eval (game_hour, game_minute) == (19, 40)
            assert eval len(IM_DIAG.telas) == rw_retorno_telas + 1
        else:
            assert eval (game_hour, game_minute) == (20, 0)
            assert eval len(IM_DIAG.telas) == rw_retorno_telas
        if eval rota == "startup" and semana == 1:
            assert eval st_viu_duplicado


# Executar primeiro exportar com os seis roteiros anteriores; depois carregar
# com os roteiros atuais, sempre no savedir sintético exclusivo do teste.
testsuite retornos_versao_anterior:
    enabled False
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ _preferences.text_cps = 0

    testcase exportar:
        parameter caso = [("saude", 1), ("saude", 2), ("startup", 1), ("startup", 2), ("corporativo", 1), ("corporativo", 2)]
        run Jump("rw_export_" + caso[0] + str(caso[1]))
        if eval caso == ("saude", 1):
            advance until "O dia chega ao fim"
        elif eval caso == ("saude", 2):
            advance until "O dia da entrevista chega ao fim"
        elif eval caso == ("startup", 1):
            advance until "Sexta-feira, sete e meia da noite"
        elif eval caso[0] == "startup":
            advance until "Sexta-feira, oito da noite"
        elif eval caso[1] == 1:
            advance until "Sexta-feira. O ônibus anda"
        else:
            advance until "O ônibus sai do centro"
        run FileSave(caso[0] + str(caso[1]), page="rwlegado", confirm=False)
        pause 0.3

    testcase carregar:
        parameter caso = [("saude", 1), ("saude", 2), ("startup", 1), ("startup", 2), ("corporativo", 1), ("corporativo", 2)]
        run FileLoad(caso[0] + str(caso[1]), page="rwlegado", confirm=False)
        pause until screen "say"
        $ rw_hora_ao_carregar = (game_hour, game_minute)
        if eval caso[0] == "saude" and caso[1] == 1:
            advance until "De volta ao seu quarto"
        elif eval caso[0] == "saude":
            advance until "Já no seu quarto"
        elif eval caso[0] == "startup" and caso[1] == 1:
            advance until "Em casa, você larga a mochila"
        elif eval caso[0] == "startup":
            advance until "Em casa, mochila na cadeira"
        elif eval caso[1] == 1:
            advance until "Primeira semana em empresa grande"
        else:
            advance until "No quarto, você larga a mochila"
        if eval caso == ("startup", 1):
            assert eval (game_hour, game_minute) == (19, 40)
            assert eval st_viu_duplicado and st_incidente_sabado
        else:
            assert eval (game_hour, game_minute) == rw_hora_ao_carregar
