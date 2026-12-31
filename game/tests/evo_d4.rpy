init python:
    def rw_d4_prefixo():
        # O SDK pode desistir da gravação em segundo plano depois do clique.
        renpy._d4_pedidos += 1
        return "rw-d4-"

    def rw_d4_slots():
        return {s: renpy.slot_json(s) for s in renpy.list_slots("rw-d4-")}

    def rw_d4_falha(*args, **kwargs):
        if renpy._d4_disco:
            raise OSError(28, "Disco cheio")
        raise Exception("Sem destino para gravar")

label rw_d4_marcos:
    $ chosen_job = "saude"
    "Antes do marco."
    $ autosave_solicitar("Semana 1 concluída")
    "Primeiro marco."
    "Depois do marco."
    $ autosave_solicitar("Semana 2 concluída")
    "Segundo marco."
    return

label rw_d4_escolhas:
    $ rw_d4_n = 0
    while rw_d4_n < 11:
        menu:
            "Continuar no teste":
                $ rw_d4_n += 1
            "Encerrar o teste":
                return
    $ rw_d4_texto = renpy.input("Digite um texto.")
    "Texto recebido."
    return

testsuite evo_d4:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False, save=False)
        pause until screen "main_menu"
        $ renpy._d4_prefs = (config.autosave_prefix_callback, persistent.autosave_marcos, persistent._file_page)
        $ renpy._d4_pedidos = 0
        $ config.autosave_prefix_callback = rw_d4_prefixo
        $ persistent.autosave_marcos = True

    after testcase:
        pause until eval renpy.loadsave.autosave_not_running.is_set()
        $ config.autosave_prefix_callback, persistent.autosave_marcos, persistent._file_page = renpy._d4_prefs
        python hide:
            for slot in rw_d4_slots():
                renpy.unlink_save(slot)
            renpy.unlink_save("9-6")

    testcase onze_menus_e_entrada:
        parameter ligado = [True, False]
        $ persistent.autosave_marcos = ligado
        run Start("rw_d4_marcos")
        advance until "Primeiro marco."
        $ renpy._d4_antes = rw_d4_slots()
        assert eval len(renpy._d4_antes) == int(ligado) and config.autosave_slots == 10
        run Jump("rw_d4_escolhas")
        click "Continuar no teste" until screen "input"
        type "teste"
        keysym "K_RETURN"
        pause until "Texto recebido."
        pause until eval renpy.loadsave.autosave_not_running.is_set()
        assert eval rw_d4_n == 11 and rw_d4_texto == "teste"
        assert eval rw_d4_slots() == renpy._d4_antes

    testcase salvar_cancelar_e_carregar:
        parameter ligado = [True, False]
        $ persistent.autosave_marcos = ligado
        run Start("rw_d4_marcos")
        pause until "Antes do marco."
        $ renpy._d4_pedidos = 0
        run FileSave("6", page="9", confirm=False)
        assert eval not rw_d4_slots()
        $ persistent._file_page = "9"
        $ renpy._d4_manual = renpy.slot_json("9-6")
        run ShowMenu("save")
        click id "slot_6"
        click id "partida_salvar"
        pause until screen "confirm"
        click "Não"
        pause until not screen "confirm"
        assert eval renpy.slot_json("9-6") == renpy._d4_manual and not rw_d4_slots()
        run ShowMenu("load")
        click id "slot_6"
        click id "partida_continuar"
        pause until screen "confirm"
        pause until eval renpy.loadsave.autosave_not_running.is_set()
        assert eval not rw_d4_slots() and not renpy._d4_pedidos
        click "Não"
        pause until not screen "confirm"
        assert eval not rw_d4_slots()
        click id "partida_continuar"
        click "Sim"
        pause until not screen "load"
        pause until "Antes do marco."
        pause until eval renpy.loadsave.autosave_not_running.is_set()
        assert eval not rw_d4_slots() and not renpy._d4_pedidos

    testcase voltar_a_fala:
        parameter carregar = [False, True]
        run Start("rw_d4_marcos")
        advance until "Primeiro marco."
        $ renpy._d4_antes = rw_d4_slots()
        advance until "Depois do marco."
        if eval carregar:
            run FileLoad("rw-d4-1", slot=True, confirm=False)
        else:
            run Rollback()
        pause until "Primeiro marco."
        $ renpy.restart_interaction()
        pause 0.2
        assert not screen "autosave_feedback"
        advance until "Depois do marco."
        assert eval rw_d4_slots() == renpy._d4_antes and autosave_pendente is None
        if not eval carregar:
            run Rollback() until "Antes do marco."
            advance until "Primeiro marco."
            assert not screen "autosave_feedback"
            assert eval len(rw_d4_slots()) == 1
        advance until "Segundo marco."
        assert eval len(rw_d4_slots()) == 2 and renpy.slot_json("rw-d4-1")["_save_name"] == "Semana 2 concluída"

    testcase refazer_marco_em_outro_caminho:
        run Start("rw_d4_marcos")
        pause until "Antes do marco."
        run FileSave("6", page="9", confirm=False)
        advance until "Segundo marco."
        $ renpy._d4_segundo = renpy.slot_json("rw-d4-1")
        run FileLoad("6", page="9", confirm=False)
        pause until "Antes do marco."
        $ player_name = "Outro caminho"
        advance until "Primeiro marco."
        assert not screen "autosave_feedback"
        assert eval len(rw_d4_slots()) == 2 and renpy.slot_json("rw-d4-2") == renpy._d4_segundo
        assert eval renpy.slot_json("rw-d4-1")["_save_name"] == "Semana 1 concluída"
        $ player_name = "Depois"
        run FileLoad("rw-d4-1", slot=True, confirm=False)
        pause until eval player_name == "Outro caminho"
        assert not screen "autosave_feedback"
        run MainMenu(confirm=False)
        pause until screen "main_menu"
        assert eval not renpy.can_load("rw-d4-saida")
        run Start("rw_d4_marcos")
        advance until "Primeiro marco."
        assert screen "autosave_feedback"
        assert eval len(rw_d4_slots()) == 3 and renpy.slot_json("rw-d4-3") == renpy._d4_segundo

    testcase refazer_o_decimo_marco:
        run Start("rw_d4_marcos")
        pause until "Antes do marco."
        run FileSave("6", page="9", confirm=False)
        advance until "Primeiro marco."
        python hide:
            for i in range(2, 11):
                autosave_solicitar("Marco extra %d" % i)
                autosave_gravar_pendente()
        $ renpy._d4_antes = rw_d4_slots()
        assert eval len(renpy._d4_antes) == 10 and renpy._d4_antes["rw-d4-10"]["_save_name"] == "Semana 1 concluída"
        run FileLoad("6", page="9", confirm=False)
        pause until "Antes do marco."
        $ player_name = "Novo caminho"
        advance until "Primeiro marco."
        assert not screen "autosave_feedback"
        $ renpy._d4_refeito = renpy.slot_json("rw-d4-1")
        assert eval renpy._d4_refeito["_save_name"] == "Semana 1 concluída"
        assert eval renpy.loadsave.get_save_data("rw-d4-1")["player_name"] == "Novo caminho"
        assert eval len(rw_d4_slots()) == 10
        assert eval all(renpy.slot_json("rw-d4-%d" % (i + 1)) == renpy._d4_antes["rw-d4-%d" % i] for i in range(1, 10))
        advance until "Segundo marco."
        assert screen "autosave_feedback"
        assert eval len(rw_d4_slots()) == 10 and renpy.slot_json("rw-d4-2") == renpy._d4_refeito

    testcase refazer_com_lacuna:
        run Start("rw_d4_marcos")
        advance until "Segundo marco."
        $ renpy.unlink_save("rw-d4-1")
        $ autosave_solicitar("Semana 1 concluída")
        $ autosave_gravar_pendente()
        assert eval list(rw_d4_slots()) == ["rw-d4-1"]
        assert not screen "autosave_feedback"

    testcase saida_preserva_marcos:
        run Start("rw_d4_marcos")
        advance until "Primeiro marco."
        python hide:
            for i in range(2, 11):
                renpy.copy_save("rw-d4-1", "rw-d4-%d" % i)
        $ renpy._d4_antes = rw_d4_slots()
        assert eval len(renpy._d4_antes) == 10
        $ persistent.autosave_marcos = False
        run Function(renpy.display.interface.quit_event)
        pause until screen "confirm"
        assert eval renpy.can_load("rw-d4-saida")
        assert eval renpy.slot_json("rw-d4-saida")["rw_retomada"] == retomada_contexto()
        click "Não"
        pause until not screen "confirm"
        $ renpy._d4_saida = renpy.slot_json("rw-d4-saida")
        advance until "Depois do marco."
        run ShowMenu("load")
        pause until screen "load"
        run MainMenu()
        pause until screen "confirm"
        assert eval renpy.slot_json("rw-d4-saida") != renpy._d4_saida
        $ renpy._d4_saida = renpy.slot_json("rw-d4-saida")
        click "Sim"
        pause until screen "main_menu"
        assert eval renpy.slot_json("rw-d4-saida") == renpy._d4_saida
        assert eval len(rw_d4_slots()) == 11 and all(renpy.slot_json(s) == dados for s, dados in renpy._d4_antes.items())
        assert eval FileSaveName(gui.file_slot_cols * gui.file_slot_rows, page="auto") == "Ao sair do jogo"
        run FileLoad(gui.file_slot_cols * gui.file_slot_rows, page="auto")
        pause until "Depois do marco."
        assert not screen "autosave_feedback"

    testcase partida_nova_sem_vaga:
        run Start("rw_d4_marcos")
        pause until "Antes do marco."
        run MainMenu()
        click "Sim"
        pause until screen "main_menu"
        $ renpy._d4_saida = renpy.slot_json("rw-d4-saida")
        assert eval renpy._d4_saida["rw_retomada"]["rota"] == "saude"
        run Start()
        pause until screen "say"
        assert eval not chosen_job
        run MainMenu()
        click "Sim"
        pause until screen "main_menu"
        assert eval renpy.slot_json("rw-d4-saida") == renpy._d4_saida

    testcase falha_de_gravacao:
        parameter disco = [True, False]
        run Start("rw_d4_marcos")
        advance until "Primeiro marco."
        $ renpy._d4_antes = rw_d4_slots()
        advance until "Depois do marco."
        $ renpy._d4_disco = disco
        python hide:
            destino = type(renpy.loadsave.location)
            gravar = destino.save
            try:
                destino.save = rw_d4_falha
                autosave_solicitar("Teste de falha" if renpy._d4_disco else "Semana 1 concluída")
                autosave_gravar_pendente()
                autosave_saida()
            finally:
                destino.save = gravar
        assert not screen "autosave_feedback"
        assert eval rw_d4_slots() == renpy._d4_antes
        advance until "Segundo marco."
        assert screen "autosave_feedback"
