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
                                     convivencia_memoria={}, chat_conhecidos_semana={},
                                     chat_conhecidos=set(), contacts=set(), npc_encontros={}, registros=set())
        self.favores = {}
        self.ocupados = set()
        self.ns = {"store": self.store, "_": lambda s: s, "__": lambda s: s,
                   "favor_estado": lambda fid: deepcopy(self.favores.get(fid, {"etapas": [], "semanas": {}})),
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
