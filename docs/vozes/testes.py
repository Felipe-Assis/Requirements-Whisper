"""Testa o lote com dois subprocessos falsos e a matriz de exemplo."""

import contextlib
import copy
import io
from pathlib import Path
import subprocess
import sys
import tempfile
from unittest.mock import patch

from confere import ELENCO, PASTA, consistencia, grava_json, le_json, sha256, valida_elenco
from fala import para_voz
from gera import entonacao, escolhe, gerar
from mede import intervalos, medir_firme

SCRIPT = Path(__file__).resolve()


def falso(modo, entrada, saida=None):
    dados = le_json(Path(entrada))
    pasta = Path(entrada).parent
    if modo == "motor":
        for fala in dados["falas"]:
            for i in range(dados["motor"]["tentativas"]):
                grava_json(Path(saida) / f"{fala['id']}-{i}.wav", fala)
        grava_json(pasta.parent / "motor.log", dados["falas"])
    elif modo == "medir":
        medidas = {}
        for fala in dados["falas"]:
            id_fala, indice = fala["id"].rsplit("-", 1)
            assert le_json(Path(fala["arq"]))["ref"] == fala["ref"]
            medida = dict(dur=2, tom=185, sem=.91, igual=1, ritmo=5, var=4, fim=1)
            if id_fala == "curta":
                medida.update(dur=.7, sem=.45, tom=0)
            if id_fala == "reprova":
                campo, valor = [("igual", .8), ("sem", .4), ("tom", 310)][int(indice) % 3]
                medida[campo] = valor
            elif indice == "0":
                medida["sem"] = .6 if id_fala != "curta" else .3
            if id_fala == "teimosa":
                # A primeira rodada termina reta; a segunda desce.
                desce = -1 if "rodada-0" in fala["arq"] else -7
                medida["finais"] = [{"sinal": ".", "desce": desce, "pico": 0, "abre": 10}]
            if id_fala == "plana":
                medida["finais"] = [{"sinal": ".", "desce": 1, "pico": 1, "abre": 5}]
            medidas[fala["id"]] = medida
        grava_json(Path(saida), medidas)
    elif modo == "consistencia":
        assert len(dados["grupos"]["doutora_1"]["falas"]) == 2
        grava_json(Path(saida), {"doutora_1": [{"a": "matriz", "b": "curta", "sem": .45,
                                               "curta": True, "telefone": False}]})
    elif modo == "montar":
        for fala in dados["falas"]:
            grava_json(Path(fala["saida"]), {"telefone": fala["telefone"]})


def motor_falso():
    # O mesmo arquivo faz os dois papéis, com o protocolo de cada subprocesso.
    if len(sys.argv) == 3 and sys.argv[1] != "montar":
        falso("motor", *sys.argv[1:])
    else:
        falso(*sys.argv[1:])


def exemplo(nome, quem="doutora_1", telefone=False):
    return {"id": nome, "quem": quem, "telefone": telefone,
            "trechos": [["g", "surprise", "Nossa!"], ["p", "confusion", "Foi assim, né?"]]}


def roda():
    dados = le_json(ELENCO)
    raiz = Path(dados["caminhos"]["temporarios"])
    raiz.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=raiz, prefix="testes-") as nome:
        pasta = Path(nome)
        dados["caminhos"].update(python_motor=sys.executable, python_medidor=sys.executable, temporarios=nome)
        voz = dados["vozes"]["doutora_1"]
        dados["vozes"] = {"doutora_1": voz}
        voz["matriz"] = "matriz.flac"
        matriz = pasta / voz["matriz"]
        matriz.write_bytes((PASTA / "matrizes/doutora_1.flac").read_bytes())
        elenco, entrada, saida = pasta / "elenco.json", pasta / "falas.json", pasta / "saida"
        grava_json(elenco, dados)

        def lote(*falas):
            grava_json(entrada, list(falas))
            with contextlib.redirect_stdout(io.StringIO()):
                return gerar(entrada, saida, elenco, SCRIPT, SCRIPT)

        def recibo(fala):
            return le_json(saida / f"{fala}.json")

        primeira, segunda = exemplo("primeira"), exemplo("segunda", telefone=True)
        assert lote(primeira) == lote(segunda) == 0
        fila = le_json(pasta / "motor.log")
        assert fila[0]["ref"] == str(matriz.resolve())
        assert fila[0]["rt"] == voz["texto_matriz"]
        assert fila[0]["t"].count("<|prosody:expressive_high|>") == 2
        assert recibo("segunda")["tentativa"] == 1
        assert le_json(saida / "segunda.wav")["telefone"]
        print("OK: referência fixa, marcas, escolha e pedido de telefone")

        (pasta / "motor.log").unlink()
        assert lote(segunda) == 0
        assert not (pasta / "motor.log").exists()
        print("OK: fala com o mesmo recibo é pulada")

        hash_antigo = recibo("segunda")["matriz_sha256"]
        outra = pasta / "outra.flac"
        outra.write_bytes(matriz.read_bytes() + b"matriz alternativa usada pelo motor falso")
        voz.update(matriz=outra.name, sha256=sha256(outra))
        grava_json(elenco, dados)
        assert lote(segunda) == 0
        assert le_json(pasta / "motor.log")[0]["ref"] == str(outra.resolve())
        assert recibo("segunda")["matriz_sha256"] != hash_antigo
        print("OK: matriz trocada invalida o recibo")

        revisar = exemplo("reprova")
        assert lote(revisar, exemplo("depois")) == 1
        assert (saida / "depois.wav").is_file() and not (saida / "reprova.wav").exists()
        falha = recibo("reprova")
        assert falha["estado"] == "revisar" and falha["tentativa"] is None
        assert [t["rejeitada_por"] for t in falha["tentativas"][:3]] == [
            ["palavras diferentes"], ["semelhança abaixo do limite ou indisponível"],
            ["tom fora da faixa ou indisponível"],
        ]
        (pasta / "motor.log").unlink()
        assert lote(revisar) == 1 and not (pasta / "motor.log").exists()
        print("OK: reprovação não publica áudio e o lote continua")

        assert lote(exemplo("curta")) == 0
        curta = recibo("curta")
        assert curta["estado"] == "ouvir" and curta["medidas"]["sem"] < voz["semelhanca_min"]
        assert (saida / "curta.wav").is_file()
        print("OK: fala curta fica para ouvir")

        assert lote(exemplo("teimosa")) == 0
        assert recibo("teimosa")["rodada"] == 1 and recibo("teimosa")["estado"] == "pronta"
        assert lote(exemplo("plana")) == 0
        plana = recibo("plana")
        assert plana["estado"] == "ouvir" and len(plana["tentativas"]) == dados["motor"]["rodadas"] * dados["motor"]["tentativas"]
        print("OK: final fraco ganha nova rodada e, se continuar fraco, fica para ouvir")

        natural = dict(exemplo("natural"), trechos=[["n", "neutral", "Olha, o campo, infelizmente, não veio junto."]])
        assert lote(natural) == 0
        assert le_json(pasta / "motor.log")[0]["t"] == "Olha o campo infelizmente não veio junto."
        assert lote(dict(exemplo("duvida"), trechos=[["n", "neutral", "Quem mexeu?"]])) == 0
        assert le_json(pasta / "motor.log")[0]["t"] == "Quem mexeu???" and recibo("duvida")["texto_falado"] == "Quem mexeu?"
        assert recibo("natural")["entrada"]["trechos"][0][2].count(",") == 3
        print("OK: a vírgula fica no texto da tela e sai do texto falado")

        try:
            lote(exemplo("outra", quem="desconhecido"))
        except ValueError as erro:
            assert "personagem desconhecido" in str(erro)
        else:
            raise AssertionError("Personagem desconhecido aceito.")
        print("OK: personagem desconhecido")

        errado = copy.deepcopy(dados)
        errado["vozes"]["doutora_1"]["sha256"] = "0" * 64
        assert any("hash da matriz divergente" in erro for erro in valida_elenco(errado, pasta))
        print("OK: hash de matriz errado")

        amostra = pasta / "amostra"
        amostra.mkdir()
        for nome_fala in ("curta", "segunda"):
            for ext in (".wav", ".json"):
                arq = saida / (nome_fala + ext)
                (amostra / arq.name).write_bytes(arq.read_bytes())
        # Redireciona apenas o comando do medidor, mantendo o subprocesso real.
        executar = subprocess.run

        def medidor_falso(comando, **opcoes):
            comando[2] = str(SCRIPT)
            return executar(comando, **opcoes)

        relatorio = io.StringIO()
        with patch("confere.subprocess.run", side_effect=medidor_falso), contextlib.redirect_stdout(relatorio):
            consistencia(dados, pasta, amostra)
        assert "matriz × curta: 0.450 (destoa, ouvir: fala curta)" in relatorio.getvalue()
        print("OK: relatório de consistência sinaliza fala destoante")

        for arq in amostra.glob("*.wav"):
            arq.unlink()
        with contextlib.redirect_stdout(io.StringIO()):
            assert consistencia(dados, pasta, amostra) is False
        print("OK: áudio que falta faz a conferência falhar")

    medida = dict(dur=2, tom=185, ritmo=5, var=4, fim=1)
    tomadas = [{"tentativa": i, "medidas": dict(medida, sem=sem, igual=igual)}
               for i, (sem, igual) in enumerate([(.88, 1), (.95, .97), (.96, .97), (.97, .97)])]
    assert escolhe(tomadas, dict(voz, tom_hz=[150, 220], semelhanca_min=.87), dados["padrao"])["tentativa"] == 0
    print("OK: a tomada com o texto certo não é descartada pela semelhança das outras")

    sobe = {"sinal": ".", "desce": 1, "pico": 3, "abre": 6}
    cai = {"sinal": ".", "desce": -8, "pico": 0, "abre": 11}
    assert entonacao([cai]) == 1 and entonacao([sobe]) < .2 and entonacao([sobe, cai]) > entonacao([cai, sobe])
    print("OK: a última frase pesa mais e ponto final desce")

    for tela, voz_ in {
        "Não, não troquei de número!": "Não, não troquei de número!",
        "São paciente, consulta, exame e retorno.": "São paciente, consulta, exame e retorno.",
        "Ela só pergunta isso, né?": "Ela só pergunta isso né?",
        "Espera, não.": "Espera, não.",
        "Não troca, não.": "Não troca não.",
        "Os dados, que vazaram, sumiram.": "Os dados, que vazaram, sumiram.",
        "Eu pedi café, pão, suco.": "Eu pedi café, pão, suco.",
        "Custa 4,50, {i}sério{/i}.": "Custa 4,50, sério.",
        "Que bom que você veio, [player_name]!": "Que bom que você veio!",
        "Eu ensaio essa frase no espelho, e na hora sai outra coisa.": "Eu ensaio essa frase no espelho e na hora sai outra coisa.",
        "Eu passei cinco anos no atendimento, e todo dia alguém ligava achando que tinha perdido dinheiro.":
            "Eu passei cinco anos no atendimento. E todo dia alguém ligava achando que tinha perdido dinheiro.",
    }.items():
        assert para_voz(tela) == voz_, (tela, para_voz(tela))
    print("OK: pontuação de fala")

    cortes = intervalos([["f", "x", "a" * 40], ["g", "x", "e" * 1], ["f", "x", "i o"], ["f", "x", "a e i"]],
                        [(0, 69), (71, 100)], 100, 1000)
    assert all(fim > inicio for inicio, fim in cortes)
    print("OK: uma pausa só não esvazia um trecho")

    leituras = iter([{"var": v, "finais": [{"sinal": ".", "desce": d, "pico": 0, "abre": 10}]} for v, d in ((3, -7), (1, 0), (2, -4))])
    with patch("mede.medir_tom", lambda onda, fala: next(leituras)):
        assert medir_firme([0] * 300, {})["var"] == 2
    print("OK: a leitura do meio vale")

    print("16 verificações passaram.")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        motor_falso()
    else:
        roda()
