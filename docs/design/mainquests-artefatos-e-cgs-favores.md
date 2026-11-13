# Mainquests: documentos visíveis e CGs dos favores

Proposta de 13/11/2026 para coordenador e integrador `ctx_a82e04be1330`. **Nenhuma imagem nova produzida; nenhum consumidor implementado nesta etapa.** Contrato lido: `docs/arte/mainquests-progresso-2026-11-13/contrato-integracao.md`. A matriz abaixo é contrato proposto, não autorização de lote.

Andamento: [x] ler consumidores e estados das três rotas; [x] conferir os 14 favores e registro de CGs; [x] inspecionar amostra visual; [x] propor prioridades; [ ] integrar contrato de produção. TodoWrite indisponível nesta sessão. Sem SDK, execução de cenas, edição de runtime, HTML, áudio ou commits.

## O que já existe e deve continuar

Não falta uma bancada inteira. `game/logic/artefatos_vivos.rpy` e `game/scripts/mechanics/artefatos_vivos.rpy` já projetam cadastro, kanban e chamados a partir do estado. As oficinas Saúde, gastos e Farol são interfaces operáveis. `game/logic/entrega_projeto.rpy` separa bancada de demonstração entregue: `projeto_publicar` copia o candidato, conserva histórico e não equivale a abrir um painel. `projeto_entregas` é a fonte da entrega; primeiro ensaio não é aprovação. Consulta de documentos deve usar `agenda_documentos` e `agenda_semana_visivel`, sem liberar semanas futuras.

`game/data/rastreabilidade_dados.rpy` e `rast_atividade` já possuem casos concretos: recepção sem acesso ao histórico clínico; gasto offline sem atualização de total; acesso direto por URL de outro setor. `rast_lembrar` já retoma a lacuna marcada. Não propor outro quiz com os mesmos itens.

Distinções obrigatórias na apresentação:

| Natureza | Rótulo e comportamento |
|---|---|
| Arte estática | “Exemplo” ou “Referência da equipe”; não recebe clique que prometa simulação e não prova desempenho. |
| Interface operável | “Bancada”; campos e ações da oficina existente, com revisão e evidência correspondente. |
| Documento persistente | “Rascunho”, “Revisado” ou “Entregue”, conforme fonte; abrir não publica, testa nem pontua. |
| Dado narrativo | Resultado relatado pela equipe; não apresentado como número calculado pelo jogador. |

Identidade: ByeByeFumo conserva azul/branco e formulários clínicos; GranaGo, violeta/lima, gastos estudantis e coortes; Compasso, vinho/cobre, operação de chamados e convivência com o SGC. IDs internos `trocado`/`farol` são compatibilidade de estado, não motivo para renomear saves. Cada documento deve ter título, origem, versão e limite, além da cor.

## Seis prioridades didáticas

São lacunas de apresentação e continuidade documental, não seis funcionalidades ausentes. Reutilizar telas e estados antes de encomendar PNGs. Custo proposto de todas as consultas: **zero minuto adicional e zero energia** dentro da cena; preservar os custos narrativos existentes. Nenhuma recompensa técnica por apenas olhar.

### BBF-1 — ficha de requisito com revisão visível

Consumidor proposto: `scene_12_especificacao_requisitos`, depois da análise de Fagerström, antes do exemplo DR01 (`game/story/act3_especificacao/scene_12_especificacao_requisitos.rpy`, trecho das decisões `saude_d12_fagerstrom`). Mostrar duas colunas: requisito anterior e critério revisto, com fronteiras 2/3, 4/5, 7/8 e valor inválido 11 recusado. São exemplos do roteiro, não prescrição clínica.

Escolha → a marca “primeira análise” conserva `aprendizagem`; revisão orientada acrescenta casos ao documento → profissional de requisitos reconhece exatamente a regra revista → a cena de testes consulta essa ficha como especificação, sem dizer que tais casos passaram caso não exista execução. O código atual guarda primeira resposta, mas ela **não prova ausência de revisão posterior**: o distrator é seguido de revisão obrigatória. Integrador deve localizar a conclusão da revisão em documento existente ou persistir um marcador específico, sem reutilizar acerto como gate de documento revisado.

Saída: ficha tipográfica em screen, consultável pelo notebook após a cena; não é novo simulador de pontuação clínica. Imagem necessária: nenhuma. Reusar identidade de `images/artifacts/cadastro_screen.png`; não colar critérios dentro do bitmap do formulário. Fonte persistente proposta precisa de aceite do integrador antes de produção.

### BBF-2 — requisito → critério → teste ausente → retomada

Consumidor: `scene_17_tarde_estudos_tecnicos:129`, atividade `saude_rast_acesso`; retomada real em `scene_19_testes_seguranca:200–210`. Destacar o caminho R3/SEG01 → C3 → lacuna de teste de recepção. Quando o jogador identifica a lacuna, o quadro mantém o elo pendente, e Kauã retoma o pedido na cena seguinte. Se não identificou, mostrar a descoberta posterior como tal, sem crédito retroativo.

Fonte: dados da atividade e `rast_lacuna_achada("saude_rast_acesso")`; manter seleção/retomada nas funções existentes. O preenchimento posterior de um elo exige a evidência correspondente, não basta ter clicado no critério. Reusar tela de rastreabilidade, acrescentando uma vista de consulta que conserve a trilha. Imagem necessária: nenhuma; ligações e textos determinísticos, navegáveis também por teclado. Entrega Saúde continua distinta do quadro de testes.

### GG-1 — backlog que mostra o custo de escolher

Consumidor: `st_15_gestao:52–93` e a consulta já existente depois das 15h40. Usar `planejamentos["st_plano"]`, `ST_PLANO_ITENS`, capacidade 2, selecionados e primeira cobertura. Dois cartões escolhidos em “Pronto para desenvolver”, os adiados em “Depois da 1.0”. Evitar pintar uma seleção fixa: o kanban vivo já resolve isso.

Escolha → cartões mudam de coluna → Tainá retoma os dois itens efetivamente escolhidos → em `st_16_codificacao` a bancada e o teste de exclusão deixam visível o que foi implementado, sem mover tudo automaticamente para “Pronto”. Caso cancelamento mantenha R$100, mostrar resultado apenas da revisão corrente. `st_oficina_gastos` e `st_gastos_pronto()` não podem ser substituídos por cobertura do plano. A lacuna é juntar motivo de adiamento e definição de pronto à consulta existente, não criar outro kanban.

Saída: estender `av_kanban`, registro textual do motivo somente se houver decisão real. Imagem necessária: nenhuma; `st_quadro_kanban.png` permanece referência histórica, não documento personalizado. Estado novo, se necessário para justificativa, deve ser mínimo e aprovado pelo integrador.

### GG-2 — ficha de experimento, sem confundir períodos

Consumidor: escolha `st_d15_metrica` em `st_15_gestao:162`, retomada `st_18_lancamento:224–236`. Ficha: pergunta “voltam a lançar e confiam no total?”, medida semanal, coorte beta, total conferido; separar do painel inicial de retenção **30 dias: 22%**. No lançamento, os valores **41% → 57% semanal e 312 estudantes** são relatos fixos da equipe, não calculados pela oficina. Não desenhar uma série que trate 22→57 como a mesma métrica.

Escolha → ficha registra primeira análise e acordo final → Vinícius retoma a medida acordada; pista `st_p_retencao` permite questionar coorte → consequência é uma apresentação justificável, sem inventar novos percentuais. O roteiro corrige distratores; `st_d15_metrica=False` não significa que o acordo final foi downloads. `st_reg_metricas` e o ponto narrativo de conclusão devem governar acesso à ficha final; integrador confirma fonte documental.

Saída: reaproveitar `informacoes_demoday`/`demoday_slide_mostrar` e consulta do notebook. Imagem necessária: nenhuma inicialmente. O painel `st_painel_metricas.png` inspecionado tem eixos sem unidades e valores fixos: mantê-lo como panorama inicial; para comparação didática, tabela/coorte em texto real, não outro gráfico decorativo.

### CO-1 — chamado, relógio de regra e histórico de eventos

Consumidores: `co_04_preparacao` (achado das 72h), `co_09_historias` (conflito), `co_16_codificacao:108` (`co_oficina_resolucao`), retorno `co_18_implantacao_avaliacao:201` (`co_oficina_reabertura`). Distinguir SLA de atendimento e regra específica de fechamento de Reset de senha após 72h sem resposta: 72h não é prazo universal de todos os chamados.

Escolha de patch → chamado permanece Em atendimento se descrição for apenas espaços; exceção da rotina registra autor sistema e descrição padrão → dev retoma antes/depois → reabertura conserva evento anterior e motivo. Fonte: `co_farol_*`, revisão, patch, amostra, resultados e retorno usados por `artefatos_vivos`; só evidência da revisão atual pode sustentar resultado. Não inventar aprovação da supervisora a partir de um ensaio.

Saída: destacar linha temporal na consulta já existente `av_farol`/`co_farol_chamado`, rótulos “regra”, “evento observado” e “entregue”. Imagem necessária: nenhuma. A arte `co_farol_auditoria.png` é ilustrativa: contém perfis/estados e nomes fixos, inclusive sistema como Auditor; não promovê-la a saída da oficina nem modelo normativo de autorização.

### CO-2 — arquitetura aplicada ao caso de acesso direto

Consumidores: `co_13_arquitetura:77` e `:88–115`; `co_16_codificacao:115` atividade `co_rast_farol`; `co_17_testes_seguranca:41–88`. Mostrar sobre o diagrama existente o percurso interface → autorização no servidor/camada → SGC → histórico. Destacar C6 sem teste: esconder botão não bloqueia URL direta de outro setor. Não usar setas que sugiram que o cliente escreve livremente no log.

Escolha → elo C6 permanece pendente ou recebe pedido de teste → qualidade retoma com `rast_lembrar` → `co_oficina_perfis` demonstra permitido/negado conforme perfil e revisão. `co_ok_arquitetura`/`co_ok_auditoria` guardam avaliação, não substituem eventos de auditoria. O documento arquitetural é referência; o resultado de autorização vem da oficina.

Saída: reutilizar `co_farol_arquitetura.png` com foco e legenda em camada; confirmar geometria do diagrama antes de definir quads. Imagem nova somente se a referência não suportar os pontos sem ilegibilidade, pendência para integração; não há autorização para redesenhar agora.

## CG por cada um dos 14 favores

Fonte: `game/data/favores.rpy`, `favores_historias.rpy` (`FAVOR_ETAPAS`), `game/story/favores/01…14` e `game/data/cgs.rpy`. “Ausente” significa ausência de CG dedicada registrada para aquele favor, não ausência de artefato/prop. Semana/custo abaixo é da etapa escolhida, viagem cobrada separadamente. Preservar aceite e cancelamento; a CG não marca etapa concluída. Todas as propostas exigem `cg_retirar` ao sair e restauração de sprites/camadas. Não mostrar personagem duas vezes.

Bases da tabela são famílias finais já existentes, sob `game/images/favores/bg/` salvo indicação. O integrador deve resolver horário/clima efetivos no ponto de chamada, não pelo nome do arquivo. Nenhuma linha autoriza fabricar dia/noite sem consumidor.

| Favor / cobertura atual | Momento único proposto e gate | Personagens e figurino de referência | BG final e custo | Decisão de produção |
|---|---|---|---|---|
| 01 Mostra / ausente | Helena demonstra a retirada ao lado dos cartões, somente evento e `formato=dupla`; não pintar devolução já observada | Helena, `characters/helena/neutral.png`; protagonista fora de quadro | `bg mostra_auditorio` resolvido em `01_mostra`; semana 4, 60min, energia −1 | Candidata forte; apresentação concreta. Não confundir com CG de lançamento U5. |
| 02 Prova / ausente | Helena devolve original e põe revisão ao lado, etapa retorno, antes de qualquer mudança da nota | Helena `retorno_neutral`; folhas sem nota fixa | Interior do prédio de projeto herdado do chamador; semana 5–8, 15min, energia 0 | Adiar primeiro lote: mesma personagem de 01; folha operável já transmite revisão. |
| 03 Concurso / **J3 existente** | Presença no evento, chamada atual `cg_mostrar("j3")` em `03_concurso_joice:69`; não no relato de ausência | Joice, peça/figurino já aprovados de J3; Nina só se presente no trecho | `mercado_salao.png`, semana 7, 60min, energia −1 | Reusar J3. Não pintar prêmio/classificação. |
| 04 Feira / ausente | Nair demonstra a luminária antes da escolha/confirmar troca; nunca entrega automática ao jogador | Nair, identidade a fixar de referência canônica; não reutilizar figurante como retrato sem aceite | `praca_feira_ocupada.png` ou noite conforme contexto; semana 7, 60min, energia 0 | Candidata; referências pessoais ainda precisam ser fixadas. Mercadorias existentes, sem duplicar Nair. |
| 05 Jantar / ausente | Lia e Guto liberam passagem e preparam lugar para quem cozinhou; após aceite, antes do resultado do cardápio | Lia/Guto, referências de aparência pendentes; manter elenco do roteiro | `republica_cozinha_tarde.png`/noite; semana 3–4, 60min, energia −1 | Candidata; mesa recolhida, pote particular fechado, comida escolhida em camada se visível. |
| 06 Cineclube / ausente | Celina confere a cópia recebida com Ademar, durante preparar após aceite, antes de anunciar formato | Celina `celina_preparo_conferir.png`; Ademar requer referência de identidade | `cine_foyer_tarde.png`/noite; semana 5–6, 45min, energia 0 | Candidata forte para Celina; se Ademar não estiver fisicamente nessa passagem, enquadrar só Celina e caixa da cópia, sem inventar presença. Filmes e cartazes não contam como CG dela. |
| 07 Varal / ausente | Dora retira etiqueta molhada e Iara protege envelope, após aceite e antes de escolher composição | Dora/Iara, referências canônicas a confirmar; sem duplicar Joice | `aterro_abrigo_exposicao.png`, contexto pós-chuva; semana 5–6, 45min, energia −1 | Candidata. Obras ainda não montadas como resultado; três janelas protegidas, não presumir rodízio realizado. |
| 08 Campus / ausente | Joice mostra a prévia da borda escolhida no primeiro passeio; antes de fotografar terceiros | `favor_joice_imagem` e figurino efetivo do encontro; não traje genérico de J3 | `favor_bg_externo("favor_praca")`, praça manhã/tarde; semana 4–5, 30min, energia 0 | Adiar primeiro lote: Joice já muito contemplada; J2 não cobre este favor. Sem foto publicada/premiada. |
| 09 Foto / **J2 e J1 existentes** | Preservar J2 orla/café/noite e J1 seco/chuva na continuação de jardim | Joice e figurinos próprios dos IDs; gato do jardim não é Pingo | Orla/café e jardim conforme chamadas atuais; preparar semana 4–7, 45min, energia 0 | Reusar, sem nova CG. Consentimento/descarte continua no fluxo; CG narrativa não concede cópia para inventário. |
| 10 Portfólio / ausente | Nara aproxima dois trabalhos na bancada, após aceite, antes de escolher abertura | Nara `characters/nara/neutral.png`, guardar figurino de retorno para retorno | `galeria_bancada.png` conforme chamador; semana 3–7, 45min, energia −1 | Candidata forte; ordem/legenda personalizadas ficam em `favor_folha`, não pintadas como decisão tomada. |
| 11 Catálogo / ausente | Sérgio aponta anotação no catálogo recebido, retorno antes da confirmação de atualização | Sérgio `retorno_neutral.png` | Galeria balcão/bancada conforme consumidor final; semana 4–8, 15min, energia 0 | Candidata forte; não antecipar `atualizado_por_sergio`. Página legível em camada. |
| 12 Academia / ausente | Malu percorre visualmente entrada → onde deixar objetos → início da aula, na revisão do fluxo | Malu `neutral.png`; masculino, identidade existente, não criar instrutora | `academia_recepcao_manha.png`/tarde; semana 3–7, 45min, energia −1 | Candidata forte; antes de `fluxo_conferido`, sem carimbo presenteado. Confirmar se ação pede recepção ou estúdio antes de gerar. |
| 13 Voluntariado / ausente | Aline e jogador conferem calendário com limite de gente, preparar depois de aceite, antes de aprovação | Aline `neutral.png`; retorno só nas etapas posteriores | `pontes_sala_manha.png` conforme sala comum do chamador; semana 4–7, 45min, energia −1 | Candidata forte. Não desenhar oficina de sábado lotada nem tarde já realizada; números/escala são camada de estado. |
| 14 Animais / ausente | Bento recua cadeira quando Pingo estica a pata, preparando revisão da página de Jujuba | Bento `neutral.png`, Pingo caramelo existente; Jujuba somente foto existente | `pontes_sala_tarde.png`/plantão final; semana 4–7, 45min, energia −1 | Candidata forte. Pingo já mora com Bento, nenhuma adoção confirmada. Não mover tigela: roteiro diz deixá-la onde está. |

Prioridade de alinhamento: primeiro Helena/Mostra, Celina, Nara, Sérgio, Malu, Aline e Bento, por já terem referências visuais e cobrirem pessoas ainda sem CG de favor. Isso é uma fila de **sete candidatos**, não lote aprovado. Nair, Lia/Guto e Dora/Iara exigem resolver identidade antes; prova e campus ficam opcionais por repetição do elenco. Concurso e foto reutilizam os recursos existentes. Assim todos os 14 têm decisão explícita, sem encomendar 14 imagens por contagem.

## Contrato a fechar antes de qualquer geração

1. Integrador confirma cada label/ramo, estado de acesso documental e lugar físico. Chamadas existentes acima são evidência de código, não execução nesta sessão. A etapa de revisão orientada precisa ser distinguida da primeira tentativa nas fichas BBF-1 e GG-2.
2. Para cada CG aprovada: path proposto `game/images/cg/favores/<favor>_<momento>.png`, ID novo somente acordado com o dono de `CGS`, posição de entrada e retirada, roupa/sprite, BG e horário reais. Esse diretório/path é proposta, não arquivo entregue. Sem gerar uma variante noturna apenas porque existe alias noturno.
3. Composição proposta 1920×1080: ação/mãos no miolo, rostos acima da área de diálogo; reservar faixa inferior para UI. Geometria exata e crop dependem do transform de CG existente. Documentos ampliados em screen separada; texto variável nunca incorporado à ilustração. Nada de novos hotspots na CG.
4. Para artefatos: preferir renderização determinística de texto/ligação/estado. PNG novo só para ilustração necessária, fundo transparente quando for camada. Prompts, referência vista, original preservado e hash entram no manifesto da futura produção, antes de substituir qualquer arquivo.
5. QA posterior pelo dono do SDK: aceite/recusa/cancelamento, salvar/carregar, leitura antes/depois da revisão, oficina alterada depois da entrega, baixa energia/viagem, dia/noite real, remoção da CG e retorno ao cenário. Inspeção do arquivo não prova acessibilidade nem reconhecimento pelo NPC.

## Evidências e limites deste levantamento

Inspeção visual direta com `view_image`: `cadastro_screen.png`, `st_painel_metricas.png` e `co_farol_auditoria.png`. Confirma identidades distintas e limites dos números/textos fixos; não foi auditoria visual completa dos personagens/CGs. Referências pessoais listadas são caminhos candidatos a abrir antes da produção, não alegação de revisão visual já feita. Os fundos são famílias finais do runtime, sujeitos à resolução do chamador e iluminação no instante da CG.

Fontes principais lidas: roteiros das três campanhas nos trechos citados; `game/story/favores/01_mostra.rpy` a `14_animais.rpy`; `game/data/cgs.rpy`; `game/data/favores_historias.rpy`; `game/data/favores_mundo.rpy`; módulos de artefatos vivos, entrega, rastreabilidade e estados das oficinas. Alguns documentos antigos dos favores ainda dizem “documental/não jogável”; essa indicação histórica não descreve os consumidores atuais.

Pendência concreta: aceite do contrato de estados e priorização da primeira CG com o integrador. Não foi executado jogo nem SDK; não há afirmação de que as seis melhorias já funcionem, nem de que cada CG proposta tenha horário validado no motor. Esta entrega fecha a proposta e a matriz, não a produção.
