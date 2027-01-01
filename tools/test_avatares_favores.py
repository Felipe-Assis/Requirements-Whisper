import unittest
import textwrap
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]

class AvataresTest(unittest.TestCase):
    def test_identidade_falante_e_isolamento(self):
        state = SimpleNamespace(cg_ativa=None)
        current = [None]
        renpy = SimpleNamespace(get_say_image_tag=lambda: current[0], get_showing_tags=lambda layer: [])
        ns = {'store': state, 'renpy': renpy, 'rosto_vivo': lambda arquivo, tag=None: arquivo,
              'nina_retrato': lambda: 'images/characters/favor_nina/portrait.png'}
        source = (ROOT/'game/ui/styles/sprite_transforms.rpy').read_text(encoding='utf-8')
        code = source.split('init python:\n', 1)[1].split('\n# Pé no piso', 1)[0]
        exec(textwrap.dedent(code), ns)
        query = ns['retrato_remoto_na_fala']
        for cid in ('dora', 'iara', 'lia', 'guto', 'nair', 'ademar', 'nina'):
            current[0] = 'favor_' + cid
            self.assertEqual(query(), 'images/characters/favor_' + cid + '/portrait.png')
        for cid in (None, 'npc_roommate', 'joice'):
            current[0] = cid
            self.assertIsNone(query())
        current[0] = 'favor_dora'
        state.cg_ativa = 'favor_varal_chuva'
        self.assertIsNone(query())

if __name__ == '__main__':
    unittest.main()
