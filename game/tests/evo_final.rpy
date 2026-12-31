# Fim da história e quarto: os momentos da nota (J11), as empresas que conversam (J04), o fim de
# tarde com Joice, a curta (H05) e o que atravessa partidas. Capturas em RW_INSPECAO_DIR quando
# RW_FINAIS_CAPTURA está definido.
init 31 python in rw_final:
    from store import *
    import store

    CAPTURA = bool(__import__("os").environ.get("RW_FINAIS_CAPTURA"))
    GUARDADOS = ("rw_finais", "rw_mural_foto", "rw_apps_lugares", "texto_maior", "vida_movimento")

    def guardar():
        store.renpy._rw_final_antes = ({n: getattr(persistent, n) for n in GUARDADOS}, store._preferences.transitions)

    def devolver():
        dados, transicoes = store.renpy._rw_final_antes
        for n, v in dados.items():
            setattr(persistent, n, v)
        store._preferences.transitions = transicoes
        del store.renpy._rw_final_antes

    def limpo(frases):
        assert not [f for f in frases if "[" in f or "{" in f or "None" in f], frases

    def teste_momentos(rota):
        rw = store.rw_finais
        store.persistent.rw_finais = None
        store.chosen_job = rota
        store.cg_vistas = []
        # Sem nada guardado, nenhuma área afirma o que aconteceu.
        assert not any(finais_momentos(p) for p, _m, _n in FINAIS_PARTES if p != "extras"), rota
        rw.partida(rota, "consistente", 9, 3, 8, True, 1, 0, 3, 0, 2)
        setattr(store, "amizade_" + route_team(rota)[0], 4.0)
        store.joice_encontros = {1: {"local": "joice_campus"}, 4: {"local": "joice_campus"}}
        poi = next(p for p in im_mapa_dados(rota)["pois"] if p["id"] == "joice_cafe")
        store.im_feitas = {rota: {3: {"acoes": [["joice_cafe", "visita_publica", "joice_cafe"]] * 2}}}
        antes = finais_ranking(rota)
        tudo = {p: finais_momentos(p) for p, _m, _n in FINAIS_PARTES}
        for frases in tudo.values():
            assert frases, tudo
            limpo(frases)
        sem, com = finais_decisoes(rota)
        assert len([f for f in tudo["decisoes"] if f.endswith(": de primeira.")]) == len(sem)
        assert len([f for f in tudo["decisoes"] if f.endswith(": com ajuda.")]) == len(com)
        assert tudo["amizades"][0].endswith(finais_txt(AMIGOS_DATA[route_team(rota)[0]]["name"]) + "."), tudo["amizades"]
        assert len([f for f in tudo["vida"] if __(poi["nome"]) in f]) == 1, tudo["vida"]
        assert "nas semanas 1 e 4" in tudo["vida"][-1], tudo["vida"]
        # Ler os momentos não muda a nota.
        assert finais_ranking(rota) == antes

    def teste_entrega(rota):
        store.chosen_job = rota
        store.rw_finais.entrega(rota, "revisao")
        frases = finais_momentos("entrega")
        limpo(frases)
        assert [f for f in frases if "a falha é crítica" in f], frases

    def teste_melhor(rota):
        rw = store.rw_finais
        store.persistent.rw_finais = None
        store.finais_marca = FinaisMarca()
        fraca = ("pendente", 6, 6, 8, True, 1, 2.5, 0, 2, 1)
        boa = ("consistente", 9, 3, 8, True, 2, 4, 2, 3, 2)
        r = rw.partida(rota, *fraca)
        finais_registrar("faixas")
        assert finais_antes() is None and finais_melhores()[rota]["total"] == r["total"]
        # Rever a retrospectiva na mesma partida não a compara com ela mesma.
        finais_registrar("faixas")
        assert finais_antes() is None
        # Outra partida, melhor: compara com a anterior e passa a ser a guardada.
        store.finais_marca = FinaisMarca()
        r2 = rw.partida(rota, *boa)
        finais_registrar("faixas")
        assert finais_antes()["total"] == r["total"] and finais_melhores()[rota]["total"] == r2["total"]
        # Uma terceira, mais fraca, não apaga a melhor.
        store.finais_marca = FinaisMarca()
        store.projeto_entregas = {}
        finais_registrar("faixas")
        assert finais_antes()["total"] == r2["total"] == finais_melhores()[rota]["total"]
        # A melhor é só desta rota, e o álbum continua com as mesmas quatro partes.
        assert list(finais_melhores()) == [rota] and set(finais_album()) == {"carreira", "vida", "rotas", "faixas"}
        for estranho in ("x", {"melhores": None}, {"melhores": {rota: {"letra": "A"}}}, {"melhores": {"nada": {}}}):
            store.persistent.rw_finais = estranho
            assert finais_melhores() == {}, estranho

    FILMES = {"startup": ["u1", "j8_chuva", "u5"], "saude": ["s1", "s4", "favor_jantar"], "corporativo": ["c1", "c4", "c3"]}

    def com_filme(rota, vistas=3, todos=True):
        store.chosen_job = rota
        store.cg_vistas = FILMES[rota][:vistas]
        store.player_name = "Alex"
        for c in ["joice", "npc_roommate"] + route_team(rota):
            setattr(store, "contato_" + c, todos)

    def teste_respostas(rota):
        """Toda imagem do filme tem resposta de Joice, Rafa e da equipe inteira, sobre aquela imagem."""
        com_filme(rota)
        assert curta_cenas() == FILMES[rota]
        for cg in FILMES[rota]:
            assert set(CURTA_RESPOSTAS[cg]) == {"joice", "npc_roommate"} | set(route_team(rota)), cg
            assert renpy.loadable(curta_arquivo(cg)), cg
            limpo(list(CURTA_RESPOSTAS[cg].values()))
        assert sum(len(CURTA_RESPOSTAS[cg]) for cg in FILMES[rota]) == {"startup": 18, "saude": 30, "corporativo": 18}[rota]
        # Com menos imagens o filme encurta; sem nenhuma, não existe. Sem conhecidos, não há para quem mandar.
        com_filme(rota, 2, todos=False)
        assert curta_segundos(curta_cenas()) == 8 and curta_pessoas() == []
        store.cg_vistas = ["j3", FILMES["saude" if rota != "saude" else "startup"][0]]
        assert curta_cenas() == []

    def teste_cortica():
        """A foto mandada guarda quem curtiu; as antigas ficam; trocar a escolha não duplica."""
        com_filme("startup")
        store.persistent.rw_mural_foto = {"rota": "saude", "cg": "s4", "curtiu": "joice"}
        store.curta_marca, store.curta_envio, store.curta_voltou = CurtaMarca(), None, False
        store.epi_mural_cg = "u1"
        epi_guardar_lembranca()
        assert epi_lembrancas() == [{"rota": "startup", "cg": "u1"}, {"rota": "saude", "cg": "s4", "curtiu": "joice"}]
        amizade = [get_friendship_point(c) for c in curta_pessoas()]
        curta_mandar("st_mentora", "u5", "  até   logo  ")
        epi_guardar_lembranca()
        fotos = epi_lembrancas()
        assert fotos == [{"rota": "startup", "cg": "u1"}, {"rota": "startup", "cg": "u5", "curtiu": "st_mentora"},
                         {"rota": "saude", "cg": "s4", "curtiu": "joice"}], fotos
        assert [get_friendship_point(c) for c in curta_pessoas()] == amizade
        m = conversa_mensagens("st_mentora")[-2:]
        assert m[0]["autor"] == "user" and m[0]["texto"].endswith("12 segundos kkk\naté logo") and m[0]["foto"] == curta_arquivo("u5")
        assert m[1]["texto"] == CURTA_RESPOSTAS["u5"]["st_mentora"]
        # O coração desta partida espera o quarto voltar. O de outra partida já está no papel.
        assert [epi_curtiu(f) for f in fotos] == [None, None, "joice"]
        store.curta_voltou = True
        assert [epi_curtiu(f) for f in fotos] == [None, "st_mentora", "joice"]
        # Voltar a fala desfaz o envio, não a foto gravada: o coração também some.
        store.curta_envio, store.curta_voltou = None, False
        assert epi_curtiu(fotos[1]) is None
        # Partida nova.
        store.curta_marca = CurtaMarca()
        assert epi_curtiu(fotos[1]) == "st_mentora"
        epi_tirar_lembranca(1)
        assert [f["cg"] for f in epi_lembrancas()] == ["u1", "s4"]
        # Contato que não é da rota da foto não vira coração.
        store.persistent.rw_mural_foto = {"rota": "saude", "cg": "s4", "curtiu": "co_dev"}
        assert epi_lembranca() == {"rota": "saude", "cg": "s4"}

    def concluiu(*rotas):
        """Rotas que chegaram ao fim em outras partidas, com letra no álbum e o filme de cada uma."""
        return {"faixas": dict((r, "B") for r in rotas), "concluidas": dict((r, list(FILMES.get(r, ()))) for r in rotas)}

    # ---------- os casos do parecer ----------
    def mural(antes=None):
        """A cortiça como outra partida a deixou, e esta partida ainda sem envio."""
        store.persistent.rw_mural_foto = antes
        store.curta_marca, store.curta_envio, store.curta_voltou, store.epi_mural_cg = CurtaMarca(), None, False, None

    def guarda(cg):
        store.epi_mural_cg = cg
        epi_guardar_lembranca()

    def parede():
        return [(f["cg"], f.get("curtiu")) for f in epi_lembrancas()]

    def teste_retiradas():
        """O que sai da cortiça não volta quando outra foto é guardada."""
        com_filme("startup")
        mural({"rota": "saude", "cg": "s4", "curtiu": "joice"})
        guarda("u1")
        epi_tirar_lembranca()
        epi_tirar_lembranca()
        assert parede() == []
        guarda("u5")
        assert parede() == [("u5", None)], parede()
        # A que foi mandada também sai de vez.
        mural()
        curta_mandar("st_mentora", "u5", "")
        guarda("u1")
        assert parede() == [("u1", None), ("u5", "st_mentora")], parede()
        epi_tirar_lembranca(1)
        guarda("j8_chuva")
        assert parede() == [("j8_chuva", None)], parede()

    def teste_troca_conserva():
        """Trocar a escolha devolve a antiga que ela cobria, e a mais velha volta quando há lugar."""
        com_filme("startup")
        mural({"rota": "startup", "cg": "u1"})
        guarda("u1")
        assert parede() == [("u1", None)], parede()
        guarda("u5")
        assert parede() == [("u5", None), ("u1", None)], parede()
        velhas = [{"rota": "saude", "cg": c} for c in ("s1", "s4", "s6", "favor_jantar")] + [{"rota": "corporativo", "cg": "c1"}]
        mural(dict(velhas[0], outras=velhas[1:]))
        guarda("u5")
        assert [c for c, _q in parede()] == ["u5", "s1", "s4", "s6", "favor_jantar"], parede()

    def teste_mesma_foto_curtida():
        """A mesma imagem, de novo e sem mandar, é uma foto nova: a antiga fica com o coração dela."""
        com_filme("startup")
        mural({"rota": "startup", "cg": "u1", "curtiu": "joice"})
        guarda("u1")
        assert parede() == [("u1", None), ("u1", "joice")], parede()
        assert [epi_curtiu(f) for f in epi_lembrancas()] == [None, "joice"]
        store.curta_voltou = True
        assert [epi_curtiu(f) for f in epi_lembrancas()] == [None, "joice"]
        # Mandada a outra pessoa: um coração por foto, e o novo só quando o quarto volta.
        mural({"rota": "startup", "cg": "u1", "curtiu": "joice"})
        curta_mandar("st_mentora", "u1", "")
        guarda("u1")
        assert parede() == [("u1", "st_mentora"), ("u1", "joice")], parede()
        assert [epi_curtiu(f) for f in epi_lembrancas()] == [None, "joice"]
        store.curta_voltou = True
        assert [epi_curtiu(f) for f in epi_lembrancas()] == ["st_mentora", "joice"]

    def fatos(rota, pausa=False, feito=True):
        """A semana 8 com o túnel, o palco e a virada já vividos, ou ainda não."""
        store.chosen_job, store.agenda_semana_atual = rota, 8
        store.co_ensaio_reversao = "pausa" if pausa else ""
        store.st_tunel = {"etapa": "voltou", "gesto": None} if feito else None
        store.telas_etapa = "reaberto" if feito else "janela_inicio"
        # A ilustração da chegada à torre não prova que a virada terminou.
        store.cg_vistas = ["u5"] if feito and rota == "startup" else ["c3"]

    def teste_quarto_antes_do_fato():
        for rota in ("startup", "corporativo"):
            fatos(rota)
            depois = [quarto_frase(o) for o in QUARTO_FIM_DO_DIA]
            fatos(rota, feito=False)
            agora = [quarto_frase(o) for o in QUARTO_FIM_DO_DIA]
            store.agenda_semana_atual = 7
            assert agora == [quarto_frase(o) for o in QUARTO_FIM_DO_DIA], agora
            assert not set(agora) & set(depois), agora
        # Entre o túnel e o palco, só a caneca muda.
        fatos("startup", feito=False)
        store.st_tunel = {"etapa": "voltou", "gesto": None}
        assert "túnel" in quarto_frase("caneca") and "palco" not in quarto_frase("bilhete")

    def teste_sete_passos():
        com_filme("corporativo")
        for pausa in (False, True):
            fatos("corporativo", pausa)
            curta_mandar("co_qualidade", "c3", "")
            resposta = conversa_mensagens("co_qualidade")[-1]["texto"]
            bilhete = quarto_frase("bilhete")
            limpo([resposta, bilhete])
            assert ("Sete passos" in resposta) == pausa and ("seis passos" in resposta) != pausa, resposta
            assert ("sétimo" in bilhete) == pausa, bilhete
            store.rw_conversas = {}

    def teste_reunidas():
        """Quem já foi à reunião nesta partida não se apresenta de novo nem volta a ser desconhecido."""
        com_filme("startup")
        store.persistent.rw_finais = concluiu("startup", "saude")
        store.empresas_feitos = []
        assert "ainda não se conhecem" in empresas_situacao("developer_requirements")
        store.empresas_feitos = [{"dupla": ["developer_requirements", "co_mentora"], "quem": "aviso", "ja": "contar"}]
        for c in ("developer_requirements", "co_mentora"):
            assert "ainda não se conhecem" not in empresas_situacao(c), empresas_situacao(c)
        store.empresas_feitos = store.empresas_feitos + [{"dupla": ["developer_requirements", "st_techlead"], "quem": "aviso", "ja": "contar"}]
        nome, texto = empresas_recado()
        assert nome == empresas_nome("co_mentora") and "Aqui é" not in texto, texto
        limpo([texto] + [empresas_situacao(c) for c in EMPRESAS_GENTE])

    def teste_semana7(rota, valor):
        """O encontro da semana 7, sozinho, vale um ponto e aparece nos momentos."""
        store.persistent.rw_finais = None
        store.chosen_job, store.cg_vistas = rota, []
        store.im_feitas, store.joice_encontros, store.encontros_semana7 = {}, {}, {}
        antes = finais_pontos(rota)["vida"]
        assert finais_momentos("vida") == []
        store.encontros_semana7 = {rota: valor}
        assert finais_pontos(rota)["vida"] == antes + 1
        frases = finais_momentos("vida")
        assert len(frases) == 1 and frases[0].startswith("Semana 7: "), frases
        limpo(frases)

    def teste_filme_da_conclusao():
        """Rever mostra o que a partida concluída mostrou, não o que o aparelho já viu."""
        rw, vista = store.rw_finais, renpy.seen_image
        store.persistent.rw_finais = None
        try:
            # O aparelho inteiro já viu tudo, inclusive numa partida abandonada.
            store.renpy.seen_image = lambda *a, **k: True
            for rota in ("saude", "startup"):
                rw.partida(rota, "consistente", 9, 3, 8, True, 1, 2, 2, 1, 1)
                com_filme(rota, 2)
                store.finais_marca = FinaisMarca()
                finais_registrar("faixas")
            com_filme("corporativo")
            assert dict(curta_rever()) == {"saude": ["s1", "s4"], "startup": ["u1", "j8_chuva"]}, curta_rever()
        finally:
            store.renpy.seen_image = vista

    def foco_de(tela, wid):
        """O foco de um botão. Num textbutton, o id pode cair no texto de dentro."""
        w = renpy.get_widget(tela, wid)
        return next((f for f in renpy.display.focus.focus_list if w is not None and (f.widget is w or getattr(f.widget, "child", None) is w)), None)

    def caixa(tela, wid):
        """(x, y, largura, altura) de um botão inteiro à vista. Fora da tela, falha com o nome dele."""
        f = foco_de(tela, wid)
        assert f and f.x is not None, "%s não está à vista" % wid
        return (f.x, f.y, f.w, f.h)

    def leitura(tela, wid):
        """O que a leitura em voz diz do botão."""
        return foco_de(tela, wid).widget._tts_all(False)

    def ligado(tela, wid):
        return renpy.get_widget(tela, wid).is_selected()

    def cores(tela):
        """As cores lisas desenhadas numa tela."""
        achadas = []
        renpy.get_screen(tela).visit_all(lambda d: achadas.append(tuple(d.color)) if isinstance(d, renpy.display.imagelike.Solid) else None)
        return achadas

    def mural_cheio(rota):
        """Seis imagens possíveis na mão e cinco fotos na cortiça, com os curtas das outras rotas para rever."""
        com_filme(rota)
        store.cg_vistas = list(EPI_CGS_ROTA[rota]) + ["t1"]
        store.jc_foto, store.jc_feitos = {"rota": rota, "i": 0}, {"foto": 0}
        outras = [{"rota": r, "cg": FILMES[r][i], "curtiu": "joice"} for r in FILMES if r != rota for i in (0, 1)]
        mural(dict(outras[0], outras=outras[1:]))
        store.persistent.rw_finais = concluiu(*FILMES)
        store.curta_vista = True

    def teste_salvar():
        import os, tempfile
        com_filme("corporativo")
        pasta = tempfile.mkdtemp(dir=store.config.savedir)
        original = store.curta_pasta
        store.curta_pasta = lambda: pasta
        try:
            for cg in curta_cenas():
                assert pasta in curta_salvar(cg), cg
            nomes = sorted(os.listdir(pasta))
            assert [n.split(".")[0] for n in nomes] == ["corporativo-c1", "corporativo-c3", "corporativo-c4"], nomes
            assert all(os.path.getsize(os.path.join(pasta, n)) > 50000 for n in nomes)
            # Pasta impossível: a tela avisa, e o jogo segue.
            store.curta_pasta = lambda: os.path.join(pasta, nomes[0], "dentro")
            assert "Não deu" in curta_salvar("c1")
        finally:
            store.curta_pasta = original
            for n in os.listdir(pasta):
                os.unlink(os.path.join(pasta, n))
            os.rmdir(pasta)

    def teste_zerar(qual):
        """Três dados atravessam partidas. Zerar um não mexe nos outros dois, nem no álbum."""
        p = store.persistent
        partes = {parte: 3 for parte, _m, _n in FINAIS_PARTES}
        p.rw_finais = {"carreira": list(FINAIS_CARREIRA), "vida": list(FINAIS_VIDA),
            "rotas": dict((f, "saude") for f in list(FINAIS_CARREIRA) + list(FINAIS_VIDA)), "faixas": {"startup": "B", "saude": "A"},
            "melhores": {"saude": {"letra": "A", "total": sum(partes.values()), "pontos": partes}},
            "concluidas": {"startup": ["u1", "u5"], "saude": ["s4"]}}
        mural({"rota": "startup", "cg": "u1", "curtiu": "joice", "outras": [{"rota": "saude", "cg": "s4", "curtiu": "developer_security"},
            {"rota": "corporativo", "cg": "c1"}]})
        # Posições de verdade, como quem arrumou o celular.
        store.chosen_job, p.rw_apps_lugares = "startup", {}
        padrao = dict(rw_apps_lugares("startup", 5))
        app = next(a for a in padrao if padrao[a] != "guardados")
        assert rw_app_mover(app, "guardados", "startup", 5) and p.rw_apps_lugares
        maior = p.texto_maior
        antes = {n: __import__("copy").deepcopy(getattr(p, n)) for n in ("rw_finais", "rw_mural_foto", "rw_apps_lugares")}
        album, melhores, total = finais_album(), finais_melhores(), finais_album_total()
        assert empresas_pode() and [r for r, _c in curta_rever()] == ["saude", "startup"]
        if qual == "rw_apps_lugares":
            previa = rw_apps_repor()
            assert not p.rw_apps_lugares and dict(rw_apps_lugares("startup", 5)) == padrao
            # Dá para desfazer, e desfazer também não mexe no resto.
            rw_apps_repor(previa)
            assert rw_apps_lugares("startup", 5)[app] == "guardados"
            rw_apps_repor()
        elif qual == "rw_mural_foto":
            # Tirar uma conserva as outras, cada uma com o próprio coração.
            epi_tirar_lembranca(1)
            assert parede() == [("u1", "joice"), ("c1", None)], parede()
            epi_tirar_lembranca()
            epi_tirar_lembranca()
            assert p.rw_mural_foto is None
        else:
            p.rw_finais = dict(p.rw_finais, concluidas={})
        assert all(getattr(p, n) == v for n, v in antes.items() if n != qual)
        assert p.texto_maior == maior
        # O álbum, a melhor partida e as letras ficam, mesmo com as conclusões zeradas.
        assert (finais_album(), finais_melhores(), finais_album_total()) == (album, melhores, total)
        assert empresas_pode() == (qual != "rw_finais") and bool(curta_rever()) == (qual != "rw_finais")
        assert bool(epi_lembranca()) == (qual != "rw_mural_foto")

    def teste_quarto_frases(rota):
        fatos(rota)
        vistas = set()
        for semana in range(1, 9):
            store.agenda_semana_atual = semana
            for o in QUARTO_FIM_DO_DIA:
                vistas.add(quarto_frase(o))
        assert len(vistas) == 8, vistas
        limpo(vistas)

    def teste_vaga(rota):
        store.chosen_job = rota
        # Quem disse "Agora não" ao Rafa não tem vaga explorada: vale a ordem de sempre, sem frase.
        for visto in (None, "", "outra", rota):
            store.epi_vaga_explorada = visto
            v = epi_outra_vaga()
            assert v["rota"] == EPI_OUTRA_VAGA[rota] and not v["visto"], (visto, v)
        for visto in [r for r in ROUTES if r != rota]:
            store.epi_vaga_explorada = visto
            v = epi_outra_vaga()
            assert v["rota"] == visto and v["visto"] and v["pergunta"] == EPI_PERGUNTA_VAGA[visto]
        # O colega aparece como quem joga escolheu chamar.
        nome = store.NOME_NPC_ROOMMATE
        try:
            for escolhido in ("Rafa", "Rafael", "Fael"):
                store.NOME_NPC_ROOMMATE = escolhido
                assert "o %s " % escolhido in epi_outra_vaga()["visto"], escolhido
                limpo([epi_outra_vaga()["visto"]])
        finally:
            store.NOME_NPC_ROOMMATE = nome

    BASTAO = {"startup": ("tunel", "bia"), "saude": ("mil", "sem_cpf"), "corporativo": ("modelo", "manaus")}

    def bastao_rotas():
        """As rotas cujo bilhete já está nesta branch."""
        return [r for r, n in (("startup", "ST_BASTAO"), ("saude", "SA_BASTAO"), ("corporativo", "CO_BASTAO")) if hasattr(store, n)]

    def teste_bastao(rota):
        store.chosen_job = rota
        store.player_name = "Alex"
        store.rw_bastao_avisos = {}
        assert bastao_conta() is None and bastao_resumo() == []
        import itertools
        ids = list(getattr(store, {"startup": "ST_BASTAO", "saude": "SA_BASTAO", "corporativo": "CO_BASTAO"}[rota]))
        vistos = set()
        for a, b in itertools.permutations(ids, 2):
            store.rw_bastao_avisos = {rota: (a, b)}
            conta = bastao_conta()
            assert conta["novo"] not in conta["avisos"] and conta["efeito"] and conta["faltou"]
            limpo(bastao_mensagens() + bastao_resumo())
            vistos.add((conta["avisos"][0], conta["efeito"]))
        # O primeiro aviso decide o efeito: quatro avisos, quatro histórias.
        assert len(vistos) == len(ids)

    def melhor_anterior(rota):
        partes = {p: max(0, m - 3) for p, m, _n in FINAIS_PARTES}
        persistent.rw_finais = {"faixas": {rota: "B"}, "melhores": {rota: {"letra": "B", "total": sum(partes.values()), "pontos": partes}}}

    def com_joice(vida):
        store.chosen_job = "saude"
        store.namoro_estado = "namoro" if vida == "joice_namoro" else "amizade"
        # A roupa do encontro que já aconteceu não se repete no fim.
        store.encontros_feitos = [{"programa": "praca", "semana": 5, "fim": "calma", "look": "marrom"}]

    def teste_empresas_textos(rota):
        """Toda dupla explica as cinco linhas e comenta as três regras, sem nome solto nem lacuna."""
        store.chosen_job = rota
        for fora in EMPRESAS_GENTE:
            store.empresas_dupla = [c for c in EMPRESAS_GENTE if c != fora]
            for n in range(len(EMPRESAS_REGISTRO)):
                leitor = empresas_leitor(n)
                assert leitor in store.empresas_dupla and n in EMPRESAS_LEITURA[leitor], (fora, n, leitor)
            for c in store.empresas_dupla:
                assert set(EMPRESAS_CUSTO[c]) == {k for k, _t in EMPRESAS_QUEM}
            store.empresas_feitos = [{"dupla": list(store.empresas_dupla), "quem": "aviso", "ja": "contar"}]
            nome, texto = empresas_recado()
            assert nome == empresas_nome(fora)
            # Só quem é da rota desta partida escreve sem se apresentar.
            assert ("Aqui é" in texto) == (EMPRESAS_GENTE[fora]["rota"] != rota), texto
            limpo([nome, texto])
        assert ("Aqui é a Bia" in empresas_mensagens()[0]) == (rota != "startup")
        conhecidas = [c for c in EMPRESAS_GENTE if "Trabalhou com você" in empresas_situacao(c)]
        assert [EMPRESAS_GENTE[c]["rota"] for c in conhecidas] == [rota]

default rw_final_nota = None
default rw_final_cg = ()
default rw_final_vida = "joice_amizade"
default rw_final_esperada = None

label rw_teste_final_joice:
    call finais_fim_de_tarde(rw_final_vida) from _rw_teste_final_joice
    "Fim da tarde."
    return

label rw_teste_final_quarto:
    call epilogo_quarto from _rw_teste_final_quarto
    "Fim do quarto."
    return

label rw_teste_final_noite:
    call epilogo_quarto from _rw_teste_final_noite
    $ epi_vaga = epi_outra_vaga()
    jump epilogo_menu_final

label rw_teste_final_dia:
    $ set_time(21, 0)
    scene bg quarto_noite
    "Fim do dia no quarto."
    show joice mural_neutral
    "Alguém entrou."
    return

label rw_teste_final_bastao:
    scene bg quarto_noite
    show epi_escuro
    call bastao_dias_depois from _rw_teste_final_bastao
    "Fim do bilhete."
    return

label rw_teste_final_rafa:
    scene black
    call jogos_fim_rafa from _rw_teste_final_rafa
    "Fim da louça."
    return

# A regra do J04 direto, sem o resto do caso.
label rw_teste_final_regra:
    $ renpy.dynamic("emp_a", "emp_b", "emp_c", "emp_fala", "emp_relogio", "emp_voltar")
    $ emp_relogio, emp_voltar = (game_hour, game_minute, show_clock), False
    scene bg torre_cab_dia
    "Antes da regra."
    jump empresas_regra_escrever

label rw_teste_final_reencontro:
    $ empresas_feitos = [{"dupla": ["developer_requirements", "co_mentora"], "quem": "aviso", "ja": "contar"}]
    scene bg quarto_noite
    call empresas_caso from _rw_teste_final_reencontro
    "Fim do reencontro."
    return

label rw_teste_final_nota:
    "Antes da nota."
    $ retro_tocar("ranking")
    call screen resumo_rota(inicio="ranking")
    "Depois da nota."
    return

testsuite evo_final:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
            rw_final.guardar()
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        $ rw_final.devolver()

    testcase j11_momentos_so_do_que_aconteceu:
        parameter rota = ["saude", "startup", "corporativo"]
        $ rw_final.teste_momentos(rota)

    testcase j11_falha_da_entrega:
        parameter rota = ["saude", "startup", "corporativo"]
        $ rw_final.teste_entrega(rota)

    testcase j11_compara_com_a_melhor_da_rota:
        parameter rota = ["saude", "startup", "corporativo"]
        $ rw_final.teste_melhor(rota)

    # Mouse, teclado, salvar no meio, carregar e voltar a fala.
    testcase j11_tela:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter parado = [False, True]
        $ persistent.vida_movimento = not parado
        $ _preferences.transitions = 0 if parado else 2
        $ persistent.texto_maior = parado
        $ rw_finais.montar(rota, "cheio")
        $ rw_final.melhor_anterior(rota)
        $ renpy.pop_call()
        run Jump("rw_teste_final_nota")
        advance until screen "resumo_rota" timeout 30
        assert eval renpy.get_screen("resumo_rota").scope["area"] == "entrega"
        pause 3.4
        if eval rw_final.CAPTURA:
            screenshot rw_insp.cap("j11_%s_entrega" % rota, parado)
        click id "retro_area_decisoes"
        pause until eval renpy.get_screen("resumo_rota").scope["area"] == "decisoes"
        assert eval "Na sua melhor antes desta: 22 de 25" in renpy.get_widget("resumo_rota", "retro_area_antes").text[0]
        pause 0.3
        if eval rw_final.CAPTURA:
            screenshot rw_insp.cap("j11_%s_decisoes" % rota, parado)
        click id "retro_area_vida"
        pause until eval renpy.get_screen("resumo_rota").scope["area"] == "vida"
        pause 0.3
        if eval rw_final.CAPTURA:
            screenshot rw_insp.cap("j11_%s_vida" % rota, parado)
        keysym "K_UP"
        keysym "K_RETURN"
        pause until eval renpy.get_screen("resumo_rota").scope["area"] == "amizades"
        assert screen "resumo_rota"
        run FileSave("rw_final_j11", confirm=False)
        pause 0.3
        click id "retro_area_passos"
        pause until eval renpy.get_screen("resumo_rota").scope["area"] == "passos"
        if eval rw_final.CAPTURA:
            pause 0.3
            screenshot rw_insp.cap("j11_%s_passos" % rota, parado)
        run FileLoad("rw_final_j11", confirm=False)
        pause until screen "resumo_rota"
        assert eval finais_antes()["letra"] == "B" and finais_melhores()[rota]["total"] == finais_ranking()["total"]
        # Voltar a fala e chegar de novo não troca a melhor de antes pela de agora.
        run Rollback()
        pause until "Antes da nota."
        advance until screen "resumo_rota" timeout 30
        assert eval finais_antes()["letra"] == "B"
        click id "resumo_continuar"
        advance until "Depois da nota." timeout 30
        $ renpy.unlink_save("rw_final_j11")

    # O lugar da fala é o da ilustração: banco da praça, com o caderno dela.
    testcase joice_no_banco_da_praca:
        parameter vida = ["joice_namoro", "joice_amizade"]
        parameter resposta = ["Pedir o crachá que você devolveu", "Pedir o banco da praça", "Pedir companhia para o rosto de três olhos"]
        $ rw_final_vida = vida
        $ rw_final.com_joice(vida)
        $ renpy.pop_call()
        run Jump("rw_teste_final_joice")
        if eval vida == "joice_namoro":
            advance until screen "choice" timeout 30
            click "Contar tudo, sem resumir"
            pause until eval not renpy.get_screen("choice")
        advance until screen "choice" timeout 30
        assert eval cg_ativa == "encontro_praca_azul"
        if eval rw_final.CAPTURA and resposta.endswith("olhos"):
            pause 0.4
            screenshot rw_insp.cap("final_%s" % vida)
        click expression resposta
        advance until "Fim da tarde." timeout 30
        assert eval cg_ativa is None

    testcase joice_album_mostra_a_praca:
        assert eval finais_album_cg("joice_namoro").startswith("encontro_praca")

    testcase j04_textos:
        parameter rota = ["saude", "startup", "corporativo"]
        $ rw_final.teste_empresas_textos(rota)

    testcase j04_so_com_duas_rotas:
        parameter rotas = [(), ("startup",), ("startup", "nada")]
        $ persistent.rw_finais = rw_final.concluiu(*rotas)
        $ chosen_job = "startup"
        $ renpy.pop_call()
        run Jump("rw_teste_final_quarto")
        advance until screen "epilogo_quarto" timeout 30
        assert eval jogos_epilogo and not empresas_pode()
        assert eval renpy.get_widget("epilogo_quarto", "epi_bia") is None
        click id "epi_celular"
        pause until screen "epilogo_painel"
        assert eval renpy.get_widget("epilogo_painel", "epi_ajudar_bia") is None
        keysym "K_ESCAPE"
        pause until not screen "epilogo_painel"
        click id "epi_luz"
        advance until "Fim do quarto." timeout 30

    # O caso inteiro: chamar, ler, escrever a regra, mexer de novo, voltar ao quarto e repetir.
    testcase j04_caso_inteiro:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ persistent.vida_movimento = not maior
        $ persistent.rw_finais = rw_final.concluiu(*(("startup", "corporativo") if rota == "corporativo" else ("saude", "startup")))
        $ rw_finais.partida(rota, "consistente", 9, 3, 8, True, 2, 6, 3, 4, 4)
        $ rw_final_nota = (finais_ranking(rota), [get_friendship_point(c) for c in EMPRESAS_GENTE])
        $ renpy.pop_call()
        run Jump("rw_teste_final_quarto")
        advance until screen "epilogo_quarto" timeout 30
        pause 0.5
        if eval rw_final.CAPTURA:
            screenshot rw_insp.cap("j04_%s_1quarto" % rota, maior)
        click id "epi_bia"
        pause until screen "epilogo_painel"
        pause 0.3
        if eval rw_final.CAPTURA:
            screenshot rw_insp.cap("j04_%s_2mensagem" % rota, maior)
        click id "epi_ajudar_bia"
        pause until screen "empresas_chamar"
        # Desistir devolve ao quarto, com a mensagem no mesmo lugar.
        click id "empresas_voltar"
        pause until screen "epilogo_quarto"
        click id "epi_bia"
        pause until screen "epilogo_painel"
        click id "epi_ajudar_bia"
        pause until screen "empresas_chamar"
        click id "empresas_developer_requirements"
        click id ("empresas_st_techlead" if rota == "saude" else "empresas_co_mentora")
        pause until eval len(empresas_dupla) == 2
        pause 0.3
        if eval rw_final.CAPTURA:
            screenshot rw_insp.cap("j04_%s_3chamar" % rota, maior)
        click id "empresas_reunir"
        pause until eval not renpy.get_screen("empresas_chamar")
        advance until screen "empresas_registro" timeout 30
        click id "empresas_linha_0"
        pause until eval empresas_vistas == [0]
        # Salvar no meio e carregar conserva o que já foi lido.
        run FileSave("rw_final_j04", confirm=False)
        pause 0.3
        click id "empresas_linha_3"
        pause until eval empresas_vistas == [0, 3]
        run FileLoad("rw_final_j04", confirm=False)
        pause until screen "empresas_registro"
        assert eval empresas_vistas == [0]
        click id "empresas_combinar"
        assert screen "empresas_registro"
        click id "empresas_linha_2"
        pause until eval 2 in empresas_vistas
        pause 0.3
        if eval rw_final.CAPTURA:
            screenshot rw_insp.cap("j04_%s_4registro" % rota, maior)
        click id "empresas_combinar"
        pause until screen "empresas_regra"
        click id "empresas_quem_aviso"
        click id "empresas_ja_deixar"
        pause until eval empresas_ja == "deixar"
        click id "empresas_fechar"
        pause until eval not renpy.get_screen("empresas_regra")
        advance until screen "choice" timeout 30
        click "Dá para mexer mais na regra."
        pause until eval not renpy.get_screen("choice")
        advance until screen "empresas_regra" timeout 30
        assert eval (empresas_quem, empresas_ja) == ("aviso", "deixar")
        click id "empresas_quem_autorizacao"
        click id "empresas_ja_contar"
        pause until eval empresas_ja == "contar"
        pause 0.3
        if eval rw_final.CAPTURA:
            screenshot rw_insp.cap("j04_%s_5regra" % rota, maior)
        click id "empresas_fechar"
        pause until eval not renpy.get_screen("empresas_regra")
        advance until screen "choice" timeout 30
        if eval rw_final.CAPTURA:
            pause 0.4
            screenshot rw_insp.cap("j04_%s_6bia" % rota, maior)
        click "Vamos deixar assim."
        pause until eval not renpy.get_screen("choice")
        advance until screen "epilogo_quarto" timeout 30
        assert eval len(empresas_feitos) == 1 and (game_hour, game_minute) == (21, 30)
        assert eval renpy.get_widget("epilogo_quarto", "epi_bia") is None
        assert eval (finais_ranking(rota), [get_friendship_point(c) for c in EMPRESAS_GENTE]) == rw_final_nota
        click id "epi_celular"
        pause until screen "epilogo_painel"
        pause 0.3
        if eval rw_final.CAPTURA:
            screenshot rw_insp.cap("j04_%s_7recado" % rota, maior)
        click id "epi_ajudar_bia"
        pause until screen "empresas_chamar"
        assert eval empresas_dupla == [] and empresas_quem is None
        keysym "K_ESCAPE"
        pause until screen "epilogo_quarto"
        click id "epi_luz"
        advance until "Fim do quarto." timeout 30
        $ renpy.unlink_save("rw_final_j04")

    # A última noite: curta, coração, caneca e bilhete, vaga vista e papel da mesa.
    testsuite noite:
        testcase h05_respostas_sobre_a_imagem:
            parameter rota = ["saude", "startup", "corporativo"]
            $ rw_final.teste_respostas(rota)

        testcase h05_cortica:
            $ rw_final.teste_cortica()

        testcase h05_retirada_nao_volta:
            $ rw_final.teste_retiradas()

        testcase h05_troca_conserva_as_antigas:
            $ rw_final.teste_troca_conserva()

        testcase h05_mesma_foto_curtida_antes:
            $ rw_final.teste_mesma_foto_curtida()

        testcase h05_filme_da_partida_concluida:
            $ rw_final.teste_filme_da_conclusao()

        testcase h08_antes_do_fato:
            $ rw_final.teste_quarto_antes_do_fato()

        testcase h08_sete_passos:
            $ rw_final.teste_sete_passos()

        testcase j04_quem_ja_se_reuniu:
            $ rw_final.teste_reunidas()

        testcase j11_encontro_da_semana7:
            parameter caso = [("saude", "observar"), ("saude", "ela_faz"), ("saude", "remendo"), ("startup", "acao"), ("startup", "promessa"), ("startup", "lista"), ("corporativo", "perguntar"), ("corporativo", "limpar"), ("corporativo", "deixar")]
            $ rw_final.teste_semana7(*caso)

        # Na cena de verdade: sexta à noite, antes da torre, o quarto não conta a madrugada que ainda vem.
        testcase h08_sexta_antes_da_virada:
            $ rw_final.fatos("corporativo", feito=False)
            $ rw_final_esperada = [f for f in QUARTO_FRASES["corporativo"] if f[0] == 4][0]
            $ telas_etapa = "teste"
            $ renpy.pop_call()
            run Jump("co_18_implantacao_avaliacao")
            advance until "Sexta à noite" timeout 30
            pause 0.3
            click id "quarto_noite_caneca"
            pause until screen "quarto_lembra"
            assert eval renpy.get_widget("quarto_lembra", "quarto_lembra_frase").text[0] == rw_final_esperada[1]
            keysym "K_RETURN"
            pause until not screen "quarto_lembra"
            click id "quarto_noite_bilhete"
            pause until screen "quarto_lembra"
            assert eval renpy.get_widget("quarto_lembra", "quarto_lembra_frase").text[0] == rw_final_esperada[2]
            keysym "K_RETURN"
            pause until not screen "quarto_lembra"

        # Salvar na segunda imagem, com outra escolhida e com a mensagem pela metade: carregar volta ali.
        testcase h05_carregar_no_meio:
            $ rw_final.com_filme("startup")
            $ rw_final.mural({"rota": "saude", "cg": "s4", "curtiu": "joice"})
            $ persistent.vida_movimento = False
            $ renpy.pop_call()
            run Jump("rw_teste_final_noite")
            advance until screen "epilogo_quarto" timeout 30
            click id "epi_curta"
            pause until screen "curta_filme"
            click id "curta_proxima"
            pause 0.3
            assert eval epi_legenda("j8_chuva") in rw_final.leitura("curta_filme", "curta_proxima")
            run FileSave("rw_final_meio", confirm=False)
            pause 0.3
            click id "curta_proxima"
            pause 0.3
            assert eval epi_legenda("u5") in rw_final.leitura("curta_filme", "curta_proxima")
            run FileLoad("rw_final_meio", confirm=False)
            pause until screen "curta_filme"
            pause 0.3
            assert eval epi_legenda("j8_chuva") in rw_final.leitura("curta_filme", "curta_proxima")
            click id "curta_pular"
            pause until screen "curta_escolher"
            click id "curta_cg_j8_chuva"
            pause until eval rw_final.ligado("curta_escolher", "curta_cg_j8_chuva")
            run FileSave("rw_final_meio", confirm=False)
            pause 0.3
            click id "curta_cg_u5"
            pause until eval rw_final.ligado("curta_escolher", "curta_cg_u5")
            run FileLoad("rw_final_meio", confirm=False)
            pause until screen "curta_escolher"
            pause 0.3
            assert eval rw_final.ligado("curta_escolher", "curta_cg_j8_chuva")
            click id "curta_mandar"
            pause until screen "curta_mandar"
            click id "curta_manda_u5"
            click id "curta_frase"
            type "ate mais"
            click id "curta_para_joice"
            pause until eval rw_final.ligado("curta_mandar", "curta_para_joice")
            run FileSave("rw_final_meio", confirm=False)
            pause 0.3
            click id "curta_para_npc_roommate"
            pause until eval rw_final.ligado("curta_mandar", "curta_para_npc_roommate")
            click id "curta_enviar"
            pause until screen "curta_conversa"
            click id "curta_conversa_voltar"
            pause until screen "epilogo_quarto"
            assert eval rw_final.parede() == [("j8_chuva", None), ("u5", "npc_roommate"), ("s4", "joice")]
            run FileLoad("rw_final_meio", confirm=False)
            pause until screen "curta_mandar"
            pause 0.3
            assert eval rw_final.ligado("curta_mandar", "curta_para_joice") and rw_final.ligado("curta_mandar", "curta_manda_u5")
            assert eval not conversa_mensagens("npc_roommate")
            click id "curta_enviar"
            pause until screen "curta_conversa"
            assert eval [m["autor"] for m in conversa_mensagens("joice")] == ["user", "joice"] and conversa_mensagens("joice")[0]["texto"].endswith("ate mais")
            # Voltar a fala desfaz o envio; mandar de novo não repete a mensagem nem a foto.
            run Rollback()
            pause until screen "curta_mandar"
            assert eval not conversa_mensagens("joice") and curta_envio is None
            if eval not rw_final.ligado("curta_mandar", "curta_para_joice"):
                click id "curta_para_joice"
                pause until eval rw_final.ligado("curta_mandar", "curta_para_joice")
            if eval not rw_final.ligado("curta_mandar", "curta_manda_u5"):
                click id "curta_manda_u5"
                pause until eval rw_final.ligado("curta_mandar", "curta_manda_u5")
            click id "curta_enviar"
            pause until screen "curta_conversa"
            assert eval len(conversa_mensagens("joice")) == 2
            click id "curta_conversa_voltar"
            pause until screen "epilogo_quarto"
            # A foto do caminho desfeito não fica na cortiça, e o coração espera o quarto voltar.
            assert eval rw_final.parede() == [("j8_chuva", None), ("u5", "joice"), ("s4", "joice")]
            assert eval [epi_curtiu(f) for f in epi_lembrancas()] == [None, None, "joice"]
            click id "epi_luz"
            advance until screen "choice" timeout 30
            click "Ver os créditos"
            advance until screen "epilogo_quarto" timeout 40
            assert eval [epi_curtiu(f) for f in epi_lembrancas()] == [None, "joice", "joice"]
            $ renpy.unlink_save("rw_final_meio")

        # Metade da regra escolhida.
        testcase j04_carregar_a_regra:
            $ rw_final.com_filme("startup")
            $ empresas_dupla = ["developer_requirements", "st_techlead"]
            $ renpy.pop_call()
            run Jump("rw_teste_final_regra")
            advance until screen "empresas_regra" timeout 30
            click id "empresas_quem_aviso"
            pause until eval empresas_quem == "aviso"
            run FileSave("rw_final_regra", confirm=False)
            pause 0.3
            click id "empresas_quem_nunca"
            click id "empresas_ja_contar"
            pause until eval empresas_ja == "contar"
            run FileLoad("rw_final_regra", confirm=False)
            pause until screen "empresas_regra"
            pause 0.3
            assert eval (empresas_quem, empresas_ja) == ("aviso", None)
            run Rollback()
            pause until "Antes da regra."
            advance until screen "empresas_regra" timeout 30
            assert eval empresas_quem is None
            $ renpy.unlink_save("rw_final_regra")

        # O véu do celular não cobre a coluna de escolhas.
        testcase j04_regra_sem_veu:
            parameter maior = [False, True]
            $ persistent.texto_maior = maior
            $ rw_final.com_filme("startup")
            $ empresas_dupla = ["developer_requirements", "st_techlead"]
            $ renpy.pop_call()
            run Jump("rw_teste_final_regra")
            advance until screen "empresas_regra" timeout 30
            click id "empresas_quem_autorizacao"
            click id "empresas_ja_contar"
            pause until eval empresas_ja == "contar"
            assert eval (8, 11, 18, 184) not in rw_final.cores("empresas_regra")
            # O foco passa pelas seis opções e pela confirmação, todas à vista.
            python hide:
                for wid in ["empresas_quem_" + c for c, _t in EMPRESAS_QUEM] + ["empresas_ja_" + c for c, _t in EMPRESAS_JA] + ["empresas_fechar"]:
                    x, y, w, h = rw_final.caixa("empresas_regra", wid)
                    assert x >= 60 and x + w <= 1140 and y >= 40 and y + h <= 1040, (wid, x, y, w, h)
            if eval rw_final.CAPTURA:
                python hide:
                    renpy.set_focus("empresas_regra", "empresas_ja_apagar")
                pause 0.4
                screenshot rw_insp.cap("j04_regra_foco", maior)

        # Emily volta com outra dupla: fala de reencontro, sem se apresentar.
        testcase j04_reencontro:
            $ rw_final.com_filme("startup")
            $ persistent.rw_finais = rw_final.concluiu("startup", "saude")
            $ renpy.pop_call()
            run Jump("rw_teste_final_reencontro")
            advance until screen "empresas_chamar" timeout 30
            click id "empresas_developer_requirements"
            click id "empresas_st_techlead"
            pause until eval len(empresas_dupla) == 2
            click id "empresas_reunir"
            pause until eval not renpy.get_screen("empresas_chamar")
            advance until screen "say" timeout 30
            advance until eval renpy.get_screen("say") and renpy.get_screen("say").scope.get("who") == NOME_DEVELOPER_REQUIREMENTS timeout 30
            assert eval "Prazer" not in renpy.get_screen("say").scope["what"] and "Alex" in renpy.get_screen("say").scope["what"]
            advance until screen "empresas_registro" timeout 30

        # A prévia do mural: B sobre A gravada, salvar, mudar, carregar.
        testcase p09_previa_ao_carregar:
            $ rw_final.com_filme("startup")
            $ rw_final.mural({"rota": "startup", "cg": "u1"})
            $ renpy.pop_call()
            run Jump("rw_teste_final_quarto")
            advance until screen "epilogo_quarto" timeout 30
            click id "epi_mural"
            pause until screen "epilogo_painel"
            click id "epi_foto_u5"
            pause until eval epi_mural_cg == "u5"
            run FileSave("rw_final_previa", confirm=False)
            pause 0.3
            click id "epi_foto_j8_chuva"
            pause until eval epi_mural_cg == "j8_chuva"
            click id "epi_lembranca_guardar"
            pause 0.2
            assert eval rw_final.parede() == [("j8_chuva", None), ("u1", None)]
            run FileLoad("rw_final_previa", confirm=False)
            pause until screen "epilogo_quarto"
            pause 0.3
            assert eval epi_mural_cg == "u5"
            if not screen "epilogo_painel":
                click id "epi_mural"
            pause until screen "epilogo_painel"
            assert eval rw_final.ligado("epilogo_painel", "epi_foto_u5")
            click id "epi_lembranca_guardar"
            pause 0.2
            assert eval rw_final.parede() == [("u5", None), ("u1", None)]
            $ renpy.unlink_save("rw_final_previa")

        # O botão tira a foto escolhida no mural, e diz qual é.
        testcase p09_tirar_a_escolhida:
            $ rw_final.com_filme("startup")
            $ rw_final.mural({"rota": "startup", "cg": "u1", "outras": [{"rota": "startup", "cg": "u5"}, {"rota": "saude", "cg": "s4", "curtiu": "joice"}]})
            $ renpy.pop_call()
            run Jump("rw_teste_final_quarto")
            advance until screen "epilogo_quarto" timeout 30
            click id "epi_mural"
            pause until screen "epilogo_painel"
            click id "epi_foto_u5"
            pause until eval epi_mural_cg == "u5"
            assert eval epi_legenda("u5") in rw_final.leitura("epilogo_painel", "epi_lembranca_tirar")
            click id "epi_lembranca_tirar"
            pause 0.2
            assert eval rw_final.parede() == [("u1", None), ("s4", "joice")]
            assert eval epi_legenda("u1") in rw_final.leitura("epilogo_painel", "epi_lembranca_tirar")
            click id "epi_lembranca_tirar"
            pause 0.2
            assert eval rw_final.parede() == [("s4", "joice")]

        # Seis imagens, cinco fotos na cortiça e todos os botões: nada sai do painel.
        testcase p09_mural_cheio:
            parameter rota = ["saude", "startup", "corporativo"]
            parameter maior = [False, True]
            $ persistent.texto_maior = maior
            $ rw_final.mural_cheio(rota)
            $ renpy.pop_call()
            run Jump("rw_teste_final_quarto")
            advance until screen "epilogo_quarto" timeout 30
            click id "epi_mural"
            pause until screen "epilogo_painel"
            assert eval len(epi_fotos_vistas()) == 6 and len(epi_lembrancas()) == 4
            click id ("epi_foto_" + epi_fotos_vistas()[1])
            pause 0.4
            if eval rw_final.CAPTURA:
                screenshot rw_insp.cap("p09_mural_cheio_%s" % rota, maior)
            click id "epi_lembranca_guardar"
            pause 0.3
            assert eval len(epi_lembrancas()) == 5
            python hide:
                for wid in ("epi_moldura_abrir", "epi_lembranca_tirar", "epi_curta_rever", "epi_painel_fechar"):
                    x, y, w, h = rw_final.caixa("epilogo_painel", wid)
                    assert x >= 80 and x + w <= 1840 and y >= 50 and y + h <= 1030, (wid, x, y, w, h)
            if eval rw_final.CAPTURA:
                screenshot rw_insp.cap("p09_mural_cheio_guardada_%s" % rota, maior)
            click id "epi_painel_fechar"
            pause until not screen "epilogo_painel"

        # Duas conclusões, sem foto na parede: os dois filmes ainda podem ser vistos no mural.
        testcase h05_dois_filmes_sem_foto:
            $ rw_final.com_filme("startup", 2)
            $ rw_final.mural()
            $ persistent.rw_finais = {"faixas": {"startup": "B", "saude": "A"}, "concluidas": {"startup": ["u1", "j8_chuva"], "saude": ["s1", "s4"]}}
            $ curta_vista = True
            $ _preferences.transitions = 0
            $ renpy.pop_call()
            run Jump("rw_teste_final_quarto")
            advance until screen "epilogo_quarto" timeout 30
            click id "epi_mural"
            pause until screen "epilogo_painel"
            click id "epi_curta_rever_saude"
            pause until screen "curta_filme"
            keysym "K_RETURN"
            pause 0.2
            assert eval epi_legenda("s4") in rw_final.leitura("curta_filme", "curta_proxima")
            keysym "K_RETURN"
            pause until not screen "curta_filme"
            click id "epi_curta_rever"
            pause until screen "curta_filme"
            assert eval epi_legenda("u1") in rw_final.leitura("curta_filme", "curta_proxima")
            keysym "K_ESCAPE"
            pause until not screen "curta_filme"
            assert eval epi_lembrancas() == []

        testcase c09_zerar_um_de_cada_vez:
            parameter qual = ["rw_finais", "rw_mural_foto", "rw_apps_lugares"]
            $ rw_final.teste_zerar(qual)

        testcase h08_frases:
            parameter rota = ["saude", "startup", "corporativo"]
            $ rw_final.teste_quarto_frases(rota)

        testcase p15_vaga_explorada:
            parameter rota = ["saude", "startup", "corporativo"]
            $ rw_final.teste_vaga(rota)

        testcase j14_textos:
            python hide:
                assert "corporativo" in rw_final.bastao_rotas()
                for r in rw_final.bastao_rotas():
                    rw_final.teste_bastao(r)

        # Filme, escolha, envio com frase, conversa, foto sem coração; créditos; coração.
        testcase h05_do_filme_ao_coracao:
            parameter rota = ["saude", "startup", "corporativo"]
            parameter maior = [False, True]
            $ persistent.texto_maior = maior
            $ persistent.vida_movimento = not maior
            $ persistent.rw_mural_foto = None
            $ persistent.rw_finais = {"faixas": {rota: "B"}}
            $ rw_final.com_filme(rota)
            $ renpy.pop_call()
            run Jump("rw_teste_final_noite")
            advance until screen "epilogo_quarto" timeout 30
            pause 0.4
            if eval rw_final.CAPTURA:
                screenshot rw_insp.cap("h05_%s_1quarto" % rota, maior)
            # O filme anda sozinho só com as transições ligadas; as suítes as desligam.
            $ _preferences.transitions = 0 if maior else 2
            click id "epi_curta"
            pause until screen "curta_filme"
            pause 1.6
            if eval rw_final.CAPTURA:
                screenshot rw_insp.cap("h05_%s_2filme" % rota, maior)
            if eval maior:
                # Movimento desligado: a pessoa passa uma a uma, pelo teclado.
                assert eval renpy.get_widget("curta_filme", "curta_proxima") is not None
                keysym "K_RETURN"
                pause until eval curta_n == 1
                keysym "K_RETURN"
                pause until eval curta_n == 2
                keysym "K_RETURN"
            pause until screen "curta_escolher"
            $ _preferences.transitions = 0
            $ rw_final_cg = rw_final.FILMES[rota]
            click id ("curta_cg_" + rw_final_cg[1])
            pause until eval curta_cg == rw_final_cg[1]
            pause 0.3
            if eval rw_final.CAPTURA:
                screenshot rw_insp.cap("h05_%s_3escolhe" % rota, maior)
            click id "curta_mandar"
            pause until screen "curta_mandar"
            # Voltar guarda a escolha.
            click id "curta_mandar_voltar"
            pause until screen "curta_escolher"
            assert eval curta_cg == rw_final_cg[1] and rw_final.ligado("curta_escolher", "curta_cg_" + rw_final_cg[1])
            click id "curta_mandar"
            pause until screen "curta_mandar"
            click id ("curta_manda_" + rw_final_cg[0])
            click id "curta_frase"
            type "ate mais"
            click id "curta_para_joice"
            pause until eval curta_para == "joice"
            assert eval curta_frase == "ate mais"
            pause 0.3
            if eval rw_final.CAPTURA:
                screenshot rw_insp.cap("h05_%s_4manda" % rota, maior)
            click id "curta_enviar"
            pause until screen "curta_conversa"
            pause 0.4
            if eval rw_final.CAPTURA:
                screenshot rw_insp.cap("h05_%s_5conversa" % rota, maior)
            assert eval curta_envio == {"cg": rw_final_cg[0], "para": "joice"} and epi_mural_cg == rw_final_cg[1]
            run FileSave("rw_final_h05", confirm=False)
            pause 0.3
            click id "curta_conversa_voltar"
            pause until screen "epilogo_quarto"
            run FileLoad("rw_final_h05", confirm=False)
            pause until screen "curta_conversa"
            click id "curta_conversa_voltar"
            pause until screen "epilogo_quarto"
            # A foto está na parede, sem coração, e o convite do curta saiu.
            assert eval renpy.get_widget("epilogo_quarto", "epi_curta") is None
            assert eval not [f for f in epi_lembrancas() if epi_curtiu(f)] and len(epi_lembrancas()) == 2
            pause 0.3
            if eval rw_final.CAPTURA:
                screenshot rw_insp.cap("h05_%s_6parede" % rota, maior)
            click id "epi_luz"
            advance until screen "choice" timeout 30
            click "Ver os créditos"
            advance until screen "epilogo_quarto" timeout 40
            pause 0.4
            assert eval [epi_curtiu(f) for f in epi_lembrancas()] == [None, "joice"]
            if eval rw_final.CAPTURA:
                screenshot rw_insp.cap("h05_%s_7coracao" % rota, maior)
            click id "epi_foto_parede_1"
            pause until screen "curta_foto_grande"
            pause 0.3
            assert eval renpy.get_widget("curta_foto_grande", "curta_grande_quem") is not None
            if eval rw_final.CAPTURA:
                screenshot rw_insp.cap("h05_%s_8aberta" % rota, maior)
            click id "curta_ver_conversa"
            pause until screen "curta_conversa"
            click id "curta_conversa_voltar"
            pause until not screen "curta_conversa"
            assert screen "epilogo_quarto"
            keysym "K_ESCAPE"
            pause until not screen "curta_foto_grande"
            assert screen "epilogo_quarto"
            click id "epi_luz"
            advance until screen "choice" timeout 30
            $ renpy.unlink_save("rw_final_h05")

        # Só pôr na parede: nenhuma mensagem, nenhum coração, nem depois dos créditos.
        testcase h05_sem_envio_sem_coracao:
            $ persistent.rw_mural_foto = None
            $ rw_final.com_filme("startup", 2, False)
            $ renpy.pop_call()
            run Jump("rw_teste_final_noite")
            advance until screen "epilogo_quarto" timeout 30
            click id "epi_curta"
            pause until screen "curta_filme"
            click id "curta_pular"
            pause until screen "curta_escolher"
            assert eval renpy.get_widget("curta_escolher", "curta_mandar") is None
            # "Agora não" não guarda nada e deixa o convite no lugar.
            click id "curta_nao"
            pause until screen "epilogo_quarto"
            assert eval persistent.rw_mural_foto is None and epi_mural_cg is None
            click id "epi_curta"
            pause until screen "curta_filme"
            keysym "K_ESCAPE"
            pause until screen "curta_escolher"
            click id "curta_so_parede"
            pause until screen "epilogo_quarto"
            assert eval persistent.rw_mural_foto == {"rota": "startup", "cg": "u1"} and curta_envio is None
            click id "epi_luz"
            advance until screen "choice" timeout 30
            click "Ver os créditos"
            advance until screen "epilogo_quarto" timeout 40
            assert eval not [f for f in epi_lembrancas() if epi_curtiu(f)]

        testcase h05_salvar_no_computador:
            $ rw_final.teste_salvar()

        # Caneca e bilhete respondem, não mudam nada, e a manhã seguinte mostra as fotos com o coração.
        testcase h08_caneca_e_bilhete:
            parameter rota = ["saude", "startup", "corporativo"]
            parameter maior = [False, True]
            $ persistent.texto_maior = maior
            $ rw_final.com_filme(rota)
            $ agenda_semana_atual = 8
            $ renpy.pop_call()
            run Jump("rw_teste_final_quarto")
            advance until screen "epilogo_quarto" timeout 30
            click id "quarto_noite_caneca"
            pause until screen "quarto_lembra"
            assert eval renpy.get_widget("quarto_lembra", "quarto_lembra_frase").text[0] == quarto_frase("caneca")
            pause 0.3
            if eval rw_final.CAPTURA:
                screenshot rw_insp.cap("h08_%s_caneca" % rota, maior)
            keysym "K_RETURN"
            pause until not screen "quarto_lembra"
            assert screen "epilogo_quarto"
            click id "quarto_noite_bilhete"
            pause until screen "quarto_lembra"
            pause 0.3
            if eval rw_final.CAPTURA:
                screenshot rw_insp.cap("h08_%s_bilhete" % rota, maior)
            keysym "K_ESCAPE"
            pause until not screen "quarto_lembra"
            assert screen "epilogo_quarto"
            click id "epi_luz"
            advance until "Fim do quarto." timeout 30
            # No escuro os dois somem.
            assert eval not quarto_fim_do_dia_visivel()

        testcase h08_no_fim_do_dia_da_semana:
            $ rw_final.com_filme("startup")
            $ agenda_semana_atual = 2
            $ renpy.pop_call()
            run Jump("rw_teste_final_dia")
            advance until "Fim do dia no quarto."
            pause 0.3
            click id "quarto_noite_caneca"
            pause until screen "quarto_lembra"
            assert eval "conta errada" in renpy.get_widget("quarto_lembra", "quarto_lembra_frase").text[0]
            keysym "K_RETURN"
            pause until not screen "quarto_lembra"
            # A fala continua a mesma: o toque não avança a história.
            assert eval "Fim do dia no quarto." in renpy.get_screen("say").scope["what"]
            advance until "Alguém entrou."
            assert eval not quarto_fim_do_dia_visivel()

        testcase h05_na_manha_seguinte:
            parameter maior = [False, True]
            $ persistent.texto_maior = maior
            $ persistent.rw_finais = {"faixas": {"startup": "B", "saude": "A"}}
            $ persistent.rw_mural_foto = {"rota": "startup", "cg": "u1", "curtiu": "joice", "outras": [{"rota": "startup", "cg": "u5"}, {"rota": "saude", "cg": "s4", "curtiu": "developer_security"}]}
            run MainMenu(confirm=False)
            pause until screen "main_menu"
            run Start()
            advance until screen "choice"
            click "Ir direto ao currículo"
            advance until "Você liga o notebook"
            pause 0.4
            assert eval len(epi_lembrancas()) == 3 and epi_curtiu(epi_lembranca()) == "joice"
            if eval rw_final.CAPTURA:
                screenshot rw_insp.cap("h05_manha", maior)
            click id "epi_foto_parede_0"
            pause until screen "curta_foto_grande"
            assert eval renpy.get_widget("curta_foto_grande", "curta_ver_conversa") is None
            pause 0.3
            if eval rw_final.CAPTURA:
                screenshot rw_insp.cap("h05_manha_aberta", maior)
            click id "curta_grande_voltar"
            pause until not screen "curta_foto_grande"
            click id "quarto_foto_tirar"
            assert eval [f["cg"] for f in epi_lembrancas()] == ["u5", "s4"]

        # O bilhete, dias depois: conversa, resposta, papel com três avisos e o portal em seguida.
        testcase j14_dias_depois:
            parameter rota = ["saude", "startup", "corporativo"]
            parameter maior = [False, True]
            $ persistent.texto_maior = maior
            if eval rota in rw_final.bastao_rotas():
                $ rw_final.com_filme(rota)
                $ rw_bastao_avisos = {rota: rw_final.BASTAO[rota]}
                $ renpy.pop_call()
                run Jump("rw_teste_final_bastao")
                advance until screen "bastao_conversa" timeout 30
                pause 0.4
                if eval rw_final.CAPTURA:
                    screenshot rw_insp.cap("j14_%s_1conversa" % rota, maior)
                run FileSave("rw_final_j14", confirm=False)
                pause 0.3
                click id "bastao_resposta_1"
                pause until screen "curta_conversa"
                run FileLoad("rw_final_j14", confirm=False)
                pause until screen "bastao_conversa"
                click id "bastao_resposta_0"
                pause until screen "curta_conversa"
                assert eval [m["texto"] for m in conversa_mensagens(BASTAO_VOZ[rota]["quem"])][-1] == BASTAO_VOZ[rota]["respostas"][0]
                click id "curta_conversa_voltar"
                advance until "Agora são três." timeout 30
                pause 0.3
                if eval rw_final.CAPTURA:
                    screenshot rw_insp.cap("j14_%s_2papel" % rota, maior)
                advance until "Fim do bilhete." timeout 30
                assert not screen "bastao_papel"
                assert eval renpy.showing("epi_escuro")
                $ renpy.unlink_save("rw_final_j14")

        # Quem nunca baixou o jogo da louça nem soube do Léo não ouve falar dele.
        testcase rafa_faz_730:
            parameter caso = ["nada", "baixou", "leo"]
            parameter maior = [False, True]
            $ persistent.texto_maior = maior
            $ rw_final.com_filme("startup")
            $ louca_sabe_leo = caso == "leo"
            $ jogos_tem = {"louca"} if caso == "baixou" else set()
            $ renpy.pop_call()
            run Jump("rw_teste_final_rafa")
            if eval caso != "nada":
                advance until screen "choice" timeout 30
                pause 0.4
                if eval rw_final.CAPTURA:
                    screenshot rw_insp.cap("rafa730_%s" % caso, maior)
                run FileSave("rw_final_rafa", confirm=False)
                pause 0.3
                if eval caso == "leo":
                    click "Já contou para o Léo?"
                else:
                    click "Já contou para o seu primo?"
                advance until "Foi. E daí?" timeout 30
                run FileLoad("rw_final_rafa", confirm=False)
                pause until screen "choice"
                click "Faz de novo, que eu quero ver"
                advance until "a foto eu já tirei." timeout 30
                $ renpy.unlink_save("rw_final_rafa")
            advance until "Fim da louça." timeout 30
            assert eval not renpy.showing("npc_roommate")

        # O cartão do convite com o nome mais comprido que o colega pode ter.
        testcase p15_nome_no_cartao:
            parameter maior = [False, True]
            $ persistent.texto_maior = maior
            $ rw_final.com_filme("startup")
            $ epi_vaga_explorada = "saude"
            $ renpy._rw_nome_rafa = NOME_NPC_ROOMMATE
            $ store.NOME_NPC_ROOMMATE = "Rafael"
            run Show("epilogo_convite", vaga=epi_outra_vaga())
            pause 0.4
            assert eval renpy.get_widget("epilogo_convite", "epi_convite_visto").text[0] == "Você e o Rafael viram uma ficha de exemplo na página do ByeByeFumo."
            if eval rw_final.CAPTURA:
                screenshot rw_insp.cap("p15_rafael", maior)
            run Hide("epilogo_convite")
            $ store.NOME_NPC_ROOMMATE = renpy._rw_nome_rafa

        testcase j14_sem_bilhete_nada_aparece:
            $ rw_final.com_filme("corporativo")
            $ rw_bastao_avisos = {}
            $ renpy.pop_call()
            run Jump("rw_teste_final_bastao")
            advance until "Fim do bilhete." timeout 30
            assert eval not conversa_mensagens("co_dev")
