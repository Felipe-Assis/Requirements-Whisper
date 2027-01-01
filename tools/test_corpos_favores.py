"""Contrato CPU do lote integrado; não substitui composição no SDK."""
import re
import textwrap
import unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
CONSUMERS = {'nair': '04_feira', 'ademar': '06_cineclube', 'nina': '03_concurso_joice',
             'dora': '07_varal', 'iara': '07_varal', 'lia': '05_jantar', 'guto': '05_jantar'}
GESTURES = ('neutral', 'explicando', 'reacao', 'alternativo_neutral',
            'alternativo_explicando', 'alternativo_reacao')

class CorposTest(unittest.TestCase):
    def test_guto_foot_compensation_uses_pixel_coordinates(self):
        script = (ROOT/'game/story/favores/05_jantar.rpy').read_text(encoding='utf8')
        feet = {'neutral':1487, 'explicando':1517, 'reacao':1499,
                'alternativo_neutral':1488, 'alternativo_explicando':1498, 'alternativo_reacao':1503}
        # Primeira visita (jantar_guto) e volta (jantar_guto_pia): em cada uma, as poses pisam na mesma linha.
        for transform, prefix in (('jantar_guto',''),('jantar_guto_pia','alternativo_')):
            body = script.split('transform '+transform+'(apoio=0):',1)[1]
            expression = body.split('ypos ',1)[1].split('\n',1)[0]
            zoom = float(body.split('zoom ',1)[1].split('\n',1)[0])
            positions = []
            for pose in (prefix+'neutral',prefix+'explicando',prefix+'reacao'):
                offset = int(re.search(r'show favor_guto '+pose+r' at '+transform+r'\((\d+)\)',script).group(1))
                ypos = eval(expression, {'int':int,'round':round}, {'apoio':offset})
                self.assertIs(type(ypos),int)  # Ren'Py interpreta float como fração da tela.
                positions.append(ypos-(1536-feet[pose])*zoom)
            self.assertLessEqual(max(positions)-min(positions),1.0)

    def test_every_delivered_pose_has_production_consumer(self):
        definitions = (ROOT/'game/data/favores_corpos.rpy').read_text(encoding='utf8')
        for cid, script in CONSUMERS.items():
            source = (ROOT/('game/story/favores/'+script+'.rpy')).read_text(encoding='utf8')
            for gesture in GESTURES:
                with self.subTest(cid=cid, gesture=gesture):
                    path = 'images/characters/favor_'+cid+'/'+gesture+'.png'
                    self.assertTrue((ROOT/'game'/path).is_file())
                    self.assertIn('image favor_'+cid+' '+gesture+' = "'+path+'"', definitions)
                    # A roupa de Nina fora do concurso sai de um lugar só (gente_nina, logic/gente_cidade.rpy).
                    uso = (r'gente_nina\("'+gesture.split('_')[1]+'", ' if cid == 'nina' and gesture.startswith('alternativo_')
                           else 'show favor_'+cid+' '+gesture+' at ')
                    self.assertRegex(source, r'(?m)^\s+(\$ )?'+uso)

    def test_local_body_suppresses_portrait_but_remote_does_not(self):
        state = SimpleNamespace(cg_ativa=None)
        showing = []
        renpy = SimpleNamespace(get_say_image_tag=lambda: 'favor_nair',
                                get_showing_tags=lambda layer: showing,
                                get_at_list=lambda tag, layer: [])
        ns = {'store': state, 'renpy': renpy, 'retrato_remoto': object(),
              'rosto_vivo': lambda arquivo, tag=None: arquivo}
        code = (ROOT/'game/ui/styles/sprite_transforms.rpy').read_text(encoding='utf8')
        exec(textwrap.dedent(code.split('init python:\n',1)[1].split('\n# Pé no piso',1)[0]),ns)
        query = ns['retrato_remoto_na_fala']
        self.assertTrue(query().endswith('favor_nair/portrait.png'))
        showing.append('favor_nair')
        self.assertIsNone(query())
        renpy.get_at_list = lambda tag, layer: [ns['retrato_remoto']]
        self.assertTrue(query().endswith('favor_nair/portrait.png'))
        state.cg_ativa = 'favor_feira'
        self.assertIsNone(query())

    def test_cleanup_preserves_copa_and_covers_new_people(self):
        source = (ROOT/'game/logic/favores_mundo.rpy').read_text(encoding='utf8')
        tags = re.search(r'FAVORES_TAGS_CENA = (\([^\n]+\))',source).group(1)
        for tag in ('copa_tomas','copa_danilo','copa_renato',*('favor_'+cid for cid in CONSUMERS)):
            self.assertIn('"'+tag+'"',tags)
        for script in CONSUMERS.values():
            source = (ROOT/('game/story/favores/'+script+'.rpy')).read_text(encoding='utf8')
            self.assertIn('favor_cena_guardar()',source)
            self.assertIn('favor_cena_restaurar(fh_cena_antes)',source)

if __name__ == '__main__':
    unittest.main()
