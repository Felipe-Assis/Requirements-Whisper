# Qual cópia usar

O jogo completo e a entrega local ficam em:

`C:\Users\Felipe\Documents\GitHub\Renpy Projects\Requirements-Whisper`

Abra **Jogar.cmd** nessa pasta. O lançador informa a revisão e o SDK utilizados e recusa abrir outra cópia. A edição integrada mostra **1.3-integrada** no menu. Feche uma instância antiga antes de abrir a atualização: um jogo já aberto continua com o código carregado anteriormente.

A apresentação está em **docs/catalogo/integral.html**; pode ser aberta diretamente no Firefox. Inclui personagens, sprites, roupas, cenários, mapas, documentos, mecânicas, fontes e capturas do motor.

`Documents\GitHub\Requirements-Whisper` e `X:\dev-tmp\requirements-whisper\campanha-completa\worktree` são referências de outra evolução. O segundo tem mudanças não commitadas que não estão todas no pacote antigo. Não usar como destino nem apagar por presumir que tudo foi integrado.

Antes de alterar o jogo, confira `git rev-parse --show-toplevel`, `git status` e `git worktree list`. Um worktree de implementação deve pertencer ao repositório completo acima. Consulte [as decisões de integração](docs/recuperacao/integracao-adaptada.md) e [a revisão do doador](docs/recuperacao/revisao-doador.md) antes de portar uma funcionalidade. Preserve a abertura e as três rotas; novidade deve ler e atualizar o estado existente.

Confira também arquivos ignorados que afetam o jogo: esta pasta possui traduções antigas em `game/tl/english`, fora do Git, com avisos conhecidos no lint. Não apague nem trate esse material como parte da validação em português; a diferença está registrada no [relatório da edição integrada](docs/validacao/evolucao-integrada.md).
