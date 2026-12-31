# "Caixa de fala" (T07): com a caixa, igual a antes, ou só o texto sobre o cenário.
#   $env:RW_INSPECAO_DIR = "X:/dev-tmp/requirements-whisper/<tarefa>/capturas"
init python:
    CAIXA_LONGA = ("A [NOME_DEVELOPER_REQUIREMENTS] pediu que a gente mostrasse o rascunho no Instituto antes da reunião de quinta, "
        "porque quem atende no balcão costuma notar o que falta na primeira leitura, e ninguém quer descobrir isso depois de pronto. "
        "Se der tempo, passe também pela Orla de Botafogo e pergunte à Tainá quantos pedidos ficaram parados desde segunda, "
        "quem ligou reclamando e por que a tela trava bem na hora de fechar o caixa.")

    def rw_caixa_captura(nome):
        pasta = os.environ.get("RW_INSPECAO_DIR")
        if pasta:
            os.makedirs(pasta, exist_ok=True)
            renpy.screenshot(os.path.join(pasta, "caixa_" + nome + ".png"))

    def rw_caixa_lugar(ident):
        """Canto da letra na tela, sem a borda do contorno."""
        alvo = renpy.get_widget("say", ident)
        def acha(d, x, y):
            if d is alvo:
                return x, y
            filhos = getattr(d, "children", None) or [f for f in d.visit() if f is not None]
            lugares = getattr(d, "offsets", None) or [(0, 0)] * len(filhos)
            for filho, (dx, dy) in zip(filhos, lugares):
                achado = acha(filho, x + dx, y + dy)
                if achado:
                    return achado
        x, y = acha(renpy.get_screen("say"), 0, 0)
        return int(x) + fala_borda(), int(y) + fala_borda()

    def rw_caixa_fundo():
        return renpy.get_widget("say", "window").style.background

    def rw_caixa_pixels():
        """Luz de cada pixel da área da fala, na resolução do jogo."""
        import io
        import renpy.pygame as pygame
        sup = pygame.image.load(io.BytesIO(renpy.screenshot_to_bytes((config.screen_width, config.screen_height))), "a.png")
        canal = [v / 3294.6 if v <= 10 else ((v / 255.0 + 0.055) / 1.055) ** 2.4 for v in range(256)]
        linhas = []
        for y in range(800, 1040):
            linha = []
            for x in range(170, 1100):
                r, g, b, _a = sup.get_at((x, y))
                linha.append(0.2126 * canal[r] + 0.7152 * canal[g] + 0.0722 * canal[b])
            linhas.append(linha)
        return linhas

    def rw_caixa_contraste(mascara, foto):
        """Menor contraste entre a letra e o que está até 9 pixels dela, por trecho de uma palavra.
        A máscara é a mesma fala sobre preto; o serrilhado da letra fica fora da conta.
        Sem pelo menos 40 trechos com letra devolve 0: foto errada não pode passar por fala legível."""
        alto, largo = len(foto), len(foto[0])
        def perto(raio):
            somas = []
            for linha in mascara:
                acumulado = [0]
                for v in linha:
                    acumulado.append(acumulado[-1] + (v > 0.10))
                somas.append(acumulado)
            faixa = [[somas[y][min(largo, x + raio + 1)] > somas[y][max(0, x - raio)] for x in range(largo)] for y in range(alto)]
            return [[any(faixa[k][x] for k in range(max(0, y - raio), min(alto, y + raio + 1))) for x in range(largo)] for y in range(alto)]
        dentro, fora = perto(1), perto(9)
        contrastes = []
        for y0 in range(15, alto - 38, 39):
            for x0 in range(0, largo - 69, 70):
                letra, volta = [], []
                for y in range(y0, y0 + 39):
                    for x in range(x0, x0 + 70):
                        if mascara[y][x] > 0.6:
                            letra.append(foto[y][x])
                        elif fora[y][x] and not dentro[y][x]:
                            volta.append(foto[y][x])
                if len(letra) > 60 and volta:
                    contrastes.append((sorted(letra)[len(letra) // 2] + 0.05) / (sum(volta) / len(volta) + 0.05))
        return min(contrastes) if len(contrastes) >= 40 else 0.0

    def rw_caixa_fim():
        """Onde termina a última linha da fala na tela."""
        texto = renpy.get_widget("say", "what").get_layout()
        ultima = texto.lines[-1]
        return rw_caixa_lugar("what")[1] + (ultima.y + ultima.height) / texto.oversample

    def rw_caixa_mais_longa():
        """A fala do jogo que desce mais no Texto maior, e se alguém a diz. Quem fala é medido na coluna
        estreita, como se estivesse longe; a narração usa a largura inteira e começa mais alto."""
        falas = set()
        for no in renpy.game.script.namemap.values():
            if isinstance(no, renpy.ast.Say) and no.what and "tests/" not in no.filename:
                falas.add((no.who is not None, no.what.replace("{nw}", "")))
        def desce(item):
            alguem, fala = item
            texto = Text(fala, style="say_dialogue", size=tamanho_texto_maior(gui.text_size, 42), substitute=False)
            return (92 if alguem else 48) + renpy.render(texto, 1320 if alguem else 1480, 2000, 0, 0).height
        prontas = []
        for alguem in (True, False):
            longas = sorted((f for a, f in falas if a == alguem), key=lambda f: len(renpy.filter_text_tags(f, allow=[])) + 60 * f.count("\n"), reverse=True)
            for fala in longas[:60]:
                try:
                    fala = renpy.substitute(fala)
                except Exception:
                    pass
                prontas.append((alguem, fala))
        return max(prontas, key=desce)

    def rw_caixa_exemplo(maior):
        """Tamanho e largura da letra no exemplo das Preferências."""
        def acha(d):
            if isinstance(d, Text):
                return d
            for filho in d.visit():
                achado = acha(filho) if filho is not None else None
                if achado:
                    return achado
        texto = acha(fala_exemplo(maior, False))
        return texto.style.size, renpy.render(texto, 2000, 200, 0, 0).width

    def rw_caixa_exemplos():
        """Normal e maior no computador e no celular, onde a fala parte de 45 (gui.rpy, variante small)."""
        computador = [rw_caixa_exemplo(m) for m in (False, True)]
        base = gui.text_size
        config.variants.insert(0, "small")
        gui.text_size = 45
        try:
            return computador, [rw_caixa_exemplo(m) for m in (False, True)]
        finally:
            gui.text_size = base
            config.variants.remove("small")

screen rw_caixa_preto():
    zorder -5
    add Solid("#000000")

default rw_caixa_fundo_nome = "branco"

label rw_caixa_palco(fundo="escritorio_medica"):
    $ renpy.scene()
    if fundo == "branco":
        $ renpy.show("rw_branco", what=Solid("#ffffff"))
    else:
        $ renpy.show("bg " + fundo)
    doutora_1 "[CAIXA_LONGA!i]"
    "{i}A narração entra em itálico, sem nome em cima.{/i}"
    doutora_1 "Depois da narração."
    menu:
        doutora_1 "Uma escolha com a fala visível."
        "Primeira opção":
            pass
        "Segunda opção":
            pass
    "Fim do palco."
    return

label rw_caixa_retrato:
    scene bg quarto_noite
    show co_legado portrait at retrato_remoto
    co_legado "Mensagem de quem está longe."
    "Fim do retrato."
    return

default rw_fala_longa = (False, "")

label rw_caixa_longa:
    scene bg quarto_noite
    if rw_fala_longa[0]:
        show co_legado portrait at retrato_remoto
        co_legado "[rw_fala_longa[1]]"
    else:
        "[rw_fala_longa[1]]"
    "Fim da fala longa."
    return

label rw_caixa_medida:
    call rw_caixa_palco(rw_caixa_fundo_nome)
    return

testsuite evo_caixa:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 60
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        $ persistent.texto_maior = False
        $ persistent.rw_so_texto = False
        $ _preferences.text_cps = 0
        run Start()
        pause until screen "say"

    after testcase:
        $ persistent.texto_maior = False
        $ persistent.rw_so_texto = False

    testcase o_padrao_e_a_caixa_de_antes:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_caixa_palco")
        pause until "rascunho"
        pause 0.2
        $ rw_caixa_captura("padrao" + ("_maior" if maior else ""))
        assert eval rw_caixa_fundo() is not None and fala_contorno() == []
        assert eval rw_caixa_lugar("who") == (220, 1080 - 42 - altura_caixa_fala(maior) + 26)
        assert eval rw_caixa_lugar("what") == (220, 1080 - 42 - altura_caixa_fala(maior) + 92)
        assert eval renpy.get_widget("say", "who").text == [NOME_DOUTORA_1]
        advance until "A narração entra"
        pause 0.2
        assert eval rw_caixa_lugar("what") == (220, 1080 - 42 - altura_caixa_fala(maior) + 48)

    testcase a_letra_nao_sai_do_lugar:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_caixa_palco")
        pause until "rascunho"
        pause 0.2
        $ rw_lugar = (rw_caixa_lugar("who"), rw_caixa_lugar("what"))
        $ rw_linhas = len(renpy.get_widget("say", "what").get_layout().lines)
        $ persistent.rw_so_texto = True
        run Function(renpy.restart_interaction)
        pause 0.2
        $ rw_caixa_captura("so_texto" + ("_maior" if maior else ""))
        assert eval rw_caixa_fundo() is None
        assert eval (rw_caixa_lugar("who"), rw_caixa_lugar("what")) == rw_lugar
        assert eval len(renpy.get_widget("say", "what").get_layout().lines) == rw_linhas
        advance until screen "choice"
        pause 0.2
        $ rw_caixa_captura("so_texto_escolha" + ("_maior" if maior else ""))
        assert eval rw_caixa_fundo() is None

    testcase a_fala_mais_longa_fica_acima_da_barra:
        parameter so_texto = [False, True]
        $ persistent.texto_maior = True
        $ persistent.rw_so_texto = so_texto
        $ rw_fala_longa = rw_caixa_mais_longa()
        run Jump("rw_caixa_longa")
        pause until eval renpy.get_widget("say", "what").text == [rw_fala_longa[1]]
        pause 0.2
        $ rw_caixa_captura("mais_longa" + ("_so_texto" if so_texto else ""))
        assert eval len(renpy.get_widget("say", "what").get_layout().lines) >= 4
        assert eval rw_caixa_fim() <= 1080 - 42

    testcase o_exemplo_cresce_e_cabe:
        $ rw_exemplos = rw_caixa_exemplos()
        assert eval all(maior[0] > normal[0] for normal, maior in rw_exemplos)
        assert eval all(largura <= 348 for par in rw_exemplos for _tamanho, largura in par)

    testcase retrato_de_quem_esta_longe:
        $ persistent.rw_so_texto = True
        run Jump("rw_caixa_retrato")
        pause until "Mensagem de quem"
        pause 0.2
        $ rw_caixa_captura("so_texto_retrato")
        assert eval renpy.get_widget("say", "retrato_remoto_fala") is not None
        assert eval rw_caixa_lugar("what")[0] == 380

    testcase guarda_salva_carrega_e_volta:
        run Jump("rw_caixa_palco")
        pause until "rascunho"
        run FileSave("evo_caixa", confirm=False)
        run ShowMenu("preferences")
        pause until screen "preferences"
        assert eval renpy.get_widget("preferences", "pref_so_texto") is not None
        $ rw_caixa_captura("preferencias")
        click id "pref_so_texto"
        assert eval persistent.rw_so_texto is True
        pause 0.2
        $ rw_caixa_captura("preferencias_so_texto")
        keysym "K_ESCAPE"
        pause until not screen "preferences"
        pause until "rascunho"
        assert eval rw_caixa_fundo() is None
        # A escolha é da pessoa, não da partida: um save feito com a caixa abre só com o texto.
        run FileLoad("evo_caixa", confirm=False)
        pause until "rascunho"
        assert eval persistent.rw_so_texto is True and rw_caixa_fundo() is None
        advance until "A narração entra"
        assert eval rw_caixa_fundo() is None
        run Rollback()
        pause until "rascunho"
        assert eval rw_caixa_fundo() is None
        run ShowMenu("preferences")
        pause until screen "preferences"
        click id "pref_so_texto_nao"
        keysym "K_ESCAPE"
        pause until not screen "preferences"
        pause until "rascunho"
        assert eval persistent.rw_so_texto is False and rw_caixa_fundo() is not None
        run FileDelete("evo_caixa", confirm=False)

    testcase a_letra_le_no_pior_cenario:
        parameter fundo = ["branco", "refeitorio_torre_mesa", "favor_orla_tarde", "transito_manha_ponto"]
        $ persistent.rw_so_texto = True
        $ rw_caixa_fundo_nome = fundo
        run Jump("rw_caixa_medida")
        pause until "rascunho"
        run Show("rw_caixa_preto")
        pause 0.3
        $ rw_mascara = rw_caixa_pixels()
        run Hide("rw_caixa_preto")
        pause 0.3
        $ rw_foto = rw_caixa_pixels()
        assert eval rw_caixa_contraste(rw_mascara, rw_foto) >= 4.5
        assert eval rw_caixa_contraste([[0.0] * len(rw_foto[0])] * len(rw_foto), rw_foto) == 0

    testcase nomes_claros_o_bastante:
        assert eval [n for n, c in DESTAQUE_PESSOAS.items() if destaque_contraste(destaque_cor(c, FALA_FUNDO), FALA_FUNDO) < 4.5] == []
