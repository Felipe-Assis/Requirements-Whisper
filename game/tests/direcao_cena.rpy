# Direção de cena (frente E): Demo Day, chamada da doutora, ônibus da
# avaliação da Saúde, toque duplicado de R$ 7 e título do epílogo.
# As capturas só são gravadas quando RW_INSPECAO_DIR está definido:
#   $env:RW_INSPECAO_DIR = "X:/dev-tmp/requirements-whisper/<tarefa>/capturas"
#   $env:RW_INSPECAO_FASE = "depois"

init python:
    import os as _rw_dc_os
    rw_dc_capturar = bool(_rw_dc_os.environ.get("RW_INSPECAO_DIR"))

testsuite direcao_cena:
    before testcase:
        $ renpy._rw_dc_prefs = (persistent.im_pular, persistent.texto_maior, persistent.vida_movimento, _preferences.transitions, _preferences.text_cps, _preferences.get_mute("sfx"))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ persistent.im_pular = True
        $ _preferences.transitions = 0
        $ _preferences.text_cps = 0
        $ player_name = "Ana"

    after testcase:
        $ persistent.im_pular, persistent.texto_maior, persistent.vida_movimento, _preferences.transitions, _preferences.text_cps, rw_dc_mudo = renpy._rw_dc_prefs
        $ _preferences.set_mute("sfx", rw_dc_mudo)

    testcase onibus_dois_toques:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "startup"
        $ im_iniciar(1)
        $ im_encerrar(1)
        $ set_time(17, 0)
        $ rw_dc_antes = (im_feitas["startup"][1]["minutos_usados"], energia_diaria)
        run Call("st_03_casa_sem1")
        advance until screen "st_onibus_salvar"
        assert eval not st_viu_duplicado and (game_hour, game_minute) == (19, 40)
        if eval rw_dc_capturar:
            screenshot rw_insp.cap("e_onibus_1_novo_gasto", maior)
        click id "st_onibus_salvar_botao"
        pause 0.2
        assert eval renpy.get_screen("st_onibus_salvar").scope["toques"] == 1
        if eval rw_dc_capturar:
            screenshot rw_insp.cap("e_onibus_2_sem_sinal", maior)
        click id "st_onibus_salvar_botao"
        pause 0.2
        assert eval renpy.get_screen("st_onibus_salvar").scope["toques"] == 2
        assert eval renpy.get_widget("st_onibus_salvar", "st_onibus_lancamento_1") is not None
        click id "st_onibus_lancamento_1"
        pause 0.2
        assert eval renpy.get_screen("st_onibus_salvar").scope["apontou"]
        if eval rw_dc_capturar:
            screenshot rw_insp.cap("e_onibus_3_par_apontado", maior)
        click id "st_onibus_continuar"
        pause until "Quando o sinal volta"
        assert not screen "st_onibus_salvar"
        advance until "É a avaliação que a Lorena leu"
        keysym "K_RETURN"
        pause until screen "cenario_endereco"
        assert eval st_viu_duplicado and st_incidente_sabado and (game_hour, game_minute) == (19, 40)
        assert eval (im_feitas["startup"][1]["minutos_usados"], energia_diaria) == rw_dc_antes

    testcase onibus_avanco_comum:
        $ chosen_job = "startup"
        $ im_iniciar(1)
        $ im_encerrar(1)
        $ set_time(17, 0)
        run Call("st_03_casa_sem1")
        advance until screen "st_onibus_salvar"
        advance until "Quando o sinal volta"
        assert not screen "st_onibus_salvar"
        advance until "É a avaliação que a Lorena leu"
        assert eval st_viu_duplicado is False
        keysym "K_RETURN"
        pause until screen "cenario_endereco"
        assert eval st_viu_duplicado and st_incidente_sabado

    testcase deploy_chamada_doutora:
        parameter caso = [(True, False), (False, True)]
        $ persistent.vida_movimento = caso[0]
        $ _preferences.set_mute("sfx", caso[1])
        $ chosen_job = "saude"
        run Jump("scene_20_deploy_final")
        advance until screen "choice"
        click "Sim, revisamos e está no Wiki da equipe."
        advance until screen "choice"
        click "Sim, cobertura acima de 85% e sem falhas."
        advance until screen "choice"
        click "Sim, já salvei o backup em nuvem e local."
        advance until screen "choice"
        click "Eu ficaria com o servidor próprio pra ter controle de tudo."
        advance until "Seu celular vibra"
        assert screen "chamada_recebida_aviso"
        assert not screen "mensagem_recebida_aviso"
        assert eval renpy.get_screen("chamada_recebida_aviso").scope["cid"] == "doutora_1"
        assert eval not renpy.get_screen("chamada_recebida_aviso").scope["atendida"]
        if eval rw_dc_capturar:
            screenshot rw_insp.cap("e_chamada_toque_mov%d_mudo%d" % caso)
        advance until "(no viva-voz)"
        assert eval renpy.get_screen("chamada_recebida_aviso").scope["atendida"]
        assert eval retrato_remoto not in (renpy.get_at_list("developer_requirements") or [])
        assert not screen "mensagem_recebida_aviso"
        if eval rw_dc_capturar:
            screenshot rw_insp.cap("e_chamada_atendida_mov%d_mudo%d" % caso)
        advance
        pause 0.2
        assert not screen "chamada_recebida_aviso"

    testcase demo_day_telao_e_despedida:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "startup"
        $ registros.add("st_reg_metricas")
        run Jump("st_18_lancamento")
        advance until screen "choice"
        click id "choice_opcao_2"
        # O plantão, a frase de ajuda e o ponto de ônibus ficam antes da quinta.
        advance until screen "choice"
        click "Me conta passo a passo. Vou repetir aqui."
        advance until screen "st_plantao_repetir"
        click id "app_excluir_AL-18"
        click id "app_cancelar"
        click id "st_plantao_decidir"
        advance until screen "choice"
        click "Corrigir hoje e repetir os mesmos testes."
        advance until screen "st_letra_monta"
        click id "st_letra_mandar"
        advance until screen "st_plantao_bia"
        click id "st_plantao_devolver"
        advance until screen "st_letra_bia"
        click id "st_letra_ficar"
        advance until screen "st_tunel_cafe"
        click id "st_tunel_salvar"
        click id "st_tunel_esperar"
        advance until screen "st_tunel_cafe"
        click id "st_tunel_mostrar"
        advance until "O auditório é pequeno"
        assert eval renpy.showing("bg demo_day_auditorio") and renpy.showing("demoday_slide")
        assert not screen "informacoes_demoday"
        if eval rw_dc_capturar:
            screenshot rw_insp.cap("e_demoday_1_chegada_marca", maior)
        advance until screen "choice"
        click id "choice_opcao_0"
        # O caderno do Vinícius, enquanto a equipe espera a vez.
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until "As luzes baixam"
        if eval rw_dc_capturar:
            screenshot rw_insp.cap("e_demoday_2_luzes", maior)
        advance until "O que importa é quem volta"
        assert screen "informacoes_demoday"
        assert eval renpy.showing("st_ceo") and demoday_palco in (renpy.get_at_list("st_ceo") or [])
        if eval rw_dc_capturar:
            screenshot rw_insp.cap("e_demoday_3_pitch_dados", maior)
        # O painel recebe o toque mesmo com avisos na coluna da esquerda.
        click id "cenario_ler_painel"
        pause 0.2
        if eval rw_dc_capturar:
            screenshot rw_insp.cap("e_demoday_3b_painel_aberto", maior)
        click id "cenario_ler_painel"
        pause 0.2
        assert eval "O que importa é quem volta" in renpy.get_screen("say").scope["what"]
        advance until screen "av_documento_tela"
        keysym "K_ESCAPE"
        advance until screen "projeto_painel"
        keysym "K_ESCAPE"
        advance until screen "st_produto_previa"
        click id "st_produto_voltar"
        advance until "o projetor se apaga"
        assert not screen "informacoes_demoday"
        assert not screen "cenario_aviso"
        assert eval renpy.showing("demoday_slide")
        if eval rw_dc_capturar:
            screenshot rw_insp.cap("e_demoday_4_despedida", maior)

    testcase saude_volta_de_onibus:
        $ chosen_job = "saude"
        run Jump("scene_21_avaliacao_final")
        advance until screen "projeto_painel"
        keysym "K_ESCAPE"
        # A foto da equipe, sem abrir o jogo.
        advance until screen "choice"
        assert eval not renpy.showing("bg transito_tarde")
        if eval rw_dc_capturar:
            screenshot rw_insp.cap("e_saude_1_aplausos")
        click id "choice_opcao_1"
        advance until screen "sa_bastao_bilhete"
        click id "sa_bastao_rascunho"
        click id "sa_bastao_mil"
        click id "sa_bastao_colar"
        advance until "No ônibus, a cidade passa"
        assert eval renpy.showing("bg onibus_tarde" if sol_baixo() else "bg onibus_dia")
        assert eval not any(renpy.showing(t) for t in ("doutora_1", "developer_requirements", "developer_coding", "developer_test", "developer_management"))
        if eval rw_dc_capturar:
            screenshot rw_insp.cap("e_saude_2_onibus")
        advance until "De volta ao quarto"
        if eval rw_dc_capturar:
            screenshot rw_insp.cap("e_saude_3_quarto")

    testcase titulo_epilogo_e_creditos:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("scene_epilogo_conquistas_final")
        advance until "Parabéns"
        assert eval renpy.showing("bg tela_conquistas")
        if eval rw_dc_capturar:
            screenshot rw_insp.cap("e_titulo_epilogo", maior)
        run Jump("creditos_finais")
        advance until "Projeto desenvolvido"
        assert eval renpy.showing("bg creditos")
        if eval rw_dc_capturar:
            screenshot rw_insp.cap("e_titulo_creditos", maior)

    testcase cartela_de_dia:
        parameter caso = [("sabado", 1, None, None), (None, 4, "Escritório", "Arquitetura")]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ persistent.vida_movimento = False
        $ set_time(9, 0)
        run Call("im_indicador_dia", caso[0], caso[1], "quarto_manha", caso[2], caso[3])
        pause until screen "im_indicador_dia"
        assert eval renpy.get_widget("im_indicador_dia", "im_dia_titulo") is not None
        if eval rw_dc_capturar:
            screenshot rw_insp.cap("e_cartela_%s" % (caso[0] or "fase"), maior)
        keysym "K_RETURN"
        pause until not screen "im_indicador_dia"
