import unittest
from build_jobs import build
from voice_bank import build_voice_jobs


class VoiceBankTests(unittest.TestCase):
    def test_reassignment_preserves_source_and_distinct_identity(self):
        choices = {"selections": {"joice": "casting__st_mentora__b",
                                   "st_mentora": "casting__st_mentora__a"},
                   'reference_sha256': {'joice': '0' * 64, 'st_mentora': '1' * 64}}
        jobs = build_voice_jobs(build(), choices)
        self.assertEqual(len(jobs), 52)
        self.assertEqual(len({j['path'] for j in jobs}), 52)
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

    def test_delegated_choice_is_not_reported_as_an_individual_author_choice(self):
        choices = {'selections': {'favor_malu': 'casting__favor_malu__c'},
                   'selection_details': {'favor_malu': {'authority': 'delegated_direction'}},
                   'reference_sha256': {'favor_malu': 'a'*64}}
        jobs = build_voice_jobs(build(), choices)
        self.assertEqual(len(jobs), 26)
        self.assertTrue(all(j['selection_authority']=='delegated_direction' for j in jobs))
        self.assertTrue(all(j['reference'].endswith('/c.wav') for j in jobs))

    def test_laugh_styles_use_supported_nonverbal_tags_and_fixed_identity(self):
        choices = {'selections': {'favor_malu': 'casting__favor_malu__c'},
                   'reference_sha256': {'favor_malu': 'a'*64}}
        jobs = build_voice_jobs(build(), choices)
        laughs = {j['reaction']: j for j in jobs if j['kind']=='vocalization'}
        self.assertTrue({'risadinha', 'risada_contida', 'risada_aberta'} <= laughs.keys())
        for job in laughs.values():
            self.assertTrue(all(token in {'[laugh]', '[chuckle]', '[sigh]'} for token in job['text'].split()))
            self.assertEqual(job['reference_id'], 'casting__favor_malu__c')


if __name__ == '__main__':
    unittest.main()
