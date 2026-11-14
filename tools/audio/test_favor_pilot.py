"""O piloto não pode substituir um raw ou gerar quinze faixas por acidente."""
import unittest
from favor_pilot import candidate_jobs


class FavorPilotTests(unittest.TestCase):
    def test_six_candidates_in_four_comparisons_with_instrumental_briefs(self):
        jobs = candidate_jobs()
        self.assertEqual(len(jobs), 6)
        self.assertEqual(len({j['id'] for j in jobs}), 6)
        self.assertEqual({j['comparison'] for j in jobs}, {'joice', 'feira', 'portfolio', 'catalogo'})
        for job in jobs:
            self.assertTrue(job['id'].startswith('music__favor_piloto_'))
            self.assertIn('no vocals', job['prompt'])
            self.assertEqual(job['seconds'], 88)
            self.assertTrue(job['path'].startswith('entrega/music/favor_piloto_'))
            self.assertNotIn('src_audio', job)
        self.assertEqual(sum(j.get('task_type') == 'cover' for j in jobs), 1)


if __name__ == '__main__':
    unittest.main()
