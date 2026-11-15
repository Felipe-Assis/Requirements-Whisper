# Opt-in. Compatibilidade de save: um slot salvo pelo script ANTERIOR (commit
# 983d1df, no menu antigo "Para qual vaga deseja se candidatar?") carregado
# pelo script atual. O slot é gerado por outro checkout, num savedir de teste:
#   1. no checkout 983d1df, uma suíte que avança até o menu e faz FileSave("legado-vaga");
#   2. aqui: renpy.py <projeto> test compatibilidade_vaga_legada --savedir <o mesmo savedir>
# Nunca usar o savedir do usuário.
testsuite compatibilidade_vaga_legada:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 40
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"

    # Resultado observado (script 983d1df -> atual): o Ren'Py reposiciona no
    # último ponto de retorno antes do menu, a fala que apresenta as três
    # oportunidades; nome, gênero, itens e hora do save são preservados e o
    # avanço de 4 min é cobrado uma vez. O menu antigo não reaparece; a pessoa
    # escolhe pelo portal. O menu continua alcançável por scene_1_quarto_vaga_legado.
    testcase carregar_save_do_menu_antigo_da_vaga:
        run FileLoad("legado-vaga", confirm=False)
        pause until screen "say"
        assert eval not chosen_job
        assert eval player_gender == "Feminino" and player_name == "Alex"
        assert eval item_notebook and item_celular and not item_mochila
        assert eval (game_hour, game_minute) == (7, 20)
        assert eval "três oportunidades" in renpy.get_screen("say").scope["what"]
        advance until screen "portal_vagas" timeout 30
        assert eval (game_hour, game_minute) == (7, 24)
        assert eval not chosen_job
