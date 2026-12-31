# Frente 3C: placa do Kauã, recorde da TIA NEIDE, testes animados na história, regra de sábado,
# anexo de perfis e bilhete da mesa. O runner avalia `assert eval` duas vezes: toda ação roda antes.
label rw_evo_co(alvo):
    "Antes da cena."
    if alvo == "parede":
        $ cam25_corta()
        scene bg compasso_escritorio_telas_tarde
        call co_placa_parede
        "Só a parede."
    elif alvo == "neide":
        scene bg compasso_escritorio_noite_ocupado
        show co_qualidade neutral at corp_pos(640, 0.68)
        show co_legado neutral at corp_pos(1080, 0.56)
        call jogos_fim_tia_neide
    elif alvo == "comite":
        scene bg torre_reuniao_ilha
        call co_anexo_comite
    elif alvo == "montar":
        scene bg compasso_escritorio_quadro_manha
        call co_anexo_montar
    elif alvo == "volta":
        scene bg compasso_escritorio_noite_ocupado
        show co_dev neutral at corp_pos(760, 0.64)
        call co_janela_reversao
        call co_18_regra_sabado
    else:
        scene bg compasso_escritorio_noite_ocupado
        show co_dev neutral at corp_pos(760, 0.64)
        $ renpy.call(alvo, from_current=False)
    "Depois da cena."
    return

testsuite evo_corporativo:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 60
            renpy._rw_evo_co = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.vida_movimento)
            _preferences.text_cps = 0
            persistent.texto_maior = False
            persistent.vida_movimento = True
            _preferences.transitions = 2
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ player_name = "Ana"
        $ chosen_job = "corporativo"

    after testcase:
        $ rw_lt_calar()
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.vida_movimento = renpy._rw_evo_co

    # ---- P13 ----
    testcase placa_escolhida_fica_na_parede:
        parameter caso = [(0, "tombado", "co_dev"), (1, "semana", "co_legado"), (2, "jorge", "co_legado"), (3, "tombado", None)]
        $ antes = {c: get_friendship_point(c) for c in ("co_dev", "co_legado")}
        run Jump("co_08_casa_sem2")
        advance until screen "av_documento_tela"
        click id "av_documento_voltar"
        advance until screen "choice"
        assert eval len(renpy.get_screen("choice").scope["items"]) == 4
        screenshot rw_insp.cap("p13_escolha_%d" % caso[0])
        click id ("choice_opcao_%d" % caso[0])
        pause 0.2
        assert eval co_placa_kaua == caso[1]
        assert eval {c: get_friendship_point(c) - antes[c] for c in antes} == {c: int(c == caso[2]) for c in antes}
        run Call("rw_evo_co", "parede")
        advance until "já está na parede"
        screenshot rw_insp.cap("p13_perto_%d" % caso[0])
        advance until "Só a parede."
        screenshot rw_insp.cap("p13_parede_%d" % caso[0])

    testcase save_antigo_nao_tem_placa_nem_fala:
        $ co_placa_kaua = ""
        run Call("rw_evo_co", "parede")
        pause until "Antes da cena."
        advance
        pause until "Só a parede."
        assert eval not renpy.showing("quadro_kaua")

    # ---- H14 ----
    testcase tia_neide_mostra_os_dois_minutos:
        parameter caso = [((), "Pois é."), (("ingrid",), "Ah, você já sabia!"), (("jorge",), "vieram me dar parabéns")]
        $ sabia = caso[0]
        $ jogos_conversas = set(sabia)
        $ jogos_segredo = False
        run Call("rw_evo_co", "neide")
        advance until screen "choice"
        assert eval len(renpy.get_screen("choice").scope["items"]) == 2 + len(sabia)
        assert eval not jogos_segredo
        screenshot rw_insp.cap("h14_escolha_" + ("".join(sabia) or "nada"))
        # Quem já sabia responde com o que sabia; os outros, com a primeira.
        click id ("choice_opcao_%d" % (2 if sabia else 0))
        pause until eval caso[1] in (_last_say_what or "")
        advance until "São quatro da manhã!"
        screenshot rw_insp.cap("h14_fim_" + ("".join(sabia) or "nada"))
        advance until "Depois da cena."
        assert eval jogos_segredo

    # ---- C07 ----
    testcase reabrir_so_mostra_os_dois_lados:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ persistent.vida_movimento = not maior
        run Call("rw_teste_animado", "co_reabrir")
        advance until screen "teste_animado_tela"
        assert eval ta_estado["modo"] == "ver" and ta_palpites == {}
        # Quem abriu reabre; na central o botão é o de resolver, apagado. O 48213 só muda depois do envio.
        assert eval [renpy.get_widget("teste_animado_tela", "ta_acao_%d" % l).text[0] for l in (0, 1)] == ["Reabrir", "Resolver"]
        if eval maior:
            click id "ta_proximo"
            assert eval renpy.get_widget("teste_animado_tela", "ta_acao_0").text[0] == "Reabrir" and ta_estado_app(0)["motivo"] and not ta_estado_app(1).get("motivo")
            screenshot rw_insp.cap("c07_antes_de_enviar", maior)
            click id "ta_proximo"
        else:
            click id "ta_pular"
        assert eval [ta_estado_app(l)["resolvido"] for l in (0, 1)] == [False, False]
        assert eval renpy.get_widget("teste_animado_tela", "ta_acao_0") is None and "reaberto" in ta_estado_app(0)["historico"][-1]
        assert eval all(ta_estado_app(l)["motivo"] and ta_estado_app(l)["texto"] for l in (0, 1))
        screenshot rw_insp.cap("c07_reabrir", maior)
        click id "ta_seguir"
        pause until "Depois do teste animado."
        assert eval rw_ta_retorno is None

    # ---- J13 ----
    testcase arquivo_dois_de_tres:
        parameter par = [("codigo", "caderno"), ("codigo", "chamado"), ("caderno", "chamado")]
        parameter silencio = [False, True]
        $ co_amizades = [get_friendship_point(c) for c in route_team("corporativo")]
        $ co_pontos = co_score
        run Jump("rw_evo_co_arquivo")
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until screen "co_arquivo_fontes"
        assert eval renpy.get_widget("co_arquivo_fontes", "co_arquivo_jorge") is not None
        screenshot rw_insp.cap("j13_%s_%s_%d_0" % (par[0], par[1], silencio))
        click id ("co_fonte_" + par[0])
        assert eval co_arquivo_lidas == [par[0]]
        screenshot rw_insp.cap("j13_%s_%s_%d_1" % (par[0], par[1], silencio))
        click id ("co_fonte_" + par[1])
        assert eval co_arquivo_lidas == list(par)
        $ rw_terceira = co_arquivo_abrir("codigo") or co_arquivo_abrir("caderno") or co_arquivo_abrir("chamado")
        assert eval not rw_terceira and len(co_arquivo_lidas) == 2
        screenshot rw_insp.cap("j13_%s_%s_%d_2" % (par[0], par[1], silencio))
        click id "co_arquivo_jorge"
        advance until screen "choice"
        if eval silencio:
            click id "choice_opcao_0"
            if eval "chamado" in par:
                advance until "Foi um chamado que sumiu"
            else:
                advance until "Era backup?"
            screenshot rw_insp.cap("j13_%s_%s_%d_3" % (par[0], par[1], silencio))
            advance until screen "choice"
            assert eval len(renpy.get_screen("choice").scope["items"]) == 3
            click id "choice_opcao_0"
        else:
            click id "choice_opcao_1"
        advance until "Depois da cena."
        $ rw_doc = co_regra_documento()
        $ rw_fechada = {"codigo": "Código, 2014", "caderno": "Caderno do Jorge", "chamado": "Chamado antigo, 2014"}[[f for f in ("codigo", "caderno", "chamado") if f not in par][0]]
        assert eval co_regra_sabado == "rever" and rw_doc["linhas"][2][1] == rw_fechada
        assert eval ("sumiu numa volta" in rw_doc["linhas"][0][1]) == ("chamado" in par)
        assert eval co_pontos == co_score and co_amizades == [get_friendship_point(c) for c in route_team("corporativo")]

    testcase arquivo_por_teclado_com_texto_maior:
        parameter voz = [False, True]
        $ persistent.texto_maior = True
        $ persistent.vida_movimento = False
        $ co_arquivo_lidas = []
        if eval voz:
            $ rw_lt_ouvir()
        run Call("rw_evo_co_fontes")
        advance until screen "co_arquivo_fontes"
        # Com a voz ligada, a tela abre lendo o primeiro papel e as setas seguem a ordem dela. Sem voz, a primeira seta traz o foco.
        if eval voz:
            pause 0.3
            assert eval renpy._lt_lido[-1] == "Código, 2014. Abrir"
        else:
            keysym "K_RIGHT"
            pause 0.3
            keysym "K_LEFT"
            keysym "K_LEFT"
            pause 0.3
        # O papel aberto fica com o foco, e a voz diz o que está escrito. Enter de novo não muda nada.
        keysym "K_RETURN"
        pause 0.3
        assert eval co_arquivo_lidas == ["codigo"]
        assert eval not voz or renpy._lt_lido[-1].startswith("Código, 2014. -- Segura chamado novo")
        screenshot rw_insp.cap("j13_teclado_%d" % voz, True)
        keysym "K_RETURN"
        pause 0.3
        assert eval co_arquivo_lidas == ["codigo"]
        keysym "K_RIGHT"
        pause 0.3
        assert eval not voz or renpy._lt_lido[-1] == "Caderno do Jorge. Abrir"
        keysym "K_RETURN"
        pause 0.3
        assert eval co_arquivo_lidas == ["codigo", "caderno"]
        assert eval not voz or "segurar por causa do backup" in renpy._lt_lido[-1]
        screenshot rw_insp.cap("j13_duas_%d" % voz, True)
        keysym "K_DOWN"
        pause 0.3
        assert eval not voz or renpy._lt_lido[-1].startswith("Perguntar ao Jorge")
        keysym "K_RETURN"
        $ rw_lt_calar()
        advance until "Depois das fontes."

    testcase arquivo_salvar_carregar_e_voltar:
        run Jump("rw_evo_co_arquivo")
        advance until screen "choice"
        click id "choice_opcao_1"
        advance until screen "co_arquivo_fontes"
        click id "co_fonte_caderno"
        run FileSave("rw_evo_co", confirm=False)
        pause 0.3
        click id "co_fonte_chamado"
        click id "co_arquivo_jorge"
        advance until screen "choice"
        click id "choice_opcao_3"
        pause 0.2
        assert eval co_regra_sabado == "tirar"
        run Rollback()
        pause 0.5
        assert eval co_regra_sabado == "" and co_arquivo_lidas == ["caderno", "chamado"]
        run FileLoad("rw_evo_co", confirm=False)
        pause until screen "co_arquivo_fontes"
        assert eval co_arquivo_lidas == ["caderno"] and co_regra_sabado == ""
        run FileDelete("rw_evo_co", confirm=False)

    testcase sabado_mostra_o_que_a_regra_fazia:
        parameter caso = [
            ("rever", "marca", ["codigo", "chamado"], "nenhuma a menos", "Nem precisei acordar"),
            ("rever", "marca", ["codigo", "caderno"], "nenhuma a menos", "conferir em março"),
            ("manter", "marca", ["caderno", "chamado"], "nenhuma a menos", "Podia ter um bilhete"),
            ("tirar", "marca", ["caderno", "chamado"], "nenhuma a menos", "Tá inteiro."),
            ("tirar", "restauracao", ["codigo", "caderno"], "saem junto", "Agora eu entendi."),
            ("tirar", "pausa", ["caderno", "chamado"], "nenhum fechamento automático sumiu", "o pessoal do plantão continuou abrindo chamado")]
        $ co_regra_sabado, co_ensaio_reversao, co_arquivo_lidas = caso[:3]
        run Call("rw_evo_co", "volta")
        advance until eval caso[3] in (_last_say_what or "")
        advance until eval "Às 2h15, durante a janela" in (_last_say_what or "")
        if eval caso[0] == "tirar" and caso[1] != "marca":
            advance until "tabela que foi restaurada"
        advance until eval caso[4] in (_last_say_what or "")
        advance until screen "av_documento_tela"
        assert eval ("Em dúvida" in co_regra_documento()["linhas"][0][1]) == ("chamado" not in caso[2])
        screenshot rw_insp.cap("j13_resumo_%s_%s_%s" % (caso[0], caso[1], caso[2][1]))
        click id "av_documento_voltar"
        advance until "Depois da cena."

    # ---- J16 ----
    testcase anexo_no_comite:
        parameter caso = [(0, "consulta"), (1, "dois"), (2, "dois")]
        $ co_pontos = co_score
        run Call("rw_evo_co", "comite")
        advance until screen "choice"
        screenshot rw_insp.cap("j16_comite_%d" % caso[0])
        click id ("choice_opcao_%d" % caso[0])
        advance until "Depois da cena."
        assert eval co_anexo_pedido == caso[1] and co_score == co_pontos

    testcase anexo_guia_ate_passar:
        $ co_anexo_pedido = "consulta"
        $ co_farol_escolher_patch("tela")
        run Call("rw_evo_co", "montar")
        advance until screen "av_documento_tela"
        click id "av_documento_voltar"
        advance until screen "choice"
        # Sem ensaio nesta versão.
        assert eval co_anexo_situacao(co_anexo_copiar()) == "falta"
        click id "choice_opcao_0"
        advance until screen "av_documento_tela"
        # A regra só na tela deixa passar pelo endereço direto.
        assert eval co_anexo_situacao(co_anexo_copiar()) == "falhou"
        screenshot rw_insp.cap("j16_falhou")
        click id "av_documento_voltar"
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until screen "av_documento_tela"
        assert eval co_farol_patch == "atomico" and co_anexo_situacao(co_anexo_copiar()) == "ok"
        click id "av_documento_voltar"
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until screen "av_documento_tela"
        assert eval co_anexo_pedido == "dois" and co_anexo_situacao(co_anexo_copiar()) == "falta"
        click id "av_documento_voltar"
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until screen "av_documento_tela"
        assert eval co_anexo_situacao(co_anexo_copiar()) == "ok"
        screenshot rw_insp.cap("j16_ok")
        click id "av_documento_voltar"
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until "Depois da cena."
        assert eval co_anexo["casos"]["atendente_setor"]["antes"] == co_anexo["casos"]["atendente_setor"]["depois"]

    testcase falha_conhecida_vem_antes_do_que_falta:
        $ co_anexo_pedido = "consulta"
        $ co_farol_escolher_patch("tela")
        run Call("rw_evo_co", "montar")
        advance until screen "av_documento_tela"
        click id "av_documento_voltar"
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until screen "av_documento_tela"
        click id "av_documento_voltar"
        advance until screen "choice"
        # Já falhou; agora entra o segundo caso, que ainda não rodou.
        click id "choice_opcao_1"
        advance until screen "av_documento_tela"
        assert eval co_anexo_copiar()["casos"]["atendente_setor"] is None and co_anexo_situacao(co_anexo_copiar()) == "falhou"
        screenshot rw_insp.cap("j16_falhou_e_falta")
        click id "av_documento_voltar"
        advance until screen "choice"
        assert eval [i.caption for i in renpy.get_screen("choice").scope["items"]] == ["Levar a regra para o servidor e rodar de novo.", "Rodar os ensaios que faltam.", "Fechar o anexo assim."]
        click id "choice_opcao_2"
        advance until "Vou incluir a falha no anexo"
        advance until "O outro ensaio não rodou"
        advance until "Depois da cena."
        assert eval co_anexo["casos"]["solicitante_alheio"]["resultado"] == "falhou"

    # A regra ficou só na tela. O caminho vai até o Compasso ligado, com o anexo e a bancada como estavam.
    testcase nada_liga_com_alteracao_sem_resposta:
        parameter caso = [("conhecida", "investigar_agora", ""), ("rodar", "base_primeiro", "pausa"), ("seguir", "base_primeiro", "")]
        python:
            store.co_negociacao_opcao, store.co_ensaio_reversao, store.co_regra_sabado = caso[1], caso[2], ""
            store.co_anexo_pedido = "dois"
            co_farol_escolher_patch("atomico")
            co_anexo_ensaiar()
            store.co_anexo = co_anexo_copiar()
            co_farol_escolher_patch("tela")
            if caso[0] == "conhecida":
                co_anexo_ensaiar()
                store.co_anexo = co_anexo_copiar()
            store.rw_antes = copy.deepcopy((co_farol_patch, co_farol_revisao, co_farol_testes, co_farol_evidencias, co_farol_registros, projeto_avaliar("corporativo"), co_score))
            store.rw_anexo = copy.deepcopy(store.co_anexo)
        assert eval len(co_anexo["casos"]) == 2 and co_anexo_situacao(co_anexo) == ("falhou" if caso[0] == "conhecida" else "antigo")
        run Jump("rw_evo_co_janela")
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until screen "av_documento_tela"
        assert eval renpy.get_screen("av_documento_tela").scope["documento"] == co_anexo_documento(rw_anexo)
        click id "av_documento_voltar"
        if eval caso[0] == "rodar":
            advance until screen "choice"
            click id "choice_opcao_0"
            advance until screen "av_documento_tela"
            assert eval co_anexo_situacao(co_anexo) == "falhou"
            # Daqui em diante, a falha que acabou de aparecer também não pode sumir.
            $ rw_anexo = copy.deepcopy(co_anexo)
            click id "av_documento_voltar"
        elif eval caso[0] == "seguir":
            advance until screen "choice"
            click id "choice_opcao_1"
            advance until "primeiro teste do passo cinco"
            advance until screen "choice"
            click id "choice_opcao_2"
            advance until "O chamado muda para Em atendimento"
            screenshot rw_insp.cap("j16_passo_cinco")
        if eval caso[0] != "seguir":
            pause until eval "reabriu o 48214" in (_last_say_what or "")
        assert eval "implantacao_compasso" not in rw_apps_eventos
        advance until "A do servidor tá testada"
        screenshot rw_insp.cap("j16_correcao_" + caso[0])
        advance until screen "av_documento_tela"
        assert eval all(l[1].startswith("Recusado.") for l in renpy.get_screen("av_documento_tela").scope["documento"]["linhas"])
        assert eval len(renpy.get_screen("av_documento_tela").scope["documento"]["linhas"]) == 2
        screenshot rw_insp.cap("j16_recusa_" + caso[0])
        click id "av_documento_voltar"
        if eval caso[0] != "seguir":
            advance until screen "choice"
            click id "choice_opcao_0"
        advance until "Tudo passa."
        assert eval co_anexo_corrigido and (game_hour, game_minute) <= (3, 52)
        advance until eval "às 3h52" in (_last_say_what or "")
        assert eval ("piloto da equipe" in _last_say_what) == (caso[1] == "investigar_agora")
        if eval caso[2] == "pausa":
            advance until "Passo sete, feito"
        advance until "o registro fechou às 4h15"
        assert eval rw_apps_eventos["implantacao_compasso"] == 8
        assert eval rw_antes == (co_farol_patch, co_farol_revisao, co_farol_testes, co_farol_evidencias, co_farol_registros, projeto_avaliar("corporativo"), co_score)
        assert eval co_anexo == rw_anexo

    testcase anexo_perde_validade_e_continua_legivel:
        $ co_anexo_pedido = "dois"
        $ co_farol_escolher_patch("atomico")
        $ co_anexo_ensaiar()
        $ co_anexo = co_anexo_copiar()
        $ rw_antes = co_anexo_documento(co_anexo)
        assert eval co_anexo_situacao(co_anexo) == "ok"
        $ co_farol_escolher_patch("todos")
        $ rw_depois = co_anexo_documento(co_anexo)
        assert eval co_anexo_situacao(co_anexo) == "antigo" and "anexo de perfis" in co_farol_feedback
        assert eval rw_depois["linhas"] == rw_antes["linhas"] and rw_depois["corpo"] == rw_antes["corpo"] and "só como registro" in rw_depois["estado"]
        run Call("rw_evo_co", "co_anexo_sabado")
        advance until screen "av_documento_tela"
        screenshot rw_insp.cap("j16_antigo")
        run FileSave("rw_evo_co", confirm=False)
        pause 0.3
        click id "av_documento_voltar"
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until screen "av_documento_tela"
        assert eval co_anexo_situacao(co_anexo) == "ok"
        click id "av_documento_voltar"
        advance until "Por causa dos perfis"
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until "Depois da cena."
        assert eval co_anexo_parada == "alterar" and not co_anexo_corrigido
        run FileLoad("rw_evo_co", confirm=False)
        pause until screen "av_documento_tela"
        assert eval co_anexo_situacao(co_anexo) == "antigo" and co_anexo_parada == ""
        run FileDelete("rw_evo_co", confirm=False)

    testcase quem_nao_passou_nao_ouve_falar:
        parameter alvo = ["montar", "co_anexo_sabado", "co_18_regra_sabado"]
        $ co_anexo_pedido, co_anexo, co_regra_sabado = "", {}, ""
        run Call("rw_evo_co", alvo)
        pause until "Antes da cena."
        advance
        pause until "Depois da cena."

    # ---- J14 ----
    testcase bilhete_guarda_dois_na_ordem:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ co_placa_kaua = "semana"
        run Call("rw_evo_co", "co_18_sua_mesa")
        advance until "Dois, que papel comprido"
        screenshot rw_insp.cap("j14_mesa", maior)
        advance until screen "co_bastao_bilhete"
        click id "co_bastao_espacos"
        click id "co_bastao_modelo"
        assert eval co_bastao_rascunho == ["espacos", "modelo"]
        click id "co_bastao_espacos"
        click id "co_bastao_manaus"
        assert eval co_bastao_rascunho == ["modelo", "manaus"]
        screenshot rw_insp.cap("j14_bilhete", maior)
        click id "co_bastao_colar"
        advance until "ficasse bom."
        assert eval rw_bastao_ler() == ("modelo", "manaus") and co_bastao_faltou() == "espacos"
        assert eval co_bastao_frase() == "Na sua mesa ficou um bilhete sobre os chamados de senha e a hora de Manaus."
        screenshot rw_insp.cap("j14_placa", maior)
        advance until "Depois da cena."

    testcase bilhete_salva_volta_e_nao_se_repete:
        $ co_placa_kaua = ""
        run Call("rw_evo_co", "co_18_sua_mesa")
        advance until screen "co_bastao_bilhete"
        # Salva com um aviso já escrito.
        click id "co_bastao_arquivo"
        run FileSave("rw_evo_co", confirm=False)
        pause 0.3
        click id "co_bastao_manaus"
        click id "co_bastao_colar"
        pause until "Você cola o papel"
        assert eval rw_bastao_ler() == ("arquivo", "manaus")
        run Rollback()
        pause until screen "co_bastao_bilhete"
        assert eval not rw_bastao_ler()
        run FileLoad("rw_evo_co", confirm=False)
        pause until screen "co_bastao_bilhete"
        assert eval not rw_bastao_ler() and co_bastao_faltou() is None and co_bastao_frase() == ""
        assert eval co_bastao_rascunho == ["arquivo"]
        click id "co_bastao_modelo"
        click id "co_bastao_colar"
        pause until "Você cola o papel"
        assert eval rw_bastao_ler() == ("arquivo", "modelo")
        run FileDelete("rw_evo_co", confirm=False)

    testcase bilhete_por_teclado_diz_a_ordem:
        parameter voz = [False, True]
        $ persistent.texto_maior = True
        if eval voz:
            $ rw_lt_ouvir()
        run Call("rw_evo_co", "co_18_sua_mesa")
        advance until screen "co_bastao_bilhete"
        if eval voz:
            pause 0.3
            assert eval renpy._lt_lido[-1].startswith("Antes de reabrir chamado de senha")
        else:
            keysym "K_DOWN"
            pause 0.3
            keysym "K_UP"
            keysym "K_UP"
            keysym "K_UP"
            pause 0.3
        keysym "K_DOWN"
        pause 0.3
        keysym "K_RETURN"
        pause 0.3
        assert eval co_bastao_rascunho == ["manaus"]
        assert eval not voz or renpy._lt_lido[-1].startswith("Primeiro aviso. No relatório de Manaus")
        keysym "K_UP"
        pause 0.3
        keysym "K_RETURN"
        pause 0.3
        assert eval co_bastao_rascunho == ["manaus", "modelo"]
        assert eval not voz or renpy._lt_lido[-1].startswith("Segundo aviso. Antes de reabrir")
        screenshot rw_insp.cap("j14_teclado_%d" % voz, True)
        # Os dois avisos que sobraram ficam apagados: depois do segundo da lista vem Colar.
        if eval voz:
            keysym "K_DOWN"
            pause 0.3
            keysym "K_DOWN"
            pause 0.3
            assert eval renpy._lt_lido[-1].startswith("Colar no monitor")
        else:
            keysym "K_RIGHT"
            pause 0.3
        keysym "K_RETURN"
        $ rw_lt_calar()
        pause until "Você cola o papel"
        assert eval rw_bastao_ler() == ("manaus", "modelo")

    testcase textos_do_bastao_e_da_retomada_completos:
        python:
            for a in CO_BASTAO_ORDEM:
                for b in CO_BASTAO_ORDEM:
                    if a != b:
                        store.rw_bastao_avisos = {"corporativo": (a, b)}
                        assert co_bastao_faltou() not in (a, b, None) and co_bastao_frase()
                        assert CO_BASTAO[co_bastao_faltou()]["falta"]
            assert all(CO_BASTAO[a]["aviso"] and CO_BASTAO[a]["efeito"] for a in CO_BASTAO_ORDEM)
            assert sorted(RETOMADA_CORPORATIVO) == list(range(1, 9))
            for n in RETOMADA_CORPORATIVO:
                for campo in ("titulo", "aconteceu", "meio", "agora"):
                    assert renpy.substitute(RETOMADA_CORPORATIVO[n][campo])

    # O nome da entrega cabe, em texto maior, no painel, na prévia da Joice, no documento e no chat.
    testcase nome_da_entrega_nas_quatro_telas:
        $ persistent.texto_maior = True
        $ joice_conhecida = True
        $ im_semana_atual = 8
        $ co_farol_iniciar()
        $ projeto_publicar("corporativo")
        $ registros = {r["id"] for r in route_records("corporativo")}
        run Show("projeto_painel", rota="corporativo", em_cena=True)
        pause until screen "projeto_painel"
        pause 0.3
        screenshot rw_insp.cap("entrega_painel", True)
        run Hide("projeto_painel")
        run Show("joice_previa_projeto", previa=joice_previa_disponivel())
        pause until screen "joice_previa_projeto"
        pause 0.3
        assert eval renpy.get_widget("joice_previa_projeto", "joice_previa_origem").text[0].startswith("Compasso no SGC · ")
        screenshot rw_insp.cap("entrega_previa", True)
        run Hide("joice_previa_projeto")
        assert eval projeto_documentos("corporativo")[0]["origem"] == "Compasso no SGC"
        $ amigo_selecionado = "co_mentora"
        $ contato_co_mentora = True
        $ disponivel_co_mentora = True
        assert eval chat_contexto_resumo().startswith("Compasso no SGC · ")
        run Call("chat_amigo")
        advance until screen "chat_with_backend"
        pause 0.5
        screenshot rw_insp.cap("entrega_chat", True)

    testcase janela_mantem_os_passos:
        parameter reversao = ["marca", "pausa"]
        $ co_ensaio_reversao = reversao
        run Jump("co_18_implantacao_avaliacao")
        if eval reversao == "pausa":
            advance until "são sete passos"
            advance until "E o sete, que entrou"
        else:
            advance until "são seis passos"
            advance until "Seis, ligar o Compasso"

label rw_evo_co_arquivo:
    $ co_arquivo_lidas, co_regra_sabado, co_regra_silencio = [], "", False
    call co_17b_arquivo
    "Depois da cena."
    return

label rw_evo_co_janela:
    scene bg compasso_escritorio_noite_ocupado
    show co_dev serious at corp_pos(1130, 0.56)
    $ renpy.jump(rw_teste_fala_interna("co_18_implantacao_avaliacao", "Desculpa, gente. Fui eu"))

label rw_evo_co_fontes:
    "Antes das fontes."
    call screen co_arquivo_fontes
    "Depois das fontes."
    return
