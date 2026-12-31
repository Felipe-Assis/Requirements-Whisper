# A tela escolhe o objeto; a cena original continua responsável pela coleta.
label rw_quarto_repetir:
    call quarto_pegar("notebook")
    "Objeto já guardado."
    return

label rw_quarto_celular:
    call quarto_pegar("celular")
    return

testsuite quarto_interativo:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    testcase coleta_e_continua_abertura:
        advance until screen "choice"
        click "Ver a manhã"
        advance until screen "choice"
        click "Desligar o despertador"
        click "Pôr um pé no chão"
        click "Levantar"
        advance until screen "quarto_objetos"
        assert eval not item_notebook and not item_celular
        assert eval renpy.get_screen("quarto_objetos").scope["alvo"] == "celular"
        click id "quarto_obj_celular"
        advance until screen "choice"
        click "Levantar a lista"
        advance until screen "choice"
        click "Apontar o celular"
        advance until screen "quarto_objetos"
        assert eval item_celular and not item_notebook
        assert eval renpy.get_screen("quarto_objetos").scope["alvo"] == "notebook"
        click id "quarto_obj_notebook"
        advance until screen "curriculo_inicial"
        assert eval item_notebook and item_celular and item_bloco_de_notas and item_caneta
        assert eval chosen_job is None or chosen_job == ""

    testcase alternativa_teclado_e_repeticao:
        advance until screen "choice"
        click "Ver a manhã"
        advance until screen "choice"
        click "Desligar o despertador"
        click "Pôr um pé no chão"
        click "Levantar"
        advance until screen "quarto_objetos"
        keysym "K_RETURN"
        advance until screen "choice"
        click "Levantar a lista"
        advance until screen "choice"
        click "Apontar o celular"
        advance until screen "quarto_objetos"
        keysym "K_TAB"
        keysym "K_RETURN"
        advance until screen "curriculo_inicial"
        $ quarto_hora_antes = (game_hour, game_minute)
        run Jump("rw_quarto_repetir")
        advance until "Objeto já guardado."
        assert not screen "quarto_objetos"
        assert eval item_notebook and (game_hour, game_minute) == quarto_hora_antes

    testcase salvar_antes_de_pegar:
        advance until screen "choice"
        click "Ver a manhã"
        advance until screen "choice"
        click "Desligar o despertador"
        click "Pôr um pé no chão"
        click "Levantar"
        advance until screen "quarto_objetos"
        run FileSave("quarto-teste", confirm=False)
        click id "quarto_pegar"
        advance until screen "choice"
        assert eval item_celular
        run FileLoad("quarto-teste", confirm=False)
        pause until screen "quarto_objetos"
        assert eval not item_celular
        assert eval renpy.get_screen("quarto_objetos").scope["alvo"] == "celular"
        click id "quarto_pegar"
        advance until screen "choice"
        assert eval item_celular and not item_notebook

    testcase ilustracao_sobrando_sai_antes_de_pegar:
        advance until screen "choice"
        click "Ver a manhã"
        advance until screen "choice"
        click "Desligar o despertador"
        click "Pôr um pé no chão"
        click "Levantar"
        advance until screen "quarto_objetos"
        # A arte na camada, sem o marcador: não pode ficar por baixo dos objetos.
        $ renpy.show("cg_t1", layer="cg")
        run Jump("rw_quarto_celular")
        pause until screen "quarto_objetos"
        assert eval not renpy.get_showing_tags("cg")
