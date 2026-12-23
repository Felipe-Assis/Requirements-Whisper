# Componente de deslocamento (scripts/mechanics/cidade_viva.rpy) e os planos da cidade.
label rw_cv_trajetos:
    "Antes do trajeto."
    call cidade_trajeto("republica", "torre_vertice")
    "Primeira chegada."
    call cidade_trajeto("republica", "torre_vertice")
    "Segunda chegada."
    call cidade_trajeto("republica", "torre_vertice")
    "Terceira chegada."
    call cidade_trajeto("republica", "torre_vertice")
    "Quarta chegada."
    return

label rw_cv_fala:
    call cidade_trajeto("republica", "casarao", fala="Fala da cena.", chegada="Chegada da cena.")
    "Fim do trajeto com fala."
    return

testsuite cidade_viva:
    before testcase:
        $ renpy._rw_cv_prefs = (_preferences.transitions, _preferences.text_cps, persistent.vida_movimento)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ _preferences.text_cps = 0
        $ chosen_job = "corporativo"
        $ cidade_vistos = []
        $ cidade_viagens = {}
        $ set_time(8, 0)
    after testcase:
        $ _preferences.transitions, _preferences.text_cps, persistent.vida_movimento = renpy._rw_cv_prefs

    testcase todo_plano_tem_arte_som_e_fala:
        python:
            for rw_cv_id, rw_cv_p in CIDADE_PLANOS.items():
                assert renpy.loadable(cidade_arquivo(rw_cv_id)), rw_cv_id
                assert renpy.image_size(cidade_arquivo(rw_cv_id)) == (1920, 1080), rw_cv_id
                assert renpy.has_image("bg cidade_" + rw_cv_id, exact=True), rw_cv_id
                assert rw_cv_p["falas"] and set(rw_cv_p["luz"]) <= set(CIDADE_SEMPRE), rw_cv_id
                assert rw_cv_p.get("lugar") is None or rw_cv_p["lugar"] in MAPA_LUGARES, rw_cv_id
                assert all([0.0 <= v <= 1.0 for v in rw_cv_p["olhar"][:2] + rw_cv_p["olhar"][3:5]]), rw_cv_id
                assert min(rw_cv_p["olhar"][2], rw_cv_p["olhar"][5]) >= 1.0, rw_cv_id
                assert rw_audio_resolve("bg cidade_" + rw_cv_id, "saude", "scene_2_escritorio") is not None, rw_cv_id
            for rw_cv_p in CIDADE_PASSANTES.values():
                assert renpy.loadable("images/cidade/passante_%s.webp" % rw_cv_p[0])

    testcase empregos_tem_caminho_em_toda_hora:
        # Casa e trabalho das três rotas: sempre há trajeto e fachada para a hora.
        python:
            for rw_cv_l in ("predio_projeto", "casarao", "torre_vertice"):
                for rw_cv_h in CIDADE_SEMPRE:
                    for rw_cv_de, rw_cv_para in (("republica", rw_cv_l), (rw_cv_l, "republica")):
                        rw_cv_m = im_trajeto_lugares(rw_cv_de, rw_cv_para)[1]
                        assert cidade_opcoes(rw_cv_m, luz=rw_cv_h, de=rw_cv_de, para=rw_cv_para), (rw_cv_de, rw_cv_para, rw_cv_h)
                        assert cidade_opcoes("fachada", rw_cv_para, luz=rw_cv_h), (rw_cv_para, rw_cv_h)
            # A ponte só aparece para quem vai ao campus ou volta dele.
            assert "transito_ponte_manha" in cidade_opcoes("onibus", luz="manha", de="republica", para="predio_projeto")
            assert "transito_ponte_manha" not in cidade_opcoes("onibus", luz="manha", de="republica", para="casarao")
            assert not any([CIDADE_PLANOS[p].get("chuva") for p in cidade_opcoes("onibus", luz="manha")])

    testcase repetir_nao_repete_figura_nem_cansa:
        $ rw_cv_antes = (game_hour, game_minute, energia_diaria, im_minutos)
        run Jump("rw_cv_trajetos")
        pause until "Antes do trajeto."
        advance until "Primeira chegada."
        $ rw_cv_um = list(cidade_vistos)
        assert eval len(rw_cv_um) == 2 and rw_cv_um[1] == "torre_manha_gente"
        advance until "Segunda chegada."
        assert eval cidade_vistos[-2] != rw_cv_um[0] and CIDADE_PLANOS[cidade_vistos[-2]]["tipo"] == "metro"
        $ rw_cv_dois = list(cidade_vistos)
        advance until "Terceira chegada."
        assert eval CIDADE_PLANOS[cidade_vistos[-1]]["tipo"] == "metro" and cidade_vistos[-1] not in (rw_cv_um[0], rw_cv_dois[-2])
        advance until "Quarta chegada."
        assert eval cidade_vistos[-1] == "torre_manha_gente"
        assert eval (game_hour, game_minute, energia_diaria, im_minutos) == rw_cv_antes

    testcase fala_da_cena_entra_no_lugar_da_pronta:
        run Jump("rw_cv_fala")
        advance until "Fala da cena."
        assert eval CIDADE_PLANOS[renpy.get_attributes("bg")[0][7:]]["tipo"] == "metro" or CIDADE_PLANOS[renpy.get_attributes("bg")[0][7:]]["tipo"] == "onibus"
        advance until "Chegada da cena."
        assert eval renpy.showing("bg cidade_casarao_manha_gente")
        advance until "Fim do trajeto com fala."

    testcase salvar_carregar_e_voltar:
        parameter movimento = [True, False]
        $ persistent.vida_movimento = movimento
        $ _preferences.transitions = 2
        run Jump("rw_cv_trajetos")
        pause until "Antes do trajeto."
        advance until eval cidade_vistos
        pause 0.8
        $ renpy._rw_cv_vistos = list(cidade_vistos)
        run FileSave("rw_cidade", confirm=False)
        pause 0.3
        advance until "Primeira chegada."
        run FileLoad("rw_cidade", confirm=False)
        pause until screen "say"
        assert eval cidade_vistos == renpy._rw_cv_vistos and renpy.showing("bg cidade_" + cidade_vistos[-1])
        run Rollback()
        pause until "Antes do trajeto."
        assert eval cidade_vistos == [] and cidade_viagens == {}
        $ del renpy._rw_cv_vistos

    testcase sem_plano_para_a_hora_usa_a_fachada_de_sempre:
        $ set_time(20, 0)
        $ cidade_mostrar("fachada", "aceleradora")
        assert eval renpy.showing("bg aceleradora_exterior_noite")
        assert eval cidade_mostrar("interno", "casarao") is None

# Fotos para olhar: RW_EV_DIR recebe os PNG; RW_CV_IDS escolhe os planos e
# RW_CV_TEMPOS, os segundos de cada quadro (padrão: um quadro a 1,6 s, com a narração).
label rw_cv_fotos:
    $ renpy.dynamic("rw_cv_fila", "rw_cv_tempos", "rw_cv_id", "rw_cv_n")
    $ rw_cv_fila = (_ev_os.environ.get("RW_CV_IDS") or " ".join(CIDADE_PLANOS)).split()
    $ rw_cv_tempos = [float(x) for x in (_ev_os.environ.get("RW_CV_TEMPOS") or "1.6").split()]
    while rw_cv_fila:
        $ rw_cv_id = rw_cv_fila.pop(0)
        $ set_time({"manha": 8, "tarde": 16, "noite": 20}[CIDADE_PLANOS[rw_cv_id]["luz"][0]], 10)
        $ renpy.scene()
        $ renpy.show("bg cidade_" + rw_cv_id)
        with None
        $ rw_cv_n = 0
        while rw_cv_n < len(rw_cv_tempos):
            $ renpy.say(None, "{i}" + CIDADE_PLANOS[rw_cv_id]["falas"][0] + "{/i}{w=%.2f}{nw}" % rw_cv_tempos[rw_cv_n])
            $ ev_foto("%s_%d" % (rw_cv_id, rw_cv_n))
            $ rw_cv_n += 1
    "Fim das fotos."
    return

testsuite cidade_viva_fotos:
    enabled False
    testcase fotos:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 900
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 2
        $ persistent.vida_movimento = True
        run Jump("rw_cv_fotos")
        pause until "Fim das fotos." timeout 900
