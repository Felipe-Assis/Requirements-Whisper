# Changelog da correção dos cenários

- Branch: `cenarios-correcao`, criada de `4798c5c9` (`evolucao-total`) em 23/12/2026.
- Mais novo no topo. Um commit não contém o próprio SHA: a linha mais nova diz "este commit".

## Entradas

| Data e hora (-03) | SHA | O quê | Arquivos compartilhados tocados | Pendências |
|---|---|---|---|---|
| 2026-12-24 | este commit | apaga o celular da mesa na ilustração da abertura (`t1`): na cena ele está no criado-mudo | nenhum | nenhuma |
| 2026-12-24 | `99ff2728` | catálogo e guia refeitos depois da segunda junção | catálogo e guia gerados: refaça depois da junção | nenhuma |
| 2026-12-24 | `5794206e` | tira o sol e as sombras de folha de seis fachadas da cidade viva à noite e na chuva (M3, B4, B5) | `game/images/cidade` | nenhuma |
| 2026-12-24 | `5c1e9b50` | ilustração da abertura (`t1`) e fundo da mesa à noite (`quarto_noite_mesa`) refeitos no quarto novo; bloco, garrafa e lembranças do quarto deitados, com sombra e folga medida (B2) | `favores_mundo.rpy` (`FAVORES_QUARTO_SLOTS` com altura do objeto deitado), `interiores_exploracao.rpy` (o quarto usa `INTERIOR_EXPLORACAO_APOIO`; saiu `INTERIOR_EXPLORACAO_POS`) | nenhuma |
| 2026-12-24 | `c930eb81` | junção de `evolucao-total` (`21925764`) com o quarto da manhã novo | os cinco arquivos em conflito foram resolvidos à mão | nenhuma |
| 2026-12-23 | `086c9bc9`, `0d318780` | catálogo, guia, aprendizados e testes que citavam as posições antigas | catálogo e guia gerados: refaça depois da junção | nenhuma |
| 2026-12-23 21:25 | `87719063` | a base de cada objeto fica dentro do tampo, longe da borda, em todas as variantes do fundo; `tools/test_tampos.py` mede a folga | `favores_joice_trio.rpy` (`giro` em `trio_objeto`), `planos_g2.rpy`, `favores_mundo.rpy`, `arte_objetos.rpy`, `interiores_integracao.rpy` | nenhuma |
| 2026-12-23 | `2f311566` | sombra de contato em todo objeto colado, objetos da feira separados do fundo, noites próprias, bolo, recepção, mesa da cozinha e mesinha do casarão refeitos | `favores_mundo.rpy` (imagens noturnas), `cenas_saude.rpy`, `cenario_frente.rpy`, `gerar_codex.py` | nenhuma |

## Como posicionar um objeto novo

1. Se o fundo é novo, marque o contorno do tampo em `TAMPOS` e liste as variantes em `VARIANTES` (`tools/test_tampos.py`).
2. Registre o recorte em `OBJETOS_APOIO` (`game/data/objetos_apoio.rpy`) e desenhe com `objeto_apoiado`.
3. Rode `python tools/test_tampos.py`: ele lista a folga de cada objeto e a exigida (15 px, ou menos em tampo raso).
