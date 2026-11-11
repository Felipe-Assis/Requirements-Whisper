import unittest
from build_jobs import build


class JobPlanTests(unittest.TestCase):
    def test_literal_speakers_use_voice_direction_instead_of_scene_source(self):
        voices = {v['id']: v for v in build()['voices']}
        self.assertIn('Médio claro e próximo', voices['neusa']['brief'])
        self.assertNotIn('Intermissão corporativa', voices['neusa']['brief'])
        self.assertIn('Médio-grave seco', voices['supervisor_noite']['brief'])
        self.assertIn('Médio suave', voices['paciente_ambulatorio']['brief'])
        self.assertIn('Médio quente', voices['sabrina']['brief'])

    def test_new_casting_requests_rio_and_individual_contrast(self):
        for voice in build()["voices"]:
            self.assertIn("Rio de Janeiro", voice["prompt"])
            self.assertIn("português europeu", voice["prompt"])
            self.assertIn(voice["brief"], voice["prompt"])

    def test_music_metadata_preserves_the_tempo_in_the_brief(self):
        jobs = {j["id"]: j for j in build()["jobs"]}
        self.assertEqual(jobs["music__startup"]["bpm"], 102)
        self.assertEqual(jobs["music__casa_noite"]["bpm"], 66)

    def test_each_person_has_its_own_pair_and_messages_are_not_voiced(self):
        plan = build()
        ids = [v["id"] for v in plan["voices"]]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertNotIn("rosa_voluntariado", ids)
        self.assertNotIn("davi_voluntariado", ids)
        for vid in ids:
            pair = [j for j in plan["jobs"] if j.get("character") == vid and j.get('candidate') in {'a', 'b'}]
            self.assertEqual({j["candidate"] for j in pair}, {"a", "b"})
        malu = next(v for v in plan["voices"] if v["id"] == "favor_malu")
        self.assertIn("Voz masculina adulta", malu["prompt"])
        self.assertIn("médio claro", malu["brief"].lower())


if __name__ == "__main__":
    unittest.main()
