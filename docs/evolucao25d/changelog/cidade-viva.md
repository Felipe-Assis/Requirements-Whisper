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

As cenas passaram a chamar o componente na fase 2, abaixo.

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

## O que entrou na fase 2

Nenhuma fala, cena ou ilustração antiga saiu ou mudou de texto. "Sem clique" quer
dizer que só o fundo mudou, por baixo de uma narração que já existia.

| Rota | Onde | Passagem | Cliques a mais |
|---|---|---|---|
| Saúde | fim da `scene_5` | praça do campus, depois fachada do Instituto | 0 |
| Saúde | início da `scene_6` | corredor do Instituto | 1 |
| Saúde | início da `scene_10` | trajeto de casa ao prédio da equipe | 2 |
| Saúde | `scene_15`, bolo ou docinhos | campus, e volta à sala com Emily no lugar | 0 |
| Saúde | `scene_18`, depois de virar a noite | chegada em casa com chuva (a saída já era com chuva) | 1 |
| Saúde | início da `scene_18_2` | fachada do prédio de manhã | 1 |
| Saúde | `scene_21` | corredor do Instituto entre a fachada e a sala | 1 |
| Startup | início da `st_02` | trajeto de casa ao casarão | 2 |
| Startup | fim da `st_07` | calçada | 0 |
| Startup | início da `st_11` | fachada do casarão à tarde | 1 |
| Startup | início da `st_14` | fachada do casarão à noite, com a música vindo de cima | 1 |
| Startup | `st_18` | Aceleradora, antes do auditório | 1 |
| Corporativo | início da `co_05` | trajeto de casa à torre | 2 |
| Corporativo | início da `co_10` | elevador da torre | 1 |
| Corporativo | início da `co_16b` | entrada do metrô às seis e meia | 1 |
| Corporativo | início da `co_18` | torre à noite | 1 |
| Três | cartão que abre a semana | fachada, corredor ou a sala de sempre, em rodízio | 0 |
| Três | volta ao trabalho no tempo livre | a narração aparece sobre o prédio da equipe | 0 |
| Três | mapa, casa de Joice na semana 5 | planos de chuva, porque a rotina dela é de chuva | 0 |

Ficou de fora: as voltas para casa das semanas 1 a 3, que hoje só rodam em save antigo ou com o tempo livre pulado; e a
escada do casarão na `st_14`, porque só há arte dela de dia. A história principal não fala em chuva, então as fachadas e
calçadas com chuva só aparecem no mapa da semana 5 e na noite virada da `scene_18`.

Componente: entraram `call cidade_passagem(tipo, lugar)` (um plano com a narração pronta), `cidade_mostrar_plano(id)`,
`cidade_cartao(fundo)` e `cidade_chove_no_mapa(desl)`.

Arquivos compartilhados alterados: `game/logic/intermissao.rpy` (`im_preparar_variante`),
`game/scripts/mechanics/intermissao_fluxo.rpy` (volta ao trabalho e parâmetro opcional `plano` no cartão), as 16 cenas da
tabela e os três índices de linhas citadas (`audio_sfx_cues.json`, `audio_voice_cues.json`, `emotes_cenas.json`), só o
número da linha.

## Verificação da fase 2

Base final `6d2dab9b`. As linhas com horário anterior rodaram em `b994f1ae` ou `03758c78`, antes do último rebase.

- Lint sem erro. As duas traduções órfãs são de `scene_3` e `scene_20`, que esta branch não toca.
- Na base final: `cidade_viva` 33/33 (cartão, chuva do mapa, 10 passagens com e sem movimento, compra do bolo),
  `retornos_continuidade` 61/61, `cronologia_semanal` 19/19, fotos 18/18.
- Antes do último rebase: `fachadas_transporte` 144/144, `intermissoes` 47/47, `agenda_semanal` 61, `rotas` 8, `audio_local`,
  `audio_direction`, `audio_saidas`, `audio_cenarios`, `mapa_presenca`, `terraco_diurno`, `seis_pontos_espaciais`,
  `revisao_aprendizagem`, `objetos_uso`, `cidade_compasso`, todos sem falha.
- Saves de antes das passagens (`cidade_save_antigo.rpy`, criados em `4798c5c9`): 7/7. Salvo na primeira fala da cena, a passagem
  aparece uma vez; salvo adiante, nada volta.
- Python: linhas citadas, cronologia, presença do elenco e documentos da história.

Falhas que já existiam sem esta branch, conferidas em `b994f1ae`: `direcao_cena` (3), `fachadas_progresso`
(`retorno_para_casa_sem_custo_extra`) e `tools.audio.test_bindings` (quatro fundos sem vínculo de áudio).

Sem causa provada: em três rodadas o clique em "Pular o tempo livre" se perdeu no teste (uma em `cronologia_semanal`, duas
em `retornos_continuidade`), sempre na tela `im_abertura_cartao`, que não mudou aqui. A base pura passou nas duas rodadas de
comparação; esta branch passou depois, sem mudança no trecho. Se voltar, comece por aí.

Não verificado: partida completa no piloto automático nas três rotas (fica para a bateria do integrador), a chegada com chuva
da `scene_18` e a volta ao trabalho vistas na história, som ouvido por alguém, texto maior, tradução das falas novas,
versão web e revisão independente.

## Lições

- Figurante de rosto visível bem onde a frase diz "você" passa pelo protagonista. A narração precisa dizer que é outra
  pessoa, ou não apontar para ela.
- Quem cruza perto da câmera só funciona de costas, em tamanho moderado e uma vez. Com rosto parecia personagem;
  maior e mais escuro, tapava a cena, porque a caixa de fala esconde o corpo e sobra a cabeça.
- Objeto transparente (guarda-chuva de plástico) sobre magenta sai rosado no recorte.
- Figuras lado a lado se encostam na projeção das colunas: separar por componentes conectados.
- O teste de "todo trajeto tem plano em toda hora" achou a falta de um ônibus noturno sem chuva, que as fotos não mostravam.
- Inserir linha em cena desloca as falas citadas pelos índices de som e emoção, e o lint não avisa. Depois de mexer em
  cena, rode `python tools/linhas_citadas.py --corrige`.
- Passagem no meio de uma cena tira todo mundo da tela: ao voltar, recoloque cada personagem que estava lá. A compra do
  bolo sumia com Lucas, e só a foto de antes e depois mostrou.
- `renpy.showing` devolve `None` quando não há ninguém; compare com `bool(...)`.
- Se a janela abre com Shift pressionado, o motor entra no modo sem placa de vídeo. Nas duas travas de
  `cronologia_semanal` o log parou em "Initializing sw renderer"; dê limite de tempo curto às suítes.
