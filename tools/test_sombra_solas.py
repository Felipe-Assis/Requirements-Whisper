"""Verifica inclusive poses novas ou alteradas que continuam sem dois apoios."""

import ast
import re
import unittest

import numpy as np
from PIL import Image

from tools import sombra_solas


PASTAS = ("characters", "planos_g2/pessoas", "evolucao/figurinos", "evolucao/harmonizacao", "favores/personagens")


def tem_assento(imagem):
    """Três ou mais apoios lado a lado perto do chão, numa base larga: pés de banco e pernas."""
    solido = np.asarray(imagem.getchannel("A")) > 128
    linhas = solido.any(1).nonzero()[0]
    if not len(linhas):
        return False
    base = int(linhas.max())
    varios = largura = 0
    for linha in solido[max(0, base - 560):base - 20:8]:
        bordas = np.diff(np.concatenate(([0], linha.astype(np.int8), [0])))
        trechos = [(a, b) for a, b in zip((bordas == 1).nonzero()[0], (bordas == -1).nonzero()[0]) if b - a >= 16]
        if trechos:
            varios += len(trechos) >= 3
            largura = max(largura, trechos[-1][1] - trechos[0][0])
    return varios >= 15 and largura >= 560


class SombraSolasTest(unittest.TestCase):
    def test_iara_com_envelope_apoia_os_dois_sapatos(self):
        tabela = sombra_solas.DESTINO.read_text(encoding="utf-8")
        solas = ast.literal_eval(tabela.split("define SOMBRA_SOLAS = ")[1])
        nome = "images/planos_g2/pessoas/iara_envelope.webp"
        with Image.open(sombra_solas.GAME / nome) as imagem:
            alfa = imagem.getchannel("A")
            for x, y, *_ in solas[nome]:
                self.assertGreaterEqual(alfa.getpixel((int(x), y)), 128, (x, y))

    def test_quem_traz_o_assento_tem_a_sombra_do_conjunto(self):
        """Com a sombra de quem está de pé, a mancha fica solta no vão do banco."""
        solas = ast.literal_eval(sombra_solas.DESTINO.read_text(encoding="utf-8").split("define SOMBRA_SOLAS = ")[1])
        planos = (sombra_solas.GAME / "data/sombra_planos.rpy").read_text(encoding="utf-8")
        assentos = ast.literal_eval(planos.split("define SOMBRA_ASSENTOS = ")[1]) if "define SOMBRA_ASSENTOS" in planos else {}
        motivos = (
            r"characters/(favor_ademar/poltrona|favor_lia/mesa|(favor_nina/cadeira|helena/caixa|joice/(escrivaninha|lab))_.+)",  # O chão fica fora da tela ou atrás da mesa.
            r"planos_g2/pessoas/bento_sentado",  # A sala dos animais não tem sombra de piso para ninguém.
            r"planos_g2/pessoas/(bento_passeio|dora_agachada)|characters/samuel/tampinha",  # Cachorro na guia e pose baixa, sem assento.
        )
        erradas = []
        for pasta in PASTAS:
            for caminho in (sombra_solas.GAME / "images" / pasta).rglob("*"):
                if caminho.suffix.lower() not in (".png", ".webp"):
                    continue
                nome = caminho.relative_to(sombra_solas.GAME).as_posix()
                pose = nome.removeprefix("images/").rsplit(".", 1)[0]
                if nome in assentos or any(re.fullmatch(m, pose) for m in motivos):
                    continue
                with Image.open(caminho) as imagem:
                    if imagem.size not in ((1024, 1536), (1536, 1024)) or "A" not in imagem.getbands():
                        continue
                    if re.search(r"pessoas/.*banco", pose) or tem_assento(imagem):
                        erradas.append(pose)
        objetos = (sombra_solas.GAME / "data/objetos_apoio.rpy").read_text(encoding="utf-8")
        erradas += [b for b in re.findall(r'"(images/[^"]*banco[^"]*)": \(\(', objetos) if b not in assentos]
        self.assertFalse(erradas, f"Assento sem medida em SOMBRA_ASSENTOS: {sorted(erradas)}")
        self.assertFalse(sorted(set(assentos) & set(solas)), "Assento com a sombra de quem está de pé")
        for nome, (pes, alto, corpo, calcados) in assentos.items():
            with self.subTest(nome=nome), Image.open(sombra_solas.GAME / nome) as imagem:
                alfa = np.asarray(imagem.convert("RGBA").getchannel("A")) > 128
                self.assertEqual((len(pes), bool(corpo)), (4, bool(calcados)))
                self.assertGreater(alto, 0)
                # Cada apoio da frente cai em cima do desenho; o de trás pode estar escondido.
                pontos = pes[:2] + (tuple(p[:2] for p in calcados) if calcados and "objetos/" not in nome else ())
                for x, y in pontos:
                    self.assertTrue(alfa[max(0, y - 40):y + 40, max(0, x - 40):x + 40].any(), (x, y))

    def test_todas_as_poses_de_pe_tem_apoio(self):
        tabela = sombra_solas.DESTINO.read_text(encoding="utf-8")
        solas = ast.literal_eval(tabela.split("define SOMBRA_SOLAS = ")[1])
        # Inclui trocas de expressão e figurino feitas por nome em tempo de jogo.
        excecoes = (
            r"characters/[^/]+/(mesa|sentad[oa]|cadeira|poltrona)(_.+)?",  # Sentados ou atrás da mesa.
            r"characters/(co_solicitante/campo(_serio)?|developer_requirements/recepcao|malu/mural|st_mobile/digitando)",  # Meio corpo.
            r"characters/helena/(caixa|folhas)_.+",  # Sentada com caixa ou recortada na cintura.
            r"characters/joice/(cafe|desenha|escrivaninha|hd|lab|sofa|tapete)_.+",  # Sentada.
            r"characters/(joice/selfie_neutral|malu/retorno_.+)",  # Retrato e lanche sentado.
            r"planos_g2/pessoas/(banco_vazio|.+_banco|.+_sentado|dora_agachada)",  # Móvel ou pose baixa.
        )
        faltam = []
        for pasta in PASTAS:
            for caminho in (sombra_solas.GAME / "images" / pasta).rglob("*"):
                if caminho.suffix.lower() not in (".png", ".webp"):
                    continue
                nome = caminho.relative_to(sombra_solas.GAME).as_posix()
                if nome in solas:
                    continue
                pose = nome.removeprefix("images/").rsplit(".", 1)[0]
                with Image.open(caminho) as imagem:
                    if imagem.size == (1024, 1536) and not any(re.fullmatch(e, pose) for e in excecoes):
                        faltam.append(pose)
        self.assertFalse(faltam, f"Poses sem medida nem motivo para exclusão: {sorted(faltam)}")

    def test_tabela_atualizada(self):
        self.assertTrue(
            sombra_solas.DESTINO.is_file()
            and sombra_solas.DESTINO.read_text(encoding="utf-8") == sombra_solas.gerar(),
            "A tabela de apoios mudou. Rode python tools/sombra_solas.py e confira o diff.",
        )
