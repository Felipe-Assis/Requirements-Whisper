# Save feito no meio de um encontro com Joice antes dos planos novos. O roteiro é o de
# compatibilidade_planos.rpy: joice_base em e6563980, joice_carregado na versão atual.
testsuite joice_base:
    enabled False
    before testcase:
        $ _test.timeout = 45.0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 0

    testcase encontro:
        parameter caso = [(2, "joice_cafe", "Eu pedi um caf"), (3, "joice_casa", "recebe você na sala"), (4, "joice_campus", "tentando fazer tudo na mesma"),
                          (6, "joice_casa", "Separei o desenho antigo"), (7, "joice_passeio", "Gosto dessa sombra"), (8, "joice_casa", "Terminei uma sequ")]
        $ rw_cj_semana, rw_cj_poi, rw_cj_fala = caso
        $ chosen_job = "saude"
        python:
            for cid in AMIGOS_DATA:
                setattr(store, "contato_" + cid, True)
        $ joice_apresentar()
        $ joice_entrada_semana, joice_convite_casa = 1, True
        $ set_time(*im_dados(rw_cj_semana)["inicio"])
        $ im_iniciar(rw_cj_semana)
        $ im_local = rw_cj_poi
        run Call("im_executar", rw_cj_semana, ("acao", rw_cj_poi, "conversar", "joice"))
        advance until eval rw_cj_fala in (_last_say_what or "")
        run FileSave("joice-%d" % rw_cj_semana, page="planos", confirm=False)
        pause 0.3
        assert eval renpy.can_load("planos-joice-%d" % rw_cj_semana)

    # Este save sai de 80b1ce68, a última versão com o tapete visto de perto.
    testcase tapete_de_perto:
        $ chosen_job, joice_conhecida, joice_convite_casa, joice_entrada_semana = "saude", True, True, 1
        $ set_time(*im_dados(3)["inicio"])
        $ im_iniciar(3)
        $ im_local = "joice_casa"
        run Call("im_executar", 3, ("acao", "joice_casa", "conversar", "joice"))
        advance until "Estou tentando fazer uma pe"
        assert eval plano_nome().startswith("joice_tapete_")
        run FileSave("joice-tapete", page="planos", confirm=False)
        pause 0.3

testsuite joice_carregado:
    enabled False
    before testcase:
        $ _test.timeout = 45.0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"

    testcase encontro:
        parameter semana = [2, 3, 4, 6, 7, 8]
        run FileLoad("joice-%d" % semana, page="planos", confirm=False)
        pause until screen "say"
        pause 1.0
        $ rw_planos_foto("joice-s%d-0-carregado" % semana)
        advance
        pause 1.0
        advance until screen "choice"
        pause 1.0
        $ rw_planos_foto("joice-s%d-1-menu" % semana)
        # A pose nova fica no lugar que o encontro dá a ela, sem herdar o do save.
        assert eval im_semana_atual == semana and renpy.showing("joice")
        assert eval 0.35 < rw_planos_zoom("joice") < 0.95
        click id "choice_opcao_1"
        pause 1.0
        $ rw_planos_foto("joice-s%d-2-depois" % semana)
        assert eval renpy.get_screen("say") or renpy.get_screen("choice")

    testcase tapete_de_perto:
        run FileLoad("joice-tapete", page="planos", confirm=False)
        pause until screen "say"
        pause 1.0
        $ rw_planos_foto("joice-tapete-0-carregado")
        advance until screen "choice"
        click "Continuar a conversa"
        pause 0.5
        advance until screen "choice"
        click "Ouvir por que"
        pause 1.0
        $ rw_planos_foto("joice-tapete-1-depois")
        # Ao mostrar Joice de novo, o fundo e o tamanho dela mudam juntos.
        assert eval plano_nome().startswith("joice_chao_") and abs(rw_planos_zoom("joice") - 0.40) < 0.02
