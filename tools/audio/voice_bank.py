"""Prepara bancos somente para referências escolhidas pelo autor."""
import hashlib


WORDS = {
    "concordancia": "Uhum.", "duvida": "Hum...", "percepcao": "Ah.",
    "surpresa": "Ah!", "sim": "Sim.", "nao": "Não.", "certo": "Certo.",
    "concordancia_aham": "Aham.",
}
VOCALIZATIONS = {"risada_curta": "[chuckle]", "suspiro": "[sigh]"}


def build_voice_jobs(plan, choices):
    available = {j["id"]: j for j in plan["jobs"] if j["kind"] == "voice_design"}
    known = {v["id"] for v in plan["voices"]}
    selections = choices["selections"]
    if len(set(selections.values())) != len(selections):
        raise ValueError("Cada personagem precisa de uma referência diferente")
    jobs = []
    for character, source in selections.items():
        if character not in known or source not in available:
            raise ValueError(f"Personagem ou referência desconhecida: {character}: {source}")
        reference = available[source]
        for kind, cells in (("voice_base", WORDS), ("vocalization", VOCALIZATIONS)):
            for reaction, text in cells.items():
                for variant in (1, 2):
                    jid = f"{kind}__{character}__{reaction}__{variant:02}"
                    jobs.append({"id": jid, "kind": kind, "character": character,
                                 "reaction": reaction, "text": text,
                                 "reference_id": source, "reference": reference["path"],
                                 "reference_sha256": choices.get('reference_sha256', {}).get(character),
                                 "reference_text": reference["text"],
                                 "seed": int(hashlib.sha256(jid.encode()).hexdigest()[:7], 16),
                                 "loop": False,
                                 "path": f"entrega/voice/{character}/{reaction}_{variant:02}.wav"})
    return jobs
