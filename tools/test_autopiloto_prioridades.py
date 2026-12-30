"""O piloto acompanha novas ações e o chat autoral sem chamar a rede."""
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock
import random
import textwrap
import unittest

from tools import test_chat_roteiro as chat_fixture

ROOT = Path(__file__).resolve().parents[1]


def funcao_piloto(nome, namespace):
    lines = (ROOT / "game/tests/autopiloto.rpy").read_text(encoding="utf-8-sig").splitlines()
    inicio = next(i for i, line in enumerate(lines) if line.startswith("    def " + nome + "("))
    fim = next((i for i in range(inicio + 1, len(lines)) if lines[i].startswith("    def ")), len(lines))
    exec(compile(textwrap.dedent("\n".join(lines[inicio:fim])), "autopiloto.rpy", "exec"), namespace)
    return namespace[nome]


class AutopilotoCompatibilidadeTests(unittest.TestCase):
    def test_acao_nova_nao_quebra_ordem_de_prioridade(self):
        for modo in ("prioridade", "ultima"):
            with self.subTest(modo=modo):
                ops = [{"acao": acao, "poi": "campus_sala", "alvo": acao,
                        "valor": ("acao", "campus_sala", acao, acao)}
                       for acao in ("biblioteca_ler", "convivencia", "conversar")]
                ap = SimpleNamespace(voltas_mapa={}, mapa=modo, mapa_escolhas=[])
                ns = {"ap": ap, "store": SimpleNamespace(im_semana_atual=3, im_opcoes=lambda sem: ops),
                      "PRIORIDADE_MAPA": ["mentoria", "conversar", "descansar"], "LIMITE_VOLTAS_MAPA": 30,
                      "_erro": Mock()}
                resultado = funcao_piloto("_escolher_mapa", ns)()
                self.assertEqual(ops[2]["valor"], resultado)
                ns["_erro"].assert_not_called()

    def test_teste_animado_decide_e_pula_a_opcao_que_nao_encerra(self):
        caso = {"decisao": ("Qual versão?", [("A", "", ""), ("B", "", ""), (None, "", "")])}
        for modo, esperados in (("primeira", {"A"}), ("ultima", {"B"}), ("aleatorio", {"A", "B"})):
            with self.subTest(modo=modo):
                decidir = Mock()
                ns = {"store": SimpleNamespace(ta_caso=lambda: caso, ta_decidir=decidir),
                      "ap": SimpleNamespace(modo=modo, rng=random.Random(1))}
                funcao_piloto("_ordenar", ns)
                codigo = funcao_piloto("_teste_animado", ns)()
                self.assertIn(codigo, esperados)
                decidir.assert_called_once_with(codigo)

    def test_chat_do_piloto_usa_escolhas_reais_sem_rede(self):
        fixture = chat_fixture.RoteiroTests()
        fixture.setUp()
        fixture.open("st_mentora")
        for nome in ("chat_is_offline", "chat_roteiro_assuntos", "chat_roteiro_opcoes", "chat_roteiro_escolher", "chat_roteiro_pendente"):
            setattr(fixture.store, nome, fixture.ns[nome])
        ns = {"store": fixture.store, "ap": SimpleNamespace(chat_enviado=False), "_erro": Mock()}
        chat = funcao_piloto("_chat", ns)
        for esperado in (1, 3):
            self.assertIsNone(chat())
            self.assertEqual(esperado, len(fixture.store.chat_history))
            self.assertIsNone(chat(), "O piloto precisa aguardar o timer da resposta")
            self.assertEqual(esperado, len(fixture.store.chat_history))
            pendente = fixture.ns["chat_roteiro_pendente"]("st_mentora")
            self.assertTrue(fixture.ns["chat_roteiro_entregar"]("st_mentora", pendente))
        self.assertTrue(chat())
        self.assertEqual(4, len(fixture.store.chat_history))
        self.assertIn("apresentacao", fixture.store.chat_roteiro_progresso["st_mentora"]["concluidos"])
        self.assertEqual(["user", "assistant", "user", "assistant"],
                         [autor for autor, _ in fixture.store.chat_history])
        self.assertIsNone(fixture.ns["chat_roteiro_pendente"]("st_mentora"))
        self.assertFalse(fixture.store.is_waiting)
        self.assertEqual("", fixture.store.chat_request_token)
        self.assertNotIn("send_and_update_chat", fixture.ns)
        ns["_erro"].assert_not_called()


    def test_reserva_ensaia_e_sai_por_acao_visivel(self):
        casos = {"com": {"reserva": "18h30"}, "sem": {"reserva": None}}
        codigos = {"com": {"18h30": "manter", None: "perder"}, "sem": {None: "nada"}}
        estado = {"previsoes": {}, "versao": "equipe", "tentativas": []}
        store = SimpleNamespace(
            st_reserva=estado, ST_RESERVA_CASOS=casos, ST_RESERVA_CODIGOS=codigos,
            st_reserva_prever=lambda caso, codigo: estado["previsoes"].__setitem__(caso, codigo),
            st_reserva_rodar=lambda: estado["tentativas"].append(estado["versao"]),
            st_reserva_versao=lambda v: estado.update(versao=v),
            st_reserva_pronto=lambda: bool(estado["tentativas"]) and estado["tentativas"][-1] == "corrigida")
        ns = {"store": store, "ap": SimpleNamespace(modo="primeira")}
        reserva = funcao_piloto("_reserva", ns)
        passos = [reserva() for _ in range(5)]
        self.assertEqual([None, None, None, None, True], passos)
        self.assertEqual({"com": "manter", "sem": "nada"}, estado["previsoes"])
        self.assertEqual(["equipe", "corrigida"], estado["tentativas"])
        ns["ap"].modo = "ultima"
        self.assertTrue(reserva())


if __name__ == "__main__":
    unittest.main()
