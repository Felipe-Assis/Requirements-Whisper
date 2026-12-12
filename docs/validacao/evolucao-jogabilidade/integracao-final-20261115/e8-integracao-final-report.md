# Gate final de integração da main

Sol, 15/11/2026, tarefa `task_76a879158791`. **As duas falhas de fixture observadas foram corrigidas, revisadas e cobertas por retestes dirigidos já integrados.** Os resultados vermelhos originais permanecem registrados abaixo. Não se trata de nova descoberta global verde nem de full campaign. Produto, contratos, hashes aprovados, índices e HTML de Luna não foram editados nesta tarefa.

## Revisões e origem

| Execução | Revisão realmente usada |
|---|---|
| SDK isolado e capturas do jogo | main `879fb8bfa1cdafa9d060a733a78ad24a647e2109`; em relação a `b906562`, só acrescentava documentação do gate |
| Descoberta Python única | main `c7d33c8c4fba467ea7738ba9003a0a3280f23002`, igual no início/fim da descoberta |
| Candidato do fixture de interiores | commit `795a5e9449bbc07bbf1d89d9c04b7560b03bd103`, revisado separadamente; não apresentado como main antes da integração |
| Reteste do módulo de interiores e checks estáticos finais | main `6afb020302804bcd3940bf2408fffcb08bd9799b`, após integrar o fixture |
| Reteste SDK do fixture HUD | candidato commitado `423ba575477c18a29bd48d28d0159f8e910e9268`, aprovado e depois integrado na main `0af635c6a65afa5c9ce1eb54bcd95c7f69b21a45` |
| Última conferência de equivalência | main `8c10409cdcd2e1b43a2006df9aa3afecf588c341`; já inclui documentação/catálogo parcial HTML e um teste de capturas novo, fora deste gate |

O tree de `game/` das execuções funcionais é `51466df2cbb419986a6f735f837f4d8593826e01`. As integrações posteriores de EOL/índices e o fixture Python não mudaram o produto do snapshot SDK; por isso o SDK não foi repetido por alterações só documentais. A branch antiga do worker **não** foi usada como main: serviu apenas ao diagnóstico pontual de base, claramente identificado no log, e para commitar estas evidências.

Na última main, os 2.310 objetos Git de runtime em `game/`, excluindo `game/tests/`, seguem idênticos à base SDK. As 309 fontes físicas desse subconjunto têm SHA256 conjunto **`22e2ecde37be68d00566ac774909b67520e64b00442573dc77a9e9bdc43887d0`**. `latest-main-equivalence.json` registra a prova: além dos dois fixtures retestados, só foi acrescentado `game/tests/catalogo_interacoes_capturas.rpy`. Esse teste e o HTML parcial não foram executados/avaliados aqui, nem se declara todo o novo HEAD globalmente testado.

Snapshot SDK: 421 arquivos pequenos de `game/`, copiados da main e conferidos contra os blobs Git, conservando os bytes físicos de EOL. SHA256 conjunto **`d5ae9346b4e7889af3697c877bb932d5b9772e8414fec02b5e579b9336b35b94`**. As 421 fontes continuaram iguais após as execuções; a instrumentação opt-in é adicional e está preservada como `.rpy.txt`.

Código/dados de `game/` e `tools/` conferidos para Python: 551 arquivos, SHA256 conjunto **`e3d367fcfab1d9387c19641c3a3306caf5b8ec2efb6f41114260acf708739fe9`**. Nenhum mudou durante a descoberta. Depois dela, mudaram somente os dois fixtures autorizados: `tools/test_interiores_exploracao.py` e `game/tests/hud_faixa.rpy`. A comparação de `879fb8b` até `0af635c` confirma produto runtime idêntico e os dois arquivos de teste iguais aos commits revisados.

Foram verificados 2.001 arquivos de mídia do jogo, 1.597.889.409 bytes, contra o Git e novamente por SHA256 no fim, **sem copiá-los**. O searchpath do SDK lê os assets atuais do checkout canônico; os hashes não mudaram. Agregado SHA256: `1f911171b05e25ed170df79ef9635727035767da8ac37cba2d2917ec40119ce6`. Fonte SDK DejaVuSans SHA256 `3fdf69cabf06049ea70a00b5919340e2ce1e6d02b0cc3c4b44fb6801bd1e0d22`; Bold e Twemoji estão em `provenance.json`.

## Isolamento e método

Ren'Py **8.5.3.26051504 / Python 3.12.7**, processos SDK sequenciais em `X:/dev-tmp/Requirements-Whisper/sol-integracao-final-20261115a/sdk-main`. Cada chamada tem savedir próprio em X; o `game/saves` secundário também pertence a esse snapshot. **Este worker nunca iniciou o SDK no checkout real.** No checkpoint de 07:23 UTC, os 116 arquivos do savedir canônico ainda conservavam o digest inicial de nomes/tamanhos/mtimes: `6739aa1edad368129de32a58bc4d91c381e4159a6094fc813db49c6fa7131c15`. Nenhum save real foi copiado, restaurado ou usado por este worker.

**Ressalva posterior de preservação:** `game/saves/persistent` canônico aparece com 352.436 bytes e mtime **07:31:24 UTC**, depois do último SDK deste worker, encerrado às 07:27:24 UTC. Os 116 arquivos permanecem, mas o digest final de metadados passou a `a21f6633d6047f328ecd0f8fbc5dc28a9789e283735a36d317d8789a729516b1`. O coordenador correlacionou esse horário com seu `log.txt` e lint canônico às 07:31:23 UTC e admitiu possível efeito do próprio SDK, que inicializa/atualiza persistent mesmo em CLI. A atribuição exata não foi provada; não se culpa outro worker nem se afirma savedir idêntico até o fim. Não havia SHA de payload anterior, portanto **não é possível afirmar se mudaram bytes de conteúdo ou somente metadados**. Não li a semântica, restaurei ou sobrescrevi o persistent. A coordenação determinou que próximos lints usem snapshot também. Os dois checkpoints de integridade foram preservados separadamente.

A descoberta Python usa **Python 3.10.5**, no checkout canônico, com bytecode desligado e somente a alocação de `tempfile` redirecionada a X. Não foram alteradas assertions ou entradas do produto. Havia alterações locais anteriores em `.claude`, documentação e uma prévia de áudio documental; a lista está no manifesto e foi preservada. Portanto, não se declara o checkout inteiro pristine. Código/dados do jogo foram conferidos contra a revisão e os insumos de catálogo observados não mudaram durante a descoberta.

Não foram executadas suites SDK legadas de paths fixos. Os nomes selecionados constam integralmente em `sdk-results.json`; a instrumentação de abertura usa **Start**, sem Jump para currículo/portal. Os probes de mapa, conversa, calendário e diagnóstico HUD usam entradas de exercício identificadas; não são apresentados como campanha completa. Chat remoto usa backend falso da suite, sem requests reais; o emote capturado usa diálogo local/stub.

## Matriz de execução

| Grupo / seletor SDK | Casos PASS / FAIL | Assertions | Resultado |
|---|---:|---:|---|
| Lint do snapshot | — | — | PASS, sem diagnósticos |
| Abertura real: currículo → portal → convite → guia → chegada, três rotas | 3 / 0 | 48 | PASS |
| Guia: seis passos nas telas reais | 1 / 0 | 10 | PASS |
| Material Compasso → fechar com Esc → orientação/destaque, dois tamanhos | 2 / 0 | 8 | PASS |
| Enter mantido ao abrir orientação das três oficinas, dois tamanhos | 6 / 0 | 8 | PASS |
| Documentos: PT/EN, dois materiais, dois tamanhos | 8 / 0 | 8 | PASS |
| Narrativa de viagem: três rotas × normal/reduzido/off | 9 / 0 | 54 | PASS |
| Mapa: foco por teclado e respeito a movimento reduzido | 3 / 0 | 7 | PASS |
| Mochila: empréstimo/devolução e aviso próprio | 1 / 0 | 5 | PASS |
| Calendário: reserva por clique sem fechar | 1 / 0 | 2 | PASS |
| Calendário: custo/presença idempotentes, três rotas × duas atividades | 6 / 0 | 24 | PASS |
| Chat: presença, indisponibilidade, pendência, troca e load com backend falso | 6 / 0 | 21 | PASS |
| Emotes no chat e ausência fora da curadoria | 3 / 0 | 7 | PASS |
| Mute do HUD conserva itens/contatos | 1 / 0 | 3 | PASS |
| HUD: `escolha_esconde_avisos`, teste original | 0 / 1 | 0 | **FAIL: timeout após clique imediato** |
| Mute no trajeto conserva chegada/custo | 2 / 0 | 4 | PASS |
| **Total do lote principal selecionado** | **52 / 1** | **209** | Não é PASS global |

Probes adicionais opt-in, separados do total: mapa/painel, emote visual, contraste de mouse/teclado/transições e calendário reservado sem presença. Todos executaram; não substituem a falha do teste original nem representam cobertura de todos os parâmetros do jogo.

As três aberturas chegaram nos horários dos convites: Saúde 13h30, Startup 09h00 e Corporativo 08h50, com nome/gênero preenchidos e texto maior. Os logs de labels não visitaram os dois fallbacks antigos. A consulta de documento precedeu a choice e não gravou a resposta; a ajuda conservou a confirmação separada. A orientação da oficina não foi aplicada automaticamente por Enter mantido. O probe do calendário conferiu explicitamente `reservas == {"terca": "grupo"}` e `realizadas` vazio após o clique; os seis casos de participação conferiram custo/presença uma única vez, mesmo repetindo os mutadores.

## Descoberta Python e classificação da falha

**Uma execução:** 562 testes, **zero failures, um ERROR, um skip** (`test_manifestos_e_monitor_na_entrega_final`, condicionado a `RW_CGS_FINAL=1`). Duração do runner: 64,047 s. Log e JSON completos preservados.

O erro foi `test_opening_room_does_not_offer_empty_object_panel`, em `test_interiores_exploracao`: o fake `renpy` só fornecia `get_screen(name)` e não `get_showing_tags`, exigido por `sala_modal_por_cima`. O contraste pontual é verificável: **PASS no checkpoint `5c8e4e6`**, ERROR na main `c7d33c8`; o diff de produto adiciona o helper modal introduzido em `f780350`. Classificação: incompatibilidade do fixture com a integração de modais, owner Sonnet/fixture interiores; não foi chamada de preexistente sem prova. O engine real nas aberturas não apresentou esse erro.

Sonnet corrigiu somente o fake em `795a5e9`. Minha revisão independente aprovou SPEC/QUALIDADE sem findings: 24 testes do módulo candidato PASS, com uma prova de mutação deliberada que falha ao forçar o helper para `False`. Após integrar em `6afb020`, executei **somente o módulo afetado na main: 24 PASS**. O erro original está resolvido por esse reteste dirigido; não se reescreveu o resultado da descoberta nem se executou outra descoberta global. Leia o [parecer sobre a fixture de interiores](../fixture-interiores-fix-review.md).

Uma mensagem inicial ao coordenador antecipou incorretamente o resultado da base como ERROR; foi corrigida imediatamente, e a evidência preserva o PASS real. A classificação acima é a válida.

## Timeout HUD: diagnóstico e pendência

O teste original `hud_faixa_colisoes::escolha_esconde_avisos` parou em `pause until screen "choice"`, 5 segundos após `click pos (960, 900)`, ainda na fala “Antes da escolha”. Nenhuma assertion do caso chegou a executar. O teste não fixa a preferência de transições, embora a guarde/restaure no fixture.

Probes adicionais, sem editar o teste ou produto, com mesma resolução física de 1920×1080:

| Condição | Observação |
|---|---|
| Transições 0, clique imediato nas mesmas coordenadas | Choice aberta |
| Transições 2, clique imediato | Choice ainda fechada; Return posterior a abre |
| Transições 2, espera diagnóstica de 1,2 s antes do clique | Mouse abre a choice; HUD não cobre as opções |

Isso delimita uma fragilidade de sincronização/configuração do fixture, sem bloqueio do acesso legítimo por mouse/teclado. A origem exata da interação pendente anterior não foi instrumentada; **o label `rw_hud_escolha` não contém `with`/dissolve**. Uma hipótese errada sobre esse label foi explicitamente corrigida ao coordenador. O contraste de transições é observado; não se atribui a uma animação específica sem prova.

O corpo desse caso é igual ao de `5c8e4e6`; não houve ensaio SDK runtime dessa base nesta rodada, portanto a falha não é classificada como preexistente. A espera de 1,2 s é diagnóstico, não mudança proposta de ritmo do produto. O coordenador autorizou Sonnet a fixar/restaurar transições 0 no fixture focado na fila, preservando as assertions e sem aumentar timeout.

**Reteste da correção:** revisei `423ba57` sem findings de SPEC/QUALIDADE e executei `hud_faixa_colisoes` inteiro em outro snapshot lean: **11 PASS, zero FAIL, 29 assertions**, 84,687 s no motor. Só o arquivo de teste foi substituído pela fonte exata commitada, SHA256 `e02f0ed7084597904906651e24e7e2b4d3fb729f53b37cdbc2677b80c4e207a7`; o snapshot original ficou intacto. SHA256 conjunto das fontes desse snapshot corrigido: `c40a519fa873aab4441b523dd1a99dec45578a6533503a226808eac1d30e3b9e`. O novo caso de restauração foi exercitado no encadeamento da suite, não isoladamente. Leia o [parecer sobre a sincronização do HUD](../fixture-hud-sincronia-review.md).

O coordenador integrou a mesma versão em `0af635c`; `integrated-checkpoints.json` confirma a igualdade dos dois fixtures com os commits revisados e nenhum diff no produto runtime. Assim, o único timeout do lote SDK selecionado está **resolvido no checkpoint corrigido**, sem apagar o FAIL original ou repetir todo o SDK. A descoberta Python e o reteste de interiores também permanecem separados.

## Catálogo e índices atuais

Na main `6afb020`, conferi em modo de leitura:

- Preservação: **PASS, exit 0, 571 checks, zero erros e zero revisões pendentes**.
- Localidades: **PASS, exit 0, 895 arquivos/hashes/fontes, 3.707 links, 83 movimentos íntegros**, quatro regressões de classificação.
- `build_full_catalog.py --check`: **PASS, inventário integral atualizado**.

O defeito pós-merge dos pins EOL em `b906562` foi comunicado pela coordenação e tratado por Terra em revisão própria; não foi corrigido ou aprovado silenciosamente por este worker. Os checks acima são a observação atual após os checkpoints aceitos. Não foram gerados índices nem alterados pins/hashes nesta tarefa.

## Inspeção visual e limites

Inspecionei capturas representativas do user path final: currículo Saúde preenchido, lista do portal Startup, convite Corporativo, destaque com apoio no Compasso, orientação da oficina Saúde, documento EN com texto maior, narrativa noturna reduzida da Startup, painel do mapa, calendário com reserva sem presença e chat com emote. Currículo/portal/convite já não estavam cobertos pelos controles da sala ou avisos do HUD. O mapa mantém o painel e seus controles utilizáveis na amostra, e o emote não cobre a conversa. O calendário mantém cabeçalho/fechar fixos e o conteúdo extenso rolável. O corpo/documento e o botão de continuar ficaram legíveis na amostra EN; ainda aparecem rótulos PT de quicksave/load no rodapé, sem alegação de tradução integral da UI.

As variantes normal/reduzido/off tiveram assertions de horário, energia e ausência/presença de transições; não se inspecionou visualmente cada frame de cada variante. Foram vistos sprites atuais e emote em contexto, sem novo aceite de todo o elenco R28. Mute foi validado por estado/ações, **sem audição**; balanço sonoro, timbres e experiência auditiva das variantes off não foram avaliados. Não houve rede real, HTML de Luna, web/mobile, full campaign, migração com save histórico ou auditoria de acessibilidade integral.

As capturas duráveis são JPEG 1280×720 de PNGs originais 2880×1620; o manifesto conserva hashes/dimensões de ambas as formas. O quadro menor pode ocultar detalhes finos; não substitui os PNGs de diagnóstico retidos em X.

## Comandos e integridade

Os runners e comandos completos estão preservados como `.py.txt`, além dos JSONs de resultado. Entradas principais:

```powershell
python -B X:/dev-tmp/Requirements-Whisper/sol-integracao-final-20261115a/python-once.py
python X:/dev-tmp/Requirements-Whisper/sol-integracao-final-20261115a/sdk-selected.py
python X:/dev-tmp/Requirements-Whisper/sol-integracao-final-20261115a/sdk-observe.py
python -B X:/dev-tmp/Requirements-Whisper/sol-integracao-final-20261115a/review-candidate.py
python X:/dev-tmp/Requirements-Whisper/sol-integracao-final-20261115a/retest-hud-candidate.py
# Após integrar o candidato, no checkout main:
python -B -m unittest tools.test_interiores_exploracao
python tools/check_catalog_preservation.py --repo <main> --report <execucao-X>/preservation-final.json
python tools/check_locality_catalog.py
python tools/build_full_catalog.py --repo <main> --check
```

`final-integrity.json` preserva o checkpoint anterior à mudança tardia de persistent, com 421 fontes SDK intactas e savedir então igual. `post-final-integrity.json` registra a comparação posterior e **não** marca savedir inalterado; as 2.001 mídias foram novamente conferidas por SHA256 e seguem iguais. `integrated-checkpoints.json` relaciona os fixes posteriores à main atual. A única descoberta ocorreu sem alteração de código ou insumos de catálogo durante seus 64 segundos. Os probes de diagnóstico foram acrescentados incrementalmente como instrumentação opt-in; não modificaram as fontes rastreadas. Seus resultados permanecem separados do lote principal e das versões corrigidas de fixtures.

## Retenção e fechamento

Saídas exclusivas em `X:/dev-tmp/Requirements-Whisper/sol-integracao-final-20261115a`. A primeira conferência de retenção mediu **167.430.849 bytes**, zero reparse points; C livre 75.324.661.760 bytes, X livre 320.058.630.144 bytes. Esse tamanho precede o último probe e o snapshot de reteste HUD; a medição final está em `retention.json`. Nenhum Docker ou worktree Orca adicional foi criado. Uma preparação inicial de clone somente de metadados foi abandonada quando hardlinks C→X se mostraram inviáveis; não foram criados hardlinks/junctions e nenhum asset foi copiado em massa. Essa pequena sobra também está dentro da pasta exclusiva.

Os runners registram resultado e verificação em `try/finally`; arquivos sintéticos de `tempfile` terminaram vazios. Evidências pequenas úteis foram preservadas em `docs/validacao/evolucao-jogabilidade/integracao-final-20261115/` antes do fechamento. Para **não repetir exclusões já recusadas pela política**, nenhuma nova tentativa de limpeza recursiva ou contorno foi feita. O snapshot/capturas e os resíduos anteriores ficam com o coordenador para liberação/limpeza na revisão desta entrega; nenhum resíduo antigo foi alterado. Este worktree/branch também permanece com o coordenador, sem merge/push pelo worker.

No escopo observado, os dois defeitos de fixture estão resolvidos nos checkpoints integrados. Não há nova descoberta global para alegar. A atualização de índices após integrar todos os pareceres/capturas e o trabalho HTML de Luna permanecem com a coordenação; os checks estáticos verdes acima são do checkpoint registrado, não promessa de índice atualizado após novos documentos. A retenção bloqueada e os limites de cobertura continuam explícitos.
