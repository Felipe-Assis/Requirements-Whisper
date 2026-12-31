"""Falas da entrega não transformam convivência em aprovação técnica."""
from pathlib import Path
import re
import textwrap
import unittest

ROOT = Path(__file__).resolve().parents[1]


def falas_tecnologia(status, tecnologia):
    source = (ROOT / 'game/story/act5_implementacao/scene_21_avaliacao_final.rpy').read_text(encoding='utf-8')
    trecho = source.split('    if resultado_tech == "DevOps":', 1)[1].split('    $ cam25_foco(0.5, 0.4, 1.10, t=6.0)', 1)[0]
    trecho = '    if resultado_tech == "DevOps":' + trecho
    trecho = re.sub(r'^(\s*)doutora_[12] (".*?")(?: id \w+)?$', r'\1falas.append(\2)', trecho, flags=re.M)
    contexto = {'_sa_avaliacao': {'status': status}, 'resultado_tech': tecnologia, 'falas': []}
    exec(textwrap.dedent(trecho), contexto)
    return '\n'.join(contexto['falas'])


class DesfechoSaudeTests(unittest.TestCase):
    def test_resultado_pendente_ou_ausente_nao_recebe_elogio_tecnico(self):
        for status in ('pendente', 'revisao', 'nao_avaliado'):
            for tecnologia in ('DevOps', 'Teamwork', 'Padrao'):
                with self.subTest(status=status, tecnologia=tecnologia):
                    texto = falas_tecnologia(status, tecnologia)
                    self.assertNotIn('continuar usando, do jeito que está', texto)
                    self.assertNotIn('testaram bastante', texto)
                    self.assertNotIn('Ficou bem menos confuso', texto)
                    self.assertTrue(texto.strip())

    def test_elogio_ao_trabalho_junto_independe_do_resultado_tecnico(self):
        esperada = falas_tecnologia('consistente', 'Teamwork')
        self.assertIn('dividiram o trabalho', esperada)
        for status in ('pendente', 'revisao', 'nao_avaliado'):
            self.assertEqual(esperada, falas_tecnologia(status, 'Teamwork'))

    def test_demonstracao_consistente_recebe_fala_propria(self):
        for tecnologia in ('DevOps', 'Padrao'):
            self.assertNotEqual(falas_tecnologia('consistente', tecnologia),
                                falas_tecnologia('nao_avaliado', tecnologia))


if __name__ == '__main__':
    unittest.main()
