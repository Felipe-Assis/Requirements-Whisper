import sys
from pathlib import Path
import unittest
import ast
import json
import re
import textwrap

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.renpy_text import cue_text
sys.path.insert(0,str(Path(__file__).parent/'audio'))
from install_game import select_assets


class AudioLocalSelectionTests(unittest.TestCase):
    def rules(self):
        root=Path(__file__).resolve().parents[1]
        source=textwrap.dedent((root/'game/logic/audio_local.rpy').read_text(encoding='utf-8').split('init 20 python:\n',1)[1])
        tree=ast.parse(source)
        data=json.loads((root/'game/data/audio_local.json').read_text(encoding='utf-8'))
        ns={'_rw_audio_re':re,'RW_AUDIO':data,'RW_AUDIO_ASSETS':data['assets']}
        funcs=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in ('rw_audio_reaction','rw_audio_resolve','rw_audio_direction')]
        exec(compile(ast.Module(body=funcs,type_ignores=[]),'<audio rules>','exec'),ns)
        return ns

    def test_voice_gesture_requires_a_matching_opening_in_the_text(self):
        f=self.rules()['rw_audio_reaction']
        self.assertEqual(f('Ah, entendi.'),'percepcao')
        self.assertEqual(f('Uhum. Vamos conferir.'),'concordancia')
        self.assertIsNone(f('Ele deu uma risada ontem.'))
        self.assertIsNone(f('Não precisa se apressar.'))
        self.assertIsNone(f('Entendi. Vamos seguir.'))
        self.assertIsNone(f('Combinado. Amanhã nos vemos.'))

    def test_exam_projection_and_after_rain_keep_their_narrative_conditions(self):
        ns=self.rules();f=ns['rw_audio_resolve'];a=ns['RW_AUDIO_ASSETS']
        music,bed,detail=f('bg campus_sala_dia','saude','favor_historia_prova','evento')
        self.assertIsNone(music)
        self.assertEqual(f('bg favor_aterro_abrigo','saude','favor_historia_varal_chuva','preparar')[1],a['ambience']['after_rain_shelter'])
        self.assertIsNone(f('bg favor_cine_sala_escura','saude','favor_historia_cineclube','evento','roda')[2])
        self.assertEqual(f('bg favor_cine_sala_escura','saude','favor_historia_cineclube','evento','curta','projecao')[2],a['ambience']['projector_loop'])
        self.assertEqual(f('bg creditos','saude','scene_epilogo_conquistas_final')[0],a['music']['menu'])
        self.assertIsNone(f('bg favor_jardim_joice_chuva','saude','favor_jardim_joice','conhecer')[2])

    def test_dry_copa_backgrounds_reuse_the_dry_aterro_cues_and_leave_the_varal_alone(self):
        ns=self.rules();f=ns['rw_audio_resolve'];a=ns['RW_AUDIO_ASSETS'];b=ns['RW_AUDIO']['bindings']
        for periodo,bed in (('dia','orla_parque'),('noite','orla_noite')):
            self.assertEqual(b['bg copa_aterro_'+periodo],b['bg aterro_parque_'+periodo])
            for rota in ('saude','startup','corporativo'):
                music,ambience,detail=f('bg copa_aterro_'+periodo,rota,'favor_historia_copa_aterro','conferir')
                self.assertEqual(music,a['music'].get('favor_campeonato', 'audio/local/music/favor_campeonato.ogg'))
                self.assertEqual(f('bg copa_aterro_'+periodo,rota,'im_intermissao')[0],a['music']['orla_parque'])
                self.assertEqual(ambience,a['ambience'][bed])
                self.assertIsNone(detail)
        self.assertEqual(f('bg favor_aterro_abrigo','saude','favor_historia_varal_chuva','preparar')[1],a['ambience']['after_rain_shelter'])
        self.assertEqual(b['bg favor_aterro_abrigo_noite']['ambience'],a['ambience']['chuva_abrigo'])
        # A fonte do gerador carrega os mesmos dois cues, para uma regeneração futura não perdê-los.
        root=Path(__file__).resolve().parents[1]
        fonte={x['alias']:x for x in json.loads((root/'docs/design/audio-ligacoes-cenarios.json').read_text(encoding='utf-8'))}
        for periodo in ('dia','noite'):
            gerado=b['bg copa_aterro_'+periodo];origem=fonte['bg copa_aterro_'+periodo]
            self.assertEqual(a['music'][Path(origem['music']).stem],gerado['music'])
            self.assertEqual(a['ambience'][Path(origem['ambience']).stem],gerado['ambience'])

    def test_all_installed_assets_have_the_recorded_hash(self):
        import hashlib
        root=Path(__file__).resolve().parents[1]
        data=json.loads((root/'game/data/audio_local.json').read_text(encoding='utf-8'))
        self.assertEqual(len(data['voices']),59)
        self.assertEqual(sum(map(len,data['voices'].values())),767)
        for f in data['files']:
            self.assertTrue(f['path'].startswith('audio/local/'))
            self.assertEqual(hashlib.sha256((root/'game'/f['path']).read_bytes()).hexdigest(),f['sha256'])

    def test_event_backgrounds_keep_their_direction_after_a_helper_returns(self):
        ns=self.rules();f=ns['rw_audio_resolve'];a=ns['RW_AUDIO_ASSETS']
        self.assertEqual(f('bg demo_day_auditorio','startup','im_intermissao.fim')[0],a['music']['startup_apresentacao'])
        self.assertEqual(f('bg escritorio_interior_festa','saude','im_intermissao.fim')[1],a['ambience']['office_gathering'])
        self.assertEqual(f('bg escritorio_interior_manha','saude','scene_10_criacao_casos_uso')[0],a['music']['saude_foco'])
        self.assertEqual(f('bg escritorio_interior_manha','saude','scene_2_escritorio')[0],a['music']['saude_escritorio'])

    def test_directed_cues_keep_their_real_text_owner_and_audio(self):
        root=Path(__file__).resolve().parents[1]
        cues=json.loads((root/'game/data/audio_voice_cues.json').read_text(encoding='utf-8'))
        data=json.loads((root/'game/data/audio_local.json').read_text(encoding='utf-8'))
        self.assertGreaterEqual(len(cues),55)
        keys=set()
        for cue in cues:
            source=root/cue['source'].rsplit(':',1)[0]
            texts=[]
            for match in re.finditer(r'"(?:[^"\\]|\\.)*"',source.read_text(encoding='utf-8')):
                texts.append(cue_text(match[0]))
            self.assertIn(cue['text'],texts,cue['source'])
            self.assertIn(cue['reaction'],data['voices'][cue['character']])
            key=(str(source),cue['text']);self.assertNotIn(key,keys);keys.add(key)

    def test_only_one_effect_variant_and_eq_alternative_are_installed(self):
        records=[{'job':{'id':i,'kind':'sfx'},'file':i+'.wav'} for i in
                 ['sfx__door__01','sfx__door__02','eq__sfx__door__01']]
        selected=select_assets(records)
        self.assertEqual(selected['sfx']['door']['job']['id'],'eq__sfx__door__01')
        self.assertEqual(len(selected['sfx']),1)
