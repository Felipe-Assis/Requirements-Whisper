# Sol — aprendizagem, agenda e composição das atividades

Entrega de E5, E6 e da parte de E1/R20 atribuída a esta frente, em 14/11/2026. Branch `Felipe-Assis/jogabilidade-sol`. Integração, revisão independente e remoção do worktree pertencem ao coordenador.

## Implementação

- `ad16763`: orientação separada da confirmação nas atividades.
- `aa4e883`: reservas limitadas às noites executáveis e agenda com consequências legíveis.

Em `choice`, **Ver uma orientação** revela todas as alternativas marcadas como soluções possíveis e explica o motivo, sem executar a ação da resposta. O foco continua no botão de orientação. As demais alternativas continuam disponíveis; a confirmação usa a ação original. Os menus pedagógicos das três rotas agora informam o ID da questão e a orientação, aproveitando as explicações do próprio roteiro. Duas soluções defensáveis continuam aparecendo na negociação do Compasso.

`aprendizagem_apoios` guarda somente os IDs apoiados na partida. Consultar a ajuda não grava tentativa; `decisao` conserva o primeiro resultado e não registra acerto independente após orientação. Esse conjunto usa `set` Python comum deliberadamente: conhecimento já visto não é desfeito pelo rollback, mas integra o save e começa vazio numa partida nova. Nenhuma preferência persistente ou placar novo foi criado. A regressão no motor reproduziu a perda de apoio por save/load e por rollback; a implementação final preserva o apoio sem bloquear a navegação de rollback.

As oficinas reutilizam as identidades ByeByeFumo, GranaGo e Compasso. Pedir orientação abre explicação, sem mudar amostra, revisão, evidência, entrega ou aprendizagem. **Aplicar exemplo e ensaiar com apoio** é uma ação separada que chama os mutadores existentes. A tela explica a diferença entre ensaio e publicação. O planejamento também revela orientação sem selecionar cartões ou conferir o plano automaticamente.

Na revisão da escrita, `escrita_evidencias_tela` associa um dos quatro critérios a trecho exato do requisito ou critério de aceitação. O resultado fica visível fora da rolagem. Localizar o trecho não marca checklist nem julga significado. As associações ficam em `escritas[eid]["evidencias"]`; ao guardar depois de reescrever, trechos que deixaram de existir não são conservados. O documento checklist continua sob a responsabilidade de Terra; o contrato foi comunicado ao coordenador.

Os retornos de decisão e apoio usam o contrato semântico `rw_audio_feedback("adequado"|"revisar"|"apoio"|"registro")`, quando disponível. Não há chamada duplicada a `rw_audio_ui`. O wrapper e seus assets pertencem a Opus. A preferência de emotes foi ligada ao bloco de acessibilidade por `use expression "vn_emote_preferencia"`, guardado por `renpy.has_screen`, conforme a solicitação adicional do coordenador. Não foi criado outro default ou botão para a mesma preferência.

A agenda usa `agenda_noite_disponivel` como requisito para novas reservas e presenças. Sem noite executável, mostra motivo e próxima oportunidade; acordos e reservas antigos continuam consultáveis como histórico, sem execução retroativa. Consultar uma semana não cria seu estado. Semana/dia/janela e retorno ficam fora da rolagem; as notas históricas começam recolhidas. Reserva, acordo e presença têm textos separados; ausência e renegociação mantêm suas regras anteriores.

Os custos não mudaram: grupo 45 min/1 energia, curso 60 min/1 energia, janela noturna de 90 min. As telas avisam esses custos antes de reservar. Testes exercitam as duas atividades nas três rotas e a cobrança idempotente. Não houve ampliação de orçamento nem promessa de completar todos os favores. `im_noite_escolha` tem camada própria, semana/dia, retorno acessível e duração sem repetição no rótulo. Os chamadores escondem a janela de fala durante a atividade e restauram o modo automático ao sair.

## Arquivos e preservação

Fontes principais: `game/logic/learning.rpy`, `game/screens.rpy` (choice e hook de preferência autorizado), `game/scripts/mechanics/learning_activities.rpy`, as três oficinas, `game/logic/agenda_semanal.rpy` e `game/scripts/mechanics/agenda_semanal.rpy`. As cenas pedagógicas receberam somente metadados de questão/orientação. Não foram editados notebook, chat, inventário, HUD, abertura, retornos ou motor/manifests de áudio. Guia atualizado em `docs/guia/mecanicas.md`.

[Arquivos alterados](arquivos-alterados.txt) e [verificação dos contratos](contratos-preservados.json) registram o escopo. Nos 43 arquivos `.rpy` alterados, todos os nomes de `default`, labels e IDs de UI literais preexistentes foram preservados. Os mutadores e estados de entrega das oficinas continuam sendo os donos das operações.

## Verificação executada

SDK: `C:/Program Files (x86)/renpy-8.5.3-sdk`, Ren'Py `8.5.3.26051504`, Python `3.12.7`. Lint baseline regenerado **antes de editar**, exit 0 e sem diagnósticos; lint final também limpo. As estatísticas passaram de 139 para 141 telas, sem novas imagens ou menus. O acréscimo de duas falas pertence aos labels de teste.

```powershell
python -m unittest tools.test_ajuda_desafios tools.test_agenda_semanal tools.test_entrega_projeto tools.test_identidades_ui
& '<sdk>/lib/py3-windows-x86_64/python.exe' '<sdk>/renpy.py' '<checkout>' lint
& '<sdk>/lib/py3-windows-x86_64/python.exe' '<sdk>/renpy.py' '<checkout>' test '<suite>' --savedir 'X:/dev-tmp/Requirements-Whisper/sol-aprendizagem-agenda-20261114a/saves' --overwrite-screenshots
```

| Verificação | Resultado |
|---|---:|
| Python direcionado | 54 testes passaram |
| Matriz rota × S1–S8 × terça/quinta × novo/legado | 96 combinações passaram dentro dos testes Python |
| `ajuda_desafios` | 23 casos / 87 asserções passaram |
| `agenda_semanal` | 38 casos / 124 asserções passaram |
| `atividades` | 6 casos / 29 asserções passaram |
| `oficina_saude` | 10 casos / 36 asserções passaram |
| `oficina_trocado` | 11 casos / 53 asserções passaram |
| `oficina_farol` | 12 casos / 57 asserções passaram |
| `revisao_percursos::consulta_agenda_nao_inventa_passagem` | 3 casos / 9 asserções passaram |
| `interface::preferencias_acessibilidade` | 1 caso / 4 asserções passaram |
| Repetição SDL de Enter, subconjunto de `menu_orienta_sem_confirmar` | 4 casos / 20 asserções passaram |
| `git diff --check` | limpo |

São 104 casos direcionados no motor, não uma execução da suíte global. Estados legados foram simulados, incluindo Saúde S2, intermissão antiga em curso e passagem para próxima semana completa. Save/load real foi exercitado em savedir sintético, sem acessar saves do usuário. A primeira tentativa errada, revisão correta, orientação antes/depois, alternativa não recomendada após ajuda, mais de uma solução possível e preservação após rollback têm regressões.

As últimas execuções de ajuda e agenda usaram SFX em mute, movimento dos personagens desligado e transições desligadas; repetiram fonte normal e maior. Outras execuções anteriores também passaram com as preferências normais. As verificações incluem clique, Enter, Escape, rolagem, save/load e retorno à cena. A regressão adicional de Enter segurado injeta eventos SDL `KEYDOWN` com `repeat=True` e verifica zero confirmações antes da escolha explícita.

Evidências: [baseline](lint-baseline.txt), [lint final](lint-final.txt), [Python](testes-python.txt), [resumos no motor](testes-runtime.txt) e [manifesto das capturas](capturas.json). Capturas reais do motor foram inspecionadas para orientação, três oficinas, agenda indisponível/disponível, checklist e noite; corrigiram-se herança de posição na orientação, contraste dos dias, reserva fora da área visível e retorno de conferência fora da área visível. As cópias JPEG de 1280×720 preservam hashes dos PNGs originais no manifesto e somam aproximadamente 1,8 MB com os demais arquivos de evidência.

## Limites e integração

Não houve audição, avaliação artística dos sons, campanha integral das três rotas, build distribuível, inspeção Web/mobile ou uso de saves reais. As campanhas completas e os outros sistemas seguem com seus owners; os testes desta frente não aprovam automaticamente esse escopo maior. Não há falha conhecida nos testes direcionados finais.

Na integração, o coordenador deve conferir o wrapper `rw_audio_feedback` e o fragmento `vn_emote_preferencia` da branch de Opus, além da composição do documento checklist de Terra. Os hooks guardados permitem testar este checkout isoladamente; eles não simulam disponibilidade desses componentes. A revisão independente pertence ao coordenador, conforme o despacho.

## Limpeza

Outputs, PNGs originais, logs intermediários e saves sintéticos desta execução ficaram exclusivamente em `X:/dev-tmp/Requirements-Whisper/sol-aprendizagem-agenda-20261114a`. As evidências pequenas estão consolidadas no repositório. A tentativa de executar a limpeza por PowerShell, com verificação prévia de caminho/reparse points/processos, foi rejeitada integralmente pela ferramenta com `blocked by policy`; portanto a pasta permanece e não se afirma que as verificações desse comando tenham sido executadas. Não houve tentativa por outra ferramenta para contornar o bloqueio. O coordenador confirmou a retenção como resíduo de teste identificado, sob sua responsabilidade, com revisão no fechamento desta execução. Aceite da implementação e limpeza permanecem estados separados; não se alega limpeza concluída. O relatório solicitado fica também em `X:/dev-tmp/Requirements-Whisper/evolucao-jogabilidade-20261114-coordenacao/sol-aprendizagem-agenda-report.md`, preservado para ele.

Nenhum Docker, ambiente virtual, asset novo, serviço, worker auxiliar ou worktree adicional foi criado. Não houve push, merge na main ou remoção de worktree/branch: são responsabilidades expressamente reservadas ao coordenador. O próprio checkout e o cache compilado normal do SDK ficam com ele até a integração/limpeza do worktree. Não foram apagados saves, dados, recursos compartilhados ou arte de outros trabalhos. A conferência pós-limpeza e o espaço livre dos volumes constam no recibo de limpeza desta pasta.

## Rodada 1 — correções da revisão e complemento R27

Base revisada: `8c7d0d4`; `d1bd098` era somente documentação. Correções concretas no commit `d8d8238`, ainda sem integração na main e sujeitas à nova revisão independente. Este complemento substitui as conclusões anteriores nos pontos de adequação/autonomia, primeira cobertura e orientação genérica. Não representa aprovação global de SPEC/QUALIDADE.

### Os três Important

1. **Adequação e autonomia:** `aprendizagem` continua guardando a autonomia da primeira tentativa, sem sobrescrever o histórico. `aprendizagem_adequacao` guarda separadamente o resultado da resposta submetida. As consequências narrativas das cenas 6, 7 e 12 da Saúde consultam `decisao_adequada`, evitando exigir nova reformulação quando a resposta adequada veio depois da orientação. Uma nova submissão pode corrigir a adequação sem transformar a primeira tentativa em independente. Em saves sem o novo campo, a leitura anterior é mantida até uma submissão explícita; não se inventa o significado de um `False` histórico. Os quatro casos de resposta adequada/inadequada, com/sem ajuda, passaram no SDK, incluindo a continuação real da entrevista.
2. **Plano e conquista:** a cobertura numérica continua descrevendo os itens escolhidos. `planejamentos[pid]["primeira_com_apoio"]` registra se houve ajuda antes da primeira conferência e não é sobrescrito numa revisão. `st_conq_foco` exige plano e métrica independentes, além da cobertura e da adequação. Foram testados ajuda antes da conferência, ajuda depois de sucesso independente, primeira tentativa errada seguida de revisão e métrica orientada. Cobertura histórica sem marcador conserva `None` como informação desconhecida; conquistas já gravadas não são revogadas. Auditei os consumidores de `primeira_cobertura`: `st_registrar_plano` conserva o valor inicial; a conquista agora confere autonomia; a Saúde usa `decisao("saude_plano", ...)`, cujo ID coincide com o apoio da atividade. `resumo_decisoes`, `projeto_aprendizagem` e `av_primeira_analise` já projetam autonomia e não precisaram ser alterados. Não editei os arquivos desses outros donos.
3. **Motivo contextual:** reescrevi as 139 orientações das cenas, relativas a 65 questões, com critério, consequência ou custo concreto. As 24 fórmulas genéricas foram removidas; outras reações vagas também foram substituídas. As duas soluções defensáveis têm motivos diferentes e explicitam o que cada acordo adia ou renegocia. Os textos continuam em `_()` e os menus de revisão apontam para o ID da questão correspondente. A regressão verifica ausência de placeholder, tradução e associação ao ID; a nova revisão editorial continua sendo necessária para avaliar o conteúdo.

### Feedback, oficina e checklist

O complemento do revisor de áudio também foi tratado: reentrada em `decisao` não repete som nem aviso de resultado. A escolha pela UI gera um token transitório de submissão; uma resposta efetivamente submetida pode produzir novo retorno, preservando o primeiro resultado. O token é consumido e descartado ao carregar. `st_decidir` encaminha a nova submissão ao mesmo dono de feedback. Não alterei a API ou os assets de Opus. A regressão no SDK espera mais de um segundo, repete chamadas sem submissão e confere silêncio; uma nova submissão produz exatamente outro evento. É verificação de chamadas semânticas, não audição.

Nas três oficinas, o teste dá foco ao botão de orientação e abre o modal com `KEYDOWN` de Enter, seguido de repetições SDL `repeat=True` antes de soltar a tecla. Não ocorre aplicação, ensaio ou publicação por essa sequência. O foco inicial está em **Voltar e experimentar**, e somente um clique explícito em **Aplicar exemplo** executa o mutador. Os seis casos de rota × fonte passaram. No checklist, removi o aviso redundante de dentro da área rolável e coloquei separador e mensagem fixa fora dela; foram capturados começo, fim e resultado com texto longo, nas duas fontes, sem alterar o julgamento semântico do exercício.

### Destaque solicitado pelo autor — R27

Depois de **Ver uma orientação**, todas as soluções declaradas pelos metadados recebem negrito, o acento da categoria e o rótulo **Solução possível**. Trabalho usa o amarelo vigente; o menu comum usa o acento da GUI. Os fundos escuros próprios preservam o contraste no estado selecionado, no hover e no foco; mover o foco para uma opção comum não retira o destaque. A verificação das cores de todas as categorias contra os dois fundos passou com contraste de pelo menos 4,5:1.

O destaque é ligado à instrução de menu exata, não apenas ao ID da questão: um menu seguinte não herda o destaque, mesmo ao revisar a mesma questão. Essa apresentação também é salva, permitindo restaurar o menu já orientado sem inferir a partir de outra pergunta. Nenhuma solução é escolhida automaticamente; os testes verificam zero confirmações até o clique. Foram exercitados oito casos de menu comum/tipado × fonte normal/maior × uma/múltiplas soluções, foco na recomendada e em outra opção, e dois casos reais no SGC correspondentes ao exemplo do autor. [Capturas R27 e demais estados](revisao-1/capturas.json), incluindo [SGC com foco em outra opção](revisao-1/review_destaque_sgc_outro_foco.jpg).

### Save anterior à ajuda — resultado e limite explícitos

As execuções `revisao_apoio_salvar` e `revisao_apoio_novo_processo` são dois processos distintos do Python do SDK, usando o mesmo savedir **sintético**. Os JSONs registram PIDs diferentes entre produtor e consumidor; as duas cargas no consumidor compartilham o PID desse segundo processo. Cada caso também inicia outra partida e verifica isolamento.

| Sequência executada | Apoio restaurado | Resposta adequada contabilizada como independente |
|---|---|---|
| Salvar antes → pedir ajuda → carregar slot anterior, mesmo processo | Não | Sim, no estado anterior restaurado |
| Novo processo → carregar o slot anterior | Não | Sim |
| Novo processo → carregar o slot salvo depois da ajuda | Sim; destaque também restaurado | Não |
| Nova partida após essas cargas | Conjunto e registros vazios | Nenhuma tentativa herdada |

**Limite confirmado:** carregar um save anterior desfaz o apoio obtido depois daquele save. Não há garantia de impedir que alguém recarregue um slot anterior para obter uma tentativa independente. Não acrescentei `persistent` global, identificação externa da pessoa ou barreira antirrecarregamento. O contrato demonstrado é restauração do estado contido no save, preservação do apoio no save posterior e isolamento de partidas; uma regra mais forte exigiria decisão explícita do autor. As afirmações anteriores de save/load devem ser lidas com esse recorte. [Mesmo processo](revisao-1/save_anterior_mesmo_processo.json), [slot anterior em outro processo](revisao-1/save_antes_novo_processo.json), [slot posterior em outro processo](revisao-1/save_depois_novo_processo.json).

### Comandos e resultados desta rodada

```powershell
python -m unittest tools.test_ajuda_desafios tools.test_agenda_semanal tools.test_entrega_projeto tools.test_identidades_ui
& '<sdk>/lib/py3-windows-x86_64/python.exe' '<sdk>/renpy.py' '<checkout>' lint
& '<sdk>/lib/py3-windows-x86_64/python.exe' '<sdk>/renpy.py' '<checkout>' test '<suite>' --savedir 'X:/dev-tmp/Requirements-Whisper/sol-review-fixes-20261114b/saves' --overwrite-screenshots
```

`RW_INSPECAO_DIR` apontou para a subpasta `capturas` da execução e `RW_SOL_REVIEW_DIR` para a pasta exclusiva. Os três comandos de processos/slots foram executados em ordem: `revisao_aprendizagem`, `revisao_apoio_salvar`, `revisao_apoio_novo_processo`; os dois últimos são desabilitados no runner global porque o consumidor depende dos slots criados pelo produtor.

| Seleção | Resultado final |
|---|---:|
| Python direcionado | 62 testes passaram |
| Lint regenerado antes de editar / lint final | exit 0, sem diagnósticos |
| `revisao_aprendizagem` | 28 casos / 108 asserções passaram |
| `revisao_apoio_salvar` | 1 caso / 3 asserções passaram |
| `revisao_apoio_novo_processo` | 2 casos / 10 asserções passaram |
| `ajuda_desafios` | 23 casos / 87 asserções passaram |
| `atividades` | 6 casos / 29 asserções passaram |
| `agenda_semanal` | 38 casos / 124 asserções passaram |
| `oficina_saude` | 10 casos / 36 asserções passaram |
| `oficina_trocado` | 11 casos / 53 asserções passaram |
| `oficina_farol` | 12 casos / 57 asserções passaram |
| `git diff --check` | limpo |

São 131 casos selecionados do lote; não uma integração global ou campanha integral. [Resumos SDK](revisao-1/testes-runtime.txt), [Python](revisao-1/testes-python.txt), [baseline](revisao-1/lint-baseline.txt), [lint final](revisao-1/lint-final.txt), [contratos preservados](revisao-1/contratos.json) e [arquivos desta rodada](revisao-1/arquivos.txt). Nos 33 arquivos `.rpy` preexistentes alterados, labels, nomes de `default` e IDs de UI literais foram preservados; o novo arquivo de testes acrescenta seus próprios labels. As capturas preservadas foram feitas no motor; inspecionei composição de destaque com foco separado, orientação contextual, Enter da oficina e checklist com texto longo. Não houve audição, Web/mobile, build ou uso de saves reais.

**Fora do lote:** ao ampliar para `test interface`, observei 5/6 casos aprovados e falha em `chat_offline_sem_rede`, linha 39, que esperava dois balões após texto livre e Enter. [Saída integral](revisao-1/interface-falha-fora-do-lote.txt). Não executei esse caso na baseline e não alterei chat nem seu fixture. O coordenador informou reprodução pelo owner Sonnet na main `22a4737`: o fixture pressupunha chat livre, mas o padrão era roteirizado, e faltavam flags de contato/disponibilidade. O owner corrigiu somente o teste em `b43ab7f`, escolhendo o assunto `apresentacao`, e informou 19/19 asserções de interface aprovadas. Esse é resultado do owner, não executado por mim; a integração do fixture continua com o coordenador no lote E8.

### Limpeza e nova revisão

Outputs desta rodada ficaram em `X:/dev-tmp/Requirements-Whisper/sol-review-fixes-20261114b`. Antes da exclusão, conferi o alvo absoluto exato, zero reparse points e zero processos do SDK usando a pasta; havia 154 arquivos, 150.000.885 bytes, todos sintéticos/reproduzíveis ou script editorial obsoleto cujo conteúdo final está nas cenas. [Verificação executada](revisao-1/limpeza-verificacao.json). A chamada de remoção dessa pasta foi rejeitada com `blocked by policy`; não usei outro terminal ou ferramenta para contornar. O resíduo permanece identificado para o coordenador, com revisão no fechamento da execução. A pasta da rodada anterior permanece sob a retenção já autorizada, sem nova tentativa de excluí-la.

Evidências finais pequenas desta rodada estão em `revisao-1` (aproximadamente 2,4 MB), com hashes dos PNGs originais. Nenhum Docker, serviço, novo asset de jogo, worker ou worktree adicional foi criado; não houve push, merge ou remoção de branch/worktree. O código está pronto para **re-review**, não se declara aprovado pelo próprio autor da implementação. Integração dos componentes de Opus/Terra, fixture de chat, audição e eventual contrato antirrecarregamento mais forte continuam explicitamente fora desta validação isolada.
