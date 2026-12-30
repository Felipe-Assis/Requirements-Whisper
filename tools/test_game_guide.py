"""Falas e atividades acompanham a sintaxe das fontes Ren'Py."""
import csv
import io
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_story_docs
from build_game_guide import activity_outputs, spoken_lines

class GameGuideTests(unittest.TestCase):
    def test_translation_id_does_not_hide_narration(self):
        sources = {"game/story/exemplo.rpy": 'label cena:\n    "Projeto atual." id cena_antiga\n    npc "Resposta."\n'}
        rows = spoken_lines(sources, {"npc": {}})
        self.assertEqual([("narracao", "Projeto atual."), ("npc", "Resposta.")],
                         [(r["falante"], r["texto"]) for r in rows])

    def test_help_option_keeps_question_condition_boolean_grade_and_feedback(self):
        source = '''label atividade:
    if pronto:
        npc "Como classificar?"
        menu (tipo="trabalho"):
            "Requisito funcional." (ajuda=True) if pode_responder:
                $ decisao("classificacao", True)
                npc "Descreve o comportamento."
            "Restrição técnica." if alternativa:
                $ decisao("classificacao", False)
                npc "Releia o comportamento."
'''
        with patch.object(build_story_docs, 'read', return_value=source):
            output = activity_outputs({'ROUTES': {}}, {'game/story/exemplo.rpy': source})
        rows = list(csv.DictReader(io.StringIO(output['perguntas-e-respostas.csv'].lstrip('\ufeff')), delimiter=';'))
        self.assertEqual(['Requisito funcional.', 'Restrição técnica.'], [r['opcao'] for r in rows])
        self.assertEqual(['True', 'False'], [r['gabarito_declarado'] for r in rows])
        self.assertEqual('if pronto; visível se pode_responder', rows[0]['contexto'])
        self.assertEqual('Como classificar?', rows[0]['pergunta'])
        self.assertEqual('Descreve o comportamento.', rows[0]['feedback_literal'])
        self.assertIn('decisao("classificacao", True)', rows[0]['efeitos'])

    def test_help_option_does_not_disappear_from_quiz_answer_key(self):
        source = '''label quiz:
    menu (tipo="trabalho"):
        "Qual alternativa?"
        "Desenvolver testes antes do código." (ajuda=True):
            $ acertos_quiz += 1
        "Pular os testes.":
            pass
'''
        with patch.object(build_story_docs, 'read', return_value=source):
            output = activity_outputs({'ROUTES': {}}, {'game/story/quiz.rpy': source})
        rows = list(csv.DictReader(io.StringIO(output['perguntas-e-respostas.csv'].lstrip('\ufeff')), delimiter=';'))
        self.assertEqual(['Qual alternativa?'] * 2, [r['pergunta'] for r in rows])
        self.assertEqual(['Correta no quiz: soma 1', 'Incorreta no quiz: soma 0'],
                         [r['gabarito_declarado'] for r in rows])

    def test_percent_escapes_in_dialogue_and_activity_text(self):
        source = r'''label atividade:
    npc "Ver a janela em 95%%." id janela_01 with (fade if anima() else None)
    menu (tipo="trabalho"):
        "Sobre o ajuste de 2,7\%?"
        "Janela 95%%, com um \"limite\"":
            npc "O ajuste foi de 2,7\%."
'''
        sources = {"game/story/atividade.rpy": source}
        self.assertEqual(
            ["Ver a janela em 95%.", "Sobre o ajuste de 2,7%?", "O ajuste foi de 2,7%."],
            [row["texto"] for row in spoken_lines(sources, {"npc": {}})],
        )
        with patch.object(build_story_docs, "read", return_value=source):
            output = activity_outputs({"ROUTES": {}}, sources)
        rows = list(csv.DictReader(io.StringIO(output["perguntas-e-respostas.csv"].lstrip("\ufeff")), delimiter=";"))
        self.assertEqual(
            ("Ver a janela em 95%.", "Sobre o ajuste de 2,7%?", 'Janela 95%, com um "limite"', "O ajuste foi de 2,7%."),
            tuple(rows[0][field] for field in ("enunciado_anterior", "pergunta", "opcao", "feedback_literal")),
        )

if __name__ == "__main__":
    unittest.main()
