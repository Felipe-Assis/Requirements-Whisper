# "O robô sou eu": quem joga faz a tira da Yasmin ao pé da letra. As tiras estão em data/robo_tiras.rpy e a tela em
# scripts/mechanics/jogo_robo.rpy.
#
# Cada jogada é um Return da tela, como nos outros jogos (logic/jogos_ludicos.rpy): o rollback volta uma jogada por
# vez e o save guarda o jogo no meio. A animação só percorre "rastro"; o estado já é o do fim dela.

# A partida em andamento. Sair no meio guarda; a etapa retomada continua daqui.
default robo_estado = None

init python:
    ROBO_VOLTA = ("N", "L", "S", "O")
    ROBO_ANDA = {"N": (0, -1), "L": (1, 0), "S": (0, 1), "O": (-1, 0)}
    ROBO_BOTOES = ("literal", "quis", "travar")

    def robo_txt(texto):
        return __(texto).format(yasmin=__(NOME_YASMIN), aline=__(NOME_FAVOR_ALINE), bento=__(NOME_FAVOR_BENTO), samuel=__(NOME_SAMUEL))

    def robo_partida(tira):
        d = ROBO_TIRAS[tira]
        e = {"tira": tira, "ordem": list(d["ordem"]), "modo": {}, "lista": list(d["lista"]), "ok": [],
             "p": 0, "i": None, "conferiu": False, "falas": list(d["abre"]), "espera": "volta", "vez": 0,
             "r": None, "rastro": [], "marcas": [], "tampas": [], "depois": []}
        for cid in e["ordem"]:
            _robo_poe(e, cid)
        _robo_xis(e)
        return e

    def robo_dados(e):
        return ROBO_TIRAS[e["tira"]]

    def robo_passada(e):
        return robo_dados(e)["passadas"][e["p"]]

    def robo_cartao(e, i=None):
        i = e["i"] if i is None else i
        return robo_dados(e)["cartoes"][e["ordem"][i]]

    def robo_cartao_texto(e, i):
        """(texto de agora, texto riscado ou None)."""
        c = robo_cartao(e, i)
        if e["modo"][e["ordem"][i]] == "consertado":
            return __(c["conserto"]["texto"]), __(c["texto"])
        return __(c["texto"]), None

    def _robo_poe(e, cid):
        # "quis" é o cartão que funcionou porque quem joga completou o que faltava. Nada na tela diz isso.
        e["modo"][cid] = "claro" if "ordens" in robo_dados(e)["cartoes"][cid] else "vago"

    def _robo_xis(e):
        """De volta ao xis, com tudo no lugar."""
        d, passada = robo_dados(e), robo_passada(e)
        e["r"] = {"pos": d["inicio"], "dir": d["frente"], "quem": passada.get("quem", "ficha"),
                  "coisa": d["coisa"]["onde"] if d["coisa"] else None, "caiu": False,
                  "pingo": passada.get("pingo"), "orelha": False, "avo": False, "aviso": "", "som": None, "dt": 0.3,
                  "ok": [aid for aid in e["ok"] if aid == "outra"], "tampas": len(e["tampas"])}
        e["rastro"] = [e["r"]]
        e["marcas"] = []

    def _robo_quadro(e, dt=0.32, som=None, aviso="", **muda):
        e["r"] = dict(e["r"], **dict({"dt": dt, "som": som, "aviso": aviso, "orelha": False}, **muda))
        e["r"]["ok"] = _robo_feitos(e, False)
        e["rastro"].append(e["r"])

    def _robo_marca(e, marca):
        if marca not in e["marcas"]:
            e["marcas"].append(marca)

    # ---------------- o mapa ----------------

    def robo_vizinha(pos, rumo):
        return pos[0] + ROBO_ANDA[rumo][0], pos[1] + ROBO_ANDA[rumo][1]

    def robo_obstaculo(e, pos, r=None):
        """Nome do que ocupa a casa, "borda" fora da grade, ou None se dá para pisar."""
        d, r = robo_dados(e), r or e["r"]
        if not (0 <= pos[0] < d["grade"][0] and 0 <= pos[1] < d["grade"][1]):
            return "borda"
        if r["pingo"] and d["pingo"][r["pingo"]] == pos:
            return "pingo"
        return d["moveis"].get(pos)

    def robo_encosta(e, nome, r=None):
        """O robô alcança o que está na frente ou de um dos lados, nunca o que está atrás."""
        r = r or e["r"]
        k = ROBO_VOLTA.index(r["dir"])
        return any(robo_obstaculo(e, robo_vizinha(r["pos"], ROBO_VOLTA[(k + g) % 4]), r) == nome for g in (0, 1, 3))

    def robo_livres(e, r=None):
        """(pisos livres à frente, nome do que vem depois)."""
        r = r or e["r"]
        n, pos = 0, robo_vizinha(r["pos"], r["dir"])
        while robo_obstaculo(e, pos, r) is None:
            n, pos = n + 1, robo_vizinha(pos, r["dir"])
        return n, robo_obstaculo(e, pos, r)

    def robo_casa(pos):
        return "ABCDEFGHIJ"[pos[0]] + str(pos[1] + 1)

    def robo_onde(e, r=None):
        """Posição e obstáculo por escrito, para a leitura em voz alta e para a etiqueta do robô."""
        d, r = robo_dados(e), r or e["r"]
        n, nome = robo_livres(e, r)
        partes = [__("Casa {casa}, de frente para {rumo}.").format(casa=robo_casa(r["pos"]), rumo=__(d["rumos"][r["dir"]]))]
        obstaculo = __(d["nomes"][nome])
        if n == 0:
            partes.append(__("Logo à frente: {nome}.").format(nome=obstaculo))
        elif n == 1:
            partes.append(__("Um piso livre e depois {nome}.").format(nome=obstaculo))
        else:
            partes.append(__("{n} pisos livres e depois {nome}.").format(n=n, nome=obstaculo))
        k = ROBO_VOLTA.index(r["dir"])
        lados = [robo_obstaculo(e, robo_vizinha(r["pos"], ROBO_VOLTA[(k + g) % 4]), r) for g in (1, 3)]
        lados = [__(d["nomes"][x]) for x in lados if x not in (None, "borda", nome if n == 0 else None)]
        if lados:
            partes.append(__("Do lado: {nome}.").format(nome=jl_lista(lados)))
        if r["coisa"] == "mao":
            partes.append(__("Na mão: {nome}.").format(nome=__(d["coisa"]["nome"])))
        return " ".join(partes)

    # ---------------- as ordens ----------------

    def _robo_executa(e, ordens, rapido=False):
        """Faz as ordens. Devolve False se bateu em alguma coisa no meio de um ANDA com número."""
        dt = 0.11 if rapido else 0.34
        passo = None if rapido else robo_dados(e)["passo"]
        for ordem in ordens:
            verbo, valor = ordem[0], (ordem[1] if len(ordem) > 1 else None)
            r = e["r"]
            if verbo in ("anda", "passo"):
                k = ROBO_VOLTA.index(r["dir"])
                rumo = r["dir"] if verbo == "anda" else ROBO_VOLTA[(k + 2) % 4]
                dados = 0
                while valor is None or dados < (valor if verbo == "anda" else 1):
                    casa = robo_vizinha(e["r"]["pos"], rumo)
                    obstaculo = robo_obstaculo(e, casa)
                    if obstaculo:
                        if obstaculo != "pingo":
                            _robo_marca(e, "bateu")
                        _robo_quadro(e, 0.35, None if obstaculo == "pingo" else "object_place", "" if obstaculo == "pingo" else _("TOC!"))
                        if valor is None:
                            break
                        return False
                    if casa in robo_dados(e)["pisar"]:
                        _robo_marca(e, "pisou")
                    _robo_quadro(e, dt, passo, pos=casa)
                    dados += 1
            elif verbo == "vira":
                _robo_quadro(e, dt, dir=valor)
            elif verbo == "volta":
                k = ROBO_VOLTA.index(r["dir"])
                for g in (1, 2, 3, 4):
                    _robo_quadro(e, 0.26, dir=ROBO_VOLTA[(k + g) % 4])
            elif verbo == "pega":
                if robo_encosta(e, r["coisa"]):
                    _robo_quadro(e, dt, "object_place", coisa="mao")
            elif verbo == "bota":
                if r["coisa"] == "mao" and (valor == "chao" or robo_encosta(e, valor)):
                    _robo_quadro(e, dt, "object_place", coisa=valor)
            elif verbo == "derruba":
                _robo_quadro(e, 0.3, "pencil", _("TOC!"), caiu=True)
            elif verbo == "tchau":
                if valor:
                    _robo_marca(e, valor)
                _robo_quadro(e, 0.2 if rapido else 0.8, aviso=_("tchau!"), avo=bool(valor))
            elif verbo == "se":
                if r["pingo"] == "deitado" and not _robo_executa(e, valor, rapido):
                    return False
        return True

    def _robo_ordens(e, cid):
        c = robo_dados(e)["cartoes"][cid]
        return {"claro": c, "quis": c.get("quis"), "consertado": c.get("conserto")}[e["modo"][cid]]["ordens"]

    def _robo_conserta(e, cid):
        e["modo"][cid] = "consertado"
        for outro in robo_dados(e)["cartoes"][cid]["conserto"].get("junto", ()):
            if e["modo"].get(outro) == "vago":
                e["modo"][outro] = "consertado"

    def _robo_entra(e, cid, depois_de, aceite=None):
        onde = e["ordem"].index(depois_de) + 1
        e["ordem"].insert(onde, cid)
        if e["i"] is not None and e["i"] >= onde:
            e["i"] += 1
        _robo_poe(e, cid)
        if aceite:
            e["lista"].append(aceite)

    # ---------------- as falas ----------------

    def _robo_diz(e, falas, espera, *depois):
        """As falas e o que muda na tira por causa delas. A tira só muda com a última, que é quando mexem no papel."""
        # Texto em par: antes e depois do fim do expediente do Bento.
        e["falas"] = [(quem, t if isinstance(t, str) else t[store.game_hour >= 17]) for quem, t in falas]
        e["espera"], e["depois"] = espera, list(depois)
        if len(e["falas"]) == 1:
            _robo_muda(e)

    def _robo_muda(e):
        for muda, valor in e["depois"]:
            if muda == "entra":
                _robo_entra(e, *valor)
            else:
                for cid in valor:
                    _robo_conserta(e, cid)
        e["depois"] = []

    # ---------------- a passada ----------------

    def _robo_feitos(e, acabou):
        """O que da lista já vale agora. "Sem fazer tal coisa" só se sabe no fim da tira."""
        r = e["r"]
        vale = {"coisa": lambda v: r["coisa"] == v, "nunca": lambda v: acabou and v not in e["marcas"],
                "teve": lambda v: v in e["marcas"], "junto": lambda v: robo_encosta(e, v)}
        # Quem já conseguiu continua tendo conseguido.
        return [aid for aid in e["lista"] if aid == "outra" and aid in e["ok"]
                or vale[robo_dados(e)["aceite"][aid][1][0]](robo_dados(e)["aceite"][aid][1][1])]

    def _robo_confere_lista(e, acabou=True):
        e["ok"] = e["r"]["ok"] = _robo_feitos(e, acabou)

    def _robo_roda(e, i=0, ate=0):
        """Roda a tira a partir do cartão i. Até o cartão `ate`, o robô refaz depressa o que já fez."""
        bento = e["r"]["quem"] != "ficha"
        passada = robo_passada(e)
        for i in range(i, len(e["ordem"])):
            cid = e["ordem"][i]
            c, modo = robo_cartao(e, i), e["modo"][cid]
            e["i"] = i
            if bento and modo in ("vago", "quis"):
                _robo_diz(e, ((e["r"]["quem"], c["travar"]["pergunta"]),) + passada["trava"], "volta",
                          ("conserta", [k for k, m in e["modo"].items() if m in ("vago", "quis")]))
                return
            if c.get("confere") and not bento and not e["conferiu"]:
                _robo_diz(e, (("", _("Este cartão fala do Pingo. Toque nele para conferir.")),), "confere")
                return
            if modo == "vago":
                _robo_diz(e, (("", _("O cartão só diz isso. O que o robô faz?")),), "escolhe")
                return
            if not _robo_executa(e, _robo_ordens(e, cid), i < ate) and "bate" in passada:
                _robo_confere_lista(e, False)
                entra = passada["bate"]["entra"]
                _robo_diz(e, passada["bate"]["falas"], "volta", *([("entra", entra)] if entra[0] not in e["ordem"] else []))
                return
        e["i"] = None
        if bento:
            _robo_marca(e, "outra")
        if robo_dados(e).get("tampas"):
            # A tampinha é posta quando o robô chega, no último quadro.
            e["tampas"].append(e["r"]["pos"])
            _robo_quadro(e, 0.25, "tapa_lata", tampas=len(e["tampas"]))
        _robo_confere_lista(e)
        if e["p"] + 1 == len(robo_dados(e)["passadas"]):
            _robo_diz(e, passada["fecha"], "fim")
            return
        e["p"] += 1
        e["conferiu"] = False
        proxima = robo_passada(e)
        _robo_diz(e, passada["fecha"], "pausa" if passada.get("pausa") else "volta",
                  *([("entra", proxima["entra"] + (proxima["aceite"],))] if "entra" in proxima else []))

    def robo_botoes(e):
        """[(leitura, nome)] do cartão vago, na ordem da tela."""
        c = robo_cartao(e)
        return [(b, __(c[b]["nome"])) for b in c.get("botoes", ROBO_BOTOES)]

    def robo_previa(e, leitura):
        """Os quadros do que o robô faria com esta leitura do cartão, sem mexer na partida. Só mostra a ordem do cartão."""
        ordens = robo_cartao(e)[leitura].get("ordens")
        if not ordens:
            return []
        copia = dict(e, rastro=[e["r"]], marcas=list(e["marcas"]))
        _robo_executa(copia, ordens)
        return copia["rastro"]

    def robo_jogada(e, jogada):
        """Aplica a jogada. Devolve "sai", "pausa", "fim" ou None para continuar na tela."""
        tipo = jogada[0]
        if tipo == "sai":
            return "sai"
        e["vez"] += 1
        e["r"] = dict(e["r"], som=None, aviso="")
        e["rastro"] = [e["r"]]
        if tipo == "fala":
            if len(e["falas"]) > 1:
                e["falas"] = e["falas"][1:]
                if len(e["falas"]) == 1:
                    _robo_muda(e)
                if e["espera"] == "volta":
                    # Entre uma passada e outra, o Pingo muda de lugar enquanto falam dele.
                    e["r"]["pingo"] = robo_passada(e).get("pingo")
        elif tipo == "volta" and e["espera"] == "volta" and len(e["falas"]) == 1:
            ate = e["i"] or 0
            _robo_xis(e)
            _robo_roda(e, 0, ate)
        elif tipo == "confere" and e["espera"] == "confere":
            e["conferiu"] = True
            _robo_quadro(e, 0.5, orelha=True)
            if e["r"]["pingo"] == "deitado" and e["modo"][e["ordem"][e["i"]]] == "vago":
                _robo_diz(e, (("", _("Ele levanta uma orelha e continua deitado. O que o robô faz?")),), "escolhe")
            else:
                _robo_roda(e, e["i"])
        elif tipo == "faz" and e["espera"] == "escolhe":
            i, cid = e["i"], e["ordem"][e["i"]]
            leitura = robo_cartao(e)[jogada[1]]
            if jogada[1] == "quis":
                e["modo"][cid] = "quis"
                _robo_executa(e, leitura["ordens"])
                _robo_roda(e, i + 1)
            else:
                falas = leitura["falas"]
                if jogada[1] == "literal":
                    _robo_executa(e, leitura["ordens"])
                    for j in range(i + 1, i + 1 + leitura.get("segue", 0)):
                        _robo_executa(e, _robo_ordens(e, e["ordem"][j]))
                else:
                    falas = (("", __("Você não sai do lugar: “{pergunta}”").format(pergunta=__(leitura["pergunta"]))),) + falas
                _robo_diz(e, falas, "volta", ("conserta", [cid]))
        elif tipo == "pausa" and e["espera"] == "pausa" and len(e["falas"]) == 1:
            # O estado já é o da volta: um save feito na cena do meio retoma do lugar certo.
            _robo_diz(e, robo_passada(e)["abre"], "volta")
            e["r"]["pingo"] = robo_passada(e).get("pingo")
            return "pausa"
        elif tipo == "fim" and e["espera"] == "fim" and len(e["falas"]) == 1:
            return "fim"
        return None
