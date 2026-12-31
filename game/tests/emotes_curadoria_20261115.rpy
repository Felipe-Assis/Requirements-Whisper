# Execução dirigida: emotes reais das cenas opcionais das três rotas.
testsuite emotes_curadoria_20261115:
    enabled False
    before testcase:
        $ renpy._rw_curadoria_prefs = (persistent.vn_emotes, persistent.vida_movimento, persistent.texto_maior, _preferences.text_cps)
        $ persistent.vn_emotes = True
        $ persistent.vida_movimento = False
        $ persistent.texto_maior = True
        $ _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        $ persistent.vn_emotes, persistent.vida_movimento, persistent.texto_maior, _preferences.text_cps = renpy._rw_curadoria_prefs
        $ del renpy._rw_curadoria_prefs

    testcase saude_consulta:
        $ renpy.scene()
        $ renpy.show("bg escritorio_medica")
        $ set_time(15, 0)
        run Jump("im_saude_s3_observar_ambulatorio")
        advance until "Vou ter que perguntar de novo." timeout 30
        assert eval [(i["pessoa"], i["tipo"]) for i in vn_emote_ativos()] == [("doutora_2", "reticencias")]
        assert eval rw_emote_caixas_validas(rw_emote_caixas())
        screenshot rw_insp.cap("novo_saude_consulta")

    testcase saude_doutora:
        $ renpy.scene()
        $ renpy.show("bg escritorio_medica")
        $ set_time(15, 0)
        run Jump("im_saude_s2_conversar_doutora_1")
        advance until "Você imagina a vergonha." timeout 30
        assert eval [(i["pessoa"], i["tipo"]) for i in vn_emote_ativos()] == [("doutora_1", "reticencias")]
        assert eval rw_emote_caixas_validas(rw_emote_caixas())
        screenshot rw_insp.cap("novo_saude_doutora")

    testcase startup_mobile:
        $ renpy.scene()
        $ renpy.show("bg startup_coworking_tarde")
        $ set_time(15, 0)
        run Jump("im_startup_s3_conversar_st_mobile")
        advance until "Aí fui pesquisar, e agora eu sei de verdade." timeout 30
        assert eval [(i["pessoa"], i["tipo"]) for i in vn_emote_ativos()] == [("st_mobile", "gota")]
        assert eval rw_emote_caixas_validas(rw_emote_caixas())
        screenshot rw_insp.cap("novo_startup_mobile")

    testcase startup_estudante:
        $ renpy.scene()
        $ renpy.show("bg startup_coworking_tarde")
        $ set_time(15, 0)
        run Jump("im_startup_s4_conversar_st_estudante")
        advance until "Se duplicar pra elas, eu mudo de república!" timeout 30
        assert eval [(i["pessoa"], i["tipo"]) for i in vn_emote_ativos()] == [("st_estudante", "tensao")]
        assert eval rw_emote_caixas_validas(rw_emote_caixas())
        screenshot rw_insp.cap("novo_startup_estudante")

    testcase corporativo_legado:
        $ renpy.scene()
        $ renpy.show("bg torre_reuniao_dia")
        $ set_time(15, 0)
        run Jump("im_corporativo_s2_conversar_co_legado")
        advance until screen "choice" timeout 30
        pause 0.5
        click id "choice_opcao_0"
        advance until "como vocês fizeram com a rotina das 72 h." timeout 30
        assert eval [(i["pessoa"], i["tipo"]) for i in vn_emote_ativos()] == [("co_legado", "coracao")]
        assert eval rw_emote_caixas_validas(rw_emote_caixas())
        screenshot rw_insp.cap("novo_corporativo_legado")

    testcase corporativo_supervisora:
        $ renpy.scene()
        $ renpy.show("bg torre_reuniao_dia")
        $ set_time(15, 0)
        run Jump("im_corporativo_s4_conversar_co_supervisora")
        advance until "eu apago essa planilha com o maior prazer." timeout 30
        assert eval [(i["pessoa"], i["tipo"]) for i in vn_emote_ativos()] == [("co_supervisora", "brilho")]
        assert eval rw_emote_caixas_validas(rw_emote_caixas())
        screenshot rw_insp.cap("novo_corporativo_supervisora")

    testcase startup_otavio:
        $ renpy.scene()
        $ renpy.show("bg startup_coworking_tarde")
        $ set_time(15, 0)
        run Jump("im_startup_s3_conversar_st_techlead")
        advance until screen "choice" timeout 30
        pause 0.5
        click id "choice_opcao_0"
        advance until "E obrigado por anotar a hora, viu?" timeout 30
        assert eval [(i["pessoa"], i["tipo"]) for i in vn_emote_ativos()] == [("st_techlead", "maos_juntas")]
        assert eval rw_emote_caixas_validas(rw_emote_caixas())
        screenshot rw_insp.cap("novo_startup_otavio")

    testcase corporativo_edson:
        $ renpy.scene()
        $ renpy.show("bg torre_reuniao_dia")
        $ set_time(15, 0)
        run Jump("im_corporativo_s2_conversar_co_solicitante")
        advance until "Dessa vez eu nem liguei, vim pessoalmente." timeout 30
        assert eval [(i["pessoa"], i["tipo"]) for i in vn_emote_ativos()] == [("co_solicitante", "irritado")]
        assert eval rw_emote_caixas_validas(rw_emote_caixas())
        screenshot rw_insp.cap("novo_corporativo_edson")
