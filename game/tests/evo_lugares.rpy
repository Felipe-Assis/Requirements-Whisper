# M02: as chegadas com vento, além do Mercado. Com RW_INSPECAO_DIR, "sequencia" guarda os quadros.
label rw_lugar_chegada:
    $ set_time(rw_lugar_hora, 0)
    call cenario_chegada(rw_lugar_id, forcar=True) from _rw_lugar_chegada
    "Já na porta."
    return

label rw_lugar_visitas:
    $ renpy.free_memory()
    $ rw_lugar_mem = []
    while len(rw_lugar_mem) < 10:
        $ renpy.scene()
        $ renpy.show("bg lugar", what=rw_ambiente(("images/bg/mercado_exterior_dia.png", "images/bg/torre_vertice_exterior_manha.png")[len(rw_lugar_mem) % 2]))
        $ renpy.pause(0.6, hard=True)
        $ rw_lugar_mem.append((renpy.get_texture_size()[0] // 1048576, renpy.display.im.cache.get_total_size() * 4 // 1048576))
    $ print("MEMORIA", rw_lugar_mem)
    "Dez visitas."
    return

label rw_vivo_cena:
    window hide
    $ renpy.scene()
    $ renpy.show("bg " + rw_vivo_fundo)
    "Um café."
    return

init python:
    def rw_vivo_pontos():
        """Cor de uma grade fina, em medidas de 1600x900, acima da caixa de fala."""
        tela = renpy.display.draw.screenshot(renpy.display.interface.surftree)
        w, h = tela.get_size()
        return {(x, y): tela.get_at((w * x // 1600, h * y // 900))[:3] for x in range(8, 1600, 8) for y in range(80, 640, 8)}

    def rw_vivo_fora(antes, depois):
        """Quantos pontos mudaram dentro e fora dos quadros declarados em RW_VIVOS."""
        quadros = [e[1] for nome in [rw_vivo_fundo] for arte in
            (RW_VIVOS_FUNDOS.get(nome), CENARIO_PLANOS.get(nome, {}).get("meio")) for e in RW_VIVOS.get(arte, ())]
        dentro = fora = 0
        for p, cor in antes.items():
            if max(abs(a - b) for a, b in zip(cor, depois[p])) > 6:
                if any(x - 8 <= p[0] <= x + w + 8 and y - 8 <= p[1] <= y + h + 8 for x, y, w, h in quadros):
                    dentro += 1
                else:
                    fora += 1
        return dentro, fora

    def rw_lugar_pontos():
        """Uma grade de pontos da tela, abaixo do painel e acima da barra."""
        tela = renpy.display.draw.screenshot(renpy.display.interface.surftree)
        w, h = tela.get_size()
        return [tela.get_at((w * x // 40, h * y // 40))[:3] for x in range(1, 40) for y in range(12, 37)]

    def rw_lugar_vazios(pontos):
        """Pontos com o xadrez cinza que o motor mostra onde não há nada desenhado."""
        return sum(p in ((122, 122, 122), (140, 140, 140)) for p in pontos)

    def rw_lugar_iguais(vivo, parado):
        """Parte dos pontos com a cor da arte. A sombra das nuvens escurece até 26%."""
        return sum(all(q * .72 - 24 < p < q + 24 for p, q in zip(i, j)) for i, j in zip(vivo, parado)) / float(len(vivo))

testsuite evo_lugares:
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
        $ persistent.rw_chegadas = set()
    after testcase:
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 0

    testcase anda_e_para:
        # Vivo no relógio certo; desligado, a ilustração de sempre.
        parameter lugar = ["torre_vertice", "predio_projeto", "cineclube", "cafe_esquina"]
        parameter hora = [9, 21]
        $ rw_lugar_id, rw_lugar_hora = lugar, hora
        run Jump("rw_lugar_chegada")
        pause until screen "cenario_endereco"
        pause 0.3
        assert eval rw_merc_vivo() is not None and rw_merc_vivo().noite == (hora == 21) and not rw_merc_vivo().falhou
        $ rw_merc_a = rw_merc_foto()
        pause 0.4
        assert eval rw_merc_foto() != rw_merc_a
        $ persistent.vida_movimento = False
        $ renpy.restart_interaction()
        pause 0.3
        $ rw_merc_a = rw_merc_foto()
        pause 0.4
        assert eval rw_merc_foto() == rw_merc_a and not rw_merc_vivo().ligado

    testcase mostra_a_arte_inteira:
        # A tela é a própria ilustração, no recorte do fim: nada fora do lugar, nada vazio.
        parameter lugar = ["mercado", "torre_vertice", "predio_projeto", "cineclube", "cafe_esquina"]
        parameter hora = [9, 21]
        $ rw_lugar_id, rw_lugar_hora = lugar, hora
        $ renpy.config.skipping = "slow"
        run Jump("rw_lugar_chegada")
        pause until screen "cenario_endereco"
        $ renpy.config.skipping = None
        pause 0.3
        $ rw_lugar_vivo = rw_lugar_pontos()
        $ rw_lugar_fim = RW_AMBIENTES[rw_merc_vivo().lugar]["fim"]
        $ renpy.show("bg lugar_parado", what=Transform(rw_merc_vivo().arquivo, crop=tuple(int(n) for n in (rw_lugar_fim[0] - rw_lugar_fim[2] / 2, rw_lugar_fim[1] - rw_lugar_fim[2] * .28125, rw_lugar_fim[2], rw_lugar_fim[2] * .5625)), xysize=(1920, 1080)))
        $ renpy.restart_interaction()
        pause 0.3
        $ rw_lugar_igual = rw_lugar_iguais(rw_lugar_vivo, rw_lugar_pontos())
        $ print("IGUAL", rw_lugar_id, rw_lugar_hora, rw_lugar_igual)
        assert eval rw_lugar_igual > .7

    testcase sem_vazio_em_cada_formato:
        # 16:9, 16:10 e 21:9: a tela inteira tem arte do primeiro quadro ao último.
        parameter janela = [(1600, 900), (1440, 900), (2100, 900)]
        parameter lugar = ["torre_vertice", "predio_projeto"]
        $ rw_lugar_id, rw_lugar_hora = lugar, 9
        $ renpy.set_physical_size(janela)
        run Jump("rw_lugar_chegada")
        pause until screen "cenario_endereco"
        assert eval rw_lugar_vazios(rw_lugar_pontos()) < 5
        screenshot rw_insp.cap("%s_%d_inicio" % (lugar, janela[0]))
        pause 1.3
        assert eval rw_chegada_andando() and rw_lugar_vazios(rw_lugar_pontos()) < 5
        screenshot rw_insp.cap("%s_%d_meio" % (lugar, janela[0]))
        pause until eval not rw_chegada_andando()
        pause 0.2
        assert eval rw_lugar_vazios(rw_lugar_pontos()) < 5
        screenshot rw_insp.cap("%s_%d_fim" % (lugar, janela[0]))
        $ renpy.set_physical_size((1920, 1080))

    testcase camera_nunca_passa_da_borda:
        python:
            for lugar, dados in RW_AMBIENTES.items():
                assert dados["fim"] == rw_dentro(*dados["fim"]) and dados["cam"] == rw_dentro(*dados["cam"]), lugar
                for i in range(101):
                    for x, y, largura in rw_chegada(dados, i / 100.0):
                        assert largura / 2 <= x + .001 and x + largura / 2 <= 1536.001, (lugar, i)
                        assert largura * .28125 <= y + .001 and y + largura * .28125 <= 1024.001, (lugar, i)

    testcase chove_quando_a_tabela_diz:
        $ chosen_job = "saude"
        $ set_time(20, 0)
        $ im_semana_atual = 6
        $ rw_lugar_id, rw_lugar_hora = "mercado", 20
        run Jump("rw_lugar_chegada")
        pause until screen "cenario_endereco"
        pause 0.6
        screenshot rw_insp.cap("mercado_chuva")
        assert eval rw_movimento_ativo() is not None and isinstance(rw_ambiente("images/bg/mercado_exterior_noite.png"), renpy.display.layout.MultiBox)
        assert eval isinstance(rw_ambiente("images/bg/mercado_exterior_dia.png"), RwAmbiente)
        $ im_semana_atual = 2
        assert eval isinstance(rw_ambiente("images/bg/mercado_exterior_noite.png"), RwAmbiente)
        $ im_semana_atual = 0

    testcase dez_visitas:
        # A memória sobe até o segundo lugar e não passa daí.
        run Jump("rw_lugar_visitas")
        pause until "Dez visitas."
        assert eval max(rw_lugar_mem[2:])[0] <= max(rw_lugar_mem[:4])[0] + 8

testsuite evo_fachadas:
    # As outras chegadas e a tarde. Um caso por lugar, com o jogo aberto uma vez.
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
        $ persistent.rw_chegadas = set()
    after testcase:
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 0

    testcase entra_mexe_e_mostra_a_arte:
        parameter caso = [("republica", 9), ("republica", 21), ("bandejao", 9), ("bandejao", 21), ("casarao", 9), ("casarao", 15), ("casarao", 21), ("instituto", 9), ("instituto", 15), ("instituto", 21), ("aceleradora", 9), ("aceleradora", 21), ("galeria", 9), ("galeria", 21), ("academia", 9), ("academia", 21), ("pontes", 9), ("pontes", 21), ("praca_campus", 9), ("praca_campus", 15), ("praca_campus", 21), ("orla", 9), ("orla", 15), ("orla", 21), ("aterro", 9), ("aterro", 15), ("aterro", 21), ("torre_vertice", 15), ("predio_projeto", 15)]
        $ rw_lugar_id, rw_lugar_hora = caso
        run Jump("rw_lugar_chegada")
        pause until screen "cenario_endereco"
        pause until eval rw_merc_vivo() is not None and rw_merc_vivo().modelo is not None
        # Começa num detalhe, sem vazio, e só depois mostra o cartão.
        assert eval rw_chegada_andando() and not rw_merc_vivo().falhou and rw_lugar_vazios(rw_lugar_pontos()) < 5
        assert eval rw_merc_vivo().noite == (rw_lugar_hora == 21)
        pause until eval not rw_chegada_andando()
        pause 0.3
        assert eval rw_merc_vivo().lugar in persistent.rw_chegadas
        $ rw_lugar_vivo = rw_lugar_pontos()
        pause 0.4
        assert eval rw_lugar_vazios(rw_lugar_vivo) < 5 and rw_lugar_pontos() != rw_lugar_vivo
        $ rw_lugar_fim = RW_AMBIENTES[rw_merc_vivo().lugar]["fim"]
        $ renpy.show("bg lugar_parado", what=Transform(rw_merc_vivo().arquivo, crop=tuple(int(n) for n in (rw_lugar_fim[0] - rw_lugar_fim[2] / 2, rw_lugar_fim[1] - rw_lugar_fim[2] * .28125, rw_lugar_fim[2], rw_lugar_fim[2] * .5625)), xysize=(1920, 1080)))
        $ renpy.restart_interaction()
        pause 0.3
        $ rw_lugar_igual = rw_lugar_iguais(rw_lugar_vivo, rw_lugar_pontos())
        $ print("IGUAL", rw_lugar_id, rw_lugar_hora, rw_lugar_igual)
        assert eval rw_lugar_igual > .7

testsuite evo_lugares_sequencia:
    enabled False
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
        $ persistent.rw_chegadas = set()

    testcase sequencia:
        parameter lugar = ["torre_vertice", "predio_projeto", "cineclube", "cafe_esquina"]
        parameter hora = [9, 21]
        $ rw_lugar_id, rw_lugar_hora = lugar, hora
        run Jump("rw_lugar_chegada")
        pause until screen "cenario_endereco"
        pause 0.3
        screenshot rw_insp.cap("%s_%d_0" % (lugar, hora))
        pause 3.0
        screenshot rw_insp.cap("%s_%d_1" % (lugar, hora))
        pause 3.0
        screenshot rw_insp.cap("%s_%d_2" % (lugar, hora))

testsuite evo_interiores:
    # Vapor, árvore atrás do vidro e sol na mesa: só mexe o que foi marcado.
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

    testcase mexe_so_o_marcado:
        parameter fundo = ["cafe_casarao_mesinha", "cafe_casarao_mesinha_noite", "cafe_casarao_dia", "cafe_casarao_tarde", "cafe_casarao_noite", "copa_torre_maquina", "empresa_cafe_tarde", "sala_servidores_neide"]
        $ rw_vivo_fundo = fundo
        run Jump("rw_vivo_cena")
        pause until "Um café."
        pause 0.5
        assert eval rw_movimento_ativo() is not None and rw_movimento_ativo().modelos and not rw_movimento_ativo().falhou
        screenshot rw_insp.cap("%s_1" % fundo)
        $ rw_vivo_a = rw_vivo_pontos()
        pause 1.5
        screenshot rw_insp.cap("%s_2" % fundo)
        $ rw_vivo_b = rw_vivo_pontos()
        # Com a escolha aberta tudo para; desligado, é a ilustração.
        $ rw_movimento_parar("teste")
        pause 0.6
        $ rw_vivo_c = rw_vivo_pontos()
        pause 0.4
        assert eval rw_vivo_pontos() == rw_vivo_c
        $ rw_movimento_seguir("teste")
        $ persistent.vida_movimento = False
        $ renpy.restart_interaction()
        pause 0.5
        screenshot rw_insp.cap("%s_parado" % fundo)
        $ rw_vivo_d = rw_vivo_pontos()
        $ rw_vivo_mexeu = rw_vivo_fora(rw_vivo_a, rw_vivo_b)
        $ rw_vivo_mudou = rw_vivo_fora(rw_vivo_a, rw_vivo_d)
        $ print("VIVO", fundo, rw_vivo_mexeu, rw_vivo_mudou)
        assert eval rw_vivo_mexeu[0] > 0 and rw_vivo_mexeu[1] == 0 and rw_vivo_mudou[1] == 0
        # O vapor e as luzes do móvel da frente, e não só a janela do fundo.
        assert eval all(any(rw_vivo_a[q] != rw_vivo_d[q] for q in rw_vivo_a if x < q[0] < x + w and y < q[1] < y + h)
            for efeito, (x, y, w, h), figuras, valores in RW_VIVOS.get(CENARIO_PLANOS.get(fundo, {}).get("meio"), ()))
