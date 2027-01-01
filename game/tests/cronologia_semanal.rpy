# As chegadas devem continuar legíveis depois da cartela e ao retomar uma partida.
testsuite cronologia_semanal:
    before testcase:
        $ renpy._rw_cal_prefs = (persistent.im_pular, _preferences.transitions, _preferences.text_cps)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ persistent.im_pular = True
        $ _preferences.transitions = 0
        $ _preferences.text_cps = 0

    after testcase:
        $ persistent.im_pular, _preferences.transitions, _preferences.text_cps = renpy._rw_cal_prefs

    testcase fase_saude_no_historico_apos_carregar:
        parameter caso = [(4, "_scene_13_retorno_casa_sem3", "Arquitetura", "desenhar a arquitetura"), (8, "_scene_19_testes_seguranca", "Implantação", "implantar o sistema")]
        $ chosen_job = "saude"
        # Os momentos curtos e as ligações têm suíte própria (temas_restantes, evo_ligacoes).
        $ momentos_vistos = ["pudim", "outra_vaga"]
        $ ligacoes = {lid: "atendida" for lid in LIGACOES}
        # O convite da semana 7 também (rede).
        $ rede_convite = "depois"
        run Jump(caso[1])
        pause until screen "agenda_virada"
        click id "agenda_virada_comecar"
        pause until screen "im_parada"
        click id "im_parada_continuar"
        pause until screen "im_indicador_dia"
        assert eval renpy.get_screen("im_indicador_dia").scope["titulo"] == "Semana %d · %s" % (caso[0], caso[2])
        assert eval renpy.get_screen("im_indicador_dia").scope["contexto"] == "Escritório" and (game_hour, game_minute) == (9, 0)
        keysym "K_RETURN"
        advance until eval renpy.get_screen("say") and caso[3] in renpy.get_screen("say").scope["what"]
        advance
        run FileSave("rw_fase_saude", confirm=False)
        pause 0.3
        run FileLoad("rw_fase_saude", confirm=False)
        pause until screen "say"
        assert eval any("semana %d" % caso[0] in h.what and "escritório" in h.what and caso[3] in h.what for h in _history_list)

    testcase quinta_da_saude:
        parameter noite = ["legado", "pulada", "reservada", "grupo"]
        $ chosen_job = "saude"
        if eval noite != "legado":
            $ agenda_preparar_semana(3)
        if eval noite in ("reservada", "grupo"):
            $ agenda_reservar(3, "terca", "grupo")
            if eval noite == "grupo":
                $ agenda_realizar(3, "terca", "grupo")
            $ agenda_fechar_noite(3, "terca")
        run Jump("scene_10_criacao_casos_uso")
        advance until "Quinta-feira da semana 3"
        assert eval renpy.showing("bg escritorio_interior_manha_ocupado") and (game_hour, game_minute) == (9, 18)
        assert eval ("grupo de estudos de terça" in renpy.get_screen("say").scope["what"]) == (noite == "grupo")

    testcase sexta_da_saude:
        parameter caso = [(3, "cartao"), (3, "preferencia"), (3, "em_casa"), (4, "cartao"), (4, "preferencia")]
        $ chosen_job = "saude"
        $ persistent.im_pular = caso[1] == "preferencia"
        if eval caso[1] == "em_casa":
            $ im_iniciar(3)
            $ im_registro_bloco()["retorno_apresentado"] = True
            $ im_encerrar(3)
        run Jump("scene_13_retorno_casa_sem3" if caso[0] == 3 else "scene_15_aniversario_surpresa")
        if eval caso[1] == "cartao":
            pause until screen "im_abertura_cartao"
            click id "im_pular"
        if eval caso[0] == 4:
            advance until "Depois do almoço de sexta"
            assert eval renpy.showing("bg escritorio_interior_tarde_ocupado") and (game_hour, game_minute) == (15, 0)
        else:
            if eval caso[1] == "em_casa":
                advance until "Já em casa"
                assert eval renpy.showing("bg quarto_noite") and (game_hour, game_minute) == (19, 10)
            else:
                advance until "Sexta à noite"
                assert eval (renpy.showing("bg transito_noite") or renpy.showing("bg ponto_noite_onibus"))
            advance until "Você ainda pensa na revisão de quinta"
            advance until "documento de ontem"
            assert eval renpy.showing("bg quarto_noite")

    testcase entrevista_relembra_o_lanche:
        parameter sabado = [True, False]
        $ chosen_job = "startup"
        $ st_incidente_sabado = sabado
        run Jump("st_05_entrevista")
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until screen "choice"
        click "Um botão de apagar"
        advance until "O ônibus, o sinal caindo"
        assert eval ("lanche de sábado" if sabado else "lanche de sexta") in renpy.get_screen("say").scope["what"]

    testcase registros_do_tunel_repetem_o_dia_da_mensagem:
        parameter sabado = [True, False]
        parameter ao_vivo = [True, False]
        $ chosen_job = "startup"
        $ st_incidente_sabado = sabado
        $ st_horario_ao_vivo = ao_vivo
        run Jump("im_startup_s3_conversar_st_techlead")
        advance until "lanche de R$ 7"
        assert eval any(("bloquinho da conversa na escada" if ao_vivo else "sua mensagem da semana passada") in h.what for h in _history_list)
        assert eval ("Sábado, 19h40" if sabado else "Sexta, 19h40") in renpy.get_screen("say").scope["what"]

    testcase montagem_da_loja_e_onibus:
        parameter conta = [True, False]
        $ chosen_job = "startup"
        $ st_d17_exclusao = conta
        run Jump("st_18_lancamento")
        advance until screen "choice"
        click id "choice_opcao_2"
        if eval conta:
            advance until "Às 16h, a loja do Google aprova"
        else:
            advance until "Davi termina o ajuste no fim da tarde"
        assert eval not show_clock
        advance until "antes do almoço de quarta"
        assert eval not show_clock
        advance until "Quarta-feira, meio-dia"
        assert eval show_clock and (game_hour, game_minute) == (12, 0) and renpy.showing("bg startup_coworking_manha")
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
        advance until "Quinta-feira, 14h20"
        assert eval (game_hour, game_minute) == (14, 20) and renpy.showing("bg onibus_tarde")
        assert eval im_dados(8)["inicio"] == (13, 30) and im_fim == (17, 0)

    testcase revisao_de_sexta:
        parameter ensaio_no_plano = [True, False]
        $ chosen_job = "corporativo"
        run Jump("_pl_co15_risco")
        pause until screen "choice"
        if eval ensaio_no_plano:
            click id "choice_opcao_1"
        else:
            click id "choice_opcao_0"
            advance until screen "choice"
            click id "choice_opcao_0"
        advance until screen "choice"
        click id "choice_opcao_2"
        # A agenda do salão de Kauã vem antes do ensaio.
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until "Quarta, 22h30"
        assert eval co_ok_risco == ensaio_no_plano and renpy.showing("bg compasso_escritorio_noite") and (game_hour, game_minute) == (22, 30)
        advance until "Na sexta, às três da tarde"
        assert eval renpy.showing("bg compasso_escritorio_tarde_ocupado") and (game_hour, game_minute) == (15, 0)
