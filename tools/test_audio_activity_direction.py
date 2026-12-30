"""Limites de atividade e restauração de contexto, sem inicializar Ren'Py."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SHARED = {
    'learning_activities': ('exercicio_escrita', 'atividade_planejamento'),
    'ambiguidade': ('amb_atividade',),
    'rastreabilidade': ('rast_atividade',),
    'oficina_saude': ('sa_oficina_cadastro',),
    'oficina_trocado': ('st_oficina_exclusao', 'st_oficina_interface'),
    'oficina_farol': ('co_oficina_resolucao', 'co_oficina_perfis', 'co_oficina_reabertura'),
}
STORIES = (
    'act2_levantamento/scene_7_avaliacao_requisitos',
    'act3_especificacao/scene_12_especificacao_requisitos',
    'rota_startup/st_06_classificacao', 'rota_startup/st_11_inspecao',
    'rota_corporativo/co_06_avaliacao', 'rota_corporativo/co_11_inspecao',
)


def label_block(source, name):
    start = re.search(r'^label ' + re.escape(name) + r'(?:\(|:)', source, re.M).start()
    end = re.search(r'^(?:label (?!\.|' + re.escape(name) + r'_)|screen |style )', source[start + 1:], re.M)
    return source[start:start + 1 + end.start()] if end else source[start:]


class ActivityDirectionTests(unittest.TestCase):
    def test_shared_labels_restore_the_callers_activity(self):
        for filename, names in SHARED.items():
            source = (ROOT / 'game/scripts/mechanics' / (filename + '.rpy')).read_text(encoding='utf-8')
            for name in names:
                with self.subTest(label=name):
                    block = label_block(source, name)
                    self.assertIn('renpy.dynamic("rw_audio_activity")', block)
                    self.assertLess(block.index('renpy.dynamic("rw_audio_activity")'),
                                    block.index('rw_audio_activity = True'))
                    self.assertLess(block.index('rw_audio_activity = True'), block.index('call screen'))
                    self.assertNotIn('rw_audio_activity = False', block)

    def test_feedback_restores_previous_activity_instead_of_forcing_off(self):
        for filename, name, feedback in (
            ('learning_activities', 'exercicio_escrita', 'if escrita_atual["status"]'),
            ('oficina_saude', 'sa_oficina_cadastro', 'if sa_cadastro_pronto()'),
            ('oficina_farol', 'co_oficina_resolucao', 'if co_farol_testes_prontos()'),
            ('oficina_farol', 'co_oficina_perfis', 'if all(co_farol_testes'),
            ('oficina_farol', 'co_oficina_reabertura', 'if co_farol_resumo()'),
        ):
            source = (ROOT / 'game/scripts/mechanics' / (filename + '.rpy')).read_text(encoding='utf-8')
            block = label_block(source, name)
            with self.subTest(label=name):
                self.assertIn('renpy.dynamic("rw_audio_activity_before")', block)
                self.assertIn('rw_audio_activity_before = rw_audio_activity', block)
                self.assertLess(block.index('rw_audio_activity = rw_audio_activity_before'), block.index(feedback))

    def test_story_work_has_social_boundaries(self):
        for filename in STORIES:
            source = (ROOT / 'game/story' / (filename + '.rpy')).read_text(encoding='utf-8')
            moments = re.findall(r'rw_audio_direct\("(social|foco)"\)', source)
            with self.subTest(scene=filename):
                self.assertEqual(moments, ['social', 'foco', 'social'])
                # O menu de trabalho pode ter metadados (ex.: questao=...); o
                # contrato é o foco declarado antes do primeiro deles.
                trabalho = re.search(r'menu \(tipo="trabalho"[,)]', source)
                self.assertIsNotNone(trabalho)
                self.assertLess(source.index('rw_audio_direct("foco")'), trabalho.start())

    def test_social_moment_returns_before_personal_conversations(self):
        boundaries = {
            STORIES[0]: 'Vocês riem juntos',
            STORIES[1]: 'Como você reage ao processo de inspeção?',
            STORIES[2]: 'Depois do almoço',
            STORIES[3]: 'E agora uma coisa diferente',
            STORIES[4]: 'E ninguém acerta tudo de primeira.',
            STORIES[5]: 'O último é bônus.',
        }
        for filename, dialogue in boundaries.items():
            source = (ROOT / 'game/story' / (filename + '.rpy')).read_text(encoding='utf-8')
            with self.subTest(scene=filename):
                self.assertLess(source.rindex('rw_audio_direct("social")'), source.index(dialogue))


if __name__ == '__main__':
    unittest.main()
