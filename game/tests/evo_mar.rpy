init python:
    def mar_visivel():
        fundo = renpy.game.context().scene_lists.get_displayable_by_tag("master", "bg")
        mares = []
        fundo.visit_all(lambda d: mares.append(d) if isinstance(d, MarVivo) else None)
        return mares[0]

    def mar_quadros():
        import os
        pasta = os.environ.get("RW_MAR_PROVAS")
        planos = [mar_vivo(), mar_vivo("tarde"), mar_vivo("noite"),
            MarVivo("aterro_parque_tarde", "images/bg/aterro_parque_tarde.png"),
            MarVivo("orla", CGS["encontro_orla"]["arquivo"]),
            MarVivo("orla_noite", CGS["encontro_orla_noite"]["arquivo"])]
        for plano in planos:
            areia = plano.luz in ("manha", "tarde", "noite")
            ceus, morros = [], []
            for t in (4.5, 7., 9.) if areia else (2.,):
                plano.ultimo = None
                plano.tempo = t
                if pasta:
                    renpy.render_to_file(plano, os.path.join(pasta, "%s-%s.png" % (plano.luz, t)), st=t)
                quadro = renpy.render_to_surface(plano, st=t)
                assert plano.animado == luz_com_shader(renpy.get_renderer_info()), plano.luz
                if areia:
                    w, h = quadro.get_size()
                    ceus.append([quadro.get_at((x*w//100, y*h//100)) for x in range(48, 98, 2) for y in range(3, 16, 2)])
                    morros.append(quadro.get_at((w*79//100, h//4)))
            if areia:
                assert (ceus[0] != ceus[-1]) == plano.animado, plano.luz
                assert morros[0] == morros[-1], plano.luz

    def mar_prova_parada(recusa):
        def recusar():
            raise RuntimeError("Shader recusado no teste")
        plano = mar_vivo()
        if recusa:
            plano.preparar = recusar
        else:
            # O modelo já veio no save, mas o renderizador atual não o suporta.
            plano.modelo = Model(size=(1920, 1080))
        anterior = store.luz_com_shader
        try:
            store.luz_com_shader = lambda info: recusa
            tela = renpy.render_to_surface(plano)
        finally:
            store.luz_com_shader = anterior
        assert not plano.animado and plano.falhou == recusa
        original = renpy.render_to_surface(plano.original)
        w, h = original.get_size()
        for ponto in ((w//2, h//2), (3*w//4, 2*h//3), (3*w//4, h//10)):
            assert tela.get_at(ponto) == original.get_at(ponto)

    def mar_prova_escrita():
        import os
        pasta = os.environ.get("RW_MAR_PROVAS")
        if not pasta:
            return
        def foto(nome, quadro, t=0.):
            renpy.render_to_file(quadro, os.path.join(pasta, nome + ".png"), st=t)
            assert not quadro.falhou, nome
        foto("desenho", mar_escrito("tarde", "", True, False, True))
        foto("bolso", mar_escrito("tarde", "", True, True, True))
        for inicial in ("A", "É", "W", "I", "M", "Ç", "Ü", "7", "♡"):
            foto("assinatura-" + inicial, mar_escrito("tarde", "JOICE " + inicial, True))
        foto("january", mar_escrito("manha", "JANUARY"))
        for t in (1.8, 2.1, 3.5, 7.5):
            foto("onda-" + str(t), mar_escrito("tarde", "JOICE É", True), t)
            foto("mes-" + str(t), mar_escrito("manha", mar_janeiro()), t)

    def mar_prova(nome):
        import os
        pasta = os.environ.get("RW_MAR_PROVAS")
        if pasta:
            renpy.screenshot(os.path.join(pasta, nome + ".png"))

label mar_teste_praia:
    $ persistent.vida_movimento = True
    $ _preferences.transitions = 2
    $ set_time(mar_hora, 0)
    $ cenario_exibir("praia_areia")
    call cenario_praia_curta from _mar_teste_praia
    menu:
        "Voltar da areia":
            pass
    "Fim do passeio."
    return

testsuite evo_mar:
    before testcase:
        $ _test.timeout = 90
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    teardown:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        $ _test.timeout = 45

    testcase quadros:
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ mar_quadros()
        $ _preferences.transitions = 0

    testcase areia:
        parameter luz = [(8, "manha"), (15, "tarde"), (19, "noite")]
        $ mar_hora = luz[0]
        run Jump("mar_teste_praia")
        pause until "Você desce pelo acesso"
        assert eval renpy.showing("bg praia_areia_" + luz[1])
        assert eval mar_visivel().luz == luz[1]
        pause 0.3
        assert eval mar_visivel().animado == luz_com_shader(renpy.get_renderer_info())
        $ mar_prova(luz[1])
        advance until screen "choice"
        pause 0.4
        $ mar_parada = mar_visivel().tempo
        pause 0.3
        assert eval mar_visivel().tempo == mar_parada
        run FileSave("evo_mar", confirm=False)
        run Rollback()
        pause until "Antes de voltar"
        run FileLoad("evo_mar", confirm=False)
        pause until screen "choice"
        assert eval mar_visivel().luz == luz[1] and renpy.showing("bg praia_areia_" + luz[1])
        pause 0.35
        $ mar_parada = mar_visivel().tempo
        pause 0.25
        assert eval mar_visivel().tempo == mar_parada
        click "Voltar da areia"
        pause until "Fim do passeio."
        pause 0.35
        assert eval mar_visivel().animado == luz_com_shader(renpy.get_renderer_info())
        if eval mar_visivel().animado:
            assert eval mar_visivel().tempo > mar_parada
        run FileDelete("evo_mar", confirm=False)
        $ persistent.vida_movimento = False
        $ renpy.restart_interaction()
        pause 0.2
        assert eval not mar_visivel().animado
        $ _preferences.transitions = 0

    testcase ilustracao_parada:
        parameter recusa = [False, True]
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ mar_prova_parada(recusa)
        $ _preferences.transitions = 0

    testcase virada:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        $ persistent.mar_janeiro_visto = False
        $ persistent.vida_movimento = rota != "startup"
        $ _preferences.transitions = 2
        run Jump("mar_teste_virada")
        advance until screen "mar_passagem" timeout 12
        assert eval "fevereiro" in renpy.get_screen("mar_passagem")._tts(False)
        assert eval renpy.get_screen("mar_passagem").scope["texto"] == "JANEIRO"
        pause until eval renpy.music.get_playing(channel="rw_ambience") == "audio/local/ambience/orla_parque.ogg"
        assert eval not renpy.music.get_playing()
        pause 0.35
        $ mar_prova("virada-" + rota)
        if eval rota == "saude":
            run FileSave("evo_virada", confirm=False)
            run Rollback()
            pause until "Antes da virada."
            run FileLoad("evo_virada", confirm=False)
            pause until screen "mar_passagem"
            run FileDelete("evo_virada", confirm=False)
        if eval rota == "startup":
            pause 3.3
            $ mar_prova("virada-parada-lisa")
        keysym "K_RETURN"
        pause until "Domingo à noite." timeout 10
        assert eval persistent.mar_janeiro_visto and not momento_falta("formula")
        assert eval not rw_audio_in_transit and current_route() == rota
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until "Fim da quarta semana."
        keysym "K_RETURN"
        pause until "Semana repetida." timeout 3
        $ _preferences.transitions = 0

    testcase pular_virada_ja_vista:
        $ persistent.mar_janeiro_visto = True
        run Jump("mar_teste_pulo")
        pause until "Virada pulada." timeout 3

    testcase rubricas:
        python hide:
            def tracos(inicial):
                linhas = []
                desenho = SulcoAreia(mar_letra(inicial), True, True)
                desenho.rubrica(lambda pontos, raio: linhas.append(pontos))
                return repr(linhas)
            nomes = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789ÁÀÂÃÉÊÍÓÔÕÚÜÇÑŁØ"
            formas = {tracos(letra) for letra in nomes}
            assert len(formas) == len(nomes)
            assert tracos("安") == tracos("?") and tracos("?") not in formas
            assert tracos(" E\u0301rico") == tracos("Érica")

    testcase inscricoes:
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ mar_prova_escrita()
        pause .1
        $ _preferences.transitions = 0

    testcase vestido:
        parameter vinculo = ["amizade", "namoro"]
        parameter opcao = [(0, "joice", "Niterói"), (1, "inicial", "querendo pra mim"), (2, "ambos", "zíper"), (3, "olhar", "esqueci")]
        $ namoro_estado = vinculo
        $ persistent.texto_maior = vinculo == "namoro"
        $ persistent.vida_movimento = vinculo == "amizade"
        $ _preferences.transitions = 2
        $ player_name = "Érica"
        $ amizade_joice = 10
        run Jump("mar_teste_joice")
        advance until screen "choice" timeout 20
        if eval opcao[0] == 0:
            pause 0.25
            $ mar_prova("menu-" + vinculo)
            run FileSave("evo_vestido", confirm=False)
            run Rollback()
            pause until "Agora sim."
            run FileLoad("evo_vestido", confirm=False)
            pause until screen "choice"
            run FileDelete("evo_vestido", confirm=False)
        assert eval "Só olhar o desenho" in rw_namoro_menu()
        click id ("choice_opcao_%d" % opcao[0])
        pause until screen "mar_passagem"
        assert eval mar_opcao == opcao[1] and mar_texto == ("JOICE", "É", "JOICE É", "")[opcao[0]]
        assert eval "vestido" in renpy.get_screen("mar_passagem")._tts(False)
        if eval opcao[0] == 2:
            pause 0.25
            $ mar_prova("vestido-" + vinculo)
        if eval opcao[0] == 3:
            keysym "K_LCTRL"
        else:
            keysym "K_RETURN"
        pause until eval opcao[2] in _last_say_what timeout 4
        assert eval amizade_joice == 10 and namoro_estado == vinculo and not namoro_joice_conq
        assert eval not mar_passeio("orla", 7, "livre")
        assert eval not renpy.showing("mar_desenho", layer="cg")
        $ persistent.texto_maior = False
        $ _preferences.transitions = 0

    testcase lugar_e_chuva:
        $ chosen_job = "saude"
        $ game_hour = 19
        assert eval not mar_passeio("orla", 4, "sabado")
        assert eval not mar_passeio("praca", 5, "sabado")
        assert eval not mar_passeio("cafe", 5, "livre")
        assert eval not mar_passeio("orla", 6, "livre")
        assert eval mar_passeio("orla", 5, "sabado") and mar_passeio("orla_noite", 6, "sabado")

label mar_teste_joice:
    $ set_time(17, 30)
    scene bg favor_orla_tarde
    if mar_passeio("orla", 5, "sabado"):
        call mar_joice from _mar_teste_joice
    "Fim da visita."
    return

label mar_teste_virada:
    scene black
    "Antes da virada."
    call momentos_da_semana(4) from _mar_teste_virada
    "Fim da quarta semana."
    call momentos_da_semana(4) from _mar_teste_repetir
    "Semana repetida."
    return

label mar_teste_pulo:
    $ config.skipping = "slow"
    call mar_virada from _mar_teste_pulo
    $ config.skipping = None
    "Virada pulada."
    return

init python:
    def mar_fps_registrar(nome, plano, ligado):
        # O SDK registra o instante após a apresentação do quadro, sem ler a imagem da GPU.
        tempos = renpy.display.interface.frame_times
        duracao = tempos[-1] - tempos[0]
        fps = (len(tempos)-1) / duracao
        # Em janela o driver pode aceitar vários desenhos no mesmo ciclo do monitor.
        ciclos = {int((instante - tempos[0])*60) for instante in tempos}
        renpy.display.log.write("MAR FPS %s %s %s %d intervalos em %.3fs = %.2f | ciclos a 60 Hz: %.2f/s" %
            (nome, "onda" if ligado else "parado", renpy.get_physical_size(), len(tempos)-1, duracao, fps,
             (len(ciclos)-1) / duracao))
        assert renpy.get_physical_size() == (1920, 1080) and duracao > 4.
        assert not plano.falhou
        if isinstance(plano, MarVivo):
            assert plano.animado == ligado and (not ligado or plano.tempo > 2.)
        else:
            assert (plano.modelo is not None) == ligado

label mar_fps_cena:
    window hide None
    $ _preferences.transitions = 2
    $ renpy.set_physical_size((1920, 1080))
    pause 1.0
    python hide:
        for nome in ("praia", "vestido", "janeiro"):
            for ligado in (False, True, True, False):
                persistent.vida_movimento = ligado
                if nome == "praia":
                    plano = mar_vivo()
                elif nome == "vestido":
                    plano = mar_escrito("tarde", "JOICE É", True)
                else:
                    plano = mar_escrito("manha", mar_janeiro())
                renpy.scene()
                renpy.show("bg", what=plano)
                # Mesma solicitação de quadros no controle estático e no plano animado.
                renpy.maximum_framerate(7.)
                renpy.pause(5.8)
                mar_fps_registrar(nome, plano, ligado)
    "Fim da medição."
    return

testsuite evo_mar_fps:
    enabled False

    testcase janela:
        $ _test.timeout = 110
        run Start()
        pause until screen "say"
        run Jump("mar_fps_cena")
        pause until "Fim da medição." timeout 100
        $ _test.timeout = 45
