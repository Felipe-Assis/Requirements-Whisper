"""Fotografa os sete encontros de "Uma página para os desenhos", uma foto por fala, menu ou tela.

  python tools/evolucao25d/capturar_pagina.py <pasta> [--texto-maior] [--sem-transicoes] [--anima | --montar] [cena ...]

Usa o motor de capturar_g1.py. Abre a janela do jogo.
"""

import capturar_g1 as base
from capturar_g1 import favor

F = "pagina_joice"
LUGAR = {"preparar": (3, "campus_sala"), "catalogo": (4, "favor_cafe_esquina"), "cor": (5, "favor_joice_mesa"), "bilhetes": (5, "campus_sala"),
         "painel": (6, "campus_sala"), "robo": (7, "favor_joice_mesa"), "continuidade": (8, "favor_pontes_entrada")}
ORDEM = list(LUGAR)
base.CENAS = []
for etapa, (semana, poi) in LUGAR.items():
    # O que veio antes, para a página e o ateliê aparecerem como estariam.
    antes = "".join("favor_retornar('%s', '%s'); " % (F, e) for e in ORDEM[:ORDEM.index(etapa)])
    antes += "atelie_versoes, atelie_pecas = {}, []; joice_convite_casa = True; "
    if etapa == "cor":
        antes += "atelie_pecas = [atelie_peca_nova(atelie_versao('moda_colete'), 'postal', '#b5486a', 'clara', '')]"
    for hora in (15, 19):
        base.CENAS.append(dict(favor(F, etapa, semana, poi, hora, antes=antes), id="%s-%d" % (etapa, hora)))

if __name__ == "__main__":
    base.main()
