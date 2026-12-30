"""Verifica inclusive poses novas ou alteradas que continuam sem dois apoios."""

import ast
import re
import unittest

from PIL import Image

from tools import sombra_solas


class SombraSolasTest(unittest.TestCase):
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
        for pasta in ("characters", "planos_g2/pessoas", "evolucao/figurinos", "evolucao/harmonizacao", "favores/personagens"):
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
