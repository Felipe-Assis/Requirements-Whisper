"""Fotografa as cenas do campus e de Joice, uma foto por fala, menu ou tela.

  python tools/evolucao25d/capturar_g1.py <pasta> [--texto-maior] [--sem-transicoes] [--anima | --montar] [cena ...]

Grava PNG 1920x1080 em <pasta>; com --anima, também quadros a cada 0,1 s.
--montar junta esses quadros num webp por cena, sem abrir o jogo.
Sem nomes, fotografa todas. Abre a janela do jogo.
"""

import json
import os
import subprocess
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from capturar import RAIZ, SDK  # noqa: E402


def favor(fid, etapa, semana, poi, hora=15, antes="", **mais):
    chamar = fid if fid.startswith("favor_") else "favor_historia_" + fid
    preparo = "favor_iniciar('%s'); " % fid if not fid.startswith("favor_") else ""
    return dict(id="%s-%s" % (fid.replace("favor_", ""), etapa), chamar=chamar, args=[etapa], semana=semana,
                poi=poi, hora=hora, antes=preparo + antes, **mais)


def feito(fid, **escolhas):
    return "; ".join("favor_escolher('%s', '%s', %r)" % (fid, k, v) for k, v in escolhas.items())


SALA, ATELIE = "campus_sala", "favor_mercado_atelie"
CENAS = [
    favor("mostra", "preparar", 3, SALA),
    favor("mostra", "evento", 4, "cidade_oficina", escolhas=["dupla"], antes=feito("mostra", ordem="problema", papel="apresentar")),
    favor("mostra", "retorno", 5, SALA, antes=feito("mostra", formato="mesa", credito="grupo_optativa_montagem")),
    favor("mostra", "continuidade", 6, "cidade_oficina", antes=feito("mostra", ordem="problema")),
    favor("prova", "preparar", 3, SALA),
    favor("prova", "evento", 4, SALA, 11, antes=feito("prova", estudo="simulado")),
    favor("prova", "retorno", 5, SALA, antes=feito("prova", resposta_1="registro", resposta_2="regra", nota_original=2)),
    favor("prova", "continuidade", 6, SALA, antes=feito("prova", resposta_1="registro", resposta_2="regra")),
    favor("concurso_joice", "preparar", 3, ATELIE),
    favor("concurso_joice", "confirmar", 6, SALA),
    favor("concurso_joice", "evento", 7, "favor_mercado_salao", antes=feito("concurso_joice", modalidade="aberta", observacao="repetir")),
    favor("concurso_joice", "relato", 8, SALA, antes=feito("concurso_joice", modalidade="acabada")),
    favor("concurso_joice", "retorno", 8, SALA, antes=feito("concurso_joice", modalidade="acabada")),
    favor("concurso_joice", "continuidade", 8, ATELIE, antes=feito("concurso_joice", observacao="repetir")),
    favor("campus_avesso", "preparar", 4, SALA),
    favor("campus_avesso", "evento", 6, SALA, antes=feito("campus_avesso", direcao="lugar")),
    favor("campus_avesso", "selecionar", 6, SALA, antes=feito("campus_avesso", quadros=("banco", "corrimao", "sala"))),
    favor("campus_avesso", "retorno", 7, SALA, antes=feito("campus_avesso", destino="mural", ordem=("banco", "corrimao", "sala"))),
    favor("campus_avesso", "continuidade", 8, SALA, antes=feito("campus_avesso", destino="privado")),
    favor("foto_joice", "preparar", 6, "favor_orla", escolhas=["Mostrar a prévia"]),
    favor("foto_joice", "retorno", 7, SALA, antes=feito("foto_joice", versao="tranquila", copia=True)),
    favor("foto_joice", "continuidade", 8, SALA, antes=feito("foto_joice", versao="tranquila", presente="bilhete")),
    favor("favor_jardim_joice", "conhecer", 3, "joice_casa"),
    dict(favor("foto_joice", "preparar", 6, "favor_cafe_esquina", antes=feito("foto_joice", local="cafe")), id="foto_joice-cafe"),
    dict(favor("prova", "preparar", 3, SALA, 19), id="noite-prova-preparar"),
    dict(id="noite-aula", chamar="universidade_aula_aberta", semana=4, poi=SALA, hora=19),
]
for semana, poi, hora in ((1, "joice_campus", 15), (2, "joice_cafe", 15), (3, "joice_casa", 15), (4, "joice_campus", 19),
                          (5, "joice_casa", 15), (6, "joice_casa", 19), (7, "joice_passeio", 15), (8, "joice_casa", 19)):
    CENAS.append(dict(id="joice-%d" % semana, chamar="joice_encontro", semana=semana, poi=poi, hora=hora, conhecida=semana > 1,
                      antes="joice_entrada_semana = 1", escolhas=["Ficar um pouco sem", "Propor um intervalo", "Pedir que ela conte"]))


def montar(pasta, cenas):
    """Junta os quadros de cada cena num webp. Não abre o jogo."""
    for c in cenas:
        nomes = sorted(pasta.glob(c["id"] + "__*.png"))
        if not nomes:
            print("sem quadros:", c["id"])
            continue
        # O intervalo real entre fotos varia com a máquina: usa a hora de cada arquivo.
        horas = [n.stat().st_mtime for n in nomes]
        duracoes = [max(40, min(400, round((b - a) * 1000))) for a, b in zip(horas, horas[1:])] + [400]
        quadros = [Image.open(n).convert("RGB") for n in nomes]
        quadros[0].save(pasta / (c["id"] + ".webp"), save_all=True, append_images=quadros[1:],
                        duration=duracoes, loop=0, quality=72)


def main():
    if len(sys.argv) < 2 or sys.argv[1].startswith("-"):
        sys.exit(__doc__)
    nomes = [a for a in sys.argv[2:] if not a.startswith("--")]
    pasta = Path(sys.argv[1]).resolve()
    pasta.mkdir(parents=True, exist_ok=True)
    cenas = [c for c in CENAS if not nomes or any(c["id"].startswith(n) for n in nomes)]
    if "--montar" in sys.argv:
        return montar(pasta, cenas)
    roteiro = pasta / "roteiro.json"
    roteiro.write_text(json.dumps(cenas, ensure_ascii=False), encoding="utf-8")
    ambiente = dict(os.environ, RW_G1_DIR=pasta.as_posix(), RW_G1_ROTEIRO=roteiro.as_posix(), RENPY_HIGHDPI="1")
    if "--texto-maior" in sys.argv:
        ambiente["RW_G1_TEXTO_MAIOR"] = "1"
    if "--sem-transicoes" in sys.argv:
        ambiente["RW_G1_TRANSICOES"] = "0"
    if "--anima" in sys.argv:
        ambiente["RW_G1_ANIMA"] = "1"
    subprocess.run([f"{SDK}/lib/py3-windows-x86_64/python.exe", f"{SDK}/renpy.py", str(RAIZ),
                    "--savedir", str(pasta / "saves")], env=ambiente, check=True, timeout=1500)
    if "--anima" in sys.argv:
        print("quadros prontos; monte com --montar")


if __name__ == "__main__":
    main()
