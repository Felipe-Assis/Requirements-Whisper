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


init python:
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

    testcase tarde_continua_ilustracao:
        parameter lugar = ["torre_vertice", "predio_projeto"]
        $ rw_lugar_id, rw_lugar_hora = lugar, 15
        run Jump("rw_lugar_chegada")
        pause until screen "cenario_endereco"
        pause 0.2
        assert eval rw_merc_vivo() is None

    testcase dez_visitas:
        # A memória sobe até o segundo lugar e não passa daí.
        run Jump("rw_lugar_visitas")
        pause until "Dez visitas."
        assert eval max(rw_lugar_mem[2:])[0] <= max(rw_lugar_mem[:4])[0] + 8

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
