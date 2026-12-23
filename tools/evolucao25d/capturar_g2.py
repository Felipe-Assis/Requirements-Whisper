"""Fotografa as cenas externas do grupo 2, fala a fala, no jogo de verdade.

  python tools/evolucao25d/capturar_g2.py <pasta> [cena ...] [--noite] [--maior] [--sem-transicao] [--parado] [--anima]

<pasta> fica fora do repositório. Sem nome de cena, faz todas. Cada foto é <cena>-NN.png, em 1920x1080, e
<pasta>/passos.json diz o texto e o fundo de cada uma. O roteiro de teste é gerado em game/tests, usado e
apagado. Com --anima grava, em vez das fotos, a cena em movimento, no tempo real (cada fala fica 2,4 s);
depois, o mesmo comando com --montar faz <pasta>/<cena>.webp sem abrir o jogo. Abre a janela do jogo.
"""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from PIL import Image  # noqa: E402
from capturar import RAIZ, SDK  # noqa: E402

TESTE = RAIZ / "game" / "tests" / "zz_g2_capturas.rpy"
# cena: (preparo, chamada, respostas). Resposta: número da opção do menu ou valor devolvido pela tela.


def favor(f, etapa, semana, respostas, antes=()):
    poi = f"FAVORES_ETAPA_POI['{f}']['{etapa}']"
    return ([f"$ favor_iniciar('{f}')"] + ["$ " + a for a in antes] + [f"$ g2_prep({poi}, {semana})"],
            f"favor_historia_{f}('{etapa}')", respostas)


def encontro(i, cid, poi, semana, respostas=(0,)):
    return ([f"$ g2_prep('{poi}', {semana})", f"$ convivencia_mostrar('{cid}', '{i}')"], f"convivencia_{i}", respostas)


def visita(poi, label):
    return ([f"$ g2_prep('{poi}', 4)"], label, ())


ESC = "favor_escolher('{}', '{}', '{}')".format
COPA_PRONTA = ["im_semana_atual = 4", "copa_alterar('politica', 'ordem_completos')", "copa_alterar('botao', 'Enviar pedido')"]
# Com o varal já concluído, as três fotos continuam na corda do abrigo.
VARAL_FEITO = ["favor_iniciar('varal_chuva')", ESC("varal_chuva", "composicao", "rodizio"), ESC("varal_chuva", "etapa_posterior", "troca_realizada"),
               "favor_retornar('varal_chuva', 'preparar')", "favor_concluir('varal_chuva', 'montagem_confirmada')"]
CENAS = {
    "feira_preparar": favor("feira", "preparar", 7, (False, 0)),
    "feira_retorno": favor("feira", "retorno", 8, (0,), ["favor_emprestar('feira', 'feira_luminaria', NOME_FAVOR_NAIR, 8)",
                                                         ESC("feira", "escolha", "luminaria")]),
    "varal_preparar": favor("varal_chuva", "preparar", 4, (False, "historia")),
    "varal_retorno": favor("varal_chuva", "retorno", 6, (0,), [ESC("varal_chuva", "composicao", "rodizio")]),
    "varal_continuidade": favor("varal_chuva", "continuidade", 7, (0,), [ESC("varal_chuva", "composicao", "historia"),
                                ESC("varal_chuva", "presente_varal_impressao", "sim")]),
    "animais_preparar": favor("animais", "preparar", 5, (False, "rotina", 0, "aprovado", 0)),
    "animais_retorno": favor("animais", "retorno", 6, (0, 0), [ESC("animais", "formato", "rotina")]),
    "animais_passeio": favor("animais", "continuidade", 7, (0,)),
    "animais_banco": favor("animais", "continuidade", 7, (2,)),
    "copa_combinar": favor("copa_aterro", "combinar", 3, (False, 0, 0), VARAL_FEITO),
    "copa_conferir": favor("copa_aterro", "conferir", 4, (0,), COPA_PRONTA),
    "copa_remarcar": favor("copa_aterro", "remarcar", 6, (),
                           COPA_PRONTA + ["copa_ajudar_testes()", "copa_horario(870, 'Tomás')", "copa_publicar(1, 'teste')"]),
    "copa_retorno": favor("copa_aterro", "retorno", 7, (False, 0, 0, 0)),
    "orla_aline": encontro("aline_orla", "favor_aline", "favor_orla", 8),
    "orla_antonio": encontro("antonio_orla", "favor_malu", "favor_orla", 5),
    "orla_tomas": encontro("tomas_orla", "copa_tomas", "favor_orla", 5),
    "orla_rayane": encontro("rayane_orla", "st_npc_rayane", "favor_orla", 5),
    "praca_guto": encontro("guto_praca", "favor_guto", "favor_praca", 5),
    "praca_rafa": encontro("rafa_praca", "npc_roommate", "favor_praca", 4),
    "praca_lia": encontro("lia_praca", "favor_lia", "favor_praca", 5),
    "praca_ivo": encontro("ivo_praca", "saude_npc_ivo", "favor_praca", 5),
    "feira_dora": encontro("dora_feira", "favor_dora", "favor_praca", 7),
    "feira_sergio": encontro("sergio_feira", "favor_sergio", "favor_praca", 7),
    "feira_celina": encontro("celina_praca", "favor_celina", "favor_praca", 7),
    "feira_rosangela": encontro("rosangela_praca", "co_supervisora", "favor_praca", 7),
    "aterro_nara": encontro("nara_aterro", "favor_nara", "favor_aterro", 5),
    "aterro_bento": encontro("bento_aterro", "favor_bento", "favor_aterro", 7),
    "cafe_nina": encontro("nina_cafe", "favor_nina", "favor_cafe_esquina", 5),
    "cafe_antonio": encontro("antonio_cafe", "favor_malu", "favor_cafe_esquina", 7),
    "cafe_helena": encontro("helena_cafe", "favor_helena", "favor_cafe_esquina", 5),
    "cafe_danilo": encontro("danilo_cafe", "copa_danilo", "favor_cafe_esquina", 5),
    "cafe_sonia": encontro("sonia_cafe", "saude_npc_recepcao", "favor_cafe_esquina", 5),
    "cafe_joana": encontro("joana_cafe", "st_npc_joana", "favor_cafe_esquina", 5),
    "cafe_italo": encontro("italo_cafe", "st_npc_italo", "favor_cafe_esquina", 5),
    "galeria_celia": encontro("celia_galeria", "saude_npc_celia", "favor_galeria_corredor", 5),
    "galeria_aline": encontro("aline_galeria", "favor_aline", "favor_galeria_corredor", 6),
    "galeria_ademar": encontro("ademar_galeria", "favor_ademar", "favor_galeria_corredor", 7),
    "galeria_nair": encontro("nair_galeria", "favor_nair", "favor_galeria_corredor", 8),
    "galeria_renato": encontro("renato_galeria", "copa_renato", "favor_galeria_corredor", 5),
    "cine_nina": encontro("nina_cine", "favor_nina", "favor_cine_foyer", 7),
    "cine_guto": encontro("guto_cine", "favor_guto", "favor_cine_foyer", 7),
    "cine_iara": encontro("iara_cine", "favor_iara", "favor_cine_foyer", 7),
    "oficina": (["$ g2_prep('cidade_oficina', 4)"], "cidade_oficina", (0,)),
    "praia": visita("praia_areia", "cenario_praia_descanso"),
    "instituto": visita("cidade_instituto", "cidade_visita_cidade_instituto"),
    "casarao": visita("cidade_casarao", "cidade_visita_cidade_casarao"),
    "torre": visita("cidade_torre", "cidade_visita_cidade_torre"),
}
COMUM = '''init 990 python:
    import json as _g2json
    g2_passos = {{}}
    def g2_prep(poi, semana):
        store.im_semana_atual, store.im_bloco_atual, store.im_local = semana, "principal", poi
        for c in list(AMIGOS_DATA):
            setattr(store, "contato_" + c, True)
        contacts.update(AMIGOS_DATA)
        set_time({hora}, 0)
        im_mostrar_local({{"poi": poi}})
        hud_avisos_limpar()
    def g2_foto(nome):
        with open("{pasta}/%s.png" % nome, "wb") as f:
            f.write(renpy.screenshot_to_bytes((1920, 1080)))
        fala = renpy.get_widget("say", "what")
        g2_passos[nome] = [fala and "".join(t for t in fala.text if isinstance(t, str)), " ".join(renpy.get_attributes("bg") or ()),
            {{t: [int(v) for v in renpy.get_image_bounds(t) or ()] for t in renpy.get_showing_tags("master")}}]
        with open("{pasta}/passos.json", "w", encoding="utf-8") as f:
            _g2json.dump(g2_passos, f, ensure_ascii=False, indent=1)
    # [pasta dos quadros, início, último quadro], ou vazio fora da gravação.
    g2_grava = []
    def g2_quadro():
        # Chamada pelo motor umas 20 vezes por segundo; guarda até 8 quadros por segundo.
        import time
        agora = time.time()
        if g2_grava and agora - g2_grava[2] >= 0.12:
            g2_grava[2] = agora
            with open("%s/%06d.png" % (g2_grava[0], int((agora - g2_grava[1]) * 1000)), "wb") as f:
                f.write(renpy.screenshot_to_bytes((960, 540)))
    config.periodic_callbacks.append(g2_quadro)
    def g2_gravar(nome):
        import os, time
        os.makedirs("{pasta}/quadros/" + nome, exist_ok=True)
        g2_grava[:] = ["{pasta}/quadros/" + nome, time.time(), 0]
    def g2_fim():
        fala = renpy.get_widget("say", "what")
        return bool(fala) and "fim-da-cena" in "".join(str(t) for t in fala.text)
label g2_fim_da_cena:
    "fim-da-cena"
    jump g2_fim_da_cena
'''
SUITE = '''
testsuite zz_g2_capturas:
    enabled False
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 8
            _preferences.text_cps = 0
            _preferences.transitions = {transicoes}
            persistent.vida_movimento = {movimento}
            persistent.texto_maior = {maior}
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ chosen_job, player_name = "saude", "Ana"
'''


def roteiro(nomes, pasta, op):
    hora = 19 if "--noite" in op else 15
    texto = COMUM.format(hora=hora, pasta=pasta.as_posix())
    suite = SUITE.format(transicoes=0 if "--sem-transicao" in op else 2, movimento="--parado" not in op, maior="--maior" in op)
    for nome in nomes:
        preparo, chamada, respostas = CENAS[nome]
        texto += f"label g2_{nome}:\n" + "".join(f"    {p}\n" for p in preparo) + f"    call {chamada}\n    jump g2_fim_da_cena\n"
        anima = "--anima" in op
        suite += f'    testcase t_{nome}:\n        run Jump("g2_{nome}")\n        pause {0.1 if anima else 0.8}\n' + (f"        $ g2_gravar({nome!r})\n" if anima else "") + f'        $ g2_site = 0\n        $ g2_r = {list(respostas)!r}\n'
        # A linguagem de teste não tem laço com corpo variável: os passos vão escritos um a um.
        for n in range(1, 46):
            suite += (f'        if eval not g2_fim():\n            pause {0.2 if "--sem-transicao" in op else 2.4 if anima else 1.6}\n            $ hud_avisos_limpar()\n' + ("" if anima else f'            $ g2_foto("{nome}-{n:02d}")\n')
                      +
                      '            if screen "choice":\n                $ g2_op = g2_r.pop(0) if g2_r and type(g2_r[0]) is int else 0\n'
                      + "".join(f'                if eval g2_op == {k} and renpy.get_screen("choice"):\n                    click id "choice_opcao_{k}"\n' for k in range(3))
                      + '            elif screen "copa_site":\n'
                      # O botão de publicar fica fora da área visível: na segunda volta a revisão já conta como publicada.
                      '                if eval g2_site > 0:\n                    $ copa_alterar("formato", "comparacao_curta")\n                    $ copa_publicar(2, "teste")\n'
                      '                click id "copa_resolver"\n                $ g2_site += 1\n'
                      '            elif screen "favor_folha":\n'
                      '                $ g2_v = g2_r.pop(0) if g2_r and type(g2_r[0]) is not int else False\n'
                      '                if eval g2_v is False:\n                    click id "favor_voltar"\n'
                      '                else:\n                    run Return(g2_v)\n'
                      '            else:\n                keysym "K_RETURN"\n            pause 0.15\n')
        if anima:
            suite += "        $ g2_grava[:] = []\n"
    return texto + suite


def montar(pasta):
    """Junta os quadros de cada cena num webp. Fica fora do jogo, para não prender a janela."""
    for quadros in sorted(pasta.glob("quadros/*")):
        nomes = sorted(quadros.glob("*.png"))
        tempos = [int(n.stem) for n in nomes]
        imagens = [Image.open(n).convert("RGB") for n in nomes]
        if imagens:
            imagens[0].save(pasta / f"{quadros.name}.webp", save_all=True, append_images=imagens[1:], loop=0, quality=62, method=3,
                            duration=[min(300, max(40, b - a)) for a, b in zip(tempos, tempos[1:])] + [400])
        shutil.rmtree(quadros)


def main():
    op = [a for a in sys.argv[2:] if a.startswith("--")]
    nomes = [a for a in sys.argv[2:] if not a.startswith("--")] or list(CENAS)
    pasta = Path(sys.argv[1]).resolve()
    if "--montar" in op:
        return montar(pasta)
    pasta.mkdir(parents=True, exist_ok=True)
    TESTE.write_text(roteiro(nomes, pasta, op), encoding="utf-8", newline="\n")
    try:
        with open(pasta / "jogo.log", "w", encoding="utf-8") as log:
            r = subprocess.run([f"{SDK}/lib/py3-windows-x86_64/python.exe", f"{SDK}/renpy.py", str(RAIZ), "test", "zz_g2_capturas",
                                "--savedir", str(pasta / "saves")], env=dict(os.environ, RENPY_HIGHDPI="1"), stdout=log, stderr=subprocess.STDOUT, timeout=1500)
    finally:
        TESTE.unlink(missing_ok=True)
        TESTE.with_suffix(".rpyc").unlink(missing_ok=True)
    print("saída", r.returncode, len(list(pasta.glob("*.png"))), "fotos em", pasta)


if __name__ == "__main__":
    main()
