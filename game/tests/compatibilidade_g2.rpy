# Save feito dentro das cenas externas antes dos planos de data/planos_g2.rpy. Copie este arquivo
# para 26e1753e e rode g2_base; passe o jogo atual por cima, mantendo os .rpyc, e rode
# g2_carregado com o mesmo --savedir exclusivo. Com RW_EV_DIR definida, cada caso grava duas fotos.
init python:
    CG2_FAVORES = {
        "feira_preparar": ("feira", "preparar", 7, "Pode olhar. Só tem um detalhe"),
        "feira_retorno": ("feira", "retorno", 8, "Chegou. Hoje deixei"),
        "varal_preparar": ("varal_chuva", "preparar", 4, "As molhadas vão para secagem"),
        "varal_retorno": ("varal_chuva", "retorno", 6, "Trouxe as cópias"),
        "animais_preparar": ("animais", "preparar", 5, "Na foto é Jujuba"),
        "animais_retorno": ("animais", "retorno", 6, "A pergunta sobre outros"),
        "animais_passeio": ("animais", "continuidade", 7, "Toda vez que a gente passa por aqui"),
        "copa_combinar": ("copa_aterro", "combinar", 3, "Tem gente que ensaiou"),
        "copa_conferir": ("copa_aterro", "conferir", 4, "Eu chamaria de teste"),
        "copa_remarcar": ("copa_aterro", "remarcar", 6, "E o time que não respondeu"),
        "copa_retorno": ("copa_aterro", "retorno", 7, "Você diz que pensou que fosse um dos times"),
    }

    def cg2_foto(nome):
        import os
        if os.environ.get("RW_EV_DIR"):
            with open("%s/%s.png" % (os.environ["RW_EV_DIR"], nome), "wb") as f:
                f.write(renpy.screenshot_to_bytes((960, 540)))

    def cg2_preparar(semana, poi):
        import renpy.test.testsettings as ts
        ts._test.timeout = 45
        store.im_semana_atual, store.im_bloco_atual, store.im_local = semana, "principal", poi
        for cid in list(AMIGOS_DATA):
            setattr(store, "contato_" + cid, True)
        contacts.update(AMIGOS_DATA)
        set_time(15, 0)
        renpy.hide_screen("quarto_ambiente")
        im_mostrar_local({"poi": poi})

label cg2_favor(f, etapa, semana):
    $ favor_iniciar(f)
    $ favor_escolher("feira", "escolha", "desenho")
    $ favor_escolher("varal_chuva", "composicao", "rodizio")
    $ cg2_preparar(semana, FAVORES_ETAPA_POI[f][etapa])
    call expression "favor_historia_" + f pass (etapa=etapa) from _cg2_favor_chamada
    "Fim do teste de save antigo."
    return

label cg2_passeio:
    $ renpy.hide_screen("quarto_ambiente")
    # O passado de Danilo e a visita real, da suíte convivencia.
    $ rw_cv_passado_danilo()
    $ contato_copa_danilo = True
    call rw_cv_encontro from _cg2_passeio_chamada
    "Fim do teste de save antigo."
    return

testsuite g2_base:
    enabled False
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 0

    testcase favor:
        parameter caso = ["feira_preparar", "feira_retorno", "varal_preparar", "varal_retorno", "animais_preparar", "animais_retorno", "animais_passeio", "copa_combinar", "copa_conferir", "copa_remarcar", "copa_retorno"]
        run Call("cg2_favor", *CG2_FAVORES[caso][:3])
        if eval caso == "animais_passeio":
            advance until screen "choice"
            click id "choice_opcao_0"
        pause until screen "say"
        advance until eval CG2_FAVORES[caso][3] in "".join(str(t) for t in getattr(renpy.get_widget("say", "what"), "text", ()))
        run FileSave(caso, page="g2", confirm=False)
        pause 0.3
        assert eval renpy.can_load("g2-" + caso)

    testcase passeio:
        run Call("cg2_passeio")
        advance until screen "choice"
        run FileSave("passeio", page="g2", confirm=False)
        pause 0.3
        assert eval renpy.can_load("g2-passeio")

testsuite g2_carregado:
    enabled False
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"

    testcase favor:
        parameter caso = ["feira_preparar", "feira_retorno", "varal_preparar", "varal_retorno", "animais_preparar", "animais_retorno", "animais_passeio", "copa_combinar", "copa_conferir", "copa_remarcar", "copa_retorno"]
        run FileLoad(caso, page="g2", confirm=False)
        pause until screen "say"
        pause 0.8
        $ cg2_foto(caso + "-0")
        # Cada um no lugar novo, uma vez só. No passeio o fundo muda na fala seguinte.
        if eval caso != "animais_passeio":
            assert eval _planos_pes() or plano_nome() == "feira_mesa"
        if eval caso.startswith(("feira", "animais_preparar", "animais_retorno", "copa_combinar", "copa_conferir")):
            assert eval plano_nome() in CENARIO_PLANOS and renpy.showing("cenario_meio") == bool(cenario_plano().get("meio"))
        keysym "K_RETURN"
        pause 1.2
        $ cg2_foto(caso + "-1")
        # Do ponto do save até sair da cena, sem erro e devolvendo o fundo.
        run Rollback()
        pause until screen "say"
        assert eval _planos_pes() or plano_nome() in ("feira_mesa", "") or caso == "animais_passeio"

    testcase copa_sai_e_devolve_o_abrigo:
        run FileLoad("copa_retorno", page="g2", confirm=False)
        pause until screen "say"
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until screen "choice"
        click id "choice_opcao_1"
        advance until "Fim do teste de save antigo."
        assert eval plano_nome().startswith("copa_aterro") and not renpy.showing("copa_tomas")

    testcase passeio:
        run FileLoad("passeio", page="g2", confirm=False)
        pause until screen "choice"
        pause 0.8
        $ cg2_foto("passeio-0")
        assert eval len(_planos_pes()) == 1
        click id "choice_opcao_0"
        advance until "Fim do teste de save antigo."
