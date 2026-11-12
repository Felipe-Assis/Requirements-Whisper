# Direção sonora integrada — 1.8.0-trilhas

Entrega no checkout `C:\Users\Felipe\Documents\GitHub\Renpy Projects\Requirements-Whisper`, branch local `main`. A cópia curta `GitHub\Requirements-Whisper` continua sendo outro projeto e não foi alterada.

## O que mudou

- **44 trilhas**, incluindo oito novas variantes instrumentais de foco, tensão e celebração, com identidade de cada rota. Oito loops de 83–85 segundos, cerca de −20 LUFS, sem clipping e com emendas conferidas.
- **106 deixas vocais para 35 pessoas**, além dos gatilhos lexicais de interjeição. Os 55 registros anteriores foram preservados; três risos antes codificados na callback passaram aos dados. O banco instalado continua com 767 takes para 59 identidades; nem todo take tem uma fala nesta campanha.
- **28 ações com efeitos**, usando 19 IDs existentes, com dono, texto e fonte. Papel, tecido, caneca, passos e câmera só tocam quando a ação acontece; os dois disparos especiais antigos foram retirados para não duplicar.
- **Dois sinais curtos novos:** fim de dia (1,2 s) e conclusão de favor (1,08 s). O primeiro acompanha seis fechamentos explícitos; o segundo substitui a confirmação anterior no mutador idempotente, preservando o tema do lugar. Duas chegadas específicas reutilizam o aviso existente.
- **Gestão nativa do Ren’Py:** música, ambiente, detalhe, viagem, voz e avisos em canais separados; redução durante a voz; ganhos por situação; uma cauda temporária permite sobreposição real entre músicas sem trocar a API principal `music`.

O runtime contém **1.001 arquivos**, 137.043.229 bytes: 44 músicas, 60 ambientes, 73 efeitos, 57 avisos e 767 vozes. Synths/modelos, raws, masters e alternativas continuam em `X:\audio-local`; não acompanham o executável.

## Contexto antes de escolher a faixa

Os roteiros foram lidos com falas anteriores/posteriores, escolhas e consequências. A direção distingue estudo, conversa, risco e resolução. Não escolhe tensão por um rosto sério nem vitória por um aplauso.

Na homenagem a Jorge, o anúncio da aposentadoria retira música e conversa coletiva, mantendo o ar-condicionado. O bolo retoma a celebração. Às 20h40 no terraço, a mesma faixa baixa para falar de descanso. No demo day, apresentação e resultado são momentos diferentes. O projetor termina antes da conversa posterior ao filme; roda de relatos não simula projeção.

Classificação e inspeção têm limites social → foco → social nas três rotas. Escrita, planejamento, ambiguidade, rastreabilidade e oficinas usam estado dinâmico do call, restaurado no retorno, inclusive em atividades retomadas em casa. O feedback pendente não recebe fanfarra. O fechamento do dia não mexe no relógio ou na energia.

Detalhes em [gatilhos musicais](audio-trilhas-gatilhos.md), [NPCs e objetos](audio-npcs-direcao-uso.md), [tarefas e quests](audio-varredura-quests-tarefas.md), [sono e deslocamentos](audio-varredura-transicoes.md) e [brainstorming da paisagem sonora](audio-paisagem-sonora.md).

## Mesclar usando o motor

O canal principal continua sendo `music`, preservando comandos legados e consultas de agenda. Quando existe posição de reprodução segura, um segundo canal copia apenas a cauda da faixa anterior. Os dois arquivos tocam durante o fade; a cauda termina e sai. Mixer e redução durante voz atingem os dois canais.

Não se inicia outra cópia quando a faixa já está na fila correta. Posição desconhecida, trecho parcial, fronteira de loop, pausa, skip/rollback e mudanças muito rápidas usam um caminho sequencial seguro. A reconstrução por posição tem precisão aproximada, sem promessa de sincronismo sample a sample.

O teste real encontrou uma diferença importante para a simulação: `get_playing` pode mostrar um arquivo apenas enfileirado, e `synchro_start=True` esperava a barreira de outros canais. O caso agora aguarda posição real, usa `synchro_start=False` e confere posições avançando nos dois canais, seguidas pelo encerramento da cauda. [Implementação, fontes e limites](audio-transicoes-renpy.md).

## Verificação realizada

| Verificação | Resultado |
| --- | --- |
| Regras, dados, hashes, instalação e contratos em CPU | 123 testes passaram |
| Áudio geral no SDK | 10 casos, 25 asserções |
| Direção, crossfade, foco em casa, menu e fim de dia no SDK | 10 casos, 26 asserções |
| Atividades de escrita/planejamento no SDK | 5 casos, 26 asserções |
| Sidequests: 14 favores × 3 rotas × 3 variantes | 126 casos, 405 asserções |
| Campanha: Saúde, Startup, Corporativo × primeira/última escolha | 6 percursos ao epílogo; sem erros, imagens ou áudios ausentes |
| Lint do SDK 8.5.3 | Limpo |

As seis campanhas finais exercitaram as oito variantes novas. Na estratégia `primeira`, foram solicitados 18 gestos vocais em Saúde, 20 em Startup e 18 em Corporativo. Na `ultima`, foram 14, 8 e 17: as escolhas mudam as conversas alcançadas. Isso ainda é voz ocasional, sem leitura integral das falas. Nenhum número de arquivos instalados é usado como prova de que todos tocaram.

O trace registra contexto, escolha musical/ganho e eventos; o polling registra arquivos ativos por canal, incluindo a cauda. São amostras de execução acelerada, não medição exata da exposição numa leitura natural. A matriz de favores é fixture de histórias por etapa, sem simular todos os deslocamentos/combinações da campanha. Os testes de mix não equivalem a audição artística humana; ela não foi alegada.

Evidências em `docs/validacao/audio-trilhas/`. O lote musical guarda hashes de referência original, referência estendida, raw, master e entrega em `X:/audio-local/producao/requirements-whisper-20261111/trilhas-situacoes-20261111`. Os dois sinais novos ficam em `transicoes-20261111`. Na retomada após o erro interno Rust, somente seis gerações faltantes foram executadas; as duas Saúde existentes e os raws foram preservados.

## Ouvir e jogar

[Audioteca atualizada](../catalogo/audio.html): oito players das faixas completas, novos sinais curtos e amostras portáteis de toda a produção. O arquivo isolado não reproduz o ganho, a ambiência e o duck da cena.

Pacote Windows: `X:\dev-tmp\Requirements-Whisper\entregas\1.8.0-trilhas\TheRequirementsWhisperer-1.8.0-trilhas-win.zip`. O relatório do ZIP registra tamanho, SHA256 e conferência dos 1.001 arquivos de áudio. É uma fotografia do checkout compartilhado, incluindo o trabalho visual/narrativo existente; somente as alterações desta entrega são incluídas no commit de áudio.

Tamanho conferido: **1.111.015.563 bytes no ZIP (1,11 GB)** e **1.210.053.598 bytes descompactados (1,21 GB)**. O ZIP contém os dois módulos de gestão compilados e os três mapas de deixas; todos os 1.001 hashes de áudio coincidem com o manifesto. Não contém pastas de testes, ferramentas, documentação ou saves do projeto. SHA256: `d455c8a898310719f085669b356ecdea8259bbf6d6f8bd7477dadb4b605ff57c`.

A audioteca foi aberta no Chromium: 2.027 amostras, 44 músicas no filtro, 1.000 tomadas de catálogo marcadas como instaladas e um alarme original adicional no runtime. Os oito arquivos completos carregaram metadados com 83–85 segundos. Não houve erro JavaScript ou âncora pendente; a página não transborda em viewport de 390 px. Relatório em `docs/validacao/audio-trilhas/html.json`.

A revisão não gerou uma música independente para cada cenário. Os lugares têm motivos; a atividade muda o arranjo; cômodo, horário e clima mudam a ambiência. Novas gerações devem responder a lacunas perceptivas identificadas em contexto, conforme os critérios da paisagem sonora.

Limpeza dos temporários próprios bloqueada pela revisão automática (`blocked by policy`). Pastas de validação, testes e diagnóstico em `X:\dev-tmp\Requirements-Whisper\trilhas-situacoes` foram retidas com registro no plano. Evidências finais estão versionadas e não há geradores/testes ativos; processos preexistentes de outros trabalhos foram preservados.
