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

# Uma tarde de tempo livre: o que o teste manda é o valor que o botão do mapa manda.
label evo_gente_tarde:
    $ im_mostrar_local({"poi": "favor_praca"})
    while True:
        call screen im_mapa(im_semana_atual)
        if isinstance(_return, tuple):
            call im_executar(im_semana_atual, _return)

# Rafa da semana 4 à 8: a agenda diz onde ele está, e quem joga vai até lá. Nada do que ele já contou vem pronto.
label evo_gente_rafa_semanas(pula=()):
    $ renpy.dynamic("er_semana", "er_onde", "er_antes")
    $ er_semana = 4
    while er_semana <= 8:
        if er_semana == 7:
            $ jogos_fixar_revanche()
        $ im_iniciar(er_semana)
        $ er_onde = [e for e in convivencia_agenda().values() if "npc_roommate" in convivencia_pessoas(e)]
        $ er_antes = set(jogos_conversas)
        if er_onde and er_semana not in pula:
            $ im_mostrar_local({"poi": er_onde[0]["poi"]})
            call im_executar(er_semana, ("acao", er_onde[0]["poi"], "convivencia", er_onde[0]["id"]))
        $ renpy._evo_rafa.append((er_semana, [e["id"] for e in er_onde], sorted(jogos_conversas - er_antes)))
        $ er_semana += 1
    "Fim das semanas."
    return

init python:
    evo_gente_fotos = {}

    def evo_gente_no_mapa(cid):
        """A opção de conversa que o mapa mostra para esta pessoa, habilitada ou não."""
        return next(o for o in im_opcoes(im_semana_atual, todas=True) if o["acao"] == "convivencia"
                    and cid in (CONVIVENCIA_ENCONTROS[o["alvo"]]["cid"],) + CONVIVENCIA_ENCONTROS[o["alvo"]].get("junto", ()))

    def evo_gente_habilitadas():
        return sorted(o["alvo"] for o in im_opcoes(im_semana_atual) if o["acao"] == "convivencia")

    def evo_gente_ir(cid):
        opcao = evo_gente_no_mapa(cid)
        assert opcao["ok"], (cid, opcao["motivo"])
        return opcao["valor"]

    def evo_gente_responder(preferidas=()):
        """Avança a conversa; no menu, escolhe a primeira opção que contém um dos textos, ou a primeira."""
        if renpy._evo_gente_resposta:
            return
        menu = renpy.get_screen("choice")
        if not menu:
            renpy.queue_event("dismiss")
            return
        itens = [i for i in menu.scope["items"] if i.action]
        item = next((i for p in preferidas for i in itens if p in renpy.substitute(i.caption)), itens[0])
        evo_gente_devolver(item.action())

    # `run Return(...)` não encerra a interação no executor de testes; o valor sai pelo callback, como no autopiloto.
    renpy._evo_gente_resposta = []

    def evo_gente_devolver(valor):
        renpy._evo_gente_resposta[:] = [valor]

    def evo_gente_pulso():
        if renpy._evo_gente_resposta:
            renpy.end_interaction(renpy._evo_gente_resposta.pop())

    config.periodic_callbacks.append(evo_gente_pulso)

    def evo_gente_primos():
        # Quem só conheceu Ítalo na 7 não ganha o almoço na 8: ele é daquela semana.
        evo_gente_base(8, GENTE_PRIMOS, {"rayane_orla": 4, "italo_cafe": 7}, "startup")
        antes, store.chat_conhecidos_semana = chat_conhecidos_semana, dict(chat_conhecidos_semana, st_npc_italo=7)
        evo_gente_livres(())
        assert convivencia_primeira_semana("st_npc_italo", "") == 7 and "primos_bandejao" not in convivencia_agenda()
        store.chat_conhecidos_semana = antes
        for semana in (5, 6, 7, 8):
            evo_gente_base(semana, vistos={"italo_cafe": 4, "rayane_orla": 4}, rota="startup")
            abertos = [p["id"] for p in im_pois(semana) if p["estado"] == "aberto"]
            fora = [e["id"] for e in convivencia_agenda().values() if e["poi"] not in abertos and e["poi"] not in FAVORES_SALAS]
            assert not fora, (semana, fora)
            assert ("primos_bandejao" in convivencia_agenda()) == (semana == 7), semana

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
            # No campo, quem fala está inteiro em cena: a caixa não repete o retrato.
            assert retrato_remoto_na_fala() is None, fala
            evo_gente_foto(nome)
        renpy.queue_event("dismiss")

    def evo_gente_fala():
        tela = renpy.get_screen("say")
        return (tela and tela.scope.get("what")) or ""

    def evo_gente_hora_passo():
        if "A gente abre a rodada às quatro" in evo_gente_fala():
            renpy._evo_avisou = True
        evo_gente_responder()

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
        # Rafa já contou as novidades da louça; sem isso ele fica na cozinha.
        store.jogos_conversas = {"louca_nunca", "rafa", "louca_escorredor"}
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

    # Quem não apareceu para desempatar ouve qual horário ficou; fora das semanas do zine, o pedido não sai.
    testcase nara_sem_desempate:
        $ evo_gente_mundo("nara_janela_3")
        $ gente_nara, gente_vistos = {"janela": "quarto"}, {"nara_janela": 7}
        assert eval "nara_janela_3" in convivencia_agenda()
        run Call("evo_gente_encontro", "nara_janela_3")
        run Function(evo_gente_responder, (), _update_screens=False) until "Você não apareceu pra desempatar."
        run Function(evo_gente_responder, (), _update_screens=False) until "Fim do encontro."
        $ gente_vistos = {}
        assert eval gente_recado("favor_nara") is None and not gente_janela_1()

    # Pelo mapa: acenar não fecha nada, e a tarde comporta duas conversas de verdade.
    testcase aceno_de_graca:
        python:
            evo_gente_favor("concurso_joice", 4, ("preparar",))
            evo_gente_base(5, ["st_npc_joana", "st_npc_rayane", "favor_nina", "favor_malu", "favor_sergio"], {"joana_cafe": 4}, "startup")
            evo_gente_livres(())
            store.energia_semana, renpy._evo_antes = 8, evo_gente_habilitadas()
            assert len(renpy._evo_antes) >= 4 and "joana_livro" in renpy._evo_antes, renpy._evo_antes
        run Call("evo_gente_tarde")
        pause until screen "im_mapa"
        run Function(evo_gente_devolver, evo_gente_ir("st_npc_joana"), _update_screens=False)
        pause until not screen "im_mapa"
        run Function(evo_gente_responder, ("Acenar e seguir",), _update_screens=False) until screen "im_mapa"
        assert eval evo_gente_habilitadas() == renpy._evo_antes and convivencia_conversados(5) == set()
        run Function(evo_gente_devolver, evo_gente_ir("st_npc_joana"), _update_screens=False)
        pause until not screen "im_mapa"
        run Function(evo_gente_responder, (), _update_screens=False) until screen "im_mapa"
        assert eval "joana_livro" not in evo_gente_habilitadas() and evo_gente_no_mapa("favor_nina")["ok"]
        run Function(evo_gente_devolver, evo_gente_ir("favor_nina"), _update_screens=False)
        pause until not screen "im_mapa"
        run Function(evo_gente_responder, (), _update_screens=False) until screen "im_mapa"
        assert eval convivencia_conversados(5) == {"st_npc_joana", "favor_nina"} and evo_gente_habilitadas() == []
        assert eval "duas pessoas" in evo_gente_no_mapa("favor_malu")["motivo"]

    # A opinião já é conversa: quem pede e depois acena gastou uma das duas vagas, e a história dela continua à espera.
    testcase opiniao_conta_na_tarde:
        python:
            evo_gente_favor("concurso_joice", 4, ("preparar",))
            evo_gente_base(5, ["st_npc_joana", "favor_nina", "favor_malu", "favor_sergio"], {"joana_cafe": 4}, "startup")
            evo_gente_livres(())
            assert gente_opiniao("favor_nina")
            renpy._evo_nina = evo_gente_no_mapa("favor_nina")["alvo"]
        # Nos passeios antigos a opinião vem no fim; aqui ela abre a conversa, como nos encontros novos.
        run Call("evo_gente_chamar", "gente_parada", "favor_nina")
        run Function(evo_gente_responder, ("Pedir uma opinião", "Acenar e seguir"), _update_screens=False) until "Fim da cena."
        assert eval convivencia_conversados(5) == {"favor_nina"} and im_registro_bloco()["acoes"] == []
        assert eval renpy._evo_nina in evo_gente_habilitadas() and evo_gente_no_mapa("st_npc_joana")["ok"]
        run Call("evo_gente_tarde")
        pause until screen "im_mapa"
        run Function(evo_gente_devolver, evo_gente_ir("st_npc_joana"), _update_screens=False)
        pause until not screen "im_mapa"
        run Function(evo_gente_responder, (), _update_screens=False) until screen "im_mapa"
        assert eval evo_gente_habilitadas() == [renpy._evo_nina] and "duas pessoas" in evo_gente_no_mapa("favor_malu")["motivo"]
        run Function(evo_gente_devolver, evo_gente_ir("favor_nina"), _update_screens=False)
        pause until not screen "im_mapa"
        run Function(evo_gente_responder, (), _update_screens=False) until screen "im_mapa"
        assert eval renpy._evo_nina in convivencia_memoria and convivencia_conversados(5) == {"st_npc_joana", "favor_nina"}

    # Os primos são duas pessoas: depois deles não cabe ninguém, e com uma vaga só eles não são oferecidos.
    testcase dupla_ocupa_duas_vagas:
        parameter primeiro = ["st_npc_italo", "favor_malu"]
        python:
            evo_gente_base(7, GENTE_PRIMOS + ("favor_malu", "favor_nina"), {"italo_cafe": 4, "rayane_orla": 4}, "startup")
            evo_gente_livres(())
            assert evo_gente_no_mapa("st_npc_italo")["alvo"] == "primos_bandejao" and evo_gente_no_mapa(primeiro)["ok"]
        run Call("evo_gente_tarde")
        pause until screen "im_mapa"
        run Function(evo_gente_devolver, evo_gente_ir(primeiro), _update_screens=False)
        pause until not screen "im_mapa"
        run Function(evo_gente_responder, (), _update_screens=False) until screen "im_mapa"
        if eval primeiro == "st_npc_italo":
            assert eval convivencia_conversados(7) == set(GENTE_PRIMOS) and evo_gente_habilitadas() == []
            assert eval "duas pessoas" in evo_gente_no_mapa("favor_nina")["motivo"]
        else:
            assert eval "primos_bandejao" not in evo_gente_habilitadas() and "mais uma pessoa" in evo_gente_no_mapa("st_npc_italo")["motivo"]
            assert eval not convivencia_limite(evo_gente_no_mapa("favor_nina")["alvo"], 7)

    # Quem entra na conversa de outra pessoa também conta, e só entra se couber.
    testcase companhia_conta:
        parameter eid = ["nara_janela_2", "academia_turma"]
        parameter cheia = [False, True]
        python:
            evo_gente_favor("varal_chuva", 5, ("preparar", "retorno", "continuidade"))
            evo_gente_mundo(eid)
            evo_gente_base(7, ["favor_iara", "favor_guto", "st_npc_rayane", CONVIVENCIA_ENCONTROS[eid]["cid"]], {i: 4 for i, e in CONVIVENCIA_ENCONTROS.items() if i != eid}, "startup")
            evo_gente_livres(())
            assert eid in convivencia_agenda(), list(convivencia_agenda())
            assert all(gente_livre(c) for c in ("favor_iara", "favor_guto", "st_npc_rayane")), (convivencia_ocupados(7), list(convivencia_agenda()))
            renpy._evo_dupla = {CONVIVENCIA_ENCONTROS[eid]["cid"], "favor_iara" if eid == "nara_janela_2" else "st_npc_rayane"}
            if cheia:
                convivencia_trocar("favor_nina")
                renpy._evo_dupla = {CONVIVENCIA_ENCONTROS[eid]["cid"], "favor_nina"}
        run Call("evo_gente_encontro", eid)
        advance until screen "choice"
        screenshot rw_insp.cap("evo_gente_companhia_%s_%d" % (eid, cheia))
        run Function(evo_gente_responder, (), _update_screens=False) until "Fim do encontro."
        assert eval convivencia_conversados(7) == renpy._evo_dupla

    # A padaria tem a sua semana, e a novidade da cozinha que ficou esperando chega na 7 ou na 8.
    testcase rafa_na_padaria:
        parameter caso = ["nunca_joga", "volta_na_oito", "nivel_4", "nivel_5"]
        python:
            evo_gente_base(4, ["npc_roommate"])
            evo_gente_livres(())
            store.jogos_conversas, store.leo_revanche, store.louca_sabe_leo = set(), None, False
            renpy._evo_rafa = []
            if caso.startswith("nivel"):
                store.jogos_tem, store.louca_rodadas = {"louca"}, 9
                store.jogos_recorde = {"louca": 900 if caso == "nivel_4" else 1600}
        run Call("evo_gente_rafa_semanas", {"nunca_joga": (4,), "volta_na_oito": (4, 7)}.get(caso, ()))
        run Function(evo_gente_responder, ("Continuar falando", "Ficar olhando"), _update_screens=False) until "Fim das semanas."
        assert eval [onde for _s, onde, _c in renpy._evo_rafa] == [["rafa_cozinha"], ["rafa_praca"], ["rafa_padaria"], ["rafa_cozinha"], ["rafa_cozinha"]]
        assert eval [c for _s, _o, c in renpy._evo_rafa[2:]] == {
            "nunca_joga": [[], ["louca_nunca", "rafa"], ["louca_escorredor"]],
            "volta_na_oito": [[], [], ["louca_escorredor", "louca_nunca"]],
            "nivel_4": [[], ["louca_nivel_3", "louca_nivel_4", "rafa_volta"], ["louca_escorredor", "rafa", "rafa_leo"]],
            "nivel_5": [[], ["louca_nivel_3", "louca_nivel_4", "louca_nivel_5", "rafa_volta"], ["louca_escorredor", "rafa", "rafa_leo"]]}[caso]

    # Três convites pelo mapa, em duas tardes: Nina fica para depois e recebe o convite na retomada.
    testcase convites_pelo_mapa:
        python:
            evo_gente_favor("concurso_joice", 4, ("preparar",))
            evo_gente_base(5, ["favor_nina", "favor_malu", "npc_roommate"])
            evo_gente_favor("copa_aterro", 5, ("combinar", "conferir"))
            gente_copa_mudar(pedido="joga")
            store.im_minutos, store.energia_semana = 240, 8
        run Call("evo_gente_tarde")
        pause until screen "im_mapa"
        run Function(evo_gente_devolver, evo_gente_ir("favor_nina"), _update_screens=False)
        pause until not screen "im_mapa"
        run Function(evo_gente_responder, ("Não vou chamar agora",), _update_screens=False) until screen "im_mapa"
        assert eval gente_convidados() == () and gente_pode_convidar("favor_nina")
        run Function(evo_gente_devolver, evo_gente_ir("favor_malu"), _update_screens=False)
        pause until not screen "im_mapa"
        run Function(evo_gente_responder, ("Chamar pro jogo do sábado da semana que vem",), _update_screens=False) until screen "im_mapa"
        assert eval gente_convidados() == ("favor_malu",) and evo_gente_habilitadas() == []
        python:
            # As conversas dela acabaram: só o convite pendente a traz de volta.
            store.convivencia_memoria = dict({i: 4 for i, e in CONVIVENCIA_ENCONTROS.items() if e["cid"] in ("favor_nina", "npc_roommate")}, **convivencia_memoria)
            im_iniciar(6)
            store.im_minutos, store.energia_semana = 240, 8
            assert all(convivencia_agenda()[evo_gente_no_mapa(c)["alvo"]].get("retomada") for c in ("favor_nina", "npc_roommate"))
        run Function(evo_gente_devolver, "outra semana", _update_screens=False)
        pause 0.5
        pause until screen "im_mapa"
        run Function(evo_gente_devolver, evo_gente_ir("favor_nina"), _update_screens=False)
        pause until not screen "im_mapa"
        run Function(evo_gente_responder, ("Acenar e seguir",), _update_screens=False) until screen "im_mapa"
        assert eval gente_pode_convidar("favor_nina")
        run Function(evo_gente_devolver, evo_gente_ir("favor_nina"), _update_screens=False)
        pause until not screen "im_mapa"
        advance until screen "choice"
        screenshot rw_insp.cap("evo_gente_retomada")
        run Function(evo_gente_responder, ("Parar um minuto", "Chamar pro jogo deste sábado"), _update_screens=False) until screen "im_mapa"
        run Function(evo_gente_devolver, evo_gente_ir("npc_roommate"), _update_screens=False)
        pause until not screen "im_mapa"
        run Function(evo_gente_responder, ("Parar um minuto", "Chamar pro jogo deste sábado"), _update_screens=False) until screen "im_mapa"
        assert eval gente_convidados() == ("favor_malu", "favor_nina", "npc_roommate") and gente_elenco() == 8

    # A roupa de passeio na volta ao ateliê e na cidade. A orla é só para a foto: lá não há encontro marcado com ela.
    testcase nina_passeio:
        parameter caso = [("atelie", "Hoje eu só vim olhar"), ("favor_cafe_esquina", ""), ("favor_orla", "")]
        parameter maior = [False, True]
        python:
            persistent.texto_maior = maior
            evo_gente_base(8 if caso[0] == "atelie" else 5, ["favor_nina", "joice"])
            evo_gente_favor("concurso_joice", 4, ("preparar", "evento", "retorno") if caso[0] == "atelie" else ("preparar",))
            evo_gente_favor("copa_aterro", 5, ("combinar", "conferir"))
            gente_copa_mudar(pedido="joga")
            im_mostrar_local({"poi": "favor_mercado_atelie" if caso[0] == "atelie" else caso[0]})
        if eval caso[0] == "atelie":
            run Call("evo_gente_chamar", "favor_historia_concurso_joice_cena", "continuidade")
        else:
            run Call("evo_gente_conversa", "favor_nina", caso[0])
        advance until eval (renpy.get_screen("choice") if caso[0] != "atelie" else caso[1] in evo_gente_fala())
        pause 1.0
        assert eval "passeio_neutral" in renpy.get_attributes("favor_nina") and nina_retrato().endswith("nina_passeio_portrait.png")
        assert eval retrato_remoto_na_fala() is None
        run Function(hud_avisos_limpar)
        pause 0.4
        screenshot rw_insp.cap("evo_gente_nina_%s_%d" % (caso[0], maior))
        run Function(evo_gente_responder, (), _update_screens=False) until eval (evo_gente_fala() in ("Fim da cena.", "Fim da conversa."))

    # Os primos: só com os dois apresentados e livres; a dupla só ocupa um lugar aberto.
    testcase primos_juntos:
        python:
            evo_gente_base(5, ["st_npc_rayane"], rota="startup")
            evo_gente_favor("copa_aterro", 5, ("combinar", "conferir"))
            gente_copa_mudar(pedido="joga")
            evo_gente_livres(())
            assert not gente_pode_convidar("st_npc_rayane")
            evo_gente_base(5, GENTE_PRIMOS, rota="startup")
            assert gente_pode_convidar("st_npc_rayane") and gente_pode_convidar("st_npc_italo")
            evo_gente_primos()
            im_iniciar(7)
            assert {"st_npc_italo", "st_npc_rayane"} <= set(favor_presentes("bandejao", 7))
            assert any(o["alvo"] == "primos_bandejao" for o in im_opcoes(7))

    # Deixar para depois também tem resposta, e não gasta o assunto.
    testcase adiar_tem_resposta:
        parameter caso = [("favor_malu", "Não vou chamar agora", "deixar o convite pra depois"), ("favor_nina", "Deixar a pergunta", "guarda a pergunta"),
            ("developer_project", "Deixar para outra hora", "terminar o que estava escrevendo")]
        python:
            evo_gente_base(5, [caso[0]] if caso[0].startswith("favor_") else [])
            if caso[0] == "favor_malu":
                evo_gente_favor("copa_aterro", 5, ("combinar", "conferir"))
                gente_copa_mudar(pedido="joga")
            elif caso[0] == "favor_nina":
                evo_gente_favor("concurso_joice", 4, ("preparar",))
                im_iniciar(5)
            else:
                gente_marcar("ficha_ivo")
            im_mostrar_local({"poi": "favor_praca"})
        run Call("evo_gente_chamar", "gente_assuntos", caso[0])
        advance until screen "choice"
        run Function(evo_gente_responder, (caso[1],), _update_screens=False) until eval (caso[2] in evo_gente_fala())
        advance until "Fim da cena."
        assert eval gente_assunto_pendente(caso[0]) or gente_opiniao(caso[0])

    # Quem só acena não gasta a conversa.
    testcase so_passar:
        $ evo_gente_mundo("joana_livro")
        run Call("evo_gente_encontro", "joana_livro")
        advance until screen "choice"
        click "Acenar e seguir"
        advance until "Fim do encontro."
        assert eval "joana_livro" not in convivencia_memoria and "joana_livro" in convivencia_agenda()
        assert eval im_registro_bloco()["acoes"] == [] and not im_ja_feita(im_semana_atual, "convivencia", "favor_cafe_esquina", "joana_livro")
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
        parameter caso = ["receita", "catalogo", "catalogo_recusa", "catalogo_antes", "zine", "danilo"]
        python:
            evo_gente_base(8, ["favor_guto", "favor_nair", "favor_dora", "favor_sergio", "favor_nara", "copa_danilo"])
            assert not any(gente_recado(c) for c in ("favor_guto", "favor_nair", "favor_dora", "favor_sergio", "favor_nara", "copa_danilo"))
            evo_gente_cadeia = {
                "receita": [("favor_guto", "favor_praca"), ("favor_nair", "favor_galeria_corredor")],
                "catalogo": [("favor_dora", "favor_praca"), ("favor_sergio", "favor_praca")],
                "zine": [("favor_sergio", "favor_praca"), ("favor_nara", "favor_galeria_corredor")],
                "danilo": [("copa_danilo", "favor_cafe_esquina")]}[caso.split("_")[0]]
            if caso == "receita":
                evo_gente_favor("feira", 7, ("preparar",), escolha="receita")
                favor_entregar("feira", "feira_receita")
            elif caso.startswith("catalogo"):
                evo_gente_favor("catalogo", 5, ("preparar",), formato="catalogo", aprovado=True)
            elif caso == "zine":
                evo_gente_favor("portfolio", 5, ("preparar", "retorno"), aprovado=True)
                favor_entregar("portfolio", "nara_zine")
                gente_marcar("nara_janela")
            else:
                evo_gente_favor("academia", 5, ("preparar", "retorno"), formato="pedido")
                evo_gente_favor("copa_aterro", 5, ("combinar", "conferir"))
            im_iniciar(8)
        # A folha só existe na volta à loja, e quem joga pode deixar com Sérgio.
        if eval caso in ("catalogo", "catalogo_recusa"):
            run Call("evo_gente_chamar", "favor_historia_catalogo", "retorno")
            run Function(evo_gente_responder, ("Aceitar a lembrança" if caso == "catalogo" else "Agradecer e deixar",), _update_screens=False) until "Fim da cena."
            assert eval gente_viveu("catalogo", "retorno") and ("sergio_folha_catalogo" in favor_estado("catalogo")["itens"]) == (caso == "catalogo")
            $ renpy._evo_folha = caso == "catalogo" and favor_documento_corpo("sergio_folha_catalogo")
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
            assert eval "lacuna" not in favor_documento_corpo("feira_receita").split("\n")[0] and gente_item_nome("feira_receita") == "Receita de Nair, com o tempo do forno"
        # A medida nova está na consulta da loja, com ou sem a folha; a folha guardada continua como era.
        if eval caso.startswith("catalogo"):
            $ im_mostrar_local({"poi": "favor_galeria_balcao"})
            assert eval "42 cm" in cenario_informacao_servico()[1]
        if eval caso == "catalogo":
            assert eval favor_documento_corpo("sergio_folha_catalogo") == renpy._evo_folha

    # Joana só fala em "outra dessas" depois que a luminária foi vendida.
    testcase luminaria_vendida:
        parameter vendida = [False, True]
        python:
            evo_gente_base(8, ["st_npc_joana"], rota="startup")
            evo_gente_favor("catalogo", 5, ("preparar", "retorno") if vendida else ("preparar",), formato="catalogo", aprovado=True)
            im_iniciar(8)
        run Call("evo_gente_conversa", "st_npc_joana", "favor_cafe_esquina")
        run Function(evo_gente_responder, ("Eu chutaria",), _update_screens=False) until eval (("outra dessas" if vendida else "por causa de um chute") in evo_gente_fala())
        advance until "Fim da conversa."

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
        run Function(evo_gente_responder, (), _update_screens=False) until "Fim do encontro."
        assert eval gente_nara["janela"] == "onibus" and gente_visto("nara_janela")
        run FileLoad("evo_gente_meio", confirm=False)
        pause until screen "choice"
        assert eval gente_nara == {} and not gente_visto("nara_janela") and "nara_janela_1" not in convivencia_memoria
        click id "choice_opcao_0"
        pause until "A sua? Nossa, que honra!"
        advance until screen "choice"
        assert eval gente_nara["janela"] == "quarto"
        run Rollback() until "A do meu quarto, de noite"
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
            evo_gente_base(5, GENTE_PRIMOS, rota="startup")
            evo_gente_livres(())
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
            evo_gente_base(5, GENTE_PRIMOS if caso[0] in GENTE_PRIMOS else [caso[0]], rota=caso[2])
            evo_gente_livres(())
            evo_gente_favor("copa_aterro", 5, ("combinar", "conferir"))
            gente_copa_mudar(pedido="joga")
        # Os avisos do favor preparado aqui em cima cobririam o rosto na foto.
        run Function(hud_avisos_limpar)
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
            ("e", "saude", "joga", (), None, 2),
            ("f", "saude", "beira", ("joice",), "torce", 2)]
        python:
            evo_gente_base(6, rota=caso[1])
            evo_gente_favor("copa_aterro", 6, ("combinar", "conferir"))
            gente_copa_mudar(pedido=caso[2], joice=caso[4], placar=caso[0] == "f")
            gente_convidar(*caso[3])
            store.encontro_marcado = {"programa": "cinema", "hora": "sabado_noite", "objeto": "nada", "semana": 6}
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
        assert eval all(gente_lembra_do_jogo(c) for c in caso[3] + ("copa_tomas",)) and gente_lembra_do_jogo("favor_sergio") == (caso[0] == "f")

    # A hora sai da tabela que a mesa publicou, na ordem de Tomás ou com os dois jogos trocados.
    testcase hora_do_jogo:
        parameter caso = [(None, 960), ((960, 990), 960), ((990, 960), 990)]
        python:
            evo_gente_base(6)
            evo_gente_favor("copa_aterro", 6, ("combinar", "conferir"))
            gente_copa_mudar(pedido="beira")
            assert gente_jogo_inicio() == (960, False)
            if caso[0]:
                site = copa_estado()
                site.update(publica=1, formato="antes_depois", historico=[{"versao": 1, "estado": "publica", "jogos": copa_jogos(1)}])
                copa_gravar(site)
                assert copa_preparar_revisao()
                for i, minuto in enumerate(caso[0]):
                    copa_regua_poe(2, i, minuto)
                # O rascunho da mesa não vale.
                assert gente_jogo_inicio() == (960, False)
                assert copa_confirmar_recebimento("D", "Renato") and copa_publicar(2, "jogador"), copa_impedimentos(2)
            assert gente_jogo_inicio() == (caso[1], caso[0] is not None)
        run Call("evo_gente_chamar", "gente_campeonato", 6)
        pause until "Sábado, quatro"
        assert eval (game_hour, game_minute) == divmod(caso[1], 60)
        assert eval ("quatro e meia" in evo_gente_fala()) == (caso[1] == 990)
        $ renpy._evo_avisou = False
        run Function(evo_gente_hora_passo, _update_screens=False) until "No fim da tarde"
        assert eval renpy._evo_avisou == (caso[0] is None)
        assert eval (game_hour, game_minute) == divmod(caso[1] + 80, 60)
        run Function(evo_gente_responder, (), _update_screens=False) until "Fim da cena."

    # O jogo de sábado e o encontro com Joice no mesmo fim de semana, cada horário na sua partida.
    testcase jogo_e_encontro:
        parameter caso = [("cinema", "sabado_noite", (19, 30), "espera ao lado do cartaz"), ("praca", "domingo_manha", (9, 40), "Defendi esse banco")]
        python:
            evo_gente_base(6, ["joice"])
            evo_gente_favor("copa_aterro", 6, ("combinar", "conferir"))
            gente_copa_mudar(pedido="joga", joice="joga")
            gente_convidar("joice")
            store.encontro_marcado = {"programa": caso[0], "hora": caso[1], "objeto": "nada", "semana": 6}
        run Call("evo_gente_chamar", "im_ponto_parada", 6)
        run Function(evo_gente_responder, (), _update_screens=False) until "ainda tem a gente, hein?"
        assert eval not gente_copa.get("feito") and plano_nome() == "gente_campo_mar"
        run Function(evo_gente_responder, (), _update_screens=False) until eval (caso[3] in evo_gente_fala())
        assert eval gente_copa["feito"] and (game_hour, game_minute) == caso[2]
        screenshot rw_insp.cap("evo_gente_encontro_%s" % caso[1])

    # Com movimento, a bola anda e o cartão vira; o quadro final é o mesmo de quem desligou.
    # O chute soa quando a bola sai do pé, e o apito só no fim, nos dois modos.
    testcase jogo_com_movimento:
        parameter caso = [("joga", 0, "passe", True), ("joga", 1, "chute", True), ("beira", 2, "cartao", True), ("joga", 0, "passe_parado", False), ("beira", 2, "cartao_parado", False)]
        python:
            persistent.vida_movimento = caso[3]
            evo_gente_base(6)
            evo_gente_favor("copa_aterro", 6, ("combinar", "conferir"))
            gente_copa_mudar(pedido=caso[0], placar=True)
        run Call("evo_gente_chamar", "gente_campeonato", 6)
        advance until screen "choice"
        $ RW_AUDIO_LOG[:] = []
        click id ("choice_opcao_%d" % caso[1])
        pause 0.3
        assert eval (("sfx", "chute") in RW_AUDIO_LOG) == (caso[0] == "joga") and ("sfx", "apito_campo") not in RW_AUDIO_LOG
        screenshot rw_insp.cap("evo_gente_mov_%s_1" % caso[2])
        pause 0.5
        screenshot rw_insp.cap("evo_gente_mov_%s_2" % caso[2])
        pause 1.5
        screenshot rw_insp.cap("evo_gente_mov_%s_3" % caso[2])
        run Function(evo_gente_responder, (), _update_screens=False) until "assobia com dois dedos"
        assert eval [v for k, v in RW_AUDIO_LOG if k == "sfx"][-1] == "apito_campo"
        run Function(evo_gente_responder, (), _update_screens=False) until "Fim da cena."
        $ persistent.vida_movimento = False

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
        assert eval "feito" not in gente_copa and not gente_lembra_do_jogo("copa_tomas")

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
            assert gente_lembra_do_jogo(cid)
        run Call("evo_gente_conversa", cid, "favor_praca")
        run Function(evo_gente_responder, (), _update_screens=False) until "Fim da conversa."
        assert eval gente_visto("jogo_" + cid) and not gente_lembra_do_jogo(cid)

    # Da agenda ao reencontro: com as conversas gastas, a lembrança traz a pessoa de volta uma vez, e a prima lembra também.
    testcase lembranca_pela_agenda:
        parameter caso = [("npc_roommate", (), "saude", 7), ("st_npc_italo", ("st_npc_rayane",), "startup", 8), ("favor_sergio", (), "saude", 7), ("copa_danilo", (), "corporativo", 8)]
        python:
            evo_gente_base(caso[3], (caso[0],) + caso[1], {i: 4 for i, e in CONVIVENCIA_ENCONTROS.items() if i != "primos_bandejao"}, caso[2])
            evo_gente_livres(())
            if caso[1]:
                store.convivencia_memoria = dict(convivencia_memoria, primos_bandejao=7)
            assert not [e for e in convivencia_agenda().values() if caso[0] in (e["cid"],) + e.get("junto", ())]
            evo_gente_favor("copa_aterro", caso[3], ("combinar", "conferir"))
            gente_copa_mudar(pedido="joga", placar=True, convidados=(caso[0],) + caso[1], feito=True)
            store.im_minutos, store.energia_semana = 240, 8
            assert convivencia_agenda()[evo_gente_no_mapa(caso[0])["alvo"]]["retomada"]
            renpy._evo_memoria = dict(convivencia_memoria)
        run Call("evo_gente_tarde")
        pause until screen "im_mapa"
        run Function(evo_gente_devolver, evo_gente_ir(caso[0]), _update_screens=False)
        pause until not screen "im_mapa"
        advance until screen "choice"
        screenshot rw_insp.cap("evo_gente_lembranca_%s" % caso[0])
        run Function(evo_gente_responder, (), _update_screens=False) until screen "im_mapa"
        assert eval all(gente_visto("jogo_" + c) for c in (caso[0],) + caso[1]) and convivencia_memoria == renpy._evo_memoria
        assert eval not [e for e in convivencia_agenda().values() if e.get("retomada") and caso[0] in (e["cid"],) + e.get("junto", ()) and not convivencia_visitas.get(e["id"])]

    # A cozinha volta toda semana com assunto novo; o que conta uma história acontece uma vez.
    testcase cozinha_e_gente:
        python:
            evo_gente_base(6, ["favor_sergio"], {"sergio_placar": 5})
            evo_gente_favor("copa_aterro", 6, ("combinar", "conferir"))
            gente_copa_mudar(pedido="joga")
            assert gente_placar() and not convivencia_reabre("sergio_placar") and "sergio_placar" not in convivencia_agenda()
            evo_gente_base(8, ["npc_roommate"], {i: 5 for i, e in CONVIVENCIA_ENCONTROS.items() if e["cid"] == "npc_roommate"})
            store.convivencia_memoria = dict(convivencia_memoria, rafa_cozinha=7)
            store.jogos_conversas = {"louca_nunca", "rafa"}
            assert convivencia_reabre("rafa_cozinha") and not convivencia_agenda()["rafa_cozinha"].get("retomada")
            jogos_conversas.add("louca_escorredor")
            gente_copa_mudar(feito=True)
            assert "rafa_cozinha" not in convivencia_agenda()
            gente_copa_mudar(convidados=("npc_roommate",))
            assert convivencia_agenda()["rafa_cozinha"]["retomada"]
        run Call("evo_gente_encontro", "rafa_cozinha")
        advance until screen "choice"
        assert eval "está na cozinha outra vez" in _last_say_what
        run Function(evo_gente_responder, (), _update_screens=False) until "Fim do encontro."
        assert eval gente_visto("jogo_npc_roommate") and convivencia_memoria["rafa_cozinha"] == 7

    # ---------------- no caminho ----------------

    testcase caminho_cena:
        parameter caso = [("sergio", "favor_cafe_esquina"), ("ademar", "favor_orla"), ("italo", "favor_praca"), ("nara", "favor_galeria_corredor"), ("renato", "favor_galeria_corredor"),
            ("tomas", "favor_galeria_corredor"), ("nair", "favor_academia_recepcao"), ("dora", "favor_academia_recepcao"), ("iara", "favor_academia_recepcao")]
        python:
            if caso[0] == "iara":
                # Sem o varal, a pancada de chuva não vem.
                evo_gente_base(7, ["favor_iara"], {e: 4 for e in CONVIVENCIA_ENCONTROS})
                store.im_local, store.game_hour, store.game_minute = "favor_republica_cozinha", 15, 0
                assert gente_caminho_escolher(im_deslocamento_info({"poi": caso[1]})) is None
                # Montagem na 5, volta na 6 e conversa na 7, como no calendário do favor.
                for semana, etapa in ((5, "preparar"), (6, "retorno"), (7, "continuidade")):
                    evo_gente_favor("varal_chuva", semana, (etapa,))
                assert favor_estado("varal_chuva")["semanas"] == {"preparar": 5, "retorno": 6, "continuidade": 7}
            evo_gente_base(7 if caso[0] == "iara" else 5, [GENTE_CAMINHO[caso[0]][0]], {e: 4 for e in CONVIVENCIA_ENCONTROS}, "startup" if caso[0] == "italo" else "saude")
            # Num caso com parâmetro, atribuição solta fica no teste e não chega ao jogo.
            store.im_local, store.game_hour, store.game_minute = "favor_republica_cozinha", 15, 0
            assert gente_caminho_escolher(im_deslocamento_info({"poi": caso[1]})) == caso[0], gente_caminho_opcoes(im_deslocamento_info({"poi": caso[1]}))
        run Call("evo_gente_trajeto", caso[1])
        advance until screen "choice"
        screenshot rw_insp.cap("evo_gente_caminho_%s" % caso[0])
        click id "choice_opcao_0"
        advance until "Fim da cena."
        assert eval gente_caminho_memoria["vistos"] == {caso[0]: im_semana_atual} and im_local == caso[1]
        assert eval not any(renpy.showing(t) for t in ("favor_pessoa", "st_npc_italo", "favor_ademar", "favor_nair", "favor_iara", "copa_renato", "copa_tomas", "favor_dora"))

    # Um por semana, nunca em dois trajetos seguidos, cinco por partida, só gente conhecida e livre.
    testcase caminho_limite:
        $ evo_gente_limite()
