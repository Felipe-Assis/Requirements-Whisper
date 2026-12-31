# Três jogos curtos dentro das cenas: "Shiu!" (scene_15), "A lâmpada que apagou" (st_14) e "Sombra na tela"
# (favor do cineclube). Aqui ficam o estado e as regras; as telas estão em scripts/mechanics/jogo_*.rpy.
#
# Cada jogada é um Return da tela: o label aplica com jl_*_jogada e chama a tela de novo. Assim o rollback volta
# uma jogada por vez e o save guarda o jogo no meio.

default jl_shiu = None
default jl_lampada = None
default jl_sombra = None
# Como cada jogo terminou nesta partida: {"shiu": "limpo" ou "segunda", "lampada": {...}, "sombra": "projetor" ou "luminaria"}.
default jl_feitos = {}
default jl_conq_shiu = False
default jl_conq_lampada = False
default jl_conq_sombra = False

init python:
    import json as _jl_json

    JL = _jl_json.loads(renpy.file("data/jogos_ludicos.json").read().decode("utf-8"))
    JL_PASTA = "images/evolucao/jogos/"

    def jl_movimento():
        return bool(persistent.vida_movimento) and _preferences.transitions != 0

    def jl_txt(texto, **valores):
        """Texto traduzido, com os nomes do elenco e os valores da jogada no lugar das chaves."""
        return __(texto).format(
            cesar=__(NOME_DEVELOPER_TEST), lucas=__(NOME_DEVELOPER_AI), daiana=__(NOME_DEVELOPER_QUALITY),
            mateus=__(NOME_DEVELOPER_SECURITY), joseph=__(NOME_DEVELOPER_CODING), davi=__(NOME_ST_MOBILE),
            otavio=__(NOME_ST_TECHLEAD), taina=__(NOME_ST_MENTORA), **valores)

    def jl_lista(nomes):
        nomes = list(nomes)
        return nomes[0] if len(nomes) == 1 else __("{varios} e {ultimo}").format(varios=", ".join(nomes[:-1]), ultimo=nomes[-1])

    def jl_foto_do_estado(e):
        return {k: (dict(v) if isinstance(v, dict) else v) for k, v in e.items() if k != "pilha"}

    def jl_guarda(e):
        """Lembra o estado de antes da jogada, para o botão Desfazer."""
        e["pilha"] = (e["pilha"] + [jl_foto_do_estado(e)])[-60:]

    def jl_desfaz(e):
        if not e["pilha"]:
            return False
        antes = e["pilha"][-1]
        resto = e["pilha"][:-1]
        e.update(jl_foto_do_estado(antes))
        e["pilha"] = resto
        rw_audio_ui("ui_back")
        return True

    def jl_boca(fala):
        """Quem fala na faixa do jogo mexe a boca, como na caixa de diálogo (rostos_vivos.rpy)."""
        quem, texto = fala
        if quem:
            RostoVivo.falante = JL["retratos"][quem]["quem"]
            RostoVivo.fala = (renpy.display.core.get_time(), min(RostoVivo.FALAR, max(0.6, len(texto) * 0.06)))

    def jl_concluir(jogo, resultado):
        store.jl_feitos[jogo] = resultado
        setattr(store, "jl_conq_" + jogo, True)

    # ---------------------------------------------------------------- Shiu!
    SHIU = JL["shiu"]
    SHIU_ORDEM = ("cesar", "lucas", "daiana", "balao", "bolo", "som")
    SHIU_ALTOS = ("cesar", "lucas", "daiana", "balao")
    SHIU_GENTE = ("cesar", "lucas", "daiana")

    def shiu_nome(k):
        return {"balao": __("Balões"), "bolo": __("Bolo"), "som": __("Caixa de som")}.get(k) or jl_txt("{%s}" % k)

    def shiu_centro(celula):
        return ((celula[0] + 0.5) * SHIU["planta"][0] / SHIU["grade"][0], (celula[1] + 0.5) * SHIU["planta"][1] / SHIU["grade"][1])

    def shiu_movel(celula):
        """Um quarto da casa tomado por móvel já não aceita peça: ela pareceria em cima dele."""
        lado = SHIU["planta"][0] / SHIU["grade"][0]
        x, y = celula[0] * lado, celula[1] * lado
        return any(max(0, min(r[2], x + lado) - max(r[0], x)) * max(0, min(r[3], y + lado) - max(r[1], y)) > lado * lado / 4
            for r in (m["r"] for m in SHIU["moveis"]))

    def shiu_na_sala(celula):
        return 0 <= celula[0] < SHIU["grade"][0] and 0 <= celula[1] < SHIU["grade"][1]

    def shiu_quem_esta(e, celula):
        return next((k for k, p in e["pos"].items() if tuple(p) == tuple(celula)), None)

    def _shiu_bate(o, d, r):
        """A linha de o até d passa pelo retângulo?"""
        a, b = 0.0, 1.0
        for i in (0, 1):
            passo, menor, maior = d[i] - o[i], r[i], r[i + 2]
            if abs(passo) < 1e-9:
                if not menor <= o[i] <= maior:
                    return False
                continue
            t1, t2 = sorted(((menor - o[i]) / passo, (maior - o[i]) / passo))
            a, b = max(a, t1), min(b, t2)
            if a > b:
                return False
        return True

    def shiu_aparece(olho, k, celula):
        """Quem está na célula aparece da porta ou do bebedouro? Mesa e carrinho só tapam o que é baixo."""
        o, (x, y) = SHIU["olhos"][olho], shiu_centro(celula)
        dx, dy = x - o[0], y - o[1]
        n = (dx * dx + dy * dy) ** 0.5 or 1.0
        tapam = [m["r"] for m in SHIU["moveis"] if m["alto"] or k not in SHIU_ALTOS]
        # O meio e as duas beiradas da peça: basta uma ponta à mostra.
        for f in (0, 29, -29):
            if not any(_shiu_bate(o, (x - dy / n * f, y + dx / n * f), r) for r in tapam):
                return True
        return False

    def shiu_rindo(e):
        a, b = e["pos"].get("cesar"), e["pos"].get("lucas")
        return bool(a and b) and max(abs(a[0] - b[0]), abs(a[1] - b[1])) <= 1

    def shiu_todos(e):
        return len(e["pos"]) == len(SHIU_ORDEM)

    def shiu_limpo(e, olho):
        return e["viu"][olho] is not None and not e["viu"][olho]

    def shiu_pronto(e):
        return shiu_todos(e) and shiu_limpo(e, "porta") and shiu_limpo(e, "agua") and not shiu_rindo(e)

    def shiu_visiveis(e):
        return [k for k in SHIU_ORDEM if k in e["pos"] and any(shiu_aparece(o, k, e["pos"][k]) for o in ("porta", "agua"))]

    def shiu_lugar_bom(e, k):
        """Uma célula livre em que k some dos dois lugares, ou None. O plano da equipe vem primeiro."""
        colunas, linhas = SHIU["grade"]
        celulas = [tuple(SHIU["solucao"][k])] + [(c, l) for c in reversed(range(colunas)) for l in range(linhas)]
        for celula in celulas:
            if shiu_movel(celula) or shiu_quem_esta(e, celula) not in (None, k):
                continue
            if any(shiu_aparece(o, k, celula) for o in ("porta", "agua")):
                continue
            antes = e["pos"].get(k)
            e["pos"][k] = celula
            ri = shiu_rindo(e)
            if antes is None:
                del e["pos"][k]
            else:
                e["pos"][k] = antes
            if not ri:
                return celula
        return None

    SHIU_FALAS = {
        "cesar": ("cesar", _("Aqui? E se o meu joelho estalar bem na hora que ele entrar?")),
        "lucas": ("lucas", _("Se o {cesar} me olhar, eu rio. Já estou rindo e ele nem olhou.")),
        "daiana": ("daiana", _("Eu me escondo aqui, mas se eu vir alguma coisa errada vou ter que me segurar pra não anotar. É o costume da Qualidade.")),
        "balao": ("daiana_pensa", _("O balão vai subir. Se a gente botar atrás da mesa, vai ficar aparecendo lá em cima.")),
        "bolo": ("daiana_ri", _("Bolo no carrinho, bem baixinho. Ninguém respira perto da vela.")),
        "som": ("lucas", _("A caixa está ligada. Só não pode tocar antes da hora.")),
    }

    def shiu_novo():
        return {"pos": {}, "viu": {"porta": None, "agua": None}, "vendo": None, "ultima": None, "sugere": None, "chamou": False,
                "pilha": [], "fala": ("daiana", jl_txt(_("Esconda nós três, o bolo, os balões e a caixa de som. Depois a gente olha com os olhos do {mateus}.")))}

    def shiu_jogada(e, jogada):
        """Aplica uma jogada da tela. Devolve True quando a luz apaga."""
        tipo = jogada[0]
        diz = lambda _quem, texto, **v: e.update(fala=(_quem, jl_txt(texto, **v)))
        if tipo == "poe":
            k, celula = jogada[1], tuple(jogada[2:4])
            dono = shiu_quem_esta(e, celula) if shiu_na_sala(celula) else None
            if not shiu_na_sala(celula) or shiu_movel(celula) or dono not in (None, k):
                rw_audio_ui("ui_back")
                diz("daiana_pensa", _("Já tem alguém aí.") if dono else _("Em cima do móvel não dá. No chão, atrás dele."))
                return False
            if e["pos"].get(k) == celula:
                return False
            novo, ria = k not in e["pos"], shiu_rindo(e)
            conferido = any(v is not None for v in e["viu"].values())
            jl_guarda(e)
            e["pos"][k] = celula
            e["viu"] = {"porta": None, "agua": None}
            e.update(vendo=None, ultima=k, sugere=None)
            rw_audio_sfx("walk_wood" if k in SHIU_GENTE else "object_place")
            if shiu_rindo(e) and not ria:
                rw_audio_sfx("group_laugh_soft")
                diz("cesar", _("Para de me olhar, {lucas}! Para, que eu já tô rindo!"))
            elif conferido:
                diz("daiana", _("Mudou alguém de lugar? Então o que a gente conferiu já não vale. Olha de novo."))
            elif novo:
                diz(*SHIU_FALAS[k])
            return False
        if tipo == "tira":
            if jogada[1] in e["pos"]:
                jl_guarda(e)
                del e["pos"][jogada[1]]
                e["viu"] = {"porta": None, "agua": None}
                e.update(vendo=None, ultima=None, sugere=None)
                rw_audio_ui("ui_back")
            return False
        if tipo == "olha":
            olho = jogada[1]
            vistos = tuple(k for k in SHIU_ORDEM if k in e["pos"] and shiu_aparece(olho, k, e["pos"][k]))
            jl_guarda(e)
            e["viu"] = dict(e["viu"], **{olho: vistos})
            e.update(vendo=olho, ultima=None, sugere=None)
            rw_audio_sfx("door_enter")
            if not vistos:
                outro = "agua" if olho == "porta" else "porta"
                texto = _("Da porta não vejo nada.") if olho == "porta" else _("Do bebedouro também sumiu tudo.")
                if not shiu_todos(e):
                    resto = _("Mas ainda falta gente para esconder.")
                elif shiu_limpo(e, outro):
                    resto = _("Só separa o {cesar} do {lucas}.") if shiu_rindo(e) else _("Pode apagar a luz.")
                else:
                    resto = _("Mas ele sempre para no bebedouro antes de sentar.") if outro == "agua" else _("Falta olhar da porta.")
                e["fala"] = ("daiana_ri", jl_txt(texto) + " " + jl_txt(resto))
            elif vistos == ("balao",):
                diz("daiana_pensa", _("Só o balão. A mesa tapa o bolo, mas o balão passa por cima dela."))
            else:
                diz("daiana_pensa", (_("Da porta ainda aparece: {quem}. De onde a gente está, parecia escondido.") if olho == "porta"
                    else _("Do bebedouro ainda aparece: {quem}. De onde a gente está, parecia escondido.")),
                    quem=jl_lista(shiu_nome(k) for k in vistos))
            return False
        if tipo == "desfaz":
            if jl_desfaz(e):
                diz("daiana", _("Voltamos um passo."))
            return False
        if tipo == "dica":
            shiu_dica(e, diz)
            return False
        if tipo == "equipe":
            jl_guarda(e)
            e["pos"] = {k: tuple(p) for k, p in SHIU["solucao"].items()}
            e["viu"] = {"porta": None, "agua": None}
            e.update(vendo=None, ultima=None, sugere=None)
            rw_audio_sfx("walk_wood")
            diz("daiana_ri", _("Deixa com a gente. Você só confere: olha da porta e do bebedouro."))
            return False
        if tipo == "chama" and shiu_todos(e):
            e.update(chamou=True, vendo=None)
            return True
        return False

    def shiu_dica(e, diz):
        falta = [k for k in SHIU_ORDEM if k not in e["pos"]]
        vistos = [k for o in ("porta", "agua") for k in (e["viu"][o] or ())]
        alvo = vistos[0] if vistos else falta[0] if falta else None
        if shiu_rindo(e) and not vistos:
            alvo = "lucas"
        if alvo:
            e["sugere"] = (alvo, shiu_lugar_bom(e, alvo))
            nome = shiu_nome(alvo)
            if shiu_rindo(e) and not vistos:
                diz("daiana_pensa", _("Lado a lado, {cesar} e {lucas} riem. Marquei um lugar para o {lucas}."))
            elif alvo in SHIU_ALTOS:
                diz("daiana_pensa", _("{nome}: alto demais para mesa. Precisa de divisória, armário ou coluna. Marquei um lugar que serve."), nome=nome)
            else:
                diz("daiana_pensa", _("{nome}: baixinho, some atrás de uma mesa. Marquei um lugar que serve."), nome=nome)
        elif shiu_pronto(e):
            diz("daiana_ri", _("Está tudo escondido. Pode apagar a luz."))
        else:
            diz("daiana", _("Todo mundo no lugar. Agora olha da porta e do bebedouro, que é onde o {mateus} para."))

    def shiu_criterios(e):
        def visto(olho):
            v = e["viu"][olho]
            if v is None:
                return __("falta olhar") if e["pos"] else ""
            return __("aparece: {quem}").format(quem=jl_lista(shiu_nome(k) for k in v)) if v else ""
        juntos = "cesar" in e["pos"] and "lucas" in e["pos"]
        return [
            (__("Os seis na sala"), shiu_todos(e), __("{n} de 6").format(n=len(e["pos"]))),
            (__("Da porta, nada aparece"), shiu_todos(e) and shiu_limpo(e, "porta"), visto("porta")),
            (__("Do bebedouro, nada aparece"), shiu_todos(e) and shiu_limpo(e, "agua"), visto("agua")),
            (jl_txt(_("{cesar} longe de {lucas}")), juntos and not shiu_rindo(e),
                __("estão rindo") if shiu_rindo(e) else "" if juntos else __("juntos, eles riem")),
        ]

    # ------------------------------------------------ A lâmpada que apagou
    LAMP_RODADAS = (8, 16)

    def lamp_testes(n):
        return __("1 teste") if n == 1 else __("{n} testes").format(n=n)

    def lamp_novo(rodada=0, feitos=(), numeros=()):
        n = LAMP_RODADAS[rodada]
        # Nem nas pontas: a primeira tentativa não resolve por sorte.
        queimada = renpy.random.randint(3, 7) if rodada == 0 else renpy.random.randint(4, 14)
        fala = (("taina", jl_txt(_("Uma lâmpada queimou e o cordão inteiro apagou. A garra acende só o pedaço até onde você prender.")))
            if rodada == 0 else
            ("davi", jl_txt(_("Agora são dois cordões de dezesseis: o seu é o de cima, o meu é o de baixo. A cada teste seu, eu testo uma."))))
        return {"rodada": rodada, "n": n, "q": queimada, "lo": 0, "hi": n, "presa": None, "acesas": 0, "testes": 0, "davi": 0,
                "passou": False, "feitos": tuple(feitos), "numeros": tuple(numeros), "sugere": None, "pilha": [], "fala": fala}

    def lamp_achou(e):
        return e["hi"] - e["lo"] == 1

    def lamp_jogada(e, jogada):
        """Aplica uma jogada. Devolve True quando o cordão grande acende e o jogador segue."""
        tipo = jogada[0]
        diz = lambda _quem, texto, **v: e.update(fala=(_quem, jl_txt(texto, **v)))
        if tipo == "segue" and e["passou"]:
            if e["rodada"] == 1:
                return True
            e.update(lamp_novo(1, e["feitos"], e["numeros"]))
            rw_audio_ui("ui_tab")
            return False
        if e["passou"]:
            return False
        if tipo == "garra" and 1 <= jogada[1] < e["n"]:
            i = jogada[1]
            jl_guarda(e)
            antes = e["hi"] - e["lo"]
            sabia = i <= e["lo"] or i >= e["hi"]
            e.update(presa=i, testes=e["testes"] + 1, sugere=None)
            if e["rodada"]:
                e["davi"] = min(12, e["davi"] + 1)
            if i < e["q"]:
                e.update(acesas=i, lo=max(e["lo"], i))
                rw_audio_sfx("cabo_garra")
                texto = __("Acendeu até a {i}. Dali para trás está tudo bom.").format(i=i)
            else:
                e.update(acesas=0, hi=min(e["hi"], i))
                rw_audio_ui("epilogo_interruptor")
                texto = __("Nada. A queimada está entre a {a} e a {b}.").format(a=e["lo"] + 1, b=e["hi"])
            agora = e["hi"] - e["lo"]
            if agora == 1:
                e["fala"] = ("otavio", __("Só pode ser a {n}. Leva a lâmpada nova até ela.").format(n=e["hi"]))
            elif sabia:
                e["fala"] = ("davi_pensa", texto + " " + __("Mas isso a gente já sabia."))
            elif antes > 3 and agora <= (antes + 1) // 2:
                e["fala"] = ("otavio", texto + " " + __("Eram {antes} suspeitas, agora são {agora}. Um teste só.").format(antes=antes, agora=agora))
            else:
                e["fala"] = ("taina", texto + " " + __("Sobraram {agora} suspeitas.").format(agora=agora)
                    + (" " + __("Saiu só uma da lista.") if antes - agora == 1 and agora > 3 else ""))
            return False
        if tipo == "troca" and 1 <= jogada[1] <= e["n"]:
            i = jogada[1]
            jl_guarda(e)
            if i == e["q"]:
                e.update(passou=True, presa=None, acesas=e["n"], feitos=e["feitos"] + (e["testes"],), numeros=e["numeros"] + (i,), sugere=None)
                rw_audio_feedback("conclusao")
                if e["rodada"] == 0:
                    diz("davi", _("Acendeu, com {testes}! Agora o grande, que tem dezesseis. Aposto que eu acho no meu testando uma por uma."), testes=lamp_testes(e["testes"]))
                elif e["testes"] > 6:
                    diz("davi_pensa", _("Quase junto comigo! Mais um pouco e eu ganhava."))
                else:
                    diz("davi_pensa", _("Pô. Eu ainda estou na {n}. Fiz do seu jeito no meu e achei na hora."), n=e["davi"] + 1)
                return False
            e["testes"] += 1
            if e["rodada"]:
                e["davi"] = min(12, e["davi"] + 1)
            e.update(acesas=0, presa=None, sugere=None)
            if not lamp_achou(e):
                if i == e["lo"] + 1:
                    e["lo"] = i
                elif i == e["hi"]:
                    e["hi"] = i - 1
            rw_audio_ui("ui_back")
            diz("davi_pensa", _("Essa estava boa. Troquei uma lâmpada boa por outra boa. Uso muito essa técnica."))
            return False
        if tipo == "desfaz":
            if jl_desfaz(e):
                diz("taina", _("Voltamos um teste."))
            return False
        if tipo == "dica":
            if lamp_achou(e):
                e["sugere"] = ("nova", e["hi"])
                diz("otavio", _("É essa. Só falta trocar: leva a lâmpada nova até a {n}."), n=e["hi"])
            else:
                meio = (e["lo"] + e["hi"]) // 2
                e["sugere"] = ("garra", meio)
                diz("otavio", _("Suspeitas: da {a} à {b}. Prende no meio delas, depois da {m}. Acendendo ou não, metade sai da lista."), a=e["lo"] + 1, b=e["hi"], m=meio)
            return False
        if tipo == "equipe":
            # O time termina por você: a conta de testes não entra no resultado.
            jl_guarda(e)
            e.update(lo=e["q"] - 1, hi=e["q"], passou=True, presa=None, acesas=e["n"], feitos=e["feitos"] + (None,), numeros=e["numeros"] + (e["q"],), sugere=None)
            rw_audio_feedback("conclusao")
            diz("otavio", _("Era a {n}. Fui cortando as suspeitas pela metade até sobrar ela."), n=e["q"])
        return False

    def lamp_criterios(e):
        linhas = []
        for r, titulo in enumerate((_("O cordão de 8 acende"), _("O cordão de 16 acende"))):
            feito = len(e["feitos"]) > r
            if feito:
                detalhe = lamp_testes(e["feitos"][r]) if e["feitos"][r] is not None else __("com a equipe")
            elif r == e["rodada"]:
                n = e["hi"] - e["lo"]
                detalhe = __("1 suspeita") if n == 1 else __("{n} suspeitas").format(n=n)
            else:
                detalhe = ""
            linhas.append((__(titulo), feito, detalhe))
        return linhas

    # ------------------------------------------------------ Sombra na tela
    SOMBRA = JL["sombra"]
    SOMBRA_ORDEM = ("caixa", "rolo_a", "rolo_b", "guarda", "chapeu", "paleto")
    SOMBRA_NOMES = {"caixa": _("Caixa"), "rolo": _("Rolo de filme"), "guarda": _("Guarda-chuva"), "chapeu": _("Chapéu"), "paleto": _("Paletó")}
    # (lado 0, lado 1) de quem tem dois lados.
    SOMBRA_LADOS = {"caixa": (_("com janelas"), _("sem janelas")), "rolo": (_("de frente"), _("de lado")), "guarda": (_("fechado"), _("aberto"))}
    SOMBRA_DISTANCIAS = ((3, _("Perto da luz"), _("sombra grande")), (2, _("No meio"), _("sombra média")), (1, _("Perto da tela"), _("sombra pequena")))
    SOMBRA_TITULOS = (_("O ônibus"), _("A banca de frutas"), _("Alguém na parada"))
    SOMBRA_ABRE = (
        ("celina", _("Recortei janelas numa caixa e já parece um ônibus, só que pequeno. Leva a caixa para perto da luz e vê o que acontece.")),
        ("celina", _("Agora a banca: toldo, balcão e uma melancia. Do lado direito do balcão servem duas coisas, e você escolhe qual.")),
        ("ademar", _("Dá para fazer uma sombra minha? Eu esperava o ônibus ali, em pé, vestido para frio e chuva.")),
    )
    SOMBRA_FIM = (
        ("ademar_ri", _("Esse passa na minha rua. E passa mais no horário que o de verdade.")),
        None,
        ("ademar_ri", _("Olha só. No fim, eu entrei no filme.")),
    )
    # A banca tem uma parte com duas soluções. Cada uma tem a sua fala ao encaixar e a sua fala quando a imagem fica pronta.
    SOMBRA_ESCOLHA = {
        "rolo": (("celina", _("Então são duas melancias. O balcão ficou cheio, e dá para ver de longe o que a banca vende.")),
                 ("ademar_ri", _("O dono da banca cortava uma dessas e dava um pedaço para quem estava no ponto. Eu já perdi ônibus por causa disso."))),
        "chapeu": (("ademar", _("O dono da banca deixava o chapéu no balcão quando ia tomar café. A gente via o chapéu e esperava ele voltar.")),
                   ("celina", _("Com o chapéu dá para entender que tem alguém trabalhando ali. Eu não tinha pensado nisso, gostei."))),
    }
    # Quando a forma não serve naquele pedaço da imagem.
    SOMBRA_TROCADAS = (
        {"caixa": ("celina", _("Roda quadrada. A viagem ia sacudir.")), "rolo": ("celina", _("Redondo demais para ser o ônibus. Ele serve melhor embaixo.")),
         "guarda": ("celina", _("Com guarda-chuva o ônibus saía voando.")), "chapeu": ("ademar", _("Chapéu no ônibus. Elegante, mas não anda.")),
         "paleto": ("ademar", _("Paletó não roda. Já tentei, depois de um casamento."))},
        {"caixa": ("celina", _("A caixa aí, não. A banca precisa dela como balcão.")), "rolo": ("celina", _("Aí não cabe melancia. Tenta em cima do balcão.")),
         "guarda": ("celina", _("O guarda-chuva cobre a banca, não segura fruta.")), "chapeu": ("ademar", _("Aí o chapéu não cabe. Põe no balcão, do lado direito.")),
         "paleto": ("ademar", _("Paletó pendurado é outra loja, na mesma rua."))},
        {"caixa": ("ademar", _("Eu era magro, mas quadrado nunca fui.")), "rolo": ("ademar", _("Roda eu não tinha. Cabeça, sim.")),
         "guarda": ("ademar", _("O guarda-chuva ficava do meu lado, na mão.")), "chapeu": ("ademar", _("Esse chapéu eu usava mais em cima.")),
         "paleto": ("ademar", _("O paletó fica no corpo. Aí ele me engole."))},
    )

    def sombra_tipo(objeto):
        return objeto.split("_")[0]

    def sombra_nome(objeto):
        return __(SOMBRA_NOMES[sombra_tipo(objeto)])

    def sombra_alvos(e):
        return SOMBRA["fases"][e["fase"]]["alvos"]

    def sombra_solucao(alvo, objeto=None):
        """(tipo, lado, nível) que cobre a parte com esse objeto; sem objeto que sirva, a primeira solução."""
        solucoes = [alvo[:3]] + alvo[5:]
        return next((s for s in solucoes if objeto and s[0] == sombra_tipo(objeto)), solucoes[0])

    def sombra_escolhida(e):
        """O objeto que ficou na parte de duas soluções desta imagem, ou None."""
        return next((sombra_tipo(e["vagas"][i][0]) for i, alvo in enumerate(sombra_alvos(e)) if len(alvo) > 5 and sombra_estado(e, i) == "certa"), None)

    def sombra_vaga_de(e, objeto):
        return next((i for i, v in e["vagas"].items() if v[0] == objeto), None)

    def sombra_estado(e, i):
        """O que falta na parte i: None (vazia), "forma", "lado", "crescer", "encolher" ou "certa"."""
        if i not in e["vagas"]:
            return None
        objeto, lado, nivel = e["vagas"][i]
        alvo = sombra_solucao(sombra_alvos(e)[i], objeto)
        if sombra_tipo(objeto) != alvo[0]:
            return "forma"
        if lado != alvo[1]:
            return "lado"
        return "crescer" if nivel < alvo[2] else "encolher" if nivel > alvo[2] else "certa"

    def sombra_certas(e):
        return sum(1 for i in range(len(sombra_alvos(e))) if sombra_estado(e, i) == "certa")

    def sombra_fase(fase, feitas=()):
        quem, texto = SOMBRA_ABRE[fase]
        # A primeira imagem abre com a caixa já no lugar: falta só a distância, a regra do jogo.
        vagas = {0: ("caixa", 0, 1)} if fase == 0 else {}
        return {"fase": fase, "vagas": vagas, "sel": 0 if vagas else None, "ultima": None, "feito": False, "feitas": tuple(feitas),
                "pilha": [], "fala": (quem, jl_txt(texto))}

    def sombra_novo():
        return sombra_fase(0)

    def sombra_jogada(e, jogada):
        """Aplica uma jogada. Devolve True quando a terceira imagem termina e o jogador segue."""
        tipo = jogada[0]
        diz = lambda _quem, texto, **v: e.update(fala=(_quem, jl_txt(texto, **v)))
        if tipo == "segue" and e["feito"]:
            if e["fase"] == len(SOMBRA["fases"]) - 1:
                return True
            e.update(sombra_fase(e["fase"] + 1, e["feitas"]))
            rw_audio_ui("ui_tab")
            return False
        if e["feito"]:
            return False
        if tipo == "sel":
            if jogada[1] in e["vagas"]:
                e["sel"] = jogada[1]
                rw_audio_ui("ui_tab")
            return False
        if tipo == "poe":
            objeto, i = jogada[1], jogada[2]
            de = sombra_vaga_de(e, objeto)
            if de == i:
                e["sel"] = i
                return False
            jl_guarda(e)
            peca = e["vagas"].pop(de) if de is not None else (objeto, 0, 2)
            e["vagas"][i] = peca
            e.update(sel=i, ultima=i)
            rw_audio_sfx("object_place")
            sombra_confere(e, i, diz)
            return False
        if tipo == "tira":
            if jogada[1] in e["vagas"]:
                jl_guarda(e)
                del e["vagas"][jogada[1]]
                e.update(sel=None, ultima=None)
                rw_audio_ui("ui_back")
            return False
        if tipo in ("nivel", "lado") and e["sel"] in e["vagas"]:
            i = e["sel"]
            objeto, lado, nivel = e["vagas"][i]
            nova = (objeto, lado, jogada[1]) if tipo == "nivel" else (objeto, 1 - lado, nivel)
            if nova == e["vagas"][i] or (tipo == "lado" and sombra_tipo(objeto) not in SOMBRA_LADOS):
                return False
            jl_guarda(e)
            e["vagas"][i] = nova
            e["ultima"] = i
            rw_audio_sfx("card_place")
            sombra_confere(e, i, diz)
            return False
        if tipo == "desfaz":
            if jl_desfaz(e):
                diz("celina", _("Voltamos um passo."))
            return False
        if tipo in ("dica", "equipe"):
            i = next((i for i in range(len(sombra_alvos(e))) if sombra_estado(e, i) != "certa"), None)
            if i is None:
                return False
            alvo = sombra_alvos(e)[i]
            duas = len(alvo) > 5
            alvo = sombra_solucao(alvo, e["vagas"][i][0] if i in e["vagas"] else None)
            if tipo == "dica" and duas and sombra_estado(e, i) in (None, "forma"):
                diz("celina_confere", _("Parte {i}: serve o rolo de filme e serve o chapéu. Escolhe o que você quer no balcão."), i=i + 1)
                return False
            if tipo == "dica":
                sombra_dica(e, i, alvo, diz)
                return False
            jl_guarda(e)
            certas = [j for j in e["vagas"] if sombra_estado(e, j) == "certa"]
            objeto = next(o for o in SOMBRA_ORDEM if sombra_tipo(o) == alvo[0] and sombra_vaga_de(e, o) not in certas)
            de = sombra_vaga_de(e, objeto)
            if de is not None:
                del e["vagas"][de]
            e["vagas"][i] = (objeto, alvo[1], alvo[2])
            e.update(sel=i, ultima=i)
            rw_audio_sfx("object_place")
            sombra_confere(e, i, diz)
        return False

    def sombra_confere(e, i, diz):
        alvos, estado = sombra_alvos(e), sombra_estado(e, i)
        objeto = e["vagas"][i][0]
        if sombra_certas(e) == len(alvos):
            e.update(feito=True, sel=None, feitas=e["feitas"] + (e["fase"],))
            diz(*(SOMBRA_FIM[e["fase"]] or SOMBRA_ESCOLHA[sombra_escolhida(e)][1]))
            rw_audio_feedback("conclusao")
        elif estado == "certa":
            rw_audio_sfx("paper_clip")
            falta = len(alvos) - sombra_certas(e)
            if len(alvos[i]) > 5:
                diz(*SOMBRA_ESCOLHA[sombra_tipo(objeto)][0])
            else:
                diz("celina", _("{nome}: encaixou. Falta uma parte.") if falta == 1 else _("{nome}: encaixou. Faltam {n} partes."), nome=sombra_nome(objeto), n=falta)
        elif estado == "forma":
            diz(*SOMBRA_TROCADAS[e["fase"]][sombra_tipo(objeto)])
        elif estado == "lado":
            if objeto == "guarda":
                diz("celina_confere", _("Aberto, ele parece um toldo.") if e["vagas"][i][1] else _("Fechado, ele parece uma bengala."))
            else:
                diz("celina_confere", _("É o objeto certo, mas desse lado a sombra é outra."))
        # Na primeira imagem ela ensina o trilho; depois só conta o que vê, e a dica explica quando pedirem.
        elif estado == "crescer":
            diz("celina_confere", _("{nome}: sombra pequena demais. Chega mais perto da luz.") if e["fase"] == 0 else _("{nome}: a sombra ficou pequena para esse contorno."), nome=sombra_nome(objeto))
        else:
            diz("celina_confere", _("{nome}: sombra grande demais. Leva para mais perto da tela.") if e["fase"] == 0 else _("{nome}: a sombra passou do contorno."), nome=sombra_nome(objeto))

    def sombra_dica(e, i, alvo, diz):
        nome, estado = __(SOMBRA_NOMES[alvo[0]]), sombra_estado(e, i)
        if estado in (None, "forma"):
            diz("celina_confere", _("Parte {i}: procura na mesa um objeto com esse contorno. Eu usaria: {nome}."), i=i + 1, nome=nome)
        else:
            e["sel"] = i
            if estado == "lado":
                diz("celina_confere", _("Parte {i}: usa o botão de virar, abrir ou fechar."), i=i + 1)
            else:
                onde = __(next(d[1] for d in SOMBRA_DISTANCIAS if d[0] == alvo[2])).lower()
                diz("celina_confere", _("Parte {i}: no trilho embaixo da tela, deixa o objeto {onde}."), i=i + 1, onde=onde)

    def sombra_criterios(e):
        return [(__(titulo), f in e["feitas"],
            __("{n} de {total} no lugar").format(n=sombra_certas(e), total=len(sombra_alvos(e))) if f == e["fase"] and not e["feito"] else "")
            for f, titulo in enumerate(SOMBRA_TITULOS)]

    # ------------------------------------------------------------ no epílogo
    def jl_legenda_festa():
        """A legenda da foto da festa no mural, conforme o fim do "Shiu!"."""
        return {"limpo": _("Ninguém viu nada"), "segunda": jl_txt(_("“Eu não vi nada, juro.” {mateus}"))}.get(store.jl_feitos.get("shiu"))

# Depois de ROUTES[rota]["conquistas_extra"] (data/intermissoes_*.rpy, init 3).
init 4 python hide:
    ROUTES["saude"]["conquistas_extra"].append(
        {"id": "jl_conq_shiu", "var": "jl_conq_shiu", "cena": True, "title": _("Shiu!"),
         "desc": _("Escondeu a equipe e o bolo para a festa surpresa de Mateus.")})
    ROUTES["startup"]["conquistas_extra"].append(
        {"id": "jl_conq_lampada", "var": "jl_conq_lampada", "cena": True, "title": _("Metade por vez"),
         "desc": _("Achou a lâmpada queimada e reacendeu o varal da festa.")})
    for rota in ROUTES.values():
        rota["conquistas_extra"].append(
            {"id": "jl_conq_sombra", "var": "jl_conq_sombra", "title": _("Depois dos créditos"),
             "desc": _("Fez um filme de sombras com Celina e Ademar no cineclube.")})
