# Revisão da frente 1F, emotes sem rosto

30/12/2026 · revisão independente de `main...HEAD` em `evo/1f` (1352bf50) · claude-opus-5-6, esforço high

## Veredito: entra com ajustes

Os nove sinais funcionam e a tela está boa em quase tudo. Dos 92 momentos, 81 ficam como estão, 10 trocam de desenho e 1 perde só a leitura em voz. Antes de aplicar o mapa, resolva os itens 1 a 4. Nenhum momento sai.

## Achados

### 1. Alto: a nuvem cobre a testa e um olho da Dra. Michelle (momento 73)

- **Onde:** `intermissoes/saude/s04.rpy`, pose `doutora_1 retorno`, nos dois tamanhos de sinal.
- **Por quê:** `emotes_cabecas.json` não tem medida para essa pose. O jogo usa o padrão da doutora, que põe o topo da cabeça em 14% da imagem. O real é 1,5%.
- **Já existia:** a conta da posição antiga cai no mesmo lugar. Mas reprova o aceite de tela, e a branch do Encaixe ainda não corrigiu.
- **Ajuste (Encaixe):** medir as poses `retorno`, `retorno_thinking` e `retorno_positive`. `tools/emotes_cabecas.py` só lê imagens de `characters/` e os figurinos de Rafa. Há 90 poses sem medida própria; 24 delas, em 7 personagens, diferem do padrão o bastante para deslocar o sinal. Dos 89 momentos de cena, só o 73 chega ao rosto.
- **Teste que falta:** a suíte nova usa a mesma medida do jogo, então passa mesmo com a medida errada. Basta exigir medida própria para toda pose usada no mapa.
- Prova: `folha-cobre-sinal-e-nuvem-no-rosto.png`, à direita.

### 2. Médio: a folha do documento esconde mais da metade da nuvem de Tainá (momento 16)

- **Onde:** `vn_reacao_taina_rele`, chamado em `st_11_inspecao.rpy`. A folha (`vn_folha`) fica por cima dos sinais e não entra na lista de obstáculos.
- A posição antiga também ficava em parte atrás da folha. Os momentos 4 e 22, com a mesma folha, estão livres.
- **Ajuste:** incluir `vn_folha` nos obstáculos de `reacoes_visuais.rpy`. O sinal passa a tentar o outro lado. Confira na tela, porque a plaquinha de releitura fica à direita dela.
- Prova: mesma imagem, à esquerda.

### 3. Médio: o aplicador pode gravar pela metade se a segunda gravação falhar

- `emotes.json` é gravado antes de `emotes_cenas.json`. Simulei a falha no segundo: o primeiro já estava trocado, e os 15 nomes usados nas cenas não existiam mais no catálogo. Nesse estado os sinais somem sem erro na tela.
- Rodar de novo conserta.
- **Ajuste:** gravar os dois em arquivos temporários e só então trocar.

### 4. Médio: a 1C já mudou 77 falas, e o mapa não acompanha

- Conferi contra a `evo/1c` em d71202ca. O aplicador recusa e não grava nada, como deve.
- **Ajuste:** atualizar `texto` no `mapa.json` pelos ids. A lista pronta está em `provas/rev-1f/textos-1c.json`. Refaça se a 1C mudar mais falas.
- Com esses textos e as trocas abaixo, o aplicador passou numa cópia da 1C: 89 cenas, 3 encaixes no chat, nove sinais.
- Seis dos nove trechos fixos de `game/tests/evo_emotes.rpy` também deixam de existir: exclamação, interrogação, gota, tensão, lâmpada e coração. Precisam do texto novo.

### 5. Baixo: a leitura em voz diz só a palavra solta

- O texto lido fica “Pausa: Mateus: Um dia comum…”. “Pausa” e “Tensão” podem soar como aviso do jogo, e não como reação de alguém.
- **Sugestão:** “Faz uma pausa” e “Fica sob tensão”.
- A palavra vem antes da fala, uma vez, e os momentos sem `ler` ficam mudos.

### 6. Baixo: mensagens do aplicador

- Se a 1C criar um momento, ele só diz “89 falas únicas, 90 entradas”, sem apontar qual.
- Se um arquivo mudar de lugar, para com um erro bruto do Python no primeiro caso. Nos dois não grava nada.

### 7. Baixo: “tensão” é o sinal mais fraco no fundo claro

Os traços finos se misturam com vigas e janelas do bandejão de dia. Dá para ver, mas um contorno mais grosso ajudaria.

### 8. Baixo, só por leitura do código: inglês

O sinal é achado pelo texto exato em português. Fala traduzida não casaria, e o sinal não apareceria. O índice já era assim antes da 1F. Não testei no jogo.

## Trocas de sinal

Lista para aplicar: `rev-1f-trocas.json`. Todas ficam sem leitura em voz, porque a fala já conta a reação.

| # | Quem | De | Para | Motivo |
|---|---|---|---|---|
| 22 | Ingrid | reticências | lâmpada | Entende de quem é a decisão e relaxa. A plaquinha ao lado já mostra três pontos. |
| 32 | Helena | gota | interrogação | Convida a turma a perguntar. Não está sem graça. |
| 33 | Nara | reticências | lâmpada | Achou a frase que soa como ela. A pausa apaga o alívio. |
| 43 | Lorena | reticências | exclamação | Despedida alegre para o grupo. |
| 63 | Ingrid | interrogação | reticências | Ela corta o item sem dúvida nenhuma. |
| 65 | César | pensamento | exclamação | Chega animado, acenando. |
| 80 | Lucas | tensão | exclamação | O sinal nasce em “Que bom!”, com ele sorrindo, e entrega a virada antes da hora. |
| 86 | César | lâmpada | exclamação | Achou um bug, como Lorena no 45. |
| 87 | César | gota | exclamação | Brinca com risos. “Sem graça” contradiz. |
| 89 | Emily, no celular | reticências | exclamação | Três pontos ao lado do retrato parecem “está digitando”. |

No **41**, a lâmpada fica, mas sem leitura: “Ideia” não descreve o defeito que Joice achou na costura.

Depois das trocas, o sinal mais usado aparece 17 vezes nas cenas. O limite do teste é 22. A troca 22 pede ajuste no `encaixe-testes.patch`, que espera reticências para `co_qualidade`.

**Carinho:** o único coração (23) é do brinde de Jorge à equipe. Não sugere romance, nem nas cenas de Joice.

**Confidência, desculpa e paciente:** 26, 28, 61, 72 e 75 usam reticências sem leitura. Ficou discreto.

## Tela

- Vi as 44 capturas da entrega e as imagens de antes e depois. Nenhuma cobre rosto, corta na borda ou encosta no relógio.
- Elas mostram só 17 das 89 falas e nenhuma com a câmera aproximada. Por isso rodei os 89 momentos de cena com a câmera ligada: todos aparecem, inteiros e fora do relógio. Os únicos problemas foram o 73 e o 16.
- No celular, os três sinais cabem ao lado do retrato e não cobrem o rosto. Usei os valores do mapa, porque o encaixe da 1C ainda não existe.

## Movimento desligado

Rodei 30 dos 89 momentos sem movimento. Todos aparecem parados e no lugar, e a câmera não se mexe.

## Aplicador: 13 casos em cópia isolada

- **Recusa sem gravar nada:** fala ausente, duplicada, dividida ou com argumento extra; falante trocado; momento a mais ou a menos; arquivo mudado de lugar.
- Conferir não grava. Aplicar duas vezes dá o mesmo resultado.
- A única gravação pela metade é a do item 3.

## Limites desta revisão

- A leitura em voz foi conferida pelo texto que o Ren'Py monta, sem ouvir o áudio.
- Os momentos foram encenados um a um, com a montagem de cada cena, e não jogando as rotas do início ao fim. Em intermissões o fundo pode diferir.
- Não repeti as suítes da 1F.
- Nas folhas `89-momentos-*.png`, os quadros 4, 16 e 22 estão vazios: eles estão em `celular-e-folhas.png`.
- Nada mudou no produto. Provas em `provas/rev-1f/`.
