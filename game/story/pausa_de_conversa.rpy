# pausa_de_conversa.rpy
# A caixa de fala some e quem fala fica em silêncio até o próximo toque. O sinal de continuar
# aparece desde o começo, e a pausa segue o avanço automático e o pular: ela nunca prende.
# A câmera e as poses são da cena. som="sala" tira só a música; som="nada" tira também o ambiente.

label pausa_de_conversa(som=None):
    $ renpy.dynamic("pausa_musica")
    $ pausa_musica = rw_audio_music_gain
    window hide
    if som:
        $ pausa_som(0.0, som == "nada")
    show screen pausa_conversa
    $ renpy.pause()
    hide screen pausa_conversa
    if som:
        $ pausa_som(pausa_musica, False)
    window auto
    return

init python:
    def pausa_som(musica, calar_sala):
        # O volume da mixagem, e não o das Preferências. rw_audio_volumes repõe a sala no
        # volume de sempre quando a música muda; por isso a sala é calada depois dele.
        store.rw_audio_music_gain = musica
        rw_audio_volumes()
        if calar_sala:
            for canal in ("music", "rw_music_tail", "rw_ambience", "rw_atmosphere"):
                renpy.music.set_volume(0.0, delay=0.15, channel=canal)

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
