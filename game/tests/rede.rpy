# Suíte de "Feche a saída": regras, três salas nos dois modos, save, rollback, convite e laboratório.
# Capturas e medição (com RW_INSPECAO_DIR definido): test rede_capturas
init 902 python:
    import os as _rr_os

    def rw_rede_passo():
        """O próximo clique do passo a passo até o fim: usado aqui e pelo autopiloto."""
        s = rede
        if s["fase"] == "fim":
            return ("sair",)
        # A camada nova e a última fala pedem leitura: enquanto isso, nada da arena responde.
        if s["cartao"]:
            return ("cartao",)
        if s["trans"]:
            return ("fechar",)
        if s["sala"] == 1:
            if s["limpa"]:
                return ("celular",) if s["espera_cel"] else ("rosto", "aparelho")
            n = rede_proximo()
            if not n or rede_falta(n) or s["seg"] == n:
                return ("grupo",)
            return ("ligar", n)
        if s["sala"] == 2:
            if s["papeis"] and not s["viu"].get("papeisF"):
                return ("minuto",)
            return ("ligar", next(k for k in ("troca", "papeis", "sessao") if not s[k]))
        for k in ("registro", "alerta"):
            if not s[k]:
                return ("ligar", k)
        if len(s["bloq"]) > 2:
            return ("ligar", "backup")
        return ("conta", next(i for i, c in enumerate(REDE_CONTAS) if c[1] > 9 and i not in s["bloq"] + s["conf"]))

    def rw_rede_liga(k):
        """Liga a camada e lê a faixa, se ela abrir."""
        if not rede_acende(k):
            raise Exception("não ligou: " + k)
        if rede["cartao"]:
            rede_fecha_cartao()

    def rw_rede_cumpre(sala):
        """Deixa a sala cumprida, com a faixa do fechamento aberta."""
        rede.update(limpa=True, celular=True, rosto="aparelho", seg="chave", vistos=list(REDE_DEGRAUS), testadas=list(REDE_DEGRAUS))
        if sala == 2:
            rede.update(troca=True, papeis=True, sessao=True)
            RedeMundo.pega().invasores = []
        rede.update(trans=True, cartao=["sala", sala])

    def rw_rede_mao(w):
        """Para onde um jogador iria: comando de RedeMundo.passo."""
        s, alvo = rede, None
        if s["cartao"] or s["trans"] or s["fim"]:
            return {}
        if s["sala"] == 1:
            n = rede_proximo()
            if n and s["seg"] != n:
                alvo = n
            elif s["espera_cel"] and any(p.s == "espera" for p in w.gente):
                alvo = (700, 612)
            elif s["limpa"] and s["rosto"] != "aparelho":
                alvo = REDE_ROSTO[0] if w.carrega else REDE_ROSTO[1]
        elif s["sala"] == 2:
            alvo = next((k for k in ("troca", "papeis") if not s[k]), None) or (None if not s["viu"].get("papeisF") else "sessao")
        else:
            alvo = next((k for k in ("registro", "alerta") if not s[k]), None) or ("backup" if len(s["bloq"]) > 2 else None)
            if not alvo:
                p = next(p for p in w.gente if REDE_CONTAS[p.i][1] > 9 and p.i not in s["bloq"] + s["conf"])
                alvo = (p.x, p.y)
        if isinstance(alvo, str):
            alvo = next((x, y) for k, x, y in rede_camadas_da_sala() if k == alvo)
        return {"alvo": alvo} if alvo else {}

    def rw_rede_tempo_ate(condicao, limite=240.0, dt=1 / 30.0):
        """Avança o tempo real sem esperar o relógio, no passo fixo de um jogador a 30 quadros."""
        t = 0
        while t < limite and not condicao(rede):
            if rede["cartao"]:
                rede_fecha_cartao()
            w = RedeMundo.pega()
            w.passo(dt, **rw_rede_mao(w))
            t += dt
        if not condicao(rede):
            raise Exception("não chegou em %ss: sala %s, %s" % (limite, rede["sala"], rede_agora()))
        return t

    def rw_rede_passo_ate(condicao):
        for _i in range(80):
            if condicao(rede):
                return
            rede_responde(rw_rede_passo())
        raise Exception("passo a passo não chegou: sala %s" % rede["sala"])

    def rw_rede_foto(nome):
        with open("%s/%s.png" % (_rr_os.environ["RW_INSPECAO_DIR"], nome), "wb") as f:
            f.write(renpy.screenshot_to_bytes(None))

    def rw_rede_quadro_filme(nome, quantas):
        if renpy._rw_n < quantas:
            rw_rede_foto("%s_%02d" % (nome, renpy._rw_n))
            renpy._rw_n += 1

    def rw_rede_medida(nome):
        import json
        m, RedeArena.medidas = RedeArena.medidas, []
        gastos = sorted(b for a, b in m)
        vaos = sorted(b[0] - a[0] for a, b in zip(m, m[1:]))
        w = RedeMundo.atual
        r = {"quadros": len(m), "fps_medio": round(len(vaos) / sum(vaos), 1), "vao_p95_ms": round(vaos[int(len(vaos) * .95)] * 1000, 1),
             "vao_max_ms": round(vaos[-1] * 1000, 1), "desenho_medio_ms": round(sum(gastos) / len(gastos) * 1000, 2),
             "desenho_p95_ms": round(gastos[int(len(gastos) * .95)] * 1000, 2), "invasores": len(w.invasores), "gente": len(w.gente),
             "renderizador": str(renpy.get_renderer_info())}
        with open(_rr_os.environ["RW_INSPECAO_DIR"] + "/medidas.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps({nome: r}) + "\n")

    # ---------------- medida da tela ----------------
    # Funciona também no código anterior a J18: assim dá para provar que o teste acusa o defeito.

    def rw_rede_por_cima():
        """(retângulo da arena, [(nome, x, y, largura, altura)] do que a tela desenha depois dela), em pontos da tela."""
        toques = [renpy.get_widget("rede_tela", q[0]) for q in rede_toques()] if "rede_toques" in globals() else []
        arena, folhas = [], []
        def desce(r, x, y):
            for item in r.children:
                c, cx, cy = item[0], x + item[1], y + item[2]
                if not isinstance(c, renpy.display.render.Render):
                    continue
                donos = list(c.render_of)
                if any(isinstance(d, RedeArena) for d in donos):
                    arena.append((cx, cy, c.width, c.height))
                    del folhas[:]
                    continue
                if any(d is q for d in donos for q in toques):
                    continue
                for d in donos:
                    if isinstance(d, (Text, renpy.display.imagelike.Solid, renpy.display.imagelike.Frame, renpy.display.im.ImageBase)):
                        folhas.append((str(getattr(d, "text", None) or type(d).__name__)[:60], cx, cy, c.width, c.height))
                desce(c, cx, cy)
        desce(renpy.display.interface.surftree, 0, 0)
        return arena[0], folhas

    def rw_rede_objetos():
        """O que não pode ficar coberto, em pontos da tela, com os caminhos de quem entra e de quem sai."""
        s, (ax, ay, lx, _ly) = rede, rw_rede_por_cima()[0]
        e = lx / 1600.0
        if "rede_objetos" in globals():
            lista, saida = rede_objetos(), REDE_FORA
            caminhos = [(0, y, REDE_PORTAS[1], y) for y in REDE_FILEIRAS + (REDE_FILA_CASA,)] + [REDE_NUCLEO + REDE_FORA] if s["sala"] == 1 else [g + REDE_FORA for g in REDE_GAVETAS]
        else:
            saida = (1584, 450)
            lista = [("saida", 1584, 450, 32, 204)] + [("camada_" + k, x, y - 5, 92, 92) for k, x, y in rede_camadas_da_sala()]
            if s["sala"] == 1:
                lista += [("porta_1", 420, 470, 74, 800), ("porta_2", 612, 470, 74, 800), ("base_0", 1190, 450, 118, 176)]
                caminhos = [(0, 170 + i * 105, 612, 170 + i * 105) for i in range(5)] + [(1190, 450) + saida]
            else:
                lista += [("base_%d" % i, x, y, 118, 176) for i, (x, y) in enumerate(REDE_GAVETAS)]
                caminhos = [g + saida for g in REDE_GAVETAS]
        for i, (x1, y1, x2, y2) in enumerate(caminhos):
            lista.append(("caminho_%d" % i, (x1 + x2) / 2.0, (y1 + y2) / 2.0, abs(x2 - x1), max(60, abs(y2 - y1))))
        return [(n, ax + (x - w / 2.0) * e, ay + (y - h / 2.0) * e, w * e, h * e) for n, x, y, w, h in lista]

    def rw_rede_foco(nome):
        # Sem depender de a janela estar em primeiro plano.
        renpy.display.focus.force_focus(rw_rede_botao(nome))

    def rw_rede_botao(nome):
        """O botão com esse id; em botão de texto, get_widget devolve só o texto."""
        d = renpy.get_widget("rede_tela", nome)
        return next(f.widget for f in renpy.display.focus.focus_list if f.widget is d or getattr(f.widget, "child", None) is d)

    def rw_rede_barra():
        return renpy.get_widget("rede_tela", "rede_objetivo")._tts_all(raw=False)

    def rw_rede_cruza(a, b):
        return min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0]) > 1 and min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1]) > 1

    def rw_rede_confere_tela(onde):
        """Arena com 80% da tela, nada por cima do que importa e tudo dentro dela."""
        arena, folhas = rw_rede_por_cima()
        parte = 100.0 * arena[2] * arena[3] / (1920 * 1080)
        erros = ["arena com %.1f%% da tela" % parte] if parte < 80 else []
        for n, x, y, w, h in rw_rede_objetos():
            if not n.startswith("caminho") and (x < arena[0] - 1 or y < arena[1] - 1 or x + w > arena[0] + arena[2] + 1 or y + h > arena[1] + arena[3] + 1):
                erros.append(n + " cortado pela borda da arena")
            erros += ["%s coberto por %s" % (n, f[0]) for f in folhas if rw_rede_cruza((x, y, w, h), f[1:])]
        if erros:
            raise Exception("%s: %s" % (onde, "; ".join(erros[:12])))

    def rw_rede_rotulos_batidos(arena, w):
        """O que está errado com os rótulos do último quadro: sobreposição, dono trocado ou alvo sem rótulo."""
        s, e, rotulos = rede, arena.e, arena.rotulos
        def caixa(x, y, w, h):
            return ((x - w / 2.0) * e, (y - h / 2.0) * e, w * e, h * e)
        pecas = [(q[0], caixa(*q[1:])) for q in rede_objetos()]
        corpos = [(q[1], caixa(*q[2:])) for q in rede_corpos(w)]
        # A camada acesa pela faixa é redesenhada igual, no mesmo lugar: só essa repetição não conta.
        ruins = ["%s × %s" % (a[0], b[0]) for i, a in enumerate(rotulos) for b in rotulos[i + 1:]
                 if rw_rede_cruza(a[2], b[2]) and (a[0], a[2]) != (b[0], b[2])]
        ruins += ["%s × %s" % (a[0], n) for a in rotulos for n, r in pecas if rw_rede_cruza(a[2], r)]
        # Em tempo real as pessoas passam pelos nomes fixos; os rótulos que andam é que desviam delas.
        ruins += ["%s × %s" % (a[0], n) for a in rotulos if a[1] or s["modo"] == "passo" for n, r in corpos if rw_rede_cruza(a[2], r)]
        if s["sala"] == 3:
            def longe(c, p):
                return _rede_math.hypot(max(c[0] - p.x * e, 0, p.x * e - c[0] - c[2]), max(c[1] - p.y * e, 0, p.y * e - c[1] - c[3]))
            for texto, dono, c in rotulos:
                # Crachás empilhados não têm como se separar pelo rótulo.
                outras = [p for p in w.gente if p is not dono and dono in w.gente and _rede_dist(p, dono) > 40]
                if outras and min(longe(c, p) for p in outras) < longe(c, dono) - 2:
                    ruins.append("%s da conta %d parece de outra" % (texto, dono.i))
        ruins += ["%s fora da arena" % a[0] for a in rotulos if a[2][0] < 0 or a[2][1] < 0 or a[2][0] + a[2][2] > arena.largura or a[2][1] + a[2][3] > arena.altura]
        com_rotulo = [d for _t, d, _c in rotulos]
        alvos = [p for p in w.gente if p.s == "espera"] if s["sala"] == 1 else []
        if s["sala"] == 3 and s["modo"] == "tempo" and s["registro"]:
            alvos = [min(w.gente, key=lambda p: _rede_dist(w.v, p))]
        return ruins + ["alvo sem rótulo"] * any(not any(d is p for d in com_rotulo) for p in alvos)

    def rw_rede_quadro(w):
        """Desenha um quadro sem mostrar e devolve o que está errado com os rótulos."""
        REDE_ARENA.desenha(renpy.Render(REDE_LARGURA, REDE_ALTURA), w, rede["modo"] == "tempo")
        return rw_rede_rotulos_batidos(REDE_ARENA, w)

    def rw_rede_confere_faixa():
        """Texto da faixa contra os botões dela, dentro da faixa, e a arena por trás."""
        folhas = [f for f in rw_rede_por_cima()[1] if f[0].startswith("[") and f[2] >= REDE_BARRA + REDE_ALTURA - 2]
        botoes = [(f.x, f.y, f.w, f.h) for f in renpy.display.focus.focus_list if f.x is not None and f.y > REDE_BARRA + REDE_ALTURA and f.w < 1900]
        assert folhas and botoes, (folhas, botoes)
        def dentro(f, b):
            return f[1] >= b[0] - 1 and f[2] >= b[1] - 1 and f[1] + f[3] <= b[0] + b[2] + 1 and f[2] + f[4] <= b[1] + b[3] + 1
        erros = ["%s × botão %s %s" % (f[0], f[1:], b) for f in folhas for b in botoes if rw_rede_cruza(f[1:], b) and not dentro(f, b)]
        erros += ["%s cortado %s" % (f[0], f[1:]) for f in folhas if f[1] < 0 or f[1] + f[3] > 1920 or f[2] + f[4] > 1081]
        return erros + rw_rede_rotulos_batidos(REDE_ARENA, RedeMundo.pega() if rede["modo"] == "tempo" else rede_foto())

    # ---------------- jogar só com o teclado ----------------

    def rw_rede_id(acao):
        """O botão que faz a ação do piloto."""
        return {"cartao": "rede_cartao_ok", "fechar": "rede_fechar", "rosto": "rede_rosto_ap", "sair": "rede_terminar"}.get(
            acao[0], "rede_ligar_%s" % acao[-1] if acao[0] == "ligar" else "rede_conta_%s" % acao[-1] if acao[0] == "conta" else "rede_" + acao[0])

    def rw_rede_tecla():
        """Uma tecla por vez, como quem não tem mouse: setas até o botão do próximo passo e Enter."""
        k = renpy._rw_teclado
        nome = rw_rede_id(rw_rede_passo())
        if nome == "rede_terminar" or k["erro"]:
            return
        lista = {id(f.widget): f for f in renpy.display.focus.focus_list if f.x is not None}
        try:
            alvo = lista[id(rw_rede_botao(nome))]
        except (StopIteration, KeyError):
            return
        atual = lista.get(id(renpy.display.focus.get_focused()))
        if nome != k["nome"]:
            k.update(nome=nome, vezes=0, usadas=set())
        k["vezes"] += 1
        if k["vezes"] > 40:
            k["erro"] = "as setas não chegam a %s, na sala %d" % (nome, rede["sala"])
            return
        if atual is alvo:
            tecla = "K_RETURN"
            k["enter"] += 1
        else:
            x, y = (atual.x + atual.w / 2.0, atual.y + atual.h / 2.0) if atual else (0, 0)
            dx, dy = alvo.x + alvo.w / 2.0 - x, alvo.y + alvo.h / 2.0 - y
            peso = {"K_RIGHT": dx, "K_LEFT": -dx, "K_DOWN": dy, "K_UP": -dy}
            onde = id(atual.widget) if atual else None
            tecla = max((t for t in peso if (onde, t) not in k["usadas"]), key=peso.get, default="K_RIGHT")
            k["usadas"].add((onde, tecla))
            k["setas"] += 1
        renpy.test.testkey.queue_keysym(None, tecla)

    def rw_rede_sem_linha(lido):
        return [c for _a, _b, c in rede["res"]["linhas"] if c not in lido]

    def rw_rede_pequenos(*nomes):
        """Botões com menos de 50 de altura, baixos demais para o dedo."""
        alturas = {id(f.widget): f.h for f in renpy.display.focus.focus_list}
        return [n for n in nomes if alturas[id(rw_rede_botao(n))] < 50]

    def rw_rede_sem_texto(k, lido):
        """Partes da explicação da camada que não aparecem em lido."""
        return [p for p in "qfl" if __(REDE_CAMADAS[k][p]) not in lido]

    def rw_rede_partida(modo):
        """Uma partida inteira com os rótulos conferidos. Devolve quantos quadros olhou por sala."""
        rede_comeca(modo)
        ruins, vistos, quadros = {}, set(), {1: 0, 2: 0, 3: 0}
        i = espera = 0
        while rede["fase"] != "fim" and i < 40000:
            i += 1
            if modo == "passo":
                # Do grupo saindo da rua até onde cada um parou.
                for chegou in (0.0, .1, .2, .35, .5, .7, .9, 1.0):
                    quadros[rede["sala"]] += 1
                    for r in rw_rede_quadro(rede_foto(chegou)):
                        ruins.setdefault((rede["sala"], r), "%s, %s" % (i, chegou))
                rede_responde(rw_rede_passo())
                continue
            if rede["cartao"]:
                for r in rw_rede_quadro(RedeMundo.pega()):
                    ruins.setdefault((rede["sala"], r), "faixa %s" % rede["cartao"])
                rede_fecha_cartao()
            w = RedeMundo.pega()
            # Na sala 2, para um pouco: dá tempo de alguém abrir a base antes dos papéis.
            parado = rede["troca"] and not rede["papeis"] and espera < 240
            espera += parado
            w.passo(1 / 30.0, **({} if parado else rw_rede_mao(w)))
            if i % 2 == 0 and rede["fase"] != "fim" and RedeMundo.atual is w:
                quadros[rede["sala"]] += 1
                for r in rw_rede_quadro(w):
                    ruins.setdefault((rede["sala"], r), i)
                vistos |= {r[0] for r in REDE_ARENA.rotulos}
        if ruins:
            raise Exception("%d sobreposições, %s: %s" % (len(ruins), modo, "; ".join("sala %s, %s (quadro %s)" % (s, r, q) for (s, r), q in list(ruins.items())[:14])))
        assert min(quadros.values()) > (3 if modo == "passo" else 40), quadros
        if modo == "tempo":
            faltam = {__(m) for m in ("errou e travou", "sem o código", "continua dentro", "abriu a base", "sessão encerrada")} - {__(v) for v in vistos}
            assert not faltam, faltam
        return quadros

    # ---------------- provas chamadas pelos casos ----------------

    def rw_rede_prova_aluna(modo, volta):
        rede_comeca(modo)
        (rw_rede_tempo_ate if modo == "tempo" else rw_rede_passo_ate)(lambda s: s["limpa"] and s["espera_cel"] and not s["cartao"])
        if volta == "trocar":
            rede_troca_modo()
        else:
            rede_entra_sala()
            rede_confere()
        passo = rede["modo"] == "passo"
        w = rede_foto() if passo else RedeMundo.pega()
        erros = rw_rede_quadro(w)
        assert not erros, erros
        espera = [p for p in w.gente if p.s == "espera"]
        caixa = [c for t, d, c in REDE_ARENA.rotulos if t == "perdi o celular"]
        assert len(espera) == 1 and len(caixa) == 1 and rede_alvo() == "celular", (len(espera), caixa)
        assert abs(caixa[0][0] + caixa[0][2] / 2 - espera[0].x * REDE_ESCALA) < 130 and abs(caixa[0][1] - espera[0].y * REDE_ESCALA) < 110, caixa
        if passo:
            q = next(q for q in rede_toques() if q[0] == "rede_celular")
            assert (q[2], q[3]) == (espera[0].x, espera[0].y), q
            rede_responde(("celular",))
        else:
            # Chegar perto dela resolve, sem outro grupo.
            rw_rede_tempo_ate(lambda s: s["celular"], limite=6)
        assert rede["celular"] and not rede["espera_cel"]

    def rw_rede_prova_troca():
        rede_comeca("passo")
        def confere(com, titulo):
            assert rede["foto"] == [] and rede["res"]["passada"] and rede["res"]["com"] == __(com), rede["res"]
            assert rede["res"]["titulo"] == titulo, rede["res"]["titulo"]
            erros = rw_rede_quadro(rede_foto())
            textos = [t for t, _d, _c in REDE_ARENA.rotulos]
            assert not erros and "passou" not in textos and "ficou fora" not in textos and "tem a senha" in textos, (erros, textos)
        rede_responde(("grupo",))
        assert not rede["res"].get("passada") and rede["foto"]
        rede_responde(("ligar", "email"))
        confere("só com a senha", "Grupo 1: 4 levaram 80 fichas")
        rede_responde(("cartao",))
        # App e logo a chave, antes de outro grupo tentar.
        rw_rede_passo_ate(lambda s: "app" in s["vistos"])
        rede_responde(("ligar", "chave"))
        confere("com App de código", "Grupo 4: 1 levou 20 fichas")
        rede_responde(("cartao",))
        rede_responde(("ligar", "email"))
        confere("com App de código", "Grupo 4: 1 levou 20 fichas")

    def rw_rede_placar():
        """Total, cadastro, última linha dele e fala: o que não pode mudar com a sala cumprida."""
        return (rede["saiu"], rede["luz"], [dict(c) for c in rede["cad"]], rede["log"], list(rede["dito"]))

    def rw_rede_prova_fecha(ordem, seta):
        """A sala 2 em tempo real, do último critério até a faixa."""
        rede_comeca("tempo")
        rede["sala"] = 2
        rede_entra_sala()
        dt, w = 1 / 30.0, RedeMundo.pega()
        w.v.x, w.v.y = 1500, 60
        if ordem == "papeis":
            rw_rede_liga("troca")
            rw_rede_liga("sessao")
            espera = lambda: rede["viu"].get("pc")
        else:
            rw_rede_liga("troca")
            rw_rede_liga("papeis")
            # Alguém com a própria ficha na mão quando a última camada liga.
            espera = lambda: rede["viu"].get("papeisF") and any(t.q for t in w.invasores)
        for _i in range(1200):
            if espera():
                break
            w.passo(dt)
        assert espera() and not rede["trans"], rede_agora()
        rw_rede_liga(ordem)
        for _i in range(1200):
            if rede["trans"]:
                break
            w.passo(dt)
        antes, tempo, quadros = rw_rede_placar(), rede_tempo_de_ler(), 0
        assert rede["trans"]
        while rede["trans"] and not rede["cartao"] and quadros < 300:
            if seta == "atirando" and w.invasores:
                # Em cima de quem ficou na sala: nem a luz nem o esbarrão contam mais.
                w.v.x, w.v.y = w.invasores[0].x - 30, w.invasores[0].y
            w.passo(dt, luz=seta == "atirando")
            quadros += 1
            agora = rw_rede_placar()
            assert agora == antes, ("%s, %.2f s depois" % (ordem, quadros * dt), [(a, b) for a, b in zip(antes, agora) if a != b])
        assert rede["cartao"] == ["sala", 2], rede["cartao"]
        assert abs(quadros * dt - tempo) < .1, (quadros * dt, tempo)
        # A luz que já varria a sala termina: ninguém de fora fica à vista.
        assert ordem == "papeis" or not w.invasores, len(w.invasores)

    def rw_rede_prova_leitura(modo):
        rede_comeca(modo)
        lidas, falas, placar = [], {}, {}
        for _i in range(40000):
            if rede["fase"] == "fim":
                break
            if rede["cartao"]:
                lidas.append(rede["cartao"][1])
                rede_fecha_cartao()
                continue
            if rede["trans"] and rede["sala"] not in falas:
                falas[rede["sala"]] = [rede["dito"][1], 0]
                placar[rede["sala"]] = rw_rede_placar()
            if rede["trans"] and not rede["fim"]:
                falas[rede["sala"]][1] += 1
                assert rw_rede_placar() == placar[rede["sala"]], (rede["sala"], falas, rw_rede_placar())
            if modo == "passo":
                rede_responde(rw_rede_passo())
            else:
                w = RedeMundo.pega()
                w.passo(1 / 30.0, **rw_rede_mao(w))
        assert lidas == ["email", "sms", "app", "chave", "rosto", 1, "troca", "papeis", "sessao", 2, "registro", "alerta", "backup"], lidas
        assert falas[1][0] == "O rosto fica no aparelho e só abre a chave. Para o portal, não vai foto nenhuma.", falas
        assert falas[3][0].startswith("A base de notas voltou"), falas
        # Em tempo real a fala fica pelo menos três segundos e meio na tela.
        assert modo == "passo" or min(falas[1][1], falas[3][1]) > 105, falas

    def rw_rede_prova_parado():
        luz = []
        antes = RedeArena.barra
        def barra(self, rv, cor, x, y, w, h):
            if h == 725 and w < 200:
                luz.append((cor, x))
            return antes(self, rv, cor, x, y, w, h)
        RedeArena.barra = barra
        try:
            rede_comeca("tempo")
            rede["sala"] = 2
            rede_entra_sala()
            w = RedeMundo.pega()
            assert len(w.invasores) == 4
            rw_rede_liga("sessao")
            rw_rede_quadro(w)
            w.passo(1 / 30.0)
            rw_rede_quadro(w)
            # Todos saem no mesmo instante, sem a luz atravessar a sala.
            assert not w.invasores and w.varre is None and not luz, luz
            rw_rede_tempo_ate(lambda s: s["trans"])
            w = RedeMundo.pega()
            for _i in range(60):
                w.passo(1 / 30.0)
                rw_rede_quadro(w)
            assert not luz, luz
            rw_rede_tempo_ate(lambda s: s["fim"])
            w = RedeMundo.pega()
            w.passo(1 / 30.0)
            assert w.fecha == 1.0, w.fecha
        finally:
            RedeArena.barra = antes

    def rw_rede_prova_cache():
        import random
        rede_comeca("tempo")
        w, contas = RedeMundo.pega(), []
        # Oito grupos passando só com a senha, em quadros de duração desigual.
        while rede["ondas"] < 8:
            w.passo(random.uniform(.012, .04))
            rw_rede_quadro(w)
            if rede["ondas"] > len(contas):
                contas.append(sum(k[0] == "saida_aberta" for k in _rede_pecas if isinstance(k, tuple)))
        renpy.log("rede: tamanhos da saída por grupo %s, %d peças" % (contas, len(_rede_pecas)))
        assert rede["saiu"] > 340 + 6 * 80 and contas[-1] == contas[3] and contas[-1] <= 4, contas

    def rw_rede_prova_dono():
        rede_comeca("tempo")
        rede["sala"] = 3
        rede_entra_sala()
        rw_rede_liga("registro")
        rw_rede_liga("alerta")
        w = RedeMundo.pega()
        um, outro = w.gente[1], w.gente[5]
        ruins, juntas, vistos = {}, 0, 0
        for x, y in ((500, 250), (1080, 335), (150, 90), (800, 460)):
            for dx in range(-150, 151, 25):
                for dy in range(-120, 121, 20):
                    if _rede_math.hypot(dx, dy) < 60:
                        continue
                    for i, p in enumerate(w.gente):
                        p.x, p.y, p.rastro = 1420, 60 + i * 5, []
                    um.x, um.y, outro.x, outro.y = x, y, x + dx, y + dy
                    w.v.x, w.v.y = x - (10 if dx > 0 else -10), y
                    if outro.x < 60 or outro.y < 50:
                        continue
                    juntas += 1
                    for r in rw_rede_quadro(w):
                        ruins.setdefault(r, (x, y, dx, dy))
                    vistos += sum(d is outro for _t, d, _c in REDE_ARENA.rotulos)
        assert juntas > 300 and not ruins, (len(ruins), list(ruins.items())[:8])
        # A outra perde o rótulo só quando não há lugar.
        assert vistos > juntas * .7, (vistos, juntas)

label rw_teste_rede(modo="tempo", sala=1):
    window hide
    $ rede_comeca(modo)
    $ rede["sala"] = sala
    if sala > 1:
        $ rede.update(limpa=True, celular=True, rosto="aparelho", seg="chave", vistos=list(REDE_DEGRAUS), testadas=list(REDE_DEGRAUS))
    if sala > 2:
        $ rede.update(troca=True, papeis=True, sessao=True)
    $ rede_entra_sala()
    call rede_laco from _rw_teste_rede_laco
    "Fim do teste da rede."
    return

init python:
    def rw_rede_op():
        return next(o for o in im_opcoes(7, todas=True) if o["acao"] == "laboratorio_rede")

    def rw_rede_reg():
        return (store.im_minutos, (store.game_hour, store.game_minute), len(im_registro_bloco(7)["acoes"]))

# O laboratório pelo caminho do mapa, com cobrança e registro.
label rw_teste_rede_mapa:
    call im_executar(7, ("acao", "laboratorio", "laboratorio_rede", "laboratorio"))
    "De volta ao mapa."
    return

# Encerra a interação atual, como um marco da arena.
screen rw_rede_marco():
    zorder 900
    timer .01 action [Hide("rw_rede_marco"), Return("marco")]

# Uma tecla a cada instante, sem encerrar a interação.
screen rw_rede_teclado():
    zorder 901
    timer .12 repeat True action Function(rw_rede_tecla)

# Uma foto a cada décimo de segundo, sem encerrar a interação.
screen rw_rede_filme(nome, quantas):
    zorder 901
    timer .1 repeat True action Function(rw_rede_quadro_filme, nome, quantas)

testsuite rede_capturas:
    enabled False
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 120
            renpy.set_physical_size((1920, 1080))
            persistent.vida_movimento = True
            persistent.texto_maior = False
            RedeArena.vigia_foco = False
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"

    # Doze invasores ao mesmo tempo: o dobro do pior caso do jogo.
    testcase medir:
        run Function(renpy.call, "rw_teste_rede", "tempo", 1)
        pause until screen "rede_tela"
        pause 2.0
        $ RedeArena.medidas = []
        pause 6.0
        $ rw_rede_medida("sala1")
        python hide:
            w = RedeMundo.pega()
            for i in range(12):
                w.invasores.append(_rede_invasor(700 + i * 40, 120 + i * 45, tipo=REDE_ONDA[i % 5], s="parado", q=20))
            for i in range(60):
                w.brilho(600 + i * 12, 400, "luz", 3)
        $ RedeArena.medidas = []
        pause 6.0
        $ rw_rede_medida("doze_invasores")
        $ rw_rede_foto("medir")
        $ RedeArena.medidas = None

    # Uma foto de cada sala nos dois modos e nos dois tamanhos de texto, mais convite, conversa e fim.
    testcase salas:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ renpy._rw_suf = "_maior" if maior else ""
        run Function(renpy.call, "rw_teste_rede", "tempo", 1)
        pause until screen "rede_tela"
        python hide:
            rw_rede_tempo_ate(lambda s: s["cartao"])
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 1.0
        $ rw_rede_foto("cartao" + renpy._rw_suf)
        python hide:
            rw_rede_tempo_ate(lambda s: s["seg"] == "sms" and not s["cartao"])
            w = RedeMundo.pega()
            for i in range(110):
                w.passo(1 / 30.0, luz=i > 100)
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.3
        $ rw_rede_foto("sala1" + renpy._rw_suf)
        $ rw_rede_tempo_ate(lambda s: s["limpa"] and s["celular"])
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.3
        $ rw_rede_foto("sala1_rosto" + renpy._rw_suf)
        python hide:
            rw_rede_tempo_ate(lambda s: s["sala"] == 2 and s["troca"] and not s["cartao"])
            w = RedeMundo.pega()
            for i in range(50):
                w.passo(1 / 30.0, dx=-1 if i < 25 else 0)
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.3
        $ rw_rede_foto("sala2" + renpy._rw_suf)
        $ rw_rede_tempo_ate(lambda s: s["sala"] == 3 and not s["cartao"])
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.5
        $ rw_rede_foto("sala3_antes" + renpy._rw_suf)
        python hide:
            rw_rede_tempo_ate(lambda s: s["alerta"] and len(s["bloq"]) == 1)
            w = RedeMundo.pega()
            for i in range(40):
                w.passo(1 / 30.0)
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.3
        $ rw_rede_foto("sala3" + renpy._rw_suf)
        $ rw_rede_tempo_ate(lambda s: s["fase"] == "fim")
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.6
        $ rw_rede_foto("fim" + renpy._rw_suf)
        click id "rede_doze"
        pause 0.4
        keysym "K_PAGEDOWN"
        pause 0.4
        $ rw_rede_foto("fim_camadas" + renpy._rw_suf)

    testcase passos:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ renpy._rw_suf = "_maior" if maior else ""
        run Function(renpy.call, "rw_teste_rede", "passo", 1)
        pause until screen "rede_tela"
        $ rw_rede_passo_ate(lambda s: "email" in s["vistos"])
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.5
        $ rw_rede_foto("passo1" + renpy._rw_suf)
        $ rw_rede_passo_ate(lambda s: s["seg"] == "app")
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.8
        $ rw_rede_foto("passo_camada" + renpy._rw_suf)
        click id "rede_ler"
        pause 0.3
        $ rw_rede_foto("passo_lista" + renpy._rw_suf)
        click id "rede_painel_fecha"
        $ rw_rede_passo_ate(lambda s: s["limpa"])
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.5
        $ rw_rede_foto("passo_rosto" + renpy._rw_suf)
        $ rw_rede_passo_ate(lambda s: s["trans"] and not s["cartao"])
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.5
        $ rw_rede_foto("passo_ultima_fala" + renpy._rw_suf)
        $ rw_rede_passo_ate(lambda s: s["cartao"])
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.5
        $ rw_rede_foto("passo_fecha" + renpy._rw_suf)
        $ rw_rede_passo_ate(lambda s: s["sala"] == 2 and s["troca"] and not s["cartao"])
        $ rede_passo_minuto()
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.5
        $ rw_rede_foto("passo2" + renpy._rw_suf)
        $ rw_rede_passo_ate(lambda s: s["sala"] == 3 and not s["cartao"])
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.5
        $ rw_rede_foto("passo3_antes" + renpy._rw_suf)
        $ rw_rede_passo_ate(lambda s: len(s["bloq"]) == 2)
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.5
        $ rw_rede_foto("passo3" + renpy._rw_suf)
        click id "rede_menu"
        pause 0.3
        $ rw_rede_foto("passo_menu" + renpy._rw_suf)

    testcase fechamentos:
        parameter maior = [False, True]
        parameter sala = [1, 2]
        $ persistent.texto_maior = maior
        run Function(renpy.call, "rw_teste_rede", "passo", sala)
        pause until screen "rede_tela"
        $ rw_rede_cumpre(sala)
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.8
        $ rw_rede_foto("fechamento%d%s" % (sala, "_maior" if maior else ""))

    # Quem sai antes de socorrer a aluna e volta: ela espera na porta.
    testcase retomada:
        parameter modo = ["tempo", "passo"]
        run Function(renpy.call, "rw_teste_rede", modo, 1)
        pause until screen "rede_tela"
        $ (rw_rede_tempo_ate if modo == "tempo" else rw_rede_passo_ate)(lambda s: s["limpa"] and s["espera_cel"] and not s["cartao"])
        $ rede_entra_sala()
        $ rede_confere()
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.5
        $ rw_rede_foto("retomada_" + modo)

    # Uma camada sendo ligada, quadro a quadro.
    testcase ligar:
        run Function(renpy.call, "rw_teste_rede", "tempo", 1)
        pause until screen "rede_tela"
        python hide:
            rw_rede_tempo_ate(lambda s: s["viu"].get("senhaL"))
            w = RedeMundo.pega()
            for i in range(60):
                w.passo(1 / 30.0)
            w.invasores, w.v.x, w.v.y = [], 790, 500
            renpy._rw_n = 0
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.3
        $ RedeTeclas.alvo = (860, 600)
        $ renpy.show_screen("rw_rede_filme", "ligar", 24)
        $ renpy.restart_interaction()
        pause until eval renpy._rw_n >= 24 timeout 30
        $ RedeTeclas.solta()

    testcase historia:
        $ set_time(19, 0)
        run Function(renpy.call, "rede_convite_semana7")
        advance until "Ainda bem que você tá de pé"
        pause 3.0
        $ rw_rede_foto("convite")
        advance until screen "choice"
        $ rw_rede_foto("convite_menu")
        click "Vou agora"
        advance until "Cheguei com reforço"
        pause 2.5
        $ rw_rede_foto("laboratorio_rafa")
        advance until "Você e mais 41"
        pause 2.5
        $ rw_rede_foto("laboratorio_helena")
        advance until "que bom que veio mais gente" timeout 30
        pause 2.5
        $ rw_rede_foto("laboratorio_neutra")
        advance until screen "rede_escolha"
        pause 0.4
        $ rw_rede_foto("escolha")

testsuite rede_centro:
    # O jogo no centro da tela. Os casos de "tela" também rodam, e falham, no código anterior.
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            # Com a máquina cheia, voltar ao menu principal passa dos cinco segundos de costume.
            ts._test.timeout = 30
            renpy._rw_rede_prefs = (persistent.vida_movimento, persistent.texto_maior, _preferences.transitions)
            persistent.vida_movimento, persistent.texto_maior = True, False
            RedeArena.vigia_foco = False
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"

    after testcase:
        python hide:
            persistent.vida_movimento, persistent.texto_maior, _preferences.transitions = renpy._rw_rede_prefs
            RedeArena.vigia_foco = True

    testcase tela_livre_em_cada_sala:
        parameter maior = [False, True]
        parameter modo = ["tempo", "passo"]
        parameter sala = [1, 2, 3]
        $ persistent.texto_maior = maior
        run Function(renpy.call, "rw_teste_rede", modo, sala)
        pause until screen "rede_tela"
        if eval modo == "tempo":
            $ RedeMundo.pega().prox = 999
        pause 0.3
        $ rw_rede_confere_tela("sala %d, %s, começo" % (sala, modo))

    testcase tela_livre_com_camada_nova:
        parameter maior = [False, True]
        parameter modo = ["tempo", "passo"]
        $ persistent.texto_maior = maior
        run Function(renpy.call, "rw_teste_rede", modo, 2)
        pause until screen "rede_tela"
        $ rede_acende("papeis")
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.8
        $ rw_rede_confere_tela("camada nova, " + modo)

    testcase fechamento_inteiro_nas_duas_letras:
        parameter maior = [False, True]
        parameter modo = ["tempo", "passo"]
        parameter sala = [1, 2]
        $ persistent.texto_maior = maior
        run Function(renpy.call, "rw_teste_rede", modo, sala)
        pause until screen "rede_tela"
        $ rw_rede_cumpre(sala)
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.8
        python hide:
            erros = rw_rede_confere_faixa()
            assert not erros, erros

    testcase faixa_da_camada_inteira:
        parameter maior = [False, True]
        parameter camada = ["troca", "rosto"]
        $ persistent.texto_maior = maior
        run Function(renpy.call, "rw_teste_rede", "passo", 1 if camada == "rosto" else 2)
        pause until screen "rede_tela"
        if eval camada == "rosto":
            $ rede.update(limpa=True, celular=True, rosto="aparelho", seg="chave", vistos=list(REDE_DEGRAUS), testadas=list(REDE_DEGRAUS))
        $ rede["cartao"] = ["ficha", camada]
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.8
        python hide:
            erros = rw_rede_confere_faixa()
            assert not erros, erros

    # Duas contas com o mesmo número, uma do lado da outra: o rótulo tem de ser da que está perto da seta.
    testcase rotulo_e_de_quem_esta_perto:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_rede_prova_dono()

    testcase rotulos_nao_se_cobrem:
        parameter maior = [False, True]
        parameter modo = ["tempo", "passo"]
        $ persistent.texto_maior = maior
        $ rw_rede_partida(modo)

    testcase seta_entre_contas:
        # Na sala 3, a seta cruzava “60 fichas” e “bloqueada” (7) e três crachás se empilhavam (22).
        $ persistent.texto_maior = True
        python hide:
            import random
            antes = store._rede_random
            try:
                for semente in (7, 22):
                    store._rede_random = random.Random(semente)
                    rw_rede_partida("tempo")
            finally:
                store._rede_random = antes

testsuite rede:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            # Com a máquina cheia, voltar ao menu principal passa dos cinco segundos de costume.
            ts._test.timeout = 30
            renpy._rw_rede_prefs = (persistent.vida_movimento, persistent.texto_maior, persistent.rede_devagar, _preferences.transitions)
            persistent.vida_movimento, persistent.texto_maior, persistent.rede_devagar = True, False, False
            RedeArena.vigia_foco = False
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"

    after testcase:
        python hide:
            persistent.vida_movimento, persistent.texto_maior, persistent.rede_devagar, _preferences.transitions = renpy._rw_rede_prefs
            RedeArena.vigia_foco = True

    testcase porta_segue_a_regra:
        # Quem passa por cada camada: é o conteúdo que o jogo ensina.
        assert eval {seg: [t for t in REDE_ONDA if rede_julga(t, seg)[0]] for seg in (None,) + REDE_DEGRAUS} == {None: ["copia", "chip", "caixa", "isca"], "email": ["caixa", "isca"], "sms": ["chip", "isca"], "app": ["isca"], "chave": []}
        # Seis camadas têm cartão e todas têm imagem de botão e de ficha.
        assert eval all(renpy.loadable("images/evolucao/rede/ficha_%s@2.webp" % k) for k in REDE_ORDEM)
        assert eval all(renpy.loadable("images/evolucao/rede/%s%s.webp" % (n, "" if n in REDE_SEM_DOBRO else "@2")) for n in REDE_FOLHAS)

    testcase degraus_abrem_em_ordem:
        $ rede_comeca("passo")
        assert eval [rede_falta(k) for k in REDE_DEGRAUS] == ["senha", "email", "sms", "app"]
        assert eval not rede_acende("email") and not rede_acende("chave") and rede["seg"] is None
        $ rede_passo_grupo()
        assert eval rede_falta("email") is None and rede_falta("sms") == "email"
        python hide:
            for k in REDE_DEGRAUS:
                i = REDE_DEGRAUS.index(k)
                assert all(not rede_acende(q) for q in REDE_DEGRAUS[i + 1:])
                assert rede_acende(k) and k not in rede["vistos"]
                rede_passo_grupo()
                assert k in rede["vistos"]
            # Voltar a um degrau já aberto continua possível.
            assert rede["limpa"] and rede_acende("email")

    testcase sala2_e_livre_e_alerta_espera_o_registro:
        python hide:
            import itertools
            for ordem in itertools.permutations(("troca", "papeis", "sessao")):
                rede_comeca("passo")
                rw_rede_passo_ate(lambda s: s["sala"] == 2 and not s["cartao"])
                for k in ordem:
                    assert rede_falta(k) is None, (ordem, k)
                    rw_rede_liga(k)
                rede_passo_minuto()
                assert rede["trans"] and not rede["cartao"], ordem
                rede_responde(("fechar",))
                assert rede["cartao"] == ["sala", 2], ordem
            rede_fecha_cartao()
            assert rede["sala"] == 3 and rede_falta("alerta") == "registro"
            assert not rede_acende("alerta") and not rede["alerta"]
            rede_confere_conta(1)
            assert rede["bloq"] == []
            assert not rede_acende("backup")
            rw_rede_liga("registro")
            rw_rede_liga("alerta")

    testcase marli_nao_e_bloqueada_e_backup_vem_no_fim:
        python hide:
            rede_comeca("passo")
            rw_rede_passo_ate(lambda s: s["sala"] == 3 and s["alerta"])
            rede_confere_conta(3)
            assert rede["conf"] == [3] and rede["bloq"] == []
            for i in (1, 5):
                rede_confere_conta(i)
            assert rede["apagou"] and not rede_acende("backup")
            rede_confere_conta(7)
            antes = rede["saiu"]
            assert rede_acende("backup") and rede["cartao"] == ["ficha", "backup"] and not rede["trans"]
            rede_responde(("cartao",))
            assert rede["trans"] and not rede["fim"]
            rede_responde(("fechar",))
            assert rede["fim"] and rede["fase"] == "fim" and rede["saiu"] == antes

    testcase voltar_um_passo_desfaz_inteiro:
        python hide:
            rede_comeca("passo")
            rede_passo_grupo()
            antes = (rede["saiu"], repr(rede["cad"]), rede["seg"], repr(rede["vistos"]))
            rede_acende("email")
            rede_passo_grupo()
            rede_volta_passo()
            rede_volta_passo()
            assert (rede["saiu"], repr(rede["cad"]), rede["seg"], repr(rede["vistos"])) == antes
            rede_volta_passo()
            assert rede["saiu"] == 340 and not rede["hist"]
            rede_volta_passo()

    testcase refazer_a_sala_preserva_as_outras:
        python hide:
            rede_comeca("passo")
            rw_rede_passo_ate(lambda s: s["sala"] == 2 and s["troca"])
            rede_refaz_sala()
            assert rede["sala"] == 2 and not rede["troca"] and rede["seg"] == "chave" and rede["celular"]
            rw_rede_passo_ate(lambda s: s["sala"] == 3 and s["registro"])
            rede_refaz_sala()
            assert rede["sala"] == 3 and not rede["registro"] and rede["papeis"] and rede["sessao"]
            rw_rede_passo_ate(lambda s: s["fase"] == "fim")

    # O mundo em movimento, no passo de 30 quadros, sem esperar o relógio.
    testcase tempo_real_chega_ao_fim:
        parameter movimento = [True, False]
        $ persistent.vida_movimento = movimento
        python hide:
            rede_comeca("tempo")
            t1 = rw_rede_tempo_ate(lambda s: s["sala"] == 2)
            t2 = rw_rede_tempo_ate(lambda s: s["sala"] == 3)
            t3 = rw_rede_tempo_ate(lambda s: s["fase"] == "fim")
            renpy.log("rede: salas em %d, %d e %d s" % (t1, t2, t3))
            assert rede["fim"] and len(rede["feito"]) == 12 and rede["saiu"] > 340
        assert eval all(rede["viu"].get("c_" + k) for k in ("email", "sms", "app", "chave", "troca", "papeis", "sessao", "registro", "alerta", "backup"))

    testcase luz_devolve_a_ficha_e_so_atrasa:
        python hide:
            rede_comeca("tempo")
            w = RedeMundo.pega()
            w.prox = 999
            ficha = rede_copia_ficha(20)
            t = _rede_invasor(1100, 330, tipo="copia", s="sai", q=20, ficha=ficha)
            w.invasores.append(t)
            assert any(c["e"] == "copiada" for c in rede["cad"])
            for i in range(20):
                w.passo(1 / 30.0, luz=True)
                if t.q == 0:
                    break
            assert t.q == 0 and t.s == "foge" and rede["luz"] == 20 and rede["saiu"] == 340
            assert not any(c["e"] == "copiada" for c in rede["cad"])

    testcase alerta_trancado_na_arena:
        python hide:
            rede_comeca("tempo")
            rede.update(sala=3)
            rede_entra_sala()
            w = RedeMundo.pega()
            for i in range(60):
                w.passo(1 / 30.0, alvo=(680, 600))
            assert not rede["alerta"]
            assert any(e.texto == REDE_FALTA["registro"][1] for e in w.etiquetas)

    testcase teclado_move_pausa_e_solta:
        run Function(renpy.call, "rw_teste_rede", "tempo", 1)
        pause until screen "rede_tela"
        $ RedeMundo.pega().prox = 999
        $ renpy._rw_rede_x = RedeMundo.pega().v.x
        $ RedeTeclas.baixo.add("d")
        pause 0.3
        # keysym aperta e solta: soltar para a seta.
        keysym "K_RIGHT"
        pause 0.2
        assert eval RedeMundo.pega().v.x > renpy._rw_rede_x and not RedeTeclas.baixo
        $ RedeTeclas.baixo.add("luz")
        keysym "K_p"
        pause 0.3
        assert eval RedeMundo.pausa and not RedeTeclas.baixo
        $ renpy._rw_rede_t = RedeMundo.pega().t
        pause 0.4
        assert eval RedeMundo.pega().t == renpy._rw_rede_t
        # Em pausa, os botões funcionam; "Continuar" volta ao jogo.
        click id "rede_pausar"
        pause 0.3
        assert eval not RedeMundo.pausa and RedeMundo.pega().t > renpy._rw_rede_t
        keysym "K_ESCAPE"
        pause 0.3
        assert eval RedeMundo.pausa and not renpy.context()._menu
        keysym "K_ESCAPE"
        pause until eval renpy.context()._menu
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause until screen "rede_tela"

    testcase dedo_liga_a_camada_no_tempo_real:
        $ rw_toque_ligar(True)
        run Function(renpy.call, "rw_teste_rede", "tempo", 1)
        pause until screen "rede_tela"
        python hide:
            rw_rede_tempo_ate(lambda s: s["viu"].get("senhaL"))
            w = RedeMundo.pega()
            w.invasores, w.prox = [], 999
            w.v.x, w.v.y = 700, 500
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.3
        # Segurar o dedo na peça leva a seta até ela e liga a camada.
        $ renpy.test.testmouse.move_mouse(int(860 * REDE_ESCALA), int(600 * REDE_ESCALA + REDE_BARRA))
        $ renpy.test.testmouse.press_mouse(1)
        pause until eval rede_faixa() == ["ficha", "email"] timeout 10
        $ renpy.test.testmouse.release_mouse(1)
        pause 0.8
        # Os alvos da barra e da faixa servem para o dedo.
        python hide:
            pequenos = rw_rede_pequenos("rede_lista_bt", "rede_ler", "rede_cartao_ok")
            assert not pequenos, pequenos
        click id "rede_cartao_ok"
        pause until eval rede_faixa() is None
        pause 0.2
        python hide:
            pequenos = rw_rede_pequenos("rede_lista_bt", "rede_menu", "rede_pausar")
            assert not pequenos, pequenos
        $ rw_toque_ligar(False)

    testcase passo_a_passo_lido_em_voz:
        run Function(renpy.call, "rw_teste_rede", "passo", 1)
        pause until screen "rede_tela"
        $ rede_responde(("grupo",))
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.3
        python hide:
            # Cada peça diz o nome; a trancada diz o que falta; o resultado vem inteiro.
            for q in rede_toques():
                lido = renpy.get_widget("rede_tela", q[0])._tts_all(raw=False)
                assert q[6] in lido.replace("\u2011", "-"), (q[0], lido)
            assert __(REDE_FALTA[rede_falta("chave")][2]) in renpy.get_widget("rede_tela", "rede_ligar_chave")._tts_all(raw=False)
            lido = rw_rede_botao("rede_ver")._tts_all(raw=False)
            faltam = rw_rede_sem_linha(lido)
            assert not faltam, (faltam, lido)
            tela = renpy.get_screen("rede_tela")._tts_all(raw=False)
            assert __(rede_objetivo()) in tela and __(rede["dito"][1]) in tela, tela

    testcase parado_nada_se_mexe:
        # Sem movimento, dois quadros seguidos do passo a passo e da faixa saem iguais.
        $ persistent.vida_movimento = False
        run Function(renpy.call, "rw_teste_rede", "passo", 1)
        pause until screen "rede_tela"
        $ rede_responde(("grupo",))
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.2
        $ renpy._rw_a = renpy.screenshot_to_bytes((960, 540))
        pause 0.5
        $ renpy._rw_b = renpy.screenshot_to_bytes((960, 540))
        assert eval renpy._rw_a == renpy._rw_b and rede_foto().chegou == 1.0
        assert eval RedeArena().andou(0) == 1.0

    testcase passo_a_passo_pelos_botoes:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Function(renpy.call, "rw_teste_rede", "passo", 1)
        pause until screen "rede_tela"
        # Botão com cadeado não aciona.
        click id "rede_ligar_email"
        assert eval rede["seg"] is None
        # Mas diz o que falta, na faixa de baixo.
        pause 0.2
        assert id "rede_falta"
        click id "rede_aviso_ok"
        click id "rede_grupo"
        pause until eval rede["ondas"] == 1
        click id "rede_ligar_email"
        pause until eval rede["seg"] == "email"
        # A camada nova espera a leitura, e nada da arena responde até lá.
        assert eval rede_faixa() == ["ficha", "email"] and renpy.get_widget("rede_tela", "rede_grupo") is None
        pause 0.8
        click id "rede_cartao_ok"
        pause until eval rede_faixa() is None
        # Tocar de novo na camada ligada mostra a explicação outra vez, sem mudar o jogo.
        click id "rede_ligar_email"
        pause 0.2
        assert eval rede["seg"] == "email" and renpy.get_widget("rede_tela", "rede_aviso_ok") is not None
        click id "rede_aviso_ok"
        python hide:
            for _i in range(40):
                if rede["cartao"] == ["ficha", "rosto"]:
                    break
                rede_responde(rw_rede_passo())
        $ renpy.restart_interaction()
        pause 0.8
        assert eval rede_faixa() == ["ficha", "rosto"]
        click id "rede_cartao_ok"
        # Antes de a sala fechar, a fala da professora fica no balão até Continuar.
        pause until eval rede["trans"] and rede_faixa() is None
        pause 0.8
        assert eval "não vai foto nenhuma" in renpy.get_widget("rede_tela", "rede_fala")._tts_all(raw=False)
        click id "rede_fechar"
        pause until eval rede_faixa() == ["sala", 1]
        pause 0.8
        click id "rede_cartao_ok"
        pause until eval rede["sala"] == 2
        click id "rede_minuto"
        pause until eval rede["res"] is not None
        click id "rede_ver"
        pause 0.3
        assert id "rede_painel"
        click id "rede_painel_fecha"
        pause 0.3
        assert eval renpy.get_widget("rede_tela", "rede_painel") is None

    testcase sala3_pelas_contas_da_arena:
        run Function(renpy.call, "rw_teste_rede", "passo", 3)
        pause until screen "rede_tela"
        # Sem registro não há o que conferir.
        assert eval renpy.get_widget("rede_tela", "rede_conta_1") is None
        $ rw_rede_liga("registro")
        $ rw_rede_liga("alerta")
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause until eval renpy.get_widget("rede_tela", "rede_conta_1") is not None timeout 10
        click id "rede_conta_1"
        pause until eval rede["bloq"] == [1]
        click id "rede_conta_3"
        pause until eval rede["conf"] == [3]
        assert eval renpy.get_widget("rede_tela", "rede_conta_3") is None

    testcase passo_a_passo_so_no_teclado:
        # Setas e Enter do começo ao fim, sem mouse e sem foco forçado.
        run Function(renpy.call, "rw_teste_rede", "passo", 1)
        pause until screen "rede_tela"
        $ renpy._rw_teclado = {"nome": None, "vezes": 0, "usadas": set(), "erro": None, "setas": 0, "enter": 0}
        $ renpy.show_screen("rw_rede_teclado")
        $ renpy.restart_interaction()
        pause until eval rede["fase"] == "fim" or renpy._rw_teclado["erro"] timeout 100
        $ renpy.hide_screen("rw_rede_teclado")
        assert eval renpy._rw_teclado["erro"] is None
        assert eval rede["sala"] == 3 and rede["backup"] and renpy._rw_teclado["setas"] > 10 and renpy._rw_teclado["enter"] > 25

    testcase explicacao_inteira_fica_na_lista:
        parameter modo = ["tempo", "passo"]
        run Function(renpy.call, "rw_teste_rede", modo, 2)
        pause until screen "rede_tela"
        $ rede_acende("papeis")
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause until eval renpy.get_widget("rede_tela", "rede_ler") is not None timeout 10
        python hide:
            lido = rw_rede_botao("rede_ler").style.alt
            assert not rw_rede_sem_texto("papeis", lido), lido
        pause 0.8
        # Pelo teclado: o foco inicial da lista só vale para quem não está no mouse.
        python hide:
            rw_rede_foco("rede_ler")
        keysym "K_RETURN"
        pause until eval renpy.get_widget("rede_tela", "rede_painel_rola") is not None timeout 10
        pause 0.2
        python hide:
            lista = renpy.get_widget("rede_tela", "rede_painel_rola")
            lido = lista._tts_all(raw=False)
            assert not rw_rede_sem_texto("papeis", lido), lido
            assert renpy.display.focus.get_focused() is lista
            assert __("Feche a lista e toque em Continuar.") in lido, lido
        # A lista abre com o foco, então o leitor já a lê; as setas levam a Fechar e trazem de volta.
        keysym "K_RIGHT"
        pause 0.2
        assert eval renpy.display.focus.get_focused() is rw_rede_botao("rede_painel_fecha")
        keysym "K_LEFT"
        pause 0.2
        assert eval renpy.display.focus.get_focused() is renpy.get_widget("rede_tela", "rede_painel_rola")
        # No fim da lista, a seta para baixo também chega a Fechar.
        $ renpy.get_widget("rede_tela", "rede_painel_rola").yadjustment.change(100000)
        keysym "K_DOWN"
        pause 0.2
        assert eval renpy.display.focus.get_focused() is rw_rede_botao("rede_painel_fecha")
        keysym "K_ESCAPE"
        pause 0.3
        assert eval renpy.get_widget("rede_tela", "rede_painel") is None and rede_faixa() == ["ficha", "papeis"]

    testcase rosto_no_servidor_fica_explicado:
        run Function(renpy.call, "rw_teste_rede", "passo", 1)
        pause until screen "rede_tela"
        $ rw_rede_passo_ate(lambda s: s["limpa"] and s["celular"])
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause until eval renpy.get_widget("rede_tela", "rede_rosto_sv") is not None timeout 10
        click id "rede_rosto_sv"
        pause until eval rede["rosto_erro"]
        assert eval rede["rosto"] != "aparelho" and rede["sala"] == 1
        keysym "K_l"
        pause 0.3
        assert eval __("O servidor foi copiado. Uma senha se troca; um rosto, não. O jogo devolveu o rosto de treino.") in renpy.get_widget("rede_tela", "rede_painel_rola")._tts_all(raw=False)
        keysym "K_l"
        pause 0.3
        click id "rede_rosto_ap"
        pause until eval rede["rosto"] == "aparelho"

    testcase lista_e_menu_param_o_jogo:
        run Function(renpy.call, "rw_teste_rede", "tempo", 1)
        pause until screen "rede_tela"
        $ RedeMundo.pega().prox = 999
        keysym "K_l"
        pause 0.3
        assert id "rede_painel"
        $ renpy._rw_rede_t = RedeMundo.pega().t
        pause 0.4
        assert eval RedeMundo.pausa and RedeMundo.pega().t == renpy._rw_rede_t
        keysym "K_l"
        pause 0.3
        assert eval not RedeMundo.pausa and RedeMundo.pega().t > renpy._rw_rede_t
        # Quem já estava em pausa continua em pausa depois de fechar.
        keysym "K_p"
        pause 0.2
        click id "rede_menu"
        pause 0.2
        assert id "rede_sair"
        keysym "K_ESCAPE"
        pause 0.3
        assert eval RedeMundo.pausa and renpy.get_widget("rede_tela", "rede_sair") is None and not renpy.context()._menu
        click id "rede_menu"
        click id "rede_trocar"
        pause until eval rede["modo"] == "passo"

    testcase menu_em_movimento_para_e_volta:
        run Function(renpy.call, "rw_teste_rede", "tempo", 1)
        pause until screen "rede_tela"
        $ RedeMundo.pega().prox = 999
        pause 0.2
        assert eval not RedeMundo.pausa
        click id "rede_menu"
        pause 0.3
        assert eval RedeMundo.pausa and renpy.get_widget("rede_tela", "rede_sair") is not None
        # A barra diz como sair dali.
        assert eval __("Feche o menu para voltar ao jogo.") in rw_rede_barra()
        $ renpy._rw_rede_t = RedeMundo.pega().t
        pause 0.3
        assert eval RedeMundo.pega().t == renpy._rw_rede_t
        click id "rede_menu_fecha"
        pause 0.3
        assert eval not RedeMundo.pausa and RedeMundo.pega().t > renpy._rw_rede_t

    testcase perder_a_janela_solta_tecla_e_dedo:
        parameter preso = ["tecla", "dedo"]
        run Function(renpy.call, "rw_teste_rede", "tempo", 1)
        pause until screen "rede_tela"
        $ RedeMundo.pega().prox = 999
        python hide:
            import pygame
            renpy._rw_foco = pygame.key.get_focused
            pygame.key.get_focused = lambda: True
            RedeArena.vigia_foco = True
        pause 0.2
        if eval preso == "tecla":
            $ RedeTeclas.baixo.add("d")
        else:
            $ RedeTeclas.alvo = (1300, 400)
        pause 0.2
        python hide:
            import pygame
            pygame.key.get_focused = lambda: False
        pause until eval RedeMundo.pausa timeout 5
        assert eval not RedeTeclas.baixo and RedeTeclas.alvo is None
        python hide:
            import pygame
            pygame.key.get_focused = renpy._rw_foco
            RedeArena.vigia_foco = False
        # Quem volta clica em Continuar uma vez só: o dedo foi solto fora da janela e não conta mais.
        click id "rede_pausar"
        pause 0.2
        $ renpy._rw_rede_x = RedeMundo.pega().v.x
        pause 0.3
        assert eval not RedeMundo.pausa and RedeMundo.pega().v.x == renpy._rw_rede_x

    testcase lista_abre_com_a_faixa:
        parameter modo = ["tempo", "passo"]
        run Function(renpy.call, "rw_teste_rede", modo, 2)
        pause until screen "rede_tela"
        $ rede_acende("troca")
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause until eval renpy.get_widget("rede_tela", "rede_ler") is not None timeout 10
        pause 0.2
        keysym "K_l"
        pause 0.3
        assert id "rede_painel"
        assert eval __("Feche a lista para voltar ao jogo.") in rw_rede_barra()
        keysym "K_l"
        pause 0.3
        assert eval renpy.get_widget("rede_tela", "rede_painel") is None and rede_faixa() == ["ficha", "troca"]

    testcase save_no_fechamento_chega_ao_fim:
        run Function(renpy.call, "rw_teste_rede", "tempo", 3)
        pause until screen "rede_tela"
        python hide:
            for k in ("registro", "alerta"):
                rw_rede_liga(k)
            for i in (1, 5, 7):
                rede_confere_conta(i)
            rw_rede_liga("backup")
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause until eval rede["fim"] timeout 15
        pause 0.3
        assert eval rede["fase"] == "jogo"
        run FileSave("rw_rede3", confirm=False)
        pause until eval rede["fase"] == "fim" timeout 10
        run FileLoad("rw_rede3", confirm=False)
        pause until eval rede is not None and rede["fim"] and rede["fase"] == "jogo" timeout 15
        # Nenhum botão tira da pausa ali: a saída termina de fechar sozinha.
        pause until eval rede["fase"] == "fim" timeout 10
        pause 0.3
        click id "rede_terminar"
        advance until "Fim do teste da rede."

    testcase jogar_de_novo_comeca_sem_tecla_presa:
        run Function(renpy.call, "rw_teste_rede", "tempo", 3)
        pause until screen "rede_tela"
        # A tecla e o dedo são soltos na tela do fim, que não ouve a arena.
        $ RedeTeclas.baixo.add("d")
        $ RedeTeclas.alvo = (1300, 400)
        $ rede.update(fim=True, fase="fim")
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause until eval renpy.get_widget("rede_tela", "rede_terminar") is not None timeout 10
        click "Jogar de novo"
        pause until eval rede["fase"] == "jogo" and rede["sala"] == 1 timeout 10
        pause 0.2
        assert eval not RedeTeclas.baixo and RedeTeclas.alvo is None
        $ renpy._rw_rede_x = RedeMundo.pega().v.x
        pause 0.3
        assert eval RedeMundo.pega().v.x == renpy._rw_rede_x
        # O primeiro clique já vale.
        click id "rede_menu"
        pause 0.3
        assert id "rede_sair"

    testcase aluna_espera_na_retomada:
        parameter modo = ["tempo", "passo"]
        parameter volta = ["continuar", "trocar"]
        $ rw_rede_prova_aluna(modo, volta)

    testcase camada_trocada_tira_o_resultado_da_arena:
        $ rw_rede_prova_troca()
        run Function(renpy.call, "rw_teste_rede", "passo", 1)
        pause until screen "rede_tela"
        $ rw_rede_passo_ate(lambda s: s["seg"] == "email" and not s["cartao"])
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.4
        assert eval renpy.get_widget("rede_tela", "rede_ver") is None
        keysym "K_l"
        pause 0.3
        assert eval "Rodada passada, só com a senha" in renpy.get_widget("rede_tela", "rede_painel_rola")._tts_all(raw=False)

    testcase toda_camada_nova_se_explica_antes_de_a_sala_fechar:
        parameter modo = ["tempo", "passo"]
        $ rw_rede_prova_leitura(modo)

    testcase frases_curtas_dizem_o_que_importa:
        python hide:
            rede_comeca("passo")
            rede["sala"] = 2
            assert rede_objetivo() == "Gente de fora usa quatro contas. Ligue uma camada."
            for k, pedaco in (("troca", "Aqui, as sessões abertas continuam"), ("rosto", "a foto para o portal")):
                c = REDE_CAMADAS[k]
                assert pedaco in c["lc"] and pedaco in c["l"], k
            assert "desbloqueia a chave" in REDE_CAMADAS["rosto"]["fc"]

    testcase sala_cumprida_para_o_jogo_ate_a_faixa:
        parameter ordem = ["papeis", "sessao"]
        parameter movimento = [True, False]
        parameter seta = ["parada", "atirando"]
        $ persistent.vida_movimento = movimento
        $ rw_rede_prova_fecha(ordem, seta)

    testcase parado_tambem_no_tempo_real:
        $ persistent.vida_movimento = False
        $ rw_rede_prova_parado()

    testcase saida_guarda_poucos_tamanhos:
        $ rw_rede_prova_cache()

    testcase camada_nova_no_save_e_na_volta:
        run Function(renpy.call, "rw_teste_rede", "passo", 2)
        pause until screen "rede_tela"
        click id "rede_ligar_troca"
        pause until eval rede_faixa() == ["ficha", "troca"]
        pause 0.8
        run FileSave("rw_rede2", confirm=False)
        pause 0.3
        click id "rede_cartao_ok"
        pause until eval rede_faixa() is None
        run FileLoad("rw_rede2", confirm=False)
        pause until eval rede is not None and rede_faixa() == ["ficha", "troca"] timeout 15
        assert eval rede["troca"]
        run Rollback()
        pause until eval not rede["troca"] timeout 10
        assert eval rede_faixa() is None

    testcase save_no_meio_recomeca_em_pausa:
        run Function(renpy.call, "rw_teste_rede", "tempo", 3)
        pause until screen "rede_tela"
        $ rede_acende("registro")
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        # O save guarda o começo da interação: salvar antes de o marco fechá-la perderia a camada.
        pause until eval renpy.get_screen("rw_rede_marco") is None and renpy.get_screen("rede_tela") is not None timeout 15
        pause until eval rede["registro"] and RedeMundo.atual is not None
        run FileSave("rw_rede", confirm=False)
        pause 0.3
        $ rede["registro"] = False
        run FileLoad("rw_rede", confirm=False)
        pause until screen "rede_tela"
        # A tela de antes de carregar ainda conta como aberta: espere o estado voltar.
        pause until eval rede["registro"] timeout 15
        assert eval rede["registro"] and rede["sala"] == 3 and RedeMundo.pausa
        # O mundo é outro, montado a partir do estado carregado.
        assert eval RedeMundo.pega().estado is rede
        $ rede_acende("alerta")
        assert eval rede["alerta"]

    testcase rollback_volta_a_camada:
        run Function(renpy.call, "rw_teste_rede", "passo", 2)
        pause until screen "rede_tela"
        click id "rede_ligar_troca"
        pause until eval rede["troca"]
        pause 0.8
        click id "rede_cartao_ok"
        pause until eval rede_faixa() is None
        click id "rede_ligar_papeis"
        pause until eval rede["papeis"]
        run Rollback()
        pause until screen "rede_tela"
        assert eval rede["troca"] and not rede["papeis"]

    testcase save_antigo_sem_o_estado_novo:
        # Save anterior ao minijogo: as variáveis nascem com o valor padrão.
        assert eval rede is None and rede_convite is None and not rede_concluida
        $ im_semana_atual = 7
        assert eval not rede_aberta()
        $ im_semana_atual = 8
        assert eval rede_aberta()

    testcase convite_so_ouvir:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        $ set_time(19, 0)
        # A outra vaga e a ligação de Vinícius têm testes próprios.
        $ momento_marcar("outra_vaga")
        $ ligacoes["vinicius_s7"] = "atendida"
        run Function(renpy.call, "im_ponto_parada", 7)
        if eval rota == "startup":
            # No domingo, a mensagem de Davi sobre o joguinho chega antes de Rafa.
            advance until screen "choice"
            click "Quanto você fez?"
            pause until not screen "choice"
        advance until screen "choice"
        assert eval (game_hour, game_minute) == (21, 20) and renpy.showing("npc_roommate preocupado")
        click "Só me conta como foi"
        advance until screen "agenda_virada"
        assert eval rede_convite == "contado" and rede_registro_id() in registros
        assert eval not rede_concluida and not conquistas_extra_obtidas()
        # O registro é extra: não entra nos oito da rota.
        assert eval registros_contagem()[1] == 8 and rede_registro_id() not in [r["id"] for r in route_records()]

    testcase convite_jogar_da_conquista:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        $ jogos_conversas.add("davi")  # a mensagem dele já está em convite_so_ouvir
        $ set_time(19, 0)
        # A outra vaga e a ligação de Vinícius têm testes próprios.
        $ momento_marcar("outra_vaga")
        $ ligacoes["vinicius_s7"] = "atendida"
        run Function(renpy.call, "im_ponto_parada", 7)
        advance until screen "choice"
        click "Vou agora"
        advance until screen "rede_escolha"
        click id "rede_modo_passo"
        pause until screen "rede_tela"
        $ rw_rede_passo_ate(lambda s: s["fase"] == "fim")
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause until eval rede_concluida
        assert eval rede_registro_id() in registros and "rede_concluida" in [c["id"] for c in conquistas_extra_obtidas()]
        assert eval [c["icone"] for t, l in conquistas_biblioteca() for c in l if c["id"] == "conq_rede_concluida"] == ["images/evolucao/rede/conquista.png"]
        click id "rede_terminar"
        advance until screen "agenda_virada"
        assert eval rede is None and rede_convite == "aceito"

    testcase mais_tarde_abre_o_laboratorio:
        $ jogos_conversas.add("davi")  # a mensagem dele já está em convite_so_ouvir
        $ set_time(19, 0)
        assert eval cenarios_poi_estado({"id": "laboratorio", "estado": "aberto", "acoes": ["laboratorio_rever"]})["estado"] == "fechado"
        # A outra vaga e a ligação de Vinícius têm testes próprios.
        $ momento_marcar("outra_vaga")
        $ ligacoes["vinicius_s7"] = "atendida"
        run Function(renpy.call, "im_ponto_parada", 7)
        advance until screen "choice"
        click "Mais tarde"
        advance until screen "agenda_virada"
        assert eval rede_convite == "depois" and rede_registro_id() not in registros
        $ set_time(19, 0)
        assert eval "laboratorio_rede" in cenarios_poi_estado({"id": "laboratorio", "estado": "aberto", "acoes": ["laboratorio_rever"]})["acoes"]
        assert eval cenarios_poi_estado({"id": "laboratorio", "estado": "aberto", "acoes": []})["estado"] == "aberto"
        assert eval cenarios_motivo("laboratorio_rever", 1140, 1155) is not None and cenarios_motivo("laboratorio_rede", 1140, 1170) is None
        run Function(renpy.call, "cenario_laboratorio_rede")
        advance until screen "rede_escolha"
        click id "rede_nao"
        pause until not screen "rede_escolha"

    # Recusar não custa; parar cobra uma vez e deixa retomar; terminar registra.
    testcase save_antigo_na_arena_acerta_o_relogio:
        # O save antigo pagava ao entrar e só andava com o relógio ao terminar.
        python hide:
            store.rede_convite, store.im_semana_atual, store.im_bloco_atual = "depois", 7, "principal"
            store.im_blocos, store.im_feitas, store.im_local, store.im_minutos = {}, {}, "laboratorio", 40
            set_time(15, 0)
            im_registro_bloco(7)
            op = rw_rede_op()
            im_pagar_acao(op)
            assert rw_rede_reg() == (10, (15, 0), 0)
            assert not rede_acertar_conta(op, "meio") and rw_rede_reg() == (10, (15, 30), 0)
            assert not rede_acertar_conta(rw_rede_op(), "meio") and rw_rede_reg() == (10, (15, 30), 0)

    testcase laboratorio_cobra_so_quem_joga:
        python hide:
            store.rede, store.rede_convite, store.im_semana_atual, store.im_bloco_atual = None, "depois", 7, "principal"
            store.im_blocos, store.im_feitas, store.im_local, store.im_minutos = {}, {}, "laboratorio", 40
            set_time(15, 0)
            im_registro_bloco(7)
        run Call("rw_teste_rede_mapa")
        advance until screen "rede_escolha"
        click id "rede_nao"
        advance until "De volta ao mapa."
        assert eval rw_rede_reg() == (40, (15, 0), 0) and rw_rede_op()["ok"]
        run Call("rw_teste_rede_mapa")
        advance until screen "rede_escolha"
        click id "rede_modo_passo"
        pause until screen "rede_tela"
        $ rw_rede_passo_ate(lambda s: s["sala"] == 2)
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.3
        click id "rede_menu"
        click id "rede_sair"
        advance until "De volta ao mapa."
        assert eval rede["sala"] == 2 and rw_rede_reg() == (10, (15, 30), 0)
        # Sobraram 10 minutos, menos que os 30 do jogo, e a volta continua aberta.
        assert eval rw_rede_op()["ok"] and rw_rede_op()["min_acao"] == 0
        run Call("rw_teste_rede_mapa")
        advance until screen "rede_escolha"
        click id "rede_continuar"
        pause until screen "rede_tela"
        $ rw_rede_passo_ate(lambda s: s["fase"] == "fim")
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.3
        click id "rede_terminar"
        advance until "De volta ao mapa."
        assert eval rede is None and rw_rede_reg() == (10, (15, 30), 1) and rw_rede_op()["feita"]
