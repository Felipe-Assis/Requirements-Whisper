# passagens.rpy
# -------------------------------
# PASSAGENS DE CENA: UMA PEÇA PARA CADA SENTIDO
# -------------------------------
# A regra inteira está em docs/arte/regra-de-cena.md; tools/test_passagens.py acusa quem foge dela.
#
#   a pessoa troca de expressão ou de pose      with None (ou nada)
#   alguém ou um objeto entra ou sai            with dissolve
#   a câmera troca de ângulo no mesmo lugar     with corte_de_plano
#   muda de lugar                               with fade
#   passa o tempo no mesmo lugar                with passa_o_tempo (com scene) ou call tempo_passa
#
# Quem desliga "Transições" não vê nenhuma: o motor cuida disso, a cena não testa a
# preferência. "Movimento na tela" é outra coisa: câmera, gente andando e efeitos.

define PASSAGEM_COR = "#12191d"

# Pisca escuro. Um dissolve entre dois planos misturaria duas poses da mesma pessoa.
define corte_de_plano = Fade(0.16, 0.02, 0.34, color=PASSAGEM_COR)
# Toma o lugar do fade do motor, que passa pelo preto puro.
define fade = Fade(0.5, 0.0, 0.5, color=PASSAGEM_COR)
define passa_o_tempo = Fade(0.8, 0.2, 0.9, color=PASSAGEM_COR)

# Quem chega de pé vem andando da porta ou do fundo, no mesmo passo nas três rotas. Quem já estava
# lá, senta à mesa ou fica atrás de um balcão entra por dissolve: o corpo cortado não anda.
transform pessoa_anda(x0, y0, z0, x, y, z, t=1.5):
    subpixel True
    xanchor 0.5 yanchor 1.0
    xpos x0 ypos y0 zoom z0
    ease t xpos x ypos y zoom z

init python:
    def pessoa_chega(de, para, t=1.5):
        """De um ponto a outro do plano, cada um (x, y do pé, escala). Sem movimento, já está lá."""
        if not im_animacoes_ligadas():
            return planos_pessoa(*para)
        return pessoa_anda(*(tuple(de) + tuple(para)), t=t)

    def pessoa_da_porta(lugar):
        """Vem da porta do plano até o lugar. Sem porta à vista (enquadramento de busto), só o lugar."""
        dados = cenario_plano()
        porta = dados.get("porta") or dados.get("lugares", {}).get("porta")
        if not porta:
            return lugar
        horizonte, por_zoom = dados["piso"]
        fim = lugar.context.context
        return pessoa_chega((porta[0], int(horizonte + por_zoom * porta[1]), porta[1]), (fim["x"], fim["y"], fim["z"]))

screen passagem_escura():
    zorder 900
    add PASSAGEM_COR

# Passa o tempo sem trocar de fundo. O relógio e a luz da janela mudam com a tela escura:
# num with comum, a cena que está saindo já apareceria com a luz nova.
label tempo_passa(minutos=0, ate=None, sai=()):
    window hide None
    show screen passagem_escura
    with Dissolve(0.8)
    python:
        if ate:
            set_time(*ate)
        else:
            advance_minutes(minutos)
        for _tempo_quem in sai:
            renpy.hide(_tempo_quem)
    hide screen passagem_escura
    with Dissolve(0.9)
    window auto
    return

# Nomes antigos, enquanto as cenas que ainda os usam não entram na junta.
define corte_com_gente = corte_de_plano
define corte_g1 = corte_de_plano
define g2_entra = dissolve
init python:
    def cidade_corte():
        return fade

    def g1_escurece(cid=None):
        pass
