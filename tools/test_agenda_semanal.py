"""Agenda e migração do tempo livre, sem iniciar uma janela do SDK."""
from copy import deepcopy
from types import SimpleNamespace
import unittest

from tools import test_world_routine as world

load_init = world.load_init


class AgendaTests(unittest.TestCase):
    def setUp(self):
        self.store = SimpleNamespace(agenda_semanas={}, agenda_semana_atual=2,
                                     im_noites_inicio={"startup": 1, "saude": 1}, im_feitas={}, im_semana_atual=0)
        self.ns = dict(store=self.store, current_route=lambda: "startup",
                       _=lambda s: s, __=lambda s: s,
                       im_nome=lambda cid: cid)
        load_init("game/logic/agenda_semanal.rpy", self.ns)

    def test_matrix_only_executable_nights_accept_new_reservations(self):
        for route in ('saude', 'startup', 'corporativo'):
            self.ns['current_route'] = lambda: route
            for legacy in (False, True):
                for week in range(1, 9):
                    for night in ('terca', 'quinta'):
                        with self.subTest(route=route, legacy=legacy, week=week, night=night):
                            self.store.agenda_semanas = {}
                            self.store.agenda_semana_atual = 1
                            self.store.im_noites_inicio = {} if legacy else {route: 1}
                            expected = not legacy and week in (2, 3, 4) and not (route == 'saude' and week == 2)
                            self.assertEqual(expected, self.ns['agenda_reservar'](week, night, 'grupo' if night == 'terca' else 'aula', route))
                            if not expected:
                                self.assertEqual({}, self.store.agenda_semanas)

    def test_legacy_agreement_is_readable_without_execution_or_mutation(self):
        self.ns['current_route'] = lambda: 'saude'
        self.store.im_noites_inicio = {}
        self.store.agenda_semanas = {'saude': {2: dict(reservas={'terca': 'grupo'}, acordo={'terca': 'grupo'}, realizadas={}, fechadas=[], pedido_quinta=False, quinta_autorizada=False)}}
        before = deepcopy(self.store.agenda_semanas)
        self.assertFalse(self.ns['agenda_reservar'](2, 'quinta', 'aula'))
        self.assertFalse(self.ns['agenda_realizar'](2, 'terca', 'grupo'))
        self.assertIn('sem encontro executável', self.ns['agenda_documentos']()[0]['corpo'])
        self.assertEqual(before, self.store.agenda_semanas)

    def test_night_label_does_not_repeat_duration_from_detail(self):
        option = {'rotulo': 'Leitura livre · 15 min', 'min_acao': 15, 'detalhe': '15 min · Tempo para ler'}
        self.assertEqual('Leitura livre', self.ns['agenda_rotulo_atividade'](option))
        self.assertEqual('Estudar com o grupo', self.ns['agenda_rotulo_atividade']({'rotulo': 'Estudar com o grupo', 'min_acao': 45}))

    def test_conflict_keeps_previous_choice_and_course_only_thursday(self):
        self.assertTrue(self.ns['agenda_reservar'](2, 'terca', 'grupo'))
        self.assertFalse(self.ns['agenda_reservar'](2, 'terca', 'aula'))
        self.assertEqual('grupo', self.ns['agenda_estado'](2)['reservas']['terca'])

    def test_thursday_study_requires_mentor_agreement(self):
        self.assertFalse(self.ns['agenda_reservar'](2, 'quinta', 'grupo'))
        self.ns['agenda_solicitar_quinta'](2)
        self.assertFalse(self.ns['agenda_estado'](2)['reservas'])
        self.ns['agenda_renegociar_quinta'](2, True)
        self.assertTrue(self.ns['agenda_reservar'](2, 'quinta', 'grupo'))

    def test_change_keeps_confirmed_copy_and_pending_survives_save(self):
        self.ns['agenda_reservar'](2, 'quinta', 'aula')
        self.ns['agenda_confirmar'](2)
        self.ns['agenda_liberar'](2, 'quinta')
        self.assertEqual({'quinta': 'aula'}, self.ns['agenda_estado'](2)['acordo'])
        self.store.agenda_semanas = deepcopy(self.store.agenda_semanas)
        self.assertTrue(self.ns['agenda_pendente'](2))

    def test_realized_night_is_locked_but_reservation_is_not_attendance(self):
        self.ns['agenda_reservar'](2, 'quinta', 'aula')
        self.assertEqual({}, self.ns['agenda_estado'](2)['realizadas'])
        self.assertTrue(self.ns['agenda_realizar'](2, 'quinta', 'aula'))
        self.assertFalse(self.ns['agenda_realizar'](2, 'quinta', 'aula'))
        self.assertFalse(self.ns['agenda_liberar'](2, 'quinta'))

    def test_legacy_midweek_only_enters_next_complete_week(self):
        self.ns["current_route"] = lambda: "saude"
        self.store.im_noites_inicio = {}
        self.store.im_semana_atual = 3
        self.assertFalse(self.ns['agenda_noite_disponivel'](3, 'terca'))
        self.ns['agenda_preparar_semana'](4)
        self.assertFalse(self.ns['agenda_noite_disponivel'](3, 'terca'))
        self.assertTrue(self.ns['agenda_noite_disponivel'](4, 'terca'))

    def test_legacy_midweek_cannot_reserve_a_past_night(self):
        self.ns["current_route"] = lambda: "saude"
        self.store.im_noites_inicio = {}
        self.store.im_semana_atual = 3
        self.assertEqual(3, self.ns['agenda_semana_visivel']())
        self.assertFalse(self.ns['agenda_reservar'](2, 'terca', 'grupo'))
        self.assertFalse(self.ns['agenda_reservar'](3, 'terca', 'grupo'))
        self.assertFalse(self.ns['agenda_reservar'](4, 'terca', 'grupo'))
        self.ns['agenda_preparar_semana'](4)
        self.assertTrue(self.ns['agenda_reservar'](4, 'terca', 'grupo'))

    def test_legacy_between_scenes_keeps_uncertain_current_week_closed(self):
        self.ns["current_route"] = lambda: "saude"
        self.store.im_noites_inicio = {}
        self.store.im_feitas = {'saude': {2: {'concluida': True}}}
        self.assertEqual(3, self.ns['agenda_semana_visivel']())
        self.assertFalse(self.ns['agenda_reservar'](3, 'terca', 'grupo'))
        self.assertFalse(self.ns['agenda_reservar'](4, 'terca', 'grupo'))
        self.ns['agenda_preparar_semana'](4)
        self.assertTrue(self.ns['agenda_reservar'](4, 'terca', 'grupo'))

    def test_refusing_thursday_request_preserves_progress(self):
        self.ns['agenda_reservar'](2, 'quinta', 'aula')
        self.ns['agenda_confirmar'](2)
        self.ns['agenda_solicitar_quinta'](2)
        self.ns['agenda_renegociar_quinta'](2, False)
        self.assertEqual({'quinta': 'aula'}, self.ns['agenda_estado'](2)['reservas'])
        self.assertFalse(self.ns['agenda_pendente'](2))

    def test_forgotten_reservation_closes_without_inventing_attendance(self):
        self.ns['agenda_reservar'](3, 'terca', 'grupo')
        self.ns['agenda_fechar_noite'](3, 'terca')
        self.assertFalse(self.ns['agenda_editavel'](3, 'terca'))
        self.assertEqual({}, self.ns['agenda_estado'](3)['realizadas'])

    def test_calendar_respects_story_exceptions(self):
        self.ns['agenda_preparar_semana'](2)
        self.assertFalse(self.ns['agenda_noite_disponivel'](2, 'terca', 'saude'))
        self.assertFalse(self.ns['agenda_noite_disponivel'](5, 'quinta', 'saude'))
        self.assertTrue(self.ns['agenda_noite_disponivel'](3, 'quinta', 'saude'))

    def test_legacy_last_week_never_injects_nights(self):
        self.ns["current_route"] = lambda: "saude"
        self.store.im_noites_inicio = {}
        self.ns['agenda_preparar_semana'](8)
        self.assertFalse(self.ns['agenda_noite_disponivel'](8, 'quinta'))


class NightBlocksTests(unittest.TestCase):
    def setUp(self):
        world.CampusRoutineTests.setUp(self)
        self.store.im_blocos = {}
        self.store.im_bloco_atual = 'principal'
        self.store.im_hora_extra = 0
        self.store.agenda_semanas = {}
        self.store.agenda_semana_atual = 2
        self.store.im_noites_inicio = {'saude': 2}
        self.ns['energia_desconto_bloco'] = lambda: 0
        self.ns['energia_ganhar'] = lambda n, why: setattr(self.store, 'energia_semana', self.store.energia_semana + n)
        self.ns['add_friendship_point'] = lambda cid, value: None
        self.ns['im_nome'] = lambda cid: cid
        load_init('game/logic/agenda_semanal.rpy', self.ns)
        self.route['intermissoes'][3] = dict(inicio=(15, 0), bloco=180, mesmo_dia=False)

    def spend(self, n, reason):
        self.store.energia_semana -= n

    def test_thursday_preserves_tuesday_and_shared_weekly_cap(self):
        self.ns['im_iniciar'](3, bloco='terca')
        self.ns['im_amizade']('amigo', 1)
        self.ns['im_encerrar'](3)
        self.ns['im_iniciar'](3, bloco='quinta')
        self.assertEqual(0, self.ns['im_amizade']('amigo', 1))
        self.assertEqual(1, self.ns['im_registro_semana'](3)['amizade']['amigo'])
        self.assertIn('terca', self.store.im_blocos['saude'][3])

    def test_weekly_total_cap_spans_all_blocks(self):
        self.ns['im_iniciar'](3, bloco='terca')
        self.ns['im_amizade']('um', 1)
        self.ns['im_encerrar'](3)
        self.ns['im_iniciar'](3, bloco='quinta')
        self.ns['im_amizade']('dois', 1)
        self.ns['im_encerrar'](3)
        self.ns['im_iniciar'](3)
        self.assertEqual(0, self.ns['im_amizade']('tres', 1))
        self.assertEqual(2, sum(self.ns['im_registro_semana'](3)['amizade'].values()))

    def test_night_only_offers_reserved_campus_activity_and_rest(self):
        self.ns['agenda_reservar'](3, 'quinta', 'aula')
        self.ns['im_iniciar'](3, bloco='quinta')
        self.assertEqual({'aula', 'descansar'}, {o['acao'] for o in self.ns['im_opcoes'](3)})
        self.store.energia_semana = 0
        self.assertEqual(['descansar'], [o['acao'] for o in self.ns['im_opcoes'](3)])

    def test_legacy_finished_block_is_never_replayed(self):
        record = self.ns['_im_registro_novo']()
        record.update(concluida=True, minutos_usados=90)
        self.store.im_feitas = {'saude': {3: record}}
        self.assertTrue(self.ns['im_bloco_concluido'](3, 'principal'))
        self.ns['im_iniciar'](3)
        self.assertEqual('legado', self.store.im_bloco_atual)
        self.ns['im_encerrar'](3)
        self.assertEqual(8, self.store.energia_semana)

    def test_reopening_finished_block_never_recovers_twice(self):
        self.ns['im_iniciar'](3, bloco='principal')
        self.ns['im_encerrar'](3)
        energy = self.store.energia_semana
        self.ns['im_iniciar'](3, bloco='principal')
        self.ns['im_encerrar'](3)
        self.assertEqual(energy, self.store.energia_semana)

    def test_legacy_record_is_copied_without_effects(self):
        record = self.ns['_im_registro_novo']()
        record.update(minutos_usados=60, concluida=True, amizade={'amigo': 1})
        self.store.im_feitas = {'saude': {1: record}}
        self.ns['im_migrar_blocos']()
        self.assertEqual(record, self.store.im_blocos['saude'][1]['legado'])
        self.assertIsNot(record, self.store.im_blocos['saude'][1]['legado'])

    def test_payment_and_reward_are_idempotent(self):
        self.ns['agenda_reservar'](3, 'quinta', 'aula')
        self.ns['im_iniciar'](3, bloco='quinta')
        op = self.ns['im_preparar'](3, ('acao', 'campus_sala', 'aula', 'campus_sala'))
        self.ns['im_pagar_acao'](op)
        self.ns['im_pagar_acao'](op)
        self.ns['im_aplicar_recompensa'](op)
        self.ns['im_aplicar_recompensa'](op)
        self.assertEqual(30, self.store.im_minutos)
        self.assertEqual(7, self.store.energia_semana)
        self.assertEqual((19, 30), (self.store.game_hour, self.store.game_minute))
        self.assertEqual(1, len(self.ns['im_registro_semana'](3)['acoes']))

    def test_leaving_before_class_and_deferring_the_sheet_have_different_costs(self):
        for entrou in (False, True):
            with self.subTest(entrou=entrou):
                self.setUp()
                self.store.universidade_caderno = {}
                self.store.universidade_atividade = {}
                self.store.universidade_apoios = {}
                for route in self.ns['ROUTES'].values():
                    route['extras'] = []
                load_init('game/data/universidade.rpy', self.ns)
                load_init('game/logic/universidade.rpy', self.ns)
                self.ns['agenda_reservar'](3, 'quinta', 'aula')
                self.ns['im_iniciar'](3, bloco='quinta')
                estado = self.ns['agenda_estado'](3)
                if entrou:
                    op = self.ns['im_preparar'](3, ('acao', 'campus_sala', 'aula', 'campus_sala'))
                    self.ns['im_pagar_acao'](op)
                    self.ns['universidade_iniciar']('criterio')
                    self.ns['im_aplicar_recompensa'](op)
                self.ns['agenda_fechar_noite'](3, 'quinta')
                self.assertEqual({'quinta': 'aula'}, estado['reservas'])
                self.assertEqual({'quinta': 'aula'} if entrou else {}, estado['realizadas'])
                self.assertEqual((30, 7) if entrou else (90, 8), (self.store.im_minutos, self.store.energia_semana))
                self.assertEqual({}, self.store.universidade_caderno)


if __name__ == '__main__':
    unittest.main()
