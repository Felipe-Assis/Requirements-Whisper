# Regiões dos favores: lugares, interiores e estados

**Descrição para produção, 11/11/2026. Nada aqui está implementado.** Este documento orienta a geração de arte (Codex, `image_gen`) e a integração (Astra, Sol, coordenador). Ele não cria POI, sala, item nem estado no runtime. O inventário de cada arquivo, com caminho existente, faltante, prioridade e prompt, está em [`docs/arte/favores-producao.json`](../arte/favores-producao.json) e na [prévia do catálogo](../catalogo/sidequests.html#producao).

Fontes conferidas: [roteiros 01–14](../roteiros/favores/README.md), [recompensas](recompensas-favores.md), [navegação atual](sidequests-navegacao.md), `game/data/mapa_cidade.rpy`, `game/data/joice.rpy`, `game/data/backgrounds.rpy`, a base `game/images/mapa/cidade_base.png` (2560×1440, inspecionada por recortes ampliados) e as artes em `docs/arte/sidequests/`.

## Regras comuns de produção

- **Âncoras aprovadas prevalecem.** Os seis neutrals dos NPCs novos foram aprovados pelo coordenador em 11/11 como âncora: são copiados byte a byte, sem regenerar ou retocar; só expressões e roupas variam a partir deles, preservando idade, corpo e rosto. Conceitos de cenário com bom acabamento são editados, não refeitos, quando o problema é um elemento pedido ou vetado pelo roteiro.
- **Fato observado × inferência.** Neste documento, o que diz “na base” ou “conferido” foi visto no `cidade_base.png` ou em arquivo do jogo; nomes de bairro e coerências geográficas são inferências da cidade ficcional e não bastam para trocar uma arte boa.
- **Estilo C, sem invenção.** Fundos: paleta suave levemente dessaturada, textura de papel, perspectiva precisa, luz contida, figurantes de costas e sem rosto, **sem texto legível**. Referências obrigatórias: `docs/arte/referencias/estilo-c-escritorio.png` e um fundo do jogo do mesmo tipo (listado em cada lugar). Os três cenários conceituais de `docs/arte/sidequests/cenarios/` servem só de **layout**; a paleta deles é mais saturada e quente que a do jogo e deve ser trazida para a do campus e da casa de Joice.
- **Pessoas e objetos móveis ficam fora do fundo.** Todo elemento que muda com escolhas (placa, cartaz, luminária, chave no gancho, mesa extensível, peças no varal) é um sprite RGBA separado, com versão hover quando clicável. O fundo é desenhado com o espaço vazio correspondente, como já acontece com a prancheta do ambulatório (`saude_consultorio_dia.png` + `saude_prancheta.png`).
- **Formato.** Fundo RGB 1536×1024 (ou 1672×941, como os interiores evoluídos), exibido com `bg_cobrir`. Sprite de pessoa RGBA 1024×1536, figura com ~1490 px e pés a ~22 px da base. Objeto RGBA com margem, sem sombra no chão. Lugar do mapa RGBA recortado justo, largura indicada, perspectiva da base.
- **Horários.** Só os que o roteiro usa. Nenhum destino ganha noite: os favores acontecem nos blocos principais diurnos e as noites reservadas de aula/grupo não são ocupadas. Chuva só no varal (Aterro, depois da chuva forte) e como alternativa combinada da foto de Joice (café da esquina), sempre roteirizada, nunca clima global.
- **Slots de NPC.** Posições na tela de 1920×1080 seguem os transforms existentes (`left_zoom`, `center_zoom`, `right_zoom`). Cada fundo reserva chão livre nesses três terços; objetos clicáveis ficam fora da silhueta das pessoas.
- **Navegação.** Igual à atual: mapa → painel do lugar → **Entrar e explorar** → sala → **Outras salas · sem gastar minutos** (mesmo `lugar`) → **Objetos desta sala** → voltar. Salas do mesmo prédio não cobram viagem; trajeto entre bairros segue `MAPA_TRAJETOS`. Sala reservada (chave, cabine, mesa de artistas, estúdio, bancada) só aparece na lista com a reserva confirmada e a pessoa presente.

## Mapa: seis posições conferidas sobre a base

Coordenadas na base 2560×1440, as mesmas do estudo em `sidequests.js`. Verifiquei o entorno de cada ponto em recorte ampliado.

| Destino | Âncora | Bairro técnico | O que existe ali na base | Atenção |
| --- | --- | --- | --- | --- |
| Biblioteca das Palmeiras | 2190, 405 | `cidade_universitaria` | Edifício cívico baixo com colunata branca na ilha do campus, entre palmeiras e a orla norte. | O prédio já está pintado na base: o sprite do lugar deve sobrepor exatamente essa volumetria. Fica 200 px acima de `praca_campus` (2130, 690); balão para a **direita**. |
| Mercado das Oficinas | 1055, 1195 | `botafogo` | Prédio baixo de três andares ao lado do calçadão de pedras e da linha vermelha com parada. | A 105 px abaixo do `casarao` (1000, 1090) e a 170 px do `cafe_esquina`. Usar largura ≤ 200 e balão **abaixo**; testar sobreposição de rótulos no motor. |
| Cineclube do Centro | 950, 660 | `centro` | Quadra arborizada perto de uma praça com chafariz, entre blocos de escritório. | Balão à **esquerda**; a `torre_vertice` (1180, 600) usa o lado esquerdo do próprio balão, então conferir que os dois não se cruzem. |
| Galeria Estação | 1125, 760 | `centro` | Esquina de praça com chafariz e ipê, junto à linha azul do metrô. | 160 px abaixo da torre. Balão **abaixo**. Fachada baixa (2 andares) para não competir com a torre. |
| Academia Passo Livre | 700, 1000 | `laranjeiras` | Térreo de prédio médio na avenida com a linha azul. | 200 px abaixo da República (620, 800) e 280 px à direita da casa de Joice (420, 1030). Balão à **direita**. |
| Centro Comunitário Pontes | 350, 570 | `laranjeiras` (proposta) | Curva de rua que sobe o morro, sobrados coloridos de dois andares, ipês rosa, mata acima e a linha vermelha com uma parada logo à esquerda. | **Não** é o Caju industrial (1380, 270–360). A curva e a parada já sugerem a rua de acesso. Validar com Sol se `laranjeiras` (10 min da República) é o bairro técnico ou se a comunidade vira um bairro novo; até lá, nenhuma viagem com custo indefinido. |

Os seis sprites de lugar são **faltantes** (P1). Usar o mesmo pedido de `docs/arte/prompts/mapa.json` (maquete recortada, perspectiva ~30°, luz da esquerda, sem letreiros), com `cidade_base.png` como primeira referência e o recorte da posição como segunda.

## 1. Galeria Estação · Centro (roteiros 10 e 11)

**Exterior (lugar do mapa, P1; fundo de fachada opcional, P3).** Passagem coberta do início do século XX numa esquina da praça do chafariz: dois andares, arco de entrada com grade verde de ferro e claraboia, piso de ladrilho hidráulico avançando para a calçada, duas vitrines pequenas sem letreiro legível. Não é shopping moderno nem loja de luxo.

**Interiores.**

| Sala (`lugar` = `galeria`) | Função | Base existente | Produção |
| --- | --- | --- | --- |
| Corredor da galeria | Exposição de Nara (cenas 10.1–10.4) e passagem até o balcão de Sérgio | `docs/arte/sidequests/cenarios/galeria.png` (conceito, layout aprovado para estudo) | Refazer em estilo C mantendo o layout: expositor de gravuras à esquerda, banco e mural ao fundo, saída para a rua ao centro. **Remover do fundo** o expositor de gravuras e o cartaz do mural: viram objetos. Ventilador de pé à esquerda (o roteiro usa a ponta do cartaz batendo). Tarde. |
| Balcão da loja de Sérgio | Catálogo (11.1–11.4); expositor de consulta no retorno | Lado direito do mesmo conceito | Fundo próprio, câmera virada para o balcão: prateleira de estoque, telefone fixo, tampo **vazio** onde entram luminária, caixa de costura e vaso. Tarde. |
| Bancada de pequenos reparos | Reserva de 30 min com Sérgio (recompensa 11) | — | Faltante P2. Atrás do balcão: bancada com ferramentas presas no painel, luminária articulada, morsa pequena. Abre só com `sergio_bancada` reservada e Sérgio presente. |
| Mesa de artistas | Oficina com Nara (recompensa 10) | — | Faltante P2. Pode ser o corredor com a mesa dobrável montada (objeto) em vez de outro fundo. Preferir objeto. |

**Navegação.** Mapa → Corredor (entrada padrão) ⇄ Balcão (0 min) ⇄ Bancada (0 min, só com reserva). Nara e Sérgio não dependem um do outro: o balcão é alcançável sem conhecer Nara.

**Objetos separados.** Três obras de Nara autorizadas (ave grande, janela com sombra de varal, terceira obra), caderno dobrado com tinta violeta, marcador “Amostra: capa + duas páginas” (sem texto legível na arte; o texto é da interface), duas placas de abertura (tema / processo), zine *As casas acordadas* com clipe grande, caneta (existente). No balcão: luminária de haste flexível (com e sem; espiral de poeira no lugar vazio), caixa de costura com risco na tampa, vaso reparado, três cartões do catálogo, telefone, expositor de consulta em duas versões (catálogo: disponíveis/arquivo; vitrine: histórias com estados ao lado), folha dobrada do catálogo com anotações.

**Slots de NPC.** Nara em `left_zoom` junto às obras; Sérgio em `right_zoom` atrás do balcão (o tampo corta a figura na cintura, como a recepção da academia); protagonista não aparece.

**Horários.** Tarde (a passagem fecha ao anoitecer). Manhã opcional P3 se a agenda de Sol abrir a galeria de manhã.

**Estado depois dos favores.** Corredor: placa da abertura escolhida e legenda aprovada no expositor; sem favor, a exposição aparece com a composição decidida por Nara, sem crédito ao jogador. Balcão: expositor na versão escolhida; espaço vazio da luminária entregue no retorno; folha do catálogo some do balcão se aceita.

## 2. Academia Passo Livre · Laranjeiras (roteiro 12)

**Exterior.** Térreo de prédio residencial médio, porta dupla de vidro **no nível da calçada**, toldo verde-folha, vaso com espada-de-são-jorge. Sem letreiro legível.

| Sala (`lugar` = `academia`) | Função | Base existente | Produção |
| --- | --- | --- | --- |
| Recepção | Mural, banco de apoio, cartão de pedido (12.1–12.4) | `docs/arte/sidequests/cenarios/academia.png` (conceito; manhã fria) | Refazer em estilo C. Manter balcão à esquerda, bebedouro à direita, vão duplo central e a vista da janela (no mapa, de 700,1000 os morros do bondinho ficam a sudeste, então a vista é compatível). Retirar do fundo: prancheta, folha do mural, banco de apoio, mochilas e gancho (viram objetos). Variantes manhã e tarde (P1 tarde, porque a turma do quadro é às 16h). |
| Estúdio do grupo | Visita confirmada (recompensa 12) | Fundo visto pelo vão no conceito | Faltante P2. Colchonetes empilhados, barra de apoio, banco baixo, piso nivelado, sem aparelhos de musculação. Abre só com `malu_visita_confirmada`. |

**Navegação.** Mapa → Recepção ⇄ Estúdio (0 min, só na ocasião confirmada).

**Objetos separados.** Folha do mural em duas versões (“turma aberta” / “recebe novas pessoas mediante confirmação”, texto pela interface), tachinha, cartão de pedido, banco de apoio, mochilas no banco, gancho com e sem mochila, pote de comida com colher pequena (retorno), cartão de participação do grupo com espaço para carimbos (sem carimbo / com carimbos).

**Slots de NPC.** Antônio em `center_zoom` diante do vão; no retorno, **sentado no banco** (pose nova, P2). Uma pessoa do grupo, de costas ou só por fala.

**Estado depois do favor.** Folha corrigida, banco livre fora da passagem, mochila no gancho. Sem favor: folha original continua.

## 3. Centro Comunitário Pontes · ao pé do morro (roteiros 13 e 14)

**Exterior (P1, faltante).** Casa de esquina de dois andares na curva da rua que sobe o morro, com a mesma linguagem dos sobrados da base (telhado cerâmico, reboco pintado em verde-água desbotado, frisos brancos). Entrada pela rua, **rampa curta com corrimão** ao lado de três degraus, portão aberto, mural de avisos coberto por um beiral. Vizinhança residencial viva: roupa no varal de uma casa, uma pessoa de costas subindo a ladeira com sacola, ipê rosa, fios de poste. Sem pichação, sem cena de carência, sem cachorros soltos. Não é galpão nem área industrial.

| Sala (`lugar` = `pontes`) | Função | Base existente | Produção |
| --- | --- | --- | --- |
| Entrada / agenda | Mural do espaço, gancho de chaves no balcão | — | Faltante P1. Pode ser o próprio exterior com o mural em primeiro plano (uma imagem a menos). |
| Sala comunitária | Janela Aberta (13) e plantão do Pátio Animal (14), em horários diferentes | `docs/arte/sidequests/cenarios/centro-comunitario.png` (conceito) | **Editar**, P1, pelo que os roteiros pedem (não pelo nome do bairro). Manter mesa grande, mural à esquerda e parede verde-água. **Remover** o pátio com várias tigelas inox, cobertores e a pata pintada: a sala é ponto de conversa, não abrigo. **Acrescentar** a janela pedida em 13.1: começo da ladeira e roupa no varal de uma casa vizinha. Mesa e cadeiras ficam no fundo; os arranjos variam por objetos. Manhã (Janela Aberta) e tarde (plantão) como duas luzes, para o horário distinto ser legível. |
| Sala de fazer | Reserva com chave (recompensa 13) | — | Faltante P2. Bancada de papel, guilhotina manual pequena, prateleira de caixas de materiais, varal de secagem de carimbos. |

**Navegação.** Mapa → Entrada ⇄ Sala comunitária (0 min) ⇄ Sala de fazer (0 min, só com `pontes_chave_retirada` e Aline presente). Moradores passam pela entrada mesmo sem favor (figurantes de costas no fundo, não sprites).

**Objetos separados.** Faixa da oficina (dobrada / presa baixa), rolo de fita, quatro cartões de disponibilidade (três preenchidos sem dados legíveis + “pessoa extra” em branco), dois arranjos de mesa (oficina menor / dois turnos), caixa de aparas, caderno de capa amarela de Aline, chave com etiqueta e gancho (com/sem chave), caixa de lápis devolvida. Plantão: três folhetos, tigela de água ao lado da cadeira de Bento, cartaz do Pátio Animal (abertura e legenda em duas versões), cartão de contato, duas fotos autorizadas de Jujuba (artefatos), caderno de campo do Pátio Animal.

**Slots de NPC.** Aline em `center_zoom` atrás da mesa (atarefada) e depois sentada; Bento em `left_zoom` com Pingo **deitado** em `right` baixo, fora da passagem. Nunca os dois equipes na mesma recepção permanente.

**Estado depois dos favores.** Mural com turnos reais e adiamento quando houve; arranjo de mesa escolhido; gancho com ou sem chave; cartaz do Pátio com abertura/legenda escolhidas e nota na pergunta respondida. Sem favor: atividades públicas normais, sem cartaz revisado.

## 4. Cineclube do Centro (roteiro 06)

**Exterior.** Pequeno cinema de rua dos anos 1950 numa quadra arborizada: marquise curva sem letras, porta de vidro com moldura de madeira, cartazes sem texto. P1 no mapa; fundo de fachada P3.

| Sala (`lugar` = `cineclube`) | Função | Produção |
| --- | --- | --- |
| Foyer | Cartaz, fotografia, envelope, banco (6.2) e retorno | Faltante P1. Paredes vinho escuro, piso de granilite, bilheteria fechada, banco de madeira com fita numa quina (o banco é objeto). Tarde. |
| Sala de projeção | Sessão (6.2) | Faltante P1. Plateia de ~40 cadeiras vista de trás e de lado, tela grande; **duas versões**: tela acesa (com quadro do filme composto por cima) e tela escura. Figurantes de costas. |
| Cabine | Visita de 20 min (recompensa 06) | Faltante P3. Projetor, mesa de edição, rolos em latas; só materiais liberados aparecem como objetos. |

**Objetos e artefatos.** Cartaz “Quando a rua acorda” (versão de 12 minutos / corrigida / cartaz da roda), fotografia de Ademar com placa de rua, envelope de montagem, banco com fita, cartão de participante, programa da sessão. Quadros estáticos do filme ficcional (P1): portão de loja levantando; duas mãos estendendo uma toalha; banca de frutas; ônibus vazio virando a esquina; e, só para a versão longa, conversa na antiga parada.

**Slots de NPC.** Celina e Seu Ademar **só por fala** no primeiro corte (o catálogo já registra que não exigem pranchas novas). Acompanhante: César, Bia ou Kauã com sprites existentes.

**Estado depois.** Foyer com cartaz final e créditos efetivos; programa no quarto se aceito.

## 5. Mercado das Oficinas · Botafogo (roteiro 03; abriga o ateliê compartilhado)

**Exterior.** Mercado coberto pequeno de estrutura metálica verde e telhas, portão de enrolar aberto, bancas sob a mesma cobertura. Não é shopping. P1 no mapa.

| Sala (`lugar` = `mercado`) | Função | Produção |
| --- | --- | --- |
| Banca / ateliê compartilhado | 3.2 (peça sobre a cadeira, carretel, Nina) e convite do ateliê | Faltante P1. Mesa de corte, manequim, cadeira simples, araras, máquina de costura coberta. Tarde. |
| Salão da mostra | 3.4 apresentação (concurso ou mostra aberta) | Faltante P1. Mesmo galpão com praticável baixo, painéis de exposição, cadeiras do júri (sem pessoas definidas) e espaço da mostra aberta. Uma imagem, estados por objetos. |

**Objetos.** Regulamento dobrado, ficha do concurso, convite da mostra aberta, desenho original e desenho simplificado (o mesmo da peça de Joice já integrada; conferir com `images/evolucao/joice/caderno_colecao.png` para não criar outra peça), carretel coral, peça sobre a cadeira, manequim com a peça, etiqueta “Estudo em desenvolvimento” (texto pela interface), placa sem classificação, amostra de tecido presa ao recorte (recompensa).

**Slots de NPC.** Joice (existente, figurino `campus` ou `passeio`), Nina só por fala (o roteiro dispensa sprite exclusivo), visitantes de costas.

## 6. Biblioteca das Palmeiras · Cidade Universitária (opcional)

Os roteiros 02 e 08 funcionam na **sala de estudo existente** (`campus_sala_dia`/`campus_sala_noite`) e dizem explicitamente para não criar edifício. Deixo a biblioteca como P3: lugar do mapa sobre o prédio de colunata já pintado e um fundo de mesa coletiva com mural, só se a integração precisar separar a devolutiva de Helena do grupo de estudo. Até lá, nenhuma arte nova.

## Lugares existentes usados pelos favores

| Lugar | Roteiros | Fundo existente (caminho) | Falta |
| --- | --- | --- | --- |
| Sala de estudo do campus | 01, 02, 03, 08 | `game/images/evolucao/campus/campus_mesa.png`, `campus_noite_mesa.png` (o quadro branco serve para “COM CONSULTA”) | Objetos: caixa e três cartões da mostra, aviso da prova, folha corrigida, regulamento, marca de reserva na porta, suporte de três fotos. |
| Praça das Palmeiras / área do campus | 04, 08 | **Nenhum.** `fachada_instituto_tarde` mostra a fachada do Instituto com ambulância. | Fundo da praça P1 (banco, bebedouro, corredor de palmeiras), tarde; versão com mesas da feira P1; manhã P2 para o segundo passeio de 08. |
| Aceleradora Maré | 01 | `game/images/bg/demo_day_auditorio.png` | Persiana meio fechada, bases dos cartões, mural da Maré com foto da composição (objetos P2). |
| República das Amendoeiras | 05 | `game/images/bg/cozinha_noite.png` (cozinha pequena da casa, só noite), sprite do colega em `game/images/characters/amigo/` | Cozinha coletiva **tarde** maior (P1), coerente com os armários e a geladeira de `cozinha_noite`; porta da República (P2). |
| Parque do Aterro | 07 | **Nenhum.** O POI usa `transito_tarde`. | Abrigo com painéis baixos depois da chuva (P1); retorno com passagem livre (por objetos). |
| Orla de Botafogo | 09 | **Nenhum.** O POI usa `transito_tarde`. | Orla com banco, mureta e vitrine (P1 tarde, P2 manhã). |
| Café da esquina | 09 (chuva) | `game/images/bg/empresa_cafe_tarde.png` | Camada de chuva na janela (P3). |
| Casa de Joice | 03, 09 | `game/images/evolucao/joice/casa_{dia,tarde,noite,chuva}.png` | Copo de lápis e luminária da mesa dela; moldura da casa (objetos P2). |
| Jardim do prédio de Joice | 09 apêndice | Só o lugar do mapa `game/images/mapa/lugares/casa_joice.png` | Fundo do jardim de convivência com banco à sombra e vaso (P2); ponto de água com tigela entregue (objeto). |
| Quarto | todos (recompensas) | `game/images/evolucao/quarto/quarto_manha_base.png`, `quarto_noite_base.png` | Objetos de exibição na mesa e na parede, um por presente aceito (lista no JSON). |

## Inventário e acompanhamento da produção

O inventário de arte é gerado, não editado à mão: `python tools/build_favores_producao.py` (opcionalmente com a raiz do repositório como argumento; sem ele usa a pasta-mãe de `tools/`). O script descreve os recursos dos 14 roteiros, lê os manifests de entrega em `docs/arte/favores-gerados/*.json` (só a raiz da pasta; `historico/` e `qa/` ficam de fora) e reescreve `docs/arte/favores-producao.json` e o bloco entre os marcadores `PRODUCAO-FAVORES` de `docs/catalogo/sidequests.js`. Não altera imagens nem manifests dos produtores. Rode-o de novo depois de cada lote ou limpeza de QA.

Regras de leitura dos manifests:

- Cada entrada é uma variante com status próprio. Entradas `rejeitado`/`descartado` ficam no histórico e não contam como entrega.
- “Integrado” só com `integrado: true` ou `runtime_integrated: true`. Aprovado exige status ou revisão “aprovado” sem “aguardando”.
- Um recurso agrupado (expressões, roupa alternativa, cartões) só fica completo quando todos os destinos esperados existem; antes disso é **parcial**, com os arquivos faltantes listados. O status de um grupo completo é o da variante menos avançada.

Fases mostradas no catálogo, calculadas com o estado atual (não com o inventário inicial):

| Fase | Inclui |
| --- | --- |
| A gerar | faltante, conceito ainda sem cópia, parcial |
| Gerado · aguarda revisão | todas as variantes geradas |
| Aprovado · aguarda integração | todas as variantes aprovadas, nenhuma integrada |
| Pronto no jogo | arquivo existente reutilizado ou integrado |
| Sem arte | personagens só por fala |

“P1 ainda não integrados” soma as três primeiras fases dos recursos P1. Esse número só cai com a integração no Ren’Py; o andamento da arte aparece nas fases e na contagem de arquivos esperados e recebidos.

## Coordenação com os demais workers

- **Astra (narrativa):** confirme se cada cena usa o lugar desta tabela; diga se Nair, Lia, Guto, Dora, Iara, Celina e Ademar precisam de sprite ou ficam só por fala (o inventário os marca como “só por fala”, P3 para sprite).
- **Sol (lógica):** ids de `lugar` sugeridos `galeria`, `academia`, `pontes`, `cineclube`, `mercado`, `biblioteca`; bairro técnico de `pontes` a confirmar. Os nomes de estado citados aqui são os dos roteiros (`mostra_*`, `pontes_chave_*` etc.); a arte depende só de qual objeto mostrar, não de novos nomes.
- **Codex (imagens):** gerar pela ordem de prioridade do JSON; cada saída passa por folha de contato contra as 10 referências do elenco antes de ser copiada para `game/`.
