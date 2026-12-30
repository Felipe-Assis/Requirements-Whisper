# Salvar e Carregar (T04). Tudo o que aparece sai do próprio espaço salvo (JSON, data e imagem):
# olhar um espaço nunca lê nem muda a partida aberta. As páginas de 1 a 9 continuam as do Ren'Py.
define PARTIDAS_POR_PAGINA = 6

init 12 python:
    import datetime, io, zipfile

    class FotoDoSave(renpy.display.im.ZipFileImage):
        """O motor decodifica a foto em segundo plano com o save aberto e sem a trava de disco. No Windows,
        apagar ou renomear o save nessa hora falha. Aqui o arquivo já fechou quando a imagem é montada."""
        def load(self):
            try:
                with renpy.savelocation.disk_lock, zipfile.ZipFile(self.zipfilename) as zf:
                    dados = zf.read(self.filename)
                return renpy.display.pgrender.load_image(io.BytesIO(dados), self.filename)
            except Exception:
                return renpy.display.pgrender.surface((2, 2), True)

    def partida_foto(slot):
        foto = renpy.slot_screenshot(slot)
        return FotoDoSave(foto.zipfilename, foto.filename, renpy.slot_mtime(slot)) if foto else Null()

    def partida_onde_json(dados):
        # Só o que retomada_contexto ainda não guarda: a hora e, no tempo livre, o lugar.
        local = hud_local_dados()
        dados["rw_onde"] = {"hora": store.game_hour, "minuto": store.game_minute, "lugar": local["nome"] if local else ""}

    config.save_json_callbacks.append(partida_onde_json)

    # A folha mostra a foto grande; as de 384 por 216 do gui.rpy ficavam borradas.
    config.thumbnail_width, config.thumbnail_height = 640, 360

    def partida_hora(onde):
        if not onde:
            return ""
        return "%dh" % onde["hora"] + ("%02d" % onde["minuto"] if onde["minuto"] else "")

    def partida_automatica(slot):
        return not slot.partition("-")[0].isdigit()

    def partida_listar_automaticas():
        """Marcos, saída e salvamentos rápidos, do mais novo para o mais antigo."""
        prefixo = autosave_prefixo()
        slots = [s for s in renpy.list_slots() if s.startswith(prefixo) or s.startswith("quick-")]
        return sorted(slots, key=lambda s: renpy.slot_mtime(s) or 0, reverse=True)

    def partida_data(slot):
        # O ano só entra quando não é o de agora.
        este_ano = FileTime(slot, format="%Y", slot=True) == datetime.date.today().strftime("%Y")
        return FileTime(slot, format=(__("{#file_time}%d/%m, %H:%M") if este_ano else __("{#file_time}%d/%m/%Y, %H:%M")), slot=True)

    def partida_resumo(slot):
        """O que o espaço mostra. None se está vazio. Um save antigo só tem data, imagem e nome."""
        if not renpy.can_load(slot):
            return None
        dados = renpy.slot_json(slot) or {}
        contexto = dados.get("rw_retomada")
        saida = False
        if not partida_automatica(slot):
            origem = __("Salvo por você")
        elif slot.startswith("quick-"):
            origem = __("Salvamento rápido")
        else:
            saida = slot == autosave_prefixo() + "saida"
            origem = __("Salvo quando você saiu do jogo") if saida else __("Salvo pelo jogo")
        nome = dados.get("_save_name", "")
        rv = {"slot": slot, "contexto": contexto, "origem": origem, "motivo": __(nome) if nome and not saida else "",
              "data": partida_data(slot), "rota": "", "empresa": "", "lugar": ""}
        if not contexto:
            rv["titulo"] = __("Partida de {data}").format(data=rv["data"])
            return rv
        onde = dados.get("rw_onde") or {}
        hora = partida_hora(onde)
        if contexto["semana_concluida"]:
            rv["titulo"] = __("Fim da semana {n}").format(n=contexto["semana"])
        else:
            rv["titulo"] = __("Semana {n}").format(n=contexto["semana"]) + (", " + hora if hora else "")
        rv["lugar"] = onde.get("lugar", "")
        rota = contexto["rota"]
        rv["rota"] = {"saude": __("Saúde"), "startup": __("Startup"), "corporativo": __("Corporativo")}.get(rota, __("Antes do estágio"))
        rv["empresa"] = {"saude": "ByeByeFumo", "startup": "GranaGo", "corporativo": "Compasso"}.get(rota, "")
        return rv

# As escolhas moram aqui: SetScreenVariable só alcança a tela de fora, nunca a chamada com use.
screen save():
    tag menu
    default escolhida = None
    use partidas(_("Salvar"), True, escolhida, 0)

screen load():
    tag menu
    default escolhida = None
    default pagina_auto = 0
    use partidas(_("Carregar"), False, escolhida, pagina_auto)

screen partidas(titulo, salvando, escolhida, pagina_auto):
    default nome_pagina = FilePageNameInputValue(pattern=_("Página {}"), auto=_("Automáticos"), quick=_("Rápidos"))
    $ tam = menu_tam()
    $ automaticas = not salvando and persistent._file_page in ("auto", "quick")
    if automaticas:
        $ todas = partida_listar_automaticas()
        $ pagina_auto_certa = min(pagina_auto, max(0, (len(todas) - 1) // PARTIDAS_POR_PAGINA))
        $ slots = todas[pagina_auto_certa * PARTIDAS_POR_PAGINA:][:PARTIDAS_POR_PAGINA]
    else:
        $ pagina = persistent._file_page if persistent._file_page not in ("auto", "quick") else "1"
        $ slots = [pagina + "-" + str(n + 1) for n in range(PARTIDAS_POR_PAGINA)]
    # A primeira partida da lista já abre na folha.
    $ aberta = escolhida if escolhida in slots else next((s for s in slots if renpy.can_load(s)), None)
    $ resumo = partida_resumo(aberta) if aberta else None

    use menu_painel(titulo):
        hbox:
            spacing 8
            textbutton _("Minhas partidas"):
                style "painel_botao"
                text_size tam
                id "pagina_minhas"
                selected not automaticas
                action FilePage(1)
            if not salvando:
                textbutton _("Rápidos e automáticos"):
                    style "painel_botao"
                    text_size tam
                    id "pagina_automaticos"
                    selected automaticas
                    action FilePage("auto")
            null width 20
            if automaticas:
                for n in range((len(todas) + PARTIDAS_POR_PAGINA - 1) // PARTIDAS_POR_PAGINA):
                    use partidas_pagina(str(n + 1), n == pagina_auto_certa, SetScreenVariable("pagina_auto", n))
            else:
                for n in range(1, 10):
                    use partidas_pagina(str(n), pagina == str(n), FilePage(n))
                fixed:
                    xysize (230, 60)
                    order_reverse True
                    button:
                        style "painel_nome_pagina"
                        id "pagina_nome"
                        key_events True
                        action nome_pagina.Toggle()
                        alt _("Mudar o nome desta página")
                        input:
                            style "nb_dica"
                            size (tam - 4)
                            value nome_pagina
        if salvando:
            key "save_page_prev" action FilePagePrevious(auto=False, quick=False)
            key "save_page_next" action FilePageNext(auto=False, quick=False)
        else:
            key "save_page_prev" action FilePagePrevious()
            key "save_page_next" action FilePageNext()

        hbox:
            spacing 30
            fixed:
                xysize (760, 660)
                vbox:
                    spacing 8
                    for i, slot in enumerate(slots):
                        use partida_cartao(i + 1, slot, slot == aberta, salvando)
                    if not slots:
                        text _("Nada por aqui ainda. O jogo guarda uma partida por semana concluída ou conquista.") style "nb_texto" size tam xsize 720
            frame:
                style "nb_documento"
                xfill False
                xysize (874, 660)
                padding (0, 0)
                if resumo:
                    use partida_folha(resumo)
                else:
                    text (_("Escolha um espaço vazio para salvar.") if salvando else _("Nenhuma partida nesta página.")) style "nb_documento_texto" size tam align (0.5, 0.5)

        hbox:
            xfill True
            hbox:
                spacing 12
                textbutton _("Apagar…"):
                    style "painel_botao"
                    text_size tam
                    id "partida_apagar"
                    sensitive resumo is not None
                    action (FileDelete(aberta, slot=True) if aberta else NullAction())
                if config.has_sync:
                    if salvando:
                        textbutton _("Enviar ao Ren'Py Sync") style "painel_botao" text_size tam action UploadSync()
                    else:
                        textbutton _("Baixar do Ren'Py Sync") style "painel_botao" text_size tam action DownloadSync()
            if resumo and not salvando:
                textbutton _("Continuar esta partida"):
                    style "painel_principal"
                    text_size tam
                    xalign 1.0
                    id "partida_continuar"
                    action FileLoad(aberta, slot=True, newest=False)
            elif resumo:
                textbutton _("Salvar neste lugar"):
                    style "painel_principal"
                    text_size tam
                    xalign 1.0
                    id "partida_salvar"
                    action FileSave(aberta, slot=True, newest=False)
        if resumo:
            key "save_delete" action FileDelete(aberta, slot=True)

style painel_nome_pagina is painel_botao:
    padding (28, 15, 6, 15)
    background None

screen partidas_pagina(nome, marcada, acao):
    textbutton nome:
        style "partida_pagina"
        selected marcada
        action acao
        alt (__("Página {}").format(nome) + (__(", aberta") if marcada else ""))

style partida_pagina is button:
    xysize (54, 60)
    background Solid("#2a333d")
    hover_background pal_caixa("#101820", "#99ccff", 5)
    selected_background pal_sublinhado("#99ccff", "#285a85", 6)
    selected_hover_background pal_caixa("#285a85", "#ffffff", 5)

style partida_pagina_text is text:
    font gui.interface_text_font
    size 26
    color "#ffffff"
    align (0.5, 0.5)

style partida_cartao is button:
    xysize (760, 103)
    padding (44, 5, 14, 5)
    background Solid("#1f2730")
    hover_background pal_caixa("#101820", "#99ccff", 5)
    selected_background Solid("#285a85")
    selected_hover_background pal_caixa("#285a85", "#ffffff", 5)
    hover_foreground rw_marcas("#99ccff", foco=True)
    selected_foreground rw_marcas("#ffffff", marcado=True, x=10)
    selected_hover_foreground rw_marcas("#ffffff", foco=True, marcado=True, x=10)

style partida_cartao_vazio is partida_cartao:
    background pal_caixa("#101820", "#4a5662", 2)

# Tocar escolhe e mostra a folha. Num espaço vazio, em Salvar, já salva: não há o que perder.
screen partida_cartao(numero, slot, marcado, salvando):
    $ tam = menu_tam()
    $ r = partida_resumo(slot)
    button:
        id ("slot_" + str(numero))
        if r:
            style "partida_cartao"
            selected marcado
            action SetScreenVariable("escolhida", slot)
            alt (r["titulo"] + ", " + r["empresa"] + ", " + r["data"] + (__(", escolhida") if marcado else ""))
            hbox:
                spacing 20
                yalign 0.5
                add partida_foto(slot) xysize (164, 92)
                vbox:
                    yalign 0.5
                    spacing 4
                    text r["titulo"] style "nb_texto" size tam bold True
                    text (" · ".join(x for x in (r["empresa"], r["data"] if r["contexto"] else "") if x) or r["origem"]) style "nb_dica" size (tam - 4) color "#dce5ea"
        else:
            style "partida_cartao_vazio"
            action (FileSave(slot, slot=True, newest=False) if salvando else None)
            text _("Espaço vazio") style "nb_dica" size tam align (0.5, 0.5) color "#c0c8d0"

screen partida_folha(r):
    $ tam = menu_tam()
    $ maior = texto_maior_ativo()
    $ c = r["contexto"]
    # A foto atravessa a folha e perde um pouco em cima e embaixo; quem cede altura no Texto maior é ela.
    add Crop((0, 70 if maior else 60, 874, 270 if maior else 330), Transform(partida_foto(r["slot"]), xysize=(874, 492)))
    vbox:
        pos (34, 292 if maior else 354)
        xsize 806
        spacing (8 if maior else 10)
        text r["titulo"] style "nb_documento_titulo" size (tam + 8) id "partida_titulo"
        if c:
            text " · ".join(x for x in (r["rota"], r["empresa"], r["lugar"]) if x) style "nb_documento_texto" size tam
            add Solid("#b9b29d") ysize 2
            text (__("Assunto: {assunto}").format(assunto=c["assunto"])) style "nb_documento_texto" size tam
            if c["pendencia"]:
                text _("Faltava fazer") style "nb_documento_meta" size (tam - 4)
                text c["pendencia"] style "nb_documento_texto" size tam bold True
            elif c["proximo"]:
                text _("Vem agora") style "nb_documento_meta" size (tam - 4)
                text c["proximo"] style "nb_documento_texto" size tam bold True
            text (r["origem"] + (": " + r["motivo"] if r["motivo"] else "") + ". " + r["data"]) style "nb_documento_meta" size (tam - 4)
        else:
            if r["motivo"]:
                text r["motivo"] style "nb_documento_texto" size tam bold True
            text _("Salva numa versão anterior do jogo. O resumo aparece depois que você salvar de novo.") style "nb_documento_texto" size tam
