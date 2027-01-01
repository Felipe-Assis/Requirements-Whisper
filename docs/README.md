# Documentação — The Requirements Whisperer

[![Joice e Emily conversam numa varanda com vista para a cidade](catalogo/guia/capa.webp)](catalogo/guia.html)

**[Abrir o guia visual](catalogo/guia.html)**: as três histórias contadas com cenas do próprio jogo, mais a cidade, o elenco, os objetos, os favores e as atividades. Baixe o repositório e abra o arquivo no navegador; não precisa de internet.

## Ler o jogo

O guia descreve a versão **2.0.0**, declarada em `game/options.rpy`. As histórias e os recursos têm fontes para consulta. O [guia completo](catalogo/integral.html) reúne as regras e as cenas; o [guia visual](catalogo/guia.html) conta a história em imagens.

| Quero entender… | Onde começar |
| --- | --- |
| O jogo em imagens, cena a cena | [Guia visual](catalogo/guia.html) |
| Premissa, três rotas e experiência do jogador | [O jogo atual](jogo-atual.md) |
| História completa, ramificações e favores | [Roteiros por história](roteiros/README.md) |
| Linha do tempo, exclusões e eventos de cada semana | [Mapa narrativo visual](catalogo/integral.html#linha-do-tempo) e [alcance das histórias](roteiros/alcance-e-ramificacoes.md) |
| Personagens, aparições e quantidade de falas | [Fichas do elenco](guia/personagens.md) |
| Perguntas, respostas, bancadas e artefatos dos produtos | [Minigames](guia/minigames.md) e [identidade dos projetos](guia/produtos-e-artefatos.md) |
| Ranking, finais de carreira e de vida, retrospectiva | [Ranking e finais](guia/ranking-e-finais.md) |
| Encontro e namoro com Joice | [Um convite](roteiros/favores/22-um-convite.md) |
| Relevância da energia e regras para balancear | [Diagnóstico de energia](guia/energia.md) |
| Mecânicas, mapa, itens, estado e notebook | [Guia e blueprint](guia/README.md) |
| Como aparece o 10/10, onde procurar favores e como ouvir as faixas da partida | [Amizade](catalogo/integral.html#amizade), [pistas no mapa e na lista](catalogo/integral.html#pistas-de-favor) e [aparelho de som](catalogo/integral.html#aparelho-de-som) |
| Personagens, figurinos, cenários e recursos visuais | [Atlas HTML](catalogo/integral.html) e [guia de recursos](guia/README.md) |
| Música, ambiência e reações | [Guia de áudio](guia/README.md) e [audioteca](catalogo/audio.html) |
| Percursos, correções e limites verificados em dezembro | [Revisão do jogo de 12 de dezembro](validacao/revisao-2026-12-12.md) |
| Referência de testes e escopo de novembro | [Validação integral de 14 de novembro](validacao/revisao-integral-2026-11-14.md) |
| Teclado no itch.io, acessibilidade, continuidade de cena, mixagem e ideias para as três rotas | [Revisão de jogabilidade de 19 de novembro, com capturas e critérios de aceite](validacao/revisao-jogo-2026-11-19/README.md) |
| Feedback do playtest até S4 da Saúde, 21 capturas e evolução da jogabilidade | [Revisão e anexos](reviews/2026-11-14-playtest-jogabilidade.md), [direção proposta](design/2026-11-14-evolucao-jogabilidade.md) e [plano para o jogo inteiro](superpowers/plans/2026-11-14-evolucao-jogabilidade.md) |
| Evolução do celular, ajuda e identidades do elenco | [Convivência e celular](roteiros/convivencia.md) e [validação desta entrega](validacao/convivencia-chat-ajuda-2026-11-14.md) |
| Vozes do elenco: gravação de cada pessoa, fichas e como gerar uma fala nova | [Vozes](vozes/README.md) |
| Como simular uma revisão com objetivos de jogadores diferentes | [Personas e regras de simulação](PERSONAS.md) |
| Telas e ações do jogo | [Galeria de interações](catalogo/interacoes.html) |
| Cuidados ao trocar cenas, telas e imagens | [Aprendizados de manutenção](APRENDIZADOS.md) |
| Qual cópia abrir | [Base do projeto](../BASE-DO-PROJETO.md) |

## Usar como blueprint

As fichas dos roteiros identificam entrada, condições, escolhas, consequências e recursos. O guia descreve os sistemas que conectam esses elementos. O atlas permite conferir o material visual e suas referências. Use os três juntos: o desenho de uma porta não comprova acesso; a existência de um arquivo não comprova uso; um relatório de teste não substitui leitura e avaliação de ritmo.

Para expansões, preserve os identificadores de labels e variáveis salvas. Acrescente conteúdo aos registros existentes de lugares, agenda, contatos, favores e arte; mantenha as consequências no estado da partida. Antes de alterar o modelo, consulte os testes de compatibilidade em [compatibilidade_continuidade.rpy](../game/tests/compatibilidade_continuidade.rpy).

## Fontes e manutenção

- [game/script.rpy](../game/script.rpy): abertura, seleção da campanha e fluxo Saúde.
- [game/story/](../game/story/): cenas, cadeias das rotas e histórias opcionais.
- [game/data/](../game/data/): elenco, lugares, agendas, objetos e recursos.
- [game/logic/](../game/logic/): regras, estados e persistência.
- [game/tests/](../game/tests/) e [tools/](../tools/): testes no motor e verificadores estáticos.
- [Como manter o atlas](catalogo/INTEGRAL-LEIA-ME.md): geração e limites do inventário.
- [Como gerar o guia visual](../tools/guia/LEIA-ME.md): captura das cenas, textos e montagem da página.
- O [guia de manutenção](guia/expansao.md#persistência-e-continuidade) descreve a persistência no Ren’Py e a ordem de inicialização. A [verificação de compatibilidade](validacao/compatibilidade-saves.md) registra os testes com saves antigos.

`CLAUDE.md`, `AGENTS.md` e as convenções dos agentes orientam manutenção. Para o conteúdo atual, prevalecem o código e o guia acima.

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

A versão anterior do atlas e seus dados estão no histórico Git em `2e59e29d:docs/catalogo/_deprecated/`. A [matriz de localidades](catalogo/integral.html#lugares) substitui aquela consulta.

Os planos de refatoração e migração de junho de 2026 estão concluídos. Os registros desse período e as notas de migração descrevem uma versão anterior à adoção de três rotas e conversas locais. Para saber como o jogo funciona hoje, use o [guia atual](jogo-atual.md), os roteiros gerados e os testes da mesma revisão do código.
