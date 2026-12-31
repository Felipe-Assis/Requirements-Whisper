# Recaptura dos dois favores que reutilizam CGs, sem simular campanha completa.
testsuite cgs_favores_reuso:
    enabled False

    before testcase:
        python hide:
            renpy._rw_reuso_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions, _preferences.skip_unseen)
            _preferences.text_cps = 0
            _preferences.transitions = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ favores_aceitos, favores_dados, favores_itens = {}, {}, {}
        $ chosen_job = "saude"
        $ im_bloco_atual = "principal"
        $ im_semana_atual = 5
        $ cg_vistas = []
        $ rw_pv_etapa = "preparar"
        $ hud_avisos_limpar()

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions, _preferences.skip_unseen = renpy._rw_reuso_prefs
            del renpy._rw_reuso_prefs

    testcase foto_local_periodo:
        parameter caso = [("orla", 16), ("cafe", 16), ("cafe", 19)]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_reuso_local, rw_reuso_hora = caso
        $ set_time(rw_reuso_hora, 0)
        $ favor_escolher("foto_joice", "local", rw_reuso_local)
        $ rw_pv_label = "favor_historia_foto_joice"
        $ rw_pv_poi = "joice_cafe" if rw_reuso_local == "cafe" else "favor_orla"
        $ rw_reuso_cg = ("j2_cafe_seco" if rw_reuso_local == "cafe" else "j2_orla") + ("_noite" if rw_reuso_hora == 19 else "")
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click "Aceitar este favor"
        advance until eval cg_ativa == rw_reuso_cg
        assert eval renpy.showing("cg_" + rw_reuso_cg, layer="cg")
        assert eval not favor_estado("foto_joice")["concluido"]
        run Function(hud_avisos_limpar)
        run Hide("favor_aceito_aviso")
        pause .2
        screenshot rw_insp.cap(rw_reuso_cg, maior)
        advance until screen "choice"
        assert eval cg_ativa is None and rw_cgs_gesto() == ("banco_neutral" if rw_reuso_local == "orla" else "passeio_positive")
        screenshot rw_insp.cap(rw_reuso_cg + "_retorno", maior)

    testcase concurso_antes_do_resultado:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ im_semana_atual = 7
        $ set_time(16, 0)
        $ favor_iniciar("concurso_joice")
        $ favor_escolher("concurso_joice", "modalidade", "acabada")
        $ rw_pv_label, rw_pv_poi, rw_pv_etapa = "favor_historia_concurso_joice", "favor_mercado_salao", "evento"
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until eval cg_ativa == "j3"
        assert eval not favor_historia_valor("concurso_joice", "resultado")
        pause .2
        screenshot rw_insp.cap("concurso_j3", maior)
        advance until "Reduzi os recortes que mais prendiam"
        assert eval cg_ativa is None
        screenshot rw_insp.cap("concurso_j3_retorno", maior)

    testcase varal_skip_limpa_cg:
        $ set_time(19, 0)
        $ rw_pv_label, rw_pv_poi = "favor_historia_varal_chuva", "favor_aterro"
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click "Aceitar este favor"
        advance until eval cg_ativa == "favor_varal_chuva_noite"
        $ _preferences.skip_unseen = True
        run Skip(fast=True)
        pause until screen "favor_folha"
        assert eval cg_ativa is None and cg_vistas.count("favor_varal_chuva_noite") == 1
        assert eval not favor_estado("varal_chuva")["concluido"]
