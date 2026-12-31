"""O que options.rpy deixa fora do pacote não pode ser aberto pelo jogo."""
from fnmatch import fnmatchcase
import hashlib
import json
from pathlib import Path
import re
import unittest

RAIZ = Path(__file__).resolve().parents[1]
JOGO = RAIZ / 'game'
FORA = [p for p in re.findall(r"build\.classify\('(game/(?:audio|images)/[^']+)', None\)",
                              (JOGO / 'options.rpy').read_text(encoding='utf-8'))]
MANIFESTO = json.loads((JOGO / 'data/audio_local.json').read_text(encoding='utf-8'))


def fora(nome):
    return any(fnmatchcase('game/' + nome, p.replace('**', '*')) for p in FORA)


class PacoteTests(unittest.TestCase):
    def test_sons_fora_do_pacote_tocam_por_outro_arquivo(self):
        trocas = MANIFESTO['legacy_sfx']
        for destino in trocas.values():
            self.assertTrue((JOGO / destino).is_file(), destino)
            self.assertFalse(fora(destino), destino)
        citados = set()
        for arquivo in [*JOGO.rglob('*.rpy'), *(JOGO / 'data').glob('*.json')]:
            if 'tests' not in arquivo.parts and arquivo.name != 'options.rpy':
                citados.update(re.findall(r'audio/[^"\'\\]+?\.(?:ogg|mp3|wav)', arquivo.read_text(encoding='utf-8-sig')))
        self.assertGreater(len(citados), 1000)
        for nome in citados:
            if fora(nome):
                self.assertIn(nome, trocas)

    def test_efeitos_que_o_mapa_procura_tem_troca_no_pacote(self):
        mapa = (JOGO / 'data/mapa_cidade.rpy').read_text(encoding='utf-8')
        sons = set(re.findall(r'"(audio/[^"]+)"', mapa))
        self.assertIn('audio/effects/bus.ogg', sons)
        for nome in sons:
            troca = MANIFESTO['legacy_sfx'].get(nome, nome)
            self.assertTrue((JOGO / troca).is_file(), troca)
            self.assertFalse(fora(troca), troca)

    def test_quem_procura_um_som_pergunta_pela_troca(self):
        for arquivo in JOGO.rglob('*.rpy'):
            if 'tests' not in arquivo.parts:
                texto = arquivo.read_text(encoding='utf-8-sig')
                self.assertNotRegex(texto, r'loadable\((?:som|chegada|MAPA_SOM\w*|"audio/effects)', arquivo)

    def test_as_duas_stay_focused_sao_a_mesma_gravacao(self):
        a, b = [(JOGO / p).read_bytes() for p in next(t for t in MANIFESTO['legacy_sfx'].items() if 'office_focused_2' in t[0])]
        self.assertEqual(hashlib.sha256(a).digest(), hashlib.sha256(b).digest())

    def test_arte_antiga_nao_e_citada(self):
        self.assertTrue(fora('images/_deprecated/quarto_manha.png'))
        for arquivo in [*JOGO.rglob('*.rpy'), *(JOGO / 'data').glob('*.json')]:
            if arquivo.name != 'options.rpy':
                self.assertNotIn('images/_deprecated', arquivo.read_text(encoding='utf-8-sig'), arquivo)


if __name__ == '__main__':
    unittest.main()
