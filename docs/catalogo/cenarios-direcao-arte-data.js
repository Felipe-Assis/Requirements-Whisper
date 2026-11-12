/* Dados editoriais locais. Referências não são versões futuras produzidas. */
window.RW_BG_REVIEW = {
  "date": "2026-11-11",
  "scope": "Documento de planejamento; nenhuma arte gerada ou runtime alterado.",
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
      "status": "Ativo · rastreio estático",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente",
        "tela",
        "compartilhado"
      ],
      "fileLabel": "Arquivo atual · não substituído",
      "problems": [
        "Mesa da Saúde no 3º andar do prédio da equipe e baia corporativa no 12º andar da Torre Vértice apontam para escritorio_interior_tarde.",
        "Computadores repetem gráficos genéricos; a sala não identifica por si só ByeByeFumo ou SGC."
      ],
      "proposals": [
        "Decidir qual contexto preserva esta geometria e qual recebe família própria; separar aliases por rota somente após essa decisão.",
        "Trabalhar vidro, metal, laminado, carpete e luz de cada lugar; definir conteúdo das telas por cena."
      ],
      "preserve": [
        "Circulação, pontos de apoio e zonas de sprites até a aprovação de uma geometria substituta.",
        "Coerência entre manhã, tarde, noite, vazio e festa onde houver uso."
      ],
      "screen": [
        "Saúde: artefatos ByeByeFumo/requisitos/testes conforme etapa. Corporativo: SGC/chamado/fila/auditoria, sem inventar resultado.",
        "Luz emitida localizada e proporcional à luz ambiente; não usar um monitor como banho azul geral."
      ],
      "runtime": "intermissoes_saude.rpy:20–21 e intermissoes_corporativo.rpy:24–26 compartilham o alias e o caminho. O seletor de período pode trocar manhã/tarde/noite.",
      "dependencies": "Risco alto: fundos de festa também compartilhados; conferir S1/S4 e C1/C2/C3 somente se a sala que representam mudar. Não alterar custos ou sequência narrativa.",
      "id": "escritorio-compartilhado",
      "title": "Saúde e Compasso: mesmo interior, dois prédios",
      "path": "game/images/bg/escritorio_interior_tarde.png",
      "reference": "game/images/bg/transicao_elevador.png",
      "summary": "A diferença de identidade começa no uso do mesmo arquivo pela Mesa da equipe e pela Baia do Compasso. Não se resolve com recoloração."
    },
    {
      "priority": "P0",
      "status": "Ativo · rastreio estático",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente",
        "compartilhado"
      ],
      "fileLabel": "Arquivo atual · não substituído",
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
      "runtime": "scene_2_escritorio e co_01_chegada chamam empresa_exterior_manha; saída corporativa usa empresa_exterior_noite. Evidência no rastreio técnico.",
      "dependencies": "Separar identidade da fachada e interior na mesma decisão. A referência ao lado orienta acesso e planos; não é proposta de transformar torre em campus.",
      "id": "fachada-compartilhada",
      "title": "Fachadas Saúde e Corporativo: chegada incompatível com o mapa",
      "path": "game/images/bg/empresa_exterior_manha.png",
      "reference": "game/images/bg/transicao_campus.png",
      "summary": "Os ícones do mapa são distintos, mas a chegada narrativa aos dois prédios mostra a mesma fachada baixa."
    },
    {
      "priority": "P0",
      "status": "Ativo · rastreio estático",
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
      "runtime": "escritorio_medica usa esta base atual com crop/escala, sem matriz de cor. O rastreio registra múltiplos usos do ambulatório.",
      "dependencies": "Risco alto: nova recepção não pode remapear silenciosamente apresentação S6 e materiais exploráveis. Revisar sprites, hotspots e CG junto de qualquer mudança estrutural.",
      "id": "saude-validacao",
      "title": "Saúde: preservar a oficina, separar recepção e atendimento",
      "path": "game/images/evolucao/interiores/saude_consultorio_dia.png",
      "reference": "game/images/favores/bg/academia_recepcao_manha.png",
      "summary": "A base clara atual tem duas mesas úteis ao trabalho de equipe. Recepção e atendimento exigem funções próprias, não uma troca automática de toda a rota."
    },
    {
      "priority": "P1",
      "status": "Ativo · rastreio estático",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente"
      ],
      "fileLabel": "Arquivo atual · não substituído",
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
      "runtime": "favor_republica_cozinha é ativo no jantar; noite deriva da mesma base com matriz, conforme rastreio técnico.",
      "dependencies": "Risco alto: mesa extensível aberta bloqueia a passagem no roteiro. Não preencher esse corredor com novos móveis nem antecipar comida disponível.",
      "id": "cozinha-republica",
      "title": "República: cozinha habitada e passagem utilizável",
      "path": "game/images/favores/bg/republica_cozinha_tarde.png",
      "reference": "game/images/favores/bg/galeria_corredor_tarde.png",
      "summary": "A cozinha tem fontes de luz plausíveis, porém materiais e sinais de uso compartilhado ainda são pouco distintos."
    },
    {
      "priority": "P2",
      "status": "Declarado · uso de cada estado a validar",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente",
        "tela"
      ],
      "fileLabel": "Arquivo atual · não substituído",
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
      "runtime": "Alias favor_cine_sala_acesa declarado; o seletor de sala usa a versão escura. Declaração não prova todos os estados alcançáveis.",
      "dependencies": "Risco alto na troca entre preparação, sessão e fim. Roda de relatos pede organização de uso própria, não só escurecer plateia.",
      "id": "cinema-aceso",
      "title": "Cineclube: entrada e preparação com luz de sala",
      "path": "game/images/favores/bg/cine_sala_acesa.png",
      "reference": "game/images/bg/transicao_elevador.png",
      "summary": "A sala tem materiais e fileiras plausíveis; falta diferenciar melhor preparação, exibição e conversa."
    },
    {
      "priority": "P2",
      "status": "Ativo · rastreio estático",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente",
        "tela"
      ],
      "fileLabel": "Arquivo atual · não substituído",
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
      "runtime": "favor_cine_sala e favor_cine_cabine apontam atualmente à base escura por seletor; isso não cria uma cabine desenhada distinta.",
      "dependencies": "Conferir o ramo roda, o momento antes de apagar a luz e o retorno ao foyer; não alterar roteiro para encaixar variante.",
      "id": "cinema-escuro",
      "title": "Cineclube: tela preta não basta para encenar projeção",
      "path": "game/images/favores/bg/cine_sala_escura.png",
      "reference": "game/images/favores/bg/cine_sala_acesa.png",
      "summary": "Este arquivo existente deve ser comparado por estado de uso, não tratado como uma versão final nova da sala acesa."
    },
    {
      "priority": "P3",
      "status": "Legado · sem referência estática encontrada",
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
      "runtime": "Sem referência estática ao caminho/stem encontrada fora de nomes diferentes. Saúde e Corporativo usam escritorio_interior_festa.",
      "dependencies": "A ausência de uso estático não autoriza apagar o arquivo. Atualizar somente destinos ativos após a separação de prédios.",
      "id": "festa-legado",
      "title": "Escritório de festa citado: arquivo legado",
      "path": "game/images/bg/escritorio_festa.png",
      "activePath": "game/images/bg/escritorio_interior_festa.png",
      "reference": "game/images/bg/startup_coworking_tarde.png",
      "summary": "Serve ao diagnóstico de acabamento; regenerá-lo não corrigiria a festa que o roteiro atual chama."
    },
    {
      "priority": "P3",
      "status": "Legado · sem referência estática encontrada",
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
      "runtime": "Sem referência estática encontrada. backgrounds.rpy usa transito_manha, transito_tarde e transito_noite, arquivos diferentes.",
      "dependencies": "Conferir corte de ônibus/destino nas variantes efetivas. Locais abertos que herdaram trânsito precisam avaliação de identidade própria.",
      "id": "transito-legado",
      "title": "Trânsito dia citado: legado separado das variantes ativas",
      "path": "game/images/bg/transito_dia.png",
      "activePath": "game/images/bg/transito_manha.png",
      "reference": "game/images/bg/transicao_calcada.png",
      "summary": "O ônibus esmaecido pertence ao acervo; as transições atuais usam manhã, tarde e noite em outros PNGs."
    },
    {
      "priority": "P0",
      "status": "Ativo · rastreio estático",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente",
        "tela",
        "compartilhado"
      ],
      "fileLabel": "Arquivo atual · não substituído",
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
      "runtime": "scene_15_aniversario_surpresa:73 e co_14_comemoracao:51 usam o mesmo alias/PNG ativo, conforme auditoria técnica.",
      "dependencies": "Comparar S4 e C2 à base da rota quando a sala mudar. Tratar personagens nomeados por suas referências, não como figurantes fixos do fundo.",
      "id": "festa-ativa",
      "title": "Festa ativa: mesma base nas duas rotas",
      "path": "game/images/bg/escritorio_interior_festa.png",
      "reference": "game/images/bg/startup_coworking_tarde.png",
      "summary": "Esta é a festa chamada pelos roteiros, com acabamento mais definido que o legado citado. A prioridade é decidir a que prédio pertence."
    },
    {
      "priority": "P2",
      "status": "Ativo · rastreio estático",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente"
      ],
      "fileLabel": "Arquivo atual · não substituído",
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
      "runtime": "backgrounds.rpy:34–36 declara transito_manha/tarde/noite. O arquivo mostrado é a manhã ativa, não uma revisão produzida agora.",
      "dependencies": "Risco médio de câmera/crop; risco de local cresce se transição for usada como destino permanente. As quatro boas transições não precisam ser refeitas por esse problema.",
      "id": "transito-ativo",
      "title": "Trânsito ativo: horário e lugar de destino",
      "path": "game/images/bg/transito_manha.png",
      "reference": "game/images/bg/transicao_calcada.png",
      "summary": "Manhã, tarde e noite são arquivos diferentes do legado transito_dia. O plano precisa resolver tanto horário quanto adequação do lugar."
    },
    {
      "priority": "P2",
      "status": "Ativo · rastreio estático",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente",
        "tela"
      ],
      "fileLabel": "Arquivo atual · não substituído",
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
      "runtime": "Família coworking manhã/tarde/noite ativa na Startup. O rastreio liga reunião/quadros e lançamento a artefatos existentes.",
      "dependencies": "U1/U5 dependem desta arquitetura. Uma troca de conteúdo em tela não exige reencenar as CGs.",
      "id": "coworking-telas",
      "title": "GranaGo: preservar o coworking, corrigir o conteúdo",
      "path": "game/images/bg/startup_coworking_tarde.png",
      "reference": "game/images/bg/transicao_elevador.png",
      "summary": "Arquitetura, profundidade e materiais são referência boa escolhida pelo usuário. As telas pedem uma intervenção localizada e orientada pela etapa."
    },
    {
      "priority": "P2",
      "status": "Ativo · rastreio estático",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente",
        "tela",
        "compartilhado"
      ],
      "fileLabel": "Arquivo atual · não substituído",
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
      "runtime": "st_05_entrevista:9 chama sala_reunioes_tarde; U2 pertence a essa família. Reuniões também são reutilizadas em outros contextos.",
      "dependencies": "Se mudar arquitetura usada na entrevista, comparar U2. Não migrá-la para outra sala apenas por semelhança do tema.",
      "id": "reuniao-compartilhada",
      "title": "Sala de reunião: conteúdo e identidade por contexto",
      "path": "game/images/bg/sala_reunioes_tarde.png",
      "reference": "game/images/bg/startup_coworking_tarde.png",
      "summary": "Sala compartilhada tem usos legítimos diferentes. O contexto Startup não significa que U2 ocorre automaticamente na sala de vidro."
    },
    {
      "priority": "P2",
      "status": "Ativo · rastreio estático",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente",
        "compartilhado"
      ],
      "fileLabel": "Arquivo atual · não substituído",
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
      "runtime": "Saúde/Startup/Corporativo, café público e mesa de Joice reutilizam empresa_cafe_tarde/manhã. favor_cafe_esquina aponta para essa família.",
      "dependencies": "J2_cafe só deve acompanhar mudança do endereço que a cena representa. Não propagar decoração nova a todos os aliases.",
      "id": "cafe-compartilhado",
      "title": "Cafés: mesmo PNG, endereços diferentes",
      "path": "game/images/bg/empresa_cafe_tarde.png",
      "reference": "game/images/favores/bg/galeria_corredor_tarde.png",
      "summary": "O arquivo parece uma copa e é reutilizado em vários prédios e no café da esquina. Isso é um limite de identidade dos lugares, não defeito exclusivo de J2_cafe."
    },
    {
      "priority": "P2",
      "status": "Ativo · rastreio estático",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente"
      ],
      "fileLabel": "Arquivo atual · não substituído",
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
      "runtime": "fachada_instituto_tarde é declarada e usada em entrada pública/saída de entrevista. cidade_instituto é acesso público sem permissão clínica.",
      "dependencies": "Risco médio nos acessos. Manhã/noite continuam propostas, sem imagem produzida neste documento.",
      "id": "instituto-fachada",
      "title": "Instituto: fachada existente e horários futuros",
      "path": "game/images/bg/fachada_instituto_tarde.png",
      "reference": "game/images/bg/transicao_campus.png",
      "summary": "Entrada, paisagismo, vidro e figuras dão escala institucional. Só a variante tarde está declarada nesta família."
    },
    {
      "priority": "P2",
      "status": "Ativo · rastreio estático",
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
      "runtime": "campus_sala no térreo de predio_projeto usa campus_mesa.png/campus_noite_mesa.png; campus_aula e campus_grupo já existem.",
      "dependencies": "Risco alto: exploração distingue itens pessoais dos pintados. J5_campus depende desta sala; não migrar o brinde para biblioteca por renomeação.",
      "id": "campus-estudo",
      "title": "Faculdade: sala de estudo atual com função própria",
      "path": "game/images/evolucao/campus/campus_mesa.png",
      "reference": "game/images/bg/transicao_campus.png",
      "summary": "Mesa, quadro, livros, mochila e jardim já formam uma sala de estudo reconhecível. Ela não é uma biblioteca ou laboratório ainda ausente."
    },
    {
      "priority": "P3",
      "status": "Acervo · sem referência estática encontrada",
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
      "runtime": "Auditoria técnica classifica central_atendimento_manha.png e central_atendimento_tarde.png como sem referência estática encontrada.",
      "dependencies": "Não tratar a sugestão visual P1 do parecer amostral como fila de produção ativa após o rastreio técnico. Não renomear automaticamente a baia Compasso para esta sala.",
      "id": "central-legado",
      "title": "Central de atendimento citada na amostra: acervo",
      "path": "game/images/bg/central_atendimento_tarde.png",
      "reference": "game/images/bg/transicao_elevador.png",
      "summary": "Baias, equipe e headsets são funcionais, mas este PNG não foi encontrado nos usos atuais. Sua crítica não deve virar alteração da base corporativa ativa."
    },
    {
      "priority": "P2",
      "status": "Ativo · rastreio estático",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente"
      ],
      "fileLabel": "Arquivo atual · não substituído",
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
      "runtime": "favor_cine_foyer participa de preparar/retorno do favor e acesso à sala; noite usa matriz sobre a base tarde.",
      "dependencies": "Risco alto na porta real da sala; atalhos de navegação não são portas pintadas a reposicionar. Preservar espaço de Celina e do diálogo.",
      "id": "cinema-foyer",
      "title": "Cineclube: bilheteria, cartaz e estado de acolhimento",
      "path": "game/images/favores/bg/cine_foyer_tarde.png",
      "reference": "game/images/favores/bg/galeria_corredor_tarde.png",
      "summary": "Granilite, vidro canelado e madeira já distinguem o foyer. Bilheteria fechada e moldura vazia precisam corresponder ao momento, não ser preenchidas genericamente."
    },
    {
      "priority": "P2",
      "status": "Ativo · rastreio estático",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente"
      ],
      "fileLabel": "Arquivo atual · não substituído",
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
      "runtime": "favor_mercado_atelie aparece em preparar/continuidade do concurso; variante noite deriva da mesma base.",
      "dependencies": "Risco alto nos apoios e continuidade com J3/mostra. Não redesenhar o manequim para representar resultado do concurso.",
      "id": "mercado-atelie",
      "title": "Mercado: ateliê com materiais e peça em estado correto",
      "path": "game/images/favores/bg/mercado_atelie_tarde.png",
      "reference": "game/images/favores/bg/galeria_corredor_tarde.png",
      "summary": "Estrutura verde, araras, espelho e relação com o salão já dão identidade própria; o refinamento pode ser localizado."
    },
    {
      "priority": "P2",
      "status": "Ativo · rastreio estático",
      "intervention": "Intervenção média",
      "kinds": [
        "ambiente"
      ],
      "fileLabel": "Arquivo atual · não substituído",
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
      "runtime": "favor_pontes_sala_fazer é espaço de sessão acompanhada/reservada no voluntariado; chave tem retirada e devolução presenciais.",
      "dependencies": "Risco alto para apoios, ferramenta e percurso da porta. Acrescentar arte não concede acesso ou conclui tarefa.",
      "id": "pontes-fazer",
      "title": "Pontes: sala de fazer durante a sessão",
      "path": "game/images/favores/bg/pontes_sala_fazer.png",
      "reference": "game/images/favores/bg/academia_recepcao_manha.png",
      "summary": "Turquesa, cerâmica, teto e bancada dão identidade. A sala precisa revelar atividade quando ocupada sem perder estado vazio."
    },
    {
      "priority": "P3",
      "status": "Proposta · arte ainda não produzida",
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
      "runtime": "Lugar orla e fundos manhã/tarde existem; noite é matriz. Corporativo semana5 menciona altinha na areia; Joice semana7 continua na praça.",
      "dependencies": "Novo sublocal, navegação, custo e presença só após decisão narrativa. A imagem atual e a referência ao lado não são um antes/depois.",
      "id": "praia-proposta",
      "title": "Proposta: praia na areia, preservando a orla atual",
      "path": "game/images/favores/bg/orla_tarde.png",
      "reference": "game/images/bg/transicao_calcada.png",
      "summary": "A orla existente mostra mureta, banco e baía. O ponto de vista com areia seria um novo sublocal deliberado."
    },
    {
      "priority": "P3",
      "status": "Proposta · arte ainda não produzida",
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
      "runtime": "Nenhum alias ou PNG de laboratório encontrado; referências a biblioteca de software não são evidência de local físico.",
      "dependencies": "A expansão deve ligar exercício a projeto sem alterar automaticamente os eventos atuais ou suas recompensas.",
      "id": "laboratorio-proposto",
      "title": "Proposta: laboratório de informática universitário",
      "path": "game/images/evolucao/campus/campus_mesa.png",
      "reference": "game/images/bg/transicao_campus.png",
      "summary": "Não foi encontrado alias/PNG próprio de laboratório. A expansão precisa de uma aula ou atividade escolhida, antes da imagem."
    },
    {
      "priority": "P3",
      "status": "Proposta · arte ainda não produzida",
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
      "runtime": "favores_mundo.rpy:84–85 registra Biblioteca das Palmeiras fora; histórias02/08 usam a sala atual.",
      "dependencies": "Definir conexão/retorno e materiais consultáveis antes da produção. A galeria à direita orienta planos/luz, não o programa de biblioteca.",
      "id": "biblioteca-proposta",
      "title": "Proposta: biblioteca e estudo em grupo com usos distintos",
      "path": "game/images/evolucao/campus/campus_mesa.png",
      "reference": "game/images/favores/bg/galeria_corredor_tarde.png",
      "summary": "Biblioteca das Palmeiras ficou fora da produção atual. Não é um cenário perdido a restaurar."
    },
    {
      "priority": "P3",
      "status": "Proposta · arte ainda não produzida",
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
      "runtime": "Sprite casarao e interiores existem; nova fachada continua expansão, sem destino novo ou acesso concedido neste documento.",
      "dependencies": "Coordenação de mapa, entrada, variante e custo de deslocamento. Nenhuma referência à direita representa fachada produzida.",
      "id": "casarao-fachada-proposta",
      "title": "Proposta: fachada do casarão GranaGo e variantes externas",
      "path": "game/images/mapa/lugares/casarao.png",
      "reference": "game/images/bg/transicao_escada.png",
      "summary": "O casarão tem sprite, coworking em três horários, escada e terraço. Não há fachada narrativa própria declarada."
    },
    {
      "id": "onibus-ancora",
      "title": "Ônibus: auditar o desenho antes de derivar horários",
      "priority": "P1",
      "status": "Candidato a nova base · decisão pendente",
      "intervention": "Revisão de âncora antes das variantes",
      "kinds": [
        "ambiente"
      ],
      "fileLabel": "Imagem atual de viagem · aprovação de desenho pendente",
      "path": "game/images/bg/transicao_onibus.png",
      "reference": "game/images/bg/transicao_elevador.png",
      "summary": "Reaproveitar a câmera interna e a função de viagem não significa aprovar os pixels atuais. A âncora pode precisar de novo desenho, além das futuras variantes.",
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
      "runtime": "transicao_onibus.png já está no sistema/pacote auditado. Presença do arquivo e hash não são aprovação artística. São 2 caminhos novos de variantes; eventual substituição da base atual é orçamento condicional separado.",
      "dependencies": "A conta de 17/27 caminhos novos não inclui automaticamente redesenhar os 9 arquivos existentes. Câmera/função podem ser preservadas mesmo quando o desenho é substituído; variantes aguardam âncora aprovada."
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
      "sha256": "5acfd65bf3e7745e3ec2b8a101cfaa38eda2b51f8bc1cddc3e6d1cfc0afcd7b5"
    },
    "game/images/bg/escritorio_interior_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "fcbec3927ff2a5e8f77afa61910414a64d415a7e2c2bfd48a5dfe22049930e45"
    },
    "game/images/bg/empresa_exterior_manha.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "7424bfa7c2910096680c45087eff75b64d8238998045d05f34068968c95d6ad3"
    },
    "game/images/evolucao/interiores/saude_consultorio_dia.png": {
      "width": 1672,
      "height": 941,
      "sha256": "6b7ad2081c28f9728c77963541c195e82fafe8cbd2301e0ece7bd786e9c6e425"
    },
    "game/images/favores/bg/republica_cozinha_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "7ed6a3837acf5178615c4c0693c9ab18a1605d9de1d8b489b45c9d01c5366140"
    },
    "game/images/favores/bg/cine_sala_acesa.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "920c235dea3efcdd2ba1ea98e9b8a423310d0ca4f3019794a4e57ec8926881a0"
    },
    "game/images/favores/bg/cine_sala_escura.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "cbc0dde6e5e636e7863e0d91c35a76b9c636e5612adeafd3f32731bcd509b9f6"
    },
    "game/images/bg/escritorio_festa.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "8e7b9dbaac2db034e76bf6ed95e5009a9561b6fcc06741925b427ff6cc61f999"
    },
    "game/images/bg/escritorio_interior_festa.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "8a59463d05ba5aaa64d7dc0c64626cd411eee7483f445cb0f20e053e65259983"
    },
    "game/images/bg/transito_dia.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "9c224df48815c01dfc37fff85dd1e8debbc7c1551d89bf6fc0c88e9b4819a635"
    },
    "game/images/bg/transito_manha.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "169873ce7a7bdc8af7918f6fba285399365adea114e1be0ae8c242245f308c22"
    },
    "game/images/bg/sala_reunioes_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "2f39a20062285a8840a2569811a6385a07e615ed5589c88eeba112778012b505"
    },
    "game/images/bg/empresa_cafe_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "57e6a14c4fba47435bde23deb1137a0695eaa4eb3d6b1a532ce468bc54761556"
    },
    "game/images/bg/fachada_instituto_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "90472f245374fa66f08c66191403eca905584d6e8dcde1086bc83c784ab2303b"
    },
    "game/images/evolucao/campus/campus_mesa.png": {
      "width": 1672,
      "height": 941,
      "sha256": "a7b67b597395edecf0678c8be2fa7e8e7c5515a2d8e8042c297c1d722d27cd25"
    },
    "game/images/bg/central_atendimento_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "6d4fdbbf3130931786ab9da7afebc16b7fdc2df149c60d1f02432aeccbe191f5"
    },
    "game/images/favores/bg/cine_foyer_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "e74c7542d143c33c15f463808b43c2764745634911ff8be718df55e62d5b4ca1"
    },
    "game/images/favores/bg/mercado_atelie_tarde.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "681b8241f49f56cc64e9d3134f694599e74df9030fd2a79666413d73ef35f164"
    },
    "game/images/favores/bg/pontes_sala_fazer.png": {
      "width": 1536,
      "height": 1024,
      "sha256": "ab69a0d443b52d33a1d9c2d8d88b921155ec93503812b743a66d90f16b83ea52"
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
      "sha256": "1867ca98b46a9a1512d7b3512ddf3b82432b9aed6538a7bffc33b3ec6a1dc6a8"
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
    }
  }
};
