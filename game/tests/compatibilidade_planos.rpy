# Save feito antes dos dois planos de cada sala. Copie este arquivo para
# e6563980, compile e rode planos_base; passe o jogo atual por cima, mantendo os
# .rpyc, e rode planos_carregado com o mesmo --savedir exclusivo.
# Com RW_EV_DIR definida, cada caso também grava uma foto.
init python:
    def rw_planos_foto(nome):
        import os
        if os.environ.get("RW_EV_DIR"):
            with open("%s/%s.png" % (os.environ["RW_EV_DIR"], nome), "wb") as f:
                f.write(renpy.screenshot_to_bytes(None))

    def rw_planos_fundo():
        return " ".join(renpy.get_attributes("bg", layer="master") or ())

    def rw_planos_zoom(tag):
        d, z = renpy.game.context().scene_lists.get_displayable_by_tag("master", tag), 1.0
        while isinstance(d, renpy.display.motion.Transform):
            d, z = d.child, z * d.state.zoom
        return z

testsuite planos_base:
    enabled False
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 0

    testcase joice:
        $ chosen_job = "saude"
        $ joice_apresentar()
        $ set_time(*im_dados(1)["inicio"])
        $ im_iniciar(1)
        $ im_local = "joice_campus"
        run Call("im_executar", 1, ("acao", "joice_campus", "conversar", "joice"))
        advance until "É um estudo para a minha coleção"
        run FileSave("joice", page="planos", confirm=False)
        pause 0.3
        assert eval renpy.can_load("planos-joice")

    testcase entrevista:
        $ chosen_job = "corporativo"
        run Jump("co_05_entrevista")
        advance until screen "choice"
        run FileSave("entrevista", page="planos", confirm=False)
        pause 0.3
        assert eval renpy.can_load("planos-entrevista")

    testcase andar:
        $ chosen_job = "corporativo"
        run Jump("co_01_chegada")
        advance until screen "cena_olhar"
        run FileSave("andar", page="planos", confirm=False)
        pause 0.3
        assert eval renpy.can_load("planos-andar")

    testcase sala_saude:
        $ chosen_job = "saude"
        run Jump("scene_2_escritorio")
        advance until screen "cena_olhar"
        run FileSave("sala_saude", page="planos", confirm=False)
        pause 0.3
        assert eval renpy.can_load("planos-sala_saude")

    testcase cafe:
        $ chosen_job = "saude"
        run Jump("scene_8_cafe_informal")
        advance until screen "choice"
        run FileSave("cafe", page="planos", confirm=False)
        pause 0.3
        assert eval renpy.can_load("planos-cafe")

    testcase deploy:
        $ chosen_job = "saude"
        run Jump("scene_20_deploy_final")
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until eval renpy.showing("developer_ai")
        run FileSave("deploy", page="planos", confirm=False)
        pause 0.3
        assert eval renpy.can_load("planos-deploy")

    testcase refeitorio:
        $ chosen_job = "saude"
        run Jump("scene_11_almoco_equipe")
        advance until screen "cena_olhar"
        click id "cena_olhar_seguir"
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until screen "choice"
        run FileSave("refeitorio", page="planos", confirm=False)
        pause 0.3
        assert eval renpy.can_load("planos-refeitorio")

testsuite planos_carregado:
    enabled False
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"

    testcase joice:
        run FileLoad("joice", page="planos", confirm=False)
        pause until screen "say"
        pause 1.0
        $ rw_planos_foto("joice-0-carregado")
        advance until screen "choice"
        click "Continuar a conversa"
        advance until "Ela gira uma folha"
        pause 1.0
        $ rw_planos_foto("joice-1-riso")
        assert eval abs(rw_planos_zoom("joice") - 0.88) < 0.01
        advance until screen "choice"
        click "Olhar os rascunhos"
        pause 1.0
        $ rw_planos_foto("joice-2-escolha")

    testcase entrevista:
        run FileLoad("entrevista", page="planos", confirm=False)
        pause until screen "choice"
        pause 1.0
        $ rw_planos_foto("entrevista-0-carregado")
        click "Peço que contem a última vez"
        pause 1.0
        $ rw_planos_foto("entrevista-1-valeria")
        assert eval rw_planos_fundo() == "torre_reuniao_mesa"
        assert eval renpy.showing("co_supervisora mesa_neutral") and renpy.showing("co_solicitante mesa_neutral")
        advance until "franze a testa"
        pause 1.0
        $ rw_planos_foto("entrevista-2-rosangela")
        # Escala da pessoa na tela: o zoom do lugar não pode contar duas vezes.
        assert eval abs(rw_planos_zoom("co_supervisora") - 0.4967) < 0.01 and abs(rw_planos_zoom("co_solicitante") - 0.7292) < 0.01

    testcase andar:
        run FileLoad("andar", page="planos", confirm=False)
        pause until screen "cena_olhar"
        pause 1.0
        $ rw_planos_foto("andar-0-carregado")
        assert eval rw_planos_fundo() == "compasso_escritorio_chegada" and renpy.showing("cenario_meio")
        click id "cena_olhar_calendario"
        pause 0.5
        $ rw_planos_foto("andar-1-calendario")
        keysym "K_ESCAPE"
        click id "cena_olhar_seguir"
        pause until not screen "cena_olhar"
        pause 1.0
        $ rw_planos_foto("andar-2-depois")

    testcase sala_saude:
        run FileLoad("sala_saude", page="planos", confirm=False)
        pause until screen "cena_olhar"
        pause 1.0
        $ rw_planos_foto("sala_saude-0-carregado")

    testcase cafe:
        run FileLoad("cafe", page="planos", confirm=False)
        pause until screen "choice"
        pause 1.0
        $ rw_planos_foto("cafe-0-carregado")
        click "Pergunto sobre experiências"
        pause 1.0
        $ rw_planos_foto("cafe-1-escolha")

    testcase deploy:
        run FileLoad("deploy", page="planos", confirm=False)
        pause until screen "say"
        pause 1.0
        $ rw_planos_foto("deploy-0-carregado")
        advance
        pause 1.0
        $ rw_planos_foto("deploy-1-seguinte")

    testcase refeitorio:
        run FileLoad("refeitorio", page="planos", confirm=False)
        pause until screen "choice"
        pause 1.0
        $ rw_planos_foto("refeitorio-0-carregado")
        click id "choice_opcao_0"
        pause 1.0
        $ rw_planos_foto("refeitorio-1-escolha")
