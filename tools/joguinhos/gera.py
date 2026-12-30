"""Gera as imagens e os sons dos joguinhos do celular.

  python tools/joguinhos/gera.py [frescobol pombo louca comum] [--chrome <chrome-headless-shell>]

O desenho e o som saem do código dos protótipos aprovados (docs/evolucao-2026-12-28/prototipos/
jogos11.js e celular8.js), aberto num navegador sem janela. Cada <jogo>.js daqui diz que peças
recortar. No jogo nada é desenhado a cada quadro: só se colam estas imagens
(game/scripts/mechanics/joguinhos.rpy). Toda peça tem a origem no centro da imagem, por isso gira
e espelha sem tabela de medidas. "@2" tem o dobro da resolução, e o Ren'Py mostra no tamanho certo.
"""
import argparse
import base64
import io
import json
import re
import struct
import subprocess
import tempfile
import wave
from pathlib import Path

from PIL import Image

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
PROTOTIPOS = RAIZ / "docs" / "evolucao-2026-12-28" / "prototipos"
IMAGENS = RAIZ / "game" / "images" / "evolucao" / "joguinhos"
SONS = RAIZ / "game" / "audio" / "joguinhos"
TAXA = 22050
GANHO = 1.5
# Os nomes que os protótipos guardam para si e que os recortes usam.
EXPOE = {
    "jogos11.js": "window.A={F,PAR,P,rr,cheio,txt,mist,membro,letras,FC,GEN,raquete,cabeca,roupa,pessoa,caramelo,boia,mate,praia,"
                  "bolaF,capaF,desF,desP,capaP,novaT,passoF,passoP,novoF,novoP,preveP,ouveP,PCOR,PENA,pombo,sindico,pao,coisa,peca,seta,"
                  "borrifador,padaria,icone,nota,chiado,toc,sino,arrulho,lado,TOM,ladoCol,eventos,anima,S,regra,escada,V,comeca,"
                  "som:c=>{AC=c;MEXEU=1;SOM=1}};",
    "celular8.js": "window.L={PC,LOU,JG,TR,CR,CO,MS,MT,AZ,peca,luva,predio,mista,ceu,rr,txt,desenha,novoJogo,passo,solta,troca,"
                   "juntaDx,novaTela,parado,nota,tim,caco,campainha,som:c=>{AC=c;SOM=1}};",
}


def navegador():
    achados = sorted((Path.home() / "AppData/Local/ms-playwright").glob("chromium_headless_shell-*/*/*headless*shell*.exe"),
                     key=lambda c: int(re.search(r"shell-(\d+)", str(c)).group(1)))
    if not achados:
        raise SystemExit("Informe --chrome: não achei o chrome-headless-shell do Playwright.")
    return achados[-1]


def prototipo(nome):
    texto = (PROTOTIPOS / nome).read_text(encoding="utf-8")
    corte = texto.rindex("})();")
    return texto[:corte] + EXPOE[nome] + texto[corte:]


def pagina(scripts, pasta):
    """Monta a página com os protótipos e os scripts pedidos e devolve o que ela escreveu."""
    partes = ["window.CORES={};window.proto=()=>{};window.tela=()=>'';window.MOT={};window.SV=()=>'';",
              "{let z=7;Math.random=()=>(z=z*16807%2147483647)/2147483647}"]
    partes += [prototipo(n) for n in EXPOE] + [Path(s).read_text(encoding="utf-8") for s in scripts]
    corpo = "".join("<script>%s</script>" % p.replace("</script", "<\\/script") for p in partes)
    arquivo = Path(pasta) / "pagina.html"
    arquivo.write_text("<!doctype html><meta charset=utf-8><title>...</title><body>" + corpo, encoding="utf-8")
    return arquivo


def abre(chrome, arquivo, perfil):
    dom = subprocess.run([str(chrome), "--headless", "--disable-gpu", "--user-data-dir=" + str(perfil), "--virtual-time-budget=6000000",
                          "--dump-dom", arquivo.as_uri()], capture_output=True, timeout=300).stdout.decode("utf-8")
    if "<title>pronto</title>" not in dom:
        erro = re.search(r"<title>(.*?)</title>", dom, re.S)
        raise SystemExit("A página não terminou: " + (erro.group(1) if erro else "sem resposta"))
    return dom


def grava_som(caminho, canais, dados):
    n = len(dados) // 4
    valores = [max(-1.0, min(1.0, v * GANHO)) for v in struct.unpack("<%df" % n, dados)]
    fim = n
    while fim > canais * 64 and abs(valores[fim - 1]) < .0006:
        fim -= 1
    fim += -fim % canais
    with wave.open(str(caminho), "wb") as w:
        w.setnchannels(canais)
        w.setsampwidth(2)
        w.setframerate(TAXA)
        w.writeframes(struct.pack("<%dh" % fim, *(int(v * 32767) for v in valores[:fim])))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("jogos", nargs="*")
    p.add_argument("--chrome", type=Path)
    a = p.parse_args()
    jogos = a.jogos or sorted(f.stem for f in AQUI.glob("*.js") if f.stem not in ("base", "fim"))
    conta = {}
    for jogo in jogos:
        with tempfile.TemporaryDirectory() as pasta:
            arquivo = pagina([AQUI / "base.js", AQUI / (jogo + ".js"), AQUI / "fim.js"], pasta)
            dom = abre(a.chrome or navegador(), arquivo, Path(pasta) / "perfil")
        destino = IMAGENS / jogo
        destino.mkdir(parents=True, exist_ok=True)
        SONS.mkdir(parents=True, exist_ok=True)
        for velho in list(destino.glob("*.webp")) + list(SONS.glob(jogo + "-*.wav")):
            velho.unlink()
        pecas = re.findall(r'<pre class="im" id="([^"]+)">([^<]+)</pre>', dom)
        for nome, dados in pecas:
            im = Image.open(io.BytesIO(base64.b64decode(dados)))
            opaca = im.convert("RGBA").getchannel("A").getextrema()[0] == 255
            # As cenas inteiras são grandes e opacas: ali a perda não aparece e o arquivo cai a um terço.
            im.convert("RGB" if opaca else "RGBA").save(destino / (nome + "@2.webp"), method=6,
                                                        **({"quality": 92} if im.width * im.height > 400000 else {"lossless": True}))
        sons = re.findall(r'<pre class="som" id="([^"]+)" data-c="(\d)">([^<]+)</pre>', dom)
        for nome, canais, dados in sons:
            grava_som(SONS / ("%s-%s.wav" % (jogo, nome)), int(canais), base64.b64decode(dados))
        conta[jogo] = {"imagens": len(pecas), "sons": len(sons),
                       "bytes": sum(f.stat().st_size for f in list(destino.glob("*")) + list(SONS.glob(jogo + "-*")))}
    print(json.dumps(conta, indent=1))


if __name__ == "__main__":
    main()
