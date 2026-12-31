# O celular ao lado de quem conversa: a pessoa segue em cena à esquerda, o aparelho fica à direita
# e a fala ocupa o pé da tela até ele. J09, C06, J01 e J12 usam a mesma composição.
# A caixa e o modo só texto são os da tela say, na largura que sobra.
define ST_FALA_LARGURA = 1150
# O aparelho cobre o relógio do canto: a hora que vale ali é a dele.
define ST_APARELHO = (1262, 4)

init python:
    def st_moldura_fala(altura):
        return Fixed(Solid("#192c32f5"),
                     Frame(Crop((18, 77, 2138, 571), "images/evolucao/ui/dialogue_frame.png"), 38, 38),
                     xysize=(ST_FALA_LARGURA, altura))

    def st_vista_granago(chave, fase, rotulo, icone, operar, uso=None):
        """Uma vista de app_granago fora do aplicativo do celular: a mesma tela, com o estado da cena."""
        fase = dict({"acoes": (), "ordem": ("total", "lancamentos")}, **fase)
        lado = app_lado(chave, rotulo, rotulo, icone, fase, app_st_inicio(fase), [])
        return dict(rota="startup", aparelho="celular", lados=[lado], lado=lado, fase=fase, chave=chave,
                    operar=operar, uso=uso or lado["inicio"])

    # ---------- J09: o rascunho antes das apresentações ----------
    def st_rascunho_vista():
        fase = dict(st_rascunho_granago(), acoes=("abrir", "cancelar", "confirmar", "desfazer"))
        return st_vista_granago("st_rascunho", fase, _("Rascunho interno"), "lapis", st_rascunho_operar, st_rascunho_uso)

    def st_rascunho_operar(uso, fase, acao, valor=None):
        if app_st_operar(uso, fase, acao, valor):
            uso.setdefault("toque", (acao, valor))
            if acao == "abrir":
                uso["apagou"] = valor
            store.st_rascunho_uso = uso
        # Nada vai para rw_app_uso: o estado é da cena, não do aplicativo do celular.
        return False

    def st_rascunho_fala(uso, de_novo):
        if uso["pendente"]:
            return _("Pode responder o que quiser. Mas espia o total ali em cima.")
        if uso.get("apagou"):
            return _("E aí? Olha a lista e o total antes de me responder.")
        if uso["aberto"]:
            return _("Abriu, mas ainda não apagou. Procura mais um pouco.")
        if de_novo:
            return _("Vai lá. Dessa vez, guarda o total na cabeça antes de tocar em qualquer coisa.")
        return _("O almoço entrou duas vezes. Tenta apagar um deles e me diz o que achou estranho.")

    def st_cor_de(quem):
        """A cor do nome, a mesma que a caixa de fala usa."""
        return getattr(store, quem).who_args["color"]


# rotulo é o botão que encerra; sem ele, a cena segue pelo que a pessoa fizer no aparelho.
# outro: (rótulo, ação, id) de um segundo botão, à esquerda do primeiro.
screen st_fala_ao_lado(quem, fala, rotulo=None, acao=None, wid=None, outro=None, lado=(1262, 1908)):
    $ maior = texto_maior_ativo()
    $ altura = altura_caixa_fala(maior)
    $ so_texto = fala_so_texto()
    $ borda = fala_borda()
    if so_texto:
        # A sombra passa por trás do que está ao lado: escurece a cena, não o aparelho.
        add Transform(fala_sombra(altura), crop=(0, 0, lado[0], altura + 42 + FALA_SOMBRA_CIMA))
        add Transform(fala_sombra(altura), crop=(lado[1], 0, 1920 - lado[1], altura + 42 + FALA_SOMBRA_CIMA)) xpos lado[1]
    fixed:
        pos (40, 1038 - altura)
        xysize (ST_FALA_LARGURA, altura)
        if not so_texto:
            add st_moldura_fala(altura)
        text im_nome(quem):
            style "say_label"
            pos (60 - borda, 30 - borda)
            yanchor 0.0
            size (40 if maior else 34)
            color (destaque_cor(st_cor_de(quem), FALA_FUNDO) if so_texto else st_cor_de(quem))
            outlines fala_contorno()
        text fala:
            id "st_fala_ao_lado"
            style "say_dialogue"
            pos (60 - borda, 84 - borda)
            xsize (ST_FALA_LARGURA - 120 + 2 * borda)
            size (tamanho_texto_maior(gui.text_size, 42) if maior else gui.text_size)
            color "#f5f0e7"
            outlines fala_contorno()
        if rotulo:
            hbox:
                align (1.0, 1.0)
                offset (-44, -34)
                spacing 18
                if outro:
                    textbutton outro[0] id outro[2] style "painel_botao" text_size (32 if maior else 27) action outro[1]
                textbutton rotulo id wid style "painel_botao" text_size (32 if maior else 27) action acao

screen st_rascunho(de_novo=False):
    modal True
    zorder 100
    $ vista = st_rascunho_vista()
    $ tam = 32 if texto_maior_ativo() else 27
    $ pendente = vista["uso"]["pendente"]
    $ devolver = app_toque(vista, st_rascunho_operar, "cancelar") if pendente else Return()
    fixed:
        pos ST_APARELHO
        xysize (646, 1042)
        use celular_moldura(_("GranaGo"), APP_CORES["startup"]["cor"], sub=__(vista["lado"]["rotulo"]), fundo=APP_CORES["startup"]["papel"], voltar=(_("Cancelar") if pendente else _("Devolver")), voltar_acao=devolver, voltar_id="st_rascunho_voltar", veu=False):
            use app_granago(vista, tam)
    use st_fala_ao_lado("st_mentora", st_rascunho_fala(vista["uso"], de_novo), None if pendente else _("Devolver o celular"), Return(), "st_rascunho_devolver")


# O papo com um contato, no mesmo lugar da tela em que J09 e C06 mostram o aplicativo.
screen st_conversa_ao_lado(cid, mensagens, voltar, resposta, wid):
    $ tam = 32 if texto_maior_ativo() else 27
    fixed:
        pos ST_APARELHO
        xysize (646, 1042)
        use celular_moldura(im_nome(cid), cel_cor(), sub=_("Papo"), fundo="#eef1f4", voltar=voltar, voltar_acao=Return(resposta), voltar_id=wid + "_fechar", veu=False):
            viewport:
                id (wid + "_mensagens")
                pos (20, 14)
                xysize (572, 780)
                yinitial 1.0
                draggable True
                mousewheel True
                pagekeys True
                vbox:
                    spacing 10
                    xsize 572
                    for indice, mensagem in enumerate(mensagens):
                        use chat_balao(mensagem, indice, mensagens, tam)
