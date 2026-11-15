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
| Aprendizagem e agenda | Sol (`gpt-6.1-sol`) | E5/E6; E1 em janela e painel das noites | Trabalho observado no terminal: `task_83ce84ccb6ca` / `ctx_b075e1ef0d34` |
| Dispositivos | Sonnet | E3/E4, abertura, tutorial, celular, notebook e objetos | Despachado: `task_c485113ad3ab` / `ctx_999dfb850d3d` |
| Audiovisual | Opus | E7, sons, vocalizações, emotes próprios e curadoria | Despachado: `task_fed5b6cd9a3d` / `ctx_ff6d9b82c010` |
| Arte gerada | Codex Terra (`gpt-6.1-terra`) + imagegen | Bitmaps padronizados para objetos/emotes e lacunas reais das interfaces | Despachado: `task_b9d3f439321d` / `ctx_a047704822b6` |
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

Contrato Sol → Terra: `escrita_evidencias_tela` associa `ESCRITA_PERGUNTAS` a trecho exato do requisito/critério em `escritas[eid]`; localizar trecho não marca checklist nem julga semântica. O documento de checklist permanece consulta, sem conceder aprovação. Sol foi orientado a usar a API semântica de áudio acordada, sem som duplicado pelo caminho legado.

## Evidências e limites

Ainda não há implementação nem resultado de teste desta execução. Cada frente deve regenerar baseline e validar seu código. Não confundir os resultados documentais da revisão com validação de runtime.

### Retorno parcial de continuidade

Terra reportou `task_ce48205da7bb` / `ctx_943efdd9a2f8` como `failed`/parcial, com commits `a36993d`, `f2072c1`, `21e32b2`, `bfbb804`, `52b2e44`, `8e083b2`. Implementou mapa por padrão, checklist consultável, duração/proteção de trajetos e primeira viagem nas três rotas. Relatou lint limpo, regressões dirigidas no motor e 16 testes Python passando. `intermissoes::transicoes_e_sons` falhou; não há aceite da suíte nem da frente.

Pendências declaradas: retornos S1/S2, 18 âncoras, documentos/narrações equivalentes e validações de acessibilidade/continuidade. A próxima rodada foi reduzida a diagnosticar a falha, fechar retornos S1/S2 e verificar custo/ordem de viagem no motor. Mantida a mesma frente; nenhum commit parcial será tratado como E1/E2 completos. Relatório detalhado no arquivo `terra-continuidade-report.md` da coordenação.

Contrato E5/E4 → E7: Opus expõe `rw_audio_feedback(evento)` para `confirmacao`, `adequado`, `revisar`, `apoio`, `registro`, `item_recebido`, `item_emprestado`, `item_devolvido`, `mensagem`, `missao`, `conclusao`, `fim_dia`. O dono do retorno/mutação chama a API, sem som duplicado por outro caminho; não criar novo bus de ouvintes. `INVENTARIO_EVENTOS` atual recebe apenas `item_name`, sem tipo. Consumidores devem preservar idempotência e a distinção entre consulta e evento real.

Contrato E3 → E2 para o primeiro dia: Sonnet mostra resposta efetivamente recebida após a candidatura confirmada e antes da saída, identificando Segunda-feira / Semana 1, no mesmo dia da candidatura. Horários de chegada preservados do roteiro: Saúde 13h30 (`predio_projeto`), GranaGo 09h00 (`casarao`), Compasso 08h50 (`torre_vertice`). Terra possui saída/percurso/chegada nas cenas de entrada; não reedita `scene_1`. `PORTAL_VAGAS[*].convite_hora` já representa esses horários. Conferir contrato no estado real de chegada, sem assumir que o primeiro `set_time` encontrado por regex na cena é o horário final do trajeto. Não repetir a viagem já narrada na entrada GranaGo.

Bloqueio informado pelo Terra: a revisão automática rejeitou o comando combinado de teste Ren'Py e limpeza de `X:\dev-tmp\Requirements-Whisper\terra-mapa-20261114-red` antes de executar; nenhum diretório havia sido criado. Orientação: não tentar a exclusão por outra ferramenta ou pelo coordenador. Separar execução não destrutiva do teste, restaurar ambiente em `finally` e preservar a saída necessária ao diagnóstico, com caminho/origem/motivo no relatório. Responsável pela revisão dessa retenção: coordenador, no fechamento da entrega. Baseline do lint Terra informado como sem diagnósticos; aguardar relatório de evidência antes de aceitar a frente.

Os quatro checkouts iniciais Orca estão em `C:\Users\Felipe\orca\workspaces\Requirements-Whisper\jogabilidade-{terra,sol,sonnet,opus}`. Sonnet/Opus retornaram `ready`; Terra consta `ready` no inventário. Sol inicialmente constava `start_unknown`, com brief no compositor. Uma leitura posterior do mesmo terminal confirmou implementação e execução de regressões, sem necessidade de reenvio do brief nem criação de substituto. O estado inicial do Orca estava desatualizado; não deve ser usado como prova de ausência de trabalho. A frente de arte adicional está registrada acima.

Nenhum Docker é necessário. Não remover recursos de outras sessões. O checkout principal já continha arquivos e alterações de outras atividades, registrados pelo `git status` inicial; permanecem sob responsabilidade de seus autores.
