"""Rodar com unittest discover -s <pasta da entrega 1f>, na raiz do projeto."""
import contextlib
import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import aplicar


class TestAplicador(unittest.TestCase):
    def test_falha_no_segundo_arquivo_preserva_os_dois(self):
        for metodo in ("write_text", "replace"):
            with self.subTest(metodo=metodo), tempfile.TemporaryDirectory() as pasta:
                a = Path(pasta) / "emotes.json"
                b = Path(pasta) / "emotes_cenas.json"
                a.write_bytes(b"original A")
                b.write_bytes(b"original B")
                original = getattr(Path, metodo)

                def falhar(arquivo, *args, **kwargs):
                    if arquivo.name == b.name:
                        raise OSError("falha simulada")
                    return original(arquivo, *args, **kwargs)

                with patch.object(Path, metodo, falhar), self.assertRaisesRegex(OSError, "falha simulada"):
                    aplicar.gravar({a: "novo A", b: "novo B"})
                self.assertEqual(a.read_bytes(), b"original A")
                self.assertEqual(b.read_bytes(), b"original B")
                self.assertEqual(set(Path(pasta).iterdir()), {a, b})

    def test_importa_por_id_e_recusa_lista_desatualizada(self):
        mapa = [{"id": 8, "arquivo": "a.rpy", "texto": "antes"}]
        troca = {"id": 8, "arquivo": "a.rpy", "texto_1f": "antes", "texto_1c": "depois"}
        aplicar.atualizar_textos(mapa, {"textos": [troca]})
        self.assertEqual(mapa[0]["texto"], "depois")
        with self.assertRaisesRegex(ValueError, "#8"):
            aplicar.atualizar_textos(mapa, {"textos": [troca]})

    def test_diagnostica_arquivo_ausente_falta_e_sobra(self):
        mapa = aplicar.ler(Path(__file__).with_name("mapa.json"))
        momentos = aplicar.ler(Path("game/data/emotes_cenas.json"))["momentos"]
        mapa[0]["arquivo"] = "ausente.rpy"
        momentos[1]["text"] = "Texto inesperado"
        with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(ValueError) as erro:
            aplicar.preparar(mapa, momentos)
        for trecho in ("ausente.rpy", "falta no índice", "Sobrou no índice", "Texto inesperado"):
            self.assertIn(trecho, str(erro.exception))

    def test_aceita_catalogo_com_sobra_e_identifica_sinal_ausente(self):
        mapa = aplicar.ler(Path(__file__).with_name("mapa.json"))
        momentos = aplicar.ler(Path("game/data/emotes_cenas.json"))["momentos"]
        with patch.dict(aplicar.SINAIS, {"reserva": {}}), contextlib.redirect_stdout(io.StringIO()):
            aplicar.preparar(mapa, momentos)
        mapa[0]["novo"] = "ausente"
        with self.assertRaisesRegex(ValueError, "#1 sinal ausente no catálogo: 'ausente'"):
            aplicar.preparar(mapa, momentos)
