# H10 — Chavões e localização do texto

O pedido é revisar o português do jogo e das propostas, com jeito do Rio e sem frases de efeito para preencher espaço. “A foto fica” é o exemplo do dono. As decisões também pedem texto fechado antes da gravação. Referências em `docs/evolucao-2026-12-28/votos.md:153`, `docs/evolucao-2026-12-28/decisoes.md:22`, `docs/evolucao-2026-12-28/decisoes.md:24`, `docs/evolucao-2026-12-28/decisoes.md:112` e `docs/evolucao-2026-12-28/decisoes.md:130`.

## 1. Método e contagem

Extração estática de 326 arquivos em `game/story`, `game/data`, `game/logic`, `game/scripts/mechanics`. A varredura em memória usou a forma de fala, narração, transição e ID do extrator em `tools/renpy_text.py:7` e incluiu escolhas simples, literais de `_()`, recados do catálogo e literais com aparência de texto de tela. Os formatos de pergunta, resposta e agradecimento do celular foram verificados em `game/data/chat_roteiros.rpy:7`, `game/data/chat_roteiros.rpy:14`, `game/data/chat_roteiros.rpy:67`, `game/data/chat_roteiros.rpy:198`, `game/data/chat_roteiros.rpy:444`, `game/data/chat_roteiros.rpy:557`, `game/data/chat_roteiros.rpy:662`, `game/data/chat_roteiros.rpy:761`, `game/data/chat_roteiros.rpy:813`. Os sete arquivos `*4.js` e `*5.js` foram lidos à parte, incluindo texto em HTML dentro das funções de renderização. Os números abaixo são do jogo.

A unidade é uma ocorrência de literal no código. Ramos alternativos e repetições entram na conta. Montagens em tempo de execução, trechos de menus avançados e outros formatos fora da extração estática podem escapar. Textos de dados e telas podem incluir resultados de ramos que uma partida específica nunca verá. As rotas seguem o caminho do arquivo ou o contato de rota. “Comum” inclui o material compartilhado e o que não pôde ser atribuído com segurança a uma rota. No chat, a pergunta indicada pelo jogador conta para a rota do contato. Falantes episódicos mantêm os nomes do roteiro. “Tela / dados” e “Chat (sem atribuição)” agrupam literais sem falante resolvido. O mapa de IDs e a direção de voz vêm de `docs/guia/personagens.md:9`, `docs/guia/personagens.md:657`, `docs/personagens.md:5`, `docs/rotas/startup.md:9` e `docs/rotas/corporativo.md:9`.

Os filtros procuraram oposição com “não é” e equivalentes, três segmentos breves, fórmulas fixas, substantivo seguido de verbo de ação, símiles introduzidos por “como”, termos de lição, último literal curto de um label e sinais de registro. “Fecho curto” é aproximação estrutural. “Calque/formalidade” inclui fórmulas correntes que também podem estar bem empregadas. “Pontuação de livro” conta ponto e vírgula, traço ou segmentos de três frases no chat e nas falas marcadas como mensagem. “Cadência repetida” conta alguns moldes recorrentes, como “nem todo … precisa”.

**Contagem por padrão não prova problema.** Um literal pode bater em vários filtros. Leitura no contexto avaliou redundância, voz, canal e o que a frase faz na cena. Por isso também há casos selecionados que escaparam às expressões regulares.

| Rota | Literais | Com pelo menos uma marca | Ocorrências selecionadas |
| --- | --- | --- | --- |
| Saúde | 2767 | 267 | 43 |
| Startup | 2820 | 217 | 19 |
| Corporativo | 2864 | 170 | 13 |
| Comum | 11256 | 335 | 8 |
| Total | 19707 | 989 | 83 |

| Padrão | Saúde | Startup | Corporativo | Comum | Total |
| --- | --- | --- | --- | --- | --- |
| CT · contraste | 15 | 14 | 12 | 12 | 53 |
| TR · trio | 64 | 81 | 70 | 120 | 335 |
| IS · é isso que | 0 | 5 | 1 | 3 | 9 |
| AV · às vezes | 37 | 23 | 14 | 27 | 101 |
| OB · objeto | 3 | 9 | 7 | 19 | 38 |
| SI · silêncio/sala | 11 | 1 | 4 | 6 | 22 |
| MF · metáfora | 9 | 8 | 7 | 21 | 45 |
| LI · lição | 11 | 4 | 5 | 4 | 24 |
| FC · fecho curto | 22 | 10 | 10 | 23 | 65 |
| PT · possível PT-PT | 0 | 0 | 0 | 0 | 0 |
| CF · calque/formalidade | 10 | 1 | 7 | 4 | 22 |
| PR · travessão/reticências | 73 | 29 | 13 | 49 | 164 |
| PC · pontuação de livro no chat | 25 | 34 | 20 | 46 | 125 |
| CR · cadência repetida | 5 | 5 | 5 | 8 | 23 |

<details>
<summary>Contagem por personagem e outros falantes</summary>

As siglas seguem a tabela de padrões. A coluna “Marcados” conta cada literal uma vez.

| Falante | Literais | Marcados | CT | TR | IS | AV | OB | SI | MF | LI | FC | PT | CF | PR | PC | CR |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Narração | 2989 | 211 | 5 | 84 | 1 | 0 | 19 | 13 | 22 | 2 | 24 | 0 | 6 | 31 | 0 | 5 |
| Tela / dados | 8015 | 131 | 4 | 67 | 2 | 2 | 10 | 5 | 8 | 2 | 0 | 0 | 0 | 31 | 0 | 1 |
| Joice | 691 | 67 | 3 | 17 | 0 | 7 | 2 | 0 | 5 | 1 | 4 | 0 | 0 | 3 | 28 | 1 |
| Vinícius | 218 | 33 | 2 | 10 | 2 | 2 | 1 | 0 | 0 | 1 | 1 | 0 | 0 | 11 | 3 | 0 |
| Jorge | 359 | 30 | 5 | 9 | 0 | 2 | 0 | 1 | 1 | 0 | 4 | 0 | 0 | 2 | 8 | 0 |
| Kauã | 308 | 29 | 1 | 9 | 0 | 4 | 2 | 0 | 1 | 1 | 1 | 0 | 0 | 7 | 3 | 0 |
| Lorena | 308 | 26 | 6 | 7 | 2 | 3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 3 | 2 | 2 |
| Dra. Nathalia | 166 | 26 | 2 | 8 | 0 | 7 | 0 | 1 | 1 | 0 | 2 | 0 | 0 | 2 | 4 | 0 |
| Mateus | 140 | 25 | 2 | 8 | 0 | 4 | 0 | 0 | 1 | 0 | 2 | 0 | 0 | 7 | 2 | 0 |
| Emily | 241 | 24 | 1 | 5 | 0 | 8 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 9 | 0 | 0 |
| Valéria | 296 | 23 | 1 | 5 | 0 | 2 | 1 | 0 | 1 | 1 | 3 | 0 | 1 | 0 | 5 | 4 |
| Davi | 286 | 23 | 2 | 9 | 0 | 3 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 5 | 3 | 0 |
| Bia | 151 | 23 | 0 | 3 | 0 | 3 | 1 | 0 | 0 | 1 | 1 | 0 | 0 | 5 | 12 | 0 |
| Otávio | 268 | 21 | 3 | 8 | 0 | 3 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 2 | 4 | 0 |
| Jogador | 1729 | 20 | 0 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 0 | 11 | 3 | 0 | 0 |
| Tainá | 299 | 20 | 1 | 9 | 0 | 4 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 3 | 2 |
| Ingrid | 290 | 20 | 3 | 9 | 0 | 3 | 0 | 0 | 0 | 2 | 2 | 0 | 0 | 0 | 2 | 0 |
| Joseph | 184 | 20 | 1 | 8 | 0 | 2 | 0 | 0 | 0 | 3 | 2 | 0 | 0 | 2 | 2 | 0 |
| Lucas | 107 | 20 | 1 | 2 | 0 | 4 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 5 | 4 | 2 |
| César | 176 | 17 | 0 | 3 | 0 | 2 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 9 | 1 | 0 |
| Guto | 163 | 17 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 4 | 1 |
| Bento | 120 | 13 | 1 | 8 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| Daiana | 121 | 12 | 0 | 4 | 0 | 3 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 7 | 1 | 0 |
| Dra. Michelle | 106 | 12 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 1 | 2 | 0 | 0 | 2 | 2 | 1 |
| Heitor | 77 | 11 | 1 | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 2 | 3 | 0 |
| Danilo Moura | 133 | 10 | 2 | 3 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 2 | 1 | 0 | 0 |
| Rosângela | 168 | 8 | 1 | 4 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 0 |
| Edson | 123 | 8 | 0 | 2 | 1 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| Lia | 73 | 7 | 0 | 5 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| Robert | 110 | 6 | 1 | 2 | 0 | 1 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| Rayane | 41 | 6 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 3 | 0 |
| Iara | 40 | 6 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 2 | 1 |
| Joana | 31 | 6 | 0 | 1 | 0 | 2 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 2 | 0 |
| Helena Duarte | 83 | 5 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 2 | 0 |
| Sônia | 49 | 5 | 0 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 2 | 0 |
| Nara | 44 | 5 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 | 0 |
| Dona Célia | 29 | 5 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 1 | 1 |
| Rafa | 81 | 4 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 |
| Celina | 48 | 4 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| Dona Nair | 47 | 3 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| Sérgio | 42 | 3 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| Tomás Azevedo | 41 | 3 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| Ítalo | 29 | 3 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| Seu Ivo | 26 | 3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| Renato Nakamura | 54 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| Antônio | 48 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| Nina | 43 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Seu Ademar | 29 | 2 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| Dora | 28 | 2 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Neusa | 7 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Aline | 48 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Colega | 6 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Chat (sem atribuição) | 3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| id | 247 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| scrollbars | 45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| style_prefix | 43 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| vscrollbar_unscrollable | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Visitante | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Supervisor da noite | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Aluna | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| drag_name | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Colega da optativa | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Paciente | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bibliotecário | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Estudante | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Atendente | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| hover_color | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| layer | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selected_hover_color | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| blend | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| drag_offscreen | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Pessoa no corredor | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Pessoa no fundo | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selected_color | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

</details>

### O que a leitura confirmou

- **Fato.** Os fechos da Saúde repetem “Aprendizado” e o molde de conclusão geral. A Startup também usa máximas de fim de semana, e o Corporativo transfere o molde à implantação. Exemplos em `game/story/act4_arquitetura/scene_15_aniversario_surpresa.rpy:190`, `game/story/act5_implementacao/scene_18_codificacao_implementacao.rpy:225`, `game/story/rota_startup/st_15_gestao.rpy:308`, `game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy:368`.
- **Fato.** Tainá, Valéria e a narração do Corporativo têm três versões do mesmo fecho sobre anotar. A ficha mais antiga também apontava reações quase iguais na entrevista. As falas atuais da entrevista já distinguem teste na Startup e a pergunta sobre Edson no Corporativo. Referências em `game/story/rota_startup/st_02_reuniao_ciclo.rpy:140`, `game/story/rota_corporativo/co_03_casa_sem1.rpy:84`, `game/story/rota_corporativo/co_12_casa_sem3.rpy:35`, `docs/personagens.md:19`, `game/story/rota_startup/st_05_entrevista.rpy:107`, `game/story/rota_corporativo/co_05_entrevista.rpy:102`.
- **Fato.** O celular já oferece vozes distintas. Bia escreve “pq” e “vc”, Dona Nair escreve por extenso e Lorena usa “oxe”. As aberturas em torno do cargo aproximam vozes que têm ritmos diferentes nas cenas. Exemplos em `game/data/chat_roteiros.rpy:15`, `game/data/chat_roteiros.rpy:22`, `game/data/chat_roteiros.rpy:28`, `game/data/chat_roteiros.rpy:30`, `game/data/chat_roteiros.rpy:31`, `game/data/chat_roteiros.rpy:52`.
- **Fato.** Não achei um exemplo claro de português europeu nos textos atuais ou nas falas propostas que li. A referência a Portugal no registro é sobre a amostra de locução. Também não achei evidência de que uma ocorrência do jogo tenha sido traduzida literalmente do inglês. “Sob controle” e “no fim do dia” sozinhos são expressões correntes. Referências em `docs/evolucao-2026-12-28/decisoes.md:101`, `game/story/act4_arquitetura/scene_16_reuniao_gerenciamento.rpy:64`, `game/story/intermissoes/saude/s02.rpy:98`.
- **Sugestão editorial.** Conferir primeiro os fechos redundantes e as falas que repetem cadência entre personagens. Ler em voz alta por personagem, no canal previsto. Tomar o Rio como situação e ritmo e preservar diferenças já registradas em `docs/personagens.md:5`, `docs/personagens.md:11`, `docs/personagens.md:301`, `docs/personagens.md:331`, `docs/personagens.md:525`.

## 2. Ocorrências do jogo

O texto da tabela é o literal atual, com marcas de Ren’Py e escapes preservados. A coluna de leitura é um juízo editorial. Alta indica efeito forte ou repetido que vale revisar primeiro. Média indica atrito de voz, canal ou redundância mais dependente da cena.

O cruzamento procurou o ID explícito, o literal de fala com arquivo, label e falante compatíveis, ou o literal de `old` para texto traduzível. “Cópia em PT-BR” é um bloco em `game/tl/english` que ainda repete o original. A referência apontada nessa coluna é a da entrada na árvore de inglês. A falta de correspondência é resultado da busca estática. Nesta seleção, 20 ocorrências têm essa cópia e 1 tem ID já escrito no roteiro.

### Alta

| Nº | Arquivo e linha | Quem | Texto atual | Leitura editorial | Inglês / ID |
| --- | --- | --- | --- | --- | --- |
| 1 | `game/story/act5_implementacao/scene_18_codificacao_implementacao.rpy:226` | Narração | `{i}Aplicar teoria na prática transforma desafios em crescimento real.{/i}` | Encerramento que cabe em qualquer curso. “Crescimento real” fica sem ação nem resultado. | Cópia em PT-BR em `game/tl/english/story/act5_implementacao/scene_18_codificacao_implementacao.rpy:192` · sem ID explícito |
| 2 | `game/story/act5_implementacao/scene_18_2_codificacao_final.rpy:167` | Narração | `{i}Você percebe como pequenas melhorias cotidianas levam a grandes resultados no longo prazo.{/i}` | “Pequenas melhorias” e “grandes resultados” formam uma oposição pronta. O texto anuncia progresso em vez de mostrar o que mudou. | Cópia em PT-BR em `game/tl/english/story/act5_implementacao/scene_18_2_codificacao_final.rpy:180` · sem ID explícito |
| 3 | `game/story/act4_arquitetura/scene_15_aniversario_surpresa.rpy:190` | Narração | `{i}Fim da Semana 4\n\nAprendizado: O trabalho em equipe e a diversidade técnica são a base para a inovação e o sucesso. Saber ouvir, colaborar e celebrar juntos faz toda diferença — no software e na vida.{/i}` | Trio de virtudes mais bordão final. A festa já mostrou a relação entre os colegas. | Cópia em PT-BR em `game/tl/english/story/act4_arquitetura/scene_15_aniversario_surpresa.rpy:174` · sem ID explícito |
| 4 | `game/story/act4_arquitetura/scene_16_reuniao_gerenciamento.rpy:196` | Narração | `{i}Você percebe como o gerenciamento não é só tarefa do gerente, mas uma responsabilidade compartilhada. Comunicação, registro e colaboração: essas são as ferramentas de times de alta performance.{/i}` | Fecha a reunião com linguagem de apresentação corporativa e três palavras de ordem. | Cópia em PT-BR em `game/tl/english/story/act4_arquitetura/scene_16_reuniao_gerenciamento.rpy:216` · sem ID explícito |
| 5 | `game/story/act1_descoberta/scene_4_retorno_casa.rpy:108` | Narração | `Aprendizado da semana: Metodologias ágeis não são só um tema de prova. São parte do dia a dia do desenvolvimento de software e fazem toda diferença para a equipe.` | Contraste com prova e fecho “faz toda diferença” parecem fala de curso. | Cópia em PT-BR em `game/tl/english/story/act1_descoberta/scene_4_retorno_casa.rpy:102` · sem ID explícito |
| 6 | `game/story/act3_especificacao/scene_13_retorno_casa_sem3.rpy:85` | Narração | `Fim da Semana 3\n\nAprendizado: A clareza na documentação é o elo entre a teoria da engenharia de software e a eficiência da equipe. Especificar bem hoje é evitar retrabalho e garantir qualidade amanhã.` | A metáfora do elo e os pares alinhados terminam em um lema que serviria para qualquer documento. | Cópia em PT-BR em `game/tl/english/story/act3_especificacao/scene_13_retorno_casa_sem3.rpy:60` · sem ID explícito |
| 7 | `game/story/act5_implementacao/scene_18_2_codificacao_final.rpy:183` | Narração | `{i}Fim da Semana 6\n\nAprendizado: Aplicar o que aprendeu na universidade traz confiança para inovar, resolver problemas e crescer na carreira de verdade.{/i}` | Três benefícios de carreira diluem o que aconteceu naquela semana. | Cópia em PT-BR em `game/tl/english/story/act5_implementacao/scene_18_2_codificacao_final.rpy:198` · sem ID explícito |
| 8 | `game/story/act5_implementacao/scene_19_testes_seguranca.rpy:292` | Narração | `{i}Fim da Semana 7\n\nAprendizado: Testes e segurança são processos contínuos, e a maturidade de um time depende tanto de técnica quanto de cultura de colaboração e transparência.{/i}` | A frase reúne termos abstratos em cadência institucional. Não nomeia um teste nem uma decisão. | Cópia em PT-BR em `game/tl/english/story/act5_implementacao/scene_19_testes_seguranca.rpy:132` · sem ID explícito |
| 9 | `game/story/act5_implementacao/scene_20_deploy_final.rpy:254` | Narração | `{i}O sistema está no ar.\n\nAprendizado: Deploy é muito mais do que apertar um botão — é o resultado de planejamento, testes, comunicação, domínio técnico e espírito de equipe.{/i}` | O molde “muito mais do que” abre uma lista de virtudes, com “espírito de equipe” na posição de aplauso. | Entrada sem correspondência localizada · sem ID explícito |
| 10 | `game/story/act4_arquitetura/scene_17_tarde_estudos_tecnicos.rpy:161` | Narração | `Fim da Semana 5\n\nAprendizado: Gestão de riscos e cronogramas não são só burocracia. Quando bem aplicados, garantem organização, transparência e qualidade no desenvolvimento de software.` | O contra-argumento à burocracia termina em uma lista genérica de benefícios. | Cópia em PT-BR em `game/tl/english/story/act4_arquitetura/scene_17_tarde_estudos_tecnicos.rpy:186` · sem ID explícito |
| 11 | `game/story/act5_implementacao/scene_18_codificacao_implementacao.rpy:225` | Narração | `{i}Fim da Semana 6\n\nAprendizado: Conceitos avançados de programação e atenção à qualidade tornam o desenvolvimento mais eficiente e menos estressante.{/i}` | Conclusão genérica sobre eficiência e estresse. Nenhum resultado da semana entra na frase. | Cópia em PT-BR em `game/tl/english/story/act5_implementacao/scene_18_codificacao_implementacao.rpy:186` · sem ID explícito |
| 12 | `game/story/act2_levantamento/scene_9_retorno_casa_sem2.rpy:79` | Narração | `Fim da Semana 2\n\nAprendizado: Técnicas de entrevista são essenciais, mas a empatia e a escuta ativa são o que realmente tornam um bom analista de requisitos.` | “Bom analista” no fechamento transforma a experiência da entrevista em credencial de comportamento. | Cópia em PT-BR em `game/tl/english/story/act2_levantamento/scene_9_retorno_casa_sem2.rpy:42` · sem ID explícito |
| 13 | `game/story/act2_levantamento/scene_9_retorno_casa_sem2.rpy:67` | Narração | `Você compara o que viu hoje com o que aprendeu na universidade:\n\n{i}Na teoria, elicitar requisitos parece simples: basta fazer as perguntas certas. Na prática, cada resposta traz novos desafios e pontos de vista. Entender o contexto do usuário faz toda a diferença.{/i}` | O narrador faz uma redação teoria versus prática e volta ao mesmo “faz toda a diferença” de outros fechos. | Entrada sem correspondência localizada · sem ID explícito |
| 14 | `game/story/act3_especificacao/scene_11_almoco_equipe.rpy:254` | Narração | `{i}Você sente que as conexões vão além do profissional — a amizade e a troca de experiências fazem toda diferença no ambiente.{/i}` | O narrador anuncia a profundidade da amizade e usa o mesmo fecho de redação sobre “fazer diferença”. | Cópia em PT-BR em `game/tl/english/story/act3_especificacao/scene_11_almoco_equipe.rpy:264` · sem ID explícito |
| 15 | `game/story/act4_arquitetura/scene_15_aniversario_surpresa.rpy:166` | Narração | `{i}No fim do dia, todos se despedem com abraços e sorrisos. Você percebe que celebrar juntos é tão importante quanto entregar bons resultados técnicos.{/i}` | A cena já entrega abraços e despedida. O comentário seguinte prescreve a moral. | Cópia em PT-BR em `game/tl/english/story/act4_arquitetura/scene_15_aniversario_surpresa.rpy:150` · sem ID explícito |
| 16 | `game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:229` | Narração | `{i}A equipe termina a reunião animada, cada um com novas ideias e tarefas. Você percebe como a discussão técnica aberta e colaborativa faz diferença para o sucesso do projeto.{/i}` | “Sucesso do projeto” fecha com aprovação genérica e explica o valor da conversa que acabou de acontecer. | Cópia em PT-BR em `game/tl/english/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:180` · sem ID explícito |
| 17 | `game/story/act1_descoberta/scene_3_reuniao_inicial.rpy:172` | Narração | `{i}Com isso, a reunião inicial chega ao fim. Você já começa a se sentir parte do time e percebe o quanto pode aprender neste ambiente colaborativo.{/i}` | “Ambiente colaborativo” é voz de integração de RH, em uma impressão pessoal que o narrador atribui ao jogador. | Cópia em PT-BR em `game/tl/english/story/act1_descoberta/scene_3_reuniao_inicial.rpy:210` · ID `scene_3_reuniao_inicial_9898ed3b` |
| 18 | `game/story/act4_arquitetura/scene_15_aniversario_surpresa.rpy:91` | Narração | `{i}A sala é fechada rapidinho para montar a surpresa. Cada um colabora: bolo, balões, música e cartões tomam conta do ambiente. O escritório, agora decorado, ganha vida com as cores e a expectativa do grupo.{/i}` | “Ganha vida com as cores e a expectativa” adorna uma ação já clara. | Cópia em PT-BR em `game/tl/english/story/act4_arquitetura/scene_15_aniversario_surpresa.rpy:84` · sem ID explícito |
| 19 | `game/story/act5_implementacao/scene_20_deploy_final.rpy:161` | Narração | `{i}O time troca olhares e sorri, sentindo a pressão e a responsabilidade do momento. Hora de unir forças para o grande push final!{/i}` | A equipe recebe um tratamento de trailer. “Unir forças” e “grande push final” fazem o mesmo trabalho. | Cópia em PT-BR em `game/tl/english/story/act5_implementacao/scene_20_deploy_final.rpy:162` · sem ID explícito |
| 20 | `game/story/act5_implementacao/scene_21_avaliacao_final.rpy:193` | Narração | `{i}Você percebeu que a prática consolidou tudo que aprendeu na universidade, e que agora tem base para encarar os próximos desafios.{/i}` | Declara uma transformação total do jogador em fecho de formatura. | Entrada sem correspondência localizada · sem ID explícito |
| 21 | `game/story/favores/00_comum.rpy:227` | Narração | `{i}A lembrança fica com quem a ofereceu.{/i}` | Fecho sentencioso. A lembrança vira abstração e o gesto de quem ofereceu some. | Entrada sem correspondência localizada · sem ID explícito |
| 22 | `game/story/rota_startup/st_05_entrevista.rpy:16` | Tainá | `Lembra: a gente pergunta mais e fala menos. Se der silêncio, deixa o silêncio trabalhar.` | O conselho cabe na entrevista. O segundo período transforma a pausa em máxima e dá tarefa ao silêncio. | Entrada sem correspondência localizada · sem ID explícito |
| 23 | `game/story/intermissoes/saude/s03.rpy:65` | Narração | `{i}A teoria só faz sentido de verdade quando você pensa nas escalas.{/i}` | Marca didática genérica. As escalas já dão a relação entre teoria e prática. | Entrada sem correspondência localizada · sem ID explícito |
| 24 | `game/story/intermissoes/saude/s03.rpy:13` | Narração | `{i}Ontem você saiu tarde. O corpo lembra.{/i}` | O salto para “O corpo lembra” imita fecho de poema numa transição de rotina. | Entrada sem correspondência localizada · sem ID explícito |
| 25 | `game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy:368` | Narração | `Fim da Semana 8\n\nAprendizado: num sistema legado, a implantação não encerra o ciclo. Ela abre a próxima conversa.` | A implantação vira metáfora de conversa em duas frases simétricas. A especificidade do legado se perde. | Entrada sem correspondência localizada · sem ID explícito |
| 26 | `game/story/rota_startup/st_15_gestao.rpy:308` | Narração | `{i}Fim da Semana 5\n\nCapacidade é finita: escolher é dizer não com motivo. E métrica boa mostra se a vida de alguém melhorou.{/i}` | Duas máximas seguidas, com “a vida de alguém” no lugar do efeito que a métrica do GranaGo acompanha. | Entrada sem correspondência localizada · sem ID explícito |
| 27 | `game/story/rota_startup/st_08_casa_sem2.rpy:96` | Narração | `{i}Fim da Semana 2\n\nPergunte pela última vez em que aconteceu. Adjetivo vira tarefa; conflito vira objetivo comum.{/i}` | Duas orações no molde “vira” reduzem decisões diferentes a um slogan de oficina. | Entrada sem correspondência localizada · sem ID explícito |
| 28 | `game/story/rota_startup/st_14_comemoracao.rpy:182` | Narração | `{i}Fim da Semana 4\n\nComemorar é importante. Saber o que o número mede também.{/i}` | Moral pós-festa em duas batidas equilibradas. O fecho omite qual número confundiu a equipe. | Entrada sem correspondência localizada · sem ID explícito |
| 29 | `game/story/rota_corporativo/co_14_comemoracao.rpy:171` | Narração | `Fim da Semana 4\n\nAprendizado: sistema legado é também memória de gente. Registrar por que uma regra existe protege o sistema e quem vem depois.` | A herança de Jorge vira lição pronta, com “memória de gente” fechando o arco por ele. | Entrada sem correspondência localizada · sem ID explícito |
| 30 | `game/story/rota_startup/st_17_testes_seguranca.rpy:300` | Narração | `{i}Fim da Semana 7\n\nTeste o pico antes que ele chegue. Dado financeiro é emprestado: guarde pouco, proteja bem e devolva quando pedirem.{/i}` | Metáfora do empréstimo e trio de verbos dão tom de cartaz a obrigações distintas. | Entrada sem correspondência localizada · sem ID explícito |
| 31 | `game/data/chat_roteiros.rpy:26` | Otávio | `Se eu levar uma ideia comigo, tento trazê-la menor na volta.` | Encolher a ideia depois de caminhar soa como frase escrita para encerrar um papo sobre largar o computador. | Entrada sem correspondência localizada · sem ID explícito |
| 32 | `game/data/chat_roteiros.rpy:18` | Robert | `Eu gosto de deixar uma hora sem nome na agenda. Se eu batizar de produtividade, estrago.` | “Hora sem nome” seguida de batismo de produtividade desloca uma piada de agenda para reflexão ensaiada. | Entrada sem correspondência localizada · sem ID explícito |
| 33 | `game/data/chat_roteiros.rpy:106` | Helena Duarte | `Às vezes não abro. Também gosto quando a conversa ocupa as mãos e o caderno descansa.` | Duas imagens explicadas no mesmo recado: conversa ocupa mãos, caderno descansa. | Entrada sem correspondência localizada · sem ID explícito |
| 34 | `game/data/chat_roteiros.rpy:54` | Guto | `Nem todo encontro precisa virar jantar. Estou aprendendo a diferença entre companhia e produção.` | “Companhia e produção” é oposição abstrata demais para uma resposta sobre sentar e conversar. | Entrada sem correspondência localizada · sem ID explícito |
| 35 | `game/data/chat_roteiros.rpy:733` | Jorge | `Na velocidade em que preciso. Nem tudo novo precisa virar obrigação minha no dia do lançamento.` | O recado fecha com tese sobre o novo e o velho. A experiência concreta de Jorge fica fora da resposta. | Entrada sem correspondência localizada · sem ID explícito |
| 36 | `game/data/chat_roteiros.rpy:413` | Rosângela | `Aviso e saio do alcance da cadeira. Se continuo sentada ali, a pausa vira atendimento sem nome.` | Uma pausa “vira atendimento sem nome”. A frase explica o que a cadeira e a central já deixam entender. | Entrada sem correspondência localizada · sem ID explícito |

### Média

| Nº | Arquivo e linha | Quem | Texto atual | Leitura editorial | Inglês / ID |
| --- | --- | --- | --- | --- | --- |
| 37 | `game/story/rota_startup/st_08_casa_sem2.rpy:69` | Otávio | `(mensagem) Perfeito. Com horário, um bug deixa de ser fantasma. Vou cruzar com os registros e te chamo quando tiver uma resposta.` | Numa mensagem de acompanhamento, a máxima do bug fantasma retarda a informação útil sobre cruzar os registros. | Entrada sem correspondência localizada · sem ID explícito |
| 38 | `game/story/rota_corporativo/co_12_casa_sem3.rpy:35` | Narração | `{i}Sem pressa. Pendência registrada não se perde.{/i}` | O fecho ecoa a estrutura de Tainá em game/story/rota_startup/st_02_reuniao_ciclo.rpy:140. | Entrada sem correspondência localizada · sem ID explícito |
| 39 | `game/story/rota_startup/st_02_reuniao_ciclo.rpy:140` | Tainá | `Bom. Anota tudo e me traz as dúvidas no fim do dia. Dúvida anotada não se perde.` | Depois de pedir a anotação, a mentora emenda uma máxima que só repete a instrução. Compare com game/story/rota_corporativo/co_12_casa_sem3.rpy:35. | Entrada sem correspondência localizada · sem ID explícito |
| 40 | `game/story/rota_corporativo/co_03_casa_sem1.rpy:84` | Valéria | `(mensagem) Ótimo. Dúvida anotada já é metade da conversa de segunda. Bom descanso!` | Terceira variação de dúvida anotada. “Metade da conversa” dá aparência de provérbio a um recado de sexta. | Entrada sem correspondência localizada · sem ID explícito |
| 41 | `game/story/intermissoes/startup/mentoria.rpy:243` | Lorena | `Uso de verdade tem horário. Teste que ignora o horário testa um app que ninguém usa.` | O segundo período repete “horário” e “teste” como slogan, depois de uma observação suficiente sobre uso. | Entrada sem correspondência localizada · sem ID explícito |
| 42 | `game/story/intermissoes/startup/s01.rpy:210` | Narração | `{i}Cartão parado não aparece como problema. Aparece como demora.{/i}` | “Problema” e “demora” fazem contraste com pose de conclusão. O cartão parado já comunica o atraso. | Entrada sem correspondência localizada · sem ID explícito |
| 43 | `game/story/intermissoes/corporativo/s07.rpy:247` | Narração | `{i}No canto, o rack bege da Tia Neide pisca devagar, como se também estivesse conferindo.{/i}` | O rack ganha atitude humana em detalhe de passagem. A mesma graça reaparece em game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy:46. | Entrada sem correspondência localizada · sem ID explícito |
| 44 | `game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy:46` | Narração | `{i}Meia-noite e cinco. Na sala de servidores, você confere o backup com [NOME_CO_LEGADO]. No canto, o rack bege da Tia Neide pisca, como quem também está de plantão.{/i}` | Segunda descrição do rack como colega de turno. Em conjunto com game/story/intermissoes/corporativo/s07.rpy:247, a comparação chama atenção para o narrador. | Entrada sem correspondência localizada · sem ID explícito |
| 45 | `game/story/favores/18_conta_sopa.rpy:331` | Narração | `{i}Uma panela enorme seca de cabeça para baixo. [NOME_FAVOR_GUTO] encara o notebook como quem espera um pedido de desculpas.{/i}` | O pedido de desculpas de um aparelho usa a mesma fórmula aplicada ao terminal em game/story/intermissoes/saude/s05.rpy:22. | Entrada sem correspondência localizada · sem ID explícito |
| 46 | `game/story/intermissoes/saude/s05.rpy:22` | Narração | `{i}Na mesa da equipe, [NOME_DEVELOPER_CODING] encara o terminal com os braços cruzados, como quem espera um pedido de desculpas.{/i}` | A personificação do terminal repete o símile usado no Guto em game/story/favores/18_conta_sopa.rpy:331. | Entrada sem correspondência localizada · sem ID explícito |
| 47 | `game/story/intermissoes/startup/s01.rpy:151` | Narração | `{i}Você pergunta da caneca. Ele olha para ela como quem olha um cachorro velho.{/i}` | O símile da caneca com cachorro velho traduz o carinho que o próprio gesto pode mostrar. | Entrada sem correspondência localizada · sem ID explícito |
| 48 | `game/story/intermissoes/startup/s01.rpy:56` | Narração | `{i}Às sete em ponto, o varal de lâmpadas acende sozinho, uma de cada vez, como se alguém tivesse lembrado de você.{/i}` | As lâmpadas são detalhe bom. A comparação seguinte atribui ao acendimento automático uma lembrança sentimental genérica. | Entrada sem correspondência localizada · sem ID explícito |
| 49 | `game/story/intermissoes/corporativo/s08.rpy:74` | Narração | `{i}Vocês grampeiam em silêncio. Cada estalo parece um visto.{/i}` | O sentido do gesto recebe uma legenda poética em “cada estalo parece um visto”. | Entrada sem correspondência localizada · sem ID explícito |
| 50 | `game/story/intermissoes/saude/s08.rpy:68` | Narração | `{i}A [NOME_DOUTORA_2] sorri para a tela, como quem sorri para um colega que lembrou de uma coisa importante.{/i}` | Explica o sorriso com outro sorriso. O sistema já mostrou por que a médica voltou a olhar para aquele canto. | Entrada sem correspondência localizada · sem ID explícito |
| 51 | `game/story/intermissoes/saude/s04.rpy:137` | Narração | `{i}Ele dobra o guardanapo com cuidado, como quem guarda um documento oficial. Para ele, é.{/i}` | “Para ele, é” sublinha a comparação no mesmo instante em que o cuidado ao dobrar já a estabeleceu. | Entrada sem correspondência localizada · sem ID explícito |
| 52 | `game/story/rota_startup/st_07_social.rpy:134` | Narração | `{i}Você sobe a rua até o ponto de ônibus. A semana foi de post-its, entrevista e números, mas o que fica na cabeça é a risada dos dois na mesinha da janela.{/i}` | Trio de coisas do trabalho seguido da lembrança em destaque, como frase de retrospectiva no caminho para o ônibus. | Entrada sem correspondência localizada · sem ID explícito |
| 53 | `game/story/intermissoes/saude/comum.rpy:711` | Narração | `{i}Quando a xícara esvazia, a cabeça parece mais leve.{/i}` | O par xícara vazia e cabeça leve fecha a pausa com paralelo previsível. | Entrada sem correspondência localizada · sem ID explícito |
| 54 | `game/story/intermissoes/startup/s01.rpy:84` | Narração | `{i}A volta é mais leve que a ida.{/i}` | “Volta mais leve que a ida” interpreta a pausa por quem joga, em fecho de efeito. | Entrada sem correspondência localizada · sem ID explícito |
| 55 | `game/story/intermissoes/saude/s07.rpy:16` | Narração | `{i}Seus olhos ardem de tanto ler log. Hoje, uma pausa de verdade pode valer mais do que outra tarefa.{/i}` | Transforma olhos ardendo num conselho pronto sobre produtividade e descanso. | Entrada sem correspondência localizada · sem ID explícito |
| 56 | `game/story/intermissoes/saude/mentoria_encontros.rpy:234` | Dra. Nathalia | `Agora você sabe olhar um ambulatório.` | A médica certifica uma habilidade inteira em uma frase. O ambulatório oferece observações mais específicas. | Entrada sem correspondência localizada · sem ID explícito |
| 57 | `game/story/act5_implementacao/scene_21_avaliacao_final.rpy:122` | Dra. Michelle | `Quando a equipe conversa de verdade com a gente, todo mundo ganha.` | “Todo mundo ganha” deixa a voz da médica intercambiável com qualquer elogio de equipe. | Cópia em PT-BR em `game/tl/english/story/act5_implementacao/scene_21_avaliacao_final.rpy:60` · sem ID explícito |
| 58 | `game/story/intermissoes/saude/comum.rpy:264` | Joseph | `Medo, não. Respeito. Deploy é a hora em que o código encontra gente de verdade.` | O ritual de deploy vira “o código encontra gente de verdade”. A fala seguinte já devolve um final pessoal com o risoto. | Entrada sem correspondência localizada · sem ID explícito |
| 59 | `game/story/intermissoes/saude/comum.rpy:563` | Mateus | `Do outro lado de cada linha tem alguém que confiou na gente.` | “Do outro lado de cada linha” soa como legenda institucional. A voz de Mateus fica mais própria quando ele fala de autoria e registro. | Entrada sem correspondência localizada · sem ID explícito |
| 60 | `game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:224` | César | `Ótima discussão! Agora, mãos à obra para transformar o que foi decidido em código de verdade.` | “Mãos à obra” e “código de verdade” dão voz de encerramento de oficina a uma reação entre colegas. | Cópia em PT-BR em `game/tl/english/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:174` · sem ID explícito |
| 61 | `game/story/act1_descoberta/scene_3_reuniao_inicial.rpy:134` | César | `Gostei da atitude! Aqui a gente aprende junto, errando e acertando.` | “Aprende junto, errando e acertando” é elogio simétrico que poderia vir de qualquer membro da equipe. | Cópia em PT-BR em `game/tl/english/story/act1_descoberta/scene_3_reuniao_inicial.rpy:174` · sem ID explícito |
| 62 | `game/story/intermissoes/corporativo/s02.rpy:188` | Valéria | `Segunda a gente transforma conversa em especificação. Hoje, só come.` | Repete a transformação de conversa em especificação e fecha com uma punchline de reunião. | Entrada sem correspondência localizada · sem ID explícito |
| 63 | `game/story/rota_corporativo/co_09_historias.rpy:22` | Valéria | `Bom dia, [player_name]. Hoje a gente transforma conversa em especificação. Vamos por partes.` | A mesma fórmula “transforma conversa em especificação” reaparece na abertura. Compare com game/story/intermissoes/corporativo/s02.rpy:188. | Entrada sem correspondência localizada · sem ID explícito |
| 64 | `game/data/chat_roteiros.rpy:17` | Joseph | `Aprendi a não deixar o molho e uma revisão de código esperando atenção ao mesmo tempo.` | A piada cruza molho e revisão, como várias aberturas cruzam a pausa com o trabalho. Joseph tem exemplo mais específico no risoto. | Entrada sem correspondência localizada · sem ID explícito |
| 65 | `game/data/chat_roteiros.rpy:22` | César | `Tem dia em que a melhor resposta demora porque fui fazer outra coisa, não porque encontrei um bug.` | Transforma demora para responder em antítese com bug. A frase parece escrita para ligar a pausa ao cargo. | Entrada sem correspondência localizada · sem ID explícito |
| 66 | `game/data/chat_roteiros.rpy:23` | Dra. Michelle | `Gosto de ouvir histórias de passeios pequenos. Nem todo descanso exige viagem.` | “Nem todo descanso exige viagem” é máxima depois de uma formulação genérica sobre passeios. | Entrada sem correspondência localizada · sem ID explícito |
| 67 | `game/data/chat_roteiros.rpy:28` | Lorena | `Gosto de história que deixa uma pergunta depois do ponto final.` | “Pergunta depois do ponto final” parece legenda de livro. O “oxe” e o humor com estrelas da mesma conversa individualizam melhor Lorena. | Entrada sem correspondência localizada · sem ID explícito |
| 68 | `game/data/chat_roteiros.rpy:33` | Kauã | `Estou tentando deixar o domingo com menos PL/SQL e mais rua.` | A fórmula “menos X, mais Y” usa PL/SQL como assinatura de personagem numa mensagem que já tinha a piada de ler domingo. | Entrada sem correspondência localizada · sem ID explícito |
| 69 | `game/data/chat_roteiros.rpy:37` | Joice | `E, se a conversa ficar quieta um pouco, também não vou entender como falta de interesse.` | “Também não vou entender como falta de interesse” tem sintaxe de conversa explicada ao leitor. Compare com a mensagem anterior da própria Joice na mesma linha. | Entrada sem correspondência localizada · sem ID explícito |
| 70 | `game/data/chat_roteiros.rpy:46` | Nara | `Tenho uma coleção de desenhos no verso de listas. Não são encomendas, são desvios.` | “Não são encomendas, são desvios” carimba o desenho com uma frase de catálogo. | Entrada sem correspondência localizada · sem ID explícito |
| 71 | `game/data/chat_roteiros.rpy:74` | Sônia | `Se tiver gente esperando, pergunta se é uma boa hora. Nem todo silêncio atrás do balcão é intervalo.` | Sônia começa com uma orientação concreta. A advertência seguinte põe um aforismo na boca de quem fala direto. | Entrada sem correspondência localizada · sem ID explícito |
| 72 | `game/data/chat_roteiros.rpy:85` | Dona Célia | `E gosto de reler sem uma tela fugir para o lado. Até receita tem sua hora de esperar.` | A associação com receita estica a explicação da preferência de leitura e anima o objeto sem necessidade. | Entrada sem correspondência localizada · sem ID explícito |
| 73 | `game/data/chat_roteiros.rpy:91` | Joana | `Camisa eu deixo para a outra parte do clube. Livro não precisa virar uniforme.` | Fecha uma conversa sobre clube de leitura com trocadilho de uniforme que funciona mais como legenda. | Entrada sem correspondência localizada · sem ID explícito |
| 74 | `game/data/chat_roteiros.rpy:200` | Lucas | `Guardei o desenho. Nem toda ideia precisa virar tarefa para valer a conversa.` | A máxima sobre ideias virarem tarefa poderia ser dita por vários contatos. A decisão de guardar um desenho é a parte própria do Lucas. | Entrada sem correspondência localizada · sem ID explícito |
| 75 | `game/data/chat_roteiros.rpy:343` | Lorena | `Meu descanso não precisa virar uma amostra representativa de nada.` | “Amostra representativa” transporta jargão de qualidade para um recado de descanso já explicado. | Entrada sem correspondência localizada · sem ID explícito |
| 76 | `game/data/chat_roteiros.rpy:571` | Lorena | `Pode chamar para pedir uma indicação de livro ou só conversar na pausa. Nem todo assunto precisa terminar numa avaliação.` | Repete a piada profissional de avaliação que abriu a conversa da Lorena em game/data/chat_roteiros.rpy:28. | Entrada sem correspondência localizada · sem ID explícito |
| 77 | `game/data/chat_roteiros.rpy:574` | Valéria | `Pode chamar sem número de protocolo. Um café não precisa virar reunião só porque a gente sabe organizar uma.` | Protocolo, café e reunião comprimem o tema profissional da Valéria na despedida. Compare com game/data/chat_roteiros.rpy:31. | Entrada sem correspondência localizada · sem ID explícito |
| 78 | `game/data/chat_roteiros.rpy:15` | Lucas | `Tem desenho de coisa impossível ali. Não é proposta para o projeto, é só um jeito de brincar.` | Contraste explicativo num recado informal. O desenho impossível já mostra o que é o caderno. | Entrada sem correspondência localizada · sem ID explícito |
| 79 | `game/data/chat_roteiros.rpy:61` | Renato Nakamura | `Esta não. Aprendi a separar uma conversa de um comunicado, pelo menos na minha intenção.` | “Pelo menos na minha intenção” e o contraste conversa/comunicado soam como revisão acadêmica de um oi. | Entrada sem correspondência localizada · sem ID explícito |
| 80 | `game/scripts/mechanics/finais_tela.rpy:15` | Tela / dados | `A sua jornada em números` | O rótulo “jornada” faz parecer retrospectiva motivacional. A tela reúne resultados concretos. | Entrada sem correspondência localizada · sem ID explícito |
| 81 | `game/story/rota_startup/st_15_gestao.rpy:73` | Bia | `(mensagem) Isso! Se eu desistir de excluir, o gasto fica. Se eu excluir, o total muda na hora. É só isso que eu quero, tipo assim, de verdade.` | O começo informa com clareza o teste de Bia. “É só isso que eu quero, tipo assim, de verdade” empilha marcas de oralidade depois que ela já foi clara. | Entrada sem correspondência localizada · sem ID explícito |
| 82 | `game/data/chat_roteiros.rpy:560` | Joseph | `Quando quiser conversar, pode mandar. Se eu estiver fazendo jantar, respondo depois; o telefone não fecha junto com o expediente.` | O ponto e vírgula e “o telefone não fecha junto com o expediente” dão acabamento de crônica a uma despedida que começou como mensagem simples. | Entrada sem correspondência localizada · sem ID explícito |
| 83 | `game/story/act4_arquitetura/scene_17_tarde_estudos_tecnicos.rpy:107` | Narração | `Gostaria de aprofundar algum tema?` | “Gostaria de aprofundar algum tema?” tem voz de formulário para um convite de navegação em uma tarde de estudo. | Entrada sem correspondência localizada · sem ID explícito |

## 3. Protótipos

Os trechos abaixo incluem falas, narração, mensagens e textos que explicam a proposta. A frase sobrescrita está identificada. As referências apontam para os literais do protótipo. Onde há fala igual no jogo, a análise também aponta para o roteiro.

| Arquivo e linha | Quem ou onde | Texto atual | Leitura editorial |
| --- | --- | --- | --- |
| `docs/evolucao-2026-12-28/prototipos/curta4.js:16` | Narração | `Você apaga a luz. A foto fica.` | Caso apontado pelo dono. A foto já está visível na parede e a frase sublinha o símbolo. |
| `docs/evolucao-2026-12-28/prototipos/ideias5.js:26` | Narração | `Você apaga a luz. A foto fica.` | O mesmo fecho persiste na rodada seguinte, inclusive no caminho que acrescenta a reação de quem recebeu a foto. |
| `docs/evolucao-2026-12-28/prototipos/ideias5.js:55` | Tainá | `Lembra: a gente pergunta mais e fala menos. Se der silêncio, deixa o silêncio trabalhar.` | A pausa vira máxima. É a mesma fala de game/story/rota_startup/st_05_entrevista.rpy:16. |
| `docs/evolucao-2026-12-28/prototipos/ideias5.js:55` | Tainá | `(baixinho) Agora a gente sabe quem, o quê e qual consequência.` | Trio de tópicos com voz de ficha de aula no pé de uma entrevista. Conferir o protótipo como texto próprio, mesmo onde anuncia falas reais. |
| `docs/evolucao-2026-12-28/prototipos/ideias5.js:17` | Joice | `Olha a Bia lá em cima. Tão pequena e o palco todo dela.` | A mensagem começa olhando a foto e acaba como legenda de álbum. A oposição de tamanho faz todo o efeito. |
| `docs/evolucao-2026-12-28/prototipos/ideias5.js:18` | Tainá | `Isso não é do trabalho. Que bom que você guardou.` | O recado fala sobre o valor da lembrança sem nomear nada que Tainá tenha reconhecido na imagem. |
| `docs/evolucao-2026-12-28/prototipos/ideias5.js:19` | Rafa, trecho sobrescrito | `Você chegou ensopado de história nesse dia. Quer dizer, de chuva também.` | Metáfora seguida de explicação na mesma mensagem. O próprio protótipo sobrescreve o texto na linha 20. Fora da lista de ajustes ativos. |
| `docs/evolucao-2026-12-28/prototipos/ideias5.js:30` | Retorno da passagem de bastão | `Perguntaram se os calouros voltaram. Respondeu “em trinta dias”, sem tremer.` | “Sem tremer” atribui um triunfo emocional sem relação com medir retorno. |
| `docs/evolucao-2026-12-28/prototipos/ideias5.js:31` | Bilhete | `Peça para a Bia contar um dia. Opinião ela dá por educação.` | A segunda frase parece máxima de entrevista e presume a motivação de Bia. |
| `docs/evolucao-2026-12-28/prototipos/ideias5.js:48` | Vó, recado final | `O serviço é escutar. Escutar e escrever direitinho, para ninguém fazer errado.` | A repetição arruma o trabalho em moral de história. A abertura da Vó na linha 51 soa mais própria porque pergunta à pessoa. |
| `docs/evolucao-2026-12-28/prototipos/ideias5.js:53` | Rodapé do recado | `A conversa fica guardada.` | Repetição de estado sem destino ou ação visível no rótulo. Compare com a indicação de que dá para voltar em docs/evolucao-2026-12-28/prototipos/kit4.js:35. |
| `docs/evolucao-2026-12-28/prototipos/ideias4.js:11` | Explicação da proposta | `O que faltou vira uma pergunta, não uma bronca.` | A promessa de feedback usa contraste de campanha. É texto sobre a proposta, fora do diálogo. |
| `docs/evolucao-2026-12-28/prototipos/aparelhos5.js:144` | Emily, grupo | `Pessoal, parabéns pelo empenho nesta semana! Documento ficou ótimo. Semana que vem, seguimos para a próxima etapa juntos!` | Texto de comunicado institucional para uma conversa do grupo. “Próxima etapa” evita dizer o que a equipe vai fazer. |
| `docs/evolucao-2026-12-28/prototipos/vivo5.js:53` | Narração | `Após um trajeto de ônibus e muita expectativa, você chega ao prédio onde será desenvolvido o novo sistema web para a área da saúde.` | Construção passiva e expectativa atribuída na chegada. A linha soa como resumo do projeto. |

Em `docs/evolucao-2026-12-28/prototipos/aparelhos4.js:45` e `docs/evolucao-2026-12-28/prototipos/kit4.js:35`, os exemplos de registro didático e de histórico dão orientação ou destino útil. Não achei nesses dois arquivos um fecho ornamental tão claro quanto o do curta. A linha que explicita a sala em silêncio em `docs/evolucao-2026-12-28/prototipos/ideias5.js:42` tem função de acesso à cena. Ela está na lista de preservação abaixo.

## 4. Quinze falas que servem de régua

| Arquivo e linha | Quem | Texto atual | Por que funciona |
| --- | --- | --- | --- |
| `game/story/act5_implementacao/scene_21_avaliacao_final.rpy:25` | Emily | `Lembra dos cinco casos? Sua sequência tá no caderno. Vou mostrar quais fichas entraram na cópia e por que as recusadas ficaram de fora.` | Emily lembra os casos pelo caderno e explica o próximo passo com um “tá” discreto. |
| `game/story/intermissoes/saude/comum.rpy:266` | Joseph | `Desde então, sexta à noite eu só faço risoto.` | Joseph fecha a lembrança com um hábito específico. O risoto dá humor seco. |
| `game/story/intermissoes/saude/s02.rpy:98` | Sônia | `Quando dá, eu cadastro no fim do dia. Quando não dá... eles ficam aí. Uns caem atrás da mesa.` | Sônia explica onde a rotina do balcão emperra. A pausa antes de “eles ficam aí” tem motivo. |
| `game/story/intermissoes/saude/mentoria_encontros.rpy:58` | Seu Ivo | `Voltei pros vinte, doutora. Meu irmão faleceu mês passado. No velório todo mundo fumando lá fora... eu fui junto.` | Seu Ivo recorre a um número e a uma lembrança. “Pros” e a pausa cabem no relato. |
| `game/story/intermissoes/saude/mentoria_encontros.rpy:60` | Dra. Nathalia | `Sinto muito pelo seu irmão. E obrigada por me contar. Muita gente some quando recai.` | Nathalia acolhe uma notícia ruim e fala da prática da clínica com simplicidade. |
| `game/story/rota_startup/st_11_inspecao.rpy:25` | Tainá | `Antes de passar para o Davi e o Otávio, a Lorena vai conduzir uma inspeção. Me conta o que você achar, sem dó.` | Tainá situa responsáveis e pede retorno sem rodar em volta do assunto. “Sem dó” tem ritmo de conversa. |
| `game/story/rota_startup/st_04_preparacao.rpy:29` | Lorena | `Oxe, o modo escuro sempre aparece. Mas reparou no tamanho dos dois primeiros montinhos?` | Lorena começa com “oxe” e faz a pergunta olhando para o que está na mesa. |
| `game/story/rota_startup/st_06_classificacao.rpy:180` | Bia | `(mensagem) Foi na lista. Eu arrastei o gasto pro lado, segurei o dedo em cima, e nada. Não achei onde apagar.` | Bia conta a sequência de toques e o erro do ponto de vista de quem estava com o celular na mão. |
| `game/story/intermissoes/temas_opcionais.rpy:56` | Davi | `Bia, posso te mostrar um negócio? É só um teste meu, não está no app.` | Davi faz o convite rápido e separa um teste dele do app publicado. |
| `game/story/rota_corporativo/co_05_entrevista.rpy:108` | Edson | `Se eu tivesse visto isso, não tinha ligado nenhuma vez.` | Edson explica a própria ligação por uma consequência simples. |
| `game/story/rota_corporativo/co_05_entrevista.rpy:102` | Valéria | `Se o Edson ligar de novo, o que ele queria ter descoberto sozinho sobre o chamado?` | Valéria pede uma tarefa de Edson em vez de comentar a qualidade da palavra escolhida. |
| `game/story/rota_corporativo/co_08_casa_sem2.rpy:73` | Jorge | `(mensagem) A semana seguinte ainda não chegou. Diz para o [NOME_CO_DEV] que a moldura podia ser de madeira. Dourado é exagero.` | Jorge escreve por extenso e brinca com a moldura. A graça está no exagero dourado. |
| `game/story/rota_corporativo/evolucao_kaua.rpy:52` | Kauã | `Vou trocar o comentário. ‘Não mexer’ não ajuda ninguém. Vou escrever o porquê.` | Kauã encurta a fala e aponta o que vai escrever no comentário. |
| `game/story/joice_celular.rpy:29` | Joice | `(mensagem) Perguntei. Ela pedala e a outra saia prendeu na corrente. E eu aqui pensando em botar quatro bolsos 😅` | Joice relata o que descobriu e ri da própria solução de quatro bolsos. |
| `game/data/chat_roteiros.rpy:52` | Dona Nair | `Pode conversar, sim. Nasci em Feira de Santana e minha irmã ainda mora lá. A gente troca foto das coisas que conserta.` | Dona Nair fala de uma irmã, uma cidade e um hábito real. Naturalidade convive com o registro por extenso. |

## 5. Frases que merecem ficar

Sugestão editorial. São casos em que uma forma parecida com chavão cumpre uma função concreta no trecho.

| Arquivo e linha | Quem | Texto atual | Por que funciona |
| --- | --- | --- | --- |
| `game/story/intermissoes/saude/s07.rpy:164` | Dra. Michelle | `Depois eu mostro um botão. Um só.` | O corte “Um só” delimita um pedido concreto da médica. |
| `game/story/rota_corporativo/co_14_comemoracao.rpy:78` | Narração | `{i}A sala fica em silêncio. Dá para ouvir o ar-condicionado.{/i}` | O ar-condicionado dá uma referência sensorial à pausa. A descrição continua útil para quem joga sem som. Ver docs/evolucao-2026-12-28/decisoes.md:111. |
| `game/story/rota_corporativo/co_16b_incidente.rpy:58` | Jorge | `(telefone) Não. Fecha a porta e deixa a luz acesa.` | A frase curta é ordem de cena na ligação, com duas ações precisas e tensão imediata. |
| `game/story/favores/19_camisas.rpy:110` | Danilo Moura | `Somos nove. Gostaria de registrar que alguém vai jogar de casaco.` | A formalidade de “gostaria de registrar” é a piada do Danilo diante do problema banal de uniforme. |
| `game/story/intermissoes/saude/s07.rpy:218` | Sônia | `Então deixa a pasta aqui. Se cair de verdade, eu já sei onde ela mora.` | “Onde ela mora” remete a uma pasta física que Sônia usa na contingência. A personificação serve à ação. |
| `game/story/rota_corporativo/co_14_comemoracao.rpy:128` | Jorge | `A Tia Neide vai durar mais do que eu. Ela nem toma café.` | O rack virou apelido de equipe. A comparação com o café é graça de Jorge sobre a própria aposentadoria. |
| `game/story/rota_startup/st_09_historias.rpy:203` | Bia | `(mensagem) É isso. Cem, tira vinte, fica oitenta. E se eu desistir, fica tudo como estava. Pode fazer!` | O trio de Bia é conta conferível e o contraste cobre o cancelamento. |
| `game/story/rota_startup/st_17_testes_seguranca.rpy:287` | Narração | `{i}Na faculdade, LGPD era um capítulo de prova. Hoje foi uma estudante perguntando se os gastos dela somem de verdade.{/i}` | O contraste prova/faculdade versus a estudante leva a uma pergunta concreta sobre os gastos dela. |
| `game/story/favores/22_um_convite.rpy:375` | Narração | `{i}Farol no asfalto, freio, porta. O ônibus encosta.{/i}` | Três imagens curtas marcam a aproximação do ônibus e movem a cena. |

Modelo e esforço configurados no despacho Orca, GPT-6.2-Sol Medium. Leitura e verificação estáticas.
