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

## Quarto da manhã igual ao da noite

- `bg/planos/quarto_manha`, `quarto_manha_limpo` e `frente/quarto_manha_meio` foram refeitos com a disposição e o ângulo de `quarto_noite_base`.
  Três candidatas no gerador; ficou a que melhor encaixa nos móveis da noite. Prompts em `docs/evolucao25d/prompts/quarto-v2.json`.
- O quarto anterior ficou como `bg quarto_manha_cabeceira`, com as camadas dele, para uso futuro. Nenhuma cena o usa hoje.
- O primeiro plano (prateleira e cabideiro) saiu da manhã: cobria o mural e a escrivaninha. A câmera ainda separa cama e criado-mudo do fundo.
- Manhã e noite usam as mesmas posições: notebook (`notebook_fechado_quarto.webp`, com sombra), celular em pé e aceso, mural, lembranças, bloco, garrafa e notebook aberto.
  Saíram `QUARTO_OBJETOS_NOITE`, `QUARTO_MANHA_SLOTS` e `quarto_de_manha()`.
- Bloco e garrafa em "Objetos desta sala" ficam inteiros sobre a mesa, de dia e de noite; antes passavam da borda.
- Posições do ângulo alternativo, em 1920x1080: celular 180x230 em (153, 420); notebook `notebook_fechado_mesa_manha.webp` 172x36 em (1250, 454);
  mural (526, 142) e lista (522, 170); notebook aberto (1335, 481, 0.17); bloco (1170, 422, 0.65); garrafa (1405, 394, 0.65).
- Lembranças de mesa: canto da escrivaninha, criado-mudo e colcha. Antes, duas caíam sobre o notebook. A lâmpada da `st_14` ficou menor, inteira sobre o tampo.
- `tools/arte/gerar_codex.py` chama o Codex com `-m gpt-6.2-sol`. O log não informa a versão do modelo de imagem.
- Conhecido: as lembranças e os objetos do quarto são desenhados na tela e não acompanham a câmera 2.5D; já era assim.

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
