# QA documental — primeira rodada de 12/11/2026

Escopo: catálogo de direção de arte na base canônica `Renpy Projects/Requirements-Whisper`. Produção autorizada pelo usuário; nenhuma entrega de arte ou integração recebida nesta rodada. Este relatório não aprova imagens novas e não certifica execução no motor.

## Checklist da rodada

- [x] Ler instruções, catálogo, direção de arte e planos de integração/composição.
- [x] Registrar autorização e produção iniciada, preservando o diagnóstico histórico.
- [x] Conferir hashes, links, números e usos existentes; comunicar lacunas ao coordenador.

TodoWrite não está disponível nesta sessão. A primeira rodada está concluída; a recepção de futuras entregas será uma nova rodada por mensagem, sem polling.

## Base conferida

O manifesto documental registra 29 arquivos do inventário do catálogo com SHA-256 esperado e observado. Todos coincidiram na captura inicial. As 8 referências de acabamento e 24 fichas são material preexistente; não entram na contagem de entregas novas. Nenhum original foi alterado por esta frente.

A matriz completa soma 11 novos ambientes + 9 novas fachadas + 7 novas variantes de viagem = 27 caminhos novos; com 9 caminhos existentes, são 36 arquivos finais no recorte. R continua indefinido entre 0 e 9 substituições nos caminhos existentes. Tentativas, props, máscaras, poses, telas, CGs e refinamentos de outros fundos ficam fora dessa conta.

A leitura estática confirmou consumidores existentes: `co_01_chegada` ainda usa `bg empresa_exterior_manha`, `co_18_implantacao_avaliacao` usa `bg empresa_exterior_noite`; `scene_6_entrevista_stakeholders` e `scene_21_avaliacao_final` usam `bg fachada_instituto_tarde`. Saúde e Corporativo ainda têm usos de `bg escritorio_interior_tarde`. São observações da primeira rodada, sujeitas às alterações simultâneas da integração, e não a validação de um build final.

## Como atualizar a cada entrega

1. Receber o manifesto da frente e conferir caminhos, hashes dos originais preservados e resultados, referências, prompt e ferramenta de geração. Não sobrescrever o inventário histórico para esconder substituição.
2. Inspecionar antes/depois e a âncora antes das variantes. Registrar decisão visual com responsável/evidência; preservar distinção entre gerado e revisado. Arquivo novo sem antecessor deve dizer “vista nova”, sem fingir referência como antes.
3. Localizar alias e consumidor no código atual, incluindo seleção dinâmica, horário, acesso e retorno; só então registrar integrado. Atualizar integral/sidequests/navegação apenas se os consumidores correspondentes mudaram.
4. Vincular testes reais do motor e capturas com HUD/diálogo normal e ampliado, controles, navegação, recusa, revisita, save e retorno. Lint é evidência técnica separada. Não iniciar SDK em paralelo.

## Lacunas para a coordenação

- Ainda faltam manifests/entregas das quatro frentes; zero confirmado não significa que elas não estejam produzindo.
- O plano da coordenação ainda contém o bloqueio histórico de hooks. Esta retomada foi recebida com ownership documental, embora o task ID coincida com a tentativa de transições listada naquele histórico; não usar essa lista antiga para atribuir arquivos atuais.
- Separar os interiores Saúde/Compasso e avaliar CGs dependentes continua necessário no escopo amplo; os 27 caminhos da matriz não cobrem automaticamente esse trabalho.
- Falta consolidar decisões manter/refinar/reconstruir para fechar R, prova de telas/oclusões e QA do hall entre andares altos.
- Os documentos de design de 11/11 ainda contêm frases de “sem autorização”. São fontes históricas preservadas fora desta ownership; o catálogo registra a autorização posterior de 12/11 e não as trata como bloqueio vigente.

Sem alterações de runtime, arte, áudio, integral, sidequests ou navegação nesta rodada. Sem commits: integração na main pertence ao coordenador. Nenhum temporário, worktree ou recurso Docker foi criado.

## Resultado das verificações

Sintaxe dos dois JavaScripts aprovada por `node --check`; `git diff --check` sem erros nos arquivos editados. Validados 48 links/src do HTML, incluindo âncoras geradas pelos dados: nenhum caminho ou destino ausente, nenhum ID duplicado. Conferidos 29 caminhos distintos usados nas imagens das fichas/referências: todos presentes. Os 29 hashes do inventário coincidem. Verificação estática; renderização visual do HTML e teste no motor não executados nesta rodada.


## Segunda rodada — três lotes recebidos

As observações anteriores descrevem a captura inicial e ficam preservadas. O plano da coordenação corrigiu os IDs e confirmou início dos quatro workers; o bloqueio de hooks não é o estado atual. Integração segue com `ctx_025ed6959295`, ainda sem entrega final aceita nesta rodada.

- [x] Receber manifestos de transições, fachadas e ambientes e conferir arquivos/hashes/dimensões.
- [x] Atualizar catálogo com quatro antes/depois, 27 arquivos adicionais e estados por evidência.
- [x] Conferir renderização desktop/mobile, ampliação, links e sintaxe; registrar limites.

TodoWrite permanece indisponível. As etapas desta rodada estão concluídas; QA no motor pertence à integração e não foi marcado como concluído.

Produção: 8 transições (7 novas + ônibus refinado), 12 fachadas (9 novas + 3 reconstruídas), 11 ambientes novos. Total: **31 saídas = 27 novos caminhos + R=4 substituições**; o recorte final continua com 36 arquivos, incluindo cinco bases mantidas. Produtores registraram inspeção individual das 31 saídas. O coordenador confirmou somente as amostras ônibus noite e escada dia nesta instrução; nenhuma dessas inspeções comprova composição no motor.

As fichas históricas de ônibus, Polo e Instituto agora apontam aos originais preservados: críticas antigas não aparecem sobre bytes novos. O acompanhamento mostra antes/depois das quatro substituições, novas variantes e vistas, dimensões nativas e links aos prompts/hashes completos. Os hashes observados na primeira rodada permanecem no manifesto como histórico; os atuais ficam nas entregas e no inventário do catálogo.

Limites preservados: luminárias adicionais em calçada/campus/escada noturnos impedem pressupor dissolução idêntica; Polo/Instituto mudaram geometria; 3º andar do Polo e porta do Instituto precisam de conferência. Ambientes são 1672×941, sem upscale, enquanto fachadas/transições são 1536×1024; crop, HUD, diálogo ampliado, poses e oclusão continuam pendentes no motor. Telas vazias não demonstram software funcionando.

Triagem antiga ainda aberta: identidade Saúde/Compasso, festas e CGs dependentes, conteúdo das telas do coworking, luz/projeção do cinema, cozinha habitada, copa versus café público e composição da mesa do campus. A nota independente sobre ônibus não identifica o hash da versão vista; não equivale a uma rejeição documentada da nova âncora. Os 27 caminhos novos não encerram esse escopo.

### Renderização do catálogo

HTML servido apenas em localhost; nenhum SDK iniciado. Browser desktop 1440×1000 e mobile 390×844: 31 cartões de entrega, imagens decodificadas sem falhas, sem overflow horizontal. Comparações empilham no mobile; arquivos adicionais ocupam uma coluna no desktop. Ampliação do original do ônibus abriu com caminho/hash e fechou por Escape. Âncoras internas conferidas. Único erro de rede observado: favicon.ico ausente (404), sem falha de imagem ou JavaScript. Recarregamento sem cache confirmou a última edição do renderer.

Capturas de evidência visual, inspecionadas nesta rodada: [transições desktop](catalogo-entregas-desktop.png), [transições mobile](catalogo-entregas-mobile.png), [fachadas desktop](catalogo-fachadas-desktop.png) e [ambientes desktop](catalogo-ambientes-desktop.png). Essas são capturas do HTML, não do jogo.

### Limpeza e escopo

Não foi tentada nova remoção de `X:/dev-tmp/requirements-whisper/transicoes` nem de `X:/dev-tmp/requirements-whisper/ambientes-20261112`: as recusas de política informadas ficam registradas, sem contorno. Sem alterações de runtime, arte de jogo ou áudio; sem SDK, Docker ou commits. Integral/sidequests/navegação ficam para a entrega confirmada dos consumidores. As quatro capturas acima são evidência permanente do relatório.

Verificação final desta rodada: 31 hashes/dimensões de entregas e 61 hashes do inventário do catálogo conferidos; 51 links/src estáticos presentes, âncoras renderizadas válidas, sintaxe dos dois JavaScripts e diff sem erros. Servidor localhost encerrado e aba isolada fechada após a inspeção.

## Terceira rodada — trânsito, escritórios e primeira integração

TodoWrite indisponível; checklist desta rodada:

- [x] Ler as novas entregas e conferir o escopo das evidências de runtime.
- [x] Atualizar catálogo e manifesto por localidade, com os limites da primeira onda.
- [x] Verificar links/hashes e apresentação das alterações; comunicar a entrega.


Recebidos trânsito (3 refinados), escritórios (5 Saúde refinados + 4 Compasso novos) e, durante a rodada, reuniões (4 novos). Totais dos seis lotes: **47 saídas, 35 caminhos novos, 12 substituições**. A matriz original permanece 27 novos + 9 existentes = 36 finais, com R=4; não misturar sua conta com ampliações posteriores. Conferidos hashes das 47 entregas e dimensões das 16 novas desta rodada, além dos oito originais recém-arquivados de trânsito/escritórios.

O integrador confirmou remapeamento de escritórios/reuniões e seus 13 hashes, com QA dessa onda iniciado, ainda sem resultado. S1/S4/C1/C2/C3 e U2 continuam dependências de revisão; nenhuma CG foi aprovada aqui. Reunião Polo, sala de equipe Torre e CAB são lugares diferentes; República é a mesma residência nas três rotas. Estados do catálogo distinguem arte revisada, remapeamento reportado e testes efetivamente recebidos.

### Evidência da primeira onda

Conferidos os 36 hashes de assets e 12 hashes de evidências do manifesto de integração: sem divergência. Os cinco logs mostram 15+12+27+6+8=68 casos e 39+0+0+21+20=80 asserções aprovados; lint preservado de 10:28:24 sem erros/avisos/notices. As suítes visuais com zero asserções exercitam renderização, sem aprovação estética automática. Não foi executada a suíte global de 1.377 casos nem campanha completa; áudio dummy não valida som.

Seis dos 53 arquivos do snapshot já divergiam na captura documental: data/cenarios_novos e co_01/co_11/co_16/co_17/co_18. Isso acompanha trabalho posterior, não invalida o log histórico, mas impede estender o resultado ao checkout atual. A lista exata está no manifesto documental. Trânsito refinado, escritórios, reuniões e CGs posteriores não receberam rótulo de testado.

Inspecionadas documentalmente as capturas já produzidas de ônibus 19h e recepção 9h, sem iniciar SDK. Ônibus tem destino genérico de fixture e 19:00 → 19:00 na legenda de 20 min: evidência de composição, não comprovação de avanço de tempo em percurso real; coordenador/integrador devem esclarecer. Recepção mostra Sônia atrás do balcão e diálogo, sem validar todas as escolhas clínicas. Os demais quatro screenshots e seis logs estão vinculados, com hashes conferidos, sem alegar inspeção individual de todas as capturas nesta rodada.

### Verificação documental e concorrência

47 cartões renderizados sem imagem ausente, objeto serializado indevidamente ou overflow no desktop; links das evidências e âncoras válidos. A ficha do escritório mostra original/refino Saúde e registra família Compasso, dependências e remapeamento; captura inspecionada em [escritório — terceira rodada](catalogo-escritorio-terceira-rodada.png). Sintaxe JavaScript e diff conferidos. 68 links estáticos presentes e 83 hashes catalogados conferidos após preservação do diagnóstico da cozinha.

A cozinha ativa mudou enquanto esta rodada era conferida: o original em originais-cozinha-cinema coincide com o hash histórico. A ficha agora mostra esse original e mantém o link ao ativo observado, sem adicionar entrega ou aprovação não recebida. Cafés/refeitórios/cozinha-cinema seguem conforme suas mensagens de entrega; presença de arquivo/manifesto por si só não encerra a frente.

Áudio é etapa final; contato com a aba antiga segue sem confirmação. Não foram tocados runtime, arte, áudio ou CGs, nem iniciados SDK/commits. Recusas anteriores de limpeza em X: continuam respeitadas.

## Quarta rodada — cafés por localidade

TodoWrite indisponível nesta sessão.

- [x] Ler manifesto e limites de cafés.
- [x] Conferir dez saídas e registrar famílias/CG/composição.
- [x] Validar catálogo, contagem e links; comunicar entrega.


Lote de cafés recebido: dez caminhos novos, em quatro famílias distintas (esquina 4; café público térreo Casarão 3; café público térreo Torre 2; copa interna Torre 1). Dez PNGs 1536×1024 conferidos em hash, dimensão e igualdade com os nativos; três hashes declarados como inalterados também coincidem. Inspeção visual atribuída ao produtor, sem alegar revisão independente nesta rodada. Encaminhamento ao integrador não virou rótulo de integrado/testado.

Catálogo e manifesto passam a **57 saídas de sete lotes, 45 caminhos novos e 12 substituições**; matriz original e evidências da primeira onda mantêm seus escopos. 57 caminhos de entrega únicos e seus links de proveniência presentes. Copa Polo permanece preservada. Café público compartilhado por várias rotas continua legítimo; cafe_esquina, térreo Casarão, térreo Torre e copa do andar não foram fundidos.

J2_cafe incluída como dependência explícita: ainda mostra pia/micro-ondas e janela de madeira da antiga copa, requer revisão de ambiente preservando Joice, roupa, pose e chuva. Não houve aceite de CG/fotos. Mesa do Casarão cruza parte do diálogo ampliado e requer apoio/oclusão/legibilidade no motor; duas arandelas aparecem só à noite. Chuva da esquina é diurna, noite seca é outra variante. Não foram entregues máscaras ou props variáveis.

Verificação proporcional desta atualização de dados/texto: JSON carregável, sintaxe dos JavaScripts e diff sem erros; caminhos de todos os cards presentes e 70 links/src estáticos válidos. Renderer reutilizado sem mudança; não repetida captura do navegador nem iniciado SDK. Sem alterações de runtime/arte/áudio/CG, sem commits ou temporários.

## Quinta rodada — refeitórios por localidade

TodoWrite indisponível.

- [x] Ler contrato e limites da entrega.
- [x] Conferir sete PNGs e originais; atualizar catálogo.
- [x] Validar números, links e sintaxe; comunicar entrega.


Refeitórios entregues: Polo tarde/noite, Torre tarde/noite, bandejão tarde/noite e copa Casarão tarde. Sete hashes/dimensões/igualdade com fonte nativa conferidos; quatro arquivos preservados (original Polo + três estudos) conferidos em hash. Contagem do lote: seis caminhos novos e uma substituição, sem contar estudos como entregas. Acumulado dos oito lotes: **64 saídas, 51 caminhos novos e 13 substituições**. Matriz original permanece com seu escopo de 36 arquivos.

A comparação do Polo mostra original/refinamento onde existe ficha correspondente; sete cartões foram acrescentados por localidade. Polo noite tem 1671×941 e os demais seis 1672×941. Essa diferença e variações de desenho impedem prometer dissolução alinhada; apoio, oclusão, máscaras e fonte ampliada continuam pendentes no motor. Tarde é luz diurna neutra para os consumidores declarados. Não se confundem café público Casarão, copa interna Casarão, refeitório Torre e copa do andar.

CGs S1/S4/C1/C2/C3 em produção com ctx_e0d0d87f61b8 e J2/U2 com ctx_e87a8448120a: ainda não entregues, não revisadas/aprovadas por esta rodada. Nenhum estado dessas dependências foi promovido.

Verificação: 64 cartões únicos, 51 sem original substituído, todos com caminho e manifesto presentes; 72 links/src estáticos válidos, sintaxe dos JavaScripts e diff sem erros. Atualização apenas de conteúdo/dados, sem alteração no renderer e sem nova execução visual ou SDK. Remoção de X:/dev-tmp/requirements-whisper/refeitorios-producao já rejeitada: não repetida nem contornada. Sem runtime, arte, áudio ou CG editados; sem commits ou temporários.

## Sexta rodada — sincronização dos catálogos

TodoWrite indisponível.

- [x] Localizar geradores e conferir consumidores de ambientes/viagens.
- [x] Atualizar fontes editoriais, inventário gerado e novas CGs.
- [x] Verificar links, gerador e renderização básica; comunicar limites.


Integral, sidequests e navegação agora resumem localidades, visitas e gates e linkam a galeria completa, sem duplicar seus cartões. Biblioteca/laboratório são salas do Polo, praia é sublocal da orla, clínica depende de observação Saúde; não foram inventadas portas, quartos ou exploração livre. República compartilhada permanece legítima. Simulação de navegação usa Compasso/CAB/café térreo/refeitório Torre e noite Polo corretos, distinguindo coordenadas históricas de apoio/oclusão ainda em QA. Não se ampliou a planta simulada para salas sem mapeamento de portas confirmado.

Fontes: integral.html, integral-guide.js e integral.js são editoriais; integral-data.js é gerado. O gerador tools/build_full_catalog.py foi estendido para incluir mídias não commitadas declaradas literalmente por image em fonte de produção, apenas se o arquivo exato existe; sem inferir nomes. Inventário regenerado pelo comando oficial. Sidequests usa build_favores_producao.py somente para seu inventário JSON/bloco JS marcado; esta rodada editou apenas HTML editorial, sem modificar esse bloco gerado. Navegacao.html/js são fontes editoriais. Corrigida também a reescrita antiga de integral.js que ainda chamava os favores de propostas não implementadas.

J2/U2 refinadas, J2 noturna e café esquina chuva noturna: quatro hashes/dimensões e igualdade com fontes nativas conferidos, dois originais preservados em hash. Acumulado: **68 saídas, das quais 65 fundos e 3 CGs; 53 caminhos novos e 15 substituições**. Revisão atribuída ao produtor, seletores noturnos/QA pendentes conforme mensagem recebida. A tabela histórica das CGs no atlas usa os originais J2/U2 para não exibir hashes/pareceres antigos sobre os pixels novos; capturas históricas não foram alteradas. Os demais cinco CGs seguem em produção nesta comunicação.

Verificação: 486 links/src no atlas, 210 em sidequests, 43 em navegação e 73 em cenários, todos os caminhos locais presentes. JavaScripts e diff sem erros. Três páginas renderizadas sem overflow e com galeria/resumo carregados; console sem erros na inspeção. Demo carregou Compasso tarde e selecionou sua variante noturna. Capturas novas, distintas das históricas: [atlas](catalogo-sync-integral.png), [favores](catalogo-sync-sidequests.png), [navegação](catalogo-sync-navegacao.png), inspecionadas visualmente.

Testes do gerador: suíte completa executou 31 testes, 30 aprovados e uma comparação de determinismo falhou porque o checkout compartilhado mudou entre leituras (102 → 103 arquivos de produção não commitados). Não foi ocultada a falha nem tratada como teste do jogo. Reexecução apenas das fixtures isoladas e do novo caso literal: **23 testes aprovados**. Testes usam TEMP/TMP em X:/dev-tmp/_sys e limpam suas fixtures; nenhum SDK iniciado. O inventário é uma fotografia estática do checkout em produção e deve ser regenerado pelo coordenador após a estabilização final.

Sem alteração de runtime, arte de jogo, áudio, captura histórica ou commit. Servidor local e aba de QA usados somente para HTML; notas sobre limpeza bloqueada de outros workers continuam preservadas.

### Complemento recebido no encerramento

S1/S4/C1/C2/C3 entregues: cinco hashes, dimensões, igualdade com fontes nativas e cinco originais conferidos. Galeria agora com **73 saídas: 65 fundos e 8 CGs; 53 caminhos novos e 20 substituições**. Revisão visual atribuída ao produtor; integração e QA final pendentes, especialmente overlay co_sgc_legado e enquadramento de C1. Links históricos do atlas apontam aos originais preservados. As três páginas receberam nota concisa; capturas anteriores desta rodada precedem este complemento textual. Servidor e aba de QA encerrados e snapshot temporário próprio removido.

Após o complemento, rechecagem excluindo URLs externas e âncoras internas: 456 referências locais no atlas, 154 em favores, 30 em navegação e 53 em cenários, todas existentes; 73 cartões únicos, 53 sem substituição, sintaxe JS e diff válidos. Esta contagem filtra os tipos de link, diferentemente da contagem ampla anterior.

## Sétima rodada — cobertura das 24 fichas

TodoWrite não está disponível neste terminal; rastreio documental:
- [x] Ler lote definitivo e inventariar as 24 fichas originais.
- [x] Cruzar entregas, consumidores e pendências por ficha; publicar matriz e seis bases.
- [x] Validar hashes, vínculos, contagens e HTML; entregar sem encerrar determinismo antes do freeze.

Resultado: [matriz exaustiva](matriz-24-fichas.md) e [JSON com consumidores/hashes do snapshot](matriz-24-fichas.json), 24 IDs únicos correspondentes às 24 fichas originais. **17 parciais, 4 intervenções sem entrega, 3 legados triados; zero fichas ativas encerradas integralmente.** Manter não significa dispensar camadas/QA. Produção sem atribuição específica permanece responsabilidade da coordenação; integração usa ctx_025ed6959295.

Seis bases cozinha/cinema: hashes, dimensões e bytes nativos conferidos, quatro originais preservados verificados. Total da galeria: 79 caminhos únicos produzidos, 71 fundos e 8 CGs, 55 novos e 24 substituições. Todos os 79 hashes atuais foram reconferidos. A noite da cozinha ampla ainda usa tarde com matriz no snapshot de código; projeção tem base entregue, não composição certificada. Casos de copa/reunião Polo, coworking, foyer/ateliê/Pontes e objetos/oclusão campus discriminados, sem considerar resolvido pelo aparecimento de outro PNG.

Validação documental: 78 referências HTML antes da adição do link interno de sumário e 347 vínculos Markdown conferidos; vínculos de arquivos, entregas, evidências e consumidores do JSON existentes. Sintaxe dos dois JS e diff sem erros. HTML renderizou 24 linhas; desktop1440 e mobile390 sem overflow da página, com rolagem horizontal restrita à tabela. Sem pageerror. Capturas inspecionadas: [desktop](catalogo-cobertura24-desktop.png) e [mobile](catalogo-cobertura24-mobile.png). CSS local permite quebra dos caminhos e leitura da coluna de pendências no desktop.

Servidor e aba de QA encerrados; snapshot temporário próprio removido, capturas históricas preservadas. Sem runtime/arte de jogo/áudio/SDK/commits. Não foi reexecutado nem fechado o teste de determinismo: aguarda freeze. As 68 verificações da primeira onda continuam com seu alcance histórico, sem promover o QA posterior pendente.

## Oitava rodada — quatro lotes adicionais

TodoWrite não exposto; rastreio: leitura e conferência dos lotes concluídas; atualização catálogo/matriz/plano concluída; validação documental concluída.


## Quatro novos lotes — acompanhamento posterior à matriz inicial

Polo-refinos6, coworking-telas3, foyer-atelie-pontes6 e aterro-parque3 entregues com revisão das bases pelos produtores. Conferidos 18 hashes/dimensões/bytes nativos e dez originais preservados. A galeria soma **97 saídas: 89 fundos e oito CGs; 63 novos e 34 substituições**. A [matriz24 atual](matriz-24-fichas.md) passa a **21 parciais, zero intervenções sem entrega e três legados triados**; zero fichas ativas encerradas integralmente. Contagens anteriores neste documento são históricas.

Camadas ctx_23a0fb0ed56e continuam em implementação e integrador ctx_025ed6959295 mantém SDK exclusivo. Polo tem noites justificadas pelo acesso, mas apoios/poses/vidro/oclusão precisam de QA; coworking tem telas neutras, não conteúdo funcional pintado; foyer/ateliê/Pontes aguardam cartaz/peças/materiais condicionais. Aterro é parque do POI existente, sem manhã produzida ou missão nova; areia estreita atrás da mureta não equivale a partida detalhada.

Coordenador inspecionou cinema2/cine_quadro_portao_maior.png: encaixe na moldura aprovado amostralmente; texto de abertura no fluxo alternativo encaminhado para correção. Maré de Estrelas muda para sessão opcional de revisita/outro dia, não abertura anterior à missão; preservar Portão/Quando a rua acorda. A entrega final dos três quadros de Maré ainda é aguardada, fora do inventário97. Freeze/determinismo e QA final continuam pendentes; nenhum SDK foi iniciado pela documentação.

Validação desta rodada: 97 hashes atuais conferidos, 24 IDs únicos e contagem 21 parciais/3 legados; 78 referências HTML e 379 vínculos Markdown conferidos, mais caminhos/evidências/consumidores da matriz. Sintaxe JS e diff sem erros. Browser carregou 24 linhas e 97 entregas, zero pageerror e nenhum marcador de imagem ausente observado; não equivale a inspeção visual integral dos PNGs. Não foram alteradas capturas históricas. Servidor/aba encerrados e snapshot temporário próprio removido. Determinismo e QA no motor continuam pendentes, sem SDK ou commits.

## Nona rodada — acesso e estado das oito CGs

TodoWrite não exposto: leitura de evidências, atualização do catálogo e validação documental concluídas. Oito CGs S1/S4/C1/C2/C3/J2dia/J2noite/U2 reconciliadas com manifesto e relatório de localidades: produzidas, integradas e capturadas, QA parcial. Hashes das oito artes conferidos; oito capturas ampliadas mare1 preservadas em cgs-mare1, com origem/hash em evidencias-cgs-catalogo.json. Sem alterar capturas históricas ou pixels. Cabeçalho, tabela, links diretos e cartões agora distinguem integração de fechamento global.

Lint parcial12:39 limpo e suítes cinema37/85, localidades15/48, cenários15/39, favores13/34; quatro timeouts na ampla de portas e repetição isolada14/84 passou. C1 tem overlay SGC; J2/U2 conservam limite de mãos/objetos inferiores cobertos. Consultas UI não entregam composição espacial em notebook/cartaz/cadeira. Maré entregue/testado; seis quadros Ponte/Cidade em produção, áudio em coordenação, freeze/determinismo e QA global pendentes.

Verificação: 103 vínculos HTML e 381 Markdown presentes; sintaxe JS e diff válidos; oito linhas CG e oito âncoras de comparação resolvidas no navegador, zero pageerror. Captura catalogo-cgs-status.png inspecionada, legível. Oito capturas de CGs em mare1 copiadas byte a byte com proveniência; não foi feito novo aceite visual das oito artes por esta frente. Servidor/aba encerrados e snapshot próprio removido; sem SDK, runtime, áudio ou commits.

## Décima rodada — feedback do usuário

TodoWrite indisponível; leitura e registro concluídos; verificação documental em andamento.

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

Valida??o: seis pontos com owner/pend?ncia e estado n?o aprovado; 97 entregas e 24 fichas preservadas, v?nculos HTML existentes, sintaxe JS e diff conferidos. Somente conte?do documental e campos no renderer existente, sem novo layout ou nova captura de runtime. Nenhuma entrega futura ou QA final promovido; sem SDK, arte, ?udio, commits ou tempor?rios.
