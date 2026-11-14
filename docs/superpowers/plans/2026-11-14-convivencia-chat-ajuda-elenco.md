# Implementação de convivência, chat, ajuda e elenco

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [x]`) syntax for tracking.

**Goal:** Entregar o desenho aprovado de chat autoral, ajuda nos desafios, reencontros e onze identidades visuais coerentes.

**Architecture:** Ampliar registros, helpers e telas Ren'Py existentes. As frentes de chat, ajuda e arte possuem arquivos próprios; a coordenação implementa os reencontros e integra seus pontos de entrada. O roteiro usa gates de acontecimentos vividos e não deduz fatos da semana.

**Tech Stack:** Ren'Py 8.5.3 / Python 3.12, testes unittest existentes e ferramenta image_gen pelo Codex. Sem novas dependências.

**Spec:** [Desenho aprovado](../specs/2026-11-14-convivencia-chat-ajuda-elenco-design.md).

## Global Constraints

- Não renomear labels ou defaults. Não substituir identificadores antigos, inclusive favor_malu.
- Strings novas de interface usam `_()`; nomes vêm de NOME_*.
- O padrão do chat é roteirizado, sem rede. Preservar transporte futuro, histórico e proteção da thread principal.
- Nina: pele retinta, brincos, cabelo crespo preto grande e muito volumoso, usando a foto apenas como referência de cabelo.
- Não alterar arquivos de instruções, screenshots, áudio ou documentação que já estavam modificados antes deste trabalho.
- Temporários exclusivos em `X:/dev-tmp/requirements-whisper/convivencia-20261114/`; não apagar a foto original enviada pelo usuário no TEMP compartilhado.
- Trabalhar neste checkout, com propriedade de arquivos separada. Commits só pela coordenação, somente dos arquivos da tarefa, integrados na main local; sem push.

## Review Focus

- Save antigo com histórico em andamento: carregar sem travar e sem ligar rede.
- Evento não vivido numa semana adiantada: não oferecer assunto que o pressuponha.
- Ajuda após estado parcial: executar regras reais, manter evidência/entrega e não duplicar recompensas.
- NPC com missão e passeio elegíveis: respeitar local, compromisso, disponibilidade e acesso reservado.
- Redesign em roupa alternativa ou CG noturna: preservar identidade, tom de pele, idade, alpha e enquadramento.

## Task 1: Chat e cadastro completo

**Files:** `game/data/friends_data.rpy`, novos `game/data/chat_roteiros.rpy` e `game/data/contatos_cidade.rpy`, `game/logic/chat_contexto.rpy`, novo `game/logic/chat_roteiro.rpy`, `game/logic/state_flags.rpy`, `game/logic/friendship.rpy`, `game/python/chat_backend.rpy`, `game/scripts/mechanics/chat_screen.rpy`, `contacts_screen.rpy`, `game/ui/styles/chat_styles.rpy`, `tools/test_chat_contextual.py`, novo `tools/test_chat_roteiro.py`, testes `game/tests/` pertinentes. Arquivos de histórias serão integrados pela coordenação, não por esta frente.

**Interfaces:** `chat_roteiro_assuntos(cid)` retorna assuntos elegíveis; `chat_roteiro_escolher(cid, assunto_id, escolha_id=None)` avança e escreve no histórico existente; `chat_conhecer(cid)` registra apenas que a pessoa foi conhecida; `chat_contato_pode_trocar(cid)` consulta elegibilidade para troca explícita. A coordenação pode ajustar a assinatura com o implementador antes de conectar narrativas.

- [x] Escrever testes e observar falha para opções sem rede, história separada, gate factual, primeira apresentação, 47 cadastros, clique repetido, novo nó e migração de save.
- [x] Implementar cadastro dos 24 ausentes sem adicionar a `team`, mantendo desbloqueio/disponibilidade e retratos reais.
- [x] Elaborar conversas próprias consultando os roteiros das três rotas: assuntos semanais dos recorrentes e apresentação/retomada/dois assuntos pessoais dos opcionais, sem spoilers.
- [x] Integrar escolhas na janela do celular; histórico e ramo em andamento persistem; nenhum HTTP automático por assistant_id.
- [x] Executar `python -m unittest tools.test_chat_contextual tools.test_chat_roteiro` e os testes estruturais de contatos afetados. Reportar arquivos e verificações à coordenação.

## Task 2: Ajuda nos desafios

**Files:** `game/screens.rpy`, mecânicas `ambiguidade.rpy`, `rastreabilidade.rpy`, `learning_activities.rpy`, `oficina_saude.rpy`, `oficina_trocado.rpy`, `oficina_farol.rpy`, `campeonato.rpy`, respectivas regras em `game/logic/`, menus pedagógicos em cenas das três rotas e `game/story/favores/02_prova.rpy`. Não editar chat, entradas de NPCs opcionais ou arquivos de reencontros.

**Interfaces:** tela contextual de ajuda usa exatamente `Resolver comigo`; exemplos abertos usam `Ver uma sugestão`. Marcadores de menu identificam uma opção adequada no próprio menu; chamar sua ação existente. Helpers de solução pertencem ao arquivo da atividade e utilizam seus validadores reais.

- [x] Testar ajuda no início, após erro e após operações parciais; clique repetido; pré-requisito clínico; artefato publicado; primeira tentativa sem reescrita.
- [x] Implementar ajuda nas famílias da especificação e nos menus com gabarito explícito, preservando escolhas sem resposta universal.
- [x] Exibir resultado e explicação, manter Continuar e orientar incorporação/publicação normal quando exigida.
- [x] Executar os unittest pertinentes de atividades/oficinas/entregas e adicionar testes específicos significativos. Reportar à coordenação; lint/motor ficam serializados na integração.

## Task 3: Produção de arte e CGs

**Files:** somente sprites/retratos das 11 pessoas do desenho, CGs cuja presença foi confirmada, referências/prompts/manifestos em `docs/arte/convivencia-2026-11-14/`, scripts de produção estritamente necessários em `tools/arte/`. Não editar telas, histórias ou regras de jogo.

**Interfaces:** conservar os caminhos ativos dos assets; gerar cada imagem com a ferramenta embutida pelo Codex, com alvo atual + estilo + nova base. A referência original da foto permanece preservada; guardar cópia durável de referência de cabelo e seu hash no acervo da produção.

- [x] Inventariar todas as referências ativas; salvar hashes e dimensões anteriores. Confirmar visualmente dependências de CG.
- [x] Gerar e inspecionar 11 bases, incluindo cabelo aprovado de Nina. Só então gerar expressões, retratos e figurinos da família.
- [x] Inspecionar todas as imagens produzidas; rejeitar troca de roupa, corpo, idade, escala ou tom de pele involuntária.
- [x] Regerar CGs confirmadas, conservando composição e variantes de horário. Registrar prompts, referências, origens e hashes.
- [x] Executar verificadores visuais/estruturais pertinentes e reportar a relação exata de assets substituídos e qualquer falha. Não declarar concluído enquanto alguma imagem ativa mantiver a identidade antiga.

## Task 4: Reencontros e troca de contatos

**Files:** novos `game/data/convivencia.rpy`, `game/logic/convivencia.rpy`, `game/story/intermissoes/convivencia.rpy`; integrações pequenas em `game/logic/favores_mundo.rpy`, `game/data/favores_mundo.rpy`, mapa/interiores e cenas reais de apresentação, coordenadas com as outras frentes; novo `tools/test_convivencia.py`.

**Interfaces:** consulta pura `convivencia_elegiveis(lugar_id)` retorna pessoas e cenas disponíveis; `convivencia_registrar(encontro_id)` é idempotente e salva por cópia; `label convivencia_encontro(encontro_id)` mostra a cena e opções. Troca de contato usa os helpers da Task 1 sem recontar apresentação em saves antigos.

- [x] Escrever testes para encontro real, semana/local/rota, missão prioritária, não duplicação, recusa e acessos reservados intactos.
- [x] Elaborar os reencontros do desenho com conversas recíprocas e figurinos existentes, priorizando Nina/Aline/Guto/Ademar/Antônio.
- [x] Oferecer trocas explícitas a todos os personagens nomeados nos encontros reais e no primeiro reencontro para saves legados.
- [x] Integrar descoberta/interação no mapa e visitas existentes, sem encontros forçados ou cobrança surpresa de energia/tempo.
- [x] Executar testes de convivência, favores, cidade e presença do elenco.

## Task 5: Integração, revisão e entrega

**Files:** testes de motor, guia/atlas pelos geradores existentes e relatório de validação em `docs/validacao/convivencia-chat-ajuda-2026-11-14.md`.

- [x] Revisar cada frente com subagente independente; corrigir achados e repetir somente os testes afetados.
- [x] Executar lint SDK 8.5.3 e testes integrados de chat, contatos, desafios, entregas e convivência; verificar saves/rollback/teclado/texto maior no motor.
- [x] Atualizar guia/atlas e verificar seus links e inventário. Conferir identidade visual em escala de cena.
- [x] Criar commits concisos somente dos arquivos desta entrega; verificar main local contém os commits e não fazer push.
- [ ] Remover apenas staging, logs, capturas e scripts descartáveis da própria execução depois de preservar prompts/manifestos úteis. Conferir estado Git e espaço livre em C:/X:; registrar sobras e recursos preservados.

**Limpeza bloqueada pelo ambiente:** as tentativas de excluir fontes/staging de arte e descartáveis da coordenação foram rejeitadas antes de iniciar (`blocked by policy`). Não repetir por outra ferramenta. São 463.012.890 bytes retidos, com caminhos/hashes e evidências preservados no [relatório de validação](../../validacao/convivencia-chat-ajuda-2026-11-14.md). Saves sintéticos foram limpos pelo runner; não há processo SDK da tarefa ativo. Nenhum worktree/branch/Docker foi criado. A implementação e as verificações estão concluídas; somente a exclusão desses temporários permanece impedida.

## Baseline e decisões de execução

Antes da implementação: 36 testes de chat/presença/favores passaram. Lint 8.5.3 sem erros/avisos: 6.354 blocos de diálogo, 384 menus, 565 imagens, 135 telas.

O usuário já aprovou o desenho e autorizou execução com subagentes e produção de imagens. Não há nova aprovação intermediária. Ruling: usar propriedade disjunta de arquivos no checkout atual e commits centralizados; isso preserva as alterações anteriores e evita um checkout volumoso descartável. Ruling: implementação paralela autorizada pelo usuário prevalece sobre a recomendação genérica de execução serial da skill; integrações compartilhadas serão feitas pela coordenação.
