# M03: momentos de história. Precisa do encaixe nas cenas (provas/1a/aplicar-encaixes.py).
label rw_gesto_cena:
    window hide
    $ renpy.scene()
    $ renpy.show("bg " + rw_cena_nome)
    "Um momento."
    return

label rw_gesto_trecho:
    window hide
    $ renpy.scene()
    $ renpy.show("bg campus_sala_dia")
    call expression rw_cena_nome from _rw_gesto_trecho
    "Fim do trecho."
    return

label rw_gesto_pausa:
    window hide
    scene bg startup_coworking_janela
    show co_dev neutral at center_zoom
    "Antes."
    $ rw_pausa_comeca()
    "Todos parados."
    $ rw_pausa_termina()
    "De volta."
    return

init python:
    def rw_gesto_sem_cabo():
        # Nem a faixa de água: ela segue andando depois que a palmeira passa.
        return {p: c for p, c in rw_vivo_pontos().items() if not (680 <= p[0] <= 890 and 215 <= p[1] <= 310)
            and not (p[0] >= 540 and 432 <= p[1] <= 480)}

    def rw_gesto_palmeira(antes, depois):
        """A palmeira passa à esquerda, até 540. À direita, a copa tem vento o tempo todo."""
        return [p for p in rw_gesto_mudou(antes, depois) if p[0] < 540]

    def rw_gesto_mudou(antes, depois):
        """Os pontos que mudaram mais do que a claridade e o reflexo da janela mudam."""
        return [p for p, c in antes.items() if max(abs(i - j) for i, j in zip(c, depois[p])) > 16]

    def rw_gesto_claro(pontos, x0, x1):
        v = [sum(c) for (x, y), c in pontos.items() if x0 <= x < x1]
        return sum(v) / float(len(v))

testsuite evo_gestos:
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

    # A respiração e o som são provados em evo_telas; aqui, o rosto e o lugar vivo.
    testcase na_pausa_ninguem_pisca:
        run Jump("rw_gesto_pausa")
        advance until "Todos parados."
        pause 1.2
        $ rw_cena_a = rw_vivo_pontos()
        pause 3.5
        assert eval rw_vivo_pontos() == rw_cena_a
        advance until "De volta."
        pause 1.0
        $ rw_cena_a = rw_vivo_pontos()
        pause 1.3
        assert eval rw_vivo_pontos() != rw_cena_a

    testcase a_palmeira_passa_uma_vez:
        # O bondinho, a água e o reflexo do vidro seguem: eles ficam fora da conta.
        $ rw_cena_nome = "cidade_onibus_janela_tarde"
        run Jump("rw_gesto_cena")
        pause until "Um momento."
        pause 0.1
        $ rw_cena_a = rw_gesto_sem_cabo()
        screenshot rw_insp.cap("palmeira_antes")
        pause 4.2
        $ rw_cena_b = rw_gesto_sem_cabo()
        screenshot rw_insp.cap("palmeira_depois")
        pause 0.6
        assert eval not rw_gesto_palmeira(rw_cena_b, rw_gesto_sem_cabo())
        $ rw_cena_mexeu = rw_gesto_palmeira(rw_cena_a, rw_cena_b)
        $ print("PALMEIRA", len(rw_cena_mexeu))
        assert eval len(rw_cena_mexeu) > 100

    testcase a_festa_perde_luz_e_volta:
        $ rw_cena_nome = "startup_terraco_mureta"
        run Jump("rw_gesto_cena")
        pause until "Um momento."
        pause 0.4
        $ rw_cena_a = rw_vivo_pontos()
        $ rw_gesto("festa_baixa")
        pause 2.4
        $ rw_cena_b = rw_vivo_pontos()
        screenshot rw_insp.cap("festa_baixa")
        $ rw_gesto("festa_volta")
        pause 1.4
        $ rw_cena_c = rw_vivo_pontos()
        $ print("FESTA", [round(rw_gesto_claro(p, *f), 1) for p in (rw_cena_a, rw_cena_b, rw_cena_c) for f in ((0, 480), (1200, 1600))])
        assert eval rw_gesto_claro(rw_cena_b, 1200, 1600) < .92 * rw_gesto_claro(rw_cena_a, 1200, 1600)
        assert eval abs(rw_gesto_claro(rw_cena_b, 0, 480) - rw_gesto_claro(rw_cena_a, 0, 480)) < 2
        assert eval abs(rw_gesto_claro(rw_cena_c, 1200, 1600) - rw_gesto_claro(rw_cena_a, 1200, 1600)) < 2

    testcase a_foto_do_varal_balanca_e_assenta:
        $ RW_GESTOS["varal"] = renpy.display.core.get_time() - 1.0
        assert eval rw_gesto_foto(0, 3)[0] < -4 and rw_gesto_foto(0, 3)[1]
        $ RW_GESTOS["varal"] = renpy.display.core.get_time() - 3.0
        assert eval rw_gesto_foto(2, 3) == (0.0, False)
        $ RW_GESTOS["varal"] = renpy.display.core.get_time() - 1.0
        $ persistent.vida_movimento = False
        assert eval rw_gesto_foto(0, 3) == (0.0, False)

    testcase o_celular_da_mae:
        $ chosen_job = "startup"
        $ rw_cena_nome = "evolucao_vinicius_palco"
        run Jump("rw_gesto_trecho")
        advance until "Quem descobriu"
        pause 0.3
        keysym "K_RETURN"
        pause until eval renpy.showing("cg_detalhe_celular", layer="cg")
        assert eval cg_ativa == "st_vinicius_palco"
        pause 1.3
        screenshot rw_insp.cap("celular")
        advance until "Fim do trecho."
        assert eval not renpy.showing("cg_detalhe_celular", layer="cg")

    testcase a_tirinha_sai:
        $ rw_cena_nome = "momento_o_aviso"
        run Jump("rw_gesto_trecho")
        advance until screen "momento_aviso_papel"
        pause 0.3
        click id "aviso_tirinha"
        pause 0.2
        screenshot rw_insp.cap("tirinha_desce")
        pause until "Você arranca uma tirinha"

    testcase desligado_corta_direto:
        $ persistent.vida_movimento = False
        $ rw_cena_nome = "momento_o_aviso"
        run Jump("rw_gesto_trecho")
        advance until screen "momento_aviso_papel"
        pause 0.3
        click id "aviso_tirinha"
        pause 0.2
        assert not screen "momento_aviso_papel"
