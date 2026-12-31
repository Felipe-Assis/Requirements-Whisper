# Percorre as três rotas com o piloto automático, acertando ou errando a primeira resposta de cada
# questão, e confere a cada fala se o notebook só cita o que a pessoa já ouviu nesta partida.
# O histórico é o da partida: procurar a frase no roteiro inteiro não mostra se ela foi vivida.
init 999 python in rw_nb3:
    import os
    import store
    from store import renpy, config, autopiloto

    # Texto do notebook que afirma um fato -> trechos que precisam ter sido ouvidos antes.
    EXCECOES = {
        "saude_reg_casos_uso": ("nome, data de nascimento e nome da mãe",),
        "saude_reg_arquitetura": ("Às 21h, dia 11",),
        "st_reg_criterio": ("guarda a data em que a Bia apagou o gasto",),
        "st_reg_lgpd": ("registros de acesso",),
        "co_reg_manutencao": ("mudança padrão",),
        "co_reg_criterio": ("A rotina fica.",),
        "co_reg_legado": ("73",),
    }
    BILHETES = {"startup": "anota a hora, o lugar", "saude": "comida barata", "corporativo": "gelada"}
    SEMANAS = {
        "saude": (
            ("Implantação", "O roteiro da entrevista ainda está em branco"),
            ("Perdi tudo", "elatório", "avis"),
            ("der 11: recusar",),
            ("deu conta da festa", "ninguém aqui conhece essa API"),
            ("Só dois.",),
            ("Fim da Semana 6",),
            ("vamos ver o que aconteceu em cada teste", "vale dois pontos"),
            ("mais de 1000 pacientes", "repetiram aquele cadastro"),
        ),
        "startup": (
            ("R$ 14", "opção de excluir"),
            ("Ela almoçou uma vez, o app contou duas", "confere no caderno"),
            ("como é que eu sei que terminei", "Ainda não disse o que achou"),
            ("importação bancária",),
            ("Os downloads foram para o slide pequeno", "pode levar horas ou dias"),
            ("apareceu um café só", "aguenta os calouros todos"),
            ("em até 15 dias", "a 1.0 foi para as lojas"),
            ("apareceu uma vez só", "alouros"),
        ),
        "corporativo": (
            ("Catorze meses depois, cancelaram tudo", "não estava em documento nenhum"),
            ("ligou três vezes", "ainda não sabe quanto custa"),
            ("A rotina fica.", "vai passar o fim de semana desenhando"),
            ("O SGC continua fazendo o que já faz", "se aposenta em março"),
            ("O ensaio está feito", "na quinta da semana 7"),
            ("três espaços na descrição já é recusado", "entra com o perfil errado"),
            ("2012", "A janela é no sábado, da meia-noite às quatro"),
            ("O Compasso está no ar", "ficou para outra janela"),
        ),
    }

    estado = {"ligado": False}

    def ligar(rota, certa):
        """Na questão com resposta marcada (ajuda=True), certa escolhe essa; errada, outra na primeira vez."""
        estado.update(ligado=True, certa=certa, falas=[], achadas=set(), faltas=[], continuar=[], questoes=set(),
                      erradas=0, original=autopiloto._escolher_menu)
        autopiloto._escolher_menu = escolher
        if certa:
            # Favores e conversas com Joice, para o notebook chegar cheio ao fim.
            autopiloto.ligar(rota, "primeira", forcar=store.RW_COV_FORCAR, mapa="favores", joice=True,
                             favores=autopiloto.alvos_de(("mostra", "feira", "jantar", "concurso_joice")))
            autopiloto.ap.celular_joice = 1
        else:
            autopiloto.ligar(rota, "ultima")

    def desligar():
        if estado["ligado"]:
            estado["ligado"] = False
            autopiloto._escolher_menu = estado["original"]
        autopiloto.desligar()

    def escolher(itens):
        validos = [n for n, i in enumerate(itens) if i.action is not None]
        certos = [n for n in validos if (i := itens[n]).kwargs.get("ajuda")]
        if certos and len(certos) < len(validos):
            chave = (str(renpy.game.context().current), tuple(str(i.caption) for i in itens))
            repetida = chave in estado["questoes"]
            estado["questoes"].add(chave)
            if estado["certa"] or repetida:
                return certos[0]
            estado["erradas"] += 1
            return next(n for n in validos if n not in certos)
        return estado["original"](itens)

    def ouviu(trecho, quem=None):
        if (trecho, quem) in estado["achadas"]:
            return True
        if any(trecho in texto and (quem is None or quem in autor) for autor, texto in estado["falas"]):
            estado["achadas"].add((trecho, quem))
            return True
        return False

    def conferir():
        """Tudo o que o notebook mostraria agora."""
        if not store.notebook_projeto_escolhido():
            return
        rota = store.current_route()
        faltas = []
        for rec, ok in store.registros_rota():
            if not ok:
                continue
            ficha = store.caderno_registro(rec)
            nome = store.__(store.AMIGOS_DATA[ficha["contato"]]["name"])
            if not ouviu(ficha["fala"], nome):
                faltas.append((rec["id"], ficha["fala"]))
            excecao = store.caderno_excecao(rec["id"])
            if excecao:
                trechos = EXCECOES[rec["id"]] + (("seis meses",) if "seis meses" in excecao["texto"] else ())
                faltas += [("exceção " + rec["id"], t) for t in trechos if not ouviu(t)]
        for semana in store.caderno_semanas():
            faltas += [("semana %d" % semana, t) for t in SEMANAS[rota][semana - 1] if not ouviu(t)]
        bilhete = store.NOTEBOOK_BILHETES[rota]
        if (not isinstance(bilhete, tuple) or bilhete[0]()) and not ouviu(BILHETES[rota]):
            faltas.append(("bilhete", BILHETES[rota]))
        # O relógio do notebook não passa para a semana seguinte antes do fim desta.
        if not store.im_semana_atual and store.agenda_semana_visivel() > store.agenda_semana_atual:
            faltas.append(("semana adiantada", store.agenda_semana_visivel()))
        onde = autopiloto._label_atual()
        for falta in faltas:
            if falta not in [f[:2] for f in estado["faltas"]]:
                estado["faltas"].append(falta + (onde,))
        if hasattr(store, "caderno_continuar"):
            agora = store.caderno_continuar()
            texto = renpy.substitute(store.__(agora["texto"])) if agora else None
            linha = (store.agenda_semana_visivel(), onde, texto, agora and agora["registro"])
            if not estado["continuar"] or estado["continuar"][-1][2:] != linha[2:]:
                estado["continuar"].append(linha)

    def ao_falar(entrada):
        # A conferência vem antes da fala nova: é o que a pessoa veria se abrisse o notebook no instante anterior.
        if estado["ligado"]:
            conferir()
            estado["falas"].append((renpy.filter_text_tags(entrada.who or "", allow=[]),
                                    renpy.filter_text_tags(entrada.what or "", allow=[])))

    config.history_callbacks.append(ao_falar)

    def gravar(nome):
        """O percurso de "Para continuar", com a última cena, para leitura de gente."""
        pasta = os.environ.get("RW_INSPECAO_DIR")
        if pasta:
            with open(os.path.join(pasta, nome + ".txt"), "w", encoding="utf-8") as f:
                f.write("erradas: %d, falas: %d, faltas: %r\n" % (estado["erradas"], len(estado["falas"]), estado["faltas"]))
                f.writelines("%s | %s | %s | %s\n" % linha for linha in estado["continuar"])

    def momentos_sem_texto():
        """Chamadas do fluxo das rotas que não têm um "Para continuar" próprio."""
        import re
        faltam = []
        for rota, arquivo in (("saude", "script.rpy"), ("startup", "story/rota_startup/rota_startup.rpy"),
                              ("corporativo", "story/rota_corporativo/rota_corporativo.rpy")):
            with renpy.open_file(arquivo, encoding="utf-8") as f:
                for linha in f:
                    achado = re.match(r"\s*call .* from (_\w+)", linha)
                    if (achado and not achado.group(1).startswith(("_rota_", "_scene_epilogo"))
                            and achado.group(1) not in store.CADERNO_CONTINUAR[rota]):
                        faltam.append(achado.group(1))
        return faltam


testsuite evo_notebook_rotas:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"

    after testcase:
        run Hide("notebook_registros")
        $ rw_nb3.desligar()

    testcase todo_momento_tem_o_que_falta:
        assert eval rw_nb3.momentos_sem_texto() == []
        assert eval all(reg is None or reg in {r["id"] for r in route_records(rota)} for rota in ROUTES for passos in CADERNO_CONTINUAR[rota].values() for _f, _t, reg in passos)
        assert eval all(passos[-1][0] is None for rota in ROUTES for passos in CADERNO_CONTINUAR[rota].values())

    testcase notebook_so_cita_o_que_foi_vivido:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter certa = [True, False]
        $ rw_nb3.ligar(rota, certa)
        run Start()
        pause until eval autopiloto.terminou() timeout 900
        $ rw_nb3.conferir()
        $ rw_nb3.gravar("%s_%s" % (rota, "certa" if certa else "errada"))
        assert eval autopiloto.relatorio()["motivo"] == "ok"
        assert eval autopiloto.relatorio()["erros"] == []
        assert eval certa or rw_nb3.estado["erradas"] >= 8
        assert eval registros_contagem() == (8, 8)
        assert eval caderno_semanas() == list(range(8, 0, -1))
        assert eval rw_nb3.estado["faltas"] == []
        # As oito páginas no fim da partida, com o conteúdo que o percurso juntou.
        $ rw_notebook_lugar.clear()
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        $ rw_nb2_n = "s8_%s_%s_" % (rota, "certa" if certa else "errada")
        $ rw_nb2.cap(rw_nb2_n + "mesa")
        pause 0.1
        click id "notebook_aba_registros"
        pause 0.2
        $ rw_nb2.cap(rw_nb2_n + "registros")
        pause 0.1
        click id "notebook_pagina_semanas"
        pause 0.2
        $ rw_nb2.cap(rw_nb2_n + "semanas")
        pause 0.1
        click id "notebook_aba_documentos"
        pause 0.2
        $ rw_nb2.cap(rw_nb2_n + "documentos")
        pause 0.1
        click id "notebook_aba_mensagens"
        pause 0.2
        $ rw_nb2.cap(rw_nb2_n + "correio")
        pause 0.1
        click id "notebook_aba_papo"
        pause 0.2
        $ notebook_papo_abrir(([c for c in notebook_conversas() if conversa_mensagens(c)] or notebook_conversas())[0])
        pause 0.3
        $ rw_nb2.cap(rw_nb2_n + "papo")
        pause 0.1
        click id "notebook_aba_favores"
        pause 0.2
        assert eval not any("semana 0" in t for t in rw_nb2.textos())
        $ rw_nb2.cap(rw_nb2_n + "favores")
        pause 0.1
        click id "notebook_aba_conquistas"
        pause 0.2
        $ rw_nb2.cap(rw_nb2_n + "conquistas")
        pause 0.1
        click id "notebook_agenda"
        pause 0.2
        $ rw_nb2.cap(rw_nb2_n + "agenda")
        pause 0.1
