"""O que tem de novo no tempo livre: regras exercitadas sem iniciar o SDK."""
from types import SimpleNamespace
import unittest

from tools.test_world_routine import load_init


class NovidadesDoTempoLivreTests(unittest.TestCase):
    def setUp(self):
        self.store = SimpleNamespace(
            game_hour=16, game_minute=0, energia_semana=8, im_local="campus_sala", im_minutos=120,
            im_semana_atual=1, im_bloco_atual="principal", im_feitas={}, registros=set(),
            campus_assuntos_conversados={}, universidade_caderno={}, biblioteca_convite=None,
            laboratorio_observado=False, laboratorio_defeito_visto=False, agenda_semanas={})
        self.route = {"mapa": {"pois": [
                          {"id": "cafe", "nome": "Café do térreo", "lugar": "predio_projeto", "abre": 1},
                          {"id": "feira", "nome": "Feira da praça", "lugar": "praca", "abre": 1}]},
                      "intermissoes": {1: {"inicio": (16, 0), "bloco": 120, "estudar": None, "agenda": {}},
                                       2: {"inicio": (16, 0), "bloco": 120, "estudar": None, "agenda": {}}}}
        self.novas = ["fila", "ia"]
        self.convivencia = {}
        self.ns = {"store": self.store, "_": lambda s: s, "__": lambda s: s, "convivencia_conversas_no_bloco": lambda *a: 0, "CONVIVENCIA_POR_TARDE": 2,
                   "current_route": lambda: "saude", "route_data": lambda rota=None: self.route,
                   "renpy": SimpleNamespace(log=lambda *a: None, notify=lambda *a: None, has_image=lambda *a: False),
                   "energia_cansaco": lambda: False, "energia_gastar": self.gastar,
                   "add_contact": lambda cid: None, "add_friendship_point": lambda cid, d: None,
                   "universidade_folhas_novas": lambda rota=None: list(self.novas),
                   "universidade_todas_guardadas": lambda rota=None: not self.novas,
                   "UNIVERSIDADE_TEMAS": {
                       "criterio": {"titulo": "Como outra pessoa confere isso?", "ideias": []},
                       "fila": {"titulo": "Quem é o próximo da fila?", "ideias": []},
                       "ia": {"titulo": "O que a IA deixou passar?", "ideias": []}},
                   "UNIVERSIDADE_NOVIDADES": ("fila", "ia"),
                   "AGENDA_GRUPO_ASSUNTOS": {"bancada": "Levar a anotação do lembrete que sumiu"},
                   "AMIGOS_DATA": {"developer_test": {"name": "Rafael"}},
                   "FAVORES_PESSOAS": {"favor_sergio": {"nome": "Sérgio"}},
                   "mentoria_dados": lambda rota=None: None, "mentoria_proximo": lambda rota=None: None,
                   "MAPA_LUGARES": {"predio_projeto": {"bairro": "campus"}, "praca": {"bairro": "centro"}},
                   "MAPA_ICONE_ACAO": {}, "MAPA_MEIOS": {"onibus": {"nome": "Ônibus"}},
                   "ROUTES": {"saude": self.route, "startup": {"mapa": {"pois": []}},
                              "corporativo": {"mapa": {"pois": []}}}}
        load_init("game/logic/state_time.rpy", self.ns)
        load_init("game/logic/intermissao.rpy", self.ns)
        load_init("game/logic/cenarios_novos.rpy", self.ns)
        self.ns.setdefault("CENARIOS_ACOES", {})
        load_init("game/logic/joice.rpy", self.ns)
        load_init("game/logic/mundo_rotina.rpy", self.ns)
        load_init("game/data/campus_rotina.rpy", self.ns)
        self.ns["im_trajeto_lugares"] = lambda a, b: (15, "onibus")
        self.store.im_fim = (18, 0)

    def gastar(self, n, motivo):
        self.store.energia_semana -= n

    def novidades(self, semana=1):
        return self.ns["mundo_novidades"](semana)

    def ids(self, semana=1):
        return [n["id"] for n in self.novidades(semana)]

    def fazer(self, acao, semana=1):
        op = self.ns["im_preparar"](semana, ("acao", "campus_sala", acao, "campus_sala"))
        self.ns["im_pagar_acao"](op)
        self.ns["im_aplicar_recompensa"](op)

    def test_folha_nova_traz_titulo_e_preco_da_aula(self):
        aula = next(n for n in self.novidades() if n["id"] == "aula")
        self.assertIn("Quem é o próximo da fila?", aula["texto"])
        self.assertIn("mais 1 folha nova", aula["texto"])
        self.assertEqual("60 min · −1 energia", aula["custo"])

    def test_bancada_vista_puxa_a_folha_de_criterio(self):
        self.novas = ["criterio", "fila", "ia"]
        self.store.laboratorio_defeito_visto = True
        aula = next(n for n in self.novidades() if n["id"] == "aula")
        self.assertIn("Como outra pessoa confere isso?", aula["texto"])
        self.assertIn("bancada", aula["texto"])

    def test_sem_folha_nova_releitura_e_gratuita_e_vai_para_o_fim(self):
        self.novas = []
        itens = self.novidades()
        aula = next(n for n in itens if n["id"] == "aula")
        self.assertTrue(aula["gratis"])
        self.assertIn("não gasta tempo nem energia", aula["custo"])
        self.assertEqual("aula", itens[-1]["id"])

    def test_grupo_distingue_primeiro_encontro_assunto_e_companhia(self):
        grupo = next(n for n in self.novidades() if n["id"] == "grupo")
        self.assertIn("primeiro encontro com Rafael", grupo["texto"])
        self.assertEqual("45 min · −1 energia", grupo["custo"])
        self.assertNotIn("companhia", self.ns["campus_titulo_grupo"]())
        self.fazer("grupo")
        self.store.im_semana_atual = 2
        grupo = next(n for n in self.novidades(2) if n["id"] == "grupo")
        self.assertIn("só companhia", grupo["texto"])
        self.assertIn("só companhia", self.ns["campus_titulo_grupo"]())
        self.store.laboratorio_observado = True
        grupo = next(n for n in self.novidades(2) if n["id"] == "grupo")
        self.assertIn("Levar a anotação do lembrete que sumiu", grupo["texto"])
        self.assertIn("lembrete que sumiu", self.ns["campus_titulo_grupo"]())

    def test_novidades_so_listam_o_que_cabe_e_nao_cobram_nada(self):
        antes = (self.store.game_hour, self.store.game_minute, self.store.im_minutos, self.store.energia_semana)
        self.novidades()
        self.assertEqual(antes, (self.store.game_hour, self.store.game_minute, self.store.im_minutos, self.store.energia_semana))
        self.store.im_minutos = 50
        self.assertEqual(["grupo"], self.ids())
        self.store.im_minutos = 20
        self.assertEqual([], self.ids())
        self.store.im_minutos = 120
        self.fazer("aula")
        self.assertNotIn("aula", self.ids())

    def test_reencontro_com_novidade_mostra_lugar_e_trajeto_sem_spoiler(self):
        self.ns["IM_ACOES"]["convivencia"] = {"min": 15, "energia": 0, "nome": "Conversar de passagem", "recompensa": "Conversa"}
        self.ns["IM_ORDEM_ACOES"].append("convivencia")
        encontros = {"sergio_feira": {"id": "sergio_feira", "cid": "favor_sergio", "poi": "feira"},
                     "sergio_cafe": {"id": "sergio_cafe", "cid": "favor_sergio", "poi": "cafe"}}
        self.ns["CONVIVENCIA_ENCONTROS"] = encontros
        self.ns["convivencia_elegiveis"] =lambda pid: [dict(e) for e in encontros.values() if e["poi"] == pid]
        self.ns["convivencia_nome"] = lambda eid: "Sérgio"
        self.ns["convivencia_tem_novidade"] = lambda eid: eid in self.convivencia
        self.assertNotIn("convivencia", self.ids())
        self.convivencia = {"sergio_feira", "sergio_cafe"}
        itens = [n for n in self.novidades() if n["id"] == "convivencia"]
        self.assertEqual(1, len(itens))
        self.assertIn("Sérgio", itens[0]["texto"])
        self.assertIn("Café do térreo", itens[0]["texto"])
        self.assertEqual("15 min · sem gastar energia", itens[0]["custo"])
        self.convivencia = {"sergio_feira"}
        item = next(n for n in self.novidades() if n["id"] == "convivencia")
        self.assertIn("Feira da praça", item["texto"])
        self.assertEqual("15 min + 15 de trajeto · sem gastar energia", item["custo"])

    def test_leitura_combinada_aparece_so_no_bloco_combinado(self):
        self.ns["CENARIOS_ACOES"]["biblioteca_companhia"] = {"min": 30, "energia": 0}
        self.ns["IM_ACOES"]["biblioteca_companhia"] = {"min": 30, "energia": 0, "nome": "Companhia", "recompensa": "Encontro"}
        self.ns["IM_ORDEM_ACOES"].append("biblioteca_companhia")
        self.route["mapa"]["pois"].append({"id": "biblioteca", "nome": "Biblioteca", "lugar": "predio_projeto",
                                           "abre": 1, "acoes": ["biblioteca_companhia"]})
        self.assertNotIn("biblioteca_companhia", self.ids())
        self.store.biblioteca_convite = ("saude", 1, "principal")
        item = next(n for n in self.novidades() if n["id"] == "biblioteca_companhia")
        self.assertIn("Rafael", item["texto"])
        self.assertEqual("30 min · sem gastar energia", item["custo"])

    def test_conversa_do_colega_em_outro_poi_nao_tira_o_grupo_da_tarde(self):
        # Estar no café ao longo da tarde não é compromisso no mesmo horário.
        self.route["intermissoes"][1]["agenda"] = {"cafe": ["developer_test"]}
        acoes = [o["acao"] for o in self.ns["im_opcoes"](1)]
        self.assertIn("conversar", acoes)
        self.assertIn("grupo", acoes)
        self.assertIn("grupo", self.ids())

    def reservar_grupo_na_terca(self):
        load_init("game/logic/agenda_semanal.rpy", self.ns)
        self.store.im_noites_inicio = {}
        self.ns["agenda_preparar_semana"](3)
        self.store.im_semana_atual = 3
        self.assertTrue(self.ns["agenda_reservar"](3, "terca", "grupo"))

    def test_falta_na_terca_vira_fala_uma_vez(self):
        self.reservar_grupo_na_terca()
        self.assertEqual(0, self.ns["campus_falta_grupo"]())
        self.ns["agenda_fechar_noite"](3, "terca")
        self.assertEqual(3, self.ns["campus_falta_grupo"]())
        self.ns["campus_registrar_assunto"](("falta", 3))
        self.assertEqual(0, self.ns["campus_falta_grupo"]())

    def test_presenca_na_terca_nao_gera_fala_de_falta(self):
        self.reservar_grupo_na_terca()
        self.assertTrue(self.ns["agenda_realizar"](3, "terca", "grupo"))
        self.ns["agenda_fechar_noite"](3, "terca")
        self.assertEqual(0, self.ns["campus_falta_grupo"]())

    def test_convite_so_quando_ha_proxima_janela(self):
        self.assertTrue(self.ns["campus_pode_convidar"]())
        self.store.im_semana_atual = 2
        self.assertFalse(self.ns["campus_pode_convidar"]())
        self.store.im_semana_atual = 1
        self.store.biblioteca_convite = ("saude", 2, "principal")
        self.assertFalse(self.ns["campus_pode_convidar"]())


if __name__ == "__main__":
    unittest.main()
