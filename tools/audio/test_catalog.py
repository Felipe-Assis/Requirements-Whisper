from pathlib import Path
import tempfile
import unittest
import numpy as np
import soundfile as sf
from produce import digest, write_json
from catalog import favor_counts, load_records, make_sample, scenario_coverage


class AudioCatalogTests(unittest.TestCase):
    def test_favor_counts_include_shared_rooms_and_independent_cinema_sessions(self):
        source = '''    FAVORES_ETAPA_POI = {
        "copa": {stage: "mesa" for stage in ("combinar", "jogar", "jogar")},
        "cineclube": {"chegar": "entrada", "evento": "sala"},
    }
    for film, title in (("parque", _("Parque")), ("ponte", _("Ponte")), ("parque", _("Parque"))):
        stage = "filme_" + film
        FAVORES_ETAPA_POI["cineclube"][stage] = "sala"
'''
        self.assertEqual(favor_counts(source), (2, 6))

    def test_scenario_coverage_counts_declared_backgrounds_and_validates_all_runtime_cues(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'game').mkdir()
            (root / 'game/room.ogg').touch()
            binding = {'music': None, 'ambience': 'room.ogg',
                       'route_music': {'startup': 'route.ogg'},
                       'layers': [{'path': 'projector.ogg', 'condition': 'projecao_ativa'}]}
            report = scenario_coverage(root, {'bg sala', 'bg sem_audio'},
                                       {'bg sala': binding, 'bg dinamico': binding})
            self.assertEqual(report, {
                'scenariosDeclared': 2, 'scenariosMapped': 1, 'missingScenarios': ['bg sem_audio'],
                'missingPaths': [str(root / 'game/projector.ogg'), str(root / 'game/route.ogg')],
            })

    def test_old_laugh_recipe_is_not_listed_as_the_current_delivery(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)
            source=root/'laugh.wav'
            sf.write(source, np.ones(1000)*.1, 24000)
            job={'id':'laugh','kind':'vocalization','path':'laugh.wav',
                 'reference_sha256':'fixed','text':'[laugh]','max_seconds':1.2}
            write_json(root/'metadata/laugh.json', {'job':job,'file':str(source),
                       'sha256':digest(source),'reference_sha256':'fixed'})
            self.assertEqual(len(load_records(root,[job])),1)
            with self.assertRaises(ValueError):
                load_records(root,[dict(job,max_seconds=3.2)])

    def test_sample_is_bounded_and_preserves_the_source(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / 'source.wav'
            sf.write(source, np.sin(np.arange(16000 * 3) * .2) * .1, 16000)
            before = digest(source)
            seconds = make_sample(source, root / 'sample.ogg', 1)
            self.assertAlmostEqual(seconds, 1, places=2)
            self.assertEqual(digest(source), before)

    def test_missing_job_and_changed_delivery_are_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            jobs = [{'id': 'test', 'kind': 'ui', 'path': 'source.wav'}]
            with self.assertRaises(ValueError):
                load_records(root, jobs)
            source = root / 'source.wav'
            source.write_bytes(b'original')
            write_json(root / 'metadata/test.json', {'job': jobs[0], 'file': str(source), 'sha256': digest(source)})
            self.assertEqual(len(load_records(root, jobs)), 1)
            source.write_bytes(b'changed')
            with self.assertRaises(ValueError):
                load_records(root, jobs)
