"""Regras da Copa do Aterro sem SDK; execução: python -m unittest tools.test_campeonato."""
import copy
import pickle
import unittest
from types import SimpleNamespace
from tools.test_world_routine import load_init, ROOT


class CampeonatoTests(unittest.TestCase):
    def setUp(self):
        self.store = SimpleNamespace(favores_dados={}, favores_aceitos={}, im_semana_atual=4,
                                     im_bloco_atual="principal", game_hour=15, game_minute=0)
        self.ns = {"store": self.store, "_": lambda s: s, "__": lambda s: s,
                   "current_route": lambda: "saude", "renpy": SimpleNamespace(image=lambda *args: None)}
        load_init("game/logic/favores.rpy", self.ns)
        self.ns["FAVORES"] = {"copa_aterro": {}}
        load_init("game/data/campeonato.rpy", self.ns)
        load_init("game/logic/campeonato.rpy", self.ns)

    def call(self, name, *args):
        return self.ns["copa_" + name](*args)

    def test_elencos_limites_e_repeticao(self):
        for n in (5, 8):
            self.assertEqual(self.call("validar_pedido", list(range(n)), True, []), [])
        for n in (4, 9):
            self.assertIn("elenco", self.call("validar_pedido", list(range(n)), True, []))
        self.assertIn("repetido", self.call("validar_pedido", [1, 2, 3, 4, 5], True, [5]))
        self.assertIn("repetido", self.call("validar_pedido", [1, 1, 2, 3, 4], True, []))
        self.assertIn("adultos", self.call("validar_pedido", list(range(5)), False, []))

    def test_quinto_e_confirmacao_idempotente(self):
        confirmados = []
        for time in "ABCDE":
            confirmados, estado = self.call("confirmar_time", confirmados, time, True)
        self.assertEqual(confirmados, list("ABCD"))
        self.assertEqual(estado, "espera")
        self.assertEqual(self.call("confirmar_time", confirmados, "A", True), (list("ABCD"), "confirmado"))
        self.assertEqual(self.call("confirmar_time", [], "A", False), ([], "pendente"))

    def test_calendario_colisao_reserva_adversarios(self):
        self.assertIn("sobreposicao", self.call("validar_horarios", 840))
        self.assertEqual(self.call("validar_horarios", 870), [])
        self.assertIn("reserva", self.call("validar_horarios", 900))
        self.assertEqual(self.call("jogos", 1)[2]["times"], self.call("jogos", 2)[2]["times"])
        self.assertEqual(self.call("jogos", 2)[2]["inicio"], 960)
        self.assertEqual(self.call("jogos", 1)[0], self.call("jogos", 2)[0])

    def test_desempate_nao_usa_nome(self):
        a = {"time": "Z", "pontos": 3, "saldo": 2, "gols": 3}
        b = {"time": "A", "pontos": 3, "saldo": 1, "gols": 3}
        self.assertEqual(self.call("classificar", [b, a])[0]["time"], "Z")
        b["saldo"] = 2
        self.assertTrue(all(x["pendente"] for x in self.call("classificar", [b, a])))

    def test_teste_com_ajuda_preserva_autoria(self):
        self.call("testar", "cinco", "jogador")
        snapshot = self.store.favores_dados
        self.call("ajudar_testes")
        casos = self.call("estado")["casos"]
        self.assertEqual(casos["cinco"]["autor"], "jogador")
        self.assertEqual(casos["nove"]["autor"], "Danilo")
        self.assertEqual(len(snapshot["copa_aterro"]["escolhas"]["site"]["casos"]), 1)

    def test_rascunho_pode_reabrir_no_mesmo_bloco(self):
        load_init("game/logic/intermissao.rpy", self.ns)
        self.ns["CENARIOS_ACOES"] = set()
        self.ns["im_registro_semana"] = lambda *a, **k: {"acoes": [["copa_mesa", "favor", "copa_aterro:conferir"]]}
        self.assertFalse(self.ns["im_ja_feita"](4, "favor", "copa_mesa", "copa_aterro:conferir"))
    def test_formulario_recebe_confere_confirma_sem_promessa(self):
        self.call("alterar", "politica", "ordem_completos")
        self.call("receber_teste", "A", 4, "presencial", False)
        self.assertEqual(self.call("estado")["pedidos"]["A"]["estado"], "recebido")
        self.call("conferir_teste", "A")
        self.assertEqual(self.call("estado")["pedidos"]["A"]["estado"], "pendente")
        self.call("receber_teste", "A", 5, "presencial", False)
        self.call("conferir_teste", "A")
        self.call("confirmar_teste", "A")
        primeiro = copy.deepcopy(self.call("estado")["pedidos"]["A"])
        self.call("confirmar_teste", "A")
        self.assertEqual(self.call("estado")["pedidos"]["A"], primeiro)
        self.call("receber_teste", "B", 5, "digital", True)
        self.call("conferir_teste", "B")
        self.assertEqual(self.call("estado")["pedidos"]["B"]["estado"], "pendente")
        for time in "BCDE":
            self.call("receber_teste", time, 5, "digital", False)
            self.call("conferir_teste", time)
            self.call("confirmar_teste", time)
        self.assertEqual(self.call("estado")["pedidos"]["E"]["estado"], "espera")
        self.assertEqual(len({p["comprovante"] for p in self.call("estado")["pedidos"].values()}), 5)

    def test_sorteio_nao_confirma_antes_do_fechamento(self):
        self.call("alterar", "politica", "janela_sorteio")
        for time in "ABCDE":
            self.call("receber_teste", time, 5, "digital", False)
            self.call("conferir_teste", time)
            self.assertFalse(self.call("confirmar_teste", time))
        self.call("sorteio_teste")
        for time in "ABCDE":
            self.call("confirmar_teste", time)
        self.assertEqual(sum(p["estado"] == "confirmado" for p in self.call("estado")["pedidos"].values()), 4)
        self.assertEqual(self.call("estado")["pedidos"]["E"]["estado"], "espera")
    def test_documento_preserva_primeiro_pedido_e_correcao(self):
        self.call("alterar", "politica", "ordem_completos")
        self.call("receber_teste", "A", 4, "presencial", False)
        self.call("conferir_teste", "A")
        self.call("receber_teste", "A", 5, "presencial", False)
        self.call("conferir_teste", "A")
        historico = self.call("estado")["pedidos_historico"]
        self.assertEqual([p["estado"] for p in historico], ["recebido", "pendente", "recebido", "validado"])
        self.assertEqual(historico[1]["quantidade"], 4)
        self.assertIn("4 adultos", self.call("documento"))
        self.assertIn("5 adultos", self.call("documento"))
    def preparar_v1(self):
        self.call("ajudar_testes")
        self.call("horario", 870, "Tomás")
        self.call("alterar", "politica", "ordem_completos")
        self.call("alterar", "botao", "Enviar pedido")
        self.assertTrue(self.call("publicar", 1, "organização"))
        self.store.im_semana_atual = 6
        self.call("preparar_revisao")

    def test_aviso_exige_ciencia_e_publicacao_atomica(self):
        self.preparar_v1()
        antes = copy.deepcopy(self.call("estado"))
        self.assertFalse(self.call("publicar", 2, "jogador"))
        self.assertEqual(self.call("estado")["publica"], 1)
        self.call("confirmar_recebimento", "D", "Renato")
        self.call("alterar", "formato", "comparacao_curta")
        self.assertTrue(self.call("publicar", 2, "jogador"))
        self.assertFalse(self.call("publicar", 2, "jogador"))
        self.assertEqual(len(self.call("estado")["historico"]), 2)
        self.assertEqual(antes["recebimentos"]["D"], "pendente")
        self.assertEqual(self.call("estado")["historico"][0]["estado"], "substituida")

    def test_prazo_nao_publica_retroativo_e_consulta_nao_muta(self):
        self.preparar_v1()
        self.store.im_semana_atual = 7
        self.assertFalse(self.call("confirmar_recebimento", "D", "Renato"))
        self.assertFalse(self.call("publicar", 2, "jogador"))
        antes = copy.deepcopy(self.store.favores_dados)
        self.call("documento")
        self.assertEqual(antes, self.store.favores_dados)

    def test_snapshot_serializado_conserva_rascunho(self):
        self.call("testar", "quatro", "jogador")
        salvo = pickle.dumps(self.store.favores_dados)
        self.call("testar", "oito", "jogador")
        self.store.favores_dados = pickle.loads(salvo)
        self.assertEqual(list(self.call("estado")["casos"]), ["quatro"])
        self.assertEqual(self.call("estado")["publica"], 0)


class CopaMundoTests(unittest.TestCase):
    def setUp(self):
        import re
        self.store = SimpleNamespace(favores_dados={}, favores_aceitos={}, favores_itens={},
            favores_ctx=None, im_semana_atual=3, im_bloco_atual="principal", game_hour=15,
            game_minute=0, im_local="mesa", im_minutos=210, energia_semana=8)
        self.rota = "saude"
        self.reg = {"acoes": [], "pagas": [], "minutos_usados": 0}
        noop = lambda *a, **k: None
        self.ns = {"store": self.store, "_": lambda s: s, "__": lambda s: s, "gente_item_nome": lambda i: self.ns["FAVORES_HISTORIAS_ITENS"][i]["nome"],
            "current_route": lambda: self.rota,
            "route_contact_ids": lambda: [], "Transform": noop, "renpy": SimpleNamespace(image=noop, hide=noop,
            show_screen=noop, notify=noop, sound=SimpleNamespace(play=noop),
            has_image=lambda *a, **k: True, loadable=lambda p: (ROOT / "game" / p).exists()),
            "ROUTES": {r: {} for r in ("saude", "startup", "corporativo")}}
        dados = (ROOT / "game/data/favores_mundo.rpy").read_text(encoding="utf-8-sig")
        self.ns.update({n: n for n in re.findall(r'\bNOME_\w+', dados)})
        for path in ("game/logic/state_time.rpy", "game/logic/intermissao.rpy", "game/data/mapa_cidade.rpy",
                     "game/data/intermissoes_saude.rpy", "game/data/intermissoes_startup.rpy",
                     "game/data/intermissoes_corporativo.rpy", "game/data/favores.rpy",
                     "game/data/favores_historias.rpy", "game/logic/favores.rpy",
                     "game/data/campeonato.rpy", "game/logic/campeonato.rpy",
                     "game/data/favores_mundo.rpy", "game/logic/favores_mundo.rpy"):
            load_init(path, self.ns)
        self.ns.update(im_registro_bloco=lambda *a, **k: self.reg,
                       im_registro_semana=lambda *a, **k: self.reg,
                       _im_agregar=noop, energia_gastar=self.gastar,
                       CENARIOS_ACOES=set(), cenarios_motivo=lambda *a: None)
        self.ns["route_data"] = lambda rota=None: self.ns["ROUTES"][rota or self.rota]
        self.ns["im_lugar_do_poi"] = lambda pid, rota=None: next((p["lugar"] for p in self.ns["ROUTES"][rota or self.rota]["mapa"]["pois"] if p["id"] == pid), None)

    def gastar(self, n, motivo):
        self.store.energia_semana -= n

    def test_janelas_presenca_ordem_recusa_e_noite(self):
        f = self.ns
        a = f["favor_alvo"]("copa_aterro:conferir")
        self.assertEqual(f["favor_etapa_bloqueio"](a, 4), "ordem")
        f["favor_retornar"]("copa_aterro", "combinar")
        self.assertEqual(f["favor_etapa_bloqueio"](a, 3), "janela")
        self.store.im_semana_atual = 4
        self.assertIsNone(f["favor_etapa_bloqueio"](a))
        self.assertEqual(f["favor_etapa_bloqueio"](a, 6), "janela")
        for bloco in ("terca", "quinta"):
            self.store.im_bloco_atual = bloco
            self.assertEqual(f["favor_etapa_bloqueio"](a), "bloco")
            self.assertEqual(f["favor_presentes"]("copa_mesa", 4), [])
        self.store.im_bloco_atual = "principal"
        self.store.game_hour = 19
        self.assertIsNone(f["favor_etapa_bloqueio"](a))
        self.assertEqual(len(f["favor_presentes"]("copa_mesa", 4)), 3)
        f["favor_escolher"]("copa_aterro", "convite", "recusado")
        self.assertEqual(f["favor_etapa_bloqueio"](a), "recusado")

    def test_custos_reais_rotas_recusa_rascunho_energia_e_recompensa(self):
        f = self.ns
        for rota, origem, ida in (("saude", "mesa", 35), ("startup", "mesas", 15), ("corporativo", "mesas", 15)):
            self.rota = rota
            # A origem é a sala inicial declarada pela própria rota.
            origem = f["ROUTES"][rota]["mapa"]["inicio"]
            for semana, etapa in ((3, "combinar"), (4, "conferir"), (6, "remarcar"), (7, "retorno")):
                with self.subTest(rota=rota, semana=semana):
                    self.store.favores_dados = {}
                    self.store.favores_aceitos = {}
                    self.reg = {"acoes": [], "pagas": [], "minutos_usados": 0}
                    self.store.im_semana_atual = semana
                    self.store.im_local = origem
                    d = f["ROUTES"][rota]["intermissoes"][semana]
                    self.store.game_hour, self.store.game_minute = d["inicio"]
                    self.store.im_minutos = d["bloco"]
                    self.store.energia_semana = 1
                    trajeto = f["im_trajeto"](origem, "copa_mesa", rota)
                    self.assertEqual(trajeto["minutos"], ida)
                    alvo = "copa_aterro:" + etapa
                    a = f["favor_alvo"](alvo)
                    base = f["favor_base"](alvo)
                    op = {"poi": "copa_mesa", "acao": "favor", "alvo": alvo, "min_acao": base["min"],
                          "energia": base["energia"], "valor": ["acao", "copa_mesa", "favor", alvo]}
                    f["im_pagar_deslocamento"](op, trajeto)
                    f["favor_op_abrir"](a, op)
                    f["favor_op_fechar"](a, op, False)
                    self.assertEqual(self.store.im_minutos, d["bloco"] - ida, "recusa não cobra atividade")
                    f["favor_iniciar"]("copa_aterro")
                    f["favor_op_abrir"](a, op)
                    f["favor_op_fechar"](a, op, False)
                    depois = (self.store.im_minutos, self.store.energia_semana, self.store.game_hour, self.store.game_minute)
                    self.assertEqual(depois[0], d["bloco"] - ida - base["min"])
                    self.assertEqual(depois[1], 0 if etapa == "conferir" else 1)
                    self.assertFalse(f["im_ja_feita"](semana, "favor", "copa_mesa", alvo))
                    self.assertEqual(f["favor_base"](alvo)["min"], 0)
                    op.update(min_acao=0, energia=0)
                    f["favor_op_abrir"](a, op)
                    f["favor_op_fechar"](a, op, False)
                    self.assertEqual(depois, (self.store.im_minutos, self.store.energia_semana, self.store.game_hour, self.store.game_minute))
                    self.assertEqual(f["im_trajeto"]("copa_mesa", "favor_aterro", rota)["minutos"], 0)
                    if rota == "startup" and semana == 6:
                        self.assertEqual(f["time_period"](), "tarde")  # escurece às 19h
                        self.assertEqual((self.store.game_hour, self.store.game_minute), (18, 45))

    def test_saldo_insuficiente_e_energia_zero_bloqueiam_acao_real(self):
        f = self.ns
        f["favor_iniciar"]("copa_aterro")
        f["favor_retornar"]("copa_aterro", "combinar")
        self.store.im_semana_atual = 4
        self.store.im_local = "copa_mesa"
        self.store.energia_semana = 0
        op = f["_im_montar_opcao"](4, "copa_mesa", "favor", "copa_aterro:conferir", "saude", False)
        self.assertFalse(op["ok"])
        self.assertIn("energia", op["motivo"])
        self.store.energia_semana = 1
        self.store.im_minutos = 29
        op = f["_im_montar_opcao"](4, "copa_mesa", "favor", "copa_aterro:conferir", "saude", False)
        self.assertFalse(op["ok"])
        self.assertIn("tempo", op["motivo"])
        self.store.im_minutos = 30
        self.assertTrue(f["_im_montar_opcao"](4, "copa_mesa", "favor", "copa_aterro:conferir", "saude", False)["ok"])

    def test_relato_externo_so_apos_visita_e_sem_concluir_etapas(self):
        f = self.ns
        f["favor_iniciar"]("copa_aterro")
        f["favor_retornar"]("copa_aterro", "combinar")
        self.store.im_semana_atual = 4
        f["favor_retornar"]("copa_aterro", "conferir")
        self.assertFalse(f["copa_relato_publico"]())
        self.store.im_semana_atual = 7
        self.assertIsNone(f["copa_estado"]()["externa"])
        antes = copy.deepcopy(f["favor_estado"]("copa_aterro")["etapas"])
        self.assertTrue(f["copa_relato_publico"]())
        self.assertFalse(f["copa_relato_publico"]())
        self.assertEqual(f["favor_estado"]("copa_aterro")["etapas"], antes)
        self.assertFalse(f["favor_estado"]("copa_aterro")["concluido"])
        self.assertEqual(f["copa_estado"]()["casos"], {})

    def test_coexistencia_varal_e_tags_sem_remover_obras(self):
        f = self.ns
        self.assertEqual(f["favor_sala_bg"]("copa_mesa", 6), "copa_aterro_dia")
        f["favor_iniciar"]("varal_chuva")
        f["favor_concluir"]("varal_chuva", "montagem_confirmada")
        self.assertEqual(f["favor_sala_bg"]("copa_mesa", 6), "copa_aterro_dia")
        self.assertEqual(f["favor_sala_bg"]("favor_aterro", 6), "favor_aterro_abrigo_exposicao")
        self.assertTrue(set(("copa_tomas", "copa_danilo", "copa_renato")).issubset(f["FAVORES_TAGS_CENA"]))
        self.assertEqual(f["FAVORES_SALAS"]["copa_mesa"]["lugar"], "aterro")
        self.assertNotIn("copa_mesa", f["MAPA_LUGARES"], "a mesa usa o marcador existente do Aterro")
    def test_mesa_seca_segue_so_o_relogio_e_o_varal_fica_como_estava(self):
        f = self.ns
        def varal():
            return [f["favor_sala_bg"]("favor_aterro", 6) for self.store.game_hour in (9, 15, 20)]
        self.assertEqual(varal(), ["favor_aterro_abrigo", "favor_aterro_abrigo", "favor_aterro_abrigo_noite"])
        antes = [f["favor_sala_bg"]("copa_mesa", 6) for self.store.game_hour in (9, 15, 18, 20)]
        self.assertEqual(antes, ["copa_aterro_dia", "copa_aterro_dia", "copa_aterro_poente", "copa_aterro_noite"])
        f["favor_iniciar"]("varal_chuva")
        f["favor_concluir"]("varal_chuva", "montagem_confirmada")
        depois = [f["favor_sala_bg"]("copa_mesa", 6) for self.store.game_hour in (9, 15, 18, 20)]
        self.assertEqual(depois, antes, "a conclusão do Varal não muda o fundo da mesa")
        self.assertEqual(varal(), ["favor_aterro_abrigo_exposicao", "favor_aterro_abrigo_exposicao", "favor_aterro_abrigo_noite"])

    def test_arte_seca_nao_altera_os_originais_nem_os_20_finais_da_copa(self):
        import hashlib, json
        def sha(rel):
            return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()
        bg = "game/images/favores/bg/"
        originais = {"aterro_abrigo": "9635b11c8d52ee9e323fe5d41502035d33f08f29daa7fc4f300a96f93b491f92",
                     "aterro_abrigo_exposicao": "ae50b4418af87454a479b72ca5ed3e895d0d9d701df25e3e83a7362c2ed6fcdf",
                     "aterro_abrigo_noite": "8a7c99ed6afc097755a0cabe5483d48aa0f184006c4a44f30d00886be2705dfb"}
        for nome, esperado in originais.items():
            self.assertEqual(sha(bg + nome + ".png"), esperado, nome)
        manifesto = json.loads((ROOT / "docs/arte/campeonato-2026-11-13/arte/manifesto-final.json").read_text(encoding="utf-8"))
        self.assertEqual(len(manifesto["assets"]), 20)
        for a in manifesto["assets"]:
            self.assertEqual(sha(a["file"]), a["sha256"], a["file"])
        # A geometria das passagens é a mesma nas duas pontas; a arte seca só pode mudar a imagem.
        portas = self.ns["FAVORES_PORTAS"]
        self.assertEqual([p[1] for p in portas["copa_mesa"]], [p[1] for p in portas["favor_aterro"]])
        secos = {"dia": "5954aa0d1258a5809a328b81e62e358ac487bd51a621d8778953c34314d3f90e",
                 "noite": "b09669b5bf16374e9cb181a2a4660da75826a20cc5917026e83d9ee595f3190a"}
        entrega = json.loads((ROOT / "docs/arte/campeonato-2026-11-13/arte/fundo-seco/manifesto.json").read_text(encoding="utf-8"))
        self.assertEqual({a["arquivo"]: a["sha256"] for a in entrega["assets"]},
                         {bg + "copa_aterro_%s.png" % p: h for p, h in secos.items()})
        for periodo, esperado in secos.items():
            self.assertEqual(sha(bg + "copa_aterro_%s.png" % periodo), esperado)
            self.assertNotIn(esperado, originais.values())

    def test_documento_presente_consulta_sem_duplicacao(self):
        f = self.ns
        self.assertFalse(f["favor_entregar"]("copa_aterro", "copa_cartao"))
        f["favor_iniciar"]("copa_aterro")
        self.assertTrue(f["favor_entregar"]("copa_aterro", "copa_casos"))
        self.assertTrue(f["favor_entregar"]("copa_aterro", "copa_cartao"))
        self.assertFalse(f["favor_entregar"]("copa_aterro", "copa_cartao"))
        antes = copy.deepcopy(self.store.favores_dados)
        self.assertIn("Casos", f["favores_documentos"]()[0]["titulo"])
        self.assertIn("não registrados", f["favor_documento_corpo"]("copa_casos"))
        self.assertEqual(antes, self.store.favores_dados)
        self.assertTrue(f["favor_item_destino"]("copa_cartao", "quarto"))
        self.assertFalse(f["favor_item_destino"]("copa_cartao", "quarto"))

if __name__ == "__main__":
    unittest.main()

