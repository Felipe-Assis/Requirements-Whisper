"""Monta o manifesto e as miniaturas das capturas extras a partir da saída da suíte opt-in.

Uso (lê a pasta de captura no X; os originais PNG não são alterados):
  python build_manifest.py <RW_INSPECAO_DIR> <commit-do-instrumento> <branch> <arquivo-do-teste> [opções]

Opções:
  --saida PASTA       escreve manifest.json e os JPEG em PASTA (use uma pasta nova no X para conferir a
                      regeneração sem sobrescrever os arquivos publicados). Sem esta opção, escreve ao lado
                      do script, como antes.
  --anterior ARQUIVO  manifesto anterior de onde se preservam as medições históricas da proveniência do
                      instrumento (padrão: manifest.json ao lado do script, se existir).
  --comparar          compara o resultado com o manifesto anterior e os JPEG com os de ao lado do script;
                      sai com código 1 se algo diferir. Exige --saida numa pasta diferente da publicada
                      (recusado antes de ler ou gravar qualquer coisa).

O commit informado precisa existir e conter o instrumento; com manifesto anterior, precisa ser o mesmo commit e o
blob versionado precisa ter o mesmo SHA-256. Git indisponível ou commit errado terminam com erro claro, sem gravar.

Lê <RW_INSPECAO_DIR>/notas.jsonl e <RW_INSPECAO_DIR>/extras/*.png (ou, se não houver a subpasta, os PNG na própria pasta).
A ordem, a deduplicação (`igual_a`) e os hashes seguem só os arquivos de entrada; os metadados de dimensões,
variantes e proveniência são emitidos sempre, sem perder as retificações.
"""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image

QUALIDADE = 72
LARGURA = 1440
BASE_MAIN = "6afb020302804bcd3940bf2408fffcb08bd9799b"

DESCRICAO = (
    "Capturas reais do motor Ren'Py 8.5.3 das famílias extras: universidade, campeonato, cinema e sidequests (Prova e Mostra). "
    "Tamanho físico da janela solicitado pelo instrumento: 1920x1080; arquivos reais: PNG originais 2880x1620 e JPEG publicados 1440x810 "
    "(conferir por arquivo em original_png e publicado_jpeg). Sem mock, sem imagem gerada, sem rede."
)
DIMENSOES = {
    "tamanho_fisico_solicitado": "1920x1080", "png_original": "2880x1620", "jpeg_publicado": "1440x810",
    "nota": "As dimensões individuais de cada arquivo estão em original_png e publicado_jpeg; esta chave só distingue a configuração pedida da medida real.",
}
COMANDO = "python renpy.py <worktree> test catalogo_extras_capturas --savedir <pasta-exclusiva-no-X> --overwrite-screenshots"
AMBIENTE = {"RW_INSPECAO_FASE": "extras", "RW_INSPECAO_DIR": "<pasta-exclusiva-no-X>"}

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


def git(*args):
    try:
        return subprocess.run(["git", *args], capture_output=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return None


def resolver_commit(commit):
    """SHA completo do commit informado; falha claro se o git ou o commit não estiverem disponíveis."""
    saida = git("rev-parse", "--verify", "--quiet", commit + "^{commit}")
    if not saida:
        raise SystemExit("commit %s não encontrado: o git está indisponível ou o commit não existe neste repositório (rode na raiz do repositório)" % commit)
    return saida.decode().strip()


def blob_git(commit, arquivo):
    """SHA-256 do conteúdo versionado (LF) do instrumento no commit, ou None se o commit não o contém."""
    conteudo = git("show", commit + ":" + arquivo)
    return None if conteudo is None else hashlib.sha256(conteudo).hexdigest()


def instrumento(commit, teste, anterior):
    """Proveniência do instrumento, validada ANTES de qualquer leitura de entrada ou gravação.
    O commit informado precisa existir e conter o instrumento. As medições históricas (feitas na captura) só são
    reutilizadas se o manifesto anterior for do mesmo commit e o blob versionado ainda tiver o mesmo SHA-256.
    Nenhum hash de bytes executados é inventado."""
    completo = resolver_commit(commit)
    blob = blob_git(completo, teste)
    if blob is None:
        raise SystemExit("o commit %s não contém %s: informe o commit do instrumento que gerou as capturas" % (completo, teste))
    previo = ((anterior or {}).get("fonte") or {}).get("instrumento") or {}
    if previo.get("sha256_arquivo_fisico_worktree_crlf") and previo.get("sha256_blob_git_lf"):
        if previo.get("commit_do_instrumento") != completo:
            raise SystemExit("o commit informado (%s) difere do commit do instrumento no manifesto anterior (%s); use o commit certo ou gere sem --anterior"
                             % (completo, previo.get("commit_do_instrumento")))
        if previo["sha256_blob_git_lf"] != blob:
            raise SystemExit("o blob do instrumento em %s mudou: %s != %s (manifesto anterior)" % (completo, blob, previo["sha256_blob_git_lf"]))
        return completo, dict(previo)
    fisico = sha(teste)
    return completo, {
        "arquivo": teste, "sha256": fisico, "suite": "catalogo_extras_capturas", "opt_in": True,
        "commit_do_instrumento": completo,
        "sha256_arquivo_fisico_worktree_crlf": fisico,
        "sha256_arquivo_fisico_origem": "cópia física do arquivo no worktree desta geração, medida na regeneração (finais de linha como no checkout atual); não é a medição feita na captura original",
        "sha256_blob_git_lf": blob,
        "sha256_blob_git_origem": "conteúdo versionado no commit do instrumento, medido na regeneração com git show",
        "bytes_executados_pelo_renpy": "não medidos durante a execução; a equivalência entre a cópia física e o blob depende da normalização CRLF para LF",
        "sha256_nota": "o campo sha256 acima tem o mesmo valor de sha256_arquivo_fisico_worktree_crlf",
    }


def somente_normal(itens):
    bases = {}
    for c in itens:
        bases.setdefault(c["id"].removesuffix("_maior"), set()).add(c["texto"])
    solos = sorted(b for b, t in bases.items() if t == {"normal"})
    return {"ids": solos,
            "nota": "Estas %s capturas existem só em texto normal; o instrumento não gera a variante `_maior` para elas. As outras %d têm normal e maior. Nenhuma captura maior foi inferida."
                    % ({1: "uma", 2: "duas", 3: "três", 4: "quatro", 5: "cinco"}.get(len(solos), str(len(solos))), len(bases) - len(solos))}


def montar(pasta, commit, branch, destino, anterior, instr):
    pasta = Path(pasta)
    destino = Path(destino)
    destino.mkdir(parents=True, exist_ok=True)
    notas = [json.loads(l) for l in (pasta / "notas.jsonl").read_text(encoding="utf8").splitlines() if l.strip()]
    por_id = {n["id"]: n for n in notas}
    pngs = pasta / "extras" if (pasta / "extras").is_dir() else pasta
    primeiro = {}
    itens = []
    for png in sorted(pngs.glob("*.png")):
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
    so_estado = [n for n in notas if not (pngs / (n["id"] + ".png")).exists()]
    previa_fonte = (anterior or {}).get("fonte") or {}
    manifesto = {
        "descricao": DESCRICAO,
        "fonte": {"head_do_codigo": commit, "branch": branch, "base_main": previa_fonte.get("base_main", BASE_MAIN),
                  "instrumento": instr,
                  "comando": COMANDO, "ambiente": AMBIENTE},
        "total_capturas": len(itens), "capturas_publicadas": sum(1 for i in itens if i["arquivo"]),
        "capturas": itens,
        "estados_sem_imagem": [{"id": n["id"], "familia": n["familia"], "rota": n["rota"], "estado_observado": n["estado"],
                                "fatos": {k: v for k, v in n.items() if k not in ("id", "base", "familia", "rota", "texto_maior", "estado", "tela")}}
                               for n in so_estado],
        "dimensoes": DIMENSOES,
        "somente_texto_normal": somente_normal(itens),
    }
    (destino / "manifest.json").write_text(json.dumps(manifesto, ensure_ascii=False, indent=1), encoding="utf8", newline="\n")
    return manifesto


def comparar(novo, anterior, destino, publicada):
    """Diferenças entre o manifesto gerado e o anterior (e entre os JPEG gerados e os publicados)."""
    dif = [k for k in sorted(set(novo) | set(anterior)) if novo.get(k) != anterior.get(k)]
    jpegs = [c["arquivo"] for c in novo["capturas"] if c.get("arquivo") and
             (not (Path(publicada) / c["arquivo"]).exists() or sha(Path(destino) / c["arquivo"]) != sha(Path(publicada) / c["arquivo"]))]
    return dif, jpegs


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pasta")
    ap.add_argument("commit")
    ap.add_argument("branch")
    ap.add_argument("teste")
    ap.add_argument("--saida")
    ap.add_argument("--anterior")
    ap.add_argument("--comparar", action="store_true")
    a = ap.parse_args()
    aqui = Path(__file__).parent
    destino = Path(a.saida) if a.saida else aqui
    # Preflight: nada é lido da entrada nem gravado antes de todas as validações passarem.
    if a.comparar and (not a.saida or destino.resolve() == aqui.resolve()):
        raise SystemExit("--comparar exige --saida numa pasta diferente da pasta publicada (%s): comparar gravando nela sobrescreveria o que se quer comparar" % aqui)
    entrada = Path(a.pasta)
    pngs = entrada / "extras" if (entrada / "extras").is_dir() else entrada
    if not (entrada / "notas.jsonl").is_file() or not any(pngs.glob("*.png")):
        raise SystemExit("entrada sem notas.jsonl ou sem PNG: " + str(entrada))
    caminho_anterior = Path(a.anterior) if a.anterior else aqui / "manifest.json"
    anterior = json.loads(caminho_anterior.read_text(encoding="utf8")) if caminho_anterior.exists() else None
    if a.comparar and anterior is None:
        raise SystemExit("--comparar precisa de um manifesto anterior")
    commit, instr = instrumento(a.commit, a.teste, anterior)
    manifesto = montar(entrada, commit, a.branch, destino, anterior, instr)
    print(manifesto["total_capturas"], "capturas;", manifesto["capturas_publicadas"], "jpegs;", len(manifesto["estados_sem_imagem"]), "estados sem imagem ->", destino)
    if a.comparar:
        dif, jpegs = comparar(manifesto, anterior, destino, aqui)
        print("chaves diferentes:", dif or "nenhuma", "| JPEG diferentes:", len(jpegs))
        sys.exit(1 if dif or jpegs else 0)


if __name__ == "__main__":
    main()
