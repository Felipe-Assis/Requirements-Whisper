init python:
    def rw_universidade_semana(rota):
        # Na Saúde a semana 2 não tem noites de agenda (agenda_noite_disponivel; a semana mantém os
        # encontros do roteiro). A primeira com terça e quinta é a 3; nas outras rotas é a 2.
        return 3 if rota == "saude" else 2

    def rw_universidade_preparar(rota):
        semana = rw_universidade_semana(rota)
        store.chosen_job = rota
        renpy.hide_screen("quarto_ambiente")
        store.universidade_caderno.clear()
        store.universidade_atividade.clear()
        store.universidade_apoios.clear()
        store.im_feitas.clear()
        store.im_blocos.clear()
        store.im_noites_inicio.clear()
        store.agenda_semanas.clear()
        store.energia_semana = 8
        store.laboratorio_defeito_visto = False
        store.laboratorio_observado = False
        agenda_preparar_semana(semana)
        # Sem a reserva a aula nem é oferecida (im_opcoes) e o fluxo volta sem abrir a folha.
        if not agenda_reservar(semana, "quinta", "aula"):
            raise Exception("fixture da universidade: reserva da aula recusada na rota %s, semana %d" % (rota, semana))
        set_time(18, 30)
        im_iniciar(semana, bloco="quinta")

    def rw_universidade_tres_folhas(rota):
        # Mesma forma da nota gravada por universidade_concluir.
        for tema, dado in UNIVERSIDADE_TEMAS.items():
            rw_universidade_nota(rota, tema)

    def rw_universidade_ate(rota, *temas):
        # Guarda as folhas pedidas; a próxima nova passa a abrir a aula.
        for tema in temas:
            rw_universidade_nota(rota, tema)

    def rw_universidade_nota(rota, tema):
        dado = UNIVERSIDADE_TEMAS[tema]
        store.universidade_caderno.setdefault(rota, {})[tema] = {"semana": 1, "modo": "experimentar",
            "ideia": dado["ideias"][0][0], "experimento": {}, "aplicacao": None}

    def rw_uni_caixa(wid):
        # Retângulo realmente desenhado (x, y, w, h) em pixels da tela virtual.
        import renpy.test.testfocus as testfocus
        d = renpy.get_widget("universidade_aula", wid)
        f = d and testfocus.focus_from_displayable(d)
        return (int(f.x), int(f.y), int(f.w), int(f.h)) if f else None

    def rw_uni_faixa_visivel(botao):
        # A faixa fica fora da rolagem, logo abaixo dos comandos e inteira na tela.
        faixa, detalhes, b = rw_uni_caixa("uni_resumo_faixa"), rw_uni_caixa("uni_folha_detalhes"), rw_uni_caixa(botao)
        if not (faixa and detalhes and b):
            raise Exception("caixas ausentes: faixa=%r detalhes=%r botao=%r" % (faixa, detalhes, b))
        fx, fy, fw, fh = faixa
        if not (fy + fh <= detalhes[1] and fy >= b[1] + b[3] and fy - (b[1] + b[3]) <= 40
                and fy + fh <= config.screen_height and fh >= 80):
            raise Exception("faixa fora do lugar: faixa=%r detalhes=%r botao=%r" % (faixa, detalhes, b))
        texto = "".join(str(t) for t in renpy.get_widget("universidade_aula", "uni_resumo").text)
        if universidade_resumo(store.universidade_atividade) != texto:
            raise Exception("faixa mostra %r" % texto)
        return fh

label rw_universidade_executar:
    call im_executar(im_semana_atual, ("acao", "campus_sala", "aula", "campus_sala")) from _rw_universidade_executar
    "Retorno da aula."
    return

testsuite universidade:
    before testcase:
        python hide:
            renpy._rw_uni_prefs = (persistent.texto_maior, _preferences.text_cps)
            persistent.texto_maior = False
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps = renpy._rw_uni_prefs
            del renpy._rw_uni_prefs

    testcase aula_usa_60_minutos_uma_vez:
        parameter rota = ["saude", "startup", "corporativo"]
        $ rw_universidade_preparar(rota)
        run Jump("rw_universidade_executar")
        # Nas semanas 3 e 4, depois das 18h, a aula oferece antes a bancada do laboratório.
        advance until eval renpy.get_screen("choice") or renpy.get_screen("universidade_aula")
        if eval renpy.get_screen("choice"):
            click "Ficar na mesa da sala de estudo"
        advance until screen "universidade_aula"
        click id "uni_modo_exemplo"
        click id "uni_ideia_foco"
        click id "uni_concluir"
        advance until "Retorno da aula."
        assert eval (game_hour, game_minute, im_minutos, energia_semana) == (19, 30, 30, 7)
        assert eval ("universidade_" + rota + "_hierarquia") in registros
        assert eval universidade_caderno[rota]["hierarquia"]["aplicacao"] is None
        assert eval im_registro_semana(rw_universidade_semana(rota))["acoes"] == [["campus_sala", "aula", "campus_sala"]]

    testcase criterio_compara_dados_e_sobrevive_save:
        $ rw_universidade_preparar("startup")
        run Jump("rw_universidade_executar")
        advance until screen "universidade_aula"
        click id "uni_tema_criterio"
        pause until eval universidade_atividade.get("tema") == "criterio"
        click id "uni_modo_experimentar"
        pause until eval universidade_atividade.get("modo") == "experimentar"
        # A folha tem rolagem: o seletor por id também encontra itens recortados.
        scroll amount 5 pos (1400, 500)
        click id "uni_trocar_versao"
        pause until eval universidade_atividade.get("defeito")
        click id "uni_cancelar"
        pause until eval universidade_atividade.get("testado")
        assert eval universidade_atividade["depois"] == 2
        run FileSave("rw_uni_criterio", confirm=False)
        pause 0.3
        $ universidade_atividade["depois"] = 99
        run FileLoad("rw_uni_criterio", confirm=False)
        pause until screen "universidade_aula"
        pause until eval universidade_atividade.get("depois") == 2
        assert eval universidade_atividade["depois"] == 2
        scroll amount 5 pos (1400, 500)
        click id "uni_trocar_versao"
        pause until eval not universidade_atividade.get("defeito") and not universidade_atividade.get("testado")
        click id "uni_cancelar"
        pause until eval universidade_atividade.get("testado")
        assert eval universidade_atividade["depois"] == 3
        click id "uni_ideia_antes_depois"
        click id "uni_concluir_apoiar"
        advance until "Retorno da aula."
        assert eval "criterio" in universidade_apoios["startup"]
        assert eval universidade_caderno["startup"]["criterio"]["aplicacao"] is None

    testcase capacidade_mostra_sobrecarga_sem_mudar_prazo:
        $ rw_universidade_preparar("corporativo")
        run Jump("rw_universidade_executar")
        advance until screen "universidade_aula"
        click id "uni_tema_capacidade"
        click id "uni_modo_debater"
        click id "uni_cartao_amostra"
        click id "uni_cartao_rotulos"
        click id "uni_cartao_feedback"
        assert eval universidade_minutos_selecionados() == 105
        click id "uni_ideia_renegociar"
        click id "uni_concluir"
        advance until "Retorno da aula."
        assert eval universidade_caderno["corporativo"]["capacidade"]["aplicacao"] is None

    testcase fonte_maior_esc_abre_menu_e_adiar_explica_custo:
        $ rw_universidade_preparar("startup")
        $ persistent.texto_maior = True
        run Jump("rw_universidade_executar")
        advance until screen "universidade_aula"
        assert eval (im_minutos, energia_semana) == (30, 7)
        click id "uni_modo_debater"
        pause until eval universidade_atividade.get("modo") == "debater"
        keysym "K_ESCAPE"
        pause until screen "save"
        keysym "K_ESCAPE"
        pause until screen "universidade_aula"
        assert eval universidade_atividade["modo"] == "debater" and not universidade_caderno
        click id "uni_menu"
        pause until screen "save"
        click "Voltar"
        pause until screen "universidade_aula"
        assert eval universidade_atividade["modo"] == "debater" and (im_minutos, energia_semana) == (30, 7)
        pause 0.5
        screenshot rw_insp.cap("universidade_aula_adiar", True)
        click id "uni_adiar"
        advance until "Retorno da aula."
        assert eval not universidade_caderno
        assert eval (im_minutos, energia_semana) == (30, 7)
        assert eval agenda_estado(2)["realizadas"].get("quinta") == "aula"

    testcase revisita_tres_folhas_so_rever_e_preparar:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter maior = [False, True]
        $ rw_universidade_preparar(rota)
        $ persistent.texto_maior = maior
        $ rw_universidade_tres_folhas(rota)
        $ rw_uni_registros = set(registros)
        run Jump("rw_universidade_executar")
        advance until eval renpy.get_screen("choice") or renpy.get_screen("universidade_aula")
        if eval renpy.get_screen("choice"):
            click "Ficar na mesa da sala de estudo"
        advance until screen "universidade_aula"
        assert eval renpy.get_widget("universidade_aula", "uni_concluir") is None
        assert eval renpy.get_widget("universidade_aula", "uni_adiar") is None
        click id "uni_tema_criterio"
        pause until eval renpy.get_widget("universidade_aula", "uni_rever_apoiar_criterio") is not None
        # Espera o realce do clique assentar; sem isso a captura variava entre execuções.
        pause 0.3
        screenshot rw_insp.cap("universidade_revisita_" + rota, maior)
        click id "uni_rever_apoiar_criterio"
        pause until eval "criterio" in universidade_apoios.get(rota, set())
        assert screen "universidade_aula"
        click id "uni_sair_revisita"
        advance until "Retorno da aula."
        assert eval set(registros) == rw_uni_registros
        assert eval all(n["aplicacao"] is None and n["semana"] == 1 for n in universidade_caderno[rota].values())
        assert eval universidade_estado_tema("criterio") == "preparada"

    testcase folha_parcial_rever_e_voltar_preserva_folha_nova:
        $ rw_universidade_preparar("startup")
        $ rw_universidade_nota("startup", "hierarquia")
        run Jump("rw_universidade_executar")
        advance until screen "universidade_aula"
        assert eval universidade_atividade["tema"] == "criterio"
        click id "uni_modo_experimentar"
        pause until eval universidade_atividade.get("modo") == "experimentar"
        click id "uni_tema_hierarquia"
        pause until eval renpy.get_widget("universidade_aula", "uni_voltar_folha") is not None
        assert eval renpy.get_widget("universidade_aula", "uni_rever_apoiar_hierarquia") is not None
        click id "uni_voltar_folha"
        pause until eval renpy.get_widget("universidade_aula", "uni_modo_experimentar") is not None
        assert eval universidade_atividade["tema"] == "criterio" and universidade_atividade["modo"] == "experimentar"
        click id "uni_adiar"
        advance until "Retorno da aula."
        assert eval list(universidade_caderno["startup"]) == ["hierarquia"]

    testcase bancada_vista_abre_comparacao_corrigida:
        parameter maior = [False, True]
        $ rw_universidade_preparar("startup")
        $ persistent.texto_maior = maior
        $ laboratorio_defeito_visto = True
        run Jump("rw_universidade_executar")
        advance until screen "universidade_aula"
        assert eval universidade_atividade["tema"] == "criterio" and universidade_atividade["laboratorio_anterior"]
        screenshot rw_insp.cap("universidade_bancada_vista", maior)
        click id "uni_comparar_bancada"
        pause until eval universidade_atividade.get("testado")
        assert eval universidade_atividade["depois"] == 3 and universidade_atividade["modo"] == "experimentar"
        click id "uni_ideia_antes_depois"
        click id "uni_concluir"
        advance until "Retorno da aula."
        assert eval universidade_caderno["startup"]["criterio"]["experimento"]["laboratorio_anterior"]

    testcase fila_hipotese_resultado_e_comparacao:
        $ rw_universidade_preparar("startup")
        $ rw_universidade_ate("startup", "hierarquia", "criterio", "capacidade")
        run Jump("rw_universidade_executar")
        advance until screen "universidade_aula"
        assert eval universidade_atividade["tema"] == "fila"
        click id "uni_modo_experimentar"
        pause until eval universidade_atividade.get("modo") == "experimentar"
        # Sem aposta a fila não roda: a folha pede a hipótese antes.
        click id "uni_fila_rodar_pilha"
        pause 0.2
        assert eval universidade_atividade["rodadas"] == {} and "P-09" in universidade_atividade["feedback"]
        click id "uni_fila_hip_p09"
        pause until eval universidade_atividade.get("hipotese") == "P-09"
        click id "uni_fila_rodar_pilha"
        pause until eval "pilha" in universidade_atividade["rodadas"]
        assert eval universidade_atividade["rodadas"]["pilha"]["ordem"][0] == "P-12"
        run FileSave("rw_uni_fila", confirm=False)
        pause 0.3
        $ universidade_atividade["rodadas"].clear()
        run FileLoad("rw_uni_fila", confirm=False)
        pause until screen "universidade_aula"
        pause until eval "pilha" in universidade_atividade.get("rodadas", {})
        click id "uni_fila_rodar_chegada"
        pause until eval "chegada" in universidade_atividade["rodadas"]
        assert eval renpy.get_widget("universidade_aula", "uni_fila_coluna_pilha") is not None
        assert eval renpy.get_widget("universidade_aula", "uni_fila_coluna_chegada") is not None
        pause 0.3
        screenshot rw_insp.cap("universidade_fila_comparacao", False)
        click id "uni_ideia_desempate"
        click id "uni_concluir"
        advance until "Retorno da aula."
        assert eval (game_hour, game_minute, im_minutos, energia_semana) == (19, 30, 30, 7)
        assert eval "universidade_startup_fila" in registros
        assert eval "P-09" in universidade_caderno["startup"]["fila"]["observacao"]
        assert eval universidade_caderno["startup"]["fila"]["primeira_acao"].startswith("Montei minha fila")

    testcase ia_mesma_taxa_erros_diferentes:
        parameter maior = [False, True]
        $ rw_universidade_preparar("corporativo")
        $ persistent.texto_maior = maior
        $ rw_universidade_ate("corporativo", "hierarquia", "criterio", "capacidade", "fila")
        run Jump("rw_universidade_executar")
        advance until screen "universidade_aula"
        assert eval universidade_atividade["tema"] == "ia"
        click id "uni_modo_experimentar"
        pause until eval universidade_atividade.get("modo") == "experimentar"
        click id "uni_ia_hip_igual"
        pause until eval universidade_atividade.get("hipotese") == "igual"
        click id "uni_ia_abrir_a"
        pause until eval universidade_atividade["abertos"] == ["a"]
        click id "uni_ia_abrir_b"
        pause until eval universidade_atividade["abertos"] == ["a", "b"]
        assert eval "tanto fazia" in universidade_atividade["feedback"]
        click id "uni_ia_usar_a"
        pause until eval universidade_atividade.get("uso") == "a"
        pause 0.3
        screenshot rw_insp.cap("universidade_ia_conferencia", maior)
        click id "uni_ideia_tipo_erro"
        click id "uni_concluir"
        advance until "Retorno da aula."
        assert eval "dois urgentes" in universidade_caderno["corporativo"]["ia"]["observacao"]
        assert eval universidade_todas_guardadas("corporativo")

    testcase cinco_folhas_no_toque_e_ementa_so_leitura:
        parameter maior = [False, True]
        $ rw_universidade_preparar("saude")
        $ persistent.texto_maior = maior
        run Jump("rw_universidade_executar")
        advance until eval renpy.get_screen("choice") or renpy.get_screen("universidade_aula")
        if eval renpy.get_screen("choice"):
            click "Ficar na mesa da sala de estudo"
        advance until screen "universidade_aula"
        assert eval all(renpy.get_widget("universidade_aula", "uni_tema_" + t) is not None for t in UNIVERSIDADE_TEMAS)
        click id "uni_tema_ia"
        pause until eval universidade_atividade.get("tema") == "ia"
        click id "uni_tema_fila"
        pause until eval universidade_atividade.get("tema") == "fila"
        $ rw_uni_antes = (dict(universidade_caderno), set(registros), im_minutos, energia_semana)
        click id "uni_ementa"
        pause until eval renpy.get_widget("universidade_aula", "uni_ementa_corpo") is not None
        pause 0.3
        screenshot rw_insp.cap("universidade_ementa_aula", maior)
        click id "uni_ementa"
        pause until eval renpy.get_widget("universidade_aula", "uni_ementa_corpo") is None
        assert eval universidade_atividade["tema"] == "fila"
        click id "uni_adiar"
        advance until "Retorno da aula."
        assert eval (dict(universidade_caderno), set(registros), im_minutos, energia_semana) == rw_uni_antes
        # A tela que o caderno abre não tem ação além de fechar.
        run Show("universidade_ementa_tela", rota="saude")
        pause until screen "universidade_ementa_tela"
        assert eval "Curso aberto de Computação Aplicada" in universidade_ementa("saude")["titulo"]
        pause 0.3
        screenshot rw_insp.cap("universidade_ementa_tela", maior)
        click id "uni_ementa_fechar"
        pause until not screen "universidade_ementa_tela"
        assert eval set(registros) == rw_uni_antes[1]

    # P1 da revisão I: depois de Rodar/Ordenar, o que mudou aparece sem rolar,
    # numa faixa de altura estável logo abaixo dos comandos.
    testcase faixa_de_resultado_visivel_sem_rolar_fila:
        parameter maior = [False, True]
        $ rw_universidade_preparar("startup")
        $ persistent.texto_maior = maior
        $ rw_universidade_ate("startup", "hierarquia", "criterio", "capacidade")
        run Jump("rw_universidade_executar")
        advance until screen "universidade_aula"
        click id "uni_modo_experimentar"
        pause until eval universidade_atividade.get("modo") == "experimentar"
        pause 0.2
        $ rw_uni_altura = rw_uni_faixa_visivel("uni_fila_rodar_pilha")
        click id "uni_fila_rodar_pilha"
        pause until eval "P-09 ou P-12" in universidade_resumo(universidade_atividade)
        click id "uni_fila_hip_p09"
        pause until eval "P-09" in universidade_resumo(universidade_atividade) and universidade_atividade.get("hipotese")
        click id "uni_fila_rodar_pilha"
        pause until eval "pilha" in universidade_atividade["rodadas"]
        pause 0.2
        assert eval "esperou 10 min" in universidade_resumo(universidade_atividade)
        assert eval rw_uni_faixa_visivel("uni_fila_rodar_pilha") == rw_uni_altura
        click id "uni_fila_rodar_chegada"
        pause until eval "chegada" in universidade_atividade["rodadas"]
        pause 0.2
        assert eval "1º lugar mudou: P-12 → P-09" in universidade_resumo(universidade_atividade)
        assert eval "10 → 5 min" in universidade_resumo(universidade_atividade)
        assert eval rw_uni_faixa_visivel("uni_fila_rodar_chegada") == rw_uni_altura
        screenshot rw_insp.cap("universidade_fila_faixa", maior)
        click id "uni_fila_juntar"
        pause until eval universidade_atividade.get("juntar")
        click id "uni_fila_rodar_chegada"
        pause until eval universidade_atividade["rodadas"]["chegada"]["fora"]
        pause 0.2
        assert eval "P-11 saiu sem atendimento" in universidade_resumo(universidade_atividade)
        assert eval rw_uni_faixa_visivel("uni_fila_rodar_chegada") == rw_uni_altura
        click id "uni_adiar"
        advance until "Retorno da aula."

    testcase faixa_de_resultado_visivel_sem_rolar_ia:
        parameter maior = [False, True]
        $ rw_universidade_preparar("corporativo")
        $ persistent.texto_maior = maior
        $ rw_universidade_ate("corporativo", "hierarquia", "criterio", "capacidade", "fila")
        run Jump("rw_universidade_executar")
        advance until screen "universidade_aula"
        click id "uni_modo_experimentar"
        pause until eval universidade_atividade.get("modo") == "experimentar"
        pause 0.2
        $ rw_uni_altura = rw_uni_faixa_visivel("uni_ia_usar_b")
        click id "uni_ia_hip_a"
        pause until eval universidade_atividade.get("hipotese") == "a"
        click id "uni_ia_abrir_a"
        pause until eval universidade_atividade["abertos"] == ["a"]
        pause 0.2
        assert eval "2 urgentes ficaram sem alerta" in universidade_resumo(universidade_atividade)
        click id "uni_ia_abrir_b"
        pause until eval universidade_atividade["abertos"] == ["a", "b"]
        pause 0.2
        assert eval "8 min com alarmes falsos" in universidade_resumo(universidade_atividade)
        assert eval rw_uni_faixa_visivel("uni_ia_abrir_b") == rw_uni_altura
        click id "uni_ia_usar_a"
        pause until eval universidade_atividade.get("uso") == "a"
        pause 0.2
        assert eval "8º" in universidade_resumo(universidade_atividade) and "28 min" in universidade_resumo(universidade_atividade)
        click id "uni_ia_usar_b"
        pause until eval universidade_atividade.get("uso") == "b"
        pause 0.2
        assert eval "alarmes falsos tomam 8 min" in universidade_resumo(universidade_atividade)
        assert eval rw_uni_faixa_visivel("uni_ia_usar_b") == rw_uni_altura
        screenshot rw_insp.cap("universidade_ia_faixa", maior)
        click id "uni_adiar"
        advance until "Retorno da aula."
