"""As falas com voz: identificador, texto da tela, direção e cena inteira."""

from collections import Counter
from difflib import SequenceMatcher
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
# Ditos por extenso na gravação.
POR_EXTENSO = re.compile(r".*\d.*|[A-Z]{2,}s?|R\$|Dr[aª]?|ByeByeFumo")

# As ligações da Vó são da evo/3e, e as falas das crianças estão sendo reescritas na evo/criancas.
# Tire cada nome daqui quando o lote dele entrar.
MENOS_DE_TRES = {"vo", "yasmin", "samuel"}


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
        vozes = {quem: self.elenco.get(quem, {"emocoes_evitar": []}) for v in self.lotes.values()
                 for quem in {i["quem"] for i in v}}
        ids = [i["id"] for v in self.lotes.values() for i in v]
        self.assertEqual(len(ids), len(set(ids)))
        for lote, itens in self.lotes.items():
            with self.subTest(lote):
                valida_falas(itens, {"vozes": vozes})

    def test_emocao_onde_ha_exclamacao_ou_pergunta(self):
        for itens in self.lotes.values():
            for item in itens:
                for emocao, texto in item["trechos"]:
                    for frase in frases(limpa(texto)):
                        self.assertEqual(emocao != "neutral", sinal(frase) != ".", (item["id"], frase))

    def test_a_voz_diz_as_palavras_da_tela(self):
        for itens in self.lotes.values():
            for item in itens:
                if item["id"] not in self.cena and item["id"] not in self.papo:
                    continue
                na_tela = palavras(limpa(self.cena[item["id"]]["texto"] if item["id"] in self.cena
                                         else self.papo[item["id"]][1].texto))
                na_voz = palavras(" ".join(t for _, t in item["trechos"]))
                a, b = ([p.lower() for p in x] for x in (na_tela, na_voz))
                for tipo, i, j, *_ in SequenceMatcher(None, a, b, False).get_opcodes():
                    self.assertTrue(tipo == "equal" or any(POR_EXTENSO.fullmatch(p) for p in na_tela[i:j]),
                                    (item["id"], na_tela[i:j]))

    def test_audio_do_papo_tem_pedido_e_caminho_da_pessoa(self):
        self.assertEqual({i["id"]: i["quem"] for i in self.lotes["papo"]}, {k: t.locutor for k, (_, t) in self.papo.items()})
        for ident, (arquivo, fala) in self.papo.items():
            linha = (voz_cena.RAIZ / "game" / arquivo).read_text("utf-8").splitlines()[fala.linha - 1]
            self.assertIn(f'audio="audio/voz/{fala.locutor}/{ident}.ogg"', linha)

    def test_onde_eu_parei_tem_voz_em_toda_semana(self):
        self.assertEqual({i["id"] for i in self.lotes["retomada"]}, {t.id for t in voz_cena.agenda()})

    def test_cada_pessoa_fala_pelo_menos_tres_vezes(self):
        vezes = Counter(v["quem"] for v in self.cena.values())
        poucas = {q for q in {*self.elenco, "yasmin", "samuel"} if vezes[q] < 3}
        self.assertLessEqual(poucas, MENOS_DE_TRES)

    def test_tabela_de_quem_fala_esta_em_dia(self):
        self.assertEqual(voz_cena.QUEM_FALA.read_text("utf-8"), voz_cena.quem_fala(), "rode tools/voz_cena.py")

    def test_cena_importante_tem_voz_inteira(self):
        for lote, arquivo in CENAS.items():
            espera = [i["id"] for i in self.lotes.get(f"{lote}-espera", []) if i["id"] not in self.falas]
            faltam = [f"{t.linha}: {t.texto}" for ident, (a, t) in self.falas.items()
                      if a == arquivo and t.locutor and ident not in self.cena
                      and "[player_name]" not in t.texto and not t.texto.startswith("(mensagem)")
                      and re.search(r"\w", t.texto)]
            with self.subTest(lote):
                self.assertLessEqual(len(faltam), len(espera), faltam)


if __name__ == "__main__":
    unittest.main()
