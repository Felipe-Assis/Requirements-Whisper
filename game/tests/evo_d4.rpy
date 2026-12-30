init python:
    def rw_d4_prefixo():
        # O SDK pode desistir da gravação em segundo plano depois do clique.
        renpy._d4_pedidos += 1
        return "rw-d4-"

    def rw_d4_slots():
        return {s: renpy.slot_json(s) for s in renpy.list_slots("rw-d4-")}

    def rw_d4_falha(*args, **kwargs):
        raise OSError(28, "Disco cheio")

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
        run ShowMenu("load")
        click id "slot_6"
        pause until screen "confirm"
        pause until eval renpy.loadsave.autosave_not_running.is_set()
        assert eval not rw_d4_slots() and not renpy._d4_pedidos
        click "Não"
        pause until not screen "confirm"
        assert eval not rw_d4_slots()
        click id "slot_6"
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
        advance until "Segundo marco."
        assert eval len(rw_d4_slots()) == 2 and renpy.slot_json("rw-d4-1")["_save_name"] == "Semana 2 concluída"

    testcase saida_preserva_marcos:
        run Start("rw_d4_marcos")
        advance until "Primeiro marco."
        python hide:
            for i in range(2, 11):
                renpy.copy_save("rw-d4-1", "rw-d4-%d" % i)
        $ renpy._d4_antes = rw_d4_slots()
        assert eval len(renpy._d4_antes) == 10
        $ persistent.autosave_marcos = False
        run config.quit_action
        pause until screen "confirm"
        assert eval rw_d4_slots() == renpy._d4_antes
        # Executa a confirmação de fechar a janela, sem encerrar o runner.
        python hide:
            sair = renpy.quit
            try:
                renpy.quit = lambda **kwargs: None
                renpy.run(renpy.get_screen("confirm").scope["yes_action"])
            finally:
                renpy.quit = sair
        pause until not screen "confirm"
        assert eval renpy.slot_json("rw-d4-saida")["rw_retomada"] == retomada_contexto()
        advance until "Depois do marco."
        run ShowMenu("load")
        pause until screen "load"
        run MainMenu()
        click "Sim"
        pause until screen "main_menu"
        assert eval len(rw_d4_slots()) == 11 and all(renpy.slot_json(s) == dados for s, dados in renpy._d4_antes.items())
        assert eval FileSaveName(gui.file_slot_cols * gui.file_slot_rows, page="auto") == "Ao sair do jogo"
        run FileLoad(gui.file_slot_cols * gui.file_slot_rows, page="auto")
        pause until "Depois do marco."
        assert not screen "autosave_feedback"

    testcase falha_de_gravacao:
        run Start("rw_d4_marcos")
        advance until "Primeiro marco."
        $ renpy._d4_antes = rw_d4_slots()
        advance until "Depois do marco."
        python hide:
            destino = type(renpy.loadsave.location)
            gravar = destino.save
            try:
                destino.save = rw_d4_falha
                autosave_solicitar("Disco cheio")
                autosave_gravar_pendente()
            finally:
                destino.save = gravar
        assert not screen "autosave_feedback"
        assert eval rw_d4_slots() == renpy._d4_antes
        advance until "Segundo marco."
        assert screen "autosave_feedback"
