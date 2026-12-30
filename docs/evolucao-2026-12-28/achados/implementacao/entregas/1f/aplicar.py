"""P05 • Na raiz do projeto, rode py -3 -B aplicar.py [--textos-1c lista.json] [--aplicar].

Sem --aplicar, só confere. A lista da 1C substitui textos por ID em memória.
O celular fica com a frente de chat.
"""
import argparse
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path.cwd() / "tools"))
from renpy_text import EMOTE_SAY, cue_text

SINAIS = {
    "exclamacao": ("!", "Surpresa ou entusiasmo."),
    "interrogacao": ("?", "Pergunta em aberto."),
    "reticencias": ("...", "Pausa."),
    "pensamento": ("...", "Reflexão ou lembrança."),
    "lampada": ("!", "Ideia ou descoberta."),
    "rabisco": ("#", "Confusão."),
    "gota": (";", "Sem graça."),
    "tensao": ("|||", "Tensão."),
    "coracao": ("♥", "Carinho."),
}


def ler(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def atualizar_textos(mapa, lista):
    por_id = {m["id"]: m for m in mapa}
    vistos = set()
    for troca in lista["textos"]:
        numero = troca["id"]
        m = por_id.get(numero)
        if (not m or numero in vistos or troca["arquivo"] != m["arquivo"]
                or troca["texto_1f"] != m["texto"] or not troca["texto_1c"].strip()):
            raise ValueError(f'Lista da 1C divergente ou repetida em #{numero}, {troca["arquivo"]}: {troca["texto_1f"]}')
        vistos.add(numero)
        m["texto"] = troca["texto_1c"]


def preparar(mapa, momentos):
    if ([m["id"] for m in mapa] != list(range(1, 93)) or
            [m["id"] for m in mapa if m["canal"] == "celular"] != [89, 90, 91] or
            {m["novo"] for m in mapa} != set(SINAIS)):
        raise ValueError("Esperados os 92 itens da família A, com celular em 89–91.")
    erros = []
    usados = set()
    conferidos = set()
    for m in mapa:
        origem, texto, pessoa = m["arquivo"], m["texto"], m["quem_reage"]
        if m["canal"] == "celular":
            print("Encaixe no chat:", pessoa, m["novo"])
            continue
        try:
            linhas = Path(origem).read_text(encoding="utf-8-sig").splitlines()
        except OSError as exc:
            erros.append(f'#{m["id"]} arquivo indisponível {origem}: {exc.strerror} — {texto}')
            continue
        falas = [(n, f[1]) for n, linha in enumerate(linhas, 1)
                 if (f := EMOTE_SAY.match(linha)) and cue_text(f[2]) == texto]
        registros = [r for r in momentos if r["source"].rsplit(":", 1)[0] == origem
                     and r["text"] == texto]
        if len(falas) != 1 or falas[0][1] != m["falante"]:
            erros.append(f'#{m["id"]} {origem} — esperava uma fala de {m["falante"]}, encontrei {falas}: {texto}')
            continue
        if not registros and m["id"] == 92:
            registro = dict(source="", speaker=m["falante"], character=pessoa, text=texto)
            momentos.append(registro)
        elif (len(registros) == 1 and registros[0]["speaker"] == m["falante"]
              and registros[0]["character"] == pessoa
              and registros[0]["emote"] in (m["antigo"], m["novo"])):
            registro = registros[0]
        else:
            problema = "falta no índice" if not registros else "índice duplicado ou divergente"
            erros.append(f'#{m["id"]} {origem} — {problema}: {texto}')
            continue
        conferidos.add(id(registro))
        registro.update(source=f"{origem}:{falas[0][0]}", emote=m["novo"], reason=m["motivo"], id=m["id"])
        if m.get("ler"):
            registro["ler"] = True
        else:
            registro.pop("ler", None)
        usados.add(registro["source"])
    for r in momentos:
        if id(r) not in conferidos:
            erros.append(f'Sobrou no índice {r["source"]} ({r["character"]}): {r["text"]}')
    if erros or len(usados) != 89 or len(momentos) != 89:
        raise ValueError("\n".join(erros + [f"{len(usados)} falas únicas, {len(momentos)} entradas. Nada gravado."]))


def gravar(alteracoes):
    # Os dois arquivos ficam no mesmo volume. Só publicar após fechar ambos.
    with TemporaryDirectory(dir=next(iter(alteracoes)).parent, prefix=".p05-") as pasta:
        temporarios = {}
        for destino, texto in alteracoes.items():
            tmp = Path(pasta) / destino.name
            tmp.write_text(texto, encoding="utf-8", newline="\n")
            temporarios[destino] = tmp
        anteriores = {}
        for destino in temporarios:
            copia = Path(pasta) / (destino.name + ".anterior")
            copia.write_bytes(destino.read_bytes())
            anteriores[destino] = copia
        trocados = []
        try:
            for destino, tmp in temporarios.items():
                tmp.replace(destino)
                trocados.append(destino)
        except OSError:
            for destino in trocados:
                anteriores[destino].replace(destino)
            raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--aplicar", action="store_true")
    parser.add_argument("--textos-1c", type=Path, metavar="LISTA")
    args = parser.parse_args()
    catalogo = Path("game/data/emotes.json")
    cenas = Path("game/data/emotes_cenas.json")
    conf, dados = ler(catalogo), ler(cenas)
    mapa = ler(Path(__file__).with_name("mapa.json"))
    if args.textos_1c:
        atualizar_textos(mapa, ler(args.textos_1c))
    preparar(mapa, dados["momentos"])
    conf["about"] = "Sinais sem rosto (P05), família A final da R12. PNG RGBA 512 × 512, âncora (256, 488)."
    conf["emotes"] = {k: dict(familia="sinal", glifo=g, uso=u) for k, (g, u) in SINAIS.items()}
    alteracoes = {}
    for destino, conteudo in [(catalogo, conf), (cenas, dados)]:
        novo = json.dumps(conteudo, ensure_ascii=False, indent=1) + "\n"
        if destino.read_text(encoding="utf-8") != novo:
            print("Gravando" if args.aplicar else "Mudaria", destino)
            alteracoes[destino] = novo
    if args.aplicar and alteracoes:
        gravar(alteracoes)
    print("89 cenas e 3 encaixes no chat. Nove sinais.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        sys.exit(str(exc))
