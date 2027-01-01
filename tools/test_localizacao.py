"""Contratos estáticos dos fontes recuperados; o motor valida IDs e save/load."""
from pathlib import Path
import ast
import collections
import hashlib
import json
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
ENGLISH = ROOT / "game/tl/english"


def fala_recuperada(line):
    match = re.match(r'^(?:(\w+)(?:\s+\w+)*\s+)?("(?:\\.|[^"\\])*")(?:\s|$)', line.strip())
    if not match:
        return None
    return match[1], match[2].replace(r"\%", "%").replace("%%", "%")


def falas_originais(block):
    """Comentários `# fala` que descrevem uma fala ativa do bloco.

    Ren'Py grava o original como comentário logo antes da linha traduzida.
    Comentários seguidos só de outros comentários ou do fim do bloco (por
    exemplo, o arquivo de falas removidas no fim de um arquivo) não são fala
    executada e não entram na comparação.
    """
    linhas = [linha.strip() for linha in block.splitlines() if linha.strip()]
    falas = []
    for i, linha in enumerate(linhas):
        if not linha.startswith("# "):
            continue
        seguinte = next((l for l in linhas[i + 1:] if not l.startswith("#")), None)
        if seguinte is not None:
            falas.append(fala_recuperada(linha[2:]))
    return falas


def blocos_narrativos(text):
    return [(ident, block) for ident, block in
            re.findall(r"^translate english (\w+):\s*\n(.*?)(?=^translate english |^# Falas removidas|\Z)", text, re.M | re.S)
            if ident != "strings"]


# Em Ren’Py, [[ abre um colchete literal. O texto a seguir é traduzível.
MARCACAO = re.compile(r"\[\[|\[[^\]]+\]|\{/?[^{}]+\}")


def pares_do_bloco(block):
    """Pares (original comentado, linha ativa) de um bloco, na ordem do Ren'Py."""
    linhas = [linha.strip() for linha in block.splitlines() if linha.strip()]
    pares = []
    for i, linha in enumerate(linhas):
        if not linha.startswith("# "):
            continue
        seguinte = next((l for l in linhas[i + 1:] if not l.startswith("#")), None)
        if seguinte is not None:
            pares.append((fala_recuperada(linha[2:]), fala_recuperada(seguinte)))
    return pares


def texto_da_fala(fala):
    return ast.literal_eval(fala[1]) if fala else None


def placeholders_desatualizados(tl_text, source_text, portugues=()):
    """IDs ativos cujo original comentado ou cuja linha ativa não acompanha o roteiro.

    Esqueleto (ativo igual ao original): basta o original existir no roteiro.
    Ativo diferente do original só é aceito como tradução se não for texto
    português conhecido (roteiro, originais comentados ou `portugues`) e se
    preservar tags e interpolações do original. A heurística não reconhece
    um português antigo que não esteja em nenhuma dessas fontes.
    """
    current = {fala_recuperada(line) for line in source_text.splitlines()}
    blocos = blocos_narrativos(tl_text)
    conhecido = set(portugues)
    conhecido |= {texto_da_fala(f) for f in current if f}
    conhecido |= {texto_da_fala(original) for _i, block in blocos for original, _a in pares_do_bloco(block) if original}
    stale = []
    for identifier, block in blocos:
        for original, ativa in pares_do_bloco(block):
            if not original or not ativa:
                continue
            if original not in current:
                stale.append(identifier)
                break
            if ativa == original:
                continue
            ativo = texto_da_fala(ativa)
            if ativo in conhecido or collections.Counter(MARCACAO.findall(ativo)) != collections.Counter(MARCACAO.findall(texto_da_fala(original))):
                stale.append(identifier)
                break
    return stale


def portugues_do_snapshot():
    """Originais comentados das fontes recuperadas (português de 2026-11-09)."""
    snapshot = json.loads((ROOT / "docs/validacao/recuperacao-ingles-local.json").read_text(encoding="utf-8"))
    textos = set()
    for item in snapshot["files"]:
        for linha in item["source"].splitlines():
            if linha.strip().startswith("# "):
                fala = fala_recuperada(linha.strip()[2:])
                if fala:
                    try:
                        textos.add(texto_da_fala(fala))
                    except (ValueError, SyntaxError):
                        pass
    return textos


def strings_traduzidas():
    """`old` → `new` de todos os blocos `translate english strings`."""
    pares = {}
    for path in ENGLISH.rglob("*.rpy"):
        for old, new in re.findall(r"^    old (.+)\n    new (.+)", path.read_text(encoding="utf-8-sig"), re.M):
            pares[ast.literal_eval(old)] = ast.literal_eval(new)
    return pares


def strings_do_jogo():
    """Literais `_("...")` do jogo (fora de tl/ e tests/)."""
    textos = set()
    for path in (ROOT / "game").rglob("*.rpy"):
        rel = path.relative_to(ROOT / "game").as_posix()
        if rel.startswith(("tl/", "tests/")):
            continue
        for literal in re.findall(r'_\(("(?:\\.|[^"\\])*")\)', path.read_text(encoding="utf-8-sig")):
            textos.add(ast.literal_eval(literal))
    return textos


class LocalizacaoTests(unittest.TestCase):
    def test_parser_ignora_arquivo_de_falas_removidas_dentro_do_bloco(self):
        bloco = ('\n    # "Fala atual"\n    "Fala atual"\n\n'
                 '# Falas removidas em 2026-11-15:\n# cena_00000000  "Fala antiga"\n')
        self.assertEqual([(None, '"Fala atual"')], falas_originais(bloco))
        texto = 'translate english cena_11111111:\n' + bloco
        self.assertEqual(['cena_11111111'], [i for i, _b in blocos_narrativos(texto)])
        # Uma fala ativa com comentário divergente continua sendo detectada.
        divergente = '\n    # "Fala de antes"\n    "Fala de antes"\n'
        self.assertEqual([(None, '"Fala de antes"')], falas_originais(divergente))

    def test_placeholder_ativo_desatualizado_continua_detectado(self):
        roteiro = '    "{i}Fala nova.{/i}" id cena_aaaaaaaa\n    joana "Oi."\n'
        tl = ('translate english cena_aaaaaaaa:\n\n    # "Fala nova."\n    "{i}Fala nova.{/i}"\n\n'
              'translate english cena_bbbbbbbb:\n\n    # joana "Oi."\n    joana "Oi."\n\n'
              '# Falas removidas em 2026-11-15:\n# cena_cccccccc  "Fala removida"\n')
        # Só formatação divergente no original já é desatualização: o
        # comentário precisa acompanhar a fala; arquivo comentado não conta.
        self.assertEqual(["cena_aaaaaaaa"], placeholders_desatualizados(tl, roteiro))
        corrigido = tl.replace('# "Fala nova."', '# "{i}Fala nova.{/i}"')
        self.assertEqual([], placeholders_desatualizados(corrigido, roteiro))

    def test_placeholder_ativo_defasado_com_comentario_correto(self):
        # Caso da revisão: o original comentado acompanha o roteiro, mas a
        # linha ativa (o que o jogador vê em inglês) ficou no português antigo.
        roteiro = '    "{i}Fala nova.{/i}" id cena_aaaaaaaa\n'
        tl = 'translate english cena_aaaaaaaa:\n\n    # "{i}Fala nova.{/i}"\n    "Fala antiga."\n'
        self.assertEqual(["cena_aaaaaaaa"], placeholders_desatualizados(tl, roteiro))
        # Português antigo conhecido, mesmo preservando as tags, também é defasado.
        tl_tags = tl.replace('"Fala antiga."', '"{i}Fala antiga.{/i}"')
        self.assertEqual(["cena_aaaaaaaa"], placeholders_desatualizados(tl_tags, roteiro, {"{i}Fala antiga.{/i}"}))
        # Ativo de outra fala do roteiro não é tradução desta.
        outro = '    "{i}Fala nova.{/i}" id cena_aaaaaaaa\n    "Outra fala."\n'
        self.assertEqual(["cena_aaaaaaaa"], placeholders_desatualizados(tl.replace('"Fala antiga."', '"Outra fala."'), outro))

    def test_traducao_inglesa_legitima_continua_aceita(self):
        roteiro = '    "{i}Fala nova, [NOME_X].{/i}" id cena_aaaaaaaa\n    joana "Oi."\n'
        tl = ('translate english cena_aaaaaaaa:\n\n    # "{i}Fala nova, [NOME_X].{/i}"\n    "{i}New line, [NOME_X].{/i}"\n\n'
              'translate english cena_bbbbbbbb:\n\n    # joana "Oi."\n    joana "Hi."\n')
        self.assertEqual([], placeholders_desatualizados(tl, roteiro))
        # Esqueleto (ativo = comentário = roteiro) também passa.
        esqueleto = tl.replace('"{i}New line, [NOME_X].{/i}"', '"{i}Fala nova, [NOME_X].{/i}"')
        self.assertEqual([], placeholders_desatualizados(esqueleto, roteiro))
        # Tradução que perde tag ou interpolação do original não é aceita.
        sem_nome = tl.replace('"{i}New line, [NOME_X].{/i}"', '"{i}New line.{/i}"')
        self.assertEqual(["cena_aaaaaaaa"], placeholders_desatualizados(sem_nome, roteiro))

    def test_placeholders_narrativos_ainda_correspondem_ao_roteiro(self):
        # O acervo recuperado repete o português; revisão editorial não pode manter a fala antiga.
        stale = []
        portugues = portugues_do_snapshot()
        for path in ENGLISH.rglob("*.rpy"):
            source = ROOT / "game" / path.relative_to(ENGLISH)
            if not source.exists():
                continue
            stale += placeholders_desatualizados(path.read_text(encoding="utf-8-sig"), source.read_text(encoding="utf-8-sig"), portugues)
        self.assertEqual([], stale, "Falas recuperadas sem correspondência no roteiro atual")

    def test_atributos_do_ingles_resolvem(self):
        declarations = "\n".join(p.read_text(encoding="utf-8-sig") for p in (ROOT / "game/data").glob("*.rpy"))
        images = set(re.findall(r"^image (\w+ \w+)\s*=", declarations, re.M))
        for path in ENGLISH.rglob("*.rpy"):
            for image in re.findall(r'^\s*(developer_\w+ \w+) "', path.read_text(encoding="utf-8-sig"), re.M):
                with self.subTest(path=path.name, image=image):
                    self.assertTrue(image in images, "Imagem não declarada: " + image)

    def test_snapshot_permite_recuperar_todos_os_fontes(self):
        snapshot = json.loads((ROOT / "docs/validacao/recuperacao-ingles-local.json").read_text(encoding="utf-8"))
        self.assertEqual(36, len(snapshot["files"]))
        for item in snapshot["files"]:
            with self.subTest(path=item["path"]):
                data = item["source"].encode("utf-8-sig" if item["bom_utf8"] else "utf-8")
                self.assertEqual(item["bytes"], len(data))
                self.assertEqual(item["sha256"], hashlib.sha256(data).hexdigest())

    def test_colchete_literal_nao_esconde_interpolacoes(self):
        self.assertEqual(["{b}", "[[", "[nome]", "{/b}"], MARCACAO.findall("{b}[[prazo de [nome]]{/b}"))

    def test_interpolacoes_e_tags_das_strings_preservadas(self):
        tokens = MARCACAO
        for path in ENGLISH.rglob("*.rpy"):
            for old, new in re.findall(r"^    old (.+)\n    new (.+)", path.read_text(encoding="utf-8-sig"), re.M):
                with self.subTest(path=path.name, old=old):
                    self.assertEqual(collections.Counter(tokens.findall(ast.literal_eval(old))), collections.Counter(tokens.findall(ast.literal_eval(new))))

    def test_strings_nao_duplicam_chave_entre_arquivos(self):
        seen = {}
        for path in ENGLISH.rglob("*.rpy"):
            for old in re.findall(r"^    old (.+)", path.read_text(encoding="utf-8-sig"), re.M):
                key = ast.literal_eval(old)
                self.assertFalse(key in seen, "String repetida: %s em %s e %s" % (key, path, seen.get(key)))
                seen[key] = path

    def test_orfaos_recuperaveis_ficam_fora_do_runtime(self):
        snapshot = json.loads((ROOT / "docs/validacao/recuperacao-ingles-local.json").read_text(encoding="utf-8"))
        original = {identifier for item in snapshot["files"] for identifier in re.findall(r"^translate english (\w+):", item["source"], re.M) if identifier != "strings"}
        mapped = {item["legacy_id"] for item in snapshot["narrative_mapping"]}
        self.assertEqual(original, mapped, "Todo bloco original precisa de um destino ou de arquivamento explícito")
        active = {identifier for path in ENGLISH.rglob("*.rpy") for identifier in re.findall(r"^translate english (\w+):", path.read_text(encoding="utf-8-sig"), re.M) if identifier != "strings"}
        for item in snapshot["narrative_mapping"]:
            with self.subTest(identifier=item["legacy_id"]):
                if "current_id" in item:
                    self.assertIn(item["current_id"], active)
                else:
                    self.assertFalse(item["legacy_id"] in active)
                if item["status"] == "arquivado_revisao_narrativa":
                    self.assertNotIn("current_id", item)
                    self.assertTrue(item["previous_current_id"])
                    self.assertNotIn(item["previous_current_id"], active)
                    self.assertTrue(item["reason"].strip())

    def test_reclassificacoes_tem_historico_e_prova(self):
        snapshot = json.loads((ROOT / "docs/validacao/recuperacao-ingles-local.json").read_text(encoding="utf-8"))
        active = {identifier for path in ENGLISH.rglob("*.rpy") for identifier in re.findall(r"^translate english (\w+):", path.read_text(encoding="utf-8-sig"), re.M)}
        traduzidas = strings_traduzidas()
        jogo = strings_do_jogo()
        for item in snapshot["narrative_mapping"]:
            if item["status"] == "migrado_para_strings":
                with self.subTest(identifier=item["legacy_id"]):
                    # A fala virou texto de documento: sem bloco narrativo ativo,
                    # e cada destino existe no jogo e tem entrada traduzível.
                    self.assertNotIn("current_id", item)
                    self.assertNotIn(item["previous_current_id"], active)
                    self.assertTrue(item["reason"].strip())
                    self.assertTrue(item["destinos"])
                    for destino in item["destinos"]:
                        self.assertIn(destino, jogo, "Destino ausente do jogo")
                        self.assertTrue(traduzidas.get(destino), "Destino sem tradução de strings")
            for entrada in item.get("historico", []):
                with self.subTest(identifier=item["legacy_id"], historico=entrada.get("data")):
                    for campo in ("data", "de", "para", "motivo", "prova"):
                        self.assertTrue(entrada.get(campo), campo)
                    self.assertEqual(item["status"], item["historico"][-1]["para"]["status"])


if __name__ == "__main__":
    unittest.main()
