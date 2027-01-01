# A copa cadastrada precisa andar dentro do vidro. Medir o quadro inteiro deixava passar janela parada:
# a luz da sala, o sol e as janelas dos prédios também mudam a imagem.
init python:
    def rw_vao_camera(x, y, z, prof):
        """Onde cada ponto do fundo cai na tela (em 1600x900) com a câmera de cam25_foco parada."""
        d = config.perspective[1]
        px, py, pz = cam25_posicao(x, y, z)
        longe = d + prof + pz
        return lambda a, b: (800 + (a - 800) * (d + prof) / longe - px / 1.2 * d / longe,
                             450 + (b - 450) * (d + prof) / longe - py / 1.2 * d / longe)

    def rw_vao_dentro(fundo, folga=3, passo=3):
        """Pontos dos vãos em 1600x900, sem as janelas acesas dos prédios."""
        dados = VIDA_LUGARES[fundo]
        for l, t, r, u, b, e in dados["vaos"]:
            for x in range(l + folga, r - folga, passo):
                k = (x - l) / float(r - l)
                for y in range(int(t + (u - t) * k) + folga, int(e + (b - e) * k) - folga, passo):
                    if not any(abs(x - px) <= rx + 6 and abs(y - py) <= ry + 6 for px, py, rx, ry in dados.get("pontos", ())):
                        yield x, y

    def rw_vao_cores(fundo, camera=None):
        tela = renpy.display.draw.screenshot(renpy.display.interface.surftree)
        w, h = tela.get_size()
        camera = camera and rw_vao_camera(*camera)
        cores = []
        for x, y in rw_vao_dentro(fundo):
            a, b = camera(x, y) if camera else (x, y)
            # O alto da tela tem o painel; embaixo fica a fala.
            if 0 <= a < 1600 and 84 <= b < 640:
                cores.append(tela.get_at((int(a * w / 1600), int(b * h / 900)))[:3])
        return cores

    def rw_vao_mudou(a, b):
        return sum(max(abs(i - j) for i, j in zip(p, q)) >= 3 for p, q in zip(a, b))

    def rw_vao_salas():
        """Quem desenha a janela: o próprio lugar, a sala atrás das telas ou o plano parado por baixo de outra camada."""
        fila, salas = [rw_movimento_ativo()], []
        while fila:
            vivo = fila.pop()
            if isinstance(vivo, RwVivo):
                salas.append(vivo)
                fila += [getattr(vivo, "sala", None), vivo.parado]
        return [s for s in salas if s.modelos and not isinstance(s, (RwTelas, RwRua))]

    def rw_vao_copa(fundo):
        """Pontos do vão em que o vento desloca a folha. O mesmo instante, com e sem vento, separa a copa da luz."""
        pares = []
        for vivo in rw_vao_salas():
            if isinstance(vivo, RwPlano):
                dia = vivo.luz_atual()
                pares.append((vivo.modelos, (0., 0., 1600., 900.), {"u_pl_dia": dia}, {"u_pl_dia": (dia[0], 0.) + tuple(dia[2:])}))
                continue
            for (tipo, onde, _f, valores), modelo in zip(RW_VIVOS[vivo.arquivo], vivo.modelos):
                if tipo in ("copa", "janela", "terraco"):
                    pares.append((modelo[0], onde, {}, None))
                elif tipo == "vista":
                    vaos = {"u_rw_" + k: valores[k] for k in ("vao0", "vao1", "bases")}
                    pares.append((modelo[0], onde, vaos, {k: (0., 0., 0., 0.) for k in vaos}))
        mexeu, conta = set(), [0]
        for m, (x0, y0, lw, lh), com, sem in pares:
            def quadro(t, valores):
                for k, v in valores.items():
                    m.uniform(k, v)
                m.uniform("u_rw_tempo", t)
                renpy.display.render.invalidate(m)
                # O motor guarda o desenho pelo st: cada leitura precisa do seu.
                conta[0] += 1
                return renpy.render_to_surface(m, st=conta[0], resize=True).copy()
            for t in (1., 4., 9.):
                a, b = quadro(t, com), quadro(t, sem) if sem is not None else quadro(t + 1.3, com)
                w, h = a.get_size()
                for x, y in rw_vao_dentro(fundo, 2):
                    i, j = int((x - x0) * w / lw), int((y - y0) * h / lh)
                    if 0 <= i < w and 0 <= j < h and max(abs(p - q) for p, q in zip(a.get_at((i, j))[:3], b.get_at((i, j))[:3])) >= 3:
                        mexeu.add((x, y))
            for k, v in com.items():
                m.uniform(k, v)
            renpy.display.render.invalidate(m)
        return len(mexeu)

label rw_janela_onibus:
    window hide
    $ cenario_mostrar(rw_cena_nome, cenario_cobrir)
    "No ônibus."
    return

testsuite janelas:
    setup:
        $ _test.timeout = 30
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ hud_avisos_limpar()
    before testcase:
        $ _preferences.text_cps = 0
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
    teardown:
        $ renpy.unlink_save("rw_janelas")
        $ persistent.vida_movimento = True
        $ _test.timeout = 45

    # Acusa qualquer lugar cadastrado com copa em que nada se desloca dentro do vão.
    # janelas_pendentes.txt guarda os que já estavam parados e esperam máscara. Quem corrigir um tira o nome de lá.
    testcase copa_cadastrada_anda:
        parameter fundo = sorted(b for b,d in __import__("json").load(renpy.file("data/vida_lugares.json")).items() if d["grupo"] == "interiores" and "vento" in d["efeitos"] and b not in renpy.file("tests/janelas_pendentes.txt").read().decode().split())[(lambda p: slice(int(p[0]) - 1, None, int(p[1])))(__import__("os").environ.get("RW_PARTE", "1/1").split("/"))]
        $ set_time(20 if "noite" in fundo else 14, 0)
        $ rw_cena_nome = fundo
        run Jump("rw_cena_viva")
        pause until "Uma cena."
        pause 0.2
        $ rw_copa = rw_vao_copa(fundo)
        $ print("COPA", fundo, rw_copa)
        assert eval rw_copa >= 12

    testcase janela_continua_viva:
        parameter fundo = ["bandejao_universitario_noite", "bandejao_universitario_noite_ocupado", "cafe_esquina_noite", "campus_sala_noite",
            "cozinha_risoto_noite", "escritorio_noite_bancada", "favor_republica_cozinha_noite", "laboratorio_noite_ativo",
            "quarto_noite_mesa", "demo_day_auditorio", "transicao_elevador"]
        $ set_time(20 if "noite" in fundo else 14, 0)
        $ rw_cena_nome = fundo
        run Jump("rw_plano_visita")
        pause until "Chegada."
        advance
        pause until "Segundo passo."
        advance
        pause until "Depois da chegada."
        pause 2.4
        $ rw_a = rw_vao_cores(fundo)
        pause 1.2
        $ rw_medidas = [rw_vao_mudou(rw_a, rw_vao_cores(fundo))]
        $ renpy.save("rw_janelas")
        # Carregar devolve as variáveis ao começo da fala: as medidas esperam fora do jogo.
        $ renpy._rw_janelas = rw_medidas
        $ rw_cena_nome = "cozinha_noite"
        run Jump("rw_cena_viva")
        pause until "Uma cena."
        $ rw_cena_nome = fundo
        run Jump("rw_plano_visita")
        pause until "Chegada."
        pause 0.4
        $ rw_a = rw_vao_cores(fundo)
        pause 1.2
        $ renpy._rw_janelas.append(rw_vao_mudou(rw_a, rw_vao_cores(fundo)))
        run FileLoad("rw_janelas", confirm=False, slot=True)
        pause until "Depois da chegada."
        pause 0.4
        $ rw_a = rw_vao_cores(fundo)
        pause 1.2
        $ renpy._rw_janelas.append(rw_vao_mudou(rw_a, rw_vao_cores(fundo)))
        run Jump("rw_cena_camera")
        pause until "Sem câmera."
        advance
        pause until "Uma cena."
        pause 0.4
        $ rw_camera = (0.6, 0.45, 1.10, 0.)
        $ rw_a = rw_vao_cores(fundo, rw_camera)
        pause 1.2
        $ renpy._rw_janelas.append(rw_vao_mudou(rw_a, rw_vao_cores(fundo, rw_camera)))
        $ print("VAO", fundo, "segundo clique, segunda visita, carga, câmera:", renpy._rw_janelas, len(rw_a))
        $ cam25_sai(t=0)
        assert eval min(renpy._rw_janelas) >= 12

    testcase parada_mostra_o_mesmo:
        parameter fundo = ["campus_sala_noite", "quarto_noite_mesa", "transicao_elevador", "saude_recepcao_dia"]
        $ rw_cena_nome = fundo
        run Jump("rw_cena_viva")
        pause until "Uma cena."
        pause 0.5
        $ rw_a = rw_vao_cores(fundo)
        $ persistent.vida_movimento = False
        $ renpy.restart_interaction()
        pause 0.5
        $ rw_b = rw_vao_cores(fundo)
        pause 0.8
        assert eval rw_vao_cores(fundo) == rw_b
        # O vento só desloca: a cor média do vidro é a da ilustração, a menos da sombra de nuvem (até 5%, rw.plano).
        $ rw_cor = [abs(sum(p[i] for p in rw_a) - sum(p[i] for p in rw_b)) / len(rw_a) for i in range(3)]
        $ print("PARADA", fundo, rw_cor)
        assert eval all(rw_cor[i] < 3 + .05 * sum(p[i] for p in rw_b) / len(rw_b) for i in range(3))

    # Atrás desta porta há outra sala, sem folha: quem varia é a claridade, mais devagar que o vento.
    testcase claridade_da_porta:
        $ set_time(14, 0)
        $ rw_cena_nome = "casarao_reuniao_quadro"
        run Jump("rw_plano_visita")
        pause until "Chegada."
        advance
        pause until "Segundo passo."
        pause 1.0
        $ rw_a = rw_vao_cores("casarao_reuniao_quadro")
        $ rw_medidas = []
        pause 1.3
        $ rw_medidas.append(rw_vao_mudou(rw_a, rw_vao_cores("casarao_reuniao_quadro")))
        pause 1.3
        $ rw_medidas.append(rw_vao_mudou(rw_a, rw_vao_cores("casarao_reuniao_quadro")))
        pause 1.3
        $ rw_medidas.append(rw_vao_mudou(rw_a, rw_vao_cores("casarao_reuniao_quadro")))
        $ print("PORTA", rw_medidas, len(rw_a))
        assert eval max(rw_medidas) >= 12

    testcase foto_final_da_saude:
        $ chosen_job = "saude"
        $ set_time(14, 0)
        run Jump("scene_21_foto")
        pause until "Na saída, a equipe"
        assert eval plano_nome() == "saude_recepcao_dia" and not cenario_informacao_servico()
        # Durante a aproximação tudo desliza na tela; quem anda por conta própria é o que o desenho devolve.
        $ rw_copa = rw_vao_copa("saude_recepcao_dia")
        pause 2.0
        $ rw_camera = (0.44, 0.40, 1.10, 1200.)
        $ rw_a = rw_vao_cores("saude_recepcao_dia", rw_camera)
        pause 1.2
        $ rw_medidas = [rw_copa, rw_vao_mudou(rw_a, rw_vao_cores("saude_recepcao_dia", rw_camera))]
        advance until "Deixo o celular no balcão"
        $ rw_medidas.append(rw_vao_copa("saude_recepcao_dia"))
        pause 2.0
        $ rw_camera = (0.70, 0.40, 1.10, 1200.)
        $ rw_a = rw_vao_cores("saude_recepcao_dia", rw_camera)
        pause 1.2
        $ rw_medidas.append(rw_vao_mudou(rw_a, rw_vao_cores("saude_recepcao_dia", rw_camera)))
        $ print("FOTO", rw_medidas, len(rw_a))
        assert eval min(rw_medidas) >= 12
        $ cam25_sai(t=0)

    testcase saguao:
        parameter ponto = ["chegada", "almoco"]
        $ chosen_job = "corporativo"
        $ ligacoes = {}
        $ set_time(9 if ponto == "chegada" else 11, 50 if ponto == "almoco" else 0)
        if eval ponto == "chegada":
            # A conversa vem da recepção do café: o som dele precisa sair.
            run Jump(rw_teste_fala_interna("co_01_chegada", "Dezoito mil"))
            pause until "Dezoito mil"
            advance until "Na recepção do térreo"
            pause 0.4
            $ renpy._rw_janelas = renpy.music.get_playing("rw_ambience")
            advance until "Oi! É você que começa"
        else:
            $ renpy._rw_janelas = None
            run Jump("ligacao_edson_s7")
            pause until "Dez para o meio-dia"
        pause 1.2
        $ print("SAGUAO", ponto, plano_nome(), renpy._rw_janelas, renpy.music.get_playing("rw_ambience"), rw_vao_salas())
        assert eval plano_nome() == "transicao_elevador" and any(isinstance(s, RwRecorte) for s in rw_vao_salas())
        assert eval rw_vao_copa("transicao_elevador") >= 12
        $ rw_som = renpy.music.get_playing("rw_ambience")
        assert eval rw_som and "cine_foyer" in rw_som and rw_som != renpy._rw_janelas
        assert eval not renpy.music.get_playing("rw_travel")
        if eval ponto == "chegada":
            advance until "O andar é amplo"
            pause 1.2
            assert eval renpy.music.get_playing("rw_ambience") and "cine_foyer" not in renpy.music.get_playing("rw_ambience")

    # No último deslocamento do sábado (st_03) a arte sorteada vinha sem o prefixo do lugar, e sem som.
    testcase onibus_do_sabado:
        parameter arte = ["images/cidade/onibus_ponto_noite.webp", "images/cidade/onibus_janela_chuva.webp",
            "images/bg/transicao_onibus_noite.png", "images/evolucao/jogabilidade/transicoes/onibus_noite_vermelho.png"]
        $ chosen_job = "startup"
        $ set_time(19, 40)
        $ rw_meio = im_trajeto_lugares("casarao", "republica")[1]
        $ rw_artes = [a for chove in (False, True) for a in cidade_do_mapa(rw_meio, "noite", "casarao", "republica", chuva=chove)]
        $ print("ONIBUS", rw_meio, rw_artes)
        # Arte nova neste trajeto precisa entrar na lista acima.
        assert eval set(rw_artes) == {"images/cidade/onibus_ponto_noite.webp", "images/cidade/onibus_janela_chuva.webp"}
        $ rw_cena_nome = arte
        run Jump("rw_janela_onibus")
        pause until "No ônibus."
        pause 0.6
        $ print("ONIBUS", arte, plano_nome(), renpy.music.get_playing("rw_ambience"), rw_movimento_ativo())
        assert eval rw_audio_resolve("bg " + plano_nome(), "startup", "st_03_casa_sem1")
        assert eval "/cidade/" not in arte or (plano_nome()[7:] in CIDADE_PLANOS and rw_movimento_ativo())
