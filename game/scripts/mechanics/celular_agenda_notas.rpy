# Aplicativos Agenda e Notas do celular. Os dois só mostram o que a história já combinou ou entregou.

# O que a pessoa escreveu ou guardou numa cena: {"titulo", "corpo", "semana"}.
default rw_notas = []

# Avisos com dia e hora também entram na Agenda: (aplicativo, id) -> (quando, título).
define CEL_AGENDA_AVISOS = {
    ("agenda", "reuniao"): (_("Terça, 10h"), _("Reunião")),
    ("copa", "sabado"): (_("Sábado, 14h e 14h30"), _("Copa do Aterro")),
    ("copa", "horario"): (_("Sábado, 16h e 16h30"), _("Copa do Aterro, segunda rodada")),
}

init 8 python:
    def rw_nota_guardar(titulo, corpo):
        """Para cenas e aplicativos. Repetir o título troca o texto."""
        store.rw_notas = [n for n in store.rw_notas if n["titulo"] != titulo]
        store.rw_notas.insert(0, {"titulo": titulo, "corpo": corpo, "semana": cel_semana()})

    def cel_notas():
        """As notas escritas e os papéis que a história já pôs na mão da pessoa."""
        saida = [dict(n, titulo=__(n["titulo"]), corpo=__(n["corpo"])) for n in store.rw_notas]
        # Sônia escreve a receita no almoço da semana 5, em toda partida da Saúde.
        if cel_rota() == "saude" and cel_semana() >= 6:
            linhas = [__("Refogue a cebola."), __("Ponha o arroz."), __("Caldo aos poucos."), __("No fim, queijo.")]
            if "encontro_sonia" in store.cg_vistas:
                linhas.append(__("Do lado, a lápis: o arroz certo, caldo quente e uma concha por vez."))
            saida.append({"titulo": __("Risoto da {nome}").format(nome=im_nome("saude_npc_recepcao")), "corpo": "\n".join(linhas), "semana": 5})
        # A lista da geladeira, com o café que o Rafa pediu: os itens são os de papel_lista (geladeira.rpy).
        if "lista" in store.momentos_vistos:
            saida.append({"titulo": __("Lista de compras"), "semana": 1,
                          "corpo": "\n".join([__("detergente"), __("esponja"), __("pão"), __("café")])})
        itens = _favor_itens()
        for item_id in ("feira_receita", "jantar_receita"):
            if itens.get(item_id, {}).get("estado") == "documento":
                titulo, _s, corpo = favor_documento_corpo(item_id).partition("\n\n")
                saida.append({"titulo": titulo, "corpo": corpo, "semana": itens[item_id]["semana"]})
        if itens.get("guto_conta_lapis", {}).get("estado") == "posse":
            saida.append({"titulo": __(FAVORES_HISTORIAS_ITENS["guto_conta_lapis"]["nome"]), "semana": itens["guto_conta_lapis"]["semana"],
                          "corpo": __("O 60 está sublinhado duas vezes. Atrás, está escrito: prova de que não era o queijo.")})
        return saida

    def cel_agenda():
        """Compromissos da semana, na ordem dos dias: {"quando", "titulo", "sub"}."""
        rota, semana = cel_rota(), cel_semana()
        saida = []
        if rota is None:
            return saida

        def junta(quando, titulo, sub=""):
            saida.append({"quando": quando, "titulo": titulo, "sub": sub})

        estado = agenda_estado(semana, criar=False) or {}
        for noite in AGENDA_NOITES:
            escolha = (estado.get("reservas") or {}).get(noite)
            if escolha and agenda_noite_disponivel(semana, noite) and noite not in estado.get("fechadas", []):
                junta(__("{dia}, {janela}").format(dia=agenda_noite_nome(noite), janela=agenda_janela(semana, noite)), agenda_resumo_escolha(escolha),
                      __("Você já foi.") if noite in estado.get("realizadas", {}) else "")
        dados = im_dados(semana)
        if dados:
            fim = im_hora_texto(_im_hm(dados["inicio"][0] * 60 + dados["inicio"][1] + dados["bloco"]))
            livre = store.im_semana_atual == semana and store.im_bloco_atual in ("principal", "legado")
            junta(__("{dia}, a partir das {hora}").format(dia=__(dados["dia"]), hora=im_hora_texto(dados["inicio"])), __("Tempo livre"),
                  __("É agora, até as {hora}.").format(hora=im_hora_texto(store.im_fim)) if livre
                  else (__("Já passou.") if im_bloco_concluido(semana, "principal") else __("Até as {hora}, se nada atrasar.").format(hora=fim)))
        for chave, (quando, titulo) in CEL_AGENDA_AVISOS.items():
            # O horário novo da Copa substitui o antigo.
            if store.rw_apps_recados.get(chave) == semana and not (chave == ("copa", "sabado") and ("copa", "horario") in store.rw_apps_recados):
                junta(__(quando), __(titulo))
        if store.encontro_marcado:
            marcado = store.encontro_marcado
            junta(__(ENCONTRO_HORAS[marcado["hora"]][0]), __(ENCONTRO_PROGRAMAS[marcado["programa"]]["titulo"]), __("Com {nome}.").format(nome=im_nome("joice")))
        if favor_historia_valor("versoes_joice", "rotina") == "dia":
            junta(__("Sexta, depois do almoço"), __("Cópia dos arquivos da {nome}").format(nome=im_nome("joice")), __("Lembrete que vocês combinaram."))
        for favor in favores_lista_dados():
            onde = favor_aonde(favor["id"])
            if onde and onde["aberta"]:
                junta(__("Até a semana {n}").format(n=onde["ate"]) if onde["ate"] > semana else __("Só até esta semana"), onde["etapa"], __(favor["titulo"]))
        if favor_historia_valor("varal_chuva", "etapa_posterior") == "pendente":
            junta(__("Data em confirmação"), __("Segunda parte do varal"), __("{nome} avisa quando o abrigo liberar.").format(nome=im_nome("favor_dora")))
        return saida


screen cel_linha_lista(titulo, alto, sub):
    $ maior = texto_maior_ativo()
    vbox:
        frame:
            style "empty"
            xsize 588
            padding (24, 14)
            vbox:
                spacing 3
                text alto style "cel_escuro" size (25 if maior else 21) color "#4a5057" substitute False
                text titulo style "cel_escuro" size (30 if maior else 26) bold True substitute False
                if sub:
                    text sub style "cel_escuro" size (26 if maior else 22) substitute False
        add Solid("#dcdfe5", xysize=(588, 1))


screen app_agenda(aparelho="celular"):
    modal True
    zorder 110
    $ maior = texto_maior_ativo()
    $ linhas = cel_agenda()
    use celular_moldura(cel_app_nome("agenda"), CEL_APPS["agenda"][2], sub=cel_dia_texto()):
        vbox:
            viewport:
                id "agenda_lista"
                xysize (606, 748)
                xpos 6
                mousewheel True
                draggable True
                pagekeys True
                scrollbars "vertical"
                vscrollbar_unscrollable "hide"
                vscrollbar_keyboard_focus True
                vscrollbar_base_bar Solid("#dcdfe5")
                vscrollbar_thumb Solid("#5d6472")
                vscrollbar_hover_thumb Solid("#17141f")
                vscrollbar_xsize 14
                vbox:
                    xsize 588
                    if not linhas:
                        text _("Nada marcado para esta semana.") style "cel_escuro" pos (24, 24) id "agenda_vazia" size (28 if maior else 24)
                    for linha in linhas:
                        use cel_linha_lista(linha["titulo"], linha["quando"], linha["sub"])
            if cel_rota():
                textbutton _("Terça e quinta à noite"):
                    style "cel_folha_principal"
                    id "agenda_noites"
                    xalign 0.5
                    xsize 556
                    ypos 14
                    text_size (28 if maior else 25)
                    action Show("agenda_semanal", voltar=__("Voltar ao celular"))


screen app_notas(aparelho="celular"):
    modal True
    zorder 110
    default aberta = None
    $ maior = texto_maior_ativo()
    $ notas = cel_notas()
    if aberta is not None and aberta < len(notas):
        $ nota = notas[aberta]
        use celular_moldura(cel_app_nome("notas"), CEL_APPS["notas"][2], fundo="#fff8dc", voltar=__("Notas"), voltar_acao=SetScreenVariable("aberta", None)):
            viewport:
                id "nota_rolagem"
                xysize (612, 830)
                mousewheel True
                draggable True
                pagekeys True
                frame:
                    style "empty"
                    xsize 612
                    padding (30, 26)
                    vbox:
                        spacing 14
                        text nota["titulo"] style "cel_escuro" size (36 if maior else 31) bold True id "nota_titulo" substitute False
                        text nota["corpo"] style "cel_escuro" size (31 if maior else 26) line_spacing 8 id "nota_corpo" substitute False
    else:
        use celular_moldura(cel_app_nome("notas"), CEL_APPS["notas"][2]):
            viewport:
                id "notas_lista"
                xysize (606, 840)
                xpos 6
                mousewheel True
                draggable True
                pagekeys True
                vbox:
                    xsize 588
                    if not notas:
                        text _("Nada anotado ainda. Receitas e contas que alguém passar para você ficam aqui.") style "cel_escuro" pos (24, 24) xmaximum 540 id "notas_vazia" size (28 if maior else 24)
                    for i, nota in enumerate(notas):
                        button:
                            style "contato_tile"
                            id ("nota_%d" % i)
                            xsize 588
                            padding (0, 0)
                            action SetScreenVariable("aberta", i)
                            use cel_linha_lista(nota["titulo"], __("semana {n}").format(n=nota["semana"]), nota["corpo"].split("\n")[0])
