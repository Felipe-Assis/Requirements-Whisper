"""Ocorrências estáticas e evidências explícitas, sem deduzir QA de referências."""
import hashlib
import json
from collections import Counter


def verified_evidence(root, asset, record):
    """A imagem, o código testado, o teste e a captura precisam continuar iguais."""
    if record.get("asset_sha256") != asset["sha256"]:
        return False
    if not record.get("test") or not record.get("captures") or not record.get("sources"):
        return False
    files = record["sources"] + record["captures"] + [record["test"]]
    return all((root / f["path"]).is_file() and
               hashlib.sha256((root / f["path"]).read_bytes()).hexdigest() == f["sha256"]
               for f in files)


def enrich_occurrences(root, rows, sources):
    registry = root / "docs/arte/mainquests-progresso-2026-11-13/ocorrencias-evidencias.json"
    records = json.loads(registry.read_text(encoding="utf-8")) if registry.exists() else {}
    for name in ("ocorrencias-evidencias.json", "ocorrencias-f1-f2-varal.json"):
        current = root / "docs/arte/catalogo-final-elenco-copa-2026-11-13" / name
        if current.exists():
            additions = json.loads(current.read_text(encoding="utf-8"))
            for path, proofs in additions.get("executions", {}).items():
                records.setdefault("executions", {}).setdefault(path, []).extend(proofs)
    conditions = {}
    for path, lines in sources.items():
        stack = []
        for number, text in enumerate(lines, 1):
            stripped = text.strip()
            if not stripped or stripped.startswith("#"):
                continue
            indent = len(text) - len(text.lstrip())
            while stack and stack[-1][0] >= indent:
                stack.pop()
            conditions[path, number] = [condition for _, condition in stack]
            if stripped.startswith(("if ", "elif ", "else:", "menu ")):
                stack.append((indent, stripped))
    for row in rows:
        occurrences = []
        for ref in row["references"]:
            if ref["declaration"] or ref["path"].startswith("game/data/"):
                continue
            local_conditions = conditions.get((ref["path"], ref["line"]), [])
            def field_condition(names, fallback):
                clauses = [part.strip().removeprefix("if ").removeprefix("elif ").rstrip(":")
                           for c in local_conditions for part in c.split(" and ")]
                return " / ".join(c for c in clauses if any(name in c for name in names)) or fallback
            occurrences.append({
                "status": "referencia_estatica", "source": ref["path"], "line": ref["line"],
                "scene": ref["scope"] or "Escopo não resolvido",
                "dialogue": ref.get("text") if ref.get("text", "").startswith("favor_") else None,
                "route": field_condition(("chosen_job", "current_route", "rota"), "Não resolvida estaticamente"),
                "week": field_condition(("semana",), "Não resolvida estaticamente"),
                "time": field_condition(("game_hour", "game_minute", "time_period"), "Não resolvido estaticamente"),
                "condition": " / ".join(local_conditions) or
                             "Consultar chamadores e estado; ausência de if local não significa acesso livre",
                "evidence": [],
            })
        for dynamic in row["dynamic"]:
            occurrences.append({
                "status": "referencia_estatica", "source": dynamic["source"], "line": None,
                "scene": dynamic["selector"], "route": "Conforme seletor", "week": "Conforme agenda",
                "time": "Conforme seletor", "condition": dynamic["reach"], "evidence": [],
            })
        for proof in records.get("executions", {}).get(row["path"], []):
            valid = verified_evidence(root, row, proof)
            occurrences.append({**{k: proof[k] for k in ("source", "scene", "route", "week", "time", "condition")},
                                "line": proof.get("line"),
                                "status": "execucao_confirmada" if valid else "evidencia_superada",
                                "evidence": proof["captures"] + [proof["test"]],
                                "asset_sha256": proof["asset_sha256"],
                                "note": "Execução amostrada; não cobre todas as escolhas" if valid else
                                        "Imagem, fonte ou evidência mudou/está ausente; não transferir o teste anterior"})
        row["occurrences"] = occurrences
        row["occurrence_status"] = ("arquivada" if row["archived"] else
                                    "execucao_confirmada" if any(o["status"] == "execucao_confirmada" for o in occurrences) else
                                    "referencia_estatica" if occurrences else "reserva")
        default_occupancy = ({"state": "nao_classificado", "note": "Não inferir vazio/ocupado pelo nome; inspeção contextual ainda não registrada nesta classificação."}
                             if row.get("kind") in ("cenário", "fachada", "transição") else
                             {"state": "nao_aplicavel", "note": "Classificação de ocupação reservada a fundos/fachadas/transições; este item tem outra função visual."})
        if row["archived"]:
            default_occupancy = {"state": "vestigio_arquivado", "note": "Versão superada preservada no arquivamento de 12/11; não é uma variante atual deliberadamente vazia."}
        row["occupancy"] = records.get("occupancy", {}).get(row["path"], default_occupancy)
    return dict(Counter(row["occurrence_status"] for row in rows))
