# Compasso, no celular de quem abre chamado e no notebook da equipe, e o SGC, só no notebook.
# Compasso é aberto por app_empresa, em app_granago.rpy; o SGC, por Show("app_sgc").

init python:
    def app_co_inicio(vpn, senha):
        return dict(numero=None, texto="", aviso=None, sgc=False, motivo=False, chamados={
            "48213": dict(titulo=vpn["titulo"], estado=vpn["estado"], solucao=vpn["solucao"],
                          atendente=vpn["atendente"], reaberto=None),
            "48215": dict(titulo=senha["titulo"], estado=senha["estado"], solucao="", atendente="", reaberto=None)})

    def app_co_lados(aparelho, semana):
        fase = rw_fase_produto("corporativo", semana)
        desde, celular = fase["desde"], aparelho == "celular"
        nome, icone, decisao = _("A consulta que [NOME_CO_DEV] fez em duas noites"), "lapis", None
        if desde == 1:
            dicas = [_("Abra o 48213 e procure o que foi feito."), _("Procure de quando é a informação.")]
        elif desde == 3:
            nome = _("A consulta refeita, com dados de exemplo")
            dicas = [_("Abra o 48213 e leia a solução."), _("Toque em Ver no SGC e compare."), _("Tente reabrir.")]
        elif desde == 6:
            nome, icone = _("Homologação, separada do SGC"), "frasco"
            if co_farol_iniciado:
                decisao = __("Na sua bancada, a mudança escolhida é: {mudanca}.").format(
                    mudanca=__(dict(CO_FAROL_PATCHES)[fase["escolha"]]).lower())
            dicas = ([_("Resolva um chamado no notebook e confira aqui."), _("Abra o 48215 e veja quem fechou.")] if celular else
                     [_("Escreva três espaços e tente resolver."), _("Tente de novo com “ok” e com o modelo."),
                      _("Deixe o prazo de 72 h passar e abra o 48215.")])
        else:
            nome, icone = (_("Para a central e a equipe de [NOME_CO_SOLICITANTE]") if fase["piloto"] else _("Para todo mundo do Grupo Vértice")), "mundo"
            if fase["piloto"]:
                decisao = _("Pelo acordo da semana 4, o Compasso começou pelo piloto.")
            dicas = [_("Abra o 48213 e reabra com o motivo."), _("Toque em Ver no SGC. Os dois têm que dizer o mesmo.")]
        return [app_lado("compasso", _("Compasso"), nome, icone, fase, app_co_inicio(fase["vpn"], fase["senha"]), dicas, decisao)]

    def app_sgc_lados(aparelho, semana):
        fase = rw_fase_produto("corporativo", semana)
        desde = fase["desde"]
        sgc = dict(fase, selo=_("Em uso desde 2008"), acoes=("consultar",), patch=None, autor=NOME_CO_LEGADO,
                   mudanca=_("O SGC continua sendo o registro oficial dos chamados."),
                   pendencia=_("O 48213 está resolvido e a solução está em branco."))
        dicas = [_("Abra o 48213 e procure a solução."), _("Compare com o 48215.")]
        icone = "predio"
        if desde == 6:
            sgc.update(selo=_("Cópia de teste"), acoes=("consultar", "resolver"),
                       mudanca=_("Esta cópia guarda a regra antiga do SGC."),
                       pendencia=_("Dá para fechar um chamado sem dizer o que foi feito."))
            icone = "frasco"
            dicas = [_("Escreva três espaços e resolva o 48213."), _("Deixe o prazo de 72 h passar e abra o 48215."),
                     _("Repita os mesmos toques no Compasso.")]
        elif desde == 8:
            sgc["pendencia"] = _("A carga dos chamados antigos foi desfeita e remarcada.")
            dicas = [_("Abra o 48213 e leia a solução."), _("Reabra pelo Compasso e volte aqui.")]
        # Na semana 8 os dois sistemas mostram o mesmo chamado: o que se faz num aparece no outro.
        return [app_lado("compasso" if desde == 8 else "sgc", _("SGC"), _("O registro oficial dos chamados") if desde != 6 else _("SGC com a regra antiga"),
                         icone, sgc, app_co_inicio(fase["sgc"], fase["senha"]), dicas)]

    def app_co_operar(uso, fase, acao, valor=None):
        uso["aviso"] = None
        chamado = uso["chamados"].get(uso["numero"])
        regra = fase.get("patch") == "atomico" or fase["desde"] == 8
        if acao == "chamado":
            uso.update(numero=valor, texto="", sgc=False, motivo=False)
        elif acao == "texto":
            uso["texto"] = {"espacos": "   ", "ok": "ok"}.get(valor) or (
                _("VPN configurada; confira a conexão na subestação.") if uso["numero"] == "48213" else
                _("Senha redefinida. A pessoa já entrou no sistema."))
        elif acao == "resolver":
            if regra and not uso["texto"].strip():
                uso["aviso"] = "recusado"
            else:
                chamado.update(estado=_("Resolvido"), solucao=uso["texto"].strip(), atendente=NOME_CO_DEV)
                uso.update(texto="", aviso="resolvido")
        elif acao == "prazo":
            senha = uso["chamados"]["48215"]
            if senha["estado"] == _("Resolvido"):
                return False
            senha.update(estado=_("Resolvido"), solucao=fase["senha"]["motivo"] if regra else "",
                         atendente=fase["senha"]["autor"] if regra else "")
            uso["aviso"] = "prazo_vpn" if uso["numero"] == "48213" and chamado["estado"] != _("Resolvido") else "prazo"
        elif acao == "sgc":
            uso["sgc"] = not uso["sgc"]
        elif acao == "reabrir":
            if "reabrir" in fase["acoes"]:
                uso["motivo"] = True
            else:
                uso["aviso"] = "sem_reabrir"
        elif acao == "desistir":
            uso["motivo"] = False
        elif acao == "enviar":
            chamado.update(estado=_("Em atendimento"), reaberto=co_consulta_wellington()["historico"][1]["motivo"])
            uso.update(motivo=False, aviso="reaberto")
        return True

    def app_co_aviso(uso):
        return {
            None: "",
            "recusado": _("Não fechou. Descreva o que foi feito."),
            "resolvido": _("Chamado resolvido."),
            "prazo": _("O prazo de 72 h fechou o 48215."),
            "prazo_vpn": _("O prazo fechou o 48215. Este, de VPN, continua aberto."),
            "sem_reabrir": _("Reabrir ainda não funciona no protótipo."),
            "reaberto": _("Reaberto. O motivo foi para a central."),
        }[uso["aviso"]]

    def app_co_escrito(uso):
        """Mostra os espaços que a pessoa digitou, que de outro jeito não aparecem."""
        if uso["texto"] and not uso["texto"].strip():
            return __("(só três espaços)")
        return __(uso["texto"])


style app_co_cartao is frame:
    background Fixed(Solid("#ffffff"), Solid("#a85532", xsize=6))
    padding (24, 14, 18, 14)
    xfill True

style app_co_claro is compasso_botao:
    background pal_caixa("#ffffff", "#42283f", 2)
    padding (28, 14, 22, 14)

style app_co_claro_text is compasso_botao_text

style app_sgc_botao is button:
    background pal_caixa("#e4e4e4", "#7c8a99", 2)
    hover_background pal_caixa("#ffffff", "#24548f", 4)
    padding (20, 10)

style app_sgc_botao_text is text:
    font gui.interface_text_font
    color "#1b2530"

style app_sgc_texto is text:
    font gui.interface_text_font
    color "#1b2530"

screen app_sgc(aparelho="notebook"):
    modal True
    zorder 115
    default momento = None
    default lado = None
    $ vista = app_vista("corporativo", "notebook", app_sgc_lados, momento, lado)
    $ tam = 32 if texto_maior_ativo() else 27
    use app_aparelho(vista, tam, __("SGC"), Return(), barra="#2b3f57"):
        use app_sgc_janela(vista, tam)

screen app_co_controles(vista, tam, realce):
    $ fase, uso = vista["fase"], vista["uso"]
    if fase["desde"] == 6 and vista["aparelho"] == "notebook":
        text _("48215, sem retorno há 71 h") style "app_painel_texto" size tam color realce
        textbutton _("Chegar a 72 h"):
            style "app_chip"
            text_size tam
            id "app_prazo"
            sensitive (uso["chamados"]["48215"]["estado"] != _("Resolvido"))
            text_insensitive_color "#ffffffa0"
            action app_toque(vista, app_co_operar, "prazo")

# Escrever e resolver: os mesmos três textos no SGC e no Compasso.
screen app_co_resolver(vista, tam, claro, forte):
    hbox:
        spacing 12
        box_wrap True
        box_wrap_spacing 10
        for texto, rotulo in (("espacos", _("Três espaços")), ("ok", _("“ok”")), ("modelo", _("Usar modelo"))):
            textbutton rotulo:
                style claro
                text_size tam
                id "app_texto_" + texto
                action app_toque(vista, app_co_operar, "texto", texto)
        textbutton _("Resolver"):
            style forte
            text_size tam
            id "app_resolver"
            action app_toque(vista, app_co_operar, "resolver")

screen app_compasso(vista, tam):
    $ uso, fase, celular = vista["uso"], vista["fase"], vista["aparelho"] == "celular"
    $ largura = 612 if celular else 1118
    $ chamado = uso["chamados"].get(uso["numero"])
    vbox:
        viewport:
            xysize (largura, 858 if celular else 640)
            mousewheel True
            draggable True
            pagekeys True
            frame:
                background None
                padding (16, 0)
                xsize largura
                has vbox
                spacing 12
                null height 4
                if not chamado:
                    text _("Qual chamado você quer ver?") style "compasso_titulo" size (tam + 2)
                    for numero, c in uso["chamados"].items():
                        button:
                            style "compasso_botao"
                            background pal_caixa("#ffffff", "#8f7c8d", 2)
                            id "app_chamado_" + numero
                            xfill True
                            action app_toque(vista, app_co_operar, "chamado", numero)
                            vbox:
                                spacing 4
                                text (numero + "  " + __(c["titulo"])) style "compasso_texto" size tam bold True
                                text c["estado"] style "compasso_texto" size tam
                elif uso["sgc"]:
                    use app_co_no_sgc(vista, tam, chamado)
                elif uso["motivo"]:
                    text _("Por que reabrir o 48213?") style "compasso_titulo" size (tam + 2)
                    frame:
                        style "app_co_cartao"
                        text co_consulta_wellington()["historico"][1]["motivo"] style "compasso_texto" size tam
                    textbutton _("Reabrir chamado"):
                        style "compasso_principal"
                        text_size tam
                        id "app_enviar"
                        action app_toque(vista, app_co_operar, "enviar")
                    textbutton _("Cancelar"):
                        style "app_co_claro"
                        text_size tam
                        id "app_desistir"
                        action app_toque(vista, app_co_operar, "desistir")
                else:
                    use app_co_chamado(vista, tam, chamado)
                if chamado and not uso["sgc"] and not uso["motivo"]:
                    textbutton _("Ver os chamados"):
                        style "app_co_claro"
                        text_size tam
                        id "app_voltar"
                        action app_toque(vista, app_co_operar, "chamado", None)

screen app_co_chamado(vista, tam, chamado):
    $ uso, fase, celular = vista["uso"], vista["fase"], vista["aparelho"] == "celular"
    $ aberto = chamado["estado"] != _("Resolvido")
    $ escrito = app_co_escrito(uso)
    $ aviso = app_co_aviso(uso)
    $ leitura = fase["vpn"]["leitura"]
    use produto_destaque("corporativo", uso["numero"] + "  " + __(chamado["titulo"]), chamado["estado"], tam)
    frame:
        style "app_co_cartao"
        vbox:
            spacing 4
            text (_("Solução anterior") if chamado["reaberto"] else _("O que foi feito")) style "compasso_meta" size (tam - 3)
            text (chamado["solucao"] or escrito or (_("Ainda sem descrição") if aberto else _("Sem informação"))):
                style "compasso_texto"
                size tam
                italic (not chamado["solucao"])
            if chamado["atendente"] == fase["senha"]["autor"]:
                text _("Fechado pelo sistema, sem atendente") style "compasso_meta" size (tam - 3)
            elif chamado["atendente"]:
                text (__("Atendente: ") + __(chamado["atendente"])) style "compasso_meta" size (tam - 3)
    if chamado["reaberto"]:
        frame:
            style "app_co_cartao"
            vbox:
                spacing 4
                text (__("Reaberto pelo celular, por {nome}").format(nome=__(NOME_CO_SOLICITANTE))) style "compasso_meta" size (tam - 3)
                text chamado["reaberto"] style "compasso_texto" size tam
    if aviso:
        frame:
            background rw_placa("#fff3cd")
            padding (20, 12)
            xfill True
            text aviso style "compasso_texto" size tam bold True
    if aberto and "resolver" in fase["acoes"] and not celular and not chamado["reaberto"]:
        use app_co_resolver(vista, tam, "app_co_claro", "compasso_principal")
    hbox:
        spacing 12
        box_wrap True
        box_wrap_spacing 10
        if not aberto and uso["numero"] == "48213" and fase["desde"] in (3, 8):
            textbutton _("Reabrir chamado"):
                style "compasso_principal"
                text_size tam
                id "app_reabrir"
                action app_toque(vista, app_co_operar, "reabrir")
        if fase["desde"] != 1:
            textbutton _("Ver no SGC"):
                style "app_co_claro"
                text_size tam
                id "app_ver_sgc"
                action app_toque(vista, app_co_operar, "sgc")
    hbox:
        spacing 10
        add rw_icone("relogio", "#655164", 28, yalign=0.5)
        text ((__("Lido do SGC: ") + __(leitura)) if leitura else
              _("A tela não diz quando leu o SGC.") if fase["desde"] == 1 else _("Cópia separada do SGC em uso.")):
            style "compasso_meta"
            size (tam - 3)
            xsize (520 if celular else 1020)

screen app_co_no_sgc(vista, tam, chamado):
    # Só no protótipo da semana 3 o registro real difere do que o Compasso mostra.
    $ real = vista["fase"]["sgc"] if vista["fase"]["desde"] == 3 and vista["uso"]["numero"] == "48213" else chamado
    text _("O mesmo chamado, no SGC") style "compasso_titulo" size (tam + 2)
    for rotulo, valor in ((_("Número"), vista["uso"]["numero"]), (_("Situação"), real["estado"]),
                          (_("Solução"), real["solucao"] or _("em branco")), (_("Motivo da reabertura"), real.get("reaberto"))):
        if valor:
            frame:
                style "app_co_cartao"
                vbox:
                    text rotulo style "compasso_meta" size (tam - 3)
                    text valor style "compasso_texto" size tam
    textbutton _("Voltar ao Compasso"):
        style "compasso_principal"
        text_size tam
        id "app_ver_sgc"
        action app_toque(vista, app_co_operar, "sgc")

screen app_sgc_janela(vista, tam):
    $ uso, fase = vista["uso"], vista["fase"]
    $ chamado = uso["chamados"].get(uso["numero"])
    $ aviso = app_co_aviso(uso)
    frame:
        background Solid("#d9d9d9")
        padding (0, 0)
        xysize (1118, 640)
        vbox:
            frame:
                background Solid("#2f649f")
                padding (18, 7)
                xfill True
                ysize (tam + 22)
                text _("SGC, Sistema de Gestão de Chamados") style "compasso_marca" size (tam - 1)
                text "_  □  ×" style "compasso_marca" size (tam - 1) xalign 1.0
            hbox:
                xpos 14
                spacing 4
                for i, aba in enumerate((_("Chamados"), _("Consultar"), _("Relatórios"))):
                    frame:
                        background Solid("#24548f" if not i else "#e8eef6")
                        padding (20, 6)
                        text aba style "app_sgc_texto" size (tam - 3) bold (not i) color ("#ffffff" if not i else "#1b2530")
            viewport:
                xysize (1118, 490)
                mousewheel True
                draggable True
                pagekeys True
                frame:
                    background None
                    padding (16, 0)
                    xsize 1118
                    has vbox
                    spacing 8
                    null height 2
                    vbox:
                        for numero, c in uso["chamados"].items():
                            $ on = numero == uso["numero"]
                            button:
                                style "app_sgc_botao"
                                background Solid("#24548f" if on else "#ffffff")
                                hover_background (pal_caixa("#24548f", "#ffffff", 4) if on else pal_caixa("#e8eef6", "#24548f", 4))
                                id "app_chamado_" + numero
                                xfill True
                                alt "%s, %s, %s" % (numero, __(c["titulo"]), __(c["estado"]))
                                action app_toque(vista, app_co_operar, "chamado", numero)
                                hbox:
                                    for valor, largura in ((numero, 130), (c["titulo"], 590), (c["estado"], 300)):
                                        text valor style "app_sgc_texto" size (tam - 1) min_width largura color ("#ffffff" if on else "#1b2530")
                    if chamado:
                        hbox:
                            spacing 10
                            for rotulo, valor in ((_("Solicitante"), NOME_CO_SOLICITANTE), (_("Situação"), chamado["estado"]),
                                                  (_("Atendente"), chamado["atendente"] or "—")):
                                frame:
                                    background pal_caixa("#ededed", "#9a9a9a", 1)
                                    padding (14, 6)
                                    xsize 355
                                    vbox:
                                        text rotulo style "app_sgc_texto" size (tam - 4)
                                        text valor style "app_sgc_texto" size (tam - 1)
                        use app_sgc_campo(_("Solução"), chamado["solucao"] or app_co_escrito(uso), tam)
                        if chamado["reaberto"]:
                            use app_sgc_campo(_("Reaberto, motivo"), chamado["reaberto"], tam)
                        if "resolver" in fase["acoes"] and chamado["estado"] != _("Resolvido"):
                            use app_co_resolver(vista, tam, "app_sgc_botao", "app_sgc_botao")
                    else:
                        text _("Escolha um chamado.") style "app_sgc_texto" size tam
            frame:
                background Solid("#c4c4c4")
                padding (18, 0)
                xfill True
                yfill True
                text (aviso or _("Pronto")) style "app_sgc_texto" size (tam - 1) yalign 0.5

screen app_sgc_campo(rotulo, valor, tam):
    frame:
        background pal_caixa("#ededed", "#9a9a9a", 1)
        padding (14, 6, 14, 12)
        xfill True
        vbox:
            spacing 2
            text rotulo style "app_sgc_texto" size (tam - 4)
            frame:
                background pal_caixa("#ffffff", "#6c6c6c", 2)
                padding (12, 7)
                xfill True
                text (valor or " ") style "app_sgc_texto" size (tam - 1)
