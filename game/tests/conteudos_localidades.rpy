# Opt-in: execução pelo integrador, junto ao SDK compartilhado.
testsuite conteudos_localidades:
    enabled False

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ localidades_conteudo_limpar()
        $ favores_dados = {}
        $ favores_aceitos = {}
        $ favores_itens = {}

    after testcase:
        $ localidades_conteudo_limpar()

    testcase cartaz_nao_antecipa_autorizacao:
        $ favores_dados = {"cineclube": {"escolhas": {"formato": "comentada"}, "etapas": {"preparar": {}}, "concluido": False, "resultado": None, "itens": [], "acesso_semana": None}}
        assert eval "pendente" in localidades_conteudo("foyer", "retorno")["cartoes"][1][1]
        assert eval localidades_conteudo("foyer", "retorno")["imagem"] is None
        $ favor_escolher("cineclube", "trecho_autorizado", True)
        assert eval localidades_conteudo("foyer", "retorno")["imagem"].endswith("cine_cartaz_corrigido.png")
        assert eval "18" not in str(localidades_conteudo("foyer", "retorno")["cartoes"])

    testcase roda_nao_e_filme_longo:
        $ favor_escolher("cineclube", "formato", "roda")
        assert eval localidades_conteudo("foyer", "preparar")["imagem"].endswith("cine_cartaz_roda.png")
        assert eval "não foi recebida" in str(localidades_conteudo("foyer", "preparar")["cartoes"])

    testcase peca_so_depois_do_aceite_e_revisao:
        assert eval localidades_conteudo("atelie", "preparar") is None
        $ favores_aceitos = {"concurso_joice": {}}
        assert eval localidades_conteudo("atelie", "preparar")["imagem"].endswith("peca_cadeira_original.png")
        assert eval localidades_conteudo("atelie", "confirmar")["imagem"].endswith("peca_cadeira_simplificada.png")
        assert eval localidades_conteudo("atelie", "continuidade")["imagem"].endswith("amostra_tecido.png")

    testcase pontes_nao_confirma_tarde_nem_participacao:
        $ favores_aceitos = {"voluntariado": {}}
        $ favor_escolher("voluntariado", "plano", "turnos")
        assert eval "pendente" in str(localidades_conteudo("pontes", "preparar")["cartoes"])
        assert eval localidades_conteudo("pontes", "preparar")["imagem"].endswith("pontes_arranjo_dois_turnos.png")
        assert eval "Não registra oficina realizada" in str(localidades_conteudo("pontes", "preparar")["cartoes"])
        assert eval localidades_conteudo("pontes", "continuidade") is None
        $ favor_escolher("voluntariado", "tarde", "adiada")
        assert eval "não houve" in str(localidades_conteudo("pontes", "retorno")["cartoes"])

    testcase consulta_nao_grava_progresso:
        $ rw_conteudos_antes = repr((favores_dados, favores_aceitos, favores_itens))
        $ rw_conteudos_leituras = [localidades_conteudo(local, "preparar") for local in ("foyer", "atelie", "pontes")]
        assert eval repr((favores_dados, favores_aceitos, favores_itens)) == rw_conteudos_antes
        assert eval localidades_conteudo("desconhecido", "preparar") is None
        assert eval localidades_conteudo("coworking", "inventado") is None

    testcase troca_e_limpeza_idempotentes:
        $ localidades_conteudo_mostrar("coworking", "metricas")
        pause 0.1
        assert screen "conteudos_localidades"
        $ localidades_conteudo_mostrar("foyer", "preparar")
        $ renpy.restart_interaction()
        pause 0.1
        assert eval renpy.get_screen("conteudos_localidades").scope["local"] == "foyer"
        $ localidades_conteudo_limpar()
        $ localidades_conteudo_limpar()
        pause 0.1
        assert not screen "conteudos_localidades"

    testcase demonstracao_usa_snapshot_existente:
        assert eval localidades_conteudo("coworking", "demonstracao")["consulta"] == "produto"
        assert eval localidades_conteudo("coworking", "kanban")["consulta"] == "quadro"
        assert eval localidades_conteudo("coworking", "lancamento")["cartoes"][0][1] == "1.0 · quarta"

    testcase tela_fisica_segue_escolhas_do_quadro:
        $ chosen_job = "startup"
        $ planejamentos = {"st_plano": {"selecionados": [0]}}
        $ rw_quadro_primeiro = coworking_tela_resumo("kanban")
        $ planejamentos = {"st_plano": {"selecionados": [1]}}
        assert eval coworking_tela_resumo("kanban") != rw_quadro_primeiro
        assert eval __(ST_PLANO_ITENS[1]) in coworking_tela_resumo("kanban").split("Fora deste ciclo")[0]
        assert eval localidades_conteudo("coworking", "lancamento")["consulta"] == "quadro"

    testcase demonstracao_preserva_copia_incorporada:
        $ chosen_job = "startup"
        $ st_gastos_iniciar()
        $ projeto_publicar("startup")
        $ rw_demo_texto = coworking_tela_resumo("demonstracao")
        assert eval "Total da amostra" in rw_demo_texto
        $ st_interface_ordem = list(reversed(st_interface_ordem))
        assert eval coworking_tela_resumo("demonstracao") == rw_demo_texto
        $ projeto_publicar("startup")
        assert eval coworking_tela_resumo("demonstracao") != rw_demo_texto

label rw_conteudos_localidades_cena:
    $ renpy.scene()
    $ renpy.show("bg " + rw_cl_bg)
    $ localidades_conteudo_mostrar(rw_cl_local, rw_cl_etapa)
    $ _return = "consulta_preserva_retorno"
    "Material da cena disponível para consulta."
    $ localidades_conteudo_limpar()
    "Consulta encerrada."
    return

testsuite conteudos_localidades_visual:
    enabled False

    setup:
        $ _test.timeout = 20
        $ renpy._rw_cl_prefs = (persistent.texto_maior, _preferences.text_cps)

    teardown:
        $ persistent.texto_maior, _preferences.text_cps = renpy._rw_cl_prefs
        $ del renpy._rw_cl_prefs
        $ _test.timeout = 45

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ cg_retirar(False, False)
        $ _preferences.text_cps = 0
        $ hud_avisos_limpar()
        $ renpy.set_physical_size((1920, 1080))
        $ favores_dados = {}
        $ favores_aceitos = {"concurso_joice": {}, "voluntariado": {}}
        $ favores_itens = {}
        $ favor_escolher("cineclube", "formato", "curta")
        $ favor_escolher("voluntariado", "plano", "menor")

    after testcase:
        $ localidades_conteudo_limpar()

    testcase consulta_permanece_com_personagem:
        $ rw_cl_local, rw_cl_etapa, rw_cl_bg = "foyer", "preparar", "favor_cine_foyer"
        run Jump("rw_conteudos_localidades_cena")
        advance until "Material da cena"
        assert eval renpy.get_widget("conteudos_localidades", "localidades_consultar") is not None
        $ renpy.show("st_mentora")
        $ renpy.restart_interaction()
        pause 0.1
        assert eval renpy.get_widget("conteudos_localidades", "localidades_consultar") is not None
        click id "localidades_consultar"
        pause until screen "favor_folha"
        keysym "K_ESCAPE"
        pause until screen "say"
        $ renpy.hide("st_mentora")
        $ renpy.restart_interaction()
        pause 0.1
        assert eval renpy.get_widget("conteudos_localidades", "localidades_consultar") is not None

    testcase proposta_pontes_nao_e_oficina_realizada:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_cl_local, rw_cl_etapa, rw_cl_bg = "pontes", "preparar", "favor_pontes_sala_janela"
        $ favor_escolher("voluntariado", "plano", "turnos")
        $ rw_cl_estado = repr((favores_dados, favores_aceitos, favores_itens))
        run Jump("rw_conteudos_localidades_cena")
        advance until "Material da cena"
        click id "localidades_consultar"
        pause until screen "favor_folha"
        assert eval renpy.get_screen("favor_folha").scope["imagem"].endswith("pontes_arranjo_dois_turnos.png")
        assert eval "Não registra oficina realizada" in str(localidades_conteudo("pontes", "preparar")["cartoes"])
        pause .2
        $ renpy.screenshot("X:/dev-tmp/requirements-whisper/localidades-final/pontes_proposta_%s.png" % maior)
        keysym "K_ESCAPE"
        pause until screen "say"
        assert eval _return == "consulta_preserva_retorno"
        assert eval repr((favores_dados, favores_aceitos, favores_itens)) == rw_cl_estado

    testcase seis_bases_e_leitura:
        parameter caso = [("foyer", "preparar", "favor_cine_foyer"), ("atelie", "preparar", "favor_mercado_atelie"), ("pontes", "preparar", "favor_pontes_sala_fazer")]
        parameter noite = [False, True]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_cl_local, rw_cl_etapa = caso[0], caso[1]
        $ rw_cl_bg = caso[2] + ("_noite" if noite else "")
        $ set_time(19 if noite else 11, 0)
        run Jump("rw_conteudos_localidades_cena")
        advance until "Material da cena"
        pause 0.2
        assert eval renpy.get_widget("conteudos_localidades", "localidades_consultar") is not None
        screenshot rw_insp.cap("conteudo_" + rw_cl_bg, maior)
        click id "localidades_consultar"
        pause until screen "favor_folha"
        screenshot rw_insp.cap("leitura_" + rw_cl_bg, maior)
        keysym "K_ESCAPE"
        pause until screen "say"
        assert eval _return == "consulta_preserva_retorno"
        advance until "Consulta encerrada"
        assert not screen "conteudos_localidades"

    testcase peca_sem_posicao_continua_consultavel:
        $ im_semana_atual = 7
        $ im_local = "favor_mercado_atelie"
        assert eval next(o for o in favor_objetos_visiveis(im_local) if o["id"] == "peca")["pos"] is None
        run Show("favor_explorar", sala="favor_mercado_atelie")
        pause until screen "favor_explorar"
        click id "favor_lista_peca"
        assert eval renpy.get_screen("favor_explorar").scope["selecionado"] == "peca"
        screenshot rw_insp.cap("atelie_peca_lista_sem_colagem", persistent.texto_maior)
        run Hide("favor_explorar")
