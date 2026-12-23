# Changelog de `joice-jogador`

O jogador participa das cenas de Joice: visitas aos projetos, favor da peça, encontros semanais e contatos pelo celular.
Base: `evolucao25d-final` em `52d16feb`, com `ext-celular` em `7c6cd5d8`. Um commit não contém o próprio SHA.

## Escolhas novas

As respostas mudam só a fala seguinte. Nenhuma mexe em registros, aprendizagem, amizade ou final.

| Cena | Pergunta para o jogador |
|---|---|
| Visita, Saúde | por que não basta trocar o nome; quem mais aparece na recepção |
| Visita, Corporativo | o que vir escrito no lugar de "Resolvido"; quem diz que ficou bom |
| Peça, evento | falar primeiro ou mostrar a peça |
| Peça, relato | o que saber primeiro |
| Peça, retorno | o que viu de longe (quem foi); se gosta logo do que termina (quem não foi) |
| Peça, continuidade | Nina: qual dobra puxa menos |
| Semana 1 | uma coisa pequena do dia |
| Semana 6 | a música antes de ir |
| Semana 7 | onde passaria uma tarde inteira |
| Conversa sobre o estágio | o que dá frio na barriga; o que achou mais difícil |
| Celular `sa_s3`, `sa_s5`, `st_s3`, `st_s4`, `co_s2`, `co_s3`, `co_s4`, `co_s5` | uma por contato |

A visita da Startup já tinha duas escolhas; ganhou só a frase que diz que o recado foi repassado.

## Falas existentes ajustadas

A regra é só acrescentar. Estas mudaram porque a revisão apontou contradição, ou para chamar o jogador pelo nome:

- Convite do Corporativo: "Desce?" virou convite para voltar ao Centro, com o metrô narrado e 30 minutos no relógio.
- Abertura da prova da peça: Nina é apresentada e veste uma versão de teste estampada, que é o vestido do desenho dela.
  A revisão pedia tirar a peça da cadeira, mas a roupa de Nina não é a peça amarela; a cadeira ficou.
- Semana 5 em casa: Joice se ajeita no sofá, em vez de puxar a cadeira.
- Fecho da visita da Saúde e do relato da peça.
- Falas que viraram pergunta ou resposta de menu em `sa_s5`, `co_s4` e nas visitas da Saúde e do Corporativo.
- `co_s2` toca depois do menu de Jorge em `co_04`, e não no meio da conversa.

## Para a junção

- O convite do Corporativo supõe que o tempo livre da semana 6 deixou você em casa. Se `intermissao_fluxo.rpy` passar a deixar
  você na torre, troque a opção "Voltar ao Centro para um café", a frase do metrô e os 30 minutos em `joice_projetos.rpy`.
- `ext-favores` pode ter mexido em `game/tests/evolucao_favores_01_05.rpy`: aqui só mudaram os casos `concurso_*`.

## Arquivos compartilhados

- `audio_voice_cues.json`, `audio_sfx_cues.json`, `emotes_cenas.json`: números de linha, por `tools/linhas_citadas.py --corrige`.
- `game/story/rota_corporativo/co_04_preparacao.rpy`: a posição de um `call`.
- Testes: `joice_projetos`, `joice_celular`, `evolucao_favores_01_05`, `preparacao_visual_cgs`, `cgs_favores_reuso`, `g1_planos`.

## Conferência

- Cenas e textos em `3841f548`. Lint limpo e 734 testes Python.
- No jogo: `joice`, `joice_projetos`, `joice_celular`, `joice_percurso`, `evolucao_favores_01_05`, `favores`, `favores_historias` e `_fluxo`,
  `g1_planos`, `preparacao_visual_cgs`, `cgs`.
- Autopiloto nas três rotas (primeira opção e sorteio 2): epílogo, 8 de 8 registros, sem erro nem arte ausente. O sorteio do
  Corporativo caiu uma vez com violação de acesso do processo (-1073741819), sem relatório; repetido com a mesma semente, passou.
- Capturas olhadas: visitas da Saúde e do Corporativo, favor da peça, semanas 1, 2, 4, 5 e 6, e os contatos do celular.

## O que ficou sem verificar

- Saves antigos gravados no meio destas cenas.
- Leitura visual das escolhas novas com texto maior; a suíte só confirma que funcionam.
- Tradução para o inglês das falas novas.

## Aprendizados

- A janela de uma ilustração aceita no máximo 4 falas (`tools/test_cgs.py`): ponha a escolha antes de `cg_mostrar`.
- Compare a proposta de texto com o desenho. A revisão, feita só pelo roteiro, dizia que Nina vestia a peça amarela.
