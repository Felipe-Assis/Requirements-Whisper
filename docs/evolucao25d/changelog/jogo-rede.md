# Registro da branch jogo-rede

Base: `10ebfbe6` (evolucao25d-final). O mais novo fica no topo.

Data e hora | SHA | o que entrou | arquivos compartilhados tocados | pendências
---|---|---|---|---
2026-12-23 13:46 -03 | `f8945a9e` | minijogo "Feche a saída": três salas em tempo real e no passo a passo, convite no fim da semana 7, retorno pelo Laboratório didático, registro e conquista extras, pose preocupada de Rafa, cinco sons | ver abaixo | ver "Não verificado"

## Arquivos compartilhados

- `intermissao_fluxo.rpy`: `im_ponto_parada(7)` chama o convite uma vez, antes do resumo da semana.
- `cenarios_novos.rpy` (dados e lógica): ação `laboratorio_rede`; depois do convite, o laboratório fica aberto até 22 h. A aula didática continua até 18 h.
- `audio_local.rpy`: `rw_audio_activity` aceita o nome de uma música; o jogo usa "servidores".
- `conquistas_consulta.rpy` e `hud_faixa.rpy`: conquista extra pode ter ícone próprio.
- `audio_local.json`, `rostos.json`, `emotes_cabecas.json`: entradas novas. O `default` de `npc_roommate` em `emotes_cabecas.json` é uma média e mudou na terceira casa: ao juntar com a pose acordado, rode `python tools/emotes_cabecas.py` em vez de resolver à mão.
- `tests/intermissoes.rpy`: a contagem dos extras ignora `rede_*`; o caso da semana 7 marca o convite como já visto.
- `tests/autopiloto.rpy`: joga no passo a passo; no modo `ultima`, recusa.

## Desempenho no desktop

Janela de 1920x1080 lógicos, RTX 5070 Ti, gl2, com outras duas partidas de teste abertas na mesma máquina. Quatro
rodadas de 6 s por situação (`test rede_capturas`).

Situação | quadros por segundo | intervalo p95 | maior intervalo | desenho médio
---|---|---|---|---
sala 1, uso normal | 80 a 96 | 14 a 18 ms | 40 a 85 ms | 3,3 a 3,9 ms
17 ou 18 invasores (o jogo usa no máximo 5) | 56 a 100 | 14 a 34 ms | 63 a 112 ms | 3,3 a 4,9 ms

O tempo da arena não depende do quadro: um intervalo longo vale no máximo 40 ms de jogo. As peças são imagens
prontas (`tools/rede/sprites.py`), nada é desenhado com Canvas.

## Não verificado

- Web: nenhuma medida. O navegador roda o Python em outra velocidade e sem threads, e aqui não há build web. Por isso, na web o passo a passo aparece primeiro na escolha.
- Computador fraco, celular e toque de verdade. O toque usa o mesmo caminho do mouse, que só foi testado por código.
- Sons: conferidos por arquivo e volume; ninguém ouviu.
- Partida em tempo real por uma pessoa. As três salas foram fechadas por um jogador simulado.
- `hud_faixa` falhou uma vez ("restart_interaction was called 100 times", ao abrir a Mochila) e passou inteira na repetição, sem mudança no código dela. Causa não encontrada.
- O piloto automático fechou as nove partidas (três rotas, três modos). `corporativo-ultima` caiu uma vez dentro da `librenpython.dll` (0xC0000005) e terminou nas duas repetições. Nesse modo o piloto recusa o minijogo. Causa não encontrada.
- Tradução para inglês: textos marcados com `_()`, sem tradução escrita.

## Aprendizados

- Dentro de uma tela chamada com `use`, `SetScreenVariable` muda a tela de fora. O botão do cartão não respondia; o certo é `SetLocalVariable`.
- `Return(valor)` em `run`, nos testes, descarta o valor. Para encerrar a interação, mostre uma tela com `timer` e `Return`, e chame `renpy.restart_interaction()`.
- `assert eval` avalia a expressão duas vezes: não ponha nela uma chamada que muda o estado.
- Cada mudança que precisa de save ou rollback termina a interação com `renpy.end_interaction`. O mundo em movimento fica fora do save e é refeito a partir do estado.
