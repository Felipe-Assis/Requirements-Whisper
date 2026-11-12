# Novos cenários: composição e interação

Proposta documental de 11/11/2026. Base: `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`. **Nenhum cenário, POI, gate, custo, tela ou áudio foi implementado ou produzido por este documento.** As escolhas abaixo são propostas de direção para uma futura seleção; não declarações de acordo sobre roteiro novo.

Este documento define o que deve aparecer e como poderá receber personagens e interação. A fonte única de inventário, arquivos, variantes e quantidades é [novos-cenarios-integracao-rotas.md](novos-cenarios-integracao-rotas.md), da frente de fundos. Não contar um mesmo PNG de novo por aparecer numa transição, fachada, visita e catálogo.

## Objetivo e limites

Acrescentar praia ao nível da areia, laboratório didático, biblioteca de consulta, recepção e atendimento clínico com funções distintas. Planejar fachadas e deslocamentos que permitam reconhecer onde o jogador está, como chegou e que acesso possui. Preservar os fundos aprovados e as rotinas existentes.

A proposta parte da [direção de arte](direcao-arte-cenarios.md), da [auditoria de mapeamento](auditoria-cenarios-mapeamento-2026-11-11.md) e da [auditoria de composição](../validacao/auditoria-composicao-cenas-2026-11-11.md). O acabamento recente é a referência; não homogeneizar tudo em madeira dourada, clínica verde ou escritório cinza.

Não fazem parte desta seleção:
- substituir sala de entrevista/validação do Instituto ou S6 por recepção/consulta;
- mover prédio, marcador ou POI na cidade para acomodar uma fachada;
- criar enfermagem, corredor, estacionamento ou recepção de todo prédio sem cena que os utilize;
- migrar automaticamente favores da sala de estudo para biblioteca, ou o passeio da praça para areia;
- criar novos personagens, minigames, recompensas ou sistemas de navegação;
- pintar dados mutáveis, personagens nomeados, textos de UI ou resultados das escolhas no BG.

## Ligações reais que a proposta deve preservar

Fontes: [mapa_cidade.rpy](../../game/data/mapa_cidade.rpy), [cidade_aberta.rpy](../../game/data/cidade_aberta.rpy), [campus_rotina.rpy](../../game/data/campus_rotina.rpy), [joice.rpy](../../game/data/joice.rpy) e os dados de intermissão das três rotas.

| Local atual / endereço | Consumo atual | Ligação proposta e restrição |
| --- | --- | --- |
| `orla`, Botafogo | Ponto do calçadão na Startup; `favor_orla` usa mureta/banco | Areia como trecho adicional do mesmo lugar, se houver atividade/horário escolhidos. Não substituir a mureta e J2 orla por areia. |
| `predio_projeto`, Cidade Universitária | Equipe Saúde no3º andar; `campus_sala` e `joice_campus` no térreo, nas três rotas | Laboratório e biblioteca propostos como salas universitárias desse endereço, antes de considerar outro edifício no mapa. Não estabelecer andar definitivo sem conferir o roteiro. |
| Biblioteca das Palmeiras | Explicitamente fora de `MAPA_LUGARES` em `favores_mundo.rpy`; favores02/08 usam a sala de estudo existente | O nome não autoriza criar um novo ponto do mapa nem transferir essas histórias. Nesta proposta, “biblioteca universitária de consulta” é uma sala futura compartilhada. |
| `instituto`, Cidade Universitária | `ambulatorio` da Saúde; `cidade_instituto` é entrada pública sem acesso aos consultórios | Recepção e atendimento são novas vistas para trechos clínicos selecionados. Visita pública continua pública. |
| `casarao`, Botafogo | GranaGo no2º andar, sala de vidro e terraço; visita pública no térreo | Uma fachada do mesmo casarão, com acesso interno por escada. O café da esquina é outro lugar, `cafe_esquina`; não fundir as portas dos dois. |
| `torre_vertice`, Centro | Compasso12º, central3º, café térreo, refeitório2º, CAB15º, arquivo/servidores no subsolo | Fachada da mesma torre, com acesso vertical. Café público não concede acesso aos andares profissionais. |
| Campus geral | `transicao_campus.png` e deslocamentos a pé no bairro universitário | Reaproveitar a entrada/alameda atual. Não acrescentar uma quinta fachada independente “campus” só para contar outra chegada. |

Novas salas dentro do mesmo endereço podem reaproveitar a troca de sala existente; isso **não define** uma atividade nova, sua duração, custo ou gate. A futura integração deve selecionar o contexto no roteiro e depois preencher os dados correspondentes, sem usar alias como atalho semântico.

## Composição comum aos novos ambientes

### Câmera e áreas de interface

Escolher primeiro a câmera e os apoios; os retângulos clicáveis serão medidos no PNG final. As faixas abaixo são orientação no canvas lógico1920×1080, não hotspots prontos:

- Topo: preservar a faixa da HUD e os títulos. Rostos não devem depender do espaço atrás do relógio.
- Conversa: rosto, mãos em atuação e objeto-chave devem permanecer preferencialmente acima de y620. A caixa normal começa em728 e a ampliada em648.
- Exploração: o painel atual à direita ocupa aproximadamente x1260–1880,y190–900. Uma porta ou objeto situado ali precisa de outra composição ou de um atalho textual; não tornar invisível o clique.
- Piso, mesa e assento mantêm a mesma posição ao mudar fonte. Não levantar o personagem/animal quando a caixa aumenta; somente a interface muda.
- Uma conversa pode esconder o painel de exploração. Não tentar colocar simultaneamente todos os painéis, sprites e documentos no mesmo espaço.

São necessárias decisões explícitas de plano: fundo arquitetônico → pessoa de fundo → mobília que a encobre → objetos sobre o apoio → interface. Um sprite de corpo inteiro não ganha oclusão só porque há uma mesa desenhada atrás dele.

### O que permanece no fundo e o que fica separado

| Parte | Direção proposta |
| --- | --- |
| Arquitetura, piso e mobiliário estável | BG opaco; mesma geometria nas variantes do ambiente. |
| Frente de balcão/mesa que precisa encobrir alguém | Recorte/camada de primeiro plano correspondente à mesma base, apenas onde a composição exigir. Planejar antes da arte; não pressupor separação automática perfeita. |
| Item que se pega, empresta, entrega, guarda ou muda por etapa | PNG individual com alpha real e ponto de apoio medido. Reaproveitar a arte correta do mesmo objeto; não usar outro objeto narrativo como alias. |
| Monitor/TV/quadro | Carcaça estável; conteúdo narrativo e texto em camada/UI. Documento legível pode continuar em plano de inspeção já existente. |
| Pessoa nomeada | Sprite aprovado, presença e roupa da rotina. Figurantes públicos só discretos e não reconhecíveis como elenco. |
| Hover/foco | Pequena variação de brilho/contraste e rótulo curto; foco de teclado equivalente. Sem halo, contorno pulsante ou plaquinha permanente em todo objeto. |

A proposta não exige um PNG de hover para cada item: os padrões atuais de `imagebutton`, `focus_mask`, brilho e rótulo podem atender. A arte de portas não deve conter o destino em letras geradas. Legenda, estado “fechado” e nome da sala vêm da UI.

### Navegação

Reaproveitar lista de salas, retorno ao mapa, inspeção e atalhos dos interiores. Porta desenhada e desimpedida pode receber hotspot rotulado; onde a porta está fora de campo ou coberta pelo painel, usar atalho explícito. Não transformar janela/estante em porta clicável.

Saídas internas mantêm o endereço e os custos já definidos para aquela troca; a proposta não cria viagens ou cobra outra atividade ao fechar uma inspeção. “Fechado”, “sem reserva” e “acesso restrito” devem ter rótulo/motivo claro, sem desenhar uma porta visualmente aberta que pareça livre.

## Praia ao nível da areia

**Função e identidade.** Uma experiência de pausa junto à água, distinta do banco/calçadão da Orla de Botafogo e da praça universitária. Areia clara seca, faixa molhada mais escura, água azul/ciano e horizonte legível; vegetação/edificações distantes compatíveis com a mesma baía fictícia. Não trocar a baía por outra praia turística reconhecível nem inventar oceano aberto em todo ângulo.

**Câmera e planos.** Vista humana próxima da areia, levemente diagonal à linha d’água. Calçadão/acesso ao fundo numa lateral; centro com uma faixa de areia livre para pessoa em pé. Horizonte no terço superior, sem pôr a cabeça de todo sprite na linha do mar. Uma pessoa sentada ocupa uma zona própria de areia seca, com canga/apoio em camada se a cena usar; não rebaixar um sprite em pé e chamar isso de pose sentada.

**Interação e retorno.** Acesso de volta ao calçadão deve ser reconhecível pela mesma rampa/passagem. O mar não é um botão “entrar” sem atividade escrita. Uma pausa pode reaproveitar o contexto de descanso existente, mas a visita à areia exige escolha de cena e gate próprios. Não presumir convite de Joice nem alterar sua praça da semana7.

**Objetos e estados.** Base sem pertences do jogador pintados. Se usados, mochila, garrafa, canga ou lembrança ficam separados e obedecem à posse; um objeto perdido não surge em todas as visitas. Hover discreto só nos itens realmente examináveis, com ação “observar” distinta de “pegar”. Celular/foto consentida continua na UI/asset próprio; o BG não anuncia que uma foto foi guardada.

**Variantes.** Mínimo: tarde. Completo: manhã/tarde/noite. Mesma linha de costa, acesso e apoios; à noite a luz vem do calçadão, céu e reflexos, sem sol pintado sob filtro azul. Chuva não integra esta contagem. Enquanto só houver tarde, não prometer visita noturna ou temporal por recoloração.

**Som proposto.** Mar moderado, vento e ruído distante do calçadão. Consultar primeiro o ambiente existente de orla/parque; não duplicar trilha nem produzir “som de praia” nesta frente. Evitar ondas de praia oceânica se a vista representa baía calma.

## Laboratório didático de informática

**Função e identidade.** Sala universitária de aula/experimentação, não coworking GranaGo nem sala de servidores. Bancadas funcionais, computadores com cabos/junções discretos, cadeiras e iluminação neutra. Plástico, metal e laminado fosco devem se distinguir; não converter todas as mesas em madeira doméstica alaranjada.

**Câmera e planos.** Diagonal moderada ao longo das bancadas laterais, deixando corredor central de piso visível. Porta de entrada identificável à esquerda, fora do painel de ações. Estação de demonstração num plano médio com monitor suficientemente frontal; evitar uma mesa gigante cobrindo todo o primeiro plano.

**Pessoas.** Quem conduz a aula pode ficar em pé no corredor. Estudantes sentados ficam em estações laterais, atrás da borda frontal correspondente; monitor e mesa encobrem somente o que fisicamente deveriam. A altura/escala de cada plano precisa ser conferida com sprites reais. A necessidade de pose sentada própria deve ser registrada, não resolvida deformando ou cortando arbitrariamente um sprite.

**Interação e estados.** Uma estação focal é suficiente para examinar um exemplo. A atividade pode reaproveitar uma folha funcional da aula aberta ou a prévia do projeto realmente disponível, se o roteiro escolher esse uso. Não transformar todos os monitores em minigames. Estados propostos: sala aberta/fechada, estação disponível/ocupada e atividade em curso/concluída segundo o estado já existente da atividade. Não criar nota ou recompensa nova por decorar a sala.

**Assets e telas.** Monitor estável no BG, conteúdo de demonstração separado. Notebook, pendrive, folhas ou caderno só quando houver objeto/cena correspondente; nenhum inventário fixo extra sobre todo tampo. Telas incidentais podem ser discretas; a tela importante mostra a tarefa do momento, não o mesmo dashboard financeiro em todas as rotas. Se o ângulo impedir leitura, abrir a interface existente em plano legível.

**Variantes.** Mínimo: noite, em coerência com o uso universitário noturno a selecionar. Completo: dia/noite, mesma geometria. A variante noturna exige luminárias acesas e exterior escuro próprios, não sombra azul sobre raios solares. O mínimo não atende automaticamente uma visita diurna.

**Som proposto.** Ventilação/ventoinhas baixas e cliques/teclado pontuais, sem loops agressivos de digitação sincronizada. A frente de áudio decidirá se `estudo` e o acervo de computador já atendem.

## Biblioteca universitária de consulta

**Função e identidade.** Lugar de consulta e leitura, distinto da sala social de estudo e da biblioteca como prédio hipotético no mapa. Estantes com profundidade, classificação visual discreta, mesas de leitura e balcão de empréstimo/informação. Papel, tecido e laminado/madeira de uso universitário; acústica visual mais calma, sem copiar o coworking.

**Câmera e planos.** Corredor diagonal entre estantes, balcão numa lateral e uma mesa de consulta em plano médio. Porta/retorno visível à esquerda ou atalho claro se a câmera não a mostra. Reservar piso livre para uma conversa curta; não preencher cada parede livre com cartazes.

**Pessoas.** Atendente atrás do balcão, com sua frente em oclusão quando necessário. Leitor sentado na mesa lateral, com mãos/livro acima da caixa e tronco atrás do apoio. Um figurante distante não substitui um NPC da rotina nem torna obrigatória uma nova amizade.

**Interação e estados.** Selecionar um catálogo/coleção ou documento realmente relacionado ao roteiro; abrir a consulta existente ou uma folha legível, sem presumir mecânica nova de empréstimo. Estados possíveis: consulta disponível, documento em uso, coleção fechada e horário encerrado, apenas se a integração escolher esses casos. Retorno restaura a sala de origem sem consumir uma segunda ação pela inspeção.

**Assets e telas.** Livros decorativos podem ficar no BG; volume entregue/emprestado, documento escolhido, ficha ou anotações mutáveis ficam separados. Texto essencial, título e estado vêm da UI. Hover só em poucos pontos de consulta, não em cada lombada. Um computador de catálogo não mostra dados privados do projeto do estágio.

**Variantes.** Dia/noite nos dois recortes da matriz. Mesmos móveis, circulação e pontos de consulta. Luz de leitura localizada à noite, janelas coerentes e exterior sem pôr do sol obrigatório. Não produzir chuva só para completar uma coleção.

**Som proposto.** Ambiente de estudo baixo, páginas e passos esparsos. Reaproveitar o acervo de estudo após revisão; não adicionar sinal sonoro a cada hover.

## Recepção e espera do Instituto

**Função e identidade.** Materializar os trechos já escritos de recepção: cadeiras azuis, bebedouro, TV sem som, balcão com computador e telefone. Offwhite/verde-água discreto, piso lavável e metal/laminado; sensação de serviço em funcionamento. Não é a sala aprovada de entrevista/validação.

**Câmera e planos.** Vista a partir da espera, balcão diagonal em plano médio e circulação livre até a saída. Frente do balcão planejada como oclusão da recepcionista; área de visitante em pé ao lado, sem pôr a pessoa sobre o tampo. Cadeiras de espera no outro plano e rostos/mãos visíveis antes de648.

**Portas e acesso.** Diferenciar saída pública e passagem clínica. A primeira retorna à fachada/área pública; a segunda só aparece disponível quando o contexto de Saúde autoriza. As outras rotas não ganham acesso aos consultórios porque conseguem visitar `cidade_instituto`. A sinalização legível é uma camada, não uma placa inventada pelo gerador.

**Interação e estados.** Agenda/cadastro, telefone e papel são usados conforme as semanas 2/5 e a mentoria 3; não oferecem histórico clínico. Manter seleção de informação, fila e papel temporários em camadas. O estado “perfil sem agenda” não pode aparecer como “acesso concedido” no monitor decorativo. A TV permanece muda; não criar notícia ou resultado de projeto.

**Assets separados.** Carteirinha/ficha/papel do caso, tela de agenda e telefone em uso quando a narrativa focaliza, além de frente de balcão se necessária. Não transportar as coordenadas da prancheta/bloco/garrafa da sala atual para esta vista. Somente itens realmente usados precisam de hover.

**Variantes.** Mínimo: dia, com luz neutra que sirva aos trechos diurnos selecionados. Completo: dia/noite. Noite não significa ambulatório aberto a toda hora: disponibilidade é gate de roteiro, não o PNG.

**Som proposto.** Ambiente clínico existente, conversas indistintas baixas, telefone pontual motivado pela cena e ventilação. Não acrescentar TV falada ou anúncio de nomes. A seleção e mixagem pertencem à frente de áudio.

## Sala de atendimento clínico do Instituto

**Função e identidade.** Ambiente de consulta observada: posto clínico, cadeira de paciente e assento profissional, conforme as intermissões. Deve continuar reconhecível como o mesmo Instituto, com privacidade e espaço de uso. Não incluir maca/equipamento não requerido só para “parecer hospital”; a sala de validação/S6 continua sendo outra vista com outra função.

**Câmera e planos.** Posição de observador lateral, um pouco atrás do paciente, em diagonal para o posto. Mostrar a relação profissional–paciente–tela sem assumir que o protagonista está examinando alguém. Porta de saída visível numa lateral; mobiliário próximo não precisa formar uma barreira de largura inteira.

**Pessoas.** Profissional e paciente sentados têm assento e escala próprios; mãos/tela importantes ficam na faixa acima da caixa ampliada. Uma pessoa de pé ocupa piso lateral livre. Não posicionar sprites inteiros no mesmo plano do monitor e esconder o erro com a caixa. Poses que a biblioteca atual de sprites não suporta são dependência da futura seleção, fora da contagem de BGs.

**Interação e estados.** Acompanhar o caso escrito: formulário não salvo, papel HAD, erro, registro parcial ou “Salvo às10:42” são estados de etapas diferentes. Usar amostras fictícias e os artefatos/UI existentes quando correspondentes. A tela não confirma solução antes da escolha nem mostra o registro atual de uma oficina que não é a demonstração desta cena.

**Assets separados.** Conteúdo de monitor, papel/ficha e material manuseado; apoios medidos nesta nova câmera. Uma camada de mesa/monitor pode encobrir o corpo sentado onde necessário. Documentos permanecem legíveis em inspeção, sem exigir leitura de letrinhas numa tela oblíqua.

**Variantes.** Mínimo: dia. Completo: dia/noite, apenas para consultas autorizadas naquele horário. Não substituir globalmente o BG do POI `ambulatorio`; trechos clínicos novos entram e saem devolvendo o contexto original de exploração.

**Som proposto.** Ambiente clínico discreto e efeitos existentes motivados por telefone/teclado. Sem monitor cardíaco ou alarme permanente que o roteiro não contém.

## Fachadas: endereço, identidade e acesso

As quatro peças reais de `game/images/mapa/lugares/{predio_projeto,instituto,casarao,torre_vertice}.png` foram visualizadas. Servem de âncora de arquitetura, não de promessa de copiar uma miniatura isométrica como câmera da cena. A cidade-base2560×1440, suas âncoras e seus cliques permanecem intactos.

**Câmera comum proposta:** aproximação humana em três quartos, entrada e circulação reconhecíveis, céu/contexto suficientes para o horário. Usar marquise/caixilho/volumetria do mesmo prédio nos dois sentidos da viagem. Não mostrar apenas uma porta indistinguível nem exigir a torre inteira num ângulo sem leitura da entrada.

| Endereço | O que deve aparecer e continuar igual | Acesso, placas e relação interior |
| --- | --- | --- |
| Polo de Tecnologia | Bloco baixo de faixas horizontais de vidro/brises, volumes claros, entrada coberta e paisagismo do prédio do mapa. Manter escala de edifício universitário. | Equipe Saúde3º andar; sala de estudo/Joice no térreo. Placa de identificação e orientação em texto/UI. Uma porta de equipe não se torna entrada clínica do Instituto. |
| Instituto | Edifício claro de escala menor, janelas regulares e marquise lateral curva do mapa, bancos/vegetação e acesso público. | Entrada pública leva a orientações/espera autorizada; consultórios permanecem restritos. Relacionar a porta externa à recepção, sem transformar a sala S6 em saguão. |
| Casarão GranaGo | Fachada amarela, janelas/portas verdes arqueadas, ornamento e telha do casarão existente; terraço reconhecível na silhueta. | Térreo público, trabalho/sala de vidro no2º, terraço. Escada, não elevador corporativo inventado. Placa GranaGo em camada; café da esquina conserva seu endereço próprio. |
| Torre Vértice | Torre de vidro azul com estrutura clara, entrada térrea e escala vertical do mapa. Reflexos correspondem à rua/árvores, não a outro bairro. | Café/visitantes no térreo; catraca/elevador para andares do roteiro. Informar12º/3º/15º e subsolo pela UI quando pertinente. A miniatura é estilizada: não inventar fachada que negue os andares citados. |

Não escrever número de rua fictício sem decisão de roteiro. O “endereço” mínimo verificável é lugar+bairro+acesso/andar, usando os nomes atuais do mapa. Um trajeto até o Instituto não deve terminar diante do Polo, e uma visita ao café público da torre não deve pular a catraca.

NPC em pé fica no patamar/chão diante da entrada; alguém sentado em banco precisa do banco e da oclusão apropriados. Vaso, jardineira ou gradil em primeiro plano não deve atravessar o sprite. Pessoas de escala urbana podem aparecer distantes; nenhum NPC nomeado fica pintado permanentemente no prédio.

Estados de porta aberta/fechada, crachá/convite e informação de acesso são interface/contexto. Gerar folhas de porta separadas só se uma ação visível realmente exigir animação/oclusão; na proposta mínima, reutilizar hotspot/atalho rotulado. Nenhum PNG novo de porta entra na contagem desta rodada.

**Variantes e luz:** seguir exatamente a matriz da frente de fundos: completar os períodos dos quatro endereços sem nova câmera por horário. Vidro de dia reflete céu/rua; à noite, interior e luminárias locais ganham peso, sem manter sol refletido. Chuva de fachada não foi incluída; piso molhado só com estado de clima escolhido. Sons propostos usam campus/cidade e porta já existentes, conforme endereço; não há encomenda de áudio nova.

## Seis transições existentes: o que mostrar e o que não sugerir

Os seis PNGs atuais `game/images/bg/transicao_{onibus,metro,calcada,campus,elevador,escada}.png` foram visualizados. São câmeras existentes a reutilizar/completar; não seis meios novos.

O motor já constrói meio, origem, destino, minutos e hora inicial/final em [intermissao.rpy](../../game/logic/intermissao.rpy), função `_im_desl_info`. [mapa_screen.rpy](../../game/scripts/mechanics/mapa_screen.rpy) seleciona a imagem e oferece relógio, resumo e pular; com transições desligadas usa cartão. Esses dados continuam texto funcional, sem serem gravados na paisagem.

| Meio / base observada | Composição, materiais e reflexos | Hora, origem/destino e limite de uso |
| --- | --- | --- |
| Ônibus | Interior com bancos azuis, barras amarelas, passageiros anônimos de costas, corredor livre e janela lateral. Vidro combina reflexos internos fracos com exterior; metal e tecido respondem de modos diferentes. | A base atual tem luz baixa quente e baía visível. Dia/noite propostos preservam o veículo, mas o exterior deve caber no trajeto, sem fazer toda viagem passar pela orla. Origem/destino ficam no cartão. Não desenhar placa de linha inexistente nem mostrar ponte obrigatória para qualquer ida ao campus. |
| Metrô | Vagão cinza/azul, bancos laterais, barras, luz própria e túnel nas janelas; reflexos discretos das luminárias no metal. O desenho atual já separa esse transporte do ônibus. | Túnel escuro não significa noite. A mesma base pode atender vários horários; legenda/relógio informam o percurso. Mapa de estações só é incidental se não exigir leitura; não inventar estação/linha jogável nem outra variante apenas para escurecer um vagão fechado. |
| Calçada | Caminho arborizado em profundidade, mosaico, fachadas e sombra de árvore; pessoas pequenas com pés no chão. À noite, destacar pontos de luz motivados e céu coerente, sem apagar todos os detalhes. | O enquadramento atual é residencial e costeiro, não uma rua universal de qualquer bairro. Selecionar quando for compatível; se o contexto exigir outra rua, preferir cartão/trecho neutro à falsa chegada. Não acrescentar panorama único por par de bairros nesta matriz. |
| Campus | Portão/alameda, blocos universitários claros, palmeiras, pedestres e escala da entrada real. Manter piso, vãos e trajetória. À noite, janelas/luminárias e chão devem reagir à luz de modo localizado. | Usar para deslocamento universitário ou chegada geral, sem fingir que o portão é a porta do Instituto ou do laboratório. Legenda identifica o edifício/sala seguinte. Reaproveita a visão externa do campus, sem novo marcador/fachada adicional. |
| Elevador | A câmera existente é **saguão térreo com catracas e elevadores**, vidro/metal/pedra e acesso aberto da cabine; não é o interior de um elevador em movimento. A noite muda o exterior do saguão e o peso da luz interna. | Serve à chegada/acesso vertical da Torre. Para3º→12º/12º→15º, a versão mínima não deve fingir nova passagem pelo térreo: preferir o cartão existente ou uma decisão contextual equivalente. Uma câmera de cabine/corredor superior seria outra vista, fora desta contagem. Andar/direção por UI, não por números pintados. |
| Escada | Escada de madeira e azulejo, janela arqueada e porta de vidro do casarão; ligação de ambientes reconhecível. Veios, corrimão, reflexos do vidro e sombras dos degraus seguem a mesma fonte. | Dia/noite preservam a arquitetura. Não tratar uma escada interna como novo trajeto de bairro, nem repetir um térreo visivelmente incompatível ao ir ao terraço. Destino/andar são contexto; portas que aparecem no enquadramento precisam corresponder às salas selecionadas. |

### Clima e passagem do tempo

As variantes devem responder ao **horário do segmento**, não só ao horário de saída: noite não pode começar com sol pintado porque a viagem saiu à tarde. Se a duração atravessar um período, a futura seleção precisa escolher uma imagem compatível ou transição simples, sem prometer interpolação/geração dinâmica.

Chuva não está no lote acordado de contagem. Não adicionar gotas em toda visita porque Joice usou roupa de chuva em outra semana. Se um trecho exige chuva explicitamente, registrar essa dependência e selecionar a solução antes de usar uma base seca. A origem/destino e o estado narrativo determinam o contexto; a imagem não cria o clima.

Não colocar objetos clicáveis nem personagens de conversa sobre a tela modal de viagem. Ela continua mostrando passagem, não um minigame de transporte. Pular não muda o tempo cobrado, o destino ou a consequência.

### Som das transições

Apenas direção para a frente responsável: ônibus com rodagem/interior; metrô com trilhos/ventilação; calçada e campus com passos/ambiente do lugar; elevador com saguão/porta; escada com passos na madeira. Não tocar efeito de porta de metrô numa caminhada nem conservar mar em toda viagem.

O acervo `audio_local.json` e os efeitos/transições já ligados devem ser consultados antes de produzir qualquer recurso. Mixagem, fades e interrupção ao pular pertencem à integração de áudio. Este documento não altera bindings, arquivos nem o trabalho dessa frente.

## Qualidade da âncora antes das variantes

Os **9 PNGs existentes selecionados são inventário, não9 artes aprovadas**. Antes de derivar horários, cada base deve receber decisão visual de manter, refinar ou reconstruir. Reutilização nesta proposta é condicional a essa passagem; não reduzir um problema de desenho inicial a cor/horário.

Calçada, campus, elevador e escada continuam referências de qualidade aceitas pelo usuário. Conferir sua adequação ao novo uso não as classifica como desenhos ruins nem encomenda sua reconstrução. A decisão individual e as nove linhas auditáveis estão na seção7.4 da matriz de fundos.

Em especial, o ônibus pode precisar de **nova âncora desenhada**, além das variantes diurna/noturna. Conferir composição, perspectiva, acabamento, passageiros, leitura do trajeto e luz; se a base não passar, resolver primeiro sua substituição e só então derivar variantes da âncora escolhida. As descrições anteriores de câmera/materiais indicam a continuidade desejada, não obrigam conservar um desenho reprovado.

Preservar original e hash, referências, prompts e proveniência de cada substituição. Nada será sobrescrito nem produzido por este documento.

Na matriz única de fundos, **R=0–9 substituições condicionais nos caminhos existentes** (0 nos cinco locais novos,0–3 nas fachadas e0–6 nas viagens). O reuso efetivo sem nova arte será9−R. Isso não aumenta o número de caminhos no recorte: continuam17/27 caminhos novos e26/36 arquivos mínimos/completos. Porém as substituições geram trabalho adicional: comR substituições, haverá17+R ou27+R saídas a produzir, além de tentativas de geração/revisão que não equivalem a arquivos finais. R só será fechado após revisão visual; não encomenda reconstrução de todos os nove. Detalhamento e contagem continuam exclusivos da fonte de fundos.

## Matriz compartilhada de bases e variantes

Rótulos alinhados com a frente de fundos; os paths e a contagem auditável ficam em [novos-cenarios-integracao-rotas.md](novos-cenarios-integracao-rotas.md). “Mínimo” é um recorte de produção proposto, não autorização para abrir cenas em horários sem arte correspondente.

O recorte de produção também **não bloqueia ações já existentes**: consultas noturnas continuam com a sala legada aprovada enquanto as novas recepção/atendimento só tiverem dia. A integração futura deve escolher o BG compatível com o trecho, restaurando o contexto anterior; não aplicar falso filtro noturno nem fechar a atividade para compensar a falta de variante. Praia/orla e laboratório/sala de estudo continuam espaços distintos.

| Grupo | Recorte mínimo alinhado | Recorte completo / dependência |
| --- | --- | --- |
| Praia areia | Tarde | Manhã/tarde/noite |
| Biblioteca consulta | Dia/noite | Mesmo par |
| Lab didático | Noite | Dia/noite |
| Recepção Instituto | Dia | Dia/noite |
| Atendimento Instituto | Dia | Dia/noite |
| Polo | Reutilizar manhã/noite e completar tarde | Mesma câmera nos 3períodos |
| Instituto | Reutilizar tarde | Completar manhã/noite |
| Torre | Nova fachada manhã/noite | Acrescentar tarde |
| Casarão | Nova fachada manhã | Acrescentar tarde/noite |
| Ônibus | Novos dia/noite, mantendo a base existente selecionada | Mesmo conjunto; sem variantes por destino |
| Metrô | Reutilizar a base atual | Sem PNG novo neste recorte |
| Calçada | Reutilizar atual e completar noite | Mesmo conjunto |
| Campus | Reutilizar dia e completar noite | Mesmo conjunto |
| Elevador | Reutilizar atual e completar noite | Mesmo conjunto; cabine nova não incluída |
| Escada | Novos dia/noite, mantendo a base existente selecionada | Mesmo conjunto |

Na consolidação recebida da frente de fundos: **17 caminhos PNG novos no mínimo e27 no completo**, somados a9 caminhos PNG existentes selecionados, totalizando26/36 arquivos no recorte. Isso corresponde a7 novas vistas-base (5ambientes+Torre/Casarão) e8 vistas existentes candidatas a reutilização/revisão (6meios+Polo/Instituto); vista-base, variante e substituição não são a mesma unidade. Os9 arquivos existentes não estão aprovados em bloco; R é contabilizado separadamente no gate de qualidade acima.

Esses totais são a transcrição da matriz única, não uma segunda estimativa. **Não incluem** props, poses sentadas, máscaras de oclusão, conteúdo de tela, artefatos, áudio ou CGs. Portas/atalhos atuais exigem 0 PNGs novos neste recorte. O orçamento final deve apontar essas dependências separadamente antes de autorizar produção.

Paths propostos pela mesma matriz, todos ainda de planejamento: praia em `game/images/evolucao/cidade/praia_areia_{manha,tarde,noite}.png`; campus em `game/images/evolucao/campus/{biblioteca,laboratorio}_{dia,noite}.png`; clínica em `game/images/evolucao/interiores/saude_{recepcao,atendimento}_{dia,noite}.png`. Fachadas e transições usam os nomes fixados na seção7 do documento de integração: completar `empresa_exterior_tarde` e `fachada_instituto_{manha,noite}`, criar `{torre_vertice,casarao}_exterior_{manha,tarde,noite}` e as sete variantes de transição listadas ali. Não registrar esses arquivos como produzidos só porque o path foi definido.

## Ordem proposta e critérios de passagem

1. **Escolher o uso:** confirmar o trecho/atividade que cada nova vista atende, gate e horários; registrar o que permanece no ambiente atual. Um nome bonito de cenário não é um consumo no roteiro.
2. **Fixar identidade externa:** comparar os 4endereços às peças do mapa e às entradas internas. Aprovar câmera, placas em camada e acesso. Reutilizar as 6transições onde servem; registrar as incompatibilidades de contexto, especialmente saguão do elevador.
3. **Planta de composição sem arte nova:** marcar câmera, piso, assentos, porta/atalho, apoios e primeiro plano. Medir com os sprites reais e as interfaces310/390; definir se é possível reaproveitar pose ou se há dependência de elenco.
4. **Prioridade narrativa:** recepção/atendimento têm trechos clínicos existentes; depois biblioteca/lab/praia dependem da seleção de novas visitas/atividades. A fachada e a variante de acesso necessária a cada uma vêm no mesmo encadeamento, sem produzir um catálogo desconectado.
5. **Produzir somente a base escolhida:** futura geração via referências reais e bytes nativos preservados, uma imagem por arquivo; variantes depois de aprovar geometria e apoios. Nada está gerado por esta proposta.
6. **Separar o que muda:** itens, texto e telas; limitar camada de oclusão ao que uma composição concreta exige. Não prometer que image_gen entregará camadas perfeitamente alinhadas sem prova.
7. **QA visual e de interação:** antes/depois, máscaras/apoios, NPC em pé/sentado, texto normal/ampliado, portas, foco/hover, estados fechado/ausente e restauração ao sair. Conferir dia/noite juntos e as transições origem→trajeto→fachada→sala.
8. **Só depois integrar:** atualizar consumo e restaurar o contexto anterior, conferir save/pacote e áudio com seus responsáveis. Revisar apenas CGs que compartilhem uma sala efetivamente alterada; não refazer o lote de 17.

O próximo passo é revisão da proposta e seleção das cenas. Os documentos/HTML podem apresentá-la como **proposta**, mantendo separados “base existente”, “variante prevista”, “arte produzida”, “integrada” e “testada no motor”.
