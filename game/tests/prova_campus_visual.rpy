# Folhas da Prova por momento e cartões de lugar do Campus Avesso: imagem certa, estado intacto.
#   & "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<projeto>" test prova_campus_visual --savedir "<pasta fora do repositório>"
# Capturas vão para RW_INSPECAO_DIR (ver tests/inspecao.rpy).
label rw_pcv_prova:
    call favor_historia_prova(rw_pcv_etapa)
    "Fim da Prova visual."
    return

label rw_pcv_campus:
    call favor_historia_campus_avesso(rw_pcv_etapa)
    $ rw_pcv_retorno = _return
    "Fim do Campus visual."
    return

init python:
    def rw_pcv_folha(nome):
        return "images/favores/artefatos/%s.png" % nome

    def rw_pcv_fotos(quadros):
        fotos = tuple(rw_pcv_folha("campus_foto_" + q) for q in quadros if renpy.loadable(rw_pcv_folha("campus_foto_" + q)))
        return None if not fotos else (fotos[0] if len(fotos) == 1 else fotos)

    def rw_pcv_legenda():
        w = renpy.get_widget("campus_mesa_montagem", "campus_legenda")
        return str(w.text[0]) if w else None

    def rw_pcv_imagem(tela):
        s = renpy.get_screen(tela)
        return s.scope.get("imagem") if s else "sem tela"

testsuite prova_campus_visual:
    before testcase:
        python hide:
            renpy._rw_pcv_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False)
        run Hide("quarto_ambiente")
        $ player_name = "Ana"
        $ chosen_job = "saude"
        $ rw_pcv_retorno = None
        run Function(add_contact, "favor_helena")

    after testcase:
        $ persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_pcv_prefs
        $ del renpy._rw_pcv_prefs
        run Function(cg_retirar, False)
        run Hide("campus_mesa_quadros")
        run Hide("campus_mesa_montagem")
        run Function(renpy.hide, "favor_pessoa")
        run Function(renpy.hide, "prova_folha")
        run Function(renpy.hide, "joice")

    # ---------------- prova ----------------

    testcase prova_folhas_existem_e_seguem_o_momento:
        run Function(favor_iniciar, "prova")
        assert eval favor_prova_folha("branco") == rw_pcv_folha("folha_prova_em_branco")
        assert eval favor_prova_folha("entregue") == rw_pcv_folha("folha_prova_respostas")
        assert eval favor_prova_folha("devolvida") == rw_pcv_folha("folha_prova_corrigida")
        $ favor_escolher("prova", "nota_revisada", 10)
        assert eval favor_prova_folha("devolvida") == (rw_pcv_folha("folha_prova_corrigida"), rw_pcv_folha("folha_prova_revisada"))
        # O item da mochila continua como antes.
        assert eval favor_item_imagem("folha_prova") is not None

    testcase prova_resolver_em_branco_e_entregar_com_respostas:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Function(favor_iniciar, "prova")
        $ rw_pcv_etapa = "evento"
        run Jump("rw_pcv_prova")
        advance until screen "prova_questao"
        assert eval rw_pcv_imagem("prova_questao") == rw_pcv_folha("folha_prova_em_branco")
        screenshot rw_insp.cap("pcv_prova_q1_branco", maior)
        click id "favor_opcao_0"
        click id "favor_confirmar"
        advance until eval renpy.get_screen("prova_questao") and "Questão 2" in renpy.get_screen("prova_questao").scope["titulo"]
        assert eval rw_pcv_imagem("prova_questao") == rw_pcv_folha("folha_prova_em_branco")
        assert eval not renpy.showing("prova_folha")
        click id "favor_opcao_0"
        click id "favor_confirmar"
        advance until screen "choice"
        click "Entregar estas respostas"
        advance until eval renpy.showing("prova_folha")
        screenshot rw_insp.cap("pcv_prova_entregue", maior)
        assert eval favor_historia_valor("prova", "entregue") is True
        assert eval favor_historia_valor("prova", "nota_original") == 10
        advance until "Fim da Prova visual."
        assert eval not renpy.showing("prova_folha")
        assert eval favor_historia_valor("prova", "resposta_1") == "registro_verificacao"
        assert eval favor_historia_valor("prova", "resposta_2") == "ambiguidade"

    testcase prova_devolutiva_corrigida_e_par_depois_da_revisao:
        parameter noite = [False, True]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ set_time(20 if noite else 14, 0)
        run Function(favor_iniciar, "prova")
        $ favor_escolher("prova", "resposta_1", "registro")
        $ favor_escolher("prova", "resposta_2", "regra")
        $ favor_escolher("prova", "entregue", True)
        $ favor_escolher("prova", "nota_original", favor_prova_nota("registro", "regra"))
        $ rw_pcv_nota = favor_historia_valor("prova", "nota_original")
        $ rw_pcv_etapa = "retorno"
        run Jump("rw_pcv_prova")
        advance until screen "favor_folha"
        assert eval rw_pcv_imagem("favor_folha") == rw_pcv_folha("folha_prova_corrigida")
        click id "favor_voltar"
        advance until screen "choice"
        click "Completar a resposta"
        advance until eval renpy.showing("prova_folha")
        assert eval bool(renpy.showing("bg campus_sala_noite")) == noite
        screenshot rw_insp.cap("pcv_prova_par" + ("_noite" if noite else ""), maior)
        assert eval favor_historia_valor("prova", "nota_revisada") == 10
        assert eval favor_historia_valor("prova", "nota_original") == rw_pcv_nota
        assert eval favor_historia_valor("prova", "revisao") == "registro_verificacao_ambiguidade"
        advance until screen "choice"
        assert eval not renpy.showing("prova_folha")
        click "Aceitar a lembrança"
        advance until screen "choice"
        click "Prefiro ficar com o encontro de hoje"
        advance until "Fim da Prova visual."
        assert eval favores_itens.get("folha_prova")
        $ persistent.texto_maior = False

    # ---------------- campus pelo avesso ----------------

    testcase campus_cartoes_de_lugar_cobrem_todos_os_quadros:
        assert eval set(CAMPUS_DESENHO) == set(FAVOR_CAMPUS_QUADROS) == set(CAMPUS_FOTO_QUADRO)
        assert eval all(campus_quadro_figura(q) is not None and campus_quadro_figura(q, (420, 210)) is not None for q in FAVOR_CAMPUS_QUADROS)
        # A foto entra por id quando o arquivo existe; sem arquivo, cartão de lugar.
        assert eval campus_fotos_reais(("banco", "corrimao", "sala")) == rw_pcv_fotos(("banco", "corrimao", "sala"))
        assert eval campus_fotos_reais(("silencio", "cadeiras", "cartaz")) == rw_pcv_fotos(("silencio", "cadeiras", "cartaz"))
        assert eval campus_fotos_reais(("janelas", "sombra", "reflexo")) == rw_pcv_fotos(("janelas", "sombra", "reflexo"))

    testcase campus_primeira_borda_sem_foto:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_pcv_etapa = "preparar"
        run Jump("rw_pcv_campus")
        advance until screen "choice"
        click "Aceitar este favor"
        advance until screen "favor_folha"
        assert eval rw_pcv_imagem("favor_folha") is None
        assert eval [str(c) for c, _t in renpy.get_screen("favor_folha").scope["cartoes"]][1:] == ["Banco reparado", "Silêncio", "Janelas"]
        screenshot rw_insp.cap("pcv_campus_primeira_borda", maior)
        click id "favor_opcao_2"
        click id "favor_confirmar"
        advance until screen "choice"
        assert eval favor_historia_valor("campus_avesso", "direcao") == "linhas"

    testcase campus_mesa_mostra_so_os_quadros_feitos:
        parameter caso = [(("banco", "corrimao", "sala"), False), (("silencio", "cadeiras", "cartaz"), True), (("janelas", "sombra", "reflexo"), False), (("janelas", "sombra", "reflexo"), True)]
        $ rw_pcv_quadros, persistent.texto_maior = caso
        run Function(favor_iniciar, "campus_avesso")
        $ favor_escolher("campus_avesso", "quadros", rw_pcv_quadros)
        $ rw_pcv_etapa = "selecionar"
        run Jump("rw_pcv_campus")
        advance until screen "campus_mesa_quadros"
        assert eval cg_ativa == "favor_campus_avesso"
        assert eval all(renpy.get_widget("campus_mesa_quadros", "campus_cartao_" + q) is not None for q in rw_pcv_quadros)
        advance until screen "campus_mesa_montagem"
        assert eval cg_ativa == "favor_campus_avesso" and not renpy.get_screen("campus_mesa_quadros")
        assert eval renpy.get_screen("campus_mesa_montagem").scope["ordem"] == rw_pcv_quadros
        assert eval all(renpy.get_widget("campus_mesa_montagem", "campus_mesa_" + q) is not None for q in rw_pcv_quadros)
        assert eval rw_pcv_legenda() == " → ".join(FAVOR_CAMPUS_QUADROS[q][0] for q in rw_pcv_quadros)
        screenshot rw_insp.cap("pcv_campus_montagem_" + rw_pcv_quadros[0], persistent.texto_maior)
        click id "campus_fechar_serie"
        advance until screen "choice"
        assert eval cg_ativa is None
        assert eval favor_historia_valor("campus_avesso", "ordem") == rw_pcv_quadros
        click "Álbum privado"
        advance until "Fim do Campus visual."
        assert eval rw_pcv_retorno is True

    # As seis ordens saem da mesa por toque: tocar num cartão o pega, tocar em outro troca os dois.
    testcase campus_mesa_aceita_as_seis_ordens:
        parameter caso = [(("banco", "corrimao", "sala"), None, None), (("corrimao", "banco", "sala"), ("banco", "corrimao"), None), (("sala", "corrimao", "banco"), ("banco", "sala"), None), (("banco", "sala", "corrimao"), ("corrimao", "sala"), None), (("corrimao", "sala", "banco"), ("banco", "corrimao"), ("banco", "sala")), (("sala", "banco", "corrimao"), ("banco", "sala"), ("corrimao", "banco"))]
        $ rw_pcv_alvo, rw_pcv_t1, rw_pcv_t2 = caso
        run Function(favor_iniciar, "campus_avesso")
        $ favor_escolher("campus_avesso", "quadros", ("banco", "corrimao", "sala"))
        $ rw_pcv_etapa = "selecionar"
        run Jump("rw_pcv_campus")
        advance until screen "campus_mesa_montagem"
        if eval rw_pcv_t1:
            click id ("campus_mesa_" + rw_pcv_t1[0])
            assert eval renpy.get_screen("campus_mesa_montagem").scope["mao"] == rw_pcv_t1[0]
            click id ("campus_mesa_" + rw_pcv_t1[1])
            assert eval renpy.get_screen("campus_mesa_montagem").scope["mao"] is None
        if eval rw_pcv_t2:
            click id ("campus_mesa_" + rw_pcv_t2[0])
            click id ("campus_mesa_" + rw_pcv_t2[1])
        assert eval renpy.get_screen("campus_mesa_montagem").scope["ordem"] == rw_pcv_alvo
        assert eval rw_pcv_legenda() == " → ".join(FAVOR_CAMPUS_QUADROS[q][0] for q in rw_pcv_alvo)
        # Mexer na mesa não grava nada.
        assert eval favor_historia_valor("campus_avesso", "ordem") is None
        click id "campus_fechar_serie"
        advance until eval renpy.get_screen("say") and CAMPUS_REACAO[rw_pcv_alvo[0]][0] in renpy.get_screen("say").scope.get("what", "")
        assert eval favor_historia_valor("campus_avesso", "ordem") == rw_pcv_alvo
        assert eval FAVORES_DIAG.joice.endswith("_positive")
        advance until eval renpy.get_screen("say") and CAMPUS_REACAO[rw_pcv_alvo[-1]][1] in renpy.get_screen("say").scope.get("what", "")
        advance until screen "choice"
        click "Mural do campus"
        advance until "Fim do Campus visual."
        assert eval favor_historia_valor("campus_avesso", "destino") == "mural"
        assert eval favor_historia_valor("campus_avesso", "quadros") == ("banco", "corrimao", "sala")

    # Teclado e botões: com o cartão na mão as setas o levam; Esc solta antes de sair; Antes e Depois movem sem pegar.
    testcase campus_mesa_por_teclado_e_botoes:
        $ persistent.texto_maior = True
        run Function(favor_iniciar, "campus_avesso")
        $ favor_escolher("campus_avesso", "quadros", ("silencio", "cadeiras", "cartaz"))
        $ rw_pcv_etapa = "selecionar"
        run Jump("rw_pcv_campus")
        advance until screen "campus_mesa_montagem"
        click id "campus_mesa_silencio"
        keysym "K_RIGHT"
        keysym "K_RIGHT"
        keysym "K_RIGHT"
        assert eval renpy.get_screen("campus_mesa_montagem").scope["ordem"] == ("cadeiras", "cartaz", "silencio")
        screenshot rw_insp.cap("pcv_campus_montagem_na_mao", True)
        keysym "K_ESCAPE"
        assert eval renpy.get_screen("campus_mesa_montagem") and renpy.get_screen("campus_mesa_montagem").scope["mao"] is None
        keysym "K_LEFT"
        assert eval renpy.get_screen("campus_mesa_montagem").scope["ordem"] == ("cadeiras", "cartaz", "silencio")
        click id "campus_antes_cartaz"
        assert eval renpy.get_screen("campus_mesa_montagem").scope["ordem"] == ("cartaz", "cadeiras", "silencio")
        click id "campus_depois_cadeiras"
        assert eval renpy.get_screen("campus_mesa_montagem").scope["ordem"] == ("cartaz", "silencio", "cadeiras")
        click id "campus_fechar_serie"
        advance until screen "choice"
        assert eval favor_historia_valor("campus_avesso", "ordem") == ("cartaz", "silencio", "cadeiras")
        click "Mural do campus"
        advance until "Fim do Campus visual."
        # O retorno do mural nomeia a última imagem da ordem escolhida.
        $ rw_pcv_etapa = "retorno"
        run Jump("rw_pcv_campus")
        advance until "olhar a última, “Cadeiras”"

    testcase campus_voltar_da_mesa_nao_grava_ordem:
        parameter saida = ["botao", "esc"]
        run Function(favor_iniciar, "campus_avesso")
        $ favor_escolher("campus_avesso", "quadros", ("banco", "corrimao", "sala"))
        $ rw_pcv_etapa = "selecionar"
        run Jump("rw_pcv_campus")
        advance until screen "campus_mesa_montagem"
        click id "campus_mesa_banco"
        click id "campus_mesa_sala"
        if eval saida == "botao":
            click id "campus_voltar"
        else:
            keysym "K_ESCAPE"
        advance until "Fim do Campus visual."
        assert eval rw_pcv_retorno is False
        assert eval favor_historia_valor("campus_avesso", "ordem") is None
        assert eval favor_historia_valor("campus_avesso", "quadros") == ("banco", "corrimao", "sala")
        assert eval not renpy.get_screen("campus_mesa_montagem") and not renpy.get_screen("campus_mesa_quadros")
        assert eval cg_ativa is None
