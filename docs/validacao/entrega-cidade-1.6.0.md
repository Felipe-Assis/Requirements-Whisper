# Entrega 1.6.0-cidade

Base canônica: `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`, branch `main`. Esta entrega integra o trabalho dos favores, HUD, arte e documentação; o trabalho de áudio de outra frente permanece separado.

## O que foi implementado

- Quatorze favores com convites, decisões, etapas, recompensas, posse, empréstimos, retornos e epílogo nas três rotas.
- Lugares e salas dos favores no mapa, portas entre salas, reservas, objetos de inspeção, pessoas por disponibilidade e objetos persistentes no quarto.
- HUD compacta com mochila, local quando declarado, notebook/celular em diagonal e selo vermelho, energia e relógio. Avisos de itens, amizade, favores, conquistas e mensagens compartilham fila; amizade usa coração verde.
- Arte necessária dos favores, incluindo câmera do campus, tigela do jardim e caderno amarelo. Arte gerada e uso no código são registrados separadamente no catálogo.
- Nova capa conceitual; original e estudo com Joice/Emily preservados. Título sobre base escura, com captura em texto normal e maior.
- HTML principal, favores e navegação atualizados; revisão ampliada de 47 candidatos para CGs e primeira onda proposta de 14 bases. CGs ainda não foram produzidas nem inseridas no roteiro.

## Verificação

O coordenador executou `python -m unittest discover -s tools -p 'test_*.py'` com stdout/stderr capturados: **277 testes aprovados**, saída 0. O verificador de preservação passou em **511 verificações, zero falhas e zero divergências**; sua própria suíte de 15 testes passou. A conferência dos 63 arquivos preexistentes do autor encontrou zero alterações.

No SDK 8.5.3, os workers registraram lint limpo; 126 percursos narrativos; integração de favores; testes da HUD (8), colisões (8), favores (7), conquistas (4), navegação independente (8) e campanhas até o epílogo. A rodada final foi auditada: **todas as etapas dos 14 favores e do jardim, nas três rotas**, incluindo variantes da foto, save/load e rollback conforme a [matriz](favores-matriz.md). Não houve partida humana.

Depois do ajuste de contraste do título e da versão, o coordenador executou `capa_menu_principal`: **2 casos aprovados**, texto normal e maior. As duas capturas foram revistas e estão em `capturas/capa/`.

A revisão de captura da mochila encontrou dois defeitos: avisos cobriam o modal e o texto de mochila vazia ignorava os itens dos favores. O novo teste `hud_faixa_colisoes::mochila_pausa_fila_e_reconhece_itens_de_favores` falhou antes da correção e passou depois nos dois tamanhos de fonte (**2 casos, 6 asserções**). A fila agora pausa na mochila, contatos e menus; não perde os avisos enquanto essas telas ficam abertas. O texto vazio só aparece quando não há itens comuns nem de favores. A captura com os três novos objetos confirma que os sprites carregam; sua primeira versão ainda contém os avisos do defeito e não deve ser usada como exemplo de layout final. As capturas `hud_mochila_sem_colisao*.png` mostram o comportamento corrigido.

HTML: Playwright em 1440 e 390 px, sem rolagem horizontal no atlas e no catálogo; sem imagens quebradas na inspeção. Seis links do plano de CGs/capa responderam 200; inventário de produção renderizou 156 linhas, 169 arquivos entregues, 123 referenciados pelo código e zero recursos P1 a gerar. `node --check docs/catalogo/sidequests.js` passou.

## Limites mantidos visíveis

- Arte referenciada estaticamente não comprova todas as variantes vistas em partida. Algumas poses e objetos gerados ainda não são usados.
- Objetos dos interiores das rotas continuam em tela própria de inspeção; não há hotspots diretos em todo cenário. Há salas sem fundo noturno próprio, listas que cobrem parte da arte e portas ainda ausentes em prédios das rotas.
- CGs são planejamento. Não existe galeria de CGs implementada.
- Amizade máxima não dá benefício específico. A conquista Memória Viva tem requisito de amizade pouco claro e verificação única; a [revisão de amizade](../design/revisao-amizade.md) registra isso.
- Nenhum playtest humano completo, medição final de duração ou validação externa recente do chat remoto foi realizado.
- Os temporários cuja limpeza foi rejeitada automaticamente foram preservados, sem tentativas por outros métodos. O incidente de 37 capturas da auditoria está descrito na matriz; capturas do núcleo não foram removidas.

## Fechamento

Implementação integrada diretamente na `main` local pelo commit `62d115d` (`Integra favores, HUD e capa conceitual da cidade`). O build Windows executou lint limpo e verificação do ZIP, sem incluir testes, ferramentas, documentação ou saves. A comparação posterior encontrou **1.149 arquivos do jogo idênticos ao checkout e zero divergências**; apenas `build_info.json` e `script_version.txt` são metadados do distribuidor.

Pacote: `X:/dev-tmp/requirements-whisper/entregas/1.6.0-cidade/TheRequirementsWhisperer-1.6.0-cidade-win.zip`.

Executável extraído: `X:/dev-tmp/requirements-whisper/entregas/1.6.0-cidade/TheRequirementsWhisperer-1.6.0-cidade-win/TheRequirementsWhisperer.exe`.

SHA-256: `88a52dc1b419de7021108774c6a17e5c3e802b8f4cae0c5a935daea1531d8649`.

O servidor local de revisão foi encerrado. O build removeu sua pasta temporária própria; nenhum Docker foi usado. Evidências e snapshots do SDK permanecem no X: sob responsabilidade do coordenador para reproduzir a matriz. Os diretórios cuja remoção já fora bloqueada continuam preservados e documentados nos manifestos; nenhuma tentativa alternativa foi feita. Os 63 arquivos preexistentes do autor e as alterações da frente de áudio foram excluídos do commit. Nenhum push foi feito.
