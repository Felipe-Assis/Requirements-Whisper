label evo_parada_sete:
    $ chosen_job = "corporativo"
    $ rede_convite = False
    # A cozinha do sábado e as ligações têm suíte própria (evo_ligacoes).
    $ momentos_vistos = ["outra_vaga"]
    $ ligacoes = {lid: "atendida" for lid in LIGACOES}
    $ escritas["co_reabrir"] = {"status": "pendente", "req": "Reabrir o chamado"}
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
        $ registrar("st_reg_inspecao")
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
        assert eval evo_manual["assunto"] == "histórias e critérios" and evo_manual["feito"] == "Inspeção de requisitos"
        assert eval "rascunho" in evo_manual["pendencia"] and "critério" in evo_manual["proximo"]
        assert eval "privado" not in str(evo_manual)
        assert eval evo_auto["rota"] == "corporativo" and evo_auto["semana"] == 4
        assert eval "Compasso" in evo_auto["assunto"] and evo_auto["feito"] == "Semana 3 concluída"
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
        $ momentos_vistos = ["louca"]
        run Call("im_ponto_parada", 2)
        advance until screen "agenda_virada"
        $ agenda_reservar(3, "quinta", "aula")
        assert eval agenda_pendente(3)
        click id "agenda_virada_comecar"
        pause until screen "im_parada"
        $ evo_marco = FileJson("evo-auto-1", "rw_retomada", slot=True)
        assert eval evo_marco["semana_concluida"] == 2 and evo_marco["proxima_semana"] == 3
        assert eval "agenda" in evo_marco["pendencia"]

    testcase agenda_noite_passada:
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"
        $ agenda_entrar_semana(4)
        $ agenda_reservar(4, "quinta", "aula")
        $ agenda_fechar_noite(4, "terca")
        assert eval "mentoria" in retomada_contexto()["proximo"]
        $ agenda_fechar_noite(4, "quinta")
        assert eval agenda_pendente(4) and not agenda_editavel(4, "quinta")
        assert eval not retomada_contexto()["pendencia"] and "mentoria" not in retomada_contexto()["proximo"]

    testcase rascunho_sem_retomada:
        parameter caso = [("saude", "saude_escrita", 3), ("corporativo", "co_reabrir", 3), ("startup", "st_escrita_valor", 6)]
        run Start()
        pause until screen "say"
        $ chosen_job = caso[0]
        $ agenda_entrar_semana(caso[2])
        $ escritas[caso[1]] = {"status": "pendente", "req": "Texto parcial"}
        assert eval not retomada_contexto()["pendencia"] and "requisito" not in retomada_contexto()["proximo"]

    testcase rascunho_vazio:
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"
        $ agenda_entrar_semana(3)
        $ escritas[ST_ESCRITA_ID] = {"status": "pendente", "req": " ", "crit": ""}
        assert eval not retomada_contexto()["pendencia"] and "requisito" not in retomada_contexto()["proximo"]

    testcase rascunho_deixado_na_sexta:
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"
        $ agenda_entrar_semana(3)
        $ escritas[ST_ESCRITA_ID] = {"status": "pendente", "crit": "Conferir o total"}
        assert eval "rascunho" in retomada_contexto()["pendencia"]
        run Jump("_im_startup_s3")
        advance until screen "choice"
        click "Deixar para depois"
        pause until screen "say"
        assert eval not retomada_contexto()["pendencia"] and "requisito" not in retomada_contexto()["proximo"]

    testcase feito_semana_seis:
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"
        $ agenda_entrar_semana(4)
        $ registrar("saude_reg_arquitetura")
        assert eval retomada_contexto()["feito"] == "Arquitetura e trade-offs"
        $ agenda_entrar_semana(6)
        assert eval retomada_contexto()["feito"] == "Semana 5 concluída"

    testcase primeiro_registro_da_segunda:
        run Start()
        pause until screen "say"
        $ chosen_job = "corporativo"
        assert eval not retomada_contexto()["feito"]
        $ agenda_entrar_semana(2)
        assert eval retomada_contexto()["feito"] == "Semana 1 concluída"
        $ registrar("co_reg_legado")
        assert eval retomada_contexto()["feito"] == "Ler o legado antes de mudar"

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
        assert eval not evo_marco["pendencia"]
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

    testcase quarto_depois_dos_finais:
        run Start("scene_epilogo_conquistas_final")
        advance until screen "choice"
        click "Agradecer e guardar o plano"
        advance until screen "epilogo_quarto"
        run FileSave("rw-evo-manual", slot=True, confirm=False)
        $ evo_quarto = FileJson("rw-evo-manual", "rw_retomada", slot=True)
        assert eval evo_quarto["semana_concluida"] == 8 and evo_quarto["proxima_semana"] is None
        assert eval "luz" in evo_quarto["proximo"]
