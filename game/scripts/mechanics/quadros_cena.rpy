# Quadros que mudam durante a conversa: a parede de vidro da triagem (st_06)
# e o quadro branco da arquitetura (scene_14). O desenho entra no cenário, em
# perspectiva e atrás dos personagens; o texto legível fica num painel opcional.
# Nada aqui decide ou registra progresso: só lê o estado que as cenas já gravam.

default quadro_cena_id = ""
default quadro_cena_etapa = 0

init python:
    # Colunas pintadas no vidro de startup_coworking_* (1536x1024), da esquerda
    # para a direita. Cada uma fica entre duas juntas, para os cartões não
    # atravessarem os montantes.
    QUADRO_ST06_QUADS = (
        ((52, 272), (99, 291), (99, 487), (52, 492)),
        ((110, 297), (144, 311), (144, 477), (110, 480)),
        ((150, 317), (177, 329), (177, 473), (150, 476)),
        ((185, 334), (207, 344), (207, 470), (185, 472)),
    )
    # Área branca do quadro na parede esquerda de escritorio_interior_*_ocupado.
    QUADRO_S14_QUAD = ((21, 129), (164, 196), (164, 417), (21, 430))

    QUADRO_ST06_COLUNAS = (
        (_("Funcional"), _("Testa executando"), "#f2d65c"),
        (_("Não funcional"), _("Testa medindo"), "#9fd3e6"),
        (_("Restrição"), _("Confere com a regra de fora"), "#f6a6c1"),
        (_("Ideia a validar"), _("Valida com usuários"), "#b9e08c"),
    )
    # (chave, coluna, etapa em que entra, texto, ligação). Só aparece depois
    # da revisão de cada decisão, sempre na coluna adequada.
    QUADRO_ST06_CARTOES = (
        ("excluir", 0, 1, _("Excluir um gasto lançado por engano, com confirmação, e ver o total atualizado"), None),
        ("lista", 1, 2, _("A lista de gastos abre em até 2 s em 95% das vezes, num celular de entrada com 4G"), None),
        ("importar", 3, 3, _("Importar gastos do banco automaticamente"), None),
        ("consentimento", 2, 3, _("Consentimento do Open Finance"), _("Ligado a: importar gastos")),
        ("parceiro", 2, 3, _("Parceiro autorizado"), _("Ligado a: importar gastos")),
        ("lgpd", 2, 3, _("LGPD"), _("Ligado a: importar gastos")),
        ("escuro", 3, 4, _("Modo escuro"), None),
        ("apagar_conta", 0, 4, _("Apagar a conta e os dados"), None),
        ("lojas", 2, 4, _("LGPD e regras das lojas"), _("Ligado a: apagar a conta")),
    )
    # Etapa 5: a foto do fim do dia. O post-it da exclusão ganha um alfinete.
    QUADRO_ST06_FOTO = 5

    def quadro_st06_cartoes(etapa):
        """Cartões visíveis por coluna, com marcação de novo e de fixado."""
        colunas = [[], [], [], []]
        for chave, coluna, entra, texto, ligacao in QUADRO_ST06_CARTOES:
            if etapa >= entra:
                colunas[coluna].append({"chave": chave, "texto": texto, "ligacao": ligacao,
                                        "novo": entra == etapa,
                                        "fixado": chave == "excluir" and etapa >= QUADRO_ST06_FOTO})
        return colunas

    QUADRO_S14_ARQUITETURAS = {
        "monolito": (_("Monolito"), _("Um só aplicativo e um banco."),
            (_("A recepção cadastra a ficha de teste; cadastro e prontuário estão no mesmo aplicativo, então ela passa por uma chamada interna."),
             _("O prontuário grava o atendimento no banco único, e as escalas leem dali.")),
            _("Separar módulos, só quando a carga pedir.")),
        "microsservicos": (_("Microsserviços"), _("Cada módulo é um serviço com o próprio banco."),
            (_("O serviço de cadastro recebe a ficha de teste e a envia pela API ao serviço de prontuário."),
             _("Cada serviço grava no próprio banco; as escalas recebem uma cópia do atendimento.")),
            _("Relatórios sem serviço próprio por enquanto, e o monitoramento ainda a montar.")),
        "hibrido": (_("Híbrido"), _("Um aplicativo principal; as escalas saem como módulo separado."),
            (_("Cadastro e prontuário seguem juntos: a ficha de teste é gravada no banco principal."),
             _("O módulo de escalas recebe o atendimento pela API e calcula à parte.")),
            _("Separar os outros módulos aos poucos, com plano de migração.")),
    }
    QUADRO_S14_ACORDOS = {
        "base_primeiro": _("Integração com o Adeus Cigarro: investigar na próxima rodada, sem data prometida."),
        "investigar_agora": _("Data da primeira entrega: renegociar depois de investigar o Adeus Cigarro."),
    }

    def quadro_s14_resumo(etapa):
        """Lê a arquitetura e o acordo já gravados pela cena."""
        arquitetura = getattr(store, "flag_arquitetura", "")
        if etapa in ("escolha", "acordo") and arquitetura in QUADRO_S14_ARQUITETURAS:
            nome, ideia, passos, depois = QUADRO_S14_ARQUITETURAS[arquitetura]
        else:
            nome, ideia, passos, depois = None, None, (), None
        acordo = getattr(store, "s14_acordo_escopo", "")
        if etapa == "acordo" and acordo in QUADRO_S14_ACORDOS:
            depois = QUADRO_S14_ACORDOS[acordo]
        caixas = 2 if etapa == "inicio" else 4
        return {"arquitetura": arquitetura if nome else "", "nome": nome, "ideia": ideia,
                "passos": passos, "depois": depois, "caixas": caixas}

    # ---- desenho no cenário ----

    def _qc_contorno(w, h, cor, esp):
        return Fixed(Transform(Solid(cor), xysize=(w, esp)), Transform(Solid(cor), xysize=(w, esp), ypos=h - esp),
                     Transform(Solid(cor), xysize=(esp, h)), Transform(Solid(cor), xysize=(esp, h), xpos=w - esp),
                     xysize=(w, h))

    class _QcPercevejo(renpy.Displayable):
        def render(self, width, height, st, at):
            r = renpy.Render(38, 42)
            tela = r.canvas()
            tela.circle("#653920", (20, 23), 18)
            tela.circle("#af3828", (18, 18), 17)
            tela.circle("#f79c74", (13, 12), 5)
            return r

    def _qc_postit(w, h, cor, novo=False, fixado=False):
        if cor == "#9fd3e6":
            cor = "#b9f4ff"
        partes = [letreiro_suporte("nota", w, h, cor)]
        # Traços de caneta na escala da sala. O painel dá a leitura completa.
        for y, largura in ((0.25, 0.62), (0.45, 0.71), (0.65, 0.44)):
            partes.append(Transform(Solid("#45302a90"), xysize=(int(w * largura), max(3, h // 24)),
                                    pos=(int(w * 0.13), int(h * y))))
        if novo:
            partes.append(Transform(_qc_contorno(w + 16, h + 16, "#fff1cb", 6), pos=(-8, -8)))
        if fixado:
            partes.append(Transform(_QcPercevejo(), xalign=0.5, ypos=-10))
        return Fixed(*partes, xysize=(w, h))

    def _qc_st06_coluna(indice, cartoes, lavagem):
        w, h = 240, 1000
        cor = QUADRO_ST06_COLUNAS[indice][2]
        # Vidro limpo por cima dos post-its antigos, sem apagar os montantes.
        partes = [(0, 0), Solid(lavagem, xysize=(w, h)),
                  (20, 26), Solid("#f4f7f6e0", xysize=(170, 16)),
                  (20, 58), Solid("#f4f7f6c0", xysize=(118, 12)),
                  (20, 96), Solid(cor, xysize=(200, 8))]
        y = 130
        for cartao in cartoes:
            partes += [(20, y), _qc_postit(200, 150, cor, cartao["novo"], cartao["fixado"])]
            y += 172
        return Composite((w, h), *partes)

    def _qc_texto(texto, tam, cor="#22406e"):
        return Text(texto, size=tam, color=cor, bold=True)

    def _qc_caixa(x, y, w, h, texto, cor="#22406e", esp=10, destaque=None):
        partes = [(x, y), _qc_contorno(w, h, cor, esp),
                  (x + 26, y + h // 2 - 28), _qc_texto(texto, 46, cor)]
        if destaque:
            partes += [(x - 18, y - 18), _qc_contorno(w + 36, h + 36, "#e07a1f", 8),
                       (x - 34, y - 40), Solid("#e07a1f", xysize=(64, 64)),
                       (x - 16, y - 40), _qc_texto(destaque, 52, "#ffffff")]
        return partes

    def _qc_s14_material(etapa):
        r = quadro_s14_resumo(etapa)
        tinta, verde = "#22406e", "#2f6f4e"
        partes = [(0, 0), Solid("#00000000", xysize=(1200, 900))]
        arq = r["arquitetura"]
        passo = arq and etapa in ("escolha", "acordo")
        partes += _qc_caixa(40, 70, 330, 140, _("Cadastro"), destaque=("1" if passo else None))
        partes += _qc_caixa(430, 70, 330, 140, _("Prontuário"), destaque=("2" if passo else None))
        if r["caixas"] == 4:
            partes += [(378, 100), _qc_texto("→", 80, tinta)]
            partes += _qc_caixa(820, 70, 340, 140, _("Relatórios"))
            partes += [(768, 100), _qc_texto("→", 80, tinta)]
            escalas_cor = verde if arq in ("microsservicos", "hibrido") else tinta
            partes += _qc_caixa(430, 330, 330, 140, _("Escalas"), cor=escalas_cor)
            partes += [(575, 222), _qc_texto("↓", 80, tinta)]
        if arq == "monolito":
            partes += [(15, 40), _qc_contorno(1170, 460, verde, 12),
                       (430, 560), _qc_contorno(330, 110, verde, 10), (470, 575), _qc_texto(_("Banco"), 58, verde)]
        elif arq == "microsservicos":
            for x, y in ((40, 235), (820, 235), (240, 360), (790, 360)):
                partes += [(x, y), _qc_contorno(140, 70, verde, 8), (x + 22, y + 4), _qc_texto(_("BD"), 50, verde)]
        elif arq == "hibrido":
            partes += [(15, 40), _qc_contorno(1170, 200, verde, 12),
                       (40, 300), _qc_contorno(300, 110, verde, 10), (70, 315), _qc_texto(_("Banco"), 58, verde),
                       (800, 360), _qc_contorno(140, 70, verde, 8), (822, 364), _qc_texto(_("BD"), 50, verde)]
        if etapa == "acordo" and getattr(store, "s14_acordo_escopo", "") in QUADRO_S14_ACORDOS:
            partes += [(790, 640), Transform(_qc_postit(360, 200, "#f2d65c", novo=True), rotate=-4)]
        return Composite((1200, 900), *partes)

    def _quadro_cena_dd(st, at, qid, etapa, plano=None):
        # Um save antigo guardou o quadro sem o plano.
        if plano is None:
            plano = plano_nome() or ""
        if qid == "st06":
            # O plano vem de quando o quadro foi mostrado. Visto de perto, o vidro já está limpo.
            quads, tamanho, lavagem = QUADRO_ST06_QUADS, (1536, 1024), "#7a5a4ee6" if plano.endswith("_tarde") else "#5e8592e6"
            if plano in ST_VIDRO_PLANOS:
                quads, tamanho, lavagem = ST_VIDRO_COLUNAS, (1920, 1080), "#0000"
            colunas = quadro_st06_cartoes(etapa)
            partes = []
            for i, quad in enumerate(quads):
                coluna = _qc_st06_coluna(i, colunas[i], lavagem)
                if plano in ST_VIDRO_PLANOS:
                    coluna = st_vidro_coluna(i, coluna)
                if plano.endswith("_tarde"):
                    coluna = Transform(coluna, matrixcolor=TintMatrix("#fff5ed"))
                partes += [(0, 0), localidade_material_projetado(coluna, quad, tamanho)]
            return Composite((1920, 1080), *partes), None
        perto = QUADRO_S14_QUADS.get(plano)
        if perto:
            return localidade_material_projetado(_qc_s14_material(etapa), perto, (1920, 1080)), None
        return localidade_material_projetado(_qc_s14_material(etapa), QUADRO_S14_QUAD), None

    def quadro_cena_mostrar(qid, etapa):
        """Desenha o quadro na etapa dada, atrás de quem já está em cena."""
        store.quadro_cena_id = qid
        store.quadro_cena_etapa = etapa
        atores = [t for t in renpy.get_showing_tags("master") if t not in ("bg", "quadro_cena")]
        # O plano vai junto: no dissolve, o quadro que sai continua no lugar dele.
        renpy.show("quadro_cena", what=DynamicDisplayable(_quadro_cena_dd, qid, etapa, plano_nome() or ""), behind=atores)

    def quadro_cena_visivel():
        return (renpy.showing("quadro_cena") and store.quadro_cena_id in ("st06", "s14")
                and cenario_informacao_visivel()
                and not any(renpy.get_screen(s) for s in ("contacts_screen", "chat_with_backend")))

    config.overlay_screens.append("quadro_cena_overlay")


style quadro_cena_texto:
    color "#ffffff"
    size 22

screen quadro_cena_overlay():
    zorder 3
    default aberto = False
    default visto = None
    if quadro_cena_visivel():
        $ grande = texto_maior_ativo()
        $ marca = (quadro_cena_id, quadro_cena_etapa)
        $ parede = quadro_cena_id == "st06"
        if aberto:
            key "game_menu" action SetScreenVariable("aberto", False)
            $ rotulo = _("Fechar a parede") if parede else _("Fechar o quadro")
        elif visto != marca:
            $ rotulo = _("Ler a parede (novo)") if parede else _("Ler o quadro (novo)")
        else:
            $ rotulo = _("Ler a parede") if parede else _("Ler o quadro")
        textbutton rotulo:
            id "quadro_cena_ler"
            xalign 0.5
            ypos (HUD_TOPO + 12)
            padding (24, 14)
            background Solid("#16252de8")
            hover_background Solid("#31596bee")
            text_size (30 if grande else 26)
            text_color "#ffffff"
            text_hover_color "#ffe3a1"
            text_bold (visto != marca and not aberto)
            action [ToggleScreenVariable("aberto"), SetScreenVariable("visto", marca)]
        if aberto:
            # À direita da coluna de avisos do canto superior esquerdo. O conteúdo
            # tem tamanho fixo por etapa, então cabe sem rolagem acima da fala.
            frame:
                id "quadro_cena_painel"
                xpos 440
                ypos (HUD_TOPO + 84)
                padding (24, 18)
                background Solid("#16252df0")
                if parede:
                    use quadro_st06_painel(quadro_cena_etapa, grande)
                else:
                    use quadro_s14_painel(quadro_cena_etapa, grande)

screen quadro_st06_painel(etapa, grande):
    $ colunas = quadro_st06_cartoes(etapa)
    $ tam = 25 if grande else 21
    hbox:
        spacing 16
        for i, (nome, teste, cor) in enumerate(QUADRO_ST06_COLUNAS):
            vbox:
                xsize 300
                spacing 8
                text __(nome) style "quadro_cena_texto" size (tam + 5) bold True
                text __(teste) style "quadro_cena_texto" size (tam - 2) color "#a9d6ff"
                add Solid(cor, xysize=(300, 6))
                if not colunas[i]:
                    text _("Ainda vazia") style "quadro_cena_texto" size (tam - 2) color "#c7d3d8" italic True
                for cartao in colunas[i]:
                    frame:
                        xsize 300
                        padding (14, 10)
                        background Solid(cor)
                        foreground (_qc_contorno(300, 4, "#ffffff", 4) if cartao["novo"] else None)
                        vbox:
                            spacing 4
                            if cartao["novo"]:
                                text _("Novo") size (tam - 4) color "#28241d" bold True
                            if cartao["fixado"]:
                                text _("Fixado com alfinete na foto") size (tam - 4) color "#7a1715" bold True
                            text __(cartao["texto"]) size tam color "#28241d"
                            if cartao["ligacao"]:
                                text __(cartao["ligacao"]) size (tam - 4) color "#4a3b2a" italic True

screen quadro_s14_painel(etapa, grande):
    $ r = quadro_s14_resumo(etapa)
    $ tam = 26 if grande else 22
    vbox:
        xsize 1080
        spacing 10
        text _("Quadro da arquitetura") style "quadro_cena_texto" size (tam + 6) color "#a9d6ff"
        if not r["nome"]:
            if r["caixas"] == 2:
                text _("Primeiras caixas: cadastro e prontuário. Nenhuma arquitetura escolhida ainda.") style "quadro_cena_texto" size tam
            else:
                text _("Caixas em discussão: cadastro, prontuário, escalas e relatórios, ligados por setas. Nenhuma arquitetura escolhida ainda.") style "quadro_cena_texto" size tam
        else:
            text __("Arquitetura escolhida: {nome}. {ideia}").format(nome=__(r["nome"]), ideia=__(r["ideia"])) style "quadro_cena_texto" size tam bold True
            text _("Percurso da ficha de teste") style "quadro_cena_texto" size tam color "#ffd59a"
            for n, passo in enumerate(r["passos"]):
                text ("%d. %s" % (n + 1, __(passo))) style "quadro_cena_texto" size tam
            text __("Fica para depois: {depois}").format(depois=__(r["depois"])) style "quadro_cena_texto" size tam color "#ffe3a1"
