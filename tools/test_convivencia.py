"""Reencontros opcionais: fatos vividos, agenda e memória da partida."""
from copy import deepcopy
from pathlib import Path
import re
from types import SimpleNamespace
import unittest

from tools.test_world_routine import load_init

ROOT = Path(__file__).resolve().parents[1]


class ConvivenciaTests(unittest.TestCase):
    def setUp(self):
        self.store = SimpleNamespace(im_semana_atual=6, im_bloco_atual="principal",
                                     convivencia_memoria={}, convivencia_assuntos={}, convivencia_visitas={}, favores_itens={}, chat_conhecidos_semana={},
                                     chat_conhecidos=set(), contacts=set(), npc_encontros={}, registros=set())
        self.favores = {}
        self.ocupados = set()
        self.ns = {"store": self.store, "_": lambda s: s, "__": lambda s: s,
                   "favor_estado": lambda fid: {"escolhas": {}, **deepcopy(self.favores.get(fid, {"etapas": [], "semanas": {}}))},
                   "favor_convivencia_ocupados": lambda semana: self.ocupados,
                   "chat_pessoa_conhecida": lambda cid: cid in self.store.chat_conhecidos or cid in self.store.contacts,
                   "current_route": lambda: "saude",
                   "FAVORES_PESSOAS": {"favor_nina": {"etapas": ("preparar", "continuidade")}},
                   "FAVORES_BLOCOS": ("principal", "legado")}
        load_init("game/data/convivencia.rpy", self.ns)
        load_init("game/logic/convivencia.rpy", self.ns)

    def conhecer(self, cid, semana=4):
        self.store.chat_conhecidos.add(cid)
        self.store.chat_conhecidos_semana[cid] = semana

    def preparar_nina(self):
        self.conhecer("favor_nina")
        self.favores["concurso_joice"] = {"etapas": ["preparar"], "semanas": {"preparar": 4}}

    def test_elenco_secundario_tem_outro_endereco_publico(self):
        encontros = self.ns["CONVIVENCIA_ENCONTROS"].values()
        ids = {e["cid"] for e in encontros}
        self.assertTrue({"favor_nina", "favor_aline", "favor_guto", "favor_ademar", "favor_malu",
                         "favor_helena", "favor_nara", "favor_sergio", "favor_bento", "favor_nair",
                         "favor_lia", "favor_celina", "favor_dora", "favor_iara",
                         "copa_tomas", "copa_danilo", "copa_renato"}.issubset(ids))
        reservados = {"favor_galeria_mesa", "favor_galeria_bancada", "favor_cine_cabine",
                      "favor_academia_estudio", "favor_pontes_fazer"}
        self.assertFalse(reservados.intersection(e["poi"] for e in encontros))

    def test_desconhecido_nao_aparece_por_semana(self):
        self.assertEqual([], self.ns["convivencia_elegiveis"]("favor_cafe_esquina"))

    def test_conhecer_nao_inventa_observacao_da_peca(self):
        self.conhecer("favor_nina")
        self.assertNotIn("nina_cafe", self.ns["convivencia_agenda"]())

    def test_nina_reaparece_depois_da_observacao_real(self):
        self.preparar_nina()
        ids = [e["id"] for e in self.ns["convivencia_elegiveis"]("favor_cafe_esquina")]
        self.assertIn("nina_cafe", ids)
        self.assertEqual([], self.ns["convivencia_elegiveis"]("favor_orla"))

    def test_apresentacao_tardia_desloca_janela_sem_antecipar(self):
        self.preparar_nina()
        self.store.chat_conhecidos_semana["favor_nina"] = 6
        self.favores["concurso_joice"]["semanas"]["preparar"] = 6
        self.assertNotIn("nina_cafe", self.ns["convivencia_agenda"]())
        self.store.im_semana_atual = 7
        self.assertIn("nina_cafe", self.ns["convivencia_agenda"]())

    def test_missao_tem_prioridade_e_nao_duplica_local(self):
        self.preparar_nina()
        self.ocupados.add("favor_nina")
        self.assertNotIn("nina_cafe", self.ns["convivencia_agenda"]())

    def test_agenda_tem_um_endereco_por_pessoa(self):
        self.preparar_nina()
        self.store.im_semana_atual = 7
        self.store.chat_conhecidos_semana["favor_nina"] = 6
        self.favores["concurso_joice"]["semanas"]["preparar"] = 6
        cids = [e["cid"] for e in self.ns["convivencia_agenda"]().values()]
        self.assertEqual(len(cids), len(set(cids)))

    def test_noite_de_aula_nao_desloca_pessoa_para_passeio(self):
        self.preparar_nina()
        self.store.im_bloco_atual = "terca"
        self.assertEqual({}, self.ns["convivencia_agenda"]())

    def test_registrar_so_funciona_com_encontro_elegivel(self):
        self.assertFalse(self.ns["convivencia_registrar"]("nina_cafe"))
        self.assertEqual({}, self.store.convivencia_memoria)
        self.preparar_nina()
        anterior = self.store.convivencia_memoria
        self.assertTrue(self.ns["convivencia_registrar"]("nina_cafe"))
        self.assertEqual({}, anterior)
        self.assertEqual(6, self.store.convivencia_memoria["nina_cafe"])
        self.assertFalse(self.ns["convivencia_registrar"]("nina_cafe"))

    def test_concluir_nao_transfere_pessoa_imediatamente_para_outro_mapa(self):
        self.preparar_nina()
        self.store.im_semana_atual = 7
        self.store.chat_conhecidos_semana["favor_nina"] = 6
        self.favores["concurso_joice"]["semanas"]["preparar"] = 6
        self.assertTrue(self.ns["convivencia_registrar"]("nina_cafe"))
        self.assertEqual([], self.ns["convivencia_elegiveis"]("favor_cafe_esquina"))
        self.assertEqual("favor_cafe_esquina", self.ns["convivencia_agenda"]()["nina_cafe"]["poi"])
        self.assertNotIn("nina_cine", self.ns["convivencia_agenda"]())
        self.store.im_semana_atual = 8
        self.assertIn("nina_cine", self.ns["convivencia_agenda"]())

    def test_terminar_conversa_nao_faz_a_pessoa_sumir_do_passeio(self):
        self.preparar_nina()
        self.assertTrue(self.ns["convivencia_registrar"]("nina_cafe"))
        self.assertIn("nina_cafe", self.ns["convivencia_agenda"]())
        self.assertEqual([], self.ns["convivencia_elegiveis"]("favor_cafe_esquina"))
        self.assertFalse(self.ns["convivencia_registrar"]("nina_cafe"))

    def test_save_antigo_usa_etapa_vivida_sem_inventar_contato(self):
        self.favores["concurso_joice"] = {"etapas": ["preparar"], "semanas": {"preparar": 4}}
        self.assertIn("nina_cafe", self.ns["convivencia_agenda"]())
        self.assertEqual(set(), self.store.contacts)
        self.assertEqual(set(), self.store.chat_conhecidos)

    def test_consultas_nao_alteram_favores_ou_memoria(self):
        self.preparar_nina()
        antes = deepcopy((self.favores, self.store.__dict__))
        self.ns["convivencia_agenda"]()
        self.ns["convivencia_elegiveis"]("favor_cafe_esquina")
        self.assertEqual(antes, (self.favores, self.store.__dict__))

    def test_todos_os_24_contatos_novos_tem_troca_em_cena(self):
        texto = "\n".join(p.read_text(encoding="utf-8-sig") for p in (ROOT / "game/story").rglob("*.rpy"))
        trocas = set(re.findall(r'call convivencia_trocar_contato\("([^"]+)"\)', texto))
        esperados = {"npc_roommate", "saude_npc_recepcao", "saude_npc_ivo", "saude_npc_celia",
                     "st_npc_joana", "st_npc_rayane", "st_npc_italo",
                     "favor_helena", "favor_nara", "favor_sergio", "favor_malu", "favor_aline",
                     "favor_bento", "favor_nina", "favor_nair", "favor_lia", "favor_guto",
                     "favor_celina", "favor_ademar", "favor_dora", "favor_iara",
                     "copa_tomas", "copa_danilo", "copa_renato"}
        self.assertEqual(set(), esperados - trocas)

    def test_save_com_retorno_antigo_ainda_pode_reencontrar_e_trocar_contato(self):
        self.store.npc_encontros["saude_npc_ivo"] = {"primeira_semana": 2, "retorno_semana": 4, "retorno_a_partir": 4}
        self.assertIn("ivo_praca", self.ns["convivencia_agenda"]())
        self.assertNotIn("st_npc_italo", {e["cid"] for e in self.ns["convivencia_agenda"]().values()})

    def test_pessoa_da_outra_rota_nao_recebe_passeio_por_memoria_inconsistente(self):
        self.conhecer("st_npc_italo", 3)
        self.assertNotIn("italo_cafe", self.ns["convivencia_agenda"]())

    def test_apresentacao_de_joice_nao_inventa_que_conheceu_nina(self):
        self.store.im_semana_atual = 8
        self.favores["concurso_joice"] = {"etapas": ["evento"], "semanas": {"evento": 7}}
        self.assertFalse(any(e["cid"] == "favor_nina" for e in self.ns["convivencia_agenda"]().values()))

    def test_rafa_legado_tem_prova_no_jantar_sem_telefone_inventado(self):
        self.favores["jantar"] = {"etapas": ["preparar"], "semanas": {"preparar": 3}}
        self.assertIn("rafa_praca", self.ns["convivencia_agenda"]())
        self.assertEqual(set(), self.store.contacts)

    def test_rafa_legado_pode_usar_registro_posterior_a_cena_obrigatoria_de_casa(self):
        self.store.registros.add("saude_reg_entrevista")
        self.assertIn("rafa_praca", self.ns["convivencia_agenda"]())

    def test_retorno_clinico_agendado_tem_prioridade_sobre_passeio(self):
        self.store.npc_encontros["saude_npc_ivo"] = {"primeira_semana": 2}
        self.ns["route_data"] = lambda: {"retornos_pessoas": {6: {"ambulatorio": ["saude_npc_ivo"]}}}
        self.ns["npc_retorno_disponivel"] = lambda cid, semana: True
        self.assertNotIn("ivo_praca", self.ns["convivencia_agenda"]())

    def test_mentoria_tem_prioridade_sobre_passeio(self):
        self.conhecer("saude_npc_celia", 3)
        self.ns["mentoria_disponivel"] = lambda semana: (5, {})
        self.assertNotIn("celia_galeria", self.ns["convivencia_agenda"]())

    def test_troca_de_telefone_acontece_antes_da_saida_da_pessoa(self):
        texto = (ROOT / "game/story/intermissoes/saude/mentoria_encontros.rpy").read_text(encoding="utf-8-sig")
        self.assertLess(texto.index('call convivencia_trocar_contato("saude_npc_ivo")'), texto.index("Seu Ivo sai com o retorno"))
        self.assertLess(texto.index('call convivencia_trocar_contato("saude_npc_celia")'), texto.index("Quando ela entra para a consulta"))

    def mostrar_foyer(self):
        if 'im_mostrar_local' not in self.ns:
            existentes = dict(self.ns)
            load_init('game/logic/intermissao.rpy', self.ns)
            self.ns.update(existentes)
            self.ns['route_data'] = lambda rota=None: {}
        mostrados = []
        self.ns.update({
            'localidades_conteudo_limpar': lambda: None,
            'im_poi_bg': lambda *args: 'favor_cine_foyer',
            'renpy': SimpleNamespace(scene=lambda: None, show=lambda *args: None),
            'cenario_servico_mostrar': lambda: None,
            'localidades_conteudo_mostrar': lambda *args: mostrados.append(('conteudo', args)),
            'celina_mostrar': lambda *args: mostrados.append(('celina', args)),
        })
        self.ns['im_mostrar_local']({'poi': 'favor_cine_foyer'})
        return mostrados

    def test_celina_na_praca_nao_e_desenhada_no_foyer_antes_ou_depois_da_conversa(self):
        self.conhecer('favor_celina', 3)
        self.store.im_semana_atual = 7
        self.assertEqual('favor_praca', self.ns['convivencia_agenda']()['celina_praca']['poi'])
        self.assertEqual([('conteudo', ('foyer', 'preparar'))], self.mostrar_foyer())
        self.assertTrue(self.ns['convivencia_registrar']('celina_praca'))
        self.assertEqual('favor_praca', self.ns['convivencia_agenda']()['celina_praca']['poi'])
        self.assertEqual([('conteudo', ('foyer', 'preparar'))], self.mostrar_foyer())

    # ---- lembranças do piloto: Sérgio, Nair e Danilo ----

    def catalogo(self, formato="catalogo", atualizado=True, retorno=True, semana=7):
        etapas = {"preparar": 5, **({"retorno": semana} if retorno else {})}
        escolhas = {"formato": formato, "aprovado": True}
        if atualizado:
            escolhas["atualizado_por_sergio"] = True
        self.favores["catalogo"] = {"etapas": list(etapas), "semanas": etapas, "escolhas": escolhas}
        self.conhecer("favor_sergio", 5)
        self.store.im_semana_atual = semana

    def feira(self, devolvida=None, estado_item="emprestado", retorno=True):
        escolhas = {"escolha": "luminaria"}
        if devolvida is not None:
            escolhas["luminaria_devolvida"] = devolvida
        etapas = {"preparar": 5, **({"retorno": 8} if retorno else {})}
        self.favores["feira"] = {"etapas": list(etapas), "semanas": etapas, "escolhas": escolhas}
        self.store.favores_itens = {"feira_luminaria": {"favor": "feira", "estado": estado_item}}
        self.conhecer("favor_nair", 5)
        self.store.im_semana_atual = 8

    def copa(self, politica="ordem_completos", publica=2, retorno=True, semana=7, convite=None):
        etapas = {"combinar": 4, "conferir": 5, "remarcar": 6, **({"retorno": semana} if retorno else {})}
        escolhas = {"site": {"politica": politica, "publica": publica, "credito": "Alex"}}
        if convite:
            escolhas["convite"] = convite
        self.favores["copa_aterro"] = {"etapas": list(etapas), "semanas": etapas, "escolhas": escolhas}
        self.conhecer("copa_danilo", 4)
        self.store.im_semana_atual = semana

    def test_sergio_lembra_o_formato_escolhido_depois_da_atualizacao_dele(self):
        self.catalogo("catalogo")
        self.assertEqual("catalogo", self.ns["convivencia_lembranca"]("sergio_feira"))
        self.catalogo("vitrine")
        self.assertEqual("vitrine", self.ns["convivencia_lembranca"]("sergio_feira"))

    def test_sergio_so_com_rascunho_mantem_a_conversa_da_peca(self):
        self.catalogo(atualizado=False, retorno=False)
        self.assertIsNone(self.ns["convivencia_lembranca"]("sergio_feira"))
        self.catalogo(atualizado=False)
        self.assertIsNone(self.ns["convivencia_lembranca"]("sergio_feira"))

    def test_sergio_sem_o_favor_no_save_usa_fala_neutra(self):
        self.conhecer("favor_sergio", 5)
        self.store.im_semana_atual = 7
        self.assertIsNone(self.ns["convivencia_lembranca"]("sergio_feira"))

    def test_nair_agradece_so_depois_da_devolucao_real(self):
        self.feira(devolvida=True, estado_item="devolvido")
        self.assertEqual("devolvida", self.ns["convivencia_lembranca"]("nair_galeria"))

    def test_nair_cobra_a_entrega_so_depois_de_pedir_para_entregar_depois(self):
        self.feira(devolvida=False)
        self.assertEqual("pendente", self.ns["convivencia_lembranca"]("nair_galeria"))

    def test_nair_antes_da_retirada_ou_sem_emprestimo_segue_na_moldura(self):
        self.feira(devolvida=None, retorno=False)
        self.assertIsNone(self.ns["convivencia_lembranca"]("nair_galeria"))
        self.feira(devolvida=None)
        self.assertIsNone(self.ns["convivencia_lembranca"]("nair_galeria"))
        self.favores["feira"]["escolhas"] = {"escolha": "desenho"}
        self.store.favores_itens = {}
        self.assertIsNone(self.ns["convivencia_lembranca"]("nair_galeria"))

    def test_nair_nao_agradece_devolucao_que_a_posse_nao_confirma(self):
        self.feira(devolvida=True, estado_item="emprestado")
        self.assertIsNone(self.ns["convivencia_lembranca"]("nair_galeria"))

    def test_danilo_lembra_como_a_espera_foi_resolvida(self):
        self.copa("ordem_completos")
        self.assertEqual("ordem_completos", self.ns["convivencia_lembranca"]("danilo_cafe"))
        self.copa("janela_sorteio", semana=8)
        self.assertEqual("janela_sorteio", self.ns["convivencia_lembranca"]("danilo_cafe"))

    def test_danilo_sem_versao_2_ou_sem_retorno_ou_com_convite_recusado_fica_na_conversa_dos_bolos(self):
        for kwargs in ({"publica": 1}, {"retorno": False}, {"politica": None}, {"politica": "texto livre"}):
            with self.subTest(kwargs=kwargs):
                self.copa(**kwargs)
                self.assertIsNone(self.ns["convivencia_lembranca"]("danilo_cafe"))
        self.favores["copa_aterro"] = {"etapas": [], "semanas": {}, "escolhas": {"convite": "recusado"}}
        self.assertIsNone(self.ns["convivencia_lembranca"]("danilo_cafe"))

    def test_lembranca_nao_vaza_credito_nem_texto_livre(self):
        self.copa("ordem_completos")
        self.favores["copa_aterro"]["escolhas"]["site"]["credito"] = "revisão em conjunto"
        self.assertIn(self.ns["convivencia_lembranca"]("danilo_cafe"), ("ordem_completos", "janela_sorteio"))
        self.catalogo(formato="<b>texto digitado</b>")
        self.assertIsNone(self.ns["convivencia_lembranca"]("sergio_feira"))

    def test_outros_encontros_nao_tem_lembranca(self):
        self.catalogo()
        for eid in self.ns["CONVIVENCIA_ENCONTROS"]:
            if eid not in ("sergio_feira", "nair_galeria", "danilo_cafe"):
                self.assertIsNone(self.ns["convivencia_lembranca"](eid), eid)
        self.assertIsNone(self.ns["convivencia_lembranca"]("inexistente"))

    def test_consultar_lembranca_nao_altera_a_partida(self):
        self.catalogo()
        antes = deepcopy((self.favores, self.store.__dict__))
        self.ns["convivencia_lembranca"]("sergio_feira")
        self.ns["convivencia_tem_novidade"]("sergio_feira")
        self.ns["convivencia_assunto_visto"]("favor_sergio", "catalogo:atualizacao")
        self.assertEqual(antes, (self.favores, self.store.__dict__))

    def test_registrar_grava_o_assunto_uma_vez_e_substitui_o_dicionario(self):
        self.catalogo("vitrine")
        anterior = self.store.convivencia_assuntos
        self.assertTrue(self.ns["convivencia_tem_novidade"]("sergio_feira"))
        self.assertEqual("vitrine", self.ns["convivencia_assunto_registrar"]("sergio_feira"))
        self.assertEqual({}, anterior)
        self.assertEqual({"assunto": "catalogo:atualizacao", "variante": "vitrine", "semana": 7},
                         self.store.convivencia_assuntos["sergio_feira"])
        self.assertTrue(self.ns["convivencia_assunto_visto"]("favor_sergio", "catalogo:atualizacao"))
        self.assertFalse(self.ns["convivencia_tem_novidade"]("sergio_feira"))
        self.assertIsNone(self.ns["convivencia_assunto_registrar"]("sergio_feira"))

    def test_fala_neutra_nao_grava_assunto(self):
        self.catalogo(atualizado=False, retorno=False)
        self.assertIsNone(self.ns["convivencia_assunto_registrar"]("sergio_feira"))
        self.assertEqual({}, self.store.convivencia_assuntos)
        self.assertFalse(self.ns["convivencia_tem_novidade"]("sergio_feira"))

    def test_save_antigo_sem_assuntos_nao_quebra(self):
        self.catalogo()
        del self.store.convivencia_assuntos
        self.assertTrue(self.ns["convivencia_tem_novidade"]("sergio_feira"))
        self.assertFalse(self.ns["convivencia_assunto_visto"]("favor_sergio", "catalogo:atualizacao"))
        self.assertEqual("catalogo", self.ns["convivencia_assunto_registrar"]("sergio_feira"))

    def test_lembranca_nao_gera_encontro_fora_da_agenda(self):
        self.catalogo()
        self.store.im_semana_atual = 6
        self.assertIsNone(self.ns["convivencia_assunto_registrar"]("sergio_feira"))
        self.store.im_semana_atual = 7
        self.ocupados.add("favor_sergio")
        self.assertIsNone(self.ns["convivencia_assunto_registrar"]("sergio_feira"))

    def test_cada_pessoa_do_piloto_fica_em_um_so_lugar_por_bloco(self):
        self.catalogo()
        self.feira(devolvida=True, estado_item="devolvido")
        self.copa()
        for semana in range(5, 9):
            self.store.im_semana_atual = semana
            agenda = self.ns["convivencia_agenda"]()
            for cid, poi in (("favor_sergio", "favor_praca"), ("favor_nair", "favor_galeria_corredor"),
                             ("copa_danilo", "favor_cafe_esquina")):
                lugares = [e["poi"] for e in agenda.values() if e["cid"] == cid]
                self.assertLessEqual(len(lugares), 1, (semana, cid))
                self.assertTrue(all(p == poi for p in lugares), (semana, cid))

    def test_lembranca_so_aparece_na_janela_do_encontro(self):
        self.catalogo(semana=7)
        self.store.im_semana_atual = 6
        self.assertNotIn("sergio_feira", self.ns["convivencia_agenda"]())
        self.store.im_semana_atual = 8
        self.assertIn("sergio_feira", self.ns["convivencia_agenda"]())
        self.feira(devolvida=True, estado_item="devolvido")
        self.store.im_semana_atual = 7
        self.assertNotIn("nair_galeria", self.ns["convivencia_agenda"]())

    def test_despedidas_do_piloto_usam_a_lembranca_e_conservam_a_fala_neutra(self):
        texto = (ROOT / "game/story/intermissoes/convivencia.rpy").read_text(encoding="utf-8-sig")
        for eid, falas in (("sergio_feira", ("Lembra da luminária verde? Já passei pro arquivo.", "A luminária verde já foi.", "Não comprei nada ainda.")),
                           ("nair_galeria", ("Obrigada por trazer a luminária de volta.", "Da luminária a gente ainda precisa combinar a entrega.", "Hoje ninguém precisa carregar nada para mim.")),
                           ("danilo_cafe", ("Lembra do time que ficou na fila?", "Mostrei o registro do sorteio pro quinto time.", "Brincadeiras à parte, gostei de sair"))):
            corpo = texto.split("label convivencia_" + eid + ":")[1].split("\nlabel ")[0]
            self.assertIn('convivencia_lembranca("%s")' % eid, corpo)
            for fala in falas:
                self.assertIn(fala, corpo)

    def test_encontro_registra_o_passeio_e_depois_o_assunto(self):
        texto = (ROOT / "game/story/intermissoes/convivencia.rpy").read_text(encoding="utf-8-sig")
        corpo = texto.split("label convivencia_encontro(")[1].split("\nlabel ")[0]
        self.assertLess(corpo.index("convivencia_registrar(cv_id)"), corpo.index("convivencia_assunto_registrar(cv_id)"))
        self.assertLess(corpo.index("convivencia_assunto_registrar(cv_id)"), corpo.index("convivencia_trocar_contato"))
        self.assertIn("convivencia_encerrado(cv_id)", corpo)

    # ---- visita neutra não consome a novidade que nasce depois ----

    def visitar_neutro_nas_semanas_5_e_6(self):
        """Danilo só com a conversa dos bolos; o fato ainda não existe."""
        self.copa(retorno=False, publica=1, semana=5)
        self.assertIsNone(self.ns["convivencia_lembranca"]("danilo_cafe"))
        self.assertTrue(self.ns["convivencia_registrar"]("danilo_cafe"))
        self.assertEqual("danilo_cafe", next(iter(self.store.convivencia_memoria)))

    def test_neutro_nas_semanas_5_e_6_reabre_com_publicacao_e_retorno_nas_7_e_8(self):
        self.visitar_neutro_nas_semanas_5_e_6()
        self.store.im_semana_atual = 6
        self.assertEqual([], self.ns["convivencia_elegiveis"]("favor_cafe_esquina"))
        self.copa(semana=7)
        self.assertTrue(self.ns["convivencia_reabre"]("danilo_cafe"))
        self.assertEqual(["danilo_cafe"], [e["id"] for e in self.ns["convivencia_elegiveis"]("favor_cafe_esquina")])
        self.assertTrue(self.ns["convivencia_tem_novidade"]("danilo_cafe"))
        self.assertTrue(self.ns["convivencia_registrar"]("danilo_cafe"))
        self.assertEqual("ordem_completos", self.ns["convivencia_assunto_registrar"]("danilo_cafe"))
        self.assertEqual(7, self.store.convivencia_memoria["danilo_cafe"])

    def test_lembranca_reaberta_nao_se_repete_nem_cobra_duas_vezes(self):
        self.visitar_neutro_nas_semanas_5_e_6()
        self.copa(semana=7)
        self.ns["convivencia_registrar"]("danilo_cafe")
        self.ns["convivencia_assunto_registrar"]("danilo_cafe")
        self.assertFalse(self.ns["convivencia_reabre"]("danilo_cafe"))
        self.assertFalse(self.ns["convivencia_registrar"]("danilo_cafe"))
        self.assertEqual([], self.ns["convivencia_elegiveis"]("favor_cafe_esquina"))
        self.store.im_semana_atual = 8
        self.assertEqual([], self.ns["convivencia_elegiveis"]("favor_cafe_esquina"))
        self.assertFalse(self.ns["convivencia_tem_novidade"]("danilo_cafe"))

    def test_neutro_sem_fato_novo_continua_encerrado(self):
        self.visitar_neutro_nas_semanas_5_e_6()
        self.store.im_semana_atual = 7
        self.assertFalse(self.ns["convivencia_reabre"]("danilo_cafe"))
        self.assertEqual([], self.ns["convivencia_elegiveis"]("favor_cafe_esquina"))
        self.store.im_semana_atual = 8
        self.copa(publica=1, semana=8)
        self.assertEqual([], self.ns["convivencia_elegiveis"]("favor_cafe_esquina"))

    def test_fato_novo_no_mesmo_bloco_da_visita_neutra_espera_o_proximo_bloco(self):
        self.copa(retorno=False, publica=1, semana=7)
        self.assertTrue(self.ns["convivencia_registrar"]("danilo_cafe"))
        self.copa(semana=7)
        self.assertFalse(self.ns["convivencia_reabre"]("danilo_cafe"))
        self.assertEqual([], self.ns["convivencia_elegiveis"]("favor_cafe_esquina"))
        self.store.im_bloco_atual = "legado"
        self.assertTrue(self.ns["convivencia_reabre"]("danilo_cafe"))
        self.assertEqual(["danilo_cafe"], [e["id"] for e in self.ns["convivencia_elegiveis"]("favor_cafe_esquina")])
        self.assertEqual({"semana": 7, "bloco": "principal"}, self.store.convivencia_visitas["danilo_cafe"])

    def test_save_antigo_sem_visitas_reabre_so_em_semana_posterior(self):
        self.copa(semana=7)
        self.store.convivencia_memoria = {"danilo_cafe": 5}
        del self.store.convivencia_visitas
        self.assertTrue(self.ns["convivencia_reabre"]("danilo_cafe"))
        self.store.convivencia_memoria = {"danilo_cafe": 7}
        self.assertFalse(self.ns["convivencia_reabre"]("danilo_cafe"))

    def test_so_os_encontros_do_piloto_reabrem(self):
        self.preparar_nina()
        self.assertTrue(self.ns["convivencia_registrar"]("nina_cafe"))
        self.store.im_semana_atual = 7
        self.assertFalse(self.ns["convivencia_reabre"]("nina_cafe"))
        self.assertEqual([], self.ns["convivencia_elegiveis"]("favor_cafe_esquina"))

    def test_lembranca_ja_dita_nao_reabre_em_outro_bloco(self):
        self.catalogo(semana=7)
        self.ns["convivencia_registrar"]("sergio_feira")
        self.ns["convivencia_assunto_registrar"]("sergio_feira")
        self.store.im_bloco_atual = "legado"
        self.assertFalse(self.ns["convivencia_reabre"]("sergio_feira"))

    def test_registrar_substitui_o_dicionario_de_visitas(self):
        self.preparar_nina()
        anterior = self.store.convivencia_visitas
        self.assertTrue(self.ns["convivencia_registrar"]("nina_cafe"))
        self.assertEqual({}, anterior)
        self.assertEqual({"semana": 6, "bloco": "principal"}, self.store.convivencia_visitas["nina_cafe"])

    def test_foyer_normal_e_missao_prioritaria_conservam_celina(self):
        self.assertIn(('celina', ('preparo', 'conferir')), self.mostrar_foyer())
        self.conhecer('favor_celina', 3)
        self.store.im_semana_atual = 7
        self.assertTrue(self.ns['convivencia_registrar']('celina_praca'))
        self.ocupados.add('favor_celina')
        self.assertNotIn('celina_praca', self.ns['convivencia_agenda']())
        self.assertIn(('celina', ('preparo', 'conferir')), self.mostrar_foyer())


if __name__ == "__main__":
    unittest.main()
