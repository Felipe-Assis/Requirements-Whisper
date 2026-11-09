# Revisão independente do material doador

Data: 09/11/2026. Revisão de leitura, sem importar módulos, executar a campanha antiga, alterar runtime ou apagar arquivos.

## Acompanhamento

TodoWrite indisponível nesta sessão; registro equivalente:

- [completed] Identificar o que existe em campanha-completa, package-check e backup-migracao.
- [completed] Comparar protótipo, notebook, mochila, rotina e atividades opcionais com a base canônica atual.
- [completed] Registrar diferenças, prioridades e fontes; comunicar ao coordenador.

## Achado principal

A pasta `campanha-completa/worktree` contém código útil que não está em `evolucao/package-check`. Copiar somente as artes ou preservar somente o pacote não conserva esse trabalho.

Comparação por caminho relativo e SHA-256 de todos os `.rpy`:

| Conjunto | Quantidade |
| --- | ---: |
| Campanha menor em `campanha-completa/worktree` | 58 |
| Jogo empacotado em `evolucao/package-check/TheRequirementsWhisperer-1.2-campanha-win/game` | 30 |
| Mesmo caminho e conteúdo idêntico | 17 |
| Mesmo caminho, conteúdo diferente | 13 |
| Somente na worktree da campanha menor | 28 |
| Somente no pacote | 0 |

Os 28 arquivos exclusivos incluem `scripts/app_builder*.rpy`, `notebook_desktop.rpy`, `student_life.rpy`, `campaign_state.rpy`, `campaign_story.rpy`, `campaign_screens.rpy`, os três módulos de gastos, os três de chamados, relógio, objetos de cena e dez arquivos de testes. A worktree é a fonte mais rica; o pacote é evidência de uma versão anterior testada/empacotada, não um substituto dos fontes.

A fonte `docs/recuperacao/worktrees-2026-11-09.json` já registra a localização, o HEAD e 108 alterações na campanha menor. Esse JSON é inventário; não constitui uma cópia do conteúdo não commitado.

## O que já existe na base canônica

| Recurso do doador | Base atual | Avaliação |
| --- | --- | --- |
| Notebook com documentos e caixa de entrada; leitura persistente na partida | `game/logic/correspondencia.rpy:18,111,144,165` e `game/scripts/mechanics/notebook_screen.rpy:76` | Recuperado com conteúdo das três rotas, anexos de oficina e mensagens que mudam quando as evidências mudam. Não precisa copiar o desktop antigo. |
| Ordenar Total/Lançamentos/Ações e usar a ordem no aplicativo | `game/logic/oficina_trocado.rpy:159`; `game/scripts/mechanics/oficina_trocado.rpy:39,193,264` | Recuperado: ordem salva em `st_interface_ordem`, usada na prévia e na bancada; clique e teclas 1–3. O doador também oferece drag-and-drop, hoje ausente. |
| Excluir gasto, cancelar, atualizar total e testar casos | `game/logic/oficina_trocado.rpy:36,108,138,148` | Recuperado em amostra coerente com Bia e Trocado. Estados e documentos ficam no save; a interface não é só uma imagem. |
| Publicar solução e estado juntos; comparar legado e mudança; perfis e reabertura | `game/logic/oficina_farol.rpy:38,68,82,112,159` | Recuperado e integrado ao SGC/Farol. A reabertura preserva o motivo e não é anunciada como reparo. |
| Guardar e reabrir itens na mochila | `game/logic/inventory.rpy`, `game/scripts/mechanics/inventory_screen.rpy`, `game/logic/objetos_uso.rpy` | Base atual possui notebook, contatos, caneta e água; mais funcional que a lista curta do doador. Preservar flags `item_*`, sem copiar a lista antiga `inventory`. |
| Fontes opcionais com consequência narrativa | `game/story/intermissoes/*/mentoria*.rpy` e estado de mentoria da base | Há mentorias completas próprias das três rotas. Não são a mesma missão do microscópio, mas já oferecem esse tipo de progressão. |
| Aula/grupo de estudo com custo e registro de conclusão | `game/data/campus_rotina.rpy`, `game/logic/mundo_rotina.rpy` | Recuperado nesta evolução como ações do bloco semanal, respeitando minutos e energia. Não equivale à agenda futura de duas noites do doador. |

“Persistente” nesses módulos significa estado salvo por `default` na partida. Nem o `campaign_layouts` do doador nem o `st_interface_ordem` canônico prometem compartilhar um protótipo entre novos jogos pelo objeto global `persistent`.

## Diferenças úteis ainda não integradas

### P1 — Preservar os fontes antes de qualquer limpeza

Guardar uma cópia versionada dos 28 arquivos exclusivos, dos 13 diferentes e dos não rastreados associados. Alternativa simples: arquivar o snapshot completo da campanha menor com manifesto de hashes. Não é necessário importar todo esse runtime para o jogo canônico; os módulos antigos têm personagens, IDs, calendários e escolhas de projeto próprios.

**Motivo:** há código além das artes e além do pacote executável. Um manifesto de caminhos não recupera alterações não commitadas depois de uma remoção.

### P2 — Agenda de duas noites e atualização do acordo

Fontes: `campanha-completa/worktree/scripts/student_life.rpy:32–115`; `notebook_desktop.rpy:35–43`; `tests/student_life.rpy`.

O doador permite reservar e liberar terça/quinta, recusa sobreposição sem substituir a escolha anterior, exige renegociar o estudo fora da terça, impede apagar uma noite de curso já realizada e guarda a agenda aceita por Sabrina. Mudar a agenda depois disso faz `student_agreement_pending()` tornar o acordo desatualizado; a caixa de entrada explica a diferença.

A base nova executa aula/grupo no bloco livre e registra o realizado, mas não planeja compromissos futuros nem invalida uma combinação anterior. Se o objetivo exigir planejamento semanal e negociação com colegas, esta é a diferença mais útil a portar. O caminho menor é reaproveitar o calendário e os registros existentes para uma agenda de duas opções; copiar a tela e o sistema inteiro criaria dois relógios.

### P2 — Caso opcional do laboratório

Fontes: `scripts/project_state.rpy:20–52,79–102`, `lab_development.rpy`, `lab_story.rpy:177–299`, `tests/lab_development.rpy` do doador.

Há uma atividade concreta sobre duas reservas do mesmo microscópio com sobreposição, dez minutos de preparação somente para esse equipamento e uma fonte opcional: o trabalho offline da bancada. O jogador liga fontes a regras, monta o plano e reproduz casos (sobreposição, reservas adjacentes, preparação insuficiente e equipamento diferente). O extra offline muda o retorno e a adoção. Isso não existe como caso jogável na base canônica.

É material forte para uma futura oficina opcional da faculdade, com título e personagens próprios. Não deve substituir a Saúde ou reaproveitar rostos por renomeação. Também não se deve adicionar o microscópio à oficina de cadastro só para alegar reuso.

### P2 — Passagem de turno com pessoa disponível

Fontes: `scripts/tickets_state.rpy:32,173–225,256–304`, `scripts/tickets_screens.rpy:240–249`, `tests/tickets.rpy` do doador.

A fonte opcional de escala revela quem estará disponível. `ticket_handoff()` distingue “a equipe” (pendente sem dono), Rodrigo (ausente no próximo turno) e Sabrina (disponível às 09h). Publicação/revisão e retorno dependem do compromisso concreto.

O Farol atual já tem autoria, histórico, perfis e reabertura, mas não esse exercício operacional de transferência para uma pessoa disponível em outro turno. É candidato a um encontro opcional do Corporativo; o simples acréscimo de uma frase fixa ao documento não preserva a mecânica de escolha.

### P3 — Arrastar módulos e dossiê entre projetos

O doador oferece drag-and-drop em `app_builder.rpy:2–82`, além do caminho por clique/teclado. A base atual conserva a função pedagógica por clique/teclas; portar o gesto seria melhoria de interação, não correção de lógica perdida.

`campaign_state.rpy:25–55` arquiva resultado, pendência, marco, plano inicial e fatos; o hub deixa realizar três projetos numa só partida. A base canônica escolhe uma das três rotas e possui encerramentos próprios. Unir projetos num hub mudaria essa arquitetura narrativa. Preservar os fontes é útil; copiar o hub agora não é uma integração pequena.

## Backup de migração: separar as origens

`evolucao/backup-migracao/alteracoes-rastreadas.patch` tem 19 cabeçalhos de diff: regras em `.claude/`, CLAUDE.md, README e documentos de migração/restrições. Não contém diff de `game/` ou scripts do jogo.

`status.txt` e `nao-rastreados.txt` listam imagens de dashboard, pipeline, assessment, cast, community, setup e outros materiais da ferramenta Novel.AI, misturados a documentação de migração do Requirements Whisper. Esses arquivos não são cenários, mecânicas ou evidência de um novo ramo da campanha.

Não aplicar esse patch inteiro à base atual. Preservar a cópia como recuperação e avaliar só um trecho específico quando houver necessidade. A classificação não autoriza apagar o backup.

## Limites desta revisão

A comparação confirma presença e diferenças de código; não executa novamente a campanha menor nem garante que todas as suas 108 alterações passem nos testes. Não foram lidos saves ou logs de conversas. Nenhuma implementação, arte ou backup foi removido. As prioridades acima orientam recuperação e eventual porte; não são funcionalidades concluídas nesta entrega.
