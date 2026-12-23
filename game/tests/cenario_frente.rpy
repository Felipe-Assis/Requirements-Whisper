label rw_frente_expressao:
    $ quick_menu = False
    scene expression "bg quarto_manha" as bg
    "Quarto por expressão."
    scene bg escritorio_chegada_perto
    "Só com a mesa."
    scene bg escritorio_interior_tarde
    "Plano aberto."
    return

label rw_frente_planos:
    $ quick_menu = False
    scene bg quarto_manha
    "Planos juntos."
    $ cam25_foco(0.75, t=0.2)
    "Planos separados."
    $ cam25_sai(0.2)
    "Planos de volta."
    scene bg quarto_noite
    "Outro fundo."
    return

testsuite cenario_frente:
    # Um nome errado no registro não dá erro no jogo: a camada só deixa de aparecer.
    testcase registro_completo:
        python:
            for nome, dados in CENARIO_FRENTE.items():
                assert renpy.has_image("bg " + nome, exact=True), nome
                arquivos = [dados[c] for c in ("arquivo", "meio") if c in dados]
                assert arquivos, nome
                for arquivo in arquivos:
                    assert renpy.loadable(arquivo), arquivo
                    assert renpy.image_size(arquivo) == (config.screen_width, config.screen_height), arquivo

    # Com a câmera, o fundo perde o que está no plano do meio; senão a cama aparece duas vezes.
    testcase limpo_com_camera:
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Jump("rw_frente_planos")
        pause until "Planos juntos."
        assert eval renpy.get_attributes("meio", layer="meio") == ("quarto_manha",)
        $ renpy._rw_base = cam25_fundo_base()
        advance until "Planos separados."
        pause 0.5
        assert eval renpy.showing("bg quarto_manha") and cam25_fundo_base() != renpy._rw_base
        advance until "Planos de volta."
        pause 0.5
        assert eval renpy.get_attributes("meio", layer="meio") == ("quarto_manha",)
        advance until "Outro fundo."
        assert eval renpy.get_attributes("meio", layer="meio") is None

    # O dono recusou as peças de borda em todos os cenários: só os refeitos em planos têm camada.
    testcase sem_barreira_no_resto:
        assert eval set(CENARIO_FRENTE) - FRENTES_SAUDE == {"campus_sala_dia", "escritorio_chegada_perto", "quarto_manha", "quarto_manha_cabeceira", "transito_noite", "startup_coworking_chegada", "compasso_escritorio_chegada", "empresa_cafe_tarde_balcao", "refeitorio_tarde_perto", "torre_reuniao_mesa", "startup_coworking_mesa_tarde", "startup_coworking_mesa_noite", "startup_mesa_visita_noite", "campus_sala_estudo", "campus_sala_noite", "mostra_palco", "favor_pontes_fazer_g3", "favor_pontes_fazer_g3_noite"}

    testcase fundo_por_expressao:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Jump("rw_frente_expressao")
        pause until "Quarto por expressão."
        assert eval renpy.get_attributes("meio", layer="meio") == ("quarto_manha",) and renpy.get_attributes("frente", layer="frente") is None
        advance until "Só com a mesa."
        # O fundo em cena vai para o save.
        run FileSave("rw_cenario_frente", confirm=False)
        assert eval renpy.get_attributes("meio", layer="meio") == ("escritorio_chegada_perto",)
        assert eval renpy.get_attributes("frente", layer="frente") is None
        advance until "Plano aberto."
        assert eval renpy.get_attributes("meio", layer="meio") is None
