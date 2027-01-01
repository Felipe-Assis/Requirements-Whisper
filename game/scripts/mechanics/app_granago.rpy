# Moldura comum dos aplicativos das empresas e o GranaGo.
#
# app_empresa(aparelho) escolhe o produto pela rota e termina com Return(). O aparelho é a
# celular_moldura ou a notebook_moldura; aqui ficam o aplicativo e as colunas em volta dele.
# O SGC é outra tela, app_sgc, e só existe no notebook.
# As versões vêm de rw_fase_produto. O que a pessoa faz aqui fica em rw_app_uso e não toca
# na bancada, nas evidências nem nas decisões da rota.

# "rota-momento-lado" -> o que a pessoa deixou naquela versão. Substituir o dicionário
# inteiro a cada toque mantém o voltar e os saves certos.
default rw_app_uso = {}

define APP_CORES = {
    "startup": {"nome": _("GranaGo"), "fundo": "#241b3d", "realce": "#c9f27a", "cor": "#5b3bc4", "papel": "#f7f5ff"},
    "saude": {"nome": _("ByeByeFumo"), "fundo": "#10254b", "realce": "#bcd7ff", "cor": "#1b3f86", "papel": "#f3f6fa"},
    "corporativo": {"nome": _("Compasso"), "fundo": "#2a1a29", "realce": "#f0c3a8", "cor": "#42283f", "papel": "#f4f1f4"},
}
define APP_QUANDO = {1: _("Semanas 1 e 2"), 3: _("Semanas 3 a 5"), 6: _("Semanas 6 e 7"), 8: _("Semana 8")}
define APP_GASTOS = {"cafe": (_("Café"), 500), "lanche": (_("Lanche"), 700), "onibus": (_("Ônibus"), 430)}

init python:
    from copy import deepcopy

    def app_retrato(nome):
        """O autor de cada versão vem pelo nome. A equipe inteira não tem retrato."""
        for pessoa in AMIGOS_DATA.values():
            if pessoa["name"] == nome:
                return pessoa["portrait"]
        return None

    def app_lado(id, rotulo, nome, icone, fase, inicio, dicas, decisao=None):
        """Uma versão que dá para usar: a cópia A, o desenho, o sistema antigo."""
        return dict(id=id, rotulo=rotulo, nome=nome, icone=icone, fase=fase,
                    inicio=inicio, dicas=dicas, decisao=decisao)

    def app_momentos(rota, semana):
        """(momento, última semana dele que já chegou). Nada do que ainda vem aparece."""
        momentos = {}
        for s in range(1, semana + 1):
            momentos[rw_fase_produto(rota, s)["desde"]] = s
        return sorted(momentos.items())

    def app_vista(rota, aparelho, lados_de, momento=None, lado=None):
        """Tudo o que a tela mostra, sem gravar nada."""
        momentos = app_momentos(rota, agenda_semana_visivel())
        momento = momento if momento in dict(momentos) else momentos[-1][0]
        lados = lados_de(aparelho, dict(momentos)[momento])
        atual = next((l for l in lados if l["id"] == lado), lados[0])
        chave = "%s-%s-%s" % (rota, momento, atual["id"])
        if atual["fase"].get("decidida"):
            # O aparelho aberto antes do plantão recebe a versão que a decisão deixou no ar.
            chave += "-" + atual["fase"]["decidida"]
        uso = rw_app_uso.get(chave) or atual["inicio"]
        if atual["id"] == "beta":
            # O gasto repetido pode chegar depois do primeiro toque. O beta não apaga nada.
            uso = dict(uso, linhas=atual["inicio"]["linhas"] + [l for l in uso["linhas"] if l["id"].startswith("NV-")])
        return dict(rota=rota, aparelho=aparelho, momentos=momentos, momento=momento, lados=lados,
                    lado=atual, fase=atual["fase"], chave=chave, uso=uso)

    def app_usar(vista, operar, *args):
        # Uma cena da história pode trazer o próprio "operar" na vista e guardar o uso por conta dela.
        operar = vista.get("operar", operar)
        uso = deepcopy(vista["uso"])
        if operar(uso, vista["fase"], *args):
            store.rw_app_uso = dict(rw_app_uso, **{vista["chave"]: uso})

    def app_recomecar(vista):
        store.rw_app_uso = {k: u for k, u in rw_app_uso.items() if k != vista["chave"]}

    def app_toque(vista, operar, *args):
        return Function(ui_manter_tela, app_usar, vista, operar, *args)

    def app_tracejado(cor, grossura=5):
        """Contorno de desenho: ainda não existe para ninguém usar."""
        def fio(w, h, **lugar):
            deitado = w is None
            pedaco = Fixed(Solid(cor, xysize=((16, grossura) if deitado else (grossura, 16))),
                           xysize=((26, grossura) if deitado else (grossura, 26)))
            return Fixed(Tile(pedaco), xsize=w, ysize=h, **lugar)
        return Fixed(fio(None, grossura), fio(None, grossura, yalign=1.0),
                     fio(grossura, None), fio(grossura, None, xalign=1.0))

    # ---------- GranaGo ----------
    def app_st_inicio(fase, linhas=None):
        return dict(linhas=linhas or fase["linhas"], pendente=None, desfazer=None, patch=fase["patch"],
                    ordem=list(fase["ordem"]), tela="lista", categoria="lanche", sinal=True,
                    fila=0, aberto=None, aviso=None, alvo=None, novos=0)

    def app_st_seu_beta(semana):
        """O beta da loja no seu celular. O biscoito só se repete depois do túnel."""
        fase = rw_fase_produto("startup", 1)
        consertado = semana >= 7
        if consertado:
            fase.update(reenvio_unico=True, autor=NOME_ST_TECHLEAD,
                        mudanca=_("O beta já não repete o gasto quando o sinal volta."),
                        pendencia=_("Ainda não dá para apagar o que entrou errado."))
        linhas = st_amostra_granago("duplicado")
        return app_lado("beta", _("Beta"), _("O beta no seu celular"), "celular", fase,
                        app_st_inicio(fase, linhas if st_viu_duplicado else linhas[:1]),
                        [_("Entre no túnel, lance um gasto e toque duas vezes em Salvar. Depois saia."),
                         _("Toque num gasto e procure como apagar."),
                         _("Confira o total com o que você comprou.")])

    def app_st_lados(aparelho, semana):
        fase = rw_fase_produto("startup", semana)
        beta = app_st_seu_beta(semana)
        if fase["desde"] == 1:
            return [beta]
        ordem = __("Na sua bancada, o que vem primeiro é: {modulo}.").format(
            modulo=__(ST_INTERFACE_MODULOS[fase["ordem"][0]]))
        if fase["desde"] == 3:
            return [app_lado("desenho", _("Desenho"), _("O desenho para a equipe experimentar"), "lapis", fase,
                             app_st_inicio(fase),
                             [_("Toque na lixeira e cancele. Confira o total."),
                              _("Escolha o que aparece primeiro na tela."),
                              _("Tente lançar um gasto. O desenho não chegou lá.")], ordem), beta]
        # Sem a cópia da visita do Rafa, o celular continua com o beta.
        instalado = rw_apps(aparelho, "startup", semana).get("granago")
        if aparelho == "celular" and instalado not in ("teste", "publicado"):
            return [beta]
        if fase["original"]:
            escolha = __("Na bancada, você escolheu a versão {v}.").format(v=fase["original"])
            if fase["versao"] and fase["versao"] != fase["original"]:
                escolha += " " + __("Depois do conserto com o {nome}, vale a {v}.").format(nome=NOME_NPC_ROOMMATE, v=fase["versao"])
        else:
            escolha = None
        dicas = [_("Toque na lixeira de um almoço e cancele. Confira o total."),
                 _("Agora confirme e use Desfazer."),
                 _("Lance um café no túnel com dois toques em Salvar.")]
        if fase["desde"] == 8 and "abrir" not in fase["acoes"]:
            return [app_lado("com", _("1.0"), _("A 1.0, com o botão Excluir desligado"), "mundo", fase, app_st_inicio(fase),
                             [_("Lance um café no túnel com dois toques em Salvar."),
                              _("Procure como apagar um dos almoços."),
                              _("Abra Minha conta, no alto da tela.")], escolha)]
        if fase["desde"] == 8:
            sem = rw_fase_produto("startup", semana, outro_lado=True)
            lados = [app_lado("com", _("Com Excluir"),
                             __("{n} em cada 10, com a versão {v}").format(n=fase["percentual"] // 10, v=fase["versao"]),
                             "mundo", fase, app_st_inicio(fase),
                             dicas[:2] + [_("Abra Minha conta, no alto da tela.")], escolha),
                    app_lado("sem", _("Sem Excluir"), __("{n} em cada 10, ainda sem Excluir").format(n=sem["percentual"] // 10),
                             "mundo", sem, app_st_inicio(sem),
                             [_("Lance um café no túnel com dois toques em Salvar."),
                              _("Procure como apagar um dos almoços."),
                              _("Abra Minha conta, no alto da tela.")], escolha)]
            return lados if sem["percentual"] else lados[:1]
        lados = []
        for f in (fase, rw_fase_produto("startup", semana, outro_lado=True)):
            lados.append(app_lado(f["versao"], _("Versão A") if f["versao"] == "A" else _("Versão B"),
                                  _("Cópia A, só para a equipe") if f["versao"] == "A" else _("Cópia B, só para a equipe"),
                                  "frasco", f, app_st_inicio(f), dicas, escolha))
        return lados

    def app_st_operar(uso, fase, acao, valor=None):
        uso["aviso"] = None
        if acao == "novo":
            if "lancar" not in fase["acoes"]:
                uso["aviso"] = "sem_lancar"
            else:
                uso.update(tela="novo", aberto=None)
        elif acao == "categoria":
            uso["categoria"] = valor
        elif acao == "salvar":
            if uso["sinal"]:
                app_st_por(uso, 1)
            else:
                uso["fila"] += 1
        elif acao == "tunel":
            uso["sinal"] = not uso["sinal"]
            if uso["sinal"] and uso["fila"]:
                app_st_por(uso, 1 if fase["reenvio_unico"] else uso["fila"])
        elif acao == "item":
            uso["aberto"] = None if uso["aberto"] == valor else valor
        elif acao == "ordem":
            uso["ordem"].remove(valor)
            uso["ordem"].insert(0, valor)
        elif acao == "tela":
            uso["tela"] = valor
        else:
            alvo = uso["pendente"]
            if acao == "abrir":
                uso["alvo"] = next(dict(l) for l in uso["linhas"] if l["id"] == valor)
            if not _st_gastos_operar(uso, acao, valor):
                return False
            uso.pop("feedback", None)
            uso["aviso"] = None if acao == "abrir" else acao
        return True

    def app_st_por(uso, vezes):
        nome, valor = APP_GASTOS[uso["categoria"]]
        for _i in range(vezes):
            uso["novos"] += 1
            uso["linhas"].append(dict(id="NV-%02d" % uso["novos"], nome=nome, valor=valor, icone=uso["categoria"]))
        uso.update(fila=0, tela="lista")

    def app_st_tela(uso, fase):
        """A conta pode ficar aberta numa versão que, revista depois, ainda não tem a tela."""
        if uso["tela"] in ("conta", "pedido") and "excluir_conta" not in fase["acoes"]:
            return "lista"
        return uso["tela"]

    def app_st_dinheiro(centavos):
        """O valor não quebra no meio da linha."""
        return st_gastos_dinheiro(centavos).replace(" ", "\u00a0")

    def app_st_posicao(uso, linha):
        """Para a voz: dois gastos iguais só se separam pela ordem em que aparecem."""
        igual = lambda l: (app_st_nome(l)[0], l["valor"]) == (app_st_nome(linha)[0], linha["valor"])
        iguais = [l["id"] for l in uso["linhas"] if igual(l)]
        if len(iguais) < 2:
            return ""
        return __(", {n} de {total} iguais").format(n=iguais.index(linha["id"]) + 1, total=len(iguais))

    def app_st_nome(linha):
        """Os nomes da amostra trazem o detalhe depois do ponto. Sem ele, vale o código."""
        nome, ponto, detalhe = __(linha["nome"]).partition(" · ")
        return nome, detalhe or linha["id"]


style app_miudo_marca is miudo_marca:
    font gui.aparelho_text_font

style app_miudo_meta is miudo_meta:
    font gui.aparelho_text_font

style app_miudo_texto is miudo_texto:
    font gui.aparelho_text_font

style app_miudo_titulo is miudo_titulo:
    font gui.aparelho_text_font

style app_painel_texto is text:
    font gui.aparelho_text_font
    color "#ffffff"

style app_chip is button:
    background cel_vidro("#ffffff", alpha=.16)
    hover_background rw_placa("#ffffff", "#1c1c24", foco=True)
    selected_background rw_placa("#ffffff")
    selected_hover_background rw_placa("#ffffff", "#1c1c24", foco=True)
    hover_foreground rw_marcas("#1c1c24", foco=True)
    selected_foreground rw_marcas("#1c1c24", marcado=True)
    selected_hover_foreground rw_marcas("#1c1c24", foco=True, marcado=True)
    padding (28, 11, 18, 11)
    selected_padding (48, 11, 18, 11)

style app_chip_text is text:
    font gui.aparelho_text_font
    color "#ffffff"
    hover_color "#1c1c24"
    selected_color "#1c1c24"
    selected_hover_color "#1c1c24"

# Botão secundário dentro do GranaGo.
style app_st_claro is button:
    background rw_placa("#ffffff", "#5b3bc4")
    hover_background rw_placa("#c9f27a", "#5b3bc4", foco=True)
    hover_foreground rw_marcas("#5b3bc4", foco=True)
    padding (26, 13, 18, 13)

style app_st_claro_text is text:
    font gui.aparelho_text_font
    color "#5b3bc4"
    hover_color "#241b3d"
    bold True
    xalign 0.5

style app_st_linha is button:
    background None
    hover_background rw_placa("#c9f27a")
    padding (4, 4)

screen app_empresa(aparelho="celular"):
    modal True
    zorder 115
    default momento = None
    default lado = None
    $ rota = current_route()
    $ vista = app_vista(rota, aparelho, {"startup": app_st_lados, "saude": app_sa_lados, "corporativo": app_co_lados}[rota], momento, lado)
    $ tam = 32 if texto_maior_ativo() else 27
    # Com a pergunta de excluir aberta, voltar é cancelar.
    $ voltar = app_toque(vista, app_st_operar, "cancelar") if vista["uso"].get("pendente") else Return()
    use app_aparelho(vista, tam, __(APP_CORES[rota]["nome"]), voltar, HUD_ROTA_MARCA[rota][0]):
        if rota == "startup":
            use app_granago(vista, tam)
        elif rota == "saude":
            use app_byebyefumo(vista, tam)
        else:
            use app_compasso(vista, tam)

# O aplicativo no meio, o que experimentar de um lado e quem mexeu do outro. No notebook, quem
# mexeu fica embaixo, menos no GranaGo, que continua na largura do celular.
screen app_aparelho(vista, tam, titulo, voltar, icone=None, barra=None):
    $ cores = APP_CORES[vista["rota"]]
    if vista["aparelho"] == "celular":
        use celular_moldura(titulo, cores["cor"], sub=__(vista["lado"]["rotulo"] if len(vista["lados"]) > 1 else vista["fase"]["selo"]), fundo=cores["papel"], voltar_acao=voltar):
            transclude
            use app_desenho(vista, cores)
        frame:
            background rw_placa(cores["fundo"])
            pos (22, 28)
            xysize (592, 1024)
            padding (26, 24)
            vbox:
                spacing 24
                use app_momentos_botoes(vista, tam)
                use app_ajuda(vista, tam, 540)
                use app_recomeco(vista, tam)
        frame:
            background rw_placa(cores["fundo"])
            pos (1306, 28)
            xysize (592, 1024)
            padding (26, 24)
            use app_quem(vista, tam, 540)
    else:
        use notebook_moldura(titulo, barra or cores["cor"], sub=renpy.substitute(vista["lado"]["nome"]), fundo=Solid(cores["fundo"]), voltar_acao=voltar, icone=icone):
            fixed:
                pos (24, 16)
                ysize 60
                use app_momentos_botoes(vista, tam)
            fixed:
                pos (1256, 16)
                xysize (340, 60)
                use app_recomeco(vista, tam)
            fixed:
                pos (24, 92)
                xysize (430, 860)
                use app_ajuda(vista, tam, 430)
            if vista["rota"] == "startup":
                frame:
                    background Solid(cores["papel"])
                    padding (0, 0)
                    pos (478, 92)
                    xysize (612, 858)
                    transclude
                    use app_desenho(vista, cores)
                fixed:
                    pos (1114, 92)
                    xysize (482, 858)
                    use app_quem(vista, tam, 482)
            else:
                frame:
                    background Solid(cores["papel"])
                    padding (0, 0)
                    pos (478, 92)
                    xysize (1118, 640)
                    transclude
                    use app_desenho(vista, cores)
                fixed:
                    pos (478, 746)
                    xysize (1118, 206)
                    use app_quem(vista, tam, 1118)
    use print_botao(vista, tam)

screen app_desenho(vista, cores):
    if vista["lado"]["icone"] == "lapis":
        add app_tracejado(cores["cor"])

screen app_recomeco(vista, tam):
    if vista["chave"] in rw_app_uso:
        textbutton _("Começar de novo"):
            style "app_chip"
            text_size tam
            id "app_recomecar"
            action Function(ui_manter_tela, app_recomecar, vista)

screen app_momentos_botoes(vista, tam):
    hbox:
        spacing 10
        box_wrap True
        box_wrap_spacing 10
        for m, s in vista["momentos"]:
            textbutton (_("Semanas 6 a 8") if (m, s) == (6, 8) else APP_QUANDO[m]):
                style "app_chip"
                text_size tam
                id "app_momento_%d" % m
                selected (m == vista["momento"])
                action [SetScreenVariable("momento", m), SetScreenVariable("lado", None)]

screen app_ajuda(vista, tam, largura):
    $ realce = APP_CORES[vista["rota"]]["realce"]
    vbox:
        xsize largura
        spacing 18
        text _("Experimente") style "app_painel_texto" size (tam + 8) bold True
        for dica in vista["lado"]["dicas"]:
            hbox:
                spacing 14
                add Solid(realce, xysize=(6, 34)) yalign 0.0
                text dica style "app_painel_texto" size (tam - 1) xsize (largura - 20)
        if len(vista["lados"]) > 1:
            text _("Você está com") style "app_painel_texto" size tam color realce
            hbox:
                spacing 10
                box_wrap True
                box_wrap_spacing 10
                for l in vista["lados"]:
                    textbutton l["rotulo"]:
                        style "app_chip"
                        text_size tam
                        id "app_lado_" + l["id"]
                        selected (l["id"] == vista["lado"]["id"])
                        action SetScreenVariable("lado", l["id"])
        if vista["rota"] == "startup":
            use app_st_controles(vista, tam, realce)
        elif vista["rota"] == "saude":
            use app_sa_controles(vista, tam, realce)
        else:
            use app_co_controles(vista, tam, realce)

screen app_quem(vista, tam, largura):
    $ fase = vista["fase"]
    $ retrato = app_retrato(fase["autor"])
    $ lado_a_lado = largura > 1000
    $ realce = APP_CORES[vista["rota"]]["realce"]
    vbox:
        id "app_quem"
        xsize largura
        spacing (10 if lado_a_lado else 20)
        if not lado_a_lado:
            use app_selo(vista, tam, realce)
        hbox:
            spacing 20
            if retrato:
                frame:
                    background cel_vidro("#ffffff", alpha=.17)
                    padding (4, 4)
                    xysize (120, 120)
                    add AlphaMask(Transform(retrato, xysize=(112, 112), fit="cover"), Transform("gui/icones/placa.svg", xysize=(112, 112)))
            if lado_a_lado:
                vbox:
                    spacing 6
                    xsize (largura - 140 if retrato else largura)
                    hbox:
                        spacing 18
                        use app_selo(vista, tam, realce)
                        text fase["autor"] style "app_painel_texto" size tam bold True yalign 0.5
                    use app_mudou(vista, tam - 2, realce, junto=True)
            else:
                text fase["autor"] style "app_painel_texto" size (tam + 2) bold True yalign 0.5
        if not lado_a_lado:
            use app_mudou(vista, tam, realce)

screen app_selo(vista, tam, realce):
    frame:
        background rw_placa("#ffffff")
        padding (14, 7)
        hbox:
            spacing 9
            add rw_icone(vista["lado"]["icone"], "#1c1c24", 28, yalign=0.5)
            text vista["fase"]["selo"] style "app_painel_texto" color "#1c1c24" bold True size (tam - 2)

screen app_mudou(vista, tam, realce, junto=False):
    $ fase = vista["fase"]
    $ decisao = vista["lado"]["decisao"]
    $ falta = "{b}" + __("Pendência:") + "{/b} " + __(fase["pendencia"])
    if decisao and junto:
        # A faixa do notebook é baixa: a decisão segue na mesma frase.
        $ falta += " {color=" + realce + "}" + __(decisao) + "{/color}"
    if vista["aparelho"] == "celular":
        text vista["lado"]["nome"] style "app_painel_texto" size tam color realce
    text fase["mudanca"] style "app_painel_texto" size tam
    text falta style "app_painel_texto" size tam
    if decisao and not junto:
        text decisao style "app_painel_texto" size tam color realce

# ---------- GranaGo ----------
screen app_st_controles(vista, tam, realce):
    $ uso = vista["uso"]
    if "lancar" in vista["fase"]["acoes"]:
        textbutton (_("Sair do túnel") if not uso["sinal"] else _("Entrar no túnel")):
            style "app_chip"
            text_size tam
            id "app_tunel"
            sensitive (not uso["pendente"])
            action app_toque(vista, app_st_operar, "tunel")
    elif "abrir" in vista["fase"]["acoes"]:
        text _("Primeiro na tela") style "app_painel_texto" size tam color realce
        hbox:
            spacing 10
            box_wrap True
            box_wrap_spacing 10
            for modulo, nome in (("total", _("Total")), ("lancamentos", _("Gastos")), ("acoes", _("Lançar"))):
                if modulo in uso["ordem"]:
                    textbutton nome:
                        style "app_chip"
                        text_size tam
                        id "app_ordem_" + modulo
                        selected (uso["ordem"][0] == modulo)
                        sensitive (not uso["pendente"])
                        action app_toque(vista, app_st_operar, "ordem", modulo)

screen app_granago(vista, tam):
    $ uso, fase = vista["uso"], vista["fase"]
    $ livre = not uso["pendente"]
    $ topo = 68 if not uso["sinal"] or "excluir_conta" in fase["acoes"] else 0
    $ tela = app_st_tela(uso, fase)
    vbox:
        if topo:
            hbox:
                ysize topo
                xpos 16
                spacing 14
                if "excluir_conta" in fase["acoes"]:
                    textbutton (_("Minha conta") if tela == "lista" else _("Gastos")):
                        style "app_st_claro"
                        padding (26, 8, 18, 8)
                        yalign 0.5
                        text_size (tam - 3)
                        id "app_conta"
                        sensitive livre
                        action app_toque(vista, app_st_operar, "tela", "conta" if tela == "lista" else "lista")
                if not uso["sinal"]:
                    hbox:
                        yalign 0.5
                        spacing 8
                        add rw_icone("sem_sinal", "#8f1d2c", 32, yalign=0.5)
                        text _("sem sinal") style "app_miudo_texto" color "#8f1d2c" bold True size (tam - 2) yalign 0.5
        if tela == "lista":
            viewport:
                xysize (612, 858 - topo - (96 if uso["aviso"] else 0))
                mousewheel True
                draggable True
                pagekeys True
                frame:
                    background None
                    padding (16, 0)
                    xsize 612
                    has vbox
                    spacing 10
                    null height (10 if not topo else 0)
                    for modulo in uso["ordem"] + [m for m in ("total", "lancamentos", "acoes") if m not in uso["ordem"]]:
                        use app_st_modulo(modulo, vista, tam, livre)
            if uso["aviso"]:
                use app_st_aviso(vista, tam)
        else:
            frame:
                background None
                padding (28, 22)
                use app_st_folha(vista, tam)
    if uso["pendente"]:
        use app_st_pergunta(vista, tam)

screen app_st_modulo(modulo, vista, tam, livre):
    $ uso, fase = vista["uso"], vista["fase"]
    if modulo == "total":
        use produto_destaque("startup", _("Total do mês"), app_st_dinheiro(sum(l["valor"] for l in uso["linhas"])), tam, fonte=gui.aparelho_text_font)
    elif modulo == "lancamentos":
        for linha in uso["linhas"]:
            use app_st_gasto(linha, vista, tam, livre)
        if not uso["linhas"]:
            text _("Nenhum gasto por aqui.") style "app_miudo_texto" size tam
    else:
        button:
            style "notebook_miudo_principal"
            id "app_lancar"
            xfill True
            sensitive livre
            alt _("Lançar gasto")
            action app_toque(vista, app_st_operar, "novo")
            hbox:
                xalign 0.5
                spacing 12
                add rw_icone("mais", "#ffffff", 30, yalign=0.5)
                text _("Lançar gasto") style "notebook_miudo_principal_text" size tam

screen app_st_gasto(linha, vista, tam, livre):
    $ nome, detalhe = app_st_nome(linha)
    $ apaga = "abrir" in vista["fase"]["acoes"]
    $ aberto = vista["uso"]["aberto"] == linha["id"]
    $ preco = 180 if tam > 27 else 150
    # Na cópia de teste o detalhe já vem à vista. Nas outras, só ao tocar.
    $ mostra = aberto or vista["lado"]["icone"] == "frasco"
    frame:
        style ("miudo_linha_atual" if aberto and apaga else "miudo_linha")
        padding (8, 6)
        vbox:
            hbox:
                spacing 6
                button:
                    style "app_st_linha"
                    id "app_gasto_" + linha["id"]
                    xsize (498 if apaga else 558)
                    sensitive livre
                    alt "%s, %s%s" % (nome, app_st_dinheiro(linha["valor"]), app_st_posicao(vista["uso"], linha))
                    action app_toque(vista, app_st_operar, "item", linha["id"])
                    hbox:
                        spacing 12
                        fixed:
                            xysize (52, 52)
                            yalign 0.5
                            add rw_placa("#c9f27a")
                            add rw_icone(linha["icone"], "#241b3d", 34, align=(0.5, 0.5))
                        vbox:
                            yalign 0.5
                            xsize ((414 if apaga else 474) - preco)
                            text nome style "app_miudo_texto" size tam
                            if mostra:
                                text detalhe style "app_miudo_meta" size (tam - 5)
                        text app_st_dinheiro(linha["valor"]) style "app_miudo_texto" size tam bold True yalign 0.5 min_width preco text_align 1.0
                if apaga:
                    button:
                        style "miudo_icone_botao"
                        id "app_excluir_" + linha["id"]
                        yalign 0.5
                        sensitive livre
                        alt __("Excluir {nome}, {valor}").format(nome=nome, valor=app_st_dinheiro(linha["valor"])) + app_st_posicao(vista["uso"], linha)
                        action app_toque(vista, app_st_operar, "abrir", linha["id"])
                        add rw_icone("lixo", "#5b3bc4", 36)
            if aberto and not apaga:
                text _("Só dá para ver. Nenhum botão apaga.") style "app_miudo_texto" size (tam - 3)

screen app_st_aviso(vista, tam):
    $ uso = vista["uso"]
    $ alvo = app_st_nome(uso["alvo"])[0] if uso["alvo"] else ""
    frame:
        background rw_placa("#241b3d")
        margin (14, 6)
        padding (20, 12)
        xfill True
        ysize 84
        text {"cancelar": _("Exclusão cancelada."), "confirmar": __("{nome} excluído.").format(nome=alvo),
              "desfazer": _("O gasto voltou para a lista."),
              "sem_lancar": _("Lançar não está neste desenho.")}[uso["aviso"]]:
            style "app_miudo_marca"
            bold False
            size (tam - 2)
            yalign 0.5
            xsize (350 if uso["aviso"] == "confirmar" else 530)
        if uso["aviso"] == "confirmar" and uso["desfazer"] is not None:
            textbutton _("Desfazer"):
                style "app_st_claro"
                text_size (tam - 2)
                id "app_desfazer"
                align (1.0, 0.5)
                action app_toque(vista, app_st_operar, "desfazer")

screen app_st_pergunta(vista, tam):
    $ alvo = vista["uso"]["alvo"]
    button:
        background Solid("#241b3da8")
        xysize (612, 858)
        action NullAction()
        keyboard_focus False
    frame:
        background rw_placa("#ffffff")
        padding (24, 26)
        align (0.5, 0.55)
        xsize 540
        vbox:
            spacing 22
            text (__("Excluir {nome}, {valor}?").format(nome=app_st_nome(alvo)[0], valor=app_st_dinheiro(alvo["valor"]))):
                style "app_miudo_texto"
                bold True
                size (tam + 4)
                # Sem isto, a quebra separa o R do $.
                language "western"
            hbox:
                spacing 14
                textbutton _("Cancelar"):
                    style "app_st_claro"
                    text_size tam
                    xsize 238
                    id "app_cancelar"
                    default_focus 10
                    action app_toque(vista, app_st_operar, "cancelar")
                textbutton _("Excluir"):
                    style "notebook_miudo_principal"
                    text_size tam
                    xsize 238
                    id "app_confirmar"
                    action app_toque(vista, app_st_operar, "confirmar")

screen app_st_folha(vista, tam):
    $ uso, fase = vista["uso"], vista["fase"]
    vbox:
        spacing 18
        xsize 556
        if uso["tela"] == "novo":
            text _("Novo gasto") style "app_miudo_titulo" size (tam + 6)
            text app_st_dinheiro(APP_GASTOS[uso["categoria"]][1]) style "app_miudo_titulo" size (tam + 26)
            for categoria, (nome, valor) in APP_GASTOS.items():
                button:
                    style "notebook_miudo_botao"
                    id "app_categoria_" + categoria
                    xfill True
                    selected (uso["categoria"] == categoria)
                    sensitive (not uso["fila"])
                    alt nome
                    action app_toque(vista, app_st_operar, "categoria", categoria)
                    hbox:
                        spacing 14
                        add rw_icone(categoria, "#241b3d", 34, yalign=0.5)
                        text nome style "app_miudo_texto" size tam yalign 0.5
            textbutton (_("Salvando…") if uso["fila"] else _("Salvar")):
                style "notebook_miudo_principal"
                text_size tam
                id "app_salvar"
                xfill True
                action app_toque(vista, app_st_operar, "salvar")
            if uso["fila"]:
                text (__("Você tocou {n} vez em Salvar. Nada mudou na tela.") if uso["fila"] == 1 else
                      __("Você tocou {n} vezes em Salvar. Nada mudou na tela.")).format(n=uso["fila"]) style "app_miudo_texto" size tam
            else:
                textbutton _("Voltar sem lançar"):
                    style "app_st_claro"
                    text_size tam
                    xfill True
                    id "app_voltar"
                    action app_toque(vista, app_st_operar, "tela", "lista")
        else:
            text (_("Minha conta") if uso["tela"] == "conta" else _("Pedido recebido")) style "app_miudo_titulo" size (tam + 6)
            if uso["tela"] == "conta":
                text (__("Se você excluir a conta, ela e os seus gastos são apagados em até {n} dias. Se houver autorização de banco, ela é cancelada junto.").format(n=fase["prazo_conta_dias"])) style "app_miudo_texto" size tam
                text _("Ficam só os registros de acesso que a lei manda guardar.") style "app_miudo_texto" size tam
                textbutton _("Excluir conta"):
                    style "notebook_miudo_principal"
                    text_size tam
                    xfill True
                    id "app_excluir_conta"
                    action app_toque(vista, app_st_operar, "tela", "pedido")
            else:
                text (__("Sua conta e seus gastos saem em até {n} dias.").format(n=fase["prazo_conta_dias"])) style "app_miudo_texto" size tam
                text _("É só uma demonstração. Nada foi apagado.") style "app_miudo_meta" size tam
            textbutton _("Voltar para os gastos"):
                style "app_st_claro"
                text_size tam
                xfill True
                id "app_voltar"
                action app_toque(vista, app_st_operar, "tela", "lista")
