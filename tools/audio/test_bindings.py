import unittest
import re
from pathlib import Path
from build_bindings import build_bindings
from build_jobs import build


class BindingTests(unittest.TestCase):
    def test_every_declared_scenario_has_existing_production_paths(self):
        bindings = build_bindings()
        root = Path(__file__).resolve().parents[2]
        declarations = '\n'.join(p.read_text(encoding='utf-8') for p in (root / 'game/data').glob('*.rpy'))
        aliases = set(re.findall(r'^image (bg [\w ]+?)\s*=', declarations, re.M))
        self.assertEqual({b['alias'] for b in bindings}, aliases)
        self.assertEqual(len(bindings), len(aliases))
        paths = {j['path'] for j in build()['jobs']}
        for binding in bindings:
            for key in ('music', 'ambience'):
                if binding[key]:
                    self.assertIn(binding[key], paths, binding['alias'])
            for layer in binding['conditional_layers']:
                self.assertIn(layer['path'], paths)

    def test_dark_cinema_does_not_start_film_sound_automatically(self):
        binding = next(b for b in build_bindings() if b['alias'] == 'bg favor_cine_sala_escura')
        self.assertIsNone(binding['music'])
        self.assertIn('projecao_ativa', binding['conditional_layers'][0]['condition'])


if __name__ == '__main__':
    unittest.main()
