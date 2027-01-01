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
        run Show("rw_tampa_resposta")
        pause until screen "rw_tampa_resposta"
        pause .2
        assert eval {i for i, tela, area in rw_opcoes_cobertas() if tela == "rw_tampa_resposta"} == {0, 1, 2}
        run Hide("rw_tampa_resposta")
        $ persistent.texto_maior = False
        run MainMenu(confirm=False)
        pause until screen "main_menu"
