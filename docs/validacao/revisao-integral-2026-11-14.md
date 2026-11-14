# Validação da campanha e do guia

## Escopo

Revisão do checkout da `main`, com versão declarada **1.8.0-trilhas**, SDK **8.5.3.26051504** e último commit de conteúdo em `game/` identificado pelo inventário. A revisão altera documentação, ferramentas de atualização documental, isolamento de testes e regras de descarte. A pedido do usuário, acrescenta os nomes ficcionais Rafa e ISR-UG, sem alterar o balanceamento ou substituir assets.

O guia expositivo começa em [guia/README.md](../guia/README.md), as histórias em [roteiros/README.md](../roteiros/README.md) e a apresentação em [integral.html](../catalogo/integral.html). Este relatório conserva evidências e pendências, separadas da descrição do jogo.

## Leitura e cobertura documental

- Três campanhas, abertura, epílogo, intermissões e mentorias: sequência por cena, alternativas, condições, consequências e recursos literais.
- Joice: encontros, convite, memória, roupas, prévia de projeto e jardim.
- Quinze favores: oferta, aceite, recusa, adiamento, etapas, custos, objetos, conclusão e retornos, incluindo a Copa do Aterro implementada.
- Mundo: lugares, salas, viagens, agenda, tempo, energia, exploração, avisos e navegação.
- Aprendizagem: primeira tentativa, revisão, escrita livre, oficinas, evidência, cópia incorporada e avaliação técnica separada de amizade.
- Arte e som: arquivos, aliases, seleção dinâmica, figurinos, CGs, objetos, trilhas, ambiência e vocalizações.

Os apêndices de roteiro são atualizáveis por `python tools/build_story_docs.py`; as matrizes do guia, por `python tools/build_game_guide.py`. Ambos têm `--check`. A extração não executa Ren'Py e não interpreta arbitrariamente toda expressão Python. Os arquivos editoriais explicam o papel dramático e os seletores dinâmicos que uma listagem literal não demonstra.

O guia ampliado inclui 47 fichas de `Character`, oito falantes episódicos, 6.355 statements `say` no escopo declarado, 1.914 referências visuais e 316 alternativas de trabalho. Narração e prompts são separados de fala de personagem; a unidade difere do bloco do lint. [Personagens](../guia/personagens.md), [minigames](../guia/minigames.md) e [produtos/artefatos](../guia/produtos-e-artefatos.md) identificam fontes e limites.

A [linha do tempo HTML](../catalogo/integral.html#linha-do-tempo) liga 60 marcadores de cenas e 12 quadros de decisão às oito semanas de cada rota, com camadas de favores, Joice, itens e artefatos. A [prova de orçamento](../roteiros/alcance-e-ramificacoes.md) distingue alcance individual de conclusão conjunta: não cabem as 15 conclusões numa campanha normal. Na Startup, o teto correto das semanas 3–8 é 1.200 minutos; semanas 6 e 7 têm 180 cada.

## Energia observada

Quatro campanhas com favores tiveram 52 entradas de bloco medidas, todas com energia entre 8 e 10. Os eventos chegaram aos mínimos 8, 6, 7 e 7, sem desconto por cansaço. Não foi preciso usar a ação padrão de descanso nesses caminhos. Houve desconto distinto de 30 minutos por hora extra no Corporativo. Isso sustenta a percepção de pressão pequena nessas políticas, sem provar que todas as combinações preservem energia alta.

O [diagnóstico das regras](../guia/energia.md) e a [evidência dos percursos](energia-percursos.md) separam limites teóricos, bônus saturados, entradas e eventos. O resumo semanal não mede o mínimo da semana: um gasto pode ocorrer depois do encerramento do bloco. Nenhum parâmetro foi rebalanceado.

## Resultados técnicos

| Verificação | Resultado observado |
| --- | --- |
| Lint pelo Python do SDK 8.5.3 | Sem erros ou avisos; 6.354 blocos, 102.962 palavras, 384 menus, 565 imagens e 135 screens |
| `python -m unittest discover -s tools -p 'test_*.py'` | 434 casos aprovados, um ignorado; 74,288 s |
| Testes da produção de áudio no Python genérico | Ambiente incompleto: nove módulos não importam por ausência de `soundfile`/`pyloudnorm`; não foram instaladas dependências |
| Testes da produção de áudio no ambiente Chatterbox existente | 39 casos, uma falha de cobertura do plano de produção; sem erros de importação |
| `ponta_a_ponta` | Oito casos aprovados, 58 asserções: três rotas completas, três pulando tempo livre, noite em claro na Saúde e retorno do chat à cena; 289,401 s |
| `favores_historias` / `favores_integracao` | 13 / 31 casos aprovados; diferenciam fixtures narrativas e fluxo de integração |
| `campeonato` | 28 casos aprovados, 207 asserções; 118,419 s |
| `joice_percurso` / `avaliacao_projeto` | Seis / 11 casos aprovados |
| `agenda_semanal` / `chat_contextual` | Oito / sete casos aprovados |
| `interiores_integracao` / `universidade` | 36 / seis casos aprovados |
| `presenca_elenco` | 32 casos aprovados, 146 asserções |
| Alcance de favores e localidades | Consolidador aprovado: 15 favores concluídos, 17 lugares acessíveis e 50 POIs visitados; sete acessos condicionais e restrição de Caju verificados |
| Documentação e HTML | Conferência de links, acentos, IDs, inventários e navegação registrada abaixo |

Um teste dirigido adicional confirmou a contagem de falas com `id` explícito: falhou antes do ajuste no extrator e passou depois. O total sintático continua em 6.355; o ID não deve ocultar a fala.

O [resumo das execuções](revisao-integral-2026-11-14/resultados.json) conserva resultados e hashes dos logs, incluindo tentativas com falha. Na regressão posterior aos nomes, notebook (9), correspondência (18), oficina (8) e jantar (12) passaram. A prioridade do harness foi ajustada ao limite aceito pelo lint e conferida em uma execução dirigida. A fala traduzida do anúncio acompanha o texto atual e preserva seu ID explícito.

### Matriz de alcance real

Os grupos jogam desde `Start()`, sem atribuir aceites ou conclusões ao estado. O piloto seleciona valores que as telas oferecem, passando pelo calendário, pelo despacho de atividade e pelas viagens. A matriz distribui o conteúdo entre campanhas; não é uma partida única com todas as histórias.

| Percurso | Histórias exercitadas |
| --- | --- |
| Saúde A | Mostra, Prova e Jantar, com retornos e continuidades |
| Startup B | Portfólio, Catálogo, Academia, Varal e Feira |
| Corporativo C | Voluntariado, Animais e Cineclube |
| Saúde D | Concurso de Joice, Campus pelo avesso e encontros de Joice |
| Startup E | Retrato de Joice e variantes de continuidade previstas no grupo |
| Corporativo F | Copa do Aterro, inscrições, tabela e avisos |
| Startup G | Jardim de Joice: conhecer, tigela e retorno |
| Tours Saúde, Startup e Corporativo | Navegação, chegada e interiores ao longo das oito semanas |

O [JSON consolidado](revisao-integral-2026-11-14/alcance.json) compara os conjuntos esperados do código com os observados: nenhum dos 17 lugares acessíveis ou dos 15 favores ficou faltando. Os sete POIs condicionais incluem casa de Joice, cabine do cinema, estúdio, bancada, mesa de artistas, sala de fazer e quarto. A comparação dos POIs livres por rota não encontrou lacunas. A Subestação Caju foi verificada como restrita: fechada, sem salas e sem atividade disponível; não foi apresentada como interior visitado.

Asserções de estado, saves, carregamento e rollback complementam esse alcance em suítes dirigidas. A matriz não prova todas as variantes de todos os favores em todas as rotas, nem todas as combinações de ordem possíveis. O inventário das escolhas nos roteiros e as regras dos sistemas cobrem também condições que estes percursos não exercitam.

### Inspeção do HTML e dos nomes

No navegador, as três seleções de rota renderizaram oito semanas; os filtros de camadas, busca vazia, limpeza, ampliação e Escape foram exercitados. O guia carregou 47 blocos de contagem de personagem, sem imagens quebradas, IDs duplicados ou erro de console observado. Em 390 px, a largura do documento permaneceu em 390 px; a leitura da linha do tempo foi inspecionada nesse tamanho e em tela larga.

O checker confere links locais e compara IDs, falas e arquivos dos cards com o CSV, incluindo uma divergência simulada detectada. Os geradores conferem índices e matrizes, preservando a prosa. Um teste adicional comprova que um arquivo narrativo novo sem índice documental faz a conferência falhar.

O nome completo ISR-UG foi visto no cabeçalho da oficina nas capturas de [fonte normal](revisao-integral-2026-11-14/oficina-isr-ug.png) e [fonte maior](revisao-integral-2026-11-14/oficina-isr-ug-maior.png), sem corte ou sobreposição no estado amostrado. Os painéis mantêm suas rolagens e o botão de retorno visível.

O caso ignorado da suíte Python é condicionado a `RW_CGS_FINAL=1`, em `tools/test_cgs.py`. Avisos `DeprecationWarning` de escape em fontes extraídas e aviso de conversão LF/CRLF não foram contados como aprovação ou erro narrativo.

### Problemas encontrados no procedimento de testes

O primeiro comando global encontrou uma referência de captura anterior de Joice com diferença de pixels. Não se sobrescreveu a referência. A execução seguinte usou `RW_INSPECAO_DIR` isolado: isso produz evidência atual, sem afirmar aprovação por comparação com a captura antiga.

A suíte global teve 144 casos encerrados sem exceção antes de o caso `favores_campanha.jantar_da_campanha_ao_retorno` chegar ao epílogo sem a pausa de etapa esperada. O processo foi interrompido e o caso entrou na investigação de alcance. Não há resultado de aprovação da suíte global completa; o percurso principal foi validado separadamente em `ponta_a_ponta`.

Um experimento dirigido comprovou que `autopiloto.ligar(mapa="favores")` conservava `persistent.im_pular=True`, o que suprimia os intervalos. O teste falhou antes do ajuste e passou depois. O harness agora guarda essa preferência, desativa o pulo nas estratégias de exploração e a restaura ao desligar. Isso demonstra o caminho causal, sem atribuir a uma suíte específica a origem da preferência antiga. Não altera a preferência do jogador na build distribuída, que exclui `game/tests/`.

O grupo Saúde A encontrou duas construções de `ImageNotFound('i')` em `slast.execute_predicting`, durante a previsão de uma tela. Não havia arquivo de mídia ausente nem exceção na história. O tracker distingue predições e renderização, mantendo os dois registros no JSON. Um teste negativo previu uma imagem de fato inexistente, conservou seu alvo de erro em cache e depois a mostrou: o guard detectou a ausência em renderização. A repetição do grupo A passou com zero ausências reais e duas predições registradas; não foi criada exceção por nome de imagem.

Em `localidades_finais`, dez casos falharam ao comparar resolução atual de 2880×1620 com capturas anteriores de 1866×1049. Os caminhos absolutos compartilhados foram trocados pelo helper `rw_insp.cap`, respeitando o diretório da execução. Em `varal_serie`, oito casos falharam por nomes de captura repetidos entre salas ou condições diferentes; os nomes passaram a incluir sala e caso completos. As asserções de estado não foram reduzidas. A repetição passou: `localidades_finais` com 11 casos e 56 asserções; `varal_serie` com 44 casos e 196 asserções. O jantar completo com save/load e rollback também passou nas três rotas, com 48 asserções.

O auditor genérico de frontend foi interrompido após vários minutos sem resultado. Não se alega aprovação por esse auditor; a validação do HTML usa os verificadores locais e inspeção no navegador.

## Pendências e diferenças de consistência

| Achado | Evidência e implicação |
| --- | --- |
| Plano de produção de áudio anterior aos cenários atuais | `tools/audio/test_bindings.py`, caso `test_every_declared_scenario_has_existing_production_paths`: `build_bindings()` lê `docs/design/audio-inventario.md` e deixa 49 aliases atuais fora da proposta. A matriz atual de runtime tem 170 vínculos em `game/data/audio_local.json`. A falha do plano não demonstra ausência de áudio no motor. O documento antigo aponta agora para o guia atual; a falha permanece visível, sem reduzir a asserção do teste. |
| Identificações provisórias corrigidas | A abertura apresentava “Sistema XYZ” e “Instituto XX”. Após o pedido explícito do usuário, passou a apresentar ByeByeFumo e o Instituto de Saúde Respiratória da Universidade da Guanabara (ISR-UG). O colega se chama Rafa. [Revisão dos nomes](nomes-ficcionais.md) descreve os IDs preservados. |
| Relógio e luz no menu final | Na captura de execução Saúde, o menu de replay aparece no quarto noturno com HUD às 14h. `scene_epilogo_conquistas_final` força `scene bg quarto_noite` sem atualizar ou ocultar o relógio herdado da campanha. É uma diferença concreta de continuidade temporal a revisar; não bloqueia o encerramento. |
| Acabamento de NPCs varia | Inspeção amostral de Emily, Tainá, Kauã, Joice, Nara e Dona Nair: Joice/Nara/Nair têm tecido, cabelo e sombras mais modelados. Contorno e paleta aproximam o conjunto, mas não demonstram uniformidade completa. O [guia de arte](../guia/arte.md) lista critérios para avaliar a diferença em tela. |
| Densidade desigual entre histórias | Campanhas próprias: Saúde 858, Startup 995 e Corporativo 924 blocos sintáticos. Copa: 124, contra 20–49 nos demais favores. A Copa também tem bancada própria. É um sinal para playtest, não autorização para esticar histórias nem medida de duração. Ver [balanceamento](../guia/balanceamento.md). |
| Instruções técnicas históricas | Convenções antigas ainda descrevem uma cadeia única e ausência de testes. O índice atual distingue orientação de manutenção, documentação do conteúdo e arquivo histórico; a árvore possui suítes Python e Ren'Py. Alterações locais anteriores nesses arquivos foram preservadas. |

Foram corrigidas descrições documentais que apresentavam favores integrados como propostas, chamavam os produtos de Trocado/Farol, relacionavam avaliação técnica diretamente à amizade ou descreviam uma entrega antiga como versão atual. Os IDs internos antigos permanecem válidos no runtime.

## Limites de interpretação

Percorrer uma campanha automaticamente não prova todas as combinações de 384 menus. Os testes verificam estados e caminhos declarados; alguns iniciam por fixtures, outros saem de `Start()` e passam pelo mapa. Essas duas formas de cobertura precisam ser distinguidas.

Não houve partida humana integral nem medição com jogadores. A inspeção artística foi amostral, com arquivos e capturas existentes; não equivale a aprovar cada pose, mistura de som e combinação de cenário em movimento. Não foi feita escuta subjetiva de todo o acervo; o driver de áudio dos testes é `dummy`. O backend remoto, a build web e pacotes distribuídos antigos não foram certificados por estes testes locais. O inglês permanece recuperação técnica de textos majoritariamente em português.

## Limpeza e preservação

Quatro arquivos vazios, não rastreados e sem conteúdo foram removidos após conferir tipo, tamanho e estado Git: `128][`, `20000])`, `t` e `game/II'`. O `debug.log` de Chromium foi identificado como diagnóstico descartável e removido. O `.gitignore` passa a cobrir esse log da raiz e `.pytest_cache/`; não ignora globalmente PNGs ou Markdown para esconder arquivos pendentes.

As 33 capturas PNG da raiz e `mechanics-chat.md` pertencem à interface Novel.AI, não ao jogo. O manifesto `docs/arte/producao-cenarios-2026-11-12/arquivos-arte-commit.json` já os registra como `author_snapshot_63`, com política de exclusão da integração. São trabalho preexistente de autoria externa à revisão e foram preservados: a localização inconveniente não comprova que se possa descartá-los. Os PNGs somam 3.846.167 bytes. Não foram adicionados ao commit documental.

Saves e bytecode existentes foram preservados, assim como originais, arquivos em `_deprecated`, capturas referenciadas e os metadados de procedência. Arquivos sem consumidor literal não foram excluídos: seletores dinâmicos e preservação de originais impedem essa conclusão automática.

Saídas desta execução foram direcionadas a `X:/dev-tmp/requirements-whisper/revisao-documental-20261114-01`. Um primeiro comando com limpeza recursiva calculada foi bloqueado pela ferramenta antes de executar; não se usou outra ferramenta para contornar a recusa. A conferência final abaixo informa resíduos, worktrees, Docker e espaço.

### Conferência final e resíduos preservados

- Geradores do guia e dos roteiros conferidos; 51 documentos e 2.970 links locais sem erro. O atlas conferiu 858 arquivos/hashes, 3.702 links e 83 movimentos com integridade; quatro regressões de classificação passaram. Preservação: 543 verificações, zero falhas ou alterações sem revisão. Os três scripts JS modificados passaram por `node --check`.
- O inventário atual foi regenerado. Evidências históricas cujo hash de fonte mudou perderam a confirmação de execução atual; seus manifestos originais não foram reescritos para esconder a invalidação.
- Código, nomes e harness integrados na `main` em `ff3b687`; documentação e inventários integram o commit seguinte. Não foram criados branches ou worktrees: `git worktree list` mostra apenas o checkout principal deste repositório.
- Não se usou nem criou Docker. O executável `docker` não está no PATH desta sessão; não foi possível inventariar recursos externos, e nenhum recurso compartilhado foi alterado.
- A pasta exclusiva `X:/dev-tmp/requirements-whisper/revisao-documental-20261114-01` tem 2.099 arquivos, totalizando 1.160.848.956 bytes. Caminho absoluto e ausência de reparse points foram conferidos; não havia processo Python de teste ativo. A política automática da ferramenta rejeitou a exclusão recursiva antes de executar. A pasta ficou preservada, sob responsabilidade desta revisão, para limpeza posterior pelo usuário. Não se tentou outro meio de exclusão.
- Uma segunda remoção, de arquivos individuais diferentes, também foi rejeitada: `X:/dev-tmp/requirements-whisper/integracao-rotas/capturas/atual/joice_mensagem_abertura.new.png` (3.149.098 bytes), `.diff.png` (280.684 bytes), `log.txt` (2.924 bytes) e `traceback.txt` (899 bytes) da raiz do repositório. O PNG original de 11/11 e `errors.txt` de 13/11 foram preservados como preexistentes.
- Oito capturas descartáveis criadas pelo Orca permanecem em `X:/dev-tmp/_sys/orca-browser-screenshots/` e `X:/dev-tmp/_sys/orca-computer-use/`; seus nomes exatos constam no JSON abaixo. Após as recusas, não houve novas tentativas de exclusão. A revisão pode ser consultada sem essas imagens: as duas capturas úteis da oficina foram incorporadas à documentação.
- Os arquivos `.new.png`/`.diff.png` encontrados em `X:/dev-tmp/requirements-whisper/localidades-final` têm data de 12/11, anterior à tarefa, e foram preservados. Saves, cache/bytecode existentes, a árvore de políticas local, mudanças anteriores de documentos históricos, áudio e as capturas Novel.AI permanecem fora dos commits desta entrega.

Espaço livre observado antes da integração documental: C: 108.690.935.808 bytes (101,23 GiB); D: 610.653.540.352 (568,72 GiB); E: 259.685.056.512 (241,85 GiB); X: 351.677.001.728 (327,52 GiB). Nenhum volume foi compactado e nenhum serviço foi interrompido.
