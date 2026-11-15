# Plano de evolução da jogabilidade do jogo inteiro

> **Execução futura:** aplicar `superpowers:executing-plans` por entrega, com verificações e commits pequenos. Delegação não está autorizada por este plano; depende de instrução específica do autor. Este documento é o resultado do pedido de planejamento, não uma ordem para começar a implementar nesta revisão.

**Objetivo:** tornar ações, consequências e passagem de tempo compreensíveis e lúdicas nas três campanhas, com interfaces contextualizadas e feedback audiovisual consistente.

**Arquitetura:** evoluir telas, regras e dados existentes no store Ren'Py; manter oficinas, agenda, HUD, inventário e áudio como donos de seus estados. Novas telas retornam escolhas para o fluxo narrativo; não duplicam a lógica de progressão.

**Tecnologia:** Ren'Py 8.5.3/Python 3.12, screen language, imagens e OGG locais, verificadores Python e testes no motor já existentes.

**Especificação:** [direção proposta](../../design/2026-11-14-evolucao-jogabilidade.md). **Evidências:** [relato R01–R23 e galeria](../../reviews/2026-11-14-playtest-jogabilidade.md). **Estado:** plano proposto, tarefas abaixo ainda não executadas.

## Restrições globais

- Preservar identificadores de labels, `default`, rotas, contatos, documentos e decisões existentes; manter `NOME_*`, `_()` e os padrões de init do projeto.
- Usar Ren'Py 8.5.3/Python 3.12 e telas/estilos existentes. Sem novo framework de UI, banco, servidor ou motor de áudio.
- Assets locais; nenhuma geração durante a partida. Texto essencial permanece renderizado pelo motor.
- Uma ação semântica tem um único dono de estado, tempo e feedback; reabertura/foco/releitura não repetem efeitos.
- Validar teclado, mouse, texto maior, mute, movimento reduzido, transições desligadas, save/load e rollback.
- Primeira tentativa independente, ajuda, revisão, ensaio e publicação continuam estados distintos. Recompensa social não aprova resultado técnico.
- Outputs descartáveis em pasta exclusiva `X:\dev-tmp\Requirements-Whisper\<entrega>-<execucao>\`, com `try/finally` para limpeza, conferindo o alvo absoluto antes de excluir. Não apagar saves reais ou evidências únicas. Não criar Docker para estes testes.

## Foco de revisão

1. Save antigo parado em menu/viagem/agenda: continuar sem duplicar tempo, bloquear input ou inserir uma noite passada (entregas E1, E2, E6).
2. Texto maior e resolução física menor: ação final, fechar e texto integral permanecem alcançáveis, inclusive acima da janela `say` (E1, E3, E4).
3. Ajuda pedida por teclado: a mesma tecla não escolhe a resposta; apoio não vira primeira tentativa autônoma (E5).
4. Skip, rollback e releitura: sem spam de som, ganho extra de item/amizade ou fanfarra de resultado antigo (E4, E5, E7).
5. Rota diferente e semana sem noite: agenda, mensagem, personagem e interface refletem somente fatos disponíveis naquela partida (E3, E4, E6, E8).

## Ordem e limites de cada entrega

```text
E1 legibilidade e camadas → E2 continuidade e mapa
→ E3 abertura e guia → E4 dispositivos e objetos
→ E5 ajuda e feedback → E6 agenda
→ E7 áudio e emotes dos personagens → E8 cobertura das três rotas
```

E7 pode começar com inventário e amostras após E2; sua integração de resultados depende dos eventos de E5. Não produzir todo o pacote de arte/áudio antes de validar o primeiro trecho. Saúde S1–S4 serve de piloto; o aceite final inclui Saúde S5–S8, GranaGo e Compasso S1–S8 e conteúdo comum. Nenhuma etapa depende de criar um sistema genérico de “minigames”.

## E1 — Ler e agir sem obstruções (P0)

**Cobertura:** R02, R15, R19, R20. **Dependências:** nenhuma.

**Arquivos:** modificar `game/scripts/mechanics/agenda_semanal.rpy`, `game/story/act3_especificacao/scene_12_especificacao_requisitos.rpy`, `game/scripts/mechanics/materiais_cenas.rpy`, `game/scripts/mechanics/notebook_screen.rpy`, `game/ui/styles/sprite_transforms.rpy` e cenas afetadas sob `game/story/`. Reutilizar `documento_styles.rpy`, `artefatos_vivos.rpy` e `correspondencia.rpy` conforme o tipo de documento já definido. Ampliar `game/tests/documentos.rpy`, `game/tests/interface.rpy` e `tools/test_mainquest_documentos.py`.

**Contrato:** tela de atividade recebe o contexto atual, devolve a ação existente e restaura a janela ao sair; abrir documento não registra acerto. Não alterar transforms de personagens para compensar um objeto mal posicionado.

- [ ] Reproduzir as capturas 02/20/21 no motor; registrar janela, zorder e dimensões em texto normal/maior. Criar regressão para ação final e botão de saída visíveis na noite do campus; verificar que falha antes da correção.
- [ ] Ocultar/restaurar a janela de fala nos chamadores das atividades; conferir saída normal, Esc, save/load e retorno de uma atividade que abriu outra tela.
- [ ] Converter o checklist de cinco perguntas em documento de inspeção consultável e reabrível; manter o ID existente se já houver documento equivalente. No ponto narrativo, abrir o arquivo e retornar ao exercício, sem contar leitura como aprendizagem.
- [ ] Posicionar mochila e objetos examinados na área útil acima da caixa; conferir normal/maior e não ocultar critérios ou botões atrás da HUD.
- [ ] Auditar narrações/ações e marcar itálico com preservação das falas, listas de arquivo e pensamentos; conferir capturas antes/depois de trechos da Saúde e uma cena de cada outra rota.
- [ ] Rodar os testes direcionados, lint e inspeção visual; aceitar somente se todas as cinco perguntas e ações da noite estiverem acessíveis sem redução da preferência de fonte. Commit desta entrega.

## E2 — Mapa e deslocamento com continuidade (P1)

**Cobertura:** R07, R09, R10, R11, R18. **Dependência:** E1.

**Arquivos:** `game/scripts/mechanics/mapa_screen.rpy`, `intermissao_fluxo.rpy`, `informacoes_cenarios.rpy`; `game/logic/intermissao.rpy`, `mundo_rotina.rpy`; `game/data/mapa_cidade.rpy`; entradas/retornos em `game/story/act1_descoberta/`, `act2_levantamento/`, `rota_startup/` e `rota_corporativo/`. Ampliar `game/tests/fachadas_transporte.rpy`, `intermissoes.rpy`, `localizacao.rpy`, `tools/test_cronologia_quarto.py` e `tools/test_mapa_rotulos.py`.

**Contratos:** conservar os formatos de `im_deslocamento_info(op)`, `im_deslocar(op)`, `im_ir_para_casa` e os retornos de `im_mapa`. Um segmento tem origem, destino, período e custo único. `persistent.im_mapa_lista` permanece legível para saves, mas deixa de decidir a abertura da cidade.

- [ ] Criar caso de regressão: entrar na cidade, alternar lista, visitar interior e voltar → mapa; repetir com texto maior, nova partida e save antigo com preferência de lista verdadeira.
- [ ] Iniciar cada chamada de `im_mapa` em mapa; manter alternância explícita para lista e equivalência de ações por teclado. Atualizar instruções/testes que assumiam lista automática por texto maior.
- [ ] Inspecionar `_im_pos_voce` e definir âncoras por lugar quando necessário; conferir os 18 lugares e o agrupamento de salas. Marcador/rótulo não podem apontar para água, prédio vizinho ou ficar sob balão.
- [ ] Traçar um retorno completo S1 e S2 por rota, desde o encerramento do bloco até o quarto. Eliminar viagens duplicadas no ponto que as possui; se um save já está no retorno legado, continuar sem cobrar a segunda vez. Manter labels e pontos de retorno.
- [ ] Implementar apresentação normal inicial de 2,5 s e proteção de 0,35 s contra clique herdado. Pular deliberado continua possível; testar Enter segurado, auto, skip, movimento reduzido e cartão com transições desligadas. Selecionar som/cauda que não seja cortado indevidamente.
- [ ] Na abertura, explicitar resposta da candidatura, dia e horário antes da viagem; levar as três rotas à recepção correta. Diferenciar viagem de outro dia com cartão escrito.
- [ ] Aceitar se ordem visual e sonora for saída → trajeto → fachada → interior, com custo único e cabeçalho coerente. Rodar testes direcionados/lint e commit.

## E3 — Currículo, portal de vagas e guia real (P1)

**Cobertura:** R01, R05 e início de R04. **Dependências:** E1–E2.

**Arquivos:** criar `game/scripts/mechanics/portal_vagas.rpy` e `tutorial_guiado.rpy` com responsabilidade limitada à apresentação; modificar `game/story/act1_descoberta/scene_1_quarto.rpy`, `game/data/routes.rpy`, `game/screens.rpy` (entrada para rever guia). Reutilizar `images/brands/`, os retratos e `game/scripts/mechanics/quarto_objetos.rpy`. Criar `game/tests/portal_vagas.rpy`, `tutorial_guiado.rpy`; ajustar `game/tests/rotas.rpy`, `quarto_interativo.rpy`, `ponta_a_ponta.rpy` e seletores do autopiloto.

**Interfaces propostas:** `screen portal_vagas()` retorna um dos IDs canônicos `saude|startup|corporativo` somente após candidatura confirmada. `screen curriculo_inicial()` retorna dados sanitizados compatíveis com nome/gênero atuais. `label tutorial_guiado(rever=False)` visita as telas reais sem aplicar recompensas, cobranças ou desbloqueios. Manter o menu/label antigo alcançável por saves que já estão dentro dele.

- [ ] Escrever teste de comparar/abrir/voltar sem alterar rota; confirmar uma vaga seleciona somente a rota indicada e cobra o avanço narrativo uma única vez. Testar nome vazio, caracteres de markup e limite atual de 24 caracteres.
- [ ] Construir portal com três cartões, detalhes e confirmação; preencher propósito/equipe/ambiente a partir das bíblias e dados atuais. Texto em Ren'Py; marcas em assets, sem informações fundamentais dentro da imagem.
- [ ] Integrar currículo e candidatura ao fluxo da cena, preservando IDs e fallback de rota. Atualizar seletores de teste para o fluxo novo; não simular sucesso atribuindo `chosen_job` diretamente.
- [ ] Implementar tutorial pulável/reabrível com um alvo por etapa: mochila, kit, celular, disponibilidade, notebook, retorno. Preview de contato desconhecido deve ser identificado e não alterar a partida.
- [ ] Verificar pular no começo/meio/fim, rever depois, Esc e save/load sem bloqueio e sem repetir amizade/itens/minutos.
- [ ] Produzir arte adicional apenas após inspeção do protótipo com assets atuais; aceitar se os três contextos forem conhecidos antes da escolha. Lint, percurso real nas três vagas e commit.

## E4 — Celular, notebook e materialidade dos objetos (P1/P2)

**Cobertura:** R03, R04, R06, R08, R12, R13, R17. **Dependência:** E3.

**Arquivos:** `game/scripts/mechanics/chat_screen.rpy`, `notebook_screen.rpy`, `inventory_screen.rpy`, `hud_faixa.rpy`, `objetos_uso.rpy`; `game/ui/styles/chat_styles.rpy`, `sprite_transforms.rpy`; `game/logic/inventory.rpy`, `objetos_uso.rpy`; `game/data/items.rpy`; cenas de mensagem e caneta em `game/story/joice.rpy`, `game/story/favores/` e retornos. Testes existentes `game/tests/chat_roteiro.rpy`, `chat_contextual.rpy`, `notebook.rpy`, `objetos_uso.rpy`, `hud_faixa.rpy`, `tools/test_notebook_inicial.py`.

**Contratos:** preservar `chat_with_backend`, `chat_abrir/chat_fechar`, os retornos de menus e eventos do inventário. Separar “acesso liberado”, “adquirido”, “emprestado” e “devolvido” na apresentação; todos dependem do sucesso de mutação já validada.

- [ ] Montar celular e notebook com molduras leves, rótulos e foco; bateria ilustrativa, hora ficcional e status real. Notebook conserva seis destinos, não lidas, leitura e rolagem. Testar histórico vazio/longo, nome longo, texto maior e fechar sem rolar ao topo.
- [ ] Manter modo roteirizado padrão e remoto opt-in; validar contato indisponível, troca de contato durante request, fallback local e save no estado “digitando”. Não substituir o cliente HTTP nesta tarefa.
- [ ] Substituir o aviso da própria mochila por “Mochila disponível”/“Kit preparado”, sem entrada de objeto nela mesma. Preservar flag `item_mochila` e seus consumidores.
- [ ] Inventariar arte de mochila e criar estado aberto completo somente se necessário. Hover e foco por teclado refletem vazio/parcial/completo sem objetos inexistentes; não gerar todas as combinações.
- [ ] Ajustar notebook no cenário com escala/perspectiva e sombra; criar asset específico apenas se os transforms não resolverem. Capturar manhã/noite e normal/maior.
- [ ] Auditar empréstimo da mentoria e favor de Joice separadamente; evento de retorno só após mutação verdadeira, com texto “Caneta devolvida”, gesto rumo à mochila e som. Repetir devolução não duplica aviso, item ou recompensa; recusar empréstimo não produz retorno.
- [ ] Mapear mensagens narrativas e correspondência; tocar vibração/toque uma vez antes da primeira exibição recebida. Não tocar ao abrir histórico, ao renderizar tela ou em rollback. Conferir a cena S1 que já possui vibração para evitar duplicação.
- [ ] Rodar regressões, lint e conferir no motor com mute, texto maior e teclado; commit. Guardar somente capturas necessárias à aprovação.

## E5 — Ajuda visível e feedback de aprendizagem (P1)

**Cobertura:** R16, R21 e parte interativa de R19. **Dependências:** E1/E4.

**Arquivos:** `game/screens.rpy`, `game/logic/learning.rpy`, `game/scripts/mechanics/learning_activities.rpy`, telas de oficina `oficina_saude.rpy`, `oficina_trocado.rpy`, `oficina_farol.rpy`, dados/cenas de exercícios sob `game/story/`. Reaproveitar `game/logic/audio_local.rpy` e HUD; ampliar `tools/test_ajuda_desafios.py`, `game/tests/ajuda_desafios.rpy`, `atividades.rpy` e os três testes de oficina.

**Contrato:** pedir ajuda muda somente o estado visual/apoio da questão; não chama `item.action`, não grava a tentativa e não avança o roteiro. Confirmar resposta usa os mutadores existentes e conserva o primeiro resultado em `aprendizagem`.

- [ ] Criar regressão que conta chamadas de `action`: pedir ajuda deve resultar em zero, confirmar em uma; incluir teclado segurado e alternativa não recomendada escolhida depois da orientação.
- [ ] Trocar ação de `choice_resolver` por revelação local, com indicação textual “Solução possível”, realce e explicação. Renomear texto para “Ver uma orientação”; manter o ID de UI se útil aos testes. Evitar transferência de foco que confirme com a mesma tecla.
- [ ] Registrar uso de apoio ligado ao ID da questão sem sobrescrever primeira tentativa nem marcar acerto autônomo após orientação. Voltar/reabrir não pode apagar o apoio já utilizado para ganhar nota.
- [ ] Mostrar resultado junto ao requisito/caso: adequado, precisa revisar ou trade-off; explicar motivo. Usar eventos de áudio semânticos existentes ou ampliar seu mapa no mesmo sistema, sem inferir acerto por cor da opção ou amizade.
- [ ] No checklist, permitir associar critério a trecho/evidência e conferir a análise; consultar arquivo continua sem acertar automaticamente. Reusar estado de decisão/exercício adequado, sem segundo placar.
- [ ] Validar primeira tentativa errada, revisão correta, ajuda antes/depois, mais de uma solução defensável e preferência social sem gabarito. Mute conserva todas as informações.
- [ ] Ensaiar as três oficinas, garantindo que feedback não confunde experimento com publicação. Testes direcionados/lint e commit.

## E6 — Agenda com oportunidades e consequências reais (P1)

**Cobertura:** R14, reforço de R18/R20. **Dependências:** E1/E2.

**Arquivos:** `game/logic/agenda_semanal.rpy`, `game/scripts/mechanics/agenda_semanal.rpy`, `game/data/campus_rotina.rpy`, `intermissoes_saude.rpy`, `intermissoes_startup.rpy`, `intermissoes_corporativo.rpy`; atualizar `docs/guia/mecanicas.md` somente após implementar. Ampliar `tools/test_agenda_semanal.py`, `game/tests/agenda_semanal.rpy` e `revisao_percursos.rpy`.

**Contrato:** `agenda_editavel` e a tela respeitam oportunidade de execução em `agenda_noite_disponivel`; consultar semana sem noite não cria compromisso nem bloco passado. Dados legados permanecem consultáveis, com indicação de que não há encontro executável correspondente. Reserva, acordo e presença não se confundem.

- [ ] Criar matriz rota × S1–S8 × terça/quinta × save novo/legado; capturar o comportamento atual que permite reservar onde não há noite jogável. Registrar especialmente Saúde S2 e as exceções de migração.
- [ ] Bloquear novas reservas em noites sem execução; mostrar motivo e próxima oportunidade. Não apagar acordos de saves antigos nem executar compromissos retroativamente.
- [ ] Reorganizar calendário com semana/dia visíveis, janela, custo da atividade, reserva/acordo/presença e diferença entre eles. Fechar fixo; notas históricas recolhidas; nenhum título fica cortado ao rolar.
- [ ] Conferir presença, ausência e renegociação; explicar efeito real antes da reserva e mostrar o que mudou depois. Semana sem novidade não oferece falsa escolha com resultado inexistente.
- [ ] Jogar reservas diferentes nas três rotas; conferir minutos/energia e documentos gerados. Recalcular orçamento se algum custo/janela for alterado; não prometer concluir todos os favores.
- [ ] Rodar matriz/testes/lint, atualizar guia e commit.

## E7 — Sons de ação, vocalizações e emotes dos personagens (P1)

**Cobertura:** R11, R13, R21, **R22, R23**. **Dependências:** E2 para transporte; E4/E5 para integração final.

**Arquivos:** `game/logic/audio_local.rpy`, `audio_crossfade.rpy`; `game/data/audio_local.json`, `audio_voice_cues.json`, `audio_sfx_cues.json`, `audio_transition_cues.json`; assets em `game/audio/local/` conforme caminhos efetivos do manifest. Usar `tools/audio/README.md` e scripts de inventário/produção/mix existentes. Ampliar `tools/test_audio_sfx_runtime.py`, `test_audio_transition_runtime.py`, `test_audio_npc_direction.py`, `game/tests/audio_direction.rpy` e `audio_local.rpy`.

**Contrato:** som vem de evento real com semântica definida, não de getter/render. Reações respeitam personagem, contexto, antirrepetição e preferências. Não adicionar síntese em runtime nem tratar quantidade de arquivos como prova de uso.

**Arquivos dos emotes:** ampliar `game/scripts/mechanics/reacoes_visuais.rpy` e `game/tests/reacoes_visuais.rpy`; integrar chamadas editoriais nas cenas sob `game/story/`. Preferência em `game/screens.rpy` e no local de preferências já adotado; desenhos próprios em `game/gui/emotes/` caso use arquivos. Não renomear os labels de reação existentes nem substituir o sinal de releitura de documento por um emote de pessoa.

**Interface proposta:** `vn_emote_mostrar(personagem, tipo)` aceita tag canônica do personagem e um ID da família de emotes definida na revisão das cenas. `surpresa`, `duvida` e `reflexao` são exemplos de IDs, não uma enumeração fechada; outros tipos podem ser incluídos conforme a necessidade narrativa. Sem personagem visível, não mostra sinal flutuante. `vn_emote_limpar()` remove a apresentação transitória sem alterar partida. As funções não registram acerto, amizade, tempo ou posse.

**Repertório cumulativo:** preservar `!`, `?` e `...` junto de outros símbolos, rostos/emoji estilizados e balões de pensamento. Não tratar essas ideias como alternativas mutuamente exclusivas ou substituir as anteriores pelas referências novas. Permitir composições coerentes, como rosto com `?` ou balão com objeto e reticências; cada ID de reação pode representar essa composição visual sem precisar criar um sistema genérico de montagem de emotes.

- [ ] Inventariar por evento e personagem os arquivos atuais, gatilhos, volumes, supressões e variantes. Priorizar Saúde S1–S4; conferir se cues de texto exato ainda encontram as falas atuais.
- [ ] Executar trecho normal com logs de cue elegível, disparo/supressão e arquivo; ouvir com música/ambiência. Registrar o maior intervalo entre reações e quais oportunidades de concordância, dúvida, percepção e risos ficaram silenciosas. Não usar autopiloto acelerado para decidir ritmo/volume.
- [ ] Produzir um piloto original de confirmação, adequado, revisão, retorno de item, conclusão e fim do dia; identidade comum com intensidades distintas. Comparar com o mix atual em trecho jogável antes de substituir o conjunto.
- [ ] Selecionar/produzir variantes dos gestos de voz mais usados por personagem. Curar contexto e alternância; usar a hipótese de uma reação a cada 4–8 falas elegíveis para ensaio, sem timer automático, sem fala em todo balão e sem eliminar silêncio dirigido.
- [ ] Definir e desenhar uma família própria a partir das reações identificadas nas cenas. `!`, `?` e `...` são apenas exemplos, sem obrigação de limitar o conjunto a eles ou a sinais de pontuação. Comparar sinais gráficos, emojis/rostos redesenhados e simplificados no estilo do jogo e balões de pensamento com conteúdo. Consultar as duas referências anexadas a R23; selecionar apenas soluções úteis às cenas, sem obrigação de usar todas ou copiar as cartelas. Usar contorno legível e desenho próprio, sem depender de emoji de sistema; conferir folha conjunta em fundo claro/escuro e no tamanho real. Documentar formas, uso, dimensões e autoria. Ensaiar permanência de 0,8–1,4 s e entrada suave, sem espera obrigatória.
- [ ] Implementar ancoragem acima da cabeça por tag/pose, acompanhando posição, zoom e câmera; ajustar margens e evitar rosto/HUD. Testar dois e três personagens, penteados e alturas diferentes, personagem reagindo sem estar falando e ausência do alvo.
- [ ] Curar os momentos de reação em cada rota e nos encontros de Joice/favores, incluindo emoções além dos exemplos de surpresa, dúvida e reflexão; combinar com expressão e som onde adequado. Selecionar e, quando fizer sentido, combinar pontuação (`!`, `?`, `...`), outros sinais, rosto simplificado e balão de pensamento conforme a contribuição à cena; também permitir nenhum emote. Balão com conteúdo respeita o ponto de vista narrativo e não revela informações indevidas. Chamadas explícitas, sem disparo genérico pela pontuação das falas e sem sinal a cada linha. Produzir lista cena → personagem → motivo → emote para validar a distribuição.
- [ ] Ampliar testes de reações: exibição/remoção sem mudança de estado; avanço/troca de cena/modal, save/load, skip e rollback sem sinal residual. Com movimento reduzido, sinal estático; com emotes desativados, sem sinal e sem perda de informação. Conferir texto maior e sons desligados, além de sobreposição e foco no motor.
- [ ] Integrar sinais aprovados a aquisição/devolução, mensagem, decisão e missão com prioridades; preservar mixers, mute, supressão em skip/rollback e caudas de transporte. Testar que confirmação não mascara um resultado e que rolar histórico não toca nova voz.
- [ ] Escutar amostras de 5–10 min de cada campanha, mais Joice/favor e encerramento; testar avanço normal/rápido, fone/alto-falante. Conferir identidade vocal, repetição, picos/clipping e inteligibilidade. Documentar o que depende de avaliação humana e o que foi medido.
- [ ] Registrar proveniência/licença, aprovação das amostras, caminhos e hashes; atualizar `docs/guia/audio.md` e catálogo somente após integração. Testes direcionados/lint e commit.

## E8 — Aplicar ao jogo inteiro e fechar a validação (P1/P2)

**Cobertura:** todos os R01–R23. **Dependências:** E1–E7.

**Arquivos:** cenas sob `game/story/act1_descoberta/` até `act5_implementacao/`, `rota_startup/`, `rota_corporativo/`, `intermissoes/`, `favores/`, `joice.rpy` e `epilogue/`; oficinas, documentos e dados correspondentes. Ampliar `game/tests/ponta_a_ponta.rpy`, `revisao_percursos.rpy`, `rotas.rpy` e autopiloto. Criar `docs/validacao/evolucao-jogabilidade-<data>.md` e atualizar os guias relacionados.

- [ ] Gerar inventário cena por cena de menus, arquivos, mensagens, escolhas pedagógicas, viagens e objetos; classificar como conversa, documento, dispositivo, oficina ou ação no mundo. Registrar cada ocorrência com rota/semana, tela proposta, estado e teste. Conferir também S5–S8, além do trecho observado pelo autor.
- [ ] Substituir menus de software/documento pelas interações correspondentes e ampliar as oficinas conforme a matriz da direção. Para cada atividade: objetivo → manipulação → evidência → consequência → retorno. Não converter escolhas pessoais em prova objetiva.
- [ ] Dar contexto específico por rota: fluxo clínico fictício, lançamentos/exclusão GranaGo, chamados/perfis/publicação Compasso. Reutilizar fatos/artefatos já escritos e manter o resultado final baseado em entrega/evidência atual.
- [ ] Validar cada favor e cenário comum que empresta/devolve item, troca local ou recebe mensagem; confirmar destinos, presença, horários, acessos restritos e efeitos no mundo. Aumentar ludicidade sem extrapolar o orçamento de uma única partida.
- [ ] Jogar as três campanhas do início ao epílogo com percursos que cubram acerto, erro, ajuda, reserva/ausência, lista/mapa e pular tempo livre. Complementar com testes de saves antigos e ramificações não cobertas pelo percurso principal.
- [ ] Fazer revisão visual e escuta dirigida nas mudanças de semana, dispositivos, HUD, oficinas e encerramentos; comparar com as 21 evidências, R22 e R23. Conferir a distribuição dos emotes, quem reage, clareza e excesso. Capturas/testes não substituem avaliação de leitura e ritmo.
- [ ] Publicar matriz R01–R23 → cenas corrigidas → teste → captura/escuta → limite pendente. Rodar verificação final, commitar e integrar na `main` local; limpar somente temporários e worktrees próprios conforme as regras do projeto.

## Comandos e evidências de verificação

Executar testes direcionados à entrega, não todos a cada edição. Antes de mudar um teste que assume o comportamento antigo, verificar se a expectativa foi intencionalmente substituída pela direção. A suíte histórica não deve perpetuar “ajuda escolhe automaticamente” ou “texto maior sempre vira lista”.

Testes puros já usam `unittest`; exemplo dirigido (estender com novos casos nas respectivas entregas):

```powershell
$env:PYTHONDONTWRITEBYTECODE = '1'
python -m unittest tools.test_agenda_semanal tools.test_ajuda_desafios tools.test_mainquest_documentos
```

Resultado esperado: `OK` com todos os casos, incluindo as regressões novas. Redirecionar temporários/output de qualquer runner para a pasta exclusiva no X: e restaurar variáveis de ambiente no `finally`. Antes de iniciar motor/autopiloto, ler seu comando real: `game/tests/autopiloto.ps1` usa saída no repositório quando `-Saida` não é passado e seu modo de áudio dummy não permite julgar a escuta.

Lint após cada entrega que modifica scripts:

```powershell
& 'C:\Program Files (x86)\renpy-8.5.3-sdk\lib\py3-windows-x86_64\python.exe' `
  'C:\Program Files (x86)\renpy-8.5.3-sdk\renpy.py' (Get-Location).Path lint
```

Resultado esperado: nenhum erro/aviso novo; comparar com baseline regenerado antes da implementação, não com contagens antigas da documentação. As suítes `game/tests/*.rpy` e os cenários de captura devem ser executados pelo runner já adotado, com savedir e saída isolados. Não inventar evidência de passagem por apenas ler os testes.

Para E8, executar autopiloto sequencial com as três rotas e estratégias, fornecendo `-Saida` no X:. Guardar resumo pequeno e capturas decisivas em `docs/validacao/`; limpar savedirs e logs descartáveis com `try/finally`. Depois conferir diff, integridade dos assets, links, status Git e ausência de resíduos. Não remover arquivos de outras sessões para obter checkout limpo.

## Critério de entrega e revisão do autor

Cada entrega precisa de um comportamento verificável, testes proporcionais e uma pequena demonstração. A primeira aprovação visual deve ser do ciclo abertura → dispositivo → ação → feedback → transporte, antes de produzir todos os assets. A revisão final cobre as três rotas, cidade/campus, favores e epílogos; o fato de um componente compartilhado funcionar na Saúde não comprova cobertura do restante.

Esta revisão entrega os documentos e anexos. A execução das alterações de jogo começa após a revisão dessa proposta pelo autor. Ajustes de preferência visual e sonora podem ser feitos sobre protótipos concretos dentro de cada entrega, sem exigir uma pergunta para cada detalhe de implementação.
# Ampliação de escopo autorizada durante a execução

R29 complementa E2/E8: substituir cartões escuros de deslocamento por fundo contextual também com transições desativadas; preferência controla animação, não a existência do cenário. Auditar todos os meios e rotas, seleção única por segmento e alternativa carregável; preservar custos/tempos/skip/HUD e movimento reduzido. Diferenciar viagem de calendário/corte breve. Cobertura final ampliada para R01–R29, incluindo R28 de distinção dos personagens e revisão das CGs.

R27 complementa E5/E8: após Ver orientação, destacar as soluções recomendadas declaradas com accent e peso/indicação textual, mantendo confirmação explícita pelo jogador. Testar persistência visual ao mover hover/foco, contraste, teclado, texto maior, múltiplas soluções e isolamento entre menus. Referência adicional preservada no registro de playtest; cobertura final R01–R27.

R24–R26 complementam E2, E4 e E8: diagnosticar transições sem fundo; aprofundar ações contextuais do notebook preservando a direção aprovada do chat; produzir quatro variantes ilustradas de ônibus/metrô com período e enquadramento distintos. Arte tem revisão independente antes da integração. Terra possui seleção e fallback no runtime; Sonnet possui ações do notebook; Codex produz os PNGs e proveniência. Verificar todas as combinações de meio/período, estabilidade de uma viagem em save/load/rollback e leitura da HUD sobre os fundos. A cobertura final passa a R01–R26, preservando os anexos e IDs originais.
