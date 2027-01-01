init python:
    def rw_fundo_sem_nome():
        return "bg" in renpy.get_showing_tags("master") and not plano_nome()

    def rw_conferir_fundo(event, interact=True, **kwargs):
        if event == "begin" and interact and autopiloto.ap.ativo and not autopiloto.ap.fim and rw_fundo_sem_nome():
            autopiloto._erro("fundo sem nome", "%s:%s" % renpy.get_filename_line())

    config.all_character_callbacks.append(rw_conferir_fundo)

testsuite nomes_fundo:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        run Function(cg_retirar, False)
        $ chosen_job = "saude"
        $ _preferences.text_cps = 0
        $ hud_avisos_limpar()

    # Sem "as bg", o modo legado dá à imagem o próprio código da expressão como tag.
    testcase sem_cena_anonima:
        python hide:
            for no in renpy.game.script.all_stmts:
                if isinstance(no, renpy.ast.Scene) and no.imspec and no.filename.startswith("game/story/"):
                    assert not no.imspec[1], (no.filename, no.linenumber)

    testcase visita:
        parameter local = ["saude_recepcao", "saude_atendimento", "laboratorio", "biblioteca"]
        $ rw_cn_poi, rw_cn_hora = local, 15
        run Jump("rw_cenarios_ambiente")
        pause until "Ambiente pronto"
        if eval local in ("saude_recepcao", "laboratorio"):
            click id "cenario_ler_painel"
            pause until "Fechar leitura"
            click "Fechar leitura"
        assert eval not rw_fundo_sem_nome()
        assert eval plano_nome() == local + ("_dia_ativo" if local == "laboratorio" else "_dia")

    testcase foto_da_equipe:
        run Jump("scene_21_foto")
        pause until "Na saída, a equipe"
        assert eval not cenario_informacao_servico()

    testcase depois_da_festa:
        $ set_time(20, 0)
        run Jump(rw_teste_fala_interna("scene_15_aniversario_surpresa", "Na porta,"))
        advance until "Mais tarde, em casa"
        assert eval quarto_fim_do_dia_visivel()
        advance until "Você abre o notebook e anota"
        assert eval plano_nome() == "quarto_noite_mesa"
