# Fechamento da arte do elenco

Versão 1.4.4-elenco. Foram substituídos **57 arquivos atuais**: 18 de Joice, 21 de Rosângela/Sônia/Seu Ivo/Dona Célia e 18 de Joana/Rayane/Ítalo. A revisão preserva personagens, figurinos, poses e expressões; Rayane e Ítalo mantêm suas proporções. As 57 gerações e originais têm manifests individuais em `docs/arte/harmonizacao-{joice,elenco-a,elenco-b}-2026-11-10/`.

## Evidências

- 224 testes Python passaram com descoberta em `tools`. Incluem imagens, figurinos, procedência, contexto e catálogo.
- Ren’Py 8.5.3: suíte `figurinos`, 31 casos/32 asserções; `figurinos_expressoes`, 46 casos/184 asserções. Nenhuma falha. São testes focais, não uma nova partida completa.
- Inspeção `inspecao_joice::cinco_figurinos_em_cena`: 15 casos de captura passaram. Três amostras do motor estão em [capturas/harmonizacao-final-elenco](capturas/harmonizacao-final-elenco/).
- Contrato: 511 verificações estáticas, sem erro ou drift. Os hashes históricos permanecem no contrato; três revisões explícitas de arte de Rosângela ligam o hash original ao atual. O verificador exige documento e mantém a detecção de nova mudança não revisada; dois testes novos cobrem drift futuro e falsificação do original.
- A procedência de Rayane e Ítalo preserva todas as gerações anteriores. O teste agora percorre os elos de revisão até a geração inicial, conferindo o hash de cada original arquivado e rejeitando ciclos. As referências de geração de Bia/Lorena apontam aos snapshots antigos de Joana, mantendo os hashes originais.

Joice foi conferida em todas as 18 imagens sobre fundos claros e escuros; o elenco foi conferido em composições de navegador e comparado às referências aprovadas. Os testes de alpha não substituem a conferência visual. Gerações nativas foram copiadas sem redimensionar ou editar pixels localmente.

Os HTMLs [principal](../catalogo/integral.html), [sidequests](../catalogo/sidequests.html), [comparativo](../catalogo/estilo-elenco.html) e [plano](../catalogo/fechamento.html) distinguem arte aplicada e propostas ainda não jogáveis. A [documentação geral](../jogo-atual.md) descreve a campanha e os limites atuais.

## Limites e limpeza

Pacote Windows concluído, com lint limpo e estrutura conferida. Executável extraído em `X:/dev-tmp/requirements-whisper/entregas/1.4.4-elenco/TheRequirementsWhisperer-1.4.4-elenco-win/TheRequirementsWhisperer.exe`. Os 914 arquivos de jogo do pacote correspondem byte a byte à base canônica. ZIP SHA-256: `660762365a1604564dbc9cb066cd4e50d8db2936ce0da47eb140028c4c2ca2d0`.

Implementação integrada na main local em dd59dc3; inventário em 4fb539e. Worktree e branch de trabalho removidos após conferir estado limpo e ancestralidade. As 63 alterações preexistentes do autor foram preservadas por hash.

Esta rodada corrige arte e documentação. As 14 sidequests, os novos NPCs de cidade, Pingo, o gato e os dois novos looks de Joice continuam propostas. O chat remoto e a duração com jogadores não foram revalidados. Não houve Docker.

A revisão automática bloqueou limpezas recursivas de capturas e perfis de QA no X:, informando somente “blocked by policy”. As pastas de QA `harmonizacao-final-elenco-qa` e `harmonizacao-b-check` ficam identificadas para acompanhamento; não se tentou contornar o bloqueio.
