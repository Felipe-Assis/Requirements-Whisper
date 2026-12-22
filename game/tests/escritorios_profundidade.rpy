# O móvel fica na frente das pessoas, sai para o artefato e volta; as peças coladas
# na câmera saem para o cena_olhar.
testsuite escritorios_profundidade:
    testcase coworking_em_planos:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"
        run Jump("st_01_chegada")
        advance until "Eu sou a Tainá"
        assert eval renpy.showing("cenario_meio")
        assert eval renpy.get_zorder_list("master")[-1][0] == "cenario_meio"
        assert eval renpy.get_attributes("frente", layer="frente") == ("startup_coworking_chegada",)
        advance until "Na tela da esquerda"
        assert eval not renpy.showing("cenario_meio")
        advance until "Agora a parte menos bonita"
        assert eval renpy.showing("cenario_meio")
        advance until "Agora o desafio"
        # As métricas são desenhadas na tela do notebook, por cima da mesa.
        assert eval dict(renpy.get_zorder_list("master"))["coworking_conteudo"] > dict(renpy.get_zorder_list("master"))["cenario_meio"]
        advance until screen "choice"
        click "As avaliações dos estudantes. Quero entender o que está dando errado."
        advance until screen "cena_olhar"
        assert eval renpy.showing("cenario_meio") and not renpy.get_showing_tags("frente")
