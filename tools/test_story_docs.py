"""Índices de roteiro devem revelar conteúdo novo e preservar a prosa."""

from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from tools import build_story_docs as stories


class StoryDocsTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="story-docs-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        (self.root / "game/story").mkdir(parents=True)
        (self.root / "docs/roteiros").mkdir(parents=True)

    def write(self, name, text):
        path = self.root / name
        path.write_text(text, encoding="utf-8")
        return path

    def test_new_story_with_label_requires_documentation(self):
        self.write("game/script.rpy", "label start:\n    return\n")
        self.write("game/story/nova.rpy", "label nova:\n    return\n")
        self.write("game/story/tela.rpy", "screen tela():\n    pass\n")
        self.write("docs/roteiros/abertura.md", "<!-- story-docs:begin game/script.rpy -->\n<!-- story-docs:end -->\n")
        self.assertEqual(["game/story/nova.rpy"], stories.uncovered_sources(self.root))

    def test_condition_does_not_leak_to_next_label(self):
        self.write("game/story/opcoes.rpy", 'label a:\n    if flag:\n        return\nlabel b:\n    menu:\n        "Aceitar":\n            return True\n')
        with patch.object(stories, "ROOT", self.root):
            option = stories.menus("game/story/opcoes.rpy")[0]
        self.assertEqual(("b", "", "Aceitar"), option[1:4])

    def test_update_changes_index_without_replacing_editorial_text(self):
        self.write("game/story/nova.rpy", "label nova:\n    return\n")
        document = self.write("docs/roteiros/nova.md", "Texto autoral.\n<!-- story-docs:begin game/story/nova.rpy -->\nAntigo\n<!-- story-docs:end -->\nConclusão autoral.\n")
        with patch.object(stories, "ROOT", self.root):
            self.assertTrue(stories.update_document(document))
        updated = document.read_text(encoding="utf-8")
        self.assertTrue(updated.startswith("Texto autoral.\n"))
        self.assertTrue(updated.endswith("Conclusão autoral.\n"))
        self.assertNotIn("Antigo", updated)


if __name__ == "__main__":
    unittest.main()
