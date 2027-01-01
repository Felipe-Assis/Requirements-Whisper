# Fundo seco da mesa da Copa (achado F2): dia/noite, fonte normal/ampliada, três rotas, Varal concluído ou não.
# Entradas controladas, não uma campanha inteira. Capturas em RW_INSPECAO_DIR (X:).
testsuite fundo_seco_copa:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
            renpy.set_physical_size((1920, 1080))
            renpy._rw_seco_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ favores_dados = {}
        $ favores_aceitos = {}
        $ favores_itens = {}
        $ im_blocos, im_feitas = {}, {}
        $ im_iniciar(4)

    after testcase:
        run Hide("im_interior")
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_seco_prefs
            del renpy._rw_seco_prefs

    testcase mesa_seca_periodo_rota_e_exposicao:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter hora = [11, 16, 18, 19]
        parameter maior = [False, True]
        parameter varal = ["aberto", "rodizio", "historia"]
        $ chosen_job = rota
        $ persistent.texto_maior = maior
        $ set_time(hora, 0)
        $ im_bloco_atual = "principal"
        if eval varal != "aberto":
            # Mesmas escolhas de localidades_finais: rodízio mostra as três folhas, história uma.
            $ favor_iniciar("varal_chuva")
            $ favor_escolher("varal_chuva", "composicao", varal)
            if eval varal == "rodizio":
                $ favor_escolher("varal_chuva", "etapa_posterior", "troca_realizada")
            $ favor_concluir("varal_chuva", "montagem_confirmada")
        $ im_local = "copa_mesa"
        $ im_mostrar_local({"poi": "copa_mesa"})
        run Jump("rw_fp_interior")
        pause until screen "im_interior"
        run Function(hud_avisos_limpar)
        pause .2
        # O fundo segue só o relógio; o Varal concluído não troca nem molha a mesa.
        assert eval renpy.showing("bg copa_aterro_" + {18: "poente", 19: "noite"}.get(hora, "dia"))
        assert eval not renpy.showing("bg favor_aterro_abrigo") and not renpy.showing("bg favor_aterro_abrigo_exposicao") and not renpy.showing("bg favor_aterro_abrigo_noite")
        assert eval im_poi_bg("copa_mesa", im_semana_atual) == "copa_aterro_" + {18: "poente", 19: "noite"}.get(hora, "dia")
        # Áudio: ambiente seco do Aterro, nunca o abrigo com chuva.
        assert eval rw_audio_resolve("bg " + im_poi_bg("copa_mesa", im_semana_atual), rota, "favor_historia_copa_aterro")[1] == RW_AUDIO_ASSETS["ambience"]["orla_noite" if hora == 19 else "orla_parque"]
        screenshot rw_insp.cap("copa_seca_%s_h%d_%s" % (rota, hora, varal), maior)

    testcase abrigo_do_varal_continua_como_antes:
        parameter hora = [11, 19]
        parameter maior = [False, True]
        $ chosen_job = "saude"
        $ persistent.texto_maior = maior
        $ set_time(hora, 0)
        $ favor_iniciar("varal_chuva")
        $ favor_escolher("varal_chuva", "composicao", "rodizio")
        $ favor_escolher("varal_chuva", "etapa_posterior", "troca_realizada")
        $ favor_concluir("varal_chuva", "montagem_confirmada")
        $ im_local = "favor_aterro"
        $ im_mostrar_local({"poi": "favor_aterro"})
        run Jump("rw_fp_interior")
        pause until screen "im_interior"
        run Function(hud_avisos_limpar)
        pause .2
        assert eval im_poi_bg("favor_aterro", im_semana_atual) == ("favor_aterro_abrigo_noite" if hora == 19 else "favor_aterro_abrigo_exposicao")
        screenshot rw_insp.cap("abrigo_varal_h%d" % hora, maior)
