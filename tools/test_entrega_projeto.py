"""Publicação e avaliação das amostras, sem iniciar a interface Ren'Py."""
from pathlib import Path
from types import SimpleNamespace
import copy
import pickle
import textwrap
import unittest

ROOT = Path(__file__).resolve().parents[1]


def load(path, ns):
    lines = (ROOT / path).read_text(encoding="utf-8-sig").splitlines()
    i = 0
    while i < len(lines):
        if lines[i].startswith("default "):
            name, expr = lines[i][8:].split(" = ", 1)
            setattr(ns["store"], name, eval(expr, ns))
        if lines[i].startswith("init") and lines[i].endswith("python:"):
            i += 1
            block = []
            while i < len(lines) and (not lines[i].strip() or lines[i].startswith(" ")):
                block.append(lines[i])
                i += 1
            exec(textwrap.dedent("\n".join(block)), ns)
        else:
            i += 1


class EntregaTests(unittest.TestCase):
    def setUp(self):
        self.s = SimpleNamespace(pistas_usadas={"saude_p_cpf"}, aprendizagem={},
                                 game_hour=10, game_minute=0, registros=set())
        self.ns = {"store": self.s, "_": lambda x: x, "__": lambda x: x,
                   "current_route": lambda: "saude", "route_team": lambda r: ["a", "b"],
                   "get_friendship_point": lambda c: 10,
                   "route_data": lambda r: {"produto": r},
                   "route_records": lambda r: []}
        for name in ("finais", "oficina_saude", "oficina_trocado", "oficina_farol", "entrega_projeto", "avaliacao_projeto"):
            load("game/logic/" + name + ".rpy", self.ns)

    def f(self, name, *args):
        return self.ns[name](*args)

    def saude(self):
        self.s.sa_cadastro_aberta = True
        self.f("sa_cadastro_selecionar", "gravar")
        self.f("sa_cadastro_posicionar", 2)
        for case in self.ns["SA_CADASTRO_CASOS"]:
            self.f("sa_cadastro_ensaiar", case)

    def startup(self):
        self.f("st_gastos_iniciar")
        self.f("st_gastos_ensaiar")
        self.f("st_gastos_patch", "confirmar")
        self.f("st_gastos_acao", "abrir", "AL-18")
        self.f("st_gastos_acao", "cancelar")
        self.f("st_gastos_ensaiar")

    def farol(self):
        self.f("co_farol_escolher_patch", "atomico")
        for case, title in self.ns["CO_FAROL_CASOS"] + self.ns["CO_FAROL_PERFIS"]:
            self.f("co_farol_ensaiar", case)

    def test_tres_rotas_consistentes(self):
        for route, prepare in (("saude", self.saude), ("startup", self.startup), ("corporativo", self.farol)):
            with self.subTest(route=route):
                prepare()
                self.assertTrue(self.f("projeto_publicar", route))
                self.assertEqual("consistente", self.f("projeto_avaliar", route)["status"])

    def test_editar_preserva_entrega_e_leitura_nao_muda_store(self):
        self.saude()
        self.f("projeto_publicar", "saude")
        original = self.f("projeto_entrega", "saude")
        self.f("sa_cadastro_selecionar", "gravar")
        self.f("sa_cadastro_posicionar", 0)
        self.assertEqual(original, self.f("projeto_entrega", "saude"))
        read = self.f("projeto_entrega", "saude")
        read["configuracao"]["ordem"].clear()
        self.assertEqual(original, self.f("projeto_entrega", "saude"))
        self.f("projeto_publicar", "saude")
        self.assertEqual("pendente", self.f("projeto_avaliar", "saude")["status"])
        self.assertEqual(original, self.s.projeto_historico["saude"][0])

    def test_amizade_nao_compensa_falha_e_caso_ausente_nao_e_falha(self):
        self.s.sa_cadastro_aberta = True
        self.f("sa_cadastro_ensaiar", "nome_ausente")
        self.f("projeto_publicar", "saude")
        result = self.f("projeto_avaliar", "saude")
        self.assertEqual("revisao", result["status"])
        self.assertEqual("nao_observado", result["casos"]["duplicata"]["resultado"])
        self.ns["get_friendship_point"] = lambda c: 0
        self.assertEqual(result, self.f("projeto_avaliar", "saude"))

    def test_sem_entrega_antigo_e_autoavaliacao(self):
        self.s.escritas = {"x": {"checks": 4, "status": "confirmado"}}
        self.assertEqual("nao_avaliado", self.f("projeto_avaliar", "saude")["status"])
        self.assertFalse(self.f("projeto_aprendizagem", "saude")["demonstrada"])

    def test_correcao_preserva_primeira_tentativa_e_repeticao_idempotente(self):
        self.s.aprendizagem = {"st_d16_abordagem": False}
        self.startup()
        self.f("projeto_publicar", "startup")
        self.assertFalse(self.f("projeto_publicar", "startup"))
        self.assertEqual(1, len(self.s.projeto_historico["startup"]))
        self.assertEqual({"st_d16_abordagem": False}, self.s.aprendizagem)
        self.assertTrue(self.f("projeto_aprendizagem", "startup")["demonstrada"])
        self.assertEqual(1, self.f("projeto_aprendizagem", "startup")["com_apoio"])

    def test_evidencia_desatualizada_e_save_preservam_snapshot(self):
        self.startup()
        self.f("projeto_publicar", "startup")
        restored = pickle.loads(pickle.dumps(self.s.projeto_entregas))
        self.f("st_gastos_patch", "abrir")
        self.assertEqual(restored, self.s.projeto_entregas)
        self.s.projeto_entregas["startup"]["resultados"]["revisao"] = -1
        self.assertEqual("pendente", self.f("projeto_avaliar", "startup")["status"])

    def test_criticas_startup_e_farol_e_perfis_ausentes(self):
        self.f("st_gastos_iniciar")
        self.f("st_gastos_ensaiar")
        self.f("projeto_publicar", "startup")
        self.assertEqual("revisao", self.f("projeto_avaliar", "startup")["status"])
        self.f("co_farol_escolher_patch", "todos")
        self.f("co_farol_ensaiar", "outro")
        self.f("projeto_publicar", "corporativo")
        self.assertEqual("revisao", self.f("projeto_avaliar", "corporativo")["status"])
        self.f("co_farol_escolher_patch", "tela")
        self.f("co_farol_ensaiar", "solicitante_alheio")
        self.f("projeto_publicar", "corporativo")
        self.assertEqual("revisao", self.f("projeto_avaliar", "corporativo")["status"])
        self.f("co_farol_escolher_patch", "atomico")
        for case, title in self.ns["CO_FAROL_CASOS"]:
            self.f("co_farol_ensaiar", case)
        self.f("projeto_publicar", "corporativo")
        self.assertEqual("pendente", self.f("projeto_avaliar", "corporativo")["status"])

    def test_mudar_layout_invalida_sem_apagar_entrega(self):
        self.startup()
        self.f("projeto_publicar", "startup")
        previous = self.f("projeto_entrega", "startup")
        self.f("st_interface_colocar", "acoes", 0)
        self.assertEqual(previous, self.f("projeto_entrega", "startup"))
        self.f("projeto_publicar", "startup")
        self.assertEqual("pendente", self.f("projeto_avaliar", "startup")["status"])

    def test_acordo_ausente_pendente_nao_e_falha_observada(self):
        self.saude()
        self.s.pistas_usadas.clear()
        for case in self.ns["SA_CADASTRO_CASOS"]:
            self.f("sa_cadastro_ensaiar", case)
        self.f("projeto_publicar", "saude")
        result = self.f("projeto_avaliar", "saude")
        self.assertEqual("pendente", result["status"])
        self.assertEqual("pendente", result["casos"]["sem_documento"]["resultado"])

    def test_resultado_historico_e_documento_nao_mudam_partida(self):
        self.s.final_grade = "excelente"
        self.f("projeto_registrar_resultado_historico", "saude")
        self.assertEqual("excelente", self.s.projeto_resultados_historicos["saude"])
        self.assertIsNone(self.f("projeto_nota_compat", "saude"))
        self.s.final_grade = "ok"
        self.f("projeto_registrar_resultado_historico", "saude")
        self.assertEqual("excelente", self.s.projeto_resultados_historicos["saude"])
        self.saude()
        self.f("projeto_publicar", "saude")
        before = copy.deepcopy(vars(self.s))
        self.assertIn("Revisão demonstrada", self.f("projeto_documentos", "saude")[0]["corpo"])
        self.assertEqual(before, vars(self.s))

    def test_desfechos_cruzam_tres_rotas_com_relacoes_independentes(self):
        for route, prepare in (("saude", self.saude), ("startup", self.startup), ("corporativo", self.farol)):
            prepare()
            self.f("projeto_publicar", route)
            technical = self.f("projeto_avaliar", route)
            self.ns["get_friendship_point"] = lambda cid: 20
            close = self.f("projeto_epilogo_texto", route)
            self.ns["get_friendship_point"] = lambda cid: 0
            distant = self.f("projeto_epilogo_texto", route)
            self.assertNotEqual(close, distant)
            self.assertEqual(technical, self.f("projeto_avaliar", route))
            self.s.projeto_entregas[route]["resultados"] = {}
            self.ns["get_friendship_point"] = lambda cid: 20
            pending_close = self.f("projeto_epilogo_texto", route)
            self.ns["get_friendship_point"] = lambda cid: 0
            pending_distant = self.f("projeto_epilogo_texto", route)
            self.assertNotEqual(pending_close, pending_distant)


if __name__ == "__main__":
    unittest.main()
