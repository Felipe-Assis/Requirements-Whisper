# A página r18 usa este mesmo ambiente de ondas. A direção musical da
# cena seguinte volta a valer assim que o plano termina.
default persistent.mar_janeiro_visto = False

init python:
    def mar_janeiro():
        palavra = __("JANEIRO")
        if _preferences.language == "english" and palavra == "JANEIRO":
            return "JANUARY"
        return palavra

    def mar_escrito(luz, texto, vestido=False, bolso=True, parado=False):
        desenho = SulcoAreia(texto, bolso, vestido)
        return MarRaso(luz, desenho, parado)

screen mar_passagem(luz, texto, descricao, vestido=False):
    modal True
    zorder 500
    default quadro = mar_escrito(luz, texto, vestido)
    add quadro alt descricao
    key "dismiss" action Return()
    if vestido or persistent.mar_janeiro_visto:
        key "skip" action Return()
    timer (9.5 if vestido else 7.5) action Return()

image bg praia_areia_janeiro = "images/mar/areia.webp"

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
    scene bg praia_areia_janeiro
    window hide None
    call screen mar_passagem("manha", mar_janeiro(), _("Uma onda apaga a palavra janeiro da areia. Começa fevereiro."))
    $ persistent.mar_janeiro_visto = True
    $ renpy.music.stop(channel="rw_ambience", fadeout=.25)
    window auto
    return

init python:
    def mar_letra(nome):
        import unicodedata
        return unicodedata.normalize("NFC", nome.strip())[:1].upper() or "♡"

    def mar_passeio(programa, semana, dia):
        if programa not in ("orla", "orla_noite") or semana < 5 or not momento_falta("vestido_areia"):
            return False
        return not rw_tempo(current_route(), semana, dia, game_hour, "orla")["chove"]

    class SulcoAreia(renpy.Displayable):
        def __init__(self, texto, bolso, vestido):
            super().__init__()
            self.mes = None if vestido else texto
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
                # Um pingo ou trema também precisa atingir a largura do sulco.
                rampa = min(8, (len(traco)+1)//2)
                for dx, dy, extra, cor in ((-2, 4, 2, "#fff2c5bc"), (0, 0, 1, "#753e20a1"), (1, -1, -1, "#361609b5")):
                    for i, (x, y) in enumerate(traco):
                        ponta = min(i+1, len(traco)-i, rampa) / rampa
                        r = (raio + extra) * ponta * (.95 + .14*sin(i*.09) + .09*sin(x*.38+y*.3))
                        if r >= 1:
                            c.circle(cor, (x+dx, y+dy), int(r))

            if self.mes:
                self.janeiro(sulco)
                return rv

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
                self.rubrica(sulco)
            return rv

        letras = {
            "0": [[(49,3),(17,20),(13,75),(49,98),(83,81),(87,25),(52,2)],[(28,77),(70,25)]],
            "1": [[(18,29),(54,2),(51,98)],[(20,98),(84,97)]],
            "2": [[(8,23),(35,2),(78,7),(88,34),(54,62),(8,96),(94,94)]],
            "3": [[(12,14),(53,2),(85,16),(76,40),(39,48),(80,54),(90,79),(56,99),(8,85)]],
            "4": [[(48,2),(5,65),(99,62)],[(71,19),(69,99)]],
            "5": [[(92,3),(17,4),(11,47),(56,39),(91,59),(80,89),(42,99),(5,87)]],
            "6": [[(78,3),(39,13),(10,52),(16,85),(54,99),(91,77),(80,50),(47,45),(11,62)]],
            "7": [[(4,5),(95,3),(56,51),(22,53),(55,52),(82,49),(52,53),(31,99)]],
            "8": [[(51,48),(13,24),(45,1),(85,20),(52,47),(9,74),(47,98),(92,77),(48,47)]],
            "9": [[(90,36),(70,6),(31,4),(9,30),(26,55),(64,55),(89,33),(77,76),(36,99)]],
            "A": [[(0,98),(29,39),(51,1),(71,36),(98,98)], [(15,64),(91,61)]],
            "B": [[(8,96),(10,5),(62,2),(85,20),(69,42),(16,49),(74,48),(95,73),(74,96),(5,98)]],
            "C": [[(95,16),(65,2),(21,13),(5,53),(24,91),(64,99),(96,80)]],
            "D": [[(7,98),(10,2),(56,6),(90,28),(94,67),(61,94),(5,98)]],
            "E": [[(91,2),(10,6),(7,49),(9,98),(95,94)], [(8,51),(75,49)]],
            "F": [[(8,98),(10,3),(94,1)],[(10,49),(73,46)]],
            "G": [[(92,16),(56,4),(15,22),(5,58),(27,92),(69,97),(93,79),(92,54),(57,55)]],
            "H": [[(9,1),(6,98)],[(93,1),(90,99)],[(7,53),(94,49)]],
            "I": [[(23,5),(83,3)], [(54,4),(51,98)], [(19,99),(85,97)]],
            "J": [[(8,4),(56,2),(97,0)], [(66,5),(69,67),(59,94),(32,101),(5,83)]],
            "K": [[(9,2),(7,99)],[(93,3),(12,54),(94,98)]],
            "L": [[(11,0),(8,97),(93,95)]],
            "M": [[(2,99),(7,2),(49,59),(90,1),(98,99)]],
            "N": [[(4,100),(6,4),(28,21),(87,95),(95,76),(98,1)]],
            "O": [[(57,4),(20,11),(3,51),(20,91),(63,99),(94,73),(96,30),(78,9),(49,3)]],
            "P": [[(8,98),(11,3),(63,1),(91,22),(76,50),(10,55)]],
            "Q": [[(54,4),(17,14),(4,53),(23,91),(68,95),(95,62),(85,19),(49,3)],[(59,69),(100,105)]],
            "R": [[(6,101),(8,5),(63,1),(94,21),(79,42),(17,53),(49,61),(98,99)]],
            "S": [[(90,12),(58,2),(20,10),(10,32),(46,49),(89,65),(84,89),(42,98),(6,86)]],
            "T": [[(2,5),(96,3)],[(51,4),(48,98)]],
            "U": [[(6,0),(3,63),(21,93),(57,99),(90,80),(97,8)]],
            "V": [[(3,3),(48,98),(98,2)]],
            "W": [[(0,3),(23,98),(50,35),(74,95),(100,0)]],
            "X": [[(8,3),(95,98)],[(92,1),(4,99)]],
            "Y": [[(3,2),(47,49),(97,1)], [(47,49),(46,98)]],
            "Z": [[(3,4),(95,1),(5,96),(94,94)]],
        }

        acentos = {
            "\u0301": [[(44,-18),(78,-43)]],
            "\u0300": [[(55,-18),(24,-42)]],
            "\u0302": [[(16,-18),(49,-42),(84,-19)]],
            "\u0303": [[(9,-22),(34,-36),(66,-23),(91,-34)]],
            "\u0308": [[(24,-27),(29,-27)],[(71,-28),(76,-28)]],
            "\u0327": [[(49,98),(60,117),(33,129)]],
            "\u030a": [[(48,-48),(32,-34),(48,-20),(66,-34),(44,-48)]],
            "\u030c": [[(17,-40),(49,-18),(84,-41)]],
            "\u0304": [[(18,-24),(83,-26)]],
            "\u0307": [[(46,-28),(53,-28)]],
            "\u0306": [[(14,-39),(47,-21),(83,-39)]],
            "\u030b": [[(20,-18),(47,-43)],[(59,-19),(86,-44)]],
            "\u0328": [[(91,96),(70,120),(98,128)]],
            "\u0335": [[(0,64),(65,34)]],
            "\u0338": [[(5,97),(96,0)]],
        }

        def janeiro(self, sulco):
            # O tamanho varia de uma letra para outra, inclusive nos dois As de JANUARY.
            for i, letra in enumerate(self.mes.upper()):
                x = 405 + i*164
                y = (451,440,452,447,449,438,447)[i]
                altura = (1.54,1.62,1.48,1.54,1.49,1.63,1.52)[i]
                for linha in self.letras[letra]:
                    sulco([(x+1.29*a, y+altura*b) for a,b in linha], 13)

        def rubrica(self, sulco):
            import unicodedata
            inicial = {"Ł": "L\u0335", "Ø": "O\u0338", "Đ": "D\u0335"}.get(self.inicial, self.inicial)
            letra = unicodedata.normalize("NFD", inicial)
            if letra[0] in self.letras and (len(letra) == 1 or letra[1:] in self.acentos):
                linhas = self.letras[letra[0]] + self.acentos.get(letra[1:], [])
            else:
                linhas = [[(50,92),(4,40),(15,9),(49,24),(78,6),(97,36),(50,92)]]
            for linha in linhas:
                sulco([(792+.56*x, 440+.64*y) for x,y in linha], 5)
            sulco([(863,502),(870,503),(875,502)], 9)

label mar_joice:
    $ renpy.dynamic("mar_luz", "mar_nome", "mar_inicial", "mar_opcao", "mar_texto")
    $ mar_luz = time_period()
    $ mar_nome = __(NOME_JOICE).upper()
    $ mar_inicial = mar_letra(player_name)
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
    if not renpy.is_skipping():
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
