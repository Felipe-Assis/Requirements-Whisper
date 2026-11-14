# Inventário de áudio — lugares, HUD, mapa, objetos e favores

> Plano de produção preservado. Para os vínculos efetivos do jogo, consulte o [guia de áudio](../guia/audio.md), a [matriz atual por fundo](../guia/audio-por-fundo.csv) e `game/data/audio_local.json`. As tabelas abaixo alimentam `tools/audio/build_bindings.py` e ainda não cobrem todos os aliases de cenários atuais; não são uma lista completa dos gatilhos do runtime. Essa divergência aparece no teste de cobertura do plano, registrado no [relatório de validação](../validacao/revisao-integral-2026-11-14.md).

11/11/2026. Plano de produção ligado à [direção geral](audio-direcao.md) e ao [elenco vocal](audio-personagens.md). IDs novos são **IDs de produção propostos**, não novos defaults, canais ou eventos implementados no Ren'Py. Nenhum arquivo listado aqui ganha estado “gerado” só por ter nome e descrição.

Ferramentas: **M** = ACE-Step 1.5 2B Turbo, música instrumental; **A** = Stable Audio 3 Small-SFX, ambiente/foley/animais; **E** = editor reproduzível em Python para síntese, cortes, volume e loop, com Audacity opcional para ajustes manuais; **V** = pipeline individual de voz definido no elenco. Toda geração passa por E antes de entrar no jogo. Reutilizar a mesma família para ações equivalentes; não gerar um arquivo para cada botão ou nova imagem de iluminação.

## 1. Ambientes e música

A matriz de lugares da direção geral descreve a intenção musical. As tabelas abaixo tornam explícita a cobertura das declarações de cenário e dos destinos, inclusive quando a decisão é silêncio. Cada lugar recebe uma cama de ambiente própria; salas relacionadas podem compartilhar um motivo musical com arranjo/densidade diferentes.

| Família de produção | Música / ferramenta | Ambiente / ferramenta | Variações e regra |
| --- | --- | --- | --- |
| `menu` | Tema principal, piano elétrico e violão, 75–90 BPM; M+E | Opcional, quase silencioso; A+E | Menu, créditos e conquistas usam versões relacionadas; não fanfarra em loop. |
| `casa` | Começo curioso de manhã, variação espaçada à noite; M+E | Quarto, rua pela janela, ventilação; A+E | Manhã/tarde/noite; chuva externa em camada separada. Narrativa reflexiva pode ficar sem música. |
| `republica` | Social/doméstico, baixo e percussão leve; M+E | Cozinha, louça, água e conversa distante; A+E | Sem loop de panela batendo ou geladeira abrindo. |
| `cidade` | Exploração leve, frase musical que atravessa o mapa; M+E | Rua, vento e trânsito ao longe; A+E | Dia/noite/chuva; examinar o mapa não começa uma viagem. |
| `onibus` | Motivo de deslocamento; M+E | Motor/vibração de interior, trânsito filtrado; A+E | Entrada, movimento e chegada separados. |
| `metro` | Variação do motivo de deslocamento; M+E | Trilhos e vagão, anúncio indistinto opcional; A+E | Sem fala de estação concorrendo com texto. |
| `campus` | Curiosidade e encontro, 85–100 BPM; M+E | Árvores, passos, estudantes distantes; A+E | Praça, entrada e passeio; reduzir aves à noite. |
| `estudo` | Piano/plucks esparsos ou silêncio; M+E | Sala/biblioteca, ventilação e páginas distantes; A+E | Aula, optativa e prova têm espaço para silêncio; sem pressão de relógio. |
| `refeitorio` | Social leve; M+E | Pessoas indistintas, bandejas e talheres distantes; A+E | Diferente de copa vazia; eventos pontuais só com ação. |
| `saude_escritorio` | Assinatura ByeByeFumo, piano elétrico e pulso orgânico; M+E | Escritório, computador, sala; A+E | Reunião enxuta, trabalho focado e entrega; sem bip médico decorativo. |
| `ambulatorio` | Calmo ou silêncio de atenção; M+E | Recepção e consultório com privacidade, ventilação; A+E | Conversas de primeiro plano usam V; ambiente não explica condição de paciente. |
| `startup` | Assinatura GranaGo, síntese leve e baixo arredondado; M+E | Coworking e equipe distante; A+E | Sala de vidro abafa o exterior; entrevista menos densa que celebração. |
| `terraco` | Arranjo arejado da rota; M+E | Vento e cidade distante; A+E | Menos ruído que rua; cuidado com vento que mascara a voz. |
| `corporativo` | Assinatura Compasso, plucks e percussão regular; M+E | Central de trabalho, teclados e telefonia remota; A+E | Telefone não toca em loop constante. |
| `cab` | Versão contida da rota; M+E | Sala fechada; A+E | Silêncio antes de decisão difícil; sem suspense de perigo. |
| `arquivo` | Motivo mínimo ou silêncio; M+E | Sala quieta, ventilação; A+E | Pastas e páginas como eventos, não em cada frame. |
| `servidores` | Música opcional, drone muito discreto; M+E | Ventiladores e hum elétrico suave; A+E | Sem alarme de falha se o sistema não falhou. |
| `cafe` | Groove amistoso, 80–95 BPM; M+E | Máquina distante, xícaras e conversa baixa; A+E | Não recomeçar máquina a cada volta ao diálogo. |
| `orla_parque` | Violão/síntese arejada; M+E | Mar, folhas, vento e passos; A+E | Aterro, orla e noite têm mix próprio; um mesmo loop de trânsito não cobre tudo. |
| `joice` | Motivo caloroso de violão/piano, sem romance obrigatório; M+E | Casa e rua filtrada; A+E | Casa/dia/tarde/noite/chuva; jardim separado da mesa de criação. |
| `jardim` | Motivo Joice mínimo ou silêncio; M+E | Folhas, quintal e cidade remota; A+E | Miado do gato é evento contextual, não cama de ambiente. |
| `galeria` | Motivo criativo, contido; M+E | Sala, circulação esparsa e rua filtrada; A+E | Montagem, visita e loja podem compartilhar a cama, com densidade diferente. |
| `feira` | Social e leve; M+E | Feira ao ar livre sem palavras identificáveis; A+E | Deixar espaço nas conversas com Nair; não caixa registradora em toda troca. |
| `cineclube` | Preparação curiosa; silêncio durante projeção; M+E | Auditório, projetor e poucas cadeiras; A+E | Filme fictício não exige trilha própria no lote inicial. |
| `varal` | Improvisação leve; M+E | Chuva externa, pingos de abrigo e rua molhada; A+E | Chuva sob abrigo difere da chuva na janela do quarto. |
| `academia` | Pulso moderado, sem música alta de treino; M+E | Sala ampla e movimento remoto; A+E | Abaixar durante a conversa; nenhuma vocalização de esforço por suposição corporal. |
| `pontes` | Encontro/trabalho coletivo; M+E | Vizinhança residencial, pátio e sala de fazer; A+E | Centro ao pé do morro; não som industrial nem “perigo” para representar a comunidade. |
| `patio_animal` | Social muito leve ou silêncio; M+E | Quintal calmo; A+E | Água/patas/coleira contextuais. Não coro contínuo de cães. |

### Cobertura dos aliases de cenário declarados

As linhas desta tabela são conferidas contra as declarações `image bg` das fontes, não contra o nome de um PNG. Arquivo de arte e alias podem ter nomes históricos distintos. Um alias declarado não prova que a cena está acessível em todas as rotas.

<!-- cobertura-bg-inicio -->

| Alias declarado | Família / descrição | Ferramentas | Fonte |
| --- | --- | --- | --- |
| `bg campus_sala_dia` | `estudo` — Aula/grupo com espaço para silêncio. | M+E; A+E | [campus_rotina.rpy](../../game/data/campus_rotina.rpy) |
| `bg campus_sala_noite` | `estudo` — Aula/grupo com espaço para silêncio. | M+E; A+E | [campus_rotina.rpy](../../game/data/campus_rotina.rpy) |
| `bg central_atendimento_manha` | `corporativo` — Teclado/telefonia distante; madrugada menos densa. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg central_atendimento_noite` | `corporativo` — Teclado/telefonia distante; madrugada menos densa. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg central_atendimento_tarde` | `corporativo` — Teclado/telefonia distante; madrugada menos densa. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg cozinha_noite` | `republica` — Convívio doméstico; louça pontual, não percussão constante. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg creditos` | `menu` — Retomada do tema; sem fanfarra repetitiva. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg demo_day_auditorio` | `startup / auditório` — Apresentação ou oficina conforme cena; não projetor de filme automático. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg empresa_cafe_manha` | `cafe` — Café/copa; máquina e xícara apenas conforme ação. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg empresa_cafe_tarde` | `cafe` — Café/copa; máquina e xícara apenas conforme ação. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg empresa_exterior_manha` | `cidade + motivo da rota` — Fachada externa e trânsito remoto; noite com menor atividade. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg empresa_exterior_noite` | `cidade + motivo da rota` — Fachada externa e trânsito remoto; noite com menor atividade. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg escritorio_interior_festa` | `saude_escritorio` — Festa mais social; vazio/noturno menos denso. Sem telefones contínuos. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg escritorio_interior_manha` | `saude_escritorio` — Festa mais social; vazio/noturno menos denso. Sem telefones contínuos. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg escritorio_interior_noite` | `saude_escritorio` — Festa mais social; vazio/noturno menos denso. Sem telefones contínuos. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg escritorio_interior_tarde` | `saude_escritorio` — Festa mais social; vazio/noturno menos denso. Sem telefones contínuos. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg escritorio_interior_vazio` | `saude_escritorio` — Festa mais social; vazio/noturno menos denso. Sem telefones contínuos. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg escritorio_medica` | `ambulatorio` — Consultório; sem alarmes clínicos decorativos. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg fachada_instituto_tarde` | `campus` — Entrada externa, árvores e passos. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg joice_casa_chuva` | `joice` — Chuva externa separada quando presente; mesma assinatura da personagem. | M+E; A+E | [joice.rpy](../../game/data/joice.rpy) |
| `bg joice_casa_dia` | `joice` — Chuva externa separada quando presente; mesma assinatura da personagem. | M+E; A+E | [joice.rpy](../../game/data/joice.rpy) |
| `bg joice_casa_noite` | `joice` — Chuva externa separada quando presente; mesma assinatura da personagem. | M+E; A+E | [joice.rpy](../../game/data/joice.rpy) |
| `bg joice_casa_tarde` | `joice` — Chuva externa separada quando presente; mesma assinatura da personagem. | M+E; A+E | [joice.rpy](../../game/data/joice.rpy) |
| `bg quarto_manha` | `casa` — Rua pela janela; noite menos densa, sem alarme de leitura. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg quarto_noite` | `casa` — Rua pela janela; noite menos densa, sem alarme de leitura. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg refeitorio_tarde` | `refeitorio` — Conversa distante e bandejas, sem palavras identificáveis. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg sala_arquivo_tarde` | `arquivo` — Silêncio ou motivo mínimo; papéis pontuais. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg sala_reunioes_manha` | `motivo da rota em reunião` — ByeByeFumo, GranaGo ou CAB/Compasso conforme cena, sem impor uma rota pelo alias. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg sala_reunioes_tarde` | `motivo da rota em reunião` — ByeByeFumo, GranaGo ou CAB/Compasso conforme cena, sem impor uma rota pelo alias. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg sala_servidores` | `servidores` — Hum/ventilação suaves; sem falha inexistente. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg saude_consultorio_noite` | `ambulatorio` — Consultório; sem alarmes clínicos decorativos. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg startup_coworking_manha` | `startup` — Coworking ou sala de vidro com exterior abafado conforme alias. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg startup_coworking_noite` | `startup` — Coworking ou sala de vidro com exterior abafado conforme alias. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg startup_coworking_tarde` | `startup` — Coworking ou sala de vidro com exterior abafado conforme alias. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg startup_sala_vidro_dia` | `startup` — Coworking ou sala de vidro com exterior abafado conforme alias. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg startup_sala_vidro_noite` | `startup` — Coworking ou sala de vidro com exterior abafado conforme alias. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg startup_terraco_noite` | `terraco` — Vento moderado e cidade ao fundo. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg tela_conquistas` | `menu` — Retomada do tema; sem fanfarra repetitiva. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg transito_manha` | `cidade + meio confirmado` — Selecionar ônibus/metrô/a pé pelo trajeto, não pelo fundo compartilhado. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg transito_noite` | `cidade + meio confirmado` — Selecionar ônibus/metrô/a pé pelo trajeto, não pelo fundo compartilhado. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |
| `bg transito_tarde` | `cidade + meio confirmado` — Selecionar ônibus/metrô/a pé pelo trajeto, não pelo fundo compartilhado. | M+E; A+E | [backgrounds.rpy](../../game/data/backgrounds.rpy) |

<!-- cobertura-bg-fim -->

Atualização durante a produção: `game/data/favores_mundo.rpy` acrescentou os 24 aliases abaixo. São agora 65 declarações de cenário nas fontes inspecionadas. Música pode compartilhar o motivo da família; ambientes internos distintos têm tomadas próprias.

| Alias declarado | Família musical / ambiente de produção | Ferramentas | Fonte |
| --- | --- | --- | --- |
| `bg favor_academia_estudio` | `academia` / `academia` | M+E; A+E | `favores_mundo.rpy` |
| `bg favor_academia_recepcao_manha` | `academia` / `academia_recepcao` | M+E; A+E | `favores_mundo.rpy` |
| `bg favor_academia_recepcao_tarde` | `academia` / `academia_recepcao` | M+E; A+E | `favores_mundo.rpy` |
| `bg favor_aterro_abrigo` | `varal` / `chuva_abrigo` | M+E; A+E | `favores_mundo.rpy` |
| `bg favor_cine_foyer` | `cineclube` / `cine_foyer` | M+E; A+E | `favores_mundo.rpy` |
| `bg favor_cine_sala_acesa` | `cineclube` / `cineclube` | M+E; A+E | `favores_mundo.rpy` |
| `bg favor_cine_sala_escura` | Silêncio musical / `projector_loop`, somente durante projeção | E; A+E | `favores_mundo.rpy` |
| `bg favor_galeria_balcao` | `galeria` / `galeria_balcao` | M+E; A+E | `favores_mundo.rpy` |
| `bg favor_galeria_bancada` | `galeria` / `galeria_bancada` | M+E; A+E | `favores_mundo.rpy` |
| `bg favor_galeria_corredor` | `galeria` / `galeria_corredor` | M+E; A+E | `favores_mundo.rpy` |
| `bg favor_jardim_joice` | `jardim` / `jardim` | M+E; A+E | `favores_mundo.rpy` |
| `bg favor_jardim_joice_chuva` | `jardim` / `jardim` — Luz nublada não implica chuva audível. Acrescentar chuva apenas quando presente no roteiro. | M+E; A+E | `favores_mundo.rpy` |
| `bg favor_mercado_atelie` | `joice` / `mercado_atelie` | M+E; A+E | `favores_mundo.rpy` |
| `bg favor_mercado_salao` | `feira` / `mercado_salao` | M+E; A+E | `favores_mundo.rpy` |
| `bg favor_orla_manha` | `orla_parque` / `orla_parque` | M+E; A+E | `favores_mundo.rpy` |
| `bg favor_orla_tarde` | `orla_parque` / `orla_parque` | M+E; A+E | `favores_mundo.rpy` |
| `bg favor_pontes_entrada` | `pontes` / `pontes` | M+E; A+E | `favores_mundo.rpy` |
| `bg favor_pontes_sala_fazer` | `pontes` / `pontes_sala_fazer` | M+E; A+E | `favores_mundo.rpy` |
| `bg favor_pontes_sala_janela` | `pontes` / `pontes_sala_janela` | M+E; A+E | `favores_mundo.rpy` |
| `bg favor_pontes_sala_plantao` | `pontes` / `pontes_sala_plantao` | M+E; A+E | `favores_mundo.rpy` |
| `bg favor_praca_feira` | `feira` / `feira` | M+E; A+E | `favores_mundo.rpy` |
| `bg favor_praca_manha` | `cidade` / `praca` | M+E; A+E | `favores_mundo.rpy` |
| `bg favor_praca_tarde` | `cidade` / `praca` | M+E; A+E | `favores_mundo.rpy` |
| `bg favor_republica_cozinha` | `republica` / `republica` | M+E; A+E | `favores_mundo.rpy` |
| `bg favor_republica_porta` | `republica` / `republica_porta` | M+E; A+E | `favores_mundo.rpy` |

Variações adicionais de ambiente: `escritorio_noite`, `corporativo_noite`, `startup_noite` e `startup_vidro`. A troca para a sala de vidro usa exterior abafado; entrar na sala não reinicia a assinatura musical da rota.

As variantes noturnas de `favores_mundo.rpy`, acrescentadas durante a mesma integração, completam 86 aliases na conferência de produção. Salas silenciosas preservam o room tone próprio; exteriores e espaços com público recebem versões noturnas.

| Alias declarado | Música / ambiente de produção | Ferramentas |
| --- | --- | --- |
| `bg favor_academia_estudio_noite` | `academia` / `academia` | M+E; A+E |
| `bg favor_academia_recepcao_noite` | `academia` / `academia_recepcao` | M+E; A+E |
| `bg favor_aterro_abrigo_noite` | `varal` / `chuva_abrigo` | M+E; A+E |
| `bg favor_cine_foyer_noite` | `cineclube` / `cine_foyer_noite` | M+E; A+E |
| `bg favor_cine_sala_acesa_noite` | `cineclube` / `cineclube` | M+E; A+E |
| `bg favor_cine_sala_escura_noite` | Silêncio musical / `projector_loop`, condicionado à projeção | E; A+E |
| `bg favor_galeria_balcao_noite` | `galeria` / `galeria_balcao` | M+E; A+E |
| `bg favor_galeria_bancada_noite` | `galeria` / `galeria_bancada` | M+E; A+E |
| `bg favor_galeria_corredor_noite` | `galeria` / `galeria_corredor` | M+E; A+E |
| `bg favor_jardim_joice_noite` | `jardim` / `jardim_noite` | M+E; A+E |
| `bg favor_mercado_atelie_noite` | `joice_noite` / `mercado_atelie` | M+E; A+E |
| `bg favor_mercado_salao_noite` | `feira` / `mercado_noite` | M+E; A+E |
| `bg favor_orla_noite` | `orla_parque` / `orla_noite` | M+E; A+E |
| `bg favor_pontes_entrada_noite` | `pontes` / `pontes_noite` | M+E; A+E |
| `bg favor_pontes_sala_fazer_noite` | `pontes` / `pontes_sala_fazer` | M+E; A+E |
| `bg favor_pontes_sala_janela_noite` | `pontes` / `pontes_sala_janela` | M+E; A+E |
| `bg favor_pontes_sala_plantao_noite` | `pontes` / `pontes_sala_plantao` | M+E; A+E |
| `bg favor_praca_feira_noite` | `feira` / `feira_noite` | M+E; A+E |
| `bg favor_praca_noite` | `cidade` / `praca_noite` | M+E; A+E |
| `bg favor_republica_cozinha_noite` | `republica` / `republica_noite` | M+E; A+E |
| `bg favor_republica_porta_noite` | `casa_noite` / `republica_porta` | M+E; A+E |

### Destinos do world map e lugares adicionais

| Destino / contexto | Família de música e ambiente | Travessia / eventos | Estado da cobertura |
| --- | --- | --- | --- |
| `republica` / República das Amendoeiras | `casa` ou `republica` conforme quarto/cozinha | Portão/porta, mochila, escada se mostrada; A+E | Destino no mapa atual |
| `predio_projeto` / Polo de Tecnologia | `saude_escritorio` e `campus` na fachada | Campus a pé, porta; A+E | Destino no mapa atual |
| `praca_campus` / Praça das Palmeiras | `campus` | Passos ao ar livre, banco e mural; A+E | Destino no mapa atual |
| `instituto` / Instituto | `ambulatorio` e `campus` na entrada | Porta, passos de piso, prancheta; A+E | Destino no mapa atual |
| `bandejao` / Bandejão | `refeitorio` | Fila, bandeja, água e cadeira; A+E | Destino; fundo/conversa não tornam todos os objetos clicáveis |
| `casarao` / GranaGo | `startup` ou `cafe` | Escada de madeira/alvenaria conforme cena, porta; A+E | Destino no mapa atual |
| `cafe_esquina` | `cafe` | Porta, xícara, cadeira; A+E | Destino no mapa atual |
| `orla` | `orla_parque` | Calçada, banco e câmera; A+E | Destino no mapa atual |
| `aterro` | `orla_parque` | Caminhada externa, folhas; A+E | Destino no mapa atual |
| `torre_vertice` | `corporativo`, `cab` ou `cafe` | Elevador, porta, chegada; A+E | Destino no mapa atual |
| `aceleradora` / Aceleradora Maré | `startup`, `estudo` ou `cineclube` conforme atividade | Oficina, papel e entrada no auditório; A+E | Destino no mapa atual |
| `subestacao` / Subestação Caju | `servidores` | Porta e caminhada; A+E | Destino técnico atual; não reaproveitar para Pontes |
| Casa/jardim de Joice | `joice` / `jardim` | Viagem autorizada, porta, tecido, câmera ou tigela; A+E | Exige convite e presença reais |
| Sala de estudo / optativa / biblioteca | `estudo` | Caderno, caneta, página e cadeira; A+E | Aula/grupo atuais; cenas específicas dependem de agenda |
| Galeria, loja de Nara e balcão de Sérgio | `galeria` | Papel, zine, etiqueta e objeto apoiado; A+E | Roteiros e fontes de favores em trabalho; integração final não atestada |
| Passo Livre | `academia` | Entrada, água, banco e cartão; A+E | Roteiro e fontes em trabalho |
| Centro Comunitário Pontes / sala de fazer | `pontes` | Chave, mesa, materiais e mural; A+E | Validar POI e viagem na integração; som não atesta localização implementada |
| Plantão Pátio Animal | `patio_animal` | Água, coleira e patas; A+E | Horário distinto do voluntariado; roteiro e fontes em trabalho |
| Feira, cineclube e varal coberto | `feira`, `cineclube`, `varal` | Objetos específicos abaixo; A+E | Roteiros e fontes em trabalho; não marcar realizados por abrir o destino |

## 2. World map, viagem e travessia

| Cue proposto | Descrição / ferramenta | Gatilho e limite |
| --- | --- | --- |
| `map_open` / `map_close` | Papel/cartografia digital leve, 150–250 ms; E | Abrir/fechar efetivamente; não ao redesenhar mapa. |
| `map_focus` / `map_destination` | Tick suave / clique mais definido; E | Mudança real de bairro/POI por mouse ou teclado; mesmo desenho de feedback para os dois. |
| `map_pan` / `map_zoom` | Silêncio para arrasto contínuo; tick opcional no passo de zoom; E | Não som por pixel. Se não houver controle de zoom, não inventar um gatilho no runtime. |
| `map_place_unlocked` | Pequena abertura harmônica, 300–500 ms; E | Novo acesso realmente registrado, não cada aparição do marcador. |
| `map_person_present` | Sem ping contínuo | Marcador de NPC e agenda são informação visual; presença não implica uma mensagem. |
| `travel_preview` | Mesmo `ui_confirm` ao abrir a prévia; E | Não tocar motor, porta nem chegada antes de confirmar. |
| `travel_accept` / `travel_cancel` | Confirmação curta / retorno neutro; E | Aceite explícito ou cancelamento; sem duplicar `ui_confirm` no mesmo gesto. |
| `travel_unavailable` | `ui_unavailable` discreto ou silêncio; E | Sem tempo/acesso, com razão escrita; não buzina ou alarme punitivo. |
| `travel_depart` / `travel_arrive` | Transição curta de presença, sem fanfarra; E+A | Uma vez na saída/chegada real. Se a travessia já tem porta/freio, não empilhar outro impacto. |
| `travel_bus_loop`, `bus_door`, `bus_brake`, `fare_validate` | Motor filtrado; porta; freio sutil; validação curta; A+E | Só no ônibus e nas ações mostradas. Loop cessa por fade ao chegar. |
| `travel_metro_loop`, `metro_door`, `metro_stop` | Rodagem de trilhos; porta e parada; A+E | Sem anúncio inteligível; não usar motor de ônibus. |
| `walk_sidewalk` / `walk_campus` | Passos externos em 3–4 variações; A+E | Calçada e campus; variar superfície e parada, não um metrônomo por diálogo. |
| `walk_tile` / `walk_wood` / `walk_stairs` | Passos internos, madeira e escada em tomadas próprias; A+E | Só onde a superfície é compatível; não tocar cada degrau se só há uma tela de transição curta. |
| `elevator_move` / `elevator_arrive` | Hum curto de cabine e chegada discreta; A+E | Meio `elevador` real; som de botão não substitui deslocamento. |
| `door_enter` / `door_exit` | Mesma família física de porta, dois gestos; A+E | Entrar/sair da sala; não em cada abrir/fechar notebook. |
| `crossing_street` | Trânsito passando e passos, sem perigo dramático; A+E | Somente se a travessia de rua for representada; não criar semáforo acessível inexistente. |
| `time_passage` | Crossfade da cama dia/noite/chuva; M+A+E | Mudança de horário que aconteceu; não tick por minuto descontado nem recobrança sonora de viagem. |

Preservar os seis meios do mapa: `onibus`, `metro`, `calcada`, `campus`, `elevador`, `escada`. Confirmar viagem, cobrar tempo/energia e realizar atividade são acontecimentos distintos. A música pode manter a frase entre mapa e transição; a ambiência deve mudar ao lugar real. Som não cria um trajeto, destino ou acesso que o estado não possui.

## 3. HUD, menus e utilidades

| Elemento / cue | Descrição / ferramenta | Quando tocar / quando calar |
| --- | --- | --- |
| Mouse e teclado / `ui_focus` | Tick macio 40–70 ms; E | Só troca real de foco. Cursor parado, movimento livre e cada frame ficam silenciosos. |
| Clique / `ui_confirm` | Ataque redondo 80–150 ms; E | Ação aceita; não duplicar com o som específico do objeto ou da quest. |
| Voltar, Esc, cancelar / `ui_back` | Timbre parente mais curto; E | Retorno neutro; não fracasso. |
| Indisponível / `ui_unavailable` | Grave macio curto; E | Tentativa explícita, razão textual; botão só desenhado desabilitado fica silencioso. |
| Abas, filtro, dropdown / `ui_tab` | Clique leve 60–100 ms; E | Alteração confirmada. Não usar abrir mochila a cada aba. |
| Checkboxes, seleção múltipla / `ui_toggle_on/off` | Par de tons curtos; E | Estado realmente alterado; sem “acerto” para preferência. |
| Slider de volume / `volume_preview` | Amostra breve da camada correspondente; E | Ao soltar ou com limite de repetição. Volume zero não deve forçar preview audível. |
| Scroll, histórico, texto sendo revelado | Silêncio por padrão | Sem ruído por caractere, página rolada ou redraw. Histórico não repete voz ou recompensa. |
| Diálogo / `dialogue_advance` | Opcional, muito discreto; E | Avanço normal sem reação já tocando. Skip/auto e leitura por voz não acumulam cliques. |
| Escolha narrativa / `choice_commit` | Confirmação neutra; E | Escolha feita, não “resposta correta” antes da consequência. |
| Salvar / `save_done` | Pequeno fechamento limpo; E | Save concluído se houver retorno confiável; selecionar slot sozinho não significa salvo. |
| Carregar / `load_confirm` | Confirmação curta; E | Aceite do carregamento; estado restaurado não dispara favores/conquistas antigos. |
| Novo jogo, preferências, ajuda e créditos | `ui_confirm/back`, música do contexto | Sem criar uma fanfarra por menu. |
| Relógio / `clock_commit` | Tick opcional de baixo nível; E | Atividade confirmada. Sem tick por minuto e sem relógio ameaçador durante leitura. |
| Energia/estresse / `energy_low` | Silêncio ou aviso único suave; E | Cruzamento real de faixa, texto obrigatório. Repousar/recusar um favor não recebe punição sonora. |
| Objetivo atualizado / `objective_update` | Uma nota clara 200–350 ms; E | Mudança real de objetivo, não entrada repetida na cena. |
| Novo contato / `contact_unlocked` | Dois toques leves, distintos de quest; E | Primeiro desbloqueio real; colega indisponível não toca “recebido”. |
| Amizade, confiança e barras de relação | Silêncio para alteração numérica | Uma mudança de ponto não toca aplauso/reprovação. Marco social escrito pode usar memória quando realmente vivido, sem sonificar cada atualização da barra. |
| Mensagem / `message_new` | Vibração/click 200–400 ms; E ou A+E | Resposta realmente recebida. Abrir conversa antiga, polling e “digitando” não geram pings repetidos. |
| Chat enviar / `message_send` | Toque leve seco; E | Envio aceito; erro de rede usa aviso neutro e texto, não aprovação do conteúdo. |
| Mochila / `bag_open` / `bag_close` | Tecido/fecho 150–350 ms; A+E | Abrir/fechar inventário uma vez, sem repetir na mudança de aba. |
| Notebook / `notebook_open/close` | Capa e contato macio de mesa; A+E | Abrir/fechar o objeto. Cada documento interno tem gesto mais leve. |
| Documento abrir/fechar / `document_open/close` | Página/capa 100–250 ms; A+E | Arquivo acessado; ler uma fonte não conclui sua atividade. |
| Arrastar/soltar / `document_move` | Papel/cartão 100–180 ms; A+E | Movimento confirmado; cancelamento e desfazer têm variantes neutras. Sem som por frame de drag. |
| Digitar / `typing_short` | Pequeno trecho de teclado ou silêncio; A+E | Ação narrativa de escrever, se mostrada. Não tocar tecla gravada a cada caractere do input do jogador. |
| Foto/preview / `photo_review` | Clique de documento leve; E | Abrir/rever arquivo. Obturador só quando a foto é realmente tirada. |
| Inspecionar objeto / `item_inspect` | Gesto do material ou silêncio; A+E | Não simular posse nem consumo apenas por examinar. |
| Item recebido / `item_receive` | Contato do material + confirmação discreta; A+E | Posse registrada, não apenas vista em foto. |
| Emprestar/devolver / `item_lend/return` | Mesmo material com outro gesto; A+E | Troca real e única; dívida do objeto não se encerra por abrir a lista. |
| Beber / `water_drink`, encher / `water_fill` | Água e garrafa em duas tomadas; A+E | Ação e estado reais; a garrafa não desaparece após beber. |

Todo controle visível fica associado a uma dessas famílias ou à decisão explícita de silêncio. Não acrescentar configurações por botão: a futura implementação deve reaproveitar os estilos e chamadas existentes quando possível.

## 4. Quest, favor, memória e conquista

| Cue | Desenho / ferramenta | Condição semântica |
| --- | --- | --- |
| `favor_available` | Convite suave ou silêncio; E | Convite novo real; não “quest aceita”. |
| `favor_accept` | Dois ataques ascendentes calorosos, 450–700 ms; E | Aceite explícito, título e símbolo corretos, uma vez. É a troca futura do `feedback_positive.ogg` temporário. |
| `favor_update` | Uma nota da mesma família, 200–350 ms; E | Nova etapa registrada; abrir a aba não avança etapa. |
| `favor_complete` | Resolução curta de três notas, 600–900 ms; E | Conclusão real segundo a prova de cada roteiro, não simples entrega de rascunho. |
| `favor_return` | Retomada neutra/acolhedora, 300–600 ms; E | Retorno narrativo vivido; não sinônimo de sucesso absoluto. |
| `favor_renegotiated` | Cadência aberta tranquila, 400–700 ms; E | Compromisso revisto; sem fanfarra de conclusão e sem punição. |
| Adiar / recusar / janela perdida | Retorno neutro ou silêncio | Não quebrar amizade/nota pelo som. Manter o estado escrito; não transformar todo prazo em derrota. |
| `memory_unlocked` | Timbre aberto distinto do aceite, 600–1000 ms; E | Vivência realmente ocorrida; não antecipar lembrança por convite ou intenção. |
| `achievement_unlocked` | Pequeno motivo próprio, 600–1000 ms; E ou M+E | Conquista efetivamente concedida. Não tocar ao navegar por conquistas já obtidas. |
| `reward_access` | Toque de acesso discreto; E | Visita, oficina ou sessão realmente desbloqueada; reserva não significa participação. |
| `reward_object` | Material do objeto + sinal curto, se necessário; A+E | Item entregue de fato. Aplauso e moedas não são confirmação genérica de recompensa. |
| `minigame_check` / `minigame_revise` | Clique limpo / nota neutra curta; E | Conferir resultado ou pedir revisão; não som punitivo em toda tentativa. |
| `project_delivery` / `project_pending` | Pequena retomada da rota / cadência aberta; M+E | Comportamento demonstrado e pendência real. Rascunho não soa como produto entregue. |

Evitar cascata: quando um evento combina fala, item, quest e memória, priorizar a reação/fala e um aviso principal; os avisos menores podem ficar visuais. Não enfileirar vários jingles para tocar depois. Save/load, rollback, abrir notebook e revisitar o menu não devem reexecutar áudios de transições já ocorridas. Reiniciar uma partida pode permitir vivê-las novamente no novo estado.

## 5. Objetos e materiais

| Família/cue | Descrição / ferramenta | Usos cobertos |
| --- | --- | --- |
| `alarm_clock` | Despertador curto com parada clara; A+E | Abertura e manhãs que realmente mostram o alarme; não loop depois de desligar. |
| `cloth_handle` / `zipper` | Tecido e fecho sem excesso de agudo; A+E | Mochila, roupa, amostra de tecido, pano e bolsa. |
| `paper_handle` / `page_turn` | Folha e página com 2–4 variantes; A+E | Bloco, currículo, receita, ficha, prova, catálogo, programa de filme, bilhete e notas. |
| `card_place` / `paper_clip` | Cartão apoiado e pequeno clipe; A+E | Mostra, quadro de tarefas, evidência, suporte de fotografias, passe e cartão de aula. |
| `pen_mark` / `pencil` | Marca curta e escrita contextual; A+E | Caneta, prova, caderno e escala; não simular texto que não foi escrito. |
| `laptop_open/close` / `mouse_click` | Dobradiça, tampa e clique físico discretos; A+E | Notebook físico; separar dos cliques de UI do jogador. |
| `phone_pick` / `cell_vibration` | Celular apoiado/erguido e vibração breve; A+E | Telefone, contatos e notificação real; sem toque incessante. |
| `water_bottle` / `water_drink/fill` | Tampa, água e copo/garrafa; A+E | Garrafa de uso pessoal, café, bancada e aula. |
| `cup_place` / `coffee_pour` | Cerâmica apoiada e servir café; A+E | Café/copa/casa; sem loop de máquina enquanto se conversa. |
| `chair_slide` / `bench_sit` | Cadeira ou banco com movimento breve; A+E | Sala, jantar, reunião, academia e pátio; não cadeira a cada mudança de sprite. |
| `box_open/close` / `object_place` | Papelão e objeto de material compatível; A+E | Feira, caixa de costura, luminária e materiais do centro. |
| `sewing_handle` / `scissors` | Linha/tecido e tesoura breve; A+E | Peça de Joice e caixa de costura; não máquina de costura se a ação só mostra observação. |
| `pot_lid` / `cutlery` / `plate_place` | Tampa, talher e louça com ataques controlados; A+E | Jantar, panela emprestada, cozinha e bandejão. |
| `camera_shutter` | Obturador discreto com duas variantes; A+E | Campus e foto de Joice apenas após consentimento e disparo real. |
| `photo_frame` / `zine_open` | Moldura apoiada e páginas de zine; A+E | Retrato, moldura, portfólio e galeria; não obturador ao abrir foto existente. |
| `clothespin` / `tape_peel` | Prendedor e fita destacados; A+E | Varal, mostra e impressão; sem rasgo destrutivo se nada foi rasgado. |
| `projector_start/loop/stop` / `cable_connect` | Projetor baixo e encaixe leve; A+E | Cineclube; não estalo elétrico alarmante. |
| `label_handle` / `key_turn` | Etiqueta de papel e chave pequena; A+E | Catálogo de Sérgio, chave de Pontes e acesso real a sessão. |
| `stamp_soft` | Carimbo breve; A+E | Só se a aula/participação foi realmente carimbada; receber cartão não basta. |
| `bowl_place` / `water_bowl` / `collar` / `paws` | Tigela, água, coleira e patas separados; A+E | Gato, Pingo e pátio; não “animal na mochila”. |

Papéis, cartões e tecido compartilham famílias, mas objetos marcantes podem ter uma variante própria. A descrição do item não obriga ruído: observar uma foto, ler um bilhete ou abrir uma ficha digital pode ficar apenas com `document_open`.

### Objetos persistentes dos favores

<!-- cobertura-itens-inicio -->

| ID / item | Estado/material | Família de som / ferramenta |
| --- | --- | --- |
| `cartoes_mostra` / Três cartões da mostra | `proprio`; concessão/devolução dependem do estado real | `card_place / paper_clip; stamp_soft somente após presença real`; A+E ou E para documento digital |
| `passe_colaborador` / Passe da edição da mostra | `proprio`; concessão/devolução dependem do estado real | `card_place / paper_clip; stamp_soft somente após presença real`; A+E ou E para documento digital |
| `folha_prova` / Folha corrigida da optativa | `documento`; concessão/devolução dependem do estado real | `paper_handle / page_turn / document_open; leitura pode ficar silenciosa`; A+E ou E para documento digital |
| `amostra_tecido` / Amostra da peça de Joice | `proprio`; concessão/devolução dependem do estado real | `cloth_handle`; A+E ou E para documento digital |
| `feira_luminaria` / Luminária de Nair | `emprestimo`; concessão/devolução dependem do estado real | `object_place / photo_frame conforme material`; A+E ou E para documento digital |
| `feira_caixa_costura` / Caixa de costura trocada na feira | `proprio`; concessão/devolução dependem do estado real | `box_open + sewing_handle`; A+E ou E para documento digital |
| `feira_porta_retrato` / Porta-retrato restaurado | `proprio`; concessão/devolução dependem do estado real | `object_place / photo_frame conforme material`; A+E ou E para documento digital |
| `feira_desenho` / Desenho da curva da luminária | `documento`; concessão/devolução dependem do estado real | `paper_handle / page_turn / document_open; leitura pode ficar silenciosa`; A+E ou E para documento digital |
| `feira_receita` / Receita de Nair, com lacuna anotada | `documento`; concessão/devolução dependem do estado real | `paper_handle / page_turn / document_open; leitura pode ficar silenciosa`; A+E ou E para documento digital |
| `jantar_receita` / Receita da refeição compartilhada | `documento`; concessão/devolução dependem do estado real | `paper_handle / page_turn / document_open; leitura pode ficar silenciosa`; A+E ou E para documento digital |
| `jantar_panela_funda` / Panela do colega | `emprestimo`; concessão/devolução dependem do estado real | `pot_lid / object_place`; A+E ou E para documento digital |
| `cine_cartao_programa` / Cartão e programa da sessão | `proprio`; concessão/devolução dependem do estado real | `paper_handle / page_turn / document_open; leitura pode ficar silenciosa`; A+E ou E para documento digital |
| `varal_impressao` / Impressão da janela da tarde · Iara | `proprio`; concessão/devolução dependem do estado real | `paper_handle / page_turn / document_open; leitura pode ficar silenciosa`; A+E ou E para documento digital |
| `campus_suporte_fotos` / Suporte de papel para três imagens | `proprio`; concessão/devolução dependem do estado real | `card_place / paper_clip; stamp_soft somente após presença real`; A+E ou E para documento digital |
| `campus_camera` / Câmera da oficina do campus | `emprestimo`; concessão/devolução dependem do estado real | `camera_shutter apenas no disparo; item_receive/lend/return na troca`; A+E ou E para documento digital |
| `foto_joice_moldura` / Moldura com retrato privado autorizado | `proprio`; concessão/devolução dependem do estado real | `object_place / photo_frame conforme material`; A+E ou E para documento digital |
| `foto_joice_bilhete` / Bilhete de Joice sobre o passeio | `proprio`; concessão/devolução dependem do estado real | `paper_handle / page_turn / document_open; leitura pode ficar silenciosa`; A+E ou E para documento digital |
| `jardim_tigela` / Tigela para entregar no jardim | `transferencia`; concessão/devolução dependem do estado real | `bowl_place / water_bowl`; A+E ou E para documento digital |
| `nara_zine` / As casas acordadas · exemplar de Nara | `proprio`; concessão/devolução dependem do estado real | `zine_open / page_turn`; A+E ou E para documento digital |
| `sergio_folha_catalogo` / Catálogo anotado de Sérgio | `documento`; concessão/devolução dependem do estado real | `paper_handle / page_turn / document_open; leitura pode ficar silenciosa`; A+E ou E para documento digital |
| `academia_cartao` / Cartão do grupo Passo Livre | `proprio`; concessão/devolução dependem do estado real | `card_place / paper_clip; stamp_soft somente após presença real`; A+E ou E para documento digital |
| `pontes_chave` / Chave da sessão na sala de fazer | `emprestimo`; concessão/devolução dependem do estado real | `key_turn / item_lend/return`; A+E ou E para documento digital |
| `pontes_caderno` / Caderno feito no Centro Pontes | `proprio`; concessão/devolução dependem do estado real | `paper_handle / page_turn / document_open; leitura pode ficar silenciosa`; A+E ou E para documento digital |
| `bento_caderno_campo` / Caderno de campo do Pátio Animal | `proprio`; concessão/devolução dependem do estado real | `paper_handle / page_turn / document_open; leitura pode ficar silenciosa`; A+E ou E para documento digital |

<!-- cobertura-itens-fim -->

## 6. Matriz dos 14 favores

Voz de todos os nomes abaixo segue a ficha individual; não é a voz padrão de um narrador lendo cada papel. Participações por mensagem usam o aviso de mensagem, salvo cena presencial escrita. Os módulos de história em trabalho não atestam integração completa de agenda/viagem/epílogo.

| ID / história | Pessoas e ambiente | Áudio específico / ferramentas | Marco que autoriza conclusão e cuidados |
| --- | --- | --- | --- |
| `mostra` / Mostra dos três minutos | Helena, Joice, colegas/visitantes; campus/auditório | V; M `estudo/cineclube`; A+E cartões, fita, cadeira, aplauso opcional | Preparação + apresentação realmente vivida; retorno próprio. Aplauso só se a cena o contiver. |
| `prova` / Prova de consulta | Helena, Joice e colega da optativa; sala de estudo | V; música mínima/silêncio; A+E folha, lápis e páginas | Entrega, participação e devolutiva; rascunho e hipótese não têm som de aprovação final. |
| `concurso_joice` / Bonita também quando se move | Joice e Nina; criação/evento | V; M `joice`; A+E tecido, tesoura e passos de teste | Observação entregue, confirmação e evento/relato conforme caminho, depois retorno; relato não recebe som de presença/aplauso. |
| `feira` / Feira das coisas que ainda servem | Nair e Joice; feira | V; M+A `feira`; A+E caixa, pano, luminária, receitas e trocas | Visita e escolha final, retorno posterior; empréstimo da luminária tem devolução própria. Não usar som de compra para qualquer troca. |
| `jantar` / Jantar para sete, panelas para três | Colega, Lia, Guto e Joice; República | V; M+A `republica`; A+E panela, louça, água e cadeira | Refeição e tarefa encerradas; panela emprestada pode continuar pendente. Silêncio em conversa sobre sobrecarga. |
| `cineclube` / O filme que termina antes da hora | Celina, Ademar e colega da rota realmente conhecido/convidado: César, Bia ou Kauã | V; M+A `cineclube`; A+E cabo, projetor, programa e cadeiras | Preparação + formato efetivamente realizado. Roda de conversa não soa como longa projetado e encerrado. |
| `varal_chuva` / O varal depois da chuva | Dora, Iara e Joice; exposição/abrigo | V; M `varal`; A+E chuva coberta, prendedor, papel e tecido | Montagem e continuação assumida por Dora; retorno sem inventar uma segunda exposição. |
| `campus_avesso` / Campus pelo avesso | Joice e pessoas encontradas; campus | V; M+A `campus`; A+E passos, câmera e suporte das fotos | Dois passeios em semanas distintas + seleção/destino; oficina futura é só reserva, sem som de participação. |
| `foto_joice` / Uma foto só minha | Joice, jogador e gato em encontro próprio; orla/parque/café/jardim | V; M `joice`; A+E câmera, moldura, folhas e tigela; gato contextual | Encontros prévios e passeio real, decisão guardar/descartar. Desistir/apagar não é punição; jardim não exige aceitar foto. |
| `portfolio` / Uma vitrine, duas histórias | Nara; galeria/loja | V; M+A `galeria`; A+E zine, impressão e papel | Revisão entregue e aprovada por Nara; retorno e mesa reservada não são visita já realizada. |
| `catalogo` / O catálogo que ficou grande demais | Sérgio; balcão/loja | V; M+A `galeria`; A+E etiqueta, página, caixa e objeto apoiado | Revisão aprovada + atualização por Sérgio no retorno. Mostrar disponibilidade não confirma estoque. |
| `academia` / Tem lugar para mim nessa aula? | Malu; Passo Livre | V; M+A `academia`; A+E porta, banco, água e cartão | Página e quadro conferidos; cartão sem carimbo até comparecer na aula. Sem ruído físico estereotipado. |
| `voluntariado` / Sábado não tem gente infinita | Aline; Rosa/Davi por mensagens; Pontes | V para encontro; M+A `pontes`; A+E mural, chave, materiais e páginas | Calendário aprovado + relato recebido depois do sábado. Relato não dá presença ao jogador; oficina adiada não tem som de realizada. |
| `animais` / Conhecer antes de levar | Bento e Pingo; Jujuba em registros; pátio/Pontes | V; M+A `patio_animal`; A+E água, patas, coleira e papéis | Apresentação aprovada + devolutiva; passeio separado. Pingo já tem lar, Jujuba não foi adotada por abrir seu contato. |

## 7. Roteiros, minijogos e artefatos das três rotas

| Contexto | Família musical | Eventos cobertos / ferramentas |
| --- | --- | --- |
| Introdução, mochila, candidatura e entrevista | `casa`, `cidade`, `saude_escritorio/startup/corporativo` conforme destino | Alarme, laptop, telefone, currículo, viagem, resposta humana por V; E confirma ação, não aprovação profissional antecipada. |
| Levantamento, entrevista, observação e análise de ambiguidades | Motivo da rota em arranjo enxuto | V, documento abrir, evidência descoberta, bloco e caneta; E para conferência explícita, silêncio durante leitura. |
| Cartões, rastreabilidade, listas e documentos manipuláveis | Motivo da rota discreto | E `document_move/check`, selecionar/desfazer, revisão neutra; A+E papel quando material físico é mostrado. |
| Agenda, formulário, registros clínicos e consentimento | `saude_escritorio` / `ambulatorio` | E confirmar/cancelar, erro de formato neutro, versão salva e histórico; nenhum bip médico como “acerto”. |
| Orçamento, lançamentos e protótipo GranaGo | `startup` | E toggle, conferir total, revisão e persistência; não moedas/caixa registradora em toda alteração de número. |
| Triagem, SLA, legado, regressão e passagem de turno Compasso | `corporativo`, `arquivo`, `cab` | E prioridade/categoria, histórico, conferência e publicação; resolvido não equivale a confirmação do solicitante. |
| Planejamento, reunião, dependência e negociação | Motivo da rota menos denso, pausas | V para dúvida/reconsideração; E confirmar compromisso; sem fanfarra para prometer algo ainda não entregue. |
| Codificação, testes, segurança, deploy e apresentação | Motivo da rota em variações focada/entrega | A+E digitação contextual; E simulação/check/revisão; M+E entrega somente após evidência correspondente. |
| Intermissões, amizades, chat, refeições, estudo e descanso | Famílias do local real | V para presença, E mensagem/contato/atividade; silêncio em mensagens sem voz própria. Restabelecer rotina não é perda. |
| Avaliação e epílogo | Retorno do tema principal/rota, arranjo conforme resultado | E memória/conquista real; M final misto com cadência aberta. Não resumir tudo em um único som de “vitória perfeita”. |

O [CSV de cues](audio-cenas.csv) preserva os comandos extraídos dos 94 arquivos originais, com suas labels. A tabela acima cobre os tipos de interação a revisar nesse percurso; a matriz dos favores cobre a expansão. Abrir artefato/minijogo não deve interromper a música como se tivesse ocorrido uma mudança de lugar.

## 8. Produção, prioridades e verificação

**Lote A:** família de UI/HUD, mapa e os seis meios de deslocamento, mochila/documentos, quest aceitar/atualizar/concluir/renegociar, um conjunto de casting comparável. **Lote B:** camas de todos os lugares usados pela rota escolhida, variações dia/noite/chuva e primeiros bancos vocais aprovados. **Lote C:** demais rotas e os 14 favores, produzidos na ordem em que a integração pode ser jogada. O inventário cobre tudo desde já; a ordem limita retrabalho, não elimina lugares ou pessoas do plano.

Por cue entregar descrição, ferramenta/modelo, prompt, seed quando houver, arquivo da referência quando vocal, duração, loop, variações, fonte/cena/gatilho e estado `proposto → gerado → conferido → integrado`. Não confundir uma declaração de personagem ou um PNG pronto com integração da missão e seu áudio. Nome final de arquivo usa o ID canônico da pessoa/lugar, preservando os IDs e saves existentes.

Verificar: voz reconhecível; fala e texto compatíveis; loops sem estalo; mute e volumes independentes; nenhum som repetido por hover/drag/relógio; histórico/save/load/rollback sem reentregar recompensas; movimento reduzido continua com a informação escrita; viagens canceladas sem partida/chegada; nenhum item/quest concluído sonoramente antes do fato. Conferir também silêncio intencional, pois ausência de som pode ser a decisão correta.

Esta revisão é documental. Não gera o pacote inteiro, não modifica runtime e não marca o inventário como escutado em cena. Os sete testes genéricos locais comprovam apenas os caminhos de geração já instalados em `X:\audio-local`.
