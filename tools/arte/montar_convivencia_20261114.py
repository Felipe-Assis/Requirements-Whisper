"""Monta a revisão de identidades aprovada em 14/11, sem alterar lógica do jogo."""
import csv
import hashlib
import json
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageOps
from estilo_padrao import ESTILO, REF_EMILY, REF_ROSTOS

ROOT = Path(__file__).resolve().parents[2]
ARCHIVE = ROOT / "docs/arte/convivencia-2026-11-14"
WORK = Path("X:/dev-tmp/requirements-whisper/convivencia-20261114/arte")
CHANGES = {
    "favor_iara": "Iara: tornar a pele CLARA, conservar cabelo escuro, fisionomia, corpo, roupa e acessórios.",
    "favor_ademar": "Seu Ademar: homem IDOSO de cerca de 70 ANOS, simplificar o rosto no traço da Emily, remover micro-rugas e modelagem realista. Preservar velhice LEGÍVEL: rosto alongado envelhecido, bochechas e pálpebras levemente caídas, sobrancelhas e bigode grisalhos, poucas linhas gráficas grandes de idade. Não usar face jovem lisa, olhos enormes nem bebê de cabelo grisalho. Mesmo cabelo grisalho, corpo e postura.",
    "favor_nair": "Dona Nair: senhora IDOSA de cerca de 70 ANOS de pele mais clara, olhos AZUIS e expressão meiga; conservar cabelo grisalho cacheado, corpo e roupa. Preservar velhice LEGÍVEL através de pálpebras e bochechas levemente caídas e poucas linhas gráficas de idade. Não rejuvenescer, não usar face jovem lisa nem olhos enormes.",
    "co_supervisora": "Rosângela: mudar SOMENTE a íris para VERDE; mesmo desenho e tamanho dos olhos, fisionomia, cabelo e postura.",
    "npc_roommate": "Rafa: cabelo PRETO, solto e despenteado; conservar exatamente fisionomia, adulto, corpo e estilo doméstico.",
    "st_ceo": "Vinícius: mudar SOMENTE a íris para CINZA; conservar corte ondulado arrumado, rosto e tamanho dos olhos.",
    "st_npc_italo": "Ítalo: cachos MAIS CURTOS e laterais BAIXAS, silhueta de cabelo curta distinta; preservar corpo esguio, mochila, rosto e roupa.",
    "favor_helena": "Helena Duarte: mudar SOMENTE a íris para CINZA; conservar cabelo prateado, óculos, idade e acessórios.",
    "favor_dora": "Dora: mudar SOMENTE a íris para VERDE; preservar maturidade, mecha grisalha, cabelo, rosto e tamanho dos olhos.",
    "favor_nina": "Nina: mulher negra JOVEM de pele RETINTA muito escura em TODO rosto, braços, mãos e pernas, MAIS ESCURA que a mulher da foto; brincos visíveis. Cabelo CRESPO PRETO GRANDE MUITO VOLUMOSO, uma massa ampla de crespos naturais como a FOTO, com volume lateral e superior muito maior que o cabelo antigo. A FOTO é SOMENTE referência de cabelo: NÃO copiar rosto, roupa, pose ou corpo da foto. Manter corpo, roupas e idade de Nina do alvo, rosto desenhado como Emily, sem realismo.",
    "co_qualidade": "Ingrid: mudar SOMENTE a íris para AZUL; conservar cabelo curto claro, corpo, roupas, acessórios e desenho/tamanho dos olhos.",
}


def dump(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def sheet(items, dest, size=(280, 420), cols=4):
    canvas = Image.new("RGB", (cols * size[0], ((len(items) + cols - 1) // cols) * (size[1] + 35)), "#b7b7b7")
    draw = ImageDraw.Draw(canvas)
    for n, (label, path) in enumerate(items):
        im = Image.open(path).convert("RGBA")
        im.thumbnail(size)
        x, y = n % cols * size[0], n // cols * (size[1] + 35)
        canvas.paste(im, (x + (size[0] - im.width) // 2, y + 35), im)
        draw.text((x + 5, y + 5), label, fill="black")
    canvas.save(dest)


def main():
    global WORK
    if len(sys.argv) > 1:
        WORK = Path(sys.argv[1])
    if (ARCHIVE / "procedencia.json").exists():
        raise RuntimeError("Lote já aplicado: preserve o inventário anterior; use os JSONs existentes para retomar.")
    WORK.mkdir(parents=True, exist_ok=True)
    ARCHIVE.mkdir(parents=True, exist_ok=True)
    refs = ARCHIVE / "referencias"
    refs.mkdir(exist_ok=True)
    original = Path("X:/dev-tmp/_sys/orca-paste-1794663872281-53caf55e-8619-42b7-aec0-d17a2ac53043.png")
    hair = refs / "nina-cabelo-referencia-usuario.png"
    shutil.copyfile(original, hair)
    dump(ARCHIVE / "referencia-nina.json", {"origem": str(original), "copia": hair.relative_to(ROOT).as_posix(), "sha256": hashlib.sha256(hair.read_bytes()).hexdigest(), "uso": "Somente cabelo; não rosto, roupa, corpo ou pose. Pele de Nina mais escura. Original preservado."})
    rows = {r["id"]: r for r in csv.DictReader((ROOT / "docs/guia/elenco.csv").open(encoding="utf-8-sig"), delimiter=";")}
    tasks, outputs, inventory, anchors = [], [], [], []
    for cid, change in CHANGES.items():
        paths = rows[cid]["arquivos"].split(" | ")
        sprites = [p for p in paths if not p.endswith("portrait.png")]
        anchor = next((p for p in sprites if Path(p).name == "neutral.png"), sprites[0])
        base_id = cid + "_base"
        anchors.append((cid, ROOT / anchor))
        for rel in paths:
            path = ROOT / rel
            im = Image.open(path)
            inventory.append({"personagem": cid, "path": rel, "sha256_antes": hashlib.sha256(path.read_bytes()).hexdigest(), "size": list(im.size), "mode": im.mode})
        for rel in sorted(sprites, key=lambda p: p != anchor):
            is_base = rel == anchor
            tid = base_id if is_base else cid + "_" + Path(rel).stem
            refs_task = [str(ROOT / rel), REF_EMILY, REF_ROSTOS]
            if cid == "favor_nina":
                refs_task.append(str(hair))
            roles = "Imagem 1: ALVO ORIGINAL a editar. Imagem 2: Emily, SOMENTE estilo. Imagem 3: rostos, SOMENTE estilo."
            if cid == "favor_nina":
                roles += " Imagem 4: FOTO, SOMENTE referência de CABELO crespo preto grande muito volumoso."
            if not is_base:
                roles = "Imagem 1: NOVA BASE APROVADA, identidade obrigatória. " + roles.replace("Imagem 3", "Imagem 4").replace("Imagem 2", "Imagem 3").replace("Imagem 1: ALVO", "Imagem 2: ALVO").replace("Imagem 4: FOTO", "Imagem 5: FOTO")
            style = ESTILO
            if cid in ("favor_ademar", "favor_nair"):
                style += " EXCEÇÃO NECESSÁRIA DE IDADE: para esta pessoa de 70 anos, preservar poucas linhas gráficas simples e pálpebras caídas como sinais de velhice; sem micro-rugas ou realismo. Não aplicar rosto jovem da Emily à idade desta pessoa."
            prompt = ("Use case: identity-preserve. Edição pontual de sprite existente de visual novel. " + roles + "\nPedido: " + change + "\n" + style + "\nINVARIANTES: mesma pessoa e idade, mesmas proporções adultas, mesma altura e corpo; preservar exatamente a POSE, EXPRESSÃO, direção do olhar, mãos, ROUPA, sapatos e acessórios do ALVO ORIGINAL, inclusive figurino alternativo. Só executar a alteração solicitada. NÃO copiar roupa ou pose da base de identidade. Não ampliar olhos. Cabelo inteiro e pés inteiros dentro da tela, PNG RGBA com transparência real, sem chão, sem texto, sem marca d'água. Proporção vertical 2:3.")
            task = {"id": tid, "prompt": prompt, "refs": refs_task, "personagem": cid, "target": rel}
            if not is_base:
                task["depends"] = base_id
            tasks.append(task)
            out = {"id": tid, "kind": "sprite", "dest": rel.removeprefix("game/")}
            outputs.append(out)
        portrait = next((p for p in paths if p.endswith("portrait.png")), None)
        if portrait:
            refs_task = [str(ROOT / portrait), REF_EMILY, REF_ROSTOS]
            roles = "Imagem 1: NOVA BASE APROVADA, identidade obrigatória. Imagem 2: RETRATO ORIGINAL ALVO a editar, preservar roupa e enquadramento. Imagens 3 e 4: Emily/rostos, somente estilo."
            if cid == "favor_nina":
                refs_task.append(str(hair))
                roles += " Imagem 5: foto, SOMENTE referência de CABELO."
            prompt = ("Use case: identity-preserve. Edição de retrato/avatar de visual novel. " + roles + "\nPedido: " + change + "\nRetrato de cabeça e ombros, mesma expressão, direção do olhar, roupa, idade, corpo, acessórios e enquadramento do RETRATO ORIGINAL; alinhar rosto e cabelo com NOVA BASE. Traço simples da Emily, sem realismo, olhos de tamanho original. Fundo totalmente transparente com alfa real, cabeça e cabelo inteiros com margem para máscara circular do avatar; não incluir corpo inteiro, não cortar cabelo. Sem texto nem marca d'água.")
            tasks.append({"id": cid + "_portrait", "prompt": prompt, "refs": refs_task, "depends": base_id, "personagem": cid, "target": portrait})
            outputs.append({"id": cid + "_portrait", "kind": "portrait", "dest": portrait.removeprefix("game/")})
    dump(ARCHIVE / "inventario-antes.json", inventory)
    dump(ARCHIVE / "sprites-tarefas.json", tasks)
    dump(ARCHIVE / "sprites-saidas.json", outputs)
    dump(WORK / "bases.json", [t for t in tasks if "depends" not in t])
    dump(WORK / "variantes.json", [t for t in tasks if "depends" in t])
    sheet(anchors, WORK / "bases-antes.png")
    cgs = sorted((ROOT / "game/images/cgs").glob("*.png"))
    for start in range(0, len(cgs), 12):
        sheet([(p.stem, p) for p in cgs[start:start + 12]], WORK / f"cgs-antes-{start//12 + 1}.png", (420, 280), 3)
    # Presença verificada visualmente em todas as 40 CGs, não inferida pelo roteiro.
    affected = {
        "u2": {"st_ceo": "homem à DIREITA, colete cinza, Vinícius"},
        "c2": {"co_supervisora": "mulher ao centro-esquerda, cabelo escuro e fones, Rosângela", "co_qualidade": "mulher à DIREITA, cabelo curto claro e camisa xadrez, Ingrid"},
        "c3": {"co_qualidade": "mulher SENTADA à DIREITA, cabelo curto claro, Ingrid"},
        "favor_mostra": {"favor_helena": "mulher central de cabelo prateado e óculos, Helena"},
        "favor_prova": {"favor_helena": "mulher sentada de cabelo prateado e óculos, Helena"},
        "favor_feira": {"favor_nair": "senhora grisalha sentada à banca, Dona Nair"},
        "favor_feira_noite": {"favor_nair": "senhora grisalha sentada à banca, Dona Nair"},
        "favor_varal_chuva": {"favor_dora": "mulher à ESQUERDA com jaqueta oliva e mecha grisalha, Dora", "favor_iara": "mulher à DIREITA, blusa petróleo e cabelo escuro comprido, Iara"},
        "favor_varal_chuva_noite": {"favor_dora": "mulher à ESQUERDA com jaqueta oliva e mecha grisalha, Dora", "favor_iara": "mulher à DIREITA, blusa petróleo e cabelo escuro comprido, Iara"},
    }
    cg_tasks, cg_outputs, cg_inventory = [], [], []
    for stem, people in affected.items():
        target = ROOT / f"game/images/cgs/{stem}.png"
        cg_refs = [str(target), REF_EMILY]
        roles = "Imagem 1: CG ALVO ORIGINAL. Imagem 2: Emily, somente traço. "
        for index, (cid, location) in enumerate(people.items(), 3):
            cg_refs.append(str(WORK / "staging" / (cid + "_base") / "out.png"))
            roles += f"Imagem {index}: NOVA IDENTIDADE APROVADA de {location}. "
        prompt = ("Use case: identity-preserve. Edição pontual de CG de visual novel. " + roles + "\nModificar só a identidade solicitada nos personagens indicados: " + " ".join(CHANGES[c] for c in people) + "\nPreservar EXATAMENTE composição, enquadramento horizontal 16:9, pessoas presentes, suas posições, POSES, EXPRESSÕES, direção do olhar, roupas e objetos da CG ALVO. Referências de identidade não substituem roupa nem pose da CG. Preservar cenário, luz, horário, clima, reflexos, cores de fundo, objetos e espaço inferior da caixa de diálogo. Imagem diurna permanece diurna, noturna permanece noturna. Mesmo estilo ilustrado de traço simples do alvo/Emily, sem realismo. Não incluir pessoa ausente, não acrescentar texto, não mudar olhos em tamanho/desenho. PNG opaco, horizontal 16:9, sem marca d'água.")
        cg_tasks.append({"id": "cg_" + stem, "prompt": prompt, "refs": cg_refs, "target": target.relative_to(ROOT).as_posix(), "identidades": list(people)})
        cg_outputs.append({"id": "cg_" + stem, "kind": "cg", "dest": f"images/cgs/{stem}.png"})
        im = Image.open(target)
        cg_inventory.append({"path": target.relative_to(ROOT).as_posix(), "sha256_antes": hashlib.sha256(target.read_bytes()).hexdigest(), "size": list(im.size), "mode": im.mode, "identidades_confirmadas": list(people)})
    photo = ROOT / "game/images/favores/artefatos/cine_foto_ademar.png"
    im = Image.open(photo)
    cg_tasks.append({"id": "artefato_cine_foto_ademar", "prompt": "Use case: identity-preserve. Edição pontual de artefato narrativo. Imagem 1: fotografia sépia ORIGINAL ALVO, preservar tudo exceto simplificação do rosto. Imagem 2: NOVA BASE APROVADA do Seu Ademar para identidade. Imagem 3: Emily, somente referência de traço. " + CHANGES["favor_ademar"] + " Manter EXATAMENTE fotografia envelhecida sépia, papel e borda gasta, textura do papel, homem de camisa clara segurando placa vazia, pose, idade idosa de 70 anos, mãos, corpo, roupa, obra, ferramentas, rua, árvores, casas e enquadramento horizontal. Apenas o rosto do homem deve ter desenho mais simples coerente com nova base, com poucas linhas gráficas de idade; conservar leitura de senhor idoso. Não trocar roupa por roupa da base. Não colorir, não modernizar, não remover textura do papel. Mesmas bordas/alpha do ALVO. Sem texto novo ou marca d'água.", "refs": [str(photo), str(WORK / "staging/favor_ademar_base/out.png"), REF_EMILY], "target": photo.relative_to(ROOT).as_posix(), "identidades": ["favor_ademar"]})
    cg_outputs.append({"id": "artefato_cine_foto_ademar", "kind": "artefato", "dest": "images/favores/artefatos/cine_foto_ademar.png"})
    cg_inventory.append({"path": photo.relative_to(ROOT).as_posix(), "sha256_antes": hashlib.sha256(photo.read_bytes()).hexdigest(), "size": list(im.size), "mode": im.mode, "identidades_confirmadas": ["favor_ademar"]})
    dump(ARCHIVE / "cgs-tarefas.json", cg_tasks)
    dump(ARCHIVE / "cgs-saidas.json", cg_outputs)
    dump(ARCHIVE / "cgs-inventario-antes.json", cg_inventory)
    dump(ARCHIVE / "cgs-revisao-presenca.json", [{"path": p.relative_to(ROOT).as_posix(), "afetada": p.stem in affected, "personagens_confirmados": affected.get(p.stem, {})} for p in cgs])
    print(len(inventory), "arquivos ativos;", len(tasks), "gerações sprite;", len(anchors), "bases;", len(cgs), "CGs para inspeção")


if __name__ == "__main__":
    main()
