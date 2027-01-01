# Tela do teste animado (C07). Regras, casos e como chamar: logic/oficina_teste_animado.rpy.
label teste_animado(caso):
    $ renpy.dynamic("rw_audio_activity")
    $ ta_abrir(caso)
    $ rw_audio_activity = True
    window hide
    call screen teste_animado_tela
    window auto
    # Return(None) devolveria True; a decisão sai do estado.
    return ta_resposta()

init python:
    TA_CORES = {"startup": ("#1d1735", "#c9f27a"), "saude": ("#10254b", "#bcd7ff"), "corporativo": ("#2a1a29", "#f0c3a8")}

    def _ta_pulso(trans, st, at):
        trans.zoom = 1.35 - 0.35 * min(1.0, st / 0.35)
        return 0 if st < 0.35 else None

# O dedo: anel claro com borda escura, visível em qualquer fundo.
transform ta_dedo_chega:
    anchor (0.5, 0.5)
    function _ta_pulso

screen ta_dedo_marca():
    add Fixed(Transform("gui/icones/circulo.svg", matrixcolor=TintMatrix("#17141f"), xysize=(74, 74)),
        Transform("gui/icones/circulo.svg", matrixcolor=TintMatrix("#ffd45e"), xysize=(62, 62), pos=(6, 6)), xysize=(74, 74)) at ta_dedo_chega:
        align (0.5, 0.5)

screen ta_botao(rotulo, acao, wid, tam, principal=False, marcado=False, ligado=True):
    $ cor = TA_CORES[ta_caso()["rota"]][1]
    $ cheio = principal or marcado
    textbutton rotulo:
        id wid
        style "painel_botao"
        padding ((48 if marcado else 30), 11, 18, 11)
        background (rw_placa(cor) if cheio else rw_placa("#2c2b3d", "#8d8ba0"))
        hover_background rw_placa(cor if cheio else "#454459", "#ffffff", foco=True)
        insensitive_background rw_placa("#23222f")
        hover_foreground rw_marcas("#17141f" if cheio else "#ffffff", foco=True, marcado=marcado)
        foreground (rw_marcas("#17141f", marcado=True) if marcado else None)
        text_size tam
        text_color ("#17141f" if cheio else "#ffffff")
        text_hover_color ("#17141f" if cheio else "#ffffff")
        sensitive ligado
        action acao

# Resultado de um lado: sinal, cor e texto.
screen ta_resultado(etiqueta, tam, fonte=gui.interface_text_font):
    if etiqueta:
        $ certo, texto = etiqueta
        $ sinal, fundo, tinta = {True: ("✓", "#e3f6dc", "#1d5a1f"), False: ("✕", "#fde4de", "#8f1d0c"), None: ("•", "#e9e6ee", "#3a3546")}[certo]
        frame:
            background pal_caixa(fundo, tinta, 3)
            padding (14, 6)
            text "[sinal] [texto!t]" style "nb_texto" font fonte size (tam - 2) color tinta bold True

screen ta_app_gastos(app, lado, tam, vivo):
    $ dedo, etiqueta = (None, None) if vivo else (ta_dedo(lado), ta_etiqueta(lado))
    fixed:
        vbox:
            use produto_assinatura("startup", _("Cópia de teste"), tam - 2)
            frame:
                background None
                padding (12, 10)
                vbox:
                    spacing 8
                    use produto_destaque("startup", _("Total do mês"), st_gastos_dinheiro(sum(l["valor"] for l in app["linhas"])), tam - 6)
                    use ta_resultado(etiqueta, tam)
                    for linha in app["linhas"]:
                        $ nome, separador, detalhe = __(linha["nome"]).partition(" · ")
                        use produto_linha("startup", st_gastos_icone(linha["id"]) if "icone" not in linha else linha["icone"]):
                            vbox:
                                xsize 180
                                yalign 0.5
                                text nome style "miudo_texto" size (tam - 2)
                                text linha["id"] style "miudo_meta" size (tam - 8)
                            text st_gastos_dinheiro(linha["valor"]) style "miudo_texto" size (tam - 4) bold True yalign 0.5 min_width 160
                            fixed:
                                xysize (56, 56)
                                yalign 0.5
                                if vivo:
                                    button:
                                        style "miudo_icone_botao"
                                        id ("ta_excluir_" + linha["id"])
                                        alt (__("Excluir ") + nome + " " + linha["id"])
                                        sensitive app["pendente"] is None
                                        action Function(ui_manter_tela, ta_mexer, "abrir", linha["id"])
                                        add rw_icone("lixo", "#5b3bc4", 38)
                                else:
                                    add rw_icone("lixo", "#5b3bc4", 38, align=(0.5, 0.5))
                                if dedo == linha["id"]:
                                    use ta_dedo_marca
                    if vivo and app["desfazer"] and not app["pendente"]:
                        textbutton _("Desfazer"):
                            style "miudo_botao"
                            id "ta_desfazer"
                            text_size (tam - 2)
                            action Function(ui_manter_tela, ta_mexer, "desfazer")
        if app["pendente"]:
            # A pergunta sobe do pé do aparelho, como no app.
            $ gasto = ta_gasto(app["pendente"])
            $ nome, valor = __(gasto["nome"]).partition(" · ")[0], st_gastos_dinheiro(gasto["valor"])
            frame:
                background Fixed(Solid("#ffffff"), Solid("#5b3bc4", ysize=4))
                padding (18, 16, 18, 14)
                xfill True
                yalign 1.0
                vbox:
                    spacing 6
                    text _("Excluir este gasto?") style "miudo_texto" size (tam + 2) bold True
                    text (nome + " " + gasto["id"] + ", " + valor) style "miudo_texto" size (tam - 2)
                    hbox:
                        spacing 16
                        for acao, rotulo in (("cancelar", _("Cancelar")), ("confirmar", _("Excluir"))):
                            fixed:
                                fit_first True
                                if vivo:
                                    textbutton rotulo:
                                        style "miudo_botao"
                                        id ("ta_" + acao)
                                        text_size (tam - 2)
                                        action Function(ui_manter_tela, ta_mexer, acao)
                                else:
                                    frame:
                                        background rw_placa("#f7f5ff", "#5b3bc4")
                                        padding (28, 14, 20, 14)
                                        text rotulo style "miudo_texto" size (tam - 2)
                                if dedo == acao:
                                    use ta_dedo_marca

screen ta_app_ficha(app, lado, tam, vivo):
    $ dedo, etiqueta = (None, None) if vivo else (ta_dedo(lado), ta_etiqueta(lado))
    $ antigo = app["lado"] == "antigo"
    vbox:
        if antigo:
            frame:
                background Solid("#6a6f78")
                padding (16, 18)
                xfill True
                text _("Sistema do ambulatório") style "produto_subtitulo" size tam bold True
        else:
            use produto_assinatura("saude", _("Cópia de teste"), tam - 2)
        frame:
            background None
            padding (14, 12)
            vbox:
                spacing 7
                if not app["rede"]:
                    frame:
                        background pal_caixa("#fde4de", "#8f1d0c", 3)
                        padding (14, 6)
                        text _("Sem rede") style "nb_texto" size (tam - 4) color "#8f1d0c" bold True
                elif app["rascunho"]:
                    $ n, falta = app["campos"], len(TA_CAMPOS) - app["campos"]
                    frame:
                        background pal_caixa("#fdf3d8", "#8a5a00", 3)
                        padding (14, 6)
                        text _("Rascunho: [n] de 5 campos. Falta preencher [falta].") style "byebyefumo_texto" size (tam - 4)
                for i, (campo, valor) in enumerate(TA_CAMPOS):
                    $ cheio = i < app["campos"]
                    frame:
                        background pal_caixa("#ffffff", "#8a9bb0", 2)
                        padding (14, 5)
                        xfill True
                        ysize (2 * tam + 14)
                        vbox:
                            text campo style "byebyefumo_meta" size (tam - 8)
                            if cheio:
                                text valor style "byebyefumo_texto" size (tam - 2) bold True
                            elif app["rascunho"]:
                                text _("falta") style "byebyefumo_texto" size (tam - 2) color "#8a3d00" bold True
                            else:
                                text " " style "byebyefumo_texto" size (tam - 2)
                        if dedo == i:
                            use ta_dedo_marca
                if antigo:
                    text _("Só grava no botão Salvar.") style "byebyefumo_meta" size (tam - 6)
                else:
                    $ guardados = app["guardados"]
                    text (_("Campos guardados no rascunho: [guardados]") if guardados else _("Guarda sozinho a cada campo.")) style "byebyefumo_meta" size (tam - 6)
                use ta_resultado(etiqueta, tam)

screen ta_app_chamado(app, lado, tam, vivo):
    $ dedo, etiqueta = (None, None) if vivo else (ta_dedo(lado), ta_etiqueta(lado))
    $ antigo = app["lado"] == "sgc"
    $ fonte = gui.sgc_text_font if antigo else gui.interface_text_font
    vbox:
        if antigo:
            frame:
                background Solid("#6a6f78")
                padding (16, 18)
                xfill True
                text _("SGC · regra de hoje") style "produto_subtitulo" font fonte size tam bold True
        else:
            use produto_assinatura("corporativo", _("Cópia de teste"), tam - 2)
        frame:
            background None
            padding (18, 14)
            vbox:
                spacing 12
                vbox:
                    text _("Chamado 48213") style "compasso_titulo" font fonte size (tam + 2)
                    text _("VPN do Wellington, aberto por [NOME_CO_SOLICITANTE]") style "compasso_meta" font fonte size (tam - 6)
                frame:
                    background Solid("#c9c9c4" if antigo else "#e7dbe5")
                    padding (16, 10)
                    xfill True
                    vbox:
                        text _("Situação") style "compasso_meta" font fonte size (tam - 6)
                        text (_("✓ Resolvido") if app["resolvido"] else _("Em atendimento")) style "compasso_texto" font fonte size (tam + 2) bold True
                if app.get("motivo"):
                    $ motivo = app["motivo"]
                    text _("Motivo da reabertura") style "compasso_meta" font fonte size (tam - 6)
                    text motivo style "compasso_texto" font fonte size (tam - 2)
                vbox:
                    spacing 4
                    text _("O que foi feito") style "compasso_meta" font fonte size (tam - 6)
                    fixed:
                        fit_first True
                        frame:
                            background pal_caixa("#ffffff", "#a3200d" if app["recusado"] else "#7d6a7a", 4)
                            padding (16, 14)
                            xfill True
                            yminimum 100
                            if app["texto"].strip():
                                text app["texto"] style "compasso_texto" font fonte size (tam - 2)
                            elif app["texto"]:
                                text _("␣␣␣ (três espaços)") style "compasso_texto" font fonte size (tam - 2)
                            else:
                                text _("em branco") style "compasso_meta" font fonte size (tam - 2)
                        if dedo == "texto":
                            use ta_dedo_marca
                    if app["recusado"]:
                        text _("Descreva o que foi feito. Se quiser, use um modelo.") style "compasso_texto" font fonte size (tam - 4) color "#8f1d0c" bold True
                fixed:
                    fit_first True
                    if vivo:
                        textbutton _("Resolver"):
                            style "compasso_principal"
                            text_font fonte
                            id "ta_resolver"
                            text_size (tam - 2)
                            xfill True
                            sensitive not app["resolvido"]
                            insensitive_background Solid("#8e8e8c")
                            action Function(ui_manter_tela, ta_mexer, "resolver")
                    elif app.get("historico"):
                        vbox:
                            spacing 4
                            text _("Histórico") style "compasso_meta" font fonte size (tam - 6)
                            for passo in app["historico"]:
                                text passo style "compasso_texto" font fonte size (tam - 4)
                    else:
                        # Quem abriu o chamado reabre; quem atende resolve.
                        frame:
                            background Solid("#8e8e8c" if app["resolvido"] and not app.get("reabrir") else "#42283f")
                            padding (20, 14)
                            xfill True
                            text (_("Reabrir") if app.get("reabrir") else _("Resolver")) style "compasso_principal_text" font fonte size (tam - 2) id ("ta_acao_%d" % lado)
                    if dedo == ("reabrir" if app.get("reabrir") else "resolver"):
                        use ta_dedo_marca
                use ta_resultado(etiqueta, tam, fonte)

# Um lado do teste, com moldura de aparelho.
screen ta_aparelho(app, lado, tam, vivo=False):
    $ caso = ta_caso()
    vbox:
        spacing 8
        text caso["lados"][lado][1] style "nb_texto" size (tam + 2) bold True
        frame:
            background rw_placa("#0b0c12")
            padding (12, 12)
            xysize (580, 826)
            frame:
                background Solid("#dadad2" if app["lado"] in ("antigo", "sgc") else {"gastos": "#f7f5ff", "ficha": "#f3f6fa", "chamado": "#f4f1f4"}.get(caso["app"], "#f3f6fa"))
                padding (0, 0)
                xfill True
                yfill True
                if caso["app"] == "gastos":
                    use ta_app_gastos(app, lado, tam, vivo)
                elif caso["app"] == "ficha":
                    use ta_app_ficha(app, lado, tam, vivo)
                elif caso["app"] == "cadastro":
                    use sa_ta_cadastro(app, lado, tam)
                else:
                    use ta_app_chamado(app, lado, tam, vivo)

screen ta_rosto(cid, lado=64):
    add Transform(AMIGOS_DATA[cid]["portrait"], xysize=(int(lado * 1.2), lado), fit="contain")

screen ta_fala_caixa(fala, tam):
    $ quem, texto = fala
    frame:
        background pal_caixa("#1b2a33", "#a98a3c", 4)
        padding (20, 16)
        xfill True
        hbox:
            spacing 16
            use ta_rosto(quem)
            vbox:
                text im_nome(quem) style "nb_texto" size (tam + 2) bold True color "#ffe08a"
                text texto style "nb_texto" size tam xmaximum 500

screen ta_nota(texto, tam):
    frame:
        background pal_caixa("#2c2b3d", barra=TA_CORES[ta_caso()["rota"]][1])
        padding (26, 12, 14, 12)
        xfill True
        text texto id "ta_nota" style "nb_texto" size tam

screen teste_animado_tela():
    modal True
    zorder 100
    $ e = ta_estado
    $ caso = ta_caso()
    $ fundo, cor = TA_CORES[caso["rota"]]
    $ tam = 32 if texto_maior_ativo() else 26
    $ movimento = ta_movimento()
    if e["modo"] == "ver" and e["toca"] and movimento:
        # Um relógio novo por passo: na mesma posição, o motor herda o estado do anterior, que já disparou.
        for passo index passo in [(e["quadro"], e["fase"])]:
            timer ta_espera() action Function(ui_manter_tela, ta_tique)
    elif e["modo"] == "ver" and (e["toca"] or e["fase"] == "vai") and not movimento:
        # Um save ou as Preferências desligaram o movimento no meio do teste: completa o toque e para.
        timer 0.01 action Function(ui_manter_tela, ta_tocar, False)
    add Solid(fundo + "f2")
    hbox:
        pos (45, 14)
        xsize 1830
        vbox:
            text caso["titulo"] style "nb_titulo" size 34 color "#ffffff"
            text caso["lugar"] style "nb_texto" size (tam - 2)
        hbox:
            xalign 1.0
            spacing 14
            text _("Na sala") style "nb_texto" size (tam - 2) yalign 0.5
            for cid in caso["sala"]:
                hbox:
                    spacing 8
                    use ta_rosto(cid, 60)
                    text im_nome(cid) style "nb_texto" size (tam - 2) yalign 0.5
    hbox:
        pos (45, 100)
        spacing 24
        if e["modo"] == "fazer":
            use ta_aparelho(e["app"], e["lado"], tam, vivo=True)
            use ta_pratica(tam)
        else:
            use ta_aparelho(ta_estado_app(0), 0, tam)
            use ta_aparelho(ta_estado_app(1), 1, tam)
        vbox:
            xsize 640
            spacing 14
            if e["modo"] == "palpite":
                use ta_palpite(tam)
            elif e["modo"] == "ver":
                use ta_ver(tam, movimento)
            else:
                use ta_decisao(tam)

screen ta_palpite(tam):
    $ quem, pergunta, respostas = ta_caso()["palpite"]
    use ta_fala_caixa((quem, pergunta), tam + 2)
    for i, resposta in enumerate(respostas):
        use ta_botao(resposta, Function(ui_manter_tela, ta_palpitar, i), "ta_palpite_%d" % i, tam)
    use ta_botao(_("Ver sem palpitar"), Function(ui_manter_tela, ta_palpitar, -1), "ta_sem_palpite", tam)
    text _("Ninguém marca certo ou errado. Seu palpite aparece ao lado do resultado.") style "nb_dica" size (tam - 2)

screen ta_ver(tam, movimento):
    $ e = ta_estado
    $ caso = ta_caso()
    $ fim = ta_terminou()
    $ fala = ta_fala()
    if movimento:
        vbox:
            spacing 4
            for i, quadro in enumerate(caso["quadros"]):
                $ agora = i == e["quadro"]
                $ feito = i < e["quadro"] or agora and e["fase"] == "fez"
                frame:
                    background (rw_placa(TA_CORES[caso["rota"]][1]) if agora else None)
                    padding (14, 5)
                    xfill True
                    hbox:
                        spacing 14
                        fixed:
                            xysize (26, tam + 6)
                            if feito:
                                add rw_icone("visto", "#17141f" if agora else "#ffffff", 22, align=(0.5, 0.5))
                            elif agora:
                                add rw_icone("foco", "#17141f", 18, align=(0.5, 0.5))
                            else:
                                text str(i + 1) style "nb_dica" size (tam - 2) align (0.5, 0.5)
                        text quadro["t"] style "nb_texto" size tam bold agora color ("#17141f" if agora else "#ffffff")
    else:
        $ k, total = e["quadro"] + 1, len(caso["quadros"])
        text _("Quadro [k] de [total]") style "nb_texto" size (tam + 4) bold True
        for i, quadro in enumerate(caso["quadros"]):
            $ agora = i == e["quadro"]
            $ tinta = "#17141f" if agora else "#ffffff"
            button:
                id ("ta_quadro_%d" % i)
                style "empty"
                xfill True
                padding (30, 8, 14, 8)
                background (rw_placa(TA_CORES[caso["rota"]][1]) if agora else rw_placa("#2c2b3d", "#8d8ba0"))
                hover_background rw_placa(TA_CORES[caso["rota"]][1] if agora else "#454459", "#ffffff", foco=True)
                hover_foreground rw_marcas(tinta, foco=True)
                action Function(ui_manter_tela, ta_quadro, i)
                vbox:
                    text ("%d. " % (i + 1) + __(quadro["t"])) style "nb_texto" size (tam - 2) color tinta bold True
                    # Quadros que a pessoa ainda não abriu não adiantam o resultado.
                    if i <= e["maximo"]:
                        for lado in (0, 1):
                            $ etiqueta = ta_etiqueta(lado, i)
                            if etiqueta:
                                $ nome, sinal, texto = caso["lados"][lado][1], {True: "✓", False: "✕", None: "•"}[etiqueta[0]], etiqueta[1]
                                text "[nome!t]: [sinal] [texto!t]" style "nb_texto" size (tam - 6) color tinta
    if fala:
        use ta_fala_caixa(fala, tam)
    if fim:
        if caso.get("palpite"):
            $ palpite = ta_palpites.get(e["caso"], -1)
            if palpite >= 0:
                use ta_nota(__("Seu palpite: {resposta}.").format(resposta=__(caso["palpite"][2][palpite])), tam)
            else:
                use ta_nota(_("Você preferiu só ver."), tam)
        hbox:
            spacing 12
            if caso.get("conferir"):
                use ta_botao(_("Fazer você"), Function(ui_manter_tela, ta_praticar), "ta_fazer", tam, principal=True)
            else:
                use ta_botao(_("Seguir a conversa"), Return(None), "ta_seguir", tam, principal=True)
            if movimento:
                use ta_botao(_("Repetir"), Function(ui_manter_tela, ta_repetir), "ta_repetir", tam)
            else:
                use ta_botao(_("Voltar um"), Function(ui_manter_tela, ta_quadro, e["quadro"] - 1), "ta_voltar", tam)
    else:
        hbox:
            spacing 12
            box_wrap True
            box_wrap_spacing 10
            if movimento:
                if e["toca"]:
                    use ta_botao(_("Parar"), Function(ui_manter_tela, ta_tocar, False), "ta_parar", tam, principal=True)
                else:
                    use ta_botao(_("Continuar"), Function(ui_manter_tela, ta_tocar, True), "ta_continuar", tam, principal=True)
                use ta_botao(_("Próximo toque"), Function(ui_manter_tela, ta_proximo), "ta_proximo", tam)
                use ta_botao(_("Repetir"), Function(ui_manter_tela, ta_repetir), "ta_repetir", tam)
                use ta_botao(_("Pular para o resultado"), Function(ui_manter_tela, ta_pular), "ta_pular", tam)
            else:
                use ta_botao(_("Próximo toque"), Function(ui_manter_tela, ta_proximo), "ta_proximo", tam, principal=True)
                use ta_botao(_("Voltar um"), Function(ui_manter_tela, ta_quadro, e["quadro"] - 1), "ta_voltar", tam, ligado=e["quadro"] > 0)
            if caso.get("conferir"):
                use ta_botao(_("Fazer você"), Function(ui_manter_tela, ta_praticar), "ta_fazer", tam)
    null height 6
    if movimento:
        hbox:
            spacing 10
            box_wrap True
            box_wrap_spacing 8
            text _("Velocidade") style "nb_texto" size (tam - 2) yalign 0.5
            for valor, rotulo in TA_VELOCIDADES:
                use ta_botao(rotulo, SetField(persistent, "ta_velocidade", valor), "ta_vel_%d" % int(valor * 100), tam - 2, marcado=persistent.ta_velocidade == valor)
    use ta_botao(_("Movimento na tela: ligado") if movimento else _("Movimento na tela: desligado"), Function(ui_manter_tela, ta_trocar_movimento), "ta_movimento", tam - 2, marcado=movimento)

screen ta_pratica(tam):
    $ e = ta_estado
    $ caso = ta_caso()
    $ feitos = ta_conferidos.get(e["caso"], [])
    vbox:
        xsize 560
        spacing 14
        text _("Com as suas mãos") style "nb_texto" size (tam + 8) bold True
        hbox:
            spacing 10
            box_wrap True
            box_wrap_spacing 8
            for lado, (codigo, nome) in enumerate(caso["lados"]):
                use ta_botao(nome, Function(ui_manter_tela, ta_praticar, lado), "ta_lado_%d" % lado, tam - 2, marcado=e["lado"] == lado)
        if caso["app"] == "ficha":
            use ta_botao(_("Preencher o próximo campo"), Function(ui_manter_tela, ta_mexer, "preencher"), "ta_preencher", tam, ligado=e["app"]["campos"] < len(TA_CAMPOS))
            use ta_botao(_("Derrubar a rede"), Function(ui_manter_tela, ta_mexer, "rede"), "ta_rede", tam, ligado=e["app"]["rede"])
            use ta_botao(_("Abrir a página de novo"), Function(ui_manter_tela, ta_mexer, "abrir"), "ta_abrir", tam)
        elif caso["app"] == "chamado":
            for codigo, texto, rotulo in (("espacos", "   ", _("Escrever três espaços")), ("ok", "ok", _("Escrever “ok”")), ("modelo", TA_MODELO_VPN, _("Usar o modelo de VPN"))):
                use ta_botao(rotulo, Function(ui_manter_tela, ta_mexer, "escrever", texto), "ta_texto_" + codigo, tam, ligado=not e["app"]["resolvido"])
        use ta_nota(e["retorno"] or caso["dica"], tam)
        text _("O que dá para conferir") style "nb_texto" size tam bold True color TA_CORES[caso["rota"]][1]
        for codigo, rotulo in caso["conferir"]:
            hbox:
                spacing 14
                text (_("✓ visto") if codigo in feitos else _("– ainda não")) style "nb_dica" size (tam - 4) min_width (200 if tam > 30 else 160) yalign 0.5
                text rotulo style "nb_texto" size tam xmaximum 345
        hbox:
            spacing 10
            box_wrap True
            box_wrap_spacing 8
            use ta_botao(_("Começar de novo"), Function(ui_manter_tela, ta_praticar, e["lado"]), "ta_zerar", tam - 2)
            use ta_botao(_("Ver o teste outra vez"), Function(ui_manter_tela, ta_repetir), "ta_rever", tam - 2)

screen ta_decisao(tam):
    $ e = ta_estado
    $ decisao = ta_caso().get("decisao")
    if decisao:
        text decisao[0] style "nb_texto" size (tam + 8) bold True
        for i, (codigo, rotulo, comentario) in enumerate(decisao[1]):
            use ta_botao(rotulo, Function(ui_manter_tela, ta_decidir, codigo), "ta_decisao_%d" % i, tam, marcado=e["decisao"] == i)
        if e["decisao"] is None:
            text _("Pode decidir a qualquer hora. Não precisa conferir tudo antes.") style "nb_dica" size (tam - 2)
        else:
            use ta_fala_caixa(decisao[1][e["decisao"]][2], tam)
            if ta_resposta() is not None:
                use ta_botao(_("Seguir com essa escolha"), Return(ta_resposta()), "ta_seguir", tam, principal=True)
    else:
        use ta_botao(_("Seguir a conversa"), Return(None), "ta_seguir", tam, principal=True)
