# Auditoria dos HTMLs e da documentação geral · CGs e preparação visual

Rodada de 11/11/2026, frente de documentação (dispatch `ctx_42dea8989ac6`). Base: `main` em `76c0224` (registro do pacote 1.6.0-cidade; código do pacote em `62d115d`) + árvore de trabalho com a preparação visual sem commit. Arquivos desta frente: `docs/catalogo/integral.html`, `sidequests.html`, a parte manual de `sidequests.js`, `navegacao.html/css/js`, `docs/jogo-atual.md` e este relatório. Não toquei em runtime, arte, áudio, contratos, no plano do coordenador nem no bloco gerado `PRODUCAO-FAVORES`. Não rodei o SDK.

## O que mudou

| Arquivo | Antes | Agora |
| --- | --- | --- |
| `sidequests.html` | Capítulo "Histórias propostas"; concurso "ainda proposto"; Galeria, Academia e Centro Pontes como "proposta"; "No futuro Cineclube"; jardim "ainda precisa de implementação"; Helena com "nome proposto"; "Tempo proposto" em 8 roteiros; tabelas de lugares e memórias sem dizer o que entrou no jogo | Histórias de favor; concurso no jogo; os cinco lugares marcados "no jogo"; jardim existente (`favor_jardim_joice`, três visitas, jogado nas campanhas); Helena com sprite no jogo; "Tempo no roteiro original"; legendas das tabelas separam o planejamento original do que entrou. O estado no motor cita a preparação visual em andamento e a correção de escala dos animais |
| `sidequests.js` (parte manual) | Rótulo "NPC proposto · não integrado" nas seis pessoas; região do mapa sempre "posição proposta" | "No jogo · sprite neutral e roupa de retorno" (o código usa `neutral` e `retorno_neutral` das seis); região "no mapa do jogo", exceto a Biblioteca, "proposta, fora do mapa do jogo" |
| `integral.html` | Seção de CGs com variantes antigas (presentes e homenagens); pacote 1.4 citado como o mais recente | Decisão de produção: 17 PNGs (J1, J2 e J5 duplos; C2 sem camadas); tabela `#cgs-producao` com os 17 PNGs recebidos, cada linha com miniatura, hash conferido, estado do manifesto, QA do artista e "não integrado, sem aprovação do coordenador"; seção `#gestos`; pacote 1.6.0-cidade com commits corretos |
| `navegacao.html` | Legenda "Integração: sem commit, ainda não jogado numa campanha" | Favores no `main` desde `62d115d` e no pacote 1.6; campanhas automáticas completas; preparação visual só no checkout |
| `docs/jogo-atual.md` | Animais "estudos visuais"; jardim e animais "não aparecem nas cenas"; CGs "planejamento" | Animais nas cenas pela preparação visual (no checkout, escala em correção); 17 PNGs sem nenhum recebido; versão do pacote com commits e local do ZIP |

As cópias de antes estão em `X:/dev-tmp/requirements-whisper/html-cgs-integracao/`.

## Conceito original, recurso atual e validação (como os HTMLs agora separam)

- **Conceito original:** roteiros, tabelas de lugares e memórias, prévias e estudos (praia, vestido preto, chiclete) continuam visíveis, marcados como planejamento ou estudo.
- **Recurso no jogo:** favores, cinco lugares, 17 salas, seis pessoas com sprite, jardim e Pingo nas cenas (os dois últimos pela preparação visual, sem commit).
- **Uso no código e validação:** o inventário separa "entregue", "referenciado pelo código" e "homologado". Os 123 arquivos referenciados são referências estáticas, não uma verificação em tela de todas as variantes.
- **CGs:** 17 de 17 PNGs recebidos. Conferi o SHA-256 de cada arquivo contra o manifesto: os 17 batem (`saude.json` 4, status 'gerado' e revisão 'revisado_worker_pendente_coordenador'; `startup-corporativo.json` 6, 'aprovado' pelo produtor; `joice.json` 7, 'gerado' e 'verificado_em_qa'). Todos com `integrado: false` e prancha de QA do artista em `docs/arte/cgs-gerados/qa/`. U1, U2 e C1 têm 1671×941 nativos, os demais 1672×941. 14 ganchos no roteiro. Nova rodada com os arquivos atuais (relato do dono): lint limpo, `cgs` 9/9, `cgs_ganchos` 25/25 (com 8 casos de J2 nas semanas 4 a 7), `cgs_final` 3/3, `cgs_capturas` 34/34, `test_cgs.py` verde e hashes inalterados; C1 com o artefato no monitor; J2 com a roupa de passeio. QA artístico final dos 17 aguarda os fundos. Depois: `cgs` 10/10, `cgs_capturas` 38/38, `favores_historias` 13/13, fluxo 126/126. As 6 diferenças de captura foram comparadas: a CG T1 vazava para capturas de outros testes (corrigido com limpeza e guarda); o resto (0,64% a 2,60%) é aviso de marco, relógio e frase de outras frentes, documentado em `docs/design/cgs-integracao.md`. Nenhuma base atualizada. S4 teve a prancha do artista aprovada pelo coordenador (não a captura no SDK); as outras 16 aguardam. Nenhuma CG é anunciada como concluída ou aprovada em tela. `docs/design/cgs-cenas-importantes.md` deixou de dizer 'sem implementação' e agora descreve esse estado.

## Verificações

| Verificação | Resultado |
| --- | --- |
| Navegador 1440×900: `integral.html`, `sidequests.html`, `navegacao.html` | 1.470 / 202 / 57 imagens, 0 quebradas; 751 / 299 / 16 links locais, todos 200; 0 âncoras quebradas; sem rolagem horizontal; tabela de CGs com 17 linhas |
| Navegador 390×844 (as três) | Sem rolagem horizontal da página (largura 375); só o índice de capítulos rola de lado, como previsto |
| Console | 0 erros |
| Rodada de interação (11/11, 16h, Chromium headless próprio, sem o navegador compartilhado) | `integral`, `sidequests` e `navegacao` em 1440×900 e 390×844: todos os `select` percorridos (48/52/4), todos os `details` abertos, botões clicados; 991/202/56 imagens, 0 quebradas; 0 requisições com erro; 0 âncoras quebradas; 0 erros de console; sem rolagem horizontal. Script em `X:/dev-tmp/requirements-whisper/html-cgs-integracao/pw/` |
| Bugs de layout corrigidos nesta rodada | Em 390 px a página rolava de lado: em `integral.html`, caminhos longos de `#repo-docs` com o `details` aberto (453 px); em `sidequests.html`, o parágrafo `.sq-place-reference` do gato, com `favor_jardim_joice` num item flex (456 px). Correção local com `overflow-wrap:anywhere` em `integral.css` e `sidequests.css` |
| `node --check docs/catalogo/sidequests.js` | OK; fora do bloco gerado, só as duas linhas manuais mudaram |
| `python tools/check_catalog_preservation.py` | **PASS: 511 verificações estáticas, 0 falhas** (não é playtest) |
| `python tools/build_full_catalog.py --check` | Antes: "Inventário desatualizado". Depois da correção do elenco (11/11): regenerado e **atualizado**, com o checkout marcado em `meta.checkout` |
| Pacote 1.6.0-cidade | ZIP em `X:/dev-tmp/requirements-whisper/entregas/1.6.0-cidade/`, SHA-256 `88a52dc1…`, igual ao registro `docs/validacao/entrega-cidade-1.6.0.md`. 277 testes unitários e 511 de preservação vêm desse registro |
| Cobertura dos favores | Rodada 4 do núcleo (24 campanhas): todas as etapas dos 14 favores e do jardim nas três rotas, como em `docs/validacao/favores-matriz.md` |

## O que faltava na 1.6 e o que é da nova onda

- **Já estava na 1.6 (commit `62d115d`):** favores, HUD, capa conceitual, cinco lugares e jardim como estado narrativo.
- **Nova onda, só no checkout:** preparação visual (fundo do jardim e gato, Pingo em três poses, fundos de praça e campus nos passeios, roupa de passeio de Joice no concurso, envelopes que restauram o fundo de quem chamou). Nenhum pacote a contém.
- **Nova onda, já no checkout mas não validada:** os 17 PNGs de CG (manifestos, `integrado: false`) e os 14 ganchos no roteiro.
- **Nova onda, ainda pendente:** a rodada final no motor com os arquivos atuais (`cgs`, `cgs_ganchos`, `cgs_final`, `cgs_capturas`, segundo `docs/design/cgs-integracao.md`), save/load e rollback com a CG aberta, a aprovação em tela do coordenador e a revisão de áudio por ID.

## Seção nova: gestos por roupa

`integral.html#gestos`, gerada de `docs/arte/figurinos-gestos-inventario.json` (versão das 16h25 de 11/11): 77 pares, arte 77/77, uso em label real 77/77 e arquivos detectados no motor em jornada natural 77/77 (jornadas isoladas E e G; H descartada por concorrência de áudio). **Limite:** a detecção prova o arquivo pedido ao motor, não que cada gesto ficou visível. A ressalva de Joice · passeio (`positive` logo antes de `cg_retirar`, `09_foto_joice.rpy:42-43`) foi fechada: o coordenador viu em `X:/dev-tmp/requirements-whisper/cgs-onda1/j2_positivo_cafe_maior.png` o vestido e o gesto visíveis depois da CG, com rosto e mãos legíveis; o fundo da captura é o quarto do teste, então não prova o fundo do encontro. Os 3 PNGs extras de Joice tiveram a prancha aprovada pelo coordenador. Limite: pelo menos uma partida por par, não todas as combinações. Linhas geradas com `X:/dev-tmp/requirements-whisper/html-cgs-integracao/gestos_rows.py`; a célula de prova de Joice · passeio foi escrita à mão, porque o inventário marca esse par só como "outro teste", embora conte a jornada natural.

## Piloto dos fundos: antes e depois

`integral.html#interiores-piloto` mostra os 4 originais preservados (`docs/arte/interiores-piloto/originais/`) ao lado dos arquivos agora em `game/`, com hashes, e uma tabela com geração, aprovação na prancha, integração e SDK em colunas separadas. O integrador (`ctx_e2845ba64fbf`) aplicou os 4. Conferi que o hash do backup é igual ao original do contrato e que o hash do arquivo em `game/` é igual ao PNG do piloto e ao `reviewed_sha256` proposto. Apliquei as 4 entradas em `reviewed_asset_changes` de `docs/catalogo/preservation-contract.json`, sem mudar a linha de base nem as revisões anteriores; a justificativa cita a aprovação nas pranchas e o backup reversível. Depois disso: preservação **515** verificações, `test_catalog_preservation` 15/15. Integrado não é QA final: SDK e revisão geral do coordenador pendentes. S6, J3 e J5 campus: pranchas aprovadas pelo coordenador para teste no motor. S6 nova em `game/` (1671×941, hash `2cdf1d42867c` igual a `saude.json`). J3 nova (`2603fd618950`) e J5 campus nova (`28bdaa6fb32e`, 1671×941) em `game/`, ambas iguais a `joice.json` (atualizado às 18h30, os 7 hashes batem). Sobre J3: o close anterior já tinha o halter ligado ao coração, e o parecer de tomara que caia foi falso positivo; a mudança é um refinamento mínimo, não a correção de um erro grande. A contradição entre manga e vestido sem mangas foi corrigida de fato. SDK final pendente. Liga a revisão independente `docs/validacao/revisao-visual-cgs-saude-joice.md`.

## Rodada final no SDK (relato, 11/11)

Com os 4 fundos novos e os 17 arquivos de CG atuais, segundo o worker do SDK: lint limpo; quarto 3, exploração dos interiores 13, integração 36, objetos 12, favores 13, `cgs` 10, ganchos 25, final 3, capturas 38 e ponta a ponta 8. Uma regressão no quarto, em que a tela não voltava depois de `cg_retirar`, foi corrigida com guarda. Segundo o coordenador: unitários 316 passando e 1 pulado; 42 focados depois da mudança, passando com 1 pulado; os 63 do autor intactos. O coordenador aprovou as 4 folhas do SDK dos fundos: consultório dia e noite, quarto pegar e quarto explorar recompensas, em `X:/dev-tmp/requirements-whisper/interiores-integracao/folhas/`, que ele copia para `docs/catalogo/capturas-cenas/` no commit. A aprovação cobre apoios, objetos, pessoas, texto maior, coleta e recompensas, de dia e de noite: 18 casos, 30 verificações, 30 PNGs. Os horários foram preparados pelo teste, não por uma partida humana. Com isso, o QA dos 4 fundos está concluído para os casos testados. As 17 CGs seguem com `integrado: false` nos manifestos, que são o estado do produtor; a integração consta dos relatórios do integrador e do SDK. As folhas foram copiadas para `docs/catalogo/capturas-cenas/` (hashes iguais aos de `X:`) e aparecem em `integral.html#interiores-piloto`. Commit principal `6b3ded6`. O commit de correção `6abab77` (`init 1000` passou para 999 em `game/tests/gestos_figurinos.rpy`, por causa do lint do build) é o último que toca `game/`; o atlas foi regenerado com ele. O áudio usa as faixas já commitadas em `6423316`, sem cues novas por CG. O coordenador vai subir a versão para 1.7.0-cenas, fazer o commit e o pacote. Depois do commit, regenero `integral-data.js` para o `sourceRevision` novo. Esta frente não edita `options.rpy`.

## Bug do elenco sem sprite (corrigido no gerador, 11/11)

**Sintoma (captura do usuário):** em `integral.html#elenco`, Helena, Nara, Sérgio, Malu, Aline, Bento, Nina, Dona Nair, Lia, Guto, Celina e outros apareciam com "Sem sprite", embora seis deles tenham arte no jogo.

**Causas em `tools/build_full_catalog.py`:**
1. A arte era associada só por `characters/<id>/`; as pessoas dos favores têm id `favor_helena` etc. e sprite em `characters/helena/`, ligados no runtime por `FAVORES_PESSOAS[id]["arquivo"]`.
2. `declarations()` guardava a última atribuição pela ordem dos arquivos, não pela prioridade de `init`. Por isso o `FAVORES_PESSOAS = {}` de reserva em `logic/intermissao.rpy` (init 0) vencia o dicionário real de `data/favores_mundo.rpy` (init 5).
3. O `integral-data.js` publicado vinha do commit `62d115d` e não via o que ainda não foi commitado: os 17 PNGs de CG, os 6 PNGs dos looks novos de Joice e `game/data/cgs.rpy`.

**Correção:**
- A pasta do sprite vem do caminho exato em `FAVORES_PESSOAS`, e a função e a descrição de cada pessoa vêm das cenas `favor_historia_<id>` onde ela fala.
- `declarations()` reaplica as atribuições na ordem do motor (prioridade, arquivo, linha).
- Do checkout ainda não commitado entram só os `.rpy` de produção (fora de `game/tests/`) e as mídias cujo caminho o runtime monta a partir de um dicionário declarado (`CGS`, `JOICE_LOOKS_NOVOS`), desde que o padrão apareça literalmente na fonte. Cada mídia traz `checkoutState` (commitado, modificado no checkout, não commitado).
- `meta.sourceRevision` continua sendo o último commit que tocou `game/` (`6423316e`); `meta.checkout` lista o que não foi commitado.
- Os looks de Joice ficam agrupados por `JOICE_LOOKS_NOVOS` (o chiclete é um gesto do casual preto, não uma roupa à parte). Não entra nada por prefixo parecido, e objetos não viram pessoa.

| Medida | Antes | Depois |
| --- | --- | --- |
| Personagens | 44 | 44 |
| Sem arte | 14 | 8, todos marcados "fala sem sprite", como declara `FAVORES_PESSOAS` |
| Arquivos no atlas | 647 (dados de `62d115d`) | 1.662 (23 ainda não commitados) |
| Roupas por pessoa | 63 | 77 |
| Pessoas com roupa adicional | 30 | 36 |

**Testes:** `tools/test_full_catalog.py` passa 30/30, com 4 testes novos (pasta declarada das pessoas dos favores, prioridade de `init`, mídia não commitada só com declaração exata, CGs iguais aos manifestos). Os testes novos falham no gerador antigo (2 falhas e 4 erros). Dois testes antigos já falhavam antes da mudança (contagem fixa de 13 lugares e conjunto de sprites) e foram atualizados para ler a fonte. `--check` passa, `test_catalog_preservation` 15/15, `check_catalog_preservation` 511.

**Navegador próprio, 1440 e 390:** 44 cartões; os 36 com arte mostram imagem carregada, os 8 sem arte coincidem com o dado; o painel de Helena abre com 7 imagens; 0 erros de console e sem rolagem lateral. A rodada completa nas três páginas (selects, details, botões) deu 0 imagens quebradas.

**Limites:** `game/images/characters/amigo/portrait.png` segue sem dono, porque nenhuma declaração o liga ao colega de República. As referências continuam estáticas, e as pessoas dos favores não ganham "uso narrativo" por `show`, porque o sprite entra por `renpy.show` dinâmico.

## Pendências e bugs

- **Ordem de execução das CGs (coordenador):** seleção de fundos e mapa de dependências, fundos (preservando geometria), revisão só das CGs afetadas, QA final e integração, novos momentos depois. Registrada em `integral.html#cgs-ordem` e em `docs/design/cgs-cenas-importantes.md`. Nenhuma CG marcada como final antes dos fundos. Seleção de fundos informada pelo coordenador: piloto no consultório da Saúde (dia e noite; afeta S6, porque `bg escritorio_medica`, das cenas 6 e 21, aponta em `game/data/backgrounds.rpy:23` para `saude_consultorio_dia.png`; conferi a linha), depois o quarto (T1, sem refazer a CG de antemão), escritório compartilhado numa fase posterior. O atlas liga o plano `docs/plans/2026-11-11-preparacao-visual-cgs.md`; o levantamento de hotspots (`docs/validacao/interiores-hotspots-impacto.md`, `ctx_c4047c18d888`) está ligado em `#cgs-ordem` (zonas em pixels fixos; faixas genéricas eram atalhos de saída marcados como portas; o dono entregou 5 portas físicas preservadas e 13 atalhos rotulados fora da arte, com custo e ações iguais, 52 casos SDK, 9 Python, lint e preservação 511; atalhos aprovados na captura; sobreposição dos avisos corrigida (fila que pausa e retoma, mapa com 1 aviso; 7 Python, 10 SDK, HUD 8, interiores 13, portas 52) e aprovada pelo coordenador em `X:/dev-tmp/requirements-whisper/avisos-objetos-sala/atual/avisos_balcao_tres_maior.png`; limites: cerca de 10 px de folga com 3 títulos de duas linhas, sem prova para três linhas, outras capturas só validadas pelo produtor; sem mudança de fundo); o mapa de dependências (`docs/design/interiores-cgs-dependencias.md`) está ligado em `#cgs-ordem`, com uma tabela das frentes ativas separando planejamento, arte gerada e código: piloto do consultório e 2 estudos do quarto em `docs/arte/interiores-piloto/` (fora de `game/`, sem integração), revisão independente de 11 CGs (`docs/validacao/revisao-visual-cgs-saude-joice.md`, ainda não entregue, sem link), nenhuma CG nova. Esta frente não edita esses arquivos.

- **Interiores (plano pendente):** `docs/design/interiores-materiais-identidade.md` propõe mudar só material, cor e detalhes; está ligado em `integral.html#ambientes` como plano, sem fundo regenerado. O usuário alertou que esse acabamento pode exigir ajustes nas CGs; o agente de fundos prepara `docs/design/interiores-cgs-dependencias.md` (até 6 momentos candidatos), ainda sem gerar fundos. Esta frente não edita esse arquivo e só o ligará quando existir.


0. **Preparação visual entregue pelo dono** (sem commit): Testes relatados pelo dono: 37 casos visuais, 13 de histórias, 31 de integração, 126 percursos de fluxo, 48 unitários e 511 de preservação, com lint limpo.
1. **Escala dos animais (atualizado):** aprovados o gato em `jardim_s8.png` e Pingo deitado em `pingo_plantao.png`; `pingo_passeio_caminhar.png` foi rejeitado por posição e corrigido pelo dono (QA do worker: lint e suítes 36/13/31/126 aprovadas; captura `pingo_corrigido.png`); escala e chão aprovados pelo coordenador; a captura mostra o HUD "Casa de Joice" sobre o Centro Pontes (confirmado como preparação do teste, não bug do jogo; teste corrigido). Captura final `pingo_local_coerente.png` aprovada pelo coordenador em fonte normal e maior; lint limpo e 36 casos de preparação visual aprovados. A captura simula a chegada; o caminho real pelo mapa é coberto por `favores_integracao`. T1 e S1: composição e estilo aprovados pelo coordenador para teste no motor; falta a aprovação com caixa de diálogo e fonte maior. Histórico, já resolvido: na primeira rodada o gato ficou grande demais diante do banco, e Pingo grande e mal posicionado; o dono do runtime (`ctx_88789bf22929`) corrigiu, e as capturas finais citadas acima foram aprovadas pelo coordenador. Os HTMLs não exibem essas capturas, só as citam.
2. **`integral-data.js`:** regenerado no freeze com `sourceRevision` `6abab77` (último commit que toca `game/`). `meta.checkout` está vazio: nenhuma mídia ou fonte fora do commit, 0 arquivos de `game/` modificados. 1.662 arquivos, 44 personagens, 8 sem arte (os que falam sem sprite), 77 roupas. `--check` passa.
3. **CGs:** tabela `#cgs-producao` preenchida com os 17 arquivos e manifestos. Falta marcar como aprovada cada CG que o coordenador aprovar em tela e registrar a nova rodada de testes.
4. **Sem partida humana:** nenhuma das afirmações acima vem de um playtest.

## Limites

Sem SDK nesta frente; os estados de runtime vêm do código, dos registros de validação e das mensagens dos donos (preparação visual: a contagem de casos subiu ao longo das rodadas, de 35 para 36 e depois 37, conforme os relatos do dono). A inspeção em navegador cobre carregamento, links, imagens, console e largura, não a leitura de cada parágrafo em cada tamanho.

## Fechamento (freeze, 11/11)

Pacote 1.7.0-cenas: `X:/dev-tmp/requirements-whisper/entregas/1.7.0-cenas/TheRequirementsWhisperer-1.7.0-cenas-win.zip`, SHA-256 `8b1842744fc2903bf989439de3ce50327681f667bc32772fdad2bc027c956b73`. O coordenador conferiu o ZIP extraído: 2.172 arquivos iguais ao checkout. Os HTMLs e documentos desta frente citam o pacote. O documento de entrega é do coordenador e não foi tocado. Estados finais: 17 CGs no jogo e testadas no SDK (relato), sem aprovação artística final por imagem; os manifestos do produtor mantêm `integrado: false`. 4 fundos com QA concluído para os casos testados. Gestos: 77 pares com arquivos detectados em jornada natural, mais a prova visível específica de Joice · passeio. Novas CGs e o escritório compartilhado ficam como proposta futura. Nada disso vem de partida humana.
