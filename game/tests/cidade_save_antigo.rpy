# Save feito antes dos deslocamentos na história. Copie este arquivo para uma cópia do jogo em
# 4798c5c9 e rode cidade_save_base; passe o jogo atual por cima, mantendo os .rpyc, e rode
# cidade_save_carregado com o mesmo --savedir.
# (rota, ponto da cadeia, fala em que salva, fala depois de carregar, menus até salvar, planos vistos até lá)
# O carregamento refaz o que vem depois da última fala já vista: salvo na primeira fala da cena, a passagem nova
# aparece uma vez antes dela; salvo adiante, nada volta.
init python:
    RW_CIDADE_SAVES = [
        ("saude", "_agenda_saude_s2_legado", "Hoje você vai participar da entrevista", "No Instituto, uma secretária", 2, ["campus_manha", "instituto_manha_gente", "instituto_corredor"]),
        ("saude", "_scene_5_preparacao_entrevista", "No Instituto, uma secretária", "No Instituto, uma secretária", 0, ["instituto_corredor"]),
        ("startup", "_im_startup_s4", "Às seis, você sobe", "Mil! Mil estudantes", 0, ["casarao_noite_gente"]),
        ("startup", "_im_startup_s4", "Mil! Mil estudantes", "A pizza chega", 0, []),
        ("corporativo", "_co_09_historias", "Terça-feira, meio-dia e meia", "Você para um segundo", 0, ["torre_elevador"]),
        ("corporativo", "_co_09_historias", "Na saída do bufê", "Você para um segundo", 0, []),
        ("corporativo", "_im_corporativo_s8", "Semana 8. Sexta-feira", "Boa noite, gente", 0, ["torre_noite_gente"])]

label _agenda_saude_s2_legado:
    call scene_5_preparacao_entrevista from _rw_cs_scene_5
    call scene_6_entrevista_stakeholders from _rw_cs_scene_6
    return

testsuite cidade_save_base:
    enabled False
    testcase salva:
        parameter n = [0, 1, 2, 3, 4, 5, 6]
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ chosen_job = RW_CIDADE_SAVES[n][0]
        $ player_name = "Ana"
        $ set_time(9, 0)
        run Jump(RW_CIDADE_SAVES[n][1])
        if eval RW_CIDADE_SAVES[n][4]:
            advance until screen "choice"
            click id "choice_opcao_0"
            advance until screen "choice"
            click id "choice_opcao_0"
        advance until expression RW_CIDADE_SAVES[n][2]
        run FileSave("cidade_%d" % n, page="planos", confirm=False)
        pause 0.3
        assert eval renpy.can_load("planos-cidade_%d" % n)

testsuite cidade_save_carregado:
    enabled False
    testcase segue:
        parameter n = [0, 1, 2, 3, 4, 5, 6]
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run FileLoad("cidade_%d" % n, page="planos", confirm=False)
        pause until screen "say"
        advance until expression RW_CIDADE_SAVES[n][3]
        assert eval cidade_vistos == RW_CIDADE_SAVES[n][5]
