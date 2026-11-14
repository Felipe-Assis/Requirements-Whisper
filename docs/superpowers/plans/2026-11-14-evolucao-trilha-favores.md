# Plano de evolução da trilha dos favores e personagens

**Objetivo:** dar identidade musical às histórias opcionais e às relações, com instrumentais de estilos variados. A execução e geração do piloto foram autorizadas em 14/11/2026; a adoção artística de novas faixas continua dependendo de audição.

## Execução autorizada em 14/11/2026

### Continuação: seleção e integração das demais histórias

O autor escolheu Joice B, Feira A, Nara A e Sérgio A no piloto e depois
autorizou produzir e integrar oito famílias adicionais sem novo A/B nem
aprovação artística individual. Essa instrução prevalece sobre recomendações
anteriores de somente reutilizar Cineclube, Varal, Academia, Voluntariado e
Animais. A interpretação de gosto é por identidade e contraste entre temas;
não se presume preferência geral por novidade ou por um instrumento.

- [x] Instalar as quatro escolhas como famílias de história, mantendo arquivos originais.
- [x] Produzir Helena (Mostra/Prova), Jantar, Cineclube, Varal, Academia, Voluntariado, Animais e Campeonato, com receitas e pastas próprias.
- [x] Compartilhar o mesmo master aprovado de Joice e preservar ganho, mixer, silêncios e visita livre.
- [x] Atualizar coleção, audioteca instalada e evidências técnicas; registrar escuta humana não alegada e limites de cobertura.

A [audioteca final](../../catalogo/audio-favores.html) e o
[relatório de entrega](../../design/audio-favores-entrega-20261114.json)
distinguem quatro escolhas do autor de oito produções delegadas. Os checklists
históricos adiante retratam o planejamento anterior; o registro de execução
indica os percursos realmente exercitados e as verificações finais.

Registro permanente: [execução, decisões e limites](../../design/audio-favores-execucao-20261114.md).
O coordenador fixou os defaults: tocador como recompensa opcional após primeiro
favor concluído, com retirada posterior disponível; override até fim do dia;
silêncio narrativo suspende e retoma, encerramento limpa; tensão/celebração não
suspendem por si; coleção por partida com save/rollback, registrada desde antes
da aquisição por início real inclusive em mute. Menu, previews, skip e MP3
legados transitórios ficam excluídos. A alternativa de coleção persistent não
foi adotada. Estas decisões substituem as opções abertas descritas adiante.

O piloto revisado corresponde a seis candidatas em quatro comparações: Joice
cover e nova, Feira, Nara, Sérgio sintético e acústico. Nenhuma candidata é
instalada antes de decisão artística. As hipóteses e checklists históricos
abaixo não constituem declaração de execução ou audição; o registro acima e
suas evidências indicam a cobertura efetivamente verificada.

**Abordagem:** primeiro comparar o acervo existente com os roteiros em jogo; depois experimentar um lote pequeno de temas próprios, com entrada por história ou momento narrativo. A seleção continuará usando a direção contextual, o mixer e o crossfade existentes. O repertório abaixo é proposta artística a testar, não descrição de áudio escutado nem alteração já implementada.

## Diagnóstico da versão atual

- [Audioteca HTML](../../catalogo/audio.html): 44 músicas locais e amostras; o player isolado não reproduz volume, fades ou redução durante voz no jogo. Algumas amostras são propostas e não estão instaladas.
- [Guia de áudio](../../guia/audio.md), [bindings por fundo](../../guia/audio-por-fundo.csv) e [manifesto](../../../game/data/audio_local.json): já existem temas para feira, galeria, academia, Pontes, cineclube, jardim, varal, orla e Joice. Há portanto música para lugares opcionais, mas um mesmo lugar pode atender histórias e pessoas diferentes. Por exemplo, as salas da galeria usam `galeria`, a república usa `republica`, e as salas de Pontes usam `pontes` como vínculo base. Esse CSV não prova a música definitiva.
- [Resolvedor](../../../game/logic/audio_local.rpy): fundo, rota, label, atividade e momento podem alterar o resultado. Atividade tem prioridade sobre a música de lugar; em caso de prova ou projeção há silêncio deliberado. Os comandos antigos podem ser substituídos na interação seguinte. O resultado precisa ser conferido no jogo, não inferido só do nome da faixa ou do cenário.
- [Favores](../../roteiros/favores/README.md): 15 histórias implementadas, com etapas, retornos e ramificações. Não se deve generalizar os seis percursos principais já registrados para todas as atividades opcionais. A [validação anterior](../../design/audio-trilhas-entrega.md) também exercitou uma matriz de favores, mas isso não comprova que cada combinação musical tenha sido ouvida e aprovada.
- [Avaliação exploratória](../../guia/avaliacao-trilhas.md): CLAP comparou um único trecho central com descrições limitadas; não é escuta humana nem comprova gênero ou qualidade. Não usar essa classificação para descartar o repertório existente.

**Juízo de direção:** é razoável criar temas novos para diferenciar histórias, pessoas e momentos; a lacuna não é ausência total de música nos favores, e sim falta de evidência de identidade musical específica e de variedade percebida. O grau dessa lacuna deve ser confirmado em cena. Não é necessário compor uma faixa para cada aparição ou para cada personagem.

## Princípios artísticos

1. Tudo instrumental: sem letra, canto, coral, sílabas ou voz falada. Testar se a geração respeitou isso.
2. Associar instrumento a uma faceta ou relação observada no roteiro, não à origem, profissão ou aparência como estereótipo. Estilo espanhol é uma possibilidade musical a experimentar, não uma nacionalidade atribuída a alguém.
3. Preferir um tema de história que possa ser ouvido em mais de um encontro; criar variação íntima só quando a passagem justificar. Não acionar tema sempre que um personagem aparecer.
4. Manter espaço para diálogo: arranjo esparso, dinâmica contida, poucos elementos simultâneos, sem virada abrupta ou melodia aguda constante. Contrastes de gênero devem continuar legíveis em volume de fundo.
5. Preservar silêncios narrativos da prova e da exibição no cineclube, assim como as condições de projeção e pausas de conversa. Não transformar conclusão de favor em fanfarra; o sinal `favor_complete` continua separado.
6. Os estilos e instrumentos abaixo são hipóteses para audição em contexto. Não há promessa de que os arquivos atuais correspondam aos rótulos da tabela.

## Mapa de propostas por história

O vínculo citado é base documentada, sujeito às prioridades do resolvedor. A decisão de gravar uma faixa nova vem depois da comparação em cena.

| História e pessoas | Situação atual ou ponto de partida | Proposta instrumental para experimentar | Uso e cuidado narrativo | Prioridade |
| --- | --- | --- | --- | --- |
| Mostra · Helena | Campus/salas conforme fundo; conferir seleção em cada etapa | Piano leve e pizzicato de cordas, curiosidade e espaço | Preparar cartões e apresentar; reduzir ou manter o tema na conversa de devolutiva | Alta |
| Prova · Helena | Campus; evento pode ficar sem música | Retomar o motivo de piano da mostra em arranjo mais espaçado | Preparação e conversa após entrega; silêncio durante a prova | Alta, junto à mostra |
| Concurso · Joice | `joice`, `joice_noite` ou música do lugar | Violino lírico discreto e violão nylon, com textura de câmara | Experimentar durante criação e escolhas dela; não definir emoção por sucesso do concurso | Alta |
| Feira · Nair e Nina | Praça de feira: `feira` | Samba instrumental leve, violão, cavaquinho e percussão de baixa intensidade | Passeio entre mesas; comparação com `feira` antes de encomendar nova faixa | Alta |
| Jantar · Lia | República: `republica` ou `casa_noite`, conforme fundo | Samba-canção instrumental ou choro lento, violão e piano | Trabalho compartilhado e mesa; manter pausa de talheres sem preenchimento obrigatório | Média |
| Cineclube · Celina e Ademar | Foyer/sala acesa: `cineclube`; projeção/conversa têm regras próprias | Piano de cinema intimista e clarinete suave | Avaliar somente preparação/foyer; preservar ausência de música nos trechos de exibição e conversa previstos | Média |
| Varal depois da chuva · Iara | Abrigo: `varal` | Cordas dedilhadas e violino suave, pausas abertas | Arrumar a mostra e respeitar autoria; não dramatizar chuva | Média |
| Campus pelo avesso · Joice | Campus e lugar conforme percurso | Violino do motivo de Joice com piano espaçado, tratamento contemplativo | Passeio e seleção de imagens; evitar trocar música a cada foto | Média, junto ao tema Joice |
| Uma foto só minha · Joice | Casa, jardim ou lugar do passeio | Variante íntima do motivo de Joice, violino solo suave e violão | Retrato e conversa; não presumir romance ou publicação da foto | Alta, junto ao tema Joice |
| Portfólio · Nara | Galeria: `galeria` | Violão nylon com cores de música espanhola instrumental, sem palmas ou flamenco caricatural | Revisão do zine e das gravuras; associação é proposta criativa, não fato biográfico | Alta |
| Catálogo · Sérgio | Galeria: `galeria` | Eletrônica moderna discreta, sintetizador quente e pulso minimalista | Revisão e atualização; diferenciar da oficina de Nara no mesmo espaço, sem música de alerta para pendência | Alta |
| Academia · Antônio | Recepção/estúdio: `academia` | Percussão brasileira suave, baixo acústico e teclas abertas | Conversa sobre acesso e escolha; evitar trilha de academia competitiva | Média |
| Voluntariado · Aline | Salas de Pontes: `pontes` | Marimba ou percussão melódica com violão, balanço cooperativo | Planejar e retornar à oficina; não tratar equipe insuficiente como derrota | Média |
| Animais · Bento, Jujuba e Pingo | Salas de Pontes: `pontes`; `patio_animal` está no acervo; verificar se alcançável | Violão acústico, baixo suave e percussão orgânica | Conhecer animais e retorno; sem imitar latidos ou celebrar adoção inexistente | Alta |
| Campeonato · Tomás, Danilo e Renato | Aterro/orla conforme fundo; conferir no runtime | Samba instrumental contemporâneo com percussão leve e metais discretos | Organização coletiva e comunicação; não simular partida nem transformar problema de agenda em desastre | Alta |

## Primeiro lote experimental: quatro frentes

Produção futura, sujeita a revisão após a escuta do acervo atual. A revisão Fable abaixo atualiza as hipóteses das tabelas iniciais e prioriza reutilização e seleção por história:

1. **Joice:** comparar cover do raw atual com um master novo; escolher um único master para concurso, passeio e retrato, inicialmente variando apenas ganho. Corda friccionada em registro médio e contida, em resposta ao violão; variante íntima só após demonstrar necessidade.
2. **Feira:** samba/choro em 2/4 de pequena formação, cavaquinho líder e pandeiro suave. Usar ID novo e seleção pela história, preservando o salão do concurso de Joice que também usa `feira` hoje.
3. **Nara × Sérgio:** comparar nylon com tremolo/arpejo descendente para Nara e duas alternativas para Sérgio: eletrônica minimalista ou kalimba/caixa de música com piano abafado. São candidatas a testar, sem associação biográfica presumida.
4. **Sem geração:** experimentar `patio_animal` na história de Bento e seleção explícita por história para o Campeonato; verificar restauração do contexto ao sair antes de produzir novos temas.

Se o acervo atual já resolver algum caso, reutilizar a faixa e substituir essa candidata por outra prioridade. Depois do piloto, decidir um segundo lote entre Helena, Bento e campeonato, conforme diferenças percebidas. Nenhuma das associações é definitiva antes da audição.

## Segunda revisão: Fable 5.2, após Astra

Parecer recebido pelo Orca com identidade `claude-fable-5-2` confirmada pela sessão. Foi leitura de documentação e código, sem escuta nem execução do jogo. O [parecer completo](../../design/audio-trilhas-parecer-fable-5.2.md) preserva fontes, achados e alternativas. Esta seção prevalece sobre as hipóteses artísticas das tabelas iniciais onde houver diferença; todas continuam sujeitas à audição.

### Ajustes por história

| História | Direção após revisão | Motivo da decisão |
| --- | --- | --- |
| Mostra | Piano/pizzicato com três frases e final aberto; experimentar pulso ternário | Distinguir de `estudo` sem contagem regressiva; segundo lote. |
| Prova | Mesmo arquivo escolhido para Helena, com ganho menor fora do evento | Evitar geração redundante; conservar silêncio da prova. |
| Concurso | Master de Joice no trecho próprio da história; avaliar ganho baixo ou ambiência no salão | O vínculo do salão hoje é `feira`; composição sem regra de seleção não corrige isso. |
| Feira | Chave nova, 2/4 com cavaquinho e pandeiro contido | Não substituir globalmente `feira`, usada também no mercado. Excluir coro, apito e voz. |
| Jantar | Experimentar valsa brasileira/seresta em 3/4, piano e violão de sete cordas | Separar do pulso binário da Feira, mantendo pausa dos talheres. |
| Cineclube | Reavaliar a faixa atual antes de gerar; prioridade baixa | Respeitar distinção entre preparação, roda, projeção e conversa; não impor silêncio a toda conversa por generalização. |
| Varal | Reutilizar `varal` inicialmente | Harmônicos de violão podem repetir o acervo existente; buscar lacuna pela escuta. |
| Campus pelo avesso | Mesmo master de Joice, sem troca por foto | Tornar a identidade reconhecível fora do ateliê. |
| Foto de Joice | Mesmo master em ganho menor; jardim conserva sua identidade independente | Sem romance obrigatório e sem mudança de humor por descarte ou privacidade. |
| Portfólio | Nylon, tremolo e arpejo descendente, cor frígia leve como hipótese | Sem rasgueado, palmas, castanholas ou jaleo; conferir contraste no volume real. |
| Catálogo | Comparar candidata sintética com alternativa de kalimba/caixa de música e piano abafado | A bancada de reparos de Sérgio também oferece um vínculo acústico possível; sintetizador já existe no acervo. |
| Academia | Reutilizar `academia`, gerar só se a comparação revelar falta | A proposta anterior se aproxima do material disponível. |
| Voluntariado | Reutilizar `pontes` inicialmente | Marimba/violão pode duplicar a textura atual; sem som institucional de felicidade constante. |
| Animais | Testar primeiro `patio_animal` por história | Chave instalada sem ligação ao resolvedor no código revisado; salas compartilhadas com Voluntariado precisam de seleção própria. |
| Campeonato | Samba-rock/partido-alto com baixo líder, guitarra limpa em contratempo e tamborim esparso, sem metais | Separar da Feira e evitar fanfarra; hoje o fundo pode levar a `varal` ou `orla_parque`. |

### Identidade e reprodução do motivo

Texto de prompt não garante repetição de uma melodia. Começar por um master único de Joice; testar o mesmo arquivo nas três histórias com ganhos diferentes. Se houver variantes, usar cover desse master com referência e hash preservados, seguindo o mecanismo já usado em `tools/audio/music_variants.py`; o cover também não garante fidelidade nota a nota. O contorno de três notas ascendentes com última sustentada é uma hipótese composicional para o brief, inspirada nos movimentos da peça, e só será adotado se resultar musicalmente adequado.

Validar reconhecimento sem títulos entre ateliê, campus e orla, sem confundir com Nara/Varal nem depender de leitura romântica. Comparar no ganho de cena, com redução durante voz e ambiência. Usar três voltas completas para testar fadiga; experimentar 85–90 segundos de loop quando a duração real da atividade justificar. Registrar negativos específicos por gênero e conferir a ausência de vocalizações na audição.

### Seleção por história

O resolvedor atual não oferece uma tabela geral de favor para família musical. Planejar uma tabela pequena de ID/dono da história e, se necessário, etapa para faixa, preservando donos ao atravessar helpers. Não inferir história pelo último sprite ou pelo local: Helena e Joice compartilham `campus_sala` (binding `estudo`); Nara e Sérgio compartilham galeria; Aline e Bento compartilham Pontes; Copa pode compartilhar o abrigo do Varal.

A precedência futura precisa ser testada explicitamente: silêncio deliberado e projeção; override manual conforme política ainda a decidir; atividade de foco; momento dirigido; tema da história; vínculo do fundo. Antes de fixá-la, comparar com as prioridades atuais de tensão/celebração para evitar regressões. Nenhuma dessas regras está implementada por este plano.

## Revisão de identidade e contraste

Revisão independente do Astra, sem escuta nem geração. Instrumentos por si só não garantem diferença: cada proposta deve ter frase, pulso e textura próprios. Os desenhos abaixo são briefs para experimentação, não partituras prontas nem atributos biográficos dos personagens. Comparar também com as faixas já instaladas.

| História | Motivo, ritmo e textura propostos | Contraste e teste narrativo |
| --- | --- | --- |
| Mostra | Piano em três frases curtas, com resposta aberta de pizzicato; pulso leve | Não usar contagem regressiva. Comparar apresentação e devolutiva com a Prova. |
| Prova | Mesma célula de Helena em piano com notas retiradas e pausas maiores | Preparação não é tensão constante; prova em silêncio e retorno não é vitória automática. |
| Concurso | Motivo Joice: célula curta de violino em arco fluido, violão nylon com movimento leve | Sem crescendo de premiação; a versão de relato posterior respeita tanto presença quanto ausência. |
| Feira | Cavaquinho sincopado e violão em samba de pequena formação | Diferenciar da marcação de baixo e resposta dos metais do Campeonato; não premiar apenas quem leva um objeto. |
| Jantar | Choro lento de piano e violão, frases que respondem uma à outra | Diferenciar do cavaquinho da Feira; deixar a pausa dos talheres respirar. |
| Cineclube | Piano espaçado com resposta curta de clarinete, sem citar obra conhecida | Testar foyer, roda, projeção e conversa separadamente: o silêncio depende do momento e da regra do resolvedor. |
| Varal | Dedilhado com harmônicos e pausas, sem violino como elemento inicial | Distinguir do motivo de Joice; não impor clima de tempestade nem tirar a autoria de Iara. |
| Campus pelo avesso | Contorno de Joice em fragmentos curtos, piano entre as frases | Testar passeios e escolha de destino; descartar ou manter privado não exige música triste. |
| Uma foto só minha | Célula de Joice em violino contido, acompanhada de nylon com grande espaço | Testar passeio, café e descarte sem pressupor romance; o jardim tem arco independente. |
| Portfólio | Violão nylon com arpejo em alternância de registros e inspiração espanhola | Contrastar com a célula sintética do Catálogo; evitar clichês ou origem presumida. |
| Catálogo | Sintetizador quente com células regulares curtas e pulso eletrônico estável | Contrastar com Nara no mesmo lugar; não acelerar ou inserir bipes por haver pendência; testar bancada. |
| Academia | Baixo acústico e teclas abertas, pulso constante sem cadência de exercício | Diferenciar da textura livre de Animais; não presumir participação física de Antônio ou do jogador. |
| Voluntariado | Marimba em frases alternadas com violão e pausas, balanço leve | Diferenciar do Jantar e evitar som institucional excessivamente alegre; um plano adiado não é fracasso. |
| Animais | Dedilhado acústico espaçado, notas sustentadas e sem pulso obrigatório | Diferenciar da Academia e de Pontes; Pingo participa da cena, Jujuba é apresentada no conteúdo; sem fanfarra de adoção. |
| Campeonato | Samba contemporâneo instrumental com baixo marcado e respostas breves de metais | Diferenciar da Feira; sem torcida ou fanfarra de estádio, pois a atividade organiza comunicação e agenda. |

Para cada candidato, documentar contorno e repetição do motivo, papel de cada instrumento, andamento inicial apenas como proposta, densidade e energia. Na audição A/B, alternar trechos de duração semelhante, sem títulos visíveis, e verificar se a pessoa distingue Feira de Campeonato, Jantar de Feira, Nara de Sérgio e as versões de Joice entre si. Testar em cenário e diálogo, não aprovar com base na etiqueta de gênero.

## Proposta adicional: tocador como recompensa na Mochila

Requisito: objeto opcional recebido como recompensa depois do início do jogo; permite escolher uma faixa já encontrada e substituir a música automática. O momento e a forma da recompensa ainda precisam de decisão: não prendê-la a um evento tardio ou a uma única escolha recusável sem oferecer outra oportunidade equivalente. A coleção deve começar a registrar faixas antes da aquisição, para não perder as primeiras músicas da partida.

Decisões propostas para validar com o autor: coleção por partida, guardada com save/rollback; uma faixa entra quando seu início real é confirmado no canal de música, inclusive com mixer no zero, e não por mero catálogo ou seleção de contexto; o texto do jogo deve dizer “encontradas”, pois a percepção de escuta não é verificável. Excluir prévias e sons que não sejam trilha, ocultar nomes futuros e usar IDs estáveis. Enquanto o override estiver ativo, a seleção manual usa o mixer musical e crossfade existentes; oferecer claramente “Voltar à trilha da história”. Persistência da escolha, regras de silêncio deliberado e recompensa exata dependem das preferências do autor.

O item não altera energia, amizade ou resultado. Se os silêncios narrativos prevalecerem, suspender a escolha manual no trecho e retomá-la ao sair, sem perder a seleção; distinguir silêncio de prova e projeção das conversas da roda do cineclube, que têm regras próprias. Validar também saída para menu, acesso durante transição, carga de save anterior à aquisição, rollback, skip, canal de voz, mute e fim de partida. Não colocar a faixa no canal de efeitos nem executar chamadas de play ao redesenhar a tela.

O código atual pede dois cuidados específicos: `inventory_screen.rpy` contém cinco tiles de 200 px numa única linha e um sexto não cabe no painel, portanto planejar quebra em linhas ou seção própria com teclado e texto maior; `rw_audio_tick` atualiza a música em mudança de contexto ou ao detectar faixa legada, então limpar o override exige invalidar e recalcular o contexto atual, sem restaurar cegamente uma faixa capturada antes de uma mudança de cena. Conferir também os salvamentos e restaurações musicais de `intermissao_fluxo.rpy` e `agenda_semanal.rpy` antes da integração.

### Etapas futuras do tocador

A segunda revisão acrescentou estes casos ao contrato de implementação:

- Comandos `play/stop music` legados e `im_tocar_musica`/`im_restaurar_musica` passam fora do resolvedor. A seleção manual precisa ser reconciliada com o canal real nas interações, inclusive sem mudança de cenário, respeitando silêncios. Não basta invalidar o contexto ao fechar o tocador.
- Intermissão e agenda podem capturar a faixa manual em `im_musica_antes`/`agenda_musica`; depois de voltar ao automático não devem restaurar essa captura como autoridade. Recalcular pelo contexto válido.
- Classificar quatro caminhos antes de implementar silêncio: resultado silencioso do resolvedor, cue de fim de dia, comandos literais `stop music` e entrada no menu principal. Nem todo `stop` literal é uma pausa narrativa; levantar os trechos e sua intenção.
- A Mochila abre por `ShowMenu`: verificar no SDK se uma seleção salva nessa mesma visita permanece ao carregar. A validação deve cobrir o contexto de menu, sem pressupor que uma simples alteração de variável baste.
- Proposta de volume: a escolha manual continua sob ganho contextual e redução durante voz, além do mixer do usuário. Confirmar essa experiência no protótipo.
- Coleção da partida e coleção persistente entre rotas são alternativas distintas. O replay usa `full_restart`; apresentar ao autor a opção persistente, mantendo posse e override ativos por partida. Decidir também elegibilidade de menu, músicas transitórias legadas e desbloqueios em skip; não presumir que todas as chaves do manifesto sejam colecionáveis.
- Uma seção de objetos próprios em `favores_mochila_secao` é alternativa ao sexto tile; avaliar recusa de presente, troca e envio ao quarto, pois o tocador precisa continuar acessível sem se tornar objeto trocável por acidente.

Opções ainda abertas para o autor: aquisição por recompensa em encontro cedo com oportunidade posterior equivalente; rádio de Nair na semana 7 como gancho possível, não exclusivo; duração até desativação, fim do dia ou saída do lugar; silêncio suspender e retomar, ou outra política explícita. Fable recomenda fim do dia e preservação dos silêncios; Astra prefere player aberto como alternativa de menor risco, mas isso não atende sozinho ao override durante o jogo solicitado pelo autor. São recomendações em discussão, não decisões aprovadas. Não ampliar automaticamente suspensão para tensão/celebração sem esclarecer o alcance desejado do controle manual.

- [ ] Definir aquisição, duração do override e comportamento nos silêncios; fazer uma revisão separada da experiência e dos conflitos com a direção narrativa.
- [ ] Levantar locais onde a música efetivamente começa, incluindo menu e caminhos legados; determinar explicitamente quais compõem a coleção e como provar início, sem registrar uma mera intenção ou polling prematuro.
- [ ] Planejar estado da partida e IDs estáveis em `game/logic/`, acesso e layout em `game/scripts/mechanics/inventory_screen.rpy`, e recompensa narrativa em uma história alcançável; definir ícone e textos acessíveis.
- [ ] Adicionar testes de aquisição tardia e prévia, desbloqueio idempotente, save/load antigo, rollback, seleção, modo automático, pausa narrativa, mixer, intermissão e ausência de spoilers; exercitar no SDK com teclado e texto maior.
- [ ] Somente após decisões e testes integrar o objeto e sua documentação; este plano não implementa o tocador.

## Plano de execução futura

### 1. Levantar o que realmente toca

- [ ] Para cada uma das 15 histórias, registrar rota, etapa, fundo, marcador, faixa resolvida, ganho e duração aproximada de exposição, incluindo aceite, recusa, retorno e continuação quando existirem. Relacionar com a ficha em `docs/roteiros/favores/`.
- [ ] Executar ao menos um percurso representativo por história e verificar variações de local/horário e as três rotas quando alterarem o resultado; registrar observações e lacunas separadamente. Não inferir transições apenas de contadores de contexto.
- [ ] Abrir o [catálogo](../../catalogo/audio.html), identificar os arquivos instalados no [manifesto](../../../game/data/audio_local.json) e ouvir os loops completos em cena. Registrar o que funciona, o que é repetitivo e o que falta.
- [ ] Checar explicitamente `patio_animal` e os fundos de animais contra o resolvedor atual antes de concluir que a faixa toca ou está sem uso. Distinguir `ambience/onibus` e `ambience/metro` de músicas com nomes semelhantes.

### 2. Prototipar e escolher

- [ ] Usar os fluxos e diretórios já descritos em [produção de áudio](../../../tools/audio/README.md), após confirmar disponibilidade, licença, versões e recursos existentes. Criar plano de jobs separado, com IDs novos; não sobrescrever raws nem entregas existentes.
- [ ] Especificar por candidata prompt instrumental, instrumento líder, estilo, função narrativa, duração-alvo, seed, modelo/revisão, eventuais referências, hash e edição. Evitar nomes de artistas e imitação de gravações específicas.
- [ ] Gerar as quatro candidatas do piloto; registrar metadados e trechos de comparação. Conferir ausência de vozes, conforto espectral, emenda, pico e loudness; valores existentes de −20 LUFS são ponto de partida, não garantia de equilíbrio percebido.
- [ ] Ouvir A/B com a faixa atual no mesmo trecho do Ren'Py, incluindo fala e ambiência. Registrar aprovação, rejeição ou revisão e motivo por candidata. Preservar os arquivos anteriores; não aprovar pelo modelo automático.

### 3. Integrar apenas as escolhidas

- [ ] Acrescentar assets aprovados a `game/data/audio_local.json` e usar a direção existente em `game/logic/audio_local.rpy`; marcar momentos apenas onde a história precisa de mudança. Reutilizar `rw_audio_direct` se seu escopo atender ao caso; investigar persistência e restauração antes de ampliá-lo.
- [ ] Definir precedência explícita entre silêncio, momento da história, atividade e vínculo de fundo. Não usar presença de sprite, redraw, hover ou cada fala como gatilho. Devolver ao tema apropriado ao sair do favor ou retornar ao mapa.
- [ ] Atualizar `tools/test_audio_music_direction.py` e acrescentar casos proporcionais para entradas, saídas, exceções de silêncio, escolhas e prioridades; executar os testes relevantes em CPU. Não modificar saves ou IDs existentes sem necessidade.
- [ ] No SDK 8.5.3, testar as histórias com músicas aprovadas: entrada, conclusão, recusa, cancelamento, retorno, save/load, rollback, skip, menu, volume zero, fala e mudanças rápidas; rodar lint. Confirmar continuidade do mesmo arquivo e ausência de caudas presas.
- [ ] Atualizar a audioteca e o guia após integração, distinguindo candidato de arquivo instalado; arquivar metadados e fontes e conferir hashes. Registrar aprovação humana e pendências sem alegar cobertura completa de percursos não testados.

## Critério de conclusão

O piloto estará pronto quando os quatro casos tiverem comparação registrada em contexto, com arquivos e receitas preservados, decisão artística explícita e testes de integração aprovados para cada faixa efetivamente adotada. O plano completo permanece aberto até revisar as demais histórias; não é necessário gerar quinze temas se uma solução menor funcionar melhor.
