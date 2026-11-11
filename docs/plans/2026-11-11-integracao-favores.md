# Produção e integração dos favores

Base canônica: `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`, main `01911e2`. A cópia sem `Renpy Projects` não participa desta entrega. Alterações preexistentes do autor devem permanecer intactas.

TodoWrite indisponível. Acompanhamento equivalente:

1. Concluído: inventário por roteiro, descrições das regiões e interiores, catálogo de produção e gerador permanente entregues por Claude.
2. Concluído como implementação inicial: 14 narrativas, núcleo de estados, posse, recompensas, acessos, retornos e hooks de mapa/inventário. Isso não equivale à validação completa das campanhas.
3. Concluído como produção inicial: 24 fundos, 40 sprites e 102 PNGs canônicos de objetos/artefatos entregues com manifestos. A cobertura dos caminhos usados e a revisão visual final ainda fazem parte do fechamento.
4. Concluído: matriz auditada de todas as etapas dos 14 favores e jardim nas três rotas, navegação real, HUD e documentação. O coordenador confirmou os três objetos em captura, corrigiu fila sobre a mochila e aviso falso de mochila vazia, com dois testes antes/depois. Preservação: 511 PASS; testes Python: 277 aprovados. Plano de CGs ampliado para 47 candidatos, com primeira onda de 14 bases, disponível no atlas. Não houve partida humana.
5. Concluído: lint/build final, implementação na main local (`62d115d`), pacote Windows 1.6.0-cidade e conferência de 1.149 arquivos sem divergências. Os 63 arquivos preexistentes e o trabalho separado de áudio foram preservados. Atlas integral regenerado; relatório em `docs/validacao/entrega-cidade-1.6.0.md`. Servidor de revisão encerrado, build temporário limpo, evidências necessárias retidas no X:; sem push.

## Evidências desta rodada

## Retomada após a queda de 11/11

Sessão restaurada no mesmo run `run_b68375908c15`, sem duplicar a integração ativa. O núcleo permanece com `ctx_b80138d42d4b`. A HUD entregue recebeu uma rodada adicional em `ctx_d69172bba183`: energia compacta, notebook e celular em diagonal, selo vermelho, coração verde e fila única de avisos. O worker entregou testes e capturas. A revisão de `inventory.hover` e `source.review_drift` foi concluída pelo coordenador: 511 verificações estáticas passaram e 15 testes do verificador passaram; 63 arquivos preexistentes do autor continuam intactos. Permanecem pendentes cobertura final das campanhas, reconciliação dos HTMLs e commit na main.

Rodada 1 auditada: nove favores concluídos nas três rotas. Rodada 2 reportada: 15/15 testes passaram, com foto de Joice no Corporativo ainda sem tempo e conversas finais corrigidas. A rodada 3 está em execução; aguardar resultados para fechar a matriz. Os três objetos realmente faltantes foram gerados, revisados e aprovados pelo coordenador (`campus_camera`, `jardim_tigela`, `pontes_caderno_amarelo`), com manifesto de objetos em 105 entradas; a ligação ao runtime foi solicitada ao núcleo e ainda precisa ser confirmada.

Astra entregou `game/story/favores/*.rpy`, `game/data/favores_historias.rpy`, `game/tests/favores_historias.rpy` e `docs/design/favores-integracao-narrativa.md`. Testes iniciais: 13 casos e 34 asserções. Após integrar o núcleo, o worker reportou 126 percursos narrativos e 405 asserções aprovados, depois 87 asserções de integração incluindo quarto, balões, portas e objetos. Lint reportado limpo. Ainda falta fechar a comprovação por campanha, save/load e rollback na matriz: os testes isolados não representam partidas completas.

A arte conta com 24 fundos revisados pelo coordenador, 40 sprites de pessoas e animais e 102 PNGs canônicos de objetos e artefatos. O produtor registrou zero caminhos P1 faltantes, hashes e bytes nativos válidos, nove saídas rejeitadas preservadas no histórico. A foto da Joice na mureta foi corrigida para manter a saia do figurino aprovado. A integração será reconciliada com os caminhos consumidos pelo motor; existência no disco não comprova uso ou qualidade visual em cena.

Os HTMLs continham estados contraditórios: integração das 14 histórias junto de trechos antigos dizendo que eram apenas propostas. A frente documental deve corrigir cada seção conforme a matriz e separar proposta, código implementado e comportamento validado. Navegação tem demo HTML disponível, mas a primeira auditoria foi estática; a rodada atual exige testes no motor.

## Recursos a conferir por história

Pedido adicional do usuário: ampliar a revisão de CGs para o projeto inteiro, as três rotas e os 14 favores, preservando a presença numerosa de Joice. Auditoria documental paralela em `ctx_b942f971eb8f`, com entrega em `docs/design/cgs-momentos-auditoria.md`; o coordenador reconciliará o plano principal e os HTMLs. Esta rodada planeja cenas com referências reais do roteiro, sem gerar ou inserir CGs ainda e sem bloquear a entrega de runtime já validada.

Variantes de expressão e roupa dos seis novos NPCs; personagens só por fala; cômodos e exteriores dos seis destinos; integração ao mapa e ícones; manhã/tarde/noite/chuva quando usados; objetos separados com foco/hover; presentes, empréstimos e documentos; versões dos artefatos e cenários depois de escolhas; recursos e falas dos retornos. A prancha de objetos e os cenários conceituais existentes não contam automaticamente como sprites e ambientes já integrados.

## Divisão

Claude descreve regiões e inventaria arte. Astra cuida da continuidade e integração narrativa. Sol cuida da lógica determinística e verificações. Codex gera imagens com image_gen; coordenador revisa fontes, integra e valida a entrega completa. Símbolos e notificação existentes são reutilizados. Nenhuma recompensa é concedida por consultar telas; conclusões dependem dos acontecimentos jogados e guardam as escolhas.
