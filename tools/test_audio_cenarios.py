"""Regressões dos contextos novos; usa o resolvedor real sem mixer."""
import unittest
from types import SimpleNamespace
try:
    from tools.test_audio_music_direction import rules
    from tools.test_world_routine import load_init
except ImportError:  # executado de dentro de tools/
    from test_audio_music_direction import rules
    from test_world_routine import load_init


class ContextosTests(unittest.TestCase):
    def test_novos_locais_resolvem(self):
        ns = rules()
        for bg in ('compasso_escritorio_festa', 'cafe_esquina_chuva_noite',
                   'mostra_auditorio', 'biblioteca_dia', 'laboratorio_noite_ativo',
                   'copa_casarao_tarde', 'copa_torre_tarde',
                   'refeitorio_torre_noite_ocupado', 'favor_praca_feira_ocupada'):
            with self.subTest(bg=bg):
                self.assertIsNotNone(ns['rw_audio_resolve']('bg '+bg, 'corporativo', 'im_intermissao'))

    def test_compasso_silencio_tensao_recuperacao(self):
        ns = rules(); resolve = ns['rw_audio_resolve']; assets = ns['RW_AUDIO_ASSETS']
        quiet = resolve('bg compasso_escritorio_festa', 'corporativo', 'co_14_comemoracao', moment='silencio')
        self.assertEqual(quiet[:2], (None, assets['ambience']['escritorio_noite']))
        for moment, music in [('problema', 'corporativo_tensao'), ('recuperacao', 'corporativo_foco')]:
            self.assertEqual(resolve('bg compasso_escritorio_noite_ocupado', 'corporativo', 'co_18_implantacao_avaliacao', moment=moment)[0], assets['music'][music])

    def test_projecao_independe_do_favor_e_para_no_retorno(self):
        ns = rules(); resolve = ns['rw_audio_resolve']
        self.assertEqual(resolve('bg favor_cine_sala_projecao_publico', 'startup', 'im_intermissao', projection=True)[2], ns['RW_AUDIO_ASSETS']['ambience']['projector_loop'])
        self.assertIsNone(resolve('bg favor_cine_sala_acesa_publico', 'startup', 'favor_historia_cineclube', 'evento', 'curta', 'projecao', projection=False)[2])

    def test_identidade_dinamica_nao_vaza_para_bg_nomeado(self):
        ns = rules(); ns['store'] = SimpleNamespace(cenario_local_ativo='biblioteca', game_hour=21)
        ns['renpy'] = SimpleNamespace(get_attributes=lambda *a, **k: (), showing=lambda *a, **k: True)
        load_init('game/logic/state_time.rpy', ns)
        self.assertEqual(ns['rw_audio_background'](), 'bg biblioteca_noite')
        ns['store'].game_hour = 18
        self.assertEqual(ns['rw_audio_background'](), 'bg biblioteca_dia')
        ns['renpy'].get_attributes = lambda *a, **k: ('quarto_manha',)
        self.assertEqual(ns['rw_audio_background'](), 'bg quarto_manha')


if __name__ == '__main__':
    unittest.main()
