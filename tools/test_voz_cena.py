"""As falas com voz: identificador, texto da tela, direção e cena inteira."""

from collections import Counter
import json
from pathlib import Path
import re
import sys
import unittest

from tools import voz_cena

VOZES = Path(__file__).resolve().parents[1] / "docs/vozes"
sys.path.insert(0, str(VOZES))
from gera import dirige_fala, valida_falas  # noqa: E402

# Toda fala destes arquivos tem voz, menos a que cita quem joga, a que é só silêncio e a escrita no celular.
CENAS = {
    "entrevista-bia": "story/rota_startup/st_05_entrevista.rpy",
    "entrevista-doutoras": "story/act2_levantamento/scene_6_entrevista_stakeholders.rpy",
    "ligacao-incidente": "story/rota_corporativo/co_16b_incidente.rpy",
}
# Falas do roteiro de hoje que saem quando a evo/3b-j05 entrar.
VAO_SAIR = {
    "scene_6_entrevista_stakeholders_c643c2d0", "scene_6_entrevista_stakeholders_a9e94445",
    "scene_6_entrevista_stakeholders_8b6fb163", "scene_6_entrevista_stakeholders_38e9baa5",
}


class VozCenaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.falas = voz_cena.roteiro()
        cls.cena = json.loads(voz_cena.SAIDA.read_text("utf-8"))
        cls.lotes = voz_cena.lotes()
        cls.papo = voz_cena.papo()
        cls.dados = json.loads((VOZES / "elenco.json").read_text("utf-8"))
        cls.elenco = cls.dados["vozes"]

    def test_identificador_existe_e_o_texto_e_o_da_tela(self):
        for ident, voz in self.cena.items():
            with self.subTest(ident):
                self.assertIn(ident, self.falas, "a fala mudou depois de escolhida")
                fala = self.falas[ident][1]
                quem = voz_cena.pessoa(fala.locutor)
                self.assertEqual(voz, {"quem": quem, "texto": voz_cena.tela(fala.texto),
                                       "arquivo": f"audio/voz/{quem}/{ident}.ogg", "grupo": voz["grupo"]})
                self.assertIn(voz["grupo"], ("cena", "apresentacao", "presenca", "retomada", "fora-do-higgs"))

    def test_arquivo_do_jogo_vem_dos_lotes(self):
        self.assertEqual(voz_cena.SAIDA.read_text("utf-8"), voz_cena.monta(), "rode tools/voz_cena.py")

    def test_nenhuma_fala_cita_quem_joga_nem_e_montada_na_hora(self):
        for ident, voz in self.cena.items():
            self.assertNotRegex(voz["texto"], r"[\[\]]", ident)

    def test_pedidos_servem_para_o_gerador(self):
        ids = [i["id"] for v in self.lotes.values() for i in v]
        self.assertEqual(len(ids), len(set(ids)))
        for lote, itens in self.lotes.items():
            with self.subTest(lote):
                valida_falas(itens, self.dados)

    def test_criancas_mantem_emocao_sem_gritar(self):
        ouvidas = set()
        for itens in self.lotes.values():
            for fala in itens:
                if fala["quem"] not in ("yasmin", "samuel"):
                    continue
                for frase in dirige_fala(fala, self.dados):
                    ouvidas.add(fala["quem"])
                    self.assertNotIn("shouting", frase["enviado"], fala["id"])
                    self.assertIn("<|emotion:", frase["enviado"], fala["id"])
        self.assertEqual(ouvidas, {"yasmin", "samuel"})

    def test_voz_de_fora_do_higgs_nao_passa_pelo_gerador(self):
        claire = {i: v for i, v in self.cena.items() if v["grupo"] == "fora-do-higgs"}
        self.assertEqual(set(claire), {"st_15_audio_claire_72158326", "st_15_audio_claire_b46b1992",
                                       "st_15_audio_claire_aa50d6cc", "st_15_audio_claire_dd0e3d41"})
        self.assertEqual({v["quem"] for v in claire.values()}, set(voz_cena.FORA_DO_HIGGS))
        self.assertFalse(set(claire) & {i["id"] for v in self.lotes.values() for i in v})
        self.assertFalse(set(voz_cena.FORA_DO_HIGGS) & set(self.elenco))

    def test_lote_de_espera_fica_fora_do_jogo(self):
        espera = {i["id"] for lote, v in self.lotes.items() if lote.endswith("-espera") for i in v}
        self.assertFalse(espera & set(self.cena))

    def test_a_voz_diz_as_palavras_da_tela_com_emocao(self):
        self.assertEqual(voz_cena.problemas(), [])

    def test_risada_escrita_vira_efeito_no_mesmo_lugar(self):
        for riso in ("Haha", "Hahaha", "Hihi"):
            self.assertTrue(voz_cena.mesmas_palavras(f"Foi! {riso} Valeu?", "Foi! [riso] Valeu?"))
        self.assertFalse(voz_cena.mesmas_palavras("Foi! Haha! Valeu?", "Foi! Valeu? [riso]"))
        self.assertFalse(voz_cena.mesmas_palavras("Foi! Haha! Valeu?", "Foi! Valeu?"))

    def test_a_trava_pega_palavra_trocada_e_neutro_fora_de_leitura(self):
        ident, (_, fala) = next((i, v) for i, v in self.falas.items() if i.endswith("bff7b323"))
        certo = [["determination", "A escala HAD é essencial no acompanhamento!"],
                 ["enthusiasm", "Se desse pra aplicar e já calcular direto no sistema ia economizar um tempão!"]]
        item = {"id": ident, "quem": fala.locutor, "trechos": certo}
        self.assertEqual(voz_cena.problemas({"x": [item]}), [])
        trocado = [[e, x.replace("HAD", "agá a dê")] for e, x in certo]
        self.assertEqual(len(voz_cena.problemas({"x": [item | {"trechos": trocado}]})), 1)
        neutro = item | {"trechos": [["neutral", certo[0][1]], certo[1]]}
        self.assertEqual(len(voz_cena.problemas({"x": [neutro]})), 1)
        self.assertEqual(voz_cena.problemas({"x": [neutro | {"leitura": True}]}), [])

    def test_audio_do_papo_tem_pedido_e_caminho_da_pessoa(self):
        prontos = {i["id"] for lote, v in self.lotes.items() if lote.startswith("papo") and not lote.endswith("-espera") for i in v}
        pedidos = {i["id"] for lote, v in self.lotes.items() if lote.startswith("papo") for i in v}
        self.assertLessEqual(prontos, set(self.papo))
        self.assertLessEqual(set(self.papo), pedidos)
        for ident, (arquivo, fala) in self.papo.items():
            linha = (voz_cena.RAIZ / "game" / arquivo).read_text("utf-8").splitlines()[fala.linha - 1]
            self.assertIn(f'audio="audio/voz/{fala.locutor}/{ident}.ogg"', linha)

    def test_onde_eu_parei_tem_voz_em_toda_semana(self):
        self.assertEqual({i["id"] for i in self.lotes["retomada"]}, {t.id for t in voz_cena.agenda()})

    def test_cada_pessoa_fala_pelo_menos_tres_vezes(self):
        vezes = Counter(i["quem"] for itens in self.lotes.values() for i in itens)
        for quem in self.elenco:
            self.assertGreaterEqual(vezes[quem], 3, quem)

    def test_tabela_de_quem_fala_esta_em_dia(self):
        self.assertEqual(voz_cena.QUEM_FALA.read_text("utf-8"), voz_cena.quem_fala(), "rode tools/voz_cena.py")

    def test_cena_importante_tem_voz_inteira(self):
        for lote, arquivo in CENAS.items():
            daqui = {ident: t for ident, (a, t) in self.falas.items() if a == arquivo and t.locutor}
            faltam = {ident for ident, t in daqui.items() if ident not in self.cena
                      and "[player_name]" not in t.texto and not t.texto.startswith("(mensagem)")
                      and re.search(r"\w", t.texto)}
            espera = {i["id"] for i in self.lotes.get(f"{lote}-espera", [])}
            with self.subTest(lote):
                self.assertEqual(faltam, (espera | VAO_SAIR) & set(daqui))


if __name__ == "__main__":
    unittest.main()
