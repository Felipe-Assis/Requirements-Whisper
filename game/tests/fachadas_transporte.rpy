# Entradas reais do transporte, com estado de visita controlado; não altera agenda.
init python:
    def rw_ft_arquivos_iguais(a, b):
        import hashlib
        with open(a, "rb") as f:
            primeiro = hashlib.sha256(f.read()).digest()
        with open(b, "rb") as f:
            return primeiro == hashlib.sha256(f.read()).digest()

    def rw_ft_bus_indisponivel(caminho, *args, **kwargs):
        if caminho and (caminho.startswith(("images/bg/transicao_onibus", "images/cidade/onibus_", "images/cidade/transito_")) or "jogabilidade/transicoes/onibus_" in caminho):
            return False
        return renpy._rw_ft_loadable_original(caminho, *args, **kwargs)

    def rw_ft_cenario_sem_onibus(meio, inicio, fim, origem=None, destino=None):
        if meio == "onibus":
            return renpy._rw_ft_bus_caminho
        return renpy._rw_ft_cenario_original(meio, inicio, fim, origem, destino)

    def rw_ft_restaurar_fontes():
        if hasattr(renpy, "_rw_ft_loadable_original"):
            renpy.loadable = renpy._rw_ft_loadable_original
            del renpy._rw_ft_loadable_original
        if hasattr(renpy, "_rw_ft_cenario_original"):
            store.cenario_transicao = renpy._rw_ft_cenario_original
            del renpy._rw_ft_cenario_original
        if hasattr(renpy, "_rw_ft_bus_caminho"):
            del renpy._rw_ft_bus_caminho

    def rw_ft_evento_enter(down, repeat=False):
        pg = renpy.pygame
        tipo = pg.KEYDOWN if down else pg.KEYUP
        pg.event.post(pg.event.Event(tipo, unicode="\r", key=pg.K_RETURN,
                                    scancode=pg.K_RETURN, mod=0, repeat=repeat, test=True))

    def rw_ft_textos_tela(nome):
        raiz = renpy.get_screen(nome)
        fila, vistos, textos = ([raiz] if raiz else []), set(), []
        while fila:
            item = fila.pop()
            if item is None or id(item) in vistos:
                continue
            vistos.add(id(item))
            if isinstance(item, Text):
                textos.append(item.get_all_text())
            fila.extend(item.visit())
        return textos

    def rw_ft_tem_dinamico(nome):
        raiz = renpy.get_screen(nome)
        fila, vistos = ([raiz] if raiz else []), set()
        while fila:
            item = fila.pop()
            if item is None or id(item) in vistos:
                continue
            vistos.add(id(item))
            if isinstance(item, renpy.display.layout.DynamicDisplayable):
                return True
            fila.extend(item.visit())
        return False

    def rw_ft_observar_transicao(trans, paired):
        import os
        arquivo, linha = renpy.get_filename_line()
        caminho = os.path.join(config.basedir, arquivo)
        if arquivo.startswith("game/story/") and os.path.isfile(caminho):
            with open(caminho, encoding="utf-8") as fonte:
                linhas = fonte.readlines()
            explicita = 0 < linha <= len(linhas) and linhas[linha - 1].strip().startswith("with ")
            if explicita and ((renpy.showing("bg transito_noite") or renpy.showing("bg ponto_noite_onibus")) or renpy.showing("bg transito_manha") or renpy.showing("bg transito_tarde")):
                renpy._rw_ft_fades.append(trans is not None)
            if explicita and (renpy.showing("bg quarto_noite") or renpy.showing("bg escritorio_interior_manha_ocupado")):
                renpy._rw_ft_chegadas.append(trans is not None)
        anterior = renpy._rw_ft_with_anterior
        return anterior(trans, paired) if anterior else trans

label rw_fachadas_deslocar:
    call im_deslocar({"poi": rw_ft_poi})
    $ im_mostrar_local({"poi": rw_ft_poi})
    "Interior depois da chegada."
    "A visita conserva o custo do trajeto."
    return

label rw_fachadas_skip:
    call rw_fachadas_deslocar
    menu:
        "Conferir o trajeto":
            pass
    return

label rw_fachadas_transicao_direta:
    call screen im_transicao(rw_ft_info, cartao=rw_ft_cartao)
    "Trajeto encerrado."
    return

label rw_fachadas_enter_segurado:
    "Segure Enter antes do trajeto."
    call screen im_transicao(rw_ft_info, cartao=rw_ft_cartao)
    "Trajeto após tecla segurada."
    return

label rw_fachadas_viagem_inicial(caso):
    call im_viagem_inicial(*caso)
    "Chegada inicial concluída."
    return

label rw_fachadas_transicao_sem_arte:
    call screen im_transicao(rw_ft_info, cartao=rw_ft_cartao)
    "Transição sem arte específica concluída."
    return

label rw_variantes_save:
    $ im_ultima_variante = {}
    $ rw_var_a = {"meio": "onibus", "hora_fim": 540, "imagem": "images/bg/transicao_onibus_dia.png"}
    $ im_preparar_variante(rw_var_a, lambda caminho: True)
    $ rw_var_salva = rw_var_a["imagem"]
    "Primeiro trajeto escolhido."
    $ rw_var_b = {"meio": "onibus", "hora_fim": 550, "imagem": "images/bg/transicao_onibus_dia.png"}
    $ im_preparar_variante(rw_var_b, lambda caminho: True)
    "Segundo trajeto escolhido."
    return

testsuite fachadas_transporte:
    enabled False
    before testcase:
        $ renpy._rw_ft_prefs = (_preferences.transitions, _preferences.text_cps, _preferences.skip_unseen, _preferences.afm_enable, MAPA_TEMPO_CARTAO, _preferences.get_mute("sfx"), persistent.vida_movimento, persistent.texto_maior)
        $ renpy._rw_ft_with_anterior = config.with_callback
        $ renpy.stop_skipping()
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ _preferences.text_cps = 0
        $ chosen_job = "startup"
        $ im_iniciar(5)
        $ set_time(15, 0)
        $ cenarios_fachadas_vistas = []
        $ im_local = "campus_sala"
        $ im_minutos = 240
    after testcase:
        run Function(rw_ft_restaurar_fontes)
        $ config.with_callback = renpy._rw_ft_with_anterior
        $ _preferences.transitions, _preferences.text_cps, _preferences.skip_unseen, _preferences.afm_enable, MAPA_TEMPO_CARTAO, rw_ft_mute_antigo, persistent.vida_movimento, persistent.texto_maior = renpy._rw_ft_prefs
        $ _preferences.set_mute("sfx", rw_ft_mute_antigo)

    testcase chegada_inicial_tem_percurso:
        parameter caso = [("predio_projeto", 13, 30), ("casarao", 9, 0), ("torre_vertice", 8, 50)]
        assert eval renpy.has_label("im_viagem_inicial")
        run Call("rw_fachadas_viagem_inicial", caso)
        pause until screen "im_transicao"
        assert eval renpy.get_screen("im_transicao").scope["desl"]["de"] == "republica"
        assert eval renpy.get_screen("im_transicao").scope["desl"]["para"] == caso[0]
        pause 0.4
        keysym "K_RETURN"
        pause until "Chegada inicial concluída."
        assert eval (game_hour, game_minute) == caso[1:]

    testcase transicao_sem_arte_tem_fundo:
        parameter imagem = [None, "images/arquivo_inexistente.png"]
        parameter cartao = [False, True]
        $ rw_ft_info = im_deslocamento_info({"poi": "bandejao"})
        $ rw_ft_info["imagem"] = imagem
        $ rw_ft_info["duracao"] = 30.0
        $ MAPA_TEMPO_CARTAO = 30.0
        $ rw_ft_cartao = cartao
        run Call("rw_fachadas_transicao_sem_arte")
        pause until screen "im_transicao"
        assert eval renpy.get_displayable("im_transicao", "im_transicao_ilustracao") is not None
        if eval cartao:
            assert eval not rw_ft_tem_dinamico("im_transicao")
        pause 0.4
        keysym "K_RETURN"
        pause until "Transição sem arte específica concluída."

    testcase transicao_desligada_usa_cartao:
        $ rw_ft_info = im_deslocamento_info({"poi": "bandejao"})
        $ rw_ft_cartao = True
        run Call("rw_fachadas_transicao_sem_arte")
        pause until screen "im_transicao"
        assert eval renpy.get_displayable("im_transicao", "im_transicao_cartao") is not None
        assert eval renpy.get_displayable("im_transicao", "im_transicao_ilustracao") is not None
        assert eval not rw_ft_tem_dinamico("im_transicao")

    testcase cartao_contexto_meios_periodos:
        parameter meio = ["onibus", "metro", "calcada", "campus", "elevador", "escada"]
        parameter hora = [9, 16, 19]
        $ _preferences.transitions = 0
        $ MAPA_TEMPO_CARTAO = 30.0
        $ set_time(hora, 0)
        $ rw_ft_info = _im_desl_info({"meio": meio, "minutos": 10, "de": "casarao", "para": "republica"}, "Casarão", "República", None, True)
        $ rw_ft_cartao = True
        run Call("rw_fachadas_transicao_direta")
        pause until screen "im_transicao"
        assert eval renpy.get_displayable("im_transicao", "im_transicao_ilustracao") is not None
        assert eval renpy.get_displayable("im_transicao", "im_transicao_cartao") is not None
        assert eval not rw_ft_tem_dinamico("im_transicao")

    testcase movimento_reduzido_sem_relogio_animado:
        $ _preferences.transitions = 2
        $ persistent.vida_movimento = False
        $ rw_ft_info = im_deslocamento_info({"poi": "bandejao"})
        $ rw_ft_info["duracao"] = 30.0
        $ rw_ft_cartao = False
        run Call("rw_fachadas_transicao_direta")
        pause until screen "im_transicao"
        assert eval renpy.get_displayable("im_transicao", "im_transicao_ilustracao") is not None
        assert eval not rw_ft_tem_dinamico("im_transicao")

    testcase narrativa_viagem_sem_fade:
        parameter cena = [("scene_5_preparacao_entrevista", "Enquanto espera o ônibus", "Achei que você não vinha mais", (11, 2), (11, 17)), ("st_12_casa_sem3", "Sexta à noite. O ônibus", "Em casa, você larga a mochila na cadeira", (20, 30), (21, 25)), ("co_12_casa_sem3", "Sexta-feira, sete da noite.", "Em casa, você larga a mochila e abre o notebook", (19, 10), (20, 15))]
        parameter modo = [(2, True), (2, False), (0, True)]
        $ _preferences.transitions, persistent.vida_movimento = modo
        $ chosen_job = {"scene_5_preparacao_entrevista": "saude", "st_12_casa_sem3": "startup", "co_12_casa_sem3": "corporativo"}[cena[0]]
        $ im_semana_atual = 0
        $ renpy._rw_ft_custo = (energia_diaria, im_minutos)
        $ renpy._rw_ft_fades = []
        $ renpy._rw_ft_chegadas = []
        $ config.with_callback = rw_ft_observar_transicao
        run Jump(cena[0])
        advance until eval cena[1] in (_last_say_what or "") timeout 12
        # As passagens de lugar seguem Transições, mesmo com Movimento na tela desligado.
        assert eval any(renpy._rw_ft_fades) == (modo[0] != 0)
        assert eval (game_hour, game_minute) == cena[3]
        assert eval (energia_diaria, im_minutos) == renpy._rw_ft_custo and hud_local_dados() is None
        screenshot rw_insp.cap("r29_narrativa_" + cena[0] + "_" + ("normal" if modo == (2, True) else ("reduzido" if modo == (2, False) else "desligado")))
        advance until eval cena[2] in (_last_say_what or "") timeout 12
        assert eval any(renpy._rw_ft_chegadas) == (modo[0] != 0)
        assert eval (game_hour, game_minute) == cena[4]
        assert eval (energia_diaria, im_minutos) == renpy._rw_ft_custo

    testcase fundos_por_meio_e_periodo:
        parameter meio = ["onibus", "metro", "calcada", "campus", "elevador", "escada"]
        parameter hora = [9, 16, 19]
        parameter par = [("casarao", "orla"), ("torre_vertice", "torre_vertice")]
        assert eval renpy.loadable(MAPA_CIDADE["base"])
        $ rw_ft_img = cenario_transicao(meio, hora * 60, hora * 60 + 10, par[0], par[1])
        assert eval rw_ft_img is None or renpy.loadable(rw_ft_img)
        assert eval im_transicao_fundo({"imagem": rw_ft_img}) is not None

    testcase variantes_sem_repeticao:
        parameter caso = [("onibus", 540, "onibus_dia_azul"), ("onibus", 1200, "onibus_noite_vermelho"), ("metro", 540, "metro_dia_plataforma"), ("metro", 1200, "metro_noite_vagao")]
        assert eval "im_preparar_variante" in globals()
        $ im_ultima_variante = {}
        $ rw_var_a = {"meio": caso[0], "hora_fim": caso[1], "imagem": "images/bg/transicao_" + caso[0] + ".png"}
        $ rw_var_b = dict(rw_var_a)
        $ rw_var_primeira = im_preparar_variante(rw_var_a, lambda caminho: True)
        assert eval rw_var_primeira.endswith(caso[2] + ".png")
        assert eval im_preparar_variante(rw_var_a, lambda caminho: True) == rw_var_primeira
        $ rw_var_segunda = im_preparar_variante(rw_var_b, lambda caminho: True)
        assert eval rw_var_segunda != rw_var_primeira and rw_var_segunda == "images/bg/transicao_" + caso[0] + ".png"

    testcase variante_indisponivel_preserva_fundo_existente:
        $ im_ultima_variante = {}
        $ rw_var_a = {"meio": "metro", "hora_fim": 1200, "imagem": "images/bg/transicao_metro.png"}
        $ rw_var_escolha = im_preparar_variante(rw_var_a, lambda caminho: caminho == "images/bg/transicao_metro.png")
        assert eval rw_var_escolha == "images/bg/transicao_metro.png"
        assert eval im_ultima_variante["metro"] == rw_var_escolha

    testcase artes_reais_alternam:
        parameter caso = [("onibus", 540, "onibus_dia_azul"), ("onibus", 1200, "onibus_noite_vermelho"), ("metro", 540, "metro_dia_plataforma"), ("metro", 1200, "metro_noite_vagao")]
        $ im_ultima_variante = {}
        $ set_time(*_im_hm(caso[1]))
        $ rw_var_t = {"meio": caso[0], "minutos": 10, "de": "casarao", "para": "republica"}
        $ rw_var_a = _im_desl_info(rw_var_t, "Casarão", "República", None, True)
        $ rw_var_b = _im_desl_info(rw_var_t, "Casarão", "República", None, True)
        $ rw_var_nova = im_preparar_variante(rw_var_a)
        $ rw_var_original = im_preparar_variante(rw_var_b)
        assert eval rw_var_nova.endswith(caso[2] + ".png") and renpy.loadable(rw_var_nova)
        assert eval rw_var_original != rw_var_nova and renpy.loadable(rw_var_original)

    testcase variante_save_e_rollback:
        run Jump("rw_variantes_save")
        pause until "Primeiro trajeto escolhido."
        run FileSave("rw_variante", confirm=False)
        pause 0.3
        advance until "Segundo trajeto escolhido."
        assert eval rw_var_b["imagem"] != rw_var_salva

        run Rollback()
        pause until "Primeiro trajeto escolhido."
        advance until "Segundo trajeto escolhido."
        assert eval rw_var_b["imagem"] != rw_var_salva
        run FileLoad("rw_variante", confirm=False)
        pause until "Primeiro trajeto escolhido."
        assert eval rw_var_a["imagem"] == rw_var_salva and im_ultima_variante["onibus"] == rw_var_salva
        advance until "Segundo trajeto escolhido."
        assert eval rw_var_b["imagem"] != rw_var_salva

    testcase previsao_nao_escolhe_variante:
        $ _preferences.transitions = 0
        $ im_ultima_variante = {}
        $ rw_ft_info = _im_desl_info({"meio": "onibus", "minutos": 15, "de": "casarao", "para": "republica"}, "Casarão", "República", None, True)
        $ renpy._rw_ft_antes = dict(rw_ft_info)
        $ renpy.start_predict_screen("im_transicao", rw_ft_info, cartao=True)
        pause 0.3
        $ renpy.stop_predict_screen("im_transicao")
        assert eval rw_ft_info == renpy._rw_ft_antes and not im_ultima_variante

    testcase viagem_real_conserva_variante_no_save:
        parameter modo = [(0, False), (2, True), (2, False)]
        $ _preferences.transitions, persistent.vida_movimento = modo
        $ MAPA_TEMPO_CARTAO = 30.0
        $ rw_ft_poi = "favor_republica_cozinha"
        run Jump("rw_fachadas_deslocar")
        pause until screen "im_transicao" timeout 15
        $ renpy._rw_ft_variante = renpy.get_screen("im_transicao").scope["desl"]["imagem"]
        assert eval renpy._rw_ft_variante == im_ultima_variante["onibus"]
        run FileSave("rw_viagem_variante", confirm=False)
        pause 0.2
        run FileLoad("rw_viagem_variante", confirm=False)
        pause until screen "im_transicao"
        assert eval renpy.get_screen("im_transicao").scope["desl"]["imagem"] == renpy._rw_ft_variante
        assert eval im_ultima_variante["onibus"] == renpy._rw_ft_variante
        $ del renpy._rw_ft_variante

    testcase entrada_real_uma_viagem:
        parameter caso = [("saude", "scene_2_escritorio", "predio_projeto", 13, 30), ("startup", "st_01_chegada", "casarao", 9, 0), ("corporativo", "co_01_chegada", "torre_vertice", 8, 50)]
        $ chosen_job = caso[0]
        $ _preferences.transitions = 2
        $ rw_ft_telas = len(IM_DIAG.telas)
        run Call(caso[1])
        pause until screen "im_transicao"
        $ rw_ft_primeiro = renpy.get_screen("im_transicao").scope["desl"]
        assert eval (rw_ft_primeiro["de"], rw_ft_primeiro["para"]) == ("republica", caso[2])
        assert eval rw_ft_primeiro["hora_fim"] - rw_ft_primeiro["hora_ini"] == rw_ft_primeiro["minutos"]
        assert eval (game_hour, game_minute) == _im_hm(rw_ft_primeiro["hora_ini"])
        pause 0.4
        keysym "K_RETURN"
        pause until screen "cenario_endereco"
        assert eval renpy.get_screen("cenario_endereco").scope["lugar"] == caso[2]
        assert eval (game_hour, game_minute) == caso[3:]
        assert eval IM_DIAG.telas[rw_ft_telas:] == ["transicao"]
        run FileSave("rw_primeira_chegada", confirm=False)
        pause 0.3
        run FileLoad("rw_primeira_chegada", confirm=False)
        pause until screen "cenario_endereco"
        assert eval (game_hour, game_minute) == caso[3:]
        assert eval IM_DIAG.telas[rw_ft_telas:] == ["transicao"]

    testcase protege_clique_herdado:
        parameter cartao = [False, True]
        parameter teclado = [False, True]
        $ rw_ft_info = im_deslocamento_info({"poi": "bandejao"})
        $ rw_ft_info["duracao"] = 30.0
        $ MAPA_TEMPO_CARTAO = 30.0
        $ rw_ft_cartao = cartao
        run Jump("rw_fachadas_transicao_direta")
        pause until screen "im_transicao"
        if eval teclado:
            keysym "K_RETURN"
        else:
            click pos (960, 540)
        assert screen "im_transicao"
        pause 0.4
        if eval teclado:
            keysym "K_RETURN"
        else:
            click pos (960, 540)
        pause until "Trajeto encerrado."

    testcase enter_mantido_nao_pula:
        parameter cartao = [False, True]
        $ rw_ft_info = im_deslocamento_info({"poi": "bandejao"})
        $ rw_ft_info["duracao"] = 30.0
        $ MAPA_TEMPO_CARTAO = 30.0
        $ rw_ft_cartao = cartao
        run Jump("rw_fachadas_enter_segurado")
        pause until "Segure Enter antes do trajeto."
        run Function(rw_ft_evento_enter, True)
        pause until screen "im_transicao"
        pause 0.5
        run Function(rw_ft_evento_enter, True, True)
        pause 0.1
        run Function(rw_ft_evento_enter, True, True)
        pause 0.1
        assert screen "im_transicao"
        run Function(rw_ft_evento_enter, False)
        pause 0.1
        assert screen "im_transicao"
        click pos (960, 540)
        pause until "Trajeto após tecla segurada."

    testcase auto_respeita_duracao:
        parameter cartao = [False, True]
        $ rw_ft_info = im_deslocamento_info({"poi": "bandejao"})
        $ rw_ft_info["duracao"] = 2.5
        $ MAPA_TEMPO_CARTAO = 2.5
        $ rw_ft_cartao = cartao
        $ _preferences.afm_enable = True
        run Jump("rw_fachadas_transicao_direta")
        pause until screen "im_transicao"
        pause 0.7
        assert screen "im_transicao"
        pause until "Trajeto encerrado."

    testcase trajeto_entrada_save_retorno:
        parameter poi = ["favor_republica_cozinha", "cidade_oficina", "bandejao", "cafe", "favor_mercado_atelie", "favor_cine_foyer", "favor_galeria_corredor", "favor_academia_recepcao"]
        parameter transicoes = [0, 2]
        $ _preferences.transitions = transicoes
        $ rw_ft_poi = poi
        $ rw_ft_info = im_deslocamento_info({"poi": poi})
        $ rw_ft_antes = (_im_minutos_do_dia(), im_minutos, energia_diaria)
        run Jump("rw_fachadas_deslocar")
        pause until screen "cenario_endereco" timeout 15
        assert eval not rw_audio_in_transit
        assert eval _im_minutos_do_dia() == rw_ft_antes[0] + rw_ft_info["minutos"]
        assert eval im_minutos == rw_ft_antes[1] - rw_ft_info["minutos"]
        assert eval energia_diaria == rw_ft_antes[2]
        run FileSave("chegada", page="fachadas", confirm=False)
        pause until eval not rw_chegada_andando() timeout 15
        keysym "K_ESCAPE"
        advance until "Interior depois da chegada."
        run Function(rw_audio_tick)
        assert eval rw_audio_background() is not None and "exterior" not in rw_audio_background()
        assert eval not rw_audio_in_transit
        pause .4
        assert eval renpy.music.get_playing(channel="rw_travel") is None
        run FileLoad("chegada", page="fachadas", confirm=False)
        pause until screen "cenario_endereco"
        keysym "K_RETURN"
        advance until "Interior depois da chegada."
        assert eval _im_minutos_do_dia() == rw_ft_antes[0] + rw_ft_info["minutos"]
        advance until "A visita conserva"
        run Rollback()
        pause until screen "say"
        assert eval _im_minutos_do_dia() == rw_ft_antes[0] + rw_ft_info["minutos"]
        assert eval im_deslocamento_info({"poi": poi}) is None

    testcase skip_preserva_chegada_e_custo:
        parameter transicoes = [0, 2]
        $ _preferences.transitions = transicoes
        $ _preferences.skip_unseen = True
        $ rw_ft_poi = "favor_cine_foyer"
        $ rw_ft_info = im_deslocamento_info({"poi": rw_ft_poi})
        $ rw_ft_inicio = _im_minutos_do_dia()
        run Jump("rw_fachadas_skip")
        run Skip(fast=True)
        pause until screen "cenario_endereco"
        pause until eval not rw_chegada_andando() timeout 15
        keysym "K_ESCAPE"
        advance until "Interior depois da chegada."
        run Skip(fast=True)
        pause until screen "choice"
        assert eval _im_minutos_do_dia() == rw_ft_inicio + rw_ft_info["minutos"]
        assert eval not rw_audio_in_transit
        assert eval "exterior" not in rw_audio_background()

    testcase capturas_contexto:
        parameter caso = [("onibus", 9, False), ("onibus", 19, False), ("metro", 9, False), ("metro", 19, False), ("calcada", 16, False), ("campus", 16, False), ("elevador", 9, False), ("escada", 19, False), ("onibus", 9, True)]
        parameter modo = ["normal", "estatico", "maior"]
        $ _preferences.transitions = 2 if modo == "normal" else 0
        $ persistent.vida_movimento = True
        $ persistent.texto_maior = modo == "maior"
        $ MAPA_TEMPO_CARTAO = 30.0
        $ set_time(caso[1], 0)
        $ im_ultima_variante = {}
        $ rw_ft_rota = {"onibus": ("casarao", "republica", "Casarão", "República", 15), "metro": ("torre_vertice", "republica", "Torre Vértice", "República", 20), "calcada": ("casarao", "orla", "Casarão", "Orla", 10), "campus": ("praca_campus", "instituto", "Praça do campus", "Instituto", 10), "elevador": ("torre_vertice", "torre_vertice", "Café do térreo", "Baia do Compasso", 0), "escada": ("casarao", "casarao", "Mesa da equipe", "Terraço", 0)}[caso[0]]
        $ rw_ft_info = _im_desl_info({"meio": caso[0], "minutos": rw_ft_rota[4], "de": rw_ft_rota[0], "para": rw_ft_rota[1]}, rw_ft_rota[2], rw_ft_rota[3], None, True)
        if eval caso[0] == "elevador":
            $ rw_ft_info["imagem"] = cenario_transicao("elevador", rw_ft_info["hora_ini"], rw_ft_info["hora_fim"])
        $ im_preparar_variante(rw_ft_info)
        if eval caso[2]:
            $ rw_ft_info["imagem"] = "images/arquivo_inexistente.png"
        $ rw_ft_info["duracao"] = 30.0
        $ rw_ft_cartao = modo != "normal"
        run Call("rw_fachadas_transicao_direta")
        pause until screen "im_transicao"
        assert eval renpy.get_displayable("im_transicao", "im_transicao_ilustracao") is not None
        if eval modo != "normal":
            assert eval not rw_ft_tem_dinamico("im_transicao")
        screenshot rw_insp.cap("r29_" + caso[0] + "_" + str(caso[1]) + ("_fallback" if caso[2] else "") + "_" + modo)
        pause 0.4
        keysym "K_RETURN"
        pause until "Trajeto encerrado."

    testcase mute_nao_altera_trajeto:
        parameter mudo = [False, True]
        $ _preferences.set_mute("sfx", mudo)
        $ _preferences.transitions = 0
        $ rw_ft_poi = "favor_cine_foyer"
        $ rw_ft_info = im_deslocamento_info({"poi": rw_ft_poi})
        $ rw_ft_inicio = (_im_minutos_do_dia(), im_minutos, energia_diaria)
        run Jump("rw_fachadas_deslocar")
        pause until screen "cenario_endereco" timeout 15
        assert eval _preferences.get_mute("sfx") == mudo
        assert eval (_im_minutos_do_dia(), im_minutos, energia_diaria) == (rw_ft_inicio[0] + rw_ft_info["minutos"], rw_ft_inicio[1] - rw_ft_info["minutos"], rw_ft_inicio[2])
        keysym "K_RETURN"
        advance until "Interior depois da chegada."


testsuite transicoes_r24_inspecao:
    enabled False
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ renpy.set_physical_size((1920, 1080))
        $ chosen_job = "startup"
        $ im_iniciar(5)
        $ im_local = "mesa"
        $ show_clock = True
        run Show("top_right_clock")
        pause 0.2
        assert eval hud_local_dados()["nome"] in rw_ft_textos_tela("top_right_clock")

    testcase fallback_e_cartao:
        parameter cartao = [False, True]
        $ rw_ft_info = im_deslocamento_info({"poi": "bandejao"})
        $ rw_ft_info["imagem"] = None
        $ rw_ft_info["duracao"] = 30.0
        $ MAPA_TEMPO_CARTAO = 30.0
        $ rw_ft_cartao = cartao
        run Call("rw_fachadas_transicao_sem_arte")
        pause until screen "im_transicao"
        pause 0.4
        assert eval hud_local_dados()["nome"] not in rw_ft_textos_tela("top_right_clock")
        screenshot rw_insp.cap("r24_cartao" if cartao else "r24_fallback")
        keysym "K_RETURN"
        pause until "Transição sem arte específica concluída."

    testcase artes_reais_com_hud:
        parameter caso = [("onibus", 540, "onibus_dia_azul"), ("onibus", 1200, "onibus_noite_vermelho"), ("metro", 540, "metro_dia_plataforma"), ("metro", 1200, "metro_noite_vagao")]
        $ im_ultima_variante = {}
        $ set_time(*_im_hm(caso[1]))
        $ rw_ft_info = _im_desl_info({"meio": caso[0], "minutos": 20, "de": "casarao", "para": "republica"}, "Casarão", "República", None, True)
        $ im_preparar_variante(rw_ft_info)
        assert eval rw_ft_info["imagem"].endswith(caso[2] + ".png") and renpy.loadable(rw_ft_info["imagem"])
        $ rw_ft_info["duracao"] = 30.0
        $ rw_ft_cartao = False
        run Call("rw_fachadas_transicao_sem_arte")
        pause until screen "im_transicao"
        pause 0.4
        assert eval hud_local_dados()["nome"] not in rw_ft_textos_tela("top_right_clock")
        screenshot rw_insp.cap("r24_" + caso[2])
        keysym "K_RETURN"
        pause until "Transição sem arte específica concluída."
