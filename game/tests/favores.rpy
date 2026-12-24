label rw_favor_aceite_teste:
    "Um convite ainda não é um combinado."
    menu:
        "Aceitar o favor de teste":
            $ favor_aceitar("concurso_joice")
        "Continuar sem aceitar":
            pass
    "A escolha ficou registrada."
    "A conversa continua."
    return

label rw_favor_joice_cena:
    scene bg campus_sala_dia
    show joice campus_thinking at right_zoom
    call joice_semana_3
    "Fim do encontro de teste."
    return

screen rw_favores_simbolos():
    zorder 180
    add Solid("#101820")
    vbox:
        align (0.5, 0.5)
        spacing 32
        text "Inspeção dos símbolos · catálogo editorial" style "nb_titulo" xalign 0.5
        grid 7 3:
            allow_underfull True
            spacing 18
            for favor in FAVORES.values():
                frame:
                    background Solid("#f4f0e6")
                    xysize (235, 285)
                    padding (14, 18)
                    vbox:
                        spacing 14
                        xalign 0.5
                        add favor["icone"] xysize (112, 112) xalign 0.5
                        text _(favor["titulo"]):
                            style "nb_documento_texto"
                            size 24
                            text_align 0.5
                            xalign 0.5
                            xsize 207

testsuite favores:
    before testcase:
        python hide:
            renpy._rw_favores_prefs = (persistent.texto_maior, persistent.vida_movimento, _preferences.transitions, _preferences.text_cps)
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ player_name = "Ana"
        $ chosen_job = "saude"
        $ im_semana_atual = 3
        $ im_local = "joice_campus"
        $ favores_aceitos = {}

    after testcase:
        run Hide("favor_aceito_aviso")
        run Hide("rw_favores_simbolos")
        python hide:
            persistent.texto_maior, persistent.vida_movimento, _preferences.transitions, _preferences.text_cps = renpy._rw_favores_prefs
            del renpy._rw_favores_prefs

    testcase catalogo_e_aceite_idempotente:
        assert eval len(FAVORES) == 21 and len(FAVORES_ORDEM) == 20 and "convite_joice" not in FAVORES_ORDEM
        assert eval all(renpy.loadable(f["icone"]) for f in FAVORES.values())
        assert eval favores_lista_dados() == []
        $ rw_favor_invalido = favor_aceitar("inexistente")
        assert eval not rw_favor_invalido
        $ rw_favor_primeiro = favor_aceitar("concurso_joice")
        assert eval rw_favor_primeiro
        $ rw_favor_repetido = favor_aceitar("concurso_joice")
        assert eval not rw_favor_repetido
        assert eval len(favores_lista_dados()) == 1

    testcase simbolos_sem_aceite_ficticio:
        run Show("rw_favores_simbolos")
        pause until screen "rw_favores_simbolos"
        pause 0.3
        screenshot rw_insp.cap("favores_15_simbolos")
        assert eval not favores_aceitos

    testcase aceitar_na_cena_real_com_aviso_e_fonte_maior:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ persistent.vida_movimento = not maior
        $ _preferences.transitions = 0 if maior else 2
        run Jump("rw_favor_joice_cena")
        advance until screen "choice"
        click "Continuar a conversa"
        pause until screen "choice"
        assert eval not favores_aceitos
        click "Oferecer ajuda para anotar os movimentos"
        # O aviso de favor aceito entra na fila da HUD (hud_faixa.rpy), com símbolo e cor do favor.
        advance until eval any(a.get("rotulo") == "Favor aceito" for a in hud_fila.itens)
        assert eval list(favores_aceitos) == ["concurso_joice"]
        pause 0.4
        screenshot rw_insp.cap("favor_aceito_joice", maior)
        pause until not screen "hud_avisos" timeout 15
        assert eval list(favores_aceitos) == ["concurso_joice"]

    testcase ouvir_sem_aceitar_nao_cria_favor:
        run Jump("rw_favor_joice_cena")
        advance until screen "choice"
        click "Continuar a conversa"
        pause until screen "choice"
        click "Ouvir por que essa peça importa para ela"
        advance until "Fim do encontro de teste."
        assert eval not favores_aceitos
        assert not screen "favor_aceito_aviso"

    testcase aceite_volta_com_rollback:
        run Jump("rw_favor_aceite_teste")
        advance until screen "choice"
        click "Aceitar o favor de teste"
        pause until "A escolha ficou registrada."
        assert eval "concurso_joice" in favores_aceitos
        run Rollback()
        pause until screen "choice"
        assert eval not favores_aceitos
        click "Continuar sem aceitar"
        pause until "A escolha ficou registrada."
        assert eval not favores_aceitos

    testcase aceite_persiste_em_save_e_load:
        run Jump("rw_favor_aceite_teste")
        advance until screen "choice"
        click "Aceitar o favor de teste"
        pause until "A escolha ficou registrada."
        run FileSave("rw_favor_aceite", confirm=False)
        pause 0.2
        $ favores_aceitos = {}
        run FileLoad("rw_favor_aceite", confirm=False)
        pause until eval "concurso_joice" in favores_aceitos
        assert eval len(favores_lista_dados()) == 1
        $ rw_favor_repetido = favor_aceitar("concurso_joice")
        assert eval not rw_favor_repetido
