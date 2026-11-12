# Copa do Casarão — almoço coletivo

- [x] Ler st_10, inspecionar base final e captura em jogo.
- [x] Preservar base e gerar variante; rejeitar duas saídas com deriva de móveis.
- [x] Inspecionar terceira saída, instalar bytes nativos e verificar dimensões/hashes.

Arquivo: `game/images/bg/copa_casarao_almoco.png`, **1672×941**, exclusivo de `st_10_almoco` (12h30–13h30). `copa_casarao_tarde.png` permaneceu byte a byte intacta. Backup, hashes e prompts integrais das três tentativas estão no JSON.

A saída aprovada acrescenta quatro travessas baixas na região aproximada x560–1065/y500–555 da fonte: arroz de forno, farofa de banana, salada de feijão-fradinho e bolo de cenoura com chocolate. Colheres e pratos de servir apoiados no tampo, com sombras de contato. Encostos dianteiros ocluem naturalmente parte dos pratos; sem alteração visual relevante da câmera, arquitetura, luz, decoração, corredor ou disposição dos móveis. Nenhuma pessoa adicionada.

Na captura existente, a caixa de diálogo começa abaixo dessa faixa e Tainá ocupa a lateral esquerda; o conjunto central permanece exposto. Outros sprites podem ocluir o buffet naturalmente. A checagem da nova imagem em execução cabe ao worker de runtime; não executei SDK.

Integração: declarar a nova imagem com as mesmas dimensões explícitas de `bg_cobrir(..., largura=1672, altura=941)` e usá-la somente em st_10. A base vazia continua para outros usos. Não editei runtime, roteiro, áudio ou HTML.

Limites: ingredientes miúdos são estilizados e não identificáveis individualmente na resolução de jogo. Fundo estático não representa o esvaziamento posterior da farofa; qualquer mudança por beat requer camada/troca do runtime. Não há garantia de igualdade pixel a pixel fora da edição. TodoWrite indisponível, checklist acima registra execução. Sem temporários extras; fontes nativas mantidas no diretório gerenciado do image_gen.

