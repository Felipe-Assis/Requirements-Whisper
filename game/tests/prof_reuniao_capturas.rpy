# Fotos da sala de reuniões da torre (rota corporativa) para o antes e depois.
# Fora do build. RW_EV_DIR = pasta das fotos. O caso "camera" grava a câmera
# andando. O "antes" só se repete no commit anterior ao desta sala.
testsuite prof_reuniao_capturas:
    enabled False
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 120
            renpy._ev_prefs = (persistent.vida_movimento, _preferences.text_cps, _preferences.transitions)
            persistent.vida_movimento = True
            _preferences.text_cps = 0
            _preferences.transitions = 2
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "corporativo"

    after testcase:
        python hide:
            persistent.vida_movimento, _preferences.text_cps, _preferences.transitions = renpy._ev_prefs

    testcase entrevista:
        run Jump("co_05_entrevista")
        advance until "Lembra do combinado: você conduz"
        pause 1.8
        $ ev_foto("1-valeria")
        advance until "Bom dia! Eu tenho até"
        pause 1.8
        $ ev_foto("2-rosangela")
        advance until "Fala, pessoal"
        pause 1.8
        $ ev_foto("3-edson")
        advance until "Três pares de olhos"
        pause 1.8
        $ ev_foto("4-tres")
        advance until screen "choice"
        click "Peço que contem a última vez"
        advance until "No outro dia cedo eu liguei"
        # O aviso da resposta some antes: o teste lê mais rápido que a pessoa.
        pause 6.0
        $ ev_foto("5-episodio")
        advance until "franze a testa"
        pause 1.8
        $ ev_foto("6-rosangela-relogio")
        advance until screen "choice"
        click "Pergunto o que ele precisa conseguir fazer"
        pause until screen "say"
        advance until screen "choice"
        click "Pergunto o que cada um quer evitar"
        pause until screen "say"
        advance until screen "choice"
        click "Agradeço aos dois juntos"
        pause until screen "say"
        advance until "Antes de sair, os dois"
        pause 1.8
        $ ev_foto("7-despedida")
        advance until "Agora passa tudo para o notebook"
        pause 1.8
        $ ev_foto("8-fim")

    # A câmera se aproxima de Edson.
    testcase camera:
        enabled False
        run Jump("co_05_entrevista")
        advance until screen "choice"
        click "Peço que contem a última vez"
        advance until "Liguei pra central de manhã"
        pause 6.0
        advance until "No outro dia cedo eu liguei"
        $ renpy.show_screen("ev_trava")
        $ renpy._cam25_gravador.inicia(_ev_os.environ["RW_EV_DIR"], "anima")
        $ renpy._cam25_gravador.fala(60)
        pause until eval not renpy._cam25_gravador.restante
        $ renpy._cam25_gravador.termina()
        $ renpy.hide_screen("ev_trava")
