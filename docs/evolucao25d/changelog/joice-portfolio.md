# Changelog da página de Joice

- Branch: `joice-portfolio`, criada de `fb84b92c` (`evolucao25d-final`) em 23/12/2026.
- Mais novo no topo. Um commit não contém o próprio SHA: a linha mais nova diz "este commit" e recebe o SHA no seguinte.
- Roteiro, regras dos jogos e fontes: [21-pagina-joice.md](../../roteiros/favores/21-pagina-joice.md).

## Entradas

| Data e hora (-03) | SHA | O que entrou | Arquivos compartilhados tocados e o quê | Pendências |
|---|---|---|---|---|
| 23/12/2026 16:35 | este commit | SHA da entrega neste changelog | Nenhum | Nenhuma |
| 23/12/2026 16:30 | `d232d3e5` | Favor "Uma página para os desenhos": sete encontros, ateliê de pintura, bilhetes, painel, robô com o desafio opcional de Caio, página dos desenhos, cinco conquistas e perguntas ao jogador em todo encontro | `favores.rpy`, `favores_historias.rpy`, `favores_mundo.rpy` (dados e lógica), `rostos.json` e `emotes_cabecas.json`: entradas do favor e das poses novas. `audio_local.rpy`, `hud_faixa.rpy`, `interiores_exploracao.rpy`, `mechanics/joice.rpy`, `story/joice.rpy`: som, faixa do topo, planos e o acesso à página. Contagens e listas nos testes de favores, campanha, histórias, áudio, intermissões e autopiloto. `recortar.py`, `audio.md`, `mecanicas.md`, README dos favores e uma linha em `joice.md` | Ver "Não verificado" |

## Medição da pintura

Projeto mínimo com o motor do ateliê, renderizador gl2, janela maximizada (quadro de 2880x1620). Números com outros jogos
abertos na mesma máquina, ou seja, no pior caso.

| Medida | Três outros jogos abertos | Dois outros jogos abertos |
|---|---|---|
| Quadro enquanto pinta (média) | 16,8 ms | 23,6 ms |
| Pior quadro | 20,8 ms | 200,6 ms, uma vez |
| Um ponto do pincel (maior média entre os desenhos) | 13,3 ms | 17,4 ms |
| Balde (maior média) | 27,7 ms | 33,7 ms |
| Abrir um desenho | até 21 ms | até 22 ms |
| Desfazer um gesto | não medido | 71 a 149 ms |
| Repintar 65 gestos do zero, só ao carregar um save | 1,16 s | 1,41 s |

A primeira medição saiu com a imagem errada: o shader não recebia as coordenadas e o papel ficava de uma cor só. Os tempos
dela valem para o cálculo da pintura, não para a imagem. A segunda já mostra o desenho certo. A primeira também levou a
guardar uma cópia a cada dez gestos, porque desfazer repintava tudo.

## Não verificado

- Pintura com o jogo sozinho na máquina e em placa de vídeo fraca. Depois de limitar as cópias de desfazer a cinco, a medição não foi repetida.
- Versão web, celular e leitor de tela de verdade. O teclado, o texto maior e o jogo sem transições foram testados.
- Pagamento é sempre simulado; nada foi ligado a um serviço real.
- A matriz de campanha rodou inteira só para o conjunto do favor novo (J) nas três rotas. A rodada com todos os conjuntos parou no limite de tempo, ainda na rota saúde.
- Junção com os commits que entraram em `evolucao25d-final` depois de `fb84b92c`.

## Aprendizados

- Shader próprio com `mesh = True` precisa declarar `a_tex_coord` e passar `v_tex_coord` no vértice. Sem isso não há erro
  nenhum: só uma cor chapada. Olhar a imagem da medição, e não só o tempo.
- Quando um relatório de testes tem uma regra que nenhum caso exercita, a regra solta passa. No robô, "atende com
  educação" vencia porque o truque pedia a arte, já trancada por outra regra. A conferência de todas as combinações, em
  `tools/test_pagina_joice.py`, achou isso.
- `favor_estado(...)["etapas"]` é uma lista; o dicionário fica em `favores_dados`.
- `renpy.call_screen()` devolve o valor e não preenche `_return`; só o comando `call screen` preenche.
- `Function(...)` que devolve algo diferente de `None` encerra a interação e fecha a tela. Função de botão não devolve nada; há teste disso.
- Com `renpy.retain_after_load`, carregar um save recomeça o label sem os argumentos. Label no caminho de uma tela assim não pode ter parâmetro obrigatório.
