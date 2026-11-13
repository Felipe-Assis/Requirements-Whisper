# Sete personagens de corpo inteiro — 13/11/2026

## Acompanhamento

TodoWrite indisponível nesta sessão; este plano mantém o acompanhamento equivalente.

- [concluído] Coordenação: contratos, produção, integração, revisão, HTML e implementação na main local, commit `7cac26b`. Fechamento e limites em `../reviews/2026-11-13-fechamento-elenco-copa-varal.md`.
- [concluído] Contrato de uso: 42 variações mapeadas por roupa, gesto, encontro e condições, em [contrato-cenas](../arte/corpos-favores-2026-11-13/contrato-cenas.md). Posicionamento final depende das artes.
- [concluído] Produção A: Dora, Iara, Lia e Guto — 24 sprites entregues, alfa e hashes conferidos pelo produtor; composição no motor ainda pendente.
- [concluído] Produção B: Dona Nair, Seu Ademar e Nina — 18 sprites entregues e conferidos pelo integrador. Uso no motor e resíduos de alfa ainda exigem QA.
- [concluído] Integração das 42 variações, preservando retratos, identidades e regras dos favores; QA final em `docs/arte/corpos-favores-2026-11-13/qa-integracao.md` supersede as pendências de composição acima.
- [concluído] Testes no motor: corpos 62/308, isolamento 11/36, avatares 16/79, presença 32/146, cinco testes CPU e lint 13h10 limpo. Revisão e consolidação finais do coordenador ainda pendentes.
- [concluído] Catálogos reconciliados com os 42 corpos, 18 sprites esportivos, duas CGs e 15 favores; fontes e provas por hash em `docs/arte/catalogo-final-elenco-copa-2026-11-13/`.
- [concluído] Consolidação seletiva: 331 arquivos integrados em `7cac26b`, preservando 63 arquivos preexistentes, a prévia de áudio externa e resíduos de origem não comprovada.
- [concluído] Varredura dedicada do jogo: baseline `continuidade-compat-base` integrada e pacote Git temporário redundante removidos; campanha-completa e demais trabalhos não comprovadamente descartáveis preservados. Auditorias globais entregues no X:; a outra sessão assumiu o restante da limpeza e Docker/WSL.
- [concluído] Limpeza seletiva do Docker: 18 containers temporários, 24 imagens sem consumidores e nove volumes de dependências/cache removidos; bancos e demais volumes preservados. Docker restaurado, 29 containers presentes e 27 em execução. VHDX não compactado: a elevação do Windows foi cancelada. Registros no X:, em `limpeza-global-13nov/docker/`.
- [concluído] Correções F1/F2: colega visível no jantar, fundos secos próprios para a Copa e vínculos de áudio preservados; evidências em `docs/arte/campeonato-2026-11-13/integracao/`.
- [concluído] Reancoragem inequívoca de 34 referências de áudio deslocadas por alterações de roteiro; apenas campos `source` alterados, 42 testes CPU aprovados, sem mudar falas ou sons.
- [concluído] Composição do varal corrigida por contexto de enquadramento, inspeção da série adicionada à folha existente e gates preservados. SDK: 44 casos/196 asserções, save/load e rollback aprovados. A leitura visual do reflexo continua ambígua; ver `docs/arte/varal-serie-2026-11-13/integracao/qa-motor.md`.
- [concluído] HTMLs e contrato de preservação reconciliados: 858 hashes, 2.931 links, 83 movimentos históricos e 543 verificações de preservação. Evidências antigas não foram promovidas a execução atual.
- [concluído] Triagem encerrada: suíte CPU final com 431 testes, zero falhas e um teste opcional pulado; lint final limpo. Correções de fixtures e âncoras documentadas, sem mudar áudio ou falas para contornar testes.

## Direção aprovada e decisões de execução

O usuário autorizou a produção após reforçar identidade visual e proporções. Os sete retratos e as CGs existentes são referências de identidade; Emily, César, Lucas, Daiana, Tainá, Otávio, Ingrid e Joice são referências de acabamento. Preservar faixa etária, rosto, cabelo, pele, acessórios e personalidade visual. Não inferir nova etnia ou biografia a partir da aparência.

Usar corpo inteiro com pés visíveis, anatomia coerente com o elenco, contorno desenhado e sombras simplificadas. Evitar cabeça grande, alongamento excessivo, acabamento fotográfico, excesso de volume ou realismo diferente do elenco. PNG com alfa verdadeiro; nenhuma substituição dos retratos ou CGs aprovados.

Cada pessoa recebe roupa base compatível com a CG/retrato e uma alternativa coerente para outro encontro. Cada roupa tem base e dois gestos distintos, incluindo expressão, gesto ou objeto pertinente. São 42 sprites previstos, todos com consumidor narrativo: não basta constar em galeria ou teste. Roupas de CGs existentes continuam coerentes com o momento em que aparecem.

Não converter a conversa por telefone em presença física. Retratos permanecem disponíveis para contatos remotos; corpo inteiro é usado na presença local. Evitar duplicação com retrato e CG, sprites sobre mesas, troca de roupa dentro da mesma conversa e personagens persistentes após sair. Não modificar critérios, recompensas ou custos dos favores para acomodar arte.

O contrato parte das falas e etapas reais. Se for necessário encontro adicional para a roupa alternativa, documentar uma breve retomada coerente com a fase e o local, preservando escolhas e consequências. O campeonato recebeu aprovação posterior e foi implementado em frente paralela, acompanhada em `2026-11-13-producao-campeonato.md`.

## Frentes e propriedade

Produtores alteram apenas imagens nos sete diretórios `game/images/characters/favor_<id>/` e seus próprios relatórios/manifestações em `docs/arte/corpos-favores-2026-11-13/`. Um integrador detém runtime, contrato narrativo e testes. O coordenador fecha HTML, revisão e commits após entregas estáveis. Trabalhadores compartilham o projeto e não devem reverter mudanças de outros.

Pasta única de produção: `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`. Preservar os 63 arquivos autorais e trabalho externo de áudio. Temporários no X:. O C: tem aproximadamente 500 MB disponíveis no início: conservar somente saídas escolhidas, evitar capturas redundantes e arquivar fontes geradas desta rodada em X: com hashes e referências. Não remover arquivos de outras sessões. Sem Docker ou novos worktrees.

## Verificação

Comparar proporções e renderização com sprites canônicos lado a lado. Conferir identidade com CG e retrato; dimensões/alfa, recorte, mãos, objetos, pés e consistência das seis variações de cada pessoa. No motor, verificar ordem e alcance dos gestos, roupas por encontro, ausência durante CG/narração/remoto, retorno, texto ampliado e superfícies de apoio. Catálogo separa declaração, uso estático e execução amostrada. Lint e testes proporcionais antes dos commits; não afirmar campanha completa nem novo executável.

## Contrato recebido às 11h14

As roupas alternativas entram em reencontros existentes, sem troca dentro de uma conversa. Nina retorna no Mercado; não será transportada para a confirmação no Prédio do Projeto. Ademar permanece participante do cineclube. Retomadas curtas de fala estão propostas dentro dos encontros existentes, com custos, semanas e consequências preservados. O integrador aguarda os dois lotes de arte; runtime intacto e SDK ainda não iniciado. A pausa do integrador é intencional enquanto os produtores trabalham, sem duplicação de tarefa.

Atualização 12h25: os 42 sprites foram entregues. B já tem consumidores integrados e quatro testes CPU aprovados; A entra agora. Janela exclusiva de SDK autorizada ao integrador dos sete; campeonato aguarda sua liberação e os uniformes revisados. QA deverá verificar resíduos de alfa e até 30 px de diferença de apoio entre poses de Guto. C: com cerca de 205 MiB livres; capturas e logs temporários devem ficar em X:, sem novo executável.

Atualização 13h42: integração dos sete concluída e SDK liberado ao campeonato, cuja arte esportiva também foi entregue. Limpeza dedicada do jogo removeu a baseline integrada `continuidade-compat-base` e pacote Git temporário redundante, liberando cerca de 3,5 GB no X:, sem alegar ganho no C:. Os 63 arquivos protegidos foram conferidos antes/depois. Relatórios de limpeza global estão em `X:/dev-tmp/requirements-whisper/limpeza-global-13nov/`; Portal/Sisdip preservados por ancestralidade não comprovada, auditoria dos demais repositórios continua com Haiku após falha de inicialização do follow-up Terra. Política global de fechamento worktree + Docker sincronizada nos arquivos do usuário, sem alterar o CLAUDE.md preexistente do projeto.
