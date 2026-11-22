# Documentação — The Requirements Whisperer

## Ler o jogo

O guia descreve a versão **1.8.0-trilhas**, declarada em `game/options.rpy`, com as mudanças locais de 22 de novembro de 2026. As histórias e os recursos têm fontes para consulta. As interações novas estão no [guia HTML](catalogo/integral.html#novidades) e a execução está no [registro das levas](design/demonstracoes-visuais/execucao-demais-levas.md).

| Quero entender… | Onde começar |
| --- | --- |
| Premissa, três rotas e experiência do jogador | [O jogo atual](jogo-atual.md) |
| História completa, ramificações e favores | [Roteiros por história](roteiros/README.md) |
| Linha do tempo, exclusões e eventos de cada semana | [Mapa narrativo visual](catalogo/integral.html#linha-do-tempo) e [alcance das histórias](roteiros/alcance-e-ramificacoes.md) |
| Personagens, aparições e quantidade de falas | [Fichas do elenco](guia/personagens.md) |
| Perguntas, respostas, bancadas e artefatos dos produtos | [Minigames](guia/minigames.md) e [identidade dos projetos](guia/produtos-e-artefatos.md) |
| Relevância da energia e regras para balancear | [Diagnóstico de energia](guia/energia.md) |
| Mecânicas, mapa, itens, estado e notebook | [Guia e blueprint](guia/README.md) |
| Como aparece o 10/10, onde procurar favores e como ouvir as faixas da partida | [Amizade](catalogo/integral.html#amizade), [pistas no mapa e na lista](catalogo/integral.html#pistas-de-favor) e [aparelho de som](catalogo/integral.html#aparelho-de-som) |
| Personagens, figurinos, cenários e recursos visuais | [Atlas HTML](catalogo/integral.html) e [guia de recursos](guia/README.md) |
| Música, ambiência e reações | [Guia de áudio](guia/README.md) e [audioteca](catalogo/audio.html) |
| O que foi validado e o que precisa de playtest | [Validação integral](validacao/revisao-integral-2026-11-14.md) |
| Teclado no itch.io, acessibilidade, continuidade de cena, mixagem e ideias para as três rotas | [Revisão de jogabilidade de 19 de novembro, com capturas e critérios de aceite](validacao/revisao-jogo-2026-11-19/README.md) |
| Feedback do playtest até S4 da Saúde, 21 capturas e evolução da jogabilidade | [Revisão e anexos](reviews/2026-11-14-playtest-jogabilidade.md), [direção proposta](design/2026-11-14-evolucao-jogabilidade.md) e [plano para o jogo inteiro](superpowers/plans/2026-11-14-evolucao-jogabilidade.md) |
| Evolução do celular, ajuda e identidades do elenco | [Convivência e celular](roteiros/convivencia.md) e [validação desta entrega](validacao/convivencia-chat-ajuda-2026-11-14.md) |
| Qual cópia abrir | [Base do projeto](../BASE-DO-PROJETO.md) |

## Usar como blueprint

As fichas dos roteiros identificam entrada, condições, escolhas, consequências e recursos. O guia descreve os sistemas que conectam esses elementos. O atlas permite conferir o material visual e suas referências. Use os três juntos: o desenho de uma porta não comprova acesso; a existência de um arquivo não comprova uso; um relatório de teste não substitui leitura e avaliação de ritmo.

Para expansões, preserve os identificadores de labels e variáveis salvas. Acrescente conteúdo aos registros existentes de lugares, agenda, contatos, favores e arte; mantenha as consequências no estado da partida. Confira [restrições e decisões](restricoes-e-decisoes.md) antes de alterar o modelo.

## Fontes e manutenção

- [game/script.rpy](../game/script.rpy): abertura, seleção da campanha e fluxo Saúde.
- [game/story/](../game/story/): cenas, cadeias das rotas e histórias opcionais.
- [game/data/](../game/data/): elenco, lugares, agendas, objetos e recursos.
- [game/logic/](../game/logic/): regras, estados e persistência.
- [game/tests/](../game/tests/) e [tools/](../tools/): testes no motor e verificadores estáticos.
- [Como manter o atlas](catalogo/INTEGRAL-LEIA-ME.md): geração e limites do inventário.
- [Restrições e decisões](restricoes-e-decisoes.md): contrato de saves e estrutura Ren'Py.

`CLAUDE.md`, `AGENTS.md` e as convenções dos agentes orientam manutenção. Algumas contagens e descrições históricas nesses arquivos antecedem a cidade e as três rotas; para o conteúdo atual, prevalecem o código e o guia acima.

## Arquivo de produção

As pastas abaixo preservam material útil e não são capítulos do guia do jogador:

| Pasta | Finalidade |
| --- | --- |
| [design/](design/) | Estudos, direções, propostas e contratos de sistemas |
| [arte/](arte/README.md) | Procedência, produção, originais e inspeções visuais |
| [rotas/](rotas/) | Bíblias das campanhas e manifests de assets |
| [validacao/](validacao/) e [reviews/](reviews/) | Evidências e pareceres, com escopo e data |
| [plans/](plans/) e [superpowers/](superpowers/) | Planos de execução e registros de trabalho |
| [recuperacao/](recuperacao/) | Integração de cópias e preservação de conteúdo |
| [processo/](processo/README.md) e [pesquisa/](pesquisa/) | Workflows e investigações |
| [catalogo/_deprecated/](catalogo/_deprecated/) | Versões anteriores da apresentação HTML |

Os planos de refatoração e migração de junho de 2026 são **concluídos**. As análises `pontos-criticos.md`, `reestruturacao-projeto.md` e `migracao-renpy-8.5.3.md` foram substituídas por [restricoes-e-decisoes.md](restricoes-e-decisoes.md); o histórico Git preserva os textos anteriores. Não use cronogramas, propostas ou números de uma entrega antiga como descrição do runtime atual.
