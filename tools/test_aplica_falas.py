"""Testes do aplicador H10, sem executar Ren'Py nem alterar o projeto."""

from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from tools import aplica_falas as h


def proposta(n=2, antigo="Oi!", novo="Olá!", quem="bia"):
    return h.Proposta("lote", "story/cena.rpy", n, quem, antigo, novo)


def casar(p, base, atual):
    _, t, erro = next(h.localizar([p], h.ler_roteiro(base), h.ler_roteiro(atual)))
    return erro or t.linha


class Casamento(unittest.TestCase):
    def test_ramo_de_menu_e_locutor_nao_dependem_da_linha(self):
        raw = '''label cena:
    menu:
        "Sim":
            bia "Oi!"
        "Não":
            bia "Oi!"
'''
        atual = "# outra linha\n" + raw.replace('bia "Oi!"', 'jo "Oi!"', 1)
        self.assertEqual(casar(proposta(6), raw, atual), 7)
        self.assertIn("divergente", casar(proposta(4), raw, atual))
        self.assertIn("divergente", casar(proposta(6), raw, raw.replace("Não", "Talvez")))

    def test_repeticao_vizinhas_e_ambiguidade(self):
        raw = 'label cena:\n    bia "Oi!"\n    jo "E aí?"\n    bia "Oi!"\n'
        self.assertEqual(casar(proposta(4), raw, "\n\n" + raw), 6)
        self.assertIn("ambígua", casar(proposta(), raw, raw + raw))
        self.assertIn("ambígua", casar(proposta(), raw[:raw.index("    jo")], raw))

    def test_cabecalho_de_menu_com_e_sem_locutor(self):
        raw = '''label favor_conta_sopa_chamar_joice:
    menu (tipo="conversa"):
        favor_guto "Se tiver mais alguém de fora em quem você confia, pode chamar. Cabe."
        "Chamar":
            bia "Oi!"
    menu:
        "Quem?"
        "Joice":
            pass
'''
        fala, opcao, resposta, pergunta, outra = h.ler_roteiro(raw)
        self.assertEqual(fala.id, "favor_conta_sopa_chamar_joice_f521b9ee")
        self.assertEqual(resposta.id, h.ler_roteiro('label favor_conta_sopa_chamar_joice:\n    bia "Oi!"')[0].id)
        for t in (opcao, pergunta, outra):
            self.assertIsNone(t.id)

    def test_divergencia_ou_ja_aplicada(self):
        raw = 'label cena:\n    bia "Oi!"'
        for atual in (raw.replace("Oi!", "Oi?"), raw.replace("cena", "outra")):
            self.assertIn("divergente", casar(proposta(), raw, atual))
        self.assertEqual(casar(proposta(), raw, raw.replace("Oi!", "Olá!")), 2)
        with self.assertRaisesRegex(ValueError, "TSV"):
            casar(proposta(1), raw, raw)

    def test_protecoes(self):
        for antes, depois in (("[A]", "[B]"), ("[A] [A]", "[A]"), ("[player_name] [A]", "Oi"),
                              ("[player_name]", "[A]"), ("Oi", "[NOME_ST_ESTUDANTE]"),
                              ("Oi", "Olá [player_name]"), ("{b}a{/b}", "a"), ("a", "a ["),
                              ("a", 'ele disse "oi"'), ("a", "a\\"), ("a", "a\\q"), ("a", "5%"),
                              ("a", "a\njump fim"), ("a", "a\u2028jump fim")):
            with self.subTest(depois=depois):
                self.assertIsNotNone(h.validar(antes, depois))
        self.assertIsNone(h.validar("[A] {i}oi{/i}", r'[A] {i}\"oi\" 10\% ou 20%%{/i}'))
        self.assertIsNone(h.validar("[player_name], oi [A]", "Oi [A]"))
        self.assertIsNotNone(h.validar("[player_name], oi", "Oi", so_texto=True))
        self.assertIsNone(h.validar("[player_name], oi [player_name]", "Oi [player_name]", so_texto=True))

    def test_id_real_sufixo_local_e_id_explicito(self):
        fala = '    developer_requirements "Eu sou a [NOME_DEVELOPER_REQUIREMENTS], engenheira de software responsável pela parte de requisitos desse projeto."\n'
        raw = '\ufefflabel scene_2_escritorio:\n' + fala * 2 + 'label .local:\n    bia "Oi!" id mantido\n    bia "Oi!"'
        a, b, c, d = h.ler_roteiro(raw)
        self.assertEqual(a.id, "scene_2_escritorio_6fc90154")
        self.assertEqual(b.id, a.id + "_1")
        self.assertEqual(c.id, "mantido")
        self.assertTrue(d.id.startswith("scene_2_escritorio_local_"))
        self.assertEqual(h.trocar('    bia "Oi!" id mantido', c, proposta(), {"mantido"}),
                         '    bia "Olá!" id mantido')
        self.assertEqual(h.trocar('    bia "Oi!"', d, proposta(), set()), '    bia "Olá!"')
        self.assertEqual(h.codigo(r'Ele disse \"10\%\"'), r'"Ele disse \"10%%\""')
        self.assertEqual(h.codigo(r'Ol\u00e1'), '"Olá"')

    def test_fontes_e_prioridades(self):
        ps = h.carregar()
        self.assertEqual(len({p.chave for p in ps}), 4554 + 42 + 2)
        self.assertEqual(sum(p.origem.startswith("R11") for p in ps), 301)
        self.assertEqual(sum(p.origem == "R10" for p in ps), 17)
        nomes = [p for p in ps if p.so_texto and "[player_name]" in p.antes]
        self.assertEqual(len(nomes), 6)
        self.assertTrue(all("[player_name]" in p.depois for p in nomes))
        self.assertTrue(next(p for p in ps if p.chave == "story/interiores/rede.rpy:61").depois.startswith(
            "Conseguiram fechar! Mas nada"))
        for p in ps:
            if (p.arquivo, p.linha) in h.D5:
                raw = f'label inicio:\n' + "\n" * (p.linha - 2) + f'    {p.locutor} "{p.antes}"'
                self.assertIn("D5", casar(p, raw, raw))
                self.assertEqual(casar(p, raw, raw.replace(p.antes, p.depois)), p.linha)


class Aplicacao(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.game = Path(tmp.name).resolve() / "game"
        for pasta in ("story", "data", "tl/english", "tests"):
            (self.game / pasta).mkdir(parents=True)
        self.path = self.game / "story/cena.rpy"
        self.recibo = self.game.parent / "recibo.json"
        self.tl = self.game / "tl/english/cena.rpy"
        self.voz = self.game / "data/audio_voice_cues.json"
        for nome in h.INDICES:
            (self.game / "data" / nome).write_bytes(b"[]\n")

    def test_bia_so_vira_variavel_se_for_o_nome_padrao_do_projeto(self):
        p = next(p for p in h.carregar() if p.chave == "story/rota_startup/st_05_entrevista.rpy:123")
        base = h.ler_roteiro('label cena:\n' + '\n' * 121 + f'    {p.locutor} "{p.antes}"')
        for nome, erro in (("Bia", None), ("Ana", "interpolação alterada")):
            (self.game / "data/character_names.rpy").write_text(f'define NOME_ST_ESTUDANTE = _("{nome}")')
            self.assertEqual(next(h.localizar([p], base, base, self.game))[2], erro)

    def test_conferir_aplicar_e_desfazer(self):
        base = 'label cena:\n    bia "Oi!" # comentário\n    menu:\n        "Sim":\n            pass\n'
        self.path.write_bytes(("\n" + base).replace("\n", "\r\n").encode())
        self.voz.write_bytes(b'[{"character":"bia","source":"game/story/cena.rpy:2","text":"Oi!"}]\n')
        ident = h.ler_roteiro(base)[0].id
        self.tl.write_bytes(f'translate english {ident}:\n    bia "Hi!"\ntranslate english strings:\n    old "Sim"\n    new "Yes"\n'.encode())
        teste = self.game / "tests/espera.rpy"
        teste.write_bytes(b'    advance until "Oi!"\n')
        originais = {p: p.read_bytes() for p in (self.path, self.voz, self.tl, teste)}
        ps = [proposta(), proposta(4, "Sim", "Claro", "menu")]
        with redirect_stdout(StringIO()):
            mudancas, erros, detalhes = h.conferir(self.game, ps, {"story/cena.rpy": base})
        self.assertFalse(erros)
        self.assertEqual(originais, {p: p.read_bytes() for p in originais})
        self.assertIn("espera.rpy:1", detalhes["esperas"][0])
        h.registrar(self.game, self.recibo, mudancas, detalhes)
        h.aplicar(mudancas)
        self.assertIn(f'bia "Olá!" id {ident} # comentário\r\n'.encode(), self.path.read_bytes())
        self.assertIn(b'"Claro":\r\n', self.path.read_bytes())
        self.assertIn(b'old "Claro"\n    new "Yes"', self.tl.read_bytes())
        voz = json.loads(self.voz.read_bytes())[0]
        self.assertEqual((voz["source"], voz["text"]), ("game/story/cena.rpy:3", "Olá!"))
        self.assertEqual(teste.read_bytes(), originais[teste])
        modificado = self.path.read_bytes()
        self.path.write_bytes(b"outra frente")
        with self.assertRaisesRegex(ValueError, "outra edição"):
            h.desfazer(self.game, self.recibo)
        self.path.write_bytes(modificado)
        h.desfazer(self.game, self.recibo)
        self.assertEqual(originais, {p: p.read_bytes() for p in originais})

    def test_esperas_em_casos_e_funcoes_com_palavra_cortada(self):
        teste = self.game / "tests/casos.rpy"
        teste.write_text('("evento", "Ainda temos os cart")\n', encoding="utf-8")
        tools = self.game.parent / "tools"
        tools.mkdir()
        (tools / "test_cena.py").write_text("esperar('os cartaze')\n", encoding="utf-8")
        p = proposta(antigo="Ainda temos os cartazes?", novo="Sobrou algum?")
        esperas = list(h.esperas(self.game, [(p, None)]))
        self.assertEqual([e.split()[0] for e in esperas], ["tests/casos.rpy:1", "tools/test_cena.py:1"])

    def test_falha_no_segundo_arquivo_reverte_o_primeiro(self):
        self.path.write_bytes(b"A")
        with self.assertRaisesRegex(ValueError, "mudou"):
            h.aplicar({self.path: ("A", "B"), self.voz: ("divergente", "C")})
        self.assertEqual(self.path.read_bytes(), b"A")
        self.assertEqual(self.voz.read_bytes(), b"[]\n")

    def test_retorno_continua_apos_bloqueio_e_preserva_edicao_posterior(self):
        a, b, c, d = [self.path.with_name(nome + ".rpy") for nome in "abcd"]
        mudancas = {p: ("antes", "depois") for p in (a, b, c, d)}
        for path in mudancas:
            path.write_bytes(b"antes")
        h.registrar(self.game, self.recibo, mudancas, {})
        substituir = h.os.replace

        def falhar(tmp, path):
            if path == d:
                b.write_bytes(b"outra frente")
                raise PermissionError("falha inicial")
            if path == c and path.read_bytes() == b"depois":
                raise PermissionError("em uso")
            substituir(tmp, path)

        with patch.object(h.os, "replace", falhar), self.assertRaisesRegex(OSError, "falha inicial.*recibo"):
            h.aplicar(mudancas)
        self.assertEqual([p.read_bytes() for p in mudancas], [b"antes", b"outra frente", b"depois", b"antes"])
        b.write_bytes(b"antes")
        h.desfazer(self.game, self.recibo)
        self.assertEqual(c.read_bytes(), b"antes")

    def test_recibo_invalido(self):
        for texto in ("{", "[]", "{}", '{"arquivos":[]}', '{"arquivos":{"story/cena.rpy":{}}}'):
            with self.subTest(texto=texto), self.assertRaisesRegex(ValueError, "Recibo inválido"):
                self.recibo.write_text(texto)
                h.desfazer(self.game, self.recibo)

    def test_recibo_nao_pode_sair_das_pastas_reservadas(self):
        self.recibo.write_text(json.dumps({"arquivos": {"story/../tests/outra.rpy": {}}}))
        with self.assertRaisesRegex(ValueError, "Caminho inválido"):
            h.desfazer(self.game, self.recibo)

    def test_traducao_compartilhada_exige_trocar_todos_os_usos(self):
        base = 'label cena:\n    menu:\n        "Sim":\n            pass\n'
        self.path.write_bytes(base.encode())
        self.tl.write_bytes(b'translate english strings:\n    old "Sim"\n    new "Yes"\n')
        outra = self.game / "story/outra.rpy"
        ps = [proposta(3, "Sim", "Claro", "menu")]
        for uso in (base, 'define resposta = _("Sim")', "define resposta = _('Sim')"):
            outra.write_bytes(uso.encode())
            with self.assertRaisesRegex(ValueError, "outra.rpy.*Sim"):
                h.conferir(self.game, ps, {"story/cena.rpy": base})
        outra.write_bytes(base.encode())
        ps.append(h.Proposta("lote", "story/outra.rpy", 3, "menu", "Sim", "Claro"))
        with redirect_stdout(StringIO()):
            mudancas, erros, _ = h.conferir(self.game, ps, {p.arquivo: base for p in ps})
        self.assertFalse(erros)
        self.assertIn('old "Claro"', mudancas[self.tl][1])

    def test_menu_nao_duplica_traducao_de_outro_arquivo(self):
        self.tl.write_bytes(b'translate english strings:\n    old "Sim"\n    new "Yes"\n')
        self.tl.with_name("outra.rpy").write_bytes(
            b'translate english strings:\n    old "Claro"\n    new "Sure"\n')
        with self.assertRaisesRegex(ValueError, "tradução já existe"):
            h.traducoes(self.game, {"Sim": "Claro"}, {})

    def test_deixa_repetida_em_outro_ramo_nao_muda_de_dono(self):
        base = 'label cena:\n    bia "Oi!"\nlabel outra:\n    bia "Oi!"\n'
        self.path.write_bytes(base.encode())
        self.voz.write_bytes(b'[{"character":"bia","source":"game/story/cena.rpy:4","text":"Oi!"}]')
        with redirect_stdout(StringIO()):
            mudancas, erros, _ = h.conferir(self.game, [proposta()], {"story/cena.rpy": base})
        self.assertFalse(mudancas)
        self.assertEqual(erros["referência ambígua no índice"], [proposta()])


if __name__ == "__main__":
    unittest.main()
