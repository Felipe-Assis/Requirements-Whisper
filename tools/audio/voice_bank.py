"""Prepara bancos somente para referências escolhidas pelo autor."""
import hashlib


WORDS = {
    "concordancia": "Uhum.", "duvida": "Hum...", "percepcao": "Ah.",
    "surpresa": "Ah!", "sim": "Sim.", "nao": "Não.", "certo": "Certo.",
    "concordancia_aham": "Aham.",
}
VOCALIZATIONS = {"risada_curta": "[chuckle]", "suspiro": "[sigh]",
                "risadinha": "[chuckle]", "risada_contida": "[chuckle] [chuckle]",
                "risada_aberta": "[laugh]"}
LAUGH_STYLES = {
    'risadinha': {'max_seconds': 1.2, 'target_rms': .035, 'target_peak': .35, 'temperature': .9},
    'risada_contida': {'max_seconds': 2.0, 'target_rms': .05, 'target_peak': .55, 'temperature': .7},
    'risada_aberta': {'max_seconds': 3.2, 'target_rms': .07, 'target_peak': .75, 'temperature': .85},
}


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
                                 "selection_authority": choices.get('selection_details', {}).get(character, {}).get('authority', 'author'),
                                 "reference_text": reference["text"],
                                 "seed": int(hashlib.sha256(jid.encode()).hexdigest()[:7], 16),
                                 "loop": False,
                                 "path": f"entrega/voice/{character}/{reaction}_{variant:02}.wav"})
                    if kind == 'vocalization' and reaction in LAUGH_STYLES:
                        jobs[-1].update(LAUGH_STYLES[reaction])
    return jobs
