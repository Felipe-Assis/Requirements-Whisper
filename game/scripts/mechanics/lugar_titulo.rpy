# lugar_titulo.rpy
# -------------------------------
# LETREIRO DO LUGAR: na primeira visita da partida, o nome surge no alto do cenário e some
# -------------------------------
# Quem mostra a chegada chama, numa linha só, depois de pôr o fundo e antes das pessoas:
#   $ lugar_titulo_chegar("mercado")
# A linha espera o letreiro terminar (ou quem joga avançar) e não faz nada nas visitas seguintes.

# Segundos na tela, com a entrada e a saída. Zero só anota a visita.
define LUGAR_TITULO_TEMPO = 3.6
define LUGAR_TITULO_FONTE = "fonts/lugares/YoungSerif-Regular.ttf"

# Nome curto e a linha de apoio: o bairro ou de quem é. O que falta aqui usa o nome e o bairro do mapa.
define LUGAR_TITULOS = {
    "republica": (_("República das Amendoeiras"), _("Sua casa, em Laranjeiras")),
    "predio_projeto": (_("Polo de Tecnologia"), _("Cidade Universitária")),
    "praca_campus": (_("Praça das Palmeiras"), _("Cidade Universitária")),
    "instituto": (_("Instituto de Saúde Respiratória"), _("Universidade da Guanabara")),
    "bandejao": (_("Bandejão"), _("Cidade Universitária")),
    "casarao": (_("Casarão amarelo"), _("GranaGo, em Botafogo")),
    "cafe_esquina": (_("Café da esquina"), _("Botafogo")),
    "orla": (_("Orla de Botafogo"), _("Calçadão e praia")),
    "aterro": (_("Parque do Aterro"), _("Beira da baía")),
    "torre_vertice": (_("Torre Vértice"), _("Grupo Vértice, no Centro")),
    "aceleradora": (_("Aceleradora Maré"), _("Cais da Maré")),
    "mercado": (_("Mercado das Oficinas"), _("Botafogo")),
    "cineclube": (_("Cineclube do Centro"), _("Cinema de rua")),
    "galeria": (_("Galeria Estação"), _("Centro")),
    "academia": (_("Academia Passo Livre"), _("Laranjeiras")),
    "pontes": (_("Centro Pontes"), _("Centro comunitário, em Laranjeiras")),
    "casa_joice": (_("Casa da Joice"), _("Laranjeiras")),
    "ladeira": (_("Rua da Ladeira"), _("Laranjeiras")),
}

init python:
    class LugarTitulos(NoRollback):
        """Vai no save, mas não volta com a fala: quem retorna não vê o mesmo letreiro de novo."""
        # Tupla porque uma lista daqui de dentro ainda seria desfeita ao voltar.
        vistos = ()
        # O lugar cujo letreiro acabou de sair, para o cartão não repetir o nome.
        agora = None

    def lugar_titulo_textos(lugar):
        if lugar == "predio_projeto" and current_route() == "saude":
            # Só na Saúde a equipe trabalha ali; nas outras rotas é o prédio das salas de estudo.
            return __("Polo de Tecnologia"), __("Prédio da equipe")
        if lugar in LUGAR_TITULOS:
            nome, apoio = LUGAR_TITULOS[lugar]
        else:
            nome, apoio = MAPA_LUGARES[lugar]["nome"], MAPA_BAIRROS[MAPA_LUGARES[lugar]["bairro"]]["nome"]
        return __(nome), __(apoio)

    def lugar_titulo_chegar(lugar, segura=None):
        # segura(): a câmera da chegada ainda não pode ser cortada. Avançar tira o letreiro e ela termina.
        lugar_titulos.agora = None
        if (lugar not in MAPA_LUGARES and lugar not in LUGAR_TITULOS) or lugar in lugar_titulos.vistos:
            return
        lugar_titulos.vistos += (lugar,)
        if LUGAR_TITULO_TEMPO <= 0 or renpy.is_skipping():
            return
        lugar_titulos.agora = lugar
        janela, store._window = store._window, False
        renpy.show_screen("lugar_titulo", lugar, LUGAR_TITULO_TEMPO)
        try:
            # Com tempo marcado, a pausa não vira ponto de retorno.
            renpy.pause(LUGAR_TITULO_TEMPO)
        finally:
            renpy.hide_screen("lugar_titulo")
            store._window = janela
        while segura and segura():
            renpy.pause(0.1)

default lugar_titulos = LugarTitulos()

style lugar_titulo_nome is default:
    font LUGAR_TITULO_FONTE
    size 96
    color "#f7f1e3"
    outlines [(3, "#17242c", 0, 0), (3, "#17242c", 0, 3)]
    layout "nobreak"
    xalign 0.5

style lugar_titulo_apoio is lugar_titulo_nome:
    size 42

# O nome assenta, a onda da calçada corre do meio para as pontas e a linha de apoio chega por último.
transform lugar_titulo_nome_entra:
    subpixel True xanchor 0.5 yanchor 0.5
    zoom 1.05 alpha 0.0
    parallel:
        easeout 0.7 alpha 1.0
    parallel:
        easeout 1.4 zoom 1.0

transform lugar_titulo_onda_entra:
    crop (258, 0, 4, 44) alpha 0.0
    0.3
    alpha 1.0
    ease 0.9 crop (0, 0, 520, 44)

transform lugar_titulo_apoio_entra:
    alpha 0.0
    0.7
    easeout 0.6 alpha 1.0

transform lugar_titulo_some(fica):
    alpha 1.0
    fica
    easein 0.5 alpha 0.0

transform lugar_titulo_parado:
    alpha 1.0

screen lugar_titulo_linhas(nome, apoio, maior, anima):
    $ alto = 118 if maior else 108
    fixed:
        ysize alto
        text nome style "lugar_titulo_nome" size (104 if maior else 96):
            at (lugar_titulo_nome_entra if anima else lugar_titulo_parado)
            align (0.5, 0.5)
    add "gui/lugares/onda.svg":
        at (lugar_titulo_onda_entra if anima else lugar_titulo_parado)
        xalign 0.5
    text apoio style "lugar_titulo_apoio" size (52 if maior else 42):
        at (lugar_titulo_apoio_entra if anima else lugar_titulo_parado)

screen lugar_titulo(lugar, tempo):
    # Entre a faixa do relógio (até 90) e o meio da arte; abaixo dos avisos (150).
    zorder 75
    $ nome, apoio = lugar_titulo_textos(lugar)
    $ maior = texto_maior_ativo() or renpy.variant("small")
    $ anima = im_animacoes_ligadas()
    fixed:
        at (lugar_titulo_some(tempo - 0.6) if anima else lugar_titulo_parado)
        ypos 40 ysize 360
        alt (nome + ". " + apoio + ".")
        # A sombra desfocada das próprias letras faz o papel da caixa em fundo claro.
        fixed:
            at transform:
                blur 18 alpha 0.85 matrixcolor TintMatrix("#0b151b")
            vbox:
                ypos 60 xfill True
                use lugar_titulo_linhas(nome, apoio, maior, anima)
        vbox:
            ypos 60 xfill True
            use lugar_titulo_linhas(nome, apoio, maior, anima)

# O cartão com as orientações do lugar: faixa baixa, sobre a calçada, com o nome na mesma letra.
style lugar_cartao is frame:
    background Solid("#101820e6")
    padding (28, 18)
    xpos 40
    yanchor 1.0
    ypos 1020
    xmaximum 1840

style lugar_cartao_nome is lugar_titulo_nome:
    size 34
    outlines []
    xalign 0.0

style lugar_cartao_texto is nb_texto:
    size 26

screen lugar_cartao(lugar, orientacao, botao):
    $ nome, apoio = lugar_titulo_textos(lugar)
    $ maior = texto_maior_ativo() or renpy.variant("small")
    frame:
        style "lugar_cartao"
        hbox:
            spacing 48
            vbox:
                xmaximum 1360 spacing 6
                # Logo depois do letreiro, o cartão não repete o nome.
                if lugar_titulos.agora != lugar:
                    text nome style "lugar_cartao_nome" size (42 if maior else 34) id "lugar_cartao_nome"
                if orientacao:
                    text orientacao style "lugar_cartao_texto" size (32 if maior else 26)
            textbutton botao style "nb_botao" yalign 0.5 action Return()
