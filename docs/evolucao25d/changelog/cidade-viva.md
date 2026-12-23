# Cidade viva: inventário e changelog

Branch `cidade-viva`, criada de `evolucao25d-final` em `fcbe0cea`. As linhas citadas valem para esse commit;
as aberturas de cena foram lidas também em `total-wt` (`e9d5a527`, com mudanças ainda não commitadas).

## O que já existia

| O quê | Onde | Situação |
|---|---|---|
| Trajeto no mapa do tempo livre: marcador, tela do transporte, relógio, som | `im_deslocar`, `im_trajeto_telas`, `screen im_transicao` | funciona; duas artes por meio e período, então repete logo |
| Primeira viagem até o trabalho | `im_viagem_inicial` em `scene_2`, `st_01`, `co_01` | funciona |
| Volta para casa no fim do tempo livre | `im_ir_para_casa` | funciona |
| Painel da fachada na primeira chegada de cada período | `cenario_chegada`, `cenario_endereco` | 12 lugares, dia e noite; os prédios não têm ninguém |
| Ônibus | `transicao_onibus*`, `onibus_dia_azul`, `onibus_noite_vermelho`, `transito_*`, `onibus_tarde/noite` com a cidade correndo na janela, ponto da manhã | bom, com passageiros por dentro; a rua fica vazia |
| Metrô | `transicao_metro`, `metro_dia_plataforma`, `metro_noite_vagao` | só no mapa; plataforma e vagão da noite vazios; nenhuma cena da história usa |
| A pé | `transicao_calcada*`, `transicao_campus*` | quase vazios; fora de Botafogo e Laranjeiras aparece só o mapa |
| Dentro dos prédios | `transicao_elevador*` (saguão da torre), `transicao_escada*` (casarão) | vazios; o Instituto e o prédio da equipe não têm corredor |
| Chuva | `transito_noite`, cidade da janela do ônibus, café da esquina, casa de Joice | nenhuma fachada nem calçada com chuva |

## Onde a cidade falta

1. Fachadas sem gente, sem carro e sem chuva, sempre do mesmo ângulo frontal.
2. Metrô ausente da história, embora ligue a casa à torre (o texto da `co_16b` cita "o metrô cheio").
3. A ida ao campus passa por uma via expressa que nunca aparece.
4. O Centro não tem rua: a rota corporativa só mostra a torre.
5. As semanas abrem com um cartão de dia sobre a sala de trabalho. O jogador nunca é visto chegando depois da
   primeira semana.
6. Entre a rua e a sala não há corredor nem elevador, a não ser no mapa.

## Onde a cena começa do nada

As falas de contexto e a volta ao trabalho depois do tempo livre (`im_voltar_ao_trabalho`) já estão sendo corrigidas
pelo integrador em texto. Esta lista traz só o que pede imagem. Prioridade A: o jogador muda de lugar e isso não é visto.

| Rota | Entrada | Hoje | Passagem proposta | Prior. |
|---|---|---|---|---|
| Saúde | `scene_5` → `scene_6` | chega ao escritório e já está na sala das médicas | praça do campus de manhã, fachada e corredor do Instituto, com Emily citada | A |
| Saúde | `scene_10` (qui., sem. 3) | corte para a bancada | trajeto pela ponte e fachada do prédio | A |
| Saúde | `scene_14`, `scene_16`, `scene_19`, `scene_20` | cartão do dia sobre a sala | o cartão usa a fachada da manhã, sem clique a mais | A |
| Saúde | `scene_15` | bolo e salgados comprados sem sair da sala | calçada da tarde, só na opção de sair | B |
| Saúde | `scene_18_2` | "chega cedo", já na sala | fachada da manhã | B |
| Saúde | `scene_21` | ônibus, fachada e sala | corredor do Instituto entre a fachada e a sala | B |
| Startup | `st_04`, `st_09`, `st_13`, `st_15` a `st_18` | cartão do dia sobre a sala | o cartão usa a fachada do casarão | A |
| Startup | `st_07` | "sobe a rua até o ponto" | calçada da noite | A |
| Startup | `st_14` | já no terraço | fachada da noite e escada | B |
| Startup | `st_18` | ônibus e, em seguida, auditório | Aceleradora com a fila do credenciamento | A |
| Corporativo | `co_04`, `co_09`, `co_13`, `co_15` a `co_17` | cartão do dia sobre a sala | o cartão usa a fachada da torre | A |
| Corporativo | `co_05` | já na sala de reuniões | elevador | B |
| Corporativo | `co_10` | já no refeitório | elevador | B |
| Corporativo | `co_16b` | "saiu cedo para escapar do metrô cheio" | boca do metrô de manhã | A |
| Corporativo | `co_18` | 23h30, já no andar | fachada da noite | A |
| Três rotas | volta ao trabalho no tempo livre | texto sobre a tela anterior | fachada do trabalho na hora da volta | A |
| Três rotas | casa nas semanas 1 a 3 | sempre `transito_noite` | alternar com metrô (torre), ponte (campus) e calçada | B |

Regras para inserir: uma passagem por mudança de lugar, no máximo dois cliques, sem repetir figura em cenas seguidas,
e nenhuma nas trocas de sala que o texto já resolve. Chuva só onde a história diz que chove.

## O que entrou na fase 1

- **Componente central** em `game/scripts/mechanics/cidade_viva.rpy`:
  - `call cidade_trajeto(de, para, fala=None, chegada=None, chuva=False)`: caminho e fachada de destino. O meio sai
    do mapa; do terceiro trajeto igual em diante mostra só uma das duas telas.
  - `$ cidade_mostrar(tipo, lugar)`: um plano só, para a cena escrever a própria narração.
  - Não mexe em relógio, energia nem tempo livre.
- **Planos** em `game/data/cidade_viva.rpy`, com horário, bairro, som e narração de cada um. Entre os que servem,
  entra o visto há mais tempo.
- **Movimento** em `game/ui/styles/cidade_viva.rpy`: câmera, balanço do veículo, chuva em duas distâncias e uma pessoa
  de costas que cruza perto da câmera na abertura. Tudo para com "Movimento: não" ou com as transições desligadas.
- **Mapa do tempo livre**: `im_preparar_variante` passou a escolher também entre os planos novos, agora para todos os
  meios. As duas artes antigas de ônibus e metrô continuam vindo primeiro.
- **Arte**: 45 planos (24 MB) em `game/images/cidade/`: metrô 5, ônibus e trânsito 8, a pé 7, fachadas 21, interiores 4.
  Prompts em `docs/evolucao25d/prompts/cidade-viva.json`, montados por `tools/arte/montar_cidade_viva.py`;
  `tools/cenarios/cidade_viva.py` leva o resultado para o jogo.

Nenhuma cena chama o componente ainda: as chamadas entram na fase 2, pela tabela acima. O que já muda para o jogador é a
variedade nas telas do mapa.

Arquivos compartilhados alterados: `game/logic/intermissao.rpy` (só `im_preparar_variante`) e
`tools/build_full_catalog.py` (a pasta `cidade` conta como cenário).

## Verificação da fase 1

- Lint limpo.
- `cidade_viva`: 7 testes (arte, som e fala de todo plano; caminho e fachada para casa e trabalho das três rotas em
  toda hora; repetição; salvar, carregar e voltar, com e sem movimento; relógio e energia intactos).
- `fachadas_transporte` (144) e `fachadas_progresso` (55) passaram depois da mudança em `im_preparar_variante`. O ajuste
  final de quem cruza a câmera veio depois delas e foi coberto por `cidade_viva` e por fotos.
- `tools.audio.test_bindings` (6) e `tools.test_full_catalog` (32) passaram com a arte completa.
- As 47 imagens geradas foram olhadas uma a uma, e os 45 planos foram fotografados no jogo com a narração.

Não verificado: autopiloto e save antigo de verdade (ficam para a fase 2, quando as cenas mudarem), som ouvido por
alguém, texto maior com as narrações novas, tradução para o inglês, versão web e revisão independente.

## Lições

- Figurante de rosto visível bem onde a frase diz "você" passa pelo protagonista. A narração precisa dizer que é outra
  pessoa, ou não apontar para ela.
- Quem cruza perto da câmera só funciona de costas, em tamanho moderado e uma vez. Com rosto parecia personagem;
  maior e mais escuro, tapava a cena, porque a caixa de fala esconde o corpo e sobra a cabeça.
- Objeto transparente (guarda-chuva de plástico) sobre magenta sai rosado no recorte.
- Figuras lado a lado se encostam na projeção das colunas: separar por componentes conectados.
- O teste de "todo trajeto tem plano em toda hora" achou a falta de um ônibus noturno sem chuva, que as fotos não mostravam.
