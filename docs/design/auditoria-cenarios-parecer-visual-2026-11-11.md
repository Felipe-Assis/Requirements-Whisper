# Auditoria visual de cenários — parecer para planejamento

Data: 2026-11-11. Leitura dos PNGs na base única `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`. Parecer de arte, sem produção de imagens, alteração de runtime, HTML ou manifesto.

## Resultado principal

A diferença entre as referências boas e as fracas não se resume a quantidade de objetos nem a quente versus frio. As boas tornam legíveis **de onde vem a luz, como cada superfície responde e como o espaço pode ser usado**. A escada é bastante quente e continua convincente; o elevador combina interior âmbar com vidro e pedra frios. Trocar a cor geral não recuperaria essas relações nos arquivos mais fracos.

Priorizar na produção ativa: (1) distinguir os estados de uso do cinema, (2) resolver conteúdo funcional das telas, (3) dar uso e identidade à cozinha e à oficina Saúde sem encher o espaço. Os problemas de luz/material/profundidade de escritório_festa e transito_dia orientam o padrão de qualidade, mas o coordenador confirmou que esses dois caminhos são legados: não regenerá-los só para atualizar o inventário. Nos ambientes de trabalho, substituir o repertório repetido de pizza/barras por conteúdo ligado ao episódio. O coworking continua sendo boa referência de acabamento, mesmo contendo esse problema localizado nas telas.

Foram visualizados **21 arquivos reais** com `view_image`: as oito referências indicadas, os cinco fracos citados e oito extras variados do inventário de arquivos. A escolha não usou data de criação como critério de qualidade. Os hashes e dimensões fixam a amostra no final. Não foi feita inspeção SDK ou demonstração de hotspots em execução. O rastreio completo de aliases, filtros e estados pertence à frente de runtime; nenhuma dominante observada abaixo é atribuída a um filtro ou valor hexadecimal sem essa comprovação.

## O que aprender das oito referências boas

Intervenção **leve** nestas linhas significa preservar a base; não autoriza regeneração. Prioridade P3 = opcional/depois das lacunas funcionais; P2 = ajuste útil localizado. P1 = resolver na próxima produção do cenário. A prioridade não mede sozinho o risco técnico de substituir um arquivo.

| Arquivo | Evidência de qualidade a preservar | Ajuste possível e risco | Intervenção / prioridade |
|---|---|---|---|
| `game/images/bg/transicao_calcada.png` | Luz recortada pelas folhas; reboco, tronco, ferragem e pedra portuguesa diferentes; árvore próxima, pedestres médios e morro distante criam planos. Banca e fachadas dão identidade local. | Preservar percurso livre e escala dos pedestres. Não transferir para todos os lugares a mesma árvore/banca como decoração padrão. Risco baixo se apenas acabamento. | Leve, P3. |
| `game/images/bg/transicao_campus.png` | Entrada entre portões, guarita, bicicletas e fluxos de estudantes dizem como o campus funciona. Concreto claro, metal escuro e paisagem azul são separados sem excesso de brilho. | Manter alinhamento do acesso e espaço central; não ocupar a entrada com novo mobiliário. Risco médio se mudarem marcos de navegação. | Leve, P3. |
| `game/images/bg/transicao_elevador.png` | Aço tem reflexo direcional; vidro deixa ver rua e recepção; piso polido recebe reflexos alongados; cabine iluminada constitui foco quente dentro de hall neutro. Porteiro tem função, sem virar protagonista. | Preservar elevadores, catracas e corredor. Monitor escuro do balcão é plausível; não precisa ganhar gráfico para parecer detalhado. Risco alto ao mover acessos. | Leve, P3. |
| `game/images/bg/transicao_escada.png` | Desgaste discreto nos degraus, espessura do corrimão, azulejo, reboco e passagem lateral; luz da janela explica sombras e brilhos. Calor é motivado. | Preservar patamar e circulação; não esfriar toda a madeira para diferenciar o lote. Risco médio se escada/porta forem reposicionadas. | Leve, P3. |
| `game/images/favores/bg/academia_recepcao_manha.png` | Frente do balcão fosca, tampo com brilho suave, bebedouro metálico e piso com reflexo amplo são materiais distintos. Porta aberta revela estúdio, barras e equipamentos. | Preservar abertura, altura do balcão e ponto do bebedouro. Quadro vazio pode receber conteúdo separado; não é por si só falta de acabamento. Risco alto nos pontos de ação. | Leve, P3. |
| `game/images/favores/bg/academia_recepcao_tarde.png` | Mantém arquitetura e amplia a presença do sol; verde das paredes e azul dos pendentes sobrevivem ao calor. Sombras dão continuidade espacial. | Conservar posição dos equipamentos e a diferença manhã/tarde. Não usar a tarde como tratamento padrão de toda academia. Risco alto se variantes deixarem de casar. | Leve, P3. |
| `game/images/favores/bg/galeria_corredor_tarde.png` | Cobertura de vidro, estrutura verde, azulejos, vitrines, ventilador e abertura para a rua formam identidade. Piso conduz ao fundo sem virar espelho. | Banco, mural e entradas precisam permanecer reconhecíveis. Evitar pôr figurante exatamente no ponto destinado ao sprite/interação. Risco médio/alto nas portas e balcões ligados. | Leve, P3. |
| `game/images/bg/startup_coworking_tarde.png` | Mesas em diagonal, divisória de vidro, tijolo, cadeira estofada e piso separam planos. Pessoas trabalham ao fundo; a distribuição não é uma fileira de retratos. | Telas de notebooks e aparelhos repetem pizza/barras e círculos genéricos. Trocar só o conteúdo conforme tarefa/roteiro; reduzir saturação ou emissão onde a luz solar domina. Preservar mesas/janelas/área de sprites e correspondência com CGs Startup. | Leve, P2 para telas; P3 para base. |

## Cinco arquivos citados como fracos

### 1. `game/images/_deprecated/bg/escritorio_festa.png` — forte se reutilizado; legado, sem produção prioritária

**Diagnóstico.** Há bastante detalhe, mas a dominante esverdeada e o grão uniforme aproximam teto, parede, madeira e roupa em valores parecidos. A janela azul pouco separa planos; o bolo tem velas locais, mas a festa é visualmente menos convincente que o volume de balões sugere. Os quatro trabalhadores continuam dirigidos às telas, em vez de participar de uma ação festiva. Todos os equipamentos mostram variações da mesma linguagem de gráficos. A faixa inglesa pintada também fixa uma ocasião específica que precisa conferir com a cena usada.

**Melhorar.** Reorganizar valores e luz: claridade da janela com preenchimento neutro, sombra sob mesas/cadeiras/bolo e reflexos discretos no vidro. Variar acabamento de plástico, metal, tecido e madeira. Definir qual momento está sendo mostrado: preparação pode manter trabalho ao fundo; comemoração em curso precisa de atenção e gestos plausíveis do público, sem transformar figurantes em colegas nomeados. Conteúdo das telas deve vir da tarefa, ou equipamentos podem estar em descanso; não multiplicar gráficos decorativos.

**Preservar.** Organização do escritório, janelas, identidade festiva e pontos reconhecíveis de mesas/estante. Não retirar todo o calor, nem apenas acrescentar enfeites.

**Risco.** Alto: rostos de sprites podem conflitar com pessoas pintadas; bolo/mesa no primeiro plano entram na faixa de diálogo. Conferir uso efetivo e enquadramento antes de trocar. `escritorio_festa.png` e `escritorio_interior_festa.png` são nomes distintos: não assumir equivalência nem apontar uma CG para o outro automaticamente.

### 2. `game/images/favores/bg/republica_cozinha_tarde.png` — intervenção média, P1

**Diagnóstico.** A janela e a luz sob a coifa/bancada já dão fontes plausíveis; o problema não é ausência absoluta de iluminação. Armários, geladeira e parede recebem variações parecidas de azul/cinza, com pouca diferenciação de aço, esmalte, fórmica e reboco. A estante está totalmente vazia e quase não há sinais de uso compartilhado. Parece cozinha recém-instalada, embora o episódio trate contribuições, posse dos alimentos e passagem até a pia.

**Melhorar.** Dar reflexo amplo e contido ao metal, brilho menor ao tampo, sombra de contato aos aparelhos e variação material sem envelhecimento gratuito. Incluir poucos sinais permanentes de uso: escorredor, panos guardados, utensílios comuns, recipientes coerentes. A prateleira compartilhada precisa ser distinguível da comida privada. Alimentos, bilhete e tigela que dependem do estado narrativo devem continuar em camadas próprias, sem serem pintados como já disponíveis.

**Preservar.** Janela, geladeira, pia, bancada, prateleira e o corredor central. A cozinha pode ser modesta e bem cuidada; sujeira não é requisito de vida cotidiana.

**Risco.** Alto: o roteiro de jantar diz que a mesa extensível aberta bloqueia a passagem e precisa ficar recolhida; a produção deve tornar esse uso espacial plausível. Não colocar novas cadeiras/objetos fixos nessa passagem. Revalidar hotspots e sobreposições dos objetos da receita.

### 3. `game/images/evolucao/interiores/saude_consultorio_dia.png` — intervenção média, P1 para identidade; geometria condicionada

**Diagnóstico.** Duas mesas, cadeiras, estantes, livros, plantas e quadros botânicos são legíveis, mas a sala comunica estudo genérico. A textura clara se distribui de modo semelhante pelas paredes, tampos e estantes; faltam hierarquia de uso e evidências do trabalho específico. Já existe luz de janela e sombra no piso: apenas intensificar o sol não resolveria.

**Uso correto.** **Duas mesas são adequadas a uma oficina/sala de trabalho da equipe Saúde.** Permitem conversa, análise de materiais e notebook. Não há necessidade de converter este espaço em consultório de atendimento só pelo nome do arquivo. Uma futura recepção deve organizar chegada/espera/balcão; uma futura sala de atendimento deve organizar atendimento e privacidade. São usos diferentes e merecem projetos próprios, sem copiar duas mesas de oficina para todos eles.

**Melhorar.** Definir postos de trabalho e ponto de conversa, com poucos materiais confirmados: local do notebook, apoio para documentos e armazenamento que pareça usado pela equipe. Diferenciar tampo lavável, madeira, tecido e armário; sombras sob tampos e livros; luz natural neutra com preenchimento suficiente para sprites. Evitar converter plantas/quadros decorativos em única identidade da Saúde. Papel/prancheta interativos e documentos revelados pelo roteiro ficam separados da base.

**Preservar.** Se o piloto mantiver essa função, conservar duas superfícies de trabalho e circulação. A plausibilidade deve continuar estilizada, sem equipamento clínico inventado ou acabamento fotográfico. O piloto em discussão precisa ser decidido antes de redesenhar as CGs associadas.

**Risco.** Alto: reposicionar mesa, notebook, prancheta, janela ou armários pode quebrar ações e correspondência com S6. Não aprovar nova geometria isoladamente; comparar base, camadas, sprite e CG no mesmo enquadramento. Esta auditoria não escolhe entre propostas piloto nem muda alias.

### 4. `game/images/_deprecated/bg/transito_dia.png` — forte se reutilizado; legado, sem produção prioritária

**Diagnóstico.** Ônibus, fila de veículos, palmeiras e morro comunicam trânsito local. Contudo, textura/grão e contraste semelhantes tornam céu, vegetação, lataria e asfalto próximos em acabamento. O ônibus ocupa quase todo o primeiro plano sem ganhar reflexos proporcionais: os vidros são grandes massas azuladas e a lataria parece fosca como o papel. O plano distante tem menos diferenciação do que a calçada de referência. Faróis acesos de dia são plausíveis; não são erro por si só.

**Melhorar.** Separar borracha escura, metal pintado, vidro com reflexão do céu/vegetação e interior mais escuro. Reforçar contato pneu/asfalto e sombra sob o chassi sem bloco preto uniforme; escala e contraste dos carros devem recuar na fila. Variar temperatura local entre sol, céu e sombra, mantendo o dia. Dar leitura ao asfalto e borda da calçada, sem transformar a via em piso espelhado.

**Preservar.** Direção do percurso, tipo de ônibus, referência local e fila de tráfego. Nome de destino existente não autoriza inventar logotipos ou nova geografia.

**Risco.** Médio: é principalmente transição, mas a frente do ônibus, destino e rodas podem sofrer corte. Conferir o enquadramento final antes de mexer na câmera; não exigir faixa vazia para sprite se a cena não o usa.

### 5. `game/images/favores/bg/cine_sala_acesa.png` — intervenção média, P1 em conjunto com a escura

**Diagnóstico.** Poltronas, tecido, madeira, piso e luzes laterais já são plausíveis; não falta uma carga de objetos. A grande tela branca é o foco mais forte, mas sua contribuição às poltronas próximas é discreta. Comparada à versão escura examinada, permanecem praticamente iguais os plafons, arandelas e a luminosidade da sala; a mudança mais evidente é branco versus preto na tela. Isso diferencia o painel, mas pouco diferencia os estados de uso.

**Melhorar.** Fazer uma base de entrada/preparação com luz ambiente suficiente e tela não emissiva ou teste coerente com o momento. Para projeção, reduzir luminárias de sala, conservar balizamento da passagem e deixar a tela influenciar suavemente superfícies próximas. Não exigir feixe volumétrico com poeira como clichê. O roteiro já fornece o filme: portão, toalha, banca e ônibus; quando houver imagem projetada, escolher o quadro autorizado e o estágio correto, em camada própria se necessário. Não inventar filme longo, resultado ou gráfico genérico. Tela preta é válida para espera/fim; não deve representar automaticamente toda uma sessão em curso.

**Preservar.** Mesma sala, fileiras, corredores, moldura da tela e pontos de saída nas variantes. Paleta vinho pode permanecer; cinema não precisa virar inteiramente azul.

**Risco.** Alto: estado de sessão, público, saída e eventual conteúdo sobreposto têm que corresponder ao roteiro. O ramo de roda de relatos pede outra organização de uso; escurecer a mesma plateia não encena uma roda. Definir quais estados de arte/runtime serão necessários antes de produzir variantes.

## Oito extras variados do inventário

A seleção cobre institucional, faculdade, central e escritório, dois estados do cinema, Mercado e centro comunitário. Não é um diagnóstico de todos os arquivos de cada família.

| Arquivo / intervenção / prioridade | Melhorar | Preservar | Risco de hotspot, sprite ou CG |
|---|---|---|---|
| `game/images/bg/fachada_instituto_tarde.png` — leve, P3 | Diferenciar discretamente vidro, concreto e lataria em eventual manutenção; a função institucional é reconhecível pela entrada e veículo, sem precisar adicionar letreiro fictício. | Reflexos de árvores/nuvens, acesso, paisagismo e figuras em deslocamento dão escala. A luz quente tem fonte visível. | Médio: entrada/escada e pedestre próximo são marcos de navegação/composição; não tapar com sinalização nova. |
| `game/images/evolucao/campus/campus_mesa.png` — leve, P2 | Se a cena exigir menos calor, redesenhar relação sol/preenchimento na variante correspondente, preservando verde/azul. Separar a luz sobre o tampo de sua cor própria; não copiar objetos para outros interiores só para detalhá-los. | Mochila, livro aberto, térmica, canetas, quadro e jardim tornam estudo/convivência claros; materiais e planos são bons. | Alto: objetos pessoais separados não podem virar duplicatas dos pintados; quadro e mesa têm uso de exploração. Comparar J5_campus após alterações. |
| `game/images/_deprecated/bg/central_atendimento_tarde.png` — média, P1 nas telas | As estações e painel repetem gráficos de barras/pizza. Usar nos terminais a estrutura do atendimento/chamados realmente prevista, reservando métricas agregadas ao painel somente se a cena as justificar. Tratar emissão proporcional ao sol; não fazer monitores luminárias da sala. | Baias, headsets, equipe ao fundo e corredor dizem como funciona uma central. Luz de persianas e carpete são úteis; não esvaziar toda a equipe. | Alto: terminal/documento interativo e posições dos profissionais. Não pintar estados como Resolvido em todas as telas nem inventar dados operacionais. |
| `game/images/bg/escritorio_interior_tarde.png` — média, P2 | Separar o acabamento de madeira/plástico/tecido; trocar gráficos repetitivos por trabalho coerente com a tarefa. A forte presença de pôr do sol deve ficar no estado de horário apropriado. | Distribuição das mesas, janela, estante, cadeiras e quatro trabalhadores; o recorte de luz dá mais volume que em escritorio_festa. | Alto: manter correspondência com variantes e cenas/CGs de escritório. Não mudar todos os estados porque esta tarde é quente. |
| `game/images/favores/bg/cine_sala_escura.png` — média, P1, junto da acesa | O painel preto sozinho não estabelece projeção: teto e arandelas seguem muito presentes. Projetar estados de espera, exibição e fim; luz emitida só quando houver conteúdo. Roda de relatos não é variante de brilho. | Mesmas poltronas, moldura, corredores, público discreto e materiais da acesa. | Alto: casar a troca de estado com o conteúdo autorizado do roteiro; tela/cabine não são equivalentes por alias apenas. |
| `game/images/favores/bg/cine_foyer_tarde.png` — leve, P2 condicionado ao uso | Bilheteria com fechamento e moldura vazia podem ser estados intencionais. Se o foyer estiver recebendo a sessão, representar abertura/atividade compatível e cartaz real previsto, em vez de quadro decorativo genérico. Não adicionar vendedor se Celina/sprite já ocupa essa função. | Granilite com reflexo baixo, vidro canelado, madeira, vinho e luz da porta diferenciam o cinema. | Alto na porta da sala e na moldura do cartaz. Não mover entrada; manter área limpa para personagem e interação. |
| `game/images/favores/bg/mercado_atelie_tarde.png` — leve, P2 | Tecidos podem ganhar diferença de peso/transparência com poucas dobras; reforçar contato das rodinhas e cadeira. Acrescentar ferramentas somente quando forem permanentes e confirmadas; máquina coberta não deve revelar antes da ação um objeto dependente do estado. | Estrutura verde, telhado, vizinhança, araras e espelho identificam o Mercado e sua ligação com o salão. | Alto: espelho deve refletir o próprio espaço sem inventar protagonista; cadeira/mesa/peça e continuidade com a mostra precisam manter escala e posição. |
| `game/images/favores/bg/pontes_sala_fazer.png` — leve/média, P2 | Mostrar um uso discreto de montagem de cadernos quando a sessão estiver ativa: material confirmado sobre a bancada em camada/estado adequado. Cestos já dão organização; não encher cada banco com pessoa fixa. Dar à ferramenta acabamento distinto do tampo. | Parede turquesa, cerâmica, teto, janela/porta e prensa/ferramenta formam identidade própria. Sol de entrada e espaço frontal já funcionam. | Alto para bancada, ferramenta e materiais de sessão/reserva. Preservar percurso da porta; Aline pode aparecer por sprite, sem ser pintada em permanência. |

## Diretriz para a futura execução

1. **Luz motivada e preenchimento.** Identificar fonte principal por estado: janela/céu, pendente, luminária ou projeção. Desenhar sombra e incidência de acordo com ela; usar preenchimento para manter personagens legíveis na sombra. Manhã/tarde/noite devem mudar fontes e distribuição, não apenas cor geral. Pode haver material quente sob luz neutra e sombra fria em ambiente quente.
2. **Contato e materiais.** Reservar sombra curta aos apoios: pés, rodinhas, copos, aparelhos, livros e junções. Metal recebe reflexo mais direcional; vidro mistura transparência/reflexo segundo ângulo; madeira pode ter veios e brilho suave; tecido e reboco são mais foscos; asfalto, granilite, carpete e cerâmica não refletem do mesmo modo. Não uniformizar tudo com ruído de papel nem aumentar poros/realismo fotográfico.
3. **Planos e leitura.** Foreground enquadra, plano de atuação acolhe sprites, fundo explica o lugar. Variar valor, oclusão e contraste para dar profundidade; detalhes distantes podem simplificar. Não colocar contraste máximo em cada folha, monitor ou azulejo. Evitar mesa gigante no primeiro plano quando ela só bloqueia atuação.
4. **Identidade local e funcional.** Arquitetura, circulação e ferramentas têm mais valor que uma quantidade fixa de objetos. Azulejo na galeria, portões/bicicletas no campus, catracas no hall e materiais de produção no ateliê são sinais específicos. Não reutilizar plantas, livros e quadros botânicos como única solução para ambientes de profissões diferentes.
5. **População funcional.** Usar pessoas em tarefa: atender, caminhar, esperar, assistir ou trabalhar. Presença e lotação variam por horário/episódio. Priorizar figuras discretas em planos médios/fundos e reservar os papéis nomeados aos sprites. Sala vazia pode ser correta antes de uma sessão; gente pintada permanentemente pode impedir o estado vazio e a colocação do elenco.
6. **Telas com conteúdo definido.** Antes da produção, listar função do aparelho e conteúdo autorizado pelo roteiro. Distinguir terminal de chamados, material de trabalho, formulário, apresentação e tela de cinema. Onde texto exato importa, prever área e artefato/interface separados; não pintar informação canônica inventada. Equipamentos ociosos podem estar apagados. A emissão deve respeitar área/brilho e luz ambiente; um pequeno notebook de dia não colore todo o recinto.
7. **Espaço para atuação e interfaces.** Planejar corpos e expressões legíveis sem competir com pessoas pintadas; reservar suportes para objetos interativos. Provar caixa de diálogo de 310 e 390 px com sprites no tamanho real. Nas CGs, rostos, mãos de ação e objetos-chave precisam ficar visíveis com a maior caixa. Em fundos de exploração, o regime de UI pode ser diferente: não transferir a regra de CG cegamente aos hotspots.
8. **Enquadramento e continuidade.** Muitos PNGs da amostra são 1536×1024 (3:2). Um cover central para 16:9, sem outras transformações, corta 80 px nativos em cima e 80 embaixo; o resultado efetivo depende do alias. Conferir a câmera do jogo, não só o PNG completo. Preservar portas, balcões, quadros, mesas e pontos de apoio entre variantes; qualquer mudança nesses marcos exige revisar coordenadas/camadas e CGs relacionadas.

## Sequência sugerida de produção posterior

- Congelar inventário por uso real, incluindo arquivos antigos que ainda estejam ativos e variantes por estado. Usar o rastreio de runtime do outro parecer para distinguir base, filtro e alias; esta análise não autoriza substituir todos os caminhos homônimos.
- Especificar primeiro o conjunto cinema (preparação/projeção/fim e ramo roda) e a função da oficina Saúde. O diagnóstico dos legados de festa/trânsito serve como comparação; produzir tratamento equivalente apenas para destinos ativos que o rastreio apontar e que ainda precisem de revisão, preservando geografia e elenco.
- Tratar telas como uma frente localizada reutilizável por conteúdo, sem regenerar arquitetura boa. Executar cozinha e oficina com objetos condicionais separados, em vez de prender o enredo à base pintada.
- Aprovar cada fundo com o uso real: corte, sprite, diálogo e pontos de ação. Somente depois decidir se CG dependente precisa acompanhar mudança de arquitetura. Não redesenhar lote de CGs por uma mudança de paleta ou um piloto ainda não escolhido.

## Evidências da amostra

Visualização dos PNGs originais, sem processamento. Caminhos relativos à base canônica; SHA-256 dos arquivos lidos nesta auditoria. Os hashes são a referência da versão efetivamente examinada e podem diferir de revisões anteriores. Nenhum status de aprovação/integração foi alterado.

| Grupo | Arquivo | Dimensões | SHA-256 |
|---|---|---|---|
| boas | `game/images/bg/transicao_calcada.png` | 1536×1024 | `e5205f5f9d9d23eeb457db9dc37061e7890702381c4ebc4b5e58dc45d2eedeaa` |
| boas | `game/images/bg/transicao_campus.png` | 1536×1024 | `9754346fc89d5c3da94af417552fcdd0a30b86d20541e225a2d014624900de71` |
| boas | `game/images/bg/transicao_elevador.png` | 1536×1024 | `9db96a467cc5adeb5a4178b339815797a81b463fa9fb37e1a30bf58d617a79d7` |
| boas | `game/images/bg/transicao_escada.png` | 1536×1024 | `b833e103e4866ef26b610a86b0699d70e765a8736efe2c1ecd7a860d876ea442` |
| boas | `game/images/favores/bg/academia_recepcao_manha.png` | 1536×1024 | `6a9fbeda832beb407892e6cd95b5f6ca46351f8ea13b047d6769806cd289bd22` |
| boas | `game/images/favores/bg/academia_recepcao_tarde.png` | 1536×1024 | `cee0bd69846cd6d892b3f071056d5a0bd3ca873be31ea2ceb2700b6a89bd33e2` |
| boas | `game/images/favores/bg/galeria_corredor_tarde.png` | 1536×1024 | `c171effe99f53464e8040cece55d7e8505738c441fabb1b3e878bd0c007740d9` |
| boas | `game/images/bg/startup_coworking_tarde.png` | 1536×1024 | `5acfd65bf3e7745e3ec2b8a101cfaa38eda2b51f8bc1cddc3e6d1cfc0afcd7b5` |
| citadas | `game/images/_deprecated/bg/escritorio_festa.png` | 1536×1024 | `8e7b9dbaac2db034e76bf6ed95e5009a9561b6fcc06741925b427ff6cc61f999` |
| citadas | `game/images/favores/bg/republica_cozinha_tarde.png` | 1536×1024 | `7ed6a3837acf5178615c4c0693c9ab18a1605d9de1d8b489b45c9d01c5366140` |
| citadas | `game/images/evolucao/interiores/saude_consultorio_dia.png` | 1672×941 | `6b7ad2081c28f9728c77963541c195e82fafe8cbd2301e0ece7bd786e9c6e425` |
| citadas | `game/images/_deprecated/bg/transito_dia.png` | 1536×1024 | `9c224df48815c01dfc37fff85dd1e8debbc7c1551d89bf6fc0c88e9b4819a635` |
| citadas | `game/images/favores/bg/cine_sala_acesa.png` | 1536×1024 | `920c235dea3efcdd2ba1ea98e9b8a423310d0ca4f3019794a4e57ec8926881a0` |
| extras | `game/images/bg/fachada_instituto_tarde.png` | 1536×1024 | `90472f245374fa66f08c66191403eca905584d6e8dcde1086bc83c784ab2303b` |
| extras | `game/images/evolucao/campus/campus_mesa.png` | 1672×941 | `a7b67b597395edecf0678c8be2fa7e8e7c5515a2d8e8042c297c1d722d27cd25` |
| extras | `game/images/_deprecated/bg/central_atendimento_tarde.png` | 1536×1024 | `6d4fdbbf3130931786ab9da7afebc16b7fdc2df149c60d1f02432aeccbe191f5` |
| extras | `game/images/bg/escritorio_interior_tarde.png` | 1536×1024 | `fcbec3927ff2a5e8f77afa61910414a64d415a7e2c2bfd48a5dfe22049930e45` |
| extras | `game/images/favores/bg/cine_sala_escura.png` | 1536×1024 | `cbc0dde6e5e636e7863e0d91c35a76b9c636e5612adeafd3f32731bcd509b9f6` |
| extras | `game/images/favores/bg/cine_foyer_tarde.png` | 1536×1024 | `e74c7542d143c33c15f463808b43c2764745634911ff8be718df55e62d5b4ca1` |
| extras | `game/images/favores/bg/mercado_atelie_tarde.png` | 1536×1024 | `681b8241f49f56cc64e9d3134f694599e74df9030fd2a79666413d73ef35f164` |
| extras | `game/images/favores/bg/pontes_sala_fazer.png` | 1536×1024 | `ab69a0d443b52d33a1d9c2d8d88b921155ec93503812b743a66d90f16b83ea52` |
