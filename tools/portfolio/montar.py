"""Grava no jogo as poses, a mesa vista de cima, a luminária e a sombra da foto.

  python tools/portfolio/montar.py <staging do gerar_codex.py> <pasta com as obras recortadas>

Pedidos em docs/evolucao25d/prompts/joice-portfolio.json. O papel que ela segura sai branco do gerador, e o desenho entra
por cima multiplicando: as mãos continuam na frente e a obra não passa pelo gerador.
"""
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "cenarios"))
from g1 import IMAGENS, recorta_pose, salva  # noqa: E402
from joice import so_a_figura  # noqa: E402

JOICE, SAIDA = IMAGENS / "characters/joice", IMAGENS / "evolucao/portfolio"
# O papel branco na pose "quadro", em pontos do sprite.
PAPEL = (371, 390, 627, 760)


def com_obra(pose, obra):
    x0, y0, x1, y1 = PAPEL
    w, h = x1 - x0, y1 - y0
    arte = Image.open(obra).convert("RGB")
    corte = min(arte.height, round(arte.width * h / w))
    arte = arte.crop((0, 0, arte.width, corte)).resize((w, h), Image.LANCZOS)
    pose = pose.copy()
    cartao = pose.crop(PAPEL)
    cor = ImageChops.multiply(cartao.convert("RGB"), arte)
    cor.putalpha(cartao.getchannel("A"))
    pose.paste(cor, (x0, y0))
    return pose


def main():
    staging, obras = map(Path, sys.argv[1:3])
    salva(so_a_figura(recorta_pose(staging / "cafe-olhos/out.png")), JOICE / "cafe_olhos.png")
    for nome, destino in (("quadro", "quadro_neutral.png"), ("quadro-positive", "quadro_positive.png")):
        salva(com_obra(so_a_figura(recorta_pose(staging / nome / "out.png")), obras / "tulipas.webp"), JOICE / destino)
    salva(Image.open(staging / "mesa-cima/out.png").convert("RGB").resize((1920, 1080), Image.LANCZOS), SAIDA / "mesa_cima.webp")
    # Só a cúpula: é ela que a pessoa arrasta.
    cupula = recorta_pose(staging / "luminaria/out.png").crop((655, 65, 1100, 530))
    disco = Image.new("L", cupula.size)
    ImageDraw.Draw(disco).ellipse((13, 13, 436, 452), fill=255)
    cupula.putalpha(ImageChops.multiply(cupula.getchannel("A"), disco))
    salva(cupula.resize((270, 282), Image.LANCZOS), SAIDA / "luminaria.webp")
    # A sombra de quem fotografa: a cabeça de cachos embaixo e as mãos com o celular em cima.
    cabeca = Image.open(JOICE / "campus_neutral.png").getchannel("A").crop((230, 20, 680, 300))
    m = Image.new("L", (330, 440))
    m.paste(cabeca.resize((290, 200), Image.LANCZOS), (20, 240))
    d = ImageDraw.Draw(m)
    d.rounded_rectangle((105, 12, 225, 222), 16, fill=255)
    for x, lado in ((105, -1), (225, 1)):
        d.line([(x + lado * 12, 130), (x + lado * 70, 250), (x + lado * 78, 330)], fill=255, width=38, joint="curve")
        for y in (62, 88, 114, 140):
            d.ellipse((x - 22, y - 13, x + 22, y + 13), fill=255)
    sombra = Image.new("RGBA", m.size, (24, 18, 30, 0))
    sombra.putalpha(m.filter(ImageFilter.GaussianBlur(4)))
    salva(sombra, SAIDA / "sombra.webp")


if __name__ == "__main__":
    main()
