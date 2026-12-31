# A página r18 usa este mesmo ambiente de ondas. A direção musical da
# cena seguinte volta a valer assim que o plano termina.
default persistent.mar_janeiro_visto = False

init python:
    def mar_janeiro():
        palavra = __("JANEIRO")
        if _preferences.language == "english" and palavra == "JANEIRO":
            return "JANUARY"
        return palavra

    def mar_risco(texto):
        return Text(texto, size=54, bold=True, color="#261306", outlines=[], substitute=False)

    def mar_escrito(luz, texto):
        praia = mar_vivo(luz)
        praia.risco = Transform(mar_risco(texto), rotate=11.5, rotate_pad=False, yzoom=.77)
        return Transform(praia, crop=(1170, 524, 640, 360), xysize=(1920, 1080))

screen mar_passagem(luz, texto, descricao):
    modal True
    zorder 500
    default quadro = mar_escrito(luz, texto)
    add quadro alt descricao
    key "dismiss" action Return()
    if persistent.mar_janeiro_visto:
        key "skip" action Return()
    timer 7.5 action Return()

label mar_virada:
    if persistent.mar_janeiro_visto and renpy.is_skipping():
        return
    $ renpy.dynamic("rw_audio_in_transit")
    $ rw_audio_in_transit = True
    $ rw_audio_context = None
    $ rw_audio_music_stop(0.)
    python hide:
        for canal in ("rw_atmosphere", "rw_travel", "sound", "voice", "rw_notice", "rw_ui"):
            renpy.music.stop(channel=canal, fadeout=0.)
        renpy.music.play("audio/local/ambience/orla_parque.ogg", channel="rw_ambience", relative_volume=.55, fadeout=0.)
    $ cam25_corta()
    scene expression Transform(mar_vivo().original, crop=(1170, 524, 640, 360), xysize=(1920, 1080)) as bg
    window hide None
    call screen mar_passagem("manha", mar_janeiro(), _("Uma onda apaga a palavra janeiro da areia. Começa fevereiro."))
    $ persistent.mar_janeiro_visto = True
    $ renpy.music.stop(channel="rw_ambience", fadeout=.25)
    window auto
    return
