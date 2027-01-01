"""Inventário por lugar: referências literais e seletores dinâmicos ficam distintos."""
import hashlib
import json
import re
from pathlib import Path
try:
    from .catalog_occurrences import enrich_occurrences
except ImportError:
    from catalog_occurrences import enrich_occurrences

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/arte/catalogo-final-elenco-copa-2026-11-13"
FAMILY_PLACES = {
    "republica": ["Cozinha da República", "Quarto atual protagonista", "Entrada República"],
    "predio_projeto": ["Copa Polo", "Fachada Polo", "Festa Polo ativa", "Escritório Polo cotidiano", "Arquivo", "Reunião Polo", "Servidores", "Biblioteca", "Laboratório"],
    "praca_campus": ["Sala campus", "Entrada campus", "Praça feira", "Praça cotidiana"],
    "instituto": ["Fachada Instituto", "Atendimento clínico", "Validação Saúde", "Recepção clínica"],
    "bandejao": ["Bandejão universitário"],
    "casarao": ["Café térreo Casarão", "Fachada Casarão", "Reunião Casarão", "Copa interna Casarão", "Coworking", "Terraço Startup", "Sala vidro / entrevista Startup", "Escada Casarão"],
    "cafe_esquina": ["Café da esquina"], "orla": ["Praia / areia", "Orla calçadão"],
    "aterro": ["Parque do Aterro", "Abrigo Aterro"],
    "torre_vertice": ["Café térreo Torre", "Escritório Compasso", "Copa interna Torre", "Reunião Torre / CAB", "Fachada Torre", "Hall elevador"],
    "aceleradora": ["Demo day / auditório"], "subestacao": ["Central Farol atual"],
    "casa_joice": ["Casa de Joice", "Jardim Joice"],
    "academia": ["Estúdio academia", "Recepção academia"],
    "cineclube": ["Foyer cinema", "Auditório cinema: vazio/público"],
    "galeria": ["Balcão galeria", "Bancada galeria", "Corredor galeria", "Salão da mostra"],
    "mercado": ["Ateliê Mercado"],
    "pontes": ["Fachada Pontes", "Pontes sala de fazer", "Pontes sala comum / plantão"],
}


def avatar_dialogue_refs(person, source_lines):
    helper = "game/ui/styles/sprite_transforms.rpy"
    if not any(s == helper and ('"' + person + '"') in line for s, _, line, _ in source_lines):
        return []
    if not any(s == "game/data/favores_historias.rpy" and
               ('image="' + person + '"') in line for s, _, line, _ in source_lines):
        return []
    speech = re.compile(r'^\s*' + re.escape(person) + r'\s+"')
    return [{"path": s, "line": n, "scope": scope, "text": line.strip(), "declaration": False}
            for s, n, line, scope in source_lines if s.startswith("game/story/") and speech.match(line)]


def main():
    raw = (ROOT / "docs/catalogo/integral-data.js").read_text(encoding="utf-8")
    atlas = json.loads(raw.split("=", 1)[1].strip().rstrip(";"))
    audit = json.loads((ROOT / "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json").read_text(encoding="utf-8"))
    backgrounds = {x["path"]: x for x in audit["backgrounds"]}
    assets = {x["path"]: x for x in atlas["assets"]}
    registry_path = ROOT / "docs/arte/localidades-final-2026-11-12/registro-imagens.json"
    registry = json.loads(registry_path.read_text(encoding="utf-8")) if registry_path.exists() else {}
    places = atlas["maps"]["locations"]
    sources = {}
    for p in sorted((ROOT / "game").rglob("*.rpy")):
        if "tests" not in p.parts and "_deprecated" not in p.parts and "tl" not in p.parts:
            sources[p.relative_to(ROOT).as_posix()] = p.read_text(encoding="utf-8-sig").splitlines()
    declarations = {}
    source_lines = []
    for path, lines in sources.items():
        scope = ""
        for n, line in enumerate(lines, 1):
            if re.match(r"\s*(label |def |screen )", line):
                scope = line.strip().split(":")[0]
            if not line.lstrip().startswith("#"):
                source_lines.append((path, n, line, scope))
            m = re.match(r'\s*image\s+(.+?)\s*=(.*)', line)
            if m:
                for asset in re.findall(r'["\'](images/[^"\']+)["\']', m[2]):
                    declarations.setdefault("game/" + asset, []).append(m[1])
    rows = []
    for file in sorted((ROOT / "game").rglob("*")):
        if not file.is_file() or file.suffix.lower() not in {".png", ".jpg", ".jpeg", ".webp", ".svg"} or any(p in {"cache", "saves"} for p in file.parts):
            continue
        path = file.relative_to(ROOT).as_posix()
        a, b = assets.get(path, {}), backgrounds.get(path, {})
        aliases = sorted(set(declarations.get(path, []) + a.get("aliases", []) + registry.get(path, [])))
        search_names = aliases + [v[3:] for v in aliases if v.startswith("bg ")]
        alias_pattern = re.compile(r"(?<![\w])(?:" + "|".join(map(re.escape, search_names)) + r")(?![\w])") if search_names else None
        family = b.get("family", "Abrigo Aterro" if file.stem == "aterro_abrigo_exposicao" else "")
        refs = []
        key_literal = re.compile(r"[\"']" + re.escape(file.stem) + r"[\"']") if "/characters/" not in path and file.stem not in {"neutral", "positive", "thinking", "portrait", "serious"} else None
        for source, n, line, scope in source_lines:
            if path[5:] in line or (alias_pattern and alias_pattern.search(line)) or (key_literal and key_literal.search(line)):
                refs.append({"path": source, "line": n, "scope": scope, "text": line.strip(), "declaration": bool(re.match(r"\s*(image |define )", line))})
        lids = [lid for lid, families in FAMILY_PLACES.items() if family in families]
        if family == "Refeitórios Polo/Torre":
            lids = ["torre_vertice" if "torre" in file.stem else "predio_projeto"]
        for poi in atlas["maps"]["pois"]:
            if any("bg " + str(poi.get(k, "")) in aliases for k in ("bg", "bg_noite")):
                lids.append(poi["lugar"])
        dynamic = []
        if file.parent.name in {"copa_tomas", "copa_danilo", "copa_renato"}:
            family = {"copa_tomas": "Tomás", "copa_danilo": "Danilo", "copa_renato": "Renato"}[file.parent.name] + " · " + file.stem.replace("_", " ")
            alias = file.parent.name + " " + file.stem
            aliases = sorted(set(aliases + [alias]))
            refs += [{"path": s, "line": n, "scope": scope, "text": line.strip(), "declaration": False}
                     for s, n, line, scope in source_lines
                     if s.startswith("game/story/") and re.match(r"\s*show " + re.escape(alias) + r"(?:\s|$)", line)]
            lids = ["aterro"]
            dynamic.append({"source": "game/data/campeonato.rpy", "selector": "COPA_POSES → renpy.image", "reach": "Uniformes esportivos A/B finais; quatro encontros nas semanas 3–7, condicionados à agenda e às decisões. Não são os estudos civis superados."})
        if file.stem == "copa_cartao" or file.stem.startswith("copa_aterro"):
            lids = ["aterro"]
        if file.stem in {"copa_aterro_dia", "copa_aterro_poente", "copa_aterro_noite"}:
            family = "Copa do Aterro · abrigo seco"
        if file.stem.startswith("varal_impressao_"):
            lids = ["aterro"]
            dynamic.append({"source": "game/scripts/mechanics/materiais_cenas.rpy", "selector": "varal_periodos / varal_exposicao_layout", "reach": "Rodízio com troca confirmada: três fotos; história: tarde; segunda etapa pendente: nenhuma. Cena e mapa projetam a corda em alturas diferentes; consulta não gasta tempo/energia nem entrega item. Reflexo de Iara continua visualmente ambíguo."})
        avatars = {"favor_dora": ("Dora", "aterro"), "favor_iara": ("Iara", "aterro"),
                   "favor_lia": ("Lia", "republica"), "favor_guto": ("Guto", "republica"),
                   "favor_nair": ("Dona Nair", "praca_campus"), "favor_ademar": ("Seu Ademar", "cineclube"),
                   "favor_nina": ("Nina", "mercado")}
        avatar = avatars.get(file.parent.name) if file.name == "portrait.png" and "/characters/" in path else None
        if file.parent.name in avatars and file.name != "portrait.png":
            lids = [avatars[file.parent.name][1]]
            family = avatars[file.parent.name][0] + " · " + file.stem.replace("_", " ")
        if avatar:
            speech_refs = avatar_dialogue_refs(file.parent.name, source_lines)
            refs += speech_refs
            family = "Retrato de " + avatar[0]
            lids = [avatar[1]]
            if speech_refs:
                dynamic.append({"source": "game/ui/styles/sprite_transforms.rpy",
                                "selector": "retrato_remoto_na_fala → " + file.parent.name,
                                "reach": "Retrato na moldura quando não há corpo local, inclusive apresentação remota. Corpo presente, narração, outro falante e CG ativa suprimem o retrato; horário e acesso pertencem à etapa do favor."})
        for poi in atlas["maps"]["pois"]:
            if any(poi.get(k) and "bg " + str(poi[k]) in aliases for k in ("bg", "bg_noite")):
                dynamic.append({"source": "game/logic/intermissao.rpy", "selector": "im_poi_bg(" + poi["id"] + ")", "reach": "im_pois → im_visitar/im_executar → im_mostrar_local; POI " + poi["id"] + " em " + poi["lugar"] + "; disponibilidade/horário definidos pela agenda e estado, não acesso irrestrito"})
        if file.stem == "portrait" and any('"portrait"' in r["text"] for r in refs):
            dynamic.append({"source": "game/scripts/mechanics/contacts_screen.rpy", "selector": "AMIGOS_DATA[contato].portrait", "reach": "Grade de contatos após desbloquear contato; disponibilidade decide clique, não remove retrato da grade"})
        if path == "game/images/mapa/cidade_base.png":
            dynamic.append({"source": "game/scripts/mechanics/mapa_screen.rpy", "selector": "MAPA_CIDADE base", "reach": "Mapa gráfico aberto pelo jogador; alternativa em lista preservada para fonte ampliada"})
        if "/characters/" in path:
            person = file.parent.name
            calls = [(s, n, line, scope) for s, n, line, scope in source_lines
                     if any((fn + '("' + person + '"') in line for fn in ("favor_historia_pessoa", "npc_sprite")) and ('"' + file.stem + '"') in line]
            for s, n, line, scope in calls:
                refs.append({"path": s, "line": n, "scope": scope, "text": line.strip(), "declaration": False})
            if calls:
                dynamic.append({"source": "game/data/favores_historias.rpy", "selector": "favor_historia_pessoa / npc_sprite", "reach": "Chamadas exatas de personagem/expressão listadas; etapas e escolhas na história governam presença, npc_sprite prefere roupa de retorno após encontro registrado"})
        if "/mapa/lugares/" in path:
            lids = [file.stem] if file.stem in {p["id"] for p in places} else []
            dynamic.append({"source": "game/scripts/mechanics/mapa_screen.rpy", "selector": "MAPA_CIDADE pasta_lugares + lugar", "reach": "im_mapa_estado → screen mapa; estado da localidade decide exibição/acesso"})
        if "/mapa/icones/" in path:
            dynamic.append({"source": "game/scripts/mechanics/mapa_screen.rpy", "selector": "MAPA_CIDADE pasta_icones + icone", "reach": "Ícone de ação/POI; comum às três rotas"})
        if "/favores/" in path and not family and refs:
            dynamic.append({"source": "game/data/favores_historias.rpy", "selector": "favor_historia_asset / favor_asset_composto", "reach": "Chave exata nas ocorrências; imagens/objetos dependem da ação e decisão da história, não são todos simultâneos"})
        if "/cgs/" in path and refs:
            dynamic.append({"source": "game/data/cgs.rpy", "selector": "cg_mostrar / registro CG", "reach": "Chamadas e seletores por chave nas ocorrências; luz e condições não equivalem a abertura irrestrita"})
        if "/favores/personagens/celina_" in path:
            lids = ["cineclube"]
            dynamic.append({"source": "game/logic/celina_cena.rpy", "selector": "celina_mostrar(roupa, gesto)", "reach": "História cineclube: preparo/sessão × acolher/conferir/explicar; visita comum usa preparo/conferir"})
        if family in {"Parque do Aterro", "Coworking", "Café da esquina", "Café térreo Casarão", "Café térreo Torre"}:
            dynamic.append({"source": "game/logic/cenarios_novos.rpy", "selector": "cenario_cafe_luz", "reach": "im_poi_bg → im_mostrar_local / im_interior; variantes por relógio, chuva contextual preservada"})
        if file.stem.startswith("transicao_"):
            dynamic.append({"source": "game/logic/cenarios_novos.rpy", "selector": "cenario_transicao", "reach": "im_deslocar → im_trajeto_telas; horário de chegada, meio e bairros; elevador entre andares e calçada fora Botafogo/Laranjeiras retornam cartão"})
            mode = file.stem[len("transicao_"):].split("_")[0]
            bairros = {j[k] for j in atlas["maps"]["journeys"] if j["mode"] == mode for k in ("from", "to")}
            if mode == "calcada": bairros = {"laranjeiras", "botafogo"}
            if mode == "campus": bairros = {"cidade_universitaria"}
            lids += [p["id"] for p in places if p["bairro"] in bairros]
            if mode == "escada": lids += ["casarao", "cafe_esquina"]
            if mode == "elevador": lids += ["torre_vertice"]
        if family in {"Copa Polo", "Reunião Polo", "Copa interna Casarão", "Escritório Polo cotidiano", "Escritório Compasso"}:
            dynamic.append({"source": "game/logic/intermissao.rpy", "selector": "im_poi_bg", "reach": "POI e relógio: _manha/_tarde/_noite; mesa/baia aberta usa _ocupado. Base vazia preservada para cenas/fallback, não substituir todos os usos."})
        if "joice" in path and any(v in path for v in ("characters/", "figurinos/")):
            dynamic.append({"source": "game/logic/joice.rpy", "selector": "joice_roupa / joice_sprite", "reach": "Semana+POI escolhem roupa; JOICE_LOOKS_ATIVOS permite casual_preto s2 café e praia s7 praça. Gestos pertencem ao look, não são roupas adicionais; fallback campus preservado."})
        if family.startswith("Fachada ") and any(x in file.stem for x in ("empresa_exterior", "fachada_instituto", "casarao_exterior", "torre_vertice_exterior")):
            dynamic.append({"source": "game/logic/cenarios_novos.rpy", "selector": "cenario_fachada", "reach": "im_deslocar → cenario_chegada ao mudar de lugar; time_period na chegada; sem custo extra"})
        if family in {"Biblioteca", "Laboratório", "Praia / areia", "Atendimento clínico", "Recepção clínica"}:
            dynamic.append({"source": "game/logic/cenarios_novos.rpy", "selector": "cenario_arquivo / cenario_exibir", "reach": "POIs e cenas clínicas condicionais; biblioteca até20h, laboratório livre diurno/aula reservada; clínica somente Saúde; praia até20h"})
        if family and ("/favores/bg/" in path or "/evolucao/joice/" in path):
            dynamic.append({"source": "game/logic/favores_mundo.rpy", "selector": "favor_sala_bg / _favor_noturno", "reach": "POI → im_visitar → im_interior; acesso condicionado à semana, bloco e reserva da sala"})
        if "joice" in path.lower() and not family:
            lids += ["casa_joice", "praca_campus", "orla", "galeria"]
        cg_places = {"j6_campus": ["predio_projeto"], "j7_casual_preto": ["cafe_esquina"], "j8_chuva": ["casa_joice"], "j9_casa": ["casa_joice"], "j9_casa_noite": ["casa_joice"], "j10_praia": ["praca_campus"], "j2_cafe": ["cafe_esquina"], "j2_cafe_noite": ["cafe_esquina"], "j2_orla": ["orla"], "j1_seco": ["casa_joice"], "j1_chuva": ["casa_joice"], "j5_casa": ["casa_joice"], "j5_campus": ["predio_projeto"]}
        cg_places.update({"j2_cafe_seco": ["cafe_esquina"], "j2_cafe_seco_noite": ["cafe_esquina"],
                          "favor_mostra": ["aceleradora"], "favor_cineclube": ["cineclube"],
                          "favor_portfolio": ["galeria"], "favor_catalogo": ["galeria"],
                          "favor_academia": ["academia"], "favor_voluntariado": ["pontes"],
                          "favor_animais": ["pontes"], "favor_prova": ["predio_projeto"],
                          "favor_feira": ["praca_campus"], "favor_feira_noite": ["praca_campus"],
                          "favor_jantar": ["republica"], "favor_varal_chuva": ["aterro"],
                          "favor_varal_chuva_noite": ["aterro"], "favor_campus_avesso": ["predio_projeto"]})
        if "/cgs/" in path and file.stem in cg_places:
            lids = cg_places[file.stem]
        if file.stem.startswith("foto_joice_cafe_"):
            lids = ["cafe_esquina"]
        if file.stem.startswith(tuple(lugar + "_exterior_" for lugar in ("republica", "aceleradora", "bandejao", "cafe_esquina", "mercado", "cineclube", "galeria", "academia"))):
            lugar = file.stem.split("_exterior_")[0]
            lids = [lugar]
            family = "Fachada " + {"republica": "República", "aceleradora": "Aceleradora", "bandejao": "Bandejão", "cafe_esquina": "Café da esquina", "mercado": "Mercado", "cineclube": "Cineclube", "galeria": "Galeria", "academia": "Academia"}[lugar]
            dynamic.append({"source": "game/logic/cenarios_novos.rpy", "selector": "cenario_fachada(" + lugar + ")",
                            "reach": "im_deslocar → cenario_chegada; República também no retorno im_ir_para_casa. Uma visita por lugar/período; dia reutiliza base diurna, noite usa arte própria. Sem custo adicional."})
        if file.stem == "pontes_arranjo_dois_turnos":
            lids = ["pontes"]
        if file.stem == "aterro_abrigo_noite":
            lids = ["aterro"]
            family = "Abrigo Aterro"
            dynamic.append({"source": "game/logic/favores_mundo.rpy", "selector": "favor_sala_bg / _favor_noturno",
                            "reach": "Abrigo às 18h ou depois; respeita bloco e agenda existentes. Camada de fotos segue composição e retorno, sem exposição antecipada."})
        if "/favores/cinema/" in path:
            lids = ["cineclube"]
            dynamic.append({"source": "game/scripts/mechanics/cinema_projecao.rpy", "selector": "programa do cinema", "reach": "Quadro da sessão alternativa, disponível somente após autorização; confirmar registro e avanço na projeção, não apenas imagem no catálogo"})
        if file.stem == "copa_casarao_tarde":
            dynamic = []
        # Nome "old" pode ser o artefato que a cena realmente apresenta.
        # Só o arquivamento físico exclui um arquivo do acervo atual.
        archive = "_deprecated" in file.parts
        kind = "cenário" if family else "personagem" if any(v in path for v in ("characters/", "personagens/", "sprites/", "figurinos/")) else "CG" if "/cgs/" in path else "mapa" if "/mapa/" in path else "objeto"
        if not path.startswith("game/images/"): kind = "interface"
        if "transicao_" in file.stem: kind = "transição"
        if family.startswith("Fachada "): kind = "fachada"
        if avatar: kind = "personagem"
        if "/characters/" in path: kind = "personagem"
        if not lids:
            for ref in refs:
                for poi in atlas["maps"]["pois"]:
                    if ('"' + poi["id"] + '"') in ref["text"]:
                        lids.append(poi["lugar"])
        uses = [r for r in refs if not r["declaration"] and not r["path"].startswith("game/data/")]
        if file.stem.startswith("cartoes_mostra_"):
            dynamic.append({"source": "game/data/favores_historias.rpy", "selector": "favor_historia_asset('cartoes_mostra')", "reach": "favor_historia_mostra: três cores compostas na consulta dos cartões; depois recordação somente se aceita"})
            lids = ["praca_campus"]
        status = "histórico _deprecated" if archive else "seletor dinâmico; alcance descrito" if dynamic else "referência de runtime; conferir chamada" if uses else "alias apenas declarado" if aliases else "acervo sem consumidor demonstrado"
        rows.append({"path": path, "sha256": hashlib.sha256(file.read_bytes()).hexdigest(), "family": family,
                     "aliases": aliases, "localities": sorted(set(lids)), "kind": kind, "archived": archive, "use_status": status,
                     "references": refs, "dynamic": dynamic, "period": b.get("time_note", "Conforme cena e estado; não inferir horário apenas pelo nome."),
                     "reach": "seletor dinâmico identificado" if dynamic else "consumidor estático identificado; condições preservadas nas ocorrências" if uses else "declaração/reserva; confirmar alcance",
                     "pending": "" if uses or dynamic or archive else "Conferir seletor ou cena antes de integrar/arquivar; ausência literal não prova desuso."})
        if not uses and not dynamic and not archive:
            rows[-1]["decision"] = "Preservar como reserva sem uso demonstrado; não acrescentar objeto, gesto ou ação apenas para consumir o arquivo."
        else:
            rows[-1]["decision"] = "Histórico separado" if archive else "Manter consumidor e condições existentes; correções específicas documentadas."
    source_places = {}
    for row in rows:
        if row["family"]:
            for ref in row["references"]:
                if ref["path"].startswith("game/story/"):
                    source_places.setdefault(ref["path"], set()).update(row["localities"])
    for row in rows:
        if not row["localities"]:
            row["localities"] = sorted({lid for ref in row["references"] for lid in source_places.get(ref["path"], [])})
    occurrence_counts = enrich_occurrences(ROOT, rows, sources)
    data = {"scope": "Todos os arquivos de imagem em game, exceto cache/saves; interface separada dos assets narrativos. Alcance estático e dinâmico discriminados, não playtest de campanha. Associação indireta por arquivo de cena não significa presença simultânea.", "places": places, "assets": rows, "occurrence_counts": occurrence_counts,
            "counts": {"files": len(rows), "archived": sum(r["archived"] for r in rows), "pending": sum(bool(r["pending"]) for r in rows)}}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "matriz-uso.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (ROOT / "docs/catalogo/localidades-data.js").write_text("window.RW_LOCALITIES = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
    lines = ["# Matriz de uso por localidade", "", data["scope"], "", "| Arquivo | Tipo / lugares | Aliases | Alcance | Pendência |", "|---|---|---|---|---|"]
    for row in rows:
        lines.append("| " + " | ".join([row["path"], row["kind"] + " / " + ", ".join(row["localities"]), ", ".join(row["aliases"]), "Histórico" if row["archived"] else row["reach"], row["pending"]]) + " |")
    (OUT / "matriz-uso.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(data["counts"])


if __name__ == "__main__":
    main()
