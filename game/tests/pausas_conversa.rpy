# As cinco pausas da história: o sinal de continuar na tela, ninguém preso e nenhum requisito a menos.
init python in rw_pc:
    import store

    def cena(rota, semana):
        store.chosen_job = rota
        store.im_semana_atual = semana
        store.joice_conhecida = True

    def volume(canal):
        return store.renpy.audio.audio.get_channel(canal).context.secondary_volume

    def fala(trecho):
        return trecho in (store._last_say_what or "")

testsuite pausas_conversa:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 60
            persistent.texto_maior = False
            persistent.vida_movimento = True
            _preferences.transitions = 2
            _preferences.text_cps = 0
            _preferences.afm_enable = False
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ player_name = "Ana"
        $ player_gender = "Feminino"

    after testcase:
        $ _preferences.afm_enable = False
        $ persistent.texto_maior = False

    testcase doutoras:
        parameter espera = [True, False]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_pc.cena("saude", 2)
        run Jump("scene_6_entrevista_stakeholders")
        advance until screen "choice"
        click "Peço que contem uma situação recente"
        advance until eval rw_pc.fala("Perdi tudo.") and renpy.get_screen("choice")
        if eval espera:
            click "(Esperar.)"
            pause until screen "pausa_conversa"
            assert not screen "say"
            pause 2.2
            screenshot rw_insp.cap("pausa_nathalia", maior)
            click id "pausa_continuar"
            advance until "Umas três respostas eu pus de cabeça"
            assert not screen "pausa_conversa"
            advance until "A gente confere no retorno"
        else:
            click "E o que mais atrapalhou"
        advance until "sistema nem mostra quais campos" timeout 20
        assert eval saude_pausa_nathalia == espera
        advance until eval rw_pc.fala("ficha de papel") and renpy.get_screen("choice")
        if eval espera:
            click "(Esperar.)"
            pause until screen "pausa_conversa"
            pause 2.2
            screenshot rw_insp.cap("pausa_michelle", maior)
            advance until "É isso. Pode perguntar."
        else:
            click "(Seguir com"
        advance until "salvar automaticamente durante o preenchimento"
        assert eval not renpy.get_screen("pausa_conversa")

    testcase bia:
        parameter caminho = ["silencio", "insiste", "dias", "botao"]
        $ rw_pc.cena("startup", 2)
        run Jump("st_05_entrevista")
        advance until screen "choice"
        click "você pode contar a última vez"
        advance until eval rw_pc.fala("três dias sem usar") and renpy.get_screen("choice")
        if eval caminho in ("silencio", "insiste"):
            click "(Ficar em silêncio.)"
            pause until screen "pausa_conversa"
            pause 2.2
            screenshot rw_insp.cap("pausa_bia")
            advance until "Foi vergonha"
            advance until screen "choice"
            if eval caminho == "insiste":
                click "(Continuar em silêncio.)"
                pause until screen "pausa_conversa"
                advance until "Quer mais água, Bia"
            else:
                click "Isso ajuda muito"
        elif eval caminho == "dias":
            click "E o que você fez"
        else:
            click "Um botão de apagar"
        advance until screen "choice"
        click "Pergunto o que ela precisa"
        advance until "A pessoa pode excluir um gasto"

    testcase sem_escolha:
        parameter (rota, semana, alvo, antes, depois, foto) = [
            ("startup", 6, "st_16b_duas_noites", "duzentos e doze inscritos", "confiaram em mim", "pausa_caiu"),
            ("corporativo", 6, "co_16b_chamado", "Edson falso", "Quem atendeu fez o que eu cobro", "pausa_incidente")]
        $ rw_pc.cena(rota, semana)
        run Jump(alvo)
        if eval rota == "startup":
            advance until screen "choice"
            click "Ia, sim."
        advance until eval rw_pc.fala(antes)
        $ rw_pc_ganho = rw_audio_music_gain
        advance until screen "pausa_conversa"
        assert not screen "say"
        pause 2.2
        assert eval rw_pc.volume("music") == 0.0
        assert eval (rw_pc.volume("rw_ambience") == 0.0) == (rota == "corporativo")
        assert eval rw_pausa == (rota == "corporativo")
        screenshot rw_insp.cap(foto)
        # Salvar, seguir e carregar no meio da pausa: o silêncio é o mesmo.
        run FileSave("rw_pausa", confirm=False)
        advance until eval rw_pc.fala(depois)
        pause 0.8
        assert eval rw_pc.volume("music") > 0
        run FileLoad("rw_pausa", confirm=False)
        pause until screen "pausa_conversa" timeout 10
        pause 1.0
        assert eval rw_pc.volume("music") == 0.0
        assert eval (rw_pc.volume("rw_ambience") == 0.0) == (rota == "corporativo")
        run FileDelete("rw_pausa", confirm=False)
        advance until eval rw_pc.fala(depois)
        assert eval rw_audio_music_gain == rw_pc_ganho
        assert eval not rw_pausa
        assert not screen "pausa_conversa"
        pause 0.8
        assert eval rw_pc.volume("rw_ambience") > 0 and rw_pc.volume("music") > 0

    testcase jorge:
        $ rw_pc.cena("corporativo", 4)
        run Jump("co_14_comemoracao")
        advance until screen "choice"
        click "com o bolo"
        advance until eval rw_pc.fala("Eu me aposento em março.") timeout 60
        advance until screen "pausa_conversa"
        pause 2.2
        screenshot rw_insp.cap("pausa_jorge")
        advance until "A sala fica em silêncio"

    # No automático a pausa anda sozinha em cerca de dois segundos.
    testcase automatico:
        $ rw_pc.cena("startup", 6)
        run Jump("st_16b_duas_noites")
        advance until screen "choice"
        click "Ia, sim."
        advance until eval rw_pc.fala("duzentos e doze inscritos")
        advance until screen "pausa_conversa"
        $ _preferences.afm_enable = True
        $ _preferences.afm_time = 15
        run Function(renpy.restart_interaction)
        pause until eval rw_pc.fala("confiaram em mim") timeout 6
