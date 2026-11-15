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
