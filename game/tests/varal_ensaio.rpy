# Ensaio na corda do Varal: o botão aparece nas falas de Iara, as fotos sobem e trocam de pregador,
# o vento passa (também com movimento reduzido) e a saída volta à mesma fala sem gravar nada no favor.
# Desligada por padrão; rodar pelo nome: renpy.py "<projeto>" test varal_ensaio --savedir "<pasta no X>"
testsuite varal_ensaio:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
            renpy._ve_prefs = (_preferences.text_cps, _preferences.transitions, persistent.texto_maior, persistent.vida_movimento)
            _preferences.text_cps = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ favores_aceitos, favores_dados, favores_itens = {}, {}, {}
        $ chosen_job, im_bloco_atual, im_semana_atual = "saude", "principal", 7
        $ hud_avisos_limpar()

    after testcase:
        python hide:
            _preferences.text_cps, _preferences.transitions, persistent.texto_maior, persistent.vida_movimento = renpy._ve_prefs
            del renpy._ve_prefs

    testcase ensaio_pendura_troca_vento_e_volta:
        parameter reduzido = [False, True]
        $ _preferences.transitions = 0 if reduzido else 2
        $ persistent.vida_movimento = not reduzido
        $ persistent.texto_maior = reduzido
        $ set_time(11, 0)
        $ rw_pv_label, rw_pv_poi, rw_pv_etapa = "favor_historia_varal_chuva", "favor_aterro", "preparar"
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until screen "choice"
        click "Aceitar este favor"
        advance until screen "varal_ensaio_convite"
        run Function(hud_avisos_limpar)
        pause .2
        screenshot rw_insp.cap("varal_ensaio_convite", reduzido)
        $ ve_antes = (repr(favor_estado("varal_chuva")), game_hour, game_minute, energia_diaria)
        click id "varal_ensaio_abrir"
        pause until screen "varal_ensaio"
        assert eval not renpy.get_widget("varal_ensaio_convite", "varal_ensaio_abrir")
        # Fora de ordem primeiro: noite no primeiro pregador, depois troca pela manhã.
        click id "varal_ensaio_envelope_noite"
        click id "varal_ensaio_vaga_0"
        click id "varal_ensaio_envelope_tarde"
        click id "varal_ensaio_vaga_1"
        assert eval renpy.get_screen("varal_ensaio").scope["linha"] == ("noite", "tarde", None)
        click id "varal_ensaio_envelope_manha"
        click id "varal_ensaio_vaga_0"
        click id "varal_ensaio_envelope_noite"
        click id "varal_ensaio_vaga_2"
        assert eval renpy.get_screen("varal_ensaio").scope["linha"] == VARAL_PERIODOS
        assert eval "dia passando" in varal_ensaio_leitura(renpy.get_screen("varal_ensaio").scope["linha"])
        click id "varal_ensaio_vento"
        assert eval renpy.get_screen("varal_ensaio").scope["soprando"]
        pause .3
        screenshot rw_insp.cap("varal_ensaio_vento_" + ("reduzido" if reduzido else "movimento"), reduzido)
        keysym "K_ESCAPE"
        pause until not screen "varal_ensaio"
        assert eval ve_antes == (repr(favor_estado("varal_chuva")), game_hour, game_minute, energia_diaria)
        assert eval favor_historia_valor("varal_chuva", "composicao") is None
        advance until screen "favor_folha"
        assert eval not renpy.get_screen("varal_ensaio_convite")
