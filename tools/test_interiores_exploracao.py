"""Objetos dos seis ambientes: acesso, inventário e notas sem recompensa extra."""
from copy import deepcopy
from pathlib import Path
from types import SimpleNamespace
import unittest

from tools.test_world_routine import load_init


class InteriorExplorationTests(unittest.TestCase):
    def setUp(self):
        self.route = 'saude'
        self.presentes = ['developer_requirements', 'doutora_1']
        self.quarto = False
        self.aberto = True
        self.joice_aqui = True
        # Telas à vista além do quarto: tag -> objeto de tela (`modal` como no Ren'Py).
        self.telas = {}
        self.store = SimpleNamespace(
            im_local='ambulatorio', im_semana_atual=4, im_bloco_atual='principal',
            im_minutos=120, game_hour=14, game_minute=0, energia_semana=8,
            item_garrafinha=True, garrafinha_cheia=True, item_caneta=True,
            item_notebook=True, item_bloco_de_notas=True, item_celular=True,
            caneta_emprestada_para='', caneta_gestos=set(),
            interior_inspecoes=set(), interior_exploracao_notas={},
            interior_exploracao_retornos=set(), registros=set(), aprendizagem={},
            joice_convite_casa=True, joice_conhecida=True, joice_caderno_visto=set(),
            interior_joice_agua_autorizada=False, interior_exploracao_selecoes={})
        self.ns = dict(store=self.store, current_route=lambda: self.route,
            _=lambda s: s, __=lambda s: s,
            renpy=SimpleNamespace(get_screen=self._get_screen, get_showing_tags=self._get_showing_tags),
            im_dados=lambda semana: {'dia': 'Sexta'} if semana else None,
            im_pois=lambda semana: [{'id': self.store.im_local, 'estado': 'aberto' if self.aberto else 'fechado'}],
            im_quem_esta=lambda poi, semana: self.presentes,
            im_nome=lambda cid: cid, campus_colega=lambda: 'developer_test',
            AGENDA_MENTORES={'saude': 'developer_requirements', 'startup': 'st_mentora', 'corporativo': 'co_mentora'},
            agenda_documentos=lambda rota=None: [], agenda_semana_visivel=lambda: 4)
        self.ns['joice_conhece'] = lambda: self.store.joice_conhecida
        self.ns['joice_presente'] = lambda *args: self.joice_aqui
        load_init('game/logic/inventory.rpy', self.ns)
        load_init('game/logic/objetos_uso.rpy', self.ns)
        load_init('game/logic/interiores_integracao.rpy', self.ns)
        load_init('game/data/interiores_exploracao.rpy', self.ns)
        load_init('game/logic/interiores_exploracao.rpy', self.ns)

    def _telas_a_vista(self):
        telas = dict(self.telas)
        if self.quarto:
            telas['quarto_ambiente'] = SimpleNamespace(modal=False)
        return telas

    # Mesma forma das APIs do Ren'Py usadas pelo código de produção (renpy.get_screen e
    # renpy.get_showing_tags); a camada é ignorada porque o fixture só tem a "screens".
    def _get_screen(self, name, layer=None, tag_only=False):
        return self._telas_a_vista().get(name)

    def _get_showing_tags(self, layer='master', sort=False):
        return list(self._telas_a_vista()) if sort else set(self._telas_a_vista())

    def mostrar_tela(self, tag, modal):
        self.telas[tag] = SimpleNamespace(modal=modal)

    def go(self, sala, rota=None):
        if rota:
            self.route = rota
        self.quarto = sala == 'quarto'
        self.store.im_local = sala

    def state(self):
        return (self.store.game_hour, self.store.game_minute, self.store.im_minutos,
                self.store.energia_semana, deepcopy(self.store.aprendizagem), set(self.store.registros))

    def test_six_distinct_rooms_and_at_most_24_actions(self):
        salas = self.ns['INTERIOR_SALAS']
        base = {'ambulatorio', 'sala_vidro', 'central', 'quarto', 'campus_sala', 'cafe'}
        self.assertEqual(base | {'joice_casa'}, set(salas))
        self.assertLessEqual(sum(len(salas[s]['acoes']) for s in base), 24)

    def test_rooms_and_sprite_files_exist_in_current_campaign(self):
        routes = {rota: {'contacts_order': []} for rota in ('saude', 'startup', 'corporativo')}
        data_ns = {'ROUTES': routes, '_': lambda s: s,
                   'IM_ACOES': {}, 'IM_ORDEM_ACOES': [], 'MAPA_ICONE_ACAO': {}}
        for rota in routes:
            load_init('game/data/intermissoes_' + rota + '.rpy', data_ns)
        load_init('game/data/campus_rotina.rpy', data_ns)
        data_ns.update(MAPA_LUGARES={}, AMIGOS_DATA={}, NOME_JOICE='Joice',
                       renpy=SimpleNamespace(loadable=lambda path: False))
        load_init('game/data/joice.rpy', data_ns)
        for sala, dados in self.ns['INTERIOR_SALAS'].items():
            if sala == 'quarto':
                continue
            rotas = [dados['rota']] if dados['rota'] else list(routes)
            for rota in rotas:
                self.assertIn(sala, [p['id'] for p in routes[rota]['mapa']['pois']])
        root = Path(__file__).resolve().parents[1]
        for sprite in self.ns['INTERIOR_EXPLORACAO_SPRITES'].values():
            self.assertTrue((root / 'game' / sprite['arquivo']).is_file())

    def test_closed_other_room_and_other_route_never_mutate(self):
        self.store.interior_inspecoes.add('saude_ficha')
        self.aberto = False
        self.assertFalse(self.ns['interior_nota_guardar']('ambulatorio'))
        self.aberto = True
        self.go('cafe')
        self.assertFalse(self.ns['interior_nota_guardar']('ambulatorio'))
        self.go('ambulatorio', 'startup')
        self.assertFalse(self.ns['interior_nota_guardar']('ambulatorio'))
        self.assertEqual({}, self.store.interior_exploracao_notas)

    def test_observation_is_required_before_project_note(self):
        self.assertNotIn('COMPAREI PAPEL', self.ns['interior_objeto_texto']('ambulatorio', 'bloco'))
        self.assertFalse(self.ns['interior_nota_guardar']('ambulatorio'))
        self.store.interior_inspecoes.add('saude_ficha')
        self.assertTrue(self.ns['interior_nota_guardar']('ambulatorio'))
        self.assertFalse(self.ns['interior_nota_guardar']('ambulatorio'))
        self.assertEqual(1, len(self.ns['interior_exploracao_documentos']('saude')))
        self.assertEqual([], self.ns['interior_exploracao_documentos']('startup'))

    def test_paid_observation_keeps_material_available_after_declining_note(self):
        self.store.im_feitas = {'saude': {4: {'acoes': [['ambulatorio', 'observar', 'ambulatorio']]}}}
        self.assertEqual(set(), self.store.interior_inspecoes)
        self.assertTrue(self.ns['interior_fonte_disponivel']('ambulatorio'))
        self.assertTrue(self.ns['interior_objeto_visivel']('ambulatorio', 'fonte'))
        self.assertEqual([], self.ns['interior_documentos']('saude'))

    def test_another_observation_does_not_unlock_specific_scene(self):
        self.store.im_feitas = {'saude': {3: {'acoes': [['ambulatorio', 'observar', 'ambulatorio']]}}}
        self.assertFalse(self.ns['interior_fonte_disponivel']('ambulatorio'))

    def test_opening_room_does_not_offer_empty_object_panel(self):
        self.go('quarto')
        self.store.item_bloco_de_notas = False
        self.store.item_garrafinha = False
        self.ns['config'] = SimpleNamespace(overlay_screens=[])
        load_init('game/scripts/mechanics/interiores_exploracao.rpy', self.ns)
        self.assertFalse(self.ns['interior_exploracao_overlay_visivel']())

    def _quarto_com_objetos(self):
        self.go('quarto')
        self.ns['config'] = SimpleNamespace(overlay_screens=[])
        load_init('game/scripts/mechanics/interiores_exploracao.rpy', self.ns)
        self.assertTrue(self.ns['interior_exploracao_overlay_visivel']())

    def test_object_button_is_suspended_under_any_modal_screen_and_returns(self):
        self._quarto_com_objetos()
        for modal in ('portal_vagas', 'curriculo_inicial', 'tela_futura_qualquer'):
            self.mostrar_tela(modal, modal=True)
            self.assertFalse(self.ns['interior_exploracao_overlay_visivel'](), modal)
            self.assertTrue(self.ns['sala_modal_por_cima']())
            del self.telas[modal]
            self.assertTrue(self.ns['interior_exploracao_overlay_visivel'](), modal)
            self.assertFalse(self.ns['sala_modal_por_cima']())

    def test_non_modal_screens_and_the_room_itself_do_not_suspend_the_button(self):
        self._quarto_com_objetos()
        self.mostrar_tela('hud_avisos', modal=False)
        self.assertTrue(self.ns['interior_exploracao_overlay_visivel']())
        self.mostrar_tela('im_interior', modal=True)
        self.assertFalse(self.ns['sala_modal_por_cima']())
        self.assertTrue(self.ns['sala_modal_por_cima'](ignorar=()))
        self.mostrar_tela('im_mapa', modal=True)
        self.assertTrue(self.ns['sala_modal_por_cima']())
        self.assertFalse(self.ns['sala_modal_por_cima'](ignorar=('im_interior', 'im_mapa')))

    def test_unowned_bottle_never_appears_or_gets_filled_at_joice_house(self):
        self.go('joice_casa')
        self.store.item_garrafinha = False
        self.store.garrafinha_cheia = False
        self.store.interior_joice_agua_autorizada = True
        self.assertFalse(self.ns['interior_objeto_visivel']('joice_casa', 'garrafa'))
        self.assertFalse(self.ns['reabastecer_garrafinha']())

    def test_reading_or_saving_note_does_not_spend_or_grant_progress(self):
        self.go('cafe')
        before = self.state()
        self.ns['interior_objeto_texto']('cafe', 'bloco')
        self.assertTrue(self.ns['interior_nota_guardar']('cafe'))
        self.assertEqual(before, self.state())

    def test_bottle_stays_owned_and_filling_requires_actual_cafe(self):
        self.go('cafe')
        self.assertTrue(self.ns['interior_acao']('cafe', 'beber'))
        self.assertFalse(self.ns['interior_acao']('cafe', 'beber'))
        self.assertTrue(self.store.item_garrafinha)
        self.assertTrue(self.ns['interior_acao']('cafe', 'reabastecer'))
        self.assertFalse(self.ns['interior_acao']('cafe', 'reabastecer'))
        self.go('campus_sala')
        self.ns['interior_acao']('campus_sala', 'beber')
        self.assertFalse(self.ns['interior_acao']('campus_sala', 'reabastecer'))

    def test_loan_return_and_repeat_use_existing_item_state(self):
        self.go('sala_vidro', 'startup')
        self.presentes = ['st_mentora']
        movimentos, feedback = [], []
        self.ns['INVENTARIO_MOVIMENTOS'].append(lambda *evento: movimentos.append(evento))
        self.ns['rw_audio_feedback'] = lambda evento: feedback.append(evento) or True
        self.assertTrue(self.ns['interior_acao']('sala_vidro', 'emprestar'))
        self.assertFalse(self.store.item_caneta)
        self.assertFalse(self.ns['interior_acao']('sala_vidro', 'emprestar'))
        self.store.caneta_emprestada_para = deepcopy(self.store.caneta_emprestada_para)
        self.assertTrue(self.ns['interior_acao']('sala_vidro', 'devolver'))
        self.assertTrue(self.store.item_caneta)
        self.assertFalse(self.ns['interior_acao']('sala_vidro', 'devolver'))
        self.assertFalse(self.ns['interior_acao']('sala_vidro', 'emprestar'))
        self.assertEqual([('emprestada', 'caneta', 'st_mentora'), ('devolvida', 'caneta', 'st_mentora')], movimentos)
        self.assertEqual(['item_emprestado', 'item_devolvido'], feedback)

    def test_missing_person_cannot_borrow_or_receive_a_return(self):
        self.go('cafe')
        self.presentes = []
        self.assertFalse(self.ns['interior_acao']('cafe', 'emprestar'))
        self.assertEqual([], self.ns['interior_retornos_disponiveis']('developer_requirements'))

    def test_personal_room_note_survives_route_choice(self):
        self.go('quarto')
        self.assertTrue(self.ns['interior_nota_guardar']('quarto'))
        self.assertEqual(1, len(self.ns['interior_exploracao_documentos']('startup')))
        self.quarto = False
        self.assertFalse(self.ns['interior_pode_acessar']('quarto'))

    def test_personal_note_does_not_leak_a_different_route_conversation(self):
        self.go('quarto')
        self.ns['interior_nota_guardar']('quarto')
        self.quarto = False
        self.go('cafe')
        self.ns['interior_retomo_registrar']('quarto', 'developer_requirements')
        other = self.ns['interior_exploracao_documentos']('startup')[0]
        self.assertNotIn('developer_requirements', other['corpo'])
        self.assertNotEqual('Retomada em conversa', other['estado'])

    def test_response_requires_note_and_presence_and_is_not_repeated(self):
        self.go('cafe')
        self.ns['interior_nota_guardar']('cafe')
        self.assertEqual(1, len(self.ns['interior_retornos_disponiveis']('developer_requirements')))
        self.assertTrue(self.ns['interior_retomo_registrar']('cafe', 'developer_requirements'))
        self.assertFalse(self.ns['interior_retomo_registrar']('cafe', 'developer_requirements'))
        self.assertEqual([], self.ns['interior_retornos_disponiveis']('developer_requirements'))
        self.assertIn('Conversa posterior', self.ns['interior_exploracao_documentos']('saude')[0]['corpo'])

    def test_save_copy_preserves_notes_and_water_state(self):
        self.go('cafe')
        self.ns['interior_nota_guardar']('cafe')
        self.ns['interior_acao']('cafe', 'beber')
        saved = deepcopy(self.store.__dict__)
        self.store.interior_exploracao_notas.clear()
        self.store.garrafinha_cheia = True
        self.store.__dict__.update(saved)
        self.assertFalse(self.store.garrafinha_cheia)
        self.assertEqual(1, len(self.ns['interior_exploracao_documentos']('saude')))

    def test_joice_house_requires_invitation_and_actual_presence(self):
        self.go('joice_casa')
        self.assertTrue(self.ns['interior_pode_acessar']('joice_casa'))
        self.store.joice_convite_casa = False
        self.assertFalse(self.ns['interior_objeto_visivel']('joice_casa', 'joice_caderno'))
        self.store.joice_convite_casa = True
        self.joice_aqui = False
        self.assertFalse(self.ns['interior_joice_caderno_registrar']())
        self.assertFalse(self.ns['interior_joice_permitir_agua']())

    def test_joice_water_permission_reuses_bottle_without_rewards(self):
        self.go('joice_casa')
        before = self.state()
        self.ns['interior_acao']('joice_casa', 'beber')
        self.assertFalse(self.ns['reabastecer_garrafinha']())
        self.assertTrue(self.ns['interior_joice_permitir_agua']())
        self.assertFalse(self.ns['interior_joice_permitir_agua']())
        self.assertTrue(self.ns['reabastecer_garrafinha']())
        self.assertEqual(before, self.state())
        self.assertTrue(self.store.item_garrafinha)
        self.ns['interior_acao']('joice_casa', 'beber')
        self.joice_aqui = False
        self.assertFalse(self.ns['reabastecer_garrafinha']())

    def test_joice_caderno_is_observation_only_and_no_loan_is_duplicated(self):
        self.go('joice_casa')
        self.assertTrue(self.ns['interior_joice_caderno_registrar']())
        self.assertFalse(self.ns['interior_joice_caderno_registrar']())
        self.assertEqual({4}, self.store.joice_caderno_visto)
        self.assertFalse(self.ns['interior_nota_guardar']('joice_casa'))
        self.assertFalse(self.ns['interior_acao']('joice_casa', 'emprestar'))
        self.assertTrue(self.store.item_caneta)

    def test_selected_object_survives_save_and_is_validated(self):
        self.go('cafe')
        self.assertTrue(self.ns['interior_selecionar_objeto']('cafe', 'caneta'))
        saved = deepcopy(self.store.interior_exploracao_selecoes)
        self.store.interior_exploracao_selecoes = deepcopy(saved)
        self.assertEqual('caneta', self.store.interior_exploracao_selecoes['cafe'])
        self.assertFalse(self.ns['interior_selecionar_objeto']('cafe', 'fonte'))


class InteriorBackgroundTests(unittest.TestCase):
    def setUp(self):
        self.store = SimpleNamespace(im_local='joice_casa', im_semana_atual=3,
            im_bloco_atual='principal', game_hour=15, game_minute=0,
            joice_conhecida=True, joice_convite_casa=True, joice_entrada_semana=1,
            joice_visita_local='', joice_encontros={})
        routes = {r: {'contacts_order': []} for r in ('saude', 'startup', 'corporativo')}
        self.ns = {'store': self.store, '_': lambda s: s, '__': lambda s: s,
            'ROUTES': routes, 'AMIGOS_DATA': {}, 'NOME_JOICE': 'Joice',
            'current_route': lambda: 'saude', 'route_data': lambda rota=None: routes[rota or 'saude'],
            'renpy': SimpleNamespace(loadable=lambda path: False, has_image=lambda name: False)}
        load_init('game/data/mapa_cidade.rpy', self.ns)
        load_init('game/logic/state_time.rpy', self.ns)
        load_init('game/logic/intermissao.rpy', self.ns)
        load_init('game/logic/cenarios_novos.rpy', self.ns)
        self.ns.setdefault('CENARIOS_ACOES', {})
        for rota in routes:
            load_init('game/data/intermissoes_' + rota + '.rpy', self.ns)
        load_init('game/data/campus_rotina.rpy', self.ns)
        load_init('game/logic/joice.rpy', self.ns)
        load_init('game/data/joice.rpy', self.ns)

    def test_house_uses_its_declared_day_afternoon_and_night_background(self):
        for hour, suffix in ((5, 'noite'), (6, 'dia'), (11, 'dia'), (12, 'tarde'), (17, 'tarde'), (18, 'tarde'), (19, 'noite'), (23, 'noite')):
            with self.subTest(hour=hour):
                self.ns['set_time'](hour, 0)
                self.assertEqual('joice_casa_' + suffix, self.ns['im_poi_bg']('joice_casa', 3))

    def test_authored_rain_occasion_and_campus_follow_existing_rules(self):
        self.store.im_semana_atual = 5
        for hour in (10, 19):
            self.ns['set_time'](hour, 0)
            self.assertEqual('joice_casa_chuva' + ('_noite' if hour == 19 else ''), self.ns['im_poi_bg']('joice_casa', 5))
            self.assertEqual('campus_sala_' + ('noite' if hour == 19 else 'dia'), self.ns['im_poi_bg']('campus_sala', 5))

    def test_map_list_preserves_content_without_loading_sprite_geometry(self):
        self.store.im_minutos = 120
        opcao = {'poi': 'mesa', 'acao': 'conversar', 'alvo': 'developer_quality',
                 'valor': ('acao', 'mesa', 'conversar', 'developer_quality'), 'ok': True}
        self.ns.update(config=SimpleNamespace(screen_width=1920, overlay_screens=[]),
                       im_opcoes=lambda *args, **kwargs: [opcao], favor_presentes=lambda *args: [], favor_locais=lambda semana: {}, convivencia_agenda=dict,
                       mentoria_disponivel=lambda *args: None, im_pista_lugar=lambda ops: None,
                       im_pista_rotulo=lambda pista: '')
        renpy = self.ns['renpy']
        renpy.display = SimpleNamespace(predict=SimpleNamespace(predicting=False))
        renpy.loadable = lambda path: True
        lidos = []

        def image_size(path):
            lidos.append(path)
            return (320, 180)

        renpy.image_size = image_size
        load_init('game/scripts/mechanics/mapa_screen.rpy', self.ns)
        mapa_estado = self.ns['im_mapa_estado']

        lista = mapa_estado(3, geometria=False)
        self.assertEqual([], lidos)
        mesa = next(sala for sala in lista['lugares']['predio_projeto']['salas'] if sala['id'] == 'mesa')
        self.assertIn(opcao, mesa['ops'])
        mapa = mapa_estado(3)
        self.assertTrue(lidos)

        def conteudo(estado):
            destinos = [{k: v for k, v in lugar.items() if k != 'cx'}
                        for lugar in estado['focaveis']]
            return estado['barra'], destinos

        self.assertEqual(conteudo(mapa), conteudo(lista))


if __name__ == '__main__':
    unittest.main()
