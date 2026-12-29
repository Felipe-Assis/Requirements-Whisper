"""Gera falas usando a matriz fixa de cada personagem."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

from confere import ELENCO, PASTA, grava_json, id_valido, le_json, sha256, texto, valida_elenco


# Aumente quando mudar a escolha, a medição ou a montagem: as falas antigas passam a ser refeitas.
RECEITA = 1


def valida_falas(falas, dados):
    if not isinstance(falas, list):
        raise ValueError("O arquivo de falas deve conter uma lista.")
    ids = set()
    for fala in falas:
        if not isinstance(fala, dict) or not id_valido(fala.get("id")):
            raise ValueError("Cada fala precisa de um id válido.")
        nome = fala["id"]
        if nome in ids:
            raise ValueError(f"{nome}: id repetido.")
        ids.add(nome)
        quem = fala.get("quem")
        if not isinstance(quem, str) or quem not in dados["vozes"]:
            raise ValueError(f"{nome}: personagem desconhecido ({quem}).")
        if type(fala.get("telefone")) is not bool:
            raise ValueError(f"{nome}: telefone deve ser true ou false.")
        trechos = fala.get("trechos")
        if not isinstance(trechos, list) or not trechos:
            raise ValueError(f"{nome}: faltam trechos.")
        for trecho in trechos:
            if not isinstance(trecho, list) or len(trecho) != 3:
                raise ValueError(f"{nome}: use [tipo, emoção, texto] em cada trecho.")
            tipo, emocao, frase = trecho
            if not all(map(texto, trecho)) or tipo not in dados["tipos"]:
                raise ValueError(f"{nome}: tipo, emoção ou texto inválido.")
            if not re.fullmatch(r"[a-z_]+", emocao) or "<|" in frase or not any(map(str.isalnum, frase)):
                raise ValueError(f"{nome}: use emoção simples e texto falado sem marcas.")


def expressao(medida, pergunta):
    fim = medida.get("fim") or 0
    topo = medida.get("topo") or 0
    forca = medida.get("forca") or 0
    return (.02 * max(-3, min(9, topo)) + .03 * max(-3, min(5, forca))
            + (.03 * max(-3, min(5, fim)) if pergunta else 0) + .03 * min(medida["var"], 6))


def escolhe(tomadas, voz, padrao, pergunta):
    aprovadas = []
    for tomada in tomadas:
        medida = tomada.get("medidas")
        motivos = tomada["rejeitada_por"] = []
        if medida is None:
            motivos.append("geração sem áudio completo")
            continue
        curta = medida["dur"] < padrao["fala_curta_s"]
        if medida["igual"] < padrao["palavras_min"]:
            motivos.append("palavras diferentes")
        if not curta and (medida["sem"] is None or medida["sem"] < voz["semelhanca_min"]):
            motivos.append("semelhança abaixo do limite ou indisponível")
        if not (curta and medida["tom"] == 0) and not voz["tom_hz"][0] <= medida["tom"] <= voz["tom_hz"][1]:
            motivos.append("tom fora da faixa ou indisponível")
        if medida.get("fim") is not None and medida["fim"] < padrao["fim_min_semitons"]:
            motivos.append("fim cai além do limite")
        if not motivos:
            aprovadas.append(tomada)
    if not aprovadas:
        return None

    # Primeiro o texto mais fiel; depois, entre essas, as próximas da terceira maior semelhança.
    melhor_texto = max(t["medidas"]["igual"] for t in aprovadas)
    for tomada in aprovadas:
        if tomada["medidas"]["igual"] < melhor_texto - .001:
            tomada["rejeitada_por"].append("há tomada com texto mais fiel")
    aprovadas = [t for t in aprovadas if not t["rejeitada_por"]]
    sem = sorted(t["medidas"]["sem"] for t in aprovadas
                 if t["medidas"]["dur"] >= padrao["fala_curta_s"])
    limite = sem[-3:][0] - padrao["margem_semelhanca"] if sem else 0
    for tomada in aprovadas:
        medida = tomada["medidas"]
        curta = medida["dur"] < padrao["fala_curta_s"]
        if not curta and medida["sem"] < limite:
            tomada["rejeitada_por"].append("abaixo da faixa de semelhança das melhores")
        # Na fala curta, o valor instável de semelhança não entra na nota.
        sem_nota = voz["semelhanca_min"] if curta else medida["sem"]
        tomada["nota"] = sem_nota + .5 * expressao(medida, pergunta) - .08 * abs(medida["ritmo"] - 5)
    return max((t for t in aprovadas if not t["rejeitada_por"]),
               key=lambda t: t["nota"], default=None)


def gerar(arquivo, destino, elenco=ELENCO, motor_script=PASTA / "hig.py", medidor_script=PASTA / "mede.py"):
    dados = le_json(elenco)
    erros = valida_elenco(dados, elenco.parent)
    if erros:
        raise ValueError("\n".join(erros))
    falas = le_json(arquivo)
    valida_falas(falas, dados)
    if any((destino / f"{fala['id']}.json").resolve() == arquivo.resolve() for fala in falas):
        raise ValueError("A pasta de saída faria um recibo sobrescrever o arquivo de falas.")
    destino.mkdir(parents=True, exist_ok=True)
    caminhos, motor, tipos, padrao = (dados[chave] for chave in ("caminhos", "motor", "tipos", "padrao"))
    pendentes = {}
    falhou = False
    for fala in falas:
        nome, quem = fala["id"], fala["quem"]
        voz = dados["vozes"][quem]
        ficha = {"entrada": fala, "motor": motor, "medidor": dados["medidor"], "receita": RECEITA, "versao": dados["versao"], "tipos": tipos, "padrao": padrao,
                 "matriz_sha256": voz["sha256"], "texto_matriz": voz["texto_matriz"],
                 "tom_hz": voz["tom_hz"], "semelhanca_min": voz["semelhanca_min"]}
        canonico = json.dumps(ficha, sort_keys=True, ensure_ascii=False).encode("utf-8")
        chave = hashlib.sha256(canonico).hexdigest()
        recibo, audio = (destino / f"{nome}{ext}" for ext in (".json", ".wav"))
        if recibo.is_file():
            try:
                anterior = le_json(recibo)
            except (OSError, ValueError):
                anterior = None
            if isinstance(anterior, dict) and anterior.get("chave") == chave:
                estado = anterior.get("estado")
                if estado == "revisar" and not audio.exists():
                    print(f"{nome}: pulada (revisar).")
                    falhou = True
                    continue
                if (estado in ("pronta", "ouvir")
                        and audio.is_file() and sha256(audio) == anterior.get("audio_sha256")):
                    print(f"{nome}: pulada.")
                    continue
        trechos = fala["trechos"]
        frase = " ".join(t[2] for t in trechos)
        fila = {"id": nome, "t": " ".join(tipos[t]["marcas"].format(emocao=e) + f for t, e, f in trechos),
                "rt": voz["texto_matriz"], "ref": str((elenco.parent / voz["matriz"]).resolve()),
                "semente": (motor["semente_base"] + int.from_bytes(hashlib.sha256(nome.encode()).digest()[:8], "big"))
                % 2**63, "max": max(420, 14 * len(frase.split()))}
        pendentes[nome] = (ficha, chave, fila, frase)
    if not pendentes:
        return int(falhou)

    raiz = Path(caminhos["temporarios"])
    raiz.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=raiz, prefix="gera-") as temporario:
        pasta = Path(temporario).resolve()
        entrada, saida = pasta / "fila.json", pasta / "medidas.json"
        grava_json(entrada, {"caminhos": caminhos, "motor": motor, "falas": [p[2] for p in pendentes.values()]})
        subprocess.run([caminhos["python_motor"], "-B", str(motor_script), str(entrada), str(pasta)], check=True)
        fila_medidas = []
        for nome, (ficha, _, fila, frase) in pendentes.items():
            for i in range(motor["tentativas"]):
                arq = pasta / f"{nome}-{i}.wav"
                if arq.is_file():
                    fila_medidas.append({"id": arq.stem, "arq": str(arq), "ref": fila["ref"],
                                         "texto": frase, "trechos": ficha["entrada"]["trechos"]})
        medidor = [caminhos["python_medidor"], "-B", str(medidor_script)]
        medidas = {}
        if fila_medidas:
            grava_json(entrada, {"caminhos": caminhos, "medidor": dados["medidor"], "falas": fila_medidas})
            subprocess.run([*medidor, "medir", str(entrada), str(saida)], check=True)
            resultado = le_json(saida)
            medidas = {item["id"]: resultado[item["id"]] for item in fila_medidas}

        publicacao, montagem = [], []
        for nome, (ficha, chave, fila, frase) in pendentes.items():
            fala, quem = ficha["entrada"], ficha["entrada"]["quem"]
            tentativas = [{"tentativa": i, "medidas": medidas.get(f"{nome}-{i}")}
                          for i in range(motor["tentativas"])]
            escolha = escolhe(tentativas, dados["vozes"][quem], padrao, frase.rstrip().endswith("?"))
            recibo = dict(ficha, id=nome, quem=quem, chave=chave, semente=fila["semente"],
                          revisao_modelo=motor["revisao"], tentativas=tentativas)
            if escolha is None:
                falhou = True
                recibo.update(estado="revisar", tentativa=None, medidas=None,
                              motivo="Nenhuma tomada passou pelos limites.")
            else:
                indice, medida = escolha["tentativa"], escolha["medidas"]
                curta = medida["dur"] < padrao["fala_curta_s"]
                recibo.update(estado="ouvir" if curta else "pronta", tentativa=indice, medidas=medida,
                              motivo="Maior nota da tomada equilibrada da rodada 8."
                              + (" Fala curta; conferir o timbre de ouvido." if curta else ""))
                montagem.append({"arq": str(pasta / f"{nome}-{indice}.wav"),
                                 "saida": str(pasta / f"{nome}.final.wav"), **fala})
            publicacao.append(recibo)

        if montagem:
            grava_json(entrada, {"falas": montagem, "padrao": padrao, "ganho_db": tipos["g"]["ganho_db"]})
            subprocess.run([*medidor, "montar", str(entrada)], check=True)
        for recibo in publicacao:
            nome = recibo["id"]
            audio, caminho = destino / f"{nome}.wav", destino / f"{nome}.json"
            if recibo["estado"] == "revisar":
                audio.unlink(missing_ok=True)
            else:
                shutil.copyfile(pasta / f"{nome}.final.wav", audio)
                recibo["audio_sha256"] = sha256(audio)
            grava_json(caminho, recibo)
            print(f"{nome}: {recibo['estado']}.")
    return int(falhou)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("falas", type=Path)
    parser.add_argument("saida", type=Path)
    args = parser.parse_args()
    try:
        return gerar(args.falas, args.saida)
    except (ValueError, OSError, KeyError, subprocess.CalledProcessError) as erro:
        print(erro, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
