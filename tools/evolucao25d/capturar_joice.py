"""Fotografa a abertura, os encontros, o favor de computador e a visita de Joice aos projetos, uma foto por fala, menu ou tela.

  python tools/evolucao25d/capturar_joice.py <pasta> [--texto-maior] [--sem-transicoes] [--anima] [cena ...]

Usa o motor de capturar_g1.py. Abre a janela do jogo.
"""

import capturar_g1 as base
from capturar_g1 import favor, feito

MURAL, CAFE, CASA = "campus_sala", "favor_cafe_esquina", "favor_joice_mesa"
F = "versoes_joice"
novas = [dict(id="abertura", chamar="rw_abertura_joice_visual", semana=1, poi="joice_campus", hora=7, conhecida=False,
              antes="joice_intro_vista = False")]
for i, primeira in enumerate(("Parar de salvar", "Aumentar a imagem", "Copiar a pasta")):
    novas.append(dict(favor(F, "preparar", 4, MURAL, (15, 19, 11)[i], escolhas=[primeira]), id="versoes-preparar-%d" % (i + 1)))
for i, primeira in enumerate(("Restaurar um desenho", "Confiar no aviso", "Contar os arquivos")):
    novas.append(dict(favor(F, "retorno", 5, CAFE, (15, 19, 11)[i], antes=feito(F, recuperar="historico"), escolhas=[primeira]),
                      id="versoes-retorno-%d" % (i + 1)))
for i, nota in enumerate(("Ombro solto", "Ajustes", "Versão 9")):
    novas.append(dict(favor(F, "continuidade", 6, CASA, (15, 19, 11)[i], antes=feito(F, recuperar="historico", conferir="restaurar", acesso=True),
                            escolhas=[nota], rota=("saude", "startup", "corporativo")[i]), id="versoes-casa-%d" % (i + 1)))
for rota, hora, casos in (("startup", 21, (["conta de ensaio", "Segurar a ajuda"], ["que já está aberta", "Apontar a última"], ["nome escondido", "está gostando"])),
                          ("saude", 21, ([],)), ("corporativo", 15, ([],)), ("corporativo", 18, ([],))):
    for i, escolhas in enumerate(casos):
        novas.append(dict(id="projeto-%s-%d%s" % (rota, i + 1, "-noite" if hora == 18 else ""), chamar="joice_projeto_" + rota, semana=6,
                          poi=MURAL, hora=hora, rota=rota, escolhas=escolhas,
                          antes="im_local = ''; joice_projetos = {}"))  # fora do tempo livre, e cada caso como primeira visita
semana4 = next(c for c in base.CENAS if c["id"] == "joice-4")
base.CENAS += novas + [
    dict(semana4, id="abraco", escolhas=["Admitir que hoje", "Aceitar um abraço"]),
    dict(semana4, id="abraco-dia", hora=15, escolhas=["Admitir que hoje", "Aceitar um abraço"]),
] + [dict(next(c for c in base.CENAS if c["id"] == "joice-6"), id="escrivaninha-%d" % h, hora=h) for h in (9, 15, 19)]

if __name__ == "__main__":
    base.main()
