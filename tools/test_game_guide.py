"""A contagem de fala acompanha identificadores explícitos do Ren'Py."""
import unittest
from build_game_guide import spoken_lines

class GameGuideTests(unittest.TestCase):
    def test_translation_id_does_not_hide_narration(self):
        sources = {"game/story/exemplo.rpy": 'label cena:\n    "Projeto atual." id cena_antiga\n    npc "Resposta."\n'}
        rows = spoken_lines(sources, {"npc": {}})
        self.assertEqual([("narracao", "Projeto atual."), ("npc", "Resposta.")],
                         [(r["falante"], r["texto"]) for r in rows])

if __name__ == "__main__":
    unittest.main()
