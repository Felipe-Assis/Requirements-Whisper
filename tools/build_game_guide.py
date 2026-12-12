"""Atualiza as matrizes do guia com o extrator estático já usado pelo atlas.

Não executa scripts Ren'Py nem modifica o jogo. --check detecta matrizes antigas
sem escrever arquivos. A interpretação editorial das métricas requer revisão.
"""

import argparse
import ast
from collections import Counter, defaultdict
import csv
import io
import json
from pathlib import Path
import re
import sys

if __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_full_catalog import build_data, declarations, tracked_files, checkout_sources, untracked_files
from build_story_docs import menus
from renpy_text import SAY_SUFFIX, parse_text_literal


ROOT = Path(__file__).resolve().parents[1]
GUIDE = "docs/guia/"


def csv_text(rows):
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]), delimiter=";")
    writer.writeheader()
    writer.writerows(rows)
    return "\ufeff" + stream.getvalue()


def table(headers, rows):
    return "\n".join([
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
        *("| " + " | ".join(str(x).replace("|", "\\|") for x in row) + " |" for row in rows),
    ])


def replace_table(text, key, value):
    start, end = "<!-- guide:%s:start -->" % key, "<!-- guide:%s:end -->" % key
    if text.count(start) != 1 or text.count(end) != 1:
        raise ValueError("Marcadores ausentes ou repetidos: " + key)
    before, rest = text.split(start, 1)
    _, after = rest.split(end, 1)
    return before + start + "\n" + value + "\n" + end + after


LITERAL = r'(?:"(?:[^"\\]|\\.)*"|\x27(?:[^\x27\\]|\\.)*\x27)'
SAY = re.compile(r'^(?:(?P<speaker>[A-Za-z_]\w*)\s+)?(?P<text>' + LITERAL + r')' + SAY_SUFFIX)
ANONYMOUS_SAY = re.compile(r'^(?P<speaker>' + LITERAL + r')\s+(?P<text>' + LITERAL + r')' + SAY_SUFFIX)


def spoken_lines(sources, characters):
    """Conta statements say sob labels, sem confundir telas/Python/opções com fala."""
    rows = []
    for path, text in sorted(sources.items()):
        label, owner, menu_depths, python_depth = None, "", [], None
        for number, line in enumerate(text.splitlines(), 1):
            stripped = line.strip()
            if not stripped or stripped.startswith("#"):
                continue
            indent = len(line) - len(line.lstrip())
            match = re.match(r"^label ([\w.]+)", line)
            if match:
                if not match[1].startswith("."):
                    owner = match[1]
                label = owner + match[1] if match[1].startswith(".") else match[1]
                menu_depths = []
                continue
            if indent == 0:
                label = None
            if label is None:
                continue
            if python_depth is not None:
                if indent > python_depth:
                    continue
                python_depth = None
            if re.match(r"python(?:\s|:)", stripped):
                python_depth = indent
                continue
            menu_depths = [depth for depth in menu_depths if depth < indent]
            if re.match(r"menu(?:\s|\(|:)", stripped):
                menu_depths.append(indent)
                continue
            match = ANONYMOUS_SAY.fullmatch(stripped) or SAY.fullmatch(stripped)
            if not match:
                continue
            speaker = match["speaker"] or "narracao"
            if speaker in ("return", "pause", "window", "with", "voice", "text", "add"):
                continue
            kind = "Character" if speaker in characters else "dinamico"
            if speaker.startswith(('"', "'")):
                speaker, kind = "anonimo:" + ast.literal_eval(speaker), "nome_literal"
            elif speaker == "narracao":
                kind = "narracao"
                if menu_depths and indent == menu_depths[-1] + 4:
                    speaker, kind = "pergunta_menu", "interface"
            elif speaker == "extend":
                kind = "continuacao_sem_atribuicao"
            rows.append({"falante": speaker, "tipo": kind, "fonte": path, "label": label,
                         "linha": number, "texto": parse_text_literal(match["text"])})
    return rows


def visual_references(sources, characters):
    rows = []
    for path, text in sorted(sources.items()):
        label, owner, conditions = None, "", []
        for number, line in enumerate(text.splitlines(), 1):
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            indent = len(line) - len(line.lstrip())
            match = re.match(r"^label ([\w.]+)", line)
            if match:
                if not match[1].startswith("."):
                    owner = match[1]
                label = owner + match[1] if match[1].startswith(".") else match[1]
                conditions = []
                continue
            if indent == 0:
                label = None
            if label is None:
                continue
            conditions = [(depth, value) for depth, value in conditions if depth < indent]
            if re.match(r"\s*(?:if |elif |else:|while |for )", line):
                conditions.append((indent, line.strip().rstrip(":")))
            actor, method = None, None
            match = re.match(r"\s*show (?!screen|expression)(\w+)", line)
            if match and match[1] in characters:
                actor, method = match[1], "show por tag literal"
            expression = re.match(r"\s*show expression\s+(.+)", line)
            if expression:
                alias = re.search(r"\bas (\w+)\b", expression[1])
                literal = re.match(r'["\x27](\w+)', expression[1])
                if ((alias and alias[1] == "bg") or (literal and literal[1] == "bg")
                        or ("images/" in expression[1] and not (alias and alias[1] in characters))):
                    continue
                candidate = alias[1] if alias and alias[1] in characters else literal[1] if literal else None
                actor = candidate if candidate in characters else "__dinamico__"
                method = "expression / tag declarada" if actor != "__dinamico__" else "seletor de expressão: resolver na fonte"
            helper = re.search(r'favor_historia_pessoa\(["\x27](\w+)', line)
            if helper:
                candidate = helper[1] if helper[1] in characters else "favor_" + helper[1]
                actor = candidate if candidate in characters else "__dinamico__"
                method = "helper favor_historia_pessoa com ID literal"
            if re.search(r"\bcelina_mostrar\(", line):
                actor, method = "favor_celina", "helper celina_mostrar"
            if actor:
                rows.append({"personagem": actor, "fonte": path, "label": label, "linha": number,
                             "condicoes_da_fonte": "; ".join(value for _, value in conditions),
                             "resolucao": method, "comando": line.strip()})
    return rows


def dialogue_outputs(data, sources):
    characters = {c["id"]: c for c in data["characters"]}
    spoken = spoken_lines(sources, characters)
    visual = visual_references(sources, characters)
    grouped = defaultdict(list)
    for row in spoken:
        grouped[row["falante"], row["fonte"], row["label"], row["tipo"]].append(row["linha"])
    rows = [{"falante": speaker, "tipo": kind, "fonte": path, "label": label,
             "blocos_say_estaticos": len(numbers), "linhas": ", ".join(map(str, numbers))}
            for (speaker, path, label, kind), numbers in sorted(grouped.items())]
    generated = {"falas-por-fonte.csv": csv_text(rows)}
    generated["aparicoes-visuais.csv"] = csv_text(visual)
    counts = Counter(r["falante"] for r in spoken)
    appearances = {speaker: sorted({r["fonte"] for r in spoken if r["falante"] == speaker})
                   for speaker in set(counts) | set(characters)}
    rows = [{"falante": ident, "nome": characters[ident]["name"] if ident in characters else ident,
             "tipo": "Character" if ident in characters else next(r["tipo"] for r in spoken if r["falante"] == ident),
             "blocos_say_estaticos": counts[ident], "arquivos_com_fala": len(appearances[ident]),
             "fontes": " | ".join(appearances[ident])} for ident in sorted(set(counts) | set(characters))]
    generated["falas-por-falante.csv"] = csv_text(rows)
    body = ["# Personagens, aparições e falas", "",
            "Inventário de statements `say` sob labels de produção. Inclui todos os `Character` declarados, mesmo com zero falas reconhecidas. Alternativas de uma mesma cena são somadas; estes números não são falas vistas numa partida. Não conta texto de tela, menus-opção, tabelas, respostas de chat ou texto construído por Python. Perguntas de menu, narração e nomes dinâmicos ficam separados. O parser reconhece literais em uma linha; strings multilinha não são expandidas. `extend`, quando presente, fica como continuação sem atribuição automática ao falante anterior.", "",
            "A fonte de cada fala está em [falas-por-fonte.csv](falas-por-fonte.csv), com label e linhas. O resumo está em [falas-por-falante.csv](falas-por-falante.csv). O escopo inclui labels de todos os .rpy de produção, também helpers em scripts/mechanics, e exclui testes e traduções. A unidade é o statement literal em uma linha, separando prompts de menu. Não equivale à contagem de blocos do lint, à extração do catálogo limitada a story/ ou à quantidade vista numa partida.", "",
            "[Aparições visuais](aparicoes-visuais.csv) separa comandos show e helpers com ID literal das falas, incluindo linha, label e condições externas. São referências condicionais, não prova de execução. Seletores sem identidade literal ficam como __dinamico__; a tabela não distribui seus resultados entre pessoas por suposição. CGs podem conter pessoas desenhadas dentro da imagem e exigem a consulta visual à ficha da história.", "",
            "## Fichas do elenco", ""]
    for c in data["characters"]:
        ident = c["id"]
        visual_locations = sorted({(r["fonte"], r["label"]) for r in visual if r["personagem"] == ident})
        body += ["### " + c["name"] + " · `" + ident + "`", "",
                 c.get("description") or c["role"], "",
                 "**Falas estáticas:** %s. **Arquivos com fala:** %s. **Definição:** [%s](../../%s)." %
                 (counts[ident], len(appearances[ident]), c["source"]["path"], c["source"]["path"]), "",
                 "**Arte:** " + "; ".join("`%s`" % p for p in c["assetIds"]) + ".", "",
                 "**Onde fala:** " + ("; ".join("[%s](../../%s)" % (p.removeprefix("game/"), p)
                                               for p in appearances[ident]) or "Nenhum statement literal reconhecido.") + ".", "",
                 "**Onde tem aparição visual declarada, inclusive silenciosa:** " +
                 ("; ".join("[%s](../../%s) · `%s`" % (p.removeprefix("game/"), p, label)
                            for p, label in visual_locations) or "Sem show ou helper de ID literal atribuído; verificar os seletores dinâmicos.") + ".", ""]
    extras = [[r["nome"], r["tipo"], r["blocos_say_estaticos"], r["arquivos_com_fala"]]
              for r in rows if r["falante"] not in characters]
    body += ["## Falantes episódicos com nome literal", "",
             "Um nome como Paciente ou Visitante pode representar pessoas diferentes em cenas distintas. O agrupamento conta o rótulo literal e conserva fonte/label; não inventa uma identidade única nem associa um retrato sem declaração.", ""]
    for row in rows:
        if row["tipo"] != "nome_literal":
            continue
        body += ["### " + row["nome"].removeprefix("anonimo:"), "",
                 "**Papel técnico:** falante episódico nomeado diretamente no diálogo, sem `Character` próprio neste inventário. **Falas:** %s. **Arte:** sem associação canônica inferida." % row["blocos_say_estaticos"], "",
                 "**Onde fala:** " + "; ".join("[%s](../../%s)" % (p.removeprefix("game/"), p)
                                               for p in appearances[row["falante"]]) + ".", ""]
    body += ["## Narração, prompts e outros falantes", "",
             table(["Falante", "Classificação", "Blocos", "Arquivos"], extras), "",
             "O protagonista também se manifesta por opções escolhidas e inputs; isso não é contado como um `Character` falante. Falas anônimas em um único literal podem ser narração ou pensamento em segunda pessoa. O parser conserva essa ambiguidade. Um identificador como `nome_colega`, se existir como falante sob um label, entra como dinâmico e não é atribuído automaticamente a Rafa.", ""]
    generated["personagens.md"] = "\n".join(body)
    return generated


def activity_outputs(names, sources):
    rows = []
    for path in sources:
        if not path.startswith("game/story/"):
            continue
        source_lines = sources[path].splitlines()
        for number, label, context, option, effects in menus(Path(path)):
            indent = len(source_lines[number - 1]) - len(source_lines[number - 1].lstrip())
            start = next((i for i in range(number - 2, -1, -1)
                          if re.match(r"\s*menu(?:\s|\(|:)", source_lines[i])
                          and len(source_lines[i]) - len(source_lines[i].lstrip()) == indent - 4), None)
            if start is None or 'tipo="trabalho"' not in source_lines[start]:
                continue
            menu_end = next((j for j in range(start + 1, len(source_lines)) if source_lines[j].strip()
                             and len(source_lines[j]) - len(source_lines[j].lstrip()) <= indent - 4), len(source_lines))
            prompt = next((parse_text_literal(m[0]) for ln in source_lines[start + 1:number - 1]
                           if len(ln) - len(ln.lstrip()) == indent
                           and (m := re.fullmatch(LITERAL, ln.strip()))), None)
            label_start = next((j for j in range(start, -1, -1) if source_lines[j].startswith("label ")), 0)
            introduction = next((parse_text_literal(m["text"]) for ln in reversed(source_lines[label_start:start])
                                 if len(ln) - len(ln.lstrip()) <= indent - 4
                                 and (m := SAY.fullmatch(ln.strip())) and m["speaker"] != "return"), "")
            if prompt is None:
                # Sem caption, usa a fala que introduz o menu, nunca a resposta
                # de uma alternativa anterior, que está em nível mais fundo.
                prompt = introduction or "Menu sem enunciado literal; consultar o label"
            block = []
            for ln in source_lines[number:]:
                if ln.strip() and len(ln) - len(ln.lstrip()) <= indent:
                    break
                block.append(ln)
            feedback = []
            for ln in block:
                m = SAY.fullmatch(ln.strip())
                if m:
                    feedback.append(parse_text_literal(m["text"]))
            direct = [ln for ln in block if len(ln) - len(ln.lstrip()) == indent + 4]
            marks = re.findall(r"decisao\([^\n]*, (True|False)\)", "\n".join(direct))
            grade = " / ".join(dict.fromkeys(marks)) if marks else "Sem gabarito booleano extraído; ler efeito/feedback"
            if any(re.search(r"acertos_\w+ \+= 1", ln) for ln in direct):
                grade = "Correta no quiz: soma 1"
            elif any(re.search(r"acertos_\w+ \+= 1", ln)
                     and len(ln) - len(ln.lstrip()) == indent + 4
                     for ln in source_lines[start + 1:menu_end]):
                grade = "Incorreta no quiz: soma 0"
            rows.append({"fonte": path, "label": label, "linha": number, "contexto": context,
                         "enunciado_anterior": introduction, "pergunta": prompt, "opcao": option, "gabarito_declarado": grade,
                         "feedback_literal": " | ".join(feedback), "efeitos": " | ".join(effects)})
    generated = {"perguntas-e-respostas.csv": csv_text(rows)}
    body = ["# Gabaritos das atividades em dados", "",
            "Gerado das declarações atuais. Estes são os gabaritos do jogo, não uma certificação externa do conteúdo. As escolhas dos menus de trabalho e seus feedbacks ficam em [perguntas-e-respostas.csv](perguntas-e-respostas.csv); decisões de trade-off sem booleano não são rotuladas automaticamente como certas ou erradas.", ""]
    for route, data in names["ROUTES"].items():
        body += ["## " + route, ""]
        for aid, activity in data.get("ambiguidades", {}).items():
            body += ["### Caça à ambiguidade · `" + aid + "`", "", activity["contexto"], ""]
            answers = []
            for term, detail in activity["vagas"].items():
                for option in detail["opcoes"]:
                    answers.append([term, detail["porque"], option["texto"], "Adequada" if option["adequada"] else "Rever",
                                    option.get("feedback", "Reescrita aceita; avançar para o próximo termo.")])
            body += [table(["Termo", "Problema", "Reescrita oferecida", "Gabarito", "Feedback"], answers), "",
                     "**Iscas:** " + "; ".join("**%s:** %s" % (k, v) for k, v in activity["iscas"].items()), ""]
        for qid, activity in data.get("rastreabilidade", {}).items():
            body += ["### Rastreabilidade · `" + qid + "`", "",
                     table(["Requisito", "Texto"], [[r["id"], r["texto"]] for r in activity["requisitos"]]), "",
                     table(["Critério", "Texto", "Requisito correto", "Teste correto"],
                           [[c["id"], c["texto"], c["de"], c["teste"] or "Nenhum teste"] for c in activity["criterios"]]), "",
                     table(["Teste", "Texto"], [[t["id"], t["texto"]] for t in activity["testes"]]), "",
                     "**Lacuna:** " + activity["lacuna"] + ". " + activity["explica_lacuna"], ""]
    generated["minigames-dados.md"] = "\n".join(body)
    return generated


def energy_outputs(names, sources):
    actions = [{"acao": key, "minutos_base": value["min"], "energia": value["energia"],
                "rotulo": value["nome"], "limite": "Custo de favor vem da etapa; demais ações ainda dependem de elegibilidade e viagem"}
               for key, value in names["IM_ACOES"].items()]
    blocks = [{"rota": route, "semana": week, "minutos_base": value["bloco"],
               "inicio": "%02d:%02d" % tuple(value["inicio"]), "mesmo_dia": value.get("mesmo_dia", False),
               "limite": "Janela base; hora atual, energia, hora extra e piso podem mudar o orçamento real"}
              for route, data in names["ROUTES"].items() for week, value in data["intermissoes"].items()]
    events = []
    for path, text in sorted(sources.items()):
        for number, line in enumerate(text.splitlines(), 1):
            if re.match(r"\s*(?:\$ )?energia_(?:ganhar|gastar)\(", line):
                events.append({"fonte": path, "linha": number, "chamada": line.strip(),
                               "limite": "Chamada estática; condições e execução precisam ser conferidas na fonte"})
    return {"energia-acoes.csv": csv_text(actions), "energia-blocos.csv": csv_text(blocks),
            "energia-eventos.csv": csv_text(events)}


def outputs(repo):
    data = build_data(repo)
    paths = tracked_files(repo) + checkout_sources(untracked_files(repo))
    sources = {p: (repo / p).read_text(encoding="utf-8-sig") for p in paths
               if p.startswith("game/") and p.endswith(".rpy")
               and not p.startswith(("game/tests/", "game/tl/"))}
    names, _ = declarations(sources)
    assets = {a["id"]: a for a in data["assets"]}
    generated = {}
    rows = []
    for scene in data["scenes"]:
        row = {"rota": scene["route"], "fonte": scene["source"],
               "labels": " | ".join(scene["labels"]), "falas_estaticas": scene["dialogueCount"],
               "alternativas_estaticas": scene["choiceCount"], "pessoas": " | ".join(scene["characterIds"])}
        for category, column in (("background", "fundos_estaticos"), ("sprite", "sprites_estaticos"),
                                 ("audio", "audio_estatico"), ("object", "objetos_estaticos")):
            row[column] = " | ".join(a for a in scene["assetIds"] if assets[a]["category"] == category)
        row["outros_recursos_estaticos"] = " | ".join(a for a in scene["assetIds"] if assets[a]["category"]
                                                     not in ("background", "sprite", "audio", "object"))
        row["cgs_declaradas_para_labels"] = " | ".join(k for k, v in names["CGS"].items()
                                                      if v.get("momento") in scene["labels"])
        rows.append(row)
    generated["recursos-por-cena.csv"] = csv_text(rows)

    rows = [{"id": c["id"], "nome": c["name"],
             "rota": " | ".join(c["route"]) if isinstance(c["route"], list) else c["route"],
             "papel_catalogado": c["role"], "fonte": c["source"]["path"],
             "favores": " | ".join(c.get("favorIds", [])), "arquivos": " | ".join(c["assetIds"]),
             "roupas_agrupadas_catalogo": " | ".join(w["id"] for w in c["wardrobes"])}
            for c in data["characters"]]
    generated["elenco.csv"] = csv_text(rows)

    rows = [{"rota": p["route"], "poi": p["id"], "nome": p["nome"], "lugar": p.get("lugar", ""),
             "sublocal": p.get("sub", ""), "abre_semana": p.get("abre", 1),
             "fundo_base": p.get("bg", ""), "fundo_noite": p.get("bg_noite", ""),
             "fundos_por_semana": json.dumps(p.get("bg_semana", {}), ensure_ascii=False),
             "acoes_basicas": " | ".join(p.get("acoes", [])), "fonte": p.get("source", {}).get("path", "")}
            for p in data["maps"]["pois"]]
    seen = {r["poi"] for r in rows}
    for ident, p in names["FAVORES_SALAS"].items():
        if ident not in seen:
            rows.append({"rota": "compartilhada", "poi": ident, "nome": p["nome"], "lugar": p["lugar"],
                         "sublocal": p.get("sub", ""), "abre_semana": "condicional",
                         "fundo_base": "favor_sala_bg()", "fundo_noite": "favor_sala_bg()",
                         "fundos_por_semana": "{}", "acoes_basicas": "favores / acesso condicionado",
                         "fonte": "game/data/favores_mundo.rpy"})
    generated["salas.csv"] = csv_text(rows)

    rows = [{"id": ident, "nome": p["nome"], "tipo": p["tipo"], "asset_id": p.get("asset") or "",
             "pasta": p.get("pasta", ""), "fonte": "game/data/favores_historias.rpy"}
            for ident, p in names["FAVORES_HISTORIAS_ITENS"].items()]
    generated["itens-favores.csv"] = csv_text(rows)
    audio = json.loads((repo / "game/data/audio_local.json").read_text(encoding="utf-8"))
    rows = [{"fundo": bg, "musica_base": v.get("music", ""), "ambiencia_base": v.get("ambience", ""),
             "musica_por_rota": json.dumps(v.get("route_music", {}), ensure_ascii=False),
             "camadas": json.dumps(v.get("layers", []), ensure_ascii=False)} for bg, v in audio["bindings"].items()]
    generated["audio-por-fundo.csv"] = csv_text(rows)
    rows = [{"tipo": kind, "id": ident, "arquivo": "game/" + path,
             "existente": (repo / "game" / path).is_file()}
            for kind, values in audio["assets"].items() for ident, path in values.items()]
    generated["audio-recursos.csv"] = csv_text(rows)

    campaign_rows = []
    for route, title in (("saude", "Saúde"), ("startup", "Startup"), ("corporativo", "Corporativo")):
        scenes = [s for s in data["scenes"] if s["route"] == route and "/intermissoes/" not in s["source"]
                  and not Path(s["source"]).name.startswith("rota_")]
        campaign_rows.append([title + " · campanha própria", len(scenes),
                              sum(s["dialogueCount"] for s in scenes), sum(s["choiceCount"] for s in scenes)])
    for route, title in (("saude", "Saúde"), ("startup", "Startup"), ("corporativo", "Corporativo")):
        scenes = [s for s in data["scenes"] if "/intermissoes/%s/" % route in s["source"]]
        campaign_rows.append([title + " · intermissões próprias", len(scenes),
                              sum(s["dialogueCount"] for s in scenes), sum(s["choiceCount"] for s in scenes)])
    favor_rows = []
    for ident, (conclusion, steps) in names["_FAVOR_ETAPAS_HISTORIAS"].items():
        scenes = [s for s in data["scenes"] if "favor_historia_" + ident in s["labels"]
                  or (ident == "copa_aterro" and s["source"].endswith("16_campeonato.rpy"))]
        favor_rows.append([names["FAVORES"][ident]["titulo"], len(steps), sum(step[5] for step in steps),
                           sum(s["dialogueCount"] for s in scenes), sum(s["choiceCount"] for s in scenes), conclusion])
    balance = (repo / GUIDE / "balanceamento.md").read_text(encoding="utf-8")
    balance = replace_table(balance, "campaign", table(
        ["Conjunto", "Arquivos", "Falas estáticas", "Alternativas estáticas"], campaign_rows))
    balance = replace_table(balance, "favors", table(
        ["História", "Etapas-base", "Minutos-base somados", "Falas", "Alternativas", "Etapa de conclusão"], favor_rows))
    generated["balanceamento.md"] = balance
    generated.update(dialogue_outputs(data, sources))
    generated.update(activity_outputs(names, sources))
    generated.update(energy_outputs(names, sources))
    return generated, data["stats"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Confere sem escrever.")
    args = parser.parse_args()
    generated, stats = outputs(ROOT)
    different = []
    for name, text in generated.items():
        path = ROOT / GUIDE / name
        encoded = text.encode("utf-8")
        # O checkout Windows pode converter LF em CRLF sem mudar os dados.
        if not path.exists() or path.read_text(encoding="utf-8") != text.replace("\r\n", "\n"):
            different.append(name)
            if not args.check:
                path.write_bytes(encoded)
    print(json.dumps({"modo": "conferencia" if args.check else "atualizacao",
                      "diferentes": different, "cenas": stats["scenes"], "personagens": stats["characters"],
                      "lugares": stats["locations"], "pois_catalogados_por_rota": stats["pois"]}, ensure_ascii=True))
    return 1 if args.check and different else 0


if __name__ == "__main__":
    raise SystemExit(main())
