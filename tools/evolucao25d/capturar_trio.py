"""Fotografa os favores de Guto, Danilo e Bento, de tarde e à noite.

  python tools/evolucao25d/capturar_trio.py <pasta> [as mesmas opções de capturar_g1.py] [cena ...]

Cada etapa aparece numa opção diferente por horário, para as três respostas serem vistas. Abre a janela do jogo.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import capturar_g1  # noqa: E402
from capturar_g1 import favor, feito  # noqa: E402

COZINHA, ATELIE, ABRIGO, SALA, RUA = ("favor_republica_cozinha", "favor_mercado_atelie", "favor_aterro",
                                      "favor_pontes_sala", "favor_pontes_entrada")
CENAS = []
for fid, etapas in {
    "conta_sopa": (("preparar", 4, COZINHA, ["Escrever o valor certo"], ["Apagar tudo"]),
                   ("retorno", 5, COZINHA, ["Pedir no grupo"], ["Deixar só o Guto"]),
                   ("continuidade", 6, COZINHA, ["A fórmula explicada"], ["Em caso de dúvida"])),
    "camisas": (("preparar", 4, ATELIE, ["Usar o número"], ["Escrever nome e sobrenome"]),
                ("retorno", 5, ABRIGO, ["Apagar o Téo", "Chamar ‘João!’", "Entregar a camisa"], ["Apagar a linha", "Esperar o João"]),
                ("continuidade", 6, ATELIE, ["Não. É outra", "Ninguém. Eu contava"], ["E o seu irmão", "Eu é que ficava"])),
    "plaquinha": (("preparar", 4, SALA, ["Tudo o que está"], ["Só um código QR", "Ficar um pouco"]),
                  ("retorno", 5, RUA, ["Gravar outra"], ["Combinar que"]),
                  ("continuidade", 6, SALA, ["Escolha hoje"], ["Peça a alguém"])),
}.items():
    for etapa, semana, poi, dia, noite in etapas:
        CENAS.append(favor(fid, etapa, semana, poi, 15, escolhas=dia))
        CENAS.append(dict(favor(fid, etapa, semana, poi, 19, escolhas=noite), id="%s-%s-noite" % (fid, etapa)))

if __name__ == "__main__":
    capturar_g1.CENAS = CENAS
    capturar_g1.main()
