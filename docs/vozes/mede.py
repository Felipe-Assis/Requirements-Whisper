"""Mede e monta áudios no Python do chatterbox, com os modelos do cache local."""

from concurrent.futures import ProcessPoolExecutor
from itertools import combinations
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
    "está": "tá", "estava": "tava", "para": "pra", "18%": "dezoito por cento",
    "22%": "vinte e dois por cento", "40": "quarenta",
    "20 reais": "vinte reais", "r$ 20": "vinte reais", "vpn": "vê pê ene",
    "grana go": "granago", "11h10": "onze e dez", "11h12": "onze e doze",
    "pra os": "pros", "pra o": "pro", "pra as": "pras",
}


def palavras(frase):
    frase = frase.lower()
    for original, equivalente in EQUIVALENCIAS.items():
        frase = re.sub(r"(?<!\w)" + re.escape(original) + r"(?!\w)", equivalente, frase)
    sem_acentos = "".join(c for c in unicodedata.normalize("NFD", frase)
                         if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+", sem_acentos)


def silabas(frase):
    return len(re.findall(r"[aeiouáéíóúâêôãõàü]+", frase.lower()))


def intervalos(trechos, silencio, comprimento, taxa):
    # Como na rodada 8, estima a divisão por sílabas e encaixa na pausa interna mais próxima.
    pesos = [max(1, silabas(frase)) for _, _, frase in trechos]
    total = sum(pesos)
    pausas = [(a[1] + b[0]) / 2 for a, b in zip(silencio, silencio[1:])]
    pontos = [sum(pesos[:i]) / total * comprimento for i in range(len(pesos) + 1)]
    cortes = [0]
    for i in range(1, len(pesos)):
        ponto = pontos[i]
        # Cada fronteira só usa pausa da sua vizinhança, para nenhum trecho ficar vazio.
        antes, depois = (pontos[i - 1] + ponto) / 2, (ponto + pontos[i + 1]) / 2
        perto = min((p for p in pausas if antes < p < depois), key=lambda p: abs(p - ponto), default=ponto)
        cortes.append(int(perto if abs(perto - ponto) < .6 * taxa else ponto))
    cortes.append(comprimento)
    return list(zip(cortes, cortes[1:]))


def frases(texto):
    return [f for f in re.split(r"(?<=[.!?])\s+", texto.strip()) if any(map(str.isalnum, f))]


def desenho(semitons, inicio, fim, sinal):
    """Como a frase termina, em semitons a partir do tom médio da pessoa. Quadros de 20 ms."""
    import numpy as np

    trecho = semitons[inicio:fim]
    com_voz = np.flatnonzero(np.isfinite(trecho))
    if len(com_voz) < 8:
        return None
    ultimo = com_voz[-1] + 1
    cauda = trecho[max(0, ultimo - 15):ultimo]
    ponta = trecho[max(0, ultimo - 30):ultimo]
    cauda, ponta = cauda[np.isfinite(cauda)], ponta[np.isfinite(ponta)]
    return {"sinal": sinal, "desce": round(float(np.min(cauda)), 1),
            "pico": round(float(np.percentile(ponta, 90)), 1),
            "abre": round(float(np.percentile(trecho[com_voz], 90) - np.percentile(trecho[com_voz], 10)), 1)}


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
    tom, _, _ = librosa.pyin(onda, fmin=75, fmax=520, sr=TAXA_MEDIDA, hop_length=PASSO)
    frequencias = tom[np.isfinite(tom)]
    if len(frequencias) < 8:
        return medida
    mediana = np.median(frequencias)
    rms = 20 * np.log10(librosa.feature.rms(y=onda, hop_length=PASSO)[0] + 1e-6)
    partes = librosa.effects.split(onda, top_db=35)
    medida.update(tom=round(float(mediana)), var=round(float(np.std(12 * np.log2(frequencias / mediana))), 1))
    medida["ritmo"] = round(medida["ritmo"], 1)
    medida["pausa"] = round(max((b[0] - a[1] for a, b in zip(partes, partes[1:])), default=0) / TAXA_MEDIDA, 2)
    ultimo = tom[-23:]
    ultimo = ultimo[np.isfinite(ultimo)]
    if len(ultimo):
        medida["fim"] = round(float(12 * np.log2(np.max(ultimo) / mediana)), 1)
    semitons = np.where(np.isfinite(tom), 12 * np.log2(np.where(np.isfinite(tom), tom, 1) / mediana), np.nan)
    lista = frases(fala["texto"])
    limites = intervalos([("n", "", f) for f in lista], partes, len(onda), TAXA_MEDIDA)
    finais = [desenho(semitons, a // PASSO, b // PASSO, f[-1]) for f, (a, b) in zip(lista, limites)]
    medida["finais"] = [f for f in finais if f]
    cortes = intervalos(fala["trechos"], partes, len(onda), TAXA_MEDIDA)
    n = min(len(tom), len(rms))
    impacto = np.zeros(n, dtype=bool)
    for (tipo, _, _), (inicio, fim) in zip(fala["trechos"], cortes):
        if tipo == "g":
            impacto[inicio // PASSO:fim // PASSO] = True
    tom = tom[:n]
    rms = rms[:n]
    validos = np.isfinite(tom)
    dentro, fora = impacto & validos, ~impacto & validos
    if dentro.sum() > 2 and fora.sum() > 4:
        medida["topo"] = round(float(12 * np.log2(np.percentile(tom[dentro], 90) / np.median(tom[fora]))), 1)
        medida["forca"] = round(float(np.percentile(rms[impacto], 90) - np.percentile(rms[~impacto], 90)), 1)
    return medida


def medir_firme(onda, fala):
    """Mede três vezes, com começos que diferem por milésimos de segundo, e fica com a do meio.

    O detector de tom às vezes pula uma oitava, e uma leitura só dava nota boa a um final fraco.
    """
    leituras = [medir_tom(onda[d:], fala) for d in (0, 107, 213)]
    leituras.sort(key=lambda m: (entonacao(m.get("finais")) or 0, m["var"]))
    return leituras[1]


def medir(dados):
    import librosa
    import torch
    from transformers import WhisperForConditionalGeneration, WhisperProcessor

    caminhos, falas = dados["caminhos"], dados["falas"]
    encoder = codificador(caminhos, dados["medidor"])
    matrizes = {}
    ondas = {f["id"]: le_para_medir(f["arq"]) for f in falas}
    medidas = {}
    with ProcessPoolExecutor(min(8, os.cpu_count() or 1)) as varios:
        tons = list(varios.map(medir_firme, [ondas[f["id"]] for f in falas], falas, chunksize=4))
    for fala, medida in zip(falas, tons):
        ref = fala["ref"]
        if ref not in matrizes:
            matrizes[ref] = encoder(librosa.load(ref, sr=TAXA_MEDIDA)[0])
        onda = ondas[fala["id"]]
        medida.update(sem=semelhanca(matrizes[ref], encoder(onda)), igual=0, ouviu="")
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
        if any(t[0] == "g" for t in fala["trechos"]):
            partes = librosa.effects.split(onda, top_db=35)
            cortes = intervalos(fala["trechos"], partes, len(onda), TAXA_FINAL)
            ganhos = np.ones(len(onda))
            for (tipo, _, _), (inicio, fim) in zip(fala["trechos"], cortes):
                if tipo == "g":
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
