import unittest
from favor_tracks import additional_jobs, merge_music_manifest


class FavorTracksTests(unittest.TestCase):
    def test_eight_new_families_have_distinct_seeds_and_meter_recipes(self):
        jobs = additional_jobs()
        self.assertEqual(len(jobs), 8)
        self.assertEqual(len({j['seed'] for j in jobs}), 8)
        by_name = {j['id'].removeprefix('music__'): j for j in jobs}
        self.assertEqual(by_name['favor_helena']['timesignature'], '3')
        self.assertEqual(by_name['favor_jantar']['timesignature'], '3')
        self.assertEqual(by_name['favor_varal']['timesignature'], '6')
        self.assertEqual(by_name['favor_varal']['beats_per_bar'], 3)
        for job in jobs:
            self.assertIn('no vocals', job['prompt'])
            self.assertEqual(job['seconds'], 92)

    def test_merge_preserves_places_files_and_original_manifest(self):
        old = {'assets': {'music': {'joice': 'old.ogg'}},
               'files': [{'path': 'old.ogg', 'sha256': 'old'}],
               'bindings': {'shared_gallery': {'music': 'old.ogg'}}}
        new = merge_music_manifest(old, [('favor_joice', {'path': 'audio/local/music/favor_joice.ogg', 'sha256': 'new'})])
        self.assertEqual(old['assets']['music'], {'joice': 'old.ogg'})
        self.assertEqual(new['bindings'], old['bindings'])
        self.assertEqual(len(new['files']), 2)
        self.assertEqual(merge_music_manifest(new, [('favor_joice', new['files'][1])]), new)
        with self.assertRaises(ValueError):
            merge_music_manifest(new, [('favor_joice', {'path': 'audio/local/music/favor_joice.ogg', 'sha256': 'changed'})])


if __name__ == '__main__':
    unittest.main()
