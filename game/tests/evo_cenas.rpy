# M01 e M04: as cenas que se mexem por dentro. Só anda o que a máscara do esboço marca; rosto e móvel ficam parados.
label rw_cena_viva:
    window hide
    $ renpy.scene()
    $ renpy.show("bg " + rw_cena_nome)
    "Uma cena."
    return

label rw_cena_camera:
    window hide
    $ renpy.scene()
    $ renpy.show("bg " + rw_cena_nome)
    "Sem câmera."
    $ cam25_foco(0.6, 0.45, z=1.10, t=0, prof=0.0, desfoque=0.0)
    "Uma cena."
    $ cam25_sai(t=0)
    return

label rw_cena_final:
    window hide
    $ renpy.scene()
    $ cg_mostrar(rw_cena_nome)
    "Uma foto."
    return

init python:
    def rw_cena_mudou(arte, antes, depois):
        """Pontos que mudaram onde a máscara deixa e onde ela não deixa."""
        efeito = RW_VIVOS[arte][0]
        mascara = renpy.load_surface(efeito[2][-1])
        w, h = mascara.get_size()
        def livre(x, y):
            # A foto da praça tem 1280 de altura e fica presa embaixo.
            if arte == "images/favores/bg/praca_tarde.png":
                y = (y * 1080 // 900 + 200) * 900 // 1280
            c = mascara.get_at((max(0, min(w - 1, w * x // 1600)), max(0, min(h - 1, h * y // 900))))
            # No vidro do ônibus o vermelho marca o passageiro, que não se mexe.
            if efeito[0] == "chuva":
                return c[1] > 8 and c[0] < 200
            return (c[1] if efeito[0] == "sol" else max(c[:3])) > 4
        dentro = fora = 0
        for (x, y), cor in antes.items():
            if max(abs(a - b) for a, b in zip(cor, depois[x, y])) > 8:
                if any(livre(x + i, y + j) for i in (-6, 0, 6) for j in (-6, 0, 6)):
                    dentro += 1
                else:
                    fora += 1
        return dentro, fora

testsuite evo_cenas:
    setup:
        $ _test.timeout = 20
    teardown:
        $ _test.timeout = 45
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ _preferences.text_cps = 0
        $ hud_avisos_limpar()
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
    after testcase:
        $ persistent.vida_movimento = True

    testcase mexe_so_o_marcado:
        parameter fundo = ["startup_coworking_janela", "startup_coworking_janela_tarde", "startup_coworking_janela_noite", "startup_terraco_noite", "sala_servidores", "cidade_onibus_janela_chuva", "quarto_manha", "quarto_noite",
            "compasso_escritorio_janela_poente", "demo_day_auditorio", "favor_praca_tarde"]
        $ rw_cena_nome = fundo
        run Jump("rw_cena_viva")
        pause until "Uma cena."
        pause 0.3
        assert eval rw_movimento_ativo() is not None and rw_movimento_ativo().modelos and not rw_movimento_ativo().falhou
        screenshot rw_insp.cap("%s_1" % fundo)
        $ rw_cena_a = rw_vivo_pontos()
        pause 1.6
        screenshot rw_insp.cap("%s_2" % fundo)
        $ rw_cena_b = rw_vivo_pontos()
        pause 2.0
        screenshot rw_insp.cap("%s_3" % fundo)
        $ rw_cena_c = rw_vivo_pontos()
        # Com a escolha aberta tudo para; desligado, é a ilustração.
        $ rw_movimento_parar("teste")
        pause 0.6
        $ rw_cena_d = rw_vivo_pontos()
        pause 0.4
        assert eval rw_vivo_pontos() == rw_cena_d
        $ rw_movimento_seguir("teste")
        $ persistent.vida_movimento = False
        $ renpy.restart_interaction()
        pause 0.5
        screenshot rw_insp.cap("%s_parado" % fundo)
        $ rw_cena_e = rw_vivo_pontos()
        $ rw_cena_mexeu = [rw_cena_mudou(RW_VIVOS_FUNDOS[fundo], rw_cena_a, p) for p in (rw_cena_b, rw_cena_c, rw_cena_e)]
        $ print("CENA", fundo, rw_cena_mexeu)
        # Com sol, a poeira anda no ar por cima da sala: aí só vale o que a máscara deixa.
        assert eval rw_cena_mexeu[0][0] + rw_cena_mexeu[1][0] > 0
        assert eval len(RW_VIVOS[RW_VIVOS_FUNDOS[fundo]]) > 1 or not any(fora for dentro, fora in rw_cena_mexeu)

    testcase o_poente_mexe_como_a_tarde:
        parameter fundo = ["escritorio_interior_tarde_ocupado", "central_atendimento_tarde", "compasso_escritorio_tarde_ocupado"]
        $ rw_cena_nome = fundo
        $ set_time(14, 0)
        run Jump("rw_cena_viva")
        pause until "Uma cena."
        pause 1.0
        $ rw_cena_a = rw_vivo_pontos()
        pause 1.6
        $ rw_cena_dia = sum(rw_cena_a[p] != c for p, c in rw_vivo_pontos().items())
        $ set_time(18, 0)
        run Jump("rw_cena_viva")
        pause until "Uma cena."
        pause 1.0
        $ rw_cena_a = rw_vivo_pontos()
        pause 1.6
        $ rw_cena_poente = sum(rw_cena_a[p] != c for p, c in rw_vivo_pontos().items())
        screenshot rw_insp.cap("poente_%s" % fundo)
        assert eval rw_cena_dia > 20 and rw_cena_poente > rw_cena_dia * .4
        # Carregar devolve as variáveis ao começo da fala: as medidas esperam fora do jogo.
        $ renpy._rw_cena_horas = (rw_cena_dia, rw_cena_poente)
        run FileSave("rw_cena_poente", confirm=False)
        pause 0.3
        run FileLoad("rw_cena_poente", confirm=False)
        pause until "Uma cena."
        pause 1.0
        $ rw_cena_a = rw_vivo_pontos()
        pause 1.6
        $ rw_cena_carga = sum(rw_cena_a[p] != c for p, c in rw_vivo_pontos().items())
        $ print("POENTE", fundo, renpy._rw_cena_horas, rw_cena_carga)
        assert eval rw_cena_carga > renpy._rw_cena_horas[0] * .4

    testcase a_camera_nao_apaga_o_movimento:
        # A câmera 2.5D troca o móvel da frente e o fundo do quarto: luz, vapor, folha e cortina continuam.
        parameter fundo = ["sala_servidores_neide", "copa_torre_maquina", "quarto_manha"]
        $ rw_cena_nome = fundo
        run Jump("rw_cena_camera")
        pause until "Sem câmera."
        advance
        pause until "Uma cena."
        pause 1.0
        assert eval cam25_camera and (not cenario_meio() or "perto" in renpy.get_attributes("cenario_meio"))
        $ rw_cena_mudancas = 0
        $ rw_cena_a = rw_vivo_pontos()
        pause 0.7
        $ rw_cena_mudancas += sum(rw_cena_a[p] != c for p, c in rw_vivo_pontos().items())
        pause 1.1
        $ rw_cena_mudancas += sum(rw_cena_a[p] != c for p, c in rw_vivo_pontos().items())
        $ print("CAMERA", fundo, rw_cena_mudancas)
        screenshot rw_insp.cap("camera_%s" % fundo)
        assert eval rw_cena_mudancas > 20

    testcase confete_por_tras:
        parameter rota = ["saude", "startup", "corporativo"]
        $ rw_cena_nome = "final_equipe_" + rota
        run Jump("rw_cena_final")
        pause until "Uma foto."
        # O confete cai por 9 segundos. Mede no começo, antes da captura, que demora com o computador cheio.
        pause 0.8
        $ rw_cena_a = rw_vivo_pontos()
        screenshot rw_insp.cap("final_%s_1" % rota)
        pause 1.2
        screenshot rw_insp.cap("final_%s_2" % rota)
        $ rw_cena_b = rw_vivo_pontos()
        pause 7.5
        $ rw_cena_c = rw_vivo_pontos()
        screenshot rw_insp.cap("final_%s_fim" % rota)
        $ rw_cena_mexeu = [rw_cena_mudou("images/cgs/final_equipe_%s.png" % rota, rw_cena_c, p) for p in (rw_cena_a, rw_cena_b)]
        $ print("CENA", rota, rw_cena_mexeu)
        assert eval rw_cena_mexeu[0][0] > 0 and not any(fora for dentro, fora in rw_cena_mexeu)
