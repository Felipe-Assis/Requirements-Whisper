# destaque_nomes.rpy
# -------------------------------
# NOMES DE PESSOAS E LUGARES EM COR (falas, narração, histórico e celular)
# -------------------------------
# Pessoa citada aparece na cor do seu Character; lugar do jogo, em amarelo.
#
# Por que um Text próprio, e não config.replace_text ou say_menu_text_filter:
# - replace_text vale para todo texto do jogo (botões, títulos, minijogos) e
#   não pode devolver tags;
# - say_menu_text_filter também passa pelos menus, só vê o texto antes das
#   variáveis ([NOME_*] e falas montadas em Python ficariam de fora) e muda a
#   fala guardada em _last_say_what e no histórico.
# TextoDestaque só acrescenta cor na hora de desenhar. A fala, o id de tradução,
# o histórico e a leitura por voz continuam com o texto original. Só as telas
# que usam `texto_destaque` no lugar de `text` ganham cor.

python early:
    import re as _destaque_re
    import colorsys as _destaque_colorsys
    from renpy.text.text import TEXT as _DT_TEXT, TAG as _DT_TAG, PARAGRAPH as _DT_PARAGRAPH

    class TextoDestaque(renpy.text.text.Text):
        """Text que pinta nomes e lugares. `fundo` é a cor atrás do texto, para
        escolher uma variante legível da cor da pessoa."""

        def __init__(self, text, fundo="#22343a", **kwargs):
            # Padrão: a caixa de fala translúcida sobre um cenário branco (pior caso).
            self.destaque_fundo = fundo
            super(TextoDestaque, self).__init__(text, **kwargs)

        def per_interact(self):
            # A preferência pode mudar com a fala na tela: refaz as cores na hora.
            if self.destaque_ligado != store.destaque_ativo():
                self.dirty = True
                renpy.display.render.redraw(self, 0)
            super(TextoDestaque, self).per_interact()

        def tokenize(self, text):
            self.destaque_ligado = store.destaque_ativo()
            return store.destaque_tokens(super(TextoDestaque, self).tokenize(text), self.destaque_fundo)

    renpy.register_sl_displayable("texto_destaque", TextoDestaque, "text", 0, scope=True, replaces=True
        ).add_positional("text"
        ).add_property("fundo"
        ).add_property("slow"
        ).add_property("slow_done"
        ).add_property("substitute"
        ).add_property("scope"
        ).add_property_group("text")

# Preferência "Destacar nomes e lugares" (tela de preferências, Acessibilidade).
default persistent.destaque_nomes = True

init python:
    def destaque_ativo():
        return bool(persistent.destaque_nomes)

    COR_LUGAR = "#FFE34D"
    DESTAQUE_CONTRASTE = 4.5

    # Artigo ou contração antes do lugar: separa "no Centro" de "centro", "na
    # copa" (cozinha) de "a copa" (campeonato ou árvore).
    _DT_O = r"(?:[Oo]|[NnDd]o|[Aa]o|[Pp]elo|[Pp]ro) "
    _DT_A = r"(?:[AaÀà]|[NnDd]a|[Pp]ela|[Pp]ra) "

    # (id, antes, lugar, depois). O id é de um lugar ou sala do mapa (MAPA_LUGARES
    # ou os pontos de ROUTES[rota]["mapa"]): a regra só vale se o jogador puder ir
    # lá. Cidade, bairro ou local apenas citado não entra. As linhas dizem como as
    # falas chamam cada destino; o nome do mapa é acrescentado sozinho (init 20).
    # Só `lugar` recebe cor. O nome mais longo vem primeiro, e palavra que também
    # é comum exige contexto.
    DESTAQUE_LUGARES = [
        ("instituto", "", r"Instituto de Saúde Respiratória(?: da Universidade da Guanabara)?(?: \(ISR-UG\))?", ""),
        ("ambulatorio", "", r"Ambulatório do Instituto", ""),
        ("refeitorio", "", r"Refeitório do Instituto", ""),
        ("instituto", "", r"Instituto", r"(?! [A-ZÀ-Ý])"),
        ("ambulatorio", _DT_O, r"[Aa]mbulatório", ""),
        ("pontes", "", r"Centro (?:Comunitário )?Pontes", ""),
        ("cineclube", "", r"Cineclube do Centro", ""),
        ("cineclube", r"(?:[Ss]aguão do|[Nn]o) ", r"[Cc]ineclube", ""),
        ("republica", r"(?:[Àà]|[Nn]a|[Cc]ozinha da|[Gg]eladeira da|[Ff]rente da|[Pp]orta da|[Ee]ntrada da)(?: sua)? ", r"[Rr]epública", ""),
        ("favor_quarto", "", r"[Ss]eu quarto", r"(?! (?:dia|andar|encontro|time|passo|lugar))"),
        ("casa_joice", "", r"[Cc]asa d[ea] Joice", ""),
        ("predio_projeto", "", r"[Pp]rédio (?:da equipe|do projeto)|Polo de Tecnologia", ""),
        ("praca_campus", "", r"[Pp]raça (?:das [Pp]almeiras|do campus)", ""),
        ("praca_campus", r"(?:[Aa]travess\w+(?: juntos)? a|[Aa]té a|(?:[Bb]anco|[Ff]eira|[Tt]rocas|[Ll]ado) da|[Nn]a) ", r"praça", ""),
        ("bandejao", "", r"[Bb]andejão da universidade", ""),
        ("bandejao", r"(?:[Nn]o|[Ff]ila do|[Aa]o|[Aa]té o|[Mm]apa: o) ", r"[Bb]andejão", ""),
        ("bandejao", r"[Oo] ", r"bandejão", r"(?= (?:abre|abriu|está))"),
        ("casarao", "", r"[Cc]asarão(?: amarelo)?", ""),
        ("cafe_esquina", "", r"[Cc]afé da esquina", ""),
        ("cafe", "", r"[Cc]afé do térreo", ""),
        ("orla", "", r"Orla de Botafogo", ""),
        ("orla", _DT_A, r"orla", ""),
        ("aterro", "", r"Parque do Aterro", ""),
        ("aterro", r"(?<![Cc]opa )" + _DT_O, r"Aterro", ""),
        ("torre_vertice", "", r"[Tt]orre (?:do Grupo Vértice|Vértice|de vidro)", ""),
        ("torre_vertice", _DT_A, r"torre", r"(?! de )"),
        ("aceleradora", "", r"Aceleradora(?: Maré)?", ""),
        ("aceleradora", _DT_O, r"auditório", ""),
        ("mercado", "", r"Mercado das Oficinas", ""),
        ("mercado", r"(?:[Nn]o|[Dd]o) ", r"Mercado", r"(?! [A-ZÀ-Ý])"),
        ("galeria", "", r"Galeria Estação", ""),
        ("academia", "", r"[Aa]cademia Passo Livre", ""),
        ("academia", r"[Rr]ecepção da ", r"academia", ""),
        # Salas do mapa.
        ("sala_vidro", _DT_A, r"sala de vidro", ""),
        ("servidores", _DT_A, r"sala de servidores", ""),
        ("sala_reunioes", _DT_A, r"sala de reuniões", ""),
        ("campus_sala", _DT_A, r"sala (?:de estudo|do campus)", ""),
        ("arquivo", _DT_A, r"sala do arquivo", ""),
        ("sala_cab", _DT_A, r"sala do CAB", ""),
        ("baia", _DT_A, r"baia do Compasso", ""),
        ("central", r"(?:[Nn]a|[Àà]) ", r"central de atendimento", ""),
        ("mesa", _DT_A, r"mesa da equipe", ""),
        ("mesa", _DT_O, r"coworking", ""),
        ("refeitorio", _DT_O, r"refeitório", ""),
        # Fora: o da faculdade, só lembrado, e a tela de colorir da página da Joice.
        ("favor_mercado_atelie", r"(?<!cor lá )" + _DT_O, r"ateliê", r"(?! (?:da faculdade|abre pela))"),
        ("favor_cine_foyer", _DT_O, r"foyer", ""),
        ("favor_pontes_fazer", _DT_A, r"sala de fazer", ""),
        ("terraco", _DT_O, r"terraço", ""),
        ("laboratorio", "", r"[Ll]aboratório didático", ""),
        ("laboratorio", r"[Nn]o ", r"laboratório", ""),
        # "bolo seco na copa" é a do emprego antigo do Vinícius.
        ("cafe", r"(?<!bolo seco )[Nn]a ", r"copa", r"(?! (?:do Aterro|da árvore|amadora))"),
        ("cafe", r"(?:(?:[Cc]afeteira|[Cc]afé|[Ff]orte|vem) da|[Aa]té a) ", r"copa", ""),
        ("biblioteca", r"(?:[Ll]eitura|[Ee]ncontrar|[Ss]ilenciosa|[Cc]ombinada) na |[Cc]omputador da ", r"biblioteca", ""),
        ("biblioteca", _DT_A, r"biblioteca", r"(?= fecha)"),
    ]

    # "terraço do casarão" é um lugar só: os trechos vizinhos ligados por
    # de/do/da se juntam. A parte e o complemento abaixo não são lugares do mapa
    # sozinhos, mas entram no trecho quando acompanham um ("recepção do
    # Instituto", "refeitório do Grupo Vértice").
    _DT_LIGA = _destaque_re.compile(r" d[aeo](?: sua)? ")
    _DT_PARTE = _destaque_re.compile(
        r"(?<!\w)(?:[Rr]ecepção|[Cc]ozinha|[Ss]aguão|[Ss]alão|[Aa]teliê|[Cc]orredor|[Ss]ala comunitária"
        r"|[Aa]brigo|[Tt]érreo|[Aa]quário|[Ss]alinha de vidro) d[aeo](?: sua)? $")
    _DT_COMPLEMENTO = _destaque_re.compile(r" d[aeo] (?:Grupo Vértice|GranaGo|galpão|empresa|campus|faculdade)(?!\w)")

    # Sobrenomes ditos nas falas e que não estão no nome do Character.
    DESTAQUE_SOBRENOMES = {"Valéria": "Nogueira", "Jorge": "Takeda"}

    # Tags cujo conteúdo já tem cor própria, é link ou não é desenhado como fala.
    _DT_TAGS_FORA = {"color", "a", "alt", "rt", "art"}
    _DT_LINK = _destaque_re.compile(r"\S*(?:://|www\.|@|\w\.\w{2,})\S*|(?<!\S)/\S+")

    def destaque_luminancia(cor):
        def canal(v):
            return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
        r, g, b = (canal(v) for v in Color(cor).rgb)
        return 0.2126 * r + 0.7152 * g + 0.0722 * b

    def destaque_contraste(a, b):
        a, b = sorted((destaque_luminancia(a), destaque_luminancia(b)))
        return (b + 0.05) / (a + 0.05)

    _destaque_cores = {}

    def destaque_cor(cor, fundo):
        # A cor do Character; se faltar contraste sobre o fundo, muda só a
        # claridade, no mesmo matiz: sobe no fundo escuro, desce no claro.
        chave = (cor, fundo)
        if chave not in _destaque_cores:
            h, l, s = _destaque_colorsys.rgb_to_hls(*Color(cor).rgb)
            nova = cor
            passo = -0.01 if destaque_contraste("#000000", fundo) > destaque_contraste("#ffffff", fundo) else 0.01
            while destaque_contraste(nova, fundo) < DESTAQUE_CONTRASTE and 0.0 < l < 1.0:
                l = min(1.0, max(0.0, l + passo))
                nova = Color(rgb=_destaque_colorsys.hls_to_rgb(h, l, s)).hexcode
            _destaque_cores[chave] = nova
        return _destaque_cores[chave]

    def _destaque_valores(valor):
        # Textos digitados podem estar dentro de dicionários (escritas).
        if isinstance(valor, str):
            for linha in valor.replace("{{", "{").replace("[[", "[").splitlines():
                if linha.strip():
                    yield linha.strip()
        elif hasattr(valor, "values"):
            for v in valor.values():
                for linha in _destaque_valores(v):
                    yield linha

    def destaque_digitados():
        # O que a pessoa escreveu no jogo e pode voltar dentro de uma fala.
        rv = set()
        for nome in ("player_name", "fh_nome", "st_escrita_requisito", "st_escrita_criterio",
                     "co_escrita_requisito", "co_escrita_criterio", "co_farol_motivo", "escritas"):
            rv.update(_destaque_valores(getattr(store, nome, None)))
        return rv

    def destaque_trechos(texto, digitados=()):
        """Lista ordenada de (início, fim, cor) dos nomes e lugares no texto puro."""
        ocupado = [m.span() for m in _DT_LINK.finditer(texto)]
        for d in digitados:
            ocupado += [m.span() for m in _destaque_re.finditer(r"(?<!\w)" + _destaque_re.escape(d) + r"(?!\w)", texto)]
        rv = []

        def marcar(inicio, fim, cor):
            if all(fim <= a or inicio >= b for a, b in ocupado):
                ocupado.append((inicio, fim))
                rv.append((inicio, fim, cor))

        for padrao in _DESTAQUE_LUGARES_RE:
            for m in padrao.finditer(texto):
                marcar(m.start("l"), m.end("l"), COR_LUGAR)
        for m in _DESTAQUE_PESSOAS_RE.finditer(texto):
            marcar(m.start(), m.end(), DESTAQUE_PESSOAS[m.group()])
        return destaque_juntar(texto, sorted(rv))

    def destaque_juntar(texto, trechos):
        rv = []
        for inicio, fim, cor in trechos:
            if cor == COR_LUGAR:
                if rv and rv[-1][2] == COR_LUGAR and _DT_LIGA.fullmatch(texto, rv[-1][1], inicio):
                    inicio = rv.pop()[0]
                parte = _DT_PARTE.search(texto[:inicio])
                if parte and (not rv or parte.start() >= rv[-1][1]):
                    inicio = parte.start()
                complemento = _DT_COMPLEMENTO.match(texto, fim)
                if complemento:
                    fim = complemento.end()
            rv.append((inicio, fim, cor))
        return rv

    def destaque_tokens(tokens, fundo):
        # Procura no texto corrido (sem tags), para o contexto atravessar um
        # {w} ou {i}, e abre a cor dentro de cada pedaço de texto.
        if not destaque_ativo():
            return tokens
        corrido = []
        fora = []
        for tipo, valor in tokens:
            if tipo == _DT_TEXT:
                corrido.append("\0" * len(valor) if fora else valor)
            elif tipo == _DT_PARAGRAPH:
                corrido.append("\n")
            elif tipo == _DT_TAG:
                nome = valor.partition("=")[0]
                if nome in _DT_TAGS_FORA:
                    fora.append(nome)
                elif nome[:1] == "/" and nome[1:] in fora:
                    fora.remove(nome[1:])
        trechos = destaque_trechos("".join(corrido), destaque_digitados())
        if not trechos:
            return tokens

        rv = []
        pos = 0
        for token in tokens:
            tipo, valor = token
            if tipo != _DT_TEXT:
                rv.append(token)
                pos += tipo == _DT_PARAGRAPH
                continue
            feito = 0
            for inicio, fim, cor in trechos:
                a, b = max(inicio - pos, 0), min(fim - pos, len(valor))
                if a >= b:
                    continue
                if a > feito:
                    rv.append((_DT_TEXT, valor[feito:a]))
                rv += [(_DT_TAG, "color=" + destaque_cor(cor, fundo)), (_DT_TEXT, valor[a:b]), (_DT_TAG, "/color")]
                feito = b
            if feito < len(valor):
                rv.append((_DT_TEXT, valor[feito:]))
            pos += len(valor)
        return rv

# init 3: depois de todos os Character. Nome completo, com e sem tratamento, e
# o primeiro nome ("Dona Nair" também vale para "Nair").
init 3 python:
    DESTAQUE_PESSOAS = {}
    for _dt_obj in list(store.__dict__.values()):
        if not isinstance(_dt_obj, ADVCharacter) or not isinstance(_dt_obj.name, str):
            continue
        _dt_cor = _dt_obj.who_args.get("color")
        # "Colega da optativa" é um papel, não um nome.
        if not _dt_cor or _dt_obj is favor_colega:
            continue
        _dt_curto = _destaque_re.sub(r"^(?:Dra?\.|Dona|Seu) ", "", _dt_obj.name)
        for _dt_nome in (_dt_obj.name, _dt_curto, _dt_curto.split()[0]):
            DESTAQUE_PESSOAS[_dt_nome] = _dt_cor
    for _dt_nome, _dt_curto in DESTAQUE_SOBRENOMES.items():
        DESTAQUE_PESSOAS[_dt_nome + " " + _dt_curto] = DESTAQUE_PESSOAS[_dt_nome]
    _DESTAQUE_PESSOAS_RE = _destaque_re.compile(r"(?<![\w-])(?:" + "|".join(
        _destaque_re.escape(n) for n in sorted(DESTAQUE_PESSOAS, key=len, reverse=True)) + r")(?!-?\w)")

# init 20: depois de favores, Joice e cidade porem os seus pontos no mapa.
init 20 python:
    # Destinos de alguma rota, por sala e por lugar, mais a casa do jogador.
    # Lugar desenhado sem ponto de visita (a Subestação, área restrita) fica fora.
    DESTAQUE_DESTINOS = {MAPA_CASA}
    for _dt_rota in ROUTES.values():
        for _dt_poi in _dt_rota["mapa"]["pois"]:
            DESTAQUE_DESTINOS.update((_dt_poi["id"], _dt_poi["lugar"]))

    _DESTAQUE_LUGARES_RE = [
        _destaque_re.compile(r"(?<!\w)(?:" + _dt_antes + r")(?<![\w-])(?P<l>" + _dt_lugar + r")(?!-?\w)" + _dt_depois)
        for _dt_id, _dt_antes, _dt_lugar, _dt_depois in DESTAQUE_LUGARES + [
            (_dt_id, "", _destaque_re.escape(_dt_l["nome"].partition(" (")[0]), "") for _dt_id, _dt_l in MAPA_LUGARES.items()]
        if _dt_id in DESTAQUE_DESTINOS]
