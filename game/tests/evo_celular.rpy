# Celular: tela inicial, avisos, arrumação e abertura de aplicativos.
# As telas de outras frentes entram aqui como folhas vazias, só para o ícone existir.
label rw_celular_cena:
    scene bg casarao_reuniao_dia
    "Celular no bolso."
    call celular_abrir from rw_celular_teste
    "Celular guardado."
    return

label rw_celular_livre:
    scene bg casarao_reuniao_dia
    "Começa o tempo livre."
    call im_intermissao(3) from rw_celular_teste_livre
    "Tempo livre encerrado."
    return

label rw_celular_parada(semana):
    scene bg casarao_reuniao_dia
    $ im_gancho_entregar(semana)
    call screen im_parada(semana, [_("Registro de teste")])
    "Parada encerrada."
    return

init python:
    def rw_celular_preparar(rota="startup", semana=5):
        persistent.rw_apps_lugares = {}
        store.chosen_job = rota
        store.agenda_semana_atual = semana
        store.im_noites_inicio = {rota: 1}
        store.game_hour, store.game_minute = 17, 40
        store.rw_apps_eventos, store.rw_apps_recados = {}, {}
        store.rw_apps_lidos, store.cel_avisos_vistos = set(), set()
        chegada = {"startup": "chegada_startup", "saude": "chegada_saude", "corporativo": "chegada_corporativo"}[rota]
        for evento, s in ((chegada, 1), ("wiki_central", 2), ("combinar_copa", 3), ("pagina_joice", 3),
                          ("convite_rafa", 3), ("conta_sopa", 4), ("portal_aluno", 4)):
            if s <= semana:
                rw_app_apresentar(evento, rota, s)
        store.rw_apps_lidos.update(store.rw_apps_recados)
        store.cg_vistas = {"startup": ["t1", "u1", "u2"], "saude": ["s1", "s4"], "corporativo": ["c1", "c2"]}[rota] + ["j8_chuva"]
        if semana >= 5:
            rw_app_apresentar("primeiro_favor", rota, 5)
            rw_app_avisar("copa", "sabado", rota, 5)

    def rw_cel_pessoas(rota):
        for cid in route_contacts_order():
            setattr(store, "contato_" + cid, True)
            setattr(store, "disponivel_" + cid, True)
        store.joice_conhecida = True

    def rw_cel_contraste(texto, fundo):
        def luz(cor):
            return sum(p * (v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4) for p, v in zip((.2126, .7152, .0722), Color(cor).rgb))
        a, b = sorted((luz(texto), luz(fundo)))
        return (b + .05) / (a + .05)

    def rw_cel_texto(tela, wid):
        return renpy.get_widget(tela, wid).text[0]

    def rw_cel_lugar(app):
        return rw_apps_lugares(cel_rota(), cel_semana())[app]

    # Só durante a suíte: aplicativos de outras frentes que ainda não têm tela ganham uma folha vazia.
    def rw_celular_falsos(ligar):
        telas = renpy.display.screen.screens
        for app in ("empresa", "copa", "joice", "contas", "portal", "tocador", "vagas", "wiki", "fotos"):
            chave = ("app_" + app, None)
            if ligar:
                telas.setdefault(chave, telas[("rw_app_falso", None)])
            elif telas.get(chave) is telas[("rw_app_falso", None)]:
                del telas[chave]

screen rw_app_falso(aparelho="celular"):
    modal True
    zorder 115
    use celular_moldura("Falso", "#1d5b37"):
        text "Falso" style "cel_escuro" pos (30, 30)

testsuite evo_celular:
    before testcase:
        $ rw_celular_falsos(True)
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 30
            _preferences.text_cps = 0
            persistent.texto_maior = False
            persistent.rw_apps_lugares = {}
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        $ rw_celular_falsos(False)
        $ persistent.texto_maior = False
        $ persistent.rw_apps_lugares = {}

    testcase inicio_capturas:
        parameter rota = ["startup", "saude", "corporativo"]
        parameter maior = [False, True]
        $ rw_celular_preparar(rota)
        $ persistent.texto_maior = maior
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        pause 0.4
        screenshot rw_insp.cap("celular_inicio_" + rota, maior)
        click id "celular_arrumar"
        pause 0.4
        screenshot rw_insp.cap("celular_arrumar_" + rota, maior)
        click id "celular_concluir"
        click id "celular_avisos"
        pause 0.3
        screenshot rw_insp.cap("celular_avisos_" + rota, maior)
        click id "celular_folha_fechar"
        click id "celular_guardar"
        pause until "Celular guardado."

    testcase quadro_some_e_aviso_fica:
        $ rw_celular_preparar("startup")
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        assert id "celular_novidade_0"
        click id "celular_ja_vi"
        pause 0.2
        assert not id "celular_novidade_0"
        # O quadro some, mas o aviso continua no ícone e na lista até o app ser aberto.
        assert eval ("copa" in [a["app"] for a in cel_avisos()])
        click id "celular_app_copa"
        pause until id "celular_voltar"
        assert eval ("copa" not in [a["app"] for a in cel_avisos()])
        assert eval any(a["app"] == "copa" for a in cel_historico())
        click id "celular_voltar"
        pause until screen "celular_inicio"
        keysym "K_ESCAPE"
        pause until "Celular guardado."

    testcase guardar_leva_o_quadro:
        $ rw_celular_preparar("saude")
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        assert id "celular_novidade_0"
        click id "celular_guardar"
        pause until "Celular guardado."
        assert eval (cel_novidades() == [] and len(cel_avisos()) == 2)
        # Aviso novo traz o quadro de volta, só com ele.
        $ rw_app_avisar("joice", "encomendas", "saude", 5)
        assert eval ([a["app"] for a in cel_novidades()] == ["joice"])

    testcase arrumar_com_mouse:
        $ rw_celular_preparar("startup")
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        click id "celular_arrumar"
        pause 0.3
        $ rw_cel_antes = (rw_cel_lugar("copa"), rw_cel_lugar("joice"))
        # Em cima de outro, os dois trocam.
        drag id ("celular_vaga_" + rw_cel_antes[0]) to id ("celular_vaga_" + rw_cel_antes[1])
        pause 0.3
        assert eval ((rw_cel_lugar("joice"), rw_cel_lugar("copa")) == rw_cel_antes)
        click id "celular_desfazer"
        pause 0.2
        assert eval ((rw_cel_lugar("copa"), rw_cel_lugar("joice")) == rw_cel_antes)
        # Lugar vazio, com dois toques.
        click id ("celular_vaga_" + rw_cel_antes[0])
        pause 0.2
        screenshot rw_insp.cap("celular_escolhido")
        click id "celular_vaga_g15"
        pause 0.2
        assert eval (rw_cel_lugar("copa") == "g15")
        # Pasta: some da grade, mantém o aviso.
        drag id "celular_vaga_g15" to id "celular_vaga_guardados"
        pause 0.3
        assert eval (rw_cel_lugar("copa") == "guardados")
        click id "celular_concluir"
        pause 0.2
        assert not id "celular_app_copa"
        click id "celular_guardados"
        pause 0.3
        screenshot rw_insp.cap("celular_guardados")
        click id "celular_guardado_tela_copa"
        pause 0.2
        click id "celular_folha_fechar"
        assert id "celular_app_copa"
        click id "celular_arrumar"
        pause 0.2
        click id "celular_original"
        pause 0.2
        assert eval ((rw_cel_lugar("copa"), rw_cel_lugar("joice")) == rw_cel_antes)
        click id "celular_concluir"

    testcase arrumar_so_teclado:
        $ rw_celular_preparar("corporativo")
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        $ rw_cel_antes = rw_cel_lugar("copa")
        run Function(renpy.set_focus, "celular_inicio", "celular_arrumar")
        pause 0.2
        keysym "K_RETURN"
        pause until id "celular_concluir"
        run Function(renpy.set_focus, "celular_inicio", "celular_vaga_" + rw_cel_antes)
        pause 0.2
        keysym "K_RETURN"
        pause 0.2
        assert eval renpy.get_widget("celular_inicio", "celular_arr_titulo").text[0] == "Copa: para onde vai?"
        # Esc larga sem sair da arrumação.
        keysym "K_ESCAPE"
        pause 0.2
        assert eval renpy.get_widget("celular_inicio", "celular_arr_titulo").text[0] == "Escolha um app"
        keysym "K_RETURN"
        pause 0.2
        run Function(renpy.set_focus, "celular_inicio", "celular_vaga_g15")
        pause 0.2
        keysym "K_RETURN"
        pause 0.2
        assert eval (rw_cel_lugar("copa") == "g15")
        run Function(renpy.set_focus, "celular_inicio", "celular_desfazer")
        pause 0.2
        keysym "K_RETURN"
        pause 0.2
        assert eval (rw_cel_lugar("copa") == rw_cel_antes)
        run Function(renpy.set_focus, "celular_inicio", "celular_concluir")
        pause 0.2
        keysym "K_RETURN"
        pause until id "celular_arrumar"
        keysym "K_ESCAPE"
        pause until "Celular guardado."

    testcase papel_de_parede_e_save:
        $ rw_celular_preparar("startup")
        $ cel_dia = (5, "sexta")
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        assert eval renpy.get_widget("celular_inicio", "celular_dia").text[0] == "sexta, semana 5"
        click id "celular_arrumar"
        pause 0.2
        click id "celular_papel_u2"
        pause 0.4
        assert eval (rw_papel_parede == "u2")
        screenshot rw_insp.cap("celular_papel")
        # A arrumação vale para o aparelho; o papel de parede, para a partida.
        run FileSave("rw_celular", confirm=False)
        click id "celular_papel_cor"
        pause 0.2
        assert eval (rw_papel_parede is None)
        run FileLoad("rw_celular", confirm=False)
        pause until screen "celular_inicio"
        assert eval (rw_papel_parede == "u2")
        click id "celular_guardar"
        pause until "Celular guardado."

    testcase partida_nova_sem_empresa:
        $ chosen_job = ""
        assert eval (cel_rota() is None and cel_tempo() is None)
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        pause 0.3
        screenshot rw_insp.cap("celular_antes_da_vaga")
        assert not id "celular_novidade_0"
        assert eval all(a not in cel_apps() for a in ("granago", "byebyefumo", "compasso", "copa"))
        click id "celular_guardar"
        pause until "Celular guardado."

    testcase papo_e_contatos:
        parameter rota = ["startup", "saude", "corporativo"]
        parameter maior = [False, True]
        $ rw_celular_preparar(rota)
        $ persistent.texto_maior = maior
        $ rw_cel_pessoas(rota)
        $ rw_cel_quem = {"startup": "st_mobile", "saude": "developer_requirements", "corporativo": "co_dev"}[rota]
        $ rw_cel_outro = {"startup": "st_techlead", "saude": "doutora_1", "corporativo": "co_legado"}[rota]
        $ rw_cel_grupo = "grupo_" + rota
        $ setattr(store, "disponivel_" + rw_cel_outro, False)
        $ conversa_entregar(rw_cel_grupo, "g1", rw_cel_quem, "Consegui a entrevista!")
        $ conversa_entregar(rw_cel_grupo, "g2", rw_cel_outro, "Que horas?", citacao="g1")
        $ conversa_entregar(rw_cel_grupo, "g3", "user", "Às dez.")
        $ conversa_entregar("joice", "j1", "joice", "Tá livre ou tá sendo profissional?")
        $ CHAT_SINAIS[("joice", "j1")] = "exclamacao"
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        pause 0.3
        screenshot rw_insp.cap("celular_com_papo_" + rota, maior)
        assert eval ([a["app"] for a in cel_novidades()].count("papo") == 2)
        click id "celular_app_papo"
        pause until screen "app_papo"
        pause 0.3
        screenshot rw_insp.cap("papo_lista_" + rota, maior)
        assert eval (rw_cel_texto("app_papo", "papo_novas_" + rw_cel_grupo) == "2 novas")
        assert id "papo_sinal_joice"
        # Ler o grupo não exige resposta e volta para a lista.
        click id ("papo_" + rw_cel_grupo)
        pause until screen "chat_with_backend"
        pause 0.3
        screenshot rw_insp.cap("papo_grupo_" + rota, maior)
        assert not id "chat_escolhas_rolagem"
        assert eval (conversa_nao_lidas(rw_cel_grupo) == 0)
        click id "chat_fechar"
        pause until screen "app_papo"
        click id "papo_joice"
        pause until screen "chat_with_backend"
        pause 0.3
        screenshot rw_insp.cap("papo_joice_" + rota, maior)
        $ rw_cel_assunto = chat_roteiro_assuntos("joice")[0]
        click id ("chat_assunto_" + rw_cel_assunto["id"])
        pause until eval (chat_roteiro_pendente("joice") is None)
        pause 0.3
        screenshot rw_insp.cap("papo_joice_resposta_" + rota, maior)
        keysym "K_ESCAPE"
        pause until screen "app_papo"
        click id "celular_voltar"
        pause until screen "celular_inicio"
        assert eval ("papo" not in [a["app"] for a in cel_avisos()])
        click id ("celular_app_" + ("ligacoes" if rota == "corporativo" else "contatos"))
        pause until screen "app_contatos"
        pause 0.3
        screenshot rw_insp.cap("contatos_" + rota, maior)
        assert eval (rw_cel_texto("app_contatos", "contato_recado_" + rw_cel_quem) == contato_recado(rw_cel_quem))
        # Sem conversa salva, quem está ocupado não abre.
        assert eval (renpy.get_widget("app_contatos", "contato_" + rw_cel_outro).action is None)
        click id "contatos_aba_recentes"
        pause 0.2
        assert id "contatos_recentes_vazio"
        $ rw_ligacao_registrar("joice", "perdida", "terca")
        $ rw_ligacao_registrar(None, "recebida", "quinta", "2 min", nome="Número desconhecido")
        run Function(renpy.restart_interaction)
        pause 0.3
        screenshot rw_insp.cap("ligacoes_" + rota, maior)
        click id "contatos_aba_pessoas"
        pause 0.2
        run Function(renpy.set_focus, "app_contatos", "contato_" + rw_cel_quem)
        pause 0.3
        click id ("contato_" + rw_cel_quem)
        pause until screen "chat_with_backend"
        click id "chat_fechar"
        pause until screen "app_contatos"
        click id "celular_voltar"
        pause until screen "celular_inicio"
        click id "celular_guardar"
        pause until "Celular guardado."

    # O sinal fica ao lado do retrato, sem rosto, e todas as respostas cabem sem rolar.
    testcase primeira_conversa:
        parameter quem = ["st_mentora", "developer_requirements", "st_mobile"]
        parameter maior = [False, True]
        $ rota = "saude" if quem == "developer_requirements" else "startup"
        $ rw_celular_preparar(rota)
        $ persistent.texto_maior = maior
        $ rw_cel_pessoas(rota)
        $ setattr(store, "contato_" + quem, True)
        $ setattr(store, "disponivel_" + quem, True)
        $ amigo_selecionado = quem
        run Call("chat_amigo")
        advance until screen "chat_with_backend"
        pause 0.3
        screenshot rw_insp.cap("primeira_%s_antes" % quem, maior)
        assert not id "chat_emote"
        click id "chat_assunto_apresentacao"
        pause until id "chat_digitando_local"
        screenshot rw_insp.cap("primeira_%s_digitando" % quem, maior)
        pause until eval (chat_roteiro_pendente(quem) is None)
        pause 0.4
        screenshot rw_insp.cap("primeira_%s" % quem, maior)
        assert id "chat_emote"
        assert eval (CHAT_EMOTES_ROTEIRO[(quem, "apresentacao", None)] in ("exclamacao", "gota"))
        assert eval (renpy.get_widget("chat_with_backend", "chat_escolhas_rolagem").yadjustment.range == 0)
        # A área de resposta termina logo depois do último botão.
        assert eval (renpy.get_widget("chat_with_backend", "chat_respostas").window_size[1] < (270 if maior else 220))
        click id "chat_fechar"
        pause until not screen "chat_with_backend"

    testcase linha_do_nome_em_todas_as_semanas:
        parameter rota = ["startup", "saude", "corporativo"]
        $ chosen_job = rota
        python:
            rw_cel_faltas = []
            for agenda_semana_atual in range(1, 9):
                for cid in route_contacts_order():
                    frase = contato_recado(cid)
                    if not frase or len(frase) > 60 or (frase.startswith(im_nome(cid) + " ") and " e " not in frase):
                        rw_cel_faltas.append((agenda_semana_atual, cid, frase))
        assert eval (rw_cel_faltas == [])

    testcase mapa_no_trabalho:
        parameter rota = ["startup", "saude", "corporativo"]
        parameter maior = [False, True]
        $ rw_celular_preparar(rota)
        $ persistent.texto_maior = maior
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        click id "celular_app_mapa"
        pause until screen "app_mapa"
        pause 0.4
        screenshot rw_insp.cap("mapa_celular_" + rota, maior)
        assert eval ("no trabalho" in rw_cel_texto("app_mapa", "mapa_situacao"))
        $ rw_cel_antes = (game_hour, game_minute, im_local, energia_semana)
        click id "mapa_tela_cheia"
        pause until id "mapa_voltar"
        run Function(renpy.set_focus, "app_mapa", "im_lugar_bandejao")
        keysym "K_RETURN"
        pause 0.4
        screenshot rw_insp.cap("mapa_consulta_" + rota, maior)
        assert eval (rw_cel_texto("app_mapa", "mapa_cartao_quando").startswith("Seu tempo livre"))
        # No trabalho ninguém viaja: nenhum botão de ir.
        assert eval (not any(renpy.get_widget("app_mapa", "mapa_ir_" + p["id"]) for p in im_mapa_dados(rota)["pois"]))
        click id "mapa_voltar"
        pause until id "mapa_tela_cheia"
        assert eval (rw_cel_antes == (game_hour, game_minute, im_local, energia_semana))
        click id "celular_voltar"
        pause until screen "celular_inicio"
        click id "celular_guardar"
        pause until "Celular guardado."

    testcase mapa_leva_no_tempo_livre:
        $ rw_celular_preparar("startup", 3)
        $ item_celular = item_mochila = inventory_enabled = True
        run Jump("rw_celular_livre")
        advance until screen "im_abertura_cartao"
        click id "im_abrir_mapa"
        advance until screen "im_mapa"
        $ rw_cel_antes = (im_minutos, im_local)
        # Pelo botão, e não por run ShowMenu: a viagem fecha a mochila no meio do passo, e o executor pularia o seguinte.
        click id "hud_mochila"
        pause until screen "inventory_screen"
        run Function(renpy.set_focus, "inventory_screen", "inv_celular")
        keysym "K_RETURN"
        pause until screen "celular_inicio"
        click id "celular_app_mapa"
        pause until screen "app_mapa"
        assert eval ("livre até" in rw_cel_texto("app_mapa", "mapa_situacao"))
        screenshot rw_insp.cap("mapa_celular_livre", False)
        click id "mapa_tela_cheia"
        pause until id "mapa_voltar"
        run Function(renpy.set_focus, "app_mapa", "im_lugar_orla")
        keysym "K_RETURN"
        pause 0.4
        screenshot rw_insp.cap("mapa_livre", False)
        $ rw_cel_poi = next(s["id"] for s in mapa_estado_celular()["lugares"]["orla"]["salas"] if s["estado"] == "aberto")
        click id ("mapa_ir_" + rw_cel_poi)
        advance until screen "im_interior"
        assert screen "im_interior"
        assert eval (im_local == rw_cel_poi and im_minutos < rw_cel_antes[0] and len(renpy.game.contexts) == 1)
        assert eval (im_escolhendo == renpy.call_stack_depth())
        click id "im_interior_encerrar"
        advance until screen "cenario_endereco"
        keysym "K_RETURN"
        advance until screen "im_resumo"
        click id "im_resumo_continuar"
        advance until "Tempo livre encerrado."
        assert eval (im_escolhendo == 0)

    testcase aviso_de_amizade_se_le_no_foco:
        parameter maior = [False, True]
        $ rw_celular_preparar("startup", 3)
        $ persistent.texto_maior = maior
        $ im_iniciar(3)
        $ rw_cel_teto, store._im_amizade_teto = _im_amizade_teto, lambda *a: True
        $ rw_cel_op = next(o for o in im_opcoes(3) if o["aviso"] and o["ok"])
        $ im_local = rw_cel_op["poi"]
        run Show("im_interior", semana=3)
        pause until screen "im_interior"
        $ rw_cel_aviso = "im_aviso_%s_%s" % (rw_cel_op["poi"], rw_cel_op["alvo"])
        $ rw_cel_botao = "im_acao_%s_%s_%s" % (rw_cel_op["poi"], rw_cel_op["acao"], rw_cel_op["alvo"])
        # Os fundos são os de nb_botao: claro com foco, escuro sem foco.
        run Function(renpy.set_focus, "im_interior", rw_cel_botao)
        pause 0.3
        assert eval (rw_cel_contraste(renpy.get_widget("im_interior", rw_cel_aviso).style.color, gui.accent_color) >= 4.5)
        run Function(renpy.set_focus, "im_interior", "im_interior_encerrar")
        pause 0.3
        assert eval (rw_cel_contraste(renpy.get_widget("im_interior", rw_cel_aviso).style.color, "#2a333d") >= 4.5)
        move id rw_cel_botao
        pause 0.3
        assert eval (renpy.get_widget("im_interior", rw_cel_botao).style.prefix.startswith(("hover_", "selected_hover_")))
        assert eval (rw_cel_contraste(renpy.get_widget("im_interior", rw_cel_aviso).style.color, gui.accent_color) >= 4.5)
        screenshot rw_insp.cap("aviso_foco", maior)
        $ store._im_amizade_teto = rw_cel_teto
        run Hide("im_interior")

    testcase aonde_ir_do_favor:
        parameter maior = [False, True]
        $ rw_celular_preparar("startup", 3)
        $ persistent.texto_maior = maior
        $ item_notebook = item_mochila = inventory_enabled = True
        $ favor_aceitar("jantar")
        run Jump("rw_celular_livre")
        advance until screen "im_abertura_cartao"
        click id "im_abrir_mapa"
        advance until screen "im_mapa"
        $ rw_cel_antes = (im_minutos, energia_semana, game_hour, game_minute)
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_favores"
        pause 0.4
        screenshot rw_insp.cap("favor_cartao", maior)
        assert eval ("semana 4" in favor_aonde("jantar")["quando"])
        run Function(renpy.set_focus, "notebook_registros", "favor_mapa_jantar")
        keysym "K_RETURN"
        pause until screen "mapa_aonde"
        pause 0.3
        screenshot rw_insp.cap("aonde_mapa", maior)
        click id "aonde_voltar"
        pause until not screen "mapa_aonde"
        assert screen "notebook_registros"
        # Olhar não gasta nada.
        assert eval (rw_cel_antes == (im_minutos, energia_semana, game_hour, game_minute))
        run Show("mapa_aonde", favor_id="jantar")
        pause until screen "mapa_aonde"
        click id "aonde_ir"
        advance until screen "im_interior"
        assert eval (im_local == "favor_republica_cozinha" and energia_semana == rw_cel_antes[1])
        assert not screen "notebook_registros"
        assert eval ("preparar" not in favor_estado("jantar")["etapas"])

    testcase aonde_ir_avisa_quando_nao_da:
        $ rw_celular_preparar("startup", 3)
        $ favor_aceitar("jantar")
        # Fora do tempo livre diz quando; com energia zerada ou prazo vencido, diz o motivo.
        assert eval (favor_aonde("jantar")["motivo"].startswith("Seu tempo livre") and not favor_aonde("jantar")["ir"])
        $ im_iniciar(3)
        assert eval (favor_aonde("jantar")["motivo"] == "")
        $ energia_semana = 0
        assert eval (favor_aonde("jantar")["motivo"] and not favor_aonde("jantar")["ir"])
        $ im_semana_atual = agenda_semana_atual = 5
        assert eval (favor_aonde("jantar") is None or favor_aonde("jantar")["etapa"] != "Preparar e dividir a refeição")

    testcase joguinhos_abrem_e_voltam_ao_aparelho:
        $ rw_celular_preparar("startup", 5)
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        click id "celular_app_joguinhos"
        pause until screen "joguinhos"
        click id "jogos_fechar"
        pause until screen "celular_inicio"
        click id "celular_guardar"
        pause until "Celular guardado."

    testcase agenda_e_notas:
        parameter rota = ["startup", "saude", "corporativo"]
        parameter maior = [False, True]
        $ rw_celular_preparar(rota, 7 if rota == "saude" else 5)
        $ persistent.texto_maior = maior
        $ rw_nota_guardar("O que o Edson não deixou fotografar", "Três servidores no chão.\nUm ventilador de casa.")
        $ favores_aceitos["jantar"] = {"semana": 3}
        # O primeiro passo se perdeu na semana 4: a Agenda não manda voltar à cozinha.
        assert eval (not any("cozinha" in l["titulo"] for l in cel_agenda()))
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        click id "celular_app_agenda"
        pause until screen "app_agenda"
        pause 0.3
        screenshot rw_insp.cap("agenda_" + rota, maior)
        assert eval any(l["titulo"] == "Tempo livre" for l in cel_agenda())
        click id "agenda_noites"
        pause until screen "agenda_semanal"
        click id "agenda_fechar"
        pause until not screen "agenda_semanal"
        click id "celular_voltar"
        pause until screen "celular_inicio"
        run Function(renpy.set_focus, "celular_inicio", "celular_app_notas")
        click id "celular_app_notas"
        pause until screen "app_notas"
        pause 0.3
        screenshot rw_insp.cap("notas_" + rota, maior)
        assert eval (len(cel_notas()) == (2 if rota == "saude" else 1))
        click id ("nota_1" if rota == "saude" else "nota_0")
        pause until id "nota_corpo"
        screenshot rw_insp.cap("nota_aberta_" + rota, maior)
        click id "celular_voltar"
        pause until id "nota_0"
        click id "celular_voltar"
        pause until screen "celular_inicio"
        click id "celular_guardar"
        pause until "Celular guardado."

    testcase fim_da_semana:
        parameter rota = ["startup", "saude", "corporativo"]
        parameter semana = [1, 2, 3, 4, 5, 6, 7]
        $ rw_celular_preparar(rota, semana)
        $ rw_cel_gancho = (rota, semana) in IM_GANCHOS
        $ player_name = "Ana"
        run Call("rw_celular_parada", semana)
        pause until screen "im_parada"
        pause 0.2
        screenshot rw_insp.cap("parada_%s_%d" % (rota, semana), False)
        assert eval (bool(renpy.get_widget("im_parada", "im_parada_imagem")) == rw_cel_gancho)
        # Salvar, sair e o resumo continuam à mão.
        assert eval all(renpy.get_widget("im_parada", i) for i in ("im_parada_continuar", "im_parada_salvar", "im_parada_menu"))
        # A mensagem da imagem também está no Papo, como nova.
        assert eval all(conversa_nao_lidas(g["conversa"]) == 1 for g in [IM_GANCHOS.get((rota, semana), {})] if "de" in g)
        $ persistent.texto_maior = True
        run Function(renpy.restart_interaction)
        pause 0.2
        screenshot rw_insp.cap("parada_%s_%d" % (rota, semana), True)
        click id "im_parada_ver_resumo"
        pause until id "im_parada_numeros"
        screenshot rw_insp.cap("parada_resumo", True)
        click id "im_parada_continuar"
        pause until "Parada encerrada."
