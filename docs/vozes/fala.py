"""Prepara o texto da tela para o Higgs: pontuação de fala e tags de direção.

As palavras não mudam e o texto da tela fica como está. As regras das tags vêm do guia oficial;
ver diretrizes-higgs.md antes de mexer aqui. As exclamações e interrogações a mais ficam no lote.
"""

import re

# Depois destas palavras ninguém para, embora a escrita peça vírgula.
ABRE = {"ah", "ai", "aí", "então", "ih", "olha", "opa", "ó", "oi", "pô", "poxa",
        "tá", "ué", "ufa", "hoje", "agora", "depois", "aqui", "assim"}
# Apoio no fim da frase sai colado: "né?", "viu?", "também", ou o nome de alguém.
FECHA = {"né", "viu", "tá", "hein", "hã", "não", "claro", "ué", "cara", "gente", "pessoal", "por favor",
         "por exemplo", "também", "então", "sim", "ó", "certo", "sabe"}
LIGA = r"(?:e|mas|só que|porque|aí|então|senão|agora)"
CURTO = 2
FOLEGO = 14  # palavras que cabem numa frase dita de uma vez
GRITO = 3    # exclamação mais comprida que isso não leva "shouting"

# Catálogo oficial de emoções. Qualquer outra palavra piora o áudio ou é lida em voz alta.
EMOCOES = {"affection", "amusement", "anger", "arousal", "awe", "bitterness", "confusion", "contemplation",
           "contentment", "determination", "disgust", "elation", "enthusiasm", "fear", "helplessness",
           "longing", "pride", "relief", "sadness", "shame", "surprise"}
NEUTRA = "neutral"
# Efeito dito pela própria pessoa: a tag vem antes, com o som escrito colado nela.
EFEITOS = {"[riso]": "<|sfx:laughter|>Haha, ", "[suspiro]": "<|sfx:sigh|>Ahh, "}
PERGUNTA = r"\b(?:quem|qual|quais|quando|onde|cadê|como|quant[oa]s?|por ?qu[eê]|o que|que horas|que dia)\b"

ANTES = {"e", "mas", "então", "aí", "em", "de", "do", "da", "por", "pra", "para", "com", "a", "o", "até", "desde"}


MARCA = r"\[(?:riso|suspiro|pausa|baixo)\]\s*"
FIM = r"(?<=[.!?])\s+|(?<=[.!?][\"”’»)])\s+"


def sem_marcas(texto):
    return re.sub(MARCA, "", texto).strip()


def frases(texto):
    saida = []
    for parte in re.split(FIM, texto.strip()):
        if any(map(str.isalnum, sem_marcas(parte))):
            saida.append(parte)
        elif saida and re.search(MARCA, parte):
            saida[-1] += " " + parte           # riso ou suspiro depois do ponto fica com a frase anterior
    return saida


def sinal(frase):
    """Como a frase deve soar: "!", "?" (sim ou não, sobe no fim), "q" (quem, quando, por que: começa alta) ou "."."""
    frase = sem_marcas(frase).rstrip("\"”’») ")
    fim = re.search(r"[.!?]*$", frase).group()
    if "?" not in fim:
        return "!" if "!" in fim else "."
    final = re.split(r"[,.;:]", frase.rstrip("?!. ").lower())[-1].strip()
    achou = re.search(PERGUNTA, final)
    # "Você sabe quando ele volta?" é de sim ou não: antes da palavra só cabem ligações ("e em quanto tempo?").
    return "q" if achou and len(final[achou.start():].split()) > 1 and set(final[:achou.start()].split()) <= ANTES else "?"


def dirige(trechos, tags, sem_grito=False):
    """Uma entrada por frase, com o grupo de tags no começo dela. A tag vale só para a própria frase."""
    saida, gritou = [], False
    for emocao, texto in trechos:
        baixo, texto = "[baixo]" in texto, texto.replace("[baixo]", "").strip()
        # Um trecho pode acabar no meio da frase da tela; para a voz, ele fecha a ideia.
        for frase in frases(para_voz(re.sub(r"[,;:]\s*$", ".", texto))):
            tipo = sinal(frase)
            # Exclamação íntima: tem emoção, mas não projeta a voz. Dois gritos na mesma fala levam a voz ao falsete.
            if tipo == "!" and (sem_grito or baixo or gritou or len(sem_marcas(frase).split()) > GRITO):
                tipo = "i"
            gritou = gritou or tipo == "!"
            grupo = "" if emocao == NEUTRA else tags[tipo].format(emocao=emocao)
            # A pausa vem antes do grupo; o som do riso e do suspiro, depois dele.
            antes = "<|prosody:pause|> " if frase.startswith("[pausa]") else ""
            enviado = re.sub(r"^\[pausa\]\s*", "", frase).replace("[pausa]", "<|prosody:pause|>")
            for marca, som in EFEITOS.items():
                # Depois do riso a frase continua em minúscula, menos em sigla.
                enviado = re.sub(re.escape(marca) + r"\s*(\w(?![A-Z]))?", lambda m: som + (m[1] or "").lower(), enviado)
            enviado = re.sub(r",\s*$", ".", enviado)
            saida.append({"emocao": emocao, "sinal": tipo, "texto": sem_marcas(frase), "enviado": antes + grupo + enviado})
    return saida


def limpa(texto):
    """Tira marcas do Ren'Py, o nome de quem joga e as direções entre parênteses."""
    texto = re.sub(r"\{[^}]*\}|\([^)]*\)", "", texto).replace("…", "...")
    texto = re.sub(r",?\s*\[player_name\](?=[.!?])|\[player_name\],?\s*", "", texto)
    texto = re.sub(r"\s+", " ", texto).strip()
    return texto[:1].upper() + texto[1:]


def lista(partes):
    """Enumeração de verdade ("paciente, consulta, exame e retorno") precisa das vírgulas."""
    meio = [len(p.split()) for p in partes[1:-1]]
    if meio and max(len(p.split()) for p in partes[1:]) <= CURTO and not fecha(partes[-1]):
        return True                            # "café, pão, suco"
    if not meio or max(meio) > 4 or fecha(partes[-1]):
        return False
    return bool(re.match(r"(?:e|ou|nem)\b", partes[-1], re.I)) or len(meio) >= 2 or (
        len(partes[-1].split()) <= 6 and bool(re.search(r"\b(?:e|ou|nem)\b", partes[-1])))


def fecha(parte):
    nua = parte.rstrip(".!?").strip()
    return nua.lower() in FECHA or (len(nua.split()) <= CURTO and bool(re.match(r"\[NOME_|[A-ZÁÉÍÓÚ]", nua)))


def frase_falada(frase):
    partes = [p.strip() for p in re.split(r",(?!\d)", frase)]
    if len(partes) > 1 and sem_marcas(partes[0]).lower() in ABRE:
        partes[:2] = [f"{partes[0]} {partes[1]}"]
        frase = ", ".join(partes)
    if len(partes) == 1 or lista(partes):
        return frase
    saida = partes[0]
    for i, parte in enumerate(partes[1:], 1):
        ultima = i == len(partes) - 1
        anterior = partes[i - 1]
        if anterior.lower() in ("não", "sim", "é"):
            junta = ", "                       # "Não, não troquei": sem a vírgula o sentido muda
        elif parte.rstrip(".!?").lower() == "não" and not re.search(r"\bnão\b", saida, re.I):
            junta = ", "                       # "Espera, não" é o contrário de "espera não"
        elif re.match(r"que\b", parte, re.I) or re.match(r"que\b", anterior, re.I) and i > 1:
            junta = ", "                       # "os dados, que vazaram," não são só os que vazaram
        elif ultima and (fecha(parte) or (len(parte.split()) <= CURTO and re.match(r"(?:e|nem|ou)\b", parte, re.I))):
            junta = " "
        elif (not ultima and len(parte.split()) <= CURTO) or (i > 1 and len(anterior.split()) <= CURTO):
            junta = " "                        # termo curto preso entre vírgulas
        elif re.match(LIGA + r"\b", parte, re.I) and len(parte.split()) >= 4 and len(saida.split()) >= 6:
            # Duas ideias: na frase curta elas saem ligadas; na comprida, a primeira fecha antes.
            # A pergunta não se divide: a primeira metade sairia como afirmação.
            junta = " " if len(frase.split()) <= FOLEGO else ", " if sinal(frase) in "?q" else ". "
        else:
            junta = ", "
        saida += junta + (parte[:1].upper() + parte[1:] if junta == ". " else parte)
    return saida


def para_voz(texto):
    return " ".join(frase_falada(f) for f in re.split(FIM, limpa(texto)))
