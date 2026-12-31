# Três jogos curtos dentro das cenas: "O tapa certo" (co_07_cafe), "Só a lanterna" (semana 5 de Joice) e
# "Todo mundo de olho aberto" (última cena das três rotas). Aqui ficam o estado e as regras; as telas estão
# em scripts/mechanics/jogo_tapa.rpy, jogo_lanterna.rpy e jogo_foto.rpy.
#
# Cada jogada é um Return da tela: o label aplica com *_jogada e chama a tela de novo. Assim o rollback volta
# uma jogada por vez e o save guarda o jogo no meio.

default jc_tapa = None
default jc_lanterna = None
default jc_foto = None
# Como cada jogo terminou nesta partida: {"tapa": lista de passos do bilhete, "lanterna": rota, "foto": número da foto, de 0 a 23}.
default jc_feitos = {}
default jc_conq_tapa = False
default jc_conq_lanterna = False
default jc_conq_foto = False

init python:
    import json as _jc_json

    JC = _jc_json.loads(renpy.file("data/jogos_convivencia.json").read().decode("utf-8"))
    JC_PASTA = "images/evolucao/convivencia/"

    def jc_movimento():
        return bool(persistent.vida_movimento) and _preferences.transitions != 0

    def jc_nome(quem):
        """Nome de quem fala ou aparece na foto, pelo id do personagem."""
        return __(getattr(store, quem).name)

    def jc_guarda(e):
        """Lembra o estado de antes da jogada, para o botão Desfazer."""
        e["pilha"] = (e["pilha"] + [_jc_json.dumps({k: v for k, v in e.items() if k != "pilha"})])[-60:]

    def jc_desfaz(e):
        if not e["pilha"]:
            return False
        antes = _jc_json.loads(e["pilha"][-1])
        resto = e["pilha"][:-1]
        e.clear()
        e.update(jc_revertivel(antes))
        e["pilha"] = resto
        rw_audio_ui("ui_back")
        return True

    def jc_revertivel(v):
        """json devolve dict e list comuns, que o rollback não acompanha."""
        if hasattr(v, "items"):
            return {k: jc_revertivel(x) for k, x in v.items()}
        if hasattr(v, "append"):
            return [jc_revertivel(x) for x in v]
        return v

    def jc_boca(fala):
        """Quem fala na faixa do jogo mexe a boca, como na caixa de diálogo (rostos_vivos.rpy)."""
        quem, texto = fala
        if quem:
            RostoVivo.falante = JC["retratos"][quem]["quem"]
            RostoVivo.fala = (renpy.display.core.get_time(), min(RostoVivo.FALAR, max(0.6, len(texto) * 0.06)))

    def jc_concluir(jogo, resultado):
        store.jc_feitos[jogo] = resultado
        setattr(store, "jc_conq_" + jogo, True)

    # ---------------------------------------------------------- O tapa certo
    TAPA_ACOES = {"lado": _("Tapa do lado"), "tampa": _("Tapa na tampa"), "bico": _("Tapa no bico"), "espera": _("Esperar um pouco")}
    TAPA_REACOES = {
        "chiou": _("chiou"), "piscou": _("a luz piscou e apagou"), "fria": _("pingou água fria"), "nada": _("nada"),
        "verde": _("o ponteiro foi ao verde"), "parou": _("parou de chiar"), "vapor": _("soltou vapor"),
        "encaixou": _("a tampa encaixou"), "quente": _("pingou água quente"), "soltou": _("a tampa soltou"), "cafe": _("saiu café"),
    }
    # Estado da máquina -> ação -> (novo estado, reação). 4 é café na xícara.
    TAPA_MAQUINA = (
        {"lado": (1, "chiou"), "tampa": (0, "piscou"), "bico": (0, "fria"), "espera": (0, "nada")},
        {"espera": (2, "verde"), "lado": (0, "parou"), "tampa": (1, "vapor"), "bico": (1, "fria")},
        {"tampa": (3, "encaixou"), "lado": (0, "parou"), "bico": (2, "quente"), "espera": (2, "nada")},
        {"bico": (4, "cafe"), "lado": (0, "parou"), "tampa": (2, "soltou"), "espera": (3, "nada")},
    )
    TAPA_CERTO = ("lado", "espera", "tampa", "bico")
    TAPA_VE = (
        _("A máquina está parada, com a luz apagada."),
        _("A luz ficou vermelha. Ela chia, e o ponteiro começou a subir."),
        _("A luz e o ponteiro estão no verde. A tampa pula."),
        _("A tampa sossegou. O bico treme e não solta nada."),
        _("Saiu café."),
    )
    TAPA_DICAS = (
        _("Sempre tive que dar um tapa aqui do lado para ela ligar."),
        _("Chiou? Então tira a mão. Dá um tempo para ela."),
        _("Viu a tampa pulando? Agora é nela que você bate."),
        _("Agora é onde o café sai."),
    )
    TAPA_FALHAS = (
        _("Segui o papel e ela nem acendeu. Faltou anotar o que tem que fazer pra ligar a máquina."),
        _("Ela chiou, e o papel acaba antes de o ponteiro subir. Era para fazer mais alguma coisa?"),
        _("O ponteiro está no verde e a tampa pulando. O papel não diz o que eu faço com ela."),
        _("Está tudo quieto e o bico treme. O papel para aí."),
    )

    def tapa_novo():
        # fase: "bate" (descobrir), "bilhete" (riscar), "testa" (Kauã segue o papel) e "feito".
        return {"fase": "bate", "m": 0, "max": 0, "passos": [], "teste": None, "golpe": None, "pilha": [],
                "fala": ("jorge", __("Eu faço isso há catorze anos sem pensar. Hoje quem bate é você, e {kaua} anota.").format(kaua=__(NOME_CO_DEV)))}

    def tapa_valem(e):
        return [i for i, p in enumerate(e["passos"]) if not p["risco"]]

    def tapa_da(e, acao):
        """Um golpe (ou uma espera) na máquina. Devolve a reação."""
        antes = e["m"]
        e["m"], reacao = TAPA_MAQUINA[antes][acao]
        e["golpe"] = acao
        if e["m"] == 4:
            rw_audio_sfx("coffee_pour")
        elif reacao in ("chiou", "verde", "vapor"):
            rw_audio_sfx("chiado_vapor")
        elif acao == "espera":
            rw_audio_ui("ui_focus")
        else:
            rw_audio_sfx("tapa_lata")
        return reacao

    def tapa_risca_sobras(e):
        """Risca o que não ajudou: sobra o último caminho que levou ao café."""
        inicio = max(i for i, p in enumerate(e["passos"]) if p["reacao"] == "chiou")
        m = 0
        for i, p in enumerate(e["passos"]):
            novo = TAPA_MAQUINA[m][p["acao"]][0] if i >= inicio and m < 4 else m
            p["risco"] = novo <= m
            m = max(m, novo)

    def tapa_jogada(e, jogada):
        """Aplica uma jogada da tela. Devolve True quando o jogo acaba."""
        tipo = jogada[0]
        diz = lambda quem, texto, **v: e.update(fala=(quem, __(texto).format(**v)))
        if tipo != "passo":
            e["golpe"] = None
        if tipo == "bate" and e["fase"] == "bate":
            acao = jogada[1]
            jc_guarda(e)
            antes, recorde = e["m"], e["max"]
            reacao = tapa_da(e, acao)
            e["passos"].append({"acao": acao, "reacao": reacao, "risco": False})
            e["max"] = max(recorde, e["m"])
            if e["m"] == 4:
                e["fase"] = "bilhete"
                diz("jorge", _("Café! Com jeito, bastam três tapas e uma espera. Agora faz de conta que eu faltei e só sobrou o bilhete."))
            elif e["m"] > recorde and e["m"] == 1:
                diz("jorge", _("Acordou. Agora repara no ponteiro antes de sair batendo."))
            elif e["m"] > recorde and e["m"] == 2:
                diz("kaua", _("A tampa está dançando. Isso é bom?"))
            elif e["m"] > recorde:
                diz("jorge_pensa", _("Escuta. Sossegou. Falta só o último."))
            elif reacao == "parou":
                diz("kaua_pensa", _("Parou tudo. Eu ia escrever que esse passo ajuda."))
            elif reacao in ("fria", "quente"):
                diz("kaua_pensa", _("Isso é água. Tecnicamente, é o começo de um café."))
            elif reacao == "nada":
                diz("kaua_anota", _("Esperar também conta? Anotei."))
            else:
                diz("kaua_anota", _("Anotado: {passo}, {reacao}."), passo=__(TAPA_ACOES[acao]).lower(), reacao=__(TAPA_REACOES[reacao]))
        elif tipo == "risca" and e["fase"] == "bilhete":
            jc_guarda(e)
            e["passos"][jogada[1]]["risco"] = not e["passos"][jogada[1]]["risco"]
            rw_audio_sfx("pencil")
        elif tipo == "entrega" and e["fase"] == "bilhete" and tapa_valem(e):
            jc_guarda(e)
            e.update(fase="testa", m=0, teste={"fila": tapa_valem(e), "k": -1, "parou": False})
            rw_audio_sfx("paper_handle")
            diz("kaua_anota", _("Tá. Vou fazer exatamente o que está escrito."))
        elif tipo == "passo" and e["fase"] == "testa":
            t = e["teste"]
            t["k"] += 1
            if e["m"] < 4 and t["k"] < len(t["fila"]):
                t["parou"] = tapa_da(e, e["passos"][t["fila"][t["k"]]]["acao"]) == "parou" or t["parou"]
                return False
            n = len(t["fila"])
            ate = e["m"]
            e.update(teste=None, golpe=None)
            if ate == 4:
                e["fase"] = "feito"
                rw_audio_sfx("applause_small")
                if n > 4:
                    diz("kaua", _("Saiu! Foram {n} passos, e uns eu fiz sem saber por quê."), n=n)
                else:
                    diz("kaua", _("Saiu! Quatro passos e nenhum mistério."))
            else:
                e.update(fase="bilhete", m=0)
                diz("kaua_pensa", _("Segui o papel: ela chiou e depois parou. Tem um passo aí que desfaz o outro.") if t["parou"] and not ate else TAPA_FALHAS[ate])
        elif tipo == "dica" and e["fase"] == "bate":
            diz("jorge_pensa", TAPA_DICAS[e["m"]])
        elif tipo == "dica" and e["fase"] == "bilhete":
            jc_guarda(e)
            tapa_risca_sobras(e)
            rw_audio_sfx("pencil")
            diz("jorge", _("Risquei o que não mudava nada. Confere e entrega."))
        elif tipo == "equipe" and e["fase"] == "bate":
            # Jorge faz os quatro passos; o bilhete continua com você.
            jc_guarda(e)
            e["m"] = 0
            for acao in TAPA_CERTO:
                e["passos"].append({"acao": acao, "reacao": tapa_da(e, acao), "risco": False})
            e.update(fase="bilhete", max=4)
            diz("jorge", _("Olha a minha mão: do lado, espera, na tampa, no bico. O bilhete agora é com você."))
        elif tipo == "desfaz" and e["fase"] in ("bate", "bilhete"):
            if jc_desfaz(e):
                e["golpe"] = None
                diz("kaua_anota", _("Apaguei a última."))
        elif tipo == "segue" and e["fase"] == "feito":
            return True
        return False

    def tapa_criterios(e):
        cheio = e["fase"] != "bate"
        return [
            (__("A máquina chiou"), e["max"] > 0, ""),
            (__("O ponteiro chegou ao verde"), e["max"] > 1, ""),
            (__("O café saiu"), e["max"] > 3, ""),
            (__("{kaua} conseguiu só com o bilhete").format(kaua=__(NOME_CO_DEV)), e["fase"] == "feito",
             __("risque o que sobra e entregue") if e["fase"] == "bilhete" else ""),
        ]

    # ---------------------------------------------------------- Só a lanterna
    # x, y e largura em % da sala. A ordem é a das pistas de Joice.
    LANTERNA_COISAS = {
        "vela": {"x": 95.0, "y": 10.6, "w": 4.2, "nome": _("vela"), "criterio": _("A vela"),
            "pista": _("A vela está no alto, junto dos livros. Guardei lá porque achei que nunca ia precisar."),
            "achou": _("Essa vela é de uma festa de quinze anos. Não era a minha."), "ali": _("Ali, na luz. No fim da prateleira.")},
        "fosforo": {"x": 88.5, "y": 47.0, "w": 4.6, "nome": _("caixa de fósforos"), "criterio": _("Os fósforos"),
            "pista": _("Agora os fósforos. Ficaram onde eu costuro. Não me pergunta por quê."),
            "achou": _("Em cima da mesa de costura. Uma pessoa organizada teria vergonha."), "ali": _("Ali, na luz. Em cima da mesa de costura.")},
        "caderno": {"x": 47.0, "y": 71.0, "w": 7.6, "imagem": "caderno_chao", "nome": _("caderno"), "criterio": _("O caderno"),
            "pista": _("Falta o caderno, que eu não fico meia hora parada. Estava na mesinha. Se não está em cima, caiu."),
            "achou": _("Caiu no tapete, embaixo da mesa. Também, com o susto que eu levei!"), "ali": _("Ali, na luz. Embaixo da mesinha.")},
    }
    LANTERNA_OUTRAS = {
        "arara": {"x": 71.0, "y": 40.0, "nome": _("arara de roupas"), "fala": _("Calma, é a arara de roupas. Toda visita que vem aqui leva um susto com ela.")},
        "sofa": {"x": 18.0, "y": 58.0, "nome": _("manta no sofá"), "fala": _("A manta fica. É a única aqui que não reclama do frio.")},
        "planta": {"x": 36.0, "y": 45.0, "nome": _("planta"), "fala": _("Boa noite, Marlene. Ela não gosta de luz na cara.")},
        "quadro": {"x": 15.5, "y": 25.0, "nome": _("quadro"), "fala": _("No escuro ele parece um rosto. No claro também, mas eu finjo que não.")},
        "janela": {"x": 46.0, "y": 26.0, "nome": _("janela"), "fala": _("O morro inteiro apagou. Então não fui eu com o ferro de passar.")},
        "mural": {"x": 90.0, "y": 30.5, "nome": _("mural de tecidos"), "fala": _("Esse retalho de cima eu jurei que ia usar. Faz dois anos.")},
    }
    LANTERNA_ALCANCE = 7.0

    def lanterna_nova():
        return {"x": 50.0, "y": 50.0, "tem": [], "susto": False, "aceso": False,
                "fala": ("joice", __("Segura a luz que eu procuro com você.") + " " + __(LANTERNA_COISAS["vela"]["pista"]))}

    def lanterna_falta(e):
        return [k for k in LANTERNA_COISAS if k not in e["tem"]]

    def lanterna_alvo(e, x, y):
        """O que está no centro da luz: o mais perto dentro do alcance. O que falta achar leva vantagem."""
        perto = []
        for k, o in list(LANTERNA_COISAS.items()) + list(LANTERNA_OUTRAS.items()):
            if k not in e["tem"]:
                d = ((o["x"] - x) ** 2 + ((o["y"] - y) * 9 / 16.0) ** 2) ** 0.5
                perto.append((d - (1.5 if k in LANTERNA_COISAS else 0), k))
        d, k = min(perto)
        return k if d < LANTERNA_ALCANCE else None

    def lanterna_jogada(e, jogada):
        """Aplica uma jogada da tela. Devolve True quando a vela acende."""
        tipo = jogada[0]
        if tipo in ("pega", "susto"):
            e["x"], e["y"] = float(jogada[1]), float(jogada[2])
        if tipo == "susto":
            e["susto"] = True
            rw_audio_ui("ui_back")
            e["fala"] = ("joice_pensa", __("Tem alguém parado ali."))
        elif tipo == "pega":
            k = lanterna_alvo(e, e["x"], e["y"])
            if k in LANTERNA_COISAS:
                e["tem"].append(k)
                rw_audio_sfx({"vela": "object_place", "fosforo": "box_close", "caderno": "notebook_close"}[k])
                falta = lanterna_falta(e)
                e["fala"] = ("joice", __(LANTERNA_COISAS[k]["achou"]) + "\n" + __(LANTERNA_COISAS[falta[0]]["pista"] if falta else _("Pronto, temos tudo. Acende você, que eu queimo o dedo.")))
            elif k:
                e["susto"] = e["susto"] or k == "arara"
                rw_audio_ui("item_inspect")
                e["fala"] = ("joice", __(LANTERNA_OUTRAS[k]["fala"]))
        elif tipo == "dica":
            falta = lanterna_falta(e)
            if not falta:
                return lanterna_jogada(e, ("acende",))
            o = LANTERNA_COISAS[falta[0]]
            e["x"], e["y"] = o["x"], o["y"]
            e["fala"] = ("joice", __(o["ali"]))
        elif tipo == "acende" and not lanterna_falta(e):
            e["aceso"] = True
            rw_audio_sfx("fosforo_risca")
            e["fala"] = ("joice", __("Olha, gostei mais assim, à luz de vela. Não era pra eu estar torcendo pra luz demorar a voltar, né?"))
            return True
        return False

    def lanterna_criterios(e):
        return [(__(o["criterio"]), k in e["tem"], "") for k, o in LANTERNA_COISAS.items()] + [
            (__("Luz na sala"), e["aceso"], "" if lanterna_falta(e) or e["aceso"] else __("risque o fósforo"))]

    def jc_passa_tempo(minutos):
        """Tempo a mais na visita: sai do que sobra do bloco, que nunca fica devendo."""
        gasto = min(minutos, max(0, store.im_minutos))
        store.im_minutos -= gasto
        im_registro_bloco()["minutos_usados"] += gasto
        advance_minutes(minutos)

    def jc_espera_a_noite():
        jc_passa_tempo(max(0, 19 * 60 + 10 - store.game_hour * 60 - store.game_minute))

    # ---------------------------------------------------------- Todo mundo de olho aberto
    FOTO_N = 24
    # Quem corre para dentro da foto está no lugar a partir desta (a sétima).
    FOTO_CHEGA = 6
    FOTO_TEXTOS = {
        "st_techlead": (_("{nome} parado"), _("está falando"), _("ajeita os óculos")),
        "st_mobile": (_("{nome} olhando para cá"), _("está no celular"), _("ri de olho fechado")),
        "st_mentora": (_("{nome} de olho aberto"), _("piscou"), _("piscou falando")),
        "co_legado": (_("{nome} de olho aberto"), _("piscou"), _("piscou contando um causo")),
        "co_qualidade": (_("{nome} olhando para cá"), _("olha para o teto"), _("piscou")),
        "co_solicitante": (_("{nome} olhando para cá"), _("confere o celular"), _("ri de olho fechado")),
        "developer_ai": (_("{nome} de olho aberto"), _("está rindo de olho fechado"), _("ficou pensando")),
        "developer_requirements": (_("{nome} de olho aberto"), _("piscou"), _("piscou falando")),
        "developer_test": (_("{nome} parado"), _("acena de olho fechado"), _("ficou pensando")),
    }
    FOTO_FALAS = {
        "startup": {
            0: ("taina", _("{st_ceo} deixou o celular disparando e veio correndo. São vinte e quatro fotos. Pode ser a mais certinha ou a mais torta, você escolhe.")),
            3: ("taina", _("De cada três, eu pisco em duas. Tenho provas.")),
            9: ("otavio", _("Em todas eu estou explicando alguma coisa. Que retrato honesto.")),
            15: ("davi", _("Eu não estava no celular. Estava vendo se a foto ficou boa.")),
            "todos": ("taina", _("Para tudo. Todo mundo de olho aberto!")),
            "dica": ("vinicius", (_("Eu só chego na foto {n}. Procura daqui para a frente."), _("Está perto. Anda mais uma ou duas."), _("Esta aqui. Até a {taina} está de olho aberto."))),
            "fim": (_("{otavio}: \"Cada um piscava no seu tempo. Já perdi um fim de semana procurando defeito assim: só aparecia quando duas coisas aconteciam juntas.\""),
                    _("{taina}: \"Ficou uma pessoa fora. É a que vai pedir para trocar, e a gente não troca.\""),
                    _("{davi}: \"Essa é a melhor. Parece a nossa primeira semana.\"")),
        },
        "corporativo": {
            0: ("valeria", _("{co_dev} deixou o celular disparando no canteiro e veio correndo. São vinte e quatro fotos. Escolha uma que tenha a cara da equipe, mesmo que não seja a mais bonita.")),
            3: ("jorge", _("Eu pisco com muita calma. É por isso que saio assim em tantas.")),
            9: ("ingrid", _("Estou conferindo se todos vieram. Alguém tinha que conferir.")),
            15: ("kaua", _("Corri doze metros em dez segundos. Isso tem que entrar na ata.")),
            "todos": ("ingrid", _("Registrado. Todos de olho aberto, na mesma foto.")),
            "dica": ("kaua", (_("Eu só chego na foto {n}. Procura daqui para a frente."), _("Está perto. Anda mais uma ou duas."), _("Esta aqui. Até o {co_legado} está de olho aberto."))),
            "fim": (_("{jorge}: \"Cada um pisca no seu ritmo. Já tive defeito assim no fechamento: só aparecia quando duas rotinas caíam no mesmo minuto.\""),
                    _("{valeria}: \"Uma pessoa saiu diferente do que a gente combinou, mas eu gostei da foto assim mesmo. Sempre tem alguém na equipe que se distrai na hora, não é?\""),
                    _("{kaua}: \"Essa é a melhor. Parece o Compasso na primeira semana.\"")),
        },
        "saude": {
            0: ("emily", _("{developer_coding} deixou o celular disparando no balcão e veio correndo. São vinte e quatro fotos. Pode ser a mais certinha ou a mais torta, você escolhe.")),
            3: ("lucas", _("Eu juro que não estava rindo. Tá, nessa eu estava.")),
            9: ("cesar", _("Eu avisei bem na hora do disparo. Alguém olhou pra mim? Ninguém!")),
            15: ("emily", _("Como é que eu pisco justo na hora? Toda vez.")),
            "todos": ("emily", _("Para tudo. Todo mundo de olho aberto!")),
            "dica": ("joseph", (_("Eu só chego na foto {n}. Procura daqui para a frente."), _("Está perto. Anda mais uma ou duas."), _("Esta aqui. Até o {developer_ai} está sério."))),
            "fim": (_("{cesar}: \"Cada um piscava no seu tempo. Conheço esse defeito: só aparece quando dois ritmos batem, e nunca quando eu estou olhando.\""),
                    _("{emily}: \"Ficou uma pessoa fora. É a que vai pedir para trocar, e a gente não troca.\""),
                    _("{lucas}: \"Essa é a melhor. Parece a nossa primeira semana.\"")),
        },
    }

    def foto_txt(texto, **v):
        nomes = {q: jc_nome(q) for q in ("st_ceo", "st_mobile", "co_dev", "co_legado", "developer_coding", "developer_ai")}
        nomes.update((k, jc_nome(r["quem"])) for k, r in JC["retratos"].items())
        nomes.update(v)
        return __(texto).format(**nomes)

    def foto_pronta(pessoa, i):
        """A pessoa está boa na foto i? Quem não tem ritmo está sempre."""
        r = pessoa.get("ritmo")
        return not r or (i >= FOTO_CHEGA if r == "corre" else i % r[0] in r[1])

    def foto_ritmos(rota):
        return [p for p in JC["foto"][rota]["gente"] if p.get("ritmo")]

    def foto_conta(rota, i):
        return sum(foto_pronta(p, i) for p in foto_ritmos(rota))

    def foto_boas(rota):
        return [i for i in range(FOTO_N) if foto_conta(rota, i) == len(foto_ritmos(rota))]

    def foto_nova(rota):
        quem, texto = FOTO_FALAS[rota][0]
        return {"rota": rota, "i": 0, "viu": [0], "ajudas": 0, "fala": (quem, foto_txt(texto))}

    def foto_vai(i):
        """Passa para a foto i. Muda o estado sem sair da tela: a tira corre junto com o mouse."""
        e = store.jc_foto
        i = max(0, min(FOTO_N - 1, i))
        if i == e["i"]:
            return
        e["i"] = i
        rw_audio_ui("ui_focus")
        if i not in e["viu"]:
            e["viu"].append(i)
            falas = FOTO_FALAS[e["rota"]]
            fala = falas["todos"] if i in foto_boas(e["rota"]) else falas.get(len(e["viu"]))
            if fala:
                e["fala"] = (fala[0], foto_txt(fala[1]))
                jc_boca(e["fala"])
        renpy.restart_interaction()

    def foto_dica():
        """Três ajudas: onde todos já chegaram, perto da boa e a própria foto boa."""
        e = store.jc_foto
        boa = foto_boas(e["rota"])[0]
        n = min(e["ajudas"], 2)
        e["ajudas"] += 1
        foto_vai((FOTO_CHEGA, boa - 1, boa)[n])
        quem, textos = FOTO_FALAS[e["rota"]]["dica"]
        e["fala"] = (quem, foto_txt(textos[n], n=FOTO_CHEGA + 1))
        jc_boca(e["fala"])
        renpy.restart_interaction()

    def foto_titulo(rota, i):
        falta = len(foto_ritmos(rota)) - foto_conta(rota, i)
        return (_("Todo mundo de olho aberto"), _("Quase todo mundo"), _("A equipe como ela é"))[min(2, falta)]

    def foto_comentario(rota, i):
        falta = len(foto_ritmos(rota)) - foto_conta(rota, i)
        return foto_txt(FOTO_FALAS[rota]["fim"][min(2, falta)])

    def foto_criterios(e):
        linhas = []
        for p in foto_ritmos(e["rota"]):
            ok = foto_pronta(p, e["i"])
            certo, a, b = FOTO_TEXTOS.get(p["quem"], (_("{nome} no lugar"), _("vem correndo"), _("vem correndo")))
            linhas.append((__(certo).format(nome=jc_nome(p["quem"])), ok, "" if ok else __("nesta, ") + __(b if e["i"] % 2 else a)))
        return linhas + [(__("Foto escolhida"), False, "")]

    # A foto da equipe também vai para o mural do epílogo, com um id próprio que diz a rota e o número.
    def jc_foto_id(rota, i):
        return "jc_foto_%s_%d" % (rota, i)

    def jc_foto_de(cid):
        """(rota, número) de um id de foto da equipe, ou None."""
        if not str(cid).startswith("jc_foto_"):
            return None
        rota, _sep, i = str(cid)[len("jc_foto_"):].rpartition("_")
        return (rota, int(i)) if rota in JC["foto"] and i.isdigit() and int(i) < FOTO_N else None

    # ---------------------------------------------------------- lembranças no notebook
    def jc_documentos(rota):
        documentos = []
        if rota == "corporativo" and jc_feitos.get("tapa"):
            passos = "\n".join("%d. %s" % (n, __(TAPA_ACOES[a])) for n, a in enumerate(jc_feitos["tapa"], 1))
            documentos.append({"id": "jc_doc_bilhete", "titulo": _("Bilhete da máquina de expresso"),
                "origem": NOME_CO_DEV, "estado": _("Testado por quem não sabia"),
                "corpo": passos + "\n\n" + __("Colado na máquina do café. {kaua} fez café só com isto.").format(kaua=__(NOME_CO_DEV))})
        if jc_feitos.get("lanterna") and jc_feitos["lanterna"] == rota:
            documentos.append({"id": "jc_doc_desenho", "titulo": _("Meia hora sem luz · semana 5"),
                "origem": NOME_JOICE, "estado": _("Desenho guardado"),
                "corpo": __("A sala de {joice} à luz de vela, desenhada quase sem olhar para o papel. A arara de roupas está de visita e aceitou um café.").format(joice=__(NOME_JOICE))})
        return documentos

# Depois das listas de data/intermissoes_*.rpy (init 3).
init 4 python:
    ROUTES["corporativo"].setdefault("conquistas_extra", []).append(
        {"id": "jc_conq_tapa", "var": "jc_conq_tapa", "cena": True, "title": _("Tapa documentado"),
         "desc": _("Deixou escrito o jeito de fazer a máquina de expresso funcionar.")})
    for _jc_rota in ("saude", "startup", "corporativo"):
        ROUTES[_jc_rota].setdefault("conquistas_extra", []).extend([
            {"id": "jc_conq_lanterna", "var": "jc_conq_lanterna", "title": _("Meia hora sem luz"),
             "desc": _("Achou a vela, os fósforos e o caderno de desenho só com a luz do celular.")},
            {"id": "jc_conq_foto", "var": "jc_conq_foto", "cena": True, "title": _("Foto da equipe"),
             "desc": _("Escolheu a foto da equipe na última semana.")},
        ])
    del _jc_rota
