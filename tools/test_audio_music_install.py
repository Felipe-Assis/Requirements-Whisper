import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).parent / 'audio'))
from install_game import load_music_records, select_assets


class MusicInstallTests(unittest.TestCase):
    def setUp(self):
        base = Path('X:/dev-tmp/Requirements-Whisper/trilhas-situacoes/tests')
        base.mkdir(parents=True, exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(dir=base)
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / 'metadata').mkdir()
        (self.root / 'entrega/music').mkdir(parents=True)
        self.reference = self.root / 'reference.wav'
        self.reference.write_bytes(b'fixed source')
        self.audio = self.root / 'entrega/music/startup_foco.ogg'
        self.audio.write_bytes(b'produced audio')
        self.job = {'id': 'music__startup_foco', 'kind': 'music',
                    'path': 'entrega/music/startup_foco.ogg',
                    'src_audio': str(self.reference),
                    'src_audio_sha256': hashlib.sha256(self.reference.read_bytes()).hexdigest()}
        self.meta = {'job': self.job.copy(), 'file': str(self.audio),
                     'sha256': hashlib.sha256(self.audio.read_bytes()).hexdigest(),
                     'conditioning_reference_sha256': self.job['src_audio_sha256']}
        self.plan = self.root / 'plan.json'
        self.write()

    def write(self):
        self.plan.write_text(json.dumps({'output': str(self.root), 'jobs': [self.job]}), encoding='utf-8')
        (self.root / 'metadata/music__startup_foco.json').write_text(json.dumps(self.meta), encoding='utf-8')

    def test_loads_complete_music_with_its_provenance(self):
        self.assertEqual(load_music_records(self.plan), [self.meta])

    def test_incomplete_batch_is_rejected_before_installation(self):
        (self.root / 'metadata/music__startup_foco.json').unlink()
        with self.assertRaises(FileNotFoundError):
            load_music_records(self.plan)

    def test_changed_delivery_or_reference_is_rejected(self):
        self.audio.write_bytes(b'changed delivery')
        with self.assertRaises(ValueError):
            load_music_records(self.plan)
        self.audio.write_bytes(b'produced audio')
        self.reference.write_bytes(b'changed reference')
        with self.assertRaises(ValueError):
            load_music_records(self.plan)

    def test_stale_metadata_cannot_satisfy_a_new_direction(self):
        self.job['prompt'] = 'Different artistic direction'
        self.write()
        with self.assertRaises(ValueError):
            load_music_records(self.plan)

    def test_curated_signal_survives_later_excerpt_candidates(self):
        records = [{'job': {'id': name, 'kind': 'ui', 'runtime_preferred': preferred}}
                   for name, preferred in [('ui__favor_complete', False),
                                            ('ui__favor_complete__warm', True),
                                            ('ui_excerpt__favor_complete__01', False)]]
        selected = select_assets(records)
        self.assertEqual(selected['ui']['favor_complete']['job']['id'], 'ui__favor_complete__warm')
