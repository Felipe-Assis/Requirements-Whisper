# co_fila_tela.rpy
# TV da central na retrospectiva da co_18 (piloto 3): os quatro chamados da amostra de sábado
# em quatro vagas de 30 min. Tocar num cartão e depois noutro troca os dois; "Antes"/"Depois"
# movem um lugar (dá para fazer tudo por setas e Enter). Dados e regra em co_ensaio.rpy.
# co_fila_vista: a mesma TV fica à vista, sem ação, enquanto alguém fala.

screen co_fila_cartao(i, c, r, tam, largura, sel, leitura, pequeno):
    $ escolhido = sel == i
    $ prazo = c["chegada"] + c["prazo"]
    $ atraso = r["atraso"][c["id"]]
    $ acao = (SetScreenVariable("sel", None) if escolhido else SetScreenVariable("sel", i) if sel is None
              else Return(("trocar", sel, i)))
    button:
        id ("co_fila_cartao_%d" % i)
        xsize largura
        padding (6, 6)
        background Solid(CO_MONITOR_CORES["ameixa"] if escolhido else CO_MONITOR_CORES["borda"])
        hover_background Solid(CO_MONITOR_CORES["ameixa"])
        sensitive not leitura
        action acao
        frame:
            style "co_monitor_coluna"
            xfill True
            vbox:
                spacing 6
                if escolhido:
                    frame:
                        style "co_monitor_selo"
                        text _("Selecionado: toque noutro para trocar") style "co_monitor_selo_text" size (tam - 6)
                if pequeno:
                    hbox:
                        spacing 16
                        text ("#" + c["id"] + " · " + __(CO_FILA_PRIORIDADES[c["prioridade"]])) style "compasso_titulo" size (tam + 2) yalign 0.5
                        text __(c["titulo"]) style "compasso_texto" size (tam - 2) yalign 0.5
                    hbox:
                        spacing 16
                        use co_fila_prazo(c, prazo, tam)
                        use co_fila_resultado(c, r, atraso, tam)
                else:
                    text ("#" + c["id"] + " · " + __(CO_FILA_PRIORIDADES[c["prioridade"]])) style "compasso_titulo" size (tam + 2)
                    text __(c["titulo"]) style "compasso_texto" size (tam - 2)
                    use co_fila_prazo(c, prazo, tam)
                    use co_fila_resultado(c, r, atraso, tam)

screen co_fila_prazo(c, prazo, tam):
    text (__("chegou {h} · {p}").format(h=co_fila_hora(c["chegada"]),
          p=(__("prazo {h}").format(h=co_fila_hora(prazo)) if c["prazo"] < 720 else __("prazo no dia seguinte")))) style "compasso_meta" size (tam - 4) yalign 0.5

# Atraso com hachura e palavra; no prazo com barra lisa. Não depende só da cor.
screen co_fila_resultado(c, r, atraso, tam):
    if atraso:
        frame:
            background CoHachura()
            padding (8, 8)
            yalign 0.5
            frame:
                style "co_monitor_aviso"
                padding (10, 4)
                text (__("termina {h} · {m} min atrasado").format(h=co_fila_hora(r["fim"][c["id"]]), m=atraso)) style "compasso_texto" size (tam - 4) bold True
    else:
        hbox:
            spacing 10
            yalign 0.5
            add Solid(CO_MONITOR_CORES["ameixa"]) xysize (8, tam + 4) yalign 0.5
            text (__("termina {h} · dentro do prazo").format(h=co_fila_hora(r["fim"][c["id"]]))) style "compasso_texto" size (tam - 4) yalign 0.5

screen co_fila_mover(i, tam, leitura):
    hbox:
        spacing 8
        textbutton _("Antes"):
            id ("co_fila_antes_%d" % i)
            style "compasso_botao"
            text_size (tam - 6)
            sensitive (i > 0 and not leitura)
            action Return(("trocar", i, i - 1))
        textbutton _("Depois"):
            id ("co_fila_depois_%d" % i)
            style "compasso_botao"
            text_size (tam - 6)
            sensitive (i < 3 and not leitura)
            action Return(("trocar", i, i + 1))

screen co_fila_tela(ordem):
    modal True
    zorder 20
    default sel = None
    use co_fila_corpo(ordem, sel, False)

# A mesma TV, sem ação e sem modal, enquanto alguém fala.
screen co_fila_vista(ordem):
    zorder 20
    use co_fila_corpo(ordem, None, True)

screen co_fila_corpo(ordem, sel, leitura):
    $ tam = 34 if texto_maior_ativo() else 28
    $ pequeno = renpy.variant("small")
    $ r = co_fila_simular_ordem(ordem)
    $ regra = co_fila_regra_da_ordem(ordem)
    $ nomes = {"chegada": _("Por chegada"), "prioridade": _("Por prioridade"), "prazo": _("Prioridade e prazo")}
    $ largura = 1340 if pequeno else 350
    frame:
        style "compasso_documento"
        xsize (1700 if pequeno else 1500)
        xalign 0.5
        ypos 20
        padding (26, 20)
        vbox:
            spacing 12
            use produto_assinatura("corporativo", _("TV da central · sábado 8h15 · amostra, sem chamado real"), tam)
            if not leitura and not pequeno:
                text _("Toque num cartão e depois noutro para trocar os dois. Antes e Depois movem um lugar.") style "compasso_meta" size (tam - 4)
            if pequeno:
                vbox:
                    spacing 10
                    for i, c in enumerate(r["ordem"]):
                        hbox:
                            spacing 14
                            vbox:
                                xsize 270
                                spacing 6
                                text (co_fila_hora(15 + 30 * i) + "–" + co_fila_hora(45 + 30 * i)) style "compasso_titulo" size tam
                                use co_fila_mover(i, tam, leitura)
                            use co_fila_cartao(i, c, r, tam, largura, sel, leitura, pequeno)
            else:
                hbox:
                    spacing 16
                    for i, c in enumerate(r["ordem"]):
                        vbox:
                            spacing 8
                            text (co_fila_hora(15 + 30 * i) + "–" + co_fila_hora(45 + 30 * i)) style "compasso_titulo" size tam
                            use co_fila_cartao(i, c, r, tam, largura, sel, leitura, pequeno)
                            use co_fila_mover(i, tam, leitura)
            frame:
                style "co_monitor_aviso"
                xfill True
                if r["atrasados"]:
                    text (__("Passa do prazo: {ids}.").format(ids=", ".join(r["atrasados"])) + (" " + __("Mesma ordem da regra {r}.").format(r=nomes[regra]) if regra else "")) style "compasso_texto" size (tam - 2)
                else:
                    text (__("Todos dentro do prazo.") + (" " + __("Mesma ordem da regra {r}.").format(r=nomes[regra]) if regra else "")) style "compasso_texto" size (tam - 2)
            if not leitura:
                hbox:
                    spacing 14
                    for k in ("chegada", "prioridade", "prazo"):
                        textbutton nomes[k]:
                            id ("co_fila_regra_" + k)
                            style "compasso_botao"
                            text_size (tam - 4)
                            selected regra == k
                            action Return(("regra", k))
                hbox:
                    spacing 14
                    xalign 1.0
                    textbutton _("Voltar às regras faladas"):
                        id "co_fila_voltar"
                        style "compasso_botao"
                        text_size (tam - 4)
                        action Return(("voltar",))
                    textbutton _("Ficar com esta ordem"):
                        id "co_fila_ficar"
                        style "compasso_botao"
                        text_size (tam - 4)
                        action Return(("fim",))
