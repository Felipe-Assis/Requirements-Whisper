# Execução da integração e evolução

Direção aceita pelo autor em 09/11/2026. Complementa os planos de [três rotas](2026-11-09-integracao-tres-rotas.md) e [arte e mundo](2026-11-09-integracao-arte-mundo.md). Execução autorizada, com revisão entre entregas, sem nova aprovação geral.

Base: `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`, main `edfbbf6` ao iniciar este plano; runtime original `d6b9403`. O worktree usado para o catálogo foi removido. Doador preservado: `X:/dev-tmp/Requirements-Whisper/campanha-completa/worktree`. Não mesclar o doador inteiro: adaptar componentes às cenas, produtos e estados originais.

## Acompanhamento

TodoWrite não está disponível nesta sessão. Manter uma etapa em andamento.

- [completed] Consolidar direção criativa, cenários, objetos e dependências com os agentes.
- [in_progress] Preparar execução isolada e verificar baseline do jogo completo.
- [pending] Integrar notebook e documentos nas três rotas, preservando celular, conversas e registros.
- [pending] Produzir e integrar piloto de cenário com objetos clicáveis e ações de inventário.
- [pending] Integrar as três oficinas mínimas: cadastro Saúde, transações Trocado, chamados Farol.
- [pending] Ampliar escolhas persistentes, retornos dos NPCs e apresentação dos documentos.
- [pending] Expandir cenários, figurinos adicionais e atividades da cidade conforme os pilotos revisados.
- [pending] Revisar percursos, atualizar catálogo com capturas reais, integrar main local e limpar o worktree.

## Ordem e dependências

| Onda | Entrega que precisa funcionar | Trabalho em paralelo | Critério para avançar |
|---|---|---|---|
| 0 | Baseline das três rotas e ambiente de teste isolado | Inventário de fontes e preparação da arte | Distinguir falhas anteriores; abertura, mapa, mochila/chat e finais continuam acessíveis |
| 1 | Notebook com Registros, Documentos e Mensagens; primeira mensagem própria em cada rota | Piloto visual do quarto e revisão dos objetos existentes | Abrir/fechar e salvar/carregar não mudam amizade ou aprendizagem; nenhum documento de outra rota |
| 2 | Quarto interativo preservando o ritmo da abertura; um gesto concreto com item na cidade | Sala de entrevista Trocado e central Farol, mais consultório na primeira expansão | Mesmo item não é recolhido/usado duas vezes; fundo e objeto combinam; teclado e retorno funcionam |
| 3 | Saúde: cadastro/validação. Startup: exclusão/confirmar/cancelar. Corporativo: fechamento/RN-07/perfis | Um worker por rota, com contratos compartilhados definidos | Cada rota tem oficina e retorno próprio; Trocado sozinha não encerra a onda |
| 4 | Produto escolhido reaparece, inclusive visualmente; documentos revisáveis e retorno dos NPCs | Builder Trocado, reabertura Farol, revisão clínica | Decisões e pendências sobrevivem a save/load; falas não anunciam testes ou entregas inexistentes |
| 5 | Variações de hora/clima, figurinos e atividades opcionais | Lotes pequenos de arte e revisão das três rotas | Mesma identidade e mesmo lugar; sem calendário paralelo; aula/estágio/descanso usam tempo e energia existentes |
| 6 | Percursos completos e catálogo atualizado com implementação real | Revisão independente técnica, narrativa e visual | Lint, testes pertinentes, saves, acessibilidade, retornos e finais; commits integrados à main local |

O mapa original continua como navegação. Interiores são cenas e sublocais ligados aos seus pins. O começo continua no quarto; a escolha inicial leva a uma das três histórias, sem obrigação de completar três projetos.

## Atualização dos cenários

A arte nova pode melhorar materiais, luz, composição e acabamento dos cenários antigos. Preservar identidade do lugar não obriga a congelar sua qualidade visual. Tampouco uma imagem mais detalhada justifica trocar arquitetura ou introduzir outro prédio.

1. **Quarto da abertura:** conservar cama à esquerda, janela central e escrivaninha à direita; atualizar acabamento. Separar notebook, celular e demais objetos efetivamente interativos. A cena continua responsável por coleta, tempo e progressão; a tela devolve a ação escolhida.
2. **Sala de entrevista da Trocado:** dar identidade própria à sala de vidro no segundo andar do casarão; conservar esquadrias, pé-direito e contexto do prédio amarelo. Materiais da entrevista ficam em objetos separados.
3. **Central Farol:** atualizar a central do terceiro andar, baias, luz e instrumentos. A vista e circulação continuam de andar elevado, sem importar saída de rua da recepção doadora.
4. **Consultório da Saúde:** primeira expansão obrigatória depois dos pilotos, com fichas/prancheta coerentes com o atendimento. Não transformar ambulatório em laboratório de microscópios.

Cada lugar recebe decisão registrada: conservar, retocar, regenerar ou criar subambiente. Gerar primeiro uma composição-base revisável; somente depois derivar horários/clima. Não gerar dezenas de variantes de uma composição ainda inconsistente. `bg_cobrir` precisa receber dimensões reais da imagem.

## Direção de arte dos objetos

Fundo, objetos e personagens formam uma composição única. Conferir contorno, nível de detalhe, paleta, material, perspectiva, escala e direção da luz lado a lado. Uma prancheta detalhada de outro estilo não é aceita apenas por ter transparência.

- Fundo limpo, sem cópia pintada do objeto interativo. Objeto em PNG separado com alfa, apoio e sombra coerentes; UI/textos funcionais renderizados pelo motor.
- Definir perspectiva e posição antes de gerar. Variantes de luz mantêm geometria e coordenadas; objetos recebem iluminação compatível com a variante.
- Hover/foco: destaque discreto e nome curto. Sem faixa de botões sobre toda a cena. Teclado e lista equivalente dão acesso às mesmas ações.
- Áreas de clique acompanham a imagem visível e sua máscara, sem cobrir rostos, nome de fala, mochila ou relógio.
- Inspecionar não duplica custo de tempo; coletar/entregar é uma ação explícita. Salvamento e rollback preservam item, cena e retorno.
- Novos figurinos mantêm a pessoa original, inclusive rosto/cabelo/proporções, e somam-se às roupas atuais. Troca por dia/clima/ocasião, nunca aleatória ao trocar uma pose.

## Objetos com função e vida social

Priorizar poucas interações com consequência visível; não criar dezenas de itens decorativos sem uso.

| Item | Interação proposta | Entrada/saída e consequência |
|---|---|---|
| Garrafa reutilizável existente | Beber ou reabastecer em local adequado | Garrafa permanece na mochila; água muda de cheia para vazia. Feedback visual/textual; nenhuma recuperação infinita por repetir clique |
| Copo de água | Pegar na copa e oferecer durante pausa compatível | Entra ao pegar; sai somente ao aceitar. Recusa preserva item. NPC pode lembrar do gesto sem converter cada presente em ponto de amizade |
| Lanche embalado | Comprar/receber e compartilhar em cena de intervalo | Consome uma unidade ao aceitar; não usar dinheiro/loja como sistema novo sem necessidade narrativa |
| Caneta existente | Emprestar durante entrevista e recuperar ao fim | Marcar empréstimo e devolução; não perder item essencial nem bloquear a história. A pessoa que recebeu recorda e devolve |
| Prancheta/ficha | Inspecionar evidência e anexar ao notebook | Objeto físico pode ficar no local; evidência passa a documento próprio da rota, sem levar cadastro sensível ao chat |
| Recibo | Examinar valor/data e usar no ensaio Trocado | Evidência com origem; o mesmo valor em dois recibos não prova duplicidade |
| Crachá/aviso de acesso | Ler contexto de uma restrição | Complementa motivo já existente no mapa; possuir item não ignora autorização por personagem ou semana |

Primeiro gesto implementável: água no intervalo, usando garrafa existente e pessoa já presente. Copo, lanche e empréstimo entram quando houver arte/contexto e teste do ciclo aceitar/recusar/devolver. Não há combinação aleatória de todo item com todo NPC.

Regras: item recusado fica; item entregue sai; empréstimo registra destinatário e devolução; documentos digitais continuam consultáveis. A mesma oferta repetida não gera recompensa. Recusar água/comida não pune o jogador nem cria diálogo moralizante. Feedback usa mudança do ícone/quantidade e breve animação, acompanhado de texto acessível. Consumo não exige uso de água, comida ou compra para concluir o curso.

## Orquestração e revisão

Há quatro slots simultâneos nesta sessão: coordenador + até três workers. Usar tarefas independentes com ownership explícito; modelos de implementação/revisão com esforço alto. Ao terminar uma frente, reutilizar o slot para revisão independente ou próxima rota.

- Coordenador: contratos compartilhados, conflitos, estado de inventário, integração, catálogo e commits.
- Worker notebook: correspondência e telas do notebook, mais testes desses fluxos.
- Worker arte: arquivos novos, prompts/proveniência e comparação visual; não altera histórias ou funções compartilhadas sem coordenação.
- Worker QA: baseline e regressões; depois revisor das implementações. Oficinas ganham workers por rota quando os contratos estiverem estáveis.

Cada entrega passa por revisão de requisitos e código, correção e nova verificação proporcional. Testar com saves/perfil de teste próprios; não encerrar a partida aberta do autor. Não renomear defaults/labels antigos. Alteração deliberada em fonte/arte atualiza o catálogo após revisão; não apagar alerta do verificador apenas para fazê-lo passar.

O HTML diferencia implementação, demonstração e proposta. Novas artes só aparecem como entregues depois de existir arquivo real integrado; nova mecânica só como implementada depois de rodar no motor. Não declarar qualidade profissional apenas por lint ou testes estáticos.
