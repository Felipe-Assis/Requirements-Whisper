# Direção de arte dos cenários

Proposta documental de 11/11/2026, baseada nas referências escolhidas pelo usuário. Não autoriza geração automática nem declara cenários alterados. O objetivo é aproximar os ambientes de uma mesma qualidade de acabamento, mantendo funções e identidades distintas.

## Referências e o que aprender com elas

| Referência existente | Qualidade a transportar para os demais |
| --- | --- |
| `game/images/bg/transicao_calcada.png` | Primeiro plano com árvore, percurso em profundidade, pessoas em escala e sombras recortadas que acompanham as superfícies. |
| `game/images/bg/transicao_campus.png` | Arquitetura universitária reconhecível, escala humana, luz diurna natural, vegetação e horizonte com planos separados. |
| `game/images/bg/transicao_elevador.png` | Vidro, metal e pedra respondem de formas diferentes; reflexos coerentes com janelas, volumes e luz localizada do elevador. |
| `game/images/bg/transicao_escada.png` | Profundidade entre salas, luz de janela motivada, desgaste e brilho moderado da madeira, textura de reboco e azulejo. |
| `game/images/favores/bg/academia_recepcao_manha.png` e `academia_recepcao_tarde.png` | Entrada para uma segunda sala, superfícies com acabamento, vidro e piso com respostas próprias; não é só uma sala vazia com equipamento. |
| `game/images/favores/bg/galeria_corredor_tarde.png` | Claraboia, estrutura metálica, vitrines e azulejos dão identidade local; sombras e reflexos separam exterior, corredor e lojas. |
| `game/images/bg/startup_coworking_tarde.png` | Casarão adaptado com escala, ambiente de trabalho, materiais e luz de final de tarde que tem uma origem visível. |

A aprovação dessas imagens como referências de qualidade não aprova automaticamente todos os seus detalhes. Por exemplo, os dashboards genéricos do coworking ainda precisam corresponder ao produto e à cena. A cor quente não é um defeito em si: escada e coworking usam calor com fontes e sombras convincentes. Evitar tanto o banho alaranjado uniforme quanto uma dessaturação cinza aplicada a tudo.

## Linguagem visual

Ilustração 2D de realismo estilizado: perspectiva e materiais convincentes, pintura detalhada, contornos discretos e riqueza de pequenas observações. Não migrar para fotografia, render 3D brilhante ou caricatura com contorno pesado. O cenário pode ter acabamento mais rico que os sprites, mas os dois devem compartilhar direção, temperatura de luz e escala.

Detalhar o que revela o uso do lugar. Biblioteca precisa parecer biblioteca em funcionamento; república precisa parecer moradia compartilhada; setor corporativo precisa sugerir operação e organização. Nem toda parede precisa de um quadro, nem todo canto de uma planta. Áreas livres para personagens, documentos e objetos são parte do desenho.

## Luz

1. **Definir a fonte principal:** janela, céu encoberto, luminária, projetor ou tela. Declarar direção, tamanho aparente, intensidade relativa e horário no briefing.
2. **Preencher as sombras:** luz do céu e luz rebatida mantêm informação nas áreas escuras. A sombra não é apenas o mesmo desenho com preto por cima.
3. **Contato e oclusão:** pés, rodapés, junções e objetos sobre a mesa precisam de apoio. Evitar sombra espessa e uniforme ao redor de todos os contornos.
4. **Distinguir fontes:** dia com céu azulado pode conviver com uma luminária quente. Um computador pode lançar luz discreta na mão e no tampo próximos. A mistura deve ter uma causa visível.
5. **Variar o tempo de verdade:** manhã, tarde, noite e chuva mudam direção, contraste, céu e luzes acesas. Uma variante não é só um filtro de cor sobre o dia.
6. **Não fixar pôr do sol para toda a tarde:** separar início e fim de tarde quando a cena exigir. Conferir o relógio real antes de escolher a luz.
7. **Preservar leitura:** rostos, objetos interativos e texto devem continuar legíveis com HUD, caixa de diálogo e fonte maior.

## Materiais e reflexos

| Superfície | Resposta proposta |
| --- | --- |
| Vidro | Transparência e reflexos do ambiente coerentes com ângulo e fonte; caixilhos e interior ainda compreensíveis. |
| Metal | Reflexo mais direcional, bordas e variação de valor; inox escovado não vira espelho perfeito. |
| Madeira | Veios na escala correta, juntas, desgaste localizado e brilho contido; variar acabamento e uso. |
| Pedra e cerâmica | Juntas e relevo sutis; reflexo amplo em piso polido, muito menor em revestimento fosco. |
| Tecido e carpete | Trama e dobra discretas, sombras suaves; sem o mesmo brilho usado no vidro ou no piso. |
| Areia seca e molhada | Seca difunde luz; molhada escurece e reflete céu e mar de forma fragmentada, acompanhando água e inclinação. |
| Tela ligada | Conteúdo específico e borda luminosa moderada; emissão afeta apenas superfícies próximas de acordo com a luz ambiente. |

Não transformar todo chão em mármore espelhado. Os bons exemplos mostram materiais diferentes, não uma receita universal de brilho. Reflexos devem pertencer ao objeto refletido e respeitar orientação e obstáculos.

## Profundidade e sensação de espaço

- Trabalhar primeiro plano, área de ação e fundo. Usar oclusão, perspectiva, repetição com escala e diferenças de contraste para separar esses planos.
- Ligar os espaços: uma porta ou janela pode mostrar a sala seguinte, uma fachada precisa combinar com a entrada e com o prédio do mapa.
- Preservar escala humana e circulação. Não engrossar paredes, mover uma mesa ou mudar altura de câmera inadvertidamente ao aumentar o detalhe.
- Distribuir a complexidade. Reservar área de atuação dos sprites e faixa de diálogo; concentrar detalhes de identidade em paredes, profundidade e objetos de apoio que não disputem atenção.
- Figurantes em salas públicas devem ter atividade e escala plausíveis. Não pintar NPCs nomeados em lugares onde a rotina diz que estão ausentes.

## Telas e conteúdo narrativo

Antes de desenhar TV, celular, monitor ou projeção, preencher uma ficha com: cena, produto, etapa, conteúdo visível, papel da tela, escolha persistida que a afeta e iluminação emitida. Não usar o mesmo gráfico circular azul em todos os computadores.

Separar três casos:

1. **Tela incidental:** fundo de trabalho de um figurante. Conteúdo discreto e específico da área; nunca uma informação que o jogador precisa ler para decidir.
2. **Tela narrativa:** protótipo, chamado, Kanban ou filme mencionado na fala. Precisa acompanhar o que a cena efetivamente mostra; um resultado ainda não alcançado não pode estar pintado ali.
3. **Tela operável:** documento ou aplicativo que o jogador usa. Preservar a interface funcional e o estado do jogo; a ilustração não substitui o minigame.

Preferir base arquitetônica estável e conteúdo de tela em camada controlada quando houver etapas ou escolhas. O texto essencial e as marcas dos produtos devem vir de artefatos/UI existentes, não de letras inventadas pelo gerador. C1 já serve como precedente de composição do SGC; telas oblíquas exigem uma prova de projeção, recorte e legibilidade antes de prometer a solução técnica.

Para cenas de projeção, planejar sala acesa antes da sessão, projeção em curso e luz de conversa após a sessão. Uma tela branca pode ser correta em teste ou antes da exibição; não representa automaticamente o filme durante a sessão. A projeção deve influenciar bordas das poltronas, rostos e superfícies próximas sem transformar o ambiente numa névoa luminosa constante.

## Identidade dos lugares

- **Saúde:** ambientes de atendimento e validação com funções claras. O fundo atual de duas mesas pode ser sala de entrevista/validação da equipe, sem fingir que é um consultório clínico completo. Planejar recepção e sala de atendimento distintas se o fluxo realmente as usar.
- **Compasso / Torre Vértice:** organização e infraestrutura de um setor corporativo; arquitetura e mobiliário próprios. Não reutilizar literalmente a sala da equipe de Saúde como baia corporativa.
- **GranaGo:** casarão adaptado e trabalho de produto jovem. Preservar a identidade da arquitetura aprovada; revisar telas para o produto financeiro e a etapa da história.
- **República:** moradia compartilhada econômica, com sinais permanentes de uso. Alimentos, panela, bilhetes e lembranças ligados a escolhas continuam em camadas variáveis.
- **Universidade:** referências da entrada do campus; concreto, circulação, sinalização e mobiliário universitário. Laboratório, biblioteca e sala de estudo não são três versões do mesmo coworking.
- **Cinema e galeria:** identidade cultural local, materialidade e funcionamento específicos; o conteúdo exibido depende da sessão e dos favores.
- **Praia:** vista ao nível da areia com faixa de mar e horizonte, distinta da orla com banco e calçada.

## Contrato de continuidade para futura produção

Antes de gerar, registrar PNG ativo, alias, variantes, cenas, CGs, objetos e coordenadas. As substituições de acabamento preservam câmera, arquitetura, circulação e apoios. Se uma função exigir sala nova — como recepção ou laboratório — tratá-la como nova localidade, não como troca silenciosa do fundo anterior.

Produzir primeiro uma base de cada família e aceitar sua linguagem visual; depois derivar horários/clima com a mesma geometria. Conferir a dupla fundo/CG antes de alterar uma cutscene. Arquivos anteriores, referências, prompts e hashes permanecem preservados.

## Critérios para aceitar futuras imagens

- [ ] O lugar é reconhecível sem ler seu título na HUD.
- [ ] A fonte principal de luz e as sombras têm uma causa consistente.
- [ ] Há profundidade, escala e apoio dos objetos; reflexos correspondem aos materiais.
- [ ] Detalhes mostram uso e contexto, mantendo áreas de atuação livres.
- [ ] Telas mostram conteúdo compatível com produto, cena, etapa e escolhas.
- [ ] Horário, clima, figurantes e CGs não contradizem o estado do jogo.
- [ ] Variantes preservam a mesma sala; não deslocam portas ou hotspots.
- [ ] Personagens e objetos separados combinam com a luz do fundo.
- [ ] Fonte maior, HUD, diálogo, mouse e teclado continuam utilizáveis.
- [ ] Comparativo com as referências aprovadas e com a imagem anterior foi revisado antes da integração.

## Briefing reutilizável

> Ilustração 2D com realismo estilizado e acabamento das referências aprovadas: profundidade em planos, luz motivada por fontes identificáveis, sombras de contato suaves, materiais com respostas distintas e detalhes específicos do uso do lugar. Cenário: [função e identidade]. Referência de geometria: [PNG ativo]. Preservar [portas, câmera, móveis, apoios e zonas de interação]. Luz principal: [origem, direção, horário/clima]. Preenchimento: [céu/rebatimento]. Materiais: [superfícies e acabamento]. Conteúdo das telas: [cena, produto e etapa; área destinada a camada posterior quando variável]. Detalhes de vida: [elementos permanentes e figurantes coerentes]. Manter [área dos sprites/HUD/diálogo] legível. Não aplicar véu de cor uniforme, brilho plástico geral, gráficos repetidos, texto inventado ou itens mutáveis fixos no fundo.

Este briefing orienta produção futura; as decisões específicas de cada sala e de cada tela precisam ser preenchidas antes da geração.

## Composição em camadas e apoio dos objetos

O acabamento do fundo não resolve sozinho um sprite mal posicionado. Antes de refazer a arte, conferir escala, perspectiva, posição de contato e ordem de desenho no motor. Notebook aberto deve apoiar a base no tampo e ter inclinação compatível com a câmera; objetos de inventário não podem simplesmente receber o tamanho usado no ícone da mochila.

Definir, para cada ambiente, uma área em pé e uma área sentada. Uma mesa em primeiro plano exige ocultar a parte correspondente do personagem por uma camada de mobiliário, ou posicioná-lo fora dessa área; reduzir o personagem sobre o tampo não cria uma pessoa sentada. Essa escolha precisa preservar os hotspots e ser validada com sprites reais e a caixa de diálogo.

Retratos de mensagens pertencem à composição da interface. Conferir ordem de desenho, margens, alinhamento com a caixa, leitura do texto e fonte maior. Não corrigir uma imagem escondida gerando outro retrato. Anotar como aparecem junto ao HUD e aos avisos simultâneos.

## Identidades físicas e conteúdo específico

A auditoria local encontrou compartilhamento do escritório e da fachada entre a rota Saúde e a rota Corporativa. Planejar uma identidade própria para cada prédio antes de produzir suas variações: não trocar apenas o tom da mesma sala quando a arquitetura externa e o roteiro descrevem lugares diferentes. A fachada corporativa precisa ser coerente com a torre e o andar citado.

No cinema, o conteúdo da projeção deve partir do filme Portão e do estado da sessão descritos no roteiro. Preparação, projeção, encerramento e roda de conversa pedem estados específicos; gráficos de produto ou imagens aleatórias não substituem essa direção.

## Direção das transições e fachadas

**Reaproveitar uma vista não significa aprovar sua arte atual.** A câmera, a função narrativa, a arquitetura ou o modelo do veículo podem continuar úteis mesmo que o desenho precise ser refeito. Antes de derivar horários, revisar a imagem-base em perspectiva, proporções, materiais, luz, reflexos, detalhe, escala humana e identidade do lugar. Classificar a decisão como manter, refinar ou reconstruir, com comparação visual às referências aprovadas.

O ônibus é um candidato explícito a essa avaliação de base: não reduzir a tarefa a aplicar outra iluminação sobre o PNG existente. Se o desenho inicial divergir do padrão, produzir e aprovar uma nova âncora; só depois gerar suas variantes de horário. A mesma condição se aplica às outras transições e às fachadas que a matriz chama de existentes. Preservar o arquivo anterior e sua origem como referência, sem substituição destrutiva.

O inventário final e a carga de produção são medidas diferentes. Substituir uma base no mesmo caminho não aumenta o número de imagens finais, mas exige produção e revisão. A matriz deve separar arquivos adicionais, bases existentes refeitas e derivações; não chamar nove arquivos existentes de nove artes prontas sem essa aprovação.

Uma viagem informa como saímos de um lugar e chegamos a outro. Uma fachada identifica o destino; uma passagem interna esclarece sua organização. Não usar as três imagens obrigatoriamente em toda troca de sala. Na primeira chegada, a identificação pode ser mais longa; em revisitas, permitir uma passagem curta e pulável, sem duplicar cobrança de tempo.

Cada briefing deve indicar origem, destino, meio de transporte, horário de chegada e estado do clima. A luz do último plano do trajeto deve combinar com a fachada e com a entrada. Mudanças durante uma viagem longa precisam de uma causa temporal, não de um corte que transforma uma manhã em pôr do sol.

Preservar marcos arquitetônicos entre mapa, fachada e interior: altura do prédio, materiais, posição e tipo de entrada, acesso de pedestres e relação com a rua. A torre de doze andares não pode ser apresentada pela mesma fachada baixa do prédio da equipe. Identidade inclui sinalização própria e atividade plausível; não depende apenas de trocar o letreiro.

Noite não significa pintar o dia de azul. Mostrar janelas e iluminação pública pertinentes, alcance das luminárias, céu e reflexos coerentes. Chuva modifica a visibilidade, os abrigos e os materiais molhados; não exige transformar toda superfície em espelho. Incluir somente variantes que tenham uso previsto no roteiro ou na navegação proposta.

Na contagem de produção, separar vistas-base, arquivos de variantes e ocorrências de uso no roteiro. A mesma imagem pode acompanhar várias viagens. Uma mudança de placa ou aviso não exige outro fundo inteiro: planejar uma camada separada quando o estado precisa variar.

O comportamento atual liga a preferência de transições à exibição dos PNGs de deslocamento. A proposta futura deve explicitar se o jogador poderá reduzir animação mantendo a ilustração estática. Isso é uma decisão ainda não aplicada; não descrever a preferência atual como se já tivesse sido corrigida.

## Cobertura das fichas originais — atualização documental de 12/11

A matriz exaustiva está em [24 fichas, decisões, consumidores, evidências e owners](../arte/producao-cenarios-2026-11-12/matriz-24-fichas.md), com [snapshot estruturado e hashes](../arte/producao-cenarios-2026-11-12/matriz-24-fichas.json). **24 rastreadas: 17 parcialmente atendidas, quatro intervenções sem entrega e três legados triados; zero fichas ativas encerradas integralmente nesta revisão.** Isto não invalida o QA amostral da primeira onda; impede estendê-lo a todas as demandas.

Cozinha/cinema entregou seis bases revisadas pelo produtor: quatro substituições com originais preservados e duas variantes novas. A produção acumulada soma **79 saídas, 71 fundos e oito CGs; 55 caminhos novos e 24 substituições**. Ver [manifesto](../arte/producao-cenarios-2026-11-12/manifesto-cozinha-cinema.json) e [contrato de composição](../arte/producao-cenarios-2026-11-12/qa-cozinha-cinema.md). Bases de projeção e jantar não encerram filme composto, plateia, props ou apoios. O título do curta é Quando a rua acorda; portão é seu primeiro quadro, não outro filme.

Pendências prioritárias: telas/camadas do coworking; foyer/cartaz/noite; ateliê/peça/retalho; Pontes/materiais de caderno; copa e reunião Polo (materiais, luz por horário e camadas); objetos/oclusão/poses campus; estados de cinema, overlay C1 e QA das CGs. As novas localidades não resolvem automaticamente esses slots. Preservar o reuso legítimo da República; não inventar cabine, portas ou exploração adicional.

Integração e QA: ctx_025ed6959295. Lacunas sem frente de produção explicitamente aceita ficam com coordenação para atribuição, não presumidas em andamento. Áudio continua na etapa final e contato antigo não confirmado. Determinismo final do inventário aguarda freeze do checkout; não executado nem encerrado por esta rodada documental.

## Quatro novos lotes — acompanhamento posterior à matriz inicial

Polo-refinos6, coworking-telas3, foyer-atelie-pontes6 e aterro-parque3 entregues com revisão das bases pelos produtores. Conferidos 18 hashes/dimensões/bytes nativos e dez originais preservados. A galeria soma **97 saídas: 89 fundos e oito CGs; 63 novos e 34 substituições**. A [matriz24 atual](../arte/producao-cenarios-2026-11-12/matriz-24-fichas.md) passa a **21 parciais, zero intervenções sem entrega e três legados triados**; zero fichas ativas encerradas integralmente. Contagens anteriores neste documento são históricas.

Camadas ctx_23a0fb0ed56e continuam em implementação e integrador ctx_025ed6959295 mantém SDK exclusivo. Polo tem noites justificadas pelo acesso, mas apoios/poses/vidro/oclusão precisam de QA; coworking tem telas neutras, não conteúdo funcional pintado; foyer/ateliê/Pontes aguardam cartaz/peças/materiais condicionais. Aterro é parque do POI existente, sem manhã produzida ou missão nova; areia estreita atrás da mureta não equivale a partida detalhada.

Coordenador inspecionou cinema2/cine_quadro_portao_maior.png: encaixe na moldura aprovado amostralmente; texto de abertura no fluxo alternativo encaminhado para correção. Maré de Estrelas muda para sessão opcional de revisita/outro dia, não abertura anterior à missão; preservar Portão/Quando a rua acorda. A entrega final dos três quadros de Maré ainda é aguardada, fora do inventário97. Freeze/determinismo e QA final continuam pendentes; nenhum SDK foi iniciado pela documentação.

## Feedback posterior do usuário — em revisão, não aprovado

As comparações e capturas anteriores são histórico das versões entregues, não aprovação desta revisão. As frentes foram enviadas; nenhuma próxima versão foi declarada produzida. A contagem permanece 97 saídas documentadas e 21 fichas parcialmente atendidas/3 legados; não há fechamento de QA.

| Ponto | Feedback | Frente responsável | Próximo passo |
| --- | --- | --- | --- |
| republica-cozinha | A cozinha da República ainda parece vazia. | `ctx_5f233e1f0587` | Rever sinais de uso e composição; conservar identidade da mesma residência e estados de objetos. |
| copa-polo | A copa empresa_cafe tem dois micro-ondas, quadro vazio e falta de xícaras. | `ctx_5f233e1f0587` | Rever equipamentos, quadro e xícaras; comparar com a versão entregue e validar apoios/estados. |
| festa | A festa está sem pessoas e sem conteúdo nas telas. | `ctx_c50e343fe49c` | Rever presença e conteúdo de telas por evento, preservando personagens e continuidade com CGs. |
| coworking | As telas do coworking estão vazias. | `ctx_9a56a628d0ef` | Rever conteúdo visível nas telas por etapa; consulta em UI não encerra este feedback espacial. |
| onibus-letreiro | O letreiro do ônibus está ilegível. | `ctx_9a56a628d0ef` | Identificar o enquadramento/consumidor exato e revisar legibilidade do letreiro; não presumir revisão de todas as variantes já entregue. |
| cinema-publico | O cinema precisa de variante com público. | `ctx_c50e343fe49c` | Produzir/revisar variante de público coerente com o estado da sessão; não fixar presença em todos os usos. |

Após cada entrega, registrar versão e antes/depois, conferir consumidores e repetir o QA afetado. Uma substituição de arquivo não herda aprovação visual ou testes da versão anterior. Runtime, arte e áudio não foram alterados pela documentação.


## Estado vigente após seis pontos e revisão sonora

As filas e estados acima registram as respectivas etapas históricas. Copas internas e almoço exclusivo entregues; pauta Polo, material campus, apoio Saúde e exposição Aterro integrados e capturados; Pontes mantido por prova concreta. [Relatório seis pontos](../arte/producao-cenarios-2026-11-12/qa-seis-pontos-espaciais.md): 18/42, repetição almoço2/6, 26 capturas, lint17h30; [áudio independente](../arte/producao-cenarios-2026-11-12/revisao-final-audio-cenarios.md): P1 técnicos fechados, sem audição artística. Nenhum impacto novo em CG.

Etapas de produção, integração e verificação documental concluídas nos recortes descritos. **Única etapa coordenadora em andamento: consolidar arquivos compartilhados e realizar commit na main.** Não marcar concluída antes de o coordenador reportar o commit real. Limites: diurno, estático, sem campanha inteira/web e sem aceite artístico auditivo.
