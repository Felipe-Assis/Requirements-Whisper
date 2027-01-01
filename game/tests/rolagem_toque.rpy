# Rolagem por arraste (celular/itch.io): o dedo que começa sobre um botão
# dentro de uma lista move o conteúdo e não abre o item; um toque parado
# continua escolhendo. Mesmo gesto para lista e painel do mapa, resumo do
# tempo livre e ações do interior. Roda com a variante touch/small ligada
# pelo teste; para o SDK inteiro em touch use RENPY_VARIANT="touch small".

init python:
    def rw_rol_variantes(ligar=True):
        variantes = [v for v in config.variants if v not in ("touch", "small")]
        config.variants = (["touch", "small"] + variantes) if ligar else variantes
        renpy.restart_interaction()

    def rw_rol_vp(tela, vid):
        return renpy.get_widget(tela, vid)

    def rw_rol_foco(widget):
        # Num textbutton o id aponta para o Text; o foco é do botão que o contém.
        for f in renpy.display.focus.focus_list:
            if f.x is None or f.x is False:
                continue
            if f.widget is widget or getattr(f.widget, "child", None) is widget:
                return f
        return None

    def rw_rol_area(tela, vid, focos=()):
        # Área visível do viewport. Sem draggable o viewport não entra na
        # lista de foco; aí vale a caixa dos botões visíveis (já recortados).
        vp = rw_rol_foco(rw_rol_vp(tela, vid))
        if vp is not None:
            return (vp.x, vp.y, vp.w, vp.h)
        if not focos:
            return None
        x0 = min(f.x for f in focos)
        y0 = min(f.y for f in focos)
        return (x0, y0, max(f.x + f.w for f in focos) - x0, max(f.y + f.h for f in focos) - y0)

    def rw_rol_botoes(tela, vid, prefixo):
        # Botões visíveis dentro da área do viewport, de cima para baixo.
        achados = []
        for wid, w in renpy.get_screen(tela).widgets.items():
            if not wid.startswith(prefixo):
                continue
            f = rw_rol_foco(w)
            if f is None or not isinstance(f.widget, renpy.display.behavior.Button) or not f.widget.is_sensitive():
                continue
            achados.append((wid, f))
        area = rw_rol_area(tela, vid, [f for _, f in achados])
        if area is None:
            return area, []
        ax, ay, aw, ah = area
        rv = []
        for wid, f in achados:
            cx, cy = int(f.x + f.w // 2), int(f.y + f.h // 2)
            if ax <= cx < ax + aw and ay + 4 <= cy < ay + ah - 4:
                rv.append((cy, cx, wid))
        rv.sort()
        return area, rv

    def rw_rol_gesto(tela, vid, prefixo, dist=260):
        # Começa sobre o botão mais baixo que ainda deixa o fim dentro do viewport.
        area, botoes = rw_rol_botoes(tela, vid, prefixo)
        for cy, cx, wid in reversed(botoes):
            if cy - dist >= area[1] + 10:
                return (cx, cy), (cx, cy - dist), wid
        raise Exception("sem botão para arrastar em %s (%r)" % (vid, botoes))

    def rw_rol_toque(tela, vid, prefixo):
        area, botoes = rw_rol_botoes(tela, vid, prefixo)
        cy, cx, wid = botoes[0]
        return (cx, cy), wid

    def rw_rol_resumo_cheio(semana):
        # Repete uma ação real para o fechamento passar da altura do quadro.
        reg = im_registro_bloco(semana)
        o = im_opcoes(semana, todas=True)[0]
        reg["acoes"] = [[o["poi"], o["acao"], o["alvo"]]] * 18


label rw_rol_mapa:
    $ rw_rol_retorno = None
    call screen im_mapa(im_semana_atual)
    $ rw_rol_retorno = _return
    "Fim do mapa de rolagem."
    return

label rw_rol_interior:
    $ rw_rol_retorno = None
    call screen im_interior(im_semana_atual)
    $ rw_rol_retorno = _return
    "Fim do interior de rolagem."
    return

label rw_rol_resumo:
    $ rw_rol_retorno = None
    call screen im_resumo(im_semana_atual)
    $ rw_rol_retorno = _return
    "Fim do resumo de rolagem."
    return

label rw_rol_folha:
    $ rw_rol_retorno = None
    call screen favor_folha("Folha de teste", [("Contexto", "Escolhas fictícias.")], tuple((i, "Proposta %d" % i, "Prévia.") for i in range(1, 14)))
    $ rw_rol_retorno = _return
    "Fim da folha de rolagem."
    return


testsuite rolagem_toque:
    before testcase:
        python hide:
            renpy._rw_rol_prefs = (persistent.texto_maior, persistent.im_mapa_lista, _preferences.transitions, _preferences.text_cps)
            _preferences.transitions = 0
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ rw_rol_variantes(True)

    after testcase:
        $ rw_rol_variantes(False)
        python hide:
            persistent.texto_maior, persistent.im_mapa_lista, _preferences.transitions, _preferences.text_cps = renpy._rw_rol_prefs
            del renpy._rw_rol_prefs

    testcase lista_do_mapa_arrasta_sobre_botao:
        parameter maior = [False, True]
        $ chosen_job = "corporativo"
        $ persistent.texto_maior = maior
        $ persistent.im_mapa_lista = True
        $ im_iniciar(3)
        run Function(renpy.stop_skipping)
        run Jump("rw_rol_mapa")
        pause until screen "im_mapa"
        pause 0.2
        assert eval renpy.variant("touch") and renpy.variant("small")
        assert eval rw_rol_vp("im_mapa", "im_lista_vp").yadjustment.range > 0
        $ rw_ini, rw_fim, rw_botao = rw_rol_gesto("im_mapa", "im_lista_vp", "im_acao_")
        $ rw_valor = rw_rol_vp("im_mapa", "im_lista_vp").yadjustment.value
        $ rw_acoes = list(im_registro_bloco(3)["acoes"])
        drag pos rw_ini to pos rw_fim steps 14
        pause 0.3
        assert screen "im_mapa"
        assert eval rw_rol_retorno is None and im_registro_bloco(3)["acoes"] == rw_acoes
        assert eval rw_rol_vp("im_mapa", "im_lista_vp").yadjustment.value > rw_valor
        # Toque parado num botão visível ainda escolhe a ação.
        $ rw_toque, rw_botao = rw_rol_toque("im_mapa", "im_lista_vp", "im_acao_")
        click pos rw_toque
        pause until "Fim do mapa de rolagem." timeout 5
        assert eval rw_rol_retorno is not None and rw_rol_retorno[0] == "acao"
        assert eval rw_botao == "im_acao_" + "_".join(str(x) for x in rw_rol_retorno[1:])

    testcase painel_do_mapa_arrasta_sobre_botao:
        parameter maior = [False, True]
        $ chosen_job = "corporativo"
        $ persistent.texto_maior = maior
        $ persistent.im_mapa_lista = False
        $ im_iniciar(3)
        run Function(renpy.stop_skipping)
        run Jump("rw_rol_mapa")
        pause until screen "im_mapa"
        # Abre o lugar com o painel mais longo (o que mais precisa de rolagem).
        python:
            rw_est = im_mapa_estado(3)
            rw_lugar = max(rw_est["focaveis"], key=lambda lg: sum(len(s["ops"]) + len(s["gente"]) for s in lg["salas"]))["id"]
        click id ("im_lugar_" + rw_lugar)
        pause until eval renpy.get_screen("im_mapa").scope["aberto"] == rw_lugar
        pause 0.2
        assert eval rw_rol_vp("im_mapa", "im_painel_vp").yadjustment.range > 0
        $ rw_ini, rw_fim, rw_botao = rw_rol_gesto("im_mapa", "im_painel_vp", "im_acao_", 200)
        $ rw_valor = rw_rol_vp("im_mapa", "im_painel_vp").yadjustment.value
        drag pos rw_ini to pos rw_fim steps 14
        pause 0.3
        assert screen "im_mapa"
        assert eval rw_rol_retorno is None and renpy.get_screen("im_mapa").scope["aberto"] == rw_lugar
        assert eval rw_rol_vp("im_mapa", "im_painel_vp").yadjustment.value > rw_valor
        $ rw_toque, rw_botao = rw_rol_toque("im_mapa", "im_painel_vp", "im_acao_")
        click pos rw_toque
        pause until "Fim do mapa de rolagem." timeout 5
        assert eval rw_rol_retorno is not None and rw_rol_retorno[0] == "acao"
        assert eval rw_botao == "im_acao_" + "_".join(str(x) for x in rw_rol_retorno[1:])

    testcase mapa_fora_da_lista_mantem_toque:
        # Fora do painel o mapa segue igual: tocar um lugar abre o painel e
        # tocar fora dele volta ao mapa.
        $ chosen_job = "corporativo"
        $ persistent.texto_maior = False
        $ persistent.im_mapa_lista = False
        $ im_iniciar(3)
        run Function(renpy.stop_skipping)
        run Jump("rw_rol_mapa")
        pause until screen "im_mapa"
        $ rw_lugar = im_mapa_estado(3)["focaveis"][0]["id"]
        click id ("im_lugar_" + rw_lugar)
        pause until eval renpy.get_screen("im_mapa").scope["aberto"] == rw_lugar
        $ rw_esq = MAPA_LUGARES[rw_lugar]["ancora"][0] > MAPA_CIDADE["tamanho"][0] // 2
        click pos ((config.screen_width - 200, 540) if rw_esq else (200, 540))
        pause until eval renpy.get_screen("im_mapa").scope["aberto"] is None
        assert eval rw_rol_retorno is None

    testcase resumo_arrasta_e_continua:
        parameter maior = [False, True]
        $ chosen_job = "corporativo"
        $ persistent.texto_maior = maior
        $ im_iniciar(3)
        $ rw_rol_resumo_cheio(3)
        run Function(renpy.stop_skipping)
        run Jump("rw_rol_resumo")
        pause until screen "im_resumo"
        pause 0.2
        assert eval rw_rol_vp("im_resumo", "im_resumo_vp").yadjustment.range > 0
        $ rw_valor = rw_rol_vp("im_resumo", "im_resumo_vp").yadjustment.value
        # O quadro é centrado e o viewport ocupa o meio dele (até 640 px).
        drag pos (config.screen_width // 2, config.screen_height // 2 + 220) to pos (config.screen_width // 2, config.screen_height // 2 - 160) steps 14
        pause 0.3
        assert screen "im_resumo"
        assert eval rw_rol_retorno is None
        assert eval rw_rol_vp("im_resumo", "im_resumo_vp").yadjustment.value > rw_valor
        click id "im_resumo_continuar"
        pause until "Fim do resumo de rolagem." timeout 5
        assert eval rw_rol_retorno is True

    testcase interior_salas_arrasta_sobre_botao:
        # A lista "Outras salas" do interior (visitas sem custo) já é
        # draggable; o teste trava o mesmo comportamento das listas do mapa.
        parameter maior = [False, True]
        $ chosen_job = "saude"
        $ persistent.texto_maior = maior
        $ im_iniciar(1)
        $ im_mostrar_local({"poi": im_local})
        run Function(renpy.stop_skipping)
        run Jump("rw_rol_interior")
        pause until screen "im_interior"
        pause 0.2
        assert eval rw_rol_vp("im_interior", "im_interior_salas").yadjustment.range > 0
        $ rw_ini, rw_fim, rw_botao = rw_rol_gesto("im_interior", "im_interior_salas", "im_sala_", 90)
        $ rw_valor = rw_rol_vp("im_interior", "im_interior_salas").yadjustment.value
        $ rw_local = im_local
        drag pos rw_ini to pos rw_fim steps 14
        pause 0.3
        assert screen "im_interior"
        assert eval rw_rol_retorno is None and im_local == rw_local
        assert eval rw_rol_vp("im_interior", "im_interior_salas").yadjustment.value > rw_valor
        $ rw_toque, rw_botao = rw_rol_toque("im_interior", "im_interior_salas", "im_sala_")
        click pos rw_toque
        pause until "Fim do interior de rolagem." timeout 5
        assert eval rw_rol_retorno == ("visitar", rw_botao[len("im_sala_"):])

    testcase propostas_do_favor_arrastam_sem_selecionar:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_rol_folha")
        pause until screen "favor_folha"
        pause 0.2
        assert eval rw_rol_vp("favor_folha", "favor_folha_opcoes").yadjustment.range > 0
        $ rw_ini, rw_fim, rw_botao = rw_rol_gesto("favor_folha", "favor_folha_opcoes", "favor_opcao_", 200)
        $ rw_valor = rw_rol_vp("favor_folha", "favor_folha_opcoes").yadjustment.value
        drag pos rw_ini to pos rw_fim steps 14
        pause 0.3
        assert eval renpy.get_screen("favor_folha").scope["selecionada"] is None
        assert eval rw_rol_vp("favor_folha", "favor_folha_opcoes").yadjustment.value > rw_valor
        $ rw_toque, rw_botao = rw_rol_toque("favor_folha", "favor_folha_opcoes", "favor_opcao_")
        click pos rw_toque
        assert eval renpy.get_screen("favor_folha").scope["selecionada"] == int(rw_botao[len("favor_opcao_"):]) + 1
        click id "favor_confirmar"
        pause until "Fim da folha de rolagem." timeout 5
        assert eval rw_rol_retorno == int(rw_botao[len("favor_opcao_"):]) + 1

# RENPY_VARIANT="phone small touch mobile" testa também os construtores de tela.
init python:
    def rw_teste_rolagem_toque():
        import renpy.pygame as pygame
        for fabrica, classe in ((renpy.ui._viewport, _ListaToque), (renpy.ui._vpgrid, _GradeToque)):
            if renpy.variant("touch"):
                assert fabrica.function is classe
            lista = classe(draggable=True, **({"cols": 2} if classe is _GradeToque else {}))
            lista.width = lista.height = 600
            lista.xadjustment.range = lista.yadjustment.range = 1000
            # Sem movimento intermediário, a soltura não pode chegar à ação de uma linha.
            lista.drag_position = (400, 500)
            fim = pygame.event.Event(pygame.MOUSEBUTTONUP, button=1, mod=0, pos=(150, 100))
            try:
                lista.event(fim, 150, 100, 0.1)
            except renpy.IgnoreEvent:
                pass
            else:
                raise AssertionError("A lista deixou passar o fim do arrasto")
            assert (lista.xadjustment.value, lista.yadjustment.value) == (250, 400)
            assert lista.drag_position is None
            for rx, ry, x, y in ((0, 1000, 430, 500), (1000, 0, 400, 530),
                                 (0, 0, 430, 530), (0, 1000, 400, 486)):
                lista.xadjustment.range, lista.yadjustment.range = rx, ry
                lista.drag_position = (400, 500)
                # Um desvio no eixo fixo ou tremor curto deve chegar ao botão.
                fim = pygame.event.Event(pygame.MOUSEBUTTONUP, button=1, mod=0, pos=(x, y))
                lista.event(fim, x, y, 0.1)
                assert lista.drag_position is None
        return True

screen rw_lista_so_toque():
    viewport:
        id "lista_toque"
        draggable "touch"
        ysize 200
        null height 600

testsuite rolagem_gesto_curto:
    testcase gesto_sem_movimento_intermediario:
        assert eval rw_teste_rolagem_toque()

    testcase lista_so_no_toque:
        parameter toque = [False, True]
        $ rw_variantes_antes = config.variants
        $ rw_rol_variantes(toque)
        run Show("rw_lista_so_toque")
        pause until screen "rw_lista_so_toque"
        assert eval bool(renpy.get_widget("rw_lista_so_toque", "lista_toque").draggable) == toque
        run Hide("rw_lista_so_toque")
        $ config.variants = rw_variantes_antes
