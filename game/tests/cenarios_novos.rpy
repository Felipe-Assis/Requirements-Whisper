# Opt-in: requer o lote completo de arte; não chama o backend de chat.
label rw_cenarios_retrato:
    $ im_semana_atual = 0
    $ set_time(21, 0)
    scene bg quarto_noite
    show item notebook_aberto as notebook at notebook_na_mesa
    show developer_requirements portrait at retrato_remoto
    developer_requirements "(mensagem) Podemos conferir as anotações amanhã. Por hoje, descanse."
    hide developer_requirements
    hide notebook
    return

label rw_cenarios_campus:
    $ im_local = "campus_sala"
    scene bg campus_sala_dia
    show joice campus_neutral at campus_pessoa
    joice "Estou aqui no piso livre, antes da mesa. Podemos conferir os desenhos."
    hide joice
    return

label rw_cenarios_viagem:
    $ im_iniciar(3)
    $ set_time(rw_cn_hora, 0)
    $ im_minutos = 120
    $ rw_cn_par = {"calcada": ("casarao", "orla"), "campus": ("predio_projeto", "instituto"), "elevador": (None, "torre_vertice"), "escada": ("casarao", "casarao")}.get(rw_cn_meio, ("republica", "predio_projeto"))
    $ rw_cn_desl = _im_desl_info({"meio": rw_cn_meio, "minutos": 20, "de": rw_cn_par[0], "para": rw_cn_par[1]}, "Acesso público", "Destino do trecho", None, True)
    call screen im_transicao(rw_cn_desl)
    $ im_pagar_deslocamento({"poi": "campus_sala"}, rw_cn_desl)
    $ im_mostrar_local({"poi": "campus_sala"})
    "Trajeto concluído."
    return

label rw_cenarios_nota_save:
    $ biblioteca_nota = _("Fonte: três pedidos. Hipótese: sinalização. Pergunta: em qual ponto?")
    $ biblioteca_convite = (current_route(), 4, "principal")
    $ laboratorio_observado = True
    "A biblioteca guarda a mesma nota, sem duplicação."
    "Nota e encontro guardados."
    return

label rw_cenarios_visita:
    call im_executar(im_semana_atual, ("acao", rw_cn_poi, rw_cn_acao, rw_cn_poi)) from _rw_cn_visita
    "Visita encerrada no mesmo bloco."
    return

label rw_cenarios_fachada:
    $ set_time(rw_cn_hora, 0)
    call cenario_chegada(rw_cn_lugar, forcar=True) from _rw_cn_fachada
    "Entrada do endereço."
    return

label rw_cenarios_ambiente:
    $ set_time(rw_cn_hora, 0)
    $ cenario_exibir(rw_cn_poi)
    if rw_cn_poi == "saude_recepcao":
        show expression npc_sprite("saude_npc_recepcao", "neutral") as saude_npc_recepcao at clinica_recepcionista()
    elif rw_cn_poi == "saude_atendimento":
        show doutora_2 neutral at clinica_enquadramento(center_zoom)
    "Ambiente pronto para a visita."
    return

testsuite cenarios_novos:
    enabled False

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ renpy.set_physical_size((1920, 1080))
        $ chosen_job = "startup"
        $ im_feitas.clear()
        $ im_blocos.clear()
        $ im_iniciar(3)
        $ _preferences.text_cps = 0
        $ hud_avisos_limpar()

    testcase cruzamento_noite:
        assert eval cenario_transicao("onibus", 1115, 1145).endswith("onibus_noite.png")
        assert eval cenario_transicao("onibus", 1070, 1100).endswith("onibus.png")
        assert eval cenario_transicao("onibus", 960, 990).endswith("onibus_dia.png")
        assert eval cenario_transicao("escada", 540, 545).endswith("escada_dia.png")
        assert eval cenario_transicao("metro", 540, 1200).endswith("metro.png")
        assert eval cenario_transicao("elevador", 540, 545, "torre_vertice", "torre_vertice") is None
        assert eval cenario_transicao("elevador", 540, 545).endswith("elevador.png")

    testcase custo_unico_e_descanso:
        $ im_local = "praia_areia"
        $ set_time(15, 0)
        $ im_minutos = 120
        $ rw_cn_op = im_preparar(3, ("acao", "praia_areia", "praia_descanso", "praia_areia"))
        assert eval rw_cn_op is not None
        $ im_pagar_acao(rw_cn_op)
        $ im_pagar_acao(rw_cn_op)
        assert eval im_minutos == 90
        $ im_aplicar_recompensa(rw_cn_op)
        $ im_aplicar_recompensa(rw_cn_op)
        assert eval (game_hour, game_minute) == (15, 30)
        assert eval cenarios_motivo("descansar", 930, 960) is not None

    testcase janelas_e_privacidade:
        assert eval cenarios_motivo("praia_curta", 1190, 1205) is not None
        assert eval cenarios_motivo("praia_descanso", 1070, 1100) is not None
        assert eval cenarios_motivo("biblioteca_consultar", 1175, 1205) is not None
        $ im_local = "campus_sala"
        $ set_time(20, 0)
        assert eval not im_visita_disponivel("biblioteca", 3)
        $ chosen_job = "corporativo"
        assert eval cenario_clinico({"acao": "observar", "poi": "ambulatorio"}) is None

    testcase nota_convite_save_load:
        run Jump("rw_cenarios_nota_save")
        advance until "Nota e encontro guardados."
        pause 0.3
        run FileSave("rw_cenarios_nota", confirm=False)
        pause 0.3
        $ biblioteca_nota = ""
        $ biblioteca_convite = None
        $ laboratorio_observado = False
        run FileLoad("rw_cenarios_nota", confirm=False)
        pause until eval laboratorio_observado
        assert eval bool(biblioteca_nota)
        assert eval biblioteca_convite == ("startup", 4, "principal")
        assert eval len(cenarios_documentos()) == 2

    testcase revisita_e_convite:
        $ biblioteca_nota = "Nota já guardada"
        assert eval cenarios_motivo("biblioteca_consultar", 900, 930) is not None
        assert eval cenarios_motivo("biblioteca_revisitar", 900, 915) is None
        $ biblioteca_convite = ("startup", 4, "principal")
        assert eval cenarios_motivo("biblioteca_companhia", 900, 930) is not None
        $ im_semana_atual = 4
        assert eval cenarios_motivo("biblioteca_companhia", 900, 930) is None
        $ chosen_job = "saude"
        $ im_semana_atual = 3
        assert eval cenario_clinico({"acao": "observar", "poi": "ambulatorio"}) == "saude_atendimento"
        $ im_semana_atual = 7
        assert eval cenario_clinico({"acao": "observar", "poi": "ambulatorio"}) is None

    testcase leitura_retorna_sem_custo_duplo:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        $ im_iniciar(3)
        $ im_local = "biblioteca"
        $ set_time(15, 0)
        $ im_minutos = 120
        $ rw_cn_poi, rw_cn_acao = "biblioteca", "biblioteca_ler"
        # A conversa do balcão tem suíte própria (temas_restantes).
        $ livro_inexistente_visto = True
        run Jump("rw_cenarios_visita")
        advance until "Quinze minutos"
        screenshot rw_insp.cap("biblioteca_leitura_" + rota)
        advance until "Visita encerrada"
        assert eval (game_hour, game_minute, im_minutos, im_local) == (15, 15, 105, "campus_sala")
        assert eval cenario_local_ativo is None

    testcase companhia_combinada_sem_recompensa:
        $ biblioteca_convite = ("startup", 3, "principal")
        $ im_local = "biblioteca"
        $ set_time(15, 0)
        $ im_minutos = 120
        $ energia_semana = 8
        $ rw_cn_poi, rw_cn_acao = "biblioteca", "biblioteca_companhia"
        run Jump("rw_cenarios_visita")
        advance until "Visita encerrada"
        assert eval (im_minutos, energia_semana, im_local) == (90, 8, "campus_sala")
        assert eval biblioteca_companhia_vista and biblioteca_convite is None
        assert eval any(d["id"] == "cenarios_visitas" and "companhia" in d["corpo"] for d in cenarios_documentos())

    testcase consulta_recusa_e_rollback:
        $ biblioteca_nota = ""
        $ im_local = "biblioteca"
        $ set_time(15, 0)
        $ im_minutos = 120
        $ rw_cn_poi, rw_cn_acao = "biblioteca", "biblioteca_consultar"
        run Jump("rw_cenarios_visita")
        advance until screen "choice"
        click "Guardar a nota no notebook"
        pause until "Você devolve a folha"
        assert eval bool(biblioteca_nota)
        run Rollback()
        pause until screen "choice"
        assert eval not biblioteca_nota
        click "Só ler, sem guardar"
        advance until "Visita encerrada"
        assert eval not biblioteca_nota
        assert eval (game_hour, game_minute, im_minutos, im_local) == (15, 30, 90, "campus_sala")

    testcase bancada_na_mesma_aula:
        $ im_noites_inicio.clear()
        $ agenda_semanas.clear()
        $ im_semana_atual = 0
        $ agenda_preparar_semana(3)
        $ agenda_reservar(3, "quinta", "aula")
        $ set_time(19, 10)
        $ im_iniciar(3, bloco="quinta")
        $ energia_semana = 8
        $ rw_cn_poi, rw_cn_acao = "campus_sala", "aula"
        assert eval im_preparar(3, ("acao", "campus_sala", "aula", "campus_sala")) is not None
        run Jump("rw_cenarios_visita")
        advance until screen "choice"
        click "Ir à bancada do laboratório"
        advance until screen "choice"
        click "Comparar a lista antes e depois"
        advance until screen "universidade_aula"
        click id "uni_tema_criterio"
        click id "uni_modo_exemplo"
        click id "uni_ideia_antes_depois"
        click id "uni_concluir"
        advance until "Visita encerrada"
        assert eval (game_hour, game_minute, im_minutos, energia_semana) == (20, 10, 30, 7)
        assert eval laboratorio_observado

    testcase retrato_e_notebook:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_cenarios_retrato")
        advance until "Podemos conferir"
        pause 0.3
        screenshot rw_insp.cap("cenarios_retrato", maior)

    testcase campus:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_cenarios_campus")
        advance until "Estou aqui"
        pause 0.3
        screenshot rw_insp.cap("cenarios_campus", maior)

testsuite cenarios_transicoes:
    enabled False

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ renpy.set_physical_size((1920, 1080))
        $ _preferences.text_cps = 0
        $ hud_avisos_limpar()

    testcase familias:
        parameter meio = ["onibus", "metro", "calcada", "campus", "elevador", "escada"]
        parameter hora = [9, 19]
        $ rw_cn_meio = meio
        $ rw_cn_hora = hora
        run Jump("rw_cenarios_viagem")
        pause until screen "im_transicao"
        assert eval rw_cn_desl["hora_fim"] - rw_cn_desl["hora_ini"] == 20
        pause 0.15
        screenshot rw_insp.cap("viagem_" + meio + "_" + str(hora))
        advance until "Trajeto concluído."
        assert eval (game_hour, game_minute, im_minutos) == (hora, 20, 100)
        assert eval im_registro_bloco()["trajetos"] == 1
        screenshot rw_insp.cap("viagem_concluida_" + meio + "_" + str(hora))

testsuite cenarios_ambientes:
    enabled False

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ renpy.set_physical_size((1920, 1080))
        $ _preferences.text_cps = 0
        $ persistent.texto_maior = True
        $ hud_avisos_limpar()

    testcase fachadas:
        parameter lugar = ["predio_projeto", "instituto", "casarao", "torre_vertice"]
        parameter hora = [9, 15, 19]
        $ rw_cn_lugar, rw_cn_hora = lugar, hora
        run Jump("rw_cenarios_fachada")
        pause until screen "cenario_endereco"
        screenshot rw_insp.cap("fachada_" + lugar + "_" + str(hora))
        keysym "K_RETURN"
        advance until "Entrada do endereço."

    testcase ambientes:
        parameter local = ["praia_areia", "biblioteca", "laboratorio", "saude_recepcao", "saude_atendimento"]
        parameter hora = [9, 15, 19]
        $ rw_cn_poi, rw_cn_hora = local, hora
        run Jump("rw_cenarios_ambiente")
        advance until "Ambiente pronto"
        screenshot rw_insp.cap("ambiente_" + local + "_" + str(hora))
