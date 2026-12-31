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
        """Partes de 12: a campanha inteira responde a todas as decisões nomeadas da rota."""
        ids = [d for d in FINAIS_DECISOES if d.startswith(FINAIS_PREFIXOS[rota])]
        sozinho, total = round(len(ids) * sozinho / 12.0), round(len(ids) * (sozinho + apoio) / 12.0)
        store.aprendizagem = {d: i < sozinho for i, d in enumerate(ids[:total])}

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
        for a in [a for a in conquistas_extra(rota) if "var" in a and a["id"] not in FINAIS_CONQUISTAS_FORA][:n]:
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

    def montar(rota, caso):
        """Partida pronta para o desfecho: "cheio" (S, a turma) ou "vazio" (quase nada feito)."""
        store.persistent.rw_finais = None
        store.chosen_job = rota
        store.cg_vistas = []
        if caso == "vazio":
            return
        partida(rota, "consistente", 9, 3, 8, True, 2, 6, 3, 4, 4)
        for i, a in enumerate(route_achievements(rota)[:5]):
            if "var" in a:
                setattr(store, a["var"], True)
            else:
                store.inventario.append(a["inv"])
        joice_apresentar()
        store.amizade_joice = 4.0
        # Sem isto, o chamado das tintas abre antes da despedida, que é o que se confere aqui.
        store.tintas_feita = True
        store.cg_vistas = {"saude": ["t1", "s1", "s4", "s6"], "startup": ["t1", "u1", "u2", "u6", "u5"],
            "corporativo": ["t1", "c1", "c2", "c4", "c3"]}[rota] + ["j7_casual_preto", "j8_chuva", "j10_praia"]

    CAPTURA = bool(__import__("os").environ.get("RW_FINAIS_CAPTURA"))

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

    def teste_decisao_a_mais_nunca_tira(rota):
        meta = len([d for d in FINAIS_DECISOES if d.startswith(FINAIS_PREFIXOS[rota])])
        pontos = lambda s, c: finais_pontos_decisoes(rota, s, c)
        for s in range(meta + 5):
            for c in range(meta + 5):
                assert pontos(s, c) <= min(pontos(s + 1, c), pontos(s, c + 1)) + 1e-9, (rota, s, c)
        assert pontos(0, 0) == 0 and abs(pontos(meta, 0) - 25) < 1e-9 and abs(pontos(0, meta) - 17.5) < 1e-9
        # O caso da revisão: oito acertos sem apoio e uma nona resposta com revisão.
        ids = [d for d in FINAIS_DECISOES if d.startswith(FINAIS_PREFIXOS[rota])]
        store.chosen_job = rota
        store.aprendizagem = {d: True for d in ids[:8]}
        antes = finais_ranking(rota)["pontos"]["decisoes"]
        store.aprendizagem[ids[8]] = False
        assert finais_ranking(rota)["pontos"]["decisoes"] > antes

    def teste_mesma_praia_conta_uma_vez():
        store.chosen_job = "saude"
        areia = [["praia_areia", "praia_curta", "praia_areia"], ["praia_areia", "praia_descanso", "praia_areia"]]
        store.im_feitas = {"saude": {3: {"acoes": areia[:1]}}}
        assert finais_passeios("saude") == 1
        store.im_feitas = {"saude": {3: {"acoes": areia}, 4: {"acoes": areia[1:]}}}
        assert finais_passeios("saude") == 1
        store.im_feitas["saude"][4]["acoes"].append(["orla", "visita_publica", "orla"])
        assert finais_passeios("saude") == 2

    def teste_gente_da_cidade_sem_ponto(rota):
        """69 pontos e o teto: conversa com a gente da cidade não muda a letra; passeio antigo muda, uma vez."""
        def total(n, *acoes):
            passeios(rota, n)
            store.im_feitas[rota][4] = {"acoes": [["x", "convivencia", a] for a in acoes]}
            r = finais_ranking(rota)
            return r["total"], r["letra"], r["pontos"]["vida"]
        partida(rota, "consistente", 6, 6, 1, True, 1, 2.5, 0, 0, 1)
        n = 69 - total(0)[0]
        assert 0 <= n < 10, n
        novos = list(GENTE_ENCONTROS) + ["rafa_cozinha"]
        assert total(n) == total(n, *novos) == (69, "B", float(n)), total(n, *novos)
        assert finais_carreira(rota) == "renovado"
        assert total(n, "rafa_praca", *novos) == total(n, "rafa_praca", "rafa_praca") == (70, "A", n + 1.0)
        assert finais_carreira(rota) == "convite"
        assert total(9, "rafa_praca")[2] == total(9, "rafa_praca", "nina_cafe")[2] == total(10, *novos)[2] == 10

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
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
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

    testcase decisao_a_mais_nunca_tira_ponto:
        parameter rota = ["saude", "startup", "corporativo"]
        $ rw_finais.teste_decisao_a_mais_nunca_tira(rota)

    testcase mesma_praia_conta_uma_vez:
        $ rw_finais.teste_mesma_praia_conta_uma_vez()

    testcase gente_da_cidade_sem_ponto:
        parameter rota = ["saude", "startup", "corporativo"]
        $ rw_finais.teste_gente_da_cidade_sem_ponto(rota)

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
            do_encontro = [c for c in CGS if CGS[c]["momento"] in ("encontro_joice", "encontro_sim", "encontro_ponto")]
            faltam = [c for c in CGS if c not in do_encontro and not c.startswith(("final_", "rw_")) and finais_foto_dados(c) is None]
            assert not faltam, faltam
            for programa, dados in ENCONTRO_PROGRAMAS.items():
                for look in ENCONTRO_LOOKS:
                    store.encontros_feitos = [{"programa": programa, "semana": 5, "fim": "namoro", "look": look}]
                    assert finais_foto_dados(encontro_cg(dados["cg"], look))[:2] == (5, finais_txt(dados["titulo"])), (programa, look)
                    assert finais_foto_dados(encontro_cg("encontro_sim", look))[0] == 5, look
                # Do beijo, só o quadro de olhos abertos vai para o álbum.
                assert finais_foto_dados("beijo_azul_abertos")[0] == 5 and finais_foto_dados("beijo_azul") is None
            store.encontros_feitos = []

    testcase album_guarda_finais_e_melhor_faixa:
        python hide:
            persistent.rw_finais = None
            store.chosen_job = "startup"
            assert finais_album_total() == (0, 8)
            for _vez in range(2):
                finais_registrar("carreira", finais_carreira())
                finais_registrar("vida", finais_vida())
                finais_registrar("faixas")
                assert finais_album() == {"carreira": ["correcao"], "vida": ["trabalho"],
                    "rotas": {"correcao": "startup", "trabalho": "startup"}, "faixas": {"startup": "D"}}
                assert finais_album_total() == (2, 8)
            rw_finais.partida("startup", "consistente", 9, 3, 8, True, 2, 4, 2, 3, 2)
            finais_registrar("faixas")
            assert finais_album()["faixas"] == {"startup": "S"} and finais_carreira() == "convite"
            store.projeto_entregas = {}
            finais_registrar("faixas")
            assert finais_album()["faixas"] == {"startup": "S"}
            for estranho in ("x", {"carreira": ["outro"], "faixas": {"nada": "S"}}, {"faixas": None}):
                persistent.rw_finais = estranho
                assert finais_album_total() == (0, 8) and finais_album()["faixas"] == {}

    # A arte do cartão é a da rota em que aquele final apareceu, não a da primeira letra guardada.
    testcase album_mostra_a_arte_da_rota_vista:
        python hide:
            persistent.rw_finais = None
            for rota, fid in (("saude", "correcao"), ("startup", "convite"), ("corporativo", "convite"), ("corporativo", "renovado")):
                store.chosen_job = rota
                finais_registrar("carreira", fid)
                finais_registrar("faixas")
            assert finais_album_cg("convite") == "final_equipe_startup", finais_album_cg("convite")
            assert finais_album_cg("renovado") == "final_equipe_corporativo"
            assert finais_album_cg("correcao") == "final_despedida"
            # Álbum gravado sem a rota: a tela não inventa uma comemoração.
            persistent.rw_finais = {"carreira": ["convite"], "faixas": {"saude": "A"}}
            assert finais_album_cg("convite") == "quarto"

label rw_teste_desfecho:
    call finais_desfecho from _rw_teste_desfecho
    "Fim do teste do desfecho."
    return

testsuite finais_telas:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
            renpy._rw_finais_prefs = (persistent.rw_finais, persistent.texto_maior, persistent.vida_movimento, _preferences.transitions)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            persistent.rw_finais, persistent.texto_maior, persistent.vida_movimento, _preferences.transitions = renpy._rw_finais_prefs
            del renpy._rw_finais_prefs

    # Cena, retrospectiva quadro a quadro (clique, teclado e voltar) e álbum.
    testcase desfecho_e_quadros:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter caso = ["cheio", "vazio"]
        parameter parado = [False, True]
        $ persistent.vida_movimento = not parado
        $ _preferences.transitions = 0 if parado else 2
        $ persistent.texto_maior = parado
        $ rw_finais.montar(rota, caso)
        $ renpy.pop_call()
        run Jump("rw_teste_desfecho")
        advance until screen "choice" timeout 30
        if eval rw_finais.CAPTURA:
            screenshot rw_insp.cap("fin_%s_%s_cena" % (rota, caso), parado)
        # Sair no meio da conversa não revela nada no álbum.
        assert eval finais_album() == {"carreira": [], "vida": [], "rotas": {}, "faixas": {}}
        if eval caso == "vazio":
            click "Agradecer e guardar o plano"
        else:
            click "Aceitar na hora"
        if eval caso == "cheio":
            # Num quadro lento, o menu que acabou de ser clicado ainda está na tela.
            pause until eval not renpy.get_screen("choice") timeout 30
            advance until screen "choice" timeout 30
            if eval rw_finais.CAPTURA:
                pause 0.6
                screenshot rw_insp.cap("fin_%s_%s_vida" % (rota, caso), parado)
            assert eval len(finais_album()["carreira"]) == 1 and finais_album()["vida"] == []
            click "Contar a melhor história das oito semanas"
        advance until screen "resumo_rota" timeout 30
        assert eval finais_album_total()[0] == 2 and finais_album()["faixas"] == {}
        if eval rw_finais.CAPTURA:
            pause 2.4
            screenshot rw_insp.cap("fin_%s_%s_1" % (rota, caso), parado)
        click id "retro_avancar"
        pause until eval renpy.get_screen("resumo_rota").scope["quadro"] == 1
        if eval rw_finais.CAPTURA:
            pause 3.0
            screenshot rw_insp.cap("fin_%s_%s_2" % (rota, caso), parado)
        keysym "K_SPACE"
        pause until eval renpy.get_screen("resumo_rota").scope["quadro"] == 2
        assert eval "de 8 registros" in renpy.get_widget("resumo_rota", "resumo_registros").text[0]
        keysym "K_BACKSPACE"
        pause until eval renpy.get_screen("resumo_rota").scope["quadro"] == 1
        keysym "K_RETURN"
        pause until eval renpy.get_screen("resumo_rota").scope["quadro"] == 2
        if eval rw_finais.CAPTURA:
            pause 2.2
            screenshot rw_insp.cap("fin_%s_%s_3" % (rota, caso), parado)
        click id "retro_avancar"
        pause until eval renpy.get_screen("resumo_rota").scope["quadro"] == 3
        if eval rw_finais.CAPTURA:
            pause 1.8
            screenshot rw_insp.cap("fin_%s_%s_4" % (rota, caso), parado)
        click id "retro_avancar"
        pause until eval renpy.get_screen("resumo_rota").scope["quadro"] == 4
        if eval rw_finais.CAPTURA:
            pause 1.8
            screenshot rw_insp.cap("fin_%s_%s_5" % (rota, caso), parado)
        click id "retro_avancar"
        pause until eval renpy.get_screen("resumo_rota").scope["quadro"] == 5
        assert eval renpy.get_widget("resumo_rota", "retro_letra").text[0] == finais_ranking()["letra"]
        assert eval finais_album()["faixas"] == {rota: finais_ranking()["letra"]}
        assert eval "não certifica domínio" in renpy.get_widget("resumo_rota", "retro_aviso").text[0]
        if eval rw_finais.CAPTURA:
            pause 4.2
            screenshot rw_insp.cap("fin_%s_%s_6" % (rota, caso), parado)
        click id "retro_album"
        pause until screen "finais_album"
        assert eval renpy.get_widget("finais_album", "album_total").text[0] == "2 de 8 finais vistos neste aparelho"
        if eval rw_finais.CAPTURA:
            pause 0.4
            screenshot rw_insp.cap("fin_%s_%s_album" % (rota, caso), parado)
        keysym "K_ESCAPE"
        pause until not screen "finais_album"
        assert screen "resumo_rota"
        click id "resumo_continuar"
        advance until "Fim do teste do desfecho." timeout 30

    testcase pular_salvar_e_voltar:
        $ rw_finais.montar("startup", "vazio")
        $ renpy.pop_call()
        run Jump("rw_teste_desfecho")
        advance until screen "choice" timeout 30
        click "Perguntar por onde começar"
        advance until screen "resumo_rota" timeout 30
        run FileSave("rw_finais", confirm=False)
        pause 0.3
        click id "retro_pular"
        pause until eval renpy.get_screen("resumo_rota").scope["quadro"] == 5
        run FileLoad("rw_finais", confirm=False)
        pause 0.5
        pause until screen "resumo_rota"
        assert eval finais_ranking()["letra"] == "D"
        advance until "Fim do teste do desfecho." timeout 30
        $ renpy.unlink_save("rw_finais")

    # Save de antes desta versão: sem as variáveis novas, a retrospectiva abre e não inventa nada.
    testcase save_sem_os_campos_novos:
        python hide:
            store.chosen_job = "saude"
            store.cg_vistas = []
            for nome in ("namoro_estado", "namoro_semana", "encontros_semana7"):
                if hasattr(store, nome):
                    delattr(store, nome)
            assert finais_vida() == "trabalho"
        run Show("resumo_rota", consulta=True)
        pause until screen "resumo_rota"
        click id "resumo_continuar"
        pause until not screen "resumo_rota"
        assert screen "say"

    testcase album_no_menu_so_depois_do_primeiro_final:
        $ persistent.rw_finais = None
        run MainMenu(confirm=False)
        pause until screen "main_menu"
        assert eval finais_album_total()[0] == 0
        $ persistent.rw_finais = {"carreira": ["convite"], "vida": ["turma"], "faixas": {"saude": "S"}}
        $ renpy.restart_interaction()
        pause 0.3
        click "Finais vistos"
        pause until screen "finais_album"
        click id "album_fechar"
        pause until not screen "finais_album"
