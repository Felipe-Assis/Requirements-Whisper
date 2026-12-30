"""Joice: presença, memória e escolhas sem alterar evidência técnica."""
from types import SimpleNamespace
import unittest
from pathlib import Path
import ast
import re
import textwrap
from tools.test_world_routine import load_init


class JoiceTests(unittest.TestCase):
    def setUp(self):
        self.route = "saude"
        self.store = SimpleNamespace(joice_conhecida=False, joice_intro_vista=False,
            joice_entrada_semana=None, joice_convite_casa=False, joice_encontros={},
            joice_fatos={}, joice_previas={}, contato_joice=False, disponivel_joice=True,
            im_semana_atual=1, im_bloco_atual="principal", im_local="joice_campus", game_hour=15, game_minute=0,
            item_caneta=True, caneta_emprestada_para="", caneta_gestos=set(), registros=set())
        self.routes = {r: {"mapa": {"pois": []}, "contacts_order": [],
            "intermissoes": {w: {"agenda": {}, "atividade": {}} for w in range(1, 9)}}
            for r in ("saude", "startup", "corporativo")}
        self.ns = {"store": self.store, "_": lambda s: s, "__": lambda s: s,
            "current_route": lambda: self.route, "route_data": lambda rota=None: self.routes[rota or self.route],
            "NOME_JOICE": "Joice", "AMIGOS_DATA": {}, "ROUTES": self.routes, "MAPA_LUGARES": {},
            "renpy": SimpleNamespace(loadable=lambda _: False, image=lambda *a: None),
            "add_contact": self.add_contact,
            "CHAT_FATOS": {"saude": [{"id": "sa_fato", "titulo": "Cadastro", "texto": "Exceções no cadastro"}],
                           "startup": [{"id": "st_fato", "titulo": "Beta", "texto": "Uso do beta"}]},
            "devolver_caneta": self.return_pen}
        load_init("game/logic/state_time.rpy", self.ns)
        load_init("game/data/joice.rpy", self.ns)
        load_init("game/logic/joice.rpy", self.ns)

    def add_contact(self, cid):
        self.assertEqual("joice", cid)
        self.store.contato_joice = True

    def return_pen(self, cid):
        if self.store.caneta_emprestada_para != cid:
            return False
        self.store.item_caneta = True
        self.store.caneta_emprestada_para = ""
        self.store.caneta_gestos.add(cid)
        return True

    def test_old_save_waits_for_future_campus_without_inventing_friendship(self):
        self.ns["joice_preparar_legado"](6)
        self.assertFalse(self.store.joice_conhecida)
        self.assertFalse(self.store.contato_joice)
        self.assertIsNone(self.ns["joice_local"](6))
        self.assertEqual("joice_campus", self.ns["joice_local"](7))
        self.ns["joice_preparar_legado"](7)
        self.assertEqual(7, self.store.joice_entrada_semana)

    def test_home_requires_invitation_and_actual_weekly_presence(self):
        self.ns["joice_apresentar"]()
        self.assertEqual("joice_campus", self.ns["joice_local"](3))
        self.store.joice_convite_casa = True
        self.assertEqual("joice_casa", self.ns["joice_local"](3))
        self.assertEqual("joice_cafe", self.ns["joice_local"](2))
        home = {"id": "joice_casa", "estado": "aberto", "motivo": None}
        self.assertEqual("fechado", self.ns["joice_poi_estado"](home, 2, self.route)["estado"])
        self.assertEqual("aberto", self.ns["joice_poi_estado"](home, 3, self.route)["estado"])
        self.store.im_bloco_atual = "quinta"
        self.assertFalse(self.ns["joice_presente"](3, "joice_casa"))

    def test_eight_meetings_are_optional_and_once_per_week(self):
        self.ns["joice_apresentar"]()
        self.assertTrue(self.ns["joice_encontro_concluir"](1, "ouvir"))
        self.assertFalse(self.ns["joice_encontro_concluir"](1, "estudar"))
        self.assertEqual("ouvir", self.store.joice_encontros[1]["escolha"])
        self.assertEqual(set(), self.store.registros)
        self.assertEqual(8, len(self.ns["JOICE_ROTINA"]))
        self.assertTrue(all("joice" in self.routes[r]["contacts_order"] for r in self.routes))
        self.assertTrue(all("joice" not in self.routes[r].get("team", []) for r in self.routes))

    def test_only_explicitly_shared_facts_of_current_route_reach_chat(self):
        self.ns["joice_apresentar"]()
        self.store.registros = {"sa_fato", "st_fato"}
        self.assertEqual([], self.ns["joice_fatos_compartilhados"]())
        self.assertFalse(self.ns["joice_compartilhar"]("st_fato"))
        self.assertTrue(self.ns["joice_compartilhar"]("sa_fato"))
        self.assertEqual(["sa_fato"], [f["id"] for f in self.ns["joice_fatos_compartilhados"]()])
        self.assertIn("Cadastro", self.ns["joice_chat_resposta"]("projeto"))
        self.route = "startup"
        self.assertEqual([], self.ns["joice_fatos_compartilhados"]())
        self.assertNotIn("Cadastro", self.ns["joice_chat_resposta"]("projeto"))

    def test_interface_questions_use_saved_preview_before_location_keywords(self):
        self.ns["joice_apresentar"]()
        load_init("game/logic/joice_previa.rpy", self.ns)
        preview = {"versao": 1, "rota": "saude", "origem": "bancada", "revisao": 2,
            "dados": {"ordem": ["validar", "duplicidade", "gravar"], "provisorio": False, "caso": "", "campos": {}}}
        self.assertTrue(self.ns["joice_previa_confirmar"](preview))
        comment = self.ns["joice_previa_comentario"](preview)
        for question in ("Onde vejo o total na interface que te mostrei?", "Como encontro a resposta na tela?"):
            with self.subTest(question=question):
                reply = self.ns["joice_chat_resposta"](question)
                self.assertIn(comment, reply)
                self.assertIn("revisão 2", reply)
        for question in ("Onde você está?", "Onde te encontro?"):
            with self.subTest(question=question):
                self.assertIn("mapa", self.ns["joice_chat_resposta"](question))

    def test_interface_question_without_shared_preview_does_not_invent_feedback(self):
        self.ns["joice_apresentar"]()
        load_init("game/logic/joice_previa.rpy", self.ns)
        reply = self.ns["joice_chat_resposta"]("Onde encontro a confirmação nesta tela?")
        self.assertIn("você pode me mostrar a tela", reply)
        self.assertNotIn("revisão", reply)
        self.assertEqual({}, self.store.joice_previas)

    def test_first_late_meeting_stays_at_campus_after_contact_is_added(self):
        self.store.im_semana_atual = 7
        self.store.joice_entrada_semana = 7
        self.store.joice_visita_local = "joice_campus"
        self.ns["joice_apresentar"]()
        self.assertEqual("joice_campus", self.ns["joice_local"](7))
        self.assertTrue(self.ns["joice_encontro_concluir"](7, "ouvir"))
        self.store.joice_visita_local = ""
        self.assertEqual("joice_campus", self.ns["joice_local"](7))
        self.assertEqual("campus", self.ns["joice_roupa"](7, "joice_campus"))

    def test_pen_uses_existing_inventory_and_never_duplicates(self):
        self.ns["joice_apresentar"]()
        self.assertTrue(self.ns["joice_emprestar_caneta"]())
        self.assertFalse(self.store.item_caneta)
        self.assertEqual("joice", self.store.caneta_emprestada_para)
        self.assertFalse(self.ns["joice_emprestar_caneta"]())
        self.store.im_local = "mesa"
        self.assertFalse(self.ns["joice_devolver_caneta"]())
        self.store.im_local = "joice_campus"
        self.assertTrue(self.ns["joice_devolver_caneta"]())
        self.assertTrue(self.store.item_caneta)
        self.assertFalse(self.ns["joice_emprestar_caneta"]())


class JoiceRouteIntegrationTests(unittest.TestCase):
    def test_real_route_contract_keeps_joice_out_of_managed_contacts_and_team(self):
        root = Path(__file__).resolve().parents[1]
        flags = (root / "game/logic/state_flags.rpy").read_text(encoding="utf-8-sig")
        friends = (root / "game/data/friends_data.rpy").read_text(encoding="utf-8-sig")
        developers = ast.literal_eval(re.search(r"DEVELOPERS = (\[.*?\])", flags, re.S)[1])
        contacts = ast.literal_eval(re.search(r"CONTACTS_ORDER = (\[.*?\])", friends, re.S)[1])
        ns = {"store": SimpleNamespace(chosen_job="saude"), "_": lambda s: s,
              "DEVELOPERS": developers, "CONTACTS_ORDER": contacts,
              "NOME_JOICE": "Joice", "NOME_INSTITUTO_SAUDE": "ISR-UG", "MAPA_LUGARES": {}, "AMIGOS_DATA": {},
              "renpy": SimpleNamespace(loadable=lambda _: False)}
        load_init("game/data/routes.rpy", ns)
        before = {}
        for route, data in ns["ROUTES"].items():
            data["mapa"] = {"pois": []}
            data["intermissoes"] = {w: {"agenda": {}, "atividade": {}} for w in range(1, 9)}
            before[route] = (ns["route_team"](route), ns["route_contact_ids"](route), data.get("final"))
        load_init("game/data/joice.rpy", ns)
        for route, data in ns["ROUTES"].items():
            with self.subTest(route=route):
                self.assertIn("joice", ns["route_contacts_order"](route))
                self.assertEqual(before[route], (ns["route_team"](route), ns["route_contact_ids"](route), data.get("final")))
                self.assertNotIn("joice", data["stakeholders"])


class JoiceNarrativeTests(unittest.TestCase):
    setUp = JoiceTests.setUp
    add_contact = JoiceTests.add_contact
    return_pen = JoiceTests.return_pen

    def source_label(self, label):
        root = Path(__file__).resolve().parents[1]
        source = (root / "game/story/joice.rpy").read_text(encoding="utf-8")
        return source.split("label " + label + ":\n", 1)[1].split("\nlabel ", 1)[0]

    def opening(self, label, **state):
        # Só as falas da abertura: para na primeira pose ou quando ela se senta.
        source = re.split(r"    show |    if im_local == .* and not joice_lugar:", self.source_label(label), maxsplit=1)[0]
        source = re.sub(r'^(\s*)joice (".*")$', r'\1falas.append(\2)', source, flags=re.M)
        context = dict(state, falas=[])
        exec(textwrap.dedent(source), context)
        return "\n".join(context["falas"])

    def test_postponing_audio_preserves_already_established_friendship(self):
        prefix = self.source_label("joice_apresentacao").split("    menu:", 1)[0]
        for command in re.findall(r"^    \$ (.*)$", prefix, re.M):
            exec(command, self.ns)
        self.assertTrue(self.store.joice_conhecida)
        self.assertTrue(self.store.contato_joice)

    def test_week_four_only_remembers_overload_when_player_heard_it(self):
        for choice in ("ouvir", "compartilhar", "pausa"):
            with self.subTest(choice=choice):
                text = self.opening("joice_semana_4", joice_encontros={2: {"escolha": choice}})
                self.assertEqual(choice == "ouvir", "Lembra que" in text)

    def test_late_week_two_campus_meeting_does_not_claim_cafe_service(self):
        campus = self.opening("joice_semana_2", im_local="joice_campus")
        cafe = self.opening("joice_semana_2", im_local="joice_cafe")
        self.assertNotIn("atendendo cinco mesas", campus)
        self.assertIn("atendendo cinco mesas", cafe)
        self.assertNotEqual(campus, cafe)


if __name__ == "__main__":
    unittest.main()
