label evo_parada_sete:
    $ chosen_job = "corporativo"
    $ rede_convite = False
    # A cozinha do sábado e as ligações têm suíte própria (evo_ligacoes).
    $ momentos_vistos = ["outra_vaga"]
    $ ligacoes = {lid: "atendida" for lid in LIGACOES}
    $ escritas["co_reabrir"] = {"status": "pendente", "req": "Reabrir o chamado"}
    call im_ponto_parada(7) from _evo_parada_sete
    return

# O resumo da semana, como em im_ponto_parada: im_parada_novos existe e im_proxima_cena ainda não.
label evo_retomada_fim(semana):
    $ renpy.dynamic("im_parada_novos")
    $ im_parada_novos = []
    "Fim da semana."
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
        assert eval "agenda" in evo_marco["pendencia"] and "mentoria" in evo_marco["proximo"]

    # O que falta combinar na agenda passa na frente do trabalho da semana, na virada e no tempo livre.
    testcase agenda_pendente_na_virada:
        parameter rota = ["saude", "startup", "corporativo"]
        $ rw_antes_ativa, persistent.rw_retomada_ativa = persistent.rw_retomada_ativa, True
        run Start()
        pause until screen "say"
        $ chosen_job = rota
        $ agenda_entrar_semana(3)
        $ agenda_reservar(3, "quinta", "aula")
        $ im_semana_atual = 3
        assert eval "mentoria" in retomada_contexto()["proximo"]
        $ im_semana_atual = 0
        run Call("evo_retomada_fim", 2)
        pause until "Fim da semana."
        assert eval retomada_contexto()["proxima_semana"] == 3
        run FileSave("rw-evo-manual", slot=True, confirm=False)
        run FileLoad("rw-evo-manual", slot=True, confirm=False)
        pause until eval retomada_volta.dados is not None
        assert eval "agenda" in retomada_volta.dados["linhas"][1] and "mentoria" in retomada_volta.dados["linhas"][2]
        run Function(retomada_fechar)
        $ persistent.rw_retomada_ativa = rw_antes_ativa

    # Estas cenas cumprem a tarefa da semana antes de qualquer registro: depois dela, nada pode mandar começar de novo.
    testcase tarefa_feita_na_cena_nao_se_repete:
        parameter caso = [("startup", "_pp_startup_s5", "st_16b_duas_noites", "_st_16_codificacao", 6), ("corporativo", "_pp_corporativo_s5", "co_16b_incidente", "_co_16_codificacao", 6),
                          ("startup", "_pp_startup_s4", "st_bia_volta", "_st_15_gestao", 5), ("corporativo", "_pp_corporativo_s4", "co_anexo_comite", "_co_15_gestao", 5),
                          ("corporativo", "_pp_corporativo_s1", "_tempo_co_04_a", "_co_04_preparacao", 2)]
        run Start()
        pause until screen "say"
        $ chosen_job = caso[0]
        run Jump(caso[1])
        pause until eval caso[3] in renpy.game.contexts[0].get_return_stack()
        pause until screen "say"
        run Jump(caso[2])
        pause 0.5
        assert eval caso[3] in renpy.game.contexts[0].get_return_stack()
        assert eval retomada_contexto()["semana"] == caso[4] and retomada_historia(retomada_contexto()) is None

    # A fala da semana é um convite. Com a semana andando, ela mandaria começar o que a equipe já fez.
    testcase convite_da_semana_so_no_comeco:
        parameter caso = [("saude", 4, "saude_reg_arquitetura"), ("startup", 3, "st_reg_criterio"), ("corporativo", 3, "co_reg_criterio")]
        run Start()
        pause until screen "say"
        $ chosen_job = caso[0]
        $ rw_antes_ativa, persistent.rw_retomada_ativa = persistent.rw_retomada_ativa, True
        run Jump("_pp_%s_s%d" % (caso[0], caso[1] - 1))
        pause until eval RETOMADA_CENAS[caso[0]][caso[1]] in renpy.game.contexts[0].get_return_stack()
        pause until screen "say"
        run FileSave("rw-evo-manual", slot=True, confirm=False)
        assert eval retomada_montar("rw-evo-manual", time.time() + 73 * 3600)["fala"] == agenda_fala_abertura(caso[1])
        $ registrar(caso[2])
        run FileSave("rw-evo-manual", slot=True, confirm=False)
        # Ao carregar, o motor volta para antes do registro e só então refaz a fala.
        run FileLoad("rw-evo-manual", slot=True, confirm=False)
        pause until eval retomada_volta.dados is not None
        $ rw_r, retomada_volta.dados = retomada_volta.dados, None
        assert eval "notebook" in rw_r["linhas"][0] and rw_r["linhas"][1:] == ("", "Retomar o trabalho com a equipe.")
        $ rw_r = retomada_montar("rw-evo-manual", time.time() + 73 * 3600)
        assert eval rw_r["quem"] == AGENDA_MENTORES[caso[0]] and rw_r["fala"] == AGENDA_FALAS_VOLTA[caso[0]]
        run Call("evo_retomada_fim", caso[1] - 1)
        pause until "Fim da semana."
        run FileSave("rw-evo-manual", slot=True, confirm=False)
        assert eval retomada_montar("rw-evo-manual", time.time() + 73 * 3600)["fala"] == agenda_fala_abertura(caso[1])
        $ persistent.rw_retomada_ativa = rw_antes_ativa

    # Na 6 do Corporativo a mudança é na camada, e depois de 72 horas só valem as boas-vindas.
    testcase legado_fica_quieto:
        run Start()
        pause until screen "say"
        $ chosen_job = "corporativo"
        run Call("evo_retomada_fim", 5)
        pause until "Fim da semana."
        run FileSave("rw-evo-manual", slot=True, confirm=False)
        assert eval "legado" not in retomada_montar("rw-evo-manual", time.time() + 73 * 3600)["fala"]

    # O save é o de verdade, feito no fim da semana: as três linhas saem da partida que ele abre.
    testcase onde_parei_no_fim_da_semana:
        parameter caso = [("saude", 1, "Você terminou a primeira semana", "O roteiro da entrevista ainda está em branco.", "Ouvir as duas doutoras."),
                          ("saude", 6, "O cadastro de pacientes já tem código.", "Falta testar com a médica o que acontece com a ficha se a rede cair.", "Testar o sistema e revisar a segurança."),
                          ("saude", 7, "testou a ficha com a rede caindo.", "O sistema ainda não está no ar.", "Publicar e mostrar ao Instituto."),
                          ("startup", 2, "o app contou duas", "Bia ainda confere no caderno", "Escrever com a equipe o que o app tem que fazer."),
                          ("corporativo", 5, "a RFC está escrita.", "Quem decide é o CAB", "ajustar a validação na camada entre o Compasso e o SGC."),
                          ("startup", 5, "", "", "Programar e testar a exclusão de um gasto.")]
        $ rw_antes_ativa, persistent.rw_retomada_ativa = persistent.rw_retomada_ativa, True
        run Start()
        pause until screen "say"
        $ chosen_job = caso[0]
        # A fala da médica só existe para quem passou pelo teste da rede.
        $ saude_ficha_corte = 3
        run Call("evo_retomada_fim", caso[1])
        pause until "Fim da semana."
        run FileSave("rw-evo-manual", slot=True, confirm=False)
        run FileLoad("rw-evo-manual", slot=True, confirm=False)
        pause until eval retomada_volta.dados is not None
        assert eval all(certo in texto for certo, texto in zip(caso[2:], retomada_volta.dados["linhas"]))
        run Function(retomada_fechar)
        $ persistent.rw_retomada_ativa = rw_antes_ativa

    # A frase vale só até a semana andar. A da 8 depende do teste da 7, e a da recepção, do telefonema.
    testcase onde_parei_nao_conta_o_que_nao_houve:
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"
        assert eval retomada_historia(retomada_contexto()) is None
        $ contato_developer_requirements = True
        assert eval retomada_historia(retomada_contexto())[:2] == (RETOMADA_SAUDE[0][0], "")
        $ saude_telefone_ponto = "salvar"
        assert eval "Perdi tudo de novo" in retomada_historia(retomada_contexto())[1]
        $ registrar("saude_reg_ciclo")
        assert eval retomada_historia(retomada_contexto()) is None
        assert eval all(renpy.has_label(cena) for cenas in RETOMADA_CENAS.values() for cena in cenas.values())
        run Jump("_pp_saude_s6")
        pause until eval agenda_semana_atual == 7
        pause until screen "say"
        assert eval retomada_historia(retomada_contexto()) == RETOMADA_SAUDE[6]
        $ im_semana_atual = 7
        assert eval retomada_historia(retomada_contexto()) is None
        $ im_semana_atual = 0
        $ registrar("saude_reg_testes")
        assert eval retomada_historia(retomada_contexto()) is None
        # Sem o teste da rede, a 8 não põe na boca da médica o que ela não viu.
        $ rw_r = dict(retomada_contexto(), semana=7, semana_concluida=7, proxima_semana=8)
        assert eval saude_ficha_corte == 0 and retomada_historia(rw_r)[0] == "A equipe terminou a semana de testes e segurança."
        $ saude_ficha_corte = 2
        assert eval "testou a ficha com a rede caindo" in retomada_historia(rw_r)[0]
        # O que a pessoa ainda precisa combinar passa na frente. Num marco antigo, o próximo passo não era o da agenda.
        $ rw_r = {"contexto": dict(retomada_contexto(), semana_concluida=2, semana=2, proxima_semana=3, pendencia="Falta combinar."), "proximo": "Conferir."}
        assert eval retomada_linhas(rw_r)[1:] == ("Falta combinar.", "Conferir a agenda com a mentoria.")
        $ rw_r["contexto"].update(semana_concluida=None, proxima_semana=None, semana=3)
        assert eval retomada_linhas(rw_r)[1:] == ("Falta combinar.", "Conferir.")

    # O roteiro da entrevista fica pronto na primeira fala da 2.
    testcase semana_dois_ja_tem_roteiro:
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"
        run Jump("_pp_saude_s1")
        pause until eval "_scene_5_preparacao_entrevista" in renpy.game.contexts[0].get_return_stack()
        pause until screen "say"
        assert eval retomada_historia(retomada_contexto()) is None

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
