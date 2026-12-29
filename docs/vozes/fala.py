"""Troca a pontuação de leitura pela pontuação de fala. As palavras não mudam; o texto da tela fica como está."""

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
    if len(partes) > 1 and partes[0].lower() in ABRE:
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
            junta = " " if len(frase.split()) <= FOLEGO else ". "
        else:
            junta = ", "
        saida += junta + (parte[:1].upper() + parte[1:] if junta == ". " else parte)
    return saida


def para_voz(texto):
    return " ".join(frase_falada(f) for f in re.split(r"(?<=[.!?])\s+", limpa(texto)))
