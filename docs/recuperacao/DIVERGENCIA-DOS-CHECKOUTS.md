# Por que as duas cópias divergiram

Verificação em 09/11/2026. Ambos os repositórios configuram `origin` como `https://github.com/Felipe-Assis/Requirements-Whisper.git`, mas possuem diretórios Git e históricos locais independentes.

| Cópia | Main local no início da recuperação | Referência local origin/main | Situação comprovada |
|---|---|---|---|
| `GitHub/Renpy Projects/Requirements-Whisper` | `d6b9403b341b700b5cc899c1b53a4928ea640cfa` | Mesmo commit | Main igual à publicada no GitHub; 67 commits; 134 módulos `.rpy`; jogo completo |
| `GitHub/Requirements-Whisper` | `c934289eb9f59f41c167dbdf97abb8cc02fb0e62` | `c3ad02302a2ff1b2607ad17fa5e317967a9352da` | Referência remota em cache de julho de 2025; 11 commits locais; prévia construída sobre outra base |

`git ls-remote origin refs/heads/main` retornou `d6b9403b341b700b5cc899c1b53a4928ea640cfa` na verificação. Não foi feito push ou merge entre as duas cópias. A comparação das listas de ancestrais mostrou dois commits compartilhados, 65 exclusivos do jogo completo e nove exclusivos da cópia curta. O ancestral compartilhado mais recente é `c3ad023`, de 22/07/2025.

O status “ahead 9” da cópia curta comparava a main com sua referência remota antiga; não significava que ela estava nove commits à frente da main atualmente publicada.

Os reflogs mostram integração das rotas na cópia completa em 02/11/2026 às 12h57 e das intermissões/mapa às 20h43. Na cópia curta, as alterações ocorreram em 29/10 e 09/11 sobre o histórico antigo. O desenvolvimento de uma pasta não atualiza automaticamente a outra.

A sessão iniciou na cópia curta. O agente deveria ter verificado a base contra o remoto e a experiência descrita pelo autor antes de modificar a história. Ao não fazê-lo, ampliou a divergência. Testes sobre a cópia curta validavam aquela implementação, não a preservação do jogo completo.

## Decisão do autor

Usar a cópia completa em `GitHub/Renpy Projects/Requirements-Whisper` como base. Preservar alterações locais preexistentes fora de `game/`, que estava limpo na inspeção. Documentar o jogo completo antes de portar qualquer melhoria da prévia curta. A prévia fica como material de comparação, não como substituta da história original.
