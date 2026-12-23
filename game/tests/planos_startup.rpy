# Planos da rota startup (data/planos_startup.rpy): arte presente, lugares no quadro e som do lugar.
testsuite planos_startup:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    testcase registro_completo:
        assert eval all(renpy.loadable(p[c]) for p in PLANOS_STARTUP.values() for c in ("fundo", "meio") if c in p)
        assert eval all(renpy.has_image("bg " + nome, exact=True) for nome in PLANOS_STARTUP)
        # Em cada lugar o corpo (uns 580 px na arte) cabe na tela, e as três posições usuais têm rosto de quem fala (110 px).
        assert eval all(290 * l[1] <= l[0] <= 1920 - 290 * l[1] for p in PLANOS_STARTUP.values() for l in p["lugares"].values())
        assert eval all(z >= 0.44 for p in PLANOS_STARTUP.values() for x, z in p["pos"].values())
        assert eval all(rw_audio_resolve("bg " + nome, "startup", "st_11_inspecao") for nome in PLANOS_STARTUP)

    testcase entrada_andando_respeita_animacoes:
        parameter ligadas = [True, False]
        $ rw_ps_pref = _preferences.transitions
        $ _preferences.transitions = 2 if ligadas else 0
        run Function(renpy.show, "bg startup_coworking_tarde")
        assert eval st_anda("longe", "corredor").context.context["t"] == (1.1 if im_animacoes_ligadas() else 0)
        $ _preferences.transitions = rw_ps_pref

    testcase lugar_em_cenario_de_save_antigo:
        # O save guarda o cenário de antes; a cena continua pedindo o lugar do plano novo.
        parameter fundo = ["casarao_reuniao_dia", "startup_coworking_manha", "quarto_noite"]
        run Jump("ps_auditorio")
        pause until "Plateia acesa"
        $ renpy.scene()
        $ renpy.show("bg " + fundo)
        assert eval all(200 <= st_lugar(n).context.context["x"] <= 1720 for p in PLANOS_STARTUP.values() for n in p["lugares"])

    testcase auditorio_escurece_com_as_cadeiras:
        run Jump("ps_auditorio")
        pause until "Plateia acesa"
        assert eval renpy.showing("cenario_meio")
        advance until "Plateia escura"
        assert eval renpy.showing("cenario_meio") and renpy.showing("bg demo_day_auditorio")
        assert eval all(renpy.get_at_list(t, layer="master") for t in ("bg", "cenario_meio"))

label ps_auditorio:
    scene bg demo_day_auditorio
    "Plateia acesa."
    $ st_demoday_luz(0.62)
    "Plateia escura."
    return
