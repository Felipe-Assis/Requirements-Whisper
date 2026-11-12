# Revisão de fechamento de conteúdo — 12/11/2026

A rodada **ainda não tem evidência suficiente para aceite integral**. As correções de ateliê/Pontes fazer, cozinhas, telas de trabalho, cinema público e refeitórios têm entregas documentadas; vários consumidores já foram integrados. Permanecem conteúdo de serviço em produção, presença de Celina e propostas P1 ainda sem fechamento demonstrado. A tabela completa abaixo preserva cada proposta, inclusive as opcionais, sem pedir nova geometria para cenários aprovados.

## Escopo, método e limites

Este documento e o JSON homônimo são os únicos arquivos alterados por esta revisão. Nenhum SDK foi executado, nem arte, runtime, HTML ou áudio alterado. O JSON registra horário UTC, hashes das fontes, scripts e 154 fundos do inventário atual, referências literais por arquivo/linha, candidatos de manifesto e os 67 pareceres. O pedido mencionava 148 fundos: o inventário passou a 154 com os seis refeitórios ocupados; continuam 67 famílias e exatamente 33 propostas extras específicas.

Busca estática distingue registros `image` de outras referências; não prova acesso dinâmico nem chamada executada. Os candidatos de manifesto são encontrados pelo caminho, não são aprovação automática. `Pendente de comprovação` significa que esta revisão não encontrou a evidência de fechamento necessária; não autoriza presumir que não há implementação. As propostas P2 decorativas podem ser mantidas sem execução quando o ambiente já tem identidade ou falta consumidor. TodoWrite não está disponível nesta sessão; a matriz abaixo registra o andamento.

O checkout está em edição concorrente. Hashes são um snapshot por arquivo, não uma transação atômica. Revalidar tudo que mudar depois deste relatório. Os testes antigos e as capturas anteriores não certificam os novos hashes. `qa-consolidado-runtime.md` declara aguardar estabilização e janela exclusiva; isso bloqueia o aceite final, não o avanço dos produtores.

## Pendências por prioridade

| Prioridade | Caminho / contrato | Evidência e próximo fechamento |
|---|---|---|
| P1 — aceite final | `qa-consolidado-runtime.md`, `manifesto-integracao-vida.json` | Último QA parcial é anterior à estabilização. Reexecutar suites combinadas, guardar captura com HUD/sprites/fonte ampliada, acesso, saída, load e rollback; relacionar captura ao hash. ANGLE2 Windows não certifica web. |
| P1 — serviço | `game/images/bg/cafe_casarao_dia.png` e famílias de cafés | Amostra independente ainda mostra vitrine vazia e balcão sem pessoa. Há backups de revisão em andamento, mas não manifesto final `correcao-vida-cafes` neste snapshot. Concluir variantes reais/atendente pelo produtor existente, sem duplicá-lo. |
| P1 — presença | `contrato-celina-runtime.md`, `game/story/favores/06_cineclube.rpy` | Há falas de Celina e contrato de seis sprites, mas busca `celina_preparo`/`celina_sessao` não encontrou integração. Entregar/mostrar responsável por etapa; ocultar em projeção e saída, sem figurante que a duplique. |
| P1 — conteúdo ainda não fechado | Famílias 13, 41, 43, 46, 51, 55, 60, 64, 65 da matriz | Demo day, laboratório, Farol, informações de recepção clínica/academia/galeria, mostra, sala comum Pontes e feira precisam de evidência por consumidor. Não declarar cumpridas por existir fundo ou diálogo. Algumas exigem camada, não edição da base. |
| P1 — mural confirmado vazio | `game/images/favores/bg/pontes_sala_manha.png` | Amostra mostra cortiça vazia. Esta é sala comum, diferente de `pontes_sala_fazer` já corrigida. Conteúdo comunitário fixo ou contextual ainda deve ser resolvido; plantas extras são opcionais. |
| P1 — estado factual a conferir | `game/scripts/mechanics/coworking_tela.rpy:45` | Projeção espacial usa PNGs fixos de métricas/Kanban/app; consulta ampliada usa estado vivo. Comparar ambos numa partida com escolhas divergentes. Não afirmar bug sem esse teste, mas não certificar equivalência só pela presença da projeção. |
| P1 — serviço textual restante | `vida-refeitorios.md` | O produtor declara cardápio do dia e devolução legíveis pendentes de camada. Comida/louça/atendentes já foram entregues; não pedir novos figurantes. |
| P2 — continuidade | `game/images/cgs/s4.png`, `escritorio_interior_festa.png` | Manifesto S4 descreve monitores apagados; fundo festa novo tem telas acesas. Testar transição narrativa/contracampo, não regenerar CG automaticamente. U2/J2 já têm revisão entregue: não repetir a pendência antiga como ausência atual. |
| P2 — apoios | `game/logic/favores_mundo.rpy:292`, ateliê/Pontes/cozinhas | Carretel já passou para `(875,449)`, portanto não está mais pendente de código. Falta captura com assento/mesa/objeto: ateliê declarou drift de cerca de 15 px; cozinha Polo tem menor apoio livre. |
| P2 — luz por acesso | `game/data/favores_mundo.rpy:52`–`:72` | Restam aliases noturnos por tint em academia, abrigo, galeria, sala comum Pontes, feira etc. Isso é fato do registro, não prova de acesso nem de luz errada em todas as cenas. Rastrear consumidor noturno antes de abrir produção; não reabrir todas as geometrias. |

## Inspeção visual independente

Foram abertas cinco imagens com `view_image`, sem geração ou edição. Os hashes vistos constam no JSON. Bandejão tarde ocupado: quatro clientes ao fundo, dois atendentes trabalhando, buffet e bandejas; circulação dianteira livre, sem cardápio legível. Copa Polo noite: exterior escuro, luz local, apenas um micro-ondas, louça e avisos legíveis; não há sol pintado sob tint. Coworking tarde: pessoas e interfaces diversas, fim de tarde bem marcado; não usar essa luz ao meio-dia por simples nome `tarde`. Casarão dia: vitrine ainda vazia no arquivo visto, sem atendimento. Pontes comum: quadro de cortiça vazio apesar de caixas/plantas existentes.

Esta amostra confirma presença/ausência visível, não perda histórica. Não foi feita comparação pixel a pixel de todos os originais: manter os 27 pares e as ressalvas do inventário, sem chamar toda ausência de remoção. Ateliê/Pontes fazer e cozinha têm originais/prompts/hashes nos manifestos de entrega; acervo de desenhos e ferramentas fixas não é resultado produzido pelo jogador. Peça, carretel narrativo, panela, bilhete e escolhas continuam camadas.

## Integração já constatada

`game/data/cenarios_novos.rpy:63`–`:81` registra refeitórios e escritórios ocupados. `scene_11_almoco_equipe` e `co_10_almoco` chamam refeitórios ocupados; múltiplas cenas Saúde/Compasso usam escritórios ocupados. A existência desses consumidores não valida todas as saídas/horários. `st_01_chegada:8` usa BOTAFOGO; URBANO fica compartilhado, sem impor destino fictício aos demais trajetos.

`game/scripts/mechanics/coworking_tela.rpy` implementa homografia e cartaz do foyer; `conteudos_localidades.rpy:112` chama o cartaz. Portanto a antiga afirmação de que existe somente consulta ampliada está superada para esses dois espaços. `06_cineclube.rpy:30` e chamadas `cinema_curta(publico=True)` integram público no evento, preservando bases vazias. A revisão final precisa cobrir também abandono, retorno e sessão comentada sem autorização; arquivo de filme entregue não basta.

O seletor de luz em `game/logic/cenarios_novos.rpy` usa noite a partir das 18h/antes das 6h e tarde a partir das 16h nas famílias pertinentes. Ele não concede acesso: biblioteca até 20h, laboratório livre diurno e aula noturna reservada têm gates próprios. Toda nova variante deve ser julgada junto do gate e do horário real.

## Documentação, capas e afirmações históricas

O HTML de auditoria agora informa 154/154, 67 famílias e explicita que inspeção não é aprovação. Não corrigir isso para 148. Seu aviso de arquivos mudados mostra que não há congelamento; conferir contagem/hash novamente após cafés terminarem. `coverage.current_hash_unchanged` e listas de mudança podem ter sido calculados em instantes diferentes: usar o snapshot deste JSON, não inferir consistência apenas pelos contadores.

`cafes.md` conserva uma seção histórica dizendo J2 incompatível; `cgs-cafe-entrevista.md` registra a atualização posterior de J2/U2 e variante noturna. `conteudos-localidades.md` conserva o limite antigo de ausência de projeção espacial; o código posterior já implementa foyer/coworking. Documentação deve indicar supersessão cronológica. O plano e a matriz histórica de 24 fichas não representam fechamento das 67 famílias e 33 extras.

Capas e PNGs de catálogo são evidências históricas, não recapturas dos novos hashes. Este worker não abriu o HTML em browser nem reinspecionou todas essas capas, portanto não certifica que representam a versão atual. O responsável documental deve comparar os caminhos/hashes da capa com a entrega final e atualizar somente as afetadas. Não publicar “tudo integrado/testado” antes da rodada consolidada.

## Critério de saída

Fechar P1 confirmados, ou registrar decisão explícita para os itens ainda apenas propostos; concluir a matriz de evidências das camadas. Depois estabilizar os hashes e executar QA pelo integrador exclusivo. P2 de identidade opcional não bloqueia por preenchimento estético: manter portas, luz, cores e geometrias aprovadas. Nenhuma proposta foi descartada silenciosamente; as 67 famílias e as 33 extras seguem individualmente abaixo.


## Matriz das 67 famílias

E = entrega parcial documentada; M = manter justificadamente; P = pendente de conteúdo ou evidência. Nenhuma linha tem teste final certificado nesta revisão. Caminhos, hashes e referências por linha estão no JSON.

| # | Família | Estado | Parecer / restante |
|---|---|---|---|
| 1 | Parque do Aterro | M | Manter base por ora: passantes são opcionais, sem consumidor novo obrigatório. |
| 2 | Bandejão universitário | E | Entregue serviço, comida e público em seis variantes compartilhadas com refeitórios; integrado por seletor. Cardápio/devolução legíveis continuam pendentes conforme vida-refeitorios.md. |
| 3 | Café térreo Casarão | P | Pendente serviço completo: amostra atual do Casarão dia mostra vitrine vazia e ninguém no balcão. Revisão de cafés em andamento; quadro cultural é opcional. |
| 4 | Café da esquina | P | Revisão de serviço em andamento, sem manifesto final correcao-vida-cafes no snapshot. Conferir todos os cinco horários/climas; cartaz de oferta opcional. |
| 5 | Café térreo Torre | P | Serviço/atendente em revisão de cafés. Menu discreto opcional; funcionamento aberto exige presença sem duplicação. |
| 6 | Fachada Casarão | M | Manter conforme proposta original: geometria e identidade já suficientes; não acrescentar preenchimento sem consumidor. |
| 7 | Reunião Casarão | E | Sala própria entregue e U2 atualizada; materiais de pauta são contextuais, sem prova de composição final. Aviso extra opcional. |
| 8 | Central antiga — legado | M | Manter conforme proposta original: geometria e identidade já suficientes; não acrescentar preenchimento sem consumidor. |
| 9 | Escritório Compasso | E | Variantes ocupadas e festa entregues; consumidores corporativos encontrados. Telas ilustrativas não provam estado factual do SGC; C1 usa camada própria. Planejamento/planta extra opcionais. |
| 10 | Copa interna Casarão | P | Base entregue; utensílios comunitários adicionais sem entrega comprovada. Refeição permanece condicional; escorredor/aviso opcionais. |
| 11 | Copa interna Torre | P | Base própria entregue; louça/aviso extra não comprovados. Manter geometria, não acrescentar atendente comercial. |
| 12 | Cozinha da República | E | Seis correções de cozinhas entregues; apoios de panela/bilhete reservados. Integração usa caminhos existentes; recaptura pendente. |
| 13 | Demo day / auditório | P | Pendente verificar gráfico de fundo contra avaliação real de st_18; UI de entrega existente não prova correção da tela incidental. |
| 14 | Copa Polo | E | Correção entregue: amostra noite mostra um micro-ondas, louça, café e avisos legíveis. Bancada disponível menor; recapturar props. |
| 15 | Fachada Polo | M | Manter conforme proposta original: geometria e identidade já suficientes; não acrescentar preenchimento sem consumidor. |
| 16 | Festa antiga — legado | M | Manter conforme proposta original: geometria e identidade já suficientes; não acrescentar preenchimento sem consumidor. |
| 17 | Festa Polo ativa | E | Público e telas entregues no caminho ativo. S4 descreve monitores apagados; validar transição da celebração, sem regeneração automática. |
| 18 | Escritório Polo cotidiano | E | Seis variantes ocupadas Saúde/Compasso integradas em cenas; preservar vazios explícitos. Materiais de trabalho entregues, mural extra opcional. |
| 19 | Sala médica antiga — legado | M | Manter conforme proposta original: geometria e identidade já suficientes; não acrescentar preenchimento sem consumidor. |
| 20 | Fachada Instituto | M | Placa/figurantes opcionais, manter acesso e arquitetura; pacientes não devem implicar procedimento ou lotação inexistente. |
| 21 | Quarto antigo — legado | M | Manter conforme proposta original: geometria e identidade já suficientes; não acrescentar preenchimento sem consumidor. |
| 22 | Refeitórios Polo/Torre | E | Serviço/utensílios/público entregues e seleção integrada. Menu textual ainda pendente; decoração muda entre vazio/ocupado, testar transição. |
| 23 | Arquivo | M | Manter conforme proposta original: geometria e identidade já suficientes; não acrescentar preenchimento sem consumidor. |
| 24 | Reunião Polo | P | Pauta e objetos são por etapa; não há prova final de composição na mesa/quadro. Extra decorativo não justifica regenerar sala. |
| 25 | Servidores | M | Manter com ressalva: adequação das canecas é P2; não é bloqueador do funcionamento. |
| 26 | Coworking | E | Telas/ocupação entregues, amostra visual confirma. Projeção integrada, mas coworking_tela_material usa PNGs estáticos; conferir correspondência ao estado da consulta viva. Sinalização extra opcional. |
| 27 | Terraço Startup | M | Manter ambiente social; consumo deve continuar condicional, sem nova decoração necessária. |
| 28 | Tela de conquistas / créditos | M | Manter conforme proposta original: geometria e identidade já suficientes; não acrescentar preenchimento sem consumidor. |
| 29 | Reunião Torre / CAB | E | Equipe Torre/CAB separados e entregues; verificar conteúdo legível por etapa e não antecipar decisão. Identificação de sala opcional. |
| 30 | Fachada Torre | M | Manter conforme proposta original: geometria e identidade já suficientes; não acrescentar preenchimento sem consumidor. |
| 31 | Calçada | M | Manter conforme proposta original: geometria e identidade já suficientes; não acrescentar preenchimento sem consumidor. |
| 32 | Entrada campus | M | Manter conforme proposta original: geometria e identidade já suficientes; não acrescentar preenchimento sem consumidor. |
| 33 | Hall elevador | M | Manter conforme proposta original: geometria e identidade já suficientes; não acrescentar preenchimento sem consumidor. |
| 34 | Escada Casarão | M | Manter conforme proposta original: geometria e identidade já suficientes; não acrescentar preenchimento sem consumidor. |
| 35 | Metrô | M | Manter conforme proposta original: geometria e identidade já suficientes; não acrescentar preenchimento sem consumidor. |
| 36 | Ônibus interior | M | Manter conforme proposta original: geometria e identidade já suficientes; não acrescentar preenchimento sem consumidor. |
| 37 | Trânsito dia antigo — legado | M | Manter conforme proposta original: geometria e identidade já suficientes; não acrescentar preenchimento sem consumidor. |
| 38 | Trânsito exterior ativo | E | URBANO e BOTAFOGO entregues; variante contextual st_01. Não exigir BOTAFOGO em tarde/noite sem mesmo percurso. |
| 39 | Biblioteca | M | Organização/orientação extra opcional; presença de bibliotecário/leitores condicionada a abertura, não aprovada apenas pelo alias. |
| 40 | Sala campus | P | Objetos pintados existentes devem permanecer; material didático contextual pendente de prova espacial. Poster acadêmico opcional. |
| 41 | Laboratório | P | Necessidade P1 de atividade/telas contextual permanece sem comprovação de entrega específica nesta rodada. Aviso técnico é opcional. |
| 42 | Praia / areia | M | Manter conforme proposta original: geometria e identidade já suficientes; não acrescentar preenchimento sem consumidor. |
| 43 | Central Farol atual | P | Equipamento/operadores de expediente permanecem sem entrega específica comprovada; não confundir central Farol com Compasso ocupado. |
| 44 | Atendimento clínico | P | Higiene/organização extra P2, manter ambiente sem inventar procedimento; não comprovada entrega adicional. |
| 45 | Validação Saúde | P | Material de validação por etapa, sem prova final de apoio; não pintar resultado na base. |
| 46 | Recepção clínica | P | Informação de atendimento P1 permanece a verificar no consumidor; recepcionista existente deve ser usada, não duplicada. Planta é opcional. |
| 47 | Sala vidro / entrevista Startup | M | Manter minimalismo fora da entrevista; documentos por cena, sem necessidade de reabrir arquitetura. |
| 48 | Casa de Joice | M | Manter: identidade doméstica existente suficiente; detalhe fotográfico opcional. |
| 49 | Quarto atual protagonista | M | Personalização extra opcional, fora hotspots; manter notebook/celular em camadas. |
| 50 | Estúdio academia | M | Manter equipamentos; versão noturna ainda tint no registro, validar apenas se consumidor real a exibir. |
| 51 | Recepção academia | P | Horários/serviço P1 sem entrega comprovada; Malu não deve ganhar duplicata pintada. Cartaz de aula opcional. |
| 52 | Abrigo Aterro | P | Material de exposição depende do favor; prova de composição contextual pendente, noite sintética exige consumidor confirmado. |
| 53 | Foyer cinema | E | Cartaz em perspectiva integrado via foyer_cartaz_mostrar; Celina ainda contrato sem sprites no código. Bilheteria extra opcional, testar cartaz e presença. |
| 54 | Auditório cinema: vazio/público | E | Três públicos entregues; evento usa publico=True, bases vazias preservadas. Filmes camada; QA final das escolhas, saída e oclusão pendente. |
| 55 | Balcão galeria | P | Acervo manter; informação de exposição/atendimento P1 sem comprovação espacial final, catálogo extra opcional. |
| 56 | Bancada galeria | M | Manter ferramentas; materiais extras opcionais, peça manipulável em camada. |
| 57 | Corredor galeria | M | Manter obras; legendas/orientação opcionais onde leitura da visita realmente exigir. |
| 58 | Jardim Joice | M | Manter conforme proposta original: geometria e identidade já suficientes; não acrescentar preenchimento sem consumidor. |
| 59 | Ateliê Mercado | E | Máquina/linhas/moldes/tecido entregues. Carretel integrado em (875,449), cadeira/peça por camada; recapturar apoio após drift declarado. |
| 60 | Salão da mostra | P | Exposição por evento permanece sem prova espacial final; preparação vazia legítima, ateliê não substitui salão. |
| 61 | Orla calçadão | M | Manter conforme proposta original: geometria e identidade já suficientes; não acrescentar preenchimento sem consumidor. |
| 62 | Fachada Pontes | P | Programação institucional contextual P2 pendente; não inventar evento. Geometria manter. |
| 63 | Pontes sala de fazer | E | Desenhos prévios e ferramentas entregues; sessão atual continua camada e não resultado antecipado. QA de apoio pendente. |
| 64 | Pontes sala comum / plantão | P | Pendente mural/atividade P1: amostra sala_manha tem cortiça vazia; não confundir com sala de fazer corrigida. Plantas extras opcionais. |
| 65 | Praça feira | P | Mercadorias/bancas abertas P1 pendentes de comprovação; Nair já fala no favor 04, evitar novo responsável duplicado. |
| 66 | Praça cotidiana | M | Manter conforme proposta original: geometria e identidade já suficientes; não acrescentar preenchimento sem consumidor. |
| 67 | Entrada República | M | Manter circulação vazia plausível; aviso/chaveiro opcionais. |

## As 33 propostas extras

Cada proposta abaixo conserva seu texto e recebe a decisão da família; a separação P1/P2 está no parecer, sem converter extra opcional em bloqueador.

### 2. Bandejão universitário

Proposta: Gravuras/vasos e materiais de serviço já entregues e reinspecionados, com identidade distinta por localidade; não solicitar novamente. Textos funcionais continuam pendentes.

Fechamento: Entregue serviço, comida e público em seis variantes compartilhadas com refeitórios; integrado por seletor. Cardápio/devolução legíveis continuam pendentes conforme vida-refeitorios.md.

### 3. Café térreo Casarão

Proposta: P1: vitrine com produtos, louça de serviço e cardápio próprio; P2: pequeno quadro de programação do Casarão, sem cobrir mesas.

Fechamento: Pendente serviço completo: amostra atual do Casarão dia mostra vitrine vazia e ninguém no balcão. Revisão de cafés em andamento; quadro cultural é opcional.

### 4. Café da esquina

Proposta: P1: produtos e xícaras no serviço; P2: cartaz de oferta e objeto de comércio de bairro, sem copiar a decoração do Casarão.

Fechamento: Revisão de serviço em andamento, sem manifesto final correcao-vida-cafes no snapshot. Conferir todos os cinco horários/climas; cartaz de oferta opcional.

### 5. Café térreo Torre

Proposta: P1: vitrine e louça de serviço; P2: menu e sinalização discretos compatíveis com o térreo empresarial.

Fechamento: Serviço/atendente em revisão de cafés. Menu discreto opcional; funcionamento aberto exige presença sem duplicação.

### 7. Reunião Casarão

Proposta: P2: aviso de reunião e material comunitário próprio do Casarão, sem copiar painel corporativo.

Fechamento: Sala própria entregue e U2 atualizada; materiais de pauta são contextuais, sem prova de composição final. Aviso extra opcional.

### 9. Escritório Compasso

Proposta: P1: materiais de trabalho próprios da equipe e telas funcionais; P2: quadro de planejamento, objeto pessoal e planta pontual onde houver espaço, sem repetir em todas as mesas.

Fechamento: Variantes ocupadas e festa entregues; consumidores corporativos encontrados. Telas ilustrativas não provam estado factual do SGC; C1 usa camada própria. Planejamento/planta extra opcionais.

### 10. Copa interna Casarão

Proposta: P2: xícaras pessoais, escorredor e aviso comunitário local; copa interna não exige atendente comercial.

Fechamento: Base entregue; utensílios comunitários adicionais sem entrega comprovada. Refeição permanece condicional; escorredor/aviso opcionais.

### 11. Copa interna Torre

Proposta: P2: louça organizada e aviso de uso compartilhado, sem duplicar eletrodomésticos nem transformar a copa em café público.

Fechamento: Base própria entregue; louça/aviso extra não comprovados. Manter geometria, não acrescentar atendente comercial.

### 12. Cozinha da República

Proposta: P2: louça pessoal, pano de prato e recado doméstico contextual; preservar utensílios já vistos e não duplicar panela/bilhete interativos.

Fechamento: Seis correções de cozinhas entregues; apoios de panela/bilhete reservados. Integração usa caminhos existentes; recaptura pendente.

### 14. Copa Polo

Proposta: P1: xícaras e aviso legível de uso; P2: pequeno detalhe pessoal da equipe. Conferir o que já entrou na revisão da tarde antes de pedir novas peças.

Fechamento: Correção entregue: amostra noite mostra um micro-ondas, louça, café e avisos legíveis. Bancada disponível menor; recapturar props.

### 17. Festa Polo ativa

Proposta: P2: decoração de celebração ligada ao evento e itens de serviço; pessoas/telas já entregues não provam composição aprovada.

Fechamento: Público e telas entregues no caminho ativo. S4 descreve monitores apagados; validar transição da celebração, sem regeneração automática.

### 18. Escritório Polo cotidiano

Proposta: P1: documentos de trabalho e telas da etapa; P2: mural da equipe e objetos pessoais discretos que identifiquem Saúde. Preservar bases vazias e o estado da missão.

Fechamento: Seis variantes ocupadas Saúde/Compasso integradas em cenas; preservar vazios explícitos. Materiais de trabalho entregues, mural extra opcional.

### 22. Refeitórios Polo/Torre

Proposta: Gravuras/vasos e materiais de serviço já entregues e reinspecionados, com identidade distinta por localidade; não solicitar novamente. Textos funcionais continuam pendentes.

Fechamento: Serviço/utensílios/público entregues e seleção integrada. Menu textual ainda pendente; decoração muda entre vazio/ocupado, testar transição.

### 24. Reunião Polo

Proposta: P2: pauta/quadro de projeto Saúde e material de reunião da etapa, sem antecipar resultados.

Fechamento: Pauta e objetos são por etapa; não há prova final de composição na mesa/quadro. Extra decorativo não justifica regenerar sala.

### 26. Coworking

Proposta: P1: telas e materiais do projeto já presentes precisam de continuidade; P2: sinalização do espaço compartilhado e objetos pessoais distintos, evitando decoração genérica repetida.

Fechamento: Telas/ocupação entregues, amostra visual confirma. Projeção integrada, mas coworking_tela_material usa PNGs estáticos; conferir correspondência ao estado da consulta viva. Sinalização extra opcional.

### 29. Reunião Torre / CAB

Proposta: P2: material de revisão/CAB e identificação de sala discretos, sem publicar decisão antes da cena.

Fechamento: Equipe Torre/CAB separados e entregues; verificar conteúdo legível por etapa e não antecipar decisão. Identificação de sala opcional.

### 39. Biblioteca

Proposta: P2: orientação do acervo e exposição pontual de leitura; manter silêncio visual e caminhos livres.

Fechamento: Organização/orientação extra opcional; presença de bibliotecário/leitores condicionada a abertura, não aprovada apenas pelo alias.

### 40. Sala campus

Proposta: P2: cartaz acadêmico e material didático contextual; preservar livros/mochila já pintados e não duplicar inventário.

Fechamento: Objetos pintados existentes devem permanecer; material didático contextual pendente de prova espacial. Poster acadêmico opcional.

### 41. Laboratório

Proposta: P1: identificação de equipamentos e materiais de atividade; P2: aviso técnico pertinente, sem confundir decoração com terminal utilizável.

Fechamento: Necessidade P1 de atividade/telas contextual permanece sem comprovação de entrega específica nesta rodada. Aviso técnico é opcional.

### 43. Central Farol atual

Proposta: P1: equipamentos e sinais de operação da central; P2: painel de turnos ou mapa funcional, distinguindo-o do escritório Compasso.

Fechamento: Equipamento/operadores de expediente permanecem sem entrega específica comprovada; não confundir central Farol com Compasso ocupado.

### 46. Recepção clínica

Proposta: P1: informação de atendimento e objetos de recepção; P2: quadro informativo de saúde e planta pontual. Não duplicar a recepcionista.

Fechamento: Informação de atendimento P1 permanece a verificar no consumidor; recepcionista existente deve ser usada, não duplicada. Planta é opcional.

### 48. Casa de Joice

Proposta: P2: selecionar apenas detalhe doméstico ou trabalho fotográfico que reforce a identidade de Joice; objetos existentes já sustentam o ambiente, não preencher por obrigação.

Fechamento: Manter: identidade doméstica existente suficiente; detalhe fotográfico opcional.

### 49. Quarto atual protagonista

Proposta: P2: livro, quadro/poster ou objeto pessoal coerente com o protagonista, sem inventar conquista nem ocupar área de interação; manter momentos solitários.

Fechamento: Personalização extra opcional, fora hotspots; manter notebook/celular em camadas.

### 51. Recepção academia

Proposta: P1: informação de horários/serviço; P2: cartaz de atividades e material de apoio. Não duplicar Malu.

Fechamento: Horários/serviço P1 sem entrega comprovada; Malu não deve ganhar duplicata pintada. Cartaz de aula opcional.

### 53. Foyer cinema

Proposta: P1: cartaz contextual e programação na moldura; P2: sinalização de sessões e detalhes de bilheteria. Verificar Celina antes de inserir atendente.

Fechamento: Cartaz em perspectiva integrado via foyer_cartaz_mostrar; Celina ainda contrato sem sprites no código. Bilheteria extra opcional, testar cartaz e presença.

### 54. Auditório cinema: vazio/público

Proposta: Manter identidade de sala de projeção; decoração adicional não deve disputar a tela. Público só na sessão adequada; conservar variante vazia.

Fechamento: Três públicos entregues; evento usa publico=True, bases vazias preservadas. Filmes camada; QA final das escolhas, saída e oclusão pendente.

### 55. Balcão galeria

Proposta: P1: informação da exposição e material de atendimento; P2: pequeno catálogo/folheto do acervo, sem cobrir peças ou interação.

Fechamento: Acervo manter; informação de exposição/atendimento P1 sem comprovação espacial final, catálogo extra opcional.

### 56. Bancada galeria

Proposta: P2: materiais de montagem/catalogação coerentes com o acervo, mantendo objetos manipuláveis distintos da decoração.

Fechamento: Manter ferramentas; materiais extras opcionais, peça manipulável em camada.

### 57. Corredor galeria

Proposta: P2: legendas e orientação de visita onde necessárias; preservar a leitura das obras, sem preencher toda parede.

Fechamento: Manter obras; legendas/orientação opcionais onde leitura da visita realmente exigir.

### 59. Ateliê Mercado

Proposta: Máquina, materiais e molde exposto entregues e reinspecionados; não pedir novamente estas adições. Outros detalhes só com necessidade contextual.

Fechamento: Máquina/linhas/moldes/tecido entregues. Carretel integrado em (875,449), cadeira/peça por camada; recapturar apoio após drift declarado.

### 63. Pontes sala de fazer

Proposta: Desenhos expostos e organizador decorado já entregues e reinspecionados, além dos materiais de trabalho coletivo; não confundir acervo com resultado do jogador.

Fechamento: Desenhos prévios e ferramentas entregues; sessão atual continua camada e não resultado antecipado. QA de apoio pendente.

### 64. Pontes sala comum / plantão

Proposta: P1: mural comunitário com avisos e atividades; P2: objetos de convivência e plantas pontuais cuidadas pelo grupo, preservando espaço do plantão.

Fechamento: Pendente mural/atividade P1: amostra sala_manha tem cortiça vazia; não confundir com sala de fazer corrigida. Plantas extras opcionais.

### 65. Praça feira

Proposta: P1: mercadorias e identificação das bancas abertas; vendedor trabalhando onde não há responsável existente. Não manter serviço em estado fechado.

Fechamento: Mercadorias/bancas abertas P1 pendentes de comprovação; Nair já fala no favor 04, evitar novo responsável duplicado.

