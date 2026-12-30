# Reações acima dos personagens · família A final

**Recomendo 112 px no modo normal e 130 px com Texto maior.** O contorno marfim reforçado separa o desenho do cenário. A pausa ganhou um balão pequeno. A tensão passou a ser indicada por três riscos descendentes, levemente curvos, com pontas afiladas e alturas diferentes. Na cena de Bia, leio apreensão e já não vejo o zigue-zague de uma pane elétrica. É uma avaliação visual, sem teste com jogadores.

[Ver os nove sinais a 112 e 130 px](A-final.png) · [Antes e depois nas oito cenas](antes-e-A.png) · [Comparar os dois tamanhos](tamanhos.png) · [Imagens com o diálogo](cenas-final.jpg)

**Duas opções de frequência.** “Só os essenciais” deixa 28 momentos. “Um pouco mais” acrescenta 13, chegando a 41. Começaria com os 28. Na segunda opção, o pato que acha erros ganha uma lâmpada, por exemplo. Nenhum extra entra em confidência séria, pedido de desculpas, conversa com paciente ou mensagem do celular. Os totais são oportunidades de roteiro em caminhos diferentes.

A cena de Bia permite comparar [o rosto atual](recortes-final/06_startup_tensao_ampliado_antes.png), [os traços a 112](recortes-final/06_startup_tensao_ampliado.png) e [os traços a 130](recortes-final/06_startup_tensao_ampliado_130.png). Os três arquivos ampliam o mesmo recorte em 2× para inspeção. Para julgar o tamanho durante o jogo, use a [imagem de 1920 × 1080 com Texto maior](cenas-final/06_startup_tensao_A130.png) a 100%.

Proposta para aprovação em HTML. Nenhuma alteração no jogo. Leitura em 30/12/2026, base local `70583849404226c2c75f7781ec255184253e0bfa`, versão 1.8.2. Despacho e sessão confirmados pelo Orca como GPT-6.3-Astra High. Arte gerada no image_gen integrado do Codex por descrições genéricas, sem anexos. [Descrições usadas](prompts.json). A primeira versão curva lembrava ondas sonoras. A final usa o segundo desenho de tensão. Separação das peças, tratamento do canal alfa, filete e recortes locais com Pillow e SciPy. Nenhum repositório externo ou peso de modelo consultado.

## O que eu faria primeiro

1. **Retirar os rostos e as repetições.** Ganho alto, pouco trabalho na lista de falas. Dos 88 momentos, manter o sentido de 17, substituir o sinal de 10 e tirar 61. No celular, tirar os três sinais sobre os retratos na apresentação. O sorriso escrito por Emily fica na mensagem. O coração que identifica namoro com Joice é outra função e continua.
2. **Usar as poses que já existem.** Dez sugestões na [prancha de expressões](poses-leitura.png). Conferir a troca no momento da fala, preservando roupa, cadeira, objetos e lado da tela. Um nome positivo pode reutilizar a arte antiga. Por isso a sugestão para Robert é `base_positive`, não o apelido `positive` que aponta para a mão no queixo. No caso 80, só antecipar a expressão séria se for possível fazê-lo em “Espera” sem editar a fala.
3. **Trocar a arte após escolher uma família.** Trabalho moderado. Conferir as duas escalas e a posição junto da frente de encaixe. A silhueta de A muda com cada ideia. B é uma alternativa com contraste mais regular. No refeitório o ponto de interrogação de B se destaca melhor, mas os círculos repetidos parecem controles da interface.
4. **Incluir uma única reação nova no conjunto essencial** em `game/story/rota_corporativo/co_16b_incidente.rpy:140`. Se a equipe conduz a contenção, Kauã troca a senha e a lista continua descendo. O rabisco aparece na contradição e sai quando ele entende o que houve. Não antecipar a resposta na atividade.

Não vale a pena desenhar novos rostos, criar um símbolo por emoção, animar o cenário junto ou disparar sinais pela pontuação. Cortaria o brilho de prêmio, a chama de urgência, o sopro confundido com vento, os zês de sono e a caneta minúscula. A lista de músicas de Antônio aparece numa conversa, sem música tocando ali que peça nota musical.

## O que contei

[Mapa das decisões](mapa.json) em ordem de origem. Itens 1 a 88 vêm de `game/data/emotes_cenas.json`, 89 a 91 de `game/scripts/mechanics/chat_screen.rpy:18–45` e `game/data/chat_roteiros.rpy:16,25,27`. O item 92 é a inclusão proposta. A linha é a da fala no arquivo lido. A referência preserva o endereço original. “Manter” preserva a ideia com o desenho novo. “Trocar” muda o significado ou retira o rosto de uma composição. Proposta nula significa retirar o sinal no conjunto essencial. A contagem é de oportunidades no roteiro, incluindo escolhas incompatíveis. Uma partida encontra apenas parte delas.

| Grupo | Hoje | Manter | Trocar | Tirar | Incluir | Depois |
|---|---:|---:|---:|---:|---:|---:|
| Saúde | 26 | 3 | 1 | 22 | 0 | 4 |
| Startup | 22 | 5 | 6 | 11 | 0 | 11 |
| Corporativo | 24 | 5 | 3 | 16 | 1 | 9 |
| Compartilhado | 16 | 4 | 0 | 12 | 0 | 4 |
| Celular | 3 | 0 | 0 | 3 | 0 | 0 |
| Total | 91 | 17 | 10 | 64 | 1 | 28 |

Há 22 ocorrências de rosto nas cenas e uma no celular. Três dos 15 desenhos mostram uma segunda pessoa, contando a composição de confusão. Os outros 12 são sinais. [Ver os quinze a 112 e 56 px](atuais.png) · [Avaliação individual, com área visível e uso](atuais.json).

- **Rostos** incluem riso e preocupação. A confusão acrescenta uma interrogação a um rosto. Os detalhes de rubor, suor e sobrancelha se perdem primeiro quando o jogo encolhe.
- **Sinais** incluem surpresa, dúvida, reflexão, ideia, alegria, constrangimento, frustração, alívio, afeto, lembrança com caneta, cansaço e determinação. Os mais diretos são a interrogação, a exclamação e a lâmpada. O coração é claro, mas pode criar uma expectativa de romance. Reservá-lo para um brinde coletivo.

Conferi o texto de todos os registros, falas vizinhas, mudanças de pose e condições. A expressão no mapa é a pedida pelo roteiro. Joice depende do lugar e da roupa. Joana usa neutral ou retorno_neutral. Na chamada da médica, o desvio anterior pode deixar o telão sério. No brinde de Jorge a pose continua séria, pois o sorriso na linha 105 pertence à escolha do wiki. Não percorri todas as combinações em partida.

A fala de deploy está em `game/story/act5_implementacao/scene_20_deploy_final.rpy:224`. A lista ainda cita 226. O motor compara arquivo e texto sem as marcas de formatação, conforme `game/scripts/mechanics/reacoes_visuais.rpy:317–330`. O número antigo sozinho não prova falha de exibição.

## Como comparar na página

O [mapa](mapa.json) tem 92 linhas. Filtrar por `nivel = essencial` para a primeira opção e por `essencial` ou `extra` para a segunda. O campo `simbolo` traz a arte a exibir após o filtro. Nas 13 alternativas, `proposta_extra` e `motivo_extra` explicam a opção mais frequente. `acao`, `proposta` e `motivo` continuam descrevendo a escolha essencial. As 51 linhas com nível nulo ficam sem ícone nas duas opções.

| Grupo | Só os essenciais | Extras | Um pouco mais |
|---|---:|---:|---:|
| Saúde | 4 | 3 | 7 |
| Startup | 11 | 3 | 14 |
| Corporativo | 9 | 3 | 12 |
| Compartilhado | 4 | 4 | 8 |
| Celular | 0 | 0 | 0 |
| Total | 28 | 13 | 41 |

[Índice das cenas](cenas.json) · [Índice dos símbolos](familias.json) · [Comparação leve](tamanhos.jpg)

- Em cada cena, `antes`, `A_112` e `A_130` são os PNGs completos em 1920 × 1080. `A` aponta para a referência de 112 px. `texto_maior` informa a configuração utilizada. Os campos `recomendado`, `recorte_recomendado` e `ampliado_recomendado` seguem o tamanho sugerido para aquela tela.
- `recorte` e `recorte_130` mostram antes e depois lado a lado. `tamanhos` traz o trio atual, 112 e 130, nessa ordem. Cada parte tem 448 × 408 pixels originais. `ampliado_antes`, `ampliado` e `ampliado_130` mostram a cabeça e o sinal em 896 × 816, sem cortar a testa ou o queixo.
- Em cada símbolo, `A` aponta para o PNG final na pasta `A-final`. A prancha [A final](A-final.png) põe 112 à esquerda e 130 à direita em cada célula. As chaves `A_inicial` e `B` preservam a revisão anterior. A prancha antiga `familias.png` e os painéis antigos `comparacao.jpg` e `recortes.png` não são a versão final.

**Traço e contraste.** Linha marrom escura, marfim externo, textura de papel e sombra interna curta. Terracota na exclamação, verde acinzentado na pergunta, âmbar na lâmpada e azul na gota. A forma diferencia todos os sinais mesmo sem cor. O filete adicional mede 8 pixels no arquivo de 512, 10 no balão e no rabisco. Nos novos traços de tensão o filete inteiro tem 17 pixels. Na tela isso dá cerca de 4 pixels claros em torno dos traços. A nuvem vazia indica pensamento. O balão com pontos indica pausa na conversa.

| Forma | Leitura em voz | Essenciais | Extras | Área visível a 112 | A 130 |
|---|---|---:|---:|---:|---:|
| ! | Surpresa | 4 | 4 | 36 × 78 | 42 × 90 |
| ? | Pergunta em aberto | 4 | 2 | 56 × 78 | 64 × 90 |
| Balão com três pontos | Pausa | 2 | 1 | 82 × 62 | 94 × 71 |
| Nuvem vazia | Pensando | 3 | 1 | 89 × 88 | 103 × 102 |
| Lâmpada | Ideia | 2 | 3 | 84 × 90 | 98 × 105 |
| Rabisco | Confusão | 3 | 1 | 82 × 76 | 95 × 89 |
| Gota | Sem graça | 6 | 1 | 52 × 76 | 60 × 90 |
| Riscos descendentes | Tensão | 3 | 0 | 32 × 72 | 38 × 83 |
| Coração | Carinho | 1 | 0 | 76 × 68 | 88 × 80 |

A leitura opcional pode combinar nome e sentido, como “Bia, tensão”, apenas uma vez por fala. A forma distingue todos os sinais mesmo sem cor. Manter a preferência de desligar emotes. Preservar a entrada atual de 0,18 s, escala de 85% a 100% e opacidade crescente, com 1,30 s de permanência e saída de 0,25 s. Sem salto, rotação ou repetição. Com movimento ou transições desligados, mostrar a forma final parada por até 1,73 s. Avançar corta o efeito. As capturas demonstram a forma parada. Voz e animação propostas não foram testadas.

## O que vi no motor

Ren’Py 8.5.3.26051504, Python 3.12.7, Windows. Oito cenas em cópia isolada sem saves do jogador, com entrada direta nas falas, quatro em cada preferência de texto. Movimento e transições desligados. O motor recalculou a posição nos dois tamanhos. A caixa de 130 tem 16% a mais em cada dimensão e ocupa cerca de 35% mais área. Isso favorece leitura no Texto maior. No modo normal, a lâmpada e a nuvem já estão claras a 112. Evitaria ampliar tudo sem considerar a preferência de leitura.

1. Mateus, Saúde, normal. O balão mantém os três pontos unidos contra o caixilho claro. A 130 se aproxima do tamanho do rosto.
2. Robert, Saúde, Texto maior. A exclamação de 130 se destaca do quadro e equilibra a fala maior.
3. César, Saúde, normal. A interrogação atravessa uma luminária. O filete e a linha marrom mantêm o contorno legível.
4. Davi e Otávio, Startup, normal. As voltas claras do rabisco ficam separadas da parede escura mesmo a 112.
5. Davi, Startup, Texto maior. A gota maior ainda deixa espaço antes do cabelo e do pendente.
6. Bia, Startup, Texto maior. Os três traços sem quinas permanecem separados do cabelo nas duas escalas. A 130 as pontas ficam mais fáceis de distinguir.
7. Kauã, Corporativo, normal. A lâmpada de 112 se destaca da janela. A maior ocupa mais da moldura e chama atenção demais para a piada.
8. Kauã, Corporativo, Texto maior. A nuvem fica ao lado do cabelo nos dois tamanhos. É a única amostra com uma falha no limite de posição, detalhada abaixo.

As amostras 2 e 4 usam a sala de reuniões e o escritório à noite para testar contraste. O relógio de teste continua às 15h. As imagens mostram a leitura das cenas, sem comprovar o percurso pelo mapa ou o horário do enredo. Não testei web, celular físico ou pessoas reais.

**Verificação.** Os oito casos dirigidos passaram nas 24 verificações de reação e presença da caixa. A inspeção visual ainda encontrou duas capturas sem sinal em 130 px. Refiz somente César e Bia, reiniciando a tela da reação antes da captura, com seis verificações aprovadas. Comparei o desenho de cada um dos 16 sinais finais com os pixels das capturas. Nenhum cobriu o rosto ou a interface. Nos recortes, a única diferença ficou na região do desenho. Nos dois PNGs completos refeitos também variou o botão Voltar no rodapé, em x 689–742 e y 1059–1075.

**Encaixe ainda pendente.** A medição de posição foi registrada à parte. Passaram 14 das 16 caixas. Em `game/story/intermissoes/corporativo/s04.rpy:174`, a base de Kauã ficou em 212 para limite de 192,2 a 112 px e em 230 para limite de 203,0 a 130 px. A margem superior mínima em `game/scripts/mechanics/reacoes_visuais.rpy:235` empurra a base além do limite vertical de `game/tests/reacoes_visuais.rpy:129–139` em ambas as escalas. É o mesmo caso da primeira revisão. Revalidar com a frente de encaixe. [Medições do motor](medidas.jsonl).

## Se houver aprovação

Os nove arquivos finais são PNG RGBA de 512 × 512. As medidas em JSON usam alfa de pelo menos 128. Hoje a caixa no jogo mede 112 px. Preservar a âncora proporcional em (256, 488) no arquivo de 512. No celular o desenho atual usa 56 px. Em `game/scripts/mechanics/reacoes_visuais.rpy:157,369`, a divisão fixa por 256 dobraria o tamanho se os novos PNGs fossem simplesmente copiados. A prova usou 112/512 e 130/512 com a mesma proporção de âncora. Ajustar a escala nos dois usos ou fornecer versões de execução de 256. Calcular também a caixa e a posição com o tamanho ativo. Conferir também os glifos de reserva para que não reapareçam carinhas.

Os três pontos da folha de releitura pertencem ao documento. O coração do namoro pertence ao chat. Nenhum deles é uma reação acima da cabeça. [Usos exclusivos dos testes](usos_de_teste.json) lista 15 chamadas diretas, inclusive as negativas, e duas injeções de registro fora da contagem editorial. Em caso de aprovação, adaptar as expectativas de `game/tests/reacoes_visuais.rpy`, `emotes_curadoria_20261115.rpy`, `r28_personagens_capturas.rpy`, `dispositivos.rpy` e `dispositivos_capturas.rpy`. Preservar a cobertura de desligamento, avanço, câmera, carga e retorno. Revalidar também a origem editorial em `tools/curadoria_emotes_20261115.json` antes de regerar qualquer lista.

Para a página, usar os caminhos relativos indicados em `familias.json` e `cenas.json`. Os caminhos de roteiro em `mapa.json` são relativos à raiz do jogo. Nenhum arquivo da cópia temporária do SDK faz parte da entrega.
