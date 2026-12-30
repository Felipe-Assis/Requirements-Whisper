# Monitores acesos (M05): conteúdo certo para a semana e a hora, só dentro da tela, e o botão que desliga.
label rw_telas_cena:
    window hide
    $ renpy.scene()
    $ agenda_semana_atual = rw_tela_caso[1]
    $ set_time(rw_tela_caso[2], 0)
    $ renpy.show("bg " + rw_tela_caso[0])
    "Um monitor."
    return

init python:
    def rw_telas_faltas():
        """Todo conteúdo da tabela tem quadros, arquivo e tela que o mostra."""
        faltas = []
        for arte, dados in RW_TELAS["artes"].items():
            for momento in RW_TELAS_MOMENTOS[dados["cena"]]:
                for tela, _cantos, luz in dados["telas"]:
                    for chave, _dura in rw_telas_conteudo(dados["cena"], momento, tela):
                        q = RW_TELAS["quadros"].get(chave)
                        if not q or not renpy.loadable(RW_TELAS_PASTA + q["folha"]) or luz > 8:
                            faltas.append((arte, momento, tela, chave))
        return faltas

    def rw_telas_iguais(antes, depois):
        """Fora das telas a luz só muda de leve; dentro delas o conteúdo muda. (mudou dentro, mudou muito fora)"""
        dados = rw_movimento_ativo().dados
        x0, y0, w, h = dados["recorte"]
        caixas = [(min(x for x, y in c), min(y for x, y in c), max(x for x, y in c), max(y for x, y in c)) for _t, c, _l in dados["telas"]]
        dentro = fora = 0
        for (x, y), cor in antes.items():
            d = max(abs(a - b) for a, b in zip(cor, depois[x, y]))
            ax, ay = x * w / 1600.0, y * h / 900.0
            if any(a - 4 <= ax <= c + 4 and b - 4 <= ay <= e + 4 for a, b, c, e in caixas):
                dentro += d > 8
            else:
                fora += d > 60
        return dentro, fora

testsuite evo_monitores:
    setup:
        $ _test.timeout = 20
    teardown:
        $ _test.timeout = 5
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

    testcase tudo_tem_quadro:
        $ print("FALTAS", rw_telas_faltas()[:5])
        assert eval not rw_telas_faltas()

    testcase nada_adianta_a_historia:
        # A lista que trava em 1000 pacientes só aparece depois do teste final, às 13h30 da última quarta.
        $ agenda_semana_atual = 8
        $ set_time(9, 0)
        assert eval rw_telas_momento("saude7") == "teste" and rw_telas_momento("startup7") == "teste" and rw_telas_momento("compasso7") == "no_ar"
        $ set_time(13, 38)
        assert eval rw_telas_momento("saude7") == "trava" and rw_telas_momento("startup7") == "lancamento"
        $ set_time(23, 30)
        assert eval rw_telas_momento("compasso7") == "janela"
        $ agenda_semana_atual = 3
        assert eval rw_telas_momento("saude7") == "noite" and rw_telas_momento("central7") == "comum"
        $ set_time(10, 0)
        assert eval all(rw_telas_momento(c) == "papel" for c in ("saude7", "startup7", "compasso7"))

    testcase acende_e_para:
        parameter caso = [("escritorio_interior_manha_ocupado", 3, 9), ("escritorio_interior_tarde_ocupado", 6, 15), ("escritorio_interior_tarde_ocupado", 8, 14),
            ("escritorio_interior_noite_ocupado", 7, 20), ("startup_coworking_aberto", 2, 10), ("startup_coworking_tarde", 8, 14), ("startup_coworking_noite", 7, 20),
            ("compasso_escritorio_aberto", 1, 9), ("compasso_escritorio_tarde_ocupado", 6, 15), ("compasso_escritorio_noite_ocupado", 8, 23),
            ("central_atendimento_tarde", 6, 15), ("central_atendimento_noite", 4, 19)]
        $ rw_tela_caso = caso
        run Jump("rw_telas_cena")
        pause until "Um monitor."
        pause 0.8
        assert eval isinstance(rw_movimento_ativo(), RwTelas) and rw_movimento_ativo().modelos and not rw_movimento_ativo().falhou
        screenshot rw_insp.cap("%s_%d_1" % caso[:2])
        $ rw_tela_a = rw_vivo_pontos()
        pause 4.0
        screenshot rw_insp.cap("%s_%d_2" % caso[:2])
        $ rw_tela_b = rw_vivo_pontos()
        $ rw_movimento_parar("teste")
        pause 0.8
        $ rw_tela_c = rw_vivo_pontos()
        pause 1.2
        assert eval rw_vivo_pontos() == rw_tela_c
        $ rw_movimento_seguir("teste")
        $ persistent.vida_movimento = False
        $ renpy.restart_interaction()
        pause 0.5
        screenshot rw_insp.cap("%s_%d_parado" % caso[:2])
        $ rw_tela_d = rw_vivo_pontos()
        $ rw_tela_mexeu, rw_tela_acendeu = rw_telas_iguais(rw_tela_a, rw_tela_b), rw_telas_iguais(rw_tela_a, rw_tela_d)
        $ print("TELAS", caso, rw_tela_mexeu, rw_tela_acendeu)
        # Um grão da poeira do sol pode cair num ponto medido; luz vazando mudaria dezenas.
        assert eval rw_tela_acendeu[0] > 0 and rw_tela_mexeu[1] <= 2
