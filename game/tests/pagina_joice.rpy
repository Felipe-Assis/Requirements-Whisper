# "Uma página para os desenhos": o calendário, os sete encontros, os jogos e o ateliê.
default rw_pj = {}

label rw_pagina_joice:
    $ player_name, chosen_job = "Ana", rw_pj["rota"]
    $ im_semana_atual, im_local, im_bloco_atual = rw_pj["semana"], rw_pj["poi"], "principal"
    $ joice_conhecida, joice_entrada_semana, joice_convite_casa, joice_encontros = True, 1, True, {}
    python:
        for cid in AMIGOS_DATA:
            setattr(store, "contato_" + cid, True)
    $ set_time(rw_pj["hora"], 0)
    $ im_mostrar_local({"poi": im_local})
    $ rw_pj["antes"] = tuple(renpy.get_attributes("bg") or ())
    "Antes da cena."
    call favor_historia_pagina_joice(rw_pj["etapa"]) from _rw_pagina_joice
    $ rw_pj["ok"] = _return
    "Depois da cena."
    return

label rw_pagina_tela(tela):
    "Antes da tela."
    $ rw_pj["saiu"] = renpy.call_screen(tela)
    "Depois da tela."
    return

init python:
    RW_PJ_LUGAR = {"preparar": (3, "campus_sala"), "catalogo": (4, "favor_cafe_esquina"), "cor": (5, "favor_joice_mesa"), "bilhetes": (5, "campus_sala"),
                   "painel": (6, "campus_sala"), "robo": (7, "favor_joice_mesa"), "continuidade": (8, "favor_pontes_entrada")}
    RW_PJ_ORDEM = list(RW_PJ_LUGAR)

    def rw_pj_prepara(etapa, hora=15, rota="saude"):
        """Tudo o que vem antes desta etapa já aconteceu, uma por semana."""
        store.im_semana_atual = 3
        favor_iniciar("pagina_joice")
        for e in RW_PJ_ORDEM[:RW_PJ_ORDEM.index(etapa)]:
            store.im_semana_atual = RW_PJ_LUGAR[e][0]
            favor_retornar("pagina_joice", e)
        if etapa == "continuidade":
            favor_concluir("pagina_joice", "pagina_no_ar")
            favor_escolher("pagina_joice", "acesso", True)
        semana, poi = RW_PJ_LUGAR[etapa]
        store.im_semana_atual = semana
        store.rw_pj = {"rota": rota, "semana": semana, "poi": poi, "hora": hora, "etapa": etapa}

    def rw_pj_escopo(tela, nome="e"):
        s = renpy.get_screen(tela)
        return s.scope[nome] if s else None

    def rw_pj_arruma_folha():
        m = rw_pj_escopo("pagina_sombra", "m")
        pagina_mesa_poe(m, 0, 1300, 540)
        m["tom"] = 0
        for i, canto in enumerate(PAGINA_FOLHAS[m["i"]][1]):
            pagina_mesa_poe(m, i + 1, canto[0] + 20, canto[1] - 15)
        renpy.restart_interaction()

    def rw_pj_regra_certa():
        e = rw_pj_escopo("pagina_painel")
        painel_regra(e, next(i for i, o in enumerate(PAGINA_REGRAS[e["regra"]][2]) if o[1]))
        renpy.restart_interaction()

    def rw_pj_acao(tela, nome):
        """A ação de um botão pelo id, mesmo quando ele está mais abaixo na lista com rolagem."""
        botao = renpy.get_screen(tela).base_widgets.get(nome)
        assert botao is not None and renpy.is_sensitive(botao.action), nome
        return botao.action

    # Um Return acionado pela suíte não encerra a tela sozinho; este gancho encerra.
    rw_pj_saida = []

    def rw_pj_encerra():
        if rw_pj_saida:
            renpy.end_interaction(rw_pj_saida.pop())

    config.periodic_callbacks.append(rw_pj_encerra)

    def rw_pj_semana_certa():
        e = rw_pj_escopo("pagina_painel")
        for _n in range(80):
            if e["fim"]:
                break
            if e["aberto"]:
                ops = [(i, o) for i, o in painel_recado(e, e["aberto"])[5] if i not in e["riscos"]]
                painel_responde(e, next((i for i, o in ops if o[1]), ops[0][0]))
            else:
                for n in painel_parados(e):
                    while e["pedidos"][n]["estado"] != "enviado":
                        painel_move(e, n)
                painel_fecha(e)
        renpy.restart_interaction()

testsuite pagina_joice:
    setup:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        python hide:
            renpy._rw_pj_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.vida_movimento)
        $ _preferences.text_cps = 0
        $ _test.timeout = 25.0

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False, False)
        run Hide("quarto_ambiente")
        $ favores_dados, favores_aceitos, favores_itens = {}, {}, {}
        $ atelie_versoes, atelie_pecas = {}, []

    teardown:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.vida_movimento = renpy._rw_pj_prefs

    testcase calendario:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job, im_bloco_atual, joice_conhecida, joice_convite_casa = rota, "principal", True, True
        $ im_semana_atual = 2
        assert eval favor_etapa_bloqueio(favor_alvo("pagina_joice:preparar")) == "janela"
        $ im_semana_atual = 3
        assert eval favor_etapa_bloqueio(favor_alvo("pagina_joice:preparar")) is None
        $ favor_iniciar("pagina_joice")
        $ favor_retornar("pagina_joice", "preparar")
        assert eval favor_etapa_bloqueio(favor_alvo("pagina_joice:catalogo")) == "janela"
        $ im_semana_atual = 4
        assert eval favor_etapa_bloqueio(favor_alvo("pagina_joice:catalogo")) is None
        $ favor_retornar("pagina_joice", "catalogo")
        $ im_semana_atual = 5
        assert eval favor_etapa_bloqueio(favor_alvo("pagina_joice:cor")) is None
        assert eval favor_etapa_bloqueio(favor_alvo("pagina_joice:bilhetes")) == "ordem"
        $ favor_retornar("pagina_joice", "cor")
        # Os bilhetes cabem na mesma semana do ateliê; o painel espera a seguinte.
        assert eval favor_etapa_bloqueio(favor_alvo("pagina_joice:bilhetes")) is None
        $ favor_retornar("pagina_joice", "bilhetes")
        $ im_semana_atual = 6
        assert eval favor_etapa_bloqueio(favor_alvo("pagina_joice:painel")) is None
        $ favor_retornar("pagina_joice", "painel")
        $ im_semana_atual = 7
        assert eval favor_etapa_bloqueio(favor_alvo("pagina_joice:robo")) is None
        assert eval not favor_estado("pagina_joice")["concluido"]

    testcase save_antigo_abre_a_pagina_vazia:
        # Um save de antes deste favor não tem etapa nenhuma, e as conquistas começam fechadas.
        assert eval pagina_obras_visiveis() == [] and atelie_abertos() == ["moda_colete", "moda_jaqueta"]
        assert eval not any(achievement_unlocked(a) for a in PAGINA_CONQUISTAS)
        assert eval favor_item_imagem("pagina_peca") is None
        run Jump("rw_fh_folha")
        advance until screen "favor_folha"

    testcase cada_encontro_do_comeco_ao_fim:
        parameter etapa = ["preparar", "catalogo", "cor", "bilhetes", "painel", "robo", "continuidade"]
        parameter variante = [0, 1, 2]
        $ rw_pj_prepara(etapa, 15 if variante else 19, ("saude", "startup", "corporativo")[variante])
        $ rw_pj_avaliacao = (repr(aprendizagem), repr(registros))
        $ rw_fh_piloto.ligar(variante)
        run Jump("rw_pagina_joice")
        pause until eval (_last_say_what or "") == "Depois da cena." timeout 60
        $ rw_fh_piloto.desligar()
        assert eval rw_pj["ok"] is True and etapa in favor_estado("pagina_joice")["etapas"]
        assert eval (repr(aprendizagem), repr(registros)) == rw_pj_avaliacao
        assert eval tuple(renpy.get_attributes("bg") or ()) == rw_pj["antes"] and not cam_ativo
        assert eval not any(renpy.showing(t) for t in FAVORES_TAGS_CENA)
        assert eval pagina_joice_conq is (etapa == "continuidade")

    testcase recusar_sai_limpo:
        parameter resposta = ["Conferir a agenda e decidir depois", "Recusar este favor"]
        $ rw_pj = {"rota": "saude", "semana": 3, "poi": "campus_sala", "hora": 15, "etapa": "preparar"}
        run Jump("rw_pagina_joice")
        advance until screen "choice"
        click expression resposta
        advance until "Depois da cena."
        assert eval rw_pj["ok"] is False and not favor_aceito("pagina_joice")
        assert eval tuple(renpy.get_attributes("bg") or ()) == rw_pj["antes"] and not cam_ativo

    testcase deixar_com_joice_segue_a_historia:
        $ rw_pj_prepara("bilhetes")
        run Jump("rw_pagina_joice")
        advance until screen "pagina_bilhetes"
        keysym "K_ESCAPE"
        advance until screen "choice"
        click "Tentar de novo com ela"
        advance until screen "pagina_bilhetes"
        pause 0.5
        click id "pagina_deixar"
        advance until screen "choice"
        click "Deixar que ela termine"
        advance until screen "choice"
        click "Eu anoto tudo no celular"
        advance until "Depois da cena."
        assert eval rw_pj["ok"] is True and favor_historia_valor("pagina_joice", "bilhetes") == "ela" and not pagina_caneca_conq

    testcase sombra_pelo_teclado:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Call("rw_pagina_tela", "pagina_sombra")
        advance until screen "pagina_sombra"
        python hide:
            m = rw_pj_escopo("pagina_sombra", "m")
            renpy._rw_pj_lum = m["lum"]
        screenshot rw_insp.cap("pagina_sombra", maior)
        keysym "K_RIGHT"
        assert eval renpy.get_screen("pagina_sombra").scope["m"]["lum"][0] > renpy._rw_pj_lum[0]
        keysym "K_TAB"
        assert eval renpy.get_screen("pagina_sombra").scope["m"]["pega"] == 1
        $ rw_pj_arruma_folha()
        pause 0.2
        click id "pagina_foto"
        pause 0.2
        click id "pagina_proximo"
        pause 0.2
        $ rw_pj_arruma_folha()
        pause 0.2
        click id "pagina_foto"
        pause 0.2
        click id "pagina_proximo"
        pause 0.2
        $ rw_pj_arruma_folha()
        pause 0.2
        click id "pagina_foto"
        pause 0.2
        screenshot rw_insp.cap("pagina_sombra_fim", maior)
        click id "pagina_continuar"
        advance until "Depois da tela."
        assert eval rw_pj["saiu"] is True

    testcase olhos_erra_e_acerta:
        $ persistent.texto_maior = False
        run Call("rw_pagina_tela", "pagina_olhos")
        advance until screen "pagina_olhos"
        click id "pagina_frase_0"
        assert eval not rw_pj_escopo("pagina_olhos")["acertou"] and rw_pj_escopo("pagina_olhos")["riscadas"] == [0]
        screenshot rw_insp.cap("pagina_olhos")
        click id "pagina_frase_1"
        click id "pagina_proximo"
        click id "pagina_frase_2"
        click id "pagina_proximo"
        click id "pagina_frase_0"
        click id "pagina_proximo"
        click id "pagina_mural_cogumelos"
        assert eval not rw_pj_escopo("pagina_olhos")["acertou"]
        click id "pagina_mural_bruxa_lua"
        click id "pagina_proximo"
        click id "pagina_mural_moda_jaqueta"
        click id "pagina_proximo"
        click id "pagina_mural_girassol"
        assert eval pagina_olhos_acertos(rw_pj_escopo("pagina_olhos")) == (3, 3)
        click id "pagina_continuar"
        advance until "Depois da tela."
        assert eval rw_pj["saiu"] is True

    testcase bilhetes_ate_a_caneca:
        $ persistent.texto_maior = False
        run Call("rw_pagina_tela", "pagina_bilhetes")
        advance until screen "pagina_bilhetes"
        click id "pagina_bilhete_b3"
        click id "pagina_usar"
        assert eval not rw_pj_escopo("pagina_bilhetes")["atendido"]
        click id "pagina_bilhete_b1"
        click id "pagina_usar"
        click id "pagina_proximo"
        click id "pagina_bilhete_b2"
        click id "pagina_usar"
        click id "pagina_proximo"
        # Na terça, a pergunta do Tomás está embaixo da caneca.
        click id "pagina_opcao_0"
        click id "pagina_proximo"
        assert eval pagina_bilhete_tapado(rw_pj_escopo("pagina_bilhetes"), "b6")
        screenshot rw_insp.cap("pagina_bilhetes")
        click id "pagina_caneca"
        assert eval not pagina_bilhete_tapado(rw_pj_escopo("pagina_bilhetes"), "b6")
        click id "pagina_bilhete_b6"
        click id "pagina_usar"
        click id "pagina_proximo"
        click id "pagina_bilhete_b4"
        click id "pagina_usar"
        click id "pagina_proximo"
        click id "pagina_bilhete_b5"
        click id "pagina_usar"
        click id "pagina_proximo"
        click id "pagina_caneca"
        click id "pagina_bilhete_b6"
        click id "pagina_usar"
        click id "pagina_proximo"
        assert eval rw_pj_escopo("pagina_bilhetes")["fim"] and len(rw_pj_escopo("pagina_bilhetes")["perdas"]) == 3
        click id "pagina_continuar"
        advance until "Depois da tela."
        assert eval rw_pj["saiu"] is True

    testcase robo_regras_teste_e_volta:
        parameter vence = [True, False]
        run Call("rw_pagina_tela", "pagina_robo")
        advance until screen "pagina_robo"
        click id "robo_testar"
        assert eval robo_placar(rw_pj_escopo("pagina_robo")) == (2, 0)
        screenshot rw_insp.cap("pagina_robo_regras")
        python hide:
            for r in ROBO_REGRAS:
                robo_regra(rw_pj_escopo("pagina_robo"), r[0], 1)
            renpy.restart_interaction()
        pause 0.2
        # Mudar regra não vale como resultado: precisa testar de novo.
        assert eval robo_placar(rw_pj_escopo("pagina_robo")) == (0, 0)
        click id "robo_testar"
        assert eval rw_pj_escopo("pagina_robo")["fim"]
        click id "volta_comecar"
        click id "robo_testar"
        assert eval robo_placar(rw_pj_escopo("pagina_robo")) == (5, 0)
        click id "volta_ajuda"
        click id "volta_ajuda"
        click id "volta_ajuda"
        assert eval "Lê a conversa inteira" in rw_pj_escopo("pagina_robo")["ajuda"]
        screenshot rw_insp.cap("pagina_robo_volta")
        if eval vence:
            python hide:
                for r in ("junta", "recado", "partes", "canal", "tres", "senha"):
                    volta_marca(rw_pj_escopo("pagina_robo"), r)
                renpy.restart_interaction()
            pause 0.2
            # A sexta regra não entra.
            assert eval len(rw_pj_escopo("pagina_robo")["novas"]) == 5
            click id "robo_testar"
            click id "pagina_continuar"
        else:
            click id "pagina_deixar"
        advance until "Depois da tela."
        # Parar no desafio não desfaz a fase.
        assert eval rw_pj["saiu"] == ("volta" if vence else True)

    testcase painel_regras_e_primeiro_dia:
        $ persistent.texto_maior = False
        run Call("rw_pagina_tela", "pagina_painel")
        advance until screen "pagina_painel"
        $ rw_pj_regra_certa()
        pause 0.2
        click id "pagina_proximo"
        $ rw_pj_regra_certa()
        pause 0.2
        click id "pagina_proximo"
        $ rw_pj_regra_certa()
        pause 0.2
        click id "pagina_proximo"
        assert eval rw_pj_escopo("pagina_painel")["dia"] == 1
        screenshot rw_insp.cap("pagina_painel")
        $ rw_pj_semana_certa()
        pause 0.2
        assert eval rw_pj_escopo("pagina_painel")["fim"] and rw_pj_escopo("pagina_painel")["erros"] == 0
        click id "pagina_continuar"
        advance until "Depois da tela."
        assert eval rw_pj["saiu"] is True

    testcase painel_nao_desfaz_pagamento_verdadeiro:
        python hide:
            e = painel_novo()
            painel_pedido(e, 102, "tomas", "moda_jaqueta", "espera")
            painel_efeito(e, ("troca", 102))
            painel_efeito(e, ("despaga", 102))
            renpy._rw_pj_passos = [e["pedidos"][102]["prova"]]
            painel_efeito(e, ("troca", 102))
            painel_efeito(e, ("paga", 102))
            painel_efeito(e, ("despaga", 102))
            renpy._rw_pj_passos.append(e["pedidos"][102]["prova"])
            painel_pedido(e, 101, "nair", "cogumelos", "espera")
            painel_move(e, 101)
            painel_move(e, 101)
            painel_efeito(e, ("paga", 101))
            renpy._rw_pj_passos.append(e["pendentes"])
        assert eval renpy._rw_pj_passos == [False, True, []]

    testcase atelie_pinta_pelo_teclado:
        $ persistent.texto_maior = False
        $ rw_pj_prepara("bilhetes")
        run Call("rw_pagina_tela", "atelie_tela")
        advance until screen "atelie_tela"
        $ rw_pj_escopo("atelie_tela", "m")["ferramenta"] = "pincel"
        run rw_pj_acao("atelie_tela", "atelie_teclado")
        pause 0.2
        keysym "K_RETURN"
        keysym "K_RIGHT"
        keysym "K_RIGHT"
        keysym "K_RETURN"
        pause 0.2
        assert eval len(atelie_versoes["bruxa_lua"]["gestos"]) == 1
        assert eval rw_pj_escopo("atelie_tela", "m")["teclado"] is True
        keysym "K_TAB"
        assert eval rw_pj_escopo("atelie_tela", "m")["teclado"] is False
        keysym "K_ESCAPE"
        advance until "Depois da tela."

    # A predição monta a tela antes da hora: isso não pode criar uma pintura no save.
    testcase atelie_desenhar_a_tela_nao_grava:
        $ rw_pj_prepara("bilhetes")
        run Function(renpy.display.screen.predict_screen, "atelie_tela")
        assert eval atelie_versoes == {}

    testcase atelie_borracha_tira_a_cor_da_conta:
        python hide:
            v = atelie_nova("bruxa_lua")
            linha = [(x, 420) for x in range(150, 451, 10)]
            def passa(v, tipo, pontos, largura=26, **extra):
                v["gestos"].append(dict({"tipo": tipo, "camada": 0, "area": "", "largura": largura, "textura": "marcador", "pontos": pontos}, **extra))
            passa(v, "pincel", linha, cor="#c8202f")
            passa(v, "pincel", [(x, y + 200) for x, y in linha], cor="#1f55b0")
            assert atelie_usadas(v) == {"#c8202f", "#1f55b0"}
            # Metade apagada ainda se vê; outra camada não apaga esta.
            passa(v, "borracha", linha[:12], 60)
            passa(v, "borracha", linha, 60, camada=1)
            assert atelie_usadas(v) == {"#c8202f", "#1f55b0"}
            passa(v, "borracha", linha, 60)
            assert atelie_usadas(v) == {"#1f55b0"}
            # Pintar de novo por cima volta a contar, e desfazer também.
            passa(v, "pincel", linha, cor="#f4bd14")
            assert atelie_usadas(v) == {"#1f55b0", "#f4bd14"}
            del v["gestos"][-2:]
            assert atelie_usadas(v) == {"#c8202f", "#1f55b0"}
            # O balde apagado inteiro deixa de responder ao pedido do cliente.
            v = atelie_nova("bruxa_lua")
            v["gestos"].append({"tipo": "balde", "camada": 0, "area": "lua", "cor": "#f4bd14", "textura": "marcador"})
            assert atelie_cor_da_area(v, "lua") == "#f4bd14"
            passa(v, "borracha", [(x, y) for y in range(0, 866, 40) for x in range(0, 601, 60)], 90)
            assert atelie_cor_da_area(v, "lua") is None

    testcase atelie_pinta_desfaz_e_guarda:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_pj_prepara("bilhetes")
        run Call("rw_pagina_tela", "atelie_tela")
        advance until screen "atelie_tela"
        assert eval rw_pj_escopo("atelie_tela", "m")["obra"] == "bruxa_lua"
        python hide:
            m = rw_pj_escopo("atelie_tela", "m")
            renpy._rw_pj_partes = [p[0] for p in ATELIE_OBRAS["bruxa_lua"][2]][:2]
            for p in renpy._rw_pj_partes:
                m["parte"] = p
                atelie_enche(atelie_versoes["bruxa_lua"], m)
            renpy.restart_interaction()
        pause 0.3
        assert eval len(atelie_pintadas(atelie_versoes["bruxa_lua"])) == 2
        screenshot rw_insp.cap("atelie_tinta", maior)
        run rw_pj_acao("atelie_tela", "atelie_desfazer")
        assert eval len(atelie_pintadas(atelie_versoes["bruxa_lua"])) == 1
        run rw_pj_acao("atelie_tela", "atelie_refazer")
        run rw_pj_acao("atelie_tela", "atelie_aba_digital")
        run rw_pj_acao("atelie_tela", "atelie_aba_edicao")
        run rw_pj_acao("atelie_tela", "atelie_filtro_duotone")
        run rw_pj_acao("atelie_tela", "atelie_corte_quadrado")
        assert eval atelie_versoes["bruxa_lua"]["editar"]["corte"] == "quadrado"
        pause 0.3
        screenshot rw_insp.cap("atelie_edicao", maior)
        run rw_pj_acao("atelie_tela", "atelie_aba_tinta")
        run rw_pj_acao("atelie_tela", "atelie_fazer")
        assert eval len(atelie_pecas) == 1 and atelie_peca_imagem(atelie_pecas[0])
        # Pintar de novo não muda a peça guardada.
        run rw_pj_acao("atelie_tela", "atelie_desfazer")
        assert eval len(atelie_pecas[0]["versao"]["gestos"]) == 2
        keysym "K_ESCAPE"
        advance until "Depois da tela."
        assert eval rw_pj["saiu"] is True

    testcase peca_do_atelie_vai_para_a_mochila:
        $ persistent.texto_maior = False
        $ rw_pj_prepara("cor")
        run Jump("rw_pagina_joice")
        advance until screen "choice"
        click "Dizer que os desenhos"
        advance until screen "choice"
        click "Azul"
        advance until screen "atelie_tela"
        assert eval rw_pj_escopo("atelie_tela", "m")["cor"] == "#1f55b0"
        python hide:
            m = rw_pj_escopo("atelie_tela", "m")
            m["parte"] = ATELIE_OBRAS[m["obra"]][2][0][0]
            atelie_enche(atelie_versoes[m["obra"]], m)
            renpy.restart_interaction()
        pause 0.3
        run rw_pj_acao("atelie_tela", "atelie_fazer")
        run FileSave("rw_pj", confirm=False)
        keysym "K_ESCAPE"
        advance until screen "choice"
        click "Aceitar a lembrança"
        assert eval favor_item_imagem("pagina_peca") is not None
        assert eval favores_itens["pagina_peca"]["estado"] == "posse"
        # O save traz de volta a pintura e a peça.
        $ atelie_versoes, atelie_pecas = {}, []
        run FileLoad("rw_pj", confirm=False)
        pause until screen "atelie_tela"
        assert eval len(atelie_pecas) == 1 and len(atelie_versoes) == 1
        keysym "K_ESCAPE"
        advance until screen "choice"
        click "Agradecer e deixar"
        advance until "Depois da cena."
        assert eval "pagina_peca" not in favores_itens

    testcase salvar_carregar_e_desfazer:
        parameter caso = [
            ("preparar", 19, "Trouxe três folhas", "campus_sala_noite", ("joice",)),
            ("catalogo", 15, "Tá no ar! Mandei", "cafe_esquina_tarde", ("joice", "joice_movel")),
            ("cor", 19, "Sabe o que um conhecido", "joice_escrivaninha_noite", ("joice", "versoes_tela")),
            ("painel", 15, "Antes de tudo", "laboratorio_monitor", ("joice", "versoes_tela")),
            ("robo", 15, "Pensei num rob", "joice_escrivaninha_tarde", ("joice", "versoes_tela")),
            ("continuidade", 15, "São essas", "favor_pontes_entrada", ("joice", "favor_pessoa", "favor_animal")),
        ]
        $ rw_pj_etapa, rw_pj_hora, rw_pj_fala, rw_pj_bg, rw_pj_tags = caso
        $ rw_pj_prepara(rw_pj_etapa, rw_pj_hora)
        run Jump("rw_pagina_joice")
        advance until eval rw_pj_fala in (_last_say_what or "")
        assert eval plano_nome() == rw_pj_bg and all(renpy.showing(t) for t in rw_pj_tags)
        run FileSave("rw_pj", confirm=False)
        keysym "K_RETURN"
        pause 0.3
        run FileLoad("rw_pj", confirm=False)
        pause until eval rw_pj_fala in (_last_say_what or "")
        assert eval plano_nome() == rw_pj_bg and all(renpy.showing(t) for t in rw_pj_tags)
        run Rollback()
        pause until eval rw_pj_fala not in (_last_say_what or "")
        advance until eval rw_pj_fala in (_last_say_what or "")
        assert eval plano_nome() == rw_pj_bg and all(renpy.showing(t) for t in rw_pj_tags)

    testcase pagina_cresce_e_reabre_o_atelie:
        $ rw_pj_prepara("robo")
        $ atelie_pecas = [atelie_peca_nova(atelie_versao("moda_colete"), "postal", "#c65880", "clara", "teste")]
        run Call("pagina_joice_abrir")
        advance until screen "pagina_joice"
        assert eval [o[0] for o in pagina_obras_visiveis()][0] == "tulipas_processo"
        screenshot rw_insp.cap("pagina_joice")
        click id "pagina_obra_girassol"
        $ rw_pj_saida.append(rw_pj_acao("pagina_joice", "pagina_atelie").value)
        advance until screen "atelie_tela"
        assert eval "tulipas_processo" in atelie_abertos()
        keysym "K_ESCAPE"
        advance until screen "pagina_joice"
        keysym "K_ESCAPE"
        pause until not screen "pagina_joice"
