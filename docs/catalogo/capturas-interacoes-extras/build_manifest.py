"""Monta o manifesto e as miniaturas das capturas extras a partir da saída da suíte opt-in.

Uso (leitura da pasta de captura no X, escrita só nesta pasta):
  python build_manifest.py <RW_INSPECAO_DIR> <HEAD-do-codigo> <branch> <arquivo-do-teste>
Lê <RW_INSPECAO_DIR>/notas.jsonl e <RW_INSPECAO_DIR>/extras/*.png (originais ficam no X).
"""
import hashlib
import json
import sys
from pathlib import Path

from PIL import Image

QUALIDADE = 72
LARGURA = 1440

TESTCASE = [
    ("universidade_entrada_saude", "universidade_aula_saude"), ("universidade_interacao_saude", "universidade_aula_saude"),
    ("universidade_resultado_saude", "universidade_aula_saude"), ("universidade_criterio", "universidade_criterio_startup"),
    ("universidade_capacidade", "universidade_capacidade_corporativo"), ("universidade_", "universidade_aula"),
    ("campeonato_documento", "campeonato_consulta"), ("campeonato_site", "campeonato_consulta"),
    ("campeonato_", "campeonato_formulario"), ("cinema_abertura", "cinema_projecao_recusada"),
    ("cinema_", "cinema_sessao_completa"), ("prova_questao", "prova_questoes"), ("prova_entrega", "prova_questoes"),
    ("prova_entregue", "prova_questoes"), ("prova_", "prova_devolutiva"), ("mostra_", "mostra_cartoes"),
]


def testcase(base):
    for prefixo, caso in TESTCASE:
        if base.startswith(prefixo):
            return caso
    return ""


def tipo(base):
    for chave, rotulo in (("entrada", "entrada"), ("convite", "entrada"), ("interacao", "interacao"), ("resultado", "resultado"),
                          ("entregue", "resultado"), ("conferido", "resultado"), ("fim", "resultado"), ("confirmada", "resultado")):
        if chave in base:
            return rotulo
    return "interacao"


def sha(caminho):
    return hashlib.sha256(Path(caminho).read_bytes()).hexdigest()


def main(pasta, head, branch, teste):
    pasta = Path(pasta)
    destino = Path(__file__).parent
    notas = [json.loads(l) for l in (pasta / "notas.jsonl").read_text(encoding="utf8").splitlines() if l.strip()]
    por_id = {n["id"]: n for n in notas}
    primeiro = {}
    itens = []
    for png in sorted((pasta / "extras").glob("*.png")):
        cid = png.stem
        nota = por_id.get(cid)
        if nota is None:
            raise SystemExit("captura sem nota de estado: " + cid)
        h = sha(png)
        img = Image.open(png)
        item = {"id": cid, "arquivo": None, "familia": nota["familia"], "rota": nota["rota"],
                "texto": "maior" if nota["texto_maior"] else "normal", "tela": nota.get("tela", ""),
                "tipo": tipo(nota["base"]), "estado_observado": nota["estado"], "testcase": testcase(nota["base"]),
                "fatos": {k: v for k, v in nota.items() if k not in ("id", "base", "familia", "rota", "texto_maior", "estado", "tela")},
                "original_png": {"sha256": h, "bytes": png.stat().st_size, "largura": img.width, "altura": img.height,
                                 "guardado": "X (fora do repositório)"}}
        if h in primeiro:
            item["igual_a"] = primeiro[h]
            item["observacao"] = "mesmos bytes da captura citada: a tela é idêntica nesta rota; não foi duplicada."
        else:
            primeiro[h] = cid
            jpg = destino / (cid + ".jpg")
            img.convert("RGB").resize((LARGURA, round(LARGURA * img.height / img.width)), Image.LANCZOS).save(jpg, quality=QUALIDADE)
            item["arquivo"] = jpg.name
            item["publicado_jpeg"] = {"sha256": sha(jpg), "bytes": jpg.stat().st_size, "largura": LARGURA,
                                      "altura": round(LARGURA * img.height / img.width), "qualidade": QUALIDADE}
        itens.append(item)
    so_estado = [n for n in notas if not (pasta / "extras" / (n["id"] + ".png")).exists()]
    manifesto = {
        "descricao": "Capturas reais do motor Ren'Py 8.5.3 (1920x1080) das famílias extras: universidade, campeonato, cinema e sidequests (Prova e Mostra). Sem mock, sem imagem gerada, sem rede.",
        "fonte": {"head_do_codigo": head, "branch": branch, "base_main": "6afb020302804bcd3940bf2408fffcb08bd9799b",
                  "instrumento": {"arquivo": teste, "sha256": sha(teste), "suite": "catalogo_extras_capturas",
                                  "opt_in": True},
                  "comando": "python renpy.py <worktree> test catalogo_extras_capturas --savedir <pasta-exclusiva-no-X> --overwrite-screenshots",
                  "ambiente": {"RW_INSPECAO_FASE": "extras", "RW_INSPECAO_DIR": "<pasta-exclusiva-no-X>"}},
        "total_capturas": len(itens), "capturas_publicadas": sum(1 for i in itens if i["arquivo"]),
        "capturas": itens,
        "estados_sem_imagem": [{"id": n["id"], "familia": n["familia"], "rota": n["rota"], "estado_observado": n["estado"],
                                "fatos": {k: v for k, v in n.items() if k not in ("id", "base", "familia", "rota", "texto_maior", "estado", "tela")}}
                               for n in so_estado],
    }
    (destino / "manifest.json").write_text(json.dumps(manifesto, ensure_ascii=False, indent=1), encoding="utf8")
    print(len(itens), "capturas;", manifesto["capturas_publicadas"], "jpegs;", len(so_estado), "estados sem imagem")


if __name__ == "__main__":
    main(*sys.argv[1:5])
