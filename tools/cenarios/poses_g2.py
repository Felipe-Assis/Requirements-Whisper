"""Recorta as poses do grupo 2 (figura sobre magenta) para game/images/planos_g2/pessoas/.

  python tools/cenarios/poses_g2.py <staging>
"""

import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from frente import JOGO, sem_magenta  # noqa: E402

POSES = {"p_dora": "dora_agachada", "p_iara": "iara_envelope", "p_bento_sentado": "bento_sentado", "p_bento_passeio": "bento_passeio",
         "p_renato": "renato_sentado", "p_tomas": "tomas_banco", "p_aline": "aline_banco", "p_guto": "guto_banco", "p_rafa": "rafa_banco",
         "p_banco": "banco_vazio"}


def main(staging):
    saida = JOGO / "images" / "planos_g2" / "pessoas"
    saida.mkdir(parents=True, exist_ok=True)
    for origem, nome in POSES.items():
        a = np.array(sem_magenta(Image.open(Path(staging) / origem / "out.png")))
        # Pontos soltos do fundo gerado: fica só o que é grande.
        n, grupos, dados, _ = cv2.connectedComponentsWithStats((a[..., 3] > 20).astype(np.uint8))
        for i in range(1, n):
            if dados[i, cv2.CC_STAT_AREA] < 400:
                a[grupos == i] = 0
        a[a[..., 3] == 0] = 0
        Image.fromarray(a).save(saida / f"{nome}.webp", quality=92, method=6)


if __name__ == "__main__":
    main(sys.argv[1])
