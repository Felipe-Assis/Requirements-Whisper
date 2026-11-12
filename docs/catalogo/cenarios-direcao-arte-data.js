window.RW_BG_REVIEW = {
  "date": "2026-11-12",
  "scope": "99 caminhos na galeria de entregas; 164 fundos no inventário amplo, 67 famílias e 33 propostas extras originais. Arquivos não equivalem a fichas integralmente aceitas.",
  "priorityLabels": {
    "P0": "decisão de identidade e função",
    "P1": "próxima produção visual",
    "P2": "refinamento e variantes",
    "P3": "acervo, sem geração prioritária"
  },
  "references": [
    {
      "id": "transicao_calcada",
      "title": "Calçada: planos e identidade local",
      "path": "game/images/bg/transicao_calcada.png",
      "quality": "A árvore próxima, o percurso, os pedestres e o morro formam planos. Sombra das folhas acompanha a luz e diferencia reboco, pedra e tronco."
    },
    {
      "id": "transicao_campus",
      "title": "Campus: circulação reconhecível",
      "path": "game/images/bg/transicao_campus.png",
      "quality": "Portões, guarita, bicicletas e estudantes explicam a chegada. Concreto, metal e paisagem azul mantêm materiais e profundidade distintos."
    },
    {
      "id": "transicao_elevador",
      "title": "Hall: vidro, metal e reflexos",
      "path": "game/images/bg/transicao_elevador.png",
      "quality": "Aço com reflexo direcional, transparência das janelas, piso polido e cabine quente têm respostas diferentes à luz. Porteiro e catracas têm função."
    },
    {
      "id": "transicao_escada",
      "title": "Escada: calor com origem",
      "path": "game/images/bg/transicao_escada.png",
      "quality": "A janela explica incidência e sombras. Madeira gasta, corrimão, reboco e azulejo continuam distintos, embora a luz seja quente."
    },
    {
      "id": "academia_manha",
      "title": "Academia de manhã: materiais e passagem",
      "path": "game/images/favores/bg/academia_recepcao_manha.png",
      "quality": "Balcão fosco, tampo suave, bebedouro metálico e piso com reflexo amplo. A abertura revela o estúdio e mantém caminho de circulação."
    },
    {
      "id": "academia_tarde",
      "title": "Academia à tarde: mesma arquitetura",
      "path": "game/images/favores/bg/academia_recepcao_tarde.png",
      "quality": "Sol mais presente sem apagar verde e azul. Geometria e pontos de ação permanecem compatíveis com a manhã."
    },
    {
      "id": "galeria",
      "title": "Galeria: lugar específico",
      "path": "game/images/favores/bg/galeria_corredor_tarde.png",
      "quality": "Vidro da cobertura, estrutura verde, azulejos e vitrines compõem uma galeria local, com abertura real para a rua."
    },
    {
      "id": "coworking",
      "title": "Coworking: profundidade e trabalho",
      "path": "game/images/bg/startup_coworking_tarde.png",
      "quality": "Mesas em diagonal, divisória, tijolo, cadeiras e pessoas ao fundo constroem uso e profundidade. Os gráficos genéricos nas telas ainda precisam de revisão localizada."
    }
  ],
  "scenes": [
    {
      "priority": "P0",
      "status": "Em revisão por feedback do usuário · não aprovado",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente",
        "tela",
        "compartilhado"
      ],
      "fileLabel": "Antes · original preservado",
      "problems": [
        "Mesa da Saúde no 3º andar do prédio da equipe e baia corporativa no 12º andar da Torre Vértice apontam para escritorio_interior_tarde.",
        "Computadores repetem gráficos genéricos; a sala não identifica por si só ByeByeFumo ou SGC."
      ],
      "proposals": [
        "Saúde: cinco fundos refinados, sem trabalhadores/dashboards fixos; tarde diurna em vez de pôr do sol universal.",
        "Compasso: quatro fundos novos de andar alto, baias e carpete próprios da Torre; aliases já em remapeamento."
      ],
      "preserve": [
        "Geometria familiar de Saúde, originais e hashes; festa remove uma cadeira para acomodar o carrinho.",
        "República é a mesma residência entre rotas e conserva reuso legítimo; outra rota não exige outro prédio."
      ],
      "screen": [
        "Saúde: artefatos ByeByeFumo/requisitos/testes conforme etapa. Corporativo: SGC/chamado/fila/auditoria, sem inventar resultado.",
        "Luz emitida localizada e proporcional à luz ambiente; não usar um monitor como banho azul geral."
      ],
      "runtime": "Snapshot atual: game/story/act1_descoberta/scene_2_escritorio.rpy:14; game/story/act1_descoberta/scene_2_escritorio.rpy:26; game/story/act2_levantamento/scene_5_preparacao_entrevista.rpy:35. Declaração não prova alcance ou QA; matriz conserva o rastreio.",
      "dependencies": "S1/C1/C3 integradas e capturadas; C1 já tem overlay SGC no novo monitor. Restam aceite final, todas as falas e conteúdo contextual por etapa; QA parcial em integracao-localidades.md. Feedback posterior: A festa está sem pessoas e sem conteúdo nas telas. Rever presença e conteúdo de telas por evento, preservando personagens e continuidade com CGs. Owner ctx_c50e343fe49c.",
      "id": "escritorio-compartilhado",
      "title": "Escritórios: Saúde/Polo e Compasso/Torre",
      "path": "docs/arte/producao-cenarios-2026-11-12/_deprecated/escritorios-originais/escritorio_interior_tarde.png",
      "reference": "game/images/bg/transicao_elevador.png",
      "summary": "Diagnóstico histórico: a mesma sala representava dois endereços. Entrega de 12/11 refina Saúde preservando sua câmera e cria arquitetura própria para Compasso; separação por localidade, não uma imagem por rota. Estado de 12/11: entrega parcial; a matriz de cobertura discrimina o que falta.",
      "activePath": "game/images/bg/escritorio_interior_tarde.png",
      "after": "game/images/bg/escritorio_interior_tarde.png"
    },
    {
      "priority": "P0",
      "status": "Parcial · substituir",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente",
        "compartilhado"
      ],
      "fileLabel": "Original preservado · diagnóstico de 11/11",
      "problems": [
        "A chegada Saúde e a chegada corporativa usam empresa_exterior_manha.",
        "A fachada de aproximadamente cinco pavimentos não sustenta a Torre Vértice e seu 12º andar descrito no roteiro."
      ],
      "proposals": [
        "Criar exterior próprio para o destino que não corresponde à fachada; manter identidade entre ícone do mapa, entrada e circulação interna.",
        "Planejar manhã/tarde/noite conforme uso real, preservando acesso e entorno."
      ],
      "preserve": [
        "Sprites de mapa predio_projeto e torre_vertice: são arquivos e silhuetas diferentes, não duplicatas.",
        "Rotas, âncoras do mapa e transporte até que a proposta seja aprovada."
      ],
      "screen": [
        "Não há motivo para acrescentar letreiro ou painel inventado para compensar incompatibilidade de arquitetura."
      ],
      "runtime": "Snapshot atual: game/story/interiores/cenarios_novos.rpy:2; game/story/interiores/cenarios_novos.rpy:3; game/story/interiores/cenarios_novos.rpy:5. Declaração não prova alcance ou QA; matriz conserva o rastreio.",
      "dependencies": "Primeira onda tem amostras; repetir continuidade mapa→fachada→andar no checkout final, sem generalizar QA anterior.",
      "id": "fachada-compartilhada",
      "title": "Fachadas Saúde e Corporativo: chegada incompatível com o mapa",
      "path": "docs/arte/producao-cenarios-2026-11-12/_deprecated/fachadas-originais/empresa_exterior_manha.png",
      "reference": "game/images/bg/transicao_campus.png",
      "summary": "Os ícones do mapa são distintos, mas a chegada narrativa aos dois prédios mostra a mesma fachada baixa. Estado de 12/11: entrega parcial; a matriz de cobertura discrimina o que falta.",
      "activePath": "game/images/bg/empresa_exterior_manha.png"
    },
    {
      "priority": "P0",
      "status": "Parcial · manter",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente"
      ],
      "fileLabel": "Arquivo atual · não substituído",
      "problems": [
        "O POI ambulatorio reúne descrições de funções diferentes sob um único fundo.",
        "Estantes, livros e plantas comunicam estudo; não bastam para explicar cadastro, espera e atendimento."
      ],
      "proposals": [
        "Manter duas mesas para validação/apresentação do produto e entrevistas de equipe.",
        "Planejar recepção e sala de atendimento como expansão condicionada às cenas, com circulação e privacidade próprias."
      ],
      "preserve": [
        "Piloto claro atual, geometria e S6 recém-ajustada como conjunto de referência; não repetir a crítica à antiga madeira como se fosse o arquivo atual.",
        "Notebook, prancheta e documentos interativos em camadas separadas."
      ],
      "screen": [
        "Telas e documentos precisam acompanhar cadastro/validação/produto conforme o uso; não acrescentar equipamento clínico por decoração."
      ],
      "runtime": "Snapshot atual: game/story/act2_levantamento/scene_6_entrevista_stakeholders.rpy:7; game/story/act5_implementacao/scene_21_avaliacao_final.rpy:50; game/story/intermissoes/saude/mentoria_encontros.rpy:91. Declaração não prova alcance ou QA; matriz conserva o rastreio.",
      "dependencies": "Preservar validação/S6; revalidar restauração, privacidade e oclusão dos sprites após integração final, sem acesso clínico às outras rotas.",
      "id": "saude-validacao",
      "title": "Saúde: preservar a oficina, separar recepção e atendimento",
      "path": "game/images/evolucao/interiores/saude_consultorio_dia.png",
      "reference": "game/images/favores/bg/academia_recepcao_manha.png",
      "summary": "A base clara atual tem duas mesas úteis ao trabalho de equipe. Recepção e atendimento exigem funções próprias, não uma troca automática de toda a rota. Estado de 12/11: entrega parcial; a matriz de cobertura discrimina o que falta."
    },
    {
      "priority": "P1",
      "status": "Em revisão por feedback do usuário · não aprovado",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente"
      ],
      "fileLabel": "Antes · original preservado",
      "problems": [
        "Armários, geladeira e parede recebem acabamento azul/cinza semelhante; metal, esmalte e fórmica se separam pouco.",
        "Estante inteiramente vazia e superfícies sem uso fazem a cozinha parecer recém-instalada."
      ],
      "proposals": [
        "Diferenciar materiais, sombras de contato e brilho com poucos objetos permanentes coerentes.",
        "Tornar distinguíveis prateleira compartilhada, apoio da mesa e passagem até a pia; manter comida privada identificada pelo roteiro."
      ],
      "preserve": [
        "Janela, geladeira, pia, bancada, estante e corredor central.",
        "Alimentos, bilhete, tigela e contribuições em estados/camadas separados."
      ],
      "screen": [
        "A cor cinza-azulada já está no PNG diurno; o alias diurno não aplica matriz. A noite tem tratamento específico a avaliar separadamente."
      ],
      "runtime": "Snapshot atual: game/story/act1_descoberta/scene_4_retorno_casa.rpy:57; game/story/rota_corporativo/co_03_casa_sem1.rpy:21; game/story/rota_startup/st_03_casa_sem1.rpy:59. Declaração não prova alcance ou QA; matriz conserva o rastreio.",
      "dependencies": "Alias noturno amplo ainda usa tarde com matriz no snapshot; ligar noite real, conferir panela/bilhete/tigela e mesa extensível, sem comida fixa nem corredor bloqueado. Feedback posterior: A cozinha da República ainda parece vazia. Rever sinais de uso e composição; conservar identidade da mesma residência e estados de objetos. Owner ctx_5f233e1f0587.",
      "id": "cozinha-republica",
      "title": "República: cozinha habitada e passagem utilizável",
      "path": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-cozinha-cinema/republica_cozinha_tarde.png",
      "reference": "game/images/favores/bg/galeria_corredor_tarde.png",
      "summary": "A cozinha tem fontes de luz plausíveis, porém materiais e sinais de uso compartilhado ainda são pouco distintos. Estado de 12/11: entrega parcial; a matriz de cobertura discrimina o que falta.",
      "activePath": "game/images/favores/bg/republica_cozinha_tarde.png",
      "after": "game/images/favores/bg/republica_cozinha_tarde.png"
    },
    {
      "priority": "P2",
      "status": "Em revisão por feedback do usuário · não aprovado",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente",
        "tela"
      ],
      "fileLabel": "Antes · original preservado",
      "problems": [
        "Comparação com cine_sala_escura revela plafons, arandelas e luminosidade das poltronas quase iguais; muda sobretudo a tela.",
        "Tela branca é área disponível para conteúdo variável; sozinha não prova falta de filme no roteiro."
      ],
      "proposals": [
        "Manter luz de acolhimento/preparação suficiente e dar à tela o estado apropriado.",
        "Planejar o conjunto de estados antes de produzir variantes; mudar fontes, não só a cor do painel."
      ],
      "preserve": [
        "Sala, fileiras, moldura, corredores e saídas entre variantes.",
        "Materiais vinho/madeira e público discreto quando houver sessão."
      ],
      "screen": [
        "O filme autorizado tem portão, toalha, banca de frutas e ônibus; imagens/créditos precisam respeitar cópia e modalidade.",
        "Tela projetando deve contribuir para superfícies próximas de modo proporcional. Não pintar filme longo ou sucesso não confirmado."
      ],
      "runtime": "Snapshot atual: game/story/favores/06_cineclube.rpy:1; game/logic/favores_mundo.rpy:193; game/logic/favores_mundo.rpy:194. Declaração não prova alcance ou QA; matriz conserva o rastreio.",
      "dependencies": "Selecionar acesa antes/depois; retirar tint noturno externo de sala sem janela, rever presença/poses; roda não é fileira de cinema. Amostra cinema2/cine_quadro_portao_maior.png: coordenador aprovou encaixe dentro da moldura, sem aceite global; texto de abertura no fluxo alternativo encaminhado para correção. Maré de Estrelas será sessão opcional em revisita/outro dia, não abertura antes da missão; preservar Portão/Quando a rua acorda e aguardar entrega final dos três quadros. Feedback posterior: O cinema precisa de variante com público. Produzir/revisar variante de público coerente com o estado da sessão; não fixar presença em todos os usos. Owner ctx_c50e343fe49c.",
      "id": "cinema-aceso",
      "title": "Cineclube: entrada e preparação com luz de sala",
      "path": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-cozinha-cinema/cine_sala_acesa.png",
      "reference": "game/images/bg/transicao_elevador.png",
      "summary": "A sala tem materiais e fileiras plausíveis; falta diferenciar melhor preparação, exibição e conversa. Estado de 12/11: entrega parcial; a matriz de cobertura discrimina o que falta.",
      "activePath": "game/images/favores/bg/cine_sala_acesa.png",
      "after": "game/images/favores/bg/cine_sala_acesa.png"
    },
    {
      "priority": "P2",
      "status": "Em revisão por feedback do usuário · não aprovado",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente",
        "tela"
      ],
      "fileLabel": "Antes · original preservado",
      "problems": [
        "A tela está preta, mas plafons e arandelas continuam fortes e as poltronas quase não mudam."
      ],
      "proposals": [
        "Distinguir espera/fim de filme e projeção em curso.",
        "Diminuir iluminação de sala durante projeção, manter balizamento e relacionar luz da tela ao conteúdo autorizado."
      ],
      "preserve": [
        "Geometria e percurso das mesmas fileiras, moldura e corredores."
      ],
      "screen": [
        "Preto é válido na espera ou fim; projeção pede conteúdo pertinente ao estágio do filme.",
        "Não prometer reflexos ou projeção dinâmica já implementados: a técnica de composição precisa de prova futura."
      ],
      "runtime": "Snapshot atual: game/story/favores/06_cineclube.rpy:9; game/story/favores/06_cineclube.rpy:41; game/logic/favores_mundo.rpy:193. Declaração não prova alcance ou QA; matriz conserva o rastreio.",
      "dependencies": "Ligar base projeção ao filme autorizado portão→toalha→frutas→ônibus, encaixar quadrilátero/letterbox e trocar luz no fim; cabine ainda usa auditório, não existe câmera própria entregue. Amostra cinema2/cine_quadro_portao_maior.png: coordenador aprovou encaixe dentro da moldura, sem aceite global; texto de abertura no fluxo alternativo encaminhado para correção. Maré de Estrelas será sessão opcional em revisita/outro dia, não abertura antes da missão; preservar Portão/Quando a rua acorda e aguardar entrega final dos três quadros. Feedback posterior: O cinema precisa de variante com público. Produzir/revisar variante de público coerente com o estado da sessão; não fixar presença em todos os usos. Owner ctx_c50e343fe49c.",
      "id": "cinema-escuro",
      "title": "Cineclube: tela preta não basta para encenar projeção",
      "path": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-cozinha-cinema/cine_sala_escura.png",
      "reference": "game/images/favores/bg/cine_sala_acesa.png",
      "summary": "Este arquivo existente deve ser comparado por estado de uso, não tratado como uma versão final nova da sala acesa. Estado de 12/11: entrega parcial; a matriz de cobertura discrimina o que falta.",
      "activePath": "game/images/favores/bg/cine_sala_escura.png",
      "after": "game/images/favores/bg/cine_sala_escura.png"
    },
    {
      "priority": "P3",
      "status": "Legado triado · legado",
      "intervention": "Sem geração prioritária",
      "kinds": [
        "ambiente",
        "tela",
        "legado"
      ],
      "fileLabel": "Arquivo citado · legado, não é a festa ativa",
      "problems": [
        "Véu esverdeado/cinza, grão uniforme e faixa inglesa estão pintados neste PNG.",
        "Os trabalhadores continuam voltados a gráficos repetitivos, sem ação coletiva de festa."
      ],
      "proposals": [
        "Retirar da fila de geração até existir uso aprovado.",
        "Aplicar lições de materiais/luz apenas ao equivalente ativo que ainda necessitar de revisão."
      ],
      "preserve": [
        "Histórico e distinção de caminhos: não renomear nem criar alias silencioso."
      ],
      "screen": [
        "A festa ativa já tem acabamento mais definido e faixa sem texto; revisar suas telas por conteúdo, não recolorir o legado."
      ],
      "runtime": "Snapshot atual: nenhum consumidor exato encontrado. Declaração não prova alcance ou QA; matriz conserva o rastreio.",
      "dependencies": "Sem consumidor exato encontrado; conservar acervo, reabrir somente se uso aparecer. Festa ativa tratada em ficha separada.",
      "id": "festa-legado",
      "title": "Escritório de festa citado: arquivo legado",
      "path": "game/images/_deprecated/bg/escritorio_festa.png",
      "activePath": "game/images/bg/escritorio_interior_festa.png",
      "reference": "game/images/bg/startup_coworking_tarde.png",
      "summary": "Serve ao diagnóstico de acabamento; regenerá-lo não corrigiria a festa que o roteiro atual chama."
    },
    {
      "priority": "P3",
      "status": "Legado triado · legado",
      "intervention": "Sem geração prioritária",
      "kinds": [
        "ambiente",
        "legado"
      ],
      "fileLabel": "Arquivo citado · legado, não é o trânsito ativo",
      "problems": [
        "Céu, vidro, lataria e vegetação têm acabamento e contraste próximos; o ônibus perde materialidade.",
        "O letreiro e a dominante estão pintados no arquivo, não são prova de filtro global."
      ],
      "proposals": [
        "Não produzir revisão deste caminho inativo por comparação automática.",
        "Ao avaliar ativos, separar vidro/lataria/borracha e contato com asfalto sem transformar a via em espelho."
      ],
      "preserve": [
        "Referência local e histórico; não apagar o arquivo só pelo rastreio estático."
      ],
      "screen": [
        "Letreiro de destino é conteúdo local existente, não licença para inventar logotipos ou geografia."
      ],
      "runtime": "Snapshot atual: nenhum consumidor exato encontrado. Declaração não prova alcance ou QA; matriz conserva o rastreio.",
      "dependencies": "Sem consumidor exato encontrado; não apagar nem confundir com manhã/tarde/noite ativos.",
      "id": "transito-legado",
      "title": "Trânsito dia citado: legado separado das variantes ativas",
      "path": "game/images/_deprecated/bg/transito_dia.png",
      "activePath": "game/images/bg/transito_manha.png",
      "reference": "game/images/bg/transicao_calcada.png",
      "summary": "O ônibus esmaecido pertence ao acervo; as transições atuais usam manhã, tarde e noite em outros PNGs."
    },
    {
      "priority": "P0",
      "status": "Em revisão por feedback do usuário · não aprovado",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente",
        "tela",
        "compartilhado"
      ],
      "fileLabel": "Antes · original preservado",
      "problems": [
        "Saúde e Corporativo usam o mesmo escritorio_interior_festa, apesar de serem prédios diferentes.",
        "O PNG ativo já remove a faixa inglesa do legado, mas conserva gráficos genéricos nas estações."
      ],
      "proposals": [
        "Derivar a festa da família de escritório de cada rota após fechar identidade e geometria.",
        "Definir preparação ou celebração em curso para orientar atenção e atividade dos figurantes."
      ],
      "preserve": [
        "Bolo, cartões, circulação e apoios narrativos; não mudar aniversariante nem atribuir crédito ao jogador por decoração.",
        "Acabamento já mais definido e bandeirolas sem texto; não transportar o véu do legado para o diagnóstico do ativo."
      ],
      "screen": [
        "Monitores não precisam mostrar todos o mesmo gráfico de sucesso. Telas focais usam artefato da etapa; outras podem estar em descanso."
      ],
      "runtime": "Snapshot atual: game/story/act4_arquitetura/scene_15_aniversario_surpresa.rpy:73; game/story/act4_arquitetura/scene_15_aniversario_surpresa.rpy:83; game/story/rota_corporativo/co_14_comemoracao.rpy:51. Declaração não prova alcance ou QA; matriz conserva o rastreio.",
      "dependencies": "S4/C2 integradas e capturadas. Aniversário Saúde e 25 anos Compasso preservados; captura não certifica toda a campanha nem solução do chamado. Feedback posterior: A festa está sem pessoas e sem conteúdo nas telas. Rever presença e conteúdo de telas por evento, preservando personagens e continuidade com CGs. Owner ctx_c50e343fe49c.",
      "id": "festa-ativa",
      "title": "Festa ativa: mesma base nas duas rotas",
      "path": "docs/arte/producao-cenarios-2026-11-12/_deprecated/escritorios-originais/escritorio_interior_festa.png",
      "reference": "game/images/bg/startup_coworking_tarde.png",
      "summary": "Esta é a festa chamada pelos roteiros, com acabamento mais definido que o legado citado. A prioridade é decidir a que prédio pertence. Estado de 12/11: entrega parcial; a matriz de cobertura discrimina o que falta.",
      "activePath": "game/images/bg/escritorio_interior_festa.png",
      "after": "game/images/bg/escritorio_interior_festa.png"
    },
    {
      "priority": "P2",
      "status": "Em revisão por feedback do usuário · não aprovado",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente"
      ],
      "fileLabel": "Antes · original preservado",
      "problems": [
        "Aterro e ponto ainda podem herdar trânsito como imagem de local, embora uma transição de via não descreva todos esses destinos.",
        "Uma variante de horário não deve ser avaliada pelo véu do arquivo legado."
      ],
      "proposals": [
        "Conferir os três PNGs ativos com seus usos antes de selecionar refinamento.",
        "Distinguir viagem, parada e permanência no Aterro; novo fundo só após escolher o uso que precisa dele."
      ],
      "preserve": [
        "Traçado do percurso, tipo/escala dos veículos e recorte que mantém destino e rodas legíveis."
      ],
      "screen": [
        "Faróis acesos de dia são plausíveis; emissão e reflexo devem ser proporcionais ao horário.",
        "Nenhum letreiro ou placa nova deve criar endereço ou linha sem fonte narrativa."
      ],
      "runtime": "Snapshot atual: game/story/act1_descoberta/scene_4_retorno_casa.rpy:8; game/story/act2_levantamento/scene_5_preparacao_entrevista.rpy:25; game/story/act2_levantamento/scene_9_retorno_casa_sem2.rpy:10. Declaração não prova alcance ou QA; matriz conserva o rastreio.",
      "dependencies": "Trânsito ativo refinado e família própria Aterro dia/tarde/noite entregue para POI existente. Remapeamento, exceção semanal antiga, corte e horários precisam de QA; Aterro é parque, não abrigo nem nova missão, manhã não produzida sem consumidor confirmado. Feedback posterior: O letreiro do ônibus está ilegível. Identificar o enquadramento/consumidor exato e revisar legibilidade do letreiro; não presumir revisão de todas as variantes já entregue. Owner ctx_9a56a628d0ef.",
      "id": "transito-ativo",
      "title": "Trânsito ativo: horário e lugar de destino",
      "path": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-transito/transito_manha.png",
      "reference": "game/images/bg/transicao_calcada.png",
      "summary": "Manhã, tarde e noite são arquivos diferentes do legado transito_dia. O plano precisa resolver tanto horário quanto adequação do lugar. Estado de 12/11: entrega parcial; a matriz de cobertura discrimina o que falta.",
      "activePath": "game/images/bg/transito_manha.png",
      "after": "game/images/bg/transito_manha.png"
    },
    {
      "priority": "P2",
      "status": "Em revisão por feedback do usuário · não aprovado",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente",
        "tela"
      ],
      "fileLabel": "Antes · original preservado",
      "problems": [
        "Pizza/barras e círculos aparecem em notebooks e aparelhos sem distinguir entrevista, descoberta, implementação e lançamento."
      ],
      "proposals": [
        "Selecionar um monitor focal por cena; usar Kanban, interface de gastos ou snapshot entregue quando o texto pedir.",
        "Manter abstração em telas muito pequenas/oblíquas e abrir o artefato legível já existente."
      ],
      "preserve": [
        "Casarão adaptado, tijolo, janelas, mesa coletiva, divisória de vidro e zonas de sprites.",
        "Três horários do coworking e conexão com a escada; não copiar o hall corporativo da referência."
      ],
      "screen": [
        "st_quadro_kanban.png acompanha descoberta/entrega; st_painel_metricas.png e prévias do produto têm usos específicos no lançamento.",
        "Dia pede emissão discreta; noite pode ter contraste maior, mantendo luz localizada. Não inventar resultado positivo."
      ],
      "runtime": "Snapshot atual: game/story/intermissoes/startup/s01.rpy:11; game/story/intermissoes/startup/s02.rpy:8; game/story/intermissoes/startup/s03.rpy:8. Declaração não prova alcance ou QA; matriz conserva o rastreio.",
      "dependencies": "Três bases sem dashboards entregues; quad inclinado preservado e artefato legível na UI conforme decisão do integrador. Camadas por etapa, seleção diurna até15h e estado 1.0/quarta seguem com ctx_23a0fb0ed56e; QA pendente. U1/U5 inspecionadas pelo produtor, mantidas sem edição. Feedback posterior: As telas do coworking estão vazias. Rever conteúdo visível nas telas por etapa; consulta em UI não encerra este feedback espacial. Owner ctx_9a56a628d0ef.",
      "id": "coworking-telas",
      "title": "GranaGo: preservar o coworking, corrigir o conteúdo",
      "path": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-coworking-telas/startup_coworking_tarde.png",
      "reference": "game/images/bg/transicao_elevador.png",
      "summary": "Arquitetura, profundidade e materiais são referência boa escolhida pelo usuário. As telas pedem uma intervenção localizada e orientada pela etapa.",
      "after": "game/images/bg/startup_coworking_tarde.png",
      "activePath": "game/images/bg/startup_coworking_tarde.png"
    },
    {
      "priority": "P2",
      "status": "Parcial · manter",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente",
        "tela",
        "compartilhado"
      ],
      "fileLabel": "Antes · original preservado",
      "problems": [
        "Uma sala reaproveitada pode perder identidade de prédio; gráfico genérico não substitui arquitetura ou material de entrevista."
      ],
      "proposals": [
        "Mapear cada uso antes de decidir quais rotas precisam de sala própria.",
        "Conservar a apresentação em plano legível, usando futuro conteúdo no quadro só se a superfície e perspectiva forem adequadas."
      ],
      "preserve": [
        "Mesa, assentos, pontos de visão e passagem; superfície do quadro/projetor quando necessária."
      ],
      "screen": [
        "Corporativo co13 tem co_farol_arquitetura.png: SGC/JSF/Oracle → API → Compasso. Não trocar por barras genéricas.",
        "Reunião Startup e entrevista têm pauta própria; conteúdo não é uma tela única persistente."
      ],
      "runtime": "Snapshot atual: game/story/act1_descoberta/scene_3_reuniao_inicial.rpy:4; game/story/intermissoes/saude/s01.rpy:24; game/story/intermissoes/saude/s02.rpy:55. Declaração não prova alcance ou QA; matriz conserva o rastreio.",
      "dependencies": "U2 integrada e capturada; celular de costas preservado. Caixa ampliada cobre parte das mãos/objetos inferiores. Pauta contextual, poses sentadas, reflexos e máscaras não ficam certificados por esse teste.",
      "id": "reuniao-compartilhada",
      "title": "Sala de reunião: conteúdo e identidade por contexto",
      "path": "docs/arte/producao-cenarios-2026-11-12/_deprecated/polo-refinos-originais/sala_reunioes_tarde.png",
      "reference": "game/images/bg/startup_coworking_tarde.png",
      "summary": "Sala compartilhada tem usos legítimos diferentes. O contexto Startup não significa que U2 ocorre automaticamente na sala de vidro. Estado de 12/11: entrega parcial; a matriz de cobertura discrimina o que falta.",
      "after": "game/images/bg/sala_reunioes_tarde.png",
      "activePath": "game/images/bg/sala_reunioes_tarde.png"
    },
    {
      "priority": "P2",
      "status": "Em revisão por feedback do usuário · não aprovado",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente",
        "compartilhado"
      ],
      "fileLabel": "Antes · original preservado",
      "problems": [
        "Armários, pia e aparelhos de copa representam também mesa de café público por alias.",
        "Pintar elemento exclusivo de um endereço nesta base compartilhada faria esse elemento aparecer nos demais."
      ],
      "proposals": [
        "Selecionar primeiro qual uso merece base própria; preservar cafés de equipe que já cabem nesta copa.",
        "Se o café público ganhar arquitetura própria, planejar janela, mesa e conteúdo narrativo mantendo ligação com o mapa."
      ],
      "preserve": [
        "Posições de apoio dos objetos, janela e variantes de horário nos usos que continuarem nesta base.",
        "Interações de água e empréstimo conforme suas permissões atuais."
      ],
      "screen": [
        "Sem necessidade de TV ou cardápio inventado para tornar a copa detalhada. Conteúdo do lugar pode ficar em camada específica quando houver uso."
      ],
      "runtime": "Snapshot atual: game/story/act2_levantamento/scene_8_cafe_informal.rpy:5; game/story/act5_implementacao/scene_20_deploy_final.rpy:85; game/story/favores/09_foto_joice.rpy:15. Declaração não prova alcance ou QA; matriz conserva o rastreio.",
      "dependencies": "J2 dia/noite integrada, seletor sem matriz e restauração de fundo documentados. Caixa ampliada cobre parte das mãos/objetos inferiores; fotografias e composição de todos os cafés continuam sem aceite global. Feedback posterior: A copa empresa_cafe tem dois micro-ondas, quadro vazio e falta de xícaras. Rever equipamentos, quadro e xícaras; comparar com a versão entregue e validar apoios/estados. Owner ctx_5f233e1f0587.",
      "id": "cafe-compartilhado",
      "title": "Cafés: mesmo PNG, endereços diferentes",
      "path": "docs/arte/producao-cenarios-2026-11-12/_deprecated/polo-refinos-originais/empresa_cafe_tarde.png",
      "reference": "game/images/favores/bg/galeria_corredor_tarde.png",
      "summary": "O arquivo parece uma copa e é reutilizado em vários prédios e no café da esquina. Isso é um limite de identidade dos lugares, não defeito exclusivo de J2_cafe. Estado de 12/11: entrega parcial; a matriz de cobertura discrimina o que falta.",
      "after": "game/images/bg/empresa_cafe_tarde.png",
      "activePath": "game/images/bg/empresa_cafe_tarde.png"
    },
    {
      "priority": "P2",
      "status": "Parcial · refinar",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente"
      ],
      "fileLabel": "Original preservado · diagnóstico de 11/11",
      "problems": [
        "Não há manhã/noite próprias nesta fachada no inventário; isso é lacuna de variante, não prova de acabamento insuficiente."
      ],
      "proposals": [
        "Produzir variante apenas quando a chegada/saída em outro horário exigir; manter estrutura e entorno.",
        "Distinguir entrada pública e acesso clínico: uma fachada nova não abre consultórios para outras rotas."
      ],
      "preserve": [
        "Reflexos de céu/árvores, entrada, escada, veículo e marcos do entorno.",
        "Identidade institucional sem transformar o destino em torre corporativa."
      ],
      "screen": [
        "Sinalização futura deve vir da nomenclatura do lugar; não inventar marcas para preencher parede."
      ],
      "runtime": "Snapshot atual: game/story/interiores/cidade_aberta.rpy:1; game/logic/cenarios_novos.rpy:146; game/data/backgrounds.rpy:21. Declaração não prova alcance ou QA; matriz conserva o rastreio.",
      "dependencies": "Confirmar continuidade dos três períodos e acessos no checkout final; fachada não concede acesso clínico. QA disponível é amostral da primeira onda.",
      "id": "instituto-fachada",
      "title": "Instituto: fachada existente e horários futuros",
      "path": "docs/arte/producao-cenarios-2026-11-12/_deprecated/fachadas-originais/fachada_instituto_tarde.png",
      "reference": "game/images/bg/transicao_campus.png",
      "summary": "Entrada, paisagismo, vidro e figuras dão escala institucional. Só a variante tarde está declarada nesta família. Estado de 12/11: entrega parcial; a matriz de cobertura discrimina o que falta.",
      "activePath": "game/images/bg/fachada_instituto_tarde.png"
    },
    {
      "priority": "P2",
      "status": "Parcial · manter",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente"
      ],
      "fileLabel": "Arquivo atual · não substituído",
      "problems": [
        "Objetos pessoais separados podem ser confundidos com a térmica e livro já pintados.",
        "Converter a sala atual em biblioteca/laboratório apagaria a função e o enquadramento do grupo existente."
      ],
      "proposals": [
        "Manter a sala; refinar luz e uso apenas em variantes justificadas pelo horário.",
        "Planejar laboratório e biblioteca como expansões próprias, com ligação e atividade escolhidas."
      ],
      "preserve": [
        "Geometria, quadro, mesa e apoios de exploração; arquitetura do campus.",
        "Bases dia/noite existentes e encontros atuais."
      ],
      "screen": [
        "Mural/material de estudo deve seguir a atividade. Não acrescentar computadores em toda mesa para simular laboratório."
      ],
      "runtime": "Snapshot atual: game/logic/cenarios_novos.rpy:60; game/logic/cenarios_novos.rpy:61; game/logic/cenarios_novos.rpy:104. Declaração não prova alcance ou QA; matriz conserva o rastreio.",
      "dependencies": "Notebook e sprites no piso têm ajuste/amostra anterior; não há pose sentada/máscara completa entregue. Revalidar objetos pessoais vs pintados, contatos com mesa, todas as composições e J5_campus em fonte maior.",
      "id": "campus-estudo",
      "title": "Faculdade: sala de estudo atual com função própria",
      "path": "game/images/evolucao/campus/campus_mesa.png",
      "reference": "game/images/bg/transicao_campus.png",
      "summary": "Mesa, quadro, livros, mochila e jardim já formam uma sala de estudo reconhecível. Ela não é uma biblioteca ou laboratório ainda ausente."
    },
    {
      "priority": "P3",
      "status": "Legado triado · legado",
      "intervention": "Sem geração prioritária",
      "kinds": [
        "ambiente",
        "tela",
        "legado"
      ],
      "fileLabel": "Arquivo da amostra · sem uso estático confirmado",
      "problems": [
        "Terminais e painel repetem barras e pizza sem representar trabalho de atendimento.",
        "Não foi encontrada referência estática à base manhã/tarde desta família."
      ],
      "proposals": [
        "Manter no acervo enquanto não houver uso selecionado.",
        "Aplicar o diagnóstico de conteúdo somente aos terminais ativos identificados, sem duplicar o mesmo chamado em todos."
      ],
      "preserve": [
        "Rastreio e arquivo histórico; ausência de referência não autoriza exclusão.",
        "População funcional como referência de escala/atividade, sem impor pessoas fixas a toda central."
      ],
      "screen": [
        "No ativo corporativo, SGC legado e oficina Farol já têm artefatos/estados próprios. A base antiga de gráficos não é o sistema real."
      ],
      "runtime": "Snapshot atual: nenhum consumidor exato encontrado. Declaração não prova alcance ou QA; matriz conserva o rastreio.",
      "dependencies": "Sem consumidor exato encontrado; não renomear para Compasso nem apagar por inferência.",
      "id": "central-legado",
      "title": "Central de atendimento citada na amostra: acervo",
      "path": "game/images/_deprecated/bg/central_atendimento_tarde.png",
      "reference": "game/images/bg/transicao_elevador.png",
      "summary": "Baias, equipe e headsets são funcionais, mas este PNG não foi encontrado nos usos atuais. Sua crítica não deve virar alteração da base corporativa ativa."
    },
    {
      "priority": "P2",
      "status": "Parcial · refinar",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente"
      ],
      "fileLabel": "Antes · original preservado",
      "problems": [
        "Um foyer em abertura de sessão pede uso diferente de espaço fechado ou visita acompanhada.",
        "Moldura vazia pode ser suporte para cartaz variável; não comprova ausência de programação."
      ],
      "proposals": [
        "Planejar estados de abertura/atendimento apenas se o roteiro exigir; reservar cartaz correto da modalidade.",
        "Usar Celina por sprite quando ela atender; não pintar uma segunda atendente fixa."
      ],
      "preserve": [
        "Porta da sala, bilheteria, moldura e caminho de entrada.",
        "Resposta distinta de granilite, madeira e vidro canelado."
      ],
      "screen": [
        "Cartaz não anuncia longa não recebida. Programa, duração e autorização precisam acompanhar a escolha do cineclube."
      ],
      "runtime": "Snapshot atual: game/logic/favores_mundo.rpy:290; game/data/favores_mundo.rpy:10; game/data/favores_mundo.rpy:55. Declaração não prova alcance ou QA; matriz conserva o rastreio.",
      "dependencies": "Foyer diurno refinado e noite real entregues; cartaz contextual e envelope no balcão ainda exigem camada/apoio. Celina por presença, porta e teclado, crop e fonte maior pendentes com ctx_23a0fb0ed56e/integrador.",
      "id": "cinema-foyer",
      "title": "Cineclube: bilheteria, cartaz e estado de acolhimento",
      "path": "docs/arte/producao-cenarios-2026-11-12/_deprecated/foyer-atelie-pontes-originais/cine_foyer_tarde.png",
      "reference": "game/images/favores/bg/galeria_corredor_tarde.png",
      "summary": "Granilite, vidro canelado e madeira já distinguem o foyer. Bilheteria fechada e moldura vazia precisam corresponder ao momento, não ser preenchidas genericamente.",
      "after": "game/images/favores/bg/cine_foyer_tarde.png",
      "activePath": "game/images/favores/bg/cine_foyer_tarde.png"
    },
    {
      "priority": "P2",
      "status": "Parcial · refinar",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente"
      ],
      "fileLabel": "Antes · original preservado",
      "problems": [
        "Tecidos podem se diferenciar mais por peso/transparência e contato das rodinhas/cadeira.",
        "Revelar máquina ou peça que depende da etapa anteciparia informação."
      ],
      "proposals": [
        "Melhorar dobras e materiais com contenção, mantendo bancada e circulação.",
        "Usar ferramentas e peças condicionais em suas camadas, conforme o favor."
      ],
      "preserve": [
        "Telhado, estrutura, vizinhança visível, espelho e geometria de mesas/araras.",
        "Escala da peça e continuidade com o salão da mostra."
      ],
      "screen": [
        "Espelho reflete o próprio lugar, sem inventar corpo do protagonista ou outro ambiente. Não precisa de tela eletrônica nova."
      ],
      "runtime": "Snapshot atual: game/logic/favores_mundo.rpy:275; game/data/favores_mundo.rpy:17; game/data/favores_mundo.rpy:62. Declaração não prova alcance ou QA; matriz conserva o rastreio.",
      "dependencies": "Ateliê diurno refinado e noite real entregues; peça/cadeira/retalho/carretel dependem do estado e de apoio/oclusão. Espelho não cria reflexos dinâmicos; J3 permanece no salão, outra sala. Camadas em implementação e QA pendente.",
      "id": "mercado-atelie",
      "title": "Mercado: ateliê com materiais e peça em estado correto",
      "path": "docs/arte/producao-cenarios-2026-11-12/_deprecated/foyer-atelie-pontes-originais/mercado_atelie_tarde.png",
      "reference": "game/images/favores/bg/galeria_corredor_tarde.png",
      "summary": "Estrutura verde, araras, espelho e relação com o salão já dão identidade própria; o refinamento pode ser localizado.",
      "after": "game/images/favores/bg/mercado_atelie_tarde.png",
      "activePath": "game/images/favores/bg/mercado_atelie_tarde.png"
    },
    {
      "priority": "P2",
      "status": "Parcial · refinar",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente"
      ],
      "fileLabel": "Antes · original preservado",
      "problems": [
        "Ferramenta pode receber material distinto do tampo; sinais de produção devem corresponder à sessão, não ser permanentes."
      ],
      "proposals": [
        "Preparar estado de materiais de montagem de caderno quando a reserva estiver ativa.",
        "Separar bancada, ferramenta, cestos e materiais por acabamento, preservando a legibilidade da ação."
      ],
      "preserve": [
        "Porta, janela, bancada e espaço frontal para sprite.",
        "Aline aparece conforme presença; não pintá-la como elemento fixo."
      ],
      "screen": [
        "Não é necessário monitor para representar oficina manual. Materiais, reserva e permissão comunicam o uso."
      ],
      "runtime": "Snapshot atual: game/data/favores_mundo.rpy:22; game/data/favores_mundo.rpy:66; game/data/favores_mundo.rpy:163. Declaração não prova alcance ou QA; matriz conserva o rastreio.",
      "dependencies": "Pontes dia refinado e noite real entregues; bancada/varal livres não representam caderno concluído. Materiais condicionais, ferramenta, reserva/chave e presença de Aline continuam com camadas em implementação; montagem sentada exige pose/oclusão e QA.",
      "id": "pontes-fazer",
      "title": "Pontes: sala de fazer durante a sessão",
      "path": "docs/arte/producao-cenarios-2026-11-12/_deprecated/foyer-atelie-pontes-originais/pontes_sala_fazer.png",
      "reference": "game/images/favores/bg/academia_recepcao_manha.png",
      "summary": "Turquesa, cerâmica, teto e bancada dão identidade. A sala precisa revelar atividade quando ocupada sem perder estado vazio.",
      "after": "game/images/favores/bg/pontes_sala_fazer.png",
      "activePath": "game/images/favores/bg/pontes_sala_fazer.png"
    },
    {
      "priority": "P3",
      "status": "Parcial · substituir",
      "intervention": "Definir uso antes de produzir",
      "kinds": [
        "ambiente",
        "novo"
      ],
      "fileLabel": "Conexão atual · orla/calçadão, não é praia nova",
      "problems": [
        "Não há fundo atual ao nível da areia neste inventário.",
        "Roupa de praia de Joice não desloca automaticamente o encontro escrito na praça."
      ],
      "proposals": [
        "Escolher cena candidata: altinha na areia já citada no Corporativo ou outro uso aprovado.",
        "Definir ida/volta pela orla ou Aterro, horário e atividade; depois produzir dia/fim de tarde, com noite/chuva só se necessários."
      ],
      "preserve": [
        "Orla e J2_orla existentes, calçadão e encontro atual de Joice.",
        "Geografia da baía e escala do horizonte sem criar novo bairro por decoração."
      ],
      "screen": [
        "Areia seca fosca; areia molhada com reflexo fragmentado; espuma e linha d’água com planos. Sem brilho plástico geral."
      ],
      "runtime": "Snapshot atual: game/logic/cenarios_novos.rpy:65; game/logic/cenarios_novos.rpy:68; game/logic/cenarios_novos.rpy:113. Declaração não prova alcance ou QA; matriz conserva o rastreio.",
      "dependencies": "Areia da orla mantém visita opcional da primeira onda. Novo Aterro é outra localidade: faixa de areia estreita com mureta, sem bola/atores ou partida detalhada. Altinha exige máscara/escala/poses ou relato; não cria passeio Joice nem interação automaticamente.",
      "id": "praia-proposta",
      "title": "Proposta: praia na areia, preservando a orla atual",
      "path": "game/images/favores/bg/orla_tarde.png",
      "reference": "game/images/bg/transicao_calcada.png",
      "summary": "A orla existente mostra mureta, banco e baía. O ponto de vista com areia seria um novo sublocal deliberado. Estado de 12/11: entrega parcial; a matriz de cobertura discrimina o que falta."
    },
    {
      "priority": "P3",
      "status": "Parcial · substituir",
      "intervention": "Definir uso antes de produzir",
      "kinds": [
        "ambiente",
        "novo"
      ],
      "fileLabel": "Sala de estudo atual · laboratório não produzido",
      "problems": [
        "Aula existente não prova que já ocorra num laboratório.",
        "Adicionar PCs à sala do grupo por decoração apagaria a função do ambiente atual."
      ],
      "proposals": [
        "Escolher prática, participantes, posição da professora e superfície de demonstração.",
        "Definir ligação campus/circulação/lab; dia e noite somente para janelas reais de uso, preservando bancadas e telas."
      ],
      "preserve": [
        "Identidade arquitetônica do campus e sala de estudo existente.",
        "Agenda, gates e progressão de aulas atuais até uma integração explícita."
      ],
      "screen": [
        "Código, wireframe ou teste conforme exercício; artefato legível separado e emissão localizada.",
        "Evitar gráficos genéricos iguais em cada PC e terminal com tarefa já concluída antes da escolha."
      ],
      "runtime": "Snapshot atual: game/story/interiores/cenarios_novos.rpy:90; game/story/interiores/cenarios_novos.rpy:91; game/story/interiores/cenarios_novos.rpy:92. Declaração não prova alcance ou QA; matriz conserva o rastreio.",
      "dependencies": "Aula alternativa/revisão integradas; telas de exercício/aplicação devem seguir estado real, sem certificar produto; QA final e combinações de atores não cobertos integralmente.",
      "id": "laboratorio-proposto",
      "title": "Proposta: laboratório de informática universitário",
      "path": "game/images/evolucao/campus/campus_mesa.png",
      "reference": "game/images/bg/transicao_campus.png",
      "summary": "Não foi encontrado alias/PNG próprio de laboratório. A expansão precisa de uma aula ou atividade escolhida, antes da imagem. Estado de 12/11: entrega parcial; a matriz de cobertura discrimina o que falta."
    },
    {
      "priority": "P3",
      "status": "Parcial · substituir",
      "intervention": "Definir uso antes de produzir",
      "kinds": [
        "ambiente",
        "novo"
      ],
      "fileLabel": "Sala de estudo atual · biblioteca não produzida",
      "problems": [
        "Histórias e encontros usam sala existente; não há família própria de biblioteca.",
        "Outra mesa de coworking não diferencia consulta ao acervo e conversa em grupo."
      ],
      "proposals": [
        "Escolher uso escrito: consulta, preparação de apresentação ou estudo acompanhado.",
        "Planejar entrada, estantes, mesa de consulta e área de grupo; horários e reserva só quando fizerem sentido."
      ],
      "preserve": [
        "Sala campus_sala, aulas e encontros existentes; não migrar estados por renomeação.",
        "Geometria e identidade universitária de circulação."
      ],
      "screen": [
        "Acervo pode ter classificação visual sem texto inventado. Catálogo de consulta, se necessário, deve ter função definida.",
        "Luz de leitura e exterior coerentes por horário; não uma tela azul em cada mesa."
      ],
      "runtime": "Snapshot atual: game/story/favores/02_prova.rpy:56; game/story/favores/02_prova.rpy:57; game/story/interiores/cenarios_novos.rpy:28. Declaração não prova alcance ou QA; matriz conserva o rastreio.",
      "dependencies": "Consulta/revisita/convite integrados em recorte; companhia é narrada sem pose sentada nova. Pendentes QA final de objetos, fonte maior e slots avançados fora do recorte.",
      "id": "biblioteca-proposta",
      "title": "Proposta: biblioteca e estudo em grupo com usos distintos",
      "path": "game/images/evolucao/campus/campus_mesa.png",
      "reference": "game/images/favores/bg/galeria_corredor_tarde.png",
      "summary": "Biblioteca das Palmeiras ficou fora da produção atual. Não é um cenário perdido a restaurar. Estado de 12/11: entrega parcial; a matriz de cobertura discrimina o que falta."
    },
    {
      "priority": "P3",
      "status": "Parcial · substituir",
      "intervention": "Definir uso antes de produzir",
      "kinds": [
        "ambiente",
        "novo"
      ],
      "fileLabel": "Sprite de mapa atual · não é um fundo de fachada",
      "problems": [
        "Sprite de lugar e cenário de diálogo cumprem funções diferentes; ampliar o ícone não cria automaticamente exterior navegável."
      ],
      "proposals": [
        "Se uma chegada pedir fachada, manter casarão amarelo, café térreo e acesso ao segundo andar.",
        "Planejar exterior por família: Torre primeiro; equipe e Instituto conforme usos; demais fachadas somente com cena selecionada."
      ],
      "preserve": [
        "Silhueta e identidade do mapa, escada, coworking e terraço noturno.",
        "Acesso e entorno coerentes entre manhã/tarde/noite; não reproduzir arquitetura da Torre."
      ],
      "screen": [
        "Iluminação muda com fontes locais/céu; não usar azul global sobre o sol para resolver todas as noites."
      ],
      "runtime": "Snapshot atual: game/story/interiores/cenarios_novos.rpy:2; game/story/interiores/cenarios_novos.rpy:3; game/story/interiores/cenarios_novos.rpy:5. Declaração não prova alcance ou QA; matriz conserva o rastreio.",
      "dependencies": "Fachada 3períodos entregue e chamada; manter custo único/acesso correto, revalidar continuidade com escada/interior após novos cafés e reuniões.",
      "id": "casarao-fachada-proposta",
      "title": "Proposta: fachada do casarão GranaGo e variantes externas",
      "path": "game/images/mapa/lugares/casarao.png",
      "reference": "game/images/bg/transicao_escada.png",
      "summary": "O casarão tem sprite, coworking em três horários, escada e terraço. Não há fachada narrativa própria declarada. Estado de 12/11: entrega parcial; a matriz de cobertura discrimina o que falta."
    },
    {
      "id": "onibus-ancora",
      "title": "Ônibus: auditar o desenho antes de derivar horários",
      "priority": "P1",
      "status": "Em revisão por feedback do usuário · não aprovado",
      "intervention": "Revisão de âncora antes das variantes",
      "kinds": [
        "ambiente"
      ],
      "fileLabel": "Original preservado · diagnóstico de 11/11",
      "path": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-transicoes/transicao_onibus.png",
      "reference": "game/images/bg/transicao_elevador.png",
      "summary": "Reaproveitar a câmera interna e a função de viagem não significa aprovar os pixels atuais. A âncora pode precisar de novo desenho, além das futuras variantes. Estado de 12/11: entrega parcial; a matriz de cobertura discrimina o que falta.",
      "problems": [
        "O tratamento quente, a granulação, a suavidade do vidro/exterior e o rodapé esfumado precisam ser comparados ao padrão escolhido para o projeto.",
        "A orla visível não cabe automaticamente em todo deslocamento. Criar dia/noite sem revisar a âncora repetiria eventuais limitações de acabamento e geografia."
      ],
      "proposals": [
        "Auditar desenho, perspectiva, materiais, luz, sombra de contato, reflexos, detalhe e legibilidade; decidir se a base passa ou precisa ser refeita.",
        "Se houver nova base, aprovar câmera, materiais e acabamento antes de derivar dia/noite. Preservar a imagem original como referência/proveniência."
      ],
      "preserve": [
        "Função de viagem, câmera do corredor, coerência de bancos/barras e circulação quando passarem pela revisão.",
        "Originais, bytes e histórico; a decisão de redesenho não está executada nesta página."
      ],
      "screen": [
        "Tecido, plástico, metal e vidro devem ter respostas distintas. Emissão/reflexo não é banho laranja ou azul global.",
        "Vista exterior neutra ou geografia escolhida pelo trecho; não anunciar uma linha fictícia ou que toda viagem passa pela praia."
      ],
      "runtime": "Snapshot atual: game/story/rota_corporativo/co_01_chegada.rpy:16; game/story/rota_startup/st_01_chegada.rpy:14; game/logic/cenarios_novos.rpy:127. Declaração não prova alcance ou QA; matriz conserva o rastreio.",
      "dependencies": "Âncora e variantes entregues, duas amostras root aprovadas no lote transições; rever crop/chegada e teste relógio real: captura19h antiga não prova avanço20min. Luminárias entre variantes não são igualdade pixel a pixel. Feedback posterior: O letreiro do ônibus está ilegível. Identificar o enquadramento/consumidor exato e revisar legibilidade do letreiro; não presumir revisão de todas as variantes já entregue. Owner ctx_9a56a628d0ef.",
      "activePath": "game/images/bg/transicao_onibus.png"
    }
  ],
  "sources": [
    "docs/design/auditoria-cenarios-parecer-visual-2026-11-11.md",
    "docs/design/auditoria-cenarios-mapeamento-2026-11-11.md",
    "docs/design/auditoria-cenarios-mapeamento-2026-11-11.json",
    "docs/design/novos-cenarios-integracao-rotas.md",
    "docs/validacao/auditoria-versao-transicoes-2026-11-11.md",
    "docs/validacao/auditoria-composicao-cenas-2026-11-11.md",
    "docs/design/novos-cenarios-composicao-interacao.md"
  ],
  "updated": "2026-11-12T03:00:13.104Z",
  "assets": {
    "game/images/bg/transicao_calcada.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "e5205f5f9d9d23eeb457db9dc37061e7890702381c4ebc4b5e58dc45d2eedeaa"
    },
    "game/images/bg/transicao_campus.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "9754346fc89d5c3da94af417552fcdd0a30b86d20541e225a2d014624900de71"
    },
    "game/images/bg/transicao_elevador.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "9db96a467cc5adeb5a4178b339815797a81b463fa9fb37e1a30bf58d617a79d7"
    },
    "game/images/bg/transicao_escada.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "b833e103e4866ef26b610a86b0699d70e765a8736efe2c1ecd7a860d876ea442"
    },
    "game/images/favores/bg/academia_recepcao_manha.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "6a9fbeda832beb407892e6cd95b5f6ca46351f8ea13b047d6769806cd289bd22"
    },
    "game/images/favores/bg/academia_recepcao_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "cee0bd69846cd6d892b3f071056d5a0bd3ca873be31ea2ceb2700b6a89bd33e2"
    },
    "game/images/favores/bg/galeria_corredor_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "c171effe99f53464e8040cece55d7e8505738c441fabb1b3e878bd0c007740d9"
    },
    "game/images/bg/startup_coworking_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "33f5dae65a210f49d54f5a4fe91dc7a6b41ab1308dabb525d125e24121a49db7"
    },
    "game/images/bg/escritorio_interior_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "455e6ff626d51e1ea989da3b3015463d0afdbca1b6e0e4be43e549979e3e5a12"
    },
    "game/images/bg/empresa_exterior_manha.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "9b764897741e450067ad4891b05a077d9eec44dd6937bdaaaa9c36085f9020aa"
    },
    "game/images/evolucao/interiores/saude_consultorio_dia.png": {
      "width": 1672,
      "height": 941,
      "sha256": "6b7ad2081c28f9728c77963541c195e82fafe8cbd2301e0ece7bd786e9c6e425"
    },
    "game/images/favores/bg/republica_cozinha_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "ec14b45a6a10d37ffc6856cdaa290983faa7f2a3405b7575a871c08b4f31a81f"
    },
    "game/images/favores/bg/cine_sala_acesa.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "4986cd708d3e877b3f383e958d203069de1b7f1d9506e76ab70ed01ed490ee74"
    },
    "game/images/favores/bg/cine_sala_escura.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "16036c627d3b763159eca5bbbe83d5f2b568e51a15dc5e2d95b32da0c1a90f0a"
    },
    "game/images/_deprecated/bg/escritorio_festa.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "8e7b9dbaac2db034e76bf6ed95e5009a9561b6fcc06741925b427ff6cc61f999"
    },
    "game/images/bg/escritorio_interior_festa.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "00642315c4d9a4e645e22bf95cb300032025aa3a24d9d34fa1745f14fd77d2ae"
    },
    "game/images/_deprecated/bg/transito_dia.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "9c224df48815c01dfc37fff85dd1e8debbc7c1551d89bf6fc0c88e9b4819a635"
    },
    "game/images/bg/transito_manha.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "209079a5847ca72deab92e0229904d1a1952e7c4933cd9f4ef0f59fa9641e691"
    },
    "game/images/bg/sala_reunioes_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "44f1ee2307c314ea648c7f6dea5f445facdbd45fc19e90585cb60026d407fc86"
    },
    "game/images/bg/empresa_cafe_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "6082704123977ea9671009dbda3c84228361b8f72237995209dddebbe980dce1"
    },
    "game/images/bg/fachada_instituto_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "51cb2540676d25606adfe6e6f90f90339ab3e7c046bee34ee76f0d04771248cb"
    },
    "game/images/evolucao/campus/campus_mesa.png": {
      "width": 1672,
      "height": 941,
      "sha256": "a7b67b597395edecf0678c8be2fa7e8e7c5515a2d8e8042c297c1d722d27cd25"
    },
    "game/images/_deprecated/bg/central_atendimento_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "6d4fdbbf3130931786ab9da7afebc16b7fdc2df149c60d1f02432aeccbe191f5"
    },
    "game/images/favores/bg/cine_foyer_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "05c98e1cc4f284f2b53641d2c4d5f397324501055713956749ba0549832b4f8d"
    },
    "game/images/favores/bg/mercado_atelie_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "a51573f314f1f27c5e4d4992d2c26ee93b2781512cd4ec9ab8ef15b298621e53"
    },
    "game/images/favores/bg/pontes_sala_fazer.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "b1e904fb83a17649a6f78827537de50d53550a28220422b33e410ad03a6228c7"
    },
    "game/images/favores/bg/orla_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "c6edbf003ab0d19a60e8453ba7506a73829533a39779b3f055aa0cdae3c6cdfd"
    },
    "game/images/mapa/lugares/casarao.png": {
      "width": 330,
      "height": 269,
      "sha256": "5d64d091425e94e819d86aeb051634dca9ca277383554754efc7cb25f0627473"
    },
    "game/images/bg/transicao_onibus.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "ab56aa85240e967f4b062c1fd7c4f1fedc9779ade6e19af29ada07f394b104b9"
    },
    "game/images/bg/transicao_onibus_dia.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "d38b8d72f7f3b81ccee72ec234a2554145ebea6a7eec07aaf33106f03a7fbc7e"
    },
    "game/images/bg/transicao_onibus_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "633ff85bbe4853906908e5d17502a2bc564b444b3802af0a9434d52a83705985"
    },
    "game/images/bg/transicao_calcada_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "c95d2077e7f027cbc7e9bf52056f8a49791689581d6981945d7c9ad42b27e938"
    },
    "game/images/bg/transicao_campus_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "71fe0da10d91526fd43471c5f1d7bcfc8cea15ae2a3d539a78dd4d0526452b32"
    },
    "game/images/bg/transicao_elevador_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "81fe2c3784d4b05c35816a42787a0d5cfa8b9a0770628106f6661f39ae02506a"
    },
    "game/images/bg/transicao_escada_dia.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "1d99a3e46540ef6687634acaf9700e0c462031d53c8ea51dbe6bda465da6f961"
    },
    "game/images/bg/transicao_escada_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "98338ea48465b0c87da73f535d0ab45eeae158588e9602ab711d7380af56155d"
    },
    "game/images/bg/torre_vertice_exterior_manha.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "74ed253955cb2be338114223e72f472e83940c734add5370ed81e49531711d5b"
    },
    "game/images/bg/casarao_exterior_manha.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "7bbe5bf60b019d0b91452f5edaa8df8c17a03c878d664f3457bec0847ed446ba"
    },
    "game/images/bg/torre_vertice_exterior_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "991c07017d7f6886317be36f795b75246ec874973877d397cab3feb3a9c35c45"
    },
    "game/images/bg/torre_vertice_exterior_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "7907b69169c0ad199860e8203dba0fba76550c1acd7848af831a7ce81d66d767"
    },
    "game/images/bg/casarao_exterior_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "65616174990dcc5e467b2a9e680ff96df4ce46d9a61f6e514ef2822bdef81c21"
    },
    "game/images/bg/casarao_exterior_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "69a874d33f71f52bd85568147f0e2b5fb459008c184a7a30936bff3643236f64"
    },
    "game/images/bg/empresa_exterior_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "c595290645a43404672ee26aabc920a9563f7f68718f626e631c4eed16ce0ec6"
    },
    "game/images/bg/empresa_exterior_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "c09ff27db82dee7819a1cea80ace25c3f558001503b60db2e5fa13ecc01f2f9d"
    },
    "game/images/bg/fachada_instituto_manha.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "fb76b7bb8ba9771205dc8d0bd96d1236d6324c3bbbd4220b15ecf7c4222a1749"
    },
    "game/images/bg/fachada_instituto_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "8aa70067ee2af7ee7750bc303d62e6898a1092dfa9d27972a4cf0fa8f369e391"
    },
    "game/images/evolucao/campus/biblioteca_dia.png": {
      "width": 1672,
      "height": 941,
      "sha256": "bdedbb587780a0ceb3ce0a2b76e69c5d421befb288b25e2a69652647c882e1c4"
    },
    "game/images/evolucao/campus/biblioteca_noite.png": {
      "width": 1672,
      "height": 941,
      "sha256": "2963bf44c8da9025cb742eb5ffcde3c5a2142e6e0025a74fdd911c438a7d410b"
    },
    "game/images/evolucao/campus/laboratorio_noite.png": {
      "width": 1672,
      "height": 941,
      "sha256": "1016bcaf391bb942400ef2f67b65efe16e5a24c3808390f897c3540d1ae5303c"
    },
    "game/images/evolucao/campus/laboratorio_dia.png": {
      "width": 1672,
      "height": 941,
      "sha256": "151bc6e622db2789c8cb02235d6251b19a59bca2692002ece384e5d7e2e63ed1"
    },
    "game/images/evolucao/interiores/saude_recepcao_dia.png": {
      "width": 1672,
      "height": 941,
      "sha256": "b1c82823d0ba215cbf3d04873dfac9907ac3e51e97bda117844e2d153f8cb2c1"
    },
    "game/images/evolucao/interiores/saude_recepcao_noite.png": {
      "width": 1672,
      "height": 941,
      "sha256": "d4cac54491a67953768f6a7f111fe581d345d062b29393abe45e73cc05cbfd64"
    },
    "game/images/evolucao/interiores/saude_atendimento_dia.png": {
      "width": 1672,
      "height": 941,
      "sha256": "7908eb61e63dda2de712e7522a633f7e82eed137692c5cb5ca2527c76637acd2"
    },
    "game/images/evolucao/interiores/saude_atendimento_noite.png": {
      "width": 1672,
      "height": 941,
      "sha256": "40abd71c12ffe6fca73f5e5d49bd063b2635a1b3d9ec07e2945bc65df8720b73"
    },
    "game/images/evolucao/cidade/praia_areia_tarde.png": {
      "width": 1672,
      "height": 941,
      "sha256": "bc832ca42c626d955f22298988575beda524331c6776477b9a0e80cd419a9468"
    },
    "game/images/evolucao/cidade/praia_areia_manha.png": {
      "width": 1672,
      "height": 941,
      "sha256": "7a5e387a1eadc252f67363d2eeb51c006f2b14de24061b19619e39a078ba12e1"
    },
    "game/images/evolucao/cidade/praia_areia_noite.png": {
      "width": 1672,
      "height": 941,
      "sha256": "46449d8d7fed3e8317f836eb74d86485fa6101834b494eef57f3f1901bfe7713"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-transicoes/transicao_onibus.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "1867ca98b46a9a1512d7b3512ddf3b82432b9aed6538a7bffc33b3ec6a1dc6a8"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/fachadas-originais/empresa_exterior_manha.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "7424bfa7c2910096680c45087eff75b64d8238998045d05f34068968c95d6ad3"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/fachadas-originais/empresa_exterior_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "9fa2d3f6c2a809ef701402570cbbfe915f84f6bf3dae2829d44a9249537d2614"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/fachadas-originais/fachada_instituto_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "90472f245374fa66f08c66191403eca905584d6e8dcde1086bc83c784ab2303b"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-transito/transito_manha.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "169873ce7a7bdc8af7918f6fba285399365adea114e1be0ae8c242245f308c22"
    },
    "game/images/bg/transito_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "6e9431aca89d0412cb4f75fc2e8e44c1b9e1b55546e344fc77d221567b3cc7fc"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-transito/transito_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "e3d5f2e2523c91bcc827f7005212ebc1fab96ebed3f029b7415ab2efc0d9c1ec"
    },
    "game/images/bg/transito_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "55911a55d30c816f6f2aff16d86389bba95911f1a8c2b7fb048d9057ef808d79"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-transito/transito_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "64ea01b5890e76c8128abb906fd9829e55eac039cbebcc73fb7e0fca3d7f8b0a"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/escritorios-originais/escritorio_interior_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "fcbec3927ff2a5e8f77afa61910414a64d415a7e2c2bfd48a5dfe22049930e45"
    },
    "game/images/bg/compasso_escritorio_manha.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "727f3eaa1a250646798032e33dac99b0508dfece6bf1ffd2ed5d41b68389e464"
    },
    "game/images/bg/escritorio_interior_manha.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "6585145ffa36c7469e5e468614c1e42de92264e3d3768e106cd63a1f6becfd64"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/escritorios-originais/escritorio_interior_manha.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "f6e5e83ccd4dcaf6da06d0636071dbe3f7ce856f418372de96596fb60540da7e"
    },
    "game/images/bg/escritorio_interior_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "d2c5a42626f960a19d1678b773aa2ee59a068cd5c86348982f8834bda9df9839"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/escritorios-originais/escritorio_interior_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "3871134fcc9ad60b5e27f844be82b03d9ff2ad0ae2870bf9e15085275581df8d"
    },
    "game/images/bg/escritorio_interior_vazio.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "9202d1af74f62b8b685ec5c403432d35cacb920346327e8f7bfb51a8bc27b7a1"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/escritorios-originais/escritorio_interior_vazio.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "f1a175085cb334ed0e4336b8ae6207e5d2b60e454064bdd67dfcf7b70c1c0ebf"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/escritorios-originais/escritorio_interior_festa.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "8a59463d05ba5aaa64d7dc0c64626cd411eee7483f445cb0f20e053e65259983"
    },
    "game/images/bg/compasso_escritorio_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "3f35bf0e9d0a93ecbd3f2befc1f94c4916f7da2a1caa382de43b318117c16340"
    },
    "game/images/bg/compasso_escritorio_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "b6aa60e8da58d2d19f1d23cdf7ae0f84295052c1d1c3dcf1d7d0e80d170e4cee"
    },
    "game/images/bg/compasso_escritorio_festa.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "70c64ad8497e8778315e989027e53e6d642db4905fc77a3b574303b5ac8c692f"
    },
    "game/images/bg/casarao_reuniao_dia.png": {
      "width": 1672,
      "height": 941,
      "sha256": "93c01932d764568c46061bd5851fc4ef2c932a0bc8c68529acac29442c3d4fa5"
    },
    "game/images/bg/torre_reuniao_dia.png": {
      "width": 1672,
      "height": 941,
      "sha256": "b55c5e2f2d0dfb30de9341b433cc554dde3ea2286c39e23ee794eff398984188"
    },
    "game/images/bg/torre_cab_dia.png": {
      "width": 1672,
      "height": 941,
      "sha256": "a794d5771b1ce3fea6bcd23a63010982882f4b0833e3f20050b87b2fae90cf5c"
    },
    "game/images/bg/torre_cab_noite.png": {
      "width": 1672,
      "height": 941,
      "sha256": "40b75c57e7acfd3db08a3910b0ed0dd4ada3dd5368514d126b657d8d9f65b893"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-cozinha-cinema/republica_cozinha_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "7ed6a3837acf5178615c4c0693c9ab18a1605d9de1d8b489b45c9d01c5366140"
    },
    "game/images/bg/cafe_esquina_manha.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "a609f758e898083fbf2d4b857d66cc2c4990600404a08350901467769136025f"
    },
    "game/images/bg/cafe_esquina_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "f787fe23c3a57f7fd88096dd55e87abb6ca8464e2b6184a2eaa7cc468a9cfdcc"
    },
    "game/images/bg/cafe_esquina_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "4134bf5d25eac7bffe68928f589ad4d9239036a2d3b35a770e7a70707ef8deb1"
    },
    "game/images/bg/cafe_esquina_chuva.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "b5bbb571ce36e16435d5523fbc908dc7eba163c3eb6aa588da847e1769b16fae"
    },
    "game/images/bg/cafe_casarao_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "e48f2ed547d1ce8c897f9f7118604fb2ec78cb9a13b6a68b48dbdabb6fb9e9f2"
    },
    "game/images/bg/cafe_casarao_dia.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "d525806e3d9791053a3fb8ba6b329d4bf4a9087ecb5e86eb789edcea5d43b6e1"
    },
    "game/images/bg/cafe_casarao_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "1b8952affa7037ef8366c9ade632bb89ba0c5ca6661a3740563e0446a2ca7071"
    },
    "game/images/bg/cafe_torre_terreo_dia.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "021952452393b92ec85c00ef5ba20700d69bc83152dbd18f56da243d8492f99a"
    },
    "game/images/bg/cafe_torre_terreo_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "6588c2739540bca91886f763909231f0a3f7168bf1c82090bcd10ea031498a9d"
    },
    "game/images/bg/copa_torre_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "3c87f80df83b13b041df771d46fa750922035aedc4060d1ffacd7afb5d97f004"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais/refeitorios/refeitorio_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "51eb13d350b0582c8f6ae6dceabee638fcca434e38ff30456e8200be836b494b"
    },
    "game/images/bg/refeitorio_tarde.png": {
      "width": 1672,
      "height": 941,
      "sha256": "f86acc7e35d90d2fcbc5ac1d298dd38f984b4b0de49e1fd278637a07269480fe"
    },
    "game/images/bg/refeitorio_noite.png": {
      "width": 1671,
      "height": 941,
      "sha256": "77285b20480f4744fbe8d0ae2a5cc26fb448ca67b5fafaf5e868a5de48d28be0"
    },
    "game/images/bg/refeitorio_torre_tarde.png": {
      "width": 1672,
      "height": 941,
      "sha256": "84c015371e84cb024fa1125edba0b5943ba31d4dbe1eba2f1a8c4e1b8a0a302e"
    },
    "game/images/bg/refeitorio_torre_noite.png": {
      "width": 1672,
      "height": 941,
      "sha256": "c670b5039d575e53a39a1ab677f91440d5ec10114dcebd31fe4f2551b33a6ea0"
    },
    "game/images/bg/bandejao_universitario_tarde.png": {
      "width": 1672,
      "height": 941,
      "sha256": "ff604b199c8181358f9ead4e29915b42b02371caedb26e61a1938424cb08dfdf"
    },
    "game/images/bg/bandejao_universitario_noite.png": {
      "width": 1672,
      "height": 941,
      "sha256": "c7f517661defc7e09bdbbeef4ee7a7fc8a65cd3e74f0d6f5d30808c6b695f6cb"
    },
    "game/images/bg/copa_casarao_tarde.png": {
      "width": 1672,
      "height": 941,
      "sha256": "d16bece0dd4913ff6734cc9d8f1f7655264b6612221734140a41db80e6e9788e"
    },
    "game/images/cgs/j2_cafe.png": {
      "width": 1672,
      "height": 941,
      "sha256": "290728e20a0c2c1bed0406b4f73075467319b3ec3cdc417fbcf7804c04b7f0ec"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-cgs-cafe-entrevista/j2_cafe.png": {
      "width": 1672,
      "height": 941,
      "sha256": "642331c63b9ff2d6eb20eb78e6e21bb5434a56588847151ea49fa05ce9be412e"
    },
    "game/images/cgs/u2.png": {
      "width": 1672,
      "height": 941,
      "sha256": "349d8f49048d9135c933432556287b98afed5a60b4e75069239e595f91a4619b"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-cgs-cafe-entrevista/u2.png": {
      "width": 1671,
      "height": 941,
      "sha256": "cf615d5144c0be6bcef30369ab24a75e8a48a74aa1f8e2e3007dddc495e47232"
    },
    "game/images/cgs/j2_cafe_noite.png": {
      "width": 1672,
      "height": 941,
      "sha256": "f17595742558286619adf234e8fbc048447f7732c4b5917b1caded8e33d994b0"
    },
    "game/images/bg/cafe_esquina_chuva_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "7218183d56e7c3fab069710dfc35a60dbe09f1cc5af8c7547374f23f9bf3da88"
    },
    "game/images/cgs/s1.png": {
      "width": 1672,
      "height": 941,
      "sha256": "174DE547274E21EC8FA2C422C471A6CBB6A0253494F69AD255B0510C59B6229B"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/cgs-escritorios-originais/s1.png": {
      "width": 1672,
      "height": 941,
      "sha256": "A09123D105B444B8B3355189371B91F42FD45E6492A5238BD081B057E7F86A65"
    },
    "game/images/cgs/s4.png": {
      "width": 1672,
      "height": 941,
      "sha256": "dccebd1e050ffbdbbae7b96419cbbf140b5b3c84c5afe3d0045f02c78dc54fbe"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/cgs-escritorios-originais/s4.png": {
      "width": 1672,
      "height": 941,
      "sha256": "9019B07D046376F83B2B908E31850A76B04B233303B6E647F09593D8F0CD8A1E"
    },
    "game/images/cgs/c1.png": {
      "width": 1672,
      "height": 941,
      "sha256": "7ACF697F6811D01483A9A1FFD40C42CD5002DC1A829665817B85AA4FAF920234"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/cgs-escritorios-originais/c1.png": {
      "width": 1671,
      "height": 941,
      "sha256": "74629F5DED3E8FBBB1A93E6BBC42F8D8EBFF6BCA68B73F39D458FD2685974B30"
    },
    "game/images/cgs/c2.png": {
      "width": 1672,
      "height": 941,
      "sha256": "177D7A5BAF39A79A4DAC6987C2143EDCEA3508B6161722A5561AE78B5AB100DC"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/cgs-escritorios-originais/c2.png": {
      "width": 1672,
      "height": 941,
      "sha256": "17485E3AC6A52DFE4E7BB1D21A397D2E6AC9C8C096311BD54C8E02A214A42D88"
    },
    "game/images/cgs/c3.png": {
      "width": 1672,
      "height": 941,
      "sha256": "2070D36AC7FA7D7DA0A354637B89ABA482557B7E8D48A6DF6B9AD817881D32C0"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/cgs-escritorios-originais/c3.png": {
      "width": 1672,
      "height": 941,
      "sha256": "42125D91FCF10DD656FD966988BA9E4EC5C3B07A4D086A00ED364D0C9D23AC62"
    },
    "game/images/favores/bg/republica_cozinha_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "69fb3f230f75db51ce1f7801f85dddc8d54a0ad4742d97a6aafe7b49a1e337a0"
    },
    "game/images/bg/cozinha_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "a972afd34079c4a5fcfeea07dcd101e0f8d35269b99a036444b30e702f4c9152"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-cozinha-cinema/cozinha_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "79a9bfc09a2225b9181247becce07df8f00c5e5f28900d98d11de4c39fd3b9c8"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-cozinha-cinema/cine_sala_acesa.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "920c235dea3efcdd2ba1ea98e9b8a423310d0ca4f3019794a4e57ec8926881a0"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-cozinha-cinema/cine_sala_escura.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "cbc0dde6e5e636e7863e0d91c35a76b9c636e5612adeafd3f32731bcd509b9f6"
    },
    "game/images/favores/bg/cine_sala_projecao.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "7b105cc201c8cb7b068c4f3688ffe50e299e7dc05d691329e27c6f8d9cdd4f8f"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/polo-refinos-originais/empresa_cafe_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "57e6a14c4fba47435bde23deb1137a0695eaa4eb3d6b1a532ce468bc54761556"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/polo-refinos-originais/sala_reunioes_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "2f39a20062285a8840a2569811a6385a07e615ed5589c88eeba112778012b505"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/polo-refinos-originais/empresa_cafe_manha.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "dfafc31621aaf34ae23b9afbd77be5b3b7c40ea9cd1c7658b61b1fa725aaa5f3"
    },
    "game/images/bg/empresa_cafe_manha.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "6dd00d1e3db4c094f2da27a1ac75ee24e468e5ebe1aa19e07d30e3487afd6c5b"
    },
    "game/images/bg/empresa_cafe_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "ac7da24927d81d5002631a266b0a87eab5c69a32131cac244dcd0643b8b20abb"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/polo-refinos-originais/sala_reunioes_manha.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "b8f31dc6b791de0475c539302167854d990a7d7499f41cd9d3e11e0b9d05e3df"
    },
    "game/images/bg/sala_reunioes_manha.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "9ddbea164f3d21071f7f1dbbd66e9b310613b2e09559ece7b25a9717899b249e"
    },
    "game/images/bg/sala_reunioes_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "e775e5a38aa6a60f741d21943ede0ecd18dc3ee507f104adc0a6256def495eda"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-coworking-telas/startup_coworking_manha.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "b9e78ca2d3155716563effe8d3c5d28928477b6b95ed4b36aedb3e0d8d1db08c"
    },
    "game/images/bg/startup_coworking_manha.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "a4ffd375efcace7bd2977d4add8db7bfbc94121e5be3ad12ed4b0abab762761c"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-coworking-telas/startup_coworking_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "5acfd65bf3e7745e3ec2b8a101cfaa38eda2b51f8bc1cddc3e6d1cfc0afcd7b5"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-coworking-telas/startup_coworking_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "92a3ac793002faca18d7dfff7721801ea39035406e3625adc8cfcf92ff3840b8"
    },
    "game/images/bg/startup_coworking_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "0b9ffdc803df950aa8ba6eb52f52ef52a38907a36722cd6a41b82772c920f678"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/foyer-atelie-pontes-originais/cine_foyer_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "e74c7542d143c33c15f463808b43c2764745634911ff8be718df55e62d5b4ca1"
    },
    "game/images/favores/bg/cine_foyer_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "420063b9fa46648b325543857ece517c4b93747cfe880c07198946277f93ea0e"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/foyer-atelie-pontes-originais/mercado_atelie_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "681b8241f49f56cc64e9d3134f694599e74df9030fd2a79666413d73ef35f164"
    },
    "game/images/favores/bg/mercado_atelie_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "c447e8e288170d7f7bb80f81f432df9efbbec7c7a600e043384cd40095d3338b"
    },
    "docs/arte/producao-cenarios-2026-11-12/_deprecated/foyer-atelie-pontes-originais/pontes_sala_fazer.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "ab69a0d443b52d33a1d9c2d8d88b921155ec93503812b743a66d90f16b83ea52"
    },
    "game/images/favores/bg/pontes_sala_fazer_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "7622f162d9915fad662ac6239285206016bd42951794daf76cc69188847e6d06"
    },
    "game/images/bg/aterro_parque_dia.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "69aefff1a34e1d03127e778f630c210d8bc9dfd1c0012ef2aef9c7113c0623b8"
    },
    "game/images/bg/aterro_parque_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "e67d03d77a6acd241c978536f57de360c3bff37a7702721315ce7a9edf736507"
    },
    "game/images/bg/aterro_parque_noite.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "f1ad63fa849c5db69e799e208a8355daa3b1e3e1fd2a114f7215b983f9bccd8f"
    },
    "game/images/bg/mostra_auditorio.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "6f90a326a163d7268297fd1f67e3cde88788cbd1bd147fdfddd9383eaf3fc784"
    }
  },
  "newPlaces": [
    {
      "id": "praia",
      "scope": "Proposta · convivência e descanso opcional",
      "title": "Praia ao nível da areia — “Hoje não preciso registrar nada”",
      "summary": "Uma pausa escolhida pelo jogador, com silêncio e companhia no mesmo nível das atividades. Não há item exclusivo nem obrigação de transformar descanso em tarefa de estágio.",
      "existing": "A orla já tem calçadão/mureta. im_startup_descansar_ponto usa esse espaço; im_corporativo_s5_descansar_aterro observa altinha na areia a partir do Aterro. São antecedentes escritos, não entradas já implementadas na nova praia.",
      "flow": [
        {
          "status": "Atual · gancho",
          "title": "Chegar à orla",
          "text": "Usar o endereço orla e o deslocamento já existente. O Aterro continua outro endereço; uma vista litorânea não torna todos os trajetos iguais."
        },
        {
          "status": "Proposta · visita",
          "title": "Descer e escolher ficar",
          "text": "Acesso curto à areia. Ficar 15 ou 30 minutos, voltar logo, conversar com companhia combinada ou permanecer em silêncio, sem foto ou coleta obrigatória."
        },
        {
          "status": "Proposta · consequência",
          "title": "Lembrar só o que aconteceu",
          "text": "Uma fala pode lembrar o tempo compartilhado; nota pessoal é opcional. Não conceder estágio, amizade automática ou item de coleção."
        },
        {
          "status": "Proposta · retorno",
          "title": "Voltar ao mesmo acesso",
          "text": "Restaurar orla, presença e roupa corretas. Informar o tempo da volta e compromisso seguinte antes de aceitar a visita."
        }
      ],
      "activities": [
        "Escolher descanso curto, descanso mais longo, convivência ou saída imediata; não há resposta de aprendizagem correta.",
        "Sozinho por padrão; companhia exige convite e presença. Joice precisa de uma saída nova combinada, sem mover J2_orla ou o passeio da semana 7 na praça.",
        "Uma nota opcional pode guardar “15 min · silêncio · retorno à orla”, sem selo de completude."
      ],
      "composition": [
        "Câmera ao nível da praia, areia como chão de atuação e acesso de retorno legível ao calçadão. Preservar escala da baía e horizonte.",
        "Areia seca fosca; parte molhada com reflexos fragmentados; espuma e mar em planos. Não tornar tudo espelhado.",
        "Objetos de companhia/lembrança ficam separados; não pintar NPC, fotografia ou mochila dependente de escolha como decoração permanente.",
        "Pessoa sentada precisa de pose/apoio próprios; não rebaixar um sprite de pé até parecer sentado. Essa dependência de elenco não está na soma de fundos."
      ],
      "access": [
        "Mínimo proposto: semanas 2–8, tarde antes das 18h; 15/30 min locais mais viagem real até orla. Energia proposta 0/+1, uma recuperação por bloco e sem acumular com a mesma ação de descanso.",
        "Completo: manhã 6–12h apenas em bloco já disponível; noite 18–20h, visita curta de 15 min e retorno informado. Não criar janela no calendário só para usar arte.",
        "Se o texto declarar chuva, manter orla/café ou adiar. Nenhuma praia chuvosa entra nesta onda; sair cedo não penaliza a relação."
      ],
      "revisits": [
        "Retomar companhia, duração e silêncio escolhidos; repetição não duplica energia, documento ou amizade.",
        "Mínimo usa praia_tarde. Completo acrescenta manhã e noite para os ramos descritos, mesma câmera e acesso.",
        "Não dar a entender que roupa de praia confirma encontro novo; nome do look e local da história são decisões diferentes."
      ],
      "routes": [
        {
          "route": "Saúde",
          "hook": "Orla pública e blocos de tempo livre; manhã da semana 8 é candidata apenas no completo.",
          "content": "Descanso sem exercício; companhia só se combinada. César pode reconhecer a pausa numa conversa futura.",
          "return": "Memória pessoal opcional e retorno à orla. Não acrescenta pista clínica nem avaliação de projeto."
        },
        {
          "route": "Startup",
          "hook": "im_startup_descansar_ponto já descreve calçadão/mureta.",
          "content": "Acesso opcional à areia; Bia pode retomar o trajeto mais tarde se houver conversa correspondente.",
          "return": "Conserva descanso e escolha sem exigir registro. Não muda gastos, demo ou resultado do GranaGo."
        },
        {
          "route": "Corporativo",
          "hook": "im_corporativo_s5_descansar_aterro menciona altinha na areia a partir de outro lugar.",
          "content": "Selecionar uma visita à praia pela orla; não transportar automaticamente a cena do Aterro.",
          "return": "Kauã pode retomar a escolha sem conceder acesso ou progresso no Compasso."
        }
      ],
      "limit": "Ramo, tempos, energia e falas são propostas. Não mover J2_orla/J2_cafe, J5 ou Joice da praça; não cobrar viagem/retorno duas vezes. Praia é sublocal, sem novo marcador de cidade."
    },
    {
      "id": "laboratorio",
      "scope": "Proposta · alternativa dentro da aula existente",
      "title": "Laboratório didático de informática — “A mensagem disse uma coisa; a lista fez outra”",
      "summary": "Uma bancada para observar o exemplo de critério antes/depois. A nova sala amplia o modo de acompanhar uma aula; não cria outra disciplina nem importa a campanha do clone alternativo.",
      "existing": "campus_aula chama universidade_aula_aberta. Daiana já é convidada, e o tema criterio já oferece o caso de mensagem “Cancelado” com perda de item. Aula custa 60 min/−1 no sistema atual.",
      "flow": [
        {
          "status": "Atual · gancho",
          "title": "Chegar à aula aberta",
          "text": "Manter reserva e agenda atuais. O jogador pode continuar na mesa com a apresentação já existente."
        },
        {
          "status": "Proposta · visita",
          "title": "Ir à bancada demonstrar",
          "text": "Daiana executa o mesmo caso; observar dados antes/depois, pedir outra explicação ou encerrar. Não exigir acerto imediato."
        },
        {
          "status": "Proposta · consequência",
          "title": "Guardar o experimento observado",
          "text": "Reutilizar caderno universitário e apoio de critério. O curso só conclui pelo critério existente; abrir a sala não aprova produto."
        },
        {
          "status": "Proposta · retorno",
          "title": "Voltar à sala e depois ao projeto",
          "text": "Restaurar a sala do campus. Levar a ideia ao estágio é escolha posterior; registrar aplicação somente depois da operação realmente executada."
        }
      ],
      "activities": [
        "Escolher acompanhar na mesa ou experimentar na bancada, dentro do mesmo curso.",
        "Comparar mensagem, lista e dados da mesma amostra; observar é uma opção válida.",
        "Na bancada do estágio, decidir se quer aplicar a ideia. O documento distingue “Ideia da aula” e “Aplicação acompanhada”."
      ],
      "composition": [
        "Corredor central e bancadas laterais, com lugar real para Daiana, colega e jogador. Não colocar um corpo inteiro sobre o tampo.",
        "Telas variáveis em UI: estado inicial, cancelamento e comparação. Preservar molduras e apoios; emissão localizada.",
        "Materiais didáticos e props mutáveis separados com alfa; sem computadores cheios de gráficos decorativos iguais.",
        "Verificar escala/assento com sprites reais; eventual pose sentada e faixa de mesa à frente são dependências de composição, fora dos 17/27 fundos."
      ],
      "access": [
        "Mínimo: ramo da aula noturna das semanas 3/4 nas três rotas, dentro dos 60 min/−1 existentes, sem cobrança adicional de visita.",
        "Não mudar reservas aula/grupo, autorização de quinta ou criar noite Saúde semana 2. Entrar e sair cedo não marca presença concluída.",
        "Completo: revisita diurna de 15 min/energia 0 para rever a amostra, sem aula ou presença automática."
      ],
      "revisits": [
        "Comparar com o experimento anterior sem repetir diploma, curso ou ponto.",
        "Consultar no notebook o caso, revisão e resultado real; revisão nova não recebe certificação pela aplicação antiga.",
        "Mínimo tem laboratório_noite; completo acrescenta dia. Nenhuma variante “aprovado/reprovado” de fundo."
      ],
      "routes": [
        {
          "route": "Saúde",
          "hook": "Aula de Daiana e tema de critério já compartilhados.",
          "content": "Retomada proposta compara duas fichas antes/depois usando exemplo fictício, não paciente real.",
          "return": "César pode perguntar pela comparação depois da operação no projeto; fala depende do registro e resultado."
        },
        {
          "route": "Startup",
          "hook": "Mesmo curso público, sem vínculo novo de Daiana com a equipe.",
          "content": "Retomada compara lista e total; suporte à ideia continua opcional.",
          "return": "Lorena pode retomar a operação real. Visitar o lab não altera o produto nem presume sucesso."
        },
        {
          "route": "Corporativo",
          "hook": "Curso atual e amostra universitária, sem acesso a chamado restrito.",
          "content": "Relacionar mensagem, estado público/interno e histórico após a aula.",
          "return": "Ingrid pode perguntar pelo experimento executado; não há aprovação por apenas abrir a bancada."
        }
      ],
      "limit": "Laboratório é sublocal do Polo. Os novos ramos ainda precisam de integração; 60 min não viram 60+60, e a sala não substitui o campus nem suas CGs."
    },
    {
      "id": "biblioteca",
      "scope": "Proposta · consulta, leitura livre e companhia",
      "title": "Biblioteca universitária de consulta — “Pode só sentar”",
      "summary": "Consulta e convivência têm propósitos diferentes. Ler por prazer ou sentar em silêncio não se torna falha de aprendizagem nem tarefa obrigatória.",
      "existing": "campus_sala é a sala atual de estudo. O inventário registra Biblioteca das Palmeiras fora da produção. favor_historia_prova já tem preparação, prova e retorno; a nova biblioteca não migra esses eventos.",
      "flow": [
        {
          "status": "Atual · gancho",
          "title": "Entrar no Polo ou na sala de estudo",
          "text": "Usar o marcador existente e o caminho acadêmico. Biblioteca é sala proposta, não prédio que já estava implementado."
        },
        {
          "status": "Proposta · visita",
          "title": "Escolher como ficar",
          "text": "Leitura livre 15 min, companhia silenciosa 30 min ou consulta 30 min. Helena pode comparar duas versões curtas de um resumo."
        },
        {
          "status": "Proposta · consequência",
          "title": "Separar fonte, interpretação e pergunta",
          "text": "Se o jogador quiser, guardar uma nota consultável no notebook. A visita não muda nota da prova nem concede apoio universitário por si só."
        },
        {
          "status": "Proposta · retorno",
          "title": "Retomar a sala ou sair do Polo",
          "text": "Voltar pelo mesmo caminho. Helena pode retomar a nota em encontro futuro; quem só descansou recebe uma fala de convivência, sem cobrança."
        }
      ],
      "activities": [
        "Ler sem exercício, compartilhar silêncio ou consultar uma fonte com Helena; as três alternativas são legítimas.",
        "Na consulta, localizar uma afirmação e distinguir o que veio da fonte do que segue hipótese.",
        "Revisitar para comparar versões ou conservar a primeira nota, sem obrigação de completar coleção."
      ],
      "composition": [
        "Estantes em profundidade, mesa lateral de consulta e zona para conversa de grupo; não copiar a planta do coworking.",
        "Luz de leitura e preenchimento distintos do exterior; objetos no tampo têm contato e ficam no plano correto.",
        "Livro, folha e nota podem ser props/UI mutáveis. Textos de fonte não devem ser pintados como parágrafos ilegíveis no BG."
      ],
      "access": [
        "Proposta: semana 2 em diante. Leitura 15 min/energia 0; companhia 30 min/0; consulta 30 min/−1; revisita 15 min sem duplicação.",
        "Dia e noite já no mínimo. Respeitar janela noturna atual de 90 min; grupo de 45 min/−1 escolhe local sem cobrar outra atividade.",
        "Horário noturno 18h30–20h é proposto. Consulta não marca presença automática numa aula de 60 min."
      ],
      "revisits": [
        "Lembrar leitura livre, companhia ou versão da nota, usando o mesmo registro factual.",
        "Helena pode retomar a pergunta no retorno/continuidade da prova, sem alterar pontuação por ter visitado.",
        "Manter acervo e lugares reconhecíveis entre dia/noite; população e materiais em uso mudam por estado, sem PNG por escolha."
      ],
      "routes": [
        {
          "route": "Saúde",
          "hook": "Campus e preparação da optativa; colega atual César.",
          "content": "Consulta livre ou acompanhada; uma pergunta de retomada se relaciona à fonte e hipótese.",
          "return": "Nota pessoal opcional; não concede acesso a material clínico ou melhora nota do estágio."
        },
        {
          "route": "Startup",
          "hook": "Campus e mesma optativa; colega atual Bia.",
          "content": "Companhia silenciosa ou consulta, com pergunta ajustada ao caso escolhido.",
          "return": "Retorno à sala e notebook. Nenhum dado privado do projeto surge apenas por entrar na biblioteca."
        },
        {
          "route": "Corporativo",
          "hook": "Campus e optativa; colega atual Kauã.",
          "content": "Consulta/companhia sem transportar chamado ou fala privada da equipe.",
          "return": "Memória de fonte/interpretação/pergunta; prova e avaliação corporativa continuam independentes."
        }
      ],
      "limit": "Nova sala do Polo, sem prédio/marcador novo. Não renomear a prova ou migrar J5_campus; a nota da optativa permanece separada da avaliação de estágio."
    },
    {
      "id": "recepcao",
      "scope": "Proposta · enquadrar trechos clínicos já escritos",
      "title": "Recepção e espera do Instituto — “A fila e o cadastro contam histórias diferentes”",
      "summary": "Um ambiente para chegada, espera e cadastro. A inserção reapresenta a cena já escrita sem criar triagem, recompensa ou minutos extras.",
      "existing": "As observações Saúde semanas 2/5 e a mentoria 3 já descrevem balcão, cadeiras azuis, TV sem som e bebedouro. Hoje o ambulatório herda a sala de duas mesas da apresentação.",
      "flow": [
        {
          "status": "Atual · gancho",
          "title": "Chegar ao Instituto",
          "text": "Usar fachada e encontro permitido. Visita pública de outra rota continua sem acesso às áreas clínicas."
        },
        {
          "status": "Proposta · novo enquadramento",
          "title": "Mostrar espera e balcão",
          "text": "Sônia atende; perguntar, observar ou anotar conforme a decisão já escrita. Preservar a função de cada pessoa."
        },
        {
          "status": "Atual · consequência preservada",
          "title": "Registrar a pista da etapa",
          "text": "Conservar saude_p_cpf/saude_p_papeis e documentos correspondentes. Não resolver login emprestado por olhar a recepção."
        },
        {
          "status": "Proposta · retorno visual",
          "title": "Restaurar o fundo do POI",
          "text": "Ao terminar, devolver sala, sprites e contexto de exploração corretos; a recepção não substitui reunião e S6."
        }
      ],
      "activities": [
        "Manter as decisões de perguntar, observar e anotar de im_saude_s2_observar_ambulatorio, im_saude_s5_observar_ambulatorio e passagem da mentoria 3.",
        "Mostrar agenda, espera e acesso no momento em que o texto os descreve; não acrescentar tarefa clínica."
      ],
      "composition": [
        "Balcão com faixa frontal de oclusão própria, para pessoa realmente atrás dele; área de espera e passagem legíveis.",
        "Cadeiras azuis, bebedouro, TV sem som, computador/telefone de balcão conforme texto. Papéis/agenda em camada separada.",
        "Sônia/Nathalia conforme agenda e encontro; não pintar pessoas nomeadas como equipe permanente do fundo."
      ],
      "access": [
        "Mesmos gates e tempos das cenas Saúde; zero minutos extras por novo enquadramento.",
        "Outras rotas só usam a área pública de cidade_visita_cidade_instituto, sem fichas ou consultas.",
        "Mínimo remapeia apenas trechos diurnos. A observação noturna existente continua com apresentação atual até a variante completa, sem bloquear conteúdo legado."
      ],
      "revisits": [
        "Retomar a situação real da etapa, sem pista duplicada, prêmio ou solução automática.",
        "Dia no mínimo; noite no completo somente para encontros já permitidos. Não inventar plantão.",
        "Balcão, espera e portas mantêm geometria entre estados; agenda e tela seguem a cena."
      ],
      "routes": [
        {
          "route": "Saúde",
          "hook": "Observações do ambulatório S2/S5 e im_saude_mentoria_3.",
          "content": "Recepção nova somente nos trechos que já descrevem cadastro/espera.",
          "return": "Pistas e decisões atuais preservadas; retorno ao POI e contexto de exploração."
        },
        {
          "route": "Startup",
          "hook": "cidade_visita_cidade_instituto dá acesso público.",
          "content": "Orientação pública na fachada/entrada, sem cena clínica.",
          "return": "Sem fichas, pacientes ou autorização interna por efeito da arte nova."
        },
        {
          "route": "Corporativo",
          "hook": "Mesma visita pública do Instituto, fora da rota clínica.",
          "content": "Entrada pública e retorno; não herdar a mentoria ou cadastro de Saúde.",
          "return": "Volta ao destino público, sem item ou estado clínico."
        }
      ],
      "limit": "A sala atual de entrevista/apresentação e S6 permanecem. Não trocar o BG de todo ambulatorio: prancheta, bloco e garrafa têm apoios próprios que não migram para um balcão por alias."
    },
    {
      "id": "atendimento",
      "scope": "Proposta · enquadrar consultas já autorizadas",
      "title": "Sala de atendimento clínico do Instituto — “Continuar de onde parou”",
      "summary": "Uma consulta observada tem circulação e privacidade próprias. A arte acompanha o estado de cada semana, sem presumir que a versão do sistema já funcionou.",
      "existing": "Saúde observa consultas nas semanas 3, 4, 6 e 8. Pesquisa da semana 7, entrevista inicial e apresentação final continuam na sala das médicas/reunião atual.",
      "flow": [
        {
          "status": "Atual · gancho",
          "title": "Confirmar a permissão de observar",
          "text": "Recepção ou corredor indicado pela fala; nenhum novo PNG de corredor é necessário nesta onda."
        },
        {
          "status": "Proposta · ambiente",
          "title": "Acompanhar a consulta escrita",
          "text": "Usar a sala com paciente, profissional e posto clínico nos seus planos corretos; não acrescentar procedimento que o texto não prevê."
        },
        {
          "status": "Atual · consequência preservada",
          "title": "Anotar o estado daquela semana",
          "text": "Perda do formulário/papel de contingência, erro ou sistema novo conforme o trecho. Texto/UI determina o que foi observado."
        },
        {
          "status": "Proposta · retorno visual",
          "title": "Sair e retomar o POI",
          "text": "Voltar à cena e material de exploração corretos. Se o novo apoio não existir, retornar à base atual antes da inspeção."
        }
      ],
      "activities": [
        "Conservar escolhas, duração, pistas e permissões das consultas já escritas.",
        "Observar o contraste entre continuidade do atendimento e recuperação dos dados, sem atribuir sucesso prematuro ao produto."
      ],
      "composition": [
        "Duas cadeiras e posto clínico para conversa, com percurso livre e privacidade; não transformar sala de validação em consulta.",
        "Separar posição sentada da profissional, paciente e observador. Usar oclusão local quando um tampo ficar à frente, nunca transform global de corpo inteiro.",
        "Tela e papel em camada da etapa; sem dados reais ou paciente identificável pintado como decoração."
      ],
      "access": [
        "Somente Saúde e pessoas já previstas no roteiro, como Michelle/Nathalia e pacientes do encontro.",
        "Mesmos gates e duração de observação; nova imagem não concede acesso.",
        "Mínimo diurno; completo noturno se agenda/relógio já admitirem. Não bloquear observações existentes enquanto a variante nova faltar."
      ],
      "revisits": [
        "Semanas 3/4/6/8 retomam estados diferentes: formulário perdido, papel, erro e demonstração do novo sistema.",
        "Não repetir pistas ou tratar abrir a sala como teste aprovado; avaliação vem do trabalho realmente demonstrado.",
        "Manter semana 7 de pesquisa na sala atual. Dia/noite preservam posto, cadeiras e apoios."
      ],
      "routes": [
        {
          "route": "Saúde",
          "hook": "im_saude_s3/s4/s6/s8_observar_ambulatorio, nos trechos reais de cada semana.",
          "content": "Consulta observada no novo ambiente, com a tela correspondente àquela etapa.",
          "return": "Mesmas pistas, custo e permissão; volta ao POI/restauração antes de explorar objetos."
        },
        {
          "route": "Startup",
          "hook": "Nenhum acesso clínico nesta rota.",
          "content": "Exemplo fictício de comparação pode ser estudado na aula pública, sem acompanhar consulta.",
          "return": "Sem ficha, pista clínica ou autorização; projeto mantém seu fluxo."
        },
        {
          "route": "Corporativo",
          "hook": "Nenhum acesso clínico nesta rota.",
          "content": "Analogia de estado/histórico fica no laboratório didático, sem dados de paciente.",
          "return": "Volta à atividade corporativa; novo ambiente não abre consulta."
        }
      ],
      "limit": "CG S6 é apresentação final, não “semana 6 de consulta”. S6, entrevista e seus acabamentos aprovados são preservados; inspeção e apoios precisam ser validados no contexto antes de migrar."
    }
  ],
  "productionPlan": {
    "total": "Proposta mínima: 17 caminhos novos + 9 caminhos PNG existentes selecionados = 26 arquivos no recorte. Proposta completa: 27 caminhos novos + os mesmos 9 existentes = 36 arquivos. São 15 vistas/câmeras-base: 8 existentes e 7 novas. A qualidade dos desenhos existentes ainda deve passar por auditoria.",
    "countLimit": "26/36 são caminhos finais deste recorte, não o total de fundos do jogo nem artes já aprovadas. R é a quantidade de substituições condicionais nos 9 caminhos atuais: 0–9, ainda sem autorização. O esforço previsto seria 17+R ou 27+R imagens, sem contar tentativas, com 9−R arquivos mantidos sem alteração. Props, conteúdo de tela, recortes, máscaras e eventual pose sentada têm orçamento separado. Variantes só derivam da âncora aprovada mais recente.",
    "rows": [
      {
        "title": "Praia na areia · nova vista",
        "views": "1 nova",
        "existing": "Nenhum fundo na areia.",
        "proposed": "Mínimo: tarde. Completo: manhã/tarde/noite. Sem chuva nesta onda.",
        "firstBatch": 1,
        "complete": 3,
        "uses": "Tarde: pausa semanas 2–8. Manhã apenas em bloco disponível; noite 18–20h por 15 min com volta informada."
      },
      {
        "title": "Biblioteca de consulta · nova vista",
        "views": "1 nova",
        "existing": "Sala atual do campus é conexão, não biblioteca.",
        "proposed": "Dia e noite já no mínimo.",
        "firstBatch": 2,
        "complete": 2,
        "uses": "Leitura/consulta diurna e grupo/consulta na janela universitária noturna."
      },
      {
        "title": "Laboratório didático · nova vista",
        "views": "1 nova",
        "existing": "Aula existe, fundo próprio não.",
        "proposed": "Mínimo: noite. Completo: dia/noite.",
        "firstBatch": 1,
        "complete": 2,
        "uses": "Noite dentro da aula de 60 min; dia para revisita de 15 min, sem presença automática."
      },
      {
        "title": "Recepção Instituto · nova vista",
        "views": "1 nova",
        "existing": "Trechos usam sala atual provisoriamente.",
        "proposed": "Mínimo: dia. Completo: dia/noite.",
        "firstBatch": 1,
        "complete": 2,
        "uses": "Observações Saúde semanas 2/5 e passagem da mentoria 3. Variante noite só em encontro permitido."
      },
      {
        "title": "Atendimento Instituto · nova vista",
        "views": "1 nova",
        "existing": "Consultas ainda compartilham a base atual.",
        "proposed": "Mínimo: dia. Completo: dia/noite.",
        "firstBatch": 1,
        "complete": 2,
        "uses": "Consultas Saúde semanas 3/4/6/8. Pesquisa semana 7 e CG S6 permanecem na sala atual."
      },
      {
        "title": "Fachada Polo · vista existente",
        "views": "1 existente · a auditar",
        "existing": "Manhã e noite: empresa_exterior_*.png.",
        "proposed": "Adicionar tarde; família fica manhã/tarde/noite nas duas fases.",
        "firstBatch": 1,
        "complete": 1,
        "uses": "scene_2_escritorio chega às 13h30; equipe no 3º andar, salas campus no térreo."
      },
      {
        "title": "Fachada Torre · nova vista",
        "views": "1 nova",
        "existing": "Sprite do mapa e hall/elevador existem; fachada específica não.",
        "proposed": "Mínimo: manhã/noite. Completo: adicionar tarde.",
        "firstBatch": 2,
        "complete": 3,
        "uses": "co_01_chegada às 8h50; saída co_18 às 18h. Só Corporativo sobe aos andares de trabalho."
      },
      {
        "title": "Fachada Casarão · nova vista",
        "views": "1 nova",
        "existing": "Sprite, escada e interiores existem; fachada própria não.",
        "proposed": "Mínimo: manhã. Completo: manhã/tarde/noite.",
        "firstBatch": 1,
        "complete": 3,
        "uses": "st_01_chegada às 9h antes de U1; café público no térreo, coworking no 2º andar."
      },
      {
        "title": "Fachada Instituto · vista existente",
        "views": "1 existente · a auditar",
        "existing": "Tarde: fachada_instituto_tarde.png.",
        "proposed": "Mínimo reutiliza tarde. Completo acrescenta manhã/noite.",
        "firstBatch": 0,
        "complete": 2,
        "uses": "Entrada pública e encontros Saúde; interior clínico continua condicionado à autorização."
      },
      {
        "title": "Viagem ônibus · vista existente",
        "views": "1 existente · a auditar",
        "existing": "1 caminho atual de tarde dourada/orla; câmera e função podem servir, desenho não está aprovado por este plano.",
        "proposed": "Auditar/refazer âncora se necessário; só depois derivar dia neutro e noite (2 caminhos novos).",
        "firstBatch": 2,
        "complete": 2,
        "uses": "Ônibus é candidato a nova base de desenho, decisão pendente. Preservar originais; luz/materiais/reflexos/detalhe precisam atingir o padrão antes de variar horário. Vista exterior deve caber no trajeto."
      },
      {
        "title": "Viagem metrô · vista existente",
        "views": "1 existente · a auditar",
        "existing": "1 PNG em vagão iluminado/túnel.",
        "proposed": "Zero novo: mesma imagem serve aos horários externos.",
        "firstBatch": 0,
        "complete": 0,
        "uses": "Viagem de metrô; não duplicar PNG apenas para ter sufixo noite."
      },
      {
        "title": "Viagem calçada · vista existente",
        "views": "1 existente · a auditar",
        "existing": "1 PNG serve dia/tarde.",
        "proposed": "Adicionar noite nas duas fases.",
        "firstBatch": 1,
        "complete": 1,
        "uses": "Lugares do bairro e acesso à praia; a areia é ambiente próprio, não segunda câmera de viagem."
      },
      {
        "title": "Viagem campus · vista existente",
        "views": "1 existente · a auditar",
        "existing": "1 PNG diurno de entrada/caminho.",
        "proposed": "Adicionar noite nas duas fases.",
        "firstBatch": 1,
        "complete": 1,
        "uses": "Deslocamento universitário e curso noturno; não é uma quinta fachada nem exterior particular de lab/biblioteca."
      },
      {
        "title": "Passagem elevador · vista existente",
        "views": "1 existente · a auditar",
        "existing": "1 PNG de hall diurno com vidro para fora.",
        "proposed": "Adicionar noite nas duas fases.",
        "firstBatch": 1,
        "complete": 1,
        "uses": "A imagem é saguão térreo, não cabine. Serve à chegada/acesso da Torre; 3º→12º/12º→15º pedem cartão contextual no mínimo, sem falsa passagem pelo térreo. Cabine nova fica fora da soma."
      },
      {
        "title": "Passagem escada · vista existente",
        "views": "1 existente · a auditar",
        "existing": "1 PNG de pôr do sol.",
        "proposed": "Adicionar dia e noite nas duas fases.",
        "firstBatch": 2,
        "complete": 2,
        "uses": "Café térreo ↔ coworking 2º andar. Primeira subida Startup antes de U1, sem mover a CG."
      }
    ],
    "conditionalRedraws": {
      "minimum": 0,
      "maximum": 9,
      "currentPaths": 9,
      "travelPaths": 6,
      "facadePaths": 3,
      "newPathsMinimum": 17,
      "newPathsComplete": 27
    },
    "historical": true,
    "current": "Recorte inicial histórico executado; fechamento atual em qa-seis-pontos-espaciais.md. Uma etapa coordenadora em andamento: consolidar listas e commit na main."
  },
  "deliveries": [
    {
      "group": "Transições",
      "path": "game/images/bg/transicao_onibus.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-transicoes/transicao_onibus.png",
      "title": "transicao onibus",
      "width": 1536,
      "height": 1024,
      "sha256": "ab56aa85240e967f4b062c1fd7c4f1fedc9779ade6e19af29ada07f394b104b9",
      "review": "Aceita por inspeção visual da saída nativa; não testada no motor.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/transicoes.json",
      "rootReview": false,
      "runtimeStatus": "Versão anterior documentada · em revisão por feedback do usuário, sem aceite atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md",
      "userFeedback": "O letreiro do ônibus está ilegível. Frente: ctx_9a56a628d0ef.",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
      "runtimeStatusBeforeFeedback": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual"
    },
    {
      "group": "Transições",
      "path": "game/images/bg/transicao_onibus_dia.png",
      "before": null,
      "title": "transicao onibus dia",
      "width": 1536,
      "height": 1024,
      "sha256": "d38b8d72f7f3b81ccee72ec234a2554145ebea6a7eec07aaf33106f03a7fbc7e",
      "review": "Aceita por inspeção visual da saída nativa; não testada no motor.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/transicoes.json",
      "rootReview": false,
      "runtimeStatus": "Versão anterior documentada · em revisão por feedback do usuário, sem aceite atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md",
      "userFeedback": "O letreiro do ônibus está ilegível. Frente: ctx_9a56a628d0ef.",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
      "runtimeStatusBeforeFeedback": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual"
    },
    {
      "group": "Transições",
      "path": "game/images/bg/transicao_onibus_noite.png",
      "before": null,
      "title": "transicao onibus noite",
      "width": 1536,
      "height": 1024,
      "sha256": "633ff85bbe4853906908e5d17502a2bc564b444b3802af0a9434d52a83705985",
      "review": "Aceita por inspeção visual da saída nativa; não testada no motor.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/transicoes.json",
      "rootReview": true,
      "runtimeStatus": "Versão anterior documentada · em revisão por feedback do usuário, sem aceite atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md",
      "userFeedback": "O letreiro do ônibus está ilegível. Frente: ctx_9a56a628d0ef.",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
      "runtimeStatusBeforeFeedback": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual"
    },
    {
      "group": "Transições",
      "path": "game/images/bg/transicao_calcada_noite.png",
      "before": null,
      "title": "transicao calcada noite",
      "width": 1536,
      "height": 1024,
      "sha256": "c95d2077e7f027cbc7e9bf52056f8a49791689581d6981945d7c9ad42b27e938",
      "review": "Aceita por inspeção visual da saída nativa; não testada no motor.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/transicoes.json",
      "rootReview": false,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Transições",
      "path": "game/images/bg/transicao_campus_noite.png",
      "before": null,
      "title": "transicao campus noite",
      "width": 1536,
      "height": 1024,
      "sha256": "71fe0da10d91526fd43471c5f1d7bcfc8cea15ae2a3d539a78dd4d0526452b32",
      "review": "Aceita por inspeção visual da saída nativa; não testada no motor.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/transicoes.json",
      "rootReview": false,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Transições",
      "path": "game/images/bg/transicao_elevador_noite.png",
      "before": null,
      "title": "transicao elevador noite",
      "width": 1536,
      "height": 1024,
      "sha256": "81fe2c3784d4b05c35816a42787a0d5cfa8b9a0770628106f6661f39ae02506a",
      "review": "Aceita por inspeção visual da saída nativa; não testada no motor.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/transicoes.json",
      "rootReview": false,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Transições",
      "path": "game/images/bg/transicao_escada_dia.png",
      "before": null,
      "title": "transicao escada dia",
      "width": 1536,
      "height": 1024,
      "sha256": "1d99a3e46540ef6687634acaf9700e0c462031d53c8ea51dbe6bda465da6f961",
      "review": "Aceita por inspeção visual da saída nativa; não testada no motor.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/transicoes.json",
      "rootReview": true,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Transições",
      "path": "game/images/bg/transicao_escada_noite.png",
      "before": null,
      "title": "transicao escada noite",
      "width": 1536,
      "height": 1024,
      "sha256": "98338ea48465b0c87da73f535d0ab45eeae158588e9602ab711d7380af56155d",
      "review": "Aceita por inspeção visual da saída nativa; não testada no motor.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/transicoes.json",
      "rootReview": false,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Fachadas",
      "path": "game/images/bg/torre_vertice_exterior_manha.png",
      "before": null,
      "title": "torre vertice exterior manha",
      "width": 1536,
      "height": 1024,
      "sha256": "74ed253955cb2be338114223e72f472e83940c734add5370ed81e49531711d5b",
      "review": "Âncora aprovada visualmente: torre com quinze faixas de pavimentos, entrada/café distintos; metal, vidro e pedra compatíveis com saguão. Paisagem urbana estilizada, não endereço geográfico documental.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/fachadas.json",
      "rootReview": false,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Fachadas",
      "path": "game/images/bg/casarao_exterior_manha.png",
      "before": null,
      "title": "casarao exterior manha",
      "width": 1536,
      "height": 1024,
      "sha256": "7bbe5bf60b019d0b91452f5edaa8df8c17a03c878d664f3457bec0847ed446ba",
      "review": "Âncora aprovada visualmente: três arcos, amarelo/verde, terraço, escada visível e coworking superior correspondem às referências. Portão visual não decide acesso de roteiro.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/fachadas.json",
      "rootReview": false,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Fachadas",
      "path": "game/images/bg/empresa_exterior_manha.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/fachadas-originais/empresa_exterior_manha.png",
      "title": "empresa exterior manha",
      "width": 1536,
      "height": 1024,
      "sha256": "9b764897741e450067ad4891b05a077d9eec44dd6937bdaaaa9c36085f9020aa",
      "review": "Âncora aprovada quanto ao mapa: três pisos visíveis, brises, circulação vertical lateral, acesso principal e rampa. Numeração de andar depende do texto; não foi pintada.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/fachadas.json",
      "rootReview": false,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Fachadas",
      "path": "game/images/bg/fachada_instituto_tarde.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/fachadas-originais/fachada_instituto_tarde.png",
      "title": "fachada instituto tarde",
      "width": 1536,
      "height": 1024,
      "sha256": "51cb2540676d25606adfe6e6f90f90339ab3e7c046bee34ee76f0d04771248cb",
      "review": "Âncora aprovada: dois pisos, marquise curva verde, bancos e rampa preservam identidade do mapa. Vidros clínicos laterais difusos; sem paciente identificável. Placa vazia depende de eventual camada UI.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/fachadas.json",
      "rootReview": false,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Fachadas",
      "path": "game/images/bg/torre_vertice_exterior_tarde.png",
      "before": null,
      "title": "torre vertice exterior tarde",
      "width": 1536,
      "height": 1024,
      "sha256": "991c07017d7f6886317be36f795b75246ec874973877d397cab3feb3a9c35c45",
      "review": "Inspeção visual aprovada: enquadramento estável, fachada lateral iluminada e reflexos alterados; sem flare matinal.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/fachadas.json",
      "rootReview": false,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Fachadas",
      "path": "game/images/bg/torre_vertice_exterior_noite.png",
      "before": null,
      "title": "torre vertice exterior noite",
      "width": 1536,
      "height": 1024,
      "sha256": "7907b69169c0ad199860e8203dba0fba76550c1acd7848af831a7ce81d66d767",
      "review": "Aprovada visualmente: geometria estável, luz localizada em café/saguão/balizadores, escritórios alternados, ausência de sombras solares.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/fachadas.json",
      "rootReview": false,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Fachadas",
      "path": "game/images/bg/casarao_exterior_tarde.png",
      "before": null,
      "title": "casarao exterior tarde",
      "width": 1536,
      "height": 1024,
      "sha256": "65616174990dcc5e467b2a9e680ff96df4ce46d9a61f6e514ef2822bdef81c21",
      "review": "Aprovada visualmente: arquitetura/arcos estáveis; luz lateral e sombras longas próprias da tarde, amarelo preservado.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/fachadas.json",
      "rootReview": false,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Fachadas",
      "path": "game/images/bg/casarao_exterior_noite.png",
      "before": null,
      "title": "casarao exterior noite",
      "width": 1536,
      "height": 1024,
      "sha256": "69a874d33f71f52bd85568147f0e2b5fb459008c184a7a30936bff3643236f64",
      "review": "Aprovada visualmente: arcos e portão estáveis; escada/café/terraço iluminam pontos distintos, sem sombras solares.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/fachadas.json",
      "rootReview": false,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Fachadas",
      "path": "game/images/bg/empresa_exterior_tarde.png",
      "before": null,
      "title": "empresa exterior tarde",
      "width": 1536,
      "height": 1024,
      "sha256": "c595290645a43404672ee26aabc920a9563f7f68718f626e631c4eed16ce0ec6",
      "review": "Aprovada visualmente: mesmo prédio/câmera, sombras encurtadas adequadas a 13h30; tarde não virou pôr do sol.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/fachadas.json",
      "rootReview": false,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Fachadas",
      "path": "game/images/bg/empresa_exterior_noite.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/fachadas-originais/empresa_exterior_noite.png",
      "title": "empresa exterior noite",
      "width": 1536,
      "height": 1024,
      "sha256": "c09ff27db82dee7819a1cea80ace25c3f558001503b60db2e5fa13ecc01f2f9d",
      "review": "Aprovada visualmente: mesmas janelas/rampa/brises; salas acesas seletivamente, luminárias projetam luz no acesso, pavimento fosco.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/fachadas.json",
      "rootReview": false,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Fachadas",
      "path": "game/images/bg/fachada_instituto_manha.png",
      "before": null,
      "title": "fachada instituto manha",
      "width": 1536,
      "height": 1024,
      "sha256": "fb76b7bb8ba9771205dc8d0bd96d1236d6324c3bbbd4220b15ecf7c4222a1749",
      "review": "Aprovada visualmente: marquise/rampa/bancos estáveis; sombra lateral direita e reflexos diurnos próprios.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/fachadas.json",
      "rootReview": false,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Fachadas",
      "path": "game/images/bg/fachada_instituto_noite.png",
      "before": null,
      "title": "fachada instituto noite",
      "width": 1536,
      "height": 1024,
      "sha256": "8aa70067ee2af7ee7750bc303d62e6898a1092dfa9d27972a4cf0fa8f369e391",
      "review": "Aprovada visualmente: marquise e rampa estáveis, recepção iluminada e salas superiores alternadas; sem reflexos solares.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/fachadas.json",
      "rootReview": false,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Ambientes",
      "path": "game/images/evolucao/campus/biblioteca_dia.png",
      "before": null,
      "title": "biblioteca dia",
      "width": 1672,
      "height": 941,
      "sha256": "bdedbb587780a0ceb3ce0a2b76e69c5d421befb288b25e2a69652647c882e1c4",
      "review": "Âncora revisada: estantes em profundidade, retorno esquerdo claro, piso central livre e mesa direita acima da caixa ampliada. Assentos exigem poses/oclusão na integração.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/manifesto-ambientes.json",
      "rootReview": false,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Ambientes",
      "path": "game/images/evolucao/campus/biblioteca_noite.png",
      "before": null,
      "title": "biblioteca noite",
      "width": 1672,
      "height": 941,
      "sha256": "2963bf44c8da9025cb742eb5ffcde3c5a2142e6e0025a74fdd911c438a7d410b",
      "review": "Revisada: estrutura conservada; sol removido, luminárias e reflexos internos motivados, exterior noturno.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/manifesto-ambientes.json",
      "rootReview": false,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Ambientes",
      "path": "game/images/evolucao/campus/laboratorio_noite.png",
      "before": null,
      "title": "laboratorio noite",
      "width": 1672,
      "height": 941,
      "sha256": "1016bcaf391bb942400ef2f67b65efe16e5a24c3808390f897c3540d1ae5303c",
      "review": "Âncora revisada: laboratório reconhecível, estação frontal utilizável, corredor central e porta esquerda livres. Telas vazias; quadro vazio. Bancadas laterais requerem oclusão para sentado.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/manifesto-ambientes.json",
      "rootReview": false,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Ambientes",
      "path": "game/images/evolucao/campus/laboratorio_dia.png",
      "before": null,
      "title": "laboratorio dia",
      "width": 1672,
      "height": 941,
      "sha256": "151bc6e622db2789c8cb02235d6251b19a59bca2692002ece384e5d7e2e63ed1",
      "review": "Revisada: posições conservadas, luminárias desligadas e sol pela direita. Monitor focal sem conteúdo mutável.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/manifesto-ambientes.json",
      "rootReview": false,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Ambientes",
      "path": "game/images/evolucao/interiores/saude_recepcao_dia.png",
      "before": null,
      "title": "saude recepcao dia",
      "width": 1672,
      "height": 941,
      "sha256": "b1c82823d0ba215cbf3d04873dfac9907ac3e51e97bda117844e2d153f8cb2c1",
      "review": "Âncora revisada: cadeiras azuis, TV vazia, bebedouro e balcão distinguem recepção. Duas portas à esquerda, piso livre. Recepcionista exige recorte local de balcão; visitante pode ficar à frente/lado.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/manifesto-ambientes.json",
      "rootReview": false,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Ambientes",
      "path": "game/images/evolucao/interiores/saude_recepcao_noite.png",
      "before": null,
      "title": "saude recepcao noite",
      "width": 1672,
      "height": 941,
      "sha256": "d4cac54491a67953768f6a7f111fe581d345d062b29393abe45e73cc05cbfd64",
      "review": "Revisada: mesmas portas/cadeiras/balcão, exterior escuro, sem manchas solares, fontes internas e reflexos plausíveis.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/manifesto-ambientes.json",
      "rootReview": false,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Ambientes",
      "path": "game/images/evolucao/interiores/saude_atendimento_dia.png",
      "before": null,
      "title": "saude atendimento dia",
      "width": 1672,
      "height": 941,
      "sha256": "7908eb61e63dda2de712e7522a633f7e82eed137692c5cb5ca2527c76637acd2",
      "review": "Âncora revisada: consulta privativa, janela alta fosca, saída esquerda, área de observador à esquerda. Tampo próximo do limite y600; documentos essenciais devem abrir em UI. Paciente/profissional sentados requerem pose e oclusão.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/manifesto-ambientes.json",
      "rootReview": false,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Ambientes",
      "path": "game/images/evolucao/interiores/saude_atendimento_noite.png",
      "before": null,
      "title": "saude atendimento noite",
      "width": 1672,
      "height": 941,
      "sha256": "40abd71c12ffe6fca73f5e5d49bd063b2635a1b3d9ec07e2945bc65df8720b73",
      "review": "Revisada: luz neutra interna mantém leitura, sombras solares removidas; móveis/porta/monitor conservados.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/manifesto-ambientes.json",
      "rootReview": false,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Ambientes",
      "path": "game/images/evolucao/cidade/praia_areia_tarde.png",
      "before": null,
      "title": "praia areia tarde",
      "width": 1672,
      "height": 941,
      "sha256": "bc832ca42c626d955f22298988575beda524331c6776477b9a0e80cd419a9468",
      "review": "Âncora revisada: areia seca/molhada distintas, baía calma compatível com orla, acesso por rampa à esquerda, centro amplo para NPC. Sem pertences pintados.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/manifesto-ambientes.json",
      "rootReview": false,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Ambientes",
      "path": "game/images/evolucao/cidade/praia_areia_manha.png",
      "before": null,
      "title": "praia areia manha",
      "width": 1672,
      "height": 941,
      "sha256": "7a5e387a1eadc252f67363d2eeb51c006f2b14de24061b19619e39a078ba12e1",
      "review": "Revisada: sombras alongadas, céu e água distintos; rampa, costa e marcos preservados. Direção solar é composição ficcional, não simulação geográfica.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/manifesto-ambientes.json",
      "rootReview": false,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Ambientes",
      "path": "game/images/evolucao/cidade/praia_areia_noite.png",
      "before": null,
      "title": "praia areia noite",
      "width": 1672,
      "height": 941,
      "sha256": "46449d8d7fed3e8317f836eb74d86485fa6101834b494eef57f3f1901bfe7713",
      "review": "Revisada: postes iluminam rampa/areia, mar reflete cidade, sem sol nem sombra diurna; centro legível, geometria conservada.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/manifesto-ambientes.json",
      "rootReview": false,
      "runtimeStatus": "Integrado na primeira onda · QA amostral documentado; sem regressão do checkout atual",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
    },
    {
      "group": "Trânsito ativo",
      "path": "game/images/bg/transito_manha.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-transito/transito_manha.png",
      "title": "transito manha",
      "width": 1536,
      "height": 1024,
      "sha256": "209079a5847ca72deab92e0229904d1a1952e7c4933cd9f4ef0f59fa9641e691",
      "review": "Inspecionado em prancha de conteúdo; texto miúdo/apoio pixel a pixel não certificados Tarde e noite reinspecionadas mostram URBANO legível; tarde quente e noite chuvosa preservam o contexto visual.",
      "manifest": "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json",
      "rootReview": false,
      "runtimeStatus": "URBANO tarde/noite entregues e reinspecionados; BOTAFOGO contextual de manhã. Não há geração de letreiro restante.",
      "userFeedback": "O letreiro do ônibus está ilegível. Frente: ctx_9a56a628d0ef.",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
      "runtimeStatusBeforeFeedback": "Remapeamento e dependências em andamento · QA integrado pendente",
      "versionHistory": [
        {
          "group": "Trânsito ativo",
          "path": "game/images/bg/transito_manha.png",
          "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-transito/transito_manha.png",
          "title": "transito manha",
          "width": 1536,
          "height": 1024,
          "sha256": "7baa42c5e9d2b381b399c124aeebab9862ff94e25abfef9e6a6f7d48d6041c03",
          "review": "Inspecionado e aceito pelo produtor; QA no motor pendente",
          "manifest": "docs/arte/producao-cenarios-2026-11-12/transito.json",
          "rootReview": false,
          "runtimeStatus": "Versão anterior documentada · em revisão por feedback do usuário, sem aceite atual",
          "userFeedback": "O letreiro do ônibus está ilegível. Frente: ctx_9a56a628d0ef.",
          "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
          "runtimeStatusBeforeFeedback": "Remapeamento e dependências em andamento · QA integrado pendente"
        }
      ],
      "runtimeLimit": "Revisão atual vinculada ao inventário e matriz67; capturas anteriores só valem para seus hashes. Não é aceite integral."
    },
    {
      "group": "Trânsito ativo",
      "path": "game/images/bg/transito_tarde.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/celina-transito-originais/transito_tarde.png",
      "title": "transito tarde",
      "width": 1536,
      "height": 1024,
      "sha256": "6e9431aca89d0412cb4f75fc2e8e44c1b9e1b55546e344fc77d221567b3cc7fc",
      "review": "Conteúdo visto em prancha e originais comparados; hashes do manifesto conferidos. Tarde e noite reinspecionadas mostram URBANO legível; tarde quente e noite chuvosa preservam o contexto visual.",
      "manifest": "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json",
      "rootReview": false,
      "runtimeStatus": "URBANO tarde/noite entregues e reinspecionados; BOTAFOGO contextual de manhã. Não há geração de letreiro restante.",
      "userFeedback": "O letreiro do ônibus está ilegível. Frente: ctx_9a56a628d0ef.",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
      "runtimeStatusBeforeFeedback": "Remapeamento e dependências em andamento · QA integrado pendente",
      "versionHistory": [
        {
          "group": "Trânsito ativo",
          "path": "game/images/bg/transito_tarde.png",
          "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-transito/transito_tarde.png",
          "title": "transito tarde",
          "width": 1536,
          "height": 1024,
          "sha256": "a12ae958e183f8724432e5cc9ed683e58660b0ada1f60f947f91399d3081ba1e",
          "review": "Inspecionado e aceito pelo produtor; QA no motor pendente",
          "manifest": "docs/arte/producao-cenarios-2026-11-12/transito.json",
          "rootReview": false,
          "runtimeStatus": "Versão anterior documentada · em revisão por feedback do usuário, sem aceite atual",
          "userFeedback": "O letreiro do ônibus está ilegível. Frente: ctx_9a56a628d0ef.",
          "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
          "runtimeStatusBeforeFeedback": "Remapeamento e dependências em andamento · QA integrado pendente"
        }
      ],
      "runtimeLimit": "Revisão atual vinculada ao inventário e matriz67; capturas anteriores só valem para seus hashes. Não é aceite integral."
    },
    {
      "group": "Trânsito ativo",
      "path": "game/images/bg/transito_noite.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/celina-transito-originais/transito_noite.png",
      "title": "transito noite",
      "width": 1536,
      "height": 1024,
      "sha256": "55911a55d30c816f6f2aff16d86389bba95911f1a8c2b7fb048d9057ef808d79",
      "review": "Conteúdo visto em prancha e originais comparados; hashes do manifesto conferidos. Tarde e noite reinspecionadas mostram URBANO legível; tarde quente e noite chuvosa preservam o contexto visual.",
      "manifest": "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json",
      "rootReview": false,
      "runtimeStatus": "URBANO tarde/noite entregues e reinspecionados; BOTAFOGO contextual de manhã. Não há geração de letreiro restante.",
      "userFeedback": "O letreiro do ônibus está ilegível. Frente: ctx_9a56a628d0ef.",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
      "runtimeStatusBeforeFeedback": "Remapeamento e dependências em andamento · QA integrado pendente",
      "versionHistory": [
        {
          "group": "Trânsito ativo",
          "path": "game/images/bg/transito_noite.png",
          "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-transito/transito_noite.png",
          "title": "transito noite",
          "width": 1536,
          "height": 1024,
          "sha256": "0bf5b9709e79bf3c5ab749438fa11d01ba30a48cd51df982823ec97679b74483",
          "review": "Inspecionado e aceito pelo produtor; QA no motor pendente",
          "manifest": "docs/arte/producao-cenarios-2026-11-12/transito.json",
          "rootReview": false,
          "runtimeStatus": "Versão anterior documentada · em revisão por feedback do usuário, sem aceite atual",
          "userFeedback": "O letreiro do ônibus está ilegível. Frente: ctx_9a56a628d0ef.",
          "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
          "runtimeStatusBeforeFeedback": "Remapeamento e dependências em andamento · QA integrado pendente"
        }
      ],
      "runtimeLimit": "Revisão atual vinculada ao inventário e matriz67; capturas anteriores só valem para seus hashes. Não é aceite integral."
    },
    {
      "group": "Escritórios por localidade",
      "path": "game/images/bg/escritorio_interior_tarde.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/escritorios-originais/escritorio_interior_tarde.png",
      "title": "escritorio interior tarde",
      "width": 1536,
      "height": 1024,
      "sha256": "455e6ff626d51e1ea989da3b3015463d0afdbca1b6e0e4be43e549979e3e5a12",
      "review": "Âncora aceita visualmente: câmera, mesas laterais/fundo, estante, pilares e circulação preservados. Sem pessoas e sem gráficos; materiais refinados. Exterior passa a campus baixo.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/escritorios.json",
      "rootReview": false,
      "runtimeStatus": "Consumidores remapeados pelo integrador · CGs e QA no motor pendentes"
    },
    {
      "group": "Escritórios por localidade",
      "path": "game/images/bg/compasso_escritorio_manha.png",
      "before": null,
      "title": "compasso escritorio manha",
      "width": 1536,
      "height": 1024,
      "sha256": "727f3eaa1a250646798032e33dac99b0508dfece6bf1ffd2ed5d41b68389e464",
      "review": "Âncora aceita: carpete fosco, baias/divisórias, laminado e vidro distintos da Saúde. Horizonte e telhados baixos sugerem andar elevado. Porta ao fundo esquerdo e corredor livres; monitores sem resultado.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/escritorios.json",
      "rootReview": false,
      "runtimeStatus": "Consumidores remapeados pelo integrador · CGs e QA no motor pendentes"
    },
    {
      "group": "Escritórios por localidade",
      "path": "game/images/bg/escritorio_interior_manha.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/escritorios-originais/escritorio_interior_manha.png",
      "title": "escritorio interior manha",
      "width": 1536,
      "height": 1024,
      "sha256": "6585145ffa36c7469e5e468614c1e42de92264e3d3768e106cd63a1f6becfd64",
      "review": "Aceita: geometria estável, luz matinal mais suave e sombras alongadas, sem mudança de mobiliário.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/escritorios.json",
      "rootReview": false,
      "runtimeStatus": "Consumidores remapeados pelo integrador · CGs e QA no motor pendentes"
    },
    {
      "group": "Escritórios por localidade",
      "path": "game/images/bg/escritorio_interior_noite.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/escritorios-originais/escritorio_interior_noite.png",
      "title": "escritorio interior noite",
      "width": 1536,
      "height": 1024,
      "sha256": "d2c5a42626f960a19d1678b773aa2ee59a068cd5c86348982f8834bda9df9839",
      "review": "Aceita: downlights e reflexos internos motivados; exterior noturno sem sombras solares. Sala preservada e telas neutras.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/escritorios.json",
      "rootReview": false,
      "runtimeStatus": "Consumidores remapeados pelo integrador · CGs e QA no motor pendentes"
    },
    {
      "group": "Escritórios por localidade",
      "path": "game/images/bg/escritorio_interior_vazio.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/escritorios-originais/escritorio_interior_vazio.png",
      "title": "escritorio interior vazio",
      "width": 1536,
      "height": 1024,
      "sha256": "9202d1af74f62b8b685ec5c403432d35cacb920346327e8f7bfb51a8bc27b7a1",
      "review": "Aceita: sala vazia com iluminação difusa, luminárias apagadas, mesma circulação; não representa elevador.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/escritorios.json",
      "rootReview": false,
      "runtimeStatus": "Consumidores remapeados pelo integrador · CGs e QA no motor pendentes"
    },
    {
      "group": "Escritórios por localidade",
      "path": "game/images/bg/escritorio_interior_festa.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/escritorios-originais/escritorio_interior_festa.png",
      "title": "escritorio interior festa",
      "width": 1536,
      "height": 1024,
      "sha256": "00642315c4d9a4e645e22bf95cb300032025aa3a24d9d34fa1745f14fd77d2ae",
      "review": "Inspecionado em prancha de conteúdo; texto miúdo/apoio pixel a pixel não certificados Prancha mostra três pessoas ao fundo trabalhando, bolo e decoração; monitores contêm documentos/código.",
      "manifest": "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json",
      "rootReview": false,
      "runtimeStatus": "Público/telas entregues; S4 monitores revisados e transição antes/durante/depois aprovada vida11 no hash dccebd1e… (1/2).",
      "userFeedback": "A festa está sem pessoas e sem conteúdo nas telas. Frente: ctx_c50e343fe49c.",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
      "runtimeStatusBeforeFeedback": "Consumidores remapeados pelo integrador · CGs e QA no motor pendentes",
      "versionHistory": [
        {
          "group": "Escritórios por localidade",
          "path": "game/images/bg/escritorio_interior_festa.png",
          "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/escritorios-originais/escritorio_interior_festa.png",
          "title": "escritorio interior festa",
          "width": 1536,
          "height": 1024,
          "sha256": "eb7603bc1101fa54cde581bca73fa0393d2aa509217c1bcbbf08d97721eb9633",
          "review": "Aceita como estado de festa: decoração e bolo lateral, monitores apagados, sem funcionários pintados. Cadeira esquerda intermediária sai para acomodar carrinho; corredor central preservado. Mudança temporária deve ser considerada no QA de sprites.",
          "manifest": "docs/arte/producao-cenarios-2026-11-12/escritorios.json",
          "rootReview": false,
          "runtimeStatus": "Versão anterior documentada · em revisão por feedback do usuário, sem aceite atual",
          "userFeedback": "A festa está sem pessoas e sem conteúdo nas telas. Frente: ctx_c50e343fe49c.",
          "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
          "runtimeStatusBeforeFeedback": "Consumidores remapeados pelo integrador · CGs e QA no motor pendentes"
        }
      ],
      "runtimeLimit": "Revisão atual vinculada ao inventário e matriz67; capturas anteriores só valem para seus hashes. Não é aceite integral."
    },
    {
      "group": "Escritórios por localidade",
      "path": "game/images/bg/compasso_escritorio_tarde.png",
      "before": null,
      "title": "compasso escritorio tarde",
      "width": 1536,
      "height": 1024,
      "sha256": "3f35bf0e9d0a93ecbd3f2befc1f94c4916f7da2a1caa382de43b318117c16340",
      "review": "Aceita: baias/câmera estáveis, sombras deslocadas no carpete, bordas de laminado/metal iluminadas, sem sol de pôr do sol.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/escritorios.json",
      "rootReview": false,
      "runtimeStatus": "Consumidores remapeados pelo integrador · CGs e QA no motor pendentes"
    },
    {
      "group": "Escritórios por localidade",
      "path": "game/images/bg/compasso_escritorio_noite.png",
      "before": null,
      "title": "compasso escritorio noite",
      "width": 1536,
      "height": 1024,
      "sha256": "b6aa60e8da58d2d19f1d23cdf7ae0f84295052c1d1c3dcf1d7d0e80d170e4cee",
      "review": "Aceita: skyline noturno, luminárias reais e reflexos internos, carpete fosco, geometria estável. Props da janela de mudança ficam em camada/CG.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/escritorios.json",
      "rootReview": false,
      "runtimeStatus": "Consumidores remapeados pelo integrador · CGs e QA no motor pendentes"
    },
    {
      "group": "Escritórios por localidade",
      "path": "game/images/bg/compasso_escritorio_festa.png",
      "before": null,
      "title": "compasso escritorio festa",
      "width": 1536,
      "height": 1024,
      "sha256": "70c64ad8497e8778315e989027e53e6d642db4905fc77a3b574303b5ac8c692f",
      "review": "Aceita como base de festa: luz geral apagada, bandeirinhas/bolo lateral, corredor livre e nenhuma pessoa trabalhando. Topo do bolo reservado para imagem SGC conforme escolha; não compõe a arte nesta entrega.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/escritorios.json",
      "rootReview": false,
      "runtimeStatus": "Versão anterior documentada · em revisão por feedback do usuário, sem aceite atual",
      "userFeedback": "A festa está sem pessoas e sem conteúdo nas telas. Frente: ctx_c50e343fe49c.",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
      "runtimeStatusBeforeFeedback": "Consumidores remapeados pelo integrador · CGs e QA no motor pendentes"
    },
    {
      "group": "Reuniões por localidade",
      "path": "game/images/bg/casarao_reuniao_dia.png",
      "before": null,
      "title": "casarao reuniao dia",
      "width": 1672,
      "height": 941,
      "sha256": "93c01932d764568c46061bd5851fc4ef2c932a0bc8c68529acac29442c3d4fa5",
      "review": true,
      "manifest": "docs/arte/producao-cenarios-2026-11-12/reunioes.json",
      "rootReview": false,
      "runtimeStatus": "Consumidores remapeados pelo integrador · QA no motor iniciado, resultado pendente"
    },
    {
      "group": "Reuniões por localidade",
      "path": "game/images/bg/torre_reuniao_dia.png",
      "before": null,
      "title": "torre reuniao dia",
      "width": 1672,
      "height": 941,
      "sha256": "b55c5e2f2d0dfb30de9341b433cc554dde3ea2286c39e23ee794eff398984188",
      "review": true,
      "manifest": "docs/arte/producao-cenarios-2026-11-12/reunioes.json",
      "rootReview": false,
      "runtimeStatus": "Consumidores remapeados pelo integrador · QA no motor iniciado, resultado pendente"
    },
    {
      "group": "Reuniões por localidade",
      "path": "game/images/bg/torre_cab_dia.png",
      "before": null,
      "title": "torre cab dia",
      "width": 1672,
      "height": 941,
      "sha256": "a794d5771b1ce3fea6bcd23a63010982882f4b0833e3f20050b87b2fae90cf5c",
      "review": true,
      "manifest": "docs/arte/producao-cenarios-2026-11-12/reunioes.json",
      "rootReview": false,
      "runtimeStatus": "Consumidores remapeados pelo integrador · QA no motor iniciado, resultado pendente"
    },
    {
      "group": "Reuniões por localidade",
      "path": "game/images/bg/torre_cab_noite.png",
      "before": null,
      "title": "torre cab noite",
      "width": 1672,
      "height": 941,
      "sha256": "40b75c57e7acfd3db08a3910b0ed0dd4ada3dd5368514d126b657d8d9f65b893",
      "review": true,
      "manifest": "docs/arte/producao-cenarios-2026-11-12/reunioes.json",
      "rootReview": false,
      "runtimeStatus": "Consumidores remapeados pelo integrador · QA no motor iniciado, resultado pendente"
    },
    {
      "group": "Café da esquina",
      "path": "game/images/bg/cafe_esquina_manha.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/correcao-vida-cafes-originais/cafe_esquina_manha.png",
      "title": "cafe esquina manha",
      "width": 1536,
      "height": 1024,
      "sha256": "a609f758e898083fbf2d4b857d66cc2c4990600404a08350901467769136025f",
      "review": "Lote estável reinspecionado com original; hash final confere com manifesto e fonte nativa. Cinco variantes com vitrine abastecida, louça/jarras, gravura botânica e atendente grisalho de avental verde trabalhando ao fundo; mesa da janela e cadeiras vazias. Variantes chuva e secas distintas.",
      "manifest": "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json",
      "rootReview": false,
      "runtimeStatus": "Cinco horários/climas entregues; dez cafés vistos vida9 e continuidade J2 dia/noite normal/ampliada/retorno aprovada vida12 (4/12).",
      "versionHistory": [
        {
          "group": "Café da esquina",
          "path": "game/images/bg/cafe_esquina_manha.png",
          "before": null,
          "title": "cafe esquina manha",
          "width": 1536,
          "height": 1024,
          "sha256": "37f8b29460dec0f1b478611338946362d8aa5a9dde1880c47bf0e6fbc2ad7f59",
          "review": "Quatro variantes inspecionadas pelo produtor. Noite seca; chuva diurna encoberta. J2_cafe ainda mostra a copa antiga e exige revisão de ambiente preservando Joice/pose/chuva.",
          "manifest": "docs/arte/producao-cenarios-2026-11-12/cafes.json",
          "rootReview": false,
          "runtimeStatus": "Encaminhado ao integrador · QA no motor pendente"
        }
      ],
      "runtimeLimit": "Revisão atual vinculada ao inventário e matriz67; capturas anteriores só valem para seus hashes. Não é aceite integral."
    },
    {
      "group": "Café da esquina",
      "path": "game/images/bg/cafe_esquina_tarde.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/correcao-vida-cafes-originais/cafe_esquina_tarde.png",
      "title": "cafe esquina tarde",
      "width": 1536,
      "height": 1024,
      "sha256": "f787fe23c3a57f7fd88096dd55e87abb6ca8464e2b6184a2eaa7cc468a9cfdcc",
      "review": "Lote estável reinspecionado com original; hash final confere com manifesto e fonte nativa. Cinco variantes com vitrine abastecida, louça/jarras, gravura botânica e atendente grisalho de avental verde trabalhando ao fundo; mesa da janela e cadeiras vazias. Variantes chuva e secas distintas.",
      "manifest": "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json",
      "rootReview": false,
      "runtimeStatus": "Cinco horários/climas entregues; dez cafés vistos vida9 e continuidade J2 dia/noite normal/ampliada/retorno aprovada vida12 (4/12).",
      "versionHistory": [
        {
          "group": "Café da esquina",
          "path": "game/images/bg/cafe_esquina_tarde.png",
          "before": null,
          "title": "cafe esquina tarde",
          "width": 1536,
          "height": 1024,
          "sha256": "4121a77087708b8c57d59d8164167bbf2dab64ef5fb29c2d13a1149601aa5466",
          "review": "Quatro variantes inspecionadas pelo produtor. Noite seca; chuva diurna encoberta. J2_cafe ainda mostra a copa antiga e exige revisão de ambiente preservando Joice/pose/chuva.",
          "manifest": "docs/arte/producao-cenarios-2026-11-12/cafes.json",
          "rootReview": false,
          "runtimeStatus": "Encaminhado ao integrador · QA no motor pendente"
        }
      ],
      "runtimeLimit": "Revisão atual vinculada ao inventário e matriz67; capturas anteriores só valem para seus hashes. Não é aceite integral."
    },
    {
      "group": "Café da esquina",
      "path": "game/images/bg/cafe_esquina_noite.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/correcao-vida-cafes-originais/cafe_esquina_noite.png",
      "title": "cafe esquina noite",
      "width": 1536,
      "height": 1024,
      "sha256": "4134bf5d25eac7bffe68928f589ad4d9239036a2d3b35a770e7a70707ef8deb1",
      "review": "Lote estável reinspecionado com original; hash final confere com manifesto e fonte nativa. Cinco variantes com vitrine abastecida, louça/jarras, gravura botânica e atendente grisalho de avental verde trabalhando ao fundo; mesa da janela e cadeiras vazias. Variantes chuva e secas distintas.",
      "manifest": "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json",
      "rootReview": false,
      "runtimeStatus": "Cinco horários/climas entregues; dez cafés vistos vida9 e continuidade J2 dia/noite normal/ampliada/retorno aprovada vida12 (4/12).",
      "versionHistory": [
        {
          "group": "Café da esquina",
          "path": "game/images/bg/cafe_esquina_noite.png",
          "before": null,
          "title": "cafe esquina noite",
          "width": 1536,
          "height": 1024,
          "sha256": "468ceefb62496d1b9ee8c98e0a58a7de1932d84ad2df65efc72dcbc8de9bc8c3",
          "review": "Quatro variantes inspecionadas pelo produtor. Noite seca; chuva diurna encoberta. J2_cafe ainda mostra a copa antiga e exige revisão de ambiente preservando Joice/pose/chuva.",
          "manifest": "docs/arte/producao-cenarios-2026-11-12/cafes.json",
          "rootReview": false,
          "runtimeStatus": "Encaminhado ao integrador · QA no motor pendente"
        }
      ],
      "runtimeLimit": "Revisão atual vinculada ao inventário e matriz67; capturas anteriores só valem para seus hashes. Não é aceite integral."
    },
    {
      "group": "Café da esquina",
      "path": "game/images/bg/cafe_esquina_chuva.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/correcao-vida-cafes-originais/cafe_esquina_chuva.png",
      "title": "cafe esquina chuva",
      "width": 1536,
      "height": 1024,
      "sha256": "b5bbb571ce36e16435d5523fbc908dc7eba163c3eb6aa588da847e1769b16fae",
      "review": "Lote estável reinspecionado com original; hash final confere com manifesto e fonte nativa. Cinco variantes com vitrine abastecida, louça/jarras, gravura botânica e atendente grisalho de avental verde trabalhando ao fundo; mesa da janela e cadeiras vazias. Variantes chuva e secas distintas.",
      "manifest": "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json",
      "rootReview": false,
      "runtimeStatus": "Cinco horários/climas entregues; dez cafés vistos vida9 e continuidade J2 dia/noite normal/ampliada/retorno aprovada vida12 (4/12).",
      "versionHistory": [
        {
          "group": "Café da esquina",
          "path": "game/images/bg/cafe_esquina_chuva.png",
          "before": null,
          "title": "cafe esquina chuva",
          "width": 1536,
          "height": 1024,
          "sha256": "0ff66f912454c7ff3fe4dc63467456efa45a3e52b93c2d9d6eb8e6fbc97c4b39",
          "review": "Quatro variantes inspecionadas pelo produtor. Noite seca; chuva diurna encoberta. J2_cafe ainda mostra a copa antiga e exige revisão de ambiente preservando Joice/pose/chuva.",
          "manifest": "docs/arte/producao-cenarios-2026-11-12/cafes.json",
          "rootReview": false,
          "runtimeStatus": "Encaminhado ao integrador · QA no motor pendente"
        }
      ],
      "runtimeLimit": "Revisão atual vinculada ao inventário e matriz67; capturas anteriores só valem para seus hashes. Não é aceite integral."
    },
    {
      "group": "Café público · térreo Casarão",
      "path": "game/images/bg/cafe_casarao_tarde.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/correcao-vida-cafes-originais/cafe_casarao_tarde.png",
      "title": "cafe casarao tarde",
      "width": 1536,
      "height": 1024,
      "sha256": "e48f2ed547d1ce8c897f9f7118604fb2ec78cb9a13b6a68b48dbdabb6fb9e9f2",
      "review": "Lote estável reinspecionado com original; hash final confere com manifesto e fonte nativa. Três horários com alimentos na vitrine, louça/cerâmica, duas gravuras de fachadas e atendente de coque ao fundo direito; arcos, mesa e passagem da escada livres.",
      "manifest": "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json",
      "rootReview": false,
      "runtimeStatus": "Vitrine, louça, gravuras e atendente entregues; três horários vistos no lote dos dez cafés pelo integrador vida9.",
      "versionHistory": [
        {
          "group": "Café público · térreo Casarão",
          "path": "game/images/bg/cafe_casarao_tarde.png",
          "before": null,
          "title": "cafe casarao tarde",
          "width": 1536,
          "height": 1024,
          "sha256": "653a5904d78a13dae91d81215e694fdbdb540d205d208209745571d311f4cab1",
          "review": "Três variantes inspecionadas pelo produtor. Mesa cruza parte da faixa de diálogo ampliado: apoio, legibilidade e oclusão pendentes no motor. Noite acrescenta duas arandelas; não presumir crossfade alinhado.",
          "manifest": "docs/arte/producao-cenarios-2026-11-12/cafes.json",
          "rootReview": false,
          "runtimeStatus": "Encaminhado ao integrador · QA no motor pendente"
        }
      ],
      "runtimeLimit": "Revisão atual vinculada ao inventário e matriz67; capturas anteriores só valem para seus hashes. Não é aceite integral."
    },
    {
      "group": "Café público · térreo Casarão",
      "path": "game/images/bg/cafe_casarao_dia.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/correcao-vida-cafes-originais/cafe_casarao_dia.png",
      "title": "cafe casarao dia",
      "width": 1536,
      "height": 1024,
      "sha256": "d525806e3d9791053a3fb8ba6b329d4bf4a9087ecb5e86eb789edcea5d43b6e1",
      "review": "Lote estável reinspecionado com original; hash final confere com manifesto e fonte nativa. Três horários com alimentos na vitrine, louça/cerâmica, duas gravuras de fachadas e atendente de coque ao fundo direito; arcos, mesa e passagem da escada livres.",
      "manifest": "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json",
      "rootReview": false,
      "runtimeStatus": "Vitrine, louça, gravuras e atendente entregues; três horários vistos no lote dos dez cafés pelo integrador vida9.",
      "versionHistory": [
        {
          "group": "Café público · térreo Casarão",
          "path": "game/images/bg/cafe_casarao_dia.png",
          "before": null,
          "title": "cafe casarao dia",
          "width": 1536,
          "height": 1024,
          "sha256": "c1902fe0e7511dfe015b34b25a8267a7f13c2a348aadc269c084b2e9b65d5a44",
          "review": "Três variantes inspecionadas pelo produtor. Mesa cruza parte da faixa de diálogo ampliado: apoio, legibilidade e oclusão pendentes no motor. Noite acrescenta duas arandelas; não presumir crossfade alinhado.",
          "manifest": "docs/arte/producao-cenarios-2026-11-12/cafes.json",
          "rootReview": false,
          "runtimeStatus": "Encaminhado ao integrador · QA no motor pendente"
        }
      ],
      "runtimeLimit": "Revisão atual vinculada ao inventário e matriz67; capturas anteriores só valem para seus hashes. Não é aceite integral."
    },
    {
      "group": "Café público · térreo Casarão",
      "path": "game/images/bg/cafe_casarao_noite.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/correcao-vida-cafes-originais/cafe_casarao_noite.png",
      "title": "cafe casarao noite",
      "width": 1536,
      "height": 1024,
      "sha256": "1b8952affa7037ef8366c9ade632bb89ba0c5ca6661a3740563e0446a2ca7071",
      "review": "Lote estável reinspecionado com original; hash final confere com manifesto e fonte nativa. Três horários com alimentos na vitrine, louça/cerâmica, duas gravuras de fachadas e atendente de coque ao fundo direito; arcos, mesa e passagem da escada livres.",
      "manifest": "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json",
      "rootReview": false,
      "runtimeStatus": "Vitrine, louça, gravuras e atendente entregues; três horários vistos no lote dos dez cafés pelo integrador vida9.",
      "versionHistory": [
        {
          "group": "Café público · térreo Casarão",
          "path": "game/images/bg/cafe_casarao_noite.png",
          "before": null,
          "title": "cafe casarao noite",
          "width": 1536,
          "height": 1024,
          "sha256": "03706ba6d5d00c8451b762bd2760902a15ecb1935f0b548ba064a90810bb95ab",
          "review": "Três variantes inspecionadas pelo produtor. Mesa cruza parte da faixa de diálogo ampliado: apoio, legibilidade e oclusão pendentes no motor. Noite acrescenta duas arandelas; não presumir crossfade alinhado.",
          "manifest": "docs/arte/producao-cenarios-2026-11-12/cafes.json",
          "rootReview": false,
          "runtimeStatus": "Encaminhado ao integrador · QA no motor pendente"
        }
      ],
      "runtimeLimit": "Revisão atual vinculada ao inventário e matriz67; capturas anteriores só valem para seus hashes. Não é aceite integral."
    },
    {
      "group": "Café público · térreo Torre",
      "path": "game/images/bg/cafe_torre_terreo_dia.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/correcao-vida-cafes-originais/cafe_torre_terreo_dia.png",
      "title": "cafe torre terreo dia",
      "width": 1536,
      "height": 1024,
      "sha256": "021952452393b92ec85c00ef5ba20700d69bc83152dbd18f56da243d8492f99a",
      "review": "Lote estável reinspecionado com original; hash final confere com manifesto e fonte nativa. Dia/noite com alimentos na vitrine, louça/jarra, gravuras botânicas, suculenta e atendente servindo água; entrada e mesas livres.",
      "manifest": "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json",
      "rootReview": false,
      "runtimeStatus": "Vitrine, louça, gravura, planta e atendente entregues; dois horários vistos no lote dos dez cafés vida9.",
      "versionHistory": [
        {
          "group": "Café público · térreo Torre",
          "path": "game/images/bg/cafe_torre_terreo_dia.png",
          "before": null,
          "title": "cafe torre terreo dia",
          "width": 1536,
          "height": 1024,
          "sha256": "195ae99ab1e47c216ec68538d826de8fb3e789b3cf51b79581bf96efa22562c1",
          "review": "Dia/noite inspecionados pelo produtor; acesso comercial distinto do hall e da copa interna. Personagem sentado exige pose e oclusão próprias.",
          "manifest": "docs/arte/producao-cenarios-2026-11-12/cafes.json",
          "rootReview": false,
          "runtimeStatus": "Encaminhado ao integrador · QA no motor pendente"
        }
      ],
      "runtimeLimit": "Revisão atual vinculada ao inventário e matriz67; capturas anteriores só valem para seus hashes. Não é aceite integral."
    },
    {
      "group": "Café público · térreo Torre",
      "path": "game/images/bg/cafe_torre_terreo_noite.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/correcao-vida-cafes-originais/cafe_torre_terreo_noite.png",
      "title": "cafe torre terreo noite",
      "width": 1536,
      "height": 1024,
      "sha256": "6588c2739540bca91886f763909231f0a3f7168bf1c82090bcd10ea031498a9d",
      "review": "Lote estável reinspecionado com original; hash final confere com manifesto e fonte nativa. Dia/noite com alimentos na vitrine, louça/jarra, gravuras botânicas, suculenta e atendente servindo água; entrada e mesas livres.",
      "manifest": "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json",
      "rootReview": false,
      "runtimeStatus": "Vitrine, louça, gravura, planta e atendente entregues; dois horários vistos no lote dos dez cafés vida9.",
      "versionHistory": [
        {
          "group": "Café público · térreo Torre",
          "path": "game/images/bg/cafe_torre_terreo_noite.png",
          "before": null,
          "title": "cafe torre terreo noite",
          "width": 1536,
          "height": 1024,
          "sha256": "49c00c029dee57cb875a318facb9170d53c763dc5328a2580174a72ddff8bb3b",
          "review": "Dia/noite inspecionados pelo produtor; acesso comercial distinto do hall e da copa interna. Personagem sentado exige pose e oclusão próprias.",
          "manifest": "docs/arte/producao-cenarios-2026-11-12/cafes.json",
          "rootReview": false,
          "runtimeStatus": "Encaminhado ao integrador · QA no motor pendente"
        }
      ],
      "runtimeLimit": "Revisão atual vinculada ao inventário e matriz67; capturas anteriores só valem para seus hashes. Não é aceite integral."
    },
    {
      "group": "Copa interna · Torre",
      "path": "game/images/bg/copa_torre_tarde.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/vida-copas-internas-originais/copa_torre_tarde.png",
      "title": "copa torre tarde",
      "width": 1536,
      "height": 1024,
      "sha256": "3b47b07c32863c8a710fa1ce9840e2e8e1c270fed92007eb1f184363ad09a059",
      "review": "Xícaras, bandeja e escorredor entregues, originais preservados; co_07 capturada normal/ampliada na janela de áudio. Não requer atendente comercial.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/vida-copas-internas.json",
      "rootReview": false,
      "runtimeStatus": "QA normal/ampliada confirmado na janela áudio/copas",
      "versionHistory": [
        {
          "sha256": "3c87f80df83b13b041df771d46fa750922035aedc4060d1ffacd7afb5d97f004",
          "review": "Tarde inspecionada pelo produtor para co_07_cafe. Andar não especificado; não apresentar como prova do piso 12 ou 15. Mesa/bancada e objetos exigem conferência no motor."
        }
      ],
      "runtimeCapture": "docs/arte/producao-cenarios-2026-11-12/evidencias-audio-contextos/copa_corporativo_False.png"
    },
    {
      "group": "Refeitório · Polo",
      "path": "game/images/bg/refeitorio_tarde.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais/refeitorios/refeitorio_tarde.png",
      "title": "refeitorio tarde",
      "width": 1672,
      "height": 941,
      "sha256": "f86acc7e35d90d2fcbc5ac1d298dd38f984b4b0de49e1fd278637a07269480fe",
      "review": "Produtor inspecionou reconstrução funcional do antigo bar/restaurante. Noite nativa 1671×941 versus dia 1672×941: não garantir dissolução alinhada; rever geometria antiga e apoios no motor.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/refeitorios.json",
      "rootReview": false,
      "runtimeStatus": "Arte entregue e revisada pelo produtor · QA no motor pendente"
    },
    {
      "group": "Refeitório · Polo",
      "path": "game/images/bg/refeitorio_noite.png",
      "before": null,
      "title": "refeitorio noite",
      "width": 1671,
      "height": 941,
      "sha256": "77285b20480f4744fbe8d0ae2a5cc26fb448ca67b5fafaf5e868a5de48d28be0",
      "review": "Produtor inspecionou reconstrução funcional do antigo bar/restaurante. Noite nativa 1671×941 versus dia 1672×941: não garantir dissolução alinhada; rever geometria antiga e apoios no motor.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/refeitorios.json",
      "rootReview": false,
      "runtimeStatus": "Arte entregue e revisada pelo produtor · QA no motor pendente"
    },
    {
      "group": "Refeitório · Torre",
      "path": "game/images/bg/refeitorio_torre_tarde.png",
      "before": null,
      "title": "refeitorio torre tarde",
      "width": 1672,
      "height": 941,
      "sha256": "84c015371e84cb024fa1125edba0b5943ba31d4dbe1eba2f1a8c4e1b8a0a302e",
      "review": "Produtor inspecionou salão do segundo andar, bufê/devolução e mesas central/janela para co_10. Apoio, poses e oclusão ainda precisam de QA no motor.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/refeitorios.json",
      "rootReview": false,
      "runtimeStatus": "Arte entregue e revisada pelo produtor · QA no motor pendente"
    },
    {
      "group": "Refeitório · Torre",
      "path": "game/images/bg/refeitorio_torre_noite.png",
      "before": null,
      "title": "refeitorio torre noite",
      "width": 1672,
      "height": 941,
      "sha256": "c670b5039d575e53a39a1ab677f91440d5ec10114dcebd31fe4f2551b33a6ea0",
      "review": "Produtor inspecionou salão do segundo andar, bufê/devolução e mesas central/janela para co_10. Apoio, poses e oclusão ainda precisam de QA no motor.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/refeitorios.json",
      "rootReview": false,
      "runtimeStatus": "Arte entregue e revisada pelo produtor · QA no motor pendente"
    },
    {
      "group": "Bandejão · Universidade",
      "path": "game/images/bg/bandejao_universitario_tarde.png",
      "before": null,
      "title": "bandejao universitario tarde",
      "width": 1672,
      "height": 941,
      "sha256": "ff604b199c8181358f9ead4e29915b42b02371caedb26e61a1938424cb08dfdf",
      "review": "Produtor inspecionou concreto, azulejos verdes e bancos coletivos; mesa recuada e luminárias estabilizadas antes da noite. Poses/oclusão não estão certificadas.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/refeitorios.json",
      "rootReview": false,
      "runtimeStatus": "Arte entregue e revisada pelo produtor · QA no motor pendente"
    },
    {
      "group": "Bandejão · Universidade",
      "path": "game/images/bg/bandejao_universitario_noite.png",
      "before": null,
      "title": "bandejao universitario noite",
      "width": 1672,
      "height": 941,
      "sha256": "c7f517661defc7e09bdbbeef4ee7a7fc8a65cd3e74f0d6f5d30808c6b695f6cb",
      "review": "Produtor inspecionou concreto, azulejos verdes e bancos coletivos; mesa recuada e luminárias estabilizadas antes da noite. Poses/oclusão não estão certificadas.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/refeitorios.json",
      "rootReview": false,
      "runtimeStatus": "Arte entregue e revisada pelo produtor · QA no motor pendente"
    },
    {
      "group": "Copa interna · Casarão",
      "path": "game/images/bg/copa_casarao_tarde.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/vida-copas-internas-originais/copa_casarao_tarde.png",
      "title": "copa casarao tarde",
      "width": 1672,
      "height": 941,
      "sha256": "9802ee5d7864a0b6d81695ceab71d158d432dc08a432489f8721fd6339f737c6",
      "review": "Louça/escorredor entregues na copa vazia; almoço exclusivo com quatro travessas consumido somente em st_10. Corte posterior deixa farofa fora do quadro, sem alterar roteiro. Normal/ampliada/transição verificados.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/vida-copas-internas.json",
      "rootReview": false,
      "runtimeStatus": "QA normal/ampliada confirmado na janela áudio/copas",
      "versionHistory": [
        {
          "sha256": "d16bece0dd4913ff6734cc9d8f1f7655264b6612221734140a41db80e6e9788e",
          "review": "Produtor inspecionou cozinha de apoio e mesa longa para st_10; distinta do café público térreo. Marmitas, pessoas e travessas são camadas de cena; apoio e diálogo ampliado pendentes."
        }
      ],
      "runtimeCapture": "docs/arte/producao-cenarios-2026-11-12/evidencias-audio-contextos/copa_startup_False.png"
    },
    {
      "group": "CG café e entrevista",
      "path": "game/images/cgs/j2_cafe.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/cgs-cafe-continuidade-vida-originais/j2_cafe.png",
      "title": "j2 cafe",
      "width": 1672,
      "height": 941,
      "sha256": "290728e20a0c2c1bed0406b4f73075467319b3ec3cdc417fbcf7804c04b7f0ec",
      "review": "Continuidade de vitrine/louça/decoração/atendente reinspecionada; Joice, gesto e único reflexo humano visualmente consistentes.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/cgs-cafe-continuidade-vida.json",
      "rootReview": false,
      "runtimeStatus": "QA vida12 aprovado: 4 casos/12 asserções no conjunto dia/noite normal/ampliada e retorno",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-localidades.md",
      "runtimeReportLabel": "Integração de localidades: CGs, capturas e limites",
      "runtimeCapture": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida12-cafe_cg_False.png",
      "runtimeLimit": "Diálogo ampliado cobre mãos e parte da mesa; rosto/reflexo/atendente livres. Sem aprovação de áudio final/web/campanha inteira.",
      "versionHistory": [
        {
          "sha256": "d92a0b857f6dc502b9368b914107c7bb8ede75afbc782ebe366b5d7da2bed916",
          "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-cgs-cafe-entrevista/j2_cafe.png",
          "review": "Produtor inspecionou a saída e suas referências. J2 preserva Joice/pose/chuva; U2 preserva atuação/props com arquitetura do Casarão. Revisar mãos, mesas e diálogo ampliado; seletores noturnos e QA no motor pendentes.",
          "runtimeCapture": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/cgs-mare1/cg_j2_cafe_maior.png",
          "runtimeLimit": "J2/U2: caixa ampliada cobre objetos inferiores e parte das mãos; rostos e gesto principal preservados. Ocultar interface permite ver a composição inteira."
        }
      ],
      "status": "QA vida12 aprovado: 4 casos/12 asserções no conjunto dia/noite normal/ampliada e retorno"
    },
    {
      "group": "CG café e entrevista",
      "path": "game/images/cgs/u2.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-cgs-cafe-entrevista/u2.png",
      "title": "u2",
      "width": 1672,
      "height": 941,
      "sha256": "349d8f49048d9135c933432556287b98afed5a60b4e75069239e595f91a4619b",
      "review": "Produtor inspecionou a saída e suas referências. J2 preserva Joice/pose/chuva; U2 preserva atuação/props com arquitetura do Casarão. Revisar mãos, mesas e diálogo ampliado; seletores noturnos e QA no motor pendentes.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/cgs-cafe-entrevista.json",
      "rootReview": false,
      "runtimeStatus": "Integrado · capturado com diálogo normal/ampliado pelo integrador · QA parcial, sem aceite global",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-localidades.md",
      "runtimeReportLabel": "Integração de localidades: CGs, capturas e limites",
      "runtimeCapture": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/cgs-mare1/cg_u2_maior.png",
      "runtimeLimit": "J2/U2: caixa ampliada cobre objetos inferiores e parte das mãos; rostos e gesto principal preservados. Ocultar interface permite ver a composição inteira."
    },
    {
      "group": "CG café e entrevista",
      "path": "game/images/cgs/j2_cafe_noite.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/cgs-cafe-continuidade-vida-originais/j2_cafe_noite.png",
      "title": "j2 cafe noite",
      "width": 1672,
      "height": 941,
      "sha256": "f17595742558286619adf234e8fbc048447f7732c4b5917b1caded8e33d994b0",
      "review": "Continuidade de vitrine/louça/decoração/atendente reinspecionada; Joice, gesto e único reflexo humano visualmente consistentes.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/cgs-cafe-continuidade-vida.json",
      "rootReview": false,
      "runtimeStatus": "QA vida12 aprovado: 4 casos/12 asserções no conjunto dia/noite normal/ampliada e retorno",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-localidades.md",
      "runtimeReportLabel": "Integração de localidades: CGs, capturas e limites",
      "runtimeCapture": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida12-cafe_cg_True.png",
      "runtimeLimit": "Diálogo ampliado cobre mãos e parte da mesa; rosto/reflexo/atendente livres. Sem aprovação de áudio final/web/campanha inteira.",
      "versionHistory": [
        {
          "sha256": "930e39c4a683feec2e37572997bfc87e5bf137f8ca84b13e063f3ef8bdc5bbaa",
          "before": null,
          "review": "Produtor inspecionou a saída e suas referências. J2 preserva Joice/pose/chuva; U2 preserva atuação/props com arquitetura do Casarão. Revisar mãos, mesas e diálogo ampliado; seletores noturnos e QA no motor pendentes.",
          "runtimeCapture": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/cgs-mare1/cg_j2_cafe_noite_maior.png",
          "runtimeLimit": "J2/U2: caixa ampliada cobre objetos inferiores e parte das mãos; rostos e gesto principal preservados. Ocultar interface permite ver a composição inteira."
        }
      ],
      "status": "QA vida12 aprovado: 4 casos/12 asserções no conjunto dia/noite normal/ampliada e retorno"
    },
    {
      "group": "Café da esquina · chuva noturna",
      "path": "game/images/bg/cafe_esquina_chuva_noite.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/correcao-vida-cafes-originais/cafe_esquina_chuva_noite.png",
      "title": "cafe esquina chuva noite",
      "width": 1536,
      "height": 1024,
      "sha256": "7218183d56e7c3fab069710dfc35a60dbe09f1cc5af8c7547374f23f9bf3da88",
      "review": "Lote estável reinspecionado com original; hash final confere com manifesto e fonte nativa. Cinco variantes com vitrine abastecida, louça/jarras, gravura botânica e atendente grisalho de avental verde trabalhando ao fundo; mesa da janela e cadeiras vazias. Variantes chuva e secas distintas.",
      "manifest": "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json",
      "rootReview": false,
      "runtimeStatus": "Cinco horários/climas entregues; dez cafés vistos vida9 e continuidade J2 dia/noite normal/ampliada/retorno aprovada vida12 (4/12).",
      "versionHistory": [
        {
          "group": "Café da esquina · chuva noturna",
          "path": "game/images/bg/cafe_esquina_chuva_noite.png",
          "before": null,
          "title": "cafe esquina chuva noite",
          "width": 1536,
          "height": 1024,
          "sha256": "b59787302af97f5a6e124ac32e1cc18d68156f22eb6939692ec4cebfa930340a",
          "review": "Produtor inspecionou chuva noturna com interior seco; uso previsto em foto_joice a partir das 18h. Restaurar contexto na saída; não chuva universal.",
          "manifest": "docs/arte/producao-cenarios-2026-11-12/cafes.json",
          "rootReview": false,
          "runtimeStatus": "Entregue e revisado pelo produtor · seleção/QA no motor pendentes"
        }
      ],
      "runtimeLimit": "Revisão atual vinculada ao inventário e matriz67; capturas anteriores só valem para seus hashes. Não é aceite integral."
    },
    {
      "group": "CG escritórios · Polo Saúde",
      "path": "game/images/cgs/s1.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/cgs-escritorios-originais/s1.png",
      "title": "S1",
      "width": 1672,
      "height": 941,
      "sha256": "174de547274e21ec8fa2c422c471a6cbb6a0253494f69ad255b0510c59b6229b",
      "review": "Revisão do produtor: Aceita visualmente: quatro pessoas preservadas, identidade/roupa/tablet/gesto mantidos; campus baixo e materiais do Polo, telas sem dashboards. Mantém enquadramento de acolhimento pela porta. Integração e QA final pendentes.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/cgs-escritorios.json",
      "rootReview": false,
      "runtimeStatus": "Integrado · capturado com diálogo normal/ampliado pelo integrador · QA parcial, sem aceite global",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-localidades.md",
      "runtimeReportLabel": "Integração de localidades: CGs, capturas e limites",
      "runtimeCapture": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/cgs-mare1/cg_s1_maior.png",
      "runtimeLimit": "Captura de composição não aprova todas as falas e estados da campanha."
    },
    {
      "group": "CG escritórios · Polo Saúde",
      "path": "game/images/cgs/s4.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/cgs-escritorios-originais/s4-antes-continuidade-vida.png",
      "title": "S4",
      "width": 1672,
      "height": 941,
      "sha256": "dccebd1e050ffbdbbae7b96419cbbf140b5b3c84c5afe3d0045f02c78dc54fbe",
      "review": "Reinspeção documental: cinco pessoas, gestos, bolo e câmera visualmente consistentes; monitores com trabalho neutro.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/cgs-escritorios.json",
      "rootReview": false,
      "runtimeStatus": "Integrado · capturado com diálogo normal/ampliado pelo integrador · QA parcial, sem aceite global",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-localidades.md",
      "runtimeReportLabel": "Integração de localidades: CGs, capturas e limites",
      "runtimeCapture": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida11-festa_s4.png",
      "runtimeLimit": "vida11: transição antes/durante/depois passou1caso/2asserções no hash final; não campanha inteira, web ou áudio.",
      "versionHistory": [
        {
          "sha256": "15fe03f66ecd8f60cbd3650daa9bce00c5018eeb290a7d0be40492776746ee39",
          "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/cgs-escritorios-originais/s4.png",
          "review": "Revisão do produtor: Aceita: cinco pessoas/roupas preservadas, aniversário e contracampo mantidos; carrinho lateral, campus e monitores desligados. Velas acesas pertencem ao instante da CG, anterior BG tinha preparação. Integração e QA final pendentes.",
          "runtimeCapture": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/cgs-mare1/cg_s4_maior.png",
          "runtimeLimit": "Captura de composição não aprova todas as falas e estados da campanha."
        }
      ]
    },
    {
      "group": "CG escritórios · Torre Compasso",
      "path": "game/images/cgs/c1.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/cgs-escritorios-originais/c1.png",
      "title": "C1",
      "width": 1672,
      "height": 941,
      "sha256": "7acf697f6811d01483a9a1ffd40c42cd5002dc1a829665817b85aa4faf920234",
      "review": "Revisão do produtor: Aceita visualmente: mentora única, roupa/rosto/gesto e objetos preservados, ambiente Compasso legível, monitor frontal neutro para composição. Área será medida antes de transferir ao integrador. Integração e QA final pendentes. C1 depende do overlay co_sgc_legado; não apresentar os dados usando somente a base neutra.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/cgs-escritorios.json",
      "rootReview": false,
      "runtimeStatus": "Integrado · capturado com diálogo normal/ampliado pelo integrador · QA parcial, sem aceite global",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-localidades.md",
      "runtimeReportLabel": "Integração de localidades: CGs, capturas e limites",
      "runtimeCapture": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/cgs-mare1/cg_c1_maior.png",
      "runtimeLimit": "C1: overlay SGC integrado no monitor e legível acima da caixa ampliada."
    },
    {
      "group": "CG escritórios · Torre Compasso",
      "path": "game/images/cgs/c2.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/cgs-escritorios-originais/c2.png",
      "title": "C2",
      "width": 1672,
      "height": 941,
      "sha256": "177d7a5baf39a79a4dac6987c2143edcea3508b6161722a5561ae78b5ab100dc",
      "review": "Revisão do produtor: Aceita após ajuste: cinco pessoas, tatuagem triangular e cartão aberto preservados; bolo SGC com 48213/Resolvido e Solução vazia, caneca azul/branca, carpete/baias, luz geral apagada. Evento é 25 anos de empresa. Integração e QA final pendentes.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/cgs-escritorios.json",
      "rootReview": false,
      "runtimeStatus": "Integrado · capturado com diálogo normal/ampliado pelo integrador · QA parcial, sem aceite global",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-localidades.md",
      "runtimeReportLabel": "Integração de localidades: CGs, capturas e limites",
      "runtimeCapture": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/cgs-mare1/cg_c2_maior.png",
      "runtimeLimit": "Captura de composição não aprova todas as falas e estados da campanha."
    },
    {
      "group": "CG escritórios · Torre Compasso",
      "path": "game/images/cgs/c3.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/cgs-escritorios-originais/c3.png",
      "title": "C3",
      "width": 1672,
      "height": 941,
      "sha256": "2070d36ac7fa7d7da0a354637b89aba482557b7e8d48a6df6b9ad817881d32c0",
      "review": "Revisão do produtor: Aprovada visualmente após correção: duas pessoas, tatuagem triangular fechada, roupas e objetos preservados; escritório alto Compasso, noite e materiais neutros; telas sem progresso e checklist desmarcado antes da janela. Integração e QA final pendentes.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/cgs-escritorios.json",
      "rootReview": false,
      "runtimeStatus": "Integrado · capturado com diálogo normal/ampliado pelo integrador · QA parcial, sem aceite global",
      "runtimeReport": "docs/arte/producao-cenarios-2026-11-12/integracao-localidades.md",
      "runtimeReportLabel": "Integração de localidades: CGs, capturas e limites",
      "runtimeCapture": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/cgs-mare1/cg_c3_maior.png",
      "runtimeLimit": "Captura de composição não aprova todas as falas e estados da campanha."
    },
    {
      "group": "Cozinha · República",
      "path": "game/images/favores/bg/republica_cozinha_tarde.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/correcao-vida-cozinhas-originais/republica_cozinha_tarde.png",
      "title": "republica cozinha tarde",
      "width": 1536,
      "height": 1024,
      "sha256": "ec14b45a6a10d37ffc6856cdaa290983faa7f2a3405b7575a871c08b4f31a81f",
      "review": "Lote estável reinspecionado com original; hash final confere com manifesto e fonte nativa. Câmeras ampla dia/noite com estante abastecida de pratos, canecas, recipientes e panelas; café lateral, utensílios e pano vistos também na câmera fechada noturna. Fogão, apoio à esquerda da pia, mesa e circulação livres.",
      "manifest": "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json",
      "rootReview": false,
      "runtimeStatus": "Seis correções de cozinhas entregues; apoios de panela/bilhete reservados. Integração usa caminhos existentes; recaptura pendente.",
      "userFeedback": "A cozinha da República ainda parece vazia. Frente: ctx_5f233e1f0587.",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
      "runtimeStatusBeforeFeedback": "Bases revisadas pelo produtor · integração/composição e QA pendentes",
      "versionHistory": [
        {
          "group": "Cozinha · República",
          "path": "game/images/favores/bg/republica_cozinha_tarde.png",
          "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-cozinha-cinema/republica_cozinha_tarde.png",
          "title": "republica cozinha tarde",
          "width": 1536,
          "height": 1024,
          "sha256": "75574b8ef4b4e893cecbd38138777f964caa1bdb8a1cca102847d4f8650a5131",
          "review": "Inspeção do produtor: Âncora aceita após inspeção: eletrodomésticos/apoios e corredor conservados; materiais distintos, desgaste localizado, louça permanente na prateleira alta. Sem comida/panela/bilhete fixo.",
          "manifest": "docs/arte/producao-cenarios-2026-11-12/manifesto-cozinha-cinema.json",
          "rootReview": false,
          "runtimeStatus": "Versão anterior documentada · em revisão por feedback do usuário, sem aceite atual",
          "userFeedback": "A cozinha da República ainda parece vazia. Frente: ctx_5f233e1f0587.",
          "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
          "runtimeStatusBeforeFeedback": "Bases revisadas pelo produtor · integração/composição e QA pendentes"
        }
      ],
      "runtimeLimit": "Revisão atual vinculada ao inventário e matriz67; capturas anteriores só valem para seus hashes. Não é aceite integral."
    },
    {
      "group": "Cozinha · República",
      "path": "game/images/favores/bg/republica_cozinha_noite.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/correcao-vida-cozinhas-originais/republica_cozinha_noite.png",
      "title": "republica cozinha noite",
      "width": 1536,
      "height": 1024,
      "sha256": "69fb3f230f75db51ce1f7801f85dddc8d54a0ad4742d97a6aafe7b49a1e337a0",
      "review": "Lote estável reinspecionado com original; hash final confere com manifesto e fonte nativa. Câmeras ampla dia/noite com estante abastecida de pratos, canecas, recipientes e panelas; café lateral, utensílios e pano vistos também na câmera fechada noturna. Fogão, apoio à esquerda da pia, mesa e circulação livres.",
      "manifest": "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json",
      "rootReview": false,
      "runtimeStatus": "Seis correções de cozinhas entregues; apoios de panela/bilhete reservados. Integração usa caminhos existentes; recaptura pendente.",
      "userFeedback": "A cozinha da República ainda parece vazia. Frente: ctx_5f233e1f0587.",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
      "runtimeStatusBeforeFeedback": "Bases revisadas pelo produtor · integração/composição e QA pendentes",
      "versionHistory": [
        {
          "group": "Cozinha · República",
          "path": "game/images/favores/bg/republica_cozinha_noite.png",
          "before": null,
          "title": "republica cozinha noite",
          "width": 1536,
          "height": 1024,
          "sha256": "95672602a8a24f2e1fe1fd3cbf767a454684d06dc18b1fffeb6dcd82982fd0c7",
          "review": "Inspeção do produtor: Noite aceita: sol retirado, luminárias locais e reflexos na janela, geometria/apoios conservados.",
          "manifest": "docs/arte/producao-cenarios-2026-11-12/manifesto-cozinha-cinema.json",
          "rootReview": false,
          "runtimeStatus": "Versão anterior documentada · em revisão por feedback do usuário, sem aceite atual",
          "userFeedback": "A cozinha da República ainda parece vazia. Frente: ctx_5f233e1f0587.",
          "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
          "runtimeStatusBeforeFeedback": "Bases revisadas pelo produtor · integração/composição e QA pendentes"
        }
      ],
      "runtimeLimit": "Revisão atual vinculada ao inventário e matriz67; capturas anteriores só valem para seus hashes. Não é aceite integral."
    },
    {
      "group": "Cozinha · República",
      "path": "game/images/bg/cozinha_noite.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/correcao-vida-cozinhas-originais/cozinha_noite.png",
      "title": "cozinha noite",
      "width": 1536,
      "height": 1024,
      "sha256": "a972afd34079c4a5fcfeea07dcd101e0f8d35269b99a036444b30e702f4c9152",
      "review": "Lote estável reinspecionado com original; hash final confere com manifesto e fonte nativa. Câmeras ampla dia/noite com estante abastecida de pratos, canecas, recipientes e panelas; café lateral, utensílios e pano vistos também na câmera fechada noturna. Fogão, apoio à esquerda da pia, mesa e circulação livres.",
      "manifest": "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json",
      "rootReview": false,
      "runtimeStatus": "Seis correções de cozinhas entregues; apoios de panela/bilhete reservados. Integração usa caminhos existentes; recaptura pendente.",
      "userFeedback": "A cozinha da República ainda parece vazia. Frente: ctx_5f233e1f0587.",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
      "runtimeStatusBeforeFeedback": "Bases revisadas pelo produtor · integração/composição e QA pendentes",
      "versionHistory": [
        {
          "group": "Cozinha · República",
          "path": "game/images/bg/cozinha_noite.png",
          "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-cozinha-cinema/cozinha_noite.png",
          "title": "cozinha noite",
          "width": 1536,
          "height": 1024,
          "sha256": "b9832d63e6cb719952a709c1a634983eb48b1905783c688f40d19a6b64f35b8b",
          "review": "Inspeção do produtor: Câmera fechada aceita: mesma organização fogão/pia/microondas/geladeira, materiais e reparo alinhados à vista ampla; canecas removidas do tampo. Continua uma residência compartilhada pelas rotas.",
          "manifest": "docs/arte/producao-cenarios-2026-11-12/manifesto-cozinha-cinema.json",
          "rootReview": false,
          "runtimeStatus": "Versão anterior documentada · em revisão por feedback do usuário, sem aceite atual",
          "userFeedback": "A cozinha da República ainda parece vazia. Frente: ctx_5f233e1f0587.",
          "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
          "runtimeStatusBeforeFeedback": "Bases revisadas pelo produtor · integração/composição e QA pendentes"
        }
      ],
      "runtimeLimit": "Revisão atual vinculada ao inventário e matriz67; capturas anteriores só valem para seus hashes. Não é aceite integral."
    },
    {
      "group": "Cinema · auditório",
      "path": "game/images/favores/bg/cine_sala_acesa.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-cozinha-cinema/cine_sala_acesa.png",
      "title": "cine sala acesa",
      "width": 1536,
      "height": 1024,
      "sha256": "4986cd708d3e877b3f383e958d203069de1b7f1d9506e76ab70ed01ed490ee74",
      "review": "Inspeção do produtor: Âncora cinema aceita: fileiras e corredor conservados, tecido/madeira/acústica distintos; tela fosca sem projeção, sala iluminada para acolhimento/conversa. Figurantes removidos para presença contextual.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/manifesto-cozinha-cinema.json",
      "rootReview": false,
      "runtimeStatus": "Versão anterior documentada · em revisão por feedback do usuário, sem aceite atual",
      "userFeedback": "O cinema precisa de variante com público. Frente: ctx_c50e343fe49c.",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
      "runtimeStatusBeforeFeedback": "Bases revisadas pelo produtor · integração/composição e QA pendentes"
    },
    {
      "group": "Cinema · auditório",
      "path": "game/images/favores/bg/cine_sala_escura.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-cozinha-cinema/cine_sala_escura.png",
      "title": "cine sala escura",
      "width": 1536,
      "height": 1024,
      "sha256": "16036c627d3b763159eca5bbbe83d5f2b568e51a15dc5e2d95b32da0c1a90f0a",
      "review": "Inspeção do produtor: Blackout aceito: plafons/arandelas apagados, balizamento e fileiras legíveis com pouca luz, tela sem emissão; distinto da acesa por fontes reais.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/manifesto-cozinha-cinema.json",
      "rootReview": false,
      "runtimeStatus": "Versão anterior documentada · em revisão por feedback do usuário, sem aceite atual",
      "userFeedback": "O cinema precisa de variante com público. Frente: ctx_c50e343fe49c.",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
      "runtimeStatusBeforeFeedback": "Bases revisadas pelo produtor · integração/composição e QA pendentes"
    },
    {
      "group": "Cinema · auditório",
      "path": "game/images/favores/bg/cine_sala_projecao.png",
      "before": null,
      "title": "cine sala projecao",
      "width": 1536,
      "height": 1024,
      "sha256": "7b105cc201c8cb7b068c4f3688ffe50e299e7dc05d691329e27c6f8d9cdd4f8f",
      "review": "Inspeção do produtor: Base de iluminação aprovada: teto/arandelas apagados, emissão da tela nas bordas de poltronas e moldura, balizamento quente. NÃO exibir sozinha como filme: depende do quadro autorizado em camada.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/manifesto-cozinha-cinema.json",
      "rootReview": false,
      "runtimeStatus": "Versão anterior documentada · em revisão por feedback do usuário, sem aceite atual",
      "userFeedback": "O cinema precisa de variante com público. Frente: ctx_c50e343fe49c.",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
      "runtimeStatusBeforeFeedback": "Bases revisadas pelo produtor · integração/composição e QA pendentes"
    },
    {
      "group": "Polo · copa e reunião",
      "path": "game/images/bg/empresa_cafe_tarde.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/correcao-vida-cozinhas-originais/empresa_cafe_tarde.png",
      "title": "empresa cafe tarde",
      "width": 1536,
      "height": 1024,
      "sha256": "6082704123977ea9671009dbda3c84228361b8f72237995209dddebbe980dce1",
      "review": "Lote estável reinspecionado com original; hash final confere com manifesto e fonte nativa. Três horários com apenas micro-ondas suspenso, escorredor com louça, café e duas xícaras, pano e avisos LAVE SUA XÍCARA/APAGUE A LUZ AO SAIR; bancada central livre menor que antes.",
      "manifest": "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json",
      "rootReview": false,
      "runtimeStatus": "Correção entregue: amostra noite mostra um micro-ondas, louça, café e avisos legíveis. Bancada disponível menor; recapturar props.",
      "userFeedback": "A copa empresa_cafe tem dois micro-ondas, quadro vazio e falta de xícaras. Frente: ctx_5f233e1f0587.",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
      "runtimeStatusBeforeFeedback": "Base entregue e revisada pelo produtor · camadas/integração e QA pendentes",
      "versionHistory": [
        {
          "group": "Polo · copa e reunião",
          "path": "game/images/bg/empresa_cafe_tarde.png",
          "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/polo-refinos-originais/empresa_cafe_tarde.png",
          "title": "empresa cafe tarde",
          "width": 1536,
          "height": 1024,
          "sha256": "c1d82352d253aef7e4755c3eaed0f99b5f8228cb6aacea01a116c2dfa3ea7fea",
          "review": "Revisão do produtor: Âncora aprovada visualmente: geometria L, 3 bancos e poltrona preservados, bancada livre, relógio/papéis removidos, luz diurna neutra e campus baixo.",
          "manifest": "docs/arte/producao-cenarios-2026-11-12/polo-refinos.json",
          "rootReview": false,
          "runtimeStatus": "Versão anterior documentada · em revisão por feedback do usuário, sem aceite atual",
          "userFeedback": "A copa empresa_cafe tem dois micro-ondas, quadro vazio e falta de xícaras. Frente: ctx_5f233e1f0587.",
          "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
          "runtimeStatusBeforeFeedback": "Base entregue e revisada pelo produtor · camadas/integração e QA pendentes"
        }
      ],
      "runtimeLimit": "Revisão atual vinculada ao inventário e matriz67; capturas anteriores só valem para seus hashes. Não é aceite integral."
    },
    {
      "group": "Polo · copa e reunião",
      "path": "game/images/bg/sala_reunioes_tarde.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/polo-refinos-originais/sala_reunioes_tarde.png",
      "title": "sala reunioes tarde",
      "width": 1536,
      "height": 1024,
      "sha256": "44f1ee2307c314ea648c7f6dea5f445facdbd45fc19e90585cb60026d407fc86",
      "review": "Revisão do produtor: Âncora aprovada: mesa de vidro vazia, cadeiras nas posições originais, quadros/cortinas/plantas preservados, materiais refinados e campus diurno. O prompt contou oito cadeiras equivocadamente; inspeção mostra nove como no original.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/polo-refinos.json",
      "rootReview": false,
      "runtimeStatus": "Base entregue e revisada pelo produtor · camadas/integração e QA pendentes"
    },
    {
      "group": "Polo · copa e reunião",
      "path": "game/images/bg/empresa_cafe_manha.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/correcao-vida-cozinhas-originais/empresa_cafe_manha.png",
      "title": "empresa cafe manha",
      "width": 1536,
      "height": 1024,
      "sha256": "6dd00d1e3db4c094f2da27a1ac75ee24e468e5ebe1aa19e07d30e3487afd6c5b",
      "review": "Lote estável reinspecionado com original; hash final confere com manifesto e fonte nativa. Três horários com apenas micro-ondas suspenso, escorredor com louça, café e duas xícaras, pano e avisos LAVE SUA XÍCARA/APAGUE A LUZ AO SAIR; bancada central livre menor que antes.",
      "manifest": "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json",
      "rootReview": false,
      "runtimeStatus": "Correção entregue: amostra noite mostra um micro-ondas, louça, café e avisos legíveis. Bancada disponível menor; recapturar props.",
      "userFeedback": "A copa empresa_cafe tem dois micro-ondas, quadro vazio e falta de xícaras. Frente: ctx_5f233e1f0587.",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
      "runtimeStatusBeforeFeedback": "Base entregue e revisada pelo produtor · camadas/integração e QA pendentes",
      "versionHistory": [
        {
          "group": "Polo · copa e reunião",
          "path": "game/images/bg/empresa_cafe_manha.png",
          "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/polo-refinos-originais/empresa_cafe_manha.png",
          "title": "empresa cafe manha",
          "width": 1536,
          "height": 1024,
          "sha256": "92fd376c9f6cc8ea3491d35ba0c6c28ff06c6005a54955d44e0188a50caeb528",
          "review": "Revisão do produtor: Manhã aprovada: câmera/mobiliário e apoios mantidos, luz oblíqua mais fresca, reflexos locais nos eletrodomésticos; superfícies vazias.",
          "manifest": "docs/arte/producao-cenarios-2026-11-12/polo-refinos.json",
          "rootReview": false,
          "runtimeStatus": "Versão anterior documentada · em revisão por feedback do usuário, sem aceite atual",
          "userFeedback": "A copa empresa_cafe tem dois micro-ondas, quadro vazio e falta de xícaras. Frente: ctx_5f233e1f0587.",
          "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
          "runtimeStatusBeforeFeedback": "Base entregue e revisada pelo produtor · camadas/integração e QA pendentes"
        }
      ],
      "runtimeLimit": "Revisão atual vinculada ao inventário e matriz67; capturas anteriores só valem para seus hashes. Não é aceite integral."
    },
    {
      "group": "Polo · copa e reunião",
      "path": "game/images/bg/empresa_cafe_noite.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/correcao-vida-cozinhas-originais/empresa_cafe_noite.png",
      "title": "empresa cafe noite",
      "width": 1536,
      "height": 1024,
      "sha256": "ac7da24927d81d5002631a266b0a87eab5c69a32131cac244dcd0643b8b20abb",
      "review": "Lote estável reinspecionado com original; hash final confere com manifesto e fonte nativa. Três horários com apenas micro-ondas suspenso, escorredor com louça, café e duas xícaras, pano e avisos LAVE SUA XÍCARA/APAGUE A LUZ AO SAIR; bancada central livre menor que antes.",
      "manifest": "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json",
      "rootReview": false,
      "runtimeStatus": "Correção entregue: amostra noite mostra um micro-ondas, louça, café e avisos legíveis. Bancada disponível menor; recapturar props.",
      "userFeedback": "A copa empresa_cafe tem dois micro-ondas, quadro vazio e falta de xícaras. Frente: ctx_5f233e1f0587.",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
      "runtimeStatusBeforeFeedback": "Base entregue e revisada pelo produtor · camadas/integração e QA pendentes",
      "versionHistory": [
        {
          "group": "Polo · copa e reunião",
          "path": "game/images/bg/empresa_cafe_noite.png",
          "before": null,
          "title": "empresa cafe noite",
          "width": 1536,
          "height": 1024,
          "sha256": "68cb71411c4408f2e95ff3636daacf5ad0f14d24c22842f4aedee1ff533e8a15",
          "review": "Revisão do produtor: Noite aprovada: iluminação do teto e reflexo no vidro, exterior escuro mantendo edifícios, ausência de feixes solares, geometria estável e bancadas vazias.",
          "manifest": "docs/arte/producao-cenarios-2026-11-12/polo-refinos.json",
          "rootReview": false,
          "runtimeStatus": "Versão anterior documentada · em revisão por feedback do usuário, sem aceite atual",
          "userFeedback": "A copa empresa_cafe tem dois micro-ondas, quadro vazio e falta de xícaras. Frente: ctx_5f233e1f0587.",
          "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
          "runtimeStatusBeforeFeedback": "Base entregue e revisada pelo produtor · camadas/integração e QA pendentes"
        }
      ],
      "runtimeLimit": "Revisão atual vinculada ao inventário e matriz67; capturas anteriores só valem para seus hashes. Não é aceite integral."
    },
    {
      "group": "Polo · copa e reunião",
      "path": "game/images/bg/sala_reunioes_manha.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/polo-refinos-originais/sala_reunioes_manha.png",
      "title": "sala reunioes manha",
      "width": 1536,
      "height": 1024,
      "sha256": "9ddbea164f3d21071f7f1dbbd66e9b310613b2e09559ece7b25a9717899b249e",
      "review": "Revisão do produtor: Manhã aprovada: nove cadeiras e mesa preservadas, sombras de janela/planta e reflexão do céu no vidro com luz fresca; sem props narrativos.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/polo-refinos.json",
      "rootReview": false,
      "runtimeStatus": "Base entregue e revisada pelo produtor · camadas/integração e QA pendentes"
    },
    {
      "group": "Polo · copa e reunião",
      "path": "game/images/bg/sala_reunioes_noite.png",
      "before": null,
      "title": "sala reunioes noite",
      "width": 1536,
      "height": 1024,
      "sha256": "e775e5a38aa6a60f741d21943ede0ecd18dc3ee507f104adc0a6256def495eda",
      "review": "Revisão do produtor: Noite aprovada após correção: reflexão escura da janela no tampo, luminária/reflexos motivados, exterior noturno sem feixes solares, nove cadeiras e mesa livre preservadas.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/polo-refinos.json",
      "rootReview": false,
      "runtimeStatus": "Base entregue e revisada pelo produtor · camadas/integração e QA pendentes"
    },
    {
      "group": "Casarão · coworking",
      "path": "game/images/bg/startup_coworking_manha.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-coworking-telas/startup_coworking_manha.png",
      "title": "startup coworking manha",
      "width": 1536,
      "height": 1024,
      "sha256": "a4ffd375efcace7bd2977d4add8db7bfbc94121e5be3ad12ed4b0abab762761c",
      "review": "Reinspeção individual vida12: dois trabalhadores ao fundo, telas com código/wireframes/apps e telefones; canecas, plantas e circulação preservadas. Conteúdo ilustrativo, não resultado factual. Hash corresponde ao manifesto correcao-telas-transito e snapshot vida4. Manhã/noite reinspecionadas nesta rodada: dois trabalhadores ao fundo, laptops com código/wireframes/apps, telefones em suporte, plantas/canecas/post-its. Tarde já inspecionada com telas ativas. Horário noturno não significa base vazia; seleção depende do consumidor.",
      "manifest": "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json",
      "rootReview": false,
      "runtimeStatus": "Manhã/noite reinspecionadas e hashes reconciliados com manifesto e snapshot vida4; conteúdo ilustrativo. Material12/24 e save/CG/rollback1/5 cobertos vida10.",
      "userFeedback": "As telas do coworking estão vazias. Frente: ctx_9a56a628d0ef.",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
      "runtimeStatusBeforeFeedback": "Base entregue e revisada pelo produtor · camadas/integração e QA pendentes",
      "versionHistory": [
        {
          "group": "Casarão · coworking",
          "path": "game/images/bg/startup_coworking_manha.png",
          "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-coworking-telas/startup_coworking_manha.png",
          "title": "startup coworking manha",
          "width": 1536,
          "height": 1024,
          "sha256": "0b18ac4ee99c935d8a7e8e161f2192699b09baff6009345f8ebd9ac0ddacfe0a",
          "review": "Revisão do produtor: Inspecao visual: arquitetura/mobiliario/horario preservados, quatro laptops e tres celulares sem graficos, postits sem texto",
          "manifest": "docs/arte/producao-cenarios-2026-11-12/coworking-telas.json",
          "rootReview": false,
          "runtimeStatus": "Versão anterior documentada · em revisão por feedback do usuário, sem aceite atual",
          "userFeedback": "As telas do coworking estão vazias. Frente: ctx_9a56a628d0ef.",
          "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
          "runtimeStatusBeforeFeedback": "Base entregue e revisada pelo produtor · camadas/integração e QA pendentes"
        }
      ],
      "runtimeLimit": "Revisão atual vinculada ao inventário e matriz67; capturas anteriores só valem para seus hashes. Não é aceite integral."
    },
    {
      "group": "Casarão · coworking",
      "path": "game/images/bg/startup_coworking_tarde.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-coworking-telas/startup_coworking_tarde.png",
      "title": "startup coworking tarde",
      "width": 1536,
      "height": 1024,
      "sha256": "33f5dae65a210f49d54f5a4fe91dc7a6b41ab1308dabb525d125e24121a49db7",
      "review": "Inspecionado em prancha de conteúdo; texto miúdo/apoio pixel a pixel não certificados Manhã/noite reinspecionadas nesta rodada: dois trabalhadores ao fundo, laptops com código/wireframes/apps, telefones em suporte, plantas/canecas/post-its. Tarde já inspecionada com telas ativas. Horário noturno não significa base vazia; seleção depende do consumidor.",
      "manifest": "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json",
      "rootReview": false,
      "runtimeStatus": "Manhã/noite reinspecionadas e hashes reconciliados com manifesto e snapshot vida4; conteúdo ilustrativo. Material12/24 e save/CG/rollback1/5 cobertos vida10.",
      "userFeedback": "As telas do coworking estão vazias. Frente: ctx_9a56a628d0ef.",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
      "runtimeStatusBeforeFeedback": "Base entregue e revisada pelo produtor · camadas/integração e QA pendentes",
      "versionHistory": [
        {
          "group": "Casarão · coworking",
          "path": "game/images/bg/startup_coworking_tarde.png",
          "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-coworking-telas/startup_coworking_tarde.png",
          "title": "startup coworking tarde",
          "width": 1536,
          "height": 1024,
          "sha256": "25a0777509518a4814817a7e151cc3056266eb776d87abff94251b6dcd720817",
          "review": "Revisão do produtor: Inspecao visual: arquitetura/mobiliario/horario preservados, quatro laptops e tres celulares sem graficos, postits sem texto",
          "manifest": "docs/arte/producao-cenarios-2026-11-12/coworking-telas.json",
          "rootReview": false,
          "runtimeStatus": "Versão anterior documentada · em revisão por feedback do usuário, sem aceite atual",
          "userFeedback": "As telas do coworking estão vazias. Frente: ctx_9a56a628d0ef.",
          "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
          "runtimeStatusBeforeFeedback": "Base entregue e revisada pelo produtor · camadas/integração e QA pendentes"
        }
      ],
      "runtimeLimit": "Revisão atual vinculada ao inventário e matriz67; capturas anteriores só valem para seus hashes. Não é aceite integral."
    },
    {
      "group": "Casarão · coworking",
      "path": "game/images/bg/startup_coworking_noite.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-coworking-telas/startup_coworking_noite.png",
      "title": "startup coworking noite",
      "width": 1536,
      "height": 1024,
      "sha256": "0b9ffdc803df950aa8ba6eb52f52ef52a38907a36722cd6a41b82772c920f678",
      "review": "Reinspeção individual vida12: dois trabalhadores ao fundo, telas com código/wireframes/apps e telefones; canecas, plantas e circulação preservadas. Conteúdo ilustrativo, não resultado factual. Hash corresponde ao manifesto correcao-telas-transito e snapshot vida4. Manhã/noite reinspecionadas nesta rodada: dois trabalhadores ao fundo, laptops com código/wireframes/apps, telefones em suporte, plantas/canecas/post-its. Tarde já inspecionada com telas ativas. Horário noturno não significa base vazia; seleção depende do consumidor.",
      "manifest": "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json",
      "rootReview": false,
      "runtimeStatus": "Manhã/noite reinspecionadas e hashes reconciliados com manifesto e snapshot vida4; conteúdo ilustrativo. Material12/24 e save/CG/rollback1/5 cobertos vida10.",
      "userFeedback": "As telas do coworking estão vazias. Frente: ctx_9a56a628d0ef.",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
      "runtimeStatusBeforeFeedback": "Base entregue e revisada pelo produtor · camadas/integração e QA pendentes",
      "versionHistory": [
        {
          "group": "Casarão · coworking",
          "path": "game/images/bg/startup_coworking_noite.png",
          "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-coworking-telas/startup_coworking_noite.png",
          "title": "startup coworking noite",
          "width": 1536,
          "height": 1024,
          "sha256": "5bb4c0af0c68ab072dd3ceabe8aebf4b84abd1a6cda73d08d37e2e4b0d0ac029",
          "review": "Revisão do produtor: Inspecao visual: arquitetura/mobiliario/horario preservados, quatro laptops e tres celulares sem graficos, postits sem texto",
          "manifest": "docs/arte/producao-cenarios-2026-11-12/coworking-telas.json",
          "rootReview": false,
          "runtimeStatus": "Versão anterior documentada · em revisão por feedback do usuário, sem aceite atual",
          "userFeedback": "As telas do coworking estão vazias. Frente: ctx_9a56a628d0ef.",
          "feedbackStatus": "Em revisão por feedback do usuário · não aprovado; próxima versão não entregue",
          "runtimeStatusBeforeFeedback": "Base entregue e revisada pelo produtor · camadas/integração e QA pendentes"
        }
      ],
      "runtimeLimit": "Revisão atual vinculada ao inventário e matriz67; capturas anteriores só valem para seus hashes. Não é aceite integral."
    },
    {
      "group": "Foyer, ateliê e Pontes",
      "path": "game/images/favores/bg/cine_foyer_tarde.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/foyer-atelie-pontes-originais/cine_foyer_tarde.png",
      "title": "cine foyer tarde",
      "width": 1536,
      "height": 1024,
      "sha256": "05c98e1cc4f284f2b53641d2c4d5f397324501055713956749ba0549832b4f8d",
      "review": "Revisão do produtor: Base inspecionada; cartaz, peças, materiais e apoios dependem de composição contextual.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/foyer-atelie-pontes.json",
      "rootReview": false,
      "runtimeStatus": "Base entregue e revisada pelo produtor · camadas/integração e QA pendentes"
    },
    {
      "group": "Foyer, ateliê e Pontes",
      "path": "game/images/favores/bg/cine_foyer_noite.png",
      "before": null,
      "title": "cine foyer noite",
      "width": 1536,
      "height": 1024,
      "sha256": "420063b9fa46648b325543857ece517c4b93747cfe880c07198946277f93ea0e",
      "review": "Revisão do produtor: Base inspecionada; cartaz, peças, materiais e apoios dependem de composição contextual.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/foyer-atelie-pontes.json",
      "rootReview": false,
      "runtimeStatus": "Base entregue e revisada pelo produtor · camadas/integração e QA pendentes"
    },
    {
      "group": "Foyer, ateliê e Pontes",
      "path": "game/images/favores/bg/mercado_atelie_tarde.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/atelie-pontes-vida-originais/mercado_atelie_tarde.png",
      "title": "mercado atelie tarde",
      "width": 1536,
      "height": 1024,
      "sha256": "a51573f314f1f27c5e4d4992d2c26ee93b2781512cd4ec9ab8ef15b298621e53",
      "review": "Reinspecionado em comparação antes/depois: quatro bases e quatro originais; hashes conferidos com atelie-pontes-vida.json. QA motor pendente. Dia e noite agora mostram máquina no gabinete esquerdo, dois carretéis azul/creme, tesoura, tecido estampado dobrado, molde no tampo e na parede, fita/régua; cadeira central e circulação livres.",
      "manifest": "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json",
      "rootReview": false,
      "runtimeStatus": "Máquina/linhas/moldes/tecido entregues. Carretel integrado em (875,449), cadeira/peça por camada; recapturar apoio após drift declarado.",
      "versionHistory": [
        {
          "group": "Foyer, ateliê e Pontes",
          "path": "game/images/favores/bg/mercado_atelie_tarde.png",
          "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/foyer-atelie-pontes-originais/mercado_atelie_tarde.png",
          "title": "mercado atelie tarde",
          "width": 1536,
          "height": 1024,
          "sha256": "20b635af1c67f90018b3029ad271302ced3381a9e5a1466c3e2fc0092af5ae7c",
          "review": "Revisão do produtor: Base inspecionada; cartaz, peças, materiais e apoios dependem de composição contextual.",
          "manifest": "docs/arte/producao-cenarios-2026-11-12/foyer-atelie-pontes.json",
          "rootReview": false,
          "runtimeStatus": "Base entregue e revisada pelo produtor · camadas/integração e QA pendentes"
        }
      ],
      "runtimeLimit": "Revisão atual vinculada ao inventário e matriz67; capturas anteriores só valem para seus hashes. Não é aceite integral."
    },
    {
      "group": "Foyer, ateliê e Pontes",
      "path": "game/images/favores/bg/mercado_atelie_noite.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/atelie-pontes-vida-originais/mercado_atelie_noite.png",
      "title": "mercado atelie noite",
      "width": 1536,
      "height": 1024,
      "sha256": "c447e8e288170d7f7bb80f81f432df9efbbec7c7a600e043384cd40095d3338b",
      "review": "Reinspecionado em comparação antes/depois: quatro bases e quatro originais; hashes conferidos com atelie-pontes-vida.json. QA motor pendente. Dia e noite agora mostram máquina no gabinete esquerdo, dois carretéis azul/creme, tesoura, tecido estampado dobrado, molde no tampo e na parede, fita/régua; cadeira central e circulação livres.",
      "manifest": "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json",
      "rootReview": false,
      "runtimeStatus": "Máquina/linhas/moldes/tecido entregues. Carretel integrado em (875,449), cadeira/peça por camada; recapturar apoio após drift declarado.",
      "versionHistory": [
        {
          "group": "Foyer, ateliê e Pontes",
          "path": "game/images/favores/bg/mercado_atelie_noite.png",
          "before": null,
          "title": "mercado atelie noite",
          "width": 1536,
          "height": 1024,
          "sha256": "ceb2536daad2a0da188337b70af79335a4f1d50e60472b404c3d668ac7d8453a",
          "review": "Revisão do produtor: Base inspecionada; cartaz, peças, materiais e apoios dependem de composição contextual.",
          "manifest": "docs/arte/producao-cenarios-2026-11-12/foyer-atelie-pontes.json",
          "rootReview": false,
          "runtimeStatus": "Base entregue e revisada pelo produtor · camadas/integração e QA pendentes"
        }
      ],
      "runtimeLimit": "Revisão atual vinculada ao inventário e matriz67; capturas anteriores só valem para seus hashes. Não é aceite integral."
    },
    {
      "group": "Foyer, ateliê e Pontes",
      "path": "game/images/favores/bg/pontes_sala_fazer.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/atelie-pontes-vida-originais/pontes_sala_fazer.png",
      "title": "pontes sala fazer",
      "width": 1536,
      "height": 1024,
      "sha256": "b1e904fb83a17649a6f78827537de50d53550a28220422b33e410ad03a6228c7",
      "review": "Reinspecionado em comparação antes/depois: quatro bases e quatro originais; hashes conferidos com atelie-pontes-vida.json. QA motor pendente. Dia e noite exibem três desenhos de flor/casa/ramo no varal, porta-pincéis decorado, papéis/cartolinas, colas, retalhos, régua e tesoura; cinco bancos e circulação permanecem visíveis.",
      "manifest": "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json",
      "rootReview": false,
      "runtimeStatus": "Desenhos prévios e ferramentas entregues; sessão atual continua camada e não resultado antecipado. QA de apoio pendente.",
      "versionHistory": [
        {
          "group": "Foyer, ateliê e Pontes",
          "path": "game/images/favores/bg/pontes_sala_fazer.png",
          "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/foyer-atelie-pontes-originais/pontes_sala_fazer.png",
          "title": "pontes sala fazer",
          "width": 1536,
          "height": 1024,
          "sha256": "aeaf5ca350df5274aa133fa405ea9aad358bfc93dc037990cfe88827b19146e2",
          "review": "Revisão do produtor: Base inspecionada; cartaz, peças, materiais e apoios dependem de composição contextual.",
          "manifest": "docs/arte/producao-cenarios-2026-11-12/foyer-atelie-pontes.json",
          "rootReview": false,
          "runtimeStatus": "Base entregue e revisada pelo produtor · camadas/integração e QA pendentes"
        }
      ],
      "runtimeLimit": "Revisão atual vinculada ao inventário e matriz67; capturas anteriores só valem para seus hashes. Não é aceite integral."
    },
    {
      "group": "Foyer, ateliê e Pontes",
      "path": "game/images/favores/bg/pontes_sala_fazer_noite.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/atelie-pontes-vida-originais/pontes_sala_fazer_noite.png",
      "title": "pontes sala fazer noite",
      "width": 1536,
      "height": 1024,
      "sha256": "7622f162d9915fad662ac6239285206016bd42951794daf76cc69188847e6d06",
      "review": "Reinspecionado em comparação antes/depois: quatro bases e quatro originais; hashes conferidos com atelie-pontes-vida.json. QA motor pendente. Dia e noite exibem três desenhos de flor/casa/ramo no varal, porta-pincéis decorado, papéis/cartolinas, colas, retalhos, régua e tesoura; cinco bancos e circulação permanecem visíveis.",
      "manifest": "docs/arte/auditoria-conteudo-fundos-2026-11-12/inventario.json",
      "rootReview": false,
      "runtimeStatus": "Desenhos prévios e ferramentas entregues; sessão atual continua camada e não resultado antecipado. QA de apoio pendente.",
      "versionHistory": [
        {
          "group": "Foyer, ateliê e Pontes",
          "path": "game/images/favores/bg/pontes_sala_fazer_noite.png",
          "before": null,
          "title": "pontes sala fazer noite",
          "width": 1536,
          "height": 1024,
          "sha256": "a7e5b9333b7e4f9fc23e2730266449184b807c0586c7c97339702842b3a9ceec",
          "review": "Revisão do produtor: Base inspecionada; cartaz, peças, materiais e apoios dependem de composição contextual.",
          "manifest": "docs/arte/producao-cenarios-2026-11-12/foyer-atelie-pontes.json",
          "rootReview": false,
          "runtimeStatus": "Base entregue e revisada pelo produtor · camadas/integração e QA pendentes"
        }
      ],
      "runtimeLimit": "Revisão atual vinculada ao inventário e matriz67; capturas anteriores só valem para seus hashes. Não é aceite integral."
    },
    {
      "group": "Parque do Aterro",
      "path": "game/images/bg/aterro_parque_dia.png",
      "before": null,
      "title": "aterro parque dia",
      "width": 1536,
      "height": 1024,
      "sha256": "69aefff1a34e1d03127e778f630c210d8bc9dfd1c0012ef2aef9c7113c0623b8",
      "review": "Revisão do produtor: Âncora aprovada: planos de árvore/gramado/banco, caminho/mureta/areia e baía/Pão de Açúcar; sem pessoas/bola/trânsito/abrigo/chuva. Areia é faixa estreita parcialmente ocluída pela mureta, não quadra completa.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/aterro-parque.json",
      "rootReview": false,
      "runtimeStatus": "Base entregue e revisada pelo produtor · camadas/integração e QA pendentes"
    },
    {
      "group": "Parque do Aterro",
      "path": "game/images/bg/aterro_parque_tarde.png",
      "before": null,
      "title": "aterro parque tarde",
      "width": 1536,
      "height": 1024,
      "sha256": "e67d03d77a6acd241c978536f57de360c3bff37a7702721315ce7a9edf736507",
      "review": "Revisão do produtor: Tarde aprovada: mesmos planos e câmera, sombras alongadas e reflexos baixos na baía, céu azul e vegetação verde, sem calor uniforme.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/aterro-parque.json",
      "rootReview": false,
      "runtimeStatus": "Base entregue e revisada pelo produtor · camadas/integração e QA pendentes"
    },
    {
      "group": "Parque do Aterro",
      "path": "game/images/bg/aterro_parque_noite.png",
      "before": null,
      "title": "aterro parque noite",
      "width": 1536,
      "height": 1024,
      "sha256": "f1ad63fa849c5db69e799e208a8355daa3b1e3e1fd2a114f7215b983f9bccd8f",
      "review": "Revisão do produtor: Noite aprovada: caminho iluminado por postes, baía escura com luzes distantes, banco/árvore/mureta preservados, ausência de manchas solares. Pequenos pontos de luminárias distantes mais evidentes que no dia; sem igualdade pixel a pixel.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/aterro-parque.json",
      "rootReview": false,
      "runtimeStatus": "Base entregue e revisada pelo produtor · camadas/integração e QA pendentes"
    },
    {
      "group": "Auditório da mostra",
      "path": "game/images/bg/mostra_auditorio.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/mostra-auditorio/demo_day_auditorio-original.png",
      "title": "Mostra: mesa, suportes e persiana",
      "width": 1536,
      "height": 1024,
      "sha256": "6f90a326a163d7268297fd1f67e3cde88788cbd1bd147fdfddd9383eaf3fc784",
      "review": "Fonte e original abertos: mesa à direita com três suportes vazios, persiana parcial, tela sem gráfico; plateia/palco/corredor e luz preservados visualmente. Textos curtos dependem da composição no motor.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/mostra-auditorio.json",
      "rootReview": false,
      "runtimeStatus": "QA localizado vida14 aprovado; suíte41/99, quatro capturas inspecionadas",
      "runtimeCapture": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida14-mostra_continuidade_2_maior.png",
      "runtimeLimit": "Quatro capturas selecionadas inspecionadas; não toda captura nem campanha inteira/web. Áudio dummy. Cartões resumidos pequenos; leitura ampliada complementa. Sem prometer resultado da devolução."
    },
    {
      "group": "Copa interna Casarão",
      "path": "game/images/bg/copa_casarao_almoco.png",
      "before": "game/images/bg/copa_casarao_tarde.png",
      "title": "Almoço coletivo — somente st_10",
      "width": 1672,
      "height": 941,
      "sha256": "dde8f3d85129e317faa45946052360b8955c10b8507797e9fefac14a00241f29",
      "review": "Louça/escorredor entregues na copa vazia; almoço exclusivo com quatro travessas consumido somente em st_10. Corte posterior deixa farofa fora do quadro, sem alterar roteiro. Normal/ampliada/transição verificados.",
      "manifest": "docs/arte/producao-cenarios-2026-11-12/copa-casarao-almoco.json",
      "rootReview": false,
      "runtimeStatus": "18/42; repetição final almoço 2/6; lint17h30",
      "runtimeCapture": "docs/arte/producao-cenarios-2026-11-12/evidencias-seis-pontos/almoco_True.png",
      "runtimeLimit": "Diurno; farofa fora de quadro após consumo narrado; sem animação de esvaziamento."
    }
  ],
  "coverage": [
    {
      "id": "escritorio-compartilhado",
      "file": "game/images/bg/escritorio_interior_tarde.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/escritorios-originais/escritorio_interior_tarde.png",
      "locality": "Polo Saúde / Torre Compasso",
      "decision": "refinar",
      "status": "parcial",
      "deliveries": [
        "game/images/bg/escritorio_interior_tarde.png",
        "game/images/bg/compasso_escritorio_manha.png",
        "game/images/bg/escritorio_interior_manha.png",
        "game/images/bg/escritorio_interior_noite.png",
        "game/images/bg/escritorio_interior_vazio.png",
        "game/images/bg/escritorio_interior_festa.png",
        "game/images/bg/compasso_escritorio_tarde.png",
        "game/images/bg/compasso_escritorio_noite.png",
        "game/images/bg/compasso_escritorio_festa.png",
        "game/images/cgs/s1.png",
        "game/images/cgs/c1.png",
        "game/images/cgs/c3.png"
      ],
      "consumers": [
        {
          "path": "game/story/act1_descoberta/scene_2_escritorio.rpy",
          "line": 14,
          "text": "scene bg escritorio_interior_tarde"
        },
        {
          "path": "game/story/act1_descoberta/scene_2_escritorio.rpy",
          "line": 26,
          "text": "$ cg_mostrar(\"s1\")"
        },
        {
          "path": "game/story/act2_levantamento/scene_5_preparacao_entrevista.rpy",
          "line": 35,
          "text": "scene bg escritorio_interior_manha"
        },
        {
          "path": "game/story/act2_levantamento/scene_7_avaliacao_requisitos.rpy",
          "line": 12,
          "text": "scene bg escritorio_interior_tarde"
        },
        {
          "path": "game/story/act2_levantamento/scene_8_cafe_informal.rpy",
          "line": 93,
          "text": "scene bg escritorio_interior_tarde"
        },
        {
          "path": "game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy",
          "line": 8,
          "text": "scene bg escritorio_interior_manha"
        },
        {
          "path": "game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy",
          "line": 107,
          "text": "scene bg escritorio_interior_tarde"
        },
        {
          "path": "game/story/act3_especificacao/scene_11_almoco_equipe.rpy",
          "line": 225,
          "text": "scene bg escritorio_interior_tarde"
        },
        {
          "path": "game/story/act3_especificacao/scene_12_especificacao_requisitos.rpy",
          "line": 6,
          "text": "scene bg escritorio_interior_tarde"
        },
        {
          "path": "game/story/act3_especificacao/scene_12_especificacao_requisitos.rpy",
          "line": 236,
          "text": "scene bg escritorio_interior_noite"
        },
        {
          "path": "game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy",
          "line": 9,
          "text": "scene bg escritorio_interior_manha"
        },
        {
          "path": "game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy",
          "line": 115,
          "text": "scene bg escritorio_interior_tarde"
        },
        {
          "path": "game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy",
          "line": 214,
          "text": "scene bg escritorio_interior_noite"
        },
        {
          "path": "game/story/act4_arquitetura/scene_15_aniversario_surpresa.rpy",
          "line": 6,
          "text": "scene bg escritorio_interior_tarde"
        },
        {
          "path": "game/story/act4_arquitetura/scene_15_aniversario_surpresa.rpy",
          "line": 73,
          "text": "scene bg escritorio_interior_festa"
        },
        {
          "path": "game/story/act4_arquitetura/scene_15_aniversario_surpresa.rpy",
          "line": 131,
          "text": "scene bg escritorio_interior_noite"
        },
        {
          "path": "game/story/act4_arquitetura/scene_16_reuniao_gerenciamento.rpy",
          "line": 5,
          "text": "scene bg escritorio_interior_manha"
        },
        {
          "path": "game/story/act4_arquitetura/scene_16_reuniao_gerenciamento.rpy",
          "line": 157,
          "text": "scene bg escritorio_interior_tarde"
        },
        {
          "path": "game/story/act4_arquitetura/scene_16_reuniao_gerenciamento.rpy",
          "line": 178,
          "text": "scene bg escritorio_interior_noite"
        },
        {
          "path": "game/story/act4_arquitetura/scene_17_tarde_estudos_tecnicos.rpy",
          "line": 8,
          "text": "scene bg escritorio_interior_tarde"
        },
        {
          "path": "game/story/act4_arquitetura/scene_17_tarde_estudos_tecnicos.rpy",
          "line": 81,
          "text": "scene bg escritorio_interior_noite"
        },
        {
          "path": "game/story/act5_implementacao/scene_18_2_codificacao_final.rpy",
          "line": 3,
          "text": "scene bg escritorio_interior_manha"
        },
        {
          "path": "game/story/act5_implementacao/scene_18_2_codificacao_final.rpy",
          "line": 151,
          "text": "scene bg escritorio_interior_tarde"
        },
        {
          "path": "game/story/act5_implementacao/scene_18_codificacao_implementacao.rpy",
          "line": 4,
          "text": "scene bg escritorio_interior_manha"
        },
        {
          "path": "game/story/act5_implementacao/scene_18_codificacao_implementacao.rpy",
          "line": 121,
          "text": "scene bg escritorio_interior_noite"
        },
        {
          "path": "game/story/act5_implementacao/scene_18_codificacao_implementacao.rpy",
          "line": 170,
          "text": "scene bg escritorio_interior_noite"
        },
        {
          "path": "game/story/act5_implementacao/scene_19_testes_seguranca.rpy",
          "line": 9,
          "text": "scene bg escritorio_interior_manha"
        },
        {
          "path": "game/story/act5_implementacao/scene_19_testes_seguranca.rpy",
          "line": 195,
          "text": "scene bg escritorio_interior_tarde"
        },
        {
          "path": "game/story/act5_implementacao/scene_19_testes_seguranca.rpy",
          "line": 248,
          "text": "scene bg escritorio_interior_noite"
        },
        {
          "path": "game/story/act5_implementacao/scene_20_deploy_final.rpy",
          "line": 6,
          "text": "scene bg escritorio_interior_manha"
        },
        {
          "path": "game/story/act5_implementacao/scene_20_deploy_final.rpy",
          "line": 101,
          "text": "scene bg escritorio_interior_tarde"
        },
        {
          "path": "game/story/act5_implementacao/scene_20_deploy_final.rpy",
          "line": 147,
          "text": "scene bg escritorio_interior_tarde"
        },
        {
          "path": "game/story/act5_implementacao/scene_20_deploy_final.rpy",
          "line": 213,
          "text": "scene bg escritorio_interior_noite"
        },
        {
          "path": "game/story/act5_implementacao/scene_21_avaliacao_final.rpy",
          "line": 8,
          "text": "scene bg escritorio_interior_manha"
        },
        {
          "path": "game/story/intermissoes/saude/s04.rpy",
          "line": 14,
          "text": "scene bg escritorio_interior_tarde"
        },
        {
          "path": "game/story/rota_corporativo/co_01_chegada.rpy",
          "line": 5,
          "text": "label co_01_chegada:"
        },
        {
          "path": "game/story/rota_corporativo/co_01_chegada.rpy",
          "line": 32,
          "text": "scene bg compasso_escritorio_manha"
        },
        {
          "path": "game/story/rota_corporativo/co_01_chegada.rpy",
          "line": 67,
          "text": "if not cg_mostrar(\"c1\"):"
        },
        {
          "path": "game/story/rota_corporativo/co_04_preparacao.rpy",
          "line": 11,
          "text": "scene bg compasso_escritorio_manha"
        },
        {
          "path": "game/story/rota_corporativo/co_06_avaliacao.rpy",
          "line": 12,
          "text": "scene bg compasso_escritorio_tarde"
        },
        {
          "path": "game/story/rota_corporativo/co_06_avaliacao.rpy",
          "line": 141,
          "text": "scene bg compasso_escritorio_noite"
        },
        {
          "path": "game/story/rota_corporativo/co_09_historias.rpy",
          "line": 11,
          "text": "scene bg compasso_escritorio_manha"
        },
        {
          "path": "game/story/rota_corporativo/co_09_historias.rpy",
          "line": 128,
          "text": "scene bg compasso_escritorio_tarde"
        },
        {
          "path": "game/story/rota_corporativo/co_10_almoco.rpy",
          "line": 87,
          "text": "scene bg compasso_escritorio_tarde"
        },
        {
          "path": "game/story/rota_corporativo/co_11_inspecao.rpy",
          "line": 12,
          "text": "scene bg compasso_escritorio_tarde"
        },
        {
          "path": "game/story/rota_corporativo/co_11_inspecao.rpy",
          "line": 161,
          "text": "scene bg compasso_escritorio_noite"
        },
        {
          "path": "game/story/rota_corporativo/co_13_arquitetura.rpy",
          "line": 148,
          "text": "scene bg compasso_escritorio_tarde"
        },
        {
          "path": "game/story/rota_corporativo/co_14_comemoracao.rpy",
          "line": 11,
          "text": "scene bg compasso_escritorio_tarde"
        },
        {
          "path": "game/story/rota_corporativo/co_14_comemoracao.rpy",
          "line": 51,
          "text": "scene bg compasso_escritorio_festa"
        },
        {
          "path": "game/story/rota_corporativo/co_15_gestao.rpy",
          "line": 152,
          "text": "scene bg compasso_escritorio_tarde"
        },
        {
          "path": "game/story/rota_corporativo/co_15_gestao.rpy",
          "line": 169,
          "text": "scene bg compasso_escritorio_noite"
        },
        {
          "path": "game/story/rota_corporativo/co_16_codificacao.rpy",
          "line": 11,
          "text": "scene bg compasso_escritorio_manha"
        },
        {
          "path": "game/story/rota_corporativo/co_16_codificacao.rpy",
          "line": 123,
          "text": "scene bg compasso_escritorio_tarde"
        },
        {
          "path": "game/story/rota_corporativo/co_16_codificacao.rpy",
          "line": 207,
          "text": "scene bg compasso_escritorio_tarde"
        },
        {
          "path": "game/story/rota_corporativo/co_17_testes_seguranca.rpy",
          "line": 12,
          "text": "scene bg compasso_escritorio_manha"
        },
        {
          "path": "game/story/rota_corporativo/co_17_testes_seguranca.rpy",
          "line": 240,
          "text": "scene bg compasso_escritorio_manha"
        },
        {
          "path": "game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy",
          "line": 14,
          "text": "scene bg compasso_escritorio_noite"
        },
        {
          "path": "game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy",
          "line": 16,
          "text": "$ cg_mostrar(\"c3\")"
        },
        {
          "path": "game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy",
          "line": 46,
          "text": "scene bg compasso_escritorio_noite"
        },
        {
          "path": "game/story/rota_corporativo/rota_corporativo.rpy",
          "line": 10,
          "text": "call co_01_chegada from _co_01_chegada"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 26,
          "text": "if not any(a.startswith(\"compasso_escritorio_\") for a in atributos):"
        },
        {
          "path": "game/data/backgrounds.rpy",
          "line": 50,
          "text": "image bg escritorio_interior_festa = bg_cobrir(\"images/bg/escritorio_interior_festa.png\")"
        },
        {
          "path": "game/data/backgrounds.rpy",
          "line": 51,
          "text": "image bg escritorio_interior_manha = bg_cobrir(\"images/bg/escritorio_interior_manha.png\")"
        },
        {
          "path": "game/data/backgrounds.rpy",
          "line": 52,
          "text": "image bg escritorio_interior_tarde = bg_cobrir(\"images/bg/escritorio_interior_tarde.png\")"
        },
        {
          "path": "game/data/backgrounds.rpy",
          "line": 53,
          "text": "image bg escritorio_interior_noite = bg_cobrir(\"images/bg/escritorio_interior_noite.png\")"
        },
        {
          "path": "game/data/backgrounds.rpy",
          "line": 54,
          "text": "image bg escritorio_interior_vazio = bg_cobrir(\"images/bg/escritorio_interior_vazio.png\")"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 1,
          "text": "image bg compasso_escritorio_manha = bg_cobrir(\"images/bg/compasso_escritorio_manha.png\")"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 2,
          "text": "image bg compasso_escritorio_tarde = bg_cobrir(\"images/bg/compasso_escritorio_tarde.png\")"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 3,
          "text": "image bg compasso_escritorio_noite = bg_cobrir(\"images/bg/compasso_escritorio_noite.png\")"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 4,
          "text": "image bg compasso_escritorio_festa = bg_cobrir(\"images/bg/compasso_escritorio_festa.png\")"
        },
        {
          "path": "game/data/cgs.rpy",
          "line": 18,
          "text": "\"s1\": {\"momento\": \"scene_2_escritorio\"},"
        },
        {
          "path": "game/data/cgs.rpy",
          "line": 24,
          "text": "\"c1\": {\"momento\": \"co_01_chegada\", \"monitor\": (960, 176, 540, 360, 1672, 941),"
        },
        {
          "path": "game/data/cgs.rpy",
          "line": 27,
          "text": "\"c3\": {\"momento\": \"co_18_implantacao_avaliacao\"},"
        },
        {
          "path": "game/data/cgs.rpy",
          "line": 68,
          "text": "image cg_s1 = cg_cobrir(CGS[\"s1\"][\"arquivo\"])"
        },
        {
          "path": "game/data/cgs.rpy",
          "line": 75,
          "text": "image cg_c3 = cg_cobrir(CGS[\"c3\"][\"arquivo\"])"
        },
        {
          "path": "game/data/cgs.rpy",
          "line": 84,
          "text": "image cg_c1 = cg_composta(\"c1\")"
        },
        {
          "path": "game/data/intermissoes_corporativo.rpy",
          "line": 25,
          "text": "\"bg\": \"compasso_escritorio_tarde\","
        },
        {
          "path": "game/data/intermissoes_corporativo.rpy",
          "line": 26,
          "text": "\"bg_semana\": {8: \"compasso_escritorio_noite\"}, \"abre\": 1, \"acoes\": [], \"icone\": \"programando\"},"
        },
        {
          "path": "game/data/intermissoes_saude.rpy",
          "line": 20,
          "text": "\"bg\": \"escritorio_interior_tarde\", \"abre\": 1, \"acoes\": [], \"icone\": \"programando\"},"
        },
        {
          "path": "game/data/mapa_cidade.rpy",
          "line": 137,
          "text": "\"elevador\": {\"nome\": _(\"Elevador\"), \"fundo\": \"escritorio_interior_vazio\","
        }
      ],
      "evidence": [
        "docs/arte/producao-cenarios-2026-11-12/cgs-escritorios.json",
        "docs/arte/producao-cenarios-2026-11-12/escritorios.json",
        "docs/arte/producao-cenarios-2026-11-12/integracao-localidades.md",
        "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
      ],
      "pending": "S1/C1/C3 integradas e capturadas; C1 já tem overlay SGC no novo monitor. Restam aceite final, todas as falas e conteúdo contextual por etapa; QA parcial em integracao-localidades.md. Feedback posterior: A festa está sem pessoas e sem conteúdo nas telas. Rever presença e conteúdo de telas por evento, preservando personagens e continuidade com CGs.",
      "owner": "ctx_c50e343fe49c; integrador valida a próxima entrega antes de novo aceite",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado"
    },
    {
      "id": "fachada-compartilhada",
      "file": "game/images/bg/empresa_exterior_manha.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/fachadas-originais/empresa_exterior_manha.png",
      "locality": "Polo / Torre Vértice",
      "decision": "substituir",
      "status": "parcial",
      "deliveries": [
        "game/images/bg/torre_vertice_exterior_manha.png",
        "game/images/bg/empresa_exterior_manha.png",
        "game/images/bg/torre_vertice_exterior_tarde.png",
        "game/images/bg/torre_vertice_exterior_noite.png",
        "game/images/bg/empresa_exterior_tarde.png",
        "game/images/bg/empresa_exterior_noite.png"
      ],
      "consumers": [
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 2,
          "text": "$ renpy.dynamic(\"cn_fachada\", \"cn_chave\", \"cn_nome\")"
        },
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 3,
          "text": "$ cn_fachada = cenario_fachada(lugar)"
        },
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 5,
          "text": "if cn_fachada and (forcar or cn_chave not in cenarios_fachadas_vistas):"
        },
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 6,
          "text": "if not renpy.loadable(cn_fachada):"
        },
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 7,
          "text": "$ renpy.error(\"Fachada ainda não entregue: \" + cn_fachada)"
        },
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 8,
          "text": "scene expression cenario_cobrir(cn_fachada)"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 146,
          "text": "base = {\"predio_projeto\": \"empresa_exterior\", \"instituto\": \"fachada_instituto\","
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 147,
          "text": "\"torre_vertice\": \"torre_vertice_exterior\", \"casarao\": \"casarao_exterior\"}.get(lugar)"
        },
        {
          "path": "game/data/backgrounds.rpy",
          "line": 46,
          "text": "image bg empresa_exterior_manha = bg_cobrir(\"images/bg/empresa_exterior_manha.png\")"
        },
        {
          "path": "game/data/backgrounds.rpy",
          "line": 47,
          "text": "image bg empresa_exterior_noite = bg_cobrir(\"images/bg/empresa_exterior_noite.png\")"
        },
        {
          "path": "game/data/intermissoes_saude.rpy",
          "line": 28,
          "text": "\"bg\": \"empresa_exterior_manha\", \"abre\": 1, \"acoes\": [\"descansar\"], \"icone\": \"descansando\"},"
        }
      ],
      "evidence": [
        "docs/arte/producao-cenarios-2026-11-12/fachadas.json",
        "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
      ],
      "pending": "Primeira onda tem amostras; repetir continuidade mapa→fachada→andar no checkout final, sem generalizar QA anterior.",
      "owner": "Integração ctx_025ed6959295; coordenação no aceite e nas lacunas de arte"
    },
    {
      "id": "saude-validacao",
      "file": "game/images/evolucao/interiores/saude_consultorio_dia.png",
      "before": "game/images/evolucao/interiores/saude_consultorio_dia.png",
      "locality": "Instituto: validação, recepção e atendimento",
      "decision": "manter",
      "status": "parcial",
      "deliveries": [
        "game/images/evolucao/interiores/saude_recepcao_dia.png",
        "game/images/evolucao/interiores/saude_recepcao_noite.png",
        "game/images/evolucao/interiores/saude_atendimento_dia.png",
        "game/images/evolucao/interiores/saude_atendimento_noite.png"
      ],
      "consumers": [
        {
          "path": "game/story/act2_levantamento/scene_6_entrevista_stakeholders.rpy",
          "line": 7,
          "text": "scene bg escritorio_medica"
        },
        {
          "path": "game/story/act5_implementacao/scene_21_avaliacao_final.rpy",
          "line": 50,
          "text": "scene bg escritorio_medica"
        },
        {
          "path": "game/story/intermissoes/saude/mentoria_encontros.rpy",
          "line": 91,
          "text": "$ cenario_exibir(\"saude_recepcao\")"
        },
        {
          "path": "game/story/intermissoes/saude/mentoria_encontros.rpy",
          "line": 105,
          "text": "$ cenario_exibir(\"saude_recepcao\")"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 44,
          "text": "return clinica_profissional if store.cenario_local_ativo in (\"saude_recepcao\", \"saude_atendimento\") else padrao"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 47,
          "text": "return recepcao_balcao if store.cenario_local_ativo == \"saude_recepcao\" else left_zoom"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 155,
          "text": "return \"saude_recepcao\""
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 157,
          "text": "return \"saude_atendimento\""
        },
        {
          "path": "game/data/backgrounds.rpy",
          "line": 23,
          "text": "image bg escritorio_medica = bg_cobrir(\"images/evolucao/interiores/saude_consultorio_dia.png\", largura=1672, altura=941)"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 38,
          "text": "for _cn_local in (\"biblioteca\", \"laboratorio\", \"saude_recepcao\", \"saude_atendimento\"):"
        },
        {
          "path": "game/data/intermissoes_saude.rpy",
          "line": 30,
          "text": "\"bg\": \"escritorio_medica\", \"bg_noite\": \"saude_consultorio_noite\", \"abre\": 2, \"acoes\": [\"observar\"], \"icone\": \"atendendo\"},"
        }
      ],
      "evidence": [
        "docs/arte/producao-cenarios-2026-11-12/manifesto-ambientes.json",
        "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
      ],
      "pending": "Preservar validação/S6; revalidar restauração, privacidade e oclusão dos sprites após integração final, sem acesso clínico às outras rotas.",
      "owner": "Integração ctx_025ed6959295; coordenação no aceite e nas lacunas de arte"
    },
    {
      "id": "cozinha-republica",
      "file": "game/images/favores/bg/republica_cozinha_tarde.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-cozinha-cinema/republica_cozinha_tarde.png",
      "locality": "República: duas câmeras da mesma cozinha",
      "decision": "refinar",
      "status": "parcial",
      "deliveries": [
        "game/images/favores/bg/republica_cozinha_tarde.png",
        "game/images/favores/bg/republica_cozinha_noite.png",
        "game/images/bg/cozinha_noite.png"
      ],
      "consumers": [
        {
          "path": "game/story/act1_descoberta/scene_4_retorno_casa.rpy",
          "line": 57,
          "text": "scene bg cozinha_noite"
        },
        {
          "path": "game/story/rota_corporativo/co_03_casa_sem1.rpy",
          "line": 21,
          "text": "scene bg cozinha_noite"
        },
        {
          "path": "game/story/rota_startup/st_03_casa_sem1.rpy",
          "line": 59,
          "text": "scene bg cozinha_noite"
        },
        {
          "path": "game/logic/favores_mundo.rpy",
          "line": 317,
          "text": "\"favor_republica_cozinha\": ["
        },
        {
          "path": "game/data/backgrounds.rpy",
          "line": 32,
          "text": "image bg cozinha_noite = bg_cobrir(\"images/bg/cozinha_noite.png\")"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 28,
          "text": "image bg favor_republica_cozinha = bg_cobrir(\"images/favores/bg/republica_cozinha_tarde.png\")"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 71,
          "text": "image bg favor_republica_cozinha_noite = bg_cobrir(\"images/favores/bg/republica_cozinha_noite.png\")"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 104,
          "text": "\"favor_republica_cozinha\": {\"nome\": _(\"República · cozinha coletiva\"), \"lugar\": \"republica\","
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 154,
          "text": "\"favor_praca\": \"favor_praca_tarde\", \"favor_republica_cozinha\": \"favor_republica_cozinha\","
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 182,
          "text": "\"jantar\": {\"preparar\": \"favor_republica_cozinha\", \"retorno\": \"favor_republica_cozinha\", \"continuidade\": \"favor_republica_cozinha\"},"
        }
      ],
      "evidence": [
        "docs/arte/producao-cenarios-2026-11-12/manifesto-cozinha-cinema.json",
        "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
      ],
      "pending": "Alias noturno amplo ainda usa tarde com matriz no snapshot; ligar noite real, conferir panela/bilhete/tigela e mesa extensível, sem comida fixa nem corredor bloqueado. Feedback posterior: A cozinha da República ainda parece vazia. Rever sinais de uso e composição; conservar identidade da mesma residência e estados de objetos.",
      "owner": "ctx_5f233e1f0587; integrador valida a próxima entrega antes de novo aceite",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado"
    },
    {
      "id": "cinema-aceso",
      "file": "game/images/favores/bg/cine_sala_acesa.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-cozinha-cinema/cine_sala_acesa.png",
      "locality": "Cineclube: auditório aceso",
      "decision": "refinar",
      "status": "parcial",
      "deliveries": [
        "game/images/favores/bg/cine_sala_acesa.png",
        "game/images/favores/bg/cine_sala_escura.png",
        "game/images/favores/bg/cine_sala_projecao.png"
      ],
      "consumers": [
        {
          "path": "game/story/favores/06_cineclube.rpy",
          "line": 1,
          "text": "label favor_historia_cineclube(etapa=\"preparar\"):"
        },
        {
          "path": "game/logic/favores_mundo.rpy",
          "line": 193,
          "text": "if poi_id == \"favor_cine_sala\":"
        },
        {
          "path": "game/logic/favores_mundo.rpy",
          "line": 194,
          "text": "return (\"favor_cine_sala_acesa\" if _favor_etapa_aberta(\"cineclube\", (\"evento\",), semana)"
        },
        {
          "path": "game/logic/favores_mundo.rpy",
          "line": 195,
          "text": "else \"favor_cine_sala_escura\")"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 11,
          "text": "image bg favor_cine_sala_acesa = bg_cobrir(\"images/favores/bg/cine_sala_acesa.png\")"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 12,
          "text": "image bg favor_cine_sala_escura = bg_cobrir(\"images/favores/bg/cine_sala_escura.png\")"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 56,
          "text": "image bg favor_cine_sala_acesa_noite = bg_cobrir(\"images/favores/bg/cine_sala_acesa.png\")"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 57,
          "text": "image bg favor_cine_sala_escura_noite = bg_cobrir(\"images/favores/bg/cine_sala_escura.png\")"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 118,
          "text": "\"favor_cine_sala\": {\"nome\": _(\"Cineclube · sala de projeção\"), \"lugar\": \"cineclube\","
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 158,
          "text": "\"favor_cine_sala\": \"favor_cine_sala_escura\", \"favor_cine_cabine\": \"favor_cine_sala_escura\","
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 183,
          "text": "\"cineclube\": {\"preparar\": \"favor_cine_foyer\", \"evento\": \"favor_cine_sala\", \"retorno\": \"favor_cine_foyer\", \"continuidade\": \"favor_cine_cabine\"},"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 245,
          "text": "\"favor_cine_foyer\": [(\"favor_cine_sala\", (770, 230, 420, 370), _(\"Sala de projeção\"))],"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 246,
          "text": "\"favor_cine_sala\": [(\"favor_cine_foyer\", _FAV_ATALHO_A, _(\"Foyer\")),"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 248,
          "text": "\"favor_cine_cabine\": [(\"favor_cine_sala\", _FAV_ATALHO_A, _(\"Sala de projeção\"))],"
        },
        {
          "path": "game/scripts/mechanics/cinema_projecao.rpy",
          "line": 3,
          "text": "image bg favor_cine_sala_projecao = bg_cobrir(\"images/favores/bg/cine_sala_projecao.png\")"
        }
      ],
      "evidence": [
        "docs/arte/producao-cenarios-2026-11-12/manifesto-cozinha-cinema.json",
        "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
      ],
      "pending": "Selecionar acesa antes/depois; retirar tint noturno externo de sala sem janela, rever presença/poses; roda não é fileira de cinema. Amostra cinema2/cine_quadro_portao_maior.png: coordenador aprovou encaixe dentro da moldura, sem aceite global; texto de abertura no fluxo alternativo encaminhado para correção. Maré de Estrelas será sessão opcional em revisita/outro dia, não abertura antes da missão; preservar Portão/Quando a rua acorda e aguardar entrega final dos três quadros. Feedback posterior: O cinema precisa de variante com público. Produzir/revisar variante de público coerente com o estado da sessão; não fixar presença em todos os usos.",
      "owner": "ctx_c50e343fe49c; integrador valida a próxima entrega antes de novo aceite",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado"
    },
    {
      "id": "cinema-escuro",
      "file": "game/images/favores/bg/cine_sala_escura.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-cozinha-cinema/cine_sala_escura.png",
      "locality": "Cineclube: blackout e projeção",
      "decision": "refinar",
      "status": "parcial",
      "deliveries": [
        "game/images/favores/bg/cine_sala_acesa.png",
        "game/images/favores/bg/cine_sala_escura.png",
        "game/images/favores/bg/cine_sala_projecao.png"
      ],
      "consumers": [
        {
          "path": "game/story/favores/06_cineclube.rpy",
          "line": 9,
          "text": "call screen favor_folha(_(\"Quando a rua acorda\"), [(_(\"Quatro quadros da cópia recebida\"), _(\"Portão levantando. Mãos estendendo uma toalha. Banca de frutas. Ônibus vazio virando a esquina.\")), (_(\"Fim da cópia\"), _(\"A projeção escurece depois do ônibus. Duração: 12 minutos.\"))], origem=_(\"Filme ficcional do cineclube · leitura sem espera real\"), imagem=favor_historia_asset(\"cine_quadros_filme\", \"artefatos\"))"
        },
        {
          "path": "game/story/favores/06_cineclube.rpy",
          "line": 41,
          "text": "call screen favor_folha(_(\"Sessão de 12 minutos\"), [(_(\"Último quadro\"), _(\"O ônibus vazio vira a esquina. A imagem escurece, entram os créditos.\"))], origem=_(\"Quando a rua acorda · montagem de Rita\"), imagem=favor_historia_asset(\"cine_quadros_filme\", \"artefatos\"))"
        },
        {
          "path": "game/logic/favores_mundo.rpy",
          "line": 193,
          "text": "if poi_id == \"favor_cine_sala\":"
        },
        {
          "path": "game/logic/favores_mundo.rpy",
          "line": 194,
          "text": "return (\"favor_cine_sala_acesa\" if _favor_etapa_aberta(\"cineclube\", (\"evento\",), semana)"
        },
        {
          "path": "game/logic/favores_mundo.rpy",
          "line": 195,
          "text": "else \"favor_cine_sala_escura\")"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 11,
          "text": "image bg favor_cine_sala_acesa = bg_cobrir(\"images/favores/bg/cine_sala_acesa.png\")"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 12,
          "text": "image bg favor_cine_sala_escura = bg_cobrir(\"images/favores/bg/cine_sala_escura.png\")"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 56,
          "text": "image bg favor_cine_sala_acesa_noite = bg_cobrir(\"images/favores/bg/cine_sala_acesa.png\")"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 57,
          "text": "image bg favor_cine_sala_escura_noite = bg_cobrir(\"images/favores/bg/cine_sala_escura.png\")"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 118,
          "text": "\"favor_cine_sala\": {\"nome\": _(\"Cineclube · sala de projeção\"), \"lugar\": \"cineclube\","
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 120,
          "text": "\"favor_cine_cabine\": {\"nome\": _(\"Cineclube · cabine de projeção\"), \"lugar\": \"cineclube\","
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 158,
          "text": "\"favor_cine_sala\": \"favor_cine_sala_escura\", \"favor_cine_cabine\": \"favor_cine_sala_escura\","
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 183,
          "text": "\"cineclube\": {\"preparar\": \"favor_cine_foyer\", \"evento\": \"favor_cine_sala\", \"retorno\": \"favor_cine_foyer\", \"continuidade\": \"favor_cine_cabine\"},"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 245,
          "text": "\"favor_cine_foyer\": [(\"favor_cine_sala\", (770, 230, 420, 370), _(\"Sala de projeção\"))],"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 246,
          "text": "\"favor_cine_sala\": [(\"favor_cine_foyer\", _FAV_ATALHO_A, _(\"Foyer\")),"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 247,
          "text": "(\"favor_cine_cabine\", _FAV_ATALHO_B, _(\"Cabine de projeção\"))],"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 248,
          "text": "\"favor_cine_cabine\": [(\"favor_cine_sala\", _FAV_ATALHO_A, _(\"Sala de projeção\"))],"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 304,
          "text": "\"cine_quadros_filme\": (\"artefatos\", [\"cine_quadro_portao\", \"cine_quadro_toalha\", \"cine_quadro_frutas\", \"cine_quadro_onibus\"]),"
        },
        {
          "path": "game/scripts/mechanics/cinema_projecao.rpy",
          "line": 3,
          "text": "image bg favor_cine_sala_projecao = bg_cobrir(\"images/favores/bg/cine_sala_projecao.png\")"
        }
      ],
      "evidence": [
        "docs/arte/producao-cenarios-2026-11-12/manifesto-cozinha-cinema.json",
        "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
      ],
      "pending": "Ligar base projeção ao filme autorizado portão→toalha→frutas→ônibus, encaixar quadrilátero/letterbox e trocar luz no fim; cabine ainda usa auditório, não existe câmera própria entregue. Amostra cinema2/cine_quadro_portao_maior.png: coordenador aprovou encaixe dentro da moldura, sem aceite global; texto de abertura no fluxo alternativo encaminhado para correção. Maré de Estrelas será sessão opcional em revisita/outro dia, não abertura antes da missão; preservar Portão/Quando a rua acorda e aguardar entrega final dos três quadros. Feedback posterior: O cinema precisa de variante com público. Produzir/revisar variante de público coerente com o estado da sessão; não fixar presença em todos os usos.",
      "owner": "ctx_c50e343fe49c; integrador valida a próxima entrega antes de novo aceite",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado"
    },
    {
      "id": "festa-legado",
      "file": "game/images/_deprecated/bg/escritorio_festa.png",
      "before": "game/images/_deprecated/bg/escritorio_festa.png",
      "locality": "Acervo: escritório de festa antigo",
      "decision": "legado",
      "status": "legado triado",
      "deliveries": [],
      "consumers": [],
      "evidence": [
        "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
      ],
      "pending": "Sem consumidor exato encontrado; conservar acervo, reabrir somente se uso aparecer. Festa ativa tratada em ficha separada.",
      "owner": "Coordenação: manter acervo"
    },
    {
      "id": "transito-legado",
      "file": "game/images/_deprecated/bg/transito_dia.png",
      "before": "game/images/_deprecated/bg/transito_dia.png",
      "locality": "Acervo: trânsito dia antigo",
      "decision": "legado",
      "status": "legado triado",
      "deliveries": [],
      "consumers": [],
      "evidence": [
        "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
      ],
      "pending": "Sem consumidor exato encontrado; não apagar nem confundir com manhã/tarde/noite ativos.",
      "owner": "Coordenação: manter acervo"
    },
    {
      "id": "festa-ativa",
      "file": "game/images/bg/escritorio_interior_festa.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/escritorios-originais/escritorio_interior_festa.png",
      "locality": "Festa Polo / celebração Compasso",
      "decision": "refinar",
      "status": "parcial",
      "deliveries": [
        "game/images/bg/escritorio_interior_festa.png",
        "game/images/bg/compasso_escritorio_festa.png",
        "game/images/cgs/s4.png",
        "game/images/cgs/c2.png"
      ],
      "consumers": [
        {
          "path": "game/story/act4_arquitetura/scene_15_aniversario_surpresa.rpy",
          "line": 73,
          "text": "scene bg escritorio_interior_festa"
        },
        {
          "path": "game/story/act4_arquitetura/scene_15_aniversario_surpresa.rpy",
          "line": 83,
          "text": "$ cg_mostrar(\"s4\")"
        },
        {
          "path": "game/story/rota_corporativo/co_14_comemoracao.rpy",
          "line": 51,
          "text": "scene bg compasso_escritorio_festa"
        },
        {
          "path": "game/story/rota_corporativo/co_14_comemoracao.rpy",
          "line": 53,
          "text": "$ cg_mostrar(\"c2\")"
        },
        {
          "path": "game/data/backgrounds.rpy",
          "line": 50,
          "text": "image bg escritorio_interior_festa = bg_cobrir(\"images/bg/escritorio_interior_festa.png\")"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 4,
          "text": "image bg compasso_escritorio_festa = bg_cobrir(\"images/bg/compasso_escritorio_festa.png\")"
        },
        {
          "path": "game/data/cgs.rpy",
          "line": 19,
          "text": "\"s4\": {\"momento\": \"scene_15_aniversario_surpresa\"},"
        },
        {
          "path": "game/data/cgs.rpy",
          "line": 26,
          "text": "\"c2\": {\"momento\": \"co_14_comemoracao\"},"
        },
        {
          "path": "game/data/cgs.rpy",
          "line": 69,
          "text": "image cg_s4 = cg_cobrir(CGS[\"s4\"][\"arquivo\"])"
        },
        {
          "path": "game/data/cgs.rpy",
          "line": 74,
          "text": "image cg_c2 = cg_cobrir(CGS[\"c2\"][\"arquivo\"])"
        }
      ],
      "evidence": [
        "docs/arte/producao-cenarios-2026-11-12/cgs-escritorios.json",
        "docs/arte/producao-cenarios-2026-11-12/escritorios.json",
        "docs/arte/producao-cenarios-2026-11-12/integracao-localidades.md",
        "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
      ],
      "pending": "S4/C2 integradas e capturadas. Aniversário Saúde e 25 anos Compasso preservados; captura não certifica toda a campanha nem solução do chamado. Feedback posterior: A festa está sem pessoas e sem conteúdo nas telas. Rever presença e conteúdo de telas por evento, preservando personagens e continuidade com CGs.",
      "owner": "ctx_c50e343fe49c; integrador valida a próxima entrega antes de novo aceite",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado"
    },
    {
      "id": "transito-ativo",
      "file": "game/images/bg/transito_manha.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-transito/transito_manha.png",
      "locality": "Via urbana: trânsito ativo",
      "decision": "refinar",
      "status": "parcial",
      "deliveries": [
        "game/images/bg/transito_manha.png",
        "game/images/bg/transito_tarde.png",
        "game/images/bg/transito_noite.png",
        "game/images/bg/aterro_parque_dia.png",
        "game/images/bg/aterro_parque_tarde.png",
        "game/images/bg/aterro_parque_noite.png"
      ],
      "consumers": [
        {
          "path": "game/story/act1_descoberta/scene_4_retorno_casa.rpy",
          "line": 8,
          "text": "scene bg transito_noite"
        },
        {
          "path": "game/story/act2_levantamento/scene_5_preparacao_entrevista.rpy",
          "line": 25,
          "text": "scene bg transito_manha"
        },
        {
          "path": "game/story/act2_levantamento/scene_9_retorno_casa_sem2.rpy",
          "line": 10,
          "text": "scene bg transito_noite"
        },
        {
          "path": "game/story/act3_especificacao/scene_13_retorno_casa_sem3.rpy",
          "line": 8,
          "text": "scene bg transito_noite"
        },
        {
          "path": "game/story/act5_implementacao/scene_18_codificacao_implementacao.rpy",
          "line": 128,
          "text": "scene bg transito_noite"
        },
        {
          "path": "game/story/act5_implementacao/scene_21_avaliacao_final.rpy",
          "line": 37,
          "text": "scene bg transito_tarde"
        },
        {
          "path": "game/story/rota_corporativo/co_03_casa_sem1.rpy",
          "line": 10,
          "text": "scene bg transito_noite"
        },
        {
          "path": "game/story/rota_corporativo/co_08_casa_sem2.rpy",
          "line": 11,
          "text": "scene bg transito_noite"
        },
        {
          "path": "game/story/rota_corporativo/co_12_casa_sem3.rpy",
          "line": 11,
          "text": "scene bg transito_noite"
        },
        {
          "path": "game/story/rota_startup/st_01_chegada.rpy",
          "line": 7,
          "text": "scene bg transito_manha"
        },
        {
          "path": "game/story/rota_startup/st_03_casa_sem1.rpy",
          "line": 7,
          "text": "scene bg transito_noite"
        },
        {
          "path": "game/story/rota_startup/st_08_casa_sem2.rpy",
          "line": 9,
          "text": "scene bg transito_noite"
        },
        {
          "path": "game/story/rota_startup/st_12_casa_sem3.rpy",
          "line": 10,
          "text": "scene bg transito_noite"
        },
        {
          "path": "game/story/rota_startup/st_18_lancamento.rpy",
          "line": 140,
          "text": "scene bg transito_manha"
        },
        {
          "path": "game/data/backgrounds.rpy",
          "line": 34,
          "text": "image bg transito_manha = bg_cobrir(\"images/bg/transito_manha.png\")"
        },
        {
          "path": "game/data/backgrounds.rpy",
          "line": 35,
          "text": "image bg transito_tarde = bg_cobrir(\"images/bg/transito_tarde.png\")"
        },
        {
          "path": "game/data/backgrounds.rpy",
          "line": 36,
          "text": "image bg transito_noite = bg_cobrir(\"images/bg/transito_noite.png\")"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 66,
          "text": "image bg aterro_parque_dia = bg_cobrir(\"images/bg/aterro_parque_dia.png\")"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 67,
          "text": "image bg aterro_parque_tarde = bg_cobrir(\"images/bg/aterro_parque_tarde.png\")"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 68,
          "text": "image bg aterro_parque_noite = bg_cobrir(\"images/bg/aterro_parque_noite.png\")"
        },
        {
          "path": "game/data/intermissoes_corporativo.rpy",
          "line": 48,
          "text": "\"bg\": \"aterro_parque_dia\","
        },
        {
          "path": "game/data/mapa_cidade.rpy",
          "line": 129,
          "text": "\"onibus\": {\"nome\": _(\"Ônibus\"), \"fundo\": \"transito_tarde\","
        },
        {
          "path": "game/data/mapa_cidade.rpy",
          "line": 131,
          "text": "\"metro\": {\"nome\": _(\"Metrô\"), \"fundo\": \"transito_tarde\","
        },
        {
          "path": "game/data/mapa_cidade.rpy",
          "line": 133,
          "text": "\"calcada\": {\"nome\": _(\"A pé\"), \"fundo\": \"transito_tarde\","
        }
      ],
      "evidence": [
        "docs/arte/producao-cenarios-2026-11-12/aterro-parque.json",
        "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md",
        "docs/arte/producao-cenarios-2026-11-12/transito.json"
      ],
      "pending": "Trânsito ativo refinado e família própria Aterro dia/tarde/noite entregue para POI existente. Remapeamento, exceção semanal antiga, corte e horários precisam de QA; Aterro é parque, não abrigo nem nova missão, manhã não produzida sem consumidor confirmado. Feedback posterior: O letreiro do ônibus está ilegível. Identificar o enquadramento/consumidor exato e revisar legibilidade do letreiro; não presumir revisão de todas as variantes já entregue.",
      "owner": "ctx_9a56a628d0ef; integrador valida a próxima entrega antes de novo aceite",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado"
    },
    {
      "id": "coworking-telas",
      "file": "game/images/bg/startup_coworking_tarde.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-coworking-telas/startup_coworking_tarde.png",
      "locality": "Casarão: coworking GranaGo",
      "decision": "manter",
      "status": "parcial",
      "deliveries": [
        "game/images/bg/startup_coworking_manha.png",
        "game/images/bg/startup_coworking_tarde.png",
        "game/images/bg/startup_coworking_noite.png"
      ],
      "consumers": [
        {
          "path": "game/story/intermissoes/startup/s01.rpy",
          "line": 11,
          "text": "scene bg startup_coworking_tarde"
        },
        {
          "path": "game/story/intermissoes/startup/s02.rpy",
          "line": 8,
          "text": "scene bg startup_coworking_tarde"
        },
        {
          "path": "game/story/intermissoes/startup/s03.rpy",
          "line": 8,
          "text": "scene bg startup_coworking_tarde"
        },
        {
          "path": "game/story/intermissoes/startup/s04.rpy",
          "line": 8,
          "text": "scene bg startup_coworking_tarde"
        },
        {
          "path": "game/story/rota_startup/st_01_chegada.rpy",
          "line": 18,
          "text": "scene bg startup_coworking_manha"
        },
        {
          "path": "game/story/rota_startup/st_01_chegada.rpy",
          "line": 108,
          "text": "show expression \"images/artifacts/st_painel_metricas.png\" as st_painel at artefato_tela"
        },
        {
          "path": "game/story/rota_startup/st_02_reuniao_ciclo.rpy",
          "line": 42,
          "text": "show expression \"images/artifacts/st_quadro_kanban.png\" as st_kanban at artefato_tela"
        },
        {
          "path": "game/story/rota_startup/st_04_preparacao.rpy",
          "line": 9,
          "text": "scene bg startup_coworking_manha"
        },
        {
          "path": "game/story/rota_startup/st_06_classificacao.rpy",
          "line": 10,
          "text": "scene bg startup_coworking_manha"
        },
        {
          "path": "game/story/rota_startup/st_06_classificacao.rpy",
          "line": 132,
          "text": "scene bg startup_coworking_tarde"
        },
        {
          "path": "game/story/rota_startup/st_09_historias.rpy",
          "line": 10,
          "text": "scene bg startup_coworking_manha"
        },
        {
          "path": "game/story/rota_startup/st_11_inspecao.rpy",
          "line": 12,
          "text": "scene bg startup_coworking_tarde"
        },
        {
          "path": "game/story/rota_startup/st_11_inspecao.rpy",
          "line": 168,
          "text": "scene bg startup_coworking_noite"
        },
        {
          "path": "game/story/rota_startup/st_13_arquitetura.rpy",
          "line": 11,
          "text": "scene bg startup_coworking_manha"
        },
        {
          "path": "game/story/rota_startup/st_13_arquitetura.rpy",
          "line": 149,
          "text": "scene bg startup_coworking_tarde"
        },
        {
          "path": "game/story/rota_startup/st_15_gestao.rpy",
          "line": 28,
          "text": "show expression \"images/artifacts/st_quadro_kanban.png\" as st_kanban at artefato_tela"
        },
        {
          "path": "game/story/rota_startup/st_15_gestao.rpy",
          "line": 148,
          "text": "show expression \"images/artifacts/st_painel_metricas.png\" as st_painel at artefato_tela"
        },
        {
          "path": "game/story/rota_startup/st_15_gestao.rpy",
          "line": 214,
          "text": "scene bg startup_coworking_tarde"
        },
        {
          "path": "game/story/rota_startup/st_16_codificacao.rpy",
          "line": 11,
          "text": "scene bg startup_coworking_manha"
        },
        {
          "path": "game/story/rota_startup/st_16_codificacao.rpy",
          "line": 109,
          "text": "scene bg startup_coworking_tarde"
        },
        {
          "path": "game/story/rota_startup/st_16_codificacao.rpy",
          "line": 238,
          "text": "scene bg startup_coworking_noite"
        },
        {
          "path": "game/story/rota_startup/st_17_testes_seguranca.rpy",
          "line": 11,
          "text": "scene bg startup_coworking_manha"
        },
        {
          "path": "game/story/rota_startup/st_17_testes_seguranca.rpy",
          "line": 188,
          "text": "scene bg startup_coworking_tarde"
        },
        {
          "path": "game/story/rota_startup/st_17_testes_seguranca.rpy",
          "line": 227,
          "text": "scene bg startup_coworking_noite"
        },
        {
          "path": "game/story/rota_startup/st_18_lancamento.rpy",
          "line": 11,
          "text": "scene bg startup_coworking_manha"
        },
        {
          "path": "game/story/rota_startup/st_18_lancamento.rpy",
          "line": 94,
          "text": "scene bg startup_coworking_manha"
        },
        {
          "path": "game/story/rota_startup/st_18_lancamento.rpy",
          "line": 100,
          "text": "show expression \"images/artifacts/st_painel_metricas.png\" as tela_painel at artefato_tela"
        },
        {
          "path": "game/data/backgrounds.rpy",
          "line": 56,
          "text": "image bg startup_coworking_manha = bg_cobrir(\"images/bg/startup_coworking_manha.png\")"
        },
        {
          "path": "game/data/backgrounds.rpy",
          "line": 57,
          "text": "image bg startup_coworking_tarde = bg_cobrir(\"images/bg/startup_coworking_tarde.png\")"
        },
        {
          "path": "game/data/backgrounds.rpy",
          "line": 58,
          "text": "image bg startup_coworking_noite = bg_cobrir(\"images/bg/startup_coworking_noite.png\")"
        },
        {
          "path": "game/data/intermissoes_startup.rpy",
          "line": 18,
          "text": "{\"id\": \"mesa\", \"nome\": _(\"Mesa da equipe\"), \"lugar\": \"casarao\", \"sub\": _(\"2º andar · mesa da equipe\"), \"bg\": \"startup_coworking_tarde\","
        },
        {
          "path": "game/data/intermissoes_startup.rpy",
          "line": 19,
          "text": "\"bg_semana\": {6: \"startup_coworking_noite\"}, \"abre\": 1, \"acoes\": [], \"icone\": \"programando\"},"
        },
        {
          "path": "game/data/mapa_cidade.rpy",
          "line": 139,
          "text": "\"escada\": {\"nome\": _(\"Escada do casarão\"), \"fundo\": \"startup_coworking_tarde\","
        },
        {
          "path": "game/scripts/mechanics/conteudos_localidades.rpy",
          "line": 118,
          "text": "\"coworking\": (\"startup_coworking_manha\", \"startup_coworking_tarde\", \"startup_coworking_noite\"),"
        }
      ],
      "evidence": [
        "docs/arte/producao-cenarios-2026-11-12/auditoria-restantes.md",
        "docs/arte/producao-cenarios-2026-11-12/coworking-telas.json"
      ],
      "pending": "Três bases sem dashboards entregues; quad inclinado preservado e artefato legível na UI conforme decisão do integrador. Camadas por etapa, seleção diurna até15h e estado 1.0/quarta seguem com ctx_23a0fb0ed56e; QA pendente. U1/U5 inspecionadas pelo produtor, mantidas sem edição. Feedback posterior: As telas do coworking estão vazias. Rever conteúdo visível nas telas por etapa; consulta em UI não encerra este feedback espacial.",
      "owner": "ctx_9a56a628d0ef; integrador valida a próxima entrega antes de novo aceite",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado"
    },
    {
      "id": "reuniao-compartilhada",
      "file": "game/images/bg/sala_reunioes_tarde.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/polo-refinos-originais/sala_reunioes_tarde.png",
      "locality": "Polo / Casarão / Torre equipe / CAB",
      "decision": "manter",
      "status": "parcial",
      "deliveries": [
        "game/images/bg/casarao_reuniao_dia.png",
        "game/images/bg/torre_reuniao_dia.png",
        "game/images/bg/torre_cab_dia.png",
        "game/images/bg/torre_cab_noite.png",
        "game/images/cgs/u2.png",
        "game/images/bg/sala_reunioes_tarde.png",
        "game/images/bg/sala_reunioes_manha.png",
        "game/images/bg/sala_reunioes_noite.png"
      ],
      "consumers": [
        {
          "path": "game/story/act1_descoberta/scene_3_reuniao_inicial.rpy",
          "line": 4,
          "text": "scene bg sala_reunioes_tarde"
        },
        {
          "path": "game/story/intermissoes/saude/s01.rpy",
          "line": 24,
          "text": "label im_saude_s1_estudar_sala_reunioes:"
        },
        {
          "path": "game/story/intermissoes/saude/s02.rpy",
          "line": 55,
          "text": "label im_saude_s2_estudar_sala_reunioes:"
        },
        {
          "path": "game/story/intermissoes/saude/s03.rpy",
          "line": 52,
          "text": "label im_saude_s3_estudar_sala_reunioes:"
        },
        {
          "path": "game/story/intermissoes/saude/s04.rpy",
          "line": 80,
          "text": "label im_saude_s4_estudar_sala_reunioes:"
        },
        {
          "path": "game/story/intermissoes/saude/s05.rpy",
          "line": 77,
          "text": "label im_saude_s5_estudar_sala_reunioes:"
        },
        {
          "path": "game/story/intermissoes/saude/s06.rpy",
          "line": 24,
          "text": "label im_saude_s6_estudar_sala_reunioes:"
        },
        {
          "path": "game/story/intermissoes/saude/s07.rpy",
          "line": 87,
          "text": "label im_saude_s7_estudar_sala_reunioes:"
        },
        {
          "path": "game/story/rota_corporativo/co_02_ciclo_legado.rpy",
          "line": 11,
          "text": "scene bg torre_reuniao_dia"
        },
        {
          "path": "game/story/rota_corporativo/co_05_entrevista.rpy",
          "line": 11,
          "text": "scene bg torre_reuniao_dia"
        },
        {
          "path": "game/story/rota_corporativo/co_13_arquitetura.rpy",
          "line": 12,
          "text": "scene bg torre_reuniao_dia"
        },
        {
          "path": "game/story/rota_corporativo/co_15_gestao.rpy",
          "line": 12,
          "text": "scene bg torre_reuniao_dia"
        },
        {
          "path": "game/story/rota_startup/st_02_reuniao_ciclo.rpy",
          "line": 7,
          "text": "scene bg casarao_reuniao_dia"
        },
        {
          "path": "game/story/rota_startup/st_05_entrevista.rpy",
          "line": 9,
          "text": "scene bg casarao_reuniao_dia"
        },
        {
          "path": "game/story/rota_startup/st_05_entrevista.rpy",
          "line": 67,
          "text": "$ cg_mostrar(\"u2\")"
        },
        {
          "path": "game/story/rota_startup/st_15_gestao.rpy",
          "line": 11,
          "text": "scene bg casarao_reuniao_dia"
        },
        {
          "path": "game/data/backgrounds.rpy",
          "line": 38,
          "text": "image bg sala_reunioes_manha = bg_cobrir(\"images/bg/sala_reunioes_manha.png\")"
        },
        {
          "path": "game/data/backgrounds.rpy",
          "line": 39,
          "text": "image bg sala_reunioes_tarde = bg_cobrir(\"images/bg/sala_reunioes_tarde.png\")"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 5,
          "text": "image bg casarao_reuniao_dia = bg_cobrir(\"images/bg/casarao_reuniao_dia.png\", largura=1672, altura=941)"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 6,
          "text": "image bg torre_reuniao_dia = bg_cobrir(\"images/bg/torre_reuniao_dia.png\", largura=1672, altura=941)"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 7,
          "text": "image bg torre_cab_dia = bg_cobrir(\"images/bg/torre_cab_dia.png\", largura=1672, altura=941)"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 8,
          "text": "image bg torre_cab_noite = bg_cobrir(\"images/bg/torre_cab_noite.png\", largura=1672, altura=941)"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 65,
          "text": "image bg sala_reunioes_noite = bg_cobrir(\"images/bg/sala_reunioes_noite.png\")"
        },
        {
          "path": "game/data/cgs.rpy",
          "line": 22,
          "text": "\"u2\": {\"momento\": \"st_05_entrevista\"},"
        },
        {
          "path": "game/data/cgs.rpy",
          "line": 72,
          "text": "image cg_u2 = cg_cobrir(CGS[\"u2\"][\"arquivo\"])"
        },
        {
          "path": "game/data/intermissoes_corporativo.rpy",
          "line": 40,
          "text": "\"bg\": \"torre_cab_dia\", \"bg_noite\": \"torre_cab_noite\","
        },
        {
          "path": "game/data/intermissoes_saude.rpy",
          "line": 21,
          "text": "{\"id\": \"sala_reunioes\", \"nome\": _(\"Sala de reuniões\"), \"lugar\": \"predio_projeto\", \"sub\": _(\"3º piso · sala de reuniões (térreo = piso 1)\"),"
        },
        {
          "path": "game/data/intermissoes_saude.rpy",
          "line": 22,
          "text": "\"bg\": \"sala_reunioes_tarde\", \"abre\": 1, \"acoes\": [\"estudar\"], \"icone\": \"reuniao\"},"
        },
        {
          "path": "game/data/intermissoes_saude.rpy",
          "line": 41,
          "text": "\"sala_reunioes\": [\"developer_management\"],"
        },
        {
          "path": "game/data/intermissoes_saude.rpy",
          "line": 49,
          "text": "\"sala_reunioes\": [\"developer_management\", \"developer_project\"],"
        },
        {
          "path": "game/data/intermissoes_saude.rpy",
          "line": 59,
          "text": "\"sala_reunioes\": [\"developer_requirements\", \"developer_management\"],"
        },
        {
          "path": "game/data/intermissoes_saude.rpy",
          "line": 68,
          "text": "\"sala_reunioes\": [\"developer_management\", \"developer_project\"],"
        },
        {
          "path": "game/data/intermissoes_saude.rpy",
          "line": 78,
          "text": "\"sala_reunioes\": [\"developer_management\", \"developer_requirements\"],"
        },
        {
          "path": "game/data/intermissoes_saude.rpy",
          "line": 89,
          "text": "\"sala_reunioes\": [\"developer_project\"],"
        },
        {
          "path": "game/data/intermissoes_saude.rpy",
          "line": 101,
          "text": "\"sala_reunioes\": [\"developer_management\", \"developer_project\"],"
        },
        {
          "path": "game/data/intermissoes_saude.rpy",
          "line": 113,
          "text": "\"sala_reunioes\": [\"developer_project\", \"developer_quality\"],"
        }
      ],
      "evidence": [
        "docs/arte/producao-cenarios-2026-11-12/auditoria-restantes.md",
        "docs/arte/producao-cenarios-2026-11-12/cgs-cafe-entrevista.json",
        "docs/arte/producao-cenarios-2026-11-12/integracao-localidades.md",
        "docs/arte/producao-cenarios-2026-11-12/polo-refinos.json",
        "docs/arte/producao-cenarios-2026-11-12/reunioes.json"
      ],
      "pending": "U2 integrada e capturada; celular de costas preservado. Caixa ampliada cobre parte das mãos/objetos inferiores. Pauta contextual, poses sentadas, reflexos e máscaras não ficam certificados por esse teste.",
      "owner": "Camadas ctx_23a0fb0ed56e; integração/QA ctx_025ed6959295; coordenação no aceite"
    },
    {
      "id": "cafe-compartilhado",
      "file": "game/images/bg/empresa_cafe_tarde.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/polo-refinos-originais/empresa_cafe_tarde.png",
      "locality": "Copa Polo / esquina / Casarão térreo / Torre térreo e copa",
      "decision": "manter",
      "status": "parcial",
      "deliveries": [
        "game/images/bg/cafe_esquina_manha.png",
        "game/images/bg/cafe_esquina_tarde.png",
        "game/images/bg/cafe_esquina_noite.png",
        "game/images/bg/cafe_esquina_chuva.png",
        "game/images/bg/cafe_casarao_tarde.png",
        "game/images/bg/cafe_casarao_dia.png",
        "game/images/bg/cafe_casarao_noite.png",
        "game/images/bg/cafe_torre_terreo_dia.png",
        "game/images/bg/cafe_torre_terreo_noite.png",
        "game/images/bg/copa_torre_tarde.png",
        "game/images/cgs/j2_cafe.png",
        "game/images/cgs/j2_cafe_noite.png",
        "game/images/bg/cafe_esquina_chuva_noite.png",
        "game/images/bg/empresa_cafe_tarde.png",
        "game/images/bg/empresa_cafe_manha.png",
        "game/images/bg/empresa_cafe_noite.png"
      ],
      "consumers": [
        {
          "path": "game/story/act2_levantamento/scene_8_cafe_informal.rpy",
          "line": 5,
          "text": "scene bg empresa_cafe_tarde"
        },
        {
          "path": "game/story/act5_implementacao/scene_20_deploy_final.rpy",
          "line": 85,
          "text": "scene bg empresa_cafe_tarde"
        },
        {
          "path": "game/story/favores/09_foto_joice.rpy",
          "line": 15,
          "text": "show expression (\"bg cafe_esquina_chuva_noite\" if time_period() == \"noite\" else \"bg cafe_esquina_chuva\") as bg"
        },
        {
          "path": "game/story/favores/09_foto_joice.rpy",
          "line": 32,
          "text": "$ cg_mostrar(\"j2_cafe_noite\" if time_period() == \"noite\" else \"j2_cafe\")"
        },
        {
          "path": "game/story/rota_corporativo/co_07_cafe.rpy",
          "line": 11,
          "text": "scene bg copa_torre_tarde"
        },
        {
          "path": "game/story/rota_startup/st_07_social.rpy",
          "line": 9,
          "text": "scene bg cafe_casarao_tarde"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 16,
          "text": "if bg.startswith(\"cafe_esquina_\") and bg != \"cafe_esquina_chuva\":"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 17,
          "text": "return \"cafe_esquina_\" + (\"noite\" if hora >= 18 or hora < 6 else \"tarde\" if hora >= 16 else \"manha\")"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 18,
          "text": "if bg.startswith(\"cafe_casarao_\"):"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 19,
          "text": "return \"cafe_casarao_\" + (\"noite\" if hora >= 18 or hora < 6 else \"tarde\" if hora >= 16 else \"dia\")"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 20,
          "text": "if bg.startswith(\"cafe_torre_terreo_\"):"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 21,
          "text": "return \"cafe_torre_terreo_\" + (\"noite\" if hora >= 18 or hora < 6 else \"dia\")"
        },
        {
          "path": "game/data/backgrounds.rpy",
          "line": 26,
          "text": "image bg empresa_cafe_manha = bg_cobrir(\"images/bg/empresa_cafe_manha.png\")"
        },
        {
          "path": "game/data/backgrounds.rpy",
          "line": 27,
          "text": "image bg empresa_cafe_tarde = bg_cobrir(\"images/bg/empresa_cafe_tarde.png\")"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 47,
          "text": "image bg cafe_esquina_manha = bg_cobrir(\"images/bg/cafe_esquina_manha.png\")"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 48,
          "text": "image bg cafe_esquina_tarde = bg_cobrir(\"images/bg/cafe_esquina_tarde.png\")"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 49,
          "text": "image bg cafe_esquina_noite = bg_cobrir(\"images/bg/cafe_esquina_noite.png\")"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 50,
          "text": "image bg cafe_esquina_chuva = bg_cobrir(\"images/bg/cafe_esquina_chuva.png\")"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 51,
          "text": "image bg cafe_casarao_tarde = bg_cobrir(\"images/bg/cafe_casarao_tarde.png\")"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 52,
          "text": "image bg cafe_casarao_dia = bg_cobrir(\"images/bg/cafe_casarao_dia.png\")"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 53,
          "text": "image bg cafe_casarao_noite = bg_cobrir(\"images/bg/cafe_casarao_noite.png\")"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 54,
          "text": "image bg cafe_torre_terreo_dia = bg_cobrir(\"images/bg/cafe_torre_terreo_dia.png\")"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 55,
          "text": "image bg cafe_torre_terreo_noite = bg_cobrir(\"images/bg/cafe_torre_terreo_noite.png\")"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 56,
          "text": "image bg copa_torre_tarde = bg_cobrir(\"images/bg/copa_torre_tarde.png\")"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 64,
          "text": "image bg empresa_cafe_noite = bg_cobrir(\"images/bg/empresa_cafe_noite.png\")"
        },
        {
          "path": "game/data/cgs.rpy",
          "line": 31,
          "text": "\"j2_cafe\": {\"momento\": \"favor_historia_foto_joice\"},"
        },
        {
          "path": "game/data/cgs.rpy",
          "line": 32,
          "text": "\"j2_cafe_noite\": {\"momento\": \"favor_historia_foto_joice\"},"
        },
        {
          "path": "game/data/cgs.rpy",
          "line": 79,
          "text": "image cg_j2_cafe = cg_cobrir(CGS[\"j2_cafe\"][\"arquivo\"])"
        },
        {
          "path": "game/data/cgs.rpy",
          "line": 80,
          "text": "image cg_j2_cafe_noite = cg_cobrir(CGS[\"j2_cafe_noite\"][\"arquivo\"])"
        },
        {
          "path": "game/data/cidade_aberta.rpy",
          "line": 15,
          "text": "\"bg\": \"cafe_casarao_dia\", \"abre\": 1, \"acoes\": [\"visita_publica\"], \"icone\": \"cafe\"},"
        },
        {
          "path": "game/data/cidade_aberta.rpy",
          "line": 18,
          "text": "\"bg\": \"cafe_torre_terreo_dia\", \"abre\": 1, \"acoes\": [\"visita_publica\"], \"icone\": \"cafe\"},"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 110,
          "text": "\"favor_cafe_esquina\": {\"nome\": _(\"Café da esquina · mesa da janela\"), \"lugar\": \"cafe_esquina\","
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 156,
          "text": "\"favor_cafe_esquina\": \"cafe_esquina_tarde\", \"favor_mercado_atelie\": \"favor_mercado_atelie\","
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 210,
          "text": "\"cafe\": {\"minutos\": 45, \"poi\": \"favor_cafe_esquina\", \"duracao\": 45, \"local\": \"cafe\", \"sufixo\": _(\" (no café, se chover)\")},"
        },
        {
          "path": "game/data/intermissoes_corporativo.rpy",
          "line": 31,
          "text": "\"bg\": \"cafe_torre_terreo_dia\","
        },
        {
          "path": "game/data/intermissoes_saude.rpy",
          "line": 24,
          "text": "\"bg\": \"empresa_cafe_tarde\", \"abre\": 1, \"acoes\": [\"descansar\"], \"icone\": \"cafe\"},"
        },
        {
          "path": "game/data/intermissoes_startup.rpy",
          "line": 22,
          "text": "{\"id\": \"cafe\", \"nome\": _(\"Café da esquina\"), \"lugar\": \"cafe_esquina\", \"sub\": _(\"térreo, na esquina\"), \"bg\": \"cafe_esquina_tarde\","
        },
        {
          "path": "game/data/joice.rpy",
          "line": 23,
          "text": "{\"id\": \"joice_cafe\", \"nome\": _(\"Mesa de Joice no café\"), \"lugar\": \"cafe_esquina\","
        },
        {
          "path": "game/data/joice.rpy",
          "line": 24,
          "text": "\"sub\": _(\"mesa da janela · encontro combinado\"), \"bg\": \"cafe_esquina_tarde\","
        },
        {
          "path": "game/data/mapa_cidade.rpy",
          "line": 68,
          "text": "\"cafe_esquina\": {\"nome\": _(\"Café da esquina\"), \"bairro\": \"botafogo\","
        },
        {
          "path": "game/data/mapa_cidade.rpy",
          "line": 122,
          "text": "(\"cafe_esquina\", \"casarao\"): (0, \"escada\"),"
        },
        {
          "path": "game/scripts/mechanics/cinema_projecao.rpy",
          "line": 4,
          "text": "image bg cafe_esquina_chuva_noite = bg_cobrir(\"images/bg/cafe_esquina_chuva_noite.png\")"
        }
      ],
      "evidence": [
        "docs/arte/producao-cenarios-2026-11-12/auditoria-restantes.md",
        "docs/arte/producao-cenarios-2026-11-12/cafes.json",
        "docs/arte/producao-cenarios-2026-11-12/cgs-cafe-entrevista.json",
        "docs/arte/producao-cenarios-2026-11-12/integracao-localidades.md",
        "docs/arte/producao-cenarios-2026-11-12/polo-refinos.json"
      ],
      "pending": "J2 dia/noite integrada, seletor sem matriz e restauração de fundo documentados. Caixa ampliada cobre parte das mãos/objetos inferiores; fotografias e composição de todos os cafés continuam sem aceite global. Feedback posterior: A copa empresa_cafe tem dois micro-ondas, quadro vazio e falta de xícaras. Rever equipamentos, quadro e xícaras; comparar com a versão entregue e validar apoios/estados.",
      "owner": "ctx_5f233e1f0587; integrador valida a próxima entrega antes de novo aceite",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado"
    },
    {
      "id": "instituto-fachada",
      "file": "game/images/bg/fachada_instituto_tarde.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/fachadas-originais/fachada_instituto_tarde.png",
      "locality": "Instituto: entrada pública",
      "decision": "refinar",
      "status": "parcial",
      "deliveries": [
        "game/images/bg/fachada_instituto_tarde.png",
        "game/images/bg/fachada_instituto_manha.png",
        "game/images/bg/fachada_instituto_noite.png"
      ],
      "consumers": [
        {
          "path": "game/story/interiores/cidade_aberta.rpy",
          "line": 1,
          "text": "label cidade_visita_cidade_instituto:"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 146,
          "text": "base = {\"predio_projeto\": \"empresa_exterior\", \"instituto\": \"fachada_instituto\","
        },
        {
          "path": "game/data/backgrounds.rpy",
          "line": 21,
          "text": "image bg fachada_instituto_tarde = bg_cobrir(\"images/bg/fachada_instituto_tarde.png\")"
        },
        {
          "path": "game/data/cidade_aberta.rpy",
          "line": 10,
          "text": "{\"id\": \"cidade_instituto\", \"nome\": _(\"Instituto · entrada pública\"), \"lugar\": \"instituto\","
        },
        {
          "path": "game/data/cidade_aberta.rpy",
          "line": 12,
          "text": "\"bg\": \"fachada_instituto_tarde\", \"abre\": 1, \"acoes\": [\"visita_publica\"], \"icone\": \"observando\"},"
        },
        {
          "path": "game/data/mapa_cidade.rpy",
          "line": 135,
          "text": "\"campus\": {\"nome\": _(\"A pé pelo campus\"), \"fundo\": \"fachada_instituto_tarde\","
        }
      ],
      "evidence": [
        "docs/arte/producao-cenarios-2026-11-12/fachadas.json",
        "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
      ],
      "pending": "Confirmar continuidade dos três períodos e acessos no checkout final; fachada não concede acesso clínico. QA disponível é amostral da primeira onda.",
      "owner": "Integração ctx_025ed6959295; coordenação no aceite e nas lacunas de arte"
    },
    {
      "id": "campus-estudo",
      "file": "game/images/evolucao/campus/campus_mesa.png",
      "before": "game/images/evolucao/campus/campus_mesa.png",
      "locality": "Polo: sala de estudo térrea",
      "decision": "manter",
      "status": "parcial",
      "deliveries": [],
      "consumers": [
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 60,
          "text": "if renpy.showing(\"bg campus_sala_dia\") or renpy.showing(\"bg campus_sala_noite\"):"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 61,
          "text": "return campus_pessoa"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 104,
          "text": "store.im_local = \"campus_sala\""
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 105,
          "text": "im_mostrar_local({\"poi\": \"campus_sala\"})"
        },
        {
          "path": "game/logic/interiores_exploracao.rpy",
          "line": 18,
          "text": "if getattr(store, \"im_bloco_atual\", \"principal\") in (\"terca\", \"quinta\") and sala != \"campus_sala\":"
        },
        {
          "path": "game/logic/interiores_exploracao.rpy",
          "line": 183,
          "text": "if sala == \"campus_sala\":"
        },
        {
          "path": "game/logic/interiores_exploracao.rpy",
          "line": 189,
          "text": "presente = (store.im_local == \"campus_sala\" and store.im_semana_atual"
        },
        {
          "path": "game/logic/intermissao.rpy",
          "line": 335,
          "text": "store.im_local = \"campus_sala\""
        },
        {
          "path": "game/logic/intermissao.rpy",
          "line": 678,
          "text": "if poi[\"id\"] not in (\"campus_sala\", \"biblioteca\"):"
        },
        {
          "path": "game/logic/intermissao.rpy",
          "line": 714,
          "text": "if pid == \"campus_sala\" and getattr(store, \"im_bloco_atual\", \"principal\") in (\"terca\", \"quinta\"):"
        },
        {
          "path": "game/logic/intermissao.rpy",
          "line": 848,
          "text": "if acao == \"descansar\" and op[\"poi\"] == \"campus_sala\":"
        },
        {
          "path": "game/logic/mundo_rotina.rpy",
          "line": 32,
          "text": "if op[\"poi\"] == \"campus_sala\"}"
        },
        {
          "path": "game/logic/mundo_rotina.rpy",
          "line": 35,
          "text": "\"feita\": im_ja_feita(semana, acao, \"campus_sala\", \"campus_sala\", rota)}"
        },
        {
          "path": "game/data/campus_rotina.rpy",
          "line": 11,
          "text": "\"id\": \"campus_sala\", \"nome\": _(\"Sala de estudo da faculdade\"),"
        },
        {
          "path": "game/data/campus_rotina.rpy",
          "line": 13,
          "text": "\"bg\": \"campus_sala_dia\", \"bg_noite\": \"campus_sala_noite\","
        },
        {
          "path": "game/data/campus_rotina.rpy",
          "line": 19,
          "text": "image bg campus_sala_dia = Transform(\"images/evolucao/campus/campus_mesa.png\", xysize=(1920, 1080), fit=\"cover\")"
        },
        {
          "path": "game/data/campus_rotina.rpy",
          "line": 20,
          "text": "image bg campus_sala_noite = Transform(\"images/evolucao/campus/campus_noite_mesa.png\", xysize=(1920, 1080), fit=\"cover\")"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 177,
          "text": "\"mostra\": {\"preparar\": \"campus_sala\", \"evento\": \"cidade_oficina\", \"retorno\": \"campus_sala\", \"continuidade\": \"cidade_oficina\"},"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 178,
          "text": "\"prova\": {\"preparar\": \"campus_sala\", \"evento\": \"campus_sala\", \"retorno\": \"campus_sala\", \"continuidade\": \"campus_sala\"},"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 179,
          "text": "\"concurso_joice\": {\"preparar\": \"favor_mercado_atelie\", \"confirmar\": \"campus_sala\", \"evento\": \"favor_mercado_salao\","
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 180,
          "text": "\"relato\": \"campus_sala\", \"retorno\": \"campus_sala\", \"continuidade\": \"favor_mercado_atelie\"},"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 185,
          "text": "\"campus_avesso\": {\"preparar\": \"campus_sala\", \"evento\": \"campus_sala\", \"selecionar\": \"campus_sala\","
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 186,
          "text": "\"retorno\": \"campus_sala\", \"continuidade\": \"campus_sala\"},"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 187,
          "text": "\"foto_joice\": {\"preparar\": \"favor_orla\", \"retorno\": \"campus_sala\", \"continuidade\": \"campus_sala\"},"
        },
        {
          "path": "game/data/interiores_exploracao.rpy",
          "line": 35,
          "text": "\"campus_sala\": {"
        },
        {
          "path": "game/data/interiores_exploracao.rpy",
          "line": 70,
          "text": "\"campus_sala\": {\"mural\": (770, 300), \"bloco\": (700, 820), \"garrafa\": (1040, 700)},"
        },
        {
          "path": "game/data/joice.rpy",
          "line": 21,
          "text": "\"sub\": _(\"térreo · mesa de criação e estudo\"), \"bg\": \"campus_sala_dia\", \"bg_noite\": \"campus_sala_noite\","
        },
        {
          "path": "game/scripts/mechanics/agenda_semanal.rpy",
          "line": 154,
          "text": "scene bg campus_sala_noite"
        },
        {
          "path": "game/scripts/mechanics/mundo_rotina.rpy",
          "line": 9,
          "text": "$ im_mostrar_local({\"poi\": \"campus_sala\"})"
        },
        {
          "path": "game/scripts/mechanics/mundo_rotina.rpy",
          "line": 27,
          "text": "$ config.show(campus_cid + \" \" + campus_attr, at_list=[campus_pessoa], tag=campus_cid)"
        },
        {
          "path": "game/scripts/mechanics/mundo_rotina.rpy",
          "line": 39,
          "text": "$ im_mostrar_local({\"poi\": \"campus_sala\"})"
        },
        {
          "path": "game/scripts/mechanics/mundo_rotina.rpy",
          "line": 100,
          "text": "if im_local == \"campus_sala\":"
        },
        {
          "path": "game/scripts/mechanics/universidade.rpy",
          "line": 3,
          "text": "show developer_quality positive at campus_pessoa"
        },
        {
          "path": "game/ui/styles/sprite_transforms.rpy",
          "line": 47,
          "text": "transform campus_pessoa:"
        }
      ],
      "evidence": [
        "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
      ],
      "pending": "Notebook e sprites no piso têm ajuste/amostra anterior; não há pose sentada/máscara completa entregue. Revalidar objetos pessoais vs pintados, contatos com mesa, todas as composições e J5_campus em fonte maior.",
      "owner": "Integração ctx_025ed6959295; coordenação no aceite e nas lacunas de arte"
    },
    {
      "id": "central-legado",
      "file": "game/images/_deprecated/bg/central_atendimento_tarde.png",
      "before": "game/images/_deprecated/bg/central_atendimento_tarde.png",
      "locality": "Acervo: central de atendimento antiga",
      "decision": "legado",
      "status": "legado triado",
      "deliveries": [],
      "consumers": [],
      "evidence": [
        "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
      ],
      "pending": "Sem consumidor exato encontrado; não renomear para Compasso nem apagar por inferência.",
      "owner": "Coordenação: manter acervo"
    },
    {
      "id": "cinema-foyer",
      "file": "game/images/favores/bg/cine_foyer_tarde.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/foyer-atelie-pontes-originais/cine_foyer_tarde.png",
      "locality": "Cineclube: foyer/bilheteria",
      "decision": "refinar",
      "status": "parcial",
      "deliveries": [
        "game/images/favores/bg/cine_foyer_tarde.png",
        "game/images/favores/bg/cine_foyer_noite.png"
      ],
      "consumers": [
        {
          "path": "game/logic/favores_mundo.rpy",
          "line": 290,
          "text": "\"favor_cine_foyer\": ["
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 10,
          "text": "image bg favor_cine_foyer = bg_cobrir(\"images/favores/bg/cine_foyer_tarde.png\")"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 55,
          "text": "image bg favor_cine_foyer_noite = bg_cobrir(\"images/favores/bg/cine_foyer_noite.png\")"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 116,
          "text": "\"favor_cine_foyer\": {\"nome\": _(\"Cineclube · foyer\"), \"lugar\": \"cineclube\","
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 157,
          "text": "\"favor_mercado_salao\": \"favor_mercado_salao\", \"favor_cine_foyer\": \"favor_cine_foyer\","
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 183,
          "text": "\"cineclube\": {\"preparar\": \"favor_cine_foyer\", \"evento\": \"favor_cine_sala\", \"retorno\": \"favor_cine_foyer\", \"continuidade\": \"favor_cine_cabine\"},"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 245,
          "text": "\"favor_cine_foyer\": [(\"favor_cine_sala\", (770, 230, 420, 370), _(\"Sala de projeção\"))],"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 246,
          "text": "\"favor_cine_sala\": [(\"favor_cine_foyer\", _FAV_ATALHO_A, _(\"Foyer\")),"
        }
      ],
      "evidence": [
        "docs/arte/producao-cenarios-2026-11-12/auditoria-restantes.md",
        "docs/arte/producao-cenarios-2026-11-12/foyer-atelie-pontes.json"
      ],
      "pending": "Foyer diurno refinado e noite real entregues; cartaz contextual e envelope no balcão ainda exigem camada/apoio. Celina por presença, porta e teclado, crop e fonte maior pendentes com ctx_23a0fb0ed56e/integrador.",
      "owner": "Camadas ctx_23a0fb0ed56e; integração/QA ctx_025ed6959295; coordenação no aceite"
    },
    {
      "id": "mercado-atelie",
      "file": "game/images/favores/bg/mercado_atelie_tarde.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/foyer-atelie-pontes-originais/mercado_atelie_tarde.png",
      "locality": "Mercado das Oficinas: ateliê",
      "decision": "refinar",
      "status": "parcial",
      "deliveries": [
        "game/images/favores/bg/mercado_atelie_tarde.png",
        "game/images/favores/bg/mercado_atelie_noite.png"
      ],
      "consumers": [
        {
          "path": "game/logic/favores_mundo.rpy",
          "line": 275,
          "text": "\"favor_mercado_atelie\": ["
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 17,
          "text": "image bg favor_mercado_atelie = bg_cobrir(\"images/favores/bg/mercado_atelie_tarde.png\")"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 62,
          "text": "image bg favor_mercado_atelie_noite = bg_cobrir(\"images/favores/bg/mercado_atelie_noite.png\")"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 112,
          "text": "\"favor_mercado_atelie\": {\"nome\": _(\"Mercado das Oficinas · ateliê\"), \"lugar\": \"mercado\","
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 156,
          "text": "\"favor_cafe_esquina\": \"cafe_esquina_tarde\", \"favor_mercado_atelie\": \"favor_mercado_atelie\","
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 179,
          "text": "\"concurso_joice\": {\"preparar\": \"favor_mercado_atelie\", \"confirmar\": \"campus_sala\", \"evento\": \"favor_mercado_salao\","
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 180,
          "text": "\"relato\": \"campus_sala\", \"retorno\": \"campus_sala\", \"continuidade\": \"favor_mercado_atelie\"},"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 249,
          "text": "\"favor_mercado_atelie\": [(\"favor_mercado_salao\", _FAV_ATALHO_A, _(\"Salão da mostra\"))],"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 250,
          "text": "\"favor_mercado_salao\": [(\"favor_mercado_atelie\", _FAV_ATALHO_A, _(\"Ateliê\"))],"
        }
      ],
      "evidence": [
        "docs/arte/producao-cenarios-2026-11-12/auditoria-restantes.md",
        "docs/arte/producao-cenarios-2026-11-12/foyer-atelie-pontes.json"
      ],
      "pending": "Ateliê diurno refinado e noite real entregues; peça/cadeira/retalho/carretel dependem do estado e de apoio/oclusão. Espelho não cria reflexos dinâmicos; J3 permanece no salão, outra sala. Camadas em implementação e QA pendente.",
      "owner": "Camadas ctx_23a0fb0ed56e; integração/QA ctx_025ed6959295; coordenação no aceite"
    },
    {
      "id": "pontes-fazer",
      "file": "game/images/favores/bg/pontes_sala_fazer.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/foyer-atelie-pontes-originais/pontes_sala_fazer.png",
      "locality": "Centro Pontes: sala de fazer",
      "decision": "refinar",
      "status": "parcial",
      "deliveries": [
        "game/images/favores/bg/pontes_sala_fazer.png",
        "game/images/favores/bg/pontes_sala_fazer_noite.png"
      ],
      "consumers": [
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 22,
          "text": "image bg favor_pontes_sala_fazer = bg_cobrir(\"images/favores/bg/pontes_sala_fazer.png\")"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 66,
          "text": "image bg favor_pontes_sala_fazer_noite = bg_cobrir(\"images/favores/bg/pontes_sala_fazer_noite.png\")"
        },
        {
          "path": "game/data/favores_mundo.rpy",
          "line": 163,
          "text": "\"favor_pontes_fazer\": \"favor_pontes_sala_fazer\","
        }
      ],
      "evidence": [
        "docs/arte/producao-cenarios-2026-11-12/auditoria-restantes.md",
        "docs/arte/producao-cenarios-2026-11-12/foyer-atelie-pontes.json"
      ],
      "pending": "Pontes dia refinado e noite real entregues; bancada/varal livres não representam caderno concluído. Materiais condicionais, ferramenta, reserva/chave e presença de Aline continuam com camadas em implementação; montagem sentada exige pose/oclusão e QA.",
      "owner": "Camadas ctx_23a0fb0ed56e; integração/QA ctx_025ed6959295; coordenação no aceite"
    },
    {
      "id": "praia-proposta",
      "file": "game/images/favores/bg/orla_tarde.png",
      "before": "game/images/favores/bg/orla_tarde.png",
      "locality": "Orla: areia como sublocal",
      "decision": "substituir",
      "status": "parcial",
      "deliveries": [
        "game/images/evolucao/cidade/praia_areia_tarde.png",
        "game/images/evolucao/cidade/praia_areia_manha.png",
        "game/images/evolucao/cidade/praia_areia_noite.png",
        "game/images/bg/aterro_parque_dia.png",
        "game/images/bg/aterro_parque_tarde.png",
        "game/images/bg/aterro_parque_noite.png"
      ],
      "consumers": [
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 65,
          "text": "if poi[\"id\"] not in (\"praia_areia\", \"biblioteca\", \"laboratorio\") or poi[\"estado\"] != \"aberto\":"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 68,
          "text": "if poi[\"id\"] == \"praia_areia\" and not 6 <= h < 20:"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 113,
          "text": "if local == \"praia_areia\":"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 114,
          "text": "return \"images/evolucao/cidade/praia_areia_%s.png\" % periodo"
        },
        {
          "path": "game/logic/mundo_rotina.rpy",
          "line": 10,
          "text": "limite = {\"biblioteca\": 1200, \"praia_areia\": 1200, \"laboratorio\": 1080}.get(pid)"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 30,
          "text": "{\"id\": \"praia_areia\", \"nome\": _(\"Orla · acesso à areia\"), \"lugar\": \"orla\","
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 32,
          "text": "\"bg\": \"praia_areia_tarde\", \"icone\": \"observando\", \"acoes\": [\"praia_curta\", \"praia_descanso\"]},"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 44,
          "text": "renpy.image(\"bg praia_areia_\" + _cn_luz,"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 45,
          "text": "Transform(\"images/evolucao/cidade/praia_areia_%s.png\" % _cn_luz, xysize=(1920, 1080), fit=\"cover\"))"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 66,
          "text": "image bg aterro_parque_dia = bg_cobrir(\"images/bg/aterro_parque_dia.png\")"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 67,
          "text": "image bg aterro_parque_tarde = bg_cobrir(\"images/bg/aterro_parque_tarde.png\")"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 68,
          "text": "image bg aterro_parque_noite = bg_cobrir(\"images/bg/aterro_parque_noite.png\")"
        },
        {
          "path": "game/data/intermissoes_corporativo.rpy",
          "line": 48,
          "text": "\"bg\": \"aterro_parque_dia\","
        }
      ],
      "evidence": [
        "docs/arte/producao-cenarios-2026-11-12/aterro-parque.json",
        "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md",
        "docs/arte/producao-cenarios-2026-11-12/manifesto-ambientes.json"
      ],
      "pending": "Areia da orla mantém visita opcional da primeira onda. Novo Aterro é outra localidade: faixa de areia estreita com mureta, sem bola/atores ou partida detalhada. Altinha exige máscara/escala/poses ou relato; não cria passeio Joice nem interação automaticamente.",
      "owner": "Camadas ctx_23a0fb0ed56e; integração/QA ctx_025ed6959295; coordenação no aceite"
    },
    {
      "id": "laboratorio-proposto",
      "file": "game/images/evolucao/campus/campus_mesa.png",
      "before": "game/images/evolucao/campus/campus_mesa.png",
      "locality": "Polo: laboratório didático",
      "decision": "substituir",
      "status": "parcial",
      "deliveries": [
        "game/images/evolucao/campus/laboratorio_noite.png",
        "game/images/evolucao/campus/laboratorio_dia.png"
      ],
      "consumers": [
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 90,
          "text": "label cenario_laboratorio_rever:"
        },
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 91,
          "text": "$ cenario_exibir(\"laboratorio\")"
        },
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 92,
          "text": "call cenario_laboratorio_amostra from _cenario_lab_rever"
        },
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 96,
          "text": "label cenario_laboratorio_amostra:"
        },
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 105,
          "text": "$ laboratorio_observado = True"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 4,
          "text": "default laboratorio_observado = False"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 65,
          "text": "if poi[\"id\"] not in (\"praia_areia\", \"biblioteca\", \"laboratorio\") or poi[\"estado\"] != \"aberto\":"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 70,
          "text": "elif poi[\"id\"] == \"laboratorio\" and not 6 <= h < 18:"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 95,
          "text": "if acao == \"laboratorio_rever\" and termino > 1080:"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 116,
          "text": "pasta = \"campus\" if local in (\"biblioteca\", \"laboratorio\") else \"interiores\""
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 182,
          "text": "if store.laboratorio_observado:"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 183,
          "text": "docs.append({\"id\": \"laboratorio_comparacao\", \"titulo\": _(\"Comparação na bancada didática\"),"
        },
        {
          "path": "game/logic/mundo_rotina.rpy",
          "line": 10,
          "text": "limite = {\"biblioteca\": 1200, \"praia_areia\": 1200, \"laboratorio\": 1080}.get(pid)"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 18,
          "text": "\"laboratorio_rever\": {\"min\": 15, \"energia\": 0, \"nome\": _(\"Rever a amostra da bancada\"), \"recompensa\": _(\"Sem presença ou nota de aula\")},"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 23,
          "text": "MAPA_ICONE_ACAO[_cn_acao] = \"estudando\" if _cn_acao.startswith((\"biblioteca\", \"laboratorio\")) else \"observando\""
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 33,
          "text": "{\"id\": \"laboratorio\", \"nome\": _(\"Laboratório didático\"), \"lugar\": \"predio_projeto\","
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 35,
          "text": "\"bg\": \"laboratorio_dia\", \"bg_noite\": \"laboratorio_noite\", \"icone\": \"estudando\","
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 36,
          "text": "\"acoes\": [\"laboratorio_rever\"]},"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 38,
          "text": "for _cn_local in (\"biblioteca\", \"laboratorio\", \"saude_recepcao\", \"saude_atendimento\"):"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 40,
          "text": "_cn_pasta = \"campus\" if _cn_local in (\"biblioteca\", \"laboratorio\") else \"interiores\""
        },
        {
          "path": "game/scripts/mechanics/mundo_rotina.rpy",
          "line": 7,
          "text": "$ cenario_exibir(\"laboratorio\")"
        },
        {
          "path": "game/scripts/mechanics/mundo_rotina.rpy",
          "line": 8,
          "text": "call cenario_laboratorio_amostra from _cenario_lab_aula"
        }
      ],
      "evidence": [
        "docs/arte/producao-cenarios-2026-11-12/manifesto-ambientes.json",
        "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
      ],
      "pending": "Aula alternativa/revisão integradas; telas de exercício/aplicação devem seguir estado real, sem certificar produto; QA final e combinações de atores não cobertos integralmente.",
      "owner": "Integração ctx_025ed6959295; coordenação no aceite e nas lacunas de arte"
    },
    {
      "id": "biblioteca-proposta",
      "file": "game/images/evolucao/campus/campus_mesa.png",
      "before": "game/images/evolucao/campus/campus_mesa.png",
      "locality": "Polo: biblioteca de consulta",
      "decision": "substituir",
      "status": "parcial",
      "deliveries": [
        "game/images/evolucao/campus/biblioteca_dia.png",
        "game/images/evolucao/campus/biblioteca_noite.png"
      ],
      "consumers": [
        {
          "path": "game/story/favores/02_prova.rpy",
          "line": 56,
          "text": "if biblioteca_nota:"
        },
        {
          "path": "game/story/favores/02_prova.rpy",
          "line": 57,
          "text": "favor_helena \"Sua nota da biblioteca separa fonte, interpretação e pergunta. Pode ajudar a reler meus comentários; a nota da prova continua dependendo das respostas que você entregou.\""
        },
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 28,
          "text": "text _(\"Térreo: estudo e biblioteca. Equipe Saúde: 3º piso; o térreo conta como piso 1.\") style \"nb_texto\" size 26"
        },
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 39,
          "text": "label cenario_biblioteca_ler:"
        },
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 45,
          "text": "label cenario_biblioteca_consultar:"
        },
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 49,
          "text": "\"Guardar a nota no notebook\" if not biblioteca_nota:"
        },
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 50,
          "text": "$ biblioteca_nota = _(\"Fonte: três pessoas pediram ajuda para encontrar a sala.\\nInterpretação: talvez a sinalização esteja confusa.\\nPergunta: em qual ponto elas pararam?\\nA hipótese ainda precisa ser conferida.\")"
        },
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 51,
          "text": "\"Comparar e conservar minha primeira nota\" if biblioteca_nota:"
        },
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 59,
          "text": "label cenario_biblioteca_revisitar:"
        },
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 63,
          "text": "$ biblioteca_nota = _(\"Fonte: três pessoas pediram ajuda para encontrar a sala.\\nInterpretação: talvez a sinalização esteja confusa.\\nPergunta: em qual ponto elas pararam?\\nReleitura: perguntar também o que elas esperavam encontrar naquele ponto.\\nA hipótese ainda precisa ser conferida.\")"
        },
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 70,
          "text": "label cenario_biblioteca_companhia:"
        },
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 74,
          "text": "$ biblioteca_convite = None"
        },
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 75,
          "text": "$ biblioteca_companhia_vista = True"
        },
        {
          "path": "game/story/rota_startup/st_16_codificacao.rpy",
          "line": 57,
          "text": "\"Aproveito para reescrever a tela de gastos com uma biblioteca nova de animações.\":"
        },
        {
          "path": "game/story/rota_startup/st_16_codificacao.rpy",
          "line": 60,
          "text": "st_mobile \"Mano, eu amo biblioteca nova. Mas olha o tamanho disso.\""
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 3,
          "text": "default biblioteca_nota = \"\""
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 5,
          "text": "default biblioteca_convite = None"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 6,
          "text": "default biblioteca_companhia_vista = False"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 65,
          "text": "if poi[\"id\"] not in (\"praia_areia\", \"biblioteca\", \"laboratorio\") or poi[\"estado\"] != \"aberto\":"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 72,
          "text": "elif poi[\"id\"] == \"biblioteca\" and not 6 <= h < 20:"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 77,
          "text": "if acao == \"biblioteca_consultar\" and store.biblioteca_nota:"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 79,
          "text": "if acao == \"biblioteca_revisitar\" and not store.biblioteca_nota:"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 81,
          "text": "if acao == \"biblioteca_companhia\":"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 82,
          "text": "convite = store.biblioteca_convite"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 93,
          "text": "if acao.startswith(\"biblioteca_\") and termino > 1200:"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 94,
          "text": "return _(\"A biblioteca fecha às 20 h\")"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 116,
          "text": "pasta = \"campus\" if local in (\"biblioteca\", \"laboratorio\") else \"interiores\""
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 166,
          "text": "\"biblioteca_ler\": _(\"Biblioteca · 15 min de leitura livre · retorno ao campus\"),"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 167,
          "text": "\"biblioteca_companhia\": _(\"Biblioteca · 30 min de leitura em companhia · retorno ao campus\"),"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 178,
          "text": "if store.biblioteca_nota:"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 179,
          "text": "docs.append({\"id\": \"biblioteca_fonte\", \"titulo\": _(\"Fonte / interpretação / pergunta\"),"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 181,
          "text": "\"corpo\": store.biblioteca_nota})"
        },
        {
          "path": "game/logic/intermissao.rpy",
          "line": 678,
          "text": "if poi[\"id\"] not in (\"campus_sala\", \"biblioteca\"):"
        },
        {
          "path": "game/logic/mundo_rotina.rpy",
          "line": 10,
          "text": "limite = {\"biblioteca\": 1200, \"praia_areia\": 1200, \"laboratorio\": 1080}.get(pid)"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 12,
          "text": "\"biblioteca_ler\": {\"min\": 15, \"energia\": 0, \"nome\": _(\"Leitura livre · 15 min\"), \"recompensa\": _(\"Tempo para ler\")},"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 13,
          "text": "\"biblioteca_consultar\": {\"min\": 30, \"energia\": -1, \"nome\": _(\"Consultar fonte e hipótese\"), \"recompensa\": _(\"Nota opcional no notebook\")},"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 14,
          "text": "\"biblioteca_revisitar\": {\"min\": 15, \"energia\": 0, \"nome\": _(\"Reler minha nota · 15 min\"), \"recompensa\": _(\"Comparar ou conservar a primeira versão\")},"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 15,
          "text": "\"biblioteca_companhia\": {\"min\": 30, \"energia\": 0, \"nome\": _(\"Companhia silenciosa · 30 min combinados\"), \"recompensa\": _(\"Encontro sem exercício ou prêmio\")},"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 23,
          "text": "MAPA_ICONE_ACAO[_cn_acao] = \"estudando\" if _cn_acao.startswith((\"biblioteca\", \"laboratorio\")) else \"observando\""
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 26,
          "text": "{\"id\": \"biblioteca\", \"nome\": _(\"Biblioteca · consulta\"), \"lugar\": \"predio_projeto\","
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 28,
          "text": "\"bg\": \"biblioteca_dia\", \"bg_noite\": \"biblioteca_noite\", \"icone\": \"estudando\","
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 29,
          "text": "\"acoes\": [\"biblioteca_ler\", \"biblioteca_consultar\", \"biblioteca_revisitar\", \"biblioteca_companhia\"]},"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 38,
          "text": "for _cn_local in (\"biblioteca\", \"laboratorio\", \"saude_recepcao\", \"saude_atendimento\"):"
        },
        {
          "path": "game/data/cenarios_novos.rpy",
          "line": 40,
          "text": "_cn_pasta = \"campus\" if _cn_local in (\"biblioteca\", \"laboratorio\") else \"interiores\""
        },
        {
          "path": "game/scripts/mechanics/conquistas_consulta.rpy",
          "line": 47,
          "text": "$ secoes = conquistas_biblioteca()"
        },
        {
          "path": "game/scripts/mechanics/hud_faixa.rpy",
          "line": 322,
          "text": "def conquistas_biblioteca():"
        },
        {
          "path": "game/scripts/mechanics/mundo_rotina.rpy",
          "line": 17,
          "text": "\"Usar a biblioteca · os mesmos 45 min\" if im_semana_atual >= 2:"
        },
        {
          "path": "game/scripts/mechanics/mundo_rotina.rpy",
          "line": 18,
          "text": "$ cenario_exibir(\"biblioteca\")"
        },
        {
          "path": "game/scripts/mechanics/mundo_rotina.rpy",
          "line": 23,
          "text": "if biblioteca_companhia_vista:"
        },
        {
          "path": "game/scripts/mechanics/mundo_rotina.rpy",
          "line": 42,
          "text": "\"Combinar leitura silenciosa na biblioteca na próxima semana · 30 min no tempo livre\":"
        },
        {
          "path": "game/scripts/mechanics/mundo_rotina.rpy",
          "line": 43,
          "text": "$ biblioteca_convite = (current_route(), im_semana_atual + 1, \"principal\")"
        },
        {
          "path": "game/scripts/mechanics/mundo_rotina.rpy",
          "line": 44,
          "text": "\"{i}Vocês combinam se encontrar na biblioteca no bloco de tempo livre da próxima semana. A visita continua opcional e aparece com duração de trinta minutos.{/i}\""
        }
      ],
      "evidence": [
        "docs/arte/producao-cenarios-2026-11-12/manifesto-ambientes.json",
        "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
      ],
      "pending": "Consulta/revisita/convite integrados em recorte; companhia é narrada sem pose sentada nova. Pendentes QA final de objetos, fonte maior e slots avançados fora do recorte.",
      "owner": "Integração ctx_025ed6959295; coordenação no aceite e nas lacunas de arte"
    },
    {
      "id": "casarao-fachada-proposta",
      "file": "game/images/mapa/lugares/casarao.png",
      "before": "game/images/mapa/lugares/casarao.png",
      "locality": "Casarão: fachada e acesso",
      "decision": "substituir",
      "status": "parcial",
      "deliveries": [
        "game/images/bg/casarao_exterior_manha.png",
        "game/images/bg/casarao_exterior_tarde.png",
        "game/images/bg/casarao_exterior_noite.png"
      ],
      "consumers": [
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 2,
          "text": "$ renpy.dynamic(\"cn_fachada\", \"cn_chave\", \"cn_nome\")"
        },
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 3,
          "text": "$ cn_fachada = cenario_fachada(lugar)"
        },
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 5,
          "text": "if cn_fachada and (forcar or cn_chave not in cenarios_fachadas_vistas):"
        },
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 6,
          "text": "if not renpy.loadable(cn_fachada):"
        },
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 7,
          "text": "$ renpy.error(\"Fachada ainda não entregue: \" + cn_fachada)"
        },
        {
          "path": "game/story/interiores/cenarios_novos.rpy",
          "line": 8,
          "text": "scene expression cenario_cobrir(cn_fachada)"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 147,
          "text": "\"torre_vertice\": \"torre_vertice_exterior\", \"casarao\": \"casarao_exterior\"}.get(lugar)"
        }
      ],
      "evidence": [
        "docs/arte/producao-cenarios-2026-11-12/fachadas.json",
        "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
      ],
      "pending": "Fachada 3períodos entregue e chamada; manter custo único/acesso correto, revalidar continuidade com escada/interior após novos cafés e reuniões.",
      "owner": "Integração ctx_025ed6959295; coordenação no aceite e nas lacunas de arte"
    },
    {
      "id": "onibus-ancora",
      "file": "game/images/bg/transicao_onibus.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-transicoes/transicao_onibus.png",
      "locality": "Ônibus: viagem urbana",
      "decision": "refinar",
      "status": "parcial",
      "deliveries": [
        "game/images/bg/transicao_onibus.png",
        "game/images/bg/transicao_onibus_dia.png",
        "game/images/bg/transicao_onibus_noite.png"
      ],
      "consumers": [
        {
          "path": "game/story/rota_corporativo/co_01_chegada.rpy",
          "line": 16,
          "text": "scene expression cenario_cobrir(cenario_transicao(\"elevador\", 530, 540))"
        },
        {
          "path": "game/story/rota_startup/st_01_chegada.rpy",
          "line": 14,
          "text": "scene expression cenario_cobrir(cenario_transicao(\"escada\", 540, 545))"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 127,
          "text": "def cenario_transicao(meio, inicio, fim, origem=None, destino=None):"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 139,
          "text": "if meio in (\"onibus\", \"escada\"):"
        },
        {
          "path": "game/logic/cenarios_novos.rpy",
          "line": 143,
          "text": "return \"images/bg/transicao_%s%s.png\" % (meio, sufixo)"
        },
        {
          "path": "game/logic/intermissao.rpy",
          "line": 452,
          "text": "r[\"minutos\"], r[\"meio\"] = im_trajeto_lugares(lo, ld) or (40, \"onibus\")"
        },
        {
          "path": "game/logic/intermissao.rpy",
          "line": 495,
          "text": "info[\"imagem\"] = cenario_transicao(\"elevador\", info[\"hora_ini\"], info[\"hora_fim\"])"
        },
        {
          "path": "game/logic/intermissao.rpy",
          "line": 507,
          "text": "minutos, meio = im_trajeto_lugares(lo, MAPA_CASA) or (40, \"onibus\")"
        },
        {
          "path": "game/logic/intermissao.rpy",
          "line": 526,
          "text": "imagem = cenario_transicao(t[\"meio\"], ini, fim, t[\"de\"], t[\"para\"])"
        },
        {
          "path": "game/data/mapa_cidade.rpy",
          "line": 28,
          "text": "\"pasta_transicoes\": \"images/bg/transicao_\","
        },
        {
          "path": "game/data/mapa_cidade.rpy",
          "line": 96,
          "text": "(\"laranjeiras\", \"botafogo\"): (15, \"onibus\"),"
        },
        {
          "path": "game/data/mapa_cidade.rpy",
          "line": 97,
          "text": "(\"laranjeiras\", \"aterro\"): (15, \"onibus\"),"
        },
        {
          "path": "game/data/mapa_cidade.rpy",
          "line": 100,
          "text": "(\"laranjeiras\", \"cidade_universitaria\"): (40, \"onibus\"),"
        },
        {
          "path": "game/data/mapa_cidade.rpy",
          "line": 101,
          "text": "(\"laranjeiras\", \"caju\"): (35, \"onibus\"),"
        },
        {
          "path": "game/data/mapa_cidade.rpy",
          "line": 105,
          "text": "(\"botafogo\", \"cidade_universitaria\"): (30, \"onibus\"),"
        },
        {
          "path": "game/data/mapa_cidade.rpy",
          "line": 106,
          "text": "(\"botafogo\", \"caju\"): (40, \"onibus\"),"
        },
        {
          "path": "game/data/mapa_cidade.rpy",
          "line": 108,
          "text": "(\"aterro\", \"cais_mare\"): (20, \"onibus\"),"
        },
        {
          "path": "game/data/mapa_cidade.rpy",
          "line": 109,
          "text": "(\"aterro\", \"cidade_universitaria\"): (35, \"onibus\"),"
        },
        {
          "path": "game/data/mapa_cidade.rpy",
          "line": 110,
          "text": "(\"aterro\", \"caju\"): (30, \"onibus\"),"
        },
        {
          "path": "game/data/mapa_cidade.rpy",
          "line": 112,
          "text": "(\"centro\", \"cidade_universitaria\"): (30, \"onibus\"),"
        },
        {
          "path": "game/data/mapa_cidade.rpy",
          "line": 113,
          "text": "(\"centro\", \"caju\"): (20, \"onibus\"),"
        },
        {
          "path": "game/data/mapa_cidade.rpy",
          "line": 114,
          "text": "(\"cais_mare\", \"cidade_universitaria\"): (25, \"onibus\"),"
        },
        {
          "path": "game/data/mapa_cidade.rpy",
          "line": 115,
          "text": "(\"cais_mare\", \"caju\"): (15, \"onibus\"),"
        },
        {
          "path": "game/data/mapa_cidade.rpy",
          "line": 116,
          "text": "(\"cidade_universitaria\", \"caju\"): (20, \"onibus\"),"
        },
        {
          "path": "game/data/mapa_cidade.rpy",
          "line": 129,
          "text": "\"onibus\": {\"nome\": _(\"Ônibus\"), \"fundo\": \"transito_tarde\","
        },
        {
          "path": "game/scripts/mechanics/mapa_screen.rpy",
          "line": 263,
          "text": "m, meio = im_trajeto_lugares(lugar_voce, lid) or (40, \"onibus\")"
        },
        {
          "path": "game/scripts/mechanics/mapa_screen.rpy",
          "line": 340,
          "text": "def im_transicao_fundo(desl):"
        },
        {
          "path": "game/scripts/mechanics/mapa_screen.rpy",
          "line": 825,
          "text": "add im_transicao_fundo(desl) at im_zoom_lento(desl[\"duracao\"])"
        }
      ],
      "evidence": [
        "docs/arte/producao-cenarios-2026-11-12/transicoes.json",
        "docs/arte/producao-cenarios-2026-11-12/integracao-runtime.md"
      ],
      "pending": "Âncora e variantes entregues, duas amostras root aprovadas no lote transições; rever crop/chegada e teste relógio real: captura19h antiga não prova avanço20min. Luminárias entre variantes não são igualdade pixel a pixel. Feedback posterior: O letreiro do ônibus está ilegível. Identificar o enquadramento/consumidor exato e revisar legibilidade do letreiro; não presumir revisão de todas as variantes já entregue.",
      "owner": "ctx_9a56a628d0ef; integrador valida a próxima entrega antes de novo aceite",
      "feedbackStatus": "Em revisão por feedback do usuário · não aprovado"
    }
  ],
  "userFeedback": [
    {
      "id": "republica-cozinha",
      "fichas": [
        "cozinha-republica"
      ],
      "pattern": "cozinha",
      "issue": "A cozinha da República ainda parece vazia.",
      "owner": "ctx_5f233e1f0587",
      "next": "Rever sinais de uso e composição; conservar identidade da mesma residência e estados de objetos.",
      "status": "Em revisão por feedback do usuário · não aprovado",
      "delivery": "Próxima revisão ainda sem entrega confirmada",
      "qa": "Revalidar após qualquer substituição; QA anterior não aprova versão futura"
    },
    {
      "id": "copa-polo",
      "fichas": [
        "cafe-compartilhado"
      ],
      "pattern": "empresa_cafe",
      "issue": "A copa empresa_cafe tem dois micro-ondas, quadro vazio e falta de xícaras.",
      "owner": "ctx_5f233e1f0587",
      "next": "Rever equipamentos, quadro e xícaras; comparar com a versão entregue e validar apoios/estados.",
      "status": "Em revisão por feedback do usuário · não aprovado",
      "delivery": "Próxima revisão ainda sem entrega confirmada",
      "qa": "Revalidar após qualquer substituição; QA anterior não aprova versão futura"
    },
    {
      "id": "festa",
      "fichas": [
        "festa-ativa",
        "escritorio-compartilhado"
      ],
      "pattern": "escritorio_.*festa",
      "issue": "A festa está sem pessoas e sem conteúdo nas telas.",
      "owner": "ctx_c50e343fe49c",
      "next": "Rever presença e conteúdo de telas por evento, preservando personagens e continuidade com CGs.",
      "status": "Em revisão por feedback do usuário · não aprovado",
      "delivery": "Próxima revisão ainda sem entrega confirmada",
      "qa": "Revalidar após qualquer substituição; QA anterior não aprova versão futura"
    },
    {
      "id": "coworking",
      "fichas": [
        "coworking-telas"
      ],
      "pattern": "startup_coworking",
      "issue": "As telas do coworking estão vazias.",
      "owner": "ctx_9a56a628d0ef",
      "next": "Rever conteúdo visível nas telas por etapa; consulta em UI não encerra este feedback espacial.",
      "status": "Em revisão por feedback do usuário · não aprovado",
      "delivery": "Próxima revisão ainda sem entrega confirmada",
      "qa": "Revalidar após qualquer substituição; QA anterior não aprova versão futura"
    },
    {
      "id": "onibus-letreiro",
      "fichas": [
        "onibus-ancora",
        "transito-ativo"
      ],
      "pattern": "transicao_onibus|/transito_",
      "issue": "O letreiro do ônibus está ilegível.",
      "owner": "ctx_9a56a628d0ef",
      "next": "Identificar o enquadramento/consumidor exato e revisar legibilidade do letreiro; não presumir revisão de todas as variantes já entregue.",
      "status": "Em revisão por feedback do usuário · não aprovado",
      "delivery": "Próxima revisão ainda sem entrega confirmada",
      "qa": "Revalidar após qualquer substituição; QA anterior não aprova versão futura"
    },
    {
      "id": "cinema-publico",
      "fichas": [
        "cinema-aceso",
        "cinema-escuro"
      ],
      "pattern": "cine_sala_",
      "issue": "O cinema precisa de variante com público.",
      "owner": "ctx_c50e343fe49c",
      "next": "Produzir/revisar variante de público coerente com o estado da sessão; não fixar presença em todos os usos.",
      "status": "Em revisão por feedback do usuário · não aprovado",
      "delivery": "Próxima revisão ainda sem entrega confirmada",
      "qa": "Revalidar após qualquer substituição; QA anterior não aprova versão futura"
    }
  ],
  "continuityRevisions": [
    {
      "id": "s4-vida",
      "path": "game/images/cgs/s4.png",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/cgs-escritorios-originais/s4-antes-continuidade-vida.png",
      "sha256": "dccebd1e050ffbdbbae7b96419cbbf140b5b3c84c5afe3d0045f02c78dc54fbe",
      "status": "Transição final vida11 aprovada1/2 no hash registrado; demais limites globais preservados"
    },
    {
      "id": "j2_cafe-vida",
      "path": "game/images/cgs/j2_cafe.png",
      "sha256": "290728e20a0c2c1bed0406b4f73075467319b3ec3cdc417fbcf7804c04b7f0ec",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/cgs-cafe-continuidade-vida-originais/j2_cafe.png",
      "status": "QA vida12 aprovado: 4 casos/12 asserções no conjunto dia/noite normal/ampliada e retorno",
      "runtimeStatus": "QA vida12 aprovado: 4 casos/12 asserções no conjunto dia/noite normal/ampliada e retorno",
      "runtimeLimit": "Diálogo ampliado cobre mãos e parte da mesa; rosto/reflexo/atendente livres. Sem aprovação de áudio final/web/campanha inteira.",
      "runtimeCapture": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida12-cafe_cg_False.png"
    },
    {
      "id": "j2_cafe_noite-vida",
      "path": "game/images/cgs/j2_cafe_noite.png",
      "sha256": "f17595742558286619adf234e8fbc048447f7732c4b5917b1caded8e33d994b0",
      "before": "docs/arte/producao-cenarios-2026-11-12/_deprecated/cgs-cafe-continuidade-vida-originais/j2_cafe_noite.png",
      "status": "QA vida12 aprovado: 4 casos/12 asserções no conjunto dia/noite normal/ampliada e retorno",
      "runtimeStatus": "QA vida12 aprovado: 4 casos/12 asserções no conjunto dia/noite normal/ampliada e retorno",
      "runtimeLimit": "Diálogo ampliado cobre mãos e parte da mesa; rosto/reflexo/atendente livres. Sem aprovação de áudio final/web/campanha inteira.",
      "runtimeCapture": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida12-cafe_cg_True.png"
    }
  ],
  "qaCurrentVida9_11": {
    "scope": "Rodada parcial SDK15h44–15h59, ANGLE2 Windows; áudio dummy, não campanha inteira nem web. Conferência documental posterior, sem executar SDK.",
    "snapshot": "docs/arte/producao-cenarios-2026-11-12/snapshot-qa-vida4.json",
    "png_snapshot_count": 731,
    "png_matching": 728,
    "different": [
      "game/images/cgs/j2_cafe.png",
      "game/images/cgs/j2_cafe_noite.png",
      "game/images/cgs/s4.png"
    ],
    "s4_final_sha256": "dccebd1e050ffbdbbae7b96419cbbf140b5b3c84c5afe3d0045f02c78dc54fbe",
    "results": {
      "servicos_celina": [
        35,
        39
      ],
      "localidades_3rotas": [
        25,
        68
      ],
      "novos_ambientes": [
        15,
        39
      ],
      "cinema": [
        39,
        87
      ],
      "conteudos": [
        9,
        28
      ],
      "visuais": [
        13,
        38
      ],
      "salas_capturas": 78,
      "coworking": [
        12,
        24
      ],
      "save_cg_rollback": [
        1,
        5
      ],
      "s4_transicao": [
        1,
        2
      ]
    },
    "captures": [
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida10-tela_demonstracao_tarde.png",
        "sha256": "fa3c4ab24194de6053173734c1d1d69a0f0090bc159064517403a945c3d47e48"
      },
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida10-tela_kanban_manha.png",
        "sha256": "2c41213d9d9ea6ee60553670283c9279219d679d37e7d74bd4b9a2a91f6b8667"
      },
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida11-festa_antes_s4.png",
        "sha256": "f3ddc246def17595685600a0faf180bf9f7b21ae2b26003a82ae42e634c2322f"
      },
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida11-festa_depois_s4.png",
        "sha256": "d0eae74d970aef26afacaff7882984c2111572652acfddfe06bf1550335c3918"
      },
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida11-festa_s4.png",
        "sha256": "c444bc246ee34ce78828c566ba67c523983b7084dccb0fed340ba4ac0fb3e582"
      },
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida9-celina_preparo_acolher.png",
        "sha256": "f3cf5b145000d631252f70b3db73a2258572a0b0b56f38c60284a55e6c94b50b"
      },
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida9-celina_preparo_conferir.png",
        "sha256": "4ae87116a40fb541a57a21abd0a4a28f734f21eb9ca593021c9b0be200670549"
      },
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida9-celina_preparo_explicar.png",
        "sha256": "24c18af3fa208d170b2c42b31417e11bd3e7e192e84734ca6fd366231161c82c"
      },
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida9-celina_save_restaurado.png",
        "sha256": "4ae87116a40fb541a57a21abd0a4a28f734f21eb9ca593021c9b0be200670549"
      },
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida9-celina_sessao_acolher.png",
        "sha256": "7e1111a21ce231ef464777e4516afa4142616bb96fcf4bbf786569689214cde0"
      },
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida9-celina_sessao_conferir.png",
        "sha256": "d5da6796b03b1b1877955995dd676162a920b2397a29dde57a2154447961281a"
      },
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida9-celina_sessao_explicar.png",
        "sha256": "b1021b2bb418dbbd1f84104929c2fc3968b98a3fdff3dbecc50e3d81abeb3071"
      },
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida9-central_atendimento_manha_material.png",
        "sha256": "ba27a3ec25e44a7c4823a69c856172cc8841442bfe2111b957724f177f45e8aa"
      },
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida9-farol_amostra_atual.png",
        "sha256": "bf671038ad0ee086381f65fa59b8db7dc91c4e4ce25b9e2ddb632eede15c2d88"
      },
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida9-favor_pontes_sala_janela_conteudo.png",
        "sha256": "a809168e8bf8620c6c16f10f23e1394833f84984416861a4fab95d762672fadc"
      },
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida9-favor_praca_feira_ocupada_conteudo.png",
        "sha256": "a07d67b61ad9f0c15e7c3cbadc9da238afc666fb522be2ffd6fbf04e4cb4fea0"
      },
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida9-laboratorio_dia_ativo_material.png",
        "sha256": "cfe9636bca613789fbb377d672625f60f7d6fdac062f4f0144e2eb9dee89fe31"
      },
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida9-laboratorio_noite_ativo_material.png",
        "sha256": "b40e330c702be4f1abb8dac1f29e14c0cd5f79d5a0fda80855934683d2afdb83"
      },
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida9-servico_bandejao_universitario_tarde_ocupado.png",
        "sha256": "23da41dad016331131e68475026147560dfa0961ab3d2a4634dcc3c313ba6dc0"
      },
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida9-servico_favor_academia_recepcao_tarde.png",
        "sha256": "3bc4681ce50ccb8468bb1b4d3e579cb0b1472eec16897a48f592561d3a47f648"
      },
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida9-servico_favor_galeria_balcao.png",
        "sha256": "e04056ecf6a526d78a105e4d34d4e6ec6e97336dd11b1fcfda5465ff9df15dce"
      },
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida9-servico_refeitorio_torre_noite_ocupado.png",
        "sha256": "ca0f2b62ea15fb1cf25b8da8362a47477dc0bcec1ecdbc073da320fcbb5b3e31"
      }
    ],
    "pending": [
      "J2/J2noite: arquivos mudaram, entrega e QA de continuidade não reconciliados nesta rodada",
      "mostra_auditorio: variante mesa/cartões/persiana em produção",
      "áudio final",
      "freeze, determinismo documental e commit pelo coordenador"
    ]
  },
  "qaCurrentVida12": {
    "status": "QA localizado aprovado, não campanha completa",
    "cases": 4,
    "assertions": 12,
    "lint": "16:21:13 limpo",
    "scope": "J2 dia/noite × diálogo normal/ampliado, entrada e retorno ao fundo; Windows/ANGLE2, áudio dummy",
    "snapshot": "docs/arte/producao-cenarios-2026-11-12/snapshot-qa-cafe-final.json",
    "files": [
      {
        "sha256": "290728e20a0c2c1bed0406b4f73075467319b3ec3cdc417fbcf7804c04b7f0ec",
        "path": "game/images/cgs/j2_cafe.png"
      },
      {
        "sha256": "f17595742558286619adf234e8fbc048447f7732c4b5917b1caded8e33d994b0",
        "path": "game/images/cgs/j2_cafe_noite.png"
      },
      {
        "sha256": "b5bbb571ce36e16435d5523fbc908dc7eba163c3eb6aa588da847e1769b16fae",
        "path": "game/images/bg/cafe_esquina_chuva.png"
      },
      {
        "sha256": "7218183d56e7c3fab069710dfc35a60dbe09f1cc5af8c7547374f23f9bf3da88",
        "path": "game/images/bg/cafe_esquina_chuva_noite.png"
      }
    ],
    "captures": [
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida12-cafe_cg_False.png",
        "sha256": "c188222053165aab984ed99d9cfbdba037cc0922b463860258bbf757f586b5ab",
        "visually_reviewed": true
      },
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida12-cafe_cg_False_maior.png",
        "sha256": "0b38eaed8ed2f11adff5651d11e234ba07925f71d878a7160244f38b9bece1b7",
        "visually_reviewed": true
      },
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida12-cafe_cg_True.png",
        "sha256": "537d8045652e8903ca4b4cc0bdf6676f1d03d5e5332d73ed35dc7659ab4aa7ee",
        "visually_reviewed": true
      },
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida12-cafe_cg_True_maior.png",
        "sha256": "9911653515d6f41a475087d1beec0a8f7a1e083c85ef36c91c6a070d970b7099",
        "visually_reviewed": true
      }
    ],
    "limits": "Diálogo ampliado cobre mãos e parte da mesa; rosto/reflexo/atendente livres. Sem aprovação de áudio final/web/campanha inteira."
  },
  "qaCurrentVida14": {
    "status": "QA localizado concluído",
    "scope": "informacoes_cenarios vida14, 41 casos/99 asserções; seis combinações mostra ordem/formato × texto normal/ampliado, entrada/continuidade/saída/save/load/rollback",
    "lint": "16:29:38 limpo; 6114 falas/366 menus/493 imagens/129 screens",
    "asset": "game/images/bg/mostra_auditorio.png",
    "sha256": "6f90a326a163d7268297fd1f67e3cde88788cbd1bd147fdfddd9383eaf3fc784",
    "captures": [
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida14-mostra_antes_2.png",
        "sha256": "c5e1e79b85be8012421cb08af339811a8893bfb4a27ee1f2fb97a4ae70beae8a",
        "visually_reviewed": true
      },
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida14-mostra_continuidade_2_maior.png",
        "sha256": "c0bfc2e0cee60eb13b87bb65f26913ce6f2265946a5448b3e7772d11ff9e9591",
        "visually_reviewed": true
      },
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida14-mostra_depois_1_maior.png",
        "sha256": "b862efafdf26e91b972a7e2c2a3ed11128d079fd004e614b682e0364f86f3a5b",
        "visually_reviewed": true
      },
      {
        "path": "docs/arte/producao-cenarios-2026-11-12/evidencias-runtime-localidades/vida14-mostra_leitura_0_maior.png",
        "sha256": "01ecd328007b72dffcde973a985480cbd07e6ffe3eefb6e3e052fd1701892efb",
        "visually_reviewed": true
      }
    ],
    "assets_verified_count": 77,
    "limits": "Quatro capturas selecionadas inspecionadas; não toda captura nem campanha inteira/web. Áudio dummy. Cartões resumidos pequenos; leitura ampliada complementa. Sem prometer resultado da devolução."
  },
  "reconciliationFinal": {
    "gallery_replaced_versions": 27,
    "evidence": "docs/arte/producao-cenarios-2026-11-12/matriz-67-familias-atual.json",
    "note": "Versões supersedidas preservadas; duas copas e novo almoço reconciliados. P1 sonoros técnicos fechados, sem audição artística. Commit pendente."
  },
  "qaFinalSixPoints": {
    "evidence": "docs/arte/producao-cenarios-2026-11-12/qa-seis-pontos-espaciais.md",
    "cases": 18,
    "assertions": 42,
    "lunch_repeat": [
      2,
      6
    ],
    "captures": 26,
    "lint": "17:30 limpo",
    "audio_review": "docs/arte/producao-cenarios-2026-11-12/revisao-final-audio-cenarios.md",
    "limits": "Diurno/localizado; arte estática; sem campanha inteira/web/audição artística; commit coordenador pendente"
  }
};
