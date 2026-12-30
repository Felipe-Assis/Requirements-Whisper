# Segunda leva de objetos de cena: andar do Compasso (co_01), noite de estudo
# no campus (agenda_noite) e refeitório da Saúde (scene_11). Olhar não muda
# progresso; o gesto fica guardado e a cena reage a ele.
label rw_col2_campus:
    call agenda_noite(3, "terca", mesmo_dia=True)
    "Fim da noite do campus."
    return

testsuite cena_olhar_leva2:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
            renpy._rw_col2_prefs = (persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, persistent.im_pular)
            persistent.texto_maior = False
            persistent.im_pular = False
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ rw_co_limpar()

    after testcase:
        python hide:
            persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, persistent.im_pular = renpy._rw_col2_prefs
            del renpy._rw_col2_prefs

    testcase corporativo_plaquinha_e_manual:
        $ chosen_job = "corporativo"
        run Jump("co_01_chegada")
        advance until screen "cena_olhar"
        $ rw_co_antes = rw_co_estado()
        assert eval renpy.showing("cena_olhar_adereco")
        click id "cena_olhar_mesa"
        click id "cena_olhar_gesto_endireitar"
        assert eval cena_olhar_feito("corporativo_andar", "endireitar")
        assert eval "fica de pé" in cena_olhar_texto("corporativo_andar", "mesa")
        keysym "K_ESCAPE"
        click id "cena_olhar_lista_manual"
        assert eval "recomendado" in cena_olhar_texto("corporativo_andar", "manual")
        assert eval rw_co_estado() == rw_co_antes
        click id "cena_olhar_seguir"
        pause until not screen "cena_olhar"
        advance until "Ah, você arrumou a plaquinha"
        advance until "Quem escreveu essa palavra fui eu"
        assert eval rw_co_estado()[1:] == rw_co_antes[1:]
        advance until screen "choice"

    testcase corporativo_seguir_direto_sem_reacao:
        $ chosen_job = "corporativo"
        $ persistent.texto_maior = True
        $ persistent.vida_movimento = False
        run Jump("co_01_chegada")
        advance until screen "cena_olhar"
        assert eval not renpy.get_screen("cena_olhar").scope["animar"]
        keysym "K_ESCAPE"
        pause until not screen "cena_olhar"
        assert eval not cena_olhar_vistos and not cena_olhar_gestos
        advance until "O resto da manhã passa"

    testcase campus_marcar_pagina_sem_custo:
        parameter rota = ["saude", "corporativo"]
        $ chosen_job = rota
        $ agenda_semanas.clear()
        $ im_feitas.clear()
        $ im_blocos.clear()
        $ im_noites_inicio.clear()
        $ agenda_semana_atual = 2
        $ im_semana_atual = 0
        $ agenda_preparar_semana(3)
        $ set_time(18, 30)
        run Jump("rw_col2_campus")
        advance until screen "im_noite_escolha"
        $ rw_col2_min = im_minutos
        click id "noite_olhar"
        pause until screen "cena_olhar"
        click id "cena_olhar_postits"
        click id "cena_olhar_gesto_marcar"
        assert eval cena_olhar_feito("campus_noite", "marcar")
        click id "cena_olhar_lista_mural"
        click id "cena_olhar_seguir"
        advance until screen "im_noite_escolha"
        assert eval im_minutos == rw_col2_min
        assert eval not agenda_estado(3)["realizadas"]
        click id "noite_encerrar"
        advance until "Fim da noite do campus."

    testcase saude_relogio_robert_reage:
        $ chosen_job = "saude"
        run Jump("scene_11_almoco_equipe")
        advance until screen "cena_olhar"
        $ rw_co_antes = rw_co_estado()
        assert eval renpy.showing("cena_olhar_adereco")
        click id "cena_olhar_relogio"
        assert eval "12:58" in cena_olhar_texto("saude_refeitorio", "relogio")
        click id "cena_olhar_gesto_conferir"
        assert eval "13:24" in cena_olhar_texto("saude_refeitorio", "relogio")
        click id "cena_olhar_lista_oferta"
        assert eval rw_co_estado() == rw_co_antes
        keysym "K_ESCAPE"
        keysym "K_ESCAPE"
        pause until not screen "cena_olhar"
        advance until "Tá atrasado de novo"
        advance until screen "choice"
        assert eval rw_co_estado()[1:] == rw_co_antes[1:]

    testcase saude_seguir_direto_vai_ao_menu:
        $ chosen_job = "saude"
        run Jump("scene_11_almoco_equipe")
        advance until screen "cena_olhar"
        click id "cena_olhar_seguir"
        pause until not screen "cena_olhar"
        assert eval not cena_olhar_gestos
        advance until screen "choice"
