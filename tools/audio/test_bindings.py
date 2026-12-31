import json
import re
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from build_bindings import build_bindings
from build_jobs import build
from install_game import install, remap_bindings
from tools.test_audio_music_direction import rules
from tools.test_world_routine import load_init


ROOT = Path(__file__).resolve().parents[2]


class BindingTests(unittest.TestCase):
    def test_every_declared_scenario_has_existing_production_paths(self):
        manifest = json.loads((ROOT / 'game/data/audio_local.json').read_text(encoding='utf-8'))
        bindings = manifest['bindings']
        declarations = '\n'.join(p.read_text(encoding='utf-8') for p in (ROOT / 'game/data').glob('*.rpy'))
        aliases = set(re.findall(r'^image (bg [\w ]+?)\s*=', declarations, re.M))
        # O manifesto também cobre fundos selecionados dinamicamente.
        self.assertEqual(aliases - bindings.keys(), set())
        self.assertEqual(remap_bindings(bindings, manifest['assets']), bindings)

        jobs = {job['id']: job for job in build()['jobs']}
        for plan in ('audio-revisao-entrega.json', 'audio-trilhas-situacoes-jobs.json'):
            data = json.loads((ROOT / 'docs/design' / plan).read_text(encoding='utf-8'))
            jobs.update((job['id'], job) for job in data['jobs'])
        installed = {record['path']: record['source_id'] for record in manifest['files']}
        for alias, binding in bindings.items():
            music = [binding['music'], *binding['route_music'].values()]
            ambience = [binding['ambience'], *(layer['path'] for layer in binding['layers'])]
            for kind, paths in (('music', music), ('ambience', ambience)):
                for path in filter(None, paths):
                    with self.subTest(alias=alias, path=path):
                        self.assertTrue((ROOT / 'game' / path).is_file())
                        self.assertIn(path, installed)
                        self.assertIn(installed[path], jobs)
                        self.assertEqual(jobs[installed[path]]['kind'], kind)

    def test_historical_proposals_reference_production_jobs(self):
        paths = {j['path'] for j in build()['jobs']}
        for binding in build_bindings():
            references = [binding['music'], binding['ambience'], *binding['music_by_confirmed_route'].values()]
            references.extend(layer['path'] for layer in binding['conditional_layers'])
            for path in filter(None, references):
                self.assertIn(path, paths, binding['alias'])

    def test_daytime_startup_terrace_keeps_the_rooftop_sound(self):
        runtime = rules()
        resolve = runtime['rw_audio_resolve']
        assets = runtime['RW_AUDIO_ASSETS']
        self.assertEqual(resolve('bg startup_terraco_dia', 'startup', 'im_intermissao'),
                         (assets['music']['terraco'], assets['ambience']['terraco'], None))

    def test_dynamic_backgrounds_resolve_audio_without_image_attributes(self):
        runtime = rules()
        load_init('game/logic/state_time.rpy', runtime)
        runtime['renpy'] = SimpleNamespace(get_attributes=lambda *args, **kwargs: (),
                                          showing=lambda *args, **kwargs: True)
        for place in ('biblioteca', 'laboratorio', 'saude_recepcao', 'saude_atendimento', 'praia_areia'):
            for hour in (9, 15, 19):
                with self.subTest(place=place, hour=hour):
                    runtime['store'] = SimpleNamespace(cenario_local_ativo=place, game_hour=hour)
                    alias = runtime['rw_audio_background']()
                    self.assertIn(alias, runtime['RW_AUDIO']['bindings'])
                    self.assertIsNotNone(runtime['rw_audio_resolve'](alias, 'saude', 'im_intermissao'))

    def test_install_reports_missing_manifest_before_copying_assets(self):
        with patch('install_game.REPO', ROOT / 'tools/audio'), patch('install_game.shutil.copy2') as copy:
            with self.assertRaisesRegex(FileNotFoundError, 'Recupere .*audio_local.json'):
                install()
            copy.assert_not_called()

    def test_dark_cinema_does_not_start_film_sound_automatically(self):
        binding = next(b for b in build_bindings() if b['alias'] == 'bg favor_cine_sala_escura')
        self.assertIsNone(binding['music'])
        self.assertIn('projecao_ativa', binding['conditional_layers'][0]['condition'])


if __name__ == '__main__':
    unittest.main()
