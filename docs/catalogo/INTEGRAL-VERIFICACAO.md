# Verificação do atlas integral

## Atualização do guia — 20 de novembro de 2026

O guia `integral.html` foi atualizado para o jogo `f176523c` (1.8.0-trilhas) e os relatórios até `c0dfffa8`. Entraram os capítulos **Finais, conquistas e opcionais**, **Novidades** (currículo e toque, passagem dos dias, campus, folha de critério e Trocado, Demo Day, ônibus e chamada, mixagem, mapa e chat), o quadro **Onde encontrar cada pessoa**, as **dez famílias de atividades**, abertura guiada e Preferências, acervo visual e sonoro com imagens e players locais, e a **Cobertura**. Corrigido o texto antigo de “treze lugares”: o cadastro tem 18, com a Subestação Caju restrita. Cenas, fichas e galeria existentes foram preservadas, com seus âncoras.

Conferências: as 58 cenas das três cadeias têm ficha; as 47 fichas do elenco têm âncora e linha no quadro; 640 referências locais resolvem; sem ids duplicados nem tags desbalanceadas; `check_game_guide.py --check` sem erros. No navegador (Chromium, servidor local encerrado depois), em desktop e 390×844: sem overflow da página, sem imagem quebrada nas seções novas, 11 players com metadados carregados, abertura dos blocos recolhidos e navegação por âncora. Nenhum erro de console. Safari/iOS e leitores de tela não foram testados.

O inventário de mídia (`integral-data.js`), a galeria (`localidades-data.js`) e a matriz de uso foram regenerados com `build_full_catalog.py` e `build_locality_catalog.py`; o inventário estava desatualizado em relação ao jogo. `check_catalog_preservation.py` já falhava antes desta alteração, com 3 divergências e 4 alterações a revisar (`intermissao.rpy`, `friends_data.rpy`, `tela_conquistas.png`, mudados depois da última revisão registrada); o contrato não foi alterado. Não houve playtest nem execução do jogo para este guia.

## Histórico anterior

## Estado mais recente

Runtime final `a52dd6d` integrado na main. A global canônica de `1709f7c` passou com 323 casos/1.393 asserções/572 hooks/31 suítes, em 919,279 segundos. Essa execução antecede o último patch de relógio. Depois dele, as três rotas completas passaram em 3 casos/36 asserções/7 hooks, em 192,353 segundos, além dos seis testes diretos Python. O build final passou com lint sem avisos e ZIP validado: SHA-256 `4cc083b6d8d0e63e9bee9669022e5ba226329c250779187aac667c60e2d0faf0`; 899 arquivos de jogo conferem byte a byte com o canônico, além dos dois metadados oficiais do SDK.

A fotografia final foi regenerada diretamente no checkout canônico. Dois processos consecutivos de `build_full_catalog.py --check` passaram. O inventário aponta para `a52dd6df5b39971fea419c2b326fe55c3772fb8d`, contém 42 fixtures verificadas e quatro capturas do notebook, com zero aliases sem caminho resolvido. Os 202 testes Python passaram no canônico; após os dois ajustes de metadados abaixo, os 23 testes completos do catálogo também passaram. A preservação estática retornou PASS em 508 verificações, sem erros ou desvios.

Firefox 159 headless abriu o arquivo canônico offline e verificou revisão, 42 fixtures, quatro notebooks, filtros das três rotas, 18 poses, três capturas do mapa, galerias e modais com imagem 1920px. Os processos próprios foram encerrados. Chromium complementou o viewport exato de 390×844, abrindo uma captura do notebook e fechando por Esc; não houve erro de página, imagem carregada quebrada ou overflow. O viewport reduzido real do Firefox foi 500×759, sem ser apresentado como 390px.

O fechamento encontrou dois problemas somente no gerador: `documents[].bytes` variava entre LF e CRLF apesar do digest normalizado; a injeção da agenda de Joice iterava um set e variava a ordem serializada entre processos. O campo de tamanho, sem consumidor na UI documental, foi removido só dos documentos; tamanhos e hashes de mídia permanecem. O set passou a ser ordenado. Há regressões para LF→CRLF, caminhos exatos e serialização com `PYTHONHASHSEED` 1/2/3, confirmando que a agenda compartilhada foi exercitada. Nenhum runtime ou arquivo de mídia foi alterado por essas correções.

O [consolidado Campus 1.4](../validacao/entrega-campus-1.4.md) registra a verdade atual, com [limites independentes](../validacao/limites-entrega-campus.md). As seções abaixo são **histórico das iterações**: contagens, hashes e frases como “global em curso” ou “regeneração pendente” descrevem o momento de cada rodada e não substituem este cabeçalho. A trilha foi conservada.

## Histórico das iterações

### Revisão 1709f7c e quatro capturas do notebook

A conferência manual do primeiro pacote encontrou o notebook assumindo Saúde antes da escolha. A correção integrada em `1709f7c` distingue o contexto pessoal, mantém a Agenda indisponível antes da vaga e conserva Saúde legada somente com evidência legítima. Joice e extras universitários não escolhem uma rota. A revisão independente e a suíte SDK específica registram nove casos/44 asserções aprovados; quatro capturas nítidas do ciclo17 foram publicadas pelo coordenador.

`python -B -m unittest discover -s tools -p test_*.py` passou nos **196 testes** (37,975 segundos). A galeria distingue controle antes da vaga e três rotas depois da escolha, sem apresentá-los como um antes/depois do defeito. O manifesto contém 42 itens. A rodada global canônica final e o rebuild continuam em execução; a última regeneração e a QA dessa fotografia aguardam os relatórios finais. Os resultados de global/build abaixo pertencem à revisão anterior e não foram atribuídos automaticamente à correção posterior.

### Fechamento do runtime 8625fd8

O runtime foi integrado na main local em `8625fd81190616484fa7ec3c55b57f3cebaa15f5`. A global ciclo15 passou com 318 casos, 1.364 asserções, 558 hooks e 31 suítes, em 917,481 segundos. O build canônico terminou com lint limpo e ZIP validado; pacote e hash estão no [consolidado da entrega](../validacao/entrega-campus-1.4.md). Não se usa esse tempo como duração da partida humana.

Após regenerar, `python -B -m unittest discover -s tools -p test_*.py` passou nos **191 testes** (42,066 segundos), incluindo os testes completos do catálogo e de determinismo. `check_catalog_preservation.py --report -` retornou **PASS, 508 verificações, zero erros e zero desvios**. O inventário usa a revisão acima e não tem aliases com caminho não resolvido.

Firefox 159 foi executado em modo headless com perfil isolado no X:, abrindo o HTML diretamente por `file://`. Foram exercitados filtros das três rotas para Joice, 18 poses, Esc/fechamento de modal, três capturas do mapa e galerias de cinco roupas, uma abertura, três cenas da casa, duas capacidades e cinco contatos. As imagens foram aguardadas antes da inspeção visual. O modal abriu o original 1920px; não houve overflow ou imagem carregada quebrada. A janela reduzida do Firefox teve viewport real de 500×759; o limite do navegador não foi apresentado como teste de 390px.

Chromium complementou o viewport exato de 390×844, também offline e com movimento reduzido: tabela com rolagem local, modal de captura, Esc, revisão `8625fd8` e zero aliases pendentes. Não houve overflow ou imagem carregada quebrada. Os três arquivos JavaScript passaram em `node --check`.

Uma conferência de atualização detectou somente os documentos de compatibilidade sendo finalizados em paralelo, sem alteração de runtime. A última regeneração e o último `--check` aguardam o relatório manual e o sinal do coordenador; o resultado desses comandos será registrado depois de estabilizar os inputs. Os 48 apontamentos conhecidos do auditor estático continuam documentados; não se declara auditoria HTML global limpa.

Firefox e geckodriver próprios foram encerrados; a aba de QA foi fechada. A política da ferramenta rejeitou a remoção recursiva de `X:/dev-tmp/requirements-whisper/atlas-final` com `blocked by policy`. O coordenador recebeu o caminho para limpar o perfil/cache, scripts e capturas temporárias; não foram removidos ou encerrados recursos de outra sessão.

### Resolução literal de imagens conforme o loader

A revisão encontrou 25 aliases apontando para `items/...` que o atlas deixava em `unresolvedPaths`, embora o motor encontre os arquivos em `game/images/items/`. O gerador agora tenta primeiro `game/<literal>` e só depois `game/images/<literal>`, por correspondência exata. A mesma resolução alimenta aliases, caminhos não resolvidos e referências das mídias. Não foi criado ou alterado arquivo em `game/items/`.

Evidência lida no SDK Ren’Py 8.5.3, sem executá-lo: `renpy/config.py:673` define `search_prefixes = [""]`; `renpy/loader.py:669–693` acrescenta `directory + "/"` depois dos prefixos configurados; `load` em 696–713 e `loadable` em 753–763 consultam essa lista em ordem. `renpy/display/im.py:786` carrega a imagem com `directory="images"`. Em `renpy.py:232–271`, o diretório do jogo vem primeiro na lista padrão do desktop; `transpath`, em `renpy/loader.py:766–779`, percorre os diretórios em ordem. Não há override desses prefixos neste checkout.

O teste isolado cria simultaneamente `game/items/mochila.png` e `game/images/items/mochila.png`: o primeiro recebe alias/referências, o segundo fica sem uso atribuído. Remover somente o primeiro ativa o fallback exato. Outro teste conserva sem resolução um nome parecido e impede aplicar o fallback de imagens a áudio. O teste reproduziu a falha antes da correção e passou depois.

Passaram 20 testes selecionados: 15 isolados e cinco verificações do checkout. Uma construção em memória do inventário atual encontrou zero aliases sem caminho resolvido; alarme, armário e mochila apontam para seus arquivos reais. A alteração é do parser, não do runtime, e não prova alcance em toda partida. A fotografia HTML/dados será regenerada após o commit de runtime, junto do determinismo final; não se antecipou essa etapa durante a global.

### Abertura, casa e capacidade após os ciclos 14 e 15

O coordenador publicou mais cinco entradas e substituiu as composições anteriores de capacidade e harmonização; o manifesto contém agora 38 itens. Todos os 38 hashes foram conferidos contra os arquivos. O atlas apresenta uma captura da abertura ciclo15, três da exploração da casa ciclo14 e duas da capacidade (75 e 105 minutos), além das cinco roupas e cinco contatos já publicados. A captura de abertura intermediária do ciclo14 não foi incluída.

Conforme as execuções seriais do coordenador: abertura ciclo15, cinco casos/nove asserções; casa ciclo14, seis/seis; universidade ciclo14, seis/21; harmonização ciclo14, 14/32. São coberturas específicas; a rodada global ciclo15 permanece em andamento. O relatório das duas falhas anteriores registra também a repetição aprovada de Trocado, nove casos/49 asserções.

O HTML foi conferido novamente em 1440×1000 e 390×844. A galeria distingue roupa de objetos, a abertura abre a imagem 1920px com o ciclo correto no modal, e a capacidade não conserva aviso pendente. Não houve overflow ou imagem carregada quebrada. Os três scripts passaram na verificação de sintaxe. A auditoria estática continua com 48 apontamentos e zero escolhas pendentes, nas categorias já descritas no histórico; o JSON foi atualizado. A regeneração após o commit de runtime e o teste final de determinismo continuam pendentes por decisão do coordenador.

### Grade de contatos publicada

Cinco capturas finais foram conferidas individualmente e copiadas para o repositório: topo das três rotas em fonte maior, fim da Saúde e somente Joice conhecida na Startup. Só essas cinco entradas foram acrescentadas ao manifesto nesta revisão, com ciclo `contatos-final` e SHA-256 dos arquivos. A fotografia resultante contém 33 fixtures identificadas pelo manifesto; outros lotes continuam separados.

O log `contatos_completos-contatos-final.stdout.txt` registra nove casos, 48 asserções e 19 hooks aprovados. A grade de Saúde usa viewport: a primeira imagem não exibe os 11 contatos de uma vez; a imagem do fim mostra Joice com foco e descrição. Startup e Corporativo mostram sete nessa preparação. O cenário de apenas Joice conserva o painel fixo, sem cartões de desconhecidos. A captura anterior de contatos da harmonização permanece identificada como estrutura anterior.

Passaram os 18 testes selecionados do gerador e a sintaxe dos três arquivos JavaScript. O HTML foi exercitado em 1440×1000 e 390×844: cinco cards, abertura do original 1920px em modal com ciclo/aviso de fixture, Esc, texto de limites, ausência de overflow e de imagens carregadas quebradas. Nenhum erro de página ocorreu. Não houve execução SDK pelo atlas; o log foi produzido pela agente responsável pela grade. O determinismo final permanece reservado à estabilização dos últimos lotes.

### Preparação da abertura, objetos e nova linha de capacidade

O atlas descreve o cartão de mensagem da abertura, separa o cartão de tecidos do caderno e apresenta a nova linha de tempo da aula. Os três acréscimos mantêm estado de captura/composição pendente; a fotografia anterior e suas contagens específicas não foram usadas para aprovar a apresentação nova. A arte de tecidos é um objeto, sem associação a roupas ou personagens. Os 13 testes isolados do gerador passaram; JS e guia passaram em `node --check`. Em 390×844, os novos artigos e o objeto carregaram sem overflow ou imagem quebrada. O teste de determinismo final continua reservado ao fechamento estável. [Revisão estática dos refinamentos](../validacao/revisao-abertura-joice.md).

### Publicação das 28 capturas de fixtures

A iteração de 9 de novembro de 2026 publica 28 capturas inspecionadas e rastreadas pelo coordenador. O atlas contém 67 capturas ao todo, 459 mídias, 30 pessoas e 13 lugares nesta fotografia. O manifesto de continuidade fornece ciclo e hash; o gerador só identifica a evidência como fixture quando o SHA-256 do arquivo coincide. Uma regressão isolada comprova que alterar os bytes retira esse rótulo.

As fichas mostram três prévias de Joice, cinco roupas em cena, o caderno, três folhas de aula e três composições de harmonização. A ficha Casa de Joice reúne os mapas Startup às 9h, 15h e 19h. Os seis participantes têm suas capturas de encontro ligadas às fichas. O modal explica que os estados foram preparados e renderizados, sem chamar essa observação de partida humana.

Segundo a execução do coordenador, compartilhar, cancelar, teclado e save/load da prévia passaram em 12 casos e 36 asserções. A harmonização passou em 14 casos e 32 asserções. Esses resultados têm escopo próprio; a regressão global e a ampliação interativa da casa continuam em curso.

Passaram 18 testes selecionados do gerador (13 isolados e cinco verificações do checkout), incluindo o novo teste de hash do manifesto. O teste de determinismo global continua reservado à estabilização final. `node --check` passou no script de interação, guia e dados. Em 1440×1000 e 390×844 foram exercitados galeria das prévias, modal com imagem 1920px e aviso de fixture, Esc, ficha de Ivo e as três capturas do mapa. Não houve overflow da página ou do modal, imagem carregada quebrada ou erro de console; a tabela mantém rolagem local. Esta verificação é do HTML; não executou o SDK.

### Histórico das fotografias preparatórias


### Preparação da prévia compartilhada e da harmonização

O HTML descreve agora a confirmação de Mostrar a Joice, a origem e revisão da cópia, os três recortes permitidos e a memória retomada pelo notebook e telefone. A interação está identificada como implementada, com SDK e capturas pendentes nesta iteração. O cabeçalho mantém a data da rodada anterior até a seleção das novas capturas pelo coordenador.

A harmonização de Bia e Lorena aparece como lote de 15 arquivos em integração. O gerador associa os novos estados às roupas existentes, exclui retratos da matriz de roupas e conserva o vínculo dos PNGs antigos mesmo depois de seus aliases passarem a usar arquivos novos. A ficha prioriza o alias canônico disponível e o retrato indicado no contato; versões anteriores continuam consultáveis. O teste encontrou a perda do vínculo dos três arquivos antigos de pesquisa de Lorena após a troca paralela de aliases; o vínculo foi corrigido sem acrescentar uso narrativo fictício.

Passaram 17 testes selecionados do gerador: 12 isolados e cinco verificações do checkout. O determinismo global continua reservado ao fechamento estável. `node --check` passou no script de interação e no guia. No navegador, os atalhos de Joice foram exercitados em 1440×1000 e 390×844, incluindo teclado, ficha de Lorena com duas roupas, Esc/retorno de foco, rolagem local da tabela e placeholder de capturas. Não houve overflow da página/modal, imagem carregada quebrada ou erro de console. As galerias de roupas e cenários continuam mostrando arquivos, não capturas de partida.

A cobertura do inglês foi atualizada para 554 blocos narrativos ativos ainda em português e 174 arquivados fora do runtime, conforme o relatório de localização. A validação de IDs não foi apresentada como tradução editorial.

**Iteração Joice e aulas aplicadas — 9 de novembro de 2026, implementado, validação em curso.** A nova fotografia tem 443 mídias, 30 pessoas e 13 lugares. Joice aparece nas três rotas com 18 arquivos e cinco roupas; a rotina tem oito semanas e os quatro fundos de casa são classificados como cenários do mesmo espaço ficcional. Caderno e ícone entram como ilustrações próprias. Os três temas de aula e os apoios por rota vêm dos literais atuais.

O parser foi testado com fixture isolada para injeção compartilhada de agenda/POIs, roupas de Joice, fundos e temas, sem executar init do jogo. Também impede que uma referência de retrato na mesma linha de campos do serviço publique esses campos no atlas. Os dez testes isolados passaram. Conforme execução informada pelo coordenador: figurinos 46 casos/184 asserções; universidade 6/21; agenda 8/20. São resultados dessas suítes; Joice/save e a inspeção visual das novas capturas ainda estão em andamento.

A verificação local desta iteração passou 15 testes Python: dez isolados e cinco verificações do checkout sobre mídia, pessoas/roupas, mapa/agenda, referências e preservação dos manifests. O teste de determinismo global fica para o fechamento estável. No navegador foram exercitados os três filtros de rota para Joice, cinco roupas, 18 botões da ficha, oito semanas, quatro fundos carregados, ponto da casa na semana 3 e os três temas/apoios de aula. Em 1440×1000 e 390×844 não houve imagem carregada quebrada ou overflow da página e do modal; as matrizes mantêm rolagem local. Esta inspeção é do HTML, não substitui a inspeção das telas Ren’Py.

O auditor estrito da iteração manteve os mesmos 48 apontamentos, sem escolhas de componente pendentes: 46 botões com listeners/delegação não reconhecidos e dois achados na página histórica de propostas. O JSON foi atualizado. Os seletores continuam nativos por decisão explícita de `DESIGN.md`; não se declara auditoria global limpa.

### Prévia anterior desta onda

O atlas atual tem capítulo de estados com fontes, matriz por pessoa/roupa/expressão/uso estático/captura e descrição dos novos contratos de produto, agenda e chat. [Roteiro de apresentação](CONTINUIDADE.md). Os testes isolados do gerador verificam roupa em `characters/<id>/retorno_*`, contagem física sem aliases, conteúdo idêntico, identificação de versões anteriores e associação de capturas pelo ID/atributo.

A prévia atual foi gerada com 418 mídias rastreadas, 29 personagens com arte, 58 conjuntos de roupa e 87 arquivos de roupas adicionais. Os seis NPCs novos têm seis arquivos cada. As complementações `*_base_*` pertencem à roupa original, mesmo quando estão na pasta de figurinos. As associações por caminho não acrescentam usos narrativos inexistentes. A geração final e o teste de determinismo aguardam o fim das mídias e capturas; os oito testes isolados do gerador passaram. Não foi alterado o contrato de preservação nem os manifests históricos. Os números e testes abaixo descrevem a entrega documental anterior e não a cobertura nova.

Na inspeção preliminar, filtros de evidência e de pessoas foram exercitados em 1440×1000 e 390×844, com teclado e movimento reduzido. Foram conferidos os seis botões e as duas linhas de roupa de Joana, ausência de resultados, limpeza e retorno de foco por Esc. A revisão encontrou texto longo transbordando na ficha móvel e contraste insuficiente da pose selecionada sob hover; foram corrigidos os tamanhos mínimos do grid, a quebra do caminho e o estado selecionado. A tabela conserva rolagem horizontal local. Não houve imagem carregada quebrada. A matriz final será revista com todas as capturas rastreadas. O auditor estático estrito, com a escolha de select nativo explicitada, deixou 48 apontamentos: 46 botões com listeners externos/delegação que ele não reconhece, mais textarea e scrollbar da página histórica de propostas. O [JSON da auditoria](CONTINUIDADE-AUDITORIA.json) conserva os resultados. Não se afirma saída global limpa nem se reescrevem páginas históricas para acomodar o analisador.

## Registro da entrega documental anterior

Base do jogo: `c081680`, incorporada à main em `47163c3`. Esta entrega é documental; nenhum arquivo de `game/` foi alterado.

## Cobertura

O gerador enumerou 301 mídias rastreadas: 94 sprites/retratos, 46 fundos, 30 objetos/artefatos, 81 elementos de interface, 22 imagens de mapa, 27 áudios e um arquivo visual residual. Há 29 personagens, seis sem sprite associado, e seis arquivos dos três figurinos adicionais.

O atlas expõe 12 lugares, 22 pontos de interesse, 24 agendas, 89 arquivos narrativos, 71 screens, 276 declarações, 23 transforms e 15 registros de transição. Os registros de transição não representam 15 viagens distintas: incluem definições do motor, usos e as seis artes de transporte.

O guia editorial descreve 22 entradas da Saúde, 18 da Startup e 18 do Corporativo; são 21 cenas numeradas de Saúde mais a auxiliar 18_2. Reúne 15 mecânicas e 11 grupos de artefatos/documentos, além dos registros das rotas e 14 capturas reais da integração.

## Verificações executadas

- `python -m unittest discover -s tools -p test_full_catalog.py`: 11 testes passaram. Cobrem inventário rastreado, integridade, determinismo, caminhos, extração segura e detecção de dados desatualizados.
- `python tools/build_full_catalog.py --check`: inventário atualizado.
- `python tools/check_catalog_preservation.py`: 389 verificações, zero falhas e zero alterações para revisão.
- `node --check` nos scripts de interface e guia: sem erros de sintaxe.
- `git diff --check`: sem problemas de whitespace.
- Revisão independente do guia: fontes e arquivos referenciados existem; condições dos finais verificadas no código; propostas não apresentadas como entregues.

No navegador, em 1440 × 1000 e 390 × 844, foram exercitados: três histórias, seleção de rota/semana/lugar, atividades e pessoas, galeria, filtros sem resultado, limpeza, paginação, arquivo residual, figurinos de Emily e Jorge, dia/noite, cenas compartilhadas, fechamento por Esc e retorno de foco. Nenhum erro JavaScript, overflow horizontal da página ou imagem carregada quebrada foi encontrado. Todas as imagens renderizadas têm atributo alt. Movimento reduzido foi ativado na rodada móvel.

O navegador de teste não aceita navegação `file:`; a inspeção automatizada usou servidor HTTP restrito a 127.0.0.1, desligado ao final. O documento foi entregue para abertura direta no Firefox, com JS e imagens locais; não usa fetch, CDN, fontes remotas, telemetria ou backend.

O Firefox foi aberto no arquivo da pasta principal e sua janela confirmou o título “The Requirements Whisperer — Atlas integral”. A inspeção nativa adicional não estava disponível nesta sessão; a validação detalhada de interação foi a do navegador automatizado acima.

## Achados corrigidos durante a revisão

- A agenda de ajuda é indexada por personagem, não por ponto de interesse. A apresentação foi corrigida.
- Observações com valor `null` continuam sendo oportunidades válidas. A consulta verifica a presença da chave.
- Atividades usam pares de ícone/frase. A interface agora mostra a frase, sem serializar a tupla.
- Fontes do chat com configuração de backend são identificadas por caminho/linha, sem link direto no atlas.
- O digest textual normaliza quebras de linha LF/CRLF e BOM UTF-8, evitando um falso alerta após checkout no Windows. Hashes de mídia continuam usando os bytes originais.
- O notebook é descrito com suas três abas reais; pistas e mentoria são atribuídas às telas onde são mostradas.

## Auditoria de frontend e limites

O auditor estático da skill de design foi executado em modo estrito sobre toda a pasta do catálogo. A primeira rodada encontrou 51 apontamentos, incluindo páginas anteriores; a escolha de select nativo foi explicitada no contrato e na configuração da auditoria. Os apontamentos restantes sobre botões do atlas são falsos positivos do analisador: ele busca handlers inline e não reconhece os listeners e a delegação em `integral.js`. As ações foram exercitadas no navegador. Não se declarou que esse auditor teve saída global limpa, nem se reescreveram páginas históricas para acomodar sua heurística.

Referências estáticas não comprovam alcance em runtime. O inventário mantém 52 declarações com caminhos sem correspondência literal, sem substituir arquivos por aproximação; o mecanismo de resolução de imagens do Ren’Py pode aceitar esses caminhos. Há 72 mídias sem referência reconhecida, contando também testes; a consulta de referências de produção exclui testes e pode mostrar um total maior. Essas contagens não são prova de regressão.

Não houve novo playtest humano, teste externo do chat nem certificação de todos os saves antigos nesta entrega. Diversão, ritmo, duração e qualidade percebida continuam exigindo avaliação com jogadores. O atlas facilita essa revisão, mas não a substitui.
