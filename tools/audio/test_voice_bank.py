import unittest
from build_jobs import build
from voice_bank import build_voice_jobs


class VoiceBankTests(unittest.TestCase):
    def test_reassignment_preserves_source_and_distinct_identity(self):
        choices = {"selections": {"joice": "casting__st_mentora__b",
                                   "st_mentora": "casting__st_mentora__a"},
                   'reference_sha256': {'joice': '0' * 64, 'st_mentora': '1' * 64}}
        jobs = build_voice_jobs(build(), choices)
        self.assertEqual(len(jobs), 40)
        self.assertEqual(len({j['path'] for j in jobs}), 40)
        for job in jobs:
            candidate = 'b' if job['character'] == 'joice' else 'a'
            self.assertEqual(job['reference'], f'audicao/vozes/st_mentora/{candidate}.wav')
            self.assertTrue(job['reference_text'].startswith('Ah, certo.'))
            self.assertEqual(job['reference_sha256'], choices['reference_sha256'][job['character']])

    def test_shared_reference_is_rejected(self):
        with self.assertRaises(ValueError):
            build_voice_jobs(build(), {"selections": {"joice": "casting__st_mentora__b",
                "st_mentora": "casting__st_mentora__b"}})

    def test_unknown_identity_is_rejected(self):
        with self.assertRaises(ValueError):
            build_voice_jobs(build(), {"selections": {"missing": "casting__st_mentora__b"}})


if __name__ == '__main__':
    unittest.main()
