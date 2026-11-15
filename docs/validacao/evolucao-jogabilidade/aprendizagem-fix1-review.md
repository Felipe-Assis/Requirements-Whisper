# Re-revisão independente — Sol, `8c7d0d4..e4823e3`

**SPEC: não aprovado. QUALIDADE: não aprovada.** Três dos quatro achados originais foram corrigidos; o conteúdo da orientação para uma das duas soluções da negociação Saúde descreve a solução oposta. R27 tem evidências positivas de destaque e interação, com os limites abaixo.

## Vereditos dos achados anteriores

- **I1 — adequação e autonomia: ADDRESSED.** `game/logic/learning.rpy:156-170` separa adequação submetida da autonomia inicial; cenas Saúde consultam a adequação para fluxo narrativo. A leitura legada permanece baseada no valor anterior até submissão explícita, sem reescrever o histórico. O teste da entrevista cobre adequada/inadequada com/sem ajuda.
- **I2 — conquista por planejamento assistido: ADDRESSED.** `game/scripts/mechanics/learning_activities.rpy:143` conserva apoio na primeira conferência e `game/story/rota_startup/estado_startup.rpy:264` considera esse marcador e as decisões do plano e métrica. Os testes exercitam ajuda antes/depois, erro seguido de revisão e métrica orientada; conquistas já obtidas não são apagadas. Ausência de marcador histórico continua desconhecida, e a regra legada de conquista é preservada.
- **I3 — orientações contextualizadas: NOT ADDRESSED integralmente.** As fórmulas genéricas foram substituídas e a maioria apresenta motivo concreto, mas existe uma contradição confirmada descrita abaixo. A revisão cobriu as 139 entradas por leitura das ocorrências e seus pares, não uma avaliação pedagógica com jogadores.
- **Minor — clipping no checklist: ADDRESSED.** As capturas de início, fim e resultado com texto maior mostram retorno fixo separado da área de rolagem; o resultado segue limitado à localização do trecho, sem aprovação semântica.

## Finding

**Important — orientação da segunda solução explica a primeira.** `game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:184` marca como solução possível “Investigar a integração agora e renegociar a data da primeira entrega”, mas repete literalmente a explicação da alternativa `:172`: entregar autosave e escalas primeiro e investigar a integração na rodada seguinte. As duas orientações são mostradas juntas por `game/screens.rpy:361`; portanto a pessoa recebe duas vezes a mesma justificativa e nenhum custo correto para investigar agora, embora as duas alternativas tenham consequências diferentes. Isso contraria a exigência de orientação contextual e trade-offs distintos. Corrigir a segunda explicação para explicitar investigação imediata e adiamento/renegociação da primeira entrega sem prometer viabilidade, e acrescentar verificação editorial das duas orientações na negociação Saúde, além dos casos já testados em Compasso e Startup.

**Minor — evidências versionadas falham em `git diff --check`.** A execução independente de `git diff --check 8c7d0d4 e4823e3` aponta trailing whitespace e linhas finais nos arquivos de evidência sob `docs/validacao/evolucao-jogabilidade/sol/revisao-1/`, incluindo `testes-runtime.txt` e `lint-baseline.txt`; o relatório diz limpo. A divergência é de higiene/declaração do diff completo, não falha de execução do jogo. Normalizar as evidências ou limitar e identificar corretamente o escopo do comando informado.

## R27, testes e limites

Inspecionei capturas reais SGC normal/maior com foco em outra alternativa, menus comum e tipado com múltiplas soluções, checklist longo e negociação Compasso. O destaque da solução permanece com negrito, acento e rótulo quando outra opção tem foco; os elementos além da área inicial exigem rolagem. `choice` usa a identidade da instrução para distinguir o próximo menu; os testes SDK verificam nenhuma escolha automática, múltiplas soluções, persistência e fonte maior. Os testes de Enter nas três oficinas injetam repetição SDL e conferem que amostra e entrega não mudam; o botão de aplicar é acionado separadamente.

O token de UI é consumido por `decisao` e limpo após load; testes exercitam silêncio na reentrada e retorno após submissão. Examinados os resumos do autor: 62 testes Python, 131 casos SDK/507 asserções e lint final limpo são resultados relatados, não reexecutados nesta revisão. Não houve campanha integral, audição, teste Web/mobile ou saves reais. O teste de chat offline é preexistente e sua correção `b43ab7f` permanece na integração E8.

Conforme decisão da coordenação, carregar um slot anterior à ajuda restaura a ausência de apoio; isso permite consultar a ajuda e voltar a um save anterior, inclusive em outro processo. Não proponho mecanismo global antirrecarregamento. Apoio salvo posteriormente e isolamento de partidas foram demonstrados nos dois processos sintéticos relatados.

A integração com componentes de Terra/Opus e o teste de chat de Sonnet permanecem pendentes. Os temporários de teste preservados após bloqueio automático de limpeza estão sob responsabilidade da coordenação; não tentei contornar a recusa nem modificar outras frentes.
