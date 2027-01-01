# "Onde eu parei" (T05): uma tela curta depois de carregar, uma vez por carregamento.
# Quem voltou depois de três dias ou mais lê também a fala de quem orienta a rota, na mesma tela.
default persistent.rw_retomada_ativa = True
define RETOMADA_AUSENCIA = 72 * 3600

init 13 python:
    import hashlib as _retomada_hash
    import time as _retomada_time

    class _RetomadaVolta(NoRollback):
        """Criada no init e fora da partida: voltar a fala ou salvar não traz a tela de novo."""
        def __init__(self):
            self.slot = None
            self.dados = None

    retomada_volta = _RetomadaVolta()

    # O motor não diz às callbacks de carga qual espaço foi aberto.
    class FileLoad(FileLoad):
        def __call__(self):
            slot = _retomada_slot(self.name, self.page, self.slot)
            # O arquivo pode ter se estragado depois de a lista abrir: aqui a leitura é nova.
            _partidas_lidas.pop(slot, None)
            if renpy.can_load(slot) and not partida_abre(slot):
                renpy.notify(__("Esta partida não pode ser aberta."))
                return
            # Com pergunta antes, quem carrega é outra ação igual a esta, já sem confirm.
            if main_menu or not self.confirm:
                retomada_volta.slot = slot
            return super().__call__()

    def _retomada_slot(nome, pagina, slot):
        if slot:
            return nome
        # O mesmo nome que o motor monta com página e número, como em QuickLoad.
        return "%s-%s" % (persistent._file_page if pagina is None else pagina, nome)

    def retomada_ausente(salvo_em, agora):
        return isinstance(salvo_em, (int, float)) and agora - salvo_em >= RETOMADA_AUSENCIA

    def retomada_feito(c):
        """Frase inteira: o save guarda só um título, da semana ou do registro."""
        if not c["feito"]:
            return ""
        for n in (c["semana"], c["semana"] - 1):
            if c["feito"] == __("Semana {n} concluída").format(n=n):
                return __("Você terminou a semana {n}.").format(n=n)
        return __("Você anotou no notebook: {titulo}.").format(titulo=c["feito"])

    def retomada_linhas(r):
        """Por último, Ficou no meio e Vem agora. O que falta combinar na agenda ou rever passa na frente da frase da semana."""
        c = r["contexto"]
        aconteceu, meio, vem = retomada_historia(c) or ("", "", "")
        if c["pendencia"]:
            # Marco gravado antes desta versão trazia o trabalho da semana no lugar da conversa com a mentoria.
            meio, vem = c["pendencia"], __("Conferir a agenda com a mentoria.") if c["proxima_semana"] else r["proximo"]
        return aconteceu or retomada_feito(c), meio, vem or r["proximo"]

    def retomada_montar(slot, agora=None):
        """Dados da tela, tirados do espaço carregado. A fala usa a partida já aberta."""
        r = partida_resumo(slot)
        if r is None:
            return None
        c = r["contexto"]
        r["quem"] = r["fala"] = ""
        r["linhas"] = retomada_linhas(r) if c else ()
        # Só a partida antiga mostra a foto. Montada na tela, o motor a leria sempre, por previsão.
        r["foto"] = Null() if c else Crop((0, 60, 1080, 440), Transform(partida_foto(slot), xysize=(1080, 608)))
        salvo_em = partida_dados(slot).get("_ctime")
        # Na primeira semana não há fala: a pessoa pode ainda não conhecer quem orienta. No epílogo, a da oitava
        # semana anunciaria a implantação que já passou.
        if c and c["rota"] and c["semana_concluida"] != 8 and retomada_ausente(salvo_em, _retomada_time.time() if agora is None else agora):
            semana = c["proxima_semana"] or c["semana"]
            if semana in AGENDA_FALAS_SEMANA[c["rota"]]:
                r["quem"] = AGENDA_MENTORES[c["rota"]]
                r["fala"] = agenda_fala_abertura(semana, c["rota"])
                r["voz_id"] = "semana_" + _retomada_hash.md5(r["fala"].encode("utf-8")).hexdigest()[:8]
                r["voz_pendente"] = 10
        return r

    def retomada_depois_de_carregar():
        slot, retomada_volta.slot = retomada_volta.slot, None
        retomada_volta.dados = retomada_montar(slot) if slot and persistent.rw_retomada_ativa else None

    def retomada_fechar():
        retomada_volta.dados = None
        renpy.restart_interaction()

    def retomada_esquecer():
        # Voltar ao menu principal sem fechar a tela não pode levá-la para uma partida nova.
        retomada_volta.slot = retomada_volta.dados = None

    config.start_callbacks.append(retomada_esquecer)
    config.after_load_callbacks.append(retomada_depois_de_carregar)

    def retomada_tocar():
        r = retomada_volta.dados
        if not r or not r.get("voz_pendente"):
            return
        if renpy.is_skipping():
            r["voz_pendente"] = 0
            return
        arquivo = rw_voz_arquivo(r["voz_id"], baixar=True)
        if arquivo:
            renpy.music.play(arquivo, channel="voice", loop=False)
        # Só a versão web pode abrir o resumo enquanto a fala ainda está a caminho.
        if not arquivo and renpy.emscripten and rw_voz_arquivo(r["voz_id"], pedido=True):
            r["voz_pendente"] -= 1
        else:
            r["voz_pendente"] = 0

    def retomada_acompanhar():
        # A tela só existe enquanto há o que mostrar, porque o motor só respeita o modal da tela de fora.
        # Ela dá lugar à pergunta de sair do jogo, que fica numa camada mais baixa.
        mostrar = retomada_volta.dados is not None and not main_menu and not _menu and not renpy.get_screen("confirm")
        if mostrar and not renpy.get_screen("retomada_resumo"):
            renpy.show_screen("retomada_resumo")
            # O resumo é novo mesmo quando a fala de baixo volta de um save.
            # A pergunta de sair pode ocultá-lo e mostrá-lo de novo.
            retomada_tocar()
        elif not mostrar and renpy.get_screen("retomada_resumo"):
            rw_voz_cortar()
            renpy.hide_screen("retomada_resumo")

    config.interact_callbacks.append(retomada_acompanhar)

# Acima de qualquer tela que estivesse aberta ao salvar: celular, bancada, jogo ou guia.
screen retomada_resumo():
    modal True
    zorder 500
    if retomada_volta.dados:
        if retomada_volta.dados.get("voz_pendente"):
            timer 1.0 repeat True action Function(retomada_tocar)
        use retomada_painel(retomada_volta.dados)

screen retomada_painel(r):
    $ tam = 36 if texto_maior_ativo() else 30
    $ c = r["contexto"]
    add Solid("#05080bb8")
    if r["quem"]:
        add Transform(r["quem"] + " neutral", ysize=1500, fit="contain", anchor=(0.5, 0.0), pos=(1540, 190))
    key "game_menu" action Function(retomada_fechar)
    frame:
        style "nb_painel"
        xsize 1080
        pos (260, 0.5)
        yanchor 0.5
        padding (48, 40)
        vbox:
            spacing 22
            if not c:
                # Partida antiga: a foto atravessa o painel e o resto fica embaixo.
                add r["foto"] xoffset -48 yoffset -40
            vbox:
                spacing 6
                text r["titulo"] style "nb_titulo" size (tam + 14)
                if c and c["rota"]:
                    text (__("Com a equipe do {projeto}").format(projeto=r["empresa"]) + (" · " + r["lugar"] if r["lugar"] else "")) style "nb_dica" size (tam - 4)
                elif c:
                    text r["rota"] style "nb_dica" size (tam - 4)
            if c:
                for rotulo, texto in zip((_("Por último"), _("Ficou no meio"), _("Vem agora")), r["linhas"]):
                    if texto:
                        vbox:
                            spacing 2
                            text rotulo style "nb_texto" size (tam - 4) color "#ffd84d" bold True
                            text texto style "nb_texto" size tam
            else:
                text _("Salva numa versão anterior do jogo. O resumo aparece depois que você salvar de novo.") style "nb_texto" size tam
            if r["fala"]:
                frame:
                    background pal_caixa("#1f2730", barra="#ff9c7a", barra_larg=8)
                    padding (28, 18, 20, 18)
                    xfill True
                    hbox:
                        spacing 20
                        fixed:
                            xysize (100, 100)
                            add Transform("gui/icones/circulo.svg", matrixcolor=TintMatrix("#dce5ea"), xysize=(100, 100))
                            add AlphaMask(Transform(AMIGOS_DATA[r["quem"]]["portrait"], xysize=(100, 100), fit="cover"),
                                          Transform("gui/icones/circulo.svg", xysize=(100, 100)))
                        vbox:
                            xsize 800
                            spacing 4
                            hbox:
                                spacing 22
                                text AMIGOS_DATA[r["quem"]]["name"] style "nb_texto" size (tam - 4) bold True color "#ff9c7a" yalign 0.5
                                $ gravacao = rw_voz_arquivo(r["voz_id"])
                                if gravacao:
                                    key "K_r" action Play("voice", gravacao)
                                    textbutton _("Repetir"):
                                        id "retomada_repetir"
                                        style "painel_botao"
                                        text_size (tam - 4)
                                        padding (16, 6)
                                        alt _("Repetir fala. Tecla R.")
                                        action Play("voice", gravacao)
                            text r["fala"] style "nb_texto" size tam id "retomada_fala"
            hbox:
                spacing 24
                textbutton _("Continuar"):
                    style "painel_principal"
                    text_size tam
                    id "retomada_continuar"
                    default_focus True
                    action Function(retomada_fechar)
                textbutton _("Não mostrar mais ao voltar"):
                    style "painel_botao"
                    text_size (tam - 4)
                    yalign 0.5
                    id "retomada_desligar"
                    selected False
                    action [SetField(persistent, "rw_retomada_ativa", False), Function(retomada_fechar)]
