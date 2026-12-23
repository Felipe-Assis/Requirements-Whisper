"""Gera imagens com o Codex (skill imagegen, ferramenta image_gen embutida) a partir de uma lista de tarefas.

Uso: python gerar_codex.py tarefas.json pasta_staging [paralelo]
Cada tarefa: {"id", "prompt", "refs": [caminhos de imagens de referência], "depends": "id opcional"}
A saída de "depends" entra como PRIMEIRA referência (identidade do personagem, ambiente base).
Opcionais: "modelo_codex" (padrão da sessão), "candidatas" (1), "espacial" (true),
"tamanho" ("1536x1024") e "qualidade" ("alta"). Os dois últimos são pedidos visuais, sem garantia.
A primeira saída, <id>/out.png, alimenta depends. Extras em <id>/candidata-2/out.png etc.
Cada candidata válida é reutilizada na retomada. Compare visualmente antes de publicar.
"""
import json, os, shutil, subprocess, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gerar_codex_util import imagem_da_sessao  # noqa: E402

tarefas = json.load(open(sys.argv[1], encoding="utf-8"))
staging = os.path.abspath(sys.argv[2])
paralelo = int(sys.argv[3]) if len(sys.argv) > 3 else 3
por_id = {t["id"]: t for t in tarefas}
feitos = {}
trava = threading.Lock()

INSTRUCAO = (
    "Use a skill imagegen, exclusivamente a ferramenta embutida image_gen, uma só vez. "
    "Sem API key nem CLI de imagens. Passe o PEDIDO inteiro literalmente como prompt, sem "
    "reescrever, traduzir ou acrescentar detalhes. Use todos os anexos na ordem enviada. "
    "O script recupera o PNG da sessão. Não copie arquivos. Responda apenas com o caminho.\n\n"
)
ESPACIAL = (
    "Em cenas com profundidade, mantenha uma câmera e um horizonte. Cada família de paralelas "
    "em profundidade converge para seu ponto de fuga. Respeite escala e oclusão pela distância. "
    "Objetos apoiados tocam o plano de suporte sem flutuar ou atravessá-lo. A sombra de contato "
    "nasce na base e a projetada segue a superfície no sentido oposto à luz. "
    "Preserve instruções explícitas de fundo transparente ou ausência de sombra."
)


def instrucao(t):
    pedido = [t["prompt"]]
    if t.get("espacial", True):
        pedido.append(ESPACIAL)
    if t.get("tamanho"):
        pedido.append(f"Resolução desejada: {t['tamanho']} px.")
    if t.get("qualidade"):
        pedido.append(f"Qualidade visual desejada: {t['qualidade']}.")
    ordem = "A primeira imagem é a base. " if t.get("depends") else ""
    return INSTRUCAO + ordem + "PEDIDO:\n" + "\n".join(pedido)


def conferir(arquivo, tamanho=None):
    try:
        with Image.open(arquivo, formats=["PNG"]) as im:
            im.load()
            real = f"{im.width}x{im.height}"
    except (OSError, ValueError):
        return None
    if tamanho and real != tamanho:
        return f"{real}, confira (pedido {tamanho})"
    return real


def saida(tid):
    return os.path.join(staging, tid, "out.png")


def gerar(t, pasta, refs):
    arquivo = os.path.join(pasta, "out.png")
    os.makedirs(pasta, exist_ok=True)
    # O prompt vai por stdin ("-") antes dos -i, porque -i aceita vários valores.
    cmd = [shutil.which("codex"), "exec", "--skip-git-repo-check", "-s", "workspace-write", "-C", pasta,
           "-o", os.path.join(pasta, "ultima.txt")]
    if t.get("modelo_codex"):
        cmd += ["-m", t["modelo_codex"]]
    cmd.append("-")
    for r in refs:
        cmd += ["-i", os.path.abspath(r)]
    texto = instrucao(t)
    ambiente = os.environ.copy()
    ambiente.pop("OPENAI_API_KEY", None)
    for tentativa in (1, 2):
        log_path = os.path.join(pasta, f"run{tentativa}.log")
        with open(log_path, "w", encoding="utf-8") as log:
            try:
                subprocess.run(cmd, env=ambiente, input=texto, text=True, encoding="utf-8", stdout=log,
                               stderr=subprocess.STDOUT, timeout=1200)
            except subprocess.TimeoutExpired:
                log.write("\nTIMEOUT\n")
        propria = imagem_da_sessao(log_path)
        medida = propria and conferir(propria, t.get("tamanho"))
        if medida:
            shutil.copyfile(propria, arquivo)
            return f"ok ({medida}, tentativa {tentativa})"
    return "FALHOU"


def rodar(t):
    tid = t["id"]
    pasta = os.path.join(staging, tid)
    refs = list(t.get("refs", []))
    dep = t.get("depends")
    if dep:
        refs.insert(0, saida(dep))
    estados = []
    for i in range(1, t.get("candidatas", 1) + 1):
        destino = pasta if i == 1 else os.path.join(pasta, f"candidata-{i}")
        medida = conferir(os.path.join(destino, "out.png"), t.get("tamanho"))
        if medida:
            estados.append(f"{i}: já existia ({medida})")
            continue
        if dep:
            while dep not in feitos:
                time.sleep(1)
            if not feitos[dep]:
                return tid, f"pulado: dependencia {dep} falhou"
        estados.append(f"{i}: {gerar(t, destino, refs)}")
    return tid, "; ".join(estados)


def tarefa(t):
    tid, status = rodar(t)
    with trava:
        feitos[tid] = bool(conferir(saida(tid)))
        print(time.strftime("%H:%M:%S"), tid, status, flush=True)
    return tid, status


# Bases primeiro, para as dependentes não ocuparem todos os workers esperando.
ordem = sorted(tarefas, key=lambda t: 1 if t.get("depends") else 0)
for t in ordem:
    if type(t.get("candidatas", 1)) is not int or t.get("candidatas", 1) < 1:
        raise ValueError("candidatas deve ser um inteiro positivo")
    if conferir(saida(t["id"])):
        feitos[t["id"]] = True
    dep = t.get("depends")
    # Dependência fora desta lista: vale o arquivo já gerado; sem ele, não há o que esperar.
    if dep and dep not in por_id:
        feitos[dep] = bool(conferir(saida(dep)))
with ThreadPoolExecutor(max_workers=paralelo) as ex:
    resultados = list(ex.map(tarefa, ordem))
falhas = [tid for tid, s in resultados if "FALHOU" in s or "pulado" in s]
print("FIM", len(resultados), "tarefas;", "falhas:", falhas or "nenhuma", flush=True)
