# Defeitos D1, D2, D5, D6 e D8 da evolução e o nome do GranaGo no tocador.
# evo_defeitos confere as regras e os textos. evo_defeitos_capturas só roda pelo nome:
#   $env:RW_INSPECAO_DIR = "X:/dev-tmp/requirements-whisper/<tarefa>/capturas"

init python in rw_evo_def:
    import store

    # As 21 decisões que uma partida da Saúde registra: 18 começam por "saude" e 3 por "sa_".
    SAUDE = (
        "saude_d6_abertura", "saude_d6_ambiguidade", "saude_amb_historico_marcar", "saude_amb_historico_rapida",
        "saude_amb_historico_simples", "saude_amb_historico_necessario", "saude_d7_carga_tabagica",
        "saude_d7_desempenho", "saude_d7_tela_verde", "saude_d12_had", "saude_d12_substancias",
        "saude_d12_fagerstrom", "saude_d12_desempenho", "saude_negociacao_escopo", "saude_plano",
        "saude_d18_recusa", "saude_rast_acesso_ligacoes", "saude_rast_acesso_lacuna",
        "sa_ia_ok_hoje", "sa_ia_ok_requisito", "sa_ia_conferir")

    def contagem(rota):
        """(sem apoio, com apoio) no painel da entrega e no desfecho."""
        painel = store.projeto_aprendizagem(rota)
        return (painel["sem_apoio"], painel["com_apoio"]), tuple(len(x) for x in store.finais_decisoes(rota))

    def opcoes():
        menu = renpy.get_screen("choice")
        # A legenda chega à tela com [variáveis] por trocar.
        return [renpy.substitute(i.caption) for i in menu.scope["items"]] if menu else []


label rw_evo_convite(favor_id):
    "Um convite chega na conversa."
    call favor_historia_convite(favor_id)
    $ rw_evo_retorno = _return
    "Fim do convite de teste."
    return

label rw_evo_painel:
    call screen projeto_painel(em_cena=True)
    "Fim do painel de teste."
    return


testsuite evo_defeitos:
    setup:
        $ renpy._rw_evo_timeout = _test.timeout
        $ _test.timeout = 30

    teardown:
        $ _test.timeout = renpy._rw_evo_timeout
        $ del renpy._rw_evo_timeout

    before testcase:
        python hide:
            renpy._rw_evo_prefs = (persistent.im_pular, persistent.im_mapa_lista, _preferences.text_cps)
            persistent.im_pular = persistent.im_mapa_lista = False
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False)
        run Hide("quarto_ambiente")

    after testcase:
        run Hide("favor_aceito_aviso")
        python hide:
            persistent.im_pular, persistent.im_mapa_lista, _preferences.text_cps = renpy._rw_evo_prefs
            del renpy._rw_evo_prefs

    testcase d1_sem_entrega_nao_conta_zero_casos:
        $ chosen_job = "saude"
        $ rw_fecho = sa_evo_fechamento()
        assert eval rw_fecho["total"] == 0
        assert eval rw_fecho["pendencia"] == "O cadastro ficou fora da demonstração."
        assert eval "os casos de cadastro" in rw_fecho["proxima"]
        assert eval not any(c.isdigit() for c in rw_fecho["evidencia"] + rw_fecho["pendencia"] + rw_fecho["proxima"])

    testcase d1_com_entrega_continua_dizendo_o_total:
        $ chosen_job = "saude"
        $ sa_cadastro_aberta = True
        $ sa_cadastro_ordem = ["validar", "duplicidade", "gravar"]
        $ sa_cadastro_ensaiar("nome_ausente")
        $ projeto_publicar("saude")
        assert eval "1 de 5" in sa_evo_fechamento()["evidencia"]

    testcase d2_painel_e_desfecho_contam_as_mesmas_decisoes:
        $ chosen_job = "saude"
        assert eval len(set(rw_evo_def.SAUDE)) == 21
        # As das outras rotas ficam de fora nos dois lugares.
        $ aprendizagem = {d: i % 3 != 0 for i, d in enumerate(rw_evo_def.SAUDE)}
        $ aprendizagem.update({"st_d02_mvp": True, "co_ok_teste": False})
        assert eval rw_evo_def.contagem("saude") == ((14, 7), (14, 7))
        assert eval rw_evo_def.contagem("startup") == ((1, 0), (1, 0))
        assert eval rw_evo_def.contagem("corporativo") == ((0, 1), (0, 1))
        # A nota não usa a contagem do painel: 14 acertos e 1 revisão, no teto de 15 decisões.
        assert eval abs(finais_pontos("saude")["decisoes"] - 25 * 14.7 / 15) < 1e-9
        $ aprendizagem = {d: True for d in rw_evo_def.SAUDE[-5:]}
        assert eval rw_evo_def.contagem("saude") == ((5, 0), (5, 0))
        assert eval abs(finais_pontos("saude")["decisoes"] - 25 * 5 / 15.0) < 1e-9

    testcase d5_a_fala_aponta_a_energia_do_mapa:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        run Call("im_intermissao", 1)
        pause until screen "im_abertura_cartao"
        click id "im_abrir_mapa" until not screen "im_abertura_cartao"
        advance until "No mapa, a energia aparece ao lado do relógio."
        assert not screen "im_mapa"
        advance until screen "im_mapa"
        assert eval any(t.startswith("Energia") for t in rw_ft_textos_tela("im_mapa"))

    testcase d6_o_menu_diz_qual_favor:
        # Dois convites comuns e um que guarda surpresas para as próximas etapas.
        parameter favor_id = ["jantar", "feira", "pagina_joice"]
        $ rw_evo_retorno = None
        run Call("rw_evo_convite", favor_id)
        advance until screen "choice"
        assert eval rw_evo_def.opcoes()[0] == "Aceitar este favor: " + __(FAVORES[favor_id]["titulo"])
        assert eval not any(__(e["titulo"]) in rw_evo_def.opcoes()[0] for e in FAVORES_HISTORIAS[favor_id]["etapas"])
        click "Aceitar este favor"
        advance until "Fim do convite de teste."
        assert eval rw_evo_retorno is True and list(favores_aceitos) == [favor_id]

    testcase d8_convite_da_saude_usa_o_predio_do_mapa:
        $ rw_vaga = portal_vaga("saude")
        assert eval __(rw_vaga["convite_local"]) == __(MAPA_LUGARES["predio_projeto"]["nome"])
        assert eval MAPA_LUGARES["predio_projeto"]["rotulo"].lower() in portal_convite_texto("saude")
        assert eval "Instituto" not in rw_vaga["convite_local"] and "Instituto" in MAPA_LUGARES["instituto"]["nome"]

    testcase tocador_chama_o_produto_de_granago:
        assert eval rw_player_title("startup") == "GranaGo"
        assert eval rw_player_linha("startup") == "Tema do GranaGo, entre o coworking e o terraço."
        assert eval not any("Trocado" in t for t in list(RW_PLAYER_TITLES.values()) + [f["linha"] for f in RW_PLAYER_FAMILIAS.values()])


testsuite evo_defeitos_capturas:
    enabled False

    setup:
        $ renpy._rw_evo_timeout = _test.timeout
        $ _test.timeout = 60

    teardown:
        $ _test.timeout = renpy._rw_evo_timeout
        $ del renpy._rw_evo_timeout

    before testcase:
        python hide:
            renpy._rw_evo_prefs = (persistent.im_pular, persistent.im_mapa_lista, persistent.texto_maior, persistent.rw_player_dica_vista, _preferences.text_cps)
            persistent.im_pular = persistent.im_mapa_lista = False
            persistent.rw_player_dica_vista = True
            _preferences.text_cps = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False)
        run Hide("quarto_ambiente")
        $ player_name = "Ana"

    after testcase:
        run Hide("music_player")
        run Hide("favor_aceito_aviso")
        python hide:
            persistent.im_pular, persistent.im_mapa_lista, persistent.texto_maior, persistent.rw_player_dica_vista, _preferences.text_cps = renpy._rw_evo_prefs
            del renpy._rw_evo_prefs

    testcase painel:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "saude"
        $ aprendizagem = {d: i % 3 != 0 for i, d in enumerate(rw_evo_def.SAUDE)}
        run Jump("rw_evo_painel")
        pause until screen "projeto_painel"
        pause 0.4
        screenshot rw_insp.cap("d2_painel", maior)

    testcase energia:
        parameter maior = [False, True]
        parameter rota = ["saude", "startup", "corporativo"]
        $ persistent.texto_maior = maior
        $ chosen_job = rota
        run Call("im_intermissao", 1)
        pause until screen "im_abertura_cartao"
        click id "im_abrir_mapa" until not screen "im_abertura_cartao"
        advance until "a energia aparece"
        pause 0.4
        screenshot rw_insp.cap("d5_fala_" + rota, maior)
        advance until screen "im_mapa"
        pause 0.6
        screenshot rw_insp.cap("d5_mapa_" + rota, maior)

    testcase favor:
        parameter maior = [False, True]
        parameter favor_id = ["jantar", "feira", "pagina_joice"]
        $ persistent.texto_maior = maior
        run Call("rw_evo_convite", favor_id)
        advance until screen "choice"
        pause 0.4
        screenshot rw_insp.cap("d6_favor_" + favor_id, maior)

    testcase portal:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_portal_candidatura_teste")
        pause until screen "portal_vagas"
        click id "portal_detalhes_saude"
        pause 0.4
        screenshot rw_insp.cap("d8_portal", maior)
        click id "portal_candidatar"
        pause 0.4
        screenshot rw_insp.cap("d8_confirmacao", maior)

    testcase convite:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "saude"
        run Jump("rw_convite_teste")
        pause until screen "convite_resposta"
        pause 0.4
        screenshot rw_insp.cap("d8_convite", maior)

    testcase tocador:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_player_owned = True
        $ rw_player_found = ["startup"]
        run Show("music_player")
        pause until screen "music_player"
        pause 0.4
        screenshot rw_insp.cap("tocador_granago", maior)
