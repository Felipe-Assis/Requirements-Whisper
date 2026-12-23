# Changelog de `ext-favores`

Lote 1 do plano de Joice e dos seis colegas: favores de Guto, Danilo e Bento, cada um com Joice.
Base: `evolucao25d-final` em `fcbe0cea`. Mais novo no topo; um commit não contém o próprio SHA.

| Quando (-03) | SHA | O que mudou | Compartilhados |
|---|---|---|---|
| 2026-12-23 16:49 | `913466bd` | revisão pedida pelo dono: quem joga conduz as 9 etapas, com motivo para estar ali, nome nas falas e perguntas a responder; Joice volta a coadjuvante | `game/data/audio_voice_cues.json` |
| 2026-12-23 15:55 | `942af7bb` | a cobertura consolidada passa a ler os percursos `saude-H` e `corporativo-I` e trata `favor_joice_mesa` como lugar condicional | `game/tests/revisao_percursos.rpy` |
| 2026-12-23 15:14 | `82a4fc7a` | a revisão dos percursos joga os três favores e também `versoes_joice`, que faltava antes deste lote; os testes esperam o piloto parar | `game/tests/revisao_percursos.rpy` |
| 2026-12-23 13:52 | `d7103839` | plano novo da calçada, com Pingo de perto; painéis, enquadramentos, foco do teclado no gesto de Guto e piso padrão para a corrida dos Joões | `game/data/audio_local.json`, `audio_voice_cues.json` |
| 2026-12-23 | `beb207a8` | os três favores: 9 etapas, imagens, sons, fichas e testes | a lista abaixo |

## Favores

| Favor | Semanas | Lugares | Gesto | Lembrança |
|---|---|---|---|---|
| `conta_sopa`, "A conta que não fecha" (Guto) | 4, 5 e 6 | cozinha da república | quebrar a planilha: três papéis na célula do pão | lápis |
| `camisas`, "Dois camisas 10" (Danilo) | 4, 5 e 6 | ateliê do Mercado e abrigo do Aterro | chamar os Joões e ver quem atende | etiqueta A0 |
| `plaquinha`, "A plaquinha do Pingo" (Bento) | 4, 5 e 6 | sala e entrada do Centro Pontes | nenhum | plaquinha de teste |

Os favores passam de 16 para 19 e a grade de símbolos, de 18 para 21 lugares (7 por 3). As decisões ficam só nas escolhas do
favor: não entram em `aprendizagem`, nos registros nem no final. O gesto de Guto tem ajuda sob demanda, funciona no teclado e
pode ser deixado para Guto terminar.

Quem joga não aparece na arte. Cada etapa abre dizendo por que a pessoa está ali e tem de dois a cinco menus de resposta a perguntas,
listados nas fichas. As respostas de conversa ficam só nas escolhas do favor.

## Arquivos compartilhados

Só acréscimos, salvo os números de quantidade e as linhas citadas.

- Dados: `game/data/favores.rpy`, `favores_historias.rpy`, `favores_mundo.rpy`, `rostos.json`, `emotes_cabecas.json`, `audio_local.json`, `audio_voice_cues.json`.
- Código: `game/logic/audio_local.rpy`, `game/scripts/mechanics/hud_faixa.rpy`.
- Testes: `game/tests/favores.rpy`, `favores_historias.rpy`, `favores_campanha.rpy`, `audio_favores.rpy`, `revisao_percursos.rpy`; `tools/test_favores.py`.
- Guias e fichas: `docs/guia/audio.md`, `docs/guia/mecanicas.md`, `docs/roteiros/README.md`, `docs/roteiros/favores/README.md`, `docs/jogo-atual.md`.

`emotes_cabecas.json` foi gerado de novo pela ferramenta: a medida padrão de `favor_guto` mudou um pouco, porque é a mediana das poses.

## Conferência

Depois da revisão das falas: lint, testes Python, `favores_joice_trio` (61 casos, com um por etapa que exige ao menos duas
perguntas e aprendizagem e registros intactos), `favores`, `favores_historias`, `favores_historias_fluxo`, `favores_integracao`,
`audio_favores_percursos`, `convivencia` e a campanha `J` nas três rotas. As cenas foram fotografadas e olhadas de novo; a deixa
"Pode perguntar" de Guto entrou depois das fotos. `revisao_percursos` não rodou de novo. A base trouxe depois só testes e documentos.

Na primeira entrega:

- Lint limpo e os testes Python de `tools/`.
- Suítes: `favores_joice_trio` (52 casos: decisões, gestos, teclado, salvar, carregar e desfazer, sem transições e texto maior),
  `favores`, `favores_historias`, `favores_historias_fluxo`, `favores_integracao`, `audio_favores_percursos`, `versoes_joice`,
  `cgs`, `rostos_vivos`, `planos_g2`, `convivencia`, `audio_local` e `revisao_percursos`.
- As demais suítes rodaram sobre `80b1ce68`; a base avançou depois só em testes e na abertura de saves antigos (`52d16feb`), e sobre ela
  rodaram o lint, os testes Python, `favores_joice_trio`, `rostos_vivos` e `revisao_percursos`.
- `favores_campanha` só com o conjunto novo, `J`, até o epílogo nas três rotas: os três favores concluídos com as três etapas.
- As 18 cenas foram fotografadas e olhadas, de tarde e à noite. Depois dos últimos ajustes de enquadramento, só as cenas mudadas.

`cobertura_consolidada` já falhava na base, por `versoes_joice` e `favor_joice_mesa`. Na versão final de `revisao_percursos`, os 20 casos
passaram numa rodada e o consolidado, depois do último acerto, sobre os arquivos dessa mesma rodada.

Ficou sem verificar: os conjuntos `A` a `I` da campanha e o piloto automático das rotas; saves gravados em versões anteriores,
abertos de verdade nesta; o som de ouvido; a junção com `ext-celular`.

## Para a junção

- **`ext-celular` declara as mesmas imagens e ilustrações**, em `characters.rpy` e `cgs.rpy`; aqui elas estão em
  `game/data/favores_joice_trio.rpy`. Os arquivos de arte são iguais e os nomes também. Fica uma das duas declarações.
  O `momento` de cada ilustração usa os mesmos labels nos dois lados.
- `rostos.json`, `emotes_cabecas.json`, `audio_local.json` e `audio_voice_cues.json`: unir as entradas; depois rodar
  `tools/emotes_cabecas.py` e `tools/linhas_citadas.py --corrige`.
- Quantidade de favores: se outro lote somar mais um, acertar `game/tests/favores.rpy`, `tools/test_favores.py` e a grade.
- `build_game_guide.py --check` e `build_story_docs.py --check` já acusavam páginas desatualizadas antes deste lote. As três
  fichas novas têm o índice em dia; as outras não foram tocadas.

## Aprendizados

- Favor com duas personagens em cena vira conversa entre elas. Conferir, etapa por etapa, por que quem joga está ali, quem pergunta
  a ela e o que ela decide.
- Menu sem legenda some com a caixa de fala. Pôr a pergunta do personagem dentro do `menu`.

- Objeto que anda com o fundo na câmera 2.5D (`CAM25_NO_FUNDO`) precisa ser desenhado numa imagem do tamanho da tela. Solto, ele
  sai do lugar: a panela apareceu flutuando. Use `trio_objeto`.
- Pessoa baixa ou bicho no chão some atrás da caixa de fala no plano aberto. O plano próximo resolve sem mexer na escala.
- Em tabela de tela, `xsize` corta a folga entre colunas ("Mercado260"); `min_width` com `spacing` não.
- O piloto dos favores continua ligado depois da última fala e entra na história seguinte. Desligar no label, antes da fala final.
- Função guardada no `store` dentro de um teste quebra o save; use função declarada em `init python`.
- `tools/cenarios/fusoes.py` só reconhece saída por `hide` literal ou pelos cortes que ele lista.
- Suíte `enabled False` roda quando chamada pelo nome, como `favores_historias_fluxo`; foi ela que achou a corrida sem piso.
- `python -X utf8` faz três testes de `test_catalogo_extras_manifest` falharem ao ler a saída do git. Rodar sem a opção.
