import unittest
from produce import clone_batch


class CloneBatchTests(unittest.TestCase):
    def test_a_batch_never_crosses_a_character_or_reference_boundary(self):
        jobs = [dict(id=str(i), character=c, reference_id=r) for i, (c, r) in enumerate(
            [('a', 'ref-a'), ('a', 'ref-a'), ('b', 'ref-b'), ('b', 'ref-new')])]
        self.assertEqual([j['id'] for j in clone_batch(jobs, 0, 4)], ['0', '1'])
        self.assertEqual([j['id'] for j in clone_batch(jobs, 2, 4)], ['2'])
        self.assertEqual([j['id'] for j in clone_batch(jobs, 0, 1)], ['0'])
