"""Evidência quantitativa de câmera para os emotes (offline, CPU).

Lê as capturas e JSONs da suíte `inspecao_camera` (game/tests/reacoes_visuais.rpy):
  b = sem câmera, sem emote · a = sem câmera, com emote
  c = com câmera, sem emote · d = com câmera, com emote
e mede, em pixels da captura:
  1. câmera ativa: a câmera prevista por `cam_aproxima` (zoom z em torno de
     (0,5 W; 0,35 H) com xoffset (x-0,5)·W·(1-z)) aplicada à captura b
     reproduz a captura c muito melhor que a identidade;
  2. emote sob a mesma câmera: a caixa do emote em d coincide com a caixa de a
     transformada pela câmera prevista;
  3. emote junto da cabeça: distância entre emote e cabeça (caixa medida na
     camada e transformada para a tela) escala por z.
Grava manifesto JSON e uma imagem pequena de comparação.

Uso: py -3 tools/emotes_camera_evidencia.py <pasta das capturas> <pasta de saída> [--x 0.3 --z 1.2]
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

LIMITE_DIALOGO = 640  # y (tela 1920x1080) acima da caixa de fala


def carregar(pasta, nome):
    img = Image.open(pasta / f"camera_{nome}.png").convert("RGB")
    dados = json.loads((pasta / f"camera_{nome}.json").read_text(encoding="utf-8"))
    return img, dados


def camera(img, x, z, escala):
    """Imagem como a câmera prevista a mostraria (mapeamento saída → entrada)."""
    w, h = img.size
    px, py = .5 * w, .35 * h
    off = (x - .5) * 1920 * (1 - z) * escala
    return img.transform(img.size, Image.AFFINE,
                         (1 / z, 0, px - (off + px) / z, 0, 1 / z, py - py / z),
                         resample=Image.BILINEAR)


def ponto(p, x, z, escala, w, h):
    px, py = .5 * w, .35 * h
    off = (x - .5) * 1920 * (1 - z) * escala
    return (px + z * (p[0] - px) + off, py + z * (p[1] - py))


def caixa_camera(c, x, z, escala, w, h):
    a = ponto(c[:2], x, z, escala, w, h)
    b = ponto(c[2:], x, z, escala, w, h)
    return [a[0], a[1], b[0], b[1]]


def mae(a, b, limite):
    a = np.asarray(a, dtype=float)[:limite]
    b = np.asarray(b, dtype=float)[:limite]
    return float(np.abs(a - b).mean())


def caixa_emote(com, sem, limite):
    d = np.abs(np.asarray(com, dtype=float) - np.asarray(sem, dtype=float)).sum(axis=2)[:limite]
    ys, xs = np.where(d > 60)
    if not len(xs):
        return None
    return [int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1]


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("entrada")
    parser.add_argument("saida")
    parser.add_argument("--x", type=float, default=.3)
    parser.add_argument("--z", type=float, default=1.2)
    args = parser.parse_args()
    pasta, saida = Path(args.entrada), Path(args.saida)
    saida.mkdir(parents=True, exist_ok=True)
    a, ja = carregar(pasta, "a_sem_camera_com_emote")
    b, jb = carregar(pasta, "b_sem_camera_sem_emote")
    c, jc = carregar(pasta, "c_com_camera_sem_emote")
    d, jd = carregar(pasta, "d_com_camera_com_emote")
    w, h = b.size
    escala = w / 1920.0
    limite = int(LIMITE_DIALOGO * escala)
    # Faixa sem emote e sem caixa de fala: só cenário e sprites.
    prevista = camera(b, args.x, args.z, escala)
    borda = int(.06 * h)  # a transformação afasta a borda; compara o miolo
    regiao = lambda img: np.asarray(img, dtype=float)[borda:limite, borda:w - borda]
    mae_identidade = float(np.abs(regiao(b) - regiao(c)).mean())
    mae_prevista = float(np.abs(regiao(prevista) - regiao(c)).mean())
    zs = {}
    for z in (1.0, 1.05, 1.1, 1.15, 1.2, 1.25, 1.3):
        zs[str(z)] = round(float(np.abs(regiao(camera(b, args.x, z, escala)) - regiao(c)).mean()), 3)
    melhor_z = min(zs, key=zs.get)
    # Emote: caixa por diferença de capturas do mesmo estado de câmera.
    emote_sem = caixa_emote(a, b, limite)
    emote_com = caixa_emote(d, c, limite)
    emote_prevista = caixa_camera(emote_sem, args.x, args.z, escala, w, h)
    erro_emote = [round(abs(p - q), 2) for p, q in zip(emote_prevista, emote_com)]
    # Cabeça: caixa medida na camada (coordenadas 1920) levada à tela.
    cab = [v * escala for v in ja["cabecas_camada"]["developer_requirements"]]
    cab_com = caixa_camera(cab, args.x, args.z, escala, w, h)

    def relacao(emote, cabeca):
        return {"dx_emote_esq_menos_cabeca_dir": round(emote[0] - cabeca[2], 2),
                "dy_emote_base_menos_topo_cabeca": round(emote[3] - cabeca[1], 2)}

    rel_sem, rel_com = relacao(emote_sem, cab), relacao(emote_com, cab_com)
    manifesto = {
        "ferramenta": "tools/emotes_camera_evidencia.py",
        "captura_px": [w, h], "escala_tela": round(escala, 4), "camera": {"x": args.x, "z": args.z},
        "estado": {k: {"cam_ativo": j["cam_ativo"], "camera_master_transforms": j["camera_master_transforms"],
                       "vida_movimento": j["vida_movimento"], "transicoes": j["transicoes"]}
                   for k, j in (("a", ja), ("b", jb), ("c", jc), ("d", jd))},
        "fundo": {"mae_identidade_b_c": round(mae_identidade, 3), "mae_camera_prevista_b_c": round(mae_prevista, 3),
                  "mae_por_zoom": zs, "melhor_zoom": float(melhor_z)},
        "emote_px": {"sem_camera": emote_sem, "com_camera": emote_com,
                     "previsto_pela_camera": [round(v, 2) for v in emote_prevista], "erro_bordas": erro_emote},
        "cabeca_px": {"sem_camera": [round(v, 2) for v in cab], "com_camera": [round(v, 2) for v in cab_com]},
        "emote_vs_cabeca_px": {"sem_camera": rel_sem, "com_camera": rel_com,
                               "razao_dx": round(rel_com["dx_emote_esq_menos_cabeca_dir"] / rel_sem["dx_emote_esq_menos_cabeca_dir"], 3)
                               if rel_sem["dx_emote_esq_menos_cabeca_dir"] else None},
        "capturas_sha256": {n: sha(pasta / f"camera_{n}.png") for n in
                            ("a_sem_camera_com_emote", "b_sem_camera_sem_emote", "c_com_camera_sem_emote", "d_com_camera_com_emote")},
        "criterios": {
            "camera_ativa": jc["cam_ativo"] and jc["camera_master_transforms"] == 1 and mae_prevista < .35 * mae_identidade,
            "emote_sob_camera": max(erro_emote) <= 6 * escala,
        },
    }
    # Comparação pequena: recorte da cabeça/emote sem e com câmera, com caixas.
    def recorte(img, emote, cabeca):
        img = img.copy()
        desenho = ImageDraw.Draw(img)
        desenho.rectangle(emote, outline=(220, 40, 40), width=4)
        desenho.rectangle([int(v) for v in cabeca], outline=(40, 120, 220), width=4)
        x0 = int(max(0, min(emote[0], cabeca[0]) - 120))
        x1 = int(min(w, max(emote[2], cabeca[2]) + 120))
        y0 = int(max(0, min(emote[1], cabeca[1]) - 80))
        y1 = int(min(h, max(emote[3], cabeca[3]) + 260))
        return img.crop((x0, y0, x1, y1))

    r1, r2 = recorte(a, emote_sem, cab), recorte(d, emote_com, cab_com)
    altura = max(r1.height, r2.height)
    lado = Image.new("RGB", (r1.width + r2.width + 20, altura), (255, 255, 255))
    lado.paste(r1, (0, 0))
    lado.paste(r2, (r1.width + 20, 0))
    lado.thumbnail((1200, 700))
    lado.save(saida / "camera_emote_comparacao.jpg", quality=82)
    fundo = Image.new("RGB", (w, limite))
    fundo.paste(Image.fromarray(np.clip(np.abs(np.asarray(b, dtype=float) - np.asarray(c, dtype=float)), 0, 255).astype("uint8")).crop((0, 0, w, limite)))
    fundo.thumbnail((960, 360))
    fundo.save(saida / "camera_fundo_diferenca.jpg", quality=80)
    manifesto["arquivos"] = {n: sha(saida / n) for n in ("camera_emote_comparacao.jpg", "camera_fundo_diferenca.jpg")}
    (saida / "camera-manifesto.json").write_text(json.dumps(manifesto, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: manifesto[k] for k in ("fundo", "emote_px", "emote_vs_cabeca_px", "criterios")}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
