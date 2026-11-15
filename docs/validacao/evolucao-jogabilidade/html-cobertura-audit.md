# Auditoria de cobertura das famílias de UI no HTML

15/11/2026 · Sol · task_61fe4cd56f4f. **Somente leitura; nenhum SDK, captura nova, teste, índice ou fonte de produto alterado.** Este relatório fica apenas na pasta de coordenação, sem commit.

## Resultado

O catálogo já reúne a maior parte das famílias. **Não é necessário criar um card por screen, diálogo, semana ou favor.** Há quatro lacunas concretas para fechar a cobertura solicitada: Prova desatualizada, Tocador sem entrada funcional, currículo sem print do formulário no card correspondente e resumo final sem representação própria nos inventários HTML consultados. Há também vínculos específicos a melhorar para quatro atividades já documentadas e capturadas no Atlas; essas não são atividades sem prova.

Não encontrei defeito grave novo do produto. As prioridades abaixo são de documentação e cobertura, sem converter ausência de card em falha de runtime.

## Checkpoints e método

- HTML solicitado: **`6dff378b85f3abdb13753d4ecb04932fc46c7728`**, branch `Felipe-Assis/jogabilidade-luna-catalogo`. O identificador abreviado do brief parece omitir caracteres; este é o commit real encontrado no worktree da Luna.
- Durante a leitura, a Luna avançou a `0dec1e3f34116220f4b21d079ad91c4dd6a59111`, merge da main. O diff dos arquivos `interacoes-data.js`/`interacoes.html` entre esses checkpoints é vazio. A análise usa os blobs publicados de `6dff378b`, sem ler ou editar alterações em preparação.
- Produto: main inicialmente `d2180f309074a9e15d864e96921e628e418246b1`, depois **`4c08adecb1b2dbafa764a2bf5352b2522729adeb`**. Não há diff de produção em `game/`, fora de testes, entre esses dois commits. Os chamadores abaixo continuam válidos. A correção da Prova já está incorporada na main por `6dac59d`.
- `interacoes-data.js` tem **26 cards**, não 27 neste checkpoint: 25 com capturas e um com delegação documental. Há **105 referências a imagens, 101 caminhos distintos; todos existem no Git do checkpoint**. O Atlas agrega outras **173 referências de captura, todas existentes**. Existência de arquivo não é aprovação de conteúdo nem prova de todos os estados.
- Leitura: `git show`, `git grep -I` limitado às fontes de produção, `git ls-tree` e leitura JSON dos dados do Atlas; comparação dos cards, guias, scripts de composição, chamadores e manifestos existentes. Foram abertas somente três imagens já existentes: matriz Saúde, organizador GranaGo e prévia Saúde de Joice. Nenhum browser ou fluxo Ren'Py foi executado nesta auditoria.

## Faltas concretas priorizadas

### P1 documental — a Prova ainda afirma o defeito corrigido

**Entrada atual:** `docs/catalogo/interacoes.html#sidequest-prova`, dados em `interacoes-data.js`, card `sidequest-prova`.

O card diz que clicar apenas destaca, Confirmar continua desativado, Resolver comigo avança e o reparo ainda aguarda fix. Na main, `game/story/favores/02_prova.rpy:106` usa a folha corrigida de `game/story/favores/00_comum.rpy:15`: seleção mostra prévia, desfazer limpa a proposta e só confirmação devolve a resposta. `prova_resolver` revela orientação sem escolher ou retornar. A chamada real é `favor_historia_prova("evento")`, com as duas questões no mesmo roteiro; o resultado é entregue pelos mutadores existentes.

**Fechamento mínimo:** atualizar controles/efeitos/pendência e vincular capturas corrigidas, mantendo as antigas como históricas. Provas já integradas: `docs/validacao/evolucao-jogabilidade/sol/prova-confirmacao-20261115/README.md`, `capturas.json`, `entrega-prova_manual_selecao.jpg`, `entrega-prova_orientacao_1.jpg`, `entrega-prova_orientacao_2.jpg` e versões maiores. O lote comprova seleção manual, duas questões, ajuda, alternativa defensável, confirmação, entrega e notas preservadas. Não há necessidade de outra execução nesta auditoria.

### P2 — Tocador é uma interface funcional alcançável, sem entrada correspondente

**Fonte/tela:** `game/scripts/mechanics/music_player.rpy:13`, `screen music_player`. **Chamador efetivo:** `game/scripts/mechanics/inventory_screen.rpy:115–119`, botão `inventory_tocador`, `Show("music_player")` quando `rw_player_owned`.

Não é uso hipotético: `game/logic/music_player.rpy:9` disponibiliza a recompensa após qualquer favor concluído; receber pode acontecer na oferta narrativa ou na mochila. A lista de faixas encontradas e a seleção pertencem à partida. Há ação explícita de escolher faixa, voltar à trilha da história e voltar à mochila; a tela informa pausa nos silêncios narrativos e preferência de volume preservada.

**Entrada HTML atual:** `interacoes.html#mochila` não cita o tocador, só itens/empréstimo. `audio-favores.html` tem uma frase sobre o tocador, sem print da UI ou explicação de obtenção/controles/retorno; não basta para representar a família. A lista de capturas do Atlas também não contém o tocador.

**Fechamento mínimo:** um subgrupo nomeado em Mochila ou um card de Tocador, com a condição de obtenção, controle de faixa/trilha automática, efeito e retorno. Reutilização possível, sem novo SDK: `docs/design/audio-favores-ui-final-20261114/tocador-texto-maior.png` e a captura da mochila nessa pasta. A origem como captura do motor está descrita em `docs/design/audio-favores-execucao-20261114.md:325–328`; preservar a origem e os limites desse ensaio. Isso não implica aprovação de escuta, variantes off ou campanha inteira.

### P2 — o card Currículo/portal não mostra o formulário de currículo

**Fonte/tela:** `game/scripts/mechanics/portal_vagas.rpy:428`, `curriculo_inicial`, chamado por `curriculo_preencher` na abertura `scene_1_quarto`. Portal, comparação, candidatura/confirmar e convite posterior já estão corretamente agrupados em `interacoes.html#curriculo-portal`.

Os onze prints desse card mostram portal/convite e estados históricos de R30, **nenhum mostra o formulário do currículo**. O resultado essencial está escrito — só a candidatura confirmada define a rota —, portanto a falta é de representação visual da primeira entrada, não de uma nova família de candidatura.

**Fechamento mínimo:** acrescentar um print existente do currículo atual e identificar a origem. Exemplos rastreados na main: `docs/validacao/evolucao-jogabilidade/sonnet-dispositivos/curriculo_preenchido.jpg` e `docs/validacao/evolucao-jogabilidade/integracao-final-20261115/capturas/final_real_curriculo_preenchido_saude_maior.jpg`. O segundo vem do fluxo inicial preparado pelo gate de integração, com relatório próprio. Não substituir evidência de execução por mockup ou imagem da caixa antiga.

### P2, menor — resumo final da jornada não está representado como resultado de UI

**Fonte/tela:** `game/story/epilogue/scene_epilogo_conquistas_final.rpy:111`, `resumo_rota`; **chamador real:** linha 11 do epílogo comum, após `projeto_painel`.

É uma tela modal própria com empresa, conquistas, registros, decisões sem apoio/revisadas, escritas e botão Continuar. **Não é a mesma tela que `conquistas_consulta`** nem o painel de entrega do projeto. O card `interacoes.html#conquistas` mostra somente consulta vazia/obtida; não descreve esse resumo ou sua saída. O Atlas descreve o final em termos gerais em `mechanic-retomada`, mas não localizei imagem/entrada desse resumo nos dois inventários de capturas analisados.

**Fechamento mínimo:** ampliar Conquistas/resultado final ou delegar explicitamente a uma seção que explique o resumo e mostre uma captura representativa. Uma única rota/estado basta para a família comum, com limites declarados; não pedir três campanhas. Se a prova já existir em lote ainda não indexado, apenas vinculá-la com sua origem. Sem ela, deixar essa pendência visível ou obter uma delegação expressamente aceita pela coordenação. Esta auditoria não executou uma captura e não declara ausência de qualquer imagem possível fora dos inventários examinados.

## Suspeitas verificadas que não justificam novas famílias nem novas capturas

| Caso | Alcançabilidade e diferença funcional | Cobertura existente e ajuste pequeno |
|---|---|---|
| Quadro de rastreabilidade | `scripts/mechanics/rastreabilidade.rpy:276`, `rast_atividade` → `rast_quadro`/`rast_escolher`; chamadas reais em `scene_17_tarde_estudos_tecnicos.rpy:127`, `st_16_codificacao.rpy:212` e `co_16_codificacao.rpy:118`. Liga requisito/critério/teste, confere e preserva primeira tentativa/lacuna; não equivale à escrita livre. | **Já documentado** em `integral.html#mechanic-rastreabilidade`; imagens `docs/catalogo/capturas/evolucao13/matriz_saude.png`, `matriz_escolha_corporativo.png`, `matriz_conferida_startup_maior.png`, presentes nas 173 capturas e renderizadas na galeria do Atlas. A matriz Saúde foi aberta e é a UI editável real. Os cards Escrita/Planejamento/Consultas hoje citam o `.rpy`, mas não essa seção específica. Acrescentar vínculo nomeado ao quadro e/ou imagem existente no agrupamento; não inventar novo exercício nem exigir print por rota. |
| Organizador da GranaGo | `st_09_historias.rpy:158` → `st_oficina_interface` → `st_interface_tela` em `oficina_trocado.rpy:298`. Troca ordem de módulos e mantém a ordem ao voltar; é operação distinta de excluir/cancelar/desfazer gastos. | `interacoes.html#oficina-startup` já menciona organizar, mas seus quatro prints são da bancada de gastos. **Organizador já visível** em `integral.html#produtos`, seção GranaGo, com `docs/validacao/capturas/identidades-produtos/granago-organizador.png`/`_maior`; há também `capturas-integracao/oficina_interface_maior.png`. A imagem GranaGo foi aberta. Vincular o subfluxo ao agrupamento Startup e descrever que organizar não publica a entrega; não criar outro produto nem segundo placar. |
| Mostrar a interface a Joice | `game/story/joice.rpy:384–400`, `joice_compartilhar_projeto` oferece Mostrar uma cópia se `joice_previa_disponivel()` existir, chama `joice_previa_projeto` e depois comenta. Confirmação salva o recorte/memória, sem aprovar ou editar o projeto. | **Já documentado** em `integral.html#mechanic-joice-previa`, com capturas de `docs/validacao/capturas/continuidade/joice_previa_*_maior.png` na galeria e nas identidades dos produtos. A Saúde foi aberta e contém Mostrar/Voltar/Salvar. `sidequests-extra` pode delegar com esse vínculo nomeado; a existência só de um link genérico ao Atlas é menos clara. Os componentes `joice_previa_cadastro`/`joice_previa_farol` e `st_interface_previa` não são três atividades adicionais. |
| Painel de entrega do projeto | Chamadas publicáveis em `scene_21_avaliacao_final.rpy:65`, `st_18_lancamento.rpy:258`, `co_18_implantacao_avaliacao.rpy:206`; consulta no epílogo. Publicar incorpora cópia; consultar não altera a bancada. É diferente de planejar capacidade e do resumo final acima. | **Já documentado** em `integral.html#mechanic-retomada`, com `docs/validacao/capturas/continuidade/entrega_*_maior.png` na galeria. Há ainda `capturas-interacoes-entregas/entrega_antes.jpg`/`entrega_incorporada.jpg` e manifesto próprio, embora o card Planejamento só use início/conferido do plano. Pode vincular essas provas existentes e a seção de entrega no mesmo card. |
| Coworking e materiais de localidades | `logic/intermissao.rpy:969–971` monta o conteúdo para o fundo de coworking; `conteudos_localidades.rpy:158–180` oferece Consultar. O despachante abre `artefatos_vivos_tela`, `st_produto_previa` ou a folha comum. `coworking_tela.rpy` projeta material no cenário e não define uma atividade editável autônoma. | A consulta se agrupa em Mapa/interiores e Documentos vivos. Quadro/produto/folha têm representantes existentes; o Atlas também tem o organizador e os interiores examináveis. Não exigir card para shader, projeção de fundo ou cada etapa métricas/Kanban/lançamento. Vínculo específico ao conteúdo/Atlas pode esclarecer a entrada Consultar. |

Esses ajustes de vínculos são **delegações propostas**, não uma aprovação humana presumida. A coordenação pode aceitar a representação pelo Atlas existente; nesse caso, não é uma falta de conteúdo/print e não há razão para mais capturas. Para navegação clara, o menor ajuste da Luna é um link pelo nome da atividade no card que já a agrupa.

## Conferência finita dos 26 agrupamentos atuais

As entradas abaixo são `docs/catalogo/interacoes.html#<id>`. Os caminhos abreviados das imagens têm base `docs/catalogo/`; as delegações ao Atlas indicadas acima já têm descrição, resultado e imagens, sem exigir que cada screen vire card.

| Cards/famílias | Entrada + representação + resultado essencial |
|---|---|
| `curriculo-portal` | Portal/candidatura/convite representados; falta o print do currículo descrito acima. |
| `tutorial` | Abertura/Preferências; `capturas-interacoes/guia_2_kit.jpg` até `guia_6_retorno.jpg`; orientar/pular não concede item. Etapas de foco são componentes da família. |
| `avisos-hud` | Eventos e fila em modais descritos; card usa estado de espera do portal. O Atlas `#hud` tem aviso efetivo/fila e imagens de HUD, complementando o estado sem aviso. Não confundir toast com ação de estado. |
| `mochila` | Acesso, hover/foco, uso e empréstimo; prints de dica/devolução; falta o subfluxo Tocador. |
| `celular` | Conhecido/disponível, assunto, histórico e fechar; conversa/rolagem/Sônia presentes. Chat remoto opcional é variante da família, sem exigir rede real para o catálogo. |
| `notebook` | Abas, listas, leitura/rolagem e fechar; seis prints. Ler documento/mensagem não atribui acerto. |
| `agenda` | Reservar/consultar e presença separados; `agenda_reserva_grupo.jpg`/`agenda_presenca.jpg`. Não pedir um print por semana. |
| `mapa`, `r29-integrado` | Mapa/lista/painel/viagem e custo; quatro prints de mapa/viagem e dez de R29. Normal/reduzido/desligado estão no grupo R29; não são três famílias novas. Interiores também se apoiam no Atlas `mechanic-interiores` e capturas examináveis. |
| `favores` | Convite/aceite e consulta; `capturas-interacoes-entregas/favor_escolha.jpg`/`favor_aceito.jpg`. Lista/objetos de favores também no Atlas `#favores-conquistas`. |
| `decisoes` | Escolhas comuns/apoio/retorno; `r27_orientacao_destaque.png`. `choice_selo`, say e folhas comuns são componentes; não multiplicar por ramo de fala. |
| `ambiguidade` | Marcar/conferir/revisar; `ambiguidade_entrada.jpg` até `ambiguidade_resultado.jpg`. |
| `escrita`, `consultas-evidencia` | Texto, revisão, evidência e consulta de documento; prints `escrita_evidencia`, `escrita_revisao`, `escrita_retorno` e três documentos. Quadro de rastreabilidade é outra operação, mas já documentada no Atlas conforme tabela anterior. |
| `planejamento` | Plano/capacidade/conferência representados. Entrega é subfluxo já documentado/capturado no Atlas, que precisa de vínculo explícito se o card mantiver o título composto. |
| `oficina-saude` | Cadastro/caso/ajuda/resultado, quatro prints; ensaio não se confunde com publicação. |
| `oficina-startup` | Gastos/exclusão/cancelar/confirmar/desfazer representados, quatro prints; organizador separado funcionalmente e já capturado no Atlas, sem pedir nova oficina. |
| `oficina-farol` | Operação/perfil/estado público/interno/resultado, quatro prints. |
| `universidade` | Entrada/exercício/resultado, sete prints extras. Hierarquia, critério e capacidade são variantes declaradas da aula; manter as limitações do fixture Saúde e de origem do manifesto extras. |
| `campeonato` | Site/formulário/envio/conferência, quatro prints extras; pedido enviado não é automaticamente inscrição aprovada. |
| `cinema` | Convite/projeção/resultado, cinco prints extras; escolhas de filme não exigem um card por sessão. |
| `conquistas` | Consulta vazia/obtida representada; o resumo da jornada no epílogo tem a lacuna específica descrita acima. |
| `preferencias-save` | Controles de apresentação, slots de save/load e retorno representados. Histórico/ajuda/confirmações nativas podem permanecer no mesmo grupo de sistema; não exigir um print por popup ou dispositivo. |
| `sidequest-prova` | Família com entrada/entrega/devolutiva, porém fatos e provas do caminho manual precisam ser atualizados. |
| `sidequest-mostra` | Convite/papel/folha compartilhada/retorno representados por quatro prints extras; reaproveita a folha comum. |
| `sidequests-extra` | Delegação explícita a `sidequests.html`; aceitável para as histórias que reutilizam choice, folha, objetos e consulta. As atividades funcionais distintas cinema/copa/Prova/Mostra já estão separadas; Joice/prévia tem a seção própria do Atlas indicada acima. Não exigir prints das quinze histórias ou de cada presente. |

## Critério de fechamento proposto

1. Corrigir a descrição histórica da Prova e mostrar a UI corrigida com origem, mantendo a anterior identificada.
2. Tornar o Tocador localizável pelo nome, com condição real de obtenção, ações, efeito/retorno e um print legítimo existente.
3. Acrescentar um representante do formulário de currículo ao grupo já existente.
4. Representar o resumo final da jornada ou registrar a delegação/pendência específica aceita pela coordenação; não confundi-lo com o painel técnico ou a consulta de conquistas.
5. Resolver com **vínculos nomeados, sem novo SDK**, as delegações já possíveis para rastreabilidade, organizador, prévia de Joice e entrega. Os links ao código permanecem como fonte, mas não substituem apontar onde o leitor vê a interface.

Isso fecha a lista identificada por esta auditoria. O número de cards pode continuar agrupado e não é um critério de aceite: um novo card de Tocador levaria os 26 atuais a 27, mas também é válido um subgrupo explícito no card Mochila. Não há proposta de framework, novo inventário gerado, auditoria de cada fala ou nova campanha.

## Limites e preservação

Não foi executado o HTML em browser nesta tarefa; os vínculos/cards foram conferidos por código e caminhos rastreados. Não se declara acessibilidade visual completa, teste humano de navegação, cobertura de todos os saves, funcionamento da rede ou audição de qualquer variante off. Os manifestos e relatórios existentes foram usados como evidência limitada às execuções que registram, sem reaprovar hashes ou reinterpretar falhas como PASS.

Nenhum arquivo da Luna, produto, teste, índice ou captura foi modificado; nenhum temporário grande foi criado e nenhuma limpeza foi tentada. Os resíduos antes bloqueados continuam intocados. A única escrita desta tarefa é este relatório UTF-8 na pasta compartilhada. As faltas e os caminhos de provas existentes foram enviados ao dispatch ativo da Luna por mensagem Orca `msg_a5396f534fb8`, sem assumir sua propriedade. Próximas edições pertencem à Luna/coordenação, e aceitação das delegações permanece decisão da coordenação.
