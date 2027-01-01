default selected_contact_description = ""

# A linha embaixo do nome. Quem tem oito frases usa uma por semana. Para os outros, manda a agenda da
# cidade (data/intermissoes_*.rpy); sem frase dela, vale uma destas quatro, uma a cada duas semanas.
define CEL_RECADOS = {
    "joice": (_("na mesa do campus, com o caderno"), _("cortando molde"), _("caçando botão verde"),
              _("passando desenho a limpo"), _("esperando a chuva dar uma trégua"), _("com desenho espalhado pela casa"),
              _("terminando mais um desenho"), _("arrumando a mesa de costura")),
    "npc_roommate": (_("fazendo café"), _("na planilha"), _("lavando a louça, juro"), _("de pijama até tarde"),
                     _("procurando a chave"), _("fugindo da pia"), _("estudando para a prova"), _("fazendo café de novo")),
    "developer_requirements": (_("relendo as perguntas da entrevista"), _("marcando o que ficou pendente"),
                               _("conferindo um pedido com as médicas"), _("lendo a lista em voz alta")),
    "developer_coding": (_("disputando o cabo do monitor"), _("de fone, no meio de um erro"),
                         _("programando, volta já"), _("anotando para não esquecer")),
    "developer_management": (_("arrumando a pauta da daily"), _("refazendo o cronograma"),
                             _("contando os dias da entrega"), _("ensaiando a apresentação")),
    "developer_ai": (_("com uma ideia nova"), _("testando uma ideia, sem atrasar nada"),
                     _("procurando plateia para uma piada"), _("ensaiando uma explicação")),
    "developer_quality": (_("lendo o que ninguém leu"), _("com a caneta vermelha na mão"),
                          _("conferindo duas vezes"), _("na última revisão, a penúltima")),
    "developer_project": (_("desenhando caixinhas no quadro"), _("comparando dois desenhos"),
                          _("de olho no banco de dados"), _("testando se a cópia volta")),
    "developer_security": (_("lendo as regras de acesso"), _("devagar, de propósito"),
                           _("trocando uma senha fraca"), _("perguntando quem abriu a porta")),
    "developer_test": (_("escrevendo casos de teste"), _("tentando quebrar um formulário"),
                       _("anotando onde deu errado"), _("repetindo tudo desde o começo")),
    "doutora_1": (_("em consulta"), _("entre uma consulta e outra"), _("atendendo, respondo depois"), _("fechando a agenda do dia")),
    "doutora_2": (_("no ambulatório"), _("procurando café"), _("com a sala de espera cheia"), _("no ambulatório, até tarde")),
    "st_mentora": (_("arrumando a coluna de descoberta"), _("relendo entrevistas"), _("mexendo na lista de prioridades"), _("escrevendo a retrospectiva")),
    "st_techlead": (_("com a caneca e o servidor"), _("passando decisões a limpo"), _("de olho no painel do banco"), _("revisando um PR")),
    "st_mobile": (_("esperando o build"), _("testando no celular que trava"), _("caçando um erro"), _("tirando prints para a loja")),
    "st_qualidade": (_("lendo avaliações da loja"), _("com o checklist no monitor"), _("tentando quebrar o app"), _("vendo gente usar o app")),
    "st_ceo": (_("ensaiando o pitch"), _("saindo de uma call"), _("refazendo um slide"), _("contando para alguém")),
    "st_estudante": (_("entre uma aula e outra"), _("no bandejão"), _("estudando para a prova"), _("com os calouros")),
    "co_mentora": (_("fechando uma ata"), _("em reunião, por partes"), _("relendo uma regra antiga"), _("juntando as pontas da entrega")),
    "co_legado": (_("procurando uma caixa no arquivo"), _("lembrando por que aquilo é assim"),
                  _("explicando uma rotina antiga"), _("contando uma história no café")),
    "co_dev": (_("com três abas abertas"), _("tentando de novo"), _("de fone, em modo speedrun"), _("anexando evidência")),
    "co_qualidade": (_("montando uma lista"), _("revisando o plano de testes"), _("conferindo permissões"), _("com o roteiro na mão")),
    "co_supervisora": (_("no pico das nove"), _("de olho no painel"), _("cobrindo uma posição"), _("no balcão, respondo depois")),
    "co_solicitante": (_("na estrada, sem sinal"), _("numa subestação"), _("esperando a VPN voltar"), _("em campo, com o celular na mão")),
}

init python:
    def contato_recado(cid):
        """Uma linha sobre o que a pessoa anda fazendo. Muda com a semana, não avisa e não pede resposta."""
        semana = cel_semana()
        frases = CEL_RECADOS.get(cid, ())
        frase = None if len(frases) == 8 else (im_dados(semana) or {}).get("atividade", {}).get(cid, (None, None))[1]
        if not frase:
            return __(frases[(semana - 1) * len(frases) // 8]) if frases else ""
        frase, nome = __(frase), im_nome(cid)
        # "Davi na fila" vira "na fila"; "Vinícius e Tainá escrevendo" fica inteira.
        if frase.startswith(nome + " ") and not frase.startswith(nome + __(" e ")):
            return frase[len(nome) + 1:]
        return frase

    def rw_placa_redonda(cor, lado):
        return AlphaMask(Solid(cor, xysize=(lado, lado)), Transform("gui/celular/redondo.png", xysize=(lado, lado)))

    def contato_redondo(cid, lado, cinza=False):
        imagem = Transform(AMIGOS_DATA[cid]["portrait"], xysize=(lado, lado), fit="cover")
        if cinza:
            imagem = Transform(imagem, matrixcolor=SaturationMatrix(0.0) * OpacityMatrix(0.8))
        return AlphaMask(Fixed(Solid("#dfe5ec"), imagem, xysize=(lado, lado)),
                         Transform("gui/celular/redondo.png", xysize=(lado, lado)))

    def cel_cor():
        return {"startup": "#5b3bc4", "saude": "#2563eb", "corporativo": "#42283f"}.get(cel_rota(), "#3b4a5c")

# Linha de contato. Nome, disponibilidade e amizade vêm escritos; o cinza do retrato é só reforço.
style contato_tile is button:
    background Fixed(Solid("#ffffff"), Solid("#dcdfe5", ysize=2, yalign=1.0))
    hover_background pal_caixa("#dbe9fb", "#17141f", 4)
    insensitive_background Fixed(Solid("#f1f2f4"), Solid("#dcdfe5", ysize=2, yalign=1.0))
    padding (12, 10)
    xsize 576

style contato_tile_text is cel_escuro:
    size 21

# Um contato, pelo id canônico. Lê o estado do store e o nome de AMIGOS_DATA.
screen contact_tile(cid, conversar=None):
    $ _contato = getattr(store, "contato_" + cid)
    if _contato:
        $ _maior = texto_maior_ativo()
        $ _disponivel = chat_contato_disponivel(cid)
        # Com conversa salva, quem está indisponível abre só para leitura;
        # o chat decide o envio por chat_roteiro_acessivel.
        $ _reler = not _disponivel and bool(chat_historicos.get(cid))
        $ _amizade = getattr(store, "amizade_" + cid)
        $ _laco = amizade_no_maximo(_amizade)
        $ _fracao = __("{v}/10").format(v=amizade_fmt(_amizade))
        $ _alt_amizade = __("amizade {v} de 10").format(v=amizade_fmt(_amizade)) + (", " + __("laço firme") if _laco else "")
        $ _nome = AMIGOS_DATA[cid]["name"]
        $ _desc = AMIGOS_DATA[cid]["desc"]
        $ _par = cid == "joice" and namorando()
        $ _recado = contato_recado(cid) if _disponivel else ""
        button:
            style "contato_tile"
            if _par:
                background pal_caixa("#fff0f5", "#c2527a", 4)
                hover_background pal_caixa("#ffdce8", "#7a1f42", 5)
            id ("contato_" + cid)
            if _disponivel:
                alt (_nome + ", " + (_recado + ", " if _recado else "") + (namoro_desde_texto() + ", " if _par else "") + _alt_amizade)
            elif _reler:
                alt (__("{nome}, indisponível agora. Ver histórico da conversa.").format(nome=_nome) + " " + _alt_amizade)
            else:
                alt (__("{nome}, indisponível agora").format(nome=_nome) + ", " + _alt_amizade)
            if _disponivel or _reler:
                if _disponivel:
                    hovered [SetVariable("selected_contact_description", "{b}%s{/b}\n%s" % (_nome, _desc))]
                else:
                    hovered [SetVariable("selected_contact_description", "{b}%s{/b}\n%s" % (_nome, __("Indisponível agora. Você pode reler a conversa, mas não enviar mensagem.")))]
                unhovered [SetVariable("selected_contact_description", "")]
                # Call, não Jump: aberta por "call screen" numa cena, o
                # return de chat_amigo volta para a cena; com Jump ele
                # encerrava a cena e pulava o resto dela.
                action (conversar(cid) if conversar else [SetVariable("amigo_selecionado", cid), Hide("contacts_screen"), Call("chat_amigo")])
            else:
                action None
            hbox:
                spacing 14
                fixed:
                    xysize (84, 84)
                    yalign 0.5
                    add contato_redondo(cid, 84, not _disponivel) id ("contato_retrato_" + cid)
                    if _par:
                        add "gui/finais/coracao.png" xysize (36, 36) pos (54, -4) id "contato_coracao"
                vbox:
                    yalign 0.5
                    xsize 320
                    spacing 1
                    text _nome style "contato_tile_text" size (29 if _maior else 25) bold True
                    if _disponivel:
                        text (_recado or _("Disponível")) style "contato_tile_text" size (25 if _maior else 21) color "#3c4452" id ("contato_recado_" + cid) substitute False
                    else:
                        text _("Indisponível agora") style "contato_tile_text" size (25 if _maior else 21) color "#4b5160"
                        if _reler:
                            text _("Ver histórico") style "contato_tile_text" size (25 if _maior else 21) underline True id ("contato_reler_" + cid)
                    if _par:
                        text namoro_desde_texto().capitalize() style "contato_tile_text" size (25 if _maior else 20) color "#8a2850" id "contato_par" substitute False
                vbox:
                    yalign 0.5
                    xsize 118
                    spacing 6
                    hbox:
                        spacing 6
                        xalign 0.5
                        text "♥" size 20 color "#b3335c" yalign 0.5 prefer_emoji False
                        text _fracao style "contato_tile_text" size (25 if _maior else 21) yalign 0.5 id ("contato_amizade_" + cid)
                    bar:
                        value _amizade
                        range 10
                        xysize (106, 10)
                        xalign 0.5
                        left_bar friendship_color(_amizade)
                        right_bar "#c5cbd5"
                        thumb None
                    # Marca escrita do máximo: não depende da cor da barra.
                    if _laco and not _par:
                        text _("Laço firme") style "contato_tile_text" size (23 if _maior else 19) italic True xalign 0.5 id ("contato_laco_" + cid)

init python:
    class ToqueContatos(renpy.display.transform.Transform):
        """Preserva o primeiro deslocamento ao tirar o foco de uma linha."""
        def event(self, ev, x, y, st):
            lista = self.child._main  # viewport dentro do conjunto com a barra vertical
            inicio = lista.drag_position
            foco = renpy.display.focus
            if inicio is None or foco.get_grab() is not None:
                return super().event(ev, x, y, st)

            # Na web o navegador pode juntar todos os movimentos até o toque acabar.
            if renpy.map_event(ev, "viewport_drag_end"):
                delta = inicio[1] - y
                if abs(delta) >= config.viewport_drag_radius:
                    lista.drag_position = None
                    lista.yadjustment.change(lista.yadjustment.value + delta)
                    raise renpy.IgnoreEvent()

            try:
                return super().event(ev, x, y, st)
            finally:
                # No 8.5.3 o movimento que captura o gesto vira a nova origem.
                if foco.get_grab() is lista and lista.drag_position is not None:
                    delta = inicio[1] - lista.drag_position[1]
                    lista.yadjustment.change(lista.yadjustment.value + delta)

screen contatos_lista(altura, conversar=None):
    $ maior = texto_maior_ativo()
    $ ordem = [cid for cid in chat_contatos_ordem() if getattr(store, "contato_" + cid, False)]
    vbox:
        viewport:
            id "contatos_rolagem"
            if renpy.variant("touch"):
                at ToqueContatos
            xysize (606, altura - (170 if maior else 142))
            xpos 6
            mousewheel True
            draggable True
            pagekeys True
            scrollbars "vertical"
            vscrollbar_keyboard_focus True
            vscrollbar_unscrollable "hide"
            vscrollbar_base_bar Solid("#dcdfe5")
            vscrollbar_thumb Solid("#5d6472")
            vscrollbar_hover_thumb Solid("#17141f")
            vscrollbar_xsize 14
            vbox:
                xsize 580
                if not ordem:
                    text _("Ninguém por aqui ainda.") style "cel_escuro" xpos 24 ypos 24
                for cid in ordem:
                    use contact_tile(cid, conversar)
        frame:
            style "empty"
            background Transform("gui/celular/rodape.png", crop=(0, 160 if maior else 188, 612, 170 if maior else 142), matrixcolor=TintMatrix("#e9edf3"))
            padding (28, 12, 28, 20)
            xsize 612
            ysize (170 if maior else 142)
            if selected_contact_description:
                text "[selected_contact_description]" style "cel_escuro" size (25 if maior else 21)
            else:
                text _("Escolha alguém para conversar. De quem está indisponível, dá para reler a conversa.") style "cel_escuro" size (25 if maior else 21) color "#3c4452"

# A lista que as cenas abrem com call screen: escolher alguém conversa e volta para a cena.
screen contacts_screen():
    tag contacts
    modal True
    zorder 110
    use celular_moldura(cel_app_nome("ligacoes" if cel_rota() == "corporativo" else "contatos"), cel_cor(), voltar=__("Fechar"), voltar_id="contatos_fechar"):
        use contatos_lista(858)

# ---------------- aplicativo Contatos ou Ligações ----------------

# Ligações que aconteceram, da mais nova para a mais antiga:
# {"cid", "nome", "tipo": "recebida" | "feita" | "perdida", "semana", "dia", "detalhe"}, mais "lid",
# "hora" e "ouvido" quando a ligação está em LIGACOES (data/ligacoes.rpy): aí a linha abre o resumo e a transcrição.
default rw_ligacoes = []

define CEL_LIGACAO_TIPOS = {"recebida": _("Recebida"), "feita": _("Você ligou"), "perdida": _("Perdida")}

init python:
    def rw_ligacao_registrar(cid, tipo, dia, detalhe="", nome=None, lid=None, semana=None, hora=None):
        """A cena chama depois de desligar. nome serve para número que não está na agenda."""
        if tipo not in CEL_LIGACAO_TIPOS:
            raise ValueError("Tipo de ligação desconhecido")
        nova = {"cid": cid, "nome": nome, "tipo": tipo, "semana": semana or cel_semana(), "dia": dia, "detalhe": detalhe}
        if lid:
            nova.update(lid=lid, hora=hora)
        store.rw_ligacoes = ([nova] + store.rw_ligacoes)[:LIGACOES_RECENTES]

    def cel_conversar(cid):
        return Return(("conversa", cid))

screen app_contatos(aparelho="celular"):
    modal True
    zorder 115
    default aba = "pessoas"
    default aberta = None
    $ maior = texto_maior_ativo()
    use celular_moldura(cel_app_nome("ligacoes" if cel_rota() == "corporativo" else "contatos"), cel_cor()):
        vbox:
            hbox:
                xpos 16
                ysize 76
                spacing 10
                for k, nome in (("pessoas", _("Pessoas")), ("recentes", _("Recentes"))):
                    button:
                        style "cel_folha_botao"
                        yalign 0.5
                        xsize 285
                        id ("contatos_aba_" + k)
                        selected aba == k
                        action SetScreenVariable("aba", k)
                        hbox:
                            xalign 0.5
                            spacing 8
                            if aba == k:
                                add rw_icone("visto", "#17141f", 26) yalign 0.5
                            text nome style "cel_folha_botao_text"
            if aba == "pessoas":
                use contatos_lista(782, cel_conversar)
            else:
                viewport:
                    id "contatos_recentes"
                    xysize (606, 770)
                    xpos 6
                    mousewheel True
                    draggable True
                    pagekeys True
                    vbox:
                        xsize 594
                        if not rw_ligacoes:
                            text _("Nenhuma ligação por enquanto.") style "cel_escuro" size (28 if maior else 23) xpos 24 ypos 24 id "contatos_recentes_vazio"
                        for ligacao in rw_ligacoes:
                            use ligacao_linha(ligacao, aberta)

screen ligacao_linha(ligacao, aberta=None):
    $ maior = texto_maior_ativo()
    $ perdida = ligacao["tipo"] == "perdida"
    $ lid = ligacao.get("lid")
    $ nome = __(ligacao["nome"]) if ligacao["nome"] else im_nome(ligacao["cid"])
    $ quando = (__(CEL_DIAS.get(ligacao["dia"], ligacao["dia"])) + "\n" if ligacao["dia"] else "") + __("semana {n}").format(n=ligacao["semana"])
    if lid:
        $ quando += "\n" + ligacao["hora"]
    $ como = __(CEL_LIGACAO_TIPOS[ligacao["tipo"]]) + (", " + __(ligacao["detalhe"]) if ligacao["detalhe"] else "")
    button:
        style "contato_tile"
        xsize 594
        id ("ligacao_" + (lid or ligacao["cid"] or "numero"))
        alt ("%s, %s, %s" % (nome, como, quando.replace("\n", ", ")))
        # Sem resumo guardado, tocar não abre nada; a linha continua legível.
        action (SetScreenVariable("aberta", None if aberta == lid else lid) if lid else NullAction())
        hbox:
            spacing 16
            fixed:
                xysize (76, 76)
                yalign 0.5
                if lid and perdida and lid not in ligacoes_explicadas:
                    # Quem ligou de um número desconhecido só ganha rosto depois de se apresentar.
                    add ligacao_foto(lid, 76)
                elif ligacao["cid"] in AMIGOS_DATA:
                    add contato_redondo(ligacao["cid"], 76)
                else:
                    add rw_placa_redonda("#dfe5ec", 76)
                    add rw_icone("pessoa", "#3b4a5c", 42) align (0.5, 0.5)
            vbox:
                xsize 316
                yalign 0.5
                text nome style "cel_escuro" size (29 if maior else 25) bold True substitute False
                hbox:
                    spacing 8
                    add rw_icone("fone", "#a3262f" if perdida else "#2c6b46", 24) yalign 0.5
                    text como style "cel_escuro" size (25 if maior else 20) color ("#8a1f28" if perdida else "#3c4452") substitute False
            text quando style "cel_escuro" size (22 if maior else 18) color "#3c4452" yalign 0.5 xsize 130 text_align 1.0 substitute False
    if lid and aberta == lid:
        frame:
            style "empty"
            background Solid("#f3f1ea")
            padding (24, 16)
            xsize 594
            vbox:
                spacing 10
                text ligacao_resumo(lid) style "cel_escuro" size (28 if maior else 23) id "ligacao_resumo" substitute False
                for fala in ligacao.get("ouvido", ()):
                    text "“%s”" % fala style "cel_escuro" size (27 if maior else 22) color "#3c4452" substitute False
                if lid == "vo_s3" and vo_pode_ligar():
                    textbutton _("Ligar de volta"):
                        style "cel_folha_principal"
                        id "ligacao_ligar"
                        action Return(("ligar", lid))
                elif lid == "vo_s3" and vo_espera():
                    text _("Hoje não é um bom dia para ligar. Dá para falar com ela depois.") style "cel_escuro" size (27 if maior else 22) id "ligacao_outro_dia"

# ---------------- aplicativo Papo ----------------

init python:
    def papo_lista():
        """Quem tem conversa vem primeiro, da mais nova para a mais antiga; depois, o resto dos contatos."""
        pessoas = [cid for cid in chat_contatos_ordem() if getattr(store, "contato_" + cid, False)]
        grupos = [g for g in CEL_GRUPOS if conversa_mensagens(g)]
        linhas = []
        # A Vó não está na grade de contatos, mas a conversa com ela aparece aqui.
        for cid in grupos + (["vo"] if conversa_mensagens("vo") else []) + pessoas:
            mensagens = conversa_mensagens(cid)
            ultima = mensagens[-1] if mensagens else None
            novas = conversa_nao_lidas(cid)
            quando = ((ultima["semana"] or 0), ultima["hora"] or "") if ultima else (-1, "")
            if novas:
                ultima = [m for m in mensagens if m["autor"] != "user" and (cid, m["id"]) not in store.rw_conversas_lidas][-1]
            linhas.append({"cid": cid, "nome": papo_nome(cid), "novas": novas, "ultima": ultima, "quando": quando})
        linhas.sort(key=lambda l: (bool(l["novas"]), l["quando"]), reverse=True)
        return linhas

    def papo_previa(linha):
        """A última recebida por ler; sem nova, a última de qualquer pessoa. Sem conversa, a linha é da pessoa."""
        cid, ultima = linha["cid"], linha["ultima"]
        if ultima:
            texto = ultima["texto"] if ultima["texto"] else (__("Foto") if ultima["foto"] else __("Áudio"))
            limite = 34 if texto_maior_ativo() else 44
            texto = texto if len(texto) <= limite else texto[:limite].rsplit(" ", 1)[0] + "…"
            if ultima["autor"] == "user":
                return "%s: %s" % (__("Você"), texto)
            return "%s: %s" % (im_nome(ultima["autor"]), texto) if cid in CEL_GRUPOS else texto
        if not chat_contato_disponivel(cid):
            return __("Indisponível agora")
        return contato_recado(cid) or __("Disponível")

screen app_papo(aparelho="celular"):
    modal True
    zorder 115
    $ maior = texto_maior_ativo()
    use celular_moldura(cel_app_nome("papo"), cel_cor(), cel_dia_texto()):
        viewport:
            id "papo_lista"
            xysize (606, 840)
            xpos 6
            mousewheel True
            draggable True
            pagekeys True
            scrollbars "vertical"
            vscrollbar_keyboard_focus True
            vscrollbar_unscrollable "hide"
            vscrollbar_base_bar Solid("#dcdfe5")
            vscrollbar_thumb Solid("#5d6472")
            vscrollbar_hover_thumb Solid("#17141f")
            vscrollbar_xsize 14
            vbox:
                xsize 580
                $ linhas = papo_lista()
                if not linhas:
                    text _("Nenhuma conversa ainda.") style "cel_escuro" size (28 if maior else 23) xpos 24 ypos 24
                for linha in linhas:
                    $ cid = linha["cid"]
                    $ grupo = cid in CEL_GRUPOS
                    $ previa = papo_previa(linha)
                    $ abre = grupo or chat_contato_disponivel(cid) or linha["ultima"] is not None
                    button:
                        style "contato_tile"
                        id ("papo_" + cid)
                        alt (linha["nome"] + ". " + ("" if grupo or not linha["ultima"] or chat_contato_disponivel(cid) else __("Indisponível agora") + ". ") + previa + (". " + __("{n} por ler").format(n=linha["novas"]) if linha["novas"] else ""))
                        sensitive abre
                        action cel_conversar(cid)
                        hbox:
                            spacing 14
                            if grupo:
                                add AlphaMask(Fixed(Solid("#ffffff"), Transform(CEL_APPS[RW_APP_EMPRESA[cel_rota() or "saude"]][1], xysize=(66, 66), fit="contain", align=(.5, .5)), xysize=(84, 84)), Transform("gui/celular/redondo.png", xysize=(84, 84))) yalign 0.5
                            else:
                                fixed:
                                    xysize (84, 84)
                                    yalign 0.5
                                    add contato_redondo(cid, 84, not abre)
                                    $ sinal = chat_sinal(cid, 48) if linha["novas"] else None
                                    if sinal:
                                        add sinal pos (54, -12) id ("papo_sinal_" + cid)
                            vbox:
                                yalign 0.5
                                xsize (320 if linha["ultima"] else 440)
                                spacing 1
                                text linha["nome"] style "contato_tile_text" size (29 if maior else 25) bold True substitute False
                                text previa style "contato_tile_text" size (25 if maior else 21) color ("#17141f" if linha["novas"] else "#3c4452") bold bool(linha["novas"]) substitute False
                            vbox:
                                yalign 0.5
                                xsize 122
                                spacing 4
                                if linha["ultima"] and linha["ultima"]["hora"]:
                                    text linha["ultima"]["hora"] style "contato_tile_text" size (23 if maior else 19) color "#4b5160" xalign 1.0
                                if linha["novas"]:
                                    frame:
                                        style "empty"
                                        background rw_placa(cel_cor())
                                        padding (10, 2)
                                        xalign 1.0
                                        text (__("1 nova") if linha["novas"] == 1 else __("{n} novas").format(n=linha["novas"])) style "cel_texto" size (23 if maior else 19) bold True layout "nobreak" id ("papo_novas_" + cid) substitute False
