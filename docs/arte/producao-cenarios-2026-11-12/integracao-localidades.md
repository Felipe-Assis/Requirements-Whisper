# Integração de localidades — segunda onda

12/11/2026 · task_81e4170cbaec · continuação de integracao-runtime.md.

Estado final às 16h30: runtime integrado com todas as entregas de arte recebidas, incluindo a Mostra. As seções abaixo preservam o histórico; o fechamento final prevalece.

Os escritórios Saúde e Compasso usam famílias distintas. Todos os consumidores corporativos de escritório, inclusive intermissões, foram remapeados. A posição local `compasso_posicao` conserva os transforms anteriores em outros fundos e coloca os personagens no corredor quando a cena usa a família Compasso. A captura sem interface confirma pés no piso e corpos livres dos tampos. Não foram movidos os ganchos das CGs.

Casarão, Torre e CAB agora têm reuniões próprias; o Polo conserva seu endereço. Cafés de esquina, térreo do Casarão, térreo da Torre e copa interna da Torre têm identidades separadas. Visitas públicas de outras rotas compartilham o fundo do mesmo endereço. Refeitório do Polo, refeitório da Torre, bandejão universitário e copa do Casarão foram separados. Noites de refeitórios atendem blocos já existentes até 19h30, sem ampliar horários.

As bases de café com poente só entram a partir das 16h; dia neutro vale antes disso e noite a partir das 18h. A mesma regra foi aplicada ao coworking, cuja manhã representa luz diurna neutra; st_18 às 12h foi corrigida. A chuva no café é contextual à preparação do retrato de Joice. J2 escolhe dia/noite sem matriz azul e o envelope já existente restaura o fundo na saída. U2 mantém o celular de costas. C1 usa o retângulo do novo monitor (960,176,540,360,1672,941), com o artefato SGC existente legível, sem conteúdo gerado novo.

As oito CGs revisadas foram capturadas com diálogo normal e ampliado. C1 deixa o monitor acima da caixa ampliada. Em J2 e U2 a caixa ampliada cobre objetos inferiores e parte das mãos; os rostos e o gesto principal de entrevista permanecem visíveis. A tecla de ocultar interface permite ver a composição inteira. Isso não é uma aprovação de todas as falas da campanha.

## Cinema e cozinha

A projeção inicial tinha erro real de encaixe: `Transform(fit="cover")` deixava o posicionamento vertical da imagem maior para a cena, enquanto o overlay supunha recorte central. `bg_cobrir` passou a recortar explicitamente o centro, e a camada da tela usa a área interna medida, com barras laterais e conteúdo centralizado. `cinema1` preserva a falha; `cinema2` comprova a correção. A moldura, paredes e corredores ficam livres. A leve inclinação da tela é acomodada pela margem interna; os quadros não são esticados para a proporção larga da tela.

Quando a rua acorda mantém portão → toalha → frutas → ônibus, créditos e blackout, apenas durante a sessão. O ramo comentado continua exigindo autorização para a parte separada. A roda é uma conversa entre fileiras, sem afirmar que o fundo mostra cadeiras em círculo. Sala acesa serve à conversa, escura ao fim, e a base de projeção só aparece com um quadro. O cinema sem janelas não recebe filtro noturno.

Decisão posterior do usuário: Maré de Estrelas é programação alternativa na **revisita de continuidade**, semanas 7–8, sob o acesso e a janela existentes da cabine. Não entra no evento do favor. Pode ser recusado antes de começar ou encerrado em qualquer quadro; a visita mantém seu custo único de 20 minutos no dispatcher. Completar os três quadros registra `mare_estrelas_assistido` nas escolhas salvas do favor, sem recompensa técnica, amizade ou liberação da longa ausente. O registro é consultável na lembrança do cineclube. A arte ainda está sendo entregue e os testes de save/rollback aguardam os três arquivos reais.

A cozinha ampla tem noite própria e recorte explícito; panela e bilhete/tigela são condicionais. A panela passou ao fogão (610,502), e a tigela ao tampo lateral da pia (800,501), após inspeção da nova base; ambos usam âncora inferior. A câmera fechada continua compartilhada pelas três rotas.

## Verificações parciais

SDK 8.5.3 em janela exclusiva concedida pela coordenação; renderer angle2, áudio dummy. Nenhuma auditoria auditiva foi feita.

| Execução | Casos | Asserções | Resultado |
| --- | ---: | ---: | --- |
| localidades_cenarios | 9 | 30 | aprovado |
| escritorios_composicao, famílias | 16 | 0 | capturas aprovadas após ajuste local |
| corredor_sem_interface | 1 | 2 | aprovado e inspecionado |
| salas_localidades_composicao | 42 | 0 | aprovado; mosaicos inspecionados |
| cenarios_transicoes, revisão localidades2 | 12 | 36 | aprovado, chegada e cobrança verificadas |
| cinema_localidades, cinema1 | 25 | 35 | lógica aprovada; encaixe visual reprovado e corrigido |
| projecao_e_saida, cinema2 | 8 | 16 | aprovado e encaixe inspecionado |
| cozinha_apoios, cozinha1 | 2 | 2 | aprovado; captura precisou aguardar fim da transição |

A primeira execução das 42 salas excedeu o timeout de 5 segundos do teste; o setup passou a 20 segundos e a rodada inteira foi refeita. A imagem de viagem 19:00 → 19:00 era o primeiro instante do relógio animado: o fixture agora paga a viagem uma vez, verifica 19:20 e orçamento 100, e mostra o destino antes da captura final. Não foi alterada a cobrança da viagem para mascarar a captura.

Os logs/capturas brutos ficam em X:/dev-tmp/requirements-whisper/cenarios-integracao até a seleção final de evidências. Produção de imagens e proveniência pertencem aos manifestos dos produtores. Esta frente não editou PNGs, HTML, áudio nem fez commit. A matriz24, as novas camadas e o lint final ainda não estão declarados concluídos.

## Atualização após Polo

Os seis arquivos do Polo foram recebidos, conferidos por hash e integrados; o manifesto desta integração agora registra 57 saídas da segunda onda. `localidades_cenarios` passou com 10 casos/33 asserções, incluindo noite da copa/reunião e coworking neutro ao meio-dia. `reacoes_visuais` passou com 6 casos/48 asserções usando o transform local da Compasso. A altura menor é própria da perspectiva desse corredor; o teste mantém a faixa de altura das outras rotas.

As 18 capturas Polo/coworking renderizaram; a revisão identificou que o fixture de coworking ainda usava o par corporativo. O fixture foi corrigido para o par Startup e será repetido antes do aceite dessa composição. As capturas Polo noturnas foram inspecionadas com caixa ampliada. Os apoios da cozinha foram recapturados após 0,6 s de espera para não registrar um dissolve incompleto; duas imagens e duas asserções passaram.

`revisita_elegivel_e_cobranca_unica` verificou bloqueio antes da janela, acesso na semana seguinte e custo de 20 minutos sem duplicação em abrir/fechar a etapa. A recusa do filme foi reexecutada com o orçamento real `im_minutos` (a primeira versão do fixture tinha um nome de variável incorreto). `formatos_do_favor_preservados` passou nos três ramos, com 14 asserções: conclusão, formato, ausência de Maré na sessão original, autorização da comentada e longa pendente na roda. Uma tentativa anterior falhou no parse do teste por faltar `eval` na condição; o log foi preservado e a versão corrigida passou.

O alias de trânsito em st_18 às 14h20 foi trocado pela base neutra diurna, inspecionada. O ponto Startup agora enquadra o calçadão da própria orla, não um ônibus como destino. O Aterro corporativo ainda precisa de sua base de parque seco; o abrigo chuvoso existente não serve como substituto genérico. O produtor confirmou família dia/tarde/noite, pois a semana 4 permite 13h e a semana 8 permite 18h–21h. Integração dessa família aguarda entrega.

Evidências selecionadas em `evidencias-runtime-localidades/`: corredor sem interface, projeção antes/depois, monitor C1, apoios da cozinha e logs das rodadas. São evidências locais, não uma aprovação global da campanha nem do áudio.

## Revisão de integração: consultas, parque e programação

Aterro dia/tarde/noite foi recebido e integrado. O seletor usa dia antes das 16h, tarde até as 18h e noite depois, incluindo semanas 4 (13h), 2 (17h) e 8 (19h). As seis capturas `camadas1/aterro_*` mostram os labels reais; a captura noturna ampliada foi inspecionada com endereço e relógio corretos. Os seis arquivos foyer/ateliê/Pontes também foram remapeados para suas noites próprias; o manifesto da segunda onda reúne 66 bases/CGs conferidas.

Consultas contextuais foram ligadas em st01 (métricas), st15 (Kanban), st18 (lançamento), preparação/retorno do foyer, preparo/confirmação/retalho do ateliê e planejamento/relato/continuidade de Pontes. Toda troca de local limpa a consulta anterior. Os gráficos genéricos foram retirados da base do coworking pelo produtor; as demonstrações obrigatórias existentes continuam no roteiro. **Limite de aceite: as consultas usam UI e artefatos existentes; não há composição em perspectiva no notebook, cartaz na parede ou peça montada sobre cadeira. Esses requisitos espaciais da matriz24 continuam sem entrega.** A coordenação aceitou a consulta como interação e pediu manter explícito esse limite.

`localidades_cenarios` na rodada camadas4 passou com 15 casos/48 asserções, incluindo consultas reais, save/load de folha aberta, rollback, preservação de retorno, ocultação por CG e limpeza ao sair. Erros anteriores eram do fixture: leitura de scope antes da avaliação da tela, CG inicial ainda aberta e transição chamada durante uma interação do teste. Os testes foram corrigidos; não se alterou o motor de CG para contorná-los.

`favores_portas` produziu 36 capturas de passagens e verificou 180 asserções, mas quatro casos de foco por teclado excederam o timeout. Sem mudar a navegação, a repetição isolada de todos os 14 casos de teclado passou com 84 asserções (camadas4). Registrar a intermitência, não apresentar a primeira rodada como limpa. A porta do foyer foi inspecionada na captura ampliada e permanece dentro da porta central da nova arte. Avisos transitórios de favores aparecem sobre a UI nessa captura do fixture; não provam ocupação permanente do local.

A pedido posterior do usuário, A Ponte das Nuvens e Cidade Orbital se juntam a Maré de Estrelas como filmes alternativos independentes. A missão Quando a rua acorda e a visita original permanecem. Etapas `filme_mare_estrelas`, `filme_ponte_nuvens`, `filme_cidade_orbital`, após a visita acompanhada, semanas 7–8: 20 minutos por etapa, reentrada gratuita após interrupção, sem recompensa, marca assistido somente ao concluir. O teste parametrizado passou 3 casos/21 asserções de gate e custo único. Isso ainda não valida a exibição das imagens pendentes.

Hook de áudio para o responsável: `cinema_sessao(filme)` recebe os IDs acima sem o prefixo `filme_`; entra na projeção após a confirmação, sai tanto por cancelamento quanto por conclusão. `cinema_abertura` mantém o caminho Maré da visita original. Esta frente não altera arquivos de áudio; diferenciar as três atmosferas depende da integração do responsável.

Checklist atual: [x] endereços/horários e Aterro; [x] consultas e save/load/rollback; [x] passagens inspecionadas e teclado reexecutado; [ ] **em andamento: receber sete quadros restantes, alinhar legendas/IDs, inspecionar filmes completos e testar interrupção/save/rollback**; [ ] lint final e manifesto/evidências finais. SDK ainda reservado durante verificações.

Maré recebido em três imagens e inspecionado: nave, observatório e aurora conservam o universo visual; projeção final cabe na tela sem invadir a moldura. `cinema_localidades` passou 37 casos/85 asserções (mare1), incluindo saída antecipada, save/load e rollback de Maré. O envelope noturno apoia-se no balcão do foyer; o carretel noturno apoia-se na bancada esquerda do ateliê, ambos inspecionados em camadas5. `cenarios_novos` repetido: 15/39; `favores_historias`: 13/34; apoios: 2/2. Evidências selecionadas copiadas ao diretório versionável.

Lint parcial 12:39:35 está limpo: 6100 blocos, 366 menus, 474 imagens, 125 telas. Corrigiu-se a sintaxe do novo teste parametrizado (`click expression (...)`) antes dessa execução. Lint não comprova caminhos dinâmicos dos seis quadros ainda em produção. Restam os seis quadros de Ponte/Cidade, sua inspeção, a execução de `cinema_filmes_entregues`, confirmação do áudio pelo responsável e atualização final dos hashes/manifesto. Todo requisito espacial não entregue continua explicitado acima. SDK liberado para coordenação ao fim desta rodada; nova execução depende de janela exclusiva reconfirmada.

Revisão adicional recebida do produtor: o usuário autorizou louça/café/xícara ambientais na cozinha da República e xícaras/escorredor/avisos na copa Polo, removendo micro-ondas duplicado. Produção ainda em curso; os apoios runtime atuais da República foram comunicados ao produtor. Após entrega de `correcao-vida-cozinhas`, conferir hashes, posição dos objetos de quest e recapturar na janela SDK exclusiva. As capturas anteriores permanecem evidência da versão anterior, não aprovação antecipada dessa revisão.

## Nova rodada autorizada: presença e conteúdo no ambiente

A coordenação reabriu a revisão visual: consulta em popup não encerra o requisito de telas visíveis. Contrato enviado ao produtor coworking: camadas transparentes alinhadas à câmera, material de métricas/Kanban/lançamento/demonstração em perspectiva real, sem antecipar 1.0/quarta antes do lançamento. Implementação e QA aguardam confirmação técnica/arte; não há aceite dessa camada ainda.

Cinema: produtor confirmou três novas bases `cine_sala_acesa_publico`, `cine_sala_projecao_publico`, `cine_sala_escura_publico`. Uso acordado apenas no evento do favor, mantendo presença entre acender/projetar/blackout; `cinema_curta` será parametrizado. Visita à cabine, sessões alternativas e lembrança de cadeiras vazias conservam as bases vazias. Escritório Saúde festa receberá figurantes sentados discretos para conservar a quietude anterior à surpresa de scene15/S4.

QA previsto após entrega: camadas por estágio e luz do coworking com fontes normal/ampliada, ausência durante CG/artefato obrigatório/saída, save/rollback; três estados de público no evento e três formatos originais, ausência na revisita; festa com personagens e antes/depois de S4; nova louça/café da cozinha sem disputar os apoios de quest. Manifestos dos produtores substituem a revisão de hashes dos arquivos alterados, preservando a evidência anterior como histórico. SDK não será iniciado antes de nova reserva explícita.

Entrega filmes concluída pelo produtor: nove PNG inspecionados; Cidade Orbital agora explicita «Horas depois» no terceiro quadro. Os nove arquivos e as quatro saídas público/festa foram conferidos contra hashes dos manifestos. Runtime ainda aguarda janela SDK solicitada em msg_19f9e2e8baa7.

Correção do contrato de ocupação após orientação global: `cinema_sessao(filme)` (três sessões alternativas abertas) também usa público. Apenas a demonstração privada na visita acompanhada à cabine e as lembranças de cadeiras vazias usam vazio. Evento original conserva público em acesa/projeção/blackout. A suíte `cenarios_vida` foi preparada para comparar os três estados de iluminação e a projeção de quatro materiais no notebook em três luzes; ainda não executada.

No coworking foi implementada projeção inversa por homografia no shader, com transparência fora do quadrilátero informado pelo produtor, preservando proporção do artefato dentro do painel. Não altera PNGs nem cria texto factual por geração. Material de lançamento acrescenta 1.0/quarta só nessa etapa; a demonstração usa o protótipo existente, sem afirmar que é o resultado de execução da partida. A consulta ampliada continua necessária para leitura: a tela física tem dimensão pequena na câmera geral. Medidas finais e composição aguardam entrega/QA; não há aprovação antecipada.

Novos escritórios serão variantes `_ocupado`, preservando bases vazias para consumidores que as exigem. Ateliê/Pontes receberão vida fixa compatível com escolhas: materiais de estoque e trabalhos anteriores, não o resultado ainda não escolhido pelo jogador. Informado ao produtor o apoio do carretel para evitar sobreposição com a máquina de costura.

### Entrega parcial validada às 13h28 — telas, público e ocupação

Esta atualização substitui as pendências de implementação e teste descritas acima para filmes, telas do coworking e público. As três sessões alternativas estão entregues em nove quadros, com público nas sessões abertas e sala vazia apenas na visita privada à cabine. Os testes dos três filmes passaram (3 casos/24 asserções), sem marcar um filme assistido antes do fim. Os três formatos do evento original também passaram (3/14).

O notebook agora mostra o material contextual dentro da tela física, em perspectiva: métricas, Kanban, lançamento ou demonstração. Os 12 casos por etapa/luz passaram com 24 asserções; homografia (1/1) e salvar/carregar/CG/rollback (1/5) também passaram após corrigir o escopo do teste Python. A camada pertence ao cenário e fica atrás dos atores. Fonte ampliada pode cobrir a parte inferior do notebook; a consulta ampliada preserva a leitura do documento. Validação feita com ANGLE2 no Windows; shader ainda não validado no navegador.

O foyer tem cartaz dentro da moldura, atualizado conforme curta, roda ou sessão comentada e autorização efetiva. Seis casos dia/noite passaram com 12 asserções. Inspeção visual confirmou os cantos dentro da moldura e títulos legíveis; não se anuncia longa assistida na roda. Celina permanece sem sprite: inventário `favores-producao.json` registra explicitamente `sem_sprite`/`sem arte`, confirmado pela busca em favores, evolução e portraits. Atendimento visual do balcão está pendente de produção própria, encaminhada ao coordenador; fala não foi contabilizada como presença visual.

Seis variantes ocupadas de Polo e Compasso foram registradas e selecionadas em jornadas de trabalho e visitas à mesa/baia. Bases vazias seguem disponíveis nos encerramentos; noites ocupadas entram apenas em cenas explicitamente coletivas/plantão. A composição de 12 casos com fonte normal/ampliada passou. Inspeção de Polo diurno e Compasso noturno ampliados confirmou figurantes ao fundo, corredores e protagonistas separados. Festa Saúde foi inspecionada antes, durante e depois de S4: bolo e figurantes permanecem no cenário; a CG preserva o grupo principal e o retorno não duplica seus sprites. Teste 1/2 aprovado.

Louça, café e utensílios novos das seis cozinhas foram inspecionados. República com apoios de panela e tigela passou nos dois horários (2/2); capturas mostram contato com fogão/bancada e corredor livre. Nova regressão de localidades passou (15/48). Trânsito BOTAFOGO é exclusivo da chegada Startup; URBANO permanece no uso compartilhado, sem atribuir destino incompatível às demais rotas.

Lint de 13h28: sem diagnóstico, 6.107 blocos, 366 menus, 484 imagens e 125 telas. `git diff --check` não encontrou erro de whitespace. Logs e capturas selecionadas estão em `evidencias-runtime-localidades/`; hashes das saídas desta rodada estão em `manifesto-integracao-vida.json`. O manifesto anterior permanece como snapshot histórico, pois houve substituições posteriores preservadas pelos produtores.

Auditoria integral de fundos lida antes desta rodada. Decisões: manter bases de transições e galerias já funcionais; conservar estados vazios/fechados; telas e cartaz recebem conteúdo contextual; copas recebem utensílios sem atendimento comercial; cafés abertos e refeitórios em serviço precisam de atendentes/usuários próprios; recepcionista clínica e Malu usam seus personagens existentes, sem duplicata pintada. Cafés, refeitórios ocupados, ateliê/Pontes e Celina continuam em produção/decisão, portanto a integração global permanece parcial. Para refeitórios, noite aberta existe em Polo s2/s5/s6, Torre s2 e bandejão s5; fechamentos de outras semanas não autorizam esvaziar essas janelas.

### Próxima rodada preparada — 13h43

Recebidas e inspecionadas individualmente as quatro bases de ateliê/Pontes com atividade e decoração (`atelie-pontes-vida.json/md`). Máquina, moldes e tecidos são estoque; desenhos no varal são acervo anterior. O carretel coral mudou para `(875,449)`, tamanho `(60,52)`, no apoio traseiro livre: a posição anterior colidia com a máquina. A bancada variou cerca de 15 pixels na geração, conforme limite registrado pelo produtor. Teste de apoios ampliado para dia/noite; confirmação do contato no motor ainda pendente. Nenhum novo SDK iniciado após a liberação de 13h32, por orientação de aguardar artes estáveis.

Celina própria foi autorizada pelo coordenador e encaminhada ao produtor: contrato de seis poses, consumidores e limpeza em `contrato-celina-runtime.md`. Ainda não há registro de imagem ausente nem alegação de presença entregue. Cafés confirmados sem atendente nomeado: os responsáveis genéricos não duplicam Joice, mentora ou solicitante, que são clientes nessas cenas.

### Refeitórios ocupados recebidos e ligados

Seis fontes de `vida-refeitorios.json` inspecionadas individualmente e hashes conferidos. Registrados aliases com dimensões reais (Polo noturno 1671×941, demais 1672×941). Almoços scene11/co10 agora usam a versão diurna ocupada. `im_poi_bg` seleciona dia/noite e conserva os fechamentos locais de `im_dados(...)["fechados"]`, sem generalizar o fechamento de uma semana a todas as noites. Dez casos de seleção e doze capturas com fonte normal/ampliada preparados; ainda não executados. A decoração acrescida somente nas versões ocupadas pode variar ao comparar com a base vazia; não ocorre troca de ocupação no mesmo evento integrado. Cardápio textual não foi inventado nem incluído no PNG. Validação no motor segue pendente junto da rodada consolidada.

### Fechamento P1 em implementação após revisão independente

Revisão `revisao-fechamento-conteudo.md/json` consultada. Corrigida divergência factual do coworking: Kanban e lançamento físicos agora leem `artefato_vivo("startup")`; demonstração lê a cópia incorporada por `projeto_entrega("startup")`, inclusive sua ausência. Ambos atualizam após interação/load/rollback por DynamicDisplayable. Consulta do lançamento também usa o quadro vivo. Métricas continuam material apresentado pela equipe, identificado como tal. Teste com seleções divergentes preparado; nenhuma certificação apenas por aparecer no notebook.

Informações de serviço adicionadas como faixas de interface sobre a cena, sem editar a arte: refeições/oferta a consultar e devolução somente nos refeitórios abertos; horários demonstrativos/condição de confirmação da academia; consulta de peças únicas e reservas com Sérgio; orientação de cadastro/agenda na recepção clínica. Não são cartazes pintados em perspectiva. Testes de leitura com fonte ampliada, ausência no fechado e consulta sem progresso estão em `informacoes_cenarios.rpy`, ainda não executados.

Mostra ganhou faixa dos três cartões com crédito coletivo e a devolução explicitamente não observada; é retirada em todo retorno/cancelamento. Demo day exibe os números já pronunciados pela equipe a partir da apresentação, sem atribuí-los ao ensaio do jogador; não aparece sobre CG/modal e é removido no fim. A apresentação funcional existente (`projeto_painel`/prévia) continua responsável pela configuração realmente incorporada. Posições das faixas, sobreposição de sprites e leitura ainda exigem QA no motor.

S4/festa: capturas anteriores confirmam câmera complementar e retorno dos mesmos protagonistas, sem duplicação. Há diferença real nas telas: arte da festa acesa, monitores escuros na CG. Preservada como limite visual P2, sem inventar apagão no roteiro ou regenerar a CG nesta etapa. Apoio do bolo fica visível acima da caixa ampliada; carretel e novas bases ainda aguardam recaptura.

Dependências restantes: seis poses Celina/integração, cafés finais, letreiros, mural Pontes comum e feira aberta com noites acessíveis, conclusão do rastreio lab/Farol pelo outro produtor e QA consolidado após estabilização. Pontes/feira têm consumidores noturnos reais em blocos principais (Startup s6 e Corporativo s8); contrato enviado ao produtor, sem generalizar fechamento por relógio.

Correção após `msg_48b2d0c71a9c`: faixa UI não encerra ambientação física. Inspecionadas superfícies e implementadas camadas em perspectiva no quadro de cortiça da academia, TV da recepção clínica, folheto apoiado no balcão da galeria e projeção do auditório para demo day/mostra. Reutilizada homografia existente com dimensões da fonte para preservar o crop. Textos não criam vagas, compras, dados pessoais nem resultados novos. Camadas ficam atrás dos atores; teste do projetor e capturas de serviço preparados, ainda sem execução/aceite visual no motor. As faixas seguem como complemento legível. Mostra ainda exige conferir continuidade com a fala da seta fina/persiana e os cartões sobre a mesa: o slide não certifica esses apoios físicos.

Refeitórios: produtor consultado sobre superfícies para cardápio/devolução; faixa UI permanece insuficiente enquanto não houver placas físicas validadas. Laboratório/Farol: confirmados caminhos `laboratorio_dia/noite_ativo.png` e `farol_central_dia/noite_ocupado.png`; quadro/TV/mural reservados para conteúdo contextual. Noites têm consumidores reais (aula reservada e central nas intermissões); nenhum professor nomeado pintado ou total de operadores inferido pela contagem de figurantes. Novas bases/camadas ainda pendentes.

S4: decisão de simplesmente manter como P2 não é aceite, conforme revisão do coordenador. A diferença dos monitores exige comparar a nova composição no motor e corrigir camada ou arte localizada se persistir; sem apagão inventado. Permanece aberta no QA final.

Placas dos refeitórios implementadas após contrato espacial `msg_881495b58839`: oferta em parede/frontal de bufê e devolução no módulo indicado pelo produtor. Dois quadriláteros por família, compartilhados entre dia/noite, com dimensão própria do Polo noturno. São camadas no mundo, atrás de atores, presentes nos almoços e visitas abertas; bases fechadas não anunciam serviço. Texto restrito à oferta visível (arroz, feijão, legumes) e devolução de louça/bandejas. Nenhuma geração ou alteração de PNG. Posição/perspectiva e legibilidade, sobretudo placa distante da Torre, ainda precisam de captura no motor; faixa ampliada permanece como complemento.

Pontes comum/feira: seis PNG de `vida-pontes-feira.json` abertos individualmente e hashes conferidos. Noites reais de janela/plantão substituem os dois aliases com tint; os dois arquivos noturnos são cópias idênticas declaradas pelo produtor, pois representam a mesma sala/câmera. Feira ocupada é selecionada nas semanas 7/8 somente em blocos de visita permitidos; base vazia permanece fora deles. Texto do título foi composto na faixa física da feira. Aviso de planejamento/relato ocupa a área livre do mural Pontes apenas quando há conteúdo contextual do favor, sem marcar oficina realizada. Seis capturas e teste de bloco aberto/fechado preparados; ainda não executados no SDK.


## Rodada SDK 15h44–15h58 — últimas bases

Janela exclusiva autorizada por `msg_16af7158d783`. Renderer angle2, áudio dummy; nenhuma edição de áudio, arte ou HTML nesta frente. Snapshot `snapshot-qa-vida4.json` registra o começo da rodada; correções posteriores de teste/UI constam no código final.

Celina integrada com seis poses, pés medidos em y1514/preparo e y1511/sessão, retrato no mapa e limpeza ao sair/projetar. As seis composições foram vistas; save/load restaurou conferir no foyer. Laboratório usa bases ativas, quadro e monitor com a amostra fictícia de três lembretes antes/dois depois do cancelamento. Farol conserva aliases existentes e gatilhos de áudio: mural RN-07 e TV com estados públicos da amostra local da bancada, sem inventar fila ou SLA.

Dez cafés vistos individualmente: serviço/vitrine presentes, assentos dos personagens livres e luz/clima coerentes. Seis cozinhas permanecem nas entregas anteriores. Refeitórios, Pontes, feira, academia e galeria possuem conteúdo nas superfícies; leitura ampliada abre pelo botão Ler painel. QA corrigiu papéis fora de quadros, placas flutuantes e folha fora do tampo. O aviso deixou de cobrir a cena automaticamente.

Resultados desta rodada (não somar reexecuções como casos distintos):

- informacoes_cenarios vida9: 35 casos/39 assertions, incluindo seis poses, save de Celina, Farol somente leitura, laboratório, feira e leitura normal/ampliada.
- salas_localidades_composicao vida6: 78 casos de captura, que não substituem inspeção visual.
- cenarios_novos vida6: 15 casos/39 assertions, custo único, cancelamento, save/load/rollback e aula.
- localidades_cenarios vida7: 25 casos/68 assertions, endereços e horários das três rotas.
- conteudos_localidades vida8: 9 casos/28 assertions, quadro acompanha escolhas e demonstração preserva cópia incorporada até nova publicação.
- conteudos_localidades_visual vida7: 13 casos/38 assertions.
- cinema_localidades vida6: 39 casos/87 assertions, formatos originais, saída, save/load/rollback e apoios.
- cenarios_vida vida10: tela material 12 casos/24 assertions e save/CG/rollback 1 caso/5 assertions.
- cenarios_vida vida11: S4 antes/durante/depois 1 caso/2 assertions; três capturas vistas e monitores agora acesos em ambos enquadramentos.
- Lint15h55 limpo: 6109 falas, 366 menus, 492 imagens, 129 screens.

Falhas resolvidas: sintaxe `if eval` no teste; hide de tags dinâmicas passou a usar renpy.hide; scope lido antes do refresh no teste de troca de conteúdo corrigido com restart_interaction. Capturas vida4 de Celina estavam sem sprite porque o teste mostrava durante uma interação sem refresh: fixture vida5 corrigida. Não usar vida4 como evidência de presença.

Fontes PNG permaneceram idênticas entre início e comparação15h54. S4 posterior foi entregue com SHA256 dccebd1e050ffbdbbae7b96419cbbf140b5b3c84c5afe3d0045f02c78dc54fbe, vista e revalidada em vida11; única mudança de arte dessa fase atribuída ao produtor. Evidências selecionadas ficam em evidencias-runtime-localidades/vida9-* e vida11-*.

Pendências: J2/J2noite em correção localizada; mostra_auditorio aprovada pelo coordenador, aguardando variante com mesa/cartões e persiana, pois somente o slide não resolve o roteiro. Nenhuma alegação de campanha completa, QA web ou QA de áudio. A janela será liberada após registrar esta entrega parcial; solicitar nova exclusividade antes de executar SDK novamente.
## Continuidade J2 — janela 16h19–16h22

Autorização `msg_ccc45c87d6c7`. J2 diurna e noturna foram vistas na fonte, com continuidade de vitrine, louça, gravura e atendente em relação aos cafés. Quatro casos de `cafe_continuidade_decoracao` passaram com 12 assertions: dia/noite × texto normal/ampliado, entrada da CG e retorno ao fundo correspondente. Inspeção das quatro CGs capturadas confirmou rosto/reflexo/atendente livres; diálogo ampliado cobre mãos e parte da mesa como já documentado, sem cortar o rosto. A tecla de ocultar interface conserva acesso à composição inteira.

Hashes de duas CGs e dois fundos conferidos antes/depois sem alteração: `snapshot-qa-cafe-final.json`. Evidências `evidencias-runtime-localidades/vida12-cafe_cg_*`; logs `qa-vida12-cafe.txt` e `qa-lint-vida12.txt`. Lint16h21 limpo: 6112 falas, 366 menus, 492 imagens, 129 screens. Nenhuma edição de arte ou áudio.

`arquivos-runtime-integrador.json` lista 118 caminhos .rpy tocados nesta integração, distinguindo novos/modificados e hash atual. É lista para revisão seletiva; arquivos existentes são compartilhados e seus conteúdos anteriores não se tornam propriedade do worker. Não incluir PNG, HTML, áudio, capturas avulsas da raiz ou outros arquivos não listados por inferência dessa lista. O coordenador faz a consolidação na main.

Mostra ainda em produção: não foi ligada a arquivo ausente nem declarada aprovada. SDK liberado às 16h22; nova janela necessária quando a variante estiver estável. Temporários próprios em X continuam identificados e necessários até fechar essa composição.

## Fechamento — Mostra integrada, 16h30

A janela exclusiva final foi autorizada em `msg_16929a767a42`. `mostra_auditorio.png` foi inspecionada e seu SHA-256 confere com `mostra-auditorio.json`: 6f90a326a163d7268297fd1f67e3cde88788cbd1bd147fdfddd9383eaf3fc784. Evento e continuidade usam essa variante; Demo Day conserva sua base. Helena ocupa a esquerda, sem cobrir cartões, projeção ou acesso ao palco.

Os três cartões estão nas faces físicas da mesa e respeitam a ordem salva no preparo. A projeção começa com a promessa incorreta do roteiro e só muda depois da correção narrada. A opção da seta aumenta o percurso visível; nenhum formato inventa resultado de devolução. O botão de leitura oferece o conteúdo em tamanho confortável; as faces pequenas são deliberadamente resumidas. A camada sai junto com a cena e não concede recompensas por ser desenhada.

`informacoes_cenarios` vida14: 41 casos e 99 asserções aprovados, incluindo seis combinações de ordem/formato × fonte normal/ampliada, entrada, continuidade, saída, save/load e rollback da escolha. O rollback remove a decisão antes de confirmar novamente. A rodada preliminar vida13 também passou (6 casos/48 asserções). Lint às 16h29 sem diagnósticos: 6114 falas, 366 menus, 493 imagens, 129 screens. `git diff --check` passou; avisos de conversão LF/CRLF não são erros de conteúdo.

Foram inspecionadas capturas da promessa inicial, correção com seta ampliada, continuidade e leitura ampliada; quatro evidências vida14 estão em `evidencias-runtime-localidades`. Não se afirma inspeção manual de cada captura gerada. Os hashes de todas as entradas de `manifesto-integracao-vida.json` foram reconferidos sem divergência. A lista `arquivos-runtime-integrador.json` contém os 118 caminhos runtime e hashes finais para revisão seletiva do coordenador.

Não há pendência própria de implementação ou arte nesta entrega. Permanecem limites de validação: campanha inteira das três rotas não foi percorrida, navegador/shader web não foi testado e áudio foi desativado nas capturas. Nenhum arquivo de áudio foi editado; eventuais necessidades sonoras seguem com a sessão responsável. O SDK foi liberado ao encerrar esta janela. Logs próprios foram preservados em `qa-arquivo-runtime`. A política de execução bloqueou a remoção de `X:\dev-tmp\requirements-whisper\cenarios-integracao`; essa limpeza precisa ser concluída pelo coordenador. Capturas avulsas preexistentes no repositório permanecem intocadas. Sem commits pelo worker; consolidação na main cabe ao coordenador.
