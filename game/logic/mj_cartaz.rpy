# mj_cartaz.rpy
# Regras do minijogo "Recortes" (cartaz_sopa). Não tem resposta certa: lugar, cor e tamanho são
# gosto de quem joga. A lista confere só o combinado: dá para ler, dá para ver que é comida, os
# dois nomes aparecem. O cartaz pronto fica guardado em cartaz_sopa e aparece na cozinha.

default mj_cartaz = {}
default cartaz_sopa_pronto = None
default cartaz_sopa_visto = False
default conq_dois_nomes = False

init 3 python:
    for _mj_rota in ("saude", "startup", "corporativo"):
        ROUTES[_mj_rota]["conquistas_extra"].append(
            {"id": "conq_dois_nomes", "var": "conq_dois_nomes", "title": _("Dois Nomes no Cartaz"),
             "desc": _("Refez o cartaz da sopa com Joice e Guto, com o nome dos dois.")})
    del _mj_rota

init python:
    # Cartaz em pixels da tela. Peças pelo canto; tamanho no zoom 1.
    CART_L, CART_A = 640, 610
    CART_PECAS = {"flor": (150, 170), "panela": (190, 170), "colher": (90, 180), "caracol": (180, 140),
                  "joice": (250, 62), "guto": (250, 62)}
    CART_ORDEM = ("flor", "panela", "colher", "caracol", "joice", "guto")
    CART_NOMES = {"flor": _("a flor torta"), "panela": _("a panela"), "colher": _("a colher"), "caracol": _("o caracol"),
                  "joice": _("o nome da Joice"), "guto": _("o nome do Guto")}
    # Onde a peça cai quando é escolhida pelo teclado ou por um clique.
    CART_CASA = {"flor": (40, 210), "panela": (225, 220), "colher": (490, 200), "caracol": (430, 400), "joice": (40, 430), "guto": (40, 520)}
    # Faixas do texto do cartaz: (x, y, largura, altura).
    CART_TEXTO = {"titulo": (50, 26, 540, 78), "dia": (110, 112, 420, 62)}
    CART_TINTAS = (("amarelo", _("Tinta amarela"), "#fff0c4"), ("verde", _("Tinta verde"), "#dcebc8"), ("rosa", _("Tinta rosa"), "#fbdcd8"))

    def cart_f(quem, pose, texto):
        return [("joice " if quem == "joice" else "favor_guto ") + pose, __(NOME_JOICE if quem == "joice" else NOME_FAVOR_GUTO), texto]

    def cart_nova():
        # pos: peça -> [x, y, giro, tamanho]; ordem: de baixo para cima.
        return {"pos": {}, "ordem": [], "ultima": None, "cor": "amarelo", "pendurado": False, "girou": False, "ditos": []}

    def cart_caixa(s, k):
        x, y, _giro, tam = s["pos"][k]
        l, a = CART_PECAS[k]
        # Conta o miolo da peça: encostar a borda não esconde nada.
        return (x + l * tam * 0.15, y + a * tam * 0.15, l * tam * 0.7, a * tam * 0.7)

    def cart_toca(a, b):
        return a[0] < b[0] + b[2] and a[0] + a[2] > b[0] and a[1] < b[1] + b[3] and a[1] + a[3] > b[1]

    def cart_coberto(s):
        """(o que não dá para ler, peça que cobre) ou None."""
        for alvo in ("titulo", "dia"):
            for k in s["ordem"]:
                if cart_toca(cart_caixa(s, k), CART_TEXTO[alvo]):
                    return (alvo, k)
        for nome in ("joice", "guto"):
            if nome in s["ordem"]:
                for k in s["ordem"][s["ordem"].index(nome) + 1:]:
                    if cart_toca(cart_caixa(s, k), cart_caixa(s, nome)):
                        return (nome, k)
        return None

    def cart_crit(s):
        c = cart_coberto(s)
        no_texto = c and c[0] in ("titulo", "dia")
        no_nome = c and not no_texto
        nomes = sum(1 for k in ("joice", "guto") if k in s["pos"])
        return [
            ("ler", __("Dá para ler o que é, o dia e a hora"), "nao" if no_texto else "ok",
             (__("o título ficou coberto") if c[0] == "titulo" else __("o dia ficou coberto")) if no_texto else ""),
            ("comida", __("Só pelo desenho, dá para saber que é comida"), "ok" if "panela" in s["pos"] or "colher" in s["pos"] else "falta", ""),
            ("nomes", __("Quem fez está com o nome no cartaz"), "nao" if no_nome else "ok" if nomes == 2 else "falta",
             __("{nome} ficou coberto").format(nome=__(CART_NOMES[c[0]])) if no_nome else "" if nomes == 2 else __("{n} de 2 já no cartaz").format(n=nomes)),
            ("parede", __("O cartaz está pendurado na cozinha"), "ok" if s["pendurado"] else "falta", "")]

    def cart_comeca(s):
        mj_diz(s, cart_f("joice", "casa_neutral", __("Eu recorto, ele escreve e você cola. Onde fica cada coisa, você escolhe.")))
        s["ecos"] = [__("Arraste um recorte até o cartaz, ou toque nele para colar. Depois dá para mover, girar e mudar o tamanho.")]

    def cart_limite(k, x, y, tam):
        l, a = CART_PECAS[k]
        return (int(max(0, min(CART_L - l * tam, x))), int(max(0, min(CART_A - a * tam, y))))

    CART_FALAS = {
        "flor": (("joice", "casa_positive", _("Essa pétala ficou maior que as outras. Vou deixar.")),),
        "panela": (("guto", "explicando", _("É a panela grande, a que dá para vinte pessoas.")),),
        "colher": (("guto", "reacao", _("Eu tentei fazer uma folha.")), ("joice", "casa_positive", _("Ficou igual a uma colher. Como é sopa, serve."))),
        "caracol": (("joice", "casa_thinking", _("Era para ser uma cebola. Aí eu errei e fiz um caracol.")),),
        "joice": (("joice", "casa_positive", _("Agora sim. Desse jeito eu gosto da homenagem.")),),
        "guto": (("guto", "reacao", _("O meu também? Eu só fiz as letras.")),)}
    CART_PARES = (("colher", "panela", "guto", "neutral", _("Colher do lado da panela. Agora ninguém confunde.")),
                  ("caracol", "panela", "joice", "casa_thinking", _("Pera. Com o caracol tão perto da panela, vão achar que é sopa de caracol.")),
                  ("caracol", "flor", "joice", "casa_positive", _("O caracol do lado da flor ficou bonito.")),
                  ("flor", "joice", "joice", "casa_positive", _("A flor do lado do meu nome. Gostei.")))

    def cart_colar(s, k, xy=None):
        if s["pendurado"] or k not in CART_PECAS:
            return
        nova = k not in s["pos"]
        antes = s["pos"].get(k, [0, 0, 0, 1.0])
        x, y = xy or (CART_CASA[k] if nova else antes[:2])
        x, y = cart_limite(k, x, y, antes[3])
        s["pos"][k] = [x, y, antes[2], antes[3]]
        rw_audio_sfx("paper_handle")
        s["ordem"] = [i for i in s["ordem"] if i != k] + [k]
        s["ultima"] = k
        falas = [cart_f(q, p, __(t)) for q, p, t in CART_FALAS[k]] if nova else []
        if len(falas) < 2:
            for a, b, q, p, t in CART_PARES:
                if k in (a, b) and a in s["pos"] and b in s["pos"] and a + b not in s["ditos"]:
                    if abs(s["pos"][a][0] - s["pos"][b][0]) < 190 and abs(s["pos"][a][1] - s["pos"][b][1]) < 170:
                        s["ditos"].append(a + b)
                        falas.append(cart_f(q, p, __(t)))
                        break
        c = cart_coberto(s)
        if c:
            falas.append(cart_f("guto", "reacao", __("Cobriu o nome. Foi por causa do nome que a gente está refazendo.") if c[0] in ("joice", "guto")
                                else __("Assim ninguém sabe em que dia é.") if c[0] == "dia" else __("Cobriu o título. Sopa de onde?")))
        if not falas:
            falas.append(cart_f("joice", "casa_neutral", (__("Aí também fica bom."), __("Melhorou."), __("Pode ser."))[s["mov"] % 3]))
        mj_diz(s, *falas)

    def cart_clica(s, k):
        if s["pendurado"]:
            return
        if k in s["pos"]:
            s["ordem"] = [i for i in s["ordem"] if i != k] + [k]
            s["ultima"] = k
        else:
            cart_colar(s, k)

    def cart_solta(s, p, k, xy=None):
        if k == "cartaz":
            # A área começa 7 px acima do papel.
            cart_colar(s, p, (xy[0], xy[1] - 7) if xy else None)
        elif p in s["pos"]:
            cart_tirar(s, p)

    def cart_tirar(s, k):
        s["pos"].pop(k, None)
        s["ordem"] = [i for i in s["ordem"] if i != k]
        s["ultima"] = s["ordem"][-1] if s["ordem"] else None
        mj_diz(s, cart_f("joice", "casa_neutral", __("Tirou? Tudo bem, fica aqui na mesa.")))

    def cart_mover(s, dx, dy):
        k = s["ultima"]
        if k in s["pos"] and not s["pendurado"]:
            x, y, giro, tam = s["pos"][k]
            x, y = cart_limite(k, x + dx, y + dy, tam)
            s["pos"][k] = [x, y, giro, tam]
            s["mov"] += 1

    def cart_girar(s):
        k = s["ultima"]
        if k in s["pos"] and not s["pendurado"]:
            s["pos"][k][2] = (s["pos"][k][2] + 20) % 360
            s["mov"] += 1
            if not s["girou"]:
                s["girou"] = True
                mj_diz(s, cart_f("joice", "casa_positive", __("Meio torto também fica legal.")))

    def cart_crescer(s):
        k = s["ultima"]
        if k in s["pos"] and not s["pendurado"]:
            x, y, giro, tam = s["pos"][k]
            tam = 1.0 if tam > 1 else 1.3
            x, y = cart_limite(k, x, y, tam)
            s["pos"][k] = [x, y, giro, tam]
            s["mov"] += 1
            mj_diz(s, cart_f("guto", "explicando", __("Maior dá para ver lá da porta.") if tam > 1 else __("Voltou ao tamanho normal.")))

    def cart_pintar(s, cor):
        if not s["pendurado"]:
            s["cor"] = cor
            mj_diz(s, {"amarelo": cart_f("joice", "casa_neutral", __("Parece manteiga. Combina com sopa.")),
                       "verde": cart_f("joice", "casa_positive", __("Verde de couve. Gostei.")),
                       "rosa": cart_f("guto", "reacao", __("Rosa? Vai parecer convite de aniversário. Mas eu gosto."))}[cor])

    def cart_pendurar(s):
        c = cart_coberto(s)
        if c:
            mj_diz(s, cart_f("guto", "reacao", __("Espera. {o} ficou coberto.").format(o={"titulo": __("O título"), "dia": __("O dia"), "joice": __("O nome da Joice"), "guto": __("O meu nome")}[c[0]])))
        elif "panela" not in s["pos"] and "colher" not in s["pos"]:
            mj_diz(s, cart_f("joice", "casa_thinking", __("Pera. Quem passar vai achar que é festa de flor. Falta a comida.")))
        elif "joice" not in s["pos"] or "guto" not in s["pos"]:
            mj_diz(s, cart_f("joice", "casa_thinking", __("Pera, tá faltando nome! Foi por isso que a gente teve que refazer o cartaz.")))
        else:
            s["pendurado"], s["ultima"] = True, None
            mj_diz(s, cart_f("guto", "reacao", __("Ficou na altura dos olhos. Dos meus, pelo menos.")))
            return
        s["ecos"].append(__("O cartaz continua na mesa. Veja na lista o que falta."))

    def _cart_afastar(s):
        c = cart_coberto(s)
        if c:
            k = c[1]
            for y in range(180, CART_A, 30):
                for x in range(0, CART_L, 40):
                    tam = s["pos"][k][3]
                    s["pos"][k][0], s["pos"][k][1] = cart_limite(k, x, y, tam)
                    if not cart_coberto(s):
                        mj_diz(s, cart_f("joice", "casa_neutral", __("Pronto. Agora dá para ler.")))
                        return
            # Cartaz lotado: a peça volta para a mesa.
            cart_tirar(s, k)

    def _cart_nomes(s):
        for k in ("joice", "guto"):
            if k not in s["pos"]:
                cart_colar(s, k)

    def cart_dica(s):
        c = cart_coberto(s)
        if c:
            return (__("Olha os nomes. Dá para ler os dois?") if c[0] in ("joice", "guto") else __("Dá para ler o texto inteiro?"),
                    __("Afaste {peca}.").format(peca=__(CART_NOMES[c[1]])), _cart_afastar)
        if "panela" not in s["pos"] and "colher" not in s["pos"]:
            return (__("Quem passa com pressa só olha o desenho. Dá para saber que é comida?"), __("Cole a panela ou a colher."), cart_colar, "panela")
        if "joice" not in s["pos"] or "guto" not in s["pos"]:
            return (__("Lembra por que a gente está refazendo?"), __("Cole o meu nome e o do Guto."), _cart_nomes)
        if not s["pendurado"]:
            return (__("Está bonito aí na mesa. Vamos pôr na parede?"), __("Aperte “Pendurar”."), cart_pendurar)
        return None

    def cart_fim(s):
        q = []
        if "panela" in s["pos"] and "colher" in s["pos"]:
            q.append(__("Um vizinho viu a panela e a colher e perguntou se já podia trazer o prato."))
        elif "panela" in s["pos"]:
            q.append(__("Um vizinho viu a panela e perguntou se podia repetir. A sopa é só na quinta."))
        else:
            q.append(__("Um vizinho viu a colher e avisou que vai trazer a dele."))
        if "caracol" in s["pos"]:
            q.append(__("Outro quis saber se era sopa de caracol."))
        if "flor" not in s["pos"]:
            q.append(__("Joice guardou a flor para o próximo cartaz."))
        q.append(__("Guto leu o cartaz em voz alta, com os dois nomes."))
        return {"titulo": __("Pendurado na cozinha"), "ok": True, "houve": " ".join(q),
                "fica": __("Você escolheu como montar o cartaz. Agora dá para conferir se quem passa entende o recado sem perguntar e se aparecem os nomes de quem fez."),
                "avalia": None, "como": __("O cartaz fica no armário da cozinha do jeito que você montou, nas próximas visitas."),
                "nota": None, "conquista": __("Dois Nomes no Cartaz")}

    def cart_registra(s, r):
        store.cartaz_sopa_pronto = {"pos": dict((k, list(v)) for k, v in s["pos"].items()), "ordem": list(s["ordem"]), "cor": s["cor"]}
        store.conq_dois_nomes = True

    MJ["cartaz"] = {
        "var": "mj_cartaz", "nova": cart_nova, "crit": cart_crit, "dica": cart_dica, "solta": cart_solta, "toca": cart_clica, "clica": cart_clica,
        "comeca": cart_comeca, "colar": cart_colar, "mover": cart_mover, "girar": cart_girar, "crescer": cart_crescer, "tirar": cart_tirar,
        "pintar": cart_pintar, "pendurar": cart_pendurar, "fim": cart_fim, "registra": cart_registra,
        "decisao": None, "ajudante": ("joice casa_neutral", NOME_JOICE), "sair": _("Deixar que Guto termine"),
        "abre": {"pose": "favor_guto explicando", "onde": _("Cozinha da república, à noite."), "titulo": _("O cartaz da sopa"),
                 "historia": _("Guto pediu a uma IA flores iguais às do desenho que Joice deu a você. Ficou bonito, mas ela reconheceu o próprio traço e não viu o próprio nome. Agora vocês três vão refazer à mão."),
                 "faca": _("O texto já está escrito. Você cola os recortes em volta e pendura. O lugar e a cor são gosto seu. O que não pode faltar está na lista.")}}
