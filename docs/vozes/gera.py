"""Gera falas usando a matriz fixa de cada personagem."""

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from fala import EMOCOES, NEUTRA, dirige, frases, limpa, sem_marcas, sinal
from confere import ELENCO, PASTA, grava_json, id_valido, le_json, sha256, texto, valida_elenco


# Aumente quando mudar a escolha, a medição ou a montagem: as falas antigas passam a ser refeitas.
RECEITA = 4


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
        evitar = dados["vozes"][quem]["emocoes_evitar"]
        # Trava contra a regressão de 31/12: a entrevista da Bia foi quase toda sem emoção e soou robotizada.
        if any(isinstance(t, list) and t and t[0] == NEUTRA for t in trechos) and fala.get("leitura") is not True:
            raise ValueError(f"{nome}: toda frase leva emoção. Só quem lê um texto em voz alta usa neutral, com \"leitura\": true.")
        for trecho in trechos:
            if not isinstance(trecho, list) or len(trecho) != 2 or not all(map(texto, trecho)):
                raise ValueError(f"{nome}: use [emoção, texto] em cada trecho.")
            emocao, falado = trecho
            if emocao != NEUTRA and emocao not in EMOCOES:
                raise ValueError(f"{nome}: a emoção {emocao} não existe no Higgs.")
            if emocao in evitar:
                raise ValueError(f"{nome}: {emocao} leva a voz de {quem} para longe dela.")
            if "<|" in falado or not frases(sem_marcas(limpa(falado))):
                raise ValueError(f"{nome}: escreva só o texto falado, sem tags.")
            if "[" in sem_marcas(falado):
                raise ValueError(f"{nome}: só existem [riso], [suspiro], [pausa] e [baixo]; o nome de quem joga não é falado.")
            # Trava contra a regressão da rodada 10: sem emoção, exclamação e pergunta saem monótonas.
            if emocao == NEUTRA and any(sinal(f) != "." for f in frases(limpa(falado))):
                raise ValueError(f'{nome}: frase com "!" ou "?" precisa de uma emoção.')


def limita(valor):
    return max(0, min(1, valor))


def nota_da_frase(f):
    """De 0 a 1. Exclamação precisa de energia, pico e volume; pergunta de sim ou não sobe no fim;
    pergunta com "quem", "quando" ou "por que" começa alta; ponto final desce."""
    energia = limita((f.get("energia", .6) - .45) / .3)
    topo = limita((f["topo"] - 2) / 7)
    if f["sinal"] == "!":
        return .4 * energia + .35 * topo + .25 * limita((f["volume"] + 1) / 4)
    if f["sinal"] == "i":                      # dita baixo: vale a melodia, não o volume
        return .5 * topo + .5 * limita((f["abre"] - 3) / 6)
    if f["sinal"] == "?":
        return .3 * energia + .7 * limita(f["ponta"] / 6)
    if f["sinal"] == "q":
        return .4 * energia + .6 * topo
    return .6 * limita((-f["desce"] - 2) / 5) + .4 * limita((f["abre"] - 5) / 5)


def entonacao(finais):
    """Média das frases. Exclamação e pergunta valem o dobro: foi delas que o dono sentiu falta."""
    if not finais:
        return None
    pesos = [1 if f["sinal"] == "." else 2 for f in finais]
    return round(sum(p * nota_da_frase(f) for p, f in zip(pesos, finais)) / sum(pesos), 3)


def animo(finais):
    """A exclamação ou pergunta mais fraca da fala. Uma frase chapada não se esconde na média."""
    return min((round(nota_da_frase(f), 3) for f in finais or [] if f["sinal"] != "."), default=1)


def escolhe(tomadas, voz, padrao):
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
        if medida.get("abafado", 0) > padrao["abafado_db"]:
            motivos.append("som abafado")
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
        tomada["entonacao"] = entonacao(medida.get("finais"))
        tomada["animo"] = animo(medida.get("finais"))
        # Na fala curta, o valor instável de semelhança não entra na nota.
        sem_nota = voz["semelhanca_min"] if curta else medida["sem"]
        tomada["nota"] = (sem_nota + .015 * min(medida["var"], 6) + .3 * (tomada["entonacao"] or 0)
                          + .15 * tomada["animo"]
                          - .08 * abs(medida["ritmo"] - voz.get("ritmo", 5.2))
                          - .1 * max(0, (medida.get("pausa") or 0) - .5))
    # Quem passa nos mínimos de ânimo vem antes; a nota desempata.
    return max((t for t in aprovadas if not t["rejeitada_por"]),
               key=lambda t: (termina_bem(t, padrao), t["nota"]), default=None)


def termina_bem(escolha, padrao):
    return (escolha is not None and (escolha["entonacao"] or 0) >= padrao["entonacao_min"]
            and escolha["animo"] >= padrao["animo_min"])


def dirige_fala(fala, dados):
    voz = dados["vozes"][fala["quem"]]
    return dirige(fala["trechos"], dados["tags"], sem_grito=voz.get("sem_grito", False))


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
    caminhos, motor, padrao = (dados[chave] for chave in ("caminhos", "motor", "padrao"))
    pendentes = {}
    falhou = False
    for fala in falas:
        nome, quem = fala["id"], fala["quem"]
        voz = dados["vozes"][quem]
        dirigidas = dirige_fala(fala, dados)
        partes = [{"texto": f["texto"], "sinal": f["sinal"],
                   "forte": f["sinal"] == "!" and len(f["texto"].split()) <= padrao["grito_palavras"]} for f in dirigidas]
        ficha = {"entrada": fala, "enviado": " ".join(f["enviado"] for f in dirigidas), "partes": partes, "ritmo": voz.get("ritmo"),
                 "motor": motor, "medidor": dados["medidor"], "receita": RECEITA, "versao": dados["versao"], "padrao": padrao,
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
        frase = " ".join(f["texto"] for f in dirigidas)
        fila = {"id": nome, "t": ficha["enviado"],
                "rt": voz["texto_matriz"], "ref": str((elenco.parent / voz["matriz"]).resolve()),
                "semente": (motor["semente_base"] + int.from_bytes(hashlib.sha256(nome.encode()).digest()[:8], "big"))
                % 2**63, "max": max(420, 14 * len(frase.split()))}
        pendentes[nome] = (ficha, chave, fila, frase, partes)
    if not pendentes:
        return int(falhou)

    raiz = Path(caminhos["temporarios"])
    raiz.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=raiz, prefix="gera-") as temporario:
        pasta = Path(temporario).resolve()
        entrada, saida = pasta / "fila.json", pasta / "medidas.json"
        medidor = [caminhos["python_medidor"], "-B", str(medidor_script)]
        tentativas, escolhas = {nome: [] for nome in pendentes}, {}
        for rodada in range(motor["rodadas"]):
            # Só volta para a fila quem ainda não tem tomada boa. Cada rodada usa outra semente.
            faltam = [nome for nome in pendentes if not termina_bem(escolhas.get(nome), padrao)]
            if not faltam:
                break
            lote = pasta / f"rodada-{rodada}"
            lote.mkdir()
            filas = [dict(pendentes[nome][2], semente=pendentes[nome][2]["semente"] + rodada) for nome in faltam]
            grava_json(entrada, {"caminhos": caminhos, "motor": motor, "falas": filas})
            subprocess.run([caminhos["python_motor"], "-B", str(motor_script), str(entrada), str(lote)], check=True)
            fila_medidas = []
            for nome in faltam:
                _, _, fila, frase, partes = pendentes[nome]
                for i in range(motor["tentativas"]):
                    arq = lote / f"{nome}-{i}.wav"
                    if arq.is_file():
                        fila_medidas.append({"id": arq.stem, "arq": str(arq), "ref": fila["ref"],
                                             "texto": frase, "frases": partes})
            medidas = {}
            if fila_medidas:
                grava_json(entrada, {"caminhos": caminhos, "medidor": dados["medidor"], "falas": fila_medidas})
                subprocess.run([*medidor, "medir", str(entrada), str(saida)], check=True)
                medidas = le_json(saida)
            for nome in faltam:
                tentativas[nome] += [{"rodada": rodada, "tentativa": i, "medidas": medidas.get(f"{nome}-{i}")}
                                     for i in range(motor["tentativas"])]
                escolhas[nome] = escolhe(tentativas[nome], dados["vozes"][pendentes[nome][0]["entrada"]["quem"]], padrao)

        publicacao, montagem = [], []
        for nome, (ficha, chave, fila, frase, partes) in pendentes.items():
            fala, quem = ficha["entrada"], ficha["entrada"]["quem"]
            escolha = escolhas[nome]
            recibo = dict(ficha, id=nome, quem=quem, chave=chave, semente=fila["semente"],
                          revisao_modelo=motor["revisao"], tentativas=tentativas[nome], texto_falado=frase)
            if escolha is None:
                falhou = True
                recibo.update(estado="revisar", rodada=None, tentativa=None, medidas=None,
                              motivo="Nenhuma tomada passou pelos limites.")
            else:
                indice, medida = escolha["tentativa"], escolha["medidas"]
                curta = medida["dur"] < padrao["fala_curta_s"]
                fraca = not termina_bem(escolha, padrao) or medida.get("sem_medida", False)
                recibo.update(estado="ouvir" if curta or fraca else "pronta", rodada=escolha["rodada"],
                              tentativa=indice, medidas=medida, entonacao=escolha["entonacao"], animo=escolha["animo"],
                              motivo="Maior nota de timbre, entonação e ritmo."
                              + (" Fala curta; conferir o timbre de ouvido." if curta else "")
                              + (" Exclamação, pergunta ou final fraco; conferir de ouvido." if fraca else ""))
                montagem.append({"arq": str(pasta / f"rodada-{escolha['rodada']}" / f"{nome}-{indice}.wav"),
                                 "saida": str(pasta / f"{nome}.final.wav"),
                                 "frases": partes, "telefone": fala["telefone"]})
            publicacao.append(recibo)

        if montagem:
            grava_json(entrada, {"falas": montagem, "padrao": padrao, "ganho_db": padrao["ganho_db"]})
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
