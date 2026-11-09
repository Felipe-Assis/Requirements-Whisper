"""Prévia compartilhada: cópias, contexto e memória, sem iniciar Ren'Py."""
from copy import deepcopy
from types import SimpleNamespace
import pickle
import unittest

from tools.test_entrega_projeto import load


class JoicePreviaTests(unittest.TestCase):
    def setUp(self):
        self.rota = "startup"
        self.s = SimpleNamespace(joice_conhecida=True, im_semana_atual=6,
            pistas_usadas=set(), aprendizagem={}, registros=set(),
            amizade_joice=4, game_hour=17, game_minute=10, energia_semana=6)
        self.ns = {"store": self.s, "_": lambda t: t, "__": lambda t: t,
                   "current_route": lambda: self.rota, "NOME_JOICE": "Joice"}
        for name in ("oficina_saude", "oficina_trocado", "oficina_farol", "entrega_projeto", "joice_previa"):
            load("game/logic/" + name + ".rpy", self.ns)

    def f(self, name, *args):
        return self.ns[name](*args)

    def startup(self):
        self.f("st_gastos_iniciar")
        self.s.st_interface_ordem = ["acoes", "lancamentos", "total"]

    def test_ausencia_nao_inicializa_oficinas_ou_memoria(self):
        before = deepcopy(vars(self.s))
        for rota in ("saude", "startup", "corporativo"):
            self.rota = rota
            self.assertIsNone(self.f("joice_previa_disponivel"))
        self.assertEqual(before, vars(self.s))
        self.assertIsNone(self.f("joice_previa_memoria"))
        self.assertEqual([], self.f("joice_previa_documentos"))

    def test_copia_atual_usa_ordem_e_valores_reais_sem_textos_livres(self):
        self.startup()
        self.s.st_oficina_gastos["linhas"][0]["nome"] = "NOME PARTICULAR {b}"
        self.s.st_oficina_gastos["linhas"][0]["valor"] = 2345
        before = deepcopy(vars(self.s))
        previa = self.f("joice_previa_disponivel")
        self.assertEqual("bancada", previa["origem"])
        self.assertEqual(["acoes", "lancamentos", "total"], previa["dados"]["ordem"])
        self.assertEqual(2345, previa["dados"]["linhas"][0]["valor"])
        self.assertNotIn("NOME PARTICULAR", str(previa))
        self.assertEqual(before, vars(self.s))
        previa["dados"]["ordem"].clear()
        previa["dados"]["linhas"][0]["valor"] = 0
        self.assertEqual(before, vars(self.s))

    def test_operacao_pendente_usa_entrega_com_origem_explicita(self):
        self.startup()
        self.assertIsNone(self.f("joice_previa_disponivel", "saude"))
        self.f("projeto_publicar", "startup")
        publicada = deepcopy(self.s.projeto_entregas)
        self.f("st_gastos_acao", "abrir", "AL-18")
        previa = self.f("joice_previa_disponivel")
        self.assertEqual("entrega", previa["origem"])
        self.assertEqual(4, len(previa["dados"]["linhas"]))
        self.assertEqual(publicada, self.s.projeto_entregas)
        self.s.projeto_entregas.clear()
        self.assertIsNone(self.f("joice_previa_disponivel"))

    def test_comentario_depende_da_tela_copiada_e_nao_do_store_atual(self):
        self.startup()
        acoes = self.f("joice_previa_disponivel")
        self.s.st_interface_ordem = ["total", "lancamentos", "acoes"]
        total = self.f("joice_previa_disponivel")
        self.assertNotEqual(self.f("joice_previa_comentario", acoes), self.f("joice_previa_comentario", total))
        comentario = self.f("joice_previa_comentario", acoes)
        self.s.st_oficina_gastos["linhas"].clear()
        self.assertEqual(comentario, self.f("joice_previa_comentario", acoes))

    def test_saude_sem_ensaio_nao_inventa_ficha_e_copia_so_presenca_dos_campos(self):
        self.rota = "saude"
        self.s.sa_cadastro_aberta = True
        previa = self.f("joice_previa_disponivel")
        self.assertEqual("", previa["dados"]["caso"])
        self.assertEqual({}, previa["dados"]["campos"])
        self.f("sa_cadastro_ensaiar", "nome_ausente")
        self.s.sa_cadastro_resultados["nome_ausente"]["candidato"]["mae"] = "NOME DA PARTICIPANTE"
        before = deepcopy(vars(self.s))
        previa = self.f("joice_previa_disponivel")
        self.assertEqual("nome_ausente", previa["dados"]["caso"])
        self.assertFalse(previa["dados"]["campos"]["nome"])
        self.assertNotIn("NOME DA PARTICIPANTE", str(previa))
        self.assertNotIn("Pessoa Gama", str(previa))
        self.assertEqual(before, vars(self.s))

    def test_farol_comenta_estado_publico_sem_notas_nomes_ou_motivo(self):
        self.rota = "corporativo"
        self.f("co_farol_iniciar")
        registro = self.s.co_farol_registros["48213"]
        registro.update(estado="Resolvido", estado_publico="Resolvido", solucao="", nota_interna="PRIVADO", titulo="Nome participante")
        registro["historico"].append({"autor": "Privado", "evento": "PRIVADO", "motivo": "TEXTO LIVRE"})
        before = deepcopy(vars(self.s))
        previa = self.f("joice_previa_disponivel")
        comentario = self.f("joice_previa_comentario", previa)
        self.assertIn("Resolvido", comentario)
        self.assertIn("explicação", comentario)
        for privado in ("PRIVADO", "TEXTO LIVRE", "Nome participante", "Kauã", "Edson"):
            self.assertNotIn(privado, str(previa))
        self.assertEqual(before, vars(self.s))

    def test_registro_antigo_sem_campos_nao_inventa_ficha(self):
        self.rota = "saude"
        self.s.sa_cadastro_aberta = True
        self.s.sa_cadastro_caso = "valido"
        self.s.sa_cadastro_resultados = {"valido": {"ordem": list(self.s.sa_cadastro_ordem), "provisorio": False}}
        previa = self.f("joice_previa_disponivel")
        self.assertEqual("", previa["dados"]["caso"])
        self.assertEqual({}, previa["dados"]["campos"])

    def test_so_confirmacao_grava_memoria_sem_alterar_outro_estado(self):
        self.startup()
        previa = self.f("joice_previa_disponivel")
        before = deepcopy(vars(self.s))
        self.f("joice_previa_comentario", previa)
        self.assertEqual({}, self.s.joice_previas)
        self.assertTrue(self.f("joice_previa_confirmar", previa))
        after = deepcopy(vars(self.s))
        after.pop("joice_previas")
        before.pop("joice_previas")
        self.assertEqual(before, after)
        memoria = self.f("joice_previa_memoria")
        self.assertEqual(previa, memoria["recorte"])
        self.assertEqual(6, memoria["semana"])
        self.assertEqual(self.f("joice_previa_comentario", previa), memoria["comentario"])
        previous = deepcopy(self.s.joice_previas)
        self.assertTrue(self.f("joice_previa_confirmar", previa))
        self.assertEqual(previous, self.s.joice_previas)

    def test_memoria_independente_preserva_versao_vista_e_filtra_rota(self):
        self.startup()
        previa = self.f("joice_previa_disponivel")
        self.f("joice_previa_confirmar", previa)
        self.s.st_interface_ordem = ["total", "acoes", "lancamentos"]
        self.s.st_oficina_gastos["linhas"].clear()
        previa["dados"]["linhas"].clear()
        memoria = self.f("joice_previa_memoria")
        self.assertEqual(4, len(memoria["recorte"]["dados"]["linhas"]))
        memoria["recorte"]["dados"]["linhas"].clear()
        self.assertEqual(4, len(self.f("joice_previa_memoria")["recorte"]["dados"]["linhas"]))
        self.s.joice_previas = pickle.loads(pickle.dumps(self.s.joice_previas))
        self.assertEqual(1, len(self.f("joice_previa_documentos")))
        self.rota = "corporativo"
        self.assertIsNone(self.f("joice_previa_memoria"))
        self.assertEqual([], self.f("joice_previa_documentos"))
        self.assertFalse(self.f("joice_previa_confirmar", memoria["recorte"]))

    def test_contexto_invalido_ou_payload_livre_nao_cria_memoria(self):
        self.startup()
        previa = self.f("joice_previa_disponivel")
        self.s.joice_conhecida = False
        self.assertFalse(self.f("joice_previa_confirmar", previa))
        self.s.joice_conhecida = True
        self.assertFalse(self.f("joice_previa_confirmar", previa, 0))
        self.assertFalse(self.f("joice_previa_confirmar", None))
        previa["dados"]["nota_livre"] = "Não compartilhar"
        self.assertFalse(self.f("joice_previa_confirmar", previa))
        self.assertEqual({}, self.s.joice_previas)

    def test_telefone_retoma_copia_antiga_e_nao_inventa_previa_em_outra_rota(self):
        load("game/logic/joice.rpy", self.ns)
        self.s.joice_conhecida = True
        self.startup()
        previa = self.f("joice_previa_disponivel")
        self.f("joice_previa_confirmar", previa)
        before = self.f("joice_chat_resposta", "Como ficou a interface?")
        self.s.st_interface_ordem = ["total", "lancamentos", "acoes"]
        self.s.st_oficina_gastos["linhas"].clear()
        self.assertEqual(before, self.f("joice_chat_resposta", "Como ficou a interface?"))
        self.assertIn(self.f("joice_previa_comentario", previa), before)
        self.rota = "corporativo"
        self.assertNotEqual(before, self.f("joice_chat_resposta", "Como ficou a interface?"))
        self.assertNotIn("revisão", self.f("joice_chat_resposta", "Como ficou a interface?"))


if __name__ == "__main__":
    unittest.main()
