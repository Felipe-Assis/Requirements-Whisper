# Changelog das telas viradas para quem as usa

Branch `telas-corrigidas`, criada de `evolucao25d-final` em `fb84b92c`. Artes em `21891297`.

## O que mudou

| Arte | Antes | Agora |
|---|---|---|
| `evolucao/interiores/saude_atendimento_dia` e `_noite` | monitor e teclado para o lado do paciente | costas do monitor para nós e teclado do lado da cadeira da médica |
| `cgs/s6` | notebook com a tela para o jogador | tampa para nós, tela para as doutoras e Emily |
| `st_estudante/sentada` | tela do celular para o jogador | verso do celular, no tom da pose `thinking` |
| `planos/startup_janela_meio`, `_tarde_meio` e `_noite_meio` | tela do celular no suporte para o jogador | verso do celular, com a luz de cada horário |
| `planos/startup_chegada_meio`, `startup_mesa_tarde_meio` e `startup_mesa_noite_meio` | notebook da mesa do coworking com a tela para o jogador | tampa para nós, com a luz de cada horário |

- O consultório e a `s6` foram editados com `tools/arte/gerar_codex.py`, e só a área do aparelho entrou na arte original.
  Tablet e celulares foram repintados direto no desenho. Fora dessas áreas os PNG são iguais aos anteriores.
- As oito poses de Ingrid viradas em `21891297` voltaram ao original em `1406990c`: o dono prefere que ela mostre o tablet.
- Quando a cena mostra métricas ou quadro no notebook da mesa (`st_01`, `st_15`, `st_18` e o tempo livre), ele vira para nós:
  o desenho original ficou em `planos/startup_*_notebook_aberto.webp`, ligado pela chave `"aberto"` do plano.
- `cgs/j6_campus`, `cgs/j9_casa` e `cgs/j9_casa_noite` ficaram como estavam, por decisão do dono. `co_16b` está em outra branch.

## Quarto do jogador

- `bg/planos/quarto_manha` e `frente/quarto_manha_meio`: a cabeceira estava no plano da parede esquerda, e a cama corre paralela a ela.
  Agora atravessa a largura da cama, atrás do travesseiro, vista por trás. Só cama e criado-mudo foram trocados, sobre o `quarto_manha_limpo` de antes.
- Notebook fechado da manhã: `evolucao/quarto/notebook_fechado_mesa_manha.webp`, na perspectiva do tampo e com sombra de contato.
  Como ficou mais fino, o clique vale no retângulo inteiro do objeto (`quarto_objetos.rpy`).
- Epílogo: notebook e celular usavam as posições da manhã e flutuavam no quarto da noite. `QUARTO_OBJETOS_NOITE` devolve os recortes e lugares da noite.
- Os planos da noite (`quarto_noite` e `quarto_noite_mesa`) estavam certos. Não há arte de tarde nem de chuva do quarto.
- Passaram no motor: `casa_rua_capturas`, `quarto_interativo`, `quarto_progresso` e `epilogo_vivo`; lint limpo.
- Na junção com `evolucao-total`: a lâmpada da `st_14` no epílogo está em (1745, 572), onde o notebook volta a ficar. Precisa de outro lugar.

## Arquivos compartilhados

A mesa do coworking mexeu em `escritorios_profundidade.rpy`, `planos_startup.rpy` (chave `"aberto"`) e `coworking_tela.rpy`
(desenha o notebook aberto sob o conteúdo). JSON e textos do jogo não mudaram. `rostos.json` e `emotes_cabecas.json` continuam valendo: a área
trocada não encosta nos recortes de olhos e boca.

## Conferido

- No jogo, com o piloto: `im_saude_s3` e `s4_observar_ambulatorio`, `scene_21`, `st_05`, `st_16`, `co_06` e as conversas
  com Ingrid das semanas 2, 3 e 4.
- Mesa do coworking de manhã, de tarde e de noite, com a tampa e com a tela mostrada, num teste temporário; `escritorios_profundidade` passou.
- Lint limpo. Passaram `rostos_vivos`, `cgs`, `emotes_cabecas.py --check` e os testes Python de CGs, figurinos, emotes,
  harmonização, interiores, catálogo e histórias.
- `planos_startup` (limite de posição, linha 14) e `figurinos_expressoes` (espera de 5 s na `st_03`) falham igual com as
  imagens de `fb84b92c`.

## Sem verificar

- No jogo: o plano noturno da janela da startup, visto só na folha de antes e depois.
- Piloto completo das três rotas: não rodou.
- O catálogo (`docs/catalogo/integral-data.js`) guarda o hash das artes antigas. Refazer uma vez, depois da junção.

## Aprendizados

Data | contexto | o que aconteceu | regra prática
---|---|---|---
2026-12-23 | capturas | `saude_capturas` ignorou `RW_SA_CENAS` e fotografou a cena padrão: o `parameter` do teste fica gravado no `.rpyc` | apagar `game/tests/saude_capturas.rpyc` antes de trocar a lista de cenas
2026-12-23 | arte | os dedos que seguram um aparelho pela borda servem para a frente e para o verso | para virar tablet ou celular na mão, repintar só o aparelho; rosto e mãos ficam intactos
