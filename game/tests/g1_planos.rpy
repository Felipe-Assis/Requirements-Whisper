# Planos do campus e das histórias de Joice (cenarios_g1.rpy): save, volta e limpeza.
label rw_g1_favor:
    $ player_name, chosen_job, im_semana_atual, im_local = "Ana", "saude", rw_g1_semana, rw_g1_poi
    $ im_bloco_atual, joice_conhecida, joice_convite_casa = "principal", True, True
    python:
        for cid in AMIGOS_DATA:
            setattr(store, "contato_" + cid, True)
    $ set_time(rw_g1_hora, 0)
    $ im_mostrar_local({"poi": rw_g1_poi})
    $ rw_g1_antes = tuple(renpy.get_attributes("bg") or ())
    "Antes da cena."
    call expression rw_g1_label pass (rw_g1_etapa) from _rw_g1_favor
    "Depois da cena."
    return

testsuite g1_planos:
    setup:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        $ _preferences.text_cps = 0
        $ _test.timeout = 20.0
        run Start()
        pause until screen "say"

    testcase prova_no_quadro:
        parameter caso = [(15, "campus_sala_quadro"), (19, "campus_sala_quadro_noite")]
        $ rw_g1_hora = caso[0]
        $ rw_g1_label, rw_g1_etapa, rw_g1_semana, rw_g1_poi = "favor_historia_prova", "preparar", 3, "campus_sala"
        run Jump("rw_g1_favor")
        advance until "A caneta falha"
        assert eval plano_nome() == caso[1] and renpy.showing("favor_pessoa")
        advance until "Dois casos curtos"
        assert eval cam_ativo
        run FileSave("rw_g1", confirm=False)
        advance until "Tem limite de mesa"
        run FileLoad("rw_g1", confirm=False)
        pause until "Dois casos curtos"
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
