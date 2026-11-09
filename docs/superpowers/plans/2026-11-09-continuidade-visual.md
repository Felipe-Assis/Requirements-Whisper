# Continuidade visual e sistêmica — plano de implementação

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development ou superpowers:executing-plans para executar as tarefas. As caixas abaixo representam trabalho futuro, não conclusão.

**Goal:** Resolver as oito lacunas da edição 1.3, completando o elenco visual e tornando exploração, documentos, compromissos e desfechos coerentes com a partida.

**Architecture:** Evoluir os dados e helpers Ren’Py atuais. Imagens ilustram pessoas e objetos; telas renderizam conteúdo interativo a partir do estado salvo. Separar o ensaio do produto de sua incorporação à entrega e separar resultado técnico de aprendizagem e amizade.

**Tech Stack:** Ren’Py 8.5.3, Python do SDK, PNG com transparência real, gerador de imagens do Codex e atlas HTML/JavaScript existente. Sem nova dependência de aplicação.

**Spec:** [Direção e decisões de design](../specs/2026-11-09-continuidade-visual-design.md). Ler ambos antes de executar.

Base documental: `eb9a294`. Este pedido entrega o plano; não cria sprites ou funcionalidades novas. A execução continua usando a pasta canônica, não a cópia antiga nem o doador.

## Global Constraints

- Base canônica única: `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`.
- Ren’Py 8.5.3; reutilizar `store`, helpers e telas existentes; sem segundo relógio.
- Preservar abertura, três rotas, mapa, mochila, celular, deslocamentos e saves.
- Novos textos usam `NOME_*` e tradução; personagens novos preservam os seis IDs existentes.
- Cada recurso visual precisa de chamada alcançável no roteiro, revisão de identidade e captura no motor.
- Geração/edição de imagens pelo gerador do Codex, com referência e procedência; sem substituir identidades existentes.
- Testar clique, teclado, fonte ampliada e save/load; artefatos lêem o mesmo estado em todos os pontos.
- Não excluir material doador, traduções locais ou alterações do autor para facilitar a integração.
- Atlas diferencia planejado, implementado, testado no motor e observado com jogadores.

## Review Focus

1. Save antigo no meio da semana: não inserir compromissos no passado nem repetir recompensa. Testes nas tarefas 6 e 7.
2. NPC só mencionado, nunca encontrado: não liberar retorno/roupa como se tivesse sido apresentado. Teste na tarefa 2.
3. Mudança depois do ensaio: relatório antigo não aprova a versão nova; falta de evidência não é falha observada. Testes nas tarefas 4 e 5.
4. Resposta remota tardia ou com conhecimento futuro: não aparecer no contato errado nem alterar progresso. Testes na tarefa 8.
5. Composição com muitos personagens ou texto longo em inglês/fonte maior: preservar rosto, objeto clicável e controles acessíveis. Testes nas tarefas 1–4 e revisão final.

## Organização da execução

| Onda | Trabalho | Dependência e limite |
| --- | --- | --- |
| A | Recuperação do inglês; briefs/retornos dos seis NPCs | Frentes independentes. Preservar material local antes de gerar ou mover arquivos. |
| B | Primeiro trecho visual completo em cada rota | Um NPC, uma interação e um retorno verificável; corrigir composição antes de produzir o restante. |
| C | Completar expressões/roupas, ampliar exploração e documentos | Reaproveitar o padrão aprovado na onda B. |
| D | Entrega com estado e finais em três dimensões | A classificação depende da publicação da revisão, não só do ensaio. |
| E | Planejamento de agenda e contexto factual do chat | Em paralelo, com contratos de estado separados. |
| F | Duas noites reais, serviço remoto e playtest | Cronologia/migração, backend e participantes são dependências explícitas. |

Equipe sugerida com até quatro agentes simultâneos: coordenador; worker de narrativa/arte; worker de estado/UI; revisor independente. Usar um modelo de código com esforço alto para estado/save e revisão; esforço médio para inventário, atlas e documentação. Geração visual usa o gerador de imagens com as referências aprovadas. Claude pode ser uma segunda leitura editorial se estiver disponível, mas não é dependência da execução.

Cada worker recebe arquivos exclusivos e a orientação de preservar trabalho alheio. `characters.rpy`, `learning.rpy`, `intermissao.rpy`, o gerador do atlas e o contrato de preservação têm um integrador por vez. Rodadas gráficas do SDK são seriais no mesmo checkout. Não fazer merges de telas/estado sem conferir a composição no motor.

## Tarefa 1 — Recuperar e versionar o inglês

**Arquivos:** `game/.gitignore`, `game/tl/english/**/*.rpy`, `game/screens.rpy`; criar `docs/validacao/localizacao-continuidade.md` e arquivo de recuperação fora de `game/` para entradas órfãs sem destino; ampliar `game/tests/interface.rpy` e criar `game/tests/localizacao.rpy`.

**Interfaces:** preservar `Language("english")`, os IDs de tradução atuais válidos, tags de personagem e interpolações. Não acrescentar aliases de imagem sem arte correspondente.

- [ ] Inventariar os arquivos ignorados, hashes e diferenças; salvar uma cópia recuperável antes de rodar geração de tradução. Conferir fontes em inglês também no checkout de testes, que hoje não os recebe pelo Git.
- [ ] Criar os casos `atributos_do_ingles_resolvem` e `troca_de_idioma_preserva_partida`; demonstrar a falha dos atributos `developer_coding enthusiastic` e `developer_test neutral` da tradução antiga.
- [ ] Comparar os dois trechos ao roteiro português e escolher a expressão canônica que representa a fala. Relacionar órfãos ao texto atual; não remover em massa nem recriar todos os IDs.
- [ ] Versionar somente os fontes de tradução mantidos. Gerar entradas faltantes pelo SDK, traduzir UI/rotas novas e revisar termos, voz e nomes; `.rpyc`, saves e caches continuam ignorados.
- [ ] Rodar `lint --compile`, suíte `localizacao` e capturas de fala, escolha e documento com texto maior em PT/EN. A edição inglesa só é declarada completa após revisão das três rotas; enquanto parcial, essa condição fica visível.
- [ ] Registrar cobertura real, preservar o arquivo de recuperação e commitar esse lote sem incluir mudanças preexistentes do autor.

## Tarefa 2 — Dar rosto, atuação e retorno aos seis NPCs

**Arquivos:** `game/data/characters.rpy`, `game/data/character_names.rpy`, `game/data/figurinos_integracao.rpy`; `game/story/intermissoes/saude/mentoria_encontros.rpy`, `saude/s02.rpy`, `saude/s05.rpy`, `game/story/intermissoes/startup/mentoria.rpy`, `startup/s03.rpy`–`s06.rpy`; criar `saude/retornos_pessoas.rpy`, `startup/retornos_pessoas.rpy` e `game/logic/retornos_pessoas.rpy`; adaptar agendas em `game/data/intermissoes_saude.rpy` e `intermissoes_startup.rpy`.

**Arte:** `game/images/characters/<id>/` para base; `game/images/evolucao/figurinos/` para roupa alternativa. Registrar referências, prompts e revisão em `docs/arte/figurinos-proveniencia.json`. IDs: `saude_npc_recepcao`, `saude_npc_ivo`, `saude_npc_celia`, `st_npc_joana`, `st_npc_rayane`, `st_npc_italo`.

**Interfaces propostas:** `npc_encontro_registrar(cid, semana)` registra a primeira aparição; `npc_retorno_disponivel(cid, semana)` exige introdução e ocasião posterior. Persistir um dicionário de encontros, sem criar contatos/amizade para pessoas que hoje não usam esses sistemas. Em saves antigos, progresso canônico de mentoria pode comprovar apresentação, mas semana desconhecida não autoriza retorno retroativo: estabelecer a próxima ocasião futura.

- [ ] Escrever briefs dos seis personagens a partir da tabela da especificação. Confirmar a segunda aparição de Ivo, Célia e Ítalo antes de gerar suas roupas alternativas; menção numa planilha não conta como encontro.
- [ ] Criar testes `retorno_exige_apresentacao`, `retorno_exige_passagem_de_tempo`, `retorno_opcional_nao_bloqueia_rota` e `save_antigo_nao_inventa_encontro`; adicionar testes de tags resolvidas ao `game/tests/figurinos.rpy`.
- [ ] Gerar um neutral de cada pessoa, revisar identidade e montar a primeira cena real. Derivar expressões e roupa do neutral aprovado. Meta final dos seis: duas roupas × três estados expressivos, 36 sprites.
- [ ] Centralizar os seis `Character` existentes em `game/data/characters.rpy`, mantendo nomes de variáveis/IDs, acrescentando `image=` e removendo apenas as declarações duplicadas das cenas. Usar constantes `NOME_*` para nomes.
- [ ] Integrar `show/hide` em cada entrada/saída, alternando interlocutores quando os lados da tela já estiverem ocupados. Preservar os transforms existentes ao trocar expressão; não reaplicar zoom acumulado.
- [ ] Concluir as três cenas curtas de retorno, suas condições de agenda e memória. O figurino de retorno permanece coerente até a despedida, inclusive nos ramos de escolha e cansaço.
- [ ] Verificar todos os encontros no SDK, fonte maior, save/load e variantes terraço/bandejão. Rever alpha, mãos, rosto, pés, escala e props sobre fundos claros/escuros. Atualizar o atlas com imagens e descrições de papel, substituindo “NPC” genérico.
- [ ] Atualizar `tools/test_figurinos.py` para a cobertura de 29 identidades e verificar que os testes descobrem as seis novas declarações. Integrar somente assets realmente usados e commitar.

## Tarefa 3 — Completar atuação dos figurinos existentes

**Arquivos:** `game/data/figurinos_integracao.rpy`, cenas que hoje usam o atributo `retorno`, `game/tests/figurinos.rpy`, `tools/test_figurinos.py` e registros de arte. Preservar `game/ui/styles/fala_destaque.rpy` e seus contratos; só alterá-lo se uma falha for reproduzida.

**Interfaces:** manter todos os aliases antigos. Usar novos atributos compostos explícitos para roupa/expressão seguindo `campo_neutral` e `pesquisa_thinking`; não alternar involuntariamente para a roupa original ao usar `positive`.

- [ ] Produzir matriz personagem × roupa × expressão × cena. Auditar as roupas originais e identificar as expressões semanticamente adequadas; a meta é três estados por roupa, não três nomes iguais para todos.
- [ ] Adicionar teste de continuidade de roupa em todas as mudanças de expressão do encontro, incluindo retorno após menu/save/load.
- [ ] Completar primeiro mentores e NPCs mais presentes. Nas alternativas atuais, prever pelo menos 43 imagens adicionais para chegar a três estados: 40 para as vinte roupas de uma pose e três para as três roupas de duas poses.
- [ ] Trocar expressões em falas com intenção clara: dúvida, descoberta, discordância e resolução. Usar reações e pausas pontuais, sem emote em toda fala ou animação contínua obrigatória.
- [ ] Conferir capturas de todos os figurinos usados, além da presença de arquivo/alias; testar transições desligadas, foco e proporção. Atualizar procedência, atlas e commit por lote revisável.

## Tarefa 4 — Expandir ambientes e ligar evidência ao produto

**Arquivos:** `game/logic/interiores_integracao.rpy`, `game/scripts/mechanics/interiores_integracao.rpy`, `mundo_rotina.rpy` nas pastas `logic/` e `scripts/mechanics/`, `game/scripts/mechanics/quarto_objetos.rpy`, `game/logic/objetos_uso.rpy`, `game/logic/correspondencia.rpy`; ampliar as cenas de entrada atuais `saude/s04.rpy`, `startup/s02.rpy` e `corporativo/s01.rpy`; `game/tests/interiores_integracao.rpy`, `objetos_uso.rpy` e `notebook.rpy`.

**Interfaces existentes:** `INTERIOR_EVIDENCIAS`, `interior_anotar()`, `interior_documentos()`, `im_visitar()`, `im_executar()`, `im_poi_bg()`, `im_salas_predio()` e `notebook_documentos()`. Manter a cobrança em `im_executar()`; examinar não cobra de novo.

- [ ] Desenhar um mapa de quatro interações por ambiente, especificando objeto, ação, pré-condição, consequência e fala posterior. Pilotar ambulatório, Trocado e Farol; só depois ampliar quarto, campus e café.
- [ ] Acrescentar regressões: anotar duas vezes cria um registro; emprestar/devolver altera inventário uma vez; informação de outra rota não aparece; objeto inacessível não gera recompensa; Esc fecha uma camada; foco equivale a hover.
- [ ] Gerar/editar bases e objetos usando o cenário como referência. Remover objetos pintados em duplicidade apenas na variante nova; preservar o original. Conferir contato com mesas, perspectiva, luz, sombra e legibilidade do hotspot.
- [ ] Implementar uma cadeia completa por rota: examinar → confrontar informação → decidir → atualizar artefato → NPC retomar o resultado. Usar os flags/IDs de decisão existentes sempre que representarem a mesma escolha.
- [ ] Nas oficinas `oficina_saude.rpy`, `oficina_trocado.rpy` e `oficina_farol.rpy`, acrescentar a decisão explícita de incorporar uma revisão à entrega demonstrada. Criar `game/logic/entrega_projeto.rpy` com `projeto_publicar(rota)` capturando configuração, revisão e resultados atuais, e `projeto_entrega(rota)` como leitura sem mutação. Publicar com pendências é permitido e identificado; repetir não duplica recompensa.
- [ ] Testar `editar_invalida_ensaio_sem_apagar_entrega_anterior`, `publicacao_nao_reusa_testes_de_outra_revisao` e `save_reabre_mesma_demonstracao`. O estado da entrega é uma cópia versionada de dados simples, sem ponteiro para um dicionário mutável do ensaio.
- [ ] Abrir os mesmos documentos/protótipos no notebook, no encontro posterior e no epílogo. Mostrar diferenças reais e pendências. Separar ilustração e protótipo por legenda contextual; manter texto/botões no Ren’Py.
- [ ] Adicionar arrastar apenas onde houver ganho claro, como ordenar cartões, mantendo a mesma função de operação por clique/teclado. Testar cancelamento e drop fora do destino sem alterar estado.
- [ ] Capturar os seis ambientes, manhã/tarde/noite quando disponíveis, texto maior e navegação interna. Atualizar atlas/contrato e commitar os três primeiros antes de ampliar aos demais.

## Tarefa 5 — Separar projeto, aprendizagem e relações nos finais

**Arquivos:** criar `game/logic/avaliacao_projeto.rpy`; modificar `game/logic/learning.rpy`, `game/data/routes.rpy`, `game/story/act5_implementacao/scene_21_avaliacao_final.rpy`, `game/story/rota_startup/estado_startup.rpy`, `game/story/rota_corporativo/estado_corporativo.rpy` e suas telas/cenas de resumo. Testes: `game/tests/rotas.rpy`, `game/tests/ponta_a_ponta.rpy` e novo `game/tests/avaliacao_projeto.rpy`.

**Interfaces propostas:** `projeto_avaliar(rota)` lê `projeto_entrega(rota)` e retorna `{status, casos, pendencias, revisao}`, com status `consistente`, `pendente`, `revisao` ou `nao_avaliado`. Cada caso conserva resultado observado, criticidade e origem. `route_final_grade()` permanece a entrada pública de compatibilidade; novos resumos usam as dimensões separadas e não ocultam `nao_avaliado` numa nota.

- [ ] Codificar os casos e prioridades exatos da régua da especificação, começando por fixtures de entrega: tudo passou; falha crítica; caso ausente; revisão desatualizada; sem entrega. Não incluir amizade no cálculo técnico.
- [ ] Criar `amizade_nao_compensa_falha`, `projeto_corrigido_preserva_primeira_tentativa`, `autoavaliacao_nao_e_demonstracao` e `save_antigo_sem_evidencia_nao_recebe_nota_inventada`.
- [ ] Implementar avaliação por evidência da versão demonstrada. Para Saúde, unificar a regra hoje duplicada em `final_saude()` e na cena 21. Para Startup/Corporativo, separar flags de correção final da primeira decisão em `aprendizagem`.
- [ ] Apresentar três colunas: comportamentos da entrega, trajetória de aprendizagem e relações. Uma atividade demonstrada com ajuda continua indicada como tal. Resultado antigo já apresentado fica identificado como histórico.
- [ ] Reescrever apenas as transições/epílogos necessárias para quatro combinações: produto consistente/equipe próxima; consistente/distante; pendências/próxima; falha crítica/distante. Não reduzir tudo a uma troca de medalha.
- [ ] Testar todas as combinações nas três rotas, ausência de atividade opcional e revisão posterior ao erro. Acrescentar capturas dos três painéis com conteúdo longo; commitar sem apagar finais históricos.

## Tarefa 6 — Agenda de planejamento e renegociação

**Arquivos:** criar `game/logic/agenda_semanal.rpy`, `game/scripts/mechanics/agenda_semanal.rpy`, `game/tests/agenda_semanal.rpy`; integrar `game/logic/correspondencia.rpy`, `game/scripts/mechanics/notebook_screen.rpy`, `game/data/campus_rotina.rpy` e os encontros de mentoria de cada rota.

**Interfaces propostas:** `agenda_reservar(semana, noite, atividade) -> bool`, `agenda_liberar(semana, noite) -> bool`, `agenda_confirmar(semana)`, `agenda_pendente(semana) -> bool`. Estado por rota/semana: reservas, acordo confirmado como cópia e realizações. Noites válidas: `terca` e `quinta`; uma atividade por noite. Nenhum desses helpers altera o relógio ou marca presença por reservar.

- [ ] Escrever os testes antes da tela: conflito preserva escolha anterior; quinta para estudo depende de renegociação; curso somente quinta; mudar reserva mantém a cópia do acordo e sinaliza pendência; noite realizada não pode ser alterada; save/load conserva tudo.
- [ ] Adaptar as regras de `scripts/student_life.rpy` do doador, sem copiar `campaign_set_clock()` nem nomes/IDs da campanha menor.
- [ ] Criar calendário visual de duas noites, com horário, atividade e estado reservado/combinado/realizado. Mostrar o acordo anterior ao lado da alteração solicitada; não comunicar pendência só por cor.
- [ ] Integrar a conversa de confirmação aos mentores atuais. Documento e mensagens do notebook usam os mesmos dados; conversa posterior lembra a mudança concreta.
- [ ] Marcar realização somente quando a atividade for executada. Nesta etapa, manter os blocos atuais e identificar o recurso como planejamento; não anunciar navegação em duas noites.
- [ ] Testar mudança após confirmação, curso realizado, save durante renegociação e recusa sem perder progresso. Atualizar atlas e commitar esta entrega independente.

## Tarefa 7 — Transformar terça/quinta em noites jogáveis

**Dependência:** tarefa 6 e mapa explícito da cronologia das três rotas. Não é requisito para entregar o planejamento; é requisito para anunciar duas noites executáveis.

**Arquivos:** `game/logic/intermissao.rpy`, `game/logic/state_time.rpy`, `game/scripts/mechanics/intermissao_fluxo.rpy`, `game/data/intermissoes_saude.rpy`, `intermissoes_startup.rpy`, `intermissoes_corporativo.rpy` e cenas semanais de entrada; ampliar `game/tests/intermissoes.rpy`, `mundo_rotina.rpy`, `agenda_semanal.rpy` e testes de save legado.

**Contrato proposto:** `im_iniciar(semana, bloco="principal")` mantém chamadas antigas. Criar histórico por `(rota, semana, bloco)` e preservar `im_feitas[rota][semana]` como agregado de compatibilidade. Apenas um caminho escreve os resultados; o agregado é atualizado junto, sem apagar os blocos anteriores. O relógio existente recebe a identificação de noite; não nasce outro contador de horas.

- [ ] Mapear para cada rota/semana as cenas antes/depois das duas noites; verificar narrativas de manhã, deslocamentos e sexta. Registrar esse mapa em `docs/design/cronologia-semanal.md` antes de editar fluxo.
- [ ] Criar os testes `quinta_preserva_terca`, `reabrir_bloco_nao_repete_recuperacao`, `custo_uma_vez`, `tetos_semanais_nao_multiplicam`, `save_legado_continua_semana_atual` e `ultima_semana_legada_nao_injeta_noites`.
- [ ] Migrar registros antigos para bloco `legado`, sem reexecutar efeitos. Fixar entrada das noites novas na próxima semana completa; saves na última semana preservam o percurso antigo até o final.
- [ ] Implementar orçamento explícito de 90 minutos por noite, curso 60 min e grupo 45 min. Para as recompensas de intermissão, manter +1 por pessoa e +2 no total por semana, compartilhados entre os blocos: mudar de noite não concede nova cota. Isso não altera recompensas narrativas externas à intermissão. Descanso/energia são cobrados ou recuperados uma vez por atividade concluída.
- [ ] Inserir transições e cartelas de passagem de dia. Testar a ordem terça → quinta → bloco principal, sem voltar o relógio dentro do mesmo dia. Se uma semana não comportar as duas noites sem contradizer cenas, manter o fluxo antigo nela e indicar isso no calendário.
- [ ] Testar faltas, renegociação, energia baixa, última noite, fim da semana e conclusão das três rotas. Não forçar que o jogador faça curso para terminar a história. Só então marcar “duas noites jogáveis” no atlas e commitar.

## Tarefa 8 — Contexto factual e validação do chat remoto

**Arquivos:** `game/logic/chat_contexto.rpy`, `game/python/chat_backend.rpy`, `game/scripts/mechanics/chat_screen.rpy`, `game/logic/correspondencia.rpy`; ampliar `tools/test_chat_contextual.py`, `game/tests/chat_contextual.rpy`; criar `docs/design/contrato-chat-contextual.md`.

**Interfaces propostas:** `chat_contexto_publico(contato) -> dict` contém versão de contrato, rota, marco e lista permitida de fatos já conhecidos por aquele contato. Marcos são registrados em pontos narrativos explícitos; não deduzir revelação somente pela semana. A resposta continua entrando como texto por `drain_pending_response()`/`chat_guardar()`.

- [ ] Mapear fatos por rota, marco e contato. Especificar o que o NPC sabe porque presenciou, recebeu por conversa ou participou do projeto. A descoberta do jogador não implica automaticamente conhecimento de todo NPC.
- [ ] Testar a mesma pergunta antes/depois de um fato; contato ausente; troca de rota; conteúdo futuro; acordo desatualizado; escrita livre contendo tags; save com resposta pendente. Conferir que nenhuma resposta altera progressão.
- [ ] Implementar o seletor factual local e usá-lo também no fallback. Manter histórico, cancelamento/token e fila transitória existentes.
- [ ] Localizar o código/contrato do serviço remoto antes de modificar o payload. Documentar formato aceito, comportamento sem contexto e negociação de versão. O servidor não está neste repositório: sem compatibilidade comprovada, conservar o POST atual e entregar somente o contexto local.
- [ ] Quando o serviço aceitar a extensão, enviar somente o contexto permitido no modo online identificado. Não embutir roteiro/estado inteiro na mensagem para contornar um contrato incompatível.
- [ ] Executar testes com transporte falso e depois com serviço real usando dados sintéticos. Registrar disponibilidade, latência observada, contexto respeitado, tom e possíveis spoilers. O fato de o cliente filtrar dados não garante que o assistant remoto não conheça o roteiro futuro.
- [ ] Se a validação real falhar, manter modo local utilizável e status remoto “não validado”. Se passar, atualizar o relatório com data/escopo. Não afirmar que toda resposta futura será correta. Commitar cliente/contrato e evidências sem segredos ou histórico pessoal.

## Tarefa 9 — Medir duração, compreensão e diversão

**Arquivos:** criar `docs/pesquisa/playtest-continuidade.md` e `docs/pesquisa/sessoes-continuidade.csv` como registros manuais sem identificação pessoal; atualizar `docs/catalogo/integral-guide.js` somente com resultados observados.

**Interfaces:** protocolo humano, sem telemetria automática. O relógio do jogo não serve como cronômetro da sessão; autopiloto verifica continuidade técnica, não duração humana.

- [ ] Preparar roteiro com abertura, mapa, objeto, documento, consulta ao notebook e entendimento de consequência. Separar tempo ativo, pausa, releitura e ajuda.
- [ ] Realizar primeiro ciclo com seis pessoas, duas por rota. Começar pelo trecho inicial e depois acompanhar uma rota completa em quantas sessões forem necessárias. Pessoas reais e sua disponibilidade são dependência externa; não simular participantes.
- [ ] Registrar onde houve desejo de explorar, confusão entre exemplo/protótipo, dificuldade de navegação e sensação de exercício repetitivo. Pedir que a pessoa explique uma consequência com suas palavras, sem transformá-la numa prova surpresa.
- [ ] Priorizar os pontos em que duas pessoas precisaram da mesma ajuda. Ajustar texto, encenação ou navegação e repetir o trecho com pessoas que não tenham decorado a solução.
- [ ] Publicar faixa observada por rota e perfil de uso, tamanho da amostra e condições. Mediana descritiva pode acompanhar os dados; não apresentar precisão estatística que seis pessoas não sustentam.
- [ ] Antes de anunciar duração comercial, fazer outra rodada após as correções e ampliar a amostra. Sem essas sessões, manter “duração ainda não medida” e registrar apenas o protocolo concluído.

## Tarefa 10 — Atlas, regressão e entrega de cada onda

**Arquivos:** `tools/build_full_catalog.py`, `tools/test_full_catalog.py`, `docs/catalogo/integral.html`, `integral.js`, `integral-guide.js`, `integral-data.js`, `preservation-contract.json`, `docs/catalogo/capturas/` e relatórios de validação.

- [ ] Expor a matriz de cobertura: pessoa, roupa, expressões, encontro real e captura; objeto, evidência, consequência; documento, origem do estado e interatividade. Não confundir imagem presente com conteúdo alcançável.
- [ ] Verificar que “Ilustração”, “Documento da partida”, “Protótipo interativo”, “Captura” e “Proposta” correspondem ao que o usuário abre. Evitar prometer uma oficina nova a partir de um mockup.
- [ ] Rodar testes das áreas modificadas, `lint --compile` no checkout e na pasta principal, e percursos das três rotas quando fluxo/estado mudar. Executar explicitamente as suítes opt-in; não contá-las como aprovadas quando apenas foram ignoradas.
- [ ] Conferir sprites em fundo claro/escuro, objetos em hover/foco, textos normais/ampliados e idiomas disponíveis. Repetir após corrigir falhas de composição, mesmo se os testes de estado já passaram.
- [ ] Rodar `python -m unittest tools.test_figurinos tools.test_chat_contextual tools.test_world_routine tools.test_full_catalog tools.test_catalog_preservation`, `python tools/check_catalog_preservation.py` e `python tools/build_full_catalog.py --check`. Atualizar hashes apenas após revisão intencional; não regravar manifestos históricos para esconder diferenças.
- [ ] Atualizar o atlas com capturas e limites reais, abrir no Firefox, commitar e integrar cada onda na main local. Conferir que o patch do autor permaneceu intacto; remover somente worktree próprio limpo e já integrado. Respeitar qualquer bloqueio de limpeza sem tentar outro mecanismo.

## Critério de encerramento

Os seis NPCs têm presença visual e retorno coerente; as 29 identidades atingem a cobertura de atuação definida; os ambientes priorizados têm interações com efeitos verificáveis; artefatos e epílogos leem a entrega real da partida; amizade não altera avaliação técnica; agenda mantém acordo e histórico sem retroceder o tempo. Inglês, chat externo e duração têm status correspondente à validação efetivamente realizada.

Uma etapa pode ser entregue sem outra dependência externa, mas a lacuna correspondente continua aberta. Não chamar a próxima versão de “qualidade profissional comprovada” sem observar jogadores, revisar a apresentação completa e resolver os problemas encontrados.
