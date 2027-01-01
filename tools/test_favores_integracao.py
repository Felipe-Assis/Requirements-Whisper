"""Regras do núcleo dos favores, sem abrir o motor: posse, ordem, janelas e dados.

O que depende de tela, menu ou salvar/carregar roda em game/tests/favores_integracao.rpy.
"""
from pathlib import Path
import re
from types import SimpleNamespace
import unittest

from tools.test_world_routine import ROOT, load_init


_FAVORES_MUNDO = (ROOT / "game/data/favores_mundo.rpy").read_text(encoding="utf-8")
IMAGENS_BG = set(re.findall(r"^image bg (favor_\w+) =", _FAVORES_MUNDO, re.M))


class FavoresNucleoTests(unittest.TestCase):
    def setUp(self):
        self.avisos, self.sons, self.notas = [], [], []
        self.store = SimpleNamespace(
            favores_aceitos={}, favores_dados={}, favores_itens={}, favores_ctx=None,
            im_semana_atual=3, im_bloco_atual="principal", game_hour=15, game_minute=0,
            joice_encontros={}, joice_convite_casa=False, im_local="", im_minutos=240, energia_semana=8)
        self.pagos = []
        self.trajeto = 0
        self.periodo = "tarde"
        self.ns = {"gente_item_nome": lambda i: self.ns["FAVORES_HISTORIAS_ITENS"][i]["nome"],
            "store": self.store, "_": lambda t: t, "__": lambda t: t,
            "current_route": lambda: "saude",
            "route_contact_ids": lambda: ["a", "b"],
            "time_period": lambda: self.periodo,
            "joice_conhece": lambda: True,
            "im_trajeto": lambda origem, destino, rota=None: {"minutos": self.trajeto},
            "joice_presente": lambda semana=None, poi=None: True,
            "im_salas_predio": lambda semana, rota=None: [],
            "im_pagar_acao": lambda op: self.pagos.append(op["valor"]),
            "im_aplicar_recompensa": lambda op: None,
            **{"NOME_FAVOR_" + n.upper(): n for n in ("Helena", "Nara", "Sergio", "Malu", "Aline", "Bento", "Celina", "Nina", "Nair", "Lia", "Guto", "Ademar", "Dora", "Iara")},
            "NOME_COPA_TOMAS": "Tomás Azevedo", "NOME_COPA_DANILO": "Danilo Moura", "NOME_COPA_RENATO": "Renato Nakamura",
            "NOME_NPC_ROOMMATE": "Rafa",
            "MAPA_LUGARES": {}, "IM_ACOES": {}, "IM_ORDEM_ACOES": [], "MAPA_ICONE_ACAO": {},
            "ROUTES": {r: {"mapa": {"pois": []}} for r in ("saude", "startup", "corporativo")},
            "renpy": SimpleNamespace(
                showing=lambda *a, **k: False,
                image=lambda *a, **k: None,
                show_screen=lambda *a, **k: self.avisos.append((a, k)),
                sound=SimpleNamespace(play=lambda *a, **k: self.sons.append(a)),
                notify=lambda texto: self.notas.append(texto),
                loadable=lambda caminho: (ROOT / "game" / caminho).is_file(),
                has_image=lambda nome: nome.replace("bg ", "") in IMAGENS_BG,
                hide=lambda tag: None),
        }
        for caminho in ("game/data/favores.rpy", "game/data/favores_historias.rpy", "game/logic/favores.rpy",
                        "game/data/campeonato.rpy", "game/logic/campeonato.rpy",
                        "game/data/favores_mundo.rpy", "game/logic/favores_mundo.rpy"):
            load_init(caminho, self.ns)
        self.f = self.ns

    def alvo(self, texto):
        return self.f["favor_alvo"](texto)

    def bloqueio(self, texto, semana):
        return self.f["favor_etapa_bloqueio"](self.alvo(texto), semana)

    def realizar(self, favor, etapa, semana):
        self.store.im_semana_atual = semana
        self.f["favor_retornar"](favor, etapa)

    # ---------- estado e posse ----------

    def test_aceite_e_conclusao_so_valem_uma_vez(self):
        self.assertFalse(self.f["favor_concluir"]("mostra", "x"))
        self.assertTrue(self.f["favor_iniciar"]("mostra"))
        self.assertFalse(self.f["favor_iniciar"]("mostra"))
        self.assertTrue(self.f["favor_concluir"]("mostra", "contribuicao_confirmada"))
        self.assertFalse(self.f["favor_concluir"]("mostra", "outra"))
        self.assertEqual("contribuicao_confirmada", self.f["favor_estado"]("mostra")["resultado"])
        self.assertEqual(1, len([a for a in self.avisos if a[0][0] == "favor_concluido_aviso"]))

    def test_consulta_devolve_copia_e_nao_altera_a_partida(self):
        self.f["favor_iniciar"]("prova")
        estado = self.f["favor_estado"]("prova")
        estado["escolhas"]["convite"] = "alterado"
        estado["itens"].append("falso")
        self.assertEqual("aceito", self.f["favor_estado"]("prova")["escolhas"]["convite"])
        self.assertEqual([], self.f["favor_estado"]("prova")["itens"])

    def test_registro_e_substituido_para_o_rollback(self):
        self.f["favor_iniciar"]("prova")
        antes = self.store.favores_dados
        self.f["favor_escolher"]("prova", "estudo", "registro")
        self.assertIsNot(antes, self.store.favores_dados)
        self.assertNotIn("estudo", antes["prova"]["escolhas"])

    def test_presente_so_entra_depois_do_aceite_e_nunca_duplica(self):
        self.assertFalse(self.f["favor_entregar"]("portfolio", "nara_zine"))
        self.f["favor_iniciar"]("portfolio")
        self.assertTrue(self.f["favor_entregar"]("portfolio", "nara_zine"))
        self.assertFalse(self.f["favor_entregar"]("portfolio", "nara_zine"))
        self.assertEqual(["nara_zine"], self.f["favor_estado"]("portfolio")["itens"])
        self.assertFalse(self.f["favor_entregar"]("mostra", "nara_zine"), "item de outro favor")
        self.assertFalse(self.f["favor_entregar"]("portfolio", "inexistente"))

    def test_emprestimo_tem_prazo_dono_e_nao_volta_como_premio(self):
        self.f["favor_iniciar"]("feira")
        self.assertFalse(self.f["favor_emprestar"]("feira", "feira_luminaria", "Nair", 2), "prazo vencido")
        self.assertFalse(self.f["favor_emprestar"]("feira", "feira_luminaria", "Nair", 9), "depois do calendário")
        self.assertFalse(self.f["favor_emprestar"]("feira", "feira_caixa_costura", "Nair", 8), "item próprio")
        self.assertTrue(self.f["favor_emprestar"]("feira", "feira_luminaria", "Nair", 8))
        self.assertFalse(self.f["favor_emprestar"]("feira", "feira_luminaria", "Nair", 8))
        self.assertEqual("emprestado", self.store.favores_itens["feira_luminaria"]["estado"])
        self.assertTrue(self.f["favor_devolver"]("feira", "feira_luminaria"))
        self.assertFalse(self.f["favor_devolver"]("feira", "feira_luminaria"))
        self.assertFalse(self.f["favor_emprestar"]("feira", "feira_luminaria", "Nair", 8))
        self.assertEqual("devolvido", self.store.favores_itens["feira_luminaria"]["estado"])

    def test_tigela_e_entrega_sem_aceitar_o_retrato(self):
        self.assertTrue(self.f["favor_emprestar"]("foto_joice", "jardim_tigela", "Responsável", 3))
        self.assertTrue(self.f["favor_devolver"]("foto_joice", "jardim_tigela"))
        self.assertEqual("entregue", self.store.favores_itens["jardim_tigela"]["estado"])
        self.assertNotIn("foto_joice", self.store.favores_aceitos)

    def test_troca_so_com_objeto_proprio_e_uma_vez(self):
        self.f["favor_iniciar"]("mostra")
        self.f["favor_entregar"]("mostra", "passe_colaborador")
        self.f["favor_iniciar"]("jantar")
        self.f["favor_entregar"]("jantar", "jantar_receita")
        self.f["favor_iniciar"]("feira")
        self.assertEqual(["passe_colaborador"], [i for i, _n in self.f["favor_trocas_disponiveis"]()])
        self.assertFalse(self.f["favor_trocar"]("feira", "jantar_receita", "feira_caixa_costura"))
        self.assertFalse(self.f["favor_trocar"]("feira", "passe_colaborador", "feira_luminaria"))
        self.assertTrue(self.f["favor_trocar"]("feira", "passe_colaborador", "feira_caixa_costura"))
        self.assertFalse(self.f["favor_trocar"]("feira", "passe_colaborador", "feira_porta_retrato"))
        self.assertEqual("trocado", self.store.favores_itens["passe_colaborador"]["estado"])
        self.assertEqual("posse", self.store.favores_itens["feira_caixa_costura"]["estado"])

    def test_ouvintes_recebem_so_mudancas_reais_com_item_e_favor(self):
        eventos = []
        self.f["FAVORES_EVENTOS"].append(lambda ev, fav, item: eventos.append((ev, fav, item)))
        self.f["favor_iniciar"]("feira")
        self.f["favor_entregar"]("feira", "feira_desenho")
        self.f["favor_entregar"]("feira", "feira_desenho")
        self.f["favor_emprestar"]("feira", "feira_luminaria", "Nair", 8)
        self.f["favor_devolver"]("feira", "feira_luminaria")
        self.f["favor_devolver"]("feira", "feira_luminaria")
        self.assertEqual([("aceito", "feira", None), ("recebido", "feira", "feira_desenho"),
                          ("emprestado", "feira", "feira_luminaria"), ("devolvido", "feira", "feira_luminaria")], eventos)
        self.assertEqual([], self.notas, "com ouvinte, o aviso é dele")

    def test_com_ouvinte_aceite_e_conclusao_vao_para_a_fila_dele_sem_tela_propria(self):
        eventos = []
        self.f["FAVORES_EVENTOS"].append(lambda ev, fav, item: eventos.append((ev, fav, item)))
        self.f["favor_iniciar"]("mostra")
        self.f["favor_concluir"]("mostra", "ok")
        self.assertEqual([("aceito", "mostra", None), ("concluido", "mostra", None)], eventos)
        self.assertEqual([], self.avisos, "nenhuma tela de aviso concorrente")
        self.assertEqual(2, len(self.sons), "os sons continuam")

    def test_sem_ouvinte_o_aviso_simples_continua(self):
        self.f["favor_iniciar"]("feira")
        self.f["favor_entregar"]("feira", "feira_desenho")
        self.assertEqual(1, len(self.notas))

    def test_destino_escolhido_na_historia_leva_o_mesmo_objeto_ao_quarto(self):
        self.f["favor_iniciar"]("foto_joice")
        self.f["favor_entregar"]("foto_joice", "foto_joice_bilhete")
        self.assertEqual(1, len(self.f["favores_mochila_dados"]()))
        self.f["favor_escolher"]("foto_joice", "destino_presente", "quarto")
        item = self.store.favores_itens["foto_joice_bilhete"]
        self.assertEqual(("quarto", 0), (item["destino"], item["slot"]))
        self.assertEqual([], self.f["favores_mochila_dados"](), "à vista, não na mochila")
        self.assertEqual(1, len(self.f["favor_quarto_desenho"]()))
        self.assertFalse(self.f["favor_item_destino"]("foto_joice_bilhete", "quarto"), "não duplica")
        self.f["favor_escolher"]("foto_joice", "destino_presente", "mochila")
        self.assertEqual(0, len(self.f["favor_quarto_desenho"]()))
        self.assertEqual(1, len(self.f["favores_mochila_dados"]()))

    def test_mesa_cheia_nao_registra_destino_do_presente_de_joice(self):
        for favor, item in (("mostra", "passe_colaborador"), ("portfolio", "nara_zine"),
                            ("concurso_joice", "amostra_tecido")):
            self.f["favor_iniciar"](favor)
            self.assertTrue(self.f["favor_entregar"](favor, item))
            self.assertTrue(self.f["favor_item_destino"](item, "quarto"))
        self.f["favor_iniciar"]("foto_joice")
        self.assertTrue(self.f["favor_entregar"]("foto_joice", "foto_joice_moldura"))

        self.assertFalse(self.f["favor_escolher"]("foto_joice", "destino_presente", "quarto"))
        self.assertNotIn("destino_presente", self.f["favor_estado"]("foto_joice")["escolhas"])
        self.assertTrue(self.f["favor_escolher"]("foto_joice", "destino_presente", "mochila"))
        self.assertEqual("mochila", self.store.favores_itens["foto_joice_moldura"]["destino"])
        self.assertEqual("mochila", self.f["favor_estado"]("foto_joice")["escolhas"]["destino_presente"])
        self.assertEqual(3, len(self.f["favor_quarto_desenho"]()))

    def test_objeto_que_sai_do_quarto_nao_reaparece_nem_ocupa_lugar(self):
        for favor, item in (("mostra", "passe_colaborador"), ("portfolio", "nara_zine"), ("jantar", "jantar_receita")):
            self.f["favor_iniciar"](favor)
            self.f["favor_entregar"](favor, item)
        self.assertTrue(self.f["favor_item_destino"]("passe_colaborador", "quarto"))
        self.assertTrue(self.f["favor_item_destino"]("nara_zine", "quarto"))
        self.assertEqual([0, 1], sorted(r["slot"] for r in self.store.favores_itens.values() if r.get("destino") == "quarto"))
        self.assertFalse(self.f["favor_item_destino"]("jantar_receita", "quarto"), "documento não é objeto de mesa")
        self.f["favor_iniciar"]("feira")
        self.assertTrue(self.f["favor_trocar"]("feira", "passe_colaborador", "feira_caixa_costura"))
        self.assertEqual(["nara_zine"], [i for i, r in self.store.favores_itens.items() if r.get("destino") == "quarto" and r["estado"] == "posse"])
        self.assertEqual(1, len(self.f["favor_quarto_desenho"]()), "o que foi trocado não volta à mesa")

    def test_quarto_enche_e_recusa_em_vez_de_sobrepor(self):
        tipos = self.f["FAVORES_QUARTO_SLOTS"]
        self.assertEqual(4, len(tipos["parede"]))
        for favor in ("varal_chuva", "campus_avesso"):
            self.f["favor_iniciar"](favor)
        self.f["favor_entregar"]("varal_chuva", "varal_impressao")
        self.f["favor_entregar"]("campus_avesso", "campus_suporte_fotos")
        self.assertTrue(self.f["favor_item_destino"]("varal_impressao", "quarto"))
        self.assertTrue(self.f["favor_item_destino"]("campus_suporte_fotos", "quarto"))
        posicoes = [p for _i, p, _t in self.f["favor_quarto_desenho"]()]
        self.assertEqual(len(posicoes), len(set(posicoes)))

    def test_arte_real_so_onde_o_arquivo_existe_e_sem_alias(self):
        self.f["favor_iniciar"]("prova")
        self.assertEqual("images/favores/artefatos/folha_prova_corrigida.png", self.f["favor_item_imagem"]("folha_prova"))
        self.f["favor_escolher"]("prova", "nota_revisada", 10)
        self.assertEqual("images/favores/artefatos/folha_prova_revisada.png", self.f["favor_item_imagem"]("folha_prova"))
        self.assertEqual(2, len(self.f["favor_item_imagem"]("cine_cartao_programa")))
        self.assertTrue(self.f["favor_item_imagem"]("varal_impressao").endswith("varal_impressao_tarde.png"))
        for item in ("feira_desenho", "feira_receita"):
            self.assertIsNone(self.f["favor_item_imagem"](item), item + " ainda não tem arte própria")
        # Entregues depois pelo produtor com o nome que o catálogo já usava: ligação direta, sem alias.
        for item, arquivo in (("campus_camera", "campus_camera"), ("jardim_tigela", "jardim_tigela"),
                              ("pontes_caderno", "pontes_caderno_amarelo")):
            self.assertEqual("images/favores/objetos/%s.png" % arquivo, self.f["favor_item_imagem"](item), item)
        self.f["favor_escolher"]("academia", "carimbo", False)
        self.assertTrue(self.f["favor_item_imagem"]("academia_cartao").endswith("sem_carimbos.png"))
        self.f["favor_escolher"]("academia", "carimbo", True)
        self.assertTrue(self.f["favor_item_imagem"]("academia_cartao").endswith("com_carimbos.png"))

    def test_pessoas_do_balao_so_com_favor_aceito_e_etapa_aberta(self):
        self.assertEqual([], self.f["favor_presentes"]("favor_galeria_corredor", 3), "convite ainda não aceito")
        self.f["favor_iniciar"]("portfolio")
        self.assertEqual(["favor_nara"], self.f["favor_presentes"]("favor_galeria_corredor", 3))
        self.assertEqual([], self.f["favor_presentes"]("favor_galeria_balcao", 3), "outra sala")
        self.realizar("portfolio", "preparar", 3)
        self.store.im_semana_atual = 3
        self.assertEqual([], self.f["favor_presentes"]("favor_galeria_corredor", 3), "retorno só em semana posterior")
        self.store.im_semana_atual = 4
        self.assertEqual(["favor_nara"], self.f["favor_presentes"]("favor_galeria_corredor", 4))
        self.assertEqual(("observando", "Rever a placa da exposição"), self.f["favor_atividade"]("favor_nara", "favor_galeria_corredor", 4))

    def test_toda_folha_das_historias_encontra_a_arte_real_sem_texto_so(self):
        pedidos = set()
        for caminho in (ROOT / "game/story/favores").glob("*.rpy"):
            pedidos |= set(re.findall(r'favor_historia_asset\("(\w+)"(?:, "(\w+)")?\)', caminho.read_text(encoding="utf-8")))
        self.assertTrue(pedidos)
        self.assertNotIn("campus_camera", {n for n, _p in pedidos})
        for nome, pasta in sorted(pedidos):
            pasta = pasta or "objetos"
            if nome in self.f["FAVORES_ASSET_COMPOSTOS"]:
                pecas = self.f["favor_asset_composto"](nome)
                self.assertTrue(pecas and all(c.startswith("images/favores/") for c in pecas), nome)
            elif nome == "cartoes_mostra":
                self.assertEqual(3, len(self.f["favor_historia_asset"](nome)))
            else:
                arquivo = "peca_cadeira_original" if nome == "peca_cadeira" else nome
                self.assertTrue((ROOT / "game/images/favores" / pasta / (arquivo + ".png")).is_file(), nome)

    def test_foto_de_joice_usa_as_versoes_do_cafe_quando_o_passeio_foi_la(self):
        self.assertTrue(self.f["favor_historia_asset"]("foto_joice_versoes")[0].endswith("foto_joice_banco_riso.png"))
        self.f["favor_escolher"]("foto_joice", "local", "cafe")
        self.assertTrue(self.f["favor_historia_asset"]("foto_joice_versoes")[0].endswith("foto_joice_cafe_cadeira_riso.png"))

    def test_cabine_e_mesa_de_artistas_sao_salas_reservadas_com_porta(self):
        for sala, de, favor in (("favor_cine_cabine", "favor_cine_sala", "cineclube"), ("favor_galeria_mesa", "favor_galeria_corredor", "portfolio")):
            self.assertTrue(self.f["FAVORES_SALAS"][sala]["reservada"])
            self.assertEqual(sala, self.f["FAVORES_ETAPA_POI"][favor]["continuidade"])
            self.assertIn(sala, [d for d, _r, _n in self.f["FAVORES_PORTAS"][de]])
            self.assertEqual(de, self.f["FAVORES_PORTAS"][sala][0][0])

    def test_documento_vai_para_o_notebook_e_nao_para_a_mochila(self):
        self.f["favor_iniciar"]("prova")
        self.f["favor_entregar"]("prova", "folha_prova")
        self.assertEqual([], self.f["favores_mochila_dados"]())
        self.assertEqual(["favor_doc_folha_prova"], [d["id"] for d in self.f["favores_documentos"]()])

    # ---------- agenda, ordem e presença ----------

    def test_ordem_e_semana_posterior(self):
        self.assertIsNone(self.bloqueio("mostra:preparar", 3))
        self.assertEqual("janela", self.bloqueio("mostra:preparar", 4))
        self.assertEqual("ordem", self.bloqueio("mostra:evento", 4))
        self.f["favor_iniciar"]("mostra")
        self.realizar("mostra", "preparar", 3)
        self.assertEqual("feita", self.bloqueio("mostra:preparar", 3))
        self.assertIsNone(self.bloqueio("mostra:evento", 4))
        self.store.im_bloco_atual = "terca"
        self.assertEqual("bloco", self.bloqueio("mostra:evento", 4), "noite reservada não recebe favor")

    def test_fundo_da_noite_so_existe_com_variante_escurecida_e_respeita_o_periodo(self):
        self.assertEqual("favor_galeria_corredor", self.f["favor_sala_bg"]("favor_galeria_corredor", 3))
        self.periodo = "noite"
        self.assertEqual("favor_galeria_corredor_noite", self.f["favor_sala_bg"]("favor_galeria_corredor", 3))
        self.assertEqual("favor_pontes_sala_plantao_noite", self.f["favor_sala_bg"]("favor_pontes_sala", 3))
        self.assertEqual("favor_academia_recepcao_tarde", self.f["favor_sala_bg"]("favor_academia_recepcao", 3), "im_poi_bg troca o sufixo")
        for poi, bg in self.f["FAVORES_BG"].items():
            if bg.startswith("favor_") and not bg.endswith(("_manha", "_tarde")):
                self.assertIn(bg + "_noite", IMAGENS_BG, poi)

    def test_blocos_que_comecam_as_18h_continuam_oferecendo_os_favores(self):
        # Startup s6 e Corporativo s8 começam às 18h; as etapas de semana única não podem sumir.
        self.store.game_hour, self.store.game_minute = 18, 0
        self.trajeto = 40
        self.assertIsNone(self.bloqueio("mostra:preparar", 3))
        poi = {"id": "favor_praca", "estado": "aberto"}
        self.assertEqual("aberto", self.f["favor_poi_estado"](poi, 3)["estado"])

    def test_mesma_ocasiao_nao_cumpre_duas_etapas(self):
        self.f["favor_iniciar"]("prova")
        self.realizar("prova", "preparar", 4)
        self.assertEqual("espera", self.bloqueio("prova:evento", 4))
        self.assertIsNone(self.bloqueio("prova:evento", 5))

    def test_recusar_fecha_o_convite_e_adiar_nao(self):
        self.f["favor_escolher"]("feira", "convite", "adiado")
        self.assertIsNone(self.bloqueio("feira:preparar", 7))
        self.f["favor_escolher"]("feira", "convite", "recusado")
        self.assertEqual("recusado", self.bloqueio("feira:preparar", 7))

    def test_visita_extra_exige_conclusao_reserva_e_outra_janela(self):
        self.f["favor_iniciar"]("mostra")
        self.assertEqual("conclusao", self.bloqueio("mostra:continuidade", 7))
        self.f["favor_concluir"]("mostra", "ok")
        self.assertEqual("acesso", self.bloqueio("mostra:continuidade", 7))
        self.store.im_semana_atual = 5
        self.f["favor_escolher"]("mostra", "acesso", True)
        self.assertEqual("janela", self.bloqueio("mostra:continuidade", 5), "antes da janela 6 a 8")
        self.assertIsNone(self.bloqueio("mostra:continuidade", 6))
        self.f["favor_escolher"]("mostra", "acesso", False)
        self.assertEqual("acesso", self.bloqueio("mostra:continuidade", 6))

    def test_continuidade_conversa_do_varal_e_da_foto_nao_pede_reserva(self):
        self.f["favor_iniciar"]("varal_chuva")
        self.f["favor_concluir"]("varal_chuva", "montagem_confirmada")
        self.assertEqual("retorno", self.bloqueio("varal_chuva:continuidade", 7))
        self.realizar("varal_chuva", "retorno", 7)
        self.assertEqual("retorno", self.bloqueio("varal_chuva:continuidade", 7), "só em outra ocasião")
        self.assertIsNone(self.bloqueio("varal_chuva:continuidade", 8))
        # o mesmo não vale para uma visita reservada, que continua exigindo o combinado
        self.f["favor_iniciar"]("academia")
        self.f["favor_concluir"]("academia", "ok")
        self.realizar("academia", "retorno", 6)
        self.assertEqual("acesso", self.bloqueio("academia:continuidade", 7))

    def test_desejo_de_visita_nao_vira_presenca(self):
        self.f["favor_iniciar"]("mostra")
        self.f["favor_concluir"]("mostra", "ok")
        self.f["favor_escolher"]("mostra", "acesso", True)
        self.assertNotIn("continuidade", self.f["favor_estado"]("mostra")["etapas"])

    def test_concurso_depende_da_conversa_da_semana_6_e_aceita_relato(self):
        self.f["favor_iniciar"]("concurso_joice")
        self.realizar("concurso_joice", "preparar", 4)
        self.assertEqual("joice_semana_6", self.bloqueio("concurso_joice:confirmar", 6))
        self.store.joice_encontros[6] = {"escolha": "ouvir"}
        self.assertIsNone(self.bloqueio("concurso_joice:confirmar", 6))
        self.realizar("concurso_joice", "confirmar", 6)
        self.assertEqual("janela", self.bloqueio("concurso_joice:relato", 7))
        self.assertIsNone(self.bloqueio("concurso_joice:relato", 8), "faltou ao evento")
        self.assertEqual("ordem", self.bloqueio("concurso_joice:retorno", 8))
        self.realizar("concurso_joice", "relato", 8)
        self.assertIsNone(self.bloqueio("concurso_joice:retorno", 8))
        self.assertNotIn("evento", self.f["favor_estado"]("concurso_joice")["etapas"])

    def test_evento_realizado_dispensa_o_relato(self):
        self.f["favor_iniciar"]("concurso_joice")
        for etapa, semana in (("preparar", 4), ("confirmar", 6), ("evento", 7)):
            self.realizar("concurso_joice", etapa, semana)
        self.assertEqual("evento_feito", self.bloqueio("concurso_joice:relato", 8))
        self.assertIsNone(self.bloqueio("concurso_joice:retorno", 8))

    def test_foto_exige_dois_encontros_reais_com_joice(self):
        self.assertEqual("encontros", self.bloqueio("foto_joice:preparar", 4))
        self.store.joice_encontros = {1: {}, 2: {}}
        self.assertIsNone(self.bloqueio("foto_joice:preparar", 4))
        self.ns["joice_conhece"] = lambda: False
        self.assertEqual("joice", self.bloqueio("foto_joice:preparar", 4))

    def test_variantes_da_foto_mudam_custo_e_lugar_antes_da_viagem(self):
        curta = self.f["favor_etapa_info"](self.alvo("foto_joice:preparar:curto"))
        cafe = self.f["favor_etapa_info"](self.alvo("foto_joice:preparar:cafe"))
        normal = self.f["favor_etapa_info"](self.alvo("foto_joice:preparar"))
        self.assertEqual((30, "favor_orla"), (curta["minutos"], curta["poi"]))
        self.assertEqual((45, "favor_cafe_esquina", "cafe_esquina"), (cafe["minutos"], cafe["poi"], cafe["lugar"]))
        self.assertEqual((45, "favor_orla", "orla"), (normal["minutos"], normal["poi"], normal["lugar"]))
        self.assertIsNone(self.alvo("mostra:preparar:cafe"))

    def test_jardim_e_independente_do_retrato_e_pede_tres_visitas(self):
        self.store.joice_convite_casa = True
        self.assertIsNone(self.bloqueio("jardim_joice:conhecer", 5))
        self.assertEqual("ordem", self.bloqueio("jardim_joice:tigela", 5))
        self.f["favor_escolher"]("foto_joice", "jardim_encontro", True)
        self.realizar("foto_joice", "jardim_conhecer", 3)
        self.assertEqual("espera", self.bloqueio("jardim_joice:tigela", 3))
        self.assertIsNone(self.bloqueio("jardim_joice:tigela", 5))
        self.realizar("foto_joice", "jardim_tigela", 5)
        self.assertEqual("espera", self.bloqueio("jardim_joice:retorno", 5))
        self.assertIsNone(self.bloqueio("jardim_joice:retorno", 6))
        self.assertNotIn("foto_joice", self.store.favores_aceitos)
        self.ns["joice_presente"] = lambda semana=None, poi=None: False
        self.assertEqual("presenca", self.bloqueio("jardim_joice:retorno", 6))

    def test_etapa_iniciada_e_cobrada_uma_vez(self):
        self.f["favor_iniciar"]("academia")
        op = {"valor": ("acao", "favor_academia_recepcao", "favor", "academia:preparar"), "alvo": "academia:preparar"}
        base = self.f["favor_base"]("academia:preparar")
        self.assertEqual((45, -1), (base["min"], base["energia"]))
        self.f["_favor_pagar"](self.alvo("academia:preparar"), op)
        self.f["_favor_pagar"](self.alvo("academia:preparar"), op)
        self.assertEqual(1, len(self.pagos))
        base = self.f["favor_base"]("academia:preparar")
        self.assertEqual((0, 0), (base["min"], base["energia"]))

    def test_fechar_restaura_contatos_mesmo_quando_a_etapa_volta_false(self):
        setattr(self.store, "disponivel_a", True)
        setattr(self.store, "disponivel_b", False)
        a = self.alvo("mostra:preparar")
        op = {"valor": ("acao", "campus_sala", "favor", "mostra:preparar"), "alvo": "mostra:preparar"}
        self.f["favor_op_abrir"](a, op)
        self.store.disponivel_a = False
        self.store.disponivel_b = True
        self.f["favor_op_fechar"](a, op, False)
        self.assertEqual((True, False), (self.store.disponivel_a, self.store.disponivel_b))
        self.assertIsNone(self.store.favores_ctx)
        self.assertEqual([], self.pagos, "convite recusado não é cobrado")

    # ---------- dados ----------

    def test_todo_item_do_catalogo_tem_dono_e_animal_nao_e_item(self):
        itens = self.f["FAVORES_HISTORIAS_ITENS"]
        self.assertEqual(set(itens), set(self.f["FAVORES_ITEM_FAVOR"]))
        self.assertTrue(set(self.f["FAVORES_ITEM_FAVOR"].values()) <= set(self.f["FAVORES"]))
        self.assertFalse([i for i in itens if "pingo" in i or "gato" in i or "jujuba" in i])
        for item in self.f["FAVORES_ITENS_TROCAVEIS"]:
            self.assertEqual("proprio", itens[item]["tipo"])

    def test_toda_etapa_tem_sala_no_mapa_e_o_lugar_bate_com_a_historia(self):
        salas = self.f["FAVORES_SALAS"]
        existentes = {"campus_sala": "predio_projeto", "cidade_oficina": "aceleradora", "joice_casa": "casa_joice"}
        for favor_id, historia in self.f["FAVORES_HISTORIAS"].items():
            for etapa in historia["etapas"]:
                poi = self.f["FAVORES_ETAPA_POI"][favor_id][etapa["id"]]
                lugar = existentes.get(poi) or salas[poi]["lugar"]
                self.assertEqual(etapa["lugar"], lugar, (favor_id, etapa["id"]))
        for (favor_id, etapa), dados in self.f["FAVORES_ETAPAS_EXTRA"].items():
            poi = self.f["FAVORES_ETAPA_POI"][favor_id][etapa]
            self.assertEqual(dados["lugar"], existentes.get(poi) or salas[poi]["lugar"])

    def test_fundos_portas_e_objetos_apontam_para_arquivos_e_salas_reais(self):
        declaracoes = dict(re.findall(r"^image bg (\w+)\s*=\s*(.+)$", "\n".join(
            p.read_text(encoding="utf-8") for p in (ROOT / "game/data").rglob("*.rpy")), re.M))
        for poi, bg in self.f["FAVORES_BG"].items():
            self.assertIn(poi, self.f["FAVORES_SALAS"])
            # Reservas preservadas em disco não são consumidores ativos.
            self.assertIn(bg, declaracoes, "fundo ativo sem image bg: " + bg)
            for caminho in re.findall(r'"(images/[^"\n]+\.png)"', declaracoes[bg]):
                self.assertTrue((ROOT / "game" / caminho).is_file(), caminho)
        for poi, portas in self.f["FAVORES_PORTAS"].items():
            self.assertIn(poi, self.f["FAVORES_SALAS"])
            for destino, rect, _r in portas:
                self.assertEqual(self.f["FAVORES_SALAS"][poi]["lugar"], self.f["FAVORES_SALAS"][destino]["lugar"])
                x, y, w, h = rect
                self.assertTrue(x >= 40 and x + w <= 1240 and y >= 130 and y + h <= 620, (poi, destino))
        for poi, objetos in self.f["FAVORES_OBJETOS"].items():
            self.assertIn(poi, self.f["FAVORES_SALAS"])
            for _oid, asset, pasta, _pos, _tam, _nome, _vis, _txt in objetos:
                self.assertTrue((ROOT / "game/images/favores" / pasta / (asset + ".png")).is_file(), asset)

    def test_seis_lugares_novos_no_mapa_com_arte_e_trajeto(self):
        lugares = self.ns["MAPA_LUGARES"]
        self.assertEqual({"mercado", "cineclube", "galeria", "academia", "pontes"}, set(lugares))
        for lid in lugares:
            self.assertTrue((ROOT / "game/images/mapa/lugares" / (lid + ".png")).is_file(), lid)

    def test_reservadas_so_aparecem_com_visita_possivel(self):
        self.f["favor_iniciar"]("academia")
        self.f["favor_concluir"]("academia", "ok")
        poi = {"id": "favor_academia_estudio", "estado": "aberto"}
        self.store.im_semana_atual = 4
        self.assertIsNone(self.f["favor_poi_estado"](poi, 4))
        self.f["favor_escolher"]("academia", "acesso", True)
        self.assertIsNone(self.f["favor_poi_estado"](poi, 4), "mesma semana da reserva")
        self.store.im_semana_atual = 5
        self.assertEqual("favor_academia_estudio", self.f["favor_poi_estado"](poi, 5)["id"])
        self.store.im_local = "favor_academia_estudio"
        self.store.im_semana_atual = 8
        self.assertIsNotNone(self.f["favor_poi_estado"](poi, 8), "quem está na sala não a perde")
        self.assertIsNone(self.f["favor_poi_estado"]({"id": "favor_praca", "estado": "aberto"}, 2))


class FavoresPreservacaoTests(unittest.TestCase):
    def test_ganchos_no_motor_sao_pontuais(self):
        motor = (ROOT / "game/logic/intermissao.rpy").read_text(encoding="utf-8")
        for gancho in ("favor_poi_estado(q, semana, rota)", "favor_base(alvo) if acao == \"favor\"",
                       "pares.extend(favor_pares(pid, semana, rota))", "favor_rotulo(alvo)"):
            self.assertEqual(1, motor.count(gancho), gancho)
        fluxo = (ROOT / "game/scripts/mechanics/intermissao_fluxo.rpy").read_text(encoding="utf-8")
        self.assertIn("call favor_executar(im_op)", fluxo)

    def test_historia_de_joice_nao_usa_indice_sem_aspas_na_interpolacao(self):
        # [joice_fato[titulo]] avalia `titulo` como variável e derruba a conversa da semana 2.
        texto = (ROOT / "game/story/joice.rpy").read_text(encoding="utf-8")
        self.assertEqual([], re.findall(r"\[\w+\[[A-Za-z_]\w*\]", texto))

    def test_historias_com_sprites_devolvem_o_cenario_e_nao_usam_scene(self):
        for arquivo, label in (("03_concurso_joice", "favor_historia_concurso_joice"), ("08_campus_avesso", "favor_historia_campus_avesso"),
                               ("09_foto_joice", "favor_historia_foto_joice"), ("09_foto_joice", "favor_jardim_joice"),
                               ("14_animais", "favor_historia_animais")):
            texto = (ROOT / "game/story/favores" / (arquivo + ".rpy")).read_text(encoding="utf-8")
            envelope = re.search(r"^label %s\(etapa=\"\w+\"\):\n(.*?)(?=^label )" % label, texto, re.M | re.S)
            self.assertIsNotNone(envelope, label)
            self.assertIn("favor_cena_guardar()", envelope.group(1))
            self.assertIn("call %s_cena(etapa)" % label, envelope.group(1))
            self.assertIn("favor_cena_restaurar(fh_cena_antes)", envelope.group(1))
            self.assertIn("label %s_cena(" % label, texto)
            # `scene` apagaria os sprites do chamador; o fundo da história entra por `show ... as bg`.
            self.assertNotRegex(texto, r"(?m)^\s+scene ")

    def test_epilogo_chama_a_montagem_de_astra_uma_vez(self):
        epilogo = (ROOT / "game/story/epilogue/scene_epilogo_conquistas_final.rpy").read_text(encoding="utf-8")
        self.assertEqual(1, epilogo.count("call favores_epilogo_oferecer"))
        interacao = (ROOT / "game/scripts/mechanics/favores_interacao.rpy").read_text(encoding="utf-8")
        self.assertIn("favores_epilogo_visto", interacao)


if __name__ == "__main__":
    unittest.main()
