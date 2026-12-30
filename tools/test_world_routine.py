"""Regras do mundo exercitadas sem iniciar o SDK Ren'Py."""
from pathlib import Path
from types import SimpleNamespace
import textwrap
import unittest

ROOT = Path(__file__).resolve().parents[1]


def load_init(path, namespace):
    lines = (ROOT / path).read_text(encoding="utf-8-sig").splitlines()
    blocks = []
    i = 0
    while i < len(lines):
        if lines[i].startswith("init") and lines[i].endswith("python:"):
            i += 1
            block = []
            while i < len(lines) and (not lines[i].strip() or lines[i].startswith(" ")):
                block.append(lines[i])
                i += 1
            blocks.append(textwrap.dedent("\n".join(block)))
        else:
            i += 1
    for block in blocks:
        exec(compile(block, str(path), "exec"), namespace)


class WorldNavigationTests(unittest.TestCase):
    def setUp(self):
        self.store = SimpleNamespace(im_local="mesa", im_minutos=120, im_semana_atual=1, game_hour=16, game_minute=0)
        self.ns = {"store": self.store, "_": lambda s: s, "__": lambda s: s,
                   "im_pois": lambda semana, rota=None: [dict(id="mesa", lugar="predio", estado="aberto"), dict(id="cafe", lugar="predio", estado="aberto"), dict(id="arquivo", lugar="predio", estado="futuro"), dict(id="praca", lugar="praca", estado="aberto")],
                   "im_trajeto": lambda origem, destino, rota=None: {"minutos": 10 if destino == "praca" else 0},
                   "im_lugar_do_poi": lambda pid, rota=None: "praca" if pid == "praca" else "predio"}
        load_init("game/logic/mundo_rotina.rpy", self.ns)

    def test_room_list_preserves_access_and_building(self):
        self.assertEqual(["mesa", "cafe"], [p["id"] for p in self.ns["im_salas_predio"](1)])
        self.assertFalse(self.ns["im_visita_disponivel"]("arquivo", 1))
        self.assertFalse(self.ns["im_visita_disponivel"]("inexistente", 1))

    def test_internal_visit_is_free_and_external_visit_needs_travel(self):
        self.store.im_minutos = 0
        self.assertTrue(self.ns["im_visita_disponivel"]("cafe", 1))
        self.assertFalse(self.ns["im_visita_disponivel"]("praca", 1))
        self.store.im_minutos = 10
        self.assertTrue(self.ns["im_visita_disponivel"]("praca", 1))


class CampusRoutineTests(unittest.TestCase):
    def setUp(self):
        self.store = SimpleNamespace(game_hour=16, game_minute=0, energia_semana=8, im_local="campus_sala", im_minutos=120, im_semana_atual=1, im_feitas={}, registros=set())
        self.route = {"mapa": {"pois": []}, "intermissoes": {1: {"inicio": (16, 0), "bloco": 120, "estudar": None}}}
        self.ns = {"store": self.store, "_": lambda s: s, "__": lambda s: s,
                   "current_route": lambda: "saude", "route_data": lambda rota=None: self.route,
                   "renpy": SimpleNamespace(log=lambda *a: None, notify=lambda *a: None, has_image=lambda *a: False),
                   "energia_cansaco": lambda: False, "energia_gastar": self.spend,
                   "chat_equipe_do_bloco": lambda: None, "chat_equipe_devolver": lambda: None,
                   "universidade_todas_guardadas": lambda rota=None: False,
                   "mentoria_dados": lambda rota=None: None, "mentoria_proximo": lambda rota=None: None,
                   "MAPA_LUGARES": {"predio_projeto": {"bairro": "campus"}},
                   "MAPA_ICONE_ACAO": {}, "MAPA_MEIOS": {}, "ROUTES": {"saude": self.route, "startup": {"mapa": {"pois": []}}, "corporativo": {"mapa": {"pois": []}}}}
        load_init("game/logic/state_time.rpy", self.ns)
        load_init("game/logic/intermissao.rpy", self.ns)
        load_init("game/logic/cenarios_novos.rpy", self.ns)
        # As ações novas (biblioteca, praia, laboratório) têm testes próprios; aqui só a rotina do campus.
        self.ns.setdefault("CENARIOS_ACOES", {})
        load_init("game/logic/joice.rpy", self.ns)
        load_init("game/logic/mundo_rotina.rpy", self.ns)
        load_init("game/data/campus_rotina.rpy", self.ns)
        self.store.im_fim = (18, 0)

    def spend(self, n, reason):
        self.store.energia_semana -= n

    def test_class_preview_stays_an_invitation_until_the_last_sheet(self):
        todas_guardadas = {"saude": False, "startup": True}
        self.ns["universidade_todas_guardadas"] = todas_guardadas.get
        rotulo = self.ns["im_rotulo"]
        self.assertEqual(self.ns["IM_ACOES"]["aula"]["nome"], rotulo("aula", None, rota="saude"))
        self.assertEqual("Rever as folhas do curso aberto", rotulo("aula", None, rota="startup"))

    def test_two_optional_commitments_use_same_time_and_week_record(self):
        self.assertEqual(["aula", "grupo"], [o["acao"] for o in self.ns["im_opcoes"](1)])
        op = self.ns["im_preparar"](1, ("acao", "campus_sala", "aula", "campus_sala"))
        self.ns["im_pagar_acao"](op)
        self.ns["im_aplicar_recompensa"](op)
        self.assertEqual((17, 0), (self.store.game_hour, self.store.game_minute))
        self.assertEqual(60, self.store.im_minutos)
        self.assertEqual(7, self.store.energia_semana)
        self.assertIsNone(self.ns["im_preparar"](1, op["valor"]))
        agenda = self.ns["campus_agenda"](1)
        self.assertEqual([True, False], [a["feita"] for a in agenda])
        self.assertEqual("16:00\u201318:00", agenda[0]["janela"])
        self.assertEqual(set(), self.store.registros)

    def test_insufficient_time_or_energy_never_spends_state(self):
        self.store.im_minutos = 44
        self.assertEqual([], self.ns["im_opcoes"](1))
        self.store.im_minutos = 120
        self.store.energia_semana = 0
        self.assertEqual([], self.ns["im_opcoes"](1))
        self.assertEqual((16, 0), (self.store.game_hour, self.store.game_minute))

    def test_group_recognizes_attendance_and_each_new_subject_once(self):
        self.store.campus_assuntos_conversados = {}
        self.store.universidade_caderno = {}
        self.store.biblioteca_convite = None
        self.assertIsNone(self.ns["campus_novidade"]())
        self.assertNotIn("companhia", self.ns["campus_titulo_grupo"]())
        self.ns['add_contact'] = lambda cid: None
        self.ns['add_friendship_point'] = lambda cid, delta: None
        op = self.ns["im_preparar"](1, ("acao", "campus_sala", "grupo", "campus_sala"))
        self.ns["im_pagar_acao"](op)
        self.ns["im_aplicar_recompensa"](op)
        self.assertEqual((75, 7), (self.store.im_minutos, self.store.energia_semana))
        self.assertIn("só companhia", self.ns["campus_titulo_grupo"]())
        # Recusar o convite deixa apenas o reencontro, sem lembrança de leitura.
        self.assertIsNone(self.ns["campus_novidade"]())
        self.assertFalse(self.ns["campus_convite_pendente"]())
        self.store.biblioteca_convite = ("saude", 2, "principal")
        self.assertTrue(self.ns["campus_convite_pendente"]())
        chave, texto = self.ns["campus_novidade"]()
        self.assertEqual(("convite", 2), chave)
        self.ns["campus_registrar_assunto"](chave)
        self.assertIsNone(self.ns["campus_novidade"]())
        self.store.im_semana_atual = 3
        self.assertEqual(("convite_passado", 2), self.ns["campus_novidade"]()[0])
        self.assertFalse(self.ns["campus_convite_pendente"]())
        self.store.biblioteca_convite = None
        self.store.im_feitas["saude"][2] = {"acoes": [["biblioteca", "biblioteca_companhia", "biblioteca"]]}
        chave, texto = self.ns["campus_novidade"]()
        self.assertEqual(("leitura", 2), chave)
        self.ns["campus_registrar_assunto"](chave)
        self.assertIsNone(self.ns["campus_novidade"]())
        self.ns["UNIVERSIDADE_TEMAS"] = {"criterio": {"ideias": [("antes_depois", "Comparar os dados")]}}
        nota = {"ideia": "antes_depois", "aplicacao": None}
        self.store.universidade_caderno = {"saude": {"criterio": nota}}
        self.assertIsNone(self.ns["campus_novidade"]())
        nota["aplicacao"] = {"semana": 2, "operacao": "ensaio"}
        chave, texto = self.ns["campus_novidade"]()
        self.assertIn("Comparar os dados", texto)
        self.ns["campus_registrar_assunto"](chave)
        self.assertIsNone(self.ns["campus_novidade"]())
        self.ns["current_route"] = lambda: "startup"
        self.assertIsNone(self.ns["campus_novidade"]())

    def test_agenda_starts_at_actual_block_time_after_late_scene(self):
        self.route['intermissoes'][2] = {'inicio': (16, 30), 'bloco': 180, 'mesmo_dia': True}
        self.store.im_hora_extra = 0
        self.ns['energia_desconto_bloco'] = lambda: 0
        self.ns['current_route'] = lambda: 'corporativo'
        self.ns['set_time'](17, 0)
        registro = self.ns['im_iniciar'](2, 'corporativo')
        self.assertEqual(150, registro['bloco'])
        self.assertEqual((19, 30), self.store.im_fim)
        self.assertEqual('17:00\u201319:30', self.ns['campus_agenda'](2, 'corporativo')[0]['janela'])

    def test_interior_selects_declared_morning_afternoon_and_night_aliases(self):
        self.route['mapa']['pois'].append({'id': 'central', 'bg': 'central_atendimento_tarde', 'bg_noite': 'central_atendimento_noite'})
        aliases = {'bg central_atendimento_manha', 'bg central_atendimento_tarde', 'bg central_atendimento_noite'}
        self.ns['renpy'].has_image = lambda alias: alias in aliases
        expected = ((5, 'noite'), (6, 'manha'), (11, 'manha'), (12, 'tarde'), (17, 'tarde'), (18, 'tarde'), (19, 'noite'), (23, 'noite'))
        for hour, period in expected:
            with self.subTest(hour=hour):
                self.ns['set_time'](hour, 0)
                self.assertEqual('central_atendimento_' + period, self.ns['im_poi_bg']('central', 1))

    def test_campus_agenda_keeps_each_night_window_and_closes_friday_activities(self):
        self.ns['current_route'] = lambda: 'startup'
        self.ns['energia_desconto_bloco'] = lambda: 0
        self.ns['energia_ganhar'] = lambda n, why: None
        self.store.im_hora_extra = 0
        self.store.agenda_semanas = {}
        self.store.agenda_semana_atual = 2
        self.store.im_noites_inicio = {'startup': 2}
        self.store.im_semana_atual = 0
        self.route['intermissoes'][2] = {'inicio': (15, 0), 'bloco': 210, 'mesmo_dia': False}
        load_init('game/logic/agenda_semanal.rpy', self.ns)
        self.ns['agenda_reservar'](2, 'terca', 'grupo')
        self.ns['agenda_reservar'](2, 'quinta', 'aula')
        for noite, atividade, hora, janela in (
                ('terca', 'grupo', (18, 30), '19:10–20:40'),
                ('quinta', 'aula', (19, 45), '19:45–21:15')):
            self.ns['set_time'](*hora)
            self.ns['im_iniciar'](2, bloco=noite)
            agenda = self.ns['campus_agenda'](2)
            self.assertEqual([atividade], [item['acao'] for item in agenda])
            self.assertEqual(janela, agenda[0]['janela'])
            self.ns['im_encerrar'](2)
        self.ns['im_iniciar'](2)
        self.assertEqual((15, 0), (self.store.game_hour, self.store.game_minute))
        self.assertEqual((18, 30), self.store.im_fim)
        self.assertEqual([], self.ns['campus_agenda'](2))


class WorldMapLightTests(unittest.TestCase):
    def setUp(self):
        self.store = SimpleNamespace(game_hour=9)

        class Matrix:
            def __init__(self, value):
                self.value = value

            def __mul__(self, other):
                return self.value, other.value

        self.files = {'images/mapa/cidade_base.png', 'images/mapa/cidade_tarde.png', 'images/mapa/cidade_noite.png'}
        self.ns = {'store': self.store, '_': lambda s: s,
                   'config': SimpleNamespace(screen_width=1920, screen_height=1080, overlay_screens=[]),
                   'renpy': SimpleNamespace(loadable=lambda p: p in self.files),
                   'MAPA_CIDADE': {'base': 'images/mapa/cidade_base.png'},
                   'Transform': lambda image, **kwargs: (image, kwargs),
                   'TintMatrix': Matrix, 'BrightnessMatrix': Matrix}
        load_init('game/logic/state_time.rpy', self.ns)
        load_init('game/scripts/mechanics/mapa_screen.rpy', self.ns)

    def test_period_art_and_buildings_receive_separate_lighting(self):
        for hora, base, luz in ((9, 'base', None), (15, 'tarde', ('#ffe2b8', 0.02)), (20, 'noite', ('#aab8ff', -0.12))):
            self.store.game_hour = hora
            self.assertEqual('images/mapa/cidade_' + base + '.png', self.ns['im_mapa_base']()[0])
            self.assertIsNone(self.ns['im_mapa_base']()[1]['matrixcolor'])
            self.assertEqual(luz, self.ns['im_predio_imagem']({'img': 'building.png', 'zoom': 1})[1]['matrixcolor'])

    def test_missing_period_art_tints_base_without_changing_ui(self):
        self.files = {'images/mapa/cidade_base.png'}
        self.store.game_hour = 20
        base = self.ns['im_mapa_base']()
        self.assertEqual('images/mapa/cidade_base.png', base[0])
        self.assertEqual(('#aab8ff', -0.12), base[1]['matrixcolor'])


class WorldTimeTests(unittest.TestCase):
    def setUp(self):
        self.store = SimpleNamespace(game_hour=15, game_minute=52)
        self.ns = {"store": self.store}
        load_init("game/logic/state_time.rpy", self.ns)

    def test_period_boundaries_follow_current_clock(self):
        for hour, expected in ((5, "noite"), (6, "manha"), (11, "manha"), (12, "tarde"), (17, "tarde"), (18, "tarde"), (19, "noite")):
            self.ns["set_time"](hour, 0)
            self.assertEqual(expected, self.ns["time_period"]())

    def test_narrative_night_starts_without_rewinding_clock(self):
        self.ns["time_at_least"](18, 0)
        self.assertEqual((18, 0), (self.store.game_hour, self.store.game_minute))
        self.ns["advance_minutes"](52)
        self.ns["time_at_least"](18, 0)
        self.assertEqual((18, 52), (self.store.game_hour, self.store.game_minute))


if __name__ == "__main__":
    unittest.main()
