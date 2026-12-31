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
default rw_final_vida = "joice_amizade"

label rw_teste_final_joice:
    call finais_fim_de_tarde(rw_final_vida) from _rw_teste_final_joice
    "Fim da tarde."
    return

label rw_teste_final_quarto:
    call epilogo_quarto from _rw_teste_final_quarto
    "Fim do quarto."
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
        parameter faixas = [{}, {"startup": "B"}, {"startup": "B", "nada": "A"}]
        $ persistent.rw_finais = {"faixas": faixas}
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
        $ persistent.rw_finais = {"faixas": {"saude": "A", "startup": "B"} if rota != "corporativo" else {"startup": "B", "corporativo": "C"}}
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
