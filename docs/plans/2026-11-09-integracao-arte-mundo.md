# Integração de arte e mundo no jogo original

Data: 09/11/2026. Estado: direção aceita; execução detalhada em `2026-11-09-execucao-acompanhamento.md`; nenhuma imagem gerada, nenhum asset substituído e nenhuma mudança de runtime nesta auditoria. A base é o jogo completo em `d6b9403b341b700b5cc899c1b53a4928ea640cfa`. A campanha divergente é doadora de melhorias pontuais, sem substituir a introdução ou as três rotas originais.

## Acompanhamento desta auditoria

TodoWrite não está disponível nas ferramentas desta sessão. Registro equivalente, limitado a esta tarefa:

- [completed] Conferir manifests, fontes de recuperação, mapa, relógio e elenco original.
- [completed] Inspecionar imagens reais dos dois checkouts e separar observação de hipótese.
- [completed] Especificar cobertura dos 23 NPCs visuais, interiores, iluminação e interações.
- [completed] Entregar lotes, prompts, orçamento por volume e critérios de aceitação para revisão do coordenador.

## Decisão de integração

A recomendação é um porte seletivo: conservar o mundo, os personagens, as rotas, o estado e os pontos de retorno originais; adicionar interiores/subambientes coerentes e interações do doador onde houver função concreta. Melhorar a apresentação dos minijogos sem trocar seus objetivos e resultados pedagógicos por outra campanha.

Foram consideradas três abordagens:

| Abordagem | Ganho e custo | Decisão proposta |
|---|---|---|
| Substituir o jogo pelo hub e campanha do doador | Aproveita telas prontas, mas perde lugares, intro, agendas e identidade das rotas | Rejeitada pelo requisito do autor |
| Usar somente os PNGs do doador | Porte pequeno, porém deixa objetos sem função e fundos geograficamente inconsistentes | Insuficiente |
| Portar arte e interação por local/cena original | Exige adaptar cada entrada/saída e validar continuidade, mas conserva o jogo e aproveita o trabalho novo | Aceita como direção; executar em etapas revisadas |

Invariantes da entrega futura: mapa original com 12 lugares; agendas por semana; locais fechados e motivos; tempo/energia/custos de viagem; introdução com objetos e currículo; mochila à esquerda; celular, contatos, amizade e chat; notebook; retornos semanais; rotas Saúde/ByeByeFumo, Startup/Trocado e Corporativo/Farol. No original a empresa corporativa é Grupo Vértice e o legado é SGC; Farol é a modernização exibida na história. Não renomear esses elementos para os três casos da campanha curta.

## Fontes verificadas e limites

As referências com `game/` são da base original. `DOADOR/` significa `X:/dev-tmp/Requirements-Whisper/campanha-completa/worktree/`; esse checkout tem `images/` e `scripts/` na raiz, sem prefixo `game/`.

| Fonte | O que sustenta |
|---|---|
| `docs/catalogo/visual-manifest.json` | 29 personagens declarados; 23 com arte; 6 sem arte; 88 PNGs de personagens; 32 fundos sem transições; 6 transições; 12 lugares; aliases e hashes |
| `docs/catalogo/map-manifest.json` | Lugares, bairros, posições, POIs por rota, agendas, meios de transporte, horários e regras de disponibilidade |
| `docs/recuperacao/DIVERGENCIA-DOS-CHECKOUTS.md` e `RECUPERACAO-FONTES.md` | Base correta e divergência histórica; a prévia não substitui o jogo completo |
| `docs/recuperacao/RECUPERACAO-MAPA.md` e `RECUPERACAO-MECANICAS.md` | Contratos existentes de mapa, intro, mochila, aprendizagem, chat e retornos |
| `game/data/character_names.rpy`, `characters.rpy`, `routes.rpy` | Nomes, identidades, atributos e rotas; têm precedência sobre descrições antigas de personagens |
| `game/data/intermissoes_{saude,startup,corporativo}.rpy` | Local físico e andar de cada POI; abertura por semana e agendas |
| `game/logic/state_time.rpy:8`, `intermissao.rpy:153`, `intermissao.rpy:718` | Relógio existente, seleção de fundo por semana e exibição de local |
| `game/scripts/mechanics/clock_screen.rpy:4`, `mapa_screen.rpy:778`, `intermissao_fluxo.rpy:103` | Relógio compartilhado, transições, movimento e feedback de viagem existentes |
| `game/data/backgrounds.rpy:7`, `game/screens.rpy:112`, `game/scripts/mechanics/inventory_screen.rpy:113` | Recorte atual de fundos, caixa de fala/nome e botão da mochila |
| `DOADOR/DESIGN.md`, `scripts/scene_objects.rpy`, `scripts/scene_clock.rpy` | Objetos separados com foco/hover e iluminação por cena; o relógio do doador é outro estado |
| `DOADOR/docs/revisao-2026-11/arte/GERACAO.md` | Díptico de laboratório é conceito de revisão, não fundo final aprovado; câmera e objetos variam |

Inspeção visual: foram abertas com `view_image` folhas de contato feitas apenas para análise a partir dos PNGs reais: 12 fundos comparados, 12 amostras de personagens original/doador, mapa/objetos/transições/capturas e uma folha com os 23 NPCs originais em corpo inteiro. A montagem não alterou assets. Não houve execução do SDK, nova partida ou validação de enquadramento no motor. Capturas antigas do doador demonstram sua apresentação registrada, não a integração no original. Não se afirma que todos os 88 PNGs já foram aprovados visualmente.

O relatório de recuperação cita 87 PNGs mapeados. O manifesto posterior conta 88 físicos, incluindo retrato sem alias de `npc_roommate`. São unidades diferentes; o planejamento usa os arquivos físicos e não inventa um atributo `portrait` de runtime para esse colega.

## Resultado visual observado

O original usa personagens 2D com contorno fino, proporções estilizadas, sombra suave e corpo inteiro com transparência; cenários ilustrados com perspectiva legível e luz quente/fria. Os cenários amostrados têm 1536×1024. `bg_cobrir` recorta explicitamente o centro para 16:9 antes de escalar; não é seguro copiar uma imagem com outra resolução mantendo os parâmetros padrão 1536×1024.

O doador mantém uma família de ilustração próxima, mas os fundos novos inspecionados são cerca de 1672×941; `startup_manha.png` é 1691×941. São mais carregados de objetos no primeiro plano e têm câmera/arquitetura diferentes. A compatibilidade de estilo não comprova que seja o mesmo edifício.

| Amostra realmente comparada | Constatação | Consequência |
|---|---|---|
| Original `quarto_manha.png` × doador `quarto_dia.png` | Original: cama à esquerda e janela central, mesa simples à direita. Doador: mesa sob janela à direita, plantas e armário; muda a planta do quarto | Preservar o quarto e os pontos de coleta da intro. Doador é referência de acabamento, não substituição pronta |
| Original `startup_coworking_manha.png` e `mapa/lugares/casarao.png` × doador `startup_manha.png` | Original relaciona janelas altas arqueadas/venezianas ao casarão amarelo. Doador mostra salão moderno envidraçado | Regenerar/adaptar um subambiente do casarão usando a arquitetura original como referência principal |
| Original `central_atendimento_manha.png` × doador `suporte_manha.png` | Original é uma central com baias num andar da torre. Doador parece recepção/posto menor, com saída no fundo e espera | Só cabe como posto auxiliar adaptado dentro da torre; não substituir toda a central |
| Original `escritorio_interior_manha.png` × doador `laboratorio_manha.png` | Laboratório tem bancada, microscópio e instrumentos claros; escritório tem outra função | Laboratório é candidato a novo subambiente universitário, desde que conteúdo e planta o justifiquem |
| Doador `campus.png`, `oficina_dia.png`, `cidade_dia.png` | Sala de estudo, oficina de madeira e ponto em rua histórica arborizada; não são vistas do mapa original | Reaproveitar intenção/composição; atribuir local coerente antes de integrar. Rua histórica não representa automaticamente a Orla de Botafogo |
| Original Emily `neutral.png` × Sabrina `neutral/return/rain.png` | Semelhança forte de pose e roupa base, mas rosto, proporções e acabamento variam. `return` adiciona sobrecamisa verde e calça escura; `rain` adiciona jaqueta | Não mapear Sabrina para Emily por nome de arquivo, semelhança ou cargo. Comparar lado a lado e validar identidade; regenerar a partir da Emily original se necessário |
| Doador `objects/{notebook,phone,laptop,clipboard}.png` | Objetos isolados com transparência, boa identificação e superfícies sem conteúdo funcional legível | Candidatos ao porte como objetos independentes. `notebook.png` é caderno de papel; `laptop.png` é computador. Não confundir com o notebook original |
| Doador `ui/dialogue_frame.png` | Moldura separada; não comprova que nomes e falas caibam | Usar como referência ornamental, mantendo texto/layout no motor; medir nomes e fonte maior |

`game/images/characters/characters_description_full.md` contém nomes informais antigos (por exemplo Ana para `developer_requirements`), diferentes de `character_names.rpy` (Emily). Não usar esse texto como autoridade para renomear ou reconstruir o rosto de ninguém.

## Mapa original e interiores por lugar

Não mover os 12 pins para acomodar arte pronta. Um interior adicional é sublocal de um lugar existente e não cria automaticamente uma nova ação, pessoa, custo ou ponto no mapa. Lugares sem visita permitida continuam assim até haver requisito narrativo aprovado.

| Lugar original / bairro | Base e proposta de arte | Restrição geográfica/narrativa |
|---|---|---|
| `republica` / Laranjeiras | Preservar quarto manhã/noite e cozinha. Doador quarto apenas como referência; eventual melhoria deve conservar cama, janela, mesa e alvos da intro | Não deslocar a república para campus ou trocar a sequência de acordar/recolher objetos |
| `predio_projeto` / Cidade Universitária | Preservar escritório, reuniões, copa, refeitório e servidores. Laboratório do doador é candidato a novo subambiente, não substituto da mesa | Mesa e reuniões no 3º andar, copa no 2º, refeitório térreo, servidores subsolo; laboratório requer justificativa de acesso e cena |
| `praca_campus` / Cidade Universitária | Preservar pin. Produzir praça exterior reconhecível se a vista atual genérica não bastar; sala `campus.png` não é praça | Vegetação e vistas coerentes com campus, sem rua colonial central como exterior |
| `instituto` / Cidade Universitária | Preservar fachada e consultório. Preferir objetos de fichas/prancheta às bancadas científicas do doador | Ambulatório não vira laboratório de microscopia; preservar consultas e médicas |
| `bandejao` / Cidade Universitária | Preservar refeitório como base; futuro salão próprio deve manter bandejas, filas e circulação | Oficina/sala de estudo não representa refeitório; pistas de uso da Trocado permanecem aqui |
| `casarao` / Botafogo | Preservar coworking e terraço. Adaptar doador Startup para sala de vidro com esquadrias, pé-direito e linguagem do casarão amarelo | Escada original e terraço permanecem; não virar torre moderna envidraçada |
| `cafe_esquina` / Botafogo | Criar/adaptar café próprio a partir do café original quando necessário, mantendo a esquina e escala do pin | Diferenciar da copa do prédio e café da torre; não usar o mesmo cenário como três endereços sem caracterização |
| `orla` / Botafogo | Futuro ponto com calçadão, baía e vista coerente; `cidade_dia.png` serve só de referência de parada | Rua do doador não prova localização na orla; não alterar duração dos trajetos |
| `aterro` / Aterro | Futuro banco/caminho exterior do parque. Preservar a ação atual de descanso e referência à baía | Não usar laboratório/oficina; ida a pé da torre continua com os minutos originais |
| `torre_vertice` / Centro | Preservar baia Farol 12º, central 3º, café térreo, refeitório 2º, arquivo/servidores subsolo e CAB 15º. Adaptar suporte para posto dentro da central | Vidraças e vista elevada coerentes com andar; não abrir saída de rua no 3º andar |
| `aceleradora` / Cais da Maré | Preservar auditório do demo day e identidade de galpão. Oficina do doador pode inspirar sala de prototipação somente se uma cena aprovada a usar | Não criar visita/atividade extra só porque a imagem existe; respeitar abertura na semana 6 |
| `subestacao` / Caju | Preservar exterior, área restrita e balão de Edson em campo/sem sinal | Não criar interior visitável ou permitir entrada por importação de uma oficina |

Prioridade de interiores: (1) laboratório universitário como atividade adicional vinculada ao original; (2) sala de vidro da Trocado com arquitetura do casarão; (3) posto de suporte dentro da central do Farol; (4) sala de estudo universitária, caso a atividade precise desse ambiente. A oficina fica para um lote opcional posterior; sua localização e função ainda precisam de decisão narrativa. Todas essas adições dependem primeiro do plano de integração das mecânicas; nenhum interior por si só autoriza uma quarta campanha.

## Uma roupa adicional para cada um dos 23 NPCs visuais

As roupas atuais ficam preservadas. O mínimo é **23 conjuntos adicionais, um por identidade**, com mudança real de peças, corte ou combinação. Recolorir a roupa atual, mudar expressão ou acrescentar outro alias não atende. A tabela propõe figurinos; o rosto continua sendo o do sprite e retrato originais de cada ID, não o de alguém com papel parecido no doador.

Referência de cada linha: `game/images/characters/<pasta>/portrait.png` + um corpo inteiro atual + as outras poses atuais para comparação. Para o colega a pasta é `amigo` e o corpo é `base.png`. Manter rosto, pele, cabelo, idade aparente, proporções, óculos e demais traços individuais; variar somente roupa/elementos necessários à ocasião. Calçados e acessórios pessoais são mantidos quando identificam a pessoa. Os contextos abaixo são propostas de arte, não fatos já implementados.

| # | ID e nome original | Roupa adicional proposta / ocasião | Traços e restrições visíveis a preservar |
|---|---|---|---|
| 1 | `developer_test` — César | Camisa casual aberta sobre camiseta lisa e calça de sarja; outro dia de trabalho | Boné, óculos, barba e silhueta; não usar Carlos do doador como atalho |
| 2 | `developer_coding` — Joseph | Cardigã leve sobre camisa e calça distinta; revisão no escritório | Cabeça calva, barba grisalha, idade aparente e proporções |
| 3 | `developer_management` — Robert | Camisa de manga longa dobrada e calça escura; reunião | Bigode, cabelo curto, porte e rosto; não é Rodrigo do doador |
| 4 | `developer_requirements` — Emily | Sobrecamisa de tecido leve sobre blusa, calça de sarja; visita de campo/outro dia | Rabo de cavalo, mechas, rosto e proporções originais. Sabrina return/rain é referência de intenção, não asset aceito |
| 5 | `developer_ai` — Lucas | Moletom aberto leve sobre camiseta e jeans; prototipação | Cabelo claro, óculos, mochila e porte jovem; evitar trocar identidade por Júlio |
| 6 | `developer_quality` — Daiana | Blusa de manga longa leve e calça de tecido; inspeção | Cachos curtos, óculos, rosto e proporções; não reutilizar Lia por semelhança |
| 7 | `developer_project` — Heitor | Camisa de gola aberta e calça de sarja; revisão de arquitetura | Óculos, cabelo, barba/rosto conforme originais; manter postura/proporção |
| 8 | `developer_security` — Mateus | Jaqueta leve aberta sobre camiseta e outra calça; outro dia | Cabelo escuro, fisionomia e porte; crachá quando em área de trabalho |
| 9 | `npc_roommate` — Colega de República | Camiseta e bermuda de casa; tarde na república | Cabelo, rosto, fones e proporções. Pijama atual continua na abertura |
| 10 | `doutora_1` — Dra. Michelle | Outro conjunto de blusa/calça sob jaleco; outro dia de consulta | Cachos, rosto, idade aparente; jaleco/identificação e instrumentos adequados ao atendimento |
| 11 | `doutora_2` — Dra. Nathalia | Conjunto clínico distinto sob jaleco; outra sessão de mentoria | Cabelo claro, óculos/rosto conforme referência, proporções; não retirar requisitos clínicos para diferenciar roupa |
| 12 | `st_mentora` — Tainá | Cardigã leve e calça distinta sobre blusa; descoberta/pitch | Cachos presos altos, rosto, brinco/crachá conforme referência; não é Sabrina |
| 13 | `st_techlead` — Otávio | Camisa casual manga curta e jeans; pareamento | Cabeça calva, barba, óculos e porte; preservar caneca quando a cena a mencionar |
| 14 | `st_mobile` — Davi | Camisa aberta sobre camiseta e calça de sarja; demonstração | Cabelo escuro, feições e idade; celular quando a atividade o exigir |
| 15 | `st_qualidade` — Lorena | Jaqueta leve sobre blusa lisa e jeans; pesquisa de uso | Cachos avermelhados, óculos, rosto e bolsa; o arco de mentoria é dela |
| 16 | `st_ceo` — Vinícius | Blazer casual desestruturado, camisa e calça; demo day | Cabelo, rosto e proporções; roupa condizente com a startup, sem transformá-lo em executivo de outra pessoa |
| 17 | `st_estudante` — Bia | Blusa de manga curta diferente, calça de tecido e mochila; bandejão/aula | Cabelo longo escuro com franja, rosto e porte; preservar o celular como objeto separado quando interativo |
| 18 | `co_mentora` — Valéria | Blazer de outro corte sobre blusa e saia ou calça de tecido; CAB | Pele, cabelo curto, óculos, rosto e porte. Conjunto atual amarelo continua disponível |
| 19 | `co_legado` — Jorge | Cardigã leve sobre camisa e calça distinta; conversa no arquivo | Cabelo grisalho, feições, postura e idade; preservar crachá e arco de mentoria |
| 20 | `co_dev` — Kauã | Camisa casual sobre camiseta e jeans; implementação | Cabelo, fones, rosto, laptop pessoal/adesivos quando fizer parte da pose |
| 21 | `co_qualidade` — Ingrid | Colete leve sobre camiseta lisa e outra calça; inspeção | Cabelo curto claro, rosto, porte e instrumentos de trabalho; não só recolorir a camisa xadrez |
| 22 | `co_supervisora` — Rosângela | Blusa de tecido diferente e calça social; treinamento/central | Cachos longos, pele, rosto, porte; crachá quando aplicável |
| 23 | `co_solicitante` — Edson | Camisa de trabalho de manga longa e calça de campo; outro dia | Cabeça calva, barba, pele e porte. Colete refletivo, capacete e demais itens necessários na área de campo permanecem; não inventar proteção específica sem referência |

Cobertura medida: 88 arquivos físicos atuais = 65 corpos/poses + 23 retratos. Para uma roupa nova completa, o teto inicial é **65 novos arquivos de pose**, reutilizando apenas aliases que já compartilham a mesma pose, e não 149 desenhos. Primeiro aprovar um corpo por NPC (23); depois produzir os 42 corpos restantes mantendo a roupa aprovada. Retratos novos são opcionais se for preciso mostrar a roupa no enquadramento dos contatos; os 23 atuais continuam identificando corretamente a pessoa. Se forem aprovados retratos adicionais, contar mais 23 saídas, separadamente.

Falta de cobertura não pode ser escondida: repetir `neutral` como `thinking/serious` sem registrar isso não satisfaz uma pose nova. Em Robert, por exemplo, o mesmo `thinking.png` atende aliases positive/enthusiastic; isso continua sendo um arquivo. Retratos e sprites adicionais devem ter arquivos próprios e nomes de roupa explícitos, sem sobrescrever os atuais.

### Os seis personagens de apoio sem arte

O manifesto declara `saude_npc_recepcao` Sônia, `saude_npc_ivo` Seu Ivo, `saude_npc_celia` Dona Célia, `st_npc_joana` Joana, `st_npc_rayane` Rayane e `st_npc_italo` Ítalo sem asset visual. São participantes das cenas/arcos de mentoria; **não há evidência de seis mentores visuais adicionais**. Os mentores configurados são Dra. Nathalia (`doutora_2`), Lorena (`st_qualidade`) e Jorge (`co_legado`).

Esses seis não contam como cumpridos pelas 23 roupas. Caso se deseje torná-los visuais, o trabalho é primeiro definir/aprovar seis identidades originais com base nas falas, depois criar a roupa base e uma variante para cada um. Não preencher a lacuna com Sabrina, Carlos, Júlio, Lia ou Rodrigo. Esse lote opcional adicionaria pelo menos 12 corpos, mais retratos/expressões se aprovados; não está no orçamento mínimo abaixo.

## Relógio, dias, clima e troca contextual

O original tem `game_hour`, `game_minute`, `set_time` e `advance_minutes`, mas não um calendário global nem um sistema de clima estruturado. Semana/dia vêm do roteiro e das intermissões. O doador tem `campaign_clock`; copiá-lo criaria uma segunda fonte de horário. A futura seleção deve ler o relógio e os marcos originais.

Proposta simples: por local, escolher uma variante entre manhã, tarde e noite usando `game_hour`; por cena/semana, declarar o dia narrativo e ocasião já definidos pelo roteiro. Limites propostos, sujeitos à revisão das cenas: manhã 06:00–11:59; tarde 12:00–17:59; noite 18:00–05:59. Isso é regra de apresentação, não cálculo de nascer/pôr do sol. O céu e as janelas de cada cena devem concordar com o horário exibido. Interiores sem janela mantêm luz artificial consistente; não precisam de três pinturas se só a luz ambiente muda.

A seleção de roupa é determinística por identidade + dia narrativo + ocasião; clima só participa quando houver clima explícito na cena. Uma pessoa não muda de roupa ao trocar de pose, conversar de novo ou abrir/fechar tela. No mesmo dia e ocasião mantém a roupa; em outro dia pode alternar base/adicional. Retornar ao save ou rollback restaura a mesma combinação. Não usar sorteio, relógio do computador ou preferência global para isso. Não presumir que uma semana inteira seja o mesmo dia.

Chuva é uma condição separada da hora: pode haver chuva de manhã ou à tarde. Quando uma cena pedir chuva, usar edição do mesmo ambiente com chuva apenas do lado de fora, reflexos e menor luz pelas janelas; preservar sala, objetos, alvos e perspectiva. Dentro de sala não caem gotas, não há poças arbitrárias e o NPC não precisa ficar vestido para chuva durante toda a conversa. Casaco de chuva não é obrigatório para cumprir o conjunto adicional de cada NPC; é uma variante opcional de ocasião.

Limitações atuais a corrigir somente em implementação aprovada: `im_poi_bg` seleciona por `bg_semana`, não pela hora atual. O escurecimento do mapa se baseia no início planejado da intermissão ≥18h, não na passagem efetiva das 18h. Alguns POIs usam fundos genéricos: terraço possui arte noturna mesmo em semanas que começam de tarde; praça usa exterior de empresa; orla e Aterro usam trânsito. O plano é resolver esses casos por local e horário preservando agendas, sem anunciar que iluminação sincronizada já existe.

Cada família deve partir de **uma base aprovada** e receber edições de iluminação, não três gerações independentes. Comparar janelas, portas, mesas, tomadas e objetos em sobreposição antes de aceitar variantes. Quando não existir variante, conservar uma base coerente e registrar a lacuna; não aplicar um filtro azul e chamar isso de cenário noturno pronto.

## Objetos, minijogos, transporte e caixa de fala

Objetos do doador são candidatos a porte separado com alfa real. Definir ponto de apoio e escala por ambiente; nenhum objeto interativo pode permanecer pintado no fundo e ser duplicado por cima. Se a base tem o laptop ou caderno pintado, limpar somente aquela região em edição aprovada ou escolher um suporte vazio. Texto, pistas, campos, estados e respostas ficam no motor, não em letras rasterizadas geradas.

O hover/foco proposto mantém o padrão do doador: brilho discreto imediato, sem pulsação contínua. `scene_object` usa `BrightnessMatrix(0.18)` e `focus_mask`; tratar 0,18 como ponto de partida, ajustável por contraste real. Mouse e teclado recebem o mesmo sinal, rótulo e ação; lista equivalente continua disponível. Objetos decorativos não recebem falso convite de clique. Notebook/laptop original continua abrindo a função original; celular continua levando a contatos/chat originais. Uma prancheta pode abrir uma evidência existente, sem criar um inventário paralelo.

As telas de agenda do laboratório, montagem de app Trocado e fila de chamados são referências de instrumentos utilizáveis: campos e resultados reais, voltar/revisar, testes e feedback escrito. Devem ser anexadas às cenas correspondentes das rotas preservadas e retornar ao ponto correto; não substituir as rotas por três cartões de casos. Saúde mantém cadastro, histórico, escalas e ByeByeFumo; Startup mantém Trocado; Corporativo mantém legado SGC/Farol, perfis e trilha. Importar layout sem trazer relógio, save, contatos e campanha paralelos do doador.

O transporte original já possui marcador andando, seis imagens próprias, som, zoom lento de 3%, relógio animado e opção de pular; transições desligadas usam cartão textual. A melhoria é tornar cada meio reconhecível, não reimplementar a viagem. Preservar `im_trajeto_telas`, minutos cobrados uma única vez, retorno para casa sem cobrança e clique/Enter/Espaço para pular.

| Meio original | Melhoria visual proposta, depois de aprovada | Feedback que deve continuar legível |
|---|---|---|
| Ônibus | Pequena oscilação controlada da camada externa/janela, cenário passando se houver camada separada | Destino, minutos e hora antes/depois; sem tremor no texto |
| Metrô | Deslizamento externo pela janela e luz de passagem muito discreta | Distinguir metrô de ônibus sem depender de som |
| Calçada/campus | Pequeno deslocamento de câmera ou parallax, sem balanço que dificulte leitura | Caminhada/caminho e destino; mapa permanece geograficamente igual |
| Elevador | Indicador de andar renderizado no motor e breve abertura/fechamento se a arte permitir | Andares de origem/destino corretos; custo interno permanece zero quando assim definido |
| Escada | Progressão curta de câmera no lance existente, mantendo escada do casarão | Nome do local e chegada no andar; sem fabricar minutos adicionais |

Respeitar preferência de movimento/transições e alternativa sem animação. Não gerar vídeos para resolver movimentos simples de camadas; as imagens existentes são a primeira escolha. Variantes noturnas precisam manter interior/veículo e trajeto; ônibus com sol poente não representa qualquer hora da noite.

Para a fala, conservar IDs `window`, `who`, `what`, histórico e comportamento Ren'Py. A moldura do doador pode inspirar acabamento, mas não definir uma altura fixa que corte o nome. Medir largura/altura do texto e padding, permitir crescimento/quebra controlada no nome e manter a fala abaixo. Aceitar Dra. Nathalia, Dra. Michelle, Colega de República, Rosângela e nome longo digitado pelo jogador nas fontes normal/maior; não encolher automaticamente para esconder problema. A mochila continua à esquerda e relógio à direita, fora de rostos e controles. A imagem decorativa não contém nomes nem falas.

## Prompts e referências de produção futura

Usar `image_gen` integrado, uma chamada por asset/variante; não usar CLI/API/SDK runner sem pedido explícito. Cada saída final aprovada deve ir para o projeto com nome novo, prompt e referências registrados. Nada é sobrescrito na auditoria. Guardar intermediários de revisão no X: e limpar rejeitados/folhas de contato ao terminar.

Prompt mestre de roupa (classe `identity-preserve`):

```text
Asset type: sprite adicional para a visual novel Requirements Whisperer.
Input images: imagem 1 = corpo inteiro original do ID [ID]; imagem 2 = retrato
original da mesma pessoa; imagem 3 = outra pose original, só para identidade.
Primary request: produzir a mesma pessoa, trocando somente o figurino por
[conjunto aprovado na tabela], para [dia/ocasião da cena original].
Style: manter exatamente o desenho 2D, contorno, sombreamento e proporções
das referências originais; não usar aparência de outro NPC.
Composition: mesmo ângulo, pose, escala relativa, baseline e margens do corpo
original; corpo inteiro, cabeça/mãos/calçados completos; fundo transparente.
Constraints: conservar rosto, pele, olhos, cabelo, idade aparente, óculos e
traços individuais. Preservar peças necessárias ao trabalho/segurança.
Roupa adicional deve mudar peças e corte, não apenas recolorir.
Avoid: mudança de pessoa, rosto refeito, corpo alongado, mãos extras, texto,
assinatura, sombra de chão opaca, chuva dentro de sala.
```

Após aprovar o primeiro corpo, cada expressão restante recebe também essa roupa aprovada como referência e altera somente a pose/expressão necessária. Conferir novamente rosto e roupa; a aprovação de uma expressão não aprova o lote inteiro.

Prompt mestre de interior (classe `illustration-story` ou `precise-object-edit`, conforme seja novo subambiente ou edição):

```text
Asset type: fundo 16:9 para subambiente [nome], dentro de [lugar e andar].
Input images: imagem 1 = exterior/pin original do prédio; imagem 2 = interior
original adjacente; imagem 3 = doador [arquivo], só como referência de função.
Primary request: [novo subambiente aprovado], plausível neste edifício.
Style: ilustração 2D dos cenários originais; contornos finos, materiais suaves,
luz e paleta compatíveis com [referência original].
Composition: [câmera/horizonte aprovados]; reservar faixa inferior para fala;
manter apoios vazios em [coordenadas definidas na composição] para objetos
interativos separados; espaço para personagens sem cobrir pistas.
Architecture: conservar esquadrias, materiais, pé-direito e vista coerentes
com [lugar/bairro/andar]. Não copiar a planta de um prédio diferente.
Constraints: sem pessoas novas, HUD, texto legível, logos inventados ou
objetos interativos já pintados sobre os apoios reservados.
```

Prompt de variante (`lighting-weather`):

```text
Input: única base aprovada de [local]. Mudar somente iluminação para [hora]
e [clima explicitamente declarado]. Conservar exatamente câmera, arquitetura,
móveis, janelas, portas, apoios, sombras de contato e coordenadas dos objetos.
Luz pelas janelas compatível com [hora]; chuva somente no exterior quando
solicitada; interior seco. Não mover/adicionar pessoas ou objetos, não criar
texto. Manter o espaço reservado à fala e às interações.
```

Objetos (`background-extraction`/`precise-object-edit`): partir dos quatro PNGs do doador; preservar alfa, traço e perspectiva, remover apenas artefatos verificados; exigir recorte completo, sem texto/estado fixo na tela do telefone/laptop. Não gerar de novo um objeto já aproveitável só para aumentar o lote.

## Lotes, volume e controle de custo

Estimativa de trabalho, não cotação monetária. O custo por chamada do `image_gen` integrado não foi informado pela ferramenta; não atribuir preço API de outro modelo a esse uso. Antes da primeira geração, registrar custo/limite disponível do ambiente e um teto aprovado por lote. Se for necessário orçar em reais/dólares, consultar a tabela oficial vigente para o caminho efetivamente escolhido e estimar entradas de imagem + saídas + revisões; não prometer total fixo agora.

| Lote | Entrega candidata | Chamadas mínimas previstas | Liberação |
|---|---|---:|---|
| A0 — seleção | Matriz por arquivo, hash, uso original/doador, comparação e geometria | 0 | Antes de gerar; confirmar cenas que usam os quatro interiores |
| A1 — piloto | Roupa adicional de Emily, Tainá e Valéria, cada uma a partir de sua própria referência | 3 | Revisão lado a lado das três identidades; nenhuma substituição das roupas atuais |
| A2 — elenco | Primeiro corpo adicional dos outros 20 NPCs | 20 | Aprovação nominal de cada linha; rejeitado não conta como cobertura |
| A3 — expressões | 42 poses restantes das 23 roupas já aprovadas | 42 | Mesma roupa/identidade em todas as expressões; aliases contabilizados separadamente |
| A4 — interiores | Até 4 bases coerentes: laboratório, sala de vidro, posto na central e sala de estudo | 4 | Só gerar as que tiverem integração narrativa aprovada; reaproveitamento aprovado reduz esse número |
| A5 — iluminação | Até 2 variantes por nova base (manhã/tarde/noite totalizando 3) | 8 | Geometria igual e horário correto; sem multiplicar climas não previstos |
| A6 — objetos/frame | Aproveitar quatro objetos; rever moldura em layout real | 0 inicialmente | Só gastar em correção de arte confirmada; nomes/textos no motor |
| A7 — transporte | Até 1 variante de luz para cada uma das 6 bases existentes, se necessária | 6 | Preservar veículo/local e seleção pela hora; animação de camadas não exige gerar imagens |

Teto estimado desta cesta: **83 saídas candidatas**, antes de revisões. Reservar até 17 tentativas adicionais (aproximadamente 20%), com teto de **100 chamadas** para esta cesta; interromper e revisar referência/prompt ao falhar duas vezes na mesma identidade/geometria. Não consumir a reserva inteira automaticamente. Com retratos adicionais, acrescentar 23; os seis apoios sem arte e oficina são escopos opcionais separados. Não misturar esses acréscimos na promessa de 23 roupas.

O maior custo é consistência das poses: 65/83 saídas. Reduzir primeiro esse risco com três pilotos e referências aprovadas; não economizar gerando um rosto genérico para vários NPCs. Para orçamento financeiro futuro: `total = soma(custo real por chamada + entradas)`, limitado por lote, com revisões registradas. Reuso dos quatro objetos, dos 23 retratos e das seis bases de transporte pode custar zero chamadas de geração; integração e QA continuam sendo trabalho.

## Critérios de aceitação e ordem de implementação futura

1. **Preservação verificável:** comparar contra `d6b9403` os 12 IDs/posições, 3 rotas, agendas, horários, custos, locais fechados, amizade, contatos, chat, inventário, intro e retornos. Nenhuma fase do doador vira entrada principal substituta. Implementação entra em pequenos portes reversíveis, com saves antigos preservados.
2. **Cobertura nominal:** 23/23 identidades têm uma roupa extra aprovada; as roupas atuais continuam disponíveis. Conferência lado a lado por rosto/cabelo/pele/proporção e conjunto real. Manifesto distingue arquivo, alias, pose, retrato e roupa. Os seis sem arte continuam explicitamente sem arte até lote próprio aprovado.
3. **Continuidade contextual:** mesmo dia/ocasião mantém roupa; mudança declarada de dia pode mudar conjunto; sem mudança ao abrir inventário. Hora, céu, luz de janela e clima concordam. Salvar/carregar/rollback recuperam a mesma escolha. Regras de clima não são presumidas a partir de horário.
4. **Interiores coerentes:** fachada e ambiente podem pertencer ao mesmo prédio/andar. Cada base e variantes têm mesma câmera e apoios; verificar sobreposição. Escala sem distorção e recorte que não esconda pistas, cabeça ou calçados. Fundos 16:9 novos usam dimensões reais na integração.
5. **Interação:** objeto separado sem duplicata no fundo, hover/foco discreto e equivalente em teclado/lista. Mesma ação e retorno com qualquer método. Texto funcional vem do estado real; falhar/revisar não cria evidência falsa nem apaga a primeira tentativa original.
6. **Fala e HUD:** nome inteiro, inclusive nome longo do jogador; caixa normal/maior com acentos, sem corte e sem encobrir ações. Mochila à esquerda, relógio à direita; celular/contatos/chat continuam acessíveis. Capturas reais futuras, não apenas inspeção do PNG da moldura.
7. **Viagem:** seis meios reconhecíveis, nomes/tempo/chegada escritos, áudio opcional, pulo imediato e movimento reduzido. Minutos cobrados uma vez, volta para casa sem cobrança, relógio animado sem mudar a regra de estado.
8. **Verificação proporcional:** conferir assets/paths/dimensões/alfa e conflitos de aliases estaticamente; depois, somente quando autorizado a implementar, executar lint e testes pertinentes no SDK do projeto e revisar capturas de intro/mapa/interiores/poses/atividades em fonte normal/maior. Esta auditoria não executou esses passos de runtime.

A primeira implementação deve provar um percurso curto na rota original: entrar num lugar existente, ver um objeto separado, abrir uma atividade apropriada, voltar ao ponto original, salvar/carregar e conferir relógio/roupa/agendas. Só depois ampliar para os demais locais e rotas. O lote visual pode ser aprovado em partes; cada parte aceita precisa registrar arquivo final, prompt, referências, identidade/local, hora/clima, uso e resultado da revisão.
