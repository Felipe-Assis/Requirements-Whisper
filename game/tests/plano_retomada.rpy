# Semana 5: a conversa de renegociação (universidade_conversar_plano) já sai de
# atividade_planejamento ao fechar o quadro. Estes casos fixam o contrato nas rotas
# Saúde e Startup, com as mesmas listas de cartões de scene_16 e st_15.
init python:
    # Mesma lista que scene_16_reuniao_gerenciamento passa a atividade_planejamento.
    RW_SAUDE_PLANO_ITENS = [_("Autosave do histórico de saúde"), _("Cálculo automático da escala HAD, com aviso de resposta incompleta"), _("Gráficos 3D animados no painel"), _("Integração com o app Adeus Cigarro")]

    def rw_plano_preparar(rota, ideia="renegociar", preparada=True):
        store.chosen_job = rota
        store.universidade_caderno.clear()
        store.universidade_apoios.clear()
        store.planejamentos.clear()
        store.universidade_caderno[rota] = {"capacidade": {"semana": 1, "modo": "experimentar",
            "ideia": ideia, "experimento": {}, "aplicacao": None}}
        if preparada:
            store.universidade_apoios[rota] = {"capacidade"}

    def rw_plano_estado():
        return (store.game_hour, store.game_minute, dict(store.aprendizagem), getattr(store, "flag_risco", None),
                [round(getattr(store, "amizade_" + cid), 2) for cid in route_team(current_route())])

    def rw_plano_alvo(rota):
        store.rw_plano_pid = "saude_plano" if rota == "saude" else "st_plano"
        store.rw_plano_itens = RW_SAUDE_PLANO_ITENS if rota == "saude" else ST_PLANO_ITENS
        store.planejamentos[store.rw_plano_pid] = {"selecionados": [0, 1], "cobertura": 2, "total": 2, "primeira_cobertura": 2}

label rw_plano_saude:
    call atividade_planejamento("saude_plano", RW_SAUDE_PLANO_ITENS, [0, 1], 2) from _rw_plano_saude
    "Plano fechado."
    return

label rw_plano_startup:
    call atividade_planejamento("st_plano", ST_PLANO_ITENS, ST_PLANO_NECESSARIOS, 2) from _rw_plano_startup
    "Plano fechado."
    return

label rw_plano_conversar_de_novo:
    call universidade_conversar_plano(rw_plano_pid, rw_plano_itens) from _rw_plano_conversar_de_novo
    "Conversa encerrada."
    return

testsuite plano_retomada:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    testcase saude_prepara_renegociar_e_conversa_uma_vez:
        $ rw_plano_preparar("saude")
        $ rw_antes = rw_plano_estado()
        run Jump("rw_plano_saude")
        advance until screen "planejamento_quadro"
        click id "planejamento_item_0"
        pause until eval planejamento_sel == [0]
        keysym "K_PAGEDOWN"
        click id "planejamento_item_2"
        pause until eval planejamento_sel == [0, 2]
        click id "planejamento_conferir"
        pause until eval renpy.get_screen("planejamento_quadro").scope.get("conferido")
        click id "planejamento_concluir"
        advance until screen "choice"
        click "Combinar com a equipe quando retomar “Cálculo automático da escala HAD, com aviso de resposta incompleta”."
        advance until "Plano fechado."
        assert eval universidade_caderno["saude"]["capacidade"]["aplicacao"]["operacao"] == "renegociar"
        assert eval rw_plano_estado() == rw_antes
        $ rw_plano_alvo("saude")
        $ planejamentos["saude_plano"]["selecionados"] = [0, 2]
        run Jump("rw_plano_conversar_de_novo")
        advance until "Conversa encerrada."
        assert not screen "choice"

    testcase saude_seguir_com_o_plano_nao_muda_nada:
        $ rw_plano_preparar("saude")
        run Jump("rw_plano_saude")
        advance until screen "planejamento_quadro"
        click id "planejamento_item_0"
        pause until eval planejamento_sel == [0]
        click id "planejamento_item_1"
        pause until eval planejamento_sel == [0, 1]
        click id "planejamento_conferir"
        pause until eval renpy.get_screen("planejamento_quadro").scope.get("conferido")
        click id "planejamento_concluir"
        advance until screen "choice"
        click "Seguir com o plano atual."
        advance until "Plano fechado."
        assert eval universidade_caderno["saude"]["capacidade"]["aplicacao"] is None
        assert eval planejamentos["saude_plano"]["selecionados"] == [0, 1]

    testcase startup_prepara_renegociar_e_conversa:
        $ rw_plano_preparar("startup")
        $ rw_antes = rw_plano_estado()
        run Jump("rw_plano_startup")
        advance until screen "planejamento_quadro"
        click id "planejamento_item_0"
        pause until eval planejamento_sel == [0]
        click id "planejamento_item_1"
        pause until eval planejamento_sel == [0, 1]
        click id "planejamento_conferir"
        pause until eval renpy.get_screen("planejamento_quadro").scope.get("conferido")
        click id "planejamento_concluir"
        advance until screen "choice"
        click "Combinar com a equipe quando retomar “Medalhas por frequência de uso”."
        advance until "Plano fechado."
        assert eval universidade_caderno["startup"]["capacidade"]["aplicacao"]["operacao"] == "renegociar"
        assert eval rw_plano_estado() == rw_antes

    testcase sem_preparo_a_conversa_nao_aparece:
        parameter rota = ["saude", "startup"]
        $ rw_plano_preparar(rota, preparada=False)
        $ rw_plano_alvo(rota)
        run Jump("rw_plano_conversar_de_novo")
        advance until "Conversa encerrada."
        assert not screen "choice"
        assert eval universidade_caderno[rota]["capacidade"]["aplicacao"] is None

    testcase outra_ideia_da_folha_nao_abre_renegociacao:
        parameter rota = ["saude", "startup"]
        $ rw_plano_preparar(rota, ideia="cortar_escopo")
        $ rw_plano_alvo(rota)
        run Jump("rw_plano_conversar_de_novo")
        advance until "Conversa encerrada."
        assert not screen "choice"

    testcase sem_plano_guardado_nao_inventa_item:
        $ rw_plano_preparar("saude")
        $ rw_plano_pid = "saude_plano"
        $ rw_plano_itens = RW_SAUDE_PLANO_ITENS
        run Jump("rw_plano_conversar_de_novo")
        advance until "Conversa encerrada."
        assert not screen "choice"
