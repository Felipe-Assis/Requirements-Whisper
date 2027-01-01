# P12: o túnel da semana 1 volta na mão de quem joga, na quinta da semana 8. O pedido sai na entrada do
# túnel e só a confirmação se perde. Esperar ou tentar de novo manda o mesmo pedido: fica um café.
default st_tunel = None

# No corredor: a Lorena perto de quem joga, o Vinícius mais à frente.
define ST_TUNEL_LUGAR = {"st_qualidade": (1160, 1000, 0.56), "st_ceo": (1400, 830, 0.45)}

init python:
    def st_tunel_passo(etapa, gesto=None):
        store.st_tunel = dict(etapa=etapa, gesto=gesto or (st_tunel or {}).get("gesto"))


label st_tunel_volta:
    $ renpy.dynamic("rw_audio_activity")
    scene bg onibus_dia
    show st_ceo neutral at planos_pessoa(*ST_TUNEL_LUGAR["st_ceo"])
    show st_qualidade neutral at planos_pessoa(*ST_TUNEL_LUGAR["st_qualidade"])
    with fade
    "{i}Quinta-feira, 14h20. A equipe vai de ônibus até a Aceleradora Maré. Davi leva o celular da demo com as duas mãos, como quem carrega um bolo.{/i}"
    # No avanço rápido, a cena é contada em duas linhas.
    if renpy.is_skipping():
        "{i}No túnel, o sinal some. Você lança um café de R$ 5 e toca em Salvar. Quando a luz volta, aparece um café só.{/i}"
        $ st_tunel_passo("voltou")
        return
    st_ceo "\"Boa tarde, eu sou o Vinícius.\" Ou \"Boa tarde, meu nome é Vinícius\"? Gente, qual dos dois?"
    st_mentora "O que sair primeiro."
    st_mobile "Pô. O túnel."

    $ st_tunel_luz(0.34)
    with dissolve
    call pausa_de_conversa("sala") from _st_tunel_pausa
    show st_qualidade neutral
    st_qualidade "Oxe. Ninguém vai lançar nada?"
    st_mobile "Eu tô com as mãos ocupadas."
    "{i}Lorena olha para você.{/i}"
    st_qualidade "E aí, vai arriscar um café?"
    $ st_tunel_passo("salvar")
    $ rw_audio_activity = True
    window hide
    call screen st_tunel_cafe
    window auto
    if st_tunel["gesto"] == "tentou":
        st_qualidade "Eu também ia."
    else:
        "{i}Você vira o celular para baixo. Dá para ouvir o ônibus inteiro rangendo.{/i}"

    $ st_tunel_luz(1.0)
    with dissolve
    "{i}A tarde volta de uma vez pelas janelas. O celular vibra na sua mão.{/i}"
    $ st_tunel_passo("voltou")
    window hide
    call screen st_tunel_cafe
    window auto
    $ rw_audio_activity = False
    st_qualidade "Um."
    call pausa_de_conversa("sala") from _st_tunel_silencio
    st_techlead "Veja bem..."
    st_qualidade "Não estraga."
    show st_ceo thinking at planos_pessoa(*ST_TUNEL_LUGAR["st_ceo"])
    st_ceo "Posso voltar a ficar nervoso?"
    st_mentora "Agora pode."
    hide st_ceo
    hide st_qualidade
    with dissolve
    return


# Lugar e luz numa transform só: em duas, cada troca herda o zoom da anterior e a pessoa encolhe.
transform st_tunel_pessoa(x, y, z, luz):
    subpixel True
    xanchor 0.5 xpos x
    yanchor 1.0 ypos y
    zoom z
    matrixcolor TintMatrix(Color(rgb=(luz, luz, luz)))

init python:
    def st_tunel_luz(luz):
        """O túnel escurece o ônibus e quem está nele. O celular continua aceso."""
        renpy.show(("bg", "onibus_dia"), at_list=[demoday_luz(luz)])
        for pessoa in ("st_ceo", "st_qualidade"):
            config.show((pessoa, "neutral"), at_list=[st_tunel_pessoa(*ST_TUNEL_LUGAR[pessoa] + (luz,))])


screen st_tunel_cafe():
    modal True
    zorder 100
    on "show" action Function(renpy.retain_after_load)
    $ etapa = st_tunel["etapa"]
    $ tam = 34 if texto_maior_ativo() else 28
    fixed:
        pos ST_APARELHO
        xysize (646, 1042)
        use celular_moldura(_("GranaGo"), APP_CORES["startup"]["cor"], sub=(_("4G") if etapa == "voltou" else _("Sem sinal")), fundo=APP_CORES["startup"]["papel"], voltar=(_("Salvar") if etapa == "salvar" else _("Guardar")), voltar_acao=(Function(ui_manter_tela, st_tunel_passo, "preso") if etapa == "salvar" else Return() if etapa == "voltou" else [Function(st_tunel_passo, "preso", "esperou"), Return()]), voltar_id="st_tunel_voltar", veu=False):
            use st_onibus_corpo(etapa, tam)
    if etapa == "salvar":
        use st_fala_ao_lado("st_qualidade", _("Café, cinco reais. É só tocar em Salvar."))
    elif etapa == "preso":
        use st_fala_ao_lado("st_qualidade", _("Parou no meio. Foi assim que começou, né?") if st_viu_duplicado else _("Parou no meio. É bem aqui que a Bia tocava de novo."), _("Esperar"), [Function(st_tunel_passo, "preso", "esperou"), Return()], "st_tunel_esperar")
    else:
        use st_fala_ao_lado("st_mobile", _("E aí?"), _("Mostrar para a Lorena"), Return(), "st_tunel_mostrar")

screen st_onibus_corpo(etapa, tam):
    frame:
        background None
        padding (24, 26)
        vbox:
            xsize 564
            spacing 22
            if etapa == "voltou":
                text _("Lançamentos de hoje") style "miudo_titulo" size (tam + 6)
                frame:
                    style "miudo_cartao"
                    xfill True
                    hbox:
                        xfill True
                        text _("Café") style "miudo_texto" size (tam + 2)
                        text _("R$ 5,00") style "miudo_texto" size (tam + 2) bold True xalign 1.0 id "st_tunel_cafe_unico"
                text _("Confirmado agora.") style "miudo_meta" size tam
            else:
                text _("Novo gasto") style "miudo_titulo" size (tam + 6)
                frame:
                    style "miudo_cartao"
                    xfill True
                    vbox:
                        spacing 8
                        text _("Café") style "miudo_texto" size (tam + 2)
                        text _("R$ 5,00") style "miudo_titulo" size (tam + 22)
                        text _("Quinta") style "miudo_meta" size tam
                if etapa == "preso":
                    text _("Enviando… sem confirmação ainda.") style "miudo_texto" size tam id "st_tunel_estado"
                textbutton (_("Tentar de novo") if etapa == "preso" else _("Salvar")):
                    style "miudo_principal"
                    text_size (tam + 4)
                    xfill True
                    id "st_tunel_salvar"
                    default_focus True
                    action ([Function(st_tunel_passo, "preso", "tentou"), Return()] if etapa == "preso" else Function(ui_manter_tela, st_tunel_passo, "preso"))
