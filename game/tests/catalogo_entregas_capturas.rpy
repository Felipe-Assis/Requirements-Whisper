# Executar somente por nome, com destino e saves isolados no X:.
init python in rw_catalogo_entregas:
    import os

    def captura(nome):
        pasta = os.environ.get("RW_CATALOGO_ENTREGAS_DIR")
        if not pasta:
            raise RuntimeError("Defina RW_CATALOGO_ENTREGAS_DIR para uma pasta exclusiva.")
        return os.path.join(pasta, nome + ".png")

testsuite catalogo_entregas_capturas:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 60
            renpy._rw_ce_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            persistent.texto_maior = False
            _preferences.text_cps = 0
            _preferences.transitions = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ player_name = "Ana"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_ce_prefs
            del renpy._rw_ce_prefs

    testcase favor_interacao:
        $ chosen_job = "saude"
        $ im_semana_atual = 3
        $ im_local = "joice_campus"
        $ favores_aceitos = {}
        run Jump("rw_favor_joice_cena")
        advance until screen "choice"
        click "Continuar a conversa"
        pause until screen "choice"
        assert eval not favores_aceitos
        screenshot rw_catalogo_entregas.captura("favor_escolha")
        click "Oferecer ajuda para anotar os movimentos"
        advance until eval any(a.get("rotulo") == "Favor aceito" for a in hud_fila.itens)
        assert eval list(favores_aceitos) == ["concurso_joice"]
        pause 0.4
        screenshot rw_catalogo_entregas.captura("favor_aceito")

    testcase escrita_evidencia:
        $ chosen_job = "startup"
        run Call("rw_insp_escrita", "rw_catalogo_escrita")
        advance until screen "escrita_input"
        type "A estudante confirma antes de excluir."
        click id "escrita_avancar"
        pause until eval escrita_atual.get("req") == "A estudante confirma antes de excluir."
        type "Cancelar preserva o total."
        click id "escrita_avancar"
        pause until screen "escrita_revisao"
        assert eval escrita_atual.get("crit") == "Cancelar preserva o total."
        assert eval escrita_marcas == [False, False, False, False]
        screenshot rw_catalogo_entregas.captura("escrita_revisao")
        run Show("escrita_evidencias_tela")
        pause until screen "escrita_evidencias_tela"
        type "A estudante"
        click id "evidencia_conferir"
        pause until eval escrita_atual.get("evidencias", {}).get(0) == "A estudante"
        assert eval escrita_marcas == [False, False, False, False]
        screenshot rw_catalogo_entregas.captura("escrita_evidencia")
        click id "evidencia_voltar"
        pause until not screen "escrita_evidencias_tela"
        assert screen "escrita_revisao"
        screenshot rw_catalogo_entregas.captura("escrita_retorno")

    testcase planejamento_e_entrega:
        $ chosen_job = "startup"
        run Jump("rw_insp_plano")
        advance until screen "planejamento_quadro"
        assert eval planejamento_sel == []
        screenshot rw_catalogo_entregas.captura("planejamento_inicio")
        click id "planejamento_item_2"
        click id "planejamento_item_0"
        pause until eval len(planejamento_sel) == 2
        click id "planejamento_conferir"
        pause until eval renpy.get_screen("planejamento_quadro").scope.get("conferido")
        assert eval set(planejamento_sel) == {0, 2}
        screenshot rw_catalogo_entregas.captura("planejamento_conferido")
        click id "planejamento_concluir"
        advance until "Fim da inspeção de planejamento."
        $ st_gastos_iniciar()
        $ st_gastos_patch("confirmar")
        $ st_gastos_ensaiar()
        assert eval projeto_avaliar("startup")["status"] == "nao_avaliado"
        run Show("projeto_painel", em_cena=True, publicar=True)
        pause until screen "projeto_painel"
        screenshot rw_catalogo_entregas.captura("entrega_antes")
        click id "projeto_incorporar"
        assert eval projeto_avaliar("startup")["status"] == "consistente"
        screenshot rw_catalogo_entregas.captura("entrega_incorporada")

    testcase documentos_consulta:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        $ registros = set()
        $ rast_quadros = {}
        $ st_metricas_apresentadas = False
        assert eval not av_documentos_didaticos()
        $ registros.add({"saude":"saude_reg_inspecao", "startup":"st_reg_metricas", "corporativo":"co_reg_transicao"}[rota])
        $ rw_ce_antes = deepcopy((registros, aprendizagem, rast_quadros, projeto_entregas, game_hour, game_minute, energia_diaria))
        $ rw_ce_doc = av_documentos_didaticos()[0]
        run Call("rw_mainquest_documento", documento=rw_ce_doc)
        pause until screen "av_documento_tela"
        assert eval renpy.get_screen("av_documento_tela").scope["documento"]["id"] == rw_ce_doc["id"]
        screenshot rw_catalogo_entregas.captura("documento_" + rota)
        click id "av_documento_voltar"
        pause until screen "say"
        assert eval rw_ce_antes == (registros, aprendizagem, rast_quadros, projeto_entregas, game_hour, game_minute, energia_diaria)
        assert eval notebook_documento(rw_ce_doc["id"]) is not None
