# J06: na segunda da semana 5, a Bia volta com um caso sobre a regra que a pessoa escreveu na semana 3.
# O texto antigo nunca é editado aqui. O que nasce desta conversa fica só em st_bia_revisao, e a
# resposta da Bia olha para o que a pessoa fez, nunca para a qualidade da frase.
default st_bia_revisao = None
default st_bia_editor = ""

init python:
    import re as _st_re

    ST_BIA_NENHUMA = "nenhuma"
    ST_BIA_NAO_SEI = "nao_sei"
    ST_BIA_CASO = _("Bia corrigiu o bandejão de R$ 45,00 para R$ 4,50. O valor mudou na lista, e o total continuou em R$ 105,00.")

    def st_bia_texto():
        """O que foi escrito na semana 3, do jeito que a pessoa digitou."""
        escrita = store.escritas.get(ST_ESCRITA_ID, {})
        return [desescapar_texto(escrita.get(c, "")) for c in ("req", "crit") if escrita.get(c, "").strip()]

    def st_bia_frases():
        # Só quebra onde há espaço depois do ponto: "R$ 4.50" continua inteiro.
        partes = [p.strip() for t in st_bia_texto() for p in _st_re.split(r"(?<=[.!?;])\s+|\n+", t)]
        return [p for p in partes if p]

    def st_bia_iniciar():
        store.st_bia_revisao = dict(frase=None, detalhe=False, acrescimo="", fim=None)
        store.st_bia_editor = ""

    def st_bia_marcar(frase):
        nova = dict(store.st_bia_revisao, frase=frase)
        # Quem não sabe ainda recebe mais um dado do caso, e pode marcar outra resposta depois.
        if frase == ST_BIA_NAO_SEI:
            nova["detalhe"] = True
        store.st_bia_revisao = nova

    def st_bia_fechar(fim):
        store.st_bia_revisao = dict(store.st_bia_revisao, fim=fim,
                                    acrescimo=store.st_bia_editor.strip() if fim == "completou" else "")

    def st_bia_resposta():
        """(mensagem da pessoa, resposta da Bia, comentário da Tainá)."""
        r = store.st_bia_revisao
        if r["fim"] == "completou":
            return (r["acrescimo"],
                    __("Vi que você completou! Vou testar com o bandejão e te conto.") if st_bia_texto()
                    else __("Recebi! Vou testar com o bandejão e te conto."),
                    _("Viu? Isso só apareceu quando ela usou. Comigo também é assim."))
        if r["frase"] == ST_BIA_NAO_SEI:
            return (__("Li de novo e ainda não sei se o meu texto responde isso."),
                    __("Tranquilo! Eu também fiquei um tempão olhando. Se acontecer de novo, eu te mando."),
                    _("Dizer que não sabe também ajuda. O caso fica guardado no notebook."))
        if r["frase"] == ST_BIA_NENHUMA:
            return (__("O meu texto ainda não fala do total."),
                    __("Tá certo! Quando você escrever, me manda que eu testo com o bandejão."),
                    _("Bom você ter visto. O caso fica guardado no notebook."))
        return (st_bia_frases()[r["frase"]],
                __("Entendi. Vou fazer a conta com essa frase do lado e te digo se deu pra usar."),
                _("Boa. Deixa ela testar. Se não servir, ela conta."))

    def st_bia_entregar(*linhas):
        """Guarda a troca na conversa da Bia, a mesma que o celular e o notebook abrem."""
        n = len(st_bia_mensagens())
        for i, (autor, texto) in enumerate(linhas, n):
            conversa_entregar("st_estudante", "st_bia_caso:%d" % i if i else "chega:st_bia_caso", autor, texto, lida=True)

    def st_bia_mensagens():
        return [m for m in conversa_mensagens("st_estudante") if m["id"].replace("chega:", "").startswith("st_bia_caso")]

    def st_bia_documentos():
        r = store.st_bia_revisao
        if not r or not r["fim"]:
            return []
        antigo = "\n".join(escapar_texto(t) for t in st_bia_texto()) or __("Você não escreveu nesta semana.")
        if r["fim"] == "completou":
            novo = escapar_texto(r["acrescimo"])
        elif r["fim"] == "depois":
            novo = __("Você deixou o caso guardado.")
        elif r["frase"] == ST_BIA_NAO_SEI:
            novo = __("Você ainda não sabe se o texto responde ao caso.")
        elif r["frase"] == ST_BIA_NENHUMA:
            novo = __("Você viu que nenhuma frase fala do total.")
        else:
            novo = __("Você manteve o texto. A frase que responde à Bia:") + "\n" + escapar_texto(st_bia_frases()[r["frase"]])
        corpo = __("Semana 3\n{antigo}\n\nSemana 5, depois do caso da Bia\n{novo}\n\nO caso\n{caso}").format(
            antigo=antigo, novo=novo, caso=__(ST_BIA_CASO))
        return [{"id": "st_doc_bia_caso", "titulo": _("Meu requisito e o caso da Bia"),
                 "origem": _("Conversa com a Bia"), "estado": _("Duas versões guardadas") if r["fim"] == "completou" and st_bia_texto() else _("Caso guardado"),
                 "corpo": corpo}]

    ST_DOCUMENTOS.append(st_bia_documentos)


label st_bia_volta:
    $ renpy.dynamic("rw_audio_activity", "_st_troca")
    show st_mentora neutral at planos_posicao(left_zoom)
    with dissolve
    $ st_bia_iniciar()
    if not st_escrita_concluida:
        if st_bia_texto():
            st_mentora "A Bia mandou um caso sobre corrigir gasto, e a nossa regra ainda tá no rascunho."
        else:
            st_mentora "A Bia mandou um caso sobre corrigir gasto. A gente ainda não tem essa regra escrita."
        menu (tipo="trabalho"):
            st_mentora "Quer escrever agora?"
            "Escrevo agora, com o caso dela do lado.":
                jump st_bia_volta.completar
            "Hoje não. Guarda o caso no notebook.":
                $ st_bia_fechar("depois")
                st_mentora "Pronto, guardei no notebook. Depois você vê com calma."
                return

    call mensagem_recebida_entrada("st_estudante") from _st_bia_volta_mensagem
    $ st_bia_entregar(("st_estudante", __("Égua, a Tainá me mostrou a regra que você escreveu!")), ("st_estudante", __("Hoje corrigi o bandejão no rascunho do Davi, de 45 pra 4,50. O valor mudou, mas o total continuou em 105.")), ("st_estudante", __("A sua regra fala disso?")))
    $ rw_audio_activity = True
    window hide
    call screen st_bia_celular(_("Eu disse que levava o seu texto. Ela leu e voltou com um caso."), _("Ver o caso ao lado do meu texto"), _("Deixar guardado"))
    if not _return:
        window auto
        $ rw_audio_activity = False
        $ st_bia_fechar("depois")
        st_mentora "Tá bom. O caso fica no notebook, junto com o seu texto."
        return

label st_bia_volta.comparar:
    $ rw_audio_activity = True
    window hide
    call screen st_bia_comparar
    if _return == "responder":
        $ st_bia_fechar("respondeu")
        jump st_bia_volta.responde

label st_bia_volta.completar:
    $ rw_audio_activity = True
    window hide
    call screen st_bia_completar
    if _return == "caso":
        jump st_bia_volta.comparar
    if _return == "depois":
        window auto
        $ rw_audio_activity = False
        $ st_bia_fechar("depois")
        st_mentora "Sem problema. O caso fica guardado no notebook."
        return
    $ st_bia_fechar("completou")

label st_bia_volta.responde:
    $ advance_minutes(10)
    $ _st_troca = st_bia_resposta()
    $ st_bia_entregar(("user", _st_troca[0]), ("st_estudante", _st_troca[1]))
    call screen st_bia_celular(_st_troca[2], _("Continuar"))
    window auto
    $ rw_audio_activity = False
    return


# As mensagens são as da conversa guardada; o balão é o do aplicativo Papo.
screen st_bia_celular(fala, rotulo, depois=None):
    modal True
    zorder 100
    use st_conversa_ao_lado("st_estudante", st_bia_mensagens(), _("Guardar") if depois else _("Continuar"), not depois, "st_bia")
    use st_fala_ao_lado("st_mentora", fala, rotulo, Return(True), "st_bia_seguir", (depois, Return(False), "st_bia_depois") if depois else None)

screen st_bia_comparar():
    modal True
    zorder 100
    on "show" action Function(renpy.retain_after_load)
    $ maior = texto_maior_ativo()
    $ tam = 32 if maior else 27
    $ r = st_bia_revisao
    $ opcoes = list(enumerate(st_bia_frases())) + [(ST_BIA_NENHUMA, _("Nenhuma frase fala do total.")), (ST_BIA_NAO_SEI, _("Não sei ainda."))]
    frame:
        style "nb_painel"
        pos (40, 40)
        xysize (1160, 1000)
        text _("A sua regra fala do total?") style "nb_titulo"
        text _("Marque a frase que responde à Bia.") style "nb_texto" size tam ypos 62
        viewport:
            id "st_bia_frases"
            ypos 116
            xysize (1064, 540)
            mousewheel True
            draggable True
            pagekeys True
            scrollbars "vertical"
            vscrollbar_unscrollable "hide"
            vscrollbar_base_bar Solid("#ffffff1a")
            vscrollbar_thumb Solid("#8b98a5")
            vbox:
                spacing 12
                for i, (valor, frase) in enumerate(opcoes):
                    $ marcada = r["frase"] == valor and r["frase"] is not None
                    button:
                        style "doc_botao"
                        id "st_bia_frase_%s" % valor
                        xsize 1030
                        padding (20, 14)
                        idle_background Solid("#fffefa")
                        selected marcada
                        default_focus (i == 0)
                        alt ((__("Marcada: ") if marcada else "") + __(frase).replace("[", "[["))
                        action Function(ui_manter_tela, st_bia_marcar, valor)
                        hbox:
                            spacing 14
                            fixed:
                                xysize (34, 34)
                                if marcada:
                                    text "✓" style "doc_botao_text" size 30 bold True
                            text __(frase).replace("{", "{{") style "doc_botao_text" size tam xmaximum 920 substitute False
        frame:
            style "nb_cartao"
            ypos 676
            ysize 140
            text st_bia_dica(r) id "st_bia_dica" style "nb_texto" size tam xmaximum 1000 yalign 0.5
        hbox:
            yalign 1.0
            spacing 20
            textbutton (_("Completar o texto")) style "nb_botao" text_size tam id "st_bia_completar" sensitive (r["frase"] is not None) action Return("completar")
            textbutton (_("Responder à Bia assim")) style "nb_botao" text_size tam id "st_bia_responder" sensitive (r["frase"] is not None) action Return("responder")
    fixed:
        pos ST_APARELHO
        xysize (646, 1042)
        use st_bia_app(r["detalhe"], tam)

init python:
    def st_bia_dica(r):
        if r["frase"] is None:
            return _("O jogo não corrige o seu texto. Ele guarda o que você concluir.")
        if r["frase"] == ST_BIA_NENHUMA:
            return _("Então falta uma parte. Você pode completar agora.")
        if r["frase"] == ST_BIA_NAO_SEI:
            return _("A Bia mandou mais uma coisa: a conta que ela fez, no pé da tela. Olha de novo o seu texto com essa conta do lado.")
        return _("Leia de novo com o caso ao lado: por essa frase, a Bia saberia o que esperar do total?")

screen st_bia_app(detalhe, tam):
    use celular_moldura(_("GranaGo"), APP_CORES["startup"]["cor"], sub=_("Celular da Bia"), fundo=APP_CORES["startup"]["papel"], voltar=_("Celular"), voltar_acao=NullAction(), voltar_id="st_bia_app", veu=False):
        frame:
            background None
            padding (16, 12)
            xsize 612
            vbox:
                spacing 12
                use produto_destaque("startup", _("Total do mês"), "R$\u00a0105,00", tam, fonte=gui.aparelho_text_font)
                for nome, meta, valor, icone in ((_("Bandejão"), _("corrigido, era R$ 45,00"), "4,50", "talher"), (_("Livros"), _("sebo do campus"), "40,00", "livro"), (_("Transporte"), _("ônibus"), "20,00", "onibus")):
                    use produto_linha("startup", icone):
                        hbox:
                            yalign 0.5
                            vbox:
                                xsize 300
                                text nome style "app_miudo_texto" size tam
                                text meta style "app_miudo_meta" size (tam - 5)
                            text ("R$\u00a0" + valor) style "app_miudo_texto" size tam bold True yalign 0.5 min_width 150 text_align 1.0
                if detalhe:
                    frame:
                        background rw_placa("#ffffff")
                        padding (20, 14)
                        xfill True
                        vbox:
                            text _("Conta da Bia") style "app_miudo_meta" size (tam - 5)
                            text _("4,50 + 40 + 20 = 64,50") style "app_miudo_texto" size tam bold True id "st_bia_conta"

screen st_bia_completar():
    modal True
    zorder 100
    on "show" action Function(renpy.retain_after_load)
    $ tam = 34 if texto_maior_ativo() else 28
    $ antigo = st_bia_texto()
    $ toque = teclado_virtual_ativo()
    $ pronto = bool(st_bia_editor.strip())
    $ dica = _("Ao confirmar a correção, ...")
    # Antes dos botões na ordem de desenho: Enter no campo não faz nada, e num botão em foco funciona.
    key "K_RETURN" action NullAction()
    key "K_KP_ENTER" action NullAction()
    add Solid("#101f24d9")
    frame:
        style "doc_painel"
        align (0.5, 0.5)
        xysize (1500, 960)
        fixed:
            text (_("Completar o requisito") if antigo else _("Escrever o requisito")) style "doc_titulo"
            text (_("Escrito na semana 3") if antigo else _("O caso da Bia")) style "doc_meta" size (tam - 4) ypos 62
            frame:
                style "doc_margem"
                ypos 104
                ysize 330
                viewport:
                    id "st_bia_antigo"
                    mousewheel True
                    draggable True
                    pagekeys True
                    scrollbars "vertical"
                    vscrollbar_unscrollable "hide"
                    vscrollbar_base_bar Solid("#cfd8d2")
                    vscrollbar_thumb Solid("#426a59")
                    vbox:
                        spacing 18
                        if st_escrita_concluida:
                            for trecho in antigo:
                                text trecho.replace("{", "{{") style "doc_texto" size tam xmaximum 1330 substitute False
                        else:
                            text ST_BIA_CASO style "doc_texto" size tam xmaximum 1330
                            for trecho in antigo:
                                text trecho.replace("{", "{{") style "doc_texto" size tam xmaximum 1330 substitute False
            text _("O que falta dizer sobre o total?") style "doc_secao" size tam ypos 458
            frame:
                background Solid("#e0e8e2")
                padding (3, 3)
                ypos 506
                xfill True
                if toque:
                    button:
                        id "input"
                        style "doc_folha"
                        ysize 220
                        xfill True
                        hover_background Solid("#eef4ef")
                        alt (__("Editar: ") + (st_bia_editor.replace("[", "[[") or __(dica)))
                        action Show("editor_toque", alvo=VariableInputValue("st_bia_editor", default=False), titulo=_("O que falta dizer sobre o total?"), limite=400, excluir="")
                        text (st_bia_editor.replace("{", "{{") or __(dica)) size tam color ("#24332f" if st_bia_editor else "#5d6e67") xmaximum 1330 substitute False
                else:
                    frame:
                        style "doc_folha"
                        ysize 220
                        if not st_bia_editor:
                            text dica style "doc_meta" size tam
                        input:
                            id "input"
                            value VariableInputValue("st_bia_editor", returnable=False)
                            length 400
                            exclude ""
                            size tam
                            color "#24332f"
                            xmaximum 1330
            if not toque:
                text _("Tab sai do campo. Para guardar, use o botão ou Ctrl + Enter.") style "doc_meta" size (tam - 6) ypos 744
            hbox:
                yalign 1.0
                spacing 24
                if st_escrita_concluida:
                    textbutton _("Voltar ao caso") style "doc_botao" text_size tam id "st_bia_ao_caso" action Return("caso")
                else:
                    textbutton _("Deixar para depois") style "doc_botao" text_size tam id "st_bia_ao_caso" action Return("depois")
                textbutton _("Guardar e responder à Bia") style "doc_botao" text_size tam id "st_bia_guardar" sensitive pronto action Return("guardar")
    # O campo de texto prende as setas para cima e para baixo: sem isto, o teclado não chega aos botões.
    key ["K_TAB", "K_DOWN"] action Function(renpy.display.focus.focus_ordered, 1)
    key ["shift_K_TAB", "K_UP"] action Function(renpy.display.focus.focus_ordered, -1)
    if pronto:
        key "ctrl_K_RETURN" action Return("guardar")
