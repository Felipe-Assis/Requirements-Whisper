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

        def tokenize(self, text):
            return store.destaque_tokens(super(TextoDestaque, self).tokenize(text), self.destaque_fundo)

    renpy.register_sl_displayable("texto_destaque", TextoDestaque, "text", 0, scope=True, replaces=True
        ).add_positional("text"
        ).add_property("fundo"
        ).add_property("slow"
        ).add_property("slow_done"
        ).add_property("substitute"
        ).add_property("scope"
        ).add_property_group("text")

init python:
    COR_LUGAR = "#FFE34D"
    DESTAQUE_CONTRASTE = 4.5

    # Artigo ou contração antes do lugar: separa "no Centro" de "centro", "na
    # copa" (cozinha) de "a copa" (campeonato ou árvore).
    _DT_O = r"(?:[Oo]|[NnDd]o|[Aa]o|[Pp]elo|[Pp]ro) "
    _DT_A = r"(?:[AaÀà]|[NnDd]a|[Pp]ela|[Pp]ra) "

    # (antes, lugar, depois). Só `lugar` recebe cor. A ordem importa: o nome
    # mais longo vem primeiro. Palavra que também é comum exige contexto.
    DESTAQUE_LUGARES = [
        ("", r"Instituto de Saúde Respiratória(?: da Universidade da Guanabara)?(?: \(ISR-UG\))?", ""),
        ("", r"(?:Ambulatório|Refeitório) do Instituto", ""),
        ("", r"Instituto", r"(?! [A-ZÀ-Ý])"),
        (_DT_O, r"[Aa]mbulatório", ""),
        ("", r"Centro (?:Clínico|Comunitário Pontes|Pontes)", ""),
        ("", r"Cineclube do Centro", ""),
        (r"(?:[Ss]aguão do|[Nn]o) ", r"[Cc]ineclube", ""),
        (_DT_O, r"Centro", r"(?! [A-ZÀ-Ý])"),
        ("", r"República das Amendoeiras", ""),
        (r"(?:[Àà]|[Nn]a|[Cc]ozinha da|[Gg]eladeira da|[Ff]rente da|[Pp]orta da)(?: sua)? ", r"[Rr]epública", ""),
        ("", r"[Pp]rédio (?:da equipe|do projeto)", ""),
        ("", r"Polo de Tecnologia", ""),
        ("", r"[Pp]raça (?:das [Pp]almeiras|do campus)", ""),
        (r"(?:[Aa]travess\w+(?: juntos)? a|[Aa]té a|(?:[Bb]anco|[Ff]eira|[Tt]rocas|[Ll]ado) da|[Nn]a) ", r"praça", ""),
        ("", r"[Bb]andejão da universidade", ""),
        (r"(?:[Nn]o|[Ff]ila do|[Aa]o|[Aa]té o|[Mm]apa: o) ", r"[Bb]andejão", ""),
        (r"[Oo] ", r"bandejão", r"(?= (?:abre|abriu|está))"),
        ("", r"[Cc]asarão(?: amarelo)?", ""),
        ("", r"[Cc]afé (?:da esquina|do térreo)", ""),
        ("", r"Orla de Botafogo", ""),
        (_DT_A, r"orla", ""),
        ("", r"Parque do Aterro", ""),
        (r"(?<![Cc]opa )" + _DT_O, r"Aterro", ""),
        ("", r"[Tt]orre (?:do Grupo Vértice|Vértice|de vidro)", ""),
        (_DT_A, r"torre", r"(?! de )"),
        ("", r"Aceleradora(?: Maré)?", ""),
        ("", r"Subestação Caju", ""),
        ("", r"Cais da Maré|Cidade Universitária|Laranjeiras", ""),
        # O bairro não leva artigo; "o Botafogo" é o time.
        (r"(?<!\b[Oo] )(?<![NnDd]o )", r"Botafogo", ""),
        ("", r"Mercado das Oficinas", ""),
        (r"(?:[Nn]o|[Dd]o) ", r"Mercado", r"(?! [A-ZÀ-Ý])"),
        ("", r"Galeria Estação|Pátio Animal|[Aa]cademia Passo Livre", ""),
        (r"[Rr]ecepção da ", r"academia", ""),
        # Salas que aparecem no mapa ou na exploração.
        (_DT_A, r"sala (?:de vidro|de servidores|de reuniões|de estudo|do arquivo|do CAB)", ""),
        (_DT_O, r"(?:refeitório|terraço|auditório|coworking)", ""),
        ("", r"[Ll]aboratório didático", ""),
        (r"[Nn]o ", r"laboratório", ""),
        # "bolo seco na copa" é a do emprego antigo do Vinícius.
        (r"(?<!bolo seco )[Nn]a ", r"copa", r"(?! (?:do Aterro|da árvore|amadora))"),
        (r"(?:(?:[Cc]afeteira|[Cc]afé|[Ff]orte|vem) da|[Aa]té a) ", r"copa", ""),
        (r"(?:[Nn]a|[Àà]) ", r"central de atendimento", ""),
        (r"(?:[Ll]eitura|[Ee]ncontrar|[Ss]ilenciosa|[Cc]ombinada) na |[Cc]omputador da ", r"biblioteca", ""),
        (_DT_A, r"biblioteca", r"(?= fecha)"),
    ]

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
        # A cor do Character; se faltar contraste sobre o fundo, sobe só a
        # claridade, no mesmo matiz.
        chave = (cor, fundo)
        if chave not in _destaque_cores:
            h, l, s = _destaque_colorsys.rgb_to_hls(*Color(cor).rgb)
            nova = cor
            while destaque_contraste(nova, fundo) < DESTAQUE_CONTRASTE and l < 1.0:
                l = min(1.0, l + 0.01)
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
        return sorted(rv)

    def destaque_tokens(tokens, fundo):
        # Procura no texto corrido (sem tags), para o contexto atravessar um
        # {w} ou {i}, e abre a cor dentro de cada pedaço de texto.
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

    _DESTAQUE_LUGARES_RE = [
        _destaque_re.compile(r"(?<!\w)(?:" + antes + r")(?<![\w-])(?P<l>" + lugar + r")(?!-?\w)" + depois)
        for antes, lugar, depois in DESTAQUE_LUGARES]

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
