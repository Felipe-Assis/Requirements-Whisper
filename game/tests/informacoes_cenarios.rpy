label rw_mostra_evento:
    call favor_historia_mostra(etapa="evento")
    "Fim da Mostra de teste."
    return

label rw_mostra_continuidade:
    call favor_historia_mostra(etapa="continuidade")
    "Fim da continuidade de teste."
    return

label rw_informacoes_cenario:
    $ cg_retirar(animar=False)
    $ cenario_local_ativo = None
    $ renpy.scene()
    if rw_info_bg == "saude_recepcao":
        $ cenario_exibir("saude_recepcao")
    else:
        $ renpy.show("bg " + rw_info_bg)
    $ cenario_servico_mostrar()
    "Informações de serviço disponíveis durante a visita."
    return

label rw_celina_composicao:
    $ renpy.scene()
    $ renpy.show("bg " + rw_info_bg)
    $ celina_mostrar(rw_celina_roupa, rw_celina_gesto)
    "Celina acompanha a visita ao cineclube."
    return

testsuite informacoes_cenarios:
    enabled False

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ hud_avisos_limpar()
        $ _preferences.text_cps = 0

    testcase servicos_legiveis:
        parameter fundo = ["refeitorio_tarde_ocupado", "refeitorio_torre_noite_ocupado", "bandejao_universitario_tarde_ocupado", "favor_academia_recepcao_tarde", "favor_galeria_balcao", "saude_recepcao"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_info_bg = fundo
        run Jump("rw_informacoes_cenario")
        advance until "Informações de serviço"
        assert eval cenario_informacao_servico() is not None
        screenshot rw_insp.cap("servico_" + fundo, maior)
        click "Ler painel"
        pause 0.2
        screenshot rw_insp.cap("leitura_" + fundo, maior)
        click "Fechar leitura"

    testcase fechado_nao_anuncia_servico:
        $ rw_info_bg = "refeitorio_torre_noite"
        run Jump("rw_informacoes_cenario")
        advance until "Informações de serviço"
        assert eval cenario_informacao_servico() is None

    testcase laboratorio_e_farol:
        parameter fundo = ["laboratorio_dia_ativo", "laboratorio_noite_ativo", "central_atendimento_manha", "central_atendimento_noite"]
        $ rw_info_bg = fundo
        run Jump("rw_informacoes_cenario")
        advance until "Informações de serviço"
        assert eval cenario_informacao_servico() is not None
        screenshot rw_insp.cap(fundo + "_material")

    testcase celina_seis_poses:
        parameter roupa = ["preparo", "sessao"]
        parameter gesto = ["acolher", "conferir", "explicar"]
        $ rw_info_bg = "favor_cine_foyer" if roupa == "preparo" else "favor_cine_sala_acesa"
        $ rw_celina_roupa = roupa
        $ rw_celina_gesto = gesto
        run Jump("rw_celina_composicao")
        advance until "Celina acompanha"
        pause 0.3
        assert eval renpy.showing("celina")
        screenshot rw_insp.cap("celina_" + roupa + "_" + gesto)
        $ favor_cena_limpar()
        assert not eval renpy.showing("celina")

    testcase feira_respeita_bloco:
        $ set_time(19, 0)
        $ im_bloco_atual = "principal"
        assert eval favor_sala_bg("favor_praca", 8) == "favor_praca_feira_ocupada_noite"
        $ im_bloco_atual = "noite"
        assert eval favor_sala_bg("favor_praca", 8) == "favor_praca_feira_noite"

    testcase celina_retorna_do_save:
        $ rw_info_bg = "favor_cine_foyer"
        $ rw_celina_roupa, rw_celina_gesto = "preparo", "conferir"
        run Jump("rw_celina_composicao")
        advance until "Celina acompanha"
        run FileSave("rw_celina", page="cenarios", confirm=False)
        $ renpy.hide("celina")
        assert not eval renpy.showing("celina")
        run FileLoad("rw_celina", page="cenarios", confirm=False)
        pause until screen "say"
        assert eval renpy.showing("celina")
        screenshot rw_insp.cap("celina_save_restaurado")

    testcase farol_painel_reflete_amostra_sem_editar:
        $ chosen_job = "corporativo"
        $ co_farol_iniciar()
        $ rw_info_bg = "central_atendimento_tarde"
        run Jump("rw_informacoes_cenario")
        advance until "Informações de serviço"
        $ rw_farol_antes = repr(co_farol_amostra)
        $ rw_farol_texto = cenario_informacao_servico()[1]
        assert eval "48213" in rw_farol_texto and "Em atendimento" in rw_farol_texto
        assert eval repr(co_farol_amostra) == rw_farol_antes
        screenshot rw_insp.cap("farol_amostra_atual")

    testcase pontes_e_feira_composicao:
        parameter fundo = ["favor_praca_feira_ocupada", "favor_praca_feira_ocupada_noite", "favor_pontes_sala_janela", "favor_pontes_sala_plantao", "favor_pontes_sala_janela_noite", "favor_pontes_sala_plantao_noite"]
        $ favor_iniciar("voluntariado")
        $ rw_info_bg = fundo
        run Jump("rw_informacoes_cenario")
        advance until "Informações de serviço"
        screenshot rw_insp.cap(fundo + "_conteudo")

    testcase conteudo_no_projetor:
        parameter mostra = [False, True]
        $ rw_info_bg = "mostra_auditorio" if mostra else "demo_day_auditorio"
        run Jump("rw_informacoes_cenario")
        advance until "Informações de serviço"
        if eval mostra:
            $ mostra_cartoes_mostrar()
        else:
            $ demoday_slide_mostrar()
        $ renpy.restart_interaction()
        pause 0.3
        assert eval renpy.showing("mostra_cartoes" if mostra else "demoday_slide")
        screenshot rw_insp.cap("projetor_mostra" if mostra else "projetor_demoday")

    testcase quadro_sem_mudar_progresso:
        $ rw_info_bg = "favor_academia_recepcao_tarde"
        run Jump("rw_informacoes_cenario")
        advance until "Informações de serviço"
        $ rw_info_antes = repr((favores_dados, favores_aceitos, favores_itens))
        $ rw_info_texto = cenario_informacao_servico()
        assert eval "não confirma vaga" in rw_info_texto[1]
        assert eval repr((favores_dados, favores_aceitos, favores_itens)) == rw_info_antes

    testcase mostra_evento_real:
        parameter variante = [0, 1, 2]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_contatos_trocados()
        $ favor_iniciar("mostra")
        $ favor_escolher("mostra", "ordem", ["problema", "tentativa", "resultado"][variante])
        $ hud_avisos_limpar()
        $ rw_mostra_antes = repr(favores_dados)
        run Jump("rw_mostra_evento")
        advance until "A persiana emperra"
        assert eval renpy.showing("bg mostra_auditorio") and renpy.showing("mostra_cartoes")
        assert eval mostra_ordem_cartoes() == [["problema", "tentativa", "resultado"], ["tentativa", "problema", "resultado"], ["resultado", "problema", "tentativa"]][variante]
        assert eval repr(favores_dados) == rw_mostra_antes
        screenshot rw_insp.cap("mostra_antes_" + str(variante), maior)
        run FileSave("rw_mostra", page="cenarios", confirm=False)
        $ renpy.hide("mostra_cartoes")
        run FileLoad("rw_mostra", page="cenarios", confirm=False)
        pause until screen "say"
        assert eval renpy.showing("mostra_cartoes")
        advance until screen "favor_folha"
        click id ("favor_opcao_" + str(variante))
        click id "favor_confirmar"
        pause until screen "say"
        assert eval favor_historia_valor("mostra", "formato") == ["mesa", "seta", "dupla"][variante]
        screenshot rw_insp.cap("mostra_depois_" + str(variante), maior)
        run Rollback()
        pause until screen "favor_folha"
        assert eval not favor_historia_valor("mostra", "formato")
        click id ("favor_opcao_" + str(variante))
        click id "favor_confirmar"
        pause until screen "say"
        assert eval favor_historia_valor("mostra", "formato") == ["mesa", "seta", "dupla"][variante]
        # A ilustração da fala em dupla esconde o painel até a pergunta do visitante.
        if eval variante == 2:
            advance until screen "choice" timeout 30
            click "Por enquanto, só nesta"
            pause until not screen "choice" timeout 30
            advance until "Eu tenho um guarda-chuva" timeout 30
        click "Ler painel"
        screenshot rw_insp.cap("mostra_leitura_" + str(variante), maior)
        click "Fechar leitura"
        $ rw_fh_piloto.ligar(variante)
        pause until eval not renpy.get_screen("informacoes_mostra")
        $ rw_fh_piloto.desligar()
        assert not eval renpy.showing("mostra_cartoes")
        run Jump("rw_mostra_continuidade")
        # O piloto só recusa a lembrança na variante 1; quem recusa ouve que os cartões ficaram com Helena.
        assert eval favor_historia_valor("mostra", "presente_cartoes_mostra") is (variante != 1)
        $ rw_mostra_fala = "Os três cartões ficaram comigo." if variante == 1 else "Trouxe os três cartões?"
        advance until eval renpy.get_screen("say") and renpy.get_screen("say").scope["what"].startswith(rw_mostra_fala)
        assert eval renpy.showing("mostra_cartoes")
        screenshot rw_insp.cap("mostra_continuidade_" + str(variante), maior)
        $ rw_fh_piloto.ligar(variante)
        pause until eval not renpy.get_screen("informacoes_mostra")
        $ rw_fh_piloto.desligar()
        assert not eval renpy.showing("mostra_cartoes")
