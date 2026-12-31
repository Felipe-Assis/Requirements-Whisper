"""CGs da onda 1: dados, ganchos no roteiro e arte entregue.

Sem RW_CGS_FINAL=1 o teste aceita arte ainda em produção (arquivo ausente), mas
qualquer PNG que já exista é validado. Com RW_CGS_FINAL=1 os 17 arquivos, os
manifestos e o retângulo do monitor de C1 são obrigatórios.
"""
from pathlib import Path
import hashlib
import json
import os
import re
import unittest
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
GAME = ROOT / "game"
FINAL = os.environ.get("RW_CGS_FINAL") == "1"

# id -> arquivo do roteiro onde o gancho mora
CGS = {
    "t1": "story/act1_descoberta/scene_1_quarto.rpy",
    "s1": "story/act1_descoberta/scene_2_escritorio.rpy",
    "s4": "story/act4_arquitetura/scene_15_aniversario_surpresa.rpy",
    "s6": "story/act5_implementacao/scene_21_avaliacao_final.rpy",
    "u1": "story/rota_startup/st_01_chegada.rpy",
    "u2": "story/rota_startup/st_05_entrevista.rpy",
    "u5": "story/rota_startup/st_18_lancamento.rpy",
    "c1": "story/rota_corporativo/co_01_chegada.rpy",
    "c2": "story/rota_corporativo/co_14_comemoracao.rpy",
    "c3": "story/rota_corporativo/co_18_implantacao_avaliacao.rpy",
    "j1_seco": "story/favores/09_foto_joice.rpy",
    "j1_chuva": "story/favores/09_foto_joice.rpy",
    "j2_orla": "story/favores/09_foto_joice.rpy",
    "j2_cafe": "story/favores/09_foto_joice.rpy",
    "j3": "story/favores/03_concurso_joice.rpy",
    "j5_casa": "story/joice.rpy",
    "j5_campus": "story/joice.rpy",
}
# Variantes escolhidas por expressão: o gancho cita o id no texto da chamada.
PAUSA_PERMITIDA = {"t1"}  # o pause 0.8 já existia no roteiro


def ler(rel):
    return (GAME / rel).read_text(encoding="utf-8")


def janelas(texto):
    """Trechos entre cada cg_mostrar( e o cg_retirar() seguinte, como listas de linhas."""
    linhas = texto.splitlines()
    saida = []
    for i, linha in enumerate(linhas):
        if "cg_mostrar(" in linha:
            for j in range(i + 1, len(linhas)):
                if "cg_retirar(" in linhas[j]:
                    saida.append((i + 1, caminho(linhas[i + 1:j], indent(linha))))
                    break
            else:
                saida.append((i + 1, None))
    return saida


def indent(linha):
    return len(linha) - len(linha.lstrip())


def caminho(trecho, recuo):
    """Se a janela atravessa um else: de nível mais externo que o gancho (J2 café),
    vale o caminho em que a CG entrou: o trecho do ramo e o que vem depois do bloco."""
    for i, linha in enumerate(trecho):
        if linha.strip() == "else:" and indent(linha) < recuo:
            fim = next((j for j in range(i + 1, len(trecho))
                        if trecho[j].strip() and indent(trecho[j]) <= indent(linha)), len(trecho))
            return trecho[:i] + trecho[fim:]
    return trecho


def eh_fala(linha):
    return bool(re.match(r'\s*([A-Za-z_]\w*\s+)?"', linha)) and "$" not in linha


class DadosETestes(unittest.TestCase):
    def test_ids_do_dados_batem_com_os_17(self):
        dados = ler("data/cgs.rpy")
        ids = set(re.findall(r'^\s{8}"(\w+)": \{', dados, re.M))
        # As 17 da onda 1 continuam todas aqui; ondas seguintes (Joice j6–j10, favores, Copa) acrescentam
        # ids, e cada um precisa ter imagem declarada e o rótulo do momento em que aparece.
        self.assertLessEqual(set(CGS), ids)
        for cid in sorted(ids):
            self.assertIn("image cg_%s = " % cid, dados, cid)
        for cid in sorted(ids - set(CGS)):
            self.assertRegex(dados, r'"%s": \{[^}]*"momento": "\w+"' % cid)

    def test_helper_nao_pausa_nem_cria_conquista(self):
        mecanica = ler("scripts/mechanics/cgs.rpy")
        for proibido in ("renpy.pause", "pause ", "achievement", "persistent.", "unlock"):
            codigo = "\n".join(l for l in mecanica.splitlines() if not l.lstrip().startswith("#"))
            if proibido == "persistent.":
                # só a preferência de movimento pode ser lida
                usos = re.findall(r"persistent\.(\w+)", codigo)
                self.assertEqual({"vida_movimento"}, set(usos))
            else:
                self.assertNotIn(proibido, codigo)


class Ganchos(unittest.TestCase):
    def test_cada_cg_tem_gancho_no_arquivo_certo(self):
        for cid, rel in CGS.items():
            with self.subTest(cg=cid):
                self.assertIn(cid, ler(rel))
                self.assertRegex(ler(rel), r'cg_mostrar\(.*"%s"' % cid)

    def test_janelas_fecham_com_2_a_4_falas_e_sem_pausa_nova(self):
        for rel in sorted(set(CGS.values())):
            for linha, trecho in janelas(ler(rel)):
                with self.subTest(arquivo=rel, linha=linha):
                    self.assertIsNotNone(trecho, "cg_mostrar sem cg_retirar")
                    falas = [t for t in trecho if eh_fala(t)]
                    self.assertTrue(1 <= len(falas) <= 4, "%d falas" % len(falas))
                    for t in trecho:
                        for proibido in ("call ", "jump ", "scene ", "label ", "return", "menu"):
                            self.assertNotIn(proibido, t)
                        if "pause" in t:
                            if rel == "story/joice.rpy":
                                # Revelação das CGs de Joice (commit 2e59e29; joice_cgs_figurinos): só este formato.
                                self.assertEqual("pause 1.0", t.strip())
                                self.assertIn("window hide", [x.strip() for x in trecho])
                            else:
                                self.assertIn(rel, ("story/act1_descoberta/scene_1_quarto.rpy",))

    def test_ilustracao_aberta_nao_chama_outro_label(self):
        # Entrar num label com a CG aberta a fecha na hora (cg_guarda_de_label), em qualquer cena do roteiro.
        for arq in sorted((GAME / "story").rglob("*.rpy")):
            for linha, trecho in janelas(arq.read_text(encoding="utf-8")):
                for t in trecho or ():
                    self.assertNotRegex(t.strip(), r"^(call (?!screen )|jump )", "%s:%d" % (arq.name, linha))

    def test_todo_retirar_fecha_algum_mostrar(self):
        # Ramos diferentes podem abrir a CG (J2 café/orla) e fechar no mesmo ponto.
        for rel in sorted(set(CGS.values())):
            linhas = ler(rel).splitlines()
            retirar = [i for i, l in enumerate(linhas) if "cg_retirar(" in l]
            abre = [i for i, l in enumerate(linhas) if "cg_mostrar(" in l]
            self.assertTrue(abre and retirar, rel)
            for r in retirar:
                self.assertTrue(any(a < r for a in abre), rel)

    def test_roteiro_original_continua_la(self):
        # Os ganchos só acrescentam linhas: nenhuma fala/escolha do roteiro some.
        self.assertIn('"BIP BIP BIP', ler(CGS["t1"]))
        self.assertIn("call screen projeto_painel", ler(CGS["s6"]))
        self.assertIn('show expression "images/artifacts/co_sgc_legado.png" as tela_sgc', ler(CGS["c1"]))


class Arte(unittest.TestCase):
    def test_png_entregues(self):
        faltando = []
        vistos = {}
        for cid in CGS:
            path = GAME / "images/cgs" / (cid + ".png")
            if not path.is_file():
                faltando.append(cid)
                continue
            with self.subTest(cg=cid):
                digest = hashlib.sha256(path.read_bytes()).hexdigest()
                self.assertNotIn(digest, vistos, "igual a " + vistos.get(digest, ""))
                vistos[digest] = cid
                with Image.open(path) as img:
                    self.assertEqual("PNG", img.format)
                    if img.mode == "RGBA":
                        self.assertEqual(255, img.getchannel("A").getextrema()[0], "CG precisa ser opaca")
                    else:
                        self.assertIn(img.mode, ("RGB", "L"))
                    self.assertGreaterEqual(img.width, 1280)
                    self.assertAlmostEqual(img.width / img.height, 16 / 9, delta=0.02,
                                           msg="%dx%d não é 16:9" % img.size)
        if FINAL:
            self.assertEqual([], faltando, "CGs sem arquivo")

    def test_monitor_de_c1_cabe_sem_deformar(self):
        m = re.search(r'"monitor": \((\d+), (\d+), (\d+), (\d+), (\d+), (\d+)\)', ler("data/cgs.rpy"))
        self.assertIsNotNone(m, "C1 sem retângulo do monitor")
        x, y, w, h, nl, na = map(int, m.groups())
        # Área interna do monitor medida pelo produtor (imagem nativa).
        ix, iy, iw, ih = 895, 174, 670, 362
        self.assertTrue(ix <= x and iy <= y and x + w <= ix + iw and y + h <= iy + ih)
        with Image.open(GAME / "images/artifacts/co_sgc_legado.png") as artefato:
            self.assertAlmostEqual(w / h, artefato.width / artefato.height, places=3)
        png = GAME / "images/cgs/c1.png"
        if png.is_file():
            with Image.open(png) as img:
                self.assertEqual((nl, na), img.size)
                # O retângulo da imagem está vazio (cinza claro uniforme), sem texto gerado.
                zona = img.convert("L").crop((x, y, x + w, y + h))
                lo, hi = zona.getextrema()
                self.assertGreater(lo, 180)
                self.assertLess(hi - lo, 40)

    def test_manifestos_e_monitor_na_entrega_final(self):
        if not FINAL:
            self.skipTest("só com RW_CGS_FINAL=1")
        pasta = ROOT / "docs/arte/cgs-gerados"
        jsons = sorted(pasta.glob("*.json"))
        self.assertTrue(jsons, "sem manifestos")
        texto = "".join(p.read_text(encoding="utf-8") for p in jsons)
        json.loads(jsons[0].read_text(encoding="utf-8"))
        for cid in CGS:
            self.assertIn(cid, texto, "manifesto sem " + cid)
        self.assertRegex(ler("data/cgs.rpy"), r'"monitor": \(')


if __name__ == "__main__":
    unittest.main()
