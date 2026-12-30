label evo_parada_sete:
    $ chosen_job = "corporativo"
    $ rede_convite = False
    $ escritas["co_reabrir"] = {"status": "pendente"}
    call im_ponto_parada(7) from _evo_parada_sete
    return

testsuite evo_retomada:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        $ renpy._evo_auto = (config.autosave_prefix_callback, persistent.autosave_marcos)
        $ config.autosave_prefix_callback = lambda: "evo-auto-"
        $ persistent.autosave_marcos = True
        $ renpy.unlink_save("evo-auto-1")

    after testcase:
        $ config.autosave_prefix_callback, persistent.autosave_marcos = renpy._evo_auto
        $ renpy.unlink_save("rw-evo-manual")
        $ renpy.unlink_save("evo-auto-1")
        $ renpy.unlink_save("evo-auto-2")

    testcase dois_slots:
        run Start()
        pause until screen "say"
        assert eval not retomada_contexto()["rota"]
        $ chosen_job = "startup"
        $ agenda_entrar_semana(3)
        $ registrar("st_reg_elicitacao")
        $ escritas[ST_ESCRITA_ID] = {"status": "pendente", "req": "rascunho privado"}
        $ renpy.retain_after_load()
        run FileSave("rw-evo-manual", slot=True, confirm=False)
        $ chosen_job = "corporativo"
        $ agenda_entrar_semana(4)
        $ agenda_reservar(4, "quinta", "aula")
        $ renpy.force_autosave(block=True)
        $ evo_manual = FileJson("rw-evo-manual", "rw_retomada", slot=True)
        $ evo_auto = FileJson("evo-auto-1", "rw_retomada", slot=True)
        assert eval evo_manual["rota"] == "startup" and evo_manual["semana"] == 3
        assert eval evo_manual["assunto"] == "histórias e critérios" and evo_manual["feito"] == "Da queixa ao requisito"
        assert eval "rascunho" in evo_manual["pendencia"] and "critério" in evo_manual["proximo"]
        assert eval "privado" not in str(evo_manual)
        assert eval evo_auto["rota"] == "corporativo" and evo_auto["semana"] == 4
        assert eval "Compasso" in evo_auto["assunto"] and not evo_auto["feito"]
        assert eval "agenda" in evo_auto["pendencia"] and "mentoria" in evo_auto["proximo"]
        assert eval FileJson("evo-auto-1", "_ctime", slot=True) and renpy.slot_screenshot("rw-evo-manual")
        run FileLoad("rw-evo-manual", slot=True, confirm=False)
        pause until eval chosen_job == "startup"
        assert eval retomada_contexto() == FileJson("rw-evo-manual", "rw_retomada", slot=True)
        assert eval FileJson("evo-auto-1", "rw_retomada", slot=True)["rota"] == "corporativo"

    testcase agenda_da_proxima_semana:
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"
        run Call("im_ponto_parada", 2)
        advance until screen "agenda_virada"
        $ agenda_reservar(3, "quinta", "aula")
        assert eval agenda_pendente(3)
        click id "agenda_virada_comecar"
        pause until screen "im_parada"
        $ evo_marco = FileJson("evo-auto-1", "rw_retomada", slot=True)
        assert eval evo_marco["semana_concluida"] == 2 and evo_marco["proxima_semana"] == 3
        assert eval "agenda" in evo_marco["pendencia"]

    testcase fim_da_setima:
        run Start("evo_parada_sete")
        advance until screen "agenda_virada"
        click id "agenda_virada_comecar"
        pause until screen "im_parada"
        click id "im_parada_salvar"
        pause until screen "save"
        run FileSave("rw-evo-manual", slot=True, confirm=False)
        $ evo_marco = FileJson("evo-auto-1", "rw_retomada", slot=True)
        assert eval evo_marco == FileJson("rw-evo-manual", "rw_retomada", slot=True)
        assert eval evo_marco["semana"] == evo_marco["semana_concluida"] == 7 and evo_marco["proxima_semana"] == 8
        assert eval evo_marco["assunto"] == "testes e segurança" and evo_marco["proximo"] == "implantação do Compasso"
        assert eval "rascunho" in evo_marco["pendencia"]
        click id "menu_voltar"
        pause until screen "im_parada"
        click id "im_parada_continuar"
        pause until screen "im_indicador_dia"
        assert eval retomada_contexto()["semana"] == 8 and retomada_contexto()["semana_concluida"] is None

    testcase epilogo:
        run Start("scene_epilogo_conquistas_final")
        advance until screen "choice"
        $ evo_fim = FileJson("evo-auto-1", "rw_retomada", slot=True)
        assert eval evo_fim["semana"] == evo_fim["semana_concluida"] == 8
        assert eval evo_fim["proxima_semana"] is None and "estágio" in evo_fim["proximo"]
