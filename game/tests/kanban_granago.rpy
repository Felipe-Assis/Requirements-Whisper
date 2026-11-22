# Quadro do ciclo do GranaGo (st_15, semana 5): mover cartões, lotação, post-it
# da Bia, ensaio no celular sobre cópia da amostra e revisão com o plano anterior.
# Capturas antes/depois ficam fora do repositório (RW_INSPECAO_DIR/RW_INSPECAO_FASE).

init python:
    def rw_kg_estado():
        return (deepcopy(dict(store.planejamentos)), deepcopy(store.st_oficina_gastos),
                dict(store.aprendizagem), set(store.aprendizagem_apoios))

    def rw_kg_texto(widget_id, tela="planejamento_quadro"):
        w = renpy.get_widget(tela, widget_id)
        return w.text[0] if w is not None else None

label rw_kg_plano:
    call atividade_planejamento("st_plano", ST_PLANO_ITENS, ST_PLANO_NECESSARIOS, 2, retomar=rw_kg_retomar)
    "Plano do quadro fechado."
    return

label rw_kg_ensaio:
    call st_kanban_ensaio_bia(rw_kg_sel)
    "Ensaio encerrado."
    return

label rw_kg_pulo:
    $ config.skipping = "slow"
    call st_kanban_ensaio_bia(rw_kg_sel)
    $ config.skipping = None
    "Ensaio encerrado."
    return

testsuite kanban_granago:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 60
            renpy._rw_kg_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions, _preferences.skip_unseen)
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"
        $ rw_kg_retomar = False
        $ rw_kg_sel = [2, 3]

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions, _preferences.skip_unseen = renpy._rw_kg_prefs
            del renpy._rw_kg_prefs
            config.skipping = None

    testcase mover_por_toque_e_teclado:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_kg_plano")
        advance until screen "planejamento_quadro"
        assert eval rw_kg_texto("st_kanban_lotacao") == __("0 de 2 vagas")
        # Teclado: foco no cartão e Enter move. O ponteiro sai de cima dos botões.
        click pos (5, 5)
        pause 0.1
        run Function(renpy.set_focus, "planejamento_quadro", "planejamento_item_0")
        pause 0.1
        keysym "K_RETURN"
        pause until eval planejamento_sel == [0]
        assert eval rw_kg_texto("st_kanban_lotacao") == __("1 de 2 vagas")
        assert eval __("entrou na vaga 1") in rw_kg_texto("st_kanban_aviso")
        click id "planejamento_item_2"
        pause until eval planejamento_sel == [0, 2]
        assert eval __("ciclo cheio") in rw_kg_texto("st_kanban_lotacao")
        # Sem vaga: o terceiro cartão fica insensível e diz por quê.
        assert eval not renpy.get_widget("planejamento_quadro", "planejamento_item_1").is_sensitive()
        assert eval not renpy.get_widget("planejamento_quadro", "planejamento_item_3").is_sensitive()
        click id "planejamento_item_0"
        pause until eval planejamento_sel == [2]
        assert eval __("voltou para A decidir") in rw_kg_texto("st_kanban_aviso")
        click id "planejamento_item_1"
        pause until eval planejamento_sel == [2, 1]
        click id "planejamento_conferir"
        pause until eval renpy.get_screen("planejamento_quadro").scope.get("conferido")
        assert eval planejamentos["st_plano"]["primeira_cobertura"] == 1
        click id "planejamento_concluir"
        advance until "Plano do quadro fechado."

    testcase postit_nao_conta_como_apoio:
        $ rw_kg_apoios = set(aprendizagem_apoios)
        run Jump("rw_kg_plano")
        advance until screen "planejamento_quadro"
        click id "st_kanban_postit"
        pause until eval renpy.get_widget("planejamento_quadro", "st_kanban_postit_texto") is not None
        assert eval "almoço repetido" in rw_kg_texto("st_kanban_postit_texto")
        assert eval set(aprendizagem_apoios) == rw_kg_apoios and planejamento_sel == []
        keysym "K_ESCAPE"
        pause until eval renpy.get_widget("planejamento_quadro", "st_kanban_postit_texto") is None
        assert screen "planejamento_quadro"
        assert eval not renpy.context()._menu
        click id "planejamento_item_0"
        click id "planejamento_item_1"
        click id "planejamento_conferir"
        pause until eval renpy.get_screen("planejamento_quadro").scope.get("conferido")
        assert eval planejamentos["st_plano"]["primeira_com_apoio"] is False
        assert eval planejamentos["st_plano"]["primeira_cobertura"] == 2
        click id "planejamento_concluir"
        advance until "Plano do quadro fechado."

    testcase orientacao_continua_contando_apoio:
        run Jump("rw_kg_plano")
        advance until screen "planejamento_quadro"
        click id "planejamento_resolver"
        pause until eval "st_d15_plano" in aprendizagem_apoios
        assert eval planejamento_sel == []
        click id "planejamento_item_0"
        click id "planejamento_item_1"
        click id "planejamento_conferir"
        pause until eval renpy.get_screen("planejamento_quadro").scope.get("conferido")
        assert eval planejamentos["st_plano"]["primeira_com_apoio"] is True
        click id "planejamento_concluir"
        advance until "Plano do quadro fechado."

    testcase ensaio_mostra_o_sintoma_de_cada_plano:
        parameter caso = [([2, 3], "sem_excluir", "R$ 100,00"), ([1, 2], "sem_confirmar", "R$ 80,00"), ([0, 3], "sem_recalculo", "R$ 100,00")]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ st_gastos_iniciar()
        $ rw_kg_sel = caso[0]
        $ rw_kg_antes = rw_kg_estado()
        run Jump("rw_kg_ensaio")
        pause until screen "st_kanban_ensaio_bia"
        assert eval renpy.get_screen("st_kanban_ensaio_bia").scope["ensaio"]["modo"] == caso[1]
        assert eval rw_kg_texto("st_kanban_ensaio_total", "st_kanban_ensaio_bia") == "R$ 100,00"
        click id "st_kanban_ensaio_linha"
        if eval caso[1] != "sem_excluir":
            click id "st_kanban_ensaio_excluir"
        if eval caso[1] == "sem_recalculo":
            click id "st_kanban_ensaio_cancelar"
            assert eval len(renpy.get_screen("st_kanban_ensaio_bia").scope["ensaio"]["linhas"]) == 4
            click id "st_kanban_ensaio_excluir"
            click id "st_kanban_ensaio_confirmar"
        pause until eval renpy.get_screen("st_kanban_ensaio_bia").scope["ensaio"]["fim"] == caso[1]
        assert eval rw_kg_texto("st_kanban_ensaio_total", "st_kanban_ensaio_bia") == caso[2]
        assert eval rw_kg_texto("st_kanban_ensaio_tarja", "st_kanban_ensaio_bia") == st_kanban_ensaio_tarja({"fim": caso[1]})
        screenshot rw_insp.cap("kg_teste_ensaio_" + caso[1], maior)
        assert eval rw_kg_estado() == rw_kg_antes
        click id "st_kanban_ensaio_fechar"
        advance until "Ensaio encerrado."
        assert eval rw_kg_estado() == rw_kg_antes

    testcase pular_ensaio_mostra_o_resultado:
        parameter caso = [[2, 3], [1, 2], [0, 3]]
        $ rw_kg_sel = caso
        run Jump("rw_kg_ensaio")
        pause until screen "st_kanban_ensaio_bia"
        click id "st_kanban_ensaio_pular"
        pause until eval renpy.get_screen("st_kanban_ensaio_bia").scope["ensaio"]["fim"] == st_kanban_ensaio_modo(caso)
        click id "st_kanban_ensaio_fechar"
        advance until "Ensaio encerrado."

    testcase avanco_rapido_narra_sem_abrir_o_celular:
        $ _preferences.skip_unseen = False
        $ rw_kg_sel = [1, 2]
        run Jump("rw_kg_pulo")
        pause until "No ensaio"
        assert not screen "st_kanban_ensaio_bia"
        advance until "Ensaio encerrado."

    testcase retomar_reabre_o_plano_da_tentativa:
        parameter caso = [(True, [2, 3], [2, 3]), (False, [2, 3], []), (True, [0, 0], []), (True, [0, 9], []), (True, [0, 1, 2], [])]
        $ planejamentos["st_plano"] = {"selecionados": caso[1], "cobertura": 0, "total": 2, "primeira_cobertura": 0, "primeira_com_apoio": False}
        $ rw_kg_retomar = caso[0]
        run Jump("rw_kg_plano")
        advance until screen "planejamento_quadro"
        assert eval planejamento_sel == caso[2]
        assert eval planejamentos["st_plano"]["primeira_cobertura"] == 0

    testcase quadro_e_celular_apos_load:
        run Jump("rw_kg_plano")
        advance until screen "planejamento_quadro"
        click id "planejamento_item_3"
        pause until eval planejamento_sel == [3]
        run FileSave("rw_kg_quadro", confirm=False)
        pause 0.3
        click id "planejamento_item_0"
        pause until eval planejamento_sel == [3, 0]
        run FileLoad("rw_kg_quadro", confirm=False)
        pause until screen "planejamento_quadro"
        pause until eval planejamento_sel == [3]
        assert eval rw_kg_texto("st_kanban_lotacao") == __("1 de 2 vagas")
        $ rw_kg_sel = [0, 3]
        run Jump("rw_kg_ensaio")
        pause until screen "st_kanban_ensaio_bia"
        click id "st_kanban_ensaio_linha"
        pause until eval renpy.get_screen("st_kanban_ensaio_bia").scope["ensaio"]["aberta"]
        run FileSave("rw_kg_celular", confirm=False)
        pause 0.3
        run FileLoad("rw_kg_celular", confirm=False)
        pause until screen "st_kanban_ensaio_bia"
        assert eval not renpy.get_screen("st_kanban_ensaio_bia").scope["ensaio"]["aberta"]
        click id "st_kanban_ensaio_pular"
        click id "st_kanban_ensaio_fechar"
        advance until "Ensaio encerrado."

    testcase cena_revisa_com_o_plano_anterior:
        $ planejamentos.pop("st_plano", None)
        run Jump("st_15_gestao")
        advance until screen "st_kanban_previa"
        assert eval renpy.get_screen("st_kanban_previa").scope["foco"] == "fazendo"
        advance until "de onde veio cada um"
        assert not screen "st_kanban_previa"
        assert eval renpy.showing("st_qualidade")
        advance until eval renpy.get_screen("st_kanban_previa") and renpy.get_screen("st_kanban_previa").scope["foco"] == "origem"
        assert eval not renpy.showing("st_qualidade")
        advance until screen "planejamento_quadro"
        assert not screen "st_kanban_previa"
        click id "planejamento_item_2"
        click id "planejamento_item_3"
        click id "planejamento_conferir"
        pause until eval renpy.get_screen("planejamento_quadro").scope.get("conferido")
        click id "planejamento_concluir"
        advance until screen "st_kanban_ensaio_bia"
        assert eval renpy.get_screen("st_kanban_ensaio_bia").scope["ensaio"]["modo"] == "sem_excluir"
        click id "st_kanban_ensaio_linha"
        click id "st_kanban_ensaio_fechar"
        advance until screen "choice"
        click "Refaço o plano com os dois itens que a Bia confirmou como necessidade."
        advance until screen "planejamento_quadro"
        assert eval planejamento_sel == [2, 3]
        click id "planejamento_item_2"
        pause until eval planejamento_sel == [3]
        click id "planejamento_item_0"
        pause until eval planejamento_sel == [3, 0]
        click id "planejamento_item_3"
        click id "planejamento_item_1"
        pause until eval sorted(planejamento_sel) == [0, 1]
        click id "planejamento_conferir"
        pause until eval renpy.get_screen("planejamento_quadro").scope.get("conferido")
        click id "planejamento_concluir"
        advance until screen "choice"
        assert eval st_plano_cobertura == 2 and st_plano_primeira_cobertura == 0
        assert eval planejamentos["st_plano"]["primeira_cobertura"] == 0
        assert eval aprendizagem.get("st_d15_plano") is False
        assert not screen "st_kanban_ensaio_bia"


testsuite kanban_granago_capturas:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 60
            renpy._rw_kg_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ player_name = "Ana"
        $ player_gender = "Feminino"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_kg_prefs
            del renpy._rw_kg_prefs

    testcase manha_e_quadro:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "startup"
        $ planejamentos.pop("st_plano", None)
        run Jump("st_15_gestao")
        advance until "Esse é o quadro de hoje."
        pause 0.4
        screenshot rw_insp.cap("kg_manha_1", maior)
        advance
        pause 0.4
        screenshot rw_insp.cap("kg_manha_2", maior)
        advance until "cabem dois"
        pause 0.4
        screenshot rw_insp.cap("kg_manha_vagas", maior)
        advance until "de onde veio cada um"
        pause 0.4
        screenshot rw_insp.cap("kg_manha_lorena", maior)
        advance until "monta o plano"
        pause 0.4
        screenshot rw_insp.cap("kg_manha_origem", maior)
        advance until screen "planejamento_quadro"
        pause 0.4
        screenshot rw_insp.cap("kg_quadro_vazio", maior)
        click id "st_kanban_postit"
        pause 0.4
        screenshot rw_insp.cap("kg_quadro_postit", maior)
        keysym "K_ESCAPE"
        click id "planejamento_item_2"
        pause until eval planejamento_sel == [2]
        pause 0.4
        screenshot rw_insp.cap("kg_quadro_um", maior)
        click id "planejamento_item_3"
        pause until eval planejamento_sel == [2, 3]
        pause 0.4
        screenshot rw_insp.cap("kg_quadro_cheio", maior)
        click id "planejamento_conferir"
        pause until eval renpy.get_screen("planejamento_quadro").scope.get("conferido")
        pause 0.4
        screenshot rw_insp.cap("kg_quadro_conferido", maior)
        click id "planejamento_concluir"
        advance until screen "st_kanban_ensaio_bia"
        pause 0.4
        screenshot rw_insp.cap("kg_ensaio_inicio", maior)
        click id "st_kanban_ensaio_linha"
        pause 0.4
        screenshot rw_insp.cap("kg_ensaio_fim", maior)
        click id "st_kanban_ensaio_fechar"
        advance until "Égua"
        pause 0.4
        screenshot rw_insp.cap("kg_bia_fala", maior)
        advance until screen "choice"
        click "Refaço o plano com os dois itens que a Bia confirmou como necessidade."
        advance until screen "planejamento_quadro"
        pause 0.4
        screenshot rw_insp.cap("kg_quadro_retomado", maior)

    testcase ensaio_confirmacao:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "startup"
        $ rw_kg_sel = [0, 3]
        run Jump("rw_kg_ensaio")
        pause until screen "st_kanban_ensaio_bia"
        click id "st_kanban_ensaio_linha"
        click id "st_kanban_ensaio_excluir"
        pause 0.4
        screenshot rw_insp.cap("kg_ensaio_pergunta", maior)
        click id "st_kanban_ensaio_confirmar"
        pause 0.4
        screenshot rw_insp.cap("kg_ensaio_sem_recalculo", maior)
