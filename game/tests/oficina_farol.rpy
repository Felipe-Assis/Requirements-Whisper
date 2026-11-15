# Os mesmos casos são executados pelo motor; dados fictícios do Compasso.
# O runner avalia assert eval duas vezes; ações são executadas antes da asserção.
label rw_teste_oficina_farol:
    "A reabertura está preparada na bancada."
    call screen co_oficina_farol("reabertura")
    "Retorno ao mesmo roteiro após a bancada do Compasso."
    return

testsuite oficina_farol:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "corporativo"
        $ co_farol_iniciar()

    testcase orientacao_preserva_ensaio_e_entrega:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_co_antes = (dict(co_farol_evidencias), dict(projeto_entregas), dict(aprendizagem))
        run Jump("rw_teste_oficina_farol")
        advance until screen "co_oficina_farol"
        click id "co_farol_resolver"
        pause until screen "aprendizagem_oficina_orientacao"
        assert eval rw_co_antes == (dict(co_farol_evidencias), dict(projeto_entregas), dict(aprendizagem))
        screenshot rw_insp.cap("orientacao_oficina_corporativo", maior)
        click id "oficina_orientacao_voltar"
        pause until not screen "aprendizagem_oficina_orientacao"
        assert screen "co_oficina_farol"

    testcase descricao_vazia_recusa_sem_mutacao:
        $ antes = co_farol_registros
        $ depois, resultado = co_farol_executar(antes, "48213", " \n  ", "atomico")
        assert eval resultado == "recusado" and depois == antes
        assert eval depois is not antes

    testcase publica_so_o_chamado_escolhido:
        $ antes = co_farol_registros
        $ depois, resultado = co_farol_executar(antes, "48213", "VPN configurada.", "atomico")
        assert eval resultado == "publicado"
        assert eval depois["48213"]["estado"] == depois["48213"]["estado_publico"] == "Resolvido"
        assert eval depois["48213"]["atendente"] == "Kauã" and depois["48213"]["solucao"] == "VPN configurada."
        assert eval depois["48214"] == antes["48214"] and depois["48215"] == antes["48215"]
        assert eval antes["48213"]["estado"] == "Em atendimento"
        assert eval depois["48213"]["nota_interna"] == antes["48213"]["nota_interna"]

    testcase rotina72_preserva_trilha:
        $ antes = co_farol_registros
        $ depois, resultado = co_farol_executar(antes, "48215", "", "atomico", rotina=True)
        assert eval resultado == "publicado"
        assert eval depois["48215"]["solucao"] == CO_FAROL_RN07
        assert eval depois["48215"]["atendente"] == "sistema"
        assert eval depois["48215"]["historico"][:-1] == antes["48215"]["historico"]
        assert eval depois["48215"]["historico"][-1]["autor"] == "sistema"

    testcase rotina72_so_para_senha_elegivel:
        $ antes = co_farol_registros
        $ depois, resultado = co_farol_executar(antes, "48213", "", "atomico", rotina=True)
        assert eval resultado == "recusado" and depois == antes

    testcase patch_muda_executor_e_invalida_prova:
        $ co_farol_escolher_patch("tela")
        $ rw_acao_resultado = co_farol_ensaiar("normal") == "divergente"
        assert eval rw_acao_resultado
        $ rw_acao_resultado = co_farol_ensaiar("vazio") == "falhou"
        assert eval rw_acao_resultado
        $ co_farol_escolher_patch("todos")
        assert eval co_farol_testes == {}
        $ rw_acao_resultado = co_farol_ensaiar("outro") == "falhou"
        assert eval rw_acao_resultado
        $ co_farol_escolher_patch("atomico")
        $ co_farol_ensaiar("normal")
        $ co_farol_ensaiar("vazio")
        $ co_farol_ensaiar("outro")
        $ co_farol_ensaiar("rotina72")
        assert eval not co_farol_testes_prontos()
        assert eval "fechamento antigo" in co_farol_resumo()["pendencia"]
        $ co_farol_ensaiar("normal", legado=True)
        assert eval co_farol_testes_prontos()
        $ co_farol_escolher_patch("tela")
        assert eval not co_farol_testes_prontos() and co_farol_testes == {}

    testcase acesso_na_operacao_sem_alterar_chamados:
        $ co_farol_escolher_patch("atomico")
        $ antes = co_farol_registros
        $ rw_acao_resultado = not co_farol_operar("consultar", "48214", "solicitante", "Campo", "Edson")
        assert eval rw_acao_resultado
        $ rw_acao_resultado = not co_farol_operar("reabrir", "48214", "atendente", "Campo", "Kauã", "Outra falha")
        assert eval rw_acao_resultado
        $ rw_acao_resultado = not co_farol_operar("trilha", "48213", "atendente", "Campo", "Kauã")
        assert eval rw_acao_resultado
        assert eval co_farol_registros == antes and len(co_farol_auditoria) == 3
        assert eval all(e["resultado"] == "negado" for e in co_farol_auditoria)
        assert eval all(e.get("momento") == "%02d:%02d" % (game_hour, game_minute) for e in co_farol_auditoria)
        $ rw_acao_resultado = co_farol_operar("consultar", "48213", "solicitante", "Campo", "Edson")
        assert eval rw_acao_resultado
        $ rw_acao_resultado = co_farol_operar("trilha", "48213", "supervisor", "Campo", "Rosângela")
        assert eval rw_acao_resultado

    testcase botao_oculto_nao_protege_servidor:
        $ co_farol_escolher_patch("tela")
        $ rw_acao_resultado = co_farol_ensaiar("solicitante_alheio") == "falhou"
        assert eval rw_acao_resultado
        $ rw_acao_resultado = co_farol_ensaiar("atendente_setor") == "falhou"
        assert eval rw_acao_resultado
        $ co_farol_escolher_patch("atomico")
        $ rw_acao_resultado = co_farol_ensaiar("solicitante_alheio") == "passou"
        assert eval rw_acao_resultado
        $ rw_acao_resultado = co_farol_ensaiar("atendente_setor") == "passou"
        assert eval rw_acao_resultado
        $ rw_acao_resultado = co_farol_ensaiar("atendente_trilha") == "passou"
        assert eval rw_acao_resultado

    testcase reabertura_literal_preserva_solucao:
        $ co_farol_escolher_patch("atomico")
        $ co_farol_preparar_reabertura()
        $ antes = co_farol_registros
        $ rw_acao_resultado = not co_farol_operar("reabrir", "48213", "solicitante", "Campo", "Edson", "  ")
        assert eval rw_acao_resultado
        assert eval co_farol_registros == antes
        $ motivo = "VPN [erro] {b}não voltou{/b}\nReparado? Não."
        $ rw_acao_resultado = co_farol_operar("reabrir", "48213", "solicitante", "Campo", "Edson", motivo)
        assert eval rw_acao_resultado
        assert eval co_farol_registros["48213"]["estado"] == "Em atendimento"
        assert eval co_farol_registros["48213"]["solucao"] == antes["48213"]["solucao"]
        assert eval co_farol_registros["48213"]["historico"][:-1] == antes["48213"]["historico"]
        assert eval co_farol_registros["48213"]["historico"][-1]["motivo"] == motivo
        assert eval co_farol_resumo()["reaberto"] and "investigar" in co_farol_resumo()["pendencia"]
        $ rw_acao_resultado = not co_farol_operar("reparar", "48213", "solicitante", "Campo", "Edson", "corrigido")
        assert eval rw_acao_resultado

    testcase revisita_nao_reinicia:
        $ co_farol_escolher_patch("atomico")
        $ co_farol_ensaiar("normal")
        $ antes = (co_farol_registros, co_farol_testes, co_farol_patch)
        $ rw_acao_resultado = not co_farol_iniciar()
        assert eval rw_acao_resultado
        assert eval antes == (co_farol_registros, co_farol_testes, co_farol_patch)
        assert eval "48213" in co_farol_documento()

    testcase salva_motivo_nota_e_retorna:
        $ co_farol_escolher_patch("atomico")
        $ co_farol_preparar_reabertura()
        $ co_farol_motivo = ""
        run Jump("rw_teste_oficina_farol")
        advance until screen "co_oficina_farol"
        click id "co_farol_motivo"
        # `type` do SDK não aceita o keysym de `{`; o input recebe texto SDL.
        python hide:
            import renpy.pygame as pygame
            pygame.event.post(pygame.event.Event(pygame.TEXTINPUT, text="VPN [48213] {b}continua caindo{/b}\nNa subestação.", test=True))
        pause until eval co_farol_motivo == "VPN [48213] {b}continua caindo{/b}\nNa subestação."
        assert eval co_farol_motivo == "VPN [48213] {b}continua caindo{/b}\nNa subestação."
        run FileSave("rw_farol_motivo", confirm=False)
        pause 0.3
        $ co_farol_motivo = "alterado depois do save"
        $ co_farol_registros["48213"]["nota_interna"] = "alterada depois do save"
        run FileLoad("rw_farol_motivo", confirm=False)
        pause until screen "co_oficina_farol"
        assert eval co_farol_motivo == "VPN [48213] {b}continua caindo{/b}\nNa subestação."
        assert eval "acesso restrito" in co_farol_registros["48213"]["nota_interna"]
        click id "co_farol_reabrir"
        assert screen "co_oficina_farol"
        assert eval co_farol_resumo()["reaberto"]
        click id "co_farol_sair"
        pause until "Retorno ao mesmo roteiro após a bancada do Compasso."
        assert not screen "co_oficina_farol"
