"""Prepara ou aplica somente a arte aprovada do lote, preservando os contratos ativos."""
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageOps
from montar_convivencia_20261114 import ROOT, ARCHIVE, WORK, sheet


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def bounds(im):
    return im.getchannel("A").point(lambda x: 255 if x > 24 else 0).getbbox()


def prepare(item, expected):
    source = WORK / "staging" / item["id"] / "out.png"
    im = Image.open(source)
    im.verify()
    im = Image.open(source)
    if item["kind"] in ("sprite", "portrait"):
        if im.mode != "RGBA":
            raise ValueError(f"{item['id']}: sem RGBA")
        transparency = sum(im.getchannel("A").histogram()[:10]) / (im.width * im.height)
        if transparency < 0.20:
            raise ValueError(f"{item['id']}: fundo opaco ({transparency:.1%} transparente)")
        if item["kind"] == "sprite":
            fig = im.crop(bounds(im))
            scale = min(1490 / fig.height, 1000 / fig.width)
            fig = fig.resize((round(fig.width * scale), round(fig.height * scale)), Image.Resampling.LANCZOS)
            im = Image.new("RGBA", (1024, 1536))
            im.alpha_composite(fig, ((1024 - fig.width) // 2, 1536 - 22 - fig.height))
        else:
            im = ImageOps.fit(im, tuple(expected["size"]), Image.Resampling.LANCZOS)
    else:
        im = ImageOps.fit(im.convert(expected["mode"]), tuple(expected["size"]), Image.Resampling.LANCZOS)
    if list(im.size) != expected["size"] or im.mode != expected["mode"]:
        raise ValueError(f"{item['id']}: contrato de tamanho/canais mudou")
    dest = WORK / "revisao" / item["dest"]
    dest.parent.mkdir(parents=True, exist_ok=True)
    im.save(dest, optimize=True)
    return dest


def main():
    action = sys.argv[1]
    selected = set(sys.argv[2:])
    outputs = json.loads((ARCHIVE / "sprites-saidas.json").read_text(encoding="utf-8")) + json.loads((ARCHIVE / "cgs-saidas.json").read_text(encoding="utf-8"))
    inventory = json.loads((ARCHIVE / "inventario-antes.json").read_text(encoding="utf-8")) + json.loads((ARCHIVE / "cgs-inventario-antes.json").read_text(encoding="utf-8"))
    by_path = {i["path"]: i for i in inventory}
    if selected:
        outputs = [i for i in outputs if i["id"] in selected]
    prepared = []
    for item in outputs:
        expected = by_path["game/" + item["dest"]]
        path = prepare(item, expected)
        prepared.append((item, expected, path))
    if action == "prepare":
        sprites = [(i["id"], p) for i, _, p in prepared if i["kind"] == "sprite"]
        portraits = [(i["id"], p) for i, _, p in prepared if i["kind"] == "portrait"]
        cgs = [(i["id"], p) for i, _, p in prepared if i["kind"] in ("cg", "artefato")]
        for name, group, size, cols in [("sprites", sprites, (240, 360), 6), ("portraits", portraits, (300, 300), 4), ("cgs", cgs, (560, 315), 3)]:
            for offset in range(0, len(group), 12):
                sheet(group[offset:offset + 12], WORK / f"qa-{name}-{offset//12 + 1}.png", size, cols)
        faces = []
        (WORK / "rostos").mkdir(exist_ok=True)
        for tid, path in sprites:
            im = Image.open(path)
            x0, y0, x1, y1 = bounds(im)
            face = im.crop((x0, y0, x1, round(y0 + (y1 - y0) * 0.28)))
            face_path = WORK / "rostos" / (tid + ".png")
            face.save(face_path)
            faces.append((tid, face_path))
        for offset in range(0, len(faces), 12):
            sheet(faces[offset:offset + 12], WORK / f"qa-rostos-{offset//12 + 1}.png", (340, 310), 4)
    elif action == "apply":
        entries_path = ARCHIVE / "procedencia.json"
        entries = json.loads(entries_path.read_text(encoding="utf-8")) if entries_path.exists() else {}
        for item, expected, path in prepared:
            target = ROOT / "game" / item["dest"]
            source = WORK / "staging" / item["id"] / "out.png"
            log_dir = source.parent
            logs = sorted(log_dir.glob("run*.log"))
            sessions = []
            for log in logs:
                text = log.read_text(encoding="utf-8", errors="replace")
                match = re.search(r"session id:\s*([0-9a-f-]{36})", text)
                if match:
                    sessions.append(match[1])
            shutil.copyfile(path, target)
            entries[item["id"]] = {"path": target.relative_to(ROOT).as_posix(), "sha256_antes": expected["sha256_antes"], "sha256_gerado": sha(source), "sha256_final": sha(target), "size": expected["size"], "mode": expected["mode"], "sessions": sessions, "gerador": "Codex CLI autenticado, ferramenta image_gen embutida; sem API de imagem", "qa_visual": "aprovado", "normalizacao": "sprite: alpha >24, altura 1490/max largura 1000, pés y1514; portrait/CG: fit ao tamanho original"}
        entries_path.write_text(json.dumps(entries, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    else:
        raise ValueError("ação deve ser prepare ou apply")
    print(action, len(prepared), "assets; contratos estruturais conferidos")


if __name__ == "__main__":
    main()
