"""Valida o elenco e, opcionalmente, compara os áudios prontos em CPU."""

import argparse
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from fala import EMOCOES

PASTA = Path(__file__).resolve().parent
ELENCO = PASTA / "elenco.json"


def le_json(caminho):
    return json.loads(caminho.read_text(encoding="utf-8"))


def grava_json(caminho, dados):
    caminho.write_text(
        json.dumps(dados, ensure_ascii=False, indent=2, allow_nan=False) + "\n",
        encoding="utf-8",
    )


def sha256(caminho):
    return hashlib.sha256(caminho.read_bytes()).hexdigest()


def id_valido(valor):
    return isinstance(valor, str) and re.fullmatch(r"[a-z0-9]+(?:[_-][a-z0-9]+)*", valor)


def texto(valor):
    return isinstance(valor, str) and bool(valor.strip())


def numero(valor):
    return type(valor) in (int, float) and math.isfinite(valor)


def faixa(valor):
    return (isinstance(valor, list) and len(valor) == 2
            and all(numero(n) for n in valor) and 0 < valor[0] <= valor[1])


def campos(dados, regras, prefixo, erros):
    if not isinstance(dados, dict):
        erros.append(f"{prefixo}: falta um objeto.")
        return
    for nome, valida in regras.items():
        if not valida(dados.get(nome)):
            erros.append(f"{prefixo}.{nome}: ausente ou inválido.")


def valida_elenco(dados, pasta):
    erros = []
    campos(dados, {
        "versao": lambda v: type(v) is int and v == 3,
        "motor": lambda v: isinstance(v, dict),
        "medidor": lambda v: isinstance(v, dict),
        "caminhos": lambda v: isinstance(v, dict),
        "tags": lambda v: isinstance(v, dict) and set(v) == {"!", "i", "?", "q", "."},
        "padrao": lambda v: isinstance(v, dict),
        "vozes": lambda v: isinstance(v, dict) and bool(v),
    }, "elenco", erros)
    if erros:
        return erros

    inteiro = lambda v: type(v) is int and v > 0
    fracao = lambda v: numero(v) and 0 <= v <= 1
    campos(dados["motor"], {
        "repositorio": texto,
        "revisao": lambda v: isinstance(v, str) and re.fullmatch(r"[a-f0-9]{40}", v),
        "temperatura": lambda v: numero(v) and v > 0,
        "top_k": inteiro,
        "tentativas": inteiro,
        "rodadas": inteiro,
        "semente_base": lambda v: type(v) is int and 0 <= v < 2**63,
    }, "motor", erros)
    campos(dados["medidor"], dict.fromkeys(
        ("chatterbox", "whisper", "energia"), lambda v: isinstance(v, str) and re.fullmatch(r"[a-f0-9]{40}", v)
    ), "medidor", erros)
    campos(dados["caminhos"], dict.fromkeys(
        ("python_motor", "python_medidor", "cache_hf", "chatterbox_src", "temporarios"), texto
    ), "caminhos", erros)
    campos(dados["padrao"], {
        "palavras_min": fracao,
        "fala_curta_s": lambda v: numero(v) and v > 0,
        "volume_lufs": lambda v: numero(v) and v < 0,
        "telefone_hz": lambda v: faixa(v) and v[0] < v[1] < 22050,
        "margem_semelhanca": fracao,
        "fim_min_semitons": numero,
        "entonacao_min": fracao,
        "animo_min": fracao,
        "grito_palavras": inteiro,
        "abafado_db": numero,
        "ganho_db": numero,
    }, "padrao", erros)
    for tipo, grupo in dados["tags"].items():
        # Só as tags do catálogo oficial, com a emoção sempre presente.
        if not texto(grupo) or grupo.count("<|emotion:{emocao}|>") != 1 or re.sub(
                r"<\|(?:emotion:\{emocao\}|style:shouting|prosody:(?:expressive_high|pitch_high|speed_fast))\|>", "", grupo):
            erros.append(f"tags.{tipo}: grupo ausente ou com tag fora do guia.")

    for quem, voz in dados["vozes"].items():
        if not id_valido(quem):
            erros.append(f"vozes.{quem}: id inválido.")
        campos(voz, {
            "nome": texto,
            "matriz": texto,
            "sha256": lambda v: isinstance(v, str) and re.fullmatch(r"[a-f0-9]{64}", v),
            "texto_matriz": lambda v: texto(v) and "<|" not in v,
            "origem": lambda v: isinstance(v, dict) and texto(v.get("descricao"))
            and (texto(v.get("gravacao_casting")) or (
                texto(v.get("modelo")) and "semente" in v
                and (type(v["semente"]) is int or (v["semente"] is None and texto(v.get("registro"))))
            )),
            "idade_aparente": inteiro,
            "tom_hz": faixa,
            "semelhanca_min": fracao,
            "direcao": texto,
            "emocoes_evitar": lambda v: isinstance(v, list) and set(map(str, v)) <= EMOCOES,
        }, f"vozes.{quem}", erros)
        if not isinstance(voz, dict) or not texto(voz.get("matriz")):
            continue
        if "sem_grito" in voz and not isinstance(voz["sem_grito"], bool):
            erros.append(f"vozes.{quem}.sem_grito: use true ou false.")
        relativo = Path(voz["matriz"])
        matriz = (pasta / relativo).resolve()
        if relativo.anchor or matriz.suffix.lower() != ".flac" or not matriz.is_relative_to(pasta.resolve()):
            erros.append(f"{quem}: matriz deve ser um FLAC relativo à pasta do elenco.")
        elif not matriz.is_file():
            erros.append(f"{quem}: matriz ausente ({relativo}).")
        else:
            with matriz.open("rb") as arquivo:
                if arquivo.read(4) != b"fLaC":
                    erros.append(f"{quem}: matriz sem cabeçalho FLAC.")
            if sha256(matriz) != voz.get("sha256"):
                erros.append(f"{quem}: hash da matriz divergente.")
    return erros


def consistencia(dados, pasta_elenco, pasta, tudo=False):
    """Devolve False quando um áudio pronto está ausente ou não confere com o recibo."""
    if not pasta.is_dir():
        raise ValueError(f"Pasta de áudios ausente: {pasta}")
    grupos = {}
    inteiro = True
    for caminho in sorted(pasta.glob("*.json")):
        recibo = le_json(caminho)
        if not isinstance(recibo, dict) or recibo.get("estado") not in ("pronta", "ouvir"):
            continue
        quem = recibo["quem"]
        if quem not in dados["vozes"]:
            print(f"{caminho.stem}: personagem desconhecido ({quem}).")
            continue
        voz = dados["vozes"][quem]
        audio = caminho.with_suffix(".wav")
        if not audio.is_file() or sha256(audio) != recibo["audio_sha256"]:
            print(f"{caminho.stem}: áudio ausente ou diferente do recibo.")
            inteiro = False
            continue
        if recibo["matriz_sha256"] != voz["sha256"]:
            print(f"{caminho.stem}: gerada com outra matriz.")
        grupos.setdefault(quem, []).append({
            "id": caminho.stem, "arq": str(audio.resolve()),
            "curta": recibo["medidas"]["dur"] < dados["padrao"]["fala_curta_s"],
            "telefone": recibo["entrada"]["telefone"],
        })

    if not grupos:
        print("Nenhum áudio com recibo válido para comparar.")
        return inteiro

    fila = {}
    for quem, falas in grupos.items():
        voz = dados["vozes"][quem]
        fila[quem] = {
            "matriz": str((pasta_elenco / voz["matriz"]).resolve()),
            "falas": falas,
        }
    caminhos = dados["caminhos"]
    raiz = Path(caminhos["temporarios"])
    raiz.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=raiz, prefix="confere-") as temporario:
        entrada, saida = (Path(temporario) / nome for nome in ("fila.json", "medidas.json"))
        grava_json(entrada, {"caminhos": caminhos, "medidor": dados["medidor"], "grupos": fila})
        subprocess.run([caminhos["python_medidor"], "-B", str(PASTA / "mede.py"),
                        "consistencia", str(entrada), str(saida)], check=True)
        medidas = le_json(saida)
    for quem, pares in medidas.items():
        limite = dados["vozes"][quem]["semelhanca_min"]
        print(f"\n{dados['vozes'][quem]['nome']} ({quem})")
        for par in pares:
            aviso = []
            if par["sem"] is None:
                aviso.append("sem medida")
            elif par["sem"] < limite:
                aviso.append("destoa")
            if par["curta"]:
                aviso.append("ouvir: fala curta")
            if par["telefone"]:
                aviso.append("áudio filtrado")
            # Sem --tudo, saem as falas contra a matriz e só os pares com ressalva de semelhança.
            if not tudo and par["a"] != "matriz" and not {"sem medida", "destoa"} & set(aviso):
                continue
            nota = f" ({', '.join(aviso)})" if aviso else ""
            valor = "—" if par["sem"] is None else f"{par['sem']:.3f}"
            print(f"  {par['a']} × {par['b']}: {valor}{nota}")
    return inteiro


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--consistencia", type=Path, metavar="PASTA")
    parser.add_argument("--tudo", action="store_true", help="lista também os pares sem ressalva")
    args = parser.parse_args()
    try:
        dados = le_json(ELENCO)
        erros = valida_elenco(dados, PASTA)
        for erro in erros:
            print(erro, file=sys.stderr)
        if erros:
            return 1
        print(f"Elenco válido. {len(dados['vozes'])} personagem(ns) com matriz e hash conferidos.")
        if args.consistencia is not None:
            return 0 if consistencia(dados, PASTA, args.consistencia, args.tudo) else 1
        return 0
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as erro:
        print(erro, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
