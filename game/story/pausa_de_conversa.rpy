# pausa_de_conversa.rpy
# A caixa de fala some e quem fala fica em silêncio até o próximo toque. O sinal de continuar
# aparece desde o começo, e a pausa segue o avanço automático e o pular: ela nunca prende.
# A câmera e as poses são da cena. som="sala" tira só a música. Para tirar também o ambiente, a cena
# põe rw_pausa_comeca() e rw_pausa_termina() em volta da pausa.

# A mixagem lê este valor (rw_audio_volumes). Por ficar na partida, a música segue calada ao carregar no meio.
default rw_pausa_musica = False

label pausa_de_conversa(som=None):
    window hide
    $ rw_pausa_musica = som == "sala"
    show screen pausa_conversa
    $ renpy.pause()
    hide screen pausa_conversa
    $ rw_pausa_musica = False
    window auto
    return

transform pausa_sinal:
    alpha 1.0
    ease 0.65 alpha 0.35
    ease 0.65 alpha 1.0
    repeat

screen pausa_conversa():
    zorder 90
    button:
        id "pausa_continuar"
        xalign 1.0
        yalign 1.0
        offset (-70, -78)
        padding (26, 14)
        background Solid("#101820e6")
        hover_background Solid("#2a333d")
        alt __("Pausa na conversa. Continuar")
        action Return(True)
        hbox:
            spacing 14
            text __("Continuar") size (34 if texto_maior_ativo() else 28) color "#ffffff" yalign 0.5
            if hud_movimento():
                text "▶" font "DejaVuSans.ttf" prefer_emoji False size 24 color "#ffd45e" yalign 0.5 at pausa_sinal
            else:
                text "▶" font "DejaVuSans.ttf" prefer_emoji False size 24 color "#ffd45e" yalign 0.5
