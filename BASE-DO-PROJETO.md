# Qual cópia usar

O jogo completo e a entrega local ficam em:

`C:\Users\Felipe\Documents\GitHub\Renpy Projects\Requirements-Whisper`

Abra **Jogar.cmd** nessa pasta. O lançador informa a revisão e o SDK utilizados e recusa abrir outra cópia. A versão declarada em `game/options.rpy` é **1.8.1-epilogo**. Feche uma instância antiga antes de abrir a atualização: um jogo já aberto continua com o código carregado anteriormente.

A apresentação está em **docs/catalogo/integral.html**; pode ser aberta diretamente no Firefox. O [guia do jogo](docs/guia/README.md) e os [roteiros](docs/roteiros/README.md) explicam história, escolhas, navegação, recursos e regras para criar variações. Resultados técnicos ficam no [relatório de validação](docs/validacao/revisao-2026-12-12.md), separados do guia expositivo.

`Documents\GitHub\Requirements-Whisper` e `X:\dev-tmp\requirements-whisper\campanha-completa\worktree` são referências de outra evolução. O segundo tem mudanças não commitadas que não estão todas no pacote antigo. Não usar como destino nem apagar por presumir que tudo foi integrado.

Antes de alterar o jogo, confira `git rev-parse --show-toplevel`, `git status` e `git worktree list`. Um worktree de implementação deve pertencer ao repositório completo acima. Consulte [as decisões de integração](docs/recuperacao/integracao-adaptada.md) e [a revisão do doador](docs/recuperacao/revisao-doador.md) antes de portar uma funcionalidade. Preserve a abertura e as três rotas; novidade deve ler e atualizar o estado existente.

Os fontes locais antigos de `game/tl/english` foram preservados integralmente em um snapshot versionado e os blocos compatíveis passaram a ser rastreados pelo Git. A recuperação técnica não é uma tradução completa: os textos narrativos ainda estão em português. Consulte o [relatório de localização](docs/validacao/localizacao-continuidade.md).

Ao compilar a próxima edição, preserve os `.rpyc` que têm um arquivo fonte correspondente nesta cópia. Depois de mover ou excluir um roteiro, remova somente o compilado que ficou sem fonte no caminho antigo. O Ren’Py usa esses arquivos para conservar a identidade de falas e a retomada de saves. Não copie os compilados de um worktree recém-criado por cima deles. Veja a [verificação de compatibilidade](docs/validacao/compatibilidade-saves.md) e o [escopo da edição 1.4](docs/validacao/entrega-campus-1.4.md).
