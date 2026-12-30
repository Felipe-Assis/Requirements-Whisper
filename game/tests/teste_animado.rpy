# Teste animado (C07): palpite, passos, velocidade, versão parada e prática livre.
# O runner avalia `assert eval` duas vezes: toda ação roda antes, numa linha com $.
label rw_teste_animado(caso):
    "Antes do teste animado."
    call teste_animado(caso)
    $ rw_ta_retorno = _return
    "Depois do teste animado."
    return

testsuite teste_animado:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 60
            renpy._rw_ta_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.vida_movimento, persistent.ta_velocidade)
            _preferences.text_cps = 0
            _preferences.transitions = 2
            persistent.vida_movimento = True
            persistent.ta_velocidade = 1.0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ player_name = "Ana"
        $ rw_ta_retorno = "nada"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.vida_movimento, persistent.ta_velocidade = renpy._rw_ta_prefs

    testcase inteiro_ate_a_decisao:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "startup"
        run Call("rw_teste_animado", "st_excluir")
        advance until screen "teste_animado_tela"
        assert eval ta_estado["modo"] == "palpite" and ta_estado_app(0)["linhas"] == ta_estado_app(1)["linhas"]
        screenshot rw_insp.cap("ta_1_palpite", maior)
        click id "ta_palpite_1"
        assert eval ta_palpites == {"st_excluir": 1} and ta_estado["toca"]
        # Anda sozinho: o dedo chega e só depois o app responde.
        pause until eval ta_estado["fase"] == "vai"
        assert eval ta_dedo(0) == ta_dedo(1) == "AL-18" and len(ta_estado_app(0)["linhas"]) == 4
        click id "ta_parar"
        assert eval not ta_estado["toca"] and ta_estado["fase"] == "fez"
        assert eval [len(ta_estado_app(l)["linhas"]) for l in (0, 1)] == [3, 4]
        screenshot rw_insp.cap("ta_2_mostra", maior)
        click id "ta_vel_190"
        assert eval persistent.ta_velocidade == 1.9 and round(ta_espera(), 2) == 5.32
        click id "ta_proximo"
        assert eval ta_terminou() and ta_vistos == ["st_excluir"]
        $ renpy.restart_interaction()
        pause 0.3
        assert eval "".join(renpy.get_widget("teste_animado_tela", "ta_nota").text) == "Seu palpite: R$ 80 nas duas."
        screenshot rw_insp.cap("ta_3_fim", maior)
        click id "ta_fazer"
        click id "ta_excluir_AL-18"
        assert eval len(ta_estado["app"]["linhas"]) == 4 and ta_estado["app"]["pendente"] == "AL-18"
        click id "ta_cancelar"
        assert eval ta_conferidos == {"st_excluir": ["cancelar"]} and len(ta_estado["app"]["linhas"]) == 4
        screenshot rw_insp.cap("ta_4_fazer", maior)
        click id "ta_lado_0"
        click id "ta_excluir_AL-18"
        click id "ta_cancelar"
        assert eval len(ta_estado["app"]["linhas"]) == 3 and "já tinha saído" in ta_estado["retorno"]
        click id "ta_decisao_2"
        assert eval ta_resposta() is None and len(ta_estado["app"]["linhas"]) == 4
        assert eval renpy.get_widget("teste_animado_tela", "ta_seguir") is None
        click id "ta_decisao_0"
        screenshot rw_insp.cap("ta_5_decidiu", maior)
        click id "ta_seguir"
        pause until "Depois do teste animado."
        assert eval rw_ta_retorno == "B" and st_oficina_gastos == {}

    testcase sozinho_ate_o_fim_e_espera:
        $ chosen_job = "corporativo"
        $ persistent.ta_velocidade = 0.05
        run Call("rw_teste_animado", "co_espacos")
        advance until screen "teste_animado_tela"
        click id "ta_sem_palpite"
        pause until eval ta_terminou()
        assert eval ta_palpites == {"co_espacos": -1} and not ta_estado["toca"]
        assert eval ta_estado_app(0)["resolvido"] and ta_estado_app(0)["texto"] == "   "
        assert eval ta_estado_app(1)["resolvido"] and ta_estado_app(1)["texto"] == TA_MODELO_VPN
        pause 0.5
        assert screen "teste_animado_tela"
        click id "ta_repetir"
        $ persistent.ta_velocidade = 1.0
        $ ta_tocar(False)
        $ ta_quadro(2)
        screenshot rw_insp.cap("ta_6_chamado")
        $ ta_praticar()
        $ ta_mexer("escrever", "   ")
        $ ta_mexer("resolver")
        assert eval ta_estado["app"]["recusado"] and not ta_estado["app"]["resolvido"]
        $ ta_mexer("escrever", "ok")
        $ ta_mexer("resolver")
        assert eval ta_estado["app"]["resolvido"] and ta_conferidos["co_espacos"] == ["vazio", "curto"]
        screenshot rw_insp.cap("ta_7_chamado_fazer")
        assert eval set(o[0] for o in TESTES_ANIMADOS["co_espacos"]["decisao"][1]) == set(p[0] for p in CO_FAROL_PATCHES)

    testcase parado_quadro_a_quadro:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ persistent.vida_movimento = False
        $ chosen_job = "startup"
        run Call("rw_teste_animado", "st_excluir")
        advance until screen "teste_animado_tela"
        click id "ta_palpite_0"
        assert eval not ta_movimento() and not ta_estado["toca"] and ta_estado["maximo"] == 0
        pause 1.5
        assert eval ta_estado["quadro"] == 0
        screenshot rw_insp.cap("ta_8_parado_comeca", maior)
        click id "ta_proximo"
        # Sem movimento o dedo não aparece: cada toque já é o resultado.
        assert eval ta_estado["quadro"] == 1 and ta_estado["fase"] == "fez" and ta_dedo(0) is None
        click id "ta_voltar"
        assert eval ta_estado["quadro"] == 0 and ta_estado["maximo"] == 1
        click id "ta_quadro_2"
        assert eval ta_terminou()
        screenshot rw_insp.cap("ta_9_parado_fim", maior)
        click id "ta_movimento"
        assert eval ta_movimento() and not persistent.vida_movimento
        # A escolha vale só para este teste: o próximo volta a seguir as Preferências.
        $ ta_abrir("sa_ficha")
        assert eval not ta_movimento()

    testcase religar_no_teste_nao_vence_as_preferencias:
        $ chosen_job = "startup"
        run Call("rw_teste_animado", "st_excluir")
        advance until screen "teste_animado_tela"
        click id "ta_palpite_0"
        click id "ta_movimento"
        assert eval not ta_movimento() and not ta_estado["toca"]
        click id "ta_movimento"
        assert eval ta_movimento()
        click id "ta_fazer"
        click id "ta_decisao_0"
        click id "ta_seguir"
        pause until "Depois do teste animado."
        $ persistent.vida_movimento = False
        $ ta_vistos = []
        run Call("rw_teste_animado", "st_excluir")
        advance until screen "teste_animado_tela"
        click id "ta_palpite_0"
        assert eval not ta_movimento() and not ta_estado["toca"]
        pause 1.5
        assert eval ta_estado["quadro"] == 0

    testcase carregar_no_meio_do_toque_sem_movimento:
        parameter onde = ["save", "preferencias"]
        $ chosen_job = "startup"
        run Call("rw_teste_animado", "st_excluir")
        advance until screen "teste_animado_tela"
        $ persistent.ta_velocidade = 1.9
        click id "ta_palpite_2"
        pause until eval ta_estado["fase"] == "vai"
        assert eval ta_dedo(0) == "AL-18" and len(ta_estado_app(0)["linhas"]) == 4
        if eval onde == "save":
            run FileSave("rw_ta_meio", confirm=False)
            pause 0.2
            assert eval ta_estado["fase"] == "vai"
            $ persistent.vida_movimento = False
            run FileLoad("rw_ta_meio", confirm=False)
        else:
            run ShowMenu("preferences")
            pause until screen "preferences"
            $ persistent.vida_movimento = False
            keysym "game_menu"
            pause until not screen "preferences"
        pause until screen "teste_animado_tela"
        pause 0.4
        # Lista, aparelho e relógio contam a mesma coisa: o toque terminou e nada mais anda.
        assert eval ta_estado["quadro"] == 1 and ta_estado["fase"] == "fez" and not ta_estado["toca"]
        assert eval ta_dedo(0) is None and [len(ta_estado_app(l)["linhas"]) for l in (0, 1)] == [3, 4]
        assert eval ta_etiqueta(0)[1] == "Já saiu, sem resposta"
        screenshot rw_insp.cap("ta_13_meio_" + onde)
        pause 1.5
        assert eval ta_estado["quadro"] == 1
        if eval onde == "save":
            run FileDelete("rw_ta_meio", confirm=False)

    testcase primeiro_campo_tambem_recebe_o_toque:
        $ chosen_job = "saude"
        $ persistent.ta_velocidade = 0.6
        run Call("rw_teste_animado", "sa_ficha")
        advance until screen "teste_animado_tela"
        click id "ta_palpite_1"
        pause until eval ta_estado["quadro"] == 1
        assert eval ta_estado["fase"] == "vai" and ta_dedo(1) == 0 and ta_estado_app(1)["campos"] == 0

    testcase so_no_teclado:
        $ chosen_job = "startup"
        run Call("rw_teste_animado", "st_excluir")
        advance until screen "teste_animado_tela"
        $ renpy.set_focus("teste_animado_tela", "ta_palpite_0")
        pause 0.2
        keysym "K_DOWN"
        keysym "K_RETURN"
        assert eval ta_palpites == {"st_excluir": 1}
        $ renpy.set_focus("teste_animado_tela", "ta_parar")
        pause 0.2
        keysym "K_RETURN"
        assert eval not ta_estado["toca"]
        keysym "K_RIGHT"
        keysym "K_RETURN"
        assert eval ta_estado["quadro"] >= 1 and not ta_estado["toca"]
        $ ta_praticar()
        $ renpy.restart_interaction()
        pause 0.3
        $ renpy.set_focus("teste_animado_tela", "ta_excluir_AL-17")
        pause 0.2
        keysym "K_DOWN"
        keysym "K_RETURN"
        assert eval ta_estado["app"]["pendente"] == "AL-18"
        $ renpy.set_focus("teste_animado_tela", "ta_decisao_0")
        pause 0.2
        keysym "K_RETURN"
        $ renpy.set_focus("teste_animado_tela", "ta_seguir")
        pause 0.2
        keysym "K_RETURN"
        pause until "Depois do teste animado."
        assert eval rw_ta_retorno == "B"

    testcase avanco_rapido_para_no_teste:
        $ chosen_job = "startup"
        $ rw_ta_pular = (_preferences.skip_unseen, _preferences.skip_after_choices)
        $ _preferences.skip_unseen = True
        $ _preferences.skip_after_choices = True
        run Call("rw_teste_animado", "st_excluir")
        pause until "Antes do teste animado."
        run Skip()
        pause until screen "teste_animado_tela"
        pause 1.0
        # O avanço rápido chega ao teste e espera a pessoa: nada foi palpitado nem decidido por ela.
        assert screen "teste_animado_tela"
        assert eval ta_estado["modo"] == "palpite" and ta_palpites == {} and rw_ta_retorno == "nada"
        $ config.skipping = None
        click id "ta_sem_palpite"
        click id "ta_fazer"
        click id "ta_decisao_1"
        click id "ta_seguir"
        pause until "Depois do teste animado."
        assert eval rw_ta_retorno == "A"
        $ _preferences.skip_unseen, _preferences.skip_after_choices = rw_ta_pular

    testcase sair_no_meio_e_continuar:
        $ chosen_job = "startup"
        run Call("rw_teste_animado", "st_excluir")
        advance until screen "teste_animado_tela"
        click id "ta_palpite_2"
        click id "ta_parar"
        run FileSave("rw_ta_saida", confirm=False)
        pause 0.2
        keysym "game_menu"
        pause until not screen "teste_animado_tela"
        run MainMenu(confirm=False)
        pause until screen "main_menu"
        run FileLoad("rw_ta_saida", confirm=False)
        pause until screen "teste_animado_tela"
        assert eval ta_estado["modo"] == "ver" and ta_palpites == {"st_excluir": 2} and not ta_estado["toca"]
        run FileDelete("rw_ta_saida", confirm=False)
        click id "ta_fazer"
        click id "ta_decisao_0"
        click id "ta_seguir"
        pause until "Depois do teste animado."
        assert eval rw_ta_retorno == "B"

    testcase ficha_so_devolve_o_guardado:
        $ chosen_job = "saude"
        run Call("rw_teste_animado", "sa_ficha")
        advance until screen "teste_animado_tela"
        click id "ta_palpite_1"
        click id "ta_pular"
        assert eval ta_estado_app(0)["campos"] == 0 and ta_estado_app(1)["campos"] == 3 and ta_estado_app(1)["rascunho"]
        screenshot rw_insp.cap("ta_10_ficha")
        click id "ta_fazer"
        click id "ta_preencher"
        click id "ta_preencher"
        click id "ta_rede"
        click id "ta_preencher"
        click id "ta_abrir"
        assert eval ta_estado["app"]["campos"] == 2 and "O campo digitado sem rede não voltou." in ta_estado["retorno"]
        screenshot rw_insp.cap("ta_11_ficha_fazer")
        click id "ta_lado_0"
        click id "ta_preencher"
        click id "ta_abrir"
        assert eval ta_estado["app"]["campos"] == 0

    testcase reabrir_vai_direto_para_a_pratica:
        $ chosen_job = "startup"
        $ ta_vistos = ["st_excluir"]
        run Call("rw_teste_animado", "st_excluir")
        advance until screen "teste_animado_tela"
        assert eval ta_estado["modo"] == "fazer"
        click id "ta_rever"
        assert eval ta_estado["modo"] == "ver" and ta_estado["quadro"] == 0

    testcase salvar_carregar_e_voltar:
        $ chosen_job = "startup"
        run Call("rw_teste_animado", "st_excluir")
        advance until screen "teste_animado_tela"
        click id "ta_palpite_2"
        click id "ta_parar"
        click id "ta_proximo"
        run FileSave("rw_ta", confirm=False)
        pause 0.3
        click id "ta_proximo"
        assert eval ta_terminou()
        run FileLoad("rw_ta", confirm=False)
        pause until screen "teste_animado_tela"
        assert eval ta_estado["quadro"] == 1 and ta_palpites == {"st_excluir": 2} and ta_vistos == []
        run FileDelete("rw_ta", confirm=False)
        click id "ta_fazer"
        click id "ta_decisao_1"
        click id "ta_seguir"
        pause until "Depois do teste animado."
        assert eval rw_ta_retorno == "A"
        run Rollback()
        pause until screen "teste_animado_tela"

    testcase so_mostrar_nao_pede_palpite_nem_decisao:
        $ chosen_job = "corporativo"
        python:
            TESTES_ANIMADOS["rw_so_mostra"] = {"rota": "corporativo", "titulo": "Só mostrar", "lugar": "Central",
                "sala": ("co_solicitante", "co_supervisora"), "app": "chamado", "lados": (("compasso", "Celular"), ("compasso", "Central")),
                "quadros": [{"t": "Chamado resolvido", "a": {"resolvido": True, "texto": "VPN configurada."}, "b": {"resolvido": True, "texto": "VPN configurada."}},
                    {"t": "Reabrir", "a": {"resolvido": False, "motivo": "Caiu na subestação."}, "b": {"resolvido": False, "motivo": "Caiu na subestação."},
                        "eb": (True, "Solução anterior guardada"), "fala": ("co_solicitante", "Foi assim no sábado.")}]}
        run Call("rw_teste_animado", "rw_so_mostra")
        advance until screen "teste_animado_tela"
        assert eval ta_estado["modo"] == "ver" and ta_palpites == {}
        click id "ta_pular"
        screenshot rw_insp.cap("ta_12_so_mostra")
        click id "ta_seguir"
        pause until "Depois do teste animado."
        assert eval rw_ta_retorno is None
        $ del TESTES_ANIMADOS["rw_so_mostra"]
