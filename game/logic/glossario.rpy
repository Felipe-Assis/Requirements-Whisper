# Palavra difícil (J10). Na fala: "deploy" vira {termo=deploy}deploy{/termo}.
#
# - No máximo duas marcas por fala, e só chaves de GLOSSARIO.
# - Quem explica é quem está falando. Na narração, diga quem: {termo=sprint:developer_management}.
# - A marca muda o texto da fala: conserve a tradução com `id <identificador antigo>`.
# - Fora da caixa de fala (histórico, celular) a marca some e fica só a palavra.
default persistent.rw_glossario_ativo = True

# Palavras que a pessoa abriu nesta partida, na ordem: {"termo", "quem", "semana"}. Não vale ponto.
default rw_palavras = []

define GLOSSARIO = {
    "deploy": (_("Deploy"), _("Colocar uma versão nova do programa para as pessoas usarem.")),
    "ci": (_("CI/CD"), _("É um robô que junta e testa o código de todo mundo. Dá para ele preparar a versão também.")),
    "sprint": (_("Sprint"), _("Um pedaço curto do projeto, de uma ou duas semanas. No fim dele, alguma coisa tem que estar pronta para mostrar.")),
    "homologacao": (_("Homologação"), _("É o ensaio. O sistema roda numa cópia, alguém confere, e só depois ele vai para todo mundo.")),
    "carga_tabagica": (_("Carga tabágica"), _("É a conta de quanto a pessoa já fumou na vida. A unidade é maços-ano.")),
}

python early:
    class TextoFala(TextoDestaque):
        """A fala com as palavras do glossário pontilhadas. No foco, a linha fica cheia e grossa."""

        def per_interact(self):
            if self.termos_ligados != store.glossario_ativo():
                self.dirty = True
                renpy.display.render.redraw(self, 0)
            super(TextoFala, self).per_interact()

        def tokenize(self, text):
            self.termos_ligados = store.glossario_ativo()
            return store.glossario_links(super(TextoFala, self).tokenize(text))

        def event(self, ev, x, y, st):
            # Da palavra em foco, a seta para o lado vai à outra palavra da fala, mesmo em outra linha.
            foco = renpy.display.focus
            if self.focusable and self.is_focused() and foco.argument is not None:
                passo = int(renpy.map_event(ev, "focus_right")) - int(renpy.map_event(ev, "focus_left"))
                palavras = sorted((f for f in foco.focus_list if f.widget is self and f.arg is not None), key=lambda f: f.arg)
                i = [f.arg for f in palavras].index(foco.argument) + passo if passo and palavras else -1
                if 0 <= i < len(palavras):
                    foco.pending_focus_type = "keyboard"
                    foco.change_focus(palavras[i])
                    raise renpy.IgnoreEvent()
            return super(TextoFala, self).event(ev, x, y, st)

        def render(self, width, height, st, at):
            texto = super(TextoFala, self).render(width, height, st, at)
            layout = self.get_layout()
            if not self.focusable or layout is None:
                return texto
            # O texto é desenhado na resolução da janela; os traços ficam por fora, em pixels do jogo.
            rv = renpy.Render(texto.width, texto.height)
            rv.blit(texto, (0, 0))
            for link, x, y, w, h, visivel in layout.hyperlinks:
                if self.slow and st < visivel:
                    continue
                x, y = layout.unscale_pair(x + layout.xoffset, y + layout.yoffset)
                w, h = layout.unscale_pair(w, h)
                focado = self.is_focused() and renpy.display.focus.argument == link
                largura, passo, altura = (int(w), int(w), 5) if focado else (5, 11, 4)
                ponto = renpy.render(Solid("#7DE2D1", xysize=(largura, altura)), largura, altura, st, at)
                for dx in range(0, max(1, int(w) - largura + 1), passo):
                    rv.blit(ponto, (int(x) + dx, int(y + h) - 3))
            return rv

    renpy.register_sl_displayable("texto_fala", TextoFala, "text", 0, scope=True, replaces=True
        ).add_positional("text"
        ).add_property("fundo"
        ).add_property("slow"
        ).add_property("slow_done"
        ).add_property("substitute"
        ).add_property("scope"
        ).add_property_group("text")

style glossario_link is hyperlink_text:
    color "#7DE2D1"
    hover_color "#ffffff"
    underline False
    hover_underline False

init python:
    def glossario_ativo():
        return bool(persistent.rw_glossario_ativo)

    def glossario_links(tokens):
        """Troca {termo=x} por um link interno; desligado, tira a marca."""
        rv = []
        for tipo, valor in tokens:
            if tipo == renpy.TEXT_TAG and valor.partition("=")[0] in ("termo", "/termo"):
                if glossario_ativo():
                    rv.append((tipo, "/a" if valor[0] == "/" else "a=termo:" + valor.partition("=")[2]))
            else:
                rv.append((tipo, valor))
        return rv

    # Em qualquer outro texto, a marca devolve só a palavra.
    config.custom_text_tags["termo"] = lambda tag, valor, conteudo: conteudo

    def glossario_abrir(valor):
        """Clique na palavra: mostra a explicação sem avançar a fala e guarda no notebook."""
        termo, _separador, quem = valor.partition(":")
        quem = quem or store._last_say_who or ""
        if quem not in AMIGOS_DATA:
            quem = ""
        if not any(p["termo"] == termo for p in store.rw_palavras):
            ui_manter_tela(store.rw_palavras.append, {"termo": termo, "quem": quem, "semana": agenda_semana_visivel()})
        renpy.run(Show("glossario_termo", termo=termo, quem=quem))

    def glossario_fechar():
        renpy.hide_screen("glossario_termo")
        # Sem isto o foco volta à palavra, e o Enter seguinte abriria a explicação de novo.
        renpy.set_focus(None, None)
        renpy.restart_interaction()

    config.hyperlink_handlers["termo"] = glossario_abrir

    def glossario_estilo_link(alvo):
        return style.glossario_link if alvo.startswith("termo:") else hyperlink_styler(alvo)

    style.default.hyperlink_functions = (glossario_estilo_link,) + style.default.hyperlink_functions[1:]

screen glossario_termo(termo, quem=""):
    modal True
    zorder 110
    $ titulo, explicacao = GLOSSARIO[termo]
    $ tam = 34 if texto_maior_ativo() else 30
    key "game_menu" action Function(glossario_fechar)
    frame:
        style "nb_documento"
        xfill False
        xsize 900
        xpos 150
        yanchor 1.0
        ypos (640 if texto_maior_ativo() else 690)
        padding (32, 26)
        vbox:
            spacing 18
            hbox:
                spacing 26
                if quem:
                    add Transform(AMIGOS_DATA[quem]["portrait"], xysize=(130, 130), fit="cover", xalign=0.5, yalign=0.2)
                vbox:
                    spacing 6
                    xsize (660 if quem else 816)
                    text titulo style "nb_documento_titulo" size (tam + 6)
                    if quem:
                        text AMIGOS_DATA[quem]["name"] style "nb_documento_meta" size (tam - 6)
                    text (__("“{texto}”").format(texto=__(explicacao))) style "nb_documento_texto" size tam
            hbox:
                xfill True
                hbox:
                    yalign 0.5
                    spacing 10
                    add rw_icone("visto", "#2e6a4e", 22, yalign=0.5)
                    text _("Guardada no notebook") style "nb_documento_meta" size (tam - 4) yalign 0.5
                textbutton _("Fechar (Esc)"):
                    style "painel_botao"
                    text_size tam
                    xalign 1.0
                    id "glossario_fechar"
                    default_focus True
                    action Function(glossario_fechar)

# Bloco da aba Registros do notebook (use glossario_palavras(tam)).
screen glossario_palavras(tam=28):
    vbox:
        spacing 14
        text _("Palavras que você tocou") style "nb_secao" font gui.notebook_font size (tam + 2)
        if not rw_palavras:
            frame:
                style "nb_cartao"
                text _("Toque numa palavra pontilhada de uma fala para guardar aqui.") style "nb_texto" font gui.notebook_font size tam
        for palavra in rw_palavras:
            $ titulo, explicacao = GLOSSARIO[palavra["termo"]]
            $ onde = __("Semana {n}").format(n=palavra["semana"])
            frame:
                style "nb_cartao"
                vbox:
                    spacing 6
                    text titulo style "nb_texto" font gui.notebook_font size tam bold True
                    text explicacao style "nb_texto" font gui.notebook_font size tam
                    text (AMIGOS_DATA[palavra["quem"]]["name"] + " · " + onde if palavra["quem"] else onde) style "nb_dica" font gui.notebook_font size (tam - 4)
