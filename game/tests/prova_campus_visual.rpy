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
        run Function(cg_retirar)
        run Hide("quarto_ambiente")
        $ player_name = "Ana"
        $ chosen_job = "saude"
        $ rw_pcv_retorno = None
        run Function(add_contact, "favor_helena")

    after testcase:
        $ persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_pcv_prefs
        $ del renpy._rw_pcv_prefs
        run Function(cg_retirar)
        run Hide("campus_mesa_quadros")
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
        screenshot rw_insp.cap("pcv_prova_par")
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

    # ---------------- campus pelo avesso ----------------

    testcase campus_cartoes_de_lugar_cobrem_todos_os_quadros:
        assert eval set(CAMPUS_DESENHO) == set(FAVOR_CAMPUS_QUADROS)
        assert eval all(campus_quadro_figura(q) is not None for q in FAVOR_CAMPUS_QUADROS)
        assert eval campus_fotos_reais(("banco", "corrimao", "sala")) == rw_pcv_folha("campus_foto_banco")
        assert eval campus_fotos_reais(("silencio", "cadeiras", "cartaz")) is None
        assert eval campus_fotos_reais(("janelas", "sombra", "reflexo")) is None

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

    testcase campus_mesa_mostra_so_os_quadros_feitos_e_grava_a_ordem:
        parameter caso = [(("banco", "corrimao", "sala"), False), (("silencio", "cadeiras", "cartaz"), True), (("janelas", "sombra", "reflexo"), False)]
        $ rw_pcv_quadros, persistent.texto_maior = caso
        run Function(favor_iniciar, "campus_avesso")
        $ favor_escolher("campus_avesso", "quadros", rw_pcv_quadros)
        $ rw_pcv_etapa = "selecionar"
        run Jump("rw_pcv_campus")
        advance until screen "campus_mesa_quadros"
        assert eval cg_ativa == "favor_campus_avesso"
        assert eval renpy.get_screen("campus_mesa_quadros").scope["quadros"] == rw_pcv_quadros
        assert eval all(renpy.get_widget("campus_mesa_quadros", "campus_cartao_" + q) is not None for q in rw_pcv_quadros)
        screenshot rw_insp.cap("pcv_campus_mesa_" + rw_pcv_quadros[0], persistent.texto_maior)
        advance until screen "favor_folha"
        assert eval not renpy.get_screen("campus_mesa_quadros")
        assert eval rw_pcv_imagem("favor_folha") == campus_fotos_reais(rw_pcv_quadros)
        assert eval [str(c) for c, _t in renpy.get_screen("favor_folha").scope["cartoes"]] == [str(FAVOR_CAMPUS_QUADROS[q][0]) for q in rw_pcv_quadros]
        # As mesmas três ordens de antes.
        assert eval [o[0] for o in renpy.get_screen("favor_folha").scope["opcoes"]] == [rw_pcv_quadros, (rw_pcv_quadros[1], rw_pcv_quadros[0], rw_pcv_quadros[2]), (rw_pcv_quadros[2], rw_pcv_quadros[1], rw_pcv_quadros[0])]
        click id "favor_opcao_1"
        click id "favor_confirmar"
        advance until screen "choice"
        assert eval favor_historia_valor("campus_avesso", "ordem") == (rw_pcv_quadros[1], rw_pcv_quadros[0], rw_pcv_quadros[2])
        click "Mural do campus"
        advance until "Fim do Campus visual."
        assert eval favor_historia_valor("campus_avesso", "destino") == "mural"
        assert eval rw_pcv_retorno is True

    testcase campus_voltar_da_folha_nao_grava_ordem:
        run Function(favor_iniciar, "campus_avesso")
        $ favor_escolher("campus_avesso", "quadros", ("banco", "corrimao", "sala"))
        $ rw_pcv_etapa = "selecionar"
        run Jump("rw_pcv_campus")
        advance until screen "favor_folha"
        click id "favor_opcao_2"
        click id "favor_voltar"
        advance until "Fim do Campus visual."
        assert eval rw_pcv_retorno is False
        assert eval favor_historia_valor("campus_avesso", "ordem") is None
        assert eval not renpy.get_screen("campus_mesa_quadros")
        assert eval cg_ativa is None
