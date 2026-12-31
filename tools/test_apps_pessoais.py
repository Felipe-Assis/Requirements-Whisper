"""Wiki, Copa, Contas e Portal percorridos semana por semana e escolha por escolha, sem SDK.
Execução: py -3 -m unittest tools.test_apps_pessoais"""
import itertools
import re
import unittest
from pathlib import Path
from types import SimpleNamespace
from tools.test_world_routine import load_init

NOMES = {"NOME_CO_LEGADO": "Jorge", "NOME_CO_QUALIDADE": "Ingrid", "NOME_CO_DEV": "Kauã", "NOME_CO_MENTORA": "Valéria",
         "NOME_CO_SUPERVISORA": "Rosângela", "NOME_FAVOR_HELENA": "Helena"}


class Base(unittest.TestCase):
    ARQUIVOS = ()

    def setUp(self):
        self.store = SimpleNamespace(
            favores_dados={}, favores_aceitos={}, favores_itens={}, im_semana_atual=0, agenda_semana_atual=1, im_bloco_atual="principal",
            game_hour=15, game_minute=0, rw_apps_eventos={}, im_feitas={}, mentoria_passos={}, wiki_feito=[], co_reg_inspecao=False,
            co_farol_iniciado=False, co_homenagem_jorge="", co_conq_memoria=False, co_ensaio_decidido_por="", rede_convite=None, momentos_vistos=[], portal_senha=None)
        s = self.store
        self.ns = {"store": s, "_": lambda t: t, "__": lambda t: t, "current_route": lambda: "saude",
                   "app_semana": lambda: max(s.agenda_semana_atual, s.im_semana_atual),
                   "config": SimpleNamespace(overlay_screens=[]),
                   "renpy": SimpleNamespace(image=lambda *a: None, get_screen=lambda *a: SimpleNamespace(scope=self.tela)), **NOMES}
        self.tela = {}
        load_init("game/logic/favores.rpy", self.ns)
        self.ns["FAVORES"] = {"copa_aterro": {}, "conta_sopa": {}}
        self.ns["SOPA_CONTAS"] = ("Mercado", "Feira", "Pão", "Gás")
        self.ns["favor_historia_valor"] = lambda f, chave, padrao=None: self.ns["favor_estado"](f)["escolhas"].get(chave, padrao)
        for arquivo in self.ARQUIVOS:
            load_init(arquivo, self.ns)

    def semana(self, n, livre=False):
        self.store.agenda_semana_atual, self.store.im_semana_atual = n, n if livre else 0


class WikiTests(Base):
    ARQUIVOS = ("game/scripts/mechanics/app_wiki.rpy",)

    def texto(self, pag):
        def folhas(x):
            return [x] if isinstance(x, str) else [f for y in x or () for f in folhas(y)]
        w = self.ns
        return " ".join(folhas(w["wiki_texto"](pag)) + folhas(w["wiki_historico"](pag)) + folhas(w["wiki_ficha"](pag)) + [w["wiki_conversa"](pag)[1]])

    def encontros(self, passados):
        """O encontro k com Jorge na semana passados[k-1]."""
        self.store.im_feitas = {"corporativo": {}}
        for sem in passados:
            self.store.im_feitas["corporativo"].setdefault(sem, {"acoes": []})["acoes"].append(["arquivo", "mentoria", "co_legado"])
        self.store.mentoria_passos = {"corporativo": len(passados)}

    def percorre(self):
        """Toda partida possível: a escolha da co_04, a semana do 4º encontro e cada semana, antes e depois da co_16."""
        for registrou, quarto, data in itertools.product((True, False), (None, 4, 5, 6, 7, 8), (True, False)):
            for semana in range(1, 9):
                for provada in ((False, True) if semana == 6 else (semana > 6,)):
                    self.store.rw_apps_eventos = {"wiki_central": 2 if registrou else 3} if semana >= (2 if registrou else 3) else {}
                    self.store.co_reg_inspecao = semana >= 3
                    self.store.co_farol_iniciado = provada
                    self.store.wiki_feito = ["data"] if data else []
                    if quarto and quarto <= semana and (quarto != 6 or provada):
                        self.encontros([2, 3, 4, quarto])
                    else:
                        self.encontros([])
                    self.semana(semana)
                    yield registrou, semana, provada

    def test_a_regra_das_72_horas_nunca_diz_as_duas_da_manha(self):
        com_campos = 0
        for registrou, semana, provada in self.percorre():
            if "trg" in self.ns["wiki_paginas"]():
                texto = self.texto("trg")
                self.assertNotIn("duas da manhã", texto)
                if self.ns["wiki_encontro"](4):
                    com_campos += 1
                    self.assertIn("de hora em hora", texto)
                    self.assertIn("momento em que as 72 horas se completaram", texto)
        self.assertTrue(com_campos)

    def test_antes_da_prova_e_proposta_e_depois_e_fato(self):
        for registrou, semana, provada in self.percorre():
            for pag in self.ns["wiki_paginas"]():
                texto = self.texto(pag)
                with self.subTest(pag=pag, semana=semana, provada=provada):
                    if pag == "trg" and "“sistema”" in texto:
                        self.assertEqual(not provada, "falta programar" in texto.lower())
                        self.assertEqual(provada, "rogramado e testado" in texto)
                    if pag == "norte":
                        self.assertEqual(not provada, "Suspeita do Jorge" in texto)
                        self.assertEqual(provada, "11h00" in texto and "10h00" in texto and "Provado por um teste" in texto)

    def test_o_historico_segue_a_escolha(self):
        for registrou, semana, provada in self.percorre():
            paginas = self.ns["wiki_paginas"]()
            with self.subTest(registrou=registrou, semana=semana):
                self.assertEqual("trg" in paginas, semana >= (2 if registrou else 3))
                if "trg" in paginas:
                    h = self.ns["wiki_historico"]("trg")
                    self.assertEqual(registrou, any(quem == "Valéria" for _q, quem, _f in h))
                    self.assertEqual(h[-1][1], "Valéria" if registrou else "Ingrid")
                    semanas = [int(q.split()[-1]) for q, _n, _f in h]
                    self.assertEqual(semanas, sorted(semanas, reverse=True))
                    self.assertLessEqual(max(semanas), semana)
                    self.assertEqual(self.ns["wiki_ficha"]("trg")[1:3], (h[0][1], h[0][0]))

    def test_a_pagina_da_tia_neide_nao_conta_o_que_ainda_vem(self):
        """A Ingrid grava o causo na quarta da semana 5, depois do ensaio de segunda; as visualizações são fala do Jorge."""
        self.store.co_homenagem_jorge, self.store.co_conq_memoria = "wiki", True
        for semana, ensaio in itertools.product(range(3, 9), ("", "equipe", "voce")):
            if semana < 5 and ensaio or semana > 5 and not ensaio:
                continue
            self.semana(semana)
            self.store.co_ensaio_decidido_por = ensaio
            with self.subTest(semana=semana, ensaio=ensaio):
                self.assertEqual("neide" in self.ns["wiki_paginas"](), bool(ensaio))
                self.assertNotIn("visualizações", self.texto("neide"))

    def test_a_data_falta_so_na_copia_da_wiki(self):
        self.semana(3)
        self.store.rw_apps_eventos = {"wiki_central": 2}
        self.store.co_reg_inspecao = True
        fala = self.ns["wiki_conversa"]("trg")
        self.assertEqual((fala[0], fala[2]), ("co_qualidade", "data"))
        self.assertIn("está no documento", fala[1])
        self.assertIn("copiar para esta página", fala[1])


class CopaTests(Base):
    ARQUIVOS = ("game/data/campeonato.rpy", "game/logic/campeonato.rpy", "game/story/favores/gestos_copa_mostra.rpy", "game/scripts/mechanics/campeonato.rpy")

    def c(self, nome, *a):
        return self.ns["copa_" + nome](*a)

    def pronta(self):
        self.store.favores_dados = {}
        self.semana(6, True)
        site = self.c("estado")
        site["publica"] = 1
        self.c("gravar", site)
        self.c("preparar_revisao")

    def segunda(self):
        return [j["inicio"] for j in self.c("jogos", 2) if j["rodada"] == 2]

    def test_a_mesma_tabela_na_regua_na_ligacao_e_na_publicacao(self):
        for a, b in itertools.product((840, 870, 960, 990), repeat=2):
            self.pronta()
            self.c("regua_poe", 2, 0, a)
            self.c("regua_poe", 2, 1, b)
            cabe = {a, b} == {960, 990}
            with self.subTest(a=a, b=b):
                self.assertEqual(self.segunda(), self.c("regua", 2))
                self.c("confirmar_recebimento", "D", "Renato")
                self.c("alterar", "formato", "comparacao_curta")
                self.assertEqual(bool(self.c("impedimentos", 2)), not cabe)
                self.assertEqual(self.c("publicar", 2, "jogador"), cabe)
                if cabe:
                    self.assertEqual(self.segunda(), [a, b])
                    self.assertEqual([j["inicio"] for j in self.c("estado")["historico"][-1]["jogos"] if j["rodada"] == 2], [a, b])
                else:
                    motivos = " ".join(self.c("impedimentos", 2))
                    self.assertTrue("mesma hora" in motivos or "fora da reserva" in motivos, motivos)

    def test_mudou_o_horario_a_confirmacao_cai(self):
        self.pronta()
        self.assertEqual([t for t, r in self.c("estado")["recebimentos"].items() if r == "pendente"], ["D"])
        self.c("confirmar_recebimento", "D", "Renato")
        self.c("alterar", "formato", "comparacao_curta")
        self.assertEqual(self.c("impedimentos", 2), [])
        self.c("regua_poe", 2, 0, 990)
        self.c("regua_poe", 2, 1, 960)
        self.assertEqual(set(self.c("estado")["recebimentos"].values()), {"pendente"})
        self.assertFalse(self.c("publicar", 2, "jogador"))
        self.assertEqual(len([m for m in self.c("impedimentos", 2) if "Falta confirmação" in m]), 4)
        self.c("confirmar_recebimento", "D", "Renato")
        self.assertTrue(self.c("publicar", 2, "jogador"))

    def test_o_celular_do_renato_mostra_a_ordem_que_vai_ao_ar(self):
        for a, b, horas, comeco in ((960, 990, "16h / 16h30", "Mudou de duas para quatro."), (990, 960, "16h30 / 16h", "Mudou de duas para quatro e meia.")):
            self.pronta()
            self.c("regua_poe", 2, 0, a)
            self.c("regua_poe", 2, 1, b)
            for formato in ("comparacao_curta", "contexto_resumo"):
                with self.subTest(a=a, formato=formato):
                    self.assertIn("v1: 14h / 14h30 → v2: " + horas, " ".join(self.c("aviso_linhas", formato)))
            self.assertEqual(self.c("aviso_comeco", "comparacao_curta"), comeco)

    def test_sem_abrir_o_aplicativo_vale_a_proposta_do_tomas(self):
        self.pronta()
        self.c("confirmar_recebimento", "D", "Renato")
        self.c("alterar", "formato", "contexto_resumo")
        self.assertTrue(self.c("publicar", 2, "jogador"))
        self.assertEqual(self.segunda(), [960, 990])

    def test_rascunho_errado_e_abandonado_nao_vira_tabela(self):
        self.pronta()
        self.c("regua_poe", 2, 0, 840)
        for semana in (7, 8):
            self.semana(semana)
            self.assertEqual(self.segunda(), [960, 990])

    def test_cada_semana_mostra_a_tabela_que_vale(self):
        for semana, versao in ((3, 0), (4, 0), (5, 0), (6, 1), (7, 2), (8, 2)):
            self.semana(semana)
            self.assertEqual(self.c("app_versao", semana), versao)


class ContasTests(Base):
    ARQUIVOS = ("game/scripts/mechanics/app_contas.rpy",)
    VALORES = ("", "260", "0,1", "99999,99", "60 reais", "1,5")

    def c(self, nome, *a):
        return self.ns["contas_" + nome](*a)

    def folha(self, v, ate=6, trava=True, cima=False):
        return {"v": tuple(v), "ate": ate, "trava": trava, "cima": cima}

    def fala(self):
        return self.tela["diz"][1]

    def favor(self, *etapas):
        for etapa in etapas:
            self.store.im_semana_atual = {"preparar": 4, "retorno": 5, "continuidade": 6}[etapa]
            self.ns["favor_retornar"]("conta_sopa", etapa)

    def test_centavos_exatos(self):
        grande = self.folha(("99999,99", "0,01", "0,1", "0,20", "99999,99"))
        self.assertEqual(self.c("brl", self.c("total", grande)), "200000,29")
        antiga = self.folha(("999999999999999999", "80", "60", "80", ""))
        self.assertEqual(self.c("brl", self.c("total", antiga)), "1000000000000000219")
        self.assertEqual(self.c("cada", self.folha(("260", "80", "60 reais", "80", ""))), "52,50")

    def test_entrada_vai_ate_99999_99(self):
        self.favor("preparar")
        for texto, entra in (("99999,99", True), ("100000", False), ("999999999", False), ("1,234", False), ("0,5", True)):
            antes = self.c("folha", "copia")["v"][0]
            self.c("lanca", "B2", texto)
            with self.subTest(texto=texto):
                self.assertEqual(self.c("folha", "copia")["v"][0], texto if entra else antes)
                self.assertEqual("99999,99, com até dois" in self.fala(), not entra)

    def test_a_contagem_nunca_passa_do_esperado(self):
        for v in itertools.product(("", "80", "60 reais"), repeat=5):
            for ate in (4, 5, 6):
                f = self.folha(v, ate)
                de = int(re.match(r"de (\d+)", self.c("nota", f, "B8")).group(1))
                n = int(self.c("valor", f, "B8"))
                self.assertLessEqual(n, de, (v, ate))
                self.assertEqual(n == de, "Falta" not in self.c("nota", f, "B8"), (v, ate))

    def test_falas_saem_das_celulas(self):
        self.favor("preparar")
        self.tela["diz"] = None
        for v in itertools.product(("", "260", "80"), ("80",), ("60", "60 reais"), ("", "80"), ("", "10")):
            for ate, cima in itertools.product((4, 5, 6), (False, True)):
                self.ns["favor_escolher"]("conta_sopa", "copia", self.folha(v, 4, False, cima))
                self.c("ate", ate)
                f = self.c("folha", "copia")
                igual = v[:4] == ("260", "80", "60", "80") and self.c("brl", self.c("total", f)) == "480" and not cima and not v[4]
                with self.subTest(v=v, ate=ate, cima=cima):
                    if "Igual ao papel" in self.fala():
                        self.assertTrue(igual)
                    if "dar 50" in self.fala():
                        self.assertEqual(self.c("cada", f), "50")
                    m = re.search(r"O total é ([\d,]+)\.", self.fala())
                    if m:
                        self.assertEqual(m.group(1), self.c("brl", self.c("total", f)))
                    self.assertEqual(self.c("bate", f).startswith("✓"), igual)
                    explica = self.c("explica", f, "B7")
                    if "as quatro contas" in explica:
                        self.assertEqual(self.c("quantas", f), 4)
                    self.assertEqual("Gás está na linha 5" in explica, bool(v[3]) and ate == 4)

    def test_conta_a_mais_fora_da_soma_nao_bate_com_o_papel(self):
        for extra, ate in (("60 reais", 6), ("10", 5), ("0", 6)):
            f = self.folha(("260", "80", "60", "80", extra), ate, False)
            with self.subTest(extra=extra, ate=ate):
                self.assertFalse(self.c("igual", f))
                self.assertEqual(self.c("bate", f), "O total é o mesmo, mas tem uma conta a mais na folha.")

    def test_lancar_diz_o_total_de_verdade(self):
        self.favor("preparar")
        for ate, cel, texto in itertools.product((4, 5, 6), ("B2", "B4", "B5", "B6"), self.VALORES):
            self.ns["favor_escolher"]("conta_sopa", "copia", self.folha(("260", "80", "60", "80", ""), ate, False))
            self.c("lanca", cel, texto)
            f = self.c("folha", "copia")
            with self.subTest(ate=ate, cel=cel, texto=texto):
                self.assertRegex(self.fala(), r"(é|continua) " + re.escape(self.c("brl", self.c("total", f))) + r"\.$")

    def test_a_folha_que_vale_em_cada_semana(self):
        self.favor("preparar")
        self.semana(4)
        self.assertEqual(self.c("cada", self.c("folha", "vale")), "60")
        self.semana(5)
        self.assertEqual(self.c("cada", self.c("folha", "vale")), "52,50")
        self.favor("retorno")
        for semana in range(5, 9):
            self.semana(semana)
            vale = self.c("folha", "vale")
            self.assertEqual((self.c("cada", vale), self.c("nota", vale, "B8")), ("60", "de 4 contas"))


class PortalTests(Base):
    ARQUIVOS = ("game/scripts/mechanics/app_portal.rpy",)

    def test_sessoes_encerradas_so_no_dia_seguinte(self):
        for convite in (None, "depois", "aceito", "contado"):
            for semana in range(4, 9):
                self.semana(semana)
                self.store.rede_convite = convite if semana >= 7 else None
                with self.subTest(convite=convite, semana=semana):
                    self.assertEqual("roubo" in [a[0] for a in self.ns["portal_avisos"]()], bool(convite) and semana == 8)


class NomesTests(unittest.TestCase):
    def test_nenhum_aplicativo_toma_o_nome_do_outro(self):
        """O Ren'Py junta tudo num espaço só: nome repetido troca a função do outro arquivo sem avisar."""
        donos = {}
        pasta = Path("game/scripts/mechanics")
        arquivos = [*pasta.glob("app*.rpy"), *(pasta / n for n in (
            "campeonato.rpy", "music_player.rpy", "pagina_joice.rpy", "portal_vagas.rpy", "notebook_moldura.rpy", "celular_home.rpy"))]
        for arquivo in arquivos:
            texto = arquivo.read_text(encoding="utf-8-sig")
            for nome in set(re.findall(r"^(?:    def|screen|style|transform|label) +(\w+)", texto, re.M)):
                donos.setdefault(nome, []).append(arquivo.name)
        self.assertEqual({n: a for n, a in donos.items() if len(a) > 1}, {})


if __name__ == "__main__":
    unittest.main()
