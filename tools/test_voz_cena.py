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
from fala import frases, limpa, sem_marcas, sinal  # noqa: E402
from gera import valida_falas  # noqa: E402

# Toda fala destes arquivos tem voz, menos a que cita quem joga, a que é só silêncio e a escrita no celular.
CENAS = {
    "entrevista-bia": "story/rota_startup/st_05_entrevista.rpy",
    "entrevista-doutoras": "story/act2_levantamento/scene_6_entrevista_stakeholders.rpy",
    "ligacao-incidente": "story/rota_corporativo/co_16b_incidente.rpy",
}
# Falas do roteiro de hoje que saem quando a evo/3b-j05 e a evo/3c entrarem.
VAO_SAIR = {
    "scene_6_entrevista_stakeholders_c643c2d0", "scene_6_entrevista_stakeholders_a9e94445",
    "scene_6_entrevista_stakeholders_8b6fb163", "scene_6_entrevista_stakeholders_38e9baa5",
    "co_16b_regra_2fe75b43", "co_16b_regra_4e747d0a", "co_16b_regra_c67a088d",
}
# Como cada número e sigla é dito. Forma nova só entra aqui, junto com o README das vozes.
POR_EXTENSO = {
    "R$ 20": "vinte reais", "22%": "vinte e dois por cento", "4h20": "quatro e vinte", "18h30": "dezoito e trinta",
    "20": "vinte", "25": "vinte e cinco", "30": "trinta", "40": "quarenta", "1999": "mil novecentos e noventa e nove",
    "2008": "dois mil e oito", "2015": "dois mil e quinze", "2018": "dois mil e dezoito",
    "AUDIT": "áudit", "NETT": "nét", "ByeByeFumo": "Bye Bye Fumo", "Dra.": "doutora",
    "API": "á pê í", "CAB": "cê á bê", "CEO": "cê í ó", "CPF": "cê pê éfe", "CTO": "cê tê ó", "IA": "í á",
    "MVP": "eme vê pê", "PDF": "pê dê éfe", "PR": "pê érre", "QA": "quiú ei", "SGC": "ésse gê cê", "TI": "tê í",
    "VPN": "vê pê ene",
}
# Esperam a aprovação do dono: vozes e falas novas da evo/criancas.
SEM_VOZ_APROVADA = {"yasmin", "samuel"}


def palavras(texto):
    return re.findall(r"[\w$%]+", sem_marcas(texto))


class VozCenaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.falas = voz_cena.roteiro()
        cls.cena = json.loads(voz_cena.SAIDA.read_text("utf-8"))
        cls.lotes = voz_cena.lotes()
        cls.papo = voz_cena.papo()
        cls.elenco = json.loads((VOZES / "elenco.json").read_text("utf-8"))["vozes"]

    def test_identificador_existe_e_o_texto_e_o_da_tela(self):
        for ident, voz in self.cena.items():
            with self.subTest(ident):
                self.assertIn(ident, self.falas, "a fala mudou depois de escolhida")
                fala = self.falas[ident][1]
                quem = voz_cena.pessoa(fala.locutor)
                self.assertEqual(voz, {"quem": quem, "texto": voz_cena.tela(fala.texto),
                                       "arquivo": f"audio/voz/{quem}/{ident}.ogg", "grupo": voz["grupo"]})
                self.assertIn(voz["grupo"], ("cena", "apresentacao", "presenca", "retomada"))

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
                # Só quem espera aprovação pode não ter voz no elenco, e só num lote de espera.
                provisorias = {q: {"emocoes_evitar": []} for q in SEM_VOZ_APROVADA} if lote.endswith("-espera") else {}
                valida_falas(itens, {"vozes": provisorias | self.elenco})

    def test_lote_de_espera_fica_fora_do_jogo(self):
        espera = {i["id"] for lote, v in self.lotes.items() if lote.endswith("-espera") for i in v}
        self.assertFalse(espera & set(self.cena))

    def test_emocao_onde_ha_exclamacao_ou_pergunta(self):
        for itens in self.lotes.values():
            for item in itens:
                for emocao, texto in item["trechos"]:
                    if emocao == "neutral":     # pega também a pergunta entre aspas antes do ponto
                        self.assertNotRegex(texto, r"[?!]", item["id"])
                    for frase in frases(limpa(texto)):
                        self.assertEqual(emocao != "neutral", sinal(frase) != ".", (item["id"], frase))

    def test_a_voz_diz_as_palavras_da_tela(self):
        fontes = self.falas | self.papo
        for itens in self.lotes.values():
            for item in itens:
                if item["id"] not in fontes:
                    continue                    # texto que ainda está em outra branch
                fala = fontes[item["id"]][1]
                tela = limpa(voz_cena.tela(fala.texto))
                for escrito, dito in POR_EXTENSO.items():
                    tela = re.sub(rf"(?<!\w){re.escape(escrito)}(?!\w)", dito, tela)
                with self.subTest(item["id"]):
                    self.assertEqual(voz_cena.pessoa(fala.locutor), item["quem"])
                    self.assertEqual(palavras(tela.lower()), palavras(" ".join(t for _, t in item["trechos"]).lower()))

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
        vezes = Counter(i["quem"] for lote, v in self.lotes.items() if lote != "presenca-robo-espera" for i in v)
        self.assertEqual({q for q in {*self.elenco, *SEM_VOZ_APROVADA} if vezes[q] < 3}, SEM_VOZ_APROVADA)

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
