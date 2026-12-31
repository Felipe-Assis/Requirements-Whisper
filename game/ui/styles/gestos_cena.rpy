# gestos_cena.rpy
# -------------------------------
# MOMENTOS DE HISTÓRIA (M03): um gesto por vez, pedido pela cena
# -------------------------------
#   $ rw_gesto("sol")         # efeitos de RW_VIVOS com "gestos", e as fotos do varal
# Silêncio com tudo parado é rw_pausa_comeca() (logic/pausa_dramatica.rpy).

init python:
    # Fora do save: ao carregar ou voltar uma fala, o gesto não se repete.
    RW_GESTOS = {}

    def rw_gesto(nome):
        RW_GESTOS[nome] = renpy.display.core.get_time()
        renpy.restart_interaction()

    def rw_gesto_desde(nome, nasceu=0.0):
        """Segundos desde o gesto, ou -1 se ele não aconteceu desde que esta imagem entrou."""
        quando = RW_GESTOS.get(nome)
        return -1.0 if quando is None or quando < (nasceu or 0.0) - 0.5 else renpy.display.core.get_time() - quando

    def rw_gesto_foto(i, quantas):
        """Quanto a ponta solta da foto levanta, em px, e se o varal ainda balança."""
        t = rw_gesto_desde("varal")
        if t < 0 or not im_animacoes_ligadas():
            return 0.0, False
        passos = ((0.5, 0.0), (1.0, -5.0), (2.0, 2.0), (2.6, 0.0))
        u, antes, altura = t - 0.12 * i, (0.0, 0.0), 0.0
        for quando, alvo in passos:
            if u < quando:
                altura = antes[1] + (alvo - antes[1]) * rw_liso((u - antes[0]) / (quando - antes[0]))
                break
            antes = (quando, alvo)
        return altura, t < 2.6 + 0.12 * quantas

# M03.5: o celular da mãe de Vinícius, visto de perto por cima da ilustração do palco.
label rw_detalhe_celular:
    window hide
    $ renpy.show("cg_detalhe_celular", layer="cg")
    with corte_de_plano
    pause 2.6
    $ renpy.hide("cg_detalhe_celular", layer="cg")
    with corte_de_plano
    window auto
    return

# M03.8: a tirinha desce e sai; fica a cortiça.
transform rw_tirinha_sai:
    yoffset 0
    ease 0.4 yoffset 18
    pause 0.35
    alpha 0.0
