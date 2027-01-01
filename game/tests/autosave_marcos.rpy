label rw_teste_autosave:
    $ chosen_job = "saude"
    "Início do teste de autosave."
    $ inventario.append("medalha_estudioso")
    "Conquista obtida no teste."
    call im_ponto_parada(1) from _rw_teste_autosave_semana
    return

init python:
    def rw_aviso_chegada(chegada):
        telas = [n for n in ("say", "lugar_titulo", "ladeira_camera", "autosave_feedback") if renpy.get_screen(n)]
        assert (chegada in telas) if chegada else ("say" in telas), (chegada, telas, store.LUGAR_TITULO_TEMPO)
        return True

label rw_teste_autosave_chegada:
    $ chosen_job = "saude"
    # Bem mais que os 2,1 s que o caso espera: com a máquina cheia, 2,4 s acabavam antes.
    $ LUGAR_TITULO_TEMPO = 4.0
    $ autosave_solicitar("Semana 1 concluída")
    if renpy._rw_autosave_chegada == "lugar_titulo":
        $ lugar_titulo_chegar("mercado")
    elif renpy._rw_autosave_chegada == "ladeira_camera":
        call screen ladeira_camera(4.0)
    "Depois da chegada."
    return

testsuite autosave_marcos:
    before testcase:
        $ renpy._rw_autosave_test_prefs = (config.autosave_prefix_callback, config.has_autosave, persistent.autosave_marcos)
        $ config.autosave_prefix_callback = lambda: "rw-autosave-marcos-"

    after testcase:
        $ LUGAR_TITULO_TEMPO = 0
        $ config.autosave_prefix_callback, config.has_autosave, persistent.autosave_marcos = renpy._rw_autosave_test_prefs
        $ renpy.unlink_save("rw-autosave-marcos-1")
        $ renpy.unlink_save("rw-autosave-marcos-2")
        $ renpy.unlink_save("rw-autosave-marcos-saida")

    # A partida é salva na hora. O aviso espera a chegada e só então conta o tempo; sem chegada, entra logo.
    testcase aviso_espera_a_chegada:
        parameter chegada = ["lugar_titulo", "ladeira_camera", None]
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        $ persistent.autosave_marcos = True
        $ renpy.unlink_save("rw-autosave-marcos-1")
        $ renpy._rw_autosave_chegada = chegada
        run Start("rw_teste_autosave_chegada")
        pause until screen "autosave_feedback" timeout 5
        pause 0.2
        assert eval rw_aviso_chegada(chegada)
        assert eval renpy.can_load("rw-autosave-marcos-1")
        if eval chegada:
            assert eval renpy.get_screen(chegada)
            assert eval not renpy.get_widget("autosave_feedback", "autosave_feedback_texto")
            pause 1.9
            assert eval renpy.get_screen(chegada)
            assert screen "autosave_feedback"
            assert eval not renpy.get_widget("autosave_feedback", "autosave_feedback_texto")
        pause until "Depois da chegada." timeout 9
        assert eval renpy.get_widget("autosave_feedback", "autosave_feedback_texto")
        pause 1.0
        assert eval renpy.get_widget("autosave_feedback", "autosave_feedback_texto")
        pause until not screen "autosave_feedback" timeout 3

    testcase aviso_espera_fechar_a_mochila:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start("rw_teste_autosave")
        pause until screen "say"
        run Show("inventory_screen")
        run Show("autosave_feedback")
        pause 0.2
        assert eval not renpy.get_widget("autosave_feedback", "autosave_feedback_texto")
        pause 1.9
        assert screen "autosave_feedback"
        click id "inventory_fechar"
        pause until not screen "inventory_screen"
        assert eval renpy.get_widget("autosave_feedback", "autosave_feedback_texto")
        pause until not screen "autosave_feedback" timeout 3

    testcase preferencia_e_retomada:
        parameter ligado = [True, False]
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        $ persistent.autosave_marcos = not ligado
        run ShowMenu("preferences")
        pause until screen "preferences"
        click id "pref_pagina_salvar"
        if eval ligado:
            click id "pref_autosave_marcos"
        else:
            click id "pref_autosave_marcos_nao"
        assert eval persistent.autosave_marcos == ligado
        click id "menu_voltar"
        pause until screen "main_menu"
        $ renpy.unlink_save("rw-autosave-marcos-1")
        $ renpy.unlink_save("rw-autosave-marcos-2")
        run Start("rw_teste_autosave")
        pause until "Início do teste de autosave."
        assert eval not renpy.can_load("rw-autosave-marcos-1")
        advance until "Conquista obtida no teste."
        assert eval renpy.can_load("rw-autosave-marcos-1") == ligado
        if eval ligado:
            assert eval renpy.slot_json("rw-autosave-marcos-1")["_save_name"].startswith("Conquista")
            assert eval FileJson("rw-autosave-marcos-1", "rw_retomada", slot=True) == retomada_contexto()
            assert screen "autosave_feedback"
            pause until not screen "autosave_feedback"
        else:
            assert not screen "autosave_feedback"
        advance until screen "agenda_virada"
        pause 0.3
        click id "agenda_virada_comecar"
        pause until screen "im_parada"
        assert eval renpy.can_load("rw-autosave-marcos-2") == ligado
        if eval ligado:
            assert eval renpy.slot_json("rw-autosave-marcos-1")["_save_name"] == "Semana 1 concluída"
            assert eval FileJson("rw-autosave-marcos-1", "rw_retomada", slot=True)["semana_concluida"] == 1
            assert screen "autosave_feedback"
            $ renpy._rw_conquista = renpy.slot_json("rw-autosave-marcos-2")
            run Rollback()
            pause until screen "agenda_virada"
            click id "agenda_virada_comecar"
            pause until screen "im_parada"
            assert not screen "autosave_feedback"
            assert eval renpy.slot_json("rw-autosave-marcos-2") == renpy._rw_conquista
            assert eval not renpy.can_load("rw-autosave-marcos-3")
            $ renpy._rw_semana = renpy.slot_json("rw-autosave-marcos-1")
            $ inventario.remove("medalha_estudioso")
            run FileLoad("rw-autosave-marcos-1", slot=True, confirm=False)
            pause until eval "medalha_estudioso" in inventario
            run Function(renpy.restart_interaction)
            pause 0.2
            assert screen "im_parada"
            assert eval renpy.slot_json("rw-autosave-marcos-1") == renpy._rw_semana
            assert eval autosave_pendente is None
            assert not screen "autosave_feedback"
            $ inventario.remove("medalha_estudioso")
            run FileLoad("rw-autosave-marcos-2", slot=True, confirm=False)
            pause until eval "medalha_estudioso" in inventario
            run Function(renpy.restart_interaction)
            pause 0.2
            assert eval renpy.get_screen("say") is not None or renpy.get_screen("choice") is not None
            assert eval renpy.slot_json("rw-autosave-marcos-1") == renpy._rw_semana
            assert eval autosave_pendente is None
            assert not screen "autosave_feedback"

    testcase automatico_estragado_nao_impede_o_marco:
        parameter defeito = ["raiz", "retomada"]
        if not screen "main_menu":
            run MainMenu(confirm=False, save=False)
        pause until screen "main_menu"
        $ persistent.autosave_marcos = True
        run Start("rw_d4_marcos")
        pause until "Antes do marco."
        python:
            # No segundo caso, só o resumo está errado: partida e nome são os do marco que vem.
            rw_json = "[1]" if defeito == "raiz" else __import__("json").dumps(
                {"rw_partida": autosave_partida, "_save_name": "Semana 1 concluída", "rw_retomada": [1]})
            renpy.save("rw-autosave-marcos-1")
            renpy._rw_estragado = rw_partida_defeito(rw_json, "rw-autosave-marcos-1")
            rw_partida_escrever("rw-autosave-marcos-1", renpy._rw_estragado)
        advance until "Primeiro marco."
        assert screen "autosave_feedback"
        assert eval partida_resumo("rw-autosave-marcos-1")["motivo"] == "Semana 1 concluída" and partida_resumo("rw-autosave-marcos-1")["contexto"]
        assert eval rw_partida_bytes("rw-autosave-marcos-2") == renpy._rw_estragado
        # Antes de escolher a vaga, sair não troca uma saída que ainda abre e pode ser de outra partida.
        python:
            rw_partida_escrever("rw-autosave-marcos-saida", renpy._rw_estragado)
            store.chosen_job = ""
            if defeito == "raiz":
                autosave_saida()
        assert eval rw_partida_bytes("rw-autosave-marcos-saida") == renpy._rw_estragado
        # Com a vaga escolhida, a saída é desta partida.
        python:
            store.chosen_job = "corporativo"
            autosave_saida()
        assert eval partida_dados("rw-autosave-marcos-saida").get("rw_partida") == autosave_partida

    testcase conclusao_da_ultima_semana:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        $ persistent.autosave_marcos = True
        $ renpy.unlink_save("rw-autosave-marcos-1")
        run Start("scene_epilogo_conquistas_final")
        advance until screen "choice"
        click "Agradecer e guardar o plano"
        advance until screen "epilogo_quarto"
        assert eval renpy.slot_json("rw-autosave-marcos-1")["_save_name"] == "Semana 8 concluída"
        assert screen "autosave_feedback"

    testcase nenhuma_confirmacao_quando_o_motor_nao_grava:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        $ persistent.autosave_marcos = True
        $ renpy.unlink_save("rw-autosave-marcos-1")
        run Start("rw_teste_autosave")
        pause until "Início do teste de autosave."
        $ config.has_autosave = False
        advance until "Conquista obtida no teste."
        assert eval not renpy.can_load("rw-autosave-marcos-1")
        assert not screen "autosave_feedback"
