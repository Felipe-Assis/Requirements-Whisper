"""Acha transições em que a mesma personagem aparece dobrada (dois rostos, quatro mãos) no meio do dissolve.

  python tools/cenarios/fusoes.py [arquivo.rpy ...]   # sem arquivo, lê toda a história

O dissolve mistura o quadro de antes com o de depois. A personagem que está nos dois só não dobra se a pose, a
posição, o plano e a câmera forem os mesmos. Cada ramo de menu ou de if parte da cena de antes dele.
Não segue `call` nem `jump`, e não sabe quem está pintado numa ilustração (`cg_mostrar`): nesse caso a figura precisa sair antes.
"""

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
PESSOA = re.compile(r"(developer_|doutora_|co_|st_|copa_|npc_|saude_npc_|joice\b|celina\b|favor_|colega_optativa\b)")
MOSTRA = re.compile(r"show (\w+)((?: (?!at\b|with\b|as\b|behind\b|zorder\b)\w+)*)(?: at (.+?))?(?: with (.+?))?:?$")
EXPRESSAO = re.compile(r"show expression (.+?) as (\w+)(?: at (.+?))?(?: with (.+?))?:?$")
CAMERA = re.compile(r"\$ cam(?:25)?_(foco|sai|corta|reset)\(")
# corte_de_plano, fade e passa_o_tempo passam por um escuro (passagens.rpy); surge_g1 troca a pose de uma vez.
SEM_FUSAO = re.compile(r"None\b|(fade|corte_de_plano|passa_o_tempo|surge_g1|corte_g1|corte_com_gente)\b|Fade\(")
# Ajudantes de cenarios_g1.rpy e planos_g2.rpy que tiram todo mundo de cena antes de trocar o plano.
TIRA_GENTE = re.compile(r"\$ (g1_tira_gente|campus_corte|atelie_corte|campus_avesso_lugar|g2_corte|g2_cg)\(")
LIMPA = re.compile(r"\$ (corp_plano|im_mostrar_local)\(")  # trocam o fundo e tiram todos


def fusoes(texto):
    """(linha, motivo, personagem) de cada transição que dobra alguém."""
    antes, agora, motivos, achadas = {}, {}, set(), []
    ramos = {}  # recuo do ramo: quem estava em cena antes do primeiro irmão

    def assenta():
        antes.clear()
        antes.update(agora)
        motivos.clear()

    for n, linha in enumerate(texto.splitlines(), 1):
        s = linha.split(" #")[0].strip()
        recuo = len(linha) - len(linha.lstrip())
        if re.match(r"if\b.*:$", s):
            ramos[recuo] = dict(agora)
        elif re.match(r"menu\b.*:$", s):
            ramos[recuo + 4] = dict(agora)
        elif recuo in ramos and re.match(r'(elif|else)\b.*:$|".*:$', s):
            agora.clear()
            agora.update(ramos[recuo])
            assenta()
        if s.startswith(("label ", "elif etapa ")):
            # Cada etapa de um favor é uma cena à parte.
            agora.clear()
            assenta()
        elif TIRA_GENTE.match(s):
            agora.clear()
            assenta()
        elif s.startswith("scene") or LIMPA.match(s):
            agora.clear()
            motivos.add("plano")
        elif CAMERA.match(s):
            motivos.add("câmera")
        elif s.startswith("hide "):
            agora.pop(s.split()[1], None)
        elif (m := MOSTRA.match(s)) and PESSOA.match(m[1]):
            pose, lugar = agora.get(m[1]) or antes.get(m[1]) or ("", None)
            agora[m[1]] = (m[2].strip() or pose, m[3] or lugar)
        elif (m := EXPRESSAO.match(s)) and PESSOA.match(m[2]):
            agora[m[2]] = (m[1], m[3] or (agora.get(m[2]) or antes.get(m[2]) or ("", None))[1])
        transicao = re.search(r"^with (.+)|^(?:show|hide|scene) .* with (.+)", s)
        if transicao:
            if not SEM_FUSAO.match(transicao[1] or transicao[2]):
                for quem in sorted(antes.keys() & agora.keys()):
                    porque = set(motivos)
                    if antes[quem][0] != agora[quem][0]:
                        porque.add("pose")
                    if antes[quem][1] != agora[quem][1]:
                        porque.add("posição")
                    if porque:
                        achadas.append((n, " e ".join(sorted(porque)), quem))
            assenta()
        elif re.match(r'(\w+ )*"', s) or s.startswith(("menu", "pause", "call ")):
            fala = re.match(r'(\w+) ((?:\w+ )+)"', s)
            if fala and fala[1] in agora:
                agora[fala[1]] = (fala[2].strip(), agora[fala[1]][1])
            assenta()
    return achadas


def main():
    arquivos = [Path(a) for a in sys.argv[1:]] or sorted((RAIZ / "game/story").rglob("*.rpy"))
    total = 0
    for arquivo in arquivos:
        for n, motivo, quem in fusoes(arquivo.read_text(encoding="utf-8-sig")):
            total += 1
            print(f"{arquivo.resolve().relative_to(RAIZ).as_posix()}:{n}: {quem} ({motivo})")
    print(f"{total} fusão(ões)")


if __name__ == "__main__":
    main()
