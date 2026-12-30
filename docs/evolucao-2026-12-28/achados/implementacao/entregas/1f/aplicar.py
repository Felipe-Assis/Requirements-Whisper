"""P05 • Na raiz com tools/renpy_text.py, rode py -3 -B aplicar.py [--aplicar].

Sem a opção, só confere. Se a 1C reescreveu uma fala, confira o sentido e
atualize o texto no mapa antes de repetir. O celular fica com a frente de chat.
"""
import argparse
import json
from pathlib import Path
import sys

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
    return json.loads(path.read_text(encoding="utf-8"))


def preparar(mapa, momentos):
    if ([m["id"] for m in mapa] != list(range(1, 93)) or
            [m["id"] for m in mapa if m["canal"] == "celular"] != [89, 90, 91] or
            {m["novo"] for m in mapa} != set(SINAIS)):
        raise ValueError("Esperados os 92 itens da família A, com celular em 89–91.")
    erros = []
    usados = set()
    for m in mapa:
        origem, texto, pessoa = m["arquivo"], m["texto"], m["quem_reage"]
        if m["canal"] == "celular":
            print("Encaixe no chat:", pessoa, m["novo"])
            continue
        linhas = Path(origem).read_text(encoding="utf-8-sig").splitlines()
        falas = [(n, f[1]) for n, linha in enumerate(linhas, 1)
                 if (f := EMOTE_SAY.match(linha)) and cue_text(f[2]) == texto]
        registros = [r for r in momentos if r["source"].rsplit(":", 1)[0] == origem
                     and r["text"] == texto]
        if len(falas) != 1 or falas[0][1] != m["falante"]:
            erros.append(f'#{m["id"]} {origem} — falas {falas}: {texto}')
            continue
        if not registros and m["id"] == 92:
            registro = dict(source="", speaker=m["falante"], character=pessoa, text=texto)
            momentos.append(registro)
        elif (len(registros) == 1 and registros[0]["speaker"] == m["falante"]
              and registros[0]["character"] == pessoa
              and registros[0]["emote"] in (m["antigo"], m["novo"])):
            registro = registros[0]
        else:
            erros.append(f'#{m["id"]} {origem} — conferir índice: {texto}')
            continue
        registro.update(source=f"{origem}:{falas[0][0]}", emote=m["novo"], reason=m["motivo"])
        if m.get("ler"):
            registro["ler"] = True
        else:
            registro.pop("ler", None)
        usados.add(registro["source"])
    if erros or len(usados) != 89 or len(momentos) != 89:
        raise ValueError("\n".join(erros + [f"{len(usados)} falas únicas, {len(momentos)} entradas. Nada gravado."]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--aplicar", action="store_true")
    args = parser.parse_args()
    catalogo = Path("game/data/emotes.json")
    cenas = Path("game/data/emotes_cenas.json")
    conf, dados = ler(catalogo), ler(cenas)
    preparar(ler(Path(__file__).with_name("mapa.json")), dados["momentos"])
    conf["about"] = "Sinais sem rosto (P05), família A final da R12. PNG RGBA 512 × 512, âncora (256, 488)."
    conf["emotes"] = {k: dict(familia="sinal", glifo=g, uso=u) for k, (g, u) in SINAIS.items()}
    for destino, conteudo in [(catalogo, conf), (cenas, dados)]:
        novo = json.dumps(conteudo, ensure_ascii=False, indent=1) + "\n"
        if destino.read_text(encoding="utf-8") != novo:
            print("Gravando" if args.aplicar else "Mudaria", destino)
            if args.aplicar:
                destino.write_text(novo, encoding="utf-8", newline="\n")
    print("89 cenas e 3 encaixes no chat. Nove sinais.")


if __name__ == "__main__":
    main()
