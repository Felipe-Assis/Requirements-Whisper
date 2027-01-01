# Monitores acesos (M05): conteúdo certo para a etapa da história, só dentro da tela, mesmo sem movimento.
label rw_telas_cena:
    window hide
    $ renpy.scene()
    $ telas_etapa = rw_tela_caso[1]
    $ renpy.show("bg " + rw_tela_caso[0])
    "Um monitor."
    return

init python:
    def rw_telas_etapas_das_cenas():
        import re
        achadas = set()
        for arquivo in renpy.list_files():
            if arquivo.startswith("story/") and arquivo.endswith(".rpy"):
                for linha in renpy.open_file(arquivo, "utf-8"):
                    if "telas_etapa = " in linha:
                        # "a" if rast_lacuna_achada("x") else "b": o que está dentro dos parênteses não é etapa.
                        achadas.update(re.findall(r'"(\w+)"', re.sub(r"\(.*?\)", "", linha.split("telas_etapa = ")[1])))
        return achadas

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

    def rw_conteudo_fixo(vivo, pontos):
        # Compare com a arte vazia. Uma tela congelada pode coincidir com a primeira
        # amostra em movimento se a etapa só tiver um quadro.
        def amostra(d):
            tela = renpy.render_to_surface(d, st=1., resize=True)
            w, h = tela.get_size()
            return {(x, y): tela.get_at((w*x//1600, h*y//900))[:3] for x, y in pontos}
        return amostra(vivo.parado), amostra(vivo)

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

    testcase planos_proximos:
        # As telas das baias ficam no móvel, em outra camada que a TV.
        parameter nome = ["escritorio_interior_tarde", "escritorio_chegada_perto", "escritorio_manha_bancada",
            "escritorio_tarde_bancada", "compasso_escritorio_chegada",
            "compasso_escritorio_telas_manha", "compasso_escritorio_telas_tarde", "compasso_escritorio_telas_poente",
            "compasso_escritorio_telas_noite", "central_atendimento_baia", "central_atendimento_baia_poente"]
        $ rw_tela_caso = (nome, "janela_carga" if nome.endswith("telas_noite") else "papel")
        run Jump("rw_telas_cena")
        pause until "Um monitor."
        pause 0.5
        assert eval isinstance(rw_movimento_ativo(), RwTelas) and rw_movimento_ativo().modelos and not rw_movimento_ativo().falhou
        if eval nome.startswith("central_"):
            $ rw_movel = rw_vivo(cenario_meio())
            assert eval isinstance(rw_movel, RwTelas) and ("poente" in rw_movel.arte) == ("poente" in nome)
            assert eval len(rw_movel.conteudos()[1]) == 2
        screenshot rw_insp.cap("plano_" + nome)

    testcase tudo_tem_quadro:
        $ print("FALTAS", rw_telas_faltas()[:5])
        assert eval not rw_telas_faltas()

    testcase nada_adianta_a_historia:
        # Só a etapa muda as telas. Semana e hora, sozinhas, não mudam nada.
        $ agenda_semana_atual = 8
        $ set_time(23, 30)
        assert eval all(rw_telas_momento(c) == "papel" for c in RW_TELAS_MOMENTOS)
        assert eval rw_telas_momento("saude7", True) == "noite" and rw_telas_momento("central7", True) == "papel"
        $ telas_etapa = "janela_carga"
        assert eval rw_telas_momento("compasso7", True) == "janela_carga" and rw_telas_momento("central7") == "papel"
        # Toda etapa que uma cena usa existe, e toda etapa da tabela é usada por alguma cena.
        $ rw_tela_etapas = {e for c in RW_TELAS_MOMENTOS.values() for e in c} - {"papel", "noite"}
        assert eval rw_tela_etapas == rw_telas_etapas_das_cenas()

    testcase texto_traduzivel:
        # O que se lê no painel e no monitor da frente está na lista que a tradução alcança.
        assert eval {f[0] for q in RW_TELAS["quadros"].values() for l in q.get("textos", ()) for f in l} == set(RW_TELAS_TEXTOS)

    testcase cafe_servido:
        $ persistent.vida_movimento = False
        $ rw_copo = rw_vivo(CENARIO_PLANOS["copa_torre_maquina"]["meio"])
        $ rw_vazio, rw_cheio = rw_conteudo_fixo(rw_copo, [(922, 546)])
        assert eval rw_cheio != rw_vazio and not rw_copo.falhou

    testcase acende_e_para:
        parameter caso = [("escritorio_interior_manha_ocupado", "papel"), ("escritorio_interior_tarde_ocupado", "codigo"), ("escritorio_interior_tarde_ocupado", "teste_falha"),
            ("escritorio_interior_tarde_ocupado", "decisao"), ("escritorio_interior_tarde_ocupado", "falha"), ("escritorio_interior_tarde_ocupado", "corrigido"),
            ("escritorio_interior_noite_ocupado", "teste"), ("startup_coworking_aberto", "papel"), ("startup_coworking_tarde", "codigo"), ("startup_coworking_tarde", "lancamento"),
            ("startup_coworking_noite", "teste"), ("compasso_escritorio_aberto", "papel"), ("compasso_escritorio_tarde_ocupado", "codigo"),
            ("compasso_escritorio_noite_ocupado", "janela_carga"), ("compasso_escritorio_noite_ocupado", "janela_ligado"),
            ("central_atendimento_tarde", "vpn"), ("central_atendimento_tarde", "reaberto"), ("central_atendimento_noite", "almoco")]
        $ rw_tela_caso = caso
        run Jump("rw_telas_cena")
        pause until "Um monitor."
        pause 0.8
        assert eval isinstance(rw_movimento_ativo(), RwTelas) and rw_movimento_ativo().modelos and not rw_movimento_ativo().falhou
        screenshot rw_insp.cap("%s_%s_1" % caso[:2])
        $ rw_tela_a = rw_vivo_pontos()
        pause 4.0
        screenshot rw_insp.cap("%s_%s_2" % caso[:2])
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
        screenshot rw_insp.cap("%s_%s_parado" % caso[:2])
        $ rw_tela_d = rw_vivo_pontos()
        pause 0.8
        assert eval rw_vivo_pontos() == rw_tela_d
        $ rw_tela_mexeu = rw_telas_iguais(rw_tela_a, rw_tela_b)
        $ rw_tela_acendeu = rw_telas_iguais(*rw_conteudo_fixo(rw_movimento_ativo(), rw_tela_d))
        $ print("TELAS", caso, rw_tela_mexeu, rw_tela_acendeu)
        # Um grão da poeira do sol pode cair num ponto medido; luz vazando mudaria dezenas.
        assert eval rw_tela_acendeu[0] > 0 and rw_tela_mexeu[1] <= 2
