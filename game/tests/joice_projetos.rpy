# A visita opcional de Joice a cada projeto, na semana 6 (game/story/joice_projetos.rpy).
default rw_jp = {}

init python:
    def rw_jp_avaliacao():
        """O que a visita não pode tocar: decisões, registros, amizade e final."""
        amizades = {k: getattr(store, k) for k in dir(store) if k.startswith("amizade_")}
        return repr((aprendizagem, registros, amizades, favores_dados, energia_semana))

label rw_joice_projeto:
    $ player_name, chosen_job, joice_conhecida = "Ana", rw_jp["rota"], True
    $ im_semana_atual, joice_encontros = 6, {}
    $ set_time(rw_jp.get("hora", 21), 30)
    scene bg quarto_noite
    "Antes da visita."
    $ rw_jp["antes"] = rw_jp_avaliacao()
    call expression "joice_projeto_" + rw_jp["rota"] from _rw_joice_projeto
    "Depois da visita."
    return

testsuite joice_projetos:
    setup:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        python hide:
            renpy._rw_jp_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.vida_movimento)
        $ _preferences.text_cps = 0
        $ _test.timeout = 25.0

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False, False)
        run Hide("quarto_ambiente")

    teardown:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.vida_movimento = renpy._rw_jp_prefs

    testcase startup_cada_escolha:
        parameter caso = [("A conta de ensaio", "Segurar a ajuda", "ensaio", "perguntar"),
                          ("que já está aberta", "Apontar a última", "davi", "apontar"),
                          ("com o nome escondido", "Perguntar se ela", "usuaria", "opiniao")]
        $ rw_jp = {"rota": "startup"}
        $ rw_jp_conta, rw_jp_ajuda, rw_jp_v1, rw_jp_v2 = caso
        run Jump("rw_joice_projeto")
        advance until screen "choice"
        click "Combinar com ela"
        advance until "Então você é a"
        advance until screen "choice"
        assert eval not disponivel_st_mobile and not disponivel_joice and disponivel_st_mentora
        click expression rw_jp_conta
        advance until screen "choice"
        assert eval plano_nome() == "startup_coworking_chegada"
        click expression rw_jp_ajuda
        # Os três caminhos chegam ao mesmo achado.
        advance until eval "Quem não acha a categoria" in (_last_say_what or "")
        advance until "Depois da visita."
        assert eval joice_projetos == {"startup": {"conta": rw_jp_v1, "apoio": rw_jp_v2}}
        assert eval rw_jp_avaliacao() == rw_jp["antes"] and not cam_ativo
        assert eval disponivel_st_mobile and disponivel_joice and not renpy.showing("joice")

    testcase curtas_seguem_ate_o_fim:
        parameter caso = [("saude", "Juntar os dois", "developer_test", 21, "A idade, o bairro", "trocou de telefone"),
                          ("saude", "Juntar os dois", "developer_test", 21, "Daria para trocar", "veio com a neta"),
                          ("corporativo", "Descer para um", "co_solicitante", 15, "O que foi feito", "Quem veste"),
                          ("corporativo", "Descer para um", "co_solicitante", 15, "Quem mexeu", "Quem costurou"),
                          ("corporativo", "Descer para um", "co_solicitante", 18, "Pode testar", "Quem veste")]
        $ rw_jp = {"rota": caso[0], "hora": caso[3]}
        $ rw_jp_aceite, rw_jp_colega, rw_jp_r1, rw_jp_r2 = caso[1], caso[2], caso[4], caso[5]
        run Jump("rw_joice_projeto")
        advance until screen "choice"
        click expression rw_jp_aceite
        advance until eval renpy.showing(rw_jp_colega) and renpy.showing("joice")
        assert eval not getattr(store, "disponivel_" + rw_jp_colega) and not disponivel_joice
        # Duas perguntas são para quem joga.
        advance until screen "choice"
        click expression rw_jp_r1
        advance until screen "choice"
        click expression rw_jp_r2
        advance until "Depois da visita."
        assert eval list(joice_projetos) == [chosen_job] and rw_jp_avaliacao() == rw_jp["antes"]
        assert eval getattr(store, "disponivel_" + rw_jp_colega) and disponivel_joice and not cam_ativo

    testcase recusar_nao_guarda_nada:
        parameter caso = [("startup", "Agradecer e deixar"), ("saude", "Ficar em casa"), ("corporativo", "Deixar para outro")]
        $ rw_jp = {"rota": caso[0]}
        $ rw_jp_recusa = caso[1]
        run Jump("rw_joice_projeto")
        advance until screen "choice"
        click expression rw_jp_recusa
        advance until "Depois da visita."
        assert eval not joice_projetos and rw_jp_avaliacao() == rw_jp["antes"]

    testcase so_com_joice_conhecida:
        $ chosen_job, joice_conhecida = "startup", False
        assert eval not joice_projeto_pode("startup")
        $ joice_conhecida = True
        assert eval joice_projeto_pode("startup")
        $ joice_projeto_guardar("startup", conta="ensaio", apoio="perguntar")
        assert eval not joice_projeto_pode("startup")

    testcase salvar_carregar_e_desfazer:
        parameter caso = [("startup", "Combinar com ela", "Onde é que mora o zíper", "startup_coworking_chegada", "st_mobile"),
                          ("saude", "Juntar os dois", "E o Seu Jó", "cafe_esquina_exterior_dia", "developer_test"),
                          ("corporativo", "Descer para um", "Uma vez foi na escada", "cafe_torre_terreo_noite", "co_solicitante")]
        $ rw_jp = {"rota": caso[0]}
        $ rw_jp_aceite, rw_jp_fala, rw_jp_bg, rw_jp_colega = caso[1:]
        run Jump("rw_joice_projeto")
        advance until screen "choice"
        click expression rw_jp_aceite
        if eval rw_jp["rota"] == "startup":
            advance until screen "choice"
            click "A conta de ensaio"
        else:
            advance until screen "choice"
            click id "choice_opcao_0"
        advance until eval rw_jp_fala in (_last_say_what or "")
        assert eval plano_nome() == rw_jp_bg and renpy.showing("joice") and renpy.showing(rw_jp_colega)
        run FileSave("rw_jp", confirm=False)
        advance
        run FileLoad("rw_jp", confirm=False)
        pause until eval rw_jp_fala in (_last_say_what or "")
        assert eval plano_nome() == rw_jp_bg and renpy.showing("joice") and renpy.showing(rw_jp_colega)
        run Rollback()
        pause until eval rw_jp_fala not in (_last_say_what or "")
        advance until eval rw_jp_fala in (_last_say_what or "")
        assert eval plano_nome() == rw_jp_bg and not joice_projetos

    testcase sem_transicoes_e_texto_maior:
        parameter caso = [("startup", "Combinar com ela"), ("saude", "Juntar os dois"), ("corporativo", "Descer para um")]
        $ persistent.texto_maior, _preferences.transitions, persistent.vida_movimento = True, 0, False
        $ rw_jp = {"rota": caso[0]}
        $ rw_jp_aceite = caso[1]
        run Jump("rw_joice_projeto")
        advance until screen "choice"
        click expression rw_jp_aceite
        if eval rw_jp["rota"] == "startup":
            advance until screen "choice"
            click "A conta de ensaio"
            advance until screen "choice"
            click "Segurar a ajuda"
        else:
            advance until screen "choice"
            click id "choice_opcao_0"
            advance until screen "choice"
            click id "choice_opcao_1"
        advance until "Depois da visita."
        assert eval list(joice_projetos) == [chosen_job]
        $ persistent.texto_maior, _preferences.transitions, persistent.vida_movimento = renpy._rw_jp_prefs[0], renpy._rw_jp_prefs[2], renpy._rw_jp_prefs[3]
