# Execução da evolução da jogabilidade

Plano: `docs/superpowers/plans/2026-11-14-evolucao-jogabilidade.md`.
Direção: `docs/design/2026-11-14-evolucao-jogabilidade.md`.
Autorização: autor aprovou o plano e pediu implementação orquestrada com Sol, Terra, Sonnet, Opus, subagentes e múltiplos workers. Data: 14/11/2026. Base inicial: `d350072`.

## Acompanhamento

TodoWrite não está exposto nesta sessão. Esta lista e as tarefas do Orca registram o andamento persistente.

- [x] Conferir autorização, plano, dependências e alterações preexistentes.
- [ ] **Em andamento:** implementar as frentes isoladas de código, audiovisual e arte, com testes e relatórios próprios.
- [ ] Revisar cada frente e corrigir achados antes da integração.
- [ ] Integrar as frentes, completar E8 e validar as três campanhas.
- [ ] Revisar o conjunto, integrar na `main` local e limpar recursos próprios.

## Orquestração e propriedade

Run Orca: `run_1468f91d1609`. Briefs e relatórios de coordenação: `X:\dev-tmp\Requirements-Whisper\evolucao-jogabilidade-20261114-coordenacao\`. Evidências úteis serão incorporadas aqui antes da limpeza. Worktrees são criados pelo Orca; alterações preexistentes na `main` não serão incluídas nos commits dos workers.

| Frente | Modelo solicitado | Responsabilidade | Estado |
|---|---|---|---|
| Continuidade | Terra (`gpt-6.1-terra`) | E2; E1 em documentos, checklist e narração | Parcial/falhou; continuação solicitada ao mesmo worker |
| Aprendizagem e agenda | Sol (`gpt-6.1-sol`) | E5/E6; E1 em janela e painel das noites | Implementação reportada; revisão independente em andamento |
| Dispositivos | Sonnet | E3/E4, abertura, tutorial, celular, notebook e objetos | Despachado: `task_c485113ad3ab` / `ctx_999dfb850d3d` |
| Audiovisual | Opus | E7, sons, vocalizações, emotes próprios e curadoria | Implementação reportada; revisão independente em andamento |
| Arte gerada | Codex Terra (`gpt-6.1-terra`) + imagegen | Bitmaps padronizados para objetos/emotes e lacunas reais das interfaces | Assets revisados e integrados; ensaio nos consumidores pendente |
| Revisão e integração | Coordenador + revisor independente | Revisão por frente e E8 | Pendente |

Cada implementador faz commits na própria branch e reporta evidências. O coordenador integra na branch principal local somente após revisão; sem push. Workers não iniciam outros reviewers ou subagentes para evitar duplicação. A revisão independente é disparada pelo coordenador sobre o diff completo da frente.

## Conferência prévia do plano

| Entrega | Consistência interna / encaminhamento |
|---|---|
| E1 | Corte e sobreposição exigem inspeção no motor; tarefas repartidas entre documentos (Terra), objetos (Sonnet) e noites (Sol). |
| E2 | Ordem de viagem, custo e save legado devem ser testados juntos; Terra possui os chamadores de chegada/retorno. |
| E3 | Retorno da tela só confirma rota ao candidatar; saves no menu anterior precisam continuar. Sonnet possui a abertura. |
| E4 | UI não altera estado por renderização; retorno de item e som dependem de mutação real. Sonnet possui os dispositivos. |
| E5 | Revelar ajuda não chama action nem marca tentativa; Sol deve adaptar testes que esperavam avanço automático. |
| E6 | Editabilidade deve corresponder a oportunidade real sem apagar acordos legados; Sol possui toda a agenda. |
| E7 | Curadoria, playback e impressão humana são evidências distintas. Opus implementa e relata limitações sem alegar escuta não feita. |
| E8 | Compartilhar componentes não comprova cobertura; inventário, percursos e revisão final após integração. |

| Entregas com arquivo/interface compartilhado | Decisão de propriedade / integração |
|---|---|
| E1/E2 | Terra possui cenas e continuidade; preserva labels e pontos de retorno. |
| E1/E3 | Sonnet possui `scene_1_quarto`; Terra não a edita. |
| E1/E4 | Sonnet possui notebook, objetos e transforms; Terra entrega necessidade de documento por interface existente. |
| E1/E5 | Terra possui material/checklist; Sol possui exercício e estado de aprendizagem; comunicar interface necessária. |
| E1/E6 | Sol possui `agenda_semanal` e ocultação/restauração da janela da noite. |
| E2/E3 | Portal em Sonnet; chegada em Terra. Conferir continuidade no conjunto. |
| E2/E4 | Retornos em Terra, UI/objetos em Sonnet; pequenas alterações coincidentes serão integradas explicitamente. |
| E2/E6 | Viagens em Terra, horários/reservas em Sol; não alterar orçamento sem conferência cruzada. |
| E2/E7 | Terra possui duração e chamadas de transporte; Opus possui motor de áudio/caudas. |
| E3/E4 | Mesma frente Sonnet, implementação sequencial dentro dela. |
| E3/E5/E7 | Sol possui `screens.rpy`; entradas de preferências de Sonnet/Opus em tela própria ou hook solicitado ao coordenador. |
| E4/E5 | Sonnet possui estilos `nb_*`; Sol consome e verifica layout integrado. |
| E4/E6 | Sonnet conserva destino Agenda; Sol conserva API de agenda. |
| E4/E7 | Sonnet emite eventos existentes de item/mensagem; Opus possui manifests e reprodução. |
| E5/E7 | Sol emite eventos semânticos de resultado; Opus implementa a família sonora e emotes. |
| E6/E7 | Não emitir som por consulta/calendário; preferência visual mantém propriedade do respectivo worker. |
| E8/E1–E7 | Integração e inventário final depois dos commits; nenhum worker marca E8 concluída isoladamente. |

Decisão: executar frentes em paralelo em worktrees separados, conforme o pedido explícito de múltiplos workers. A ordem linear do plano passa a ser ordem de integração; dependências de estado e API continuam sendo verificadas antes de aceitar cada integração. Custo se houver incompatibilidade: rebase/correção dirigida, sem sobrescrever trabalho de outra frente.

Decisão: considerar aprovada a direção e suas variantes reversíveis dentro da implementação. Protótipos e capturas serão produzidos para revisão concreta; não interromper o trabalho para pedir aprovação de cada cor, símbolo ou duração já delimitada pelo plano.

## Complemento: produção de arte via Codex

O autor pediu explicitamente orquestrar a geração de imagens para manter a padronização. A frente Codex de arte usa a skill imagegen e a ferramenta embutida, com referências do jogo; não usa fallback de API paga nem síntese durante a partida. Propriedade exclusiva: `game/images/evolucao/jogabilidade/` e `docs/arte/jogabilidade-20261114/`. Worktree: `C:\Users\Felipe\orca\workspaces\Requirements-Whisper\jogabilidade-arte-codex`.

Sonnet fornece o contrato de consumo em `sonnet-pedidos-arte.json`; Opus fornece o de emotes em `opus-pedidos-arte.json`, ambos no diretório de coordenação. A arte segue inventário → guia visual comum → piloto → inspeção → produção necessária → integração no motor. Referências, prompts, dimensões, transparência, estados e hashes ficam no manifesto permanente. Não considerar concluída a interface com fallback provisório quando já foi selecionado um bitmap final.

Pedidos recebidos do Sonnet: mochila aberta completa; notebook apoiado na mesa em manhã/noite, com mesma âncora e perspectiva. Portal, tutorial e molduras de dispositivos reutilizam marcas/arte atuais e screen language quando adequado; texto, botões e rótulos continuam nativos. Sonnet possui também `game/scripts/mechanics/arte_objetos.rpy` para corrigir `notebook_na_mesa`, mantendo seu identificador; Terra conserva as chamadas das cenas e comunica necessidades de integração.

Emotes continuam repertório cumulativo: pontuação, outros símbolos, rostos estilizados e balões podem coexistir. Opus possui semântica, curadoria e runtime; Codex produz os bitmaps necessários sem duplicar a implementação do renderer. Não gerar uma imagem apenas para substituir um ícone simples que já funciona de modo consistente em vetor/código.

Contrato de emotes recebido do Opus: 15 IDs curados (13 P1 e 2 P2), PNG RGBA 256×256, âncora centro-inferior `(128,244)`, contorno `#2b211c` de 9–11 px, sem texto essencial rasterizado e sem rabicho lateral. Destino: `game/images/evolucao/jogabilidade/emotes/<id>.png`. O piloto compara pontuação, rosto/gesto e balão antes de expandir os ilustrativos P1. Fallbacks do motor permitem desenvolver em paralelo, mas não substituem a integração dos assets finais selecionados.

### Primeiro retorno da arte — parcial, sem aceite

A tarefa `task_b9d3f439321d` / `ctx_a047704822b6` retornou `failed`, com piloto da mochila em `cc5ec44` na branch `Felipe-Assis/jogabilidade-arte-codex`. O follow-up `task_3d7b4faa1d3c` / `ctx_08ba4aba5360` já estava ativo no mesmo worker; a continuação foi encaminhada por esse dispatch, sem criar substituto.

Relatório: mochila RGBA 1024×1024 com o kit completo, mas 12 pixels isolados de alpha na borda; emotes rejeitados por halos e par de notebooks rejeitado por silhuetas diferentes. O coordenador abriu o PNG da mochila e confirmou a representação dos cinco itens; isso não constitui aceite de transparência nem validação no motor. Nenhum desses recursos foi integrado na `main`.

Decisão para continuação: notebooks devem partir de uma única base e variar apenas iluminação por edição, preservando perspectiva/silhueta/âncora. Emotes começam por piloto individual com transparência real e sem sombra/glow externo antes de expandir a família. Corrigir o alpha da mochila e registrar os checks. Não repetir geração independente de estados incompatíveis nem declarar a frente concluída com fallbacks.

### Piloto de emotes e correção do diagnóstico de halo

O worker produziu `a443360`: `surpresa.png`, `reflexao.png`, `riso.png`, cada um RGBA 256×256, com manifesto e folha a 112 px. O coordenador abriu `emotes-folha.png`, composta sobre fundo claro, escuro e quarto, e não observou halo visível nessas composições. O diagnóstico inicial do worker foi corrigido: RGB residual em pixels com alpha zero não é halo visível. A correção foi encaminhada para o relatório; há também strings UTF-8 quebradas no manifesto que precisam ser corrigidas pelo autor da frente.

Opus recebeu o piloto para conferir renderer/âncora/escala. Assets continuam sem integração na `main` e sem aceite final; a folha não comprova posicionamento acima das cabeças. Restante do repertório e par de notebooks continuam pendentes. Foi mantida a exigência de composição legível com sinais, rostos e balões coexistindo.

### Pacote de arte completo para revisão independente

A frente completou os 15 IDs de emotes, a mochila e o par de notebooks nos commits `cc5ec44`, `a443360`, `5464911`, `725a1da` e `4fef5dc`; o último corrige proveniência UTF-8. Emotes: 256×256 RGBA; notebooks: 900×659 RGBA, derivados da mesma base com edição de luz. O relatório informa que os 12 pixels esparsos da mochila têm alpha 1/255 e desaparecem na miniatura de 128 px. O coordenador abriu a folha completa dos 15 emotes e a composição diurna/noturna do notebook; não há aceite de posição/escala no motor por essa inspeção.

Foi preparada revisão independente Terra sobre todo o diff `02d33fc..HEAD` da frente de arte, com brief, relatório do autor, pacote de commits/diff, imagens e contratos. O revisor deve emitir veredictos separados de conformidade e qualidade. A integração dos assets e o ensaio nas telas/cabeças vêm depois dessa revisão; não aceitar a entrega como concluída em E8 apenas porque os PNGs existem.

Revisão `task_0ec85dcac249` / `ctx_30d82a657397`, HEAD `4fef5dc`: **SPEC aprovado; QUALIDADE aprovada**, sem achados Critical/Important. Menores a acompanhar no conjunto: consolidar o estado final de `direcao-inventario.md`; conferir contraste dos pequenos traços do emote de riso no escuro; conferir notebook/caneta da mochila junto ao resumo textual a 128 px. As margens de alpha não demonstraram corte visível. Pacote de assets liberado para integração; calibração/ensaio no motor continuam requisitos dos consumidores.

Assets integrados na `main` local pelos commits `06c0a2b`, `c5162c3`, `42ff263`, `26d017a`, `871ddfe` e merge da branch de origem, com `git merge-base --is-ancestor 4fef5dc main` confirmado. Revisão independente permanente em [arte-review.md](evolucao-jogabilidade/arte-review.md). Sonnet e Opus foram autorizados a incorporar a `main` em suas próprias branches após checkpoint para consumir os arquivos reais, sem cópias soltas ou substituição por fallback no aceite final. O worktree de arte ainda não foi removido: os consumidores podem precisar consultá-lo e existem os arquivos não rastreados `0` e `n` de origem preexistente a esclarecer antes de qualquer limpeza.

Contrato Sol → Terra: `escrita_evidencias_tela` associa `ESCRITA_PERGUNTAS` a trecho exato do requisito/critério em `escritas[eid]`; localizar trecho não marca checklist nem julga semântica. O documento de checklist permanece consulta, sem conceder aprovação. Sol foi orientado a usar a API semântica de áudio acordada, sem som duplicado pelo caminho legado.

## Evidências e limites

Há implementação e verificações intermediárias relatadas abaixo, mas ainda não há aceite integrado das três campanhas. Cada frente deve regenerar baseline e validar seu código. Não confundir os resultados documentais da revisão com validação de runtime.

### Revisões independentes de aprendizagem/agenda e audiovisual

Sol entregou E5/E6 e composição da noite em `ad16763`, `aa4e883`, `8c7d0d4`, `d1bd098`, com checkout limpo. Relatou 54 testes Python e 104 casos dirigidos no SDK passando, quatro casos SDL repeat adicionais e lint baseline/final limpos. A revisão independente Terra é `task_3470db43d8a0` / `ctx_5ceffa4a781e`; pacote do código cobre `983d1df..8c7d0d4`, com atualização documental posterior a conferir. Nenhuma campanha integral ou audição foi alegada. Hooks de Opus/Terra precisam de verificação integrada.

Limpeza Sol bloqueada por política: `X:\dev-tmp\Requirements-Whisper\sol-aprendizagem-agenda-20261114a` permanece com saves sintéticos e saídas reproduzíveis; evidências pequenas já estão na branch. O coordenador recusou repetir a exclusão em outro terminal como contorno e autorizou retenção identificada com responsabilidade/revisão no fechamento. A implementação pode ser revisada com essa pendência ambiental explícita, sem alegar entrega totalmente limpa.

Opus entregou `db5f3d1..83f4e0d` (incluindo merge dos assets da `main`): API semântica, regras vocais, 101 deixas curadas, 70 takes alternados, SFX originais, runtime de emotes, âncoras e 31 momentos nas três rotas/Joice. Relatou lint limpo, 72 testes Python, suítes de áudio/reação/emotes no motor e autopiloto das três rotas até epílogo sem erros. Trace acelerado/dummy comprova cobertura, não audibilidade/ritmo; escuta humana permanece não realizada. `tools/audio/test_bindings` também falha na base, conforme reprodução relatada.

Revisão independente Opus do audiovisual: `task_f888c925b350` / `ctx_b4ad32976f69`, intervalo `22a4737..83f4e0d`. Pendências de cobertura registradas para E7/E8: favores com tag genérica `favor_pessoa` e convivência ainda sem emotes; câmera precisa ser confrontada com a direção; hooks dos outros owners e catálogo final dependem da integração. Saúde S1–S4 ficou em 6,2 falas por reação na medida estática; outras partes em 13–14, sem impor a hipótese de densidade como quota. A curadoria precisa ser julgada também por contexto, especialmente os risos.

### Retorno parcial de continuidade

Terra reportou `task_ce48205da7bb` / `ctx_943efdd9a2f8` como `failed`/parcial, com commits `a36993d`, `f2072c1`, `21e32b2`, `bfbb804`, `52b2e44`, `8e083b2`. Implementou mapa por padrão, checklist consultável, duração/proteção de trajetos e primeira viagem nas três rotas. Relatou lint limpo, regressões dirigidas no motor e 16 testes Python passando. `intermissoes::transicoes_e_sons` falhou; não há aceite da suíte nem da frente.

Pendências declaradas: retornos S1/S2, 18 âncoras, documentos/narrações equivalentes e validações de acessibilidade/continuidade. A próxima rodada foi reduzida a diagnosticar a falha, fechar retornos S1/S2 e verificar custo/ordem de viagem no motor. Mantida a mesma frente; nenhum commit parcial será tratado como E1/E2 completos. Relatório detalhado no arquivo `terra-continuidade-report.md` da coordenação.

Continuação de Terra iniciada como `task_16681026ebb7` / `ctx_9974bbd1586f`, no mesmo terminal/checkout. Sua tarefa é o lote focado acima; as outras pendências permanecem abertas para rodada posterior, não foram descartadas.

Decisão narrativa para GranaGo S1: o encerramento do tempo livre de sexta pode já levar à República por outro meio. O incidente obrigatório do lançamento duplicado passa a sábado da mesma semana, numa volta de saída pessoal de ônibus, com cartão explícito antes do novo percurso; não pressupõe expediente no sábado nem participação em atividade opcional. Preservar 19h40 no registro, ajustar sexta → sábado e compra na saída do coworking → compra nessa saída pessoal. Não cobrar outra vez o bloco de sexta. Conferir referências posteriores e cues por texto exato. Segunda da entrevista permanece futura. Essa solução mantém o evento de aprendizagem sem duplicar uma mesma volta.

Terra informou alteração das referências em `st_03_casa_sem1`, `st_04_preparacao` e `st_08_casa_sem2`, com novo label `st_incidente_onibus`. Encaminhado a Opus para conferir cues editoriais/heurísticos e os manifests de voz, SFX e transições após integrar o diff final. Na base há cue de voz em `st_04` e de fim de dia em `st_08`; os textos desses cues parecem preservados, mas números de linha não devem ser tratados como identidade de evento. O teste de continuidade deve verificar transporte real, estado e horário em caminho novo/legado.

Contrato de acessibilidade de emotes: Opus fornece `persistent.vn_emotes` (True por padrão) e `screen vn_emote_preferencia()`, botão `pref_vn_emotes`. Sol adiciona `use vn_emote_preferencia` nas Preferências junto de `pref_vida_movimento`, com tratamento da dependência enquanto as branches estão separadas. Não criar outro default/controle para a mesma preferência.

Contrato E5/E4 → E7: Opus expõe `rw_audio_feedback(evento)` para `confirmacao`, `adequado`, `revisar`, `apoio`, `registro`, `item_recebido`, `item_emprestado`, `item_devolvido`, `mensagem`, `missao`, `conclusao`, `fim_dia`. O dono do retorno/mutação chama a API, sem som duplicado por outro caminho; não criar novo bus de ouvintes. `INVENTARIO_EVENTOS` atual recebe apenas `item_name`, sem tipo. Consumidores devem preservar idempotência e a distinção entre consulta e evento real.

Contrato E3 → E2 para o primeiro dia: Sonnet mostra resposta efetivamente recebida após a candidatura confirmada e antes da saída, identificando Segunda-feira / Semana 1, no mesmo dia da candidatura. Horários de chegada preservados do roteiro: Saúde 13h30 (`predio_projeto`), GranaGo 09h00 (`casarao`), Compasso 08h50 (`torre_vertice`). Terra possui saída/percurso/chegada nas cenas de entrada; não reedita `scene_1`. `PORTAL_VAGAS[*].convite_hora` já representa esses horários. Conferir contrato no estado real de chegada, sem assumir que o primeiro `set_time` encontrado por regex na cena é o horário final do trajeto. Não repetir a viagem já narrada na entrada GranaGo.

Bloqueio informado pelo Terra: a revisão automática rejeitou o comando combinado de teste Ren'Py e limpeza de `X:\dev-tmp\Requirements-Whisper\terra-mapa-20261114-red` antes de executar; nenhum diretório havia sido criado. Orientação: não tentar a exclusão por outra ferramenta ou pelo coordenador. Separar execução não destrutiva do teste, restaurar ambiente em `finally` e preservar a saída necessária ao diagnóstico, com caminho/origem/motivo no relatório. Responsável pela revisão dessa retenção: coordenador, no fechamento da entrega. Baseline do lint Terra informado como sem diagnósticos; aguardar relatório de evidência antes de aceitar a frente.

Os quatro checkouts iniciais Orca estão em `C:\Users\Felipe\orca\workspaces\Requirements-Whisper\jogabilidade-{terra,sol,sonnet,opus}`. Sonnet/Opus retornaram `ready`; Terra consta `ready` no inventário. Sol inicialmente constava `start_unknown`, com brief no compositor. Uma leitura posterior do mesmo terminal confirmou implementação e execução de regressões, sem necessidade de reenvio do brief nem criação de substituto. O estado inicial do Orca estava desatualizado; não deve ser usado como prova de ausência de trabalho. A frente de arte adicional está registrada acima.

Nenhum Docker é necessário. Não remover recursos de outras sessões. O checkout principal já continha arquivos e alterações de outras atividades, registrados pelo `git status` inicial; permanecem sob responsabilidade de seus autores.
# Atualização de coordenação: R24–R26 e correções de revisão

Pedidos adicionais preservados na revisão, direção e plano: transições sem fundo (diagnóstico aberto), chat aprovado como referência e aprofundamento das ações do notebook, variações ilustradas de ônibus/metrô. Terra recebeu responsabilidade pelo diagnóstico e seleção; Sonnet pelo fluxo de ações; arte Codex produziu quatro fundos no commit `258aefe`, ainda sem aceite independente ou integração.

Continuação Sol: `task_4d8cf50797dd` / `ctx_6873cc11c00e`. Rodada 1/5 de correção após SPEC/QUALIDADE não aprovados: separar adequação de autonomia, impedir conquista independente após apoio, contextualizar dicas; verificar reentrada sonora, recarga de save anterior ao apoio e modal com Enter mantido. Três Important abertos; clipping Minor e limites de save precisam de triagem e evidência, sem inventar estado global persistente.

Revisão audiovisual recebida: SPEC parcial, QUALIDADE com cinco Important e nenhum Critical. Rodada 1/5 enviada ao implementador original como `task_61db9d8828e9` / `ctx_ce8bd11ef4cf`, base de revisão `83f4e0d`: eventos acesso/kit incompatíveis, fila/prioridades sonoras, câmera dos emotes, riso fora de contexto e alternância de takes ainda sem conteúdo ouvido. Decisão de liberação: os novos takes alternados ficam desligados por padrão até verificação de conteúdo; arquivos/proveniência permanecem para escuta A/B, sem alegar audição feita. Cobertura de missão/conclusão/confirmação, favores/convivência/celular e integração continua aberta. Minor M1–M9 do relatório devem ser triados na revisão final, incluindo HUD, sobreposição, regex, i18n e contagens documentais.

Arte de transportes: `task_cee7d5f2bad4` / `ctx_022f59298673` entregue, quatro PNGs opacos 1920×1080 e folha comparativa. Relatório `codex-transicoes-report.md` na coordenação; pendentes revisão independente e ensaio da HUD no motor. Não tratar geração dos fundos como comprovação de correção das transições vazias.

Revisão independente dos transportes `task_c666745d14f7` / `ctx_c21c8368f554`: SPEC e QUALIDADE aprovados, sem Critical/Important. Relatório permanente em [transicoes-review.md](evolucao-jogabilidade/transicoes-review.md). Commit `258aefe` integrado por merge `be50b92` na `main` local; ancestralidade confirmada. Minor de descoberta do inventário resolvido com links para manifesto e folha; Minor de contraste da calçada/veículo permanece para ensaio da HUD por Terra. O consumidor foi orientado a incorporar a `main` após checkpoint e testar os arquivos reais. Isso aceita a arte, sem aceitar ainda o runtime ou dar como corrigido R24. Worktree de arte preservado pelos arquivos preexistentes `0` e `n`, sem limpeza destrutiva.

Contrato de transições encaminhado Terra → Opus: escolha visual no início do segmento, salva junto da viagem e última variante por meio; áudio continua em `rw_audio_transport` / `rw_audio_transport_stop`, sem novo evento nem alteração de custo/tempo/volume. Fallback para mapa da cidade deve carregar de fato e preservar cabeçalho coerente; testes ainda precisam comprovar ausência/path inválido, meio/período, preferência desligada e save/load/rollback.

R27 recebido com novo PNG original e hash no manifesto: orientação deve destacar também a alternativa recomendada, usando accent/peso e indicação textual, sem autoescolher. Encaminhado ao Sol `ctx_6873cc11c00e` na rodada atual, preservando adequação versus autonomia. Critérios: destaque independente de hover/foco, contraste e texto maior, clique obrigatório, pluralidade de soluções quando declarada e ausência de destaque herdado no menu seguinte. Cobertura final ampliada para R01–R27. Terra informou capturas no motor dos quatro fundos e fallback com faixa legível e sem chip de local anterior; evidência aguarda relatório e revisão independente, não é aceite do coordenador.

Terra entregou o lote de continuidade até `e31ac42` para revisão, sem fechar E1/E2. Relatou suítes SDK: intermissões 30 casos/175 asserções, fachadas/transporte 77/348, retornos 54/138; seis saves sintéticos com roteiros anteriores carregados e 16 testes Python passando, lint limpo. Limite: os saves cruzam seis cenas anteriores com o restante atual, não representam build histórica completa nem saves reais do autor. R24 reproduziu ausência deliberada de cenário para algumas calçadas/elevadores e exceção por path inválido; não prova a causa de todas as telas vazias relatadas. R26 e seis capturas reais estão no relatório da frente.

Revisão independente do lote Terra: `task_95bc25780a3c` / `ctx_2d406a2cfd38`, diff `main...Felipe-Assis/jogabilidade-terra` até `e31ac42`, relatório esperado `terra-review-report.md`. Verifica comportamento, testes ajustados, compatibilidade e capturas; mapa/18 âncoras, documentos análogos/itálico e matriz completa de acessibilidade permanecem trabalho obrigatório posterior. Não integrar runtime antes do aceite. Opus recebeu o HEAD para conferir cues e caudas, sem editar os arquivos de Terra.

Revisão Terra recebida: SPEC/QUALIDADE não aprovados, nenhum Critical, um Important. O fallback protege a tela do percurso, mas `st_03_casa_sem1` ainda passa um path inválido a `cenario_cobrir` na continuação de sábado, podendo interromper a campanha. Rodada de correção 1/5 enviada ao implementador original, base `e31ac42`: corrigir continuação e cobrir caminho real ligado/desligado, imagem ausente/path inválido, incidente, fachada e custo único. Minor de texto: chegada por ônibus menciona descer perto do metrô de forma ambígua; ajustar meio e marco. Gap de tecla mantida confirmado: eventos separados não provam proteção contra repeats após 0,35 s; exigido teste KEYDOWN/repeats/KEYUP em cartão e animação. Demais lacunas E1/E2 seguem abertas. As seis capturas tiveram composição aprovada pelo revisor, sem comprovar som ou andamento real do relógio pelos fixtures estáticos.

Sol relatou rodada com 61 testes Python, 26 casos SDK de revisão e 23 de ajuda passando, incluindo R27 e recarga de save anterior em dois processos; aguardar relatório final antes de re-review. Na ampliação `interface`, 5/6 passaram e `chat_offline_sem_rede` falhou ao esperar dois balões após Oi/Enter. Sol não altera esses arquivos contra a base revisada; isso não comprova que a base executada passe. Falha encaminhada ao owner Sonnet para diagnóstico baseline/atual sem rede real. Sol pode submeter seu lote com essa falha externa explícita, sem modificar o chat nem relaxar teste. A validação integrada do chat permanece obrigatória em E8.

Diagnóstico posterior do owner Sonnet: mesma falha reproduzida na baseline `22a4737`. O fixture tentava entrada livre no chat roteirizado (`chat_remoto_ativado=False`) e não preparava contato/disponibilidade da mentora. Correção no teste `interface.rpy`, contida no commit de dispositivos `b43ab7f`: prepara flags e seleciona assunto `apresentacao`, preservando expectativa de duas mensagens e ausência de rede. Sonnet relata 19/19 asserções passando; cliente HTTP/thread não alterado por essa correção. Sol informado para referenciar a evidência, sem atribuí-la a uma execução própria ou copiar o fixture agora. Revisão E3/E4 verificará a mudança e E8 executará o conjunto; esse caso não comprova envio remoto/Enter/drain. Relatório final deve registrar comandos e limpeza do worktree temporário X: usado na reprodução.

Terra: rodada de correção 1/5 implementada em `400a44b`, aguardando re-review `e31ac42..400a44b`. O fluxo real de sábado reproduziu quatro falhas antes e passou quatro casos/40 asserções após reutilizar o fundo carregável na continuação. Relatou retornos 58/174 e fachadas 81/354 passando, lint limpo. Enter mantido com repeats e auto foram testados; já passavam no SDK sem alteração de produção. Limite de save explícito: fontes simuladas são restauradas antes de salvar; não comprova imagem desaparecida depois do save. Texto de chegada esclarece ônibus perto da estação de metrô. Nenhuma integração de runtime até o parecer independente; 18 âncoras, documentos/itálico e matriz global continuam abertos.

Terra: rodada 1/5 aprovada pelo revisor `task_3a9afa74cd40` / `ctx_4131ad9ab899`: um Important e um Minor ADDRESSED, nenhum novo defeito no fix diff. SPEC e QUALIDADE do lote aprovados, preservando os limites declarados. Pareceres permanentes: [revisão inicial](evolucao-jogabilidade/continuidade-review.md) e [correção](evolucao-jogabilidade/continuidade-fix1-review.md). Branch até `400a44b` integrada à `main` local por `68117a0`, ancestralidade confirmada. Lint 8.5.3 executado pelo coordenador após merge, exit 0 e sem diagnósticos (6.539 blocos, 415 menus, 565 imagens, 139 telas). Isso verifica scripts integrados nesta etapa, sem substituir campanha/áudio ou compatibilidade com frentes ainda isoladas.

Próximo lote Terra iniciado como `task_2c14b61cac84` / `ctx_f4d97b626ef6`: 18 âncoras e balões do mapa com capturas, inventário e conversão dos documentos longos realmente necessários nas três rotas, narração/itálico e matriz local de acessibilidade. Preserva propriedade Sonnet/Sol; pontos fora dos próprios arquivos serão comunicados, sem edição concorrente. Worktree e pasta de evidências permanecem necessários à continuação; não há encerramento de E1/E2 nem limpeza final nesta etapa. Opus informado do merge para validar cues/bindings contra o roteiro efetivo.

Sol entregou correções `d8d8238` / `e4823e3`, 62 testes Python e 131 casos SDK/507 asserções relatados, lint limpo. Re-review da rodada 1/5 em `task_44c49afa986a` / `ctx_d2e0c0cb3472`, intervalo `8c7d0d4..e4823e3`: três Important, clipping, feedback de submissão, Enter nas oficinas e R27. Ruling de save: carregar slot anterior restaura o apoio daquele slot, conforme estado normal da partida; não há requisito de barreira contra recarregamento nem autorização para adicionar rastreio global. O limite foi comprovado em dois processos e deve continuar explícito. Nova pasta de teste bloqueada contra exclusão: `X:/dev-tmp/Requirements-Whisper/sol-review-fixes-20261114b`, aproximadamente 150 MB, origem sintética identificada; preservada sob responsabilidade do coordenador até fechamento, sem contornar bloqueio.

Sonnet retornou E3/E4 como failed/parcial até `5ae8a13`, com testes/capturas mas rolagem independente do notebook não implementada. Continuação `task_f065b9f32b11` / `ctx_7c71bfbc0f01` deve fechar lista/leitura independentes e hooks de áudio/emote celular antes de revisão. Hook `tutorial_rever_botao` em Preferências segue pendência de integração do owner Sol após seu re-review, sem edição concorrente de `screens.rpy`. Limites declarados: foco não observável no runner, sem audição, sem save real antigo; `campeonato` não concluído e fora do lote, falha HUD reproduzida na baseline conforme relatório do owner. Não confundir isso com aprovação E3/E4.

Opus recebeu propriedade adicional restrita ao hook `favor_concluir` em `game/logic/favores.rpy`: substituir chamada de conclusão pelo evento semântico `conclusao` mantendo o som existente, sem mudar estado/consequências. Sonnet recebeu `acesso`/`kit`, fallback apenas para retorno `None`, `confirmacao` no envio efetivo da candidatura e `vn_emote_icone` contextual no celular. Sol já corrigiu reentrada de `decisao` por token transitório; Opus não edita `learning.rpy`. Esses contratos precisam de testes conjuntos e revisão, não estão integrados nesta etapa.

Sol: rodada 1/5 reavaliada, I1 e I2 ADDRESSED, clipping ADDRESSED e R27 com evidências positivas. I3 permanece parcialmente aberto: na negociação Saúde, investigar integração agora/renegociar entrega repete a explicação da opção de adiar investigação. SPEC/QUALIDADE ainda não aprovados. Rodada 2/5 enviada ao implementador original, base `e4823e3`, para corrigir motivo/custo e verificar ambas as orientações; Minor de whitespace nas evidências deve ser corrigido ou ter a declaração de escopo retificada, pois o diff completo diverge da afirmação anterior. Sol também recebeu o hook guardado `tutorial_rever_botao` em Preferências, sua propriedade; implementação real continua em Sonnet e precisa de integração. Não redesenhar R27 já examinado nem ampliar o contrato de save.

Sol entregou rodada 2/5 em `83e8488`, `9547416`, `9f25f90`: motivo/custo da Saúde corrigido, hook guardado e evidências normalizadas. Relatou 64 Python, 59 casos SDK/235 asserções, lint e diff completos limpos. Re-review escopado solicitado para `e4823e3..9f25f90`. Na ampliação Python (523 testes), três falhas de catálogo por 30 fontes com revisão pendente e sete erros de áudio/manifests foram preservados integralmente; não foram reproduzidos na baseline por Sol e não há alegação de verde global. Opus recebeu os testes de áudio por busca literal de menu e manifesto de linha antiga; catálogo permanece obrigatório em E8, sem autoaprovar hashes para ocultar mudanças. Nova retenção de teste após bloqueio: `X:/dev-tmp/Requirements-Whisper/sol-review2-20261114c`, 140.672.422 bytes sintéticos/reproduzíveis, responsável coordenador, revisão no fechamento; não contornar a recusa de exclusão.

Sol: rodada 2/5 aprovada por `task_765e36ed2cba` / `ctx_6520af809587`: I3 e whitespace ADDRESSED, nenhum novo defeito no fix diff; I1/I2/clipping seguem corrigidos. Pareceres permanentes em [revisão inicial](evolucao-jogabilidade/aprendizagem-review.md), [rodada 1](evolucao-jogabilidade/aprendizagem-fix1-review.md) e [rodada 2](evolucao-jogabilidade/aprendizagem-fix2-review.md). Branch até `9f25f90` integrada por `420e947` na `main` local, ancestralidade confirmada. Verificação do coordenador pós-merge: lint SDK 8.5.3 exit 0 sem diagnósticos; 80 testes Python direcionados de aprendizagem/agenda/entrega/identidades e continuidade/documentos passaram. Isso não é suíte global nem ensaio do motor integrado; áudio/catálogo e presença real do guia continuam pendentes. Sonnet e Opus informados para incorporar a `main` e testar contratos reais após checkpoint. Worktree Sol permanece temporariamente necessário como origem das evidências e suporte à integração E8; limpeza e retenções bloqueadas continuam sob responsabilidade do coordenador no fechamento, sem alegar entrega encerrada.

Opus entregou rodada 1/5 até `6b31cb3`, com merges de Terra/Sol, sem integração própria na main. Relatou correções I1–I5, triagem M1–M9, fila única, câmera/HUD, três risos retirados e variantes vocais desligadas; 11 momentos em favores/convivência e hook real de conclusão. Relatou 75 testes Python e suítes SDK direcionadas passando, inclusive API real de aprendizagem de Sol e prioridade junto a conquista/registro. Falhas de favores/integração/campeonato reproduzidas na main pelo owner; `audio_favores` para na prova anterior à E7, sem baseline diretamente verde, e `favores_campanha` não concluída. Não há suíte global nem escuta aprovadas. Re-review independente `task_0dcc5ca1ef5c` / `ctx_49df9a4fbea2`, intervalo `83f4e0d..6b31cb3`, relatório esperado `opus-fix1-review-report.md`. Hooks de confirmação/celular e testes de dispositivos continuam em Sonnet; contratos prontos encaminhados. Minor documental para fechamento: os caminhos de temporários no relatório Opus contêm caractere de controle antes de `udiovisual`; precisam ser normalizados para identificar a limpeza corretamente, sem executar exclusão baseada nesses textos.

Opus: rodada 1/5 reavaliada, cinco Important tratados no código, nenhum novo Critical/Important. I3 está correto no mecanismo (tela em master recebe câmera), mas P1 visual continua aberto: a captura entregue tem fundo idêntico à imagem sem câmera e o teste compara coordenadas de camada. Rodada 2/5 focada em provar câmera ativa e alinhamento em pixels de tela, com par antes/depois e retificação da evidência anterior; sem integração E7 até essa comprovação. Minor adiados para revisão final: M4 leitura de quem reage em sprites sobrepostos; M5 casamento textual PT-BR; M6 curadoria em foco; M7 duplicação de prefixos; N1 obstáculos HUD em coordenadas diferentes sob câmera; N2 cache transitório da pessoa de favor após load/rollback; N3 prioridade maior pode esvaziar avisos já enfileirados. Esses itens não devem desaparecer do whole-branch review nem ampliar automaticamente a rodada focada. Escuta, hooks Sonnet e catálogo E8 continuam pendentes.

Sonnet concluiu continuação E3/E4 até `66dcf5c`: leitura/lista independentes no notebook, hooks E7 e emotes de três mensagens curadas; incorporou Terra/Sol sem conflitos. Relatou 65 Python e suítes direcionadas, percurso portal→convite→trajeto→hora exata nas três rotas, guia em Preferências e save sintético no menu antigo da vaga; não comprova todos os pontos de saves antigos nem fachada pelo teste da hora. Ensaio temporário com Opus passou nos casos dispositivos/áudio/emote, sem substituir integração final. Revisão independente completa solicitada para o diff `main...66dcf5c`, relatório esperado `sonnet-review-report.md`, incluindo imagens e fixtures. A suíte de aprendizagem tem quatro falhas por pressupor tela do guia ausente quando Sonnet a integra; correção pontual atribuída ao Sol em `task_c970747053ca` / `ctx_3d66aca363f3`, apenas testes e evidências, preservando cobertura de componente ausente e presente. Não alterar produção para satisfazer esse pressuposto. Foco por teclado, audição e campeonato não foram alegados como verificados.

Revisão Sonnet recebida: SPEC/QUALIDADE não aprovados, dois Important. O status remoto usa o modo de transporte como disponibilidade, permitindo indicação/envio para contato indisponível; a abertura reorganizada deixa IDs de tradução órfãos, e a evidência de lint contém diagnósticos omitidos pelo resumo. Rodada 1/5 enviada ao implementador original, base `66dcf5c`, para presença real com load/request e reconciliação de traduções/IDs com ensaio inglês nos caminhos novo e legado, sem apagar `tl/` cegamente. Minor para revisão final: resumo do hover da mochila encoberto por avisos e transform do notebook calibrado ao quarto também usado no escritório (scene 17); exigida triagem/capturas contextuais. Lote permanece sem integração; não confundir a aprovação anterior da direção visual com ausência desses defeitos.
