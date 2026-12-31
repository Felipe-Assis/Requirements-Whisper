"""py -3 -B -m unittest discover -s tools/consistencia"""
import unittest

import confere


class ErrosPlantados(unittest.TestCase):
    def comparar(self, codigo, certo, errado, arquivo="game/story/cena.rpy"):
        self.assertEqual(list(confere.conferir(arquivo, certo)), [])
        achados = list(confere.conferir(arquivo, errado))
        self.assertEqual([c for i, c, mensagem in achados], [codigo], achados)
        self.assertTrue(achados[0][0] > 0)

    def test_nome(self):
        self.comparar("nome", 'define NOME_ST_MOBILE = _("Davi")',
                       'define NOME_ST_MOBILE = _("David")')

    def test_pessoa_inexistente(self):
        self.comparar("nome", '"[NOME_ST_MOBILE]"', '"[NOME_ST_MOBIL]"')

    def test_chamado(self):
        self.comparar("numero", '"48213 e 48303"', '"48216 e 48303"')

    def test_produto_e_fala(self):
        self.comparar("produto", '"GranaGo"', '"GranaGoo"')
        self.comparar("nome", 'st_mobile "Oi"', 'st_moblie "Oi"')

    def test_celular(self):
        app = '"papo": (_("Papo"), "balao", "#2f6f8f"),'
        self.comparar("app", app, app.replace("balao", "fone"), "celular_home.rpy")

    def test_liberacao(self):
        self.comparar("liberacao", '"{i}Na terça, uma pessoa em dez ainda vê a exclusão."',
                       '"{i}Na terça, a exclusão nova chega à metade."', "st_18_lancamento.rpy")

    def test_semana(self):
        linha = '1: {"dia": _("Sexta"), "inicio": (15, 0), "bloco": 120}'
        self.comparar("agenda", linha, linha.replace("Sexta", "Quinta"),
                       "game/data/intermissoes_startup.rpy")

    def test_recibo(self):
        self.comparar("numero", '"AL-17 e AL-18"', '"AL-17 e AL-19"')

    def test_valor(self):
        linha = '{"id": "AL-18", "valor": 2000}'
        self.comparar("valor", linha, linha.replace("2000", "4000"))

    def test_prazo(self):
        self.comparar("prazo", '"RN-07 / 72 h"', '"RN-07 / 73 h"')

    def test_telefones(self):
        self.comparar("telefones", '"212 inscrições no protótipo"', '"213 inscrições no protótipo"')

    def test_agenda(self):
        linha = '"agenda": {"mesa": ["st_mobile"],\n "cafe": ["st_mentora"]}'
        self.comparar("presenca", linha, linha.replace("st_mentora", "st_mobile"))

    def test_mensagem(self):
        linha = 'show st_mobile neutral\nhide st_mobile\nst_mobile "(mensagem) Peraí."'
        self.comparar("mensagem", linha, linha.replace("hide st_mobile\n", ""))
        self.assertFalse(list(confere.conferir("cena.rpy", linha.replace("neutral", "portrait"))))

    def test_hora(self):
        self.comparar("hora", "$ set_time(19, 10)\nscene bg quarto_noite",
                       "$ set_time(10, 5)\nscene bg quarto_noite")

    def test_luz_coworking(self):
        self.comparar("hora", "$ set_time(17, 29)\nscene bg startup_coworking_manha",
                       "$ set_time(17, 30)\nscene bg startup_coworking_manha")
        self.comparar("hora", "$ set_time(17, 30)\nscene bg startup_coworking_tarde",
                       "$ set_time(17, 29)\nscene bg startup_coworking_tarde")

    def test_ceu_de_verao(self):
        noite = "$ set_time(18, 20)\n$ advance_minutes(40)\nscene bg startup_terraco_noite"
        self.comparar("hora", noite, noite.replace("40", "39"))
        self.assertFalse(list(confere.conferir("cena.rpy", noite.replace("40", "duracao"))))
        poente = "$ set_time(17, 30)\nscene bg compasso_escritorio_janela_poente"
        self.comparar("hora", poente, poente.replace("30", "29"))
        self.comparar("hora", poente, poente.replace("17, 30", "18, 45"))

    def test_heranca_da_hora_e_mensagem_no_motor(self):
        q = dict(arquivo="st_03_casa_sem1.rpy", hora="17:15", fala="Cheguei.",
                 telas=["top_right_clock"], cena={"bg": "quarto_noite"})
        self.assertEqual([c for c, _ in confere.conferir_quadro(q)], ["hora"])
        q.update(hora="19:15")
        self.assertFalse(list(confere.conferir_quadro(q)))
        q.update(hora="18:15")
        self.assertEqual([c for c, _ in confere.conferir_quadro(dict(q, relogio=True))], ["ceu"])
        self.assertFalse(list(confere.conferir_quadro(dict(q, relogio=False))))
        q.update(fala="Passo seis: às 3h52, o Compasso é ligado.", hora="03:40", cena={})
        self.assertEqual([c for c, _ in confere.conferir_quadro(q)], ["hora"])
        q.update(hora="03:52")
        self.assertFalse(list(confere.conferir_quadro(q)))
        q.update(hora="03:40", relogio=False)
        self.assertFalse(list(confere.conferir_quadro(q)))
        q.update(quem="Davi", fala="(mensagem) Peraí.", cena={"st_mobile": "portrait"})
        self.assertFalse(list(confere.conferir_quadro(q)))
        q.update(cena={"st_mobile": "neutral"})
        self.assertEqual([c for c, _ in confere.conferir_quadro(q)], ["mensagem"])

    def test_chuva(self):
        cena = "$ set_time(20, 0)\nscene bg transito_noite"
        self.comparar("chuva", cena.replace("transito", "quarto"), cena,
                       "game/story/rota_startup/st_08_casa_sem2.rpy")

    def test_mapa_e_letreiro(self):
        self.comparar("lugar", '"orla": {"nome": _("Orla de Botafogo")}',
                       '"orla": {"nome": _("Orla do Flamengo")}')
        self.comparar("lugar", '"Vou à Praça das Palmeiras."', '"Vou à Praça das Mangueiras."')

    def test_favor(self):
        self.comparar("lugar", '"lugar": "orla"', '"lugar": "orla_errada"')

    def test_bairro(self):
        self.comparar("bairro", '"Aceleradora Maré, no Cais da Maré."', '"Aceleradora Maré, no Centro."')
        mapa = '"aceleradora": {"nome": _("Aceleradora Maré"), "bairro": "cais_mare"}'
        self.comparar("bairro", mapa, mapa.replace("cais_mare", "centro"))
        nome = '"cais_mare": {"nome": _("Cais da Maré"), "pos": (1590, 560)}'
        self.comparar("bairro", nome, nome.replace("Maré", "Mar"))

    def test_arquivos(self):
        for tipo, caminho in [("imagem", "images/characters/st_mobile/neutral.png"),
                              ("som", "audio/effects/bus.ogg")]:
            self.comparar(tipo, f'"{caminho}"', f'"{caminho}x.ogg"' if tipo == "som"
                           else '"images/characters/st_mobile/inexistente.png"')
        self.assertFalse(list(confere.conferir("ui.rpy", 'Frame(["gui/falta.png", "gui/frame.png"])')))

    def test_referencias(self):
        def erros(s):
            return [c for i, c, msg in confere.conferir("cena.rpy", s, {"quarto"}, {"tema"})]
        self.assertEqual(erros("scene bg quarto\nplay music tema"), [])
        self.assertEqual(erros("scene bg errado\nplay music ausente"), ["imagem", "som"])

    def test_saida(self):
        tela = 'screen exemplo():\n    modal True\n    text "Detalhes"\n'
        self.comparar("voltar", tela + '    textbutton "Voltar" action Return()\n', tela)
        self.assertFalse(list(confere.conferir("ui.rpy", tela + '    use navegacao\n')))

    def test_pose(self):
        def erros(trecho):
            return list(confere.conferir("cena.rpy", trecho, poses={("st_mobile", "neutral")}))
        self.assertFalse(erros("show st_mobile neutral at left\nshow st_mobile at right"))
        self.assertEqual(erros("show st_mobile neutarl"), [(1, "imagem", "st_mobile neutarl")])
