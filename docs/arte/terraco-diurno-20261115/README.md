# Terraço diurno — 15/11/2026

O POI do terraço usa `startup_terraco_dia` de dia e `bg_noite` para a arte original entre 18h e 6h. A seleção usa `im_poi_bg` sem alterar o motor ou criar exceção por semana. A festa `st_14_comemoracao` continua com `scene bg startup_terraco_noite`.

A imagem foi editada pela ferramenta embutida `image_gen.imagegen`, sem CLI ou API. O prompt completo está em `prompt.txt`; `manifesto.json` registra origem, dimensões e SHA-256. O PNG gerado foi copiado sem reencode para `game/images/evolucao/interiores/startup_terraco_dia.png`. A arte noturna permanece byte a byte igual à base f37a95b. A direção preserva o desenho celshade, arquitetura, deck, mesas e Pão de Açúcar; troca a festa por duas pessoas anônimas, luz natural e lâmpadas apagadas.

## Verificação

- `python -B -m unittest tools.test_terraco_diurno -v`: três testes de hashes, aliases, POI e preservação da festa.
- SDK Ren'Py 8.5.3.26051504: suíte opt-in `terraco_diurno`, sete combinações semana/horário (semana 1 às 5h, 6h, 15h, 17h, 18h; semana 6 às 15h e 18h), apresentação real por `im_mostrar_local` e cena scripted da festa.
- Resultado final: 8 casos, 15 assertions e 9 hooks passaram em 28,441 s. As oito capturas foram arquivadas em JPEG 960×540; hashes dos PNGs originais e JPEGs estão em `capturas-manifesto.json`. Revisão visual confirmou dia às 15h, noite na semana 6 e festa com Vinícius no fundo original.
- Primeira execução: sete casos passaram; o teste da festa usava espera de texto em vez de tela. A espera foi corrigida. A revisão das capturas também revelou a tela do quarto do Start cobrindo o fundo, então a fixture passou a ocultá-la antes de fotografar. São correções da fixture, sem mudança no jogo.

## Isolamento

Base solicitada f37a95b; checkout e4a608b inclui apenas o registro posterior de feedback. Fontes copiadas para `X:/dev-tmp/requirements-whisper/terraco-dia-task00347868/snapshot`, seguindo o padrão lean de `docs/validacao/evolucao-jogabilidade/integracao-final-20261115/setup-lean.py.txt`. Imagens/áudio são acessados apenas por leitura via `config.searchpath` do worktree; nenhum SDK foi executado no canonical ou no worktree. Saves primários usam `--savedir .../primary-saves`; secundários ficam em `snapshot/game/saves`, também no X:. `RENPY_PATH_TO_SAVES` foi redirecionado para `.../user-saves`, e TEMP/TMP para a pasta exclusiva. Nenhum Docker foi usado.

Evidências pequenas ficam nesta pasta; snapshot, caches, saves sintéticos e capturas intermediárias são descartáveis. A fixture apresenta o fundo a partir de um label com nova interação para evitar fotografar o frame anterior do Start. O original do imagegen fica na biblioteca de imagens geradas conforme instrução da ferramenta. Não foi alterado catálogo nem ledger global.

TodoWrite não está disponível neste conjunto de ferramentas; sequência executada: inspeção, geração, integração, testes, evidências e limpeza.

Limpeza: a ferramenta bloqueou por política o comando PowerShell de remoção da pasta exclusiva `X:/dev-tmp/requirements-whisper/terraco-dia-task00347868`. Nenhum método alternativo foi tentado. A pasta contém apenas o snapshot, caches, saves sintéticos e capturas deste trabalho; responsável pela remoção pendente: coordenador da tarefa task_00347868d960. Worktree/branch ficam disponíveis para integração pelo coordenador, conforme o despacho.
