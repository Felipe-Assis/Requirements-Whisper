# Print com o dedo (H09): o defeito aparece no aplicativo da empresa, a pessoa risca a captura e manda
# no grupo. Nenhuma marca é errada: quem responde pergunta pelo pedaço riscado. Na semana 6 o print
# volta na conversa, ao lado da versão corrigida.

# {"rota", "linhas", "riscos", "area"} do print mandado nesta partida. O desenho vem daqui; a conversa só guarda a chave.
# linhas: os gastos que estavam na tela na hora, no GranaGo; None nos outros dois.
default print_equipe = None
# O mesmo, enquanto a pessoa risca. Fica no store para reabrir igual depois de carregar (print_botao).
default print_rascunho = None

define PRINT_TAM = (1000, 720)
# areas: id -> (como se chama, retângulo, quem responde, o que diz). texto: o que vai junto do print.
# volta: o que a mesma pessoa escreve na semana 6.
define PRINTS = {
    "startup": {"semanas": (2, 5), "texto": _("O biscoito entrou duas vezes. Risquei onde eu vi."),
        "areas": (
            ("total", _("O total"), (220, 90, 560, 130), "st_qualidade", _("Quanto você esperava ver?")),
            ("repetido", _("Os dois biscoitos"), (220, 330, 560, 190), "st_mobile", _("Os dois de sete reais, um embaixo do outro. Você tocou duas vezes em Salvar?")),
            ("botao", _("O botão de lançar"), (220, 590, 560, 90), "st_mentora", _("Ele não mostrou que salvou, né?"))),
        "volta": _("Lembra disso aqui? Na cópia de teste ele já entra uma vez só.")},
    "saude": {"semanas": (2, 5), "texto": _("A conexão caiu e a ficha voltou em branco. Risquei onde eu vi."),
        "areas": (
            ("aviso", _("O aviso de baixo"), (0, 630, 1000, 90), "developer_test", _("Quando esse aviso aparece, ainda dá tempo de salvar ou a ficha já sumiu?")),
            ("campos", _("Os campos vazios"), (30, 140, 940, 330), "developer_requirements", _("Quanto a médica já tinha escrito ali?")),
            ("botao", _("O botão Salvar"), (30, 500, 250, 90), "developer_quality", _("Ninguém chegou a tocar em Salvar, né? E não apareceu aviso nenhum de que a pessoa ia perder o que já tinha preenchido."))),
        "volta": _("Lembra disso aqui? Na cópia nova a ficha volta de onde parou.")},
    "corporativo": {"semanas": (2, 5), "texto": _("O 48213 aparece como resolvido, mas não dá pra saber o que fizeram. Risquei onde eu vi."),
        "areas": (
            ("situacao", _("A situação"), (30, 240, 460, 110), "co_qualidade", _("Resolvido por quem, e com base em quê?")),
            ("solucao", _("A solução em branco"), (30, 380, 940, 200), "co_legado", _("Esse campo aceita três espaços. Sempre aceitou.")),
            ("atendente", _("O atendente"), (510, 240, 460, 110), "co_dev", _("Ninguém assinou? Aí não dá nem pra perguntar."))),
        "volta": _("Lembra disso aqui? No Compasso, sem a solução ele não fecha.")},
}

init python:
    import math
    import pygame

    class PrintRiscos(renpy.Displayable):
        """Os traços por cima da captura. Com ao_soltar, também recebe o mouse ou o dedo."""
        def __init__(self, riscos, ao_soltar=None, **propriedades):
            super(PrintRiscos, self).__init__(**propriedades)
            self.riscos, self.ao_soltar, self.atual = riscos, ao_soltar, None

        def render(self, largura, altura, st, at):
            r = renpy.Render(*PRINT_TAM)
            tela = r.canvas()
            for risco in self.riscos + ([self.atual] if self.atual else []):
                for a, b in zip(risco, risco[1:]):
                    tela.line("#ffffff", a, b, 15)
                for a, b in zip(risco, risco[1:]):
                    tela.line("#d6202f", a, b, 9)
            return r

        def event(self, ev, x, y, st):
            if not self.ao_soltar:
                return None
            x, y = int(x), int(y)
            dentro = 0 <= x < PRINT_TAM[0] and 0 <= y < PRINT_TAM[1]
            if renpy.map_event(ev, "mousedown_1") and dentro:
                self.atual = [(x, y)]
            elif self.atual and ev.type == pygame.MOUSEMOTION:
                if math.hypot(x - self.atual[-1][0], y - self.atual[-1][1]) >= 6:
                    self.atual.append((min(max(x, 0), PRINT_TAM[0]), min(max(y, 0), PRINT_TAM[1])))
                    renpy.redraw(self, 0)
            elif self.atual and renpy.map_event(ev, "mouseup_1"):
                risco, self.atual = self.atual, None
                # Um toque sem arrastar vira um pontinho, e também vale.
                self.ao_soltar(risco if len(risco) > 1 else [risco[0], (risco[0][0] + 12, risco[0][1])])
            else:
                return None
            raise renpy.IgnoreEvent()

    # Quantos gastos cabem na captura; os que sobram viram "mais N", e o total conta todos.
    PRINT_LINHAS = 6

    def print_repetido(linha):
        return linha["id"].startswith("LA-")

    def print_passo(linhas):
        return min(95, 340 // min(max(len(linhas), 1), PRINT_LINHAS + 1))

    def print_areas(rota, linhas=None):
        """As áreas desta captura: a dos biscoitos acompanha o lugar deles na lista."""
        saida = []
        for aid, nome, ret, quem, texto in PRINTS[rota]["areas"]:
            onde = [i for i, l in enumerate(linhas or ()) if print_repetido(l)]
            if aid == "repetido" and onde:
                passo = print_passo(linhas)
                ret = (220, 240 + onde[0] * passo - 5, 560, (onde[-1] - onde[0] + 1) * passo)
            saida.append((aid, nome, ret, quem, texto))
        return saida

    def print_area(rota, risco, linhas=None):
        """O pedaço mais perto do meio do risco: ninguém precisa acertar o lugar."""
        x, y = (sum(p[i] for p in risco) / float(len(risco)) for i in (0, 1))
        def longe(area):
            ax, ay, w, h = area[2]
            return math.hypot(max(ax - x, 0, x - ax - w), max(ay - y, 0, y - ay - h))
        return min(print_areas(rota, linhas), key=longe)[0]

    def print_volta_area(rota, area, linhas=None):
        """O contorno que os botões desenham, para quem não usa mouse nem dedo."""
        x, y, w, h = next(a[2] for a in print_areas(rota, linhas) if a[0] == area)
        ponto = lambda i: (int(x + w / 2 + (w / 2 - 14) * math.cos(i * math.pi / 24)), int(y + h / 2 + (h / 2 - 8) * math.sin(i * math.pi / 24)))
        return [ponto(i) for i in range(49)]

    def print_sem_repetir(linhas):
        """Os mesmos gastos, sem a segunda vez do biscoito."""
        repetidos = [l["id"] for l in linhas if print_repetido(l)][1:]
        return [l for l in linhas if l["id"] not in repetidos]

    def print_captura(rota, linhas=None, depois=False):
        """O aplicativo como estava na hora, ou como ficou na cópia da semana 6."""
        partes = []
        def caixa(x, y, w, h, cor, borda=None):
            partes.extend([(x, y), Solid(cor, xysize=(w, h))])
            if borda:
                partes.extend([(x, y + h - 2), Solid(borda, xysize=(w, 2))])
        fonte = gui.sgc_text_font if rota == "corporativo" and not depois else gui.aparelho_text_font
        def texto(x, y, t, tam=28, cor="#1c2733", negrito=False, larg=900):
            partes.extend([(x, y), Text(__(t), size=tam, color=cor, bold=negrito, xmaximum=larg, substitute=False, font=fonte)])
        if rota == "startup":
            linhas = linhas or st_amostra_granago("duplicado")
            if depois:
                linhas = print_sem_repetir(linhas)
            passo = print_passo(linhas)
            caixa(200, 0, 600, 720, "#f7f5ff")
            caixa(200, 0, 600, 64, "#5b3bc4")
            texto(224, 14, "GranaGo", 30, "#ffffff", True)
            caixa(220, 90, 560, 130, "#c9f27a")
            texto(244, 102, _("Total do mês"), 26)
            texto(244, 138, app_st_dinheiro(sum(l["valor"] for l in linhas)), 48, negrito=True)
            for i, l in enumerate(linhas[:PRINT_LINHAS]):
                y = 240 + i * passo
                caixa(220, y, 560, passo - 10, "#ffffff", "#c9f27a")
                texto(244, y + (passo - 10) // 2 - 18, l["nome"], 30 if passo > 60 else 26)
                texto(610, y + (passo - 10) // 2 - 18, app_st_dinheiro(l["valor"]), 30 if passo > 60 else 26, negrito=True)
            if len(linhas) > PRINT_LINHAS:
                texto(244, 240 + PRINT_LINHAS * passo, __("e mais {n}").format(n=len(linhas) - PRINT_LINHAS), 26)
            caixa(220, 590, 560, 90, "#5b3bc4")
            texto(400, 616, _("Lançar gasto"), 30, "#ffffff", True)
        elif rota == "saude":
            ficha = rw_fase_produto("saude", 6)["ficha"]
            caixa(0, 0, 1000, 720, "#eef1f4")
            caixa(0, 0, 1000, 64, "#1b3f86" if depois else "#4c6076")
            texto(24, 14, _("ByeByeFumo, cópia de teste") if depois else _("Cadastro de pacientes"), 30, "#ffffff", True)
            for i, campo in enumerate(("nome", "mae", "nascimento", "cigarros")):
                x, y = 30 + i % 2 * 480, 140 + i // 2 * 170
                texto(x, y, APP_SA_CAMPOS[campo][0], 24, "#46566e")
                caixa(x, y + 36, 460, 100, "#ffffff", "#6c7a8c")
                texto(x + 18, y + 64, app_sa_valor(ficha, campo) if depois else " ", 28, larg=430)
            caixa(30, 500, 250, 90, "#2563eb" if depois else "#bcc5cf")
            texto(105, 526, _("Salvar"), 30, "#ffffff" if depois else "#1c2733", True)
            caixa(0, 630, 1000, 90, "#d6e4fb" if depois else "#fff3cd")
            texto(24, 656, _("A ficha voltou como estava.") if depois else _("A conexão caiu. A ficha está em branco."), 28, negrito=True)
        else:
            vpn = rw_fase_produto("corporativo", 6 if depois else 1)["vpn"]
            caixa(0, 0, 1000, 720, "#f4f1f4" if depois else "#d9d9d9")
            caixa(0, 0, 1000, 64, "#42283f" if depois else "#2f649f")
            texto(24, 14, _("Compasso, cópia de teste") if depois else _("SGC, Sistema de Gestão de Chamados"), 30, "#ffffff", True)
            texto(30, 100, _("Chamado 48213"), 36, negrito=True)
            for x, rotulo, valor in ((30, _("Situação"), vpn["estado"]), (510, _("Atendente"), vpn["atendente"] or "—")):
                caixa(x, 240, 460, 110, "#ffffff", "#6c6c6c")
                texto(x + 18, 250, rotulo, 24, "#4b5160")
                texto(x + 18, 290, valor, 32, negrito=True, larg=430)
            caixa(30, 380, 940, 200, "#ffffff", "#6c6c6c")
            texto(48, 390, _("Solução"), 24, "#4b5160")
            if depois:
                texto(48, 440, _("Escreva o que foi feito para poder resolver."), 30, "#8f1d2c", True)
        return Composite(PRINT_TAM, *partes)

    def print_imagem(chave, largura, altura):
        """chave: "print:antes" ou "print:depois" (os dois, lado a lado), como fica na conversa."""
        p = store.print_equipe
        antes = Fixed(print_captura(p["rota"], p["linhas"]), PrintRiscos(p["riscos"]), xysize=PRINT_TAM)
        if chave == "print:antes":
            return Transform(antes, xysize=(largura, altura), fit="contain")
        meia = largura // 2 - 4
        return Fixed(Transform(antes, xysize=(meia, altura), fit="contain", yalign=.5),
                     Transform(print_captura(p["rota"], p["linhas"], True), xysize=(meia, altura), fit="contain", align=(1.0, .5)), xysize=(largura, altura))

    def print_pode(vista):
        """O defeito está na tela, a história já passou por ele e ainda não foi corrigido."""
        rota, uso = vista["rota"], vista["uso"]
        de, ate = PRINTS[rota]["semanas"]
        if store.print_equipe or not de <= agenda_semana_visivel() <= ate:
            return False
        if rota == "startup":
            return vista["lado"]["id"] == "beta" and uso["tela"] == "lista" and len([l for l in uso["linhas"] if print_repetido(l)]) > 1
        if rota == "saude":
            return vista["lado"]["id"] == "antigo" and uso["aviso"] == "em_branco"
        return vista["lado"]["id"] == "sgc" and uso["onde"]["sgc"]["numero"] == "48213"

    def print_resposta(rota, area):
        return next((a[3], a[4]) for a in PRINTS[rota]["areas"] if a[0] == area)

    def print_novo(rota, linhas=None):
        return {"rota": rota, "linhas": [dict(l) for l in linhas] if linhas else None, "riscos": [], "area": None, "enviado": False}

    def print_abrir(rota, linhas=None):
        """Congela o que está na tela: o que se lançar depois não muda o print."""
        store.print_rascunho = print_novo(rota, linhas)

    def print_tirar(vista):
        """True fecha o aplicativo: aberto pela mochila ou pelo notebook, o print continua na história."""
        rota, celular = vista["rota"], vista["aparelho"] == "celular"
        linhas = vista["uso"]["linhas"] if rota == "startup" else None
        # O nome de quem abriu o aplicativo está no parâmetro de celular_abrir ou de notebook_app.
        if historia_pedir("print_na_historia", vista["aparelho"], store.cel_app if celular else store.app, linhas):
            return True
        ui_manter_tela(print_abrir, rota, linhas)
        renpy.show_screen("print_riscado")
        renpy.restart_interaction()

    def print_mudar(**dados):
        store.print_rascunho = dict(store.print_rascunho, **dados)

    def print_marcar(area):
        p = store.print_rascunho
        print_mudar(area=area, riscos=[print_volta_area(p["rota"], area, p["linhas"])])

    def print_fechar():
        store.print_rascunho = None

    def print_mandar():
        p = store.print_rascunho
        if store.print_equipe or not p or not p["riscos"]:
            return
        rota, area = p["rota"], p["area"]
        store.print_equipe = {k: p[k] for k in ("rota", "linhas", "riscos", "area")}
        print_mudar(enviado=True)
        quem, resposta = print_resposta(rota, area)
        conversa_entregar("grupo_" + rota, "print", "user", __(PRINTS[rota]["texto"]), foto="print:antes")
        conversa_entregar("grupo_" + rota, "print:2", quem, __(resposta))

    def print_voltar():
        """Semana 6: o print de novo, ao lado da cópia corrigida. Quem não mandou nada não recebe nada."""
        p = store.print_equipe
        if p and p["rota"] == current_route():
            conversa_entregar("grupo_" + p["rota"], "print:volta", print_resposta(p["rota"], p["area"])[0],
                              __(PRINTS[p["rota"]]["volta"]), foto="print:depois")

# O aplicativo abre de novo, agora na história, com o print por cima (print_botao). Fechado, a fala volta.
label print_na_historia(aparelho, qual, linhas):
    $ print_abrir(current_route(), linhas)
    if aparelho == "celular":
        call celular_abrir(qual) from _print_no_celular
    else:
        call notebook_app(qual, cel_app_screen(qual)) from _print_no_notebook
    $ print_fechar()
    return

screen print_botao(vista, tam):
    if print_rascunho and print_rascunho["rota"] == vista["rota"]:
        # Carregou o jogo no meio do risco: o aplicativo volta, e o print volta por cima dele.
        if not renpy.get_screen("print_riscado"):
            timer 0.05 action Show("print_riscado")
    elif print_pode(vista):
        textbutton _("Tirar print"):
            style "app_chip"
            text_size tam
            id "print_tirar"
            pos ((48, 976) if vista["aparelho"] == "celular" else (176, 976))
            action Function(print_tirar, vista)

screen print_riscado():
    modal True
    zorder 125
    # Fechar limpa o rascunho antes de a tela sair: ela continua desenhando o último.
    default ultimo = print_novo(current_route())
    $ ultimo = print_rascunho or ultimo
    $ rota, linhas, riscos, area, enviado = [ultimo[k] for k in ("rota", "linhas", "riscos", "area", "enviado")]
    $ fechar = [Function(ui_manter_tela, print_fechar), Hide("print_riscado")]
    $ tam = 32 if texto_maior_ativo() else 27
    $ areas = PRINTS[rota]["areas"]
    $ nome_area = next((a[1] for a in areas if a[0] == area), None)
    use notebook_moldura(__("Print para a equipe"), APP_CORES[rota]["cor"], sub=papo_nome("grupo_" + rota), fundo=Solid("#1b232b"), voltar=_("Fechar"), voltar_acao=fechar):
        fixed:
            pos (40, 60)
            xysize PRINT_TAM
            add print_captura(rota, linhas)
            add PrintRiscos(riscos, None if enviado else print_riscar) alt __("Captura do aplicativo. Os botões ao lado também marcam.")
        vbox:
            pos (1080, 60)
            xsize 500
            spacing 16
            if not enviado:
                text _("Risque onde está o problema, com o mouse ou o dedo. Ou escolha aqui:") style "app_painel_texto" size tam xsize 500
                for aid, nome, _r, _q, _t in areas:
                    textbutton nome:
                        style "app_nb_painel_botao"
                        xsize 500
                        text_size tam
                        id ("print_area_" + aid)
                        selected (area == aid)
                        action Function(ui_manter_tela, print_marcar, aid)
                if riscos:
                    text __("Você marcou: {area}").format(area=__(nome_area)) style "app_painel_texto" size tam xsize 500 id "print_marcou" substitute False
                    textbutton _("Mandar no grupo"):
                        style "app_nb_painel_principal"
                        xsize 500
                        text_size tam
                        id "print_mandar"
                        action Function(ui_manter_tela, print_mandar)
                    textbutton _("Apagar o risco"):
                        style "app_nb_painel_botao"
                        xsize 500
                        text_size tam
                        id "print_apagar"
                        action Function(ui_manter_tela, print_mudar, riscos=[], area=None)
                textbutton _("Agora não"):
                    style "app_nb_painel_botao"
                    xsize 500
                    text_size tam
                    id "print_nao"
                    action fechar
            else:
                $ quem, resposta = print_resposta(rota, area)
                text _("O print foi para o grupo.") style "app_painel_texto" size (tam + 4) bold True xsize 500
                hbox:
                    spacing 16
                    add contato_redondo(quem, 84)
                    vbox:
                        xsize 400
                        text im_nome(quem) style "app_painel_texto" size tam bold True substitute False
                        text "“%s”" % __(resposta) style "app_painel_texto" size tam xsize 400 id "print_resposta" substitute False
                textbutton _("Voltar"):
                    style "app_nb_painel_principal"
                    xsize 500
                    text_size tam
                    id "print_fechar"
                    action fechar

init python:
    def print_riscar(risco):
        """Chamado pelo desenho quando o mouse ou o dedo solta."""
        p = store.print_rascunho
        ui_manter_tela(print_mudar, riscos=p["riscos"] + [risco], area=print_area(p["rota"], risco, p["linhas"]))
        renpy.restart_interaction()
