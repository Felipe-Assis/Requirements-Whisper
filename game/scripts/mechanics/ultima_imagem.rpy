# A última imagem da semana (P10 e P16): um objeto na frente do lugar desfocado, com uma pergunta em aberto.
# Só entra o que a história já contou. O leitor de tela lê o texto de cada peça; nas imagens prontas, o alt,
# que fica na Image porque o Transform o perde ao ser duplicado.
#     call fecha_semana("st_3") from _fecha_...
#     "Fim da Semana 3..."
#     hide ultima_imagem
#     with dissolve
init python:
    ULTIMAS = {
        "sa_1": "images/bg/profundidade/quarto_noite_mesa.webp",
        "sa_2": "images/bg/profundidade/quarto_noite_mesa.webp",
        "sa_3": "images/bg/profundidade/quarto_noite_mesa.webp",
        "sa_4": "images/bg/profundidade/escritorio_noite_bancada.webp",
        "sa_5": "images/bg/profundidade/quarto_noite_mesa.webp",
        "sa_6": "images/bg/profundidade/quarto_noite_mesa.webp",
        "sa_7": "images/bg/profundidade/escritorio_noite_bancada.webp",
        "st_1": "images/bg/profundidade/quarto_noite_mesa.webp",
        "st_2": "images/bg/profundidade/quarto_noite_mesa.webp",
        "st_3": "images/planos/startup_mesa_noite_fundo.webp",
        "st_4": "images/planos/startup_mesa_noite_fundo.webp",
        "st_5": "images/bg/profundidade/quarto_noite_mesa.webp",
        "st_6": "images/planos/startup_janela_fundo.webp",  # sexta, 15h50
        "st_7": "images/planos/startup_mesa_noite_fundo.webp",
        "co_1": "images/bg/compasso_escritorio_noite.png",
        "co_2": "images/bg/compasso_escritorio_noite.png",
        "co_3": "images/bg/compasso_escritorio_noite.png",
        "co_4": "images/bg/compasso_escritorio_noite.png",
        "co_5": "images/bg/compasso_escritorio_noite.png",
        "co_6": "images/bg/compasso_escritorio_noite.png",
        "co_7": "images/bg/compasso_escritorio_noite.png",
    }
    ULTIMA_TINTA, ULTIMA_FRACA = "#35434a", "#53606966"

    def _ultima_papel(titulo, linhas, w=600, h=590, tam=38, passo=82, margem=78):
        """Folha com título e linhas pautadas: (esquerda, direita). None deixa a linha em branco."""
        largura = w - margem - 46
        partes = [(0, 0), letreiro_suporte("folha", w, h),
                  (margem, 34), letreiro_texto(titulo, largura, 64, 46, ULTIMA_TINTA, centro=False)]
        for i, (a, b) in enumerate(linhas):
            y = 122 + i * passo
            meia = largura // 2
            if b is None and a:
                partes += [(margem, y), letreiro_texto(a, largura, passo - 18, tam, ULTIMA_TINTA, centro=False)]
            elif a:
                partes += [(margem, y), letreiro_texto(a, meia, passo - 18, tam, ULTIMA_TINTA, centro=False),
                           (margem + meia, y), Fixed(letreiro_texto(b, meia, passo - 18, tam, ULTIMA_TINTA), xysize=(meia, passo - 18))]
            partes += [(margem, y + passo - 14), Solid(ULTIMA_FRACA, xysize=(largura, 3))]
        return Composite((w, h), *partes)

    def _ultima_caneca(tam, faixa=None):
        """A caneca de Jorge tem uma faixa azul. A de Otávio é esmaltada, com a borda azul."""
        arte = "images/evolucao/portfolio/caneca.webp"
        y, h = (int(tam * .45), int(tam * .11)) if faixa else (int(tam * .165), int(tam * .035))
        x0, x1 = int(tam * .172), int(tam * .698)
        tinta = Composite((tam, tam), (x0, y), Solid("#3f6f9f", xysize=(x1 - x0, h)))
        base = Transform(arte, xysize=(tam, tam), fit="contain")
        lascas = [(int(tam * .3), y), Solid("#5b5750", xysize=(int(tam * .035), int(tam * .02))),
                  (int(tam * .55), y), Solid("#5b5750", xysize=(int(tam * .022), int(tam * .03)))]
        return Composite((tam, tam), (0, 0), base, (0, 0), tinta, *lascas)

    def _ultima_app(titulo, linhas, tam, largura=600):
        def linha(a, b):
            return Window(HBox(Text(a, style="st_app_texto", size=tam), Text(b, style="st_app_texto", size=tam, xalign=1.0), xfill=True),
                style="miudo_cartao", xfill=True, yminimum=0)
        topo = Window(Text(__("GranaGo"), style="miudo_marca", size=tam + 4), style="miudo_cabecalho", xfill=True, padding=(26, 14))
        corpo = Window(VBox(Text(titulo, style="st_app_titulo", size=tam + 8), *[linha(a, b) for a, b in linhas], spacing=14),
            style="miudo_documento", xfill=True, yminimum=0)
        return Fixed(VBox(topo, corpo), xsize=largura, yfit=True)

    def _ultima_quadro(tam):
        def cartao(texto, fraco=None):
            dentro = [Text(texto, style="miudo_texto", size=tam)]
            if fraco:
                dentro.append(Text(fraco, style="miudo_meta", size=tam - 2, bold=True))
            return Window(VBox(*dentro, spacing=6), style="miudo_cartao", xfill=True, yminimum=0)
        def coluna(nome, *cartoes):
            return Window(VBox(Text(nome, style="miudo_titulo", size=tam + 4), *cartoes, spacing=12),
                style="empty", background=Solid("#ece6fa"), padding=(16, 14), xsize=330, ysize=540)
        return HBox(
            coluna(__("A fazer"), cartao(__("Teste de carga"), __("Sem responsável"))),
            coluna(__("Fazendo")),
            coluna(__("Revisão"), cartao(__("Excluir gasto com confirmação")), cartao(__("Total recalculado")), cartao(__("Gasto duplicado no offline"))),
            spacing=14)

    def _ultima_loja(tam):
        selo = Window(Text(__("Em análise"), style="miudo_texto", size=tam + 4, bold=True, color="#5a3a00"),
            style="empty", background=Solid("#ffe08a"), padding=(24, 12))
        return Window(VBox(Text(__("GranaGo"), style="miudo_titulo", size=tam + 26), Text(__("Versão 1.0"), style="miudo_texto", size=tam + 4),
                selo, Text(__("Enviada para as lojas. Ainda não dá para baixar."), style="miudo_meta", size=tam), spacing=24),
            style="miudo_documento", xsize=760, yminimum=0, padding=(48, 42))

    def _ultima_memoria(tam):
        """Três dias de memória: sobe devagar e cai às 3h."""
        w, h = 960, 540
        partes = [(0, 0), Solid("#12202b", xysize=(w, h)),
                  (40, 26), Text(__("Memória do servidor de testes"), size=tam + 4, color="#ffffff", bold=True),
                  (40, 440), Solid("#6f8593", xysize=(880, 3))]
        for i in range(110):
            alto = 60 + int(((i + 26) % 36) / 35.0 * 250)
            partes += [(40 + i * 8, 440 - alto), Solid("#4fb3a5", xysize=(7, alto))]
        for i in (10, 46, 82):
            partes += [(38 + i * 8, 110), Solid("#ffd166", xysize=(3, 330)), (16 + i * 8, 456), Text(__("3h"), size=tam + 4, color="#ffd166", bold=True)]
        return Composite((w, h), *partes)

    def _ultima_desenho(tam):
        """O sistema novo de Kauã na tela: caixas demais e setas para todo lado."""
        partes = [(0, 0), Transform("images/items/notebook_aberto.png", xysize=(900, 900), fit="contain"), (134, 152), Solid("#17232c", xysize=(632, 336))]
        cores = ("#ff9f68", "#7de2d1", "#ffd166", "#b9a3ff")
        for lin in range(3):
            for col in range(5):
                x, y = 156 + col * 122, 176 + lin * 106
                partes += [(x, y), Solid(cores[(lin * 2 + col) % 4], xysize=(86, 58)), (x + 12, y + 18), Solid("#17232c", xysize=(62, 6)), (x + 12, y + 34), Solid("#17232c", xysize=(40, 6))]
                if col < 4:
                    partes += [(x + 86, y + 27), Solid("#e8eef2", xysize=(28, 4)), (x + 108, y + 21), Solid("#e8eef2", xysize=(8, 16))]
                if lin < 2 and (col + lin) % 2 == 0:
                    partes += [(x + 41, y + 58), Solid("#e8eef2", xysize=(4, 38)), (x + 35, y + 90), Solid("#e8eef2", xysize=(16, 8))]
        return Composite((900, 900), *partes)

    def _ultima_rfc(tam):
        def linha(texto, feito):
            marca = rw_icone("visto", "#2e6a4e", 34) if feito else Solid("#a85532", xysize=(230, 4), yalign=.8)
            return HBox(Text(texto, style="compasso_texto", size=tam, xsize=440), marca, spacing=20)
        feitos = (_("O que muda"), _("Impacto"), _("Janela de sábado"), _("Testes de regressão"), _("Plano de volta"))
        return Fixed(VBox(Window(Text(__("Compasso"), style="compasso_marca", size=tam + 2), style="compasso_cabecalho", xfill=True, padding=(30, 14)),
                Window(VBox(Text(__("RFC"), style="compasso_titulo", size=tam + 14), *[linha(__(t), True) for t in feitos] + [linha(__("Aprovação do CAB"), False)], spacing=16),
                    style="compasso_documento", xfill=True, yminimum=0)), xsize=780, yfit=True)

    def _ultima_mensagem():
        tam = 36 if texto_maior_ativo() else 30
        return Window(VBox(
            Text(NOME_DOUTORA_2, size=tam - 4, bold=True, color="#1f5f8b"),
            Text(__("Descobri um jeito de fazer os resumos do grupo bem mais rápido! Segunda eu conto 🙂"), size=tam, color="#16212b"),
            spacing=10), style="empty", background=Solid("#f4f8fb"), padding=(34, 28), xsize=860)

    def _ultima_conteudo(nome):
        """Peças e posições (x, y do centro)."""
        tam = 32 if texto_maior_ativo() else 27
        if nome == "sa_1":
            return [(_ultima_papel(__("Entrevista"), [("%d." % n, None) for n in range(1, 5)], h=560, passo=100), 960, 325)]
        if nome == "sa_2":
            folha = _ultima_papel(__("Plantão"), [(__("Histórico perdido"), None), (__("Salvar automaticamente"), None),
                ("", None), ("", None)], w=780)
            marcador = Solid("#bb4c40", xysize=(48, 130))
            return [(folha, 960, 330), (marcador, 1240, 88)]
        if nome == "sa_3":
            folha = _ultima_papel(__("Fagerström"), [(__("Pontuação"), __("Resultado")), ("11", __("Recusar"))], h=420, passo=104)
            return [(folha, 910, 330), (Transform("images/items/caneta.png", zoom=.22), 1260, 446)]
        if nome == "sa_4":
            bolo = Image("images/frente/escritorio_festa_bolo.webp", alt=__("O bolo de aniversário entre os balões e o cartão da equipe."))
            # A borda cortada encosta à direita e as velas ficam fora da coluna dos avisos.
            return [(Transform(bolo, xzoom=-.7, yzoom=.7), 1248, 384)]
        if nome == "sa_5":
            return [(_ultima_mensagem(), 960, 330)]
        if nome == "sa_6":
            ficha = Image("images/artifacts/cadastro_screen.png", alt=__("ByeByeFumo aberto no formulário de cadastro de pacientes."))
            return [(Transform(ficha, xysize=(1100, 590), fit="contain"), 988, 325)]
        if nome == "sa_7":
            return [(_ultima_memoria(tam), 960, 330)]
        if nome == "st_1":
            return [(_ultima_app(__("Lançamentos de hoje"), [(__("Lanche · 19h40"), __("R$ 7,00"))] * 2, tam, 640), 960, 330)]
        if nome == "st_2":
            dia = [(__("Almoço"), __("R$ 20,00")), (__("Ônibus"), __("R$ 4,30")), (__("Xerox"), __("R$ 3,00"))]
            return [(_ultima_papel(__("Caderno da {nome}").format(nome=__(NOME_ST_ESTUDANTE)), dia, w=520, h=560, passo=100), 700, 330),
                    (_ultima_app(__("Lançamentos"), dia[:1] + dia, tam, 500), 1250, 330)]
        if nome == "st_3":
            return [(_ultima_papel(__("Registros do servidor"), [(__("19h40 · Lanche"), __("R$ 7,00")), (__("19h40"), "")], w=760, h=590, passo=120), 940, 325),
                    (_ultima_caneca(420), 1060, 470)]
        if nome == "st_4":
            return [(Transform(Image("images/artifacts/st_painel_metricas.png", alt=__("Painel do GranaGo: 1.000 cadastros e 22% de retenção em 30 dias.")),
                xysize=(1100, 590), fit="contain"), 960, 325)]
        if nome == "st_5":
            def slide(titulo, tamanho):
                return Fixed(Solid("#f4efff"), Solid("#5836ad", ysize=14),
                    Text(titulo, style="miudo_titulo", size=tamanho, color="#462689", align=(.5, .5)),
                    xysize=(tamanho * 14, tamanho * 8))
            return [(slide(__("Downloads"), tam), 710, 390), (slide(__("Retenção semanal"), tam + 25), 1370, 320)]
        if nome == "st_6":
            return [(_ultima_quadro(tam), 960, 325)]
        if nome == "st_7":
            return [(_ultima_loja(tam), 960, 325)]
        if nome == "co_1":
            return [(Transform(Image("images/artifacts/co_sgc_legado.png", alt=__("Tela do SGC: chamado 48213, Resolvido, com a solução em branco.")),
                xysize=(1100, 590), fit="contain"), 960, 325)]
        if nome == "co_2":
            nota = Composite((640, 590), (0, 0), letreiro_suporte("nota", 640, 590), *[p for i, t in enumerate((
                    _("Manhã: com o grupo de rede"), _("Tarde: em análise"), _("Outro dia: já resolvido"), _("Como resolveram?")))
                for p in ((50, 50 + i * 120), letreiro_texto(__(t), 540, 90, 42, "#8a2f1d" if i == 3 else "#4a3d12", centro=False))])
            return [(nota, 960, 325)]
        if nome == "co_3":
            return [(_ultima_desenho(tam), 960, 400)]
        if nome == "co_4":
            risco = Composite((400, 60), (0, 24), Solid("#53606999", xysize=(330, 14)))
            folha = Composite((640, 590), (0, 0), _ultima_papel(__("Rotinas noturnas"), [("", None)] * 5, w=640),
                *[p for i in (0, 2) for p in ((82, 126 + i * 82), risco)])
            return [(folha, 800, 325), (_ultima_caneca(470, faixa=True), 1290, 400)]
        if nome == "co_5":
            return [(_ultima_rfc(tam), 960, 325)]
        if nome == "co_6":
            return [(_ultima_papel(__("Testes do Compasso"), [(__("Três espaços"), __("Recusado")),
                (__("Perfil errado"), "?")], w=780, h=420, passo=104, margem=108), 960, 330)]
        if nome == "co_7":
            nomes = [__(NOME_CO_MENTORA), __(NOME_CO_LEGADO), __(NOME_CO_QUALIDADE), __(NOME_CO_DEV), player_name]
            return [(_ultima_papel(__("Janela de mudança"), [(__("Sexta, 23h30"), None)] + [(n, None) for n in nomes], w=700, h=610, passo=76), 960, 325)]

    def ultima_lugar(nome):
        """O fundo segue a hora em que a semana acabou."""
        lugar = ULTIMAS[nome]
        if nome == "sa_6" and time_period() != "noite":
            return "images/bg/planos/quarto_manha.webp"
        if sol_baixo():
            poente = lugar.replace("_noite.png", "_poente.webp")
            if poente != lugar and renpy.loadable(poente):
                return poente
        tarde = lugar.replace("_noite", "_tarde")
        return tarde if time_period() != "noite" and renpy.loadable(tarde) else lugar

    def _ultima_imagem(st, at, nome):
        fundo = Transform(ultima_lugar(nome), xysize=(1920, 1080), fit="cover", blur=22, matrixcolor=BrightnessMatrix(-.18))
        return Fixed(fundo, *[Transform(d, anchor=(.5, .5), pos=(x, y)) for d, x, y in _ultima_conteudo(nome)], xysize=(1920, 1080)), None

    for _nome in ULTIMAS:
        renpy.image("ultima_imagem " + _nome, DynamicDisplayable(_ultima_imagem, _nome))
    del _nome

# O fechamento é o mesmo nas três rotas e nas oito semanas: preto (ou a última imagem), silêncio, e o texto.
label fecha_semana(imagem=None):
    $ rw_audio_fim_do_dia()
    scene black
    if imagem:
        $ renpy.show("ultima_imagem " + imagem)
    with fade
    window hide
    pause 1.2
    window show
    return
