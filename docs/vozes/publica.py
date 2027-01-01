"""publica.py <pasta das gravações> [--grava]: leva as gravações para game/audio/voz, em OGG.

Confere cada fala do jogo (game/data/voz_cena.json) e cada áudio do Papo com o recibo. Só entra a que está pronta ou para ouvir,
foi gravada com a direção que está no lote e com a matriz que está no elenco. Sem --grava, só mostra a conta. Um OGG mais novo que a gravação fica como está.
"""

from collections import Counter
import json
from pathlib import Path
import sys

import soundfile as sf

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools import voz_cena  # noqa: E402

PASTA = Path(__file__).resolve().parent
JOGO = PASTA.parents[1] / "game"
QUALIDADE = 0.4  # compressão do Vorbis no libsndfile, de 0 (maior) a 1 (menor)


def le(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def situacao(ident, voz, falas, elenco, origem):
    recibo, wav = origem / f"{ident}.json", origem / f"{ident}.wav"
    if ident not in falas:
        return "sem lote"
    if not recibo.is_file():
        return "falta gravar"
    r = le(recibo)
    if r["estado"] == "revisar" or not wav.is_file():
        return "revisar"
    if r["entrada"] != falas[ident] or r["matriz_sha256"] != elenco[voz["quem"]]["sha256"]:
        return "gravada com outro texto ou outra matriz"
    return r["estado"]


def main():
    origem, grava = Path(sys.argv[1]), "--grava" in sys.argv
    falas = {f["id"]: f for p in (PASTA / "lotes").glob("*.json") for f in le(p)}
    elenco, vozes = le(PASTA / "elenco.json")["vozes"], le(JOGO / "data/voz_cena.json")
    # Os áudios do Papo têm o caminho no roteiro, e não no voz_cena.json.
    vozes.update({i: {"quem": f.locutor, "arquivo": f"audio/voz/{f.locutor}/{i}.ogg"} for i, (_, f) in voz_cena.papo().items()})
    conta, problemas, segundos = Counter(), [], 0
    for ident, voz in vozes.items():
        s = situacao(ident, voz, falas, elenco, origem)
        conta[s] += 1
        if s not in ("pronta", "ouvir"):
            if s not in ("falta gravar", "sem lote"):
                problemas.append(f"{ident}: {s}")
            continue
        som, taxa = sf.read(origem / f"{ident}.wav")
        segundos += len(som) / taxa
        destino = JOGO / voz["arquivo"]
        # Regravar um OGG igual muda os bytes e enche o repositório.
        if grava and not (destino.is_file() and destino.stat().st_mtime >= (origem / f"{ident}.wav").stat().st_mtime):
            destino.parent.mkdir(parents=True, exist_ok=True)
            # Em blocos: no Windows, o libsndfile estoura a pilha com um OGG longo escrito de uma vez.
            with sf.SoundFile(destino, "w", taxa, 1, format="OGG", subtype="VORBIS", compression_level=QUALIDADE) as saida:
                for i in range(0, len(som), 8192):
                    saida.write(som[i:i + 8192])
    print("\n".join(problemas))
    print(dict(conta), f"{segundos / 60:.1f} min")
    if grava:
        arquivos = list((JOGO / "audio/voz").rglob("*.ogg"))
        print(len(arquivos), "arquivos,", round(sum(a.stat().st_size for a in arquivos) / 1e6, 1), "MB")
        usados = {(JOGO / v["arquivo"]).resolve() for v in vozes.values()}
        print("sem uso no jogo:", [a.name for a in arquivos if a.resolve() not in usados])


if __name__ == "__main__":
    main()
