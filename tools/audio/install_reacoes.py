"""Instala as adições E7 no manifesto sem reconstruir o restante do áudio.

1. Família de feedback `fb_*` (tools/audio/feedback_family.py) em audio/local/ui.
2. Segundo take real do banco de vozes para os gestos mais usados, em
   audio/local/voice/<id>/<reacao>_b.wav, listado em `voice_variants`.

A seleção de variantes fica em docs/design/audio-vozes-variantes-20261114.json
(personagem, reação, uso estático, take, hash). O take vem do banco já
produzido (`alternatives` em audio-vozes-banco.json); nada é sintetizado de
novo e nenhuma escuta humana é alegada. Idempotente: reexecutar não duplica.

Uso: py -3 tools/audio/install_reacoes.py [--selection sel.json]
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import sys

REPO = Path(__file__).resolve().parents[2]
MANIFEST = REPO / "game/data/audio_local.json"
VARIANTS_DOC = REPO / "docs/design/audio-vozes-variantes-20261114.json"
FEEDBACK_DOC = REPO / "docs/design/audio-feedback-piloto-20261114.json"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def install_feedback(manifest):
    sys.path.insert(0, str(Path(__file__).parent))
    import feedback_family
    out = REPO / "game/audio/local/ui"
    report = {"tool": "tools/audio/feedback_family.py", "seed": feedback_family.SEED,
              "sample_rate": feedback_family.SR, "human_listening": "not_claimed",
              "license": "Original do projeto (síntese própria, sem samples de terceiros).",
              "files": {}}
    files = {f["path"]: f for f in manifest["files"]}
    for name, signal in feedback_family.build().items():
        path = out / f"{name}.wav"
        digest = feedback_family.write(path, signal)
        relative = f"audio/local/ui/{name}.wav"
        manifest["assets"]["ui"][name] = relative
        files[relative] = {"path": relative, "sha256": digest, "source_id": f"e7_feedback__{name}",
                           "reference_sha256": None}
        report["files"][name] = {"path": relative, "sha256": digest, **feedback_family.measure(signal)}
    manifest["files"] = list(files.values())
    # Evento semântico -> som. Onde já havia som integrado e tocando no jogo,
    # ele continua; o piloto fica registrado como alternativa para A/B humano.
    manifest["feedback"] = {
        "confirmacao": {"asset": "fb_confirmacao", "priority": 1},
        "adequado": {"asset": "fb_adequado", "priority": 4, "previous": "minigame_check"},
        "revisar": {"asset": "fb_revisar", "priority": 4, "previous": "minigame_revise"},
        "apoio": {"asset": "fb_apoio", "priority": 3},
        "registro": {"asset": "fb_registro", "priority": 2, "previous": "document_check"},
        "item_recebido": {"asset": "item_receive", "priority": 2, "pilot": "fb_item_recebido"},
        "item_emprestado": {"asset": "item_lend", "priority": 2, "pilot": "fb_item_emprestado"},
        "item_devolvido": {"asset": "item_return", "priority": 2, "pilot": "fb_item_devolvido"},
        "mensagem": {"asset": "fb_mensagem", "priority": 2, "previous": "message_new"},
        "missao": {"asset": "favor_update", "priority": 2, "pilot": "fb_missao"},
        "conclusao": {"asset": "favor_complete", "priority": 3, "pilot": "fb_conclusao"},
        # Acesso à mochila e kit preparado (Sonnet): mesmo som de acesso já existente.
        "acesso": {"asset": "reward_access", "priority": 2},
        "kit": {"asset": "reward_access", "priority": 2},
        "fim_dia": {"asset": "day_end", "priority": 3, "pilot": "fb_fim_dia"},
    }
    FEEDBACK_DOC.write_text(json.dumps(report, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return len(report["files"])


def install_variants(manifest, selection):
    bank = json.loads((REPO / "docs/design/audio-vozes-banco.json").read_text(encoding="utf-8"))
    cells = {(c["character"], c["reaction"]): c for c in bank["cells"]}
    longer = set(bank["longer_alternatives"])
    variants = {}
    files = {f["path"]: f for f in manifest["files"]}
    record = []
    for cid, reaction, uses in selection:
        cell = cells[(cid, reaction)]
        alt = cell["alternatives"][0]
        if alt["seconds"] > alt["max_seconds"] or alt["true_peak_4x_dbtp"] > -1 or alt["id"] in longer:
            continue
        source = Path(alt["file"])
        relative = f"audio/local/voice/{cid}/{reaction}_b.wav"
        dest = REPO / "game" / relative
        digest = sha(source)
        if not dest.exists() or sha(dest) != digest:
            shutil.copy2(source, dest)
        variants.setdefault(cid, {})[reaction] = [manifest["voices"][cid][reaction], relative]
        files[relative] = {"path": relative, "sha256": digest, "source_id": alt["id"],
                           "reference_sha256": alt["reference_sha256"]}
        record.append({"character": cid, "reaction": reaction, "static_uses": uses,
                       "preferred": cell["preferred"]["id"], "variant": alt["id"], "path": relative,
                       "sha256": digest, "seconds": round(alt["seconds"], 3),
                       "true_peak_4x_dbtp": round(alt["true_peak_4x_dbtp"], 2)})
    manifest["voice_variants"] = variants
    # Os segundos takes não foram ouvidos nem transcritos: ficam instalados para
    # A/B humano, mas a alternância só liga depois dessa conferência.
    manifest["voice_variants_ativas"] = False
    manifest["files"] = list(files.values())
    VARIANTS_DOC.write_text(json.dumps({
        "about": "Segundo take real do banco para os gestos mais usados (uso estático >= 2 em tools/audio/voice_density.py).",
        "basis": "Critério técnico do banco (duração <= máximo, pico real <= -1 dBTP, fora de longer_alternatives).",
        "human_listening": "not_claimed", "variants": record}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return len(record)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--selection", help="JSON [[personagem, reação, usos], ...]; padrão: a seleção já registrada")
    args = parser.parse_args()
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if args.selection:
        selection = json.loads(Path(args.selection).read_text(encoding="utf-8"))
    else:
        doc = json.loads(VARIANTS_DOC.read_text(encoding="utf-8"))
        selection = [[v["character"], v["reaction"], v["static_uses"]] for v in doc["variants"]]
    fb = install_feedback(manifest)
    nv = install_variants(manifest, selection)
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"feedback": fb, "voice_variants": nv}))


if __name__ == "__main__":
    main()
