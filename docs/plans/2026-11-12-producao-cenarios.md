# Produção e integração dos cenários

Autorizada pelo usuário em 12/11/2026, a partir do caderno de direção de arte. Base canônica: Renpy Projects/Requirements-Whisper. Escopo completo: fundos novos, revisão de bases, fachadas, transições e uso nas cenas; preservar abertura, mapa e três rotas.

1. **Conclu?do ? coordena??o:** auditoria dos fundos, produ??o, integra??o e revis?o independente consolidadas na main.
2. Conclu?do: ?ncoras, variantes, detalhamento, ocupa??o e CGs afetadas revisados, com originais preservados.
3. Conclu?do no escopo documentado: cenas, navega??o, estados, composi??o e testes localizados no SDK.
4. Conclu?do: HTMLs, invent?rio, matriz de 67 fam?lias e verifica??es documentais; ajustes finais do gerador cobertos por 32 testes.
5. Conclu?do tecnicamente: bindings, identidade de cen?rios, dire??o Compasso e restaura??o sonora do cinema. Audi??o art?stica continua como limite de valida??o, sem promessa de aprova??o subjetiva.
6. Conclu?do: commit principal cb9d801 na main local, cat?logo aberto no Firefox. N?o foi gerado novo pacote distribu?vel. Limites e tempor?rios bloqueados registrados no fechamento.


TodoWrite indisponível: este plano mantém uma etapa coordenadora em andamento. Workers têm responsabilidades separadas; integração controla runtime, documentação controla catálogo, arte divide transições/fachadas/ambientes. Não executar SDK concorrente. Originais e alterações preexistentes são preservados. O áudio pertence à sessão db38d49b-70e3-46c8-9412-cdf2bc2dba63, autorizada para coordenação.

Contagem do plano: 27 caminhos novos no recorte completo, mais R substituições condicionais das 9 imagens existentes; 36 caminhos finais nesse recorte. Esta contagem não cobre refinamentos adicionais dos fundos ativos que a revisão identificar.

## Inicialização dos workers — 12/11

As cinco tentativas ficaram bloqueadas antes da produção, em `agent_readiness`, pela revisão de hooks (`agent-hooks-review-prompt`). Nenhuma entrega de arte ou integração desta rodada está confirmada. A etapa coordenadora permanece em andamento, com este bloqueio registrado. Não foram feitas tentativas duplicadas nem aprovação automática do prompt.

- Documentação: task_ffaa083b0d09 / ctx_bdf538f24a7c.
- Integração: task_81e4170cbaec / ctx_379ca9f2a6b7.
- Ambientes: task_174bc9445e31 / ctx_9009012170d0.
- Fachadas: task_ffcf81bf6a1a / ctx_e5f39d209478.
- Transições: task_86a12d208e99 / ctx_a4ae10700961.

A entrega da mensagem à sessão de áudio ainda precisa ser confirmada; não foi presumida.

### Retomada autorizada — 12/11, 09:33

O usuário solicitou retomar as cinco frentes. A tentativa anterior de transições foi liberada pelo próprio Orca (`ctx_bdf538f24a7c`, terminal fechado confirmado). A repetição na mesma tarefa gerou `ctx_3b5f5ec89e79` e voltou a falhar em `agent_readiness`. A leitura do terminal confirmou: “Hooks need review”, um hook novo ou alterado; opções Review hooks / Trust all and continue / Continue without trusting. Nenhum hook foi aprovado automaticamente. O novo terminal permanece aberto para resolução pelo usuário. As outras quatro frentes não foram reiniciadas em cascata diante do mesmo bloqueio. Produção, integração e verificação continuam pendentes; nenhuma imagem nova desta rodada foi declarada entregue.

### Retomada após atualização do Orca — 12/11, 09:48

O CLI voltou a responder no caminho original. Conforme autorização explícita do usuário, a revisão interativa identificou e confiou somente no hook local detect-agent.sh (Edit|Write, imprime lembretes); o hook global já estava confiável. O painel confirmou Trusted. Os cinco terminais de inicialização fracassada foram liberados pelo Orca, com fechamento confirmado.

Foram reutilizadas as mesmas cinco tarefas:
- Documentação: ctx_6e473fbd9771, primeira rodada concluída.
- Integração: ctx_025ed6959295.
- Ambientes: ctx_2eb7c89a96a4.
- Fachadas: ctx_67db56c085b7.
- Transições: ctx_4717b221ae2e.

Para as últimas quatro, o Orca confirmou envio da tarefa ao terminal, mas ainda não observou o início do turno (`outcome_unknown`). Não reenviar nem duplicar: aguardar notificação de retorno conforme o recibo. Cinco frentes despachadas não significam cinco entregas concluídas. A coordenação continua como única etapa em andamento; revisão de arte, testes, integração final e commit continuam pendentes.


### Confirmações recebidas — 12/11, 09:55

Os quatro workers confirmaram recebimento da tarefa original e início: integração, ambientes, fachadas e transições. A documentação concluiu sua primeira rodada (29 hashes, 48 links, sintaxe JS e diff) e será retomada após entregas para registrar arte/uso/QA reais. Corrigido o mapeamento dos nomes para os IDs, que estava invertido no acompanhamento; as especificações recebidas pelos workers estavam corretas. Referência desta confirmação: msg_6b409d0862b7, msg_018d064e3520, msg_7d94a2aab10b, msg_cc463a33f431. Nenhuma imagem nova ou integração concluída foi confirmada ainda.

### Primeira fase de runtime — 12/11, 10:00

Integração informou módulos cenarios_novos em logic/data, ganchos de viagens/fachadas/clínica/visitas e suíte opt-in. Não é entrega final: faltam arte e ajustes de companhia/revisita/QA. Reservada janela exclusiva SDK para ctx_025ed6959295 após consulta de processos sem instância RenPy/jogo encontrada. Capturas com arte ausente não aprovam o resultado visual. Worker deve comunicar liberação da janela; testes ainda sem resultado nesta atualização.

### Primeiro lote de arte entregue — 12/11, 10:08

Transições entregou sete variantes novas e refinamento da base do ônibus (R=1 nesta frente), oito PNGs nativos 1536×1024, com originais e prompts/hashes em transicoes.json/md. O produtor inspecionou oito; coordenador inspecionou ônibus noite e escada dia, aprovando acabamento das duas amostras para integração. Restam crop/composição/comportamento no motor. Encaminhado ao integrador e reaberta documentação para antes/depois e estados honestos no HTML. Mudanças pequenas de luminárias entre dia/noite registradas como limite de continuidade. Pasta vazia X:/dev-tmp/requirements-whisper/transicoes teve remoção recusada pela política no worker; não contornar a recusa.

### Três lotes disponíveis — 12/11, 10:14

Fachadas entregou 12 PNGs (9 novos e 3 substituições com originais preservados). Ambientes entregou 11 PNGs novos 1672×941. Com transições, os 27 caminhos novos planejados estão entregues pelos produtores; há quatro substituições nesta rodada. Isso ainda não equivale a integração ou QA final. Os manifests foram encaminhados ao integrador com janela exclusiva SDK. Documentação retomada em ctx_9dc9e8f0f3d1, tarefa task_320a6be94b28, após dispensar aviso de atualização e reutilizar terminal comprovadamente ocioso; início confirmado. Revisão de fundos antigos adicionais e CGs dependentes continua pendente conforme triagem. Pasta vazia ambientes-20261112 também teve remoção rejeitada pela política; não contornar.

### Fundos antigos: produção explícita — 12/11, 10:25

A meta de 27 caminhos novos não encerra as fichas antigas do catálogo. Usuário reforçou escritório compartilhado; coordenador assumiu Saúde preservando geometria familiar refinada e Compasso com família própria de escritório alto, sem simples recoloração. Três follow-ups iniciados e confirmados:
- ctx_cee44bc06817 / task_8eb10e55f583: escritório Saúde manhã/tarde/noite/vazio/festa e nova família Compasso conforme consumidores; mapear CGs dependentes.
- ctx_19a4ea8f17cf / task_d94c38498f10: cozinha da república e estados de cinema ativos; preservar hotspots e evidenciar luz de projeção/conversa.
- ctx_107b8ca5c4de / task_ce2270cd70c3: trânsito manhã/tarde/noite ativos; matriz dos demais casos (café/copa, reuniões, telas/coworking/foyer/ateliê), distinguindo refino de imagem e composição por camadas.

Avisos de atualização do Codex foram dispensados sem atualizar o ambiente; retomados os mesmos follow-ups nos terminais comprovadamente ociosos. Nenhum desses refinamentos foi declarado entregue ainda. Arte não edita runtime/HTML/áudio. Integração continua com owner anterior. Casos legados sem consumidor não substituem correções dos ativos. Revisão final de CGs depende de salas definitivas.


### Identidade de lugares e áudio final — 12/11

Diretriz reforçada: rastrear arquivo/alias/localidade/prédio/consumidor, distinguindo compartilhamento legítimo do mesmo lugar entre rotas de reutilização incoerente entre lugares diferentes. Escritórios, cafés públicos, copas, cozinhas e reuniões devem receber famílias próprias quando necessário. Auditoria adicional atribuída a ctx_107b8ca5c4de e integração notificada; preservar geometrias/hotspots apenas onde pertencem à localidade correta.

Áudio passa a etapa final de conteúdo, depois da estabilização visual e narrativa, por pedido explícito do usuário. A revisão deve cobrir identidade sonora de cada lugar, horários, ocupação/atividade, momentos emocionais/CGs, transições e restauração de trilhas, evitando uma música nova automática para cada PNG. Coordenação com sessão de áudio autorizada; confirmar recebimento antes de presumir trabalho iniciado.

### Estado técnico e canal de áudio — 12/11, 10:38

Integração relatou primeira onda com 36 assets/hashes, lint limpo, 68 casos e 80 asserções aprovados, capturas e SDK liberado. Evidência nos manifests/relatório; ainda não equivale a aceite dos refinamentos subsequentes. Matriz auditoria-restantes.md disponível e encaminhada: distingue cafés de térreo/andar, copas e reuniões; as duas cozinhas narrativas são a mesma República, não duas residências.

Tentativa de contato direto com orcaTabId de áudio retornou terminal_not_found; nenhum envio confirmado àquela sessão. Listagem da base canônica não mostrou essa aba. Revisão de áudio continua pendente na etapa final; resolver endereço ativo da sessão antes de delegar, sem presumir produção em andamento nem modificar arquivos do agente de áudio.

### Produção por localidade ampliada — 12/11, 10:50

Trânsito ativo manhã/tarde/noite entregue com original/proveniência (transito.json/md), aguardando QA motor. Auditoria registra 163 ocorrências e 13 imagens; detectou quatro contextos de alimentação distintos além dos cafés. Novas frentes confirmadas:
- Cafés: ctx_f8c0f754c35a / task_eced9f5145d4, continuidade do auditor. Esquina, térreo Casarão, térreo Torre e copa interna Torre, preservando copa Polo.
- Reuniões: ctx_82d3fad6da38 / task_1a487cfc09c2. Casarão, Torre equipe e CAB; preservar Polo, revisar dependência U2.
- Refeitórios: ctx_adf52cd012c5 / task_4728f0610be4. Refazer Polo incoerente com função, novas famílias Torre/bandejão/copa interna Casarão (st_10), sem confundir com café público térreo.

Os dois novos workers iniciaram com recibo ready, mas a tentativa do Orca de exibir suas abas expirou; isso não é falha de produção nem justifica duplicar. Integrador recebeu endereços e pode alinhar nomes diretamente. Escalada de integrador parado ocorreu enquanto aguardava arte; resposta autorizou espera sem concluir escopo amplo. Etapa coordenadora permanece única em andamento.

### Cafés e CGs dependentes — 12/11, 11:04

Dez fundos de cafés entregues e enviados ao integrador; documentação em nova rodada ctx_21eccc1030c7. A auditoria documental dos 47 assets anteriores conferiu 83 hashes/68 links e apontou captura de ônibus 19h→19h apesar de20min; integrador acionado para separar defeito de fixture de defeito temporal e corrigir evidência/teste.

Com salas correspondentes definitivas, iniciadas duas revisões de CGs sem ownership conflitante: ctx_e0d0d87f61b8 (task_4db5cf47b5e7) S1/S4/C1/C2/C3; ctx_e87a8448120a (task_9bbd176a54a1) J2 café/U2 entrevista. Preservar originais, pessoas, roupas, fatos e contexto; atualizar arquitetura/luz/câmera conforme fundos novos com image_gen, registrar cada revisão. Sem edição de runtime/áudio pelas frentes de CG. Áudio segue após estabilização visual.

### Documentação consolidada parcial — 12/11, 11:11

Catálogo de cenários registra 64 saídas (incluindo refeitorios), 64 cards únicos e 72 links verificados pelo worker; não inclui ainda CGs em produção nem a variante de chuva noturna solicitada. Documentação recebeu tarefa de sincronizar também integral.html, sidequests.html e navegacao.html, preservando geradores e distinção entre código integrado, arte entregue e QA motor da revisão vigente. Não repetir capturas históricas como evidência atual.

Variante cafe_esquina_chuva_noite explicitamente atribuída a ctx_e87a8448120a após consumidor de favor noturno confirmado; não restringir horário para contornar falta de arte. CG J2 deve respeitar horário/clima dos consumidores sem chuva universal. Integração continua com SDK reservado; demais frentes sem SDK.

### CGs de escritórios entregues — 12/11, 11:25

Produtor entregou S1/S4/C1/C2/C3, cinco PNGs1672×941 com originais e manifesto cgs-escritorios. Encaminhados ao integrador (envio do produtor falhou, mas envio da coordenação confirmou msg_9327fef8d3c8) e documentação. C1 requer artefato real co_sgc_legado e QA de enquadramento no motor. Sete CGs afetadas possuem novas imagens mais J2 noturna; isso não encerra teste/integração. Solicitado estado e eventual manifesto parcial da cozinha/cinema, última produção original ainda sem entrega confirmada.

### HTMLs sincronizados — 12/11, 11:29

Documentação concluiu sincronização de integral.html, sidequests.html e navegacao.html com catálogo de cenários, agora com73 saídas incluindo CGs. Worker conferiu hashes/originais, links/renderização básica e23 testes isolados do gerador. Suíte completa30/31: falha de determinismo durante alterações concorrentes do checkout, ainda pendente de repetição em estado estável; não considerar suíte verde nem causa definitivamente encerrada antes dessa repetição. Regeneração final do inventário e teste de determinismo obrigatórios após congelar edições. QA final no motor, cozinha/cinema e áudio ainda pendentes.

### Cozinha/cinema: entrega parcial disponível — 12/11, 11:36

Produtor confirmou seis bases geradas/revisadas e manifesto-cozinha-cinema.json parcial: cozinha República tarde/noite e vista cozinha_noite; cinema acesa/escura/projeção. Relatório/hashes finais ainda em fechamento. Encaminhado ao integrador: projeção exige quadros autorizados em camada, blackout não representa filme, conversa não transforma fileiras em roda. Props mutáveis da cozinha continuam separados. Não promover entrega parcial a QA final. Após manifesto definitivo, sincronizar catálogo e conferir consumidores/CGs.

### Fechamento das fichas e pedido do telão — 12/11, 11:48

Cozinha/cinema entregou manifesto definitivo dos seis fundos. HTML ainda estava na rodada73 saídas: atualização e matriz exaustiva das24fichas originais atribuídas a ctx_ea4b25d58ea0 / task_cb8bc04799f6. Cada ficha deve ter decisão, localidade, entregas/consumidores/evidência, pendência e owner. Nenhuma declaração de todas resolvidas sem essa matriz e QA final.

Pedido novo do usuário: projeção com aventura épica/espacial original. Decisão coordenador: breve abertura opcional Maré de Estrelas, mantendo Portão e suas evidências como filme da missão. Três quadros originais em produção com ctx_45541ef930d3 / task_2089d1c6ea8f; sem copiar franquias ou afirmar longa indisponível. Integrador notificado para composição no telão, sessão/skip/retorno/rollback e luz de projeção, sem cobrança duplicada. Áudio dessa abertura será avaliado na etapa final junto das demais cenas.

## Cobertura das fichas originais — atualização documental de 12/11

A matriz exaustiva está em [24 fichas, decisões, consumidores, evidências e owners](../arte/producao-cenarios-2026-11-12/matriz-24-fichas.md), com [snapshot estruturado e hashes](../arte/producao-cenarios-2026-11-12/matriz-24-fichas.json). **24 rastreadas: 17 parcialmente atendidas, quatro intervenções sem entrega e três legados triados; zero fichas ativas encerradas integralmente nesta revisão.** Isto não invalida o QA amostral da primeira onda; impede estendê-lo a todas as demandas.

Cozinha/cinema entregou seis bases revisadas pelo produtor: quatro substituições com originais preservados e duas variantes novas. A produção acumulada soma **79 saídas, 71 fundos e oito CGs; 55 caminhos novos e 24 substituições**. Ver [manifesto](../arte/producao-cenarios-2026-11-12/manifesto-cozinha-cinema.json) e [contrato de composição](../arte/producao-cenarios-2026-11-12/qa-cozinha-cinema.md). Bases de projeção e jantar não encerram filme composto, plateia, props ou apoios. O título do curta é Quando a rua acorda; portão é seu primeiro quadro, não outro filme.

Pendências prioritárias: telas/camadas do coworking; foyer/cartaz/noite; ateliê/peça/retalho; Pontes/materiais de caderno; copa e reunião Polo (materiais, luz por horário e camadas); objetos/oclusão/poses campus; estados de cinema, overlay C1 e QA das CGs. As novas localidades não resolvem automaticamente esses slots. Preservar o reuso legítimo da República; não inventar cabine, portas ou exploração adicional.

Integração e QA: ctx_025ed6959295. Lacunas sem frente de produção explicitamente aceita ficam com coordenação para atribuição, não presumidas em andamento. Áudio continua na etapa final e contato antigo não confirmado. Determinismo final do inventário aguarda freeze do checkout; não executado nem encerrado por esta rodada documental.

### Cinema alternativo e lacunas finais atribuídas — 12/11, 12:06

Usuário corrigiu intenção: Maré de Estrelas deve ser filme alternativo em outra visita/dia, não abertura da missão Portão. Integrador relatou remoção integral do evento e opção em continuidade elegível da cabine semanas7–8 após retorno/acesso existentes;20min uma vez pelo dispatcher, flag apenas após3quadros, sem prêmio por saída/recusa. Relatou correção de encaixe do telão no motor (crop explícito do fundo e quadro centralizado preservando moldura); evidência cinema2/cine_quadro_portao_maior.png precisa inspeção coordenadora antes aceite final. Áudio solicita estados projeção/conversa do novo fundo e labels cinema_curta/cinema_abertura na etapa final.

Lacunas matriz24: Polo refino ctx_058bb3dfacc5; foyer/ateliê/Pontes iniciado ctx_f3a9e390c583; coworking3bases entregues por ctx_08378820c0a3, ainda faltam camadas por etapa. Integrador delimitou novos módulos isolados conteudos_localidades.rpy e testes para worker de conteúdo; task_59d8f426bb74 criada, retomada após aviso de atualização ainda em curso. Nenhuma edição concorrente nos consumidores autorizada ao novo worker; integrador mantém chamadas/SDK.

### Arte das lacunas finais e inspeção telão — 12/11, 12:24

Entregues foyer/ateliê/Pontes seis fundos e Aterro parque três horários, comunicados ao integrador. Worker de camadas confirmado ctx_23a0fb0ed56e; documentação atualizando lotes Polo/coworking/foyer-ateliê-Pontes/Aterro em ctx_7163fdaaa550. Ainda não declarar matriz encerrada antes conteúdo/QA.

Coordenador abriu captura cinema2/cine_quadro_portao_maior.png: conteúdo dentro da tela, barras laterais e moldura/parede livres, aceitando apenas essa amostra de encaixe. Pediu ao integrador trocar texto Pular abertura pelo termo da sessão alternativa no fluxo final e conferir impactos do crop explícito de bg_cobrir em outros hotspots/fundos. Relógio07h do fixture não comprova elegibilidade narrativa. Revisita Mare permanece separada da missão Portão.

## Quatro novos lotes — acompanhamento posterior à matriz inicial

Polo-refinos6, coworking-telas3, foyer-atelie-pontes6 e aterro-parque3 entregues com revisão das bases pelos produtores. Conferidos 18 hashes/dimensões/bytes nativos e dez originais preservados. A galeria soma **97 saídas: 89 fundos e oito CGs; 63 novos e 34 substituições**. A [matriz24 atual](../arte/producao-cenarios-2026-11-12/matriz-24-fichas.md) passa a **21 parciais, zero intervenções sem entrega e três legados triados**; zero fichas ativas encerradas integralmente. Contagens anteriores neste documento são históricas.

Camadas ctx_23a0fb0ed56e continuam em implementação e integrador ctx_025ed6959295 mantém SDK exclusivo. Polo tem noites justificadas pelo acesso, mas apoios/poses/vidro/oclusão precisam de QA; coworking tem telas neutras, não conteúdo funcional pintado; foyer/ateliê/Pontes aguardam cartaz/peças/materiais condicionais. Aterro é parque do POI existente, sem manhã produzida ou missão nova; areia estreita atrás da mureta não equivale a partida detalhada.

Coordenador inspecionou cinema2/cine_quadro_portao_maior.png: encaixe na moldura aprovado amostralmente; texto de abertura no fluxo alternativo encaminhado para correção. Maré de Estrelas muda para sessão opcional de revisita/outro dia, não abertura anterior à missão; preservar Portão/Quando a rua acorda. A entrega final dos três quadros de Maré ainda é aguardada, fora do inventário97. Freeze/determinismo e QA final continuam pendentes; nenhum SDK foi iniciado pela documentação.

### Correção de escopo dos filmes — 12/11, 12:29

Usuário esclareceu que Maré de Estrelas estava aprovado e desejava MAIS DUAS opções para outros momentos. Preservar Maré e Portão; produzir A Ponte das Nuvens (fantasia épica original) e Cidade Orbital (ficção científica original), três quadros por filme, na mesma frente ctx_45541ef930d3. Integrador notificado para programação/revisitas simples, escolha de filme e estado visto por título só ao concluir, sem repetir recompensas da missão ou custo. Não substituir Maré por esses filmes. Áudio segue revisão final das atmosferas dos três.

Documentação informou97 saídas (63 caminhos novos,34 substituições) e matriz21fichas ativas parciais+3legados. As quatro lacunas sem arte agora possuem entregas; fechamento ainda depende de camadas/QA no motor. Filmes não entram nessa contagem até entrega conferida. Código do módulo contextual entregue e encaminhado ao integrador para chamadas/testes.

### Canal de áudio localizado — 12/11, 12:37

Listagem global encontrou a aba db38d49b-70e3-46c8-9412-cdf2bc2dba63 no terminal term_46e4f647-7a6e-4ba2-a86c-e798df11559e, nome Pesquisar geração local de áudio. O erro anterior vinha de usar tabId como destinatário; a aba está registrada no clone antigo, por isso mensagem reforça base canônica Renpy Projects. Enviada solicitação de revisão final e confirmação de disponibilidade; não presumir trabalho iniciado antes resposta. Integrador confirmou consultas contextuais e testes de retorno/save/load/rollback/ocultação CG; portas ainda em validação. Três filmes terão etapas opcionais20min independentes com reentrada sem cobrança adicional se interrompidos, visto apenas ao concluir e sem recompensa técnica.

### Revisão de vida nos ambientes — 12/11, 12:49

Feedback visual do usuário reabre a aprovação de cozinha, copa, festa, coworking, ônibus e cinema. A etapa coordenadora em andamento permanece única; o fechamento espera esta revisão.

- Pendente: cozinha da República com louça, utensílios e café em apoios coerentes, preservando itens de missão separados; copa do Polo com apenas um micro-ondas, xícaras e avisos. Responsável: ctx_5f233e1f0587.
- Pendente: telas visíveis de trabalho no coworking, pertinentes ao GranaGo e à etapa, e letreiro legível do ônibus com destino verificado nos consumidores. Consulta em janela não substitui o conteúdo visual do ambiente. Responsável: ctx_9a56a628d0ef.
- Pendente: figurantes e monitores pertinentes na festa; variantes do cinema com público sentado, preservando a base vazia e a geometria de projeção. Responsável: ctx_c50e343fe49c.
- Pendente: integração, revisão de hotspots, horário, estados narrativos e continuidade com CGs após estas entregas. Dono de runtime: ctx_025ed6959295. Sem regenerar CGs indiscriminadamente.
- Pendente: reconciliar os HTMLs com as novas versões e evidências, mantendo originais e sem tratar imagens anteriores como aprovação final.

## Feedback posterior do usuário — em revisão, não aprovado

As comparações e capturas anteriores são histórico das versões entregues, não aprovação desta revisão. As frentes foram enviadas; nenhuma próxima versão foi declarada produzida. A contagem permanece 97 saídas documentadas e 21 fichas parcialmente atendidas/3 legados; não há fechamento de QA.

| Ponto | Feedback | Frente responsável | Próximo passo |
| --- | --- | --- | --- |
| republica-cozinha | A cozinha da República ainda parece vazia. | `ctx_5f233e1f0587` | Rever sinais de uso e composição; conservar identidade da mesma residência e estados de objetos. |
| copa-polo | A copa empresa_cafe tem dois micro-ondas, quadro vazio e falta de xícaras. | `ctx_5f233e1f0587` | Rever equipamentos, quadro e xícaras; comparar com a versão entregue e validar apoios/estados. |
| festa | A festa está sem pessoas e sem conteúdo nas telas. | `ctx_c50e343fe49c` | Rever presença e conteúdo de telas por evento, preservando personagens e continuidade com CGs. |
| coworking | As telas do coworking estão vazias. | `ctx_9a56a628d0ef` | Rever conteúdo visível nas telas por etapa; consulta em UI não encerra este feedback espacial. |
| onibus-letreiro | O letreiro do ônibus está ilegível. | `ctx_9a56a628d0ef` | Identificar o enquadramento/consumidor exato e revisar legibilidade do letreiro; não presumir revisão de todas as variantes já entregue. |
| cinema-publico | O cinema precisa de variante com público. | `ctx_c50e343fe49c` | Produzir/revisar variante de público coerente com o estado da sessão; não fixar presença em todos os usos. |

Após cada entrega, registrar versão e antes/depois, conferir consumidores e repetir o QA afetado. Uma substituição de arquivo não herda aprovação visual ou testes da versão anterior. Runtime, arte e áudio não foram alterados pela documentação.

## Auditoria ampliada de todos os fundos — em execução documental

A etapa1 acima permanece a única etapa coordenadora em andamento. Inventário cobre arquivos, registros e consumidores em todas as pastas, incluindo evolucao e favores, com exclusões explícitas de sprites, UI, artefatos e CGs. Cobertura visual será publicada como revisados/total e vinculada ao hash observado; alteração concorrente reabre a revisão da versão. Esta auditoria não gera arte nem altera runtime. Rastreio local (TodoWrite não exposto): inventário em andamento; inspeção e parecer por família pendentes; HTML e validação pendentes.

### Cobertura completa de ambientação — 12/11, 13:01

O usuário confirmou que geometria, luz e cores estão aprovadas: preservar essas propriedades e revisar TODOS os fundos quanto a equipamentos, decoração, sinais de uso, atendentes e figurantes. Auditoria visual completa atribuída a ctx_10e7e5f70806, com denominador explícito de arquivos/famílias e variantes, separação de ativos e legados e avaliação por imagem. Não limitar às 24 fichas anteriores. O documento deve separar proposta, produção e comprovação em jogo.

Filas complementares: ateliê (máquina de costura, ferramentas e moldes) e Pontes (desenhos e materiais) com ctx_de68ae07160a; escritórios ocupados Saúde/Compasso, exceto festa, com ctx_9a56a628d0ef; cafés públicos com vitrine e atendentes, após cozinhas/copa, com ctx_5f233e1f0587. Usar figurantes diversos sem inventar elenco nomeado onde não necessário. Preservar bases vazias para horários e cenas que exigem isso, não como padrão universal.

Festa e três variantes de cinema com público foram entregues pelo produtor, ainda dependem de composição no motor e continuidade com S4. SDK reservado exclusivamente a ctx_025ed6959295 para validação parcial das camadas e destas entregas; repetir somente a composição afetada por futuras bases finais. A etapa coordenadora continua em andamento, fechamento pendente.

### Entrega do inventário amplo de conteúdo

[HTML de todos os fundos](../catalogo/fundos-conteudo-auditoria.html), [relatório](../arte/auditoria-conteudo-fundos-2026-11-12/relatorio.md) e [fonte completa](../arte/auditoria-conteudo-fundos-2026-11-12/inventario.json): 724 imagens enumeradas,148 candidatos a fundo em67 famílias;148/148 inspecionados no snapshot,27 pares originais e sete variantes novas incorporadas durante a conferência. Sete legados e uma tela gráfica separados. As576 exclusões de CG/sprite/objeto/UI/artefato são explícitas; não significam arquivos ignorados.

A auditoria de conteúdo está documentada, não a produção de todas as correções. Permanecem os donos das três revisões ativas; nenhuma nova frente foi duplicada. Coordenação (etapa1, única em andamento) prioriza propostas de vitrines/atendentes, serviço/refeitórios, vida de escritório, desenhos/trabalho coletivo Pontes e continuidade das variantes; mantém geometria, cores e luz aprovadas. Não há aceite de composição/hotspots ou freeze. Mudanças posteriores ao hash observado reabrem a inspeção.

### Conciliação com a auditoria — 12/11, 13:17

Relatório e inventário de 148 fundos/67 famílias lidos pelo coordenador. Referência de execução: docs/catalogo/fundos-conteudo-auditoria.html. Onze artes de telas/trânsito/escritórios entregues em correcao-telas-transito.md; integração ainda pendente. Festa e cinema com público entregues; testes em andamento não equivalem ao fechamento de todos os ambientes.

Serviço e ocupação de bandejão/refeitórios Polo/Torre atribuídos ao produtor de filmes já concluídos (follow-up de ctx_45541ef930d3), sem concorrer com copas/cafés. Confirmar consumidores antes de produzir variantes e preservar bases vazias. Integrador orientado a revisar presença dos atendentes já existentes, cartaz do foyer, mural da sala comum e letreiros tarde/noite com base no inventário. Não gerar novamente ateliê diurno já corrigido; validar continuidade e uso. Atualizar pareceres por hash após cada entrega, sem perder os critérios do usuário e sem declarar toda a matriz atendida antes da evidência correspondente.

### Decoração adicional e atendimento — 12/11, 13:26

Diretriz explícita do usuário: não basta restaurar elementos removidos. Acrescentar decoração nova apropriada a cada lugar (pôsteres, quadros, plantas, louça, enfeites, utensílios e objetos diversos), preservando geometria, cores e iluminação aprovadas. Evitar o mesmo conjunto genérico em todos os espaços. Balcões em funcionamento sem NPC responsável existente devem ter atendente trabalhando; conferir elenco, horários e consumidores antes para não duplicar personagens. Estados fechados e cenas de solidão continuam possíveis.

Complemento enviado aos produtores de cozinhas/cafés, ateliê/Pontes, refeitórios, integração e auditoria documental. A auditoria deve registrar também oportunidades de enriquecimento, não somente perdas, e distinguir proposta, arte entregue e presença comprovada no jogo. Presença de Celina será verificada em todas as pastas e manifestos antes de decidir se falta arte; fala atribuída não comprova presença visual.


### Critério ampliado de identidade e atendimento

A etapa1 coordenadora permanece a única em andamento. O inventário e HTML amplo agora incluem decoração EXTRA apropriada, além da recuperação do que foi perdido: quadros/posters, plantas, louça e objetos que identifiquem cada lugar. Balcões abertos sem responsável existente precisam de atendente trabalhando; verificar a presença do NPC previsto antes de acrescentar outro. Locais fechados, cenas solitárias e bases vazias preservam seus estados. As propostas específicas são separadas de arte entregue e presença comprovada no motor; quatro arquivos alterados após o snapshot estão sinalizados para reinspeção, sem promoção de QA ou substituição de hashes históricos. Nenhum produtor novo foi aberto nesta rodada documental.

### Atendimento visual e acompanhamento — 12/11, 13:38

Auditoria documental atualizada com decoração adicional nas67famílias, propostas específicas em33; quatro hashes alterados permanecem sinalizados para reinspeção. Integrador entregou QA parcial e lint limpo13h28 (6107blocos/366menus/484imagens/125telas) e liberou SDK. Isso não fecha as artes ainda em produção.

Celina confirmada como personagem apenas por fala, sem arte nos registros e acervos consultados. Produção de sprite próprio atribuída a ctx_208418e85f53, preservando descrição do roteiro e padrão do elenco: roupa de atendimento e alternativa contextual, três gestos por roupa com consumidores combinados antes da geração. Integração deve conferir posição/oclusão do balcão e evitar figurante duplicada. Retrato e proveniência ficam com produtor, runtime com integrador. Ateliê/Pontes receberam extras decorativos segundo produtor; aguardam manifestação final e conferência em jogo. A coordenação permanece a única etapa em andamento.


### Ateliê/Pontes — reinspeção documental da entrega

Quatro bases de atelie-pontes-vida.json e quatro originais conferidos por hash e por comparação visual. Inventário e HTML principal/sidequests refletem materiais e decoração entregues, sem repetir a ausência anterior. Histórico preservado; variação local aproximada de 15 px no tampo traseiro e remapeamento do carretel registrados. Apoio, props, sprites e HUD aguardam QA no motor; outras artes seguem em produção, sem freeze. A etapa1 coordenadora continua a única em andamento.

### Letreiros restantes — 12/11, 14:11

Integração confirmou letreiros ilegíveis em transito_tarde e transito_noite. Correção localizada URBANO atribuída explicitamente a ctx_208418e85f53 depois dos seis gestos de Celina, preservando luz, clima e restante da cena. Manter originais/proveniência e conferir leitura em recorte16:9. Não duplicar produtor nem encerrar a família trânsito antes da entrega e validação dessas duas variantes.


### Serviço e vida nos refeitórios — entrega documental

Seis variantes ocupadas de bandejão/Polo/Torre entregues, reinspecionadas e adicionadas ao inventário: 154 fundos em 67 famílias, 730 imagens enumeradas. Bases vazias preservadas; QA motor e textos de cardápio/devolução pendentes. A troca vazio/ocupado também muda decoração, a validar pelo integrador. Letreiros transito_tarde/noite continuam ilegíveis, em fila ctx_208418e85f53 após Celina; manhã entregue não fecha a família. Etapa1 coordenadora permanece a única em andamento; sem freeze.

### Recuperação da frente de cafés — 12/11, 14:25

Worker ctx_5f233e1f0587 interrompido por Bad Request após salvar café de esquina chuva/noite/manhã. worker-show confirmou terminal existente live/idle; orientação de retomada enviada ao mesmo dispatch, sem criar tarefa ou produtor duplicado. Conferir arquivos e hashes antes de continuar; entregas parciais não são lote aprovado. Auditoria documental já registra seis refeitórios ocupados:154 fundos/67famílias e730imagens; cafés modificados durante inspeção aguardam reinspeção estável.

### Encaminhamento da revisão independente — 12/11, 14:34

Relatório revisao-fechamento-conteudo.md lido:67famílias/33extras,154hashes, sem aceite integral. Pontes sala comum e feira atribuídos ao revisor após conclusão de sua auditoria; laboratório/Farol ao produtor de refeitórios já concluídos, com verificação de lacuna real antes de gerar. Geometria, luz e cores preservadas; não repetir sala de fazer nem Compasso.

Integrador responsável por comprovar/resolver conteúdo funcional visível de cardápios/devolução, recepção clínica/academia/galeria, mostra/demo day e correspondência de tela projetada ao estado vivo das escolhas. Conferir S4/festa e apoios no QA. Propostas opcionais podem ser mantidas justificadamente; nenhuma pendência concreta deve ser descartada pela mera existência de PNG ou chamada de código. A etapa coordenadora única segue em andamento.

### Critério espacial das informações — 12/11, 14:43

Integrador reportou correção do estado vivo do coworking e informações de serviço/mostra/demo day implementadas como faixas de interface, ainda sem QA. Coordenação esclareceu: faixas são complementos de leitura/acessibilidade; não encerram pedidos de conteúdo visível em quadros, cartazes e telas dos cenários. Verificar superfícies reais e compor nelas quando apropriado; manter no relatório a distinção entre ambientação e UI. Divergência de monitores S4/festa exige avaliação visual e correção localizada se contraditória, sem inventar apagão no roteiro. Testes finais permanecem pendentes.

### Recuperação de Celina — 12/11, 15:03

ctx_208418e85f53 parou em Bad Request após salvar e visualizar celina_sessao_acolher; sprites anteriores também salvos. worker-show confirmou live/idle. Retomada orientada no mesmo dispatch: conferir arquivos/hashes, preservar artes prontas, concluir gestos restantes e depois letreiros tarde/noite. Não duplicar tarefa ou geração. Produção e QA final permanecem pendentes até relatório do worker.


### Pontes comum e feira — entrega revisada documentalmente

Seis caminhos PNG/cinco imagens únicas de vida-pontes-feira.json conferidos; noites Pontes compartilham hash. Duas substituições e quatro novos caminhos elevam o inventário acumulado a 158 fundos/67 famílias/734 arquivos, com novidades concorrentes listadas separadamente. Feira vazia e sala de fazer preservadas; aliases/textos contextuais/portas/props/atores/transições ainda precisam validação no motor. Etapa1 coordenadora continua a única em andamento; sem freeze.

### Recuperação confirmada e diagnóstico — 12/11, 15:18

Retomada antiga Celina repetiu Bad Request antes de avançar. Após inspeção do dispatch, worker-stop confirmou stopped/ptyKilled; mesma task_8a85e8273cf2 reaberta e iniciada como ctx_39b8f9182fe3. Novo worker confirmou quatro sprites salvos e recebeu ownership exclusiva para dois gestos restantes, retrato e letreiros. Não houve perda nem produção concorrente autorizada. Diagnóstico somente leitura dos logs atribuído a ctx_cb97fdff1b6f; causa ainda não comprovada, sem atualização de app/configuração ou credenciais. HTML da auditoria solicitado ao Firefox para acompanhamento.

### Entregas para QA consolidado — 12/11, 15:28

Celina concluída no contexto recuperado sem reincidência HTTP400: quatro poses preservadas, dois gestos restantes e retrato gerados; seis gestos no total. Letreiros URBANO tarde/noite corrigidos. Manifesto celina-transito-entrega.md registra evidência visual/alfa/dimensões/hashes. Laboratório e Farol: quatro variantes ativas produzidas, manifesto vida-laboratorio-farol.md com superfícies reservadas para conteúdo factual e complemento das placas físicas dos refeitórios.

Integração encaminhada ao dono runtime; documentação orientada a atualizar fontes e HTMLs com distinção entregue/integrado/testado. Produtor de cafés solicitado a confirmar lote estável ao finalizar escopo atual. QA consolidado autorizado com reserva exclusiva do SDK e conferência dos hashes das bases; ainda não é aprovação final nem commit.


### Celina/trânsito e laboratório/Farol reconciliados

Seis gestos e retrato Celina, dois letreiros URBANO revisados e quatro bases ativas laboratório/Farol entregues e reinspecionados. Placas físicas dos refeitórios implementadas no compositor, QA pendente. Inventário acumulado: 162 fundos/67 famílias/745 imagens; sete Celina classificadas fora de fundos, sem duplicação. Contexto novo Celina concluiu sem400, mitigação bem-sucedida sem causa raiz provada. Cafés aguardam entrega final; etapa1 coordenadora única em andamento, sem freeze e sem aceite final.

### Bases estáveis e continuidade final — 12/11, 15:43

Produtor confirmou16bases estáveis:6cozinhas/copa e10cafés, com atendimento e decoração. Autorizado integrador a reservar SDK exclusivo para QA consolidado dos fundos/runtime estáveis. Documentação reavaliará hashes concorrentes e atualizará estados com evidência.

J2 e J2noite ainda mostram vitrine/prateleiras vazias frente aos cafés novos: correção localizada atribuída ao mesmo produtor, preservando Joice, composição, gesto, roupa e iluminação. Composições dessas duas CGs serão verificadas após entrega; não congelar seus hashes antes disso. S4/festa permanece exigindo decisão visual concreta. Nenhum aceite integral ou commit neste ponto.


### Lote estável cozinhas/cafés reconciliado

16 bases existentes revisadas (6 cozinhas, 10 cafés), 12 divergências reconciliadas; nenhuma nova ficha ou validação motor adicionada à contagem. Matriz-estados-cozinhas-cafes.json separa produzido/revisado/validado. QA motor será iniciado pelo integrador. Correção localizada J2/J2noite enviada ao produtor, aguardando duas CGs; manter histórico sem promover continuidade. Etapa1 coordenadora segue única em andamento; sem freeze.

### CG S4 entregue; mostra em produção — 12/11, 15:59

S4 recebeu correção localizada dos monitores; manifesto cgs-s4-continuidade-vida.md/json preserva original/referências/prompts/hash. Produtor inspecionou elenco, gestos, roupas, câmera, bolo e iluminação; falta captura final da transição no motor. Tarefa recuperada do bloqueio de atualização do agente sem instalar nova versão. Variante mostra_auditorio atribuída a ctx_81e618cb1167 para mesa/suportes/persiana exigidos pelo roteiro, mantendo Demo Day intacto. J2/J2noite seguem produção separada. Documentação orientada a reconciliar estas entregas e manter QA pendente até evidência final.


### S4 — continuidade dos monitores

Correção localizada entregue e reinspecionada no hash dccebd1e050ffbdbbae7b96419cbbf140b5b3c84c5afe3d0045f02c78dc54fbe; original preservado. Transição final/captura motor pendente, sem promover evidência anterior. J2/J2noite e mostra em produção. Etapa1 coordenadora permanece única em andamento.


### QA parcial vida9–11 reconciliado

Janela15h44–15h59 concluída, lint15h55 limpo; resultados/escopo em reconciliacao-qa-vida9-11.json. Celina integrada, dez cafés vistos, conteúdo espacial e S4 final1/2 cobertos parcialmente; não campanha inteira nem áudio (dummy), sem QA web. J2/J2noite e mostra_auditorio em produção, áudio final e freeze/docdeterminismo/commit pendentes. Etapa1 coordenadora permanece única em andamento.

### J2 estáveis e janela final localizada — 12/11, 16:18

Duas CGs J2/J2noite entregues estáveis com continuidade de vitrine, louça, decoração e atendente (cgs-cafe-continuidade-vida.md/json). Integrador autorizado a reservar SDK exclusivo para captura normal/ampliada/retorno e mostra somente se respectiva arte estável chegar. Documentação recebe hashes novos; testes anteriores não certificam essas versões. Preparar lista seletiva de arquivos de cada frente para integração na main, preservando trabalho preexistente e áudio. Mostra, revisão de áudio e fechamento documental/Git ainda pendentes.


### J2 dia/noite — correção entregue, QA em janela própria

Duas CGs reinspecionadas e hashes atualizados, originais preservados. Testes anteriores não aprovam estas versões; aguardar evidência normal/ampliada/retorno do integrador. Mostra segue produtor; preparação de freeze documental não é freeze. Etapa1 coordenadora permanece única em andamento.

### Última arte recebida e fechamento — 12/11, 16:27

J2/J2noite aprovadas no QA vida12 (4casos/12asserções), lint16h21limpo e hashes estáveis. Integrador disponibilizou arquivos-runtime-integrador.json (118rpy para revisão seletiva, não autorização para incluir hunks preexistentes). Mostra entregue em caminho novo, preservando Demo Day; janela SDK exclusiva autorizada para composição/QA final e lint, seguida de liberação e relatório final runtime se não restarem pendências próprias.

Documentação convergindo fontes/HTMLs/matriz de67famílias/33extras, com renderização/links/determinismo após resultado final. Revisão independente somente leitura de direção/cobertura de áudio atribuída a ctx_1c0079bae132; sessão externa foi contatada mas não respondeu até aqui. Não modificar sua produção nem confundir testes dummy com audição. Commit seletivo na main aguarda evidências finais e preservação dos arquivos do autor.

### Fechamento documental — QA vida12/14 reconciliado

J2 dia/noite: 4 casos/12 asserções e lint16h21; mostra: suíte41/99, lint16h29 e quatro capturas selecionadas reinspecionadas. Nenhuma fila de produção/QA localizada dessas artes permanece. Inventário 163 fundos/67 famílias/746 arquivos, 33 extras originais rastreados na matriz-67-familias-atual; prioridades25P1/17P2/25P3 não são aceites. Duas copas internas ainda mostram bancadas vazias, extras não entregues; demais lacunas de comprovação estão discriminadas, sem inventar defeitos ou reabrir produção automaticamente.

Etapa coordenadora1 permanece a única em andamento até revisão das lacunas, áudio independente e commit seletivo. Ver preparacao-freeze-documental.md/json para hashes e lista atualizada. Limites: campanha inteira/web/áudio final não validados; nenhuma alteração de áudio nesta frente. Limpeza bloqueada de X:/dev-tmp/requirements-whisper/cenarios-integracao é responsabilidade do coordenador, não repetida aqui.

### Áudio: integração adicional e bloqueio de retomada — 12/11, 16:50

Auditoria confirmou1001arquivos íntegros, mas aliases novos/contexto dinâmico/Compasso e sessões de cinema precisam ligações de áudio existentes. Sessão externa notificada, sem alterar seu acervo. Correção foi encaminhada ao integrador, porém a retomada não iniciou: prompt de atualização foi ignorado, e o Orca continuou acusando agent-update-prompt; uma tentativa apresentou worker_identity_changed. Não declarar trabalho sonoro em execução ou concluído. Evitar novas tentativas cegas; resolver identidade/estado antes de atribuir edição concorrente. Diagnósticos ctx_f48ec540a938, ctx_bdbbc2eb4961, ctx_61b7c2c54f0d preservados.

Duas copas internas Casarão/Torre receberam atribuição de enriquecimento localizado ao produtor ctx_f5308beb11cf. Documentação sinaliza ainda cinco comprovações espaciais específicas a decidir (reunião Polo, sala campus, validação Saúde, abrigo Aterro e sessão Pontes); são ausência de evidência individual, não defeitos demonstrados. Fechamento seletivo de Git permanece pendente das decisões e correções reais.

### Retomada sonora efetiva e copas entregues — 12/11, 17:00

Duas copas internas entregues em vida-copas-internas.md/json, com louça e apoios livres segundo produtor; ainda requerem conferência st_10/co_07 no motor. Recuperação sonora: worker-release da tentativa ctx_f48ec540a938 confirmou released/closed_agent_terminal. Mesma task_8e58b37b6459 reaberta em terminal documental previamente confirmado idle; ctx_4a4911f43cae iniciou com recibo ready. Sem produtor sonoro duplicado. Ownership código/bindings/testes e SDK exclusivo; arquivos do acervo preservados. Registrar verificações e limites finais antes de atualizar hashes documentais e commit seletivo.

### Áudio técnico aprovado; seis composições finais — 12/11, 17:17

Correção sonora entregue:55testesCPU,39casosSDK/106asserções e lint17h11limpo;1028arquivos áudio preservados, mixerPCM avançando sem driver dummy, sem audição subjetiva. Revisão independente das correções atribuída a ctx_d1ba99488e31.

Últimos seis pontos concretos: variante copa_casarao_almoco para st10 (mesa de comida descrita no roteiro) com produtor ctx_1f91142871dc; runtime e evidências de pautaPolo, quadroCampus, apoioValidaçãoSaúde, exposiçãoAbrigoAterro, arranjoPontes e almoço com ctx_cbbf30186c71. Inspecionar consumidor antes de concluir lacuna, reaproveitar artes e compor fisicamente apenas o necessário; não abrir novos enriquecimentos opcionais. SDK exclusivo desse integrador, hashes/documentação final após evidências. Aceite artístico por audição continua limite separado, sem impedir registrar o que foi tecnicamente validado.

### Continuidade após troca de modelo — 12/11, 17:26

Usuário confirmou continuidade integral da orquestração, referências e liberdade criativa para preencher lacunas reais, revisar CGs afetadas ao final e áudio das novas áreas. Mantidos workers existentes, sem duplicação. Variante copa_casarao_almoco entregue com quatro pratos narrados; duas tentativas rejeitadas por deslocamento de móveis e terceira aprovada pelo produtor. Integrador ativo ctx_cbbf30186c71 recebeu a entrega para uso exclusivo st10 e QA com sprites; base vazia preservada. Arte estática não anima esvaziamento posterior, limite a conferir conforme roteiro. Revisão independente de áudio ctx_d1ba99488e31 segue ativa; etapa coordenadora única em andamento.

### Revisão independente do áudio concluída — 12/11, 17:31

Revisor confirmou150bindings e correções de identidade dinâmica/Compasso/projeção,1028arquivos preservados e evidências técnicas com hashes correspondentes; nenhum P1 residual concreto no escopo. Audição artística continua não realizada e cobertura de percursos é amostral, registradas como limites, sem encomenda de trilha porPNG. Revisor prepara agora lista seletiva de artes e proveniência para commit, sem tocar índice. Runtime/composições finais permanecem com integrador ativo; documentação final será regenerada após entrega estável.


### Encerramento da coordena??o ? 12/11

Commit principal `cb9d801` integra 809 arquivos selecionados na main can?nica. Os63arquivos do autor foram revalidados sem altera??es; pr?via de ?udio da outra sess?o permaneceu fora do commit. A corre??o UTF-16 do cat?logo e classifica??o Celina/J2 foram verificadas por32testes aprovados. Revis?es hist?ricas permanecem preservadas e explicitamente supersedidas; n?o constituem pend?ncias ativas do escopo entregue. Ver fechamento-coordenador.md para limites de teste e reten??o de evid?ncias.
