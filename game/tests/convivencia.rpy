# Fluxo real de visita e conversa; a fixture prepara somente o passado.
label rw_cv_fluxo:
    $ im_mostrar_local({"poi": "favor_cafe_esquina"})
    call im_executar(6, ("acao", "favor_cafe_esquina", "convivencia", "nina_cafe"))
    "Fim do reencontro com Nina."
    return


testsuite convivencia:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            renpy._rw_cv_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
            ts._test.timeout = 45
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ chosen_job = "saude"
        $ player_name = "Alex"
        $ joice_conhecida = True
        $ favores_aceitos = {}
        $ favores_dados = {}
        $ convivencia_memoria = {}
        $ im_iniciar(4)
        $ favor_iniciar("concurso_joice")
        $ favor_retornar("concurso_joice", "preparar")
        $ chat_conhecer("favor_nina")
        $ contato_favor_nina = False
        $ disponivel_favor_nina = True
        $ im_iniciar(6)
        $ im_local = "favor_cafe_esquina"
        $ im_minutos = 240
        $ energia_semana = 8

    after testcase:
        $ persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_cv_prefs
        $ del renpy._rw_cv_prefs

    testcase encontro_no_mapa_sem_custo_extra:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        assert eval any(o["acao"] == "convivencia" and o["alvo"] == "nina_cafe" for o in im_opcoes(6))
        $ rw_cv_minutos = im_minutos
        $ rw_cv_energia = energia_semana
        $ rw_cv_favor = favor_estado("concurso_joice")
        run Jump("rw_cv_fluxo")
        advance until screen "choice"
        screenshot rw_insp.cap("convivencia_nina", maior)
        click "Você também gosta de costurar para si?"
        advance until screen "choice"
        click "Trocar contato com Nina"
        advance until "Fim do reencontro com Nina."
        assert eval convivencia_memoria["nina_cafe"] == 6
        assert eval contato_favor_nina and "favor_nina" in contacts
        assert eval im_minutos == rw_cv_minutos and energia_semana == rw_cv_energia
        assert eval favor_estado("concurso_joice") == rw_cv_favor
        assert eval not convivencia_registrar("nina_cafe")
        assert eval "favor_nina" in favor_presentes(im_local, 6)
        assert eval not convivencia_elegiveis(im_local)

    testcase recusar_telefone_nao_desfaz_conversa:
        run Jump("rw_cv_fluxo")
        advance until screen "choice"
        click "Eu escolheria um salgado e guardaria o retalho"
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until "Fim do reencontro com Nina."
        assert eval "nina_cafe" in convivencia_memoria
        assert eval not contato_favor_nina
        assert eval chat_contato_pode_trocar("favor_nina")

    testcase save_load_preserva_encontro_e_contato:
        run Jump("rw_cv_fluxo")
        advance until screen "choice"
        click "Você também gosta de costurar para si?"
        advance until screen "choice"
        click "Trocar contato com Nina"
        advance until "Fim do reencontro com Nina."
        run FileSave("rw_convivencia", confirm=False)
        pause 0.2
        $ convivencia_memoria = {}
        $ contato_favor_nina = False
        run FileLoad("rw_convivencia", confirm=False)
        pause until eval convivencia_memoria.get("nina_cafe") == 6
        assert eval contato_favor_nina
        assert eval not convivencia_registrar("nina_cafe")

    testcase presente_nao_fica_disponivel_no_telefone:
        $ add_contact("favor_nina")
        $ chat_atualizar_disponibilidade_cidade(favor_presentes(im_local, 6))
        assert eval "favor_nina" in favor_presentes(im_local, 6)
        assert eval not chat_roteiro_acessivel("favor_nina")
        $ im_local = "favor_praca"
        $ chat_atualizar_disponibilidade_cidade(favor_presentes(im_local, 6))
        assert eval chat_roteiro_acessivel("favor_nina")

    testcase telefone_novo_nao_entra_no_denominador_do_final:
        $ rw_cv_equipe = list(route_data()["team"])
        $ add_contact("favor_nina")
        assert eval list(route_data()["team"]) == rw_cv_equipe
        assert eval "favor_nina" not in route_data()["team"]
        assert eval "favor_nina" in chat_contatos_ordem()

    testcase retorno_presencial_continua_indisponivel_apos_load_no_meio_da_cena:
        $ im_iniciar(4)
        $ im_local = "ambulatorio"
        $ mentoria_passos = dict(saude=3)
        $ npc_encontros = dict()
        $ npc_encontro_registrar("saude_npc_ivo", 2)
        $ contato_saude_npc_ivo = True
        $ disponivel_saude_npc_ivo = True
        run Call("im_saude_retorno_ivo")
        advance until screen "choice"
        assert eval renpy.showing("saude_npc_ivo")
        assert eval not chat_contato_disponivel("saude_npc_ivo")
        run FileSave("rw_convivencia_retorno", confirm=False)
        pause 0.2
        $ im_local = "cafe"
        assert eval chat_contato_disponivel("saude_npc_ivo")
        run FileLoad("rw_convivencia_retorno", confirm=False)
        pause until eval im_local == "ambulatorio"
        assert screen "choice"
        assert eval renpy.showing("saude_npc_ivo")
        assert eval not chat_roteiro_acessivel("saude_npc_ivo")
