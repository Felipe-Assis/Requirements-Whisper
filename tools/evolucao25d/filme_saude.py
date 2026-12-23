"""Monta <cena>.webp com os quadros gravados pela suíte saude_capturas (RW_SA_FILME=1).

  python tools/evolucao25d/filme_saude.py <pasta dos quadros> <pasta de saída> [segundos por cena]
"""

import sys
from pathlib import Path

from PIL import Image


def main():
    origem, saida = Path(sys.argv[1]), Path(sys.argv[2])
    limite = float(sys.argv[3]) * 1000 if len(sys.argv) > 3 else 40000
    saida.mkdir(parents=True, exist_ok=True)
    for pasta in sorted(p for p in origem.iterdir() if p.is_dir()):
        nomes = sorted(pasta.glob("*.png"), key=lambda n: int(n.stem))
        # O nome é a hora do quadro; entre dois trechos o intervalo encolhe.
        tempos = [min(400, max(20, int(b.stem) - int(a.stem))) for a, b in zip(nomes, nomes[1:])] + [400]
        quadros, total = [], 0
        for nome, t in zip(nomes, tempos):
            if total > limite:
                break
            quadros.append(Image.open(nome).convert("RGB").resize((800, 450), Image.LANCZOS))
            total += t
        if len(quadros) > 1:
            quadros[0].save(saida / f"{pasta.name}.webp", save_all=True, append_images=quadros[1:],
                            duration=tempos[:len(quadros)], loop=0, quality=70)
            print(pasta.name, len(quadros), "quadros", round(total / 1000, 1), "s")


if __name__ == "__main__":
    main()
