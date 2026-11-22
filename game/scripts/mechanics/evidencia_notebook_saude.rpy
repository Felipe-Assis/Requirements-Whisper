# Semana 6: César vira o notebook e mostra as duas cópias do cadastro.
# Só lê sa_evo_comparar() e a bancada; não ensaia, não registra e não muda
# ordem, resultados, entrega ou aprendizagem. O detalhe tocado é variável de
# tela e não entra no save.

define SA_EVO_NB_IMG = "images/evolucao/jogabilidade/notebook_bancada_saude.png"

init python:
    # O bitmap tem 1536x1024 e o painel útil vai de (174, 54) a (1361, 769).
    # Ampliado para a altura da tela, o painel fica em (336, 60) com 1246x748,
    # já descontada uma margem de 3 px para não cobrir a borda desenhada.
    SA_EVO_NB_ZOOM = 1080.0 / 1024
    SA_EVO_NB_PAINEL = (336, 60, 1246, 748)

    def sa_evo_notebook_compacto():
        # Texto maior não cabe no painel do bitmap; no celular a moldura come espaço útil.
        return renpy.variant("small") or texto_maior_ativo()

    def sa_evo_notebook_tamanho():
        if renpy.variant("small"):
            return 40 if texto_maior_ativo() else 36
        return 34 if texto_maior_ativo() else 28

    def _sa_evo_nb_linhas(relatorio, marca):
        antes = [{"ficha": f, "marca": None} for f in relatorio["antes"]]
        ids_antes = set(f["id"] for f in relatorio["antes"])
        depois = [{"ficha": f, "marca": (None if f["id"] in ids_antes else marca)} for f in relatorio["depois"]]
        return antes, depois

    def _sa_evo_nb_delta(n_antes, n_depois):
        diferenca = n_depois - n_antes
        if diferenca:
            return __("{antes} → {depois} fichas (+{d})").format(antes=n_antes, depois=n_depois, d=diferenca)
        return __("{antes} → {depois} fichas (sem mudança)").format(antes=n_antes, depois=n_depois)

    def sa_evo_notebook_bancada():
        """Estado do caso "Nome em branco" na bancada real, na sequência atual."""
        atuais = [caso for caso, r in store.sa_cadastro_resultados.items() if sa_cadastro_evidencia_atual(r)]
        relatorio = store.sa_cadastro_resultados.get("nome_ausente")
        rodado = relatorio is not None and sa_cadastro_evidencia_atual(relatorio)
        info = {"n": len(atuais), "total": len(SA_CADASTRO_CASOS), "caso": __(SA_CADASTRO_CASOS["nome_ausente"])}
        if rodado:
            return {"rodado": True, "selo": __("Registrado na bancada"),
                    "texto": __("“{caso}” já foi rodado nesta sequência ({n} de {total} casos). As cópias repetem o caso à parte.").format(**info)}
        return {"rodado": False, "selo": __("Ainda falta rodar na bancada"),
                "texto": __("“{caso}” não foi rodado nesta sequência ({n} de {total} casos). Esta comparação não conta como ensaio.").format(**info)}

    def sa_evo_notebook_dados(cmp, previsao):
        """Monta o que o notebook mostra a partir de sa_evo_comparar(). Só leitura."""
        aceita, recusada = cmp["aceita"], cmp["recusada"]
        a_antes, a_depois = _sa_evo_nb_linhas(aceita, "nova")
        b_antes, b_depois = _sa_evo_nb_linhas(recusada, "indevida")
        n_antes, n_depois = len(recusada["antes"]), len(recusada["depois"])
        observado = "intacto" if cmp["intacto"] else "gravada"
        copias = [
            {"id": "a", "rotulo": __("Cópia A"), "ficha": __("ficha A, completa"),
             "entrou": len(aceita["depois"]) > len(aceita["antes"]),
             "aviso": __(SA_CADASTRO_SITUACOES[aceita["resultado"]]),
             "antes": a_antes, "depois": a_depois,
             "delta": _sa_evo_nb_delta(len(aceita["antes"]), len(aceita["depois"])),
             "nota": __("Esperado: a ficha completa entra uma vez.")},
            {"id": "b", "rotulo": __("Cópia B"), "ficha": __("ficha B, nome em branco"),
             "entrou": False,
             "aviso": __(SA_CADASTRO_SITUACOES[recusada["resultado"]]),
             "antes": b_antes, "depois": b_depois,
             "delta": _sa_evo_nb_delta(n_antes, n_depois),
             # A explicação da ordem fica na fala do César, logo depois.
             "nota": None},
        ]
        if previsao == "mensagem":
            prev = __("Sua previsão: depende do aviso na tela.")
            veredito = __("O aviso é o mesmo em qualquer ordem. Só a contagem mostra o que ficou.")
        else:
            esperado = n_antes if previsao == "intacto" else n_antes + 1
            prev = __("Sua previsão: {n} fichas.").format(n=esperado)
            veredito = __("Igual ao que a cópia mostrou.") if previsao == observado else __("Diferente do que a cópia mostrou.")
        sequencia = __("Sequência nas duas cópias: {ordem}").format(
            ordem=" → ".join("%d. %s" % (i, __(SA_CADASTRO_PASSOS[p])) for i, p in enumerate(cmp["ordem"], 1)))
        return {"copias": copias, "previsao": prev, "veredito": veredito,
                "acertou": previsao == observado, "sequencia": sequencia,
                "bancada": sa_evo_notebook_bancada()}

    def sa_evo_notebook_detalhe(ficha):
        return __("{id} · nome: {nome} · documento: {doc} · nasc. {nasc} · mãe: {mae}").format(
            id=ficha["id"], nome=(ficha["nome"].strip() or __("(em branco)")),
            doc=(ficha["documento"] or __("sem documento")), nasc=ficha["nascimento"],
            mae=(ficha["mae"] or __("(em branco)")))


# A ficha aberta ganha a barra azul do produto além do fundo: o estado continua
# visível em cinza e com o foco em outra linha.
style sa_evo_nb_linha is byebyefumo_botao:
    padding (12, 6)
    xfill True
    selected_background pal_caixa("#d6e0ec", barra="#173b74", barra_larg=8)
    selected_hover_background pal_caixa("#173b74", "#d4ad5a", 3)

style sa_evo_nb_linha_text is byebyefumo_botao_text

# A saída é navegação do jogo, não um botão do ByeByeFumo: petróleo cheio com
# foco em latão (docs/guia/paletas-interface.md), separado do azul da marca.
style sa_evo_nb_saida is pal_acao_primaria_clara:
    padding (26, 14)

style sa_evo_nb_saida_text is pal_acao_primaria_clara_text

# Uma ficha da cópia. A marca escrita ("nova", "indevida") acompanha a barra
# lateral, para que o estado não dependa só da cor.
screen sa_evo_nb_ficha(copia, lado, item, tam, detalhe, foco=False):
    $ ficha = item["ficha"]
    $ chave = (copia, lado, ficha["id"])
    $ marca = {"nova": _(" · nova"), "indevida": _(" · indevida")}.get(item["marca"], "")
    button:
        style "sa_evo_nb_linha"
        id ("sa_evo_nb_" + copia + "_" + lado + "_" + ficha["id"].lower())
        selected detalhe == chave
        if foco:
            default_focus True
        action If(detalhe == chave, SetScreenVariable("detalhe", None), SetScreenVariable("detalhe", chave))
        alt (ficha["id"] + marca + ". " + __("Toque para ver os campos."))
        hbox:
            spacing 10
            if item["marca"]:
                add Solid("#b91c1c" if item["marca"] == "indevida" else "#15803d") xysize (8, tam)
            text (ficha["id"] + marca) style "sa_evo_nb_linha_text" size (tam - 4) bold (item["marca"] is not None)

screen sa_evo_nb_copia(c, tam, detalhe, largura, colunas, dados):
    frame:
        background Solid("#9fb0c6" if c["id"] == "a" else "#173b74")
        padding (3, 3)
        xsize largura
        frame:
            background Solid("#ffffff")
            padding (18, 14)
            xfill True
            vbox:
                spacing 8
                hbox:
                    spacing 12
                    text c["rotulo"] style "byebyefumo_titulo" size (tam + 2)
                    text c["ficha"] style "byebyefumo_meta" size (tam - 4) yalign 0.6
                hbox:
                    spacing 10
                    frame:
                        background Solid("#dcfce7" if c["entrou"] else "#fee2e2")
                        padding (10, 4)
                        yalign 0.5
                        text (_("ENTROU") if c["entrou"] else _("RECUSADA")) size (tam - 8) bold True color ("#14532d" if c["entrou"] else "#7f1d1d")
                    text (_("Aviso: ") + c["aviso"]) style "byebyefumo_texto" size (tam - 4) yalign 0.5
                hbox:
                    spacing 16
                    vbox:
                        xsize colunas[0]
                        spacing 4
                        text (_("Antes · ") + str(len(c["antes"]))) style "byebyefumo_meta" size (tam - 4) bold True
                        for indice, item in enumerate(c["antes"]):
                            use sa_evo_nb_ficha(c["id"], "antes", item, tam, detalhe, foco=(c["id"] == "a" and indice == 0))
                    vbox:
                        xsize colunas[1]
                        spacing 4
                        text (_("Depois · ") + str(len(c["depois"]))) style "byebyefumo_meta" size (tam - 4) bold True
                        for item in c["depois"]:
                            use sa_evo_nb_ficha(c["id"], "depois", item, tam, detalhe)
                text c["delta"] style "byebyefumo_texto" size (tam + 2) bold True id ("sa_evo_nb_delta_" + c["id"])
                if c["nota"]:
                    text c["nota"] style "byebyefumo_meta" size (tam - 6)
                if c["id"] == "b":
                    frame:
                        background Solid("#eef2f8")
                        padding (12, 8)
                        xfill True
                        vbox:
                            spacing 2
                            text dados["previsao"] style "byebyefumo_texto" size (tam - 4) bold True
                            text dados["veredito"] style "byebyefumo_texto" size (tam - 4) id "sa_evo_nb_veredito"
                if detalhe and detalhe[0] == c["id"]:
                    $ escolhida = [i["ficha"] for i in c[detalhe[1]] if i["ficha"]["id"] == detalhe[2]]
                    if escolhida:
                        text sa_evo_notebook_detalhe(escolhida[0]) style "byebyefumo_texto" size (tam - 6) id ("sa_evo_nb_detalhe_" + c["id"])
                else:
                    text _("Toque numa ficha para ver os campos.") style "byebyefumo_meta" size (tam - 6)

# Selo e texto juntos: o estado da bancada fica escrito, não só na cor do fundo.
screen sa_evo_nb_rodape(dados, tam, largura):
    $ bancada = dados["bancada"]
    hbox:
        spacing 18
        frame:
            background Solid("#dcfce7" if bancada["rodado"] else "#fef3c7")
            padding (12, 6)
            xsize largura
            yalign 0.5
            text ("{b}" + bancada["selo"] + ".{/b} " + bancada["texto"]) size (tam - 8) color ("#14532d" if bancada["rodado"] else "#78350f") id "sa_evo_nb_selo"
        textbutton _("Seguir a conversa"):
            style "sa_evo_nb_saida"
            text_size tam
            yalign 0.5
            action Return(True)
            id "sa_evo_nb_continuar"

screen sa_evo_notebook(cmp, previsao):
    modal True
    zorder 130
    default detalhe = None
    $ compacto = sa_evo_notebook_compacto()
    $ tam = sa_evo_notebook_tamanho()
    $ dados = sa_evo_notebook_dados(cmp, previsao)
    $ titulo = _("Cópia do cadastro · duas fichas fictícias")

    key "game_menu" action Return(True)
    add Solid("#000000d8")

    if not compacto:
        add SA_EVO_NB_IMG zoom SA_EVO_NB_ZOOM xalign 0.5 yalign 0.5
        frame:
            pos (SA_EVO_NB_PAINEL[0], SA_EVO_NB_PAINEL[1])
            xysize (SA_EVO_NB_PAINEL[2], SA_EVO_NB_PAINEL[3])
            background Solid("#f3f6fa")
            padding (20, 14)
            vbox:
                spacing 10
                use produto_assinatura("saude", titulo, tam)
                text dados["sequencia"] style "byebyefumo_meta" size (tam - 6)
                hbox:
                    spacing 14
                    for c in dados["copias"]:
                        use sa_evo_nb_copia(c, tam, detalhe, 596, (196, 342), dados)
                use sa_evo_nb_rodape(dados, tam, 800)
    else:
        # Variante compacta: a mesma informação com uma borda escura no lugar
        # do bitmap; o botão fica fora da rolagem. As cópias seguem lado a lado
        # também no celular, para a B não ficar abaixo da dobra.
        frame:
            xalign 0.5 yalign 0.5
            xysize (1840, 1000)
            background Solid("#2b2f36")
            padding (14, 14)
            frame:
                background Solid("#f3f6fa")
                padding (22, 16)
                xfill True yfill True
                vbox:
                    spacing 10
                    use produto_assinatura("saude", titulo, tam)
                    viewport:
                        id "sa_evo_nb_rolagem"
                        style_prefix "nb"
                        ysize 720
                        mousewheel True
                        draggable True
                        pagekeys True
                        scrollbars "vertical"
                        vscrollbar_keyboard_focus False
                        vbox:
                            spacing 12
                            xsize 1740
                            text dados["sequencia"] style "byebyefumo_meta" size (tam - 6)
                            hbox:
                                spacing 16
                                for c in dados["copias"]:
                                    use sa_evo_nb_copia(c, tam, detalhe, 862, (300, 504), dados)
                    use sa_evo_nb_rodape(dados, tam, 1260)
