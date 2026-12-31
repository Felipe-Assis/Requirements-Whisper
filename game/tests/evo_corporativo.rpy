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
        advance until "Só a parede."
        assert eval not renpy.showing("quadro_kaua")

    # ---- H14 ----
    testcase tia_neide_mostra_os_dois_minutos:
        parameter sabia = [(), ("ingrid",), ("jorge",)]
        $ jogos_conversas = set(sabia)
        $ jogos_segredo = False
        run Call("rw_evo_co", "neide")
        advance until screen "choice"
        assert eval len(renpy.get_screen("choice").scope["items"]) == 2 + len(sabia)
        assert eval not jogos_segredo
        screenshot rw_insp.cap("h14_escolha_" + ("".join(sabia) or "nada"))
        click id "choice_opcao_0"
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
        if eval maior:
            click id "ta_proximo"
            click id "ta_proximo"
        else:
            click id "ta_pular"
        assert eval [ta_estado_app(l)["resolvido"] for l in (0, 1)] == [False, False]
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
        $ persistent.texto_maior = True
        $ persistent.vida_movimento = False
        $ co_arquivo_lidas = []
        run Call("rw_evo_co_fontes")
        advance until screen "co_arquivo_fontes"
        # Depois de um clique, a primeira seta traz o foco; daí em diante só Enter leva até o fim.
        keysym "K_RIGHT"
        pause 0.3
        keysym "K_RETURN"
        pause 0.3
        assert eval len(co_arquivo_lidas) == 1
        screenshot rw_insp.cap("j13_teclado", True)
        keysym "K_RETURN"
        pause 0.3
        assert eval len(co_arquivo_lidas) == 2
        screenshot rw_insp.cap("j13_duas", True)
        keysym "K_RETURN"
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
        parameter caso = [("rever", "marca", "Nem precisei acordar"), ("manter", "marca", "Podia ter um bilhete"), ("tirar", "marca", "Tá inteiro."), ("tirar", "restauracao", "Agora eu entendi."), ("tirar", "pausa", "ninguém pausou quem abre chamado")]
        $ co_regra_sabado, co_ensaio_reversao = caso[0], caso[1]
        $ co_arquivo_lidas = ["caderno", "chamado"]
        run Call("rw_evo_co", "co_18_regra_sabado")
        advance until eval caso[2] in (_last_say_what or "")
        advance until screen "av_documento_tela"
        screenshot rw_insp.cap("j13_resumo_%s_%s" % caso[:2])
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
        assert eval co_anexo_situacao(co_anexo) != "antigo"
        click id "av_documento_voltar"
        advance until "Por causa dos perfis"
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until "Depois da cena."
        assert eval co_anexo_parada == "alterar"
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
        assert eval renpy.get_screen("co_bastao_bilhete").scope["escolhidos"] == ["espacos", "modelo"]
        click id "co_bastao_espacos"
        click id "co_bastao_manaus"
        assert eval renpy.get_screen("co_bastao_bilhete").scope["escolhidos"] == ["modelo", "manaus"]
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
        run FileSave("rw_evo_co", confirm=False)
        pause 0.3
        click id "co_bastao_arquivo"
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
        run FileDelete("rw_evo_co", confirm=False)

    testcase textos_do_bastao_e_da_retomada_completos:
        python:
            for a in CO_BASTAO_ORDEM:
                for b in CO_BASTAO_ORDEM:
                    if a != b:
                        store.rw_bastao_avisos = {"corporativo": (a, b)}
                        assert co_bastao_faltou() not in (a, b, None) and co_bastao_frase()
            assert all(set(CO_BASTAO[a]) == {"aviso", "efeito", "falta"} for a in CO_BASTAO_ORDEM)
            assert sorted(RETOMADA_CORPORATIVO) == list(range(1, 9))
            for n in RETOMADA_CORPORATIVO:
                for campo in ("titulo", "aconteceu", "meio", "agora"):
                    assert renpy.substitute(RETOMADA_CORPORATIVO[n][campo])

    testcase janela_mantem_os_passos_e_apresenta_o_app:
        parameter reversao = ["marca", "pausa"]
        python:
            _co18 = renpy.file("story/rota_corporativo/co_18_implantacao_avaliacao.rpy").read().decode("utf-8")
            _co16 = renpy.file("story/rota_corporativo/co_16b_incidente.rpy").read().decode("utf-8")
            assert _co18.index("às 3h52") < _co18.index('rw_app_apresentar("implantacao_compasso", "corporativo", 8)') < _co18.index("set_time(4, 15)")
            assert _co18.count("Passo sete, feito") == 1 and "rw_pausa_comeca()" in _co16 and "rw_pausa_termina()" in _co16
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

label rw_evo_co_fontes:
    "Antes das fontes."
    call screen co_arquivo_fontes
    "Depois das fontes."
    return
