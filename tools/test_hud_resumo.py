"""Avisos aguardam o resumo, sem cobrir o título nem perder eventos."""
import ast
import textwrap
from pathlib import Path
from types import SimpleNamespace
import unittest


class ResumoHudTests(unittest.TestCase):
    def setUp(self):
        source = Path('game/scripts/mechanics/hud_faixa.rpy').read_text(encoding='utf-8')
        source = source.split('init 10 python:\n', 1)[1].split('\nstyle hud_chip', 1)[0]
        source = '\n'.join(line for line in source.splitlines() if not line.strip() or line.startswith('    '))
        tree = ast.parse(textwrap.dedent(source))
        names = {'hud_avisos_esperam'}
        assignments = {'HUD_TELAS_QUE_PAUSAM', 'HUD_TELAS_COM_AVISOS'}
        nodes = [node for node in tree.body if
                 isinstance(node, ast.FunctionDef) and node.name in names or
                 isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id in assignments for t in node.targets)]
        self.at_list = []
        self.ns = dict(store=SimpleNamespace(cg_ativa=None, rw_pausa=False), artefato_tela='artefato_tela',
            renpy=SimpleNamespace(get_screen=lambda name: name == 'im_resumo', get_showing_tags=lambda layer: ['imagem'],
                                  get_at_list=lambda tag, layer: self.at_list),
            sala_modal_por_cima=lambda allowed: 'im_resumo' not in allowed)
        exec(compile(ast.Module(body=nodes, type_ignores=[]), '<hud>', 'exec'), self.ns)

    def test_summary_pauses_notice_queue(self):
        self.assertTrue(self.ns['hud_avisos_esperam']())

    def test_map_and_interior_continue_hosting_notices(self):
        for name in ('im_mapa', 'im_interior'):
            self.ns['renpy'].get_screen = lambda candidate, name=name: candidate == name
            self.ns['sala_modal_por_cima'] = lambda allowed, name=name: name not in allowed
            self.assertFalse(self.ns['hud_avisos_esperam']())

    def test_scene_artifact_and_dramatic_pause_hold_notices(self):
        self.ns['renpy'].get_screen = lambda name: False
        self.ns['sala_modal_por_cima'] = lambda allowed: False
        self.assertFalse(self.ns['hud_avisos_esperam']())
        self.at_list = ['artefato_tela']
        self.assertTrue(self.ns['hud_avisos_esperam']())
        self.at_list = None
        self.ns['store'].rw_pausa = True
        self.assertTrue(self.ns['hud_avisos_esperam']())


if __name__ == '__main__':
    unittest.main()
