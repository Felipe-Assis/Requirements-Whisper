"""Quadro de olhos abertos do beijo no ponto (images/cgs/beijo_*_abertos.png).

O miolo do rosto de um quadro já aprovado entra no quadro de olhos fechados, com borda suave e a
pele no tom do destino. Fundo, cabelo e roupa ficam iguais nos dois quadros. Uso:
    python tools/arte/beijo_abertos.py game/images/cgs/beijo_passeio_abertos.png <fechados.png> <saida.png>
O quadro de olhos fechados precisa ter 1672x941 e o rosto no mesmo lugar (prompt em
docs/arte/prompts/beijo-no-ponto.json).
"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
origem, base, saida = sys.argv[1:4]
a = Image.open(origem).convert("RGB"); b = Image.open(base).convert("RGB")
assert a.size == b.size == (1672, 941), (a.size, b.size)
def mascara(folga, borda):
    m = Image.new("L", a.size, 0)
    ImageDraw.Draw(m).polygon([(645,262),(700,215),(800,180),(900,165),(945,185),(972,215),(990,240),(998,262),(992,330),(995,420),(985,480),
                               (930,545),(880,570),(800,552),(745,520),(692,455),(657,400),(634,378),(632,340),(634,300)], fill=255)
    if folga: m = m.filter(ImageFilter.MinFilter(folga))
    return m.filter(ImageFilter.GaussianBlur(borda))
x, y = np.asarray(a, float), np.asarray(b, float)
# Só pele lisa nos dois quadros entra na conta do tom.
dentro = np.asarray(mascara(9, 1)) > 250
pele = dentro & (np.abs(x - y).sum(2) < 60) & (x.min(2) > 40) & (y.min(2) > 40) & (y[..., 0] > 200)
ganho = (y[pele].mean(0) + 1) / (x[pele].mean(0) + 1)
print(saida.split("/")[-1], "tom", ganho.round(3), int(pele.sum()))
m = np.asarray(mascara(0, 6), float)[..., None] / 255
Image.fromarray((np.clip(x * ganho, 0, 255) * m + y * (1 - m)).round().astype("uint8")).save(saida)
