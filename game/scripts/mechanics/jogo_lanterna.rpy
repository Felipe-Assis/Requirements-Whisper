# "Só a lanterna": a luz acabou na casa de Joice; o celular ilumina, e o que está no centro da luz pode ser pego.

image bg joice_casa_chuva_noite = "images/evolucao/joice/planos/casa_chuva_noite.webp"
image bg joice_sofa_chuva_noite = "images/evolucao/joice/planos/sofa_chuva_noite.webp"
image bg joice_sofa_apagao = "images/evolucao/joice/planos/sofa_apagao.webp"
image bg joice_sofa_vela = "images/evolucao/joice/planos/sofa_vela.webp"
image bg joice_casa_vela = "images/evolucao/joice/planos/casa_vela.webp"
image joice desenha_neutral = "images/characters/joice/desenha_neutral.png"

# Joice na luz da sala: só a claridade da rua, ou a vela.
transform jc_no_escuro:
    matrixcolor TintMatrix("#5b678f") * BrightnessMatrix(-0.05)
transform jc_na_vela:
    matrixcolor TintMatrix("#f2c79a") * BrightnessMatrix(-0.03)

init python:
    import pygame_sdl2 as _jc_pygame

    LANTERNA_SALA = (1440, 810)

    class JcFacho(renpy.Displayable):
        """O escuro da sala com um furo no facho do celular. Segue o mouse, o dedo ou as setas."""

        def __init__(self, x, y, **kwargs):
            super(JcFacho, self).__init__(**kwargs)
            self.x, self.y = x, y
            # Com a seta para baixo no fim da sala, o teclado passa para os botões.
            self.nos_botoes = False
            self.breu = Transform(JC_PASTA + "breu.webp", zoom=3.0)

        def render(self, width, height, st, at):
            w, h = LANTERNA_SALA
            rv = renpy.Render(w, h)
            rv.xclipping = rv.yclipping = True
            breu = renpy.render(self.breu, w * 3, h * 3, st, at)
            bw, bh = breu.get_size()
            rv.blit(breu, (int(self.x * w / 100 - bw / 2), int(self.y * h / 100 - bh / 2)))
            return rv

        def ilumina(self, x, y):
            """Leva a luz até x, y (em %). Devolve uma jogada quando ela acha alguém parado."""
            self.x, self.y = max(0.0, min(100.0, x)), max(0.0, min(100.0, y))
            renpy.redraw(self, 0)
            e = store.jc_lanterna
            alvo = lanterna_alvo(e, self.x, self.y)
            if alvo == "arara" and not e["susto"]:
                return ("susto", self.x, self.y)
            tela = renpy.get_screen("jc_lanterna_tela")
            if tela and tela.scope.get("alvo") != alvo:
                tela.scope["alvo"] = alvo
                renpy.restart_interaction()

        def event(self, ev, x, y, st):
            w, h = LANTERNA_SALA
            if ev.type in (_jc_pygame.MOUSEMOTION, _jc_pygame.MOUSEBUTTONDOWN, _jc_pygame.MOUSEBUTTONUP):
                if not (0 <= x < w and 0 <= y < h):
                    return None
                self.nos_botoes = False
                jogada = self.ilumina(x * 100.0 / w, y * 100.0 / h)
                if ev.type == _jc_pygame.MOUSEBUTTONUP and ev.button == 1:
                    return ("pega", self.x, self.y)
                return jogada
            if self.nos_botoes:
                if renpy.map_event(ev, "focus_up"):
                    self.nos_botoes = False
                    renpy.display.focus.clear_focus()
                    renpy.restart_interaction()
                    raise renpy.IgnoreEvent()
                return None
            for tecla, dx, dy in (("focus_left", -3, 0), ("focus_right", 3, 0), ("focus_up", 0, -5), ("focus_down", 0, 5)):
                if renpy.map_event(ev, tecla):
                    if dy > 0 and self.y >= 97:
                        self.nos_botoes = True
                        return None
                    jogada = self.ilumina(self.x + dx, self.y + dy)
                    if jogada:
                        return jogada
                    raise renpy.IgnoreEvent()
            if renpy.map_event(ev, "button_select") and ev.type == _jc_pygame.KEYDOWN:
                return ("pega", self.x, self.y)
            return None

    def lanterna_junta(drags, drop):
        """O fósforo solto em cima da vela acende."""
        if drop is not None:
            return ("acende",)
        drags[0].snap(drags[0].start_x, drags[0].start_y, 0.15 if jc_movimento() else 0)

# Devolve False quando a pessoa prefere esperar a luz voltar.
label jc_lanterna_jogo:
    $ renpy.dynamic("rw_audio_activity", "_jc_fim")
    $ rw_audio_activity = True
    $ jc_lanterna = lanterna_nova()
    $ _jc_fim = False
    window hide
    while not _jc_fim:
        $ jc_boca(jc_lanterna["fala"])
        call screen jc_lanterna_tela
        if _return[0] == "desiste":
            window auto
            return False
        $ _jc_fim = lanterna_jogada(jc_lanterna, _return)
    $ jc_concluir("lanterna", current_route())
    scene bg joice_casa_vela
    with Dissolve(1.0)
    # A sala aparece à luz da vela antes de o painel entrar.
    pause 1.6
    call screen jc_lanterna_fim
    window auto
    return True

screen jc_lanterna_tela():
    modal True
    zorder 120
    $ e = jc_lanterna
    $ t = jc_tam()
    $ falta = lanterna_falta(e)
    $ w, h = LANTERNA_SALA
    default alvo = lanterna_alvo(e, e["x"], e["y"])
    default facho = JcFacho(e["x"], e["y"])

    add Solid("#0b2522")
    fixed:
        pos (0, 92)
        xysize LANTERNA_SALA
        add jc_img("sala_lanterna") xysize LANTERNA_SALA
        for k in falta:
            $ o = LANTERNA_COISAS[k]
            add jc_img(o.get("imagem", k)) anchor (0.5, 0.5) pos (int(o["x"] * w / 100), int(o["y"] * h / 100)) xysize (int(o["w"] * w / 100), 90) fit "contain"
        add facho
    use jc_missao(_("Só a lanterna"), __("A luz acabou na casa de {joice}. Ache a vela, os fósforos e o caderno com a luz do seu celular.").format(joice=__(NOME_JOICE)))

    frame:
        style "jc_painel"
        pos (1440, 92)
        xysize (480, 810)
        padding (24, 20)
        vbox:
            spacing 16
            use jc_criterios(lanterna_criterios(e))
            text (__("Risque o fósforo para acender a vela.") if not falta
                else __("Na luz: {coisa}. Clique ou Enter para pegar.").format(coisa=__(LANTERNA_COISAS[alvo]["nome"])) if alvo in LANTERNA_COISAS
                else __("Na luz: {coisa}. Clique ou Enter para olhar.").format(coisa=__(LANTERNA_OUTRAS[alvo]["nome"])) if alvo
                else __("Nada para pegar aqui. Continue procurando.")):
                style "jc_texto"
                size (t + 1)
                color "#ffe2a0"
                id "jc_na_luz"
                yminimum 110
                substitute False
            text _("Bolso") style "jc_texto" size t bold True
            fixed:
                xysize (432, 170)
                if not e["tem"]:
                    text _("O que você achar vem para cá.") style "jc_texto" size (t - 2) color "#cfe3dc"
                elif falta:
                    for i, k in enumerate(e["tem"]):
                        add jc_img(k) pos (i * 145, 0) xysize (130, 140) fit "contain"
                else:
                    add jc_img("caderno") pos (290, 0) xysize (130, 140) fit "contain"
                    draggroup:
                        drag:
                            drag_name "vela"
                            id "jc_vela"
                            draggable False
                            droppable True
                            focus_mask None
                            pos (0, 0)
                            add jc_img("vela") xysize (130, 140) fit "contain"
                        drag:
                            drag_name "fosforo"
                            id "jc_fosforo"
                            droppable False
                            drag_offscreen True
                            focus_mask None
                            pos (145, 0)
                            dragged lanterna_junta
                            clicked Return(("acende",))
                            alt _("Fósforos: leve até a vela")
                            add jc_img("fosforo") xysize (130, 140) fit "contain"
            if not falta:
                textbutton _("Riscar o fósforo"):
                    style "jc_principal"
                    text_size t
                    id "jc_acende"
                    default_focus True
                    action Return(("acende",))
    fixed:
        pos (0, 902)
        use jc_voz(e["fala"], 1440)
    frame:
        style "jc_painel"
        pos (1456, 902)
        xysize (464, 178)
        padding (12, 12)
        vbox:
            spacing 10
            hbox:
                spacing 10
                textbutton _("Dica"):
                    style "jc_botao"
                    text_size t
                    id "jc_dica"
                    action Return(("dica",))
                textbutton _("Esperar a luz"):
                    style "jc_botao"
                    text_size t
                    id "jc_desiste"
                    action Return(("desiste",))
            text _("Mouse, dedo ou setas movem a luz. Clique ou Enter pega.") style "jc_texto" size (t - 3) color "#cfe3dc" id "jc_como"

screen jc_lanterna_fim():
    modal True
    zorder 120
    use jc_fim_painel(__("Meia hora sem luz"), [
        __("Vocês põem a vela na mesinha. A chuva continua lá fora, e agora dá para ver o sofá."),
        __("Conquista: Meia hora sem luz.")], alto=True)

screen jc_desenho_tela(em_cena=False):
    # O desenho torto: aparece na cena e pode ser revisto pelo notebook.
    modal True
    zorder 300
    # Pelo notebook a tela só some; na cena, devolve o controle à história.
    $ fechar = Return(True) if em_cena else Hide("jc_desenho_tela")
    add Solid("#0b0a12d8")
    vbox:
        align (0.5, 0.5)
        spacing 20
        frame:
            background Solid("#fbf7ee")
            padding (16, 16)
            xalign 0.5
            add Transform(jc_img("desenho_joice"), zoom=0.95) alt _("Desenho torto da sala: o sofá, a vela e a arara de roupas, que sorri e segura uma xícara.")
        textbutton _("Guardar o desenho"):
            style "jc_principal"
            text_size jc_tam() + 3
            xalign 0.5
            id "jc_desenho_fecha"
            default_focus True
            action fechar
    key "game_menu" action fechar
