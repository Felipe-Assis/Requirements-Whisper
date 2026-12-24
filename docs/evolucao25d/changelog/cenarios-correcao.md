# Changelog da correção dos cenários

- Branch: `cenarios-correcao`, criada de `4798c5c9` (`evolucao-total`) em 23/12/2026.
- Mais novo no topo. Um commit não contém o próprio SHA: a linha mais nova diz "este commit".

## Entradas

| Data e hora (-03) | SHA | O quê | Arquivos compartilhados tocados | Pendências |
|---|---|---|---|---|
| 2026-12-23 | este commit | catálogo, guia, aprendizados e testes que citavam as posições antigas | catálogo e guia gerados: refaça depois da junção | nenhuma |
| 2026-12-23 21:25 | `87719063` | a base de cada objeto fica dentro do tampo, longe da borda, em todas as variantes do fundo; `tools/test_tampos.py` mede a folga | `favores_joice_trio.rpy` (`giro` em `trio_objeto`), `planos_g2.rpy`, `favores_mundo.rpy`, `arte_objetos.rpy`, `interiores_integracao.rpy` | a mesa e os presentes do quarto do jogador são de outra branch |
| 2026-12-23 | `2f311566` | sombra de contato em todo objeto colado, objetos da feira separados do fundo, noites próprias, bolo, recepção, mesa da cozinha e mesinha do casarão refeitos | `favores_mundo.rpy` (imagens noturnas), `cenas_saude.rpy`, `cenario_frente.rpy`, `gerar_codex.py` | as seis imagens da cidade viva (M3, B4, B5) esperam a sessão dona em `cidade-viva-corrigidas` |

## Como posicionar um objeto novo

1. Se o fundo é novo, marque o contorno do tampo em `TAMPOS` e liste as variantes em `VARIANTES` (`tools/test_tampos.py`).
2. Registre o recorte em `OBJETOS_APOIO` (`game/data/objetos_apoio.rpy`) e desenhe com `objeto_apoiado`.
3. Rode `python tools/test_tampos.py`: ele lista a folga de cada objeto e a exigida (15 px, ou menos em tampo raso).
