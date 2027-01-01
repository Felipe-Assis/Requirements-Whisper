# Salvar e Carregar (T04). Tudo o que aparece sai do próprio espaço salvo (JSON, data e imagem):
# olhar um espaço nunca lê nem muda a partida aberta. As páginas numeradas continuam as do Ren'Py.
define PARTIDAS_POR_PAGINA = 6
# O motor leria as fotos das nove páginas em segundo plano, com o save aberto e sem a trava de disco.
define config.predict_file_pages = False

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
        hora, minuto = onde.get("hora"), onde.get("minuto")
        if not isinstance(hora, int) or not isinstance(minuto, int):
            return ""
        return "%dh" % hora + ("%02d" % minuto if minuto else "")

    _partidas_lidas = {}

    def partida_abre(slot):
        """Para o motor basta o arquivo existir. Só a leitura inteira separa a partida boa da danificada."""
        mtime = renpy.slot_mtime(slot)
        if mtime is None:
            return False
        if _partidas_lidas.get(slot) != mtime:
            try:
                if not renpy.loadsave.location.load(slot)[0]:
                    return False
                # A carga do motor faz esta mesma busca e para com erro se o JSON for número ou vazio.
                "_traceback" in renpy.slot_json(slot)
            except Exception:
                return False
            _partidas_lidas[slot] = mtime
        return True

    def partida_dados(slot):
        dados = renpy.slot_json(slot)
        return dados if isinstance(dados, python_dict) else {}

    def partida_contexto(dados):
        """O resumo gravado no save. Se falta algo, None: a tela mostra a partida como antiga."""
        c = dados.get("rw_retomada")
        campos = ("rota", "semana", "semana_concluida", "proxima_semana", "assunto", "feito", "pendencia", "proximo")
        if (not isinstance(c, python_dict) or any(k not in c for k in campos)
                or c["rota"] not in ("", "saude", "startup", "corporativo") or not isinstance(c["semana"], int)
                or any(not isinstance(c[k], (int, type(None))) for k in ("semana_concluida", "proxima_semana"))
                or any(not isinstance(c[k], str) for k in ("assunto", "feito", "pendencia", "proximo"))):
            return None
        return c

    def partidas_pagina_atual(salvando):
        """A página que a tela mostra e que as ações usam: "auto" ou um número."""
        pagina = str(persistent._file_page)
        if pagina in ("auto", "quick"):
            return "1" if salvando else "auto"
        return str(max(1, int(pagina))) if pagina.isdigit() else "1"

    def partidas_ultima_pagina(pagina):
        """São nove, ou até a última com partida: o jogo antigo deixava seguir além da 9. A página aberta
        também conta, senão apagar a última partida dela levaria a pessoa para outra."""
        ocupadas = [int(s.partition("-")[0]) for s in renpy.list_slots(r"\d+-[1-%d]$" % PARTIDAS_POR_PAGINA)]
        return max([9] + ocupadas + ([int(pagina)] if pagina.isdigit() else []))

    class PartidasNomePagina(FilePageNameInputValue):
        def __init__(self, salvando):
            super().__init__(pattern=_("Página {}"))
            self.salvando = salvando

        def get_page(self):
            return partidas_pagina_atual(self.salvando)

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
        """O que o espaço mostra. None se está vazio. Um save antigo só tem data, imagem e nome; um danificado, só a data."""
        if not renpy.can_load(slot):
            return None
        abre = partida_abre(slot)
        dados = partida_dados(slot) if abre else {}
        contexto = partida_contexto(dados)
        saida = False
        if not partida_automatica(slot):
            origem = __("Salvo por você")
        elif slot.startswith("quick-"):
            origem = __("Salvamento rápido")
        else:
            saida = slot == autosave_prefixo() + "saida"
            origem = __("Salvo quando você saiu do jogo") if saida else __("Salvo pelo jogo")
        nome = dados.get("_save_name")
        nome = nome if isinstance(nome, str) else ""
        rv = {"slot": slot, "abre": abre, "contexto": contexto, "origem": origem, "motivo": __(nome) if nome and not saida else "",
              "data": partida_data(slot), "rota": "", "empresa": "", "lugar": "", "proximo": ""}
        if not contexto:
            rv["titulo"] = __("Partida de {data}").format(data=rv["data"]) if abre else __("Não pode ser aberta")
            return rv
        # Com o estágio concluído, o que vinha a seguir pode já ter acontecido no epílogo.
        rv["proximo"] = "" if contexto["semana_concluida"] == 8 else contexto["proximo"]
        onde = dados.get("rw_onde")
        if not isinstance(onde, python_dict):
            onde = {}
        hora = partida_hora(onde)
        if contexto["semana_concluida"]:
            rv["titulo"] = __("Fim da semana {n}").format(n=contexto["semana"])
        else:
            rv["titulo"] = __("Semana {n}").format(n=contexto["semana"]) + (", " + hora if hora else "")
        rv["lugar"] = onde["lugar"] if isinstance(onde.get("lugar"), str) else ""
        rota = contexto["rota"]
        rv["rota"] = {"saude": __("Saúde"), "startup": __("Startup"), "corporativo": __("Corporativo")}.get(rota, __("Antes do estágio"))
        rv["empresa"] = {"saude": "ByeByeFumo", "startup": "GranaGo", "corporativo": "Compasso"}.get(rota, "")
        return rv

    def partida_nome(slot):
        r = partida_resumo(slot)
        if not r["abre"]:
            return __("Partida de {data}").format(data=r["data"])
        return ", ".join(x for x in (r["titulo"], r["empresa"], r["data"] if r["contexto"] else "") if x)

    def partida_gravar(slot):
        # FileSave lê o save que vai ser substituído e para com erro se o JSON dele não for um objeto.
        renpy.save(slot, extra_info=save_name)
        renpy.restart_interaction()

    class PartidaSalvar(FileSave):
        """O motor só pergunta quando o save tem foto. Aqui, todo espaço ocupado pergunta."""
        def __init__(self, slot):
            super().__init__(slot, newest=False, page="1", slot=True)
            self.alt = "[text]"

        def __call__(self):
            if not self.get_sensitive():
                return
            gravar = Function(partida_gravar, self.name)
            if not renpy.can_load(self.name):
                return gravar()
            layout.yesno_screen(__("Gravar por cima de “{partida}”?\nA partida que está neste lugar será perdida.").format(partida=partida_nome(self.name)), gravar)

    class PartidaApagar(FileDelete):
        alt = "[text]"

        def __init__(self, slot):
            super().__init__(slot, slot=True)

        def __call__(self):
            if self.get_sensitive():
                layout.yesno_screen(__("Apagar “{partida}”?\nNão será possível recuperá-la.").format(partida=partida_nome(self.name)),
                                    FileDelete(self.name, confirm=False, slot=True))

    def partida_focar(slot):
        # Pelo teclado, o cartão em foco abre. Com o mouse, só o clique abre: no caminho até os botões
        # o ponteiro cruza os outros cartões, e abrir cada um trocaria o alvo de Apagar e de Salvar.
        SetScreenVariable("foco", slot)()
        if renpy.display.focus.focus_type == "keyboard":
            SetScreenVariable("escolhida", slot)()

    def partidas_ir(salvando, pagina, parte=0):
        # Em Carregar, quem volta a uma página cai de novo na partida mais recente dela.
        esquecer = [] if salvando else [SetScreenVariable("escolhida", None)]
        return [SetField(persistent, "_file_page", pagina), SetScreenVariable("pagina_auto", parte), SetScreenVariable("foco", None)] + esquecer

# As escolhas moram aqui: SetScreenVariable só alcança a tela de fora, nunca a chamada com use.
screen save():
    tag menu
    default escolhida = None
    default foco = None
    default pagina_auto = 0
    use partidas(_("Salvar"), True, escolhida, foco, pagina_auto)

screen load():
    tag menu
    default escolhida = None
    default foco = None
    default pagina_auto = 0
    use partidas(_("Carregar"), False, escolhida, foco, pagina_auto)

screen partidas(titulo, salvando, escolhida, foco, pagina_auto):
    default nome_pagina = PartidasNomePagina(salvando)
    $ tam = menu_tam_toque()
    $ pagina = partidas_pagina_atual(salvando)
    $ automaticas = pagina == "auto"
    $ todas = partida_listar_automaticas() if automaticas else []
    $ partes = max(1, (len(todas) + PARTIDAS_POR_PAGINA - 1) // PARTIDAS_POR_PAGINA)
    $ parte = min(pagina_auto, partes - 1) if automaticas else 0
    if automaticas:
        $ slots = todas[parte * PARTIDAS_POR_PAGINA:][:PARTIDAS_POR_PAGINA]
    else:
        $ slots = [pagina + "-" + str(n + 1) for n in range(PARTIDAS_POR_PAGINA)]
    # Em Salvar, a primeira partida já abre na folha. Em Carregar, a mais recente das que abrem.
    if escolhida in slots and (salvando or renpy.can_load(escolhida)):
        $ aberta = escolhida
    else:
        $ boas = [] if salvando else [s for s in slots if partida_abre(s)]
        $ aberta = max(boas, key=renpy.slot_mtime) if boas else next((s for s in slots if renpy.can_load(s)), None)
    $ resumo = partida_resumo(aberta) if aberta else None

    # Antes do painel, para o campo do nome da página receber Delete primeiro.
    # Fora dos automáticos, voltar da página 1 leva à última parte deles: o 999 é cortado em partes - 1.
    $ antes = [("auto", n) for n in range(partes)] if automaticas else [] if salvando else [("auto", 999)]
    $ ultima = partidas_ultima_pagina(pagina)
    $ ordem = antes + [(str(n), 0) for n in range(1, ultima + 1)]
    $ lugar = ordem.index((pagina, parte))
    if lugar > 0:
        key "save_page_prev" action partidas_ir(salvando, *ordem[lugar - 1])
    if lugar < len(ordem) - 1:
        key "save_page_next" action partidas_ir(salvando, *ordem[lugar + 1])
    $ alvo = foco if foco in slots else aberta
    if alvo and renpy.can_load(alvo):
        key "save_delete" action [SetScreenVariable("escolhida", alvo), PartidaApagar(alvo)]

    $ toque = renpy.variant("touch")
    use menu_painel(titulo, abas=toque):
        if toque:
            use menu_cabecalho(titulo, abas=True):
                hbox:
                    xalign 0.5
                    spacing 8
                    use partidas_abas(salvando, automaticas)
                    if not automaticas:
                        use partidas_nome(nome_pagina)
                    use partidas_sync(salvando)
        else:
            hbox:
                spacing 8
                use partidas_abas(salvando, automaticas)
                null width 20
                use partidas_numeros(salvando, automaticas, partes, parte, ultima, pagina)
                if not automaticas:
                    use partidas_nome(nome_pagina)

        hbox:
            spacing 30
            fixed:
                xysize (760, 660)
                vbox:
                    spacing (0 if toque else 8)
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
                    text (_("Espaço vazio") if aberta else _("Escolha um espaço vazio para salvar.") if salvando else _("Nenhuma partida nesta página.")) style "nb_documento_texto" size tam align (0.5, 0.5)

        hbox:
            xfill True
            hbox:
                spacing 12
                if toque:
                    hbox:
                        spacing 4
                        use partidas_numeros(salvando, automaticas, partes, parte, ultima, pagina)
                textbutton _("Apagar…"):
                    style "menu_botao"
                    text_size tam
                    id "partida_apagar"
                    sensitive resumo is not None
                    action (PartidaApagar(aberta) if aberta else NullAction())
                if not toque:
                    use partidas_sync(salvando)
            if resumo and resumo["abre"] and not salvando:
                textbutton _("Continuar esta partida"):
                    style "partida_acao"
                    text_size tam
                    xalign 1.0
                    id "partida_continuar"
                    alt _("Continuar esta partida")
                    action FileLoad(aberta, slot=True, newest=False)
            elif aberta and salvando:
                textbutton _("Salvar neste lugar"):
                    style "partida_acao"
                    text_size tam
                    xalign 1.0
                    id "partida_salvar"
                    # A ação do motor marcaria o espaço salvo por último.
                    selected False
                    action PartidaSalvar(aberta)

screen partidas_abas(salvando, automaticas):
    $ tam = menu_tam_toque()
    textbutton _("Minhas partidas"):
        style "partida_aba"
        text_size tam
        id "pagina_minhas"
        selected not automaticas
        action partidas_ir(salvando, "1")
    if not salvando:
        textbutton _("Rápidos e automáticos"):
            style "partida_aba"
            text_size tam
            id "pagina_automaticos"
            selected automaticas
            action partidas_ir(salvando, "auto")

screen partidas_sync(salvando):
    $ tam = menu_tam_toque()
    if config.has_sync:
        if salvando:
            textbutton _("Enviar ao Ren'Py Sync") style "partida_aba" text_size tam action UploadSync()
        else:
            textbutton _("Baixar do Ren'Py Sync") style "partida_aba" text_size tam action DownloadSync()

screen partidas_numeros(salvando, automaticas, partes, parte, ultima, pagina):
    if automaticas:
        for n in range(partes):
            use partidas_pagina(str(n + 1), n == parte, partidas_ir(salvando, "auto", n))
    else:
        # Quem tem partida além da página 9 vê sete por vez e as setas, no mesmo espaço dos nove números.
        $ por_vez = 9 if ultima == 9 else 7
        $ inicio = (int(pagina) - 1) // por_vez * por_vez
        if inicio:
            textbutton "<" style "partida_pagina" id "paginas_anteriores" selected False action partidas_ir(salvando, str(inicio)) alt _("Páginas anteriores")
        for n in range(inicio + 1, min(inicio + por_vez, ultima) + 1):
            use partidas_pagina(str(n), pagina == str(n), partidas_ir(salvando, str(n)))
        if inicio + por_vez < ultima:
            textbutton ">" style "partida_pagina" id "paginas_seguintes" selected False action partidas_ir(salvando, str(inicio + por_vez + 1)) alt _("Páginas seguintes")

screen partidas_nome(nome_pagina):
    $ tam = menu_tam_toque()
    fixed:
        xysize (230, 112 if renpy.variant("touch") else 60)
        order_reverse True
        button:
            style "painel_nome_pagina"
            id "pagina_nome"
            key_events True
            action nome_pagina.Toggle()
            alt _("Mudar o nome desta página")
            if renpy.variant("touch"):
                xysize (230, 112)
            input:
                if renpy.variant("touch"):
                    yalign 0.5
                style "nb_dica"
                size (31 if renpy.variant("touch") else tam - 4)
                value nome_pagina

style partida_aba is menu_botao
style partida_aba_text is menu_botao_text

style partida_aba:
    variant "touch"
    xmaximum 280

style partida_acao is painel_principal
style partida_acao_text is painel_principal_text

style partida_acao:
    variant "touch"
    yminimum 112
    xmaximum 425

style partida_acao_text:
    variant "touch"
    yalign 0.5
    text_align 0.5

style painel_nome_pagina is painel_botao:
    padding (28, 15, 6, 15)
    background None
    # Durante a edição, o cursor já mostra o estado; o ✓ cobriria o nome.
    selected_foreground None
    selected_hover_foreground None

screen partidas_pagina(nome, marcada, acao):
    textbutton nome:
        style "partida_pagina"
        id ("pagina_" + nome)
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

style partida_cartao:
    variant "touch"
    ysize 110

style partida_pagina:
    variant "touch"
    xysize (112, 112)

style partida_pagina_text:
    variant "touch"
    size 31

style partida_cartao_vazio is partida_cartao:
    background pal_caixa("#101820", "#4a5662", 2)

# Tocar escolhe e mostra a folha. Num espaço vazio, em Salvar, já salva: não há o que perder.
screen partida_cartao(numero, slot, marcado, salvando):
    $ tam = menu_tam_toque()
    $ r = partida_resumo(slot)
    button:
        id ("slot_" + str(numero))
        if r:
            style "partida_cartao"
            selected marcado
            action SetScreenVariable("escolhida", slot)
            hovered Function(partida_focar, slot)
            unhovered SetScreenVariable("foco", None)
            alt (", ".join(x for x in (r["titulo"], r["empresa"], r["data"]) if x) + (__(", escolhida") if marcado else ""))
            hbox:
                spacing 20
                yalign 0.5
                if r["abre"]:
                    add partida_foto(slot) xysize (164, 92)
                else:
                    use partida_danificada(164, 92, 56)
                vbox:
                    yalign 0.5
                    spacing 4
                    text r["titulo"] style "nb_texto" size tam bold True
                    text (" · ".join(x for x in (r["empresa"], r["data"] if r["contexto"] or not r["abre"] else "") if x) or r["origem"]) style "nb_dica" size (31 if renpy.variant("touch") else tam - 4) color "#dce5ea"
        else:
            style "partida_cartao_vazio"
            if salvando:
                action [SetScreenVariable("escolhida", slot), PartidaSalvar(slot)]
                hovered Function(partida_focar, slot)
                unhovered SetScreenVariable("foco", None)
            else:
                action None
            text _("Espaço vazio") style "nb_dica" size tam align (0.5, 0.5) color "#c0c8d0"

# No lugar da foto, quando o arquivo não abre. O motivo vem escrito ao lado ou embaixo.
screen partida_danificada(largura, altura, tam):
    fixed:
        xysize (largura, altura)
        add Solid("#3b2a22")
        text "!" font gui.interface_text_font size tam bold True color "#ffcf99" align (0.5, 0.5) alt ""

screen partida_folha(r):
    $ tam = menu_tam_toque()
    $ maior = texto_maior_ativo() or renpy.variant("touch")
    $ c = r["contexto"]
    # A foto atravessa a folha e perde um pouco em cima e embaixo; quem cede altura no Texto maior é ela.
    if r["abre"]:
        add Crop((0, 70 if maior else 60, 874, 270 if maior else 330), Transform(partida_foto(r["slot"]), xysize=(874, 492)))
    else:
        use partida_danificada(874, 270 if maior else 330, 150)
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
                text _("Faltava fazer") style "nb_documento_meta" size (31 if renpy.variant("touch") else tam - 4)
                text c["pendencia"] style "nb_documento_texto" size tam bold True
            elif r["proximo"]:
                text _("Vem agora") style "nb_documento_meta" size (31 if renpy.variant("touch") else tam - 4)
                text r["proximo"] style "nb_documento_texto" size tam bold True
            text (r["origem"] + (": " + r["motivo"] if r["motivo"] else "") + ". " + r["data"]) style "nb_documento_meta" size (31 if renpy.variant("touch") else tam - 4)
        elif not r["abre"]:
            text _("O arquivo desta partida está danificado. Se quiser, apague para liberar o lugar.") style "nb_documento_texto" size tam
            text (r["origem"] + ". " + r["data"]) style "nb_documento_meta" size (31 if renpy.variant("touch") else tam - 4)
        else:
            if r["motivo"]:
                text r["motivo"] style "nb_documento_texto" size tam bold True
            text _("Salva numa versão anterior do jogo. O resumo aparece depois que você salvar de novo.") style "nb_documento_texto" size tam
