# A gente da cidade: encontros que continuam, recados entre pessoas, campeonato, padaria e caminho.
# Capturas em RW_INSPECAO_DIR. A fixture prepara só o passado; o resto passa pelo fluxo do jogo.

label evo_gente_encontro(eid):
    $ im_mostrar_local({"poi": CONVIVENCIA_ENCONTROS[eid]["poi"]})
    call im_executar(im_semana_atual, ("acao", CONVIVENCIA_ENCONTROS[eid]["poi"], "convivencia", eid))
    "Fim do encontro."
    return

label evo_gente_conversa(cid, poi):
    $ im_mostrar_local({"poi": poi})
    # Os colegas entram pela própria conversa; o resto da cidade já está em cena quando o assunto aparece.
    if cid.startswith(("favor_", "copa_", "st_npc", "npc_")):
        $ convivencia_mostrar(cid, next((i for i, e in CONVIVENCIA_ENCONTROS.items() if e["cid"] == cid and e["poi"] == poi), None))
    call gente_assuntos(cid, opiniao=False)
    "Fim da conversa."
    return

label evo_gente_chamar(rotulo, *args):
    call expression rotulo pass (*args)
    "Fim da cena."
    return

label evo_gente_trajeto(poi):
    call im_deslocar({"poi": poi})
    $ im_mostrar_local({"poi": poi})
    "Fim da cena."
    return

init python:
    evo_gente_fotos = {}

    def evo_gente_foto(nome):
        """Captura numerada, para rever uma cena inteira quadro a quadro."""
        import os
        n = evo_gente_fotos[nome] = evo_gente_fotos.get(nome, 0) + 1
        destino = rw_insp.cap("evo_gente_%s_%02d" % (nome, n))
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        # Em tamanho cheio cada foto leva quase 2 s, e a cena inteira estoura o tempo do teste.
        tela = renpy.display.draw.screenshot(renpy.game.interface.surftree)
        renpy.pygame.image.save(renpy.pygame.transform.smoothscale(tela, (1280, 720)), destino)

    def evo_gente_passo(nome):
        """Fotografa cada fala nova e avança."""
        tela = renpy.get_screen("say")
        fala = tela and tela.scope.get("what")
        if fala and fala != evo_gente_fotos.get("fala"):
            evo_gente_fotos["fala"] = fala
            evo_gente_foto(nome)
        renpy.queue_event("dismiss")

    def evo_gente_base(semana, conhecidos=(), vistos=None, rota=None):
        """Uma partida na semana pedida, com estas pessoas conhecidas na semana 3 e já com contato trocado."""
        if rota:
            store.chosen_job = rota
        for cid in conhecidos:
            im_iniciar(3)
            chat_conhecer(cid)
            setattr(store, "contato_" + cid, True)
            contacts.add(cid)
        store.convivencia_memoria = dict(vistos or {})
        im_iniciar(semana)
        store.im_minutos, store.energia_semana = 240, 8

    def evo_gente_livres(pessoas):
        """Sem mentoria nem visita marcada: quem tem compromisso não passeia."""
        store.mentoria_passos = {current_route(): 5}
        store.npc_encontros = {c: dict(e, retorno_semana=3) for c, e in npc_encontros.items()}

    def evo_gente_favor(favor, semana, etapas, **escolhas):
        im_iniciar(semana)
        favor_iniciar(favor)
        for chave, valor in escolhas.items():
            favor_escolher(favor, chave, valor)
        for etapa in etapas:
            favor_retornar(favor, etapa)

    def evo_gente_mundo(eid):
        """O passado mínimo de cada encontro novo."""
        e = CONVIVENCIA_ENCONTROS[eid]
        rota = e.get("rota") or "saude"
        semana = e["semana_min"] if eid == "ademar_padaria" else e["semana_max"]
        store.chosen_job = rota
        if eid.startswith("nara_janela"):
            evo_gente_favor("portfolio", 4, ("preparar", "retorno", "continuidade"), abertura="tema", aprovado=True)
        if eid == "academia_turma":
            evo_gente_favor("academia", 4, ("preparar", "retorno", "continuidade"), formato="pedido", fluxo_conferido=True)
        pessoas = [e["cid"]] + list(e.get("junto", ()))
        # Os passeios antigos já foram: a pessoa fica num lugar só, e eles vêm antes de alguns dos novos.
        evo_gente_base(semana, pessoas, {i: semana - 1 for i, o in CONVIVENCIA_ENCONTROS.items() if o["cid"] in pessoas and not o.get("gente") and eid != "ademar_padaria"})
        evo_gente_livres(pessoas)
        if eid == "joana_sessao":
            # As duas conversas cabem na mesma semana; a do livro, que continua outra, vem primeiro.
            store.convivencia_memoria = dict(convivencia_memoria, joana_livro=semana - 1)
        if eid == "nara_janela_2":
            store.gente_vistos, store.gente_nara = {"nara_janela": semana - 1}, {"janela": "onibus"}
        if eid == "nara_janela_3":
            store.gente_vistos = {"nara_janela": semana - 2, "nara_hora": semana - 1}
            store.gente_nara = {"janela": "onibus", "hora": "tarde"}


    def evo_gente_agenda_honesta():
        for rota in ("saude", "startup", "corporativo"):
            store.chosen_job = rota
            for semana in range(1, 9):
                im_iniciar(semana)
                assert not [e for e in convivencia_agenda().values() if e.get("gente")], (rota, semana)
        evo_gente_base(8, list(set(e["cid"] for e in CONVIVENCIA_ENCONTROS.values()) - {"co_supervisora"}))
        for rota in ("saude", "startup", "corporativo"):
            store.chosen_job = rota
            for semana in range(4, 9):
                im_iniciar(semana)
                for memoria in ({}, {e: semana - 1 for e in CONVIVENCIA_ENCONTROS if not CONVIVENCIA_ENCONTROS[e].get("gente")}):
                    store.convivencia_memoria = memoria
                    agenda = convivencia_agenda().values()
                    gente = [c for e in agenda for c in (e["cid"],) + e.get("junto", ())]
                    assert len(gente) == len(set(gente)), (rota, semana, gente)
                    assert all(e.get("rota") in ("", None, rota) for e in agenda), (rota, semana)

    def evo_gente_limite():
        quem = [v[0] for v in GENTE_CAMINHO.values()]
        store.game_hour, store.game_minute = 15, 0
        def viagem(meio, de, para):
            d = {"meio": meio, "de": de, "para": para}
            eid = gente_caminho_escolher(d)
            assert eid == gente_caminho_escolher(d)
            gente_caminho_anotar(eid)
            return eid
        voltas = [("onibus", "republica", "casarao"), ("metro", "casarao", "galeria"), ("calcada", "republica", "academia"),
            ("onibus", "republica", "bandejao"), ("metro", "republica", "galeria")]
        for rota in ("saude", "startup", "corporativo"):
            store.chosen_job = rota
            store.chat_conhecidos_semana = {}
            store.gente_caminho_memoria = {"viagens": 0, "ultima": -9, "vistos": {}}
            im_iniciar(4)
            assert not any(viagem(*v) for v in voltas), rota
            evo_gente_base(2, quem)
            store.chat_conhecidos_semana = {c: 1 for c in quem}
            store.gente_caminho_memoria = {"viagens": 0, "ultima": -9, "vistos": {}}
            sequencia, por_semana = [], {}
            for semana in range(1, 9):
                im_iniciar(semana)
                por_semana[semana] = [viagem(*v) for v in voltas]
                sequencia += por_semana[semana]
            assert not any(por_semana[1]) and all(len([e for e in l if e]) <= 1 for l in por_semana.values()), (rota, por_semana)
            achados = [e for e in sequencia if e]
            assert len(achados) == len(set(achados)) == 5, (rota, achados)
            assert not any(a and b for a, b in zip(sequencia, sequencia[1:])), (rota, sequencia)
            assert rota == "startup" or "italo" not in achados


testsuite evo_gente:
    before testcase:
        python hide:
            renpy._evo_gente_prefs = (persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions)
            import renpy.test.testsettings as ajustes
            renpy._evo_gente_espera, ajustes._test.timeout = ajustes._test.timeout, 25
            _preferences.text_cps = 0
            _preferences.transitions = 0
            persistent.vida_movimento = False
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ chosen_job, player_name, player_gender = "saude", "Alex", "Feminino"

    after testcase:
        python hide:
            import renpy.test.testsettings as ajustes
            persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions = renpy._evo_gente_prefs
            ajustes._test.timeout = renpy._evo_gente_espera

    # Cada encontro novo existe na agenda depois do passado certo, abre com a escolha dos três modos,
    # tem uma escolha de resposta, fica registrado e não deixa ninguém na tela.
    testcase encontro_novo:
        parameter eid = ["ivo_amendoeira", "primos_bandejao", "joana_sessao", "joana_livro", "sergio_moldura", "nina_titulo", "ademar_quadro", "nara_janela_1", "nara_janela_2", "nara_janela_3", "academia_turma", "rafa_padaria", "ademar_padaria", "dora_padaria"]
        $ evo_gente_mundo(eid)
        assert eval eid in convivencia_agenda()
        run Call("evo_gente_encontro", eid)
        advance until screen "choice"
        screenshot rw_insp.cap("evo_gente_%s_1" % eid)
        click id "choice_opcao_0"
        advance until screen "choice"
        screenshot rw_insp.cap("evo_gente_%s_2" % eid)
        click id "choice_opcao_0"
        advance until "Fim do encontro." or screen "choice"
        if screen "choice":
            screenshot rw_insp.cap("evo_gente_%s_3" % eid)
            click id "choice_opcao_0"
        advance until "Fim do encontro."
        assert eval convivencia_memoria[eid] == im_semana_atual and convivencia_encerrado(eid)
        assert eval not any(renpy.showing(t) for t in FAVORES_TAGS_CENA) and "_g3" not in plano_nome()

    # Quem só acena não gasta a conversa.
    testcase so_passar:
        $ evo_gente_mundo("joana_livro")
        run Call("evo_gente_encontro", "joana_livro")
        advance until screen "choice"
        click "Acenar e seguir"
        advance until "Fim do encontro."
        assert eval "joana_livro" not in convivencia_memoria and "joana_livro" in convivencia_agenda()
        assert eval not renpy.showing("st_npc_joana")

    # A opinião volta ao mesmo ponto, some da lista e vira recado para o projeto.
    testcase opiniao_vira_recado:
        $ evo_gente_mundo("ivo_amendoeira")
        run Call("evo_gente_encontro", "ivo_amendoeira")
        advance until screen "choice"
        click "Pedir uma opinião: Uma ficha que lembra o que a pessoa já contou"
        advance until screen "choice"
        click "Posso levar essa ideia para o pessoal do projeto?"
        advance until screen "choice"
        assert eval gente_visto("opiniao_saude_npc_ivo") and gente_opiniao("saude_npc_ivo") is None
        click "Parar para conversar"
        advance until screen "choice"
        click id "choice_opcao_1"
        advance until "Fim do encontro."
        assert eval gente_recado("developer_project") == "gente_recado_ficha" and not gente_documentos()
        run Call("evo_gente_conversa", "developer_project", "mesa")
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until "Fim da conversa."
        assert eval gente_visto("ficha_projeto") and gente_recado("developer_project") is None
        assert eval len(gente_documentos()) == 1 and NOME_SAUDE_NPC_IVO not in gente_documentos()[0]["corpo"]

    # Recados: só para quem viveu o favor, na ordem certa, uma vez cada.
    testcase recados_em_cadeia:
        parameter caso = ["receita", "catalogo", "zine", "danilo"]
        python:
            evo_gente_base(8, ["favor_guto", "favor_nair", "favor_dora", "favor_sergio", "favor_nara", "copa_danilo"])
            assert not any(gente_recado(c) for c in ("favor_guto", "favor_nair", "favor_dora", "favor_sergio", "favor_nara", "copa_danilo"))
            evo_gente_cadeia = {
                "receita": [("favor_guto", "favor_praca"), ("favor_nair", "favor_galeria_corredor")],
                "catalogo": [("favor_dora", "favor_praca"), ("favor_sergio", "favor_praca")],
                "zine": [("favor_sergio", "favor_praca"), ("favor_nara", "favor_galeria_corredor")],
                "danilo": [("copa_danilo", "favor_cafe_esquina")]}[caso]
            if caso == "receita":
                evo_gente_favor("feira", 7, ("preparar",), escolha="receita")
                favor_entregar("feira", "feira_receita")
            elif caso == "catalogo":
                evo_gente_favor("catalogo", 5, ("preparar",), formato="catalogo", aprovado=True)
                favor_entregar("catalogo", "sergio_folha_catalogo")
            elif caso == "zine":
                evo_gente_favor("portfolio", 5, ("preparar", "retorno"), aprovado=True)
                favor_entregar("portfolio", "nara_zine")
                gente_marcar("nara_janela")
            else:
                evo_gente_favor("academia", 5, ("preparar", "retorno"), formato="pedido")
                evo_gente_favor("copa_aterro", 5, ("combinar", "conferir"))
            im_iniciar(8)
        if eval len(evo_gente_cadeia) > 0:
            assert eval gente_recado(evo_gente_cadeia[0][0])
            assert eval all(gente_recado(c) is None for c, _poi in evo_gente_cadeia[0 + 1:])
            run Call("evo_gente_conversa", *evo_gente_cadeia[0])
            advance until screen "choice"
            screenshot rw_insp.cap("evo_gente_recado_%s_0" % caso)
            click id "choice_opcao_0"
            advance until "Fim da conversa."
            assert eval gente_recado(evo_gente_cadeia[0][0]) is None
        if eval len(evo_gente_cadeia) > 1:
            assert eval gente_recado(evo_gente_cadeia[1][0])
            assert eval all(gente_recado(c) is None for c, _poi in evo_gente_cadeia[1 + 1:])
            run Call("evo_gente_conversa", *evo_gente_cadeia[1])
            advance until screen "choice"
            screenshot rw_insp.cap("evo_gente_recado_%s_1" % caso)
            click id "choice_opcao_0"
            advance until "Fim da conversa."
            assert eval gente_recado(evo_gente_cadeia[1][0]) is None
        if eval caso == "receita":
            assert eval "conferir antes" not in favor_documento_corpo("feira_receita") and "quarenta" in favor_documento_corpo("feira_receita")
        if eval caso == "catalogo":
            assert eval "42 cm" in favor_documento_corpo("sergio_folha_catalogo")

    # Ninguém aparece antes de ser conhecido, nem fora da rota, nem em dois lugares.
    testcase agenda_honesta:
        $ evo_gente_agenda_honesta()
        assert eval "primos_bandejao" not in convivencia_agenda()

    # Salvar no meio da conversa, carregar e voltar com o rollback.
    testcase salvar_e_voltar:
        $ evo_gente_mundo("nara_janela_1")
        run Call("evo_gente_encontro", "nara_janela_1")
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until screen "choice"
        run FileSave("evo_gente_meio", confirm=False)
        click id "choice_opcao_1"
        pause until "Janela que anda!"
        assert eval gente_nara == {}
        advance until "Fim do encontro."
        assert eval gente_nara["janela"] == "onibus" and gente_visto("nara_janela")
        run FileLoad("evo_gente_meio", confirm=False)
        pause until screen "choice"
        assert eval gente_nara == {} and not gente_visto("nara_janela") and "nara_janela_1" not in convivencia_memoria
        click id "choice_opcao_0"
        advance until "Ó, me dá uma semana."
        assert eval gente_nara["janela"] == "quarto"
        run Rollback()
        run Rollback()
        pause until screen "choice"
        assert eval gente_nara == {} and not gente_visto("nara_janela")

    # ---------------- campeonato ----------------

    # Tomás só liga para quem ajudou a copa, uma vez, e a resposta decide se há jogo.
    testcase pedido:
        parameter caso = [(0, "joga"), (1, "beira"), (2, "nao")]
        python:
            evo_gente_base(5)
            assert not gente_copa_pode_pedir(5)
            evo_gente_favor("copa_aterro", 5, ("combinar", "conferir"))
            assert gente_copa_pode_pedir(5) and gente_copa_pode_pedir(6) and not gente_copa_pode_pedir(4)
        run Call("evo_gente_chamar", "gente_copa_pedido", 5)
        advance until screen "choice"
        if eval caso[0] == 0:
            screenshot rw_insp.cap("evo_gente_pedido")
        click id ("choice_opcao_%d" % caso[0])
        advance until "Fim da cena."
        assert eval gente_copa["pedido"] == caso[1] and not gente_copa_pode_pedir(6)
        assert eval gente_jogo_agora(6) == (caso[1] != "nao") and not gente_jogo_agora(5)
        assert eval not renpy.get_screen("chamada_recebida_aviso")

    # Até três convidados; os primos ocupam duas vagas; quem só assiste não ocupa nenhuma.
    testcase vagas:
        python:
            evo_gente_base(5, rota="startup")
            evo_gente_favor("copa_aterro", 5, ("combinar", "conferir"))
            assert not gente_pode_convidar("favor_nina")
            gente_copa_mudar(pedido="joga")
            assert all(gente_pode_convidar(c) for c in ("favor_nina", "favor_malu", "npc_roommate", "joice", "st_npc_italo", "st_mobile"))
            assert not any(gente_pode_convidar(c) for c in ("developer_test", "co_dev", "favor_sergio", "favor_dora"))
            gente_convidar("favor_nina")
            gente_convidar("favor_malu")
            assert gente_elenco() == 7 and not gente_pode_convidar("st_npc_rayane") and gente_pode_convidar("npc_roommate")
            gente_copa_mudar(joice="torce")
            gente_convidar("joice")
            assert gente_elenco() == 7
            gente_convidar("npc_roommate")
            assert gente_elenco() == 8 and not gente_pode_convidar("st_npc_italo")
            assert encontro_hora_motivo("sabado_tarde", 6) and not encontro_hora_motivo("sabado_noite", 6)

    # Cada convite: a pessoa responde, e o nome entra no elenco. Davi agradece e fica de fora.
    testcase convite:
        parameter caso = [("favor_nina", "favor_cafe_esquina", "saude"), ("favor_malu", "favor_orla", "saude"), ("npc_roommate", "favor_praca", "saude"),
            ("st_npc_italo", "bandejao", "startup"), ("joice", "favor_praca", "saude"), ("developer_test", "mesa", "saude"),
            ("co_dev", "baia", "corporativo"), ("st_mobile", "casarao", "startup")]
        python:
            evo_gente_base(5, [caso[0]], rota=caso[2])
            evo_gente_favor("copa_aterro", 5, ("combinar", "conferir"))
            gente_copa_mudar(pedido="joga")
        run Call("evo_gente_conversa", caso[0], caso[1])
        advance until screen "choice"
        click id "choice_opcao_0"
        pause 0.3
        screenshot rw_insp.cap("evo_gente_convite_%s" % caso[0])
        advance until "Fim da conversa." or screen "choice"
        if screen "choice":
            click id "choice_opcao_0"
            advance until "Fim da conversa."
        assert eval (caso[0] in gente_convidados()) == (caso[0] != "st_mobile") and not gente_pode_convidar(caso[0])
        if eval caso[0] == "st_npc_italo":
            assert eval set(gente_convidados()) == set(GENTE_PRIMOS)

    testcase placar:
        python:
            evo_gente_base(5, ["favor_sergio"])
            evo_gente_favor("copa_aterro", 5, ("combinar", "conferir"))
            assert "sergio_placar" not in convivencia_agenda()
            gente_copa_mudar(pedido="beira")
            assert "sergio_placar" in convivencia_agenda()
        run Call("evo_gente_encontro", "sergio_placar")
        advance until screen "choice"
        screenshot rw_insp.cap("evo_gente_placar_1")
        click id "choice_opcao_0"
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until screen "choice"
        screenshot rw_insp.cap("evo_gente_placar_2")
        click id "choice_opcao_0"
        advance until "Fim do encontro."
        assert eval gente_copa["placar"] and not renpy.showing("g3_objeto") and not renpy.showing("favor_pessoa")

    # O sábado inteiro, quadro a quadro: dentro do campo e na beira, com e sem convidados.
    testcase jogo:
        parameter caso = [("a", "saude", "joga", ("favor_nina", "favor_malu", "npc_roommate"), None, 0),
            ("b", "startup", "joga", ("st_npc_italo", "st_npc_rayane", "joice"), "joga", 1),
            ("c", "corporativo", "beira", ("co_dev", "joice"), "torce", 2),
            ("d", "saude", "beira", ("developer_test",), None, 0),
            ("e", "saude", "joga", (), None, 2)]
        python:
            evo_gente_base(6, rota=caso[1])
            evo_gente_favor("copa_aterro", 6, ("combinar", "conferir"))
            gente_copa_mudar(pedido=caso[2], joice=caso[4])
            gente_convidar(*caso[3])
            store.encontro_marcado = {"programa": "praia", "hora": "sabado_noite", "objeto": "nada", "semana": 6}
            store.game_hour, store.game_minute, store.show_clock = 18, 30, True
        $ evo_gente_fotos.clear()
        run Call("evo_gente_chamar", "gente_campeonato", 6)
        # O cartão do trajeto sai sozinho; a primeira fala é a da chegada.
        pause until screen "say"
        run Function(evo_gente_passo, "jogo_" + caso[0], _update_screens=False) until screen "choice"
        $ evo_gente_foto("jogo_" + caso[0])
        click id ("choice_opcao_%d" % caso[5])
        run Function(evo_gente_passo, "jogo_" + caso[0], _update_screens=False) until screen "choice"
        $ evo_gente_foto("jogo_" + caso[0])
        click id ("choice_opcao_%d" % (caso[5] % 2))
        run Function(evo_gente_passo, "jogo_" + caso[0], _update_screens=False) until "Fim da cena."
        assert eval gente_copa["feito"] and (game_hour, game_minute, show_clock) == (18, 30, True)
        assert eval encontro_marcado["hora"] == "sabado_noite" and not gente_jogo_agora(6)
        assert eval all(gente_recado(c) == "gente_recado_jogo" for c in caso[3]) and gente_recado("copa_tomas") == "gente_recado_jogo"

    # Quem recusou, ou nunca foi chamado, não vê o sábado.
    testcase sem_jogo:
        python:
            evo_gente_base(6)
            evo_gente_favor("copa_aterro", 6, ("combinar", "conferir"))
        run Call("evo_gente_chamar", "gente_campeonato", 6)
        pause until "Fim da cena."
        $ gente_copa_mudar(pedido="nao")
        run Call("evo_gente_chamar", "gente_campeonato", 6)
        pause until "Fim da cena."
        assert eval "feito" not in gente_copa and gente_recado("copa_tomas") is None

    testcase jogo_salvar:
        python:
            evo_gente_base(6)
            evo_gente_favor("copa_aterro", 6, ("combinar", "conferir"))
            gente_copa_mudar(pedido="joga")
            gente_convidar("favor_nina")
        run Call("evo_gente_chamar", "gente_campeonato", 6)
        advance until screen "choice"
        run FileSave("evo_gente_jogo", confirm=False)
        click id "choice_opcao_0"
        advance until "Fim da cena." or screen "choice"
        run FileLoad("evo_gente_jogo", confirm=False)
        pause until screen "choice"
        assert eval not gente_copa.get("feito") and gente_convidados() == ("favor_nina",) and plano_nome() == "gente_campo_gol"
        click id "choice_opcao_2"
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until "Fim da cena."
        assert eval gente_copa["feito"]

    # Depois do jogo, cada pessoa lembra uma vez.
    testcase lembrar_do_jogo:
        parameter cid = ["favor_nina", "developer_test", "joice", "favor_sergio"]
        python:
            evo_gente_base(7, [cid])
            gente_copa_mudar(pedido="joga", joice="joga", placar=True, convidados=("favor_nina", "developer_test", "joice"), feito=True)
            assert gente_recado(cid) == "gente_recado_jogo"
        run Call("evo_gente_conversa", cid, "favor_praca")
        advance until "Fim da conversa."
        assert eval gente_visto("jogo_" + cid) and gente_recado(cid) != "gente_recado_jogo"

    # ---------------- no caminho ----------------

    testcase caminho_cena:
        parameter caso = [("sergio", "favor_cafe_esquina"), ("ademar", "favor_orla"), ("italo", "favor_praca"), ("nara", "favor_galeria_corredor"), ("renato", "favor_galeria_corredor"),
            ("tomas", "favor_galeria_corredor"), ("nair", "favor_academia_recepcao"), ("dora", "favor_academia_recepcao"), ("iara", "favor_academia_recepcao")]
        python:
            evo_gente_base(5, [GENTE_CAMINHO[caso[0]][0]], {e: 4 for e in CONVIVENCIA_ENCONTROS}, "startup" if caso[0] == "italo" else "saude")
            # Num caso com parâmetro, atribuição solta fica no teste e não chega ao jogo.
            store.im_local, store.game_hour, store.game_minute = "favor_republica_cozinha", 15, 0
            assert gente_caminho_escolher(im_deslocamento_info({"poi": caso[1]})) == caso[0], gente_caminho_opcoes(im_deslocamento_info({"poi": caso[1]}))
        run Call("evo_gente_trajeto", caso[1])
        advance until screen "choice"
        screenshot rw_insp.cap("evo_gente_caminho_%s" % caso[0])
        click id "choice_opcao_0"
        advance until "Fim da cena."
        assert eval gente_caminho_memoria["vistos"] == {caso[0]: 5} and im_local == caso[1]
        assert eval not any(renpy.showing(t) for t in ("gente_sergio", "gente_nara", "gente_italo", "gente_ademar", "gente_nair", "gente_iara", "copa_renato", "copa_tomas", "favor_dora"))

    # Um por semana, nunca em dois trajetos seguidos, cinco por partida, só gente conhecida e livre.
    testcase caminho_limite:
        $ evo_gente_limite()
