# Ranking e finais: cada faixa, cada final de carreira e cada final de vida, com o estado real
# que o jogo guarda. A bancada é ensaiada de verdade; só o que não depende dela é preenchido direto.
init 30 python in rw_finais:
    from store import *
    import store

    def entrega(rota, status):
        """Publica na bancada uma revisão com o status pedido."""
        if rota == "saude":
            store.sa_cadastro_aberta = True
            if status == "consistente":
                store.pistas_usadas.add("saude_p_cpf")
                sa_cadastro_selecionar("gravar")
                sa_cadastro_posicionar(2)
            if status != "pendente":
                for caso in SA_CADASTRO_CASOS:
                    sa_cadastro_ensaiar(caso)
        elif rota == "startup":
            st_gastos_iniciar()
            if status == "consistente":
                st_gastos_patch("confirmar")
            if status != "pendente":
                st_gastos_ensaiar()
        else:
            co_farol_iniciar()
            co_farol_escolher_patch("atomico" if status != "revisao" else "todos")
            if status != "pendente":
                for caso, _t in CO_FAROL_CASOS + CO_FAROL_PERFIS:
                    co_farol_ensaiar(caso)
        if status != "nao_avaliado":
            projeto_publicar(rota)
        return projeto_avaliar(rota)["status"]

    def decisoes(rota, sozinho, apoio):
        ids = [d for d in FINAIS_DECISOES if d.startswith({"saude": ("saude", "sa_"), "startup": "st_", "corporativo": "co_"}[rota])]
        store.aprendizagem = {d: i < sozinho for i, d in enumerate(ids[:sozinho + apoio])}

    def notebook(rota, n):
        store.registros = {r["id"] for r in route_records(rota)[:n]}

    def escrita(confirmada, cobertura):
        store.escritas = {"rw": {"status": "confirmado" if confirmada else "pendente"}}
        store.planejamentos = {"rw": {"selecionados": [], "cobertura": cobertura, "total": 2}}

    def equipe(rota, valor):
        for c in route_team(rota):
            setattr(store, "amizade_" + c, float(valor))
            add_contact(c)

    def favores(n):
        for f in list(FAVORES)[:n]:
            if f not in store.favores_aceitos:
                store.favores_aceitos[f] = 3
            r = store.favores_dados.setdefault(f, _registro())
            r["concluido"] = True

    def _registro():
        return {"escolhas": {}, "etapas": {}, "concluido": False, "resultado": None, "itens": [], "cobradas": [], "acesso_semana": None}

    def passeios(rota, n):
        store.im_feitas = {rota: {3: {"acoes": [["p%d" % i, "visita_publica", "lugar%d" % i] for i in range(n)]}}}

    def extras(rota, n):
        for a in [a for a in conquistas_extra(rota) if "var" in a and a["id"] != "namoro_joice_conq"][:n]:
            setattr(store, a["var"], True)

    def partida(rota, status, sozinho, apoio, reg, esc, cob, amizade, fav, pas, ext):
        store.chosen_job = rota
        assert entrega(rota, status) == status, (rota, status)
        decisoes(rota, sozinho, apoio)
        notebook(rota, reg)
        escrita(esc, cob)
        equipe(rota, amizade)
        favores(fav)
        passeios(rota, pas)
        extras(rota, ext)
        return finais_ranking(rota)

    def teste_cada_faixa_em_cada_rota(rota, caso):
        pedidos = {
            "D": ("nao_avaliado", 3, 9, 6, False, 0, 1, 0, 0, 0),
            "C": ("nao_avaliado", 6, 6, 8, True, 1, 3, 0, 2, 0),
            "B": ("pendente", 6, 6, 8, True, 1, 2.5, 0, 2, 1),
            "A": ("consistente", 6, 6, 8, True, 1, 2.5, 0, 2, 1),
            "S": ("consistente", 9, 3, 8, True, 2, 4, 2, 3, 2),
            "S+": ("consistente", 12, 0, 8, True, 2, 8, 3, 4, 5),
        }
        r = partida(rota, *pedidos[caso])
        assert r["letra"] == caso, (rota, caso, r)
        assert len(finais_sugestoes(rota)) == 3 and len(set(finais_sugestoes(rota))) == 3

    def teste_falha_critica_para_em_b(rota):
        r = partida(rota, "revisao", 12, 0, 8, True, 2, 10, 5, 5, 5)
        assert r["total"] >= 70 and r["letra"] == "B" and r["limitada"], r
        assert finais_carreira(rota) == "mentoria"
        assert "falha crítica" in finais_falha(rota)

    def teste_carreira_alcanca_os_quatro_finais(rota, caso):
        pedidos = {
            "convite": ("consistente", 9, 3, 8, True, 2, 4, 2, 3, 2),
            "renovado": ("consistente", 0, 4, 4, False, 1, 1, 0, 0, 0),
            "renovado_pendente": ("pendente", 6, 6, 8, True, 1, 2.5, 0, 2, 1),
            "mentoria": ("pendente", 2, 4, 5, False, 0, 1, 0, 0, 0),
            "correcao": ("revisao", 2, 4, 5, False, 0, 1, 0, 0, 0),
        }
        r = partida(rota, *pedidos[caso])
        assert finais_carreira(rota) == caso.replace("_pendente", ""), (caso, r)

    def teste_vida_alcanca_os_quatro_finais(rota):
        store.chosen_job = rota
        assert finais_vida(rota) == "trabalho"
        store.joice_conhecida = True
        store.amizade_joice = 2.5
        store.joice_encontros = {1: {}, 2: {}, 4: {}}
        assert finais_vida(rota) == "joice_amizade"
        equipe(rota, 6)
        favores(2)
        assert finais_vida(rota) == "turma"
        antes = finais_ranking(rota)
        for estado, esperado in (("amizade", "joice_amizade"), ("calma", "joice_amizade"), ("namoro", "joice_namoro")):
            store.namoro_estado = estado
            assert finais_vida(rota) == esperado, estado
            # O namoro muda o final de vida, nunca os pontos.
            assert finais_ranking(rota) == antes
        store.namoro_joice_conq = True
        assert finais_ranking(rota) == antes

testsuite finais:
    before testcase:
        python hide:
            renpy._rw_finais_antes = persistent.rw_finais
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            persistent.rw_finais = renpy._rw_finais_antes
            del renpy._rw_finais_antes

    testcase cada_faixa_em_cada_rota:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter caso = ["D", "C", "B", "A", "S", "S+"]
        $ rw_finais.teste_cada_faixa_em_cada_rota(rota, caso)

    testcase falha_critica_para_em_b:
        parameter rota = ["saude", "startup", "corporativo"]
        $ rw_finais.teste_falha_critica_para_em_b(rota)

    testcase s_mais_pede_entrega_consistente:
        assert eval finais_faixa(100, "consistente") == "S+"
        assert eval finais_faixa(100, "pendente") == "S"
        assert eval [finais_faixa(n, "consistente") for n in (0, 39, 40, 54, 55, 69, 70, 84, 85, 94, 95)] == ["D", "D", "C", "C", "B", "B", "A", "A", "S", "S", "S+"]

    testcase carreira_alcanca_os_quatro_finais:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter caso = ["convite", "renovado", "renovado_pendente", "mentoria", "correcao"]
        $ rw_finais.teste_carreira_alcanca_os_quatro_finais(rota, caso)

    testcase vida_alcanca_os_quatro_finais:
        parameter rota = ["saude", "startup", "corporativo"]
        $ rw_finais.teste_vida_alcanca_os_quatro_finais(rota)

    testcase texto_cita_so_o_que_aconteceu:
        python hide:
            store.chosen_job = "startup"
            assert finais_citacoes() == [finais_falha()], finais_citacoes()
            st_gastos_iniciar()
            st_gastos_ensaiar()
            st_gastos_patch("confirmar")
            st_gastos_ensaiar()
            projeto_publicar("startup")
            store.aprendizagem = {"st_d17_token": True, "st_d11_ausente": False}
            add_contact("st_techlead")
            store.amizade_st_techlead = 7.0
            store.amizade_st_mobile = 9.0
            rw_finais.favores(1)
            frases = finais_citacoes()
            junto = " ".join(frases)
            assert finais_decisao_nome("st_d17_token") in frases[0], frases
            assert __(NOME_ST_TECHLEAD) in junto and __(NOME_ST_MOBILE) not in junto, frases
            assert __(FAVORES[list(FAVORES)[0]]["titulo"]) in junto
            assert "O primeiro ensaio não passou" in frases[-1], frases
            assert not [f for f in frases + finais_sugestoes() if "[" in f or "{" in f], frases

    # Todo id de decisão do roteiro tem nome curto; sem isso o texto cairia no genérico.
    testcase toda_decisao_tem_nome:
        python hide:
            import re
            usados = set()
            for f in renpy.list_files():
                if f.endswith(".rpy") and not f.startswith(("tests/", "tl/")):
                    texto = renpy.open_file(f, encoding="utf-8").read()
                    usados |= set(re.findall(r'\b(?:decisao|st_decidir|co_acerto|co_erro)\("((?:saude|sa|st|co)_\w+)"', texto))
            usados -= {"st_entrevista_abertura", "st_dXX_nome"}
            assert usados and not usados - set(FINAIS_DECISOES), sorted(usados - set(FINAIS_DECISOES))
            for did in FINAIS_DECISOES:
                assert finais_decisao_nome(did) and "[" not in finais_decisao_nome(did), did

    testcase fotos_vividas_em_ordem:
        python hide:
            store.chosen_job = "corporativo"
            store.cg_vistas = []
            assert [f["cid"] for f in finais_fotos()] == ["quarto"]
            store.cg_vistas = ["c3", "t1", "c1", "j7_casual_preto", "c2", "c4", "j8_chuva", "j9_casa", "inexistente"]
            fotos = finais_fotos()
            assert [f["semana"] for f in fotos] == sorted(f["semana"] for f in fotos) and len(fotos) == 6
            assert "c1" in [f["cid"] for f in fotos] and "t1" not in [f["cid"] for f in fotos], fotos
            # Toda ilustração do jogo tem semana e legenda, para nenhuma lembrança ficar de fora.
            faltam = [c for c in CGS if not c.startswith("final_") and finais_foto_dados(c) is None]
            assert not faltam, faltam

    testcase album_guarda_finais_e_melhor_faixa:
        python hide:
            persistent.rw_finais = None
            store.chosen_job = "startup"
            assert finais_album_total() == (0, 8)
            finais_registrar()
            assert finais_album() == {"carreira": ["correcao"], "vida": ["trabalho"], "faixas": {"startup": "D"}}
            finais_registrar()
            assert finais_album_total() == (2, 8)
            rw_finais.partida("startup", "consistente", 9, 3, 8, True, 2, 4, 2, 3, 2)
            finais_registrar()
            assert finais_album()["faixas"] == {"startup": "S"} and "convite" in finais_album()["carreira"]
            store.projeto_entregas = {}
            finais_registrar()
            assert finais_album()["faixas"] == {"startup": "S"}
            for estranho in ("x", {"carreira": ["outro"], "faixas": {"nada": "S"}}, {"faixas": None}):
                persistent.rw_finais = estranho
                assert finais_album_total() == (0, 8) and finais_album()["faixas"] == {}
