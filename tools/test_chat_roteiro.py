"""Conversa autoral: gates, persistência, cadastro e ausência de rede."""
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock
import json
import re
import unittest

from tools.test_world_routine import load_init, ROOT


class RoteiroTests(unittest.TestCase):
    def setUp(self):
        self.store = SimpleNamespace(amigo_selecionado='', papo_sem_hora=False, chat_history=[], chat_historicos={},
            chat_contato_ativo='', chat_request_token='', chat_mode_status='', chat_offline_idx={},
            user_input='', is_waiting=False, pending_response=None, server_response='',
            user_id='test', current_assistant_id=None, registros=set(), im_semana_atual=1,
            im_feitas={}, agenda_semanas={}, chat_roteiro_progresso={}, chat_conhecidos=set(),
            chat_conhecidos_semana={}, chat_remoto_ativado=False, contacts=set(), chat_amizade_dada=set(), chat_despediu=False,
            favores_estado={}, joice_fatos=set(), joice_encontros={},
            rw_conversas={}, rw_conversas_lidas=set(), game_hour=9, game_minute=0, im_noites_inicio={})
        self.route = 'startup'
        self.ns = {'store': self.store, '_': lambda s: s, '__': lambda s: s,
            'renpy': SimpleNamespace(store=self.store, variant=lambda k: False,
                retain_after_load=lambda: None, restart_interaction=lambda: None, notify=lambda s: None,
                log=lambda s: None), 'config': SimpleNamespace(after_load_callbacks=[]),
            'current_route': lambda: self.route,
            'route_data': lambda: {'contacts_order': ['st_mentora', 'st_mobile'], 'produto': 'GranaGo'},
            'route_contacts_order': lambda: ['st_mentora', 'st_mobile', 'joice'],
            'route_records': lambda: [], 'favor_estado': lambda fid: self.store.favores_estado.get(fid, {}),
            'recado_respostas': lambda cid: [], 'add_friendship_point': Mock()}
        for file in (ROOT / 'game/data').glob('*.rpy'):
            for name, value in re.findall(r'^define (NOME_\w+) = _\("([^"]+)"\)', file.read_text(encoding='utf-8-sig'), re.M):
                self.ns[name] = value
        for file in ('game/data/friends_data.rpy', 'game/data/contatos_cidade.rpy',
                     'game/data/chat_fatos.rpy', 'game/data/chat_roteiros.rpy',
                     'game/logic/conversas.rpy', 'game/logic/chat_contexto.rpy', 'game/logic/chat_roteiro.rpy',
                     'game/python/chat_backend.rpy'):
            load_init(file, self.ns)
        # Joice é registrada pelo módulo próprio, com dependências de mapa.
        self.ns['AMIGOS_DATA']['joice'] = {'name': 'Joice',
            'portrait': 'images/characters/joice/portrait.png'}
        for cid in self.ns['AMIGOS_DATA']:
            setattr(self.store, 'contato_' + cid, False)
            setattr(self.store, 'disponivel_' + cid, True)

    def open(self, cid):
        setattr(self.store, 'contato_' + cid, True)
        self.store.amigo_selecionado = cid
        self.ns['chat_abrir'](cid)

    def choose(self, cid, topic, choice=None):
        result = self.ns['chat_roteiro_escolher'](cid, topic, choice)
        if result:
            self.ns['chat_roteiro_entregar'](cid, self.ns['chat_roteiro_pendente'](cid))
        return result

    def test_local_choice_stores_user_then_waits_and_rejects_double_click(self):
        self.open('st_mobile')
        self.assertTrue(self.ns['chat_roteiro_escolher']('st_mobile', 'apresentacao'))
        self.assertEqual(['user'], [a for a, _ in self.store.chat_history])
        pending = self.ns['chat_roteiro_pendente']('st_mobile')
        self.assertEqual([], self.ns['chat_roteiro_opcoes']('st_mobile'))
        self.assertFalse(self.ns['chat_roteiro_escolher']('st_mobile', 'apresentacao', 'continuar'))
        self.assertTrue(self.ns['chat_roteiro_entregar']('st_mobile', pending))
        self.assertFalse(self.ns['chat_roteiro_entregar']('st_mobile', pending))
        self.assertEqual(['user', 'assistant'], [a for a, _ in self.store.chat_history])
        self.ns['add_friendship_point'].assert_not_called()

    def test_pending_local_survives_reopening_load_and_never_targets_other_contact(self):
        self.open('st_mobile')
        self.choose('st_mobile', 'apresentacao')
        self.ns['chat_roteiro_escolher']('st_mobile', 'apresentacao', 'continuar')
        pending = self.ns['chat_roteiro_pendente']('st_mobile')
        self.ns['chat_fechar']()
        self.open('st_mentora')
        self.assertFalse(self.ns['chat_roteiro_entregar']('st_mobile', pending))
        self.assertEqual([], self.store.chat_history)
        self.open('st_mobile')
        for callback in self.ns['config'].after_load_callbacks:
            callback()
        self.assertEqual(pending, self.ns['chat_roteiro_pendente']('st_mobile'))
        self.assertTrue(self.ns['chat_roteiro_entregar']('st_mobile', pending))
        self.assertFalse(self.ns['chat_roteiro_entregar']('st_mobile', pending))
        self.ns['add_friendship_point'].assert_called_once_with('st_mobile', 1)

    def test_reply_waits_while_contact_is_away_and_arrives_once_after(self):
        self.open('st_mobile')
        self.ns['chat_roteiro_escolher']('st_mobile', 'apresentacao')
        pending = self.ns['chat_roteiro_pendente']('st_mobile')
        self.store.disponivel_st_mobile = False
        self.assertFalse(self.ns['chat_roteiro_entregar']('st_mobile', pending))
        self.assertEqual(1, len(self.store.chat_history))
        self.store.disponivel_st_mobile = True
        self.assertTrue(self.ns['chat_roteiro_entregar']('st_mobile', pending))
        self.assertFalse(self.ns['chat_roteiro_pendente']('st_mobile'))
        self.assertEqual(2, len(self.store.chat_history))

    def finish_intro(self, cid):
        self.open(cid)
        self.choose(cid, 'apresentacao')
        self.choose(cid, 'apresentacao', 'continuar')

    def test_registry_has_exactly_all_47_characters_and_real_portraits(self):
        registry = self.ns['AMIGOS_DATA']
        self.assertEqual(47, len(registry))
        for cid, data in registry.items():
            self.assertTrue((ROOT / 'game' / data['portrait']).is_file(), (cid, data['portrait']))
        self.assertEqual('Antônio', registry['favor_malu']['name'])
        self.assertNotIn('favor_malu', self.ns['route_contacts_order']())

    def test_contacts_use_distinct_portraits_instead_of_cropped_scene_sprites(self):
        portraits = set()
        for cid, data in self.ns['AMIGOS_DATA'].items():
            with self.subTest(cid=cid):
                portrait = data['portrait']
                self.assertRegex(Path(portrait).stem, r'(?:^|_)portrait$')
                self.assertNotIn('portrait_crop', data)
                self.assertNotIn(portrait, portraits)
                portraits.add(portrait)
                self.assertTrue((ROOT / 'game' / portrait).is_file())

    def test_meeting_does_not_exchange_number_or_invent_a_history(self):
        self.ns['chat_conhecer']('favor_nina')
        self.assertTrue(self.ns['chat_contato_pode_trocar']('favor_nina'))
        self.assertFalse(self.store.contato_favor_nina)
        self.assertEqual({}, self.store.chat_historicos)
        self.assertEqual([], self.ns['chat_roteiro_assuntos']('favor_nina'))
        self.store.contato_favor_nina = True
        self.assertFalse(self.ns['chat_contato_pode_trocar']('favor_nina'))

    def test_old_remote_flag_cannot_enable_a_transport(self):
        self.store.chat_remoto_ativado = True
        self.open('st_mentora')
        self.assertTrue(self.ns['chat_roteiro_assuntos']('st_mentora'))
        self.assertNotIn('send_and_update_chat', self.ns)
        self.assertTrue(all('assistant_id' not in data for data in self.ns['AMIGOS_DATA'].values()))
        self.assertFalse(self.store.is_waiting)

    def test_first_introduction_and_pending_node_survive_reopening(self):
        self.open('favor_nina')
        self.assertEqual(['apresentacao'], [a['id'] for a in self.ns['chat_roteiro_assuntos']('favor_nina')])
        self.assertTrue(self.choose('favor_nina', 'apresentacao'))
        history = list(self.store.chat_history)
        self.assertFalse(self.choose('favor_nina', 'apresentacao'))
        self.assertEqual(history, self.store.chat_history)
        self.ns['chat_fechar']()
        self.open('st_mobile')
        self.assertEqual([], self.store.chat_history)
        self.open('favor_nina')
        self.assertEqual(history, self.store.chat_history)
        self.assertTrue(self.ns['chat_roteiro_opcoes']('favor_nina'))
        self.assertTrue(self.choose('favor_nina', 'apresentacao', 'continuar'))
        after = list(self.store.chat_history)
        self.assertFalse(self.choose('favor_nina', 'apresentacao', 'continuar'))
        self.assertEqual(after, self.store.chat_history)
        self.assertNotIn('apresentacao', [a['id'] for a in self.ns['chat_roteiro_assuntos']('favor_nina')])
        self.ns['add_friendship_point'].assert_called_once_with('favor_nina', 1)

    def test_week_eight_alone_does_not_unlock_interview_or_favor_outcome(self):
        self.finish_intro('st_mentora')
        self.store.im_semana_atual = 8
        ids = [a['id'] for a in self.ns['chat_roteiro_assuntos']('st_mentora', limite=None)]
        self.assertNotIn('fato_st_reg_elicitacao', ids)
        self.store.registros.add('st_reg_elicitacao')
        self.assertIn('fato_st_reg_elicitacao', [a['id'] for a in self.ns['chat_roteiro_assuntos']('st_mentora', limite=None)])
        self.finish_intro('favor_nina')
        self.assertNotIn('retomada', [a['id'] for a in self.ns['chat_roteiro_assuntos']('favor_nina', limite=None)])

    def test_unavailable_contact_and_other_route_cannot_receive_choices(self):
        self.open('favor_nina')
        self.store.disponivel_favor_nina = False
        self.assertFalse(self.choose('favor_nina', 'apresentacao'))
        self.assertEqual([], self.store.chat_history)
        self.open('developer_test')
        self.assertEqual([], self.ns['chat_roteiro_assuntos']('developer_test'))

    def test_old_save_history_migrates_without_marking_new_conversations_done(self):
        self.store.amigo_selecionado = 'st_mobile'
        self.store.contato_st_mobile = True
        self.store.chat_history = [('user', 'antes'), ('assistant', 'texto antigo')]
        self.store.chat_remoto_ativado = True
        self.store.is_waiting = True
        self.store.pending_response = ['atrasada']
        for callback in self.ns['config'].after_load_callbacks:
            callback()
        self.assertEqual([('user', 'antes'), ('assistant', 'texto antigo')], self.store.chat_historicos['st_mobile'])
        self.assertFalse(self.store.is_waiting)
        self.assertFalse(self.store.chat_remoto_ativado)
        self.assertEqual({}, self.store.chat_roteiro_progresso)

    def test_every_registered_character_has_individual_script_and_weekly_progression(self):
        scripts = self.ns['CHAT_ROTEIROS']
        self.assertEqual(set(self.ns['AMIGOS_DATA']), set(scripts))
        intros = []
        for cid, topics in scripts.items():
            ids = [topic['id'] for topic in topics]
            self.assertEqual(len(ids), len(set(ids)), cid)
            intro = next(t for t in topics if t['id'] == 'apresentacao')
            intros.append(intro['resposta'])
            self.assertGreaterEqual(len(topics), 5, cid)
            if cid not in self.ns['CONTATOS_CIDADE']:
                self.assertEqual(set(range(1, 9)), {t['semana'] for t in topics if t['id'].startswith('semana_')}, cid)
        self.assertEqual(47, len(set(intros)))

    def test_new_scene_allows_new_conversation_but_never_rewards_reopening(self):
        self.finish_intro('st_mobile')
        self.ns['add_friendship_point'].assert_called_once_with('st_mobile', 1)
        self.store.chat_amizade_dada = set()
        self.open('st_mobile')
        self.assertFalse(self.choose('st_mobile', 'apresentacao', 'continuar'))
        self.choose('st_mobile', 'semana_1')
        self.choose('st_mobile', 'semana_1', 'continuar')
        self.assertEqual(2, self.ns['add_friendship_point'].call_count)
        self.store.im_semana_atual = 2
        self.choose('st_mobile', 'semana_2')
        self.choose('st_mobile', 'semana_2', 'continuar')
        self.assertEqual(2, self.ns['add_friendship_point'].call_count)

    def test_legacy_reward_for_opening_is_respected_when_finishing_new_topic(self):
        self.store.chat_amizade_dada.add('st_mobile')
        self.finish_intro('st_mobile')
        self.ns['add_friendship_point'].assert_not_called()

    def preparar_agenda_real(self, rota, semana, passos):
        self.route = rota
        self.store.im_semana_atual = semana
        self.store.im_bloco_atual = 'principal'
        self.store.mentoria_passos = {rota: passos}
        self.store.npc_encontros = {}
        self.store.convivencia_memoria = {}
        self.ns['ROUTES'] = {'saude': {}, 'startup': {}}
        self.ns['route_data'] = lambda rota=None: self.ns['ROUTES'][rota or self.route]
        for file in ('game/logic/intermissao.rpy', 'game/data/intermissoes_saude.rpy',
                     'game/data/intermissoes_startup.rpy', 'game/data/convivencia.rpy',
                     'game/logic/convivencia.rpy', 'game/logic/retornos_pessoas.rpy'):
            load_init(file, self.ns)
        # Estes casos isolam retornos e mentoria; nenhum favor foi aceito.
        self.ns['favor_presentes'] = lambda local, semana: []
        self.ns['favor_convivencia_ocupados'] = lambda semana: set()
        self.ns['FAVORES_BLOCOS'] = ('principal', 'legado')

    def test_retorno_real_bloqueia_celular_ao_chegar_e_com_flag_antiga_de_save(self):
        self.preparar_agenda_real('saude', 4, 3)
        self.ns['npc_encontro_registrar']('saude_npc_ivo', 2)
        self.store.chat_conhecidos_semana['saude_npc_ivo'] = 2
        self.store.im_local = 'ambulatorio'
        self.open('saude_npc_ivo')
        self.assertEqual(['saude_npc_ivo'], self.ns['npc_retornos_no_local']('ambulatorio', 4))
        self.assertNotIn('ivo_praca', self.ns['convivencia_agenda']())
        self.ns['chat_atualizar_disponibilidade_cidade']([])
        self.assertFalse(self.store.disponivel_saude_npc_ivo)
        self.assertFalse(self.ns['chat_contato_disponivel']('saude_npc_ivo'))
        # Reabrir uma partida no meio da cena não passa pelo deslocamento.
        self.store.disponivel_saude_npc_ivo = True
        for callback in self.ns['config'].after_load_callbacks:
            callback()
        self.assertFalse(self.choose('saude_npc_ivo', 'apresentacao'))
        self.assertEqual([], self.store.chat_history)
        self.store.im_local = 'cafe'
        self.assertTrue(self.ns['chat_contato_disponivel']('saude_npc_ivo'))

    def test_passo_real_da_mentoria_bloqueia_so_participantes_no_local_agendado(self):
        for rota, semana, passos, poi, presentes, ausente in (
                ('saude', 3, 1, 'ambulatorio', ('saude_npc_ivo',), 'saude_npc_celia'),
                ('startup', 6, 3, 'terraco', ('st_npc_rayane', 'st_npc_italo'), 'st_npc_joana')):
            with self.subTest(rota=rota):
                self.preparar_agenda_real(rota, semana, passos)
                self.store.im_local = poi
                for cid in presentes:
                    self.open(cid)
                    for callback in self.ns['config'].after_load_callbacks:
                        callback()
                    self.assertFalse(self.ns['chat_contato_disponivel'](cid))
                    self.assertFalse(self.choose(cid, 'apresentacao'))
                self.open(ausente)
                self.assertTrue(self.ns['chat_contato_disponivel'](ausente))
                self.store.im_local = 'cafe'
                for cid in presentes:
                    self.assertTrue(self.ns['chat_contato_disponivel'](cid))

    def test_dynamic_presence_blocks_tile_and_script_even_with_stale_flag(self):
        self.open('favor_nina')
        self.store.im_local = 'cafe_esquina'
        self.ns['favor_presentes'] = lambda local, week: ['favor_nina']
        self.assertFalse(self.ns['chat_contato_disponivel']('favor_nina'))
        self.assertFalse(self.choose('favor_nina', 'apresentacao'))
        self.ns['chat_atualizar_disponibilidade_cidade'](['favor_nina'])
        self.assertFalse(self.store.disponivel_favor_nina)
        self.ns['chat_atualizar_disponibilidade_cidade']()
        self.assertTrue(self.store.disponivel_favor_nina)
        self.assertFalse(self.store.contato_favor_aline)

    def test_week_window_closes_but_pending_node_and_personal_topics_remain(self):
        self.finish_intro('st_mobile')
        self.assertTrue(self.choose('st_mobile', 'semana_1'))
        self.store.im_semana_atual = 2
        self.assertTrue(self.choose('st_mobile', 'semana_1', 'continuar'))
        self.store.im_semana_atual = 8
        ids = [a['id'] for a in self.ns['chat_roteiro_assuntos']('st_mobile', limite=None)]
        self.assertNotIn('semana_2', ids)
        self.assertIn('semana_8', ids)
        self.assertIn('pessoal_1', ids)
        self.assertIn('despedida', ids)

    def test_real_favor_step_unlocks_recollection_without_completing_anything(self):
        self.finish_intro('favor_nina')
        self.store.favores_estado['concurso_joice'] = {'etapas': ['preparar'], 'concluido': False}
        self.assertIn('retomada', [a['id'] for a in self.ns['chat_roteiro_assuntos']('favor_nina')])
        self.choose('favor_nina', 'retomada')
        self.choose('favor_nina', 'retomada', 'continuar')
        self.assertFalse(self.store.favores_estado['concurso_joice']['concluido'])
        self.assertEqual(['preparar'], self.store.favores_estado['concurso_joice']['etapas'])

    def test_new_character_defaults_exist_without_changing_team_lists(self):
        text = (ROOT / 'game/data/contatos_cidade.rpy').read_text(encoding='utf-8')
        for cid in self.ns['CONTATOS_CIDADE']:
            for prefix in ('contato_', 'disponivel_', 'amizade_'):
                self.assertRegex(text, r'(?m)^default ' + prefix + cid + r' = ')

    def test_every_farewell_is_honest_after_only_an_introduction_in_every_text_field(self):
        # O gate da despedida não exige conversas pessoais nem favores. Por
        # isso, nenhum campo pode retrospectivamente afirmar essa convivência.
        retrospectiva = re.compile(
            r'\b(foi bom|gostei|obrigad[oa]|pudemos|tivemos|conversamos|falamos|'
            r'dividimos|aprendemos|conhecemos|conseguimos|mostrei|mostrou|'
            r'você me contou|você me mostrou|vocês me contaram)\b', re.I)
        for cid, topics in self.ns['CHAT_ROTEIROS'].items():
            with self.subTest(cid=cid):
                self.route = (self.ns['CONTATOS_CIDADE'].get(cid, {}).get('rota')
                    or ('corporativo' if cid.startswith('co_') else
                        'startup' if cid.startswith('st_') else 'saude'))
                self.ns['route_contacts_order'] = lambda cid=cid: [cid]
                self.store.im_semana_atual = 8
                self.finish_intro(cid)
                self.assertEqual({'apresentacao'}, self.store.chat_roteiro_progresso[cid]['concluidos'])
                farewell = next(a for a in self.ns['chat_roteiro_assuntos'](cid, limite=None)
                                if a['id'] == 'despedida')
                campos = {k: farewell[k] for k in ('titulo', 'pergunta', 'resposta')}
                for option in farewell['opcoes']:
                    for field in ('texto', 'resposta'):
                        campos[option['id'] + '.' + field] = option[field]
                for field, text in campos.items():
                    with self.subTest(cid=cid, campo=field):
                        self.assertNotRegex(text, retrospectiva)
                self.assertTrue(self.choose(cid, 'despedida'))
                self.assertTrue(self.choose(cid, 'despedida', 'continuar'))
        self.assertEqual({}, self.store.favores_estado)
        self.assertEqual(set(), self.store.registros)

    def test_nenhum_percurso_do_papo_perde_palavra(self):
        # chat_percursos.json: palavras lidas por quem continua e por quem encerra, antes da reescrita de 31/12/2026.
        # A soma das seis falas esconde a perda, porque cada pessoa só lê quatro.
        piso = json.loads((ROOT / 'tools/chat_percursos.json').read_text(encoding='utf-8'))
        for cid, topics in self.ns['CHAT_ROTEIROS'].items():
            for topic in topics:
                for opcao, minimo in zip(topic['opcoes'], piso[cid].get(topic['id'], ())):
                    with self.subTest(cid=cid, assunto=topic['id'], opcao=opcao['id']):
                        lido = ' '.join((topic['pergunta'], topic['resposta'], opcao['texto'], opcao['resposta']))
                        self.assertGreaterEqual(len(lido.split()), minimo)

    def test_continue_and_goodbye_have_their_own_lines_for_everyone(self):
        restos = []
        for cid, topics in self.ns['CHAT_ROTEIROS'].items():
            for topic in topics:
                continuar, encerrar = topic['opcoes']
                with self.subTest(cid=cid, assunto=topic['id']):
                    self.assertEqual(('continuar', 'encerrar'), (continuar['id'], encerrar['id']))
                    self.assertNotEqual(continuar['texto'], encerrar['texto'])
                    self.assertNotEqual(continuar['resposta'], encerrar['resposta'])
                if topic['id'] == 'despedida':
                    restos.append(continuar['resposta'])
        self.assertEqual(47, len(set(restos)))

    def test_goodbye_ends_the_conversation_until_the_phone_opens_again(self):
        self.finish_intro('st_mobile')
        self.assertTrue(self.ns['chat_roteiro_assuntos']('st_mobile'))
        self.choose('st_mobile', 'semana_1')
        self.assertTrue(self.choose('st_mobile', 'semana_1', 'encerrar'))
        self.assertEqual([], self.ns['chat_roteiro_assuntos']('st_mobile'))
        self.assertFalse(self.choose('st_mobile', 'pessoal_1'))
        self.ns['chat_fechar']()
        self.open('st_mobile')
        ids = [a['id'] for a in self.ns['chat_roteiro_assuntos']('st_mobile', limite=None)]
        self.assertIn('pessoal_1', ids)
        self.assertNotIn('semana_1', ids)

    def test_corporate_criteria_recollection_stays_with_co09_without_later_api_discovery(self):
        self.route = 'corporativo'
        self.ns['route_contacts_order'] = lambda: ['co_dev']
        self.ns['route_data'] = lambda: {'contacts_order': ['co_dev'], 'produto': 'SGC'}
        self.store.registros = {'co_reg_criterio'}
        self.store.im_semana_atual = 3
        self.finish_intro('co_dev')
        topic = next(t for t in self.ns['chat_roteiro_assuntos']('co_dev', limite=None)
                     if t['id'] == 'fato_co_reg_criterio')
        texts = [topic['titulo'], topic['pergunta'], topic['resposta']]
        texts += [value for option in topic['opcoes'] for field, value in option.items()
                  if field in ('texto', 'resposta')]
        for text in texts:
            self.assertNotRegex(text, r'(?i)\bAPI\b|integração|outro caminho de entrada')
        self.assertIn('Em atendimento', topic['resposta'])
        self.assertIn('vazia', topic['resposta'])
        self.assertTrue(self.choose('co_dev', topic['id']))
        self.assertEqual({'co_reg_criterio'}, self.store.registros)


if __name__ == '__main__':
    unittest.main()
