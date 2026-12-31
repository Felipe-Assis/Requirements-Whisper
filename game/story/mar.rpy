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

    def mar_escrito(luz, texto, vestido=False, bolso=True, parado=False):
        praia = mar_vivo(luz)
        if vestido:
            praia.vestido = True
            praia.risco = VestidoAreia(texto, bolso)
            praia.original = Transform(praia.original, crop=(1520, 680, 256, 144), xysize=(1920, 1080))
            return Fixed(praia.original, praia.risco, xysize=(1920, 1080)) if parado else praia
        praia.risco = Transform(mar_risco(texto), rotate=11.5, rotate_pad=False, yzoom=.77)
        return Transform(praia, crop=(1170, 524, 640, 360), xysize=(1920, 1080))

screen mar_passagem(luz, texto, descricao, vestido=False):
    modal True
    zorder 500
    default quadro = mar_escrito(luz, texto, vestido)
    add quadro alt descricao
    key "dismiss" action Return()
    if not vestido and persistent.mar_janeiro_visto:
        key "skip" action Return()
    timer (9.5 if vestido else 7.5) action Return()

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

init python:
    def mar_passeio(programa, semana, dia):
        if programa not in ("orla", "orla_noite") or semana < 5 or not momento_falta("vestido_areia"):
            return False
        return not rw_tempo(current_route(), semana, dia, game_hour, "orla")["chove"]

    class VestidoAreia(renpy.Displayable):
        def __init__(self, texto, bolso):
            super().__init__()
            self.bolso = bolso
            self.assinou = texto.startswith(__(NOME_JOICE).upper())
            self.inicial = texto.split()[-1] if texto and (not self.assinou or " " in texto) else ""

        def render(self, width, height, st, at):
            from math import hypot, sin
            rv = renpy.Render(1920, 1080)
            c = rv.canvas()

            def sulco(pontos, raio=8):
                # Curva pelo centro do dedo. A areia levantada acompanha só um dos lados.
                pts = [pontos[0]] + pontos + [pontos[-1]]
                traco = []
                for a, b, d, e in zip(pts, pts[1:], pts[2:], pts[3:]):
                    passos = max(2, int(hypot(d[0]-b[0], d[1]-b[1]) / 2))
                    for i in range(passos):
                        t = i / passos
                        x, y = [v + .5*t*(w-u + t*(2*u-5*v+4*w-z + t*(3*(v-w)+z-u)))
                                   for u, v, w, z in zip(a, b, d, e)]
                        x, y = x - .15*(y-310), y + .14*(x-960)
                        traco.append((int(x + 1.2*sin(y*.079)), int(y + sin(x*.095))))
                for dx, dy, extra, cor in ((-2, 3, 2, "#fff3c37c"), (0, 0, 1, "#88412467"), (1, -1, -1, "#3b1c0b91")):
                    for i, (x, y) in enumerate(traco):
                        ponta = min(i+1, len(traco)-i, 8)/8.
                        r = (raio + extra) * ponta * (.95 + .14*sin(i*.09) + .09*sin(x*.38+y*.3))
                        if r >= 1:
                            c.circle(cor, (x+dx, y+dy), int(r))

            # Alças, decote, cintura e a barra feita num gesto só.
            sulco([(822,155),(813,105),(822,73),(844,77),(863,130)], 6)
            sulco([(1040,131),(1056,72),(1081,69),(1090,97),(1084,148)], 6)
            sulco([(803,145),(862,129),(939,162),(970,164),(1042,127),(1099,143)])
            sulco([(818,133),(835,192),(863,253),(828,309),(731,400),(600,500),(566,528)])
            sulco([(1088,129),(1075,190),(1051,252),(1102,312),(1200,388),(1321,477),(1361,508)])
            sulco([(545,515),(627,546),(743,534),(904,571),(1019,543),(1169,556),(1314,509),(1374,508)], 10)
            sulco([(841,243),(943,259),(1010,249),(1071,241)], 6)
            sulco([(893,274),(842,354),(769,419)], 5)
            sulco([(954,301),(935,403),(931,497)], 5)
            sulco([(1001,268),(1024,318),(1036,372)], 4)
            if self.bolso:
                sulco([(984,377),(1004,453),(1042,475),(1147,454),(1174,429),(1152,344)], 6)
                sulco([(970,386),(1059,364),(1165,351)], 6)
            if self.assinou:
                sulco([(1012,399),(1034,394),(1037,425),(1026,437),(1014,430)], 4)
                sulco([(1059,391),(1048,399),(1050,421),(1064,429),(1074,416),(1070,396),(1056,391)], 4)
                sulco([(1083,388),(1090,424)], 4)
                sulco([(1119,387),(1108,384),(1100,403),(1111,420),(1125,412)], 4)
                sulco([(1145,380),(1127,383),(1130,399),(1135,415),(1155,410)], 4)
                sulco([(1129,399),(1147,396)], 4)
            if self.inicial:
                self.rubrica(rv, sulco)
            return rv

        def rubrica(self, rv, sulco):
            letras = {
                "E": [[(842,439),(801,441),(802,470),(800,505),(844,503)],[(799,472),(838,471)]],
                "W": [[(785,443),(800,503),(819,462),(836,502),(859,437)]],
                "I": [[(802,444),(840,440)],[(822,443),(818,504)],[(798,505),(841,501)]],
                "M": [[(789,505),(797,442),(823,479),(848,442),(851,506)]],
            }
            import unicodedata
            letra = unicodedata.normalize("NFD", self.inicial)
            if letra[0] in letras and (len(letra) == 1 or letra[1:] == "\u0301"):
                for linha in letras[letra[0]]:
                    sulco(linha, 5)
                if len(letra) > 1:
                    sulco([(821,427),(842,408)], 5)
            else:
                for cor, dx, dy in (("#ffe1ac91",-2,3),("#38190990",0,0)):
                    inicial = Text(self.inicial, size=79, italic=True, color=cor, outlines=[], substitute=False)
                    glifo = renpy.render(inicial, 128, 110, 0, 0)
                    w, h = glifo.get_size()
                    rv.blit(glifo, (795-w//2+dx, 452-h//2+dy))
            sulco([(863,502),(870,503),(875,502)], 9)

label mar_joice:
    $ renpy.dynamic("mar_luz", "mar_nome", "mar_inicial", "mar_opcao", "mar_texto")
    $ mar_luz = time_period()
    $ mar_nome = __(NOME_JOICE).upper()
    $ mar_inicial = player_name.strip()[:1].upper()
    show expression mar_escrito(mar_luz, "", vestido=True, bolso=False, parado=True) as mar_desenho onlayer cg
    "{i}[NOME_JOICE] desenha um vestido na areia com a ponta do dedo.{/i}"
    joice "Pera, falta um bolso."
    show expression mar_escrito(mar_luz, "", vestido=True, parado=True) as mar_desenho onlayer cg
    joice "Agora sim. Cabe até o meu celular."
    menu (tipo="conversa"):
        "Escrever [mar_nome] no bolso":
            $ mar_opcao, mar_texto = "joice", mar_nome
        "Escrever a minha inicial":
            $ mar_opcao, mar_texto = "inicial", mar_inicial
        "Escrever o nome dela e a minha inicial":
            $ mar_opcao, mar_texto = "ambos", mar_nome + " " + mar_inicial
        "Só olhar o desenho":
            $ mar_opcao, mar_texto = "olhar", ""
    hide mar_desenho onlayer cg
    window hide None
    call screen mar_passagem(mar_luz, mar_texto, _("A onda apaga o vestido e deixa a areia lisa."), vestido=True)
    window auto
    $ momento_marcar("vestido_areia")
    if mar_opcao == "joice":
        joice "Ainda bem que você pôs meu nome. Se acharem lá em Niterói, me devolvem."
    elif mar_opcao == "inicial":
        joice "Ah, era seu? Eu já tava querendo pra mim."
    elif mar_opcao == "ambos":
        joice "Duas assinaturas e ninguém lembrou do zíper."
    else:
        joice "Viu onde eu pus o bolso? Porque eu já esqueci."
    return
