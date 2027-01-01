"""Quem aparece no capítulo do elenco e quais sprites cada pessoa tem."""

from pathlib import Path

IMAGENS = Path(__file__).resolve().parents[2] / "game/images"

GRUPOS = [
    ("Equipe do ByeByeFumo", "saude", ["developer_requirements", "developer_ai", "developer_coding", "developer_management",
                                       "developer_quality", "developer_project", "developer_security", "developer_test"]),
    ("No Instituto", "saude", ["doutora_1", "doutora_2", "saude_npc_recepcao", "saude_npc_ivo", "saude_npc_celia"]),
    ("Equipe da GranaGo", "startup", ["st_mentora", "st_techlead", "st_mobile", "st_qualidade", "st_ceo"]),
    ("Clube das Testers", "startup", ["st_estudante", "st_npc_joana", "st_npc_rayane", "st_npc_italo"]),
    ("Grupo Vértice", "corporativo", ["co_mentora", "co_legado", "co_dev", "co_qualidade", "co_supervisora", "co_solicitante"]),
    ("República e campus", "", ["joice", "npc_roommate", "vo", "favor_lia", "favor_guto", "favor_helena"]),
    ("Pela cidade", "", ["favor_nair", "favor_nina", "favor_nara", "favor_sergio", "favor_malu", "favor_aline", "favor_bento",
                         "favor_celina", "favor_ademar", "favor_dora", "favor_iara"]),
    ("Rua da Ladeira", "", ["yasmin", "samuel"]),
    ("Copa do Aterro", "", ["copa_tomas", "copa_danilo", "copa_renato"]),
]

ROUPA = {"": "Figurino principal", "retorno": "Segundo figurino", "alternativo": "Segundo figurino", "campo": "Em campo",
         "arquivo": "No arquivo", "pesquisa": "Dia de pesquisa", "campus": "No campus", "casa": "Em casa",
         "celebracao": "Comemoração", "chuva": "Dia de chuva", "passeio": "Passeio", "praia": "Na praia",
         "casual_preto": "Casual preto", "a": "Primeiro figurino", "b": "Segundo figurino", "sessao": "Na sessão",
         "preparo": "No preparo"}
PRIMEIRAS = ("", "campus", "a", "preparo")
EXPRESSOES = ("neutral", "confident", "positive", "enthusiastic", "acolher", "aberto", "escuta", "explicando")

# Pastas e prefixos que não seguem characters/<id>/ e evolucao/figurinos/<id>_.
HARMONIZACAO = "evolucao/harmonizacao"
FIGURINOS = "evolucao/figurinos"
FONTES = {
    "favor_helena": [("characters/helena", "")], "favor_nara": [("characters/nara", "")],
    "favor_sergio": [("characters/sergio", "")], "favor_malu": [("characters/malu", "")],
    "favor_aline": [("characters/aline", "")], "favor_bento": [("characters/bento", "")],
    "favor_celina": [("favores/personagens", "celina_")],
    "npc_roommate": [("characters/amigo", ""), (FIGURINOS, "npc_roommate_")],
    "st_qualidade": [(HARMONIZACAO, "lorena_original_"), (HARMONIZACAO, "lorena_pesquisa_")],
    "st_estudante": [(HARMONIZACAO, "bia_base_"), (HARMONIZACAO, "bia_retorno_")],
    "developer_requirements": [("characters/developer_requirements", ""), (FIGURINOS, "emily_")],
    "co_legado": [("characters/co_legado", ""), (FIGURINOS, "jorge_")],
}


MEIO_CORPO = ("mesa", "ilha_", "sentad", "digitando", "bancada", "folhas_", "refeitorio_", "caderno", "selfie_", "recepcao")


def cortada(arquivo):
    """Pose de meio corpo, que no jogo fica atrás de um móvel: sozinha, mostra o corte."""
    nome = arquivo.stem
    if nome.startswith("cafe_"):
        return arquivo.parent.name != "joice"  # só ela está inteira na cadeira do café
    # Os sprites de rosto de perto e os figurinos antigos ficam em outras pastas.
    return arquivo.parent.parent.name == "characters" and nome.startswith(MEIO_CORPO)


def poses(pid):
    """[(roupa, arquivo)] dos sprites de corpo inteiro, com o figurino principal primeiro."""
    achados = []
    for pasta, prefixo in FONTES.get(pid, [("characters/" + pid, ""), (FIGURINOS, pid + "_")]):
        for arquivo in sorted((IMAGENS / pasta).glob(prefixo + "*.png")):
            nome = arquivo.stem.removeprefix("lorena_").removeprefix("bia_").removeprefix(pid + "_") if pasta != "characters/" + pid else arquivo.stem
            for tirar in ("emily_", "jorge_", "celina_", "original_", "base_"):
                nome = nome.removeprefix(tirar)
            if nome == "portrait" or cortada(arquivo):
                continue
            roupa = next((r for r in sorted(ROUPA, key=len, reverse=True) if r and (nome == r or nome.startswith(r + "_"))), "")
            expressao = nome[len(roupa):].strip("_") or "neutral"
            achados.append((roupa, expressao, arquivo))
    achados.sort(key=lambda a: (a[0] not in PRIMEIRAS, a[0], EXPRESSOES.index(a[1]) if a[1] in EXPRESSOES else 99, a[1]))
    return [(roupa, arquivo) for roupa, _, arquivo in achados]
