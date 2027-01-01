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
from fala import dirige, para_voz, sinal
from gera import animo, nota_da_frase, entonacao, escolhe, gerar
from mede import intervalos, medir_firme, palavras

SCRIPT = Path(__file__).resolve()
ANIMADA = {"sinal": "!", "topo": 10, "abre": 14, "desce": -5, "ponta": 0, "volume": 3, "energia": .75}
CHAPADA = {"sinal": "!", "topo": 1, "abre": 8, "desce": -8, "ponta": -3, "volume": -1, "energia": .5}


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
            medida = dict(dur=2, tom=185, sem=.91, igual=1, ritmo=5, var=4, fim=1, finais=[ANIMADA])
            if id_fala == "curta":
                medida.update(dur=.7, sem=.45, tom=0)
            if id_fala == "reprova":
                campo, valor = [("igual", .8), ("sem", .4), ("tom", 310)][int(indice) % 3]
                medida[campo] = valor
            elif indice == "0":
                medida["sem"] = .6 if id_fala != "curta" else .3
            if id_fala == "teimosa":
                # A primeira rodada sai chapada; a segunda, animada.
                medida["finais"] = [ANIMADA if "rodada-0" not in fala["arq"] else CHAPADA]
            if id_fala == "plana":
                medida["finais"] = [ANIMADA, ANIMADA, CHAPADA]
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
            "trechos": [["surprise", "Nossa!"], ["confusion", "Foi assim, né?"]]}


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
        tags = dados["tags"]
        assert fila[0]["t"] == (tags["!"].format(emocao="surprise") + "Nossa! "
                                + tags["?"].format(emocao="confusion") + "Foi assim né?")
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

        natural = dict(exemplo("natural"), leitura=True, trechos=[["neutral", "Olha, o campo, infelizmente, não veio junto."]])
        assert lote(natural) == 0
        assert le_json(pasta / "motor.log")[0]["t"] == "Olha o campo infelizmente não veio junto."
        assert recibo("natural")["entrada"]["trechos"][0][1].count(",") == 3
        print("OK: a vírgula fica no texto da tela e sai do texto falado")

        for trechos, motivo in (([["neutral", "Eu conferi duas vezes."]], "toda frase leva emoção"),
                                ([["surprise", "Égua!"], ["neutral", "Caiu."]], "toda frase leva emoção"),
                                ([["alegria", "Oba!"]], "não existe no Higgs"),
                                ([["surprise", "<|sfx:sigh|>Ah!"]], "sem tags"),
                                ([["surprise", "Oi, [player_name]!"]], "não é falado")):
            try:
                lote(dict(exemplo("trava"), trechos=trechos))
            except ValueError as erro:
                assert motivo in str(erro), erro
            else:
                raise AssertionError(f"Passou sem erro: {trechos}")
        print("OK: frase sem emoção não é gerada")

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

    ponto = {"sinal": ".", "topo": 5, "abre": 11, "desce": -8, "ponta": -5, "volume": 0, "energia": .5}
    assert entonacao([ANIMADA]) > .9 and entonacao([CHAPADA]) < .15 and entonacao([ponto]) == 1
    assert animo([ponto, ANIMADA, CHAPADA]) < .15 and animo([ponto]) == 1
    sim_ou_nao = {"sinal": "?", "topo": 6, "abre": 9, "desce": 2, "ponta": 6, "volume": 0, "energia": .6}
    assert entonacao([sim_ou_nao]) > .8 > entonacao([dict(sim_ou_nao, ponta=-3)]) + .4
    print("OK: exclamação pede energia, pergunta de sim ou não pede subida e a frase chapada aparece")

    def tomada(sem, energia):
        medida = {"dur": 2, "tom": 185, "sem": sem, "igual": 1, "ritmo": 5.2, "var": 4, "finais": [dict(CHAPADA, energia=energia, topo=energia * 10)]}
        return {"medidas": medida}

    minimos = dict(dados["padrao"], animo_min=.4, entonacao_min=.4)
    fiel, viva = tomada(.99, .5), tomada(.94, .75)
    assert escolhe([fiel, viva], voz, minimos) is viva and fiel["nota"] and not fiel["rejeitada_por"]
    print("OK: a tomada que passa no mínimo de ânimo vem antes da mais parecida")

    for texto_, tipos_ in {'Ela gritou: "Fogo!"': "!", "Sério?”": "?", 'Ele disse: "Pronto." Ela riu!': ".!",
                           "Foi lindo! [riso]": "!", "[riso] Foi lindo!": "!",
                           "Quem foi que mexeu no sistema inteiro ontem à noite, e por que ninguém avisou a equipe toda?": "q",
                           }.items():
        assert "".join(f["sinal"] for f in dirige([["surprise", texto_]], dados["tags"])) == tipos_, texto_
    assert dirige([["amusement", "Foi lindo! [riso]"]], {"!": ""})[0]["enviado"] == "Foi lindo! <|sfx:laughter|>Haha."
    assert dirige([["amusement", "[riso] ACM fechou."]], {".": ""})[0]["enviado"].endswith("Haha, ACM fechou.")
    print("OK: aspas, riso no fim e pergunta comprida não escondem o sinal")

    assert palavras("Não há erro.") != palavras("Não erro.") and palavras("Haha, ahh, tá.") == palavras("Tá.")
    assert palavras("Vinte reais, às onze e doze, dezoito por cento.") == palavras("R$ 20 às 11h12, 18%.")
    assert palavras("É da Joyce, o CPF, desde 2008, às 18h30.") == palavras("É da Joice, o cê pê éfe, desde dois mil e oito, às dezoito e trinta.")
    assert palavras("Aaah! Pra minha vó! Fica no xis, hummm.") == palavras("Ah! Pra minha avó. Fica no X, hmm...")
    assert palavras("Nãão, é goool!") == palavras("Não, é gol.") and palavras("É gol.") != palavras("É Gu.")
    assert palavras("Minha vó.") != palavras("Meu avô.")
    assert palavras("1999 e 1.200") == palavras("mil novecentos e noventa e nove e mil e duzentos")
    print("OK: o riso sai da comparação, e a palavra 'há' fica")

    dirigidas = dirige([["surprise", "Eu avisei! Caiu."], ["neutral", "Me empresta. Vai."],
                        ["amusement", "[riso] Mas foi lindo."], ["sadness", "[pausa] Enfim."]], {k: "<" + k + "{emocao}>" for k in "!?q."})
    assert [f["enviado"] for f in dirigidas] == [
        "<!surprise>Eu avisei!", "<.surprise>Caiu.", "Me empresta.", "Vai.",
        "<.amusement><|sfx:laughter|>Haha, mas foi lindo.", "<|prosody:pause|> <.sadness>Enfim."]
    assert [f["texto"] for f in dirigidas[-2:]] == ["Mas foi lindo.", "Enfim."]
    intima = dirige([["amusement", "[baixo]Olha a hora aqui! Foi você?"]], dados["tags"])
    assert [f["sinal"] for f in intima] == ["i", "?"] and "shouting" not in intima[0]["enviado"] and "[" not in intima[0]["enviado"]
    quieta = {"sinal": "i", "topo": 7, "abre": 9, "desce": -4, "ponta": 0, "volume": -2, "energia": .4}
    assert nota_da_frase(quieta) > .8 > nota_da_frase(dict(quieta, topo=1, abre=3))
    print("OK: a exclamação íntima não grita nem é cobrada por volume")
    gritos = dirige([["enthusiasm", "Fechado!! Falamos quinta!!"], ["amusement", "Fundo de investimento não dorme!!"]], dados["tags"])
    assert ["shouting" in f["enviado"] for f in gritos] == [True, False, False] and gritos[2]["enviado"].endswith("dorme!!")
    print("OK: um grito por fala, só em frase curta, e as exclamações a mais ficam")
    print("OK: um grupo de tags no começo de cada frase, e a neutra vai sem tag")

    for pergunta, tipo in {"Quem mexeu?": "q", "E em quanto tempo?": "q", "Se der errado, quem é que decide voltar?": "q",
                           "É um jogo de louça?": "?", "Você sabe quando ele volta?": "?", "E a minha, volta quando?": "?",
                           "Vai registrar o backup?!": "?", "Nossa!": "!"}.items():
        assert sinal(pergunta) == tipo, pergunta
    print("OK: os dois tipos de pergunta")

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

    cortes = intervalos(["a" * 40, "e", "i o", "a e i"],
                        [(0, 69), (71, 100)], 100, 1000)
    assert all(fim > inicio for inicio, fim in cortes)
    print("OK: uma pausa só não esvazia um trecho")

    leituras = iter([{"var": v, "finais": [dict(ponto, desce=d)]} for v, d in ((3, -7), (1, 0), (2, -4))])
    with patch("mede.medir_tom", lambda onda, fala: next(leituras)):
        assert medir_firme([0] * 300, {})["var"] == 2
    print("OK: a leitura do meio vale")

    print("23 verificações passaram.")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        motor_falso()
    else:
        roda()
