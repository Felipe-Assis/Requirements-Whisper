"""Mede e monta áudios no Python do chatterbox, com os modelos do cache local."""

from concurrent.futures import ProcessPoolExecutor
from itertools import combinations
import math
import os
from pathlib import Path
import re
import sys
import unicodedata
from difflib import SequenceMatcher

from confere import grava_json, le_json
from gera import entonacao

TAXA_MEDIDA = 16000
PASSO = 320
TAXA_FINAL = 44100
EQUIVALENCIAS = {
    "está": "tá", "estava": "tava", "estou": "tô", "para": "pra", "vpn": "vê pê ene",
    "grana go": "granago", "11h10": "onze e dez", "11h12": "onze e doze",
    "pra os": "pros", "pra o": "pro", "pra as": "pras",
    # Nomes que o Whisper escreve de outro jeito.
    "joyce": "joice", "matheus": "mateus", "thainá": "tainá", "neuza": "neusa", "cumprido": "comprido", "cauã": "kauã", "dayana": "daiana", "daiâna": "daiana", "back-end": "backend",
    "raiane": "rayane", "rayanne": "rayane", "byebyefumo": "bye bye fumo", "baibai fumo": "bye bye fumo",
    "edison": "edson",
    # Sons iguais que ele grafa de outro jeito. O r final não se ouve na fala do Rio.
    "avó": "vó", "estar": "tá", "x": "xis", "samuka": "samuca", "oh": "ó", "a tira": "atira", "dá a outra": "dá outra", "du-vi-do": "duvido",
    "hã": "hum", "ahn": "hum", "hm": "hum",
    "sair": "saí", "conseguir": "consegui", "porquê": "por quê", "cesta": "sexta",
    # Siglas: o pedido leva as letras por extenso.
    "cpf": "cê pê éfe", "cto": "cê tê ó", "ceo": "ci í ôu", "cab": "cê á bê", "api": "á pê í", "sgc": "ésse gê cê",
    "mvp": "eme vê pê", "ti": "tê í", "ia": "í á", "qa": "quiú ei", "pr": "pê érre", "pdf": "pê dê éfe", "12º": "décimo segundo",
}
UNIDADES = ("zero um dois três quatro cinco seis sete oito nove dez onze doze treze catorze quinze "
            "dezesseis dezessete dezoito dezenove").split()
DEZENAS = "vinte trinta quarenta cinquenta sessenta setenta oitenta noventa".split()


def por_extenso(numero):
    """O Whisper devolve algarismo; a fala tem a palavra. Até 9999, para caberem os anos."""
    n = int(numero)
    if n >= 1000:
        resto = n % 1000
        # "mil novecentos e noventa e nove", mas "dois mil e oito" e "dois mil e duzentos".
        liga = " e " if resto < 100 or resto % 100 == 0 else " "
        return ("mil" if n < 2000 else f"{UNIDADES[n // 1000]} mil") + (liga + por_extenso(resto) if resto else "")
    if n < 20:
        return UNIDADES[n]
    if n < 100:
        return DEZENAS[n // 10 - 2] + (f" e {UNIDADES[n % 10]}" if n % 10 else "")
    centenas = "cento duzentos trezentos quatrocentos quinhentos seiscentos setecentos oitocentos novecentos".split()
    return "cem" if n == 100 else centenas[n // 100 - 1] + (f" e {por_extenso(n % 100)}" if n % 100 else "")


def palavras(frase):
    frase = frase.lower()
    # "Aaah", "nãão" e "goool" chegam do Whisper sem o alongado; "hummm" e "hmm" são o mesmo som.
    frase = re.sub(r"([aeiouáéíóúâêôãõàmh])\1+", r"\1", frase)
    for original, equivalente in EQUIVALENCIAS.items():
        frase = re.sub(r"(?<!\w)" + re.escape(original) + r"(?!\w)", equivalente, frase)
    frase = re.sub(r"r\$ ?(\d+)", r"\1 reais", frase).replace("%", " por cento")
    frase = re.sub(r"\b(\d{1,2})(?:h|:)(\d{2})\b", r"\1 e \2", frase)
    frase = re.sub(r"\b\d{1,4}\b", lambda m: por_extenso(m[0]), re.sub(r"\b(\d)\.(\d{3})\b", r"\1\2", frase))
    # O riso e o suspiro das tags não estão na tela; saem dos dois lados da comparação. "Há" fica.
    frase = re.sub(r"\b(?:a?(?:ha)+h*|ah+)\b", " ", frase)
    sem_acentos = "".join(c for c in unicodedata.normalize("NFD", frase)
                         if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+", sem_acentos)


def silabas(frase):
    return len(re.findall(r"[aeiouáéíóúâêôãõàü]+", frase.lower()))


def intervalos(textos, silencio, comprimento, taxa):
    """Onde começa e termina cada frase. Escolhe as pausas que deixam as frases com ritmo parecido."""
    pesos = [max(1, silabas(texto)) for texto in textos]
    cabe = comprimento / sum(pesos)
    pausas = [((a[1] + b[0]) / 2, (b[0] - a[1]) / taxa) for a, b in zip(silencio, silencio[1:])]

    def custo(escolha):
        pontos = [0, *(p for p, _ in escolha), comprimento]
        trechos = list(zip(pontos, pontos[1:], pesos))
        # Um respiro no fim não é uma frase: cada uma precisa de fala que caiba nas suas sílabas.
        if any(sum(max(0, min(b, y) - max(a, x)) for x, y in silencio) < .08 * peso * taxa for a, b, peso in trechos):
            return math.inf
        ritmos = [abs(math.log((b - a) / peso / cabe)) for a, b, peso in trechos]
        # Exclamação curta sai bem mais lenta que o resto, então a pausa mais longa também conta.
        return sum(ritmos) - 2 * sum(duracao for _, duracao in escolha)

    falta = len(pesos) - 1
    if len(pausas) >= falta:
        maiores = sorted(sorted(pausas, key=lambda p: -p[1])[:max(10, falta)])
        cortes = [int(p) for p, _ in min(combinations(maiores, falta), key=custo)]
    else:
        # Frases emendadas: divide pelo número de sílabas.
        cortes = [int(sum(pesos[:i]) * cabe) for i in range(1, len(pesos))]
    cortes = [0, *cortes, comprimento]
    return list(zip(cortes, cortes[1:]))


def desenho(semitons, volume, inicio, fim, sinal):
    """O que a voz faz numa frase, a partir do tom médio e do volume da fala. Quadros de 20 ms."""
    import numpy as np

    trecho = semitons[inicio:fim]
    com_voz = trecho[np.isfinite(trecho)]
    if len(com_voz) < 5:
        return None
    alto, baixo = np.percentile(com_voz, [95, 5])
    return {"sinal": sinal, "topo": round(float(alto), 1), "abre": round(float(alto - baixo), 1),
            "desce": round(float(np.min(com_voz[-12:])), 1),
            "ponta": round(float(np.percentile(com_voz[-15:], 90)), 1),
            "volume": round(float(np.percentile(volume[inicio:fim], 95) - np.percentile(volume, 95)), 1)}


def cache_modelo(caminhos, nome, revisao, arquivo):
    local = Path(caminhos["cache_hf"]) / "hub" / f"models--{nome.replace('/', '--')}" / "snapshots" / revisao
    if not (local / arquivo).is_file():
        raise ValueError(f"{nome}: a revisão {revisao} não está no cache local.")
    return local


def codificador(caminhos, revisoes):
    import numpy as np
    import torch
    from safetensors.torch import load_file

    sys.path.insert(0, caminhos["chatterbox_src"])
    from chatterbox.models.voice_encoder import VoiceEncoder

    local = cache_modelo(caminhos, "ResembleAI/chatterbox", revisoes["chatterbox"], "ve.safetensors")
    encoder = VoiceEncoder()
    encoder.load_state_dict(load_file(str(local / "ve.safetensors"), device="cpu"))
    encoder.to("cpu").eval()

    @torch.inference_mode()
    def vetor(onda):
        if not len(onda) or not np.any(onda):
            return None
        emb = encoder.embeds_from_wavs([onda], sample_rate=TAXA_MEDIDA, as_spk=True)
        norma = np.linalg.norm(emb)
        return emb / norma if norma and np.isfinite(norma) else None

    return vetor


def medidor_de_energia(caminhos, revisoes):
    """Energia da voz, de 0 a 1, por um modelo treinado em fala real. Concordou com os votos do dono; ver README."""
    import numpy as np
    import torch
    from safetensors.torch import load_file
    from transformers import Wav2Vec2Config
    from transformers.models.wav2vec2.modeling_wav2vec2 import Wav2Vec2Model

    local = cache_modelo(caminhos, "audeering/wav2vec2-large-robust-12-ft-emotion-msp-dim",
                         revisoes["energia"], "model.safetensors")
    config = Wav2Vec2Config.from_pretrained(local)
    dispositivo = "cuda" if torch.cuda.is_available() else "cpu"
    base = Wav2Vec2Model(config)
    pesos = {n.replace("weight_g", "parametrizations.weight.original0")
             .replace("weight_v", "parametrizations.weight.original1"): v
             for n, v in load_file(str(local / "model.safetensors")).items()}
    prefixo = "wav2vec2."
    base.load_state_dict({n[len(prefixo):]: v for n, v in pesos.items() if n.startswith(prefixo)})
    base.to(dispositivo).eval()
    pesos = {n: v.to(dispositivo) for n, v in pesos.items() if n.startswith("classifier.")}
    linear = torch.nn.functional.linear

    @torch.inference_mode()
    def energia(onda):
        onda = np.pad(onda, (0, max(0, TAXA_MEDIDA // 4 - len(onda))))
        onda = (onda - onda.mean()) / (onda.std() + 1e-7)
        x = base(torch.tensor(onda[None], dtype=torch.float32, device=dispositivo))[0].mean(1)
        x = torch.tanh(linear(x, pesos["classifier.dense.weight"], pesos["classifier.dense.bias"]))
        return round(float(linear(x, pesos["classifier.out_proj.weight"], pesos["classifier.out_proj.bias"])[0, 0]), 3)

    return energia


def semelhanca(a, b):
    return round(float(a @ b), 3) if a is not None and b is not None else None


def le_para_medir(caminho):
    import librosa

    onda, _ = librosa.load(caminho, sr=TAXA_MEDIDA)
    return librosa.effects.trim(onda, top_db=40)[0]


def medir_tom(onda, fala):
    import librosa
    import numpy as np

    dur = len(onda) / TAXA_MEDIDA
    medida = {"dur": dur, "tom": 0, "var": 0, "ritmo": silabas(fala["texto"]) / dur if dur else 0}
    if not len(onda) or not np.any(onda):
        return medida
    partes = librosa.effects.split(onda, top_db=35)
    # Um trecho de fala por vez: no áudio inteiro, o detector às vezes perde uma frase toda.
    tom = np.full(len(onda) // PASSO + 1, np.nan)
    for a, b in partes:
        if b - a >= 4 * PASSO:
            a -= a % PASSO
            lido, _, _ = librosa.pyin(onda[a:b], fmin=75, fmax=520, sr=TAXA_MEDIDA, hop_length=PASSO)
            tom[a // PASSO:a // PASSO + len(lido)] = lido[:len(tom) - a // PASSO]
    frequencias = tom[np.isfinite(tom)]
    if len(frequencias) < 8:
        return medida
    mediana = np.median(frequencias)
    medida.update(tom=round(float(mediana)), var=round(float(np.std(12 * np.log2(frequencias / mediana))), 1))
    medida["ritmo"] = round(medida["ritmo"], 1)
    medida["pausa"] = round(max((b[0] - a[1] for a, b in zip(partes, partes[1:])), default=0) / TAXA_MEDIDA, 2)
    ultimo = tom[-23:]
    ultimo = ultimo[np.isfinite(ultimo)]
    if len(ultimo):
        medida["fim"] = round(float(12 * np.log2(np.max(ultimo) / mediana)), 1)
    semitons = np.where(np.isfinite(tom), 12 * np.log2(np.where(np.isfinite(tom), tom, 1) / mediana), np.nan)
    volume = 20 * np.log10(librosa.feature.rms(y=onda, hop_length=PASSO)[0] + 1e-6)
    limites = intervalos([f["texto"] for f in fala["frases"]], partes, len(onda), TAXA_MEDIDA)
    finais = [(desenho(semitons, volume, a // PASSO, b // PASSO, f["sinal"]), [a, b])
              for f, (a, b) in zip(fala["frases"], limites)]
    medida["finais"] = [dict(d, corte=corte) for d, corte in finais if d]
    # Exclamação ou pergunta curta demais para medir não pode passar em silêncio.
    medida["sem_medida"] = any(f["sinal"] != "." and not d for f, (d, _) in zip(fala["frases"], finais))
    return medida


def medir_firme(onda, fala):
    """Mede três vezes, com começos que diferem por milésimos de segundo, e fica com a do meio.

    O detector de tom às vezes pula uma oitava, e uma leitura só dava nota boa a um final fraco.
    """
    leituras = [medir_tom(onda[d:], fala) for d in (0, 107, 213)]
    leituras.sort(key=lambda m: (entonacao(m.get("finais")) or 0, m["var"]))
    return leituras[1]


def brilho(onda):
    """Quanto há de agudo na fala, em dB. Voz abafada tem uns 10 dB a menos que a gravação de referência."""
    import librosa
    import numpy as np

    forca = np.abs(librosa.stft(onda, n_fft=512, hop_length=PASSO)) ** 2
    som = forca.sum(0)
    forca = forca[:, som > som.max() * 1e-3]
    hertz = librosa.fft_frequencies(sr=TAXA_MEDIDA, n_fft=512)
    agudo, medio = forca[hertz >= 3000].sum(), forca[(hertz >= 200) & (hertz < 3000)].sum()
    return float(10 * np.log10(max(agudo, 1e-12) / max(medio, 1e-12)))


def medir(dados):
    import librosa
    import torch
    from transformers import WhisperForConditionalGeneration, WhisperProcessor

    caminhos, falas = dados["caminhos"], dados["falas"]
    encoder = codificador(caminhos, dados["medidor"])
    energia = medidor_de_energia(caminhos, dados["medidor"])
    matrizes, brilhos = {}, {}
    ondas = {f["id"]: le_para_medir(f["arq"]) for f in falas}
    medidas = {}
    with ProcessPoolExecutor(min(8, os.cpu_count() or 1)) as varios:
        tons = list(varios.map(medir_firme, [ondas[f["id"]] for f in falas], falas, chunksize=4))
    for fala, medida in zip(falas, tons):
        ref = fala["ref"]
        if ref not in matrizes:
            gravada = librosa.load(ref, sr=TAXA_MEDIDA)[0]
            matrizes[ref], brilhos[ref] = encoder(gravada), brilho(gravada)
        onda = ondas[fala["id"]]
        if len(onda):
            medida["abafado"] = round(brilhos[ref] - brilho(onda), 1)
        medida.update(sem=semelhanca(matrizes[ref], encoder(onda)), igual=0, ouviu="")
        for final in medida.get("finais", []):
            inicio, fim = final.pop("corte")
            final["energia"] = energia(onda[inicio:fim])
        medidas[fala["id"]] = medida

    com_som = [fala for fala in falas if medidas[fala["id"]]["dur"] > 0]
    if not com_som:
        return medidas
    local = cache_modelo(caminhos, "openai/whisper-large-v3-turbo", dados["medidor"]["whisper"], "config.json")
    dispositivo = "cuda" if torch.cuda.is_available() else "cpu"
    dtype = torch.float16 if dispositivo == "cuda" else torch.float32
    processador = WhisperProcessor.from_pretrained(local, local_files_only=True)
    whisper = WhisperForConditionalGeneration.from_pretrained(
        local, dtype=dtype, local_files_only=True
    ).to(dispositivo).eval()
    for i in range(0, len(com_som), 12):
        lote = com_som[i:i + 12]
        # O processador do Whisper trabalha com janelas de 30 s.
        tamanho = 30 * TAXA_MEDIDA
        janelas = [(f["id"], ondas[f["id"]][j:j + tamanho]) for f in lote
                   for j in range(0, len(ondas[f["id"]]), tamanho)]
        for inicio in range(0, len(janelas), 12):
            bloco = janelas[inicio:inicio + 12]
            entrada = processador([onda for _, onda in bloco], sampling_rate=TAXA_MEDIDA,
                                  return_tensors="pt", return_attention_mask=True)
            with torch.inference_mode():
                tokens = whisper.generate(entrada.input_features.to(dispositivo, dtype=dtype),
                                          attention_mask=entrada.attention_mask.to(dispositivo),
                                          language="pt", task="transcribe", max_new_tokens=200)
            transcricoes = processador.batch_decode(tokens, skip_special_tokens=True)
            for (nome, _), transcricao in zip(bloco, transcricoes):
                medidas[nome]["ouviu"] = (medidas[nome]["ouviu"] + " " + transcricao.strip()).strip()
        for fala in lote:
            medida = medidas[fala["id"]]
            medida["igual"] = SequenceMatcher(None, palavras(fala["texto"]), palavras(medida["ouviu"]),
                                               autojunk=False).ratio()
    return medidas


def comparar(dados):
    import librosa

    encoder = codificador(dados["caminhos"], dados["medidor"])
    resultado = {}
    for quem, grupo in dados["grupos"].items():
        matriz = {"id": "matriz", "curta": False, "telefone": False,
                  "vetor": encoder(librosa.load(grupo["matriz"], sr=TAXA_MEDIDA)[0])}
        falas = [dict(fala, vetor=encoder(le_para_medir(fala["arq"]))) for fala in grupo["falas"]]
        resultado[quem] = [
            {"a": a["id"], "b": b["id"], "sem": semelhanca(a["vetor"], b["vetor"]),
             "curta": a["curta"] or b["curta"], "telefone": a["telefone"] or b["telefone"]}
            for a, b in combinations([matriz, *falas], 2)
        ]
    return resultado


def apara(caminho):
    import librosa
    import numpy as np

    onda, _ = librosa.load(caminho, sr=TAXA_FINAL, mono=True)
    # O fim da última sílaba ainda soa abaixo de -40 dB. Cortar ali deixava a fala com final abrupto.
    inicio = librosa.effects.trim(onda, top_db=40)[1][0]
    fim = librosa.effects.trim(onda, top_db=58)[1][1]
    onda = onda[inicio:fim]
    partes = librosa.effects.split(onda, top_db=38)
    pedacos = []
    for i, (inicio, fim) in enumerate(partes):
        pedacos.append(onda[inicio:fim])
        pausa = partes[i + 1][0] - fim if i + 1 < len(partes) else 0
        if 0 < pausa <= .6 * TAXA_FINAL:
            pedacos.append(onda[fim:fim + pausa])
        elif pausa:
            metade = int(.225 * TAXA_FINAL)
            pedacos.extend([onda[fim:fim + metade], onda[fim + pausa - metade:fim + pausa]])
    if len(partes):
        pedacos.append(onda[partes[-1][1]:])
    onda = np.concatenate(pedacos)
    n, cauda = (min(int(s * TAXA_FINAL), len(onda) // 2) for s in (.012, .06))
    if n:
        onda[:n] *= np.linspace(0, 1, n)
        onda[-cauda:] *= np.linspace(1, 0, cauda) ** 2
    return onda


def monta(dados):
    import librosa
    import numpy as np
    import pyloudnorm
    import soundfile as sf
    from scipy.signal import butter, sosfilt

    padrao = dados["padrao"]
    medidor = pyloudnorm.Meter(TAXA_FINAL)
    telefone = butter(4, padrao["telefone_hz"], "band", fs=TAXA_FINAL, output="sos")
    ganho = 10 ** (dados["ganho_db"] / 20)

    def lufs(onda):
        return medidor.integrated_loudness(np.pad(onda, (0, max(0, int(.6 * TAXA_FINAL) - len(onda)))))

    def limita(onda):
        pico = np.abs(onda)
        return np.where(pico > .6, np.sign(onda) * (.6 + .29 * np.tanh((pico - .6) / .29)), onda)

    def nivela(onda):
        nivel = lufs(onda)
        if not np.isfinite(nivel):
            raise ValueError("Sem volume mensurável na tomada escolhida.")
        onda = onda * 10 ** ((padrao["volume_lufs"] - nivel) / 20)
        for _ in range(4):
            nivel = lufs(limita(onda))
            if not np.isfinite(nivel):
                raise ValueError("Sem volume mensurável na tomada escolhida.")
            onda = onda * 10 ** ((padrao["volume_lufs"] - nivel) / 20)
        return limita(onda)

    for fala in dados["falas"]:
        onda = apara(fala["arq"])
        if any(f["forte"] for f in fala["frases"]):
            partes = librosa.effects.split(onda, top_db=35)
            cortes = intervalos([f["texto"] for f in fala["frases"]], partes, len(onda), TAXA_FINAL)
            ganhos = np.ones(len(onda))
            for frase, (inicio, fim) in zip(fala["frases"], cortes):
                if frase["forte"]:
                    ganhos[inicio:fim] = ganho
            # Suaviza as trocas de ganho para evitar estalos nas emendas.
            transicoes = np.flatnonzero(np.diff(ganhos)) + 1
            for i, inicio in enumerate(transicoes):
                proxima = transicoes[i + 1] if i + 1 < len(transicoes) else len(onda)
                fim = min(inicio + int(.03 * TAXA_FINAL), proxima)
                ganhos[inicio:fim] = np.linspace(ganhos[inicio - 1], ganhos[inicio], fim - inicio)
            onda = onda * ganhos
        onda = nivela(onda)
        if fala["telefone"]:
            onda = nivela(sosfilt(telefone, onda))
        onda = np.pad(onda, (int(.05 * TAXA_FINAL), int(.22 * TAXA_FINAL)))
        sf.write(fala["saida"], onda, TAXA_FINAL, subtype="PCM_16")


def main(modo, entrada, saida=None):
    dados = le_json(Path(entrada))
    if modo == "montar":
        monta(dados)
        return
    os.environ.update(HF_HOME=dados["caminhos"]["cache_hf"], HF_HUB_OFFLINE="1")
    if modo == "consistencia":
        os.environ["CUDA_VISIBLE_DEVICES"] = ""
    resultado = comparar(dados) if modo == "consistencia" else medir(dados)
    grava_json(Path(saida), resultado)


if __name__ == "__main__":
    main(*sys.argv[1:])
