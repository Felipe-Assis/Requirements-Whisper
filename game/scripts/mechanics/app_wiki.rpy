# app_wiki.rpy
# -------------------------------
# WIKI DA CENTRAL (Corporativo): o que a equipe deixou escrito
# -------------------------------
# Cada página aparece quando a cena dela aconteceu: a tarde com Kauã, a regra das 72 h (co_04), a
# decisão (co_11), o causo gravado e os encontros com Jorge, que podem cair em semanas diferentes.
# O celular só lê. O notebook completa as duas pendências, guardadas em `wiki_feito`.

default wiki_feito = []

init python:
    WIKI_TITULOS = {"mapa": _("Mapa do que só uma pessoa sabia"), "neide": _("Causos do SGC: a Tia Neide"), "norte": _("Hora do Norte"),
                    "trg": _("TRG_FECHA_SENHA_72H: origem e motivo"), "instalar": _("Como instalar o Compasso")}
    WIKI_CITAM = {"trg": ("norte", "mapa"), "norte": ("trg",), "neide": ("mapa",)}

    def wiki_acoes(semana):
        reg = store.im_feitas.get("corporativo", {}).get(semana) or {}
        return reg.get("acoes", [])

    def wiki_encontro(k):
        """A semana do encontro k com Jorge, ou None se ainda não houve."""
        if store.mentoria_passos.get("corporativo", 0) < k:
            return None
        semanas = [s for s in range(1, 9) for a in wiki_acoes(s) if a[1] == "mentoria"]
        return semanas[k - 1] if len(semanas) >= k else app_semana()

    def wiki_paginas():
        semana = app_semana()
        paginas = []
        if wiki_encontro(5):
            paginas.append("mapa")
        if store.co_homenagem_jorge == "wiki" and store.co_conq_memoria and semana >= 5:
            paginas.append("neide")
        if wiki_encontro(4):
            paginas.append("norte")
        if semana >= 2:
            paginas.append("trg")
        if any([a[1] == "ajudar" and a[2] == "co_dev" for a in wiki_acoes(1)]):
            paginas.append("instalar")
        return paginas

    def wiki_decidida():
        return app_semana() > 3 or store.co_reg_inspecao or bool(wiki_encontro(4))

    def wiki_falta(pag):
        return (pag == "trg" and wiki_decidida() and not wiki_encontro(4) and "data" not in store.wiki_feito
                or pag == "norte" and "dono" not in store.wiki_feito or pag == "neide")

    def wiki_quando(semana):
        return __("semana {n}").format(n=semana)

    def wiki_ficha(pag):
        """(quem contou, quem editou por último, quando, para que vale)"""
        jorge, ingrid, kaua, valeria = [__(n) for n in (NOME_CO_LEGADO, NOME_CO_QUALIDADE, NOME_CO_DEV, NOME_CO_MENTORA)]
        dupla = __("{nome} e você").format(nome=jorge)
        if pag == "instalar":
            return kaua, kaua, wiki_quando(1), __("quem chega na equipe")
        if pag == "trg":
            ultimo = (dupla, wiki_quando(wiki_encontro(4))) if wiki_encontro(4) else (ingrid, wiki_quando(3)) if wiki_decidida() else (valeria, wiki_quando(2))
            return (jorge,) + ultimo + (__("chamado de reset de senha sem resposta"),)
        if pag == "norte":
            return jorge, __("você"), wiki_quando(wiki_encontro(4)), __("relatório das filiais do Norte")
        if pag == "neide":
            return jorge, ingrid, wiki_quando(5), __("quem gosta de uma boa história")
        return jorge, dupla, wiki_quando(wiki_encontro(5)), __("toda a equipe")

    def wiki_texto(pag):
        """Os blocos da página: (tipo, conteúdo)."""
        nomes = dict(jorge=__(NOME_CO_LEGADO), ingrid=__(NOME_CO_QUALIDADE), kaua=__(NOME_CO_DEV), valeria=__(NOME_CO_MENTORA), rosangela=__(NOME_CO_SUPERVISORA))
        if pag == "instalar":
            return [("lista", (_("Pedir acesso ao repositório."), _("Configurar o acesso ao banco de teste."), _("Baixar as dependências."), _("Rodar os testes."))),
                    ("nova", __("5. Criar a variável de ambiente. Ela vem de um arquivo que só existia na máquina do {kaua}. O exemplo e o nome do arquivo entraram junto.").format(**nomes)),
                    ("p", _("6. Abrir a tela de consulta. Aparece um chamado de exemplo."))]
        if pag == "trg" and wiki_encontro(4):
            return [("campos", ((_("O que faz"), _("Fecha o chamado de senha sem resposta depois de 72 horas. Uns trezentos por semana.")),
                                (_("Quando e por que nasceu"), _("Março de 2013. Greve, central pela metade, mais de três mil chamados na fila.")),
                                (_("Onde está"), _("No banco, num job às duas da manhã. Na tela ninguém acha.")),
                                (_("O que mudou depois"), _("Desde a semana 3, grava uma descrição padrão e o autor é “sistema”.")),
                                (_("O que quebra se mexer"), _("A fila de senha, o relatório mensal da diretoria e a hora do Norte.")),
                                (_("Quem sabe mais"), __("{jorge}. E você, desde a semana {n}.").format(n=wiki_encontro(4), **nomes)))),
                    ("chamado", None)]
        if pag == "trg":
            blocos = [("p", _("Fecha sozinha o chamado de senha que passa 72 horas sem resposta.")),
                      ("p", __("Nasceu em março de 2013, depois de uma greve. A central estava pela metade e a fila de senha passou de três mil chamados. O {jorge} escreveu numa quinta, testou no servidor da Tia Neide e subiu na sexta. Era para ser provisória.").format(**nomes))]
            if wiki_decidida():
                decisao = __("{b}Decisão da {rosangela}, semana 3:{/b}") if "data" in store.wiki_feito else __("{b}Decisão da {rosangela}:{/b}")
                blocos += [("nova", decisao.replace("{rosangela}", nomes["rosangela"]) + " " + __("a rotina fica. No campo Solução entra a frase “Encerrado automaticamente após 72 h sem retorno do solicitante”, e o autor aparece como “sistema”.")),
                           ("chamado", None)]
            return blocos
        if pag == "norte":
            return [("p", _("Em 2014 o servidor passou a gravar no horário de Brasília. Em Manaus o relógio está uma hora atrás. Por isso o relatório mostra 73 horas onde a regra diz 72.")),
                    ("tabela", (("{b}Manaus{/b}", _("73 h")), ("{b}Porto Velho{/b}", _("73 h")), ("{b}Belém{/b}", _("72 h, usa o horário de Brasília")))),
                    ("falta", __("{b}Quem decide:{/b}") + " " + (__("pergunta aberta para a {rosangela}, que cuida da central.").format(**nomes) if "dono" in store.wiki_feito else __("a definir")))]
        if pag == "neide":
            blocos = [("p", __("O servidor mais antigo do andar tem nome de gente. O {jorge} conta por quê.").format(**nomes))]
            if app_semana() == 8:
                blocos.append(("nova", __("12 visualizações. Dez são do {jorge}.").format(**nomes)))
            return blocos + [("falta", _("{b}Falta escrever:{/b} onde fica o rack, o que roda nele e para quem ligar se ele parar."))]
        return [("tabela", (("{b}" + __("Assunto") + "{/b}", "{b}" + __("O que quebra") + "{/b}", "{b}" + __("Segunda pessoa") + "{/b}"),
                            (_("Integração com o RH"), _("O bloqueio de quem sai da empresa"), nomes["kaua"]),
                            (_("Relatórios e a cópia na Tia Neide"), _("A reunião da diretoria, todo dia primeiro"), nomes["ingrid"]),
                            (_("Feriados no prazo"), _("O prazo do chamado, na virada do ano"), nomes["valeria"]),
                            (_("Rotina das 72 horas"), _("A fila de senha"), _("{b}Você{/b}")))),
                ("p", __("O {jorge} revisa um assunto por semana, até março.").format(**nomes))]

    def wiki_historico(pag):
        """[(quando, quem, o que fez)], a edição mais nova primeiro."""
        jorge, ingrid, kaua, valeria, rosangela = [__(n) for n in (NOME_CO_LEGADO, NOME_CO_QUALIDADE, NOME_CO_DEV, NOME_CO_MENTORA, NOME_CO_SUPERVISORA)]
        dupla = __("{nome} e você").format(nome=jorge)
        if pag == "instalar":
            return [(wiki_quando(1), kaua, __("acrescentou o passo 5, que só existia na máquina dele desde março"))]
        if pag == "trg":
            h = [(wiki_quando(2), valeria, __("criou a página com a data e o motivo que o {nome} contou").format(nome=jorge))]
            if wiki_decidida():
                h.insert(0, (wiki_quando(3), ingrid, __("registrou a decisão da {nome} e a exceção").format(nome=rosangela)))
            if wiki_encontro(4):
                h.insert(0, (wiki_quando(wiki_encontro(4)), dupla, __("reescreveram a página com seis perguntas")))
            return h
        if pag == "norte":
            return [(wiki_quando(wiki_encontro(4)), __("você"), __("passou a limpo o caderno: causa, impacto e dono"))]
        if pag == "neide":
            return [(wiki_quando(5), ingrid, __("gravou o causo com o {nome} e fez a página").format(nome=jorge))]
        return [(wiki_quando(wiki_encontro(5)), dupla, __("fizeram a lista e puseram uma segunda pessoa em cada assunto"))]

    def wiki_conversa(pag):
        """(id do contato, o que escreveu, pendência que dá para resolver, rótulo do botão)"""
        if pag == "instalar":
            return "co_dev", _("Quem chegou depois de mim travou aqui uma tarde inteira. Agora existe."), None, None
        if pag == "trg":
            if wiki_encontro(4):
                return "co_legado", _("Daqui a cinco anos alguém vai querer desligar isto numa sexta à tarde. Lê antes."), None, None
            if wiki_decidida():
                return ("co_qualidade", _("Obrigada. Com a data, dá para auditar."), None, _("✓ Data preenchida por você")) if "data" in store.wiki_feito else ("co_qualidade", _("Falta a data da decisão."), "data", _("Preencher: semana 3"))
            return "co_mentora", __("Se a gente deixar para depois, vira mais uma regra que só o {nome} sabe.").format(nome=__(NOME_CO_LEGADO)), None, None
        if pag == "norte":
            fala = _("“A definir” já é melhor do que piada. Pelo menos alguém vai perguntar quem.")
            if "dono" in store.wiki_feito:
                return "co_legado", fala, None, _("✓ Pergunta enviada")
            return "co_legado", fala, "dono", __("Perguntar à {nome}").format(nome=__(NOME_CO_SUPERVISORA))
        if pag == "neide":
            return "co_legado", _("Ficou divertido e inútil. Ninguém sabe o que fazer com aquilo."), None, None
        return "co_legado", _("Em 2008 eu era o SGC. Agora sou só um dos autores. Melhor assim."), None, None

    def wiki_completa(chave):
        if chave not in store.wiki_feito:
            store.wiki_feito = store.wiki_feito + [chave]

    def wiki_abre(pag):
        return [SetScreenVariable("pag", pag), SetScreenVariable("aba", "texto"), SetScreenVariable("chamado", False)]

screen wiki_link(rot, acao, nome, tam):
    button:
        style "app_b"
        id nome
        padding (10, 7)
        background pal_sublinhado("#0b4a94", "#0000", 2)
        hover_background app_fundo("#dbe7f5", "#0b4a94", "#0b4a94")
        action acao
        text rot style "app_t" size tam color "#0b4a94"

screen wiki_corpo(pag, aba, chamado, larg, tam):
    if aba == "hist":
        for quando, quem, fez in wiki_historico(pag):
            text ("{b}" + quando + "{/b}   {b}" + quem + "{/b} " + fez + ".") style "app_t" size tam color "#202122"
            add Solid("#d5d8dc") ysize 1
        text _("O trecho novo aparece com um risco ao lado do texto.") style "app_t" size tam color "#43474c"
    elif chamado:
        frame:
            style "empty"
            background pal_caixa("#ffffff", "#42283f", 2)
            padding (24, 20)
            xsize larg
            vbox:
                spacing 12
                text _("Chamado de reset de senha") style "app_t" size (tam + 2) bold True color "#202122"
                text _("Situação: Resolvido. Autor: sistema.") style "app_t" size tam color "#202122"
                text _("Solução: Encerrado automaticamente após 72 h sem retorno do solicitante.") style "app_t" size tam color "#202122"
                use wiki_link(_("Voltar para a página"), SetScreenVariable("chamado", False), "wiki_chamado_volta", tam)
    else:
        for tipo, conteudo in wiki_texto(pag):
            if tipo == "p":
                text conteudo style "app_t" size tam color "#202122"
            elif tipo == "lista":
                for i, linha in enumerate(conteudo):
                    text ("%d. " % (i + 1) + __(linha)) style "app_t" size tam color "#202122"
            elif tipo in ("nova", "falta"):
                frame:
                    style "empty"
                    background app_lado("#8a3a00" if tipo == "falta" else "#2f6f45", "#fdf0e2" if tipo == "falta" else "#0000")
                    padding (22, 8, 8, 8)
                    xsize larg
                    text conteudo style "app_t" size tam color "#202122"
            elif tipo == "campos":
                for titulo, texto in conteudo:
                    if larg > 560:
                        hbox:
                            spacing 14
                            text titulo style "app_t" size tam bold True color "#202122" xsize 190
                            text texto style "app_t" size tam color "#202122" xsize (larg - 204)
                    else:
                        vbox:
                            text titulo style "app_t" size tam bold True color "#202122"
                            text texto style "app_t" size tam color "#202122"
                    add Solid("#d5d8dc") ysize 1
            elif tipo == "tabela":
                vbox:
                    for i, linha in enumerate(conteudo):
                        $ l = larg // len(linha)
                        add Solid("#a2a9b1") ysize 1
                        hbox:
                            for celula in linha:
                                frame:
                                    style "empty"
                                    padding (8, 8)
                                    xsize l
                                    text celula style "app_t" size tam color "#202122"
                    add Solid("#a2a9b1") ysize 1
            elif tipo == "chamado":
                use wiki_link(_("Ver um chamado fechado por esta rotina"), SetScreenVariable("chamado", True), "wiki_chamado", tam)

screen wiki_pagina(pag, aba, chamado, larg, tam):
    $ quem, ultimo, quando, vale = wiki_ficha(pag)
    hbox:
        spacing 24
        for k, nome in (("texto", _("Página")), ("hist", _("Histórico"))):
            button:
                style "app_b"
                id ("wiki_aba_" + k)
                padding (6, 5, 6, 9)
                background pal_sublinhado("#202122" if aba == k else "#a2a9b1", "#0000", 5 if aba == k else 1)
                hover_background app_fundo("#e2ded4", "#0b4a94", "#0b4a94")
                action [SetScreenVariable("aba", k), SetScreenVariable("chamado", False)]
                alt (__(nome) + (". " + __("Escolhido") if aba == k else ""))
                text nome style "app_t" size tam bold (aba == k) color ("#202122" if aba == k else "#0b4a94")
    text WIKI_TITULOS[pag] id "wiki_titulo" style "app_t" size (tam + 10) color "#202122"
    text (__("Quem contou: {b}[quem]{/b}. Última edição: {b}[ultimo]{/b}, [quando].").replace("[quem]", quem).replace("[ultimo]", ultimo).replace("[quando]", quando) + "\n" + __("Vale para: [vale].").replace("[vale]", vale)) style "app_t" size (tam - 1) color "#43474c"
    add Solid("#a2a9b1") ysize 1
    use wiki_corpo(pag, aba, chamado, larg, tam)

screen wiki_lado(pag, paginas, larg, tam, edita):
    $ cid, fala, falta, botao = wiki_conversa(pag)
    text _("Conversa da página") style "app_t" size (tam + 2) bold True color "#202122"
    hbox:
        spacing 14
        add app_retrato(AMIGOS_DATA[cid]["portrait"], 60)
        vbox:
            xsize (larg - 74)
            text AMIGOS_DATA[cid]["name"] style "app_t" size tam bold True color "#202122"
            text fala id "wiki_fala" style "app_t" size tam color "#202122"
    if falta and edita:
        button:
            style "app_b"
            id ("wiki_completa_" + falta)
            xsize larg
            padding (14, 11)
            background app_contorno("#0b4a94", 2)
            hover_background app_fundo("#0b4a94")
            action Function(ui_manter_tela, wiki_completa, falta)
            text botao style "app_t" size tam color "#0b4a94" hover_color "#ffffff" xalign .5
    elif falta:
        text _("Dá para completar no notebook.") style "app_t" size tam color "#8a3a00"
    elif botao:
        text botao style "app_t" size tam bold True color "#2f6f45"
    $ citam = [p for p in WIKI_CITAM.get(pag, ()) if p in paginas]
    if citam:
        null height 14
        text _("Páginas que citam esta") style "app_t" size (tam + 1) bold True color "#202122"
        for p in citam:
            use wiki_link(WIKI_TITULOS[p], wiki_abre(p), "wiki_cita_" + p, tam)

screen app_wiki(aparelho="notebook"):
    modal True
    zorder 115
    $ paginas = wiki_paginas()
    default pag = None
    default aba = "texto"
    default chamado = False
    $ atual = pag if pag in paginas else paginas[0] if paginas else None
    $ faltam = len([p for p in paginas if wiki_falta(p)])
    $ conta = (__("1 página") if len(paginas) == 1 else __("{n} páginas").format(n=len(paginas))) + ", " + (__("nenhuma com pendência") if not faltam else __("{n} com pendência").format(n=faltam))
    if aparelho == "notebook":
        use app_notebook(_("Wiki da central")):
            add Solid("#ffffff")
            frame:
                style "empty"
                background Solid("#f3f1ec")
                padding (28, 12)
                xysize (1494, 66)
                text _("Wiki da central") style "app_t" size 30 bold True color "#202122" yalign .5
                text conta id "wiki_conta" style "app_t" size 23 color "#202122" align (1.0, .5)
            add Solid("#a2a9b1") pos (0, 66) xysize (1494, 1)
            if atual:
                hbox:
                    ypos 67
                    frame:
                        style "empty"
                        background Solid("#f3f1ec")
                        xysize (344, 829)
                        vbox:
                            null height 14
                            for p in paginas:
                                button:
                                    style "app_b"
                                    id ("wiki_pag_" + p)
                                    xsize 344
                                    padding (24, 11, 14, 11)
                                    background (Solid("#ffffff") if p == atual else Solid("#f3f1ec"))
                                    hover_background app_fundo("#e2ded4", "#0b4a94", "#0b4a94")
                                    action wiki_abre(p)
                                    alt (__(WIKI_TITULOS[p]) + (". " + __("falta completar") if wiki_falta(p) else "") + (". " + __("Escolhido") if p == atual else ""))
                                    vbox:
                                        text WIKI_TITULOS[p] style "app_t" size app_tam(22) bold (p == atual) underline (p != atual) color ("#202122" if p == atual else "#0b4a94")
                                        if wiki_falta(p):
                                            text _("falta completar") style "app_t" size 22 color "#8a3a00"
                    viewport:
                        id "wiki_rolagem"
                        xysize (794, 829)
                        mousewheel True
                        draggable True
                        pagekeys True
                        scrollbars "vertical"
                        style_prefix "app"
                        vscrollbar_keyboard_focus False
                        frame:
                            style "empty"
                            padding (34, 14, 20, 30)
                            vbox:
                                xsize 722
                                spacing 13
                                use wiki_pagina(atual, aba, chamado, 722, app_tam(23))
                    add Solid("#a2a9b1") xysize (1, 829)
                    frame:
                        style "empty"
                        padding (22, 18)
                        xysize (355, 829)
                        vbox:
                            spacing 12
                            use wiki_lado(atual, paginas, 310, app_tam(22), True)
            else:
                text _("Ninguém escreveu nada aqui ainda.") style "app_t" size 26 color "#202122" pos (40, 110)
    else:
        use celular_moldura(_("Wiki da central"), "#42283f", conta, "#ffffff"):
            add Solid("#ffffff")
            viewport:
                id "wiki_rolagem"
                xysize (612, 858)
                mousewheel True
                draggable True
                pagekeys True
                scrollbars "vertical"
                style_prefix "app"
                vscrollbar_keyboard_focus False
                frame:
                    style "empty"
                    padding (22, 14, 14, 30)
                    vbox:
                        xsize 566
                        spacing 12
                        if atual:
                            for p in paginas:
                                if p != atual:
                                    use wiki_link(WIKI_TITULOS[p], wiki_abre(p), "wiki_pag_" + p, app_tam(22))
                            if len(paginas) > 1:
                                add Solid("#a2a9b1") ysize 1
                            use wiki_pagina(atual, aba, chamado, 556, app_tam(22))
                            null height 8
                            use wiki_lado(atual, paginas, 556, app_tam(22), False)
