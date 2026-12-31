# C06: terça da semana 6, à noite. A cópia de teste da bancada vai para o celular, e o Rafa pede para
# dividir a conta da casa. O que acontece depende da versão escolhida de manhã: a A tira o gasto antes
# da resposta; a B espera, mas a lista não diz quem pagou.
default st_ensaio_casa = None

init python:
    ST_CASA_RECIBOS = {"ME-01": _("[NOME_NPC_ROOMMATE] pagou"), "GA-01": _("Você pagou")}

    def st_casa_iniciar():
        store.st_ensaio_casa = dict(uso=None, passos=[("abriu",)], conta=None, centavos=0, erro=None,
                                    sumiu=None, relato=None, cancelou=False, esperava=None)

    def st_casa_fase():
        versao = st_candidata_efetiva()
        amostra = st_amostra_granago("rafa")
        # O café já estava no celular. Mercado e gás só entram quando a pessoa lança.
        return dict(linhas=amostra[:1], contas={l["id"]: l for l in amostra[1:]}, versao=versao,
                    patch="abrir" if versao == "A" else "confirmar", ordem=("total", "lancamentos", "acoes"),
                    acoes=("lancar", "abrir", "cancelar", "confirmar", "desfazer"), reenvio_unico=True)

    def st_casa_vista():
        return st_vista_granago("st_casa", st_casa_fase(), _("Cópia de teste"), "frasco", st_casa_operar, st_ensaio_casa["uso"])

    def st_casa_lancadas(uso):
        ids = [l["id"] for l in uso["linhas"]]
        return [c for c in ST_CASA_RECIBOS if c in ids]

    def st_casa_operar(uso, fase, acao, valor=None):
        """O aplicativo é o mesmo. A cena só guarda os passos e troca a folha de lançar."""
        e = deepcopy(store.st_ensaio_casa)
        total = lambda: sum(l["valor"] for l in uso["linhas"])
        if acao == "conta":
            e.update(conta=valor, erro=None)
        elif acao == "tecla":
            e.update(centavos=min(e["centavos"] * 10 + valor, 9999999), erro=None)
        elif acao == "apagar":
            e.update(centavos=e["centavos"] // 10, erro=None)
        elif acao == "lancar":
            conta = fase["contas"].get(e["conta"])
            if conta is None:
                e["erro"] = _("Escolha o que foi.")
            elif not e["centavos"]:
                e["erro"] = _("O valor precisa ser maior que zero.")
            elif conta["id"] in st_casa_lancadas(uso):
                e["erro"] = _("Esse gasto já está na lista.")
            elif e["centavos"] != conta["valor"]:
                e["erro"] = __("Confira: no recibo está {valor}.").format(valor=app_st_dinheiro(conta["valor"]))
            else:
                uso["linhas"].append(dict(conta))
                uso.update(tela="lista", aviso=None)
                e["passos"].append(("lancou", conta["id"]))
                e.update(conta=None, centavos=0, erro=None)
        else:
            alvo = uso["pendente"]
            antes = total()
            if not app_st_operar(uso, fase, acao, valor):
                return False
            if acao == "abrir":
                e["antes"] = antes
                e["passos"].append(("abrir", valor))
            elif acao == "cancelar":
                e["passos"].append(("cancelar",))
                e["cancelou"] = True
                if total() != e["antes"]:
                    e["passos"].append(("total", e["antes"], total()))
                    e["sumiu"] = alvo
                    # O relato é o da primeira perda, com o que é preciso fazer para ela acontecer de novo.
                    e["relato"] = e["relato"] or st_casa_relatar(uso, alvo, e["antes"], total())
            elif acao == "confirmar":
                e["passos"].append(("confirmar", alvo))
            elif acao == "desfazer":
                e["passos"].append(("desfazer",))
            elif acao == "novo":
                e.update(conta=None, centavos=0, erro=None)
        e["uso"] = uso
        store.st_ensaio_casa = e
        return False

    def st_casa_nome(id):
        return __(next(l["nome"] for l in st_amostra_granago("rafa") if l["id"] == id))

    def st_casa_passo(p):
        valor = {l["id"]: l["valor"] for l in st_amostra_granago("rafa")}
        if p[0] == "abriu":
            return __("Abriu o GranaGo")
        if p[0] == "lancou":
            return __("Lançou {nome}, {valor}").format(nome=st_casa_nome(p[1]), valor=app_st_dinheiro(valor[p[1]]))
        if p[0] == "abrir":
            return __("Tocou em Excluir em {nome}, {valor}").format(nome=st_casa_nome(p[1]), valor=app_st_dinheiro(valor[p[1]]))
        if p[0] == "cancelar":
            return __("Tocou em Cancelar")
        if p[0] == "confirmar":
            return __("Confirmou a exclusão de {nome}").format(nome=st_casa_nome(p[1]))
        if p[0] == "desfazer":
            return __("Tocou em Desfazer")
        return __("O total foi de {antes} para {depois}").format(antes=app_st_dinheiro(p[1]), depois=app_st_dinheiro(p[2]))

    def st_casa_relatar(uso, alvo, antes, depois):
        """Da cópia recém-aberta até o gasto sumir: o que estava na lista, a exclusão e o cancelamento."""
        tinha = [l["id"] for l in uso["linhas"]] + [alvo]
        passos = [("abriu",)]
        if "CA-01" not in tinha:
            passos += [("abrir", "CA-01"), ("confirmar", "CA-01")]
        ordem = [p[1] for p in reversed(store.st_ensaio_casa["passos"]) if p[0] == "lancou"]
        passos += [("lancou", c) for c in sorted(set(ordem) & set(tinha), key=ordem.index, reverse=True)]
        return passos + [("abrir", alvo), ("cancelar",), ("total", antes, depois)]

    def st_casa_passos():
        return [st_casa_passo(p) for p in st_ensaio_casa["relato"] or []]

    def st_casa_fala(uso):
        e = st_ensaio_casa
        if e["sumiu"] and e["sumiu"] in [l["id"] for l in uso["linhas"]]:
            return _("Agora voltou, porque você lançou de novo. Mas ele sumiu sem ninguém mandar. Não quer contar isso pra alguém do trabalho?")
        if e["sumiu"]:
            return __("Ué, cadê o {nome}? Eu vi você cancelar!").format(nome=st_casa_nome(e["sumiu"]).lower())
        if uso["pendente"] == "ME-01":
            return _("Não, pera. Foi 62 mesmo, tá aqui no recibo. Cancela!")
        if uso["pendente"]:
            return _("Esse não, o mercado! Cancela aí.")
        if uso["tela"] == "novo":
            return _("Mercado, 62. Gás, 38. Os recibos tão aí na mesa.")
        lancadas = st_casa_lancadas(uso)
        if e["cancelou"] and len(lancadas) == 2:
            return _("Cancelou e ficou tudo aí. Boa! Só que ele não diz que o mercado fui eu que paguei. Dá pra pôr isso?")
        if any(p[0] == "confirmar" for p in e["passos"]) and len(lancadas) < 2:
            return _("Era pra cancelar! Toca em Desfazer, ou lança de novo.")
        if len(lancadas) == 2:
            return _("Lançou os dois? Ih, acho que o mercado foi 60. Apaga ele, que a gente põe de novo.")
        if lancadas:
            return _("Falta um. Um fui eu que paguei, o outro foi você.")
        return _("São dois: o mercado, que fui eu, e o gás, que foi você.")


label st_rafa_cozinha:
    $ renpy.dynamic("rw_audio_activity", "_st_fim")
    $ time_at_least(21, 35)
    scene bg cozinha_noite_mesa
    show npc_roommate retorno_positive at sa_lugar(right_zoom)
    with fade
    "{i}Na cozinha, [NOME_NPC_ROOMMATE] separa dois recibos amassados do lado do fogão.{/i}"
    npc_roommate "Fiz o mercado e você pagou o gás. Lança aí no seu aplicativo, pra gente dividir?"
    menu (tipo="vida"):
        "Boa. Vou abrir a cópia de teste.":
            pass
        "Hoje não. Divide na sua planilha?":
            $ st_resultado_rafa("recusou")
            show npc_roommate retorno at sa_lugar(right_zoom)
            npc_roommate "Beleza. A planilha nunca me deixou na mão. Só me deixou acordado."
            hide npc_roommate
            with dissolve
            return

    $ rw_app_apresentar("copia_rafa", "startup", 6)
    $ st_casa_iniciar()
    show npc_roommate retorno at sa_lugar(left_zoom)
    with dissolve
    $ rw_audio_activity = True
    window hide
    call screen st_casa_celular
    if _return == "marcar":
        call screen st_casa_marcar
    $ _st_fim = _return
    window auto
    $ rw_audio_activity = False
    if _st_fim != "guardou":
        $ st_casa_esperar(None)
    $ advance_minutes(10)
    show npc_roommate retorno at sa_lugar(left_zoom)
    if _st_fim == "guardou":
        npc_roommate "Você anotou tudo isso enquanto mexia?"
        "{i}O aplicativo anotou. Você só disse o que esperava. Amanhã, o Davi vê.{/i}"
        show npc_roommate retorno_positive
        npc_roommate "Então por hoje vai na planilha mesmo. Você me deve doze reais."
    elif st_ensaio_casa["sumiu"]:
        $ st_resultado_rafa("testou")
        npc_roommate "Tá vendo? Na planilha, se sumir, fui eu que apaguei."
        "{i}Ele divide na planilha: cinquenta para cada um. Você deve doze reais.{/i}"
    else:
        $ st_resultado_rafa("testou")
        if len(st_casa_lancadas(st_ensaio_casa["uso"] or {"linhas": []})) == 2:
            show npc_roommate retorno_positive
            npc_roommate "Paguei 62, você pagou 38. Dá cinquenta pra cada, então você me deve doze. Bateu com a planilha!"
            if st_ensaio_casa["cancelou"]:
                "{i}No caderno, você escreve o pedido dele: “mostrar quem pagou”. Não é defeito. É uma coisa que ninguém tinha perguntado.{/i}"
        else:
            npc_roommate "Deixa, eu fecho na planilha. Deu doze pra você me pagar."
    hide npc_roommate
    with dissolve
    return


# Quarta de manhã: só acontece para quem guardou o relato.
label st_rafa_quarta:
    if not st_ensaio_casa or not st_ensaio_casa["esperava"]:
        return
    $ cena_dia("quarta")
    $ renpy.dynamic("_st_versao")
    $ set_time(9, 30)
    $ set_available("st_mentora", "st_ceo", "st_estudante")
    play music music_office_concentrated_1 fadein 1.0
    $ cam25_corta()
    scene bg startup_coworking_janela
    show st_mobile neutral at planos_posicao(right_zoom)
    with fade
    "{i}Quarta-feira, nove e meia. Davi lê o seu relato de pé, com a mochila ainda nas costas.{/i}"
    show screen leitura_papel(_("Problema marcado na República"), "\n".join("%d. %s" % (i + 1, p) for i, p in enumerate(st_casa_passos())), __("Esperava: ") + __(ST_CASA_ESPERADO[st_ensaio_casa["esperava"]]), x=150, y=118, largura=820, rotulo=_("Sua resposta"))
    with dissolve
    st_mobile "Mano, com os passos eu consigo repetir. Bora consertar?"
    menu (tipo="trabalho", coluna=(1330, 900)):
        "Bora. Primeiro repete igual, depois a gente mexe.":
            st_mobile "Fechou. Eu toco, você olha o total."
        "Mostra onde ele apaga antes da resposta.":
            "{i}Davi aponta uma linha: a função tira o gasto da lista na hora de abrir a pergunta. A resposta só chega depois.{/i}"
            st_mobile "Tá aqui, ó. Agora roda, que eu quero ver isso acontecendo."
    hide screen leitura_papel
    with dissolve
    call teste_animado("st_excluir") from _st_rafa_teste
    $ _st_versao = _return
    if _st_versao == "B":
        $ st_resultado_rafa("conserto")
        $ advance_minutes(70)
        st_mobile "Trocado! Agora ele só tira da lista depois que a pessoa confirma. Pus o seu relato no PR, com os passos e tudo."
    else:
        $ st_resultado_rafa("testou")
        st_mobile "Então fica como tá. Deixo o seu relato preso no cartão, pra ninguém dizer que não sabia."
    hide st_mobile
    with dissolve
    if st_rafa_resultado != "conserto":
        return

    # A conta fecha na cozinha, já com a cópia trocada.
    $ set_time(20, 10)
    $ set_available("all")
    play music music_home_reflecting fadein 1.5
    scene bg cozinha_noite_mesa
    show npc_roommate retorno at sa_lugar(left_zoom)
    with fade
    $ st_casa_conferir()
    $ renpy.dynamic("rw_audio_activity")
    $ rw_audio_activity = True
    window hide
    call screen st_casa_celular(True)
    window auto
    $ rw_audio_activity = False
    show npc_roommate retorno_positive
    if st_ensaio_casa["cancelou"]:
        npc_roommate "Tá bom, vai. Talvez eu aposente a planilha. Talvez!"
    else:
        npc_roommate "Bateu com a planilha. Mas eu vou manter as duas até o fim do mês, tá?"
    hide npc_roommate
    with dissolve
    return


init python:
    ST_CASA_ESPERADO = {
        "ficar": _("O gasto continuar na lista."),
        "avisar": _("O aplicativo avisar antes de apagar."),
        "estranho": _("Não sei dizer. Só achei estranho."),
    }

    def st_casa_conferir():
        """A visita de quarta reabre a cópia trocada com as três contas lançadas."""
        fase = st_casa_fase()
        novo = dict(st_ensaio_casa, sumiu=None, cancelou=False, passos=[("abriu",)], conta=None, centavos=0, erro=None)
        novo["uso"] = app_st_inicio(fase, st_amostra_granago("rafa"))
        store.st_ensaio_casa = novo

    def st_casa_esperar(valor):
        store.st_ensaio_casa = dict(st_ensaio_casa, esperava=valor)

    def st_casa_fala_volta(uso):
        if uso["pendente"]:
            return _("Agora cancela. Vai, coragem.")
        if st_ensaio_casa["cancelou"]:
            return _("Cancelou e ficou!")
        return _("Paguei 62, você pagou 38. Dá cinquenta pra cada, então você me deve doze. Tenta apagar o mercado e desistir, igual ontem.")


# Os recibos ficam à vista porque a pessoa copia os valores deles.
screen st_casa_recibos():
    $ tam = 34 if texto_maior_ativo() else 28
    for (id, quem), (x, y, giro) in zip(ST_CASA_RECIBOS.items(), ((770, 60, -3), (860, 330, 2))):
        frame:
            style "doc_folha"
            pos (x, y)
            xsize 340
            at transform:
                rotate giro
                rotate_pad False
            vbox:
                spacing 6
                text st_casa_nome(id) style "doc_secao" size tam
                text quem style "doc_texto" size (tam - 3)
                text app_st_dinheiro(st_casa_fase()["contas"][id]["valor"]) style "doc_texto" size (tam + 8) bold True

screen st_casa_celular(volta=False):
    modal True
    zorder 100
    on "show" action Function(renpy.retain_after_load)
    $ vista = st_casa_vista()
    $ uso = vista["uso"]
    $ tam = 32 if texto_maior_ativo() else 27
    $ novo = uso["tela"] == "novo"
    $ recuo = app_toque(vista, app_st_operar, "cancelar") if uso["pendente"] else app_toque(vista, app_st_operar, "tela", "lista") if novo else Return("saiu")
    if not volta:
        use st_casa_recibos
    fixed:
        pos ST_APARELHO
        xysize (646, 1042)
        use celular_moldura(_("GranaGo"), APP_CORES["startup"]["cor"], sub=(_("Cópia de teste corrigida") if volta else __(vista["lado"]["rotulo"])), fundo=APP_CORES["startup"]["papel"], voltar=(_("Cancelar") if uso["pendente"] else _("Voltar") if novo else _("Guardar")), voltar_acao=recuo, voltar_id="st_casa_voltar", veu=False):
            if novo:
                use st_casa_lancar(vista, tam)
            else:
                use app_granago(vista, tam)
    # O relato só existe quando algo saiu errado, mas o botão é o mesmo para tudo que a pessoa estranhar.
    if uso["pendente"] or novo:
        use st_fala_ao_lado("npc_roommate", st_casa_fala_volta(uso) if volta else st_casa_fala(uso))
    elif volta or not st_ensaio_casa["sumiu"]:
        use st_fala_ao_lado("npc_roommate", st_casa_fala_volta(uso) if volta else st_casa_fala(uso), _("Guardar o celular"), Return("saiu"), "st_casa_guardar")
    else:
        use st_fala_ao_lado("npc_roommate", st_casa_fala(uso), _("Marcar problema"), Return("marcar"), "st_casa_problema", (_("Guardar o celular"), Return("saiu"), "st_casa_guardar"))

screen st_casa_lancar(vista, tam):
    $ e = st_ensaio_casa
    $ operar = renpy.partial(app_toque, vista, app_st_operar)
    for n in range(10):
        key ("K_%d" % n) action operar("tecla", n)
        key ("K_KP%d" % n) action operar("tecla", n)
    key "K_BACKSPACE" action operar("apagar")
    frame:
        background None
        padding (24, 18)
        vbox:
            spacing 14
            xsize 564
            text _("O que foi?") style "miudo_titulo" size (tam + 2)
            hbox:
                spacing 12
                for i, (id, conta) in enumerate(vista["fase"]["contas"].items()):
                    textbutton __(conta["nome"]):
                        style "miudo_botao"
                        text_style "miudo_texto"
                        text_size tam
                        xsize 276
                        id "st_casa_conta_" + id
                        default_focus (i == 0)
                        selected (e["conta"] == id)
                        action operar("conta", id)
            text _("Valor") style "miudo_texto" size tam
            text app_st_dinheiro(e["centavos"]) style "miudo_titulo" size (tam + 26) id "st_casa_valor"
            fixed:
                ysize 78
                if e["erro"]:
                    text e["erro"] style "miudo_texto" color "#8f1d2c" bold True size (tam - 1) xmaximum 560 id "st_casa_erro"
                else:
                    text _("Os dois últimos números são os centavos.") style "miudo_meta" size (tam - 2) xmaximum 560
    grid 3 4:
        pos (20, 420)
        spacing 8
        for tecla in (1, 2, 3, 4, 5, 6, 7, 8, 9, "apagar", 0, "lancar"):
            textbutton (_("Apagar") if tecla == "apagar" else _("Lançar") if tecla == "lancar" else str(tecla)):
                style ("miudo_principal" if tecla == "lancar" else "app_st_claro")
                text_size (tam if isinstance(tecla, str) else tam + 8)
                xysize (185, 96)
                text_align (0.5, 0.5)
                id "st_casa_tecla_%s" % tecla
                action (operar(tecla) if isinstance(tecla, str) else operar("tecla", tecla))

screen st_casa_marcar():
    modal True
    zorder 110
    on "show" action Function(renpy.retain_after_load)
    key "game_menu" action Return("saiu")
    $ tam = 32 if texto_maior_ativo() else 27
    $ e = st_ensaio_casa
    add Solid("#080b12b8")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xysize (1320, 1000)
        text _("Marcar problema") style "nb_titulo"
        text _("Os passos foram guardados enquanto você usava o aplicativo.") style "nb_dica" size (tam - 2) ypos 58
        frame:
            style "doc_folha"
            ypos 104
            ysize 400
            vbox:
                spacing 4
                for i, passo in enumerate(st_casa_passos()):
                    text "[i+1]. [passo]" style "doc_texto" size (tam - 1)
        text _("O que você esperava que acontecesse?") style "nb_secao" size tam ypos 530
        vbox:
            ypos 582
            spacing 12
            for i, (valor, texto) in enumerate(ST_CASA_ESPERADO.items()):
                textbutton (("✓ " if e["esperava"] == valor else "") + __(texto)):
                    style "nb_botao"
                    text_size tam
                    xfill True
                    id "st_casa_esperava_" + valor
                    default_focus (i == 0)
                    selected (e["esperava"] == valor)
                    action Function(ui_manter_tela, st_casa_esperar, valor)
        hbox:
            yalign 1.0
            spacing 24
            textbutton _("Sair sem registrar") style "nb_botao" text_size tam id "st_casa_sair" action Return("saiu")
            textbutton _("Guardar para mostrar ao Davi") style "nb_botao" text_size tam id "st_casa_relatar" sensitive bool(e["esperava"]) action Return("guardou")
