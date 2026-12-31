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
        self.assertIn('Sem noite no campus', self.ns['agenda_documentos']()[0]['corpo'])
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

    def test_first_week_lasts_until_its_last_scene(self):
        self.store.im_noites_inicio = {}
        self.store.agenda_semana_atual = 1
        self.store.im_semana_atual = 0
        self.store.im_feitas = {self.ns["current_route"](): {1: {'concluida': True}}}
        self.assertEqual(1, self.ns['agenda_semana_visivel']())
        self.ns['agenda_preparar_semana'](2)
        self.assertEqual(2, self.ns['agenda_semana_visivel']())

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


CINCO_TEMAS = {t: {'titulo': 'Título ' + t, 'ideias': [('a', 'A')]}
               for t in ('hierarquia', 'criterio', 'capacidade', 'fila', 'ia')}


class AgendaOrientacaoTests(unittest.TestCase):
    """Abertura da semana: compromisso, noites, fala da mentora e próxima janela."""

    def setUp(self):
        self.store = SimpleNamespace(agenda_semanas={}, agenda_semana_atual=1,
                                     im_noites_inicio={'saude': 1, 'startup': 1, 'corporativo': 1},
                                     im_feitas={}, im_semana_atual=0, aprendizagem={},
                                     universidade_caderno={}, IM_ACOES={})
        self.rota = 'startup'
        self.ns = dict(store=self.store, current_route=lambda: self.rota,
                       _=lambda s: s, __=lambda s: s, im_nome=lambda cid: cid,
                       UNIVERSIDADE_TEMAS=dict(CINCO_TEMAS),
                       universidade_tema_inicial=lambda: next(
                           (t for t in CINCO_TEMAS if t not in self.store.universidade_caderno.get(self.rota, {})), None),
                       campus_ultima_visita=lambda acao, rota=None: 0,
                       campus_novidade=lambda: None)
        load_init('game/logic/agenda_semanal.rpy', self.ns)

    def abrir(self, semana, rota):
        self.rota = rota
        self.ns['agenda_preparar_semana'](semana, rota)
        return self.ns['agenda_abertura'](semana, rota)

    def test_each_route_names_the_announced_work_of_the_week(self):
        for rota in ('saude', 'startup', 'corporativo'):
            for semana in range(2, 9):
                with self.subTest(rota=rota, semana=semana):
                    abertura = self.abrir(semana, rota)
                    self.assertTrue(abertura['titulo'].startswith('Semana %d · ' % semana))
                    self.assertTrue(abertura['fala'])
                    self.assertEqual(self.ns['AGENDA_MENTORES'][rota], abertura['mentora'])
        self.assertEqual('Semana 8 · implantação do Compasso', self.abrir(8, 'corporativo')['titulo'])

    def test_three_mentors_do_not_share_the_same_lines(self):
        for semana in range(2, 9):
            falas = {self.abrir(semana, r)['fala'] for r in ('saude', 'startup', 'corporativo')}
            self.assertEqual(3, len(falas), semana)

    def test_mentor_recalls_the_recorded_decision_or_stays_neutral(self):
        casos = (('startup', 3, 'st_d05_ambiguidade', 'almoço só', 'pro quadro'),
                 ('saude', 4, 'saude_d12_had', 'resposta em branco', None),
                 ('corporativo', 4, 'co_ok_caso_limite', 'pergunta pra central', None))
        for rota, semana, did, adequada, revisada in casos:
            with self.subTest(rota=rota):
                self.store.aprendizagem = {}
                neutra = self.abrir(semana, rota)['fala']
                self.assertNotIn(adequada, neutra)
                self.store.aprendizagem = {did: True}
                self.assertIn(adequada, self.abrir(semana, rota)['fala'])
                self.store.aprendizagem = {did: False}
                fala = self.abrir(semana, rota)['fala']
                self.assertNotIn(adequada, fala)
                if revisada:
                    self.assertIn(revisada, fala)

    def test_decision_only_where_a_night_can_still_be_booked(self):
        self.assertTrue(self.abrir(3, 'startup')['decisao'])
        self.assertTrue(self.abrir(2, 'corporativo')['decisao'])
        self.assertFalse(self.abrir(2, 'saude')['decisao'])
        for rota in ('saude', 'startup', 'corporativo'):
            for semana in (5, 6, 7, 8):
                self.assertFalse(self.abrir(semana, rota)['decisao'], (rota, semana))

    def test_nights_summary_shows_real_windows_and_exceptions(self):
        startup2 = self.abrir(2, 'startup')['noites']
        self.assertIn('Terça 19:10–20:40', startup2)
        self.assertIn('Quinta 19:45–21:15', startup2)
        self.assertIn('Quinta 19:55–21:25', self.abrir(3, 'corporativo')['noites'])
        self.assertIn('Quinta 19:40–21:10', self.abrir(2, 'corporativo')['noites'])
        self.assertIn('Quinta 19:10–20:40', self.abrir(3, 'startup')['noites'])
        self.assertIn('mesmo dia', self.abrir(2, 'saude')['noites'])
        self.assertIn('Sem noite no campus', self.abrir(6, 'startup')['noites'])

    def test_next_window_points_to_the_next_bookable_week(self):
        self.assertIn('semana 3', self.abrir(2, 'saude')['proxima'])
        self.assertEqual('', self.abrir(3, 'startup')['proxima'])
        self.assertNotIn('semana', self.abrir(6, 'startup')['proxima'])

    def test_legacy_save_without_nights_gets_neutral_opening(self):
        self.store.im_noites_inicio = {}
        self.store.im_semana_atual = 3
        self.rota = 'saude'
        abertura = self.ns['agenda_abertura'](3, 'saude')
        self.assertFalse(abertura['decisao'])
        self.assertTrue(abertura['fala'])
        self.assertEqual({}, self.store.agenda_semanas)

    def test_missed_reservation_is_recalled_once_with_new_window_and_no_cost(self):
        self.abrir(3, 'startup')
        self.ns['agenda_reservar'](3, 'quinta', 'aula')
        self.ns['agenda_confirmar'](3)
        self.ns['agenda_fechar_noite'](3, 'quinta')
        antes = deepcopy(self.store.agenda_semanas)
        aviso = self.abrir(4, 'startup')['aviso']
        self.assertTrue(aviso)
        self.assertEqual(antes['startup'][3], self.store.agenda_semanas['startup'][3])
        self.assertEqual('', self.abrir(5, 'startup')['aviso'])

    def test_attended_or_free_night_is_not_called_a_miss(self):
        self.abrir(3, 'saude')
        self.ns['agenda_reservar'](3, 'quinta', 'aula')
        self.ns['agenda_realizar'](3, 'quinta', 'aula')
        self.ns['agenda_fechar_noite'](3, 'quinta')
        self.ns['agenda_fechar_noite'](3, 'terca')
        self.assertEqual('', self.abrir(4, 'saude')['aviso'])

    def test_confirmation_line_follows_what_changed(self):
        self.abrir(2, 'startup')
        self.ns['agenda_solicitar_quinta'](2)
        self.ns['agenda_renegociar_quinta'](2, True)
        self.ns['agenda_reservar'](2, 'quinta', 'grupo')
        self.assertIn('quinta é da turma', self.ns['agenda_fala_confirmacao'](2, 'startup'))
        self.abrir(3, 'saude')
        self.ns['agenda_reservar'](3, 'quinta', 'aula')
        self.assertIn('Depois me conta como foi?', self.ns['agenda_fala_confirmacao'](3, 'saude'))
        self.abrir(3, 'corporativo')
        self.ns['agenda_reservar'](3, 'terca', 'grupo')
        self.ns['agenda_confirmar'](3, 'corporativo')
        self.ns['agenda_liberar'](3, 'terca', 'corporativo')
        self.assertIn('deixar essa noite livre', self.ns['agenda_fala_confirmacao'](3, 'corporativo'))

    def test_change_shows_what_was_agreed_and_what_is_proposed(self):
        self.abrir(3, 'startup')
        self.ns['agenda_reservar'](3, 'quinta', 'aula')
        self.ns['agenda_confirmar'](3)
        self.ns['agenda_liberar'](3, 'quinta')
        self.ns['agenda_reservar'](3, 'terca', 'grupo')
        texto = self.ns['agenda_descrever_mudanca'](3)
        self.assertIn('Estava combinado', texto)
        self.assertIn('Você propõe', texto)
        self.assertIn('Curso aberto → Livre', texto)

    def test_thursday_hint_names_the_mentor_at_each_step(self):
        self.abrir(2, 'startup')
        estado = self.ns['agenda_estado'](2)
        self.assertIn('st_mentora', self.ns['agenda_dica_quinta'](2, estado))
        self.ns['agenda_solicitar_quinta'](2)
        self.assertIn('st_mentora', self.ns['agenda_dica_quinta'](2, estado))
        self.ns['agenda_renegociar_quinta'](2, True)
        self.assertIn('st_mentora', self.ns['agenda_dica_quinta'](2, estado))
        self.assertEqual(3, len({self.ns['agenda_dica_quinta'](2, dict(estado, pedido_quinta=p, quinta_autorizada=a))
                                 for p, a in ((False, False), (True, False), (False, True))}))

    def test_declining_thursday_request_keeps_reservation_and_agreement(self):
        self.abrir(2, 'startup')
        self.ns['agenda_reservar'](2, 'quinta', 'aula')
        self.ns['agenda_confirmar'](2)
        self.ns['agenda_solicitar_quinta'](2)
        self.assertFalse(self.ns['agenda_renegociar_quinta'](2, False))
        estado = self.ns['agenda_estado'](2)
        self.assertEqual(({'quinta': 'aula'}, {'quinta': 'aula'}, False), (estado['reservas'], estado['acordo'], estado['quinta_autorizada']))
        self.assertFalse(self.ns['agenda_pendente'](2))

    def test_course_suggestion_uses_real_topic_list_without_fixed_count(self):
        self.abrir(3, 'startup')
        caderno = self.store.universidade_caderno.setdefault('startup', {})
        for tema in ('hierarquia', 'criterio', 'capacidade'):
            caderno[tema] = {'ideia': 'a'}
        self.assertFalse(self.ns['agenda_todas_folhas_guardadas']())
        self.assertIn('Título fila', self.ns['agenda_efeito']('aula'))
        caderno.update(fila={'ideia': 'a'}, ia={'ideia': 'a'})
        self.assertTrue(self.ns['agenda_todas_folhas_guardadas']())
        efeito = self.ns['agenda_efeito']('aula')
        self.assertIn('caderno', efeito)
        self.assertNotIn('três', efeito)

    def test_published_helper_from_course_takes_precedence(self):
        self.ns['universidade_todas_guardadas'] = lambda rota=None: True
        self.assertTrue(self.ns['agenda_todas_folhas_guardadas']())

    def test_group_effect_names_the_concrete_reason_to_return(self):
        self.abrir(3, 'saude')
        self.assertIn('45 min', self.ns['agenda_efeito']('grupo'))
        self.ns['campus_ultima_visita'] = lambda acao, rota=None: 2
        self.assertIn('Sentar com a turma', self.ns['agenda_efeito']('grupo'))
        self.ns['campus_novidade'] = lambda: (('bancada',), 'fala')
        self.assertIn('lembrete que sumiu', self.ns['agenda_efeito']('grupo'))


class NightBlocksTests(unittest.TestCase):
    def setUp(self):
        world.CampusRoutineTests.setUp(self)
        self.store.im_blocos = {}
        self.store.im_bloco_atual = 'principal'
        self.store.im_hora_extra = 0
        self.store.agenda_semanas = {}
        self.store.agenda_semana_atual = 2
        self.store.im_noites_inicio = {'saude': 2}
        self.store.campus_assuntos_conversados = {}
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

    def test_thursday_change_only_takes_effect_after_confirmation(self):
        for proposta, confirma, vigente in ((None, False, 'aula'), ('grupo', False, 'aula'),
                                           (None, True, None), ('grupo', True, 'grupo')):
            with self.subTest(proposta=proposta, confirma=confirma):
                self.store.agenda_semanas = {}
                self.store.im_feitas = {}
                self.store.im_blocos = {}
                self.ns['agenda_reservar'](3, 'quinta', 'aula')
                self.ns['agenda_confirmar'](3)
                self.ns['agenda_liberar'](3, 'quinta')
                if proposta:
                    self.ns['agenda_solicitar_quinta'](3)
                    self.ns['agenda_renegociar_quinta'](3, True)
                    self.ns['agenda_reservar'](3, 'quinta', proposta)
                if confirma:
                    self.ns['agenda_confirmar'](3)
                self.ns['im_iniciar'](3, bloco='quinta')
                opcoes = {o['acao'] for o in self.ns['im_opcoes'](3)}
                self.assertEqual({vigente} if vigente else set(), opcoes & {'aula', 'grupo'})
                if proposta and not confirma:
                    self.assertFalse(self.ns['agenda_realizar'](3, 'quinta', proposta))
                self.ns['agenda_fechar_noite'](3, 'quinta')
                self.assertEqual(proposta, self.ns['agenda_estado'](3)['reservas'].get('quinta'))
                self.assertEqual({}, self.ns['agenda_estado'](3)['realizadas'])
                self.assertEqual(bool(vigente), bool(self.ns['agenda_aviso_falta'](4)))
                documento = self.ns['agenda_documentos']()[0]['corpo']
                self.assertEqual(bool(vigente), 'Ausência · compromisso reservado não realizado' in documento)

    def test_confirming_thursday_preserves_tuesdays_missed_agreement(self):
        self.ns['agenda_reservar'](3, 'terca', 'grupo')
        self.ns['agenda_confirmar'](3)
        self.ns['agenda_liberar'](3, 'terca')
        self.ns['im_iniciar'](3, bloco='terca')
        self.ns['agenda_fechar_noite'](3, 'terca')
        self.ns['agenda_reservar'](3, 'quinta', 'aula')
        self.ns['agenda_confirmar'](3)
        estado = self.ns['agenda_estado'](3)
        self.assertEqual({'quinta': 'aula'}, estado['reservas'])
        self.assertEqual({'terca': 'grupo', 'quinta': 'aula'}, estado['acordo'])
        self.assertEqual(3, self.ns['campus_falta_grupo']())
        self.assertFalse(self.ns['agenda_pendente'](3))

    def test_map_reads_do_not_migrate_or_rewrite_the_week(self):
        reg = self.ns['_im_registro_novo']()
        reg['acoes'].append(['campus_sala', 'estudar', 'campus_sala'])
        self.store.im_feitas = {'saude': {3: reg}}
        self.store.im_semana_atual = 3
        self.assertFalse(self.ns['im_bloco_concluido'](3, 'principal'))
        self.assertEqual(reg, self.ns['im_registro_bloco'](criar=False))
        self.assertEqual(reg, self.ns['im_registro_semana'](criar=False))
        self.assertEqual({}, self.store.im_blocos)
        self.assertEqual('principal', self.store.im_bloco_atual)
        self.ns['im_migrar_blocos']()
        self.assertEqual('legado', self.store.im_bloco_atual)
        self.assertEqual(reg, self.ns['im_registro_semana'](criar=False))
        self.ns['im_registro_bloco']()['minutos_usados'] = 45
        self.assertEqual(45, self.ns['im_registro_semana'](criar=False)['minutos_usados'])
        self.assertIs(reg, self.store.im_feitas['saude'][3])
        self.assertEqual(0, reg['minutos_usados'])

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
        self.assertEqual((20, 10), (self.store.game_hour, self.store.game_minute))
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
