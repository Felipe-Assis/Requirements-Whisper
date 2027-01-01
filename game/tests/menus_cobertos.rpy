init python:
    def rw_opcoes_cobertas():
        """Confere as áreas de foco já recortadas pela rolagem do menu."""
        opcoes = {renpy.get_widget("choice", "choice_opcao_%d" % i): i
            for i in range(len(renpy.get_screen("choice").scope["items"]))}
        areas = [f for f in renpy.display.focus.focus_list if f.widget in opcoes]
        assert areas, "Menu sem opções visíveis"
        telas = renpy.game.context().scene_lists.layers["screens"]
        indice = next(i for i, e in enumerate(telas) if e.tag == "choice")
        cobertas = []
        for e in telas[indice + 1:]:
            if not renpy.get_screen(e.tag):
                continue
            # Uma tela acima do menu pode estar vazia ou ter fundo transparente.
            s = renpy.render_to_surface(e.displayable, resize=True)
            for f in areas:
                caixa = tuple(map(int, (f.x, f.y, f.w, f.h)))
                trecho = s.subsurface(caixa)
                if any(trecho.get_at((x, y))[3] for y in range(2, caixa[3], 8)
                        for x in range(2, caixa[2], 8)):
                    cobertas.append((opcoes[f.widget], e.tag, caixa))
        return cobertas

screen rw_tampa_resposta():
    zorder 200
    add Solid("#ffffff")

label rw_menu_com_aviso:
    scene bg escritorio_interior_manha
    show screen chamada_recebida_aviso("copa_tomas", atendida=True, particular=True)
    menu (tipo="conversa"):
        "Eu jogo!":
            pass
        "Eu fico na beira do campo, com a torcida":
            pass
        "Nesse sábado eu não posso":
            pass
    hide screen chamada_recebida_aviso
    return

label rw_menu_com_folha:
    show screen leitura_papel("RF08A", "0 a 2: muito baixa\n3 e 4: baixa\n5: média\n6 e 7: elevada\n8 a 10: muito elevada")
    menu (tipo="trabalho", coluna=LEITURA_OPCOES):
        "Qual caso testa o limite?"
        "Pontuação 2, esperando muito baixa.":
            pass
        "Pontuação 1, esperando muito baixa.":
            pass
        "Pontuação 4, esperando baixa.":
            pass
    hide screen leitura_papel
    return

testsuite menus_cobertos:
    testcase convite_do_campeonato:
        parameter maior = [False, True]
        run Start()
        pause until screen "say"
        $ persistent.texto_maior = maior
        run Jump("rw_menu_com_aviso")
        pause until screen "choice"
        pause .2
        assert eval rw_opcoes_cobertas() == []
        if eval renpy.variant("touch"):
            assert eval renpy.get_widget("choice", "choice_opcao_0").window_size[1] >= 112
        run Show("rw_tampa_resposta")
        pause until screen "rw_tampa_resposta"
        pause .2
        assert eval {i for i, tela, area in rw_opcoes_cobertas() if tela == "rw_tampa_resposta"} == {0, 1, 2}
        run Hide("rw_tampa_resposta")
        $ persistent.texto_maior = False
        run MainMenu(confirm=False)
        pause until screen "main_menu"

    testcase folha_acima_das_respostas:
        if eval renpy.variant("touch"):
            run Start()
            pause until screen "say"
            $ persistent.texto_maior = True
            run Jump("rw_menu_com_folha")
            pause until screen "choice"
            pause .2
            python hide:
                folha = renpy.get_widget("leitura_papel", "leitura_folha")
                lista = renpy.get_widget("choice", "choice_scroll")
                topo = rw_rol_foco(lista).y
                assert topo >= 24 + folha.window_size[1]
                assert lista.yadjustment.range > 0
            $ persistent.texto_maior = False
            run MainMenu(confirm=False)
            pause until screen "main_menu"
