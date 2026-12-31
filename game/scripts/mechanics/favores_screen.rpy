# O aviso ocupa o terço superior e não bloqueia a fala nem avança a cena.
transform favor_aviso_entrada:
    on show:
        alpha 0.0 yoffset -20
        ease 0.22 alpha 1.0 yoffset 0
    on hide:
        ease 0.18 alpha 0.0 yoffset -12

screen favor_aceito_aviso(favor_id):
    zorder 160
    if favor_id in favores_aceitos and favor_id in FAVORES:
        $ favor = FAVORES[favor_id]
        frame:
            style "nb_documento"
            xalign 0.5
            ypos 130
            xsize 1120
            padding (28, 22)
            if persistent.vida_movimento and _preferences.transitions != 0:
                at favor_aviso_entrada
            hbox:
                spacing 24
                add favor["icone"]:
                    xysize (88, 88)
                    yalign 0.5
                    alt _(favor["alt"])
                vbox:
                    spacing 6
                    xsize 952
                    text _("Favor aceito") style "nb_documento_meta" size 24
                    text _(favor["titulo"]):
                        style "nb_documento_titulo"
                        size (38 if texto_maior_ativo() else 34)
        timer 4.0 action Hide("favor_aceito_aviso")

screen favor_concluido_aviso(favor_id):
    zorder 160
    if favor_id in favores_aceitos and favor_id in FAVORES:
        $ favor = FAVORES[favor_id]
        frame:
            style "nb_documento"
            xalign 0.5
            ypos 130
            xsize 1120
            padding (28, 22)
            if persistent.vida_movimento and _preferences.transitions != 0:
                at favor_aviso_entrada
            hbox:
                spacing 24
                add favor["icone"]:
                    xysize (88, 88)
                    yalign 0.5
                    alt _(favor["alt"])
                vbox:
                    spacing 6
                    xsize 952
                    text _("Favor concluído") style "nb_documento_meta" size 24
                    text _(favor["titulo"]):
                        style "nb_documento_titulo"
                        size (38 if texto_maior_ativo() else 34)
        timer 4.0 action Hide("favor_concluido_aviso")

init 7 python:
    # Faltas que ainda se resolvem dentro do prazo: a etapa continua no cartão, com o motivo.
    FAVOR_FALTAS_PASSAGEIRAS = (None, "bloco", "joice", "encontros", "joice_semana_6")

    def favor_proxima(favor_id):
        """A primeira etapa que ainda pode abrir, desta semana em diante, pela mesma regra do mapa."""
        if favor_id not in FAVORES_HISTORIAS:
            return None
        semana = max(1, store.im_semana_atual or cel_semana())
        for etapa in favor_etapas_ids(favor_id):
            if etapa.startswith("filme_"):
                continue
            a = favor_alvo("%s:%s" % (favor_id, etapa))
            info = favor_etapa_info(a)
            if any(favor_etapa_bloqueio(a, s) in FAVOR_FALTAS_PASSAGEIRAS
                   for s in range(max(semana, info["semana_min"]), info["semana_max"] + 1)):
                return a
        return None

    def _favor_prazo_texto(info, semana):
        if info["semana_min"] > semana:
            return __("a partir da semana {n} (agora é a {s})").format(n=info["semana_min"], s=semana)
        if info["semana_max"] == semana:
            return __("só até esta semana")
        return __("até a semana {n} (agora é a {s})").format(n=info["semana_max"], s=semana)

    def _favor_nao_da(a, info, semana):
        """Por que não dá para ir agora, em uma frase; vazio quando dá."""
        if info["semana_min"] > semana:
            return __("Começa na semana {n}.").format(n=info["semana_min"])
        if not store.im_semana_atual:
            return mapa_quando_livre()
        bloqueio = favor_etapa_bloqueio(a, semana)
        if bloqueio == "bloco":
            return __("À noite não dá. Volte no próximo tempo livre.")
        if bloqueio in ("espera", "ordem", "janela_acesso", "retorno"):
            return __("Ainda não. Espere até a próxima semana.")
        if bloqueio:
            return __("Ainda não dá para ir.")
        for op in im_opcoes(semana, todas=True):
            if op["acao"] == "favor" and op["alvo"].startswith(a["favor"] + ":" + a["etapa"]):
                return op["motivo"] or ""
        return ""

    def favor_aonde(favor_id):
        """Lugar, gente, prazo e custo da próxima etapa de um favor aceito; None se não falta nenhuma."""
        a = favor_proxima(favor_id)
        if a is None:
            return None
        info = favor_etapa_info(a)
        semana = max(1, store.im_semana_atual or cel_semana())
        gente = [cid for cid in FAVORES_PESSOAS if favor_pessoa_participa(cid, a)]
        if favor_id in FAVORES_COM_JOICE:
            gente.insert(0, "joice")
        nomes = mapa_lista_nomes([im_nome(cid) for cid in gente]) if gente else ""
        sala = __((im_poi(info["poi"]) or FAVORES_SALAS.get(info["poi"], {"nome": ""}))["nome"]).split(" · ")[-1]
        paga = a["etapa"] in _favor_ler(favor_id)["cobradas"]
        minutos, energia = (0, 0) if paga else (info["minutos"], -info["energia"])
        prazo = _favor_prazo_texto(info, semana)
        custo = __("{n} minutos").format(n=minutos) if minutos else __("Já começou: não gasta mais tempo")
        if energia > 0:
            custo = __("{custo} e {n} de energia").format(custo=custo, n=energia)
        motivo = _favor_nao_da(a, info, semana)
        return {
            "aberta": info["semana_min"] <= semana, "ate": info["semana_max"],
            "id": a["etapa"], "etapa": __(info["titulo"]), "poi": info["poi"], "lugar": im_lugar_do_poi(info["poi"]) or FAVORES_SALAS[info["poi"]]["lugar"],
            "sala": sala[:1].upper() + sala[1:], "gente": gente,
            "quando": __("Com {nomes}, {prazo}").format(nomes=nomes, prazo=prazo) if nomes else prazo[:1].upper() + prazo[1:],
            "custo": custo, "motivo": motivo,
            "encontro": (__("Encontro com {nomes}. Local: {sala}.") if nomes else __("Local: {sala}.")).format(nomes=nomes, sala=sala),
            "favor": __("Favor: {etapa}").format(etapa=__(info["titulo"]).lower()),
            "ir": bool(not motivo and store.im_escolhendo and im_visita_disponivel(info["poi"], semana)),
        }

    def favor_a_devolver(favor_id):
        """Objetos emprestados deste favor que ainda estão com a pessoa."""
        return [(__(FAVORES_HISTORIAS_ITENS[i]["nome"]), r["dono"]) for i, r in _favor_itens().items()
                if r.get("favor") == favor_id and r["estado"] == "emprestado" and i in FAVORES_HISTORIAS_ITENS]


screen favor_proximo_passo(favor_id, concluido, tamanho, pequeno):
    # No alto do cartão: o que falta, onde, com quem e até quando.
    $ onde = favor_aonde(favor_id)
    $ devolver = favor_a_devolver(favor_id)
    # Depois de concluído e sem nada a devolver, a continuação é só um convite.
    $ convite = concluido and not devolver and onde and onde["id"] == "continuidade"
    if onde or devolver:
        frame:
            style "empty"
            background Solid("#e8e2cf")
            padding (20, 16)
            xsize 1140
            vbox:
                spacing 10
                if onde:
                    text ((__("Se der vontade: ") if convite else __("Agora: ")) + onde["etapa"]) style "nb_documento_texto" size tamanho bold True id ("favor_agora_" + favor_id) substitute False
                    hbox:
                        spacing 18
                        for cid in onde["gente"][:3]:
                            add im_retrato(cid, 84) yalign 0.5
                        vbox:
                            yalign 0.5
                            xsize 760
                            text onde["sala"] style "nb_documento_texto" size pequeno bold True substitute False
                            text onde["quando"] style "nb_documento_texto" size pequeno substitute False
                            text onde["custo"] style "nb_documento_meta" size pequeno substitute False
                            if onde["motivo"]:
                                text onde["motivo"] style "nb_documento_texto" size pequeno bold True id ("favor_motivo_" + favor_id) substitute False
                for nome, dono in devolver:
                    text __("O que ficou comigo: {nome}, de {dono}.").format(nome=nome, dono=dono) style "nb_documento_texto" size pequeno substitute False
                if onde:
                    textbutton _("Ver no mapa"):
                        style "nb_botao"
                        id ("favor_mapa_" + favor_id)
                        action Show("mapa_aonde", favor_id=favor_id)

screen favores_lista():
    $ cartoes = favores_painel_dados()
    $ jardim = favor_jardim_dados()
    $ tamanho = 34 if texto_maior_ativo() else 28
    $ pequeno = 28 if texto_maior_ativo() else 23
    if encontro_situacao() == "pode":
        use encontro_cartao(tamanho)
    if not cartoes and not jardim:
        text _("Você ainda não combinou nenhum favor.") style "nb_texto" size tamanho
        text _("Quando aceitar ajudar alguém, o combinado fica guardado aqui.") style "nb_dica"
    for favor in cartoes:
        frame:
            style "nb_documento"
            hbox:
                spacing 24
                add favor["icone"]:
                    xysize (88, 88)
                    alt _(favor["alt"])
                vbox:
                    spacing 10
                    xsize 1140
                    text _(favor["titulo"]) style "nb_documento_titulo"
                    text (_("Aceito · semana {semana}").format(semana=favor["semana"]) + (_(" · concluído") if favor["concluido"] else _(" · em andamento"))) style "nb_documento_meta"
                    use favor_proximo_passo(favor["id"], favor["concluido"], tamanho, pequeno)
                    text _(favor["resumo"]) style "nb_documento_texto" size tamanho
                    for titulo, situacao in favor["etapas"]:
                        text (titulo + " · " + situacao) style "nb_documento_meta" size pequeno substitute False
                    for nome, situacao in favor["objetos"]:
                        text (nome + " · " + situacao) style "nb_documento_meta" size pequeno substitute False
    if jardim:
        frame:
            style "nb_documento"
            vbox:
                spacing 10
                text _("Jardim do prédio de Joice") style "nb_documento_titulo"
                text _("Uma visita ao gato do jardim, independente de qualquer favor aceito.") style "nb_documento_texto" size tamanho
                if jardim["nome"]:
                    text _("Apelido combinado entre vocês: {nome}").format(nome=jardim["nome"]) style "nb_documento_meta" size pequeno substitute False
                if jardim["tigela"]:
                    text _("A tigela foi entregue à pessoa responsável.") style "nb_documento_meta" size pequeno
