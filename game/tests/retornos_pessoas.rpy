# Estado dos encontros independente de amizade, contatos e avanço da rota.
label rw_retornos_save:
    $ chosen_job = "saude"
    $ npc_encontro_registrar("saude_npc_celia", 6)
    $ npc_retorno_concluir("saude_npc_celia", 7)
    "Célia retomou o teste do tablet."
    "Memória do encontro pronta para salvar."
    return

testsuite retornos_pessoas:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"
        $ npc_encontros = {}
        $ mentoria_passos = {}
        $ im_semana_atual = 6

    testcase retorno_exige_apresentacao:
        assert eval not npc_retorno_disponivel("saude_npc_ivo", 6)
        assert eval not npc_retorno_disponivel("saude_npc_celia", 6)
        assert eval not npc_retorno_disponivel("st_npc_italo", 6)

    testcase retorno_exige_passagem_de_tempo:
        $ npc_encontro_registrar("saude_npc_ivo", 3)
        assert eval not npc_retorno_disponivel("saude_npc_ivo", 3)
        assert eval not npc_retorno_disponivel("saude_npc_ivo", 4)
        assert eval npc_retorno_disponivel("saude_npc_ivo", 5)
        $ npc_encontro_registrar("saude_npc_celia", 6)
        assert eval not npc_retorno_disponivel("saude_npc_celia", 6)
        assert eval npc_retorno_disponivel("saude_npc_celia", 7)

    testcase retorno_opcional_nao_bloqueia_rota:
        $ npc_encontro_registrar("saude_npc_ivo", 3)
        $ npc_retorno_concluir("saude_npc_ivo", 6)
        assert eval mentoria_passos == {}
        assert eval not npc_retorno_disponivel("saude_npc_ivo", 7)
        assert eval npc_encontros["saude_npc_ivo"]["retorno_semana"] == 6

    testcase save_antigo_nao_inventa_encontro:
        $ npc_encontros_migrar(6)
        assert eval npc_encontros == {}
        $ mentoria_passos = {"saude": 2}
        $ npc_encontros_migrar(6)
        assert eval "saude_npc_celia" not in npc_encontros
        assert eval npc_encontros["saude_npc_ivo"]["primeira_semana"] is None
        assert eval not npc_retorno_disponivel("saude_npc_ivo", 6)
        $ npc_encontros_migrar(7)
        assert eval npc_retorno_disponivel("saude_npc_ivo", 7)

    testcase save_load_preserva_roupa_e_memoria:
        run Jump("rw_retornos_save")
        advance until "Memória do encontro pronta para salvar."
        run FileSave("rw_retornos_pessoas", confirm=False)
        pause 0.2
        $ npc_encontros = {}
        run FileLoad("rw_retornos_pessoas", confirm=False)
        pause until eval "saude_npc_celia" in npc_encontros
        assert eval npc_sprite("saude_npc_celia", "thinking", 7) == "saude_npc_celia retorno_thinking"
        assert eval npc_encontros["saude_npc_celia"]["retorno_semana"] == 7
