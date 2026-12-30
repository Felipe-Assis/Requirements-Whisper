# Planos do campus e das histórias de Joice (cenarios_g1.rpy): save, volta e limpeza.
default rw_g1_favor_id = None

label rw_g1_favor:
    $ player_name, chosen_job, im_semana_atual, im_local = "Ana", "saude", rw_g1_semana, rw_g1_poi
    $ im_bloco_atual, joice_conhecida, joice_convite_casa, joice_entrada_semana = "principal", True, True, 1
    python:
        for cid in AMIGOS_DATA:
            setattr(store, "contato_" + cid, True)
    $ joice_encontros, joice_entrada_semana, joice_visita_local = {}, 1, ""
    $ set_time(rw_g1_hora, 0)
    $ im_mostrar_local({"poi": rw_g1_poi})
    $ rw_g1_antes = tuple(renpy.get_attributes("bg") or ())
    "Antes da cena."
    $ favor_iniciar(rw_g1_favor_id) if rw_g1_favor_id else None
    call expression rw_g1_label pass (*([rw_g1_etapa] if rw_g1_etapa else [])) from _rw_g1_favor
    "Depois da cena."
    return

testsuite g1_planos:
    setup:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        $ _preferences.text_cps = 0
        $ _test.timeout = 40.0
        run Start()
        pause until screen "say"

    testcase prova_no_quadro:
        parameter caso = [(15, "campus_sala_quadro"), (19, "campus_sala_quadro_noite")]
        $ rw_g1_hora = caso[0]
        $ rw_g1_label, rw_g1_etapa, rw_g1_semana, rw_g1_poi = "favor_historia_prova", "preparar", 3, "campus_sala"
        run Jump("rw_g1_favor")
        advance until "A caneta falha"
        assert eval plano_nome() == caso[1] and renpy.showing("favor_pessoa")
        advance until "dois casos curtos"
        assert eval cam_ativo
        run FileSave("rw_g1", confirm=False)
        advance until "a mesa é pequena"
        run FileLoad("rw_g1", confirm=False)
        pause until "dois casos curtos"
        assert eval plano_nome() == caso[1] and renpy.showing("campus_quadro_texto") and cam_ativo
        run Rollback()
        pause until "A caneta falha"
        assert eval plano_nome() == caso[1] and not cam_ativo
        advance until screen "choice"
        click "Conferir a agenda e decidir depois"
        advance until "Depois da cena."
        # A recusa sai do plano do quadro e devolve a sala como estava.
        assert eval tuple(renpy.get_attributes("bg") or ()) == rw_g1_antes and not cam_ativo
        assert eval not any(renpy.showing(t) for t in ("favor_pessoa", "campus_quadro_texto", "colega_optativa"))

    # Cada caso: rótulo, etapa, semana, lugar, hora, fala, fundo e o que a cena põe na tela.
    testcase plano_volta_do_save:
        parameter caso = [
            ("favor_historia_mostra", "preparar", 3, "campus_sala", 15, "É semana que vem, na Aceleradora", "campus_sala_quadro", ("favor_pessoa",)),
            ("favor_historia_mostra", "evento", 4, "startup_aceleradora", 15, "A gente ainda tem", "mostra_palco", ("favor_pessoa", "mostra_cartoes")),
            ("favor_historia_concurso_joice", "preparar", 4, "favor_mercado_atelie", 15, "Quero levar aquela", "atelie_livre", ("joice", "concurso_objeto")),
            ("favor_historia_concurso_joice", "relato", 8, "campus_sala", 19, "Levei os dois desenhos", "campus_sala_quadro_noite", ("joice",)),
            ("favor_historia_concurso_joice", "continuidade", 8, "favor_mercado_atelie", 19, "Olha como a dobra", "atelie_mesa_noite", ("joice", "favor_nina")),
            ("favor_historia_campus_avesso", "preparar", 4, "campus_sala", 15, "Pronto, agora o cartaz", "campus_sala_quadro", ("joice",)),
            ("favor_historia_campus_avesso", "evento", 6, "campus_sala", 15, "Olha só, decoraram", "favor_praca_tarde", ("joice", "g1_folhas")),
            ("favor_historia_foto_joice", "preparar", 5, "favor_orla", 15, "Eu queria uma foto minha", "favor_orla_tarde", ("joice",)),
            ("favor_historia_foto_joice", "continuidade", 7, "campus_sala", 15, "Foi tão bom sair sem", "campus_sala_quadro", ("joice",)),
            ("favor_jardim_joice", "conhecer", 3, "joice_casa", 15, "Vem comigo aqui", "favor_jardim_joice", ("joice", "favor_animal", "g1_folhas")),
        ]
        $ rw_g1_label, rw_g1_etapa, rw_g1_semana, rw_g1_poi, rw_g1_hora, rw_g1_fala, rw_g1_bg, rw_g1_tags = caso
        $ rw_g1_favor_id = "foto_joice" if "jardim" in rw_g1_label else rw_g1_label.replace("favor_historia_", "")
        run Jump("rw_g1_favor")
        advance until eval rw_g1_fala in (_last_say_what or "")
        assert eval plano_nome() == rw_g1_bg and all(renpy.showing(t) for t in rw_g1_tags)
        run FileSave("rw_g1", confirm=False)
        # Volta ao cenário de partida: o save precisa trazer o plano, e não encontrá-lo na tela.
        run Jump("rw_g1_favor")
        pause until "Antes da cena."
        run FileLoad("rw_g1", confirm=False)
        pause until eval rw_g1_fala in (_last_say_what or "")
        assert eval plano_nome() == rw_g1_bg and all(renpy.showing(t) for t in rw_g1_tags)

    testcase cena_termina_limpa:
        parameter caso = [("favor_historia_concurso_joice", "relato", 8, "campus_sala"),
                          ("favor_historia_concurso_joice", "continuidade", 8, "favor_mercado_atelie"),
                          ("favor_historia_foto_joice", "continuidade", 7, "campus_sala")]
        $ rw_g1_label, rw_g1_etapa, rw_g1_semana, rw_g1_poi = caso
        $ rw_g1_hora, rw_g1_favor_id = 15, rw_g1_label.replace("favor_historia_", "")
        run Jump("rw_g1_favor")
        if eval rw_g1_label == "favor_historia_concurso_joice":
            advance until screen "choice"
            click id "choice_opcao_0"
        advance until "Depois da cena."
        assert eval tuple(renpy.get_attributes("bg") or ()) == rw_g1_antes and not cam_ativo
        assert eval not any(renpy.showing(t) for t in FAVORES_TAGS_CENA)

    testcase joice_no_assento_em_save_antigo:
        # Na cena da lanterna o save não guarda o nome da pose: ela entrou por `show expression`.
        parameter com_pose = [True, False]
        $ renpy.rw_g1_pose = com_pose
        python hide:
            store.im_semana_atual, store.im_local, store.joice_lugar = 5, "joice_casa", "sofa"
            renpy.scene()
            renpy.show("bg joice_sofa_vela")
            onde = [planos_pessoa(720, 873, 0.62), jc_na_vela]
            if renpy.rw_g1_pose:
                renpy.show("joice desenha_neutral", at_list=onde)
            else:
                renpy.show("joice", what=ImageReference("joice desenha_neutral"), at_list=onde)
            def figura():
                d = renpy.game.context().scene_lists.get_displayable_by_tag("master", "joice")
                while getattr(d, "child", None) is not None:
                    d = d.child
                return d
            antes = figura()
            assert joice_sofa_save_antigo in config.start_interact_callbacks
            joice_sofa_save_antigo()
            lugares = renpy.get_at_list("joice", layer="master")
            assert len(lugares) == 2 and lugares[0].context.context == {"x": 700, "y": 668, "z": 0.49}
            assert renpy.get_attributes("joice") == (("desenha_neutral",) if renpy.rw_g1_pose else ())
            assert type(figura()) is type(antes) and (renpy.rw_g1_pose or figura() == antes)
            joice_sentar()
            renpy.hide("joice")

    testcase joice_sentada:
        parameter caso = [(2, "joice_cafe", "cafe", "Agora me conta"), (3, "joice_casa", "tapete", "Tô tentando fazer uma peça"),
                          (5, "joice_casa", "sofa", "Não quero passar esse"), (6, "joice_casa", "tapete", "Eu tinha medo de simplificar")]
        $ rw_g1_semana, rw_g1_poi, rw_g1_lugar, rw_g1_fala = caso
        $ rw_g1_label, rw_g1_etapa, rw_g1_hora, rw_g1_favor_id = "joice_encontro", None, 15, None
        run Jump("rw_g1_favor")
        advance until eval rw_g1_fala in (_last_say_what or "")
        # Só a mesa do café passa na frente dela; tapete e sofá têm plano próprio.
        assert eval joice_lugar == rw_g1_lugar and bool(renpy.showing("joice_movel")) == (rw_g1_lugar == "cafe") and renpy.showing("joice")
        run FileSave("rw_g1", confirm=False)
        $ joice_sentar()
        run FileLoad("rw_g1", confirm=False)
        pause until eval rw_g1_fala in (_last_say_what or "")
        assert eval joice_lugar == rw_g1_lugar and bool(renpy.showing("joice_movel")) == (rw_g1_lugar == "cafe")
