"""Poses sentadas ou recortadas só aparecem nas cenas em que alguém conferiu o encaixe.

A arte delas acaba antes dos pés ou traz o próprio banco: fora do lugar para o qual foi desenhada,
o corte fica à vista ou o banco flutua.
Vai usar uma delas em outra cena? Olhe a cena no jogo, com a câmera e sem a caixa de fala,
e só então acrescente o arquivo em LUGARES.

  python tools/test_encaixe.py --lista    # mostra pose e cenas, no formato de LUGARES
"""
import re
import sys
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image

GAME = Path(__file__).resolve().parents[1] / "game"
ARQUIVO = "planos_g2/pessoas"
EXPRESSAO = r"_(neutral|positive|serious|thinking|laugh|caring)$"

LUGARES = {
    "co_dev mesa_*": (
        "encontros_semana7.rpy", "intermissoes/corporativo/s01.rpy", "intermissoes/corporativo/s02.rpy",
        "intermissoes/corporativo/s05.rpy", "intermissoes/corporativo/s06.rpy", "intermissoes/corporativo/s07.rpy",
        "intermissoes/corporativo/s08.rpy", "intermissoes/temas_opcionais.rpy", "joice_celular.rpy",
        "rota_corporativo/arquivo_sabado.rpy", "rota_corporativo/bastao_corporativo.rpy",
        "rota_corporativo/co_09_historias.rpy", "rota_corporativo/co_10_almoco.rpy", "rota_corporativo/co_13_arquitetura.rpy",
        "rota_corporativo/co_15_gestao.rpy", "rota_corporativo/co_16_codificacao.rpy",
        "rota_corporativo/co_16b_incidente.rpy", "rota_corporativo/co_17_testes_seguranca.rpy",
        "rota_corporativo/co_18_implantacao_avaliacao.rpy"),
    "co_legado ilha_*": (
        "rota_corporativo/co_02_ciclo_legado.rpy", "rota_corporativo/co_13_arquitetura.rpy",
        "rota_corporativo/co_15_gestao.rpy", "rota_corporativo/co_16b_incidente.rpy"),
    "co_legado mesa_*": ("rota_corporativo/co_10_almoco.rpy", "rota_corporativo/co_ensaio.rpy"),
    "co_mentora mesa_*": (
        "intermissoes/corporativo/s03.rpy", "rota_corporativo/co_06_avaliacao.rpy", "rota_corporativo/co_09_historias.rpy",
        "rota_corporativo/co_10_almoco.rpy", "rota_corporativo/co_11_inspecao.rpy"),
    "co_neusa baia": (
        "intermissoes/corporativo/s04.rpy", "intermissoes/corporativo/s05.rpy", "intermissoes/corporativo/s07.rpy",
        "rota_corporativo/co_04_preparacao.rpy", "rota_corporativo/co_17_testes_seguranca.rpy"),
    "co_paulo baia": (
        "intermissoes/corporativo/s01.rpy", "intermissoes/corporativo/s06.rpy",
        "rota_corporativo/co_17_testes_seguranca.rpy"),
    "co_qualidade ilha_*": (
        "rota_corporativo/co_02_ciclo_legado.rpy", "rota_corporativo/co_13_arquitetura.rpy",
        "rota_corporativo/co_15_gestao.rpy", "rota_corporativo/co_16b_incidente.rpy"),
    "co_qualidade mesa_*": (
        "intermissoes/corporativo/s02.rpy", "intermissoes/corporativo/s03.rpy", "rota_corporativo/co_06_avaliacao.rpy",
        "rota_corporativo/co_10_almoco.rpy", "rota_corporativo/co_11_inspecao.rpy", "rota_corporativo/co_15_gestao.rpy",
        "rota_corporativo/anexo_perfis.rpy", "rota_corporativo/co_16b_incidente.rpy"),
    "co_solicitante campo": ("rota_corporativo/co_16b_incidente.rpy",),
    "co_solicitante campo_serio": ("rota_corporativo/co_16b_incidente.rpy",),
    "co_solicitante mesa_*": ("rota_corporativo/co_05_entrevista.rpy",),
    "co_supervisora mesa_*": ("intermissoes/corporativo/s02.rpy", "rota_corporativo/co_05_entrevista.rpy"),
    "copa_renato a_sentado": ("favores/16_campeonato.rpy", "rota_startup/st_sabado.rpy"),
    "copa_tomas b_sentado": ("favores/16_campeonato.rpy",),
    "developer_ai cafe": ("act2_levantamento/scene_8_cafe_informal.rpy", "act5_implementacao/scene_20_deploy_final.rpy"),
    "developer_ai mesa": (
        "act1_descoberta/scene_3_reuniao_inicial.rpy", "act3_especificacao/scene_12_especificacao_requisitos.rpy",
        "act5_implementacao/scene_17b_resumos_ia.rpy",
        "act5_implementacao/scene_18_2_codificacao_final.rpy"),
    "developer_coding cafe": ("act2_levantamento/scene_8_cafe_informal.rpy",),
    "developer_coding mesa": (
        "act1_descoberta/scene_3_reuniao_inicial.rpy", "act4_arquitetura/scene_16_reuniao_gerenciamento.rpy",
        "act5_implementacao/scene_18_2_codificacao_final.rpy", "act5_implementacao/scene_18_codificacao_implementacao.rpy",
        "act5_implementacao/scene_20_deploy_final.rpy", "act5_implementacao/evolucao_saude.rpy"),
    "developer_management mesa": ("act1_descoberta/scene_3_reuniao_inicial.rpy",),
    "developer_project mesa": ("act1_descoberta/scene_3_reuniao_inicial.rpy",),
    "developer_quality bandeja": ("act3_especificacao/scene_11_almoco_equipe.rpy",),
    "developer_quality cafe": ("act5_implementacao/scene_20_deploy_final.rpy",),
    "developer_quality mesa": (
        "act1_descoberta/scene_3_reuniao_inicial.rpy", "act3_especificacao/scene_12_especificacao_requisitos.rpy",
        "act5_implementacao/scene_19_testes_seguranca.rpy"),
    "developer_requirements entrevista": (
        "act2_levantamento/scene_6_entrevista_stakeholders.rpy", "act5_implementacao/scene_21_avaliacao_final.rpy"),
    "developer_requirements mesa": (
        "act2_levantamento/scene_5_preparacao_entrevista.rpy", "act2_levantamento/scene_7_avaliacao_requisitos.rpy",
        "act3_especificacao/scene_10_criacao_casos_uso.rpy", "act3_especificacao/scene_12_especificacao_requisitos.rpy",
        "act4_arquitetura/scene_16_reuniao_gerenciamento.rpy"),
    "developer_requirements recepcao": ("act1_descoberta/scene_2_escritorio.rpy", "act1_descoberta/scene_2_telefone.rpy"),
    "developer_security mesa": ("act1_descoberta/scene_3_reuniao_inicial.rpy",),
    "developer_test cafe": ("act2_levantamento/scene_8_cafe_informal.rpy", "act5_implementacao/scene_20_deploy_final.rpy"),
    "developer_test mesa": (
        "act1_descoberta/scene_3_reuniao_inicial.rpy", "act3_especificacao/scene_12_especificacao_requisitos.rpy",
        "act4_arquitetura/scene_17_tarde_estudos_tecnicos.rpy",
        "act5_implementacao/scene_19_ficha_volta.rpy"),
    "doutora_1 mesa": (
        "act2_levantamento/scene_6_entrevista_stakeholders.rpy", "act5_implementacao/scene_21_avaliacao_final.rpy",
        "intermissoes/saude/s04.rpy"),
    "doutora_2 mesa": (
        "act2_levantamento/scene_6_entrevista_stakeholders.rpy", "act5_implementacao/scene_19_ficha_volta.rpy",
        "act5_implementacao/scene_21_avaliacao_final.rpy"),
    "favor_guto banco": ("passeio guto_praca",),
    "favor_guto mesa": ("favores/05_jantar.rpy",),
    "favor_guto mesa_*": ("favores/18_conta_sopa.rpy",),
    "favor_guto mesa_conta": ("favores/18_conta_sopa.rpy",),
    "favor_lia mesa": ("favores/05_jantar.rpy",),
    "favor_lia mesa_conta_*": ("favores/18_conta_sopa.rpy",),
    "joao_atrasado correndo": ("favores/19_camisas.rpy",),
    "joao_goleiro verde": ("favores/19_camisas.rpy",),
    "joao_goleiro vinho": ("favores/19_camisas.rpy",),
    "joice escrivaninha_*": ("favores/17_versoes_joice.rpy", "favores/21_pagina_joice.rpy"),
    "joice mesa_*": ("favores/18_conta_sopa.rpy", "favores/21_pagina_joice.rpy", "joice_tintas.rpy"),
    "joice mesa_conta_*": ("favores/18_conta_sopa.rpy",),
    "npc_roommate banco": ("passeio rafa_praca",),
    "npc_roommate jantar": ("favores/05_jantar.rpy",),
    "npc_roommate mesa": ("act1_descoberta/scene_4_retorno_casa.rpy", "rota_corporativo/co_03_casa_sem1.rpy"),
    "planos_g2/pessoas aline_banco": ("passeio aline_orla",),
    "planos_g2/pessoas banco_vazio": ("favores/19_camisas.rpy",),
    "planos_g2/pessoas bento_passeio": ("favores/14_animais.rpy",),
    "planos_g2/pessoas bento_sentado": ("favores/14_animais.rpy", "favores/20_plaquinha.rpy"),
    "st_ceo mesa": (
        "encontros_semana7.rpy", "rota_startup/st_05_entrevista.rpy", "rota_startup/st_13_arquitetura.rpy",
        "rota_startup/st_15_gestao.rpy"),
    "st_estudante sentada": ("rota_startup/st_05_entrevista.rpy",),
    "st_mentora sentada": (
        "rota_startup/st_04_preparacao.rpy", "rota_startup/st_05_entrevista.rpy", "rota_startup/st_10_almoco.rpy",
        "rota_startup/st_15_gestao.rpy"),
    "st_mobile digitando": ("rota_startup/st_16_codificacao.rpy", "rota_startup/st_16b_duas_noites.rpy"),
    "st_mobile sentado": (
        "rota_startup/st_07_social.rpy", "rota_startup/st_09_historias.rpy", "rota_startup/st_10_almoco.rpy",
        "rota_startup/st_13_arquitetura.rpy", "rota_startup/st_16_codificacao.rpy", "rota_startup/st_16b_duas_noites.rpy",
        "rota_startup/st_18_lancamento.rpy", "rota_startup/st_plantao.rpy"),
    "st_qualidade sentada": (
        "rota_startup/st_06_classificacao.rpy", "rota_startup/st_07_social.rpy", "rota_startup/st_10_almoco.rpy",
        "rota_startup/st_11_inspecao.rpy", "rota_startup/st_15_gestao.rpy", "rota_startup/st_16_codificacao.rpy",
        "rota_startup/st_17_testes_seguranca.rpy", "rota_startup/st_18_lancamento.rpy"),
    "st_techlead sentado": (
        "rota_startup/st_02_reuniao_ciclo.rpy", "rota_startup/st_10_almoco.rpy", "rota_startup/st_13_arquitetura.rpy",
        "rota_startup/st_15_gestao.rpy", "rota_startup/st_17_testes_seguranca.rpy"),
}


def presa_ao_lugar(imagem):
    """A arte acaba antes dos pés ou traz o próprio banco, que não serve em qualquer chão."""
    if re.search(r"planos_g2/pessoas/\w*(banco|sentad)", imagem):
        return True
    with Image.open(GAME / imagem) as arte:
        if arte.mode != "RGBA":
            return False
        if arte.size != (1024, 1536):
            return True
        opaco = arte.getchannel("A").point(lambda v: 255 * (v > 128))
        fim = opaco.getbbox()[3]
        # Ou acaba no meio da tela, ou é cortada no quadril pela borda: pé nenhum ocupa meia largura.
        base = opaco.crop((0, fim - 2, arte.width, fim - 1)).histogram()[255]
        return fim < 0.94 * arte.height or base > arte.width / 2


def poses_presas():
    """(tag, atributos) das poses que só servem no lugar para o qual foram desenhadas."""
    achadas = {}
    for arquivo in (a for pasta in ("data", "ui", "story", "scripts") for a in (GAME / pasta).rglob("*.rpy")):
        for tag, atributos, imagem in re.findall(
                r'^\s*image (\w+)((?: \w+)+) = [^"\n]*"(images/(?:characters|evolucao|planos_g2/pessoas)/[^"]+\.(?:png|webp))"', arquivo.read_text(encoding="utf-8"), re.M):
            if "portrait" not in atributos and tag not in ("favor_animal", "item"):
                achadas[tag, atributos.strip()] = imagem
    # g2_bento_pose() e trio_objeto() mostram estas pelo nome do arquivo.
    for imagem in (GAME / "images/planos_g2/pessoas").glob("*.webp"):
        achadas[ARQUIVO, imagem.stem] = imagem.relative_to(GAME).as_posix()
    with ThreadPoolExecutor() as fila:
        return {pose for pose, corte in zip(achadas, fila.map(presa_ao_lugar, achadas.values())) if corte}


def nome(tag, atributos):
    """As expressões da mesma pose contam como uma só: "joice mesa_*", "doutora_1 mesa"."""
    if tag == ARQUIVO:
        return tag + " " + atributos
    return tag + " " + re.sub(EXPRESSAO, "_*", atributos.split()[0])


def usos():
    achados = {}
    cenas = {a: a.read_text(encoding="utf-8") for a in sorted((GAME / "story").rglob("*.rpy"))}
    # Quem passeia pela cidade senta pelo dicionário, não por uma cena.
    dicionario = re.search(r"G2_PASSEIOS_BANCO = \{(.*?)\}", (GAME / "data/planos_g2.rpy").read_text(encoding="utf-8"), re.S).group(1)
    passeios = re.findall(r'"(\w+)": "([^"]+)"', dicionario)
    for tag, atributos in poses_presas():
        for passeio, pose in passeios:
            if pose == (atributos if tag == ARQUIVO else tag + " " + atributos):
                achados.setdefault(nome(tag, atributos), set()).add("passeio " + passeio)
        if tag == ARQUIVO:
            direto = re.compile(r'["\'/]%s(?:\.webp)?["\']' % atributos)
        else:
            direto = re.compile(r'(?:\bshow |["\'])%s %s(?![\w])' % (tag, atributos))
        # renpy.show("favor_guto " + pose): a pose vem sozinha, entre aspas.
        montado, solta = re.compile(r'["\']%s ["\'] *\+' % tag), re.compile(r'(?<!== )["\']%s["\']' % atributos)
        for arquivo, texto in cenas.items():
            if direto.search(texto) or (montado.search(texto) and solta.search(texto)):
                achados.setdefault(nome(tag, atributos), set()).add(arquivo.relative_to(GAME / "story").as_posix())
    return achados


class Encaixe(unittest.TestCase):
    def test_pose_recortada_so_em_cena_conferida(self):
        novas = ["%s em %s" % (pose, cena) for pose, cenas in sorted(usos().items())
                 for cena in sorted(cenas - set(LUGARES.get(pose, ())))]
        self.assertEqual(novas, [], "pose recortada em cena não conferida: veja o começo deste arquivo")


if __name__ == "__main__":
    if "--lista" in sys.argv:
        for pose, cenas in sorted(usos().items()):
            print('    "%s": (%s),' % (pose, " ".join('"%s",' % c for c in sorted(cenas))))
    else:
        unittest.main()
